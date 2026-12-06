# Devirtualized pseudocode — chain bdll_1803c98fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c98fd` |
| seed | `0x308182380db437ab` |
| insns_emulated | `1031` |
| expected_insns | `939` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 1148 |
| stmts after lifting | 2072 |
| constant-only writes before fold | 1071 |
| constant-only writes after fold  | 1071 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 544 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2865 - v2859)
    t2 = (v3178 - v2903)
    t3 = (v3342 + v2963)
    t4 = (v3373 + v3360)
    t5 = (v3654 - v3002)
    t6 = (v3656 - v3672)
    t7 = (v3689 + v3681)
    t8 = (v3672 + v3002)
    t9 = (v3701 + v3709)
   t10 = (v3760 ^ v3758)
   t11 = (v3762 * v3758)
   t12 = (v3773 >> 0x3c)
   t13 = (v3782 >> 0x20)
   t14 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t15 = (v3791 ^ v3769)
   t16 = (v3807 ^ v3805)
   t17 = (v3811 * v3805)
   t18 = (v3822 >> 0x3c)
   t19 = (v3831 >> 0x20)
   t20 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t21 = (v3798 * v3758)
   t22 = (v3840 ^ v3818)
   t23 = (v3851 * v3805)
   t24 = (v3864 ^ v3862)
   t25 = (v3866 * v3862)
   t26 = (v3877 >> 0x3c)
   t27 = (v3886 >> 0x20)
   t28 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t29 = (v3895 ^ v3873)
   t30 = (v3902 * v3862)
   t31 = (v3909 ^ v3847)
   t32 = (v3920 ^ v3913)
   t33 = (v3931 ^ v3929)
   t34 = (v3944 * v3929)
   t35 = (v3955 >> 0x3c)
   t36 = (v3964 >> 0x20)
   t37 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t38 = (v3973 ^ v3951)
   t39 = (v3980 * v3929)
   t40 = (v3987 ^ v3847)
   t41 = (v3998 ^ v3991)
   t42 = (v3858 ^ v3847)
   t43 = (v4029 + v4011)
   t44 = (v4000 | v3922)
   t45 = concat(0x0, ((v4051 == 1) ? 0x1 : 0x0))
   t46 = (v4057 ^ v4055)
   t47 = (v4059 * v4055)
   t48 = (v4070 >> 0x3c)
   t49 = (v4079 >> 0x20)
   t50 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t51 = (v4088 ^ v4066)
   t52 = (v4095 * v4055)
   t53 = (v4102 ^ v3847)
   t54 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4127)
   t56 = (v4031 * v4128)
   t57 = (v4368 - v4344)
   t58 = (v4378 + v4344)
   t59 = (v4574 - v4566)
   t60 = (v4584 + v4576)
   t61 = (v4802 - v4598)
   t62 = (v5034 - v4598)
   t63 = (v5036 - v4825)
   t64 = (v5092 + v5044)
   t65 = (v5262 + v4598)
   t66 = (v5272 - v5264)
   t67 = (v5465 - v4598)
   t68 = (v5467 - v4825)
   t69 = (v5483 - v5295)
   t70 = (v5499 + v5491)
   t71 = (v5264 + v2792)
   t72 = (v5509 + v5295)
   t73 = (v5525 + v5517)
   t74 = (v5562 - v5564)
   t75 = (v5574 + v5564)
   t76 = (v5588 - v5578)
   t77 = (v5604 * v5606)
   t78 = (v5606 - v5578)
   t79 = (v5620 - v5578)
   t80 = (v5630 - v5578)
   t81 = (v5640 + v5674)
   t82 = (v5656 - v5674)
   t83 = (v5664 - v5674)
   t84 = (v5710 + v5736)
   t85 = (v5726 - v5736)
   t86 = (v5843 - v5845)
   t87 = (v5845 + v5857)
   t88 = (v5871 - v5861)
   t89 = (v5883 + v5875)
   t90 = (v5897 - v5861)
   t91 = (v5907 - v5861)
   t92 = (v5899 + v5927)
   t93 = (v5953 + v5977)
   t94 = (v5917 + v5987)
   t95 = (v5961 - v5987)
   t96 = (v5969 + v5987)
   t97 = -(v6031)
   t98 = (v6023 + v6055)
   t99 = (v6039 - v6055)
  t100 = (v5608 - v3342)
  t101 = (v6108 + v6100)
  t102 = (v6110 * v4128)
  t103 = (v6133 - v6135)
  t104 = (v6137 + v6124)
  t105 = (v6145 - v6118)
  t106 = (v6161 + v6153)
  t107 = (v6177 - v6135)
  t108 = (v6181 - v6118)
  t109 = (v6189 - v6171)
  t110 = (v6205 + v6197)
  t111 = (v6238 - v6135)
  t112 = (v6240 - v6118)
  t113 = (v6248 - v6171)
  t114 = (v6272 + v6264)
  t115 = (v6282 - v6135)
  t116 = -(v6135)
  t117 = (v6284 - v6118)
  t118 = (v6304 - v6171)
  t119 = (v6320 - v6300)
  t120 = (v6328 + v6336)
  t121 = (v6292 - v6118)
  t122 = (v6352 - v6171)
  t123 = (v6368 - v6300)
  t124 = (v6384 + v6336)
  t125 = (v6118 + v3375)
  t126 = (v6400 + v6171)
  t127 = (v6416 + v6300)
  t128 = (v6432 - v6448)
  t129 = (v6440 + v6448)
  t130 = (v6491 - v6499)
  t131 = (v6509 + v6501)
  t132 = (v6499 + v6521)
  t133 = (v6535 - v6525)
  t134 = (v6549 + v6541)
  t135 = (v6230 - v6525)
  t136 = (v6579 + v6571)
  t137 = (v6589 + v6607)
  t138 = (v6597 + v6607)
  t139 = (v6638 * v6640)
  t140 = (v6640 - v6646)
  t141 = (v6646 + v6662)
  t142 = (v6642 - v6666)
  t143 = (v6658 - v6701)
  t144 = (v6721 - v6719)
  t145 = (v6731 + v6719)
  t146 = (v6737 - v6741)
  t147 = (v6773 + v6765)
  t148 = (v6783 - v6719)
  t149 = (v6785 + v5927)
  t150 = (v6793 - v6731)
  t151 = (v6813 + v6821)
  t152 = (v6865 * v4128)
  t153 = (v6871 + v6867)
  t154 = (v6867 - v6883)
  t155 = (v6906 + v6898)
  t156 = (v6939 + v6931)
  t157 = (v6977 - v6975)
  t158 = (v6987 + v6979)
  t159 = (v7016 - v7008)
  t160 = (v7026 + v7018)
  t161 = (v7036 - v6682)
  t162 = (v7046 - v6837)
  t163 = (v6931 - v6953)
  t164 = (v7084 + v7076)
  t165 = -(v6630)
  t166 = (v7144 + v6611)
  t167 = (v7169 - v7171)
  t168 = (v7181 + v7197)
  t169 = (v7189 - v7197)
  t170 = (v7215 + v7239)
  t171 = (v7231 - v7239)
  t172 = (v7284 + v7300)
  t173 = (v7292 + v7300)
  t174 = -(v7310)
  t175 = (v7326 + v7302)
  t176 = (v7399 - v7008)
  t177 = (v7419 + v7417)
  t178 = (v7008 + v2792)
  t179 = (v7445 + v7437)
  t180 = (v7478 * v4128)
  t181 = (v7494 + v7486)
  t182 = (v7486 - v7504)
  t183 = (v7516 + v7508)
  t184 = (v7480 + v2831)
  t185 = (v7530 + v6883)
  t186 = (v7546 + v6949)
  t187 = (v7562 + v7504)
  t188 = (v7586 + v7578)
  t189 = (v7588 + v5539)
  t190 = (v7750 * v7748)
  t191 = (v7756 >> 0x20)
  t192 = (v7765 >> 0x3c)
  t193 = (v7758 >> (zext<64>(extract<7:0>(v7767)) & 0x3f))
  t194 = (v7774 ^ v7752)
  t195 = (v7781 * v7748)
  t196 = (v7788 ^ v7746)
  t197 = (v7799 * v7792)
  t198 = (v7805 ^ v7801)
  t199 = (v7792 * v7822)
  t200 = (v7828 ^ v7824)
  t201 = (v7847 * v7744)
  t202 = extract<127:64>((zext<?>(v7847) * zext<?>(v7744)))
  t203 = extract<63:0>(bvudiv(concat(v7850, v7849), zext<?>(v7636)))
  t204 = extract<63:0>(bvurem(concat(v7850, v7849), zext<?>(v7636)))
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2247)
  t262 = extract<55:48>(v2247)
  t263 = extract<47:40>(v2247)
  t264 = extract<39:32>(v2247)
  t265 = extract<31:24>(v2247)
  t266 = extract<23:16>(v2247)
  t267 = extract<15:8>(v2247)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2805)
  t290 = extract<55:48>(v2805)
  t291 = extract<47:40>(v2805)
  t292 = extract<39:32>(v2805)
  t293 = extract<31:24>(v2805)
  t294 = extract<23:16>(v2805)
  t295 = extract<15:8>(v2805)
  t296 = extract<63:56>(v2818)
  t297 = extract<55:48>(v2818)
  t298 = extract<47:40>(v2818)
  t299 = extract<39:32>(v2818)
  t300 = extract<31:24>(v2818)
  t301 = extract<23:16>(v2818)
  t302 = extract<15:8>(v2818)
  t303 = extract<63:56>(v2833)
  t304 = extract<55:48>(v2833)
  t305 = extract<47:40>(v2833)
  t306 = extract<39:32>(v2833)
  t307 = extract<31:24>(v2833)
  t308 = extract<23:16>(v2833)
  t309 = extract<15:8>(v2833)
  t310 = extract<63:56>(v2846)
  t311 = extract<55:48>(v2846)
  t312 = extract<47:40>(v2846)
  t313 = extract<39:32>(v2846)
  t314 = extract<31:24>(v2846)
  t315 = extract<23:16>(v2846)
  t316 = extract<15:8>(v2846)
  t317 = extract<63:56>(v2859)
  t318 = extract<55:48>(v2859)
  t319 = extract<47:40>(v2859)
  t320 = extract<39:32>(v2859)
  t321 = extract<31:24>(v2859)
  t322 = extract<23:16>(v2859)
  t323 = extract<15:8>(v2859)
  t324 = extract<63:56>(v2911)
  t325 = extract<55:48>(v2911)
  t326 = extract<47:40>(v2911)
  t327 = extract<39:32>(v2911)
  t328 = extract<31:24>(v2911)
  t329 = extract<23:16>(v2911)
  t330 = extract<15:8>(v2911)
  t331 = extract<63:56>(v2937)
  t332 = extract<55:48>(v2937)
  t333 = extract<47:40>(v2937)
  t334 = extract<39:32>(v2937)
  t335 = extract<31:24>(v2937)
  t336 = extract<23:16>(v2937)
  t337 = extract<15:8>(v2937)
  t338 = extract<63:56>(v2963)
  t339 = extract<55:48>(v2963)
  t340 = extract<47:40>(v2963)
  t341 = extract<39:32>(v2963)
  t342 = extract<31:24>(v2963)
  t343 = extract<23:16>(v2963)
  t344 = extract<15:8>(v2963)
  t345 = extract<63:56>(v2976)
  t346 = extract<55:48>(v2976)
  t347 = extract<47:40>(v2976)
  t348 = extract<39:32>(v2976)
  t349 = extract<31:24>(v2976)
  t350 = extract<23:16>(v2976)
  t351 = extract<15:8>(v2976)
  t352 = extract<63:56>(v2903)
  t353 = extract<55:48>(v2903)
  t354 = extract<47:40>(v2903)
  t355 = extract<39:32>(v2903)
  t356 = extract<31:24>(v2903)
  t357 = extract<23:16>(v2903)
  t358 = extract<15:8>(v2903)
  t359 = extract<63:56>(v3360)
  t360 = extract<55:48>(v3360)
  t361 = extract<47:40>(v3360)
  t362 = extract<39:32>(v3360)
  t363 = extract<31:24>(v3360)
  t364 = extract<23:16>(v3360)
  t365 = extract<15:8>(v3360)
  t366 = extract<63:56>(v3375)
  t367 = extract<55:48>(v3375)
  t368 = extract<47:40>(v3375)
  t369 = extract<39:32>(v3375)
  t370 = extract<31:24>(v3375)
  t371 = extract<23:16>(v3375)
  t372 = extract<15:8>(v3375)
  t373 = extract<63:56>(v3383)
  t374 = extract<55:48>(v3383)
  t375 = extract<47:40>(v3383)
  t376 = extract<39:32>(v3383)
  t377 = extract<31:24>(v3383)
  t378 = extract<23:16>(v3383)
  t379 = extract<15:8>(v3383)
  t380 = extract<63:56>(v3809)
  t381 = extract<55:48>(v3809)
  t382 = extract<47:40>(v3809)
  t383 = extract<39:32>(v3809)
  t384 = extract<31:24>(v3809)
  t385 = extract<23:16>(v3809)
  t386 = extract<15:8>(v3809)
  t387 = extract<63:56>(v4011)
  t388 = extract<55:48>(v4011)
  t389 = extract<47:40>(v4011)
  t390 = extract<39:32>(v4011)
  t391 = extract<31:24>(v4011)
  t392 = extract<23:16>(v4011)
  t393 = extract<15:8>(v4011)
  t394 = (v4106 - v4113)
  t395 = (extract<31:0>(v4125) & extract<31:0>(v4053))
  t396 = extract<63:56>(v4128)
  t397 = extract<55:48>(v4128)
  t398 = extract<47:40>(v4128)
  t399 = extract<39:32>(v4128)
  t400 = extract<31:24>(v4127)
  t401 = extract<23:16>(v4127)
  t402 = extract<15:8>(v4127)
  t403 = extract<63:56>(v4924)
  t404 = extract<55:48>(v4924)
  t405 = extract<47:40>(v4924)
  t406 = extract<39:32>(v4924)
  t407 = extract<31:24>(v4924)
  t408 = extract<23:16>(v4924)
  t409 = extract<15:8>(v4924)
  t410 = extract<63:56>(v5539)
  t411 = extract<55:48>(v5539)
  t412 = extract<47:40>(v5539)
  t413 = extract<39:32>(v5539)
  t414 = extract<31:24>(v5539)
  t415 = extract<23:16>(v5539)
  t416 = extract<15:8>(v5539)
  t417 = extract<63:56>(v5547)
  t418 = extract<55:48>(v5547)
  t419 = extract<47:40>(v5547)
  t420 = extract<39:32>(v5547)
  t421 = extract<31:24>(v5547)
  t422 = extract<23:16>(v5547)
  t423 = extract<15:8>(v5547)
  t424 = extract<63:56>(v5771)
  t425 = extract<55:48>(v5771)
  t426 = extract<47:40>(v5771)
  t427 = extract<39:32>(v5771)
  t428 = extract<31:24>(v5771)
  t429 = extract<23:16>(v5771)
  t430 = extract<15:8>(v5771)
  t431 = extract<63:56>(v6079)
  t432 = extract<55:48>(v6079)
  t433 = extract<47:40>(v6079)
  t434 = extract<39:32>(v6079)
  t435 = extract<31:24>(v6079)
  t436 = extract<23:16>(v6079)
  t437 = extract<15:8>(v6079)
  t438 = extract<63:56>(v6472)
  t439 = extract<55:48>(v6472)
  t440 = extract<47:40>(v6472)
  t441 = extract<39:32>(v6472)
  t442 = extract<31:24>(v6472)
  t443 = extract<23:16>(v6472)
  t444 = extract<15:8>(v6472)
  t445 = extract<63:56>(v6611)
  t446 = extract<55:48>(v6611)
  t447 = extract<47:40>(v6611)
  t448 = extract<39:32>(v6611)
  t449 = extract<31:24>(v6611)
  t450 = extract<23:16>(v6611)
  t451 = extract<15:8>(v6611)
  t452 = extract<63:56>(v6666)
  t453 = extract<55:48>(v6666)
  t454 = extract<47:40>(v6666)
  t455 = extract<39:32>(v6666)
  t456 = extract<31:24>(v6666)
  t457 = extract<23:16>(v6666)
  t458 = extract<15:8>(v6666)
  t459 = extract<63:56>(v6741)
  t460 = extract<55:48>(v6741)
  t461 = extract<47:40>(v6741)
  t462 = extract<39:32>(v6741)
  t463 = extract<31:24>(v6741)
  t464 = extract<23:16>(v6741)
  t465 = extract<15:8>(v6741)
  t466 = extract<63:56>(v6731)
  t467 = extract<55:48>(v6731)
  t468 = extract<47:40>(v6731)
  t469 = extract<39:32>(v6731)
  t470 = extract<31:24>(v6731)
  t471 = extract<23:16>(v6731)
  t472 = extract<15:8>(v6731)
  t473 = extract<63:56>(v6833)
  t474 = extract<55:48>(v6833)
  t475 = extract<47:40>(v6833)
  t476 = extract<39:32>(v6833)
  t477 = extract<31:24>(v6833)
  t478 = extract<23:16>(v6833)
  t479 = extract<15:8>(v6833)
  t480 = extract<63:56>(v6850)
  t481 = extract<55:48>(v6850)
  t482 = extract<47:40>(v6850)
  t483 = extract<39:32>(v6850)
  t484 = extract<31:24>(v6850)
  t485 = extract<23:16>(v6850)
  t486 = extract<15:8>(v6850)
  t487 = extract<63:56>(v6883)
  t488 = extract<55:48>(v6883)
  t489 = extract<47:40>(v6883)
  t490 = extract<39:32>(v6883)
  t491 = extract<31:24>(v6883)
  t492 = extract<23:16>(v6883)
  t493 = extract<15:8>(v6883)
  t494 = extract<63:56>(v6949)
  t495 = extract<55:48>(v6949)
  t496 = extract<47:40>(v6949)
  t497 = extract<39:32>(v6949)
  t498 = extract<31:24>(v6949)
  t499 = extract<23:16>(v6949)
  t500 = extract<15:8>(v6949)
  t501 = extract<63:56>(v7148)
  t502 = extract<55:48>(v7148)
  t503 = extract<47:40>(v7148)
  t504 = extract<39:32>(v7148)
  t505 = extract<31:24>(v7148)
  t506 = extract<23:16>(v7148)
  t507 = extract<15:8>(v7148)
  t508 = extract<63:56>(v7263)
  t509 = extract<55:48>(v7263)
  t510 = extract<47:40>(v7263)
  t511 = extract<39:32>(v7263)
  t512 = extract<31:24>(v7263)
  t513 = extract<23:16>(v7263)
  t514 = extract<15:8>(v7263)
  t515 = extract<63:56>(v7330)
  t516 = extract<55:48>(v7330)
  t517 = extract<47:40>(v7330)
  t518 = extract<39:32>(v7330)
  t519 = extract<31:24>(v7330)
  t520 = extract<23:16>(v7330)
  t521 = extract<15:8>(v7330)
  t522 = extract<63:56>(v7459)
  t523 = extract<55:48>(v7459)
  t524 = extract<47:40>(v7459)
  t525 = extract<39:32>(v7459)
  t526 = extract<31:24>(v7459)
  t527 = extract<23:16>(v7459)
  t528 = extract<15:8>(v7459)
  t529 = extract<63:56>(v7672)
  t530 = extract<55:48>(v7672)
  t531 = extract<47:40>(v7672)
  t532 = extract<39:32>(v7672)
  t533 = extract<31:24>(v7672)
  t534 = extract<23:16>(v7672)
  t535 = extract<15:8>(v7672)
  t536 = extract<63:56>(v7630)
  t537 = extract<55:48>(v7630)
  t538 = extract<47:40>(v7630)
  t539 = extract<39:32>(v7630)
  t540 = extract<31:24>(v7630)
  t541 = extract<23:16>(v7630)
  t542 = extract<15:8>(v7630)
  t543 = extract<63:56>(v7664)
  t544 = extract<55:48>(v7664)
  t545 = extract<47:40>(v7664)
  t546 = extract<39:32>(v7664)
  t547 = extract<31:24>(v7664)
  t548 = extract<23:16>(v7664)
  t549 = extract<15:8>(v7664)
  t550 = (v7658 & v7807)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c43e90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809765fc: mov rbp, rsp
    rbp = v2770;

    // 0x180976606: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180976611: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18097661a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180976623: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180976628: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180976631: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18097663d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180976645: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180976654: mov rax, r14
    rax = v2863;

    // 0x180976657: sub rax, rdx
    rax = t1;

    // 0x18097666d: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180976679: imul rax, rsi
    rax = v2867;

    // 0x18097667d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18097668c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180976698: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1809766b6: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1809766c5: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809766d1: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1809766e0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809766f4: mov rdi, rdx
    rdi = v3004;

    // 0x180976705: mov r8, rdi
    r8 = v3041;

    // 0x18097670c: or rax, r8
    rax = v3008;

    // 0x180976737: or rdx, r8
    rdx = v3105;

    // 0x180976757: mov rax, r14
    rax = v2863;

    // 0x18097675d: imul rax, rsi
    rax = v3155;

    // 0x180976765: mov rax, r14
    rax = v2863;

    // 0x18097676c: sub rax, r9
    rax = t2;

    // 0x18097676f: imul rax, rsi
    rax = v3191;

    // 0x1809767af: mov rdi, r14
    rdi = v2863;

    // 0x1809767c2: imul rdx, rsi
    rdx = v3284;

    // 0x180976807: lea r9, [r8 + r11]
    r9 = t3;

    // 0x18097681c: add r8, r9
    r8 = t4;

    // 0x18097681f: mov r9, r8
    r9 = v3375;

    // 0x180976829: imul rax, rsi
    rax = v3332;

    // 0x180976865: imul rdi, r11
    rdi = v3457;

    // 0x180976898: mov r9, r15
    r9 = v2861;

    // 0x1809768bb: imul r8, r11
    r8 = v3530;

    // 0x1809768bf: mov r15, r11
    r15 = v3486;

    // 0x1809768d6: mov rdi, r13
    rdi = v2989;

    // 0x1809768f6: imul r8, rsi
    r8 = v3611;

    // 0x18097690b: mov rdx, r14
    rdx = v2863;

    // 0x18097690e: sub rdx, rcx
    rdx = t5;

    // 0x180976911: mov rdi, rsi
    rdi = v2905;

    // 0x180976914: imul rdi, rdx
    rdi = v3656;

    // 0x180976925: mov r13, r9
    r13 = v3510;

    // 0x180976928: sub rdx, rbx
    rdx = t6;

    // 0x180976935: add r8, rdx
    r8 = t7;

    // 0x180976938: mov rax, qword ptr [rdi + rcx]
    rax = v3383;

    // 0x18097693c: add rbx, rcx
    rbx = t8;

    // 0x18097693f: imul r8, rsi
    r8 = v3691;

    // 0x180976943: add rbx, r8
    rbx = t9;

    // 0x180976953: mov rdx, r10
    rdx = v2831;

    // 0x180976973: mov r8, rax
    r8 = v3699;

    // 0x180976976: xor r8, rdx
    r8 = t10;

    // 0x180976979: imul r8, rdx
    r8 = t11;

    // 0x18097697d: mov rcx, r8
    rcx = v3769;

    // 0x180976980: shr rcx, 0x3c
    rcx = t12;

    // 0x180976984: mov rdi, r8
    rdi = v3769;

    // 0x180976987: shr rdi, 0x20
    rdi = t13;

    // 0x18097698b: shr rdi, cl
    rdi = t14;

    // 0x18097698e: xor rdi, r8
    rdi = t15;

    // 0x18097699b: mov r10, rax
    r10 = v3699;

    // 0x18097699e: mov r9, rax
    r9 = v3699;

    // 0x1809769a1: xor r10, r8
    r10 = t16;

    // 0x1809769a4: imul r10, r8
    r10 = t17;

    // 0x1809769a8: mov rcx, r10
    rcx = v3818;

    // 0x1809769ab: shr rcx, 0x3c
    rcx = t18;

    // 0x1809769af: mov rax, r10
    rax = v3818;

    // 0x1809769b2: shr rax, 0x20
    rax = t19;

    // 0x1809769b6: shr rax, cl
    rax = t20;

    // 0x1809769b9: imul rdi, rdx
    rdi = t21;

    // 0x1809769bd: xor rax, r10
    rax = t22;

    // 0x1809769c0: imul rax, r8
    rax = t23;

    // 0x1809769ce: mov r8, r9
    r8 = v3809;

    // 0x1809769d1: xor r8, rdx
    r8 = t24;

    // 0x1809769d4: imul r8, rdx
    r8 = t25;

    // 0x1809769d8: mov rcx, r8
    rcx = v3873;

    // 0x1809769db: shr rcx, 0x3c
    rcx = t26;

    // 0x1809769df: mov r11, r8
    r11 = v3873;

    // 0x1809769e2: shr r11, 0x20
    r11 = t27;

    // 0x1809769e6: shr r11, cl
    r11 = t28;

    // 0x1809769e9: xor r11, r8
    r11 = t29;

    // 0x1809769ec: imul r11, rdx
    r11 = t30;

    // 0x1809769f0: xor r11, rdi
    r11 = t31;

    // 0x1809769fd: xor r10, r11
    r10 = t32;

    // 0x180976a0a: mov r8, r9
    r8 = v3809;

    // 0x180976a11: xor r8, rdx
    r8 = t33;

    // 0x180976a14: imul r8, rdx
    r8 = t34;

    // 0x180976a18: mov rcx, r8
    rcx = v3951;

    // 0x180976a1b: shr rcx, 0x3c
    rcx = t35;

    // 0x180976a1f: mov r11, r8
    r11 = v3951;

    // 0x180976a22: shr r11, 0x20
    r11 = t36;

    // 0x180976a26: shr r11, cl
    r11 = t37;

    // 0x180976a29: xor r11, r8
    r11 = t38;

    // 0x180976a2c: imul r11, rdx
    r11 = t39;

    // 0x180976a30: xor r11, rdi
    r11 = t40;

    // 0x180976a3d: xor rcx, r11
    rcx = t41;

    // 0x180976a40: imul r14, r15
    r14 = v3750;

    // 0x180976a44: xor rax, rdi
    rax = t42;

    // 0x180976a58: add rdx, rax
    rdx = t43;

    // 0x180976a5e: or rcx, r10
    rcx = t44;

    // 0x180976a61: sete r8b
    r8 = t45;

    // 0x180976a6f: mov r11, r9
    r11 = v3809;

    // 0x180976a72: xor r11, r10
    r11 = t46;

    // 0x180976a75: imul r11, r10
    r11 = t47;

    // 0x180976a79: mov rcx, r11
    rcx = v4066;

    // 0x180976a7c: shr rcx, 0x3c
    rcx = t48;

    // 0x180976a80: mov r15, r11
    r15 = v4066;

    // 0x180976a83: shr r15, 0x20
    r15 = t49;

    // 0x180976a87: shr r15, cl
    r15 = t50;

    // 0x180976a8a: xor r15, r11
    r15 = t51;

    // 0x180976a8d: imul r15, r10
    r15 = t52;

    // 0x180976a91: xor r15, rdi
    r15 = t53;

    // 0x180976aa7: sete r9b
    r9 = t54;

    // 0x180976aab: and r9d, r8d
    r9 = t55;

    // 0x180976abc: mov rax, qword ptr [rbp - 0x88]
    rax = v2989;

    // 0x180976ac3: mov r8, rax
    r8 = v4148;

    // 0x180976ac6: xor r8, rdi
    r8 = v4146;

    // 0x180976acd: mov rcx, r8
    rcx = v4159;

    // 0x180976ad4: mov r10, r8
    r10 = v4159;

    // 0x180976ae8: mov r15, rax
    r15 = v4148;

    // 0x180976aeb: xor r15, r11
    r15 = v4188;

    // 0x180976af2: mov rcx, r15
    rcx = v4199;

    // 0x180976afd: mov r12, r15
    r12 = v4199;

    // 0x180976b2f: mov r11, rax
    r11 = v4148;

    // 0x180976b32: xor r11, r8
    r11 = v4277;

    // 0x180976b39: mov rcx, r11
    rcx = v4288;

    // 0x180976b40: mov r15, r11
    r15 = v4288;

    // 0x180976b61: imul rdx, r9
    rdx = t56;

    // 0x180976b79: sub r8, rdx
    r8 = t57;

    // 0x180976b7c: imul r8, r9
    r8 = v4370;

    // 0x180976b91: mov r15, rax
    r15 = v4148;

    // 0x180976b94: xor r15, r11
    r15 = v4391;

    // 0x180976b9b: mov rcx, r15
    rcx = v4402;

    // 0x180976ba2: mov r12, r15
    r12 = v4402;

    // 0x180976bcc: mov r15, rdi
    r15 = v4473;

    // 0x180976bd9: mov r11, rax
    r11 = v4148;

    // 0x180976bdc: xor r11, rdi
    r11 = v4477;

    // 0x180976be3: mov rcx, r11
    rcx = v4488;

    // 0x180976bea: mov r12, r11
    r12 = v4488;

    // 0x180976c10: add r8, rdx
    r8 = t58;

    // 0x180976c13: mov rcx, r12
    rcx = v4548;

    // 0x180976c16: sub rcx, r8
    rcx = t59;

    // 0x180976c23: add r9, rcx
    r9 = t60;

    // 0x180976c2a: add r9, r8
    r9 = v4566;

    // 0x180976c37: mov rsi, rax
    rsi = v4148;

    // 0x180976c3a: xor rsi, rdx
    rsi = v4606;

    // 0x180976c41: mov rcx, rsi
    rcx = v4617;

    // 0x180976c48: mov r10, rsi
    r10 = v4617;

    // 0x180976c5c: mov r11, rax
    r11 = v4148;

    // 0x180976c5f: xor r11, r8
    r11 = v4646;

    // 0x180976c66: mov rcx, r11
    rcx = v4657;

    // 0x180976c6d: mov r15, r11
    r15 = v4657;

    // 0x180976c9f: mov r8, rax
    r8 = v4148;

    // 0x180976ca2: xor r8, rsi
    r8 = v4724;

    // 0x180976ca9: mov rcx, r8
    rcx = v4735;

    // 0x180976cb0: mov r11, r8
    r11 = v4735;

    // 0x180976cb7: shr r11, cl
    r11 = v4750;

    // 0x180976cd1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3417;

    // 0x180976ce4: sub r8, r9
    r8 = t61;

    // 0x180976cf2: imul r8, rsi
    r8 = v4804;

    // 0x180976d06: mov r11, rax
    r11 = v4148;

    // 0x180976d09: mov r12, rax
    r12 = v4148;

    // 0x180976d0c: xor r11, rsi
    r11 = v4838;

    // 0x180976d13: mov rcx, r11
    rcx = v4851;

    // 0x180976d1a: mov r15, r11
    r15 = v4851;

    // 0x180976d21: shr r15, cl
    r15 = v4866;

    // 0x180976d4a: mov rcx, qword ptr [rcx + rbx]
    rcx = v3383;

    // 0x180976d63: mov r11, rax
    r11 = v4941;

    // 0x180976d70: mov rsi, r12
    rsi = v4842;

    // 0x180976d73: xor rsi, rax
    rsi = v4945;

    // 0x180976d7a: mov rcx, rsi
    rcx = v4956;

    // 0x180976d81: mov rbx, rsi
    rbx = v4956;

    // 0x180976da6: mov rdx, rbx
    rdx = v5016;

    // 0x180976da9: sub rdx, r9
    rdx = t62;

    // 0x180976dac: sub rdx, r8
    rdx = t63;

    // 0x180976db9: mov rbx, r14
    rbx = v4939;

    // 0x180976dbc: xor rbx, r10
    rbx = v5052;

    // 0x180976dc3: mov rcx, rbx
    rcx = v5063;

    // 0x180976dca: mov rax, rbx
    rax = v5063;

    // 0x180976dde: add rdi, rdx
    rdi = t64;

    // 0x180976df2: mov r10, r14
    r10 = v4939;

    // 0x180976df5: xor r10, rdx
    r10 = v5113;

    // 0x180976dfc: mov rcx, r10
    rcx = v5124;

    // 0x180976e03: mov r15, r10
    r15 = v5124;

    // 0x180976e2e: mov r10, r14
    r10 = v4939;

    // 0x180976e31: xor r10, rdx
    r10 = v5180;

    // 0x180976e38: mov rcx, r10
    rcx = v5191;

    // 0x180976e3f: mov r15, r10
    r15 = v5191;

    // 0x180976e67: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3486;

    // 0x180976e6e: lea r10, [r8 + rdi]
    r10 = v4825;

    // 0x180976e72: add r10, r9
    r10 = t65;

    // 0x180976e7f: sub rdx, r10
    rdx = t66;

    // 0x180976e8a: imul rdx, r11
    rdx = v5274;

    // 0x180976e9e: mov r11, r14
    r11 = v4939;

    // 0x180976ea1: xor r11, r15
    r11 = v5308;

    // 0x180976ea8: mov rcx, r11
    rcx = v5319;

    // 0x180976eaf: mov r12, r11
    r12 = v5319;

    // 0x180976eed: mov rbx, r14
    rbx = v4939;

    // 0x180976ef0: xor rbx, r11
    rbx = v5396;

    // 0x180976ef7: mov rcx, rbx
    rcx = v5407;

    // 0x180976efe: mov r15, rbx
    r15 = v5407;

    // 0x180976f19: mov rax, r15
    rax = v5447;

    // 0x180976f1c: sub rax, r9
    rax = t67;

    // 0x180976f1f: sub rax, r8
    rax = t68;

    // 0x180976f22: sub rax, rdi
    rax = v5475;

    // 0x180976f25: sub rax, rdx
    rax = t69;

    // 0x180976f32: add rcx, rax
    rcx = t70;

    // 0x180976f35: add r10, qword ptr [rbp - 0x98]
    r10 = t71;

    // 0x180976f3c: add r10, rdx
    r10 = t72;

    // 0x180976f49: add rax, r10
    rax = t73;

    // 0x180976f50: add rax, rcx
    rax = v5527;

    // 0x180976f53: mov r11, rax
    r11 = v5539;

    // 0x180976f5d: mov rax, qword ptr [rbp - 0x90]
    rax = v2950;

    // 0x180976f64: mov rcx, rax
    rcx = v5560;

    // 0x180976f67: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4924;

    // 0x180976f6e: sub rcx, rdx
    rcx = t74;

    // 0x180976f71: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5566;

    // 0x180976f76: add rcx, rdx
    rcx = t75;

    // 0x180976f87: sub rdx, rcx
    rdx = t76;

    // 0x180976f99: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2963;

    // 0x180976fa0: imul rax, rsi
    rax = t77;

    // 0x180976fa4: sub rsi, rcx
    rsi = t78;

    // 0x180976fa7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2818;

    // 0x180976fab: sub rdi, rcx
    rdi = t79;

    // 0x180976fae: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2911;

    // 0x180976fb5: sub r8, rcx
    r8 = t80;

    // 0x180976fb8: add rcx, rdx
    rcx = v5578;

    // 0x180976fbb: sub rsi, rdx
    rsi = v5612;

    // 0x180976fbe: sub rdi, rdx
    rdi = v5622;

    // 0x180976fc1: sub r8, rdx
    r8 = v5632;

    // 0x180976fc4: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4812;

    // 0x180976fcb: imul rsi, r15
    rsi = v5648;

    // 0x180976fcf: add rcx, rsi
    rcx = t81;

    // 0x180976fd2: sub rdi, rsi
    rdi = t82;

    // 0x180976fd5: sub r8, rsi
    r8 = t83;

    // 0x180976fd8: mov rdx, rdi
    rdx = v5686;

    // 0x180976fdb: mov r9, qword ptr [rbp - 0x10]
    r9 = v4987;

    // 0x180976fe3: add rcx, rdx
    rcx = v5678;

    // 0x180976fe6: sub r8, rdx
    r8 = v5694;

    // 0x180976fe9: sub rdi, rdx
    rdi = v5686;

    // 0x180976fec: mov r10, qword ptr [rbp - 0x58]
    r10 = v5282;

    // 0x180976ff0: imul r8, r10
    r8 = v5718;

    // 0x180976ff4: add rcx, r8
    rcx = t84;

    // 0x180976ff7: sub rdi, r8
    rdi = t85;

    // 0x180977002: add rdi, rcx
    rdi = v5740;

    // 0x180977005: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x180977027: mov r8, qword ptr [rbp - 0x30]
    r8 = v2924;

    // 0x180977035: mov rcx, rdx
    rcx = v5824;

    // 0x180977038: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2976;

    // 0x18097703c: sub rcx, rdi
    rcx = t86;

    // 0x18097703f: mov r11, qword ptr [rbp - 0x20]
    r11 = v4350;

    // 0x180977043: imul rcx, r11
    rcx = v5847;

    // 0x180977047: add rdi, rcx
    rdi = t87;

    // 0x180977058: sub rdx, rdi
    rdx = t88;

    // 0x180977065: add rsi, rdx
    rsi = t89;

    // 0x18097706d: mov rdx, r8
    rdx = v5814;

    // 0x180977070: sub rdx, rdi
    rdx = t90;

    // 0x180977073: mov r8, qword ptr [rbp - 8]
    r8 = v2833;

    // 0x180977077: sub r8, rdi
    r8 = t91;

    // 0x18097707a: add rdi, rsi
    rdi = v5861;

    // 0x18097708e: add rdx, rbx
    rdx = t92;

    // 0x180977091: sub rdx, rsi
    rdx = v5945;

    // 0x180977094: sub r8, rsi
    r8 = v5909;

    // 0x180977097: add rsi, rcx
    rsi = v5857;

    // 0x1809770a4: add rdx, rcx
    rdx = t93;

    // 0x1809770a7: imul rdx, r15
    rdx = v5979;

    // 0x1809770ab: mov rbx, r15
    rbx = v5672;

    // 0x1809770ae: add rdi, rdx
    rdi = t94;

    // 0x1809770b1: sub r8, rdx
    r8 = t95;

    // 0x1809770b4: add rsi, rdx
    rsi = t96;

    // 0x1809770b7: mov rcx, r8
    rcx = v6001;

    // 0x1809770be: add rdi, rcx
    rdi = v5993;

    // 0x1809770c1: add rsi, rcx
    rsi = v6009;

    // 0x1809770c4: sub r8, rcx
    r8 = v6001;

    // 0x1809770c7: neg rsi
    rsi = t97;

    // 0x1809770ca: imul rsi, r10
    rsi = v6047;

    // 0x1809770ce: add rdi, rsi
    rdi = t98;

    // 0x1809770d1: sub r8, rsi
    r8 = t99;

    // 0x1809770d8: add r8, rdi
    r8 = v6059;

    // 0x1809770db: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1809770e3: sub rax, qword ptr [rbp - 0xd8]
    rax = t100;

    // 0x1809770f4: add rcx, rax
    rcx = t101;

    // 0x1809770f7: imul rcx, qword ptr [rbp - 0x70]
    rcx = t102;

    // 0x180977109: mov r12, qword ptr [rbp - 0x30]
    r12 = v2924;

    // 0x18097710d: mov rdx, r12
    rdx = v6131;

    // 0x180977110: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3360;

    // 0x180977117: sub rdx, r10
    rdx = t103;

    // 0x18097711a: add rdx, rax
    rdx = t104;

    // 0x18097711d: sub rdx, rcx
    rdx = t105;

    // 0x18097712a: add r8, rdx
    r8 = t106;

    // 0x18097712d: imul r8, r11
    r8 = v6163;

    // 0x18097713f: sub rdx, r10
    rdx = t107;

    // 0x180977142: sub rdx, rcx
    rdx = t108;

    // 0x180977145: sub rdx, r8
    rdx = t109;

    // 0x180977152: add r9, rdx
    r9 = t110;

    // 0x180977162: mov r13, qword ptr [rbp - 0x60]
    r13 = v4519;

    // 0x18097716d: mov rsi, rdi
    rsi = v6230;

    // 0x180977170: sub rsi, r10
    rsi = t111;

    // 0x180977173: sub rsi, rcx
    rsi = t112;

    // 0x180977176: sub rsi, r8
    rsi = t113;

    // 0x180977179: sub rsi, r9
    rsi = v6256;

    // 0x180977186: add rdx, rsi
    rdx = t114;

    // 0x180977189: mov r11, qword ptr [rbp - 0x40]
    r11 = v2846;

    // 0x18097718d: sub r11, r10
    r11 = t115;

    // 0x180977190: sub r14, r10
    r14 = t116;

    // 0x180977193: imul rdx, rbx
    rdx = v6274;

    // 0x180977197: sub r11, rcx
    r11 = t117;

    // 0x18097719a: sub r11, r8
    r11 = t118;

    // 0x18097719d: sub r11, r9
    r11 = v6312;

    // 0x1809771a0: sub r11, rdx
    r11 = t119;

    // 0x1809771ad: add r11, r10
    r11 = t120;

    // 0x1809771b0: mov rsi, r11
    rsi = v6338;

    // 0x1809771b8: sub r14, rcx
    r14 = t121;

    // 0x1809771bb: sub r14, r8
    r14 = t122;

    // 0x1809771be: sub r14, r9
    r14 = v6360;

    // 0x1809771c1: sub r14, rdx
    r14 = t123;

    // 0x1809771c4: sub r14, rsi
    r14 = v6376;

    // 0x1809771c7: add r14, r10
    r14 = t124;

    // 0x1809771ca: add rcx, qword ptr [rbp - 0xf0]
    rcx = t125;

    // 0x1809771d1: add rcx, r8
    rcx = t126;

    // 0x1809771d4: add rcx, r9
    rcx = v6408;

    // 0x1809771d7: add rcx, rdx
    rcx = t127;

    // 0x1809771da: sub r11, rsi
    r11 = v6338;

    // 0x1809771dd: add rcx, rsi
    rcx = v6424;

    // 0x1809771e0: imul r14, qword ptr [rbp - 0x58]
    r14 = v6392;

    // 0x1809771e5: sub r11, r14
    r11 = t128;

    // 0x1809771e8: add rcx, r14
    rcx = t129;

    // 0x1809771f0: add rcx, r11
    rcx = v6460;

    // 0x1809771fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2903;

    // 0x180977201: sub rax, rdx
    rax = t130;

    // 0x18097720e: add rcx, rax
    rcx = t131;

    // 0x180977211: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4350;

    // 0x180977215: imul rcx, rsi
    rcx = v6511;

    // 0x180977219: add rdx, rcx
    rdx = t132;

    // 0x18097722a: mov r11, r12
    r11 = v6131;

    // 0x18097722d: sub rax, rdx
    rax = t133;

    // 0x18097723a: add r10, rax
    r10 = t134;

    // 0x180977241: sub rdi, rdx
    rdi = t135;

    // 0x180977244: sub rdi, r10
    rdi = v6563;

    // 0x180977251: add rax, rdi
    rax = t136;

    // 0x180977254: add rdx, r10
    rdx = v6525;

    // 0x180977257: add r10, rcx
    r10 = v6521;

    // 0x18097725a: mov rdi, rbx
    rdi = v5991;

    // 0x18097725d: imul rax, rbx
    rax = v6581;

    // 0x180977261: add rdx, rax
    rdx = t137;

    // 0x180977268: add r10, rax
    r10 = t138;

    // 0x180977275: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x180977279: imul rbx, rdx
    rbx = t139;

    // 0x18097727d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3809;

    // 0x180977281: sub rdx, rcx
    rdx = t140;

    // 0x180977284: mov rax, rdx
    rax = v6648;

    // 0x180977287: mov r14, rdx
    r14 = v6648;

    // 0x18097728a: mov rdx, rsi
    rdx = v6519;

    // 0x18097728d: imul rax, rsi
    rax = v6656;

    // 0x180977291: add rcx, rax
    rcx = t141;

    // 0x180977294: sub rbx, rcx
    rbx = t142;

    // 0x180977297: mov r12, rcx
    r12 = v6666;

    // 0x1809772a2: mov r8, r13
    r8 = v6224;

    // 0x1809772a5: add rax, rbx
    rax = v6662;

    // 0x1809772a8: sub r14, rax
    r14 = t143;

    // 0x1809772ab: mov r9, r14
    r9 = v6709;

    // 0x1809772ae: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2859;

    // 0x1809772b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5824;

    // 0x1809772b6: sub rsi, rcx
    rsi = t144;

    // 0x1809772b9: imul rsi, rdx
    rsi = v6723;

    // 0x1809772cb: lea r14, [rsi + rcx]
    r14 = t145;

    // 0x1809772d7: sub rax, r14
    rax = t146;

    // 0x1809772e4: add r14, rax
    r14 = t147;

    // 0x1809772e7: mov rax, r11
    rax = v6539;

    // 0x1809772ea: sub rax, rcx
    rax = t148;

    // 0x1809772ed: add rax, qword ptr [rbp - 8]
    rax = t149;

    // 0x1809772f5: sub rax, rsi
    rax = t150;

    // 0x1809772f8: sub rax, r14
    rax = v6805;

    // 0x180977305: add rax, rcx
    rax = t151;

    // 0x180977308: mov rcx, rdi
    rcx = v6605;

    // 0x18097730b: imul r9, rdi
    r9 = v6717;

    // 0x18097730f: mov r11, r9
    r11 = v6833;

    // 0x180977316: imul rax, rdi
    rax = v6823;

    // 0x180977328: imul rdi, qword ptr [rbp - 0x70]
    rdi = t152;

    // 0x180977337: add rsi, rdi
    rsi = t153;

    // 0x18097733a: mov rax, rdx
    rax = v6660;

    // 0x18097733d: imul rsi, rdx
    rsi = v6873;

    // 0x180977345: sub rdi, rsi
    rdi = t154;

    // 0x180977352: add rdx, rdi
    rdx = t155;

    // 0x18097735d: sub rdi, rdx
    rdi = v6898;

    // 0x18097736a: add rdx, rdi
    rdx = t156;

    // 0x18097736d: imul rdx, rcx
    rdx = v6941;

    // 0x180977371: mov r13, rdx
    r13 = v6949;

    // 0x180977378: mov rdx, rcx
    rdx = v6831;

    // 0x18097737e: mov rax, qword ptr [rbp - 0xf8]
    rax = v4011;

    // 0x180977385: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4548;

    // 0x18097738c: sub rcx, rax
    rcx = t157;

    // 0x180977399: add rsi, rcx
    rsi = t158;

    // 0x18097739c: or rdx, r8
    rdx = v6968;

    // 0x1809773a3: add rsi, rax
    rsi = v6975;

    // 0x1809773a6: mov rax, qword ptr [rbp - 0xc0]
    rax = v5016;

    // 0x1809773ad: sub rax, rsi
    rax = t159;

    // 0x1809773ba: add r15, rax
    r15 = t160;

    // 0x1809773bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2937;

    // 0x1809773c4: sub rcx, r12
    rcx = t161;

    // 0x1809773c7: sub rcx, rbx
    rcx = v7038;

    // 0x1809773ca: mov r9, rbx
    r9 = v6695;

    // 0x1809773cd: sub rcx, r11
    rcx = t162;

    // 0x1809773d0: mov r8, rcx
    r8 = v7056;

    // 0x1809773d3: mov rax, qword ptr [rbp - 0x10]
    rax = v4987;

    // 0x1809773df: sub rdi, r13
    rdi = t163;

    // 0x1809773ec: add r11, rdi
    r11 = t164;

    // 0x1809773f7: mov r11, rax
    r11 = v7066;

    // 0x1809773fa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5282;

    // 0x1809773fe: or r11, rbx
    r11 = v7111;

    // 0x180977404: mov r13, qword ptr [rbp - 0x28]
    r13 = v5389;

    // 0x180977408: or r11, r13
    r11 = v7113;

    // 0x18097740b: neg r10
    r10 = t165;

    // 0x18097740e: imul r10, r11
    r10 = v7136;

    // 0x180977412: add r10, qword ptr [rbp - 0x80]
    r10 = t166;

    // 0x180977416: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180977422: mov rax, qword ptr [rbp - 0x90]
    rax = v2950;

    // 0x180977429: mov r10, qword ptr [rbp - 0x78]
    r10 = v6666;

    // 0x18097742d: sub rax, r10
    rax = t167;

    // 0x180977430: add r10, r9
    r10 = v7171;

    // 0x180977433: sub rax, r9
    rax = v7173;

    // 0x180977436: mov r9, qword ptr [rbp - 0x38]
    r9 = v6833;

    // 0x18097743a: add r10, r9
    r10 = t168;

    // 0x18097743d: sub rax, r9
    rax = t169;

    // 0x180977440: add r10, r8
    r10 = v7199;

    // 0x180977443: sub rax, r8
    rax = v7207;

    // 0x180977446: sub rcx, r8
    rcx = v7056;

    // 0x180977449: imul rax, rbx
    rax = v7223;

    // 0x18097744d: add r10, rax
    r10 = t170;

    // 0x180977450: sub rcx, rax
    rcx = t171;

    // 0x180977457: add rcx, r10
    rcx = v7243;

    // 0x180977462: mov rax, qword ptr [rbp - 0x48]
    rax = v6741;

    // 0x180977466: add rax, r14
    rax = v7282;

    // 0x180977469: add r14, qword ptr [rbp - 0x18]
    r14 = v6731;

    // 0x18097746d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6850;

    // 0x180977471: add rax, rcx
    rax = t172;

    // 0x180977474: add r14, rcx
    r14 = t173;

    // 0x180977477: neg r14
    r14 = t174;

    // 0x18097747a: imul r14, r11
    r14 = v7318;

    // 0x18097747e: add r14, rax
    r14 = t175;

    // 0x180977489: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2989;

    // 0x1809774a4: or rdx, r13
    rdx = v7120;

    // 0x1809774a7: imul rdx, rax
    rdx = v7361;

    // 0x1809774ba: mov rax, qword ptr [rbp - 0xb8]
    rax = v5447;

    // 0x1809774c1: sub rax, rsi
    rax = t176;

    // 0x1809774c4: sub rax, r15
    rax = v7401;

    // 0x1809774c7: mov rcx, rax
    rcx = v7409;

    // 0x1809774d4: add rax, rcx
    rax = t177;

    // 0x1809774d7: add rsi, qword ptr [rbp - 0x98]
    rsi = t178;

    // 0x1809774de: add rsi, r15
    rsi = v7429;

    // 0x1809774eb: add rcx, rsi
    rcx = t179;

    // 0x1809774f2: add rcx, rax
    rcx = v7447;

    // 0x180977507: imul rax, qword ptr [rbp - 0x70]
    rax = t180;

    // 0x18097750c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7094;

    // 0x180977510: sub rdi, rsi
    rdi = v7076;

    // 0x18097751d: add rcx, rdi
    rcx = t181;

    // 0x180977520: imul rcx, rbx
    rcx = v7496;

    // 0x180977524: sub rdi, rcx
    rdi = t182;

    // 0x180977531: add rdx, rdi
    rdx = t183;

    // 0x180977538: add rax, qword ptr [rbp - 0x100]
    rax = t184;

    // 0x18097753f: add rax, qword ptr [rbp - 0x50]
    rax = t185;

    // 0x180977543: add rax, qword ptr [rbp - 0x40]
    rax = v7538;

    // 0x180977547: add rax, qword ptr [rbp - 8]
    rax = t186;

    // 0x18097754b: add rax, rsi
    rax = v7554;

    // 0x18097754e: add rax, rcx
    rax = t187;

    // 0x180977551: add rax, rdx
    rax = v7570;

    // 0x18097755e: add rcx, rax
    rcx = t188;

    // 0x180977561: add rcx, qword ptr [rbp - 0xb0]
    rcx = t189;

    // 0x18097756f: pop rbp
    rbp = v2057;

    // 0x1803e64c3: mov rsp, r12
    rsp = v7156;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5771;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6079;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6472;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7148;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7263;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7330;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7380;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7646;

    // 0x18014a178: mov rax, rcx
    rax = v7644;

    // 0x18014a185: mov rsi, rcx
    rsi = v7644;

    // 0x18014a188: imul rsi, r11
    rsi = t190;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7752;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t191;

    // 0x18014a193: mov rcx, rsi
    rcx = v7752;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t192;

    // 0x18014a19a: shr rdx, cl
    rdx = t193;

    // 0x18014a19d: xor rdx, rsi
    rdx = t194;

    // 0x18014a1a0: imul rdx, r11
    rdx = t195;

    // 0x18014a1a4: xor rdx, rax
    rdx = t196;

    // 0x18014a1b1: imul rax, rdx
    rax = t197;

    // 0x18014a1bf: xor rcx, rax
    rcx = t198;

    // 0x18014a1d1: imul rdx, rax
    rdx = t199;

    // 0x18014a1df: xor rsi, rdx
    rsi = t200;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7807;

    // 0x18014a1ea: mov rax, r11
    rax = v7837;

    // 0x18014a1ed: mul r10
    rax = t201;
    rdx = t202;

    // 0x18014a1f0: div r8
    rax = t203;
    rdx = t204;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001feebf = t226;
    *(uint8_t*)0x7fff001feebe = t227;
    *(uint8_t*)0x7fff001feebd = t228;
    *(uint8_t*)0x7fff001feebc = t229;
    *(uint8_t*)0x7fff001feebb = t230;
    *(uint8_t*)0x7fff001feeba = t231;
    *(uint8_t*)0x7fff001feeb9 = t232;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t233;
    *(uint8_t*)0x7fff001feec6 = t234;
    *(uint8_t*)0x7fff001feec5 = t235;
    *(uint8_t*)0x7fff001feec4 = t236;
    *(uint8_t*)0x7fff001feec3 = t237;
    *(uint8_t*)0x7fff001feec2 = t238;
    *(uint8_t*)0x7fff001feec1 = t239;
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
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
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
    *(uint8_t*)0x7fff001feeff = t247;
    *(uint8_t*)0x7fff001feefe = t248;
    *(uint8_t*)0x7fff001feefd = t249;
    *(uint8_t*)0x7fff001feefc = t250;
    *(uint8_t*)0x7fff001feefb = t251;
    *(uint8_t*)0x7fff001feefa = t252;
    *(uint8_t*)0x7fff001feef9 = t253;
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
    *(uint8_t*)0x7fff001fef0f = t254;
    *(uint8_t*)0x7fff001fef0e = t255;
    *(uint8_t*)0x7fff001fef0d = t256;
    *(uint8_t*)0x7fff001fef0c = t257;
    *(uint8_t*)0x7fff001fef0b = t258;
    *(uint8_t*)0x7fff001fef0a = t259;
    *(uint8_t*)0x7fff001fef09 = t260;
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
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t282;
    *(uint8_t*)0x7fff001fefbe = t283;
    *(uint8_t*)0x7fff001fefbd = t284;
    *(uint8_t*)0x7fff001fefbc = t285;
    *(uint8_t*)0x7fff001fefbb = t286;
    *(uint8_t*)0x7fff001fefba = t287;
    *(uint8_t*)0x7fff001fefb9 = t288;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c9914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c43ea1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c43eb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809765fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18097660a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb7;
    *(uint8_t*)0x7fff001fed9e = 0x79;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0x2b;
    *(uint8_t*)0x7fff001fed9a = 0xaa;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180976616: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18097661f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t296;
    *(uint8_t*)0x7fff001fee1e = t297;
    *(uint8_t*)0x7fff001fee1d = t298;
    *(uint8_t*)0x7fff001fee1c = t299;
    *(uint8_t*)0x7fff001fee1b = t300;
    *(uint8_t*)0x7fff001fee1a = t301;
    *(uint8_t*)0x7fff001fee19 = t302;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x18097662d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t303;
    *(uint8_t*)0x7fff001fee2e = t304;
    *(uint8_t*)0x7fff001fee2d = t305;
    *(uint8_t*)0x7fff001fee2c = t306;
    *(uint8_t*)0x7fff001fee2b = t307;
    *(uint8_t*)0x7fff001fee2a = t308;
    *(uint8_t*)0x7fff001fee29 = t309;
    *(uint64_t*)0x7fff001fee28 = v2833;

    // 0x180976639: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t310;
    *(uint8_t*)0x7fff001fedf6 = t311;
    *(uint8_t*)0x7fff001fedf5 = t312;
    *(uint8_t*)0x7fff001fedf4 = t313;
    *(uint8_t*)0x7fff001fedf3 = t314;
    *(uint8_t*)0x7fff001fedf2 = t315;
    *(uint8_t*)0x7fff001fedf1 = t316;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x18097665a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t317;
    *(uint8_t*)0x7fff001fede6 = t318;
    *(uint8_t*)0x7fff001fede5 = t319;
    *(uint8_t*)0x7fff001fede4 = t320;
    *(uint8_t*)0x7fff001fede3 = t321;
    *(uint8_t*)0x7fff001fede2 = t322;
    *(uint8_t*)0x7fff001fede1 = t323;
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x18097666a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbdc712aded285496;

    // 0x180976685: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v2911;

    // 0x180976694: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2924;

    // 0x1809766a0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t331;
    *(uint8_t*)0x7fff001fed1e = t332;
    *(uint8_t*)0x7fff001fed1d = t333;
    *(uint8_t*)0x7fff001fed1c = t334;
    *(uint8_t*)0x7fff001fed1b = t335;
    *(uint8_t*)0x7fff001fed1a = t336;
    *(uint8_t*)0x7fff001fed19 = t337;
    *(uint64_t*)0x7fff001fed18 = v2937;

    // 0x1809766af: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x1809766be: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t338;
    *(uint8_t*)0x7fff001fed6e = t339;
    *(uint8_t*)0x7fff001fed6d = t340;
    *(uint8_t*)0x7fff001fed6c = t341;
    *(uint8_t*)0x7fff001fed6b = t342;
    *(uint8_t*)0x7fff001fed6a = t343;
    *(uint8_t*)0x7fff001fed69 = t344;
    *(uint64_t*)0x7fff001fed68 = v2963;

    // 0x1809766cd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t345;
    *(uint8_t*)0x7fff001fedfe = t346;
    *(uint8_t*)0x7fff001fedfd = t347;
    *(uint8_t*)0x7fff001fedfc = t348;
    *(uint8_t*)0x7fff001fedfb = t349;
    *(uint8_t*)0x7fff001fedfa = t350;
    *(uint8_t*)0x7fff001fedf9 = t351;
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x1809766d9: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2989;

    // 0x1809766fd: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180976716: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180976761: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fed10 = v3145;

    // 0x180976768: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t352;
    *(uint8_t*)0x7fff001fedb6 = t353;
    *(uint8_t*)0x7fff001fedb5 = t354;
    *(uint8_t*)0x7fff001fedb4 = t355;
    *(uint8_t*)0x7fff001fedb3 = t356;
    *(uint8_t*)0x7fff001fedb2 = t357;
    *(uint8_t*)0x7fff001fedb1 = t358;
    *(uint64_t*)0x7fff001fedb0 = v2903;

    // 0x180976780: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xb0;
    *(uint8_t*)0x7fff001fed2e = 0x28;
    *(uint8_t*)0x7fff001fed2d = 0x5e;
    *(uint8_t*)0x7fff001fed2c = 0x1d;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0x67;
    *(uint8_t*)0x7fff001fed29 = 0xae;
    *(uint64_t*)0x7fff001fed28 = v3205;

    // 0x180976794: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0x85;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0x7;
    *(uint8_t*)0x7fff001fed23 = 0xe4;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0x23;
    *(uint64_t*)0x7fff001fed20 = v3225;

    // 0x18097679b: mov qword ptr [rax + r9], rdx
    *(uint64_t*)0x7fff001fed10 = v3225;

    // 0x180976800: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xae;
    *(uint8_t*)0x7fff001fed5e = 0x1f;
    *(uint8_t*)0x7fff001fed5d = 0xb8;
    *(uint8_t*)0x7fff001fed5c = 0x28;
    *(uint8_t*)0x7fff001fed5b = 0x78;
    *(uint8_t*)0x7fff001fed5a = 0xa3;
    *(uint8_t*)0x7fff001fed59 = 0x2c;
    *(uint64_t*)0x7fff001fed58 = v3342;

    // 0x18097680b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t359;
    *(uint8_t*)0x7fff001fed56 = t360;
    *(uint8_t*)0x7fff001fed55 = t361;
    *(uint8_t*)0x7fff001fed54 = t362;
    *(uint8_t*)0x7fff001fed53 = t363;
    *(uint8_t*)0x7fff001fed52 = t364;
    *(uint8_t*)0x7fff001fed51 = t365;
    *(uint64_t*)0x7fff001fed50 = v3360;

    // 0x180976822: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v3375;

    // 0x18097683a: cmp r15, r8
    *(bytes<0>*)<sym> = 0x6dd173b2c3f4d814;

    // 0x180976841: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3417;

    // 0x180976876: cmp r15, r8
    *(bytes<0>*)<sym> = 0x185803230c7168ee;

    // 0x180976887: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fed17 = t373;
    *(uint8_t*)0x7fff001fed16 = t374;
    *(uint8_t*)0x7fff001fed15 = t375;
    *(uint8_t*)0x7fff001fed14 = t376;
    *(uint8_t*)0x7fff001fed13 = t377;
    *(uint8_t*)0x7fff001fed12 = t378;
    *(uint8_t*)0x7fff001fed11 = t379;
    *(uint64_t*)0x7fff001fed10 = v3383;

    // 0x1809768b1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x1809768c2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x180976907: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x180330fef = 0x0;
    *(uint8_t*)0x180330fee = 0x0;
    *(uint8_t*)0x180330fed = 0x0;
    *(uint8_t*)0x180330fec = 0x0;
    *(uint8_t*)0x180330feb = 0x0;
    *(uint8_t*)0x180330fea = 0x0;
    *(uint8_t*)0x180330fe9 = 0x0;
    *(uint64_t*)0x180330fe8 = v3633;

    // 0x180976a0d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t380;
    *(uint8_t*)0x7fff001fedbe = t381;
    *(uint8_t*)0x7fff001fedbd = t382;
    *(uint8_t*)0x7fff001fedbc = t383;
    *(uint8_t*)0x7fff001fedbb = t384;
    *(uint8_t*)0x7fff001fedba = t385;
    *(uint8_t*)0x7fff001fedb9 = t386;
    *(uint64_t*)0x7fff001fedb8 = v3809;

    // 0x180976a47: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t387;
    *(uint8_t*)0x7fff001fed3e = t388;
    *(uint8_t*)0x7fff001fed3d = t389;
    *(uint8_t*)0x7fff001fed3c = t390;
    *(uint8_t*)0x7fff001fed3b = t391;
    *(uint8_t*)0x7fff001fed3a = t392;
    *(uint8_t*)0x7fff001fed39 = t393;
    *(uint64_t*)0x7fff001fed38 = v4011;

    // 0x180976a9e: cmp r15, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x180976aab: and r9d, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x180976aae: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t396;
    *(uint8_t*)0x7fff001fedc6 = t397;
    *(uint8_t*)0x7fff001fedc5 = t398;
    *(uint8_t*)0x7fff001fedc4 = t399;
    *(uint8_t*)0x7fff001fedc3 = t400;
    *(uint8_t*)0x7fff001fedc2 = t401;
    *(uint8_t*)0x7fff001fedc1 = t402;
    *(uint64_t*)0x7fff001fedc0 = v4128;

    // 0x180976af9: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180976b6b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4350;

    // 0x180976bc5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb3fe3e7b81f8b022;

    // 0x180976bfb: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4519;

    // 0x180976c09: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x4;
    *(uint8_t*)0x7fff001fed66 = 0x9e;
    *(uint8_t*)0x7fff001fed65 = 0x55;
    *(uint8_t*)0x7fff001fed64 = 0x32;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0x9;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v4548;

    // 0x180976ceb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4812;

    // 0x180976d3d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb034a16938fc65d0;

    // 0x180976d4e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t403;
    *(uint8_t*)0x7fff001fed96 = t404;
    *(uint8_t*)0x7fff001fed95 = t405;
    *(uint8_t*)0x7fff001fed94 = t406;
    *(uint8_t*)0x7fff001fed93 = t407;
    *(uint8_t*)0x7fff001fed92 = t408;
    *(uint8_t*)0x7fff001fed91 = t409;
    *(uint64_t*)0x7fff001fed90 = v4924;

    // 0x180976d91: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4987;

    // 0x180976d9f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xee;
    *(uint8_t*)0x7fff001fed76 = 0xbc;
    *(uint8_t*)0x7fff001fed75 = 0xa4;
    *(uint8_t*)0x7fff001fed74 = 0x9c;
    *(uint8_t*)0x7fff001fed73 = 0x78;
    *(uint8_t*)0x7fff001fed72 = 0xd1;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v5016;

    // 0x180976e86: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5282;

    // 0x180976ed0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x79177e0d2bede162;

    // 0x180976f12: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x46;
    *(uint8_t*)0x7fff001fed7e = 0xf3;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x6a;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0x39;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v5447;

    // 0x180976f56: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t410;
    *(uint8_t*)0x7fff001fed86 = t411;
    *(uint8_t*)0x7fff001fed85 = t412;
    *(uint8_t*)0x7fff001fed84 = t413;
    *(uint8_t*)0x7fff001fed83 = t414;
    *(uint8_t*)0x7fff001fed82 = t415;
    *(uint8_t*)0x7fff001fed81 = t416;
    *(uint64_t*)0x7fff001fed80 = v5539;

    // 0x180976ffa: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5389;

    // 0x180977009: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t417;
    *(uint8_t*)0x7fff001fee46 = t418;
    *(uint8_t*)0x7fff001fee45 = t419;
    *(uint8_t*)0x7fff001fee44 = t420;
    *(uint8_t*)0x7fff001fee43 = t421;
    *(uint8_t*)0x7fff001fee42 = t422;
    *(uint8_t*)0x7fff001fee41 = t423;
    *(uint64_t*)0x7fff001fee40 = v5547;

    // 0x18097700c: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t424;
    *(uint8_t*)0x7fff001fee7e = t425;
    *(uint8_t*)0x7fff001fee7d = t426;
    *(uint8_t*)0x7fff001fee7c = t427;
    *(uint8_t*)0x7fff001fee7b = t428;
    *(uint8_t*)0x7fff001fee7a = t429;
    *(uint8_t*)0x7fff001fee79 = t430;
    *(uint64_t*)0x7fff001fee78 = v5771;

    // 0x180977031: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5824;

    // 0x18097708a: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v5927;

    // 0x1809770df: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t431;
    *(uint8_t*)0x7fff001feebe = t432;
    *(uint8_t*)0x7fff001feebd = t433;
    *(uint8_t*)0x7fff001feebc = t434;
    *(uint8_t*)0x7fff001feebb = t435;
    *(uint8_t*)0x7fff001feeba = t436;
    *(uint8_t*)0x7fff001feeb9 = t437;
    *(uint64_t*)0x7fff001feeb8 = v6079;

    // 0x1809771f3: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t438;
    *(uint8_t*)0x7fff001feec6 = t439;
    *(uint8_t*)0x7fff001feec5 = t440;
    *(uint8_t*)0x7fff001feec4 = t441;
    *(uint8_t*)0x7fff001feec3 = t442;
    *(uint8_t*)0x7fff001feec2 = t443;
    *(uint8_t*)0x7fff001feec1 = t444;
    *(uint64_t*)0x7fff001feec0 = v6472;

    // 0x180977264: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v6611;

    // 0x18097729a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v6666;

    // 0x1809772cf: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v6741;

    // 0x1809772d3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v6731;

    // 0x180977312: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t473;
    *(uint8_t*)0x7fff001fedfe = t474;
    *(uint8_t*)0x7fff001fedfd = t475;
    *(uint8_t*)0x7fff001fedfc = t476;
    *(uint8_t*)0x7fff001fedfb = t477;
    *(uint8_t*)0x7fff001fedfa = t478;
    *(uint8_t*)0x7fff001fedf9 = t479;
    *(uint64_t*)0x7fff001fedf8 = v6833;

    // 0x18097731a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t480;
    *(uint8_t*)0x7fff001fee06 = t481;
    *(uint8_t*)0x7fff001fee05 = t482;
    *(uint8_t*)0x7fff001fee04 = t483;
    *(uint8_t*)0x7fff001fee03 = t484;
    *(uint8_t*)0x7fff001fee02 = t485;
    *(uint8_t*)0x7fff001fee01 = t486;
    *(uint64_t*)0x7fff001fee00 = v6850;

    // 0x180977341: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v6883;

    // 0x180977359: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6916;

    // 0x180977374: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t494;
    *(uint8_t*)0x7fff001fee2e = t495;
    *(uint8_t*)0x7fff001fee2d = t496;
    *(uint8_t*)0x7fff001fee2c = t497;
    *(uint8_t*)0x7fff001fee2b = t498;
    *(uint8_t*)0x7fff001fee2a = t499;
    *(uint8_t*)0x7fff001fee29 = t500;
    *(uint64_t*)0x7fff001fee28 = v6949;

    // 0x1809773f3: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7094;

    // 0x18097741a: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t501;
    *(uint8_t*)0x7fff001feee6 = t502;
    *(uint8_t*)0x7fff001feee5 = t503;
    *(uint8_t*)0x7fff001feee4 = t504;
    *(uint8_t*)0x7fff001feee3 = t505;
    *(uint8_t*)0x7fff001feee2 = t506;
    *(uint8_t*)0x7fff001feee1 = t507;
    *(uint64_t*)0x7fff001feee0 = v7148;

    // 0x18097745a: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t508;
    *(uint8_t*)0x7fff001fef0e = t509;
    *(uint8_t*)0x7fff001fef0d = t510;
    *(uint8_t*)0x7fff001fef0c = t511;
    *(uint8_t*)0x7fff001fef0b = t512;
    *(uint8_t*)0x7fff001fef0a = t513;
    *(uint8_t*)0x7fff001fef09 = t514;
    *(uint64_t*)0x7fff001fef08 = v7263;

    // 0x180977481: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v7330;

    // 0x1809774b2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7380;

    // 0x1809774f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t522;
    *(uint8_t*)0x7fff001fefde = t523;
    *(uint8_t*)0x7fff001fefdd = t524;
    *(uint8_t*)0x7fff001fefdc = t525;
    *(uint8_t*)0x7fff001fefdb = t526;
    *(uint8_t*)0x7fff001fefda = t527;
    *(uint8_t*)0x7fff001fefd9 = t528;
    *(uint64_t*)0x7fff001fefd8 = v7459;

    // 0x1803e64c6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803e64cb;

    // 0x1803e64d3: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803e64d8;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t529;
    *(uint8_t*)0x7fff001feff6 = t530;
    *(uint8_t*)0x7fff001feff5 = t531;
    *(uint8_t*)0x7fff001feff4 = t532;
    *(uint8_t*)0x7fff001feff3 = t533;
    *(uint8_t*)0x7fff001feff2 = t534;
    *(uint8_t*)0x7fff001feff1 = t535;
    *(uint64_t*)0x7fff001feff0 = v7672;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t536;
    *(uint8_t*)0x7fff001fefee = t537;
    *(uint8_t*)0x7fff001fefed = t538;
    *(uint8_t*)0x7fff001fefec = t539;
    *(uint8_t*)0x7fff001fefeb = t540;
    *(uint8_t*)0x7fff001fefea = t541;
    *(uint8_t*)0x7fff001fefe9 = t542;
    *(uint64_t*)0x7fff001fefe8 = v7630;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t543;
    *(uint8_t*)0x7fff001fefe6 = t544;
    *(uint8_t*)0x7fff001fefe5 = t545;
    *(uint8_t*)0x7fff001fefe4 = t546;
    *(uint8_t*)0x7fff001fefe3 = t547;
    *(uint8_t*)0x7fff001fefe2 = t548;
    *(uint8_t*)0x7fff001fefe1 = t549;
    *(uint64_t*)0x7fff001fefe0 = v7664;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7658;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t550;
```
