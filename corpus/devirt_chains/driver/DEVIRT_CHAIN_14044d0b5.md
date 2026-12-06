# Devirtualized pseudocode — chain driver_14044d0b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d0b5` |
| seed | `0xdc55b9c8ce07343a` |
| insns_emulated | `3512` |
| expected_insns | `1480` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403f35d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3120 |
| raw mem_writes | 3074 |
| stmts after lifting | 6194 |
| constant-only writes before fold | 3730 |
| constant-only writes after fold  | 3730 |
| byte-stores coalesced | 329 |
| stmts killed by DCE | 2920 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3222 - v2792)
    t3 = (v3235 - v3172)
    t4 = (v3172 + v2792)
    t5 = (v3332 + v3313)
    t6 = (v3599 - v3446)
    t7 = (v3612 + v3633)
    t8 = (v3655 - v3446)
    t9 = (v3663 - v3649)
   t10 = (v3592 + v3446)
   t11 = (v3691 - v3683)
   t12 = (v3706 + v3588)
   t13 = (v3714 - v3649)
   t14 = (v3751 + v3743)
   t15 = (v3683 + v3649)
   t16 = (v3866 - v3868)
   t17 = (v3870 + v3722)
   t18 = (v3911 + v3919)
   t19 = (v3935 & v3937)
   t20 = (v3987 & v3937)
   t21 = (v4007 >> 0x26)
   t22 = zext<?>(v4046)
   t23 = (v4242 + 0xa)
   t24 = (v4244 & v4252)
   t25 = zext<?>(v4271)
   t26 = (v4272 << 0x26)
   t27 = (v4280 | v4254)
   t28 = (v4296 - v4287)
   t29 = (v4310 - v4287)
   t30 = (v4287 + v4306)
   t31 = (v4312 - v4306)
   t32 = (v5577 - v5570)
   t33 = (v5587 + v5579)
   t34 = (v5608 - v5612)
   t35 = (v5614 + v5599)
   t36 = (v5622 - v5570)
   t37 = (v5638 - v5634)
   t38 = (v5654 + v5646)
   t39 = (v5589 - v5634)
   t40 = (v5570 + v5612)
   t41 = (v5750 + v5634)
   t42 = (v5807 + 0x8)
   t43 = (v5809 & v5817)
   t44 = zext<?>(v5840)
   t45 = (v5841 << 0x26)
   t46 = (v5849 | v5819)
   t47 = (v5863 - v5856)
   t48 = (v5885 + v5748)
   t49 = (v5892 - v5873)
   t50 = (v5902 - v5877)
   t51 = (v5931 + v5923)
   t52 = (v5865 - v5877)
   t53 = (v5877 + v5910)
   t54 = (v5900 - v5977)
   t55 = (v5998 + v5979)
   t56 = (v6000 + v6008)
   t57 = (v6041 + 0x10)
   t58 = (v6043 & v6051)
   t59 = zext<?>(v6070)
   t60 = (v6071 << 0x26)
   t61 = (v6079 | v6053)
   t62 = (v6093 - v6086)
   t63 = (v6111 - v6086)
   t64 = (v6086 + v6105)
   t65 = (v6113 - v6105)
   t66 = (v6480 - v6430)
   t67 = (v6627 + v6482)
   t68 = (v6642 + v6634)
   t69 = (v6688 + v6510)
   t70 = (v6703 + v6695)
   t71 = (v8339 & v8335)
   t72 = (v8341 + v8341)
   t73 = (v8337 + v8335)
   t74 = (v8356 - v8348)
   t75 = (v8358 & v8368)
   t76 = (v8377 >> 0x26)
   t77 = (v8337 >> 0x25)
   t78 = zext<?>(v8393)
   t79 = (v8360 & v8368)
   t80 = concat(0x0, (((~(v8417) & ~(v8421)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v8425)
   t82 = zext<?>(v8441)
   t83 = zext<?>(v8450)
   t84 = zext<?>(v8459)
   t85 = (v8460 << 0x26)
   t86 = (v8468 | v8401)
   t87 = (v8513 - v8475)
   t88 = (v8529 - v8475)
   t89 = (v8531 - v8525)
   t90 = (v8515 - v8525)
   t91 = (v8525 + v8475)
   t92 = (v8654 - v8646)
   t93 = (v8636 - v8646)
   t94 = concat(extract<63:8>(v8710), 0x1)
   t95 = (v8650 - v8475)
   t96 = (v8942 + v8475)
   t97 = (v9345 - v9347)
   t98 = (v9359 + v9347)
   t99 = (v9475 + v2792)
  t100 = (v9521 + v3313)
  t101 = (v9531 + v9392)
  t102 = (v9552 & v9543)
  t103 = (v9563 & v9543)
  t104 = concat(0x0, (((~(v9608) & ~(v9612)) == 1) ? 0x1 : 0x0))
  t105 = (0x18 + v9485)
  t106 = zext<?>(v9730)
  t107 = (v9624 & v9543)
  t108 = zext<?>(v9773)
  t109 = (v9774 << 0x26)
  t110 = (v9782 | v9758)
  t111 = (v9796 - v9789)
  t112 = (v9789 + v9812)
  t113 = (v9837 - v9816)
  t114 = (v9852 + v9844)
  t115 = (v9808 - v9866)
  t116 = (v9995 - v10002)
  t117 = (v10038 + v10030)
  t118 = (v10075 + v10077)
  t119 = (v10079 - v10122)
  t120 = (v10120 - v10122)
  t121 = (v10122 + v9384)
  t122 = (v10455 - v10449)
  t123 = (v10459 - v10601)
  t124 = (v10814 + v10822)
  t125 = (v10851 - v10847)
  t126 = (v10824 - v10847)
  t127 = (v10449 + v10871)
  t128 = (v10890 + v10847)
  t129 = (v10861 - v10908)
  t130 = (v10898 + v10908)
  t131 = (v12633 - v12554)
  t132 = (v12643 + v12635)
  t133 = (v12657 - v12653)
  t134 = (v12653 + v12554)
  t135 = (v12747 - v12743)
  t136 = (v12743 + v12554)
  t137 = (v12833 + v12635)
  t138 = (v12848 + v12840)
  t139 = (v12554 + v12858)
  t140 = (v12601 - v12858)
  t141 = (v15150 - v15152)
  t142 = (v15181 - v15152)
  t143 = (v15183 - v15166)
  t144 = (v15199 + v15166)
  t145 = (v15170 - v15205)
  t146 = (v15205 + v15152)
  t147 = -(v15205)
  t148 = (v15221 + v15233)
  t149 = (v15213 - v15233)
  t150 = (v15273 + v15237)
  t151 = (v15311 - v15309)
  t152 = (v15309 + v15323)
  t153 = (v15335 - v15327)
  t154 = (v15323 + v15345)
  t155 = (v15313 - v15360)
  t156 = (v15376 - v15327)
  t157 = (v15378 - v15345)
  t158 = (v15345 + v15327)
  t159 = (v15368 - v15404)
  t160 = (v15394 + v15404)
  t161 = (v15416 + v15424)
  t162 = -(v15152)
  t163 = (v15583 + v15152)
  t164 = -(v15606)
  t165 = (v15618 + v15606)
  t166 = -(v16259)
  t167 = (v16271 + v16259)
  t168 = -(v16294)
  t169 = (v16306 + v16294)
  t170 = -(v16329)
  t171 = (v16341 + v16329)
  t172 = -(v16366)
  t173 = (v16376 + v16366)
  t174 = (v16399 - v16329)
  t175 = (v16366 - v16329)
  t176 = (v16436 - v16423)
  t177 = (v16329 + v16423)
  t178 = (v16401 - v16423)
  t179 = (v16456 + v16452)
  t180 = (v16472 - v16452)
  t181 = (v16490 + v16474)
  t182 = zext<?>(v16975)
  t183 = zext<?>(v17036)
  t184 = zext<?>(v17127)
  t185 = zext<?>(v17188)
  t186 = zext<?>(v17219)
  t187 = zext<?>(v17250)
  t188 = zext<?>(v17431)
  t189 = zext<?>(v17522)
  t190 = zext<?>(v17583)
  t191 = zext<?>(v17674)
  t192 = (v18089 ^ v18087)
  t193 = (v18091 * v18087)
  t194 = (v18102 >> 0x3c)
  t195 = (v18111 >> 0x20)
  t196 = (v18113 >> (zext<64>(extract<7:0>(v18104)) & 0x3f))
  t197 = (v18129 ^ v18127)
  t198 = (v18131 * v18127)
  t199 = (v18142 >> 0x3c)
  t200 = (v18151 >> 0x20)
  t201 = (v18153 >> (zext<64>(extract<7:0>(v18144)) & 0x3f))
  t202 = (v18120 ^ v18098)
  t203 = (v18167 * v18087)
  t204 = (v18160 ^ v18138)
  t205 = (v18178 * v18127)
  t206 = (v18174 ^ v18185)
  t207 = (v18196 + v18189)
  t208 = (v18208 ^ v18206)
  t209 = (v18210 * v18206)
  t210 = (v18221 >> 0x3c)
  t211 = (v18230 >> 0x20)
  t212 = (v18232 >> (zext<64>(extract<7:0>(v18223)) & 0x3f))
  t213 = (v18239 ^ v18217)
  t214 = (v18246 * v18206)
  t215 = (v18253 ^ v18185)
  t216 = (v18264 ^ v18257)
  t217 = (v18275 ^ v18273)
  t218 = (v18277 * v18273)
  t219 = (v18288 >> 0x3c)
  t220 = (v18297 >> 0x20)
  t221 = (v18299 >> (zext<64>(extract<7:0>(v18290)) & 0x3f))
  t222 = (v18306 ^ v18284)
  t223 = (v18313 * v18273)
  t224 = (v18320 ^ v18185)
  t225 = (v18331 ^ v18324)
  t226 = (v18333 | v18266)
  t227 = concat(0x0, ((v18356 == 1) ? 0x1 : 0x0))
  t228 = (v17837 ^ v18360)
  t229 = (v18362 * v18360)
  t230 = (v18373 >> 0x3c)
  t231 = (v18382 >> 0x20)
  t232 = (v18384 >> (zext<64>(extract<7:0>(v18375)) & 0x3f))
  t233 = (v18391 ^ v18369)
  t234 = (v18398 * v18360)
  t235 = (v18405 ^ v18185)
  t236 = concat(0x0, ((v18431 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v18435)
  t238 = (v18436 * v18198)
  t239 = (v18484 ^ v18482)
  t240 = (v18486 * v18482)
  t241 = (v18497 >> 0x3c)
  t242 = (v18506 >> 0x20)
  t243 = (v18508 >> (zext<64>(extract<7:0>(v18499)) & 0x3f))
  t244 = (v18515 ^ v18493)
  t245 = (v18639 * v18482)
  t246 = (v18652 ^ v18650)
  t247 = (v18654 * v18650)
  t248 = (v18665 >> 0x3c)
  t249 = (v18674 >> 0x20)
  t250 = (v18676 >> (zext<64>(extract<7:0>(v18667)) & 0x3f))
  t251 = (v18683 ^ v18661)
  t252 = (v18690 * v18650)
  t253 = (v18646 ^ v18697)
  t254 = (v18708 ^ v18701)
  t255 = (v18719 ^ v18717)
  t256 = (v18721 * v18717)
  t257 = (v18732 >> 0x3c)
  t258 = (v18741 >> 0x20)
  t259 = (v18743 >> (zext<64>(extract<7:0>(v18734)) & 0x3f))
  t260 = (v18750 ^ v18728)
  t261 = (v18757 * v18717)
  t262 = (v18764 ^ v18697)
  t263 = (v18777 ^ v18775)
  t264 = (v18790 * v18775)
  t265 = (v18801 >> 0x3c)
  t266 = (v18810 >> 0x20)
  t267 = (v18812 >> (zext<64>(extract<7:0>(v18803)) & 0x3f))
  t268 = (v18826 ^ v18768)
  t269 = (v18828 | v18710)
  t270 = (v18819 ^ v18797)
  t271 = (v18842 * v18775)
  t272 = (v18849 ^ v18697)
  t273 = (v18860 ^ v18853)
  t274 = (v18902 - v18443)
  t275 = (v18904 + 0x38a65)
  t276 = (v18862 | v18835)
  t277 = concat(0x0, ((v18929 == 1) ? 0x1 : 0x0))
  t278 = (v18480 ^ v18955)
  t279 = (v18957 * v18955)
  t280 = (v18968 >> 0x3c)
  t281 = (v18977 >> 0x20)
  t282 = (v18979 >> (zext<64>(extract<7:0>(v18970)) & 0x3f))
  t283 = (v18986 ^ v18964)
  t284 = (v18993 * v18955)
  t285 = (v19000 ^ v18697)
  t286 = (v19030 - v19022)
  t287 = (v19040 + v19032)
  t288 = (v19056 ^ v19054)
  t289 = (v19058 * v19054)
  t290 = (v19069 >> 0x3c)
  t291 = (v19078 >> 0x20)
  t292 = (v19080 >> (zext<64>(extract<7:0>(v19071)) & 0x3f))
  t293 = (v19087 ^ v19065)
  t294 = (v19102 * v19054)
  t295 = (v19115 ^ v19113)
  t296 = (v19117 * v19113)
  t297 = (v19128 >> 0x3c)
  t298 = (v19137 >> 0x20)
  t299 = (v19139 >> (zext<64>(extract<7:0>(v19130)) & 0x3f))
  t300 = (v19146 ^ v19124)
  t301 = (v19153 * v19113)
  t302 = (v19160 ^ v19109)
  t303 = (v19171 ^ v19164)
  t304 = (v19182 ^ v19180)
  t305 = (v19184 * v19180)
  t306 = (v19195 >> 0x3c)
  t307 = (v19204 >> 0x20)
  t308 = (v19206 >> (zext<64>(extract<7:0>(v19197)) & 0x3f))
  t309 = (v19213 ^ v19191)
  t310 = (v19220 * v19180)
  t311 = (v19227 ^ v19109)
  t312 = (v19240 ^ v19238)
  t313 = (v19242 * v19238)
  t314 = (v19253 >> 0x3c)
  t315 = (v19262 >> 0x20)
  t316 = (v19264 >> (zext<64>(extract<7:0>(v19255)) & 0x3f))
  t317 = (v19278 ^ v19231)
  t318 = (v19280 | v19173)
  t319 = (v19271 ^ v19249)
  t320 = (v19294 * v19238)
  t321 = (v19301 ^ v19109)
  t322 = (v19312 ^ v19305)
  t323 = (v19358 - v19094)
  t324 = (v19314 | v19287)
  t325 = concat(0x0, ((v19390 == 1) ? 0x1 : 0x0))
  t326 = (v19405 ^ v19403)
  t327 = (v19407 * v19403)
  t328 = (v19418 >> 0x3c)
  t329 = (v19427 >> 0x20)
  t330 = (v19429 >> (zext<64>(extract<7:0>(v19420)) & 0x3f))
  t331 = (v19436 ^ v19414)
  t332 = (v19443 * v19403)
  t333 = (v19450 ^ v19109)
  t334 = (v19472 - v19094)
  t335 = (v19490 + v19482)
  t336 = (v19502 ^ v19500)
  t337 = (v19504 * v19500)
  t338 = (v19515 >> 0x3c)
  t339 = (v19524 >> 0x20)
  t340 = (v19526 >> (zext<64>(extract<7:0>(v19517)) & 0x3f))
  t341 = (v19533 ^ v19511)
  t342 = (v19549 ^ v19547)
  t343 = (v19551 * v19547)
  t344 = (v19562 >> 0x3c)
  t345 = (v19571 >> 0x20)
  t346 = (v19573 >> (zext<64>(extract<7:0>(v19564)) & 0x3f))
  t347 = (v19540 * v19500)
  t348 = (v19580 ^ v19558)
  t349 = (v19591 * v19547)
  t350 = (v19598 ^ v19587)
  t351 = (v19611 ^ v19609)
  t352 = (v19613 * v19609)
  t353 = (v19624 >> 0x3c)
  t354 = (v19633 >> 0x20)
  t355 = (v19635 >> (zext<64>(extract<7:0>(v19626)) & 0x3f))
  t356 = (v19649 ^ v19602)
  t357 = (v19642 ^ v19620)
  t358 = (v19658 * v19609)
  t359 = (v19665 ^ v19587)
  t360 = (v19676 ^ v19669)
  t361 = (v19678 | v19651)
  t362 = (v19694 ^ v19692)
  t363 = (v19696 * v19692)
  t364 = (v19707 >> 0x3c)
  t365 = (v19716 >> 0x20)
  t366 = (v19718 >> (zext<64>(extract<7:0>(v19709)) & 0x3f))
  t367 = (v19725 ^ v19703)
  t368 = (v19732 * v19692)
  t369 = (v19739 ^ v19587)
  t370 = (v19750 ^ v19743)
  t371 = (v19795 - v19787)
  t372 = (v19752 | v19685)
  t373 = concat(0x0, ((v19834 == 1) ? 0x1 : 0x0))
  t374 = (v18574 ^ v19838)
  t375 = (v19840 * v19838)
  t376 = (v19851 >> 0x3c)
  t377 = (v19860 >> 0x20)
  t378 = (v19862 >> (zext<64>(extract<7:0>(v19853)) & 0x3f))
  t379 = (v19869 ^ v19847)
  t380 = (v19883 * v19838)
  t381 = (v19890 ^ v19587)
  t382 = (v19894 - v19094)
  t383 = (v19933 + v19925)
  t384 = (v19787 + v18522)
  t385 = (v19959 + v19951)
  t386 = (v20009 - v20007)
  t387 = (v20021 - v20007)
  t388 = (v20011 + v20031)
  t389 = concat(extract<63:8>(v19973), 0x1)
  t390 = concat(extract<63:8>(v19847), 0x34)
  t391 = concat(extract<63:8>(v19973), 0x35)
  t392 = (v20023 - v20070)
  t393 = (v20074 + v20031)
  t394 = (v20033 - v20070)
  t395 = (v20070 + v20092)
  t396 = (v20108 + v20005)
  t397 = zext<?>(v20210)
  t398 = concat(extract<63:8>(v20211), 0x35)
  t399 = (v20220 - v20019)
  t400 = (v20193 - v20222)
  t401 = (v20339 + v20222)
  t402 = (v20329 + v20281)
  t403 = (v20345 - v20339)
  t404 = (v20783 - v20781)
  t405 = (v20793 + v20781)
  t406 = (v20816 + v19004)
  t407 = (v20840 + v20832)
  t408 = (v20941 + v19973)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<63:56>(v2792)
  t494 = extract<55:48>(v2792)
  t495 = extract<47:40>(v2792)
  t496 = extract<39:32>(v2792)
  t497 = extract<31:24>(v2792)
  t498 = extract<23:16>(v2792)
  t499 = extract<15:8>(v2792)
  t500 = extract<63:56>(v3334)
  t501 = extract<55:48>(v3334)
  t502 = extract<47:40>(v3334)
  t503 = extract<39:32>(v3334)
  t504 = extract<31:24>(v3334)
  t505 = extract<23:16>(v3334)
  t506 = extract<15:8>(v3334)
  t507 = extract<63:56>(v3366)
  t508 = extract<55:48>(v3366)
  t509 = extract<47:40>(v3366)
  t510 = extract<39:32>(v3366)
  t511 = extract<31:24>(v3366)
  t512 = extract<23:16>(v3366)
  t513 = extract<15:8>(v3366)
  t514 = extract<63:56>(v3379)
  t515 = extract<55:48>(v3379)
  t516 = extract<47:40>(v3379)
  t517 = extract<39:32>(v3379)
  t518 = extract<31:24>(v3379)
  t519 = extract<23:16>(v3379)
  t520 = extract<15:8>(v3379)
  t521 = extract<63:56>(v3394)
  t522 = extract<55:48>(v3394)
  t523 = extract<47:40>(v3394)
  t524 = extract<39:32>(v3394)
  t525 = extract<31:24>(v3394)
  t526 = extract<23:16>(v3394)
  t527 = extract<15:8>(v3394)
  t528 = extract<63:56>(v3420)
  t529 = extract<55:48>(v3420)
  t530 = extract<47:40>(v3420)
  t531 = extract<39:32>(v3420)
  t532 = extract<31:24>(v3420)
  t533 = extract<23:16>(v3420)
  t534 = extract<15:8>(v3420)
  t535 = extract<63:56>(v3433)
  t536 = extract<55:48>(v3433)
  t537 = extract<47:40>(v3433)
  t538 = extract<39:32>(v3433)
  t539 = extract<31:24>(v3433)
  t540 = extract<23:16>(v3433)
  t541 = extract<15:8>(v3433)
  t542 = extract<63:56>(v3448)
  t543 = extract<55:48>(v3448)
  t544 = extract<47:40>(v3448)
  t545 = extract<39:32>(v3448)
  t546 = extract<31:24>(v3448)
  t547 = extract<23:16>(v3448)
  t548 = extract<15:8>(v3448)
  t549 = extract<63:56>(v3446)
  t550 = extract<55:48>(v3446)
  t551 = extract<47:40>(v3446)
  t552 = extract<39:32>(v3446)
  t553 = extract<31:24>(v3446)
  t554 = extract<23:16>(v3446)
  t555 = extract<15:8>(v3446)
  t556 = extract<63:56>(v3612)
  t557 = extract<55:48>(v3612)
  t558 = extract<47:40>(v3612)
  t559 = extract<39:32>(v3612)
  t560 = extract<31:24>(v3612)
  t561 = extract<23:16>(v3612)
  t562 = extract<15:8>(v3612)
  t563 = extract<63:56>(v3939)
  t564 = extract<55:48>(v3939)
  t565 = extract<47:40>(v3939)
  t566 = extract<39:32>(v3939)
  t567 = extract<31:24>(v3939)
  t568 = extract<23:16>(v3939)
  t569 = extract<15:8>(v3939)
  t570 = extract<63:56>(v3989)
  t571 = extract<55:48>(v3989)
  t572 = extract<47:40>(v3989)
  t573 = extract<39:32>(v3989)
  t574 = extract<31:24>(v3989)
  t575 = extract<23:16>(v3989)
  t576 = extract<15:8>(v3989)
  t577 = extract<63:56>(v4009)
  t578 = extract<55:48>(v4009)
  t579 = extract<47:40>(v4009)
  t580 = extract<39:32>(v4009)
  t581 = extract<31:24>(v4009)
  t582 = extract<23:16>(v4009)
  t583 = extract<15:8>(v4009)
  t584 = (extract<31:0>(v4009) + zext<?>(v4029))
  t585 = extract<63:56>(v4047)
  t586 = extract<55:48>(v4047)
  t587 = extract<47:40>(v4047)
  t588 = extract<39:32>(v4047)
  t589 = extract<31:24>(v4046)
  t590 = extract<23:16>(v4046)
  t591 = extract<15:8>(v4046)
  t592 = (v4254 - 0xa)
  t593 = (v4046 + zext<?>(v4263))
  t594 = extract<63:56>(v4320)
  t595 = extract<55:48>(v4320)
  t596 = extract<47:40>(v4320)
  t597 = extract<39:32>(v4320)
  t598 = extract<31:24>(v4320)
  t599 = extract<23:16>(v4320)
  t600 = extract<15:8>(v4320)
  t601 = (v5819 - v3989)
  t602 = (v4046 + zext<?>(v5828))
  t603 = extract<63:56>(v5873)
  t604 = extract<55:48>(v5873)
  t605 = extract<47:40>(v5873)
  t606 = extract<39:32>(v5873)
  t607 = extract<31:24>(v5873)
  t608 = extract<23:16>(v5873)
  t609 = extract<15:8>(v5873)
  t610 = extract<63:56>(v5979)
  t611 = extract<55:48>(v5979)
  t612 = extract<47:40>(v5979)
  t613 = extract<39:32>(v5979)
  t614 = extract<31:24>(v5979)
  t615 = extract<23:16>(v5979)
  t616 = extract<15:8>(v5979)
  t617 = (v6053 - 0x10)
  t618 = (v4046 + zext<?>(v6062))
  t619 = (extract<31:0>(v8386) & 0x3e14d80)
  t620 = (v8401 - v8370)
  t621 = (extract<31:0>(v8423) | v8393)
  t622 = (v8370 - v8335)
  t623 = (extract<31:0>(v8379) + zext<?>(v8435))
  t624 = (v8441 - v8425)
  t625 = (v8450 + 0x3f0a6c0)
  t626 = extract<63:56>(v8613)
  t627 = extract<55:48>(v8613)
  t628 = extract<47:40>(v8613)
  t629 = extract<39:32>(v8613)
  t630 = extract<31:24>(v8613)
  t631 = extract<23:16>(v8613)
  t632 = extract<15:8>(v8613)
  t633 = extract<63:56>(v8710)
  t634 = extract<55:48>(v8710)
  t635 = extract<47:40>(v8710)
  t636 = extract<39:32>(v8710)
  t637 = extract<31:24>(v8710)
  t638 = extract<23:16>(v8710)
  t639 = extract<15:8>(v8710)
  t640 = extract<63:56>(v9363)
  t641 = extract<55:48>(v9363)
  t642 = extract<47:40>(v9363)
  t643 = extract<39:32>(v9363)
  t644 = extract<31:24>(v9363)
  t645 = extract<23:16>(v9363)
  t646 = extract<15:8>(v9363)
  t647 = -(v9565)
  t648 = (v9554 - v3939)
  t649 = extract<63:56>(v9641)
  t650 = extract<55:48>(v9641)
  t651 = extract<47:40>(v9641)
  t652 = extract<39:32>(v9641)
  t653 = extract<31:24>(v9641)
  t654 = extract<23:16>(v9641)
  t655 = extract<15:8>(v9641)
  t656 = extract<63:56>(v9654)
  t657 = extract<55:48>(v9654)
  t658 = extract<47:40>(v9654)
  t659 = extract<39:32>(v9654)
  t660 = extract<31:24>(v9654)
  t661 = extract<23:16>(v9654)
  t662 = extract<15:8>(v9654)
  t663 = extract<63:56>(v8946)
  t664 = extract<55:48>(v8946)
  t665 = extract<47:40>(v8946)
  t666 = extract<39:32>(v8946)
  t667 = extract<31:24>(v8946)
  t668 = extract<23:16>(v8946)
  t669 = extract<15:8>(v8946)
  t670 = extract<63:56>(v9715)
  t671 = extract<55:48>(v9715)
  t672 = extract<47:40>(v9715)
  t673 = extract<39:32>(v9715)
  t674 = extract<31:24>(v9715)
  t675 = extract<23:16>(v9715)
  t676 = extract<15:8>(v9715)
  t677 = (extract<31:0>(v4009) + zext<?>(v9618))
  t678 = extract<63:56>(v9535)
  t679 = extract<55:48>(v9535)
  t680 = extract<47:40>(v9535)
  t681 = extract<39:32>(v9535)
  t682 = extract<31:24>(v9535)
  t683 = extract<23:16>(v9535)
  t684 = extract<15:8>(v9535)
  t685 = (v9758 - 0x18)
  t686 = ((v9730 + extract<31:0>(v9614)) + zext<?>(v9767))
  t687 = extract<63:56>(v9816)
  t688 = extract<55:48>(v9816)
  t689 = extract<47:40>(v9816)
  t690 = extract<39:32>(v9816)
  t691 = extract<31:24>(v9816)
  t692 = extract<23:16>(v9816)
  t693 = extract<15:8>(v9816)
  t694 = extract<63:56>(v10054)
  t695 = extract<55:48>(v10054)
  t696 = extract<47:40>(v10054)
  t697 = extract<39:32>(v10054)
  t698 = extract<31:24>(v10054)
  t699 = extract<23:16>(v10054)
  t700 = extract<15:8>(v10054)
  t701 = extract<63:56>(v10101)
  t702 = extract<55:48>(v10101)
  t703 = extract<47:40>(v10101)
  t704 = extract<39:32>(v10101)
  t705 = extract<31:24>(v10101)
  t706 = extract<23:16>(v10101)
  t707 = extract<15:8>(v10101)
  t708 = extract<63:56>(v10174)
  t709 = extract<55:48>(v10174)
  t710 = extract<47:40>(v10174)
  t711 = extract<39:32>(v10174)
  t712 = extract<31:24>(v10174)
  t713 = extract<23:16>(v10174)
  t714 = extract<15:8>(v10174)
  t715 = extract<63:56>(v10422)
  t716 = extract<55:48>(v10422)
  t717 = extract<47:40>(v10422)
  t718 = extract<39:32>(v10422)
  t719 = extract<31:24>(v10422)
  t720 = extract<23:16>(v10422)
  t721 = extract<15:8>(v10422)
  t722 = extract<63:56>(v10654)
  t723 = extract<55:48>(v10654)
  t724 = extract<47:40>(v10654)
  t725 = extract<39:32>(v10654)
  t726 = extract<31:24>(v10654)
  t727 = extract<23:16>(v10654)
  t728 = extract<15:8>(v10654)
  t729 = extract<63:56>(v10667)
  t730 = extract<55:48>(v10667)
  t731 = extract<47:40>(v10667)
  t732 = extract<39:32>(v10667)
  t733 = extract<31:24>(v10667)
  t734 = extract<23:16>(v10667)
  t735 = extract<15:8>(v10667)
  t736 = extract<63:56>(v10682)
  t737 = extract<55:48>(v10682)
  t738 = extract<47:40>(v10682)
  t739 = extract<39:32>(v10682)
  t740 = extract<31:24>(v10682)
  t741 = extract<23:16>(v10682)
  t742 = extract<15:8>(v10682)
  t743 = extract<63:56>(v10695)
  t744 = extract<55:48>(v10695)
  t745 = extract<47:40>(v10695)
  t746 = extract<39:32>(v10695)
  t747 = extract<31:24>(v10695)
  t748 = extract<23:16>(v10695)
  t749 = extract<15:8>(v10695)
  t750 = extract<63:56>(v10747)
  t751 = extract<55:48>(v10747)
  t752 = extract<47:40>(v10747)
  t753 = extract<39:32>(v10747)
  t754 = extract<31:24>(v10747)
  t755 = extract<23:16>(v10747)
  t756 = extract<15:8>(v10747)
  t757 = extract<63:56>(v10760)
  t758 = extract<55:48>(v10760)
  t759 = extract<47:40>(v10760)
  t760 = extract<39:32>(v10760)
  t761 = extract<31:24>(v10760)
  t762 = extract<23:16>(v10760)
  t763 = extract<15:8>(v10760)
  t764 = extract<63:56>(v10773)
  t765 = extract<55:48>(v10773)
  t766 = extract<47:40>(v10773)
  t767 = extract<39:32>(v10773)
  t768 = extract<31:24>(v10773)
  t769 = extract<23:16>(v10773)
  t770 = extract<15:8>(v10773)
  t771 = extract<63:56>(v10786)
  t772 = extract<55:48>(v10786)
  t773 = extract<47:40>(v10786)
  t774 = extract<39:32>(v10786)
  t775 = extract<31:24>(v10786)
  t776 = extract<23:16>(v10786)
  t777 = extract<15:8>(v10786)
  t778 = extract<63:56>(v10799)
  t779 = extract<55:48>(v10799)
  t780 = extract<47:40>(v10799)
  t781 = extract<39:32>(v10799)
  t782 = extract<31:24>(v10799)
  t783 = extract<23:16>(v10799)
  t784 = extract<15:8>(v10799)
  t785 = extract<63:56>(v15290)
  t786 = extract<55:48>(v15290)
  t787 = extract<47:40>(v15290)
  t788 = extract<39:32>(v15290)
  t789 = extract<31:24>(v15290)
  t790 = extract<23:16>(v15290)
  t791 = extract<15:8>(v15290)
  t792 = extract<63:56>(v15587)
  t793 = extract<55:48>(v15587)
  t794 = extract<47:40>(v15587)
  t795 = extract<39:32>(v15587)
  t796 = extract<31:24>(v15587)
  t797 = extract<23:16>(v15587)
  t798 = extract<15:8>(v15587)
  t799 = extract<63:56>(v15622)
  t800 = extract<55:48>(v15622)
  t801 = extract<47:40>(v15622)
  t802 = extract<39:32>(v15622)
  t803 = extract<31:24>(v15622)
  t804 = extract<23:16>(v15622)
  t805 = extract<15:8>(v15622)
  t806 = extract<63:56>(v16003)
  t807 = extract<55:48>(v16003)
  t808 = extract<47:40>(v16003)
  t809 = extract<39:32>(v16003)
  t810 = extract<31:24>(v16003)
  t811 = extract<23:16>(v16003)
  t812 = extract<15:8>(v16003)
  t813 = extract<63:56>(v15428)
  t814 = extract<55:48>(v15428)
  t815 = extract<47:40>(v15428)
  t816 = extract<39:32>(v15428)
  t817 = extract<31:24>(v15428)
  t818 = extract<23:16>(v15428)
  t819 = extract<15:8>(v15428)
  t820 = extract<63:56>(v16038)
  t821 = extract<55:48>(v16038)
  t822 = extract<47:40>(v16038)
  t823 = extract<39:32>(v16038)
  t824 = extract<31:24>(v16038)
  t825 = extract<23:16>(v16038)
  t826 = extract<15:8>(v16038)
  t827 = extract<63:56>(v16051)
  t828 = extract<55:48>(v16051)
  t829 = extract<47:40>(v16051)
  t830 = extract<39:32>(v16051)
  t831 = extract<31:24>(v16051)
  t832 = extract<23:16>(v16051)
  t833 = extract<15:8>(v16051)
  t834 = extract<63:56>(v16275)
  t835 = extract<55:48>(v16275)
  t836 = extract<47:40>(v16275)
  t837 = extract<39:32>(v16275)
  t838 = extract<31:24>(v16275)
  t839 = extract<23:16>(v16275)
  t840 = extract<15:8>(v16275)
  t841 = extract<63:56>(v16310)
  t842 = extract<55:48>(v16310)
  t843 = extract<47:40>(v16310)
  t844 = extract<39:32>(v16310)
  t845 = extract<31:24>(v16310)
  t846 = extract<23:16>(v16310)
  t847 = extract<15:8>(v16310)
  t848 = extract<63:56>(v16345)
  t849 = extract<55:48>(v16345)
  t850 = extract<47:40>(v16345)
  t851 = extract<39:32>(v16345)
  t852 = extract<31:24>(v16345)
  t853 = extract<23:16>(v16345)
  t854 = extract<15:8>(v16345)
  t855 = extract<63:56>(v16380)
  t856 = extract<55:48>(v16380)
  t857 = extract<47:40>(v16380)
  t858 = extract<39:32>(v16380)
  t859 = extract<31:24>(v16380)
  t860 = extract<23:16>(v16380)
  t861 = extract<15:8>(v16380)
  t862 = extract<63:56>(v16494)
  t863 = extract<55:48>(v16494)
  t864 = extract<47:40>(v16494)
  t865 = extract<39:32>(v16494)
  t866 = extract<31:24>(v16494)
  t867 = extract<23:16>(v16494)
  t868 = extract<15:8>(v16494)
  t869 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v16503, v16504, v16505, v16506, v16507, v16508, v16509, v16510)
  t870 = concat(v16389, v16390, v16391, v16392, v16393, v16394, v16395, v16396, v16354, v16355, v16356, v16357, v16358, v16359, v16360, v16361)
  t871 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v16319, v16320, v16321, v16322, v16323, v16324, v16325, v16326)
  t872 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v9740, v9741, v9742, v9743, v9744, v9745, v9746, v9747)
  t873 = concat(v16284, v16285, v16286, v16287, v16288, v16289, v16290, v16291, v16249, v16250, v16251, v16252, v16253, v16254, v16255, v16256)
  t874 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t875 = concat(v16054, v16055, v16056, v16057, v16058, v16059, v16060, v16061, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t876 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v16041, v16042, v16043, v16044, v16045, v16046, v16047, v16048)
  t877 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v16017, v16018, v16019, v16020, v16021, v16022, v16023, v16024)
  t878 = concat(v16006, v16007, v16008, v16009, v16010, v16011, v16012, v16013, v15993, v15994, v15995, v15996, v15997, v15998, v15999, v16000)
  t879 = extract<63:56>(v16885)
  t880 = extract<55:48>(v16885)
  t881 = extract<47:40>(v16885)
  t882 = extract<39:32>(v16885)
  t883 = extract<31:24>(v16885)
  t884 = extract<23:16>(v16885)
  t885 = extract<15:8>(v16885)
  t886 = (v18409 - v18416)
  t887 = (extract<31:0>(v18433) & extract<31:0>(v18358))
  t888 = extract<63:56>(v18535)
  t889 = extract<55:48>(v18535)
  t890 = extract<47:40>(v18535)
  t891 = extract<39:32>(v18535)
  t892 = extract<31:24>(v18535)
  t893 = extract<23:16>(v18535)
  t894 = extract<15:8>(v18535)
  t895 = extract<63:56>(v18548)
  t896 = extract<55:48>(v18548)
  t897 = extract<47:40>(v18548)
  t898 = extract<39:32>(v18548)
  t899 = extract<31:24>(v18548)
  t900 = extract<23:16>(v18548)
  t901 = extract<15:8>(v18548)
  t902 = extract<63:56>(v18576)
  t903 = extract<55:48>(v18576)
  t904 = extract<47:40>(v18576)
  t905 = extract<39:32>(v18576)
  t906 = extract<31:24>(v18576)
  t907 = extract<23:16>(v18576)
  t908 = extract<15:8>(v18576)
  t909 = extract<63:56>(v18589)
  t910 = extract<55:48>(v18589)
  t911 = extract<47:40>(v18589)
  t912 = extract<39:32>(v18589)
  t913 = extract<31:24>(v18589)
  t914 = extract<23:16>(v18589)
  t915 = extract<15:8>(v18589)
  t916 = extract<63:56>(v18602)
  t917 = extract<55:48>(v18602)
  t918 = extract<47:40>(v18602)
  t919 = extract<39:32>(v18602)
  t920 = extract<31:24>(v18602)
  t921 = extract<23:16>(v18602)
  t922 = extract<15:8>(v18602)
  t923 = extract<63:56>(v18480)
  t924 = extract<55:48>(v18480)
  t925 = extract<47:40>(v18480)
  t926 = extract<39:32>(v18480)
  t927 = extract<31:24>(v18480)
  t928 = extract<23:16>(v18480)
  t929 = extract<15:8>(v18480)
  t930 = extract<63:56>(v19004)
  t931 = extract<55:48>(v19004)
  t932 = extract<47:40>(v19004)
  t933 = extract<39:32>(v19004)
  t934 = extract<31:24>(v19004)
  t935 = extract<23:16>(v19004)
  t936 = extract<15:8>(v19004)
  t937 = extract<63:56>(v19454)
  t938 = extract<55:48>(v19454)
  t939 = extract<47:40>(v19454)
  t940 = extract<39:32>(v19454)
  t941 = extract<31:24>(v19454)
  t942 = extract<23:16>(v19454)
  t943 = extract<15:8>(v19454)
  t944 = extract<63:56>(v19973)
  t945 = extract<55:48>(v19973)
  t946 = extract<47:40>(v19973)
  t947 = extract<39:32>(v19973)
  t948 = extract<31:24>(v19973)
  t949 = extract<23:16>(v19973)
  t950 = extract<15:8>(v19973)
  t951 = extract<63:56>(v19981)
  t952 = extract<55:48>(v19981)
  t953 = extract<47:40>(v19981)
  t954 = extract<39:32>(v19981)
  t955 = extract<31:24>(v19981)
  t956 = extract<23:16>(v19981)
  t957 = extract<15:8>(v19981)
  t958 = extract<63:56>(v20150)
  t959 = extract<55:48>(v20150)
  t960 = extract<47:40>(v20150)
  t961 = extract<39:32>(v20150)
  t962 = extract<31:24>(v20150)
  t963 = extract<23:16>(v20150)
  t964 = extract<15:8>(v20150)
  t965 = extract<31:0>(v20043)
  t966 = extract<63:56>(v20397)
  t967 = extract<55:48>(v20397)
  t968 = extract<47:40>(v20397)
  t969 = extract<39:32>(v20397)
  t970 = extract<31:24>(v20397)
  t971 = extract<23:16>(v20397)
  t972 = extract<15:8>(v20397)
  t973 = extract<63:56>(v20797)
  t974 = extract<55:48>(v20797)
  t975 = extract<47:40>(v20797)
  t976 = extract<39:32>(v20797)
  t977 = extract<31:24>(v20797)
  t978 = extract<23:16>(v20797)
  t979 = extract<15:8>(v20797)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400be303: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14107e65b: mov rbp, rsp
    rbp = v2770;

    // 0x14107e665: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14107e66a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14107e679: sub rax, r9
    rax = t1;

    // 0x14107e686: mov rdi, rcx
    rdi = v2794;

    // 0x14107e689: mov r10, rcx
    r10 = v2794;

    // 0x14107e68c: xor rdi, rsi
    rdi = v2806;

    // 0x14107e693: mov rcx, rdi
    rcx = v2819;

    // 0x14107e69a: mov rdx, rdi
    rdx = v2819;

    // 0x14107e6b1: mov r8, r10
    r8 = v2810;

    // 0x14107e6b4: xor r8, rdi
    r8 = v2855;

    // 0x14107e6bb: mov rcx, r8
    rcx = v2866;

    // 0x14107e6c2: mov r11, r8
    r11 = v2866;

    // 0x14107e6fa: mov rdi, r10
    rdi = v2810;

    // 0x14107e704: xor rdi, rdx
    rdi = v2946;

    // 0x14107e70b: mov rcx, rdi
    rcx = v2968;

    // 0x14107e712: mov r8, rdi
    r8 = v2968;

    // 0x14107e745: or rcx, rsi
    rcx = v2926;

    // 0x14107e755: mov rdi, r10
    rdi = v2810;

    // 0x14107e758: xor rdi, rsi
    rdi = v3071;

    // 0x14107e75f: mov rcx, rdi
    rcx = v3082;

    // 0x14107e766: mov r8, rdi
    r8 = v3082;

    // 0x14107e789: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14107e7a6: imul rax, rbx
    rax = v2798;

    // 0x14107e7d4: mov rcx, rdx
    rcx = v3218;

    // 0x14107e7e2: sub rdx, r9
    rdx = t2;

    // 0x14107e7e5: sub rdx, rax
    rdx = t3;

    // 0x14107e7e8: lea rsi, [rax + r9]
    rsi = t4;

    // 0x14107e7f0: mov r13, rcx
    r13 = v3220;

    // 0x14107e804: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14107e82e: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14107e836: add rax, rcx
    rax = t5;

    // 0x14107e840: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14107e84b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14107e857: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14107e868: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14107e877: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14107e886: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14107e895: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14107e8a4: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14107e8ac: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14107e8bf: mov r8, rax
    r8 = v3461;

    // 0x14107e8e7: or r8, rdi
    r8 = v3487;

    // 0x14107e924: mov r15, rdx
    r15 = v3581;

    // 0x14107e942: sub rdi, r9
    rdi = t6;

    // 0x14107e956: add rdi, rsi
    rdi = t7;

    // 0x14107e959: imul rdi, rbx
    rdi = v3641;

    // 0x14107e964: sub rsi, r9
    rsi = t8;

    // 0x14107e967: sub rsi, rdi
    rsi = t9;

    // 0x14107e96e: add rdx, r9
    rdx = t10;

    // 0x14107e971: mov r8, r10
    r8 = v3392;

    // 0x14107e974: mov r13, r10
    r13 = v3392;

    // 0x14107e97e: sub r8, rdx
    r8 = t11;

    // 0x14107e981: add r8, r15
    r8 = t12;

    // 0x14107e984: mov r14, r15
    r14 = v3588;

    // 0x14107e98e: sub r8, rdi
    r8 = t13;

    // 0x14107e991: sub r8, rsi
    r8 = v3735;

    // 0x14107e99e: add r9, r8
    r9 = t14;

    // 0x14107e9a1: add rdx, rdi
    rdx = t15;

    // 0x14107e9a4: add rdx, rsi
    rdx = v3761;

    // 0x14107e9ab: add rdx, r9
    rdx = v3769;

    // 0x14107e9b3: mov rsi, rax
    rsi = v3461;

    // 0x14107e9cc: mov rsi, r9
    rsi = v3827;

    // 0x14107e9d3: add rsi, rcx
    rsi = v3800;

    // 0x14107e9d6: mov rcx, rsi
    rcx = v3838;

    // 0x14107e9ed: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3433;

    // 0x14107e9f8: sub rsi, r8
    rsi = t16;

    // 0x14107e9fb: mov rax, r11
    rax = v3555;

    // 0x14107ea02: mov rdi, r11
    rdi = v3555;

    // 0x14107ea09: mov r11, r13
    r11 = v3693;

    // 0x14107ea13: add rsi, r14
    rsi = t17;

    // 0x14107ea20: add rsi, r14
    rsi = t18;

    // 0x14107ea27: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x14107ea2e: mov r13, r8
    r13 = v3933;

    // 0x14107ea3b: and r13, r14
    r13 = t19;

    // 0x14107ea55: or r15, r10
    r15 = v3973;

    // 0x14107ea58: lea rax, [r15 + r8]
    rax = v3933;

    // 0x14107ea5c: and rax, r14
    rax = t20;

    // 0x14107ea66: mov r14, r8
    r14 = v3933;

    // 0x14107ea69: shr r14, 0x26
    r14 = t21;

    // 0x14107ea7e: adc r14d, 0
    r14 = t22;

    // 0x14107ea8d: mov rax, qword ptr [rbp - 0x48]
    rax = v3465;

    // 0x14107ea9c: mov r9, rcx
    r9 = v3957;

    // 0x14107eac4: mov rsi, rax
    rsi = v4128;

    // 0x14107eafa: mov rdx, rcx
    rdx = v4221;

    // 0x14107eb01: lea rax, [r8 + r15]
    rax = v3933;

    // 0x14107eb05: add rax, 0xa
    rax = t23;

    // 0x14107eb13: and rax, rcx
    rax = t24;

    // 0x14107eb1c: adc ecx, r14d
    rcx = t25;

    // 0x14107eb1f: shl rcx, 0x26
    rcx = t26;

    // 0x14107eb23: or rcx, rax
    rcx = t27;

    // 0x14107eb2d: mov rax, rdx
    rax = v4294;

    // 0x14107eb30: sub rax, rcx
    rax = t28;

    // 0x14107eb33: imul rax, qword ptr [rbp - 0x28]
    rax = v4298;

    // 0x14107eb38: mov r9, rsi
    r9 = v4147;

    // 0x14107eb3b: sub r9, rcx
    r9 = t29;

    // 0x14107eb3e: add rcx, rax
    rcx = t30;

    // 0x14107eb45: sub r9, rax
    r9 = t31;

    // 0x14107eb5a: mov rax, rdx
    rax = v4294;

    // 0x14107eb7f: mov r13, rdi
    r13 = v4130;

    // 0x14107ebfa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4151;

    // 0x14107ebfe: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4320;

    // 0x14107ec83: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4151;

    // 0x14107ec89: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4134;

    // 0x14107ec92: mov rsi, rdx
    rsi = v4849;

    // 0x14107ec9e: mov r11, rdi
    r11 = v4845;

    // 0x14107ecae: or rbx, rax
    rbx = v4905;

    // 0x14107eceb: mov r9, r8
    r9 = v5013;

    // 0x14107ecf2: or r10, r9
    r10 = v4996;

    // 0x14107ed2c: mov rsi, r10
    rsi = v5030;

    // 0x14107ed32: or rsi, rax
    rsi = v5124;

    // 0x14107ed3f: mov rdx, rsi
    rdx = v5131;

    // 0x14107ed42: mov r8, rsi
    r8 = v5131;

    // 0x14107ed4c: mov rcx, rdx
    rcx = v5151;

    // 0x14107ed53: mov rsi, rdx
    rsi = v5151;

    // 0x14107ed64: mov rdi, rsi
    rdi = v5187;

    // 0x14107ed71: mov rdx, r8
    rdx = v5142;

    // 0x14107ed74: mov r9, r8
    r9 = v5142;

    // 0x14107ed7e: mov rcx, rdx
    rcx = v5206;

    // 0x14107ed85: mov rsi, rdx
    rsi = v5206;

    // 0x14107ed8c: shr rsi, cl
    rsi = v5221;

    // 0x14107ed99: mov r8, rdi
    r8 = v5191;

    // 0x14107edb3: mov rsi, r9
    rsi = v5197;

    // 0x14107edc4: mov rcx, rsi
    rcx = v5286;

    // 0x14107edcb: mov rdi, rsi
    rdi = v5286;

    // 0x14107ee02: mov rsi, r9
    rsi = v5197;

    // 0x14107ee0c: mov rcx, rsi
    rcx = v5380;

    // 0x14107ee13: mov rdi, rsi
    rdi = v5380;

    // 0x14107ee3e: mov rdx, rcx
    rdx = v5441;

    // 0x14107ee41: mov r9, qword ptr [rbp - 0x40]
    r9 = v3279;

    // 0x14107ee45: mov rax, r9
    rax = v5450;

    // 0x14107ee56: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4349;

    // 0x14107ee6a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4398;

    // 0x14107ee75: mov r11, rdx
    r11 = v5448;

    // 0x14107ee7c: add rax, rcx
    rax = v5487;

    // 0x14107ee89: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3146;

    // 0x14107eea4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3555;

    // 0x14107eebd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3612;

    // 0x14107eec1: sub rcx, rax
    rcx = t32;

    // 0x14107eece: add rdx, rcx
    rdx = t33;

    // 0x14107eede: mov rcx, rdi
    rcx = v5524;

    // 0x14107eee1: mov r8, r9
    r8 = v5450;

    // 0x14107eee4: mov r10, r9
    r10 = v5450;

    // 0x14107eee7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3446;

    // 0x14107eeee: sub r8, r14
    r8 = t34;

    // 0x14107eef1: add r8, rsi
    r8 = t35;

    // 0x14107eef4: mov r13, qword ptr [rbp - 0x28]
    r13 = v3165;

    // 0x14107eef8: mov rsi, r13
    rsi = v5630;

    // 0x14107eefb: imul rsi, rdx
    rsi = v5589;

    // 0x14107eeff: sub r8, rax
    r8 = t36;

    // 0x14107ef02: sub r8, rsi
    r8 = t37;

    // 0x14107ef0f: add rdi, r8
    rdi = t38;

    // 0x14107ef1f: mov rcx, r10
    rcx = v5610;

    // 0x14107ef40: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3220;

    // 0x14107ef4c: sub rdx, rsi
    rdx = t39;

    // 0x14107ef4f: sub rdx, rdi
    rdx = v5724;

    // 0x14107ef52: add rdx, r10
    rdx = v5732;

    // 0x14107ef55: mov r9, r14
    r9 = v5612;

    // 0x14107ef58: add rax, r14
    rax = t40;

    // 0x14107ef5b: add rax, rsi
    rax = t41;

    // 0x14107ef5e: add rax, rdi
    rax = v5758;

    // 0x14107ef65: mov r11, rbx
    r11 = v5551;

    // 0x14107ef68: add rax, rdx
    rax = v5766;

    // 0x14107ef7e: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x14107ef85: mov r14, qword ptr [rbp - 0x118]
    r14 = v3980;

    // 0x14107ef8c: lea rax, [r10 + r14]
    rax = v5803;

    // 0x14107ef90: add rax, 8
    rax = t42;

    // 0x14107ef9e: and rax, rdx
    rax = t43;

    // 0x14107efa8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4221;

    // 0x14107efae: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4047;

    // 0x14107efb5: adc edx, r8d
    rdx = t44;

    // 0x14107efb8: shl rdx, 0x26
    rdx = t45;

    // 0x14107efbc: or rdx, rax
    rdx = t46;

    // 0x14107efbf: mov rax, r12
    rax = v5675;

    // 0x14107efc2: sub rax, rdx
    rax = t47;

    // 0x14107efc5: mov rdi, rdx
    rdi = v5856;

    // 0x14107efc8: mov rdx, rax
    rdx = v5865;

    // 0x14107efcb: imul rdx, r13
    rdx = v5875;

    // 0x14107efd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3146;

    // 0x14107efe0: add rsi, r9
    rsi = t48;

    // 0x14107efe3: mov r13, r9
    r13 = v5748;

    // 0x14107efe6: sub rsi, rdi
    rsi = t49;

    // 0x14107efe9: mov r9, rdi
    r9 = v5873;

    // 0x14107eff3: sub rsi, rdx
    rsi = t50;

    // 0x14107f000: add rdi, rsi
    rdi = t51;

    // 0x14107f003: sub rax, rdx
    rax = t52;

    // 0x14107f006: add rdx, r9
    rdx = t53;

    // 0x14107f00d: add rdx, rdi
    rdx = v5949;

    // 0x14107f010: sub rax, rdi
    rax = v5941;

    // 0x14107f01a: sub r13, r9
    r13 = t54;

    // 0x14107f024: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3588;

    // 0x14107f02b: add rsi, r13
    rsi = t55;

    // 0x14107f038: add rsi, rdi
    rsi = t56;

    // 0x14107f03b: mov r13, qword ptr [rbp - 0x10]
    r13 = v5448;

    // 0x14107f043: add rsi, rax
    rsi = v5969;

    // 0x14107f04f: lea rax, [r10 + r14]
    rax = v5803;

    // 0x14107f053: add rax, 0x10
    rax = t57;

    // 0x14107f061: and rax, rdi
    rax = t58;

    // 0x14107f068: mov rsi, r8
    rsi = v5838;

    // 0x14107f06b: adc esi, ebx
    rsi = t59;

    // 0x14107f06d: shl rsi, 0x26
    rsi = t60;

    // 0x14107f071: or rsi, rax
    rsi = t61;

    // 0x14107f074: mov rax, r9
    rax = v5977;

    // 0x14107f077: sub rax, rsi
    rax = t62;

    // 0x14107f07a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3165;

    // 0x14107f07e: imul rax, r8
    rax = v6095;

    // 0x14107f086: mov rdx, r14
    rdx = v6109;

    // 0x14107f089: sub rdx, rsi
    rdx = t63;

    // 0x14107f08c: add rsi, rax
    rsi = t64;

    // 0x14107f08f: sub rdx, rax
    rdx = t65;

    // 0x14107f092: mov rbx, rcx
    rbx = v5714;

    // 0x14107f0a4: mov r10, rax
    r10 = v6143;

    // 0x14107f0c6: or rdi, rax
    rdi = v6183;

    // 0x14107f0e7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4369;

    // 0x14107f0ee: imul rcx, r8
    rcx = v6254;

    // 0x14107f0f5: mov r10, r14
    r10 = v6109;

    // 0x14107f0f8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3279;

    // 0x14107f108: mov rdi, rbx
    rdi = v6137;

    // 0x14107f10f: add rax, rdx
    rax = v6302;

    // 0x14107f14e: mov r11, r12
    r11 = v5883;

    // 0x14107f151: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5456;

    // 0x14107f175: mov r8, qword ptr [rbp - 0x60]
    r8 = v5677;

    // 0x14107f18d: mov rbx, r9
    rbx = v5977;

    // 0x14107f190: mov rcx, r10
    rcx = v6274;

    // 0x14107f196: mov rdx, rbx
    rdx = v6432;

    // 0x14107f199: sub rdx, rax
    rdx = v6440;

    // 0x14107f19c: mov r12, r13
    r12 = v6018;

    // 0x14107f1a3: add rsi, rdx
    rsi = v6442;

    // 0x14107f1a6: add rax, r10
    rax = v6274;

    // 0x14107f1a9: mov r10, qword ptr [rbp - 0x18]
    r10 = v3555;

    // 0x14107f1b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3446;

    // 0x14107f1bb: sub rdx, rcx
    rdx = t66;

    // 0x14107f1be: mov rsi, rdi
    rsi = v6310;

    // 0x14107f1c1: mov r13, rdi
    r13 = v6310;

    // 0x14107f1c8: mov rdi, rbx
    rdi = v6432;

    // 0x14107f1cb: sub rdi, rsi
    rdi = v6498;

    // 0x14107f1ce: mov r9, r12
    r9 = v6450;

    // 0x14107f1d1: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5979;

    // 0x14107f1dc: add r9, rdi
    r9 = v6500;

    // 0x14107f1df: add rsi, rcx
    rsi = v6430;

    // 0x14107f228: mov rcx, rbx
    rcx = v6432;

    // 0x14107f22b: sub rcx, rax
    rcx = v6601;

    // 0x14107f22e: mov r8, r12
    r8 = v6450;

    // 0x14107f235: add rsi, rcx
    rsi = v6603;

    // 0x14107f245: add rcx, rdx
    rcx = t67;

    // 0x14107f252: add rdx, rcx
    rdx = t68;

    // 0x14107f259: add rax, rcx
    rax = v6652;

    // 0x14107f260: mov r12, r13
    r12 = v6492;

    // 0x14107f263: add rcx, rdx
    rcx = v6652;

    // 0x14107f266: mov r14, rcx
    r14 = v6668;

    // 0x14107f269: sub rbx, rdx
    rbx = v6432;

    // 0x14107f279: add rcx, r15
    rcx = t69;

    // 0x14107f286: add r10, rcx
    r10 = t70;

    // 0x14107f28d: add r10, rbx
    r10 = v6678;

    // 0x14107f29a: mov r15, qword ptr [rbp - 0x30]
    r15 = v5790;

    // 0x14107f29e: mov r8, r15
    r8 = v6727;

    // 0x14107f2a8: mov rcx, r8
    rcx = v6738;

    // 0x14107f2af: mov rdx, r8
    rdx = v6738;

    // 0x14107f2c6: mov r9, r15
    r9 = v6727;

    // 0x14107f2d0: mov rcx, r9
    rcx = v6785;

    // 0x14107f2d7: mov r11, r9
    r11 = v6785;

    // 0x14107f2f6: mov r8, r15
    r8 = v6727;

    // 0x14107f300: mov rcx, r8
    rcx = v6840;

    // 0x14107f307: mov rbx, r8
    rbx = v6840;

    // 0x14107f332: mov r8, r15
    r8 = v6727;

    // 0x14107f33c: mov rcx, r8
    rcx = v6907;

    // 0x14107f343: mov rbx, r8
    rbx = v6907;

    // 0x14107f34a: shr rbx, cl
    rbx = v6922;

    // 0x14107f364: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3555;

    // 0x14107f39a: mov r11, r15
    r11 = v6727;

    // 0x14107f3a4: mov rcx, r11
    rcx = v7028;

    // 0x14107f3ab: mov rbx, r11
    rbx = v7028;

    // 0x14107f3e1: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2810;

    // 0x14107f3e8: xor rsi, rdx
    rsi = v7096;

    // 0x14107f3ef: mov rcx, rsi
    rcx = v7107;

    // 0x14107f3f6: mov r11, rsi
    r11 = v7107;

    // 0x14107f41e: mov rcx, r11
    rcx = v7169;

    // 0x14107f421: sub rcx, r8
    rcx = v7191;

    // 0x14107f431: imul r11, qword ptr [rbp - 0x28]
    r11 = v7203;

    // 0x14107f436: add r11, r8
    r11 = v7211;

    // 0x14107f443: mov rdi, rax
    rdi = v7092;

    // 0x14107f44d: mov rcx, rdi
    rcx = v7234;

    // 0x14107f454: mov rdx, rdi
    rdx = v7234;

    // 0x14107f468: mov r10, rax
    r10 = v7092;

    // 0x14107f472: mov rcx, r10
    rcx = v7274;

    // 0x14107f479: mov rbx, r10
    rbx = v7274;

    // 0x14107f4a1: mov r9, rcx
    r9 = v7334;

    // 0x14107f4b5: mov rdi, rax
    rdi = v7092;

    // 0x14107f4bf: mov rcx, rdi
    rcx = v7365;

    // 0x14107f4c6: mov r8, rdi
    r8 = v7365;

    // 0x14107f4ee: mov r13, qword ptr [rbp - 0x20]
    r13 = v3146;

    // 0x14107f4f5: mov r10, r12
    r10 = v6666;

    // 0x14107f510: mov rcx, r9
    rcx = v7341;

    // 0x14107f523: mov rdi, rax
    rdi = v7092;

    // 0x14107f52d: mov rcx, rdi
    rcx = v7492;

    // 0x14107f534: mov r8, rdi
    r8 = v7492;

    // 0x14107f545: mov rcx, r12
    rcx = v6666;

    // 0x14107f57c: mov rcx, rax
    rcx = v7588;

    // 0x14107f583: mov r8, rax
    r8 = v7588;

    // 0x14107f5a1: sub r8, r15
    r8 = v7653;

    // 0x14107f5bb: mov r10, qword ptr [rbp - 0x68]
    r10 = v4134;

    // 0x14107f5bf: mov rsi, r10
    rsi = v7681;

    // 0x14107f5c2: xor rsi, rax
    rsi = v7679;

    // 0x14107f5c9: mov rcx, rsi
    rcx = v7692;

    // 0x14107f5d0: mov rdx, rsi
    rdx = v7692;

    // 0x14107f5e4: mov rbx, r10
    rbx = v7681;

    // 0x14107f5e7: xor rbx, r8
    rbx = v7721;

    // 0x14107f5ee: mov rcx, rbx
    rcx = v7732;

    // 0x14107f5f5: mov r14, rbx
    r14 = v7732;

    // 0x14107f61d: mov rbx, rax
    rbx = v7792;

    // 0x14107f631: mov rsi, r10
    rsi = v7681;

    // 0x14107f634: xor rsi, rax
    rsi = v7812;

    // 0x14107f63b: mov rcx, rsi
    rcx = v7823;

    // 0x14107f642: mov r8, rsi
    r8 = v7823;

    // 0x14107f663: mov r8, rax
    r8 = v7872;

    // 0x14107f674: mov r13, qword ptr [rbp - 0x18]
    r13 = v3555;

    // 0x14107f67b: lea rsi, [r11 + r15]
    rsi = v7215;

    // 0x14107f67f: add rsi, r9
    rsi = v7907;

    // 0x14107f69a: mov rcx, rbx
    rcx = v7799;

    // 0x14107f6ad: mov rax, r10
    rax = v7681;

    // 0x14107f6b0: xor rax, r8
    rax = v7955;

    // 0x14107f6b7: mov rcx, rax
    rcx = v7966;

    // 0x14107f6be: mov r14, rax
    r14 = v7966;

    // 0x14107f6f1: xor r10, r8
    r10 = v8038;

    // 0x14107f6f8: mov rcx, r10
    rcx = v8047;

    // 0x14107f6ff: mov r14, r10
    r14 = v8047;

    // 0x14107f70e: mov rbx, rax
    rbx = v8078;

    // 0x14107f71e: sub r14, r15
    r14 = v8105;

    // 0x14107f721: sub r14, r9
    r14 = v8113;

    // 0x14107f724: sub r14, rdi
    r14 = v8121;

    // 0x14107f731: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5197;

    // 0x14107f73f: mov rcx, rdx
    rcx = v8148;

    // 0x14107f746: mov r8, rdx
    r8 = v8148;

    // 0x14107f75d: mov r9, qword ptr [rbp - 0x10]
    r9 = v5448;

    // 0x14107f77e: mov rax, r8
    rax = v8207;

    // 0x14107f784: sub rax, rdi
    rax = v8242;

    // 0x14107f787: sub rax, rcx
    rax = v8250;

    // 0x14107f79e: add rsi, rdi
    rsi = v8276;

    // 0x14107f7a1: add rsi, rcx
    rsi = v8284;

    // 0x14107f7b5: mov r11, r9
    r11 = v8189;

    // 0x14107f7b8: add rax, rdx
    rax = v8302;

    // 0x14107f7c9: mov r9, qword ptr [rbp - 0x88]
    r9 = v3394;

    // 0x14107f7d0: mov rdx, r9
    rdx = v8337;

    // 0x14107f7d3: and rdx, rcx
    rdx = t71;

    // 0x14107f7d6: add rdx, rdx
    rdx = t72;

    // 0x14107f7d9: lea rax, [r9 + rcx]
    rax = t73;

    // 0x14107f7dd: mov rsi, rax
    rsi = v8356;

    // 0x14107f7e0: sub rax, rdx
    rax = t74;

    // 0x14107f7ed: and rsi, rdi
    rsi = t75;

    // 0x14107f7f0: mov rdx, r9
    rdx = v8337;

    // 0x14107f7f3: shr rdx, 0x26
    rdx = t76;

    // 0x14107f7f7: shr r9, 0x25
    r9 = t77;

    // 0x14107f7fb: and r9d, 0x3e14d80
    r9 = t78;

    // 0x14107f802: and rax, rdi
    rax = t79;

    // 0x14107f80a: seta dil
    rdi = t80;

    // 0x14107f80e: or edi, r9d
    rdi = t81;

    // 0x14107f814: adc edx, 0
    rdx = t82;

    // 0x14107f817: sub edx, edi
    rdx = t83;

    // 0x14107f819: add edx, 0x3f0a6c0
    rdx = t84;

    // 0x14107f81f: shl rdx, 0x26
    rdx = t85;

    // 0x14107f823: or rdx, rax
    rdx = t86;

    // 0x14107f826: mov r13, qword ptr [rbp - 0x70]
    r13 = v7617;

    // 0x14107f82a: mov r8, qword ptr [rbp - 0x80]
    r8 = v7438;

    // 0x14107f82e: or r13, r8
    r13 = v8484;

    // 0x14107f838: mov r9, qword ptr [rbp - 0x28]
    r9 = v3165;

    // 0x14107f83c: or r13, r9
    r13 = v8504;

    // 0x14107f83f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3366;

    // 0x14107f846: sub rcx, rdx
    rcx = t87;

    // 0x14107f849: mov rax, r13
    rax = v8506;

    // 0x14107f84c: imul rax, rcx
    rax = v8515;

    // 0x14107f850: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3446;

    // 0x14107f857: sub rsi, rdx
    rsi = t88;

    // 0x14107f85a: sub rsi, rax
    rsi = t89;

    // 0x14107f85d: sub rcx, rax
    rcx = t90;

    // 0x14107f860: add rax, rdx
    rax = t91;

    // 0x14107f863: mov r10, qword ptr [rbp - 0x38]
    r10 = v7927;

    // 0x14107f86b: add rax, rsi
    rax = v8555;

    // 0x14107f86e: sub rcx, rsi
    rcx = v8547;

    // 0x14107f871: mov rsi, r11
    rsi = v8314;

    // 0x14107f874: mov r14, r11
    r14 = v8314;

    // 0x14107f87b: or rsi, rbx
    rsi = v8085;

    // 0x14107f882: mov r11, rsi
    r11 = v8600;

    // 0x14107f885: add rcx, rax
    rcx = v8569;

    // 0x14107f88f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3379;

    // 0x14107f896: mov r15, qword ptr [rbp - 0x100]
    r15 = v2810;

    // 0x14107f89d: sub rcx, r15
    rcx = v8632;

    // 0x14107f8a0: mov rax, r13
    rax = v8506;

    // 0x14107f8a3: imul rax, rcx
    rax = v8636;

    // 0x14107f8a7: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2792;

    // 0x14107f8ae: mov rsi, rbx
    rsi = v8650;

    // 0x14107f8b1: sub rsi, r15
    rsi = v8652;

    // 0x14107f8b4: sub rsi, rax
    rsi = t92;

    // 0x14107f8b7: sub rcx, rax
    rcx = t93;

    // 0x14107f8ba: add rax, r15
    rax = v8646;

    // 0x14107f8c1: add rax, rsi
    rax = v8678;

    // 0x14107f8c4: sub rcx, rsi
    rcx = v8670;

    // 0x14107f8cb: add rcx, rax
    rcx = v8690;

    // 0x14107f8dc: mov rax, qword ptr [rbp - 0x20]
    rax = v3146;

    // 0x14107f8e2: mov cl, byte ptr [rbp - 1]
    rcx = t94;

    // 0x14107f901: mov rax, qword ptr [rbp - 0x150]
    rax = v7557;

    // 0x14107f931: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3392;

    // 0x14107f940: add rsi, rcx
    rsi = v8826;

    // 0x14107f94a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3148;

    // 0x14107f951: or rcx, qword ptr [rbp - 0x78]
    rcx = v2933;

    // 0x14107f955: mov rax, qword ptr [rbp - 0xe0]
    rax = v3042;

    // 0x14107f95c: or rax, rcx
    rax = v8857;

    // 0x14107f95f: sub rbx, rdx
    rbx = t95;

    // 0x14107f962: mov rdi, r8
    rdi = v8484;

    // 0x14107f965: or rdi, r10
    rdi = v8563;

    // 0x14107f968: or rax, rdi
    rax = v8883;

    // 0x14107f96b: or rdi, r9
    rdi = v8504;

    // 0x14107f972: or rdi, r11
    rdi = v8897;

    // 0x14107f975: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7617;

    // 0x14107f979: or rdi, rsi
    rdi = v8915;

    // 0x14107f980: imul rbx, rdi
    rbx = v8873;

    // 0x14107f984: add rbx, rdx
    rbx = t96;

    // 0x14107f987: or rax, r11
    rax = v8611;

    // 0x14107f98a: or rax, rsi
    rax = v8922;

    // 0x14107f98d: mov rdx, rax
    rdx = v8961;

    // 0x14107f9a8: add rdx, rax
    rdx = v8976;

    // 0x14107f9bc: mov r11, qword ptr [rbp - 0x168]
    r11 = v4132;

    // 0x14107f9d3: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4447;

    // 0x14107f9ea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6143;

    // 0x14107f9f4: imul rdx, r9
    rdx = v9040;

    // 0x14107f9fb: mov rsi, r15
    rsi = v8634;

    // 0x14107f9fe: sub rsi, rdx
    rsi = v9060;

    // 0x14107fa01: mov r8, qword ptr [rbp - 0x88]
    r8 = v8486;

    // 0x14107fa0c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4419;

    // 0x14107fa1a: mov rax, qword ptr [rbp - 0x178]
    rax = v4421;

    // 0x14107fa34: mov r9, rdi
    r9 = v9025;

    // 0x14107fa3f: mov r15, rcx
    r15 = v9078;

    // 0x14107fa4a: mov rdi, rax
    rdi = v9094;

    // 0x14107fa50: mov rax, rcx
    rax = v9161;

    // 0x14107fa57: or r9, rax
    r9 = v9171;

    // 0x14107fa97: sub r9, rdx
    r9 = v9263;

    // 0x14107fa9a: add r9, rax
    r9 = v9272;

    // 0x14107faa1: sub r9, r8
    r9 = v9287;

    // 0x14107faa4: sub rsi, r8
    rsi = v9062;

    // 0x14107faac: add rax, r9
    rax = v9313;

    // 0x14107faaf: sub rsi, r9
    rsi = v9305;

    // 0x14107fab7: add rsi, rax
    rsi = v9317;

    // 0x14107faba: mov rax, qword ptr [rbp - 0x108]
    rax = v3420;

    // 0x14107fac1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5873;

    // 0x14107fac8: sub rax, rcx
    rax = t97;

    // 0x14107facb: mov r11, qword ptr [rbp - 0x78]
    r11 = v8924;

    // 0x14107facf: imul rax, r11
    rax = v9349;

    // 0x14107fad3: add rax, rcx
    rax = t98;

    // 0x14107faee: mov r14, rax
    r14 = v9384;

    // 0x14107faf5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6143;

    // 0x14107fafc: mov rcx, rdi
    rcx = v9405;

    // 0x14107fb1d: sub rcx, rdi
    rcx = v9451;

    // 0x14107fb20: mov r8, rcx
    r8 = v9458;

    // 0x14107fb27: add r8, rax
    r8 = v9427;

    // 0x14107fb2a: mov r10, r8
    r10 = v9475;

    // 0x14107fb2d: add r8, qword ptr [rbp - 0x98]
    r8 = t99;

    // 0x14107fb3c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6158;

    // 0x14107fb4b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3433;

    // 0x14107fb52: add rdi, qword ptr [rbp - 0x130]
    rdi = t100;

    // 0x14107fb59: imul rdi, r11
    rdi = v9523;

    // 0x14107fb5d: add rdi, r14
    rdi = t101;

    // 0x14107fb6d: mov rdx, r8
    rdx = v9485;

    // 0x14107fb70: and rdx, r11
    rdx = t102;

    // 0x14107fb73: mov r12, qword ptr [rbp - 0x118]
    r12 = v3980;

    // 0x14107fb7a: lea r14, [r12 + r8]
    r14 = v9485;

    // 0x14107fb7e: and r14, r11
    r14 = t103;

    // 0x14107fb97: seta al
    rax = t104;

    // 0x14107fba1: lea rcx, [r12 + r8 + 0x18]
    rcx = t105;

    // 0x14107fba6: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14107fbad: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8316;

    // 0x14107fbb5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8613;

    // 0x14107fbc1: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8710;

    // 0x14107fbcd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8836;

    // 0x14107fbde: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8986;

    // 0x14107fbf5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9363;

    // 0x14107fc04: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4221;

    // 0x14107fc08: adc edx, dword ptr [rbp - 0x198]
    rdx = t106;

    // 0x14107fc16: add edx, r15d
    rdx = t106;

    // 0x14107fc19: and rcx, r11
    rcx = t107;

    // 0x14107fc20: adc edx, eax
    rdx = t108;

    // 0x14107fc22: shl rdx, 0x26
    rdx = t109;

    // 0x14107fc26: or rdx, rcx
    rdx = t110;

    // 0x14107fc29: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3446;

    // 0x14107fc30: sub rcx, rdx
    rcx = t111;

    // 0x14107fc33: mov rax, rcx
    rax = v9798;

    // 0x14107fc36: mov r15, rcx
    r15 = v9798;

    // 0x14107fc39: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3165;

    // 0x14107fc3d: imul rax, rdi
    rax = v9806;

    // 0x14107fc41: add rdx, rax
    rdx = t112;

    // 0x14107fc56: sub rcx, rdx
    rcx = t113;

    // 0x14107fc63: add rdx, rcx
    rdx = t114;

    // 0x14107fc6e: add rax, rdx
    rax = v9812;

    // 0x14107fc71: sub r15, rax
    r15 = t115;

    // 0x14107fc8d: add r10, rsi
    r10 = v9888;

    // 0x14107fc90: imul r10, rdi
    r10 = v9890;

    // 0x14107fca5: mov r12, qword ptr [rbp - 0x80]
    r12 = v7438;

    // 0x14107fcad: sub rsi, rbx
    rsi = v9902;

    // 0x14107fcc3: sub rsi, r11
    rsi = v9920;

    // 0x14107fcd3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7927;

    // 0x14107fcdb: sub rsi, r8
    rsi = v9936;

    // 0x14107fce1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8085;

    // 0x14107fcec: or rcx, rdi
    rcx = v9954;

    // 0x14107fd01: mov rax, qword ptr [rbp - 0x48]
    rax = v9816;

    // 0x14107fd05: sub rcx, rax
    rcx = t116;

    // 0x14107fd08: lea r14, [rax + rdx]
    r14 = v10002;

    // 0x14107fd0c: sub rcx, rdx
    rcx = v10004;

    // 0x14107fd0f: add r14, r15
    r14 = v10012;

    // 0x14107fd12: sub rcx, r15
    rcx = v10014;

    // 0x14107fd1f: add rdx, rcx
    rdx = t117;

    // 0x14107fd22: mov r15, qword ptr [rbp - 0x10]
    r15 = v8314;

    // 0x14107fd2a: add rdx, r14
    rdx = v10022;

    // 0x14107fd2d: mov r14, qword ptr [rbp - 0x120]
    r14 = v2673;

    // 0x14107fd3b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3313;

    // 0x14107fd42: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3448;

    // 0x14107fd49: add rcx, rdx
    rcx = t118;

    // 0x14107fd4c: mov rax, qword ptr [rbp - 0x100]
    rax = v2810;

    // 0x14107fd53: sub rdx, rax
    rdx = v10077;

    // 0x14107fd56: imul rdx, qword ptr [rbp - 0x78]
    rdx = v10089;

    // 0x14107fd5b: add rdx, rax
    rdx = v10097;

    // 0x14107fd65: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3334;

    // 0x14107fd6c: imul r13, rdx
    r13 = v10120;

    // 0x14107fd70: sub rcx, r13
    rcx = t119;

    // 0x14107fd77: sub rdx, r13
    rdx = t120;

    // 0x14107fd7a: sub rdx, rcx
    rdx = v10138;

    // 0x14107fd82: add r13, qword ptr [rbp - 0x40]
    r13 = t121;

    // 0x14107fd86: add r13, rcx
    r13 = v10158;

    // 0x14107fd89: add r13, rdx
    r13 = v10166;

    // 0x14107fd93: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6973;

    // 0x14107fd9a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7169;

    // 0x14107fdae: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10207;

    // 0x14107fdc7: add rdx, rcx
    rdx = v10219;

    // 0x14107fdca: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8207;

    // 0x14107fdf6: add rdi, rcx
    rdi = v10279;

    // 0x14107fe0f: sub rsi, r9
    rsi = v9960;

    // 0x14107fe23: add rcx, qword ptr [rbp - 0xe8]
    rcx = v3407;

    // 0x14107fe2d: add rcx, rbx
    rcx = v10346;

    // 0x14107fe30: add rcx, r11
    rcx = v10354;

    // 0x14107fe33: add rcx, r8
    rcx = v10362;

    // 0x14107fe36: add rcx, r9
    rcx = v10370;

    // 0x14107fe39: add rcx, rsi
    rcx = v10378;

    // 0x14107fe4d: mov r12, r14
    r12 = v10062;

    // 0x14107fe57: pop rbp
    rbp = v2057;

    // 0x14217e86a: mov rbp, rsp
    rbp = v10427;

    // 0x14217e874: mov r11, qword ptr [r12 + 0x100]
    r11 = v9535;

    // 0x14217e87c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v10291;

    // 0x14217e888: mov rcx, rdx
    rcx = v10453;

    // 0x14217e88b: mov r13, rdx
    r13 = v10453;

    // 0x14217e88e: sub rcx, r11
    rcx = t122;

    // 0x14217e8cc: mov r9, rsi
    r9 = v10517;

    // 0x14217e8f4: mov rax, rdi
    rax = v10451;

    // 0x14217e8fd: mov r10, r9
    r10 = v10519;

    // 0x14217e900: or rdx, r14
    rdx = v10484;

    // 0x14217e931: mov r8, rdx
    r8 = v10581;

    // 0x14217e934: imul r8, rcx
    r8 = v10459;

    // 0x14217e938: mov r9, qword ptr [r12]
    r9 = v9628;

    // 0x14217e943: mov r9, qword ptr [r12 + 8]
    r9 = v9641;

    // 0x14217e94f: mov r9, qword ptr [r12 + 0x30]
    r9 = v9654;

    // 0x14217e95b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v9667;

    // 0x14217e960: mov r9, qword ptr [r12 + 0x50]
    r9 = v8946;

    // 0x14217e96c: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x14217e97b: mov rax, qword ptr [r12 + 0xa8]
    rax = v9691;

    // 0x14217e987: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14217e996: mov r9, qword ptr [r12 + 0xf0]
    r9 = v9337;

    // 0x14217e9a5: mov r9, qword ptr [r12 + 0xf8]
    r9 = v9715;

    // 0x14217e9b4: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14217e9c3: mov r9, qword ptr [r12 + 0x150]
    r9 = v10054;

    // 0x14217e9d2: mov r9, qword ptr [r12 + 0x158]
    r9 = v10101;

    // 0x14217e9e1: mov r9, qword ptr [r12 + 0x170]
    r9 = v10174;

    // 0x14217e9f4: sub rcx, rdi
    rcx = t123;

    // 0x14217ea01: add rcx, rax
    rcx = t124;

    // 0x14217ea04: mov r9, rcx
    r9 = v10824;

    // 0x14217ea07: mov r15, r10
    r15 = v10579;

    // 0x14217ea0e: imul r9, r10
    r9 = v10832;

    // 0x14217ea12: mov r10, rsi
    r10 = v10627;

    // 0x14217ea15: sub r10, r9
    r10 = t125;

    // 0x14217ea18: sub rcx, r9
    rcx = t126;

    // 0x14217ea2c: add r11, rax
    r11 = t127;

    // 0x14217ea2f: add r11, r9
    r11 = t128;

    // 0x14217ea32: mov rax, qword ptr [rbp - 0x30]
    rax = v10538;

    // 0x14217ea36: imul r10, rax
    r10 = v10853;

    // 0x14217ea3a: sub rcx, r10
    rcx = t129;

    // 0x14217ea3d: add r11, r10
    r11 = t130;

    // 0x14217ea40: mov r9, r13
    r9 = v10457;

    // 0x14217ea46: imul rdx, r9
    rdx = v10930;

    // 0x14217ea59: imul rcx, r14
    rcx = v10912;

    // 0x14217ea72: mov rcx, r9
    rcx = v10982;

    // 0x14217ea75: imul rcx, r15
    rcx = v10990;

    // 0x14217ea7f: mov rdx, qword ptr [rbp - 8]
    rdx = v10871;

    // 0x14217ea89: imul rsi, rax
    rsi = v10996;

    // 0x14217ea93: imul r9, r14
    r9 = v11034;

    // 0x14217eabc: mov r12, rax
    r12 = v11076;

    // 0x14217eac3: mov rdx, r12
    rdx = v11091;

    // 0x14217eaf2: mov r14, r10
    r14 = v10942;

    // 0x14217eafc: mov r11, r8
    r11 = v10812;

    // 0x14217eb09: mov r9, rsi
    r9 = v11158;

    // 0x14217eb20: mov r8, rsi
    r8 = v11219;

    // 0x14217eb7c: or r14, r8
    r14 = v11381;

    // 0x14217eba1: or r14, r11
    r14 = v11430;

    // 0x14217ebae: mov rdi, r14
    rdi = v11446;

    // 0x14217ebb1: xor rdi, r9
    rdi = v11453;

    // 0x14217ebb8: mov rcx, rdi
    rcx = v11464;

    // 0x14217ebbf: mov rax, rdi
    rax = v11464;

    // 0x14217ebd3: mov r15, r14
    r15 = v11446;

    // 0x14217ebd6: xor r15, rsi
    r15 = v11493;

    // 0x14217ebdd: mov rcx, r15
    rcx = v11504;

    // 0x14217ebe4: mov rdx, r15
    rdx = v11504;

    // 0x14217ebff: mov r9, rdx
    r9 = v11551;

    // 0x14217ec19: mov rsi, r14
    rsi = v11446;

    // 0x14217ec1c: xor rsi, rax
    rsi = v11573;

    // 0x14217ec23: mov rcx, rsi
    rcx = v11584;

    // 0x14217ec2a: mov rdi, rsi
    rdi = v11584;

    // 0x14217ec51: or rcx, rdx
    rcx = v11566;

    // 0x14217ec61: mov rsi, r14
    rsi = v11446;

    // 0x14217ec64: xor rsi, rdx
    rsi = v11667;

    // 0x14217ec6b: mov rcx, rsi
    rcx = v11678;

    // 0x14217ec72: mov rdi, rsi
    rdi = v11678;

    // 0x14217eca1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11111;

    // 0x14217eca5: imul rdx, rcx
    rdx = v11757;

    // 0x14217ecb7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10568;

    // 0x14217ecbe: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11058;

    // 0x14217ecf3: imul rsi, qword ptr [rbp - 0x18]
    rsi = v11799;

    // 0x14217ed06: or rbx, r8
    rbx = v11381;

    // 0x14217ed16: or rbx, r11
    rbx = v11430;

    // 0x14217ed23: mov r8, rbx
    r8 = v11885;

    // 0x14217ed26: xor r8, rdx
    r8 = v11892;

    // 0x14217ed2d: mov rcx, r8
    rcx = v11903;

    // 0x14217ed34: mov r10, r8
    r10 = v11903;

    // 0x14217ed45: mov r11, r10
    r11 = v11939;

    // 0x14217ed52: mov r8, rbx
    r8 = v11885;

    // 0x14217ed55: xor r8, rdx
    r8 = v11945;

    // 0x14217ed5c: mov rcx, r8
    rcx = v11956;

    // 0x14217ed63: mov r10, r8
    r10 = v11956;

    // 0x14217ed77: mov r15, r11
    r15 = v11943;

    // 0x14217ed91: mov r10, rbx
    r10 = v11885;

    // 0x14217ed9b: xor r10, rdx
    r10 = v12014;

    // 0x14217eda2: mov rcx, r10
    rcx = v12036;

    // 0x14217eda9: mov r11, r10
    r11 = v12036;

    // 0x14217edd0: or rcx, r8
    rcx = v12007;

    // 0x14217ede0: xor rbx, r8
    rbx = v12119;

    // 0x14217ede7: mov rcx, rbx
    rcx = v12128;

    // 0x14217edee: mov r11, rbx
    r11 = v12128;

    // 0x14217ee1d: imul rdi, rcx
    rdi = v11826;

    // 0x14217ee41: mov r8, qword ptr [rbp - 0x50]
    r8 = v10708;

    // 0x14217ee45: mov rdx, r8
    rdx = v12247;

    // 0x14217ee5d: mov r11, qword ptr [rbp - 0x48]
    r11 = v10568;

    // 0x14217ee67: mov rax, qword ptr [rbp - 0x30]
    rax = v10538;

    // 0x14217ee6b: imul rcx, rax
    rcx = v12237;

    // 0x14217ee82: mov r12, qword ptr [rbp - 0x28]
    r12 = v11058;

    // 0x14217ee89: mov r10, r8
    r10 = v12247;

    // 0x14217ee96: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10484;

    // 0x14217ee9a: imul rdi, rbx
    rdi = v12317;

    // 0x14217eecb: mov r15, qword ptr [rbp - 0x18]
    r15 = v10579;

    // 0x14217eecf: imul rcx, r15
    rcx = v12403;

    // 0x14217eef3: imul rsi, rax
    rsi = v12444;

    // 0x14217ef07: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10721;

    // 0x14217ef34: imul rdi, rbx
    rdi = v12493;

    // 0x14217ef49: mov rdx, r10
    rdx = v12335;

    // 0x14217ef73: mov r10, qword ptr [rbp - 0x20]
    r10 = v11739;

    // 0x14217ef77: imul rsi, r10
    rsi = v12583;

    // 0x14217ef7f: mov rcx, r12
    rcx = v12597;

    // 0x14217ef85: mov rdi, rcx
    rdi = v12601;

    // 0x14217ef8e: imul rdi, r15
    rdi = v12611;

    // 0x14217ef96: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10773;

    // 0x14217ef9d: sub rsi, rbx
    rsi = t131;

    // 0x14217efa0: mov rax, qword ptr [rbp - 8]
    rax = v10871;

    // 0x14217efa4: add rax, rsi
    rax = t132;

    // 0x14217efa7: imul rax, r10
    rax = v12645;

    // 0x14217efab: mov r8, rcx
    r8 = v12601;

    // 0x14217efae: sub r8, rax
    r8 = t133;

    // 0x14217efb1: add rax, rbx
    rax = t134;

    // 0x14217efb4: imul r8, r15
    r8 = v12659;

    // 0x14217efda: mov rax, r10
    rax = v12591;

    // 0x14217efdd: imul r8, r10
    r8 = v12703;

    // 0x14217efe1: mov rdi, rcx
    rdi = v12601;

    // 0x14217efea: imul rdi, r15
    rdi = v12719;

    // 0x14217eff2: mov r8, r10
    r8 = v12591;

    // 0x14217eff5: imul r8, rsi
    r8 = v12635;

    // 0x14217eff9: mov r10, rcx
    r10 = v12601;

    // 0x14217effc: sub r10, r8
    r10 = t135;

    // 0x14217efff: add r8, rbx
    r8 = t136;

    // 0x14217f002: imul r10, r15
    r10 = v12749;

    // 0x14217f027: imul rdx, rax
    rdx = v12795;

    // 0x14217f02b: mov rdi, rcx
    rdi = v12601;

    // 0x14217f034: imul rdi, r15
    rdi = v12809;

    // 0x14217f048: add rdi, rsi
    rdi = t137;

    // 0x14217f055: add rsi, rdi
    rsi = t138;

    // 0x14217f058: imul rsi, rax
    rsi = v12850;

    // 0x14217f05c: add rbx, rsi
    rbx = t139;

    // 0x14217f05f: sub rcx, rsi
    rcx = t140;

    // 0x14217f062: imul rcx, r15
    rcx = v12870;

    // 0x14217f105: mov r8, rdi
    r8 = v12992;

    // 0x14217f13c: mov r10, rdi
    r10 = v13032;

    // 0x14217f15c: mov r12, r8
    r12 = v13101;

    // 0x14217f170: xor r14, rdi
    r14 = v13130;

    // 0x14217f177: mov rcx, r14
    rcx = v13139;

    // 0x14217f17e: mov r8, r14
    r8 = v13139;

    // 0x14217f1a8: mov rax, qword ptr [rbp - 0xc8]
    rax = v10942;

    // 0x14217f1af: mov r9, rax
    r9 = v13218;

    // 0x14217f1b2: xor r9, r8
    r9 = v13216;

    // 0x14217f1b9: mov rcx, r9
    rcx = v13229;

    // 0x14217f1c0: mov rdi, r9
    rdi = v13229;

    // 0x14217f1d4: mov r11, rax
    r11 = v13218;

    // 0x14217f1d7: mov r14, rax
    r14 = v13218;

    // 0x14217f1da: xor r11, r10
    r11 = v13258;

    // 0x14217f1e1: mov rcx, r11
    rcx = v13271;

    // 0x14217f1e8: mov rax, r11
    rax = v13271;

    // 0x14217f21a: mov r9, r14
    r9 = v13262;

    // 0x14217f21d: xor r9, rdi
    r9 = v13338;

    // 0x14217f224: mov rcx, r9
    rcx = v13349;

    // 0x14217f22b: mov r10, r9
    r10 = v13349;

    // 0x14217f256: mov r10, r14
    r10 = v13262;

    // 0x14217f259: xor r10, r9
    r10 = v13405;

    // 0x14217f260: mov rcx, r10
    rcx = v13416;

    // 0x14217f267: mov r11, r10
    r11 = v13416;

    // 0x14217f28b: mov r8, qword ptr [rbp - 0x38]
    r8 = v10484;

    // 0x14217f28f: imul r15, r8
    r15 = v13061;

    // 0x14217f29b: imul rbx, r8
    rbx = v13069;

    // 0x14217f2aa: imul r13, r8
    r13 = v13077;

    // 0x14217f2ba: imul rsi, r8
    rsi = v13085;

    // 0x14217f2c6: mov rsi, rax
    rsi = v13485;

    // 0x14217f2c9: imul rdx, r8
    rdx = v13093;

    // 0x14217f2cd: imul r12, r8
    r12 = v13109;

    // 0x14217f2e2: mov r12, qword ptr [rbp - 0x48]
    r12 = v10568;

    // 0x14217f309: add rdx, rax
    rdx = v13593;

    // 0x14217f313: mov rax, qword ptr [rbp - 8]
    rax = v13111;

    // 0x14217f317: imul rax, r8
    rax = v13633;

    // 0x14217f31f: mov rax, qword ptr [rbp - 0x10]
    rax = v13168;

    // 0x14217f323: imul rax, r8
    rax = v13650;

    // 0x14217f344: mov r14, rdx
    r14 = v13693;

    // 0x14217f355: mov r8, qword ptr [rbp - 0x98]
    r8 = v10734;

    // 0x14217f35c: mov rdx, r8
    rdx = v13715;

    // 0x14217f35f: xor rdx, rdi
    rdx = v13713;

    // 0x14217f366: mov rcx, rdx
    rcx = v13726;

    // 0x14217f36d: mov rsi, rdx
    rsi = v13726;

    // 0x14217f384: mov r10, r8
    r10 = v13715;

    // 0x14217f387: xor r10, r9
    r10 = v13762;

    // 0x14217f38e: mov rcx, r10
    rcx = v13773;

    // 0x14217f395: mov rdx, r10
    rdx = v13773;

    // 0x14217f3b7: mov r9, r8
    r9 = v13715;

    // 0x14217f3ba: xor r9, rdi
    r9 = v13824;

    // 0x14217f3c1: mov rcx, r9
    rcx = v13835;

    // 0x14217f3c8: mov r10, r9
    r10 = v13835;

    // 0x14217f3df: mov rbx, rcx
    rbx = v13866;

    // 0x14217f407: imul rax, r14
    rax = v13669;

    // 0x14217f40e: mov r15, r12
    r15 = v13563;

    // 0x14217f411: mov r12, qword ptr [rbp - 0x18]
    r12 = v10579;

    // 0x14217f429: imul rsi, rcx
    rsi = v13954;

    // 0x14217f42d: mov rcx, rbx
    rcx = v13873;

    // 0x14217f440: mov r9, r8
    r9 = v13715;

    // 0x14217f443: mov r14, r8
    r14 = v13715;

    // 0x14217f446: xor r9, rdi
    r9 = v13977;

    // 0x14217f44d: mov rcx, r9
    rcx = v13990;

    // 0x14217f454: mov r10, r9
    r10 = v13990;

    // 0x14217f465: mov r8, r12
    r8 = v13932;

    // 0x14217f491: mov r8, rdi
    r8 = v14072;

    // 0x14217f4a2: mov r9, r14
    r9 = v13981;

    // 0x14217f4a5: xor r9, rdi
    r9 = v14092;

    // 0x14217f4ac: mov rcx, r9
    rcx = v14103;

    // 0x14217f4b3: mov r10, r9
    r10 = v14103;

    // 0x14217f4de: add r13, rsi
    r13 = v14150;

    // 0x14217f4eb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10812;

    // 0x14217f4f2: mov rsi, r8
    rsi = v14190;

    // 0x14217f4f5: xor rsi, rdx
    rsi = v14188;

    // 0x14217f4fc: mov rcx, rsi
    rcx = v14201;

    // 0x14217f503: mov rax, rsi
    rax = v14201;

    // 0x14217f517: mov r9, r8
    r9 = v14190;

    // 0x14217f51a: xor r9, rdi
    r9 = v14230;

    // 0x14217f521: mov rcx, r9
    rcx = v14241;

    // 0x14217f528: mov r10, r9
    r10 = v14241;

    // 0x14217f55a: mov rdi, r8
    rdi = v14190;

    // 0x14217f55d: xor rdi, rsi
    rdi = v14308;

    // 0x14217f564: mov rcx, rdi
    rcx = v14319;

    // 0x14217f56b: mov r9, rdi
    r9 = v14319;

    // 0x14217f596: mov r9, r8
    r9 = v14190;

    // 0x14217f599: xor r9, rdi
    r9 = v14375;

    // 0x14217f5a0: mov rcx, r9
    rcx = v14386;

    // 0x14217f5a7: mov r10, r9
    r10 = v14386;

    // 0x14217f5cb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10538;

    // 0x14217f5eb: imul r14, rcx
    r14 = v14462;

    // 0x14217f5ff: mov r8, rax
    r8 = v14505;

    // 0x14217f610: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11885;

    // 0x14217f617: xor rdx, rax
    rdx = v14525;

    // 0x14217f61e: mov rcx, rdx
    rcx = v14536;

    // 0x14217f625: mov rsi, rdx
    rsi = v14536;

    // 0x14217f641: mov rcx, rsi
    rcx = v14576;

    // 0x14217f661: mov rax, r11
    rax = v13487;

    // 0x14217f664: mov r9, r11
    r9 = v13487;

    // 0x14217f667: xor r9, rdi
    r9 = v14622;

    // 0x14217f66e: mov rcx, r9
    rcx = v14635;

    // 0x14217f675: mov rsi, r9
    rsi = v14635;

    // 0x14217f689: mov rbx, rax
    rbx = v14624;

    // 0x14217f68c: xor rbx, r11
    rbx = v14664;

    // 0x14217f693: mov rcx, rbx
    rcx = v14675;

    // 0x14217f69a: mov rdx, rbx
    rdx = v14675;

    // 0x14217f6cc: mov rdi, rax
    rdi = v14624;

    // 0x14217f6cf: xor rdi, rsi
    rdi = v14742;

    // 0x14217f6d6: mov rcx, rdi
    rcx = v14753;

    // 0x14217f6dd: mov r9, rdi
    r9 = v14753;

    // 0x14217f6fe: imul r10, r8
    r10 = v14614;

    // 0x14217f702: mov r12, r15
    r12 = v13930;

    // 0x14217f708: mov r8, qword ptr [rbp - 0x38]
    r8 = v10484;

    // 0x14217f727: imul rdi, r9
    rdi = v14838;

    // 0x14217f73f: mov rbx, rax
    rbx = v14624;

    // 0x14217f749: xor rax, r8
    rax = v14868;

    // 0x14217f750: mov rcx, rax
    rcx = v14890;

    // 0x14217f757: mov r15, rax
    r15 = v14890;

    // 0x14217f77d: mov r15, rcx
    r15 = v14954;

    // 0x14217f78a: mov rax, rbx
    rax = v14870;

    // 0x14217f78d: xor rax, r8
    rax = v14958;

    // 0x14217f794: mov rcx, rax
    rcx = v14969;

    // 0x14217f79b: mov rbx, rax
    rbx = v14969;

    // 0x14217f7ee: mov rdi, r15
    rdi = v15000;

    // 0x14217f7f5: add rax, rcx
    rax = v15096;

    // 0x14217f80a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10654;

    // 0x14217f811: mov rsi, qword ptr [rbp - 0x148]
    rsi = v10682;

    // 0x14217f818: sub r15, rsi
    r15 = t141;

    // 0x14217f81b: mov r8, qword ptr [rbp - 0x20]
    r8 = v13693;

    // 0x14217f81f: mov rcx, r8
    rcx = v15162;

    // 0x14217f822: imul rcx, r15
    rcx = v15154;

    // 0x14217f826: mov r14, r15
    r14 = v15154;

    // 0x14217f829: mov r10, qword ptr [rbp - 0x18]
    r10 = v14072;

    // 0x14217f82d: or r10, qword ptr [rbp - 0x60]
    r10 = v13934;

    // 0x14217f831: mov rdx, rax
    rdx = v15142;

    // 0x14217f834: sub rdx, rsi
    rdx = t142;

    // 0x14217f837: sub rdx, rcx
    rdx = t143;

    // 0x14217f83a: imul rdx, r10
    rdx = v15191;

    // 0x14217f83e: mov r11, r10
    r11 = v15174;

    // 0x14217f841: add rdx, rcx
    rdx = t144;

    // 0x14217f844: sub r14, rdx
    r14 = t145;

    // 0x14217f847: lea rcx, [rdx + rsi]
    rcx = t146;

    // 0x14217f84b: neg rdx
    rdx = t147;

    // 0x14217f84e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v14470;

    // 0x14217f855: imul rdx, rbx
    rdx = v15223;

    // 0x14217f859: add rcx, rdx
    rcx = t148;

    // 0x14217f85c: sub r14, rdx
    r14 = t149;

    // 0x14217f85f: or r9, rdi
    r9 = v14846;

    // 0x14217f862: mov r10, qword ptr [rbp - 0x58]
    r10 = v14505;

    // 0x14217f866: mov rdx, r10
    rdx = v15260;

    // 0x14217f86c: mov r15, r9
    r15 = v15253;

    // 0x14217f86f: imul r14, rdx
    r14 = v15245;

    // 0x14217f873: mov r9, rdx
    r9 = v15264;

    // 0x14217f87a: add r14, rcx
    r14 = t150;

    // 0x14217f884: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10786;

    // 0x14217f88b: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10667;

    // 0x14217f892: sub rdi, rdx
    rdi = t151;

    // 0x14217f895: mov rcx, r8
    rcx = v15162;

    // 0x14217f898: imul rcx, rdi
    rcx = v15313;

    // 0x14217f89c: add rdx, rcx
    rdx = t152;

    // 0x14217f89f: mov r14, rsi
    r14 = v15152;

    // 0x14217f8a2: sub r14, rdx
    r14 = t153;

    // 0x14217f8a5: imul r14, r11
    r14 = v15337;

    // 0x14217f8b0: add rcx, r14
    rcx = t154;

    // 0x14217f8b3: sub rdi, rcx
    rdi = t155;

    // 0x14217f8b6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10773;

    // 0x14217f8bd: sub rcx, rdx
    rcx = t156;

    // 0x14217f8c0: sub rcx, r14
    rcx = t157;

    // 0x14217f8c3: add r14, rdx
    r14 = t158;

    // 0x14217f8c6: mov r8, rbx
    r8 = v15231;

    // 0x14217f8c9: imul rcx, rbx
    rcx = v15386;

    // 0x14217f8cd: sub rdi, rcx
    rdi = t159;

    // 0x14217f8d0: add r14, rcx
    r14 = t160;

    // 0x14217f8d3: imul rdi, r9
    rdi = v15408;

    // 0x14217f8d7: add r14, rdi
    r14 = t161;

    // 0x14217f8da: mov rdi, qword ptr [rbp - 0x120]
    rdi = v13593;

    // 0x14217f8e8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v14048;

    // 0x14217f91d: imul r12, rdi
    r12 = v15438;

    // 0x14217f921: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13614;

    // 0x14217f935: imul rcx, r15
    rcx = v15515;

    // 0x14217f940: mov rax, qword ptr [rbp - 0x130]
    rax = v13546;

    // 0x14217f952: mov rax, qword ptr [rbp - 8]
    rax = v13635;

    // 0x14217f95a: sub rax, rsi
    rax = t162;

    // 0x14217f95d: imul rax, r15
    rax = v15575;

    // 0x14217f961: add rax, rsi
    rax = t163;

    // 0x14217f968: mov rax, qword ptr [rbp - 0x168]
    rax = v10695;

    // 0x14217f96f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13527;

    // 0x14217f973: sub rcx, rax
    rcx = t164;

    // 0x14217f976: imul rcx, r15
    rcx = v15610;

    // 0x14217f97a: add rcx, rax
    rcx = t165;

    // 0x14217f981: mov rax, qword ptr [rbp - 0x40]
    rax = v12251;

    // 0x14217f985: imul rax, r15
    rax = v15641;

    // 0x14217f991: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10812;

    // 0x14217f998: mov rax, r13
    rax = v15666;

    // 0x14217f99b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10942;

    // 0x14217f9a2: add rax, rdi
    rax = v15670;

    // 0x14217f9a5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11158;

    // 0x14217f9ac: mov rdx, rax
    rdx = v15672;

    // 0x14217f9af: sub rdx, rsi
    rdx = v15682;

    // 0x14217f9b2: sub rdx, rsi
    rdx = v15684;

    // 0x14217f9d4: or r10, rcx
    r10 = v15742;

    // 0x14217f9e9: mov r15, qword ptr [rbp - 0x160]
    r15 = v11219;

    // 0x14217f9f3: mov r9, qword ptr [rbp - 0x98]
    r9 = v10734;

    // 0x14217f9fa: sub r9, r10
    r9 = v15785;

    // 0x14217f9fd: mov r8, qword ptr [rbp - 0x20]
    r8 = v13693;

    // 0x14217fa1b: mov rax, rsi
    rax = v15680;

    // 0x14217fa3a: mov rax, rdx
    rax = v15896;

    // 0x14217fa41: or r15, rax
    r15 = v15906;

    // 0x14217fa5c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13652;

    // 0x14217fa68: mov rdx, qword ptr [rbp - 0x170]
    rdx = v10412;

    // 0x14217fa6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15121;

    // 0x14217fa76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v15290;

    // 0x14217fa89: mov rsi, qword ptr [rbp - 8]
    rsi = v15587;

    // 0x14217fa91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15622;

    // 0x14217fa9c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15647;

    // 0x14217faa7: mov r12, rdx
    r12 = v15988;

    // 0x14217fad0: add r10, r8
    r10 = v15804;

    // 0x14217fad3: sub rdi, r10
    rdi = v16122;

    // 0x14217fad6: add rdi, rax
    rdi = v16129;

    // 0x14217fad9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v14470;

    // 0x14217fae4: add r8, rdi
    r8 = v16162;

    // 0x14217fae7: sub r9, r8
    r9 = v15787;

    // 0x14217fafc: sub rax, r10
    rax = v16184;

    // 0x14217faff: sub rax, rdi
    rax = v16188;

    // 0x14217fb02: add rdi, r10
    rdi = v16136;

    // 0x14217fb05: mov r10, qword ptr [rbp - 0x58]
    r10 = v14505;

    // 0x14217fb0d: sub rax, r9
    rax = v16196;

    // 0x14217fb10: add rdi, r9
    rdi = v16214;

    // 0x14217fb13: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v15271;

    // 0x14217fb1e: add rdi, rax
    rdi = v16236;

    // 0x14217fb29: mov rax, qword ptr [rbp - 0x178]
    rax = v10747;

    // 0x14217fb30: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15558;

    // 0x14217fb37: sub rcx, rax
    rcx = t166;

    // 0x14217fb3a: imul rcx, rbx
    rcx = v16263;

    // 0x14217fb3e: add rcx, rax
    rcx = t167;

    // 0x14217fb49: mov rax, qword ptr [rbp - 0x180]
    rax = v10760;

    // 0x14217fb50: mov rcx, qword ptr [rbp - 0x138]
    rcx = v13493;

    // 0x14217fb57: sub rcx, rax
    rcx = t168;

    // 0x14217fb5a: imul rcx, rbx
    rcx = v16298;

    // 0x14217fb5e: add rcx, rax
    rcx = t169;

    // 0x14217fb69: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10773;

    // 0x14217fb70: mov rax, qword ptr [rbp - 0x100]
    rax = v14624;

    // 0x14217fb77: sub rax, rsi
    rax = t170;

    // 0x14217fb7a: imul rax, rbx
    rax = v16333;

    // 0x14217fb7e: add rax, rsi
    rax = t171;

    // 0x14217fb89: mov rax, qword ptr [rbp - 0x140]
    rax = v13510;

    // 0x14217fb90: mov r9, qword ptr [rbp - 0xe0]
    r9 = v10786;

    // 0x14217fb97: sub rax, r9
    rax = t172;

    // 0x14217fb9a: imul rax, rbx
    rax = v16368;

    // 0x14217fb9e: add rax, r9
    rax = t173;

    // 0x14217fba9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v10799;

    // 0x14217fbb0: sub rdi, rsi
    rdi = t174;

    // 0x14217fbbd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13693;

    // 0x14217fbc1: imul rax, rdx
    rax = v16409;

    // 0x14217fbcf: imul rcx, rdx
    rcx = v16417;

    // 0x14217fbd3: imul rdx, rdi
    rdx = v16401;

    // 0x14217fbd7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15203;

    // 0x14217fbe1: sub r9, rsi
    r9 = t175;

    // 0x14217fbe4: sub r9, rdx
    r9 = t176;

    // 0x14217fbe7: imul r9, r8
    r9 = v16444;

    // 0x14217fbeb: add rsi, rdx
    rsi = t177;

    // 0x14217fbee: sub rdi, rdx
    rdi = t178;

    // 0x14217fbf1: mov rdx, rdi
    rdx = v16464;

    // 0x14217fbf4: add rsi, r9
    rsi = t179;

    // 0x14217fbf7: sub rdx, r9
    rdx = t180;

    // 0x14217fbfa: imul rdx, qword ptr [rbp - 0x78]
    rdx = v16482;

    // 0x14217fbff: add rdx, rsi
    rdx = t181;

    // 0x14217fc0a: mov r8, qword ptr [rbp - 0x68]
    r8 = v13198;

    // 0x14217fc0e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14576;

    // 0x14217fc25: mov r9, r10
    r9 = v16212;

    // 0x14217fc28: imul rdx, r10
    rdx = v16527;

    // 0x14217fc2f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10641;

    // 0x14217fc5c: imul rsi, rbx
    rsi = v16569;

    // 0x14217fca1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10721;

    // 0x14217fcb8: add rsi, rdx
    rsi = v16682;

    // 0x14217fcd0: imul rdx, qword ptr [rbp - 0x60]
    rdx = v16711;

    // 0x14217fcea: sub rcx, rsi
    rcx = v16723;

    // 0x14217fcfa: imul rdi, r14
    rdi = v16755;

    // 0x14217fd0e: imul r8, r9
    r8 = v16777;

    // 0x14217fd22: imul r9, rbx
    r9 = v16799;

    // 0x14217fd2c: add rax, rsi
    rax = v16819;

    // 0x14217fd50: pop rbp
    rbp = v10422;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16637;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16690;

    // 0x14038d65a: mov rsp, r12
    rsp = v16077;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;

    // 0x14038d691: mov r12, rsp
    r12 = v17697;

    // 0x14078c160: mov rbp, rsp
    rbp = v17789;

    // 0x14078c185: mov rax, qword ptr [r12 + 0x120]
    rax = v16310;

    // 0x14078c18d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v17750;

    // 0x14078c1b9: mov rdi, rsi
    rdi = v17872;

    // 0x14078c1c7: mov rcx, rdx
    rcx = v17811;

    // 0x14078c1ee: add r11, rsi
    r11 = v17887;

    // 0x14078c215: mov r9, rdi
    r9 = v17969;

    // 0x14078c228: sub rdx, rsi
    rdx = v17982;

    // 0x14078c266: mov r13, r9
    r13 = v17971;

    // 0x14078c27d: add rdx, rsi
    rdx = v18071;

    // 0x14078c28a: mov r10, rax
    r10 = v17837;

    // 0x14078c28d: xor r10, r9
    r10 = t192;

    // 0x14078c290: imul r10, r9
    r10 = t193;

    // 0x14078c294: mov rcx, r10
    rcx = v18098;

    // 0x14078c297: shr rcx, 0x3c
    rcx = t194;

    // 0x14078c29b: mov r8, r10
    r8 = v18098;

    // 0x14078c29e: shr r8, 0x20
    r8 = t195;

    // 0x14078c2a2: shr r8, cl
    r8 = t196;

    // 0x14078c2af: mov r14, rax
    r14 = v17837;

    // 0x14078c2b2: xor r14, rbx
    r14 = t197;

    // 0x14078c2b5: imul r14, rbx
    r14 = t198;

    // 0x14078c2b9: mov rcx, r14
    rcx = v18138;

    // 0x14078c2bc: shr rcx, 0x3c
    rcx = t199;

    // 0x14078c2c0: mov rsi, r14
    rsi = v18138;

    // 0x14078c2c3: shr rsi, 0x20
    rsi = t200;

    // 0x14078c2c7: shr rsi, cl
    rsi = t201;

    // 0x14078c2ca: xor r8, r10
    r8 = t202;

    // 0x14078c2cd: imul r8, r9
    r8 = t203;

    // 0x14078c2d1: xor rsi, r14
    rsi = t204;

    // 0x14078c2d4: imul rsi, rbx
    rsi = t205;

    // 0x14078c2d8: xor r8, rsi
    r8 = t206;

    // 0x14078c2e5: add r10, r8
    r10 = t207;

    // 0x14078c2f2: mov r9, rax
    r9 = v17837;

    // 0x14078c2f5: xor r9, r8
    r9 = t208;

    // 0x14078c2f8: imul r9, r8
    r9 = t209;

    // 0x14078c2fc: mov rcx, r9
    rcx = v18217;

    // 0x14078c2ff: shr rcx, 0x3c
    rcx = t210;

    // 0x14078c303: mov rbx, r9
    rbx = v18217;

    // 0x14078c306: shr rbx, 0x20
    rbx = t211;

    // 0x14078c30a: shr rbx, cl
    rbx = t212;

    // 0x14078c30d: xor rbx, r9
    rbx = t213;

    // 0x14078c310: imul rbx, r8
    rbx = t214;

    // 0x14078c314: xor rbx, rsi
    rbx = t215;

    // 0x14078c321: xor r8, rbx
    r8 = t216;

    // 0x14078c32e: mov rbx, rax
    rbx = v17837;

    // 0x14078c331: xor rbx, r9
    rbx = t217;

    // 0x14078c334: imul rbx, r9
    rbx = t218;

    // 0x14078c338: mov rcx, rbx
    rcx = v18284;

    // 0x14078c33b: shr rcx, 0x3c
    rcx = t219;

    // 0x14078c33f: mov r14, rbx
    r14 = v18284;

    // 0x14078c342: shr r14, 0x20
    r14 = t220;

    // 0x14078c346: shr r14, cl
    r14 = t221;

    // 0x14078c349: xor r14, rbx
    r14 = t222;

    // 0x14078c34c: imul r14, r9
    r14 = t223;

    // 0x14078c350: xor r14, rsi
    r14 = t224;

    // 0x14078c35d: xor rcx, r14
    rcx = t225;

    // 0x14078c366: or rcx, r8
    rcx = t226;

    // 0x14078c369: sete bl
    rbx = t227;

    // 0x14078c376: xor rax, r8
    rax = t228;

    // 0x14078c379: imul rax, r8
    rax = t229;

    // 0x14078c37d: mov rcx, rax
    rcx = v18369;

    // 0x14078c380: shr rcx, 0x3c
    rcx = t230;

    // 0x14078c384: mov r9, rax
    r9 = v18369;

    // 0x14078c387: shr r9, 0x20
    r9 = t231;

    // 0x14078c38b: shr r9, cl
    r9 = t232;

    // 0x14078c38e: xor r9, rax
    r9 = t233;

    // 0x14078c391: imul r9, r8
    r9 = t234;

    // 0x14078c395: xor r9, rsi
    r9 = t235;

    // 0x14078c3a8: sete r8b
    r8 = t236;

    // 0x14078c3ac: and r8d, ebx
    r8 = t237;

    // 0x14078c3af: imul r8, r10
    r8 = t238;

    // 0x14078c3d6: mov rbx, qword ptr [r12 + 0x50]
    rbx = v16038;

    // 0x14078c3e5: mov r14, rbx
    r14 = v18480;

    // 0x14078c3e8: xor r14, rsi
    r14 = t239;

    // 0x14078c3eb: imul r14, rsi
    r14 = t240;

    // 0x14078c3ef: mov rcx, r14
    rcx = v18493;

    // 0x14078c3f2: shr rcx, 0x3c
    rcx = t241;

    // 0x14078c3f6: mov r10, r14
    r10 = v18493;

    // 0x14078c3f9: shr r10, 0x20
    r10 = t242;

    // 0x14078c3fd: shr r10, cl
    r10 = t243;

    // 0x14078c400: mov rcx, qword ptr [r12]
    rcx = v17729;

    // 0x14078c408: mov rcx, qword ptr [r12 + 8]
    rcx = v16003;

    // 0x14078c411: mov rcx, qword ptr [r12 + 0x30]
    rcx = v15428;

    // 0x14078c423: mov r13, qword ptr [r12 + 0x88]
    r13 = v16051;

    // 0x14078c42b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v9535;

    // 0x14078c43a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v16380;

    // 0x14078c449: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16494;

    // 0x14078c46b: xor r10, r14
    r10 = t244;

    // 0x14078c46e: imul r10, rsi
    r10 = t245;

    // 0x14078c47c: mov rdi, rbx
    rdi = v18480;

    // 0x14078c47f: xor rdi, rsi
    rdi = t246;

    // 0x14078c482: imul rdi, rsi
    rdi = t247;

    // 0x14078c486: mov rcx, rdi
    rcx = v18661;

    // 0x14078c489: shr rcx, 0x3c
    rcx = t248;

    // 0x14078c48d: mov rdx, rdi
    rdx = v18661;

    // 0x14078c490: shr rdx, 0x20
    rdx = t249;

    // 0x14078c494: shr rdx, cl
    rdx = t250;

    // 0x14078c497: xor rdx, rdi
    rdx = t251;

    // 0x14078c49a: imul rdx, rsi
    rdx = t252;

    // 0x14078c49e: xor r10, rdx
    r10 = t253;

    // 0x14078c4ab: xor rsi, r10
    rsi = t254;

    // 0x14078c4b8: mov r11, rbx
    r11 = v18480;

    // 0x14078c4bb: xor r11, r10
    r11 = t255;

    // 0x14078c4be: imul r11, r10
    r11 = t256;

    // 0x14078c4c2: mov rcx, r11
    rcx = v18728;

    // 0x14078c4c5: shr rcx, 0x3c
    rcx = t257;

    // 0x14078c4c9: mov rdi, r11
    rdi = v18728;

    // 0x14078c4cc: shr rdi, 0x20
    rdi = t258;

    // 0x14078c4d0: shr rdi, cl
    rdi = t259;

    // 0x14078c4d3: xor rdi, r11
    rdi = t260;

    // 0x14078c4d6: imul rdi, r10
    rdi = t261;

    // 0x14078c4da: xor rdi, rdx
    rdi = t262;

    // 0x14078c4e7: mov r11, rbx
    r11 = v18480;

    // 0x14078c4ee: xor r11, r10
    r11 = t263;

    // 0x14078c4f1: imul r11, r10
    r11 = t264;

    // 0x14078c4f5: mov rcx, r11
    rcx = v18797;

    // 0x14078c4f8: shr rcx, 0x3c
    rcx = t265;

    // 0x14078c4fc: mov r14, r11
    r14 = v18797;

    // 0x14078c4ff: shr r14, 0x20
    r14 = t266;

    // 0x14078c503: shr r14, cl
    r14 = t267;

    // 0x14078c510: xor rcx, rdi
    rcx = t268;

    // 0x14078c513: or rcx, rsi
    rcx = t269;

    // 0x14078c516: xor r14, r11
    r14 = t270;

    // 0x14078c519: imul r14, r10
    r14 = t271;

    // 0x14078c51d: xor r14, rdx
    r14 = t272;

    // 0x14078c52a: xor rsi, r14
    rsi = t273;

    // 0x14078c548: sub rdi, r8
    rdi = t274;

    // 0x14078c54b: add rdi, 0x38a65
    rdi = t275;

    // 0x14078c556: or rsi, rcx
    rsi = t276;

    // 0x14078c55e: sete cl
    rcx = t277;

    // 0x14078c563: mov r10, rcx
    r10 = v18935;

    // 0x14078c574: xor rbx, rax
    rbx = t278;

    // 0x14078c577: imul rbx, rax
    rbx = t279;

    // 0x14078c57b: mov rcx, rbx
    rcx = v18964;

    // 0x14078c57e: shr rcx, 0x3c
    rcx = t280;

    // 0x14078c582: mov r9, rbx
    r9 = v18964;

    // 0x14078c585: shr r9, 0x20
    r9 = t281;

    // 0x14078c589: shr r9, cl
    r9 = t282;

    // 0x14078c58c: xor r9, rbx
    r9 = t283;

    // 0x14078c58f: imul r9, rax
    r9 = t284;

    // 0x14078c593: xor r9, rdx
    r9 = t285;

    // 0x14078c59d: add rdi, r8
    rdi = v18443;

    // 0x14078c5a0: mov rax, r9
    rax = v19004;

    // 0x14078c5a3: sub rax, rdi
    rax = t286;

    // 0x14078c5b0: add r11, rax
    r11 = t287;

    // 0x14078c5c1: mov rsi, r13
    rsi = v18574;

    // 0x14078c5c4: xor rsi, rdx
    rsi = t288;

    // 0x14078c5c7: imul rsi, rdx
    rsi = t289;

    // 0x14078c5cb: mov rcx, rsi
    rcx = v19065;

    // 0x14078c5ce: shr rcx, 0x3c
    rcx = t290;

    // 0x14078c5d2: mov rax, rsi
    rax = v19065;

    // 0x14078c5d5: shr rax, 0x20
    rax = t291;

    // 0x14078c5d9: shr rax, cl
    rax = t292;

    // 0x14078c5dc: add r11, rdi
    r11 = v19022;

    // 0x14078c5df: xor rax, rsi
    rax = t293;

    // 0x14078c5e2: imul rax, rdx
    rax = t294;

    // 0x14078c5f0: mov rsi, r13
    rsi = v18574;

    // 0x14078c5f3: xor rsi, rdx
    rsi = t295;

    // 0x14078c5f6: imul rsi, rdx
    rsi = t296;

    // 0x14078c5fa: mov rcx, rsi
    rcx = v19124;

    // 0x14078c5fd: shr rcx, 0x3c
    rcx = t297;

    // 0x14078c601: mov rdi, rsi
    rdi = v19124;

    // 0x14078c604: shr rdi, 0x20
    rdi = t298;

    // 0x14078c608: shr rdi, cl
    rdi = t299;

    // 0x14078c60b: xor rdi, rsi
    rdi = t300;

    // 0x14078c60e: imul rdi, rdx
    rdi = t301;

    // 0x14078c612: xor rdi, rax
    rdi = t302;

    // 0x14078c61f: xor rdx, rdi
    rdx = t303;

    // 0x14078c62c: mov r8, r13
    r8 = v18574;

    // 0x14078c62f: xor r8, rdi
    r8 = t304;

    // 0x14078c632: imul r8, rdi
    r8 = t305;

    // 0x14078c636: mov rcx, r8
    rcx = v19191;

    // 0x14078c639: shr rcx, 0x3c
    rcx = t306;

    // 0x14078c63d: mov rsi, r8
    rsi = v19191;

    // 0x14078c640: shr rsi, 0x20
    rsi = t307;

    // 0x14078c644: shr rsi, cl
    rsi = t308;

    // 0x14078c647: xor rsi, r8
    rsi = t309;

    // 0x14078c64a: imul rsi, rdi
    rsi = t310;

    // 0x14078c64e: xor rsi, rax
    rsi = t311;

    // 0x14078c65b: mov r8, r13
    r8 = v18574;

    // 0x14078c65e: xor r8, rdi
    r8 = t312;

    // 0x14078c661: imul r8, rdi
    r8 = t313;

    // 0x14078c665: mov rcx, r8
    rcx = v19249;

    // 0x14078c668: shr rcx, 0x3c
    rcx = t314;

    // 0x14078c66c: mov r10, r8
    r10 = v19249;

    // 0x14078c66f: shr r10, 0x20
    r10 = t315;

    // 0x14078c673: shr r10, cl
    r10 = t316;

    // 0x14078c680: xor rcx, rsi
    rcx = t317;

    // 0x14078c683: or rcx, rdx
    rcx = t318;

    // 0x14078c686: xor r10, r8
    r10 = t319;

    // 0x14078c689: imul r10, rdi
    r10 = t320;

    // 0x14078c68d: xor r10, rax
    r10 = t321;

    // 0x14078c69a: xor rdx, r10
    rdx = t322;

    // 0x14078c6a6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17872;

    // 0x14078c6af: mov r12, r15
    r12 = v17839;

    // 0x14078c6c0: sub r10, r11
    r10 = t323;

    // 0x14078c6cf: or rdx, rcx
    rdx = t324;

    // 0x14078c6d7: sete bl
    rbx = t325;

    // 0x14078c6e6: mov rsi, r13
    rsi = v18574;

    // 0x14078c6e9: xor rsi, rdx
    rsi = t326;

    // 0x14078c6ec: imul rsi, rdx
    rsi = t327;

    // 0x14078c6f0: mov rcx, rsi
    rcx = v19414;

    // 0x14078c6f3: shr rcx, 0x3c
    rcx = t328;

    // 0x14078c6f7: mov rdi, rsi
    rdi = v19414;

    // 0x14078c6fa: shr rdi, 0x20
    rdi = t329;

    // 0x14078c6fe: shr rdi, cl
    rdi = t330;

    // 0x14078c701: xor rdi, rsi
    rdi = t331;

    // 0x14078c704: imul rdi, rdx
    rdi = t332;

    // 0x14078c708: xor rdi, rax
    rdi = t333;

    // 0x14078c70f: mov rax, rdi
    rax = v19454;

    // 0x14078c712: sub rax, r11
    rax = t334;

    // 0x14078c715: sub rax, r10
    rax = v19474;

    // 0x14078c722: add r8, rax
    r8 = t335;

    // 0x14078c72f: mov rdx, r13
    rdx = v18574;

    // 0x14078c732: xor rdx, rax
    rdx = t336;

    // 0x14078c735: imul rdx, rax
    rdx = t337;

    // 0x14078c739: mov rcx, rdx
    rcx = v19511;

    // 0x14078c73c: shr rcx, 0x3c
    rcx = t338;

    // 0x14078c740: mov rdi, rdx
    rdi = v19511;

    // 0x14078c743: shr rdi, 0x20
    rdi = t339;

    // 0x14078c747: shr rdi, cl
    rdi = t340;

    // 0x14078c74a: xor rdi, rdx
    rdi = t341;

    // 0x14078c757: mov r14, r13
    r14 = v18574;

    // 0x14078c75a: xor r14, rsi
    r14 = t342;

    // 0x14078c75d: imul r14, rsi
    r14 = t343;

    // 0x14078c761: mov rcx, r14
    rcx = v19558;

    // 0x14078c764: shr rcx, 0x3c
    rcx = t344;

    // 0x14078c768: mov rdx, r14
    rdx = v19558;

    // 0x14078c76b: shr rdx, 0x20
    rdx = t345;

    // 0x14078c76f: shr rdx, cl
    rdx = t346;

    // 0x14078c772: imul rdi, rax
    rdi = t347;

    // 0x14078c776: xor rdx, r14
    rdx = t348;

    // 0x14078c779: imul rdx, rsi
    rdx = t349;

    // 0x14078c77d: xor rdx, rdi
    rdx = t350;

    // 0x14078c78a: mov rsi, r13
    rsi = v18574;

    // 0x14078c78d: xor rsi, rax
    rsi = t351;

    // 0x14078c790: imul rsi, rax
    rsi = t352;

    // 0x14078c794: mov rcx, rsi
    rcx = v19620;

    // 0x14078c797: shr rcx, 0x3c
    rcx = t353;

    // 0x14078c79b: mov r14, rsi
    r14 = v19620;

    // 0x14078c79e: shr r14, 0x20
    r14 = t354;

    // 0x14078c7a2: shr r14, cl
    r14 = t355;

    // 0x14078c7af: xor rcx, rdx
    rcx = t356;

    // 0x14078c7b2: xor r14, rsi
    r14 = t357;

    // 0x14078c7b5: imul r14, rax
    r14 = t358;

    // 0x14078c7b9: xor r14, rdi
    r14 = t359;

    // 0x14078c7c6: xor rdx, r14
    rdx = t360;

    // 0x14078c7c9: or rdx, rcx
    rdx = t361;

    // 0x14078c7d6: mov rsi, r13
    rsi = v18574;

    // 0x14078c7d9: xor rsi, rax
    rsi = t362;

    // 0x14078c7dc: imul rsi, rax
    rsi = t363;

    // 0x14078c7e0: mov rcx, rsi
    rcx = v19703;

    // 0x14078c7e3: shr rcx, 0x3c
    rcx = t364;

    // 0x14078c7e7: mov r14, rsi
    r14 = v19703;

    // 0x14078c7ea: shr r14, 0x20
    r14 = t365;

    // 0x14078c7ee: shr r14, cl
    r14 = t366;

    // 0x14078c7f1: xor r14, rsi
    r14 = t367;

    // 0x14078c7f4: imul r14, rax
    r14 = t368;

    // 0x14078c7f8: xor r14, rdi
    r14 = t369;

    // 0x14078c805: xor rcx, r14
    rcx = t370;

    // 0x14078c810: mov r15, qword ptr [rbp - 0x18]
    r15 = v17971;

    // 0x14078c81e: add rax, r11
    rax = v19094;

    // 0x14078c82b: sub rsi, rax
    rsi = t371;

    // 0x14078c83d: or rcx, rdx
    rcx = t372;

    // 0x14078c840: sete r12b
    r12 = t373;

    // 0x14078c84e: xor r13, rdx
    r13 = t374;

    // 0x14078c851: imul r13, rdx
    r13 = t375;

    // 0x14078c855: mov rcx, r13
    rcx = v19847;

    // 0x14078c858: shr rcx, 0x3c
    rcx = t376;

    // 0x14078c85c: mov r9, r13
    r9 = v19847;

    // 0x14078c85f: shr r9, 0x20
    r9 = t377;

    // 0x14078c863: shr r9, cl
    r9 = t378;

    // 0x14078c869: xor r9, r13
    r9 = t379;

    // 0x14078c86c: imul r9, rdx
    r9 = t380;

    // 0x14078c870: xor r9, rdi
    r9 = t381;

    // 0x14078c873: sub r9, r11
    r9 = t382;

    // 0x14078c876: sub r9, r10
    r9 = v19901;

    // 0x14078c879: sub r9, r8
    r9 = v19909;

    // 0x14078c87c: sub r9, rsi
    r9 = v19917;

    // 0x14078c889: add rcx, r9
    rcx = t383;

    // 0x14078c88c: add rax, qword ptr [rbp - 0x48]
    rax = t384;

    // 0x14078c890: add rax, rsi
    rax = v19943;

    // 0x14078c89d: add rdx, rax
    rdx = t385;

    // 0x14078c8a4: add rdx, rcx
    rdx = v19961;

    // 0x14078c8a7: mov r11, rdx
    r11 = v19973;

    // 0x14078c8b8: mov r15, qword ptr [rbp - 0x50]
    r15 = v17839;

    // 0x14078c8bf: mov r8, qword ptr [rbp - 0x40]
    r8 = v17811;

    // 0x14078c8c7: mov r9, qword ptr [rbp - 0x68]
    r9 = v18535;

    // 0x14078c8cb: sub r9, rcx
    r9 = t386;

    // 0x14078c8ce: mov r10, qword ptr [rbp - 0x60]
    r10 = v18480;

    // 0x14078c8d2: mov rsi, r10
    rsi = v20019;

    // 0x14078c8d5: sub rsi, rcx
    rsi = t387;

    // 0x14078c8e2: add r9, rcx
    r9 = t388;

    // 0x14078c8e5: mov dl, byte ptr [rbp - 3]
    rdx = t389;

    // 0x14078c8e8: mov r13b, byte ptr [rbp - 1]
    r13 = t390;

    // 0x14078c8ec: or dl, r13b
    rdx = t391;

    // 0x14078c8f5: or rdx, rbx
    rdx = v20054;

    // 0x14078c8f8: mov rdi, rdx
    rdi = v20061;

    // 0x14078c8fb: imul rdi, r9
    rdi = v20033;

    // 0x14078c8ff: sub rsi, rdi
    rsi = t392;

    // 0x14078c902: add rsi, rcx
    rsi = t393;

    // 0x14078c912: sub r9, rdi
    r9 = t394;

    // 0x14078c915: add rdi, r14
    rdi = t395;

    // 0x14078c918: add rdi, r8
    rdi = t396;

    // 0x14078c920: mov rax, r9
    rax = v20100;

    // 0x14078c923: sub rax, rsi
    rax = v20128;

    // 0x14078c926: add rdi, rsi
    rdi = v20116;

    // 0x14078c92d: add rdi, rax
    rdi = v20138;

    // 0x14078c930: mov rax, qword ptr [rbp - 0x30]
    rax = v17706;

    // 0x14078c95b: mov ebx, r13d
    rbx = t397;

    // 0x14078c95e: or bl, byte ptr [rbp - 4]
    rbx = t398;

    // 0x14078c961: mov r13, qword ptr [rbp - 0x80]
    r13 = v18548;

    // 0x14078c965: mov rcx, r10
    rcx = v20019;

    // 0x14078c968: sub r13, r10
    r13 = t399;

    // 0x14078c972: mov rbx, rdx
    rbx = v20061;

    // 0x14078c97d: or r9, qword ptr [rbp - 0x20]
    r9 = v20245;

    // 0x14078c981: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18561;

    // 0x14078c9ad: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17811;

    // 0x14078c9b1: lea rsi, [rdx + r10]
    rsi = v20281;

    // 0x14078c9b8: add r14, r8
    r14 = v20285;

    // 0x14078c9c0: sub r8, r14
    r8 = v20277;

    // 0x14078c9c3: add rsi, r8
    rsi = v20283;

    // 0x14078c9c9: sub rdi, rcx
    rdi = t400;

    // 0x14078c9cc: mov rax, r13
    rax = v20224;

    // 0x14078c9cf: imul rbx, r13
    rbx = v20224;

    // 0x14078c9d3: lea r13, [rbx + rcx]
    r13 = t401;

    // 0x14078c9d7: add rdi, rdx
    rdi = t402;

    // 0x14078c9da: sub rdi, rbx
    rdi = t403;

    // 0x14078c9e0: mov r11, qword ptr [rbp - 0x10]
    r11 = v19805;

    // 0x14078c9e8: add r13, rdi
    r13 = v20343;

    // 0x14078c9eb: sub rax, rdi
    rax = v20361;

    // 0x14078c9ee: mov rbx, r12
    rbx = v19876;

    // 0x14078c9f5: add rax, r13
    rax = v20375;

    // 0x14078c9f8: mov r12, qword ptr [rbp - 0x30]
    r12 = v17706;

    // 0x14078ca01: mov r13, qword ptr [rbp - 0x38]
    r13 = v18561;

    // 0x14078ca05: mov rdi, r13
    rdi = v20418;

    // 0x14078ca24: add r9, rdi
    r9 = v20424;

    // 0x14078ca27: add r9, r14
    r9 = v20301;

    // 0x14078ca2e: add rdx, r10
    rdx = v20450;

    // 0x14078ca3e: mov rdx, r13
    rdx = v20418;

    // 0x14078ca4f: add rcx, r8
    rcx = v20464;

    // 0x14078ca52: add rdx, r8
    rdx = v20305;

    // 0x14078ca55: mov r13, qword ptr [rbp - 0x58]
    r13 = v19396;

    // 0x14078ca5d: add r9, rcx
    r9 = v20498;

    // 0x14078ca60: sub rsi, rcx
    rsi = v20321;

    // 0x14078ca63: sub rdx, rcx
    rdx = v20488;

    // 0x14078ca6a: add r9, rsi
    r9 = v20526;

    // 0x14078ca6d: sub rdx, rsi
    rdx = v20518;

    // 0x14078ca74: mov r14, rbx
    r14 = v20391;

    // 0x14078ca77: add rdx, r9
    rdx = v20530;

    // 0x14078ca7f: mov rdx, r11
    rdx = v20369;

    // 0x14078ca82: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19368;

    // 0x14078ca86: or rdx, rsi
    rdx = v20573;

    // 0x14078ca89: mov r9, qword ptr [rbp - 0x78]
    r9 = v18889;

    // 0x14078ca8d: or rdx, r9
    rdx = v20582;

    // 0x14078ca90: mov rcx, r9
    rcx = v20582;

    // 0x14078caab: add rdi, r9
    rdi = v20599;

    // 0x14078caae: mov r10, qword ptr [rbp - 0x20]
    r10 = v18935;

    // 0x14078cab6: sub r9, rdi
    r9 = v20595;

    // 0x14078cac3: add r8, r9
    r8 = v20623;

    // 0x14078cad8: sub r9, r8
    r9 = v20615;

    // 0x14078cadb: add rbx, r9
    rbx = v20637;

    // 0x14078cae2: sub r9, rbx
    r9 = v20643;

    // 0x14078caef: add rax, r9
    rax = v20671;

    // 0x14078caf6: sub r9, rax
    r9 = v20663;

    // 0x14078caf9: mov r11, r9
    r11 = v20685;

    // 0x14078cb06: add r9, r11
    r9 = v20695;

    // 0x14078cb09: or rdx, r10
    rdx = v20609;

    // 0x14078cb0c: mov r11, r10
    r11 = v20609;

    // 0x14078cb1a: or r14, r13
    r14 = v20496;

    // 0x14078cb1d: or r14, rdx
    r14 = v20705;

    // 0x14078cb20: mov rdx, qword ptr [rbp - 0x98]
    rdx = v18576;

    // 0x14078cb27: mov r10, qword ptr [rbp - 0x90]
    r10 = v18615;

    // 0x14078cb2e: sub rdx, r10
    rdx = v20746;

    // 0x14078cb35: add r14, r10
    r14 = v20748;

    // 0x14078cb40: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v18589;

    // 0x14078cb47: mov r10, qword ptr [rbp - 0xa0]
    r10 = v18602;

    // 0x14078cb4e: sub r10, rdx
    r10 = t404;

    // 0x14078cb51: imul r15, r10
    r15 = v20785;

    // 0x14078cb55: add r15, rdx
    r15 = t405;

    // 0x14078cb6a: add rdx, qword ptr [rbp - 0x88]
    rdx = t406;

    // 0x14078cb75: mov r10, qword ptr [rbp - 0x70]
    r10 = v19454;

    // 0x14078cb79: sub r10, rdx
    r10 = v20830;

    // 0x14078cb86: add rsi, r10
    rsi = t407;

    // 0x14078cb8d: add rdx, qword ptr [rbp - 0x48]
    rdx = v18522;

    // 0x14078cb9e: add r10, rsi
    r10 = v20864;

    // 0x14078cba9: add rcx, qword ptr [rbp - 0xb0]
    rcx = v17824;

    // 0x14078cbb0: add rcx, rdi
    rcx = v20891;

    // 0x14078cbb3: add rcx, r8
    rcx = v20899;

    // 0x14078cbb6: add rcx, rbx
    rcx = v20907;

    // 0x14078cbb9: add rcx, rax
    rcx = v20915;

    // 0x14078cbbc: add rcx, r9
    rcx = v20923;

    // 0x14078cbcc: add rax, qword ptr [rbp - 0x18]
    rax = t408;

    // 0x14078cbd7: pop rbp
    rbp = v16885;

    // 0x1403f35c6: mov rsp, r12
    rsp = v20405;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20150;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20397;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20552;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16038;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16051;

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
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v16275;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20762;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v16310;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16345;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20797;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f35d6: ret
    rsp = 0x7fff001ff0b0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14044d0cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400be314: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400be325: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14107e65a: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14107e6ec: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2933;

    // 0x14107e6fd: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v2810;

    // 0x14107e726: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2906;

    // 0x14107e73c: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3042;

    // 0x14107e786: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107e795: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3148;

    // 0x14107e7aa: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3165;

    // 0x14107e7b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc3507e3a4763e45;

    // 0x14107e7ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfc3507e3a4763e46;

    // 0x14107e7db: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t493;
    *(uint8_t*)0x7fff001fed9e = t494;
    *(uint8_t*)0x7fff001fed9d = t495;
    *(uint8_t*)0x7fff001fed9c = t496;
    *(uint8_t*)0x7fff001fed9b = t497;
    *(uint8_t*)0x7fff001fed9a = t498;
    *(uint8_t*)0x7fff001fed99 = t499;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14107e7f3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3220;

    // 0x14107e80c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3279;

    // 0x14107e813: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x1d;
    *(uint8_t*)0x7fff001fec8e = 0x23;
    *(uint8_t*)0x7fff001fec8d = 0x70;
    *(uint8_t*)0x7fff001fec8c = 0x27;
    *(uint8_t*)0x7fff001fec8b = 0x2e;
    *(uint8_t*)0x7fff001fec8a = 0xab;
    *(uint8_t*)0x7fff001fec89 = 0xa0;
    *(uint64_t*)0x7fff001fec88 = v3292;

    // 0x14107e827: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3313;

    // 0x14107e839: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t500;
    *(uint8_t*)0x7fff001fec7e = t501;
    *(uint8_t*)0x7fff001fec7d = t502;
    *(uint8_t*)0x7fff001fec7c = t503;
    *(uint8_t*)0x7fff001fec7b = t504;
    *(uint8_t*)0x7fff001fec7a = t505;
    *(uint8_t*)0x7fff001fec79 = t506;
    *(uint64_t*)0x7fff001fec78 = v3334;

    // 0x14107e844: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3353;

    // 0x14107e850: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t507;
    *(uint8_t*)0x7fff001fed46 = t508;
    *(uint8_t*)0x7fff001fed45 = t509;
    *(uint8_t*)0x7fff001fed44 = t510;
    *(uint8_t*)0x7fff001fed43 = t511;
    *(uint8_t*)0x7fff001fed42 = t512;
    *(uint8_t*)0x7fff001fed41 = t513;
    *(uint64_t*)0x7fff001fed40 = v3366;

    // 0x14107e85c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t514;
    *(uint8_t*)0x7fff001fed3e = t515;
    *(uint8_t*)0x7fff001fed3d = t516;
    *(uint8_t*)0x7fff001fed3c = t517;
    *(uint8_t*)0x7fff001fed3b = t518;
    *(uint8_t*)0x7fff001fed3a = t519;
    *(uint8_t*)0x7fff001fed39 = t520;
    *(uint64_t*)0x7fff001fed38 = v3379;

    // 0x14107e870: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t521;
    *(uint8_t*)0x7fff001fedae = t522;
    *(uint8_t*)0x7fff001fedad = t523;
    *(uint8_t*)0x7fff001fedac = t524;
    *(uint8_t*)0x7fff001fedab = t525;
    *(uint8_t*)0x7fff001fedaa = t526;
    *(uint8_t*)0x7fff001feda9 = t527;
    *(uint64_t*)0x7fff001feda8 = v3394;

    // 0x14107e87f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3407;

    // 0x14107e88e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t528;
    *(uint8_t*)0x7fff001fed2e = t529;
    *(uint8_t*)0x7fff001fed2d = t530;
    *(uint8_t*)0x7fff001fed2c = t531;
    *(uint8_t*)0x7fff001fed2b = t532;
    *(uint8_t*)0x7fff001fed2a = t533;
    *(uint8_t*)0x7fff001fed29 = t534;
    *(uint64_t*)0x7fff001fed28 = v3420;

    // 0x14107e89d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t535;
    *(uint8_t*)0x7fff001fed0e = t536;
    *(uint8_t*)0x7fff001fed0d = t537;
    *(uint8_t*)0x7fff001fed0c = t538;
    *(uint8_t*)0x7fff001fed0b = t539;
    *(uint8_t*)0x7fff001fed0a = t540;
    *(uint8_t*)0x7fff001fed09 = t541;
    *(uint64_t*)0x7fff001fed08 = v3433;

    // 0x14107e8b4: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t542;
    *(uint8_t*)0x7fff001fec86 = t543;
    *(uint8_t*)0x7fff001fec85 = t544;
    *(uint8_t*)0x7fff001fec84 = t545;
    *(uint8_t*)0x7fff001fec83 = t546;
    *(uint8_t*)0x7fff001fec82 = t547;
    *(uint8_t*)0x7fff001fec81 = t548;
    *(uint64_t*)0x7fff001fec80 = v3448;

    // 0x14107e8c6: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3465;

    // 0x14107e8db: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107e8f4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xae0ea28d8ba3ef63;

    // 0x14107e908: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xae0ea28d8ba3ef64;

    // 0x14107e90f: mov qword ptr [rdx + rsi], r8
    *(uint64_t*)0x7fff001fed88 = v3517;

    // 0x14107e91d: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3146;

    // 0x14107e93b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t549;
    *(uint8_t*)0x7fff001fed96 = t550;
    *(uint8_t*)0x7fff001fed95 = t551;
    *(uint8_t*)0x7fff001fed94 = t552;
    *(uint8_t*)0x7fff001fed93 = t553;
    *(uint8_t*)0x7fff001fed92 = t554;
    *(uint8_t*)0x7fff001fed91 = t555;
    *(uint64_t*)0x7fff001fed90 = v3446;

    // 0x14107e945: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t556;
    *(uint8_t*)0x7fff001fee06 = t557;
    *(uint8_t*)0x7fff001fee05 = t558;
    *(uint8_t*)0x7fff001fee04 = t559;
    *(uint8_t*)0x7fff001fee03 = t560;
    *(uint8_t*)0x7fff001fee02 = t561;
    *(uint8_t*)0x7fff001fee01 = t562;
    *(uint64_t*)0x7fff001fee00 = v3612;

    // 0x14107e977: mov qword ptr [rbp - 0x188], r10
    *(uint64_t*)0x7fff001feca8 = v3392;

    // 0x14107e987: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x14107e9bd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3800;

    // 0x14107e9fe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3555;

    // 0x14107ea3e: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t563;
    *(uint8_t*)0x7fff001fec96 = t564;
    *(uint8_t*)0x7fff001fec95 = t565;
    *(uint8_t*)0x7fff001fec94 = t566;
    *(uint8_t*)0x7fff001fec93 = t567;
    *(uint8_t*)0x7fff001fec92 = t568;
    *(uint8_t*)0x7fff001fec91 = t569;
    *(uint64_t*)0x7fff001fec90 = v3939;

    // 0x14107ea5f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t574;
    *(uint8_t*)0x7fff001fed62 = t575;
    *(uint8_t*)0x7fff001fed61 = t576;
    *(uint64_t*)0x7fff001fed60 = v3989;

    // 0x14107ea6d: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t577;
    *(uint8_t*)0x7fff001fec9e = t578;
    *(uint8_t*)0x7fff001fec9d = t579;
    *(uint8_t*)0x7fff001fec9c = t580;
    *(uint8_t*)0x7fff001fec9b = t581;
    *(uint8_t*)0x7fff001fec9a = t582;
    *(uint8_t*)0x7fff001fec99 = t583;
    *(uint64_t*)0x7fff001fec98 = v4009;

    // 0x14107ea74: cmp rax, r15
    *(bytes<0>*)<sym> = v3989;

    // 0x14107ea77: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14107ea7e: adc r14d, 0
    *(bytes<0>*)<sym> = t584;

    // 0x14107ea82: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t585;
    *(uint8_t*)0x7fff001fed76 = t586;
    *(uint8_t*)0x7fff001fed75 = t587;
    *(uint8_t*)0x7fff001fed74 = t588;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v4047;

    // 0x14107eaa8: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3957;

    // 0x14107eac0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4134;

    // 0x14107ead5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4151;

    // 0x14107eae1: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v3980;

    // 0x14107eae8: cmp r15, r10
    *(bytes<0>*)<sym> = v3980;

    // 0x14107eafd: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4221;

    // 0x14107eb16: cmp rax, 0xa
    *(bytes<0>*)<sym> = t592;

    // 0x14107eb1c: adc ecx, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x14107eb41: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t594;
    *(uint8_t*)0x7fff001fedde = t595;
    *(uint8_t*)0x7fff001feddd = t596;
    *(uint8_t*)0x7fff001feddc = t597;
    *(uint8_t*)0x7fff001feddb = t598;
    *(uint8_t*)0x7fff001fedda = t599;
    *(uint8_t*)0x7fff001fedd9 = t600;
    *(uint64_t*)0x7fff001fedd8 = v4320;

    // 0x14107eb56: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4349;

    // 0x14107eb61: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4369;

    // 0x14107eb75: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4398;

    // 0x14107eb89: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14107eb97: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v4447;

    // 0x14107ebba: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v4419;

    // 0x14107ebc8: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v4132;

    // 0x14107ebde: mov qword ptr [rbp - 0x178], r15
    *(uint64_t*)0x7fff001fecb8 = v4421;

    // 0x14107ebea: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ebf3: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec31: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec3c: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec4d: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ec5a: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecbc: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107eccf: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecf5: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ecfc: test di, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ed08: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107ed0f: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107edb6: mov qword ptr [rbp - 0x160], r9
    *(uint64_t*)0x7fff001fecd0 = v5197;

    // 0x14107eddf: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5253;

    // 0x14107ee31: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdbcddc0fce6e6784;

    // 0x14107ee4f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5456;

    // 0x14107ee78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5448;

    // 0x14107eeac: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fede0 = v5543;

    // 0x14107ef2c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5677;

    // 0x14107ef7a: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v5790;

    // 0x14107efa1: cmp rax, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t601;

    // 0x14107efb5: adc edx, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x14107efec: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t603;
    *(uint8_t*)0x7fff001fed6e = t604;
    *(uint8_t*)0x7fff001fed6d = t605;
    *(uint8_t*)0x7fff001fed6c = t606;
    *(uint8_t*)0x7fff001fed6b = t607;
    *(uint8_t*)0x7fff001fed6a = t608;
    *(uint8_t*)0x7fff001fed69 = t609;
    *(uint64_t*)0x7fff001fed68 = v5873;

    // 0x14107f01d: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t610;
    *(uint8_t*)0x7fff001fed86 = t611;
    *(uint8_t*)0x7fff001fed85 = t612;
    *(uint8_t*)0x7fff001fed84 = t613;
    *(uint8_t*)0x7fff001fed83 = t614;
    *(uint8_t*)0x7fff001fed82 = t615;
    *(uint8_t*)0x7fff001fed81 = t616;
    *(uint64_t*)0x7fff001fed80 = v5979;

    // 0x14107f04a: mov word ptr [rsi + rdx], r15w
    *(uint16_t*)0x7fff001fed88 = 0x1;

    // 0x14107f064: cmp rax, 0x10
    *(bytes<0>*)<sym> = t617;

    // 0x14107f06b: adc esi, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x14107f09d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6143;

    // 0x14107f0ab: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v6158;

    // 0x14107f0b8: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x14107f0c9: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fed88 = v6215;

    // 0x14107f13d: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed88 = v6343;

    // 0x14107f1e6: mov dword ptr [r9 + rsi], eax
    *(uint32_t*)0x7fff001fede0 = 0x42b48d89;

    // 0x14107f373: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v6973;

    // 0x14107f3cc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x507731f23ed1ca07;

    // 0x14107f407: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7140;

    // 0x14107f416: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7169;

    // 0x14107f4a4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7334;

    // 0x14107f4e7: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v7414;

    // 0x14107f4fb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7438;

    // 0x14107f55d: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v7557;

    // 0x14107f590: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7617;

    // 0x14107f620: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v7792;

    // 0x14107f666: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v7872;

    // 0x14107f692: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7927;

    // 0x14107f76f: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8207;

    // 0x14107f777: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8085;

    // 0x14107f7bb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8316;

    // 0x14107f7fb: and r9d, 0x3e14d80
    *(bytes<0>*)<sym> = t619;

    // 0x14107f807: cmp rax, rsi
    *(bytes<0>*)<sym> = t620;

    // 0x14107f80e: or edi, r9d
    *(bytes<0>*)<sym> = t621;

    // 0x14107f811: cmp rsi, rcx
    *(bytes<0>*)<sym> = t622;

    // 0x14107f814: adc edx, 0
    *(bytes<0>*)<sym> = t623;

    // 0x14107f817: sub edx, edi
    *(bytes<0>*)<sym> = t624;

    // 0x14107f819: add edx, 0x3f0a6c0
    *(bytes<0>*)<sym> = t625;

    // 0x14107f831: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v8486;

    // 0x14107f877: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8314;

    // 0x14107f888: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t626;
    *(uint8_t*)0x7fff001fed46 = t627;
    *(uint8_t*)0x7fff001fed45 = t628;
    *(uint8_t*)0x7fff001fed44 = t629;
    *(uint8_t*)0x7fff001fed43 = t630;
    *(uint8_t*)0x7fff001fed42 = t631;
    *(uint8_t*)0x7fff001fed41 = t632;
    *(uint64_t*)0x7fff001fed40 = v8613;

    // 0x14107f8ce: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t633;
    *(uint8_t*)0x7fff001fed3e = t634;
    *(uint8_t*)0x7fff001fed3d = t635;
    *(uint8_t*)0x7fff001fed3c = t636;
    *(uint8_t*)0x7fff001fed3b = t637;
    *(uint8_t*)0x7fff001fed3a = t638;
    *(uint8_t*)0x7fff001fed39 = t639;
    *(uint64_t*)0x7fff001fed38 = v8710;

    // 0x14107f943: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v8836;

    // 0x14107f96e: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v8611;

    // 0x14107f97c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8924;

    // 0x14107f9b0: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v8986;

    // 0x14107fa27: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa31: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa5a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fa6d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fad6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t640;
    *(uint8_t*)0x7fff001fed2e = t641;
    *(uint8_t*)0x7fff001fed2d = t642;
    *(uint8_t*)0x7fff001fed2c = t643;
    *(uint8_t*)0x7fff001fed2b = t644;
    *(uint8_t*)0x7fff001fed2a = t645;
    *(uint8_t*)0x7fff001fed29 = t646;
    *(uint64_t*)0x7fff001fed28 = v9363;

    // 0x14107faf1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9384;

    // 0x14107fb8c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14107fb94: cmp r12, r14
    *(bytes<0>*)<sym> = t647;

    // 0x14107fb9a: cmp rdx, qword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t648;

    // 0x14107fbb1: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v9628;

    // 0x14107fbbc: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v9641;

    // 0x14107fbc8: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v9654;

    // 0x14107fbd4: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v9667;

    // 0x14107fbd9: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t663;
    *(uint8_t*)0x7fff001fee96 = t664;
    *(uint8_t*)0x7fff001fee95 = t665;
    *(uint8_t*)0x7fff001fee94 = t666;
    *(uint8_t*)0x7fff001fee93 = t667;
    *(uint8_t*)0x7fff001fee92 = t668;
    *(uint8_t*)0x7fff001fee91 = t669;
    *(uint64_t*)0x7fff001fee90 = v8946;

    // 0x14107fbe5: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v9691;

    // 0x14107fbed: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9337;

    // 0x14107fbfc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t670;
    *(uint8_t*)0x7fff001fef3e = t671;
    *(uint8_t*)0x7fff001fef3d = t672;
    *(uint8_t*)0x7fff001fef3c = t673;
    *(uint8_t*)0x7fff001fef3b = t674;
    *(uint8_t*)0x7fff001fef3a = t675;
    *(uint8_t*)0x7fff001fef39 = t676;
    *(uint64_t*)0x7fff001fef38 = v9715;

    // 0x14107fc08: adc edx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t677;

    // 0x14107fc0e: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t678;
    *(uint8_t*)0x7fff001fef46 = t679;
    *(uint8_t*)0x7fff001fef45 = t680;
    *(uint8_t*)0x7fff001fef44 = t681;
    *(uint8_t*)0x7fff001fef43 = t682;
    *(uint8_t*)0x7fff001fef42 = t683;
    *(uint8_t*)0x7fff001fef41 = t684;
    *(uint64_t*)0x7fff001fef40 = v9535;

    // 0x14107fc1c: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t685;

    // 0x14107fc20: adc edx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x14107fc44: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t687;
    *(uint8_t*)0x7fff001fedee = t688;
    *(uint8_t*)0x7fff001feded = t689;
    *(uint8_t*)0x7fff001fedec = t690;
    *(uint8_t*)0x7fff001fedeb = t691;
    *(uint8_t*)0x7fff001fedea = t692;
    *(uint8_t*)0x7fff001fede9 = t693;
    *(uint64_t*)0x7fff001fede8 = v9816;

    // 0x14107fd34: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t694;
    *(uint8_t*)0x7fff001fef96 = t695;
    *(uint8_t*)0x7fff001fef95 = t696;
    *(uint8_t*)0x7fff001fef94 = t697;
    *(uint8_t*)0x7fff001fef93 = t698;
    *(uint8_t*)0x7fff001fef92 = t699;
    *(uint8_t*)0x7fff001fef91 = t700;
    *(uint64_t*)0x7fff001fef90 = v10054;

    // 0x14107fd5e: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t701;
    *(uint8_t*)0x7fff001fef9e = t702;
    *(uint8_t*)0x7fff001fef9d = t703;
    *(uint8_t*)0x7fff001fef9c = t704;
    *(uint8_t*)0x7fff001fef9b = t705;
    *(uint8_t*)0x7fff001fef9a = t706;
    *(uint8_t*)0x7fff001fef99 = t707;
    *(uint64_t*)0x7fff001fef98 = v10101;

    // 0x14107fd8c: mov qword ptr [r14 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t708;
    *(uint8_t*)0x7fff001fefb6 = t709;
    *(uint8_t*)0x7fff001fefb5 = t710;
    *(uint8_t*)0x7fff001fefb4 = t711;
    *(uint8_t*)0x7fff001fefb3 = t712;
    *(uint8_t*)0x7fff001fefb2 = t713;
    *(uint8_t*)0x7fff001fefb1 = t714;
    *(uint64_t*)0x7fff001fefb0 = v10174;

    // 0x14107fdf9: mov qword ptr [r14 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v10291;

    // 0x14217e869: push rbp
    *(uint8_t*)0x7fff001fee37 = t715;
    *(uint8_t*)0x7fff001fee36 = t716;
    *(uint8_t*)0x7fff001fee35 = t717;
    *(uint8_t*)0x7fff001fee34 = t718;
    *(uint8_t*)0x7fff001fee33 = t719;
    *(uint8_t*)0x7fff001fee32 = t720;
    *(uint8_t*)0x7fff001fee31 = t721;
    *(uint64_t*)0x7fff001fee30 = v10422;

    // 0x14217e89e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1ba23cb390304d64;

    // 0x14217e8af: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xb1ed2c4cb14e3a0f;

    // 0x14217e8c5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xb1ed2c4cb14e3a10;

    // 0x14217e8db: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x54864209c556df20;

    // 0x14217e8e1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10538;

    // 0x14217e8f1: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x54864209c556df1f;

    // 0x14217e90d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf0;
    *(uint8_t*)0x7fff001fedee = 0xdf;
    *(uint8_t*)0x7fff001feded = 0xe9;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x6e;
    *(uint8_t*)0x7fff001fedea = 0xec;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v10568;

    // 0x14217e93c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x18;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x5c;
    *(uint8_t*)0x7fff001fed4b = 0x70;
    *(uint8_t*)0x7fff001fed4a = 0x97;
    *(uint8_t*)0x7fff001fed49 = 0xad;
    *(uint64_t*)0x7fff001fed48 = v10641;

    // 0x14217e948: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t722;
    *(uint8_t*)0x7fff001fed96 = t723;
    *(uint8_t*)0x7fff001fed95 = t724;
    *(uint8_t*)0x7fff001fed94 = t725;
    *(uint8_t*)0x7fff001fed93 = t726;
    *(uint8_t*)0x7fff001fed92 = t727;
    *(uint8_t*)0x7fff001fed91 = t728;
    *(uint64_t*)0x7fff001fed90 = v10654;

    // 0x14217e954: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t729;
    *(uint8_t*)0x7fff001fecde = t730;
    *(uint8_t*)0x7fff001fecdd = t731;
    *(uint8_t*)0x7fff001fecdc = t732;
    *(uint8_t*)0x7fff001fecdb = t733;
    *(uint8_t*)0x7fff001fecda = t734;
    *(uint8_t*)0x7fff001fecd9 = t735;
    *(uint64_t*)0x7fff001fecd8 = v10667;

    // 0x14217e965: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t736;
    *(uint8_t*)0x7fff001fecee = t737;
    *(uint8_t*)0x7fff001feced = t738;
    *(uint8_t*)0x7fff001fecec = t739;
    *(uint8_t*)0x7fff001feceb = t740;
    *(uint8_t*)0x7fff001fecea = t741;
    *(uint8_t*)0x7fff001fece9 = t742;
    *(uint64_t*)0x7fff001fece8 = v10682;

    // 0x14217e974: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t743;
    *(uint8_t*)0x7fff001fecce = t744;
    *(uint8_t*)0x7fff001feccd = t745;
    *(uint8_t*)0x7fff001feccc = t746;
    *(uint8_t*)0x7fff001feccb = t747;
    *(uint8_t*)0x7fff001fecca = t748;
    *(uint8_t*)0x7fff001fecc9 = t749;
    *(uint64_t*)0x7fff001fecc8 = v10695;

    // 0x14217e983: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xdc;
    *(uint8_t*)0x7fff001fede6 = 0x6c;
    *(uint8_t*)0x7fff001fede5 = 0x26;
    *(uint8_t*)0x7fff001fede4 = 0x23;
    *(uint8_t*)0x7fff001fede3 = 0xbd;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0x70;
    *(uint64_t*)0x7fff001fede0 = v10708;

    // 0x14217e98f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v10721;

    // 0x14217e99e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10734;

    // 0x14217e9ad: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t750;
    *(uint8_t*)0x7fff001fecbe = t751;
    *(uint8_t*)0x7fff001fecbd = t752;
    *(uint8_t*)0x7fff001fecbc = t753;
    *(uint8_t*)0x7fff001fecbb = t754;
    *(uint8_t*)0x7fff001fecba = t755;
    *(uint8_t*)0x7fff001fecb9 = t756;
    *(uint64_t*)0x7fff001fecb8 = v10747;

    // 0x14217e9bc: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t757;
    *(uint8_t*)0x7fff001fecb6 = t758;
    *(uint8_t*)0x7fff001fecb5 = t759;
    *(uint8_t*)0x7fff001fecb4 = t760;
    *(uint8_t*)0x7fff001fecb3 = t761;
    *(uint8_t*)0x7fff001fecb2 = t762;
    *(uint8_t*)0x7fff001fecb1 = t763;
    *(uint64_t*)0x7fff001fecb0 = v10760;

    // 0x14217e9cb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t764;
    *(uint8_t*)0x7fff001fed86 = t765;
    *(uint8_t*)0x7fff001fed85 = t766;
    *(uint8_t*)0x7fff001fed84 = t767;
    *(uint8_t*)0x7fff001fed83 = t768;
    *(uint8_t*)0x7fff001fed82 = t769;
    *(uint8_t*)0x7fff001fed81 = t770;
    *(uint64_t*)0x7fff001fed80 = v10773;

    // 0x14217e9da: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t771;
    *(uint8_t*)0x7fff001fed56 = t772;
    *(uint8_t*)0x7fff001fed55 = t773;
    *(uint8_t*)0x7fff001fed54 = t774;
    *(uint8_t*)0x7fff001fed53 = t775;
    *(uint8_t*)0x7fff001fed52 = t776;
    *(uint8_t*)0x7fff001fed51 = t777;
    *(uint64_t*)0x7fff001fed50 = v10786;

    // 0x14217e9e9: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t778;
    *(uint8_t*)0x7fff001fecae = t779;
    *(uint8_t*)0x7fff001fecad = t780;
    *(uint8_t*)0x7fff001fecac = t781;
    *(uint8_t*)0x7fff001fecab = t782;
    *(uint8_t*)0x7fff001fecaa = t783;
    *(uint8_t*)0x7fff001feca9 = t784;
    *(uint64_t*)0x7fff001feca8 = v10799;

    // 0x14217ea0a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10579;

    // 0x14217ea28: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10871;

    // 0x14217ea4e: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v10680;

    // 0x14217ea55: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v10484;

    // 0x14217eaaa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11058;

    // 0x14217eab5: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v10412;

    // 0x14217ead6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11111;

    // 0x14217eaf5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10942;

    // 0x14217eaff: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10812;

    // 0x14217eb0c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v11158;

    // 0x14217eb16: mov dword ptr [rbp - 0xb4], edi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x14217eb23: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11219;

    // 0x14217eb34: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14217eb4a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb4d: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14217eb53: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb81: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb86: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ec3e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v11562;

    // 0x14217ec90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ec9d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11739;

    // 0x14217eca9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11759;

    // 0x14217ecf8: cmp r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ed94: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v11885;

    // 0x14217edba: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v12003;

    // 0x14217ee0c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ee19: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12189;

    // 0x14217ee4c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v12251;

    // 0x14217ef45: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001ff060 = v12531;

    // 0x14217efb8: mov word ptr [r8 + rax], di
    *(uint16_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f006: mov dword ptr [r10 + r8], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f162: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13111;

    // 0x14217f18b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v13168;

    // 0x14217f19a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x41;
    *(uint8_t*)0x7fff001fedce = 0x4d;
    *(uint8_t*)0x7fff001fedcd = 0x41;
    *(uint8_t*)0x7fff001fedcc = 0x48;
    *(uint8_t*)0x7fff001fedcb = 0xe4;
    *(uint8_t*)0x7fff001fedca = 0x76;
    *(uint8_t*)0x7fff001fedc9 = 0x79;
    *(uint64_t*)0x7fff001fedc8 = v13198;

    // 0x14217f2a3: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13493;

    // 0x14217f2b3: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13510;

    // 0x14217f2c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13527;

    // 0x14217f2d1: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v13546;

    // 0x14217f2ed: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v13572;

    // 0x14217f2fe: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xb0;
    *(uint8_t*)0x7fff001fed16 = 0xb8;
    *(uint8_t*)0x7fff001fed15 = 0x18;
    *(uint8_t*)0x7fff001fed14 = 0xd4;
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0x47;
    *(uint8_t*)0x7fff001fed11 = 0x75;
    *(uint64_t*)0x7fff001fed10 = v13593;

    // 0x14217f30c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xb0;
    *(uint8_t*)0x7fff001fed0e = 0xb8;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0xd4;
    *(uint8_t*)0x7fff001fed0b = 0x92;
    *(uint8_t*)0x7fff001fed0a = 0x47;
    *(uint8_t*)0x7fff001fed09 = 0x75;
    *(uint64_t*)0x7fff001fed08 = v13614;

    // 0x14217f31b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13635;

    // 0x14217f327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13652;

    // 0x14217f347: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13693;

    // 0x14217f3e2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0xc1;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0x79;
    *(uint8_t*)0x7fff001fed1b = 0x97;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0xb8;
    *(uint64_t*)0x7fff001fed18 = v13866;

    // 0x14217f400: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x64;
    *(uint8_t*)0x7fff001fed26 = 0x76;
    *(uint8_t*)0x7fff001fed25 = 0x84;
    *(uint8_t*)0x7fff001fed24 = 0xa4;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xdc;
    *(uint8_t*)0x7fff001fed21 = 0x2b;
    *(uint64_t*)0x7fff001fed20 = v13906;

    // 0x14217f418: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13934;

    // 0x14217f47b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe0;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0x4d;
    *(uint8_t*)0x7fff001fed2b = 0xbd;
    *(uint8_t*)0x7fff001fed2a = 0x5e;
    *(uint8_t*)0x7fff001fed29 = 0xdb;
    *(uint64_t*)0x7fff001fed28 = v14048;

    // 0x14217f494: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v14072;

    // 0x14217f5e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14470;

    // 0x14217f602: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14505;

    // 0x14217f63a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x82;
    *(uint8_t*)0x7fff001fedae = 0x38;
    *(uint8_t*)0x7fff001fedad = 0xe8;
    *(uint8_t*)0x7fff001fedac = 0x64;
    *(uint8_t*)0x7fff001fedab = 0x58;
    *(uint8_t*)0x7fff001fedaa = 0xb4;
    *(uint8_t*)0x7fff001feda9 = 0x4d;
    *(uint64_t*)0x7fff001feda8 = v14576;

    // 0x14217f742: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14624;

    // 0x14217f777: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7fcf7755c5caac3;

    // 0x14217f7b6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xe;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0xcc;
    *(uint8_t*)0x7fff001fedfb = 0x5;
    *(uint8_t*)0x7fff001fedfa = 0xc;
    *(uint8_t*)0x7fff001fedf9 = 0x27;
    *(uint64_t*)0x7fff001fedf8 = v15018;

    // 0x14217f7f1: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15000;

    // 0x14217f7f8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x27;
    *(uint8_t*)0x7fff001fee06 = 0x60;
    *(uint8_t*)0x7fff001fee05 = 0x83;
    *(uint8_t*)0x7fff001fee04 = 0xe8;
    *(uint8_t*)0x7fff001fee03 = 0xb1;
    *(uint8_t*)0x7fff001fee02 = 0xe2;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v15121;

    // 0x14217f876: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15264;

    // 0x14217f87d: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t785;
    *(uint8_t*)0x7fff001fed96 = t786;
    *(uint8_t*)0x7fff001fed95 = t787;
    *(uint8_t*)0x7fff001fed94 = t788;
    *(uint8_t*)0x7fff001fed93 = t789;
    *(uint8_t*)0x7fff001fed92 = t790;
    *(uint8_t*)0x7fff001fed91 = t791;
    *(uint64_t*)0x7fff001fed90 = v15290;

    // 0x14217f8a9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15203;

    // 0x14217f92e: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15271;

    // 0x14217f94b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15558;

    // 0x14217f964: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t792;
    *(uint8_t*)0x7fff001fee2e = t793;
    *(uint8_t*)0x7fff001fee2d = t794;
    *(uint8_t*)0x7fff001fee2c = t795;
    *(uint8_t*)0x7fff001fee2b = t796;
    *(uint8_t*)0x7fff001fee2a = t797;
    *(uint8_t*)0x7fff001fee29 = t798;
    *(uint64_t*)0x7fff001fee28 = v15587;

    // 0x14217f97d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t799;
    *(uint8_t*)0x7fff001fee0e = t800;
    *(uint8_t*)0x7fff001fee0d = t801;
    *(uint8_t*)0x7fff001fee0c = t802;
    *(uint8_t*)0x7fff001fee0b = t803;
    *(uint8_t*)0x7fff001fee0a = t804;
    *(uint8_t*)0x7fff001fee09 = t805;
    *(uint64_t*)0x7fff001fee08 = v15622;

    // 0x14217f98d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v15647;

    // 0x14217f9b7: cmp rdi, rax
    *(bytes<0>*)<sym> = v15670;

    // 0x14217f9bd: cmp rax, rdx
    *(bytes<0>*)<sym> = v15672;

    // 0x14217fa12: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa23: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa2b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15873;

    // 0x14217fa46: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa4e: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa5a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa73: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v15990;

    // 0x14217fa7d: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t806;
    *(uint8_t*)0x7fff001fee4e = t807;
    *(uint8_t*)0x7fff001fee4d = t808;
    *(uint8_t*)0x7fff001fee4c = t809;
    *(uint8_t*)0x7fff001fee4b = t810;
    *(uint8_t*)0x7fff001fee4a = t811;
    *(uint8_t*)0x7fff001fee49 = t812;
    *(uint64_t*)0x7fff001fee48 = v16003;

    // 0x14217fa81: mov qword ptr [rdx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t813;
    *(uint8_t*)0x7fff001fee76 = t814;
    *(uint8_t*)0x7fff001fee75 = t815;
    *(uint8_t*)0x7fff001fee74 = t816;
    *(uint8_t*)0x7fff001fee73 = t817;
    *(uint8_t*)0x7fff001fee72 = t818;
    *(uint8_t*)0x7fff001fee71 = t819;
    *(uint64_t*)0x7fff001fee70 = v15428;

    // 0x14217fa85: mov qword ptr [rdx + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v15546;

    // 0x14217fa8d: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t820;
    *(uint8_t*)0x7fff001fee96 = t821;
    *(uint8_t*)0x7fff001fee95 = t822;
    *(uint8_t*)0x7fff001fee94 = t823;
    *(uint8_t*)0x7fff001fee93 = t824;
    *(uint8_t*)0x7fff001fee92 = t825;
    *(uint8_t*)0x7fff001fee91 = t826;
    *(uint64_t*)0x7fff001fee90 = v16038;

    // 0x14217fa95: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t827;
    *(uint8_t*)0x7fff001feece = t828;
    *(uint8_t*)0x7fff001feecd = t829;
    *(uint8_t*)0x7fff001feecc = t830;
    *(uint8_t*)0x7fff001feecb = t831;
    *(uint8_t*)0x7fff001feeca = t832;
    *(uint8_t*)0x7fff001feec9 = t833;
    *(uint64_t*)0x7fff001feec8 = v16051;

    // 0x14217faa0: mov qword ptr [rdx + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v16064;

    // 0x14217faaf: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fb21: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v16240;

    // 0x14217fb41: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t834;
    *(uint8_t*)0x7fff001fef3e = t835;
    *(uint8_t*)0x7fff001fef3d = t836;
    *(uint8_t*)0x7fff001fef3c = t837;
    *(uint8_t*)0x7fff001fef3b = t838;
    *(uint8_t*)0x7fff001fef3a = t839;
    *(uint8_t*)0x7fff001fef39 = t840;
    *(uint64_t*)0x7fff001fef38 = v16275;

    // 0x14217fb61: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t841;
    *(uint8_t*)0x7fff001fef66 = t842;
    *(uint8_t*)0x7fff001fef65 = t843;
    *(uint8_t*)0x7fff001fef64 = t844;
    *(uint8_t*)0x7fff001fef63 = t845;
    *(uint8_t*)0x7fff001fef62 = t846;
    *(uint8_t*)0x7fff001fef61 = t847;
    *(uint64_t*)0x7fff001fef60 = v16310;

    // 0x14217fb81: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t848;
    *(uint8_t*)0x7fff001fef96 = t849;
    *(uint8_t*)0x7fff001fef95 = t850;
    *(uint8_t*)0x7fff001fef94 = t851;
    *(uint8_t*)0x7fff001fef93 = t852;
    *(uint8_t*)0x7fff001fef92 = t853;
    *(uint8_t*)0x7fff001fef91 = t854;
    *(uint64_t*)0x7fff001fef90 = v16345;

    // 0x14217fba1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t855;
    *(uint8_t*)0x7fff001fef9e = t856;
    *(uint8_t*)0x7fff001fef9d = t857;
    *(uint8_t*)0x7fff001fef9c = t858;
    *(uint8_t*)0x7fff001fef9b = t859;
    *(uint8_t*)0x7fff001fef9a = t860;
    *(uint8_t*)0x7fff001fef99 = t861;
    *(uint64_t*)0x7fff001fef98 = v16380;

    // 0x14217fc02: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v16494;

    // 0x14217fc63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16607;

    // 0x14217fc86: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v16637;

    // 0x14217fcbb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v16690;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v16889;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2644;
    *(uint8_t*)0x7fff001ff066 = v2645;
    *(uint8_t*)0x7fff001ff065 = v2646;
    *(uint8_t*)0x7fff001ff064 = v2647;
    *(uint8_t*)0x7fff001ff063 = v2648;
    *(uint8_t*)0x7fff001ff062 = v2649;
    *(uint8_t*)0x7fff001ff061 = v2650;
    *(uint8_t*)0x7fff001ff05f = v16503;
    *(uint8_t*)0x7fff001ff05e = v16504;
    *(uint8_t*)0x7fff001ff05d = v16505;
    *(uint8_t*)0x7fff001ff05c = v16506;
    *(uint8_t*)0x7fff001ff05b = v16507;
    *(uint8_t*)0x7fff001ff05a = v16508;
    *(uint8_t*)0x7fff001ff059 = v16509;
    *(uint128_t*)0x7fff001ff058 = v16975;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v16389;
    *(uint8_t*)0x7fff001ff046 = v16390;
    *(uint8_t*)0x7fff001ff045 = v16391;
    *(uint8_t*)0x7fff001ff044 = v16392;
    *(uint8_t*)0x7fff001ff043 = v16393;
    *(uint8_t*)0x7fff001ff042 = v16394;
    *(uint8_t*)0x7fff001ff041 = v16395;
    *(uint8_t*)0x7fff001ff040 = v16396;
    *(uint8_t*)0x7fff001ff03f = v16354;
    *(uint8_t*)0x7fff001ff03e = v16355;
    *(uint8_t*)0x7fff001ff03d = v16356;
    *(uint8_t*)0x7fff001ff03c = v16357;
    *(uint8_t*)0x7fff001ff03b = v16358;
    *(uint8_t*)0x7fff001ff03a = v16359;
    *(uint8_t*)0x7fff001ff039 = v16360;
    *(uint128_t*)0x7fff001ff038 = v17036;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2535;
    *(uint8_t*)0x7fff001ff016 = v2536;
    *(uint8_t*)0x7fff001ff015 = v2537;
    *(uint8_t*)0x7fff001ff014 = v2538;
    *(uint8_t*)0x7fff001ff013 = v2539;
    *(uint8_t*)0x7fff001ff012 = v2540;
    *(uint8_t*)0x7fff001ff011 = v2541;
    *(uint8_t*)0x7fff001ff010 = v2542;
    *(uint8_t*)0x7fff001ff00f = v16319;
    *(uint8_t*)0x7fff001ff00e = v16320;
    *(uint8_t*)0x7fff001ff00d = v16321;
    *(uint8_t*)0x7fff001ff00c = v16322;
    *(uint8_t*)0x7fff001ff00b = v16323;
    *(uint8_t*)0x7fff001ff00a = v16324;
    *(uint8_t*)0x7fff001ff009 = v16325;
    *(uint128_t*)0x7fff001ff008 = v17127;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t872;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001feff0 = v2501;
    *(uint8_t*)0x7fff001fefef = v9740;
    *(uint8_t*)0x7fff001fefee = v9741;
    *(uint8_t*)0x7fff001fefed = v9742;
    *(uint8_t*)0x7fff001fefec = v9743;
    *(uint8_t*)0x7fff001fefeb = v9744;
    *(uint8_t*)0x7fff001fefea = v9745;
    *(uint8_t*)0x7fff001fefe9 = v9746;
    *(uint128_t*)0x7fff001fefe8 = v17188;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t873;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v16284;
    *(uint8_t*)0x7fff001fefe6 = v16285;
    *(uint8_t*)0x7fff001fefe5 = v16286;
    *(uint8_t*)0x7fff001fefe4 = v16287;
    *(uint8_t*)0x7fff001fefe3 = v16288;
    *(uint8_t*)0x7fff001fefe2 = v16289;
    *(uint8_t*)0x7fff001fefe1 = v16290;
    *(uint8_t*)0x7fff001fefdf = v16249;
    *(uint8_t*)0x7fff001fefde = v16250;
    *(uint8_t*)0x7fff001fefdd = v16251;
    *(uint8_t*)0x7fff001fefdc = v16252;
    *(uint8_t*)0x7fff001fefdb = v16253;
    *(uint8_t*)0x7fff001fefda = v16254;
    *(uint8_t*)0x7fff001fefd9 = v16255;
    *(uint128_t*)0x7fff001fefd8 = v17219;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t874;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2450;
    *(uint8_t*)0x7fff001fefd6 = v2451;
    *(uint8_t*)0x7fff001fefd5 = v2452;
    *(uint8_t*)0x7fff001fefd4 = v2453;
    *(uint8_t*)0x7fff001fefd3 = v2454;
    *(uint8_t*)0x7fff001fefd2 = v2455;
    *(uint8_t*)0x7fff001fefd1 = v2456;
    *(uint8_t*)0x7fff001fefd0 = v2457;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v17250;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t875;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v16054;
    *(uint8_t*)0x7fff001fef76 = v16055;
    *(uint8_t*)0x7fff001fef75 = v16056;
    *(uint8_t*)0x7fff001fef74 = v16057;
    *(uint8_t*)0x7fff001fef73 = v16058;
    *(uint8_t*)0x7fff001fef72 = v16059;
    *(uint8_t*)0x7fff001fef71 = v16060;
    *(uint8_t*)0x7fff001fef6f = v2214;
    *(uint8_t*)0x7fff001fef6e = v2215;
    *(uint8_t*)0x7fff001fef6d = v2216;
    *(uint8_t*)0x7fff001fef6c = v2217;
    *(uint8_t*)0x7fff001fef6b = v2218;
    *(uint8_t*)0x7fff001fef6a = v2219;
    *(uint8_t*)0x7fff001fef69 = v2220;
    *(uint128_t*)0x7fff001fef68 = v17431;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t876;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2184;
    *(uint8_t*)0x7fff001fef46 = v2185;
    *(uint8_t*)0x7fff001fef45 = v2186;
    *(uint8_t*)0x7fff001fef44 = v2187;
    *(uint8_t*)0x7fff001fef43 = v2188;
    *(uint8_t*)0x7fff001fef42 = v2189;
    *(uint8_t*)0x7fff001fef41 = v2190;
    *(uint8_t*)0x7fff001fef3f = v16041;
    *(uint8_t*)0x7fff001fef3e = v16042;
    *(uint8_t*)0x7fff001fef3d = v16043;
    *(uint8_t*)0x7fff001fef3c = v16044;
    *(uint8_t*)0x7fff001fef3b = v16045;
    *(uint8_t*)0x7fff001fef3a = v16046;
    *(uint8_t*)0x7fff001fef39 = v16047;
    *(uint128_t*)0x7fff001fef38 = v17522;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t877;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v16017;
    *(uint8_t*)0x7fff001fef1e = v16018;
    *(uint8_t*)0x7fff001fef1d = v16019;
    *(uint8_t*)0x7fff001fef1c = v16020;
    *(uint8_t*)0x7fff001fef1b = v16021;
    *(uint8_t*)0x7fff001fef1a = v16022;
    *(uint8_t*)0x7fff001fef19 = v16023;
    *(uint128_t*)0x7fff001fef18 = v17583;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t878;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v16006;
    *(uint8_t*)0x7fff001feef6 = v16007;
    *(uint8_t*)0x7fff001feef5 = v16008;
    *(uint8_t*)0x7fff001feef4 = v16009;
    *(uint8_t*)0x7fff001feef3 = v16010;
    *(uint8_t*)0x7fff001feef2 = v16011;
    *(uint8_t*)0x7fff001feef1 = v16012;
    *(uint8_t*)0x7fff001feeef = v15993;
    *(uint8_t*)0x7fff001feeee = v15994;
    *(uint8_t*)0x7fff001feeed = v15995;
    *(uint8_t*)0x7fff001feeec = v15996;
    *(uint8_t*)0x7fff001feeeb = v15997;
    *(uint8_t*)0x7fff001feeea = v15998;
    *(uint8_t*)0x7fff001feee9 = v15999;
    *(uint128_t*)0x7fff001feee8 = v17674;

    // 0x141a00200: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feee8 = v17729;

    // 0x141a00211: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff08f = 0x1a;
    *(uint8_t*)0x7fff001ff08e = 0xe2;
    *(uint8_t*)0x7fff001ff08d = 0x72;
    *(uint8_t*)0x7fff001ff08c = 0x88;
    *(uint8_t*)0x7fff001ff08b = 0x17;
    *(uint8_t*)0x7fff001ff08a = 0x30;
    *(uint8_t*)0x7fff001ff089 = 0x47;
    *(uint64_t*)0x7fff001ff088 = v17750;

    // 0x14078c15f: push rbp
    *(uint8_t*)0x7fff001feed7 = t879;
    *(uint8_t*)0x7fff001feed6 = t880;
    *(uint8_t*)0x7fff001feed5 = t881;
    *(uint8_t*)0x7fff001feed4 = t882;
    *(uint8_t*)0x7fff001feed3 = t883;
    *(uint8_t*)0x7fff001feed2 = t884;
    *(uint8_t*)0x7fff001feed1 = t885;
    *(uint64_t*)0x7fff001feed0 = v16885;

    // 0x14078c172: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v17811;

    // 0x14078c17e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v17824;

    // 0x14078c19f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d54a73739f38e65;

    // 0x14078c1a2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001feecd = 0x1;

    // 0x14078c1b2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d54a73739f38e66;

    // 0x14078c1bc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feec0 = v17872;

    // 0x14078c1fb: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x37bd87110d77cd31;

    // 0x14078c1fe: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001feecc = 0x1;

    // 0x14078c20e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x37bd87110d77cd32;

    // 0x14078c269: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001feeb8 = v17971;

    // 0x14078c3a5: cmp r9, rax
    *(bytes<0>*)<sym> = t886;

    // 0x14078c3ac: and r8d, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x14078c3bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf53d41993b6f61d3;

    // 0x14078c3c0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feece = 0x1;

    // 0x14078c3d0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf53d41993b6f61d4;

    // 0x14078c404: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x64;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0xf4;
    *(uint8_t*)0x7fff001fee8c = 0x2a;
    *(uint8_t*)0x7fff001fee8b = 0x45;
    *(uint8_t*)0x7fff001fee8a = 0x38;
    *(uint8_t*)0x7fff001fee89 = 0xae;
    *(uint64_t*)0x7fff001fee88 = v18522;

    // 0x14078c40d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee6f = t888;
    *(uint8_t*)0x7fff001fee6e = t889;
    *(uint8_t*)0x7fff001fee6d = t890;
    *(uint8_t*)0x7fff001fee6c = t891;
    *(uint8_t*)0x7fff001fee6b = t892;
    *(uint8_t*)0x7fff001fee6a = t893;
    *(uint8_t*)0x7fff001fee69 = t894;
    *(uint64_t*)0x7fff001fee68 = v18535;

    // 0x14078c416: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee57 = t895;
    *(uint8_t*)0x7fff001fee56 = t896;
    *(uint8_t*)0x7fff001fee55 = t897;
    *(uint8_t*)0x7fff001fee54 = t898;
    *(uint8_t*)0x7fff001fee53 = t899;
    *(uint8_t*)0x7fff001fee52 = t900;
    *(uint8_t*)0x7fff001fee51 = t901;
    *(uint64_t*)0x7fff001fee50 = v18548;

    // 0x14078c41f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v18561;

    // 0x14078c433: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee3f = t902;
    *(uint8_t*)0x7fff001fee3e = t903;
    *(uint8_t*)0x7fff001fee3d = t904;
    *(uint8_t*)0x7fff001fee3c = t905;
    *(uint8_t*)0x7fff001fee3b = t906;
    *(uint8_t*)0x7fff001fee3a = t907;
    *(uint8_t*)0x7fff001fee39 = t908;
    *(uint64_t*)0x7fff001fee38 = v18576;

    // 0x14078c442: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee2f = t909;
    *(uint8_t*)0x7fff001fee2e = t910;
    *(uint8_t*)0x7fff001fee2d = t911;
    *(uint8_t*)0x7fff001fee2c = t912;
    *(uint8_t*)0x7fff001fee2b = t913;
    *(uint8_t*)0x7fff001fee2a = t914;
    *(uint8_t*)0x7fff001fee29 = t915;
    *(uint64_t*)0x7fff001fee28 = v18589;

    // 0x14078c451: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee37 = t916;
    *(uint8_t*)0x7fff001fee36 = t917;
    *(uint8_t*)0x7fff001fee35 = t918;
    *(uint8_t*)0x7fff001fee34 = t919;
    *(uint8_t*)0x7fff001fee33 = t920;
    *(uint8_t*)0x7fff001fee32 = t921;
    *(uint8_t*)0x7fff001fee31 = t922;
    *(uint64_t*)0x7fff001fee30 = v18602;

    // 0x14078c460: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v18615;

    // 0x14078c467: mov qword ptr [rdi + r11], rdx
    *(uint8_t*)0x7fff001fee1f = 0x41;
    *(uint8_t*)0x7fff001fee1e = 0x79;
    *(uint8_t*)0x7fff001fee1d = 0xe8;
    *(uint8_t*)0x7fff001fee1c = 0x7c;
    *(uint8_t*)0x7fff001fee1b = 0x83;
    *(uint8_t*)0x7fff001fee1a = 0xc1;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v18079;

    // 0x14078c4ea: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fee77 = t923;
    *(uint8_t*)0x7fff001fee76 = t924;
    *(uint8_t*)0x7fff001fee75 = t925;
    *(uint8_t*)0x7fff001fee74 = t926;
    *(uint8_t*)0x7fff001fee73 = t927;
    *(uint8_t*)0x7fff001fee72 = t928;
    *(uint8_t*)0x7fff001fee71 = t929;
    *(uint64_t*)0x7fff001fee70 = v18480;

    // 0x14078c532: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x7f;
    *(uint8_t*)0x7fff001feea4 = 0xff;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x1f;
    *(uint8_t*)0x7fff001feea1 = 0xee;
    *(uint64_t*)0x7fff001feea0 = v17706;

    // 0x14078c53a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v18889;

    // 0x14078c566: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v18935;

    // 0x14078c596: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fee4f = t930;
    *(uint8_t*)0x7fff001fee4e = t931;
    *(uint8_t*)0x7fff001fee4d = t932;
    *(uint8_t*)0x7fff001fee4c = t933;
    *(uint8_t*)0x7fff001fee4b = t934;
    *(uint8_t*)0x7fff001fee4a = t935;
    *(uint8_t*)0x7fff001fee49 = t936;
    *(uint64_t*)0x7fff001fee48 = v19004;

    // 0x14078c6a3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001feecf = 0x34;

    // 0x14078c6b2: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee87 = 0x1a;
    *(uint8_t*)0x7fff001fee86 = 0xe2;
    *(uint8_t*)0x7fff001fee85 = 0x72;
    *(uint8_t*)0x7fff001fee84 = 0x88;
    *(uint8_t*)0x7fff001fee83 = 0x17;
    *(uint8_t*)0x7fff001fee82 = 0x30;
    *(uint8_t*)0x7fff001fee81 = 0x47;
    *(uint64_t*)0x7fff001fee80 = v17839;

    // 0x14078c6c7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v19368;

    // 0x14078c70b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee67 = t937;
    *(uint8_t*)0x7fff001fee66 = t938;
    *(uint8_t*)0x7fff001fee65 = t939;
    *(uint8_t*)0x7fff001fee64 = t940;
    *(uint8_t*)0x7fff001fee63 = t941;
    *(uint8_t*)0x7fff001fee62 = t942;
    *(uint8_t*)0x7fff001fee61 = t943;
    *(uint64_t*)0x7fff001fee60 = v19454;

    // 0x14078c80c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v19396;

    // 0x14078c832: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v19805;

    // 0x14078c8aa: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001feebf = t944;
    *(uint8_t*)0x7fff001feebe = t945;
    *(uint8_t*)0x7fff001feebd = t946;
    *(uint8_t*)0x7fff001feebc = t947;
    *(uint8_t*)0x7fff001feebb = t948;
    *(uint8_t*)0x7fff001feeba = t949;
    *(uint8_t*)0x7fff001feeb9 = t950;
    *(uint64_t*)0x7fff001feeb8 = v19973;

    // 0x14078c934: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001feeef = t951;
    *(uint8_t*)0x7fff001feeee = t952;
    *(uint8_t*)0x7fff001feeed = t953;
    *(uint8_t*)0x7fff001feeec = t954;
    *(uint8_t*)0x7fff001feeeb = t955;
    *(uint8_t*)0x7fff001feeea = t956;
    *(uint8_t*)0x7fff001feee9 = t957;
    *(uint64_t*)0x7fff001feee8 = v19981;

    // 0x14078c937: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001feef7 = t958;
    *(uint8_t*)0x7fff001feef6 = t959;
    *(uint8_t*)0x7fff001feef5 = t960;
    *(uint8_t*)0x7fff001feef4 = t961;
    *(uint8_t*)0x7fff001feef3 = t962;
    *(uint8_t*)0x7fff001feef2 = t963;
    *(uint8_t*)0x7fff001feef1 = t964;
    *(uint64_t*)0x7fff001feef0 = v20150;

    // 0x14078c95b: mov ebx, r13d
    *(bytes<0>*)<sym> = t965;

    // 0x14078c9fc: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fef1f = t966;
    *(uint8_t*)0x7fff001fef1e = t967;
    *(uint8_t*)0x7fff001fef1d = t968;
    *(uint8_t*)0x7fff001fef1c = t969;
    *(uint8_t*)0x7fff001fef1b = t970;
    *(uint8_t*)0x7fff001fef1a = t971;
    *(uint8_t*)0x7fff001fef19 = t972;
    *(uint64_t*)0x7fff001fef18 = v20397;

    // 0x14078ca7a: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20552;

    // 0x14078cb38: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v20762;

    // 0x14078cb58: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001ff05f = t973;
    *(uint8_t*)0x7fff001ff05e = t974;
    *(uint8_t*)0x7fff001ff05d = t975;
    *(uint8_t*)0x7fff001ff05c = t976;
    *(uint8_t*)0x7fff001ff05b = t977;
    *(uint8_t*)0x7fff001ff05a = t978;
    *(uint8_t*)0x7fff001ff059 = t979;
    *(uint64_t*)0x7fff001ff058 = v20797;

    // 0x14078cba1: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001ff087 = 0x40;
    *(uint8_t*)0x7fff001ff086 = 0x71;
    *(uint8_t*)0x7fff001ff085 = 0x9;
    *(uint8_t*)0x7fff001ff084 = 0x6;
    *(uint8_t*)0x7fff001ff083 = 0x77;
    *(uint8_t*)0x7fff001ff082 = 0x48;
    *(uint8_t*)0x7fff001ff081 = 0x26;
    *(uint64_t*)0x7fff001ff080 = v20872;

    // 0x1403f35c9: call 0x14038d18e
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x1;
    *(uint8_t*)0x7fff001feee3 = 0x40;
    *(uint8_t*)0x7fff001feee2 = 0x3f;
    *(uint8_t*)0x7fff001feee1 = 0x35;
    *(uint64_t*)0x7fff001feee0 = 0x1403f35ce;
```
