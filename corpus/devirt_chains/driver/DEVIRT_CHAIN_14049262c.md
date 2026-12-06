# Devirtualized pseudocode — chain driver_14049262c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049262c` |
| seed | `0x4fba82550063fdf5` |
| insns_emulated | `3920` |
| expected_insns | `804` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3173 |
| raw mem_writes | 6942 |
| stmts after lifting | 10115 |
| constant-only writes before fold | 7721 |
| constant-only writes after fold  | 7721 |
| byte-stores coalesced | 748 |
| stmts killed by DCE | 5855 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x7fff001feb94
   r13 = 0x2000000
   rsp = 0x7fff001fea40
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2943 + v2935)
    t2 = (v2935 + v2053)
    t3 = (v2985 + v2057)
    t4 = (v3516 ^ v3512)
    t5 = (v3518 * v3512)
    t6 = (v3529 >> 0x3c)
    t7 = (v3538 >> 0x20)
    t8 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
    t9 = (v3556 ^ v3554)
   t10 = (v3558 * v3554)
   t11 = (v3569 >> 0x3c)
   t12 = (v3578 >> 0x20)
   t13 = (v3580 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t14 = (v3547 ^ v3525)
   t15 = (v3594 * v3512)
   t16 = (v3587 ^ v3565)
   t17 = (v3605 * v3554)
   t18 = (v3601 ^ v3612)
   t19 = (v3623 + v3616)
   t20 = (v3635 ^ v3633)
   t21 = (v3637 * v3633)
   t22 = (v3648 >> 0x3c)
   t23 = (v3657 >> 0x20)
   t24 = (v3659 >> (zext<64>(extract<7:0>(v3650)) & 0x3f))
   t25 = (v3666 ^ v3644)
   t26 = (v3673 * v3633)
   t27 = (v3680 ^ v3612)
   t28 = (v3691 ^ v3684)
   t29 = (v3702 ^ v3700)
   t30 = (v3715 * v3700)
   t31 = (v3726 >> 0x3c)
   t32 = (v3735 >> 0x20)
   t33 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t34 = (v3744 ^ v3722)
   t35 = (v3751 * v3700)
   t36 = (v3758 ^ v3612)
   t37 = (v3769 ^ v3762)
   t38 = (v3771 | v3693)
   t39 = concat(0x0, ((v3790 == 1) ? 0x1 : 0x0))
   t40 = (v3796 ^ v3794)
   t41 = (v3798 * v3794)
   t42 = (v3809 >> 0x3c)
   t43 = (v3818 >> 0x20)
   t44 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t45 = (v3827 ^ v3805)
   t46 = (v3834 * v3794)
   t47 = (v3841 ^ v3612)
   t48 = concat(0x0, ((v3860 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3866)
   t50 = (v3889 ^ v3885)
   t51 = (v3891 * v3885)
   t52 = (v3902 >> 0x3c)
   t53 = (v3911 >> 0x20)
   t54 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t55 = (v3929 ^ v3927)
   t56 = (v3931 * v3927)
   t57 = (v3942 >> 0x3c)
   t58 = (v3951 >> 0x20)
   t59 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t60 = (v3920 ^ v3898)
   t61 = (v3967 * v3885)
   t62 = (v3960 ^ v3938)
   t63 = (v3978 * v3927)
   t64 = (v3974 ^ v3985)
   t65 = (v3996 ^ v3989)
   t66 = (v4007 ^ v4005)
   t67 = (v4009 * v4005)
   t68 = (v4020 >> 0x3c)
   t69 = (v4029 >> 0x20)
   t70 = (v4031 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
   t71 = (v4038 ^ v4016)
   t72 = (v4045 * v4005)
   t73 = (v4052 ^ v3985)
   t74 = (v4063 ^ v4056)
   t75 = (v4074 ^ v4072)
   t76 = (v4076 * v4072)
   t77 = (v4087 >> 0x3c)
   t78 = (v4096 >> 0x20)
   t79 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t80 = (v4065 | v3998)
   t81 = (v4105 ^ v4083)
   t82 = (v4119 * v4072)
   t83 = (v4126 ^ v3985)
   t84 = (v4137 ^ v4130)
   t85 = (v3625 * v3867)
   t86 = (v4174 - v4146)
   t87 = (v4139 | v4112)
   t88 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t89 = (v3887 ^ v4219)
   t90 = (v4221 * v4219)
   t91 = (v4232 >> 0x3c)
   t92 = (v4241 >> 0x20)
   t93 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t94 = (v4250 ^ v4228)
   t95 = (v4257 * v4219)
   t96 = (v4264 ^ v3985)
   t97 = (v4268 - v4275)
   t98 = (v4302 + v4283)
   t99 = (v4435 - v4356)
  t100 = (v5096 - v4356)
  t101 = (v5127 + v5119)
  t102 = (v5369 - v5361)
  t103 = (v5554 - v4356)
  t104 = (v5588 + v5580)
  t105 = (v5361 + v3150)
  t106 = (v5614 + v5606)
  t107 = (v5658 - v5651)
  t108 = (v5660 + v5668)
  t109 = (v5874 + v5837)
  t110 = (v5897 * v5899)
  t111 = (v5937 * v5939)
  t112 = (v6104 + v5837)
  t113 = (v6136 - v6129)
  t114 = (v6146 + v6138)
  t115 = (v6158 + v6166)
  t116 = (v6226 - v6228)
  t117 = (v6230 + v5547)
  t118 = (v6246 - v6228)
  t119 = (v6270 + v6262)
  t120 = (v6288 + v6280)
  t121 = (v6532 * v6534)
  t122 = (v6540 * v6534)
  t123 = (v6546 + v6542)
  t124 = (v6568 + v6560)
  t125 = (v6590 + v6582)
  t126 = (v6612 + v6604)
  t127 = (v6634 + v6626)
  t128 = (v6656 + v6648)
  t129 = (v6536 + v6425)
  t130 = (v6726 + v6718)
  t131 = (v6728 + v5628)
  t132 = zext<?>(v7628)
  t133 = zext<?>(v7705)
  t134 = zext<?>(v7858)
  t135 = zext<?>(v8087)
  t136 = zext<?>(v8126)
  t137 = zext<?>(v8203)
  t138 = zext<?>(v8318)
  t139 = zext<?>(v8357)
  t140 = zext<?>(v8396)
  t141 = zext<?>(v9840)
  t142 = zext<?>(v10069)
  t143 = zext<?>(v10298)
  t144 = zext<?>(v10337)
  t145 = zext<?>(v10414)
  t146 = zext<?>(v10567)
  t147 = (v14593 - v14586)
  t148 = (v14576 + v14595)
  t149 = (v14508 - v14628)
  t150 = (v14645 + v14638)
  t151 = (v14685 + v14677)
  t152 = zext<?>(v15520)
  t153 = zext<?>(v15939)
  t154 = zext<?>(v15978)
  t155 = zext<?>(v16093)
  t156 = zext<?>(v16208)
  t157 = (v18564 ^ v18560)
  t158 = (v18566 * v18560)
  t159 = (v18577 >> 0x3c)
  t160 = (v18586 >> 0x20)
  t161 = (v18588 >> (zext<64>(extract<7:0>(v18579)) & 0x3f))
  t162 = (v18595 ^ v18573)
  t163 = (v18617 * v18560)
  t164 = (v18630 ^ v18628)
  t165 = (v18634 * v18628)
  t166 = (v18645 >> 0x3c)
  t167 = (v18654 >> 0x20)
  t168 = (v18656 >> (zext<64>(extract<7:0>(v18647)) & 0x3f))
  t169 = (v18663 ^ v18641)
  t170 = (v18670 * v18628)
  t171 = (v18677 ^ v18624)
  t172 = (v18690 ^ v18688)
  t173 = (v18692 * v18688)
  t174 = (v18703 >> 0x3c)
  t175 = (v18712 >> 0x20)
  t176 = (v18714 >> (zext<64>(extract<7:0>(v18705)) & 0x3f))
  t177 = (v18728 ^ v18681)
  t178 = (v18721 ^ v18699)
  t179 = (v18737 * v18688)
  t180 = (v18744 ^ v18624)
  t181 = (v18755 ^ v18748)
  t182 = (v18757 | v18730)
  t183 = concat(extract<63:8>(v18828), ((v18833 == 1) ? 0x1 : 0x0))
  t184 = (v18839 ^ v18837)
  t185 = (v18841 * v18837)
  t186 = (v18852 >> 0x3c)
  t187 = (v18861 >> 0x20)
  t188 = (v18863 >> (zext<64>(extract<7:0>(v18854)) & 0x3f))
  t189 = (v18870 ^ v18848)
  t190 = (v18877 * v18837)
  t191 = concat(extract<63:8>(v18828), 0x0)
  t192 = (v18884 ^ v18624)
  t193 = concat(0x0, ((v18910 == 1) ? 0x1 : 0x0))
  t194 = (v18632 ^ v18416)
  t195 = (v18927 * v18416)
  t196 = (v18938 >> 0x3c)
  t197 = (v18947 >> 0x20)
  t198 = (v18949 >> (zext<64>(extract<7:0>(v18940)) & 0x3f))
  t199 = (v18956 ^ v18934)
  t200 = (v18963 * v18416)
  t201 = (v18970 ^ v18624)
  t202 = (v19018 + v19010)
  t203 = (v20012 - v20005)
  t204 = (v20297 + v20299)
  t205 = (v20299 - v20186)
  t206 = (v20309 - v20290)
  t207 = (v20325 + v20317)
  t208 = (v20301 + v20413)
  t209 = (v20589 + v20577)
  t210 = (v20611 + v20603)
  t211 = zext<?>(v22513)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2945)
  t297 = extract<55:48>(v2945)
  t298 = extract<47:40>(v2945)
  t299 = extract<39:32>(v2945)
  t300 = extract<31:24>(v2945)
  t301 = extract<23:16>(v2945)
  t302 = extract<15:8>(v2945)
  t303 = extract<63:56>(v2964)
  t304 = extract<55:48>(v2964)
  t305 = extract<47:40>(v2964)
  t306 = extract<39:32>(v2964)
  t307 = extract<31:24>(v2964)
  t308 = extract<23:16>(v2964)
  t309 = extract<15:8>(v2964)
  t310 = extract<63:56>(v2992)
  t311 = extract<55:48>(v2992)
  t312 = extract<47:40>(v2992)
  t313 = extract<39:32>(v2992)
  t314 = extract<31:24>(v2992)
  t315 = extract<23:16>(v2992)
  t316 = extract<15:8>(v2992)
  t317 = extract<63:56>(v3163)
  t318 = extract<55:48>(v3163)
  t319 = extract<47:40>(v3163)
  t320 = extract<39:32>(v3163)
  t321 = extract<31:24>(v3163)
  t322 = extract<23:16>(v3163)
  t323 = extract<15:8>(v3163)
  t324 = extract<63:56>(v3176)
  t325 = extract<55:48>(v3176)
  t326 = extract<47:40>(v3176)
  t327 = extract<39:32>(v3176)
  t328 = extract<31:24>(v3176)
  t329 = extract<23:16>(v3176)
  t330 = extract<15:8>(v3176)
  t331 = extract<63:56>(v3193)
  t332 = extract<55:48>(v3193)
  t333 = extract<47:40>(v3193)
  t334 = extract<39:32>(v3193)
  t335 = extract<31:24>(v3193)
  t336 = extract<23:16>(v3193)
  t337 = extract<15:8>(v3193)
  t338 = extract<63:56>(v3208)
  t339 = extract<55:48>(v3208)
  t340 = extract<47:40>(v3208)
  t341 = extract<39:32>(v3208)
  t342 = extract<31:24>(v3208)
  t343 = extract<23:16>(v3208)
  t344 = extract<15:8>(v3208)
  t345 = extract<63:56>(v3221)
  t346 = extract<55:48>(v3221)
  t347 = extract<47:40>(v3221)
  t348 = extract<39:32>(v3221)
  t349 = extract<31:24>(v3221)
  t350 = extract<23:16>(v3221)
  t351 = extract<15:8>(v3221)
  t352 = extract<63:56>(v3514)
  t353 = extract<55:48>(v3514)
  t354 = extract<47:40>(v3514)
  t355 = extract<39:32>(v3514)
  t356 = extract<31:24>(v3514)
  t357 = extract<23:16>(v3514)
  t358 = extract<15:8>(v3514)
  t359 = (v3845 - v3852)
  t360 = (extract<31:0>(v3864) & extract<31:0>(v3792))
  t361 = extract<63:56>(v3867)
  t362 = extract<55:48>(v3867)
  t363 = extract<47:40>(v3867)
  t364 = extract<39:32>(v3867)
  t365 = extract<31:24>(v3866)
  t366 = extract<23:16>(v3866)
  t367 = extract<15:8>(v3866)
  t368 = extract<63:56>(v5628)
  t369 = extract<55:48>(v5628)
  t370 = extract<47:40>(v5628)
  t371 = extract<39:32>(v5628)
  t372 = extract<31:24>(v5628)
  t373 = extract<23:16>(v5628)
  t374 = extract<15:8>(v5628)
  t375 = extract<63:56>(v5636)
  t376 = extract<55:48>(v5636)
  t377 = extract<47:40>(v5636)
  t378 = extract<39:32>(v5636)
  t379 = extract<31:24>(v5636)
  t380 = extract<23:16>(v5636)
  t381 = extract<15:8>(v5636)
  t382 = extract<63:56>(v5878)
  t383 = extract<55:48>(v5878)
  t384 = extract<47:40>(v5878)
  t385 = extract<39:32>(v5878)
  t386 = extract<31:24>(v5878)
  t387 = extract<23:16>(v5878)
  t388 = extract<15:8>(v5878)
  t389 = extract<63:56>(v5909)
  t390 = extract<55:48>(v5909)
  t391 = extract<47:40>(v5909)
  t392 = extract<39:32>(v5909)
  t393 = extract<31:24>(v5909)
  t394 = extract<23:16>(v5909)
  t395 = extract<15:8>(v5909)
  t396 = extract<63:56>(v5949)
  t397 = extract<55:48>(v5949)
  t398 = extract<47:40>(v5949)
  t399 = extract<39:32>(v5949)
  t400 = extract<31:24>(v5949)
  t401 = extract<23:16>(v5949)
  t402 = extract<15:8>(v5949)
  t403 = extract<63:56>(v6083)
  t404 = extract<55:48>(v6083)
  t405 = extract<47:40>(v6083)
  t406 = extract<39:32>(v6083)
  t407 = extract<31:24>(v6083)
  t408 = extract<23:16>(v6083)
  t409 = extract<15:8>(v6083)
  t410 = extract<63:56>(v6108)
  t411 = extract<55:48>(v6108)
  t412 = extract<47:40>(v6108)
  t413 = extract<39:32>(v6108)
  t414 = extract<31:24>(v6108)
  t415 = extract<23:16>(v6108)
  t416 = extract<15:8>(v6108)
  t417 = extract<63:56>(v6170)
  t418 = extract<55:48>(v6170)
  t419 = extract<47:40>(v6170)
  t420 = extract<39:32>(v6170)
  t421 = extract<31:24>(v6170)
  t422 = extract<23:16>(v6170)
  t423 = extract<15:8>(v6170)
  t424 = extract<63:56>(v6205)
  t425 = extract<55:48>(v6205)
  t426 = extract<47:40>(v6205)
  t427 = extract<39:32>(v6205)
  t428 = extract<31:24>(v6205)
  t429 = extract<23:16>(v6205)
  t430 = extract<15:8>(v6205)
  t431 = extract<63:56>(v6302)
  t432 = extract<55:48>(v6302)
  t433 = extract<47:40>(v6302)
  t434 = extract<39:32>(v6302)
  t435 = extract<31:24>(v6302)
  t436 = extract<23:16>(v6302)
  t437 = extract<15:8>(v6302)
  t438 = extract<63:56>(v6778)
  t439 = extract<55:48>(v6778)
  t440 = extract<47:40>(v6778)
  t441 = extract<39:32>(v6778)
  t442 = extract<31:24>(v6778)
  t443 = extract<23:16>(v6778)
  t444 = extract<15:8>(v6778)
  t445 = extract<63:56>(v6784)
  t446 = extract<55:48>(v6784)
  t447 = extract<47:40>(v6784)
  t448 = extract<39:32>(v6784)
  t449 = extract<31:24>(v6784)
  t450 = extract<23:16>(v6784)
  t451 = extract<15:8>(v6784)
  t452 = extract<63:56>(v6792)
  t453 = extract<55:48>(v6792)
  t454 = extract<47:40>(v6792)
  t455 = extract<39:32>(v6792)
  t456 = extract<31:24>(v6792)
  t457 = extract<23:16>(v6792)
  t458 = extract<15:8>(v6792)
  t459 = extract<63:56>(v6822)
  t460 = extract<55:48>(v6822)
  t461 = extract<47:40>(v6822)
  t462 = extract<39:32>(v6822)
  t463 = extract<31:24>(v6822)
  t464 = extract<23:16>(v6822)
  t465 = extract<15:8>(v6822)
  t466 = extract<63:56>(v6802)
  t467 = extract<55:48>(v6802)
  t468 = extract<47:40>(v6802)
  t469 = extract<39:32>(v6802)
  t470 = extract<31:24>(v6802)
  t471 = extract<23:16>(v6802)
  t472 = extract<15:8>(v6802)
  t473 = extract<63:56>(v6806)
  t474 = extract<55:48>(v6806)
  t475 = extract<47:40>(v6806)
  t476 = extract<39:32>(v6806)
  t477 = extract<31:24>(v6806)
  t478 = extract<23:16>(v6806)
  t479 = extract<15:8>(v6806)
  t480 = extract<63:56>(v6808)
  t481 = extract<55:48>(v6808)
  t482 = extract<47:40>(v6808)
  t483 = extract<39:32>(v6808)
  t484 = extract<31:24>(v6808)
  t485 = extract<23:16>(v6808)
  t486 = extract<15:8>(v6808)
  t487 = extract<63:56>(v6814)
  t488 = extract<55:48>(v6814)
  t489 = extract<47:40>(v6814)
  t490 = extract<39:32>(v6814)
  t491 = extract<31:24>(v6814)
  t492 = extract<23:16>(v6814)
  t493 = extract<15:8>(v6814)
  t494 = extract<63:56>(v7194)
  t495 = extract<55:48>(v7194)
  t496 = extract<47:40>(v7194)
  t497 = extract<39:32>(v7194)
  t498 = extract<31:24>(v7194)
  t499 = extract<23:16>(v7194)
  t500 = extract<15:8>(v7194)
  t501 = extract<63:56>(v6824)
  t502 = extract<55:48>(v6824)
  t503 = extract<47:40>(v6824)
  t504 = extract<39:32>(v6824)
  t505 = extract<31:24>(v6824)
  t506 = extract<23:16>(v6824)
  t507 = extract<15:8>(v6824)
  t508 = extract<63:56>(v6828)
  t509 = extract<55:48>(v6828)
  t510 = extract<47:40>(v6828)
  t511 = extract<39:32>(v6828)
  t512 = extract<31:24>(v6828)
  t513 = extract<23:16>(v6828)
  t514 = extract<15:8>(v6828)
  t515 = concat(v6915, v6916, v6917, v6918, v6919, v6920, v6921, v6922, v6896, v6897, v6898, v6899, v6900, v6901, v6902, v6903)
  t516 = concat(v6956, v6957, v6958, v6959, v6960, v6961, v6962, v6963, v6945, v6946, v6947, v6948, v6949, v6950, v6951, v6952)
  t517 = concat(v7062, v7063, v7064, v7065, v7066, v7067, v7068, v7069, v7024, v7025, v7026, v7027, v7028, v7029, v7030, v7031)
  t518 = concat(v7252, v7253, v7254, v7255, v7256, v7257, v7258, v7259, v7241, v7242, v7243, v7244, v7245, v7246, v7247, v7248)
  t519 = concat(v7274, v7275, v7276, v7277, v7278, v7279, v7280, v7281, v7263, v7264, v7265, v7266, v7267, v7268, v7269, v7270)
  t520 = concat(v7315, v7316, v7317, v7318, v7319, v7320, v7321, v7322, v7296, v7297, v7298, v7299, v7300, v7301, v7302, v7303)
  t521 = concat(v7375, v7376, v7377, v7378, v7379, v7380, v7381, v7382, v7356, v7357, v7358, v7359, v7360, v7361, v7362, v7363)
  t522 = concat(v7405, v7406, v7407, v7408, v7409, v7410, v7411, v7412, v7386, v7387, v7388, v7389, v7390, v7391, v7392, v7393)
  t523 = concat(v7416, v7417, v7418, v7419, v7420, v7421, v7422, v7423, v7397, v7398, v7399, v7400, v7401, v7402, v7403, v7404)
  t524 = extract<63:56>(v8544)
  t525 = extract<55:48>(v8544)
  t526 = extract<47:40>(v8544)
  t527 = extract<39:32>(v8544)
  t528 = extract<31:24>(v8544)
  t529 = extract<23:16>(v8544)
  t530 = extract<15:8>(v8544)
  t531 = extract<63:56>(v8534)
  t532 = extract<55:48>(v8534)
  t533 = extract<47:40>(v8534)
  t534 = extract<39:32>(v8534)
  t535 = extract<31:24>(v8534)
  t536 = extract<23:16>(v8534)
  t537 = extract<15:8>(v8534)
  t538 = extract<63:56>(v8542)
  t539 = extract<55:48>(v8542)
  t540 = extract<47:40>(v8542)
  t541 = extract<39:32>(v8542)
  t542 = extract<31:24>(v8542)
  t543 = extract<23:16>(v8542)
  t544 = extract<15:8>(v8542)
  t545 = extract<63:56>(v8536)
  t546 = extract<55:48>(v8536)
  t547 = extract<47:40>(v8536)
  t548 = extract<39:32>(v8536)
  t549 = extract<31:24>(v8536)
  t550 = extract<23:16>(v8536)
  t551 = extract<15:8>(v8536)
  t552 = extract<63:56>(v8550)
  t553 = extract<55:48>(v8550)
  t554 = extract<47:40>(v8550)
  t555 = extract<39:32>(v8550)
  t556 = extract<31:24>(v8550)
  t557 = extract<23:16>(v8550)
  t558 = extract<15:8>(v8550)
  t559 = extract<63:56>(v8546)
  t560 = extract<55:48>(v8546)
  t561 = extract<47:40>(v8546)
  t562 = extract<39:32>(v8546)
  t563 = extract<31:24>(v8546)
  t564 = extract<23:16>(v8546)
  t565 = extract<15:8>(v8546)
  t566 = extract<63:56>(v8548)
  t567 = extract<55:48>(v8548)
  t568 = extract<47:40>(v8548)
  t569 = extract<39:32>(v8548)
  t570 = extract<31:24>(v8548)
  t571 = extract<23:16>(v8548)
  t572 = extract<15:8>(v8548)
  t573 = extract<63:56>(v8990)
  t574 = extract<55:48>(v8990)
  t575 = extract<47:40>(v8990)
  t576 = extract<39:32>(v8990)
  t577 = extract<31:24>(v8990)
  t578 = extract<23:16>(v8990)
  t579 = extract<15:8>(v8990)
  t580 = extract<63:56>(v9004)
  t581 = extract<55:48>(v9004)
  t582 = extract<47:40>(v9004)
  t583 = extract<39:32>(v9004)
  t584 = extract<31:24>(v9004)
  t585 = extract<23:16>(v9004)
  t586 = extract<15:8>(v9004)
  t587 = extract<63:56>(v9014)
  t588 = extract<55:48>(v9014)
  t589 = extract<47:40>(v9014)
  t590 = extract<39:32>(v9014)
  t591 = extract<31:24>(v9014)
  t592 = extract<23:16>(v9014)
  t593 = extract<15:8>(v9014)
  t594 = extract<63:56>(v9018)
  t595 = extract<55:48>(v9018)
  t596 = extract<47:40>(v9018)
  t597 = extract<39:32>(v9018)
  t598 = extract<31:24>(v9018)
  t599 = extract<23:16>(v9018)
  t600 = extract<15:8>(v9018)
  t601 = extract<63:56>(v9020)
  t602 = extract<55:48>(v9020)
  t603 = extract<47:40>(v9020)
  t604 = extract<39:32>(v9020)
  t605 = extract<31:24>(v9020)
  t606 = extract<23:16>(v9020)
  t607 = extract<15:8>(v9020)
  t608 = extract<63:56>(v9026)
  t609 = extract<55:48>(v9026)
  t610 = extract<47:40>(v9026)
  t611 = extract<39:32>(v9026)
  t612 = extract<31:24>(v9026)
  t613 = extract<23:16>(v9026)
  t614 = extract<15:8>(v9026)
  t615 = extract<63:56>(v9036)
  t616 = extract<55:48>(v9036)
  t617 = extract<47:40>(v9036)
  t618 = extract<39:32>(v9036)
  t619 = extract<31:24>(v9036)
  t620 = extract<23:16>(v9036)
  t621 = extract<15:8>(v9036)
  t622 = concat(v9127, v9128, v9129, v9130, v9131, v9132, v9133, v9134, v9108, v9109, v9110, v9111, v9112, v9113, v9114, v9115)
  t623 = concat(v9274, v9275, v9276, v9277, v9278, v9279, v9280, v9281, v9236, v9237, v9238, v9239, v9240, v9241, v9242, v9243)
  t624 = concat(v9464, v9465, v9466, v9467, v9468, v9469, v9470, v9471, v9453, v9454, v9455, v9456, v9457, v9458, v9459, v9460)
  t625 = concat(v9486, v9487, v9488, v9489, v9490, v9491, v9492, v9493, v9475, v9476, v9477, v9478, v9479, v9480, v9481, v9482)
  t626 = concat(v9527, v9528, v9529, v9530, v9531, v9532, v9533, v9534, v9508, v9509, v9510, v9511, v9512, v9513, v9514, v9515)
  t627 = concat(v9617, v9618, v9619, v9620, v9621, v9622, v9623, v9624, v9598, v9599, v9600, v9601, v9602, v9603, v9604, v9605)
  t628 = extract<63:56>(v10753)
  t629 = extract<55:48>(v10753)
  t630 = extract<47:40>(v10753)
  t631 = extract<39:32>(v10753)
  t632 = extract<31:24>(v10753)
  t633 = extract<23:16>(v10753)
  t634 = extract<15:8>(v10753)
  t635 = extract<63:56>(v10751)
  t636 = extract<55:48>(v10751)
  t637 = extract<47:40>(v10751)
  t638 = extract<39:32>(v10751)
  t639 = extract<31:24>(v10751)
  t640 = extract<23:16>(v10751)
  t641 = extract<15:8>(v10751)
  t642 = extract<63:56>(v10745)
  t643 = extract<55:48>(v10745)
  t644 = extract<47:40>(v10745)
  t645 = extract<39:32>(v10745)
  t646 = extract<31:24>(v10745)
  t647 = extract<23:16>(v10745)
  t648 = extract<15:8>(v10745)
  t649 = extract<63:56>(v10759)
  t650 = extract<55:48>(v10759)
  t651 = extract<47:40>(v10759)
  t652 = extract<39:32>(v10759)
  t653 = extract<31:24>(v10759)
  t654 = extract<23:16>(v10759)
  t655 = extract<15:8>(v10759)
  t656 = extract<63:56>(v10755)
  t657 = extract<55:48>(v10755)
  t658 = extract<47:40>(v10755)
  t659 = extract<39:32>(v10755)
  t660 = extract<31:24>(v10755)
  t661 = extract<23:16>(v10755)
  t662 = extract<15:8>(v10755)
  t663 = extract<63:56>(v11029)
  t664 = extract<55:48>(v11029)
  t665 = extract<47:40>(v11029)
  t666 = extract<39:32>(v11029)
  t667 = extract<31:24>(v11029)
  t668 = extract<23:16>(v11029)
  t669 = extract<15:8>(v11029)
  t670 = extract<63:56>(v11053)
  t671 = extract<55:48>(v11053)
  t672 = extract<47:40>(v11053)
  t673 = extract<39:32>(v11053)
  t674 = extract<31:24>(v11053)
  t675 = extract<23:16>(v11053)
  t676 = extract<15:8>(v11053)
  t677 = extract<63:56>(v11057)
  t678 = extract<55:48>(v11057)
  t679 = extract<47:40>(v11057)
  t680 = extract<39:32>(v11057)
  t681 = extract<31:24>(v11057)
  t682 = extract<23:16>(v11057)
  t683 = extract<15:8>(v11057)
  t684 = extract<63:56>(v11065)
  t685 = extract<55:48>(v11065)
  t686 = extract<47:40>(v11065)
  t687 = extract<39:32>(v11065)
  t688 = extract<31:24>(v11065)
  t689 = extract<23:16>(v11065)
  t690 = extract<15:8>(v11065)
  t691 = extract<63:56>(v11075)
  t692 = extract<55:48>(v11075)
  t693 = extract<47:40>(v11075)
  t694 = extract<39:32>(v11075)
  t695 = extract<31:24>(v11075)
  t696 = extract<23:16>(v11075)
  t697 = extract<15:8>(v11075)
  t698 = concat(v11185, v11186, v11187, v11188, v11189, v11190, v11191, v11192, v11166, v11167, v11168, v11169, v11170, v11171, v11172, v11173)
  t699 = concat(v11492, v11493, v11494, v11495, v11496, v11497, v11498, v11499, v11473, v11474, v11475, v11476, v11477, v11478, v11479, v11480)
  t700 = concat(v11514, v11515, v11516, v11517, v11518, v11519, v11520, v11521, v14553, v14554, v14555, v14556, v14557, v14558, v14559, v14560)
  t701 = concat(v11577, v11578, v11579, v11580, v11581, v11582, v11583, v11584, v11566, v11567, v11568, v11569, v11570, v11571, v11572, v11573)
  t702 = concat(v11637, v11638, v11639, v11640, v11641, v11642, v11643, v11644, v11626, v11627, v11628, v11629, v11630, v11631, v11632, v11633)
  t703 = extract<63:56>(v15369)
  t704 = extract<55:48>(v15369)
  t705 = extract<47:40>(v15369)
  t706 = extract<39:32>(v15369)
  t707 = extract<31:24>(v15369)
  t708 = extract<23:16>(v15369)
  t709 = extract<15:8>(v15369)
  t710 = extract<63:56>(v16556)
  t711 = extract<55:48>(v16556)
  t712 = extract<47:40>(v16556)
  t713 = extract<39:32>(v16556)
  t714 = extract<31:24>(v16556)
  t715 = extract<23:16>(v16556)
  t716 = extract<15:8>(v16556)
  t717 = extract<63:56>(v16683)
  t718 = extract<55:48>(v16683)
  t719 = extract<47:40>(v16683)
  t720 = extract<39:32>(v16683)
  t721 = extract<31:24>(v16683)
  t722 = extract<23:16>(v16683)
  t723 = extract<15:8>(v16683)
  t724 = extract<63:56>(v16709)
  t725 = extract<55:48>(v16709)
  t726 = extract<47:40>(v16709)
  t727 = extract<39:32>(v16709)
  t728 = extract<31:24>(v16709)
  t729 = extract<23:16>(v16709)
  t730 = extract<15:8>(v16709)
  t731 = (v18895 - v18902)
  t732 = extract<63:56>(v18974)
  t733 = extract<55:48>(v18974)
  t734 = extract<47:40>(v18974)
  t735 = extract<39:32>(v18974)
  t736 = extract<31:24>(v18974)
  t737 = extract<23:16>(v18974)
  t738 = extract<15:8>(v18974)
  t739 = extract<63:56>(v20978)
  t740 = extract<55:48>(v20978)
  t741 = extract<47:40>(v20978)
  t742 = extract<39:32>(v20978)
  t743 = extract<31:24>(v20978)
  t744 = extract<23:16>(v20978)
  t745 = extract<15:8>(v20978)
  t746 = extract<63:56>(v20960)
  t747 = extract<55:48>(v20960)
  t748 = extract<47:40>(v20960)
  t749 = extract<39:32>(v20960)
  t750 = extract<31:24>(v20960)
  t751 = extract<23:16>(v20960)
  t752 = extract<15:8>(v20960)
  t753 = concat(v21665, v21666, v21667, v21668, v21669, v21670, v21671, v21672, v21654, v21655, v21656, v21657, v21658, v21659, v21660, v21661)
  t754 = extract<63:56>(v22927)
  t755 = extract<55:48>(v22927)
  t756 = extract<47:40>(v22927)
  t757 = extract<39:32>(v22927)
  t758 = extract<31:24>(v22927)
  t759 = extract<23:16>(v22927)
  t760 = extract<15:8>(v22927)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a9c041: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429bd6c0: mov rbp, rsp
    rbp = v2796;

    // 0x1429bd6ca: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1429bd6d6: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x1429bd701: mov rsi, rcx
    rsi = v2864;

    // 0x1429bd70b: mov rax, rdx
    rax = v2818;

    // 0x1429bd732: mov r13, rsi
    r13 = v2866;

    // 0x1429bd756: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1429bd75b: add rsi, rdx
    rsi = t1;

    // 0x1429bd765: add rdx, qword ptr [r12 + 0xf8]
    rdx = t2;

    // 0x1429bd781: add rdx, qword ptr [r12 + 0x120]
    rdx = t3;

    // 0x1429bd80b: add r15, rsi
    r15 = v3044;

    // 0x1429bd80e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1429bd816: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1429bd822: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1429bd82b: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x1429bd833: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1429bd83b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1429bd84a: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1429bd852: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1429bd861: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1429bd870: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x1429bd8b6: sub rcx, rdi
    rcx = v3312;

    // 0x1429bd8c9: add r15, rdi
    r15 = v3338;

    // 0x1429bd8d4: add r15, r8
    r15 = v3346;

    // 0x1429bd919: sub rdi, r8
    rdi = v3437;

    // 0x1429bd92d: add rcx, r8
    rcx = v3463;

    // 0x1429bd941: add rax, r11
    rax = v3481;

    // 0x1429bd952: mov rax, r14
    rax = v3189;

    // 0x1429bd955: mov rbx, r14
    rbx = v3189;

    // 0x1429bd958: xor rbx, r8
    rbx = t4;

    // 0x1429bd95b: imul rbx, r8
    rbx = t5;

    // 0x1429bd95f: mov rcx, rbx
    rcx = v3525;

    // 0x1429bd962: shr rcx, 0x3c
    rcx = t6;

    // 0x1429bd966: mov r11, rbx
    r11 = v3525;

    // 0x1429bd969: shr r11, 0x20
    r11 = t7;

    // 0x1429bd96d: shr r11, cl
    r11 = t8;

    // 0x1429bd97a: mov r13, rax
    r13 = v3514;

    // 0x1429bd97d: xor r13, r14
    r13 = t9;

    // 0x1429bd980: imul r13, r14
    r13 = t10;

    // 0x1429bd984: mov rcx, r13
    rcx = v3565;

    // 0x1429bd987: shr rcx, 0x3c
    rcx = t11;

    // 0x1429bd98b: mov rdi, r13
    rdi = v3565;

    // 0x1429bd98e: shr rdi, 0x20
    rdi = t12;

    // 0x1429bd992: shr rdi, cl
    rdi = t13;

    // 0x1429bd995: xor r11, rbx
    r11 = t14;

    // 0x1429bd998: imul r11, r8
    r11 = t15;

    // 0x1429bd99c: xor rdi, r13
    rdi = t16;

    // 0x1429bd99f: imul rdi, r14
    rdi = t17;

    // 0x1429bd9a3: xor r11, rdi
    r11 = t18;

    // 0x1429bd9b0: add r8, r11
    r8 = t19;

    // 0x1429bd9bd: mov rbx, rax
    rbx = v3514;

    // 0x1429bd9c0: xor rbx, r11
    rbx = t20;

    // 0x1429bd9c3: imul rbx, r11
    rbx = t21;

    // 0x1429bd9c7: mov rcx, rbx
    rcx = v3644;

    // 0x1429bd9ca: shr rcx, 0x3c
    rcx = t22;

    // 0x1429bd9ce: mov r14, rbx
    r14 = v3644;

    // 0x1429bd9d1: shr r14, 0x20
    r14 = t23;

    // 0x1429bd9d5: shr r14, cl
    r14 = t24;

    // 0x1429bd9d8: xor r14, rbx
    r14 = t25;

    // 0x1429bd9db: imul r14, r11
    r14 = t26;

    // 0x1429bd9df: xor r14, rdi
    r14 = t27;

    // 0x1429bd9ec: xor r11, r14
    r11 = t28;

    // 0x1429bd9f9: mov r14, rax
    r14 = v3514;

    // 0x1429bda03: xor r14, rbx
    r14 = t29;

    // 0x1429bda06: imul r14, rbx
    r14 = t30;

    // 0x1429bda0a: mov rcx, r14
    rcx = v3722;

    // 0x1429bda0d: shr rcx, 0x3c
    rcx = t31;

    // 0x1429bda11: mov r13, r14
    r13 = v3722;

    // 0x1429bda14: shr r13, 0x20
    r13 = t32;

    // 0x1429bda18: shr r13, cl
    r13 = t33;

    // 0x1429bda1b: xor r13, r14
    r13 = t34;

    // 0x1429bda1e: imul r13, rbx
    r13 = t35;

    // 0x1429bda22: xor r13, rdi
    r13 = t36;

    // 0x1429bda2f: xor rcx, r13
    rcx = t37;

    // 0x1429bda34: or rcx, r11
    rcx = t38;

    // 0x1429bda37: sete bl
    rbx = t39;

    // 0x1429bda44: mov r14, rax
    r14 = v3514;

    // 0x1429bda47: xor r14, r11
    r14 = t40;

    // 0x1429bda4a: imul r14, r11
    r14 = t41;

    // 0x1429bda4e: mov rcx, r14
    rcx = v3805;

    // 0x1429bda51: shr rcx, 0x3c
    rcx = t42;

    // 0x1429bda55: mov r13, r14
    r13 = v3805;

    // 0x1429bda58: shr r13, 0x20
    r13 = t43;

    // 0x1429bda5c: shr r13, cl
    r13 = t44;

    // 0x1429bda5f: xor r13, r14
    r13 = t45;

    // 0x1429bda62: imul r13, r11
    r13 = t46;

    // 0x1429bda66: xor r13, rdi
    r13 = t47;

    // 0x1429bda7c: sete r10b
    r10 = t48;

    // 0x1429bda80: and r10d, ebx
    r10 = t49;

    // 0x1429bda94: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3176;

    // 0x1429bda98: mov r14, rsi
    r14 = v3887;

    // 0x1429bda9b: xor r14, r11
    r14 = t50;

    // 0x1429bda9e: imul r14, r11
    r14 = t51;

    // 0x1429bdaa2: mov rcx, r14
    rcx = v3898;

    // 0x1429bdaa5: shr rcx, 0x3c
    rcx = t52;

    // 0x1429bdaa9: mov rbx, r14
    rbx = v3898;

    // 0x1429bdaac: shr rbx, 0x20
    rbx = t53;

    // 0x1429bdab0: shr rbx, cl
    rbx = t54;

    // 0x1429bdabd: mov rdi, rsi
    rdi = v3887;

    // 0x1429bdac0: xor rdi, r13
    rdi = t55;

    // 0x1429bdac3: imul rdi, r13
    rdi = t56;

    // 0x1429bdac7: mov rcx, rdi
    rcx = v3938;

    // 0x1429bdaca: shr rcx, 0x3c
    rcx = t57;

    // 0x1429bdace: mov rax, rdi
    rax = v3938;

    // 0x1429bdad1: shr rax, 0x20
    rax = t58;

    // 0x1429bdad5: shr rax, cl
    rax = t59;

    // 0x1429bdad8: xor rbx, r14
    rbx = t60;

    // 0x1429bdadb: imul rbx, r11
    rbx = t61;

    // 0x1429bdadf: xor rax, rdi
    rax = t62;

    // 0x1429bdae2: imul rax, r13
    rax = t63;

    // 0x1429bdae6: xor rbx, rax
    rbx = t64;

    // 0x1429bdaf3: xor r11, rbx
    r11 = t65;

    // 0x1429bdb00: mov rbx, rsi
    rbx = v3887;

    // 0x1429bdb03: xor rbx, rdi
    rbx = t66;

    // 0x1429bdb06: imul rbx, rdi
    rbx = t67;

    // 0x1429bdb0a: mov rcx, rbx
    rcx = v4016;

    // 0x1429bdb0d: shr rcx, 0x3c
    rcx = t68;

    // 0x1429bdb11: mov r14, rbx
    r14 = v4016;

    // 0x1429bdb14: shr r14, 0x20
    r14 = t69;

    // 0x1429bdb18: shr r14, cl
    r14 = t70;

    // 0x1429bdb1b: xor r14, rbx
    r14 = t71;

    // 0x1429bdb1e: imul r14, rdi
    r14 = t72;

    // 0x1429bdb22: xor r14, rax
    r14 = t73;

    // 0x1429bdb2f: xor rbx, r14
    rbx = t74;

    // 0x1429bdb3c: mov r14, rsi
    r14 = v3887;

    // 0x1429bdb3f: xor r14, rdi
    r14 = t75;

    // 0x1429bdb42: imul r14, rdi
    r14 = t76;

    // 0x1429bdb46: mov rcx, r14
    rcx = v4083;

    // 0x1429bdb49: shr rcx, 0x3c
    rcx = t77;

    // 0x1429bdb4d: mov r13, r14
    r13 = v4083;

    // 0x1429bdb50: shr r13, 0x20
    r13 = t78;

    // 0x1429bdb54: shr r13, cl
    r13 = t79;

    // 0x1429bdb57: or rbx, r11
    rbx = t80;

    // 0x1429bdb5a: xor r13, r14
    r13 = t81;

    // 0x1429bdb5d: imul r13, rdi
    r13 = t82;

    // 0x1429bdb61: xor r13, rax
    r13 = t83;

    // 0x1429bdb6e: xor rcx, r13
    rcx = t84;

    // 0x1429bdb71: imul r8, r10
    r8 = t85;

    // 0x1429bdb75: mov r10, qword ptr [rbp - 0x50]
    r10 = v2831;

    // 0x1429bdb7c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3068;

    // 0x1429bdb90: sub r14, r8
    r14 = t86;

    // 0x1429bdb97: or rcx, rbx
    rcx = t87;

    // 0x1429bdb9f: sete cl
    rcx = t88;

    // 0x1429bdba4: mov r11, rcx
    r11 = v4199;

    // 0x1429bdbb5: xor rsi, rdx
    rsi = t89;

    // 0x1429bdbb8: imul rsi, rdx
    rsi = t90;

    // 0x1429bdbbc: mov rcx, rsi
    rcx = v4228;

    // 0x1429bdbbf: shr rcx, 0x3c
    rcx = t91;

    // 0x1429bdbc3: mov rbx, rsi
    rbx = v4228;

    // 0x1429bdbc6: shr rbx, 0x20
    rbx = t92;

    // 0x1429bdbca: shr rbx, cl
    rbx = t93;

    // 0x1429bdbcd: xor rbx, rsi
    rbx = t94;

    // 0x1429bdbd0: imul rbx, rdx
    rbx = t95;

    // 0x1429bdbd4: xor rbx, rax
    rbx = t96;

    // 0x1429bdbd7: add r14, r8
    r14 = v4146;

    // 0x1429bdbda: sub rbx, r14
    rbx = t97;

    // 0x1429bdbee: add r12, rbx
    r12 = t98;

    // 0x1429bdbff: mov rdi, r9
    rdi = v3206;

    // 0x1429bdc02: xor rdi, rax
    rdi = v4316;

    // 0x1429bdc09: mov rcx, rdi
    rcx = v4327;

    // 0x1429bdc10: mov rdx, rdi
    rdx = v4327;

    // 0x1429bdc1a: add r12, r14
    r12 = v4275;

    // 0x1429bdc2e: mov rdi, r9
    rdi = v3206;

    // 0x1429bdc31: xor rdi, rax
    rdi = v4375;

    // 0x1429bdc38: mov rcx, rdi
    rcx = v4386;

    // 0x1429bdc3f: mov r8, rdi
    r8 = v4386;

    // 0x1429bdc50: mov rax, qword ptr [rbp - 0x30]
    rax = v3129;

    // 0x1429bdc61: sub rcx, r12
    rcx = t99;

    // 0x1429bdc6f: mov r13, rcx
    r13 = v4458;

    // 0x1429bdc96: mov rdi, r9
    rdi = v3206;

    // 0x1429bdc99: xor rdi, rax
    rdi = v4499;

    // 0x1429bdca0: mov rcx, rdi
    rcx = v4510;

    // 0x1429bdca7: mov r8, rdi
    r8 = v4510;

    // 0x1429bdcdc: xor r9, rax
    r9 = v4585;

    // 0x1429bdce3: mov rcx, r9
    rcx = v4594;

    // 0x1429bdcea: mov rdi, r9
    rdi = v4594;

    // 0x1429bdd23: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3234;

    // 0x1429bdd27: mov rdx, rsi
    rdx = v4678;

    // 0x1429bdd31: mov rcx, rdx
    rcx = v4689;

    // 0x1429bdd38: mov r8, rdx
    r8 = v4689;

    // 0x1429bdd53: mov rdi, rsi
    rdi = v4678;

    // 0x1429bdd5d: mov rcx, rdi
    rcx = v4740;

    // 0x1429bdd64: mov rdx, rdi
    rdx = v4740;

    // 0x1429bdd6b: shr rdx, cl
    rdx = v4755;

    // 0x1429bdd9f: mov r8, rsi
    r8 = v4678;

    // 0x1429bdda9: mov rcx, r8
    rcx = v4835;

    // 0x1429bddb0: mov r9, r8
    r9 = v4835;

    // 0x1429bdde6: mov r8, rsi
    r8 = v4678;

    // 0x1429bddf0: mov rcx, r8
    rcx = v4921;

    // 0x1429bddf7: mov r9, r8
    r9 = v4921;

    // 0x1429bde0b: mov r10, qword ptr [rbp - 0x10]
    r10 = v3493;

    // 0x1429bde55: mov rcx, rsi
    rcx = v5038;

    // 0x1429bde5c: mov rdi, rsi
    rdi = v5038;

    // 0x1429bde74: mov rax, rdi
    rax = v5078;

    // 0x1429bde77: sub rax, r12
    rax = t100;

    // 0x1429bde7a: mov r15, r13
    r15 = v4462;

    // 0x1429bde84: sub rax, r13
    rax = v5098;

    // 0x1429bde91: add r10, rax
    r10 = t101;

    // 0x1429bde9e: mov r11, qword ptr [rbp - 0x60]
    r11 = v3260;

    // 0x1429bdea2: mov rsi, r11
    rsi = v5139;

    // 0x1429bdea5: xor rsi, rdx
    rsi = v5137;

    // 0x1429bdeac: mov rcx, rsi
    rcx = v5150;

    // 0x1429bdeb3: mov rax, rsi
    rax = v5150;

    // 0x1429bdec7: mov r9, r11
    r9 = v5139;

    // 0x1429bdeca: xor r9, rdi
    r9 = v5179;

    // 0x1429bded1: mov rcx, r9
    rcx = v5190;

    // 0x1429bded8: mov rbx, r9
    rbx = v5190;

    // 0x1429bdf0a: mov rsi, r11
    rsi = v5139;

    // 0x1429bdf0d: xor rsi, rdx
    rsi = v5257;

    // 0x1429bdf14: mov rcx, rsi
    rcx = v5268;

    // 0x1429bdf1b: mov r9, rsi
    r9 = v5268;

    // 0x1429bdf4b: mov r13, qword ptr [rbp - 0x50]
    r13 = v2831;

    // 0x1429bdf52: mov r8, qword ptr [rbp - 0x28]
    r8 = v2911;

    // 0x1429bdf5d: add rdx, r12
    rdx = v4356;

    // 0x1429bdf6a: sub rsi, rdx
    rsi = t102;

    // 0x1429bdf89: mov r9, r11
    r9 = v5139;

    // 0x1429bdf8c: xor r9, rdi
    r9 = v5405;

    // 0x1429bdf93: mov rcx, r9
    rcx = v5416;

    // 0x1429bdf9a: mov r15, r9
    r15 = v5416;

    // 0x1429bdfcf: xor r11, r15
    r11 = v5489;

    // 0x1429bdfd6: mov rcx, r11
    rcx = v5498;

    // 0x1429bdfdd: mov r8, r11
    r8 = v5498;

    // 0x1429bdff7: mov rax, r8
    rax = v5547;

    // 0x1429bdffa: sub rax, r12
    rax = t103;

    // 0x1429bdffd: sub rax, qword ptr [rbp - 0x88]
    rax = v5556;

    // 0x1429be004: sub rax, r10
    rax = v5564;

    // 0x1429be007: sub rax, rsi
    rax = v5572;

    // 0x1429be014: add rcx, rax
    rcx = t104;

    // 0x1429be017: add rdx, qword ptr [rbp - 0x78]
    rdx = t105;

    // 0x1429be01b: add rdx, rsi
    rdx = v5598;

    // 0x1429be028: add rax, rdx
    rax = t106;

    // 0x1429be02f: add rax, rcx
    rax = v5616;

    // 0x1429be032: mov r12, rax
    r12 = v5628;

    // 0x1429be046: mov rax, qword ptr [rbp - 0xb0]
    rax = v3163;

    // 0x1429be04d: sub rax, rdx
    rax = t107;

    // 0x1429be05a: add rax, rsi
    rax = t108;

    // 0x1429be05d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4445;

    // 0x1429be061: or rdi, qword ptr [rbp - 0x70]
    rdi = v4156;

    // 0x1429be065: or rdi, qword ptr [rbp - 0x18]
    rdi = v4199;

    // 0x1429be069: mov r11, qword ptr [rbp - 0x90]
    r11 = v5324;

    // 0x1429be070: or rdi, r11
    rdi = v5694;

    // 0x1429be080: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3247;

    // 0x1429be087: mov r10, r15
    r10 = v5724;

    // 0x1429be08d: add rdx, rdi
    rdx = v5651;

    // 0x1429be096: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5379;

    // 0x1429be09e: sub rax, r10
    rax = v5670;

    // 0x1429be0a1: sub rax, rdi
    rax = v5765;

    // 0x1429be0a4: add r10, rdx
    r10 = v5735;

    // 0x1429be0b8: add rcx, rax
    rcx = v5791;

    // 0x1429be0bb: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x1429be0e8: or rcx, r14
    rcx = v5858;

    // 0x1429be0eb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2945;

    // 0x1429be0f2: imul rsi, rcx
    rsi = v5872;

    // 0x1429be0f6: add rsi, rdx
    rsi = t109;

    // 0x1429be107: mov rax, qword ptr [rbp - 0x58]
    rax = v3176;

    // 0x1429be10b: imul rsi, rax
    rsi = t110;

    // 0x1429be113: add rsi, rax
    rsi = v5899;

    // 0x1429be11a: mov rsi, r14
    rsi = v5529;

    // 0x1429be11d: or rsi, rbx
    rsi = v5759;

    // 0x1429be12a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3514;

    // 0x1429be131: imul rdi, rax
    rdi = t111;

    // 0x1429be139: add rdi, rax
    rdi = v5939;

    // 0x1429be143: mov rsi, r15
    rsi = v5724;

    // 0x1429be161: and r10, rax
    r10 = v5990;

    // 0x1429be181: or r12, r15
    r12 = v6024;

    // 0x1429be184: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3193;

    // 0x1429be18b: sub rsi, r12
    rsi = v6069;

    // 0x1429be18e: imul rsi, rcx
    rsi = v6071;

    // 0x1429be192: add rsi, r12
    rsi = v6079;

    // 0x1429be19c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2964;

    // 0x1429be1a3: imul rsi, rcx
    rsi = v6102;

    // 0x1429be1a7: add rsi, rdx
    rsi = t112;

    // 0x1429be1be: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3208;

    // 0x1429be1c5: sub rdi, rdx
    rdi = t113;

    // 0x1429be1d2: add rsi, rdi
    rsi = t114;

    // 0x1429be1e2: imul rsi, rcx
    rsi = v6148;

    // 0x1429be1e6: add rdi, rsi
    rdi = t115;

    // 0x1429be1f0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3221;

    // 0x1429be1f7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3260;

    // 0x1429be1fb: sub rdx, rsi
    rdx = v6189;

    // 0x1429be1fe: imul rdx, rcx
    rdx = v6193;

    // 0x1429be202: add rdx, rsi
    rdx = v6201;

    // 0x1429be20c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3150;

    // 0x1429be210: mov rcx, rdi
    rcx = v6224;

    // 0x1429be213: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2992;

    // 0x1429be21a: sub rcx, rsi
    rcx = t116;

    // 0x1429be21d: add rcx, r8
    rcx = t117;

    // 0x1429be22a: sub rdx, rsi
    rdx = t118;

    // 0x1429be22d: mov r8, rsi
    r8 = v6228;

    // 0x1429be234: sub rcx, rdx
    rcx = v6238;

    // 0x1429be241: add rsi, rcx
    rsi = t119;

    // 0x1429be244: add rdx, r8
    rdx = v6256;

    // 0x1429be251: add rcx, rdx
    rcx = t120;

    // 0x1429be258: add rcx, rsi
    rcx = v6290;

    // 0x1429be2ac: mov r15, qword ptr [rbp - 0x80]
    r15 = v2818;

    // 0x1429be300: mov rax, qword ptr [rbp - 0xa8]
    rax = v3867;

    // 0x1429be307: imul rcx, rax
    rcx = t121;

    // 0x1429be315: imul rsi, rax
    rsi = t122;

    // 0x1429be323: add rdx, rsi
    rdx = t123;

    // 0x1429be32b: sub rsi, rdx
    rsi = v6542;

    // 0x1429be338: add rdi, rsi
    rdi = t124;

    // 0x1429be340: sub rsi, rdi
    rsi = v6560;

    // 0x1429be34d: add r8, rsi
    r8 = t125;

    // 0x1429be355: sub rsi, r8
    rsi = v6582;

    // 0x1429be362: add r10, rsi
    r10 = t126;

    // 0x1429be369: sub rsi, r10
    rsi = v6604;

    // 0x1429be376: add r11, rsi
    r11 = t127;

    // 0x1429be37e: sub rsi, r11
    rsi = v6626;

    // 0x1429be38b: add rbx, rsi
    rbx = t128;

    // 0x1429be392: add rcx, r15
    rcx = t129;

    // 0x1429be395: add rcx, rdx
    rcx = v6670;

    // 0x1429be398: add rcx, rdi
    rcx = v6678;

    // 0x1429be39b: add rcx, r8
    rcx = v6686;

    // 0x1429be39e: add rcx, r10
    rcx = v6694;

    // 0x1429be3a1: add rcx, r11
    rcx = v6702;

    // 0x1429be3a4: add rcx, rbx
    rcx = v6710;

    // 0x1429be3b1: add rdx, rcx
    rdx = t130;

    // 0x1429be3b4: add rdx, qword ptr [rbp - 0x28]
    rdx = t131;

    // 0x1429be3b8: mov r12, r9
    r12 = v5811;

    // 0x1429be3c2: pop rbp
    rbp = v2057;

    // 0x1403c4a46: mov rsp, r12
    rsp = v6744;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5803;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5878;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5909;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5949;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6083;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6108;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6170;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6205;

    // 0x14038d2f8: pop rax
    rax = v6804;

    // 0x14038d313: pop rax
    rax = v7072;

    // 0x14038d3d5: pop rbx
    rbx = v6822;

    // 0x14038d3d6: pop rax
    rax = v7119;

    // 0x142be6fd8: mov rax, qword ptr [r12 + 0xb8]
    rax = v7181;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7497;

    // 0x14038efcd: mov rsp, r12
    rsp = v7464;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t132;
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;

    // 0x14038f004: mov r12, rsp
    r12 = v7537;

    // 0x140163d16: mov rsi, qword ptr [r12 + 0x48]
    rsi = v6784;

    // 0x140163d1b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6792;

    // 0x140163d33: mov r9, qword ptr [r12 + 0xf0]
    r9 = v6806;

    // 0x140163d3b: mov r10, qword ptr [r12 + 0xf8]
    r10 = v6808;

    // 0x140163d43: mov r11, qword ptr [r12 + 0x118]
    r11 = v6814;

    // 0x140163d4b: mov rbx, qword ptr [r12 + 0x148]
    rbx = v7194;

    // 0x140163d53: mov r14, qword ptr [r12 + 0x150]
    r14 = v6824;

    // 0x140227c30: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8780;

    // 0x140227c40: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v8793;

    // 0x1403912cc: mov rsp, r12
    rsp = v8511;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8841;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v6778;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8912;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v6792;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6802;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8793;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6806;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6808;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6814;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8530;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v6824;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8912;

    // 0x14038d2f8: pop rax
    rax = v9016;

    // 0x14038d313: pop rax
    rax = v9284;

    // 0x14038d3d5: pop rbx
    rbx = v9034;

    // 0x14038d3d6: pop rax
    rax = v9331;

    // 0x1401a58fa: mov rax, qword ptr [r12 + 0xb8]
    rax = v9393;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9709;

    // 0x14038efcd: mov rsp, r12
    rsp = v9676;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;

    // 0x14038f004: mov r12, rsp
    r12 = v9749;

    // 0x142a92641: mov r8, qword ptr [r12 + 0x80]
    r8 = v9004;

    // 0x142a92659: mov r9, qword ptr [r12 + 0xf0]
    r9 = v9018;

    // 0x142a92661: mov r10, qword ptr [r12 + 0xf8]
    r10 = v9020;

    // 0x142a92669: mov r11, qword ptr [r12 + 0x118]
    r11 = v9026;

    // 0x142a92679: mov r14, qword ptr [r12 + 0x150]
    r14 = v9036;

    // 0x1403adeb1: mov rsp, r12
    rsp = v10720;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10919;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8990;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10761;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10739;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9014;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10851;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9018;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10875;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9026;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9036;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10981;

    // 0x14038d0ae: pop rax
    rax = v11055;

    // 0x14038d0c9: pop rax
    rax = v11323;

    // 0x14038d18b: pop rbx
    rbx = v11073;

    // 0x14038d18c: pop rax
    rax = v11370;

    // 0x1413b6cb1: mov rax, qword ptr [r12]
    rax = v11719;

    // 0x1425727e9: mov rax, qword ptr [r12 + 0x170]
    rax = v11079;

    // 0x1425727fb: mov rsi, rax
    rsi = v11858;

    // 0x142572805: mov rcx, rsi
    rcx = v11871;

    // 0x14257280c: mov rdi, rsi
    rdi = v11871;

    // 0x142572813: shr rdi, cl
    rdi = v11886;

    // 0x142572827: mov r8, rax
    r8 = v11858;

    // 0x142572831: mov rcx, r8
    rcx = v11922;

    // 0x142572838: mov rsi, r8
    rsi = v11922;

    // 0x142572863: mov r8, rax
    r8 = v11858;

    // 0x14257286d: mov rcx, r8
    rcx = v11990;

    // 0x142572874: mov r9, r8
    r9 = v11990;

    // 0x14257287b: shr r9, cl
    r9 = v12005;

    // 0x14257289c: mov r10, rax
    r10 = v11858;

    // 0x1425728a6: mov rcx, r10
    rcx = v12050;

    // 0x1425728ad: mov r11, r10
    r11 = v12050;

    // 0x1425728eb: mov rcx, rax
    rcx = v12138;

    // 0x1425728f2: mov r9, rax
    r9 = v12138;

    // 0x1425728fc: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v11799;

    // 0x142572929: mov rdx, rax
    rdx = v12208;

    // 0x142572938: mov rsi, rcx
    rsi = v12167;

    // 0x142572959: mov r8, qword ptr [r12 + 0x90]
    r8 = v11309;

    // 0x142572963: mov r15, rsi
    r15 = v12223;

    // 0x142572968: mov r11, rcx
    r11 = v12271;

    // 0x142572970: mov rcx, rdx
    rcx = v12212;

    // 0x142572976: mov r14, rcx
    r14 = v12293;

    // 0x14257298b: mov r13, r12
    r13 = v11715;

    // 0x14257298e: mov r12, rcx
    r12 = v12314;

    // 0x142572991: sub r12, rdx
    r12 = v12318;

    // 0x142572994: mov r10, rdx
    r10 = v12212;

    // 0x1425729a6: mov rdi, r8
    rdi = v12265;

    // 0x1425729b0: mov rcx, rdi
    rcx = v12352;

    // 0x1425729b7: mov rsi, rdi
    rsi = v12352;

    // 0x1425729d9: mov rdi, r8
    rdi = v12265;

    // 0x1425729dc: mov r9, r8
    r9 = v12265;

    // 0x1425729e6: mov rcx, rdi
    rcx = v12413;

    // 0x1425729ed: mov r8, rdi
    r8 = v12413;

    // 0x142572a18: mov r8, r9
    r8 = v12404;

    // 0x142572a1b: mov rbx, r9
    rbx = v12404;

    // 0x142572a25: mov rcx, r8
    rcx = v12482;

    // 0x142572a2c: mov r9, r8
    r9 = v12482;

    // 0x142572a33: shr r9, cl
    r9 = v12497;

    // 0x142572a5e: mov r8, rbx
    r8 = v12473;

    // 0x142572a61: mov r11, rbx
    r11 = v12473;

    // 0x142572a73: mov rcx, r8
    rcx = v12573;

    // 0x142572a7a: mov r9, r8
    r9 = v12573;

    // 0x142572aad: mov rdx, r11
    rdx = v12553;

    // 0x142572ab7: mov rcx, rdx
    rcx = v12656;

    // 0x142572abe: mov r8, rdx
    r8 = v12656;

    // 0x142572acb: mov rdx, qword ptr [r13 + 0x1a0]
    rdx = v11784;

    // 0x142572ad9: sub r8, r10
    r8 = v12698;

    // 0x142572ae4: mov rcx, r8
    rcx = v12705;

    // 0x142572ae7: sub rcx, r12
    rcx = v12724;

    // 0x142572af7: mov rbp, rsi
    rbp = v12736;

    // 0x142572b04: mov r9, rdx
    r9 = v12692;

    // 0x142572b0e: mov rcx, r9
    rcx = v12757;

    // 0x142572b15: mov rdi, r9
    rdi = v12757;

    // 0x142572b29: mov r11, rdx
    r11 = v12692;

    // 0x142572b33: mov rcx, r11
    rcx = v12797;

    // 0x142572b3a: mov rsi, r11
    rsi = v12797;

    // 0x142572b86: mov r9, rdx
    r9 = v12692;

    // 0x142572b90: mov rcx, r9
    rcx = v12928;

    // 0x142572b97: mov r10, r9
    r10 = v12928;

    // 0x142572bd3: mov r8, rdx
    r8 = v12692;

    // 0x142572bdd: mov rcx, r8
    rcx = v13024;

    // 0x142572be4: mov r9, r8
    r9 = v13024;

    // 0x142572c1f: mov rdi, rcx
    rdi = v13114;

    // 0x142572c38: mov rcx, rdx
    rcx = v13143;

    // 0x142572c3f: mov r8, rdx
    r8 = v13143;

    // 0x142572c58: mov rbx, r14
    rbx = v12301;

    // 0x142572c5b: sub rbx, r12
    rbx = v13201;

    // 0x142572c5e: sub rbx, rbp
    rbx = v13203;

    // 0x142572c6e: add rax, rbx
    rax = v13221;

    // 0x142572c75: mov r9, rax
    r9 = v13237;

    // 0x142572c89: mov r14, r15
    r14 = v12269;

    // 0x142572c9c: mov rdi, r13
    rdi = v12316;

    // 0x142572c9f: mov r15, qword ptr [r13 + 0x198]
    r15 = v11771;

    // 0x142572cb0: mov rsi, r15
    rsi = v13297;

    // 0x142572cba: mov rcx, rsi
    rcx = v13310;

    // 0x142572cc1: mov rax, rsi
    rax = v13310;

    // 0x142572cd5: mov r10, r15
    r10 = v13297;

    // 0x142572cdf: mov rcx, r10
    rcx = v13350;

    // 0x142572ce6: mov r11, r10
    r11 = v13350;

    // 0x142572d18: mov r8, r15
    r8 = v13297;

    // 0x142572d22: mov rcx, r8
    rcx = v13428;

    // 0x142572d29: mov r10, r8
    r10 = v13428;

    // 0x142572d54: mov r10, r15
    r10 = v13297;

    // 0x142572d5e: mov rcx, r10
    rcx = v13495;

    // 0x142572d65: mov r11, r10
    r11 = v13495;

    // 0x142572d96: sub rbx, r9
    rbx = v13211;

    // 0x142572da3: add r13, rbx
    r13 = v13588;

    // 0x142572db1: mov rsi, qword ptr [rdi + 0x150]
    rsi = v11445;

    // 0x142572dc7: mov r8, rsi
    r8 = v13611;

    // 0x142572dd1: mov rcx, r8
    rcx = v13635;

    // 0x142572dd8: mov rdx, r8
    rdx = v13635;

    // 0x142572dec: mov rax, rsi
    rax = v13611;

    // 0x142572df6: mov rcx, rax
    rcx = v13675;

    // 0x142572dfd: mov r11, rax
    r11 = v13675;

    // 0x142572e2f: mov r9, rsi
    r9 = v13611;

    // 0x142572e39: mov rcx, r9
    rcx = v13753;

    // 0x142572e40: mov r10, r9
    r10 = v13753;

    // 0x142572e75: mov rcx, rsi
    rcx = v13825;

    // 0x142572e7c: mov r9, rsi
    r9 = v13825;

    // 0x142572ea4: mov rax, rbx
    rax = v13580;

    // 0x142572ea7: sub rax, r13
    rax = v13890;

    // 0x142572eb4: add r10, rax
    r10 = v13900;

    // 0x142572eb7: mov r8, qword ptr [rdi + 0x88]
    r8 = v11043;

    // 0x142572ec8: mov r9, r8
    r9 = v13910;

    // 0x142572ed2: mov rcx, r9
    rcx = v13923;

    // 0x142572ed9: mov rdx, r9
    rdx = v13923;

    // 0x142572eed: mov rdi, r8
    rdi = v13910;

    // 0x142572ef7: mov rcx, rdi
    rcx = v13963;

    // 0x142572efe: mov rsi, rdi
    rsi = v13963;

    // 0x142572f30: mov rsi, r8
    rsi = v13910;

    // 0x142572f3a: mov rcx, rsi
    rcx = v14041;

    // 0x142572f41: mov rdi, rsi
    rdi = v14041;

    // 0x142572f6c: mov rdi, r8
    rdi = v13910;

    // 0x142572f76: mov rcx, rdi
    rcx = v14108;

    // 0x142572f7d: mov r9, rdi
    r9 = v14108;

    // 0x142572fba: mov r9, rsi
    r9 = v14207;

    // 0x142572fce: mov rcx, r8
    rcx = v14220;

    // 0x142572fd5: mov rax, r8
    rax = v14220;

    // 0x142572fec: add rbx, rax
    rbx = v14267;

    // 0x142572fef: sub rbx, r13
    rbx = v14274;

    // 0x142572ff2: sub rbx, r10
    rbx = v14282;

    // 0x142573002: mov rdx, qword ptr [rsp + 0x40]
    rdx = v13295;

    // 0x142573007: mov rdi, qword ptr [rdx]
    rdi = v11752;

    // 0x14257300e: mov rcx, qword ptr [rsp + 0x30]
    rcx = v12212;

    // 0x142573013: add rcx, rdi
    rcx = v14310;

    // 0x142573016: add r12, rcx
    r12 = v14325;

    // 0x142573019: add r12, qword ptr [rsp + 8]
    r12 = v14333;

    // 0x14257301e: add r12, qword ptr [rsp + 0x48]
    r12 = v14341;

    // 0x142573023: add r12, r13
    r12 = v14349;

    // 0x142573026: add r12, r10
    r12 = v14357;

    // 0x14257303a: add rdi, rsi
    rdi = v14375;

    // 0x14257303d: mov r10, rdi
    r10 = v14387;

    // 0x142573045: mov rsi, qword ptr [rsp + 0x10]
    rsi = v12233;

    // 0x14257304a: or rsi, qword ptr [rsp + 0x18]
    rsi = v14408;

    // 0x14257304f: mov rdi, qword ptr [rsp + 0x70]
    rdi = v12904;

    // 0x142573057: mov rsi, qword ptr [rsp + 0x68]
    rsi = v12991;

    // 0x14257305f: mov rdi, qword ptr [rsp + 0x58]
    rdi = v13095;

    // 0x142573067: or rdi, r9
    rdi = v14437;

    // 0x14257306a: mov r11, r9
    r11 = v14249;

    // 0x142573072: or rdi, rbp
    rdi = v14444;

    // 0x14257307f: imul rsi, rdi
    rsi = v14471;

    // 0x142573090: imul r9, qword ptr [rsp + 0x88]
    r9 = v12473;

    // 0x142573099: mov r12, rdx
    r12 = v14308;

    // 0x14257309c: mov rdx, qword ptr [rdx + 0xc0]
    rdx = v11432;

    // 0x1425730a8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v11448;

    // 0x1425730b0: mov r8, qword ptr [r12 + 0x120]
    r8 = v11065;

    // 0x1425730c7: imul rsi, rdi
    rsi = v14532;

    // 0x1425730e0: mov rdx, qword ptr [rsp + 0x50]
    rdx = v12269;

    // 0x142573102: mov r10, r8
    r10 = v14508;

    // 0x142573105: sub r10, rsi
    r10 = t147;

    // 0x142573108: add r9, r10
    r9 = t148;

    // 0x14257310b: mov r10, qword ptr [rsp + 0x20]
    r10 = v12848;

    // 0x142573110: mov rbx, r10
    rbx = v14611;

    // 0x142573113: mov r13, qword ptr [rsp + 0x28]
    r13 = v12271;

    // 0x142573118: or rbx, r13
    rbx = v14615;

    // 0x14257311f: add rbx, rsi
    rbx = v14586;

    // 0x14257312f: sub r8, rbx
    r8 = t149;

    // 0x142573132: add r8, rsi
    r8 = t150;

    // 0x142573142: mov r14, qword ptr [rsp + 0x60]
    r14 = v13114;

    // 0x14257314b: sub r8, rsi
    r8 = v14653;

    // 0x142573158: add r9, r8
    r9 = t151;

    // 0x14257315e: lea r8, [rsi + rbx]
    r8 = v14628;

    // 0x142573162: sub r15, rsi
    r15 = v14695;

    // 0x142573165: mov rdi, qword ptr [rsp + 0x18]
    rdi = v13567;

    // 0x14257316e: add r8, r9
    r8 = v14703;

    // 0x142573171: sub r15, r9
    r15 = v14705;

    // 0x142573185: sub r15, rsi
    r15 = v14727;

    // 0x142573195: add rsi, r8
    rsi = v14719;

    // 0x1425731a9: add r8, r9
    r8 = v14777;

    // 0x1425731ba: sub r8, qword ptr [rsp + 0x30]
    r8 = v14808;

    // 0x1425731c3: mov rdx, qword ptr [rsp + 0x90]
    rdx = v12705;

    // 0x1425731cb: sub rdx, r8
    rdx = v14822;

    // 0x1425731df: mov rdx, qword ptr [rsp + 0x80]
    rdx = v12293;

    // 0x1425731e7: sub rdx, r8
    rdx = v14846;

    // 0x1425731ea: sub rdx, r9
    rdx = v14848;

    // 0x1425731ed: mov r11, qword ptr [rsp + 0x10]
    r11 = v14493;

    // 0x1425731f2: mov r15, qword ptr [rsp]
    r15 = v14310;

    // 0x1425731f6: mov r10, rdx
    r10 = v14856;

    // 0x142573210: mov r13, r14
    r13 = v14671;

    // 0x142573213: sub rdx, rsi
    rdx = v14856;

    // 0x142573221: sub r10, rsi
    r10 = v14878;

    // 0x142573224: sub r10, rdx
    r10 = v14922;

    // 0x142573238: sub r10, rbx
    r10 = v14930;

    // 0x14257324b: add rcx, r8
    rcx = v14970;

    // 0x14257324e: add rcx, r9
    rcx = v14978;

    // 0x142573251: add rcx, rsi
    rcx = v14986;

    // 0x142573254: add rcx, rdx
    rcx = v14994;

    // 0x142573257: add rcx, rbx
    rcx = v15002;

    // 0x142573267: mov rbx, qword ptr [rsp + 0x38]
    rbx = v14249;

    // 0x142573270: add rsi, r14
    rsi = v15020;

    // 0x1425732a7: add rsi, rax
    rsi = v15069;

    // 0x1425732b4: add rax, rcx
    rax = v15091;

    // 0x1425732bb: add rax, rsi
    rax = v15093;

    // 0x1425732d0: mov rcx, qword ptr [rsp + 0x78]
    rcx = v13183;

    // 0x1425732db: mov rdx, rcx
    rdx = v15136;

    // 0x1425732ef: add rcx, rax
    rcx = v15148;

    // 0x142573304: mov r10, qword ptr [rsp + 0x28]
    r10 = v12271;

    // 0x142573325: add rsi, r10
    rsi = v15193;

    // 0x14257332e: sub r10, rsi
    r10 = v15189;

    // 0x14257333b: add rax, r10
    rax = v15215;

    // 0x142573342: sub r10, rax
    r10 = v15207;

    // 0x14257334f: add r8, r10
    r8 = v15237;

    // 0x142573356: sub r10, r8
    r10 = v15229;

    // 0x142573363: add r9, r10
    r9 = v15259;

    // 0x14257336a: sub r10, r9
    r10 = v15251;

    // 0x142573377: add rdi, r10
    rdi = v15281;

    // 0x14257337e: add rcx, r11
    rcx = v14864;

    // 0x142573381: add rcx, rsi
    rcx = v15295;

    // 0x142573384: add rcx, rax
    rcx = v15303;

    // 0x142573387: add rcx, r8
    rcx = v15311;

    // 0x14257338a: add rcx, r9
    rcx = v15319;

    // 0x14257338d: add rcx, rdi
    rcx = v15327;

    // 0x1425733a9: pop rbp
    rbp = v11065;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v14789;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v15034;

    // 0x14038d534: mov rsp, r12
    rsp = v14491;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;

    // 0x14038d56b: mov r12, rsp
    r12 = v15391;

    // 0x14117faa3: mov rbp, rsp
    rbp = v16508;

    // 0x14117faad: mov rax, qword ptr [r12]
    rax = v16422;

    // 0x14117fabe: mov rax, qword ptr [r12 + 0x30]
    rax = v11029;

    // 0x14117fad7: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v16469;

    // 0x14117fb07: mov rax, rsi
    rax = v16603;

    // 0x14117fb0d: mov rdx, rax
    rdx = v16607;

    // 0x14117fb36: add r8, r9
    r8 = v16652;

    // 0x14117fb50: mov r11, qword ptr [r12 + 0x120]
    r11 = v11065;

    // 0x14117fb6e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v11075;

    // 0x14117fb89: mov r9, qword ptr [r12 + 0x198]
    r9 = v16441;

    // 0x14117fb95: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v16454;

    // 0x14117fbbc: mov r9, rax
    r9 = v16607;

    // 0x14117fbd6: add r8, r11
    r8 = v16807;

    // 0x14117fbf4: mov r8, rax
    r8 = v16607;

    // 0x14117fc0e: add rdi, r9
    rdi = v16869;

    // 0x14117fc2c: mov r8, rax
    r8 = v16607;

    // 0x14117fc46: add rdi, r9
    rdi = v16931;

    // 0x14117fc64: mov r8, rax
    r8 = v16607;

    // 0x14117fc7e: add rdi, r9
    rdi = v16993;

    // 0x14117fcd8: add rcx, rdi
    rcx = v17072;

    // 0x14117fd30: add rdx, rcx
    rdx = v17195;

    // 0x14117fd62: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16543;

    // 0x14117fd66: mov r8, rdx
    r8 = v17273;

    // 0x14117fd70: mov rcx, r8
    rcx = v17284;

    // 0x14117fd77: mov rdi, r8
    rdi = v17284;

    // 0x14117fd7e: shr rdi, cl
    rdi = v17299;

    // 0x14117fd8b: mov rbx, rdx
    rbx = v17273;

    // 0x14117fd95: mov rcx, rbx
    rcx = v17324;

    // 0x14117fd9c: mov r15, rbx
    r15 = v17324;

    // 0x14117fdce: mov r11, rdx
    r11 = v17273;

    // 0x14117fdd8: mov rcx, r11
    rcx = v17403;

    // 0x14117fddf: mov rbx, r11
    rbx = v17403;

    // 0x14117fe0a: mov rbx, rdx
    rbx = v17273;

    // 0x14117fe14: mov rcx, rbx
    rcx = v17470;

    // 0x14117fe1b: mov r15, rbx
    r15 = v17470;

    // 0x14117fe6d: mov r11, rdx
    r11 = v17273;

    // 0x14117fe77: mov rcx, r11
    rcx = v17597;

    // 0x14117fe7e: mov r15, r11
    r15 = v17597;

    // 0x14117feb7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16735;

    // 0x14117febb: mov rbx, rdi
    rbx = v17678;

    // 0x14117fec5: mov rcx, rbx
    rcx = v17689;

    // 0x14117fecc: mov r8, rbx
    r8 = v17689;

    // 0x14117fee7: mov r12, rdi
    r12 = v17678;

    // 0x14117feea: mov rdx, rdi
    rdx = v17678;

    // 0x14117fef4: mov rcx, r12
    rcx = v17742;

    // 0x14117fefb: mov rdi, r12
    rdi = v17742;

    // 0x14117ff2d: mov rbx, rdx
    rbx = v17733;

    // 0x14117ff37: mov rcx, rbx
    rcx = v17820;

    // 0x14117ff3e: mov r15, rbx
    r15 = v17820;

    // 0x14117ff63: mov r9, qword ptr [rbp - 0x50]
    r9 = v16573;

    // 0x14117ff7b: sub r8, r10
    r8 = v17902;

    // 0x14117ff92: mov r15, rdx
    r15 = v17733;

    // 0x14117ff9c: mov rcx, r15
    rcx = v17936;

    // 0x14117ffa3: mov r12, r15
    r12 = v17936;

    // 0x14117ffd6: mov r12, rdx
    r12 = v17733;

    // 0x14117ffe0: mov rcx, r12
    rcx = v18020;

    // 0x14117ffe7: mov r11, r12
    r11 = v18020;

    // 0x14117fff6: mov rdx, rax
    rdx = v18051;

    // 0x141180007: add r8, r10
    r8 = v17876;

    // 0x14118000a: sub r11, r8
    r11 = v18082;

    // 0x141180017: mov r10, qword ptr [rbp - 0x20]
    r10 = v16748;

    // 0x14118001b: mov r15, r10
    r15 = v18107;

    // 0x141180025: mov rcx, r15
    rcx = v18118;

    // 0x14118002c: mov rbx, r15
    rbx = v18118;

    // 0x141180054: mov r15, r10
    r15 = v18107;

    // 0x14118005e: mov rcx, r15
    rcx = v18179;

    // 0x141180065: mov rax, r15
    rax = v18179;

    // 0x141180090: mov r15, r10
    r15 = v18107;

    // 0x14118009a: mov rcx, r15
    rcx = v18246;

    // 0x1411800a1: mov r12, r15
    r12 = v18246;

    // 0x1411800d6: mov r15, r10
    r15 = v18107;

    // 0x1411800e0: mov rcx, r15
    rcx = v18326;

    // 0x1411800e7: mov r12, r15
    r12 = v18326;

    // 0x1411800f1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17551;

    // 0x1411800f5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17033;

    // 0x14118011c: mov rsi, rdx
    rsi = v18412;

    // 0x141180130: mov rcx, r10
    rcx = v18425;

    // 0x141180137: mov rdx, r10
    rdx = v18425;

    // 0x141180158: add r14, r8
    r14 = v18089;

    // 0x14118015b: mov rax, rdx
    rax = v18485;

    // 0x14118015e: sub rax, r14
    rax = v18511;

    // 0x141180161: mov r15, r14
    r15 = v18503;

    // 0x141180175: mov r12, rcx
    r12 = v18533;

    // 0x141180184: mov r10, r9
    r10 = v17880;

    // 0x141180197: mov r14, qword ptr [rbp - 0x30]
    r14 = v16709;

    // 0x14118019b: mov rsi, r14
    rsi = v18562;

    // 0x14118019e: xor rsi, rdx
    rsi = t157;

    // 0x1411801a1: imul rsi, rdx
    rsi = t158;

    // 0x1411801a5: mov rcx, rsi
    rcx = v18573;

    // 0x1411801a8: shr rcx, 0x3c
    rcx = t159;

    // 0x1411801ac: mov rax, rsi
    rax = v18573;

    // 0x1411801af: shr rax, 0x20
    rax = t160;

    // 0x1411801b3: shr rax, cl
    rax = t161;

    // 0x1411801c0: mov r8, qword ptr [rbp - 0x10]
    r8 = v17102;

    // 0x1411801c8: xor rax, rsi
    rax = t162;

    // 0x1411801cb: imul rax, rdx
    rax = t163;

    // 0x1411801d9: mov r8, r14
    r8 = v18562;

    // 0x1411801dc: mov rdi, r14
    rdi = v18562;

    // 0x1411801df: xor r8, rsi
    r8 = t164;

    // 0x1411801e2: imul r8, rsi
    r8 = t165;

    // 0x1411801e6: mov rcx, r8
    rcx = v18641;

    // 0x1411801e9: shr rcx, 0x3c
    rcx = t166;

    // 0x1411801ed: mov rdx, r8
    rdx = v18641;

    // 0x1411801f0: shr rdx, 0x20
    rdx = t167;

    // 0x1411801f4: shr rdx, cl
    rdx = t168;

    // 0x1411801f7: xor rdx, r8
    rdx = t169;

    // 0x1411801fa: imul rdx, rsi
    rdx = t170;

    // 0x1411801fe: xor rdx, rax
    rdx = t171;

    // 0x14118020b: mov r8, r14
    r8 = v18562;

    // 0x14118020e: xor r8, rsi
    r8 = t172;

    // 0x141180211: imul r8, rsi
    r8 = t173;

    // 0x141180215: mov rcx, r8
    rcx = v18699;

    // 0x141180218: shr rcx, 0x3c
    rcx = t174;

    // 0x14118021c: mov r14, r8
    r14 = v18699;

    // 0x14118021f: shr r14, 0x20
    r14 = t175;

    // 0x141180223: shr r14, cl
    r14 = t176;

    // 0x141180230: xor rcx, rdx
    rcx = t177;

    // 0x141180233: xor r14, r8
    r14 = t178;

    // 0x141180236: imul r14, rsi
    r14 = t179;

    // 0x14118023a: xor r14, rax
    r14 = t180;

    // 0x141180247: xor r8, r14
    r8 = t181;

    // 0x141180257: mov rdx, r15
    rdx = v18521;

    // 0x141180262: mov r13, r12
    r13 = v18537;

    // 0x141180276: sub r9, rsi
    r9 = v18814;

    // 0x14118027d: or r8, rcx
    r8 = t182;

    // 0x141180280: sete r8b
    r8 = t183;

    // 0x14118028e: mov r15, rdi
    r15 = v18632;

    // 0x141180291: xor r15, r14
    r15 = t184;

    // 0x141180294: imul r15, r14
    r15 = t185;

    // 0x141180298: mov rcx, r15
    rcx = v18848;

    // 0x14118029b: shr rcx, 0x3c
    rcx = t186;

    // 0x14118029f: mov r12, r15
    r12 = v18848;

    // 0x1411802a2: shr r12, 0x20
    r12 = t187;

    // 0x1411802a6: shr r12, cl
    r12 = t188;

    // 0x1411802a9: xor r12, r15
    r12 = t189;

    // 0x1411802ac: imul r12, r14
    r12 = t190;

    // 0x1411802b0: and r8b, bl
    r8 = t191;

    // 0x1411802b3: xor r12, rax
    r12 = t192;

    // 0x1411802c9: sete r10b
    r10 = t193;

    // 0x1411802d4: mov r12, r10
    r12 = v18918;

    // 0x1411802d7: xor rdi, r11
    rdi = t194;

    // 0x1411802da: imul rdi, r11
    rdi = t195;

    // 0x1411802de: mov rcx, rdi
    rcx = v18934;

    // 0x1411802e1: shr rcx, 0x3c
    rcx = t196;

    // 0x1411802e5: mov r8, rdi
    r8 = v18934;

    // 0x1411802e8: shr r8, 0x20
    r8 = t197;

    // 0x1411802ec: shr r8, cl
    r8 = t198;

    // 0x1411802ef: xor r8, rdi
    r8 = t199;

    // 0x1411802f2: imul r8, r11
    r8 = t200;

    // 0x1411802f6: xor r8, rax
    r8 = t201;

    // 0x1411802fd: mov rax, r8
    rax = v18974;

    // 0x141180300: sub rax, rdx
    rax = v18992;

    // 0x141180303: sub rax, r13
    rax = v18994;

    // 0x141180306: sub rax, r9
    rax = v19002;

    // 0x141180313: add r11, rax
    r11 = t202;

    // 0x141180320: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16735;

    // 0x141180324: mov r8, rdx
    r8 = v19030;

    // 0x14118032e: mov rcx, r8
    rcx = v19041;

    // 0x141180335: mov r10, r8
    r10 = v19041;

    // 0x141180349: mov r13, rdx
    r13 = v19030;

    // 0x141180353: mov rcx, r13
    rcx = v19081;

    // 0x14118035a: mov rax, r13
    rax = v19081;

    // 0x14118038c: mov r14, rdx
    r14 = v19030;

    // 0x141180396: mov rcx, r14
    rcx = v19159;

    // 0x14118039d: mov r15, r14
    r15 = v19159;

    // 0x1411803be: mov r13, r12
    r13 = v18925;

    // 0x1411803dd: mov r14, rdx
    r14 = v19030;

    // 0x1411803e7: mov rcx, r14
    rcx = v19252;

    // 0x1411803ee: mov r15, r14
    r15 = v19252;

    // 0x141180402: mov rdi, qword ptr [rbp - 8]
    rdi = v17214;

    // 0x141180406: mov r12, qword ptr [rbp - 0x38]
    r12 = v17252;

    // 0x141180441: mov rbx, rdx
    rbx = v19030;

    // 0x14118044b: mov rcx, rbx
    rcx = v19357;

    // 0x141180452: mov rdx, rbx
    rdx = v19357;

    // 0x14118046a: mov rax, rdx
    rax = v19397;

    // 0x14118046d: sub rax, qword ptr [rbp - 0x28]
    rax = v19415;

    // 0x141180471: sub rax, qword ptr [rbp - 0x88]
    rax = v19417;

    // 0x141180478: sub rax, r9
    rax = v19425;

    // 0x14118047b: sub rax, r11
    rax = v19433;

    // 0x14118048b: add rsi, qword ptr [rbp - 0x80]
    rsi = v16530;

    // 0x14118048f: add rsi, r9
    rsi = v19459;

    // 0x141180492: add rsi, r11
    rsi = v19467;

    // 0x1411804ad: add rax, rcx
    rax = v19485;

    // 0x1411804c2: mov r10, qword ptr [rbp - 0x18]
    r10 = v16543;

    // 0x1411804c6: mov rcx, r10
    rcx = v19536;

    // 0x1411804c9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16571;

    // 0x1411804e0: or r13, qword ptr [rbp - 0x10]
    r13 = v18773;

    // 0x1411804e8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17884;

    // 0x1411804ec: or rcx, qword ptr [rbp - 0x68]
    rcx = v18051;

    // 0x1411804f0: or rcx, r13
    rcx = v19568;

    // 0x1411804f3: mov r9, rdi
    r9 = v19339;

    // 0x1411804f6: or r9, qword ptr [rbp - 0x20]
    r9 = v18456;

    // 0x1411804fa: or r9, rcx
    r9 = v19595;

    // 0x1411804fd: mov r14, r9
    r14 = v19611;

    // 0x141180514: add r8, rdx
    r8 = v19630;

    // 0x141180542: mov rcx, r10
    rcx = v19536;

    // 0x141180549: mov r15, r10
    r15 = v19536;

    // 0x141180586: mov rsi, r10
    rsi = v19536;

    // 0x14118058d: mov r13, r10
    r13 = v19536;

    // 0x1411805af: mov r12, qword ptr [rbp - 0xa0]
    r12 = v16399;

    // 0x1411805b6: mov rcx, qword ptr [rbp - 8]
    rcx = v19508;

    // 0x1411805ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v16556;

    // 0x141180606: sub rcx, rax
    rcx = t203;

    // 0x141180609: mov r9, r14
    r9 = v19618;

    // 0x141180610: add rcx, rax
    rcx = v20005;

    // 0x141180618: mov rax, qword ptr [rbp - 0xb0]
    rax = v16635;

    // 0x141180626: add rax, r10
    rax = v19536;

    // 0x141180631: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v16670;

    // 0x141180665: add r14, rdx
    r14 = v20106;

    // 0x141180668: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17884;

    // 0x141180670: sub rdx, r14
    rdx = v20102;

    // 0x14118067d: add r11, rdx
    r11 = v20130;

    // 0x141180680: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18051;

    // 0x141180688: sub rdx, r11
    rdx = v20122;

    // 0x141180695: lea r8, [rdx + rax]
    r8 = v20154;

    // 0x141180699: mov rax, qword ptr [rbp - 0x20]
    rax = v18456;

    // 0x1411806a5: or rax, rdi
    rax = v20140;

    // 0x1411806ac: mov rbx, qword ptr [rbp - 0x60]
    rbx = v16571;

    // 0x1411806b0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v17132;

    // 0x1411806ba: mov r10, qword ptr [rbp - 0x48]
    r10 = v16735;

    // 0x1411806c1: sub rdi, rcx
    rdi = v20200;

    // 0x1411806c8: mov r15, qword ptr [rbp - 0x90]
    r15 = v19339;

    // 0x1411806cf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v19568;

    // 0x1411806d3: or rdi, r15
    rdi = v20220;

    // 0x1411806d6: sub rsi, rcx
    rsi = v20092;

    // 0x1411806d9: sub rsi, rax
    rsi = v20231;

    // 0x1411806e0: add rcx, qword ptr [rbp - 0x58]
    rcx = v17551;

    // 0x1411806e4: add rcx, rax
    rcx = v20251;

    // 0x1411806e7: add rcx, rsi
    rcx = v20259;

    // 0x1411806fc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v16573;

    // 0x14118070d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v16683;

    // 0x141180714: add rax, rsi
    rax = t204;

    // 0x141180717: sub rsi, rbx
    rsi = t205;

    // 0x14118071a: sub rsi, rcx
    rsi = t206;

    // 0x141180727: add r8, rsi
    r8 = t207;

    // 0x14118073e: add rsi, r8
    rsi = v20345;

    // 0x141180749: mov r13, qword ptr [rbp - 0xe8]
    r13 = v16722;

    // 0x141180750: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v16696;

    // 0x14118075e: add rcx, r13
    rcx = v20376;

    // 0x14118077e: mov rsi, r13
    rsi = v20376;

    // 0x141180796: add r13, r8
    r13 = v20448;

    // 0x1411807a1: add rax, rcx
    rax = t208;

    // 0x1411807a4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v18773;

    // 0x1411807ac: sub r10, rax
    r10 = v20198;

    // 0x1411807bc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v18925;

    // 0x1411807c7: add rcx, rax
    rcx = v20496;

    // 0x1411807d4: add rax, rcx
    rax = v20532;

    // 0x1411807de: add rax, rcx
    rax = v20534;

    // 0x1411807e9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v16530;

    // 0x1411807ed: mov r8, qword ptr [rbp - 0xd0]
    r8 = v16668;

    // 0x141180805: mov r13, qword ptr [rbp - 0x30]
    r13 = v18974;

    // 0x141180809: add r13, rax
    r13 = t209;

    // 0x141180810: sub r13, rcx
    r13 = v20591;

    // 0x14118081d: add rax, r13
    rax = t210;

    // 0x141180824: add rax, rcx
    rax = v20599;

    // 0x141180831: add rcx, rax
    rcx = v20633;

    // 0x14118083b: add rcx, rax
    rcx = v20635;

    // 0x141180858: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18485;

    // 0x14118085c: mov r10, qword ptr [rbp - 0x38]
    r10 = v19397;

    // 0x141180873: mov rsi, rcx
    rsi = v20709;

    // 0x141180887: add rcx, rax
    rcx = v20721;

    // 0x1411808a1: mov r9, qword ptr [rbp - 0x18]
    r9 = v20160;

    // 0x1411808a5: sub rdx, r9
    rdx = v20146;

    // 0x1411808b2: add rcx, rdx
    rcx = v20768;

    // 0x1411808b9: sub rdx, rcx
    rdx = v20760;

    // 0x1411808c6: add rsi, rdx
    rsi = v20790;

    // 0x1411808cd: sub rdx, rsi
    rdx = v20782;

    // 0x1411808da: add rdx, rdi
    rdx = v20812;

    // 0x1411808e1: add rax, r8
    rax = v20575;

    // 0x1411808e4: add rax, r14
    rax = v20826;

    // 0x1411808e7: add rax, r11
    rax = v20834;

    // 0x1411808ea: add rax, r9
    rax = v20842;

    // 0x1411808ed: add rax, rcx
    rax = v20850;

    // 0x1411808f0: add rax, rsi
    rax = v20858;

    // 0x1411808f3: add rax, rdx
    rax = v20866;

    // 0x14118090e: pop rbp
    rbp = v15369;

    // 0x1404179a6: mov rsp, r12
    rsp = v19888;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19642;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20028;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20061;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11053;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20267;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11057;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v20357;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20392;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11075;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20467;

    // 0x1401bc09b: mov rdi, rcx
    rdi = v20926;

    // 0x1401bc0a8: mov rdx, r8
    rdx = v20932;

    // 0x1401bc0af: mov r15, rdx
    r15 = v21092;

    // 0x1401bc0b6: mov rcx, rdx
    rcx = v21092;

    // 0x1401bc0f6: mov rsi, r8
    rsi = v20932;

    // 0x14038d2f8: pop rax
    rax = v21201;

    // 0x14038d313: pop rax
    rax = v21463;

    // 0x14038d3d5: pop rbx
    rbx = v20976;

    // 0x14038d3d6: pop rax
    rax = v21510;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v21572;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v21888;

    // 0x14038efcd: mov rsp, r12
    rsp = v21855;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t211;

    // 0x14038f004: mov r12, rsp
    r12 = v21928;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v20960;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v23120;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v23196;

    // 0x14045d391: mov rsp, r12
    rsp = v22894;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v23230;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v23076;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v23091;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v23157;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v23175;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v23196;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v23228;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v23346;

    // 0x1401b0888: mov rdi, rcx
    rdi = v23290;

    // 0x1401b0895: mov rdx, rcx
    rdx = v23290;

    // 0x1401b089c: mov rbx, rdx
    rbx = v23420;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v23420;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v23497;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v23520;

    // 0x1400ccdc3: mov rax, rcx
    rax = v23482;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v23482;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v23617;

    // 0x1400ccdde: mov rcx, r9
    rcx = v23617;

    // 0x1400ccde5: mov r10, rdx
    r10 = v23623;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v23607;

    // 0x1400cce41: mov rcx, rbx
    rcx = v23721;

    // 0x1400ccc09: mov rax, rcx
    rax = v23738;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v23738;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v23856;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v23856;

    // 0x1400cccb5: or rdx, rax
    rdx = v23928;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v23824;

    // 0x1400ccccb: xor r15, rdx
    r15 = v23959;

    // 0x1400cccd5: mov rdx, r15
    rdx = v23961;

    // 0x1400ccce3: mov r14, rdx
    r14 = v23981;

    // 0x1400cccf3: mov rax, rdx
    rax = v23981;

    // 0x1400ccd01: xor r14, rdx
    r14 = v24031;

    // 0x1400ccd08: xor r15, rbx
    r15 = v23944;

    // 0x1400ccd0b: xor r15, r14
    r15 = v24049;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v24056;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v24065;

    // 0x1400ccd1e: mov rax, rdx
    rax = v24065;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v24131;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v24169;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v24111;

    // 0x1400ccd76: mov r11, rsp
    r11 = v23824;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v24208;

    // 0x1400ccd83: mov rax, rsi
    rax = v24217;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v24217;

    // 0x1400ccda8: pop rbx
    rbx = v23721;

    // 0x1400ccda9: pop rdi
    rdi = v23648;

    // 0x1400ccdaa: pop rsi
    rsi = v23609;

    // 0x1400ccdab: pop r12
    r12 = v23300;

    // 0x1400ccdad: pop r14
    r14 = v23302;

    // 0x1400ccdaf: pop r15
    r15 = v23684;

    // 0x1400cce46: mov rcx, rax
    rcx = v24263;

    // 0x1400cce49: mov r8, rax
    r8 = v24263;

    // 0x1400cce83: mov rax, rcx
    rax = v24298;

    // 0x1400cce89: add rsi, rdx
    rsi = v24318;

    // 0x1400cce8c: mov rax, rsi
    rax = v24322;

    // 0x1400cce93: pop rbx
    rbx = v23460;

    // 0x1400cce94: pop rdi
    rdi = v23414;

    // 0x1400cce95: pop rsi
    rsi = v23412;

    // 0x1400cce96: pop r14
    r14 = v23302;

    // 0x1400cce98: pop r15
    r15 = v23326;

    // 0x1401b096e: mov rdx, rsi
    rdx = v24346;

    // 0x1401b0975: pop rbx
    rbx = v23340;

    // 0x1401b0976: pop rdi
    rdi = v23342;

    // 0x1401b0977: pop rsi
    rsi = v23310;

    // 0x1401b0987: mov rsi, rdx
    rsi = v24426;

    // 0x1401b0996: mov r15, r9
    r15 = v24392;

    // 0x1401b099d: mov rdx, r15
    rdx = v24534;

    // 0x1401b09a4: mov rcx, r15
    rcx = v24534;

    // 0x1401b09be: xor r15, r9
    r15 = 0xaf996ac7ff9717d3;

    // 0x1401b09ef: mov ebp, r8d
    rbp = 0x200;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = 0x1010;

    // 0x1401b0a90: mov r8, r9
    r8 = v24701;

    // 0x1401b0a93: mov r9, rax
    r9 = v24710;

    // 0x14014ff78: mov rsi, r8
    rsi = v24740;

    // 0x14014ff7b: mov rax, rcx
    rax = v24717;

    // 0x14014ff88: mov r10, rsi
    r10 = v24812;

    // 0x14014ff8f: mov rbx, r10
    rbx = v24820;

    // 0x14014ff96: mov rcx, r10
    rcx = v24820;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v24684;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v24742;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v24876;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fea40;

    // 0x140097d91: mov r9, rdx
    r9 = v24939;

    // 0x140097d94: mov rax, rcx
    rax = v24916;

    // 0x140097da1: mov r10, rcx
    r10 = v24916;

    // 0x140097da8: mov rsi, r10
    rsi = v24997;

    // 0x140097daf: mov rcx, r10
    rcx = v24997;

    // 0x140097db6: shr rsi, cl
    rsi = v25003;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v25052;

    // 0x140097e1c: mov rax, r10
    rax = v25089;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140492643: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a9c052: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a9c060: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a9c072: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a9c087: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1429bd6bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429bd6d2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1429bd6e8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84c8a83d3e8a3295;

    // 0x1429bd6fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84c8a83d3e8a3296;

    // 0x1429bd742: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2915;

    // 0x1429bd75e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t296;
    *(uint8_t*)0x7fff001fed66 = t297;
    *(uint8_t*)0x7fff001fed65 = t298;
    *(uint8_t*)0x7fff001fed64 = t299;
    *(uint8_t*)0x7fff001fed63 = t300;
    *(uint8_t*)0x7fff001fed62 = t301;
    *(uint8_t*)0x7fff001fed61 = t302;
    *(uint64_t*)0x7fff001fed60 = v2945;

    // 0x1429bd76d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t303;
    *(uint8_t*)0x7fff001fed4e = t304;
    *(uint8_t*)0x7fff001fed4d = t305;
    *(uint8_t*)0x7fff001fed4c = t306;
    *(uint8_t*)0x7fff001fed4b = t307;
    *(uint8_t*)0x7fff001fed4a = t308;
    *(uint8_t*)0x7fff001fed49 = t309;
    *(uint64_t*)0x7fff001fed48 = v2964;

    // 0x1429bd789: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t310;
    *(uint8_t*)0x7fff001fed46 = t311;
    *(uint8_t*)0x7fff001fed45 = t312;
    *(uint8_t*)0x7fff001fed44 = t313;
    *(uint8_t*)0x7fff001fed43 = t314;
    *(uint8_t*)0x7fff001fed42 = t315;
    *(uint8_t*)0x7fff001fed41 = t316;
    *(uint64_t*)0x7fff001fed40 = v2992;

    // 0x1429bd7ca: cmp r11, rax
    *(bytes<0>*)<sym> = 0xecc982c4b7a4abe6;

    // 0x1429bd7f1: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3068;

    // 0x1429bd801: cmp r11, r9
    *(bytes<0>*)<sym> = 0x9e6b3b9372ef3d1e;

    // 0x1429bd807: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3129;

    // 0x1429bd812: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3150;

    // 0x1429bd81b: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t317;
    *(uint8_t*)0x7fff001fed86 = t318;
    *(uint8_t*)0x7fff001fed85 = t319;
    *(uint8_t*)0x7fff001fed84 = t320;
    *(uint8_t*)0x7fff001fed83 = t321;
    *(uint8_t*)0x7fff001fed82 = t322;
    *(uint8_t*)0x7fff001fed81 = t323;
    *(uint64_t*)0x7fff001fed80 = v3163;

    // 0x1429bd827: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t324;
    *(uint8_t*)0x7fff001fedde = t325;
    *(uint8_t*)0x7fff001feddd = t326;
    *(uint8_t*)0x7fff001feddc = t327;
    *(uint8_t*)0x7fff001feddb = t328;
    *(uint8_t*)0x7fff001fedda = t329;
    *(uint8_t*)0x7fff001fedd9 = t330;
    *(uint64_t*)0x7fff001fedd8 = v3176;

    // 0x1429bd843: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v3193;

    // 0x1429bd85a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t338;
    *(uint8_t*)0x7fff001fed5e = t339;
    *(uint8_t*)0x7fff001fed5d = t340;
    *(uint8_t*)0x7fff001fed5c = t341;
    *(uint8_t*)0x7fff001fed5b = t342;
    *(uint8_t*)0x7fff001fed5a = t343;
    *(uint8_t*)0x7fff001fed59 = t344;
    *(uint64_t*)0x7fff001fed58 = v3208;

    // 0x1429bd869: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t345;
    *(uint8_t*)0x7fff001fed56 = t346;
    *(uint8_t*)0x7fff001fed55 = t347;
    *(uint8_t*)0x7fff001fed54 = t348;
    *(uint8_t*)0x7fff001fed53 = t349;
    *(uint8_t*)0x7fff001fed52 = t350;
    *(uint8_t*)0x7fff001fed51 = t351;
    *(uint64_t*)0x7fff001fed50 = v3221;

    // 0x1429bd878: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3234;

    // 0x1429bd880: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3247;

    // 0x1429bd88b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3260;

    // 0x1429bd8cc: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1429bd8f1: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1429bd944: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3493;

    // 0x1429bd9fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t352;
    *(uint8_t*)0x7fff001fed96 = t353;
    *(uint8_t*)0x7fff001fed95 = t354;
    *(uint8_t*)0x7fff001fed94 = t355;
    *(uint8_t*)0x7fff001fed93 = t356;
    *(uint8_t*)0x7fff001fed92 = t357;
    *(uint8_t*)0x7fff001fed91 = t358;
    *(uint64_t*)0x7fff001fed90 = v3514;

    // 0x1429bda73: cmp r13, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x1429bda80: and r10d, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x1429bda83: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v3867;

    // 0x1429bdb82: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4156;

    // 0x1429bdba7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4199;

    // 0x1429bdbdd: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1429bdc67: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x1429bdc81: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2d8c280fa9a91f18;

    // 0x1429bdc89: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1429bdcc7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa2d56e2fcba4c550;

    // 0x1429bdccf: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1429bdd0d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd770e1423961e209;

    // 0x1429bdd16: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1429bdd8a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f718d085040dd22;

    // 0x1429bdd92: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1429bddd0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3459377192bd47a2;

    // 0x1429bddd9: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1429bde0f: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xb;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v4952;

    // 0x1429bde2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe51b0270943ef8c6;

    // 0x1429bde37: mov dword ptr [rbp - 0x34], ecx
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1429bde70: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5078;

    // 0x1429bde7d: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v4462;

    // 0x1429bdf40: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v5324;

    // 0x1429bdf71: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5379;

    // 0x1429bdfbe: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb9f67e81ce2c8d36;

    // 0x1429be035: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v5628;

    // 0x1429be0c2: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t375;
    *(uint8_t*)0x7fff001fee46 = t376;
    *(uint8_t*)0x7fff001fee45 = t377;
    *(uint8_t*)0x7fff001fee44 = t378;
    *(uint8_t*)0x7fff001fee43 = t379;
    *(uint8_t*)0x7fff001fee42 = t380;
    *(uint8_t*)0x7fff001fee41 = t381;
    *(uint64_t*)0x7fff001fee40 = v5636;

    // 0x1429be0c5: mov qword ptr [r9 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v5803;

    // 0x1429be0f9: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
    *(uint64_t*)0x7fff001fee70 = v5878;

    // 0x1429be116: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
    *(uint64_t*)0x7fff001fee90 = v5909;

    // 0x1429be13c: mov qword ptr [r9 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
    *(uint64_t*)0x7fff001feec8 = v5949;

    // 0x1429be167: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429be174: cmp r10, r15
    *(bytes<0>*)<sym> = v5992;

    // 0x1429be195: mov qword ptr [r9 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t403;
    *(uint8_t*)0x7fff001fef2e = t404;
    *(uint8_t*)0x7fff001fef2d = t405;
    *(uint8_t*)0x7fff001fef2c = t406;
    *(uint8_t*)0x7fff001fef2b = t407;
    *(uint8_t*)0x7fff001fef2a = t408;
    *(uint8_t*)0x7fff001fef29 = t409;
    *(uint64_t*)0x7fff001fef28 = v6083;

    // 0x1429be1aa: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t410;
    *(uint8_t*)0x7fff001fef3e = t411;
    *(uint8_t*)0x7fff001fef3d = t412;
    *(uint8_t*)0x7fff001fef3c = t413;
    *(uint8_t*)0x7fff001fef3b = t414;
    *(uint8_t*)0x7fff001fef3a = t415;
    *(uint8_t*)0x7fff001fef39 = t416;
    *(uint64_t*)0x7fff001fef38 = v6108;

    // 0x1429be1e9: mov qword ptr [r9 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t417;
    *(uint8_t*)0x7fff001fef46 = t418;
    *(uint8_t*)0x7fff001fef45 = t419;
    *(uint8_t*)0x7fff001fef44 = t420;
    *(uint8_t*)0x7fff001fef43 = t421;
    *(uint8_t*)0x7fff001fef42 = t422;
    *(uint8_t*)0x7fff001fef41 = t423;
    *(uint64_t*)0x7fff001fef40 = v6170;

    // 0x1429be205: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v6205;

    // 0x1429be25b: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t431;
    *(uint8_t*)0x7fff001fefde = t432;
    *(uint8_t*)0x7fff001fefdd = t433;
    *(uint8_t*)0x7fff001fefdc = t434;
    *(uint8_t*)0x7fff001fefdb = t435;
    *(uint8_t*)0x7fff001fefda = t436;
    *(uint8_t*)0x7fff001fefd9 = t437;
    *(uint64_t*)0x7fff001fefd8 = v6302;

    // 0x1429be298: mov dword ptr [r9 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0xd3c4ae1b;

    // 0x1429be2cc: mov dword ptr [r9 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x403a2959;

    // 0x1429be2e4: mov dword ptr [r9 + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1429be2ef: mov dword ptr [r9 + 0x1ac], ecx
    *(uint32_t*)0x7fff001fefec = 0x9784e833;

    // 0x1403c4a56: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4a5a;

    // 0x14049e47b: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14049e480;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v6772;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t438;
    *(uint8_t*)0x7fff001fee66 = t439;
    *(uint8_t*)0x7fff001fee65 = t440;
    *(uint8_t*)0x7fff001fee64 = t441;
    *(uint8_t*)0x7fff001fee63 = t442;
    *(uint8_t*)0x7fff001fee62 = t443;
    *(uint8_t*)0x7fff001fee61 = t444;
    *(uint64_t*)0x7fff001fee60 = v6778;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6782;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t445;
    *(uint8_t*)0x7fff001fee86 = t446;
    *(uint8_t*)0x7fff001fee85 = t447;
    *(uint8_t*)0x7fff001fee84 = t448;
    *(uint8_t*)0x7fff001fee83 = t449;
    *(uint8_t*)0x7fff001fee82 = t450;
    *(uint8_t*)0x7fff001fee81 = t451;
    *(uint64_t*)0x7fff001fee80 = v6784;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t452;
    *(uint8_t*)0x7fff001feebe = t453;
    *(uint8_t*)0x7fff001feebd = t454;
    *(uint8_t*)0x7fff001feebc = t455;
    *(uint8_t*)0x7fff001feebb = t456;
    *(uint8_t*)0x7fff001feeba = t457;
    *(uint8_t*)0x7fff001feeb9 = t458;
    *(uint64_t*)0x7fff001feeb8 = v6792;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6804;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7058;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v7072;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7106;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v7119;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v6822;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x3d;
    *(uint64_t*)0x7fff001feef0 = v7181;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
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

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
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

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t466;
    *(uint8_t*)0x7fff001fef1e = t467;
    *(uint8_t*)0x7fff001fef1d = t468;
    *(uint8_t*)0x7fff001fef1c = t469;
    *(uint8_t*)0x7fff001fef1b = t470;
    *(uint8_t*)0x7fff001fef1a = t471;
    *(uint8_t*)0x7fff001fef19 = t472;
    *(uint64_t*)0x7fff001fef18 = v6802;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7197;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v6806;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v6808;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6810;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t487;
    *(uint8_t*)0x7fff001fef56 = t488;
    *(uint8_t*)0x7fff001fef55 = t489;
    *(uint8_t*)0x7fff001fef54 = t490;
    *(uint8_t*)0x7fff001fef53 = t491;
    *(uint8_t*)0x7fff001fef52 = t492;
    *(uint8_t*)0x7fff001fef51 = t493;
    *(uint64_t*)0x7fff001fef50 = v6814;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6816;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t494;
    *(uint8_t*)0x7fff001fef86 = t495;
    *(uint8_t*)0x7fff001fef85 = t496;
    *(uint8_t*)0x7fff001fef84 = t497;
    *(uint8_t*)0x7fff001fef83 = t498;
    *(uint8_t*)0x7fff001fef82 = t499;
    *(uint8_t*)0x7fff001fef81 = t500;
    *(uint64_t*)0x7fff001fef80 = v7194;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t501;
    *(uint8_t*)0x7fff001fef8e = t502;
    *(uint8_t*)0x7fff001fef8d = t503;
    *(uint8_t*)0x7fff001fef8c = t504;
    *(uint8_t*)0x7fff001fef8b = t505;
    *(uint8_t*)0x7fff001fef8a = t506;
    *(uint8_t*)0x7fff001fef89 = t507;
    *(uint64_t*)0x7fff001fef88 = v6824;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t508;
    *(uint8_t*)0x7fff001fefa6 = t509;
    *(uint8_t*)0x7fff001fefa5 = t510;
    *(uint8_t*)0x7fff001fefa4 = t511;
    *(uint8_t*)0x7fff001fefa3 = t512;
    *(uint8_t*)0x7fff001fefa2 = t513;
    *(uint8_t*)0x7fff001fefa1 = t514;
    *(uint64_t*)0x7fff001fefa0 = v6828;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x142be6ff3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7497;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7519;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t515;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v6915;
    *(uint8_t*)0x7fff001fed3e = v6916;
    *(uint8_t*)0x7fff001fed3d = v6917;
    *(uint8_t*)0x7fff001fed3c = v6918;
    *(uint8_t*)0x7fff001fed3b = v6919;
    *(uint8_t*)0x7fff001fed3a = v6920;
    *(uint8_t*)0x7fff001fed39 = v6921;
    *(uint8_t*)0x7fff001fed37 = v6896;
    *(uint8_t*)0x7fff001fed36 = v6897;
    *(uint8_t*)0x7fff001fed35 = v6898;
    *(uint8_t*)0x7fff001fed34 = v6899;
    *(uint8_t*)0x7fff001fed33 = v6900;
    *(uint8_t*)0x7fff001fed32 = v6901;
    *(uint8_t*)0x7fff001fed31 = v6902;
    *(uint128_t*)0x7fff001fed30 = v7628;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t516;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v6956;
    *(uint8_t*)0x7fff001fed5e = v6957;
    *(uint8_t*)0x7fff001fed5d = v6958;
    *(uint8_t*)0x7fff001fed5c = v6959;
    *(uint8_t*)0x7fff001fed5b = v6960;
    *(uint8_t*)0x7fff001fed5a = v6961;
    *(uint8_t*)0x7fff001fed59 = v6962;
    *(uint8_t*)0x7fff001fed57 = v6945;
    *(uint8_t*)0x7fff001fed56 = v6946;
    *(uint8_t*)0x7fff001fed55 = v6947;
    *(uint8_t*)0x7fff001fed54 = v6948;
    *(uint8_t*)0x7fff001fed53 = v6949;
    *(uint8_t*)0x7fff001fed52 = v6950;
    *(uint8_t*)0x7fff001fed51 = v6951;
    *(uint128_t*)0x7fff001fed50 = v7705;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t517;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v7062;
    *(uint8_t*)0x7fff001fed9e = v7063;
    *(uint8_t*)0x7fff001fed9d = v7064;
    *(uint8_t*)0x7fff001fed9c = v7065;
    *(uint8_t*)0x7fff001fed9b = v7066;
    *(uint8_t*)0x7fff001fed9a = v7067;
    *(uint8_t*)0x7fff001fed99 = v7068;
    *(uint8_t*)0x7fff001fed97 = v7024;
    *(uint8_t*)0x7fff001fed96 = v7025;
    *(uint8_t*)0x7fff001fed95 = v7026;
    *(uint8_t*)0x7fff001fed94 = v7027;
    *(uint8_t*)0x7fff001fed93 = v7028;
    *(uint8_t*)0x7fff001fed92 = v7029;
    *(uint8_t*)0x7fff001fed91 = v7030;
    *(uint128_t*)0x7fff001fed90 = v7858;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t518;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v7252;
    *(uint8_t*)0x7fff001fedfe = v7253;
    *(uint8_t*)0x7fff001fedfd = v7254;
    *(uint8_t*)0x7fff001fedfc = v7255;
    *(uint8_t*)0x7fff001fedfb = v7256;
    *(uint8_t*)0x7fff001fedfa = v7257;
    *(uint8_t*)0x7fff001fedf9 = v7258;
    *(uint8_t*)0x7fff001fedf7 = v7241;
    *(uint8_t*)0x7fff001fedf6 = v7242;
    *(uint8_t*)0x7fff001fedf5 = v7243;
    *(uint8_t*)0x7fff001fedf4 = v7244;
    *(uint8_t*)0x7fff001fedf3 = v7245;
    *(uint8_t*)0x7fff001fedf2 = v7246;
    *(uint8_t*)0x7fff001fedf1 = v7247;
    *(uint128_t*)0x7fff001fedf0 = v8087;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t519;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v7274;
    *(uint8_t*)0x7fff001fee0e = v7275;
    *(uint8_t*)0x7fff001fee0d = v7276;
    *(uint8_t*)0x7fff001fee0c = v7277;
    *(uint8_t*)0x7fff001fee0b = v7278;
    *(uint8_t*)0x7fff001fee0a = v7279;
    *(uint8_t*)0x7fff001fee09 = v7280;
    *(uint8_t*)0x7fff001fee07 = v7263;
    *(uint8_t*)0x7fff001fee06 = v7264;
    *(uint8_t*)0x7fff001fee05 = v7265;
    *(uint8_t*)0x7fff001fee04 = v7266;
    *(uint8_t*)0x7fff001fee03 = v7267;
    *(uint8_t*)0x7fff001fee02 = v7268;
    *(uint8_t*)0x7fff001fee01 = v7269;
    *(uint128_t*)0x7fff001fee00 = v8126;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t520;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v7315;
    *(uint8_t*)0x7fff001fee2e = v7316;
    *(uint8_t*)0x7fff001fee2d = v7317;
    *(uint8_t*)0x7fff001fee2c = v7318;
    *(uint8_t*)0x7fff001fee2b = v7319;
    *(uint8_t*)0x7fff001fee2a = v7320;
    *(uint8_t*)0x7fff001fee29 = v7321;
    *(uint8_t*)0x7fff001fee27 = v7296;
    *(uint8_t*)0x7fff001fee26 = v7297;
    *(uint8_t*)0x7fff001fee25 = v7298;
    *(uint8_t*)0x7fff001fee24 = v7299;
    *(uint8_t*)0x7fff001fee23 = v7300;
    *(uint8_t*)0x7fff001fee22 = v7301;
    *(uint8_t*)0x7fff001fee21 = v7302;
    *(uint128_t*)0x7fff001fee20 = v8203;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t521;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v7375;
    *(uint8_t*)0x7fff001fee5e = v7376;
    *(uint8_t*)0x7fff001fee5d = v7377;
    *(uint8_t*)0x7fff001fee5c = v7378;
    *(uint8_t*)0x7fff001fee5b = v7379;
    *(uint8_t*)0x7fff001fee5a = v7380;
    *(uint8_t*)0x7fff001fee59 = v7381;
    *(uint8_t*)0x7fff001fee57 = v7356;
    *(uint8_t*)0x7fff001fee56 = v7357;
    *(uint8_t*)0x7fff001fee55 = v7358;
    *(uint8_t*)0x7fff001fee54 = v7359;
    *(uint8_t*)0x7fff001fee53 = v7360;
    *(uint8_t*)0x7fff001fee52 = v7361;
    *(uint8_t*)0x7fff001fee51 = v7362;
    *(uint128_t*)0x7fff001fee50 = v8318;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t522;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v7405;
    *(uint8_t*)0x7fff001fee6e = v7406;
    *(uint8_t*)0x7fff001fee6d = v7407;
    *(uint8_t*)0x7fff001fee6c = v7408;
    *(uint8_t*)0x7fff001fee6b = v7409;
    *(uint8_t*)0x7fff001fee6a = v7410;
    *(uint8_t*)0x7fff001fee69 = v7411;
    *(uint8_t*)0x7fff001fee67 = v7386;
    *(uint8_t*)0x7fff001fee66 = v7387;
    *(uint8_t*)0x7fff001fee65 = v7388;
    *(uint8_t*)0x7fff001fee64 = v7389;
    *(uint8_t*)0x7fff001fee63 = v7390;
    *(uint8_t*)0x7fff001fee62 = v7391;
    *(uint8_t*)0x7fff001fee61 = v7392;
    *(uint128_t*)0x7fff001fee60 = v8357;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t523;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7416;
    *(uint8_t*)0x7fff001fee7e = v7417;
    *(uint8_t*)0x7fff001fee7d = v7418;
    *(uint8_t*)0x7fff001fee7c = v7419;
    *(uint8_t*)0x7fff001fee7b = v7420;
    *(uint8_t*)0x7fff001fee7a = v7421;
    *(uint8_t*)0x7fff001fee79 = v7422;
    *(uint8_t*)0x7fff001fee77 = v7397;
    *(uint8_t*)0x7fff001fee76 = v7398;
    *(uint8_t*)0x7fff001fee75 = v7399;
    *(uint8_t*)0x7fff001fee74 = v7400;
    *(uint8_t*)0x7fff001fee73 = v7401;
    *(uint8_t*)0x7fff001fee72 = v7402;
    *(uint8_t*)0x7fff001fee71 = v7403;
    *(uint128_t*)0x7fff001fee70 = v8396;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140163d5b: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t524;
    *(uint8_t*)0x7fff001feff6 = t525;
    *(uint8_t*)0x7fff001feff5 = t526;
    *(uint8_t*)0x7fff001feff4 = t527;
    *(uint8_t*)0x7fff001feff3 = t528;
    *(uint8_t*)0x7fff001feff2 = t529;
    *(uint8_t*)0x7fff001feff1 = t530;
    *(uint64_t*)0x7fff001feff0 = v8544;

    // 0x140163d5f: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t531;
    *(uint8_t*)0x7fff001fefee = t532;
    *(uint8_t*)0x7fff001fefed = t533;
    *(uint8_t*)0x7fff001fefec = t534;
    *(uint8_t*)0x7fff001fefeb = t535;
    *(uint8_t*)0x7fff001fefea = t536;
    *(uint8_t*)0x7fff001fefe9 = t537;
    *(uint64_t*)0x7fff001fefe8 = v8534;

    // 0x140163d63: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v8542;

    // 0x140163d67: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8532;

    // 0x140163d6b: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t545;
    *(uint8_t*)0x7fff001fefd6 = t546;
    *(uint8_t*)0x7fff001fefd5 = t547;
    *(uint8_t*)0x7fff001fefd4 = t548;
    *(uint8_t*)0x7fff001fefd3 = t549;
    *(uint8_t*)0x7fff001fefd2 = t550;
    *(uint8_t*)0x7fff001fefd1 = t551;
    *(uint64_t*)0x7fff001fefd0 = v8536;

    // 0x140163d6f: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t552;
    *(uint8_t*)0x7fff001fefce = t553;
    *(uint8_t*)0x7fff001fefcd = t554;
    *(uint8_t*)0x7fff001fefcc = t555;
    *(uint8_t*)0x7fff001fefcb = t556;
    *(uint8_t*)0x7fff001fefca = t557;
    *(uint8_t*)0x7fff001fefc9 = t558;
    *(uint64_t*)0x7fff001fefc8 = v8550;

    // 0x140163d73: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t559;
    *(uint8_t*)0x7fff001fefc6 = t560;
    *(uint8_t*)0x7fff001fefc5 = t561;
    *(uint8_t*)0x7fff001fefc4 = t562;
    *(uint8_t*)0x7fff001fefc3 = t563;
    *(uint8_t*)0x7fff001fefc2 = t564;
    *(uint8_t*)0x7fff001fefc1 = t565;
    *(uint64_t*)0x7fff001fefc0 = v8546;

    // 0x140163d77: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v8548;

    // 0x140163d82: mov qword ptr [r8 - 0xd0], 0xeacf3bb
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0xe;
    *(uint8_t*)0x7fff001fef2a = 0xac;
    *(uint8_t*)0x7fff001fef29 = 0xf3;
    *(uint64_t*)0x7fff001fef28 = 0xeacf3bb;

    // 0x140163d8d: mov qword ptr [rcx + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v8640;

    // 0x140163d97: movups xmmword ptr [r8 - 0x58], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140163d9c: movups xmmword ptr [r8 - 0x68], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140163da1: movups xmmword ptr [r8 - 0x78], xmm0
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

    // 0x140163da6: movups xmmword ptr [r8 - 0x88], xmm0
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

    // 0x140163dae: movups xmmword ptr [r8 - 0x98], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x140163db6: movups xmmword ptr [r8 - 0xa8], xmm0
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

    // 0x140163dc5: mov qword ptr [r12 + 0xa0], rdx
    *(uint64_t*)0x7fff001fedb0 = v8780;

    // 0x140163dd4: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fedf8 = v8793;

    // 0x140163ddc: mov qword ptr [r12 + 0x148], rax
    *(uint64_t*)0x7fff001fee58 = v8530;

    // 0x140227c5d: movups xmmword ptr [rdx + 0x10], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x140227c61: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x140227c6b: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0xb;
    *(uint8_t*)0x7fff001feed9 = 0xe8;
    *(uint64_t*)0x7fff001feed8 = v8888;

    // 0x140227c6f: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fed10 = v8841;

    // 0x140227c77: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fed58 = v8912;

    // 0x140227c7c: movups xmmword ptr [r12 + 0x158], xmm0
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x140227c85: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fee78 = v8912;

    // 0x1403912dc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x39;
    *(uint8_t*)0x7fff001feec9 = 0x12;
    *(uint64_t*)0x7fff001feec8 = 0x1403912e0;

    // 0x1403dbb9d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed00 = 0x1403dbba2;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed08 = v8984;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed37 = t573;
    *(uint8_t*)0x7fff001fed36 = t574;
    *(uint8_t*)0x7fff001fed35 = t575;
    *(uint8_t*)0x7fff001fed34 = t576;
    *(uint8_t*)0x7fff001fed33 = t577;
    *(uint8_t*)0x7fff001fed32 = t578;
    *(uint8_t*)0x7fff001fed31 = t579;
    *(uint64_t*)0x7fff001fed30 = v8990;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed48 = v8994;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fed50 = v8996;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fed8f = t580;
    *(uint8_t*)0x7fff001fed8e = t581;
    *(uint8_t*)0x7fff001fed8d = t582;
    *(uint8_t*)0x7fff001fed8c = t583;
    *(uint8_t*)0x7fff001fed8b = t584;
    *(uint8_t*)0x7fff001fed8a = t585;
    *(uint8_t*)0x7fff001fed89 = t586;
    *(uint64_t*)0x7fff001fed88 = v9004;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fecf8 = v9016;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fed90 = v9270;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fecf8 = v9284;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feda8 = v9318;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fecf8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fecf0 = v9331;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fece8 = v9034;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedc0 = v9393;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedef = t587;
    *(uint8_t*)0x7fff001fedee = t588;
    *(uint8_t*)0x7fff001feded = t589;
    *(uint8_t*)0x7fff001fedec = t590;
    *(uint8_t*)0x7fff001fedeb = t591;
    *(uint8_t*)0x7fff001fedea = t592;
    *(uint8_t*)0x7fff001fede9 = t593;
    *(uint64_t*)0x7fff001fede8 = v9014;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v9409;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v9018;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee07 = t601;
    *(uint8_t*)0x7fff001fee06 = t602;
    *(uint8_t*)0x7fff001fee05 = t603;
    *(uint8_t*)0x7fff001fee04 = t604;
    *(uint8_t*)0x7fff001fee03 = t605;
    *(uint8_t*)0x7fff001fee02 = t606;
    *(uint8_t*)0x7fff001fee01 = t607;
    *(uint64_t*)0x7fff001fee00 = v9020;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9022;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee27 = t608;
    *(uint8_t*)0x7fff001fee26 = t609;
    *(uint8_t*)0x7fff001fee25 = t610;
    *(uint8_t*)0x7fff001fee24 = t611;
    *(uint8_t*)0x7fff001fee23 = t612;
    *(uint8_t*)0x7fff001fee22 = t613;
    *(uint8_t*)0x7fff001fee21 = t614;
    *(uint64_t*)0x7fff001fee20 = v9026;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9028;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee57 = 0xa1;
    *(uint8_t*)0x7fff001fee56 = 0x44;
    *(uint8_t*)0x7fff001fee55 = 0x96;
    *(uint8_t*)0x7fff001fee54 = 0x6c;
    *(uint8_t*)0x7fff001fee53 = 0x4b;
    *(uint8_t*)0x7fff001fee52 = 0x91;
    *(uint8_t*)0x7fff001fee51 = 0x24;
    *(uint64_t*)0x7fff001fee50 = v9406;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fee5f = t615;
    *(uint8_t*)0x7fff001fee5e = t616;
    *(uint8_t*)0x7fff001fee5d = t617;
    *(uint8_t*)0x7fff001fee5c = t618;
    *(uint8_t*)0x7fff001fee5b = t619;
    *(uint8_t*)0x7fff001fee5a = t620;
    *(uint8_t*)0x7fff001fee59 = t621;
    *(uint64_t*)0x7fff001fee58 = v9036;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v9040;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x1401a5915: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feea0 = v9709;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9731;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec30 = 0x2701628f30d04e91;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t622;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = v9127;
    *(uint8_t*)0x7fff001fec5e = v9128;
    *(uint8_t*)0x7fff001fec5d = v9129;
    *(uint8_t*)0x7fff001fec5c = v9130;
    *(uint8_t*)0x7fff001fec5b = v9131;
    *(uint8_t*)0x7fff001fec5a = v9132;
    *(uint8_t*)0x7fff001fec59 = v9133;
    *(uint8_t*)0x7fff001fec57 = v9108;
    *(uint8_t*)0x7fff001fec56 = v9109;
    *(uint8_t*)0x7fff001fec55 = v9110;
    *(uint8_t*)0x7fff001fec54 = v9111;
    *(uint8_t*)0x7fff001fec53 = v9112;
    *(uint8_t*)0x7fff001fec52 = v9113;
    *(uint8_t*)0x7fff001fec51 = v9114;
    *(uint128_t*)0x7fff001fec50 = v9840;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec70 = 0x7fff001fef300000600000000400;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t623;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = v9274;
    *(uint8_t*)0x7fff001fecbe = v9275;
    *(uint8_t*)0x7fff001fecbd = v9276;
    *(uint8_t*)0x7fff001fecbc = v9277;
    *(uint8_t*)0x7fff001fecbb = v9278;
    *(uint8_t*)0x7fff001fecba = v9279;
    *(uint8_t*)0x7fff001fecb9 = v9280;
    *(uint8_t*)0x7fff001fecb7 = v9236;
    *(uint8_t*)0x7fff001fecb6 = v9237;
    *(uint8_t*)0x7fff001fecb5 = v9238;
    *(uint8_t*)0x7fff001fecb4 = v9239;
    *(uint8_t*)0x7fff001fecb3 = v9240;
    *(uint8_t*)0x7fff001fecb2 = v9241;
    *(uint8_t*)0x7fff001fecb1 = v9242;
    *(uint128_t*)0x7fff001fecb0 = v10069;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecd0 = 0x7fff001feec8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t624;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v9464;
    *(uint8_t*)0x7fff001fed1e = v9465;
    *(uint8_t*)0x7fff001fed1d = v9466;
    *(uint8_t*)0x7fff001fed1c = v9467;
    *(uint8_t*)0x7fff001fed1b = v9468;
    *(uint8_t*)0x7fff001fed1a = v9469;
    *(uint8_t*)0x7fff001fed19 = v9470;
    *(uint8_t*)0x7fff001fed17 = v9453;
    *(uint8_t*)0x7fff001fed16 = v9454;
    *(uint8_t*)0x7fff001fed15 = v9455;
    *(uint8_t*)0x7fff001fed14 = v9456;
    *(uint8_t*)0x7fff001fed13 = v9457;
    *(uint8_t*)0x7fff001fed12 = v9458;
    *(uint8_t*)0x7fff001fed11 = v9459;
    *(uint128_t*)0x7fff001fed10 = v10298;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t625;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v9486;
    *(uint8_t*)0x7fff001fed2e = v9487;
    *(uint8_t*)0x7fff001fed2d = v9488;
    *(uint8_t*)0x7fff001fed2c = v9489;
    *(uint8_t*)0x7fff001fed2b = v9490;
    *(uint8_t*)0x7fff001fed2a = v9491;
    *(uint8_t*)0x7fff001fed29 = v9492;
    *(uint8_t*)0x7fff001fed27 = v9475;
    *(uint8_t*)0x7fff001fed26 = v9476;
    *(uint8_t*)0x7fff001fed25 = v9477;
    *(uint8_t*)0x7fff001fed24 = v9478;
    *(uint8_t*)0x7fff001fed23 = v9479;
    *(uint8_t*)0x7fff001fed22 = v9480;
    *(uint8_t*)0x7fff001fed21 = v9481;
    *(uint128_t*)0x7fff001fed20 = v10337;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v9527;
    *(uint8_t*)0x7fff001fed4e = v9528;
    *(uint8_t*)0x7fff001fed4d = v9529;
    *(uint8_t*)0x7fff001fed4c = v9530;
    *(uint8_t*)0x7fff001fed4b = v9531;
    *(uint8_t*)0x7fff001fed4a = v9532;
    *(uint8_t*)0x7fff001fed49 = v9533;
    *(uint8_t*)0x7fff001fed47 = v9508;
    *(uint8_t*)0x7fff001fed46 = v9509;
    *(uint8_t*)0x7fff001fed45 = v9510;
    *(uint8_t*)0x7fff001fed44 = v9511;
    *(uint8_t*)0x7fff001fed43 = v9512;
    *(uint8_t*)0x7fff001fed42 = v9513;
    *(uint8_t*)0x7fff001fed41 = v9514;
    *(uint128_t*)0x7fff001fed40 = v10414;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0xa144966c4b9124030000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t627;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = v9617;
    *(uint8_t*)0x7fff001fed8e = v9618;
    *(uint8_t*)0x7fff001fed8d = v9619;
    *(uint8_t*)0x7fff001fed8c = v9620;
    *(uint8_t*)0x7fff001fed8b = v9621;
    *(uint8_t*)0x7fff001fed8a = v9622;
    *(uint8_t*)0x7fff001fed89 = v9623;
    *(uint8_t*)0x7fff001fed87 = v9598;
    *(uint8_t*)0x7fff001fed86 = v9599;
    *(uint8_t*)0x7fff001fed85 = v9600;
    *(uint8_t*)0x7fff001fed84 = v9601;
    *(uint8_t*)0x7fff001fed83 = v9602;
    *(uint8_t*)0x7fff001fed82 = v9603;
    *(uint8_t*)0x7fff001fed81 = v9604;
    *(uint128_t*)0x7fff001fed80 = v10567;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef300000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a92689: mov qword ptr [rcx - 8], r10
    *(uint8_t*)0x7fff001feec7 = t628;
    *(uint8_t*)0x7fff001feec6 = t629;
    *(uint8_t*)0x7fff001feec5 = t630;
    *(uint8_t*)0x7fff001feec4 = t631;
    *(uint8_t*)0x7fff001feec3 = t632;
    *(uint8_t*)0x7fff001feec2 = t633;
    *(uint8_t*)0x7fff001feec1 = t634;
    *(uint64_t*)0x7fff001feec0 = v10753;

    // 0x142a9268d: mov qword ptr [rcx - 0x10], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v10743;

    // 0x142a92691: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feeb7 = t635;
    *(uint8_t*)0x7fff001feeb6 = t636;
    *(uint8_t*)0x7fff001feeb5 = t637;
    *(uint8_t*)0x7fff001feeb4 = t638;
    *(uint8_t*)0x7fff001feeb3 = t639;
    *(uint8_t*)0x7fff001feeb2 = t640;
    *(uint8_t*)0x7fff001feeb1 = t641;
    *(uint64_t*)0x7fff001feeb0 = v10751;

    // 0x142a92695: mov qword ptr [rcx - 0x20], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x60;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x4;
    *(uint64_t*)0x7fff001feea8 = v10741;

    // 0x142a92699: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feea7 = t642;
    *(uint8_t*)0x7fff001feea6 = t643;
    *(uint8_t*)0x7fff001feea5 = t644;
    *(uint8_t*)0x7fff001feea4 = t645;
    *(uint8_t*)0x7fff001feea3 = t646;
    *(uint8_t*)0x7fff001feea2 = t647;
    *(uint8_t*)0x7fff001feea1 = t648;
    *(uint64_t*)0x7fff001feea0 = v10745;

    // 0x142a9269d: mov qword ptr [rcx - 0x30], r14
    *(uint8_t*)0x7fff001fee9f = t649;
    *(uint8_t*)0x7fff001fee9e = t650;
    *(uint8_t*)0x7fff001fee9d = t651;
    *(uint8_t*)0x7fff001fee9c = t652;
    *(uint8_t*)0x7fff001fee9b = t653;
    *(uint8_t*)0x7fff001fee9a = t654;
    *(uint8_t*)0x7fff001fee99 = t655;
    *(uint64_t*)0x7fff001fee98 = v10759;

    // 0x142a926a1: mov qword ptr [rcx - 0x38], r11
    *(uint8_t*)0x7fff001fee97 = t656;
    *(uint8_t*)0x7fff001fee96 = t657;
    *(uint8_t*)0x7fff001fee95 = t658;
    *(uint8_t*)0x7fff001fee94 = t659;
    *(uint8_t*)0x7fff001fee93 = t660;
    *(uint8_t*)0x7fff001fee92 = t661;
    *(uint8_t*)0x7fff001fee91 = t662;
    *(uint64_t*)0x7fff001fee90 = v10755;

    // 0x142a926a5: mov qword ptr [rcx - 0x40], rbx
    *(uint8_t*)0x7fff001fee8f = 0xa1;
    *(uint8_t*)0x7fff001fee8e = 0x44;
    *(uint8_t*)0x7fff001fee8d = 0x96;
    *(uint8_t*)0x7fff001fee8c = 0x6c;
    *(uint8_t*)0x7fff001fee8b = 0x4b;
    *(uint8_t*)0x7fff001fee8a = 0x91;
    *(uint8_t*)0x7fff001fee89 = 0x24;
    *(uint64_t*)0x7fff001fee88 = v10757;

    // 0x142a926ad: mov qword ptr [rcx - 0x48], 0xeac2abb
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0xe;
    *(uint8_t*)0x7fff001fee82 = 0xac;
    *(uint8_t*)0x7fff001fee81 = 0x2a;
    *(uint64_t*)0x7fff001fee80 = 0xeac2abb;

    // 0x142a926b5: mov qword ptr [rax + 0x373f55], rsi
    *(uint64_t*)0x140377d18 = v10851;

    // 0x142a926be: mov qword ptr [rcx - 0x70], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v10875;

    // 0x142a926c2: mov qword ptr [rcx - 0x90], rdi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v10875;

    // 0x142a926d0: mov qword ptr [rcx - 0xd0], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xe5;
    *(uint64_t*)0x7fff001fedf8 = v10904;

    // 0x142a926e4: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fec30 = v10919;

    // 0x142a926e8: mov qword ptr [r12 + 0x48], r15
    *(uint64_t*)0x7fff001fec78 = v10761;

    // 0x142a926ed: mov qword ptr [r12 + 0x80], rdx
    *(uint64_t*)0x7fff001fecb0 = v10739;

    // 0x142a926f5: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fed18 = v10851;

    // 0x142a926fd: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001fed28 = v10875;

    // 0x142a9270c: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fed98 = v10981;

    // 0x1403adec1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0xde;
    *(uint64_t*)0x7fff001fede8 = 0x1403adec5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fec30 = v11023;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fec38 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint128_t*)0x7fff001fec48 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fec5f = t663;
    *(uint8_t*)0x7fff001fec5e = t664;
    *(uint8_t*)0x7fff001fec5d = t665;
    *(uint8_t*)0x7fff001fec5c = t666;
    *(uint8_t*)0x7fff001fec5b = t667;
    *(uint8_t*)0x7fff001fec5a = t668;
    *(uint8_t*)0x7fff001fec59 = t669;
    *(uint64_t*)0x7fff001fec58 = v11029;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v11033;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xef;
    *(uint64_t*)0x7fff001fec78 = v11035;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x27;
    *(uint8_t*)0x7fff001fecb6 = 0x1;
    *(uint8_t*)0x7fff001fecb5 = 0x62;
    *(uint8_t*)0x7fff001fecb4 = 0x8f;
    *(uint8_t*)0x7fff001fecb3 = 0x30;
    *(uint8_t*)0x7fff001fecb2 = 0xd0;
    *(uint8_t*)0x7fff001fecb1 = 0x4e;
    *(uint64_t*)0x7fff001fecb0 = v11043;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fec18 = v11055;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001fecb8 = v11309;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fec18 = v11323;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v11357;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fecd8 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fec10 = v11370;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fec08 = v11073;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v11432;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fed17 = t670;
    *(uint8_t*)0x7fff001fed16 = t671;
    *(uint8_t*)0x7fff001fed15 = t672;
    *(uint8_t*)0x7fff001fed14 = t673;
    *(uint8_t*)0x7fff001fed13 = t674;
    *(uint8_t*)0x7fff001fed12 = t675;
    *(uint8_t*)0x7fff001fed11 = t676;
    *(uint64_t*)0x7fff001fed10 = v11053;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fed18 = v11448;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fed27 = t677;
    *(uint8_t*)0x7fff001fed26 = t678;
    *(uint8_t*)0x7fff001fed25 = t679;
    *(uint8_t*)0x7fff001fed24 = t680;
    *(uint8_t*)0x7fff001fed23 = t681;
    *(uint8_t*)0x7fff001fed22 = t682;
    *(uint8_t*)0x7fff001fed21 = t683;
    *(uint64_t*)0x7fff001fed20 = v11057;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11059;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11061;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed38 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fed4f = t684;
    *(uint8_t*)0x7fff001fed4e = t685;
    *(uint8_t*)0x7fff001fed4d = t686;
    *(uint8_t*)0x7fff001fed4c = t687;
    *(uint8_t*)0x7fff001fed4b = t688;
    *(uint8_t*)0x7fff001fed4a = t689;
    *(uint8_t*)0x7fff001fed49 = t690;
    *(uint64_t*)0x7fff001fed48 = v11065;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11067;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint128_t*)0x7fff001fed58 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fed7f = 0xa1;
    *(uint8_t*)0x7fff001fed7e = 0x44;
    *(uint8_t*)0x7fff001fed7d = 0x96;
    *(uint8_t*)0x7fff001fed7c = 0x6c;
    *(uint8_t*)0x7fff001fed7b = 0x4b;
    *(uint8_t*)0x7fff001fed7a = 0x91;
    *(uint8_t*)0x7fff001fed79 = 0x24;
    *(uint64_t*)0x7fff001fed78 = v11445;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fed87 = t691;
    *(uint8_t*)0x7fff001fed86 = t692;
    *(uint8_t*)0x7fff001fed85 = t693;
    *(uint8_t*)0x7fff001fed84 = t694;
    *(uint8_t*)0x7fff001fed83 = t695;
    *(uint8_t*)0x7fff001fed82 = t696;
    *(uint8_t*)0x7fff001fed81 = t697;
    *(uint64_t*)0x7fff001fed80 = v11075;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v11079;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x1403feed8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fec28 = v11719;

    // 0x1413b6cc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fec28 = v11752;

    // 0x1413b6cd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fedc0 = v11771;

    // 0x1413b6ce2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fedc8 = v11784;

    // 0x1413b6cf7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fedd0 = v11799;

    // 0x1425727e1: push rbp
    *(uint8_t*)0x7fff001fec17 = t684;
    *(uint8_t*)0x7fff001fec16 = t685;
    *(uint8_t*)0x7fff001fec15 = t686;
    *(uint8_t*)0x7fff001fec14 = t687;
    *(uint8_t*)0x7fff001fec13 = t688;
    *(uint8_t*)0x7fff001fec12 = t689;
    *(uint8_t*)0x7fff001fec11 = t690;
    *(uint64_t*)0x7fff001fec10 = v11065;

    // 0x142572918: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6ade9dbc17744e0;

    // 0x14257293b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe9d7540c2a2c46a5;

    // 0x142572942: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001feb88 = v12233;

    // 0x142572953: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe9d7540c2a2c46a6;

    // 0x14257296b: mov qword ptr [rsp + 0x28], rcx
    *(uint64_t*)0x7fff001feba0 = v12271;

    // 0x142572979: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001febf8 = v12293;

    // 0x142572997: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001feba8 = v12212;

    // 0x142572a64: mov qword ptr [rsp + 0x88], rbx
    *(uint64_t*)0x7fff001fec00 = v12473;

    // 0x142572adc: mov qword ptr [rsp + 0x90], r8
    *(uint64_t*)0x7fff001fec08 = v12705;

    // 0x142572b54: mov qword ptr [rsp + 0x20], rbx
    *(uint64_t*)0x7fff001feb98 = v12848;

    // 0x142572b5d: mov qword ptr [rsp + 8], rbp
    *(uint64_t*)0x7fff001feb80 = v12866;

    // 0x142572b77: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001febe8 = v12904;

    // 0x142572bbe: mov qword ptr [rsp + 0x68], rdi
    *(uint64_t*)0x7fff001febe0 = v12991;

    // 0x142572c06: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfd3d5a796e4aee45;

    // 0x142572c0d: mov qword ptr [rsp + 0x58], rdi
    *(uint64_t*)0x7fff001febd0 = v13095;

    // 0x142572c22: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001febd8 = v13114;

    // 0x142572c53: mov qword ptr [rsp + 0x78], r8
    *(uint64_t*)0x7fff001febf0 = v13183;

    // 0x142572c78: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001febc0 = v13237;

    // 0x142572c8c: mov qword ptr [rsp + 0x50], r15
    *(uint64_t*)0x7fff001febc8 = v12269;

    // 0x142572c91: cmp r15, rax
    *(bytes<0>*)<sym> = 0x99243bf9fbc1a2be;

    // 0x142572d91: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001feb90 = v13567;

    // 0x142572db8: mov qword ptr [rsp + 0x40], rdi
    *(uint64_t*)0x7fff001febb8 = v13295;

    // 0x14257300a: mov qword ptr [rsp], rdi
    *(uint64_t*)0x7fff001feb78 = v14310;

    // 0x142573040: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001feb80 = v14387;

    // 0x14257306d: mov qword ptr [rsp + 0x38], r9
    *(uint64_t*)0x7fff001febb0 = v14249;

    // 0x1425730a3: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001feb88 = v14493;

    // 0x1425730b8: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fec28 = v14395;

    // 0x1425730bc: mov qword ptr [r12 + 0x90], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14487;

    // 0x1425730ce: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v14544;

    // 0x1425731ac: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fedc0 = v14789;

    // 0x142573273: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fedc8 = v15034;

    // 0x1425732be: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fedd0 = v15105;

    // 0x1425732f2: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001fedd8 = v15160;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v15373;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t698;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feacf = v11185;
    *(uint8_t*)0x7fff001feace = v11186;
    *(uint8_t*)0x7fff001feacd = v11187;
    *(uint8_t*)0x7fff001feacc = v11188;
    *(uint8_t*)0x7fff001feacb = v11189;
    *(uint8_t*)0x7fff001feaca = v11190;
    *(uint8_t*)0x7fff001feac9 = v11191;
    *(uint8_t*)0x7fff001feac7 = v11166;
    *(uint8_t*)0x7fff001feac6 = v11167;
    *(uint8_t*)0x7fff001feac5 = v11168;
    *(uint8_t*)0x7fff001feac4 = v11169;
    *(uint8_t*)0x7fff001feac3 = v11170;
    *(uint8_t*)0x7fff001feac2 = v11171;
    *(uint8_t*)0x7fff001feac1 = v11172;
    *(uint128_t*)0x7fff001feac0 = v15520;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feae0 = 0x7fff001fef30;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feaf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feb00 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feb10 = 0x2701628f30d04e910000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feb30 = 0x7fff001fede80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feb60 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t699;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb7f = v11492;
    *(uint8_t*)0x7fff001feb7e = v11493;
    *(uint8_t*)0x7fff001feb7d = v11494;
    *(uint8_t*)0x7fff001feb7c = v11495;
    *(uint8_t*)0x7fff001feb7b = v11496;
    *(uint8_t*)0x7fff001feb7a = v11497;
    *(uint8_t*)0x7fff001feb79 = v11498;
    *(uint8_t*)0x7fff001feb77 = v11473;
    *(uint8_t*)0x7fff001feb76 = v11474;
    *(uint8_t*)0x7fff001feb75 = v11475;
    *(uint8_t*)0x7fff001feb74 = v11476;
    *(uint8_t*)0x7fff001feb73 = v11477;
    *(uint8_t*)0x7fff001feb72 = v11478;
    *(uint8_t*)0x7fff001feb71 = v11479;
    *(uint128_t*)0x7fff001feb70 = v15939;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb8f = v11514;
    *(uint8_t*)0x7fff001feb8e = v11515;
    *(uint8_t*)0x7fff001feb8d = v11516;
    *(uint8_t*)0x7fff001feb8c = v11517;
    *(uint8_t*)0x7fff001feb8b = v11518;
    *(uint8_t*)0x7fff001feb8a = v11519;
    *(uint8_t*)0x7fff001feb89 = v11520;
    *(uint8_t*)0x7fff001feb87 = v14553;
    *(uint8_t*)0x7fff001feb86 = v14554;
    *(uint8_t*)0x7fff001feb85 = v14555;
    *(uint8_t*)0x7fff001feb84 = v14556;
    *(uint8_t*)0x7fff001feb83 = v14557;
    *(uint8_t*)0x7fff001feb82 = v14558;
    *(uint8_t*)0x7fff001feb81 = v14559;
    *(uint128_t*)0x7fff001feb80 = v15978;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feb90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feba0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febbf = v11577;
    *(uint8_t*)0x7fff001febbe = v11578;
    *(uint8_t*)0x7fff001febbd = v11579;
    *(uint8_t*)0x7fff001febbc = v11580;
    *(uint8_t*)0x7fff001febbb = v11581;
    *(uint8_t*)0x7fff001febba = v11582;
    *(uint8_t*)0x7fff001febb9 = v11583;
    *(uint8_t*)0x7fff001febb7 = v11566;
    *(uint8_t*)0x7fff001febb6 = v11567;
    *(uint8_t*)0x7fff001febb5 = v11568;
    *(uint8_t*)0x7fff001febb4 = v11569;
    *(uint8_t*)0x7fff001febb3 = v11570;
    *(uint8_t*)0x7fff001febb2 = v11571;
    *(uint8_t*)0x7fff001febb1 = v11572;
    *(uint128_t*)0x7fff001febb0 = v16093;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001febc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001febd0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t702;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febef = v11637;
    *(uint8_t*)0x7fff001febee = v11638;
    *(uint8_t*)0x7fff001febed = v11639;
    *(uint8_t*)0x7fff001febec = v11640;
    *(uint8_t*)0x7fff001febeb = v11641;
    *(uint8_t*)0x7fff001febea = v11642;
    *(uint8_t*)0x7fff001febe9 = v11643;
    *(uint8_t*)0x7fff001febe7 = v11626;
    *(uint8_t*)0x7fff001febe6 = v11627;
    *(uint8_t*)0x7fff001febe5 = v11628;
    *(uint8_t*)0x7fff001febe4 = v11629;
    *(uint8_t*)0x7fff001febe3 = v11630;
    *(uint8_t*)0x7fff001febe2 = v11631;
    *(uint8_t*)0x7fff001febe1 = v11632;
    *(uint128_t*)0x7fff001febe0 = v16208;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint128_t*)0x7fff001febf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint128_t*)0x7fff001fec00 = 0x7fff001fee40;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint128_t*)0x7fff001fec10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec20 = 0xfffffffffffffe680000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400859fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fea90 = v16422;

    // 0x140085a0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fec28 = v16441;

    // 0x140085a1d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fec30 = v16454;

    // 0x140085a32: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fec38 = v16469;

    // 0x14117faa2: push rbp
    *(uint8_t*)0x7fff001fea87 = t703;
    *(uint8_t*)0x7fff001fea86 = t704;
    *(uint8_t*)0x7fff001fea85 = t705;
    *(uint8_t*)0x7fff001fea84 = t706;
    *(uint8_t*)0x7fff001fea83 = t707;
    *(uint8_t*)0x7fff001fea82 = t708;
    *(uint8_t*)0x7fff001fea81 = t709;
    *(uint64_t*)0x7fff001fea80 = v15369;

    // 0x14117fab1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fea00 = v16530;

    // 0x14117faba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fea68 = v16543;

    // 0x14117fac3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fe9c7 = t710;
    *(uint8_t*)0x7fff001fe9c6 = t711;
    *(uint8_t*)0x7fff001fe9c5 = t712;
    *(uint8_t*)0x7fff001fe9c4 = t713;
    *(uint8_t*)0x7fff001fe9c3 = t714;
    *(uint8_t*)0x7fff001fe9c2 = t715;
    *(uint8_t*)0x7fff001fe9c1 = t716;
    *(uint64_t*)0x7fff001fe9c0 = v16556;

    // 0x14117faf9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7c59327dbd2fd12;

    // 0x14117fb28: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fe9d0 = v16635;

    // 0x14117fb49: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fe9c8 = v16670;

    // 0x14117fb58: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fe9a7 = t717;
    *(uint8_t*)0x7fff001fe9a6 = t718;
    *(uint8_t*)0x7fff001fe9a5 = t719;
    *(uint8_t*)0x7fff001fe9a4 = t720;
    *(uint8_t*)0x7fff001fe9a3 = t721;
    *(uint8_t*)0x7fff001fe9a2 = t722;
    *(uint8_t*)0x7fff001fe9a1 = t723;
    *(uint64_t*)0x7fff001fe9a0 = v16683;

    // 0x14117fb67: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fe9a8 = v16696;

    // 0x14117fb76: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fea57 = t724;
    *(uint8_t*)0x7fff001fea56 = t725;
    *(uint8_t*)0x7fff001fea55 = t726;
    *(uint8_t*)0x7fff001fea54 = t727;
    *(uint8_t*)0x7fff001fea53 = t728;
    *(uint8_t*)0x7fff001fea52 = t729;
    *(uint8_t*)0x7fff001fea51 = t730;
    *(uint64_t*)0x7fff001fea50 = v16709;

    // 0x14117fb82: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fe998 = v16722;

    // 0x14117fb91: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fea38 = v16735;

    // 0x14117fb9d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fea60 = v16748;

    // 0x14117fbab: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fede7 = t717;
    *(uint8_t*)0x7fff001fede6 = t718;
    *(uint8_t*)0x7fff001fede5 = t719;
    *(uint8_t*)0x7fff001fede4 = t720;
    *(uint8_t*)0x7fff001fede3 = t721;
    *(uint8_t*)0x7fff001fede2 = t722;
    *(uint8_t*)0x7fff001fede1 = t723;
    *(uint64_t*)0x7fff001fede0 = v16683;

    // 0x14117fbe3: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xef;
    *(uint64_t*)0x7fff001fedd8 = v16569;

    // 0x14117fc1b: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x27;
    *(uint8_t*)0x7fff001fedd6 = 0x1;
    *(uint8_t*)0x7fff001fedd5 = 0x62;
    *(uint8_t*)0x7fff001fedd4 = 0x8f;
    *(uint8_t*)0x7fff001fedd3 = 0x30;
    *(uint8_t*)0x7fff001fedd2 = 0xd0;
    *(uint8_t*)0x7fff001fedd1 = 0x4e;
    *(uint64_t*)0x7fff001fedd0 = v16635;

    // 0x14117fc53: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint64_t*)0x7fff001fedc8 = v16709;

    // 0x14117fc8b: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fedc7 = 0xa1;
    *(uint8_t*)0x7fff001fedc6 = 0x44;
    *(uint8_t*)0x7fff001fedc5 = 0x96;
    *(uint8_t*)0x7fff001fedc4 = 0x6c;
    *(uint8_t*)0x7fff001fedc3 = 0x4b;
    *(uint8_t*)0x7fff001fedc2 = 0x91;
    *(uint8_t*)0x7fff001fedc1 = 0x24;
    *(uint64_t*)0x7fff001fedc0 = v16696;

    // 0x14117fca9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fea40 = v17033;

    // 0x14117fcba: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fe9b0 = v16668;

    // 0x14117fcdb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fea70 = v17102;

    // 0x14117fcf9: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fe9b8 = v17132;

    // 0x14117fd0d: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fea30 = v16573;

    // 0x14117fd2c: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fea20 = v16571;

    // 0x14117fd33: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fea78 = v17214;

    // 0x14117fd54: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fea48 = v17252;

    // 0x14117fe3f: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fe9d8 = v17526;

    // 0x14117fe57: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fea28 = v17551;

    // 0x14117fe9c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3dcc47e018551446;

    // 0x14117fea9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fea08 = v17658;

    // 0x14117fee0: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fe9e0 = v16399;

    // 0x14117ff6d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fea10 = v17884;

    // 0x14117ffc6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeec2bff7acd41759;

    // 0x14117fff9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fea18 = v18051;

    // 0x1411800f9: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xe;
    *(uint8_t*)0x7fff001fecda = 0xac;
    *(uint8_t*)0x7fff001fecd9 = 0x89;
    *(uint64_t*)0x7fff001fecd8 = v18357;

    // 0x141180116: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9703ea7a1b480110;

    // 0x141180146: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fea60 = v18456;

    // 0x141180154: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fea40 = v18485;

    // 0x141180187: cmp r9, rax
    *(bytes<0>*)<sym> = 0x372c4218fbce9e6e;

    // 0x1411801c4: mov qword ptr [rcx + r8], rdi
    *(uint64_t*)0x140377d18 = v18355;

    // 0x141180253: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fea70 = v18773;

    // 0x14118025a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fea58 = v18521;

    // 0x141180265: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001fe9f8 = v18537;

    // 0x1411802c0: cmp r12, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x1411802f9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fea57 = t732;
    *(uint8_t*)0x7fff001fea56 = t733;
    *(uint8_t*)0x7fff001fea55 = t734;
    *(uint8_t*)0x7fff001fea54 = t735;
    *(uint8_t*)0x7fff001fea53 = t736;
    *(uint8_t*)0x7fff001fea52 = t737;
    *(uint8_t*)0x7fff001fea51 = t738;
    *(uint64_t*)0x7fff001fea50 = v18974;

    // 0x1411803c1: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fe9e8 = v18925;

    // 0x14118040a: mov qword ptr [rcx + rdi], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x1b;
    *(uint8_t*)0x7fff001fec59 = 0xc0;
    *(uint64_t*)0x7fff001fec58 = v19285;

    // 0x141180425: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xafa8bddc07d916d9;

    // 0x141180466: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fea48 = v19397;

    // 0x1411804a2: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001fe9f0 = v19339;

    // 0x1411804b0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fea78 = v19508;

    // 0x1411804e4: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fea58 = v19568;

    // 0x14118055a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2af757a;

    // 0x141180562: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfaf355dc;

    // 0x141180598: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xe9a26e15;

    // 0x14118059d: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x29a26e15;

    // 0x1411805ac: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfebf3bf8;

    // 0x1411805ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fea90 = v19890;

    // 0x1411805be: mov qword ptr [r12 + 8], r8
    *(uint64_t*)0x7fff001fea98 = v19642;

    // 0x1411805cc: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ebf3bf8;

    // 0x141180613: mov qword ptr [r12 + 0x30], rcx
    *(uint64_t*)0x7fff001feac0 = v20028;

    // 0x141180629: mov qword ptr [r12 + 0x88], rax
    *(uint64_t*)0x7fff001feb18 = v20061;

    // 0x1411806a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fea68 = v20160;

    // 0x1411806ea: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001feb80 = v20267;

    // 0x141180741: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001febb0 = v20357;

    // 0x141180761: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v20392;

    // 0x141180799: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xee;
    *(uint64_t*)0x7fff001fec00 = v20467;

    // 0x1411807e1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fec28 = v20554;

    // 0x14118083e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fec30 = v20655;

    // 0x141180850: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fec38 = v20674;

    // 0x14118088a: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001fec40 = v20733;

    // 0x1404179b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x41;
    *(uint8_t*)0x7fff001fec49 = 0x79;
    *(uint64_t*)0x7fff001fec48 = 0x1404179ba;

    // 0x1401bc08d: push r15
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v20962;

    // 0x1401bc08f: push r14
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xef;
    *(uint64_t*)0x7fff001fec38 = v20938;

    // 0x1401bc091: push rsi
    *(uint8_t*)0x7fff001fec37 = 0xba;
    *(uint8_t*)0x7fff001fec36 = 0x68;
    *(uint8_t*)0x7fff001fec35 = 0x9b;
    *(uint8_t*)0x7fff001fec34 = 0x85;
    *(uint8_t*)0x7fff001fec33 = 0x42;
    *(uint8_t*)0x7fff001fec32 = 0xaf;
    *(uint8_t*)0x7fff001fec31 = 0x75;
    *(uint64_t*)0x7fff001fec30 = v20946;

    // 0x1401bc092: push rdi
    *(uint8_t*)0x7fff001fec2f = t739;
    *(uint8_t*)0x7fff001fec2e = t740;
    *(uint8_t*)0x7fff001fec2d = t741;
    *(uint8_t*)0x7fff001fec2c = t742;
    *(uint8_t*)0x7fff001fec2b = t743;
    *(uint8_t*)0x7fff001fec2a = t744;
    *(uint8_t*)0x7fff001fec29 = t745;
    *(uint64_t*)0x7fff001fec28 = v20978;

    // 0x1401bc093: push rbp
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xec;
    *(uint64_t*)0x7fff001fec20 = v20968;

    // 0x1401bc094: push rbx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xee;
    *(uint64_t*)0x7fff001fec18 = v20976;

    // 0x1401bc0e9: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bc142: call r9
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x1b;
    *(uint8_t*)0x7fff001febd9 = 0xc1;
    *(uint64_t*)0x7fff001febd8 = 0x1401bc145;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fea10 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fea18 = v21222;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fea40 = v21192;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fea48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fea58 = v20936;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fea60 = v21215;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fea68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fea78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fea88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fea98 = v21164;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fea08 = v21201;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feaa0 = v21449;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feaa8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fea08 = v21463;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feab8 = v21497;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fea08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fea00 = v21510;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fe9f8 = v20976;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fead0 = v21572;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fead8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001feae8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001feaf8 = v21207;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feb00 = v21588;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feb0f = t746;
    *(uint8_t*)0x7fff001feb0e = t747;
    *(uint8_t*)0x7fff001feb0d = t748;
    *(uint8_t*)0x7fff001feb0c = t749;
    *(uint8_t*)0x7fff001feb0b = t750;
    *(uint8_t*)0x7fff001feb0a = t751;
    *(uint8_t*)0x7fff001feb09 = t752;
    *(uint64_t*)0x7fff001feb08 = v20960;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001feb17 = 0x6c;
    *(uint8_t*)0x7fff001feb16 = 0xc4;
    *(uint8_t*)0x7fff001feb15 = 0x71;
    *(uint8_t*)0x7fff001feb14 = 0x75;
    *(uint8_t*)0x7fff001feb13 = 0x5c;
    *(uint8_t*)0x7fff001feb12 = 0x61;
    *(uint8_t*)0x7fff001feb11 = 0x5a;
    *(uint64_t*)0x7fff001feb10 = v21132;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feb18 = v20964;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint128_t*)0x7fff001feb20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xee;
    *(uint64_t*)0x7fff001feb30 = v21084;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v20970;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint128_t*)0x7fff001feb40 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint128_t*)0x7fff001feb50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x7f;
    *(uint8_t*)0x7fff001feb64 = 0xff;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x1f;
    *(uint8_t*)0x7fff001feb61 = 0xee;
    *(uint64_t*)0x7fff001feb60 = v21585;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001feb68 = v21086;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint128_t*)0x7fff001feb70 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feb87 = 0x67;
    *(uint8_t*)0x7fff001feb86 = 0x9e;
    *(uint8_t*)0x7fff001feb85 = 0x9d;
    *(uint8_t*)0x7fff001feb84 = 0x4d;
    *(uint8_t*)0x7fff001feb83 = 0x94;
    *(uint8_t*)0x7fff001feb82 = 0x59;
    *(uint8_t*)0x7fff001feb81 = 0x66;
    *(uint64_t*)0x7fff001feb80 = v21181;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint128_t*)0x7fff001feb88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feb98 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001febb0 = v21888;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v21910;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint8_t*)0x7fff001fe958 = 0x0;
    *(uint128_t*)0x7fff001fe950 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint8_t*)0x7fff001fe968 = 0x0;
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint128_t*)0x7fff001fe960 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint8_t*)0x7fff001fe978 = 0xb;
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint128_t*)0x7fff001fe970 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint8_t*)0x7fff001fe988 = 0x0;
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint128_t*)0x7fff001fe980 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fe990 = 0x600000000400;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint128_t*)0x7fff001fe9a0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint128_t*)0x7fff001fe9b0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint128_t*)0x7fff001fe9c0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint128_t*)0x7fff001fe9d0 = 0x4616d3c374796928ed;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint128_t*)0x7fff001fe9e0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint128_t*)0x7fff001fe9f0 = 0x7fff001febd8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x1;
    *(uint8_t*)0x7fff001fea0b = 0x40;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x3d;
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint128_t*)0x7fff001fea00 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint128_t*)0x7fff001fea10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint128_t*)0x7fff001fea20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x1;
    *(uint8_t*)0x7fff001fea33 = 0x40;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0xf7;
    *(uint128_t*)0x7fff001fea30 = 0xba0a7df7dd19f400000000014000f7f5;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t753;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea4f = v21665;
    *(uint8_t*)0x7fff001fea4e = v21666;
    *(uint8_t*)0x7fff001fea4d = v21667;
    *(uint8_t*)0x7fff001fea4c = v21668;
    *(uint8_t*)0x7fff001fea4b = v21669;
    *(uint8_t*)0x7fff001fea4a = v21670;
    *(uint8_t*)0x7fff001fea49 = v21671;
    *(uint8_t*)0x7fff001fea47 = v21654;
    *(uint8_t*)0x7fff001fea46 = v21655;
    *(uint8_t*)0x7fff001fea45 = v21656;
    *(uint8_t*)0x7fff001fea44 = v21657;
    *(uint8_t*)0x7fff001fea43 = v21658;
    *(uint8_t*)0x7fff001fea42 = v21659;
    *(uint8_t*)0x7fff001fea41 = v21660;
    *(uint128_t*)0x7fff001fea40 = v22513;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fea50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fea60 = 0x1fee010000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fea70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint128_t*)0x7fff001fea80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fea90 = 0x7fff001fee400000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feaa0 = 0x7fff001fed60;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feab0 = 0x679e9d4d945966b40000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feac0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint128_t*)0x7fff001fead0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xee;
    *(uint64_t*)0x7fff001febd0 = v22931;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001febcf = 0x6c;
    *(uint8_t*)0x7fff001febce = 0xc4;
    *(uint8_t*)0x7fff001febcd = 0x71;
    *(uint8_t*)0x7fff001febcc = 0x75;
    *(uint8_t*)0x7fff001febcb = 0x5c;
    *(uint8_t*)0x7fff001febca = 0x61;
    *(uint8_t*)0x7fff001febc9 = 0x5a;
    *(uint64_t*)0x7fff001febc8 = v22929;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v22919;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001febbf = t754;
    *(uint8_t*)0x7fff001febbe = t755;
    *(uint8_t*)0x7fff001febbd = t756;
    *(uint8_t*)0x7fff001febbc = t757;
    *(uint8_t*)0x7fff001febbb = t758;
    *(uint8_t*)0x7fff001febba = t759;
    *(uint8_t*)0x7fff001febb9 = t760;
    *(uint64_t*)0x7fff001febb8 = v22927;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x60;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x4;
    *(uint64_t*)0x7fff001febb0 = v22917;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001febaf = 0x16;
    *(uint8_t*)0x7fff001febae = 0xd3;
    *(uint8_t*)0x7fff001febad = 0xc3;
    *(uint8_t*)0x7fff001febac = 0x74;
    *(uint8_t*)0x7fff001febab = 0x79;
    *(uint8_t*)0x7fff001febaa = 0x69;
    *(uint8_t*)0x7fff001feba9 = 0x28;
    *(uint64_t*)0x7fff001feba8 = v22921;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x7f;
    *(uint8_t*)0x7fff001feba4 = 0xff;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x1f;
    *(uint8_t*)0x7fff001feba1 = 0xed;
    *(uint64_t*)0x7fff001feba0 = v22935;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x7f;
    *(uint8_t*)0x7fff001feb9c = 0xff;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x1f;
    *(uint8_t*)0x7fff001feb99 = 0xee;
    *(uint64_t*)0x7fff001feb98 = v22933;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v22913;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0xe;
    *(uint8_t*)0x7fff001feb6a = 0xac;
    *(uint8_t*)0x7fff001feb69 = 0xde;
    *(uint64_t*)0x7fff001feb68 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xeb;
    *(uint64_t*)0x140377d18 = v23045;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x10;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x7f;
    *(uint8_t*)0x7fff001fe994 = 0xff;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x1f;
    *(uint8_t*)0x7fff001fe991 = 0xeb;
    *(uint64_t*)0x7fff001fe990 = v23076;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fe99f = 0x6a;
    *(uint8_t*)0x7fff001fe99e = 0x64;
    *(uint8_t*)0x7fff001fe99d = 0x12;
    *(uint8_t*)0x7fff001fe99c = 0x73;
    *(uint8_t*)0x7fff001fe99b = 0xef;
    *(uint8_t*)0x7fff001fe99a = 0xee;
    *(uint8_t*)0x7fff001fe999 = 0xf4;
    *(uint64_t*)0x7fff001fe998 = v23091;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x7f;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x1f;
    *(uint8_t*)0x7fff001fe9f1 = 0xeb;
    *(uint64_t*)0x7fff001fe9f0 = v23120;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x10;
    *(uint64_t*)0x7fff001fea38 = 0x1000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fea48 = v23157;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint64_t*)0x7fff001fea68 = v23175;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fea98 = v23196;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x1;
    *(uint8_t*)0x7fff001feb1b = 0x40;
    *(uint8_t*)0x7fff001feb1a = 0x1b;
    *(uint8_t*)0x7fff001feb19 = 0x8;
    *(uint64_t*)0x7fff001feb18 = v23232;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fe957 = 0x6b;
    *(uint8_t*)0x7fff001fe956 = 0xa8;
    *(uint8_t*)0x7fff001fe955 = 0xf2;
    *(uint8_t*)0x7fff001fe954 = 0xe7;
    *(uint8_t*)0x7fff001fe953 = 0xec;
    *(uint8_t*)0x7fff001fe952 = 0x78;
    *(uint8_t*)0x7fff001fe951 = 0x5c;
    *(uint64_t*)0x7fff001fe950 = v23230;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001feab8 = v23228;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x1;
    *(uint8_t*)0x7fff001fe94b = 0x40;
    *(uint8_t*)0x7fff001fe94a = 0x45;
    *(uint8_t*)0x7fff001fe949 = 0xd3;
    *(uint64_t*)0x7fff001fe948 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x1;
    *(uint8_t*)0x7fff001feb0b = 0x40;
    *(uint8_t*)0x7fff001feb0a = 0x45;
    *(uint8_t*)0x7fff001feb09 = 0xd3;
    *(uint64_t*)0x7fff001feb08 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint64_t*)0x7fff001feb00 = v23310;

    // 0x1401b087f: push rdi
    *(uint64_t*)0x7fff001feaf8 = v23342;

    // 0x1401b0880: push rbx
    *(uint64_t*)0x7fff001feaf0 = v23340;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x1;
    *(uint8_t*)0x7fff001feacb = 0x40;
    *(uint8_t*)0x7fff001feaca = 0x1b;
    *(uint8_t*)0x7fff001feac9 = 0x9;
    *(uint64_t*)0x7fff001feac8 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feac7 = 0x88;
    *(uint8_t*)0x7fff001feac6 = 0xef;
    *(uint8_t*)0x7fff001feac5 = 0x18;
    *(uint8_t*)0x7fff001feac4 = 0xc7;
    *(uint8_t*)0x7fff001feac3 = 0x1d;
    *(uint8_t*)0x7fff001feac2 = 0xde;
    *(uint8_t*)0x7fff001feac1 = 0x2c;
    *(uint64_t*)0x7fff001feac0 = v23326;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001feabf = 0x6a;
    *(uint8_t*)0x7fff001feabe = 0x64;
    *(uint8_t*)0x7fff001feabd = 0x12;
    *(uint8_t*)0x7fff001feabc = 0x73;
    *(uint8_t*)0x7fff001feabb = 0xef;
    *(uint8_t*)0x7fff001feaba = 0xee;
    *(uint8_t*)0x7fff001feab9 = 0xf4;
    *(uint64_t*)0x7fff001feab8 = v23302;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x10;
    *(uint64_t*)0x7fff001feab0 = v23412;

    // 0x1400ccdb7: push rdi
    *(uint64_t*)0x7fff001feaa8 = v23414;

    // 0x1400ccdb8: push rbx
    *(uint64_t*)0x7fff001feaa0 = v23460;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x1;
    *(uint8_t*)0x7fff001fea7b = 0x40;
    *(uint8_t*)0x7fff001fea7a = 0xc;
    *(uint8_t*)0x7fff001fea79 = 0xce;
    *(uint64_t*)0x7fff001fea78 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fea77 = 0x7d;
    *(uint8_t*)0x7fff001fea76 = 0xb7;
    *(uint8_t*)0x7fff001fea75 = 0x38;
    *(uint8_t*)0x7fff001fea74 = 0xf4;
    *(uint8_t*)0x7fff001fea73 = 0xca;
    *(uint8_t*)0x7fff001fea72 = 0x46;
    *(uint8_t*)0x7fff001fea71 = 0x99;
    *(uint64_t*)0x7fff001fea70 = v23684;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001fea6f = 0x6a;
    *(uint8_t*)0x7fff001fea6e = 0x64;
    *(uint8_t*)0x7fff001fea6d = 0x12;
    *(uint8_t*)0x7fff001fea6c = 0x73;
    *(uint8_t*)0x7fff001fea6b = 0xef;
    *(uint8_t*)0x7fff001fea6a = 0xee;
    *(uint8_t*)0x7fff001fea69 = 0xf4;
    *(uint64_t*)0x7fff001fea68 = v23302;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x7f;
    *(uint8_t*)0x7fff001fea64 = 0xff;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x1f;
    *(uint8_t*)0x7fff001fea61 = 0xeb;
    *(uint64_t*)0x7fff001fea60 = v23300;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fea58 = v23609;

    // 0x1400ccc06: push rdi
    *(uint64_t*)0x7fff001fea50 = v23648;

    // 0x1400ccc07: push rbx
    *(uint64_t*)0x7fff001fea48 = v23721;

    // 0x1400ccc08: push rax
    *(uint64_t*)0x7fff001fea40 = v23730;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fea40 = v23937;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint64_t*)0x7fff001fea40 = v24111;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v24131;
    *(bytes<0>*)<sym> = v24111;
    *(bytes<0>*)<sym> = v24131;
    *(bytes<0>*)<sym> = v24131;
    *(bytes<0>*)<sym> = v24131;
    *(uint64_t*)0x14032bd98 = v24111;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = 0x28;
    *(uint8_t*)0x14032bd9e = 0xca;
    *(uint8_t*)0x14032bd9d = 0x8a;
    *(uint8_t*)0x14032bd9c = 0x70;
    *(uint8_t*)0x14032bd9b = 0xc1;
    *(uint8_t*)0x14032bd9a = 0x89;
    *(uint8_t*)0x14032bd99 = 0x31;
    *(uint64_t*)0x14032bd98 = 0x28ca8a70c1893102;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x13073bfeb78d2252;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001feb07 = 0x88;
    *(uint8_t*)0x7fff001feb06 = 0xef;
    *(uint8_t*)0x7fff001feb05 = 0x18;
    *(uint8_t*)0x7fff001feb04 = 0xc7;
    *(uint8_t*)0x7fff001feb03 = 0x1d;
    *(uint8_t*)0x7fff001feb02 = 0xde;
    *(uint8_t*)0x7fff001feb01 = 0x2c;
    *(uint64_t*)0x7fff001feb00 = v24352;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001feaff = 0x6a;
    *(uint8_t*)0x7fff001feafe = 0x64;
    *(uint8_t*)0x7fff001feafd = 0x12;
    *(uint8_t*)0x7fff001feafc = 0x73;
    *(uint8_t*)0x7fff001feafb = 0xef;
    *(uint8_t*)0x7fff001feafa = 0xee;
    *(uint8_t*)0x7fff001feaf9 = 0xf4;
    *(uint64_t*)0x7fff001feaf8 = v24349;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v24442;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xed;
    *(uint64_t*)0x7fff001feae8 = v24439;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x7f;
    *(uint8_t*)0x7fff001feae4 = 0xff;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x1f;
    *(uint8_t*)0x7fff001feae1 = 0xeb;
    *(uint64_t*)0x7fff001feae0 = v23332;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001feadf = 0x6b;
    *(uint8_t*)0x7fff001feade = 0xa8;
    *(uint8_t*)0x7fff001feadd = 0xf2;
    *(uint8_t*)0x7fff001feadc = 0xe7;
    *(uint8_t*)0x7fff001feadb = 0xec;
    *(uint8_t*)0x7fff001feada = 0x78;
    *(uint8_t*)0x7fff001fead9 = 0x5c;
    *(uint64_t*)0x7fff001fead8 = v24436;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v24526;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1010;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x49666c43;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x1;
    *(uint8_t*)0x7fff001feaab = 0x40;
    *(uint8_t*)0x7fff001feaaa = 0x1b;
    *(uint8_t*)0x7fff001feaa9 = 0xa;
    *(uint64_t*)0x7fff001feaa8 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x10;
    *(uint64_t*)0x7fff001feaa0 = v24648;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x10;
    *(uint64_t*)0x7fff001fea98 = v24526;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v24641;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x49;
    *(uint8_t*)0x7fff001fea8a = 0x66;
    *(uint8_t*)0x7fff001fea89 = 0x6c;
    *(uint64_t*)0x7fff001fea88 = v24528;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x1;
    *(uint8_t*)0x7fff001fea5b = 0x40;
    *(uint8_t*)0x7fff001fea5a = 0x15;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fea57 = 0x6e;
    *(uint8_t*)0x7fff001fea56 = 0xe;
    *(uint8_t*)0x7fff001fea55 = 0xf6;
    *(uint8_t*)0x7fff001fea54 = 0x51;
    *(uint8_t*)0x7fff001fea53 = 0x5c;
    *(uint8_t*)0x7fff001fea52 = 0x70;
    *(uint8_t*)0x7fff001fea51 = 0x10;
    *(uint64_t*)0x7fff001fea50 = v24812;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v24849;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fea47 = 0x16;
    *(uint8_t*)0x7fff001fea46 = 0xe1;
    *(uint8_t*)0x7fff001fea45 = 0x72;
    *(uint8_t*)0x7fff001fea44 = 0x3a;
    *(uint8_t*)0x7fff001fea43 = 0xc;
    *(uint8_t*)0x7fff001fea42 = 0x47;
    *(uint8_t*)0x7fff001fea41 = 0x6b;
    *(uint64_t*)0x7fff001fea40 = v24862;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
