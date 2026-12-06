# Devirtualized pseudocode — chain bdll_180393873

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180393873` |
| seed | `0xcdb8e664f478757` |
| insns_emulated | `10000` |
| expected_insns | `9827` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1813e17fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 9465 |
| raw mem_writes | 4133 |
| stmts after lifting | 13598 |
| constant-only writes before fold | 9472 |
| constant-only writes after fold  | 9472 |
| byte-stores coalesced | 422 |
| stmts killed by DCE | 7658 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x21b51315872318c7
   rcx = 0xbe61824987362ac3
   rdx = 0x74c04ffc0b54063c
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1813e1808
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2792)
    t2 = (v2826 * v2794)
    t3 = (v2828 + v2809)
    t4 = (v2879 * v2877)
    t5 = (v2885 * v2792)
    t6 = (v2887 + v2891)
    t7 = (v2893 + v2881)
    t8 = (v2901 - v2928)
    t9 = (v2956 + v2948)
   t10 = (v2928 + v2832)
   t11 = (v2970 + v2966)
   t12 = (v2988 ^ v2986)
   t13 = (v2990 * v2986)
   t14 = (v3001 >> 0x3c)
   t15 = (v3010 >> 0x20)
   t16 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t17 = (v3019 ^ v2997)
   t18 = (v3037 ^ v3035)
   t19 = (v3039 * v3035)
   t20 = (v3050 >> 0x3c)
   t21 = (v3059 >> 0x20)
   t22 = (v3061 >> (zext<64>(extract<7:0>(v3052)) & 0x3f))
   t23 = (v3033 * v2986)
   t24 = (v3068 ^ v3046)
   t25 = (v3119 - v3106)
   t26 = (v3140 + v3121)
   t27 = (v3142 - v3088)
   t28 = (v3079 * v3035)
   t29 = (v3169 ^ v3075)
   t30 = (v3180 ^ v3173)
   t31 = concat(0x0, ((v3194 == 1) ? 0x1 : 0x0))
   t32 = (v3211 ^ v3209)
   t33 = (v3224 * v3209)
   t34 = (v3235 >> 0x3c)
   t35 = (v3244 >> 0x20)
   t36 = (v3246 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t37 = (v3253 ^ v3231)
   t38 = (v3260 * v3209)
   t39 = (v3267 ^ v3075)
   t40 = (v3291 ^ v3271)
   t41 = concat(0x0, ((v3305 == 1) ? 0x1 : 0x0))
   t42 = (v3318 ^ v3316)
   t43 = (v3320 * v3316)
   t44 = (v3331 >> 0x3c)
   t45 = (v3340 >> 0x20)
   t46 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t47 = (v3349 ^ v3327)
   t48 = (v3356 * v3316)
   t49 = (v3363 ^ v3278)
   t50 = (v3374 ^ v3367)
   t51 = (v3300 | v3189)
   t52 = (v3387 | v3376)
   t53 = concat(0x0, ((v3406 == 0) ? 0x1 : 0x0))
   t54 = (v9298 + v9296)
   t55 = (v9300 - v9308)
   t56 = (v9308 + v3106)
   t57 = (v9346 | v9328)
   t58 = (v9355 * v9348)
   t59 = (v9310 - v9357)
   t60 = (v9318 + v9357)
   t61 = (v9369 + v9379)
   t62 = (v9428 | v9348)
   t63 = (v9477 * v9435)
   t64 = (v9493 - v9479)
   t65 = (v9509 + v9479)
   t66 = (v9517 + v9525)
   t67 = (v9560 * v9435)
   t68 = (v9568 - v9576)
   t69 = (v9588 + v9576)
   t70 = (v9596 + v9606)
   t71 = (v9660 * v9435)
   t72 = (v9674 - v9662)
   t73 = (v9690 + v9662)
   t74 = (v9698 + v9706)
   t75 = (v9739 * v9435)
   t76 = (v9751 - v9747)
   t77 = (v9767 + v9747)
   t78 = (v9775 + v9783)
   t79 = (v9797 ^ v9795)
   t80 = (v9799 * v9795)
   t81 = (v9810 >> 0x3c)
   t82 = (v9819 >> 0x20)
   t83 = (v9821 >> (zext<64>(extract<7:0>(v9812)) & 0x3f))
   t84 = (v9828 ^ v9806)
   t85 = (v9835 * v9795)
   t86 = (v9846 ^ v3075)
   t87 = (v10085 + v9936)
   t88 = concat(0xe913fb4ea07375, ((v3381 == 1) ? 0x1 : 0x0))
   t89 = concat(0xe913fb4ea07375, (((v3381 == 1) ? 0x1 : 0x0) & v3206))
   t90 = zext<?>(v10105)
   t91 = zext<?>(v10108)
   t92 = (v10109 * v10087)
   t93 = (v10351 - v10147)
   t94 = (v10087 - v10390)
   t95 = (v16097 ^ v16093)
   t96 = (v16099 * v16093)
   t97 = (v16110 >> 0x3c)
   t98 = (v16119 >> 0x20)
   t99 = (v16121 >> (zext<64>(extract<7:0>(v16112)) & 0x3f))
  t100 = (v16137 ^ v16135)
  t101 = (v16141 * v16135)
  t102 = (v16152 >> 0x3c)
  t103 = (v16161 >> 0x20)
  t104 = (v16163 >> (zext<64>(extract<7:0>(v16154)) & 0x3f))
  t105 = (v16335 - v16337)
  t106 = (v16339 + v16320)
  t107 = (v16363 + v16355)
  t108 = (v16337 + v16373)
  t109 = -(v16408)
  t110 = (v16410 - v16404)
  t111 = (v16426 + v16418)
  t112 = (v16128 ^ v16106)
  t113 = (v16436 * v16443)
  t114 = (v16170 ^ v16148)
  t115 = (v16449 * v16135)
  t116 = (v16377 + v16404)
  t117 = (v16460 + v16490)
  t118 = (v16445 ^ v16456)
  t119 = concat(0x0, ((v16546 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v16550)
  t121 = (v16562 ^ v16560)
  t122 = (v16564 * v16560)
  t123 = (v16575 >> 0x3c)
  t124 = (v16584 >> 0x20)
  t125 = (v16586 >> (zext<64>(extract<7:0>(v16577)) & 0x3f))
  t126 = (v16593 ^ v16571)
  t127 = (v16600 * v16560)
  t128 = (v16607 ^ v16456)
  t129 = concat(0x0, ((v16633 == 1) ? 0x1 : 0x0))
  t130 = (v16652 ^ v16650)
  t131 = (v16656 * v16650)
  t132 = (v16667 >> 0x3c)
  t133 = (v16676 >> 0x20)
  t134 = (v16678 >> (zext<64>(extract<7:0>(v16669)) & 0x3f))
  t135 = concat(extract<63:8>(v16692), (((v16546 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, (0x1 & (((v16546 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0))))
  t137 = (v16685 ^ v16663)
  t138 = (v16710 * v16650)
  t139 = (v16717 ^ v16456)
  t140 = concat(0x0, ((v16743 == 1) ? 0x1 : 0x0))
  t141 = (v16654 ^ v16754)
  t142 = (v16756 * v16754)
  t143 = (v16767 >> 0x3c)
  t144 = (v16776 >> 0x20)
  t145 = (v16778 >> (zext<64>(extract<7:0>(v16769)) & 0x3f))
  t146 = zext<?>(v16981)
  t147 = (v16785 ^ v16763)
  t148 = (v16984 * v16991)
  t149 = (v16993 ^ v16456)
  t150 = (v16997 - v16385)
  t151 = (v17015 - v16404)
  t152 = (v17023 - v16490)
  t153 = (v17039 + v17031)
  t154 = zext<?>(v17049)
  t155 = (v17041 * v17050)
  t156 = (v17068 + v16505)
  t157 = concat(extract<63:8>(v16404), 0x1)
  t158 = zext<?>(v17483)
  t159 = concat(extract<63:8>(v17484), 0xff)
  t160 = zext<?>(v22261)
  t161 = zext<?>(v22264)
  t162 = zext<?>(v22274)
  t163 = zext<?>(v22282)
  t164 = concat(0x0, (0x1 | ((v3406 == 0) ? 0x1 : 0x0)))
  t165 = zext<?>(v22304)
  t166 = concat(extract<63:8>(v22305), (v22303 & ((v3406 == 0) ? 0x1 : 0x0)))
  t167 = zext<?>(v22409)
  t168 = zext<?>(v22417)
  t169 = zext<?>(v22475)
  t170 = zext<?>(v22495)
  t171 = (v22253 * v22569)
  t172 = (v22569 * v22245)
  t173 = extract<127:64>((zext<?>(v22569) * 0x2a5fabfe475fbc3f))
  t174 = (v22592 | v22587)
  t175 = (v22591 + v22167)
  t176 = ((v22596 + v22181) + zext<?>(v22605))
  t177 = (v28116 * v28124)
  t178 = (v28124 * v28108)
  t179 = extract<127:64>((zext<?>(v28124) * 0x6ba403ec9825c923))
  t180 = (v28131 | v28126)
  t181 = (v28130 + v28043)
  t182 = ((v28135 + v28063) + zext<?>(v28144))
  t183 = zext<?>(v28513)
  t184 = zext<?>(v28521)
  t185 = zext<?>(v33689)
  t186 = zext<?>(v33692)
  t187 = (v33693 + v33693)
  t188 = (v33687 + v33708)
  t189 = (v33710 - v33700)
  t190 = (v33714 & v33724)
  t191 = (v33716 & v33724)
  t192 = (v33683 - v3868)
  t193 = (v33751 * v28529)
  t194 = (v33774 | v16472)
  t195 = (v33796 >> 0x22)
  t196 = (v33794 >> 0x21)
  t197 = zext<?>(v33812)
  t198 = concat(0x0, (((~(v33822) & ~(v33826)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v33832)
  t200 = zext<?>(v33855)
  t201 = (v33868 ^ v33864)
  t202 = (v33870 * v33864)
  t203 = (v33881 >> 0x3c)
  t204 = (v33890 >> 0x20)
  t205 = (v33892 >> (zext<64>(extract<7:0>(v33883)) & 0x3f))
  t206 = (v33866 ^ v33906)
  t207 = (v33908 * v33906)
  t208 = (v33930 >> 0x3c)
  t209 = (v33915 >> 0x20)
  t210 = (v33939 >> (zext<64>(extract<7:0>(v33932)) & 0x3f))
  t211 = zext<?>(v34189)
  t212 = zext<?>(v34198)
  t213 = (v34199 << 0x22)
  t214 = (v34216 - v34214)
  t215 = (v34218 + v34207)
  t216 = (v34214 + v34234)
  t217 = (v34226 - v34234)
  t218 = (v34244 * v33776)
  t219 = (v34252 + v34236)
  t220 = (v33899 ^ v33877)
  t221 = (v34275 * v34282)
  t222 = (v33946 ^ v33915)
  t223 = (v34288 * v34295)
  t224 = (v34297 ^ v34284)
  t225 = (v34308 ^ v34301)
  t226 = (v34317 * v2792)
  t227 = (v34310 * v34334)
  t228 = (v34340 + v34319)
  t229 = (v34342 + v34336)
  t230 = (v34350 * v10109)
  t231 = zext<?>(v39669)
  t232 = concat(extract<63:8>(v39670), (((v3305 == 1) ? 0x1 : 0x0) & ((v3381 == 1) ? 0x1 : 0x0)))
  t233 = (v39715 + v39717)
  t234 = (v39711 - v39719)
  t235 = (v39721 + v39729)
  t236 = (v39745 - v39717)
  t237 = (v39747 + v34319)
  t238 = (v39721 + v39737)
  t239 = (v39737 - v39715)
  t240 = (v39781 - v39717)
  t241 = (v39853 - v39869)
  t242 = (v39861 + v39869)
  t243 = (v39889 + v39881)
  t244 = (v39873 * v39899)
  t245 = (v39891 + v39901)
  t246 = (v39924 * v39926)
  t247 = (v39932 * v39928)
  t248 = (v39934 + v39926)
  t249 = (v39946 - v39926)
  t250 = (v39958 * v39928)
  t251 = (v39965 + v39948)
  t252 = (v39969 * v39899)
  t253 = (v39977 + v39938)
  t254 = (v40009 - v40011)
  t255 = (v40013 - v40002)
  t256 = (v40031 + v40029)
  t257 = (v40048 * v40033)
  t258 = (v40055 + v40069)
  t259 = (v40069 - v40096)
  t260 = (v40098 * v39899)
  t261 = (v40106 + v40096)
  t262 = zext<?>(v40130)
  t263 = zext<?>(v40135)
  t264 = (v46197 * v10109)
  t265 = (v46185 - v46199)
  t266 = (v46173 + v46217)
  t267 = -(v46217)
  t268 = (v46229 + v46179)
  t269 = (v46189 - v46199)
  t270 = (v46305 + v46323)
  t271 = (v46315 - v46323)
  t272 = (v46335 * v33776)
  t273 = (v46343 + v46327)
  t274 = (v52476 + v9936)
  t275 = (v52486 * v52478)
  t276 = (v52492 - v52488)
  t277 = (v52478 - v52506)
  t278 = (v52526 - v52506)
  t279 = (v52528 + v16320)
  t280 = (v52556 + v52554)
  t281 = (v52566 + v52570)
  t282 = (v52572 + v52536)
  t283 = (v52590 - v52582)
  t284 = (v52536 + v52570)
  t285 = (v52608 + v52566)
  t286 = (v52624 + v52616)
  t287 = (v52592 * v52634)
  t288 = (v52626 + v52636)
  t289 = (v52661 + v16997)
  t290 = (v52688 * v52690)
  t291 = (v52696 * v52690)
  t292 = (v52702 + v52698)
  t293 = (v52698 - v52712)
  t294 = (v52724 + v52716)
  t295 = (v52726 * v52634)
  t296 = (v52692 + v3881)
  t297 = (v52738 + v52712)
  t298 = (v52746 + v52734)
  t299 = (v52762 + v52754)
  t300 = (v52764 + v17072)
  t301 = zext<?>(v52808)
  t302 = zext<?>(v52811)
  t303 = (v53005 * v53003)
  t304 = (v53011 >> 0x20)
  t305 = (v53020 >> 0x3c)
  t306 = (v53013 >> (zext<64>(extract<7:0>(v53022)) & 0x3f))
  t307 = (v53029 ^ v53007)
  t308 = (v53036 * v53003)
  t309 = (v53043 ^ v52814)
  t310 = (v53056 * v53049)
  t311 = (v53062 ^ v53058)
  t312 = (v53071 << (zext<64>(extract<7:0>(v53064)) & 0x3f))
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2247)
  t370 = extract<55:48>(v2247)
  t371 = extract<47:40>(v2247)
  t372 = extract<39:32>(v2247)
  t373 = extract<31:24>(v2247)
  t374 = extract<23:16>(v2247)
  t375 = extract<15:8>(v2247)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2794)
  t398 = extract<55:48>(v2794)
  t399 = extract<47:40>(v2794)
  t400 = extract<39:32>(v2794)
  t401 = extract<31:24>(v2794)
  t402 = extract<23:16>(v2794)
  t403 = extract<15:8>(v2794)
  t404 = extract<63:56>(v2792)
  t405 = extract<55:48>(v2792)
  t406 = extract<47:40>(v2792)
  t407 = extract<39:32>(v2792)
  t408 = extract<31:24>(v2792)
  t409 = extract<23:16>(v2792)
  t410 = extract<15:8>(v2792)
  t411 = extract<63:56>(v3106)
  t412 = extract<55:48>(v3106)
  t413 = extract<47:40>(v3106)
  t414 = extract<39:32>(v3106)
  t415 = extract<31:24>(v3106)
  t416 = extract<23:16>(v3106)
  t417 = extract<15:8>(v3106)
  t418 = extract<63:56>(v3121)
  t419 = extract<55:48>(v3121)
  t420 = extract<47:40>(v3121)
  t421 = extract<39:32>(v3121)
  t422 = extract<31:24>(v3121)
  t423 = extract<23:16>(v3121)
  t424 = extract<15:8>(v3121)
  t425 = extract<63:56>(v3150)
  t426 = extract<55:48>(v3150)
  t427 = extract<47:40>(v3150)
  t428 = extract<39:32>(v3150)
  t429 = extract<31:24>(v3150)
  t430 = extract<23:16>(v3150)
  t431 = extract<15:8>(v3150)
  t432 = extract<63:56>(v2840)
  t433 = extract<55:48>(v2840)
  t434 = extract<47:40>(v2840)
  t435 = extract<39:32>(v2840)
  t436 = extract<31:24>(v2840)
  t437 = extract<23:16>(v2840)
  t438 = extract<15:8>(v2840)
  t439 = extract<63:56>(v3075)
  t440 = extract<55:48>(v3075)
  t441 = extract<47:40>(v3075)
  t442 = extract<39:32>(v3075)
  t443 = extract<31:24>(v3075)
  t444 = extract<23:16>(v3075)
  t445 = extract<15:8>(v3075)
  t446 = extract<31:0>(v3307)
  t447 = extract<63:56>(v3803)
  t448 = extract<55:48>(v3803)
  t449 = extract<47:40>(v3803)
  t450 = extract<39:32>(v3803)
  t451 = extract<31:24>(v3803)
  t452 = extract<23:16>(v3803)
  t453 = extract<15:8>(v3803)
  t454 = extract<63:56>(v3868)
  t455 = extract<55:48>(v3868)
  t456 = extract<47:40>(v3868)
  t457 = extract<39:32>(v3868)
  t458 = extract<31:24>(v3868)
  t459 = extract<23:16>(v3868)
  t460 = extract<15:8>(v3868)
  t461 = extract<63:56>(v3894)
  t462 = extract<55:48>(v3894)
  t463 = extract<47:40>(v3894)
  t464 = extract<39:32>(v3894)
  t465 = extract<31:24>(v3894)
  t466 = extract<23:16>(v3894)
  t467 = extract<15:8>(v3894)
  t468 = extract<63:56>(v3907)
  t469 = extract<55:48>(v3907)
  t470 = extract<47:40>(v3907)
  t471 = extract<39:32>(v3907)
  t472 = extract<31:24>(v3907)
  t473 = extract<23:16>(v3907)
  t474 = extract<15:8>(v3907)
  t475 = extract<63:56>(v3933)
  t476 = extract<55:48>(v3933)
  t477 = extract<47:40>(v3933)
  t478 = extract<39:32>(v3933)
  t479 = extract<31:24>(v3933)
  t480 = extract<23:16>(v3933)
  t481 = extract<15:8>(v3933)
  t482 = extract<63:56>(v9936)
  t483 = extract<55:48>(v9936)
  t484 = extract<47:40>(v9936)
  t485 = extract<39:32>(v9936)
  t486 = extract<31:24>(v9936)
  t487 = extract<23:16>(v9936)
  t488 = extract<15:8>(v9936)
  t489 = (((v3381 == 1) ? 0x1 : 0x0) & v3206)
  t490 = zext<?>(v10104)
  t491 = (v10105 & extract<31:0>(v3307))
  t492 = extract<63:56>(v10109)
  t493 = extract<55:48>(v10109)
  t494 = extract<47:40>(v10109)
  t495 = extract<39:32>(v10109)
  t496 = extract<31:24>(v10108)
  t497 = extract<23:16>(v10108)
  t498 = extract<15:8>(v10108)
  t499 = extract<63:56>(v10382)
  t500 = extract<55:48>(v10382)
  t501 = extract<47:40>(v10382)
  t502 = extract<39:32>(v10382)
  t503 = extract<31:24>(v10382)
  t504 = extract<23:16>(v10382)
  t505 = extract<15:8>(v10382)
  t506 = extract<63:56>(v10794)
  t507 = extract<55:48>(v10794)
  t508 = extract<47:40>(v10794)
  t509 = extract<39:32>(v10794)
  t510 = extract<31:24>(v10794)
  t511 = extract<23:16>(v10794)
  t512 = extract<15:8>(v10794)
  t513 = extract<63:56>(v16385)
  t514 = extract<55:48>(v16385)
  t515 = extract<47:40>(v16385)
  t516 = extract<39:32>(v16385)
  t517 = extract<31:24>(v16385)
  t518 = extract<23:16>(v16385)
  t519 = extract<15:8>(v16385)
  t520 = extract<63:56>(v16490)
  t521 = extract<55:48>(v16490)
  t522 = extract<47:40>(v16490)
  t523 = extract<39:32>(v16490)
  t524 = extract<31:24>(v16490)
  t525 = extract<23:16>(v16490)
  t526 = extract<15:8>(v16490)
  t527 = extract<63:56>(v16505)
  t528 = extract<55:48>(v16505)
  t529 = extract<47:40>(v16505)
  t530 = extract<39:32>(v16505)
  t531 = extract<31:24>(v16505)
  t532 = extract<23:16>(v16505)
  t533 = extract<15:8>(v16505)
  t534 = (v16524 - v16531)
  t535 = extract<31:0>(v16548)
  t536 = (v16611 - v16618)
  t537 = (v16721 - v16728)
  t538 = extract<31:0>(v16745)
  t539 = (0x1 & (((v16546 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))
  t540 = zext<?>(v16980)
  t541 = extract<63:56>(v16997)
  t542 = extract<55:48>(v16997)
  t543 = extract<47:40>(v16997)
  t544 = extract<39:32>(v16997)
  t545 = extract<31:24>(v16997)
  t546 = extract<23:16>(v16997)
  t547 = extract<15:8>(v16997)
  t548 = (v16981 & extract<31:0>(v16745))
  t549 = extract<63:56>(v17050)
  t550 = extract<55:48>(v17050)
  t551 = extract<47:40>(v17050)
  t552 = extract<39:32>(v17050)
  t553 = extract<31:24>(v17049)
  t554 = extract<23:16>(v17049)
  t555 = extract<15:8>(v17049)
  t556 = extract<63:56>(v17072)
  t557 = extract<55:48>(v17072)
  t558 = extract<47:40>(v17072)
  t559 = extract<39:32>(v17072)
  t560 = extract<31:24>(v17072)
  t561 = extract<23:16>(v17072)
  t562 = extract<15:8>(v17072)
  t563 = extract<31:0>(v17205)
  t564 = (v22261 & 0x1)
  t565 = (extract<31:0>(v22272) & extract<31:0>(v16745))
  t566 = (v22274 & v22264)
  t567 = (0x1 | ((v3406 == 0) ? 0x1 : 0x0))
  t568 = zext<?>(v22303)
  t569 = (v22304 & 0x1)
  t570 = (0x1 | v22409)
  t571 = (v22282 | 0x1)
  t572 = extract<63:56>(v22476)
  t573 = extract<55:48>(v22476)
  t574 = extract<47:40>(v22476)
  t575 = extract<39:32>(v22476)
  t576 = extract<31:24>(v22475)
  t577 = extract<23:16>(v22475)
  t578 = extract<15:8>(v22475)
  t579 = (v22303 & ((v3406 == 0) ? 0x1 : 0x0))
  t580 = zext<?>(v22494)
  t581 = extract<63:56>(v22569)
  t582 = extract<55:48>(v22569)
  t583 = extract<47:40>(v22569)
  t584 = extract<39:32>(v22569)
  t585 = extract<63:56>(v22603)
  t586 = extract<55:48>(v22603)
  t587 = extract<47:40>(v22603)
  t588 = extract<39:32>(v22603)
  t589 = extract<31:24>(v22603)
  t590 = extract<23:16>(v22603)
  t591 = extract<15:8>(v22603)
  t592 = extract<63:56>(v22622)
  t593 = extract<55:48>(v22622)
  t594 = extract<47:40>(v22622)
  t595 = extract<39:32>(v22622)
  t596 = extract<31:24>(v22622)
  t597 = extract<23:16>(v22622)
  t598 = extract<15:8>(v22622)
  t599 = extract<63:56>(v28142)
  t600 = extract<55:48>(v28142)
  t601 = extract<47:40>(v28142)
  t602 = extract<39:32>(v28142)
  t603 = extract<31:24>(v28142)
  t604 = extract<23:16>(v28142)
  t605 = extract<15:8>(v28142)
  t606 = extract<63:56>(v28161)
  t607 = extract<55:48>(v28161)
  t608 = extract<47:40>(v28161)
  t609 = extract<39:32>(v28161)
  t610 = extract<31:24>(v28161)
  t611 = extract<23:16>(v28161)
  t612 = extract<15:8>(v28161)
  t613 = (0x1 & v10108)
  t614 = (v28513 | 0x1)
  t615 = extract<63:56>(v28529)
  t616 = extract<55:48>(v28529)
  t617 = extract<47:40>(v28529)
  t618 = extract<39:32>(v28529)
  t619 = extract<31:24>(v28521)
  t620 = extract<23:16>(v28521)
  t621 = extract<15:8>(v28521)
  t622 = extract<31:0>(v33687)
  t623 = (v33689 & 0xfbecfd15)
  t624 = extract<63:56>(v33733)
  t625 = extract<55:48>(v33733)
  t626 = extract<47:40>(v33733)
  t627 = extract<39:32>(v33733)
  t628 = extract<31:24>(v33733)
  t629 = extract<23:16>(v33733)
  t630 = extract<15:8>(v33733)
  t631 = extract<63:56>(v33759)
  t632 = extract<55:48>(v33759)
  t633 = extract<47:40>(v33759)
  t634 = extract<39:32>(v33759)
  t635 = extract<31:24>(v33759)
  t636 = extract<23:16>(v33759)
  t637 = extract<15:8>(v33759)
  t638 = extract<63:56>(v33776)
  t639 = extract<55:48>(v33776)
  t640 = extract<47:40>(v33776)
  t641 = extract<39:32>(v33776)
  t642 = extract<31:24>(v33776)
  t643 = extract<23:16>(v33776)
  t644 = extract<15:8>(v33776)
  t645 = (extract<31:0>(v33805) & 0x12271c04)
  t646 = (v33733 - v33726)
  t647 = (extract<31:0>(v33830) | v33812)
  t648 = extract<31:24>(v33832)
  t649 = extract<23:16>(v33832)
  t650 = extract<15:8>(v33832)
  t651 = (v33726 - v33708)
  t652 = (extract<31:0>(v33798) + zext<?>(v33849))
  t653 = extract<63:56>(v33915)
  t654 = extract<55:48>(v33915)
  t655 = extract<47:40>(v33915)
  t656 = extract<39:32>(v33915)
  t657 = extract<31:24>(v33915)
  t658 = extract<23:16>(v33915)
  t659 = extract<15:8>(v33915)
  t660 = (v33855 - v33832)
  t661 = (v34189 + 0x29138e02)
  t662 = extract<63:56>(v34256)
  t663 = extract<55:48>(v34256)
  t664 = extract<47:40>(v34256)
  t665 = extract<39:32>(v34256)
  t666 = extract<31:24>(v34256)
  t667 = extract<23:16>(v34256)
  t668 = extract<15:8>(v34256)
  t669 = extract<63:56>(v34319)
  t670 = extract<55:48>(v34319)
  t671 = extract<47:40>(v34319)
  t672 = extract<39:32>(v34319)
  t673 = extract<31:24>(v34319)
  t674 = extract<23:16>(v34319)
  t675 = extract<15:8>(v34319)
  t676 = extract<63:56>(v34465)
  t677 = extract<55:48>(v34465)
  t678 = extract<47:40>(v34465)
  t679 = extract<39:32>(v34465)
  t680 = extract<31:24>(v34465)
  t681 = extract<23:16>(v34465)
  t682 = extract<15:8>(v34465)
  t683 = extract<63:56>(v39905)
  t684 = extract<55:48>(v39905)
  t685 = extract<47:40>(v39905)
  t686 = extract<39:32>(v39905)
  t687 = extract<31:24>(v39905)
  t688 = extract<23:16>(v39905)
  t689 = extract<15:8>(v39905)
  t690 = extract<63:56>(v39981)
  t691 = extract<55:48>(v39981)
  t692 = extract<47:40>(v39981)
  t693 = extract<39:32>(v39981)
  t694 = extract<31:24>(v39981)
  t695 = extract<23:16>(v39981)
  t696 = extract<15:8>(v39981)
  t697 = extract<63:56>(v40077)
  t698 = extract<55:48>(v40077)
  t699 = extract<47:40>(v40077)
  t700 = extract<39:32>(v40077)
  t701 = extract<31:24>(v40077)
  t702 = extract<23:16>(v40077)
  t703 = extract<15:8>(v40077)
  t704 = extract<63:56>(v40110)
  t705 = extract<55:48>(v40110)
  t706 = extract<47:40>(v40110)
  t707 = extract<39:32>(v40110)
  t708 = extract<31:24>(v40110)
  t709 = extract<23:16>(v40110)
  t710 = extract<15:8>(v40110)
  t711 = (((v3305 == 1) ? 0x1 : 0x0) & ((v3381 == 1) ? 0x1 : 0x0))
  t712 = zext<?>(v40129)
  t713 = (extract<31:0>(v40133) & v40130)
  t714 = extract<63:56>(v40145)
  t715 = extract<55:48>(v40145)
  t716 = extract<47:40>(v40145)
  t717 = extract<39:32>(v40145)
  t718 = extract<31:24>(v40135)
  t719 = extract<23:16>(v40135)
  t720 = extract<15:8>(v40135)
  t721 = extract<63:56>(v46347)
  t722 = extract<55:48>(v46347)
  t723 = extract<47:40>(v46347)
  t724 = extract<39:32>(v46347)
  t725 = extract<31:24>(v46347)
  t726 = extract<23:16>(v46347)
  t727 = extract<15:8>(v46347)
  t728 = extract<63:56>(v51799)
  t729 = extract<55:48>(v51799)
  t730 = extract<47:40>(v51799)
  t731 = extract<39:32>(v51799)
  t732 = extract<31:24>(v51799)
  t733 = extract<23:16>(v51799)
  t734 = extract<15:8>(v51799)
  t735 = extract<63:56>(v51812)
  t736 = extract<55:48>(v51812)
  t737 = extract<47:40>(v51812)
  t738 = extract<39:32>(v51812)
  t739 = extract<31:24>(v51812)
  t740 = extract<23:16>(v51812)
  t741 = extract<15:8>(v51812)
  t742 = extract<63:56>(v51825)
  t743 = extract<55:48>(v51825)
  t744 = extract<47:40>(v51825)
  t745 = extract<39:32>(v51825)
  t746 = extract<31:24>(v51825)
  t747 = extract<23:16>(v51825)
  t748 = extract<15:8>(v51825)
  t749 = extract<63:56>(v51838)
  t750 = extract<55:48>(v51838)
  t751 = extract<47:40>(v51838)
  t752 = extract<39:32>(v51838)
  t753 = extract<31:24>(v51838)
  t754 = extract<23:16>(v51838)
  t755 = extract<15:8>(v51838)
  t756 = extract<63:56>(v51859)
  t757 = extract<55:48>(v51859)
  t758 = extract<47:40>(v51859)
  t759 = extract<39:32>(v51859)
  t760 = extract<31:24>(v51859)
  t761 = extract<23:16>(v51859)
  t762 = extract<15:8>(v51859)
  t763 = extract<63:56>(v51888)
  t764 = extract<55:48>(v51888)
  t765 = extract<47:40>(v51888)
  t766 = extract<39:32>(v51888)
  t767 = extract<31:24>(v51888)
  t768 = extract<23:16>(v51888)
  t769 = extract<15:8>(v51888)
  t770 = extract<63:56>(v52041)
  t771 = extract<55:48>(v52041)
  t772 = extract<47:40>(v52041)
  t773 = extract<39:32>(v52041)
  t774 = extract<31:24>(v52041)
  t775 = extract<23:16>(v52041)
  t776 = extract<15:8>(v52041)
  t777 = extract<63:56>(v52085)
  t778 = extract<55:48>(v52085)
  t779 = extract<47:40>(v52085)
  t780 = extract<39:32>(v52085)
  t781 = extract<31:24>(v52085)
  t782 = extract<23:16>(v52085)
  t783 = extract<15:8>(v52085)
  t784 = extract<63:56>(v52146)
  t785 = extract<55:48>(v52146)
  t786 = extract<47:40>(v52146)
  t787 = extract<39:32>(v52146)
  t788 = extract<31:24>(v52146)
  t789 = extract<23:16>(v52146)
  t790 = extract<15:8>(v52146)
  t791 = extract<63:56>(v52270)
  t792 = extract<55:48>(v52270)
  t793 = extract<47:40>(v52270)
  t794 = extract<39:32>(v52270)
  t795 = extract<31:24>(v52270)
  t796 = extract<23:16>(v52270)
  t797 = extract<15:8>(v52270)
  t798 = extract<63:56>(v52441)
  t799 = extract<55:48>(v52441)
  t800 = extract<47:40>(v52441)
  t801 = extract<39:32>(v52441)
  t802 = extract<31:24>(v52441)
  t803 = extract<23:16>(v52441)
  t804 = extract<15:8>(v52441)
  t805 = extract<63:56>(v52640)
  t806 = extract<55:48>(v52640)
  t807 = extract<47:40>(v52640)
  t808 = extract<39:32>(v52640)
  t809 = extract<31:24>(v52640)
  t810 = extract<23:16>(v52640)
  t811 = extract<15:8>(v52640)
  t812 = extract<63:56>(v52669)
  t813 = extract<55:48>(v52669)
  t814 = extract<47:40>(v52669)
  t815 = extract<39:32>(v52669)
  t816 = extract<31:24>(v52669)
  t817 = extract<23:16>(v52669)
  t818 = extract<15:8>(v52669)
  t819 = concat(v51828, v51829, v51830, v51831, v51832, v51833, v51834, v51835, v51815, v51816, v51817, v51818, v51819, v51820, v51821, v51822)
  t820 = concat(v51862, v51863, v51864, v51865, v51866, v51867, v51868, v51869, v51841, v51842, v51843, v51844, v51845, v51846, v51847, v51848)
  t821 = extract<63:56>(v52830)
  t822 = extract<55:48>(v52830)
  t823 = extract<47:40>(v52830)
  t824 = extract<39:32>(v52830)
  t825 = extract<31:24>(v52830)
  t826 = extract<23:16>(v52830)
  t827 = extract<15:8>(v52830)
  t828 = extract<63:56>(v52834)
  t829 = extract<55:48>(v52834)
  t830 = extract<47:40>(v52834)
  t831 = extract<39:32>(v52834)
  t832 = extract<31:24>(v52834)
  t833 = extract<23:16>(v52834)
  t834 = extract<15:8>(v52834)
  t835 = extract<63:56>(v52854)
  t836 = extract<55:48>(v52854)
  t837 = extract<47:40>(v52854)
  t838 = extract<39:32>(v52854)
  t839 = extract<31:24>(v52854)
  t840 = extract<23:16>(v52854)
  t841 = extract<15:8>(v52854)
  t842 = extract<63:56>(v52850)
  t843 = extract<55:48>(v52850)
  t844 = extract<47:40>(v52850)
  t845 = extract<39:32>(v52850)
  t846 = extract<31:24>(v52850)
  t847 = extract<23:16>(v52850)
  t848 = extract<15:8>(v52850)
  t849 = extract<63:56>(v52806)
  t850 = extract<55:48>(v52806)
  t851 = extract<47:40>(v52806)
  t852 = extract<39:32>(v52806)
  t853 = extract<31:24>(v52806)
  t854 = extract<23:16>(v52806)
  t855 = extract<15:8>(v52806)
  t856 = extract<63:56>(v52864)
  t857 = extract<55:48>(v52864)
  t858 = extract<47:40>(v52864)
  t859 = extract<39:32>(v52864)
  t860 = extract<31:24>(v52864)
  t861 = extract<23:16>(v52864)
  t862 = extract<15:8>(v52864)
  t863 = extract<63:56>(v52842)
  t864 = extract<55:48>(v52842)
  t865 = extract<47:40>(v52842)
  t866 = extract<39:32>(v52842)
  t867 = extract<31:24>(v52842)
  t868 = extract<23:16>(v52842)
  t869 = extract<15:8>(v52842)
  t870 = extract<63:56>(v52824)
  t871 = extract<55:48>(v52824)
  t872 = extract<47:40>(v52824)
  t873 = extract<39:32>(v52824)
  t874 = extract<31:24>(v52824)
  t875 = extract<23:16>(v52824)
  t876 = extract<15:8>(v52824)
  t877 = extract<63:56>(v53064)
  t878 = extract<55:48>(v53064)
  t879 = extract<47:40>(v53064)
  t880 = extract<39:32>(v53064)
  t881 = extract<31:24>(v53064)
  t882 = extract<23:16>(v53064)
  t883 = extract<15:8>(v53064)
  t884 = extract<63:56>(v52836)
  t885 = extract<55:48>(v52836)
  t886 = extract<47:40>(v52836)
  t887 = extract<39:32>(v52836)
  t888 = extract<31:24>(v52836)
  t889 = extract<23:16>(v52836)
  t890 = extract<15:8>(v52836)
  t891 = extract<63:56>(v53093)
  t892 = extract<55:48>(v53093)
  t893 = extract<47:40>(v53093)
  t894 = extract<39:32>(v53093)
  t895 = extract<31:24>(v53093)
  t896 = extract<23:16>(v53093)
  t897 = extract<15:8>(v53093)
  t898 = extract<63:56>(v53001)
  t899 = extract<55:48>(v53001)
  t900 = extract<47:40>(v53001)
  t901 = extract<39:32>(v53001)
  t902 = extract<31:24>(v53001)
  t903 = extract<23:16>(v53001)
  t904 = extract<15:8>(v53001)
  t905 = extract<63:56>(v53158)
  t906 = extract<55:48>(v53158)
  t907 = extract<47:40>(v53158)
  t908 = extract<39:32>(v53158)
  t909 = extract<31:24>(v53158)
  t910 = extract<23:16>(v53158)
  t911 = extract<15:8>(v53158)
  t912 = extract<63:56>(v53142)
  t913 = extract<55:48>(v53142)
  t914 = extract<47:40>(v53142)
  t915 = extract<39:32>(v53142)
  t916 = extract<31:24>(v53142)
  t917 = extract<23:16>(v53142)
  t918 = extract<15:8>(v53142)
  t919 = extract<63:56>(v53241)
  t920 = extract<55:48>(v53241)
  t921 = extract<47:40>(v53241)
  t922 = extract<39:32>(v53241)
  t923 = extract<31:24>(v53241)
  t924 = extract<23:16>(v53241)
  t925 = extract<15:8>(v53241)
  t926 = extract<63:56>(v53152)
  t927 = extract<55:48>(v53152)
  t928 = extract<47:40>(v53152)
  t929 = extract<39:32>(v53152)
  t930 = extract<31:24>(v53152)
  t931 = extract<23:16>(v53152)
  t932 = extract<15:8>(v53152)
  t933 = extract<63:56>(v53049)
  t934 = extract<55:48>(v53049)
  t935 = extract<47:40>(v53049)
  t936 = extract<39:32>(v53049)
  t937 = extract<31:24>(v53049)
  t938 = extract<23:16>(v53049)
  t939 = extract<15:8>(v53049)
  t940 = extract<63:56>(v53173)
  t941 = extract<55:48>(v53173)
  t942 = extract<47:40>(v53173)
  t943 = extract<39:32>(v53173)
  t944 = extract<31:24>(v53173)
  t945 = extract<23:16>(v53173)
  t946 = extract<15:8>(v53173)
  t947 = extract<63:56>(v53170)
  t948 = extract<55:48>(v53170)
  t949 = extract<47:40>(v53170)
  t950 = extract<39:32>(v53170)
  t951 = extract<31:24>(v53170)
  t952 = extract<23:16>(v53170)
  t953 = extract<15:8>(v53170)
  t954 = extract<63:56>(v53368)
  t955 = extract<55:48>(v53368)
  t956 = extract<47:40>(v53368)
  t957 = extract<39:32>(v53368)
  t958 = extract<31:24>(v53368)
  t959 = extract<23:16>(v53368)
  t960 = extract<15:8>(v53368)
  t961 = extract<63:56>(v53365)
  t962 = extract<55:48>(v53365)
  t963 = extract<47:40>(v53365)
  t964 = extract<39:32>(v53365)
  t965 = extract<31:24>(v53365)
  t966 = extract<23:16>(v53365)
  t967 = extract<15:8>(v53365)
  t968 = extract<63:56>(v53161)
  t969 = extract<55:48>(v53161)
  t970 = extract<47:40>(v53161)
  t971 = extract<39:32>(v53161)
  t972 = extract<31:24>(v53161)
  t973 = extract<23:16>(v53161)
  t974 = extract<15:8>(v53161)
  t975 = extract<63:56>(v53167)
  t976 = extract<55:48>(v53167)
  t977 = extract<47:40>(v53167)
  t978 = extract<39:32>(v53167)
  t979 = extract<31:24>(v53167)
  t980 = extract<23:16>(v53167)
  t981 = extract<15:8>(v53167)
  t982 = extract<63:56>(v53529)
  t983 = extract<55:48>(v53529)
  t984 = extract<47:40>(v53529)
  t985 = extract<39:32>(v53529)
  t986 = extract<31:24>(v53529)
  t987 = extract<23:16>(v53529)
  t988 = extract<15:8>(v53529)
  t989 = extract<63:56>(v53155)
  t990 = extract<55:48>(v53155)
  t991 = extract<47:40>(v53155)
  t992 = extract<39:32>(v53155)
  t993 = extract<31:24>(v53155)
  t994 = extract<23:16>(v53155)
  t995 = extract<15:8>(v53155)
  t996 = extract<63:56>(v53007)
  t997 = extract<55:48>(v53007)
  t998 = extract<47:40>(v53007)
  t999 = extract<39:32>(v53007)
  t1000 = extract<31:24>(v53007)
  t1001 = extract<23:16>(v53007)
  t1002 = extract<15:8>(v53007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e27f5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18105baee: mov rbp, rsp
    rbp = v2770;

    // 0x18105baf8: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18105bafd: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18105bb16: imul rcx, rsi
    rcx = t1;

    // 0x18105bb2f: imul rdi, rdx
    rdi = t2;

    // 0x18105bb33: add rdi, rcx
    rdi = t3;

    // 0x18105bb36: mov r8, rcx
    r8 = v2809;

    // 0x18105bb39: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18105bb70: mov rax, rdx
    rax = v2794;

    // 0x18105bb73: imul rax, rcx
    rax = t4;

    // 0x18105bb81: imul rcx, rsi
    rcx = t5;

    // 0x18105bb8c: add rcx, rdx
    rcx = t6;

    // 0x18105bb8f: add rcx, rax
    rcx = t7;

    // 0x18105bb92: mov rbx, r9
    rbx = v2875;

    // 0x18105bb99: imul rbx, rcx
    rbx = v2901;

    // 0x18105bbaa: mov r14, r10
    r14 = v2842;

    // 0x18105bbb4: sub rcx, rsi
    rcx = t8;

    // 0x18105bbc1: add rax, rcx
    rax = t9;

    // 0x18105bbc4: imul rax, r9
    rax = v2958;

    // 0x18105bbc8: add rsi, rdi
    rsi = t10;

    // 0x18105bbcb: add rsi, rax
    rsi = t11;

    // 0x18105bbd8: mov rdx, r8
    rdx = v2840;

    // 0x18105bbdb: xor rdx, rax
    rdx = t12;

    // 0x18105bbde: imul rdx, rax
    rdx = t13;

    // 0x18105bbe2: mov rcx, rdx
    rcx = v2997;

    // 0x18105bbe5: shr rcx, 0x3c
    rcx = t14;

    // 0x18105bbe9: mov r9, rdx
    r9 = v2997;

    // 0x18105bbec: shr r9, 0x20
    r9 = t15;

    // 0x18105bbf0: shr r9, cl
    r9 = t16;

    // 0x18105bbf3: xor r9, rdx
    r9 = t17;

    // 0x18105bbf6: mov r11, r9
    r11 = v3026;

    // 0x18105bc03: mov rdx, r8
    rdx = v2840;

    // 0x18105bc06: xor rdx, r10
    rdx = t18;

    // 0x18105bc09: imul rdx, r10
    rdx = t19;

    // 0x18105bc0d: mov rcx, rdx
    rcx = v3046;

    // 0x18105bc10: shr rcx, 0x3c
    rcx = t20;

    // 0x18105bc14: mov r9, rdx
    r9 = v3046;

    // 0x18105bc17: shr r9, 0x20
    r9 = t21;

    // 0x18105bc1b: shr r9, cl
    r9 = t22;

    // 0x18105bc1e: imul r11, rax
    r11 = t23;

    // 0x18105bc22: xor r9, rdx
    r9 = t24;

    // 0x18105bc36: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18105bc4c: sub rdx, rax
    rdx = t25;

    // 0x18105bc5d: add rax, rdx
    rax = t26;

    // 0x18105bc60: sub rax, rcx
    rax = t27;

    // 0x18105bc67: imul r9, r10
    r9 = t28;

    // 0x18105bc6b: xor r9, r11
    r9 = t29;

    // 0x18105bc7a: xor rax, r9
    rax = t30;

    // 0x18105bc7d: sete cl
    rcx = t31;

    // 0x18105bc8e: mov r9, r8
    r9 = v2840;

    // 0x18105bc95: xor r9, rdx
    r9 = t32;

    // 0x18105bc98: imul r9, rdx
    r9 = t33;

    // 0x18105bc9c: mov rcx, r9
    rcx = v3231;

    // 0x18105bc9f: shr rcx, 0x3c
    rcx = t34;

    // 0x18105bca3: mov r10, r9
    r10 = v3231;

    // 0x18105bca6: shr r10, 0x20
    r10 = t35;

    // 0x18105bcaa: shr r10, cl
    r10 = t36;

    // 0x18105bcad: xor r10, r9
    r10 = t37;

    // 0x18105bcb0: imul r10, rdx
    r10 = t38;

    // 0x18105bcb4: xor r10, r11
    r10 = t39;

    // 0x18105bcb7: mov r14, r11
    r14 = v3075;

    // 0x18105bccd: xor rdx, r10
    rdx = t40;

    // 0x18105bcd0: sete cl
    rcx = t41;

    // 0x18105bce3: mov r10, r8
    r10 = v2840;

    // 0x18105bce6: xor r10, r9
    r10 = t42;

    // 0x18105bce9: imul r10, r9
    r10 = t43;

    // 0x18105bced: mov rcx, r10
    rcx = v3327;

    // 0x18105bcf0: shr rcx, 0x3c
    rcx = t44;

    // 0x18105bcf4: mov r11, r10
    r11 = v3327;

    // 0x18105bcf7: shr r11, 0x20
    r11 = t45;

    // 0x18105bcfb: shr r11, cl
    r11 = t46;

    // 0x18105bcfe: xor r11, r10
    r11 = t47;

    // 0x18105bd01: imul r11, r9
    r11 = t48;

    // 0x18105bd05: xor r11, r14
    r11 = t49;

    // 0x18105bd12: xor rcx, r11
    rcx = t50;

    // 0x18105bd1c: or rdx, rax
    rdx = t51;

    // 0x18105bd21: or rdx, rcx
    rdx = t52;

    // 0x18105bd24: setne al
    rax = t53;

    // 0x18105bd58: add rdx, rcx
    rdx = v3436;

    // 0x18105bd6e: add r8, rdx
    r8 = v3447;

    // 0x18105bd71: mov rcx, r8
    rcx = v3472;

    // 0x18105bd74: mov r11, r8
    r11 = v3472;

    // 0x18105bd7b: mov rdx, rcx
    rdx = v3484;

    // 0x18105bd85: mov rcx, rax
    rcx = v3442;

    // 0x18105bdaa: mov rcx, r11
    rcx = v3482;

    // 0x18105bdc6: mov rdx, rax
    rdx = v3442;

    // 0x18105bdc9: mov rcx, rax
    rcx = v3442;

    // 0x18105bdec: or rcx, rax
    rcx = v3653;

    // 0x18105bdfc: mov r13, rdx
    r13 = v3599;

    // 0x18105be03: or rax, rcx
    rax = v3660;

    // 0x18105be13: or rcx, rax
    rcx = v3689;

    // 0x18105be16: mov rax, r11
    rax = v3482;

    // 0x18105be1d: mov r8, rax
    r8 = v3714;

    // 0x18105be20: mov r10, rax
    r10 = v3714;

    // 0x18105be2e: or r8, rcx
    r8 = v3705;

    // 0x18105be3b: mov r9, r8
    r9 = v3743;

    // 0x18105be3e: xor r9, rdx
    r9 = v3750;

    // 0x18105be45: mov rcx, r9
    rcx = v3761;

    // 0x18105be4c: mov rax, r9
    rax = v3761;

    // 0x18105be56: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18105be61: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18105be9d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18105bea9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18105beb5: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18105bec4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18105bed3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18105bee2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18105bef1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18105bf2d: mov rdi, r8
    rdi = v3743;

    // 0x18105bf30: xor rdi, rdx
    rdi = v3987;

    // 0x18105bf37: mov rcx, rdi
    rcx = v3998;

    // 0x18105bf3e: mov r9, rdi
    r9 = v3998;

    // 0x18105bf4f: mov rcx, r11
    rcx = v3482;

    // 0x18105bf5d: mov rcx, r11
    rcx = v3482;

    // 0x18105bf6b: mov rcx, r13
    rcx = v3676;

    // 0x18105bfba: mov rax, r8
    rax = v3743;

    // 0x18105bfbd: xor rax, rdi
    rax = v4163;

    // 0x18105bfc4: mov rcx, rax
    rcx = v4185;

    // 0x18105bfcb: mov rdx, rax
    rdx = v4185;

    // 0x18105bfd2: shr rdx, cl
    rdx = v4200;

    // 0x18105c01f: xor r8, rax
    r8 = v4285;

    // 0x18105c026: mov rcx, r8
    rcx = v4294;

    // 0x18105c02d: mov rsi, r8
    rsi = v4294;

    // 0x18105c06c: mov rcx, r11
    rcx = v3482;

    // 0x18105c08e: mov rax, r11
    rax = v3482;

    // 0x18105c0aa: mov rdx, r14
    rdx = v3972;

    // 0x18105c0b6: mov rcx, r9
    rcx = v4496;

    // 0x18105c0c2: mov rdx, rax
    rdx = v4515;

    // 0x18105c0d0: or r8, rdx
    r8 = v4530;

    // 0x18105c0e0: mov rdx, rbx
    rdx = v4553;

    // 0x18105c0f5: mov rsi, r9
    rsi = v4496;

    // 0x18105c0fc: mov r10, rbx
    r10 = v4553;

    // 0x18105c141: or r8, rcx
    r8 = v4692;

    // 0x18105c144: mov rsi, r14
    rsi = v3972;

    // 0x18105c15f: mov rdx, r11
    rdx = v4754;

    // 0x18105c173: or r8, rdx
    r8 = v4758;

    // 0x18105c186: mov rax, rbx
    rax = v4553;

    // 0x18105c191: mov r10, r9
    r10 = v4496;

    // 0x18105c1d0: or r8, rcx
    r8 = v4912;

    // 0x18105c1d9: mov r15, qword ptr [rbp - 0x70]
    r15 = v3599;

    // 0x18105c1ea: mov rsi, rax
    rsi = v4963;

    // 0x18105c1ed: mov r11, rax
    r11 = v4963;

    // 0x18105c208: or r8, rsi
    r8 = v4980;

    // 0x18105c216: mov r10, r15
    r10 = v4944;

    // 0x18105c254: or r8, rcx
    r8 = v5102;

    // 0x18105c271: mov rsi, r11
    rsi = v5158;

    // 0x18105c285: or r8, rsi
    r8 = v5162;

    // 0x18105c2cd: mov rdx, r8
    rdx = v5178;

    // 0x18105c2d3: or rdx, rcx
    rdx = v5287;

    // 0x18105c2e0: mov r11, rdx
    r11 = v5305;

    // 0x18105c2e3: xor r11, r10
    r11 = v5312;

    // 0x18105c2ea: mov rcx, r11
    rcx = v5323;

    // 0x18105c2f1: mov rsi, r11
    rsi = v5323;

    // 0x18105c30f: mov r12, rdx
    r12 = v5305;

    // 0x18105c312: xor r12, r11
    r12 = v5359;

    // 0x18105c319: mov rcx, r12
    rcx = v5381;

    // 0x18105c320: mov rax, r12
    rax = v5381;

    // 0x18105c338: mov r8, rax
    r8 = v5421;

    // 0x18105c368: mov rsi, rdx
    rsi = v5305;

    // 0x18105c36b: xor rsi, r11
    rsi = v5470;

    // 0x18105c372: mov rcx, rsi
    rcx = v5492;

    // 0x18105c379: mov r10, rsi
    r10 = v5492;

    // 0x18105c3c0: xor rdx, rsi
    rdx = v5593;

    // 0x18105c3c7: mov rcx, rdx
    rcx = v5602;

    // 0x18105c3ce: mov r11, rdx
    r11 = v5602;

    // 0x18105c40f: mov r15, qword ptr [rbp - 0x248]
    r15 = v3959;

    // 0x18105c416: mov rax, r15
    rax = v5698;

    // 0x18105c41d: mov rcx, rbx
    rcx = v4553;

    // 0x18105c426: mov rsi, rax
    rsi = v5718;

    // 0x18105c435: mov rax, r15
    rax = v5698;

    // 0x18105c43c: mov rdi, rbx
    rdi = v4553;

    // 0x18105c466: mov rdi, r9
    rdi = v4496;

    // 0x18105c46d: mov r13, qword ptr [rbp - 0x250]
    r13 = v3972;

    // 0x18105c474: mov r10, r13
    r10 = v5857;

    // 0x18105c495: mov rdi, r9
    rdi = v4496;

    // 0x18105c49c: mov r11, r13
    r11 = v5857;

    // 0x18105c4eb: mov rdi, rbx
    rdi = v4553;

    // 0x18105c4f2: mov rcx, r15
    rcx = v5698;

    // 0x18105c522: mov rdi, rbx
    rdi = v4553;

    // 0x18105c529: mov r12, r15
    r12 = v5698;

    // 0x18105c59d: mov r11, r13
    r11 = v5857;

    // 0x18105c5df: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3599;

    // 0x18105c5e9: mov rax, rcx
    rax = v6418;

    // 0x18105c5ec: mov rsi, rcx
    rsi = v6418;

    // 0x18105c5fa: or r8, rax
    r8 = v6435;

    // 0x18105c63c: or r8, rax
    r8 = v6546;

    // 0x18105c64b: mov rax, rcx
    rax = v6586;

    // 0x18105c666: or r8, rax
    r8 = v6601;

    // 0x18105c670: mov rax, r15
    rax = v5698;

    // 0x18105c6a9: or r8, rax
    r8 = v6712;

    // 0x18105c6bc: mov rax, rdx
    rax = v6761;

    // 0x18105c6bf: mov rsi, rdx
    rsi = v6761;

    // 0x18105c6da: or r8, rax
    r8 = v6778;

    // 0x18105c71f: or r8, rax
    r8 = v6898;

    // 0x18105c722: mov rax, r13
    rax = v5857;

    // 0x18105c729: mov rcx, r9
    rcx = v4496;

    // 0x18105c737: mov rax, rsi
    rax = v6949;

    // 0x18105c752: or r8, rax
    r8 = v6964;

    // 0x18105c75d: mov rax, r13
    rax = v5857;

    // 0x18105c764: mov rdi, r9
    rdi = v4496;

    // 0x18105c78e: mov r14, r8
    r14 = v6980;

    // 0x18105c79e: or r14, rax
    r14 = v7091;

    // 0x18105c7ab: mov r10, r14
    r10 = v7109;

    // 0x18105c7ae: xor r10, rdi
    r10 = v7116;

    // 0x18105c7b5: mov rcx, r10
    rcx = v7127;

    // 0x18105c7bc: mov rdx, r10
    rdx = v7127;

    // 0x18105c7d0: mov r13, r14
    r13 = v7109;

    // 0x18105c7d3: xor r13, rax
    r13 = v7156;

    // 0x18105c7da: mov rcx, r13
    rcx = v7167;

    // 0x18105c7e1: mov rsi, r13
    rsi = v7167;

    // 0x18105c82e: mov r8, r11
    r8 = v6309;

    // 0x18105c889: mov r11, rax
    r11 = v7463;

    // 0x18105c8e8: mov rax, r15
    rax = v5698;

    // 0x18105c8ef: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4557;

    // 0x18105c914: mov rdi, r15
    rdi = v5698;

    // 0x18105c926: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4608;

    // 0x18105c94f: mov rax, r9
    rax = v4496;

    // 0x18105c956: mov rcx, r8
    rcx = v7296;

    // 0x18105c959: mov rdi, r8
    rdi = v7296;

    // 0x18105c983: mov r8, rbx
    r8 = v4553;

    // 0x18105c991: mov r11, rbx
    r11 = v4553;

    // 0x18105c99c: mov rax, rcx
    rax = v7793;

    // 0x18105c9d6: mov rax, r15
    rax = v5698;

    // 0x18105c9e3: mov rax, rcx
    rax = v7999;

    // 0x18105c9f1: or r13, rax
    r13 = v8014;

    // 0x18105c9fb: mov rax, r15
    rax = v5698;

    // 0x18105ca31: or r13, rax
    r13 = v8116;

    // 0x18105ca3c: mov rdi, rcx
    rdi = v8149;

    // 0x18105ca57: or r13, rdi
    r13 = v8164;

    // 0x18105ca9c: or r13, rax
    r13 = v8284;

    // 0x18105ca9f: mov r9, qword ptr [rbp - 0x70]
    r9 = v3599;

    // 0x18105cabf: mov rdi, rcx
    rdi = v8339;

    // 0x18105cada: or r13, rdi
    r13 = v8354;

    // 0x18105cae8: mov rdi, r9
    rdi = v8307;

    // 0x18105cb1f: or r13, rax
    r13 = v8479;

    // 0x18105cb2d: mov rdx, rdi
    rdx = v8519;

    // 0x18105cb48: or r13, rdx
    r13 = v8534;

    // 0x18105cb88: or r13, rax
    r13 = v8647;

    // 0x18105cb95: mov rdx, r13
    rdx = v8663;

    // 0x18105cb98: xor rdx, rax
    rdx = v8670;

    // 0x18105cb9f: mov rcx, rdx
    rcx = v8681;

    // 0x18105cba6: mov rsi, rdx
    rsi = v8681;

    // 0x18105cbba: mov r8, r13
    r8 = v8663;

    // 0x18105cbbd: xor r8, rdi
    r8 = v8710;

    // 0x18105cbc4: mov rcx, r8
    rcx = v8721;

    // 0x18105cbcb: mov r9, r8
    r9 = v8721;

    // 0x18105cbe6: mov r8, rsi
    r8 = v8757;

    // 0x18105cc14: mov rdx, r13
    rdx = v8663;

    // 0x18105cc1e: xor rdx, rax
    rdx = v8819;

    // 0x18105cc25: mov rcx, rdx
    rcx = v8841;

    // 0x18105cc2c: mov rdi, rdx
    rdi = v8841;

    // 0x18105cc40: mov r10, r8
    r10 = v8779;

    // 0x18105cc7c: mov rax, r14
    rax = v7109;

    // 0x18105cc7f: xor rax, rdi
    rax = v8939;

    // 0x18105cc86: mov rcx, rax
    rcx = v8961;

    // 0x18105cc8d: mov rdx, rax
    rdx = v8961;

    // 0x18105cc9e: mov r9, qword ptr [rbp - 0x78]
    r9 = v7214;

    // 0x18105ccc1: mov r8, rcx
    r8 = v9047;

    // 0x18105ccd5: xor r14, rdi
    r14 = v9062;

    // 0x18105ccdc: mov rcx, r14
    rcx = v9071;

    // 0x18105cce3: mov rdx, r14
    rdx = v9071;

    // 0x18105cd28: xor r13, rax
    r13 = v9162;

    // 0x18105cd2f: mov rcx, r13
    rcx = v9171;

    // 0x18105cd36: mov rdi, r13
    rdi = v9171;

    // 0x18105cd91: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3121;

    // 0x18105cd98: add rsi, r10
    rsi = t54;

    // 0x18105cd9b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3088;

    // 0x18105cd9f: sub rsi, rdx
    rsi = t55;

    // 0x18105cda2: add rdx, qword ptr [rbp - 0x50]
    rdx = t56;

    // 0x18105cdb3: mov rax, qword ptr [rbp - 0xf8]
    rax = v3408;

    // 0x18105cdba: or rax, rcx
    rax = t57;

    // 0x18105cdbd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3150;

    // 0x18105cdc1: imul rcx, rax
    rcx = t58;

    // 0x18105cdc5: sub rsi, rcx
    rsi = t59;

    // 0x18105cdc8: add rdx, rcx
    rdx = t60;

    // 0x18105cdcb: mov r11, qword ptr [rbp - 0x48]
    r11 = v2875;

    // 0x18105cdcf: imul rsi, r11
    rsi = v9361;

    // 0x18105cdd3: add rdx, rsi
    rdx = t61;

    // 0x18105cdff: or rcx, rax
    rcx = t62;

    // 0x18105ce0c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2842;

    // 0x18105ce1d: mov rax, r14
    rax = v9453;

    // 0x18105ce20: mov r9, qword ptr [rbp - 0x140]
    r9 = v3920;

    // 0x18105ce3b: imul r8, rcx
    r8 = t63;

    // 0x18105ce3f: mov rdx, r10
    rdx = v9296;

    // 0x18105ce48: sub rdi, r8
    rdi = t64;

    // 0x18105ce4e: add rsi, r8
    rsi = t65;

    // 0x18105ce51: imul rdi, r11
    rdi = v9501;

    // 0x18105ce55: add rsi, rdi
    rsi = t66;

    // 0x18105ce87: imul rax, rcx
    rax = t67;

    // 0x18105ce8b: sub rdi, rax
    rdi = t68;

    // 0x18105ce91: add rsi, rax
    rsi = t69;

    // 0x18105ce94: mov r9, r11
    r9 = v9377;

    // 0x18105ce97: imul rdi, r11
    rdi = v9580;

    // 0x18105ce9b: add rsi, rdi
    rsi = t70;

    // 0x18105cebb: mov rdi, qword ptr [rbp - 0x3e0]
    rdi = v3881;

    // 0x18105cec2: mov r11, r14
    r11 = v9453;

    // 0x18105ced9: imul rsi, rcx
    rsi = t71;

    // 0x18105cee3: sub rax, rsi
    rax = t72;

    // 0x18105cee9: add rdx, rsi
    rdx = t73;

    // 0x18105ceec: imul rax, r9
    rax = v9682;

    // 0x18105cef0: add rdx, rax
    rdx = t74;

    // 0x18105cf0d: mov r8, r11
    r8 = v9642;

    // 0x18105cf13: imul r8, rcx
    r8 = t75;

    // 0x18105cf1a: sub rsi, r8
    rsi = t76;

    // 0x18105cf20: add r13, r8
    r13 = t77;

    // 0x18105cf23: imul rsi, r9
    rsi = v9759;

    // 0x18105cf27: add r13, rsi
    r13 = t78;

    // 0x18105cf34: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2840;

    // 0x18105cf38: xor rdi, rsi
    rdi = t79;

    // 0x18105cf3b: imul rdi, rsi
    rdi = t80;

    // 0x18105cf3f: mov rcx, rdi
    rcx = v9806;

    // 0x18105cf42: shr rcx, 0x3c
    rcx = t81;

    // 0x18105cf46: mov r8, rdi
    r8 = v9806;

    // 0x18105cf49: shr r8, 0x20
    r8 = t82;

    // 0x18105cf4d: shr r8, cl
    r8 = t83;

    // 0x18105cf50: xor r8, rdi
    r8 = t84;

    // 0x18105cf53: imul r8, rsi
    r8 = t85;

    // 0x18105cf57: mov r14, r8
    r14 = v9842;

    // 0x18105cf76: mov rsi, rcx
    rsi = v9850;

    // 0x18105cf79: mov r10, rcx
    r10 = v9850;

    // 0x18105cf7c: xor rsi, rax
    rsi = v9854;

    // 0x18105cf83: mov rcx, rsi
    rcx = v9867;

    // 0x18105cf8a: mov r8, rsi
    r8 = v9867;

    // 0x18105cf91: shr r8, cl
    r8 = v9882;

    // 0x18105cf9e: mov r9, r10
    r9 = v9858;

    // 0x18105cfa1: xor r9, rdi
    r9 = v9896;

    // 0x18105cfa8: mov rcx, r9
    rcx = v9907;

    // 0x18105cfaf: mov rbx, r9
    rbx = v9907;

    // 0x18105cfb9: xor r14, qword ptr [rbp - 0xb8]
    r14 = t86;

    // 0x18105cfe5: mov rbx, rcx
    rbx = v9985;

    // 0x18105cff9: mov rdi, r10
    rdi = v9858;

    // 0x18105cffc: xor rdi, rsi
    rdi = v10005;

    // 0x18105d003: mov rcx, rdi
    rcx = v10016;

    // 0x18105d00a: mov r9, rdi
    r9 = v10016;

    // 0x18105d02b: mov r9, rcx
    r9 = v10065;

    // 0x18105d03f: add r11, r14
    r11 = t87;

    // 0x18105d042: mov cl, byte ptr [rbp - 0x178]
    rcx = t88;

    // 0x18105d048: and cl, byte ptr [rbp - 0x80]
    rcx = t89;

    // 0x18105d04b: movzx esi, cl
    rsi = t90;

    // 0x18105d04e: and esi, dword ptr [rbp - 0x180]
    rsi = t91;

    // 0x18105d067: imul rsi, r11
    rsi = t92;

    // 0x18105d06d: mov rcx, r9
    rcx = v10072;

    // 0x18105d081: mov rbx, r10
    rbx = v9858;

    // 0x18105d08b: xor rbx, r9
    rbx = v10169;

    // 0x18105d092: mov rcx, rbx
    rcx = v10191;

    // 0x18105d099: mov r14, rbx
    r14 = v10191;

    // 0x18105d0d5: mov r14, rcx
    r14 = v10269;

    // 0x18105d0e2: mov r9, r10
    r9 = v9858;

    // 0x18105d0e5: xor r9, rdx
    r9 = v10273;

    // 0x18105d0ec: mov rcx, r9
    rcx = v10284;

    // 0x18105d0f3: mov rbx, r9
    rbx = v10284;

    // 0x18105d122: sub rcx, rsi
    rcx = t93;

    // 0x18105d129: add rcx, rsi
    rcx = v10147;

    // 0x18105d12c: mov r14, rcx
    r14 = v10382;

    // 0x18105d140: mov rdx, r15
    rdx = v10405;

    // 0x18105d168: mov rdx, rsi
    rdx = v10459;

    // 0x18105d182: mov rdx, r15
    rdx = v10405;

    // 0x18105d19c: mov rdx, rsi
    rdx = v10459;

    // 0x18105d1ae: or rcx, rdx
    rcx = v10567;

    // 0x18105d1b1: mov rdx, r15
    rdx = v10405;

    // 0x18105d1c3: or rdx, rcx
    rdx = v10574;

    // 0x18105d1c6: mov rcx, r15
    rcx = v10405;

    // 0x18105d1e5: or rdx, rcx
    rdx = v10635;

    // 0x18105d1e8: mov rcx, r15
    rcx = v10405;

    // 0x18105d1f0: mov r12, rcx
    r12 = v10660;

    // 0x18105d204: or rdx, rcx
    rdx = v10669;

    // 0x18105d211: mov rdi, rdx
    rdi = v10685;

    // 0x18105d214: xor rdi, rax
    rdi = v10692;

    // 0x18105d21b: mov rcx, rdi
    rcx = v10703;

    // 0x18105d222: mov r8, rdi
    r8 = v10703;

    // 0x18105d239: mov r9, rdx
    r9 = v10685;

    // 0x18105d23c: xor r9, rdi
    r9 = v10739;

    // 0x18105d243: mov rcx, r9
    rcx = v10750;

    // 0x18105d24a: mov rbx, r9
    rbx = v10750;

    // 0x18105d25f: sub r11, r14
    r11 = t94;

    // 0x18105d266: mov r14, r15
    r14 = v10405;

    // 0x18105d274: mov rcx, rsi
    rcx = v10459;

    // 0x18105d277: mov r11, rsi
    r11 = v10459;

    // 0x18105d28c: mov rcx, r15
    rcx = v10405;

    // 0x18105d29a: mov r10, rcx
    r10 = v10879;

    // 0x18105d2d8: mov r9, rdx
    r9 = v10685;

    // 0x18105d2db: xor r9, rsi
    r9 = v10951;

    // 0x18105d2e2: mov rcx, r9
    rcx = v10962;

    // 0x18105d2e9: mov rbx, r9
    rbx = v10962;

    // 0x18105d31f: xor rdx, rbx
    rdx = v11034;

    // 0x18105d326: mov rcx, rdx
    rcx = v11043;

    // 0x18105d32d: mov rsi, rdx
    rsi = v11043;

    // 0x18105d347: or r9, rdi
    r9 = v10935;

    // 0x18105d36c: or rax, r9
    rax = v11076;

    // 0x18105d3d2: mov rcx, r11
    rcx = v11263;

    // 0x18105d3de: mov rsi, r9
    rsi = v11274;

    // 0x18105d3eb: mov rcx, rdx
    rcx = v11293;

    // 0x18105d3ee: mov rdi, rdx
    rdi = v11293;

    // 0x18105d3fc: or rax, rcx
    rax = v11310;

    // 0x18105d406: mov rcx, r11
    rcx = v11263;

    // 0x18105d40d: mov rdx, r9
    rdx = v11274;

    // 0x18105d44f: or rax, rcx
    rax = v11435;

    // 0x18105d452: mov rcx, rsi
    rcx = v11412;

    // 0x18105d455: mov rdi, rsi
    rdi = v11412;

    // 0x18105d470: or rax, rcx
    rax = v11473;

    // 0x18105d4cc: or rax, rcx
    rax = v11613;

    // 0x18105d4cf: mov rcx, r8
    rcx = v11598;

    // 0x18105d4e3: or rax, rcx
    rax = v11638;

    // 0x18105d52d: or rax, rcx
    rax = v11767;

    // 0x18105d543: mov rdx, rdi
    rdx = v11818;

    // 0x18105d546: mov r8, rdi
    r8 = v11818;

    // 0x18105d561: or rax, rdx
    rax = v11835;

    // 0x18105d5aa: or rax, rcx
    rax = v11962;

    // 0x18105d5b7: mov rdi, rax
    rdi = v11978;

    // 0x18105d5ba: xor rdi, rdx
    rdi = v11985;

    // 0x18105d5c1: mov rcx, rdi
    rcx = v11996;

    // 0x18105d5c8: mov r8, rdi
    r8 = v11996;

    // 0x18105d5dc: mov rbx, rax
    rbx = v11978;

    // 0x18105d5df: xor rbx, r10
    rbx = v12025;

    // 0x18105d5e6: mov rcx, rbx
    rcx = v12036;

    // 0x18105d5ed: mov r15, rbx
    r15 = v12036;

    // 0x18105d62a: mov rdi, rax
    rdi = v11978;

    // 0x18105d635: xor rdi, rdx
    rdi = v12120;

    // 0x18105d63c: mov rcx, rdi
    rcx = v12137;

    // 0x18105d643: mov r15, rdi
    r15 = v12137;

    // 0x18105d684: xor rax, r10
    rax = v12223;

    // 0x18105d68b: mov rcx, rax
    rcx = v12232;

    // 0x18105d692: mov rdx, rax
    rdx = v12232;

    // 0x18105d6ce: mov rcx, r11
    rcx = v11263;

    // 0x18105d6d5: mov rax, r14
    rax = v11584;

    // 0x18105d6dc: mov r8, r9
    r8 = v11274;

    // 0x18105d6e3: mov rdx, rsi
    rdx = v11586;

    // 0x18105d6ec: mov r10, rax
    r10 = v12365;

    // 0x18105d6fb: mov rax, r11
    rax = v11263;

    // 0x18105d709: mov rax, r14
    rax = v11584;

    // 0x18105d710: mov r12, r9
    r12 = v11274;

    // 0x18105d717: mov rdi, rsi
    rdi = v11586;

    // 0x18105d76a: mov r15, r9
    r15 = v11274;

    // 0x18105d771: mov r13, r11
    r13 = v11263;

    // 0x18105d822: mov rdi, r14
    rdi = v11584;

    // 0x18105d829: mov rdx, rsi
    rdx = v11586;

    // 0x18105d852: mov rdi, r14
    rdi = v11584;

    // 0x18105d859: mov r13, rsi
    r13 = v11586;

    // 0x18105d88d: mov rdi, r11
    rdi = v11263;

    // 0x18105d894: mov rdx, r9
    rdx = v11274;

    // 0x18105d8a2: mov rdi, rax
    rdi = v13087;

    // 0x18105d8b0: or r15, rdi
    r15 = v13102;

    // 0x18105d8b8: mov rdi, r11
    rdi = v11263;

    // 0x18105d8bf: mov r13, r9
    r13 = v11274;

    // 0x18105d8f7: or r15, rdx
    r15 = v13213;

    // 0x18105d8fa: mov rbx, qword ptr [rbp - 0x228]
    rbx = v10459;

    // 0x18105d917: mov rdi, rax
    rdi = v13266;

    // 0x18105d932: or r15, rdi
    r15 = v13281;

    // 0x18105d977: or r15, rdx
    r15 = v13401;

    // 0x18105d981: mov rdx, rax
    rdx = v13432;

    // 0x18105d99c: or r15, rdx
    r15 = v13447;

    // 0x18105d9e3: or r15, rax
    r15 = v13563;

    // 0x18105d9e6: mov rax, rcx
    rax = v13548;

    // 0x18105d9e9: mov r8, rcx
    r8 = v13548;

    // 0x18105da04: or r15, rax
    r15 = v13601;

    // 0x18105da1a: mov r10, rbx
    r10 = v13236;

    // 0x18105da52: or r15, rax
    r15 = v13736;

    // 0x18105da5f: mov rdx, r15
    rdx = v13752;

    // 0x18105da62: xor rdx, rax
    rdx = v13759;

    // 0x18105da69: mov rcx, rdx
    rcx = v13770;

    // 0x18105da70: mov r8, rdx
    r8 = v13770;

    // 0x18105da84: mov rbx, r15
    rbx = v13752;

    // 0x18105da87: xor rbx, rdi
    rbx = v13799;

    // 0x18105da8e: mov rcx, rbx
    rcx = v13810;

    // 0x18105da95: mov r13, rbx
    r13 = v13810;

    // 0x18105dad2: mov rdx, r15
    rdx = v13752;

    // 0x18105dadb: xor rdx, rax
    rdx = v13894;

    // 0x18105dae2: mov rcx, rdx
    rcx = v13911;

    // 0x18105dae9: mov rdi, rdx
    rdi = v13911;

    // 0x18105db18: mov rdx, r14
    rdx = v11584;

    // 0x18105db27: mov rcx, rsi
    rcx = v11586;

    // 0x18105db30: mov rbx, rdx
    rbx = v14024;

    // 0x18105db3f: mov rdx, r14
    rdx = v11584;

    // 0x18105db46: mov rdi, rsi
    rdi = v11586;

    // 0x18105db9d: mov r12, rax
    r12 = v14219;

    // 0x18105dba7: mov rax, r14
    rax = v11584;

    // 0x18105dbae: mov rdi, rsi
    rdi = v11586;

    // 0x18105dc05: mov r12, rdi
    r12 = v14382;

    // 0x18105dc59: mov rcx, r9
    rcx = v11274;

    // 0x18105dc60: mov rdi, r11
    rdi = v11263;

    // 0x18105dc8f: mov rcx, r9
    rcx = v11274;

    // 0x18105dc96: mov rbx, r11
    rbx = v11263;

    // 0x18105dcc9: mov rcx, r14
    rcx = v11584;

    // 0x18105dcd0: mov rax, rsi
    rax = v11586;

    // 0x18105dcde: mov rcx, rdi
    rcx = v14762;

    // 0x18105dce1: mov r12, rdi
    r12 = v14762;

    // 0x18105dcef: or rdx, rcx
    rdx = v14779;

    // 0x18105dcf9: mov rcx, r14
    rcx = v11584;

    // 0x18105dd00: mov rdi, rsi
    rdi = v11586;

    // 0x18105dd3b: or rdx, rax
    rdx = v14908;

    // 0x18105dd51: mov rcx, r12
    rcx = v14950;

    // 0x18105dd65: or rdx, rcx
    rdx = v14954;

    // 0x18105ddc1: or rdx, rax
    rdx = v15125;

    // 0x18105ddcb: mov rax, rsi
    rax = v15147;

    // 0x18105dde6: or rdx, rax
    rdx = v15162;

    // 0x18105de21: or rdx, rax
    rdx = v15275;

    // 0x18105de37: mov rcx, rsi
    rcx = v15317;

    // 0x18105de4b: or rdx, rcx
    rdx = v15321;

    // 0x18105de90: or rdx, rax
    rdx = v15453;

    // 0x18105de9d: mov r9, rdx
    r9 = v15460;

    // 0x18105dea0: xor r9, rdi
    r9 = v15467;

    // 0x18105dea7: mov rcx, r9
    rcx = v15478;

    // 0x18105deae: mov rsi, r9
    rsi = v15478;

    // 0x18105dec2: mov r14, rdx
    r14 = v15460;

    // 0x18105dec5: xor r14, rbx
    r14 = v15507;

    // 0x18105decc: mov rcx, r14
    rcx = v15518;

    // 0x18105ded3: mov rax, r14
    rax = v15518;

    // 0x18105df1f: xor r15, rsi
    r15 = v15617;

    // 0x18105df26: mov rcx, r15
    rcx = v15626;

    // 0x18105df2d: mov rdi, r15
    rdi = v15626;

    // 0x18105df6b: mov rdi, rdx
    rdi = v15460;

    // 0x18105df74: xor rdi, rsi
    rdi = v15708;

    // 0x18105df7b: mov rcx, rdi
    rcx = v15725;

    // 0x18105df82: mov r8, rdi
    r8 = v15725;

    // 0x18105dfc1: xor rdx, rsi
    rdx = v15798;

    // 0x18105dfc8: mov rcx, rdx
    rcx = v15813;

    // 0x18105dfcf: mov rdi, rdx
    rdi = v15813;

    // 0x18105e010: mov rdi, qword ptr [rbp - 8]
    rdi = v3743;

    // 0x18105e014: xor rdi, rcx
    rdi = v15895;

    // 0x18105e01f: mov rcx, rdi
    rcx = v15912;

    // 0x18105e037: mov r9, qword ptr [rbp - 0x18]
    r9 = v5305;

    // 0x18105e03b: xor r9, rcx
    r9 = v15950;

    // 0x18105e046: mov rcx, r9
    rcx = v15961;

    // 0x18105e05e: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v8663;

    // 0x18105e065: xor r13, rcx
    r13 = v15999;

    // 0x18105e06c: mov rcx, r13
    rcx = v16010;

    // 0x18105e073: mov r15, r13
    r15 = v16010;

    // 0x18105e08d: mov rbx, qword ptr [rbp - 0x238]
    rbx = v7109;

    // 0x18105e094: xor rbx, rax
    rbx = v16053;

    // 0x18105e09b: mov rcx, rbx
    rcx = v16064;

    // 0x18105e0a2: mov rdx, rbx
    rdx = v16064;

    // 0x18105e0b6: mov r12, qword ptr [rbp - 0x390]
    r12 = v3907;

    // 0x18105e0bd: mov rax, r12
    rax = v16095;

    // 0x18105e0c0: xor rax, rcx
    rax = t95;

    // 0x18105e0c3: imul rax, rcx
    rax = t96;

    // 0x18105e0c7: mov rcx, rax
    rcx = v16106;

    // 0x18105e0ca: shr rcx, 0x3c
    rcx = t97;

    // 0x18105e0ce: mov r14, rax
    r14 = v16106;

    // 0x18105e0d1: shr r14, 0x20
    r14 = t98;

    // 0x18105e0d5: shr r14, cl
    r14 = t99;

    // 0x18105e0e2: mov r8, r12
    r8 = v16095;

    // 0x18105e0e5: mov r11, r12
    r11 = v16095;

    // 0x18105e0e8: xor r8, r10
    r8 = t100;

    // 0x18105e0eb: imul r8, r10
    r8 = t101;

    // 0x18105e0ef: mov rcx, r8
    rcx = v16148;

    // 0x18105e0f2: shr rcx, 0x3c
    rcx = t102;

    // 0x18105e0f6: mov r12, r8
    r12 = v16148;

    // 0x18105e0f9: shr r12, 0x20
    r12 = t103;

    // 0x18105e0fd: shr r12, cl
    r12 = t104;

    // 0x18105e104: mov rsi, rdi
    rsi = v15943;

    // 0x18105e183: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10794;

    // 0x18105e195: mov rcx, rsi
    rcx = v16194;

    // 0x18105e198: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v10382;

    // 0x18105e19f: sub rcx, rsi
    rcx = t105;

    // 0x18105e1a2: add rcx, rdx
    rcx = t106;

    // 0x18105e1a5: sub rcx, rdi
    rcx = v16347;

    // 0x18105e1b2: add r13, rcx
    r13 = t107;

    // 0x18105e1b5: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v3790;

    // 0x18105e1bc: lea rdx, [rsi + rcx]
    rdx = t108;

    // 0x18105e1c0: add rdx, rdi
    rdx = v16375;

    // 0x18105e1c3: add rdi, rsi
    rdi = v16337;

    // 0x18105e1ca: imul r13, qword ptr [rbp - 0x88]
    r13 = v16365;

    // 0x18105e1d2: mov rcx, rdi
    rcx = v16385;

    // 0x18105e1d5: neg rcx
    rcx = t109;

    // 0x18105e1d8: sub rcx, r13
    rcx = t110;

    // 0x18105e1e5: add rsi, rcx
    rsi = t111;

    // 0x18105e1e8: xor r14, rax
    r14 = t112;

    // 0x18105e1f5: imul r14, rax
    r14 = t113;

    // 0x18105e1f9: xor r12, r8
    r12 = t114;

    // 0x18105e1fc: imul r12, r10
    r12 = t115;

    // 0x18105e200: add rdx, r13
    rdx = t116;

    // 0x18105e203: mov rax, qword ptr [rbp - 0xb0]
    rax = v2842;

    // 0x18105e20a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2875;

    // 0x18105e217: imul rsi, rax
    rsi = v16428;

    // 0x18105e21f: add rdx, rsi
    rdx = t117;

    // 0x18105e226: xor r14, r12
    r14 = t118;

    // 0x18105e238: sete cl
    rcx = t119;

    // 0x18105e23b: mov ebx, ecx
    rbx = t120;

    // 0x18105e24d: mov rdx, r11
    rdx = v16139;

    // 0x18105e250: xor rdx, rax
    rdx = t121;

    // 0x18105e253: imul rdx, rax
    rdx = t122;

    // 0x18105e257: mov rcx, rdx
    rcx = v16571;

    // 0x18105e25a: shr rcx, 0x3c
    rcx = t123;

    // 0x18105e25e: mov rsi, rdx
    rsi = v16571;

    // 0x18105e261: shr rsi, 0x20
    rsi = t124;

    // 0x18105e265: shr rsi, cl
    rsi = t125;

    // 0x18105e268: xor rsi, rdx
    rsi = t126;

    // 0x18105e26b: imul rsi, rax
    rsi = t127;

    // 0x18105e26f: xor rsi, r12
    rsi = t128;

    // 0x18105e281: sete cl
    rcx = t129;

    // 0x18105e284: mov r8, rcx
    r8 = v16635;

    // 0x18105e295: mov rdx, r11
    rdx = v16139;

    // 0x18105e298: mov r10, r11
    r10 = v16139;

    // 0x18105e29b: xor rdx, rax
    rdx = t130;

    // 0x18105e29e: imul rdx, rax
    rdx = t131;

    // 0x18105e2a2: mov rcx, rdx
    rcx = v16663;

    // 0x18105e2a5: shr rcx, 0x3c
    rcx = t132;

    // 0x18105e2a9: mov rsi, rdx
    rsi = v16663;

    // 0x18105e2ac: shr rsi, 0x20
    rsi = t133;

    // 0x18105e2b0: shr rsi, cl
    rsi = t134;

    // 0x18105e2b3: mov ecx, ebx
    rcx = t120;

    // 0x18105e2b5: and cl, r8b
    rcx = t135;

    // 0x18105e2ba: and bl, cl
    rbx = t136;

    // 0x18105e2bc: xor rsi, rdx
    rsi = t137;

    // 0x18105e2bf: imul rsi, rax
    rsi = t138;

    // 0x18105e2c3: xor rsi, r12
    rsi = t139;

    // 0x18105e2d5: sete cl
    rcx = t140;

    // 0x18105e2e5: xor r10, rax
    r10 = t141;

    // 0x18105e2e8: imul r10, rax
    r10 = t142;

    // 0x18105e2ec: mov rcx, r10
    rcx = v16763;

    // 0x18105e2ef: shr rcx, 0x3c
    rcx = t143;

    // 0x18105e2f3: mov r14, r10
    r14 = v16763;

    // 0x18105e2f6: shr r14, 0x20
    r14 = t144;

    // 0x18105e2fa: shr r14, cl
    r14 = t145;

    // 0x18105e319: mov r15, rsi
    r15 = v16809;

    // 0x18105e31c: xor r15, rcx
    r15 = v16811;

    // 0x18105e323: mov rcx, r15
    rcx = v16822;

    // 0x18105e32a: mov r11, r15
    r11 = v16822;

    // 0x18105e33e: mov r9, rsi
    r9 = v16809;

    // 0x18105e341: xor r9, rcx
    r9 = v16851;

    // 0x18105e348: mov rcx, r9
    rcx = v16862;

    // 0x18105e34f: mov rdi, r9
    rdi = v16862;

    // 0x18105e363: mov r8, rsi
    r8 = v16809;

    // 0x18105e36d: xor r8, rcx
    r8 = v16891;

    // 0x18105e374: mov rcx, r8
    rcx = v16913;

    // 0x18105e37b: mov rdx, r8
    rdx = v16913;

    // 0x18105e38f: xor rsi, rax
    rsi = v16942;

    // 0x18105e396: mov rcx, rsi
    rcx = v16951;

    // 0x18105e39d: mov rax, rsi
    rax = v16951;

    // 0x18105e3a7: movzx ebx, bl
    rbx = t146;

    // 0x18105e3aa: xor r14, r10
    r14 = t147;

    // 0x18105e3b7: imul r14, rcx
    r14 = t148;

    // 0x18105e3bb: xor r14, r12
    r14 = t149;

    // 0x18105e3c5: sub r14, qword ptr [rbp - 0x50]
    r14 = t150;

    // 0x18105e3c9: sub r14, r13
    r14 = t151;

    // 0x18105e3cc: sub r14, qword ptr [rbp - 0x20]
    r14 = t152;

    // 0x18105e3da: add r10, r14
    r10 = t153;

    // 0x18105e3dd: and ebx, dword ptr [rbp - 0x18]
    rbx = t154;

    // 0x18105e3e7: imul r10, rbx
    r10 = t155;

    // 0x18105e3eb: add r10, qword ptr [rbp - 8]
    r10 = t156;

    // 0x18105e449: or rdi, rcx
    rdi = v17126;

    // 0x18105e46d: or rcx, rdi
    rcx = v17162;

    // 0x18105e470: sete r13b
    r13 = t157;

    // 0x18105e490: mov r10, rsi
    r10 = v17224;

    // 0x18105e493: xor r10, r9
    r10 = v17226;

    // 0x18105e49a: mov rcx, r10
    rcx = v17237;

    // 0x18105e4a1: mov r8, r10
    r8 = v17237;

    // 0x18105e4a8: shr r8, cl
    r8 = v17252;

    // 0x18105e4b5: mov rdi, rsi
    rdi = v17224;

    // 0x18105e4b8: xor rdi, rax
    rdi = v17266;

    // 0x18105e4bf: mov rcx, rdi
    rcx = v17277;

    // 0x18105e4c6: mov r11, rdi
    r11 = v17277;

    // 0x18105e4da: mov r14, rsi
    r14 = v17224;

    // 0x18105e4dd: xor r14, rbx
    r14 = v17306;

    // 0x18105e4e4: mov rcx, r14
    rcx = v17317;

    // 0x18105e4eb: mov r15, r14
    r15 = v17317;

    // 0x18105e4ff: xor rsi, r12
    rsi = v17346;

    // 0x18105e506: mov rcx, rsi
    rcx = v17355;

    // 0x18105e50d: mov rdx, rsi
    rdx = v17355;

    // 0x18105e54c: or rcx, rax
    rcx = v17415;

    // 0x18105e566: mov r8d, r13d
    r8 = t158;

    // 0x18105e569: neg r8b
    r8 = t159;

    // 0x18105e56e: or rax, rcx
    rax = v17449;

    // 0x18105e57f: mov rax, qword ptr [rbp - 0x318]
    rax = v7564;

    // 0x18105e586: mov r9, rax
    r9 = v17512;

    // 0x18105e589: xor r9, rcx
    r9 = v17510;

    // 0x18105e590: mov rcx, r9
    rcx = v17523;

    // 0x18105e597: mov r10, r9
    r10 = v17523;

    // 0x18105e59e: shr r10, cl
    r10 = v17538;

    // 0x18105e5ab: mov rdx, rax
    rdx = v17512;

    // 0x18105e5ae: xor rdx, rdi
    rdx = v17552;

    // 0x18105e5b5: mov rcx, rdx
    rcx = v17563;

    // 0x18105e5bc: mov r11, rdx
    r11 = v17563;

    // 0x18105e5d0: mov r14, rax
    r14 = v17512;

    // 0x18105e5d3: xor r14, rbx
    r14 = v17592;

    // 0x18105e5da: mov rcx, r14
    rcx = v17603;

    // 0x18105e5e1: mov r15, r14
    r15 = v17603;

    // 0x18105e5f5: xor rax, r12
    rax = v17632;

    // 0x18105e5fc: mov rcx, rax
    rcx = v17641;

    // 0x18105e603: mov r13, rax
    r13 = v17641;

    // 0x18105e656: or rsi, rcx
    rsi = v17720;

    // 0x18105e672: or rax, rsi
    rax = v17754;

    // 0x18105e678: mov rax, qword ptr [rbp - 0x3f0]
    rax = v4899;

    // 0x18105e695: mov r9, rax
    r9 = v17821;

    // 0x18105e698: xor r9, r13
    r9 = v17823;

    // 0x18105e69f: mov rcx, r9
    rcx = v17834;

    // 0x18105e6a6: mov rsi, r9
    rsi = v17834;

    // 0x18105e6ba: mov rbx, rax
    rbx = v17821;

    // 0x18105e6bd: xor rax, rcx
    rax = v17863;

    // 0x18105e6c4: mov rcx, rax
    rcx = v17874;

    // 0x18105e6cb: mov rdi, rax
    rdi = v17874;

    // 0x18105e6df: mov r11, rbx
    r11 = v17865;

    // 0x18105e6e2: mov r12, rbx
    r12 = v17865;

    // 0x18105e6ec: xor r11, r10
    r11 = v17903;

    // 0x18105e6f3: mov rcx, r11
    rcx = v17927;

    // 0x18105e6fa: mov rbx, r11
    rbx = v17927;

    // 0x18105e701: shr rbx, cl
    rbx = v17942;

    // 0x18105e70e: xor r12, r14
    r12 = v17956;

    // 0x18105e715: mov rcx, r12
    rcx = v17965;

    // 0x18105e71c: mov r15, r12
    r15 = v17965;

    // 0x18105e777: or rcx, rax
    rcx = v18062;

    // 0x18105e793: or rax, rcx
    rax = v18096;

    // 0x18105e7b2: mov r10, rsi
    r10 = v18163;

    // 0x18105e7b5: xor r10, rax
    r10 = v18165;

    // 0x18105e7bc: mov rcx, r10
    rcx = v18176;

    // 0x18105e7c3: mov r8, r10
    r8 = v18176;

    // 0x18105e7d7: mov rdi, rsi
    rdi = v18163;

    // 0x18105e7da: xor rdi, r9
    rdi = v18205;

    // 0x18105e7e1: mov rcx, rdi
    rcx = v18216;

    // 0x18105e7e8: mov r11, rdi
    r11 = v18216;

    // 0x18105e7fc: mov r14, rsi
    r14 = v18163;

    // 0x18105e7ff: xor r14, rbx
    r14 = v18245;

    // 0x18105e806: mov rcx, r14
    rcx = v18256;

    // 0x18105e80d: mov r15, r14
    r15 = v18256;

    // 0x18105e821: xor rsi, r12
    rsi = v18285;

    // 0x18105e828: mov rcx, rsi
    rcx = v18294;

    // 0x18105e82f: mov r13, rsi
    r13 = v18294;

    // 0x18105e83e: mov rax, qword ptr [rbp - 8]
    rax = v18010;

    // 0x18105e88c: or rcx, rax
    rcx = v18393;

    // 0x18105e8a8: or rax, rcx
    rax = v18427;

    // 0x18105e8ae: mov rax, qword ptr [rbp - 0x338]
    rax = v7078;

    // 0x18105e8c8: mov r10, rsi
    r10 = v18494;

    // 0x18105e8cb: xor r10, rax
    r10 = v18496;

    // 0x18105e8d2: mov rcx, r10
    rcx = v18507;

    // 0x18105e8d9: mov r8, r10
    r8 = v18507;

    // 0x18105e8ed: mov rdi, rsi
    rdi = v18494;

    // 0x18105e8f0: xor rdi, rax
    rdi = v18536;

    // 0x18105e8f7: mov rcx, rdi
    rcx = v18547;

    // 0x18105e8fe: mov r11, rdi
    r11 = v18547;

    // 0x18105e912: mov r14, rsi
    r14 = v18494;

    // 0x18105e915: xor r14, rbx
    r14 = v18576;

    // 0x18105e91c: mov rcx, r14
    rcx = v18587;

    // 0x18105e923: mov r15, r14
    r15 = v18587;

    // 0x18105e937: xor rsi, r12
    rsi = v18616;

    // 0x18105e93e: mov rcx, rsi
    rcx = v18625;

    // 0x18105e945: mov r13, rsi
    r13 = v18625;

    // 0x18105e955: mov r9, qword ptr [rbp - 8]
    r9 = v18341;

    // 0x18105e99b: or rcx, rax
    rcx = v18711;

    // 0x18105e9b7: or rax, rcx
    rax = v18745;

    // 0x18105e9d9: mov r10, rsi
    r10 = v18812;

    // 0x18105e9dc: xor r10, r13
    r10 = v18814;

    // 0x18105e9e3: mov rcx, r10
    rcx = v18825;

    // 0x18105e9ea: mov r8, r10
    r8 = v18825;

    // 0x18105e9fe: mov rdi, rsi
    rdi = v18812;

    // 0x18105ea01: xor rdi, rax
    rdi = v18854;

    // 0x18105ea08: mov rcx, rdi
    rcx = v18865;

    // 0x18105ea0f: mov r11, rdi
    r11 = v18865;

    // 0x18105ea19: mov rbx, rsi
    rbx = v18812;

    // 0x18105ea26: xor rbx, rcx
    rbx = v18896;

    // 0x18105ea2d: mov rcx, rbx
    rcx = v18905;

    // 0x18105ea34: mov r14, rbx
    r14 = v18905;

    // 0x18105ea48: xor rsi, r15
    rsi = v18934;

    // 0x18105ea4f: mov rcx, rsi
    rcx = v18943;

    // 0x18105ea56: mov r12, rsi
    r12 = v18943;

    // 0x18105ea70: and r9, rcx
    r9 = v18987;

    // 0x18105eab9: or rcx, rax
    rcx = v19045;

    // 0x18105ead5: or rax, rcx
    rax = v19081;

    // 0x18105eadb: mov rax, qword ptr [rbp - 0x388]
    rax = v4679;

    // 0x18105eaee: mov r9, rsi
    r9 = v19148;

    // 0x18105eafb: xor r9, rax
    r9 = v19152;

    // 0x18105eb02: mov rcx, r9
    rcx = v19161;

    // 0x18105eb09: mov r8, r9
    r8 = v19161;

    // 0x18105eb1d: mov rdi, rsi
    rdi = v19148;

    // 0x18105eb20: xor rdi, r13
    rdi = v19190;

    // 0x18105eb27: mov rcx, rdi
    rcx = v19201;

    // 0x18105eb2e: mov r10, rdi
    r10 = v19201;

    // 0x18105eb42: mov rbx, rsi
    rbx = v19148;

    // 0x18105eb45: xor rbx, r11
    rbx = v19230;

    // 0x18105eb4c: mov rcx, rbx
    rcx = v19241;

    // 0x18105eb53: mov r14, rbx
    r14 = v19241;

    // 0x18105eb67: xor rsi, r12
    rsi = v19270;

    // 0x18105eb6e: mov rcx, rsi
    rcx = v19279;

    // 0x18105eb75: mov r15, rsi
    r15 = v19279;

    // 0x18105eb8f: mov rax, qword ptr [rbp - 8]
    rax = v18996;

    // 0x18105eb93: and rax, rcx
    rax = v19323;

    // 0x18105ebdc: or rcx, rax
    rcx = v19385;

    // 0x18105ebf8: or rdx, rcx
    rdx = v19419;

    // 0x18105ebfe: mov rcx, qword ptr [rbp - 0x348]
    rcx = v8271;

    // 0x18105ec0e: mov r8, rdx
    r8 = v19486;

    // 0x18105ec1b: xor r8, rcx
    r8 = v19490;

    // 0x18105ec22: mov rcx, r8
    rcx = v19499;

    // 0x18105ec29: mov rsi, r8
    rsi = v19499;

    // 0x18105ec3d: mov r9, rdx
    r9 = v19486;

    // 0x18105ec40: xor r9, r12
    r9 = v19528;

    // 0x18105ec47: mov rcx, r9
    rcx = v19539;

    // 0x18105ec4e: mov r10, r9
    r10 = v19539;

    // 0x18105ec62: mov rbx, rdx
    rbx = v19486;

    // 0x18105ec65: xor rbx, r11
    rbx = v19568;

    // 0x18105ec6c: mov rcx, rbx
    rcx = v19579;

    // 0x18105ec73: mov r14, rbx
    r14 = v19579;

    // 0x18105ec87: xor rdx, r13
    rdx = v19608;

    // 0x18105ec8e: mov rcx, rdx
    rcx = v19617;

    // 0x18105ec95: mov r15, rdx
    r15 = v19617;

    // 0x18105ec9c: shr r15, cl
    r15 = v19632;

    // 0x18105ecaf: mov rdi, qword ptr [rbp - 8]
    rdi = v19334;

    // 0x18105ecb3: and rdi, rcx
    rdi = v19661;

    // 0x18105ecfc: or rcx, rax
    rcx = v19723;

    // 0x18105ed18: or rax, rcx
    rax = v19757;

    // 0x18105ed1e: mov r13, rdx
    r13 = v19805;

    // 0x18105ed21: mov rax, qword ptr [rbp - 0x350]
    rax = v8634;

    // 0x18105ed3b: mov r8, rax
    r8 = v19826;

    // 0x18105ed3e: xor r8, rsi
    r8 = v19828;

    // 0x18105ed45: mov rcx, r8
    rcx = v19839;

    // 0x18105ed4c: mov rdx, r8
    rdx = v19839;

    // 0x18105ed60: mov r9, rax
    r9 = v19826;

    // 0x18105ed63: xor r9, rdi
    r9 = v19868;

    // 0x18105ed6a: mov rcx, r9
    rcx = v19879;

    // 0x18105ed71: mov r10, r9
    r10 = v19879;

    // 0x18105ed85: mov rbx, rax
    rbx = v19826;

    // 0x18105ed88: xor rbx, r11
    rbx = v19908;

    // 0x18105ed8f: mov rcx, rbx
    rcx = v19919;

    // 0x18105ed96: mov r14, rbx
    r14 = v19919;

    // 0x18105edaa: xor rax, r15
    rax = v19948;

    // 0x18105edb1: mov rcx, rax
    rcx = v19957;

    // 0x18105edb8: mov r12, rax
    r12 = v19957;

    // 0x18105edf7: or rsi, rcx
    rsi = v20017;

    // 0x18105ee1a: or rax, rsi
    rax = v20051;

    // 0x18105ee23: mov rax, qword ptr [rbp - 0x368]
    rax = v6885;

    // 0x18105ee40: mov r8, rax
    r8 = v20144;

    // 0x18105ee43: xor r8, rsi
    r8 = v20146;

    // 0x18105ee4a: mov rcx, r8
    rcx = v20157;

    // 0x18105ee51: mov rdx, r8
    rdx = v20157;

    // 0x18105ee65: mov r9, rax
    r9 = v20144;

    // 0x18105ee68: xor r9, rdi
    r9 = v20186;

    // 0x18105ee6f: mov rcx, r9
    rcx = v20197;

    // 0x18105ee76: mov r10, r9
    r10 = v20197;

    // 0x18105ee8a: mov rbx, rax
    rbx = v20144;

    // 0x18105ee8d: xor rbx, r11
    rbx = v20226;

    // 0x18105ee94: mov rcx, rbx
    rcx = v20237;

    // 0x18105ee9b: mov r14, rbx
    r14 = v20237;

    // 0x18105eeaf: xor rax, r15
    rax = v20266;

    // 0x18105eeb6: mov rcx, rax
    rcx = v20275;

    // 0x18105eebd: mov r12, rax
    r12 = v20275;

    // 0x18105eefc: or rsi, rcx
    rsi = v20335;

    // 0x18105ef18: or rax, rsi
    rax = v20369;

    // 0x18105ef27: mov rax, qword ptr [rbp - 0x380]
    rax = v6699;

    // 0x18105ef44: mov r8, rax
    r8 = v20445;

    // 0x18105ef47: xor r8, rcx
    r8 = v20447;

    // 0x18105ef4e: mov rcx, r8
    rcx = v20458;

    // 0x18105ef55: mov rdx, r8
    rdx = v20458;

    // 0x18105ef69: mov r9, rax
    r9 = v20445;

    // 0x18105ef6c: xor r9, rdi
    r9 = v20487;

    // 0x18105ef73: mov rcx, r9
    rcx = v20498;

    // 0x18105ef7a: mov r11, r9
    r11 = v20498;

    // 0x18105ef8e: mov r14, rax
    r14 = v20445;

    // 0x18105ef91: xor r14, rbx
    r14 = v20527;

    // 0x18105ef98: mov rcx, r14
    rcx = v20538;

    // 0x18105ef9f: mov r15, r14
    r15 = v20538;

    // 0x18105efb3: xor rax, r13
    rax = v20567;

    // 0x18105efba: mov rcx, rax
    rcx = v20576;

    // 0x18105efc1: mov r12, rax
    r12 = v20576;

    // 0x18105efd0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20085;

    // 0x18105f038: or rsi, rcx
    rsi = v20712;

    // 0x18105f054: or rax, rsi
    rax = v20746;

    // 0x18105f063: mov rax, qword ptr [rbp - 0x360]
    rax = v8103;

    // 0x18105f07d: mov rsi, rax
    rsi = v20822;

    // 0x18105f080: xor rsi, rcx
    rsi = v20824;

    // 0x18105f087: mov rcx, rsi
    rcx = v20835;

    // 0x18105f08e: mov r8, rsi
    r8 = v20835;

    // 0x18105f0a2: mov r11, rax
    r11 = v20822;

    // 0x18105f0a5: xor r11, rdx
    r11 = v20864;

    // 0x18105f0ac: mov rcx, r11
    rcx = v20875;

    // 0x18105f0b3: mov r9, r11
    r9 = v20875;

    // 0x18105f0c7: mov r14, rax
    r14 = v20822;

    // 0x18105f0ca: xor r14, rbx
    r14 = v20904;

    // 0x18105f0d1: mov rcx, r14
    rcx = v20915;

    // 0x18105f0d8: mov r15, r14
    r15 = v20915;

    // 0x18105f0ec: xor rax, rdi
    rax = v20944;

    // 0x18105f0f3: mov rcx, rax
    rcx = v20953;

    // 0x18105f0fa: mov r12, rax
    r12 = v20953;

    // 0x18105f157: or rdx, rcx
    rdx = v21048;

    // 0x18105f173: or rax, rdx
    rax = v21082;

    // 0x18105f19e: mov r8, rax
    r8 = v21158;

    // 0x18105f1a1: xor r8, r12
    r8 = v21160;

    // 0x18105f1a8: mov rcx, r8
    rcx = v21171;

    // 0x18105f1af: mov rdx, r8
    rdx = v21171;

    // 0x18105f1b6: shr rdx, cl
    rdx = v21186;

    // 0x18105f1c3: mov rdi, rax
    rdi = v21158;

    // 0x18105f1c6: xor rdi, rcx
    rdi = v21200;

    // 0x18105f1cd: mov rcx, rdi
    rcx = v21211;

    // 0x18105f1d4: mov r9, rdi
    r9 = v21211;

    // 0x18105f1e8: mov rbx, rax
    rbx = v21158;

    // 0x18105f1eb: xor rbx, rsi
    rbx = v21240;

    // 0x18105f1f2: mov rcx, rbx
    rcx = v21251;

    // 0x18105f1f9: mov r14, rbx
    r14 = v21251;

    // 0x18105f20d: xor rax, r11
    rax = v21280;

    // 0x18105f214: mov rcx, rax
    rcx = v21289;

    // 0x18105f21b: mov r15, rax
    r15 = v21289;

    // 0x18105f270: or rsi, rcx
    rsi = v21375;

    // 0x18105f28c: or rcx, rsi
    rcx = v21409;

    // 0x18105f29c: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v6008;

    // 0x18105f2a3: mov r8, rdi
    r8 = v21461;

    // 0x18105f2a6: xor r8, rcx
    r8 = v21459;

    // 0x18105f2ad: mov rcx, r8
    rcx = v21472;

    // 0x18105f2b4: mov rdx, r8
    rdx = v21472;

    // 0x18105f2c8: mov r9, rdi
    r9 = v21461;

    // 0x18105f2cb: xor r9, rcx
    r9 = v21501;

    // 0x18105f2d2: mov rcx, r9
    rcx = v21512;

    // 0x18105f2d9: mov r11, r9
    r11 = v21512;

    // 0x18105f2ed: mov r14, rdi
    r14 = v21461;

    // 0x18105f2f0: xor r14, rbx
    r14 = v21541;

    // 0x18105f2f7: mov rcx, r14
    rcx = v21552;

    // 0x18105f2fe: mov r15, r14
    r15 = v21552;

    // 0x18105f312: xor rdi, r13
    rdi = v21581;

    // 0x18105f319: mov rcx, rdi
    rcx = v21590;

    // 0x18105f320: mov r12, rdi
    r12 = v21590;

    // 0x18105f334: and r10, rcx
    r10 = v21619;

    // 0x18105f389: or rcx, rax
    rcx = v21680;

    // 0x18105f3ae: or rax, rcx
    rax = v21714;

    // 0x18105f3d2: mov rax, r9
    rax = v21800;

    // 0x18105f3d5: xor rax, rcx
    rax = v21802;

    // 0x18105f3dc: mov rcx, rax
    rcx = v21813;

    // 0x18105f3e3: mov r8, rax
    r8 = v21813;

    // 0x18105f3f7: mov r11, r9
    r11 = v21800;

    // 0x18105f3fa: xor r11, rcx
    r11 = v21842;

    // 0x18105f401: mov rcx, r11
    rcx = v21853;

    // 0x18105f408: mov r14, r11
    r14 = v21853;

    // 0x18105f41c: mov r15, r9
    r15 = v21800;

    // 0x18105f41f: xor r15, r12
    r15 = v21882;

    // 0x18105f426: mov rcx, r15
    rcx = v21893;

    // 0x18105f42d: mov r13, r15
    r13 = v21893;

    // 0x18105f441: xor r9, rbx
    r9 = v21922;

    // 0x18105f448: mov rcx, r9
    rcx = v21931;

    // 0x18105f44f: mov rdx, r9
    rdx = v21931;

    // 0x18105f463: and r10, rcx
    r10 = v21960;

    // 0x18105f4b8: or rcx, rax
    rcx = v22021;

    // 0x18105f4dd: or rax, rcx
    rax = v22055;

    // 0x18105f4ed: and r10, rax
    r10 = v22124;

    // 0x18105f504: mov rax, qword ptr [rbp - 8]
    rax = v19672;

    // 0x18105f516: mov rdi, rax
    rdi = v22152;

    // 0x18105f51c: mov rcx, rax
    rcx = v22162;

    // 0x18105f533: mov rax, rdi
    rax = v22160;

    // 0x18105f547: mov r9, rax
    r9 = v22199;

    // 0x18105f55e: add r9, qword ptr [rbp - 0x440]
    r9 = v22204;

    // 0x18105f565: adc r10, qword ptr [rbp - 0x1f0]
    r10 = v22218;

    // 0x18105f56c: mov edx, dword ptr [rbp - 0x1c0]
    rdx = t160;

    // 0x18105f572: and edx, dword ptr [rbp - 0x48]
    rdx = t161;

    // 0x18105f575: mov rax, qword ptr [rbp - 0x78]
    rax = v16635;

    // 0x18105f579: and eax, dword ptr [rbp - 0x18]
    rax = t162;

    // 0x18105f57c: and eax, edx
    rax = t163;

    // 0x18105f57e: mov rsi, rax
    rsi = v22283;

    // 0x18105f581: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3408;

    // 0x18105f588: mov rax, qword ptr [rbp - 0x3f8]
    rax = v9415;

    // 0x18105f58f: or al, dil
    rax = t164;

    // 0x18105f592: movzx eax, al
    rax = t165;

    // 0x18105f595: mov edx, eax
    rdx = t165;

    // 0x18105f597: and al, dil
    rax = t166;

    // 0x18105f5f6: and edx, 1
    rdx = t167;

    // 0x18105f5f9: or r8d, edx
    r8 = t168;

    // 0x18105f5fc: mov ebx, r8d
    rbx = t168;

    // 0x18105f5ff: mov rdx, qword ptr [rbp - 0x438]
    rdx = v4357;

    // 0x18105f606: or rdx, qword ptr [rbp - 0x1f8]
    rdx = v4256;

    // 0x18105f60d: or rdx, qword ptr [rbp - 0x220]
    rdx = v4134;

    // 0x18105f614: or rdx, qword ptr [rbp - 0x410]
    rdx = v5651;

    // 0x18105f61b: mov rdi, qword ptr [rbp - 0x418]
    rdi = v5566;

    // 0x18105f622: or rdi, qword ptr [rbp - 0x420]
    rdi = v5443;

    // 0x18105f629: or rdi, rdx
    rdi = v22443;

    // 0x18105f62c: or rdi, qword ptr [rbp - 0x408]
    rdi = v8790;

    // 0x18105f633: mov r8, rdi
    r8 = v22466;

    // 0x18105f636: or esi, dword ptr [rbp - 0xd8]
    rsi = t169;

    // 0x18105f640: movzx edi, al
    rdi = t170;

    // 0x18105f643: or edi, dword ptr [rbp - 0x70]
    rdi = t170;

    // 0x18105f648: or r8, qword ptr [rbp - 0x400]
    r8 = v8910;

    // 0x18105f662: mov rax, qword ptr [rbp - 0x60]
    rax = v9034;

    // 0x18105f672: or eax, esi
    rax = t169;

    // 0x18105f678: imul r10, rax
    r10 = t171;

    // 0x18105f67c: mul r9
    rax = t172;
    rdx = t173;

    // 0x18105f67f: or rdx, r10
    rdx = t174;

    // 0x18105f682: add rax, rcx
    rax = t175;

    // 0x18105f68c: adc rdx, r11
    rdx = t176;

    // 0x18105f696: mov rax, qword ptr [rbp - 0x330]
    rax = v6533;

    // 0x18105f6b0: mov rsi, rax
    rsi = v22658;

    // 0x18105f6b3: xor rsi, rdx
    rsi = v22660;

    // 0x18105f6ba: mov rcx, rsi
    rcx = v22671;

    // 0x18105f6c1: mov rdi, rsi
    rdi = v22671;

    // 0x18105f6d5: mov r10, rax
    r10 = v22658;

    // 0x18105f6d8: xor r10, r9
    r10 = v22700;

    // 0x18105f6df: mov rcx, r10
    rcx = v22711;

    // 0x18105f6e6: mov r8, r10
    r8 = v22711;

    // 0x18105f6fa: mov rbx, rax
    rbx = v22658;

    // 0x18105f6fd: xor rbx, r11
    rbx = v22740;

    // 0x18105f704: mov rcx, rbx
    rcx = v22751;

    // 0x18105f70b: mov r14, rbx
    r14 = v22751;

    // 0x18105f71f: xor rax, r15
    rax = v22780;

    // 0x18105f726: mov rcx, rax
    rcx = v22789;

    // 0x18105f72d: mov r12, rax
    r12 = v22789;

    // 0x18105f76c: or rdx, rcx
    rdx = v22849;

    // 0x18105f78e: or rax, rdx
    rax = v22883;

    // 0x18105f795: mov rax, qword ptr [rbp - 0x428]
    rax = v5274;

    // 0x18105f7b2: mov rdi, rax
    rdi = v22960;

    // 0x18105f7b5: xor rdi, rsi
    rdi = v22962;

    // 0x18105f7bc: mov rcx, rdi
    rcx = v22973;

    // 0x18105f7c3: mov rdx, rdi
    rdx = v22973;

    // 0x18105f7ca: shr rdx, cl
    rdx = v22988;

    // 0x18105f7d7: mov r9, rax
    r9 = v22960;

    // 0x18105f7da: xor r9, r8
    r9 = v23002;

    // 0x18105f7e1: mov rcx, r9
    rcx = v23013;

    // 0x18105f7e8: mov r10, r9
    r10 = v23013;

    // 0x18105f7fc: mov r11, rax
    r11 = v22960;

    // 0x18105f7ff: mov r14, rax
    r14 = v22960;

    // 0x18105f806: xor r11, r12
    r11 = v23042;

    // 0x18105f80d: mov rcx, r11
    rcx = v23066;

    // 0x18105f814: mov rbx, r11
    rbx = v23066;

    // 0x18105f828: xor r14, rax
    r14 = v23095;

    // 0x18105f82f: mov rcx, r14
    rcx = v23104;

    // 0x18105f836: mov r15, r14
    r15 = v23104;

    // 0x18105f875: or rsi, rcx
    rsi = v23164;

    // 0x18105f897: or rax, rsi
    rax = v23198;

    // 0x18105f89d: mov rax, qword ptr [rbp - 0x328]
    rax = v8466;

    // 0x18105f8b8: mov rax, r9
    rax = v23275;

    // 0x18105f8bb: xor rax, rcx
    rax = v23277;

    // 0x18105f8c2: mov rcx, rax
    rcx = v23288;

    // 0x18105f8c9: mov r11, rax
    r11 = v23288;

    // 0x18105f8dd: mov r14, r9
    r14 = v23275;

    // 0x18105f8e0: xor r14, rsi
    r14 = v23317;

    // 0x18105f8e7: mov rcx, r14
    rcx = v23328;

    // 0x18105f8ee: mov r8, r14
    r8 = v23328;

    // 0x18105f902: mov r15, r9
    r15 = v23275;

    // 0x18105f905: xor r15, rbx
    r15 = v23357;

    // 0x18105f90c: mov rcx, r15
    rcx = v23368;

    // 0x18105f913: mov r13, r15
    r13 = v23368;

    // 0x18105f927: xor r9, r12
    r9 = v23397;

    // 0x18105f92e: mov rcx, r9
    rcx = v23406;

    // 0x18105f935: mov rdi, r9
    rdi = v23406;

    // 0x18105f988: or rcx, rax
    rcx = v23485;

    // 0x18105f9a4: or rax, rcx
    rax = v23519;

    // 0x18105f9aa: mov rax, qword ptr [rbp - 0x358]
    rax = v5089;

    // 0x18105f9c7: mov r9, rdi
    r9 = v23586;

    // 0x18105f9ca: xor r9, rax
    r9 = v23588;

    // 0x18105f9d1: mov rcx, r9
    rcx = v23599;

    // 0x18105f9d8: mov r11, r9
    r11 = v23599;

    // 0x18105f9ec: mov r14, rdi
    r14 = v23586;

    // 0x18105f9ef: xor r14, rsi
    r14 = v23628;

    // 0x18105f9f6: mov rcx, r14
    rcx = v23639;

    // 0x18105f9fd: mov r8, r14
    r8 = v23639;

    // 0x18105fa04: shr r8, cl
    r8 = v23654;

    // 0x18105fa11: mov r15, rdi
    r15 = v23586;

    // 0x18105fa14: xor r15, rbx
    r15 = v23668;

    // 0x18105fa1b: mov rcx, r15
    rcx = v23679;

    // 0x18105fa22: mov r13, r15
    r13 = v23679;

    // 0x18105fa36: xor rdi, r12
    rdi = v23708;

    // 0x18105fa3d: mov rcx, rdi
    rcx = v23717;

    // 0x18105fa44: mov rax, rdi
    rax = v23717;

    // 0x18105fa9b: or rdx, rcx
    rdx = v23803;

    // 0x18105fab7: or rcx, rdx
    rcx = v23837;

    // 0x18105fabe: mov rdx, qword ptr [rbp - 0x370]
    rdx = v3603;

    // 0x18105facd: mov rsi, rdx
    rsi = v23891;

    // 0x18105fada: xor rsi, rax
    rsi = v23900;

    // 0x18105fae1: mov rcx, rsi
    rcx = v23909;

    // 0x18105fae8: mov r9, rsi
    r9 = v23909;

    // 0x18105fafc: mov r11, rdx
    r11 = v23891;

    // 0x18105faff: xor r11, r13
    r11 = v23938;

    // 0x18105fb06: mov rcx, r11
    rcx = v23949;

    // 0x18105fb0d: mov r8, r11
    r8 = v23949;

    // 0x18105fb21: mov r14, rdx
    r14 = v23891;

    // 0x18105fb24: xor r14, rbx
    r14 = v23978;

    // 0x18105fb2b: mov rcx, r14
    rcx = v23989;

    // 0x18105fb32: mov r15, r14
    r15 = v23989;

    // 0x18105fb46: xor rdx, r12
    rdx = v24018;

    // 0x18105fb4d: mov rcx, rdx
    rcx = v24027;

    // 0x18105fb54: mov rax, rdx
    rax = v24027;

    // 0x18105fb5b: shr rax, cl
    rax = v24042;

    // 0x18105fbaf: or rsi, rcx
    rsi = v24124;

    // 0x18105fbcb: or rcx, rsi
    rcx = v24158;

    // 0x18105fbd2: mov rdx, qword ptr [rbp - 0x378]
    rdx = v4080;

    // 0x18105fbeb: mov r11, rdx
    r11 = v24212;

    // 0x18105fbee: xor r11, rsi
    r11 = v24219;

    // 0x18105fbf5: mov rcx, r11
    rcx = v24230;

    // 0x18105fbfc: mov r9, r11
    r9 = v24230;

    // 0x18105fc10: mov r10, rdx
    r10 = v24212;

    // 0x18105fc13: xor r10, r8
    r10 = v24259;

    // 0x18105fc1a: mov rcx, r10
    rcx = v24270;

    // 0x18105fc21: mov r14, r10
    r14 = v24270;

    // 0x18105fc35: mov r15, rdx
    r15 = v24212;

    // 0x18105fc38: xor r15, rbx
    r15 = v24299;

    // 0x18105fc3f: mov rcx, r15
    rcx = v24310;

    // 0x18105fc46: mov r13, r15
    r13 = v24310;

    // 0x18105fc5a: xor rdx, r12
    rdx = v24339;

    // 0x18105fc61: mov rcx, rdx
    rcx = v24348;

    // 0x18105fc68: mov rax, rdx
    rax = v24348;

    // 0x18105fcb1: or rsi, rcx
    rsi = v24440;

    // 0x18105fccd: or rcx, rsi
    rcx = v24474;

    // 0x18105fcd3: mov r9, qword ptr [rbp - 0x100]
    r9 = v3506;

    // 0x18105fcec: mov rax, r9
    rax = v24528;

    // 0x18105fcef: xor rax, rcx
    rax = v24535;

    // 0x18105fcf6: mov rcx, rax
    rcx = v24546;

    // 0x18105fcfd: mov r11, rax
    r11 = v24546;

    // 0x18105fd11: mov r10, r9
    r10 = v24528;

    // 0x18105fd14: xor r10, r14
    r10 = v24575;

    // 0x18105fd1b: mov rcx, r10
    rcx = v24586;

    // 0x18105fd22: mov r8, r10
    r8 = v24586;

    // 0x18105fd36: mov r15, r9
    r15 = v24528;

    // 0x18105fd39: xor r15, rbx
    r15 = v24615;

    // 0x18105fd40: mov rcx, r15
    rcx = v24626;

    // 0x18105fd47: mov r13, r15
    r13 = v24626;

    // 0x18105fd5b: xor r9, r12
    r9 = v24655;

    // 0x18105fd62: mov rcx, r9
    rcx = v24664;

    // 0x18105fd69: mov rdi, r9
    rdi = v24664;

    // 0x18105fd87: and rsi, rcx
    rsi = v24708;

    // 0x18105fdcc: or rcx, rax
    rcx = v24759;

    // 0x18105fde8: or rax, rcx
    rax = v24793;

    // 0x18105fdf8: mov rax, qword ptr [rbp - 0x320]
    rax = v3635;

    // 0x18105fdff: mov r9, rax
    r9 = v24845;

    // 0x18105fe02: xor r9, rcx
    r9 = v24843;

    // 0x18105fe09: mov rcx, r9
    rcx = v24856;

    // 0x18105fe10: mov rdi, r9
    rdi = v24856;

    // 0x18105fe24: mov r10, rax
    r10 = v24845;

    // 0x18105fe27: xor r10, r8
    r10 = v24885;

    // 0x18105fe2e: mov rcx, r10
    rcx = v24896;

    // 0x18105fe35: mov r11, r10
    r11 = v24896;

    // 0x18105fe49: mov r14, rax
    r14 = v24845;

    // 0x18105fe4c: mov r13, rax
    r13 = v24845;

    // 0x18105fe4f: xor r14, rbx
    r14 = v24925;

    // 0x18105fe56: mov rcx, r14
    rcx = v24938;

    // 0x18105fe5d: mov r15, r14
    r15 = v24938;

    // 0x18105fe71: xor r13, r12
    r13 = v24967;

    // 0x18105fe78: mov rcx, r13
    rcx = v24976;

    // 0x18105fe7f: mov rax, r13
    rax = v24976;

    // 0x18105fe99: and rsi, rcx
    rsi = v25020;

    // 0x18105fee2: or rsi, rcx
    rsi = v25080;

    // 0x18105fefe: or rcx, rsi
    rcx = v25114;

    // 0x18105ff04: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3482;

    // 0x18105ff1d: mov r9, rdi
    r9 = v25168;

    // 0x18105ff20: xor r9, rax
    r9 = v25175;

    // 0x18105ff27: mov rcx, r9
    rcx = v25186;

    // 0x18105ff2e: mov r11, r9
    r11 = v25186;

    // 0x18105ff38: mov r10, rdi
    r10 = v25168;

    // 0x18105ff45: xor r10, r12
    r10 = v25217;

    // 0x18105ff4c: mov rcx, r10
    rcx = v25226;

    // 0x18105ff53: mov r8, r10
    r8 = v25226;

    // 0x18105ff5a: shr r8, cl
    r8 = v25241;

    // 0x18105ff67: mov r14, rdi
    r14 = v25168;

    // 0x18105ff6a: xor r14, rbx
    r14 = v25255;

    // 0x18105ff71: mov rcx, r14
    rcx = v25266;

    // 0x18105ff78: mov r15, r14
    r15 = v25266;

    // 0x18105ff8c: xor rdi, r13
    rdi = v25295;

    // 0x18105ff93: mov rcx, rdi
    rcx = v25304;

    // 0x18105ff9a: mov rax, rdi
    rax = v25304;

    // 0x18105ffb4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v25029;

    // 0x18105ffb8: and rsi, rcx
    rsi = v25348;

    // 0x181060001: or rdx, rcx
    rdx = v25410;

    // 0x18106001e: or rcx, rdx
    rcx = v25444;

    // 0x181060025: mov r15, qword ptr [rbp - 0x208]
    r15 = v3484;

    // 0x18106003e: mov rdi, r15
    rdi = v25498;

    // 0x181060041: xor rdi, rsi
    rdi = v25505;

    // 0x181060048: mov rcx, rdi
    rcx = v25516;

    // 0x18106004f: mov rdx, rdi
    rdx = v25516;

    // 0x181060063: mov r9, r15
    r9 = v25498;

    // 0x181060066: xor r9, r8
    r9 = v25545;

    // 0x18106006d: mov rcx, r9
    rcx = v25556;

    // 0x181060074: mov r10, r9
    r10 = v25556;

    // 0x18106007e: mov r11, r15
    r11 = v25498;

    // 0x18106008b: xor r11, r12
    r11 = v25587;

    // 0x181060092: mov rcx, r11
    rcx = v25596;

    // 0x181060099: mov rbx, r11
    rbx = v25596;

    // 0x1810600ad: xor r15, rax
    r15 = v25625;

    // 0x1810600b4: mov rcx, r15
    rcx = v25634;

    // 0x1810600bb: mov r14, r15
    r14 = v25634;

    // 0x1810600fa: or rsi, rcx
    rsi = v25694;

    // 0x181060119: or rax, rsi
    rax = v25728;

    // 0x181060137: mov rcx, qword ptr [rbp - 8]
    rcx = v19672;

    // 0x18106013b: mov rsi, rcx
    rsi = v25824;

    // 0x18106013e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v25359;

    // 0x18106014c: mov rax, qword ptr [rbp - 0x20]
    rax = v20625;

    // 0x181060150: mov rdx, rax
    rdx = v25849;

    // 0x181060163: mov rax, rsi
    rax = v25830;

    // 0x18106016d: mov rax, rdx
    rax = v25853;

    // 0x181060170: sbb rax, r13
    rax = v25907;

    // 0x18106017a: mov rax, qword ptr [rbp - 0x120]
    rax = v4446;

    // 0x181060193: mov rdi, rax
    rdi = v25932;

    // 0x181060196: xor rdi, rsi
    rdi = v25939;

    // 0x18106019d: mov rcx, rdi
    rcx = v25950;

    // 0x1810601a4: mov rdx, rdi
    rdx = v25950;

    // 0x1810601ab: shr rdx, cl
    rdx = v25965;

    // 0x1810601b8: mov r9, rax
    r9 = v25932;

    // 0x1810601bb: xor r9, r8
    r9 = v25979;

    // 0x1810601c2: mov rcx, r9
    rcx = v25990;

    // 0x1810601c9: mov r10, r9
    r10 = v25990;

    // 0x1810601dd: mov r11, rax
    r11 = v25932;

    // 0x1810601e0: xor r11, rbx
    r11 = v26019;

    // 0x1810601e7: mov rcx, r11
    rcx = v26030;

    // 0x1810601ee: mov r12, r11
    r12 = v26030;

    // 0x181060202: xor rax, r14
    rax = v26059;

    // 0x181060209: mov rcx, rax
    rcx = v26068;

    // 0x181060210: mov r15, rax
    r15 = v26068;

    // 0x18106024f: or rsi, rcx
    rsi = v26128;

    // 0x18106026c: or rax, rsi
    rax = v26162;

    // 0x181060273: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4399;

    // 0x18106028c: mov r10, r8
    r10 = v26216;

    // 0x18106028f: xor r10, rax
    r10 = v26223;

    // 0x181060296: mov rcx, r10
    rcx = v26234;

    // 0x18106029d: mov rax, r10
    rax = v26234;

    // 0x1810602b1: mov rdx, r8
    rdx = v26216;

    // 0x1810602b4: xor rdx, r14
    rdx = v26263;

    // 0x1810602bb: mov rcx, rdx
    rcx = v26274;

    // 0x1810602c2: mov r9, rdx
    r9 = v26274;

    // 0x1810602cc: mov rsi, r8
    rsi = v26216;

    // 0x1810602d9: xor rsi, r15
    rsi = v26305;

    // 0x1810602e0: mov rcx, rsi
    rcx = v26314;

    // 0x1810602e7: mov r12, rsi
    r12 = v26314;

    // 0x1810602fb: xor r8, r11
    r8 = v26343;

    // 0x181060302: mov rcx, r8
    rcx = v26352;

    // 0x181060309: mov rdi, r8
    rdi = v26352;

    // 0x181060363: or rdx, rcx
    rdx = v26438;

    // 0x181060380: or rax, rdx
    rax = v26472;

    // 0x181060387: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4060;

    // 0x1810603a0: mov r8, rsi
    r8 = v26526;

    // 0x1810603a3: xor r8, rax
    r8 = v26533;

    // 0x1810603aa: mov rcx, r8
    rcx = v26544;

    // 0x1810603b1: mov r13, r8
    r13 = v26544;

    // 0x1810603c5: mov rax, rsi
    rax = v26526;

    // 0x1810603c8: xor rax, r15
    rax = v26573;

    // 0x1810603cf: mov rcx, rax
    rcx = v26584;

    // 0x1810603d6: mov rdx, rax
    rdx = v26584;

    // 0x1810603ea: mov rdi, rsi
    rdi = v26526;

    // 0x1810603ed: xor rdi, r10
    rdi = v26613;

    // 0x1810603f4: mov rcx, rdi
    rcx = v26624;

    // 0x1810603fb: mov r14, rdi
    r14 = v26624;

    // 0x18106040f: xor rsi, r9
    rsi = v26653;

    // 0x181060416: mov rcx, rsi
    rcx = v26662;

    // 0x18106041d: mov r11, rsi
    r11 = v26662;

    // 0x181060474: or rcx, rax
    rcx = v26748;

    // 0x181060491: or rax, rcx
    rax = v26782;

    // 0x1810604a2: mov rdx, qword ptr [rbp - 0x4a0]
    rdx = v4100;

    // 0x1810604a9: mov rsi, rdx
    rsi = v26834;

    // 0x1810604ac: xor rsi, rax
    rsi = v26832;

    // 0x1810604b3: mov rcx, rsi
    rcx = v26845;

    // 0x1810604ba: mov r12, rsi
    r12 = v26845;

    // 0x1810604ce: mov r8, rdx
    r8 = v26834;

    // 0x1810604d1: xor r8, rax
    r8 = v26874;

    // 0x1810604d8: mov rcx, r8
    rcx = v26885;

    // 0x1810604df: mov r9, r8
    r9 = v26885;

    // 0x1810604f3: mov rdi, rdx
    rdi = v26834;

    // 0x1810604f6: xor rdi, r10
    rdi = v26914;

    // 0x1810604fd: mov rcx, rdi
    rcx = v26925;

    // 0x181060504: mov r14, rdi
    r14 = v26925;

    // 0x181060518: xor rdx, r13
    rdx = v26954;

    // 0x18106051f: mov rcx, rdx
    rcx = v26963;

    // 0x181060526: mov r15, rdx
    r15 = v26963;

    // 0x18106057d: or rcx, rax
    rcx = v27049;

    // 0x18106059a: or rax, rcx
    rax = v27083;

    // 0x1810605a1: mov r12, qword ptr [rbp - 0x130]
    r12 = v4040;

    // 0x1810605b0: mov rax, r12
    rax = v27137;

    // 0x1810605bd: xor rax, rcx
    rax = v27146;

    // 0x1810605c4: mov rcx, rax
    rcx = v27155;

    // 0x1810605cb: mov rsi, rax
    rsi = v27155;

    // 0x1810605d2: shr rsi, cl
    rsi = v27170;

    // 0x1810605df: mov r9, r12
    r9 = v27137;

    // 0x1810605e2: xor r9, r8
    r9 = v27184;

    // 0x1810605e9: mov rcx, r9
    rcx = v27195;

    // 0x1810605f0: mov rdx, r9
    rdx = v27195;

    // 0x181060604: mov rdi, r12
    rdi = v27137;

    // 0x181060607: xor rdi, r10
    rdi = v27224;

    // 0x18106060e: mov rcx, rdi
    rcx = v27235;

    // 0x181060615: mov r14, rdi
    r14 = v27235;

    // 0x181060629: xor r12, r15
    r12 = v27264;

    // 0x181060630: mov rcx, r12
    rcx = v27273;

    // 0x181060637: mov r13, r12
    r13 = v27273;

    // 0x181060691: or rcx, rax
    rcx = v27366;

    // 0x1810606ae: or rax, rcx
    rax = v27400;

    // 0x1810606bf: mov rax, qword ptr [rbp - 0x340]
    rax = v3558;

    // 0x1810606c6: mov rsi, rax
    rsi = v27452;

    // 0x1810606c9: xor rsi, rcx
    rsi = v27450;

    // 0x1810606d0: mov rcx, rsi
    rcx = v27463;

    // 0x1810606d7: mov r12, rsi
    r12 = v27463;

    // 0x1810606eb: mov r8, rax
    r8 = v27452;

    // 0x1810606ee: xor r8, r13
    r8 = v27492;

    // 0x1810606f5: mov rcx, r8
    rcx = v27503;

    // 0x1810606fc: mov rdx, r8
    rdx = v27503;

    // 0x181060710: mov r10, rax
    r10 = v27452;

    // 0x181060713: mov r15, rax
    r15 = v27452;

    // 0x181060716: xor r10, r9
    r10 = v27532;

    // 0x18106071d: mov rcx, r10
    rcx = v27545;

    // 0x181060724: mov rdi, r10
    rdi = v27545;

    // 0x181060738: xor r15, r14
    r15 = v27574;

    // 0x18106073f: mov rcx, r15
    rcx = v27583;

    // 0x181060746: mov rax, r15
    rax = v27583;

    // 0x1810607a6: or rsi, rcx
    rsi = v27676;

    // 0x1810607c2: or rcx, rsi
    rcx = v27710;

    // 0x1810607d8: and rbx, rcx
    rbx = v27775;

    // 0x181060814: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v21748;

    // 0x181060829: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v22089;

    // 0x181060844: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v22226;

    // 0x18106084f: and rax, rcx
    rax = v27775;

    // 0x181060855: mov rcx, rax
    rcx = v27935;

    // 0x18106085b: mov rdi, qword ptr [rbp - 0x200]
    rdi = v25830;

    // 0x181060866: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v25853;

    // 0x18106086d: mov rdx, rsi
    rdx = v27961;

    // 0x181060870: sbb rdx, qword ptr [rbp - 0x20]
    rdx = v27963;

    // 0x181060877: mov r8, qword ptr [rbp - 0x18]
    r8 = v25888;

    // 0x18106087e: mov r10, qword ptr [rbp - 0x208]
    r10 = v25909;

    // 0x181060885: sbb rsi, r10
    rsi = v27961;

    // 0x181060888: sbb rax, rcx
    rax = v27973;

    // 0x181060894: and r10, rcx
    r10 = v28016;

    // 0x1810608ae: mov rax, r8
    rax = v27981;

    // 0x1810608b4: mov rcx, rax
    rcx = v28038;

    // 0x1810608bb: mov rax, r8
    rax = v27981;

    // 0x1810608e3: mov r9, rax
    r9 = v28079;

    // 0x1810608e9: mov rdi, r10
    rdi = v28025;

    // 0x1810608f3: add r9, qword ptr [rbp - 0x210]
    r9 = v28084;

    // 0x1810608fa: adc rdi, qword ptr [rbp - 0x218]
    rdi = v28100;

    // 0x181060901: mov rax, qword ptr [rbp - 0x60]
    rax = v22569;

    // 0x181060905: imul rdi, rax
    rdi = t177;

    // 0x181060909: mul r9
    rax = t178;
    rdx = t179;

    // 0x18106090c: or rdx, rdi
    rdx = t180;

    // 0x18106090f: add rax, rcx
    rax = t181;

    // 0x181060919: adc rdx, rsi
    rdx = t182;

    // 0x181060923: mov rax, qword ptr [rbp - 0x448]
    rax = v10251;

    // 0x18106093f: mov rdx, qword ptr [rbp - 0x480]
    rdx = v6418;

    // 0x18106094f: mov rax, qword ptr [rbp - 0x330]
    rax = v6533;

    // 0x181060973: mov rax, rdx
    rax = v28249;

    // 0x181060976: xor rax, r13
    rax = v28256;

    // 0x18106097d: mov rcx, rax
    rcx = v28267;

    // 0x181060984: mov rsi, rax
    rsi = v28267;

    // 0x181060998: mov r9, rdx
    r9 = v28249;

    // 0x18106099b: xor r9, r12
    r9 = v28296;

    // 0x1810609a2: mov rcx, r9
    rcx = v28307;

    // 0x1810609a9: mov rdi, r9
    rdi = v28307;

    // 0x1810609bd: mov r11, rdx
    r11 = v28249;

    // 0x1810609c0: xor r11, r10
    r11 = v28336;

    // 0x1810609c7: mov rcx, r11
    rcx = v28347;

    // 0x1810609ce: mov rbx, r11
    rbx = v28347;

    // 0x1810609e2: xor rdx, r14
    rdx = v28376;

    // 0x1810609e9: mov rcx, rdx
    rcx = v28385;

    // 0x1810609f0: mov r15, rdx
    r15 = v28385;

    // 0x181060a2f: or rcx, rax
    rcx = v28445;

    // 0x181060a49: and r8d, dword ptr [rbp - 0xb8]
    r8 = t183;

    // 0x181060a50: or r8d, dword ptr [rbp - 0x88]
    r8 = t184;

    // 0x181060a57: or r8d, dword ptr [rbp - 0x68]
    r8 = t184;

    // 0x181060a5f: or rax, rcx
    rax = v28479;

    // 0x181060a65: mov r13, qword ptr [rbp - 0x468]
    r13 = v7463;

    // 0x181060a91: mov rdi, r13
    rdi = v28585;

    // 0x181060a94: xor rdi, rsi
    rdi = v28592;

    // 0x181060a9b: mov rcx, rdi
    rcx = v28603;

    // 0x181060aa2: mov rdx, rdi
    rdx = v28603;

    // 0x181060aa9: shr rdx, cl
    rdx = v28618;

    // 0x181060ab6: mov r9, r13
    r9 = v28585;

    // 0x181060ab9: xor r9, r8
    r9 = v28632;

    // 0x181060ac0: mov rcx, r9
    rcx = v28643;

    // 0x181060ac7: mov r10, r9
    r10 = v28643;

    // 0x181060adb: mov rbx, r13
    rbx = v28585;

    // 0x181060ade: xor rbx, r11
    rbx = v28672;

    // 0x181060ae5: mov rcx, rbx
    rcx = v28683;

    // 0x181060aec: mov r14, rbx
    r14 = v28683;

    // 0x181060b00: xor r13, r15
    r13 = v28712;

    // 0x181060b07: mov rcx, r13
    rcx = v28721;

    // 0x181060b0e: mov r12, r13
    r12 = v28721;

    // 0x181060b4d: or rsi, rcx
    rsi = v28781;

    // 0x181060b67: or rcx, rsi
    rcx = v28815;

    // 0x181060b6d: mov r13, qword ptr [rbp - 0x460]
    r13 = v8339;

    // 0x181060b7f: mov rcx, qword ptr [rbp - 0x328]
    rcx = v8466;

    // 0x181060ba6: mov rdi, r13
    rdi = v28902;

    // 0x181060ba9: xor rdi, rsi
    rdi = v28909;

    // 0x181060bb0: mov rcx, rdi
    rcx = v28920;

    // 0x181060bb7: mov r8, rdi
    r8 = v28920;

    // 0x181060bcb: mov r11, r13
    r11 = v28902;

    // 0x181060bce: xor r11, r10
    r11 = v28949;

    // 0x181060bd5: mov rcx, r11
    rcx = v28960;

    // 0x181060bdc: mov r9, r11
    r9 = v28960;

    // 0x181060bf0: mov r14, r13
    r14 = v28902;

    // 0x181060bf3: xor r14, rbx
    r14 = v28989;

    // 0x181060bfa: mov rcx, r14
    rcx = v29000;

    // 0x181060c01: mov r15, r14
    r15 = v29000;

    // 0x181060c08: shr r15, cl
    r15 = v29015;

    // 0x181060c19: xor r13, rax
    r13 = v29044;

    // 0x181060c20: mov rcx, r13
    rcx = v29053;

    // 0x181060c27: mov r12, r13
    r12 = v29053;

    // 0x181060c2e: shr r12, cl
    r12 = v29068;

    // 0x181060c66: or rsi, rcx
    rsi = v29113;

    // 0x181060c80: or rax, rsi
    rax = v29147;

    // 0x181060c8b: mov r13, qword ptr [rbp - 0x4f0]
    r13 = v4963;

    // 0x181060c9d: mov rax, qword ptr [rbp - 0x358]
    rax = v5089;

    // 0x181060cc4: mov rdx, r13
    rdx = v29248;

    // 0x181060cc7: xor rdx, rax
    rdx = v29255;

    // 0x181060cce: mov rcx, rdx
    rcx = v29266;

    // 0x181060cd5: mov rsi, rdx
    rsi = v29266;

    // 0x181060ce9: mov r9, r13
    r9 = v29248;

    // 0x181060cec: xor r9, r8
    r9 = v29295;

    // 0x181060cf3: mov rcx, r9
    rcx = v29306;

    // 0x181060cfa: mov rdi, r9
    rdi = v29306;

    // 0x181060d0e: mov r11, r13
    r11 = v29248;

    // 0x181060d11: xor r11, r10
    r11 = v29335;

    // 0x181060d18: mov rcx, r11
    rcx = v29346;

    // 0x181060d1f: mov r14, r11
    r14 = v29346;

    // 0x181060d26: shr r14, cl
    r14 = v29361;

    // 0x181060d33: xor r13, r15
    r13 = v29375;

    // 0x181060d3a: mov rcx, r13
    rcx = v29384;

    // 0x181060d41: mov r12, r13
    r12 = v29384;

    // 0x181060d80: or rcx, rax
    rcx = v29444;

    // 0x181060d9a: or rax, rcx
    rax = v29478;

    // 0x181060db6: mov rax, qword ptr [rbp - 0x370]
    rax = v3603;

    // 0x181060de4: mov rsi, rax
    rsi = v29589;

    // 0x181060de7: xor rsi, r13
    rsi = v29596;

    // 0x181060dee: mov rcx, rsi
    rcx = v29607;

    // 0x181060df5: mov rdi, rsi
    rdi = v29607;

    // 0x181060e09: mov r10, rax
    r10 = v29589;

    // 0x181060e0c: xor r10, rdx
    r10 = v29636;

    // 0x181060e13: mov rcx, r10
    rcx = v29647;

    // 0x181060e1a: mov r8, r10
    r8 = v29647;

    // 0x181060e2e: mov rbx, rax
    rbx = v29589;

    // 0x181060e31: xor rbx, r11
    rbx = v29676;

    // 0x181060e38: mov rcx, rbx
    rcx = v29687;

    // 0x181060e3f: mov r14, rbx
    r14 = v29687;

    // 0x181060e53: xor rax, r15
    rax = v29716;

    // 0x181060e5a: mov rcx, rax
    rcx = v29725;

    // 0x181060e61: mov r12, rax
    r12 = v29725;

    // 0x181060ea0: or rdx, rcx
    rdx = v29785;

    // 0x181060eba: or rcx, rdx
    rcx = v29819;

    // 0x181060ec6: mov rax, qword ptr [rbp - 0x4c0]
    rax = v6949;

    // 0x181060ed0: mov rsi, qword ptr [rbp - 0x378]
    rsi = v4080;

    // 0x181060ee0: mov rax, qword ptr [rbp - 0x338]
    rax = v7078;

    // 0x181060f04: mov rdx, rsi
    rdx = v29930;

    // 0x181060f07: xor rdx, r13
    rdx = v29937;

    // 0x181060f0e: mov rcx, rdx
    rcx = v29948;

    // 0x181060f15: mov rax, rdx
    rax = v29948;

    // 0x181060f29: mov r8, rsi
    r8 = v29930;

    // 0x181060f2c: xor r8, rdi
    r8 = v29977;

    // 0x181060f33: mov rcx, r8
    rcx = v29988;

    // 0x181060f3a: mov r9, r8
    r9 = v29988;

    // 0x181060f4e: mov r11, rsi
    r11 = v29930;

    // 0x181060f51: xor r11, r10
    r11 = v30017;

    // 0x181060f58: mov rcx, r11
    rcx = v30028;

    // 0x181060f5f: mov r14, r11
    r14 = v30028;

    // 0x181060f73: xor rsi, r15
    rsi = v30057;

    // 0x181060f7a: mov rcx, rsi
    rcx = v30066;

    // 0x181060f81: mov r12, rsi
    r12 = v30066;

    // 0x181060fc0: or rdx, rcx
    rdx = v30126;

    // 0x181060fda: or rax, rdx
    rax = v30160;

    // 0x181060fe1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3506;

    // 0x181061013: mov rsi, rdx
    rsi = v30243;

    // 0x181061016: xor rsi, rax
    rsi = v30250;

    // 0x18106101d: mov rcx, rsi
    rcx = v30261;

    // 0x181061024: mov rdi, rsi
    rdi = v30261;

    // 0x181061038: mov r10, rdx
    r10 = v30243;

    // 0x18106103b: xor r10, r9
    r10 = v30290;

    // 0x181061042: mov rcx, r10
    rcx = v30301;

    // 0x181061049: mov r8, r10
    r8 = v30301;

    // 0x181061050: shr r8, cl
    r8 = v30316;

    // 0x18106105d: mov r11, rdx
    r11 = v30243;

    // 0x181061060: xor r11, r13
    r11 = v30330;

    // 0x181061067: mov rcx, r11
    rcx = v30341;

    // 0x18106106e: mov r14, r11
    r14 = v30341;

    // 0x181061082: xor rdx, r15
    rdx = v30370;

    // 0x181061089: mov rcx, rdx
    rcx = v30379;

    // 0x181061090: mov r12, rdx
    r12 = v30379;

    // 0x1810610da: or rcx, rax
    rcx = v30459;

    // 0x1810610f4: or rax, rcx
    rax = v30493;

    // 0x1810610fb: mov rax, qword ptr [rbp - 0x538]
    rax = v4515;

    // 0x181061105: mov rdx, qword ptr [rbp - 0x320]
    rdx = v3635;

    // 0x18106110e: mov rax, qword ptr [rbp - 0x388]
    rax = v4679;

    // 0x181061132: mov rdi, rdx
    rdi = v30581;

    // 0x181061135: xor rdi, rax
    rdi = v30588;

    // 0x18106113c: mov rcx, rdi
    rcx = v30599;

    // 0x181061143: mov r8, rdi
    r8 = v30599;

    // 0x181061157: mov r11, rdx
    r11 = v30581;

    // 0x18106115a: xor r11, r10
    r11 = v30628;

    // 0x181061161: mov rcx, r11
    rcx = v30639;

    // 0x181061168: mov r9, r11
    r9 = v30639;

    // 0x18106117c: mov r14, rdx
    r14 = v30581;

    // 0x18106117f: xor r14, rbx
    r14 = v30668;

    // 0x181061186: mov rcx, r14
    rcx = v30679;

    // 0x18106118d: mov r15, r14
    r15 = v30679;

    // 0x1810611a1: xor rdx, r13
    rdx = v30708;

    // 0x1810611a8: mov rcx, rdx
    rcx = v30717;

    // 0x1810611af: mov r12, rdx
    r12 = v30717;

    // 0x1810611ee: or rcx, rax
    rcx = v30777;

    // 0x18106120c: or rax, rcx
    rax = v30811;

    // 0x181061212: mov rax, qword ptr [rbp - 0x4c8]
    rax = v8149;

    // 0x18106121c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3482;

    // 0x18106122c: mov rax, qword ptr [rbp - 0x348]
    rax = v8271;

    // 0x181061250: mov r8, rdx
    r8 = v30915;

    // 0x181061253: xor r8, rax
    r8 = v30922;

    // 0x18106125a: mov rcx, r8
    rcx = v30933;

    // 0x181061261: mov rdi, r8
    rdi = v30933;

    // 0x181061275: mov r10, rdx
    r10 = v30915;

    // 0x181061278: xor r10, r9
    r10 = v30962;

    // 0x18106127f: mov rcx, r10
    rcx = v30973;

    // 0x181061286: mov r11, r10
    r11 = v30973;

    // 0x18106129a: mov r15, rdx
    r15 = v30915;

    // 0x18106129d: xor r15, r14
    r15 = v31002;

    // 0x1810612a4: mov rcx, r15
    rcx = v31013;

    // 0x1810612ab: mov r12, r15
    r12 = v31013;

    // 0x1810612b2: shr r12, cl
    r12 = v31028;

    // 0x1810612c5: xor rdx, rsi
    rdx = v31056;

    // 0x1810612cc: mov rcx, rdx
    rcx = v31065;

    // 0x1810612d3: mov r13, rdx
    r13 = v31065;

    // 0x181061315: or rcx, rax
    rcx = v31132;

    // 0x181061331: or rax, rcx
    rax = v31166;

    // 0x181061337: mov rsi, qword ptr [rbp - 0x4d8]
    rsi = v8519;

    // 0x181061347: mov rax, qword ptr [rbp - 0x350]
    rax = v8634;

    // 0x18106136b: mov rdi, rsi
    rdi = v31260;

    // 0x18106136e: xor rdi, rax
    rdi = v31267;

    // 0x181061375: mov rcx, rdi
    rcx = v31278;

    // 0x18106137c: mov r8, rdi
    r8 = v31278;

    // 0x181061390: mov r11, rsi
    r11 = v31260;

    // 0x181061393: xor r11, r10
    r11 = v31307;

    // 0x18106139a: mov rcx, r11
    rcx = v31318;

    // 0x1810613a1: mov r9, r11
    r9 = v31318;

    // 0x1810613a8: shr r9, cl
    r9 = v31333;

    // 0x1810613b5: mov r15, rsi
    r15 = v31260;

    // 0x1810613b8: xor r15, r14
    r15 = v31347;

    // 0x1810613bf: mov rcx, r15
    rcx = v31358;

    // 0x1810613c6: mov r12, r15
    r12 = v31358;

    // 0x1810613da: xor rsi, r13
    rsi = v31387;

    // 0x1810613e1: mov rcx, rsi
    rcx = v31396;

    // 0x1810613e8: mov rax, rsi
    rax = v31396;

    // 0x18106143c: or rdx, rcx
    rdx = v31481;

    // 0x181061459: or rcx, rdx
    rcx = v31515;

    // 0x181061460: mov rax, qword ptr [rbp - 0x518]
    rax = v6761;

    // 0x18106146f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4446;

    // 0x18106147a: mov rax, qword ptr [rbp - 0x368]
    rax = v6885;

    // 0x18106149e: mov r8, rdi
    r8 = v31619;

    // 0x1810614a1: xor r8, r13
    r8 = v31626;

    // 0x1810614a8: mov rcx, r8
    rcx = v31637;

    // 0x1810614af: mov rsi, r8
    rsi = v31637;

    // 0x1810614c3: mov r10, rdi
    r10 = v31619;

    // 0x1810614c6: xor r10, rax
    r10 = v31666;

    // 0x1810614cd: mov rcx, r10
    rcx = v31677;

    // 0x1810614d4: mov r11, r10
    r11 = v31677;

    // 0x1810614e8: mov r14, rdi
    r14 = v31619;

    // 0x1810614eb: xor r14, rbx
    r14 = v31706;

    // 0x1810614f2: mov rcx, r14
    rcx = v31717;

    // 0x1810614f9: mov r15, r14
    r15 = v31717;

    // 0x18106150d: xor rdi, rdx
    rdi = v31746;

    // 0x181061514: mov rcx, rdi
    rcx = v31755;

    // 0x18106151b: mov r12, rdi
    r12 = v31755;

    // 0x18106155a: or rcx, rax
    rcx = v31815;

    // 0x18106157e: or rax, rcx
    rax = v31849;

    // 0x181061585: mov rax, qword ptr [rbp - 0x530]
    rax = v6586;

    // 0x18106158f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4399;

    // 0x18106159f: mov rax, qword ptr [rbp - 0x380]
    rax = v6699;

    // 0x1810615c3: mov r8, rsi
    r8 = v31967;

    // 0x1810615c6: xor r8, rax
    r8 = v31974;

    // 0x1810615cd: mov rcx, r8
    rcx = v31985;

    // 0x1810615d4: mov r9, r8
    r9 = v31985;

    // 0x1810615e8: mov rbx, rsi
    rbx = v31967;

    // 0x1810615eb: xor rbx, r11
    rbx = v32014;

    // 0x1810615f2: mov rcx, rbx
    rcx = v32025;

    // 0x1810615f9: mov r10, rbx
    r10 = v32025;

    // 0x18106160d: mov r15, rsi
    r15 = v31967;

    // 0x181061610: xor r15, r14
    r15 = v32054;

    // 0x181061617: mov rcx, r15
    rcx = v32065;

    // 0x18106161e: mov r12, r15
    r12 = v32065;

    // 0x181061632: xor rsi, r13
    rsi = v32094;

    // 0x181061639: mov rcx, rsi
    rcx = v32103;

    // 0x181061640: mov rdx, rsi
    rdx = v32103;

    // 0x181061685: or rcx, rax
    rcx = v32177;

    // 0x1810616a2: or rax, rcx
    rax = v32211;

    // 0x1810616a9: mov rax, qword ptr [rbp - 0x510]
    rax = v7999;

    // 0x1810616b3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4060;

    // 0x1810616c3: mov rax, qword ptr [rbp - 0x360]
    rax = v8103;

    // 0x1810616e7: mov r8, rsi
    r8 = v32315;

    // 0x1810616ea: xor r8, rax
    r8 = v32322;

    // 0x1810616f1: mov rcx, r8
    rcx = v32333;

    // 0x1810616f8: mov r9, r8
    r9 = v32333;

    // 0x1810616ff: shr r9, cl
    r9 = v32348;

    // 0x18106170c: mov rbx, rsi
    rbx = v32315;

    // 0x18106170f: xor rbx, rax
    rbx = v32362;

    // 0x181061716: mov rcx, rbx
    rcx = v32373;

    // 0x18106171d: mov r10, rbx
    r10 = v32373;

    // 0x181061724: shr r10, cl
    r10 = v32388;

    // 0x181061731: mov r15, rsi
    r15 = v32315;

    // 0x181061734: xor r15, r14
    r15 = v32402;

    // 0x18106173b: mov rcx, r15
    rcx = v32413;

    // 0x181061742: mov r12, r15
    r12 = v32413;

    // 0x181061756: xor rsi, r13
    rsi = v32442;

    // 0x18106175d: mov rcx, rsi
    rcx = v32451;

    // 0x181061764: mov rdx, rsi
    rdx = v32451;

    // 0x1810617b4: or rcx, rax
    rcx = v32527;

    // 0x1810617d0: or rax, rcx
    rax = v32561;

    // 0x1810617e0: mov rsi, qword ptr [rbp - 0x580]
    rsi = v3714;

    // 0x181061813: mov r8, rsi
    r8 = v32665;

    // 0x181061816: xor r8, rax
    r8 = v32672;

    // 0x18106181d: mov rcx, r8
    rcx = v32683;

    // 0x181061824: mov r9, r8
    r9 = v32683;

    // 0x181061838: mov rbx, rsi
    rbx = v32665;

    // 0x18106183b: xor rbx, rax
    rbx = v32712;

    // 0x181061842: mov rcx, rbx
    rcx = v32723;

    // 0x181061849: mov r10, rbx
    r10 = v32723;

    // 0x18106185d: mov r15, rsi
    r15 = v32665;

    // 0x181061860: xor r15, r14
    r15 = v32752;

    // 0x181061867: mov rcx, r15
    rcx = v32763;

    // 0x18106186e: mov r12, r15
    r12 = v32763;

    // 0x181061882: xor rsi, r13
    rsi = v32792;

    // 0x181061889: mov rcx, rsi
    rcx = v32801;

    // 0x181061890: mov rdx, rsi
    rdx = v32801;

    // 0x1810618df: or rcx, rax
    rcx = v32877;

    // 0x1810618fc: or rax, rcx
    rax = v32911;

    // 0x18106190d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4040;

    // 0x181061941: mov r8, rsi
    r8 = v33015;

    // 0x181061944: xor r8, rax
    r8 = v33022;

    // 0x18106194b: mov rcx, r8
    rcx = v33033;

    // 0x181061952: mov r9, r8
    r9 = v33033;

    // 0x181061966: mov rbx, rsi
    rbx = v33015;

    // 0x181061969: xor rbx, rax
    rbx = v33062;

    // 0x181061970: mov rcx, rbx
    rcx = v33073;

    // 0x181061977: mov r10, rbx
    r10 = v33073;

    // 0x18106198b: mov r15, rsi
    r15 = v33015;

    // 0x18106198e: xor r15, r11
    r15 = v33102;

    // 0x181061995: mov rcx, r15
    rcx = v33113;

    // 0x18106199c: mov r12, r15
    r12 = v33113;

    // 0x1810619b0: xor rsi, r13
    rsi = v33142;

    // 0x1810619b7: mov rcx, rsi
    rcx = v33151;

    // 0x1810619be: mov rdx, rsi
    rdx = v33151;

    // 0x181061a0e: or rcx, rax
    rcx = v33227;

    // 0x181061a2a: or rax, rcx
    rax = v33261;

    // 0x181061a31: mov rsi, qword ptr [rbp - 0x540]
    rsi = v7637;

    // 0x181061a64: mov r9, rsi
    r9 = v33355;

    // 0x181061a67: xor r9, rax
    r9 = v33362;

    // 0x181061a6e: mov rcx, r9
    rcx = v33373;

    // 0x181061a75: mov r8, r9
    r8 = v33373;

    // 0x181061a89: mov r11, rsi
    r11 = v33355;

    // 0x181061a8c: xor r11, rax
    r11 = v33402;

    // 0x181061a93: mov rcx, r11
    rcx = v33413;

    // 0x181061a9a: mov rbx, r11
    rbx = v33413;

    // 0x181061aae: mov r15, rsi
    r15 = v33355;

    // 0x181061ab1: xor r15, r10
    r15 = v33442;

    // 0x181061ab8: mov rcx, r15
    rcx = v33453;

    // 0x181061abf: mov r12, r15
    r12 = v33453;

    // 0x181061ad3: xor rsi, r13
    rsi = v33482;

    // 0x181061ada: mov rcx, rsi
    rcx = v33491;

    // 0x181061ae1: mov rdx, rsi
    rdx = v33491;

    // 0x181061b30: or rcx, rax
    rcx = v33567;

    // 0x181061b4c: or rax, rcx
    rax = v33601;

    // 0x181061b6f: mov rcx, qword ptr [rbp - 0x598]
    rcx = v3803;

    // 0x181061b76: mov edx, ecx
    rdx = t185;

    // 0x181061b78: and edx, 0xfbecfd15
    rdx = t186;

    // 0x181061b7e: add rdx, rdx
    rdx = t187;

    // 0x181061b86: lea r9, [rcx + rax]
    r9 = t188;

    // 0x181061b8a: mov rsi, rcx
    rsi = v33687;

    // 0x181061b8d: mov rcx, r9
    rcx = v33710;

    // 0x181061b90: sub r9, rdx
    r9 = t189;

    // 0x181061b9d: and rcx, rdx
    rcx = t190;

    // 0x181061ba0: and r9, rdx
    r9 = t191;

    // 0x181061ba7: sub r8, qword ptr [rbp - 0x138]
    r8 = t192;

    // 0x181061bae: imul r8, qword ptr [rbp - 0x50]
    r8 = t193;

    // 0x181061bb7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v17050;

    // 0x181061bbe: or rdx, qword ptr [rbp - 0xd8]
    rdx = t194;

    // 0x181061bc9: mov rdx, rsi
    rdx = v33712;

    // 0x181061bcc: mov r11, rsi
    r11 = v33712;

    // 0x181061bcf: shr r11, 0x22
    r11 = t195;

    // 0x181061bd3: shr rdx, 0x21
    rdx = t196;

    // 0x181061bd7: and edx, 0x12271c04
    rdx = t197;

    // 0x181061be5: seta sil
    rsi = t198;

    // 0x181061be9: or esi, edx
    rsi = t199;

    // 0x181061bf1: adc r11d, 0
    r11 = t200;

    // 0x181061bff: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2840;

    // 0x181061c03: mov r13, rbx
    r13 = v33866;

    // 0x181061c06: xor r13, rcx
    r13 = t201;

    // 0x181061c09: imul r13, rcx
    r13 = t202;

    // 0x181061c0d: mov rcx, r13
    rcx = v33877;

    // 0x181061c10: shr rcx, 0x3c
    rcx = t203;

    // 0x181061c14: mov r15, r13
    r15 = v33877;

    // 0x181061c17: shr r15, 0x20
    r15 = t204;

    // 0x181061c1b: shr r15, cl
    r15 = t205;

    // 0x181061c28: xor rbx, rcx
    rbx = t206;

    // 0x181061c2b: imul rbx, rcx
    rbx = t207;

    // 0x181061c33: mov rcx, rbx
    rcx = v33915;

    // 0x181061c36: shr rcx, 0x3c
    rcx = t208;

    // 0x181061c3a: shr rbx, 0x20
    rbx = t209;

    // 0x181061c3e: shr rbx, cl
    rbx = t210;

    // 0x181061c41: mov rax, qword ptr [rbp - 0x4e0]
    rax = v11754;

    // 0x181061c51: mov r10, qword ptr [rbp - 0x4a8]
    r10 = v13548;

    // 0x181061c69: mov rax, qword ptr [rbp - 0x398]
    rax = v13723;

    // 0x181061c8b: mov r12, r10
    r12 = v34024;

    // 0x181061c8e: xor r12, rax
    r12 = v34031;

    // 0x181061c95: mov rcx, r12
    rcx = v34042;

    // 0x181061c9c: mov r14, r12
    r14 = v34042;

    // 0x181061cb0: mov r9, r10
    r9 = v34024;

    // 0x181061cb3: xor r9, rax
    r9 = v34071;

    // 0x181061cba: mov rcx, r9
    rcx = v34082;

    // 0x181061cc1: mov r8, r9
    r8 = v34082;

    // 0x181061cd5: mov rsi, r10
    rsi = v34024;

    // 0x181061cd8: xor rsi, rax
    rsi = v34111;

    // 0x181061cdf: mov rcx, rsi
    rcx = v34122;

    // 0x181061ce6: mov rdi, rsi
    rdi = v34122;

    // 0x181061cfa: xor r10, rax
    r10 = v34151;

    // 0x181061d01: mov rcx, r10
    rcx = v34160;

    // 0x181061d08: mov rdx, r10
    rdx = v34160;

    // 0x181061d12: sub r11d, dword ptr [rbp - 0x18]
    r11 = t211;

    // 0x181061d16: add r11d, 0x29138e02
    r11 = t212;

    // 0x181061d1d: shl r11, 0x22
    r11 = t213;

    // 0x181061d21: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3868;

    // 0x181061d28: mov rax, qword ptr [rbp - 0x20]
    rax = v33733;

    // 0x181061d2c: sub rax, rcx
    rax = t214;

    // 0x181061d2f: add rax, r11
    rax = t215;

    // 0x181061d32: mov r11, qword ptr [rbp - 8]
    r11 = v33759;

    // 0x181061d36: add rcx, r11
    rcx = t216;

    // 0x181061d39: sub rax, r11
    rax = t217;

    // 0x181061d3c: imul rax, qword ptr [rbp - 0x60]
    rax = t218;

    // 0x181061d41: add rax, rcx
    rax = t219;

    // 0x181061d48: xor r15, r13
    r15 = t220;

    // 0x181061d55: imul r15, rax
    r15 = t221;

    // 0x181061d59: xor rbx, qword ptr [rbp - 0x58]
    rbx = t222;

    // 0x181061d67: imul rbx, rax
    rbx = t223;

    // 0x181061d6b: xor rbx, r15
    rbx = t224;

    // 0x181061d78: xor rcx, rbx
    rcx = t225;

    // 0x181061d85: imul rax, qword ptr [rbp - 0xc0]
    rax = t226;

    // 0x181061d9b: imul rcx, r11
    rcx = t227;

    // 0x181061da9: add r11, rax
    r11 = t228;

    // 0x181061dac: add r11, rcx
    r11 = t229;

    // 0x181061e02: or rsi, rcx
    rsi = v34393;

    // 0x181061e26: imul r11, qword ptr [rbp - 0xb8]
    r11 = t230;

    // 0x181061e32: or rcx, rsi
    rcx = v34429;

    // 0x181061e39: mov rax, qword ptr [rbp - 0x470]
    rax = v15112;

    // 0x181061e49: mov r8, qword ptr [rbp - 0x498]
    r8 = v14382;

    // 0x181061e88: mov rdx, r8
    rdx = v34564;

    // 0x181061e8b: xor rdx, rax
    rdx = v34571;

    // 0x181061e92: mov rcx, rdx
    rcx = v34582;

    // 0x181061e99: mov r9, rdx
    r9 = v34582;

    // 0x181061ead: mov rdi, r8
    rdi = v34564;

    // 0x181061eb0: xor rdi, rsi
    rdi = v34611;

    // 0x181061eb7: mov rcx, rdi
    rcx = v34622;

    // 0x181061ebe: mov r10, rdi
    r10 = v34622;

    // 0x181061ed2: mov rbx, r8
    rbx = v34564;

    // 0x181061ed5: xor rbx, r11
    rbx = v34651;

    // 0x181061edc: mov rcx, rbx
    rcx = v34662;

    // 0x181061ee3: mov r14, rbx
    r14 = v34662;

    // 0x181061ef7: xor r8, r12
    r8 = v34691;

    // 0x181061efe: mov rcx, r8
    rcx = v34700;

    // 0x181061f05: mov r15, r8
    r15 = v34700;

    // 0x181061f44: or rcx, rax
    rcx = v34760;

    // 0x181061f5e: or rax, rcx
    rax = v34794;

    // 0x181061f73: mov rdx, qword ptr [rbp - 0x4d0]
    rdx = v13266;

    // 0x181061f89: mov rax, qword ptr [rbp - 0x3a0]
    rax = v13388;

    // 0x181061fa9: mov rax, rdx
    rax = v34908;

    // 0x181061fac: xor rax, r8
    rax = v34915;

    // 0x181061fb3: mov rcx, rax
    rcx = v34926;

    // 0x181061fba: mov r9, rax
    r9 = v34926;

    // 0x181061fce: mov rdi, rdx
    rdi = v34908;

    // 0x181061fd1: xor rdi, rsi
    rdi = v34955;

    // 0x181061fd8: mov rcx, rdi
    rcx = v34966;

    // 0x181061fdf: mov r10, rdi
    r10 = v34966;

    // 0x181061ff3: mov r14, rdx
    r14 = v34908;

    // 0x181061ff6: xor r14, r11
    r14 = v34995;

    // 0x181061ffd: mov rcx, r14
    rcx = v35006;

    // 0x181062004: mov r15, r14
    r15 = v35006;

    // 0x181062018: xor rdx, r12
    rdx = v35035;

    // 0x18106201f: mov rcx, rdx
    rcx = v35044;

    // 0x181062026: mov r13, rdx
    r13 = v35044;

    // 0x18106206a: or rcx, rax
    rcx = v35120;

    // 0x181062084: or rax, rcx
    rax = v35154;

    // 0x18106208b: mov rax, qword ptr [rbp - 0x488]
    rax = v15440;

    // 0x1810620a2: mov rdx, qword ptr [rbp - 0x4b8]
    rdx = v14219;

    // 0x1810620c9: mov rax, rdx
    rax = v35255;

    // 0x1810620cc: xor rax, rcx
    rax = v35262;

    // 0x1810620d3: mov rcx, rax
    rcx = v35273;

    // 0x1810620da: mov r10, rax
    r10 = v35273;

    // 0x1810620ee: mov rdi, rdx
    rdi = v35255;

    // 0x1810620f1: xor rdi, rsi
    rdi = v35302;

    // 0x1810620f8: mov rcx, rdi
    rcx = v35313;

    // 0x1810620ff: mov r8, rdi
    r8 = v35313;

    // 0x181062113: mov r14, rdx
    r14 = v35255;

    // 0x181062116: xor r14, r11
    r14 = v35342;

    // 0x18106211d: mov rcx, r14
    rcx = v35353;

    // 0x181062124: mov r15, r14
    r15 = v35353;

    // 0x181062138: xor rdx, r12
    rdx = v35382;

    // 0x18106213f: mov rcx, rdx
    rcx = v35391;

    // 0x181062146: mov r13, rdx
    r13 = v35391;

    // 0x18106214d: shr r13, cl
    r13 = v35406;

    // 0x181062196: or rcx, rax
    rcx = v35467;

    // 0x1810621b0: or rax, rcx
    rax = v35501;

    // 0x1810621bc: mov rax, qword ptr [rbp - 0x4b0]
    rax = v14762;

    // 0x1810621c6: mov r9, qword ptr [rbp - 0x3a8]
    r9 = v11139;

    // 0x1810621d9: mov rax, qword ptr [rbp - 0x3b8]
    rax = v14895;

    // 0x1810621f6: mov rax, r9
    rax = v35612;

    // 0x181062203: xor rax, rcx
    rax = v35621;

    // 0x18106220a: mov rcx, rax
    rcx = v35630;

    // 0x181062211: mov r10, rax
    r10 = v35630;

    // 0x181062225: mov rsi, r9
    rsi = v35612;

    // 0x181062228: xor rsi, rdx
    rsi = v35659;

    // 0x18106222f: mov rcx, rsi
    rcx = v35670;

    // 0x181062236: mov rdi, rsi
    rdi = v35670;

    // 0x18106224a: mov r11, r9
    r11 = v35612;

    // 0x18106224d: xor r11, r8
    r11 = v35699;

    // 0x181062254: mov rcx, r11
    rcx = v35710;

    // 0x18106225b: mov r14, r11
    r14 = v35710;

    // 0x18106226f: xor r9, r15
    r9 = v35739;

    // 0x181062276: mov rcx, r9
    rcx = v35748;

    // 0x18106227d: mov r12, r9
    r12 = v35748;

    // 0x1810622c6: or rcx, rax
    rcx = v35810;

    // 0x1810622e0: or rax, rcx
    rax = v35844;

    // 0x1810622f0: mov rdx, qword ptr [rbp - 0x3b0]
    rdx = v10463;

    // 0x18106231f: mov rax, rdx
    rax = v35939;

    // 0x181062322: xor rax, rcx
    rax = v35946;

    // 0x181062329: mov rcx, rax
    rcx = v35957;

    // 0x181062330: mov r11, rax
    r11 = v35957;

    // 0x181062344: mov rdi, rdx
    rdi = v35939;

    // 0x181062347: xor rdi, rsi
    rdi = v35986;

    // 0x18106234e: mov rcx, rdi
    rcx = v35997;

    // 0x181062355: mov r14, rdi
    r14 = v35997;

    // 0x18106235c: shr r14, cl
    r14 = v36012;

    // 0x181062369: mov r15, rdx
    r15 = v35939;

    // 0x18106236c: xor r15, r8
    r15 = v36026;

    // 0x181062373: mov rcx, r15
    rcx = v36037;

    // 0x18106237a: mov r12, r15
    r12 = v36037;

    // 0x18106238e: xor rdx, r13
    rdx = v36066;

    // 0x181062395: mov rcx, rdx
    rcx = v36075;

    // 0x18106239c: mov r10, rdx
    r10 = v36075;

    // 0x1810623ec: or rcx, rax
    rcx = v36151;

    // 0x181062406: or rax, rcx
    rax = v36185;

    // 0x181062416: mov r12, qword ptr [rbp - 0x548]
    r12 = v10848;

    // 0x181062450: mov rdx, r12
    rdx = v36282;

    // 0x181062453: xor rdx, rax
    rdx = v36289;

    // 0x18106245a: mov rcx, rdx
    rcx = v36300;

    // 0x181062461: mov r10, rdx
    r10 = v36300;

    // 0x181062475: mov rdi, r12
    rdi = v36282;

    // 0x181062478: xor rdi, rsi
    rdi = v36329;

    // 0x18106247f: mov rcx, rdi
    rcx = v36340;

    // 0x181062486: mov r8, rdi
    r8 = v36340;

    // 0x18106249a: mov r14, r12
    r14 = v36282;

    // 0x18106249d: xor r14, r11
    r14 = v36369;

    // 0x1810624a4: mov rcx, r14
    rcx = v36380;

    // 0x1810624ab: mov r15, r14
    r15 = v36380;

    // 0x1810624c8: xor r12, r9
    r12 = v36427;

    // 0x1810624cf: mov rcx, r12
    rcx = v36436;

    // 0x1810624d6: mov rbx, r12
    rbx = v36436;

    // 0x181062515: or rcx, rax
    rcx = v36496;

    // 0x18106252f: or rax, rcx
    rax = v36530;

    // 0x181062546: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10549;

    // 0x18106256c: mov rdx, r9
    rdx = v36611;

    // 0x18106256f: xor rdx, rax
    rdx = v36618;

    // 0x181062576: mov rcx, rdx
    rcx = v36629;

    // 0x18106257d: mov r11, rdx
    r11 = v36629;

    // 0x181062591: mov rdi, r9
    rdi = v36611;

    // 0x181062594: xor rdi, rsi
    rdi = v36658;

    // 0x18106259b: mov rcx, rdi
    rcx = v36669;

    // 0x1810625a2: mov r8, rdi
    r8 = v36669;

    // 0x1810625b6: mov r15, r9
    r15 = v36611;

    // 0x1810625b9: xor r15, r14
    r15 = v36698;

    // 0x1810625c0: mov rcx, r15
    rcx = v36709;

    // 0x1810625c7: mov r12, r15
    r12 = v36709;

    // 0x1810625db: xor r9, r10
    r9 = v36738;

    // 0x1810625e2: mov rcx, r9
    rcx = v36747;

    // 0x1810625e9: mov r13, r9
    r13 = v36747;

    // 0x181062628: or rcx, rax
    rcx = v36807;

    // 0x18106264b: or rax, rcx
    rax = v36841;

    // 0x181062652: mov rax, qword ptr [rbp - 0x550]
    rax = v11412;

    // 0x18106265c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10405;

    // 0x18106266c: mov rax, qword ptr [rbp - 0x3c8]
    rax = v11600;

    // 0x181062690: mov rax, rdx
    rax = v36949;

    // 0x181062693: xor rax, rbx
    rax = v36956;

    // 0x18106269a: mov rcx, rax
    rcx = v36967;

    // 0x1810626a1: mov r15, rax
    r15 = v36967;

    // 0x1810626b5: mov rdi, rdx
    rdi = v36949;

    // 0x1810626b8: xor rdi, rsi
    rdi = v36996;

    // 0x1810626bf: mov rcx, rdi
    rcx = v37007;

    // 0x1810626c6: mov r12, rdi
    r12 = v37007;

    // 0x1810626da: mov r8, rdx
    r8 = v36949;

    // 0x1810626dd: xor r8, r10
    r8 = v37036;

    // 0x1810626e4: mov rcx, r8
    rcx = v37047;

    // 0x1810626eb: mov r13, r8
    r13 = v37047;

    // 0x1810626ff: xor rdx, r11
    rdx = v37076;

    // 0x181062706: mov rcx, rdx
    rcx = v37085;

    // 0x18106270d: mov r14, rdx
    r14 = v37085;

    // 0x18106275b: or rcx, rax
    rcx = v37166;

    // 0x181062778: or rax, rcx
    rax = v37200;

    // 0x18106277f: mov rax, qword ptr [rbp - 0x500]
    rax = v15147;

    // 0x181062789: mov rdx, qword ptr [rbp - 0x158]
    rdx = v10617;

    // 0x181062799: mov rax, qword ptr [rbp - 0x3c0]
    rax = v15262;

    // 0x1810627bd: mov rsi, rdx
    rsi = v37304;

    // 0x1810627c0: xor rsi, rax
    rsi = v37311;

    // 0x1810627c7: mov rcx, rsi
    rcx = v37322;

    // 0x1810627ce: mov r15, rsi
    r15 = v37322;

    // 0x1810627e2: mov rdi, rdx
    rdi = v37304;

    // 0x1810627e5: xor rdi, rbx
    rdi = v37351;

    // 0x1810627ec: mov rcx, rdi
    rcx = v37362;

    // 0x1810627f3: mov r12, rdi
    r12 = v37362;

    // 0x181062807: mov rax, rdx
    rax = v37304;

    // 0x18106280a: xor rax, r11
    rax = v37391;

    // 0x181062811: mov rcx, rax
    rcx = v37402;

    // 0x181062818: mov r13, rax
    r13 = v37402;

    // 0x18106282c: xor rdx, r8
    rdx = v37431;

    // 0x181062833: mov rcx, rdx
    rcx = v37440;

    // 0x18106283a: mov r10, rdx
    r10 = v37440;

    // 0x181062891: or rax, rcx
    rax = v37525;

    // 0x1810628ae: or rcx, rax
    rcx = v37559;

    // 0x1810628b5: mov r13, qword ptr [rbp - 0x570]
    r13 = v11818;

    // 0x1810628c7: mov rax, qword ptr [rbp - 0x3d0]
    rax = v11949;

    // 0x1810628ee: mov rdx, r13
    rdx = v37653;

    // 0x1810628f1: xor rdx, rax
    rdx = v37660;

    // 0x1810628f8: mov rcx, rdx
    rcx = v37671;

    // 0x1810628ff: mov r10, rdx
    r10 = v37671;

    // 0x181062909: mov rsi, r13
    rsi = v37653;

    // 0x181062916: xor rsi, r12
    rsi = v37702;

    // 0x18106291d: mov rcx, rsi
    rcx = v37711;

    // 0x181062924: mov r14, rsi
    r14 = v37711;

    // 0x18106292b: shr r14, cl
    r14 = v37726;

    // 0x181062938: mov r8, r13
    r8 = v37653;

    // 0x18106293b: xor r8, rdi
    r8 = v37740;

    // 0x181062942: mov rcx, r8
    rcx = v37751;

    // 0x181062949: mov r11, r8
    r11 = v37751;

    // 0x18106295d: xor r13, rbx
    r13 = v37780;

    // 0x181062964: mov rcx, r13
    rcx = v37789;

    // 0x18106296b: mov r15, r13
    r15 = v37789;

    // 0x1810629aa: or rcx, rax
    rcx = v37849;

    // 0x1810629cb: or rax, rcx
    rax = v37883;

    // 0x1810629d2: mov r14, qword ptr [rbp - 0x160]
    r14 = v11216;

    // 0x181062a09: mov rdx, r14
    rdx = v37978;

    // 0x181062a0c: xor rdx, rax
    rdx = v37985;

    // 0x181062a13: mov rcx, rdx
    rcx = v37996;

    // 0x181062a1a: mov r15, rdx
    r15 = v37996;

    // 0x181062a21: shr r15, cl
    r15 = v38011;

    // 0x181062a24: mov rsi, r14
    rsi = v37978;

    // 0x181062a31: xor rsi, rcx
    rsi = v38027;

    // 0x181062a38: mov rcx, rsi
    rcx = v38036;

    // 0x181062a3f: mov r12, rsi
    r12 = v38036;

    // 0x181062a53: mov r8, r14
    r8 = v37978;

    // 0x181062a56: xor r8, rdi
    r8 = v38065;

    // 0x181062a5d: mov rcx, r8
    rcx = v38076;

    // 0x181062a64: mov r11, r8
    r11 = v38076;

    // 0x181062a78: xor r14, r13
    r14 = v38105;

    // 0x181062a7f: mov rcx, r14
    rcx = v38114;

    // 0x181062a86: mov rbx, r14
    rbx = v38114;

    // 0x181062ad6: or rcx, rax
    rcx = v38190;

    // 0x181062af3: or rax, rcx
    rax = v38224;

    // 0x181062b03: mov r14, qword ptr [rbp - 0x170]
    r14 = v10583;

    // 0x181062b31: mov rax, r14
    rax = v38328;

    // 0x181062b3e: xor rax, rcx
    rax = v38337;

    // 0x181062b45: mov rcx, rax
    rcx = v38346;

    // 0x181062b4c: mov rdx, rax
    rdx = v38346;

    // 0x181062b60: mov rdi, r14
    rdi = v38328;

    // 0x181062b63: xor rdi, rsi
    rdi = v38375;

    // 0x181062b6a: mov rcx, rdi
    rcx = v38386;

    // 0x181062b71: mov r15, rdi
    r15 = v38386;

    // 0x181062b7b: mov r8, r14
    r8 = v38328;

    // 0x181062b88: xor r8, r13
    r8 = v38417;

    // 0x181062b8f: mov rcx, r8
    rcx = v38426;

    // 0x181062b96: mov r11, r8
    r11 = v38426;

    // 0x181062baa: xor r14, rbx
    r14 = v38455;

    // 0x181062bb1: mov rcx, r14
    rcx = v38464;

    // 0x181062bb8: mov r12, r14
    r12 = v38464;

    // 0x181062c08: or rcx, rax
    rcx = v38540;

    // 0x181062c24: or rax, rcx
    rax = v38574;

    // 0x181062c2a: mov rax, qword ptr [rbp - 0x590]
    rax = v11293;

    // 0x181062c34: mov r15, qword ptr [rbp - 0x168]
    r15 = v10815;

    // 0x181062c46: mov rax, qword ptr [rbp - 0x1b8]
    rax = v11422;

    // 0x181062c6d: mov rax, r15
    rax = v38678;

    // 0x181062c70: xor rax, rcx
    rax = v38685;

    // 0x181062c77: mov rcx, rax
    rcx = v38696;

    // 0x181062c7e: mov r14, rax
    r14 = v38696;

    // 0x181062c92: mov rdi, r15
    rdi = v38678;

    // 0x181062c95: xor rdi, rsi
    rdi = v38725;

    // 0x181062c9c: mov rcx, rdi
    rcx = v38736;

    // 0x181062ca3: mov r8, rdi
    r8 = v38736;

    // 0x181062cb7: mov r13, r15
    r13 = v38678;

    // 0x181062cba: xor r13, r12
    r13 = v38765;

    // 0x181062cc1: mov rcx, r13
    rcx = v38776;

    // 0x181062cc8: mov r11, r13
    r11 = v38776;

    // 0x181062ccf: shr r11, cl
    r11 = v38791;

    // 0x181062cdc: xor r15, rbx
    r15 = v38805;

    // 0x181062ce3: mov rcx, r15
    rcx = v38814;

    // 0x181062cea: mov r10, r15
    r10 = v38814;

    // 0x181062d39: or rcx, rax
    rcx = v38890;

    // 0x181062d56: or rax, rcx
    rax = v38924;

    // 0x181062d5d: mov r13, qword ptr [rbp - 0x578]
    r13 = v13432;

    // 0x181062d6f: mov rax, qword ptr [rbp - 0x1b0]
    rax = v13550;

    // 0x181062d96: mov r10, r13
    r10 = v39018;

    // 0x181062d99: xor r10, rax
    r10 = v39025;

    // 0x181062da0: mov rcx, r10
    rcx = v39036;

    // 0x181062da7: mov r14, r10
    r14 = v39036;

    // 0x181062dbb: mov rdi, r13
    rdi = v39018;

    // 0x181062dbe: xor rdi, rsi
    rdi = v39065;

    // 0x181062dc5: mov rcx, rdi
    rcx = v39076;

    // 0x181062dcc: mov r15, rdi
    r15 = v39076;

    // 0x181062de0: mov r11, r13
    r11 = v39018;

    // 0x181062de3: xor r11, r8
    r11 = v39105;

    // 0x181062dea: mov rcx, r11
    rcx = v39116;

    // 0x181062df1: mov r12, r11
    r12 = v39116;

    // 0x181062e05: xor r13, rcx
    r13 = v39145;

    // 0x181062e0c: mov rcx, r13
    rcx = v39154;

    // 0x181062e13: mov rbx, r13
    rbx = v39154;

    // 0x181062e59: or rcx, rax
    rcx = v39228;

    // 0x181062e80: or rdx, rcx
    rdx = v39262;

    // 0x181062e87: mov rax, qword ptr [rbp - 0x588]
    rax = v13087;

    // 0x181062e9e: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v13200;

    // 0x181062ebb: mov r10, rax
    r10 = v39358;

    // 0x181062ebe: xor r10, rcx
    r10 = v39365;

    // 0x181062ec5: mov rcx, r10
    rcx = v39376;

    // 0x181062ecc: mov r14, r10
    r14 = v39376;

    // 0x181062ee0: mov rdi, rax
    rdi = v39358;

    // 0x181062ee3: xor rdi, rsi
    rdi = v39405;

    // 0x181062eea: mov rcx, rdi
    rcx = v39416;

    // 0x181062ef1: mov r15, rdi
    r15 = v39416;

    // 0x181062f05: mov r12, rax
    r12 = v39358;

    // 0x181062f08: xor r12, rdx
    r12 = v39445;

    // 0x181062f0f: mov rcx, r12
    rcx = v39456;

    // 0x181062f16: mov r11, r12
    r11 = v39456;

    // 0x181062f2a: xor rax, rbx
    rax = v39485;

    // 0x181062f31: mov rcx, rax
    rcx = v39494;

    // 0x181062f38: mov r13, rax
    r13 = v39494;

    // 0x181062f88: or rdx, rcx
    rdx = v39570;

    // 0x181062fa4: or rsi, rdx
    rsi = v39604;

    // 0x181062fa7: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2842;

    // 0x181062fbf: mov ebx, dword ptr [rbp - 0x180]
    rbx = t231;

    // 0x181062fc5: and bl, byte ptr [rbp - 0x178]
    rbx = t232;

    // 0x181062fe9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x181062ff0: mov r14, qword ptr [rbp - 0x58]
    r14 = v34465;

    // 0x181062ff4: lea rax, [r9 + r14]
    rax = t233;

    // 0x181062ff8: sub rcx, rax
    rcx = t234;

    // 0x181063005: lea rsi, [rcx + rdx]
    rsi = t235;

    // 0x181063011: sub rdx, rsi
    rdx = v39729;

    // 0x181063014: mov rdi, rdx
    rdi = v39737;

    // 0x181063017: sub rdi, r14
    rdi = t236;

    // 0x18106301a: mov r8, rdi
    r8 = v39747;

    // 0x18106301d: add rdi, qword ptr [rbp - 0x18]
    rdi = t237;

    // 0x181063021: add rcx, rdx
    rcx = t238;

    // 0x181063024: sub rdx, r9
    rdx = t239;

    // 0x181063027: add rdx, qword ptr [rbp - 0xe0]
    rdx = v39773;

    // 0x18106302e: sub rdx, r14
    rdx = t240;

    // 0x181063031: add rsi, rax
    rsi = v39719;

    // 0x181063039: sub rcx, r8
    rcx = v39765;

    // 0x18106303c: sub rdi, r8
    rdi = v39757;

    // 0x18106303f: sub rdx, r8
    rdx = v39789;

    // 0x181063042: add rsi, r8
    rsi = v39797;

    // 0x18106304a: sub rdi, rcx
    rdi = v39817;

    // 0x18106304d: sub rdx, rcx
    rdx = v39825;

    // 0x181063050: add rsi, rcx
    rsi = v39833;

    // 0x181063053: imul rdi, qword ptr [rbp - 0x88]
    rdi = v39845;

    // 0x18106305b: sub rdx, rdi
    rdx = t241;

    // 0x18106305e: add rsi, rdi
    rsi = t242;

    // 0x18106306b: add rax, rsi
    rax = t243;

    // 0x18106306e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v33776;

    // 0x181063072: imul rdx, rdi
    rdx = t244;

    // 0x181063076: add rax, rdx
    rax = t245;

    // 0x181063080: mov rax, qword ptr [rbp - 0x50]
    rax = v28529;

    // 0x181063084: mov rcx, qword ptr [rbp - 0x5d0]
    rcx = v2794;

    // 0x18106308b: imul rax, rcx
    rax = t246;

    // 0x181063099: imul rdx, rax
    rdx = t247;

    // 0x18106309d: add rdx, rcx
    rdx = t248;

    // 0x1810630a0: mov rsi, qword ptr [rbp - 0x390]
    rsi = v3907;

    // 0x1810630a7: sub rsi, rcx
    rsi = t249;

    // 0x1810630b7: imul rcx, rax
    rcx = t250;

    // 0x1810630bb: add rcx, rsi
    rcx = t251;

    // 0x1810630be: imul rcx, rdi
    rcx = t252;

    // 0x1810630c2: add rcx, rdx
    rcx = t253;

    // 0x1810630d9: mov rcx, qword ptr [rbp - 0x5c0]
    rcx = v3894;

    // 0x1810630e0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3920;

    // 0x1810630e7: sub rcx, rsi
    rcx = t254;

    // 0x1810630ea: sub rcx, rax
    rcx = t255;

    // 0x1810630ed: mov rdx, rcx
    rdx = v40021;

    // 0x1810630fa: add rcx, rdx
    rcx = t256;

    // 0x181063101: or r11, qword ptr [rbp - 0xc8]
    r11 = v17050;

    // 0x181063108: imul r11, rcx
    r11 = t257;

    // 0x18106311c: add r11, rcx
    r11 = t258;

    // 0x181063126: mov rax, qword ptr [rbp - 0x5c8]
    rax = v3933;

    // 0x18106312d: sub rcx, rax
    rcx = t259;

    // 0x181063130: imul rcx, rdi
    rcx = t260;

    // 0x181063134: add rcx, rax
    rcx = t261;

    // 0x18106313e: movzx eax, bl
    rax = t262;

    // 0x181063141: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3196;

    // 0x181063145: and edx, eax
    rdx = t263;

    // 0x181063147: mov rcx, rdx
    rcx = v40136;

    // 0x18106314a: mov r8, rdx
    r8 = v40136;

    // 0x18106314d: mov r11, qword ptr [rbp - 0x190]
    r11 = v3421;

    // 0x181063162: mov rsi, rcx
    rsi = v40149;

    // 0x181063173: mov rax, rcx
    rax = v40149;

    // 0x181063179: add rdx, rsi
    rdx = v40157;

    // 0x181063180: mov r9, r8
    r9 = v40145;

    // 0x181063183: mov rbx, qword ptr [rbp - 0x198]
    rbx = v3455;

    // 0x18106318e: mov rsi, r9
    rsi = v40193;

    // 0x181063195: add rsi, rdx
    rsi = v40170;

    // 0x181063198: add rax, r11
    rax = v40147;

    // 0x1810631d2: mov rax, rcx
    rax = v40149;

    // 0x1810631df: add rdx, rsi
    rdx = v40269;

    // 0x1810631e6: add r9, rdx
    r9 = v40293;

    // 0x1810631ed: sub rax, r11
    rax = v40277;

    // 0x1810631f7: sbb r9, rbx
    r9 = v40305;

    // 0x181063201: mov rax, qword ptr [rbp - 0x398]
    rax = v13723;

    // 0x18106321b: mov rbx, rax
    rbx = v40379;

    // 0x18106321e: xor rbx, rdx
    rbx = v40381;

    // 0x181063225: mov rcx, rbx
    rcx = v40392;

    // 0x18106322c: mov r14, rbx
    r14 = v40392;

    // 0x181063233: shr r14, cl
    r14 = v40407;

    // 0x181063240: mov rsi, rax
    rsi = v40379;

    // 0x181063243: xor rsi, r15
    rsi = v40421;

    // 0x18106324a: mov rcx, rsi
    rcx = v40432;

    // 0x181063251: mov r12, rsi
    r12 = v40432;

    // 0x181063265: mov r8, rax
    r8 = v40379;

    // 0x181063268: xor r8, rdi
    r8 = v40461;

    // 0x18106326f: mov rcx, r8
    rcx = v40472;

    // 0x181063276: mov r9, r8
    r9 = v40472;

    // 0x18106328a: xor rax, r10
    rax = v40501;

    // 0x181063291: mov rcx, rax
    rcx = v40510;

    // 0x181063298: mov r11, rax
    r11 = v40510;

    // 0x1810632d7: or rdx, rcx
    rdx = v40570;

    // 0x1810632f1: or rax, rdx
    rax = v40604;

    // 0x181063311: mov rbx, rdx
    rbx = v40664;

    // 0x181063314: xor rbx, rax
    rbx = v40666;

    // 0x18106331b: mov rcx, rbx
    rcx = v40677;

    // 0x181063322: mov r12, rbx
    r12 = v40677;

    // 0x181063336: mov rdi, rdx
    rdi = v40664;

    // 0x181063339: xor rdi, rsi
    rdi = v40706;

    // 0x181063340: mov rcx, rdi
    rcx = v40717;

    // 0x181063347: mov r13, rdi
    r13 = v40717;

    // 0x18106335b: mov r9, rdx
    r9 = v40664;

    // 0x18106335e: xor r9, r8
    r9 = v40746;

    // 0x181063365: mov rcx, r9
    rcx = v40757;

    // 0x18106336c: mov r10, r9
    r10 = v40757;

    // 0x181063380: xor rdx, r11
    rdx = v40786;

    // 0x181063387: mov rcx, rdx
    rcx = v40795;

    // 0x18106338e: mov r14, rdx
    r14 = v40795;

    // 0x181063395: shr r14, cl
    r14 = v40810;

    // 0x1810633cd: or rcx, rax
    rcx = v40855;

    // 0x1810633f0: or rax, rcx
    rax = v40889;

    // 0x1810633f7: mov rax, qword ptr [rbp - 0x3a0]
    rax = v13388;

    // 0x181063411: mov r8, rdi
    r8 = v40966;

    // 0x181063414: xor r8, rax
    r8 = v40968;

    // 0x18106341b: mov rcx, r8
    rcx = v40979;

    // 0x181063422: mov r12, r8
    r12 = v40979;

    // 0x181063436: mov rdx, rdi
    rdx = v40966;

    // 0x181063439: xor rdx, r15
    rdx = v41008;

    // 0x181063440: mov rcx, rdx
    rcx = v41019;

    // 0x181063447: mov rax, rdx
    rax = v41019;

    // 0x18106345b: mov rbx, rdi
    rbx = v40966;

    // 0x18106345e: xor rbx, r14
    rbx = v41048;

    // 0x181063465: mov rcx, rbx
    rcx = v41059;

    // 0x18106346c: mov r11, rbx
    r11 = v41059;

    // 0x181063480: xor rdi, r10
    rdi = v41088;

    // 0x181063487: mov rcx, rdi
    rcx = v41097;

    // 0x18106348e: mov rsi, rdi
    rsi = v41097;

    // 0x1810634e2: or rdx, rcx
    rdx = v41176;

    // 0x1810634fe: or rcx, rdx
    rcx = v41210;

    // 0x18106350e: mov rsi, qword ptr [rbp - 8]
    rsi = v35214;

    // 0x181063512: mov r12, rsi
    r12 = v41262;

    // 0x181063515: xor r12, rcx
    r12 = v41260;

    // 0x18106351c: mov rcx, r12
    rcx = v41273;

    // 0x181063523: mov rdx, r12
    rdx = v41273;

    // 0x181063537: mov rdi, rsi
    rdi = v41262;

    // 0x18106353a: xor rdi, rbx
    rdi = v41302;

    // 0x181063541: mov rcx, rdi
    rcx = v41313;

    // 0x181063548: mov r8, rdi
    r8 = v41313;

    // 0x18106355c: mov r10, rsi
    r10 = v41262;

    // 0x18106355f: xor r10, r9
    r10 = v41342;

    // 0x181063566: mov rcx, r10
    rcx = v41353;

    // 0x18106356d: mov r11, r10
    r11 = v41353;

    // 0x181063581: xor rsi, r14
    rsi = v41382;

    // 0x181063588: mov rcx, rsi
    rcx = v41391;

    // 0x18106358f: mov r15, rsi
    r15 = v41391;

    // 0x1810635ea: or rcx, rax
    rcx = v41488;

    // 0x181063606: or rdx, rcx
    rdx = v41522;

    // 0x18106360d: mov r13, qword ptr [rbp - 0x3a8]
    r13 = v11139;

    // 0x181063626: mov rbx, r13
    rbx = v41576;

    // 0x181063629: xor rbx, rax
    rbx = v41583;

    // 0x181063630: mov rcx, rbx
    rcx = v41594;

    // 0x181063637: mov rdx, rbx
    rdx = v41594;

    // 0x18106364b: mov rdi, r13
    rdi = v41576;

    // 0x18106364e: xor rdi, r8
    rdi = v41623;

    // 0x181063655: mov rcx, rdi
    rcx = v41634;

    // 0x18106365c: mov r12, rdi
    r12 = v41634;

    // 0x181063663: shr r12, cl
    r12 = v41649;

    // 0x181063670: mov r10, r13
    r10 = v41576;

    // 0x181063673: xor r10, r9
    r10 = v41663;

    // 0x18106367a: mov rcx, r10
    rcx = v41674;

    // 0x181063681: mov r11, r10
    r11 = v41674;

    // 0x181063695: xor r13, r14
    r13 = v41703;

    // 0x18106369c: mov rcx, r13
    rcx = v41712;

    // 0x1810636a3: mov r15, r13
    r15 = v41712;

    // 0x1810636b2: mov rax, qword ptr [rbp - 8]
    rax = v41436;

    // 0x181063700: or rcx, rax
    rcx = v41811;

    // 0x18106371c: or rdx, rcx
    rdx = v41845;

    // 0x181063722: mov r12, qword ptr [rbp - 0x3b0]
    r12 = v10463;

    // 0x181063731: mov r8, r12
    r8 = v41899;

    // 0x18106373e: xor r8, rcx
    r8 = v41908;

    // 0x181063745: mov rcx, r8
    rcx = v41917;

    // 0x18106374c: mov rdx, r8
    rdx = v41917;

    // 0x181063760: mov rdi, r12
    rdi = v41899;

    // 0x181063763: xor rdi, rsi
    rdi = v41946;

    // 0x18106376a: mov rcx, rdi
    rcx = v41957;

    // 0x181063771: mov rbx, rdi
    rbx = v41957;

    // 0x181063785: mov r10, r12
    r10 = v41899;

    // 0x181063788: xor r10, r9
    r10 = v41986;

    // 0x18106378f: mov rcx, r10
    rcx = v41997;

    // 0x181063796: mov r11, r10
    r11 = v41997;

    // 0x1810637aa: xor r12, r14
    r12 = v42026;

    // 0x1810637b1: mov rcx, r12
    rcx = v42035;

    // 0x1810637b8: mov r15, r12
    r15 = v42035;

    // 0x1810637c8: mov r13, qword ptr [rbp - 8]
    r13 = v41759;

    // 0x18106380e: or rcx, rax
    rcx = v42121;

    // 0x18106382a: or rdx, rcx
    rdx = v42155;

    // 0x18106383a: mov r12, qword ptr [rbp - 0x5a8]
    r12 = v10901;

    // 0x181063841: mov r11, r12
    r11 = v42207;

    // 0x181063844: xor r11, r8
    r11 = v42205;

    // 0x18106384b: mov rcx, r11
    rcx = v42218;

    // 0x181063852: mov rdx, r11
    rdx = v42218;

    // 0x181063866: mov rsi, r12
    rsi = v42207;

    // 0x181063869: xor rsi, rcx
    rsi = v42247;

    // 0x181063870: mov rcx, rsi
    rcx = v42258;

    // 0x181063877: mov rdi, rsi
    rdi = v42258;

    // 0x18106388b: mov rbx, r12
    rbx = v42207;

    // 0x18106388e: xor rbx, r9
    rbx = v42287;

    // 0x181063895: mov rcx, rbx
    rcx = v42298;

    // 0x18106389c: mov r10, rbx
    r10 = v42298;

    // 0x1810638b0: xor r12, r14
    r12 = v42327;

    // 0x1810638b7: mov rcx, r12
    rcx = v42336;

    // 0x1810638be: mov r15, r12
    r15 = v42336;

    // 0x1810638d8: and r13, rcx
    r13 = v42380;

    // 0x18106391d: or rcx, rax
    rcx = v42429;

    // 0x181063939: or rdx, rcx
    rdx = v42463;

    // 0x181063949: mov r12, qword ptr [rbp - 0x150]
    r12 = v10549;

    // 0x181063950: mov r8, r12
    r8 = v42515;

    // 0x181063953: xor r8, rdx
    r8 = v42513;

    // 0x18106395a: mov rcx, r8
    rcx = v42526;

    // 0x181063961: mov r11, r8
    r11 = v42526;

    // 0x181063975: mov rsi, r12
    rsi = v42515;

    // 0x181063978: xor rsi, rcx
    rsi = v42555;

    // 0x18106397f: mov rcx, rsi
    rcx = v42566;

    // 0x181063986: mov rbx, rsi
    rbx = v42566;

    // 0x18106399a: mov r9, r12
    r9 = v42515;

    // 0x18106399d: xor r9, rdi
    r9 = v42595;

    // 0x1810639a4: mov rcx, r9
    rcx = v42606;

    // 0x1810639ab: mov r10, r9
    r10 = v42606;

    // 0x1810639bf: xor r12, r14
    r12 = v42635;

    // 0x1810639c6: mov rcx, r12
    rcx = v42644;

    // 0x1810639cd: mov r15, r12
    r15 = v42644;

    // 0x1810639e7: and r13, rcx
    r13 = v42688;

    // 0x181063a30: or rcx, rax
    rcx = v42748;

    // 0x181063a4c: or rdx, rcx
    rdx = v42782;

    // 0x181063a52: mov r13, qword ptr [rbp - 0x148]
    r13 = v10405;

    // 0x181063a6b: mov r11, r13
    r11 = v42836;

    // 0x181063a6e: xor r11, rcx
    r11 = v42843;

    // 0x181063a75: mov rcx, r11
    rcx = v42854;

    // 0x181063a7c: mov rdx, r11
    rdx = v42854;

    // 0x181063a83: shr rdx, cl
    rdx = v42869;

    // 0x181063a90: mov rsi, r13
    rsi = v42836;

    // 0x181063a93: xor rsi, rbx
    rsi = v42883;

    // 0x181063a9a: mov rcx, rsi
    rcx = v42894;

    // 0x181063aa1: mov rdi, rsi
    rdi = v42894;

    // 0x181063ab5: mov r12, r13
    r12 = v42836;

    // 0x181063ab8: xor r12, r9
    r12 = v42923;

    // 0x181063abf: mov rcx, r12
    rcx = v42934;

    // 0x181063ac6: mov r10, r12
    r10 = v42934;

    // 0x181063ada: xor r13, r14
    r13 = v42963;

    // 0x181063ae1: mov rcx, r13
    rcx = v42972;

    // 0x181063ae8: mov r15, r13
    r15 = v42972;

    // 0x181063b02: mov r8, qword ptr [rbp - 8]
    r8 = v42697;

    // 0x181063b06: and r8, rcx
    r8 = v43016;

    // 0x181063b4f: or rcx, rax
    rcx = v43078;

    // 0x181063b6b: or rax, rcx
    rax = v43112;

    // 0x181063b77: mov r13, qword ptr [rbp - 0x158]
    r13 = v10617;

    // 0x181063b8b: mov r8, r13
    r8 = v43166;

    // 0x181063b8e: xor r8, r12
    r8 = v43173;

    // 0x181063b95: mov rcx, r8
    rcx = v43184;

    // 0x181063b9c: mov rax, r8
    rax = v43184;

    // 0x181063bb0: mov rdi, r13
    rdi = v43166;

    // 0x181063bb3: xor rdi, rdx
    rdi = v43213;

    // 0x181063bba: mov rcx, rdi
    rcx = v43224;

    // 0x181063bc1: mov r11, rdi
    r11 = v43224;

    // 0x181063bd5: mov r10, r13
    r10 = v43166;

    // 0x181063bd8: xor r10, r9
    r10 = v43253;

    // 0x181063bdf: mov rcx, r10
    rcx = v43264;

    // 0x181063be6: mov rbx, r10
    rbx = v43264;

    // 0x181063bed: shr rbx, cl
    rbx = v43279;

    // 0x181063bfa: xor r13, r14
    r13 = v43293;

    // 0x181063c01: mov rcx, r13
    rcx = v43302;

    // 0x181063c08: mov r15, r13
    r15 = v43302;

    // 0x181063c47: or rdx, rcx
    rdx = v43362;

    // 0x181063c69: or rax, rdx
    rax = v43396;

    // 0x181063c72: mov r15, qword ptr [rbp - 0x5b0]
    r15 = v10409;

    // 0x181063c91: mov rdx, r15
    rdx = v43476;

    // 0x181063c94: xor rdx, rax
    rdx = v43485;

    // 0x181063c9b: mov rcx, rdx
    rcx = v43496;

    // 0x181063ca2: mov r8, rdx
    r8 = v43496;

    // 0x181063cac: mov rsi, r15
    rsi = v43476;

    // 0x181063cb9: xor rsi, r12
    rsi = v43527;

    // 0x181063cc0: mov rcx, rsi
    rcx = v43536;

    // 0x181063cc7: mov r11, rsi
    r11 = v43536;

    // 0x181063cdb: mov r9, r15
    r9 = v43476;

    // 0x181063cde: xor r9, rdi
    r9 = v43565;

    // 0x181063ce5: mov rcx, r9
    rcx = v43576;

    // 0x181063cec: mov r10, r9
    r10 = v43576;

    // 0x181063d00: xor r15, rbx
    r15 = v43605;

    // 0x181063d07: mov rcx, r15
    rcx = v43614;

    // 0x181063d0e: mov r14, r15
    r14 = v43614;

    // 0x181063d4d: or rcx, rax
    rcx = v43674;

    // 0x181063d69: or rax, rcx
    rax = v43708;

    // 0x181063d78: mov r15, qword ptr [rbp - 0x160]
    r15 = v11216;

    // 0x181063d8c: mov rsi, r15
    rsi = v43769;

    // 0x181063d8f: xor rsi, rax
    rsi = v43776;

    // 0x181063d96: mov rcx, rsi
    rcx = v43787;

    // 0x181063d9d: mov r11, rsi
    r11 = v43787;

    // 0x181063db1: mov r12, r15
    r12 = v43769;

    // 0x181063db4: xor r12, rbx
    r12 = v43816;

    // 0x181063dbb: mov rcx, r12
    rcx = v43827;

    // 0x181063dc2: mov r13, r12
    r13 = v43827;

    // 0x181063dd6: mov rdx, r15
    rdx = v43769;

    // 0x181063dd9: xor rdx, r9
    rdx = v43856;

    // 0x181063de0: mov rcx, rdx
    rcx = v43867;

    // 0x181063de7: mov rdi, rdx
    rdi = v43867;

    // 0x181063dfb: xor r15, r10
    r15 = v43896;

    // 0x181063e02: mov rcx, r15
    rcx = v43905;

    // 0x181063e09: mov rax, r15
    rax = v43905;

    // 0x181063e10: shr rax, cl
    rax = v43920;

    // 0x181063e18: mov r8, qword ptr [rbp - 0x18]
    r8 = v43430;

    // 0x181063e82: or rdx, rcx
    rdx = v44041;

    // 0x181063e9e: or rcx, rdx
    rcx = v44075;

    // 0x181063ead: mov r8, qword ptr [rbp - 0x170]
    r8 = v10583;

    // 0x181063ec6: mov r11, r8
    r11 = v44138;

    // 0x181063ec9: xor r11, rax
    r11 = v44145;

    // 0x181063ed0: mov rcx, r11
    rcx = v44156;

    // 0x181063ed7: mov rax, r11
    rax = v44156;

    // 0x181063eeb: mov rsi, r8
    rsi = v44138;

    // 0x181063eee: xor rsi, rbx
    rsi = v44185;

    // 0x181063ef5: mov rcx, rsi
    rcx = v44196;

    // 0x181063efc: mov rdi, rsi
    rdi = v44196;

    // 0x181063f10: mov r12, r8
    r12 = v44138;

    // 0x181063f13: xor r12, rdx
    r12 = v44225;

    // 0x181063f1a: mov rcx, r12
    rcx = v44236;

    // 0x181063f21: mov r10, r12
    r10 = v44236;

    // 0x181063f35: xor r8, r9
    r8 = v44265;

    // 0x181063f3c: mov rcx, r8
    rcx = v44274;

    // 0x181063f43: mov r15, r8
    r15 = v44274;

    // 0x181063fa0: or rdx, rcx
    rdx = v44369;

    // 0x181063fbc: or rax, rdx
    rax = v44403;

    // 0x181063fca: mov r13, qword ptr [rbp - 0x168]
    r13 = v10815;

    // 0x181063fe3: mov rdx, r13
    rdx = v44466;

    // 0x181063fe6: xor rdx, rcx
    rdx = v44473;

    // 0x181063fed: mov rcx, rdx
    rcx = v44484;

    // 0x181063ff4: mov r11, rdx
    r11 = v44484;

    // 0x181064008: mov rsi, r13
    rsi = v44466;

    // 0x18106400b: xor rsi, r12
    rsi = v44513;

    // 0x181064012: mov rcx, rsi
    rcx = v44524;

    // 0x181064019: mov rbx, rsi
    rbx = v44524;

    // 0x18106402d: mov r9, r13
    r9 = v44466;

    // 0x181064030: xor r9, rdi
    r9 = v44553;

    // 0x181064037: mov rcx, r9
    rcx = v44564;

    // 0x18106403e: mov r10, r9
    r10 = v44564;

    // 0x181064052: xor r13, r8
    r13 = v44593;

    // 0x181064059: mov rcx, r13
    rcx = v44602;

    // 0x181064060: mov r15, r13
    r15 = v44602;

    // 0x1810640b4: or rcx, rax
    rcx = v44688;

    // 0x1810640d0: or rax, rcx
    rax = v44722;

    // 0x1810640d6: mov rax, rdx
    rax = v44770;

    // 0x1810640e0: mov r13, qword ptr [rbp - 0x5b8]
    r13 = v10879;

    // 0x1810640f9: mov rdx, r13
    rdx = v44789;

    // 0x1810640fc: xor rdx, rcx
    rdx = v44796;

    // 0x181064103: mov rcx, rdx
    rcx = v44807;

    // 0x18106410a: mov r11, rdx
    r11 = v44807;

    // 0x18106411e: mov rsi, r13
    rsi = v44789;

    // 0x181064121: xor rsi, r12
    rsi = v44836;

    // 0x181064128: mov rcx, rsi
    rcx = v44847;

    // 0x18106412f: mov rbx, rsi
    rbx = v44847;

    // 0x181064143: mov r9, r13
    r9 = v44789;

    // 0x181064146: xor r9, rdi
    r9 = v44876;

    // 0x18106414d: mov rcx, r9
    rcx = v44887;

    // 0x181064154: mov r10, r9
    r10 = v44887;

    // 0x181064168: xor r13, r8
    r13 = v44916;

    // 0x18106416f: mov rcx, r13
    rcx = v44925;

    // 0x181064176: mov r15, r13
    r15 = v44925;

    // 0x18106418a: and r14, rcx
    r14 = v44954;

    // 0x1810641d3: or rcx, rax
    rcx = v45011;

    // 0x1810641ef: or rdx, rcx
    rdx = v45045;

    // 0x1810641ff: mov r9, qword ptr [rbp - 0x188]
    r9 = v10506;

    // 0x181064206: mov rbx, r9
    rbx = v45097;

    // 0x181064209: xor rbx, rcx
    rbx = v45095;

    // 0x181064210: mov rcx, rbx
    rcx = v45108;

    // 0x181064217: mov rdx, rbx
    rdx = v45108;

    // 0x18106422b: mov rsi, r9
    rsi = v45097;

    // 0x18106422e: xor rsi, rcx
    rsi = v45137;

    // 0x181064235: mov rcx, rsi
    rcx = v45148;

    // 0x18106423c: mov rdi, rsi
    rdi = v45148;

    // 0x181064250: mov r13, r9
    r13 = v45097;

    // 0x181064253: xor r13, r12
    r13 = v45177;

    // 0x18106425a: mov rcx, r13
    rcx = v45188;

    // 0x181064261: mov r10, r13
    r10 = v45188;

    // 0x181064275: xor r9, r11
    r9 = v45217;

    // 0x18106427c: mov rcx, r9
    rcx = v45226;

    // 0x181064283: mov r15, r9
    r15 = v45226;

    // 0x181064297: and r14, rcx
    r14 = v45255;

    // 0x1810642ed: or rcx, rax
    rcx = v45316;

    // 0x181064313: or rax, rcx
    rax = v45350;

    // 0x181064323: and r14, r15
    r14 = v45419;

    // 0x181064339: mov rdi, qword ptr [rbp - 8]
    rdi = v43027;

    // 0x18106433d: mov rax, rdi
    rax = v45447;

    // 0x181064364: add rax, qword ptr [rbp - 0x108]
    rax = v45451;

    // 0x18106436b: adc r14, qword ptr [rbp - 0x100]
    r14 = v45474;

    // 0x181064372: mov rdx, r14
    rdx = v45509;

    // 0x181064375: mov r8, qword ptr [rbp - 0xc0]
    r8 = v40249;

    // 0x181064380: mov rdi, rax
    rdi = v45501;

    // 0x181064387: mov r9, qword ptr [rbp - 0x118]
    r9 = v40211;

    // 0x18106438e: add r9, rdi
    r9 = v45527;

    // 0x181064391: mov r15, qword ptr [rbp - 0x120]
    r15 = v40230;

    // 0x18106439b: mov rcx, rdi
    rcx = v45527;

    // 0x1810643a6: sbb rsi, rdx
    rsi = v45561;

    // 0x1810643a9: mov r13, qword ptr [rbp - 0x110]
    r13 = v40277;

    // 0x1810643b0: sub r13, rdi
    r13 = v45571;

    // 0x1810643b3: mov r11, qword ptr [rbp - 0x58]
    r11 = v40305;

    // 0x1810643b7: sbb r11, rdx
    r11 = v45581;

    // 0x1810643be: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10313;

    // 0x1810643c6: mov rbx, r13
    rbx = v45573;

    // 0x1810643cd: add r9, rbx
    r9 = v45610;

    // 0x18106440c: mov r10, rbx
    r10 = v45610;

    // 0x181064418: sbb r12, r11
    r12 = v45726;

    // 0x18106441b: sub rcx, rbx
    rcx = v45553;

    // 0x18106441e: sbb rsi, r11
    rsi = v45563;

    // 0x181064421: add rax, rcx
    rax = v45501;

    // 0x181064424: adc rsi, r14
    rsi = v45509;

    // 0x18106442e: mov r14, rax
    r14 = v45772;

    // 0x181064431: mov rcx, rdx
    rcx = v45773;

    // 0x181064434: or rcx, rsi
    rcx = v45768;

    // 0x181064437: add r9, rax
    r9 = v45772;

    // 0x18106448d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9047;

    // 0x181064496: mov rax, qword ptr [rbp - 0x190]
    rax = v3421;

    // 0x1810644b8: add rdx, rsi
    rdx = v45903;

    // 0x1810644bb: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3455;

    // 0x1810644c6: add rsi, rdx
    rsi = v45914;

    // 0x1810644c9: add rax, r13
    rax = v45573;

    // 0x1810644cc: mov r8, qword ptr [rbp - 0x58]
    r8 = v45583;

    // 0x1810644d3: sub rax, rbx
    rax = v45936;

    // 0x1810644d6: sbb rsi, r11
    rsi = v45946;

    // 0x1810644d9: sub rax, r14
    rax = v45954;

    // 0x1810644dc: sbb rsi, rcx
    rsi = v45962;

    // 0x1810644ee: add r9, rax
    r9 = v46001;

    // 0x1810644f4: sub r10, r14
    r10 = v45718;

    // 0x1810644f7: sbb r12, rcx
    r12 = v45728;

    // 0x1810644fa: add r10, r13
    r10 = v45573;

    // 0x181064500: sub r10, rax
    r10 = v46037;

    // 0x181064503: sbb r12, rsi
    r12 = v46045;

    // 0x181064506: mov rax, qword ptr [rbp - 0x78]
    rax = v22476;

    // 0x181064512: add r10, r9
    r10 = v46005;

    // 0x18106452d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2842;

    // 0x18106453d: mov rdx, qword ptr [rbp - 0x5e0]
    rdx = v9858;

    // 0x18106454e: or rsi, rdx
    rsi = v46152;

    // 0x18106458b: mov rsi, rcx
    rsi = v46189;

    // 0x18106458e: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t264;

    // 0x181064596: sub rdx, rsi
    rdx = t265;

    // 0x181064599: mov r8, rdx
    r8 = v46203;

    // 0x1810645a4: lea r9, [rsi + r8]
    r9 = v46199;

    // 0x1810645a8: add rax, r9
    rax = t266;

    // 0x1810645ab: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3946;

    // 0x1810645b2: sub r10, r9
    r10 = t267;

    // 0x1810645b5: add r10, rdi
    r10 = t268;

    // 0x1810645b8: sub rcx, rsi
    rcx = t269;

    // 0x1810645bb: mov rsi, r10
    rsi = v46237;

    // 0x1810645c3: sub rcx, r8
    rcx = v46245;

    // 0x1810645c6: sub rcx, rsi
    rcx = v46259;

    // 0x1810645d2: add rsi, r8
    rsi = v46213;

    // 0x1810645d5: sub rdx, rsi
    rdx = v46203;

    // 0x1810645d8: sub rdx, rcx
    rdx = v46289;

    // 0x1810645db: add rax, rdi
    rax = v46219;

    // 0x1810645de: mov rcx, r10
    rcx = v46237;

    // 0x1810645e1: sub rcx, rdi
    rcx = v46313;

    // 0x1810645e4: imul rdx, qword ptr [rbp - 0x88]
    rdx = v46297;

    // 0x1810645ec: add rax, rdx
    rax = t270;

    // 0x1810645ef: sub rcx, rdx
    rcx = t271;

    // 0x1810645f2: imul rcx, qword ptr [rbp - 0x60]
    rcx = t272;

    // 0x1810645f7: add rcx, rax
    rcx = t273;

    // 0x181064601: mov rdi, qword ptr [rbp - 0x80]
    rdi = v40145;

    // 0x181064605: mov r8, rdi
    r8 = v46366;

    // 0x181064608: mov r11, qword ptr [rbp - 0x250]
    r11 = v3972;

    // 0x18106461d: mov rcx, rdi
    rcx = v46372;

    // 0x18106462e: mov rax, rdi
    rax = v46372;

    // 0x181064634: add rdx, rcx
    rdx = v46380;

    // 0x181064637: mov r10, qword ptr [rbp - 0x248]
    r10 = v3959;

    // 0x181064642: mov rcx, r8
    rcx = v46403;

    // 0x181064649: add rcx, rdx
    rcx = v46393;

    // 0x18106464c: add rax, r11
    rax = v46370;

    // 0x181064678: mov rax, rdi
    rax = v46372;

    // 0x181064685: add rdx, rcx
    rdx = v46461;

    // 0x18106468c: add r8, rdx
    r8 = v46485;

    // 0x181064693: mov rcx, rax
    rcx = v46469;

    // 0x181064696: sub rcx, r11
    rcx = v46516;

    // 0x18106469d: sbb r8, r10
    r8 = v46497;

    // 0x1810646b1: mov r9, qword ptr [rbp - 0x130]
    r9 = v33979;

    // 0x1810646b8: mov rsi, r9
    rsi = v46558;

    // 0x1810646bb: xor rsi, rdx
    rsi = v46556;

    // 0x1810646c2: mov rcx, rsi
    rcx = v46569;

    // 0x1810646c9: mov rax, rsi
    rax = v46569;

    // 0x1810646e4: mov rsi, r9
    rsi = v46558;

    // 0x1810646e7: xor rsi, rdx
    rsi = v46609;

    // 0x1810646ee: mov rcx, rsi
    rcx = v46620;

    // 0x1810646f5: mov rdi, rsi
    rdi = v46620;

    // 0x1810646fc: shr rdi, cl
    rdi = v46635;

    // 0x181064720: mov rdi, r9
    rdi = v46558;

    // 0x181064723: xor rdi, rsi
    rdi = v46676;

    // 0x18106472a: mov rcx, rdi
    rcx = v46687;

    // 0x181064731: mov r8, rdi
    r8 = v46687;

    // 0x18106475c: mov r8, r9
    r8 = v46558;

    // 0x18106475f: xor r8, rdi
    r8 = v46743;

    // 0x181064766: mov rcx, r8
    rcx = v46754;

    // 0x181064769: mov r9, r8
    r9 = v46754;

    // 0x181064777: or rsi, rdx
    rsi = v46669;

    // 0x181064791: or rax, rsi
    rax = v46783;

    // 0x1810647a1: mov r11, qword ptr [rbp - 0x138]
    r11 = v34517;

    // 0x1810647a8: mov r8, r11
    r8 = v46828;

    // 0x1810647ab: xor r8, rdi
    r8 = v46826;

    // 0x1810647b2: mov rcx, r8
    rcx = v46839;

    // 0x1810647b9: mov rsi, r8
    rsi = v46839;

    // 0x1810647cd: mov r10, r11
    r10 = v46828;

    // 0x1810647d0: xor r10, r9
    r10 = v46868;

    // 0x1810647d7: mov rcx, r10
    rcx = v46879;

    // 0x1810647de: mov rdx, r10
    rdx = v46879;

    // 0x181064810: mov r8, r11
    r8 = v46828;

    // 0x181064813: xor r8, rsi
    r8 = v46946;

    // 0x18106481a: mov rcx, r8
    rcx = v46957;

    // 0x181064821: mov r9, r8
    r9 = v46957;

    // 0x181064842: or rsi, rdi
    rsi = v46939;

    // 0x18106484f: mov r9, r11
    r9 = v46828;

    // 0x181064852: xor r9, rdi
    r9 = v47020;

    // 0x181064859: mov rcx, r9
    rcx = v47031;

    // 0x181064860: mov r8, r9
    r8 = v47031;

    // 0x181064885: or rcx, rsi
    rcx = v47013;

    // 0x18106489e: mov r11, qword ptr [rbp - 0x128]
    r11 = v34863;

    // 0x1810648a5: mov rdi, r11
    rdi = v47130;

    // 0x1810648a8: xor rdi, rsi
    rdi = v47128;

    // 0x1810648af: mov rcx, rdi
    rcx = v47141;

    // 0x1810648b6: mov rax, rdi
    rax = v47141;

    // 0x1810648ca: mov r9, r11
    r9 = v47130;

    // 0x1810648cd: xor r9, r8
    r9 = v47170;

    // 0x1810648d4: mov rcx, r9
    rcx = v47181;

    // 0x1810648db: mov r10, r9
    r10 = v47181;

    // 0x18106490d: mov r8, r11
    r8 = v47130;

    // 0x181064910: xor r8, rsi
    r8 = v47248;

    // 0x181064917: mov rcx, r8
    rcx = v47259;

    // 0x18106491e: mov r9, r8
    r9 = v47259;

    // 0x18106493f: or rsi, rdi
    rsi = v47241;

    // 0x18106494c: mov r9, r11
    r9 = v47130;

    // 0x18106494f: xor r9, rdi
    r9 = v47322;

    // 0x181064956: mov rcx, r9
    rcx = v47333;

    // 0x18106495d: mov r8, r9
    r8 = v47333;

    // 0x181064980: or rcx, rsi
    rcx = v47315;

    // 0x1810649a9: mov r9, rsi
    r9 = v47431;

    // 0x1810649ac: xor r9, rdi
    r9 = v47433;

    // 0x1810649b3: mov rcx, r9
    rcx = v47444;

    // 0x1810649ba: mov r8, r9
    r8 = v47444;

    // 0x1810649da: mov r9, rsi
    r9 = v47431;

    // 0x1810649dd: xor r9, rax
    r9 = v47499;

    // 0x1810649e4: mov rcx, r9
    rcx = v47510;

    // 0x1810649eb: mov rdi, r9
    rdi = v47510;

    // 0x181064a09: mov r10, rsi
    r10 = v47431;

    // 0x181064a0c: xor r10, r9
    r10 = v47557;

    // 0x181064a13: mov rcx, r10
    rcx = v47568;

    // 0x181064a1a: mov r11, r10
    r11 = v47568;

    // 0x181064a3b: xor rsi, r8
    rsi = v47606;

    // 0x181064a42: mov rcx, rsi
    rcx = v47615;

    // 0x181064a49: mov r14, rsi
    r14 = v47615;

    // 0x181064a6a: or rcx, rbx
    rcx = v47599;

    // 0x181064a86: or rsi, rcx
    rsi = v47671;

    // 0x181064a99: mov rcx, qword ptr [rbp - 0x3b8]
    rcx = v14895;

    // 0x181064ab3: mov r10, rsi
    r10 = v47762;

    // 0x181064ab6: xor r10, r9
    r10 = v47764;

    // 0x181064abd: mov rcx, r10
    rcx = v47775;

    // 0x181064ac4: mov r8, r10
    r8 = v47775;

    // 0x181064ad8: mov rbx, rsi
    rbx = v47762;

    // 0x181064adb: xor rbx, r11
    rbx = v47804;

    // 0x181064ae2: mov rcx, rbx
    rcx = v47815;

    // 0x181064ae9: mov rdi, rbx
    rdi = v47815;

    // 0x181064b04: mov r9, rsi
    r9 = v47762;

    // 0x181064b11: xor r9, r11
    r9 = v47875;

    // 0x181064b18: mov rcx, r9
    rcx = v47884;

    // 0x181064b1f: mov r10, r9
    r10 = v47884;

    // 0x181064b4d: or r8, rcx
    r8 = v47915;

    // 0x181064b5a: xor rsi, r9
    rsi = v47956;

    // 0x181064b61: mov rcx, rsi
    rcx = v47965;

    // 0x181064b68: mov r10, rsi
    r10 = v47965;

    // 0x181064b8b: or rcx, r8
    rcx = v47949;

    // 0x181064baa: mov r8, rsi
    r8 = v48076;

    // 0x181064bb7: xor r8, rbx
    r8 = v48080;

    // 0x181064bbe: mov rcx, r8
    rcx = v48089;

    // 0x181064bc5: mov rdi, r8
    rdi = v48089;

    // 0x181064bd9: mov r10, rsi
    r10 = v48076;

    // 0x181064bdc: xor r10, r9
    r10 = v48118;

    // 0x181064be3: mov rcx, r10
    rcx = v48129;

    // 0x181064bea: mov r11, r10
    r11 = v48129;

    // 0x181064c1c: mov r10, rsi
    r10 = v48076;

    // 0x181064c1f: xor r10, r9
    r10 = v48196;

    // 0x181064c26: mov rcx, r10
    rcx = v48207;

    // 0x181064c2d: mov r11, r10
    r11 = v48207;

    // 0x181064c4e: or r9, r8
    r9 = v48189;

    // 0x181064c5b: xor rsi, r10
    rsi = v48270;

    // 0x181064c62: mov rcx, rsi
    rcx = v48279;

    // 0x181064c69: mov r8, rsi
    r8 = v48279;

    // 0x181064c8c: or rcx, r9
    rcx = v48263;

    // 0x181064c9d: and rdx, rcx
    rdx = v48351;

    // 0x181064cb3: mov r11, qword ptr [rbp - 0x5e8]
    r11 = v12621;

    // 0x181064cba: mov rsi, r11
    rsi = v48384;

    // 0x181064cbd: xor rsi, r8
    rsi = v48382;

    // 0x181064cc4: mov rcx, rsi
    rcx = v48395;

    // 0x181064ccb: mov rdi, rsi
    rdi = v48395;

    // 0x181064ce2: mov r10, r11
    r10 = v48384;

    // 0x181064ce5: xor r10, r9
    r10 = v48431;

    // 0x181064cec: mov rcx, r10
    rcx = v48442;

    // 0x181064cf3: mov rsi, r10
    rsi = v48442;

    // 0x181064cfa: shr rsi, cl
    rsi = v48457;

    // 0x181064d15: mov r9, r11
    r9 = v48384;

    // 0x181064d18: xor r9, r8
    r9 = v48493;

    // 0x181064d1f: mov rcx, r9
    rcx = v48504;

    // 0x181064d26: mov r10, r9
    r10 = v48504;

    // 0x181064d54: or rdi, rcx
    rdi = v48535;

    // 0x181064d61: mov r10, r11
    r10 = v48384;

    // 0x181064d64: xor r10, r8
    r10 = v48576;

    // 0x181064d6b: mov rcx, r10
    rcx = v48587;

    // 0x181064d72: mov r9, r10
    r9 = v48587;

    // 0x181064d95: or rcx, rdi
    rcx = v48569;

    // 0x181064da6: and rdx, rcx
    rdx = v48659;

    // 0x181064dbc: mov r11, qword ptr [rbp - 0x5d8]
    r11 = v14152;

    // 0x181064dc3: mov rsi, r11
    rsi = v48692;

    // 0x181064dc6: xor rsi, r8
    rsi = v48690;

    // 0x181064dcd: mov rcx, rsi
    rcx = v48703;

    // 0x181064dd4: mov rdi, rsi
    rdi = v48703;

    // 0x181064deb: mov r10, r11
    r10 = v48692;

    // 0x181064dee: xor r10, r9
    r10 = v48739;

    // 0x181064df5: mov rcx, r10
    rcx = v48750;

    // 0x181064dfc: mov rsi, r10
    rsi = v48750;

    // 0x181064e1e: mov r9, r11
    r9 = v48692;

    // 0x181064e21: xor r9, r8
    r9 = v48801;

    // 0x181064e28: mov rcx, r9
    rcx = v48812;

    // 0x181064e2f: mov r10, r9
    r10 = v48812;

    // 0x181064e5d: or rdi, rcx
    rdi = v48843;

    // 0x181064e6a: mov r10, r11
    r10 = v48692;

    // 0x181064e6d: xor r10, r8
    r10 = v48884;

    // 0x181064e74: mov rcx, r10
    rcx = v48895;

    // 0x181064e7b: mov r9, r10
    r9 = v48895;

    // 0x181064e9f: or rcx, rdi
    rcx = v48877;

    // 0x181064eb0: and rdx, rcx
    rdx = v48967;

    // 0x181064eb3: mov rcx, qword ptr [rbp - 0x3c8]
    rcx = v11600;

    // 0x181064ed0: mov r10, rsi
    r10 = v49001;

    // 0x181064ed3: xor r10, r9
    r10 = v49003;

    // 0x181064eda: mov rcx, r10
    rcx = v49014;

    // 0x181064ee1: mov rdi, r10
    rdi = v49014;

    // 0x181064f03: mov r9, rsi
    r9 = v49001;

    // 0x181064f06: xor r9, r8
    r9 = v49068;

    // 0x181064f0d: mov rcx, r9
    rcx = v49079;

    // 0x181064f14: mov r10, r9
    r10 = v49079;

    // 0x181064f35: mov r9, rsi
    r9 = v49001;

    // 0x181064f42: xor r9, r11
    r9 = v49137;

    // 0x181064f49: mov rcx, r9
    rcx = v49146;

    // 0x181064f50: mov r10, r9
    r10 = v49146;

    // 0x181064f71: or r9, r8
    r9 = v49128;

    // 0x181064f74: xor rsi, rax
    rsi = v47499;

    // 0x181064f7b: mov rcx, rsi
    rcx = v49216;

    // 0x181064f82: mov r8, rsi
    r8 = v49216;

    // 0x181064fa5: or rcx, r9
    rcx = v49202;

    // 0x181064fab: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v15262;

    // 0x181064fc5: mov rdi, rsi
    rdi = v49305;

    // 0x181064fc8: xor rdi, r9
    rdi = v49307;

    // 0x181064fcf: mov rcx, rdi
    rcx = v49318;

    // 0x181064fd6: mov r8, rdi
    r8 = v49318;

    // 0x181064fed: mov r11, rsi
    r11 = v49305;

    // 0x181064ff0: xor r11, r10
    r11 = v49354;

    // 0x181064ff7: mov rcx, r11
    rcx = v49365;

    // 0x181064ffe: mov rdi, r11
    rdi = v49365;

    // 0x181065020: mov r10, rsi
    r10 = v49305;

    // 0x181065023: xor r10, r9
    r10 = v49416;

    // 0x18106502a: mov rcx, r10
    rcx = v49427;

    // 0x181065031: mov r11, r10
    r11 = v49427;

    // 0x18106505f: or r8, rcx
    r8 = v49458;

    // 0x18106506c: xor rsi, r9
    rsi = v49499;

    // 0x181065073: mov rcx, rsi
    rcx = v49508;

    // 0x18106507a: mov r10, rsi
    r10 = v49508;

    // 0x18106509f: or rcx, r8
    rcx = v49492;

    // 0x1810650bd: mov rcx, qword ptr [rbp - 8]
    rcx = v43027;

    // 0x1810650c1: mov r13, rcx
    r13 = v49632;

    // 0x1810650cb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v43954;

    // 0x1810650cf: mov r12, rsi
    r12 = v49655;

    // 0x1810650de: mov r15, r12
    r15 = v49659;

    // 0x1810650e1: sbb r15, rax
    r15 = v49689;

    // 0x181065129: mov rax, qword ptr [rbp - 0x168]
    rax = v44770;

    // 0x181065136: mov rcx, qword ptr [rbp - 0x150]
    rcx = v45384;

    // 0x18106514b: and r9, rax
    r9 = v49812;

    // 0x181065151: mov rcx, qword ptr [rbp - 0x148]
    rcx = v45482;

    // 0x181065166: and r9, rax
    r9 = v49837;

    // 0x18106516c: mov rax, qword ptr [rbp - 0x3d0]
    rax = v11949;

    // 0x181065187: mov r14, r8
    r14 = v49870;

    // 0x18106518a: xor r14, r10
    r14 = v49872;

    // 0x181065191: mov rcx, r14
    rcx = v49883;

    // 0x181065198: mov rdx, r14
    rdx = v49883;

    // 0x1810651ac: mov rdi, r8
    rdi = v49870;

    // 0x1810651af: xor rdi, rsi
    rdi = v49912;

    // 0x1810651b6: mov rcx, rdi
    rcx = v49923;

    // 0x1810651bd: mov rax, rdi
    rax = v49923;

    // 0x1810651ef: mov rsi, r8
    rsi = v49870;

    // 0x1810651f2: xor rsi, rax
    rsi = v49990;

    // 0x1810651f9: mov rcx, rsi
    rcx = v50001;

    // 0x181065200: mov r10, rsi
    r10 = v50001;

    // 0x181065221: or rsi, rdi
    rsi = v49983;

    // 0x18106522e: xor r8, rax
    r8 = v50064;

    // 0x181065235: mov rcx, r8
    rcx = v50073;

    // 0x18106523c: mov rdi, r8
    rdi = v50073;

    // 0x18106525f: or rax, rsi
    rax = v50057;

    // 0x18106528c: mov rsi, rbx
    rsi = v50186;

    // 0x18106528f: xor rsi, rdx
    rsi = v50188;

    // 0x181065296: mov rcx, rsi
    rcx = v50199;

    // 0x18106529d: mov rax, rsi
    rax = v50199;

    // 0x1810652b4: mov r8, rbx
    r8 = v50186;

    // 0x1810652b7: xor r8, rsi
    r8 = v50235;

    // 0x1810652be: mov rcx, r8
    rcx = v50246;

    // 0x1810652c5: mov r14, r8
    r14 = v50246;

    // 0x1810652e7: mov rsi, rbx
    rsi = v50186;

    // 0x1810652ea: xor rsi, rdx
    rsi = v50297;

    // 0x1810652f1: mov rcx, rsi
    rcx = v50308;

    // 0x1810652f8: mov r8, rsi
    r8 = v50308;

    // 0x181065326: or rdx, rcx
    rdx = v50339;

    // 0x181065333: xor rbx, rsi
    rbx = v50380;

    // 0x18106533a: mov rcx, rbx
    rcx = v50389;

    // 0x181065341: mov r8, rbx
    r8 = v50389;

    // 0x181065364: or rcx, rdx
    rcx = v50373;

    // 0x181065389: mov rsi, rbx
    rsi = v50492;

    // 0x18106538c: xor rsi, rdx
    rsi = v50494;

    // 0x181065393: mov rcx, rsi
    rcx = v50505;

    // 0x18106539a: mov r14, rsi
    r14 = v50505;

    // 0x1810653a1: shr r14, cl
    r14 = v50520;

    // 0x1810653b7: mov rsi, rbx
    rsi = v50492;

    // 0x1810653ba: xor rsi, rdx
    rsi = v50553;

    // 0x1810653c1: mov rcx, rsi
    rcx = v50564;

    // 0x1810653c8: mov rax, rsi
    rax = v50564;

    // 0x1810653f3: mov r8, rbx
    r8 = v50492;

    // 0x1810653f6: xor r8, rsi
    r8 = v50620;

    // 0x1810653fd: mov rcx, r8
    rcx = v50631;

    // 0x181065404: mov r10, r8
    r10 = v50631;

    // 0x18106542f: xor rbx, rsi
    rbx = v50687;

    // 0x181065436: mov rcx, rbx
    rcx = v50696;

    // 0x18106543d: mov r8, rbx
    r8 = v50696;

    // 0x181065447: or r14, rdx
    r14 = v50613;

    // 0x181065463: or rax, r14
    rax = v50725;

    // 0x181065475: mov rax, qword ptr [rbp - 0x1b8]
    rax = v11422;

    // 0x18106548f: mov rsi, rbx
    rsi = v50816;

    // 0x181065492: xor rsi, rdx
    rsi = v50818;

    // 0x181065499: mov rcx, rsi
    rcx = v50829;

    // 0x1810654a0: mov rax, rsi
    rax = v50829;

    // 0x1810654b1: mov rdx, rbx
    rdx = v50816;

    // 0x1810654be: xor rdx, rsi
    rdx = v50871;

    // 0x1810654c5: mov rcx, rdx
    rcx = v50880;

    // 0x1810654cc: mov r14, rdx
    r14 = v50880;

    // 0x1810654ea: mov r8, rbx
    r8 = v50816;

    // 0x1810654ed: xor r8, rsi
    r8 = v50927;

    // 0x1810654f4: mov rcx, r8
    rcx = v50938;

    // 0x1810654fb: mov rdx, r8
    rdx = v50938;

    // 0x181065526: xor rbx, rsi
    rbx = v50994;

    // 0x18106552d: mov rcx, rbx
    rcx = v51003;

    // 0x181065534: mov r8, rbx
    r8 = v51003;

    // 0x18106554b: or rcx, r10
    rcx = v50969;

    // 0x181065567: or rax, rcx
    rax = v51041;

    // 0x181065574: mov rax, qword ptr [rbp - 0x1b0]
    rax = v13550;

    // 0x181065594: mov r8, rbx
    r8 = v51132;

    // 0x181065597: xor r8, rsi
    r8 = v51134;

    // 0x18106559e: mov rcx, r8
    rcx = v51145;

    // 0x1810655a5: mov rax, r8
    rax = v51145;

    // 0x1810655c3: mov rsi, rbx
    rsi = v51132;

    // 0x1810655c6: xor rsi, rdx
    rsi = v51192;

    // 0x1810655cd: mov rcx, rsi
    rcx = v51203;

    // 0x1810655d4: mov r8, rsi
    r8 = v51203;

    // 0x1810655db: shr r8, cl
    r8 = v51218;

    // 0x1810655ff: mov r8, rbx
    r8 = v51132;

    // 0x181065602: xor r8, rsi
    r8 = v51259;

    // 0x181065609: mov rcx, r8
    rcx = v51270;

    // 0x181065610: mov r10, r8
    r10 = v51270;

    // 0x18106563b: xor rbx, rsi
    rbx = v51326;

    // 0x181065642: mov rcx, rbx
    rcx = v51335;

    // 0x181065649: mov r8, rbx
    r8 = v51335;

    // 0x181065653: or r14, rdx
    r14 = v51252;

    // 0x18106566f: or rax, r14
    rax = v51364;

    // 0x18106568b: mov rax, qword ptr [rbp - 0x3d8]
    rax = v13200;

    // 0x1810656a5: mov rbx, rsi
    rbx = v51462;

    // 0x1810656a8: xor rbx, r14
    rbx = v51464;

    // 0x1810656af: mov rcx, rbx
    rcx = v51475;

    // 0x1810656b6: mov rdx, rbx
    rdx = v51475;

    // 0x1810656ca: mov r10, rsi
    r10 = v51462;

    // 0x1810656cd: xor r10, r8
    r10 = v51504;

    // 0x1810656d4: mov rcx, r10
    rcx = v51515;

    // 0x1810656db: mov rax, r10
    rax = v51515;

    // 0x18106570d: mov r10, rsi
    r10 = v51462;

    // 0x181065710: xor r10, rdx
    r10 = v51582;

    // 0x181065717: mov rcx, r10
    rcx = v51593;

    // 0x18106571e: mov rbx, r10
    rbx = v51593;

    // 0x18106573f: or rdx, r8
    rdx = v51575;

    // 0x18106574c: xor rsi, r8
    rsi = v51656;

    // 0x181065753: mov rcx, rsi
    rcx = v51665;

    // 0x18106575a: mov r10, rsi
    r10 = v51665;

    // 0x18106577d: or rax, rdx
    rax = v51649;

    // 0x18106578d: and rdi, rax
    rdi = v51737;

    // 0x181065799: mov rax, rdi
    rax = v51761;

    // 0x18106579f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v49636;

    // 0x1810657a7: mov rcx, r12
    rcx = v49659;

    // 0x1810657aa: sbb rcx, qword ptr [rbp - 0x18]
    rcx = v51787;

    // 0x1810657ae: mov rbx, qword ptr [rbp - 0x600]
    rbx = v2673;

    // 0x1810657b5: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v17072;

    // 0x1810657bf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v22603;

    // 0x1810657ca: mov rcx, qword ptr [rbp - 0x220]
    rcx = v22622;

    // 0x1810657d5: mov rcx, qword ptr [rbp - 0x210]
    rcx = v28142;

    // 0x1810657e3: mov rcx, qword ptr [rbp - 0x218]
    rcx = v28161;

    // 0x1810657f1: sbb r12, r15
    r12 = v49659;

    // 0x1810657f4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v34256;

    // 0x1810657fc: mov r12, rbx
    r12 = v51797;

    // 0x1810657ff: sbb rdi, rax
    rdi = v51851;

    // 0x181065807: and r15, rax
    r15 = v51911;

    // 0x181065811: mov rcx, r13
    rcx = v49681;

    // 0x18106582c: mov rax, r13
    rax = v49681;

    // 0x18106583c: add rax, qword ptr [rbp - 0x60]
    rax = v51946;

    // 0x181065840: adc r15, qword ptr [rbp - 0x198]
    r15 = v51963;

    // 0x181065847: mov rcx, r15
    rcx = v51979;

    // 0x18106584a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v40249;

    // 0x181065855: mov rdx, rax
    rdx = v51971;

    // 0x18106585c: mov r11, qword ptr [rbp - 0x90]
    r11 = v46421;

    // 0x181065863: add r11, rdx
    r11 = v51997;

    // 0x181065866: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v46440;

    // 0x181065870: mov rsi, rdx
    rsi = v51997;

    // 0x18106587b: sbb rdi, rcx
    rdi = v52031;

    // 0x18106587e: mov r8, qword ptr [rbp - 0x178]
    r8 = v39905;

    // 0x18106588a: mov r13, qword ptr [rbp - 0x190]
    r13 = v46469;

    // 0x181065891: sub r13, rdx
    r13 = v52054;

    // 0x181065894: mov r8, qword ptr [rbp - 0x80]
    r8 = v46497;

    // 0x181065898: sbb r8, rcx
    r8 = v52064;

    // 0x18106589f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v39981;

    // 0x1810658ae: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10313;

    // 0x1810658b6: mov r9, r13
    r9 = v52056;

    // 0x1810658bd: add r11, r9
    r11 = v52106;

    // 0x1810658c3: mov rcx, r9
    rcx = v52106;

    // 0x1810658cf: sbb r14, r8
    r14 = v52136;

    // 0x1810658d2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v40077;

    // 0x1810658e1: sub rsi, r9
    rsi = v52023;

    // 0x1810658e4: sbb rdi, r8
    rdi = v52033;

    // 0x1810658e7: add rsi, rax
    rsi = v51971;

    // 0x1810658ea: adc rdi, r15
    rdi = v51979;

    // 0x1810658ed: mov rax, qword ptr [rbp - 0x188]
    rax = v45698;

    // 0x1810658fc: add r11, rsi
    r11 = v52197;

    // 0x181065902: mov rax, qword ptr [rbp - 0x250]
    rax = v3972;

    // 0x18106591a: add rdx, r10
    rdx = v52219;

    // 0x18106591d: mov r10, qword ptr [rbp - 0x248]
    r10 = v3959;

    // 0x181065928: add r10, rdx
    r10 = v52230;

    // 0x18106592b: add rax, r13
    rax = v52056;

    // 0x18106592e: mov r15, qword ptr [rbp - 0x80]
    r15 = v52066;

    // 0x181065935: mov rdx, qword ptr [rbp - 0x180]
    rdx = v40110;

    // 0x181065944: sub rax, r9
    rax = v52252;

    // 0x181065947: sbb r10, r8
    r10 = v52262;

    // 0x18106594a: sub rax, rsi
    rax = v52283;

    // 0x18106594d: sbb r10, rdi
    r10 = v52291;

    // 0x181065950: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v45892;

    // 0x18106595f: add r11, rax
    r11 = v52321;

    // 0x181065965: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v46079;

    // 0x181065974: sub rcx, rsi
    rcx = v52128;

    // 0x181065977: sbb r14, rdi
    r14 = v52138;

    // 0x18106597a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v46098;

    // 0x181065986: add rcx, r13
    rcx = v52056;

    // 0x18106598c: sub rcx, rax
    rcx = v52383;

    // 0x18106598f: sbb r14, r10
    r14 = v52391;

    // 0x181065992: mov rax, qword ptr [rbp - 0x78]
    rax = v22476;

    // 0x18106599e: add rcx, r11
    rcx = v52325;

    // 0x1810659a4: mov rax, qword ptr [rbp - 0xe0]
    rax = v46347;

    // 0x1810659cd: add rax, qword ptr [rbp - 0x5f8]
    rax = t274;

    // 0x1810659d4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10109;

    // 0x1810659db: imul rcx, rax
    rcx = t275;

    // 0x1810659df: mov rdx, qword ptr [rbp - 0x5f0]
    rdx = v10351;

    // 0x1810659e6: sub rdx, rcx
    rdx = t276;

    // 0x1810659ee: add rdx, rcx
    rdx = v52488;

    // 0x1810659f1: sub rax, rdx
    rax = t277;

    // 0x1810659f9: mov rcx, qword ptr [rbp - 0x238]
    rcx = v16194;

    // 0x181065a00: sub rcx, rdx
    rcx = t278;

    // 0x181065a03: mov r8, rdx
    r8 = v52506;

    // 0x181065a06: add rcx, qword ptr [rbp - 0x240]
    rcx = t279;

    // 0x181065a0d: sub rcx, rax
    rcx = v52538;

    // 0x181065a10: mov rdx, rcx
    rdx = v52546;

    // 0x181065a1d: add rcx, rdx
    rcx = t280;

    // 0x181065a20: imul rcx, qword ptr [rbp - 0x88]
    rcx = v52558;

    // 0x181065a28: mov rdi, qword ptr [rbp - 0x3e8]
    rdi = v3790;

    // 0x181065a2f: lea rdx, [rcx + rdi]
    rdx = t281;

    // 0x181065a33: add rdx, r8
    rdx = t282;

    // 0x181065a36: add rdx, rax
    rdx = v52574;

    // 0x181065a43: sub rsi, rdx
    rsi = t283;

    // 0x181065a46: add r8, rdi
    r8 = t284;

    // 0x181065a49: add r8, rax
    r8 = v52600;

    // 0x181065a4c: add r8, rcx
    r8 = t285;

    // 0x181065a59: add rax, r8
    rax = t286;

    // 0x181065a5c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v17050;

    // 0x181065a63: imul rsi, r8
    rsi = t287;

    // 0x181065a67: add rax, rsi
    rax = t288;

    // 0x181065a7f: add rax, qword ptr [rbp - 0x230]
    rax = t289;

    // 0x181065a98: mov rdx, qword ptr [rbp - 0x50]
    rdx = v28529;

    // 0x181065a9c: imul rax, rdx
    rax = t290;

    // 0x181065aaa: imul rcx, rdx
    rcx = t291;

    // 0x181065ab8: add rdx, rcx
    rdx = t292;

    // 0x181065abb: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v52704;

    // 0x181065ac3: sub rcx, rdx
    rcx = t293;

    // 0x181065ad0: add rsi, rcx
    rsi = t294;

    // 0x181065ad3: imul rsi, r8
    rsi = t295;

    // 0x181065ad7: add rax, qword ptr [rbp - 0x3e0]
    rax = t296;

    // 0x181065ade: add rax, rdx
    rax = t297;

    // 0x181065ae1: add rax, rsi
    rax = t298;

    // 0x181065aee: add rcx, rax
    rcx = t299;

    // 0x181065af1: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t300;

    // 0x181065aff: pop rbp
    rbp = v2057;

    // 0x18039a6cf: mov rsp, r12
    rsp = v51901;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t301;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = t302;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v51888;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v52041;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v52085;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v52146;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v52270;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v52441;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800490b2: mov r11, rcx
    r11 = v52822;

    // 0x1800490bf: mov r10, r8
    r10 = v52814;

    // 0x1800490c2: imul r10, rax
    r10 = t303;

    // 0x1800490c6: mov rdx, r10
    rdx = v53007;

    // 0x1800490c9: shr rdx, 0x20
    rdx = t304;

    // 0x1800490cd: mov rcx, r10
    rcx = v53007;

    // 0x1800490d0: shr rcx, 0x3c
    rcx = t305;

    // 0x1800490d4: shr rdx, cl
    rdx = t306;

    // 0x1800490d7: xor rdx, r10
    rdx = t307;

    // 0x1800490da: imul rdx, rax
    rdx = t308;

    // 0x1800490de: mov r13, r8
    r13 = v52814;

    // 0x1800490e1: xor rdx, r8
    rdx = t309;

    // 0x1800490ee: imul rax, rdx
    rax = t310;

    // 0x1800490fc: xor rcx, rax
    rcx = t311;

    // 0x1800490ff: mov r8, r11
    r8 = v53001;

    // 0x180049107: shl r8, cl
    r8 = t312;

    // 0x18004910e: add r8, rax
    r8 = v53084;

    // 0x180049280: mov rax, qword ptr [rsp + 0x20]
    rax = v52836;

    // 0x18004928c: pop rbx
    rbx = v52842;

    // 0x18004928d: pop rbp
    rbp = v52864;

    // 0x18004928e: pop rdi
    rdi = v52806;

    // 0x18004928f: pop rsi
    rsi = v52850;

    // 0x180049290: pop r12
    r12 = v52844;

    // 0x180049292: pop r13
    r13 = v52854;

    // 0x180049294: pop r14
    r14 = v52834;

    // 0x180049296: pop r15
    r15 = v52830;

    // 0x180390143: pop rax
    rax = v53142;

    // 0x18039025e: pop rbx
    rbx = v53152;

    // 0x18039025f: pop rax
    rax = v53241;

    // 0x1803901b4: pop rax
    rax = v53368;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x18039a703: sub rsp, 8
    rsp = 0x7fff001fee38;

    // 0x1813e17e9: mov rax, qword ptr [r12]
    rax = v53795;

    // 0x1813e17f7: add rcx, rax
    rcx = 0xbe61824987362ac3;

    // 0x1813e17fe: movabs rdx, 0x74c04ffc0b54063c
    rdx = 0x74c04ffc0b54063c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t320;
    *(uint8_t*)0x7fff001fee7e = t321;
    *(uint8_t*)0x7fff001fee7d = t322;
    *(uint8_t*)0x7fff001fee7c = t323;
    *(uint8_t*)0x7fff001fee7b = t324;
    *(uint8_t*)0x7fff001fee7a = t325;
    *(uint8_t*)0x7fff001fee79 = t326;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t348;
    *(uint8_t*)0x7fff001feee6 = t349;
    *(uint8_t*)0x7fff001feee5 = t350;
    *(uint8_t*)0x7fff001feee4 = t351;
    *(uint8_t*)0x7fff001feee3 = t352;
    *(uint8_t*)0x7fff001feee2 = t353;
    *(uint8_t*)0x7fff001feee1 = t354;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t355;
    *(uint8_t*)0x7fff001feefe = t356;
    *(uint8_t*)0x7fff001feefd = t357;
    *(uint8_t*)0x7fff001feefc = t358;
    *(uint8_t*)0x7fff001feefb = t359;
    *(uint8_t*)0x7fff001feefa = t360;
    *(uint8_t*)0x7fff001feef9 = t361;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t369;
    *(uint8_t*)0x7fff001fef36 = t370;
    *(uint8_t*)0x7fff001fef35 = t371;
    *(uint8_t*)0x7fff001fef34 = t372;
    *(uint8_t*)0x7fff001fef33 = t373;
    *(uint8_t*)0x7fff001fef32 = t374;
    *(uint8_t*)0x7fff001fef31 = t375;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t383;
    *(uint8_t*)0x7fff001fef7e = t384;
    *(uint8_t*)0x7fff001fef7d = t385;
    *(uint8_t*)0x7fff001fef7c = t386;
    *(uint8_t*)0x7fff001fef7b = t387;
    *(uint8_t*)0x7fff001fef7a = t388;
    *(uint8_t*)0x7fff001fef79 = t389;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039388a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e27f6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e27f7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18105baed: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18105bb05: mov qword ptr [rbp - 0x5d0], rdx
    *(uint8_t*)0x7fff001fe867 = t397;
    *(uint8_t*)0x7fff001fe866 = t398;
    *(uint8_t*)0x7fff001fe865 = t399;
    *(uint8_t*)0x7fff001fe864 = t400;
    *(uint8_t*)0x7fff001fe863 = t401;
    *(uint8_t*)0x7fff001fe862 = t402;
    *(uint8_t*)0x7fff001fe861 = t403;
    *(uint64_t*)0x7fff001fe860 = v2794;

    // 0x18105bb1a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t404;
    *(uint8_t*)0x7fff001fed76 = t405;
    *(uint8_t*)0x7fff001fed75 = t406;
    *(uint8_t*)0x7fff001fed74 = t407;
    *(uint8_t*)0x7fff001fed73 = t408;
    *(uint8_t*)0x7fff001fed72 = t409;
    *(uint8_t*)0x7fff001fed71 = t410;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18105bb4b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x374ba083acce4103;

    // 0x18105bb4e: setb byte ptr [rbp - 0x33]
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x18105bb5f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x374ba083acce4104;

    // 0x18105bb95: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x18105bbad: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v2842;

    // 0x18105bc32: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3088;

    // 0x18105bc3e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v3106;

    // 0x18105bc4f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t418;
    *(uint8_t*)0x7fff001feda6 = t419;
    *(uint8_t*)0x7fff001feda5 = t420;
    *(uint8_t*)0x7fff001feda4 = t421;
    *(uint8_t*)0x7fff001feda3 = t422;
    *(uint8_t*)0x7fff001feda2 = t423;
    *(uint8_t*)0x7fff001feda1 = t424;
    *(uint64_t*)0x7fff001feda0 = v3121;

    // 0x18105bc63: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t425;
    *(uint8_t*)0x7fff001fedce = t426;
    *(uint8_t*)0x7fff001fedcd = t427;
    *(uint8_t*)0x7fff001fedcc = t428;
    *(uint8_t*)0x7fff001fedcb = t429;
    *(uint8_t*)0x7fff001fedca = t430;
    *(uint8_t*)0x7fff001fedc9 = t431;
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x18105bc80: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3196;

    // 0x18105bc91: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v2840;

    // 0x18105bcba: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t439;
    *(uint8_t*)0x7fff001fed7e = t440;
    *(uint8_t*)0x7fff001fed7d = t441;
    *(uint8_t*)0x7fff001fed7c = t442;
    *(uint8_t*)0x7fff001fed7b = t443;
    *(uint8_t*)0x7fff001fed7a = t444;
    *(uint8_t*)0x7fff001fed79 = t445;
    *(uint64_t*)0x7fff001fed78 = v3075;

    // 0x18105bcd3: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = t446;

    // 0x18105bd27: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3408;

    // 0x18105bd36: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3421;

    // 0x18105bd63: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3455;

    // 0x18105bd7e: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v3484;

    // 0x18105bd8c: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3506;

    // 0x18105bda1: mov dword ptr [rbp - 0x2c8], edx
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x18105bdb1: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3558;

    // 0x18105bdd0: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3603;

    // 0x18105bde1: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3635;

    // 0x18105bdff: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3599;

    // 0x18105be23: mov qword ptr [rbp - 0x580], rax
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v3714;

    // 0x18105be5a: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x57;
    *(uint8_t*)0x7fff001fea4e = 0xb7;
    *(uint8_t*)0x7fff001fea4d = 0x1e;
    *(uint8_t*)0x7fff001fea4c = 0x8e;
    *(uint8_t*)0x7fff001fea4b = 0xf9;
    *(uint8_t*)0x7fff001fea4a = 0xcc;
    *(uint8_t*)0x7fff001fea49 = 0x24;
    *(uint64_t*)0x7fff001fea48 = v3790;

    // 0x18105be66: mov qword ptr [rbp - 0x598], rcx
    *(uint8_t*)0x7fff001fe89f = t447;
    *(uint8_t*)0x7fff001fe89e = t448;
    *(uint8_t*)0x7fff001fe89d = t449;
    *(uint8_t*)0x7fff001fe89c = t450;
    *(uint8_t*)0x7fff001fe89b = t451;
    *(uint8_t*)0x7fff001fe89a = t452;
    *(uint8_t*)0x7fff001fe899 = t453;
    *(uint64_t*)0x7fff001fe898 = v3803;

    // 0x18105be72: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3816;

    // 0x18105be7e: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v3829;

    // 0x18105be8a: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v3842;

    // 0x18105be96: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v3855;

    // 0x18105bea2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t454;
    *(uint8_t*)0x7fff001fecfe = t455;
    *(uint8_t*)0x7fff001fecfd = t456;
    *(uint8_t*)0x7fff001fecfc = t457;
    *(uint8_t*)0x7fff001fecfb = t458;
    *(uint8_t*)0x7fff001fecfa = t459;
    *(uint8_t*)0x7fff001fecf9 = t460;
    *(uint64_t*)0x7fff001fecf8 = v3868;

    // 0x18105beae: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x1;
    *(uint8_t*)0x7fff001fea53 = 0x7f;
    *(uint8_t*)0x7fff001fea52 = 0xff;
    *(uint8_t*)0x7fff001fea51 = 0xb6;
    *(uint64_t*)0x7fff001fea50 = v3881;

    // 0x18105bebd: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = t461;
    *(uint8_t*)0x7fff001fe876 = t462;
    *(uint8_t*)0x7fff001fe875 = t463;
    *(uint8_t*)0x7fff001fe874 = t464;
    *(uint8_t*)0x7fff001fe873 = t465;
    *(uint8_t*)0x7fff001fe872 = t466;
    *(uint8_t*)0x7fff001fe871 = t467;
    *(uint64_t*)0x7fff001fe870 = v3894;

    // 0x18105becc: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t468;
    *(uint8_t*)0x7fff001feaa6 = t469;
    *(uint8_t*)0x7fff001feaa5 = t470;
    *(uint8_t*)0x7fff001feaa4 = t471;
    *(uint8_t*)0x7fff001feaa3 = t472;
    *(uint8_t*)0x7fff001feaa2 = t473;
    *(uint8_t*)0x7fff001feaa1 = t474;
    *(uint64_t*)0x7fff001feaa0 = v3907;

    // 0x18105bedb: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3920;

    // 0x18105beea: mov qword ptr [rbp - 0x5c8], rcx
    *(uint8_t*)0x7fff001fe86f = t475;
    *(uint8_t*)0x7fff001fe86e = t476;
    *(uint8_t*)0x7fff001fe86d = t477;
    *(uint8_t*)0x7fff001fe86c = t478;
    *(uint8_t*)0x7fff001fe86b = t479;
    *(uint8_t*)0x7fff001fe86a = t480;
    *(uint8_t*)0x7fff001fe869 = t481;
    *(uint64_t*)0x7fff001fe868 = v3933;

    // 0x18105bef9: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3946;

    // 0x18105bf08: mov qword ptr [rbp - 0x248], r15
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3959;

    // 0x18105bf56: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4040;

    // 0x18105bf64: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4060;

    // 0x18105bf72: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v4080;

    // 0x18105bf81: mov qword ptr [rbp - 0x4a0], r10
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v4100;

    // 0x18105bf9a: mov qword ptr [rbp - 0x220], rdx
    *(uint64_t*)0x7fff001fec10 = v4134;

    // 0x18105bfa6: mov dword ptr [rbp - 0x308], ecx
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x1;
    *(uint32_t*)0x7fff001feb28 = 0x1;

    // 0x18105bfb6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3743;

    // 0x18105bfed: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4034;

    // 0x18105c003: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v4256;

    // 0x18105c00f: mov dword ptr [rbp - 0x30c], eax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x1;
    *(uint32_t*)0x7fff001feb24 = 0x1;

    // 0x18105c053: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v4357;

    // 0x18105c05f: mov dword ptr [rbp - 0x304], eax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x1;
    *(uint32_t*)0x7fff001feb2c = 0x1;

    // 0x18105c065: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3482;

    // 0x18105c073: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4399;

    // 0x18105c095: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4446;

    // 0x18105c0c5: mov qword ptr [rbp - 0x538], rax
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v4515;

    // 0x18105c0e7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4557;

    // 0x18105c103: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4608;

    // 0x18105c112: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c118: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c129: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4679;

    // 0x18105c147: mov qword ptr [rbp - 0x250], r14
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3972;

    // 0x18105c18d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4814;

    // 0x18105c19c: mov qword ptr [rbp - 0x1c8], r11
    *(uint64_t*)0x7fff001fec68 = v4841;

    // 0x18105c1a3: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c1aa: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c1b8: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v4899;

    // 0x18105c1f0: mov qword ptr [rbp - 0x4f0], rax
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v4963;

    // 0x18105c21d: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c232: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c23c: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v5089;

    // 0x18105c257: mov dword ptr [rbp - 0x88], r13d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18105c298: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c2a6: mov qword ptr [rbp - 0x430], r11
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v5240;

    // 0x18105c2ad: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c2b8: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v5274;

    // 0x18105c308: mov qword ptr [rbp - 0x600], r12
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x7f;
    *(uint8_t*)0x7fff001fe834 = 0xff;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x1f;
    *(uint8_t*)0x7fff001fe831 = 0xee;
    *(uint64_t*)0x7fff001fe830 = v2673;

    // 0x18105c34a: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v5443;

    // 0x18105c354: mov dword ptr [rbp - 0x300], eax
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x1;
    *(uint32_t*)0x7fff001feb30 = 0x1;

    // 0x18105c364: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5305;

    // 0x18105c390: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5432;

    // 0x18105c3a6: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v5566;

    // 0x18105c3b0: mov dword ptr [rbp - 0x2f8], eax
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x1;
    *(uint32_t*)0x7fff001feb38 = 0x1;

    // 0x18105c3ef: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v5651;

    // 0x18105c3fe: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint32_t*)0x7fff001feb34 = 0x1;

    // 0x18105c429: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v5718;

    // 0x18105c44a: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c44f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c457: mov qword ptr [rbp - 0x560], rax
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v5813;

    // 0x18105c48e: mov qword ptr [rbp - 0x4f8], rax
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v5895;

    // 0x18105c4a7: mov dword ptr [rbp - 0x290], esi
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x18105c4ad: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c4b4: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c4c3: mov dword ptr [rbp - 0x28c], esi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x18105c4cc: mov dword ptr [rbp - 0x2b4], esi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x18105c4d5: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v6008;

    // 0x18105c505: mov dword ptr [rbp - 0x2c4], eax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x18105c538: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c53f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c54d: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18105c5a7: mov dword ptr [rbp - 0x1a0], esi
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x18105c5ad: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c5b4: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c5c3: mov dword ptr [rbp - 0x230], eax
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x18105c5ef: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v6418;

    // 0x18105c60b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c617: mov byte ptr [rbp - 0x27], sil
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x18105c61b: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c624: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v6533;

    // 0x18105c64e: mov qword ptr [rbp - 0x530], rcx
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v6586;

    // 0x18105c680: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c685: cmp r14b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c691: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v6699;

    // 0x18105c6c2: mov qword ptr [rbp - 0x518], rdx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v6761;

    // 0x18105c6f8: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c6fd: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c707: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v6885;

    // 0x18105c73a: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v6949;

    // 0x18105c76f: mov byte ptr [rbp - 0x22], sil
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x18105c773: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c778: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c783: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7078;

    // 0x18105c7f9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7214;

    // 0x18105c80e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c815: mov dword ptr [rbp - 0x29c], esi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x18105c81e: mov dword ptr [rbp - 0x1a8], ecx
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x18105c84e: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c854: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c88c: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v7463;

    // 0x18105c8a8: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x18105c8ae: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c8b3: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c8c0: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7564;

    // 0x18105c8ca: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x18105c8d3: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x18105c8fa: mov qword ptr [rbp - 0x540], rcx
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v7637;

    // 0x18105c924: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c930: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c93b: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18105c96d: mov dword ptr [rbp - 0x2a4], r8d
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x18105c9a9: mov byte ptr [rbp - 0x21], cl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x18105c9ac: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105c9b3: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105c9c2: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x18105c9e6: mov qword ptr [rbp - 0x510], rcx
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v7999;

    // 0x18105ca05: mov byte ptr [rbp - 0x25], cl
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x18105ca08: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105ca0d: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105ca19: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v8103;

    // 0x18105ca3f: mov qword ptr [rbp - 0x4c8], rcx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v8149;

    // 0x18105ca6d: mov byte ptr [rbp - 0x23], cl
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x18105ca70: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105ca76: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105ca84: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8271;

    // 0x18105cac2: mov qword ptr [rbp - 0x460], rcx
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v8339;

    // 0x18105caf1: mov byte ptr [rbp - 0x26], cl
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x18105caf4: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105cafa: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105cb07: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v8466;

    // 0x18105cb30: mov qword ptr [rbp - 0x4d8], rdi
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v8519;

    // 0x18105cb5a: mov byte ptr [rbp - 0x24], cl
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x18105cb5d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105cb63: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105cb70: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8634;

    // 0x18105cbf8: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v8790;

    // 0x18105cc04: mov dword ptr [rbp - 0x2e4], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x1;
    *(uint32_t*)0x7fff001feb4c = 0x1;

    // 0x18105cc17: mov qword ptr [rbp - 0x1d0], r13
    *(uint64_t*)0x7fff001fec60 = v8663;

    // 0x18105cc43: mov qword ptr [rbp - 0x240], r8
    *(uint64_t*)0x7fff001febf0 = v8779;

    // 0x18105cc59: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v8910;

    // 0x18105cc65: mov dword ptr [rbp - 0x2ec], eax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint32_t*)0x7fff001feb44 = 0x1;

    // 0x18105cc75: mov qword ptr [rbp - 0x238], r14
    *(uint64_t*)0x7fff001febf8 = v7109;

    // 0x18105ccb3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105ccba: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v9034;

    // 0x18105ccc4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9047;

    // 0x18105cd05: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105cd0c: mov dword ptr [rbp - 0x298], edi
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x18105cd18: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x1;
    *(uint32_t*)0x7fff001feb50 = 0x1;

    // 0x18105cd56: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105cd5c: mov dword ptr [rbp - 0x294], ecx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x18105cd6a: mov dword ptr [rbp - 0x2e8], ecx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x1;
    *(uint32_t*)0x7fff001feb48 = 0x1;

    // 0x18105cdac: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9328;

    // 0x18105cde8: mov qword ptr [rbp - 0x5a0], r12
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v9393;

    // 0x18105cdf5: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v9415;

    // 0x18105ceab: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18105cfc0: mov qword ptr [rbp - 0x5f8], r14
    *(uint8_t*)0x7fff001fe83f = t482;
    *(uint8_t*)0x7fff001fe83e = t483;
    *(uint8_t*)0x7fff001fe83d = t484;
    *(uint8_t*)0x7fff001fe83c = t485;
    *(uint8_t*)0x7fff001fe83b = t486;
    *(uint8_t*)0x7fff001fe83a = t487;
    *(uint8_t*)0x7fff001fe839 = t488;
    *(uint64_t*)0x7fff001fe838 = v9936;

    // 0x18105cfe8: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0xc;
    *(uint8_t*)0x7fff001fe9e6 = 0xc0;
    *(uint8_t*)0x7fff001fe9e5 = 0x79;
    *(uint8_t*)0x7fff001fe9e4 = 0x91;
    *(uint8_t*)0x7fff001fe9e3 = 0x60;
    *(uint8_t*)0x7fff001fe9e2 = 0x22;
    *(uint8_t*)0x7fff001fe9e1 = 0xda;
    *(uint64_t*)0x7fff001fe9e0 = v9985;

    // 0x18105d02e: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe9df = 0xe9;
    *(uint8_t*)0x7fff001fe9de = 0x13;
    *(uint8_t*)0x7fff001fe9dd = 0xfb;
    *(uint8_t*)0x7fff001fe9dc = 0x4e;
    *(uint8_t*)0x7fff001fe9db = 0xa0;
    *(uint8_t*)0x7fff001fe9da = 0x73;
    *(uint8_t*)0x7fff001fe9d9 = 0x75;
    *(uint64_t*)0x7fff001fe9d8 = v10065;

    // 0x18105d04b: movzx esi, cl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x18105d04e: and esi, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t491;

    // 0x18105d054: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t492;
    *(uint8_t*)0x7fff001fed7e = t493;
    *(uint8_t*)0x7fff001fed7d = t494;
    *(uint8_t*)0x7fff001fed7c = t495;
    *(uint8_t*)0x7fff001fed7b = t496;
    *(uint8_t*)0x7fff001fed7a = t497;
    *(uint8_t*)0x7fff001fed79 = t498;
    *(uint64_t*)0x7fff001fed78 = v10109;

    // 0x18105d060: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10129;

    // 0x18105d084: mov qword ptr [rbp - 0x5e0], r10
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v9858;

    // 0x18105d0cb: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0xf5;
    *(uint8_t*)0x7fff001fe9ee = 0xa1;
    *(uint8_t*)0x7fff001fe9ed = 0x7d;
    *(uint8_t*)0x7fff001fe9ec = 0x90;
    *(uint8_t*)0x7fff001fe9eb = 0xc8;
    *(uint8_t*)0x7fff001fe9ea = 0xe1;
    *(uint8_t*)0x7fff001fe9e9 = 0x33;
    *(uint64_t*)0x7fff001fe9e8 = v10251;

    // 0x18105d100: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10313;

    // 0x18105d11b: mov qword ptr [rbp - 0x5f0], rcx
    *(uint8_t*)0x7fff001fe847 = 0xd9;
    *(uint8_t*)0x7fff001fe846 = 0xbb;
    *(uint8_t*)0x7fff001fe845 = 0x27;
    *(uint8_t*)0x7fff001fe844 = 0xa8;
    *(uint8_t*)0x7fff001fe843 = 0x2;
    *(uint8_t*)0x7fff001fe842 = 0xa8;
    *(uint8_t*)0x7fff001fe841 = 0x66;
    *(uint64_t*)0x7fff001fe840 = v10351;

    // 0x18105d12f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t499;
    *(uint8_t*)0x7fff001fec76 = t500;
    *(uint8_t*)0x7fff001fec75 = t501;
    *(uint8_t*)0x7fff001fec74 = t502;
    *(uint8_t*)0x7fff001fec73 = t503;
    *(uint8_t*)0x7fff001fec72 = t504;
    *(uint8_t*)0x7fff001fec71 = t505;
    *(uint64_t*)0x7fff001fec70 = v10382;

    // 0x18105d147: mov qword ptr [rbp - 0x5b0], rdx
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v10409;

    // 0x18105d15b: mov dword ptr [rbp - 0x2d0], edx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x18105d16f: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v10463;

    // 0x18105d189: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v10506;

    // 0x18105d1a3: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v10549;

    // 0x18105d1b8: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10583;

    // 0x18105d1cd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10617;

    // 0x18105d262: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v10794;

    // 0x18105d26d: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v10815;

    // 0x18105d27a: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10459;

    // 0x18105d285: mov qword ptr [rbp - 0x548], rcx
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v10848;

    // 0x18105d28f: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v10405;

    // 0x18105d29d: mov qword ptr [rbp - 0x5b8], rcx
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v10879;

    // 0x18105d2ac: mov qword ptr [rbp - 0x5a8], r12
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v10901;

    // 0x18105d2c8: mov dword ptr [rbp - 0x288], ecx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x1;
    *(uint32_t*)0x7fff001feba8 = 0x1;

    // 0x18105d30f: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint32_t*)0x7fff001febac = 0x1;

    // 0x18105d366: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x1;
    *(uint32_t*)0x7fff001febb0 = 0x1;

    // 0x18105d373: mov byte ptr [rbp - 0x31], r12b
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x18105d37b: mov qword ptr [rbp - 0x3a8], r11
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v11139;

    // 0x18105d392: mov dword ptr [rbp - 0x2d4], ecx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x18105d3ad: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11216;

    // 0x18105d3f1: mov qword ptr [rbp - 0x590], rdx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v11293;

    // 0x18105d419: mov byte ptr [rbp - 0x3b], bl
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x18105d41c: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d422: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d437: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11422;

    // 0x18105d458: mov qword ptr [rbp - 0x550], rsi
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v11412;

    // 0x18105d487: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d495: mov byte ptr [rbp - 0x37], bl
    *(uint8_t*)0x7fff001fedf9 = 0x0;

    // 0x18105d498: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d4b4: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v11600;

    // 0x18105d4fc: mov qword ptr [rbp - 0x4e8], r8
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v11696;

    // 0x18105d503: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d509: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d515: mov qword ptr [rbp - 0x4e0], rcx
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v11754;

    // 0x18105d549: mov qword ptr [rbp - 0x570], rdi
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v11818;

    // 0x18105d57c: mov byte ptr [rbp - 0x38], r8b
    *(uint8_t*)0x7fff001fedf8 = 0x0;

    // 0x18105d580: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d586: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d592: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v11949;

    // 0x18105d614: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d61a: mov dword ptr [rbp - 0x27c], edx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x18105d631: mov byte ptr [rbp - 0x32], r10b
    *(uint8_t*)0x7fff001fedfe = 0x0;

    // 0x18105d666: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d66c: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x1;
    *(uint32_t*)0x7fff001febb8 = 0x1;

    // 0x18105d676: mov byte ptr [rbp - 0x2f], dil
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x18105d6b2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d6b8: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint32_t*)0x7fff001febbc = 0x1;

    // 0x18105d6c1: mov byte ptr [rbp - 0x2e], al
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x18105d6ef: mov qword ptr [rbp - 0x528], rax
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v12365;

    // 0x18105d702: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v12403;

    // 0x18105d725: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d72a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d732: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v12489;

    // 0x18105d763: mov qword ptr [rbp - 0x558], r10
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v12569;

    // 0x18105d778: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d783: mov qword ptr [rbp - 0x5e8], rdx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v12621;

    // 0x18105d78f: mov dword ptr [rbp - 0x2f4], eax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x18105d795: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d7a0: mov dword ptr [rbp - 0x2f0], eax
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x18105d7a9: mov dword ptr [rbp - 0x2cc], eax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x18105d7f4: mov dword ptr [rbp - 0x2b0], eax
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x18105d7fa: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d800: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d80e: mov dword ptr [rbp - 0x2ac], edx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x18105d839: mov dword ptr [rbp - 0x2bc], eax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x18105d862: mov byte ptr [rbp - 0x35], al
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x18105d865: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d86b: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d879: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x18105d8a5: mov qword ptr [rbp - 0x588], rax
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v13087;

    // 0x18105d8c8: mov byte ptr [rbp - 0x3a], al
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x18105d8cb: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d8d1: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d8df: mov qword ptr [rbp - 0x3d8], rdx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v13200;

    // 0x18105d91a: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v13266;

    // 0x18105d948: mov byte ptr [rbp - 0x2a], al
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x18105d94b: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d951: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d95f: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v13388;

    // 0x18105d984: mov qword ptr [rbp - 0x578], rax
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v13432;

    // 0x18105d9a4: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105d9b4: mov byte ptr [rbp - 0x39], al
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x18105d9b7: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105d9cb: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13550;

    // 0x18105d9ec: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v13548;

    // 0x18105da26: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x18105da29: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105da2e: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105da3a: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v13723;

    // 0x18105dabc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dac2: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x1;
    *(uint32_t*)0x7fff001febc0 = 0x1;

    // 0x18105dad8: mov byte ptr [rbp - 0x2d], bl
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x18105db0c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105db12: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint32_t*)0x7fff001febc4 = 0x1;

    // 0x18105db33: mov qword ptr [rbp - 0x508], rdx
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v14024;

    // 0x18105db50: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105db59: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105db65: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x18105db75: mov qword ptr [rbp - 0x5d8], rbx
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v14152;

    // 0x18105dba0: mov qword ptr [rbp - 0x4b8], rax
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v14219;

    // 0x18105dbb9: mov dword ptr [rbp - 0x2dc], r13d
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x18105dbc0: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dbc5: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105dbd0: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x18105dbd9: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x18105dc08: mov qword ptr [rbp - 0x498], rdi
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v14382;

    // 0x18105dc32: mov byte ptr [rbp - 0x28], r12b
    *(uint8_t*)0x7fff001fee08 = 0x0;

    // 0x18105dc36: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dc3c: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105dc4e: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18105dc74: mov dword ptr [rbp - 0x2c0], ebx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x18105dc9d: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105dcac: mov byte ptr [rbp - 0x36], bl
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x18105dcaf: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dcbe: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18105dce4: mov qword ptr [rbp - 0x4b0], rdi
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v14762;

    // 0x18105dd0e: mov byte ptr [rbp - 0x30], r13b
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x18105dd12: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dd18: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105dd30: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v14895;

    // 0x18105dd8a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105dd97: mov qword ptr [rbp - 0x478], r12
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v15069;

    // 0x18105dd9e: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105ddb6: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v15112;

    // 0x18105ddce: mov qword ptr [rbp - 0x500], rsi
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v15147;

    // 0x18105ddee: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105ddfc: mov byte ptr [rbp - 0x34], al
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x18105ddff: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105de16: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v15262;

    // 0x18105de5d: mov qword ptr [rbp - 0x490], rsi
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v15373;

    // 0x18105de64: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105de6b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18105de85: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v15440;

    // 0x18105defa: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105df01: mov dword ptr [rbp - 0x260], edi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x1;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x18105df54: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105df5b: mov dword ptr [rbp - 0x25c], esi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint32_t*)0x7fff001febd4 = 0x1;

    // 0x18105df71: mov byte ptr [rbp - 0x2c], bl
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x18105dfa2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dfa9: mov dword ptr [rbp - 0x258], esi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x1;
    *(uint32_t*)0x7fff001febd8 = 0x1;

    // 0x18105dff4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18105dffa: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint32_t*)0x7fff001febdc = 0x1;

    // 0x18105e00d: mov byte ptr [rbp - 0x2b], al
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x18105e01b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v15912;

    // 0x18105e042: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v15961;

    // 0x18105e120: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x9d;
    *(uint8_t*)0x7fff001febfe = 0x16;
    *(uint8_t*)0x7fff001febfd = 0x5b;
    *(uint8_t*)0x7fff001febfc = 0x6a;
    *(uint8_t*)0x7fff001febfb = 0x96;
    *(uint8_t*)0x7fff001febfa = 0xcd;
    *(uint8_t*)0x7fff001febf9 = 0xc7;
    *(uint64_t*)0x7fff001febf8 = v16194;

    // 0x18105e17f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16296;

    // 0x18105e18e: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x6f;
    *(uint8_t*)0x7fff001febf6 = 0xbb;
    *(uint8_t*)0x7fff001febf5 = 0xed;
    *(uint8_t*)0x7fff001febf4 = 0xb7;
    *(uint8_t*)0x7fff001febf3 = 0xa9;
    *(uint8_t*)0x7fff001febf2 = 0x86;
    *(uint8_t*)0x7fff001febf1 = 0xaa;
    *(uint64_t*)0x7fff001febf0 = v16320;

    // 0x18105e1c6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t513;
    *(uint8_t*)0x7fff001fede6 = t514;
    *(uint8_t*)0x7fff001fede5 = t515;
    *(uint8_t*)0x7fff001fede4 = t516;
    *(uint8_t*)0x7fff001fede3 = t517;
    *(uint8_t*)0x7fff001fede2 = t518;
    *(uint8_t*)0x7fff001fede1 = t519;
    *(uint64_t*)0x7fff001fede0 = v16385;

    // 0x18105e210: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16472;

    // 0x18105e21b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v16490;

    // 0x18105e222: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t527;
    *(uint8_t*)0x7fff001fee2e = t528;
    *(uint8_t*)0x7fff001fee2d = t529;
    *(uint8_t*)0x7fff001fee2c = t530;
    *(uint8_t*)0x7fff001fee2b = t531;
    *(uint8_t*)0x7fff001fee2a = t532;
    *(uint8_t*)0x7fff001fee29 = t533;
    *(uint64_t*)0x7fff001fee28 = v16505;

    // 0x18105e235: cmp r14, rax
    *(bytes<0>*)<sym> = t534;

    // 0x18105e23b: mov ebx, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x18105e23d: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = t535;

    // 0x18105e27e: cmp rsi, rax
    *(bytes<0>*)<sym> = t536;

    // 0x18105e287: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16635;

    // 0x18105e2d2: cmp rsi, rax
    *(bytes<0>*)<sym> = t537;

    // 0x18105e2d8: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = t538;

    // 0x18105e366: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16809;

    // 0x18105e3a7: movzx ebx, bl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x18105e3be: mov qword ptr [rbp - 0x230], r14
    *(uint8_t*)0x7fff001fec07 = t541;
    *(uint8_t*)0x7fff001fec06 = t542;
    *(uint8_t*)0x7fff001fec05 = t543;
    *(uint8_t*)0x7fff001fec04 = t544;
    *(uint8_t*)0x7fff001fec03 = t545;
    *(uint8_t*)0x7fff001fec02 = t546;
    *(uint8_t*)0x7fff001fec01 = t547;
    *(uint64_t*)0x7fff001fec00 = v16997;

    // 0x18105e3dd: and ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t548;

    // 0x18105e3e0: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t549;
    *(uint8_t*)0x7fff001fed6e = t550;
    *(uint8_t*)0x7fff001fed6d = t551;
    *(uint8_t*)0x7fff001fed6c = t552;
    *(uint8_t*)0x7fff001fed6b = t553;
    *(uint8_t*)0x7fff001fed6a = t554;
    *(uint8_t*)0x7fff001fed69 = t555;
    *(uint64_t*)0x7fff001fed68 = v17050;

    // 0x18105e3ef: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t556;
    *(uint8_t*)0x7fff001fec96 = t557;
    *(uint8_t*)0x7fff001fec95 = t558;
    *(uint8_t*)0x7fff001fec94 = t559;
    *(uint8_t*)0x7fff001fec93 = t560;
    *(uint8_t*)0x7fff001fec92 = t561;
    *(uint8_t*)0x7fff001fec91 = t562;
    *(uint64_t*)0x7fff001fec90 = v17072;

    // 0x18105e566: mov r8d, r13d
    *(bytes<0>*)<sym> = t563;

    // 0x18105e6e5: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17865;

    // 0x18105e734: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v18010;

    // 0x18105e849: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v18341;

    // 0x18105ea76: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v18996;

    // 0x18105eb99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v19334;

    // 0x18105ecb9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v19672;

    // 0x18105ee14: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v20085;

    // 0x18105ef21: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x18105efdf: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v20625;

    // 0x18105f05d: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18105f17c: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x18105f3a5: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0xff;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xff;
    *(uint64_t*)0x7fff001fec48 = v21748;

    // 0x18105f4d4: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v22089;

    // 0x18105f557: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v22226;

    // 0x18105f56c: mov edx, dword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t535;

    // 0x18105f572: and edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t564;

    // 0x18105f579: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t565;

    // 0x18105f57c: and eax, edx
    *(bytes<0>*)<sym> = t566;

    // 0x18105f592: movzx eax, al
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x18105f5f6: and edx, 1
    *(bytes<0>*)<sym> = t569;

    // 0x18105f5f9: or r8d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x18105f636: or esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t571;

    // 0x18105f63c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v22476;

    // 0x18105f640: movzx edi, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x18105f674: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t581;
    *(uint8_t*)0x7fff001fedd6 = t582;
    *(uint8_t*)0x7fff001fedd5 = t583;
    *(uint8_t*)0x7fff001fedd4 = t584;
    *(uint8_t*)0x7fff001fedd3 = t576;
    *(uint8_t*)0x7fff001fedd2 = t577;
    *(uint8_t*)0x7fff001fedd1 = t578;
    *(uint64_t*)0x7fff001fedd0 = v22569;

    // 0x18105f685: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t585;
    *(uint8_t*)0x7fff001fed3e = t586;
    *(uint8_t*)0x7fff001fed3d = t587;
    *(uint8_t*)0x7fff001fed3c = t588;
    *(uint8_t*)0x7fff001fed3b = t589;
    *(uint8_t*)0x7fff001fed3a = t590;
    *(uint8_t*)0x7fff001fed39 = t591;
    *(uint64_t*)0x7fff001fed38 = v22603;

    // 0x18105f68f: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t592;
    *(uint8_t*)0x7fff001fec16 = t593;
    *(uint8_t*)0x7fff001fec15 = t594;
    *(uint8_t*)0x7fff001fec14 = t595;
    *(uint8_t*)0x7fff001fec13 = t596;
    *(uint8_t*)0x7fff001fec12 = t597;
    *(uint8_t*)0x7fff001fec11 = t598;
    *(uint64_t*)0x7fff001fec10 = v22622;

    // 0x18105f78b: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0xff;

    // 0x18105f802: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v22960;

    // 0x18105fb6c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v24072;

    // 0x18105fe9f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v25029;

    // 0x18105ffbe: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v25359;

    // 0x181060145: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0xff;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v25830;

    // 0x181060156: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint64_t*)0x7fff001fec38 = v25853;

    // 0x181060169: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v25888;

    // 0x181060173: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint64_t*)0x7fff001fec28 = v25909;

    // 0x181060862: cmp rdi, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18106087b: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181060912: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t599;
    *(uint8_t*)0x7fff001fec26 = t600;
    *(uint8_t*)0x7fff001fec25 = t601;
    *(uint8_t*)0x7fff001fec24 = t602;
    *(uint8_t*)0x7fff001fec23 = t603;
    *(uint8_t*)0x7fff001fec22 = t604;
    *(uint8_t*)0x7fff001fec21 = t605;
    *(uint64_t*)0x7fff001fec20 = v28142;

    // 0x18106091c: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t606;
    *(uint8_t*)0x7fff001fec1e = t607;
    *(uint8_t*)0x7fff001fec1d = t608;
    *(uint8_t*)0x7fff001fec1c = t609;
    *(uint8_t*)0x7fff001fec1b = t610;
    *(uint8_t*)0x7fff001fec1a = t611;
    *(uint8_t*)0x7fff001fec19 = t612;
    *(uint64_t*)0x7fff001fec18 = v28161;

    // 0x181060a49: and r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t613;

    // 0x181060a50: or r8d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t614;

    // 0x181060a5b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t615;
    *(uint8_t*)0x7fff001fede6 = t616;
    *(uint8_t*)0x7fff001fede5 = t617;
    *(uint8_t*)0x7fff001fede4 = t618;
    *(uint8_t*)0x7fff001fede3 = t619;
    *(uint8_t*)0x7fff001fede2 = t620;
    *(uint8_t*)0x7fff001fede1 = t621;
    *(uint64_t*)0x7fff001fede0 = v28529;

    // 0x1810613fa: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1ff;

    // 0x181061b76: mov edx, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x181061b78: and edx, 0xfbecfd15
    *(bytes<0>*)<sym> = t623;

    // 0x181061ba3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t624;
    *(uint8_t*)0x7fff001fee16 = t625;
    *(uint8_t*)0x7fff001fee15 = t626;
    *(uint8_t*)0x7fff001fee14 = t627;
    *(uint8_t*)0x7fff001fee13 = t628;
    *(uint8_t*)0x7fff001fee12 = t629;
    *(uint8_t*)0x7fff001fee11 = t630;
    *(uint64_t*)0x7fff001fee10 = v33733;

    // 0x181061bb3: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t631;
    *(uint8_t*)0x7fff001fee2e = t632;
    *(uint8_t*)0x7fff001fee2d = t633;
    *(uint8_t*)0x7fff001fee2c = t634;
    *(uint8_t*)0x7fff001fee2b = t635;
    *(uint8_t*)0x7fff001fee2a = t636;
    *(uint8_t*)0x7fff001fee29 = t637;
    *(uint64_t*)0x7fff001fee28 = v33759;

    // 0x181061bc5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t638;
    *(uint8_t*)0x7fff001fedd6 = t639;
    *(uint8_t*)0x7fff001fedd5 = t640;
    *(uint8_t*)0x7fff001fedd4 = t641;
    *(uint8_t*)0x7fff001fedd3 = t642;
    *(uint8_t*)0x7fff001fedd2 = t643;
    *(uint8_t*)0x7fff001fedd1 = t644;
    *(uint64_t*)0x7fff001fedd0 = v33776;

    // 0x181061bd7: and edx, 0x12271c04
    *(bytes<0>*)<sym> = t645;

    // 0x181061bdd: cmp r9, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x181061be9: or esi, edx
    *(bytes<0>*)<sym> = t647;

    // 0x181061beb: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint32_t*)0x7fff001fee18 = v33832;

    // 0x181061bee: cmp rcx, rax
    *(bytes<0>*)<sym> = t651;

    // 0x181061bf1: adc r11d, 0
    *(bytes<0>*)<sym> = t652;

    // 0x181061c2f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t653;
    *(uint8_t*)0x7fff001fedde = t654;
    *(uint8_t*)0x7fff001feddd = t655;
    *(uint8_t*)0x7fff001feddc = t656;
    *(uint8_t*)0x7fff001feddb = t657;
    *(uint8_t*)0x7fff001fedda = t658;
    *(uint8_t*)0x7fff001fedd9 = t659;
    *(uint64_t*)0x7fff001fedd8 = v33915;

    // 0x181061c5f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v33979;

    // 0x181061d12: sub r11d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t660;

    // 0x181061d16: add r11d, 0x29138e02
    *(bytes<0>*)<sym> = t661;

    // 0x181061d44: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v34256;

    // 0x181061d8d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t669;
    *(uint8_t*)0x7fff001fee1e = t670;
    *(uint8_t*)0x7fff001fee1d = t671;
    *(uint8_t*)0x7fff001fee1c = t672;
    *(uint8_t*)0x7fff001fee1b = t673;
    *(uint8_t*)0x7fff001fee1a = t674;
    *(uint8_t*)0x7fff001fee19 = t675;
    *(uint64_t*)0x7fff001fee18 = v34319;

    // 0x181061e2e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v34465;

    // 0x181061e57: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v34517;

    // 0x181061f80: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v34863;

    // 0x18106209e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v35214;

    // 0x181062fbf: mov ebx, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t446;

    // 0x181063079: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t683;
    *(uint8_t*)0x7fff001fecbe = t684;
    *(uint8_t*)0x7fff001fecbd = t685;
    *(uint8_t*)0x7fff001fecbc = t686;
    *(uint8_t*)0x7fff001fecbb = t687;
    *(uint8_t*)0x7fff001fecba = t688;
    *(uint8_t*)0x7fff001fecb9 = t689;
    *(uint64_t*)0x7fff001fecb8 = v39905;

    // 0x1810630c5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t690;
    *(uint8_t*)0x7fff001fed8e = t691;
    *(uint8_t*)0x7fff001fed8d = t692;
    *(uint8_t*)0x7fff001fed8c = t693;
    *(uint8_t*)0x7fff001fed8b = t694;
    *(uint8_t*)0x7fff001fed8a = t695;
    *(uint8_t*)0x7fff001fed89 = t696;
    *(uint64_t*)0x7fff001fed88 = v39981;

    // 0x18106311f: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t697;
    *(uint8_t*)0x7fff001fecf6 = t698;
    *(uint8_t*)0x7fff001fecf5 = t699;
    *(uint8_t*)0x7fff001fecf4 = t700;
    *(uint8_t*)0x7fff001fecf3 = t701;
    *(uint8_t*)0x7fff001fecf2 = t702;
    *(uint8_t*)0x7fff001fecf1 = t703;
    *(uint64_t*)0x7fff001fecf0 = v40077;

    // 0x181063137: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t704;
    *(uint8_t*)0x7fff001fecb6 = t705;
    *(uint8_t*)0x7fff001fecb5 = t706;
    *(uint8_t*)0x7fff001fecb4 = t707;
    *(uint8_t*)0x7fff001fecb3 = t708;
    *(uint8_t*)0x7fff001fecb2 = t709;
    *(uint8_t*)0x7fff001fecb1 = t710;
    *(uint64_t*)0x7fff001fecb0 = v40110;

    // 0x18106313e: movzx eax, bl
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x181063145: and edx, eax
    *(bytes<0>*)<sym> = t713;

    // 0x18106317c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t714;
    *(uint8_t*)0x7fff001fedb6 = t715;
    *(uint8_t*)0x7fff001fedb5 = t716;
    *(uint8_t*)0x7fff001fedb4 = t717;
    *(uint8_t*)0x7fff001fedb3 = t718;
    *(uint8_t*)0x7fff001fedb2 = t719;
    *(uint8_t*)0x7fff001fedb1 = t720;
    *(uint64_t*)0x7fff001fedb0 = v40145;

    // 0x18106319b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v40211;

    // 0x1810631a5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v40230;

    // 0x1810631b3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v40249;

    // 0x1810631d8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v40277;

    // 0x1810631e9: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v40305;

    // 0x1810631f0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v40324;

    // 0x1810631fa: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v40343;

    // 0x1810635a7: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v41436;

    // 0x1810636bd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v41759;

    // 0x1810639ed: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v42697;

    // 0x181063b0c: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v43027;

    // 0x181063c63: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v43430;

    // 0x181063c6f: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x181063d72: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x181063e28: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v43954;

    // 0x181063ea7: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x181063fc4: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x1810640d9: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v44770;

    // 0x18106430a: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v45384;

    // 0x18106435d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v45482;

    // 0x1810643ba: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v45583;

    // 0x181064405: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v45698;

    // 0x1810644df: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v45892;

    // 0x181064515: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v46079;

    // 0x18106451f: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v46098;

    // 0x1810645fa: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t721;
    *(uint8_t*)0x7fff001fed56 = t722;
    *(uint8_t*)0x7fff001fed55 = t723;
    *(uint8_t*)0x7fff001fed54 = t724;
    *(uint8_t*)0x7fff001fed53 = t725;
    *(uint8_t*)0x7fff001fed52 = t726;
    *(uint8_t*)0x7fff001fed51 = t727;
    *(uint64_t*)0x7fff001fed50 = v46347;

    // 0x18106464f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v46421;

    // 0x181064659: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v46440;

    // 0x18106467e: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v46469;

    // 0x18106468f: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v46497;

    // 0x181064699: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v46518;

    // 0x1810646a0: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v46537;

    // 0x1810650c7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v49636;

    // 0x1810657a3: cmp rdx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810657bc: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t728;
    *(uint8_t*)0x7fff001fee46 = t729;
    *(uint8_t*)0x7fff001fee45 = t730;
    *(uint8_t*)0x7fff001fee44 = t731;
    *(uint8_t*)0x7fff001fee43 = t732;
    *(uint8_t*)0x7fff001fee42 = t733;
    *(uint8_t*)0x7fff001fee41 = t734;
    *(uint64_t*)0x7fff001fee40 = v51799;

    // 0x1810657c6: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = t735;
    *(uint8_t*)0x7fff001fee5e = t736;
    *(uint8_t*)0x7fff001fee5d = t737;
    *(uint8_t*)0x7fff001fee5c = t738;
    *(uint8_t*)0x7fff001fee5b = t739;
    *(uint8_t*)0x7fff001fee5a = t740;
    *(uint8_t*)0x7fff001fee59 = t741;
    *(uint64_t*)0x7fff001fee58 = v51812;

    // 0x1810657d1: mov qword ptr [rbx + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = t742;
    *(uint8_t*)0x7fff001fee66 = t743;
    *(uint8_t*)0x7fff001fee65 = t744;
    *(uint8_t*)0x7fff001fee64 = t745;
    *(uint8_t*)0x7fff001fee63 = t746;
    *(uint8_t*)0x7fff001fee62 = t747;
    *(uint8_t*)0x7fff001fee61 = t748;
    *(uint64_t*)0x7fff001fee60 = v51825;

    // 0x1810657dc: mov qword ptr [rbx + 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t749;
    *(uint8_t*)0x7fff001fee6e = t750;
    *(uint8_t*)0x7fff001fee6d = t751;
    *(uint8_t*)0x7fff001fee6c = t752;
    *(uint8_t*)0x7fff001fee6b = t753;
    *(uint8_t*)0x7fff001fee6a = t754;
    *(uint8_t*)0x7fff001fee69 = t755;
    *(uint64_t*)0x7fff001fee68 = v51838;

    // 0x1810657ea: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t756;
    *(uint8_t*)0x7fff001fee76 = t757;
    *(uint8_t*)0x7fff001fee75 = t758;
    *(uint8_t*)0x7fff001fee74 = t759;
    *(uint8_t*)0x7fff001fee73 = t760;
    *(uint8_t*)0x7fff001fee72 = t761;
    *(uint8_t*)0x7fff001fee71 = t762;
    *(uint64_t*)0x7fff001fee70 = v51859;

    // 0x1810657ee: cmp rdx, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810657f8: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t763;
    *(uint8_t*)0x7fff001fee7e = t764;
    *(uint8_t*)0x7fff001fee7d = t765;
    *(uint8_t*)0x7fff001fee7c = t766;
    *(uint8_t*)0x7fff001fee7b = t767;
    *(uint8_t*)0x7fff001fee7a = t768;
    *(uint8_t*)0x7fff001fee79 = t769;
    *(uint64_t*)0x7fff001fee78 = v51888;

    // 0x181065885: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t770;
    *(uint8_t*)0x7fff001feebe = t771;
    *(uint8_t*)0x7fff001feebd = t772;
    *(uint8_t*)0x7fff001feebc = t773;
    *(uint8_t*)0x7fff001feebb = t774;
    *(uint8_t*)0x7fff001feeba = t775;
    *(uint8_t*)0x7fff001feeb9 = t776;
    *(uint64_t*)0x7fff001feeb8 = v52041;

    // 0x18106589b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v52066;

    // 0x1810658a6: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t777;
    *(uint8_t*)0x7fff001feec6 = t778;
    *(uint8_t*)0x7fff001feec5 = t779;
    *(uint8_t*)0x7fff001feec4 = t780;
    *(uint8_t*)0x7fff001feec3 = t781;
    *(uint8_t*)0x7fff001feec2 = t782;
    *(uint8_t*)0x7fff001feec1 = t783;
    *(uint64_t*)0x7fff001feec0 = v52085;

    // 0x1810658d9: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t784;
    *(uint8_t*)0x7fff001feee6 = t785;
    *(uint8_t*)0x7fff001feee5 = t786;
    *(uint8_t*)0x7fff001feee4 = t787;
    *(uint8_t*)0x7fff001feee3 = t788;
    *(uint8_t*)0x7fff001feee2 = t789;
    *(uint8_t*)0x7fff001feee1 = t790;
    *(uint64_t*)0x7fff001feee0 = v52146;

    // 0x18106593c: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t791;
    *(uint8_t*)0x7fff001fef0e = t792;
    *(uint8_t*)0x7fff001fef0d = t793;
    *(uint8_t*)0x7fff001fef0c = t794;
    *(uint8_t*)0x7fff001fef0b = t795;
    *(uint8_t*)0x7fff001fef0a = t796;
    *(uint8_t*)0x7fff001fef09 = t797;
    *(uint64_t*)0x7fff001fef08 = v52270;

    // 0x18106596c: mov qword ptr [r12 + 0x140], rdx
    *(uint64_t*)0x7fff001fef80 = v52341;

    // 0x18106597e: mov qword ptr [r12 + 0x148], rsi
    *(uint64_t*)0x7fff001fef88 = v52370;

    // 0x1810659ab: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t798;
    *(uint8_t*)0x7fff001fefb6 = t799;
    *(uint8_t*)0x7fff001fefb5 = t800;
    *(uint8_t*)0x7fff001fefb4 = t801;
    *(uint8_t*)0x7fff001fefb3 = t802;
    *(uint8_t*)0x7fff001fefb2 = t803;
    *(uint8_t*)0x7fff001fefb1 = t804;
    *(uint64_t*)0x7fff001fefb0 = v52441;

    // 0x1810659b3: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v52425;

    // 0x1810659bb: mov qword ptr [r12 + 0x188], r14
    *(uint64_t*)0x7fff001fefc8 = v52433;

    // 0x181065a6a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v52640;

    // 0x181065a86: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t812;
    *(uint8_t*)0x7fff001fefe6 = t813;
    *(uint8_t*)0x7fff001fefe5 = t814;
    *(uint8_t*)0x7fff001fefe4 = t815;
    *(uint8_t*)0x7fff001fefe3 = t816;
    *(uint8_t*)0x7fff001fefe2 = t817;
    *(uint8_t*)0x7fff001fefe1 = t818;
    *(uint64_t*)0x7fff001fefe0 = v52669;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t819;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    *(bytes<0>*)<sym> = t820;

    // 0x18039a6df: call 0x18004909a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x18039a6e4;

    // 0x18004909a: push r15
    *(uint8_t*)0x7fff001feff7 = t821;
    *(uint8_t*)0x7fff001feff6 = t822;
    *(uint8_t*)0x7fff001feff5 = t823;
    *(uint8_t*)0x7fff001feff4 = t824;
    *(uint8_t*)0x7fff001feff3 = t825;
    *(uint8_t*)0x7fff001feff2 = t826;
    *(uint8_t*)0x7fff001feff1 = t827;
    *(uint64_t*)0x7fff001feff0 = v52830;

    // 0x18004909c: push r14
    *(uint8_t*)0x7fff001fefef = t828;
    *(uint8_t*)0x7fff001fefee = t829;
    *(uint8_t*)0x7fff001fefed = t830;
    *(uint8_t*)0x7fff001fefec = t831;
    *(uint8_t*)0x7fff001fefeb = t832;
    *(uint8_t*)0x7fff001fefea = t833;
    *(uint8_t*)0x7fff001fefe9 = t834;
    *(uint64_t*)0x7fff001fefe8 = v52834;

    // 0x18004909e: push r13
    *(uint8_t*)0x7fff001fefe7 = t835;
    *(uint8_t*)0x7fff001fefe6 = t836;
    *(uint8_t*)0x7fff001fefe5 = t837;
    *(uint8_t*)0x7fff001fefe4 = t838;
    *(uint8_t*)0x7fff001fefe3 = t839;
    *(uint8_t*)0x7fff001fefe2 = t840;
    *(uint8_t*)0x7fff001fefe1 = t841;
    *(uint64_t*)0x7fff001fefe0 = v52854;

    // 0x1800490a0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v52844;

    // 0x1800490a2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t842;
    *(uint8_t*)0x7fff001fefd6 = t843;
    *(uint8_t*)0x7fff001fefd5 = t844;
    *(uint8_t*)0x7fff001fefd4 = t845;
    *(uint8_t*)0x7fff001fefd3 = t846;
    *(uint8_t*)0x7fff001fefd2 = t847;
    *(uint8_t*)0x7fff001fefd1 = t848;
    *(uint64_t*)0x7fff001fefd0 = v52850;

    // 0x1800490a3: push rdi
    *(uint8_t*)0x7fff001fefcf = t849;
    *(uint8_t*)0x7fff001fefce = t850;
    *(uint8_t*)0x7fff001fefcd = t851;
    *(uint8_t*)0x7fff001fefcc = t852;
    *(uint8_t*)0x7fff001fefcb = t853;
    *(uint8_t*)0x7fff001fefca = t854;
    *(uint8_t*)0x7fff001fefc9 = t855;
    *(uint64_t*)0x7fff001fefc8 = v52806;

    // 0x1800490a4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t856;
    *(uint8_t*)0x7fff001fefc6 = t857;
    *(uint8_t*)0x7fff001fefc5 = t858;
    *(uint8_t*)0x7fff001fefc4 = t859;
    *(uint8_t*)0x7fff001fefc3 = t860;
    *(uint8_t*)0x7fff001fefc2 = t861;
    *(uint8_t*)0x7fff001fefc1 = t862;
    *(uint64_t*)0x7fff001fefc0 = v52864;

    // 0x1800490a5: push rbx
    *(uint8_t*)0x7fff001fefbf = t863;
    *(uint8_t*)0x7fff001fefbe = t864;
    *(uint8_t*)0x7fff001fefbd = t865;
    *(uint8_t*)0x7fff001fefbc = t866;
    *(uint8_t*)0x7fff001fefbb = t867;
    *(uint8_t*)0x7fff001fefba = t868;
    *(uint8_t*)0x7fff001fefb9 = t869;
    *(uint64_t*)0x7fff001fefb8 = v52842;

    // 0x1800490ad: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fef5f = t870;
    *(uint8_t*)0x7fff001fef5e = t871;
    *(uint8_t*)0x7fff001fef5d = t872;
    *(uint8_t*)0x7fff001fef5c = t873;
    *(uint8_t*)0x7fff001fef5b = t874;
    *(uint8_t*)0x7fff001fef5a = t875;
    *(uint8_t*)0x7fff001fef59 = t876;
    *(uint64_t*)0x7fff001fef58 = v52824;

    // 0x180049102: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fef47 = t877;
    *(uint8_t*)0x7fff001fef46 = t878;
    *(uint8_t*)0x7fff001fef45 = t879;
    *(uint8_t*)0x7fff001fef44 = t880;
    *(uint8_t*)0x7fff001fef43 = t881;
    *(uint8_t*)0x7fff001fef42 = t882;
    *(uint8_t*)0x7fff001fef41 = t883;
    *(uint64_t*)0x7fff001fef40 = v53064;

    // 0x180049111: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fef37 = t884;
    *(uint8_t*)0x7fff001fef36 = t885;
    *(uint8_t*)0x7fff001fef35 = t886;
    *(uint8_t*)0x7fff001fef34 = t887;
    *(uint8_t*)0x7fff001fef33 = t888;
    *(uint8_t*)0x7fff001fef32 = t889;
    *(uint8_t*)0x7fff001fef31 = t890;
    *(uint64_t*)0x7fff001fef30 = v52836;

    // 0x180049116: mov qword ptr [r9 + 0x18], r8
    *(uint8_t*)0x7fff001ff07f = t891;
    *(uint8_t*)0x7fff001ff07e = t892;
    *(uint8_t*)0x7fff001ff07d = t893;
    *(uint8_t*)0x7fff001ff07c = t894;
    *(uint8_t*)0x7fff001ff07b = t895;
    *(uint8_t*)0x7fff001ff07a = t896;
    *(uint8_t*)0x7fff001ff079 = t897;
    *(uint64_t*)0x7fff001ff078 = v53093;

    // 0x18004911a: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fef57 = t898;
    *(uint8_t*)0x7fff001fef56 = t899;
    *(uint8_t*)0x7fff001fef55 = t900;
    *(uint8_t*)0x7fff001fef54 = t901;
    *(uint8_t*)0x7fff001fef53 = t902;
    *(uint8_t*)0x7fff001fef52 = t903;
    *(uint8_t*)0x7fff001fef51 = t904;
    *(uint64_t*)0x7fff001fef50 = v53001;

    // 0x18004911f: test r11, r11
    *(bytes<0>*)<sym> = v53001;

    // 0x18039a6ec: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x18039a6f1;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t905;
    *(uint8_t*)0x7fff001fee4e = t906;
    *(uint8_t*)0x7fff001fee4d = t907;
    *(uint8_t*)0x7fff001fee4c = t908;
    *(uint8_t*)0x7fff001fee4b = t909;
    *(uint8_t*)0x7fff001fee4a = t910;
    *(uint8_t*)0x7fff001fee49 = t911;
    *(uint64_t*)0x7fff001fee48 = v53158;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t912;
    *(uint8_t*)0x7fff001fee36 = t913;
    *(uint8_t*)0x7fff001fee35 = t914;
    *(uint8_t*)0x7fff001fee34 = t915;
    *(uint8_t*)0x7fff001fee33 = t916;
    *(uint8_t*)0x7fff001fee32 = t917;
    *(uint8_t*)0x7fff001fee31 = t918;
    *(uint64_t*)0x7fff001fee30 = v53142;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v53227;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = v51828;
    *(uint8_t*)0x7fff001fee66 = v51829;
    *(uint8_t*)0x7fff001fee65 = v51830;
    *(uint8_t*)0x7fff001fee64 = v51831;
    *(uint8_t*)0x7fff001fee63 = v51832;
    *(uint8_t*)0x7fff001fee62 = v51833;
    *(uint8_t*)0x7fff001fee61 = v51834;
    *(uint8_t*)0x7fff001fee5f = v51815;
    *(uint8_t*)0x7fff001fee5e = v51816;
    *(uint8_t*)0x7fff001fee5d = v51817;
    *(uint8_t*)0x7fff001fee5c = v51818;
    *(uint8_t*)0x7fff001fee5b = v51819;
    *(uint8_t*)0x7fff001fee5a = v51820;
    *(uint8_t*)0x7fff001fee59 = v51821;
    *(uint128_t*)0x7fff001fee58 = v52808;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = v51862;
    *(uint8_t*)0x7fff001fee76 = v51863;
    *(uint8_t*)0x7fff001fee75 = v51864;
    *(uint8_t*)0x7fff001fee74 = v51865;
    *(uint8_t*)0x7fff001fee73 = v51866;
    *(uint8_t*)0x7fff001fee72 = v51867;
    *(uint8_t*)0x7fff001fee71 = v51868;
    *(uint8_t*)0x7fff001fee6f = v51841;
    *(uint8_t*)0x7fff001fee6e = v51842;
    *(uint8_t*)0x7fff001fee6d = v51843;
    *(uint8_t*)0x7fff001fee6c = v51844;
    *(uint8_t*)0x7fff001fee6b = v51845;
    *(uint8_t*)0x7fff001fee6a = v51846;
    *(uint8_t*)0x7fff001fee69 = v51847;
    *(uint128_t*)0x7fff001fee68 = v52811;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t891;
    *(uint8_t*)0x7fff001fee7e = t892;
    *(uint8_t*)0x7fff001fee7d = t893;
    *(uint8_t*)0x7fff001fee7c = t894;
    *(uint8_t*)0x7fff001fee7b = t895;
    *(uint8_t*)0x7fff001fee7a = t896;
    *(uint8_t*)0x7fff001fee79 = t897;
    *(uint64_t*)0x7fff001fee78 = v53093;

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
    *(uint8_t*)0x7fff001fee2f = t919;
    *(uint8_t*)0x7fff001fee2e = t920;
    *(uint8_t*)0x7fff001fee2d = t921;
    *(uint8_t*)0x7fff001fee2c = t922;
    *(uint8_t*)0x7fff001fee2b = t923;
    *(uint8_t*)0x7fff001fee2a = t924;
    *(uint8_t*)0x7fff001fee29 = t925;
    *(uint64_t*)0x7fff001fee28 = v53241;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t926;
    *(uint8_t*)0x7fff001fee26 = t927;
    *(uint8_t*)0x7fff001fee25 = t928;
    *(uint8_t*)0x7fff001fee24 = t929;
    *(uint8_t*)0x7fff001fee23 = t930;
    *(uint8_t*)0x7fff001fee22 = t931;
    *(uint8_t*)0x7fff001fee21 = t932;
    *(uint64_t*)0x7fff001fee20 = v53152;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v53352;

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
    *(uint8_t*)0x7fff001feebf = t877;
    *(uint8_t*)0x7fff001feebe = t878;
    *(uint8_t*)0x7fff001feebd = t879;
    *(uint8_t*)0x7fff001feebc = t880;
    *(uint8_t*)0x7fff001feebb = t881;
    *(uint8_t*)0x7fff001feeba = t882;
    *(uint8_t*)0x7fff001feeb9 = t883;
    *(uint64_t*)0x7fff001feeb8 = v53064;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t933;
    *(uint8_t*)0x7fff001feec6 = t934;
    *(uint8_t*)0x7fff001feec5 = t935;
    *(uint8_t*)0x7fff001feec4 = t936;
    *(uint8_t*)0x7fff001feec3 = t937;
    *(uint8_t*)0x7fff001feec2 = t938;
    *(uint8_t*)0x7fff001feec1 = t939;
    *(uint64_t*)0x7fff001feec0 = v53049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t898;
    *(uint8_t*)0x7fff001feece = t899;
    *(uint8_t*)0x7fff001feecd = t900;
    *(uint8_t*)0x7fff001feecc = t901;
    *(uint8_t*)0x7fff001feecb = t902;
    *(uint8_t*)0x7fff001feeca = t903;
    *(uint8_t*)0x7fff001feec9 = t904;
    *(uint64_t*)0x7fff001feec8 = v53001;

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
    *(uint8_t*)0x7fff001feee7 = t940;
    *(uint8_t*)0x7fff001feee6 = t941;
    *(uint8_t*)0x7fff001feee5 = t942;
    *(uint8_t*)0x7fff001feee4 = t943;
    *(uint8_t*)0x7fff001feee3 = t944;
    *(uint8_t*)0x7fff001feee2 = t945;
    *(uint8_t*)0x7fff001feee1 = t946;
    *(uint64_t*)0x7fff001feee0 = v53173;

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
    *(uint8_t*)0x7fff001feeff = t947;
    *(uint8_t*)0x7fff001feefe = t948;
    *(uint8_t*)0x7fff001feefd = t949;
    *(uint8_t*)0x7fff001feefc = t950;
    *(uint8_t*)0x7fff001feefb = t951;
    *(uint8_t*)0x7fff001feefa = t952;
    *(uint8_t*)0x7fff001feef9 = t953;
    *(uint64_t*)0x7fff001feef8 = v53170;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t954;
    *(uint8_t*)0x7fff001fee36 = t955;
    *(uint8_t*)0x7fff001fee35 = t956;
    *(uint8_t*)0x7fff001fee34 = t957;
    *(uint8_t*)0x7fff001fee33 = t958;
    *(uint8_t*)0x7fff001fee32 = t959;
    *(uint8_t*)0x7fff001fee31 = t960;
    *(uint64_t*)0x7fff001fee30 = v53368;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v53516;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t884;
    *(uint8_t*)0x7fff001fef0e = t885;
    *(uint8_t*)0x7fff001fef0d = t886;
    *(uint8_t*)0x7fff001fef0c = t887;
    *(uint8_t*)0x7fff001fef0b = t888;
    *(uint8_t*)0x7fff001fef0a = t889;
    *(uint8_t*)0x7fff001fef09 = t890;
    *(uint64_t*)0x7fff001fef08 = v52836;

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
    *(uint8_t*)0x7fff001fef37 = t961;
    *(uint8_t*)0x7fff001fef36 = t962;
    *(uint8_t*)0x7fff001fef35 = t963;
    *(uint8_t*)0x7fff001fef34 = t964;
    *(uint8_t*)0x7fff001fef33 = t965;
    *(uint8_t*)0x7fff001fef32 = t966;
    *(uint8_t*)0x7fff001fef31 = t967;
    *(uint64_t*)0x7fff001fef30 = v53365;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v53164;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t968;
    *(uint8_t*)0x7fff001fef66 = t969;
    *(uint8_t*)0x7fff001fef65 = t970;
    *(uint8_t*)0x7fff001fef64 = t971;
    *(uint8_t*)0x7fff001fef63 = t972;
    *(uint8_t*)0x7fff001fef62 = t973;
    *(uint8_t*)0x7fff001fef61 = t974;
    *(uint64_t*)0x7fff001fef60 = v53161;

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
    *(uint8_t*)0x7fff001fef7f = t975;
    *(uint8_t*)0x7fff001fef7e = t976;
    *(uint8_t*)0x7fff001fef7d = t977;
    *(uint8_t*)0x7fff001fef7c = t978;
    *(uint8_t*)0x7fff001fef7b = t979;
    *(uint8_t*)0x7fff001fef7a = t980;
    *(uint8_t*)0x7fff001fef79 = t981;
    *(uint64_t*)0x7fff001fef78 = v53167;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = t982;
    *(uint8_t*)0x7fff001fefb6 = t983;
    *(uint8_t*)0x7fff001fefb5 = t984;
    *(uint8_t*)0x7fff001fefb4 = t985;
    *(uint8_t*)0x7fff001fefb3 = t986;
    *(uint8_t*)0x7fff001fefb2 = t987;
    *(uint8_t*)0x7fff001fefb1 = t988;
    *(uint64_t*)0x7fff001fefb0 = v53529;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t989;
    *(uint8_t*)0x7fff001fefbe = t990;
    *(uint8_t*)0x7fff001fefbd = t991;
    *(uint8_t*)0x7fff001fefbc = t992;
    *(uint8_t*)0x7fff001fefbb = t993;
    *(uint8_t*)0x7fff001fefba = t994;
    *(uint8_t*)0x7fff001fefb9 = t995;
    *(uint64_t*)0x7fff001fefb8 = v53155;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t996;
    *(uint8_t*)0x7fff001fefd6 = t997;
    *(uint8_t*)0x7fff001fefd5 = t998;
    *(uint8_t*)0x7fff001fefd4 = t999;
    *(uint8_t*)0x7fff001fefd3 = t1000;
    *(uint8_t*)0x7fff001fefd2 = t1001;
    *(uint8_t*)0x7fff001fefd1 = t1002;
    *(uint64_t*)0x7fff001fefd0 = v53007;

    // 0x18039a6fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v53795;

    // 0x1813e17fa: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0x61;
    *(uint8_t*)0x7fff001fee45 = 0x82;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x87;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0x2a;
    *(uint64_t*)0x7fff001fee40 = v53828;
```
