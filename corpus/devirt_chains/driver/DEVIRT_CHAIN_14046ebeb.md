# Devirtualized pseudocode — chain driver_14046ebeb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046ebeb` |
| seed | `0xaee3268070a583e7` |
| insns_emulated | `4000` |
| expected_insns | `789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86a5ffbd15cdaae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1053 |
| raw mem_writes | 8609 |
| stmts after lifting | 4598 |
| constant-only writes before fold | 2771 |
| constant-only writes after fold  | 2771 |
| byte-stores coalesced | 384 |
| stmts killed by DCE | 2061 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xd705e45cd4b0149c
   rcx = 0xbfa2b3795ad8fe9c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee88
   rip = 0xb86a5ffbd15cdab0
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v2957 + v2938)
    t3 = (v2938 + v2403)
    t4 = (v3069 & v3067)
    t5 = (v3071 + v3071)
    t6 = (v3086 + v3067)
    t7 = (v3088 - v3078)
    t8 = (v3112 & v3110)
    t9 = (v3096 & v3110)
   t10 = (v3128 >> 0x22)
   t11 = (v3148 >> 0x21)
   t12 = zext<?>(v3157)
   t13 = zext<?>(v3173)
   t14 = zext<?>(v3176)
   t15 = (v3098 & v3110)
   t16 = zext<?>(v3200)
   t17 = zext<?>(v3209)
   t18 = (v3210 << 0x22)
   t19 = (v3218 | v3185)
   t20 = (v3605 ^ v3603)
   t21 = (v3607 * v3603)
   t22 = (v3618 >> 0x3c)
   t23 = (v3627 >> 0x20)
   t24 = (v3629 >> (zext<64>(extract<7:0>(v3620)) & 0x3f))
   t25 = (v3636 ^ v3614)
   t26 = (v3308 ^ v3650)
   t27 = (v3654 * v3650)
   t28 = (v3665 >> 0x3c)
   t29 = (v3674 >> 0x20)
   t30 = (v3676 >> (zext<64>(extract<7:0>(v3667)) & 0x3f))
   t31 = (v3643 * v3603)
   t32 = (v3683 ^ v3661)
   t33 = (v3694 * v3650)
   t34 = (v3701 ^ v3690)
   t35 = (v3714 ^ v3712)
   t36 = (v3716 * v3712)
   t37 = (v3727 >> 0x3c)
   t38 = (v3736 >> 0x20)
   t39 = (v3738 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t40 = (v3752 + v3705)
   t41 = (v3745 ^ v3723)
   t42 = (v3762 * v3712)
   t43 = (v3769 ^ v3690)
   t44 = (v3780 ^ v3773)
   t45 = (v3791 ^ v3789)
   t46 = (v3804 * v3789)
   t47 = (v3815 >> 0x3c)
   t48 = (v3824 >> 0x20)
   t49 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t50 = (v3833 ^ v3811)
   t51 = (v3840 * v3789)
   t52 = (v3847 ^ v3690)
   t53 = (v3858 ^ v3851)
   t54 = (v3860 | v3782)
   t55 = concat(0x0, ((v3894 == 1) ? 0x1 : 0x0))
   t56 = (v3900 ^ v3898)
   t57 = (v3902 * v3898)
   t58 = (v3913 >> 0x3c)
   t59 = (v3922 >> 0x20)
   t60 = (v3924 >> (zext<64>(extract<7:0>(v3915)) & 0x3f))
   t61 = (v3931 ^ v3909)
   t62 = (v3938 * v3898)
   t63 = (v3945 ^ v3690)
   t64 = concat(0x0, ((v3971 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4015)
   t66 = (v4016 * v3754)
   t67 = (v4198 - v4023)
   t68 = (v4211 + 0x287d5)
   t69 = (v4227 + v4023)
   t70 = (v4453 - v4451)
   t71 = (v4463 + v4455)
   t72 = (v4477 ^ v4473)
   t73 = (v4479 * v4473)
   t74 = (v4490 >> 0x3c)
   t75 = (v4499 >> 0x20)
   t76 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t77 = (v4508 ^ v4486)
   t78 = (v4524 ^ v4522)
   t79 = (v4526 * v4522)
   t80 = (v4537 >> 0x3c)
   t81 = (v4546 >> 0x20)
   t82 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t83 = (v4515 * v4473)
   t84 = (v4555 ^ v4533)
   t85 = (v4566 * v4522)
   t86 = (v4562 ^ v4573)
   t87 = (v4586 ^ v4584)
   t88 = (v4588 * v4584)
   t89 = (v4599 >> 0x3c)
   t90 = (v4608 >> 0x20)
   t91 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t92 = (v4624 ^ v4577)
   t93 = (v4617 ^ v4595)
   t94 = (v4633 * v4584)
   t95 = (v4640 ^ v4573)
   t96 = (v4651 ^ v4644)
   t97 = (v4653 | v4626)
   t98 = (v4669 ^ v4667)
   t99 = (v4671 * v4667)
  t100 = (v4682 >> 0x3c)
  t101 = (v4691 >> 0x20)
  t102 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
  t103 = (v4700 ^ v4678)
  t104 = (v4707 * v4667)
  t105 = (v4714 ^ v4573)
  t106 = (v4725 ^ v4718)
  t107 = (v4772 - v4764)
  t108 = (v4727 | v4660)
  t109 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
  t110 = (v4819 ^ v4817)
  t111 = (v4821 * v4817)
  t112 = (v4832 >> 0x3c)
  t113 = (v4841 >> 0x20)
  t114 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
  t115 = zext<?>(v4874)
  t116 = (v4850 ^ v4828)
  t117 = (v4893 * v4817)
  t118 = (v4900 ^ v4573)
  t119 = (v4911 - v4764)
  t120 = (v4924 - v4795)
  t121 = (v4940 + v4932)
  t122 = (v4942 * v4875)
  t123 = (v4795 + v4950)
  t124 = (v4967 - v4764)
  t125 = (v4969 - v4954)
  t126 = (v4987 ^ v4985)
  t127 = (v4989 * v4985)
  t128 = (v5000 >> 0x3c)
  t129 = (v5009 >> 0x20)
  t130 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
  t131 = (v5018 ^ v4996)
  t132 = (v5034 ^ v5032)
  t133 = (v5036 * v5032)
  t134 = (v5047 >> 0x3c)
  t135 = (v5056 >> 0x20)
  t136 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
  t137 = (v5025 * v4985)
  t138 = (v5065 ^ v5043)
  t139 = (v5076 * v5032)
  t140 = (v5072 ^ v5083)
  t141 = (v5096 ^ v5094)
  t142 = (v5098 * v5094)
  t143 = (v5109 >> 0x3c)
  t144 = (v5118 >> 0x20)
  t145 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
  t146 = (v5134 ^ v5087)
  t147 = (v5127 ^ v5105)
  t148 = (v5143 * v5094)
  t149 = (v5150 ^ v5083)
  t150 = (v5161 ^ v5154)
  t151 = (v5163 | v5136)
  t152 = (v5179 ^ v5177)
  t153 = (v5181 * v5177)
  t154 = (v5192 >> 0x3c)
  t155 = (v5201 >> 0x20)
  t156 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t157 = (v5210 ^ v5188)
  t158 = (v5217 * v5177)
  t159 = (v5224 ^ v5083)
  t160 = (v5235 ^ v5228)
  t161 = (v5237 | v5170)
  t162 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
  t163 = (v5305 ^ v5303)
  t164 = (v5307 * v5303)
  t165 = (v5318 >> 0x3c)
  t166 = (v5327 >> 0x20)
  t167 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
  t168 = (v5336 ^ v5314)
  t169 = (v5343 * v5303)
  t170 = (v5350 ^ v5083)
  t171 = (v5372 - v4764)
  t172 = (v5374 - v4795)
  t173 = (v5382 - v4950)
  t174 = (v5406 + v5398)
  t175 = (v5418 + v5416)
  t176 = (v4227 + v5420)
  t177 = (v5447 + v4954)
  t178 = (v5471 + v5463)
  t179 = (v5508 & v5506)
  t180 = (v5510 + v5510)
  t181 = (v5506 + v3067)
  t182 = (v5525 - v5517)
  t183 = (v5545 & v5543)
  t184 = (v5533 & v5543)
  t185 = (v5535 & v5543)
  t186 = (v3067 >> 0x23)
  t187 = zext<?>(v5577)
  t188 = concat(0x0, (((~(v5594) & ~(v5598)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5602)
  t190 = zext<?>(v5618)
  t191 = zext<?>(v5627)
  t192 = zext<?>(v5636)
  t193 = (v5637 << 0x23)
  t194 = (v5645 | v5561)
  t195 = concat(extract<63:8>(v5561), 0x0)
  t196 = concat(extract<63:8>(v5561), 0x98)
  t197 = (v5688 - v5652)
  t198 = (v5681 * v5690)
  t199 = (v4475 - v5652)
  t200 = (v5698 + v5652)
  t201 = (v5702 - v5698)
  t202 = (v5690 - v5698)
  t203 = concat(extract<63:8>(v5698), 0x1)
  t204 = concat(extract<63:8>(v5698), 0x99)
  t205 = (v5821 - v5823)
  t206 = (v5833 + v5823)
  t207 = -(v5849)
  t208 = (v5859 + v5849)
  t209 = (v5900 - v5882)
  t210 = (v5910 + v5914)
  t211 = (v4904 - v4023)
  t212 = (v6131 - v3295)
  t213 = (v6147 + v6139)
  t214 = (v6201 * v5679)
  t215 = (v6157 * v5679)
  t216 = (v6256 * v5679)
  t217 = (v6209 | v6240)
  t218 = (v6336 * v6268)
  t219 = (v6350 - v6344)
  t220 = (v6246 - v6264)
  t221 = (v6382 + v6374)
  t222 = (v6417 * v6410)
  t223 = (v6423 + v6419)
  t224 = (v6425 * v2792)
  t225 = (v6450 - v5882)
  t226 = (v6462 + v5914)
  t227 = (v6528 - v6520)
  t228 = (v6587 + v5354)
  t229 = (v6597 - v6211)
  t230 = (v6615 + v6613)
  t231 = (v6211 + v6191)
  t232 = (v6633 + v6625)
  t233 = (v6668 + v6666)
  t234 = (v6678 + v6670)
  t235 = (v6680 + v6215)
  t236 = (v6715 + v6707)
  t237 = (v6737 + v6264)
  t238 = (v6769 + v6761)
  t239 = (v6771 + v5485)
  t240 = zext<?>(v7593)
  t241 = zext<?>(v7670)
  t242 = zext<?>(v7747)
  t243 = zext<?>(v7900)
  t244 = zext<?>(v8129)
  t245 = zext<?>(v8168)
  t246 = zext<?>(v8245)
  t247 = zext<?>(v8360)
  t248 = zext<?>(v8399)
  t249 = zext<?>(v8438)
  t250 = (v8723 ^ v8572)
  t251 = (v8588 & 0xffffffffffffff00)
  t252 = (v8798 | 0x2)
  t253 = zext<?>(v9626)
  t254 = zext<?>(v9779)
  t255 = zext<?>(v9932)
  t256 = zext<?>(v10199)
  t257 = zext<?>(v10276)
  t258 = zext<?>(v10391)
  t259 = zext<?>(v10430)
  t260 = zext<?>(v10469)
  t261 = zext<?>(v10619)
  t262 = (v10624 ^ v10622)
  t263 = (v10931 * v10929)
  t264 = (v10937 >> 0x20)
  t265 = (v10946 >> 0x3c)
  t266 = (v10939 >> (zext<64>(extract<7:0>(v10948)) & 0x3f))
  t267 = (v10955 ^ v10933)
  t268 = (v10962 * v10929)
  t269 = (v10969 ^ v10927)
  t270 = (v10980 * v10973)
  t271 = (v10986 ^ v10927)
  t272 = (v10988 ^ v10982)
  t273 = (v11002 * v10973)
  t274 = (v11008 ^ v11004)
  t275 = (v11017 * v10973)
  t276 = (v11023 - v11019)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2792)
  t362 = extract<55:48>(v2792)
  t363 = extract<47:40>(v2792)
  t364 = extract<39:32>(v2792)
  t365 = extract<31:24>(v2792)
  t366 = extract<23:16>(v2792)
  t367 = extract<15:8>(v2792)
  t368 = extract<63:56>(v2959)
  t369 = extract<55:48>(v2959)
  t370 = extract<47:40>(v2959)
  t371 = extract<39:32>(v2959)
  t372 = extract<31:24>(v2959)
  t373 = extract<23:16>(v2959)
  t374 = extract<15:8>(v2959)
  t375 = extract<63:56>(v2978)
  t376 = extract<55:48>(v2978)
  t377 = extract<47:40>(v2978)
  t378 = extract<39:32>(v2978)
  t379 = extract<31:24>(v2978)
  t380 = extract<23:16>(v2978)
  t381 = extract<15:8>(v2978)
  t382 = extract<63:56>(v3130)
  t383 = extract<55:48>(v3130)
  t384 = extract<47:40>(v3130)
  t385 = extract<39:32>(v3130)
  t386 = extract<31:24>(v3130)
  t387 = extract<23:16>(v3130)
  t388 = extract<15:8>(v3130)
  t389 = (extract<31:0>(v3150) & 0x152acc97)
  t390 = (v3121 - v3114)
  t391 = extract<31:0>(v3130)
  t392 = (v3173 + zext<?>(v3167))
  t393 = (v3121 - v3185)
  t394 = (v3176 - (v3157 + zext<?>(v3194)))
  t395 = (v3200 + 0x2a95664b)
  t396 = extract<63:56>(v3225)
  t397 = extract<55:48>(v3225)
  t398 = extract<47:40>(v3225)
  t399 = extract<39:32>(v3225)
  t400 = extract<31:24>(v3225)
  t401 = extract<23:16>(v3225)
  t402 = extract<15:8>(v3225)
  t403 = extract<63:56>(v3256)
  t404 = extract<55:48>(v3256)
  t405 = extract<47:40>(v3256)
  t406 = extract<39:32>(v3256)
  t407 = extract<31:24>(v3256)
  t408 = extract<23:16>(v3256)
  t409 = extract<15:8>(v3256)
  t410 = extract<63:56>(v3282)
  t411 = extract<55:48>(v3282)
  t412 = extract<47:40>(v3282)
  t413 = extract<39:32>(v3282)
  t414 = extract<31:24>(v3282)
  t415 = extract<23:16>(v3282)
  t416 = extract<15:8>(v3282)
  t417 = extract<63:56>(v3312)
  t418 = extract<55:48>(v3312)
  t419 = extract<47:40>(v3312)
  t420 = extract<39:32>(v3312)
  t421 = extract<31:24>(v3312)
  t422 = extract<23:16>(v3312)
  t423 = extract<15:8>(v3312)
  t424 = extract<63:56>(v3325)
  t425 = extract<55:48>(v3325)
  t426 = extract<47:40>(v3325)
  t427 = extract<39:32>(v3325)
  t428 = extract<31:24>(v3325)
  t429 = extract<23:16>(v3325)
  t430 = extract<15:8>(v3325)
  t431 = extract<63:56>(v3338)
  t432 = extract<55:48>(v3338)
  t433 = extract<47:40>(v3338)
  t434 = extract<39:32>(v3338)
  t435 = extract<31:24>(v3338)
  t436 = extract<23:16>(v3338)
  t437 = extract<15:8>(v3338)
  t438 = extract<63:56>(v3652)
  t439 = extract<55:48>(v3652)
  t440 = extract<47:40>(v3652)
  t441 = extract<39:32>(v3652)
  t442 = extract<31:24>(v3652)
  t443 = extract<23:16>(v3652)
  t444 = extract<15:8>(v3652)
  t445 = (v3949 - v3956)
  t446 = (extract<31:0>(v3973) & extract<31:0>(v3896))
  t447 = extract<63:56>(v4023)
  t448 = extract<55:48>(v4023)
  t449 = extract<47:40>(v4023)
  t450 = extract<39:32>(v4023)
  t451 = extract<31:24>(v4023)
  t452 = extract<23:16>(v4023)
  t453 = extract<15:8>(v4023)
  t454 = (extract<31:0>(v4815) & 0x1)
  t455 = extract<63:56>(v4875)
  t456 = extract<55:48>(v4875)
  t457 = extract<47:40>(v4875)
  t458 = extract<39:32>(v4875)
  t459 = extract<31:24>(v4874)
  t460 = extract<23:16>(v4874)
  t461 = extract<15:8>(v4874)
  t462 = extract<63:56>(v4764)
  t463 = extract<55:48>(v4764)
  t464 = extract<47:40>(v4764)
  t465 = extract<39:32>(v4764)
  t466 = extract<31:24>(v4764)
  t467 = extract<23:16>(v4764)
  t468 = extract<15:8>(v4764)
  t469 = extract<63:56>(v4954)
  t470 = extract<55:48>(v4954)
  t471 = extract<47:40>(v4954)
  t472 = extract<39:32>(v4954)
  t473 = extract<31:24>(v4954)
  t474 = extract<23:16>(v4954)
  t475 = extract<15:8>(v4954)
  t476 = extract<63:56>(v5354)
  t477 = extract<55:48>(v5354)
  t478 = extract<47:40>(v5354)
  t479 = extract<39:32>(v5354)
  t480 = extract<31:24>(v5354)
  t481 = extract<23:16>(v5354)
  t482 = extract<15:8>(v5354)
  t483 = extract<63:56>(v5420)
  t484 = extract<55:48>(v5420)
  t485 = extract<47:40>(v5420)
  t486 = extract<39:32>(v5420)
  t487 = extract<31:24>(v5420)
  t488 = extract<23:16>(v5420)
  t489 = extract<15:8>(v5420)
  t490 = extract<63:56>(v5485)
  t491 = extract<55:48>(v5485)
  t492 = extract<47:40>(v5485)
  t493 = extract<39:32>(v5485)
  t494 = extract<31:24>(v5485)
  t495 = extract<23:16>(v5485)
  t496 = extract<15:8>(v5485)
  t497 = (extract<31:0>(v5575) & 0x3258898)
  t498 = (v5561 - v5554)
  t499 = (extract<31:0>(v5600) | v5577)
  t500 = (v5554 - v5547)
  t501 = (extract<31:0>(v5568) + zext<?>(v5612))
  t502 = (v5618 - v5602)
  t503 = (v5627 + 0x1192c44c)
  t504 = extract<63:56>(v5493)
  t505 = extract<55:48>(v5493)
  t506 = extract<47:40>(v5493)
  t507 = extract<39:32>(v5493)
  t508 = extract<31:24>(v5493)
  t509 = extract<23:16>(v5493)
  t510 = extract<15:8>(v5493)
  t511 = extract<63:56>(v5752)
  t512 = extract<55:48>(v5752)
  t513 = extract<47:40>(v5752)
  t514 = extract<39:32>(v5752)
  t515 = extract<31:24>(v5752)
  t516 = extract<23:16>(v5752)
  t517 = extract<15:8>(v5752)
  t518 = extract<63:56>(v5941)
  t519 = extract<55:48>(v5941)
  t520 = extract<47:40>(v5941)
  t521 = extract<39:32>(v5941)
  t522 = extract<31:24>(v5941)
  t523 = extract<23:16>(v5941)
  t524 = extract<15:8>(v5941)
  t525 = extract<63:56>(v5845)
  t526 = extract<55:48>(v5845)
  t527 = extract<47:40>(v5845)
  t528 = extract<39:32>(v5845)
  t529 = extract<31:24>(v5845)
  t530 = extract<23:16>(v5845)
  t531 = extract<15:8>(v5845)
  t532 = extract<63:56>(v5863)
  t533 = extract<55:48>(v5863)
  t534 = extract<47:40>(v5863)
  t535 = extract<39:32>(v5863)
  t536 = extract<31:24>(v5863)
  t537 = extract<23:16>(v5863)
  t538 = extract<15:8>(v5863)
  t539 = extract<63:56>(v6215)
  t540 = extract<55:48>(v6215)
  t541 = extract<47:40>(v6215)
  t542 = extract<39:32>(v6215)
  t543 = extract<31:24>(v6215)
  t544 = extract<23:16>(v6215)
  t545 = extract<15:8>(v6215)
  t546 = extract<63:56>(v6279)
  t547 = extract<55:48>(v6279)
  t548 = extract<47:40>(v6279)
  t549 = extract<39:32>(v6279)
  t550 = extract<31:24>(v6279)
  t551 = extract<23:16>(v6279)
  t552 = extract<15:8>(v6279)
  t553 = extract<63:56>(v6433)
  t554 = extract<55:48>(v6433)
  t555 = extract<47:40>(v6433)
  t556 = extract<39:32>(v6433)
  t557 = extract<31:24>(v6433)
  t558 = extract<23:16>(v6433)
  t559 = extract<15:8>(v6433)
  t560 = extract<63:56>(v6466)
  t561 = extract<55:48>(v6466)
  t562 = extract<47:40>(v6466)
  t563 = extract<39:32>(v6466)
  t564 = extract<31:24>(v6466)
  t565 = extract<23:16>(v6466)
  t566 = extract<15:8>(v6466)
  t567 = extract<63:56>(v6499)
  t568 = extract<55:48>(v6499)
  t569 = extract<47:40>(v6499)
  t570 = extract<39:32>(v6499)
  t571 = extract<31:24>(v6499)
  t572 = extract<23:16>(v6499)
  t573 = extract<15:8>(v6499)
  t574 = extract<63:56>(v6568)
  t575 = extract<55:48>(v6568)
  t576 = extract<47:40>(v6568)
  t577 = extract<39:32>(v6568)
  t578 = extract<31:24>(v6568)
  t579 = extract<23:16>(v6568)
  t580 = extract<15:8>(v6568)
  t581 = extract<63:56>(v6647)
  t582 = extract<55:48>(v6647)
  t583 = extract<47:40>(v6647)
  t584 = extract<39:32>(v6647)
  t585 = extract<31:24>(v6647)
  t586 = extract<23:16>(v6647)
  t587 = extract<15:8>(v6647)
  t588 = extract<63:56>(v6688)
  t589 = extract<55:48>(v6688)
  t590 = extract<47:40>(v6688)
  t591 = extract<39:32>(v6688)
  t592 = extract<31:24>(v6688)
  t593 = extract<23:16>(v6688)
  t594 = extract<15:8>(v6688)
  t595 = extract<63:56>(v6813)
  t596 = extract<55:48>(v6813)
  t597 = extract<47:40>(v6813)
  t598 = extract<39:32>(v6813)
  t599 = extract<31:24>(v6813)
  t600 = extract<23:16>(v6813)
  t601 = extract<15:8>(v6813)
  t602 = extract<63:56>(v6819)
  t603 = extract<55:48>(v6819)
  t604 = extract<47:40>(v6819)
  t605 = extract<39:32>(v6819)
  t606 = extract<31:24>(v6819)
  t607 = extract<23:16>(v6819)
  t608 = extract<15:8>(v6819)
  t609 = extract<63:56>(v6825)
  t610 = extract<55:48>(v6825)
  t611 = extract<47:40>(v6825)
  t612 = extract<39:32>(v6825)
  t613 = extract<31:24>(v6825)
  t614 = extract<23:16>(v6825)
  t615 = extract<15:8>(v6825)
  t616 = extract<63:56>(v6833)
  t617 = extract<55:48>(v6833)
  t618 = extract<47:40>(v6833)
  t619 = extract<39:32>(v6833)
  t620 = extract<31:24>(v6833)
  t621 = extract<23:16>(v6833)
  t622 = extract<15:8>(v6833)
  t623 = extract<63:56>(v6845)
  t624 = extract<55:48>(v6845)
  t625 = extract<47:40>(v6845)
  t626 = extract<39:32>(v6845)
  t627 = extract<31:24>(v6845)
  t628 = extract<23:16>(v6845)
  t629 = extract<15:8>(v6845)
  t630 = extract<63:56>(v7113)
  t631 = extract<55:48>(v7113)
  t632 = extract<47:40>(v7113)
  t633 = extract<39:32>(v7113)
  t634 = extract<31:24>(v7113)
  t635 = extract<23:16>(v7113)
  t636 = extract<15:8>(v7113)
  t637 = extract<63:56>(v7160)
  t638 = extract<55:48>(v7160)
  t639 = extract<47:40>(v7160)
  t640 = extract<39:32>(v7160)
  t641 = extract<31:24>(v7160)
  t642 = extract<23:16>(v7160)
  t643 = extract<15:8>(v7160)
  t644 = extract<63:56>(v6863)
  t645 = extract<55:48>(v6863)
  t646 = extract<47:40>(v6863)
  t647 = extract<39:32>(v6863)
  t648 = extract<31:24>(v6863)
  t649 = extract<23:16>(v6863)
  t650 = extract<15:8>(v6863)
  t651 = extract<63:56>(v6843)
  t652 = extract<55:48>(v6843)
  t653 = extract<47:40>(v6843)
  t654 = extract<39:32>(v6843)
  t655 = extract<31:24>(v6843)
  t656 = extract<23:16>(v6843)
  t657 = extract<15:8>(v6843)
  t658 = extract<63:56>(v7238)
  t659 = extract<55:48>(v7238)
  t660 = extract<47:40>(v7238)
  t661 = extract<39:32>(v7238)
  t662 = extract<31:24>(v7238)
  t663 = extract<23:16>(v7238)
  t664 = extract<15:8>(v7238)
  t665 = extract<63:56>(v6847)
  t666 = extract<55:48>(v6847)
  t667 = extract<47:40>(v6847)
  t668 = extract<39:32>(v6847)
  t669 = extract<31:24>(v6847)
  t670 = extract<23:16>(v6847)
  t671 = extract<15:8>(v6847)
  t672 = extract<63:56>(v6849)
  t673 = extract<55:48>(v6849)
  t674 = extract<47:40>(v6849)
  t675 = extract<39:32>(v6849)
  t676 = extract<31:24>(v6849)
  t677 = extract<23:16>(v6849)
  t678 = extract<15:8>(v6849)
  t679 = extract<63:56>(v6855)
  t680 = extract<55:48>(v6855)
  t681 = extract<47:40>(v6855)
  t682 = extract<39:32>(v6855)
  t683 = extract<31:24>(v6855)
  t684 = extract<23:16>(v6855)
  t685 = extract<15:8>(v6855)
  t686 = extract<63:56>(v7235)
  t687 = extract<55:48>(v7235)
  t688 = extract<47:40>(v7235)
  t689 = extract<39:32>(v7235)
  t690 = extract<31:24>(v7235)
  t691 = extract<23:16>(v7235)
  t692 = extract<15:8>(v7235)
  t693 = extract<63:56>(v6865)
  t694 = extract<55:48>(v6865)
  t695 = extract<47:40>(v6865)
  t696 = extract<39:32>(v6865)
  t697 = extract<31:24>(v6865)
  t698 = extract<23:16>(v6865)
  t699 = extract<15:8>(v6865)
  t700 = extract<63:56>(v6869)
  t701 = extract<55:48>(v6869)
  t702 = extract<47:40>(v6869)
  t703 = extract<39:32>(v6869)
  t704 = extract<31:24>(v6869)
  t705 = extract<23:16>(v6869)
  t706 = extract<15:8>(v6869)
  t707 = concat(v6926, v6927, v6928, v6929, v6930, v6931, v6932, v6933, v6907, v6908, v6909, v6910, v6911, v6912, v6913, v6914)
  t708 = concat(v6956, v6957, v6958, v6959, v6960, v6961, v6962, v6963, v6937, v6938, v6939, v6940, v6941, v6942, v6943, v6944)
  t709 = concat(v6997, v6998, v6999, v7000, v7001, v7002, v7003, v7004, v6986, v6987, v6988, v6989, v6990, v6991, v6992, v6993)
  t710 = concat(v7103, v7104, v7105, v7106, v7107, v7108, v7109, v7110, v7065, v7066, v7067, v7068, v7069, v7070, v7071, v7072)
  t711 = concat(v7293, v7294, v7295, v7296, v7297, v7298, v7299, v7300, v7282, v7283, v7284, v7285, v7286, v7287, v7288, v7289)
  t712 = concat(v7315, v7316, v7317, v7318, v7319, v7320, v7321, v7322, v7304, v7305, v7306, v7307, v7308, v7309, v7310, v7311)
  t713 = concat(v7356, v7357, v7358, v7359, v7360, v7361, v7362, v7363, v7337, v7338, v7339, v7340, v7341, v7342, v7343, v7344)
  t714 = concat(v7416, v7417, v7418, v7419, v7420, v7421, v7422, v7423, v7397, v7398, v7399, v7400, v7401, v7402, v7403, v7404)
  t715 = concat(v7446, v7447, v7448, v7449, v7450, v7451, v7452, v7453, v7427, v7428, v7429, v7430, v7431, v7432, v7433, v7434)
  t716 = concat(v7457, v7458, v7459, v7460, v7461, v7462, v7463, v7464, v7438, v7439, v7440, v7441, v7442, v7443, v7444, v7445)
  t717 = extract<63:56>(v8582)
  t718 = extract<55:48>(v8582)
  t719 = extract<47:40>(v8582)
  t720 = extract<39:32>(v8582)
  t721 = extract<31:24>(v8582)
  t722 = extract<23:16>(v8582)
  t723 = extract<15:8>(v8582)
  t724 = extract<63:56>(v8574)
  t725 = extract<55:48>(v8574)
  t726 = extract<47:40>(v8574)
  t727 = extract<39:32>(v8574)
  t728 = extract<31:24>(v8574)
  t729 = extract<23:16>(v8574)
  t730 = extract<15:8>(v8574)
  t731 = extract<63:56>(v8576)
  t732 = extract<55:48>(v8576)
  t733 = extract<47:40>(v8576)
  t734 = extract<39:32>(v8576)
  t735 = extract<31:24>(v8576)
  t736 = extract<23:16>(v8576)
  t737 = extract<15:8>(v8576)
  t738 = extract<63:56>(v8586)
  t739 = extract<55:48>(v8586)
  t740 = extract<47:40>(v8586)
  t741 = extract<39:32>(v8586)
  t742 = extract<31:24>(v8586)
  t743 = extract<23:16>(v8586)
  t744 = extract<15:8>(v8586)
  t745 = extract<63:56>(v8584)
  t746 = extract<55:48>(v8584)
  t747 = extract<47:40>(v8584)
  t748 = extract<39:32>(v8584)
  t749 = extract<31:24>(v8584)
  t750 = extract<23:16>(v8584)
  t751 = extract<15:8>(v8584)
  t752 = extract<63:56>(v8725)
  t753 = extract<55:48>(v8725)
  t754 = extract<47:40>(v8725)
  t755 = extract<39:32>(v8725)
  t756 = extract<31:24>(v8725)
  t757 = extract<23:16>(v8725)
  t758 = extract<15:8>(v8725)
  t759 = extract<63:56>(v8588)
  t760 = extract<55:48>(v8588)
  t761 = extract<47:40>(v8588)
  t762 = extract<39:32>(v8588)
  t763 = extract<31:24>(v8588)
  t764 = extract<23:16>(v8588)
  t765 = extract<15:8>(v8588)
  t766 = extract<63:56>(v8572)
  t767 = extract<55:48>(v8572)
  t768 = extract<47:40>(v8572)
  t769 = extract<39:32>(v8572)
  t770 = extract<31:24>(v8572)
  t771 = extract<23:16>(v8572)
  t772 = extract<15:8>(v8572)
  t773 = extract<63:56>(v8805)
  t774 = extract<55:48>(v8805)
  t775 = extract<47:40>(v8805)
  t776 = extract<39:32>(v8805)
  t777 = extract<31:24>(v8805)
  t778 = extract<23:16>(v8805)
  t779 = extract<15:8>(v8805)
  t780 = extract<63:56>(v8846)
  t781 = extract<55:48>(v8846)
  t782 = extract<47:40>(v8846)
  t783 = extract<39:32>(v8846)
  t784 = extract<31:24>(v8846)
  t785 = extract<23:16>(v8846)
  t786 = extract<15:8>(v8846)
  t787 = extract<63:56>(v8858)
  t788 = extract<55:48>(v8858)
  t789 = extract<47:40>(v8858)
  t790 = extract<39:32>(v8858)
  t791 = extract<31:24>(v8858)
  t792 = extract<23:16>(v8858)
  t793 = extract<15:8>(v8858)
  t794 = extract<63:56>(v8866)
  t795 = extract<55:48>(v8866)
  t796 = extract<47:40>(v8866)
  t797 = extract<39:32>(v8866)
  t798 = extract<31:24>(v8866)
  t799 = extract<23:16>(v8866)
  t800 = extract<15:8>(v8866)
  t801 = extract<63:56>(v8896)
  t802 = extract<55:48>(v8896)
  t803 = extract<47:40>(v8896)
  t804 = extract<39:32>(v8896)
  t805 = extract<31:24>(v8896)
  t806 = extract<23:16>(v8896)
  t807 = extract<15:8>(v8896)
  t808 = extract<63:56>(v8880)
  t809 = extract<55:48>(v8880)
  t810 = extract<47:40>(v8880)
  t811 = extract<39:32>(v8880)
  t812 = extract<31:24>(v8880)
  t813 = extract<23:16>(v8880)
  t814 = extract<15:8>(v8880)
  t815 = extract<63:56>(v8882)
  t816 = extract<55:48>(v8882)
  t817 = extract<47:40>(v8882)
  t818 = extract<39:32>(v8882)
  t819 = extract<31:24>(v8882)
  t820 = extract<23:16>(v8882)
  t821 = extract<15:8>(v8882)
  t822 = extract<63:56>(v8888)
  t823 = extract<55:48>(v8888)
  t824 = extract<47:40>(v8888)
  t825 = extract<39:32>(v8888)
  t826 = extract<31:24>(v8888)
  t827 = extract<23:16>(v8888)
  t828 = extract<15:8>(v8888)
  t829 = extract<63:56>(v9268)
  t830 = extract<55:48>(v9268)
  t831 = extract<47:40>(v9268)
  t832 = extract<39:32>(v9268)
  t833 = extract<31:24>(v9268)
  t834 = extract<23:16>(v9268)
  t835 = extract<15:8>(v9268)
  t836 = extract<63:56>(v8898)
  t837 = extract<55:48>(v8898)
  t838 = extract<47:40>(v8898)
  t839 = extract<39:32>(v8898)
  t840 = extract<31:24>(v8898)
  t841 = extract<23:16>(v8898)
  t842 = extract<15:8>(v8898)
  t843 = extract<63:56>(v8902)
  t844 = extract<55:48>(v8902)
  t845 = extract<47:40>(v8902)
  t846 = extract<39:32>(v8902)
  t847 = extract<31:24>(v8902)
  t848 = extract<23:16>(v8902)
  t849 = extract<15:8>(v8902)
  t850 = concat(v8959, v8960, v8961, v8962, v8963, v8964, v8965, v8966, v8940, v8941, v8942, v8943, v8944, v8945, v8946, v8947)
  t851 = concat(v9030, v9031, v9032, v9033, v9034, v9035, v9036, v9037, v9019, v9020, v9021, v9022, v9023, v9024, v9025, v9026)
  t852 = concat(v9136, v9137, v9138, v9139, v9140, v9141, v9142, v9143, v9098, v9099, v9100, v9101, v9102, v9103, v9104, v9105)
  t853 = concat(v9348, v9349, v9350, v9351, v9352, v9353, v9354, v9355, v9337, v9338, v9339, v9340, v9341, v9342, v9343, v9344)
  t854 = concat(v9389, v9390, v9391, v9392, v9393, v9394, v9395, v9396, v9370, v9371, v9372, v9373, v9374, v9375, v9376, v9377)
  t855 = concat(v9449, v9450, v9451, v9452, v9453, v9454, v9455, v9456, v9430, v9431, v9432, v9433, v9434, v9435, v9436, v9437)
  t856 = concat(v9479, v9480, v9481, v9482, v9483, v9484, v9485, v9486, v9460, v9461, v9462, v9463, v9464, v9465, v9466, v9467)
  t857 = concat(v9490, v9491, v9492, v9493, v9494, v9495, v9496, v9497, v9471, v9472, v9473, v9474, v9475, v9476, v9477, v9478)
  t858 = extract<31:0>(v8902)
  t859 = extract<63:56>(v10605)
  t860 = extract<55:48>(v10605)
  t861 = extract<47:40>(v10605)
  t862 = extract<39:32>(v10605)
  t863 = extract<31:24>(v10605)
  t864 = extract<23:16>(v10605)
  t865 = extract<15:8>(v10605)
  t866 = extract<63:56>(v10607)
  t867 = extract<55:48>(v10607)
  t868 = extract<47:40>(v10607)
  t869 = extract<39:32>(v10607)
  t870 = extract<31:24>(v10607)
  t871 = extract<23:16>(v10607)
  t872 = extract<15:8>(v10607)
  t873 = extract<63:56>(v10617)
  t874 = extract<55:48>(v10617)
  t875 = extract<47:40>(v10617)
  t876 = extract<39:32>(v10617)
  t877 = extract<31:24>(v10617)
  t878 = extract<23:16>(v10617)
  t879 = extract<15:8>(v10617)
  t880 = extract<63:56>(v10615)
  t881 = extract<55:48>(v10615)
  t882 = extract<47:40>(v10615)
  t883 = extract<39:32>(v10615)
  t884 = extract<31:24>(v10615)
  t885 = extract<23:16>(v10615)
  t886 = extract<15:8>(v10615)
  t887 = extract<63:56>(v10626)
  t888 = extract<55:48>(v10626)
  t889 = extract<47:40>(v10626)
  t890 = extract<39:32>(v10626)
  t891 = extract<31:24>(v10626)
  t892 = extract<23:16>(v10626)
  t893 = extract<15:8>(v10626)
  t894 = extract<63:56>(v10620)
  t895 = extract<55:48>(v10620)
  t896 = extract<47:40>(v10620)
  t897 = extract<39:32>(v10620)
  t898 = extract<63:56>(v10853)
  t899 = extract<55:48>(v10853)
  t900 = extract<47:40>(v10853)
  t901 = extract<39:32>(v10853)
  t902 = extract<7:0>(v11019)
  t903 = (0x2 * extract<7:0>(v11019))
  t904 = (0x3 * extract<7:0>(v11019))
  t905 = (0x4 * extract<7:0>(v11019))
  t906 = (0x5 * extract<7:0>(v11019))
  t907 = (0x6 * extract<7:0>(v11019))
  t908 = (0x7 * extract<7:0>(v11019))
  t909 = (0x8 * extract<7:0>(v11019))
  t910 = (0x9 * extract<7:0>(v11019))
  t911 = (0xa * extract<7:0>(v11019))
  t912 = (0xb * extract<7:0>(v11019))
  t913 = (0xc * extract<7:0>(v11019))
  t914 = (0xd * extract<7:0>(v11019))
  t915 = (0xe * extract<7:0>(v11019))
  t916 = (0xf * extract<7:0>(v11019))
  t917 = (0x10 * extract<7:0>(v11019))
  t918 = (0x11 * extract<7:0>(v11019))
  t919 = (0x12 * extract<7:0>(v11019))
  t920 = (0x13 * extract<7:0>(v11019))
  t921 = (0x14 * extract<7:0>(v11019))
  t922 = (0x15 * extract<7:0>(v11019))
  t923 = (0x16 * extract<7:0>(v11019))
  t924 = (0x17 * extract<7:0>(v11019))
  t925 = (0x18 * extract<7:0>(v11019))
  t926 = (0x19 * extract<7:0>(v11019))
  t927 = (0x1a * extract<7:0>(v11019))
  t928 = (0x1b * extract<7:0>(v11019))
  t929 = (0x1c * extract<7:0>(v11019))
  t930 = (0x1d * extract<7:0>(v11019))
  t931 = (0x1e * extract<7:0>(v11019))
  t932 = (0x1f * extract<7:0>(v11019))
  t933 = (0x20 * extract<7:0>(v11019))
  t934 = (0x21 * extract<7:0>(v11019))
  t935 = (0x22 * extract<7:0>(v11019))
  t936 = (0x23 * extract<7:0>(v11019))
  t937 = (0x24 * extract<7:0>(v11019))
  t938 = (0x25 * extract<7:0>(v11019))
  t939 = (0x26 * extract<7:0>(v11019))
  t940 = (0x27 * extract<7:0>(v11019))
  t941 = (0x28 * extract<7:0>(v11019))
  t942 = (0x29 * extract<7:0>(v11019))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f5b5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aed36c: mov rbp, rsp
    rbp = v2770;

    // 0x142aed376: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142aed37e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142aed38d: mov rax, rdx
    rax = v2796;

    // 0x142aed390: mov r10, rdx
    r10 = v2796;

    // 0x142aed393: sub rax, r9
    rax = t1;

    // 0x142aed3c4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142aed3f9: mov rcx, rsi
    rcx = v2910;

    // 0x142aed3fc: or rcx, rdx
    rcx = v2852;

    // 0x142aed3ff: imul rcx, rax
    rcx = v2802;

    // 0x142aed414: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142aed419: add rsi, rax
    rsi = t2;

    // 0x142aed420: add rax, qword ptr [r12 + 0x150]
    rax = t3;

    // 0x142aed45f: mov rax, r8
    rax = v2865;

    // 0x142aed475: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x142aed487: and r8, r15
    r8 = t4;

    // 0x142aed48a: add r8, r8
    r8 = t5;

    // 0x142aed497: add rdi, r15
    rdi = t6;

    // 0x142aed49a: mov r10, rdi
    r10 = v3088;

    // 0x142aed49d: sub rdi, r8
    rdi = t7;

    // 0x142aed4ae: mov r11, r15
    r11 = v3067;

    // 0x142aed4b1: and r11, r8
    r11 = t8;

    // 0x142aed4b4: and r10, r8
    r10 = t9;

    // 0x142aed4b7: mov r14, r15
    r14 = v3067;

    // 0x142aed4ba: shr r14, 0x22
    r14 = t10;

    // 0x142aed4c5: mov rbx, r15
    rbx = v3067;

    // 0x142aed4c8: shr rbx, 0x21
    rbx = t11;

    // 0x142aed4cc: and ebx, 0x152acc97
    rbx = t12;

    // 0x142aed4d5: mov r11d, r14d
    r11 = t13;

    // 0x142aed4d8: adc r11d, 0
    r11 = t14;

    // 0x142aed4dc: and rdi, r8
    rdi = t15;

    // 0x142aed4e2: sbb r11d, ebx
    r11 = t16;

    // 0x142aed4e5: add r11d, 0x2a95664b
    r11 = t17;

    // 0x142aed4ec: shl r11, 0x22
    r11 = t18;

    // 0x142aed4f0: or r11, rdi
    r11 = t19;

    // 0x142aed4fa: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x142aed502: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142aed51a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x142aed526: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142aed535: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x142aed53d: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142aed545: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142aed554: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142aed563: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142aed5d4: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3438;

    // 0x142aed636: add rcx, rsi
    rcx = v3561;

    // 0x142aed647: mov rdi, r10
    rdi = v3308;

    // 0x142aed64a: xor rdi, rsi
    rdi = t20;

    // 0x142aed64d: imul rdi, rsi
    rdi = t21;

    // 0x142aed651: mov rcx, rdi
    rcx = v3614;

    // 0x142aed654: shr rcx, 0x3c
    rcx = t22;

    // 0x142aed658: mov rax, rdi
    rax = v3614;

    // 0x142aed65b: shr rax, 0x20
    rax = t23;

    // 0x142aed65f: shr rax, cl
    rax = t24;

    // 0x142aed662: xor rax, rdi
    rax = t25;

    // 0x142aed66f: mov r9, r10
    r9 = v3308;

    // 0x142aed672: xor r10, rdi
    r10 = t26;

    // 0x142aed675: imul r10, rdi
    r10 = t27;

    // 0x142aed679: mov rcx, r10
    rcx = v3661;

    // 0x142aed67c: shr rcx, 0x3c
    rcx = t28;

    // 0x142aed680: mov r8, r10
    r8 = v3661;

    // 0x142aed683: shr r8, 0x20
    r8 = t29;

    // 0x142aed687: shr r8, cl
    r8 = t30;

    // 0x142aed68a: imul rax, rsi
    rax = t31;

    // 0x142aed68e: xor r8, r10
    r8 = t32;

    // 0x142aed691: imul r8, rdi
    r8 = t33;

    // 0x142aed695: xor r8, rax
    r8 = t34;

    // 0x142aed6a2: mov r10, r9
    r10 = v3652;

    // 0x142aed6a5: xor r10, rsi
    r10 = t35;

    // 0x142aed6a8: imul r10, rsi
    r10 = t36;

    // 0x142aed6ac: mov rcx, r10
    rcx = v3723;

    // 0x142aed6af: shr rcx, 0x3c
    rcx = t37;

    // 0x142aed6b3: mov rbx, r10
    rbx = v3723;

    // 0x142aed6b6: shr rbx, 0x20
    rbx = t38;

    // 0x142aed6ba: shr rbx, cl
    rbx = t39;

    // 0x142aed6c7: add rdi, r8
    rdi = t40;

    // 0x142aed6ca: xor rbx, r10
    rbx = t41;

    // 0x142aed6cd: imul rbx, rsi
    rbx = t42;

    // 0x142aed6d1: xor rbx, rax
    rbx = t43;

    // 0x142aed6de: xor rsi, rbx
    rsi = t44;

    // 0x142aed6eb: mov r10, r9
    r10 = v3652;

    // 0x142aed6f5: xor r10, r8
    r10 = t45;

    // 0x142aed6f8: imul r10, r8
    r10 = t46;

    // 0x142aed6fc: mov rcx, r10
    rcx = v3811;

    // 0x142aed6ff: shr rcx, 0x3c
    rcx = t47;

    // 0x142aed703: mov rbx, r10
    rbx = v3811;

    // 0x142aed706: shr rbx, 0x20
    rbx = t48;

    // 0x142aed70a: shr rbx, cl
    rbx = t49;

    // 0x142aed70d: xor rbx, r10
    rbx = t50;

    // 0x142aed710: imul rbx, r8
    rbx = t51;

    // 0x142aed714: xor rbx, rax
    rbx = t52;

    // 0x142aed721: xor rcx, rbx
    rcx = t53;

    // 0x142aed72e: or rcx, rsi
    rcx = t54;

    // 0x142aed731: sete bl
    rbx = t55;

    // 0x142aed73e: mov r8, r9
    r8 = v3652;

    // 0x142aed741: xor r8, rsi
    r8 = t56;

    // 0x142aed744: imul r8, rsi
    r8 = t57;

    // 0x142aed748: mov rcx, r8
    rcx = v3909;

    // 0x142aed74b: shr rcx, 0x3c
    rcx = t58;

    // 0x142aed74f: mov r10, r8
    r10 = v3909;

    // 0x142aed752: shr r10, 0x20
    r10 = t59;

    // 0x142aed756: shr r10, cl
    r10 = t60;

    // 0x142aed759: xor r10, r8
    r10 = t61;

    // 0x142aed75c: imul r10, rsi
    r10 = t62;

    // 0x142aed760: xor r10, rax
    r10 = t63;

    // 0x142aed773: sete r13b
    r13 = t64;

    // 0x142aed781: mov r8, r14
    r8 = v3310;

    // 0x142aed784: xor r8, rax
    r8 = v3975;

    // 0x142aed78b: mov rcx, r8
    rcx = v3986;

    // 0x142aed792: mov rsi, r8
    rsi = v3986;

    // 0x142aed79c: and r13d, ebx
    r13 = t65;

    // 0x142aed79f: imul r13, rdi
    r13 = t66;

    // 0x142aed7b4: mov r8, r14
    r8 = v3310;

    // 0x142aed7b7: xor r8, rdi
    r8 = v4038;

    // 0x142aed7be: mov rcx, r8
    rcx = v4049;

    // 0x142aed7c5: mov rax, r8
    rax = v4049;

    // 0x142aed7e3: mov r8, r14
    r8 = v3310;

    // 0x142aed7e6: xor r8, rdi
    r8 = v4096;

    // 0x142aed7ed: mov rcx, r8
    rcx = v4107;

    // 0x142aed7f4: mov r10, r8
    r10 = v4107;

    // 0x142aed822: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x142aed846: sub r9, r13
    r9 = t67;

    // 0x142aed849: add r9, 0x287d5
    r9 = t68;

    // 0x142aed850: imul r9, rax
    r9 = v4219;

    // 0x142aed872: mov r8, r14
    r8 = v3310;

    // 0x142aed875: xor r8, rdi
    r8 = v4251;

    // 0x142aed87c: mov rcx, r8
    rcx = v4273;

    // 0x142aed883: mov r10, r8
    r10 = v4273;

    // 0x142aed8cb: mov rdi, r14
    rdi = v3310;

    // 0x142aed8ce: xor rdi, rdx
    rdi = v4371;

    // 0x142aed8d5: mov rcx, rdi
    rcx = v4382;

    // 0x142aed8dc: mov r8, rdi
    r8 = v4382;

    // 0x142aed8fb: lea r14, [r9 + r13]
    r14 = t69;

    // 0x142aed8ff: mov rcx, r8
    rcx = v4422;

    // 0x142aed902: sub rcx, r14
    rcx = t70;

    // 0x142aed90f: add rbx, rcx
    rbx = t71;

    // 0x142aed91c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3282;

    // 0x142aed923: mov rdx, r12
    rdx = v4475;

    // 0x142aed926: xor rdx, rdi
    rdx = t72;

    // 0x142aed929: imul rdx, rdi
    rdx = t73;

    // 0x142aed92d: mov rcx, rdx
    rcx = v4486;

    // 0x142aed930: shr rcx, 0x3c
    rcx = t74;

    // 0x142aed934: mov rsi, rdx
    rsi = v4486;

    // 0x142aed937: shr rsi, 0x20
    rsi = t75;

    // 0x142aed93b: shr rsi, cl
    rsi = t76;

    // 0x142aed93e: xor rsi, rdx
    rsi = t77;

    // 0x142aed94b: mov r10, r12
    r10 = v4475;

    // 0x142aed94e: xor r10, r8
    r10 = t78;

    // 0x142aed951: imul r10, r8
    r10 = t79;

    // 0x142aed955: mov rcx, r10
    rcx = v4533;

    // 0x142aed958: shr rcx, 0x3c
    rcx = t80;

    // 0x142aed95c: mov rdx, r10
    rdx = v4533;

    // 0x142aed95f: shr rdx, 0x20
    rdx = t81;

    // 0x142aed963: shr rdx, cl
    rdx = t82;

    // 0x142aed966: imul rsi, rdi
    rsi = t83;

    // 0x142aed96a: xor rdx, r10
    rdx = t84;

    // 0x142aed96d: imul rdx, r8
    rdx = t85;

    // 0x142aed971: xor rsi, rdx
    rsi = t86;

    // 0x142aed97e: mov r8, r12
    r8 = v4475;

    // 0x142aed981: xor r8, rdi
    r8 = t87;

    // 0x142aed984: imul r8, rdi
    r8 = t88;

    // 0x142aed988: mov rcx, r8
    rcx = v4595;

    // 0x142aed98b: shr rcx, 0x3c
    rcx = t89;

    // 0x142aed98f: mov r10, r8
    r10 = v4595;

    // 0x142aed992: shr r10, 0x20
    r10 = t90;

    // 0x142aed996: shr r10, cl
    r10 = t91;

    // 0x142aed9a3: xor rcx, rsi
    rcx = t92;

    // 0x142aed9a6: xor r10, r8
    r10 = t93;

    // 0x142aed9a9: imul r10, rdi
    r10 = t94;

    // 0x142aed9ad: xor r10, rdx
    r10 = t95;

    // 0x142aed9ba: xor rsi, r10
    rsi = t96;

    // 0x142aed9bd: or rsi, rcx
    rsi = t97;

    // 0x142aed9ca: mov r8, r12
    r8 = v4475;

    // 0x142aed9cd: xor r8, rdi
    r8 = t98;

    // 0x142aed9d0: imul r8, rdi
    r8 = t99;

    // 0x142aed9d4: mov rcx, r8
    rcx = v4678;

    // 0x142aed9d7: shr rcx, 0x3c
    rcx = t100;

    // 0x142aed9db: mov r10, r8
    r10 = v4678;

    // 0x142aed9de: shr r10, 0x20
    r10 = t101;

    // 0x142aed9e2: shr r10, cl
    r10 = t102;

    // 0x142aed9e5: xor r10, r8
    r10 = t103;

    // 0x142aed9e8: imul r10, rdi
    r10 = t104;

    // 0x142aed9ec: xor r10, rdx
    r10 = t105;

    // 0x142aed9f9: xor rcx, r10
    rcx = t106;

    // 0x142aed9fc: mov rdi, rbx
    rdi = v4465;

    // 0x142aeda0a: mov rax, qword ptr [rbp - 0x18]
    rax = v2852;

    // 0x142aeda14: mov rbx, r14
    rbx = v4451;

    // 0x142aeda17: add rbx, rdi
    rbx = v4762;

    // 0x142aeda24: sub rdi, rbx
    rdi = t107;

    // 0x142aeda32: imul rdi, r8
    rdi = v4774;

    // 0x142aeda39: or rcx, rsi
    rcx = t108;

    // 0x142aeda3c: sete r8b
    r8 = t109;

    // 0x142aeda40: mov r14, r8
    r14 = v4813;

    // 0x142aeda4d: mov r10, r12
    r10 = v4475;

    // 0x142aeda50: xor r10, rsi
    r10 = t110;

    // 0x142aeda53: imul r10, rsi
    r10 = t111;

    // 0x142aeda57: mov rcx, r10
    rcx = v4828;

    // 0x142aeda5a: shr rcx, 0x3c
    rcx = t112;

    // 0x142aeda5e: mov r8, r10
    r8 = v4828;

    // 0x142aeda61: shr r8, 0x20
    r8 = t113;

    // 0x142aeda65: shr r8, cl
    r8 = t114;

    // 0x142aeda68: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3467;

    // 0x142aeda6c: mov r13, qword ptr [rbp - 0x10]
    r13 = v3584;

    // 0x142aeda70: mov r11, qword ptr [rbp - 0x30]
    r11 = v3867;

    // 0x142aeda78: and r14d, eax
    r14 = t115;

    // 0x142aeda7f: xor r8, r10
    r8 = t116;

    // 0x142aeda82: imul r8, rsi
    r8 = t117;

    // 0x142aeda86: xor r8, rdx
    r8 = t118;

    // 0x142aeda89: mov rcx, r8
    rcx = v4904;

    // 0x142aeda93: sub rcx, rbx
    rcx = t119;

    // 0x142aeda96: sub rcx, rdi
    rcx = t120;

    // 0x142aedaa3: add rdx, rcx
    rdx = t121;

    // 0x142aedaa6: imul rdx, r14
    rdx = t122;

    // 0x142aedaaa: lea rax, [rdi + rdx]
    rax = t123;

    // 0x142aedabc: sub rsi, rbx
    rsi = t124;

    // 0x142aedabf: sub rsi, rax
    rsi = t125;

    // 0x142aedacc: mov r14, r12
    r14 = v4475;

    // 0x142aedacf: xor r14, r11
    r14 = t126;

    // 0x142aedad2: imul r14, r11
    r14 = t127;

    // 0x142aedad6: mov rcx, r14
    rcx = v4996;

    // 0x142aedad9: shr rcx, 0x3c
    rcx = t128;

    // 0x142aedadd: mov r10, r14
    r10 = v4996;

    // 0x142aedae0: shr r10, 0x20
    r10 = t129;

    // 0x142aedae4: shr r10, cl
    r10 = t130;

    // 0x142aedae7: xor r10, r14
    r10 = t131;

    // 0x142aedaf4: mov r13, r12
    r13 = v4475;

    // 0x142aedaf7: xor r13, r14
    r13 = t132;

    // 0x142aedafa: imul r13, r14
    r13 = t133;

    // 0x142aedafe: mov rcx, r13
    rcx = v5043;

    // 0x142aedb01: shr rcx, 0x3c
    rcx = t134;

    // 0x142aedb05: mov rax, r13
    rax = v5043;

    // 0x142aedb08: shr rax, 0x20
    rax = t135;

    // 0x142aedb0c: shr rax, cl
    rax = t136;

    // 0x142aedb0f: imul r10, r11
    r10 = t137;

    // 0x142aedb13: xor rax, r13
    rax = t138;

    // 0x142aedb16: imul rax, r14
    rax = t139;

    // 0x142aedb1a: xor r10, rax
    r10 = t140;

    // 0x142aedb27: mov r14, r12
    r14 = v4475;

    // 0x142aedb2a: xor r14, r11
    r14 = t141;

    // 0x142aedb2d: imul r14, r11
    r14 = t142;

    // 0x142aedb31: mov rcx, r14
    rcx = v5105;

    // 0x142aedb34: shr rcx, 0x3c
    rcx = t143;

    // 0x142aedb38: mov r13, r14
    r13 = v5105;

    // 0x142aedb3b: shr r13, 0x20
    r13 = t144;

    // 0x142aedb3f: shr r13, cl
    r13 = t145;

    // 0x142aedb4c: xor rcx, r10
    rcx = t146;

    // 0x142aedb4f: xor r13, r14
    r13 = t147;

    // 0x142aedb52: imul r13, r11
    r13 = t148;

    // 0x142aedb56: xor r13, rax
    r13 = t149;

    // 0x142aedb63: xor r11, r13
    r11 = t150;

    // 0x142aedb66: or r11, rcx
    r11 = t151;

    // 0x142aedb73: mov r14, r12
    r14 = v4475;

    // 0x142aedb76: xor r14, r10
    r14 = t152;

    // 0x142aedb79: imul r14, r10
    r14 = t153;

    // 0x142aedb7d: mov rcx, r14
    rcx = v5188;

    // 0x142aedb80: shr rcx, 0x3c
    rcx = t154;

    // 0x142aedb84: mov r13, r14
    r13 = v5188;

    // 0x142aedb87: shr r13, 0x20
    r13 = t155;

    // 0x142aedb8b: shr r13, cl
    r13 = t156;

    // 0x142aedb8e: xor r13, r14
    r13 = t157;

    // 0x142aedb91: imul r13, r10
    r13 = t158;

    // 0x142aedb95: xor r13, rax
    r13 = t159;

    // 0x142aedba2: xor rcx, r13
    rcx = t160;

    // 0x142aedba5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x142aedbb0: mov r13, qword ptr [rbp - 0x40]
    r13 = v3028;

    // 0x142aedbc6: or rcx, r11
    rcx = t161;

    // 0x142aedbce: sete cl
    rcx = t162;

    // 0x142aedbd4: mov r11, rcx
    r11 = v5294;

    // 0x142aedbe1: mov r13, r12
    r13 = v4475;

    // 0x142aedbe4: xor r13, r14
    r13 = t163;

    // 0x142aedbe7: imul r13, r14
    r13 = t164;

    // 0x142aedbeb: mov rcx, r13
    rcx = v5314;

    // 0x142aedbee: shr rcx, 0x3c
    rcx = t165;

    // 0x142aedbf2: mov rbx, r13
    rbx = v5314;

    // 0x142aedbf5: shr rbx, 0x20
    rbx = t166;

    // 0x142aedbf9: shr rbx, cl
    rbx = t167;

    // 0x142aedbfc: xor rbx, r13
    rbx = t168;

    // 0x142aedbff: imul rbx, r14
    rbx = t169;

    // 0x142aedc03: xor rbx, rax
    rbx = t170;

    // 0x142aedc0a: mov rax, rbx
    rax = v5354;

    // 0x142aedc0d: sub rax, qword ptr [rbp - 0xa8]
    rax = t171;

    // 0x142aedc14: sub rax, rdi
    rax = t172;

    // 0x142aedc17: sub rax, rdx
    rax = t173;

    // 0x142aedc1a: sub rax, rsi
    rax = v5390;

    // 0x142aedc27: add rcx, rax
    rcx = t174;

    // 0x142aedc2a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3243;

    // 0x142aedc2e: mov rax, qword ptr [rbp - 0x28]
    rax = v4023;

    // 0x142aedc32: add rax, rbx
    rax = t175;

    // 0x142aedc39: add r9, rax
    r9 = t176;

    // 0x142aedc3c: add r9, qword ptr [rbp - 0xb0]
    r9 = v5439;

    // 0x142aedc43: add r9, qword ptr [rbp - 0x10]
    r9 = t177;

    // 0x142aedc47: add r9, rsi
    r9 = v5455;

    // 0x142aedc54: add rax, r9
    rax = t178;

    // 0x142aedc5b: add rax, rcx
    rax = v5473;

    // 0x142aedc5e: mov r13, rax
    r13 = v5485;

    // 0x142aedc6f: mov rcx, r15
    rcx = v3067;

    // 0x142aedc72: and rcx, rax
    rcx = t179;

    // 0x142aedc75: add rcx, rcx
    rcx = t180;

    // 0x142aedc78: add rax, r15
    rax = t181;

    // 0x142aedc7b: mov rdx, rax
    rdx = v5525;

    // 0x142aedc7e: sub rax, rcx
    rax = t182;

    // 0x142aedc8b: mov rsi, r15
    rsi = v3067;

    // 0x142aedc8e: and rsi, rcx
    rsi = t183;

    // 0x142aedc91: and rdx, rcx
    rdx = t184;

    // 0x142aedc94: and rax, rcx
    rax = t185;

    // 0x142aedc97: shr r15, 0x23
    r15 = t186;

    // 0x142aedc9b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3130;

    // 0x142aedca2: and r9d, 0x3258898
    r9 = t187;

    // 0x142aedcae: seta cl
    rcx = t188;

    // 0x142aedcb1: or ecx, r9d
    rcx = t189;

    // 0x142aedcb7: adc r15d, 0
    r15 = t190;

    // 0x142aedcbb: sub r15d, ecx
    r15 = t191;

    // 0x142aedcbe: add r15d, 0x1192c44c
    r15 = t192;

    // 0x142aedcc5: shl r15, 0x23
    r15 = t193;

    // 0x142aedcc9: or r15, rax
    r15 = t194;

    // 0x142aedcd0: mov al, byte ptr [rbp - 1]
    rax = t195;

    // 0x142aedcd3: or al, r10b
    rax = t196;

    // 0x142aedcdc: mov r14, qword ptr [rbp - 0x30]
    r14 = v4875;

    // 0x142aedce0: or rax, r14
    rax = v5679;

    // 0x142aedce3: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3256;

    // 0x142aedcea: sub rdi, r15
    rdi = t197;

    // 0x142aedced: imul rax, rdi
    rax = t198;

    // 0x142aedcf1: sub r12, r15
    r12 = t199;

    // 0x142aedcf4: lea rcx, [rax + r15]
    rcx = t200;

    // 0x142aedcf8: sub r12, rax
    r12 = t201;

    // 0x142aedcfb: sub rdi, rax
    rdi = t202;

    // 0x142aedd03: add rcx, r12
    rcx = v5710;

    // 0x142aedd06: sub rdi, r12
    rdi = v5720;

    // 0x142aedd0d: add rdi, rcx
    rdi = v5732;

    // 0x142aedd1e: mov al, byte ptr [rbp - 0x58]
    rax = t203;

    // 0x142aedd21: or al, r10b
    rax = t204;

    // 0x142aedd2a: or rax, r11
    rax = v5781;

    // 0x142aedd2d: mov r15, rax
    r15 = v5788;

    // 0x142aedd34: mov r12, r11
    r12 = v5301;

    // 0x142aedd3e: mov rax, qword ptr [rbp - 0xe8]
    rax = v3652;

    // 0x142aedd45: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3269;

    // 0x142aedd4c: sub rax, rcx
    rax = t205;

    // 0x142aedd4f: imul rax, r15
    rax = v5825;

    // 0x142aedd53: add rax, rcx
    rax = t206;

    // 0x142aedd56: mov r9, rax
    r9 = v5837;

    // 0x142aedd59: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3310;

    // 0x142aedd60: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3225;

    // 0x142aedd67: sub rsi, rcx
    rsi = t207;

    // 0x142aedd6a: imul rsi, r15
    rsi = v5851;

    // 0x142aedd6e: add rsi, rcx
    rsi = t208;

    // 0x142aedd7f: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x142aedd8a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2959;

    // 0x142aedd8e: sub rcx, rax
    rcx = t209;

    // 0x142aedd91: imul rcx, r15
    rcx = v5902;

    // 0x142aedd9c: add rcx, rdx
    rcx = t210;

    // 0x142aedd9f: mov rdx, rcx
    rdx = v5933;

    // 0x142aedda2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2910;

    // 0x142aedda6: mov r15, r10
    r15 = v5871;

    // 0x142aedda9: or r15, rcx
    r15 = v5943;

    // 0x142aeddac: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4329;

    // 0x142aeddba: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x142aedde5: mov r9, r15
    r9 = v5947;

    // 0x142aede0b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4185;

    // 0x142aede12: imul r11, rdx
    r11 = v6072;

    // 0x142aede31: sub r8, qword ptr [rbp - 0x28]
    r8 = t211;

    // 0x142aede35: sub r8, qword ptr [rbp - 0x98]
    r8 = t212;

    // 0x142aede46: add rax, r8
    rax = t213;

    // 0x142aede49: mov rcx, rax
    rcx = v6149;

    // 0x142aede4c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4353;

    // 0x142aede53: or r9, r10
    r9 = v6159;

    // 0x142aede5a: or r10, rdx
    r10 = v6080;

    // 0x142aede67: imul r8, r10
    r8 = v6179;

    // 0x142aede75: imul r10, rax
    r10 = v6185;

    // 0x142aede79: add r11, r15
    r11 = v6123;

    // 0x142aede89: mov rsi, r14
    rsi = v5679;

    // 0x142aede8c: imul rdi, r14
    rdi = t214;

    // 0x142aede90: imul rcx, r14
    rcx = t215;

    // 0x142aedea5: mov rax, qword ptr [rbp - 0xd0]
    rax = v4782;

    // 0x142aedeac: imul r13, rax
    r13 = v6232;

    // 0x142aedec0: imul rbx, r14
    rbx = t216;

    // 0x142aedec4: or rsi, rax
    rsi = t217;

    // 0x142aedec7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3351;

    // 0x142aedecb: mov rax, qword ptr [rbp - 0x80]
    rax = v3338;

    // 0x142aedecf: sub rax, rcx
    rax = v6277;

    // 0x142aedede: add rcx, r9
    rcx = v6298;

    // 0x142aedee5: mov rax, qword ptr [rbp - 0x110]
    rax = v3325;

    // 0x142aedeec: mov rdx, rax
    rdx = v6332;

    // 0x142aedeef: sub rax, rcx
    rax = v6332;

    // 0x142aedef2: imul rax, rsi
    rax = t218;

    // 0x142aedef6: mov r14, qword ptr [rbp - 0x118]
    r14 = v3312;

    // 0x142aedefd: sub r14, rcx
    r14 = v6348;

    // 0x142aedf00: sub r14, rax
    r14 = t219;

    // 0x142aedf03: mov rcx, rax
    rcx = v6344;

    // 0x142aedf06: mov rax, qword ptr [rbp - 0x18]
    rax = v5266;

    // 0x142aedf0e: sub r10, rbx
    r10 = t220;

    // 0x142aedf1b: add r9, r10
    r9 = t221;

    // 0x142aedf22: or rax, r12
    rax = v5808;

    // 0x142aedf25: or rax, rsi
    rax = v6268;

    // 0x142aedf28: or rax, qword ptr [rbp - 0x68]
    rax = v6403;

    // 0x142aedf36: imul rsi, rax
    rsi = t222;

    // 0x142aedf44: add rax, rsi
    rax = t223;

    // 0x142aedf47: imul rax, qword ptr [rbp - 0x120]
    rax = t224;

    // 0x142aedf4f: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142aedf5e: mov rax, qword ptr [rbp - 0x128]
    rax = v2978;

    // 0x142aedf65: sub rax, qword ptr [rbp - 0x50]
    rax = t225;

    // 0x142aedf69: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5788;

    // 0x142aedf6d: imul rax, rsi
    rax = v6452;

    // 0x142aedf71: add rax, qword ptr [rbp - 0x60]
    rax = t226;

    // 0x142aedf7d: mov rax, qword ptr [rbp - 0x90]
    rax = v3310;

    // 0x142aedf84: sub rdx, rax
    rdx = v6334;

    // 0x142aedf87: imul rdx, rsi
    rdx = v6487;

    // 0x142aedf8b: add rdx, rax
    rdx = v6495;

    // 0x142aedf96: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6298;

    // 0x142aedf9a: add rdx, rcx
    rdx = v6366;

    // 0x142aedf9d: mov rax, qword ptr [rbp - 0x80]
    rax = v6279;

    // 0x142aedfa1: sub rax, rdx
    rax = t227;

    // 0x142aedfa4: add rcx, qword ptr [rbp - 0x78]
    rcx = v6366;

    // 0x142aedfa8: sub rax, r14
    rax = v6530;

    // 0x142aedfab: add rcx, r14
    rcx = v6538;

    // 0x142aedfae: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5301;

    // 0x142aedfb9: add rcx, rax
    rcx = v6554;

    // 0x142aedfc4: mov rax, qword ptr [rbp - 0x70]
    rax = v6086;

    // 0x142aedfc8: add rax, qword ptr [rbp - 0x40]
    rax = t228;

    // 0x142aedfcc: sub rax, r15
    rax = v6589;

    // 0x142aedfcf: sub rax, rdi
    rax = t229;

    // 0x142aedfd2: mov rcx, rax
    rcx = v6605;

    // 0x142aedfdf: add rax, rcx
    rax = t230;

    // 0x142aedfe2: add rdi, r11
    rdi = t231;

    // 0x142aedfef: add rcx, rdi
    rcx = t232;

    // 0x142aedff6: add rcx, rax
    rcx = v6635;

    // 0x142aee001: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3295;

    // 0x142aee008: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5420;

    // 0x142aee00c: add rsi, rcx
    rsi = t233;

    // 0x142aee019: add rax, rsi
    rax = t234;

    // 0x142aee01c: add rax, qword ptr [rbp - 0x20]
    rax = t235;

    // 0x142aee028: sub r10, r9
    r10 = v6374;

    // 0x142aee035: add rax, r10
    rax = t236;

    // 0x142aee042: add r8, rbx
    r8 = t237;

    // 0x142aee045: add r8, r9
    r8 = v6745;

    // 0x142aee048: add r8, rax
    r8 = v6753;

    // 0x142aee055: add rax, r8
    rax = t238;

    // 0x142aee058: add rax, qword ptr [rbp - 0x10]
    rax = t239;

    // 0x142aee063: pop rbp
    rbp = v2057;

    // 0x1403f7e1a: mov rsp, r12
    rsp = v6437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5752;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5941;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5845;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5863;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6433;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6466;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6499;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6568;

    // 0x14038d2f8: pop rax
    rax = v6845;

    // 0x14038d313: pop rax
    rax = v7113;

    // 0x14038d3d5: pop rbx
    rbx = v6863;

    // 0x14038d3d6: pop rax
    rax = v7160;

    // 0x14261dc9a: mov rax, qword ptr [r12 + 0xb8]
    rax = v7222;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7538;

    // 0x14038efcd: mov rsp, r12
    rsp = v7505;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;
    zmm0 = t249;

    // 0x14038f004: mov r12, rsp
    r12 = v7578;

    // 0x141fd5b0f: mov rcx, qword ptr [r12]
    rcx = v6813;

    // 0x141fd5b13: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6825;

    // 0x141fd5b18: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6833;

    // 0x141fd5b30: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6849;

    // 0x141fd5b38: mov r9, qword ptr [r12 + 0x148]
    r9 = v7235;

    // 0x141fd5b40: mov r10, qword ptr [r12 + 0x150]
    r10 = v6865;

    // 0x141fd5b48: mov r11, qword ptr [r12 + 0x168]
    r11 = v6869;

    // 0x141fd5bbf: xor rsi, rcx
    rsi = t250;

    // 0x141fd5bf3: and r11, 0xffffffffffffff00
    r11 = t251;

    // 0x141fd5bfa: or r11, 2
    r11 = t252;

    // 0x14041d03b: mov rsp, r12
    rsp = v8553;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8725;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v6825;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8588;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8669;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6847;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6849;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6855;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7235;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8572;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8805;

    // 0x14038d2f8: pop rax
    rax = v8878;

    // 0x14038d313: pop rax
    rax = v9146;

    // 0x14038d3d5: pop rbx
    rbx = v8896;

    // 0x14038d3d6: pop rax
    rax = v9193;

    // 0x142b7801a: mov rax, qword ptr [r12 + 0xb8]
    rax = v9255;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9571;

    // 0x14038efcd: mov rsp, r12
    rsp = v9538;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;
    zmm0 = t256;
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;
    zmm0 = t260;

    // 0x14038f004: mov r12, rsp
    r12 = v9611;

    // 0x140f281c7: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8858;

    // 0x140f281cc: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8866;

    // 0x140f281ec: mov r9, qword ptr [r12 + 0x148]
    r9 = v9268;

    // 0x140f281f4: mov r10, qword ptr [r12 + 0x150]
    r10 = v8898;

    // 0x140f281fc: mov r11d, dword ptr [r12 + 0x168]
    r11 = t261;

    // 0x140f2820e: mov r14, qword ptr [r12]
    r14 = v8846;

    // 0x140f28212: xor r14, rbx
    r14 = t262;

    // 0x1403ca858: mov rsp, r12
    rsp = v10584;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10626;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8858;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10613;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10622;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8880;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8882;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8888;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10620;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10603;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10859;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10803;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10803;

    // 0x1401b0898: imul rdx, rax
    rdx = t263;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10933;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t264;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10933;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t265;

    // 0x1401b08aa: shr rbx, cl
    rbx = t266;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t267;

    // 0x1401b08b0: imul rbx, rax
    rbx = t268;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t269;

    // 0x1401b08c1: imul rax, rbx
    rax = t270;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t271;

    // 0x1401b08d2: xor rcx, rax
    rcx = t272;

    // 0x1401b08df: imul rax, rbx
    rax = t273;

    // 0x1401b08ed: xor r8, rax
    r8 = t274;

    // 0x1401b08fa: imul rax, rbx
    rax = t275;

    // 0x1401b0905: sub r9, rax
    r9 = t276;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fee88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046ec02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f5b6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f5b80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142aed36b: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aed396: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t361;
    *(uint8_t*)0x7fff001fed16 = t362;
    *(uint8_t*)0x7fff001fed15 = t363;
    *(uint8_t*)0x7fff001fed14 = t364;
    *(uint8_t*)0x7fff001fed13 = t365;
    *(uint8_t*)0x7fff001fed12 = t366;
    *(uint8_t*)0x7fff001fed11 = t367;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x142aed3a7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x124ca1409fa7c84d;

    // 0x142aed3ba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x124ca1409fa7c84e;

    // 0x142aed3c0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x142aed3d8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7165076ee68b2830;

    // 0x142aed3df: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142aed3ee: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7165076ee68b282f;

    // 0x142aed3f5: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2910;

    // 0x142aed410: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x142aed41c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t368;
    *(uint8_t*)0x7fff001fedd6 = t369;
    *(uint8_t*)0x7fff001fedd5 = t370;
    *(uint8_t*)0x7fff001fedd4 = t371;
    *(uint8_t*)0x7fff001fedd3 = t372;
    *(uint8_t*)0x7fff001fedd2 = t373;
    *(uint8_t*)0x7fff001fedd1 = t374;
    *(uint64_t*)0x7fff001fedd0 = v2959;

    // 0x142aed428: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t375;
    *(uint8_t*)0x7fff001fed0e = t376;
    *(uint8_t*)0x7fff001fed0d = t377;
    *(uint8_t*)0x7fff001fed0c = t378;
    *(uint8_t*)0x7fff001fed0b = t379;
    *(uint8_t*)0x7fff001fed0a = t380;
    *(uint8_t*)0x7fff001fed09 = t381;
    *(uint64_t*)0x7fff001fed08 = v2978;

    // 0x142aed439: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf90cb4e26b163205;

    // 0x142aed44c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf90cb4e26b163206;

    // 0x142aed4be: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v3130;

    // 0x142aed4cc: and ebx, 0x152acc97
    *(bytes<0>*)<sym> = t389;

    // 0x142aed4d2: cmp r10, r11
    *(bytes<0>*)<sym> = t390;

    // 0x142aed4d5: mov r11d, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x142aed4d8: adc r11d, 0
    *(bytes<0>*)<sym> = t392;

    // 0x142aed4df: cmp r10, rdi
    *(bytes<0>*)<sym> = t393;

    // 0x142aed4e2: sbb r11d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x142aed4e5: add r11d, 0x2a95664b
    *(bytes<0>*)<sym> = t395;

    // 0x142aed4f3: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t396;
    *(uint8_t*)0x7fff001fed36 = t397;
    *(uint8_t*)0x7fff001fed35 = t398;
    *(uint8_t*)0x7fff001fed34 = t399;
    *(uint8_t*)0x7fff001fed33 = t400;
    *(uint8_t*)0x7fff001fed32 = t401;
    *(uint8_t*)0x7fff001fed31 = t402;
    *(uint64_t*)0x7fff001fed30 = v3225;

    // 0x142aed4fe: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3243;

    // 0x142aed507: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t403;
    *(uint8_t*)0x7fff001fed3e = t404;
    *(uint8_t*)0x7fff001fed3d = t405;
    *(uint8_t*)0x7fff001fed3c = t406;
    *(uint8_t*)0x7fff001fed3b = t407;
    *(uint8_t*)0x7fff001fed3a = t408;
    *(uint8_t*)0x7fff001fed39 = t409;
    *(uint64_t*)0x7fff001fed38 = v3256;

    // 0x142aed513: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3269;

    // 0x142aed51f: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v3282;

    // 0x142aed52e: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3295;

    // 0x142aed54d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t417;
    *(uint8_t*)0x7fff001fed1e = t418;
    *(uint8_t*)0x7fff001fed1d = t419;
    *(uint8_t*)0x7fff001fed1c = t420;
    *(uint8_t*)0x7fff001fed1b = t421;
    *(uint8_t*)0x7fff001fed1a = t422;
    *(uint8_t*)0x7fff001fed19 = t423;
    *(uint64_t*)0x7fff001fed18 = v3312;

    // 0x142aed55c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t424;
    *(uint8_t*)0x7fff001fed26 = t425;
    *(uint8_t*)0x7fff001fed25 = t426;
    *(uint8_t*)0x7fff001fed24 = t427;
    *(uint8_t*)0x7fff001fed23 = t428;
    *(uint8_t*)0x7fff001fed22 = t429;
    *(uint8_t*)0x7fff001fed21 = t430;
    *(uint64_t*)0x7fff001fed20 = v3325;

    // 0x142aed56b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v3338;

    // 0x142aed573: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3351;

    // 0x142aed57e: mov qword ptr [rsi + r8], r11
    *(uint8_t*)0x7fff001fed07 = t396;
    *(uint8_t*)0x7fff001fed06 = t397;
    *(uint8_t*)0x7fff001fed05 = t398;
    *(uint8_t*)0x7fff001fed04 = t399;
    *(uint8_t*)0x7fff001fed03 = t400;
    *(uint8_t*)0x7fff001fed02 = t401;
    *(uint8_t*)0x7fff001fed01 = t402;
    *(uint64_t*)0x7fff001fed00 = v3225;

    // 0x142aed5a3: mov qword ptr [rsi + r8], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3310;

    // 0x142aed5dc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3467;

    // 0x142aed5fa: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142aed632: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3028;

    // 0x142aed639: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3584;

    // 0x142aed6ee: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t438;
    *(uint8_t*)0x7fff001fed4e = t439;
    *(uint8_t*)0x7fff001fed4d = t440;
    *(uint8_t*)0x7fff001fed4c = t441;
    *(uint8_t*)0x7fff001fed4b = t442;
    *(uint8_t*)0x7fff001fed4a = t443;
    *(uint8_t*)0x7fff001fed49 = t444;
    *(uint64_t*)0x7fff001fed48 = v3652;

    // 0x142aed728: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3867;

    // 0x142aed770: cmp r10, rax
    *(bytes<0>*)<sym> = t445;

    // 0x142aed79c: and r13d, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x142aed831: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4185;

    // 0x142aed842: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v4023;

    // 0x142aed857: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4231;

    // 0x142aed86b: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3310;

    // 0x142aed8a6: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4329;

    // 0x142aed8ba: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4353;

    // 0x142aed8f0: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4422;

    // 0x142aed8f4: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142aeda03: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4736;

    // 0x142aeda2b: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4782;

    // 0x142aeda74: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4859;

    // 0x142aeda78: and r14d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x142aeda7b: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v4875;

    // 0x142aeda8c: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v4764;

    // 0x142aedaae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v4954;

    // 0x142aedbbe: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5266;

    // 0x142aedc06: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t476;
    *(uint8_t*)0x7fff001fedf6 = t477;
    *(uint8_t*)0x7fff001fedf5 = t478;
    *(uint8_t*)0x7fff001fedf4 = t479;
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint64_t*)0x7fff001fedf0 = v5354;

    // 0x142aedc35: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v5420;

    // 0x142aedc61: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v5485;

    // 0x142aedca2: and r9d, 0x3258898
    *(bytes<0>*)<sym> = t497;

    // 0x142aedcab: cmp rax, rdx
    *(bytes<0>*)<sym> = t498;

    // 0x142aedcb1: or ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x142aedcb4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t500;

    // 0x142aedcb7: adc r15d, 0
    *(bytes<0>*)<sym> = t501;

    // 0x142aedcbb: sub r15d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x142aedcbe: add r15d, 0x1192c44c
    *(bytes<0>*)<sym> = t503;

    // 0x142aedd30: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5788;

    // 0x142aedd37: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5301;

    // 0x142aedd86: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5882;

    // 0x142aedd98: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5914;

    // 0x142aeddc1: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v5493;

    // 0x142aeddc4: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v5752;

    // 0x142aeddc8: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v5941;

    // 0x142aeddcc: mov qword ptr [rax + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v5845;

    // 0x142aeddd3: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v5863;

    // 0x142aeddea: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6035;

    // 0x142aede19: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6086;

    // 0x142aede94: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t539;
    *(uint8_t*)0x7fff001fee16 = t540;
    *(uint8_t*)0x7fff001fee15 = t541;
    *(uint8_t*)0x7fff001fee14 = t542;
    *(uint8_t*)0x7fff001fee13 = t543;
    *(uint8_t*)0x7fff001fee12 = t544;
    *(uint8_t*)0x7fff001fee11 = t545;
    *(uint64_t*)0x7fff001fee10 = v6215;

    // 0x142aeded2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t546;
    *(uint8_t*)0x7fff001fedb6 = t547;
    *(uint8_t*)0x7fff001fedb5 = t548;
    *(uint8_t*)0x7fff001fedb4 = t549;
    *(uint8_t*)0x7fff001fedb3 = t550;
    *(uint8_t*)0x7fff001fedb2 = t551;
    *(uint8_t*)0x7fff001fedb1 = t552;
    *(uint64_t*)0x7fff001fedb0 = v6279;

    // 0x142aededa: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6298;

    // 0x142aedee1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6313;

    // 0x142aedf56: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v6433;

    // 0x142aedf75: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t560;
    *(uint8_t*)0x7fff001fef96 = t561;
    *(uint8_t*)0x7fff001fef95 = t562;
    *(uint8_t*)0x7fff001fef94 = t563;
    *(uint8_t*)0x7fff001fef93 = t564;
    *(uint8_t*)0x7fff001fef92 = t565;
    *(uint8_t*)0x7fff001fef91 = t566;
    *(uint64_t*)0x7fff001fef90 = v6466;

    // 0x142aedf8e: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v6499;

    // 0x142aedfbc: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v6568;

    // 0x142aedff9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x142aee020: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v6688;

    // 0x1403f7e2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x1403f7e2e;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t595;
    *(uint8_t*)0x7fff001fee3e = t596;
    *(uint8_t*)0x7fff001fee3d = t597;
    *(uint8_t*)0x7fff001fee3c = t598;
    *(uint8_t*)0x7fff001fee3b = t599;
    *(uint8_t*)0x7fff001fee3a = t600;
    *(uint8_t*)0x7fff001fee39 = t601;
    *(uint64_t*)0x7fff001fee38 = v6813;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t602;
    *(uint8_t*)0x7fff001fee66 = t603;
    *(uint8_t*)0x7fff001fee65 = t604;
    *(uint8_t*)0x7fff001fee64 = t605;
    *(uint8_t*)0x7fff001fee63 = t606;
    *(uint8_t*)0x7fff001fee62 = t607;
    *(uint8_t*)0x7fff001fee61 = t608;
    *(uint64_t*)0x7fff001fee60 = v6819;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6823;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t609;
    *(uint8_t*)0x7fff001fee86 = t610;
    *(uint8_t*)0x7fff001fee85 = t611;
    *(uint8_t*)0x7fff001fee84 = t612;
    *(uint8_t*)0x7fff001fee83 = t613;
    *(uint8_t*)0x7fff001fee82 = t614;
    *(uint8_t*)0x7fff001fee81 = t615;
    *(uint64_t*)0x7fff001fee80 = v6825;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t616;
    *(uint8_t*)0x7fff001feebe = t617;
    *(uint8_t*)0x7fff001feebd = t618;
    *(uint8_t*)0x7fff001feebc = t619;
    *(uint8_t*)0x7fff001feebb = t620;
    *(uint8_t*)0x7fff001feeba = t621;
    *(uint8_t*)0x7fff001feeb9 = t622;
    *(uint64_t*)0x7fff001feeb8 = v6833;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t623;
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2d = t625;
    *(uint8_t*)0x7fff001fee2c = t626;
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2a = t628;
    *(uint8_t*)0x7fff001fee29 = t629;
    *(uint64_t*)0x7fff001fee28 = v6845;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7099;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t630;
    *(uint8_t*)0x7fff001fee2e = t631;
    *(uint8_t*)0x7fff001fee2d = t632;
    *(uint8_t*)0x7fff001fee2c = t633;
    *(uint8_t*)0x7fff001fee2b = t634;
    *(uint8_t*)0x7fff001fee2a = t635;
    *(uint8_t*)0x7fff001fee29 = t636;
    *(uint64_t*)0x7fff001fee28 = v7113;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7147;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v7160;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v6863;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7222;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t651;
    *(uint8_t*)0x7fff001fef1e = t652;
    *(uint8_t*)0x7fff001fef1d = t653;
    *(uint8_t*)0x7fff001fef1c = t654;
    *(uint8_t*)0x7fff001fef1b = t655;
    *(uint8_t*)0x7fff001fef1a = t656;
    *(uint8_t*)0x7fff001fef19 = t657;
    *(uint64_t*)0x7fff001fef18 = v6843;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t658;
    *(uint8_t*)0x7fff001fef26 = t659;
    *(uint8_t*)0x7fff001fef25 = t660;
    *(uint8_t*)0x7fff001fef24 = t661;
    *(uint8_t*)0x7fff001fef23 = t662;
    *(uint8_t*)0x7fff001fef22 = t663;
    *(uint8_t*)0x7fff001fef21 = t664;
    *(uint64_t*)0x7fff001fef20 = v7238;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t665;
    *(uint8_t*)0x7fff001fef2e = t666;
    *(uint8_t*)0x7fff001fef2d = t667;
    *(uint8_t*)0x7fff001fef2c = t668;
    *(uint8_t*)0x7fff001fef2b = t669;
    *(uint8_t*)0x7fff001fef2a = t670;
    *(uint8_t*)0x7fff001fef29 = t671;
    *(uint64_t*)0x7fff001fef28 = v6847;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t672;
    *(uint8_t*)0x7fff001fef36 = t673;
    *(uint8_t*)0x7fff001fef35 = t674;
    *(uint8_t*)0x7fff001fef34 = t675;
    *(uint8_t*)0x7fff001fef33 = t676;
    *(uint8_t*)0x7fff001fef32 = t677;
    *(uint8_t*)0x7fff001fef31 = t678;
    *(uint64_t*)0x7fff001fef30 = v6849;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6851;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t679;
    *(uint8_t*)0x7fff001fef56 = t680;
    *(uint8_t*)0x7fff001fef55 = t681;
    *(uint8_t*)0x7fff001fef54 = t682;
    *(uint8_t*)0x7fff001fef53 = t683;
    *(uint8_t*)0x7fff001fef52 = t684;
    *(uint8_t*)0x7fff001fef51 = t685;
    *(uint64_t*)0x7fff001fef50 = v6855;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v6857;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t686;
    *(uint8_t*)0x7fff001fef86 = t687;
    *(uint8_t*)0x7fff001fef85 = t688;
    *(uint8_t*)0x7fff001fef84 = t689;
    *(uint8_t*)0x7fff001fef83 = t690;
    *(uint8_t*)0x7fff001fef82 = t691;
    *(uint8_t*)0x7fff001fef81 = t692;
    *(uint64_t*)0x7fff001fef80 = v7235;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t693;
    *(uint8_t*)0x7fff001fef8e = t694;
    *(uint8_t*)0x7fff001fef8d = t695;
    *(uint8_t*)0x7fff001fef8c = t696;
    *(uint8_t*)0x7fff001fef8b = t697;
    *(uint8_t*)0x7fff001fef8a = t698;
    *(uint8_t*)0x7fff001fef89 = t699;
    *(uint64_t*)0x7fff001fef88 = v6865;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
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

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t700;
    *(uint8_t*)0x7fff001fefa6 = t701;
    *(uint8_t*)0x7fff001fefa5 = t702;
    *(uint8_t*)0x7fff001fefa4 = t703;
    *(uint8_t*)0x7fff001fefa3 = t704;
    *(uint8_t*)0x7fff001fefa2 = t705;
    *(uint8_t*)0x7fff001fefa1 = t706;
    *(uint64_t*)0x7fff001fefa0 = v6869;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14261dcb5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7538;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7560;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t707;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = v6926;
    *(uint8_t*)0x7fff001fed8e = v6927;
    *(uint8_t*)0x7fff001fed8d = v6928;
    *(uint8_t*)0x7fff001fed8c = v6929;
    *(uint8_t*)0x7fff001fed8b = v6930;
    *(uint8_t*)0x7fff001fed8a = v6931;
    *(uint8_t*)0x7fff001fed89 = v6932;
    *(uint8_t*)0x7fff001fed87 = v6907;
    *(uint8_t*)0x7fff001fed86 = v6908;
    *(uint8_t*)0x7fff001fed85 = v6909;
    *(uint8_t*)0x7fff001fed84 = v6910;
    *(uint8_t*)0x7fff001fed83 = v6911;
    *(uint8_t*)0x7fff001fed82 = v6912;
    *(uint8_t*)0x7fff001fed81 = v6913;
    *(uint128_t*)0x7fff001fed80 = v7593;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t708;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v6956;
    *(uint8_t*)0x7fff001fedae = v6957;
    *(uint8_t*)0x7fff001fedad = v6958;
    *(uint8_t*)0x7fff001fedac = v6959;
    *(uint8_t*)0x7fff001fedab = v6960;
    *(uint8_t*)0x7fff001fedaa = v6961;
    *(uint8_t*)0x7fff001feda9 = v6962;
    *(uint8_t*)0x7fff001feda7 = v6937;
    *(uint8_t*)0x7fff001feda6 = v6938;
    *(uint8_t*)0x7fff001feda5 = v6939;
    *(uint8_t*)0x7fff001feda4 = v6940;
    *(uint8_t*)0x7fff001feda3 = v6941;
    *(uint8_t*)0x7fff001feda2 = v6942;
    *(uint8_t*)0x7fff001feda1 = v6943;
    *(uint128_t*)0x7fff001feda0 = v7670;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t709;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v6997;
    *(uint8_t*)0x7fff001fedce = v6998;
    *(uint8_t*)0x7fff001fedcd = v6999;
    *(uint8_t*)0x7fff001fedcc = v7000;
    *(uint8_t*)0x7fff001fedcb = v7001;
    *(uint8_t*)0x7fff001fedca = v7002;
    *(uint8_t*)0x7fff001fedc9 = v7003;
    *(uint8_t*)0x7fff001fedc7 = v6986;
    *(uint8_t*)0x7fff001fedc6 = v6987;
    *(uint8_t*)0x7fff001fedc5 = v6988;
    *(uint8_t*)0x7fff001fedc4 = v6989;
    *(uint8_t*)0x7fff001fedc3 = v6990;
    *(uint8_t*)0x7fff001fedc2 = v6991;
    *(uint8_t*)0x7fff001fedc1 = v6992;
    *(uint128_t*)0x7fff001fedc0 = v7747;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t710;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v7103;
    *(uint8_t*)0x7fff001fee0e = v7104;
    *(uint8_t*)0x7fff001fee0d = v7105;
    *(uint8_t*)0x7fff001fee0c = v7106;
    *(uint8_t*)0x7fff001fee0b = v7107;
    *(uint8_t*)0x7fff001fee0a = v7108;
    *(uint8_t*)0x7fff001fee09 = v7109;
    *(uint8_t*)0x7fff001fee07 = v7065;
    *(uint8_t*)0x7fff001fee06 = v7066;
    *(uint8_t*)0x7fff001fee05 = v7067;
    *(uint8_t*)0x7fff001fee04 = v7068;
    *(uint8_t*)0x7fff001fee03 = v7069;
    *(uint8_t*)0x7fff001fee02 = v7070;
    *(uint8_t*)0x7fff001fee01 = v7071;
    *(uint128_t*)0x7fff001fee00 = v7900;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t711;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v7293;
    *(uint8_t*)0x7fff001fee6e = v7294;
    *(uint8_t*)0x7fff001fee6d = v7295;
    *(uint8_t*)0x7fff001fee6c = v7296;
    *(uint8_t*)0x7fff001fee6b = v7297;
    *(uint8_t*)0x7fff001fee6a = v7298;
    *(uint8_t*)0x7fff001fee69 = v7299;
    *(uint8_t*)0x7fff001fee67 = v7282;
    *(uint8_t*)0x7fff001fee66 = v7283;
    *(uint8_t*)0x7fff001fee65 = v7284;
    *(uint8_t*)0x7fff001fee64 = v7285;
    *(uint8_t*)0x7fff001fee63 = v7286;
    *(uint8_t*)0x7fff001fee62 = v7287;
    *(uint8_t*)0x7fff001fee61 = v7288;
    *(uint128_t*)0x7fff001fee60 = v8129;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t712;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7315;
    *(uint8_t*)0x7fff001fee7e = v7316;
    *(uint8_t*)0x7fff001fee7d = v7317;
    *(uint8_t*)0x7fff001fee7c = v7318;
    *(uint8_t*)0x7fff001fee7b = v7319;
    *(uint8_t*)0x7fff001fee7a = v7320;
    *(uint8_t*)0x7fff001fee79 = v7321;
    *(uint8_t*)0x7fff001fee77 = v7304;
    *(uint8_t*)0x7fff001fee76 = v7305;
    *(uint8_t*)0x7fff001fee75 = v7306;
    *(uint8_t*)0x7fff001fee74 = v7307;
    *(uint8_t*)0x7fff001fee73 = v7308;
    *(uint8_t*)0x7fff001fee72 = v7309;
    *(uint8_t*)0x7fff001fee71 = v7310;
    *(uint128_t*)0x7fff001fee70 = v8168;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v7356;
    *(uint8_t*)0x7fff001fee9e = v7357;
    *(uint8_t*)0x7fff001fee9d = v7358;
    *(uint8_t*)0x7fff001fee9c = v7359;
    *(uint8_t*)0x7fff001fee9b = v7360;
    *(uint8_t*)0x7fff001fee9a = v7361;
    *(uint8_t*)0x7fff001fee99 = v7362;
    *(uint8_t*)0x7fff001fee97 = v7337;
    *(uint8_t*)0x7fff001fee96 = v7338;
    *(uint8_t*)0x7fff001fee95 = v7339;
    *(uint8_t*)0x7fff001fee94 = v7340;
    *(uint8_t*)0x7fff001fee93 = v7341;
    *(uint8_t*)0x7fff001fee92 = v7342;
    *(uint8_t*)0x7fff001fee91 = v7343;
    *(uint128_t*)0x7fff001fee90 = v8245;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t714;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v7416;
    *(uint8_t*)0x7fff001feece = v7417;
    *(uint8_t*)0x7fff001feecd = v7418;
    *(uint8_t*)0x7fff001feecc = v7419;
    *(uint8_t*)0x7fff001feecb = v7420;
    *(uint8_t*)0x7fff001feeca = v7421;
    *(uint8_t*)0x7fff001feec9 = v7422;
    *(uint8_t*)0x7fff001feec7 = v7397;
    *(uint8_t*)0x7fff001feec6 = v7398;
    *(uint8_t*)0x7fff001feec5 = v7399;
    *(uint8_t*)0x7fff001feec4 = v7400;
    *(uint8_t*)0x7fff001feec3 = v7401;
    *(uint8_t*)0x7fff001feec2 = v7402;
    *(uint8_t*)0x7fff001feec1 = v7403;
    *(uint128_t*)0x7fff001feec0 = v8360;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v7446;
    *(uint8_t*)0x7fff001feede = v7447;
    *(uint8_t*)0x7fff001feedd = v7448;
    *(uint8_t*)0x7fff001feedc = v7449;
    *(uint8_t*)0x7fff001feedb = v7450;
    *(uint8_t*)0x7fff001feeda = v7451;
    *(uint8_t*)0x7fff001feed9 = v7452;
    *(uint8_t*)0x7fff001feed7 = v7427;
    *(uint8_t*)0x7fff001feed6 = v7428;
    *(uint8_t*)0x7fff001feed5 = v7429;
    *(uint8_t*)0x7fff001feed4 = v7430;
    *(uint8_t*)0x7fff001feed3 = v7431;
    *(uint8_t*)0x7fff001feed2 = v7432;
    *(uint8_t*)0x7fff001feed1 = v7433;
    *(uint128_t*)0x7fff001feed0 = v8399;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t716;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7457;
    *(uint8_t*)0x7fff001feeee = v7458;
    *(uint8_t*)0x7fff001feeed = v7459;
    *(uint8_t*)0x7fff001feeec = v7460;
    *(uint8_t*)0x7fff001feeeb = v7461;
    *(uint8_t*)0x7fff001feeea = v7462;
    *(uint8_t*)0x7fff001feee9 = v7463;
    *(uint8_t*)0x7fff001feee7 = v7438;
    *(uint8_t*)0x7fff001feee6 = v7439;
    *(uint8_t*)0x7fff001feee5 = v7440;
    *(uint8_t*)0x7fff001feee4 = v7441;
    *(uint8_t*)0x7fff001feee3 = v7442;
    *(uint8_t*)0x7fff001feee2 = v7443;
    *(uint8_t*)0x7fff001feee1 = v7444;
    *(uint128_t*)0x7fff001feee0 = v8438;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd5b50: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v8582;

    // 0x141fd5b54: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v8574;

    // 0x141fd5b58: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v8576;

    // 0x141fd5b5c: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v8586;

    // 0x141fd5b60: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t745;
    *(uint8_t*)0x7fff001fefd6 = t746;
    *(uint8_t*)0x7fff001fefd5 = t747;
    *(uint8_t*)0x7fff001fefd4 = t748;
    *(uint8_t*)0x7fff001fefd3 = t749;
    *(uint8_t*)0x7fff001fefd2 = t750;
    *(uint8_t*)0x7fff001fefd1 = t751;
    *(uint64_t*)0x7fff001fefd0 = v8584;

    // 0x141fd5b68: mov qword ptr [rdi - 0x30], 0xeac8526
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe;
    *(uint8_t*)0x7fff001fefca = 0xac;
    *(uint8_t*)0x7fff001fefc9 = 0x85;
    *(uint64_t*)0x7fff001fefc8 = 0xeac8526;

    // 0x141fd5b70: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v8645;

    // 0x141fd5b7e: mov qword ptr [rdi - 0x90], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0xb;
    *(uint8_t*)0x7fff001fef69 = 0x6;
    *(uint64_t*)0x7fff001fef68 = v8669;

    // 0x141fd5b85: mov dword ptr [rdi - 0x78], 0x130
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x1;
    *(uint32_t*)0x7fff001fef80 = 0x130;

    // 0x141fd5b8c: mov dword ptr [rdi - 0x80], 4
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x4;
    *(uint32_t*)0x7fff001fef78 = 0x4;

    // 0x141fd5b93: mov dword ptr [rdi - 0x88], 0
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint32_t*)0x7fff001fef70 = 0x0;

    // 0x141fd5b9d: mov dword ptr [rdi - 0x98], 0x8b06
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x8b;
    *(uint32_t*)0x7fff001fef60 = 0x8b06;

    // 0x141fd5bae: mov qword ptr [rdi - 0xb0], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0xb;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = v8710;

    // 0x141fd5bc2: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fed87 = t752;
    *(uint8_t*)0x7fff001fed86 = t753;
    *(uint8_t*)0x7fff001fed85 = t754;
    *(uint8_t*)0x7fff001fed84 = t755;
    *(uint8_t*)0x7fff001fed83 = t756;
    *(uint8_t*)0x7fff001fed82 = t757;
    *(uint8_t*)0x7fff001fed81 = t758;
    *(uint64_t*)0x7fff001fed80 = v8725;

    // 0x141fd5bc6: mov qword ptr [r12 + 0x28], 0x194736af
    *(uint64_t*)0x7fff001feda8 = 0x194736af;

    // 0x141fd5bcf: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee07 = t759;
    *(uint8_t*)0x7fff001fee06 = t760;
    *(uint8_t*)0x7fff001fee05 = t761;
    *(uint8_t*)0x7fff001fee04 = t762;
    *(uint8_t*)0x7fff001fee03 = t763;
    *(uint8_t*)0x7fff001fee02 = t764;
    *(uint8_t*)0x7fff001fee01 = t765;
    *(uint64_t*)0x7fff001fee00 = v8588;

    // 0x141fd5be3: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee68 = v8669;

    // 0x141fd5beb: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001feed7 = t766;
    *(uint8_t*)0x7fff001feed6 = t767;
    *(uint8_t*)0x7fff001feed5 = t768;
    *(uint8_t*)0x7fff001feed4 = t769;
    *(uint8_t*)0x7fff001feed3 = t770;
    *(uint8_t*)0x7fff001feed2 = t771;
    *(uint8_t*)0x7fff001feed1 = t772;
    *(uint64_t*)0x7fff001feed0 = v8572;

    // 0x141fd5bfe: mov qword ptr [r12 + 0x168], r11
    *(uint8_t*)0x7fff001feeef = t773;
    *(uint8_t*)0x7fff001feeee = t774;
    *(uint8_t*)0x7fff001feeed = t775;
    *(uint8_t*)0x7fff001feeec = t776;
    *(uint8_t*)0x7fff001feeeb = t777;
    *(uint8_t*)0x7fff001feeea = t778;
    *(uint8_t*)0x7fff001feee9 = t779;
    *(uint64_t*)0x7fff001feee8 = v8805;

    // 0x14041d04b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x41;
    *(uint8_t*)0x7fff001fef39 = 0xd0;
    *(uint64_t*)0x7fff001fef38 = 0x14041d04f;

    // 0x14049b2f5: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed70 = 0x14049b2fa;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed7f = t780;
    *(uint8_t*)0x7fff001fed7e = t781;
    *(uint8_t*)0x7fff001fed7d = t782;
    *(uint8_t*)0x7fff001fed7c = t783;
    *(uint8_t*)0x7fff001fed7b = t784;
    *(uint8_t*)0x7fff001fed7a = t785;
    *(uint8_t*)0x7fff001fed79 = t786;
    *(uint64_t*)0x7fff001fed78 = v8846;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001feda0 = v8852;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedb8 = v8856;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fedc7 = t787;
    *(uint8_t*)0x7fff001fedc6 = t788;
    *(uint8_t*)0x7fff001fedc5 = t789;
    *(uint8_t*)0x7fff001fedc4 = t790;
    *(uint8_t*)0x7fff001fedc3 = t791;
    *(uint8_t*)0x7fff001fedc2 = t792;
    *(uint8_t*)0x7fff001fedc1 = t793;
    *(uint64_t*)0x7fff001fedc0 = v8858;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v8866;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed68 = v8878;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee00 = v9132;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed68 = v9146;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee18 = v9180;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed68 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed60 = v9193;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed5f = t801;
    *(uint8_t*)0x7fff001fed5e = t802;
    *(uint8_t*)0x7fff001fed5d = t803;
    *(uint8_t*)0x7fff001fed5c = t804;
    *(uint8_t*)0x7fff001fed5b = t805;
    *(uint8_t*)0x7fff001fed5a = t806;
    *(uint8_t*)0x7fff001fed59 = t807;
    *(uint64_t*)0x7fff001fed58 = v8896;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee30 = v9255;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fee58 = v8876;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee60 = v9271;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee6f = t808;
    *(uint8_t*)0x7fff001fee6e = t809;
    *(uint8_t*)0x7fff001fee6d = t810;
    *(uint8_t*)0x7fff001fee6c = t811;
    *(uint8_t*)0x7fff001fee6b = t812;
    *(uint8_t*)0x7fff001fee6a = t813;
    *(uint8_t*)0x7fff001fee69 = t814;
    *(uint64_t*)0x7fff001fee68 = v8880;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee77 = t815;
    *(uint8_t*)0x7fff001fee76 = t816;
    *(uint8_t*)0x7fff001fee75 = t817;
    *(uint8_t*)0x7fff001fee74 = t818;
    *(uint8_t*)0x7fff001fee73 = t819;
    *(uint8_t*)0x7fff001fee72 = t820;
    *(uint8_t*)0x7fff001fee71 = t821;
    *(uint64_t*)0x7fff001fee70 = v8882;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee78 = v8884;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee97 = t822;
    *(uint8_t*)0x7fff001fee96 = t823;
    *(uint8_t*)0x7fff001fee95 = t824;
    *(uint8_t*)0x7fff001fee94 = t825;
    *(uint8_t*)0x7fff001fee93 = t826;
    *(uint8_t*)0x7fff001fee92 = t827;
    *(uint8_t*)0x7fff001fee91 = t828;
    *(uint64_t*)0x7fff001fee90 = v8888;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fee98 = v8890;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feec7 = t829;
    *(uint8_t*)0x7fff001feec6 = t830;
    *(uint8_t*)0x7fff001feec5 = t831;
    *(uint8_t*)0x7fff001feec4 = t832;
    *(uint8_t*)0x7fff001feec3 = t833;
    *(uint8_t*)0x7fff001feec2 = t834;
    *(uint8_t*)0x7fff001feec1 = t835;
    *(uint64_t*)0x7fff001feec0 = v9268;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feecf = t836;
    *(uint8_t*)0x7fff001feece = t837;
    *(uint8_t*)0x7fff001feecd = t838;
    *(uint8_t*)0x7fff001feecc = t839;
    *(uint8_t*)0x7fff001feecb = t840;
    *(uint8_t*)0x7fff001feeca = t841;
    *(uint8_t*)0x7fff001feec9 = t842;
    *(uint64_t*)0x7fff001feec8 = v8898;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feee7 = t843;
    *(uint8_t*)0x7fff001feee6 = t844;
    *(uint8_t*)0x7fff001feee5 = t845;
    *(uint8_t*)0x7fff001feee4 = t846;
    *(uint8_t*)0x7fff001feee3 = t847;
    *(uint8_t*)0x7fff001feee2 = t848;
    *(uint8_t*)0x7fff001feee1 = t849;
    *(uint64_t*)0x7fff001feee0 = v8902;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x142b78022: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef0f = 0xff;
    *(uint8_t*)0x7fff001fef0e = 0xff;
    *(uint8_t*)0x7fff001fef0d = 0xff;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0xff;
    *(uint8_t*)0x7fff001fef0a = 0xff;
    *(uint8_t*)0x7fff001fef09 = 0xff;
    *(uint64_t*)0x7fff001fef08 = 0xffffffffffffff98;

    // 0x142b78035: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef10 = v9571;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9593;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t850;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v8959;
    *(uint8_t*)0x7fff001fed1e = v8960;
    *(uint8_t*)0x7fff001fed1d = v8961;
    *(uint8_t*)0x7fff001fed1c = v8962;
    *(uint8_t*)0x7fff001fed1b = v8963;
    *(uint8_t*)0x7fff001fed1a = v8964;
    *(uint8_t*)0x7fff001fed19 = v8965;
    *(uint8_t*)0x7fff001fed17 = v8940;
    *(uint8_t*)0x7fff001fed16 = v8941;
    *(uint8_t*)0x7fff001fed15 = v8942;
    *(uint8_t*)0x7fff001fed14 = v8943;
    *(uint8_t*)0x7fff001fed13 = v8944;
    *(uint8_t*)0x7fff001fed12 = v8945;
    *(uint8_t*)0x7fff001fed11 = v8946;
    *(uint128_t*)0x7fff001fed10 = v9626;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0x47;
    *(uint8_t*)0x7fff001fed39 = 0x36;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x194736af0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t851;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v9030;
    *(uint8_t*)0x7fff001fed5e = v9031;
    *(uint8_t*)0x7fff001fed5d = v9032;
    *(uint8_t*)0x7fff001fed5c = v9033;
    *(uint8_t*)0x7fff001fed5b = v9034;
    *(uint8_t*)0x7fff001fed5a = v9035;
    *(uint8_t*)0x7fff001fed59 = v9036;
    *(uint8_t*)0x7fff001fed57 = v9019;
    *(uint8_t*)0x7fff001fed56 = v9020;
    *(uint8_t*)0x7fff001fed55 = v9021;
    *(uint8_t*)0x7fff001fed54 = v9022;
    *(uint8_t*)0x7fff001fed53 = v9023;
    *(uint8_t*)0x7fff001fed52 = v9024;
    *(uint8_t*)0x7fff001fed51 = v9025;
    *(uint128_t*)0x7fff001fed50 = v9779;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t852;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9136;
    *(uint8_t*)0x7fff001fed9e = v9137;
    *(uint8_t*)0x7fff001fed9d = v9138;
    *(uint8_t*)0x7fff001fed9c = v9139;
    *(uint8_t*)0x7fff001fed9b = v9140;
    *(uint8_t*)0x7fff001fed9a = v9141;
    *(uint8_t*)0x7fff001fed99 = v9142;
    *(uint8_t*)0x7fff001fed97 = v9098;
    *(uint8_t*)0x7fff001fed96 = v9099;
    *(uint8_t*)0x7fff001fed95 = v9100;
    *(uint8_t*)0x7fff001fed94 = v9101;
    *(uint8_t*)0x7fff001fed93 = v9102;
    *(uint8_t*)0x7fff001fed92 = v9103;
    *(uint8_t*)0x7fff001fed91 = v9104;
    *(uint128_t*)0x7fff001fed90 = v9932;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001fef38;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint128_t*)0x7fff001fedf0 = 0x1400b069f0000000000000110;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t853;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v9348;
    *(uint8_t*)0x7fff001fee0e = v9349;
    *(uint8_t*)0x7fff001fee0d = v9350;
    *(uint8_t*)0x7fff001fee0c = v9351;
    *(uint8_t*)0x7fff001fee0b = v9352;
    *(uint8_t*)0x7fff001fee0a = v9353;
    *(uint8_t*)0x7fff001fee09 = v9354;
    *(uint8_t*)0x7fff001fee07 = v9337;
    *(uint8_t*)0x7fff001fee06 = v9338;
    *(uint8_t*)0x7fff001fee05 = v9339;
    *(uint8_t*)0x7fff001fee04 = v9340;
    *(uint8_t*)0x7fff001fee03 = v9341;
    *(uint8_t*)0x7fff001fee02 = v9342;
    *(uint8_t*)0x7fff001fee01 = v9343;
    *(uint128_t*)0x7fff001fee00 = v10199;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t854;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v9389;
    *(uint8_t*)0x7fff001fee2e = v9390;
    *(uint8_t*)0x7fff001fee2d = v9391;
    *(uint8_t*)0x7fff001fee2c = v9392;
    *(uint8_t*)0x7fff001fee2b = v9393;
    *(uint8_t*)0x7fff001fee2a = v9394;
    *(uint8_t*)0x7fff001fee29 = v9395;
    *(uint8_t*)0x7fff001fee27 = v9370;
    *(uint8_t*)0x7fff001fee26 = v9371;
    *(uint8_t*)0x7fff001fee25 = v9372;
    *(uint8_t*)0x7fff001fee24 = v9373;
    *(uint8_t*)0x7fff001fee23 = v9374;
    *(uint8_t*)0x7fff001fee22 = v9375;
    *(uint8_t*)0x7fff001fee21 = v9376;
    *(uint128_t*)0x7fff001fee20 = v10276;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t855;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9449;
    *(uint8_t*)0x7fff001fee5e = v9450;
    *(uint8_t*)0x7fff001fee5d = v9451;
    *(uint8_t*)0x7fff001fee5c = v9452;
    *(uint8_t*)0x7fff001fee5b = v9453;
    *(uint8_t*)0x7fff001fee5a = v9454;
    *(uint8_t*)0x7fff001fee59 = v9455;
    *(uint8_t*)0x7fff001fee57 = v9430;
    *(uint8_t*)0x7fff001fee56 = v9431;
    *(uint8_t*)0x7fff001fee55 = v9432;
    *(uint8_t*)0x7fff001fee54 = v9433;
    *(uint8_t*)0x7fff001fee53 = v9434;
    *(uint8_t*)0x7fff001fee52 = v9435;
    *(uint8_t*)0x7fff001fee51 = v9436;
    *(uint128_t*)0x7fff001fee50 = v10391;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t856;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9479;
    *(uint8_t*)0x7fff001fee6e = v9480;
    *(uint8_t*)0x7fff001fee6d = v9481;
    *(uint8_t*)0x7fff001fee6c = v9482;
    *(uint8_t*)0x7fff001fee6b = v9483;
    *(uint8_t*)0x7fff001fee6a = v9484;
    *(uint8_t*)0x7fff001fee69 = v9485;
    *(uint8_t*)0x7fff001fee67 = v9460;
    *(uint8_t*)0x7fff001fee66 = v9461;
    *(uint8_t*)0x7fff001fee65 = v9462;
    *(uint8_t*)0x7fff001fee64 = v9463;
    *(uint8_t*)0x7fff001fee63 = v9464;
    *(uint8_t*)0x7fff001fee62 = v9465;
    *(uint8_t*)0x7fff001fee61 = v9466;
    *(uint128_t*)0x7fff001fee60 = v10430;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t857;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v9490;
    *(uint8_t*)0x7fff001fee7e = v9491;
    *(uint8_t*)0x7fff001fee7d = v9492;
    *(uint8_t*)0x7fff001fee7c = v9493;
    *(uint8_t*)0x7fff001fee7b = v9494;
    *(uint8_t*)0x7fff001fee7a = v9495;
    *(uint8_t*)0x7fff001fee79 = v9496;
    *(uint8_t*)0x7fff001fee77 = v9471;
    *(uint8_t*)0x7fff001fee76 = v9472;
    *(uint8_t*)0x7fff001fee75 = v9473;
    *(uint8_t*)0x7fff001fee74 = v9474;
    *(uint8_t*)0x7fff001fee73 = v9475;
    *(uint8_t*)0x7fff001fee72 = v9476;
    *(uint8_t*)0x7fff001fee71 = v9477;
    *(uint128_t*)0x7fff001fee70 = v10469;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f281fc: mov r11d, dword ptr [r12 + 0x168]
    *(bytes<0>*)<sym> = t858;

    // 0x140f28215: mov qword ptr [rdi - 8], rdx
    *(uint8_t*)0x7fff001fef37 = t859;
    *(uint8_t*)0x7fff001fef36 = t860;
    *(uint8_t*)0x7fff001fef35 = t861;
    *(uint8_t*)0x7fff001fef34 = t862;
    *(uint8_t*)0x7fff001fef33 = t863;
    *(uint8_t*)0x7fff001fef32 = t864;
    *(uint8_t*)0x7fff001fef31 = t865;
    *(uint64_t*)0x7fff001fef30 = v10605;

    // 0x140f28219: mov qword ptr [rdi - 0x10], rsi
    *(uint8_t*)0x7fff001fef2f = t866;
    *(uint8_t*)0x7fff001fef2e = t867;
    *(uint8_t*)0x7fff001fef2d = t868;
    *(uint8_t*)0x7fff001fef2c = t869;
    *(uint8_t*)0x7fff001fef2b = t870;
    *(uint8_t*)0x7fff001fef2a = t871;
    *(uint8_t*)0x7fff001fef29 = t872;
    *(uint64_t*)0x7fff001fef28 = v10607;

    // 0x140f2821d: mov qword ptr [rdi - 0x18], r10
    *(uint8_t*)0x7fff001fef27 = t873;
    *(uint8_t*)0x7fff001fef26 = t874;
    *(uint8_t*)0x7fff001fef25 = t875;
    *(uint8_t*)0x7fff001fef24 = t876;
    *(uint8_t*)0x7fff001fef23 = t877;
    *(uint8_t*)0x7fff001fef22 = t878;
    *(uint8_t*)0x7fff001fef21 = t879;
    *(uint64_t*)0x7fff001fef20 = v10617;

    // 0x140f28221: mov qword ptr [rdi - 0x20], r9
    *(uint8_t*)0x7fff001fef1f = t880;
    *(uint8_t*)0x7fff001fef1e = t881;
    *(uint8_t*)0x7fff001fef1d = t882;
    *(uint8_t*)0x7fff001fef1c = t883;
    *(uint8_t*)0x7fff001fef1b = t884;
    *(uint8_t*)0x7fff001fef1a = t885;
    *(uint8_t*)0x7fff001fef19 = t886;
    *(uint64_t*)0x7fff001fef18 = v10615;

    // 0x140f28229: mov qword ptr [rdi - 0x28], 0xeacfba5
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0xe;
    *(uint8_t*)0x7fff001fef12 = 0xac;
    *(uint8_t*)0x7fff001fef11 = 0xfb;
    *(uint64_t*)0x7fff001fef10 = 0xeacfba5;

    // 0x140f28231: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10677;

    // 0x140f2823f: mov qword ptr [rdi - 0x60], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1b;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = v10701;

    // 0x140f28243: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fed17 = t887;
    *(uint8_t*)0x7fff001fed16 = t888;
    *(uint8_t*)0x7fff001fed15 = t889;
    *(uint8_t*)0x7fff001fed14 = t890;
    *(uint8_t*)0x7fff001fed13 = t891;
    *(uint8_t*)0x7fff001fed12 = t892;
    *(uint8_t*)0x7fff001fed11 = t893;
    *(uint64_t*)0x7fff001fed10 = v10626;

    // 0x140f28247: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x1;
    *(uint64_t*)0x7fff001fed90 = v10613;

    // 0x140f2824f: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fedff = 0x21;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0x93;
    *(uint8_t*)0x7fff001fedfc = 0xba;
    *(uint8_t*)0x7fff001fedfb = 0x5;
    *(uint8_t*)0x7fff001fedfa = 0x91;
    *(uint8_t*)0x7fff001fedf9 = 0xde;
    *(uint64_t*)0x7fff001fedf8 = v10622;

    // 0x140f28257: mov qword ptr [r12 + 0x148], r11
    *(uint8_t*)0x7fff001fee5f = t894;
    *(uint8_t*)0x7fff001fee5e = t895;
    *(uint8_t*)0x7fff001fee5d = t896;
    *(uint8_t*)0x7fff001fee5c = t897;
    *(uint8_t*)0x7fff001fee5b = t847;
    *(uint8_t*)0x7fff001fee5a = t848;
    *(uint8_t*)0x7fff001fee59 = t849;
    *(uint64_t*)0x7fff001fee58 = v10620;

    // 0x140f2825f: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x19;
    *(uint8_t*)0x7fff001fee62 = 0x47;
    *(uint8_t*)0x7fff001fee61 = 0x36;
    *(uint64_t*)0x7fff001fee60 = v10603;

    // 0x140f28267: mov qword ptr [r12 + 0x168], 0x68
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = 0x68;

    // 0x1403ca85b: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x3c;
    *(uint8_t*)0x7fff001fed09 = 0xa8;
    *(uint64_t*)0x7fff001fed08 = 0x1403ca860;

    // 0x1403ca868: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x3c;
    *(uint8_t*)0x7fff001feec9 = 0xa8;
    *(uint64_t*)0x7fff001feec8 = 0x1403ca86c;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x1;
    *(uint64_t*)0x7fff001feec0 = v10823;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x19;
    *(uint8_t*)0x7fff001feeba = 0x47;
    *(uint8_t*)0x7fff001feeb9 = 0x36;
    *(uint64_t*)0x7fff001feeb8 = v10855;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feeb7 = t898;
    *(uint8_t*)0x7fff001feeb6 = t899;
    *(uint8_t*)0x7fff001feeb5 = t900;
    *(uint8_t*)0x7fff001feeb4 = t901;
    *(uint8_t*)0x7fff001feeb3 = t847;
    *(uint8_t*)0x7fff001feeb2 = t848;
    *(uint8_t*)0x7fff001feeb1 = t849;
    *(uint64_t*)0x7fff001feeb0 = v10853;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0x9;
    *(uint64_t*)0x7fff001fee88 = 0x1401b090d;

    // 0xb86a5ffbd15cc696: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t902;
    *(uint8_t*)0xd705e45cd4b0149c = t902;

    // 0xb86a5ffbd15cc698: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t903;
    *(uint8_t*)0xd705e45cd4b0149c = t903;

    // 0xb86a5ffbd15cc69a: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t904;
    *(uint8_t*)0xd705e45cd4b0149c = t904;

    // 0xb86a5ffbd15cc69c: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t905;
    *(uint8_t*)0xd705e45cd4b0149c = t905;

    // 0xb86a5ffbd15cc69e: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t906;
    *(uint8_t*)0xd705e45cd4b0149c = t906;

    // 0xb86a5ffbd15cc6a0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t907;
    *(uint8_t*)0xd705e45cd4b0149c = t907;

    // 0xb86a5ffbd15cc6a2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t908;
    *(uint8_t*)0xd705e45cd4b0149c = t908;

    // 0xb86a5ffbd15cc6a4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t909;
    *(uint8_t*)0xd705e45cd4b0149c = t909;

    // 0xb86a5ffbd15cc6a6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t910;
    *(uint8_t*)0xd705e45cd4b0149c = t910;

    // 0xb86a5ffbd15cc6a8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t911;
    *(uint8_t*)0xd705e45cd4b0149c = t911;

    // 0xb86a5ffbd15cc6aa: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t912;
    *(uint8_t*)0xd705e45cd4b0149c = t912;

    // 0xb86a5ffbd15cc6ac: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t913;
    *(uint8_t*)0xd705e45cd4b0149c = t913;

    // 0xb86a5ffbd15cc6ae: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t914;
    *(uint8_t*)0xd705e45cd4b0149c = t914;

    // 0xb86a5ffbd15cc6b0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t915;
    *(uint8_t*)0xd705e45cd4b0149c = t915;

    // 0xb86a5ffbd15cc6b2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t916;
    *(uint8_t*)0xd705e45cd4b0149c = t916;

    // 0xb86a5ffbd15cc6b4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t917;
    *(uint8_t*)0xd705e45cd4b0149c = t917;

    // 0xb86a5ffbd15cc6b6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t918;
    *(uint8_t*)0xd705e45cd4b0149c = t918;

    // 0xb86a5ffbd15cc6b8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t919;
    *(uint8_t*)0xd705e45cd4b0149c = t919;

    // 0xb86a5ffbd15cc6ba: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t920;
    *(uint8_t*)0xd705e45cd4b0149c = t920;

    // 0xb86a5ffbd15cc6bc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t921;
    *(uint8_t*)0xd705e45cd4b0149c = t921;

    // 0xb86a5ffbd15cc6be: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t922;
    *(uint8_t*)0xd705e45cd4b0149c = t922;

    // 0xb86a5ffbd15cc6c0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t923;
    *(uint8_t*)0xd705e45cd4b0149c = t923;

    // 0xb86a5ffbd15cc6c2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t924;
    *(uint8_t*)0xd705e45cd4b0149c = t924;

    // 0xb86a5ffbd15cc6c4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t925;
    *(uint8_t*)0xd705e45cd4b0149c = t925;

    // 0xb86a5ffbd15cc6c6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t926;
    *(uint8_t*)0xd705e45cd4b0149c = t926;

    // 0xb86a5ffbd15cc6c8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t927;
    *(uint8_t*)0xd705e45cd4b0149c = t927;

    // 0xb86a5ffbd15cc6ca: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t928;
    *(uint8_t*)0xd705e45cd4b0149c = t928;

    // 0xb86a5ffbd15cc6cc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t929;
    *(uint8_t*)0xd705e45cd4b0149c = t929;

    // 0xb86a5ffbd15cc6ce: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t930;
    *(uint8_t*)0xd705e45cd4b0149c = t930;

    // 0xb86a5ffbd15cc6d0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t931;
    *(uint8_t*)0xd705e45cd4b0149c = t931;

    // 0xb86a5ffbd15cc6d2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t932;
    *(uint8_t*)0xd705e45cd4b0149c = t932;

    // 0xb86a5ffbd15cc6d4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t933;
    *(uint8_t*)0xd705e45cd4b0149c = t933;

    // 0xb86a5ffbd15cc6d6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t934;
    *(uint8_t*)0xd705e45cd4b0149c = t934;

    // 0xb86a5ffbd15cc6d8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t935;
    *(uint8_t*)0xd705e45cd4b0149c = t935;

    // 0xb86a5ffbd15cc6da: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t936;
    *(uint8_t*)0xd705e45cd4b0149c = t936;

    // 0xb86a5ffbd15cc6dc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t937;
    *(uint8_t*)0xd705e45cd4b0149c = t937;

    // 0xb86a5ffbd15cc6de: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t938;
    *(uint8_t*)0xd705e45cd4b0149c = t938;

    // 0xb86a5ffbd15cc6e0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t939;
    *(uint8_t*)0xd705e45cd4b0149c = t939;

    // 0xb86a5ffbd15cc6e2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t940;
    *(uint8_t*)0xd705e45cd4b0149c = t940;

    // 0xb86a5ffbd15cc6e4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t941;
    *(uint8_t*)0xd705e45cd4b0149c = t941;

    // 0xb86a5ffbd15cc6e6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t942;
    *(uint8_t*)0xd705e45cd4b0149c = t942;
```
