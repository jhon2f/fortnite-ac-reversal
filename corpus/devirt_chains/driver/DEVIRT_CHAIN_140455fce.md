# Devirtualized pseudocode — chain driver_140455fce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455fce` |
| seed | `0xe8ef3075ceaa7242` |
| insns_emulated | `3278` |
| expected_insns | `3217` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403ce445` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2887 |
| raw mem_writes | 3233 |
| stmts after lifting | 6120 |
| constant-only writes before fold | 3879 |
| constant-only writes after fold  | 3879 |
| byte-stores coalesced | 330 |
| stmts killed by DCE | 2613 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff220
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2987 ^ v2985)
    t2 = (v2989 * v2985)
    t3 = (v3000 >> 0x3c)
    t4 = (v3009 >> 0x20)
    t5 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
    t6 = (v3018 ^ v2996)
    t7 = (v3034 ^ v3032)
    t8 = (v3036 * v3032)
    t9 = (v3047 >> 0x3c)
   t10 = (v3056 >> 0x20)
   t11 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t12 = (v3025 * v2985)
   t13 = (v3065 ^ v3043)
   t14 = (v3076 * v3032)
   t15 = (v3072 ^ v3083)
   t16 = (v3094 ^ v3087)
   t17 = concat(0x0, ((v3108 == 0) ? 0x1 : 0x0))
   t18 = (v3136 ^ v3123)
   t19 = (v3138 * v3123)
   t20 = (v3149 >> 0x3c)
   t21 = (v3158 >> 0x20)
   t22 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t23 = (v3167 ^ v3145)
   t24 = (v3174 * v3123)
   t25 = (v3181 ^ v3083)
   t26 = (v3203 ^ v3185)
   t27 = concat(0x0, ((v3217 == 0) ? 0x1 : 0x0))
   t28 = (v3234 ^ v3232)
   t29 = (v3236 * v3232)
   t30 = (v3247 >> 0x3c)
   t31 = (v3256 >> 0x20)
   t32 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t33 = (v3265 ^ v3243)
   t34 = (v3272 * v3232)
   t35 = (v3279 ^ v3083)
   t36 = (v3290 ^ v3283)
   t37 = concat(0x0, ((v3304 == 0) ? 0x1 : 0x0))
   t38 = (v3348 ^ v3346)
   t39 = (v3350 * v3346)
   t40 = (v3361 >> 0x3c)
   t41 = (v3370 >> 0x20)
   t42 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t43 = (v3388 ^ v3386)
   t44 = (v3390 * v3386)
   t45 = (v3401 >> 0x3c)
   t46 = (v3410 >> 0x20)
   t47 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t48 = (v3379 ^ v3357)
   t49 = (v3426 * v3346)
   t50 = (v3419 ^ v3397)
   t51 = (v3437 * v3386)
   t52 = (v3433 ^ v3444)
   t53 = (v3457 ^ v3448)
   t54 = (v3468 ^ v3466)
   t55 = (v3483 * v3466)
   t56 = (v3494 >> 0x3c)
   t57 = (v3503 >> 0x20)
   t58 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t59 = (v3512 ^ v3490)
   t60 = (v3519 * v3466)
   t61 = (v3526 ^ v3455)
   t62 = (v3548 ^ v3541)
   t63 = (v3550 | v3459)
   t64 = concat(extract<63:8>(v3459), ((v3577 == 1) ? 0x1 : 0x0))
   t65 = (v3583 ^ v3581)
   t66 = (v3585 * v3581)
   t67 = (v3596 >> 0x3c)
   t68 = (v3605 >> 0x20)
   t69 = (v3607 >> (zext<64>(extract<7:0>(v3598)) & 0x3f))
   t70 = (v3614 ^ v3592)
   t71 = (v3621 * v3581)
   t72 = concat(extract<63:8>(v3459), 0x0)
   t73 = (v3628 ^ v3455)
   t74 = concat(0x0, ((v3654 == 1) ? 0x1 : 0x0))
   t75 = (v3230 | v3689)
   t76 = (v3702 | v3317)
   t77 = (v3709 | v3121)
   t78 = (v3730 * v3723)
   t79 = (v3736 + v3732)
   t80 = (v3738 * v2055)
   t81 = (v3847 * v3930)
   t82 = (v4477 ^ v4475)
   t83 = (v4479 * v4475)
   t84 = (v4490 >> 0x3c)
   t85 = (v4499 >> 0x20)
   t86 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t87 = (v4508 ^ v4486)
   t88 = (v4546 * v4475)
   t89 = (v4559 ^ v4557)
   t90 = (v4561 * v4557)
   t91 = (v4572 >> 0x3c)
   t92 = (v4581 >> 0x20)
   t93 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t94 = (v4590 ^ v4568)
   t95 = (v4597 * v4557)
   t96 = (v4553 ^ v4604)
   t97 = (v4617 ^ v4615)
   t98 = (v4619 * v4615)
   t99 = (v4630 >> 0x3c)
  t100 = (v4639 >> 0x20)
  t101 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
  t102 = (v4655 ^ v4608)
  t103 = (v4648 ^ v4626)
  t104 = (v4677 * v4615)
  t105 = (v4684 ^ v4604)
  t106 = (v4695 ^ v4688)
  t107 = (v4755 | v4697)
  t108 = concat(extract<63:8>(v4697), ((v4762 == 1) ? 0x1 : 0x0))
  t109 = (v4768 ^ v4766)
  t110 = (v4770 * v4766)
  t111 = (v4781 >> 0x3c)
  t112 = (v4790 >> 0x20)
  t113 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
  t114 = (v4799 ^ v4777)
  t115 = (v4806 * v4766)
  t116 = (v4813 ^ v4604)
  t117 = (v4833 ^ v4826)
  t118 = concat(0x0, ((v4847 == 1) ? 0x1 : 0x0))
  t119 = (v3845 ^ v4855)
  t120 = (v4857 * v4855)
  t121 = (v4868 >> 0x3c)
  t122 = (v4877 >> 0x20)
  t123 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
  t124 = (v4886 ^ v4864)
  t125 = (v4911 * v4855)
  t126 = (v4918 ^ v4604)
  t127 = (v4973 + v4965)
  t128 = (v4983 | v3103)
  t129 = (v4985 | v3299)
  t130 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
  t131 = (v5093 ^ v5091)
  t132 = (v5095 * v5091)
  t133 = (v5106 >> 0x3c)
  t134 = (v5115 >> 0x20)
  t135 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t136 = (v5124 ^ v5102)
  t137 = (v5131 * v5091)
  t138 = (v5138 ^ v3083)
  t139 = (v5178 + v5170)
  t140 = (v5190 ^ v5188)
  t141 = (v5192 * v5188)
  t142 = (v5203 >> 0x3c)
  t143 = (v5212 >> 0x20)
  t144 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
  t145 = (v5221 ^ v5199)
  t146 = (v5263 * v5188)
  t147 = (v5270 ^ v3455)
  t148 = (v5345 + v5337)
  t149 = (v5426 * v5422)
  t150 = (v5484 * v5424)
  t151 = (v5490 * v5424)
  t152 = (v5614 * v5616)
  t153 = (v5624 * v5622)
  t154 = (v5630 * v5616)
  t155 = (v5626 + v5641)
  t156 = (v4842 | v4697)
  t157 = (v5730 | v4657)
  t158 = concat(0x643762ad15d8da, ((v5762 == 0) ? 0x1 : 0x0))
  t159 = concat(0x643762ad15d8da, (((v5762 == 0) ? 0x1 : 0x0) | 0x1))
  t160 = concat(0x643762ad15d8da, ((((v5762 == 0) ? 0x1 : 0x0) | 0x1) & 0x69))
  t161 = zext<?>(v5781)
  t162 = (v5795 * v5722)
  t163 = (v5808 + v5802)
  t164 = zext<?>(v5879)
  t165 = zext<?>(v5887)
  t166 = zext<?>(v5902)
  t167 = zext<?>(v5905)
  t168 = zext<?>(v5913)
  t169 = (v5937 >> 0x16)
  t170 = zext<?>(v5946)
  t171 = zext<?>(v5949)
  t172 = zext<?>(v5957)
  t173 = zext<?>(v5960)
  t174 = concat(0x0, (((~(v5994) & ~(v5998)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6012)
  t176 = zext<?>(v6028)
  t177 = zext<?>(v6037)
  t178 = (v6029 << 0x16)
  t179 = (v5877 >> 0x2c)
  t180 = zext<?>(v6075)
  t181 = concat(0x0, (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6155)
  t183 = zext<?>(v6164)
  t184 = concat(0x0, ((v6185 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6189)
  t186 = zext<?>(v6197)
  t187 = zext<?>(v6205)
  t188 = zext<?>(v6214)
  t189 = zext<?>(v6231)
  t190 = (v6240 & v6052)
  t191 = (v6232 << 0x2c)
  t192 = (v6242 | v6249)
  t193 = (v6263 * v6256)
  t194 = (v6256 - v6269)
  t195 = (v6265 - v6269)
  t196 = (v6785 & 0xffffffffffffff00)
  t197 = (v6801 * v6794)
  t198 = (v6807 * v6809)
  t199 = (v6809 * v6783)
  t200 = (v6815 + v6803)
  t201 = (v6855 * v6783)
  t202 = (v6839 + v6783)
  t203 = (v6857 + v6839)
  t204 = (v7001 * v7003)
  t205 = (v7011 * v7003)
  t206 = (v7065 + v4922)
  t207 = (v7226 + v7063)
  t208 = (v7264 + v7262)
  t209 = (v7286 + v5274)
  t210 = (v7322 + v7314)
  t211 = (v10424 ^ v10420)
  t212 = (v10426 * v10420)
  t213 = (v10437 >> 0x3c)
  t214 = (v10446 >> 0x20)
  t215 = (v10448 >> (zext<64>(extract<7:0>(v10439)) & 0x3f))
  t216 = (v10464 ^ v10462)
  t217 = (v10468 * v10462)
  t218 = (v10479 >> 0x3c)
  t219 = (v10488 >> 0x20)
  t220 = (v10490 >> (zext<64>(extract<7:0>(v10481)) & 0x3f))
  t221 = (v10455 ^ v10433)
  t222 = (v10504 * v10420)
  t223 = (v10497 ^ v10475)
  t224 = (v10515 * v10462)
  t225 = (v10511 ^ v10522)
  t226 = concat(0x33f2d195499832, ((v10646 == 1) ? 0x1 : 0x0))
  t227 = (v10656 ^ v10654)
  t228 = (v10660 * v10654)
  t229 = (v10671 >> 0x3c)
  t230 = (v10680 >> 0x20)
  t231 = (v10682 >> (zext<64>(extract<7:0>(v10673)) & 0x3f))
  t232 = (v10689 ^ v10667)
  t233 = (v10696 * v10654)
  t234 = (v10703 ^ v10522)
  t235 = concat(extract<63:8>(v10466), ((v10722 == 1) ? 0x1 : 0x0))
  t236 = (v10732 ^ v10730)
  t237 = (v10734 * v10730)
  t238 = (v10745 >> 0x3c)
  t239 = (v10754 >> 0x20)
  t240 = (v10756 >> (zext<64>(extract<7:0>(v10747)) & 0x3f))
  t241 = (v10763 ^ v10741)
  t242 = (v10770 * v10730)
  t243 = (v10777 ^ v10522)
  t244 = concat(extract<63:8>(v10781), ((v10796 == 1) ? 0x1 : 0x0))
  t245 = (v10806 ^ v10804)
  t246 = (v10808 * v10804)
  t247 = (v10819 >> 0x3c)
  t248 = (v10828 >> 0x20)
  t249 = (v10830 >> (zext<64>(extract<7:0>(v10821)) & 0x3f))
  t250 = (v10837 ^ v10815)
  t251 = (v10844 * v10804)
  t252 = (v10851 ^ v10522)
  t253 = (v10890 + v10882)
  t254 = concat(extract<63:8>(v10466), (((v10722 == 1) ? 0x1 : 0x0) & ((v10646 == 1) ? 0x1 : 0x0)))
  t255 = concat(extract<63:8>(v10466), ((((v10722 == 1) ? 0x1 : 0x0) & ((v10646 == 1) ? 0x1 : 0x0)) & ((v10796 == 1) ? 0x1 : 0x0)))
  t256 = zext<?>(v10915)
  t257 = (v11557 * v11559)
  t258 = (v11593 * v11559)
  t259 = (v11603 + v11595)
  t260 = (v11611 + v11619)
  t261 = (v11638 * v11573)
  t262 = (v11751 * v11753)
  t263 = (v11785 * v11753)
  t264 = (v11793 + v11787)
  t265 = (v11801 + v11809)
  t266 = (v11819 * v11765)
  t267 = zext<?>(v12097)
  t268 = -(v12098)
  t269 = (v12118 - v12098)
  t270 = (v12087 ^ v12297)
  t271 = (v12297 - v12299)
  t272 = (v12325 - v12299)
  t273 = (v12327 - v12321)
  t274 = (v12321 + v12299)
  t275 = concat(0x0, ((v10722 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((v10722 == 1) ? 0x1 : 0x0) & ((v10796 == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((v10722 == 1) ? 0x1 : 0x0) & ((v10796 == 1) ? 0x1 : 0x0)) & ((v10646 == 1) ? 0x1 : 0x0)))
  t278 = zext<?>(v12581)
  t279 = zext<?>(v12596)
  t280 = (v12729 * v12731)
  t281 = (v12761 * v12731)
  t282 = (v12763 + v12299)
  t283 = (v12731 * v12745)
  t284 = (v10855 + v12866)
  t285 = (v12906 + v12898)
  t286 = zext<?>(v13314)
  t287 = zext<?>(v13525)
  t288 = zext<?>(v13556)
  t289 = zext<?>(v13587)
  t290 = zext<?>(v13918)
  t291 = zext<?>(v14009)
  t292 = concat(v13568, v13569, v13570, v13571, v13572, v13573, v13574, v13575)
  t293 = (v18115 * v18117)
  t294 = (v18133 * v18131)
  t295 = (v18135 + v18119)
  t296 = (v18127 * v18113)
  t297 = (v18151 * v18117)
  t298 = (v18161 + v18153)
  t299 = (v18169 + v18177)
  t300 = (v18196 * v18131)
  t301 = (v18179 + v18147)
  t302 = (v18198 + v18147)
  t303 = (v18271 + v18224)
  t304 = (v18309 * v18311)
  t305 = (v18325 * v18323)
  t306 = (v18327 + v18313)
  t307 = (v18319 * v18307)
  t308 = (v18343 * v18311)
  t309 = (v18351 + v18345)
  t310 = (v18359 + v18367)
  t311 = (v18377 * v18323)
  t312 = (v18369 + v18339)
  t313 = (v18379 + v18339)
  t314 = (v18423 + v18405)
  t315 = (v18677 - v18671)
  t316 = (v18661 - v18671)
  t317 = (v18729 + v18713)
  t318 = (v18645 ^ v18854)
  t319 = (v18854 - v18856)
  t320 = -(v18856)
  t321 = (v18884 - v18878)
  t322 = (v18878 + v18856)
  t323 = (v18908 + v18900)
  t324 = (v19283 * v19285)
  t325 = (v19301 * v19299)
  t326 = (v19303 + v19287)
  t327 = (v19315 * v19285)
  t328 = (v19317 + v18856)
  t329 = (v19295 * v19281)
  t330 = (v19285 * v19299)
  t331 = (v19321 + v19329)
  t332 = (v19333 + v19329)
  t333 = (v19375 + v19359)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v3103)
  t419 = extract<55:48>(v3103)
  t420 = extract<47:40>(v3103)
  t421 = extract<39:32>(v3103)
  t422 = extract<31:24>(v3103)
  t423 = extract<23:16>(v3103)
  t424 = extract<15:8>(v3103)
  t425 = extract<63:56>(v2792)
  t426 = extract<55:48>(v2792)
  t427 = extract<47:40>(v2792)
  t428 = extract<39:32>(v2792)
  t429 = extract<31:24>(v2792)
  t430 = extract<23:16>(v2792)
  t431 = extract<15:8>(v2792)
  t432 = extract<63:56>(v3083)
  t433 = extract<55:48>(v3083)
  t434 = extract<47:40>(v3083)
  t435 = extract<39:32>(v3083)
  t436 = extract<31:24>(v3083)
  t437 = extract<23:16>(v3083)
  t438 = extract<15:8>(v3083)
  t439 = extract<63:56>(v3212)
  t440 = extract<55:48>(v3212)
  t441 = extract<47:40>(v3212)
  t442 = extract<39:32>(v3212)
  t443 = extract<31:24>(v3212)
  t444 = extract<23:16>(v3212)
  t445 = extract<15:8>(v3212)
  t446 = extract<63:56>(v3299)
  t447 = extract<55:48>(v3299)
  t448 = extract<47:40>(v3299)
  t449 = extract<39:32>(v3299)
  t450 = extract<31:24>(v3299)
  t451 = extract<23:16>(v3299)
  t452 = extract<15:8>(v3299)
  t453 = extract<63:56>(v3333)
  t454 = extract<55:48>(v3333)
  t455 = extract<47:40>(v3333)
  t456 = extract<39:32>(v3333)
  t457 = extract<31:24>(v3333)
  t458 = extract<23:16>(v3333)
  t459 = extract<15:8>(v3333)
  t460 = extract<63:56>(v3455)
  t461 = extract<55:48>(v3455)
  t462 = extract<47:40>(v3455)
  t463 = extract<39:32>(v3455)
  t464 = extract<31:24>(v3455)
  t465 = extract<23:16>(v3455)
  t466 = extract<15:8>(v3455)
  t467 = (v3639 - v3646)
  t468 = extract<63:56>(v3748)
  t469 = extract<55:48>(v3748)
  t470 = extract<47:40>(v3748)
  t471 = extract<39:32>(v3748)
  t472 = extract<31:24>(v3748)
  t473 = extract<23:16>(v3748)
  t474 = extract<15:8>(v3748)
  t475 = extract<63:56>(v3776)
  t476 = extract<55:48>(v3776)
  t477 = extract<47:40>(v3776)
  t478 = extract<39:32>(v3776)
  t479 = extract<31:24>(v3776)
  t480 = extract<23:16>(v3776)
  t481 = extract<15:8>(v3776)
  t482 = extract<63:56>(v3789)
  t483 = extract<55:48>(v3789)
  t484 = extract<47:40>(v3789)
  t485 = extract<39:32>(v3789)
  t486 = extract<31:24>(v3789)
  t487 = extract<23:16>(v3789)
  t488 = extract<15:8>(v3789)
  t489 = extract<63:56>(v3819)
  t490 = extract<55:48>(v3819)
  t491 = extract<47:40>(v3819)
  t492 = extract<39:32>(v3819)
  t493 = extract<31:24>(v3819)
  t494 = extract<23:16>(v3819)
  t495 = extract<15:8>(v3819)
  t496 = extract<63:56>(v3832)
  t497 = extract<55:48>(v3832)
  t498 = extract<47:40>(v3832)
  t499 = extract<39:32>(v3832)
  t500 = extract<31:24>(v3832)
  t501 = extract<23:16>(v3832)
  t502 = extract<15:8>(v3832)
  t503 = extract<63:56>(v3847)
  t504 = extract<55:48>(v3847)
  t505 = extract<47:40>(v3847)
  t506 = extract<39:32>(v3847)
  t507 = extract<31:24>(v3847)
  t508 = extract<23:16>(v3847)
  t509 = extract<15:8>(v3847)
  t510 = extract<63:56>(v3938)
  t511 = extract<55:48>(v3938)
  t512 = extract<47:40>(v3938)
  t513 = extract<39:32>(v3938)
  t514 = extract<31:24>(v3938)
  t515 = extract<23:16>(v3938)
  t516 = extract<15:8>(v3938)
  t517 = extract<63:56>(v4657)
  t518 = extract<55:48>(v4657)
  t519 = extract<47:40>(v4657)
  t520 = extract<39:32>(v4657)
  t521 = extract<31:24>(v4657)
  t522 = extract<23:16>(v4657)
  t523 = extract<15:8>(v4657)
  t524 = extract<63:56>(v4697)
  t525 = extract<55:48>(v4697)
  t526 = extract<47:40>(v4697)
  t527 = extract<39:32>(v4697)
  t528 = extract<31:24>(v4697)
  t529 = extract<23:16>(v4697)
  t530 = extract<15:8>(v4697)
  t531 = extract<63:56>(v4922)
  t532 = extract<55:48>(v4922)
  t533 = extract<47:40>(v4922)
  t534 = extract<39:32>(v4922)
  t535 = extract<31:24>(v4922)
  t536 = extract<23:16>(v4922)
  t537 = extract<15:8>(v4922)
  t538 = extract<63:56>(v5142)
  t539 = extract<55:48>(v5142)
  t540 = extract<47:40>(v5142)
  t541 = extract<39:32>(v5142)
  t542 = extract<31:24>(v5142)
  t543 = extract<23:16>(v5142)
  t544 = extract<15:8>(v5142)
  t545 = extract<63:56>(v5274)
  t546 = extract<55:48>(v5274)
  t547 = extract<47:40>(v5274)
  t548 = extract<39:32>(v5274)
  t549 = extract<31:24>(v5274)
  t550 = extract<23:16>(v5274)
  t551 = extract<15:8>(v5274)
  t552 = extract<63:56>(v5595)
  t553 = extract<55:48>(v5595)
  t554 = extract<47:40>(v5595)
  t555 = extract<39:32>(v5595)
  t556 = extract<31:24>(v5595)
  t557 = extract<23:16>(v5595)
  t558 = extract<15:8>(v5595)
  t559 = ((((v5762 == 0) ? 0x1 : 0x0) | 0x1) & 0x69)
  t560 = zext<?>(v5780)
  t561 = extract<63:56>(v5816)
  t562 = extract<55:48>(v5816)
  t563 = extract<47:40>(v5816)
  t564 = extract<39:32>(v5816)
  t565 = extract<31:24>(v5816)
  t566 = extract<23:16>(v5816)
  t567 = extract<15:8>(v5816)
  t568 = extract<31:0>(v5877)
  t569 = (v5902 & 0x3fffff)
  t570 = (v5887 & 0x3fffff)
  t571 = extract<31:0>(v5939)
  t572 = (v5946 & 0x3fffff)
  t573 = -(v5913)
  t574 = (v5957 & 0x3fffff)
  t575 = -(extract<31:0>(v6000))
  t576 = (0x3fffff & v6028)
  t577 = extract<31:0>(v6059)
  t578 = (v6037 - v6012)
  t579 = (v5960 + extract<31:0>(v6000))
  t580 = -(v6155)
  t581 = (v6164 & 0x3fffff)
  t582 = (extract<31:0>(v6187) & extract<31:0>(v6000))
  t583 = (v6189 | extract<31:0>(v6153))
  t584 = (v6197 + v6075)
  t585 = (v6214 - v6205)
  t586 = extract<63:56>(v6709)
  t587 = extract<55:48>(v6709)
  t588 = extract<47:40>(v6709)
  t589 = extract<39:32>(v6709)
  t590 = extract<31:24>(v6709)
  t591 = extract<23:16>(v6709)
  t592 = extract<15:8>(v6709)
  t593 = extract<63:56>(v5695)
  t594 = extract<55:48>(v5695)
  t595 = extract<47:40>(v5695)
  t596 = extract<39:32>(v5695)
  t597 = extract<31:24>(v5695)
  t598 = extract<23:16>(v5695)
  t599 = extract<15:8>(v5695)
  t600 = extract<63:56>(v6733)
  t601 = extract<55:48>(v6733)
  t602 = extract<47:40>(v6733)
  t603 = extract<39:32>(v6733)
  t604 = extract<31:24>(v6733)
  t605 = extract<23:16>(v6733)
  t606 = extract<15:8>(v6733)
  t607 = extract<63:56>(v6331)
  t608 = extract<55:48>(v6331)
  t609 = extract<47:40>(v6331)
  t610 = extract<39:32>(v6331)
  t611 = extract<31:24>(v6331)
  t612 = extract<23:16>(v6331)
  t613 = extract<15:8>(v6331)
  t614 = extract<63:56>(v6963)
  t615 = extract<55:48>(v6963)
  t616 = extract<47:40>(v6963)
  t617 = extract<39:32>(v6963)
  t618 = extract<31:24>(v6963)
  t619 = extract<23:16>(v6963)
  t620 = extract<15:8>(v6963)
  t621 = extract<63:56>(v6982)
  t622 = extract<55:48>(v6982)
  t623 = extract<47:40>(v6982)
  t624 = extract<39:32>(v6982)
  t625 = extract<31:24>(v6982)
  t626 = extract<23:16>(v6982)
  t627 = extract<15:8>(v6982)
  t628 = extract<63:56>(v7042)
  t629 = extract<55:48>(v7042)
  t630 = extract<47:40>(v7042)
  t631 = extract<39:32>(v7042)
  t632 = extract<31:24>(v7042)
  t633 = extract<23:16>(v7042)
  t634 = extract<15:8>(v7042)
  t635 = extract<63:56>(v7572)
  t636 = extract<55:48>(v7572)
  t637 = extract<47:40>(v7572)
  t638 = extract<39:32>(v7572)
  t639 = extract<31:24>(v7572)
  t640 = extract<23:16>(v7572)
  t641 = extract<15:8>(v7572)
  t642 = extract<63:56>(v7824)
  t643 = extract<55:48>(v7824)
  t644 = extract<47:40>(v7824)
  t645 = extract<39:32>(v7824)
  t646 = extract<31:24>(v7824)
  t647 = extract<23:16>(v7824)
  t648 = extract<15:8>(v7824)
  t649 = extract<63:56>(v7837)
  t650 = extract<55:48>(v7837)
  t651 = extract<47:40>(v7837)
  t652 = extract<39:32>(v7837)
  t653 = extract<31:24>(v7837)
  t654 = extract<23:16>(v7837)
  t655 = extract<15:8>(v7837)
  t656 = extract<63:56>(v7850)
  t657 = extract<55:48>(v7850)
  t658 = extract<47:40>(v7850)
  t659 = extract<39:32>(v7850)
  t660 = extract<31:24>(v7850)
  t661 = extract<23:16>(v7850)
  t662 = extract<15:8>(v7850)
  t663 = extract<63:56>(v7863)
  t664 = extract<55:48>(v7863)
  t665 = extract<47:40>(v7863)
  t666 = extract<39:32>(v7863)
  t667 = extract<31:24>(v7863)
  t668 = extract<23:16>(v7863)
  t669 = extract<15:8>(v7863)
  t670 = extract<63:56>(v7876)
  t671 = extract<55:48>(v7876)
  t672 = extract<47:40>(v7876)
  t673 = extract<39:32>(v7876)
  t674 = extract<31:24>(v7876)
  t675 = extract<23:16>(v7876)
  t676 = extract<15:8>(v7876)
  t677 = extract<63:56>(v7915)
  t678 = extract<55:48>(v7915)
  t679 = extract<47:40>(v7915)
  t680 = extract<39:32>(v7915)
  t681 = extract<31:24>(v7915)
  t682 = extract<23:16>(v7915)
  t683 = extract<15:8>(v7915)
  t684 = extract<63:56>(v7928)
  t685 = extract<55:48>(v7928)
  t686 = extract<47:40>(v7928)
  t687 = extract<39:32>(v7928)
  t688 = extract<31:24>(v7928)
  t689 = extract<23:16>(v7928)
  t690 = extract<15:8>(v7928)
  t691 = extract<63:56>(v7941)
  t692 = extract<55:48>(v7941)
  t693 = extract<47:40>(v7941)
  t694 = extract<39:32>(v7941)
  t695 = extract<31:24>(v7941)
  t696 = extract<23:16>(v7941)
  t697 = extract<15:8>(v7941)
  t698 = extract<63:56>(v7954)
  t699 = extract<55:48>(v7954)
  t700 = extract<47:40>(v7954)
  t701 = extract<39:32>(v7954)
  t702 = extract<31:24>(v7954)
  t703 = extract<23:16>(v7954)
  t704 = extract<15:8>(v7954)
  t705 = extract<63:56>(v7967)
  t706 = extract<55:48>(v7967)
  t707 = extract<47:40>(v7967)
  t708 = extract<39:32>(v7967)
  t709 = extract<31:24>(v7967)
  t710 = extract<23:16>(v7967)
  t711 = extract<15:8>(v7967)
  t712 = extract<63:56>(v8006)
  t713 = extract<55:48>(v8006)
  t714 = extract<47:40>(v8006)
  t715 = extract<39:32>(v8006)
  t716 = extract<31:24>(v8006)
  t717 = extract<23:16>(v8006)
  t718 = extract<15:8>(v8006)
  t719 = extract<63:56>(v8770)
  t720 = extract<55:48>(v8770)
  t721 = extract<47:40>(v8770)
  t722 = extract<39:32>(v8770)
  t723 = extract<31:24>(v8770)
  t724 = extract<23:16>(v8770)
  t725 = extract<15:8>(v8770)
  t726 = (v10631 - v10638)
  t727 = ((v10646 == 1) ? 0x1 : 0x0)
  t728 = (v10707 - v10714)
  t729 = ((v10722 == 1) ? 0x1 : 0x0)
  t730 = (v10781 - v10788)
  t731 = ((v10796 == 1) ? 0x1 : 0x0)
  t732 = ((((v10722 == 1) ? 0x1 : 0x0) & ((v10646 == 1) ? 0x1 : 0x0)) & ((v10796 == 1) ? 0x1 : 0x0))
  t733 = zext<?>(v10914)
  t734 = extract<63:56>(v11717)
  t735 = extract<55:48>(v11717)
  t736 = extract<47:40>(v11717)
  t737 = extract<39:32>(v11717)
  t738 = extract<31:24>(v11717)
  t739 = extract<23:16>(v11717)
  t740 = extract<15:8>(v11717)
  t741 = extract<63:56>(v11869)
  t742 = extract<55:48>(v11869)
  t743 = extract<47:40>(v11869)
  t744 = extract<39:32>(v11869)
  t745 = extract<31:24>(v11869)
  t746 = extract<23:16>(v11869)
  t747 = extract<15:8>(v11869)
  t748 = (extract<31:0>(v12095) * 0x13b4ebb1)
  t749 = extract<63:56>(v12176)
  t750 = extract<55:48>(v12176)
  t751 = extract<47:40>(v12176)
  t752 = extract<39:32>(v12176)
  t753 = extract<31:24>(v12097)
  t754 = extract<23:16>(v12097)
  t755 = extract<15:8>(v12097)
  t756 = extract<63:56>(v12355)
  t757 = extract<55:48>(v12355)
  t758 = extract<47:40>(v12355)
  t759 = extract<39:32>(v12355)
  t760 = extract<31:24>(v12355)
  t761 = extract<23:16>(v12355)
  t762 = extract<15:8>(v12355)
  t763 = extract<31:0>(v12574)
  t764 = ((((v10722 == 1) ? 0x1 : 0x0) & ((v10796 == 1) ? 0x1 : 0x0)) & ((v10646 == 1) ? 0x1 : 0x0))
  t765 = zext<?>(v12595)
  t766 = extract<63:56>(v12825)
  t767 = extract<55:48>(v12825)
  t768 = extract<47:40>(v12825)
  t769 = extract<39:32>(v12825)
  t770 = extract<31:24>(v12825)
  t771 = extract<23:16>(v12825)
  t772 = extract<15:8>(v12825)
  t773 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12834, v12835, v12836, v12837, v12838, v12839, v12840, v12841)
  t774 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v12364, v12365, v12366, v12367, v12368, v12369, v12370, v12371)
  t775 = concat(v12220, v12221, v12222, v12223, v12224, v12225, v12226, v12227, v12185, v12186, v12187, v12188, v12189, v12190, v12191, v12192)
  t776 = concat(v6760, v6761, v6762, v6763, v6764, v6765, v6766, v6767, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t777 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11878, v11879, v11880, v11881, v11882, v11883, v11884, v11885)
  t778 = concat(v11739, v11740, v11741, v11742, v11743, v11744, v11745, v11746, v11728, v11729, v11730, v11731, v11732, v11733, v11734, v11735)
  t779 = extract<63:56>(v13224)
  t780 = extract<55:48>(v13224)
  t781 = extract<47:40>(v13224)
  t782 = extract<39:32>(v13224)
  t783 = extract<31:24>(v13224)
  t784 = extract<23:16>(v13224)
  t785 = extract<15:8>(v13224)
  t786 = extract<63:56>(v14384)
  t787 = extract<55:48>(v14384)
  t788 = extract<47:40>(v14384)
  t789 = extract<39:32>(v14384)
  t790 = extract<31:24>(v14384)
  t791 = extract<23:16>(v14384)
  t792 = extract<15:8>(v14384)
  t793 = extract<63:56>(v14397)
  t794 = extract<55:48>(v14397)
  t795 = extract<47:40>(v14397)
  t796 = extract<39:32>(v14397)
  t797 = extract<31:24>(v14397)
  t798 = extract<23:16>(v14397)
  t799 = extract<15:8>(v14397)
  t800 = extract<63:56>(v14488)
  t801 = extract<55:48>(v14488)
  t802 = extract<47:40>(v14488)
  t803 = extract<39:32>(v14488)
  t804 = extract<31:24>(v14488)
  t805 = extract<23:16>(v14488)
  t806 = extract<15:8>(v14488)
  t807 = extract<63:56>(v14566)
  t808 = extract<55:48>(v14566)
  t809 = extract<47:40>(v14566)
  t810 = extract<39:32>(v14566)
  t811 = extract<31:24>(v14566)
  t812 = extract<23:16>(v14566)
  t813 = extract<15:8>(v14566)
  t814 = extract<63:56>(v18275)
  t815 = extract<55:48>(v18275)
  t816 = extract<47:40>(v18275)
  t817 = extract<39:32>(v18275)
  t818 = extract<31:24>(v18275)
  t819 = extract<23:16>(v18275)
  t820 = extract<15:8>(v18275)
  t821 = extract<63:56>(v18427)
  t822 = extract<55:48>(v18427)
  t823 = extract<47:40>(v18427)
  t824 = extract<39:32>(v18427)
  t825 = extract<31:24>(v18427)
  t826 = extract<23:16>(v18427)
  t827 = extract<15:8>(v18427)
  t828 = extract<63:56>(v18733)
  t829 = extract<55:48>(v18733)
  t830 = extract<47:40>(v18733)
  t831 = extract<39:32>(v18733)
  t832 = extract<31:24>(v18733)
  t833 = extract<23:16>(v18733)
  t834 = extract<15:8>(v18733)
  t835 = extract<63:56>(v18912)
  t836 = extract<55:48>(v18912)
  t837 = extract<47:40>(v18912)
  t838 = extract<39:32>(v18912)
  t839 = extract<31:24>(v18912)
  t840 = extract<23:16>(v18912)
  t841 = extract<15:8>(v18912)
  t842 = extract<63:56>(v19379)
  t843 = extract<55:48>(v19379)
  t844 = extract<47:40>(v19379)
  t845 = extract<39:32>(v19379)
  t846 = extract<31:24>(v19379)
  t847 = extract<23:16>(v19379)
  t848 = extract<15:8>(v19379)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017ae20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14209ca42: mov rbp, rsp
    rbp = v2770;

    // 0x14209ca4c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14209ca54: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14209ca63: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14209cadd: mov rax, r13
    rax = v2926;

    // 0x14209caf0: imul rcx, rsi
    rcx = v2946;

    // 0x14209cb08: mov r10, rdi
    r10 = v2792;

    // 0x14209cb0b: xor r10, rdx
    r10 = t1;

    // 0x14209cb0e: imul r10, rdx
    r10 = t2;

    // 0x14209cb12: mov rcx, r10
    rcx = v2996;

    // 0x14209cb15: shr rcx, 0x3c
    rcx = t3;

    // 0x14209cb19: mov rax, r10
    rax = v2996;

    // 0x14209cb1c: shr rax, 0x20
    rax = t4;

    // 0x14209cb20: shr rax, cl
    rax = t5;

    // 0x14209cb23: xor rax, r10
    rax = t6;

    // 0x14209cb30: mov r11, rdi
    r11 = v2792;

    // 0x14209cb33: xor r11, r10
    r11 = t7;

    // 0x14209cb36: imul r11, r10
    r11 = t8;

    // 0x14209cb3a: mov rcx, r11
    rcx = v3043;

    // 0x14209cb3d: shr rcx, 0x3c
    rcx = t9;

    // 0x14209cb41: mov rsi, r11
    rsi = v3043;

    // 0x14209cb44: shr rsi, 0x20
    rsi = t10;

    // 0x14209cb48: shr rsi, cl
    rsi = t11;

    // 0x14209cb4b: imul rax, rdx
    rax = t12;

    // 0x14209cb4f: xor rsi, r11
    rsi = t13;

    // 0x14209cb52: imul rsi, r10
    rsi = t14;

    // 0x14209cb56: xor rax, rsi
    rax = t15;

    // 0x14209cb66: xor rcx, rax
    rcx = t16;

    // 0x14209cb6d: setne r11b
    r11 = t17;

    // 0x14209cb7f: mov rdx, rdi
    rdx = v2792;

    // 0x14209cb82: xor rdx, rax
    rdx = t18;

    // 0x14209cb85: imul rdx, rax
    rdx = t19;

    // 0x14209cb89: mov rcx, rdx
    rcx = v3145;

    // 0x14209cb8c: shr rcx, 0x3c
    rcx = t20;

    // 0x14209cb90: mov r10, rdx
    r10 = v3145;

    // 0x14209cb93: shr r10, 0x20
    r10 = t21;

    // 0x14209cb97: shr r10, cl
    r10 = t22;

    // 0x14209cb9a: xor r10, rdx
    r10 = t23;

    // 0x14209cb9d: imul r10, rax
    r10 = t24;

    // 0x14209cba1: xor r10, rsi
    r10 = t25;

    // 0x14209cbb5: xor rax, r10
    rax = t26;

    // 0x14209cbbc: setne r15b
    r15 = t27;

    // 0x14209cbca: mov rdx, rdi
    rdx = v2792;

    // 0x14209cbcd: xor rdx, rax
    rdx = t28;

    // 0x14209cbd0: imul rdx, rax
    rdx = t29;

    // 0x14209cbd4: mov rcx, rdx
    rcx = v3243;

    // 0x14209cbd7: shr rcx, 0x3c
    rcx = t30;

    // 0x14209cbdb: mov r10, rdx
    r10 = v3243;

    // 0x14209cbde: shr r10, 0x20
    r10 = t31;

    // 0x14209cbe2: shr r10, cl
    r10 = t32;

    // 0x14209cbe5: xor r10, rdx
    r10 = t33;

    // 0x14209cbe8: imul r10, rax
    r10 = t34;

    // 0x14209cbec: xor r10, rsi
    r10 = t35;

    // 0x14209cbfc: xor rax, r10
    rax = t36;

    // 0x14209cc03: setne r9b
    r9 = t37;

    // 0x14209cc14: mov r8, r14
    r8 = v2807;

    // 0x14209cc1a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14209cc33: mov rdx, rsi
    rdx = v3333;

    // 0x14209cc36: xor rdx, r12
    rdx = t38;

    // 0x14209cc39: imul rdx, r12
    rdx = t39;

    // 0x14209cc3d: mov rcx, rdx
    rcx = v3357;

    // 0x14209cc40: shr rcx, 0x3c
    rcx = t40;

    // 0x14209cc44: mov r14, rdx
    r14 = v3357;

    // 0x14209cc47: shr r14, 0x20
    r14 = t41;

    // 0x14209cc4b: shr r14, cl
    r14 = t42;

    // 0x14209cc58: mov rax, rsi
    rax = v3333;

    // 0x14209cc5b: xor rax, rdi
    rax = t43;

    // 0x14209cc5e: imul rax, rdi
    rax = t44;

    // 0x14209cc62: mov rcx, rax
    rcx = v3397;

    // 0x14209cc65: shr rcx, 0x3c
    rcx = t45;

    // 0x14209cc69: mov r10, rax
    r10 = v3397;

    // 0x14209cc6c: shr r10, 0x20
    r10 = t46;

    // 0x14209cc70: shr r10, cl
    r10 = t47;

    // 0x14209cc73: xor r14, rdx
    r14 = t48;

    // 0x14209cc76: imul r14, r12
    r14 = t49;

    // 0x14209cc7a: xor r10, rax
    r10 = t50;

    // 0x14209cc7d: imul r10, rdi
    r10 = t51;

    // 0x14209cc81: xor r14, r10
    r14 = t52;

    // 0x14209cc84: mov rdi, r10
    rdi = v3444;

    // 0x14209cc91: xor rax, r14
    rax = t53;

    // 0x14209cc9e: mov r10, rsi
    r10 = v3333;

    // 0x14209cca1: mov r12, rsi
    r12 = v3333;

    // 0x14209ccab: xor r10, rdx
    r10 = t54;

    // 0x14209ccae: imul r10, rdx
    r10 = t55;

    // 0x14209ccb2: mov rcx, r10
    rcx = v3490;

    // 0x14209ccb5: shr rcx, 0x3c
    rcx = t56;

    // 0x14209ccb9: mov r14, r10
    r14 = v3490;

    // 0x14209ccbc: shr r14, 0x20
    r14 = t57;

    // 0x14209ccc0: shr r14, cl
    r14 = t58;

    // 0x14209ccc3: xor r14, r10
    r14 = t59;

    // 0x14209ccc6: imul r14, rdx
    r14 = t60;

    // 0x14209ccce: xor r14, rdi
    r14 = t61;

    // 0x14209ccdb: xor rcx, r14
    rcx = t62;

    // 0x14209cce8: or rcx, rax
    rcx = t63;

    // 0x14209cceb: sete al
    rax = t64;

    // 0x14209ccf8: mov r10, r12
    r10 = v3470;

    // 0x14209ccfb: xor r10, rdx
    r10 = t65;

    // 0x14209ccfe: imul r10, rdx
    r10 = t66;

    // 0x14209cd02: mov rcx, r10
    rcx = v3592;

    // 0x14209cd05: shr rcx, 0x3c
    rcx = t67;

    // 0x14209cd09: mov r14, r10
    r14 = v3592;

    // 0x14209cd0c: shr r14, 0x20
    r14 = t68;

    // 0x14209cd10: shr r14, cl
    r14 = t69;

    // 0x14209cd13: xor r14, r10
    r14 = t70;

    // 0x14209cd16: imul r14, rdx
    r14 = t71;

    // 0x14209cd1a: and al, bl
    rax = t72;

    // 0x14209cd1c: xor r14, rdi
    r14 = t73;

    // 0x14209cd31: sete cl
    rcx = t74;

    // 0x14209cd50: or r15, rax
    r15 = t75;

    // 0x14209cd53: or r15, r9
    r15 = t76;

    // 0x14209cd56: or r15, r11
    r15 = t77;

    // 0x14209cd59: or r15, rcx
    r15 = v3716;

    // 0x14209cd66: imul rax, r15
    rax = t78;

    // 0x14209cd74: add rcx, rax
    rcx = t79;

    // 0x14209cd77: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x14209cd7e: imul rcx, qword ptr [rax + 0x100]
    rcx = t80;

    // 0x14209cd8d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14209cd94: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14209cd9c: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14209cdaf: mov rdi, qword ptr [rax + 0xa8]
    rdi = v2315;

    // 0x14209cdb6: mov r15, qword ptr [rax + 0xf0]
    r15 = v2406;

    // 0x14209cdbd: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14209cdcb: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14209cdd9: mov r11, qword ptr [rax + 0x158]
    r11 = v2059;

    // 0x14209cde0: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14209cdf8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2966;

    // 0x14209ce11: mov r12, r8
    r12 = v3329;

    // 0x14209ce27: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2911;

    // 0x14209ce2b: imul rcx, rbx
    rcx = v3898;

    // 0x14209ce2f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2794;

    // 0x14209ce46: imul rdx, rcx
    rdx = t81;

    // 0x14209ce54: add rdx, qword ptr [rcx + rax]
    rdx = v3932;

    // 0x14209ce73: mov rcx, rdx
    rcx = v3968;

    // 0x14209ce76: mov r10, rdx
    r10 = v3968;

    // 0x14209ce89: imul rdx, rbx
    rdx = v3990;

    // 0x14209cec2: imul rax, rbx
    rax = v4061;

    // 0x14209cef3: mov rsi, r15
    rsi = v3817;

    // 0x14209cef6: xor rsi, rdx
    rsi = v4116;

    // 0x14209cefd: mov rcx, rsi
    rcx = v4127;

    // 0x14209cf04: mov rax, rsi
    rax = v4127;

    // 0x14209cf18: mov r9, r15
    r9 = v3817;

    // 0x14209cf1b: xor r9, rdi
    r9 = v4156;

    // 0x14209cf22: mov rcx, r9
    rcx = v4167;

    // 0x14209cf29: mov r10, r9
    r10 = v4167;

    // 0x14209cf5b: mov rdi, r15
    rdi = v3817;

    // 0x14209cf5e: xor rdi, rsi
    rdi = v4235;

    // 0x14209cf65: mov rcx, rdi
    rcx = v4246;

    // 0x14209cf6c: mov r9, rdi
    r9 = v4246;

    // 0x14209cf97: mov r9, r15
    r9 = v3817;

    // 0x14209cfa1: xor r9, rdi
    r9 = v4302;

    // 0x14209cfa8: mov rcx, r9
    rcx = v4324;

    // 0x14209cfaf: mov r10, r9
    r10 = v4324;

    // 0x14209cfe3: mov r9, r15
    r9 = v3817;

    // 0x14209cfe6: xor r9, rsi
    r9 = v4396;

    // 0x14209cfed: mov rcx, r9
    rcx = v4407;

    // 0x14209cff4: mov r10, r9
    r10 = v4407;

    // 0x14209d01a: mov r10, rcx
    r10 = v4471;

    // 0x14209d027: mov rsi, r11
    rsi = v3845;

    // 0x14209d02a: xor rsi, rax
    rsi = t82;

    // 0x14209d02d: imul rsi, rax
    rsi = t83;

    // 0x14209d031: mov rcx, rsi
    rcx = v4486;

    // 0x14209d034: shr rcx, 0x3c
    rcx = t84;

    // 0x14209d038: mov r9, rsi
    r9 = v4486;

    // 0x14209d03b: shr r9, 0x20
    r9 = t85;

    // 0x14209d03f: shr r9, cl
    r9 = t86;

    // 0x14209d05a: xor r9, rsi
    r9 = t87;

    // 0x14209d05d: imul r9, rax
    r9 = t88;

    // 0x14209d06b: mov rdi, r11
    rdi = v3845;

    // 0x14209d06e: xor rdi, rsi
    rdi = t89;

    // 0x14209d071: imul rdi, rsi
    rdi = t90;

    // 0x14209d075: mov rcx, rdi
    rcx = v4568;

    // 0x14209d078: shr rcx, 0x3c
    rcx = t91;

    // 0x14209d07c: mov rax, rdi
    rax = v4568;

    // 0x14209d07f: shr rax, 0x20
    rax = t92;

    // 0x14209d083: shr rax, cl
    rax = t93;

    // 0x14209d086: xor rax, rdi
    rax = t94;

    // 0x14209d089: imul rax, rsi
    rax = t95;

    // 0x14209d08d: xor r9, rax
    r9 = t96;

    // 0x14209d09a: mov rdi, r11
    rdi = v3845;

    // 0x14209d09d: xor rdi, rsi
    rdi = t97;

    // 0x14209d0a0: imul rdi, rsi
    rdi = t98;

    // 0x14209d0a4: mov rcx, rdi
    rcx = v4626;

    // 0x14209d0a7: shr rcx, 0x3c
    rcx = t99;

    // 0x14209d0ab: mov r8, rdi
    r8 = v4626;

    // 0x14209d0ae: shr r8, 0x20
    r8 = t100;

    // 0x14209d0b2: shr r8, cl
    r8 = t101;

    // 0x14209d0bf: xor rcx, r9
    rcx = t102;

    // 0x14209d0c2: mov r14, rcx
    r14 = v4657;

    // 0x14209d0cc: xor r8, rdi
    r8 = t103;

    // 0x14209d0cf: imul r8, rsi
    r8 = t104;

    // 0x14209d0d3: xor r8, rax
    r8 = t105;

    // 0x14209d0e0: xor rsi, r8
    rsi = t106;

    // 0x14209d106: sub rbx, rdx
    rbx = v4741;

    // 0x14209d10d: mov rcx, r14
    rcx = v4664;

    // 0x14209d110: or rcx, rsi
    rcx = t107;

    // 0x14209d113: sete sil
    rsi = t108;

    // 0x14209d121: mov r8, r11
    r8 = v3845;

    // 0x14209d124: xor r8, rdi
    r8 = t109;

    // 0x14209d127: imul r8, rdi
    r8 = t110;

    // 0x14209d12b: mov rcx, r8
    rcx = v4777;

    // 0x14209d12e: shr rcx, 0x3c
    rcx = t111;

    // 0x14209d132: mov r10, r8
    r10 = v4777;

    // 0x14209d135: shr r10, 0x20
    r10 = t112;

    // 0x14209d139: shr r10, cl
    r10 = t113;

    // 0x14209d13c: xor r10, r8
    r10 = t114;

    // 0x14209d13f: imul r10, rdi
    r10 = t115;

    // 0x14209d149: xor r10, rax
    r10 = t116;

    // 0x14209d158: xor r14, r10
    r14 = t117;

    // 0x14209d15b: sete cl
    rcx = t118;

    // 0x14209d15e: mov r8, rcx
    r8 = v4849;

    // 0x14209d16f: xor r11, rdi
    r11 = t119;

    // 0x14209d172: imul r11, rdi
    r11 = t120;

    // 0x14209d176: mov rcx, r11
    rcx = v4864;

    // 0x14209d179: shr rcx, 0x3c
    rcx = t121;

    // 0x14209d17d: mov r10, r11
    r10 = v4864;

    // 0x14209d180: shr r10, 0x20
    r10 = t122;

    // 0x14209d184: shr r10, cl
    r10 = t123;

    // 0x14209d18e: xor r10, r11
    r10 = t124;

    // 0x14209d191: imul r10, rdi
    r10 = t125;

    // 0x14209d195: xor r10, rax
    r10 = t126;

    // 0x14209d19f: mov rax, qword ptr [rbp - 0x30]
    rax = v3763;

    // 0x14209d1a3: lea r13, [rdx + rax]
    r13 = v4940;

    // 0x14209d1ae: add rdx, rbx
    rdx = v4751;

    // 0x14209d1b1: mov rcx, r10
    rcx = v4922;

    // 0x14209d1b4: sub rcx, rdx
    rcx = v4963;

    // 0x14209d1c1: add rax, rcx
    rax = t127;

    // 0x14209d1c4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3212;

    // 0x14209d1c8: or rdi, qword ptr [rbp - 0x28]
    rdi = t128;

    // 0x14209d1d0: mov rsi, r12
    rsi = v3879;

    // 0x14209d1e4: mov r9, qword ptr [rbp - 0x90]
    r9 = v2849;

    // 0x14209d1ee: add rdx, rax
    rdx = v4992;

    // 0x14209d1fb: sub r11, rdx
    r11 = v5041;

    // 0x14209d20b: or rdi, qword ptr [rbp - 0x50]
    rdi = t129;

    // 0x14209d20f: sete cl
    rcx = t130;

    // 0x14209d21f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2792;

    // 0x14209d223: xor rdi, rsi
    rdi = t131;

    // 0x14209d226: imul rdi, rsi
    rdi = t132;

    // 0x14209d22a: mov rcx, rdi
    rcx = v5102;

    // 0x14209d22d: shr rcx, 0x3c
    rcx = t133;

    // 0x14209d231: mov r8, rdi
    r8 = v5102;

    // 0x14209d234: shr r8, 0x20
    r8 = t134;

    // 0x14209d238: shr r8, cl
    r8 = t135;

    // 0x14209d23b: xor r8, rdi
    r8 = t136;

    // 0x14209d23e: imul r8, rsi
    r8 = t137;

    // 0x14209d242: xor r8, qword ptr [rbp - 0x70]
    r8 = t138;

    // 0x14209d24a: mov rcx, r8
    rcx = v5142;

    // 0x14209d24d: sub rcx, rdx
    rcx = v5160;

    // 0x14209d250: sub rcx, r11
    rcx = v5162;

    // 0x14209d25d: add rdi, rcx
    rdi = t139;

    // 0x14209d26a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3333;

    // 0x14209d271: xor r10, rsi
    r10 = t140;

    // 0x14209d274: imul r10, rsi
    r10 = t141;

    // 0x14209d278: mov rcx, r10
    rcx = v5199;

    // 0x14209d27b: shr rcx, 0x3c
    rcx = t142;

    // 0x14209d27f: mov r12, r10
    r12 = v5199;

    // 0x14209d282: shr r12, 0x20
    r12 = t143;

    // 0x14209d286: shr r12, cl
    r12 = t144;

    // 0x14209d2a2: sub r8, rdx
    r8 = v5245;

    // 0x14209d2a5: sub r8, rcx
    r8 = v5247;

    // 0x14209d2a8: xor r12, r10
    r12 = t145;

    // 0x14209d2ab: imul r12, rsi
    r12 = t146;

    // 0x14209d2af: xor r12, qword ptr [rbp - 0x48]
    r12 = t147;

    // 0x14209d2b7: mov rsi, r12
    rsi = v5274;

    // 0x14209d2ba: sub rsi, rdx
    rsi = v5292;

    // 0x14209d2bd: sub rsi, r11
    rsi = v5294;

    // 0x14209d2c0: sub rsi, rdi
    rsi = v5302;

    // 0x14209d2cb: mov r10, rdx
    r10 = v5318;

    // 0x14209d2d2: sub rsi, r8
    rsi = v5310;

    // 0x14209d2df: add rdx, rsi
    rdx = t148;

    // 0x14209d2e2: add rbx, r13
    rbx = v4942;

    // 0x14209d2e5: add rbx, rax
    rbx = v5355;

    // 0x14209d2e8: add rbx, rcx
    rbx = v5363;

    // 0x14209d2eb: add rbx, r8
    rbx = v5371;

    // 0x14209d2fb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3662;

    // 0x14209d306: add rax, rdx
    rax = v5389;

    // 0x14209d317: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3776;

    // 0x14209d31b: mov rax, rdi
    rax = v5424;

    // 0x14209d31e: imul rax, r11
    rax = t149;

    // 0x14209d322: mov r8, qword ptr [rbp - 0x98]
    r8 = v3879;

    // 0x14209d332: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3864;

    // 0x14209d339: mov rdx, r15
    rdx = v5451;

    // 0x14209d34d: add rdx, rax
    rdx = v5428;

    // 0x14209d350: add rcx, rax
    rcx = v5428;

    // 0x14209d35d: imul rax, rdi
    rax = t150;

    // 0x14209d364: imul r11, rdi
    r11 = t151;

    // 0x14209d368: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4723;

    // 0x14209d370: add rax, rdx
    rax = v5486;

    // 0x14209d373: sub rcx, rdx
    rcx = v5476;

    // 0x14209d376: sub r11, rdx
    r11 = v5497;

    // 0x14209d379: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4893;

    // 0x14209d381: add rax, rcx
    rax = v5507;

    // 0x14209d384: sub r11, rcx
    r11 = v5523;

    // 0x14209d387: mov rcx, rsi
    rcx = v5397;

    // 0x14209d38a: or rcx, r10
    rcx = v5324;

    // 0x14209d391: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5051;

    // 0x14209d395: or rsi, r9
    rsi = v5084;

    // 0x14209d398: or rsi, rcx
    rsi = v5555;

    // 0x14209d39f: mov r10, rsi
    r10 = v5582;

    // 0x14209d3a2: add r11, rax
    r11 = v5537;

    // 0x14209d3b3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3789;

    // 0x14209d3b7: imul rax, rsi
    rax = t152;

    // 0x14209d3c5: mov rcx, rsi
    rcx = v5616;

    // 0x14209d3c8: imul rcx, r13
    rcx = t153;

    // 0x14209d3cf: imul r13, rsi
    r13 = t154;

    // 0x14209d3d3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3802;

    // 0x14209d3da: add rcx, rsi
    rcx = t155;

    // 0x14209d3dd: or rdx, rdi
    rdx = v5501;

    // 0x14209d3e4: mov rdi, rdx
    rdi = v5651;

    // 0x14209d3eb: add rax, rcx
    rax = v5618;

    // 0x14209d3ee: sub r13, rcx
    r13 = v5637;

    // 0x14209d3f5: add r13, rax
    r13 = v5675;

    // 0x14209d415: or r14, qword ptr [rbp - 0xb8]
    r14 = t156;

    // 0x14209d42e: or r14, qword ptr [rbp - 0xc0]
    r14 = t157;

    // 0x14209d435: setne bl
    rbx = t158;

    // 0x14209d438: or bl, sil
    rbx = t159;

    // 0x14209d43b: and bl, dl
    rbx = t160;

    // 0x14209d43d: movzx edx, bl
    rdx = t161;

    // 0x14209d444: or rdx, r10
    rdx = v5782;

    // 0x14209d447: imul rdx, rcx
    rdx = t162;

    // 0x14209d458: add rcx, rdx
    rcx = t163;

    // 0x14209d45f: mov rax, r10
    rax = v5593;

    // 0x14209d462: or rax, rdi
    rax = v5662;

    // 0x14209d47d: add rax, rcx
    rax = v5850;

    // 0x14209d48c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3832;

    // 0x14209d493: or eax, r11d
    rax = t164;

    // 0x14209d496: lea r10d, [r15 + r11]
    r10 = t165;

    // 0x14209d49a: mov edx, r10d
    rdx = t165;

    // 0x14209d4a5: mov ebx, r11d
    rbx = t166;

    // 0x14209d4a8: and ebx, ecx
    rbx = t167;

    // 0x14209d4aa: and edx, ecx
    rdx = t168;

    // 0x14209d4af: mov r14, r15
    r14 = v5451;

    // 0x14209d4b6: mov r9, r11
    r9 = v5877;

    // 0x14209d4b9: shr r9, 0x16
    r9 = t169;

    // 0x14209d4bd: mov edi, r9d
    rdi = t170;

    // 0x14209d4c0: and edi, ecx
    rdi = t171;

    // 0x14209d4c2: lea esi, [r14 + r9]
    rsi = t172;

    // 0x14209d4c6: or r9d, r14d
    r9 = t173;

    // 0x14209d4d7: seta bl
    rbx = t174;

    // 0x14209d4da: add esi, r8d
    rsi = t172;

    // 0x14209d4dd: mov edx, esi
    rdx = t172;

    // 0x14209d4df: and edx, ecx
    rdx = t175;

    // 0x14209d4e4: sub esi, ebx
    rsi = t176;

    // 0x14209d4e6: and ecx, esi
    rcx = t177;

    // 0x14209d4e8: shl rsi, 0x16
    rsi = t178;

    // 0x14209d4ec: or r10, rsi
    r10 = v6045;

    // 0x14209d4ef: shr r11, 0x2c
    r11 = t179;

    // 0x14209d4fa: or esi, r11d
    rsi = t180;

    // 0x14209d51d: seta al
    rax = t181;

    // 0x14209d520: add r9d, ebx
    r9 = t182;

    // 0x14209d523: neg r9d
    r9 = t183;

    // 0x14209d52f: sete cl
    rcx = t184;

    // 0x14209d532: and ecx, ebx
    rcx = t185;

    // 0x14209d534: or ecx, eax
    rcx = t186;

    // 0x14209d536: add ecx, esi
    rcx = t187;

    // 0x14209d538: add r15d, r11d
    r15 = t188;

    // 0x14209d53b: add r15d, edi
    r15 = t188;

    // 0x14209d53e: sub r15d, ecx
    r15 = t189;

    // 0x14209d54b: and rax, r10
    rax = t190;

    // 0x14209d54e: shl r15, 0x2c
    r15 = t191;

    // 0x14209d552: or rax, r15
    rax = t192;

    // 0x14209d55f: imul r9, rax
    r9 = t193;

    // 0x14209d563: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3333;

    // 0x14209d56a: sub rax, rcx
    rax = t194;

    // 0x14209d572: sub r9, rcx
    r9 = t195;

    // 0x14209d575: sub r9, rax
    r9 = v6283;

    // 0x14209d57d: add r9, rax
    r9 = v6279;

    // 0x14209d580: add rcx, r9
    rcx = v6269;

    // 0x14209d58b: add r9, rcx
    r9 = v6311;

    // 0x14209d598: mov r14, qword ptr [rbp - 0x98]
    r14 = v3879;

    // 0x14209d5a2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3817;

    // 0x14209d5a9: mov rcx, rsi
    rcx = v6350;

    // 0x14209d5bc: or r12, qword ptr [rbp - 0x100]
    r12 = v3689;

    // 0x14209d5c3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3662;

    // 0x14209d5ca: mov r15, qword ptr [rbp - 0x90]
    r15 = v5084;

    // 0x14209d5d1: or rcx, r15
    rcx = v6381;

    // 0x14209d5d4: or r12, rcx
    r12 = v6372;

    // 0x14209d5d7: imul r12, rdx
    r12 = v6364;

    // 0x14209d5ed: mov r11, rsi
    r11 = v6350;

    // 0x14209d5fa: mov rsi, rbx
    rsi = v6419;

    // 0x14209d5fd: xor rsi, rdx
    rsi = v6423;

    // 0x14209d604: mov rcx, rsi
    rcx = v6434;

    // 0x14209d60b: mov rax, rsi
    rax = v6434;

    // 0x14209d622: mov r8, rbx
    r8 = v6419;

    // 0x14209d625: xor r8, rdi
    r8 = v6470;

    // 0x14209d62c: mov rcx, r8
    rcx = v6481;

    // 0x14209d633: mov rsi, r8
    rsi = v6481;

    // 0x14209d655: mov rdi, rbx
    rdi = v6419;

    // 0x14209d658: xor rdi, rdx
    rdi = v6532;

    // 0x14209d65f: mov rcx, rdi
    rcx = v6543;

    // 0x14209d666: mov r8, rdi
    r8 = v6543;

    // 0x14209d694: or rdx, rcx
    rdx = v6574;

    // 0x14209d6a1: xor rbx, rsi
    rbx = v6615;

    // 0x14209d6a8: mov rcx, rbx
    rcx = v6624;

    // 0x14209d6af: mov rdi, rbx
    rdi = v6624;

    // 0x14209d6d2: or rax, rdx
    rax = v6608;

    // 0x14209d6d5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14209d6dc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5403;

    // 0x14209d6e4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5595;

    // 0x14209d6f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5816;

    // 0x14209d6fb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5860;

    // 0x14209d71b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3819;

    // 0x14209d722: mov rax, rdi
    rax = v6783;

    // 0x14209d725: and rax, 0xffffffffffffff00
    rax = t196;

    // 0x14209d72b: or rsi, rax
    rsi = v6787;

    // 0x14209d738: imul rcx, rsi
    rcx = t197;

    // 0x14209d73c: mov rax, rsi
    rax = v6794;

    // 0x14209d749: imul rax, rdx
    rax = t198;

    // 0x14209d74d: imul rdx, rdi
    rdx = t199;

    // 0x14209d751: add rdx, rcx
    rdx = t200;

    // 0x14209d75c: add rax, rdx
    rax = v6811;

    // 0x14209d75f: sub rcx, rdx
    rcx = v6803;

    // 0x14209d762: add r11, rcx
    r11 = v6839;

    // 0x14209d76f: imul rdx, rdi
    rdx = t201;

    // 0x14209d773: lea rsi, [rcx + rdi]
    rsi = t202;

    // 0x14209d777: add rdx, rcx
    rdx = t203;

    // 0x14209d77a: mov rcx, r11
    rcx = v6847;

    // 0x14209d77d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5651;

    // 0x14209d785: add rax, rcx
    rax = v6831;

    // 0x14209d788: sub rsi, rcx
    rsi = v6861;

    // 0x14209d78b: sub rdx, rcx
    rdx = v6863;

    // 0x14209d78e: mov rcx, rsi
    rcx = v6887;

    // 0x14209d791: mov r9, qword ptr [rbp - 0x28]
    r9 = v5051;

    // 0x14209d799: add rax, rcx
    rax = v6879;

    // 0x14209d79c: sub rdx, rcx
    rdx = v6895;

    // 0x14209d79f: sub rsi, rcx
    rsi = v6887;

    // 0x14209d7a2: mov r10, r15
    r10 = v6381;

    // 0x14209d7a9: add rax, rdx
    rax = v6911;

    // 0x14209d7ac: sub rsi, rdx
    rsi = v6927;

    // 0x14209d7af: mov r11, qword ptr [rbp - 0x48]
    r11 = v5555;

    // 0x14209d7b7: add rsi, rax
    rsi = v6941;

    // 0x14209d7c2: mov rax, qword ptr [rbp - 0x118]
    rax = v3748;

    // 0x14209d7d1: mov rsi, rdi
    rsi = v6873;

    // 0x14209d7e3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3847;

    // 0x14209d7ea: imul rax, rcx
    rax = t204;

    // 0x14209d7fb: imul rdx, rcx
    rdx = t205;

    // 0x14209d7ff: add rax, rsi
    rax = v7005;

    // 0x14209d802: sub rdx, rsi
    rdx = v7018;

    // 0x14209d80a: add rdx, rax
    rdx = v7022;

    // 0x14209d81f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3763;

    // 0x14209d826: add rax, qword ptr [rbp - 0xf8]
    rax = t206;

    // 0x14209d82d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4893;

    // 0x14209d842: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2794;

    // 0x14209d84c: sub rcx, rax
    rcx = v7098;

    // 0x14209d860: add rdx, rax
    rdx = v7083;

    // 0x14209d87a: sub rcx, rdx
    rcx = v7145;

    // 0x14209d881: sub rax, rdx
    rax = v7138;

    // 0x14209d884: sub rax, rcx
    rax = v7159;

    // 0x14209d894: add rcx, rdx
    rcx = v7128;

    // 0x14209d8a1: add rax, rcx
    rax = v7193;

    // 0x14209d8a8: add rax, rsi
    rax = v7195;

    // 0x14209d8b3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5142;

    // 0x14209d8b7: add rsi, rdi
    rsi = t207;

    // 0x14209d8d7: sub rsi, rdx
    rsi = v7228;

    // 0x14209d8da: mov rdi, rsi
    rdi = v7254;

    // 0x14209d8e7: add rsi, rdi
    rsi = t208;

    // 0x14209d8ee: sub rcx, rdx
    rcx = v7236;

    // 0x14209d8f1: sub rcx, rsi
    rcx = v7278;

    // 0x14209d8fc: add rcx, qword ptr [rbp - 0x68]
    rcx = t209;

    // 0x14209d900: sub rcx, rax
    rcx = v7306;

    // 0x14209d90d: add rdi, rcx
    rdi = t210;

    // 0x14209d918: add rsi, rdx
    rsi = v7250;

    // 0x14209d91b: add rsi, rax
    rsi = v7302;

    // 0x14209d928: add rax, rsi
    rax = v7352;

    // 0x14209d92b: add rax, rdi
    rax = v7354;

    // 0x14209d959: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4723;

    // 0x14209d980: add rcx, rdi
    rcx = v7424;

    // 0x14209d987: sub rdi, rcx
    rdi = v7420;

    // 0x14209d994: add rdx, rdi
    rdx = v7446;

    // 0x14209d99b: sub rdi, rdx
    rdi = v7438;

    // 0x14209d9a8: add rsi, rdi
    rsi = v7468;

    // 0x14209d9af: sub rdi, rsi
    rdi = v7460;

    // 0x14209d9b2: mov r9, rdi
    r9 = v7482;

    // 0x14209d9bf: add rdi, r9
    rdi = v7492;

    // 0x14209d9c6: add rax, r8
    rax = v7096;

    // 0x14209d9c9: add rax, rcx
    rax = v7506;

    // 0x14209d9cc: add rax, rdx
    rax = v7514;

    // 0x14209d9cf: add rax, rsi
    rax = v7522;

    // 0x14209d9d2: add rax, rdi
    rax = v7530;

    // 0x14209d9ec: pop rbp
    rbp = v2057;

    // 0x1423ee14a: mov rbp, rsp
    rbp = v7577;

    // 0x1423ee154: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1423ee163: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7362;

    // 0x1423ee17a: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v7383;

    // 0x1423ee1bf: mov rax, rcx
    rax = v7708;

    // 0x1423ee1ee: mov r15, r8
    r15 = v7759;

    // 0x1423ee1ff: mov r8, rcx
    r8 = v7774;

    // 0x1423ee205: mov r9, r8
    r9 = v7778;

    // 0x1423ee208: sub r9, rdi
    r9 = v7786;

    // 0x1423ee20b: lea rbx, [rdi + rdx]
    rbx = v7659;

    // 0x1423ee20f: mov rdi, r15
    rdi = v7761;

    // 0x1423ee212: or rdi, rax
    rdi = v7798;

    // 0x1423ee215: imul r9, rdi
    r9 = v7788;

    // 0x1423ee219: mov r14, qword ptr [r12]
    r14 = v6696;

    // 0x1423ee224: mov r14, qword ptr [r12 + 8]
    r14 = v6709;

    // 0x1423ee230: mov r14, qword ptr [r12 + 0x30]
    r14 = v5695;

    // 0x1423ee23c: mov r14, qword ptr [r12 + 0x48]
    r14 = v6733;

    // 0x1423ee245: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1423ee24e: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x1423ee25d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v6746;

    // 0x1423ee26c: mov r14, qword ptr [r12 + 0xf0]
    r14 = v6411;

    // 0x1423ee27b: mov r14, qword ptr [r12 + 0xf8]
    r14 = v6963;

    // 0x1423ee28a: mov r14, qword ptr [r12 + 0x100]
    r14 = v6982;

    // 0x1423ee299: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1423ee2a8: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x1423ee2b7: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x1423ee2e1: mov r14, qword ptr [r12 + 0x170]
    r14 = v7042;

    // 0x1423ee2f0: mov rax, qword ptr [r12 + 0x198]
    rax = v7207;

    // 0x1423ee318: mov r9, r15
    r9 = v7889;

    // 0x1423ee332: mov r14, r8
    r14 = v7778;

    // 0x1423ee335: sub r14, rbx
    r14 = v8086;

    // 0x1423ee338: add rbx, rdx
    rbx = v7659;

    // 0x1423ee33b: imul r14, rdi
    r14 = v8088;

    // 0x1423ee365: mov rbx, r8
    rbx = v7778;

    // 0x1423ee368: sub rbx, r14
    rbx = v8158;

    // 0x1423ee36b: add r14, rdx
    r14 = v7659;

    // 0x1423ee36e: imul rbx, rdi
    rbx = v8160;

    // 0x1423ee3a8: mov rbx, r8
    rbx = v7778;

    // 0x1423ee3ab: sub rbx, r14
    rbx = v8235;

    // 0x1423ee3ae: add r14, rdx
    r14 = v7659;

    // 0x1423ee3b1: imul rbx, rdi
    rbx = v8237;

    // 0x1423ee3db: mov rbx, r8
    rbx = v7778;

    // 0x1423ee3de: sub rbx, r14
    rbx = v8290;

    // 0x1423ee3e1: add r14, rdx
    r14 = v7659;

    // 0x1423ee3e4: imul rbx, rdi
    rbx = v8292;

    // 0x1423ee40e: mov rbx, r8
    rbx = v7778;

    // 0x1423ee411: sub rbx, r14
    rbx = v8362;

    // 0x1423ee414: add r14, rdx
    r14 = v7659;

    // 0x1423ee417: imul rbx, rdi
    rbx = v8364;

    // 0x1423ee441: mov rbx, r8
    rbx = v7778;

    // 0x1423ee444: sub rbx, r14
    rbx = v8417;

    // 0x1423ee447: add r14, rdx
    r14 = v7659;

    // 0x1423ee44a: imul rbx, rdi
    rbx = v8419;

    // 0x1423ee474: mov rbx, r8
    rbx = v7778;

    // 0x1423ee477: sub rbx, r14
    rbx = v8489;

    // 0x1423ee47a: add r14, rdx
    r14 = v7659;

    // 0x1423ee47d: imul rbx, rdi
    rbx = v8491;

    // 0x1423ee4a7: mov rbx, r8
    rbx = v7778;

    // 0x1423ee4aa: sub rbx, r14
    rbx = v8544;

    // 0x1423ee4ad: add r14, rdx
    r14 = v7659;

    // 0x1423ee4b0: imul rbx, rdi
    rbx = v8546;

    // 0x1423ee4da: mov rbx, r8
    rbx = v7778;

    // 0x1423ee4dd: sub rbx, r10
    rbx = v8616;

    // 0x1423ee4e0: add r10, rdx
    r10 = v7659;

    // 0x1423ee4e3: imul rbx, rdi
    rbx = v8618;

    // 0x1423ee50e: mov r10, r8
    r10 = v7778;

    // 0x1423ee511: sub r10, rbx
    r10 = v8671;

    // 0x1423ee514: add rbx, rdx
    rbx = v7659;

    // 0x1423ee517: imul r10, rdi
    r10 = v8673;

    // 0x1423ee547: mov rbx, r8
    rbx = v7778;

    // 0x1423ee54a: sub rbx, r10
    rbx = v8748;

    // 0x1423ee54d: add r10, rdx
    r10 = v7659;

    // 0x1423ee550: imul rbx, rdi
    rbx = v8750;

    // 0x1423ee554: mov r14, qword ptr [rbp - 0x30]
    r14 = v7967;

    // 0x1423ee57d: sub r8, rbx
    r8 = v7778;

    // 0x1423ee580: imul r8, rdi
    r8 = v8814;

    // 0x1423ee59b: mov rax, qword ptr [rbp - 0x88]
    rax = v7889;

    // 0x1423ee5a8: add rbx, rdx
    rbx = v7659;

    // 0x1423ee5c7: mov r15, r10
    r15 = v8876;

    // 0x1423ee5d7: mov rdi, r10
    rdi = v8876;

    // 0x1423ee5da: mov rax, r10
    rax = v8876;

    // 0x1423ee616: add rdx, r9
    rdx = v8974;

    // 0x1423ee61d: mov rsi, rcx
    rsi = v7774;

    // 0x1423ee623: lea r9, [rdx + r10]
    r9 = v8936;

    // 0x1423ee627: sub rsi, rdx
    rsi = v8996;

    // 0x1423ee66c: add r10, rbx
    r10 = v9068;

    // 0x1423ee691: mov rdx, rcx
    rdx = v7774;

    // 0x1423ee6bf: mov rdx, rcx
    rdx = v7774;

    // 0x1423ee6ed: mov rdx, rcx
    rdx = v7774;

    // 0x1423ee71d: mov rsi, rcx
    rsi = v7774;

    // 0x1423ee73b: mov r9, rax
    r9 = v8902;

    // 0x1423ee750: mov rsi, rcx
    rsi = v7774;

    // 0x1423ee77e: mov rdx, rcx
    rdx = v7774;

    // 0x1423ee7b3: mov rdx, rcx
    rdx = v7774;

    // 0x1423ee7f4: mov r8, rcx
    r8 = v9639;

    // 0x1423ee7f7: mov rbx, rcx
    rbx = v9639;

    // 0x1423ee7fa: xor r8, rsi
    r8 = v9641;

    // 0x1423ee801: mov rcx, r8
    rcx = v9654;

    // 0x1423ee808: mov rdi, r8
    rdi = v9654;

    // 0x1423ee81c: mov r10, rbx
    r10 = v9645;

    // 0x1423ee81f: xor r10, r9
    r10 = v9683;

    // 0x1423ee826: mov rcx, r10
    rcx = v9694;

    // 0x1423ee82d: mov rdx, r10
    rdx = v9694;

    // 0x1423ee85f: mov r8, rbx
    r8 = v9645;

    // 0x1423ee862: xor r8, rdi
    r8 = v9762;

    // 0x1423ee869: mov rcx, r8
    rcx = v9773;

    // 0x1423ee870: mov r9, r8
    r9 = v9773;

    // 0x1423ee877: shr r9, cl
    r9 = v9788;

    // 0x1423ee89b: mov r9, rbx
    r9 = v9645;

    // 0x1423ee8a5: xor r9, rdi
    r9 = v9829;

    // 0x1423ee8ac: mov rcx, r9
    rcx = v9851;

    // 0x1423ee8b3: mov r10, r9
    r10 = v9851;

    // 0x1423ee8e7: mov r9, rbx
    r9 = v9645;

    // 0x1423ee8ea: xor r9, r8
    r9 = v9923;

    // 0x1423ee8f1: mov rcx, r9
    rcx = v9934;

    // 0x1423ee8f8: mov r10, r9
    r10 = v9934;

    // 0x1423ee931: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7612;

    // 0x1423ee935: mov rdi, rbx
    rdi = v10008;

    // 0x1423ee93f: mov rcx, rdi
    rcx = v10019;

    // 0x1423ee946: mov rdx, rdi
    rdx = v10019;

    // 0x1423ee94d: shr rdx, cl
    rdx = v10034;

    // 0x1423ee95d: mov r8, rbx
    r8 = v10008;

    // 0x1423ee967: mov rcx, r8
    rcx = v10066;

    // 0x1423ee96e: mov r9, r8
    r9 = v10066;

    // 0x1423ee994: mov rsi, rax
    rsi = v10002;

    // 0x1423ee99a: mov r8, rsi
    r8 = v10143;

    // 0x1423ee9ae: sub r15, rax
    r15 = v10164;

    // 0x1423ee9d7: mov r9, rbx
    r9 = v10008;

    // 0x1423ee9e1: mov rcx, r9
    rcx = v10216;

    // 0x1423ee9e8: mov r10, r9
    r10 = v10216;

    // 0x1423eea1e: mov rax, rbx
    rax = v10008;

    // 0x1423eea28: mov rcx, rax
    rcx = v10306;

    // 0x1423eea2f: mov r9, rax
    r9 = v10306;

    // 0x1423eea6a: mov r11, rax
    r11 = v10400;

    // 0x1423eea7b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7863;

    // 0x1423eea7f: mov rdi, rdx
    rdi = v10422;

    // 0x1423eea82: xor rdi, rax
    rdi = t211;

    // 0x1423eea85: imul rdi, rax
    rdi = t212;

    // 0x1423eea89: mov rcx, rdi
    rcx = v10433;

    // 0x1423eea8c: shr rcx, 0x3c
    rcx = t213;

    // 0x1423eea90: mov rsi, rdi
    rsi = v10433;

    // 0x1423eea93: shr rsi, 0x20
    rsi = t214;

    // 0x1423eea97: shr rsi, cl
    rsi = t215;

    // 0x1423eeaa4: mov r10, rdx
    r10 = v10422;

    // 0x1423eeaa7: mov rbx, rdx
    rbx = v10422;

    // 0x1423eeaaa: xor r10, r9
    r10 = t216;

    // 0x1423eeaad: imul r10, r9
    r10 = t217;

    // 0x1423eeab1: mov rcx, r10
    rcx = v10475;

    // 0x1423eeab4: shr rcx, 0x3c
    rcx = t218;

    // 0x1423eeab8: mov rdx, r10
    rdx = v10475;

    // 0x1423eeabb: shr rdx, 0x20
    rdx = t219;

    // 0x1423eeabf: shr rdx, cl
    rdx = t220;

    // 0x1423eeac2: xor rsi, rdi
    rsi = t221;

    // 0x1423eeac5: imul rsi, rax
    rsi = t222;

    // 0x1423eeac9: xor rdx, r10
    rdx = t223;

    // 0x1423eeacc: imul rdx, r9
    rdx = t224;

    // 0x1423eead7: mov rax, r8
    rax = v10151;

    // 0x1423eeada: sub rax, r15
    rax = v10537;

    // 0x1423eeaeb: add r14, rax
    r14 = v10558;

    // 0x1423eeaf2: mov r8, qword ptr [rbp - 0x50]
    r8 = v7708;

    // 0x1423eeaf9: mov r9, r13
    r9 = v7648;

    // 0x1423eeaff: sub rax, r14
    rax = v10539;

    // 0x1423eeb13: add rdi, rax
    rdi = v10606;

    // 0x1423eeb1e: xor rsi, rdx
    rsi = t225;

    // 0x1423eeb2e: sete r13b
    r13 = t226;

    // 0x1423eeb40: mov rdi, rbx
    rdi = v10466;

    // 0x1423eeb43: mov r11, rbx
    r11 = v10466;

    // 0x1423eeb46: xor rdi, rsi
    rdi = t227;

    // 0x1423eeb49: imul rdi, rsi
    rdi = t228;

    // 0x1423eeb4d: mov rcx, rdi
    rcx = v10667;

    // 0x1423eeb50: shr rcx, 0x3c
    rcx = t229;

    // 0x1423eeb54: mov r10, rdi
    r10 = v10667;

    // 0x1423eeb57: shr r10, 0x20
    r10 = t230;

    // 0x1423eeb5b: shr r10, cl
    r10 = t231;

    // 0x1423eeb5e: xor r10, rdi
    r10 = t232;

    // 0x1423eeb61: imul r10, rsi
    r10 = t233;

    // 0x1423eeb65: xor r10, rdx
    r10 = t234;

    // 0x1423eeb75: sete bl
    rbx = t235;

    // 0x1423eeb85: mov rdi, r11
    rdi = v10658;

    // 0x1423eeb88: xor rdi, rsi
    rdi = t236;

    // 0x1423eeb8b: imul rdi, rsi
    rdi = t237;

    // 0x1423eeb8f: mov rcx, rdi
    rcx = v10741;

    // 0x1423eeb92: shr rcx, 0x3c
    rcx = t238;

    // 0x1423eeb96: mov r10, rdi
    r10 = v10741;

    // 0x1423eeb99: shr r10, 0x20
    r10 = t239;

    // 0x1423eeb9d: shr r10, cl
    r10 = t240;

    // 0x1423eeba0: xor r10, rdi
    r10 = t241;

    // 0x1423eeba3: imul r10, rsi
    r10 = t242;

    // 0x1423eeba7: xor r10, rdx
    r10 = t243;

    // 0x1423eebb7: sete r10b
    r10 = t244;

    // 0x1423eebc9: mov rdi, r11
    rdi = v10658;

    // 0x1423eebcc: xor rdi, rsi
    rdi = t245;

    // 0x1423eebcf: imul rdi, rsi
    rdi = t246;

    // 0x1423eebd3: mov rcx, rdi
    rcx = v10815;

    // 0x1423eebd6: shr rcx, 0x3c
    rcx = t247;

    // 0x1423eebda: mov r12, rdi
    r12 = v10815;

    // 0x1423eebdd: shr r12, 0x20
    r12 = t248;

    // 0x1423eebe1: shr r12, cl
    r12 = t249;

    // 0x1423eebe4: xor r12, rdi
    r12 = t250;

    // 0x1423eebe7: imul r12, rsi
    r12 = t251;

    // 0x1423eebeb: xor r12, rdx
    r12 = t252;

    // 0x1423eebee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10539;

    // 0x1423eebf2: add rcx, r12
    rcx = v10855;

    // 0x1423eebf5: sub rcx, r14
    rcx = v10864;

    // 0x1423eebf8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10616;

    // 0x1423eebfc: sub rcx, rsi
    rcx = v10872;

    // 0x1423eec09: add r11, rcx
    r11 = t253;

    // 0x1423eec0c: and bl, r13b
    rbx = t254;

    // 0x1423eec0f: and bl, r10b
    rbx = t255;

    // 0x1423eec12: movzx ecx, bl
    rcx = t256;

    // 0x1423eec2f: mov rbx, r9
    rbx = v10576;

    // 0x1423eec47: sub rax, rcx
    rax = v10585;

    // 0x1423eec54: add r9, rax
    r9 = v10995;

    // 0x1423eec61: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8019;

    // 0x1423eec68: mov rax, rdi
    rax = v11007;

    // 0x1423eec72: mov rcx, rax
    rcx = v11018;

    // 0x1423eec79: mov rsi, rax
    rsi = v11018;

    // 0x1423eec90: mov rdx, rdi
    rdx = v11007;

    // 0x1423eec9a: mov rcx, rdx
    rcx = v11065;

    // 0x1423eeca1: mov rax, rdx
    rax = v11065;

    // 0x1423eece2: mov r8, rdx
    r8 = v11166;

    // 0x1423eecf6: mov rdx, rdi
    rdx = v11007;

    // 0x1423eecf9: mov r10, rdi
    r10 = v11007;

    // 0x1423eed03: mov rcx, rdx
    rcx = v11194;

    // 0x1423eed0a: mov rdi, rdx
    rdi = v11194;

    // 0x1423eed3b: mov rdx, r10
    rdx = v11185;

    // 0x1423eed45: mov rcx, rdx
    rcx = v11268;

    // 0x1423eed4c: mov rdi, rdx
    rdi = v11268;

    // 0x1423eed89: mov rdi, r10
    rdi = v11185;

    // 0x1423eed93: mov rcx, rdi
    rcx = v11370;

    // 0x1423eed9a: mov r10, rdi
    r10 = v11370;

    // 0x1423eeda1: shr r10, cl
    r10 = v11385;

    // 0x1423eedae: add r10, qword ptr [rbp - 0x10]
    r10 = v11410;

    // 0x1423eedb2: sub r10, r14
    r10 = v11417;

    // 0x1423eedb5: sub r10, qword ptr [rbp - 0x28]
    r10 = v11425;

    // 0x1423eedb9: sub r10, r11
    r10 = v11433;

    // 0x1423eedbc: sub r10, r9
    r10 = v11441;

    // 0x1423eedcc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7811;

    // 0x1423eedd3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10002;

    // 0x1423eedda: add rdx, rsi
    rdx = v11467;

    // 0x1423eeddd: add r15, rdx
    r15 = v11471;

    // 0x1423eede0: add r15, r14
    r15 = v11479;

    // 0x1423eede3: add r15, qword ptr [rbp - 0xc0]
    r15 = v11487;

    // 0x1423eedea: add r15, r9
    r15 = v11495;

    // 0x1423eee03: mov r10, rax
    r10 = v11523;

    // 0x1423eee06: add rdx, rcx
    rdx = v11513;

    // 0x1423eee1b: mov r8, qword ptr [rbp - 0x130]
    r8 = v7824;

    // 0x1423eee22: imul rdi, r8
    rdi = t257;

    // 0x1423eee26: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10112;

    // 0x1423eee2a: mov rcx, rbx
    rcx = v11565;

    // 0x1423eee3b: mov rax, rcx
    rax = v11569;

    // 0x1423eee42: add rax, rdi
    rax = v11561;

    // 0x1423eee4d: imul rsi, r8
    rsi = t258;

    // 0x1423eee51: mov r9, qword ptr [rbp - 0x88]
    r9 = v7889;

    // 0x1423eee58: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8714;

    // 0x1423eee5f: add rdi, rsi
    rdi = t259;

    // 0x1423eee6c: add rdi, rsi
    rdi = t260;

    // 0x1423eee6f: mov r15, r10
    r15 = v11534;

    // 0x1423eee72: or r15, qword ptr [rbp - 0xb8]
    r15 = v11125;

    // 0x1423eee79: mov rsi, r8
    rsi = v11559;

    // 0x1423eee7c: imul rsi, r11
    rsi = t261;

    // 0x1423eee80: add rdi, rcx
    rdi = v11621;

    // 0x1423eee83: add rsi, rcx
    rsi = v11640;

    // 0x1423eee86: mov r14, qword ptr [rbp - 0x70]
    r14 = v10400;

    // 0x1423eee8e: add rax, rdi
    rax = v11581;

    // 0x1423eee91: sub rsi, rdi
    rsi = v11652;

    // 0x1423eee94: mov r10, qword ptr [rbp - 0x68]
    r10 = v10593;

    // 0x1423eee98: mov rcx, r10
    rcx = v11682;

    // 0x1423eee9b: mov r11, qword ptr [rbp - 0x18]
    r11 = v10918;

    // 0x1423eee9f: or rcx, r11
    rcx = v11686;

    // 0x1423eeea2: or rcx, r15
    rcx = v11631;

    // 0x1423eeead: add rsi, rax
    rsi = v11666;

    // 0x1423eeeb0: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6694;

    // 0x1423eeecd: mov r8, qword ptr [rbp - 0x140]
    r8 = v7837;

    // 0x1423eeed4: imul rsi, r8
    rsi = t262;

    // 0x1423eeed8: mov rcx, rbx
    rcx = v11565;

    // 0x1423eeee9: mov rax, rcx
    rax = v11761;

    // 0x1423eeef0: add rax, rsi
    rax = v11755;

    // 0x1423eeefb: imul rdx, r8
    rdx = t263;

    // 0x1423eeeff: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8036;

    // 0x1423eef09: add rsi, rdx
    rsi = t264;

    // 0x1423eef16: add rsi, rdx
    rsi = t265;

    // 0x1423eef19: mov rdx, r8
    rdx = v11753;

    // 0x1423eef1c: imul rdx, rdi
    rdx = t266;

    // 0x1423eef20: add rsi, rcx
    rsi = v11811;

    // 0x1423eef23: add rdx, rcx
    rdx = v11821;

    // 0x1423eef26: mov rdi, r14
    rdi = v11660;

    // 0x1423eef2d: add rax, rsi
    rax = v11773;

    // 0x1423eef30: sub rdx, rsi
    rdx = v11833;

    // 0x1423eef33: mov r14, qword ptr [rbp - 0x10]
    r14 = v11695;

    // 0x1423eef3b: add rdx, rax
    rdx = v11847;

    // 0x1423eef42: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7850;

    // 0x1423eef46: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9428;

    // 0x1423eef4d: sub rcx, rdx
    rcx = v11888;

    // 0x1423eef50: mov rsi, rbx
    rsi = v11565;

    // 0x1423eef53: mov rax, rbx
    rax = v11565;

    // 0x1423eef56: or rax, r10
    rax = v11682;

    // 0x1423eef5d: or rax, r11
    rax = v11686;

    // 0x1423eef60: or rax, r15
    rax = v11631;

    // 0x1423eef67: or rax, rdi
    rax = v11841;

    // 0x1423eef6e: add rcx, rdx
    rcx = v11890;

    // 0x1423eef75: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7863;

    // 0x1423eef79: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9575;

    // 0x1423eef80: sub rcx, rdx
    rcx = v11977;

    // 0x1423eef87: add rcx, rdx
    rcx = v11979;

    // 0x1423eef8e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7876;

    // 0x1423eef95: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9356;

    // 0x1423eef9c: sub rcx, rdx
    rcx = v12012;

    // 0x1423eefa3: add rcx, rdx
    rcx = v12014;

    // 0x1423eefbf: add rcx, qword ptr [rbp - 0xf8]
    rcx = v9373;

    // 0x1423eefe8: mov r8, qword ptr [rbp - 0x150]
    r8 = v7915;

    // 0x1423eefef: imul ecx, r8d, 0x13b4ebb1
    rcx = t267;

    // 0x1423eeff6: mov r9, qword ptr [rbp - 0x158]
    r9 = v7902;

    // 0x1423eeffd: sub r9, rcx
    r9 = t268;

    // 0x1423ef000: mov rdx, rsi
    rdx = v11900;

    // 0x1423ef007: mov rsi, rbx
    rsi = v12087;

    // 0x1423ef00a: sub rsi, rcx
    rsi = t269;

    // 0x1423ef00d: add rcx, rdx
    rcx = v12098;

    // 0x1423ef010: sub rsi, rdx
    rsi = v12120;

    // 0x1423ef013: sub r9, rdx
    r9 = v12104;

    // 0x1423ef01a: add rcx, rsi
    rcx = v12128;

    // 0x1423ef01d: sub r9, rsi
    r9 = v12144;

    // 0x1423ef024: add r9, rcx
    r9 = v12156;

    // 0x1423ef02e: mov rcx, r8
    rcx = v12095;

    // 0x1423ef031: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9496;

    // 0x1423ef038: sub rcx, rdx
    rcx = v12195;

    // 0x1423ef03f: add rcx, rdx
    rcx = v12197;

    // 0x1423ef057: mov rsi, r10
    rsi = v11682;

    // 0x1423ef05a: or rsi, qword ptr [rbp - 0xa0]
    rsi = v7759;

    // 0x1423ef06b: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10369;

    // 0x1423ef07d: or rsi, rdx
    rsi = v12259;

    // 0x1423ef080: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7928;

    // 0x1423ef087: xor rbx, rdx
    rbx = t270;

    // 0x1423ef08a: sub rdx, rbx
    rdx = t271;

    // 0x1423ef08d: or rsi, qword ptr [rbp - 0x18]
    rsi = v12290;

    // 0x1423ef091: imul rsi, rdx
    rsi = v12306;

    // 0x1423ef095: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8019;

    // 0x1423ef09c: sub rdx, rbx
    rdx = t272;

    // 0x1423ef09f: sub rdx, rsi
    rdx = t273;

    // 0x1423ef0a2: add rsi, rbx
    rsi = t274;

    // 0x1423ef0a9: add rdx, rsi
    rdx = v12343;

    // 0x1423ef0b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v7941;

    // 0x1423ef0ba: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9218;

    // 0x1423ef0c1: sub rdx, rsi
    rdx = v12374;

    // 0x1423ef0c8: add rdx, rsi
    rdx = v12376;

    // 0x1423ef0d2: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7954;

    // 0x1423ef0d9: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9150;

    // 0x1423ef0e0: sub rdx, rsi
    rdx = v12409;

    // 0x1423ef0e7: add rdx, rsi
    rdx = v12411;

    // 0x1423ef0f1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7967;

    // 0x1423ef0f5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9286;

    // 0x1423ef0fc: sub rsi, rdx
    rsi = v12444;

    // 0x1423ef103: add rsi, rdx
    rsi = v12446;

    // 0x1423ef114: mov r9, qword ptr [rbp - 0x178]
    r9 = v7993;

    // 0x1423ef123: mov r8, qword ptr [rbp - 0x180]
    r8 = v7980;

    // 0x1423ef135: mov rdi, r11
    rdi = v12270;

    // 0x1423ef142: mov rax, qword ptr [rbp - 0x48]
    rax = v10576;

    // 0x1423ef153: mov r11, qword ptr [rbp - 0xd0]
    r11 = v11166;

    // 0x1423ef15d: mov dl, byte ptr [rbp - 3]
    rdx = t275;

    // 0x1423ef160: and dl, byte ptr [rbp - 2]
    rdx = t276;

    // 0x1423ef163: and dl, byte ptr [rbp - 4]
    rdx = t277;

    // 0x1423ef166: mov r10d, edx
    r10 = t278;

    // 0x1423ef16b: mov rax, qword ptr [rbp - 0x50]
    rax = v7708;

    // 0x1423ef171: movzx r10d, r10b
    r10 = t279;

    // 0x1423ef184: or rcx, rdx
    rcx = v12615;

    // 0x1423ef187: or rcx, rsi
    rcx = v12622;

    // 0x1423ef18a: or rcx, rdi
    rcx = v12629;

    // 0x1423ef18d: or rcx, r10
    rcx = v12636;

    // 0x1423ef190: or rcx, r11
    rcx = v12643;

    // 0x1423ef193: mov rax, rcx
    rax = v12650;

    // 0x1423ef196: imul rcx, r8
    rcx = v12497;

    // 0x1423ef19a: mul r9
    rax = v12485;

    // 0x1423ef19d: add rcx, rdx
    rcx = v12659;

    // 0x1423ef1a6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12460;

    // 0x1423ef1cd: mov r11, qword ptr [rbp - 0x188]
    r11 = v8006;

    // 0x1423ef1d4: imul rdx, r11
    rdx = t280;

    // 0x1423ef1d8: mov r15, qword ptr [rbp - 0x78]
    r15 = v10112;

    // 0x1423ef1dc: mov rsi, r15
    rsi = v12737;

    // 0x1423ef1ed: mov rax, rsi
    rax = v12741;

    // 0x1423ef1f4: add rax, rdx
    rax = v12733;

    // 0x1423ef1fb: imul rdx, r11
    rdx = t281;

    // 0x1423ef1ff: add rdx, rbx
    rdx = t282;

    // 0x1423ef206: imul r11, r10
    r11 = t283;

    // 0x1423ef20a: add rdx, rsi
    rdx = v12767;

    // 0x1423ef20d: add r11, rsi
    r11 = v12779;

    // 0x1423ef210: mov r10, qword ptr [rbp - 0x70]
    r10 = v10400;

    // 0x1423ef218: add rax, rdx
    rax = v12753;

    // 0x1423ef21b: sub r11, rdx
    r11 = v12791;

    // 0x1423ef223: add r11, rax
    r11 = v12805;

    // 0x1423ef237: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9645;

    // 0x1423ef23e: sub rax, rcx
    rax = v12844;

    // 0x1423ef241: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11904;

    // 0x1423ef249: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7599;

    // 0x1423ef250: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7811;

    // 0x1423ef25a: add r12, rsi
    r12 = t284;

    // 0x1423ef25d: sub r12, rcx
    r12 = v12874;

    // 0x1423ef260: add rcx, rax
    rcx = v12858;

    // 0x1423ef263: sub r12, rax
    r12 = v12882;

    // 0x1423ef270: add rax, r12
    rax = t285;

    // 0x1423ef273: mov r8, qword ptr [rbp - 0x18]
    r8 = v10918;

    // 0x1423ef27b: add rax, rcx
    rax = v12890;

    // 0x1423ef2b1: add rdx, rcx
    rdx = v12962;

    // 0x1423ef2bb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10143;

    // 0x1423ef2d6: add rsi, qword ptr [rbp - 0x90]
    rsi = v12866;

    // 0x1423ef2ea: add rcx, rax
    rcx = v13027;

    // 0x1423ef2fe: mov rax, r15
    rax = v12737;

    // 0x1423ef316: add rcx, rdi
    rcx = v13070;

    // 0x1423ef32b: sub rdi, rcx
    rdi = v13055;

    // 0x1423ef32e: add rdx, rdi
    rdx = v13084;

    // 0x1423ef336: sub rdi, rdx
    rdi = v13090;

    // 0x1423ef343: add rsi, rdi
    rsi = v13118;

    // 0x1423ef34a: sub rdi, rsi
    rdi = v13110;

    // 0x1423ef34d: mov r8, rdi
    r8 = v13132;

    // 0x1423ef35a: add rdi, r8
    rdi = v13142;

    // 0x1423ef362: add rax, r9
    rax = v12862;

    // 0x1423ef365: add rax, rcx
    rax = v13156;

    // 0x1423ef368: add rax, rdx
    rax = v13164;

    // 0x1423ef36b: add rax, rsi
    rax = v13172;

    // 0x1423ef36e: add rax, rdi
    rax = v13180;

    // 0x1423ef382: mov r12, r13
    r12 = v11725;

    // 0x1423ef38c: pop rbp
    rbp = v7572;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12974;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13035;

    // 0x14038d65a: mov rsp, r12
    rsp = v13214;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;
    zmm0 = t291;

    // 0x14038d691: mov r12, rsp
    r12 = v14032;

    // 0x1423ee14a: mov rbp, rsp
    rbp = v14137;

    // 0x1423ee163: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14083;

    // 0x1423ee17a: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v14098;

    // 0x1423ee1bf: mov rax, rcx
    rax = v14268;

    // 0x1423ee1ee: mov r15, r8
    r15 = v14319;

    // 0x1423ee1ff: mov r8, rcx
    r8 = v14334;

    // 0x1423ee205: mov r9, r8
    r9 = v14338;

    // 0x1423ee208: sub r9, rdi
    r9 = v14346;

    // 0x1423ee20b: lea rbx, [rdi + rdx]
    rbx = v14219;

    // 0x1423ee20f: mov rdi, r15
    rdi = v14321;

    // 0x1423ee212: or rdi, rax
    rdi = v14270;

    // 0x1423ee215: imul r9, rdi
    r9 = v14348;

    // 0x1423ee219: mov r14, qword ptr [r12]
    r14 = v14064;

    // 0x1423ee224: mov r14, qword ptr [r12 + 8]
    r14 = v11717;

    // 0x1423ee230: mov r14, qword ptr [r12 + 0x30]
    r14 = v11869;

    // 0x1423ee26c: mov r14, qword ptr [r12 + 0xf0]
    r14 = t292;

    // 0x1423ee28a: mov r14, qword ptr [r12 + 0x100]
    r14 = v12355;

    // 0x1423ee2e1: mov r14, qword ptr [r12 + 0x170]
    r14 = v12825;

    // 0x1423ee318: mov r9, r15
    r9 = v14449;

    // 0x1423ee332: mov r14, r8
    r14 = v14338;

    // 0x1423ee335: sub r14, rbx
    r14 = v14646;

    // 0x1423ee338: add rbx, rdx
    rbx = v14219;

    // 0x1423ee33b: imul r14, rdi
    r14 = v14648;

    // 0x1423ee365: mov rbx, r8
    rbx = v14338;

    // 0x1423ee368: sub rbx, r14
    rbx = v14718;

    // 0x1423ee36b: add r14, rdx
    r14 = v14219;

    // 0x1423ee36e: imul rbx, rdi
    rbx = v14720;

    // 0x1423ee3a8: mov rbx, r8
    rbx = v14338;

    // 0x1423ee3ab: sub rbx, r14
    rbx = v14795;

    // 0x1423ee3ae: add r14, rdx
    r14 = v14219;

    // 0x1423ee3b1: imul rbx, rdi
    rbx = v14797;

    // 0x1423ee3db: mov rbx, r8
    rbx = v14338;

    // 0x1423ee3de: sub rbx, r14
    rbx = v14850;

    // 0x1423ee3e1: add r14, rdx
    r14 = v14219;

    // 0x1423ee3e4: imul rbx, rdi
    rbx = v14852;

    // 0x1423ee40e: mov rbx, r8
    rbx = v14338;

    // 0x1423ee411: sub rbx, r14
    rbx = v14922;

    // 0x1423ee414: add r14, rdx
    r14 = v14219;

    // 0x1423ee417: imul rbx, rdi
    rbx = v14924;

    // 0x1423ee441: mov rbx, r8
    rbx = v14338;

    // 0x1423ee444: sub rbx, r14
    rbx = v14977;

    // 0x1423ee447: add r14, rdx
    r14 = v14219;

    // 0x1423ee44a: imul rbx, rdi
    rbx = v14979;

    // 0x1423ee474: mov rbx, r8
    rbx = v14338;

    // 0x1423ee477: sub rbx, r14
    rbx = v15049;

    // 0x1423ee47a: add r14, rdx
    r14 = v14219;

    // 0x1423ee47d: imul rbx, rdi
    rbx = v15051;

    // 0x1423ee4a7: mov rbx, r8
    rbx = v14338;

    // 0x1423ee4aa: sub rbx, r14
    rbx = v15104;

    // 0x1423ee4ad: add r14, rdx
    r14 = v14219;

    // 0x1423ee4b0: imul rbx, rdi
    rbx = v15106;

    // 0x1423ee4da: mov rbx, r8
    rbx = v14338;

    // 0x1423ee4dd: sub rbx, r10
    rbx = v15176;

    // 0x1423ee4e0: add r10, rdx
    r10 = v14219;

    // 0x1423ee4e3: imul rbx, rdi
    rbx = v15178;

    // 0x1423ee50e: mov r10, r8
    r10 = v14338;

    // 0x1423ee511: sub r10, rbx
    r10 = v15231;

    // 0x1423ee514: add rbx, rdx
    rbx = v14219;

    // 0x1423ee517: imul r10, rdi
    r10 = v15233;

    // 0x1423ee547: mov rbx, r8
    rbx = v14338;

    // 0x1423ee54a: sub rbx, r10
    rbx = v15308;

    // 0x1423ee54d: add r10, rdx
    r10 = v14219;

    // 0x1423ee550: imul rbx, rdi
    rbx = v15310;

    // 0x1423ee554: mov r14, qword ptr [rbp - 0x30]
    r14 = v14527;

    // 0x1423ee57d: sub r8, rbx
    r8 = v14338;

    // 0x1423ee580: imul r8, rdi
    r8 = v15374;

    // 0x1423ee59b: mov rax, qword ptr [rbp - 0x88]
    rax = v14449;

    // 0x1423ee5a8: add rbx, rdx
    rbx = v14219;

    // 0x1423ee5c7: mov r15, r10
    r15 = v15436;

    // 0x1423ee5d7: mov rdi, r10
    rdi = v15436;

    // 0x1423ee5da: mov rax, r10
    rax = v15436;

    // 0x1423ee616: add rdx, r9
    rdx = v15534;

    // 0x1423ee619: imul rdx, r11
    rdx = v15542;

    // 0x1423ee61d: mov rsi, rcx
    rsi = v14334;

    // 0x1423ee668: imul rbx, r11
    rbx = v15610;

    // 0x1423ee66f: imul rsi, qword ptr [rbp - 0x50]
    rsi = v15566;

    // 0x1423ee691: mov rdx, rcx
    rdx = v14334;

    // 0x1423ee697: imul rdx, r11
    rdx = v15698;

    // 0x1423ee69b: mov rdx, qword ptr [rdx + rsi]
    rdx = v15632;

    // 0x1423ee6bf: mov rdx, rcx
    rdx = v14334;

    // 0x1423ee6c5: imul rdx, r11
    rdx = v15766;

    // 0x1423ee6c9: mov rdx, qword ptr [rdx + rsi]
    rdx = v15632;

    // 0x1423ee6ed: mov rdx, rcx
    rdx = v14334;

    // 0x1423ee6f3: imul rdx, r11
    rdx = v15834;

    // 0x1423ee6f7: mov rdx, qword ptr [rdx + rsi]
    rdx = v15632;

    // 0x1423ee71d: mov rsi, rcx
    rsi = v14334;

    // 0x1423ee723: imul rsi, r11
    rsi = v15904;

    // 0x1423ee727: mov rdx, qword ptr [rsi + rdx]
    rdx = v15632;

    // 0x1423ee73b: mov r9, rax
    r9 = v15462;

    // 0x1423ee750: mov rsi, rcx
    rsi = v14334;

    // 0x1423ee756: imul rsi, r11
    rsi = v15976;

    // 0x1423ee75a: mov rax, qword ptr [rsi + rdx]
    rax = v15632;

    // 0x1423ee77e: mov rdx, rcx
    rdx = v14334;

    // 0x1423ee784: imul rdx, r11
    rdx = v16044;

    // 0x1423ee788: mov rax, qword ptr [rdx + rsi]
    rax = v15632;

    // 0x1423ee7b3: mov rdx, rcx
    rdx = v14334;

    // 0x1423ee7b9: imul rdx, r11
    rdx = v16123;

    // 0x1423ee7bd: mov rax, qword ptr [rdx + rsi]
    rax = v15632;

    // 0x1423ee7e2: imul rcx, r11
    rcx = v16187;

    // 0x1423ee7e6: mov rcx, qword ptr [rcx + rdi]
    rcx = v15632;

    // 0x1423ee7f4: mov r8, rcx
    r8 = v16199;

    // 0x1423ee7f7: mov rbx, rcx
    rbx = v16199;

    // 0x1423ee801: mov rcx, r8
    rcx = v16214;

    // 0x1423ee808: mov rdi, r8
    rdi = v16214;

    // 0x1423ee81c: mov r10, rbx
    r10 = v16205;

    // 0x1423ee826: mov rcx, r10
    rcx = v16254;

    // 0x1423ee82d: mov rdx, r10
    rdx = v16254;

    // 0x1423ee85f: mov r8, rbx
    r8 = v16205;

    // 0x1423ee869: mov rcx, r8
    rcx = v16333;

    // 0x1423ee870: mov r9, r8
    r9 = v16333;

    // 0x1423ee89b: mov r9, rbx
    r9 = v16205;

    // 0x1423ee8ac: mov rcx, r9
    rcx = v16411;

    // 0x1423ee8b3: mov r10, r9
    r10 = v16411;

    // 0x1423ee8e7: mov r9, rbx
    r9 = v16205;

    // 0x1423ee8f1: mov rcx, r9
    rcx = v16494;

    // 0x1423ee8f8: mov r10, r9
    r10 = v16494;

    // 0x1423ee931: mov rbx, qword ptr [rbp - 0x18]
    rbx = v14172;

    // 0x1423ee935: mov rdi, rbx
    rdi = v16568;

    // 0x1423ee93f: mov rcx, rdi
    rcx = v16579;

    // 0x1423ee946: mov rdx, rdi
    rdx = v16579;

    // 0x1423ee95d: mov r8, rbx
    r8 = v16568;

    // 0x1423ee967: mov rcx, r8
    rcx = v16626;

    // 0x1423ee96e: mov r9, r8
    r9 = v16626;

    // 0x1423ee994: mov rsi, rax
    rsi = v16562;

    // 0x1423ee99a: mov r8, rsi
    r8 = v16703;

    // 0x1423ee9ae: sub r15, rax
    r15 = v16724;

    // 0x1423ee9b1: imul r15, rcx
    r15 = v16726;

    // 0x1423ee9d7: mov r9, rbx
    r9 = v16568;

    // 0x1423ee9e1: mov rcx, r9
    rcx = v16776;

    // 0x1423ee9e8: mov r10, r9
    r10 = v16776;

    // 0x1423eea1e: mov rax, rbx
    rax = v16568;

    // 0x1423eea28: mov rcx, rax
    rcx = v16866;

    // 0x1423eea2f: mov r9, rax
    r9 = v16866;

    // 0x1423eea6a: mov r11, rax
    r11 = v16960;

    // 0x1423eea7b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14423;

    // 0x1423eea7f: mov rdi, rdx
    rdi = v16982;

    // 0x1423eea82: xor rdi, rax
    rdi = v16980;

    // 0x1423eea89: mov rcx, rdi
    rcx = v16993;

    // 0x1423eea90: mov rsi, rdi
    rsi = v16993;

    // 0x1423eea97: shr rsi, cl
    rsi = v17008;

    // 0x1423eeaa4: mov r10, rdx
    r10 = v16982;

    // 0x1423eeaa7: mov rbx, rdx
    rbx = v16982;

    // 0x1423eeaaa: xor r10, r9
    r10 = v17022;

    // 0x1423eeab1: mov rcx, r10
    rcx = v17035;

    // 0x1423eeab8: mov rdx, r10
    rdx = v17035;

    // 0x1423eead7: mov rax, r8
    rax = v16711;

    // 0x1423eeaf2: mov r8, qword ptr [rbp - 0x50]
    r8 = v14268;

    // 0x1423eeaf9: mov r9, r13
    r9 = v14208;

    // 0x1423eeaff: sub rax, r14
    rax = v17099;

    // 0x1423eeb40: mov rdi, rbx
    rdi = v17026;

    // 0x1423eeb43: mov r11, rbx
    r11 = v17026;

    // 0x1423eeb46: xor rdi, rsi
    rdi = v17214;

    // 0x1423eeb4d: mov rcx, rdi
    rcx = v17227;

    // 0x1423eeb54: mov r10, rdi
    r10 = v17227;

    // 0x1423eeb85: mov rdi, r11
    rdi = v17218;

    // 0x1423eeb88: xor rdi, rsi
    rdi = v17290;

    // 0x1423eeb8f: mov rcx, rdi
    rcx = v17301;

    // 0x1423eeb96: mov r10, rdi
    r10 = v17301;

    // 0x1423eebc9: mov rdi, r11
    rdi = v17218;

    // 0x1423eebcc: xor rdi, rsi
    rdi = v17364;

    // 0x1423eebd3: mov rcx, rdi
    rcx = v17375;

    // 0x1423eebda: mov r12, rdi
    r12 = v17375;

    // 0x1423eebee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17099;

    // 0x1423eebf5: sub rcx, r14
    rcx = v17424;

    // 0x1423eebf8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17176;

    // 0x1423eebfc: sub rcx, rsi
    rcx = v17432;

    // 0x1423eec2f: mov rbx, r9
    rbx = v17136;

    // 0x1423eec47: sub rax, rcx
    rax = v17145;

    // 0x1423eec61: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14579;

    // 0x1423eec68: mov rax, rdi
    rax = v17565;

    // 0x1423eec6b: xor rax, r10
    rax = v17563;

    // 0x1423eec72: mov rcx, rax
    rcx = v17576;

    // 0x1423eec79: mov rsi, rax
    rsi = v17576;

    // 0x1423eec90: mov rdx, rdi
    rdx = v17565;

    // 0x1423eec93: xor rdx, r8
    rdx = v17612;

    // 0x1423eec9a: mov rcx, rdx
    rcx = v17623;

    // 0x1423eeca1: mov rax, rdx
    rax = v17623;

    // 0x1423eecc9: imul r9, rcx
    r9 = v17555;

    // 0x1423eece2: mov r8, rdx
    r8 = v17724;

    // 0x1423eecf6: mov rdx, rdi
    rdx = v17565;

    // 0x1423eecf9: mov r10, rdi
    r10 = v17565;

    // 0x1423eecfc: xor rdx, rax
    rdx = v17739;

    // 0x1423eed03: mov rcx, rdx
    rcx = v17752;

    // 0x1423eed0a: mov rdi, rdx
    rdi = v17752;

    // 0x1423eed11: shr rdi, cl
    rdi = v17767;

    // 0x1423eed3b: mov rdx, r10
    rdx = v17743;

    // 0x1423eed3e: xor rdx, rax
    rdx = v17815;

    // 0x1423eed45: mov rcx, rdx
    rcx = v17826;

    // 0x1423eed4c: mov rdi, rdx
    rdi = v17826;

    // 0x1423eed89: mov rdi, r10
    rdi = v17743;

    // 0x1423eed8c: xor rdi, rdx
    rdi = v17917;

    // 0x1423eed93: mov rcx, rdi
    rcx = v17928;

    // 0x1423eed9a: mov r10, rdi
    r10 = v17928;

    // 0x1423eedb2: sub r10, r14
    r10 = v17975;

    // 0x1423eedb5: sub r10, qword ptr [rbp - 0x28]
    r10 = v17983;

    // 0x1423eedb9: sub r10, r11
    r10 = v17991;

    // 0x1423eedcc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14371;

    // 0x1423eedd3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16562;

    // 0x1423eedda: add rdx, rsi
    rdx = v18025;

    // 0x1423eede0: add r15, r14
    r15 = v18037;

    // 0x1423eede3: add r15, qword ptr [rbp - 0xc0]
    r15 = v18045;

    // 0x1423eee03: mov r10, rax
    r10 = v18081;

    // 0x1423eee06: add rdx, rcx
    rdx = v18071;

    // 0x1423eee1b: mov r8, qword ptr [rbp - 0x130]
    r8 = v14384;

    // 0x1423eee22: imul rdi, r8
    rdi = t293;

    // 0x1423eee26: mov rbx, qword ptr [rbp - 0x78]
    rbx = v16672;

    // 0x1423eee2a: mov rcx, rbx
    rcx = v18123;

    // 0x1423eee2d: imul rcx, r8
    rcx = v18117;

    // 0x1423eee3b: mov rax, rcx
    rax = v18127;

    // 0x1423eee3e: imul rax, r11
    rax = t294;

    // 0x1423eee42: add rax, rdi
    rax = t295;

    // 0x1423eee45: imul rcx, rsi
    rcx = t296;

    // 0x1423eee4d: imul rsi, r8
    rsi = t297;

    // 0x1423eee51: mov r9, qword ptr [rbp - 0x88]
    r9 = v14449;

    // 0x1423eee58: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15274;

    // 0x1423eee5f: add rdi, rsi
    rdi = t298;

    // 0x1423eee6c: add rdi, rsi
    rdi = t299;

    // 0x1423eee6f: mov r15, r10
    r15 = v18092;

    // 0x1423eee72: or r15, qword ptr [rbp - 0xb8]
    r15 = v17683;

    // 0x1423eee79: mov rsi, r8
    rsi = v18117;

    // 0x1423eee7c: imul rsi, r11
    rsi = t300;

    // 0x1423eee80: add rdi, rcx
    rdi = t301;

    // 0x1423eee83: add rsi, rcx
    rsi = t302;

    // 0x1423eee86: mov r14, qword ptr [rbp - 0x70]
    r14 = v16960;

    // 0x1423eee8e: add rax, rdi
    rax = v18139;

    // 0x1423eee91: sub rsi, rdi
    rsi = v18210;

    // 0x1423eee94: mov r10, qword ptr [rbp - 0x68]
    r10 = v17153;

    // 0x1423eee98: mov rcx, r10
    rcx = v18240;

    // 0x1423eee9b: mov r11, qword ptr [rbp - 0x18]
    r11 = v17476;

    // 0x1423eee9f: or rcx, r11
    rcx = v18242;

    // 0x1423eeea9: imul rsi, rcx
    rsi = v18232;

    // 0x1423eeead: add rsi, rax
    rsi = t303;

    // 0x1423eeeb0: mov r13, qword ptr [rbp - 0xc8]
    r13 = v14041;

    // 0x1423eeecd: mov r8, qword ptr [rbp - 0x140]
    r8 = v14397;

    // 0x1423eeed4: imul rsi, r8
    rsi = t304;

    // 0x1423eeed8: mov rcx, rbx
    rcx = v18123;

    // 0x1423eeedb: imul rcx, r8
    rcx = v18311;

    // 0x1423eeee9: mov rax, rcx
    rax = v18319;

    // 0x1423eeeec: imul rax, rdi
    rax = t305;

    // 0x1423eeef0: add rax, rsi
    rax = t306;

    // 0x1423eeef3: imul rcx, rdx
    rcx = t307;

    // 0x1423eeefb: imul rdx, r8
    rdx = t308;

    // 0x1423eeeff: mov rsi, qword ptr [rbp - 0x138]
    rsi = v14596;

    // 0x1423eef09: add rsi, rdx
    rsi = t309;

    // 0x1423eef16: add rsi, rdx
    rsi = t310;

    // 0x1423eef19: mov rdx, r8
    rdx = v18311;

    // 0x1423eef1c: imul rdx, rdi
    rdx = t311;

    // 0x1423eef20: add rsi, rcx
    rsi = t312;

    // 0x1423eef23: add rdx, rcx
    rdx = t313;

    // 0x1423eef26: mov rdi, r14
    rdi = v18218;

    // 0x1423eef2d: add rax, rsi
    rax = v18331;

    // 0x1423eef30: sub rdx, rsi
    rdx = v18391;

    // 0x1423eef33: mov r14, qword ptr [rbp - 0x10]
    r14 = v18253;

    // 0x1423eef37: imul rdx, r14
    rdx = v18413;

    // 0x1423eef3b: add rdx, rax
    rdx = t314;

    // 0x1423eef42: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14410;

    // 0x1423eef46: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v15988;

    // 0x1423eef50: mov rsi, rbx
    rsi = v18123;

    // 0x1423eef53: mov rax, rbx
    rax = v18123;

    // 0x1423eef5d: or rax, r11
    rax = v18462;

    // 0x1423eef60: or rax, r15
    rax = v18480;

    // 0x1423eef67: or rax, rdi
    rax = v18487;

    // 0x1423eef6a: imul rcx, rax
    rcx = v18450;

    // 0x1423eef75: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14423;

    // 0x1423eef79: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16135;

    // 0x1423eef83: imul rcx, rax
    rcx = v18539;

    // 0x1423eef8e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14436;

    // 0x1423eef95: mov rdx, qword ptr [rbp - 0x100]
    rdx = v15916;

    // 0x1423eef9f: imul rcx, rax
    rcx = v18574;

    // 0x1423eefbb: imul rcx, rax
    rcx = v18607;

    // 0x1423eefe8: mov r8, qword ptr [rbp - 0x150]
    r8 = v14475;

    // 0x1423eeff6: mov r9, qword ptr [rbp - 0x158]
    r9 = v14462;

    // 0x1423eeffd: sub r9, rcx
    r9 = v18659;

    // 0x1423ef000: mov rdx, rsi
    rdx = v18458;

    // 0x1423ef003: imul rdx, r9
    rdx = v18661;

    // 0x1423ef007: mov rsi, rbx
    rsi = v18645;

    // 0x1423ef00a: sub rsi, rcx
    rsi = v18675;

    // 0x1423ef00d: add rcx, rdx
    rcx = v18671;

    // 0x1423ef010: sub rsi, rdx
    rsi = t315;

    // 0x1423ef013: sub r9, rdx
    r9 = t316;

    // 0x1423ef01a: add rcx, rsi
    rcx = v18685;

    // 0x1423ef01d: sub r9, rsi
    r9 = v18701;

    // 0x1423ef020: imul r9, r14
    r9 = v18721;

    // 0x1423ef024: add r9, rcx
    r9 = t317;

    // 0x1423ef02e: mov rcx, r8
    rcx = v18653;

    // 0x1423ef031: mov rdx, qword ptr [rbp - 0x108]
    rdx = v16056;

    // 0x1423ef03b: imul rcx, rax
    rcx = v18756;

    // 0x1423ef057: mov rsi, r10
    rsi = v18240;

    // 0x1423ef05a: or rsi, qword ptr [rbp - 0xa0]
    rsi = v18807;

    // 0x1423ef06b: mov r11, qword ptr [rbp - 0xd8]
    r11 = v16929;

    // 0x1423ef07d: or rsi, rdx
    rsi = v18816;

    // 0x1423ef080: mov rdx, qword ptr [rbp - 0x160]
    rdx = v14488;

    // 0x1423ef087: xor rbx, rdx
    rbx = t318;

    // 0x1423ef08a: sub rdx, rbx
    rdx = t319;

    // 0x1423ef08d: or rsi, qword ptr [rbp - 0x18]
    rsi = v18847;

    // 0x1423ef091: imul rsi, rdx
    rsi = v18863;

    // 0x1423ef095: mov rdx, qword ptr [rbp - 0x98]
    rdx = v14579;

    // 0x1423ef09c: sub rdx, rbx
    rdx = t320;

    // 0x1423ef09f: sub rdx, rsi
    rdx = t321;

    // 0x1423ef0a2: add rsi, rbx
    rsi = t322;

    // 0x1423ef0a5: imul rdx, r15
    rdx = v18892;

    // 0x1423ef0a9: add rdx, rsi
    rdx = t323;

    // 0x1423ef0b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v14501;

    // 0x1423ef0ba: mov rsi, qword ptr [rbp - 0x120]
    rsi = v15778;

    // 0x1423ef0c4: imul rdx, rax
    rdx = v18935;

    // 0x1423ef0d2: mov rdx, qword ptr [rbp - 0x170]
    rdx = v14514;

    // 0x1423ef0d9: mov rsi, qword ptr [rbp - 0x128]
    rsi = v15710;

    // 0x1423ef0e3: imul rdx, rax
    rdx = v18970;

    // 0x1423ef0f1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14527;

    // 0x1423ef0f5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v15846;

    // 0x1423ef0ff: imul rsi, rax
    rsi = v19005;

    // 0x1423ef114: mov r9, qword ptr [rbp - 0x178]
    r9 = v14553;

    // 0x1423ef123: mov r8, qword ptr [rbp - 0x180]
    r8 = v14540;

    // 0x1423ef135: mov rdi, r11
    rdi = v18827;

    // 0x1423ef142: mov rax, qword ptr [rbp - 0x48]
    rax = v17136;

    // 0x1423ef153: mov r11, qword ptr [rbp - 0xd0]
    r11 = v17724;

    // 0x1423ef16b: mov rax, qword ptr [rbp - 0x50]
    rax = v14268;

    // 0x1423ef184: or rcx, rdx
    rcx = v19169;

    // 0x1423ef18a: or rcx, rdi
    rcx = v19183;

    // 0x1423ef18d: or rcx, r10
    rcx = v19190;

    // 0x1423ef190: or rcx, r11
    rcx = v19197;

    // 0x1423ef193: mov rax, rcx
    rax = v19204;

    // 0x1423ef196: imul rcx, r8
    rcx = v19054;

    // 0x1423ef19a: mul r9
    rax = v19042;

    // 0x1423ef19d: add rcx, rdx
    rcx = v19213;

    // 0x1423ef1a6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v19017;

    // 0x1423ef1cd: mov r11, qword ptr [rbp - 0x188]
    r11 = v14566;

    // 0x1423ef1d4: imul rdx, r11
    rdx = t324;

    // 0x1423ef1d8: mov r15, qword ptr [rbp - 0x78]
    r15 = v16672;

    // 0x1423ef1dc: mov rsi, r15
    rsi = v19291;

    // 0x1423ef1df: imul rsi, r11
    rsi = v19285;

    // 0x1423ef1ed: mov rax, rsi
    rax = v19295;

    // 0x1423ef1f0: imul rax, r10
    rax = t325;

    // 0x1423ef1f4: add rax, rdx
    rax = t326;

    // 0x1423ef1fb: imul rdx, r11
    rdx = t327;

    // 0x1423ef1ff: add rdx, rbx
    rdx = t328;

    // 0x1423ef202: imul rsi, rcx
    rsi = t329;

    // 0x1423ef206: imul r11, r10
    r11 = t330;

    // 0x1423ef20a: add rdx, rsi
    rdx = t331;

    // 0x1423ef20d: add r11, rsi
    r11 = t332;

    // 0x1423ef210: mov r10, qword ptr [rbp - 0x70]
    r10 = v16960;

    // 0x1423ef218: add rax, rdx
    rax = v19307;

    // 0x1423ef21b: sub r11, rdx
    r11 = v19345;

    // 0x1423ef21e: imul r11, qword ptr [rbp - 0x10]
    r11 = v19367;

    // 0x1423ef223: add r11, rax
    r11 = t333;

    // 0x1423ef237: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16205;

    // 0x1423ef241: mov rdi, qword ptr [rbp - 0x40]
    rdi = v18462;

    // 0x1423ef245: imul rax, rdi
    rax = v19402;

    // 0x1423ef249: mov r9, qword ptr [rbp - 0xb0]
    r9 = v14159;

    // 0x1423ef250: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14371;

    // 0x1423ef273: mov r8, qword ptr [rbp - 0x18]
    r8 = v17476;

    // 0x1423ef27b: add rax, rcx
    rax = v19444;

    // 0x1423ef2ad: imul rcx, rdi
    rcx = v19506;

    // 0x1423ef2bb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16703;

    // 0x1423ef2d2: imul rax, rdi
    rax = v19559;

    // 0x1423ef2d6: add rsi, qword ptr [rbp - 0x90]
    rsi = v19420;

    // 0x1423ef2fe: mov rax, r15
    rax = v19291;

    // 0x1423ef301: imul rdi, r15
    rdi = v19599;

    // 0x1423ef327: imul rax, rdx
    rax = v19638;

    // 0x1423ef32b: sub rdi, rcx
    rdi = v19609;

    // 0x1423ef336: sub rdi, rdx
    rdi = v19644;

    // 0x1423ef34a: sub rdi, rsi
    rdi = v19664;

    // 0x1423ef34d: mov r8, rdi
    r8 = v19686;

    // 0x1423ef35d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v19698;

    // 0x1423ef365: add rax, rcx
    rax = v19710;

    // 0x1423ef368: add rax, rdx
    rax = v19718;

    // 0x1423ef36b: add rax, rsi
    rax = v19726;

    // 0x1423ef382: mov r12, r13
    r12 = v18283;

    // 0x1423ef38c: pop rbp
    rbp = v13224;

    // 0x1403ce435: mov rsp, r12
    rsp = v19768;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18275;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18427;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18516;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v18551;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18586;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6331;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18733;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18768;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18912;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v18947;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v18982;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19246;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19379;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ce445: ret
    rsp = 0x7fff001ff220;

    // 0x140455fd6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140455fdb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140455fe5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017ae31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017ae42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14209ca41: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14209ca5c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x14209ca82: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc3084cf4c081c849;

    // 0x14209ca95: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc3084cf4c081c84a;

    // 0x14209ca9b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2849;

    // 0x14209caae: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeadc38a85806b3f0;

    // 0x14209cab4: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14209cac1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeadc38a85806b3ef;

    // 0x14209cacf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x14209cafa: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x14209cb69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t418;
    *(uint8_t*)0x7fff001fee0e = t419;
    *(uint8_t*)0x7fff001fee0d = t420;
    *(uint8_t*)0x7fff001fee0c = t421;
    *(uint8_t*)0x7fff001fee0b = t422;
    *(uint8_t*)0x7fff001fee0a = t423;
    *(uint8_t*)0x7fff001fee09 = t424;
    *(uint64_t*)0x7fff001fee08 = v3103;

    // 0x14209cb7b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t425;
    *(uint8_t*)0x7fff001fee16 = t426;
    *(uint8_t*)0x7fff001fee15 = t427;
    *(uint8_t*)0x7fff001fee14 = t428;
    *(uint8_t*)0x7fff001fee13 = t429;
    *(uint8_t*)0x7fff001fee12 = t430;
    *(uint8_t*)0x7fff001fee11 = t431;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14209cba4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x14209cbb8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x14209cbff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t446;
    *(uint8_t*)0x7fff001fede6 = t447;
    *(uint8_t*)0x7fff001fede5 = t448;
    *(uint8_t*)0x7fff001fede4 = t449;
    *(uint8_t*)0x7fff001fede3 = t450;
    *(uint8_t*)0x7fff001fede2 = t451;
    *(uint8_t*)0x7fff001fede1 = t452;
    *(uint64_t*)0x7fff001fede0 = v3299;

    // 0x14209cc11: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1099fb5ae03100da;

    // 0x14209cc22: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14209cca4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t453;
    *(uint8_t*)0x7fff001fed96 = t454;
    *(uint8_t*)0x7fff001fed95 = t455;
    *(uint8_t*)0x7fff001fed94 = t456;
    *(uint8_t*)0x7fff001fed93 = t457;
    *(uint8_t*)0x7fff001fed92 = t458;
    *(uint8_t*)0x7fff001fed91 = t459;
    *(uint64_t*)0x7fff001fed90 = v3333;

    // 0x14209ccca: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v3455;

    // 0x14209cd29: cmp r14, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x14209cd39: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3662;

    // 0x14209cd49: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3689;

    // 0x14209cd86: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t468;
    *(uint8_t*)0x7fff001fed1e = t469;
    *(uint8_t*)0x7fff001fed1d = t470;
    *(uint8_t*)0x7fff001fed1c = t471;
    *(uint8_t*)0x7fff001fed1b = t472;
    *(uint8_t*)0x7fff001fed1a = t473;
    *(uint8_t*)0x7fff001fed19 = t474;
    *(uint64_t*)0x7fff001fed18 = v3748;

    // 0x14209cd90: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3763;

    // 0x14209cd98: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t475;
    *(uint8_t*)0x7fff001fedfe = t476;
    *(uint8_t*)0x7fff001fedfd = t477;
    *(uint8_t*)0x7fff001fedfc = t478;
    *(uint8_t*)0x7fff001fedfb = t479;
    *(uint8_t*)0x7fff001fedfa = t480;
    *(uint8_t*)0x7fff001fedf9 = t481;
    *(uint64_t*)0x7fff001fedf8 = v3776;

    // 0x14209cda0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t482;
    *(uint8_t*)0x7fff001fedde = t483;
    *(uint8_t*)0x7fff001feddd = t484;
    *(uint8_t*)0x7fff001feddc = t485;
    *(uint8_t*)0x7fff001feddb = t486;
    *(uint8_t*)0x7fff001fedda = t487;
    *(uint8_t*)0x7fff001fedd9 = t488;
    *(uint64_t*)0x7fff001fedd8 = v3789;

    // 0x14209cda8: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x14209cdc4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t489;
    *(uint8_t*)0x7fff001fed2e = t490;
    *(uint8_t*)0x7fff001fed2d = t491;
    *(uint8_t*)0x7fff001fed2c = t492;
    *(uint8_t*)0x7fff001fed2b = t493;
    *(uint8_t*)0x7fff001fed2a = t494;
    *(uint8_t*)0x7fff001fed29 = t495;
    *(uint64_t*)0x7fff001fed28 = v3819;

    // 0x14209cdd2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v3832;

    // 0x14209cde7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t503;
    *(uint8_t*)0x7fff001fed26 = t504;
    *(uint8_t*)0x7fff001fed25 = t505;
    *(uint8_t*)0x7fff001fed24 = t506;
    *(uint8_t*)0x7fff001fed23 = t507;
    *(uint8_t*)0x7fff001fed22 = t508;
    *(uint8_t*)0x7fff001fed21 = t509;
    *(uint64_t*)0x7fff001fed20 = v3847;

    // 0x14209ce00: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3864;

    // 0x14209ce58: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t510;
    *(uint8_t*)0x7fff001fedb6 = t511;
    *(uint8_t*)0x7fff001fedb5 = t512;
    *(uint8_t*)0x7fff001fedb4 = t513;
    *(uint8_t*)0x7fff001fedb3 = t514;
    *(uint8_t*)0x7fff001fedb2 = t515;
    *(uint8_t*)0x7fff001fedb1 = t516;
    *(uint64_t*)0x7fff001fedb0 = v3938;

    // 0x14209ce90: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3815;

    // 0x14209cea1: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fed10 = v3802;

    // 0x14209cf9a: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3817;

    // 0x14209d014: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc61429c0459d91e0;

    // 0x14209d04c: mov qword ptr [rcx + r8], rbx
    *(uint64_t*)0x7fff001fed10 = v4108;

    // 0x14209d053: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4528;

    // 0x14209d0c5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t517;
    *(uint8_t*)0x7fff001fed76 = t518;
    *(uint8_t*)0x7fff001fed75 = t519;
    *(uint8_t*)0x7fff001fed74 = t520;
    *(uint8_t*)0x7fff001fed73 = t521;
    *(uint8_t*)0x7fff001fed72 = t522;
    *(uint8_t*)0x7fff001fed71 = t523;
    *(uint64_t*)0x7fff001fed70 = v4657;

    // 0x14209d0e3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v4697;

    // 0x14209d0f8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4723;

    // 0x14209d18a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4893;

    // 0x14209d198: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t531;
    *(uint8_t*)0x7fff001fed3e = t532;
    *(uint8_t*)0x7fff001fed3d = t533;
    *(uint8_t*)0x7fff001fed3c = t534;
    *(uint8_t*)0x7fff001fed3b = t535;
    *(uint8_t*)0x7fff001fed3a = t536;
    *(uint8_t*)0x7fff001fed39 = t537;
    *(uint64_t*)0x7fff001fed38 = v4922;

    // 0x14209d1a7: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4942;

    // 0x14209d1d3: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v3879;

    // 0x14209d201: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5051;

    // 0x14209d246: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v5142;

    // 0x14209d28d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5084;

    // 0x14209d2b3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t545;
    *(uint8_t*)0x7fff001fedce = t546;
    *(uint8_t*)0x7fff001fedcd = t547;
    *(uint8_t*)0x7fff001fedcc = t548;
    *(uint8_t*)0x7fff001fedcb = t549;
    *(uint8_t*)0x7fff001fedca = t550;
    *(uint8_t*)0x7fff001fedc9 = t551;
    *(uint64_t*)0x7fff001fedc8 = v5274;

    // 0x14209d2ce: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5318;

    // 0x14209d309: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5403;

    // 0x14209d38d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5555;

    // 0x14209d3a5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v5595;

    // 0x14209d3e7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5651;

    // 0x14209d43d: movzx edx, bl
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x14209d440: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5593;

    // 0x14209d45b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t561;
    *(uint8_t*)0x7fff001fedbe = t562;
    *(uint8_t*)0x7fff001fedbd = t563;
    *(uint8_t*)0x7fff001fedbc = t564;
    *(uint8_t*)0x7fff001fedbb = t565;
    *(uint8_t*)0x7fff001fedba = t566;
    *(uint8_t*)0x7fff001fedb9 = t567;
    *(uint64_t*)0x7fff001fedb8 = v5816;

    // 0x14209d485: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0xfb;
    *(uint8_t*)0x7fff001fedd1 = 0x10;
    *(uint64_t*)0x7fff001fedd0 = v5860;

    // 0x14209d493: or eax, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x14209d496: lea r10d, [r15 + r11]
    *(bytes<0>*)<sym> = t568;

    // 0x14209d4a5: mov ebx, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x14209d4a8: and ebx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x14209d4aa: and edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x14209d4bd: mov edi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x14209d4c0: and edi, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14209d4c2: lea esi, [r14 + r9]
    *(bytes<0>*)<sym> = t571;

    // 0x14209d4c6: or r9d, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x14209d4cc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d4d4: cmp r10d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x14209d4df: and edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x14209d4e4: sub esi, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x14209d4e6: and ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x14209d4fa: or esi, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x14209d4ff: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d509: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d51b: cmp ecx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x14209d520: add r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x14209d523: neg r9d
    *(bytes<0>*)<sym> = t580;

    // 0x14209d528: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t581;

    // 0x14209d532: and ecx, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x14209d534: or ecx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x14209d536: add ecx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x14209d538: add r15d, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x14209d53e: sub r15d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x14209d6e0: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x14209d6e8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v6709;

    // 0x14209d6ed: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v5695;

    // 0x14209d6f6: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t600;
    *(uint8_t*)0x7fff001fee8e = t601;
    *(uint8_t*)0x7fff001fee8d = t602;
    *(uint8_t*)0x7fff001fee8c = t603;
    *(uint8_t*)0x7fff001fee8b = t604;
    *(uint8_t*)0x7fff001fee8a = t605;
    *(uint8_t*)0x7fff001fee89 = t606;
    *(uint64_t*)0x7fff001fee88 = v6733;

    // 0x14209d6ff: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v6746;

    // 0x14209d707: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t607;
    *(uint8_t*)0x7fff001fef2e = t608;
    *(uint8_t*)0x7fff001fef2d = t609;
    *(uint8_t*)0x7fff001fef2c = t610;
    *(uint8_t*)0x7fff001fef2b = t611;
    *(uint8_t*)0x7fff001fef2a = t612;
    *(uint8_t*)0x7fff001fef29 = t613;
    *(uint64_t*)0x7fff001fef28 = v6331;

    // 0x14209d70f: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6411;

    // 0x14209d7ba: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v6963;

    // 0x14209d7c9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t621;
    *(uint8_t*)0x7fff001fef46 = t622;
    *(uint8_t*)0x7fff001fef45 = t623;
    *(uint8_t*)0x7fff001fef44 = t624;
    *(uint8_t*)0x7fff001fef43 = t625;
    *(uint8_t*)0x7fff001fef42 = t626;
    *(uint8_t*)0x7fff001fef41 = t627;
    *(uint64_t*)0x7fff001fef40 = v6982;

    // 0x14209d80d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v7042;

    // 0x14209d8ab: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7207;

    // 0x14209d92e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7362;

    // 0x14209d947: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7383;

    // 0x1423ee149: push rbp
    *(uint8_t*)0x7fff001fee37 = t635;
    *(uint8_t*)0x7fff001fee36 = t636;
    *(uint8_t*)0x7fff001fee35 = t637;
    *(uint8_t*)0x7fff001fee34 = t638;
    *(uint8_t*)0x7fff001fee33 = t639;
    *(uint8_t*)0x7fff001fee32 = t640;
    *(uint8_t*)0x7fff001fee31 = t641;
    *(uint64_t*)0x7fff001fee30 = v7572;

    // 0x1423ee15c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v7599;

    // 0x1423ee16b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7612;

    // 0x1423ee172: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x1;
    *(uint8_t*)0x7fff001fee15 = 0xb6;
    *(uint8_t*)0x7fff001fee14 = 0xea;
    *(uint32_t*)0x7fff001fee14 = 0x201b6ea;

    // 0x1423ee1b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd5bdc732f68303be;

    // 0x1423ee1c2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7708;

    // 0x1423ee1d3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdb6dbeff91c1ed00;

    // 0x1423ee1e7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdb6dbeff91c1ecff;

    // 0x1423ee1f1: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7759;

    // 0x1423ee21d: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x34;
    *(uint8_t*)0x7fff001fed8e = 0x5;
    *(uint8_t*)0x7fff001fed8d = 0x4f;
    *(uint8_t*)0x7fff001fed8c = 0xfd;
    *(uint8_t*)0x7fff001fed8b = 0xec;
    *(uint8_t*)0x7fff001fed8a = 0xc1;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v7811;

    // 0x1423ee229: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t642;
    *(uint8_t*)0x7fff001fed06 = t643;
    *(uint8_t*)0x7fff001fed05 = t644;
    *(uint8_t*)0x7fff001fed04 = t645;
    *(uint8_t*)0x7fff001fed03 = t646;
    *(uint8_t*)0x7fff001fed02 = t647;
    *(uint8_t*)0x7fff001fed01 = t648;
    *(uint64_t*)0x7fff001fed00 = v7824;

    // 0x1423ee235: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t649;
    *(uint8_t*)0x7fff001fecf6 = t650;
    *(uint8_t*)0x7fff001fecf5 = t651;
    *(uint8_t*)0x7fff001fecf4 = t652;
    *(uint8_t*)0x7fff001fecf3 = t653;
    *(uint8_t*)0x7fff001fecf2 = t654;
    *(uint8_t*)0x7fff001fecf1 = t655;
    *(uint64_t*)0x7fff001fecf0 = v7837;

    // 0x1423ee241: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t656;
    *(uint8_t*)0x7fff001fedf6 = t657;
    *(uint8_t*)0x7fff001fedf5 = t658;
    *(uint8_t*)0x7fff001fedf4 = t659;
    *(uint8_t*)0x7fff001fedf3 = t660;
    *(uint8_t*)0x7fff001fedf2 = t661;
    *(uint8_t*)0x7fff001fedf1 = t662;
    *(uint64_t*)0x7fff001fedf0 = v7850;

    // 0x1423ee24a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t663;
    *(uint8_t*)0x7fff001fedb6 = t664;
    *(uint8_t*)0x7fff001fedb5 = t665;
    *(uint8_t*)0x7fff001fedb4 = t666;
    *(uint8_t*)0x7fff001fedb3 = t667;
    *(uint8_t*)0x7fff001fedb2 = t668;
    *(uint8_t*)0x7fff001fedb1 = t669;
    *(uint64_t*)0x7fff001fedb0 = v7863;

    // 0x1423ee256: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t670;
    *(uint8_t*)0x7fff001fecee = t671;
    *(uint8_t*)0x7fff001feced = t672;
    *(uint8_t*)0x7fff001fecec = t673;
    *(uint8_t*)0x7fff001feceb = t674;
    *(uint8_t*)0x7fff001fecea = t675;
    *(uint8_t*)0x7fff001fece9 = t676;
    *(uint64_t*)0x7fff001fece8 = v7876;

    // 0x1423ee265: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x23;
    *(uint8_t*)0x7fff001fedae = 0x54;
    *(uint8_t*)0x7fff001fedad = 0x40;
    *(uint8_t*)0x7fff001fedac = 0x83;
    *(uint8_t*)0x7fff001fedab = 0x28;
    *(uint8_t*)0x7fff001fedaa = 0xfb;
    *(uint8_t*)0x7fff001feda9 = 0x10;
    *(uint64_t*)0x7fff001feda8 = v7889;

    // 0x1423ee274: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7902;

    // 0x1423ee283: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t677;
    *(uint8_t*)0x7fff001fece6 = t678;
    *(uint8_t*)0x7fff001fece5 = t679;
    *(uint8_t*)0x7fff001fece4 = t680;
    *(uint8_t*)0x7fff001fece3 = t681;
    *(uint8_t*)0x7fff001fece2 = t682;
    *(uint8_t*)0x7fff001fece1 = t683;
    *(uint64_t*)0x7fff001fece0 = v7915;

    // 0x1423ee292: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t684;
    *(uint8_t*)0x7fff001fecd6 = t685;
    *(uint8_t*)0x7fff001fecd5 = t686;
    *(uint8_t*)0x7fff001fecd4 = t687;
    *(uint8_t*)0x7fff001fecd3 = t688;
    *(uint8_t*)0x7fff001fecd2 = t689;
    *(uint8_t*)0x7fff001fecd1 = t690;
    *(uint64_t*)0x7fff001fecd0 = v7928;

    // 0x1423ee2a1: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t691;
    *(uint8_t*)0x7fff001fecce = t692;
    *(uint8_t*)0x7fff001feccd = t693;
    *(uint8_t*)0x7fff001feccc = t694;
    *(uint8_t*)0x7fff001feccb = t695;
    *(uint8_t*)0x7fff001fecca = t696;
    *(uint8_t*)0x7fff001fecc9 = t697;
    *(uint64_t*)0x7fff001fecc8 = v7941;

    // 0x1423ee2b0: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t698;
    *(uint8_t*)0x7fff001fecc6 = t699;
    *(uint8_t*)0x7fff001fecc5 = t700;
    *(uint8_t*)0x7fff001fecc4 = t701;
    *(uint8_t*)0x7fff001fecc3 = t702;
    *(uint8_t*)0x7fff001fecc2 = t703;
    *(uint8_t*)0x7fff001fecc1 = t704;
    *(uint64_t*)0x7fff001fecc0 = v7954;

    // 0x1423ee2bf: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t705;
    *(uint8_t*)0x7fff001fee06 = t706;
    *(uint8_t*)0x7fff001fee05 = t707;
    *(uint8_t*)0x7fff001fee04 = t708;
    *(uint8_t*)0x7fff001fee03 = t709;
    *(uint8_t*)0x7fff001fee02 = t710;
    *(uint8_t*)0x7fff001fee01 = t711;
    *(uint64_t*)0x7fff001fee00 = v7967;

    // 0x1423ee2cb: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7980;

    // 0x1423ee2da: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7993;

    // 0x1423ee2e9: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t712;
    *(uint8_t*)0x7fff001fecae = t713;
    *(uint8_t*)0x7fff001fecad = t714;
    *(uint8_t*)0x7fff001fecac = t715;
    *(uint8_t*)0x7fff001fecab = t716;
    *(uint8_t*)0x7fff001fecaa = t717;
    *(uint8_t*)0x7fff001feca9 = t718;
    *(uint64_t*)0x7fff001feca8 = v8006;

    // 0x1423ee2f8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x6b;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0xf0;
    *(uint8_t*)0x7fff001fed9c = 0xc2;
    *(uint8_t*)0x7fff001fed9b = 0x21;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0xd4;
    *(uint64_t*)0x7fff001fed98 = v8019;

    // 0x1423ee311: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x5c;
    *(uint8_t*)0x7fff001fecfe = 0x72;
    *(uint8_t*)0x7fff001fecfd = 0x73;
    *(uint8_t*)0x7fff001fecfc = 0x98;
    *(uint8_t*)0x7fff001fecfb = 0x51;
    *(uint8_t*)0x7fff001fecfa = 0x36;
    *(uint8_t*)0x7fff001fecf9 = 0x37;
    *(uint64_t*)0x7fff001fecf8 = v8036;

    // 0x1423ee383: mov dword ptr [rbx + r14], r15d
    *(uint32_t*)0x7fff001fec80 = 0x5756c217;

    // 0x1423ee51b: movdqu xmmword ptr [r10 + rbx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x5756c217;

    // 0x1423ee52e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8714;

    // 0x1423ee558: mov qword ptr [rbx + r10], r14
    *(uint8_t*)0x7fff001fec87 = t719;
    *(uint8_t*)0x7fff001fec86 = t720;
    *(uint8_t*)0x7fff001fec85 = t721;
    *(uint8_t*)0x7fff001fec84 = t722;
    *(uint8_t*)0x7fff001fec83 = t723;
    *(uint8_t*)0x7fff001fec82 = t724;
    *(uint8_t*)0x7fff001fec81 = t725;
    *(uint64_t*)0x7fff001fec80 = v8770;

    // 0x1423ee5ab: mov qword ptr [r8 + rbx], r10
    *(uint8_t*)0x7fff001fec87 = 0x75;
    *(uint8_t*)0x7fff001fec86 = 0x7a;
    *(uint8_t*)0x7fff001fec85 = 0x45;
    *(uint8_t*)0x7fff001fec84 = 0x70;
    *(uint8_t*)0x7fff001fec83 = 0xa8;
    *(uint8_t*)0x7fff001fec82 = 0x47;
    *(uint8_t*)0x7fff001fec81 = 0xd4;
    *(uint64_t*)0x7fff001fec80 = v8847;

    // 0x1423ee5e1: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x1d0;

    // 0x1423ee674: mov qword ptr [rsi + r9], r10
    *(uint64_t*)0x7fff001ff1d0 = v9072;

    // 0x1423ee682: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1d8;

    // 0x1423ee69f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9150;

    // 0x1423ee6b0: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1e0;

    // 0x1423ee6cd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9218;

    // 0x1423ee6de: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x1423ee6fb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9286;

    // 0x1423ee70e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1423ee72b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9356;

    // 0x1423ee741: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1423ee75e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9428;

    // 0x1423ee76f: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x200;

    // 0x1423ee78c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9496;

    // 0x1423ee793: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v9373;

    // 0x1423ee7a4: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x208;

    // 0x1423ee7c1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9575;

    // 0x1423ee7d2: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x210;

    // 0x1423ee89e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9645;

    // 0x1423ee916: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf21432a87c408852;

    // 0x1423ee989: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10112;

    // 0x1423ee98d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10002;

    // 0x1423ee99d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10143;

    // 0x1423ee9c9: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1423eea0e: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1423eea55: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10369;

    // 0x1423eea6d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10400;

    // 0x1423eead0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6694;

    // 0x1423eeadd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10539;

    // 0x1423eeb05: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10593;

    // 0x1423eeb1a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10616;

    // 0x1423eeb2b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x1423eeb32: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t727;
    *(uint8_t*)0x7fff001fee2c = t727;

    // 0x1423eeb72: cmp r10, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1423eeb78: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t729;
    *(uint8_t*)0x7fff001fee2d = t729;

    // 0x1423eebb4: cmp r10, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x1423eebbb: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t731;
    *(uint8_t*)0x7fff001fee2e = t731;

    // 0x1423eec12: movzx ecx, bl
    *(bytes<0>*)<sym> = t732;
    *(bytes<0>*)<sym> = t733;

    // 0x1423eec18: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10918;

    // 0x1423eec2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9f0e5cdd814effe6;

    // 0x1423eec32: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xf2;
    *(uint8_t*)0x7fff001feded = 0xd1;
    *(uint8_t*)0x7fff001fedec = 0x95;
    *(uint8_t*)0x7fff001fedeb = 0x49;
    *(uint8_t*)0x7fff001fedea = 0x98;
    *(uint8_t*)0x7fff001fede9 = 0x32;
    *(uint64_t*)0x7fff001fede8 = v10576;

    // 0x1423eec40: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10974;

    // 0x1423eecb8: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1423eecc2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11125;

    // 0x1423eecdc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb628971a0d8d4959;

    // 0x1423eece5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11166;

    // 0x1423eed28: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1e56a34ae09663e1;

    // 0x1423eed2e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423eed74: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe9b6b00a1a879dd1;

    // 0x1423eed7c: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1423eee09: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xdb;
    *(uint8_t*)0x7fff001fee0e = 0xfb;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0x5c;
    *(uint8_t*)0x7fff001fee0b = 0x1c;
    *(uint8_t*)0x7fff001fee0a = 0x9f;
    *(uint8_t*)0x7fff001fee09 = 0x1a;
    *(uint64_t*)0x7fff001fee08 = v11536;

    // 0x1423eeea5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11695;

    // 0x1423eeeb7: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0xdb;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0x5c;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x9f;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v11536;

    // 0x1423eeebb: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t734;
    *(uint8_t*)0x7fff001fee4e = t735;
    *(uint8_t*)0x7fff001fee4d = t736;
    *(uint8_t*)0x7fff001fee4c = t737;
    *(uint8_t*)0x7fff001fee4b = t738;
    *(uint8_t*)0x7fff001fee4a = t739;
    *(uint8_t*)0x7fff001fee49 = t740;
    *(uint64_t*)0x7fff001fee48 = v11717;

    // 0x1423eef3e: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t741;
    *(uint8_t*)0x7fff001fee76 = t742;
    *(uint8_t*)0x7fff001fee75 = t743;
    *(uint8_t*)0x7fff001fee74 = t744;
    *(uint8_t*)0x7fff001fee73 = t745;
    *(uint8_t*)0x7fff001fee72 = t746;
    *(uint8_t*)0x7fff001fee71 = t747;
    *(uint64_t*)0x7fff001fee70 = v11869;

    // 0x1423eef59: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11904;

    // 0x1423eef63: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11631;

    // 0x1423eef71: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11958;

    // 0x1423eef8a: mov qword ptr [r13 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v11993;

    // 0x1423eefa6: mov qword ptr [r13 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v12028;

    // 0x1423eefc6: mov qword ptr [r13 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v12057;

    // 0x1423eefef: imul ecx, r8d, 0x13b4ebb1
    *(bytes<0>*)<sym> = t748;

    // 0x1423ef027: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v12176;

    // 0x1423ef042: mov qword ptr [r13 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v12211;

    // 0x1423ef0ac: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t756;
    *(uint8_t*)0x7fff001fef46 = t757;
    *(uint8_t*)0x7fff001fef45 = t758;
    *(uint8_t*)0x7fff001fef44 = t759;
    *(uint8_t*)0x7fff001fef43 = t760;
    *(uint8_t*)0x7fff001fef42 = t761;
    *(uint8_t*)0x7fff001fef41 = t762;
    *(uint64_t*)0x7fff001fef40 = v12355;

    // 0x1423ef0cb: mov qword ptr [r13 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v12390;

    // 0x1423ef0ea: mov qword ptr [r13 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v12425;

    // 0x1423ef106: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12460;

    // 0x1423ef166: mov r10d, edx
    *(bytes<0>*)<sym> = t763;

    // 0x1423ef171: movzx r10d, r10b
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x1423ef1aa: mov qword ptr [r13 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v12692;

    // 0x1423ef1b1: mov qword ptr [r13 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v12684;

    // 0x1423ef1b8: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12676;

    // 0x1423ef226: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t766;
    *(uint8_t*)0x7fff001fefb6 = t767;
    *(uint8_t*)0x7fff001fefb5 = t768;
    *(uint8_t*)0x7fff001fefb4 = t769;
    *(uint8_t*)0x7fff001fefb3 = t770;
    *(uint8_t*)0x7fff001fefb2 = t771;
    *(uint8_t*)0x7fff001fefb1 = t772;
    *(uint64_t*)0x7fff001fefb0 = v12825;

    // 0x1423ef27e: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12922;

    // 0x1423ef2b4: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v12974;

    // 0x1423ef305: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v13035;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13228;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t773;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v2644;
    *(uint8_t*)0x7fff001ff1d6 = v2645;
    *(uint8_t*)0x7fff001ff1d5 = v2646;
    *(uint8_t*)0x7fff001ff1d4 = v2647;
    *(uint8_t*)0x7fff001ff1d3 = v2648;
    *(uint8_t*)0x7fff001ff1d2 = v2649;
    *(uint8_t*)0x7fff001ff1d1 = v2650;
    *(uint8_t*)0x7fff001ff1cf = v12834;
    *(uint8_t*)0x7fff001ff1ce = v12835;
    *(uint8_t*)0x7fff001ff1cd = v12836;
    *(uint8_t*)0x7fff001ff1cc = v12837;
    *(uint8_t*)0x7fff001ff1cb = v12838;
    *(uint8_t*)0x7fff001ff1ca = v12839;
    *(uint8_t*)0x7fff001ff1c9 = v12840;
    *(uint128_t*)0x7fff001ff1c8 = v13314;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t774;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v2494;
    *(uint8_t*)0x7fff001ff166 = v2495;
    *(uint8_t*)0x7fff001ff165 = v2496;
    *(uint8_t*)0x7fff001ff164 = v2497;
    *(uint8_t*)0x7fff001ff163 = v2498;
    *(uint8_t*)0x7fff001ff162 = v2499;
    *(uint8_t*)0x7fff001ff161 = v2500;
    *(uint8_t*)0x7fff001ff160 = v2501;
    *(uint8_t*)0x7fff001ff15f = v12364;
    *(uint8_t*)0x7fff001ff15e = v12365;
    *(uint8_t*)0x7fff001ff15d = v12366;
    *(uint8_t*)0x7fff001ff15c = v12367;
    *(uint8_t*)0x7fff001ff15b = v12368;
    *(uint8_t*)0x7fff001ff15a = v12369;
    *(uint8_t*)0x7fff001ff159 = v12370;
    *(uint128_t*)0x7fff001ff158 = v13525;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t775;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v12220;
    *(uint8_t*)0x7fff001ff156 = v12221;
    *(uint8_t*)0x7fff001ff155 = v12222;
    *(uint8_t*)0x7fff001ff154 = v12223;
    *(uint8_t*)0x7fff001ff153 = v12224;
    *(uint8_t*)0x7fff001ff152 = v12225;
    *(uint8_t*)0x7fff001ff151 = v12226;
    *(uint8_t*)0x7fff001ff14f = v12185;
    *(uint8_t*)0x7fff001ff14e = v12186;
    *(uint8_t*)0x7fff001ff14d = v12187;
    *(uint8_t*)0x7fff001ff14c = v12188;
    *(uint8_t*)0x7fff001ff14b = v12189;
    *(uint8_t*)0x7fff001ff14a = v12190;
    *(uint8_t*)0x7fff001ff149 = v12191;
    *(uint128_t*)0x7fff001ff148 = v13556;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t776;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v6760;
    *(uint8_t*)0x7fff001ff146 = v6761;
    *(uint8_t*)0x7fff001ff145 = v6762;
    *(uint8_t*)0x7fff001ff144 = v6763;
    *(uint8_t*)0x7fff001ff143 = v6764;
    *(uint8_t*)0x7fff001ff142 = v6765;
    *(uint8_t*)0x7fff001ff141 = v6766;
    *(uint8_t*)0x7fff001ff140 = v6767;
    *(uint8_t*)0x7fff001ff13f = v2431;
    *(uint8_t*)0x7fff001ff13e = v2432;
    *(uint8_t*)0x7fff001ff13d = v2433;
    *(uint8_t*)0x7fff001ff13c = v2434;
    *(uint8_t*)0x7fff001ff13b = v2435;
    *(uint8_t*)0x7fff001ff13a = v2436;
    *(uint8_t*)0x7fff001ff139 = v2437;
    *(uint128_t*)0x7fff001ff138 = v13587;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x1;
    *(uint8_t*)0x7fff001ff11b = 0x40;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x3d;
    *(uint128_t*)0x7fff001ff118 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x2;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t777;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2143;
    *(uint8_t*)0x7fff001ff096 = v2144;
    *(uint8_t*)0x7fff001ff095 = v2145;
    *(uint8_t*)0x7fff001ff094 = v2146;
    *(uint8_t*)0x7fff001ff093 = v2147;
    *(uint8_t*)0x7fff001ff092 = v2148;
    *(uint8_t*)0x7fff001ff091 = v2149;
    *(uint8_t*)0x7fff001ff090 = v2150;
    *(uint8_t*)0x7fff001ff08f = v11878;
    *(uint8_t*)0x7fff001ff08e = v11879;
    *(uint8_t*)0x7fff001ff08d = v11880;
    *(uint8_t*)0x7fff001ff08c = v11881;
    *(uint8_t*)0x7fff001ff08b = v11882;
    *(uint8_t*)0x7fff001ff08a = v11883;
    *(uint8_t*)0x7fff001ff089 = v11884;
    *(uint128_t*)0x7fff001ff088 = v13918;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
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
    *(bytes<0>*)<sym> = t778;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v11739;
    *(uint8_t*)0x7fff001ff066 = v11740;
    *(uint8_t*)0x7fff001ff065 = v11741;
    *(uint8_t*)0x7fff001ff064 = v11742;
    *(uint8_t*)0x7fff001ff063 = v11743;
    *(uint8_t*)0x7fff001ff062 = v11744;
    *(uint8_t*)0x7fff001ff061 = v11745;
    *(uint8_t*)0x7fff001ff05f = v11728;
    *(uint8_t*)0x7fff001ff05e = v11729;
    *(uint8_t*)0x7fff001ff05d = v11730;
    *(uint8_t*)0x7fff001ff05c = v11731;
    *(uint8_t*)0x7fff001ff05b = v11732;
    *(uint8_t*)0x7fff001ff05a = v11733;
    *(uint8_t*)0x7fff001ff059 = v11734;
    *(uint128_t*)0x7fff001ff058 = v14009;

    // 0x140137d3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff058 = v14064;

    // 0x140137d4a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff1f8 = v14083;

    // 0x140137d5f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff200 = v14098;

    // 0x1423ee149: push rbp
    *(uint8_t*)0x7fff001ff047 = t779;
    *(uint8_t*)0x7fff001ff046 = t780;
    *(uint8_t*)0x7fff001ff045 = t781;
    *(uint8_t*)0x7fff001ff044 = t782;
    *(uint8_t*)0x7fff001ff043 = t783;
    *(uint8_t*)0x7fff001ff042 = t784;
    *(uint8_t*)0x7fff001ff041 = t785;
    *(uint64_t*)0x7fff001ff040 = v13224;

    // 0x1423ee15c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x3d;
    *(uint64_t*)0x7fff001fef90 = v14159;

    // 0x1423ee16b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001ff028 = v14172;

    // 0x1423ee172: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001ff027 = 0x1;
    *(uint8_t*)0x7fff001ff026 = 0x22;
    *(uint8_t*)0x7fff001ff025 = 0xd6;
    *(uint8_t*)0x7fff001ff024 = 0x8;
    *(uint32_t*)0x7fff001ff024 = 0x122d608;

    // 0x1423ee1b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6c9f16dffa0d2202;

    // 0x1423ee1c2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v14268;

    // 0x1423ee1d3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x724f0eac954c0b44;

    // 0x1423ee1e7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x724f0eac954c0b43;

    // 0x1423ee1f1: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14319;

    // 0x1423ee21d: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fef9f = 0x34;
    *(uint8_t*)0x7fff001fef9e = 0x5;
    *(uint8_t*)0x7fff001fef9d = 0x4f;
    *(uint8_t*)0x7fff001fef9c = 0xfd;
    *(uint8_t*)0x7fff001fef9b = 0xec;
    *(uint8_t*)0x7fff001fef9a = 0xc1;
    *(uint8_t*)0x7fff001fef99 = 0x41;
    *(uint64_t*)0x7fff001fef98 = v14371;

    // 0x1423ee229: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fef17 = t786;
    *(uint8_t*)0x7fff001fef16 = t787;
    *(uint8_t*)0x7fff001fef15 = t788;
    *(uint8_t*)0x7fff001fef14 = t789;
    *(uint8_t*)0x7fff001fef13 = t790;
    *(uint8_t*)0x7fff001fef12 = t791;
    *(uint8_t*)0x7fff001fef11 = t792;
    *(uint64_t*)0x7fff001fef10 = v14384;

    // 0x1423ee235: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fef07 = t793;
    *(uint8_t*)0x7fff001fef06 = t794;
    *(uint8_t*)0x7fff001fef05 = t795;
    *(uint8_t*)0x7fff001fef04 = t796;
    *(uint8_t*)0x7fff001fef03 = t797;
    *(uint8_t*)0x7fff001fef02 = t798;
    *(uint8_t*)0x7fff001fef01 = t799;
    *(uint64_t*)0x7fff001fef00 = v14397;

    // 0x1423ee241: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001ff000 = v14410;

    // 0x1423ee24a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14423;

    // 0x1423ee256: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14436;

    // 0x1423ee265: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf0;
    *(uint64_t*)0x7fff001fefb8 = v14449;

    // 0x1423ee274: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001feeef = v13568;
    *(uint8_t*)0x7fff001feeee = v13569;
    *(uint8_t*)0x7fff001feeed = v13570;
    *(uint8_t*)0x7fff001feeec = v13571;
    *(uint8_t*)0x7fff001feeeb = v13572;
    *(uint8_t*)0x7fff001feeea = v13573;
    *(uint8_t*)0x7fff001feee9 = v13574;
    *(uint64_t*)0x7fff001feee8 = v14462;

    // 0x1423ee283: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v14475;

    // 0x1423ee292: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001feee7 = t800;
    *(uint8_t*)0x7fff001feee6 = t801;
    *(uint8_t*)0x7fff001feee5 = t802;
    *(uint8_t*)0x7fff001feee4 = t803;
    *(uint8_t*)0x7fff001feee3 = t804;
    *(uint8_t*)0x7fff001feee2 = t805;
    *(uint8_t*)0x7fff001feee1 = t806;
    *(uint64_t*)0x7fff001feee0 = v14488;

    // 0x1423ee2a1: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v14501;

    // 0x1423ee2b0: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v14514;

    // 0x1423ee2bf: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001ff010 = v14527;

    // 0x1423ee2cb: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14540;

    // 0x1423ee2da: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14553;

    // 0x1423ee2e9: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001feebf = t807;
    *(uint8_t*)0x7fff001feebe = t808;
    *(uint8_t*)0x7fff001feebd = t809;
    *(uint8_t*)0x7fff001feebc = t810;
    *(uint8_t*)0x7fff001feebb = t811;
    *(uint8_t*)0x7fff001feeba = t812;
    *(uint8_t*)0x7fff001feeb9 = t813;
    *(uint64_t*)0x7fff001feeb8 = v14566;

    // 0x1423ee2f8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14579;

    // 0x1423ee311: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fef0f = 0xa5;
    *(uint8_t*)0x7fff001fef0e = 0x54;
    *(uint8_t*)0x7fff001fef0d = 0x83;
    *(uint8_t*)0x7fff001fef0c = 0x4f;
    *(uint8_t*)0x7fff001fef0b = 0x55;
    *(uint8_t*)0x7fff001fef0a = 0x8c;
    *(uint8_t*)0x7fff001fef09 = 0x55;
    *(uint64_t*)0x7fff001fef08 = v14596;

    // 0x1423ee383: mov dword ptr [rbx + r14], r15d
    *(uint32_t*)0x7fff001fee90 = 0x5ba0645b;

    // 0x1423ee51b: movdqu xmmword ptr [r10 + rbx], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x5ba0645b;

    // 0x1423ee52e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001ff008 = v15274;

    // 0x1423ee558: mov qword ptr [rbx + r10], r14
    *(uint64_t*)0x7fff001fee90 = v15330;

    // 0x1423ee5ab: mov qword ptr [r8 + rbx], r10
    *(uint64_t*)0x7fff001fee90 = v15407;

    // 0x1423ee5e1: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x1d0;

    // 0x1423ee674: mov qword ptr [rsi + r9], r10
    *(uint8_t*)0x7fff001fee97 = 0x6a;
    *(uint8_t*)0x7fff001fee96 = 0x4b;
    *(uint8_t*)0x7fff001fee95 = 0x57;
    *(uint8_t*)0x7fff001fee94 = 0xa0;
    *(uint8_t*)0x7fff001fee93 = 0xc5;
    *(uint8_t*)0x7fff001fee92 = 0x6c;
    *(uint8_t*)0x7fff001fee91 = 0x35;
    *(uint64_t*)0x7fff001fee90 = v15632;

    // 0x1423ee682: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1d8;

    // 0x1423ee69f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fef1f = 0x6a;
    *(uint8_t*)0x7fff001fef1e = 0x4b;
    *(uint8_t*)0x7fff001fef1d = 0x57;
    *(uint8_t*)0x7fff001fef1c = 0xa0;
    *(uint8_t*)0x7fff001fef1b = 0xc5;
    *(uint8_t*)0x7fff001fef1a = 0x6c;
    *(uint8_t*)0x7fff001fef19 = 0x35;
    *(uint64_t*)0x7fff001fef18 = v15710;

    // 0x1423ee6b0: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1e0;

    // 0x1423ee6cd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fef27 = 0x6a;
    *(uint8_t*)0x7fff001fef26 = 0x4b;
    *(uint8_t*)0x7fff001fef25 = 0x57;
    *(uint8_t*)0x7fff001fef24 = 0xa0;
    *(uint8_t*)0x7fff001fef23 = 0xc5;
    *(uint8_t*)0x7fff001fef22 = 0x6c;
    *(uint8_t*)0x7fff001fef21 = 0x35;
    *(uint64_t*)0x7fff001fef20 = v15778;

    // 0x1423ee6de: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x1423ee6fb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fef2f = 0x6a;
    *(uint8_t*)0x7fff001fef2e = 0x4b;
    *(uint8_t*)0x7fff001fef2d = 0x57;
    *(uint8_t*)0x7fff001fef2c = 0xa0;
    *(uint8_t*)0x7fff001fef2b = 0xc5;
    *(uint8_t*)0x7fff001fef2a = 0x6c;
    *(uint8_t*)0x7fff001fef29 = 0x35;
    *(uint64_t*)0x7fff001fef28 = v15846;

    // 0x1423ee70e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xb1551000;

    // 0x1423ee72b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x6a;
    *(uint8_t*)0x7fff001fef46 = 0x4b;
    *(uint8_t*)0x7fff001fef45 = 0x57;
    *(uint8_t*)0x7fff001fef44 = 0xa0;
    *(uint8_t*)0x7fff001fef43 = 0xc5;
    *(uint8_t*)0x7fff001fef42 = 0x6c;
    *(uint8_t*)0x7fff001fef41 = 0x35;
    *(uint64_t*)0x7fff001fef40 = v15916;

    // 0x1423ee741: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xb1551000;

    // 0x1423ee75e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fef57 = 0x6a;
    *(uint8_t*)0x7fff001fef56 = 0x4b;
    *(uint8_t*)0x7fff001fef55 = 0x57;
    *(uint8_t*)0x7fff001fef54 = 0xa0;
    *(uint8_t*)0x7fff001fef53 = 0xc5;
    *(uint8_t*)0x7fff001fef52 = 0x6c;
    *(uint8_t*)0x7fff001fef51 = 0x35;
    *(uint64_t*)0x7fff001fef50 = v15988;

    // 0x1423ee76f: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x200;

    // 0x1423ee78c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fef3f = 0x6a;
    *(uint8_t*)0x7fff001fef3e = 0x4b;
    *(uint8_t*)0x7fff001fef3d = 0x57;
    *(uint8_t*)0x7fff001fef3c = 0xa0;
    *(uint8_t*)0x7fff001fef3b = 0xc5;
    *(uint8_t*)0x7fff001fef3a = 0x6c;
    *(uint8_t*)0x7fff001fef39 = 0x35;
    *(uint64_t*)0x7fff001fef38 = v16056;

    // 0x1423ee793: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fef4f = 0xaa;
    *(uint8_t*)0x7fff001fef4e = 0x42;
    *(uint8_t*)0x7fff001fef4d = 0x36;
    *(uint8_t*)0x7fff001fef4c = 0x1c;
    *(uint8_t*)0x7fff001fef4b = 0xb1;
    *(uint8_t*)0x7fff001fef4a = 0x55;
    *(uint8_t*)0x7fff001fef49 = 0x10;
    *(uint64_t*)0x7fff001fef48 = v15933;

    // 0x1423ee7a4: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x208;

    // 0x1423ee7c1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fef5f = 0x6a;
    *(uint8_t*)0x7fff001fef5e = 0x4b;
    *(uint8_t*)0x7fff001fef5d = 0x57;
    *(uint8_t*)0x7fff001fef5c = 0xa0;
    *(uint8_t*)0x7fff001fef5b = 0xc5;
    *(uint8_t*)0x7fff001fef5a = 0x6c;
    *(uint8_t*)0x7fff001fef59 = 0x35;
    *(uint64_t*)0x7fff001fef58 = v16135;

    // 0x1423ee7d2: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x210;

    // 0x1423ee89e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fef37 = 0x6a;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x57;
    *(uint8_t*)0x7fff001fef34 = 0xa0;
    *(uint8_t*)0x7fff001fef33 = 0xc5;
    *(uint8_t*)0x7fff001fef32 = 0x6c;
    *(uint8_t*)0x7fff001fef31 = 0x35;
    *(uint64_t*)0x7fff001fef30 = v16205;

    // 0x1423ee916: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc13a92a5f7c92cfb;

    // 0x1423ee989: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16672;

    // 0x1423ee98d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16562;

    // 0x1423ee99d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v16703;

    // 0x1423ee9c9: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001ff03b = 0x0;

    // 0x1423eea0e: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint32_t*)0x7fff001fefe4 = 0x0;

    // 0x1423eea55: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16929;

    // 0x1423eea6d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16960;

    // 0x1423eead0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x7f;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x1f;
    *(uint8_t*)0x7fff001fef79 = 0xf0;
    *(uint64_t*)0x7fff001fef78 = v14041;

    // 0x1423eeadd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001ff030 = v17099;

    // 0x1423eeb05: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v17153;

    // 0x1423eeb1a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001ff018 = v17176;

    // 0x1423eeb2b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4ce4760847038cbc;

    // 0x1423eeb32: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001ff03c = 0x0;

    // 0x1423eeb72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x666e4baef319ab29;

    // 0x1423eeb78: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001ff03d = 0x0;

    // 0x1423eebb4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf08905bf9edf9d26;

    // 0x1423eebbb: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001ff03e = 0x0;

    // 0x1423eec18: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v17476;

    // 0x1423eec2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x35efac8a84d91e2a;

    // 0x1423eec32: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fefff = 0xca;
    *(uint8_t*)0x7fff001feffe = 0xd4;
    *(uint8_t*)0x7fff001feffd = 0x21;
    *(uint8_t*)0x7fff001feffc = 0x42;
    *(uint8_t*)0x7fff001feffb = 0x4d;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = v17136;

    // 0x1423eec40: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v17532;

    // 0x1423eecb8: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1423eecc2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17683;

    // 0x1423eecdc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4b3dd9905a0acf79;

    // 0x1423eece5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v17724;

    // 0x1423eed28: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1f4d0cd70a05a36f;

    // 0x1423eed2e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001ff03f = 0x0;

    // 0x1423eed74: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd8b29d2ea5f6de5e;

    // 0x1423eed7c: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint32_t*)0x7fff001fefec = 0x0;

    // 0x1423eee09: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001ff01f = 0x33;
    *(uint8_t*)0x7fff001ff01e = 0x10;
    *(uint8_t*)0x7fff001ff01d = 0x14;
    *(uint8_t*)0x7fff001ff01c = 0x64;
    *(uint8_t*)0x7fff001ff01b = 0x71;
    *(uint8_t*)0x7fff001ff01a = 0xd9;
    *(uint8_t*)0x7fff001ff019 = 0x71;
    *(uint64_t*)0x7fff001ff018 = v18094;

    // 0x1423eeea5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v18253;

    // 0x1423eeeb7: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001ff05f = 0x33;
    *(uint8_t*)0x7fff001ff05e = 0x10;
    *(uint8_t*)0x7fff001ff05d = 0x14;
    *(uint8_t*)0x7fff001ff05c = 0x64;
    *(uint8_t*)0x7fff001ff05b = 0x71;
    *(uint8_t*)0x7fff001ff05a = 0xd9;
    *(uint8_t*)0x7fff001ff059 = 0x71;
    *(uint64_t*)0x7fff001ff058 = v18094;

    // 0x1423eeebb: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001ff067 = t814;
    *(uint8_t*)0x7fff001ff066 = t815;
    *(uint8_t*)0x7fff001ff065 = t816;
    *(uint8_t*)0x7fff001ff064 = t817;
    *(uint8_t*)0x7fff001ff063 = t818;
    *(uint8_t*)0x7fff001ff062 = t819;
    *(uint8_t*)0x7fff001ff061 = t820;
    *(uint64_t*)0x7fff001ff060 = v18275;

    // 0x1423eef3e: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001ff08f = t821;
    *(uint8_t*)0x7fff001ff08e = t822;
    *(uint8_t*)0x7fff001ff08d = t823;
    *(uint8_t*)0x7fff001ff08c = t824;
    *(uint8_t*)0x7fff001ff08b = t825;
    *(uint8_t*)0x7fff001ff08a = t826;
    *(uint8_t*)0x7fff001ff089 = t827;
    *(uint64_t*)0x7fff001ff088 = v18427;

    // 0x1423eef59: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v18462;

    // 0x1423eef63: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v18189;

    // 0x1423eef71: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v18516;

    // 0x1423eef8a: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v18551;

    // 0x1423eefa6: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v18586;

    // 0x1423eefc6: mov qword ptr [r13 + 0xa8], rcx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x7f;
    *(uint8_t*)0x7fff001ff104 = 0xff;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x1f;
    *(uint8_t*)0x7fff001ff101 = 0xf0;
    *(uint64_t*)0x7fff001ff100 = v18615;

    // 0x1423ef027: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001ff14f = t828;
    *(uint8_t*)0x7fff001ff14e = t829;
    *(uint8_t*)0x7fff001ff14d = t830;
    *(uint8_t*)0x7fff001ff14c = t831;
    *(uint8_t*)0x7fff001ff14b = t832;
    *(uint8_t*)0x7fff001ff14a = t833;
    *(uint8_t*)0x7fff001ff149 = t834;
    *(uint64_t*)0x7fff001ff148 = v18733;

    // 0x1423ef042: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v18768;

    // 0x1423ef0ac: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001ff15f = t835;
    *(uint8_t*)0x7fff001ff15e = t836;
    *(uint8_t*)0x7fff001ff15d = t837;
    *(uint8_t*)0x7fff001ff15c = t838;
    *(uint8_t*)0x7fff001ff15b = t839;
    *(uint8_t*)0x7fff001ff15a = t840;
    *(uint8_t*)0x7fff001ff159 = t841;
    *(uint64_t*)0x7fff001ff158 = v18912;

    // 0x1423ef0cb: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v18947;

    // 0x1423ef0ea: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint64_t*)0x7fff001ff1a8 = v18982;

    // 0x1423ef106: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v19017;

    // 0x1423ef1aa: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v19246;

    // 0x1423ef1b1: mov qword ptr [r13 + 0x168], rcx
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint64_t*)0x7fff001ff1c0 = v19238;

    // 0x1423ef1b8: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint64_t*)0x7fff001ff1b8 = v19230;

    // 0x1423ef226: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001ff1cf = t842;
    *(uint8_t*)0x7fff001ff1ce = t843;
    *(uint8_t*)0x7fff001ff1cd = t844;
    *(uint8_t*)0x7fff001ff1cc = t845;
    *(uint8_t*)0x7fff001ff1cb = t846;
    *(uint8_t*)0x7fff001ff1ca = t847;
    *(uint8_t*)0x7fff001ff1c9 = t848;
    *(uint64_t*)0x7fff001ff1c8 = v19379;

    // 0x1423ef27e: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff1f7 = 0x99;
    *(uint8_t*)0x7fff001ff1f6 = 0x8a;
    *(uint8_t*)0x7fff001ff1f5 = 0xe5;
    *(uint8_t*)0x7fff001ff1f4 = 0xc0;
    *(uint8_t*)0x7fff001ff1f3 = 0x2c;
    *(uint8_t*)0x7fff001ff1f2 = 0xa7;
    *(uint8_t*)0x7fff001ff1f1 = 0x47;
    *(uint64_t*)0x7fff001ff1f0 = v19476;

    // 0x1423ef2b4: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1ff = 0xa4;
    *(uint8_t*)0x7fff001ff1fe = 0x5b;
    *(uint8_t*)0x7fff001ff1fd = 0xf3;
    *(uint8_t*)0x7fff001ff1fc = 0xab;
    *(uint8_t*)0x7fff001ff1fb = 0x19;
    *(uint8_t*)0x7fff001ff1fa = 0xca;
    *(uint8_t*)0x7fff001ff1f9 = 0x4f;
    *(uint64_t*)0x7fff001ff1f8 = v19528;

    // 0x1423ef305: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff207 = 0xa8;
    *(uint8_t*)0x7fff001ff206 = 0x5a;
    *(uint8_t*)0x7fff001ff205 = 0xe6;
    *(uint8_t*)0x7fff001ff204 = 0x83;
    *(uint8_t*)0x7fff001ff203 = 0xd5;
    *(uint8_t*)0x7fff001ff202 = 0x5c;
    *(uint8_t*)0x7fff001ff201 = 0xf0;
    *(uint64_t*)0x7fff001ff200 = v19589;

    // 0x1403ce438: call 0x14038d18e
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x40;
    *(uint8_t*)0x7fff001ff052 = 0x3c;
    *(uint8_t*)0x7fff001ff051 = 0xe4;
    *(uint64_t*)0x7fff001ff050 = 0x1403ce43d;
```
