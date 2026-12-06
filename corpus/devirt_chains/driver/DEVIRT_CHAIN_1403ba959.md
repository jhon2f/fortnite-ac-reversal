# Devirtualized pseudocode — chain driver_1403ba959

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba959` |
| seed | `0x41f85ecebdec8bb` |
| insns_emulated | `4000` |
| expected_insns | `1097` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3dc68ce82f68db59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2098 |
| raw mem_writes | 5956 |
| stmts after lifting | 4806 |
| constant-only writes before fold | 2682 |
| constant-only writes after fold  | 2682 |
| byte-stores coalesced | 268 |
| stmts killed by DCE | 2097 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6b1b851f3c76760f
   rdx = 0x3dc68ce82f68ce59
   r12 = 0x1
   r13 = 0x0
   rsp = 0x7fff001feea8
   rip = 0x3dc68ce82f68db5b
```

## CSE common sub-expressions

```
    t1 = (v3043 - v3021)
    t2 = (v3045 + v3053)
    t3 = (v3055 - v3032)
    t4 = (v3045 + v3325)
    t5 = (v3327 - v3032)
    t6 = (v3032 + v3021)
    t7 = (v3335 - v3351)
    t8 = (v3343 + v3351)
    t9 = (v3930 & v3926)
   t10 = (0x8 + v3928)
   t11 = (v3939 & v3926)
   t12 = (v3928 >> 0x27)
   t13 = zext<?>(v4025)
   t14 = (v4026 << 0x27)
   t15 = (v3941 - v3889)
   t16 = (v4041 + v4034)
   t17 = (v4049 - v3959)
   t18 = (v4488 ^ v4484)
   t19 = (v4490 * v4484)
   t20 = (v4501 >> 0x3c)
   t21 = (v4510 >> 0x20)
   t22 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t23 = (v4528 ^ v4526)
   t24 = (v4530 * v4526)
   t25 = (v4541 >> 0x3c)
   t26 = (v4550 >> 0x20)
   t27 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t28 = (v4519 ^ v4497)
   t29 = (v4566 * v4484)
   t30 = (v4559 ^ v4537)
   t31 = (v4577 * v4526)
   t32 = (v4573 ^ v4584)
   t33 = (v4595 ^ v4588)
   t34 = (v4606 ^ v4604)
   t35 = (v4608 * v4604)
   t36 = (v4619 >> 0x3c)
   t37 = (v4628 >> 0x20)
   t38 = (v4630 >> (zext<64>(extract<7:0>(v4621)) & 0x3f))
   t39 = (v4637 ^ v4615)
   t40 = (v4644 * v4604)
   t41 = (v4651 ^ v4584)
   t42 = (v4662 ^ v4655)
   t43 = (v4664 | v4597)
   t44 = concat(0x0, ((v4706 == 1) ? 0x1 : 0x0))
   t45 = (v4727 ^ v4725)
   t46 = (v4729 * v4725)
   t47 = (v4740 >> 0x3c)
   t48 = (v4749 >> 0x20)
   t49 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t50 = (v4758 ^ v4736)
   t51 = (v4778 * v4725)
   t52 = (v4785 ^ v4584)
   t53 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
   t54 = (v4486 ^ v4823)
   t55 = (v4825 * v4823)
   t56 = (v4836 >> 0x3c)
   t57 = (v4845 >> 0x20)
   t58 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t59 = zext<?>(v4882)
   t60 = (v4854 ^ v4832)
   t61 = (v4903 * v4823)
   t62 = (v4910 ^ v4584)
   t63 = (v4914 - v4690)
   t64 = (v4929 + v4921)
   t65 = (v4931 * v4890)
   t66 = (v4981 + v4690)
   t67 = (v5066 - v4985)
   t68 = (v5365 - v4985)
   t69 = (v5383 + v5375)
   t70 = (v5490 - v4985)
   t71 = (v5854 - v4985)
   t72 = (v5888 + v5880)
   t73 = (v6234 - v4985)
   t74 = (v6281 + v6273)
   t75 = (v4985 + v3383)
   t76 = (v6323 + v6315)
   t77 = (v6433 * v6362)
   t78 = (v6751 * v6725)
   t79 = -(v6725)
   t80 = (v6795 + v6805)
   t81 = (v6832 - v6725)
   t82 = (v6840 + v6823)
   t83 = (v6904 + v6896)
   t84 = (v7444 * v7446)
   t85 = (v7452 * v7446)
   t86 = (v7446 - v7458)
   t87 = (v7437 * v7460)
   t88 = (v7458 + v7468)
   t89 = (v7448 - v7472)
   t90 = (v7454 - v7472)
   t91 = (v7460 - v7525)
   t92 = (v8049 * v4883)
   t93 = (v8043 - v8057)
   t94 = (v8069 + v8061)
   t95 = (v8091 + v8083)
   t96 = (v8113 + v8105)
   t97 = (v8135 + v8127)
   t98 = (v8157 + v8149)
   t99 = (v8171 + v8057)
  t100 = (v8219 + v6337)
  t101 = (v8235 + v8227)
  t102 = (v8421 * v8419)
  t103 = (v8427 >> 0x20)
  t104 = (v8436 >> 0x3c)
  t105 = (v8445 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
  t106 = (v9269 >> 0x3d)
  t107 = (v9369 * v9220)
  t108 = (v9377 ^ v9375)
  t109 = (v9381 * v9375)
  t110 = (v9392 >> 0x3c)
  t111 = (v9401 >> 0x20)
  t112 = (v9403 >> (zext<64>(extract<7:0>(v9394)) & 0x3f))
  t113 = (v9419 ^ v9417)
  t114 = (v9421 * v9417)
  t115 = (v9432 >> 0x3c)
  t116 = (v9441 >> 0x20)
  t117 = (v9443 >> (zext<64>(extract<7:0>(v9434)) & 0x3f))
  t118 = (v9410 ^ v9388)
  t119 = (v9457 * v9375)
  t120 = (v9450 ^ v9428)
  t121 = (v9468 * v9417)
  t122 = (v9475 ^ v9464)
  t123 = (v9486 ^ v9479)
  t124 = (v9521 ^ v9506)
  t125 = (v9523 * v9506)
  t126 = (v9534 >> 0x3c)
  t127 = (v9543 >> 0x20)
  t128 = (v9545 >> (zext<64>(extract<7:0>(v9536)) & 0x3f))
  t129 = (v9552 ^ v9530)
  t130 = (v9559 * v9506)
  t131 = (v9566 ^ v9464)
  t132 = (v9590 ^ v9570)
  t133 = (v9508 ^ v9610)
  t134 = (v9612 * v9610)
  t135 = (v9623 >> 0x3c)
  t136 = (v9632 >> 0x20)
  t137 = (v9634 >> (zext<64>(extract<7:0>(v9625)) & 0x3f))
  t138 = (v9641 ^ v9619)
  t139 = (v9648 * v9610)
  t140 = (v9655 ^ v9577)
  t141 = (v9990 ^ v9961)
  t142 = concat(0x0, ((v10004 == 1) ? 0x1 : 0x0))
  t143 = (v9999 | v9488)
  t144 = (v10534 | v10541)
  t145 = concat(0x0, ((v10548 == 0) ? 0x1 : 0x0))
  t146 = concat(0x0, (((v10548 == 0) ? 0x1 : 0x0) & 0xe))
  t147 = zext<?>(v10567)
  t148 = (v10568 | v10516)
  t149 = (v10588 * v10570)
  t150 = (v10594 + v10590)
  t151 = (v10596 * v8474)
  t152 = (v10869 & v9269)
  t153 = zext<?>(v10890)
  t154 = zext<?>(v10893)
  t155 = zext<?>(v10901)
  t156 = zext<?>(v10904)
  t157 = (v10912 >> 0x19)
  t158 = zext<?>(v10932)
  t159 = zext<?>(v10935)
  t160 = zext<?>(v10951)
  t161 = (v10952 << 0x19)
  t162 = (v10973 | v10905)
  t163 = zext<?>(v10987)
  t164 = (v10995 >> 0x32)
  t165 = concat(extract<63:16>(v10997), (extract<15:0>(v10997) + zext<?>(v11006)))
  t166 = zext<?>(v11021)
  t167 = (v11022 << 0x32)
  t168 = (v10980 & v11031)
  t169 = (v11033 | v11024)
  t170 = (v11049 - v11040)
  t171 = (v10541 | v9488)
  t172 = concat(0x0, ((v11071 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v11077)
  t174 = (v11051 * v11078)
  t175 = (v11085 + v11040)
  t176 = (v11141 - v11091)
  t177 = (v11188 * v11089)
  t178 = (v11215 + v11223)
  t179 = (v11237 + v11198)
  t180 = (v11268 * v11089)
  t181 = (v11295 + v11303)
  t182 = (v11315 + v11278)
  t183 = (v11348 - v11241)
  t184 = (v11360 - v11241)
  t185 = (v11241 + v11336)
  t186 = (v11340 - v11319)
  t187 = (v11395 - v11319)
  t188 = (v11319 + v11336)
  t189 = (v11336 - v11091)
  t190 = (v11418 + v11329)
  t191 = (v11091 + v11153)
  t192 = (v11426 - v11153)
  t193 = (v11450 + v11442)
  t194 = (v11460 + v11350)
  t195 = (v11367 - v11472)
  t196 = (v11484 + v11476)
  t197 = (v11375 + v11472)
  t198 = (v11494 + v11504)
  t199 = (v11516 + v11391)
  t200 = (v11402 - v11526)
  t201 = (v11538 + v11530)
  t202 = (v11410 + v11526)
  t203 = (v11548 + v11556)
  t204 = (v11711 ^ v11707)
  t205 = (v11713 * v11707)
  t206 = (v11724 >> 0x3c)
  t207 = (v11733 >> 0x20)
  t208 = (v11735 >> (zext<64>(extract<7:0>(v11726)) & 0x3f))
  t209 = (v11742 ^ v11720)
  t210 = (v11760 ^ v11758)
  t211 = (v11762 * v11758)
  t212 = (v11773 >> 0x3c)
  t213 = (v11782 >> 0x20)
  t214 = (v11784 >> (zext<64>(extract<7:0>(v11775)) & 0x3f))
  t215 = (v11756 * v11707)
  t216 = (v11791 ^ v11769)
  t217 = (v11802 * v11758)
  t218 = (v11815 ^ v11813)
  t219 = (v11817 * v11813)
  t220 = (v11828 >> 0x3c)
  t221 = (v11837 >> 0x20)
  t222 = (v11839 >> (zext<64>(extract<7:0>(v11830)) & 0x3f))
  t223 = (v11846 ^ v11824)
  t224 = (v11853 * v11813)
  t225 = (v11860 ^ v11809)
  t226 = (v11871 ^ v11864)
  t227 = (v11882 ^ v11880)
  t228 = (v11884 * v11880)
  t229 = (v11895 >> 0x3c)
  t230 = (v11904 >> 0x20)
  t231 = (v11906 >> (zext<64>(extract<7:0>(v11897)) & 0x3f))
  t232 = (v11913 ^ v11891)
  t233 = (v11920 * v11880)
  t234 = (v11927 ^ v11809)
  t235 = (v11938 ^ v11931)
  t236 = (v11798 ^ v11809)
  t237 = (v11965 + v11947)
  t238 = (v11940 | v11873)
  t239 = concat(0x0, ((v11987 == 1) ? 0x1 : 0x0))
  t240 = (v11993 ^ v11991)
  t241 = (v11995 * v11991)
  t242 = (v12006 >> 0x3c)
  t243 = (v12015 >> 0x20)
  t244 = (v12017 >> (zext<64>(extract<7:0>(v12008)) & 0x3f))
  t245 = (v12024 ^ v12002)
  t246 = (v12031 * v11991)
  t247 = (v12038 ^ v11809)
  t248 = concat(0x0, ((v12064 == 1) ? 0x1 : 0x0))
  t249 = (v12085 ^ v12083)
  t250 = (v12087 * v12083)
  t251 = (v12098 >> 0x3c)
  t252 = (v12107 >> 0x20)
  t253 = (v12109 >> (zext<64>(extract<7:0>(v12100)) & 0x3f))
  t254 = zext<?>(v12138)
  t255 = (v12116 ^ v12094)
  t256 = (v12146 * v12083)
  t257 = (v12153 ^ v9464)
  t258 = zext<?>(v12177)
  t259 = (v11967 * v12139)
  t260 = (v12213 - v12187)
  t261 = (v12225 + v12187)
  t262 = (v12250 - v12242)
  t263 = (v12260 + v12252)
  t264 = (v12262 * v12178)
  t265 = (v12270 + v12242)
  t266 = (v12364 - v12287)
  t267 = (v12378 - v12287)
  t268 = (v12380 - v12374)
  t269 = (v12436 + v12388)
  t270 = (v12468 + v12287)
  t271 = (v12478 - v12287)
  t272 = (v12480 - v12374)
  t273 = (v12504 - v12470)
  t274 = (v12496 - v12514)
  t275 = (v12526 + v12518)
  t276 = (v12470 + v10630)
  t277 = (v12536 + v12514)
  t278 = (v12552 + v12544)
  t279 = (v12585 * v12587)
  t280 = (v12587 - v12593)
  t281 = (v12191 * v12595)
  t282 = (v12593 + v12603)
  t283 = -(v12607)
  t284 = (v12603 + v12625)
  t285 = (v12595 - v12629)
  t286 = (v12589 - v12607)
  t287 = (v12655 - v12607)
  t288 = (v12607 + v12625)
  t289 = (v12645 - v12625)
  t290 = (v12662 - v12625)
  t291 = (v12672 * v12274)
  t292 = (v12670 + v12688)
  t293 = (v12637 - v12688)
  t294 = (v12680 - v12688)
  t295 = (v12692 + v12716)
  t296 = (v12708 - v12716)
  t297 = (v12736 + v12728)
  t298 = (v12746 + v12720)
  t299 = zext<?>(v12760)
  t300 = zext<?>(v12765)
  t301 = zext<?>(v12773)
  t302 = zext<?>(v12776)
  t303 = zext<?>(v12784)
  t304 = zext<?>(v12793)
  t305 = zext<?>(v12796)
  t306 = zext<?>(v12804)
  t307 = zext<?>(v12813)
  t308 = zext<?>(v12822)
  t309 = zext<?>(v12831)
  t310 = (v12839 >> 0x19)
  t311 = zext<?>(v12848)
  t312 = zext<?>(v12851)
  t313 = (v12859 >> 0x18)
  t314 = zext<?>(v12868)
  t315 = concat(0x0, (((~(v12885) & ~(v12889)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v12916)
  t317 = zext<?>(v12927)
  t318 = zext<?>(v12936)
  t319 = (v12937 << 0x19)
  t320 = (v12947 | v12832)
  t321 = zext<?>(v12961)
  t322 = zext<?>(v12969)
  t323 = (v12977 >> 0x32)
  t324 = (v12758 >> 0x31)
  t325 = zext<?>(v12993)
  t326 = concat(0x0, (((~(v13010) & ~(v13014)) == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v13018)
  t328 = zext<?>(v13027)
  t329 = concat(0x0, ((v13048 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v13052)
  t331 = zext<?>(v13060)
  t332 = zext<?>(v13068)
  t333 = concat(extract<63:16>(v12979), (extract<15:0>(v12979) + zext<?>(v13078)))
  t334 = zext<?>(v13118)
  t335 = (v12954 & v13127)
  t336 = zext<?>(v13136)
  t337 = (v13137 << 0x32)
  t338 = (v13129 | v13145)
  t339 = (v13159 & v13152)
  t340 = (v13152 >> 0x22)
  t341 = (v13175 * v13168)
  t342 = (v13181 * v13161)
  t343 = (v13183 + v13177)
  t344 = (v13206 | v12178)
  t345 = (v13241 + v13249)
  t346 = (v13251 * v13213)
  t347 = (v13268 - v13187)
  t348 = (v13270 * v13259)
  t349 = (v13278 + v13187)
  t350 = (v13266 & 0xffffffffffffff00)
  t351 = (v13314 | v13321)
  t352 = (v13330 * v13323)
  t353 = (v13323 - v13282)
  t354 = (v13332 - v13282)
  t355 = (v13282 + v13346)
  t356 = (v13350 - v13346)
  t357 = (v13401 - v13399)
  t358 = (v13415 * v13399)
  t359 = (v13417 - v13411)
  t360 = (v13421 * v12178)
  t361 = (v13429 + v13411)
  t362 = (v13399 + v13433)
  t363 = -(v13433)
  t364 = (v13457 + v13441)
  t365 = (v13480 * v10570)
  t366 = (v13486 + v13482)
  t367 = (v13488 * v10669)
  t368 = (v13511 * v13249)
  t369 = (v13513 + v13241)
  t370 = (v13517 - v13253)
  t371 = (v13549 - v13253)
  t372 = (v13541 - v13253)
  t373 = (v13253 + v13231)
  t374 = (v13587 - v13603)
  t375 = (v13595 + v13603)
  t376 = (v13623 + v13615)
  t377 = (v13670 * v13259)
  t378 = (v13682 * v13684)
  t379 = (v13684 + v13660)
  t380 = (v13686 + v13660)
  t381 = (v13690 - v13678)
  t382 = (v13698 - v13678)
  t383 = (v13678 + v13292)
  t384 = (v13714 - v13730)
  t385 = (v13722 + v13730)
  t386 = (v13750 + v13742)
  t387 = (v13903 * v13905)
  t388 = (v14042 * v14044)
  t389 = -(v14046)
  t390 = (v14034 - v14046)
  t391 = (v14086 | v14088)
  t392 = (v14070 - v14082)
  t393 = (v14097 * v14090)
  t394 = (v14060 + v14082)
  t395 = (v14117 - v14082)
  t396 = (v14109 + v14105)
  t397 = (v14119 - v14105)
  t398 = (v14143 + v14127)
  t399 = (v14255 - v14253)
  t400 = (v14265 + v14257)
  t401 = (v14267 * v14088)
  t402 = (v14275 + v14253)
  t403 = (v14287 - v14279)
  t404 = (v14303 - v14279)
  t405 = (v14305 - v14299)
  t406 = (v14323 + v14321)
  t407 = (v12457 - v14279)
  t408 = (v14337 - v14299)
  t409 = (v14361 + v14353)
  t410 = (v14279 + v10630)
  t411 = (v14371 + v14299)
  t412 = (v14395 + v14387)
  t413 = (v14428 * v14044)
  t414 = (v14434 * v14044)
  t415 = (v14440 + v14436)
  t416 = (v14436 - v14450)
  t417 = (v14462 + v14454)
  t418 = (v14464 * v14088)
  t419 = (v14454 - v14472)
  t420 = (v14484 + v14476)
  t421 = (v14476 - v14494)
  t422 = (v14506 + v14498)
  t423 = (v14528 + v14520)
  t424 = (v14520 - v14538)
  t425 = (v14550 + v14542)
  t426 = (v14430 + v10682)
  t427 = (v14564 + v14450)
  t428 = (v14572 + v14472)
  t429 = (v14580 + v14494)
  t430 = (v14596 + v14538)
  t431 = (v14620 + v14612)
  t432 = (v14622 + v12566)
  t433 = zext<?>(v14850)
  t434 = zext<?>(v14853)
  t435 = (v14848 << 0x32)
  t436 = (v14856 | v14722)
  t437 = (v14872 * v14870)
  t438 = (v14878 >> 0x20)
  t439 = (v14887 >> 0x3c)
  t440 = (v14880 >> (zext<64>(extract<7:0>(v14889)) & 0x3f))
  t441 = (v14896 ^ v14874)
  t442 = (v14903 * v14870)
  t443 = (v14910 ^ v14863)
  t444 = (v14921 * v14914)
  t445 = (v14927 ^ v14863)
  t446 = (v14929 ^ v14923)
  t447 = (v14943 * v14914)
  t448 = (v14949 - v14945)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2056)
  t478 = extract<55:48>(v2056)
  t479 = extract<47:40>(v2056)
  t480 = extract<39:32>(v2056)
  t481 = extract<31:24>(v2056)
  t482 = extract<23:16>(v2056)
  t483 = extract<15:8>(v2056)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2055)
  t499 = extract<55:48>(v2055)
  t500 = extract<47:40>(v2055)
  t501 = extract<39:32>(v2055)
  t502 = extract<31:24>(v2055)
  t503 = extract<23:16>(v2055)
  t504 = extract<15:8>(v2055)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2403)
  t513 = extract<55:48>(v2403)
  t514 = extract<47:40>(v2403)
  t515 = extract<39:32>(v2403)
  t516 = extract<31:24>(v2403)
  t517 = extract<23:16>(v2403)
  t518 = extract<15:8>(v2403)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v3396)
  t534 = extract<55:48>(v3396)
  t535 = extract<47:40>(v3396)
  t536 = extract<39:32>(v3396)
  t537 = extract<31:24>(v3396)
  t538 = extract<23:16>(v3396)
  t539 = extract<15:8>(v3396)
  t540 = extract<63:56>(v3435)
  t541 = extract<55:48>(v3435)
  t542 = extract<47:40>(v3435)
  t543 = extract<39:32>(v3435)
  t544 = extract<31:24>(v3435)
  t545 = extract<23:16>(v3435)
  t546 = extract<15:8>(v3435)
  t547 = extract<63:56>(v3448)
  t548 = extract<55:48>(v3448)
  t549 = extract<47:40>(v3448)
  t550 = extract<39:32>(v3448)
  t551 = extract<31:24>(v3448)
  t552 = extract<23:16>(v3448)
  t553 = extract<15:8>(v3448)
  t554 = extract<63:56>(v3461)
  t555 = extract<55:48>(v3461)
  t556 = extract<47:40>(v3461)
  t557 = extract<39:32>(v3461)
  t558 = extract<31:24>(v3461)
  t559 = extract<23:16>(v3461)
  t560 = extract<15:8>(v3461)
  t561 = extract<63:56>(v3526)
  t562 = extract<55:48>(v3526)
  t563 = extract<47:40>(v3526)
  t564 = extract<39:32>(v3526)
  t565 = extract<31:24>(v3526)
  t566 = extract<23:16>(v3526)
  t567 = extract<15:8>(v3526)
  t568 = extract<63:56>(v3539)
  t569 = extract<55:48>(v3539)
  t570 = extract<47:40>(v3539)
  t571 = extract<39:32>(v3539)
  t572 = extract<31:24>(v3539)
  t573 = extract<23:16>(v3539)
  t574 = extract<15:8>(v3539)
  t575 = extract<63:56>(v3578)
  t576 = extract<55:48>(v3578)
  t577 = extract<47:40>(v3578)
  t578 = extract<39:32>(v3578)
  t579 = extract<31:24>(v3578)
  t580 = extract<23:16>(v3578)
  t581 = extract<15:8>(v3578)
  t582 = (v3941 - v3932)
  t583 = (extract<31:0>(v4010) + zext<?>(v4019))
  t584 = (v4789 - v4796)
  t585 = (extract<31:0>(v4821) & extract<31:0>(v4723))
  t586 = extract<63:56>(v4883)
  t587 = extract<55:48>(v4883)
  t588 = extract<47:40>(v4883)
  t589 = extract<39:32>(v4883)
  t590 = extract<31:24>(v4882)
  t591 = extract<23:16>(v4882)
  t592 = extract<15:8>(v4882)
  t593 = extract<63:56>(v6337)
  t594 = extract<55:48>(v6337)
  t595 = extract<47:40>(v6337)
  t596 = extract<39:32>(v6337)
  t597 = extract<31:24>(v6337)
  t598 = extract<23:16>(v6337)
  t599 = extract<15:8>(v6337)
  t600 = extract<63:56>(v6345)
  t601 = extract<55:48>(v6345)
  t602 = extract<47:40>(v6345)
  t603 = extract<39:32>(v6345)
  t604 = extract<31:24>(v6345)
  t605 = extract<23:16>(v6345)
  t606 = extract<15:8>(v6345)
  t607 = extract<63:56>(v6457)
  t608 = extract<55:48>(v6457)
  t609 = extract<47:40>(v6457)
  t610 = extract<39:32>(v6457)
  t611 = extract<31:24>(v6457)
  t612 = extract<23:16>(v6457)
  t613 = extract<15:8>(v6457)
  t614 = extract<63:56>(v6677)
  t615 = extract<55:48>(v6677)
  t616 = extract<47:40>(v6677)
  t617 = extract<39:32>(v6677)
  t618 = extract<31:24>(v6677)
  t619 = extract<23:16>(v6677)
  t620 = extract<15:8>(v6677)
  t621 = extract<63:56>(v6708)
  t622 = extract<55:48>(v6708)
  t623 = extract<47:40>(v6708)
  t624 = extract<39:32>(v6708)
  t625 = extract<31:24>(v6708)
  t626 = extract<23:16>(v6708)
  t627 = extract<15:8>(v6708)
  t628 = extract<63:56>(v6918)
  t629 = extract<55:48>(v6918)
  t630 = extract<47:40>(v6918)
  t631 = extract<39:32>(v6918)
  t632 = extract<31:24>(v6918)
  t633 = extract<23:16>(v6918)
  t634 = extract<15:8>(v6918)
  t635 = extract<63:56>(v7046)
  t636 = extract<55:48>(v7046)
  t637 = extract<47:40>(v7046)
  t638 = extract<39:32>(v7046)
  t639 = extract<31:24>(v7046)
  t640 = extract<23:16>(v7046)
  t641 = extract<15:8>(v7046)
  t642 = extract<63:56>(v7077)
  t643 = extract<55:48>(v7077)
  t644 = extract<47:40>(v7077)
  t645 = extract<39:32>(v7077)
  t646 = extract<31:24>(v7077)
  t647 = extract<23:16>(v7077)
  t648 = extract<15:8>(v7077)
  t649 = extract<63:56>(v7565)
  t650 = extract<55:48>(v7565)
  t651 = extract<47:40>(v7565)
  t652 = extract<39:32>(v7565)
  t653 = extract<31:24>(v7565)
  t654 = extract<23:16>(v7565)
  t655 = extract<15:8>(v7565)
  t656 = extract<63:56>(v8307)
  t657 = extract<55:48>(v8307)
  t658 = extract<47:40>(v8307)
  t659 = extract<39:32>(v8307)
  t660 = extract<31:24>(v8307)
  t661 = extract<23:16>(v8307)
  t662 = extract<15:8>(v8307)
  t663 = extract<63:56>(v8283)
  t664 = extract<55:48>(v8283)
  t665 = extract<47:40>(v8283)
  t666 = extract<39:32>(v8283)
  t667 = extract<31:24>(v8283)
  t668 = extract<23:16>(v8283)
  t669 = extract<15:8>(v8283)
  t670 = extract<63:56>(v8291)
  t671 = extract<55:48>(v8291)
  t672 = extract<47:40>(v8291)
  t673 = extract<39:32>(v8291)
  t674 = extract<31:24>(v8291)
  t675 = extract<23:16>(v8291)
  t676 = extract<15:8>(v8291)
  t677 = extract<63:56>(v8323)
  t678 = extract<55:48>(v8323)
  t679 = extract<47:40>(v8323)
  t680 = extract<39:32>(v8323)
  t681 = extract<31:24>(v8323)
  t682 = extract<23:16>(v8323)
  t683 = extract<15:8>(v8323)
  t684 = extract<63:56>(v8321)
  t685 = extract<55:48>(v8321)
  t686 = extract<47:40>(v8321)
  t687 = extract<39:32>(v8321)
  t688 = extract<31:24>(v8321)
  t689 = extract<23:16>(v8321)
  t690 = extract<15:8>(v8321)
  t691 = extract<63:56>(v8438)
  t692 = extract<55:48>(v8438)
  t693 = extract<47:40>(v8438)
  t694 = extract<39:32>(v8438)
  t695 = extract<31:24>(v8438)
  t696 = extract<23:16>(v8438)
  t697 = extract<15:8>(v8438)
  t698 = extract<63:56>(v8423)
  t699 = extract<55:48>(v8423)
  t700 = extract<47:40>(v8423)
  t701 = extract<39:32>(v8423)
  t702 = extract<31:24>(v8423)
  t703 = extract<23:16>(v8423)
  t704 = extract<15:8>(v8423)
  t705 = extract<63:56>(v8480)
  t706 = extract<55:48>(v8480)
  t707 = extract<47:40>(v8480)
  t708 = extract<39:32>(v8480)
  t709 = extract<31:24>(v8480)
  t710 = extract<23:16>(v8480)
  t711 = extract<15:8>(v8480)
  t712 = extract<63:56>(v8477)
  t713 = extract<55:48>(v8477)
  t714 = extract<47:40>(v8477)
  t715 = extract<39:32>(v8477)
  t716 = extract<31:24>(v8477)
  t717 = extract<23:16>(v8477)
  t718 = extract<15:8>(v8477)
  t719 = extract<63:56>(v8471)
  t720 = extract<55:48>(v8471)
  t721 = extract<47:40>(v8471)
  t722 = extract<39:32>(v8471)
  t723 = extract<31:24>(v8471)
  t724 = extract<23:16>(v8471)
  t725 = extract<15:8>(v8471)
  t726 = extract<63:56>(v8301)
  t727 = extract<55:48>(v8301)
  t728 = extract<47:40>(v8301)
  t729 = extract<39:32>(v8301)
  t730 = extract<31:24>(v8301)
  t731 = extract<23:16>(v8301)
  t732 = extract<15:8>(v8301)
  t733 = extract<63:56>(v8305)
  t734 = extract<55:48>(v8305)
  t735 = extract<47:40>(v8305)
  t736 = extract<39:32>(v8305)
  t737 = extract<31:24>(v8305)
  t738 = extract<23:16>(v8305)
  t739 = extract<15:8>(v8305)
  t740 = extract<63:56>(v8483)
  t741 = extract<55:48>(v8483)
  t742 = extract<47:40>(v8483)
  t743 = extract<39:32>(v8483)
  t744 = extract<31:24>(v8483)
  t745 = extract<23:16>(v8483)
  t746 = extract<15:8>(v8483)
  t747 = extract<63:56>(v8313)
  t748 = extract<55:48>(v8313)
  t749 = extract<47:40>(v8313)
  t750 = extract<39:32>(v8313)
  t751 = extract<31:24>(v8313)
  t752 = extract<23:16>(v8313)
  t753 = extract<15:8>(v8313)
  t754 = extract<63:56>(v8831)
  t755 = extract<55:48>(v8831)
  t756 = extract<47:40>(v8831)
  t757 = extract<39:32>(v8831)
  t758 = extract<31:24>(v8831)
  t759 = extract<23:16>(v8831)
  t760 = extract<15:8>(v8831)
  t761 = extract<63:56>(v8474)
  t762 = extract<55:48>(v8474)
  t763 = extract<47:40>(v8474)
  t764 = extract<39:32>(v8474)
  t765 = extract<31:24>(v8474)
  t766 = extract<23:16>(v8474)
  t767 = extract<15:8>(v8474)
  t768 = extract<63:56>(v8327)
  t769 = extract<55:48>(v8327)
  t770 = extract<47:40>(v8327)
  t771 = extract<39:32>(v8327)
  t772 = extract<31:24>(v8327)
  t773 = extract<23:16>(v8327)
  t774 = extract<15:8>(v8327)
  t775 = extract<63:56>(v9220)
  t776 = extract<55:48>(v9220)
  t777 = extract<47:40>(v9220)
  t778 = extract<39:32>(v9220)
  t779 = extract<31:24>(v9220)
  t780 = extract<23:16>(v9220)
  t781 = extract<15:8>(v9220)
  t782 = extract<63:56>(v9269)
  t783 = extract<55:48>(v9269)
  t784 = extract<47:40>(v9269)
  t785 = extract<39:32>(v9269)
  t786 = extract<31:24>(v9269)
  t787 = extract<23:16>(v9269)
  t788 = extract<15:8>(v9269)
  t789 = extract<63:56>(v9339)
  t790 = extract<55:48>(v9339)
  t791 = extract<47:40>(v9339)
  t792 = extract<39:32>(v9339)
  t793 = extract<31:24>(v9339)
  t794 = extract<23:16>(v9339)
  t795 = extract<15:8>(v9339)
  t796 = extract<63:56>(v9488)
  t797 = extract<55:48>(v9488)
  t798 = extract<47:40>(v9488)
  t799 = extract<39:32>(v9488)
  t800 = extract<31:24>(v9488)
  t801 = extract<23:16>(v9488)
  t802 = extract<15:8>(v9488)
  t803 = extract<63:56>(v9379)
  t804 = extract<55:48>(v9379)
  t805 = extract<47:40>(v9379)
  t806 = extract<39:32>(v9379)
  t807 = extract<31:24>(v9379)
  t808 = extract<23:16>(v9379)
  t809 = extract<15:8>(v9379)
  t810 = extract<63:56>(v9464)
  t811 = extract<55:48>(v9464)
  t812 = extract<47:40>(v9464)
  t813 = extract<39:32>(v9464)
  t814 = extract<31:24>(v9464)
  t815 = extract<23:16>(v9464)
  t816 = extract<15:8>(v9464)
  t817 = extract<63:56>(v9592)
  t818 = extract<55:48>(v9592)
  t819 = extract<47:40>(v9592)
  t820 = extract<39:32>(v9592)
  t821 = extract<31:24>(v9592)
  t822 = extract<23:16>(v9592)
  t823 = extract<15:8>(v9592)
  t824 = (((v10548 == 0) ? 0x1 : 0x0) & 0xe)
  t825 = zext<?>(v10566)
  t826 = extract<63:56>(v10570)
  t827 = extract<55:48>(v10570)
  t828 = extract<47:40>(v10570)
  t829 = extract<39:32>(v10570)
  t830 = extract<31:24>(v10570)
  t831 = extract<23:16>(v10570)
  t832 = extract<15:8>(v10570)
  t833 = extract<63:56>(v10615)
  t834 = extract<55:48>(v10615)
  t835 = extract<47:40>(v10615)
  t836 = extract<39:32>(v10615)
  t837 = extract<31:24>(v10615)
  t838 = extract<23:16>(v10615)
  t839 = extract<15:8>(v10615)
  t840 = extract<63:56>(v10643)
  t841 = extract<55:48>(v10643)
  t842 = extract<47:40>(v10643)
  t843 = extract<39:32>(v10643)
  t844 = extract<31:24>(v10643)
  t845 = extract<23:16>(v10643)
  t846 = extract<15:8>(v10643)
  t847 = extract<63:56>(v10656)
  t848 = extract<55:48>(v10656)
  t849 = extract<47:40>(v10656)
  t850 = extract<39:32>(v10656)
  t851 = extract<31:24>(v10656)
  t852 = extract<23:16>(v10656)
  t853 = extract<15:8>(v10656)
  t854 = extract<63:56>(v10669)
  t855 = extract<55:48>(v10669)
  t856 = extract<47:40>(v10669)
  t857 = extract<39:32>(v10669)
  t858 = extract<31:24>(v10669)
  t859 = extract<23:16>(v10669)
  t860 = extract<15:8>(v10669)
  t861 = extract<63:56>(v10695)
  t862 = extract<55:48>(v10695)
  t863 = extract<47:40>(v10695)
  t864 = extract<39:32>(v10695)
  t865 = extract<31:24>(v10695)
  t866 = extract<23:16>(v10695)
  t867 = extract<15:8>(v10695)
  t868 = extract<63:56>(v10736)
  t869 = extract<55:48>(v10736)
  t870 = extract<47:40>(v10736)
  t871 = extract<39:32>(v10736)
  t872 = extract<31:24>(v10736)
  t873 = extract<23:16>(v10736)
  t874 = extract<15:8>(v10736)
  t875 = extract<63:56>(v10775)
  t876 = extract<55:48>(v10775)
  t877 = extract<47:40>(v10775)
  t878 = extract<39:32>(v10775)
  t879 = extract<31:24>(v10775)
  t880 = extract<23:16>(v10775)
  t881 = extract<15:8>(v10775)
  t882 = extract<63:56>(v10814)
  t883 = extract<55:48>(v10814)
  t884 = extract<47:40>(v10814)
  t885 = extract<39:32>(v10814)
  t886 = extract<31:24>(v10814)
  t887 = extract<23:16>(v10814)
  t888 = extract<15:8>(v10814)
  t889 = extract<31:0>(v10708)
  t890 = (v10890 & 0x1ffffff)
  t891 = extract<31:0>((0x8 + v10708))
  t892 = (v10901 & 0x1ffffff)
  t893 = extract<63:56>(v10708)
  t894 = extract<55:48>(v10708)
  t895 = extract<47:40>(v10708)
  t896 = extract<39:32>(v10708)
  t897 = extract<31:24>(v10708)
  t898 = extract<23:16>(v10708)
  t899 = extract<15:8>(v10708)
  t900 = extract<31:0>(v10925)
  t901 = (v10932 & 0x1ffffff)
  t902 = (v10904 - v10893)
  t903 = (extract<31:0>(v10925) + zext<?>(v10945))
  t904 = extract<63:56>(v10881)
  t905 = extract<55:48>(v10881)
  t906 = extract<47:40>(v10881)
  t907 = extract<39:32>(v10881)
  t908 = extract<31:24>(v10881)
  t909 = extract<23:16>(v10881)
  t910 = extract<15:8>(v10881)
  t911 = (v10951 & 0x1ffffff)
  t912 = (v10987 - v10935)
  t913 = (extract<15:0>(v10997) + zext<?>(v11006))
  t914 = zext<?>(v11020)
  t915 = (extract<31:0>(v11075) & extract<31:0>(v11073))
  t916 = extract<63:56>(v11947)
  t917 = extract<55:48>(v11947)
  t918 = extract<47:40>(v11947)
  t919 = extract<39:32>(v11947)
  t920 = extract<31:24>(v11947)
  t921 = extract<23:16>(v11947)
  t922 = extract<15:8>(v11947)
  t923 = (v12042 - v12049)
  t924 = (extract<31:0>(v12081) & extract<31:0>(v11989))
  t925 = extract<63:56>(v12157)
  t926 = extract<55:48>(v12157)
  t927 = extract<47:40>(v12157)
  t928 = extract<39:32>(v12157)
  t929 = extract<31:24>(v12157)
  t930 = extract<23:16>(v12157)
  t931 = extract<15:8>(v12157)
  t932 = (v11077 & 0x1)
  t933 = extract<63:56>(v12139)
  t934 = extract<55:48>(v12139)
  t935 = extract<47:40>(v12139)
  t936 = extract<39:32>(v12139)
  t937 = extract<31:24>(v12138)
  t938 = extract<23:16>(v12138)
  t939 = extract<15:8>(v12138)
  t940 = extract<63:56>(v12178)
  t941 = extract<55:48>(v12178)
  t942 = extract<47:40>(v12178)
  t943 = extract<39:32>(v12178)
  t944 = extract<31:24>(v12177)
  t945 = extract<23:16>(v12177)
  t946 = extract<15:8>(v12177)
  t947 = extract<63:56>(v12566)
  t948 = extract<55:48>(v12566)
  t949 = extract<47:40>(v12566)
  t950 = extract<39:32>(v12566)
  t951 = extract<31:24>(v12566)
  t952 = extract<23:16>(v12566)
  t953 = extract<15:8>(v12566)
  t954 = extract<31:0>(v12758)
  t955 = (v12760 & 0x1ffffff)
  t956 = (v12773 & 0xecf2d3)
  t957 = (v12776 + v12776)
  t958 = extract<31:0>((0x1ecf2d3 + v12758))
  t959 = (v12793 & 0x1ffffff)
  t960 = -(v12784)
  t961 = (v12804 + extract<31:0>(v12758))
  t962 = (v12813 + 0x1ecf2d3)
  t963 = (v12822 & 0x1ffffff)
  t964 = extract<31:0>(v12841)
  t965 = (v12848 & 0x1ffffff)
  t966 = (extract<31:0>(v12861) & 0xa7b86b)
  t967 = (v12831 - v12796)
  t968 = (v12796 - v12765)
  t969 = ((extract<31:0>(v12841) + 0x53dc35) + zext<?>(v12910))
  t970 = (v12916 - v12868)
  t971 = (v12927 - extract<31:0>(v12891))
  t972 = (v12936 & 0x1ffffff)
  t973 = (v12916 & 0x1ffffff)
  t974 = (extract<31:0>(v12986) & 0x494)
  t975 = (v12961 - v12969)
  t976 = (v12868 + extract<31:0>(v12891))
  t977 = -(v13018)
  t978 = (v13027 & 0x1ffffff)
  t979 = (extract<31:0>(v13050) & extract<31:0>(v12891))
  t980 = (v13052 | extract<31:0>(v13016))
  t981 = (v13060 | v12993)
  t982 = (v12969 - v12851)
  t983 = extract<63:56>(v13086)
  t984 = extract<55:48>(v13086)
  t985 = extract<47:40>(v13086)
  t986 = extract<39:32>(v13086)
  t987 = extract<31:24>(v13086)
  t988 = extract<23:16>(v13086)
  t989 = extract<15:8>(v13086)
  t990 = extract<63:56>(v12750)
  t991 = extract<55:48>(v12750)
  t992 = extract<47:40>(v12750)
  t993 = extract<39:32>(v12750)
  t994 = extract<31:24>(v12750)
  t995 = extract<23:16>(v12750)
  t996 = extract<15:8>(v12750)
  t997 = (extract<31:0>(v13099) - v13068)
  t998 = (v13118 + 0x24a)
  t999 = extract<63:56>(v13380)
  t1000 = extract<55:48>(v13380)
  t1001 = extract<47:40>(v13380)
  t1002 = extract<39:32>(v13380)
  t1003 = extract<31:24>(v13380)
  t1004 = extract<23:16>(v13380)
  t1005 = extract<15:8>(v13380)
  t1006 = extract<63:56>(v13461)
  t1007 = extract<55:48>(v13461)
  t1008 = extract<47:40>(v13461)
  t1009 = extract<39:32>(v13461)
  t1010 = extract<31:24>(v13461)
  t1011 = extract<23:16>(v13461)
  t1012 = extract<15:8>(v13461)
  t1013 = extract<63:56>(v13496)
  t1014 = extract<55:48>(v13496)
  t1015 = extract<47:40>(v13496)
  t1016 = extract<39:32>(v13496)
  t1017 = extract<31:24>(v13496)
  t1018 = extract<23:16>(v13496)
  t1019 = extract<15:8>(v13496)
  t1020 = extract<63:56>(v13639)
  t1021 = extract<55:48>(v13639)
  t1022 = extract<47:40>(v13639)
  t1023 = extract<39:32>(v13639)
  t1024 = extract<31:24>(v13639)
  t1025 = extract<23:16>(v13639)
  t1026 = extract<15:8>(v13639)
  t1027 = extract<63:56>(v13764)
  t1028 = extract<55:48>(v13764)
  t1029 = extract<47:40>(v13764)
  t1030 = extract<39:32>(v13764)
  t1031 = extract<31:24>(v13764)
  t1032 = extract<23:16>(v13764)
  t1033 = extract<15:8>(v13764)
  t1034 = extract<63:56>(v13915)
  t1035 = extract<55:48>(v13915)
  t1036 = extract<47:40>(v13915)
  t1037 = extract<39:32>(v13915)
  t1038 = extract<31:24>(v13915)
  t1039 = extract<23:16>(v13915)
  t1040 = extract<15:8>(v13915)
  t1041 = extract<63:56>(v13934)
  t1042 = extract<55:48>(v13934)
  t1043 = extract<47:40>(v13934)
  t1044 = extract<39:32>(v13934)
  t1045 = extract<31:24>(v13934)
  t1046 = extract<23:16>(v13934)
  t1047 = extract<15:8>(v13934)
  t1048 = extract<63:56>(v14147)
  t1049 = extract<55:48>(v14147)
  t1050 = extract<47:40>(v14147)
  t1051 = extract<39:32>(v14147)
  t1052 = extract<31:24>(v14147)
  t1053 = extract<23:16>(v14147)
  t1054 = extract<15:8>(v14147)
  t1055 = extract<63:56>(v14409)
  t1056 = extract<55:48>(v14409)
  t1057 = extract<47:40>(v14409)
  t1058 = extract<39:32>(v14409)
  t1059 = extract<31:24>(v14409)
  t1060 = extract<23:16>(v14409)
  t1061 = extract<15:8>(v14409)
  t1062 = extract<63:56>(v14702)
  t1063 = extract<55:48>(v14702)
  t1064 = extract<47:40>(v14702)
  t1065 = extract<39:32>(v14702)
  t1066 = extract<31:24>(v14702)
  t1067 = extract<23:16>(v14702)
  t1068 = extract<15:8>(v14702)
  t1069 = extract<63:56>(v14678)
  t1070 = extract<55:48>(v14678)
  t1071 = extract<47:40>(v14678)
  t1072 = extract<39:32>(v14678)
  t1073 = extract<31:24>(v14678)
  t1074 = extract<23:16>(v14678)
  t1075 = extract<15:8>(v14678)
  t1076 = extract<63:56>(v14700)
  t1077 = extract<55:48>(v14700)
  t1078 = extract<47:40>(v14700)
  t1079 = extract<39:32>(v14700)
  t1080 = extract<31:24>(v14700)
  t1081 = extract<23:16>(v14700)
  t1082 = extract<15:8>(v14700)
  t1083 = extract<63:56>(v14686)
  t1084 = extract<55:48>(v14686)
  t1085 = extract<47:40>(v14686)
  t1086 = extract<39:32>(v14686)
  t1087 = extract<31:24>(v14686)
  t1088 = extract<23:16>(v14686)
  t1089 = extract<15:8>(v14686)
  t1090 = extract<63:56>(v14718)
  t1091 = extract<55:48>(v14718)
  t1092 = extract<47:40>(v14718)
  t1093 = extract<39:32>(v14718)
  t1094 = extract<31:24>(v14718)
  t1095 = extract<23:16>(v14718)
  t1096 = extract<15:8>(v14718)
  t1097 = extract<63:56>(v14708)
  t1098 = extract<55:48>(v14708)
  t1099 = extract<47:40>(v14708)
  t1100 = extract<39:32>(v14708)
  t1101 = extract<31:24>(v14708)
  t1102 = extract<23:16>(v14708)
  t1103 = extract<15:8>(v14708)
  t1104 = extract<63:56>(v14716)
  t1105 = extract<55:48>(v14716)
  t1106 = extract<47:40>(v14716)
  t1107 = extract<39:32>(v14716)
  t1108 = extract<31:24>(v14716)
  t1109 = extract<23:16>(v14716)
  t1110 = extract<15:8>(v14716)
  t1111 = extract<31:0>(v14672)
  t1112 = extract<31:0>(v14666)
  t1113 = extract<7:0>(v14945)
  t1114 = (0x2 * extract<7:0>(v14945))
  t1115 = (0x3 * extract<7:0>(v14945))
  t1116 = (0x4 * extract<7:0>(v14945))
  t1117 = (0x5 * extract<7:0>(v14945))
  t1118 = (0x6 * extract<7:0>(v14945))
  t1119 = (0x7 * extract<7:0>(v14945))
  t1120 = (0x8 * extract<7:0>(v14945))
  t1121 = (0x9 * extract<7:0>(v14945))
  t1122 = (0xa * extract<7:0>(v14945))
  t1123 = (0xb * extract<7:0>(v14945))
  t1124 = (0xc * extract<7:0>(v14945))
  t1125 = (0xd * extract<7:0>(v14945))
  t1126 = (0xe * extract<7:0>(v14945))
  t1127 = (0xf * extract<7:0>(v14945))
  t1128 = (0x10 * extract<7:0>(v14945))
  t1129 = (0x11 * extract<7:0>(v14945))
  t1130 = (0x12 * extract<7:0>(v14945))
  t1131 = (0x13 * extract<7:0>(v14945))
  t1132 = (0x14 * extract<7:0>(v14945))
  t1133 = (0x15 * extract<7:0>(v14945))
  t1134 = (0x16 * extract<7:0>(v14945))
  t1135 = (0x17 * extract<7:0>(v14945))
  t1136 = (0x18 * extract<7:0>(v14945))
  t1137 = (0x19 * extract<7:0>(v14945))
  t1138 = (0x1a * extract<7:0>(v14945))
  t1139 = (0x1b * extract<7:0>(v14945))
  t1140 = (0x1c * extract<7:0>(v14945))
  t1141 = (0x1d * extract<7:0>(v14945))
  t1142 = (0x1e * extract<7:0>(v14945))
  t1143 = (0x1f * extract<7:0>(v14945))
  t1144 = (0x20 * extract<7:0>(v14945))
  t1145 = (0x21 * extract<7:0>(v14945))
  t1146 = (0x22 * extract<7:0>(v14945))
  t1147 = (0x23 * extract<7:0>(v14945))
  t1148 = (0x24 * extract<7:0>(v14945))
  t1149 = (0x25 * extract<7:0>(v14945))
  t1150 = (0x26 * extract<7:0>(v14945))
  t1151 = (0x27 * extract<7:0>(v14945))
  t1152 = (0x28 * extract<7:0>(v14945))
  t1153 = (0x29 * extract<7:0>(v14945))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dc79ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14121c308: mov rbp, rsp
    rbp = v2770;

    // 0x14121c312: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14121c35a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14121c37f: mov r14, rcx
    r14 = v2909;

    // 0x14121c394: mov rdx, rcx
    rdx = v2924;

    // 0x14121c397: mov rdi, rcx
    rdi = v2924;

    // 0x14121c39a: xor rdx, rax
    rdx = v2926;

    // 0x14121c3a1: mov rcx, rdx
    rcx = v2939;

    // 0x14121c3a8: mov r9, rdx
    r9 = v2939;

    // 0x14121c3bf: mov rdx, rdi
    rdx = v2930;

    // 0x14121c3c2: mov r8, rdi
    r8 = v2930;

    // 0x14121c3c5: xor rdx, rsi
    rdx = v2975;

    // 0x14121c3cc: mov rcx, rdx
    rcx = v2988;

    // 0x14121c3d3: mov r11, rdx
    r11 = v2988;

    // 0x14121c3e1: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14121c407: sub rsi, rax
    rsi = t1;

    // 0x14121c411: lea rdi, [rsi + rcx]
    rdi = t2;

    // 0x14121c415: sub rdi, rdx
    rdi = t3;

    // 0x14121c43e: mov rbx, r8
    rbx = v2979;

    // 0x14121c445: xor rbx, r9
    rbx = v3101;

    // 0x14121c44c: mov rcx, rbx
    rcx = v3123;

    // 0x14121c453: mov r15, rbx
    r15 = v3123;

    // 0x14121c488: or rcx, r10
    rcx = v3081;

    // 0x14121c498: mov r10, r8
    r10 = v2979;

    // 0x14121c49b: xor r10, r9
    r10 = v3226;

    // 0x14121c4a2: mov rcx, r10
    rcx = v3237;

    // 0x14121c4a9: mov r15, r10
    r15 = v3237;

    // 0x14121c4ec: add rsi, r11
    rsi = t4;

    // 0x14121c4ef: sub rsi, rdx
    rsi = t5;

    // 0x14121c4f2: add rdx, rax
    rdx = t6;

    // 0x14121c4f5: imul rdi, r8
    rdi = v3057;

    // 0x14121c4f9: sub rsi, rdi
    rsi = t7;

    // 0x14121c4fc: add rdx, rdi
    rdx = t8;

    // 0x14121c503: add rdx, rsi
    rdx = v3363;

    // 0x14121c506: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14121c511: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14121c532: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14121c53e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14121c547: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14121c556: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14121c562: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14121c58f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14121c59e: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14121c5cb: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14121c64d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x14121c67f: mov r13, rcx
    r13 = v3739;

    // 0x14121c6b0: mov rax, rsi
    rax = v3474;

    // 0x14121c6e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3448;

    // 0x14121c6e8: mov r9, rdi
    r9 = v3928;

    // 0x14121c6eb: and r9, rsi
    r9 = t9;

    // 0x14121c6ee: lea r10, [rdi + 8]
    r10 = t10;

    // 0x14121c6f2: and r10, rsi
    r10 = t11;

    // 0x14121c6fc: imul rdx, r8
    rdx = v3918;

    // 0x14121c700: mov r14, r11
    r14 = v3325;

    // 0x14121c706: mov rsi, r14
    rsi = v3965;

    // 0x14121c70c: mov r15, qword ptr [rbp - 0x68]
    r15 = v2909;

    // 0x14121c718: add rbx, rsi
    rbx = v3989;

    // 0x14121c71f: shr rdi, 0x27
    rdi = t12;

    // 0x14121c726: adc edi, 0
    rdi = t13;

    // 0x14121c729: shl rdi, 0x27
    rdi = t14;

    // 0x14121c72d: sub r10, rcx
    r10 = t15;

    // 0x14121c730: add r10, rdi
    r10 = t16;

    // 0x14121c733: sub r10, rdx
    r10 = t17;

    // 0x14121c736: sub r10, rsi
    r10 = v4057;

    // 0x14121c756: imul rax, r8
    rax = v4092;

    // 0x14121c76e: mov rdx, r13
    rdx = v3816;

    // 0x14121c795: mov r9, rdx
    r9 = v4133;

    // 0x14121c798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3474;

    // 0x14121c79f: mov rax, r11
    rax = v4173;

    // 0x14121c7b2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2855;

    // 0x14121c7bf: imul rdx, rax
    rdx = v4193;

    // 0x14121c806: mov rdx, r11
    rdx = v4173;

    // 0x14121c819: imul rsi, rax
    rsi = v4319;

    // 0x14121c848: imul rdx, rax
    rdx = v4388;

    // 0x14121c85c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2979;

    // 0x14121c860: xor rsi, rax
    rsi = v4416;

    // 0x14121c867: mov rcx, rsi
    rcx = v4427;

    // 0x14121c86e: mov rdx, rsi
    rdx = v4427;

    // 0x14121c89a: mov r9, qword ptr [rbp - 0x70]
    r9 = v3448;

    // 0x14121c89e: mov rsi, r9
    rsi = v4486;

    // 0x14121c8a1: xor rsi, r15
    rsi = t18;

    // 0x14121c8a4: imul rsi, r15
    rsi = t19;

    // 0x14121c8a8: mov rcx, rsi
    rcx = v4497;

    // 0x14121c8ab: shr rcx, 0x3c
    rcx = t20;

    // 0x14121c8af: mov rdx, rsi
    rdx = v4497;

    // 0x14121c8b2: shr rdx, 0x20
    rdx = t21;

    // 0x14121c8b6: shr rdx, cl
    rdx = t22;

    // 0x14121c8c3: mov rax, r9
    rax = v4486;

    // 0x14121c8c6: xor rax, r8
    rax = t23;

    // 0x14121c8c9: imul rax, r8
    rax = t24;

    // 0x14121c8cd: mov rcx, rax
    rcx = v4537;

    // 0x14121c8d0: shr rcx, 0x3c
    rcx = t25;

    // 0x14121c8d4: mov rdi, rax
    rdi = v4537;

    // 0x14121c8d7: shr rdi, 0x20
    rdi = t26;

    // 0x14121c8db: shr rdi, cl
    rdi = t27;

    // 0x14121c8de: xor rdx, rsi
    rdx = t28;

    // 0x14121c8e1: imul rdx, r15
    rdx = t29;

    // 0x14121c8e5: xor rdi, rax
    rdi = t30;

    // 0x14121c8e8: imul rdi, r8
    rdi = t31;

    // 0x14121c8ec: xor rdx, rdi
    rdx = t32;

    // 0x14121c8f9: xor rsi, rdx
    rsi = t33;

    // 0x14121c906: mov rdx, r9
    rdx = v4486;

    // 0x14121c909: xor rdx, rax
    rdx = t34;

    // 0x14121c90c: imul rdx, rax
    rdx = t35;

    // 0x14121c910: mov rcx, rdx
    rcx = v4615;

    // 0x14121c913: shr rcx, 0x3c
    rcx = t36;

    // 0x14121c917: mov r8, rdx
    r8 = v4615;

    // 0x14121c91a: shr r8, 0x20
    r8 = t37;

    // 0x14121c91e: shr r8, cl
    r8 = t38;

    // 0x14121c921: xor r8, rdx
    r8 = t39;

    // 0x14121c924: imul r8, rax
    r8 = t40;

    // 0x14121c928: xor r8, rdi
    r8 = t41;

    // 0x14121c935: xor rax, r8
    rax = t42;

    // 0x14121c938: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x14121c94d: imul r11, qword ptr [rbp - 0xa8]
    r11 = v4476;

    // 0x14121c957: or rax, rsi
    rax = t43;

    // 0x14121c95a: mov rax, qword ptr [rbp - 0x20]
    rax = v3991;

    // 0x14121c966: sete dl
    rdx = t44;

    // 0x14121c973: mov rsi, r9
    rsi = v4486;

    // 0x14121c976: xor rsi, rax
    rsi = t45;

    // 0x14121c979: imul rsi, rax
    rsi = t46;

    // 0x14121c97d: mov rcx, rsi
    rcx = v4736;

    // 0x14121c980: shr rcx, 0x3c
    rcx = t47;

    // 0x14121c984: mov r8, rsi
    r8 = v4736;

    // 0x14121c987: shr r8, 0x20
    r8 = t48;

    // 0x14121c98b: shr r8, cl
    r8 = t49;

    // 0x14121c98e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4104;

    // 0x14121c996: xor r8, rsi
    r8 = t50;

    // 0x14121c999: imul r8, rax
    r8 = t51;

    // 0x14121c99d: xor r8, rdi
    r8 = t52;

    // 0x14121c9bc: sete cl
    rcx = t53;

    // 0x14121c9bf: mov rbx, rcx
    rbx = v4819;

    // 0x14121c9cc: xor r9, rax
    r9 = t54;

    // 0x14121c9cf: imul r9, rax
    r9 = t55;

    // 0x14121c9d3: mov rcx, r9
    rcx = v4832;

    // 0x14121c9d6: shr rcx, 0x3c
    rcx = t56;

    // 0x14121c9da: mov r8, r9
    r8 = v4832;

    // 0x14121c9dd: shr r8, 0x20
    r8 = t57;

    // 0x14121c9e1: shr r8, cl
    r8 = t58;

    // 0x14121c9f3: and ebx, edx
    rbx = t59;

    // 0x14121c9f5: mov r14, rbx
    r14 = v4883;

    // 0x14121c9fc: xor r8, r9
    r8 = t60;

    // 0x14121c9ff: imul r8, rax
    r8 = t61;

    // 0x14121ca03: xor r8, rdi
    r8 = t62;

    // 0x14121ca06: sub r8, r11
    r8 = t63;

    // 0x14121ca13: add rbx, r8
    rbx = t64;

    // 0x14121ca20: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2868;

    // 0x14121ca27: mov rsi, r9
    rsi = v4941;

    // 0x14121ca2a: xor rsi, rax
    rsi = v4939;

    // 0x14121ca31: mov rcx, rsi
    rcx = v4952;

    // 0x14121ca38: mov rdx, rsi
    rdx = v4952;

    // 0x14121ca3f: shr rdx, cl
    rdx = v4967;

    // 0x14121ca42: imul rbx, r14
    rbx = t65;

    // 0x14121ca46: add rbx, r11
    rbx = t66;

    // 0x14121ca5a: mov rdi, r9
    rdi = v4941;

    // 0x14121ca5d: xor rdi, rsi
    rdi = v5004;

    // 0x14121ca64: mov rcx, rdi
    rcx = v5015;

    // 0x14121ca6b: mov rax, rdi
    rax = v5015;

    // 0x14121ca7c: mov r14, qword ptr [rbp - 0x68]
    r14 = v2909;

    // 0x14121ca90: sub r13, rbx
    r13 = t67;

    // 0x14121cac0: mov rsi, r9
    rsi = v4941;

    // 0x14121cac3: xor rsi, rdx
    rsi = v5116;

    // 0x14121caca: mov rcx, rsi
    rcx = v5127;

    // 0x14121cad1: mov rdi, rsi
    rdi = v5127;

    // 0x14121cae5: mov r8, qword ptr [rbp - 0x28]
    r8 = v4339;

    // 0x14121cb17: mov rsi, r9
    rsi = v4941;

    // 0x14121cb1a: xor rsi, rdx
    rsi = v5213;

    // 0x14121cb21: mov rcx, rsi
    rcx = v5224;

    // 0x14121cb28: mov rdi, rsi
    rdi = v5224;

    // 0x14121cb6a: mov rsi, r9
    rsi = v4941;

    // 0x14121cb6d: mov r12, r9
    r12 = v4941;

    // 0x14121cb70: xor rsi, rdx
    rsi = v5294;

    // 0x14121cb77: mov rcx, rsi
    rcx = v5307;

    // 0x14121cb7e: mov rdi, rsi
    rdi = v5307;

    // 0x14121cb96: mov rax, rdi
    rax = v5347;

    // 0x14121cb99: sub rax, rbx
    rax = t68;

    // 0x14121cb9c: sub rax, r13
    rax = v5367;

    // 0x14121cba9: add r8, rax
    r8 = t69;

    // 0x14121cbbf: mov r11, qword ptr [rbp - 0x40]
    r11 = v4710;

    // 0x14121cbc3: mov r9, r11
    r9 = v5411;

    // 0x14121cbc6: xor r9, rdi
    r9 = v5409;

    // 0x14121cbcd: mov rcx, r9
    rcx = v5422;

    // 0x14121cbd4: mov rsi, r9
    rsi = v5422;

    // 0x14121cbfe: sub rdx, rax
    rdx = v5488;

    // 0x14121cc01: sub rdx, rbx
    rdx = t70;

    // 0x14121cc15: mov rax, r11
    rax = v5411;

    // 0x14121cc18: xor r11, r9
    r11 = v5517;

    // 0x14121cc1f: mov rcx, r11
    rcx = v5528;

    // 0x14121cc26: mov rdi, r11
    rdi = v5528;

    // 0x14121cc44: mov r11, rax
    r11 = v5519;

    // 0x14121cc47: mov r15, rax
    r15 = v5519;

    // 0x14121cc4a: xor r11, r9
    r11 = v5575;

    // 0x14121cc51: mov rcx, r11
    rcx = v5588;

    // 0x14121cc58: mov r14, r11
    r14 = v5588;

    // 0x14121cc86: mov rax, qword ptr [rbp - 0x18]
    rax = v2855;

    // 0x14121cc9d: or rsi, rcx
    rsi = v5619;

    // 0x14121ccae: mov r11, r15
    r11 = v5579;

    // 0x14121ccb1: xor r11, r9
    r11 = v5690;

    // 0x14121ccb8: mov rcx, r11
    rcx = v5701;

    // 0x14121ccbf: mov r14, r11
    r14 = v5701;

    // 0x14121ccf2: mov r11, r15
    r11 = v5579;

    // 0x14121ccf5: xor r11, r9
    r11 = v5774;

    // 0x14121ccfc: mov rcx, r11
    rcx = v5785;

    // 0x14121cd03: mov r14, r11
    r14 = v5785;

    // 0x14121cd13: mov r10, rax
    r10 = v5816;

    // 0x14121cd24: mov rcx, r14
    rcx = v5836;

    // 0x14121cd27: sub rcx, rbx
    rcx = t71;

    // 0x14121cd2a: sub rcx, r13
    rcx = v5856;

    // 0x14121cd2d: sub rcx, r8
    rcx = v5864;

    // 0x14121cd30: sub rcx, rdx
    rcx = v5872;

    // 0x14121cd3d: add rdi, rcx
    rdi = t72;

    // 0x14121cd4a: mov r14, r12
    r14 = v5298;

    // 0x14121cd4d: mov r15, r12
    r15 = v5298;

    // 0x14121cd50: xor r15, rsi
    r15 = v5898;

    // 0x14121cd57: mov rcx, r15
    rcx = v5911;

    // 0x14121cd5e: mov r11, r15
    r11 = v5911;

    // 0x14121cd72: mov r9, r14
    r9 = v5900;

    // 0x14121cd75: xor r9, r12
    r9 = v5940;

    // 0x14121cd7c: mov rcx, r9
    rcx = v5951;

    // 0x14121cd83: mov rax, r9
    rax = v5951;

    // 0x14121cdb5: mov r11, r14
    r11 = v5900;

    // 0x14121cdb8: xor r11, r9
    r11 = v6018;

    // 0x14121cdbf: mov rcx, r11
    rcx = v6029;

    // 0x14121cdc6: mov r15, r11
    r15 = v6029;

    // 0x14121cdf1: mov r15, r14
    r15 = v5900;

    // 0x14121cdf4: xor r15, r9
    r15 = v6085;

    // 0x14121cdfb: mov rcx, r15
    rcx = v6096;

    // 0x14121ce02: mov r12, r15
    r12 = v6096;

    // 0x14121ce38: mov r15, rcx
    r15 = v6174;

    // 0x14121ce45: mov r9, r14
    r9 = v5900;

    // 0x14121ce48: xor r9, rsi
    r9 = v6183;

    // 0x14121ce4f: mov rcx, r9
    rcx = v6194;

    // 0x14121ce56: mov r11, r9
    r11 = v6194;

    // 0x14121ce6a: sub r11, rbx
    r11 = t73;

    // 0x14121ce6d: sub r11, r13
    r11 = v6241;

    // 0x14121ce70: sub r11, r8
    r11 = v6249;

    // 0x14121ce73: sub r11, rdx
    r11 = v6257;

    // 0x14121ce76: sub r11, rdi
    r11 = v6265;

    // 0x14121ce83: add rax, r11
    rax = t74;

    // 0x14121ce86: add rbx, qword ptr [rbp - 0xb8]
    rbx = t75;

    // 0x14121ce8d: add rbx, qword ptr [rbp - 0x48]
    rbx = v6291;

    // 0x14121ce91: add rbx, rdx
    rbx = v6299;

    // 0x14121ce94: add rbx, rdi
    rbx = v6307;

    // 0x14121cea1: add rcx, rbx
    rcx = t76;

    // 0x14121cea8: add rcx, rax
    rcx = v6325;

    // 0x14121ceab: mov r9, rcx
    r9 = v6337;

    // 0x14121ceb2: mov rax, qword ptr [rbp - 0x60]
    rax = v3396;

    // 0x14121ceb6: mov r8, qword ptr [rbp - 0x40]
    r8 = v4710;

    // 0x14121ceba: sub rax, r8
    rax = v6358;

    // 0x14121cebd: mov rdx, r10
    rdx = v5823;

    // 0x14121cec0: mov rcx, r10
    rcx = v5823;

    // 0x14121cec3: or rcx, r15
    rcx = v6181;

    // 0x14121cec6: mov rsi, rcx
    rsi = v6374;

    // 0x14121cec9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4883;

    // 0x14121cecd: or rcx, qword ptr [rbp - 0x98]
    rcx = v6383;

    // 0x14121ced4: or rcx, qword ptr [rbp - 0xb0]
    rcx = v6385;

    // 0x14121cedb: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6392;

    // 0x14121cee2: mov r11, qword ptr [rbp - 0x20]
    r11 = v5664;

    // 0x14121cee6: or rcx, r11
    rcx = v6399;

    // 0x14121cee9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5076;

    // 0x14121ceed: or rcx, rdi
    rcx = v6408;

    // 0x14121cef0: mov r10, qword ptr [rbp - 0x28]
    r10 = v5453;

    // 0x14121cef4: or rcx, r10
    rcx = v6417;

    // 0x14121cef7: or rcx, rsi
    rcx = v6426;

    // 0x14121cefa: mov r12, rsi
    r12 = v6381;

    // 0x14121cf01: imul rcx, rax
    rcx = t77;

    // 0x14121cf05: add rcx, r8
    rcx = v6453;

    // 0x14121cf12: mov r8, qword ptr [rbp - 0x118]
    r8 = v2811;

    // 0x14121cf19: or r8, rax
    r8 = v6474;

    // 0x14121cf2c: mov rbx, rdx
    rbx = v6370;

    // 0x14121cf36: or rax, r8
    rax = v6476;

    // 0x14121cf43: imul rsi, rax
    rsi = v6534;

    // 0x14121cf51: mul rdx
    rax = v6540;

    // 0x14121cf54: add rdx, rsi
    rdx = v6536;

    // 0x14121cf71: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x14121cf7d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3422;

    // 0x14121cf88: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3409;

    // 0x14121cf96: add rdx, rcx
    rdx = v6607;

    // 0x14121cf99: add rdx, rsi
    rdx = v6601;

    // 0x14121cfa4: or r8, r12
    r8 = v6476;

    // 0x14121cfb1: imul rax, r8
    rax = v6661;

    // 0x14121cfc2: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v3435;

    // 0x14121cfd8: imul rax, r8
    rax = v6692;

    // 0x14121cfe9: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3448;

    // 0x14121cff2: mov rdx, rdi
    rdx = v6415;

    // 0x14121cff5: mov r9, qword ptr [rbp - 0x100]
    r9 = v3461;

    // 0x14121d01c: add rax, r9
    rax = v6725;

    // 0x14121d029: imul rdx, r9
    rdx = t78;

    // 0x14121d02d: add rdx, rcx
    rdx = v6753;

    // 0x14121d034: add rax, rdx
    rax = v6743;

    // 0x14121d037: sub rcx, rdx
    rcx = v6739;

    // 0x14121d044: mov r10, qword ptr [rbp - 0x80]
    r10 = v3474;

    // 0x14121d059: mov rsi, rcx
    rsi = v6777;

    // 0x14121d05c: sub rsi, r9
    rsi = t79;

    // 0x14121d05f: add rdx, rsi
    rdx = t80;

    // 0x14121d070: mov rdi, rcx
    rdi = v6777;

    // 0x14121d073: add rcx, r10
    rcx = v6787;

    // 0x14121d076: sub rcx, r9
    rcx = t81;

    // 0x14121d079: add rcx, rsi
    rcx = t82;

    // 0x14121d080: add rax, rdx
    rax = v6769;

    // 0x14121d083: sub rdi, rdx
    rdi = v6830;

    // 0x14121d086: sub rcx, rdx
    rcx = v6848;

    // 0x14121d08d: add rax, rdi
    rax = v6860;

    // 0x14121d090: sub rcx, rdi
    rcx = v6876;

    // 0x14121d09d: add rdx, rcx
    rdx = t83;

    // 0x14121d0a4: add rdx, rax
    rdx = v6888;

    // 0x14121d0b8: imul rax, r8
    rax = v6937;

    // 0x14121d0de: imul rax, r8
    rax = v6968;

    // 0x14121d108: imul rax, r8
    rax = v6999;

    // 0x14121d132: imul rax, r8
    rax = v7030;

    // 0x14121d143: imul rcx, qword ptr [rbp - 0x90]
    rcx = v3526;

    // 0x14121d15c: imul rax, r8
    rax = v7061;

    // 0x14121d16d: imul rsi, qword ptr [rbp - 0x120]
    rsi = v3539;

    // 0x14121d186: mov r10, r11
    r10 = v7099;

    // 0x14121d189: mov r9, qword ptr [rbp - 0x128]
    r9 = v3552;

    // 0x14121d1ac: mov rax, r10
    rax = v7110;

    // 0x14121d1b2: mov r8, rax
    r8 = v7124;

    // 0x14121d1b5: add rdx, rcx
    rdx = v7116;

    // 0x14121d1b8: mov rcx, r11
    rcx = v7099;

    // 0x14121d1bb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3565;

    // 0x14121d1ca: add rdi, rdx
    rdi = v7131;

    // 0x14121d1cd: mov rax, r9
    rax = v7108;

    // 0x14121d1d0: add r8, r9
    r8 = v7108;

    // 0x14121d1ee: mov r14, r9
    r14 = v7108;

    // 0x14121d1f4: mov r9, rax
    r9 = v7187;

    // 0x14121d1f7: add rdx, r12
    rdx = v7179;

    // 0x14121d1fe: add r15, rdx
    r15 = v7194;

    // 0x14121d219: mov rax, r10
    rax = v7110;

    // 0x14121d21f: mov r10, rax
    r10 = v7224;

    // 0x14121d222: add rdx, r12
    rdx = v7216;

    // 0x14121d229: add rcx, rdx
    rcx = v7231;

    // 0x14121d22c: add r9, rax
    r9 = v7224;

    // 0x14121d232: mov r12, qword ptr [rbp - 0x20]
    r12 = v5664;

    // 0x14121d23e: add r8, r9
    r8 = v7273;

    // 0x14121d263: mov rax, r14
    rax = v7185;

    // 0x14121d269: add rdx, rsi
    rdx = v7306;

    // 0x14121d26c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3565;

    // 0x14121d277: add rsi, rdx
    rsi = v7319;

    // 0x14121d27a: add rax, r10
    rax = v7229;

    // 0x14121d280: sub rax, r9
    rax = v7341;

    // 0x14121d283: sbb rsi, r15
    rsi = v7349;

    // 0x14121d286: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6496;

    // 0x14121d292: add rax, r8
    rax = v7277;

    // 0x14121d2a6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3088;

    // 0x14121d2ad: or rsi, qword ptr [rbp - 0xb0]
    rsi = v3197;

    // 0x14121d2b4: or rsi, qword ptr [rbp - 0x10]
    rsi = v4883;

    // 0x14121d2b8: or rsi, qword ptr [rbp - 0xa0]
    rsi = v7430;

    // 0x14121d2c9: mov r10, qword ptr [rbp - 0x130]
    r10 = v3578;

    // 0x14121d2d0: imul rax, r10
    rax = t84;

    // 0x14121d2de: imul rcx, r10
    rcx = t85;

    // 0x14121d2e2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3526;

    // 0x14121d2e9: sub r10, rdi
    r10 = t86;

    // 0x14121d2ec: imul rsi, r10
    rsi = t87;

    // 0x14121d2f0: add rdi, rsi
    rdi = t88;

    // 0x14121d2f3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5453;

    // 0x14121d2f7: or rdx, qword ptr [rbp - 0x30]
    rdx = v5076;

    // 0x14121d2fb: sub rax, rdi
    rax = t89;

    // 0x14121d302: sub rcx, rdi
    rcx = t90;

    // 0x14121d305: add rdi, rax
    rdi = v7472;

    // 0x14121d308: sub rcx, rax
    rcx = v7501;

    // 0x14121d30b: add rax, rsi
    rax = v7468;

    // 0x14121d30e: sub r10, rax
    r10 = t91;

    // 0x14121d315: add rdi, rcx
    rdi = v7509;

    // 0x14121d318: sub r10, rcx
    r10 = v7533;

    // 0x14121d320: add r10, rdi
    r10 = v7545;

    // 0x14121d323: mov r15, r11
    r15 = v7099;

    // 0x14121d326: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3591;

    // 0x14121d349: mov rax, r11
    rax = v7577;

    // 0x14121d34f: mov rdi, rax
    rdi = v7591;

    // 0x14121d352: add rdx, rcx
    rdx = v7583;

    // 0x14121d355: mov r12, qword ptr [rbp - 0x140]
    r12 = v3604;

    // 0x14121d364: add r9, rdx
    r9 = v7598;

    // 0x14121d367: add rdi, rbx
    rdi = v7575;

    // 0x14121d377: mov rax, rbx
    rax = v7575;

    // 0x14121d37d: mov r8, rax
    r8 = v7644;

    // 0x14121d38e: add rdx, rax
    rdx = v7653;

    // 0x14121d395: add r13, rdx
    r13 = v7657;

    // 0x14121d3b0: mov rax, r11
    rax = v7577;

    // 0x14121d3b6: mov rcx, rax
    rcx = v7687;

    // 0x14121d3b9: add rdx, rsi
    rdx = v7679;

    // 0x14121d3c0: add r15, rdx
    r15 = v7694;

    // 0x14121d3c3: add r8, rax
    r8 = v7687;

    // 0x14121d3c9: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14121d3d4: mov r11, qword ptr [rbp - 0x20]
    r11 = v5664;

    // 0x14121d3e0: add rdi, r8
    rdi = v7749;

    // 0x14121d3fe: mov rax, rbx
    rax = v7575;

    // 0x14121d404: add rdx, rsi
    rdx = v7771;

    // 0x14121d407: mov rsi, r12
    rsi = v7606;

    // 0x14121d40e: add rsi, rdx
    rsi = v7784;

    // 0x14121d411: add rax, rcx
    rax = v7692;

    // 0x14121d417: sub rax, r8
    rax = v7806;

    // 0x14121d41a: sbb rsi, r13
    rsi = v7814;

    // 0x14121d41d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6496;

    // 0x14121d429: add rax, rdi
    rax = v7753;

    // 0x14121d42f: mov r12, r14
    r12 = v7730;

    // 0x14121d44a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5076;

    // 0x14121d45c: add rax, rcx
    rax = v7896;

    // 0x14121d463: mov r8, qword ptr [rbp - 0x28]
    r8 = v5453;

    // 0x14121d46b: sub rcx, rax
    rcx = v7892;

    // 0x14121d478: add rdx, rcx
    rdx = v7928;

    // 0x14121d47b: add rcx, qword ptr [rbp - 0x50]
    rcx = v5836;

    // 0x14121d483: sub rcx, rdx
    rcx = v7938;

    // 0x14121d4a1: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3383;

    // 0x14121d4a8: add rcx, rax
    rcx = v7974;

    // 0x14121d4ab: add rcx, rdx
    rcx = v7982;

    // 0x14121d4bb: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6370;

    // 0x14121d4c6: add rax, rsi
    rax = v8000;

    // 0x14121d4da: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3318;

    // 0x14121d4e1: imul rax, rcx
    rax = v8033;

    // 0x14121d4ef: imul rdx, rcx
    rdx = v8041;

    // 0x14121d500: imul rcx, qword ptr [rbp - 0x10]
    rcx = t92;

    // 0x14121d505: sub rdx, rcx
    rdx = t93;

    // 0x14121d512: add rsi, rdx
    rsi = t94;

    // 0x14121d519: sub rdx, rsi
    rdx = v8061;

    // 0x14121d526: add rdi, rdx
    rdi = t95;

    // 0x14121d52d: sub rdx, rdi
    rdx = v8083;

    // 0x14121d53a: add r8, rdx
    r8 = t96;

    // 0x14121d541: sub rdx, r8
    rdx = v8105;

    // 0x14121d54e: add r9, rdx
    r9 = t97;

    // 0x14121d555: sub rdx, r9
    rdx = v8127;

    // 0x14121d562: add r10, rdx
    r10 = t98;

    // 0x14121d574: add rax, rcx
    rax = t99;

    // 0x14121d577: add rax, rsi
    rax = v8179;

    // 0x14121d57a: add rax, rdi
    rax = v8187;

    // 0x14121d57d: add rax, r8
    rax = v8195;

    // 0x14121d580: add rax, r9
    rax = v8203;

    // 0x14121d583: add rax, r10
    rax = v8211;

    // 0x14121d586: add rax, qword ptr [rbp - 0x48]
    rax = t100;

    // 0x14121d594: add rcx, rax
    rcx = t101;

    // 0x14121d59e: pop rbp
    rbp = v2057;

    // 0x1403c9233: mov rsp, r12
    rsp = v7864;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6457;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6677;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6708;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6918;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6953;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6984;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7015;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7046;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7077;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7565;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8271;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8271;

    // 0x1401b0df6: imul r8, rax
    r8 = t102;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8423;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t103;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8423;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t104;

    // 0x1401b0e08: mov r15, r14
    r15 = v8429;

    // 0x1401b0e0b: shr r15, cl
    r15 = t105;

    // 0x1401b0fb1: pop rbx
    rbx = v8321;

    // 0x1401b0fb2: pop rdi
    rdi = v8323;

    // 0x1401b0fb3: pop rsi
    rsi = v8291;

    // 0x1401b0fb4: pop r14
    r14 = v8283;

    // 0x1401b0fb6: pop r15
    r15 = v8307;

    // 0x14038d0ae: pop rax
    rax = v8419;

    // 0x14038d0c9: pop rax
    rax = v8709;

    // 0x14038d18b: pop rbx
    rbx = v8471;

    // 0x14038d18c: pop rax
    rax = v8756;

    // 0x141924b57: mov rax, qword ptr [r12]
    rax = v9105;

    // 0x14296b82b: mov rbp, rsp
    rbp = v9198;

    // 0x14296b835: mov rsi, qword ptr [r12 + 0x50]
    rsi = v8480;

    // 0x14296b841: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8743;

    // 0x14296b84d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9159;

    // 0x14296b867: mov r15, rdx
    r15 = v9265;

    // 0x14296b86a: mov rdx, qword ptr [r12 + 0x100]
    rdx = v8483;

    // 0x14296b8a9: shr rdx, cl
    rdx = t106;

    // 0x14296b8b6: mov r14, r8
    r14 = v9357;

    // 0x14296b8c7: imul rcx, rsi
    rcx = t107;

    // 0x14296b8d5: mov rdx, rcx
    rdx = v9371;

    // 0x14296b8d8: mov r10, rcx
    r10 = v9371;

    // 0x14296b8db: xor rdx, rax
    rdx = t108;

    // 0x14296b8de: imul rdx, rax
    rdx = t109;

    // 0x14296b8e2: mov rcx, rdx
    rcx = v9388;

    // 0x14296b8e5: shr rcx, 0x3c
    rcx = t110;

    // 0x14296b8e9: mov r11, rdx
    r11 = v9388;

    // 0x14296b8ec: shr r11, 0x20
    r11 = t111;

    // 0x14296b8f0: shr r11, cl
    r11 = t112;

    // 0x14296b8fd: mov r8, r10
    r8 = v9379;

    // 0x14296b900: xor r8, rsi
    r8 = t113;

    // 0x14296b903: imul r8, rsi
    r8 = t114;

    // 0x14296b907: mov rcx, r8
    rcx = v9428;

    // 0x14296b90a: shr rcx, 0x3c
    rcx = t115;

    // 0x14296b90e: mov r9, r8
    r9 = v9428;

    // 0x14296b911: shr r9, 0x20
    r9 = t116;

    // 0x14296b915: shr r9, cl
    r9 = t117;

    // 0x14296b918: xor r11, rdx
    r11 = t118;

    // 0x14296b91b: imul r11, rax
    r11 = t119;

    // 0x14296b91f: xor r9, r8
    r9 = t120;

    // 0x14296b922: imul r9, rsi
    r9 = t121;

    // 0x14296b926: xor r9, r11
    r9 = t122;

    // 0x14296b933: xor rax, r9
    rax = t123;

    // 0x14296b944: mov r8, r10
    r8 = v9379;

    // 0x14296b94e: mov rdx, r10
    rdx = v9379;

    // 0x14296b951: xor rdx, rax
    rdx = t124;

    // 0x14296b954: imul rdx, rax
    rdx = t125;

    // 0x14296b958: mov rcx, rdx
    rcx = v9530;

    // 0x14296b95b: shr rcx, 0x3c
    rcx = t126;

    // 0x14296b95f: mov rsi, rdx
    rsi = v9530;

    // 0x14296b962: shr rsi, 0x20
    rsi = t127;

    // 0x14296b966: shr rsi, cl
    rsi = t128;

    // 0x14296b969: xor rsi, rdx
    rsi = t129;

    // 0x14296b96c: imul rsi, rax
    rsi = t130;

    // 0x14296b970: xor rsi, r11
    rsi = t131;

    // 0x14296b973: mov rbx, r11
    rbx = v9464;

    // 0x14296b984: xor rax, rsi
    rax = t132;

    // 0x14296b995: xor r8, rsi
    r8 = t133;

    // 0x14296b998: imul r8, rsi
    r8 = t134;

    // 0x14296b99c: mov rcx, r8
    rcx = v9619;

    // 0x14296b99f: shr rcx, 0x3c
    rcx = t135;

    // 0x14296b9a3: mov rax, r8
    rax = v9619;

    // 0x14296b9a6: shr rax, 0x20
    rax = t136;

    // 0x14296b9aa: shr rax, cl
    rax = t137;

    // 0x14296b9ad: xor rax, r8
    rax = t138;

    // 0x14296b9b0: imul rax, rsi
    rax = t139;

    // 0x14296b9b4: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8281;

    // 0x14296b9c3: mov r8, rcx
    r8 = v9659;

    // 0x14296b9c6: mov r11, rcx
    r11 = v9659;

    // 0x14296b9d0: mov rcx, r8
    rcx = v9674;

    // 0x14296b9d7: mov rdx, r8
    rdx = v9674;

    // 0x14296b9ee: mov r10, r11
    r10 = v9665;

    // 0x14296b9f8: mov rcx, r10
    rcx = v9721;

    // 0x14296b9ff: mov r8, r10
    r8 = v9721;

    // 0x14296ba25: mov r9, r11
    r9 = v9665;

    // 0x14296ba2f: mov rcx, r9
    rcx = v9794;

    // 0x14296ba36: mov r10, r9
    r10 = v9794;

    // 0x14296ba78: mov r9, r11
    r9 = v9665;

    // 0x14296ba82: mov rcx, r9
    rcx = v9888;

    // 0x14296ba89: mov r10, r9
    r10 = v9888;

    // 0x14296ba90: shr r10, cl
    r10 = v9903;

    // 0x14296baaa: imul r14, r15
    r14 = v9365;

    // 0x14296bab2: mov r13, r15
    r13 = v9267;

    // 0x14296bab5: xor rax, rbx
    rax = t140;

    // 0x14296bac0: mov r11, rdx
    r11 = v9982;

    // 0x14296bad3: xor rsi, rax
    rsi = t141;

    // 0x14296bad6: sete cl
    rcx = t142;

    // 0x14296bb00: mov rax, qword ptr [r12 + 0xf0]
    rax = v8834;

    // 0x14296bb12: mov r9, rax
    r9 = v10050;

    // 0x14296bb1c: mov rcx, r9
    rcx = v10063;

    // 0x14296bb23: mov r10, r9
    r10 = v10063;

    // 0x14296bb34: mov rbx, r10
    rbx = v10099;

    // 0x14296bb41: mov r9, rax
    r9 = v10050;

    // 0x14296bb4b: mov rcx, r9
    rcx = v10116;

    // 0x14296bb52: mov r10, r9
    r10 = v10116;

    // 0x14296bb7d: mov r15, rax
    r15 = v10050;

    // 0x14296bb8e: mov rcx, r15
    rcx = v10194;

    // 0x14296bb95: mov r9, r15
    r9 = v10194;

    // 0x14296bbc1: mov rcx, rax
    rcx = v10261;

    // 0x14296bbc8: mov r15, rax
    r15 = v10261;

    // 0x14296bbf9: mov r10, rdi
    r10 = v9246;

    // 0x14296bc16: mov rbx, r13
    rbx = v9959;

    // 0x14296bc30: mov rdx, rax
    rdx = v10406;

    // 0x14296bc42: mov rdi, r11
    rdi = v10355;

    // 0x14296bc45: or rdi, rax
    rdi = v10437;

    // 0x14296bc64: mov rcx, rax
    rcx = v10483;

    // 0x14296bc67: or rcx, rdx
    rcx = v10496;

    // 0x14296bc7b: or rsi, qword ptr [rbp - 0x10]
    rsi = t143;

    // 0x14296bc7f: mov r14, qword ptr [rbp - 0x50]
    r14 = v9592;

    // 0x14296bc83: or rsi, r14
    rsi = t144;

    // 0x14296bc86: setne al
    rax = t145;

    // 0x14296bc89: or al, r13b
    rax = t145;

    // 0x14296bc8c: and al, r15b
    rax = t146;

    // 0x14296bc8f: movzx ecx, al
    rcx = t147;

    // 0x14296bc92: or rcx, rdi
    rcx = t148;

    // 0x14296bca6: imul rax, rcx
    rax = t149;

    // 0x14296bcb4: add rcx, rax
    rcx = t150;

    // 0x14296bcbe: imul rcx, qword ptr [r12 + 0x158]
    rcx = t151;

    // 0x14296bcce: mov rax, qword ptr [r12]
    rax = v9138;

    // 0x14296bcd9: mov rax, qword ptr [r12 + 8]
    rax = v8438;

    // 0x14296bce5: mov rax, qword ptr [r12 + 0x30]
    rax = v8423;

    // 0x14296bcf1: mov rax, qword ptr [r12 + 0x88]
    rax = v8477;

    // 0x14296bcfd: mov rax, qword ptr [r12 + 0xc0]
    rax = v8818;

    // 0x14296bd09: mov rax, qword ptr [r12 + 0xe8]
    rax = v8301;

    // 0x14296bd18: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v8305;

    // 0x14296bd20: mov rax, qword ptr [r12 + 0x108]
    rax = v8309;

    // 0x14296bd2f: mov rax, qword ptr [r12 + 0x128]
    rax = v8315;

    // 0x14296bd3e: mov rax, qword ptr [r12 + 0x150]
    rax = v8831;

    // 0x14296bd6b: mov rax, qword ptr [r12 + 0x170]
    rax = v8327;

    // 0x14296bd98: mov rax, qword ptr [rbp - 0xc8]
    rax = v9339;

    // 0x14296bda6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9944;

    // 0x14296bde6: imul rsi, rbx
    rsi = v10850;

    // 0x14296bdea: and rdi, qword ptr [rbp - 0xa0]
    rdi = t152;

    // 0x14296bdf7: mov eax, edx
    rax = t153;

    // 0x14296bdf9: and eax, r11d
    rax = t154;

    // 0x14296bdfc: lea r8d, [rdx + 8]
    r8 = t155;

    // 0x14296be00: and r8d, r11d
    r8 = t156;

    // 0x14296be03: mov rcx, rdx
    rcx = v10708;

    // 0x14296be0d: shr rcx, 0x19
    rcx = t157;

    // 0x14296be11: mov r9d, ecx
    r9 = t158;

    // 0x14296be14: and r9d, r11d
    r9 = t159;

    // 0x14296be1a: adc ecx, 0
    rcx = t160;

    // 0x14296be21: mov eax, ecx
    rax = t160;

    // 0x14296be23: shl rcx, 0x19
    rcx = t161;

    // 0x14296be27: or rcx, r8
    rcx = t162;

    // 0x14296be2a: and eax, r11d
    rax = t163;

    // 0x14296be2d: mov rsi, rdx
    rsi = v10708;

    // 0x14296be30: shr rsi, 0x32
    rsi = t164;

    // 0x14296be37: adc si, 0
    rsi = t165;

    // 0x14296be3b: movzx eax, si
    rax = t166;

    // 0x14296be3e: shl rax, 0x32
    rax = t167;

    // 0x14296be4c: and rcx, rdx
    rcx = t168;

    // 0x14296be4f: or rcx, rax
    rcx = t169;

    // 0x14296be59: mov r11, rsi
    r11 = v11047;

    // 0x14296be5c: sub r11, rcx
    r11 = t170;

    // 0x14296be61: or r14, qword ptr [rbp - 0x10]
    r14 = t171;

    // 0x14296be65: sete al
    rax = t172;

    // 0x14296be68: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10006;

    // 0x14296be6c: and edi, eax
    rdi = t173;

    // 0x14296be6e: imul r11, rdi
    r11 = t174;

    // 0x14296be72: mov rbx, rdi
    rbx = v11078;

    // 0x14296be75: add r11, rcx
    r11 = t175;

    // 0x14296be9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v10036;

    // 0x14296bea4: mov r8, r15
    r8 = v10816;

    // 0x14296bea7: sub r8, r11
    r8 = t176;

    // 0x14296beae: imul r8, rax
    r8 = v11143;

    // 0x14296bebf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9233;

    // 0x14296bec6: mov rcx, rsi
    rcx = v11168;

    // 0x14296bef6: imul r9, rbx
    r9 = t177;

    // 0x14296befa: mov r13, rbx
    r13 = v11089;

    // 0x14296befd: add rdi, r9
    rdi = t178;

    // 0x14296bf00: imul rdi, r12
    rdi = v11229;

    // 0x14296bf04: add rdi, rcx
    rdi = t179;

    // 0x14296bf41: imul rcx, rbx
    rcx = t180;

    // 0x14296bf45: add rsi, rcx
    rsi = t181;

    // 0x14296bf48: imul rsi, r12
    rsi = v11307;

    // 0x14296bf4c: add rsi, r9
    rsi = t182;

    // 0x14296bf5c: mov rax, rdx
    rax = v11166;

    // 0x14296bf69: mov r9, rcx
    r9 = v11340;

    // 0x14296bf6c: sub r9, rdi
    r9 = t183;

    // 0x14296bf7c: sub rdx, rdi
    rdx = t184;

    // 0x14296bf7f: add rdi, rax
    rdi = t185;

    // 0x14296bf82: sub rcx, rsi
    rcx = t186;

    // 0x14296bf85: mov rbx, rcx
    rbx = v11383;

    // 0x14296bf95: sub rcx, rsi
    rcx = t187;

    // 0x14296bf98: add rsi, rax
    rsi = t188;

    // 0x14296bf9b: sub rax, r11
    rax = t189;

    // 0x14296bf9e: add rax, r15
    rax = t190;

    // 0x14296bfa1: add r11, r8
    r11 = t191;

    // 0x14296bfa4: sub rax, r8
    rax = t192;

    // 0x14296bfb1: add r8, rax
    r8 = t193;

    // 0x14296bfbe: add rax, r9
    rax = t194;

    // 0x14296bfc1: mov r15, r14
    r15 = v11132;

    // 0x14296bfc4: imul rax, r14
    rax = v11462;

    // 0x14296bfc8: sub rdx, rax
    rdx = t195;

    // 0x14296bfd5: add r9, rdx
    r9 = t196;

    // 0x14296bfd8: add rdi, rax
    rdi = t197;

    // 0x14296bfdb: mov r14, qword ptr [rbp - 0x40]
    r14 = v9959;

    // 0x14296bfdf: imul r9, r14
    r9 = v11486;

    // 0x14296bfe3: add rdi, r9
    rdi = t198;

    // 0x14296bff0: add rax, rbx
    rax = t199;

    // 0x14296bff3: imul rax, r15
    rax = v11518;

    // 0x14296bff7: sub rcx, rax
    rcx = t200;

    // 0x14296c004: add rdx, rcx
    rdx = t201;

    // 0x14296c007: add rsi, rax
    rsi = t202;

    // 0x14296c00a: imul rdx, r14
    rdx = v11540;

    // 0x14296c00e: add rsi, rdx
    rsi = t203;

    // 0x14296c03f: imul rdx, r12
    rdx = v11607;

    // 0x14296c063: imul r8, r14
    r8 = v11452;

    // 0x14296c067: imul r9, r14
    r9 = v11646;

    // 0x14296c093: mov r10, qword ptr [rbp - 0x78]
    r10 = v10669;

    // 0x14296c097: mov rdx, r10
    rdx = v11709;

    // 0x14296c09a: xor rdx, rax
    rdx = t204;

    // 0x14296c09d: imul rdx, rax
    rdx = t205;

    // 0x14296c0a1: mov rcx, rdx
    rcx = v11720;

    // 0x14296c0a4: shr rcx, 0x3c
    rcx = t206;

    // 0x14296c0a8: mov r9, rdx
    r9 = v11720;

    // 0x14296c0ab: shr r9, 0x20
    r9 = t207;

    // 0x14296c0af: shr r9, cl
    r9 = t208;

    // 0x14296c0b2: xor r9, rdx
    r9 = t209;

    // 0x14296c0b5: mov r15, r9
    r15 = v11749;

    // 0x14296c0c2: mov r9, r10
    r9 = v11709;

    // 0x14296c0c5: xor r9, rdx
    r9 = t210;

    // 0x14296c0c8: imul r9, rdx
    r9 = t211;

    // 0x14296c0cc: mov rcx, r9
    rcx = v11769;

    // 0x14296c0cf: shr rcx, 0x3c
    rcx = t212;

    // 0x14296c0d3: mov rbx, r9
    rbx = v11769;

    // 0x14296c0d6: shr rbx, 0x20
    rbx = t213;

    // 0x14296c0da: shr rbx, cl
    rbx = t214;

    // 0x14296c0dd: imul r15, rax
    r15 = t215;

    // 0x14296c0e1: xor rbx, r9
    rbx = t216;

    // 0x14296c0e4: imul rbx, rdx
    rbx = t217;

    // 0x14296c0f2: mov rdx, r10
    rdx = v11709;

    // 0x14296c0f5: xor rdx, rax
    rdx = t218;

    // 0x14296c0f8: imul rdx, rax
    rdx = t219;

    // 0x14296c0fc: mov rcx, rdx
    rcx = v11824;

    // 0x14296c0ff: shr rcx, 0x3c
    rcx = t220;

    // 0x14296c103: mov r9, rdx
    r9 = v11824;

    // 0x14296c106: shr r9, 0x20
    r9 = t221;

    // 0x14296c10a: shr r9, cl
    r9 = t222;

    // 0x14296c10d: xor r9, rdx
    r9 = t223;

    // 0x14296c110: imul r9, rax
    r9 = t224;

    // 0x14296c114: xor r9, rbx
    r9 = t225;

    // 0x14296c121: xor r14, r9
    r14 = t226;

    // 0x14296c12e: mov rdx, r10
    rdx = v11709;

    // 0x14296c131: xor rdx, rax
    rdx = t227;

    // 0x14296c134: imul rdx, rax
    rdx = t228;

    // 0x14296c138: mov rcx, rdx
    rcx = v11891;

    // 0x14296c13b: shr rcx, 0x3c
    rcx = t229;

    // 0x14296c13f: mov r9, rdx
    r9 = v11891;

    // 0x14296c142: shr r9, 0x20
    r9 = t230;

    // 0x14296c146: shr r9, cl
    r9 = t231;

    // 0x14296c149: xor r9, rdx
    r9 = t232;

    // 0x14296c14c: imul r9, rax
    r9 = t233;

    // 0x14296c150: xor r9, rbx
    r9 = t234;

    // 0x14296c15d: xor rcx, r9
    rcx = t235;

    // 0x14296c160: xor r15, rbx
    r15 = t236;

    // 0x14296c171: add rax, r15
    rax = t237;

    // 0x14296c177: or rcx, r14
    rcx = t238;

    // 0x14296c17a: sete r9b
    r9 = t239;

    // 0x14296c188: mov r14, r10
    r14 = v11709;

    // 0x14296c18b: xor r14, rdx
    r14 = t240;

    // 0x14296c18e: imul r14, rdx
    r14 = t241;

    // 0x14296c192: mov rcx, r14
    rcx = v12002;

    // 0x14296c195: shr rcx, 0x3c
    rcx = t242;

    // 0x14296c199: mov r15, r14
    r15 = v12002;

    // 0x14296c19c: shr r15, 0x20
    r15 = t243;

    // 0x14296c1a0: shr r15, cl
    r15 = t244;

    // 0x14296c1a3: xor r15, r14
    r15 = t245;

    // 0x14296c1a6: imul r15, rdx
    r15 = t246;

    // 0x14296c1aa: xor r15, rbx
    r15 = t247;

    // 0x14296c1c4: sete dl
    rdx = t248;

    // 0x14296c1c7: mov r8, rdx
    r8 = v12079;

    // 0x14296c1d4: mov r10, qword ptr [rbp - 0x88]
    r10 = v9379;

    // 0x14296c1db: xor r10, rdx
    r10 = t249;

    // 0x14296c1de: imul r10, rdx
    r10 = t250;

    // 0x14296c1e2: mov rcx, r10
    rcx = v12094;

    // 0x14296c1e5: shr rcx, 0x3c
    rcx = t251;

    // 0x14296c1e9: mov rbx, r10
    rbx = v12094;

    // 0x14296c1ec: shr rbx, 0x20
    rbx = t252;

    // 0x14296c1f0: shr rbx, cl
    rbx = t253;

    // 0x14296c205: and r8d, r9d
    r8 = t254;

    // 0x14296c208: xor rbx, r10
    rbx = t255;

    // 0x14296c20b: imul rbx, rdx
    rbx = t256;

    // 0x14296c20f: xor rbx, qword ptr [rbp - 0x28]
    rbx = t257;

    // 0x14296c217: mov rdi, r13
    rdi = v11227;

    // 0x14296c21a: and edi, r12d
    rdi = t258;

    // 0x14296c220: imul rax, r8
    rax = t259;

    // 0x14296c224: mov r12, r8
    r12 = v12139;

    // 0x14296c22b: mov r11, qword ptr [rbp - 0x70]
    r11 = v10333;

    // 0x14296c23c: sub rdx, rax
    rdx = t260;

    // 0x14296c242: imul rdx, rcx
    rdx = v12215;

    // 0x14296c246: mov r15, rcx
    r15 = v12223;

    // 0x14296c24d: add rdx, rax
    rdx = t261;

    // 0x14296c250: mov rcx, rbx
    rcx = v12157;

    // 0x14296c253: sub rcx, rdx
    rcx = t262;

    // 0x14296c260: add rax, rcx
    rax = t263;

    // 0x14296c263: imul rax, rdi
    rax = t264;

    // 0x14296c267: mov rbx, rdi
    rbx = v12178;

    // 0x14296c26e: add rax, rdx
    rax = t265;

    // 0x14296c27b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9665;

    // 0x14296c286: mov rcx, rdi
    rcx = v12306;

    // 0x14296c28d: mov r8, rdi
    r8 = v12306;

    // 0x14296c2b3: sub rdx, rax
    rdx = t266;

    // 0x14296c2b6: imul rdx, qword ptr [rbp - 0x68]
    rdx = v12366;

    // 0x14296c2bb: mov rdi, r8
    rdi = v12346;

    // 0x14296c2be: sub rdi, rax
    rdi = t267;

    // 0x14296c2c1: sub rdi, rdx
    rdi = t268;

    // 0x14296c2ce: mov r10, qword ptr [rbp - 0xa8]
    r10 = v10050;

    // 0x14296c2dc: mov rcx, r10
    rcx = v12407;

    // 0x14296c2e3: mov r14, r10
    r14 = v12407;

    // 0x14296c2f7: add rcx, rdi
    rcx = t269;

    // 0x14296c30d: lea rdi, [rdx + rcx]
    rdi = v12374;

    // 0x14296c311: add rdi, rax
    rdi = t270;

    // 0x14296c314: mov r9, r14
    r9 = v12457;

    // 0x14296c317: sub r9, rax
    r9 = t271;

    // 0x14296c31a: sub r9, rdx
    r9 = t272;

    // 0x14296c31d: sub r9, rcx
    r9 = v12488;

    // 0x14296c32a: sub rax, rdi
    rax = t273;

    // 0x14296c32d: imul rax, qword ptr [rbp - 0x90]
    rax = v12506;

    // 0x14296c335: sub r9, rax
    r9 = t274;

    // 0x14296c342: add rcx, r9
    rcx = t275;

    // 0x14296c345: add rdi, qword ptr [rbp - 0xc0]
    rdi = t276;

    // 0x14296c34c: add rdi, rax
    rdi = t277;

    // 0x14296c359: add rax, rdi
    rax = t278;

    // 0x14296c364: add rax, rcx
    rax = v12554;

    // 0x14296c375: mov rax, qword ptr [rbp - 0xe8]
    rax = v10643;

    // 0x14296c37c: imul rcx, rax
    rcx = t279;

    // 0x14296c380: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9269;

    // 0x14296c387: sub rax, r8
    rax = t280;

    // 0x14296c38a: imul r12, rax
    r12 = t281;

    // 0x14296c38e: add r8, r12
    r8 = t282;

    // 0x14296c391: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12125;

    // 0x14296c395: sub rdx, r8
    rdx = t283;

    // 0x14296c398: imul rdx, r15
    rdx = v12617;

    // 0x14296c39c: add r12, rdx
    r12 = t284;

    // 0x14296c39f: sub rax, r12
    rax = t285;

    // 0x14296c3a2: sub rcx, r8
    rcx = t286;

    // 0x14296c3b2: sub r9, r8
    r9 = t287;

    // 0x14296c3b5: lea r10, [r8 + rdx]
    r10 = t288;

    // 0x14296c3b9: sub rcx, rdx
    rcx = t289;

    // 0x14296c3bc: sub r9, rdx
    r9 = t290;

    // 0x14296c3bf: imul rcx, rbx
    rcx = t291;

    // 0x14296c3c3: add r10, rcx
    r10 = t292;

    // 0x14296c3c6: sub rax, rcx
    rax = t293;

    // 0x14296c3c9: sub r9, rcx
    r9 = t294;

    // 0x14296c3cc: imul rax, qword ptr [rbp - 0xb0]
    rax = v12700;

    // 0x14296c3d4: add r10, rax
    r10 = t295;

    // 0x14296c3d7: sub r9, rax
    r9 = t296;

    // 0x14296c3e4: add r8, r9
    r8 = t297;

    // 0x14296c3e7: imul r8, qword ptr [rbp - 0xb8]
    r8 = v12738;

    // 0x14296c3ef: add r8, r10
    r8 = t298;

    // 0x14296c3f2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9379;

    // 0x14296c3f9: mov ecx, edi
    rcx = t299;

    // 0x14296c400: and ecx, ebx
    rcx = t300;

    // 0x14296c402: mov eax, edi
    rax = t301;

    // 0x14296c404: and eax, 0xecf2d3
    rax = t302;

    // 0x14296c409: add eax, eax
    rax = t303;

    // 0x14296c40b: lea r13d, [rdi + 0x1ecf2d3]
    r13 = t304;

    // 0x14296c412: and r13d, ebx
    r13 = t305;

    // 0x14296c415: neg eax
    rax = t306;

    // 0x14296c417: add eax, edi
    rax = t307;

    // 0x14296c419: add eax, 0x1ecf2d3
    rax = t308;

    // 0x14296c41e: and eax, ebx
    rax = t309;

    // 0x14296c420: mov rdx, rdi
    rdx = v12758;

    // 0x14296c423: shr rdx, 0x19
    rdx = t310;

    // 0x14296c427: mov r9d, edx
    r9 = t311;

    // 0x14296c42a: and r9d, ebx
    r9 = t312;

    // 0x14296c42d: mov r10, rdi
    r10 = v12758;

    // 0x14296c430: shr r10, 0x18
    r10 = t313;

    // 0x14296c434: and r10d, 0xa7b86b
    r10 = t314;

    // 0x14296c441: seta r11b
    r11 = t315;

    // 0x14296c44f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11688;

    // 0x14296c45d: adc edx, 0x53dc35
    rdx = t316;

    // 0x14296c463: mov ecx, edx
    rcx = t316;

    // 0x14296c465: sub ecx, r10d
    rcx = t317;

    // 0x14296c468: sub ecx, r11d
    rcx = t318;

    // 0x14296c46b: mov r15d, ecx
    r15 = t318;

    // 0x14296c46e: shl rcx, 0x19
    rcx = t319;

    // 0x14296c472: or rcx, rax
    rcx = t320;

    // 0x14296c475: and r15d, ebx
    r15 = t321;

    // 0x14296c478: and edx, ebx
    rdx = t322;

    // 0x14296c47a: mov rsi, rdi
    rsi = v12758;

    // 0x14296c47d: shr rsi, 0x32
    rsi = t323;

    // 0x14296c481: shr rdi, 0x31
    rdi = t324;

    // 0x14296c485: and edi, 0x494
    rdi = t325;

    // 0x14296c490: seta al
    rax = t326;

    // 0x14296c493: add r10d, r11d
    r10 = t327;

    // 0x14296c496: neg r10d
    r10 = t328;

    // 0x14296c4a3: sete r15b
    r15 = t329;

    // 0x14296c4a7: and r15d, r11d
    r15 = t330;

    // 0x14296c4aa: or r15d, eax
    r15 = t331;

    // 0x14296c4ad: or r15d, edi
    r15 = t332;

    // 0x14296c4b3: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v9101;

    // 0x14296c4ba: mov rax, qword ptr [rbp - 0x10]
    rax = v12566;

    // 0x14296c4c1: adc si, 0
    rsi = t333;

    // 0x14296c4c9: sub esi, r15d
    rsi = t334;

    // 0x14296c4d6: and rcx, rax
    rcx = t335;

    // 0x14296c4d9: add esi, 0x24a
    rsi = t336;

    // 0x14296c4df: shl rsi, 0x32
    rsi = t337;

    // 0x14296c4e3: or rcx, rsi
    rcx = t338;

    // 0x14296c4f0: and rax, rcx
    rax = t339;

    // 0x14296c4f3: shr rcx, 0x22
    rcx = t340;

    // 0x14296c501: imul rdx, rcx
    rdx = t341;

    // 0x14296c50f: imul r10, rax
    r10 = t342;

    // 0x14296c513: add r10, rdx
    r10 = t343;

    // 0x14296c516: mov rax, qword ptr [rbp - 0x68]
    rax = v10437;

    // 0x14296c523: or rax, qword ptr [rbp - 0x18]
    rax = t344;

    // 0x14296c531: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10333;

    // 0x14296c549: mov r15, qword ptr [rbp - 0x100]
    r15 = v10695;

    // 0x14296c550: lea rcx, [r11 + r15]
    rcx = t345;

    // 0x14296c554: imul rcx, rax
    rcx = t346;

    // 0x14296c558: mov r13, qword ptr [rbp - 0x80]
    r13 = v10355;

    // 0x14296c55c: or rax, r13
    rax = v13213;

    // 0x14296c55f: mov r9, qword ptr [rbp - 0x108]
    r9 = v10656;

    // 0x14296c566: mov rsi, r9
    rsi = v13266;

    // 0x14296c569: sub rsi, r10
    rsi = t347;

    // 0x14296c56c: imul rsi, rax
    rsi = t348;

    // 0x14296c570: add rsi, r10
    rsi = t349;

    // 0x14296c588: and r9, 0xffffffffffffff00
    r9 = t350;

    // 0x14296c593: or r9, rdi
    r9 = t351;

    // 0x14296c5a0: imul rdi, r9
    rdi = t352;

    // 0x14296c5a4: sub r9, rsi
    r9 = t353;

    // 0x14296c5a7: mov r12, qword ptr [rbp - 0x90]
    r12 = v10483;

    // 0x14296c5ae: imul r9, r12
    r9 = v13336;

    // 0x14296c5b2: sub rdi, rsi
    rdi = t354;

    // 0x14296c5b5: add rsi, r9
    rsi = t355;

    // 0x14296c5b8: sub rdi, r9
    rdi = t356;

    // 0x14296c5bb: mov r8, qword ptr [rbp - 0x98]
    r8 = v10406;

    // 0x14296c5c6: add rdi, rsi
    rdi = v13358;

    // 0x14296c5cd: mov rsi, qword ptr [rbp - 0x170]
    rsi = v9220;

    // 0x14296c5d4: mov r9, qword ptr [rbp - 0x110]
    r9 = v10708;

    // 0x14296c5db: sub r9, rsi
    r9 = t357;

    // 0x14296c5de: imul r9, qword ptr [rbp - 0x28]
    r9 = v13403;

    // 0x14296c5ed: imul rdi, rsi
    rdi = t358;

    // 0x14296c5f1: sub rdi, r9
    rdi = t359;

    // 0x14296c5f4: imul rdi, qword ptr [rbp - 0x18]
    rdi = t360;

    // 0x14296c5f9: add rdi, r9
    rdi = t361;

    // 0x14296c5fc: add rsi, rdi
    rsi = t362;

    // 0x14296c5ff: neg rdi
    rdi = t363;

    // 0x14296c602: imul rdi, qword ptr [rbp - 0x118]
    rdi = v13449;

    // 0x14296c60a: add rdi, rsi
    rdi = t364;

    // 0x14296c61b: imul rsi, qword ptr [rbp - 0x120]
    rsi = t365;

    // 0x14296c62d: add rdi, rsi
    rdi = t366;

    // 0x14296c630: imul rdi, qword ptr [rbp - 0x78]
    rdi = t367;

    // 0x14296c646: imul rsi, r15
    rsi = t368;

    // 0x14296c64a: add rsi, r11
    rsi = t369;

    // 0x14296c64d: sub rsi, rcx
    rsi = t370;

    // 0x14296c65a: mov r15, qword ptr [rbp - 0x20]
    r15 = v12125;

    // 0x14296c662: add rdi, r11
    rdi = v13241;

    // 0x14296c665: lea r9, [r11 + r15]
    r9 = v13241;

    // 0x14296c669: sub r9, rcx
    r9 = t371;

    // 0x14296c66c: sub rdi, rcx
    rdi = t372;

    // 0x14296c66f: add rcx, rdx
    rcx = t373;

    // 0x14296c676: sub r9, rsi
    r9 = v13551;

    // 0x14296c679: sub rdi, rsi
    rdi = v13559;

    // 0x14296c67c: add rcx, rsi
    rcx = v13567;

    // 0x14296c67f: imul r9, r12
    r9 = v13579;

    // 0x14296c683: sub rdi, r9
    rdi = t374;

    // 0x14296c686: add rcx, r9
    rcx = t375;

    // 0x14296c693: add rdx, rcx
    rdx = t376;

    // 0x14296c69a: mov r11, r8
    r11 = v13374;

    // 0x14296c69d: add rdx, rdi
    rdx = v13625;

    // 0x14296c6b4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10050;

    // 0x14296c6be: imul rsi, rax
    rsi = t377;

    // 0x14296c6cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9339;

    // 0x14296c6d3: imul rax, rdx
    rax = t378;

    // 0x14296c6d7: add rdx, rcx
    rdx = t379;

    // 0x14296c6da: add rax, rcx
    rax = t380;

    // 0x14296c6dd: sub rdx, rsi
    rdx = t381;

    // 0x14296c6e0: sub rax, rsi
    rax = t382;

    // 0x14296c6e3: add rsi, r10
    rsi = t383;

    // 0x14296c6e6: imul rdx, r12
    rdx = v13706;

    // 0x14296c6ea: sub rax, rdx
    rax = t384;

    // 0x14296c6ed: add rsi, rdx
    rsi = t385;

    // 0x14296c6fa: add rcx, rsi
    rcx = t386;

    // 0x14296c701: add rcx, rax
    rcx = v13752;

    // 0x14296c715: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10710;

    // 0x14296c724: add rax, rcx
    rax = v13785;

    // 0x14296c731: mov r10, r12
    r10 = v13344;

    // 0x14296c748: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10723;

    // 0x14296c768: add rsi, rdx
    rsi = v13838;

    // 0x14296c77d: add rax, rdx
    rax = v13864;

    // 0x14296c784: add rax, rsi
    rax = v13854;

    // 0x14296c798: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10736;

    // 0x14296c79f: imul rax, rcx
    rax = t387;

    // 0x14296c7a7: add rax, rcx
    rax = v13905;

    // 0x14296c7b1: mov rax, qword ptr [rbp - 0x148]
    rax = v10615;

    // 0x14296c7bf: mov r8, qword ptr [rbp - 0x140]
    r8 = v10749;

    // 0x14296c7c6: mov rax, r8
    rax = v13947;

    // 0x14296c7e8: mov rdi, qword ptr [rbp - 0x150]
    rdi = v10762;

    // 0x14296c7f7: add rsi, rdx
    rsi = v13964;

    // 0x14296c7fa: add rsi, rcx
    rsi = v13957;

    // 0x14296c7fd: add rax, r8
    rax = v13947;

    // 0x14296c811: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10775;

    // 0x14296c818: sub rsi, r15
    rsi = v14032;

    // 0x14296c81b: mov rcx, rsi
    rcx = v14034;

    // 0x14296c81e: mov r12, qword ptr [rbp - 0x30]
    r12 = v12139;

    // 0x14296c822: imul rcx, r12
    rcx = t388;

    // 0x14296c826: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12066;

    // 0x14296c82a: sub rdi, r15
    rdi = v14050;

    // 0x14296c82d: lea rax, [rcx + r15]
    rax = v14046;

    // 0x14296c831: sub rdi, rcx
    rdi = t389;

    // 0x14296c834: sub rsi, rcx
    rsi = t390;

    // 0x14296c837: mov rcx, rdi
    rcx = v14062;

    // 0x14296c83a: mov r15, qword ptr [rbp - 0x28]
    r15 = v12223;

    // 0x14296c83e: imul rcx, r15
    rcx = v14078;

    // 0x14296c842: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10452;

    // 0x14296c849: mov r9, qword ptr [rbp - 0x18]
    r9 = v12178;

    // 0x14296c84d: or rdx, r9
    rdx = t391;

    // 0x14296c850: sub rsi, rcx
    rsi = t392;

    // 0x14296c853: imul rsi, rdx
    rsi = t393;

    // 0x14296c857: add rax, rcx
    rax = t394;

    // 0x14296c85a: mov rdx, rdi
    rdx = v14062;

    // 0x14296c85d: sub rdx, rcx
    rdx = t395;

    // 0x14296c860: add rax, rsi
    rax = t396;

    // 0x14296c863: sub rdx, rsi
    rdx = t397;

    // 0x14296c866: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v14135;

    // 0x14296c86e: add rdx, rax
    rdx = t398;

    // 0x14296c878: mov r8, qword ptr [rbp - 0x160]
    r8 = v10788;

    // 0x14296c87f: mov rcx, r8
    rcx = v14166;

    // 0x14296c890: mov rax, rcx
    rax = v14170;

    // 0x14296c8a4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10801;

    // 0x14296c8b3: add rsi, rdx
    rsi = v14179;

    // 0x14296c8b6: add rsi, rdi
    rsi = v14185;

    // 0x14296c8b9: add rax, r8
    rax = v14166;

    // 0x14296c8cd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11947;

    // 0x14296c8d1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12157;

    // 0x14296c8d5: sub rdx, rcx
    rdx = t399;

    // 0x14296c8e2: add rax, rdx
    rax = t400;

    // 0x14296c8e5: imul rax, r9
    rax = t401;

    // 0x14296c8e9: add rax, rcx
    rax = t402;

    // 0x14296c8f6: sub rcx, rax
    rcx = t403;

    // 0x14296c8f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v10437;

    // 0x14296c8fd: imul rcx, r8
    rcx = v14289;

    // 0x14296c901: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12346;

    // 0x14296c905: sub rdx, rax
    rdx = t404;

    // 0x14296c908: sub rdx, rcx
    rdx = t405;

    // 0x14296c90b: mov rsi, rdx
    rsi = v14313;

    // 0x14296c918: add rdx, rsi
    rdx = t406;

    // 0x14296c91f: sub r14, rax
    r14 = t407;

    // 0x14296c922: sub r14, rcx
    r14 = t408;

    // 0x14296c925: sub r14, rdx
    r14 = v14345;

    // 0x14296c932: add rsi, r14
    rsi = t409;

    // 0x14296c935: add rax, qword ptr [rbp - 0xc0]
    rax = t410;

    // 0x14296c93c: add rax, rcx
    rax = t411;

    // 0x14296c93f: add rax, rdx
    rax = v14379;

    // 0x14296c94c: add rcx, rax
    rcx = t412;

    // 0x14296c953: add rcx, rsi
    rcx = v14397;

    // 0x14296c967: imul rax, r12
    rax = t413;

    // 0x14296c975: imul rdx, r12
    rdx = t414;

    // 0x14296c983: add rcx, rdx
    rcx = t415;

    // 0x14296c986: imul rcx, r15
    rcx = v14442;

    // 0x14296c98a: sub rdx, rcx
    rdx = t416;

    // 0x14296c997: add rsi, rdx
    rsi = t417;

    // 0x14296c99a: imul rsi, r9
    rsi = t418;

    // 0x14296c99e: sub rdx, rsi
    rdx = t419;

    // 0x14296c9ab: add rdi, rdx
    rdi = t420;

    // 0x14296c9ae: imul rdi, r8
    rdi = v14486;

    // 0x14296c9b2: sub rdx, rdi
    rdx = t421;

    // 0x14296c9bf: add r8, rdx
    r8 = t422;

    // 0x14296c9c6: sub rdx, r8
    rdx = v14498;

    // 0x14296c9d3: add r9, rdx
    r9 = t423;

    // 0x14296c9d6: imul r9, r10
    r9 = v14530;

    // 0x14296c9da: sub rdx, r9
    rdx = t424;

    // 0x14296c9e7: add r10, rdx
    r10 = t425;

    // 0x14296c9ee: add rax, qword ptr [rbp - 0x60]
    rax = t426;

    // 0x14296c9f2: add rax, rcx
    rax = t427;

    // 0x14296c9f5: add rax, rsi
    rax = t428;

    // 0x14296c9f8: add rax, rdi
    rax = t429;

    // 0x14296c9fb: add rax, r8
    rax = v14588;

    // 0x14296c9fe: add rax, r9
    rax = t430;

    // 0x14296ca01: add rax, r10
    rax = v14604;

    // 0x14296ca0e: add rcx, rax
    rcx = t431;

    // 0x14296ca11: add rcx, qword ptr [rbp - 0x10]
    rcx = t432;

    // 0x14296ca15: mov r12, rbx
    r12 = v13084;

    // 0x14296ca1f: pop rbp
    rbp = v8313;

    // 0x140428691: mov rsp, r12
    rsp = v14638;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12750;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13380;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8281;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13461;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13496;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13639;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13764;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8305;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8483;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13795;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8313;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13884;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13915;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13934;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400842d7: mov rdi, r9
    rdi = v14696;

    // 0x1400842da: mov r12d, r8d
    r12 = t433;

    // 0x1400842dd: mov ebx, ecx
    rbx = t434;

    // 0x1400842df: shl rdi, 0x32
    rdi = t435;

    // 0x1400842e3: or rdi, rdx
    rdi = t436;

    // 0x1400842f0: mov rdx, rdi
    rdx = v14863;

    // 0x1400842f3: imul rdx, rax
    rdx = t437;

    // 0x1400842f7: mov r13, rdx
    r13 = v14874;

    // 0x1400842fa: shr r13, 0x20
    r13 = t438;

    // 0x1400842fe: mov rcx, rdx
    rcx = v14874;

    // 0x140084301: shr rcx, 0x3c
    rcx = t439;

    // 0x140084305: shr r13, cl
    r13 = t440;

    // 0x140084308: xor r13, rdx
    r13 = t441;

    // 0x14008430b: imul r13, rax
    r13 = t442;

    // 0x14008430f: xor r13, rdi
    r13 = t443;

    // 0x14008431c: imul rax, r13
    rax = t444;

    // 0x14008432a: xor rcx, rdi
    rcx = t445;

    // 0x14008432d: xor rcx, rax
    rcx = t446;

    // 0x14008433a: imul rax, r13
    rax = t447;

    // 0x140084345: sub rdx, rax
    rdx = t448;

    // 0x140084348: call rdx
    rsp = 0x7fff001feea8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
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
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ba970: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dc79df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dc79f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14121c307: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14121c326: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7c4778e6c579a035;

    // 0x14121c32c: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2811;

    // 0x14121c33d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed042e64b675345f;

    // 0x14121c350: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7c4778e6c579a036;

    // 0x14121c356: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2855;

    // 0x14121c362: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v2868;

    // 0x14121c375: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed042e64b6753460;

    // 0x14121c378: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14121c382: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2909;

    // 0x14121c42d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3088;

    // 0x14121c441: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x14121c467: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3039;

    // 0x14121c47f: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3197;

    // 0x14121c4ca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121c4d1: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3301;

    // 0x14121c50a: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3383;

    // 0x14121c516: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t533;
    *(uint8_t*)0x7fff001fedd6 = t534;
    *(uint8_t*)0x7fff001fedd5 = t535;
    *(uint8_t*)0x7fff001fedd4 = t536;
    *(uint8_t*)0x7fff001fedd3 = t537;
    *(uint8_t*)0x7fff001fedd2 = t538;
    *(uint8_t*)0x7fff001fedd1 = t539;
    *(uint64_t*)0x7fff001fedd0 = v3396;

    // 0x14121c51f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3409;

    // 0x14121c52b: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3422;

    // 0x14121c537: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t540;
    *(uint8_t*)0x7fff001fed3e = t541;
    *(uint8_t*)0x7fff001fed3d = t542;
    *(uint8_t*)0x7fff001fed3c = t543;
    *(uint8_t*)0x7fff001fed3b = t544;
    *(uint8_t*)0x7fff001fed3a = t545;
    *(uint8_t*)0x7fff001fed39 = t546;
    *(uint64_t*)0x7fff001fed38 = v3435;

    // 0x14121c543: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t547;
    *(uint8_t*)0x7fff001fedc6 = t548;
    *(uint8_t*)0x7fff001fedc5 = t549;
    *(uint8_t*)0x7fff001fedc4 = t550;
    *(uint8_t*)0x7fff001fedc3 = t551;
    *(uint8_t*)0x7fff001fedc2 = t552;
    *(uint8_t*)0x7fff001fedc1 = t553;
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x14121c54f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t554;
    *(uint8_t*)0x7fff001fed36 = t555;
    *(uint8_t*)0x7fff001fed35 = t556;
    *(uint8_t*)0x7fff001fed34 = t557;
    *(uint8_t*)0x7fff001fed33 = t558;
    *(uint8_t*)0x7fff001fed32 = t559;
    *(uint8_t*)0x7fff001fed31 = t560;
    *(uint64_t*)0x7fff001fed30 = v3461;

    // 0x14121c55e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3474;

    // 0x14121c56a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3487;

    // 0x14121c579: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3500;

    // 0x14121c588: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3513;

    // 0x14121c597: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t561;
    *(uint8_t*)0x7fff001feda6 = t562;
    *(uint8_t*)0x7fff001feda5 = t563;
    *(uint8_t*)0x7fff001feda4 = t564;
    *(uint8_t*)0x7fff001feda3 = t565;
    *(uint8_t*)0x7fff001feda2 = t566;
    *(uint8_t*)0x7fff001feda1 = t567;
    *(uint64_t*)0x7fff001feda0 = v3526;

    // 0x14121c5a6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t568;
    *(uint8_t*)0x7fff001fed16 = t569;
    *(uint8_t*)0x7fff001fed15 = t570;
    *(uint8_t*)0x7fff001fed14 = t571;
    *(uint8_t*)0x7fff001fed13 = t572;
    *(uint8_t*)0x7fff001fed12 = t573;
    *(uint8_t*)0x7fff001fed11 = t574;
    *(uint64_t*)0x7fff001fed10 = v3539;

    // 0x14121c5b5: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3552;

    // 0x14121c5c4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3565;

    // 0x14121c5d3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t575;
    *(uint8_t*)0x7fff001fed06 = t576;
    *(uint8_t*)0x7fff001fed05 = t577;
    *(uint8_t*)0x7fff001fed04 = t578;
    *(uint8_t*)0x7fff001fed03 = t579;
    *(uint8_t*)0x7fff001fed02 = t580;
    *(uint8_t*)0x7fff001fed01 = t581;
    *(uint64_t*)0x7fff001fed00 = v3578;

    // 0x14121c5e2: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3591;

    // 0x14121c5f1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3604;

    // 0x14121c622: test dil, 4
    *(bytes<0>*)<sym> = 0x4;

    // 0x14121c634: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121c660: cmp r14b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121c66e: cmp r15b, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121c685: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3818;

    // 0x14121c68c: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121c6f5: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3318;

    // 0x14121c71b: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3991;

    // 0x14121c723: cmp r10, r9
    *(bytes<0>*)<sym> = t582;

    // 0x14121c726: adc edi, 0
    *(bytes<0>*)<sym> = t583;

    // 0x14121c75d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4104;

    // 0x14121c7ed: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4260;

    // 0x14121c7f5: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4279;

    // 0x14121c823: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4339;

    // 0x14121c827: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14121c962: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4710;

    // 0x14121c992: mov qword ptr [r14 + rcx], rbx
    *(uint64_t*)0x7fff001ff008 = v4152;

    // 0x14121c9ac: cmp r8, rax
    *(bytes<0>*)<sym> = t584;

    // 0x14121c9f3: and ebx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x14121c9f8: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t586;
    *(uint8_t*)0x7fff001fee26 = t587;
    *(uint8_t*)0x7fff001fee25 = t588;
    *(uint8_t*)0x7fff001fee24 = t589;
    *(uint8_t*)0x7fff001fee23 = t590;
    *(uint8_t*)0x7fff001fee22 = t591;
    *(uint8_t*)0x7fff001fee21 = t592;
    *(uint64_t*)0x7fff001fee20 = v4883;

    // 0x14121ca96: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5076;

    // 0x14121caab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x69d58118b10b5a4f;

    // 0x14121cae9: movups xmmword ptr [rcx + r8], xmm0
    *(uint128_t*)0x7fff001fecd0 = 0x256761689d3fa358;

    // 0x14121cb02: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x70b35506f9d00ea3;

    // 0x14121cb3c: mov word ptr [rcx + r12], r15w
    *(uint16_t*)0x7fff001fecd0 = 0x1b68;

    // 0x14121cb55: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x52a6d0e42d8ae88c;

    // 0x14121cb92: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5347;

    // 0x14121cbe4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5453;

    // 0x14121cbf0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5475;

    // 0x14121cc95: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5664;

    // 0x14121cce2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14121cd20: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v5836;

    // 0x14121ceae: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t593;
    *(uint8_t*)0x7fff001fedee = t594;
    *(uint8_t*)0x7fff001feded = t595;
    *(uint8_t*)0x7fff001fedec = t596;
    *(uint8_t*)0x7fff001fedeb = t597;
    *(uint8_t*)0x7fff001fedea = t598;
    *(uint8_t*)0x7fff001fede9 = t599;
    *(uint64_t*)0x7fff001fede8 = v6337;

    // 0x14121cefd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6381;

    // 0x14121cf1f: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6181;

    // 0x14121cf28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6496;

    // 0x14121cf2f: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6370;

    // 0x14121cf75: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v6345;

    // 0x14121cf79: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v6457;

    // 0x14121cf9c: mov qword ptr [r13 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6611;

    // 0x14121cfa0: mov qword ptr [r13 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v6624;

    // 0x14121cfca: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t614;
    *(uint8_t*)0x7fff001fee76 = t615;
    *(uint8_t*)0x7fff001fee75 = t616;
    *(uint8_t*)0x7fff001fee74 = t617;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = t620;
    *(uint64_t*)0x7fff001fee70 = v6677;

    // 0x14121cfee: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t621;
    *(uint8_t*)0x7fff001fee96 = t622;
    *(uint8_t*)0x7fff001fee95 = t623;
    *(uint8_t*)0x7fff001fee94 = t624;
    *(uint8_t*)0x7fff001fee93 = t625;
    *(uint8_t*)0x7fff001fee92 = t626;
    *(uint8_t*)0x7fff001fee91 = t627;
    *(uint64_t*)0x7fff001fee90 = v6708;

    // 0x14121d0a7: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t628;
    *(uint8_t*)0x7fff001feece = t629;
    *(uint8_t*)0x7fff001feecd = t630;
    *(uint8_t*)0x7fff001feecc = t631;
    *(uint8_t*)0x7fff001feecb = t632;
    *(uint8_t*)0x7fff001feeca = t633;
    *(uint8_t*)0x7fff001feec9 = t634;
    *(uint64_t*)0x7fff001feec8 = v6918;

    // 0x14121d0cd: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6953;

    // 0x14121d0f7: mov qword ptr [r13 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v6984;

    // 0x14121d121: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v7015;

    // 0x14121d14b: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t635;
    *(uint8_t*)0x7fff001fef96 = t636;
    *(uint8_t*)0x7fff001fef95 = t637;
    *(uint8_t*)0x7fff001fef94 = t638;
    *(uint8_t*)0x7fff001fef93 = t639;
    *(uint8_t*)0x7fff001fef92 = t640;
    *(uint8_t*)0x7fff001fef91 = t641;
    *(uint64_t*)0x7fff001fef90 = v7046;

    // 0x14121d244: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t642;
    *(uint8_t*)0x7fff001fef9e = t643;
    *(uint8_t*)0x7fff001fef9d = t644;
    *(uint8_t*)0x7fff001fef9c = t645;
    *(uint8_t*)0x7fff001fef9b = t646;
    *(uint8_t*)0x7fff001fef9a = t647;
    *(uint8_t*)0x7fff001fef99 = t648;
    *(uint64_t*)0x7fff001fef98 = v7077;

    // 0x14121d298: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7383;

    // 0x14121d29f: mov qword ptr [r13 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7391;

    // 0x14121d3cd: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v7565;

    // 0x14121d432: mov qword ptr [r14 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7848;

    // 0x14121d439: mov qword ptr [r14 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v7856;

    // 0x14121d4c9: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8014;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t656;
    *(uint8_t*)0x7fff001feff6 = t657;
    *(uint8_t*)0x7fff001feff5 = t658;
    *(uint8_t*)0x7fff001feff4 = t659;
    *(uint8_t*)0x7fff001feff3 = t660;
    *(uint8_t*)0x7fff001feff2 = t661;
    *(uint8_t*)0x7fff001feff1 = t662;
    *(uint64_t*)0x7fff001feff0 = v8307;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t663;
    *(uint8_t*)0x7fff001fefee = t664;
    *(uint8_t*)0x7fff001fefed = t665;
    *(uint8_t*)0x7fff001fefec = t666;
    *(uint8_t*)0x7fff001fefeb = t667;
    *(uint8_t*)0x7fff001fefea = t668;
    *(uint8_t*)0x7fff001fefe9 = t669;
    *(uint64_t*)0x7fff001fefe8 = v8283;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t670;
    *(uint8_t*)0x7fff001fefe6 = t671;
    *(uint8_t*)0x7fff001fefe5 = t672;
    *(uint8_t*)0x7fff001fefe4 = t673;
    *(uint8_t*)0x7fff001fefe3 = t674;
    *(uint8_t*)0x7fff001fefe2 = t675;
    *(uint8_t*)0x7fff001fefe1 = t676;
    *(uint64_t*)0x7fff001fefe0 = v8291;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v8323;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t684;
    *(uint8_t*)0x7fff001fefd6 = t685;
    *(uint8_t*)0x7fff001fefd5 = t686;
    *(uint8_t*)0x7fff001fefd4 = t687;
    *(uint8_t*)0x7fff001fefd3 = t688;
    *(uint8_t*)0x7fff001fefd2 = t689;
    *(uint8_t*)0x7fff001fefd1 = t690;
    *(uint64_t*)0x7fff001fefd0 = v8321;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8327;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v8438;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v8423;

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
    *(uint64_t*)0x7fff001fee88 = v8281;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t705;
    *(uint8_t*)0x7fff001fee96 = t706;
    *(uint8_t*)0x7fff001fee95 = t707;
    *(uint8_t*)0x7fff001fee94 = t708;
    *(uint8_t*)0x7fff001fee93 = t709;
    *(uint8_t*)0x7fff001fee92 = t710;
    *(uint8_t*)0x7fff001fee91 = t711;
    *(uint64_t*)0x7fff001fee90 = v8480;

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
    *(uint8_t*)0x7fff001feecf = t712;
    *(uint8_t*)0x7fff001feece = t713;
    *(uint8_t*)0x7fff001feecd = t714;
    *(uint8_t*)0x7fff001feecc = t715;
    *(uint8_t*)0x7fff001feecb = t716;
    *(uint8_t*)0x7fff001feeca = t717;
    *(uint8_t*)0x7fff001feec9 = t718;
    *(uint64_t*)0x7fff001feec8 = v8477;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8419;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8695;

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
    *(uint64_t*)0x7fff001fee30 = v8709;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8743;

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
    *(uint8_t*)0x7fff001fee2d = 0xaf;
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2b = 0xed;
    *(uint8_t*)0x7fff001fee2a = 0x55;
    *(uint8_t*)0x7fff001fee29 = 0x8c;
    *(uint64_t*)0x7fff001fee28 = v8756;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t719;
    *(uint8_t*)0x7fff001fee26 = t720;
    *(uint8_t*)0x7fff001fee25 = t721;
    *(uint8_t*)0x7fff001fee24 = t722;
    *(uint8_t*)0x7fff001fee23 = t723;
    *(uint8_t*)0x7fff001fee22 = t724;
    *(uint8_t*)0x7fff001fee21 = t725;
    *(uint64_t*)0x7fff001fee20 = v8471;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8818;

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
    *(uint8_t*)0x7fff001fef2f = t726;
    *(uint8_t*)0x7fff001fef2e = t727;
    *(uint8_t*)0x7fff001fef2d = t728;
    *(uint8_t*)0x7fff001fef2c = t729;
    *(uint8_t*)0x7fff001fef2b = t730;
    *(uint8_t*)0x7fff001fef2a = t731;
    *(uint8_t*)0x7fff001fef29 = t732;
    *(uint64_t*)0x7fff001fef28 = v8301;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8834;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v8305;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t740;
    *(uint8_t*)0x7fff001fef46 = t741;
    *(uint8_t*)0x7fff001fef45 = t742;
    *(uint8_t*)0x7fff001fef44 = t743;
    *(uint8_t*)0x7fff001fef43 = t744;
    *(uint8_t*)0x7fff001fef42 = t745;
    *(uint8_t*)0x7fff001fef41 = t746;
    *(uint64_t*)0x7fff001fef40 = v8483;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v8309;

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
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v8313;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8315;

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
    *(uint8_t*)0x7fff001fef97 = t754;
    *(uint8_t*)0x7fff001fef96 = t755;
    *(uint8_t*)0x7fff001fef95 = t756;
    *(uint8_t*)0x7fff001fef94 = t757;
    *(uint8_t*)0x7fff001fef93 = t758;
    *(uint8_t*)0x7fff001fef92 = t759;
    *(uint8_t*)0x7fff001fef91 = t760;
    *(uint64_t*)0x7fff001fef90 = v8831;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t761;
    *(uint8_t*)0x7fff001fef9e = t762;
    *(uint8_t*)0x7fff001fef9d = t763;
    *(uint8_t*)0x7fff001fef9c = t764;
    *(uint8_t*)0x7fff001fef9b = t765;
    *(uint8_t*)0x7fff001fef9a = t766;
    *(uint8_t*)0x7fff001fef99 = t767;
    *(uint64_t*)0x7fff001fef98 = v8474;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v8327;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c925e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9105;

    // 0x141924b68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9138;

    // 0x141924b79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9159;

    // 0x14296b82a: push rbp
    *(uint8_t*)0x7fff001fee37 = t747;
    *(uint8_t*)0x7fff001fee36 = t748;
    *(uint8_t*)0x7fff001fee35 = t749;
    *(uint8_t*)0x7fff001fee34 = t750;
    *(uint8_t*)0x7fff001fee33 = t751;
    *(uint8_t*)0x7fff001fee32 = t752;
    *(uint8_t*)0x7fff001fee31 = t753;
    *(uint64_t*)0x7fff001fee30 = v8313;

    // 0x14296b83a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t775;
    *(uint8_t*)0x7fff001fecc6 = t776;
    *(uint8_t*)0x7fff001fecc5 = t777;
    *(uint8_t*)0x7fff001fecc4 = t778;
    *(uint8_t*)0x7fff001fecc3 = t779;
    *(uint8_t*)0x7fff001fecc2 = t780;
    *(uint8_t*)0x7fff001fecc1 = t781;
    *(uint64_t*)0x7fff001fecc0 = v9220;

    // 0x14296b849: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9233;

    // 0x14296b861: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x148850d1185e1982;

    // 0x14296b872: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t782;
    *(uint8_t*)0x7fff001fed96 = t783;
    *(uint8_t*)0x7fff001fed95 = t784;
    *(uint8_t*)0x7fff001fed94 = t785;
    *(uint8_t*)0x7fff001fed93 = t786;
    *(uint8_t*)0x7fff001fed92 = t787;
    *(uint8_t*)0x7fff001fed91 = t788;
    *(uint64_t*)0x7fff001fed90 = v9269;

    // 0x14296b890: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x2;
    *(uint64_t*)0x7fff001fedd8 = v9293;

    // 0x14296b8ac: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t789;
    *(uint8_t*)0x7fff001fed6e = t790;
    *(uint8_t*)0x7fff001fed6d = t791;
    *(uint8_t*)0x7fff001fed6c = t792;
    *(uint8_t*)0x7fff001fed6b = t793;
    *(uint8_t*)0x7fff001fed6a = t794;
    *(uint8_t*)0x7fff001fed69 = t795;
    *(uint64_t*)0x7fff001fed68 = v9339;

    // 0x14296b936: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t796;
    *(uint8_t*)0x7fff001fee26 = t797;
    *(uint8_t*)0x7fff001fee25 = t798;
    *(uint8_t*)0x7fff001fee24 = t799;
    *(uint8_t*)0x7fff001fee23 = t800;
    *(uint8_t*)0x7fff001fee22 = t801;
    *(uint8_t*)0x7fff001fee21 = t802;
    *(uint64_t*)0x7fff001fee20 = v9488;

    // 0x14296b947: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t803;
    *(uint8_t*)0x7fff001fedae = t804;
    *(uint8_t*)0x7fff001fedad = t805;
    *(uint8_t*)0x7fff001fedac = t806;
    *(uint8_t*)0x7fff001fedab = t807;
    *(uint8_t*)0x7fff001fedaa = t808;
    *(uint8_t*)0x7fff001feda9 = t809;
    *(uint64_t*)0x7fff001feda8 = v9379;

    // 0x14296b976: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t810;
    *(uint8_t*)0x7fff001fee0e = t811;
    *(uint8_t*)0x7fff001fee0d = t812;
    *(uint8_t*)0x7fff001fee0c = t813;
    *(uint8_t*)0x7fff001fee0b = t814;
    *(uint8_t*)0x7fff001fee0a = t815;
    *(uint8_t*)0x7fff001fee09 = t816;
    *(uint64_t*)0x7fff001fee08 = v9464;

    // 0x14296b987: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t817;
    *(uint8_t*)0x7fff001fede6 = t818;
    *(uint8_t*)0x7fff001fede5 = t819;
    *(uint8_t*)0x7fff001fede4 = t820;
    *(uint8_t*)0x7fff001fede3 = t821;
    *(uint8_t*)0x7fff001fede2 = t822;
    *(uint8_t*)0x7fff001fede1 = t823;
    *(uint64_t*)0x7fff001fede0 = v9592;

    // 0x14296ba21: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9665;

    // 0x14296ba57: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe7;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0x89;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x84;
    *(uint64_t*)0x7fff001fed40 = v9750;

    // 0x14296baae: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v9944;

    // 0x14296bac3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14296bad9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10006;

    // 0x14296bae9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b1a3858830d1e4e;

    // 0x14296baf9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7e7dd1bcb0d598e3;

    // 0x14296bb80: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0x51;
    *(uint8_t*)0x7fff001fed8d = 0xaf;
    *(uint8_t*)0x7fff001fed8c = 0xd7;
    *(uint8_t*)0x7fff001fed8b = 0xed;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v10050;

    // 0x14296bba9: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x41;
    *(uint8_t*)0x7fff001fed5e = 0x2f;
    *(uint8_t*)0x7fff001fed5d = 0x6;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0xd4;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v10103;

    // 0x14296bbff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10036;

    // 0x14296bc09: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10355;

    // 0x14296bc2c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v9959;

    // 0x14296bc33: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10406;

    // 0x14296bc3e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10437;

    // 0x14296bc48: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10452;

    // 0x14296bc55: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x14296bc5d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10483;

    // 0x14296bc6a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10498;

    // 0x14296bc74: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10516;

    // 0x14296bc8f: movzx ecx, al
    *(bytes<0>*)<sym> = t824;
    *(bytes<0>*)<sym> = t825;

    // 0x14296bc95: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t826;
    *(uint8_t*)0x7fff001fed16 = t827;
    *(uint8_t*)0x7fff001fed15 = t828;
    *(uint8_t*)0x7fff001fed14 = t829;
    *(uint8_t*)0x7fff001fed13 = t830;
    *(uint8_t*)0x7fff001fed12 = t831;
    *(uint8_t*)0x7fff001fed11 = t832;
    *(uint64_t*)0x7fff001fed10 = v10570;

    // 0x14296bcb7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v9101;

    // 0x14296bcc7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t833;
    *(uint8_t*)0x7fff001fecee = t834;
    *(uint8_t*)0x7fff001feced = t835;
    *(uint8_t*)0x7fff001fecec = t836;
    *(uint8_t*)0x7fff001feceb = t837;
    *(uint8_t*)0x7fff001fecea = t838;
    *(uint8_t*)0x7fff001fece9 = t839;
    *(uint64_t*)0x7fff001fece8 = v10615;

    // 0x14296bcd2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0xdd;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0x4e;
    *(uint8_t*)0x7fff001fed72 = 0xb3;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v10630;

    // 0x14296bcde: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t840;
    *(uint8_t*)0x7fff001fed4e = t841;
    *(uint8_t*)0x7fff001fed4d = t842;
    *(uint8_t*)0x7fff001fed4c = t843;
    *(uint8_t*)0x7fff001fed4b = t844;
    *(uint8_t*)0x7fff001fed4a = t845;
    *(uint8_t*)0x7fff001fed49 = t846;
    *(uint64_t*)0x7fff001fed48 = v10643;

    // 0x14296bcea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t847;
    *(uint8_t*)0x7fff001fed2e = t848;
    *(uint8_t*)0x7fff001fed2d = t849;
    *(uint8_t*)0x7fff001fed2c = t850;
    *(uint8_t*)0x7fff001fed2b = t851;
    *(uint8_t*)0x7fff001fed2a = t852;
    *(uint8_t*)0x7fff001fed29 = t853;
    *(uint64_t*)0x7fff001fed28 = v10656;

    // 0x14296bcf9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t854;
    *(uint8_t*)0x7fff001fedbe = t855;
    *(uint8_t*)0x7fff001fedbd = t856;
    *(uint8_t*)0x7fff001fedbc = t857;
    *(uint8_t*)0x7fff001fedbb = t858;
    *(uint8_t*)0x7fff001fedba = t859;
    *(uint8_t*)0x7fff001fedb9 = t860;
    *(uint64_t*)0x7fff001fedb8 = v10669;

    // 0x14296bd05: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v10682;

    // 0x14296bd11: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t861;
    *(uint8_t*)0x7fff001fed36 = t862;
    *(uint8_t*)0x7fff001fed35 = t863;
    *(uint8_t*)0x7fff001fed34 = t864;
    *(uint8_t*)0x7fff001fed33 = t865;
    *(uint8_t*)0x7fff001fed32 = t866;
    *(uint8_t*)0x7fff001fed31 = t867;
    *(uint64_t*)0x7fff001fed30 = v10695;

    // 0x14296bd28: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10710;

    // 0x14296bd37: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10723;

    // 0x14296bd46: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t868;
    *(uint8_t*)0x7fff001fecfe = t869;
    *(uint8_t*)0x7fff001fecfd = t870;
    *(uint8_t*)0x7fff001fecfc = t871;
    *(uint8_t*)0x7fff001fecfb = t872;
    *(uint8_t*)0x7fff001fecfa = t873;
    *(uint8_t*)0x7fff001fecf9 = t874;
    *(uint64_t*)0x7fff001fecf8 = v10736;

    // 0x14296bd55: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10749;

    // 0x14296bd64: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10762;

    // 0x14296bd73: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t875;
    *(uint8_t*)0x7fff001fecde = t876;
    *(uint8_t*)0x7fff001fecdd = t877;
    *(uint8_t*)0x7fff001fecdc = t878;
    *(uint8_t*)0x7fff001fecdb = t879;
    *(uint8_t*)0x7fff001fecda = t880;
    *(uint8_t*)0x7fff001fecd9 = t881;
    *(uint64_t*)0x7fff001fecd8 = v10775;

    // 0x14296bd82: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10788;

    // 0x14296bd91: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10801;

    // 0x14296bdaa: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff02f = t882;
    *(uint8_t*)0x7fff001ff02e = t883;
    *(uint8_t*)0x7fff001ff02d = t884;
    *(uint8_t*)0x7fff001ff02c = t885;
    *(uint8_t*)0x7fff001ff02b = t886;
    *(uint8_t*)0x7fff001ff02a = t887;
    *(uint8_t*)0x7fff001ff029 = t888;
    *(uint64_t*)0x7fff001ff028 = v10814;

    // 0x14296bdf7: mov eax, edx
    *(bytes<0>*)<sym> = t889;

    // 0x14296bdf9: and eax, r11d
    *(bytes<0>*)<sym> = t890;

    // 0x14296bdfc: lea r8d, [rdx + 8]
    *(bytes<0>*)<sym> = t891;

    // 0x14296be00: and r8d, r11d
    *(bytes<0>*)<sym> = t892;

    // 0x14296be06: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t893;
    *(uint8_t*)0x7fff001fed26 = t894;
    *(uint8_t*)0x7fff001fed25 = t895;
    *(uint8_t*)0x7fff001fed24 = t896;
    *(uint8_t*)0x7fff001fed23 = t897;
    *(uint8_t*)0x7fff001fed22 = t898;
    *(uint8_t*)0x7fff001fed21 = t899;
    *(uint64_t*)0x7fff001fed20 = v10708;

    // 0x14296be11: mov r9d, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x14296be14: and r9d, r11d
    *(bytes<0>*)<sym> = t901;

    // 0x14296be17: cmp r8d, eax
    *(bytes<0>*)<sym> = t902;

    // 0x14296be1a: adc ecx, 0
    *(bytes<0>*)<sym> = t903;

    // 0x14296be1d: mov qword ptr [rsi + r15], rdi
    *(uint8_t*)0x7fff001ff027 = t904;
    *(uint8_t*)0x7fff001ff026 = t905;
    *(uint8_t*)0x7fff001ff025 = t906;
    *(uint8_t*)0x7fff001ff024 = t907;
    *(uint8_t*)0x7fff001ff023 = t908;
    *(uint8_t*)0x7fff001ff022 = t909;
    *(uint8_t*)0x7fff001ff021 = t910;
    *(uint64_t*)0x7fff001ff020 = v10881;

    // 0x14296be2a: and eax, r11d
    *(bytes<0>*)<sym> = t911;

    // 0x14296be34: cmp eax, r9d
    *(bytes<0>*)<sym> = t912;

    // 0x14296be3b: movzx eax, si
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x14296be6c: and edi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x14296be82: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b1a3858830d1e4d;

    // 0x14296be96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7e7dd1bcb0d598e4;

    // 0x14296c02b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xa8;
    *(uint8_t*)0x7fff001fedc6 = 0x8f;
    *(uint8_t*)0x7fff001fedc5 = 0xe3;
    *(uint8_t*)0x7fff001fedc4 = 0xc;
    *(uint8_t*)0x7fff001fedc3 = 0x61;
    *(uint8_t*)0x7fff001fedc2 = 0xad;
    *(uint8_t*)0x7fff001fedc1 = 0xe6;
    *(uint64_t*)0x7fff001fedc0 = v10333;

    // 0x14296c082: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x42;
    *(uint64_t*)0x7fff001fed50 = v11688;

    // 0x14296c163: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t916;
    *(uint8_t*)0x7fff001fede6 = t917;
    *(uint8_t*)0x7fff001fede5 = t918;
    *(uint8_t*)0x7fff001fede4 = t919;
    *(uint8_t*)0x7fff001fede3 = t920;
    *(uint8_t*)0x7fff001fede2 = t921;
    *(uint8_t*)0x7fff001fede1 = t922;
    *(uint64_t*)0x7fff001fede0 = v11947;

    // 0x14296c1b9: cmp r15, rcx
    *(bytes<0>*)<sym> = t923;

    // 0x14296c1c0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12066;

    // 0x14296c201: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12125;

    // 0x14296c205: and r8d, r9d
    *(bytes<0>*)<sym> = t924;

    // 0x14296c213: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t925;
    *(uint8_t*)0x7fff001fedf6 = t926;
    *(uint8_t*)0x7fff001fedf5 = t927;
    *(uint8_t*)0x7fff001fedf4 = t928;
    *(uint8_t*)0x7fff001fedf3 = t929;
    *(uint8_t*)0x7fff001fedf2 = t930;
    *(uint8_t*)0x7fff001fedf1 = t931;
    *(uint64_t*)0x7fff001fedf0 = v12157;

    // 0x14296c21a: and edi, r12d
    *(bytes<0>*)<sym> = t932;

    // 0x14296c227: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t933;
    *(uint8_t*)0x7fff001fee06 = t934;
    *(uint8_t*)0x7fff001fee05 = t935;
    *(uint8_t*)0x7fff001fee04 = t936;
    *(uint8_t*)0x7fff001fee03 = t937;
    *(uint8_t*)0x7fff001fee02 = t938;
    *(uint8_t*)0x7fff001fee01 = t939;
    *(uint64_t*)0x7fff001fee00 = v12139;

    // 0x14296c249: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12223;

    // 0x14296c26a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t940;
    *(uint8_t*)0x7fff001fee1e = t941;
    *(uint8_t*)0x7fff001fee1d = t942;
    *(uint8_t*)0x7fff001fee1c = t943;
    *(uint8_t*)0x7fff001fee1b = t944;
    *(uint8_t*)0x7fff001fee1a = t945;
    *(uint8_t*)0x7fff001fee19 = t946;
    *(uint64_t*)0x7fff001fee18 = v12178;

    // 0x14296c2a5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xe;
    *(uint8_t*)0x7fff001fedee = 0x7a;
    *(uint8_t*)0x7fff001feded = 0x81;
    *(uint8_t*)0x7fff001fedec = 0x57;
    *(uint8_t*)0x7fff001fedeb = 0x4;
    *(uint8_t*)0x7fff001fedea = 0xdc;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v12346;

    // 0x14296c367: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t947;
    *(uint8_t*)0x7fff001fee26 = t948;
    *(uint8_t*)0x7fff001fee25 = t949;
    *(uint8_t*)0x7fff001fee24 = t950;
    *(uint8_t*)0x7fff001fee23 = t951;
    *(uint8_t*)0x7fff001fee22 = t952;
    *(uint8_t*)0x7fff001fee21 = t953;
    *(uint64_t*)0x7fff001fee20 = v12566;

    // 0x14296c3f9: mov ecx, edi
    *(bytes<0>*)<sym> = t954;

    // 0x14296c400: and ecx, ebx
    *(bytes<0>*)<sym> = t955;

    // 0x14296c402: mov eax, edi
    *(bytes<0>*)<sym> = t954;

    // 0x14296c404: and eax, 0xecf2d3
    *(bytes<0>*)<sym> = t956;

    // 0x14296c409: add eax, eax
    *(bytes<0>*)<sym> = t957;

    // 0x14296c40b: lea r13d, [rdi + 0x1ecf2d3]
    *(bytes<0>*)<sym> = t958;

    // 0x14296c412: and r13d, ebx
    *(bytes<0>*)<sym> = t959;

    // 0x14296c415: neg eax
    *(bytes<0>*)<sym> = t960;

    // 0x14296c417: add eax, edi
    *(bytes<0>*)<sym> = t961;

    // 0x14296c419: add eax, 0x1ecf2d3
    *(bytes<0>*)<sym> = t962;

    // 0x14296c41e: and eax, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x14296c427: mov r9d, edx
    *(bytes<0>*)<sym> = t964;

    // 0x14296c42a: and r9d, ebx
    *(bytes<0>*)<sym> = t965;

    // 0x14296c434: and r10d, 0xa7b86b
    *(bytes<0>*)<sym> = t966;

    // 0x14296c43e: cmp eax, r13d
    *(bytes<0>*)<sym> = t967;

    // 0x14296c456: mov qword ptr [r15 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v12895;

    // 0x14296c45a: cmp r13d, ecx
    *(bytes<0>*)<sym> = t968;

    // 0x14296c45d: adc edx, 0x53dc35
    *(bytes<0>*)<sym> = t969;

    // 0x14296c465: sub ecx, r10d
    *(bytes<0>*)<sym> = t970;

    // 0x14296c468: sub ecx, r11d
    *(bytes<0>*)<sym> = t971;

    // 0x14296c475: and r15d, ebx
    *(bytes<0>*)<sym> = t972;

    // 0x14296c478: and edx, ebx
    *(bytes<0>*)<sym> = t973;

    // 0x14296c485: and edi, 0x494
    *(bytes<0>*)<sym> = t974;

    // 0x14296c48d: cmp r15d, edx
    *(bytes<0>*)<sym> = t975;

    // 0x14296c493: add r10d, r11d
    *(bytes<0>*)<sym> = t976;

    // 0x14296c496: neg r10d
    *(bytes<0>*)<sym> = t977;

    // 0x14296c49c: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t978;

    // 0x14296c4a7: and r15d, r11d
    *(bytes<0>*)<sym> = t979;

    // 0x14296c4aa: or r15d, eax
    *(bytes<0>*)<sym> = t980;

    // 0x14296c4ad: or r15d, edi
    *(bytes<0>*)<sym> = t981;

    // 0x14296c4b0: cmp edx, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x14296c4be: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t983;
    *(uint8_t*)0x7fff001fee46 = t984;
    *(uint8_t*)0x7fff001fee45 = t985;
    *(uint8_t*)0x7fff001fee44 = t986;
    *(uint8_t*)0x7fff001fee43 = t987;
    *(uint8_t*)0x7fff001fee42 = t988;
    *(uint8_t*)0x7fff001fee41 = t989;
    *(uint64_t*)0x7fff001fee40 = v13086;

    // 0x14296c4c5: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t990;
    *(uint8_t*)0x7fff001fee4e = t991;
    *(uint8_t*)0x7fff001fee4d = t992;
    *(uint8_t*)0x7fff001fee4c = t993;
    *(uint8_t*)0x7fff001fee4b = t994;
    *(uint8_t*)0x7fff001fee4a = t995;
    *(uint8_t*)0x7fff001fee49 = t996;
    *(uint64_t*)0x7fff001fee48 = v12750;

    // 0x14296c4c9: sub esi, r15d
    *(bytes<0>*)<sym> = t997;

    // 0x14296c4d9: add esi, 0x24a
    *(bytes<0>*)<sym> = t998;

    // 0x14296c5c9: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t999;
    *(uint8_t*)0x7fff001fee76 = t1000;
    *(uint8_t*)0x7fff001fee75 = t1001;
    *(uint8_t*)0x7fff001fee74 = t1002;
    *(uint8_t*)0x7fff001fee73 = t1003;
    *(uint8_t*)0x7fff001fee72 = t1004;
    *(uint8_t*)0x7fff001fee71 = t1005;
    *(uint64_t*)0x7fff001fee70 = v13380;

    // 0x14296c60d: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t1006;
    *(uint8_t*)0x7fff001fee96 = t1007;
    *(uint8_t*)0x7fff001fee95 = t1008;
    *(uint8_t*)0x7fff001fee94 = t1009;
    *(uint8_t*)0x7fff001fee93 = t1010;
    *(uint8_t*)0x7fff001fee92 = t1011;
    *(uint8_t*)0x7fff001fee91 = t1012;
    *(uint64_t*)0x7fff001fee90 = v13461;

    // 0x14296c635: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t1013;
    *(uint8_t*)0x7fff001feece = t1014;
    *(uint8_t*)0x7fff001feecd = t1015;
    *(uint8_t*)0x7fff001feecc = t1016;
    *(uint8_t*)0x7fff001feecb = t1017;
    *(uint8_t*)0x7fff001feeca = t1018;
    *(uint8_t*)0x7fff001feec9 = t1019;
    *(uint64_t*)0x7fff001feec8 = v13496;

    // 0x14296c6a0: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1020;
    *(uint8_t*)0x7fff001fef2e = t1021;
    *(uint8_t*)0x7fff001fef2d = t1022;
    *(uint8_t*)0x7fff001fef2c = t1023;
    *(uint8_t*)0x7fff001fef2b = t1024;
    *(uint8_t*)0x7fff001fef2a = t1025;
    *(uint8_t*)0x7fff001fef29 = t1026;
    *(uint64_t*)0x7fff001fef28 = v13639;

    // 0x14296c704: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1027;
    *(uint8_t*)0x7fff001fef36 = t1028;
    *(uint8_t*)0x7fff001fef35 = t1029;
    *(uint8_t*)0x7fff001fef34 = t1030;
    *(uint8_t*)0x7fff001fef33 = t1031;
    *(uint8_t*)0x7fff001fef32 = t1032;
    *(uint8_t*)0x7fff001fef31 = t1033;
    *(uint64_t*)0x7fff001fef30 = v13764;

    // 0x14296c727: mov qword ptr [rbx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13795;

    // 0x14296c787: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13884;

    // 0x14296c7aa: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1034;
    *(uint8_t*)0x7fff001fef96 = t1035;
    *(uint8_t*)0x7fff001fef95 = t1036;
    *(uint8_t*)0x7fff001fef94 = t1037;
    *(uint8_t*)0x7fff001fef93 = t1038;
    *(uint8_t*)0x7fff001fef92 = t1039;
    *(uint8_t*)0x7fff001fef91 = t1040;
    *(uint64_t*)0x7fff001fef90 = v13915;

    // 0x14296c7b8: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1041;
    *(uint8_t*)0x7fff001fef9e = t1042;
    *(uint8_t*)0x7fff001fef9d = t1043;
    *(uint8_t*)0x7fff001fef9c = t1044;
    *(uint8_t*)0x7fff001fef9b = t1045;
    *(uint8_t*)0x7fff001fef9a = t1046;
    *(uint8_t*)0x7fff001fef99 = t1047;
    *(uint64_t*)0x7fff001fef98 = v13934;

    // 0x14296c803: mov qword ptr [rbx + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14002;

    // 0x14296c80a: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13994;

    // 0x14296c871: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1048;
    *(uint8_t*)0x7fff001fefb6 = t1049;
    *(uint8_t*)0x7fff001fefb5 = t1050;
    *(uint8_t*)0x7fff001fefb4 = t1051;
    *(uint8_t*)0x7fff001fefb3 = t1052;
    *(uint8_t*)0x7fff001fefb2 = t1053;
    *(uint8_t*)0x7fff001fefb1 = t1054;
    *(uint64_t*)0x7fff001fefb0 = v14147;

    // 0x14296c8bf: mov qword ptr [rbx + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v14223;

    // 0x14296c8c6: mov qword ptr [rbx + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v14215;

    // 0x14296c956: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1055;
    *(uint8_t*)0x7fff001fefde = t1056;
    *(uint8_t*)0x7fff001fefdd = t1057;
    *(uint8_t*)0x7fff001fefdc = t1058;
    *(uint8_t*)0x7fff001fefdb = t1059;
    *(uint8_t*)0x7fff001fefda = t1060;
    *(uint8_t*)0x7fff001fefd9 = t1061;
    *(uint64_t*)0x7fff001fefd8 = v14409;

    // 0x140428694: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x140428699;

    // 0x1404286a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1404286a5;

    // 0x1400842c4: push r15
    *(uint8_t*)0x7fff001feff7 = t1062;
    *(uint8_t*)0x7fff001feff6 = t1063;
    *(uint8_t*)0x7fff001feff5 = t1064;
    *(uint8_t*)0x7fff001feff4 = t1065;
    *(uint8_t*)0x7fff001feff3 = t1066;
    *(uint8_t*)0x7fff001feff2 = t1067;
    *(uint8_t*)0x7fff001feff1 = t1068;
    *(uint64_t*)0x7fff001feff0 = v14702;

    // 0x1400842c6: push r14
    *(uint8_t*)0x7fff001fefef = t1069;
    *(uint8_t*)0x7fff001fefee = t1070;
    *(uint8_t*)0x7fff001fefed = t1071;
    *(uint8_t*)0x7fff001fefec = t1072;
    *(uint8_t*)0x7fff001fefeb = t1073;
    *(uint8_t*)0x7fff001fefea = t1074;
    *(uint8_t*)0x7fff001fefe9 = t1075;
    *(uint64_t*)0x7fff001fefe8 = v14678;

    // 0x1400842c8: push r13
    *(uint8_t*)0x7fff001fefe7 = t1076;
    *(uint8_t*)0x7fff001fefe6 = t1077;
    *(uint8_t*)0x7fff001fefe5 = t1078;
    *(uint8_t*)0x7fff001fefe4 = t1079;
    *(uint8_t*)0x7fff001fefe3 = t1080;
    *(uint8_t*)0x7fff001fefe2 = t1081;
    *(uint8_t*)0x7fff001fefe1 = t1082;
    *(uint64_t*)0x7fff001fefe0 = v14700;

    // 0x1400842ca: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14676;

    // 0x1400842cc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1083;
    *(uint8_t*)0x7fff001fefd6 = t1084;
    *(uint8_t*)0x7fff001fefd5 = t1085;
    *(uint8_t*)0x7fff001fefd4 = t1086;
    *(uint8_t*)0x7fff001fefd3 = t1087;
    *(uint8_t*)0x7fff001fefd2 = t1088;
    *(uint8_t*)0x7fff001fefd1 = t1089;
    *(uint64_t*)0x7fff001fefd0 = v14686;

    // 0x1400842cd: push rdi
    *(uint8_t*)0x7fff001fefcf = t1090;
    *(uint8_t*)0x7fff001fefce = t1091;
    *(uint8_t*)0x7fff001fefcd = t1092;
    *(uint8_t*)0x7fff001fefcc = t1093;
    *(uint8_t*)0x7fff001fefcb = t1094;
    *(uint8_t*)0x7fff001fefca = t1095;
    *(uint8_t*)0x7fff001fefc9 = t1096;
    *(uint64_t*)0x7fff001fefc8 = v14718;

    // 0x1400842ce: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1097;
    *(uint8_t*)0x7fff001fefc6 = t1098;
    *(uint8_t*)0x7fff001fefc5 = t1099;
    *(uint8_t*)0x7fff001fefc4 = t1100;
    *(uint8_t*)0x7fff001fefc3 = t1101;
    *(uint8_t*)0x7fff001fefc2 = t1102;
    *(uint8_t*)0x7fff001fefc1 = t1103;
    *(uint64_t*)0x7fff001fefc0 = v14708;

    // 0x1400842cf: push rbx
    *(uint8_t*)0x7fff001fefbf = t1104;
    *(uint8_t*)0x7fff001fefbe = t1105;
    *(uint8_t*)0x7fff001fefbd = t1106;
    *(uint8_t*)0x7fff001fefbc = t1107;
    *(uint8_t*)0x7fff001fefbb = t1108;
    *(uint8_t*)0x7fff001fefba = t1109;
    *(uint8_t*)0x7fff001fefb9 = t1110;
    *(uint64_t*)0x7fff001fefb8 = v14716;

    // 0x1400842da: mov r12d, r8d
    *(bytes<0>*)<sym> = t1111;

    // 0x1400842dd: mov ebx, ecx
    *(bytes<0>*)<sym> = t1112;

    // 0x140084348: call rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x8;
    *(uint8_t*)0x7fff001feea9 = 0x43;
    *(uint64_t*)0x7fff001feea8 = 0x14008434a;

    // 0x3dc68ce82f68ce59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x3dc68ce82f68ce5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x3dc68ce82f68ce5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x3dc68ce82f68ce5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x3dc68ce82f68ce61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x3dc68ce82f68ce63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x3dc68ce82f68ce65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x3dc68ce82f68ce67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x3dc68ce82f68ce69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x3dc68ce82f68ce6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x3dc68ce82f68ce6d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x3dc68ce82f68ce6f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x3dc68ce82f68ce71: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x3dc68ce82f68ce73: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x3dc68ce82f68ce75: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x3dc68ce82f68ce77: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x3dc68ce82f68ce79: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x3dc68ce82f68ce7b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x3dc68ce82f68ce7d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x3dc68ce82f68ce7f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x3dc68ce82f68ce81: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x3dc68ce82f68ce83: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x3dc68ce82f68ce85: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x3dc68ce82f68ce87: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x3dc68ce82f68ce89: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x3dc68ce82f68ce8b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x3dc68ce82f68ce8d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x3dc68ce82f68ce8f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x3dc68ce82f68ce91: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x3dc68ce82f68ce93: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x3dc68ce82f68ce95: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x3dc68ce82f68ce97: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x3dc68ce82f68ce99: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x3dc68ce82f68ce9b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x3dc68ce82f68ce9d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x3dc68ce82f68ce9f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x3dc68ce82f68cea1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x3dc68ce82f68cea3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x3dc68ce82f68cea5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x3dc68ce82f68cea7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x3dc68ce82f68cea9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;
```
