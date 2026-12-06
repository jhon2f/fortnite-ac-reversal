# Devirtualized pseudocode — chain driver_140435daa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435daa` |
| seed | `0x481cf58b566860b6` |
| insns_emulated | `1663` |
| expected_insns | `1602` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140491c8a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1465 |
| raw mem_writes | 1690 |
| stmts after lifting | 3155 |
| constant-only writes before fold | 1727 |
| constant-only writes after fold  | 1727 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 1138 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2776 ^ v2774)
    t2 = (v2778 * v2774)
    t3 = (v2789 >> 0x3c)
    t4 = (v2798 >> 0x20)
    t5 = (v2800 >> (zext<64>(extract<7:0>(v2791)) & 0x3f))
    t6 = (v2816 ^ v2814)
    t7 = (v2818 * v2814)
    t8 = (v2829 >> 0x3c)
    t9 = (v2838 >> 0x20)
   t10 = (v2840 >> (zext<64>(extract<7:0>(v2831)) & 0x3f))
   t11 = (v2807 ^ v2785)
   t12 = (v2854 * v2774)
   t13 = (v2847 ^ v2825)
   t14 = (v2865 * v2814)
   t15 = (v2861 ^ v2872)
   t16 = (v2883 + v2876)
   t17 = (v2895 ^ v2893)
   t18 = (v2897 * v2893)
   t19 = (v2908 >> 0x3c)
   t20 = (v2917 >> 0x20)
   t21 = (v2919 >> (zext<64>(extract<7:0>(v2910)) & 0x3f))
   t22 = (v2926 ^ v2904)
   t23 = (v2933 * v2893)
   t24 = (v2940 ^ v2872)
   t25 = (v2951 ^ v2944)
   t26 = (v2962 ^ v2960)
   t27 = (v2964 * v2960)
   t28 = (v2975 >> 0x3c)
   t29 = (v2984 >> 0x20)
   t30 = (v2986 >> (zext<64>(extract<7:0>(v2977)) & 0x3f))
   t31 = (v2993 ^ v2971)
   t32 = (v3000 * v2960)
   t33 = (v3007 ^ v2872)
   t34 = (v3018 ^ v3011)
   t35 = (v3020 | v2953)
   t36 = concat(0x0, ((v3039 == 1) ? 0x1 : 0x0))
   t37 = (v3045 ^ v3043)
   t38 = (v3047 * v3043)
   t39 = (v3058 >> 0x3c)
   t40 = (v3067 >> 0x20)
   t41 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t42 = (v3076 ^ v3054)
   t43 = (v3085 * v3043)
   t44 = (v3092 ^ v2872)
   t45 = concat(0x0, ((v3118 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3122)
   t47 = (v3123 * v2885)
   t48 = (v3162 - v3130)
   t49 = (v3512 - v3130)
   t50 = (v3529 - v3172)
   t51 = (v3545 + v3537)
   t52 = (v3130 + v3555)
   t53 = (v3557 + v3172)
   t54 = (v3573 + v3565)
   t55 = (v3604 * v3583)
   t56 = (v3610 + v3583)
   t57 = (v3646 * v2770)
   t58 = (v3652 + v2770)
   t59 = (v3589 + v2390)
   t60 = (v3745 + v3753)
   t61 = zext<?>(v4731)
   t62 = zext<?>(v4734)
   t63 = zext<?>(v4749)
   t64 = zext<?>(v4752)
   t65 = (v4760 >> 0x1a)
   t66 = zext<?>(v4771)
   t67 = zext<?>(v4774)
   t68 = concat(0x0, (((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4817)
   t70 = zext<?>(v4820)
   t71 = (v4821 << 0x1a)
   t72 = (v4753 | v4825)
   t73 = zext<?>(v4839)
   t74 = (v4847 >> 0x34)
   t75 = concat(0x0, (((~(v4876) & ~(v4880)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v4896 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4900)
   t78 = zext<?>(v4908)
   t79 = zext<?>(v4916)
   t80 = (v4917 << 0x34)
   t81 = (v4832 & v4932)
   t82 = (v4934 | v4925)
   t83 = (v4948 - v4941)
   t84 = (v4962 - v4941)
   t85 = zext<?>(v5428)
   t86 = zext<?>(v5439)
   t87 = concat(0x0, (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5471)
   t89 = zext<?>(v5480)
   t90 = (v5481 << 0x1a)
   t91 = (v5440 | v5491)
   t92 = zext<?>(v5505)
   t93 = concat(0x0, (((~(v5522) & ~(v5526)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5546)
   t96 = zext<?>(v5554)
   t97 = zext<?>(v5562)
   t98 = (v5563 << 0x34)
   t99 = (v5498 & v5578)
  t100 = (v5580 | v5571)
  t101 = (v5594 - v5587)
  t102 = (v5608 - v5587)
  t103 = (v5834 * v5836)
  t104 = (v5844 ^ v5842)
  t105 = (v5848 * v5842)
  t106 = (v5859 >> 0x3c)
  t107 = (v5868 >> 0x20)
  t108 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
  t109 = (v5877 ^ v5855)
  t110 = (v5893 ^ v5891)
  t111 = (v5895 * v5891)
  t112 = (v5906 >> 0x3c)
  t113 = (v5915 >> 0x20)
  t114 = (v5917 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
  t115 = (v5884 * v5842)
  t116 = (v5924 ^ v5902)
  t117 = (v5935 * v5891)
  t118 = (v5931 ^ v5942)
  t119 = (v5955 ^ v5953)
  t120 = (v5959 * v5953)
  t121 = (v5970 >> 0x3c)
  t122 = (v5979 >> 0x20)
  t123 = (v5981 >> (zext<64>(extract<7:0>(v5972)) & 0x3f))
  t124 = (v5995 + v5946)
  t125 = (v5988 ^ v5966)
  t126 = (v6005 * v5953)
  t127 = (v6012 ^ v5942)
  t128 = (v6023 ^ v6016)
  t129 = (v6034 ^ v6032)
  t130 = (v6047 * v6032)
  t131 = (v6058 >> 0x3c)
  t132 = (v6067 >> 0x20)
  t133 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
  t134 = (v6076 ^ v6054)
  t135 = (v6083 * v6032)
  t136 = (v6090 ^ v5942)
  t137 = (v6101 ^ v6094)
  t138 = (v6103 | v6025)
  t139 = concat(0x0, ((v6170 == 1) ? 0x1 : 0x0))
  t140 = (v6176 ^ v6174)
  t141 = (v6178 * v6174)
  t142 = (v6189 >> 0x3c)
  t143 = (v6198 >> 0x20)
  t144 = (v6200 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t145 = (v6207 ^ v6185)
  t146 = (v6214 * v6174)
  t147 = (v6221 ^ v5942)
  t148 = concat(0x0, ((v6240 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6246)
  t150 = (v6247 * v5997)
  t151 = (v6351 - v6258)
  t152 = (v6364 + 0xa8879)
  t153 = (v6386 - v6384)
  t154 = (v6396 + v6388)
  t155 = (v6408 ^ v6406)
  t156 = (v6410 * v6406)
  t157 = (v6421 >> 0x3c)
  t158 = (v6430 >> 0x20)
  t159 = (v6432 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t160 = (v6439 ^ v6417)
  t161 = (v6455 ^ v6453)
  t162 = (v6457 * v6453)
  t163 = (v6468 >> 0x3c)
  t164 = (v6477 >> 0x20)
  t165 = (v6479 >> (zext<64>(extract<7:0>(v6470)) & 0x3f))
  t166 = (v6446 * v6406)
  t167 = (v6486 ^ v6464)
  t168 = (v6497 * v6453)
  t169 = (v6504 ^ v6493)
  t170 = (v6517 ^ v6515)
  t171 = (v6519 * v6515)
  t172 = (v6530 >> 0x3c)
  t173 = (v6539 >> 0x20)
  t174 = (v6541 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t175 = (v6555 ^ v6508)
  t176 = (v6548 ^ v6526)
  t177 = (v6564 * v6515)
  t178 = (v6571 ^ v6493)
  t179 = (v6582 ^ v6575)
  t180 = (v6584 | v6557)
  t181 = (v6613 ^ v6611)
  t182 = (v6615 * v6611)
  t183 = (v6626 >> 0x3c)
  t184 = (v6635 >> 0x20)
  t185 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
  t186 = (v6644 ^ v6622)
  t187 = (v6651 * v6611)
  t188 = (v6658 ^ v6493)
  t189 = (v6691 ^ v6662)
  t190 = concat(0x0, ((v6705 == 1) ? 0x1 : 0x0))
  t191 = (v6700 | v6598)
  t192 = concat(0x0, ((v6721 == 0) ? 0x1 : 0x0))
  t193 = (v6838 - v6830)
  t194 = (v6848 + v6840)
  t195 = (v6870 - v6862)
  t196 = (v6884 ^ v6880)
  t197 = (v6886 * v6880)
  t198 = (v6897 >> 0x3c)
  t199 = (v6906 >> 0x20)
  t200 = (v6908 >> (zext<64>(extract<7:0>(v6899)) & 0x3f))
  t201 = (v6915 ^ v6893)
  t202 = (v6931 ^ v6929)
  t203 = (v6933 * v6929)
  t204 = (v6944 >> 0x3c)
  t205 = (v6953 >> 0x20)
  t206 = (v6955 >> (zext<64>(extract<7:0>(v6946)) & 0x3f))
  t207 = (v6922 * v6880)
  t208 = (v6962 ^ v6940)
  t209 = (v6973 * v6929)
  t210 = (v6969 ^ v6980)
  t211 = (v6993 ^ v6991)
  t212 = (v6995 * v6991)
  t213 = (v7006 >> 0x3c)
  t214 = (v7015 >> 0x20)
  t215 = (v7017 >> (zext<64>(extract<7:0>(v7008)) & 0x3f))
  t216 = (v7031 ^ v6984)
  t217 = (v7024 ^ v7002)
  t218 = (v7040 * v6991)
  t219 = (v7047 ^ v6980)
  t220 = (v7058 ^ v7051)
  t221 = (v7060 | v7033)
  t222 = concat(extract<63:8>(v7108), ((v7113 == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v7108), 0x0)
  t224 = (v7126 ^ v7124)
  t225 = (v7128 * v7124)
  t226 = (v7139 >> 0x3c)
  t227 = (v7148 >> 0x20)
  t228 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t229 = (v7157 ^ v7135)
  t230 = (v7164 * v7124)
  t231 = (v7171 ^ v6980)
  t232 = concat(0x0, ((v7190 == 1) ? 0x1 : 0x0))
  t233 = (v7220 * v6882)
  t234 = (v7241 * v7239)
  t235 = (v7247 * v6882)
  t236 = (v7253 * v6882)
  t237 = (v7222 ^ v7264)
  t238 = (v7266 * v7264)
  t239 = (v7277 >> 0x3c)
  t240 = (v7286 >> 0x20)
  t241 = (v7288 >> (zext<64>(extract<7:0>(v7279)) & 0x3f))
  t242 = (v7295 ^ v7273)
  t243 = (v7302 * v7264)
  t244 = (v7309 ^ v6980)
  t245 = (v7313 - v7328)
  t246 = (v7375 + v7367)
  t247 = (v7385 + v7328)
  t248 = (v7422 + v7447)
  t249 = (v7486 * v7482)
  t250 = (v7492 + v7488)
  t251 = (v7502 + v7478)
  t252 = (v7518 * v7484)
  t253 = (v7524 * v7484)
  t254 = (v7646 + v7243)
  t255 = (v7798 + v7790)
  t256 = (v7800 + v7774)
  t257 = concat(0x0, ((v8478 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v8482)
  t259 = zext<?>(v8485)
  t260 = zext<?>(v8493)
  t261 = zext<?>(v8503)
  t262 = zext<?>(v8520)
  t263 = zext<?>(v8528)
  t264 = concat(extract<63:8>(v8554), 0x1)
  t265 = zext<?>(v8611)
  t266 = (v8619 * v8435)
  t267 = (v8626 + v8433)
  t268 = (v8660 - v8653)
  t269 = (v8670 + v8662)
  t270 = (v8709 + v8703)
  t271 = (v8745 - v8738)
  t272 = (v8755 + v8747)
  t273 = (v8757 + v6311)
  t274 = (v8747 + v6812)
  t275 = (v8795 + v8793)
  t276 = (v8901 - v6258)
  t277 = (v8925 + v8917)
  t278 = (v8941 + v8939)
  t279 = (v8959 + v8951)
  t280 = (v9081 + v7457)
  t281 = zext<?>(v9195)
  t282 = zext<?>(v9256)
  t283 = zext<?>(v9347)
  t284 = zext<?>(v9408)
  t285 = zext<?>(v9439)
  t286 = zext<?>(v9470)
  t287 = zext<?>(v9651)
  t288 = zext<?>(v9742)
  t289 = zext<?>(v9803)
  t290 = zext<?>(v9894)
  t291 = (v9947 + v9945)
  t292 = (v9968 + v9945)
  t293 = (v9949 + 0x140003dc3)
  t294 = (v9997 + v9989)
  t295 = (v10015 ^ v10013)
  t296 = (v10017 * v10013)
  t297 = (v10028 >> 0x3c)
  t298 = (v10037 >> 0x20)
  t299 = (v10039 >> (zext<64>(extract<7:0>(v10030)) & 0x3f))
  t300 = (v10055 ^ v10053)
  t301 = (v10057 * v10053)
  t302 = (v10068 >> 0x3c)
  t303 = (v10077 >> 0x20)
  t304 = (v10079 >> (zext<64>(extract<7:0>(v10070)) & 0x3f))
  t305 = (v10046 ^ v10024)
  t306 = (v10093 * v10013)
  t307 = (v10086 ^ v10064)
  t308 = (v10104 * v10053)
  t309 = (v10100 ^ v10111)
  t310 = (v10122 + v10115)
  t311 = (v10134 ^ v10132)
  t312 = (v10136 * v10132)
  t313 = (v10147 >> 0x3c)
  t314 = (v10156 >> 0x20)
  t315 = (v10158 >> (zext<64>(extract<7:0>(v10149)) & 0x3f))
  t316 = (v10165 ^ v10143)
  t317 = (v10172 * v10132)
  t318 = (v10179 ^ v10111)
  t319 = (v10190 ^ v10183)
  t320 = (v10201 ^ v10199)
  t321 = (v10203 * v10199)
  t322 = (v10214 >> 0x3c)
  t323 = (v10223 >> 0x20)
  t324 = (v10225 >> (zext<64>(extract<7:0>(v10216)) & 0x3f))
  t325 = (v10232 ^ v10210)
  t326 = (v10239 * v10199)
  t327 = (v10246 ^ v10111)
  t328 = (v10257 ^ v10250)
  t329 = (v10259 | v10192)
  t330 = concat(0x0, ((v10278 == 1) ? 0x1 : 0x0))
  t331 = (v10284 ^ v10282)
  t332 = (v10286 * v10282)
  t333 = (v10297 >> 0x3c)
  t334 = (v10306 >> 0x20)
  t335 = (v10308 >> (zext<64>(extract<7:0>(v10299)) & 0x3f))
  t336 = (v10315 ^ v10293)
  t337 = (v10324 * v10282)
  t338 = (v10331 ^ v10111)
  t339 = concat(0x0, ((v10357 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v10361)
  t341 = (v10362 * v10124)
  t342 = concat(0x0, (((~(v10384) & ~(v10388)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v10392)
  t344 = zext<?>(v10401)
  t345 = (v10404 - v10369)
  t346 = (v10406 * v10402)
  t347 = (v10420 ^ v10418)
  t348 = (v10422 * v10418)
  t349 = (v10433 >> 0x3c)
  t350 = (v10442 >> 0x20)
  t351 = (v10444 >> (zext<64>(extract<7:0>(v10435)) & 0x3f))
  t352 = (v10460 ^ v10458)
  t353 = (v10462 * v10458)
  t354 = (v10473 >> 0x3c)
  t355 = (v10482 >> 0x20)
  t356 = (v10484 >> (zext<64>(extract<7:0>(v10475)) & 0x3f))
  t357 = (v10451 ^ v10429)
  t358 = (v10498 * v10418)
  t359 = (v10491 ^ v10469)
  t360 = (v10509 * v10458)
  t361 = (v10516 ^ v10505)
  t362 = (v10527 ^ v10520)
  t363 = (v10538 ^ v10536)
  t364 = (v10540 * v10536)
  t365 = (v10551 >> 0x3c)
  t366 = (v10560 >> 0x20)
  t367 = (v10562 >> (zext<64>(extract<7:0>(v10553)) & 0x3f))
  t368 = (v10569 ^ v10547)
  t369 = (v10576 * v10536)
  t370 = (v10583 ^ v10505)
  t371 = (v10594 ^ v10587)
  t372 = (v10596 | v10529)
  t373 = concat(extract<63:8>(v10603), ((v10608 == 1) ? 0x1 : 0x0))
  t374 = concat(0x0, ((((~(v10384) & ~(v10388)) == 1) ? 0x1 : 0x0) & ((v10608 == 1) ? 0x1 : 0x0)))
  t375 = (v10621 ^ v10619)
  t376 = (v10623 * v10619)
  t377 = (v10634 >> 0x3c)
  t378 = (v10643 >> 0x20)
  t379 = (v10645 >> (zext<64>(extract<7:0>(v10636)) & 0x3f))
  t380 = (v10652 ^ v10630)
  t381 = (v10659 * v10619)
  t382 = (v10666 ^ v10505)
  t383 = concat(0x0, ((v10692 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v10697)
  t385 = zext<?>(v10700)
  t386 = (v10011 ^ v10708)
  t387 = (v10710 * v10708)
  t388 = (v10721 >> 0x3c)
  t389 = (v10730 >> 0x20)
  t390 = (v10732 >> (zext<64>(extract<7:0>(v10723)) & 0x3f))
  t391 = (v10739 ^ v10717)
  t392 = (v10746 * v10708)
  t393 = (v10753 ^ v10505)
  t394 = (v10764 + v10757)
  t395 = (v10757 - v10369)
  t396 = (v10774 - v10414)
  t397 = (v10790 + v10782)
  t398 = (v10369 + v10800)
  t399 = (v10802 + v10414)
  t400 = (v10818 + v10810)
  t401 = (v10792 * v10701)
  t402 = (v10820 + v10830)
  t403 = (v10402 | v10701)
  t404 = (v10849 * v10828)
  t405 = (v10851 * v10842)
  t406 = (v10855 + v10828)
  t407 = (v10891 * v10009)
  t408 = (v10893 * v10842)
  t409 = (v10897 + v10009)
  t410 = (v10922 * v10842)
  t411 = (v10926 + v10867)
  t412 = (v10766 * v10701)
  t413 = (v10953 + v10800)
  t414 = (v10955 + v10949)
  t415 = (v10982 * v10842)
  t416 = (v10988 + v10984)
  t417 = (v10834 + 0x140003dc3)
  t418 = (v10990 + v10998)
  t419 = extract<63:56>(v2048)
  t420 = extract<55:48>(v2048)
  t421 = extract<47:40>(v2048)
  t422 = extract<39:32>(v2048)
  t423 = extract<31:24>(v2048)
  t424 = extract<23:16>(v2048)
  t425 = extract<15:8>(v2048)
  t426 = extract<63:56>(v2050)
  t427 = extract<55:48>(v2050)
  t428 = extract<47:40>(v2050)
  t429 = extract<39:32>(v2050)
  t430 = extract<31:24>(v2050)
  t431 = extract<23:16>(v2050)
  t432 = extract<15:8>(v2050)
  t433 = extract<63:56>(v2054)
  t434 = extract<55:48>(v2054)
  t435 = extract<47:40>(v2054)
  t436 = extract<39:32>(v2054)
  t437 = extract<31:24>(v2054)
  t438 = extract<23:16>(v2054)
  t439 = extract<15:8>(v2054)
  t440 = extract<63:56>(v2058)
  t441 = extract<55:48>(v2058)
  t442 = extract<47:40>(v2058)
  t443 = extract<39:32>(v2058)
  t444 = extract<31:24>(v2058)
  t445 = extract<23:16>(v2058)
  t446 = extract<15:8>(v2058)
  t447 = extract<63:56>(v2056)
  t448 = extract<55:48>(v2056)
  t449 = extract<47:40>(v2056)
  t450 = extract<39:32>(v2056)
  t451 = extract<31:24>(v2056)
  t452 = extract<23:16>(v2056)
  t453 = extract<15:8>(v2056)
  t454 = extract<63:56>(v2051)
  t455 = extract<55:48>(v2051)
  t456 = extract<47:40>(v2051)
  t457 = extract<39:32>(v2051)
  t458 = extract<31:24>(v2051)
  t459 = extract<23:16>(v2051)
  t460 = extract<15:8>(v2051)
  t461 = extract<63:56>(v2053)
  t462 = extract<55:48>(v2053)
  t463 = extract<47:40>(v2053)
  t464 = extract<39:32>(v2053)
  t465 = extract<31:24>(v2053)
  t466 = extract<23:16>(v2053)
  t467 = extract<15:8>(v2053)
  t468 = extract<63:56>(v2055)
  t469 = extract<55:48>(v2055)
  t470 = extract<47:40>(v2055)
  t471 = extract<39:32>(v2055)
  t472 = extract<31:24>(v2055)
  t473 = extract<23:16>(v2055)
  t474 = extract<15:8>(v2055)
  t475 = extract<63:56>(v2057)
  t476 = extract<55:48>(v2057)
  t477 = extract<47:40>(v2057)
  t478 = extract<39:32>(v2057)
  t479 = extract<31:24>(v2057)
  t480 = extract<23:16>(v2057)
  t481 = extract<15:8>(v2057)
  t482 = extract<63:56>(v2403)
  t483 = extract<55:48>(v2403)
  t484 = extract<47:40>(v2403)
  t485 = extract<39:32>(v2403)
  t486 = extract<31:24>(v2403)
  t487 = extract<23:16>(v2403)
  t488 = extract<15:8>(v2403)
  t489 = extract<63:56>(v2059)
  t490 = extract<55:48>(v2059)
  t491 = extract<47:40>(v2059)
  t492 = extract<39:32>(v2059)
  t493 = extract<31:24>(v2059)
  t494 = extract<23:16>(v2059)
  t495 = extract<15:8>(v2059)
  t496 = extract<63:56>(v2049)
  t497 = extract<55:48>(v2049)
  t498 = extract<47:40>(v2049)
  t499 = extract<39:32>(v2049)
  t500 = extract<31:24>(v2049)
  t501 = extract<23:16>(v2049)
  t502 = extract<15:8>(v2049)
  t503 = (v3096 - v3103)
  t504 = (extract<31:0>(v3120) & extract<31:0>(v3041))
  t505 = extract<63:56>(v3589)
  t506 = extract<55:48>(v3589)
  t507 = extract<47:40>(v3589)
  t508 = extract<39:32>(v3589)
  t509 = extract<31:24>(v3589)
  t510 = extract<23:16>(v3589)
  t511 = extract<15:8>(v3589)
  t512 = extract<63:56>(v3614)
  t513 = extract<55:48>(v3614)
  t514 = extract<47:40>(v3614)
  t515 = extract<39:32>(v3614)
  t516 = extract<31:24>(v3614)
  t517 = extract<23:16>(v3614)
  t518 = extract<15:8>(v3614)
  t519 = extract<63:56>(v3656)
  t520 = extract<55:48>(v3656)
  t521 = extract<47:40>(v3656)
  t522 = extract<39:32>(v3656)
  t523 = extract<31:24>(v3656)
  t524 = extract<23:16>(v3656)
  t525 = extract<15:8>(v3656)
  t526 = extract<63:56>(v3793)
  t527 = extract<55:48>(v3793)
  t528 = extract<47:40>(v3793)
  t529 = extract<39:32>(v3793)
  t530 = extract<31:24>(v3793)
  t531 = extract<23:16>(v3793)
  t532 = extract<15:8>(v3793)
  t533 = extract<63:56>(v3806)
  t534 = extract<55:48>(v3806)
  t535 = extract<47:40>(v3806)
  t536 = extract<39:32>(v3806)
  t537 = extract<31:24>(v3806)
  t538 = extract<23:16>(v3806)
  t539 = extract<15:8>(v3806)
  t540 = extract<63:56>(v4017)
  t541 = extract<55:48>(v4017)
  t542 = extract<47:40>(v4017)
  t543 = extract<39:32>(v4017)
  t544 = extract<31:24>(v4017)
  t545 = extract<23:16>(v4017)
  t546 = extract<15:8>(v4017)
  t547 = extract<63:56>(v4045)
  t548 = extract<55:48>(v4045)
  t549 = extract<47:40>(v4045)
  t550 = extract<39:32>(v4045)
  t551 = extract<31:24>(v4045)
  t552 = extract<23:16>(v4045)
  t553 = extract<15:8>(v4045)
  t554 = extract<31:0>(v4729)
  t555 = (v4731 & 0x3ffffff)
  t556 = extract<31:24>(v4734)
  t557 = extract<23:16>(v4734)
  t558 = extract<15:8>(v4734)
  t559 = extract<31:0>((v4705 + v4729))
  t560 = (v4749 & 0x3ffffff)
  t561 = extract<31:0>(v4764)
  t562 = (v4771 & 0x3ffffff)
  t563 = extract<31:24>(v4774)
  t564 = extract<23:16>(v4774)
  t565 = extract<15:8>(v4774)
  t566 = (0x1d5b1f2 - v4752)
  t567 = extract<31:0>((v4815 + v4764))
  t568 = extract<31:0>((v4818 + v4793))
  t569 = (v4820 & 0x3ffffff)
  t570 = (0x21 - v4839)
  t571 = (v4817 & 0x3ffffff)
  t572 = (extract<31:0>(v4898) & extract<31:0>(v4815))
  t573 = (v4900 | extract<31:0>(v4882))
  t574 = (v4908 + extract<31:0>(v4849))
  t575 = (extract<31:0>(v5426) + 0x85d5b1f2)
  t576 = (v5428 & 0x3ffffff)
  t577 = (v4734 - v5439)
  t578 = (0x21 + extract<31:0>(v5469))
  t579 = (extract<31:0>(v4764) + v5471)
  t580 = (v5480 & 0x3ffffff)
  t581 = (v4774 - v5505)
  t582 = (extract<31:0>(v5544) & extract<31:0>(v5469))
  t583 = (v5546 | extract<31:0>(v5528))
  t584 = (v5554 + extract<31:0>(v4849))
  t585 = extract<63:56>(v5957)
  t586 = extract<55:48>(v5957)
  t587 = extract<47:40>(v5957)
  t588 = extract<39:32>(v5957)
  t589 = extract<31:24>(v5957)
  t590 = extract<23:16>(v5957)
  t591 = extract<15:8>(v5957)
  t592 = (v6225 - v6232)
  t593 = (extract<31:0>(v6244) & extract<31:0>(v6172))
  t594 = extract<63:56>(v6258)
  t595 = extract<55:48>(v6258)
  t596 = extract<47:40>(v6258)
  t597 = extract<39:32>(v6258)
  t598 = extract<31:24>(v6258)
  t599 = extract<23:16>(v6258)
  t600 = extract<15:8>(v6258)
  t601 = extract<63:56>(v6591)
  t602 = extract<55:48>(v6591)
  t603 = extract<47:40>(v6591)
  t604 = extract<39:32>(v6591)
  t605 = extract<31:24>(v6591)
  t606 = extract<23:16>(v6591)
  t607 = extract<15:8>(v6591)
  t608 = ((v6705 == 1) ? 0x1 : 0x0)
  t609 = extract<31:0>(v6707)
  t610 = (v7175 - v7182)
  t611 = extract<63:56>(v7224)
  t612 = extract<55:48>(v7224)
  t613 = extract<47:40>(v7224)
  t614 = extract<39:32>(v7224)
  t615 = extract<31:24>(v7224)
  t616 = extract<23:16>(v7224)
  t617 = extract<15:8>(v7224)
  t618 = extract<63:56>(v7330)
  t619 = extract<55:48>(v7330)
  t620 = extract<47:40>(v7330)
  t621 = extract<39:32>(v7330)
  t622 = extract<31:24>(v7330)
  t623 = extract<23:16>(v7330)
  t624 = extract<15:8>(v7330)
  t625 = extract<63:56>(v7387)
  t626 = extract<55:48>(v7387)
  t627 = extract<47:40>(v7387)
  t628 = extract<39:32>(v7387)
  t629 = extract<31:24>(v7387)
  t630 = extract<23:16>(v7387)
  t631 = extract<15:8>(v7387)
  t632 = extract<63:56>(v7457)
  t633 = extract<55:48>(v7457)
  t634 = extract<47:40>(v7457)
  t635 = extract<39:32>(v7457)
  t636 = extract<31:24>(v7457)
  t637 = extract<23:16>(v7457)
  t638 = extract<15:8>(v7457)
  t639 = (v8482 & extract<31:0>(v8480))
  t640 = (v8485 | 0x1)
  t641 = (0x1 | v8493)
  t642 = (0x1 | v8503)
  t643 = (v8520 & 0x4d)
  t644 = extract<63:56>(v8554)
  t645 = extract<55:48>(v8554)
  t646 = extract<47:40>(v8554)
  t647 = extract<39:32>(v8554)
  t648 = extract<31:24>(v8554)
  t649 = extract<23:16>(v8554)
  t650 = extract<15:8>(v8554)
  t651 = extract<63:56>(v7627)
  t652 = extract<55:48>(v7627)
  t653 = extract<47:40>(v7627)
  t654 = extract<39:32>(v7627)
  t655 = extract<31:24>(v7627)
  t656 = extract<23:16>(v7627)
  t657 = extract<15:8>(v7627)
  t658 = extract<63:56>(v7886)
  t659 = extract<55:48>(v7886)
  t660 = extract<47:40>(v7886)
  t661 = extract<39:32>(v7886)
  t662 = extract<31:24>(v7886)
  t663 = extract<23:16>(v7886)
  t664 = extract<15:8>(v7886)
  t665 = (0x1 & v8528)
  t666 = extract<63:56>(v8630)
  t667 = extract<55:48>(v8630)
  t668 = extract<47:40>(v8630)
  t669 = extract<39:32>(v8630)
  t670 = extract<31:24>(v8630)
  t671 = extract<23:16>(v8630)
  t672 = extract<15:8>(v8630)
  t673 = extract<63:56>(v8717)
  t674 = extract<55:48>(v8717)
  t675 = extract<47:40>(v8717)
  t676 = extract<39:32>(v8717)
  t677 = extract<31:24>(v8717)
  t678 = extract<23:16>(v8717)
  t679 = extract<15:8>(v8717)
  t680 = extract<63:56>(v8969)
  t681 = extract<55:48>(v8969)
  t682 = extract<47:40>(v8969)
  t683 = extract<39:32>(v8969)
  t684 = extract<31:24>(v8969)
  t685 = extract<23:16>(v8969)
  t686 = extract<15:8>(v8969)
  t687 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8726, v8727, v8728, v8729, v8730, v8731, v8732, v8733)
  t688 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t689 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t690 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t691 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8639, v8640, v8641, v8642, v8643, v8644, v8645, v8646)
  t692 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t693 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t694 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t695 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v8579, v8580, v8581, v8582, v8583, v8584, v8585, v8586)
  t696 = concat(v8568, v8569, v8570, v8571, v8572, v8573, v8574, v8575, v8557, v8558, v8559, v8560, v8561, v8562, v8563, v8564)
  t697 = extract<63:56>(v9949)
  t698 = extract<55:48>(v9949)
  t699 = extract<47:40>(v9949)
  t700 = extract<39:32>(v9949)
  t701 = extract<31:24>(v9949)
  t702 = extract<23:16>(v9949)
  t703 = extract<15:8>(v9949)
  t704 = extract<63:56>(v9970)
  t705 = extract<55:48>(v9970)
  t706 = extract<47:40>(v9970)
  t707 = extract<39:32>(v9970)
  t708 = extract<31:24>(v9970)
  t709 = extract<23:16>(v9970)
  t710 = extract<15:8>(v9970)
  t711 = (v10335 - v10342)
  t712 = (extract<31:0>(v10359) & extract<31:0>(v10280))
  t713 = (v10322 - v10373)
  t714 = (extract<31:0>(v10322) & extract<31:0>(v10390))
  t715 = extract<7:0>(v10392)
  t716 = zext<?>(v10400)
  t717 = (v10670 - v10677)
  t718 = ((((~(v10384) & ~(v10388)) == 1) ? 0x1 : 0x0) & ((v10608 == 1) ? 0x1 : 0x0))
  t719 = zext<?>(v10696)
  t720 = (extract<31:0>(v10694) & v10697)
  t721 = extract<63:56>(v10834)
  t722 = extract<55:48>(v10834)
  t723 = extract<47:40>(v10834)
  t724 = extract<39:32>(v10834)
  t725 = extract<31:24>(v10834)
  t726 = extract<23:16>(v10834)
  t727 = extract<15:8>(v10834)
  t728 = extract<63:56>(v10859)
  t729 = extract<55:48>(v10859)
  t730 = extract<47:40>(v10859)
  t731 = extract<39:32>(v10859)
  t732 = extract<31:24>(v10859)
  t733 = extract<23:16>(v10859)
  t734 = extract<15:8>(v10859)
  t735 = extract<63:56>(v10901)
  t736 = extract<55:48>(v10901)
  t737 = extract<47:40>(v10901)
  t738 = extract<39:32>(v10901)
  t739 = extract<31:24>(v10901)
  t740 = extract<23:16>(v10901)
  t741 = extract<15:8>(v10901)
  t742 = extract<63:56>(v10930)
  t743 = extract<55:48>(v10930)
  t744 = extract<47:40>(v10930)
  t745 = extract<39:32>(v10930)
  t746 = extract<31:24>(v10930)
  t747 = extract<23:16>(v10930)
  t748 = extract<15:8>(v10930)
  t749 = extract<63:56>(v10963)
  t750 = extract<55:48>(v10963)
  t751 = extract<47:40>(v10963)
  t752 = extract<39:32>(v10963)
  t753 = extract<31:24>(v10963)
  t754 = extract<23:16>(v10963)
  t755 = extract<15:8>(v10963)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420e05ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14018be6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14018be73: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14018be85: mov r9, rax
    r9 = v2770;

    // 0x14018be88: xor r9, r8
    r9 = t1;

    // 0x14018be8b: imul r9, r8
    r9 = t2;

    // 0x14018be8f: mov rcx, r9
    rcx = v2785;

    // 0x14018be92: shr rcx, 0x3c
    rcx = t3;

    // 0x14018be96: mov rdi, r9
    rdi = v2785;

    // 0x14018be99: shr rdi, 0x20
    rdi = t4;

    // 0x14018be9d: shr rdi, cl
    rdi = t5;

    // 0x14018beaa: mov r11, rax
    r11 = v2770;

    // 0x14018bead: xor r11, r10
    r11 = t6;

    // 0x14018beb0: imul r11, r10
    r11 = t7;

    // 0x14018beb4: mov rcx, r11
    rcx = v2825;

    // 0x14018beb7: shr rcx, 0x3c
    rcx = t8;

    // 0x14018bebb: mov rsi, r11
    rsi = v2825;

    // 0x14018bebe: shr rsi, 0x20
    rsi = t9;

    // 0x14018bec2: shr rsi, cl
    rsi = t10;

    // 0x14018bec5: xor rdi, r9
    rdi = t11;

    // 0x14018bec8: imul rdi, r8
    rdi = t12;

    // 0x14018becc: xor rsi, r11
    rsi = t13;

    // 0x14018becf: imul rsi, r10
    rsi = t14;

    // 0x14018bed3: xor rdi, rsi
    rdi = t15;

    // 0x14018bee0: add r8, rdi
    r8 = t16;

    // 0x14018beed: mov r9, rax
    r9 = v2770;

    // 0x14018bef0: xor r9, rdi
    r9 = t17;

    // 0x14018bef3: imul r9, rdi
    r9 = t18;

    // 0x14018bef7: mov rcx, r9
    rcx = v2904;

    // 0x14018befa: shr rcx, 0x3c
    rcx = t19;

    // 0x14018befe: mov r10, r9
    r10 = v2904;

    // 0x14018bf01: shr r10, 0x20
    r10 = t20;

    // 0x14018bf05: shr r10, cl
    r10 = t21;

    // 0x14018bf08: xor r10, r9
    r10 = t22;

    // 0x14018bf0b: imul r10, rdi
    r10 = t23;

    // 0x14018bf0f: xor r10, rsi
    r10 = t24;

    // 0x14018bf1c: xor rdi, r10
    rdi = t25;

    // 0x14018bf29: mov r10, rax
    r10 = v2770;

    // 0x14018bf2c: xor r10, r9
    r10 = t26;

    // 0x14018bf2f: imul r10, r9
    r10 = t27;

    // 0x14018bf33: mov rcx, r10
    rcx = v2971;

    // 0x14018bf36: shr rcx, 0x3c
    rcx = t28;

    // 0x14018bf3a: mov r11, r10
    r11 = v2971;

    // 0x14018bf3d: shr r11, 0x20
    r11 = t29;

    // 0x14018bf41: shr r11, cl
    r11 = t30;

    // 0x14018bf44: xor r11, r10
    r11 = t31;

    // 0x14018bf47: imul r11, r9
    r11 = t32;

    // 0x14018bf4b: xor r11, rsi
    r11 = t33;

    // 0x14018bf58: xor rcx, r11
    rcx = t34;

    // 0x14018bf5d: or rcx, rdi
    rcx = t35;

    // 0x14018bf60: sete bl
    rbx = t36;

    // 0x14018bf6d: mov r9, rax
    r9 = v2770;

    // 0x14018bf70: xor r9, rdi
    r9 = t37;

    // 0x14018bf73: imul r9, rdi
    r9 = t38;

    // 0x14018bf77: mov rcx, r9
    rcx = v3054;

    // 0x14018bf7a: shr rcx, 0x3c
    rcx = t39;

    // 0x14018bf7e: mov r10, r9
    r10 = v3054;

    // 0x14018bf81: shr r10, 0x20
    r10 = t40;

    // 0x14018bf85: shr r10, cl
    r10 = t41;

    // 0x14018bf88: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14018bf90: xor r10, r9
    r10 = t42;

    // 0x14018bf93: imul r10, rdi
    r10 = t43;

    // 0x14018bf97: xor r10, rsi
    r10 = t44;

    // 0x14018bfa9: sete dil
    rdi = t45;

    // 0x14018bfad: and edi, ebx
    rdi = t46;

    // 0x14018bfaf: imul rdi, r8
    rdi = t47;

    // 0x14018bfd4: sub r8, rdi
    r8 = t48;

    // 0x14018bfd7: imul r8, rsi
    r8 = v3164;

    // 0x14018bfe5: mov r11, rdx
    r11 = v2772;

    // 0x14018bfe8: xor r11, r10
    r11 = v3176;

    // 0x14018bfef: mov rcx, r11
    rcx = v3187;

    // 0x14018bff6: mov r9, r11
    r9 = v3187;

    // 0x14018c00a: mov r15, rdx
    r15 = v2772;

    // 0x14018c00d: xor r15, r14
    r15 = v3216;

    // 0x14018c014: mov rcx, r15
    rcx = v3227;

    // 0x14018c01b: mov r13, r15
    r13 = v3227;

    // 0x14018c04d: mov r14, rdx
    r14 = v2772;

    // 0x14018c050: xor r14, r11
    r14 = v3294;

    // 0x14018c057: mov rcx, r14
    rcx = v3305;

    // 0x14018c05e: mov r15, r14
    r15 = v3305;

    // 0x14018c091: mov r11, rdx
    r11 = v2772;

    // 0x14018c094: xor r11, r10
    r11 = v3377;

    // 0x14018c09b: mov rcx, r11
    rcx = v3388;

    // 0x14018c0a2: mov r14, r11
    r14 = v3388;

    // 0x14018c0da: xor rdx, rbx
    rdx = v3463;

    // 0x14018c0e1: mov rcx, rdx
    rcx = v3472;

    // 0x14018c0e8: mov r11, rdx
    r11 = v3472;

    // 0x14018c109: sub r11, rdi
    r11 = t49;

    // 0x14018c10c: sub r11, r8
    r11 = t50;

    // 0x14018c119: add r9, r11
    r9 = t51;

    // 0x14018c11c: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x14018c120: add rdi, r11
    rdi = t52;

    // 0x14018c123: add rdi, r8
    rdi = t53;

    // 0x14018c130: add rcx, rdi
    rcx = t54;

    // 0x14018c133: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14018c13c: add rcx, r9
    rcx = v3575;

    // 0x14018c13f: or rsi, r10
    rsi = v3160;

    // 0x14018c14c: imul r8, rdi
    r8 = t55;

    // 0x14018c150: imul r8, rsi
    r8 = v3606;

    // 0x14018c154: add r8, rdi
    r8 = t56;

    // 0x14018c157: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14018c172: imul r8, rax
    r8 = t57;

    // 0x14018c176: imul r8, rsi
    r8 = v3648;

    // 0x14018c17a: add r8, rax
    r8 = t58;

    // 0x14018c190: imul rax, rsi
    rax = v3677;

    // 0x14018c1b0: add rax, rdx
    rax = v3710;

    // 0x14018c1c5: imul rax, rsi
    rax = v3737;

    // 0x14018c1d6: add rcx, qword ptr [r12 + 0xc0]
    rcx = t59;

    // 0x14018c1de: add rdx, rcx
    rdx = t60;

    // 0x14073056f: mov rbp, rsp
    rbp = v3771;

    // 0x140730579: mov rax, qword ptr [r12]
    rax = v3589;

    // 0x140730584: mov rax, qword ptr [r12 + 8]
    rax = v3614;

    // 0x14073058d: mov r9, qword ptr [r12 + 0x198]
    r9 = v3718;

    // 0x1407305b5: mov r8, rsi
    r8 = v3847;

    // 0x1407305bc: mov r11, qword ptr [r12 + 0xa8]
    r11 = v3685;

    // 0x1407305fd: mov rcx, r13
    rcx = v3922;

    // 0x14073064c: imul rdx, rax
    rdx = v3955;

    // 0x140730650: mov r8, rax
    r8 = v4009;

    // 0x140730653: mov rax, qword ptr [r12 + 0x30]
    rax = v3656;

    // 0x14073065c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140730664: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140730673: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140730693: mov rdx, r13
    rdx = v4078;

    // 0x1407306a6: imul rsi, r8
    rsi = v4098;

    // 0x1407306cf: mov r10, r9
    r10 = v3819;

    // 0x1407306d6: mov rcx, r13
    rcx = v4078;

    // 0x1407306ed: imul rdx, r8
    rdx = v4195;

    // 0x1407306f4: mov rsi, rdi
    rsi = v4030;

    // 0x140730704: mov rcx, qword ptr [rcx + rax]
    rcx = v3973;

    // 0x140730712: mov rdx, rcx
    rdx = v4227;

    // 0x140730715: mov r8, rcx
    r8 = v4227;

    // 0x14073071f: mov rcx, rdx
    rcx = v4242;

    // 0x140730726: mov rdi, rdx
    rdi = v4242;

    // 0x140730741: mov rdx, r8
    rdx = v4233;

    // 0x140730744: mov r9, r8
    r9 = v4233;

    // 0x14073074e: mov rcx, rdx
    rcx = v4295;

    // 0x140730755: mov r8, rdx
    r8 = v4295;

    // 0x14073077a: mov r11, rbx
    r11 = v4344;

    // 0x140730780: mov r15, rsi
    r15 = v4215;

    // 0x1407307c3: mov rdi, r9
    rdi = v4286;

    // 0x1407307d1: mov rcx, rdi
    rcx = v4443;

    // 0x1407307d8: mov r14, rdi
    r14 = v4443;

    // 0x140730823: mov rdi, r9
    rdi = v4286;

    // 0x14073082d: mov rcx, rdi
    rcx = v4558;

    // 0x140730834: mov r10, rdi
    r10 = v4558;

    // 0x14073087c: sub rsi, rcx
    rsi = v4657;

    // 0x140730882: add rax, rcx
    rax = v4673;

    // 0x140730885: mov r8, qword ptr [rbp - 8]
    r8 = v4015;

    // 0x140730889: imul rsi, r8
    rsi = v4665;

    // 0x1407308ad: mov rax, qword ptr [rbp - 0x58]
    rax = v4045;

    // 0x1407308b1: mov ecx, eax
    rcx = t61;

    // 0x1407308b3: and ecx, esi
    rcx = t62;

    // 0x1407308b8: lea ecx, [rdi + rax]
    rcx = t63;

    // 0x1407308bb: and ecx, esi
    rcx = t64;

    // 0x1407308bd: mov r15, rax
    r15 = v4729;

    // 0x1407308c0: mov r10, rax
    r10 = v4729;

    // 0x1407308c3: shr r15, 0x1a
    r15 = t65;

    // 0x1407308c7: mov eax, r15d
    rax = t66;

    // 0x1407308ca: and eax, esi
    rax = t67;

    // 0x1407308de: seta al
    rax = t68;

    // 0x1407308e1: lea edx, [rax + r15]
    rdx = t69;

    // 0x1407308e5: lea edi, [rdx + rsi]
    rdi = t70;

    // 0x1407308e8: mov r14d, edi
    r14 = t70;

    // 0x1407308eb: shl rdi, 0x1a
    rdi = t71;

    // 0x1407308ef: or rcx, rdi
    rcx = t72;

    // 0x1407308f2: and r14d, r13d
    r14 = t73;

    // 0x1407308f5: mov r13, r10
    r13 = v4762;

    // 0x1407308f8: shr r13, 0x34
    r13 = t74;

    // 0x140730909: seta r12b
    r12 = t75;

    // 0x140730915: sete sil
    rsi = t76;

    // 0x140730919: and esi, eax
    rsi = t77;

    // 0x14073091b: or esi, r12d
    rsi = t78;

    // 0x14073091e: add esi, r13d
    rsi = t79;

    // 0x140730921: shl rsi, 0x34
    rsi = t80;

    // 0x14073092f: and rcx, rax
    rcx = t81;

    // 0x140730932: or rcx, rsi
    rcx = t82;

    // 0x140730935: mov rax, rbx
    rax = v4344;

    // 0x140730938: sub rax, rcx
    rax = t83;

    // 0x140730946: sub rdx, rcx
    rdx = t84;

    // 0x140730949: add rcx, rax
    rcx = v4941;

    // 0x14073094c: sub rdx, rax
    rdx = v4964;

    // 0x14073094f: imul rdx, r8
    rdx = v4980;

    // 0x140730953: mov rax, qword ptr [rdx + rcx]
    rax = v3973;

    // 0x140730972: mov rsi, r8
    rsi = v5003;

    // 0x14073097c: mov rcx, rsi
    rcx = v5021;

    // 0x140730983: mov rax, rsi
    rax = v5021;

    // 0x14073099e: mov r14, r8
    r14 = v5003;

    // 0x1407309a8: mov rcx, r14
    rcx = v5072;

    // 0x1407309af: mov r10, r14
    r10 = v5072;

    // 0x1407309cd: mov r12, r8
    r12 = v5003;

    // 0x1407309db: mov rcx, r12
    rcx = v5141;

    // 0x1407309e2: mov r14, r12
    r14 = v5141;

    // 0x1407309f9: mov rax, rcx
    rax = v5172;

    // 0x140730a59: mov rcx, r8
    rcx = v5282;

    // 0x140730a60: mov rax, r8
    rax = v5282;

    // 0x140730a9d: sub rsi, r11
    rsi = v5365;

    // 0x140730aa7: add r14, r11
    r14 = v5392;

    // 0x140730aaa: mov r8, qword ptr [rbp - 8]
    r8 = v4015;

    // 0x140730aae: imul rsi, r8
    rsi = v5384;

    // 0x140730ac3: mov rax, qword ptr [rbp - 0x58]
    rax = v4045;

    // 0x140730ac7: add eax, ecx
    rax = t85;

    // 0x140730ace: and eax, edi
    rax = t86;

    // 0x140730ad8: seta dl
    rdx = t87;

    // 0x140730adb: add ecx, edx
    rcx = t88;

    // 0x140730add: add r15d, ecx
    r15 = t89;

    // 0x140730ae0: mov esi, r15d
    rsi = t89;

    // 0x140730ae3: shl r15, 0x1a
    r15 = t90;

    // 0x140730ae7: or rax, r15
    rax = t91;

    // 0x140730aea: and esi, edi
    rsi = t92;

    // 0x140730af1: seta dil
    rdi = t93;

    // 0x140730af9: sete sil
    rsi = t94;

    // 0x140730afd: and esi, edx
    rsi = t95;

    // 0x140730aff: or esi, edi
    rsi = t96;

    // 0x140730b01: add esi, r13d
    rsi = t97;

    // 0x140730b04: shl rsi, 0x34
    rsi = t98;

    // 0x140730b12: and rax, rcx
    rax = t99;

    // 0x140730b15: or rax, rsi
    rax = t100;

    // 0x140730b18: mov rcx, rbx
    rcx = v4344;

    // 0x140730b1b: sub rcx, rax
    rcx = t101;

    // 0x140730b29: sub rdx, rax
    rdx = t102;

    // 0x140730b2c: add rax, rcx
    rax = v5587;

    // 0x140730b2f: sub rdx, rcx
    rdx = v5610;

    // 0x140730b32: imul rdx, r8
    rdx = v5626;

    // 0x140730b36: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3819;

    // 0x140730b53: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3862;

    // 0x140730b88: mov rax, rdx
    rax = v5665;

    // 0x140730b99: lea r14, [rax + rbx]
    r14 = v5752;

    // 0x140730bae: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4286;

    // 0x140730bcf: mov r15, qword ptr [rbp - 0x68]
    r15 = v3881;

    // 0x140730bd7: add rcx, rdx
    rcx = v5811;

    // 0x140730be8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3806;

    // 0x140730bec: imul rcx, rbx
    rcx = t103;

    // 0x140730bfa: mov rax, rcx
    rax = v5838;

    // 0x140730bfd: mov r11, rcx
    r11 = v5838;

    // 0x140730c00: xor rax, rdx
    rax = t104;

    // 0x140730c03: imul rax, rdx
    rax = t105;

    // 0x140730c07: mov rcx, rax
    rcx = v5855;

    // 0x140730c0a: shr rcx, 0x3c
    rcx = t106;

    // 0x140730c0e: mov r8, rax
    r8 = v5855;

    // 0x140730c11: shr r8, 0x20
    r8 = t107;

    // 0x140730c15: shr r8, cl
    r8 = t108;

    // 0x140730c18: xor r8, rax
    r8 = t109;

    // 0x140730c25: mov r9, r11
    r9 = v5846;

    // 0x140730c28: xor r9, rsi
    r9 = t110;

    // 0x140730c2b: imul r9, rsi
    r9 = t111;

    // 0x140730c2f: mov rcx, r9
    rcx = v5902;

    // 0x140730c32: shr rcx, 0x3c
    rcx = t112;

    // 0x140730c36: mov rax, r9
    rax = v5902;

    // 0x140730c39: shr rax, 0x20
    rax = t113;

    // 0x140730c3d: shr rax, cl
    rax = t114;

    // 0x140730c40: imul r8, rdx
    r8 = t115;

    // 0x140730c44: xor rax, r9
    rax = t116;

    // 0x140730c47: imul rax, rsi
    rax = t117;

    // 0x140730c4b: xor r8, rax
    r8 = t118;

    // 0x140730c58: mov r9, r11
    r9 = v5846;

    // 0x140730c5b: mov r13, r11
    r13 = v5846;

    // 0x140730c5e: xor r9, rsi
    r9 = t119;

    // 0x140730c61: imul r9, rsi
    r9 = t120;

    // 0x140730c65: mov rcx, r9
    rcx = v5966;

    // 0x140730c68: shr rcx, 0x3c
    rcx = t121;

    // 0x140730c6c: mov r11, r9
    r11 = v5966;

    // 0x140730c6f: shr r11, 0x20
    r11 = t122;

    // 0x140730c73: shr r11, cl
    r11 = t123;

    // 0x140730c80: add rdx, r8
    rdx = t124;

    // 0x140730c83: xor r11, r9
    r11 = t125;

    // 0x140730c86: imul r11, rsi
    r11 = t126;

    // 0x140730c8a: xor r11, rax
    r11 = t127;

    // 0x140730c97: xor r9, r11
    r9 = t128;

    // 0x140730ca4: mov r8, r13
    r8 = v5957;

    // 0x140730cae: xor r8, rsi
    r8 = t129;

    // 0x140730cb1: imul r8, rsi
    r8 = t130;

    // 0x140730cb5: mov rcx, r8
    rcx = v6054;

    // 0x140730cb8: shr rcx, 0x3c
    rcx = t131;

    // 0x140730cbc: mov r11, r8
    r11 = v6054;

    // 0x140730cbf: shr r11, 0x20
    r11 = t132;

    // 0x140730cc3: shr r11, cl
    r11 = t133;

    // 0x140730cc6: xor r11, r8
    r11 = t134;

    // 0x140730cc9: imul r11, rsi
    r11 = t135;

    // 0x140730ccd: xor r11, rax
    r11 = t136;

    // 0x140730cda: xor rcx, r11
    rcx = t137;

    // 0x140730cef: sub rsi, r14
    rsi = v6127;

    // 0x140730d01: or rcx, r9
    rcx = t138;

    // 0x140730d04: sete r8b
    r8 = t139;

    // 0x140730d12: mov r9, r13
    r9 = v5957;

    // 0x140730d15: xor r9, rsi
    r9 = t140;

    // 0x140730d18: imul r9, rsi
    r9 = t141;

    // 0x140730d1c: mov rcx, r9
    rcx = v6185;

    // 0x140730d1f: shr rcx, 0x3c
    rcx = t142;

    // 0x140730d23: mov r11, r9
    r11 = v6185;

    // 0x140730d26: shr r11, 0x20
    r11 = t143;

    // 0x140730d2a: shr r11, cl
    r11 = t144;

    // 0x140730d2d: xor r11, r9
    r11 = t145;

    // 0x140730d30: imul r11, rsi
    r11 = t146;

    // 0x140730d34: xor r11, rax
    r11 = t147;

    // 0x140730d49: sete al
    rax = t148;

    // 0x140730d4c: and eax, r8d
    rax = t149;

    // 0x140730d4f: imul rax, rdx
    rax = t150;

    // 0x140730d53: mov rsi, rax
    rsi = v6254;

    // 0x140730d60: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5003;

    // 0x140730d6b: mov rcx, rdx
    rcx = v6271;

    // 0x140730d72: mov r8, rdx
    r8 = v6271;

    // 0x140730d8d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3819;

    // 0x140730da9: sub r14, rsi
    r14 = t151;

    // 0x140730dac: add r14, 0xa8879
    r14 = t152;

    // 0x140730db7: lea rax, [rsi + r14]
    rax = v6258;

    // 0x140730dbb: mov rcx, r8
    rcx = v6311;

    // 0x140730dbe: sub rcx, rax
    rcx = t153;

    // 0x140730dcb: add r13, rcx
    r13 = t154;

    // 0x140730dd8: mov r8, rbx
    r8 = v5836;

    // 0x140730ddb: xor r8, rsi
    r8 = t155;

    // 0x140730dde: imul r8, rsi
    r8 = t156;

    // 0x140730de2: mov rcx, r8
    rcx = v6417;

    // 0x140730de5: shr rcx, 0x3c
    rcx = t157;

    // 0x140730de9: mov rdx, r8
    rdx = v6417;

    // 0x140730dec: shr rdx, 0x20
    rdx = t158;

    // 0x140730df0: shr rdx, cl
    rdx = t159;

    // 0x140730df3: xor rdx, r8
    rdx = t160;

    // 0x140730e00: mov r10, rbx
    r10 = v5836;

    // 0x140730e03: xor r10, r9
    r10 = t161;

    // 0x140730e06: imul r10, r9
    r10 = t162;

    // 0x140730e0a: mov rcx, r10
    rcx = v6464;

    // 0x140730e0d: shr rcx, 0x3c
    rcx = t163;

    // 0x140730e11: mov r8, r10
    r8 = v6464;

    // 0x140730e14: shr r8, 0x20
    r8 = t164;

    // 0x140730e18: shr r8, cl
    r8 = t165;

    // 0x140730e1b: imul rdx, rsi
    rdx = t166;

    // 0x140730e1f: xor r8, r10
    r8 = t167;

    // 0x140730e22: imul r8, r9
    r8 = t168;

    // 0x140730e26: xor r8, rdx
    r8 = t169;

    // 0x140730e33: mov r9, rbx
    r9 = v5836;

    // 0x140730e36: xor r9, rsi
    r9 = t170;

    // 0x140730e39: imul r9, rsi
    r9 = t171;

    // 0x140730e3d: mov rcx, r9
    rcx = v6526;

    // 0x140730e40: shr rcx, 0x3c
    rcx = t172;

    // 0x140730e44: mov r10, r9
    r10 = v6526;

    // 0x140730e47: shr r10, 0x20
    r10 = t173;

    // 0x140730e4b: shr r10, cl
    r10 = t174;

    // 0x140730e58: xor rcx, r8
    rcx = t175;

    // 0x140730e5b: xor r10, r9
    r10 = t176;

    // 0x140730e5e: imul r10, rsi
    r10 = t177;

    // 0x140730e62: xor r10, rdx
    r10 = t178;

    // 0x140730e6f: xor rsi, r10
    rsi = t179;

    // 0x140730e72: or rsi, rcx
    rsi = t180;

    // 0x140730e75: mov r10, rsi
    r10 = v6591;

    // 0x140730e89: mov r8, rbx
    r8 = v5836;

    // 0x140730e8c: xor r8, rsi
    r8 = t181;

    // 0x140730e8f: imul r8, rsi
    r8 = t182;

    // 0x140730e93: mov rcx, r8
    rcx = v6622;

    // 0x140730e96: shr rcx, 0x3c
    rcx = t183;

    // 0x140730e9a: mov r9, r8
    r9 = v6622;

    // 0x140730e9d: shr r9, 0x20
    r9 = t184;

    // 0x140730ea1: shr r9, cl
    r9 = t185;

    // 0x140730ea4: xor r9, r8
    r9 = t186;

    // 0x140730ea7: imul r9, rsi
    r9 = t187;

    // 0x140730eab: xor r9, rdx
    r9 = t188;

    // 0x140730ec5: xor rcx, r9
    rcx = t189;

    // 0x140730ec8: sete sil
    rsi = t190;

    // 0x140730ed2: or rcx, r10
    rcx = t191;

    // 0x140730eda: setne cl
    rcx = t192;

    // 0x140730ee6: mov r10, rcx
    r10 = v6741;

    // 0x140730ef7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4286;

    // 0x140730f02: mov rcx, rsi
    rcx = v6772;

    // 0x140730f09: mov r8, rsi
    r8 = v6772;

    // 0x140730f22: add rax, r13
    rax = v6384;

    // 0x140730f25: mov rcx, r8
    rcx = v6812;

    // 0x140730f28: sub rcx, rax
    rcx = t193;

    // 0x140730f35: add r9, rcx
    r9 = t194;

    // 0x140730f3c: add rax, r9
    rax = v6830;

    // 0x140730f49: sub r8, rax
    r8 = t195;

    // 0x140730f56: mov r12, qword ptr [rbp - 0x80]
    r12 = v4017;

    // 0x140730f5a: mov rsi, r12
    rsi = v6882;

    // 0x140730f5d: xor rsi, rdx
    rsi = t196;

    // 0x140730f60: imul rsi, rdx
    rsi = t197;

    // 0x140730f64: mov rcx, rsi
    rcx = v6893;

    // 0x140730f67: shr rcx, 0x3c
    rcx = t198;

    // 0x140730f6b: mov rax, rsi
    rax = v6893;

    // 0x140730f6e: shr rax, 0x20
    rax = t199;

    // 0x140730f72: shr rax, cl
    rax = t200;

    // 0x140730f75: xor rax, rsi
    rax = t201;

    // 0x140730f82: mov r10, r12
    r10 = v6882;

    // 0x140730f85: xor r10, rsi
    r10 = t202;

    // 0x140730f88: imul r10, rsi
    r10 = t203;

    // 0x140730f8c: mov rcx, r10
    rcx = v6940;

    // 0x140730f8f: shr rcx, 0x3c
    rcx = t204;

    // 0x140730f93: mov r15, r10
    r15 = v6940;

    // 0x140730f96: shr r15, 0x20
    r15 = t205;

    // 0x140730f9a: shr r15, cl
    r15 = t206;

    // 0x140730f9d: imul rax, rdx
    rax = t207;

    // 0x140730fa1: xor r15, r10
    r15 = t208;

    // 0x140730fa4: imul r15, rsi
    r15 = t209;

    // 0x140730fa8: xor rax, r15
    rax = t210;

    // 0x140730fb5: mov rsi, r12
    rsi = v6882;

    // 0x140730fb8: xor rsi, rdx
    rsi = t211;

    // 0x140730fbb: imul rsi, rdx
    rsi = t212;

    // 0x140730fbf: mov rcx, rsi
    rcx = v7002;

    // 0x140730fc2: shr rcx, 0x3c
    rcx = t213;

    // 0x140730fc6: mov r10, rsi
    r10 = v7002;

    // 0x140730fc9: shr r10, 0x20
    r10 = t214;

    // 0x140730fcd: shr r10, cl
    r10 = t215;

    // 0x140730fda: xor rcx, rax
    rcx = t216;

    // 0x140730fdd: xor r10, rsi
    r10 = t217;

    // 0x140730fe0: imul r10, rdx
    r10 = t218;

    // 0x140730fe4: xor r10, r15
    r10 = t219;

    // 0x140730ff1: xor rax, r10
    rax = t220;

    // 0x140730ff4: mov rdx, r11
    rdx = v6329;

    // 0x140730fff: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3847;

    // 0x140731011: or rax, rcx
    rax = t221;

    // 0x140731014: sete al
    rax = t222;

    // 0x140731017: and al, sil
    rax = t223;

    // 0x140731024: mov rsi, r12
    rsi = v6882;

    // 0x140731027: xor rsi, rdx
    rsi = t224;

    // 0x14073102a: imul rsi, rdx
    rsi = t225;

    // 0x14073102e: mov rcx, rsi
    rcx = v7135;

    // 0x140731031: shr rcx, 0x3c
    rcx = t226;

    // 0x140731035: mov r10, rsi
    r10 = v7135;

    // 0x140731038: shr r10, 0x20
    r10 = t227;

    // 0x14073103c: shr r10, cl
    r10 = t228;

    // 0x14073103f: xor r10, rsi
    r10 = t229;

    // 0x140731042: imul r10, rdx
    r10 = t230;

    // 0x140731046: xor r10, r15
    r10 = t231;

    // 0x140731056: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6110;

    // 0x14073105a: lea rcx, [rcx + rdi]
    rcx = v5723;

    // 0x14073106a: sete bl
    rbx = t232;

    // 0x14073107c: mov rdi, r12
    rdi = v6882;

    // 0x14073107f: imul rax, r12
    rax = t233;

    // 0x140731094: mov r11, r12
    r11 = v6882;

    // 0x140731097: imul r11, rdx
    r11 = t234;

    // 0x1407310a5: imul rax, r12
    rax = t235;

    // 0x1407310ac: imul rdx, r12
    rdx = t236;

    // 0x1407310ba: xor rdi, r10
    rdi = t237;

    // 0x1407310bd: imul rdi, r10
    rdi = t238;

    // 0x1407310c1: mov rcx, rdi
    rcx = v7273;

    // 0x1407310c4: shr rcx, 0x3c
    rcx = t239;

    // 0x1407310c8: mov rsi, rdi
    rsi = v7273;

    // 0x1407310cb: shr rsi, 0x20
    rsi = t240;

    // 0x1407310cf: shr rsi, cl
    rsi = t241;

    // 0x1407310d2: xor rsi, rdi
    rsi = t242;

    // 0x1407310d5: imul rsi, r10
    rsi = t243;

    // 0x1407310d9: xor rsi, r15
    rsi = t244;

    // 0x1407310dc: add r13, r14
    r13 = v6380;

    // 0x1407310df: mov r10, qword ptr [rbp - 0x30]
    r10 = v6258;

    // 0x1407310e3: sub rsi, r10
    rsi = t245;

    // 0x1407310ea: mov rcx, rsi
    rcx = v7330;

    // 0x1407310ed: sub rcx, r13
    rcx = v7349;

    // 0x1407310f0: sub rcx, r9
    rcx = v7351;

    // 0x1407310f3: sub rcx, r8
    rcx = v7359;

    // 0x140731100: add rdi, rcx
    rdi = t246;

    // 0x140731103: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3793;

    // 0x14073110a: add rcx, r10
    rcx = t247;

    // 0x140731111: add r13, rcx
    r13 = v7387;

    // 0x140731114: add r13, r9
    r13 = v7406;

    // 0x140731117: add r13, r8
    r13 = v7414;

    // 0x14073111a: mov r14, rbx
    r14 = v7213;

    // 0x140731132: add r13, rcx
    r13 = t248;

    // 0x140731135: add r13, rdi
    r13 = v7449;

    // 0x140731158: mov r10, qword ptr [rbp - 0x10]
    r10 = v3806;

    // 0x14073115c: mov r13, r10
    r13 = v7484;

    // 0x14073115f: imul r13, r8
    r13 = t249;

    // 0x140731163: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4045;

    // 0x140731167: lea r9, [rsi + r13]
    r9 = t250;

    // 0x14073116b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6333;

    // 0x140731173: sub r13, r9
    r13 = v7488;

    // 0x140731176: add r13, rcx
    r13 = t251;

    // 0x140731183: imul rcx, r10
    rcx = t252;

    // 0x14073118a: imul r8, r10
    r8 = t253;

    // 0x14073118e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5957;

    // 0x140731195: add rdi, r9
    rdi = v7535;

    // 0x140731198: mov rbx, qword ptr [rbp - 8]
    rbx = v6669;

    // 0x1407311a0: add r9, r13
    r9 = v7547;

    // 0x1407311a3: sub rcx, r9
    rcx = v7520;

    // 0x1407311a6: sub r8, r9
    r8 = v7531;

    // 0x1407311a9: add r13, rdi
    r13 = v7537;

    // 0x1407311ac: mov r15, qword ptr [rbp - 0x28]
    r15 = v6741;

    // 0x1407311b4: sub r8, rcx
    r8 = v7567;

    // 0x1407311b7: add r13, rcx
    r13 = v7575;

    // 0x1407311ba: or r14, qword ptr [rbp - 0x40]
    r14 = v7091;

    // 0x1407311c6: add r13, r8
    r13 = v7597;

    // 0x1407311ee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5003;

    // 0x1407311f2: mov r9, rdi
    r9 = v7656;

    // 0x1407311fc: mov rcx, r9
    rcx = v7667;

    // 0x140731203: mov r10, r9
    r10 = v7667;

    // 0x140731221: mov rcx, rdi
    rcx = v7712;

    // 0x140731228: mov r12, rdi
    r12 = v7712;

    // 0x14073125b: add r14, r11
    r14 = t254;

    // 0x140731262: sub r11, r14
    r11 = v7243;

    // 0x14073126f: add r9, r11
    r9 = t255;

    // 0x140731272: add r9, r8
    r9 = t256;

    // 0x140731275: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7224;

    // 0x14073127c: add rcx, r14
    rcx = v7816;

    // 0x140731283: add r14, r9
    r14 = v7826;

    // 0x140731286: sub rax, r14
    rax = v7249;

    // 0x140731289: sub rdx, r14
    rdx = v7260;

    // 0x14073128c: add r9, rcx
    r9 = v7818;

    // 0x140731293: sub rdx, rax
    rdx = v7846;

    // 0x140731296: add r9, rax
    r9 = v7854;

    // 0x14073129e: add r9, rdx
    r9 = v7874;

    // 0x1407312a1: mov r10, rsi
    r10 = v7496;

    // 0x1407312a4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3862;

    // 0x1407312b9: mov rsi, r10
    rsi = v7898;

    // 0x1407312c0: add rsi, qword ptr [rbp - 0xf8]
    rsi = v5667;

    // 0x1407312fa: mov rax, qword ptr [rbp - 0x50]
    rax = v4286;

    // 0x1407312fe: mov r11, rax
    r11 = v7942;

    // 0x140731308: mov rcx, r11
    rcx = v7953;

    // 0x14073130f: mov r8, r11
    r8 = v7953;

    // 0x14073132a: mov rcx, rax
    rcx = v7991;

    // 0x140731331: mov r12, rax
    r12 = v7991;

    // 0x140731366: add r14, r10
    r14 = v7932;

    // 0x14073136e: add rsi, r14
    rsi = v7910;

    // 0x1407313a4: mov rax, rdi
    rax = v7896;

    // 0x1407313ab: mov r11, rcx
    r11 = v8060;

    // 0x1407313bf: mov r15, qword ptr [rbp - 0x78]
    r15 = v5815;

    // 0x1407313c3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6143;

    // 0x1407313ca: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7194;

    // 0x1407313e4: mov r8, qword ptr [rbp - 0x90]
    r8 = v3862;

    // 0x1407313eb: mov r11, r8
    r11 = v8243;

    // 0x14073143d: sub r10, r14
    r10 = v7920;

    // 0x140731440: mov r11, r8
    r11 = v8243;

    // 0x140731451: add rax, r10
    rax = v8353;

    // 0x140731454: add r11, r10
    r11 = v8373;

    // 0x140731457: mov r15, qword ptr [rbp - 0x28]
    r15 = v6741;

    // 0x14073145f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8080;

    // 0x140731463: add rcx, rax
    rcx = v8399;

    // 0x140731466: sub r11, rax
    r11 = v8385;

    // 0x140731469: mov r14, qword ptr [rbp - 0x10]
    r14 = v7605;

    // 0x140731471: add r11, rcx
    r11 = v8401;

    // 0x140731474: mov r8, qword ptr [rbp - 0x128]
    r8 = v4032;

    // 0x14073147b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4286;

    // 0x14073149f: sete dl
    rdx = t257;

    // 0x1407314a2: mov edi, dword ptr [rbp - 0x9c]
    rdi = t258;

    // 0x1407314a8: and edi, edx
    rdi = t259;

    // 0x1407314aa: or edi, ebx
    rdi = t260;

    // 0x1407314b2: or edx, edi
    rdx = t261;

    // 0x1407314c2: or r10d, edx
    r10 = t262;

    // 0x1407314c5: and r10d, ecx
    r10 = t263;

    // 0x1407314c8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5338;

    // 0x1407314dd: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1407314e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7457;

    // 0x1407314fe: setne cl
    rcx = t264;

    // 0x140731506: and ecx, r10d
    rcx = t265;

    // 0x140731509: or rcx, r14
    rcx = v8612;

    // 0x14073150c: imul rcx, r8
    rcx = t266;

    // 0x140731510: add rcx, rsi
    rcx = t267;

    // 0x140731525: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3819;

    // 0x14073152c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4045;

    // 0x140731530: sub rsi, rcx
    rsi = t268;

    // 0x14073153d: add rdx, rsi
    rdx = t269;

    // 0x140731540: or rax, r14
    rax = v8458;

    // 0x140731543: or rax, r15
    rax = v8680;

    // 0x140731546: mov r8, qword ptr [rbp - 8]
    r8 = v6669;

    // 0x14073154a: or rax, r8
    rax = v8687;

    // 0x14073154d: imul rax, rdx
    rax = v8672;

    // 0x14073155e: add rdx, rax
    rdx = t270;

    // 0x140731576: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3793;

    // 0x14073157d: sub rdx, rax
    rdx = t271;

    // 0x14073158a: add rcx, rdx
    rcx = t272;

    // 0x14073158d: add rcx, qword ptr [rbp - 0x100]
    rcx = t273;

    // 0x140731594: add rdx, qword ptr [rbp - 0x70]
    rdx = t274;

    // 0x14073159c: sub rdx, rcx
    rdx = v8773;

    // 0x14073159f: mov rsi, rdx
    rsi = v8785;

    // 0x1407315ac: add rdx, rsi
    rdx = t275;

    // 0x1407315c3: sub rsi, rcx
    rsi = v8818;

    // 0x1407315c6: sub rsi, rdx
    rsi = v8826;

    // 0x1407315d6: add rcx, rax
    rcx = v8738;

    // 0x1407315d9: add rcx, rdx
    rcx = v8852;

    // 0x1407315ed: add rax, rdi
    rax = v8870;

    // 0x1407315ff: sub rax, qword ptr [rbp - 0x30]
    rax = t276;

    // 0x140731608: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7330;

    // 0x14073160c: sub rdx, rax
    rdx = v8915;

    // 0x140731619: add rcx, rdx
    rcx = t277;

    // 0x140731624: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4215;

    // 0x14073162b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7387;

    // 0x14073162f: add rsi, rdx
    rsi = t278;

    // 0x140731632: add rsi, rax
    rsi = v8943;

    // 0x14073163f: add rax, rsi
    rax = t279;

    // 0x140731642: add rax, rcx
    rax = v8961;

    // 0x140731657: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6333;

    // 0x14073166d: mov rsi, r8
    rsi = v8694;

    // 0x140731670: or rsi, r15
    rsi = v8393;

    // 0x14073167d: add rcx, rdi
    rcx = v9011;

    // 0x14073168b: sub rdi, rsi
    rdi = v8998;

    // 0x140731698: add rcx, rdi
    rcx = v9041;

    // 0x14073169f: add rax, rdx
    rax = v8939;

    // 0x1407316a2: add rax, rsi
    rax = v9055;

    // 0x1407316a5: add rax, rcx
    rax = v9063;

    // 0x1407316b5: add rcx, qword ptr [rbp - 0x18]
    rcx = t280;

    // 0x1407316c0: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v8882;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8969;

    // 0x14038d534: mov rsp, r12
    rsp = v8552;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;

    // 0x14038d56b: mov r12, rsp
    r12 = v9917;

    // 0x14278dfcf: mov rax, qword ptr [r12]
    rax = v8554;

    // 0x14278dfdd: add rcx, rax
    rcx = t291;

    // 0x14278dfee: add rdx, rax
    rdx = t292;

    // 0x14278dff9: add rcx, qword ptr [r12 + 0xc0]
    rcx = t293;

    // 0x14278e00b: add rax, rcx
    rax = t294;

    // 0x14018be6e: mov rax, qword ptr [r12 + 0x30]
    rax = v7886;

    // 0x14018be73: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8630;

    // 0x14018be85: mov r9, rax
    r9 = v10009;

    // 0x14018be88: xor r9, r8
    r9 = t295;

    // 0x14018be8b: imul r9, r8
    r9 = t296;

    // 0x14018be8f: mov rcx, r9
    rcx = v10024;

    // 0x14018be92: shr rcx, 0x3c
    rcx = t297;

    // 0x14018be96: mov rdi, r9
    rdi = v10024;

    // 0x14018be99: shr rdi, 0x20
    rdi = t298;

    // 0x14018be9d: shr rdi, cl
    rdi = t299;

    // 0x14018beaa: mov r11, rax
    r11 = v10009;

    // 0x14018bead: xor r11, r10
    r11 = t300;

    // 0x14018beb0: imul r11, r10
    r11 = t301;

    // 0x14018beb4: mov rcx, r11
    rcx = v10064;

    // 0x14018beb7: shr rcx, 0x3c
    rcx = t302;

    // 0x14018bebb: mov rsi, r11
    rsi = v10064;

    // 0x14018bebe: shr rsi, 0x20
    rsi = t303;

    // 0x14018bec2: shr rsi, cl
    rsi = t304;

    // 0x14018bec5: xor rdi, r9
    rdi = t305;

    // 0x14018bec8: imul rdi, r8
    rdi = t306;

    // 0x14018becc: xor rsi, r11
    rsi = t307;

    // 0x14018becf: imul rsi, r10
    rsi = t308;

    // 0x14018bed3: xor rdi, rsi
    rdi = t309;

    // 0x14018bee0: add r8, rdi
    r8 = t310;

    // 0x14018beed: mov r9, rax
    r9 = v10009;

    // 0x14018bef0: xor r9, rdi
    r9 = t311;

    // 0x14018bef3: imul r9, rdi
    r9 = t312;

    // 0x14018bef7: mov rcx, r9
    rcx = v10143;

    // 0x14018befa: shr rcx, 0x3c
    rcx = t313;

    // 0x14018befe: mov r10, r9
    r10 = v10143;

    // 0x14018bf01: shr r10, 0x20
    r10 = t314;

    // 0x14018bf05: shr r10, cl
    r10 = t315;

    // 0x14018bf08: xor r10, r9
    r10 = t316;

    // 0x14018bf0b: imul r10, rdi
    r10 = t317;

    // 0x14018bf0f: xor r10, rsi
    r10 = t318;

    // 0x14018bf1c: xor rdi, r10
    rdi = t319;

    // 0x14018bf29: mov r10, rax
    r10 = v10009;

    // 0x14018bf2c: xor r10, r9
    r10 = t320;

    // 0x14018bf2f: imul r10, r9
    r10 = t321;

    // 0x14018bf33: mov rcx, r10
    rcx = v10210;

    // 0x14018bf36: shr rcx, 0x3c
    rcx = t322;

    // 0x14018bf3a: mov r11, r10
    r11 = v10210;

    // 0x14018bf3d: shr r11, 0x20
    r11 = t323;

    // 0x14018bf41: shr r11, cl
    r11 = t324;

    // 0x14018bf44: xor r11, r10
    r11 = t325;

    // 0x14018bf47: imul r11, r9
    r11 = t326;

    // 0x14018bf4b: xor r11, rsi
    r11 = t327;

    // 0x14018bf58: xor rcx, r11
    rcx = t328;

    // 0x14018bf5d: or rcx, rdi
    rcx = t329;

    // 0x14018bf60: sete bl
    rbx = t330;

    // 0x14018bf6d: mov r9, rax
    r9 = v10009;

    // 0x14018bf70: xor r9, rdi
    r9 = t331;

    // 0x14018bf73: imul r9, rdi
    r9 = t332;

    // 0x14018bf77: mov rcx, r9
    rcx = v10293;

    // 0x14018bf7a: shr rcx, 0x3c
    rcx = t333;

    // 0x14018bf7e: mov r10, r9
    r10 = v10293;

    // 0x14018bf81: shr r10, 0x20
    r10 = t334;

    // 0x14018bf85: shr r10, cl
    r10 = t335;

    // 0x14018bf88: mov rcx, qword ptr [r12 + 0x198]
    rcx = v9970;

    // 0x14018bf90: xor r10, r9
    r10 = t336;

    // 0x14018bf93: imul r10, rdi
    r10 = t337;

    // 0x14018bf97: xor r10, rsi
    r10 = t338;

    // 0x14018bfa9: sete dil
    rdi = t339;

    // 0x14018bfad: and edi, ebx
    rdi = t340;

    // 0x14018bfaf: imul rdi, r8
    rdi = t341;

    // 0x14018bfc2: seta bl
    rbx = t342;

    // 0x14018bfc5: and ecx, ebx
    rcx = t343;

    // 0x14018bfc7: movzx esi, cl
    rsi = t344;

    // 0x14018bfd4: sub r8, rdi
    r8 = t345;

    // 0x14018bfd7: imul r8, rsi
    r8 = t346;

    // 0x14018bfe5: mov r11, rdx
    r11 = v10011;

    // 0x14018bfe8: xor r11, r10
    r11 = t347;

    // 0x14018bfeb: imul r11, r10
    r11 = t348;

    // 0x14018bfef: mov rcx, r11
    rcx = v10429;

    // 0x14018bff2: shr rcx, 0x3c
    rcx = t349;

    // 0x14018bff6: mov r9, r11
    r9 = v10429;

    // 0x14018bff9: shr r9, 0x20
    r9 = t350;

    // 0x14018bffd: shr r9, cl
    r9 = t351;

    // 0x14018c00a: mov r15, rdx
    r15 = v10011;

    // 0x14018c00d: xor r15, r14
    r15 = t352;

    // 0x14018c010: imul r15, r14
    r15 = t353;

    // 0x14018c014: mov rcx, r15
    rcx = v10469;

    // 0x14018c017: shr rcx, 0x3c
    rcx = t354;

    // 0x14018c01b: mov r13, r15
    r13 = v10469;

    // 0x14018c01e: shr r13, 0x20
    r13 = t355;

    // 0x14018c022: shr r13, cl
    r13 = t356;

    // 0x14018c025: xor r9, r11
    r9 = t357;

    // 0x14018c028: imul r9, r10
    r9 = t358;

    // 0x14018c02c: xor r13, r15
    r13 = t359;

    // 0x14018c02f: imul r13, r14
    r13 = t360;

    // 0x14018c033: xor r13, r9
    r13 = t361;

    // 0x14018c040: xor r10, r13
    r10 = t362;

    // 0x14018c04d: mov r14, rdx
    r14 = v10011;

    // 0x14018c050: xor r14, r11
    r14 = t363;

    // 0x14018c053: imul r14, r11
    r14 = t364;

    // 0x14018c057: mov rcx, r14
    rcx = v10547;

    // 0x14018c05a: shr rcx, 0x3c
    rcx = t365;

    // 0x14018c05e: mov r15, r14
    r15 = v10547;

    // 0x14018c061: shr r15, 0x20
    r15 = t366;

    // 0x14018c065: shr r15, cl
    r15 = t367;

    // 0x14018c068: xor r15, r14
    r15 = t368;

    // 0x14018c06b: imul r15, r11
    r15 = t369;

    // 0x14018c06f: xor r15, r9
    r15 = t370;

    // 0x14018c07c: xor rcx, r15
    rcx = t371;

    // 0x14018c07f: or rcx, r10
    rcx = t372;

    // 0x14018c082: sete cl
    rcx = t373;

    // 0x14018c085: and bl, cl
    rbx = t374;

    // 0x14018c091: mov r11, rdx
    r11 = v10011;

    // 0x14018c094: xor r11, r10
    r11 = t375;

    // 0x14018c097: imul r11, r10
    r11 = t376;

    // 0x14018c09b: mov rcx, r11
    rcx = v10630;

    // 0x14018c09e: shr rcx, 0x3c
    rcx = t377;

    // 0x14018c0a2: mov r14, r11
    r14 = v10630;

    // 0x14018c0a5: shr r14, 0x20
    r14 = t378;

    // 0x14018c0a9: shr r14, cl
    r14 = t379;

    // 0x14018c0ac: xor r14, r11
    r14 = t380;

    // 0x14018c0af: imul r14, r10
    r14 = t381;

    // 0x14018c0b3: xor r14, r9
    r14 = t382;

    // 0x14018c0c6: sete r10b
    r10 = t383;

    // 0x14018c0ca: movzx ecx, bl
    rcx = t384;

    // 0x14018c0cd: and r10d, ecx
    r10 = t385;

    // 0x14018c0da: xor rdx, rbx
    rdx = t386;

    // 0x14018c0dd: imul rdx, rbx
    rdx = t387;

    // 0x14018c0e1: mov rcx, rdx
    rcx = v10717;

    // 0x14018c0e4: shr rcx, 0x3c
    rcx = t388;

    // 0x14018c0e8: mov r11, rdx
    r11 = v10717;

    // 0x14018c0eb: shr r11, 0x20
    r11 = t389;

    // 0x14018c0ef: shr r11, cl
    r11 = t390;

    // 0x14018c0f2: xor r11, rdx
    r11 = t391;

    // 0x14018c0f5: imul r11, rbx
    r11 = t392;

    // 0x14018c0f9: xor r11, r9
    r11 = t393;

    // 0x14018c106: add rdx, r11
    rdx = t394;

    // 0x14018c109: sub r11, rdi
    r11 = t395;

    // 0x14018c10c: sub r11, r8
    r11 = t396;

    // 0x14018c119: add r9, r11
    r9 = t397;

    // 0x14018c11c: mov r11, qword ptr [r12]
    r11 = v9949;

    // 0x14018c120: add rdi, r11
    rdi = t398;

    // 0x14018c123: add rdi, r8
    rdi = t399;

    // 0x14018c130: add rcx, rdi
    rcx = t400;

    // 0x14018c133: mov rdi, qword ptr [r12 + 8]
    rdi = v7627;

    // 0x14018c138: imul r9, r10
    r9 = t401;

    // 0x14018c13c: add rcx, r9
    rcx = t402;

    // 0x14018c13f: or rsi, r10
    rsi = t403;

    // 0x14018c14c: imul r8, rdi
    r8 = t404;

    // 0x14018c150: imul r8, rsi
    r8 = t405;

    // 0x14018c154: add r8, rdi
    r8 = t406;

    // 0x14018c172: imul r8, rax
    r8 = t407;

    // 0x14018c176: imul r8, rsi
    r8 = t408;

    // 0x14018c17a: add r8, rax
    r8 = t409;

    // 0x14018c190: imul rax, rsi
    rax = t410;

    // 0x14018c194: add rax, rdi
    rax = t411;

    // 0x14018c19f: imul rdx, r10
    rdx = t412;

    // 0x14018c1ad: add rax, r11
    rax = t413;

    // 0x14018c1b0: add rax, rdx
    rax = t414;

    // 0x14018c1c5: imul rax, rsi
    rax = t415;

    // 0x14018c1d3: add rdx, rax
    rdx = t416;

    // 0x14018c1d6: add rcx, qword ptr [r12 + 0xc0]
    rcx = t417;

    // 0x14018c1de: add rdx, rcx
    rdx = t418;

    // 0x140491c7a: mov rsp, r12
    rsp = v9926;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10859;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10901;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8630;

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
    rdx = v8717;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140491c8a: ret
    rsp = 0x7fff001ff050;

    // 0x140435db2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x140435db7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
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
    *(uint8_t*)0x7fff001fee77 = t426;
    *(uint8_t*)0x7fff001fee76 = t427;
    *(uint8_t*)0x7fff001fee75 = t428;
    *(uint8_t*)0x7fff001fee74 = t429;
    *(uint8_t*)0x7fff001fee73 = t430;
    *(uint8_t*)0x7fff001fee72 = t431;
    *(uint8_t*)0x7fff001fee71 = t432;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t433;
    *(uint8_t*)0x7fff001fee96 = t434;
    *(uint8_t*)0x7fff001fee95 = t435;
    *(uint8_t*)0x7fff001fee94 = t436;
    *(uint8_t*)0x7fff001fee93 = t437;
    *(uint8_t*)0x7fff001fee92 = t438;
    *(uint8_t*)0x7fff001fee91 = t439;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t440;
    *(uint8_t*)0x7fff001feece = t441;
    *(uint8_t*)0x7fff001feecd = t442;
    *(uint8_t*)0x7fff001feecc = t443;
    *(uint8_t*)0x7fff001feecb = t444;
    *(uint8_t*)0x7fff001feeca = t445;
    *(uint8_t*)0x7fff001feec9 = t446;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t447;
    *(uint8_t*)0x7fff001fee26 = t448;
    *(uint8_t*)0x7fff001fee25 = t449;
    *(uint8_t*)0x7fff001fee24 = t450;
    *(uint8_t*)0x7fff001fee23 = t451;
    *(uint8_t*)0x7fff001fee22 = t452;
    *(uint8_t*)0x7fff001fee21 = t453;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t461;
    *(uint8_t*)0x7fff001fef3e = t462;
    *(uint8_t*)0x7fff001fef3d = t463;
    *(uint8_t*)0x7fff001fef3c = t464;
    *(uint8_t*)0x7fff001fef3b = t465;
    *(uint8_t*)0x7fff001fef3a = t466;
    *(uint8_t*)0x7fff001fef39 = t467;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t468;
    *(uint8_t*)0x7fff001fef46 = t469;
    *(uint8_t*)0x7fff001fef45 = t470;
    *(uint8_t*)0x7fff001fef44 = t471;
    *(uint8_t*)0x7fff001fef43 = t472;
    *(uint8_t*)0x7fff001fef42 = t473;
    *(uint8_t*)0x7fff001fef41 = t474;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t475;
    *(uint8_t*)0x7fff001fef66 = t476;
    *(uint8_t*)0x7fff001fef65 = t477;
    *(uint8_t*)0x7fff001fef64 = t478;
    *(uint8_t*)0x7fff001fef63 = t479;
    *(uint8_t*)0x7fff001fef62 = t480;
    *(uint8_t*)0x7fff001fef61 = t481;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t482;
    *(uint8_t*)0x7fff001fef96 = t483;
    *(uint8_t*)0x7fff001fef95 = t484;
    *(uint8_t*)0x7fff001fef94 = t485;
    *(uint8_t*)0x7fff001fef93 = t486;
    *(uint8_t*)0x7fff001fef92 = t487;
    *(uint8_t*)0x7fff001fef91 = t488;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t489;
    *(uint8_t*)0x7fff001fef9e = t490;
    *(uint8_t*)0x7fff001fef9d = t491;
    *(uint8_t*)0x7fff001fef9c = t492;
    *(uint8_t*)0x7fff001fef9b = t493;
    *(uint8_t*)0x7fff001fef9a = t494;
    *(uint8_t*)0x7fff001fef99 = t495;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140435dc1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420e05bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420e05cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14018bfa6: cmp r10, rsi
    *(bytes<0>*)<sym> = t503;

    // 0x14018bfad: and edi, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x14018bfbf: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x8a8ad89725debf2;

    // 0x14018c0c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8087499f476f1af5;

    // 0x14018c15f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v3589;

    // 0x14018c163: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v3614;

    // 0x14018c17d: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v3656;

    // 0x14018c197: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v3685;

    // 0x14018c1b3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v3718;

    // 0x14073056e: push rbp
    *(uint8_t*)0x7fff001fee37 = t475;
    *(uint8_t*)0x7fff001fee36 = t476;
    *(uint8_t*)0x7fff001fee35 = t477;
    *(uint8_t*)0x7fff001fee34 = t478;
    *(uint8_t*)0x7fff001fee33 = t479;
    *(uint8_t*)0x7fff001fee32 = t480;
    *(uint8_t*)0x7fff001fee31 = t481;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14073057d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t526;
    *(uint8_t*)0x7fff001fed76 = t527;
    *(uint8_t*)0x7fff001fed75 = t528;
    *(uint8_t*)0x7fff001fed74 = t529;
    *(uint8_t*)0x7fff001fed73 = t530;
    *(uint8_t*)0x7fff001fed72 = t531;
    *(uint8_t*)0x7fff001fed71 = t532;
    *(uint64_t*)0x7fff001fed70 = v3793;

    // 0x140730589: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v3806;

    // 0x1407305ae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78243f0d981a5bd4;

    // 0x1407305b8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3847;

    // 0x1407305d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbba0ee7548e480ec;

    // 0x1407305d7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3881;

    // 0x1407305e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbba0ee7548e480eb;

    // 0x1407305f0: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140730600: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x19;
    *(uint8_t*)0x7fff001feda6 = 0xa2;
    *(uint8_t*)0x7fff001feda5 = 0x8;
    *(uint8_t*)0x7fff001feda4 = 0x94;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v3862;

    // 0x140730658: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t540;
    *(uint8_t*)0x7fff001fedb6 = t541;
    *(uint8_t*)0x7fff001fedb5 = t542;
    *(uint8_t*)0x7fff001fedb4 = t543;
    *(uint8_t*)0x7fff001fedb3 = t544;
    *(uint8_t*)0x7fff001fedb2 = t545;
    *(uint8_t*)0x7fff001fedb1 = t546;
    *(uint64_t*)0x7fff001fedb0 = v4017;

    // 0x14073066c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4032;

    // 0x14073067b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t547;
    *(uint8_t*)0x7fff001fedde = t548;
    *(uint8_t*)0x7fff001feddd = t549;
    *(uint8_t*)0x7fff001feddc = t550;
    *(uint8_t*)0x7fff001feddb = t551;
    *(uint8_t*)0x7fff001fedda = t552;
    *(uint8_t*)0x7fff001fedd9 = t553;
    *(uint64_t*)0x7fff001fedd8 = v4045;

    // 0x14073067f: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed98 = v3992;

    // 0x1407306aa: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4015;

    // 0x1407306be: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed9f = 0xb1;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0x3b;
    *(uint8_t*)0x7fff001fed9c = 0xfa;
    *(uint8_t*)0x7fff001fed9b = 0x85;
    *(uint8_t*)0x7fff001fed9a = 0xd5;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v3973;

    // 0x1407306d2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x54;
    *(uint8_t*)0x7fff001fee16 = 0x45;
    *(uint8_t*)0x7fff001fee15 = 0x5;
    *(uint8_t*)0x7fff001fee14 = 0x3a;
    *(uint8_t*)0x7fff001fee13 = 0xf2;
    *(uint8_t*)0x7fff001fee12 = 0xd1;
    *(uint8_t*)0x7fff001fee11 = 0xce;
    *(uint64_t*)0x7fff001fee10 = v3819;

    // 0x1407306d9: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4078;

    // 0x140730783: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4215;

    // 0x1407307a9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe0a6522a6371631e;

    // 0x1407307af: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1407307c6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xb1;
    *(uint8_t*)0x7fff001fede6 = 0xd0;
    *(uint8_t*)0x7fff001fede5 = 0x3b;
    *(uint8_t*)0x7fff001fede4 = 0xfa;
    *(uint8_t*)0x7fff001fede3 = 0x85;
    *(uint8_t*)0x7fff001fede2 = 0xd5;
    *(uint8_t*)0x7fff001fede1 = 0xb1;
    *(uint64_t*)0x7fff001fede0 = v4286;

    // 0x1407307ec: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4331;

    // 0x1407307fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x49f4078430b782fa;

    // 0x140730802: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x140730816: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140730854: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7fac677f6058c653;

    // 0x14073085a: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x140730868: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14073089d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4705;

    // 0x1407308b1: mov ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1407308b3: and ecx, esi
    *(bytes<0>*)<sym> = t555;

    // 0x1407308b5: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint32_t*)0x7fff001fee00 = v4734;

    // 0x1407308b8: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t559;

    // 0x1407308bb: and ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1407308c7: mov eax, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x1407308ca: and eax, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1407308cc: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint32_t*)0x7fff001fedf8 = v4774;

    // 0x1407308dc: cmp edx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1407308e1: lea edx, [rax + r15]
    *(bytes<0>*)<sym> = t567;

    // 0x1407308e5: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t568;

    // 0x1407308f2: and r14d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x1407308fc: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140730906: cmp esi, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x14073090f: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x140730919: and esi, eax
    *(bytes<0>*)<sym> = t572;

    // 0x14073091b: or esi, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x14073091e: add esi, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x1407309d0: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5003;

    // 0x1407309fc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x90;
    *(uint8_t*)0x7fff001fed26 = 0x96;
    *(uint8_t*)0x7fff001fed25 = 0x9d;
    *(uint8_t*)0x7fff001fed24 = 0x61;
    *(uint8_t*)0x7fff001fed23 = 0x93;
    *(uint8_t*)0x7fff001fed22 = 0xe8;
    *(uint8_t*)0x7fff001fed21 = 0x64;
    *(uint64_t*)0x7fff001fed20 = v5172;

    // 0x140730a1a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x9e;
    *(uint8_t*)0x7fff001fed1e = 0x27;
    *(uint8_t*)0x7fff001fed1d = 0x8e;
    *(uint8_t*)0x7fff001fed1c = 0x8;
    *(uint8_t*)0x7fff001fed1b = 0x6a;
    *(uint8_t*)0x7fff001fed1a = 0xa3;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v5212;

    // 0x140730a84: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9d;
    *(uint8_t*)0x7fff001fed2e = 0x7a;
    *(uint8_t*)0x7fff001fed2d = 0xe9;
    *(uint8_t*)0x7fff001fed2c = 0xf5;
    *(uint8_t*)0x7fff001fed2b = 0x8a;
    *(uint8_t*)0x7fff001fed2a = 0xe;
    *(uint8_t*)0x7fff001fed29 = 0xf7;
    *(uint64_t*)0x7fff001fed28 = v5338;

    // 0x140730ac7: add eax, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x140730ace: and eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x140730ad5: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = t577;

    // 0x140730adb: add ecx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x140730add: add r15d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x140730aea: and esi, edi
    *(bytes<0>*)<sym> = t580;

    // 0x140730aee: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = t581;

    // 0x140730af7: test ecx, ecx
    *(bytes<0>*)<sym> = v5471;

    // 0x140730afd: and esi, edx
    *(bytes<0>*)<sym> = t582;

    // 0x140730aff: or esi, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140730b01: add esi, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x140730b5e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v5667;

    // 0x140730b7a: cmp rcx, 0x40
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x140730bda: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5815;

    // 0x140730ca7: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t585;
    *(uint8_t*)0x7fff001fed56 = t586;
    *(uint8_t*)0x7fff001fed55 = t587;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint8_t*)0x7fff001fed53 = t589;
    *(uint8_t*)0x7fff001fed52 = t590;
    *(uint8_t*)0x7fff001fed51 = t591;
    *(uint64_t*)0x7fff001fed50 = v5957;

    // 0x140730ce1: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6110;

    // 0x140730cf7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6143;

    // 0x140730d41: cmp r11, rax
    *(bytes<0>*)<sym> = t592;

    // 0x140730d4c: and eax, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x140730d86: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xdc;
    *(uint8_t*)0x7fff001fed36 = 0x27;
    *(uint8_t*)0x7fff001fed35 = 0x18;
    *(uint8_t*)0x7fff001fed34 = 0xec;
    *(uint8_t*)0x7fff001fed33 = 0xd;
    *(uint8_t*)0x7fff001fed32 = 0xc5;
    *(uint8_t*)0x7fff001fed31 = 0x99;
    *(uint64_t*)0x7fff001fed30 = v6311;

    // 0x140730d97: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6333;

    // 0x140730da5: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t594;
    *(uint8_t*)0x7fff001fee06 = t595;
    *(uint8_t*)0x7fff001fee05 = t596;
    *(uint8_t*)0x7fff001fee04 = t597;
    *(uint8_t*)0x7fff001fee03 = t598;
    *(uint8_t*)0x7fff001fee02 = t599;
    *(uint8_t*)0x7fff001fee01 = t600;
    *(uint64_t*)0x7fff001fee00 = v6258;

    // 0x140730e78: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t601;
    *(uint8_t*)0x7fff001fed4e = t602;
    *(uint8_t*)0x7fff001fed4d = t603;
    *(uint8_t*)0x7fff001fed4c = t604;
    *(uint8_t*)0x7fff001fed4b = t605;
    *(uint8_t*)0x7fff001fed4a = t606;
    *(uint8_t*)0x7fff001fed49 = t607;
    *(uint64_t*)0x7fff001fed48 = v6591;

    // 0x140730eb1: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6669;

    // 0x140730ecc: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t608;
    *(uint32_t*)0x7fff001fed94 = t609;

    // 0x140730ee9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6741;

    // 0x140730f1e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x8;
    *(uint8_t*)0x7fff001fedc6 = 0x4d;
    *(uint8_t*)0x7fff001fedc5 = 0xfa;
    *(uint8_t*)0x7fff001fedc4 = 0xfb;
    *(uint8_t*)0x7fff001fedc3 = 0xa0;
    *(uint8_t*)0x7fff001fedc2 = 0xef;
    *(uint8_t*)0x7fff001fedc1 = 0x2;
    *(uint64_t*)0x7fff001fedc0 = v6812;

    // 0x140731009: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7091;

    // 0x140731053: cmp r10, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x14073105e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v7194;

    // 0x140731083: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t611;
    *(uint8_t*)0x7fff001fed6e = t612;
    *(uint8_t*)0x7fff001fed6d = t613;
    *(uint8_t*)0x7fff001fed6c = t614;
    *(uint8_t*)0x7fff001fed6b = t615;
    *(uint8_t*)0x7fff001fed6a = t616;
    *(uint8_t*)0x7fff001fed69 = t617;
    *(uint64_t*)0x7fff001fed68 = v7224;

    // 0x1407310e6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t622;
    *(uint8_t*)0x7fff001fedd2 = t623;
    *(uint8_t*)0x7fff001fedd1 = t624;
    *(uint64_t*)0x7fff001fedd0 = v7330;

    // 0x14073110d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t625;
    *(uint8_t*)0x7fff001fedb6 = t626;
    *(uint8_t*)0x7fff001fedb5 = t627;
    *(uint8_t*)0x7fff001fedb4 = t628;
    *(uint8_t*)0x7fff001fedb3 = t629;
    *(uint8_t*)0x7fff001fedb2 = t630;
    *(uint8_t*)0x7fff001fedb1 = t631;
    *(uint64_t*)0x7fff001fedb0 = v7387;

    // 0x14073111d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7213;

    // 0x140731138: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t632;
    *(uint8_t*)0x7fff001fee1e = t633;
    *(uint8_t*)0x7fff001fee1d = t634;
    *(uint8_t*)0x7fff001fee1c = t635;
    *(uint8_t*)0x7fff001fee1b = t636;
    *(uint8_t*)0x7fff001fee1a = t637;
    *(uint8_t*)0x7fff001fee19 = t638;
    *(uint64_t*)0x7fff001fee18 = v7457;

    // 0x1407311be: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7605;

    // 0x140731371: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v8080;

    // 0x140731386: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0x80;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xe0;
    *(uint8_t*)0x7fff001feda9 = 0x10;
    *(uint64_t*)0x7fff001feda8 = v8108;

    // 0x1407313b9: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x9e3000;

    // 0x1407313d1: mov qword ptr [r8 + rbx], r15
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v8189;

    // 0x1407313fc: cmp edi, esi
    *(bytes<0>*)<sym> = 0xff7ddaf7;

    // 0x140731404: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x822509;

    // 0x140731497: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v6591;

    // 0x1407314a2: mov edi, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t609;

    // 0x1407314a8: and edi, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1407314aa: or edi, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x1407314b2: or edx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1407314c2: or r10d, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1407314c5: and r10d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1407314e8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v8554;

    // 0x1407314ec: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v7627;

    // 0x1407314f1: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t658;
    *(uint8_t*)0x7fff001fee76 = t659;
    *(uint8_t*)0x7fff001fee75 = t660;
    *(uint8_t*)0x7fff001fee74 = t661;
    *(uint8_t*)0x7fff001fee73 = t662;
    *(uint8_t*)0x7fff001fee72 = t663;
    *(uint8_t*)0x7fff001fee71 = t664;
    *(uint64_t*)0x7fff001fee70 = v7886;

    // 0x1407314f6: mov qword ptr [r12 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v8423;

    // 0x140731506: and ecx, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x140731513: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t666;
    *(uint8_t*)0x7fff001fef36 = t667;
    *(uint8_t*)0x7fff001fef35 = t668;
    *(uint8_t*)0x7fff001fef34 = t669;
    *(uint8_t*)0x7fff001fef33 = t670;
    *(uint8_t*)0x7fff001fef32 = t671;
    *(uint8_t*)0x7fff001fef31 = t672;
    *(uint64_t*)0x7fff001fef30 = v8630;

    // 0x140731561: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v8717;

    // 0x1407315f0: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8882;

    // 0x140731645: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v8969;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v9109;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v8726;
    *(uint8_t*)0x7fff001feffe = v8727;
    *(uint8_t*)0x7fff001feffd = v8728;
    *(uint8_t*)0x7fff001feffc = v8729;
    *(uint8_t*)0x7fff001feffb = v8730;
    *(uint8_t*)0x7fff001feffa = v8731;
    *(uint8_t*)0x7fff001feff9 = v8732;
    *(uint128_t*)0x7fff001feff8 = v9195;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v9256;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v9347;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v9408;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v8639;
    *(uint8_t*)0x7fff001fef7e = v8640;
    *(uint8_t*)0x7fff001fef7d = v8641;
    *(uint8_t*)0x7fff001fef7c = v8642;
    *(uint8_t*)0x7fff001fef7b = v8643;
    *(uint8_t*)0x7fff001fef7a = v8644;
    *(uint8_t*)0x7fff001fef79 = v8645;
    *(uint128_t*)0x7fff001fef78 = v9439;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2450;
    *(uint8_t*)0x7fff001fef76 = v2451;
    *(uint8_t*)0x7fff001fef75 = v2452;
    *(uint8_t*)0x7fff001fef74 = v2453;
    *(uint8_t*)0x7fff001fef73 = v2454;
    *(uint8_t*)0x7fff001fef72 = v2455;
    *(uint8_t*)0x7fff001fef71 = v2456;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v9470;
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
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v9651;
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
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v9742;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v8579;
    *(uint8_t*)0x7fff001feebe = v8580;
    *(uint8_t*)0x7fff001feebd = v8581;
    *(uint8_t*)0x7fff001feebc = v8582;
    *(uint8_t*)0x7fff001feebb = v8583;
    *(uint8_t*)0x7fff001feeba = v8584;
    *(uint8_t*)0x7fff001feeb9 = v8585;
    *(uint128_t*)0x7fff001feeb8 = v9803;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v8568;
    *(uint8_t*)0x7fff001fee96 = v8569;
    *(uint8_t*)0x7fff001fee95 = v8570;
    *(uint8_t*)0x7fff001fee94 = v8571;
    *(uint8_t*)0x7fff001fee93 = v8572;
    *(uint8_t*)0x7fff001fee92 = v8573;
    *(uint8_t*)0x7fff001fee91 = v8574;
    *(uint8_t*)0x7fff001fee8f = v8557;
    *(uint8_t*)0x7fff001fee8e = v8558;
    *(uint8_t*)0x7fff001fee8d = v8559;
    *(uint8_t*)0x7fff001fee8c = v8560;
    *(uint8_t*)0x7fff001fee8b = v8561;
    *(uint8_t*)0x7fff001fee8a = v8562;
    *(uint8_t*)0x7fff001fee89 = v8563;
    *(uint128_t*)0x7fff001fee88 = v9894;

    // 0x14278dfe0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t697;
    *(uint8_t*)0x7fff001fee8e = t698;
    *(uint8_t*)0x7fff001fee8d = t699;
    *(uint8_t*)0x7fff001fee8c = t700;
    *(uint8_t*)0x7fff001fee8b = t701;
    *(uint8_t*)0x7fff001fee8a = t702;
    *(uint8_t*)0x7fff001fee89 = t703;
    *(uint64_t*)0x7fff001fee88 = v9949;

    // 0x14278dff1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t704;
    *(uint8_t*)0x7fff001ff026 = t705;
    *(uint8_t*)0x7fff001ff025 = t706;
    *(uint8_t*)0x7fff001ff024 = t707;
    *(uint8_t*)0x7fff001ff023 = t708;
    *(uint8_t*)0x7fff001ff022 = t709;
    *(uint8_t*)0x7fff001ff021 = t710;
    *(uint64_t*)0x7fff001ff020 = v9970;

    // 0x14018bfa6: cmp r10, rsi
    *(bytes<0>*)<sym> = t711;

    // 0x14018bfad: and edi, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x14018bfbf: cmp rcx, rsi
    *(bytes<0>*)<sym> = t713;

    // 0x14018bfc5: and ecx, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x14018bfc7: movzx esi, cl
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x14018c0c3: cmp r14, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x14018c0ca: movzx ecx, bl
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x14018c0cd: and r10d, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x14018c15f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t721;
    *(uint8_t*)0x7fff001fee8e = t722;
    *(uint8_t*)0x7fff001fee8d = t723;
    *(uint8_t*)0x7fff001fee8c = t724;
    *(uint8_t*)0x7fff001fee8b = t725;
    *(uint8_t*)0x7fff001fee8a = t726;
    *(uint8_t*)0x7fff001fee89 = t727;
    *(uint64_t*)0x7fff001fee88 = v10834;

    // 0x14018c163: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee97 = t728;
    *(uint8_t*)0x7fff001fee96 = t729;
    *(uint8_t*)0x7fff001fee95 = t730;
    *(uint8_t*)0x7fff001fee94 = t731;
    *(uint8_t*)0x7fff001fee93 = t732;
    *(uint8_t*)0x7fff001fee92 = t733;
    *(uint8_t*)0x7fff001fee91 = t734;
    *(uint64_t*)0x7fff001fee90 = v10859;

    // 0x14018c17d: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001feebf = t735;
    *(uint8_t*)0x7fff001feebe = t736;
    *(uint8_t*)0x7fff001feebd = t737;
    *(uint8_t*)0x7fff001feebc = t738;
    *(uint8_t*)0x7fff001feebb = t739;
    *(uint8_t*)0x7fff001feeba = t740;
    *(uint8_t*)0x7fff001feeb9 = t741;
    *(uint64_t*)0x7fff001feeb8 = v10901;

    // 0x14018c197: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001fef37 = t742;
    *(uint8_t*)0x7fff001fef36 = t743;
    *(uint8_t*)0x7fff001fef35 = t744;
    *(uint8_t*)0x7fff001fef34 = t745;
    *(uint8_t*)0x7fff001fef33 = t746;
    *(uint8_t*)0x7fff001fef32 = t747;
    *(uint8_t*)0x7fff001fef31 = t748;
    *(uint64_t*)0x7fff001fef30 = v10930;

    // 0x14018c1b3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff027 = t749;
    *(uint8_t*)0x7fff001ff026 = t750;
    *(uint8_t*)0x7fff001ff025 = t751;
    *(uint8_t*)0x7fff001ff024 = t752;
    *(uint8_t*)0x7fff001ff023 = t753;
    *(uint8_t*)0x7fff001ff022 = t754;
    *(uint8_t*)0x7fff001ff021 = t755;
    *(uint64_t*)0x7fff001ff020 = v10963;

    // 0x140491c7d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x49;
    *(uint8_t*)0x7fff001fee81 = 0x1c;
    *(uint64_t*)0x7fff001fee80 = 0x140491c82;
```
