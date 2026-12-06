# Devirtualized pseudocode — chain driver_14048fd0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048fd0c` |
| seed | `0xf874cc5a86ae151d` |
| insns_emulated | `4000` |
| expected_insns | `1654` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa65dd45a3d3d49ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1595 |
| raw mem_writes | 6026 |
| stmts after lifting | 3227 |
| constant-only writes before fold | 1839 |
| constant-only writes after fold  | 1839 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1268 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.60 |

## Final register state (meta.final_regs)

```
   rax = 0xa65dd45a3d3d3834
   rcx = 0x0
   rdx = 0x2fde03e1c8d0f82a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa65dd45a3d3d49b0
```

## CSE common sub-expressions

```
    t1 = (v3510 ^ v3508)
    t2 = (v3514 * v3508)
    t3 = (v3525 >> 0x3c)
    t4 = (v3553 >> 0x20)
    t5 = zext<?>(v3564)
    t6 = (v3557 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
    t7 = (v3567 ^ v3521)
    t8 = (v3584 * v3508)
    t9 = (v3597 ^ v3595)
   t10 = (v3599 * v3595)
   t11 = (v3610 >> 0x3c)
   t12 = (v3619 >> 0x20)
   t13 = zext<?>(v3630)
   t14 = (v3623 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
   t15 = (v3633 ^ v3606)
   t16 = (v3640 * v3595)
   t17 = (v3647 ^ v3591)
   t18 = (v3658 + v3651)
   t19 = (v3670 ^ v3668)
   t20 = (v3674 * v3668)
   t21 = (v3685 >> 0x3c)
   t22 = (v3694 >> 0x20)
   t23 = zext<?>(v3705)
   t24 = (v3698 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t25 = (v3708 ^ v3681)
   t26 = (v3715 * v3668)
   t27 = (v3722 ^ v3591)
   t28 = (v3733 ^ v3726)
   t29 = (v3744 ^ v3742)
   t30 = (v3759 * v3742)
   t31 = (v3770 >> 0x3c)
   t32 = (v3779 >> 0x20)
   t33 = zext<?>(v3790)
   t34 = (v3783 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t35 = (v3793 ^ v3766)
   t36 = (v3800 * v3742)
   t37 = (v3807 ^ v3591)
   t38 = (v3818 ^ v3811)
   t39 = (v3820 | v3735)
   t40 = concat(0x0, ((v3862 == 1) ? 0x1 : 0x0))
   t41 = (v3868 ^ v3866)
   t42 = (v3870 * v3866)
   t43 = (v3881 >> 0x3c)
   t44 = (v3890 >> 0x20)
   t45 = zext<?>(v3901)
   t46 = (v3894 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t47 = (v3904 ^ v3877)
   t48 = (v3911 * v3866)
   t49 = (v3918 ^ v3591)
   t50 = concat(0x0, ((v3937 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3943)
   t52 = (v3660 * v3944)
   t53 = (v4229 - v4201)
   t54 = (v4484 - v4476)
   t55 = (v4494 + v4486)
   t56 = (v4745 - v4516)
   t57 = (v5072 - v4516)
   t58 = (v5105 + v5097)
   t59 = (v5369 - v5361)
   t60 = (v5774 - v4516)
   t61 = (v5808 + v5800)
   t62 = (v5361 + v4838)
   t63 = (v5834 + v5826)
   t64 = (v5963 * v3944)
   t65 = (v5969 + v5965)
   t66 = (v5991 + v5983)
   t67 = (v6024 + v6016)
   t68 = (v6057 + v6049)
   t69 = (v6157 * v6159)
   t70 = (v6159 - v6149)
   t71 = (v6165 + v6173)
   t72 = (v6161 - v6149)
   t73 = (v6221 - v6217)
   t74 = (v6229 + v6173)
   t75 = (v6175 - v6217)
   t76 = (v6217 + v6149)
   t77 = (v6283 + v6275)
   t78 = (v6336 * v6338)
   t79 = (v6338 - v6344)
   t80 = (v6340 - v6344)
   t81 = (v6358 - v6354)
   t82 = (v6346 - v6354)
   t83 = (v6354 + v6344)
   t84 = (v6544 * v6546)
   t85 = (v6546 - v6552)
   t86 = (v6554 + v6562)
   t87 = (v6548 - v6581)
   t88 = (v6585 - v6552)
   t89 = (v6593 + v6562)
   t90 = (v6581 + v6552)
   t91 = (v6647 + v6639)
   t92 = (v6833 - v6835)
   t93 = (v6837 - v6845)
   t94 = (v6857 + v6855)
   t95 = (v6881 + v6867)
   t96 = (v7027 * v3944)
   t97 = (v7043 + v7035)
   t98 = (v7065 + v7057)
   t99 = (v7127 + v7119)
  t100 = (v7129 + (v4905 + v5848))
  t101 = (v9121 ^ v9117)
  t102 = (v9123 * v9117)
  t103 = (v9134 >> 0x3c)
  t104 = (v9162 >> 0x20)
  t105 = zext<?>(v9173)
  t106 = (v9166 >> (zext<64>(extract<7:0>(v9136)) & 0x3f))
  t107 = (v9176 ^ v9130)
  t108 = (v9183 * v9117)
  t109 = (v9196 ^ v9194)
  t110 = (v9200 * v9194)
  t111 = (v9211 >> 0x3c)
  t112 = (v9220 >> 0x20)
  t113 = zext<?>(v9231)
  t114 = (v9224 >> (zext<64>(extract<7:0>(v9213)) & 0x3f))
  t115 = (v9234 ^ v9207)
  t116 = (v9241 * v9194)
  t117 = (v9190 ^ v9248)
  t118 = (v9259 ^ v9252)
  t119 = (v9270 ^ v9268)
  t120 = (v9272 * v9268)
  t121 = (v9283 >> 0x3c)
  t122 = (v9292 >> 0x20)
  t123 = zext<?>(v9303)
  t124 = (v9296 >> (zext<64>(extract<7:0>(v9285)) & 0x3f))
  t125 = (v9306 ^ v9279)
  t126 = (v9313 * v9268)
  t127 = (v9320 ^ v9248)
  t128 = (v9331 ^ v9324)
  t129 = (v9333 | v9261)
  t130 = concat(0x0, ((v9396 == 1) ? 0x1 : 0x0))
  t131 = (v9413 ^ v9400)
  t132 = (v9415 * v9400)
  t133 = (v9426 >> 0x3c)
  t134 = (v9435 >> 0x20)
  t135 = zext<?>(v9446)
  t136 = (v9439 >> (zext<64>(extract<7:0>(v9428)) & 0x3f))
  t137 = concat(0x0, (((v9396 == 1) ? 0x1 : 0x0) & 0x1))
  t138 = (v9449 ^ v9422)
  t139 = (v9463 * v9400)
  t140 = (v9470 ^ v9248)
  t141 = concat(0x0, ((v9496 == 1) ? 0x1 : 0x0))
  t142 = (v9504 ^ v9502)
  t143 = (v9506 * v9502)
  t144 = (v9517 >> 0x3c)
  t145 = (v9526 >> 0x20)
  t146 = zext<?>(v9537)
  t147 = (v9530 >> (zext<64>(extract<7:0>(v9519)) & 0x3f))
  t148 = zext<?>(v9548)
  t149 = zext<?>(v9551)
  t150 = (v9540 ^ v9513)
  t151 = (v9570 * v9502)
  t152 = (v9577 ^ v9248)
  t153 = (v9581 - v9115)
  t154 = (v9601 - v9378)
  t155 = (v9621 ^ v9617)
  t156 = (v9623 * v9617)
  t157 = (v9634 >> 0x3c)
  t158 = (v9660 >> 0x2c)
  t159 = zext<?>(v9671)
  t160 = (v9664 >> (zext<64>(extract<7:0>(v9636)) & 0x3f))
  t161 = (v9681 + v9609)
  t162 = (v9674 ^ v9630)
  t163 = (v9691 * v9617)
  t164 = (v9702 ^ v9704)
  t165 = (v9706 * v9704)
  t166 = (v9717 >> 0x3c)
  t167 = (v9726 >> 0x2c)
  t168 = zext<?>(v9737)
  t169 = (v9730 >> (zext<64>(extract<7:0>(v9719)) & 0x3f))
  t170 = (v9740 ^ v9713)
  t171 = (v9747 * v9704)
  t172 = (v9698 ^ v9754)
  t173 = (v9765 ^ v9758)
  t174 = (v9774 ^ v9776)
  t175 = (v9778 * v9776)
  t176 = (v9789 >> 0x3c)
  t177 = (v9798 >> 0x2c)
  t178 = zext<?>(v9809)
  t179 = (v9802 >> (zext<64>(extract<7:0>(v9791)) & 0x3f))
  t180 = (v9812 ^ v9785)
  t181 = (v9819 * v9776)
  t182 = (v9826 ^ v9754)
  t183 = (v9837 ^ v9830)
  t184 = (v9846 * v9552)
  t185 = (v9848 + v9874)
  t186 = (v9876 + v9588)
  t187 = (v9892 - v9884)
  t188 = (v9839 | v9767)
  t189 = concat(extract<63:8>(v9552), ((v9924 == 1) ? 0x1 : 0x0))
  t190 = (v9936 ^ v9938)
  t191 = (v9940 * v9938)
  t192 = (v9951 >> 0x3c)
  t193 = (v9960 >> 0x2c)
  t194 = zext<?>(v9971)
  t195 = (v9964 >> (zext<64>(extract<7:0>(v9953)) & 0x3f))
  t196 = concat(extract<63:8>(v9552), 0x0)
  t197 = (v9974 ^ v9947)
  t198 = (v10005 * v9938)
  t199 = (v10012 ^ v9754)
  t200 = concat(0x0, ((v10038 == 1) ? 0x1 : 0x0))
  t201 = (v10044 ^ v10046)
  t202 = (v10048 * v10046)
  t203 = (v10059 >> 0x3c)
  t204 = (v10068 >> 0x2c)
  t205 = zext<?>(v10079)
  t206 = (v10072 >> (zext<64>(extract<7:0>(v10061)) & 0x3f))
  t207 = (v10082 ^ v10055)
  t208 = (v10098 * v10046)
  t209 = (v10105 ^ v9754)
  t210 = (v10109 - v9115)
  t211 = (v10116 - v9374)
  t212 = (v10124 - v9848)
  t213 = (v10148 + v10140)
  t214 = (v9884 + v8427)
  t215 = (v10174 + v10166)
  t216 = (v10211 - v10209)
  t217 = (v10238 - v10209)
  t218 = (v10240 - v10234)
  t219 = (v10258 + v10234)
  t220 = (v10209 + v10262)
  t221 = -(v10262)
  t222 = (v10296 * v10289)
  t223 = (v10304 + v10278)
  t224 = zext<?>(v10318)
  t225 = (v10321 * v10319)
  t226 = (v10319 - v10327)
  t227 = (v10323 - v10327)
  t228 = (v10341 - v10337)
  t229 = (v10327 + v10361)
  t230 = (v10377 | v10256)
  t231 = -(v10361)
  t232 = (v10386 * v10379)
  t233 = (v10394 + v10369)
  t234 = (v10417 - v10410)
  t235 = (v10427 + v10419)
  t236 = concat(extract<63:8>(v10398), 0x1)
  t237 = concat(extract<63:8>(v10398), 0x0)
  t238 = (v10519 * v10429)
  t239 = (v10532 + v10526)
  t240 = (v10617 * v10379)
  t241 = (v10625 + v10609)
  t242 = (v10650 - v10648)
  t243 = -(v10648)
  t244 = (v10664 - v10660)
  t245 = (v10682 + v10660)
  t246 = (v10648 + v10686)
  t247 = -(v10686)
  t248 = (v10702 * v10289)
  t249 = (v10710 + v10694)
  t250 = (v10771 + v10763)
  t251 = (v10876 * v9552)
  t252 = (v10866 - v10884)
  t253 = (v10896 + v10888)
  t254 = (v10910 + v10814)
  t255 = (v10954 + v10884)
  t256 = (v10986 + v10978)
  t257 = (v10988 + v10201)
  t258 = (v11088 * v11182)
  t259 = (v11188 >> 0x20)
  t260 = (v11197 >> 0x3c)
  t261 = (v11190 >> (zext<64>(extract<7:0>(v11199)) & 0x3f))
  t262 = (v11206 ^ v11184)
  t263 = (v11213 * v11182)
  t264 = (v11220 ^ v11178)
  t265 = zext<?>(v11233)
  t266 = concat(extract<63:8>(v11240), ((v11253 == 1) ? 0x1 : 0x0))
  t267 = concat(extract<63:8>(v11199), 0x1)
  t268 = concat(extract<63:8>(v11199), (0x1 | ((v11253 == 1) ? 0x1 : 0x0)))
  t269 = zext<?>(v11281)
  t270 = (0xd0 + v11180)
  t271 = (v11298 * v11224)
  t272 = (v11178 ^ v11304)
  t273 = (v11306 ^ v11300)
  t274 = (v11322 & v11320)
  t275 = (v11296 >> 0x14)
  t276 = (v11338 * v11224)
  t277 = (v11344 - v11340)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<31:0>(v3527)
  t363 = extract<31:0>(v3612)
  t364 = extract<31:0>(v3687)
  t365 = extract<63:56>(v3672)
  t366 = extract<55:48>(v3672)
  t367 = extract<47:40>(v3672)
  t368 = extract<39:32>(v3672)
  t369 = extract<31:24>(v3672)
  t370 = extract<23:16>(v3672)
  t371 = extract<15:8>(v3672)
  t372 = extract<31:0>(v3772)
  t373 = extract<31:0>(v3883)
  t374 = (v3922 - v3929)
  t375 = (extract<31:0>(v3941) & extract<31:0>(v3864))
  t376 = extract<63:56>(v3944)
  t377 = extract<55:48>(v3944)
  t378 = extract<47:40>(v3944)
  t379 = extract<39:32>(v3944)
  t380 = extract<31:24>(v3943)
  t381 = extract<23:16>(v3943)
  t382 = extract<15:8>(v3943)
  t383 = extract<63:56>(v4851)
  t384 = extract<55:48>(v4851)
  t385 = extract<47:40>(v4851)
  t386 = extract<39:32>(v4851)
  t387 = extract<31:24>(v4851)
  t388 = extract<23:16>(v4851)
  t389 = extract<15:8>(v4851)
  t390 = extract<63:56>(v4864)
  t391 = extract<55:48>(v4864)
  t392 = extract<47:40>(v4864)
  t393 = extract<39:32>(v4864)
  t394 = extract<31:24>(v4864)
  t395 = extract<23:16>(v4864)
  t396 = extract<15:8>(v4864)
  t397 = extract<63:56>(v4879)
  t398 = extract<55:48>(v4879)
  t399 = extract<47:40>(v4879)
  t400 = extract<39:32>(v4879)
  t401 = extract<31:24>(v4879)
  t402 = extract<23:16>(v4879)
  t403 = extract<15:8>(v4879)
  t404 = extract<63:56>(v4892)
  t405 = extract<55:48>(v4892)
  t406 = extract<47:40>(v4892)
  t407 = extract<39:32>(v4892)
  t408 = extract<31:24>(v4892)
  t409 = extract<23:16>(v4892)
  t410 = extract<15:8>(v4892)
  t411 = extract<63:56>(v4516)
  t412 = extract<55:48>(v4516)
  t413 = extract<47:40>(v4516)
  t414 = extract<39:32>(v4516)
  t415 = extract<31:24>(v4516)
  t416 = extract<23:16>(v4516)
  t417 = extract<15:8>(v4516)
  t418 = extract<63:56>((v4905 + v5848))
  t419 = extract<55:48>((v4905 + v5848))
  t420 = extract<47:40>((v4905 + v5848))
  t421 = extract<39:32>((v4905 + v5848))
  t422 = extract<31:24>((v4905 + v5848))
  t423 = extract<23:16>((v4905 + v5848))
  t424 = extract<15:8>((v4905 + v5848))
  t425 = (v4905 + v5848)
  t426 = extract<63:56>(v5848)
  t427 = extract<55:48>(v5848)
  t428 = extract<47:40>(v5848)
  t429 = extract<39:32>(v5848)
  t430 = extract<31:24>(v5848)
  t431 = extract<23:16>(v5848)
  t432 = extract<15:8>(v5848)
  t433 = extract<63:56>(v6299)
  t434 = extract<55:48>(v6299)
  t435 = extract<47:40>(v6299)
  t436 = extract<39:32>(v6299)
  t437 = extract<31:24>(v6299)
  t438 = extract<23:16>(v6299)
  t439 = extract<15:8>(v6299)
  t440 = extract<63:56>(v6414)
  t441 = extract<55:48>(v6414)
  t442 = extract<47:40>(v6414)
  t443 = extract<39:32>(v6414)
  t444 = extract<31:24>(v6414)
  t445 = extract<23:16>(v6414)
  t446 = extract<15:8>(v6414)
  t447 = extract<63:56>(v6501)
  t448 = extract<55:48>(v6501)
  t449 = extract<47:40>(v6501)
  t450 = extract<39:32>(v6501)
  t451 = extract<31:24>(v6501)
  t452 = extract<23:16>(v6501)
  t453 = extract<15:8>(v6501)
  t454 = extract<63:56>(v6663)
  t455 = extract<55:48>(v6663)
  t456 = extract<47:40>(v6663)
  t457 = extract<39:32>(v6663)
  t458 = extract<31:24>(v6663)
  t459 = extract<23:16>(v6663)
  t460 = extract<15:8>(v6663)
  t461 = extract<63:56>(v6889)
  t462 = extract<55:48>(v6889)
  t463 = extract<47:40>(v6889)
  t464 = extract<39:32>(v6889)
  t465 = extract<31:24>(v6889)
  t466 = extract<23:16>(v6889)
  t467 = extract<15:8>(v6889)
  t468 = extract<63:56>(v7153)
  t469 = extract<55:48>(v7153)
  t470 = extract<47:40>(v7153)
  t471 = extract<39:32>(v7153)
  t472 = extract<31:24>(v7153)
  t473 = extract<23:16>(v7153)
  t474 = extract<15:8>(v7153)
  t475 = extract<63:56>(v8427)
  t476 = extract<55:48>(v8427)
  t477 = extract<47:40>(v8427)
  t478 = extract<39:32>(v8427)
  t479 = extract<31:24>(v8427)
  t480 = extract<23:16>(v8427)
  t481 = extract<15:8>(v8427)
  t482 = extract<63:56>(v8440)
  t483 = extract<55:48>(v8440)
  t484 = extract<47:40>(v8440)
  t485 = extract<39:32>(v8440)
  t486 = extract<31:24>(v8440)
  t487 = extract<23:16>(v8440)
  t488 = extract<15:8>(v8440)
  t489 = extract<63:56>(v8455)
  t490 = extract<55:48>(v8455)
  t491 = extract<47:40>(v8455)
  t492 = extract<39:32>(v8455)
  t493 = extract<31:24>(v8455)
  t494 = extract<23:16>(v8455)
  t495 = extract<15:8>(v8455)
  t496 = extract<63:56>(v8468)
  t497 = extract<55:48>(v8468)
  t498 = extract<47:40>(v8468)
  t499 = extract<39:32>(v8468)
  t500 = extract<31:24>(v8468)
  t501 = extract<23:16>(v8468)
  t502 = extract<15:8>(v8468)
  t503 = extract<63:56>(v8481)
  t504 = extract<55:48>(v8481)
  t505 = extract<47:40>(v8481)
  t506 = extract<39:32>(v8481)
  t507 = extract<31:24>(v8481)
  t508 = extract<23:16>(v8481)
  t509 = extract<15:8>(v8481)
  t510 = extract<63:56>(v8494)
  t511 = extract<55:48>(v8494)
  t512 = extract<47:40>(v8494)
  t513 = extract<39:32>(v8494)
  t514 = extract<31:24>(v8494)
  t515 = extract<23:16>(v8494)
  t516 = extract<15:8>(v8494)
  t517 = extract<63:56>(v8507)
  t518 = extract<55:48>(v8507)
  t519 = extract<47:40>(v8507)
  t520 = extract<39:32>(v8507)
  t521 = extract<31:24>(v8507)
  t522 = extract<23:16>(v8507)
  t523 = extract<15:8>(v8507)
  t524 = extract<63:56>(v8520)
  t525 = extract<55:48>(v8520)
  t526 = extract<47:40>(v8520)
  t527 = extract<39:32>(v8520)
  t528 = extract<31:24>(v8520)
  t529 = extract<23:16>(v8520)
  t530 = extract<15:8>(v8520)
  t531 = extract<31:0>(v9136)
  t532 = extract<31:0>(v9213)
  t533 = extract<31:0>(v9285)
  t534 = extract<63:56>(v9198)
  t535 = extract<55:48>(v9198)
  t536 = extract<47:40>(v9198)
  t537 = extract<39:32>(v9198)
  t538 = extract<31:24>(v9198)
  t539 = extract<23:16>(v9198)
  t540 = extract<15:8>(v9198)
  t541 = extract<31:0>(v9428)
  t542 = (v9474 - v9481)
  t543 = extract<31:0>(v9519)
  t544 = (((v9396 == 1) ? 0x1 : 0x0) & 0x1)
  t545 = zext<?>(v9547)
  t546 = (extract<31:0>(v9500) & v9548)
  t547 = extract<63:56>(v9552)
  t548 = extract<55:48>(v9552)
  t549 = extract<47:40>(v9552)
  t550 = extract<39:32>(v9552)
  t551 = extract<31:24>(v9551)
  t552 = extract<23:16>(v9551)
  t553 = extract<15:8>(v9551)
  t554 = extract<31:0>(v9636)
  t555 = extract<31:0>(v9719)
  t556 = extract<31:0>(v9791)
  t557 = extract<63:56>(v9848)
  t558 = extract<55:48>(v9848)
  t559 = extract<47:40>(v9848)
  t560 = extract<39:32>(v9848)
  t561 = extract<31:24>(v9848)
  t562 = extract<23:16>(v9848)
  t563 = extract<15:8>(v9848)
  t564 = extract<31:0>(v9953)
  t565 = (v10016 - v10023)
  t566 = extract<31:0>(v10061)
  t567 = extract<31:0>(v8455)
  t568 = extract<63:56>(v10201)
  t569 = extract<55:48>(v10201)
  t570 = extract<47:40>(v10201)
  t571 = extract<39:32>(v10201)
  t572 = extract<31:24>(v10201)
  t573 = extract<23:16>(v10201)
  t574 = extract<15:8>(v10201)
  t575 = extract<63:56>(v10316)
  t576 = extract<55:48>(v10316)
  t577 = extract<47:40>(v10316)
  t578 = extract<39:32>(v10316)
  t579 = extract<31:24>(v10316)
  t580 = extract<23:16>(v10316)
  t581 = extract<15:8>(v10316)
  t582 = extract<63:56>(v10398)
  t583 = extract<55:48>(v10398)
  t584 = extract<47:40>(v10398)
  t585 = extract<39:32>(v10398)
  t586 = extract<31:24>(v10398)
  t587 = extract<23:16>(v10398)
  t588 = extract<15:8>(v10398)
  t589 = extract<63:56>(v10540)
  t590 = extract<55:48>(v10540)
  t591 = extract<47:40>(v10540)
  t592 = extract<39:32>(v10540)
  t593 = extract<31:24>(v10540)
  t594 = extract<23:16>(v10540)
  t595 = extract<15:8>(v10540)
  t596 = extract<63:56>(v10629)
  t597 = extract<55:48>(v10629)
  t598 = extract<47:40>(v10629)
  t599 = extract<39:32>(v10629)
  t600 = extract<31:24>(v10629)
  t601 = extract<23:16>(v10629)
  t602 = extract<15:8>(v10629)
  t603 = extract<63:56>(v10714)
  t604 = extract<55:48>(v10714)
  t605 = extract<47:40>(v10714)
  t606 = extract<39:32>(v10714)
  t607 = extract<31:24>(v10714)
  t608 = extract<23:16>(v10714)
  t609 = extract<15:8>(v10714)
  t610 = extract<63:56>(v10781)
  t611 = extract<55:48>(v10781)
  t612 = extract<47:40>(v10781)
  t613 = extract<39:32>(v10781)
  t614 = extract<31:24>(v10781)
  t615 = extract<23:16>(v10781)
  t616 = extract<15:8>(v10781)
  t617 = extract<63:56>(v11068)
  t618 = extract<55:48>(v11068)
  t619 = extract<47:40>(v11068)
  t620 = extract<39:32>(v11068)
  t621 = extract<31:24>(v11068)
  t622 = extract<23:16>(v11068)
  t623 = extract<15:8>(v11068)
  t624 = extract<63:56>(v11044)
  t625 = extract<55:48>(v11044)
  t626 = extract<47:40>(v11044)
  t627 = extract<39:32>(v11044)
  t628 = extract<31:24>(v11044)
  t629 = extract<23:16>(v11044)
  t630 = extract<15:8>(v11044)
  t631 = extract<63:56>(v11052)
  t632 = extract<55:48>(v11052)
  t633 = extract<47:40>(v11052)
  t634 = extract<39:32>(v11052)
  t635 = extract<31:24>(v11052)
  t636 = extract<23:16>(v11052)
  t637 = extract<15:8>(v11052)
  t638 = extract<63:56>(v11084)
  t639 = extract<55:48>(v11084)
  t640 = extract<47:40>(v11084)
  t641 = extract<39:32>(v11084)
  t642 = extract<31:24>(v11084)
  t643 = extract<23:16>(v11084)
  t644 = extract<15:8>(v11084)
  t645 = extract<63:56>(v11082)
  t646 = extract<55:48>(v11082)
  t647 = extract<47:40>(v11082)
  t648 = extract<39:32>(v11082)
  t649 = extract<31:24>(v11082)
  t650 = extract<23:16>(v11082)
  t651 = extract<15:8>(v11082)
  t652 = (extract<31:0>(v11224) * 0xfded863c)
  t653 = (v11233 - 0x51a32d5d)
  t654 = (v11233 ^ 0x51a32d5d)
  t655 = extract<31:24>(v11281)
  t656 = extract<23:16>(v11281)
  t657 = extract<15:8>(v11281)
  t658 = extract<7:0>(v11281)
  t659 = extract<7:0>(v11346)
  t660 = (0x2 * extract<7:0>(v11346))
  t661 = (0x3 * extract<7:0>(v11346))
  t662 = (0x4 * extract<7:0>(v11346))
  t663 = (0x5 * extract<7:0>(v11346))
  t664 = (0x6 * extract<7:0>(v11346))
  t665 = (0x7 * extract<7:0>(v11346))
  t666 = (0x8 * extract<7:0>(v11346))
  t667 = (0x9 * extract<7:0>(v11346))
  t668 = (0xa * extract<7:0>(v11346))
  t669 = (0xb * extract<7:0>(v11346))
  t670 = (0xc * extract<7:0>(v11346))
  t671 = (0xd * extract<7:0>(v11346))
  t672 = (0xe * extract<7:0>(v11346))
  t673 = (0xf * extract<7:0>(v11346))
  t674 = (0x10 * extract<7:0>(v11346))
  t675 = (0x11 * extract<7:0>(v11346))
  t676 = (0x12 * extract<7:0>(v11346))
  t677 = (0x13 * extract<7:0>(v11346))
  t678 = (0x14 * extract<7:0>(v11346))
  t679 = (0x15 * extract<7:0>(v11346))
  t680 = (0x16 * extract<7:0>(v11346))
  t681 = (0x17 * extract<7:0>(v11346))
  t682 = (0x18 * extract<7:0>(v11346))
  t683 = (0x19 * extract<7:0>(v11346))
  t684 = (0x1a * extract<7:0>(v11346))
  t685 = (0x1b * extract<7:0>(v11346))
  t686 = (0x1c * extract<7:0>(v11346))
  t687 = (0x1d * extract<7:0>(v11346))
  t688 = (0x1e * extract<7:0>(v11346))
  t689 = (0x1f * extract<7:0>(v11346))
  t690 = (0x20 * extract<7:0>(v11346))
  t691 = (0x21 * extract<7:0>(v11346))
  t692 = (0x22 * extract<7:0>(v11346))
  t693 = (0x23 * extract<7:0>(v11346))
  t694 = (0x24 * extract<7:0>(v11346))
  t695 = (0x25 * extract<7:0>(v11346))
  t696 = (0x26 * extract<7:0>(v11346))
  t697 = (0x27 * extract<7:0>(v11346))
  t698 = (0x28 * extract<7:0>(v11346))
  t699 = (0x29 * extract<7:0>(v11346))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142010ddf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412a2fdf: mov rbp, rsp
    rbp = v2770;

    // 0x1412a2fe9: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412a2ff5: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1412a302c: mov rsi, rcx
    rsi = v2865;

    // 0x1412a3033: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412a3042: mov rax, rdx
    rax = v2792;

    // 0x1412a30a6: sub rcx, rdx
    rcx = v2989;

    // 0x1412a30ba: add rsi, rdx
    rsi = v2921;

    // 0x1412a30cf: mov r13, rcx
    r13 = v3044;

    // 0x1412a30db: mov rdx, r9
    rdx = v2880;

    // 0x1412a30de: mov r14, r9
    r14 = v2880;

    // 0x1412a30e4: mov rbx, r9
    rbx = v2880;

    // 0x1412a30f9: mov r11, r9
    r11 = v3099;

    // 0x1412a3107: add r11, rdi
    r11 = v3112;

    // 0x1412a3111: mov rax, r8
    rax = v3124;

    // 0x1412a3118: add rax, r11
    rax = v3116;

    // 0x1412a3135: mov r15, rax
    r15 = v3137;

    // 0x1412a313b: add r15, r15
    r15 = v3165;

    // 0x1412a313e: add rax, r12
    rax = v3161;

    // 0x1412a3141: mov r10, rax
    r10 = v3180;

    // 0x1412a3144: sub rax, r15
    rax = v3180;

    // 0x1412a3157: lea r15, [rsi + rbp]
    r15 = v2782;

    // 0x1412a31a7: mov r9, rcx
    r9 = v3154;

    // 0x1412a31f4: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x1412a31fe: mov r14, r9
    r14 = v3465;

    // 0x1412a3208: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1412a320c: mov rax, qword ptr [rax + 0x88]
    rax = v2058;

    // 0x1412a321d: mov r9, rax
    r9 = v3506;

    // 0x1412a3220: mov r11, rax
    r11 = v3506;

    // 0x1412a3223: xor r9, r8
    r9 = t1;

    // 0x1412a3226: imul r9, r8
    r9 = t2;

    // 0x1412a322a: mov rdx, r9
    rdx = v3521;

    // 0x1412a322d: shr rdx, 0x3c
    rdx = t3;

    // 0x1412a3234: mov r13, r12
    r13 = v3474;

    // 0x1412a323b: mov r10, r9
    r10 = v3521;

    // 0x1412a3240: shr r10, cl
    r10 = t4;

    // 0x1412a3243: mov ecx, edx
    rcx = t5;

    // 0x1412a3245: shr r10, cl
    r10 = t6;

    // 0x1412a3255: xor r10, r9
    r10 = t7;

    // 0x1412a3258: imul r10, r8
    r10 = t8;

    // 0x1412a3266: mov r8, r11
    r8 = v3512;

    // 0x1412a3269: xor r8, rdi
    r8 = t9;

    // 0x1412a326c: imul r8, rdi
    r8 = t10;

    // 0x1412a3270: mov rdx, r8
    rdx = v3606;

    // 0x1412a3273: shr rdx, 0x3c
    rdx = t11;

    // 0x1412a3277: mov r9, r8
    r9 = v3606;

    // 0x1412a327c: shr r9, cl
    r9 = t12;

    // 0x1412a327f: mov ecx, edx
    rcx = t13;

    // 0x1412a3281: shr r9, cl
    r9 = t14;

    // 0x1412a3284: xor r9, r8
    r9 = t15;

    // 0x1412a3287: imul r9, rdi
    r9 = t16;

    // 0x1412a328b: xor r9, r10
    r9 = t17;

    // 0x1412a3298: add rdi, r9
    rdi = t18;

    // 0x1412a32a5: mov r9, r11
    r9 = v3512;

    // 0x1412a32a8: mov rbx, r11
    rbx = v3512;

    // 0x1412a32ab: xor r9, r8
    r9 = t19;

    // 0x1412a32ae: imul r9, r8
    r9 = t20;

    // 0x1412a32b2: mov rdx, r9
    rdx = v3681;

    // 0x1412a32b5: shr rdx, 0x3c
    rdx = t21;

    // 0x1412a32b9: mov r11, r9
    r11 = v3681;

    // 0x1412a32be: shr r11, cl
    r11 = t22;

    // 0x1412a32c1: mov ecx, edx
    rcx = t23;

    // 0x1412a32c3: shr r11, cl
    r11 = t24;

    // 0x1412a32c6: xor r11, r9
    r11 = t25;

    // 0x1412a32c9: imul r11, r8
    r11 = t26;

    // 0x1412a32cd: xor r11, r10
    r11 = t27;

    // 0x1412a32da: xor r8, r11
    r8 = t28;

    // 0x1412a32e7: mov r11, rbx
    r11 = v3672;

    // 0x1412a32ea: mov r15, rbx
    r15 = v3672;

    // 0x1412a32f4: xor r11, r9
    r11 = t29;

    // 0x1412a32f7: imul r11, r9
    r11 = t30;

    // 0x1412a32fb: mov rdx, r11
    rdx = v3766;

    // 0x1412a32fe: shr rdx, 0x3c
    rdx = t31;

    // 0x1412a3302: mov rbx, r11
    rbx = v3766;

    // 0x1412a3307: shr rbx, cl
    rbx = t32;

    // 0x1412a330a: mov ecx, edx
    rcx = t33;

    // 0x1412a330c: shr rbx, cl
    rbx = t34;

    // 0x1412a330f: xor rbx, r11
    rbx = t35;

    // 0x1412a3312: imul rbx, r9
    rbx = t36;

    // 0x1412a3316: xor rbx, r10
    rbx = t37;

    // 0x1412a3323: xor rcx, rbx
    rcx = t38;

    // 0x1412a332b: add rsi, r14
    rsi = v3491;

    // 0x1412a3334: or rcx, r8
    rcx = t39;

    // 0x1412a3337: sete bl
    rbx = t40;

    // 0x1412a3344: mov r9, r15
    r9 = v3746;

    // 0x1412a3347: xor r9, r8
    r9 = t41;

    // 0x1412a334a: imul r9, r8
    r9 = t42;

    // 0x1412a334e: mov rdx, r9
    rdx = v3877;

    // 0x1412a3351: shr rdx, 0x3c
    rdx = t43;

    // 0x1412a3355: mov r11, r9
    r11 = v3877;

    // 0x1412a335a: shr r11, cl
    r11 = t44;

    // 0x1412a335d: mov ecx, edx
    rcx = t45;

    // 0x1412a335f: shr r11, cl
    r11 = t46;

    // 0x1412a3362: xor r11, r9
    r11 = t47;

    // 0x1412a3365: imul r11, r8
    r11 = t48;

    // 0x1412a3369: xor r11, r10
    r11 = t49;

    // 0x1412a337f: sete r12b
    r12 = t50;

    // 0x1412a3383: and r12d, ebx
    r12 = t51;

    // 0x1412a3397: mov r15, qword ptr [rbp - 0x68]
    r15 = v2880;

    // 0x1412a339b: mov r10, r15
    r10 = v3964;

    // 0x1412a339e: xor r10, r9
    r10 = v3962;

    // 0x1412a33a5: mov rdx, r10
    rdx = v3975;

    // 0x1412a33b3: mov r8, r10
    r8 = v3975;

    // 0x1412a33c0: xor r8, r10
    r8 = v3975;

    // 0x1412a33d1: mov r9, r15
    r9 = v3964;

    // 0x1412a33d4: xor r9, rbx
    r9 = v4036;

    // 0x1412a33db: mov rdx, r9
    rdx = v4047;

    // 0x1412a33e2: mov r10, r9
    r10 = v4047;

    // 0x1412a33ef: xor r10, r9
    r10 = v4047;

    // 0x1412a33fc: mov r14, r15
    r14 = v3964;

    // 0x1412a33ff: xor r14, rsi
    r14 = v4087;

    // 0x1412a3406: mov rdx, r14
    rdx = v4098;

    // 0x1412a340d: mov r11, r14
    r11 = v4098;

    // 0x1412a3428: mov rdx, r15
    rdx = v3964;

    // 0x1412a342b: xor rdx, rbx
    rdx = v4135;

    // 0x1412a3432: mov r9, rdx
    r9 = v4146;

    // 0x1412a3439: mov r13, rdx
    r13 = v4146;

    // 0x1412a344e: xor r13, rdx
    r13 = v4146;

    // 0x1412a3455: imul rdi, r12
    rdi = t52;

    // 0x1412a3459: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x1412a3460: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2865;

    // 0x1412a3477: sub r9, rdi
    r9 = t53;

    // 0x1412a34a6: mov rsi, rdx
    rsi = v4301;

    // 0x1412a34e3: mov rdx, rbx
    rdx = v4209;

    // 0x1412a34eb: mov r11, rsi
    r11 = v4303;

    // 0x1412a34ff: mov r8, r15
    r8 = v3964;

    // 0x1412a3502: xor r8, rsi
    r8 = v4403;

    // 0x1412a3509: mov rdx, r8
    rdx = v4414;

    // 0x1412a3510: mov rbx, r8
    rbx = v4414;

    // 0x1412a351d: xor rbx, r8
    rbx = v4414;

    // 0x1412a352b: add r9, rdi
    r9 = v4201;

    // 0x1412a352e: mov rax, rbx
    rax = v4458;

    // 0x1412a3531: sub rax, r9
    rax = t54;

    // 0x1412a353e: add rcx, rax
    rcx = t55;

    // 0x1412a3545: add rcx, r9
    rcx = v4476;

    // 0x1412a3548: mov r12, rcx
    r12 = v4508;

    // 0x1412a3555: mov r9, r15
    r9 = v3964;

    // 0x1412a3558: xor r9, r8
    r9 = v4518;

    // 0x1412a355f: mov rdx, r9
    rdx = v4529;

    // 0x1412a3566: mov rsi, r14
    rsi = v4205;

    // 0x1412a356f: mov rdi, r9
    rdi = v4529;

    // 0x1412a358d: mov r9, r15
    r9 = v3964;

    // 0x1412a3590: xor r9, r8
    r9 = v4592;

    // 0x1412a3597: mov rdx, r9
    rdx = v4603;

    // 0x1412a359e: mov r13, r9
    r13 = v4603;

    // 0x1412a35ab: xor r13, r9
    r13 = v4603;

    // 0x1412a35cc: mov r9, r15
    r9 = v3964;

    // 0x1412a35cf: xor r9, rdi
    r9 = v4663;

    // 0x1412a35d6: mov rdx, r9
    rdx = v4674;

    // 0x1412a35dd: mov r10, r9
    r10 = v4674;

    // 0x1412a35ea: xor r10, r9
    r10 = v4674;

    // 0x1412a3603: mov rsi, qword ptr [rbp - 8]
    rsi = v2956;

    // 0x1412a3614: sub rdi, r12
    rdi = t56;

    // 0x1412a3637: mov r14, r15
    r14 = v3964;

    // 0x1412a363a: xor r14, r9
    r14 = v4792;

    // 0x1412a3641: mov rdx, r14
    rdx = v4803;

    // 0x1412a3648: mov rbx, r14
    rbx = v4803;

    // 0x1412a3655: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x1412a3659: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1412a3660: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1412a366b: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x1412a367a: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1412a3688: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1412a3696: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1412a36a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3216;

    // 0x1412a36a5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3243;

    // 0x1412a36a9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3831;

    // 0x1412a36b4: xor rbx, r14
    rbx = v4803;

    // 0x1412a36d0: mov rsi, rdx
    rsi = v4977;

    // 0x1412a36dd: xor r15, rdi
    r15 = v4981;

    // 0x1412a36e4: mov rdx, r15
    rdx = v4990;

    // 0x1412a36eb: mov r9, r15
    r9 = v4990;

    // 0x1412a3702: xor r9, r15
    r9 = v4990;

    // 0x1412a3710: mov rax, r9
    rax = v5054;

    // 0x1412a3713: mov rsi, r12
    rsi = v4516;

    // 0x1412a371d: sub rax, r12
    rax = t57;

    // 0x1412a3720: mov r13, qword ptr [rbp - 0x20]
    r13 = v4768;

    // 0x1412a3724: sub rax, r13
    rax = v5087;

    // 0x1412a3731: add r15, rax
    r15 = t58;

    // 0x1412a373e: mov r14, r10
    r14 = v4877;

    // 0x1412a3741: mov r8, r10
    r8 = v4877;

    // 0x1412a374b: mov rdx, r8
    rdx = v5128;

    // 0x1412a3752: mov r10, qword ptr [rbp - 0x60]
    r10 = v2805;

    // 0x1412a375f: mov r12, r8
    r12 = v5128;

    // 0x1412a3779: mov r9, r14
    r9 = v5117;

    // 0x1412a3783: mov rdx, r9
    rdx = v5198;

    // 0x1412a378a: mov r11, r9
    r11 = v5198;

    // 0x1412a37af: mov r8, r14
    r8 = v5117;

    // 0x1412a37c0: mov rdx, r8
    rdx = v5275;

    // 0x1412a37c7: mov r9, r8
    r9 = v5275;

    // 0x1412a3800: mov rax, qword ptr [rbp - 0x50]
    rax = v3044;

    // 0x1412a380b: add rdi, rsi
    rdi = v5074;

    // 0x1412a3818: sub r8, rdi
    r8 = t59;

    // 0x1412a383f: mov r9, r14
    r9 = v5414;

    // 0x1412a3846: mov r13, r14
    r13 = v5414;

    // 0x1412a388e: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x1412a389c: mov rdx, rax
    rdx = v5526;

    // 0x1412a38b3: imul r9, rsi
    r9 = v5546;

    // 0x1412a38ea: mov r13, r10
    r13 = v5141;

    // 0x1412a38fd: imul r9, rsi
    r9 = v5623;

    // 0x1412a3904: mov r10, r11
    r10 = v5522;

    // 0x1412a3932: mov rax, qword ptr [rbp - 0xb0]
    rax = v5117;

    // 0x1412a3940: mov rdx, rax
    rdx = v5688;

    // 0x1412a3947: mov rsi, rax
    rsi = v5688;

    // 0x1412a394a: mov r11, rax
    r11 = v5688;

    // 0x1412a395b: mov rdx, qword ptr [rbp - 8]
    rdx = v5491;

    // 0x1412a3973: mov rax, rsi
    rax = v5756;

    // 0x1412a3976: sub rax, qword ptr [rbp - 0xb8]
    rax = t60;

    // 0x1412a397d: sub rax, qword ptr [rbp - 0x20]
    rax = v5776;

    // 0x1412a3981: sub rax, r15
    rax = v5784;

    // 0x1412a3984: sub rax, r8
    rax = v5792;

    // 0x1412a3991: add rcx, rax
    rcx = t61;

    // 0x1412a3994: add rdi, qword ptr [rbp - 0x30]
    rdi = t62;

    // 0x1412a3998: add rdi, r8
    rdi = v5818;

    // 0x1412a39a5: add rax, rdi
    rax = t63;

    // 0x1412a39ac: add rax, rcx
    rax = v5836;

    // 0x1412a39b3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x1412a39c8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4385;

    // 0x1412a39da: sub r14, rcx
    r14 = v5902;

    // 0x1412a39dd: mov rax, qword ptr [rbp - 0x40]
    rax = v4755;

    // 0x1412a39e5: add r14, rcx
    r14 = v5898;

    // 0x1412a39e8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5054;

    // 0x1412a39ec: sub rcx, r14
    rcx = v5926;

    // 0x1412a39fc: mov r15, qword ptr [rbp - 0x10]
    r15 = v5025;

    // 0x1412a3a12: imul rsi, qword ptr [rbp - 0x90]
    rsi = t64;

    // 0x1412a3a24: add r11, rsi
    r11 = t65;

    // 0x1412a3a2f: sub rsi, r11
    rsi = v5965;

    // 0x1412a3a3c: add rcx, rsi
    rcx = t66;

    // 0x1412a3a47: sub rsi, rcx
    rsi = v5983;

    // 0x1412a3a54: add rcx, rsi
    rcx = t67;

    // 0x1412a3a5f: sub rsi, rcx
    rsi = v6016;

    // 0x1412a3a6c: add rcx, rsi
    rcx = t68;

    // 0x1412a3a77: or r15, rax
    r15 = v5912;

    // 0x1412a3a84: mov rax, r13
    rax = v5611;

    // 0x1412a3ac0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4851;

    // 0x1412a3ac7: imul rax, rcx
    rax = t69;

    // 0x1412a3acb: sub rcx, r8
    rcx = t70;

    // 0x1412a3ad8: add rcx, r13
    rcx = t71;

    // 0x1412a3aed: or r9, rdx
    r9 = v6194;

    // 0x1412a3af0: or r9, r15
    r9 = v6201;

    // 0x1412a3af3: mov r12, r9
    r12 = v6208;

    // 0x1412a3af6: imul r12, rcx
    r12 = v6175;

    // 0x1412a3afa: sub rax, r8
    rax = t72;

    // 0x1412a3afd: sub rax, r12
    rax = t73;

    // 0x1412a3b00: add rax, r13
    rax = t74;

    // 0x1412a3b03: sub rcx, r12
    rcx = t75;

    // 0x1412a3b06: add r12, r8
    r12 = t76;

    // 0x1412a3b09: mov r13, qword ptr [rbp - 0x28]
    r13 = v5379;

    // 0x1412a3b11: sub rcx, rax
    rcx = v6245;

    // 0x1412a3b14: add r12, rax
    r12 = v6253;

    // 0x1412a3b21: add rax, r12
    rax = t77;

    // 0x1412a3b24: mov rbx, qword ptr [rbp - 8]
    rbx = v5727;

    // 0x1412a3b2c: add rax, rcx
    rax = v6285;

    // 0x1412a3b2f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1412a3b38: mov r8, r13
    r8 = v6261;

    // 0x1412a3b3b: or r8, rbx
    r8 = v6293;

    // 0x1412a3b3e: or r8, r9
    r8 = v6208;

    // 0x1412a3b4b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4864;

    // 0x1412a3b52: imul rax, rcx
    rax = t78;

    // 0x1412a3b56: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3672;

    // 0x1412a3b5d: sub rcx, rdi
    rcx = t79;

    // 0x1412a3b60: imul r9, rcx
    r9 = v6346;

    // 0x1412a3b64: sub rax, rdi
    rax = t80;

    // 0x1412a3b67: sub rax, r9
    rax = t81;

    // 0x1412a3b6a: sub rcx, r9
    rcx = t82;

    // 0x1412a3b6d: add r9, rdi
    r9 = t83;

    // 0x1412a3b74: add r9, rax
    r9 = v6382;

    // 0x1412a3b77: sub rcx, rax
    rcx = v6374;

    // 0x1412a3b7e: add rcx, r9
    rcx = v6394;

    // 0x1412a3b86: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2824;

    // 0x1412a3b8d: mov rax, r9
    rax = v6433;

    // 0x1412a3b90: or rax, r13
    rax = v6435;

    // 0x1412a3b93: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4350;

    // 0x1412a3b9d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4321;

    // 0x1412a3ba7: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4288;

    // 0x1412a3bb1: or rax, rbx
    rax = v6464;

    // 0x1412a3bb4: or rax, r15
    rax = v6471;

    // 0x1412a3bc1: imul rcx, rax
    rcx = v6485;

    // 0x1412a3bd2: imul rax, qword ptr [rbp - 0x98]
    rax = v3672;

    // 0x1412a3bf8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4879;

    // 0x1412a3bff: imul rax, rcx
    rax = t84;

    // 0x1412a3c03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6102;

    // 0x1412a3c07: sub rcx, rdx
    rcx = t85;

    // 0x1412a3c14: add rcx, r9
    rcx = t86;

    // 0x1412a3c1b: or r10, r15
    r10 = v6572;

    // 0x1412a3c1e: imul r10, rcx
    r10 = v6564;

    // 0x1412a3c22: sub rax, r10
    rax = t87;

    // 0x1412a3c25: sub rax, rdx
    rax = t88;

    // 0x1412a3c28: add rax, r9
    rax = t89;

    // 0x1412a3c2b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5379;

    // 0x1412a3c33: sub rcx, rax
    rcx = v6564;

    // 0x1412a3c39: add r10, rdx
    r10 = t90;

    // 0x1412a3c3c: add r10, rax
    r10 = v6631;

    // 0x1412a3c49: add rax, r10
    rax = t91;

    // 0x1412a3c4c: mov r10, qword ptr [rbp - 8]
    r10 = v5727;

    // 0x1412a3c54: add rax, rcx
    rax = v6649;

    // 0x1412a3c69: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3465;

    // 0x1412a3c74: mov r9, qword ptr [rbp - 0x68]
    r9 = v2880;

    // 0x1412a3c78: sub rcx, r9
    rcx = v6684;

    // 0x1412a3c83: sub rax, r9
    rax = v6686;

    // 0x1412a3c86: sub rax, rcx
    rax = v6704;

    // 0x1412a3c8e: add rax, rcx
    rax = v6700;

    // 0x1412a3c9f: add r9, rax
    r9 = v6724;

    // 0x1412a3ca2: sub rcx, rax
    rcx = v6734;

    // 0x1412a3cac: add r9, r15
    r9 = v6762;

    // 0x1412a3caf: sub rcx, r15
    rcx = v6746;

    // 0x1412a3cb2: sub rax, r15
    rax = v6754;

    // 0x1412a3cb9: add r9, rcx
    r9 = v6790;

    // 0x1412a3cbc: sub rax, rcx
    rax = v6782;

    // 0x1412a3cc3: add rax, r9
    rax = v6794;

    // 0x1412a3cce: mov rax, qword ptr [rbp - 0xd8]
    rax = v4892;

    // 0x1412a3cd5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x1412a3cd9: sub rax, rdx
    rax = t92;

    // 0x1412a3cdc: mov r9, qword ptr [rbp - 0x10]
    r9 = v6122;

    // 0x1412a3ce0: sub rax, r9
    rax = t93;

    // 0x1412a3ce3: mov rcx, rax
    rcx = v6847;

    // 0x1412a3cf0: add rax, rcx
    rax = t94;

    // 0x1412a3cf3: imul r8, rax
    r8 = v6859;

    // 0x1412a3d07: add rax, r8
    rax = t95;

    // 0x1412a3d12: mov r8, qword ptr [rbp - 0x20]
    r8 = v5948;

    // 0x1412a3d20: sub rcx, r14
    rcx = v6910;

    // 0x1412a3d23: sub rcx, r8
    rcx = v6912;

    // 0x1412a3d2a: mov rax, qword ptr [rbp - 0x58]
    rax = v5756;

    // 0x1412a3d2e: sub rax, r14
    rax = v6932;

    // 0x1412a3d31: sub rax, r8
    rax = v6934;

    // 0x1412a3d34: sub rax, rcx
    rax = v6942;

    // 0x1412a3d37: mov rdx, rax
    rdx = v6950;

    // 0x1412a3d47: add r14, qword ptr [rbp - 0x30]
    r14 = v4838;

    // 0x1412a3d4b: add r14, r8
    r14 = v6970;

    // 0x1412a3d4e: add r14, rcx
    r14 = v6978;

    // 0x1412a3d62: add rcx, rax
    rcx = v6996;

    // 0x1412a3d77: imul rax, qword ptr [rbp - 0x90]
    rax = t96;

    // 0x1412a3d7f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6067;

    // 0x1412a3d83: sub rsi, rdx
    rsi = v6049;

    // 0x1412a3d90: add rcx, rsi
    rcx = t97;

    // 0x1412a3d97: sub rsi, rcx
    rsi = v7035;

    // 0x1412a3da4: add rdi, rsi
    rdi = t98;

    // 0x1412a3dab: add r11, rax
    r11 = v7029;

    // 0x1412a3dae: add r11, qword ptr [rbp - 0x50]
    r11 = v7079;

    // 0x1412a3db2: add r11, qword ptr [rbp - 0x48]
    r11 = v7087;

    // 0x1412a3db6: add r11, rdx
    r11 = v7095;

    // 0x1412a3db9: add r11, rcx
    r11 = v7103;

    // 0x1412a3dbc: add r11, rdi
    r11 = v7111;

    // 0x1412a3dc9: add rax, r11
    rax = t99;

    // 0x1412a3dcc: add rax, qword ptr [rbp - 0x70]
    rax = t100;

    // 0x1412a3dd7: pop rbp
    rbp = v2057;

    // 0x142ae6ba3: mov rbp, rsp
    rbp = v7158;

    // 0x142ae6bad: mov r10, qword ptr [r12 + 0x198]
    r10 = v7008;

    // 0x142ae6bb5: mov r8, r12
    r8 = v6307;

    // 0x142ae6be7: mov rdi, rdx
    rdi = v7222;

    // 0x142ae6bfc: mov r14, rdx
    r14 = v7243;

    // 0x142ae6c03: mov rax, qword ptr [r8 + 0xa8]
    rax = v2315;

    // 0x142ae6c0a: mov r15, r8
    r15 = v7182;

    // 0x142ae6c27: mov rbx, rdi
    rbx = v7224;

    // 0x142ae6c38: mov rdi, rdx
    rdi = v7311;

    // 0x142ae6c3e: mov r8, rdi
    r8 = v7315;

    // 0x142ae6c51: imul r9, rsi
    r9 = v7335;

    // 0x142ae6cb2: mov rdi, qword ptr [r15 + 0xf0]
    rdi = v6814;

    // 0x142ae6cbc: add r8, rcx
    r8 = v7454;

    // 0x142ae6ce7: imul rdx, r14
    rdx = v7519;

    // 0x142ae6d0b: imul r14, rbx
    r14 = v7558;

    // 0x142ae6d17: mov rbx, rdi
    rbx = v7452;

    // 0x142ae6d1d: mov r15, rdi
    r15 = v7452;

    // 0x142ae6d35: mov r10, rdx
    r10 = v7616;

    // 0x142ae6d43: add r10, r8
    r10 = v7629;

    // 0x142ae6d4d: mov rax, rsi
    rax = v7641;

    // 0x142ae6d54: add rax, r10
    rax = v7633;

    // 0x142ae6d71: mov r13, rax
    r13 = v7654;

    // 0x142ae6d77: add r13, r13
    r13 = v7682;

    // 0x142ae6d7a: add rax, r9
    rax = v7678;

    // 0x142ae6d7d: mov r9, rax
    r9 = v7697;

    // 0x142ae6d80: sub rax, r13
    rax = v7697;

    // 0x142ae6de6: mov r14, rcx
    r14 = v7671;

    // 0x142ae6e3d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7180;

    // 0x142ae6e44: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7182;

    // 0x142ae6e48: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x142ae6e71: mov r8, rdi
    r8 = v8044;

    // 0x142ae6e7b: mov rdx, r8
    rdx = v8057;

    // 0x142ae6e88: mov r10, r8
    r10 = v8057;

    // 0x142ae6eac: mov r15, rdi
    r15 = v8044;

    // 0x142ae6eb6: mov rdx, r15
    rdx = v8128;

    // 0x142ae6ebd: mov r9, r15
    r9 = v8128;

    // 0x142ae6ee5: mov rbx, rdi
    rbx = v8044;

    // 0x142ae6eef: mov rdx, rbx
    rdx = v8201;

    // 0x142ae6ef6: mov rsi, rbx
    rsi = v8201;

    // 0x142ae6f24: mov r9, rdi
    r9 = v8044;

    // 0x142ae6f2e: mov rdx, r9
    rdx = v8273;

    // 0x142ae6f35: mov rbx, r9
    rbx = v8273;

    // 0x142ae6f66: imul r11, qword ptr [rbp - 0x10]
    r11 = v8109;

    // 0x142ae6f88: mov r9, rdi
    r9 = v8044;

    // 0x142ae6f92: mov rdx, r9
    rdx = v8392;

    // 0x142ae6f99: mov rbx, r9
    rbx = v8392;

    // 0x142ae6fa6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7182;

    // 0x142ae6faa: mov rax, qword ptr [rcx]
    rax = v5848;

    // 0x142ae6fb1: mov rax, qword ptr [rcx + 8]
    rax = v6299;

    // 0x142ae6fbc: mov r14, qword ptr [rcx + 0x30]
    r14 = v6414;

    // 0x142ae6fc0: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x142ae6fc8: mov rax, qword ptr [rcx + 0x88]
    rax = v6501;

    // 0x142ae6fd6: mov rax, qword ptr [rcx + 0xe8]
    rax = v6663;

    // 0x142ae6fe4: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x142ae6ff2: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x142ae7000: mov rax, qword ptr [rcx + 0x170]
    rax = v6889;

    // 0x142ae7040: mov rbx, rax
    rbx = v8576;

    // 0x142ae7054: mov r9, rdi
    r9 = v8044;

    // 0x142ae705e: mov rdx, r9
    rdx = v8607;

    // 0x142ae7065: mov r15, qword ptr [rbp - 0x30]
    r15 = v7180;

    // 0x142ae7070: mov r8, r9
    r8 = v8607;

    // 0x142ae7075: shr r8, cl
    r8 = v8639;

    // 0x142ae708a: mov r11, rdi
    r11 = v8044;

    // 0x142ae7094: mov rdx, r11
    rdx = v8677;

    // 0x142ae709b: mov r10, r11
    r10 = v8677;

    // 0x142ae70a0: shr r10, cl
    r10 = v8690;

    // 0x142ae70c0: mov r9, rdi
    r9 = v8044;

    // 0x142ae70ca: mov rdx, r9
    rdx = v8743;

    // 0x142ae70d1: mov r11, r9
    r11 = v8743;

    // 0x142ae70d6: shr r11, cl
    r11 = v8756;

    // 0x142ae70eb: mov rdx, rcx
    rdx = v8778;

    // 0x142ae7117: mov r9, qword ptr [rbp - 0x20]
    r9 = v7243;

    // 0x142ae712b: sub r8, r13
    r8 = v8851;

    // 0x142ae7135: imul r8, rcx
    r8 = v8853;

    // 0x142ae7139: mov rcx, rdx
    rcx = v8785;

    // 0x142ae714f: mov r9, rdi
    r9 = v8044;

    // 0x142ae7159: mov rdx, r9
    rdx = v8907;

    // 0x142ae7160: mov r11, r9
    r11 = v8907;

    // 0x142ae7165: shr r11, cl
    r11 = v8920;

    // 0x142ae7195: mov r11, rdx
    r11 = v8984;

    // 0x142ae71ad: mov rdx, rdi
    rdx = v9013;

    // 0x142ae71b4: mov r9, rdi
    r9 = v9013;

    // 0x142ae71b9: shr r9, cl
    r9 = v9026;

    // 0x142ae71d2: add r8, r13
    r8 = v8874;

    // 0x142ae71d5: mov rax, r9
    rax = v9057;

    // 0x142ae71ec: add rcx, r8
    rcx = v9075;

    // 0x142ae71ef: mov r13, rcx
    r13 = v9107;

    // 0x142ae71fc: mov rdi, r14
    rdi = v8453;

    // 0x142ae71ff: mov r9, r14
    r9 = v8453;

    // 0x142ae7202: xor r9, r8
    r9 = t101;

    // 0x142ae7205: imul r9, r8
    r9 = t102;

    // 0x142ae7209: mov rdx, r9
    rdx = v9130;

    // 0x142ae720c: shr rdx, 0x3c
    rdx = t103;

    // 0x142ae7210: mov r14, r15
    r14 = v8620;

    // 0x142ae721a: mov rsi, r9
    rsi = v9130;

    // 0x142ae721f: shr rsi, cl
    rsi = t104;

    // 0x142ae7222: mov ecx, edx
    rcx = t105;

    // 0x142ae7224: shr rsi, cl
    rsi = t106;

    // 0x142ae7227: xor rsi, r9
    rsi = t107;

    // 0x142ae722a: imul rsi, r8
    rsi = t108;

    // 0x142ae7238: mov r9, rdi
    r9 = v9119;

    // 0x142ae723b: mov r12, rdi
    r12 = v9119;

    // 0x142ae723e: xor r9, r8
    r9 = t109;

    // 0x142ae7241: imul r9, r8
    r9 = t110;

    // 0x142ae7245: mov rdx, r9
    rdx = v9207;

    // 0x142ae7248: shr rdx, 0x3c
    rdx = t111;

    // 0x142ae724c: mov r10, r9
    r10 = v9207;

    // 0x142ae7251: shr r10, cl
    r10 = t112;

    // 0x142ae7254: mov ecx, edx
    rcx = t113;

    // 0x142ae7256: shr r10, cl
    r10 = t114;

    // 0x142ae7259: xor r10, r9
    r10 = t115;

    // 0x142ae725c: imul r10, r8
    r10 = t116;

    // 0x142ae7260: xor rsi, r10
    rsi = t117;

    // 0x142ae726d: xor r8, rsi
    r8 = t118;

    // 0x142ae727a: mov r9, rdi
    r9 = v9119;

    // 0x142ae727d: xor r9, rsi
    r9 = t119;

    // 0x142ae7280: imul r9, rsi
    r9 = t120;

    // 0x142ae7284: mov rdx, r9
    rdx = v9279;

    // 0x142ae7287: shr rdx, 0x3c
    rdx = t121;

    // 0x142ae728b: mov r11, r9
    r11 = v9279;

    // 0x142ae7290: shr r11, cl
    r11 = t122;

    // 0x142ae7293: mov ecx, edx
    rcx = t123;

    // 0x142ae7295: shr r11, cl
    r11 = t124;

    // 0x142ae7298: xor r11, r9
    r11 = t125;

    // 0x142ae729b: imul r11, rsi
    r11 = t126;

    // 0x142ae729f: xor r11, r10
    r11 = t127;

    // 0x142ae72ac: xor rcx, r11
    rcx = t128;

    // 0x142ae72af: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7224;

    // 0x142ae72cc: imul rsi, rdx
    rsi = v9353;

    // 0x142ae72d0: mov r9, rsi
    r9 = v9374;

    // 0x142ae72d7: or rcx, r8
    rcx = t129;

    // 0x142ae72da: sete bl
    rbx = t130;

    // 0x142ae72eb: mov r8, r12
    r8 = v9198;

    // 0x142ae72ee: xor r8, rsi
    r8 = t131;

    // 0x142ae72f1: imul r8, rsi
    r8 = t132;

    // 0x142ae72f5: mov rdx, r8
    rdx = v9422;

    // 0x142ae72f8: shr rdx, 0x3c
    rdx = t133;

    // 0x142ae72fc: mov r11, r8
    r11 = v9422;

    // 0x142ae7301: shr r11, cl
    r11 = t134;

    // 0x142ae7304: mov ecx, edx
    rcx = t135;

    // 0x142ae7306: shr r11, cl
    r11 = t136;

    // 0x142ae7309: and bl, dil
    rbx = t137;

    // 0x142ae730c: xor r11, r8
    r11 = t138;

    // 0x142ae730f: imul r11, rsi
    r11 = t139;

    // 0x142ae7313: xor r11, r10
    r11 = t140;

    // 0x142ae7325: sete dl
    rdx = t141;

    // 0x142ae7328: mov rdi, rdx
    rdi = v9498;

    // 0x142ae7335: mov r11, r12
    r11 = v9198;

    // 0x142ae7338: xor r11, r8
    r11 = t142;

    // 0x142ae733b: imul r11, r8
    r11 = t143;

    // 0x142ae733f: mov rdx, r11
    rdx = v9513;

    // 0x142ae7342: shr rdx, 0x3c
    rdx = t144;

    // 0x142ae7346: mov rsi, r11
    rsi = v9513;

    // 0x142ae734b: shr rsi, cl
    rsi = t145;

    // 0x142ae734e: mov ecx, edx
    rcx = t146;

    // 0x142ae7350: shr rsi, cl
    rsi = t147;

    // 0x142ae7353: movzx eax, bl
    rax = t148;

    // 0x142ae7356: and edi, eax
    rdi = t149;

    // 0x142ae735c: xor rsi, r11
    rsi = t150;

    // 0x142ae735f: imul rsi, r8
    rsi = t151;

    // 0x142ae7363: xor rsi, r10
    rsi = t152;

    // 0x142ae7366: mov r12, r13
    r12 = v9115;

    // 0x142ae736d: sub rsi, r13
    rsi = t153;

    // 0x142ae7370: sub rsi, r9
    rsi = t154;

    // 0x142ae737d: mov r9, qword ptr [rbp - 0x48]
    r9 = v8455;

    // 0x142ae7381: mov rbx, r9
    rbx = v9619;

    // 0x142ae7384: xor rbx, r10
    rbx = t155;

    // 0x142ae7387: imul rbx, r10
    rbx = t156;

    // 0x142ae738b: mov rdx, rbx
    rdx = v9630;

    // 0x142ae738e: shr rdx, 0x3c
    rdx = t157;

    // 0x142ae7392: mov rax, r15
    rax = v8620;

    // 0x142ae739d: mov r8, rbx
    r8 = v9630;

    // 0x142ae73a3: shr r8, cl
    r8 = t158;

    // 0x142ae73a6: mov ecx, edx
    rcx = t159;

    // 0x142ae73a8: shr r8, cl
    r8 = t160;

    // 0x142ae73b5: add r11, rsi
    r11 = t161;

    // 0x142ae73b8: xor r8, rbx
    r8 = t162;

    // 0x142ae73bb: imul r8, r10
    r8 = t163;

    // 0x142ae73bf: mov rsi, r9
    rsi = v9619;

    // 0x142ae73cc: xor rsi, r10
    rsi = t164;

    // 0x142ae73cf: imul rsi, r10
    rsi = t165;

    // 0x142ae73d3: mov rdx, rsi
    rdx = v9713;

    // 0x142ae73d6: shr rdx, 0x3c
    rdx = t166;

    // 0x142ae73da: mov r13, rsi
    r13 = v9713;

    // 0x142ae73e0: shr r13, cl
    r13 = t167;

    // 0x142ae73e3: mov ecx, edx
    rcx = t168;

    // 0x142ae73e5: shr r13, cl
    r13 = t169;

    // 0x142ae73e8: xor r13, rsi
    r13 = t170;

    // 0x142ae73eb: imul r13, r10
    r13 = t171;

    // 0x142ae73ef: xor r8, r13
    r8 = t172;

    // 0x142ae73fc: xor r10, r8
    r10 = t173;

    // 0x142ae73ff: mov rsi, r9
    rsi = v9619;

    // 0x142ae740c: xor rsi, r8
    rsi = t174;

    // 0x142ae740f: imul rsi, r8
    rsi = t175;

    // 0x142ae7413: mov rdx, rsi
    rdx = v9785;

    // 0x142ae7416: shr rdx, 0x3c
    rdx = t176;

    // 0x142ae741a: mov rbx, rsi
    rbx = v9785;

    // 0x142ae7420: shr rbx, cl
    rbx = t177;

    // 0x142ae7423: mov ecx, edx
    rcx = t178;

    // 0x142ae7425: shr rbx, cl
    rbx = t179;

    // 0x142ae7428: xor rbx, rsi
    rbx = t180;

    // 0x142ae742b: imul rbx, r8
    rbx = t181;

    // 0x142ae742f: xor rbx, r13
    rbx = t182;

    // 0x142ae743c: xor rcx, rbx
    rcx = t183;

    // 0x142ae743f: mov rsi, r11
    rsi = v9683;

    // 0x142ae7442: imul rsi, rdi
    rsi = t184;

    // 0x142ae744c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7426;

    // 0x142ae7456: mov rax, qword ptr [rbp - 0x40]
    rax = v9374;

    // 0x142ae745a: add rsi, rax
    rsi = t185;

    // 0x142ae745d: add rsi, r12
    rsi = t186;

    // 0x142ae746a: sub r8, rsi
    r8 = t187;

    // 0x142ae7478: or rcx, r10
    rcx = t188;

    // 0x142ae7485: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7462;

    // 0x142ae748d: sete dil
    rdi = t189;

    // 0x142ae7491: mov rax, r9
    rax = v9619;

    // 0x142ae7494: mov rbx, r9
    rbx = v9619;

    // 0x142ae74a1: xor rbx, r15
    rbx = t190;

    // 0x142ae74a4: imul rbx, r15
    rbx = t191;

    // 0x142ae74a8: mov r9, rbx
    r9 = v9947;

    // 0x142ae74ab: shr r9, 0x3c
    r9 = t192;

    // 0x142ae74af: mov rdx, rbx
    rdx = v9947;

    // 0x142ae74b5: shr rdx, cl
    rdx = t193;

    // 0x142ae74b8: mov ecx, r9d
    rcx = t194;

    // 0x142ae74bb: shr rdx, cl
    rdx = t195;

    // 0x142ae74be: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7733;

    // 0x142ae74c5: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7760;

    // 0x142ae74cc: mov r12, qword ptr [rbp - 0x98]
    r12 = v8346;

    // 0x142ae74d7: and dil, r11b
    rdi = t196;

    // 0x142ae74da: xor rdx, rbx
    rdx = t197;

    // 0x142ae74dd: imul rdx, r15
    rdx = t198;

    // 0x142ae74e1: xor rdx, r13
    rdx = t199;

    // 0x142ae74f4: sete r9b
    r9 = t200;

    // 0x142ae74f8: mov r12, r9
    r12 = v10040;

    // 0x142ae74fb: mov rdx, rax
    rdx = v9934;

    // 0x142ae7508: xor rdx, rbx
    rdx = t201;

    // 0x142ae750b: imul rdx, rbx
    rdx = t202;

    // 0x142ae750f: mov r11, rdx
    r11 = v10055;

    // 0x142ae7512: shr r11, 0x3c
    r11 = t203;

    // 0x142ae7516: mov r9, rdx
    r9 = v10055;

    // 0x142ae751c: shr r9, cl
    r9 = t204;

    // 0x142ae751f: mov ecx, r11d
    rcx = t205;

    // 0x142ae7522: shr r9, cl
    r9 = t206;

    // 0x142ae752c: xor r9, rdx
    r9 = t207;

    // 0x142ae752f: imul r9, rbx
    r9 = t208;

    // 0x142ae7533: xor r9, r13
    r9 = t209;

    // 0x142ae7536: sub r9, qword ptr [rbp - 0x58]
    r9 = t210;

    // 0x142ae753a: sub r9, qword ptr [rbp - 0x40]
    r9 = t211;

    // 0x142ae753e: sub r9, qword ptr [rbp - 0x60]
    r9 = t212;

    // 0x142ae7542: sub r9, r8
    r9 = v10132;

    // 0x142ae754f: add rcx, r9
    rcx = t213;

    // 0x142ae7552: add rsi, qword ptr [rbp - 0x50]
    rsi = t214;

    // 0x142ae7556: add rsi, r8
    rsi = v10158;

    // 0x142ae7563: add rax, rsi
    rax = t215;

    // 0x142ae7566: mov r14, r12
    r14 = v10091;

    // 0x142ae7571: add rax, rcx
    rax = v10176;

    // 0x142ae7574: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8440;

    // 0x142ae757b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8494;

    // 0x142ae7582: sub rsi, rdx
    rsi = t216;

    // 0x142ae7585: mov r13, qword ptr [rbp - 0x70]
    r13 = v8984;

    // 0x142ae7589: mov rcx, r13
    rcx = v10221;

    // 0x142ae758c: mov r12, qword ptr [rbp - 0x78]
    r12 = v8861;

    // 0x142ae7590: or rcx, r12
    rcx = v10225;

    // 0x142ae7593: imul rsi, rcx
    rsi = v10213;

    // 0x142ae7597: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8468;

    // 0x142ae759e: sub r15, rdx
    r15 = t217;

    // 0x142ae75a1: sub r15, rsi
    r15 = t218;

    // 0x142ae75a4: mov r9, qword ptr [rbp - 0x20]
    r9 = v9361;

    // 0x142ae75a8: imul r15, r9
    r15 = v10248;

    // 0x142ae75ac: add r15, rsi
    r15 = t219;

    // 0x142ae75af: add rdx, r15
    rdx = t220;

    // 0x142ae75b2: mov rsi, rdx
    rsi = v10270;

    // 0x142ae75b5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9552;

    // 0x142ae75b9: or rdx, qword ptr [rbp - 0x18]
    rdx = v10280;

    // 0x142ae75bd: or rdx, r14
    rdx = v10282;

    // 0x142ae75c0: neg r15
    r15 = t221;

    // 0x142ae75c3: imul r15, rdx
    r15 = t222;

    // 0x142ae75c7: add r15, rsi
    r15 = t223;

    // 0x142ae75ca: mov r14, r15
    r14 = v10308;

    // 0x142ae75cd: mov esi, dword ptr [rbp - 0x48]
    rsi = t224;

    // 0x142ae75da: imul rdi, rsi
    rdi = t225;

    // 0x142ae75de: mov r8, qword ptr [rbp - 0x68]
    r8 = v9198;

    // 0x142ae75e2: sub rsi, r8
    rsi = t226;

    // 0x142ae75e5: imul rsi, r12
    rsi = v10329;

    // 0x142ae75e9: sub rdi, r8
    rdi = t227;

    // 0x142ae75ec: sub rdi, rsi
    rdi = t228;

    // 0x142ae75f3: add rdi, rsi
    rdi = v10337;

    // 0x142ae75f6: add r8, rdi
    r8 = t229;

    // 0x142ae75f9: mov rsi, rdx
    rsi = v10289;

    // 0x142ae75fc: or rsi, r9
    rsi = t230;

    // 0x142ae75ff: neg rdi
    rdi = t231;

    // 0x142ae7602: imul rdi, rsi
    rdi = t232;

    // 0x142ae7606: add rdi, r8
    rdi = t233;

    // 0x142ae7613: mov r11, qword ptr [rbp - 0x30]
    r11 = v7180;

    // 0x142ae761a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8481;

    // 0x142ae7621: sub rbx, r8
    rbx = t234;

    // 0x142ae762e: add r9, rbx
    r9 = t235;

    // 0x142ae7631: mov r15, qword ptr [rbp - 0x80]
    r15 = v8960;

    // 0x142ae764f: mov r15, qword ptr [rbp - 0x38]
    r15 = v7182;

    // 0x142ae765e: setne dil
    rdi = t236;

    // 0x142ae7662: or dil, r11b
    rdi = t236;

    // 0x142ae7665: and dil, bl
    rdi = t237;

    // 0x142ae766c: or rdi, rsi
    rdi = v10379;

    // 0x142ae766f: imul rdi, r9
    rdi = t238;

    // 0x142ae7680: add r9, rdi
    r9 = t239;

    // 0x142ae7694: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7984;

    // 0x142ae769f: mov r9, qword ptr [rbp - 0x100]
    r9 = v7452;

    // 0x142ae76a6: sub r8, r9
    r8 = v10561;

    // 0x142ae76a9: imul r8, r12
    r8 = v10569;

    // 0x142ae76ad: sub rdi, r9
    rdi = v10563;

    // 0x142ae76b7: add rdi, r8
    rdi = v10577;

    // 0x142ae76ba: add r9, rdi
    r9 = v10601;

    // 0x142ae76c0: imul rdi, rsi
    rdi = t240;

    // 0x142ae76c4: add rdi, r9
    rdi = t241;

    // 0x142ae76ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8520;

    // 0x142ae76d5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8507;

    // 0x142ae76dc: sub rdi, rsi
    rdi = t242;

    // 0x142ae76df: imul rdi, rcx
    rdi = v10652;

    // 0x142ae76e3: sub r10, rsi
    r10 = t243;

    // 0x142ae76e6: sub r10, rdi
    r10 = t244;

    // 0x142ae76e9: mov r14, qword ptr [rbp - 0x20]
    r14 = v9361;

    // 0x142ae76ed: imul r10, r14
    r10 = v10672;

    // 0x142ae76f1: add r10, rdi
    r10 = t245;

    // 0x142ae76f4: add rsi, r10
    rsi = t246;

    // 0x142ae76f7: neg r10
    r10 = t247;

    // 0x142ae76fa: imul r10, rdx
    r10 = t248;

    // 0x142ae76fe: add r10, rsi
    r10 = t249;

    // 0x142ae7727: sub rdx, rcx
    rdx = v10747;

    // 0x142ae772a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9902;

    // 0x142ae7732: add rcx, qword ptr [rbp - 0x50]
    rcx = v8427;

    // 0x142ae7740: add rsi, rcx
    rsi = t250;

    // 0x142ae7743: add rsi, rdx
    rsi = v10773;

    // 0x142ae7757: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8576;

    // 0x142ae777a: lea rsi, [rdx + r8]
    rsi = v10814;

    // 0x142ae777e: imul rsi, r12
    rsi = v10816;

    // 0x142ae7796: sub rdx, rdi
    rdx = v10822;

    // 0x142ae77a6: imul r9, r14
    r9 = v10854;

    // 0x142ae77ba: imul r10, qword ptr [rbp - 0x10]
    r10 = t251;

    // 0x142ae77bf: sub rdx, r10
    rdx = t252;

    // 0x142ae77cc: add r11, rdx
    r11 = t253;

    // 0x142ae77d3: sub rdx, r11
    rdx = v10888;

    // 0x142ae77d6: add rdx, r8
    rdx = t254;

    // 0x142ae77de: add rcx, qword ptr [rbp - 0x108]
    rcx = v8004;

    // 0x142ae77e8: add rcx, rdi
    rcx = v10938;

    // 0x142ae77ee: add rcx, r10
    rcx = t255;

    // 0x142ae77f1: add rcx, r11
    rcx = v10962;

    // 0x142ae77f4: add rcx, rdx
    rcx = v10970;

    // 0x142ae7801: add rdx, rcx
    rdx = t256;

    // 0x142ae7804: add rdx, rax
    rdx = t257;

    // 0x142ae7807: mov r12, r15
    r12 = v10466;

    // 0x142ae7811: pop rbp
    rbp = v7153;

    // 0x14043548a: mov rsp, r12
    rsp = v11004;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10316;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10398;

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
    rsi = v6501;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10540;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10629;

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
    rdx = v10714;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14006b275: mov rsi, rdx
    rsi = v11088;

    // 0x14006b278: mov rdi, rcx
    rdi = v11032;

    // 0x14006b285: imul rdx, rax
    rdx = t258;

    // 0x14006b289: mov r14, rdx
    r14 = v11184;

    // 0x14006b28c: shr r14, 0x20
    r14 = t259;

    // 0x14006b290: mov rcx, rdx
    rcx = v11184;

    // 0x14006b293: shr rcx, 0x3c
    rcx = t260;

    // 0x14006b297: shr r14, cl
    r14 = t261;

    // 0x14006b29a: xor r14, rdx
    r14 = t262;

    // 0x14006b29d: imul r14, rax
    r14 = t263;

    // 0x14006b2a1: xor r14, rsi
    r14 = t264;

    // 0x14006b2ab: imul ebx, r14d, 0xfded863c
    rbx = t265;

    // 0x14006b2b8: xor eax, ebx
    rax = t265;

    // 0x14006b2bf: sete al
    rax = t266;

    // 0x14006b2c5: sete cl
    rcx = t267;

    // 0x14006b2c8: or cl, al
    rcx = t268;

    // 0x14006b30f: xor ebx, 0x51a32d5d
    rbx = t269;

    // 0x14006b31b: lea rcx, [rdi + 0xd0]
    rcx = t270;

    // 0x14006b32c: imul rax, r14
    rax = t271;

    // 0x14006b33a: xor rsi, rdx
    rsi = t272;

    // 0x14006b33d: xor rsi, rax
    rsi = t273;

    // 0x14006b340: mov ebx, 0xfffff
    rbx = 0xfffff;

    // 0x14006b345: mov r8, rcx
    r8 = v11296;

    // 0x14006b348: and r8, rbx
    r8 = t274;

    // 0x14006b34b: shr rcx, 0x14
    rcx = t275;

    // 0x14006b359: imul r15, r14
    r15 = t276;

    // 0x14006b364: sub rax, r15
    rax = t277;

    // 0x14006b367: mov rdx, rsi
    rdx = v11313;

    // 0x14006b36a: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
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
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048fd23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142010df0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142010e01: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412a2fde: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412a2ff1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1412a3009: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd5c7ba571e8fbad;

    // 0x1412a300f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2824;

    // 0x1412a3020: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1412a3026: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd5c7ba571e8fbae;

    // 0x1412a302f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x1412a3073: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe9e30a9fad02e803;

    // 0x1412a3087: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe9e30a9fad02e804;

    // 0x1412a308e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2956;

    // 0x1412a309f: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1412a30c9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8966a1fe84340b48;

    // 0x1412a30d2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3044;

    // 0x1412a30e7: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2880;

    // 0x1412a3162: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3216;

    // 0x1412a316d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3243;

    // 0x1412a3174: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a31b0: cmp rdi, r11
    *(bytes<0>*)<sym> = v3112;

    // 0x1412a31b6: cmp rcx, r11
    *(bytes<0>*)<sym> = v3154;

    // 0x1412a31d3: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a3201: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3465;

    // 0x1412a3243: mov ecx, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1412a327f: mov ecx, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1412a32c1: mov ecx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1412a32ed: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t365;
    *(uint8_t*)0x7fff001fed9e = t366;
    *(uint8_t*)0x7fff001fed9d = t367;
    *(uint8_t*)0x7fff001fed9c = t368;
    *(uint8_t*)0x7fff001fed9b = t369;
    *(uint8_t*)0x7fff001fed9a = t370;
    *(uint8_t*)0x7fff001fed99 = t371;
    *(uint64_t*)0x7fff001fed98 = v3672;

    // 0x1412a330a: mov ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x1412a332e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3831;

    // 0x1412a335d: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x1412a3376: cmp r11, rax
    *(bytes<0>*)<sym> = t374;

    // 0x1412a3383: and r12d, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x1412a3386: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t376;
    *(uint8_t*)0x7fff001feda6 = t377;
    *(uint8_t*)0x7fff001feda5 = t378;
    *(uint8_t*)0x7fff001feda4 = t379;
    *(uint8_t*)0x7fff001feda3 = t380;
    *(uint8_t*)0x7fff001feda2 = t381;
    *(uint8_t*)0x7fff001feda1 = t382;
    *(uint64_t*)0x7fff001feda0 = v3944;

    // 0x1412a3466: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4211;

    // 0x1412a3495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6a0f513dd8400ee7;

    // 0x1412a349c: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4288;

    // 0x1412a34bb: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4321;

    // 0x1412a34d6: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x1412a34f1: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4385;

    // 0x1412a3527: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4458;

    // 0x1412a361a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4755;

    // 0x1412a3622: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4768;

    // 0x1412a365c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4838;

    // 0x1412a3664: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t383;
    *(uint8_t*)0x7fff001fed76 = t384;
    *(uint8_t*)0x7fff001fed75 = t385;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint8_t*)0x7fff001fed73 = t387;
    *(uint8_t*)0x7fff001fed72 = t388;
    *(uint8_t*)0x7fff001fed71 = t389;
    *(uint64_t*)0x7fff001fed70 = v4851;

    // 0x1412a366f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t390;
    *(uint8_t*)0x7fff001fed6e = t391;
    *(uint8_t*)0x7fff001fed6d = t392;
    *(uint8_t*)0x7fff001fed6c = t393;
    *(uint8_t*)0x7fff001fed6b = t394;
    *(uint8_t*)0x7fff001fed6a = t395;
    *(uint8_t*)0x7fff001fed69 = t396;
    *(uint64_t*)0x7fff001fed68 = v4864;

    // 0x1412a3681: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t397;
    *(uint8_t*)0x7fff001fed66 = t398;
    *(uint8_t*)0x7fff001fed65 = t399;
    *(uint8_t*)0x7fff001fed64 = t400;
    *(uint8_t*)0x7fff001fed63 = t401;
    *(uint8_t*)0x7fff001fed62 = t402;
    *(uint8_t*)0x7fff001fed61 = t403;
    *(uint64_t*)0x7fff001fed60 = v4879;

    // 0x1412a368f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t404;
    *(uint8_t*)0x7fff001fed5e = t405;
    *(uint8_t*)0x7fff001fed5d = t406;
    *(uint8_t*)0x7fff001fed5c = t407;
    *(uint8_t*)0x7fff001fed5b = t408;
    *(uint8_t*)0x7fff001fed5a = t409;
    *(uint8_t*)0x7fff001fed59 = t410;
    *(uint64_t*)0x7fff001fed58 = v4892;

    // 0x1412a369d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1412a36ad: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed88 = v4922;

    // 0x1412a36ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf1a2026d88b94c10;

    // 0x1412a36fe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5025;

    // 0x1412a370c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5054;

    // 0x1412a3716: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t411;
    *(uint8_t*)0x7fff001fed7e = t412;
    *(uint8_t*)0x7fff001fed7d = t413;
    *(uint8_t*)0x7fff001fed7c = t414;
    *(uint8_t*)0x7fff001fed7b = t415;
    *(uint8_t*)0x7fff001fed7a = t416;
    *(uint8_t*)0x7fff001fed79 = t417;
    *(uint64_t*)0x7fff001fed78 = v4516;

    // 0x1412a37b2: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5117;

    // 0x1412a381f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5379;

    // 0x1412a3870: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x16481860955ea6b6;

    // 0x1412a3876: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5491;

    // 0x1412a38d8: mov dword ptr [r13 + rcx], r9d
    *(uint32_t*)0x7fff001fed88 = 0xc9e99638;

    // 0x1412a3923: mov word ptr [r9 + rcx], dx
    *(uint16_t*)0x7fff001fed88 = 0x8a38;

    // 0x1412a3961: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5727;

    // 0x1412a396f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5756;

    // 0x1412a39af: add qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = t425;

    // 0x1412a39b7: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t426;
    *(uint8_t*)0x7fff001fee46 = t427;
    *(uint8_t*)0x7fff001fee45 = t428;
    *(uint8_t*)0x7fff001fee44 = t429;
    *(uint8_t*)0x7fff001fee43 = t430;
    *(uint8_t*)0x7fff001fee42 = t431;
    *(uint8_t*)0x7fff001fee41 = t432;
    *(uint64_t*)0x7fff001fee40 = v5848;

    // 0x1412a3a04: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5948;

    // 0x1412a3a43: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6001;

    // 0x1412a3a5b: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6034;

    // 0x1412a3a73: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6067;

    // 0x1412a3a97: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6102;

    // 0x1412a3aa8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6122;

    // 0x1412a3b33: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v6299;

    // 0x1412a3b81: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
    *(uint64_t*)0x7fff001fee70 = v6414;

    // 0x1412a3bda: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v6501;

    // 0x1412a3c57: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v6663;

    // 0x1412a3cc6: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6814;

    // 0x1412a3d0a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v6889;

    // 0x1412a3d65: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7008;

    // 0x142ae6ba2: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v7153;

    // 0x142ae6bcf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x24b9e55b7074a049;

    // 0x142ae6be1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x24b9e55b7074a04a;

    // 0x142ae6bf6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4c47bba1d59b328c;

    // 0x142ae6bff: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7243;

    // 0x142ae6c0d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v7182;

    // 0x142ae6c1b: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4c47bba1d59b328b;

    // 0x142ae6c21: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ae6c2a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7224;

    // 0x142ae6c6a: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x4f50e5a0;

    // 0x142ae6c94: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xfdcfd00115ada6ec;

    // 0x142ae6ca4: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7426;

    // 0x142ae6cbf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7462;

    // 0x142ae6ccd: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xb8;
    *(uint8_t*)0x7fff001fee06 = 0x67;
    *(uint8_t*)0x7fff001fee05 = 0x21;
    *(uint8_t*)0x7fff001fee04 = 0x44;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xc;
    *(uint8_t*)0x7fff001fee01 = 0x75;
    *(uint64_t*)0x7fff001fee00 = v7180;

    // 0x142ae6d20: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7452;

    // 0x142ae6d9e: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v7733;

    // 0x142ae6dac: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7760;

    // 0x142ae6db6: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae6def: cmp r8, r10
    *(bytes<0>*)<sym> = v7629;

    // 0x142ae6df6: cmp rcx, r10
    *(bytes<0>*)<sym> = v7671;

    // 0x142ae6e1c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae6e4f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v8004;

    // 0x142ae6e5c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x94;
    *(uint8_t*)0x7fff001fed4e = 0xbc;
    *(uint8_t*)0x7fff001fed4d = 0xfb;
    *(uint8_t*)0x7fff001fed4c = 0xc1;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v7984;

    // 0x142ae6f6e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0xb2;
    *(uint64_t*)0x7fff001fed98 = v8346;

    // 0x142ae6fad: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t475;
    *(uint8_t*)0x7fff001fede6 = t476;
    *(uint8_t*)0x7fff001fede5 = t477;
    *(uint8_t*)0x7fff001fede4 = t478;
    *(uint8_t*)0x7fff001fede3 = t479;
    *(uint8_t*)0x7fff001fede2 = t480;
    *(uint8_t*)0x7fff001fede1 = t481;
    *(uint64_t*)0x7fff001fede0 = v8427;

    // 0x142ae6fb5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t482;
    *(uint8_t*)0x7fff001fed86 = t483;
    *(uint8_t*)0x7fff001fed85 = t484;
    *(uint8_t*)0x7fff001fed84 = t485;
    *(uint8_t*)0x7fff001fed83 = t486;
    *(uint8_t*)0x7fff001fed82 = t487;
    *(uint8_t*)0x7fff001fed81 = t488;
    *(uint64_t*)0x7fff001fed80 = v8440;

    // 0x142ae6fc4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t489;
    *(uint8_t*)0x7fff001fedee = t490;
    *(uint8_t*)0x7fff001feded = t491;
    *(uint8_t*)0x7fff001fedec = t492;
    *(uint8_t*)0x7fff001fedeb = t493;
    *(uint8_t*)0x7fff001fedea = t494;
    *(uint8_t*)0x7fff001fede9 = t495;
    *(uint64_t*)0x7fff001fede8 = v8455;

    // 0x142ae6fcf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v8468;

    // 0x142ae6fdd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = v8481;

    // 0x142ae6feb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t510;
    *(uint8_t*)0x7fff001fed8e = t511;
    *(uint8_t*)0x7fff001fed8d = t512;
    *(uint8_t*)0x7fff001fed8c = t513;
    *(uint8_t*)0x7fff001fed8b = t514;
    *(uint8_t*)0x7fff001fed8a = t515;
    *(uint8_t*)0x7fff001fed89 = t516;
    *(uint64_t*)0x7fff001fed88 = v8494;

    // 0x142ae6ff9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t517;
    *(uint8_t*)0x7fff001fed56 = t518;
    *(uint8_t*)0x7fff001fed55 = t519;
    *(uint8_t*)0x7fff001fed54 = t520;
    *(uint8_t*)0x7fff001fed53 = t521;
    *(uint8_t*)0x7fff001fed52 = t522;
    *(uint8_t*)0x7fff001fed51 = t523;
    *(uint64_t*)0x7fff001fed50 = v8507;

    // 0x142ae7007: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t524;
    *(uint8_t*)0x7fff001fed5e = t525;
    *(uint8_t*)0x7fff001fed5d = t526;
    *(uint8_t*)0x7fff001fed5c = t527;
    *(uint8_t*)0x7fff001fed5b = t528;
    *(uint8_t*)0x7fff001fed5a = t529;
    *(uint8_t*)0x7fff001fed59 = t530;
    *(uint64_t*)0x7fff001fed58 = v8520;

    // 0x142ae701b: mov dword ptr [rax + r12], ecx
    *(uint8_t*)0x7fff001fed23 = 0x4f;
    *(uint8_t*)0x7fff001fed22 = 0x50;
    *(uint8_t*)0x7fff001fed21 = 0xe5;
    *(uint8_t*)0x7fff001fed20 = 0xa0;
    *(uint32_t*)0x7fff001fed20 = 0x4f50e5a0;

    // 0x142ae7033: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1b89c3bb2b5b41e9;

    // 0x142ae7043: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8576;

    // 0x142ae70ee: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xc;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x9e;
    *(uint8_t*)0x7fff001fedac = 0x32;
    *(uint8_t*)0x7fff001fedab = 0x1e;
    *(uint8_t*)0x7fff001fedaa = 0xd9;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v8778;

    // 0x142ae710c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xa8;
    *(uint8_t*)0x7fff001feda6 = 0xfb;
    *(uint8_t*)0x7fff001feda5 = 0x9d;
    *(uint8_t*)0x7fff001feda4 = 0x86;
    *(uint8_t*)0x7fff001feda3 = 0xab;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0xa8;
    *(uint64_t*)0x7fff001feda0 = v8818;

    // 0x142ae7131: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8861;

    // 0x142ae7184: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x4b;
    *(uint8_t*)0x7fff001fedb6 = 0x5e;
    *(uint8_t*)0x7fff001fedb5 = 0x2d;
    *(uint8_t*)0x7fff001fedb4 = 0x2e;
    *(uint8_t*)0x7fff001fedb3 = 0x2;
    *(uint8_t*)0x7fff001fedb2 = 0x4d;
    *(uint8_t*)0x7fff001fedb1 = 0x89;
    *(uint64_t*)0x7fff001fedb0 = v8960;

    // 0x142ae7198: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8984;

    // 0x142ae71cb: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0x60;
    *(uint8_t*)0x7fff001fed95 = 0xde;
    *(uint8_t*)0x7fff001fed94 = 0x6a;
    *(uint8_t*)0x7fff001fed93 = 0x73;
    *(uint8_t*)0x7fff001fed92 = 0x27;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9057;

    // 0x142ae7222: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x142ae7254: mov ecx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x142ae7293: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x142ae72c8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9361;

    // 0x142ae72d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x12;
    *(uint8_t*)0x7fff001fedf6 = 0x11;
    *(uint8_t*)0x7fff001fedf5 = 0x66;
    *(uint8_t*)0x7fff001fedf4 = 0xba;
    *(uint8_t*)0x7fff001fedf3 = 0x55;
    *(uint8_t*)0x7fff001fedf2 = 0x42;
    *(uint8_t*)0x7fff001fedf1 = 0x1c;
    *(uint64_t*)0x7fff001fedf0 = v9374;

    // 0x142ae72e7: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t534;
    *(uint8_t*)0x7fff001fedce = t535;
    *(uint8_t*)0x7fff001fedcd = t536;
    *(uint8_t*)0x7fff001fedcc = t537;
    *(uint8_t*)0x7fff001fedcb = t538;
    *(uint8_t*)0x7fff001fedca = t539;
    *(uint8_t*)0x7fff001fedc9 = t540;
    *(uint64_t*)0x7fff001fedc8 = v9198;

    // 0x142ae7304: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x142ae7322: cmp r11, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x142ae734e: mov ecx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x142ae7353: movzx eax, bl
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x142ae7356: and edi, eax
    *(bytes<0>*)<sym> = t546;

    // 0x142ae7358: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v9552;

    // 0x142ae7369: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x15;
    *(uint8_t*)0x7fff001fedde = 0x99;
    *(uint8_t*)0x7fff001feddd = 0xda;
    *(uint8_t*)0x7fff001feddc = 0x8b;
    *(uint8_t*)0x7fff001feddb = 0xd;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x2a;
    *(uint64_t*)0x7fff001fedd8 = v9115;

    // 0x142ae73a6: mov ecx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x142ae73e3: mov ecx, edx
    *(bytes<0>*)<sym> = t555;

    // 0x142ae7423: mov ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x142ae7446: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t557;
    *(uint8_t*)0x7fff001fedd6 = t558;
    *(uint8_t*)0x7fff001fedd5 = t559;
    *(uint8_t*)0x7fff001fedd4 = t560;
    *(uint8_t*)0x7fff001fedd3 = t561;
    *(uint8_t*)0x7fff001fedd2 = t562;
    *(uint8_t*)0x7fff001fedd1 = t563;
    *(uint64_t*)0x7fff001fedd0 = v9848;

    // 0x142ae7470: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9902;

    // 0x142ae74b8: mov ecx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x142ae74d3: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x6;
    *(uint8_t*)0x7fff001ff009 = 0xb2;
    *(uint64_t*)0x7fff001ff008 = v9985;

    // 0x142ae74f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x142ae751f: mov ecx, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x142ae7569: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10091;

    // 0x142ae75cd: mov esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t567;

    // 0x142ae7653: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v10201;

    // 0x142ae7656: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v10316;

    // 0x142ae765a: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v10398;

    // 0x142ae7683: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v10540;

    // 0x142ae76c7: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v10629;

    // 0x142ae7701: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v10714;

    // 0x142ae7746: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v10781;

    // 0x14043548d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x140435492;

    // 0x14043549a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x14043549e;

    // 0x14006b26a: push r15
    *(uint8_t*)0x7fff001feff7 = t617;
    *(uint8_t*)0x7fff001feff6 = t618;
    *(uint8_t*)0x7fff001feff5 = t619;
    *(uint8_t*)0x7fff001feff4 = t620;
    *(uint8_t*)0x7fff001feff3 = t621;
    *(uint8_t*)0x7fff001feff2 = t622;
    *(uint8_t*)0x7fff001feff1 = t623;
    *(uint64_t*)0x7fff001feff0 = v11068;

    // 0x14006b26c: push r14
    *(uint8_t*)0x7fff001fefef = t624;
    *(uint8_t*)0x7fff001fefee = t625;
    *(uint8_t*)0x7fff001fefed = t626;
    *(uint8_t*)0x7fff001fefec = t627;
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint64_t*)0x7fff001fefe8 = v11044;

    // 0x14006b26e: push rsi
    *(uint8_t*)0x7fff001fefe7 = t631;
    *(uint8_t*)0x7fff001fefe6 = t632;
    *(uint8_t*)0x7fff001fefe5 = t633;
    *(uint8_t*)0x7fff001fefe4 = t634;
    *(uint8_t*)0x7fff001fefe3 = t635;
    *(uint8_t*)0x7fff001fefe2 = t636;
    *(uint8_t*)0x7fff001fefe1 = t637;
    *(uint64_t*)0x7fff001fefe0 = v11052;

    // 0x14006b26f: push rdi
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v11084;

    // 0x14006b270: push rbx
    *(uint8_t*)0x7fff001fefd7 = t645;
    *(uint8_t*)0x7fff001fefd6 = t646;
    *(uint8_t*)0x7fff001fefd5 = t647;
    *(uint8_t*)0x7fff001fefd4 = t648;
    *(uint8_t*)0x7fff001fefd3 = t649;
    *(uint8_t*)0x7fff001fefd2 = t650;
    *(uint8_t*)0x7fff001fefd1 = t651;
    *(uint64_t*)0x7fff001fefd0 = v11082;

    // 0x14006b2ab: imul ebx, r14d, 0xfded863c
    *(bytes<0>*)<sym> = t652;

    // 0x14006b2ba: cmp eax, 0x51a32d5d
    *(bytes<0>*)<sym> = t653;

    // 0x14006b2c2: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006b305: mov dword ptr [rdi + 0x188], 0
    *(uint8_t*)0x18b = 0x0;
    *(uint8_t*)0x18a = 0x0;
    *(uint8_t*)0x189 = 0x0;
    *(uint8_t*)0x188 = 0x0;
    *(uint32_t*)0x188 = 0x0;

    // 0x14006b30f: xor ebx, 0x51a32d5d
    *(bytes<0>*)<sym> = t654;

    // 0x14006b315: mov dword ptr [rdi + 0x18c], ebx
    *(uint8_t*)0x18f = t655;
    *(uint8_t*)0x18e = t656;
    *(uint8_t*)0x18d = t657;
    *(uint8_t*)0x18c = t658;
    *(uint32_t*)0x18c = v11281;

    // 0x14006b36a: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x6;
    *(uint8_t*)0x7fff001fefa9 = 0xb3;
    *(uint64_t*)0x7fff001fefa8 = 0x14006b36c;

    // 0xa65dd45a3d3d3834: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t659;
    *(uint8_t*)0xa65dd45a3d3d3834 = t659;

    // 0xa65dd45a3d3d3836: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t660;
    *(uint8_t*)0xa65dd45a3d3d3834 = t660;

    // 0xa65dd45a3d3d3838: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t661;
    *(uint8_t*)0xa65dd45a3d3d3834 = t661;

    // 0xa65dd45a3d3d383a: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t662;
    *(uint8_t*)0xa65dd45a3d3d3834 = t662;

    // 0xa65dd45a3d3d383c: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t663;
    *(uint8_t*)0xa65dd45a3d3d3834 = t663;

    // 0xa65dd45a3d3d383e: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t664;
    *(uint8_t*)0xa65dd45a3d3d3834 = t664;

    // 0xa65dd45a3d3d3840: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t665;
    *(uint8_t*)0xa65dd45a3d3d3834 = t665;

    // 0xa65dd45a3d3d3842: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t666;
    *(uint8_t*)0xa65dd45a3d3d3834 = t666;

    // 0xa65dd45a3d3d3844: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t667;
    *(uint8_t*)0xa65dd45a3d3d3834 = t667;

    // 0xa65dd45a3d3d3846: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t668;
    *(uint8_t*)0xa65dd45a3d3d3834 = t668;

    // 0xa65dd45a3d3d3848: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t669;
    *(uint8_t*)0xa65dd45a3d3d3834 = t669;

    // 0xa65dd45a3d3d384a: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t670;
    *(uint8_t*)0xa65dd45a3d3d3834 = t670;

    // 0xa65dd45a3d3d384c: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t671;
    *(uint8_t*)0xa65dd45a3d3d3834 = t671;

    // 0xa65dd45a3d3d384e: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t672;
    *(uint8_t*)0xa65dd45a3d3d3834 = t672;

    // 0xa65dd45a3d3d3850: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t673;
    *(uint8_t*)0xa65dd45a3d3d3834 = t673;

    // 0xa65dd45a3d3d3852: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t674;
    *(uint8_t*)0xa65dd45a3d3d3834 = t674;

    // 0xa65dd45a3d3d3854: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t675;
    *(uint8_t*)0xa65dd45a3d3d3834 = t675;

    // 0xa65dd45a3d3d3856: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t676;
    *(uint8_t*)0xa65dd45a3d3d3834 = t676;

    // 0xa65dd45a3d3d3858: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t677;
    *(uint8_t*)0xa65dd45a3d3d3834 = t677;

    // 0xa65dd45a3d3d385a: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t678;
    *(uint8_t*)0xa65dd45a3d3d3834 = t678;

    // 0xa65dd45a3d3d385c: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t679;
    *(uint8_t*)0xa65dd45a3d3d3834 = t679;

    // 0xa65dd45a3d3d385e: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t680;
    *(uint8_t*)0xa65dd45a3d3d3834 = t680;

    // 0xa65dd45a3d3d3860: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t681;
    *(uint8_t*)0xa65dd45a3d3d3834 = t681;

    // 0xa65dd45a3d3d3862: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t682;
    *(uint8_t*)0xa65dd45a3d3d3834 = t682;

    // 0xa65dd45a3d3d3864: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t683;
    *(uint8_t*)0xa65dd45a3d3d3834 = t683;

    // 0xa65dd45a3d3d3866: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t684;
    *(uint8_t*)0xa65dd45a3d3d3834 = t684;

    // 0xa65dd45a3d3d3868: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t685;
    *(uint8_t*)0xa65dd45a3d3d3834 = t685;

    // 0xa65dd45a3d3d386a: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t686;
    *(uint8_t*)0xa65dd45a3d3d3834 = t686;

    // 0xa65dd45a3d3d386c: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t687;
    *(uint8_t*)0xa65dd45a3d3d3834 = t687;

    // 0xa65dd45a3d3d386e: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t688;
    *(uint8_t*)0xa65dd45a3d3d3834 = t688;

    // 0xa65dd45a3d3d3870: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t689;
    *(uint8_t*)0xa65dd45a3d3d3834 = t689;

    // 0xa65dd45a3d3d3872: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t690;
    *(uint8_t*)0xa65dd45a3d3d3834 = t690;

    // 0xa65dd45a3d3d3874: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t691;
    *(uint8_t*)0xa65dd45a3d3d3834 = t691;

    // 0xa65dd45a3d3d3876: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t692;
    *(uint8_t*)0xa65dd45a3d3d3834 = t692;

    // 0xa65dd45a3d3d3878: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t693;
    *(uint8_t*)0xa65dd45a3d3d3834 = t693;

    // 0xa65dd45a3d3d387a: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t694;
    *(uint8_t*)0xa65dd45a3d3d3834 = t694;

    // 0xa65dd45a3d3d387c: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t695;
    *(uint8_t*)0xa65dd45a3d3d3834 = t695;

    // 0xa65dd45a3d3d387e: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t696;
    *(uint8_t*)0xa65dd45a3d3d3834 = t696;

    // 0xa65dd45a3d3d3880: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t697;
    *(uint8_t*)0xa65dd45a3d3d3834 = t697;

    // 0xa65dd45a3d3d3882: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t698;
    *(uint8_t*)0xa65dd45a3d3d3834 = t698;

    // 0xa65dd45a3d3d3884: add byte ptr [rax], al
    *(uint8_t*)0xa65dd45a3d3d3834 = t699;
    *(uint8_t*)0xa65dd45a3d3d3834 = t699;
```
