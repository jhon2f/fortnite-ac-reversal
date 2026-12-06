# Devirtualized pseudocode — chain driver_140425805

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425805` |
| seed | `0x82e326fdd5ded4f2` |
| insns_emulated | `3617` |
| expected_insns | `959` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fd02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 6316 |
| stmts after lifting | 2115 |
| constant-only writes before fold | 1164 |
| constant-only writes after fold  | 1164 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 584 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fd04
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2848)
    t2 = zext<?>(v2851)
    t3 = zext<?>(v2859)
    t4 = zext<?>(v2862)
    t5 = (v2870 >> 0x1f)
    t6 = zext<?>(v2892)
    t7 = zext<?>(v2895)
    t8 = concat(0x0, ((v2912 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2920)
   t10 = (v2923 << 0x1f)
   t11 = (v2863 | v2925)
   t12 = (v2831 >> 0x3e)
   t13 = concat(extract<63:8>(v2921), ((v2951 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2912 == 1) ? 0x1 : 0x0) & ((v2951 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2912 == 1) ? 0x1 : 0x0) & ((v2951 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2939)))
   t16 = zext<?>(v2971)
   t17 = (v2972 << 0x3e)
   t18 = (v2932 & v2981)
   t19 = (v2983 | v2974)
   t20 = (v3029 - v2990)
   t21 = zext<?>(v3432)
   t22 = zext<?>(v3437)
   t23 = zext<?>(v3453)
   t24 = (v3454 << 0x1f)
   t25 = (v3438 | v3464)
   t26 = zext<?>(v3478)
   t27 = concat(extract<63:8>(v2939), (extract<7:0>(v2939) + zext<?>(v3488)))
   t28 = zext<?>(v3503)
   t29 = (v3504 << 0x3e)
   t30 = (v3471 & v3513)
   t31 = (v3515 | v3506)
   t32 = (v3540 - v3522)
   t33 = zext<?>(v3580)
   t34 = zext<?>(v3601)
   t35 = zext<?>(v3604)
   t36 = zext<?>(v3612)
   t37 = zext<?>(v3620)
   t38 = zext<?>(v3635)
   t39 = zext<?>(v3638)
   t40 = concat(extract<63:16>(v3639), extract<15:0>(v3638))
   t41 = zext<?>(v3685)
   t42 = zext<?>(v3694)
   t43 = zext<?>(v3702)
   t44 = (v4564 ^ v4560)
   t45 = (v4566 * v4560)
   t46 = (v4577 >> 0x3c)
   t47 = (v4586 >> 0x20)
   t48 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t49 = (v4604 ^ v4602)
   t50 = (v4606 * v4602)
   t51 = (v4617 >> 0x3c)
   t52 = (v4626 >> 0x20)
   t53 = (v4628 >> (zext<64>(extract<7:0>(v4619)) & 0x3f))
   t54 = (v4595 ^ v4573)
   t55 = (v4642 * v4560)
   t56 = (v4635 ^ v4613)
   t57 = (v4653 * v4602)
   t58 = (v4660 ^ v4649)
   t59 = (v4671 ^ v4664)
   t60 = (v4682 ^ v4680)
   t61 = (v4684 * v4680)
   t62 = (v4695 >> 0x3c)
   t63 = (v4704 >> 0x20)
   t64 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t65 = (v4713 ^ v4691)
   t66 = (v4720 * v4680)
   t67 = (v4727 ^ v4649)
   t68 = (v4738 ^ v4731)
   t69 = (v4749 ^ v4747)
   t70 = (v4751 * v4747)
   t71 = (v4762 >> 0x3c)
   t72 = (v4771 >> 0x20)
   t73 = (v4773 >> (zext<64>(extract<7:0>(v4764)) & 0x3f))
   t74 = (v4740 | v4673)
   t75 = (v4780 ^ v4758)
   t76 = (v4794 * v4747)
   t77 = (v4801 ^ v4649)
   t78 = (v4812 ^ v4805)
   t79 = (v4814 | v4787)
   t80 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4872)
   t82 = (v4562 ^ v4893)
   t83 = (v4895 * v4893)
   t84 = (v4906 >> 0x3c)
   t85 = (v4915 >> 0x20)
   t86 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
   t87 = (v4924 ^ v4902)
   t88 = (v4931 * v4893)
   t89 = (v4938 ^ v4649)
   t90 = (v4942 - v4949)
   t91 = (v4965 + v4957)
   t92 = (v4967 * v4880)
   t93 = (v4975 + v4949)
   t94 = (v5185 - v4979)
   t95 = (v5380 - v4979)
   t96 = (v5403 + v5395)
   t97 = (v5453 ^ v5449)
   t98 = (v5455 * v5449)
   t99 = (v5466 >> 0x3c)
  t100 = (v5475 >> 0x20)
  t101 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t102 = (v5484 ^ v5462)
  t103 = (v5508 * v5449)
  t104 = (v5521 ^ v5519)
  t105 = (v5523 * v5519)
  t106 = (v5534 >> 0x3c)
  t107 = (v5543 >> 0x20)
  t108 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t109 = (v5552 ^ v5530)
  t110 = (v5559 * v5519)
  t111 = (v5515 ^ v5566)
  t112 = (v5579 ^ v5577)
  t113 = (v5581 * v5577)
  t114 = (v5592 >> 0x3c)
  t115 = (v5601 >> 0x20)
  t116 = (v5603 >> (zext<64>(extract<7:0>(v5594)) & 0x3f))
  t117 = (v5617 ^ v5570)
  t118 = (v5610 ^ v5588)
  t119 = (v5626 * v5577)
  t120 = (v5633 ^ v5566)
  t121 = (v5644 ^ v5637)
  t122 = (v5646 | v5619)
  t123 = (v5662 ^ v5660)
  t124 = (v5664 * v5660)
  t125 = (v5675 >> 0x3c)
  t126 = (v5684 >> 0x20)
  t127 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
  t128 = (v5693 ^ v5671)
  t129 = (v5700 * v5660)
  t130 = (v5707 ^ v5566)
  t131 = (v5718 ^ v5711)
  t132 = (v5748 - v5740)
  t133 = (v5720 | v5653)
  t134 = concat(0x0, ((v5776 == 1) ? 0x1 : 0x0))
  t135 = (v5451 ^ v5787)
  t136 = (v5789 * v5787)
  t137 = (v5800 >> 0x3c)
  t138 = (v5809 >> 0x20)
  t139 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t140 = (v5818 ^ v5796)
  t141 = (v5825 * v5787)
  t142 = (v5832 ^ v5566)
  t143 = (v5836 - v4979)
  t144 = (v5875 + v5867)
  t145 = (v5740 + v3054)
  t146 = (v5901 + v5893)
  t147 = zext<?>(v5952)
  t148 = (v5955 - v5953)
  t149 = (v5971 - v5953)
  t150 = (v6005 | v4829)
  t151 = (v5989 * v6007)
  t152 = (v5981 + v6025)
  t153 = (v5997 - v6025)
  t154 = (v6466 - v6439)
  t155 = (v6468 * v6459)
  t156 = (v6476 + v6439)
  t157 = (v6499 * v6459)
  t158 = (v6507 + v6439)
  t159 = (v6541 - v6534)
  t160 = (v6551 + v6543)
  t161 = (v6553 * v6459)
  t162 = (v6567 + v6561)
  t163 = (v6682 * v6446)
  t164 = (v6690 - v6708)
  t165 = (v6674 - v6708)
  t166 = (v6698 - v6708)
  t167 = (v6708 + v6649)
  t168 = (v6794 + v6786)
  t169 = (v6831 - v6829)
  t170 = (v7141 - v7145)
  t171 = (v7155 + v7145)
  t172 = (v7161 * v7159)
  t173 = (v7143 - v7167)
  t174 = (v7181 * v7169)
  t175 = (v7167 + v7188)
  t176 = (v7145 - v7203)
  t177 = (v7211 + v7155)
  t178 = (v7257 * v4873)
  t179 = (v7163 - v7203)
  t180 = (v7247 - v7265)
  t181 = (v7305 + v7297)
  t182 = (v7329 + v7321)
  t183 = (v7169 - v7425)
  t184 = (v7559 + v7551)
  t185 = (v7581 + v7265)
  t186 = (v7621 + v7613)
  t187 = (v7623 + v5915)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<31:0>(v2831)
  t273 = (v2848 & 0x7fffffff)
  t274 = extract<31:0>((0x1c + v2831))
  t275 = (v2859 & 0x7fffffff)
  t276 = extract<63:56>(v2831)
  t277 = extract<55:48>(v2831)
  t278 = extract<47:40>(v2831)
  t279 = extract<39:32>(v2831)
  t280 = extract<31:24>(v2831)
  t281 = extract<23:16>(v2831)
  t282 = extract<15:8>(v2831)
  t283 = extract<31:0>(v2883)
  t284 = (v2892 & 0x7fffffff)
  t285 = (v2862 - 0x1c)
  t286 = extract<31:0>((v2918 + v2883))
  t287 = (v2920 & 0x7fffffff)
  t288 = ((((v2912 == 1) ? 0x1 : 0x0) & ((v2951 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2939))
  t289 = zext<?>(v2970)
  t290 = extract<63:56>(v3067)
  t291 = extract<55:48>(v3067)
  t292 = extract<47:40>(v3067)
  t293 = extract<39:32>(v3067)
  t294 = extract<31:24>(v3067)
  t295 = extract<23:16>(v3067)
  t296 = extract<15:8>(v3067)
  t297 = extract<63:56>(v3080)
  t298 = extract<55:48>(v3080)
  t299 = extract<47:40>(v3080)
  t300 = extract<39:32>(v3080)
  t301 = extract<31:24>(v3080)
  t302 = extract<23:16>(v3080)
  t303 = extract<15:8>(v3080)
  t304 = extract<63:56>(v3106)
  t305 = extract<55:48>(v3106)
  t306 = extract<47:40>(v3106)
  t307 = extract<39:32>(v3106)
  t308 = extract<31:24>(v3106)
  t309 = extract<23:16>(v3106)
  t310 = extract<15:8>(v3106)
  t311 = extract<63:56>(v3119)
  t312 = extract<55:48>(v3119)
  t313 = extract<47:40>(v3119)
  t314 = extract<39:32>(v3119)
  t315 = extract<31:24>(v3119)
  t316 = extract<23:16>(v3119)
  t317 = extract<15:8>(v3119)
  t318 = extract<63:56>(v3158)
  t319 = extract<55:48>(v3158)
  t320 = extract<47:40>(v3158)
  t321 = extract<39:32>(v3158)
  t322 = extract<31:24>(v3158)
  t323 = extract<23:16>(v3158)
  t324 = extract<15:8>(v3158)
  t325 = extract<63:56>(v3184)
  t326 = extract<55:48>(v3184)
  t327 = extract<47:40>(v3184)
  t328 = extract<39:32>(v3184)
  t329 = extract<31:24>(v3184)
  t330 = extract<23:16>(v3184)
  t331 = extract<15:8>(v3184)
  t332 = extract<63:56>(v3223)
  t333 = extract<55:48>(v3223)
  t334 = extract<47:40>(v3223)
  t335 = extract<39:32>(v3223)
  t336 = extract<31:24>(v3223)
  t337 = extract<23:16>(v3223)
  t338 = extract<15:8>(v3223)
  t339 = extract<63:56>(v3236)
  t340 = extract<55:48>(v3236)
  t341 = extract<47:40>(v3236)
  t342 = extract<39:32>(v3236)
  t343 = extract<31:24>(v3236)
  t344 = extract<23:16>(v3236)
  t345 = extract<15:8>(v3236)
  t346 = extract<31:0>((0x20 + v3430))
  t347 = (v3432 & 0x7fffffff)
  t348 = (v3437 - v2851)
  t349 = (extract<31:0>(v2883) + zext<?>(v3447))
  t350 = (v3453 & 0x7fffffff)
  t351 = (v3478 - v2895)
  t352 = (extract<7:0>(v2939) + zext<?>(v3488))
  t353 = zext<?>(v3502)
  t354 = extract<63:56>(v3522)
  t355 = extract<55:48>(v3522)
  t356 = extract<47:40>(v3522)
  t357 = extract<39:32>(v3522)
  t358 = extract<31:24>(v3522)
  t359 = extract<23:16>(v3522)
  t360 = extract<15:8>(v3522)
  t361 = extract<63:56>(v3552)
  t362 = extract<55:48>(v3552)
  t363 = extract<47:40>(v3552)
  t364 = extract<39:32>(v3552)
  t365 = extract<31:24>(v3552)
  t366 = extract<23:16>(v3552)
  t367 = extract<15:8>(v3552)
  t368 = extract<31:0>(v3571)
  t369 = (v3601 & 0x1fffff)
  t370 = (v3580 & 0x1fffff)
  t371 = (v3635 >> 0x15)
  t372 = extract<31:0>(v3677)
  t373 = (v3685 << 0x15)
  t374 = (v3694 | v3620)
  t375 = (extract<31:0>(v4870) & 0x1)
  t376 = extract<63:56>(v4873)
  t377 = extract<55:48>(v4873)
  t378 = extract<47:40>(v4873)
  t379 = extract<39:32>(v4873)
  t380 = extract<31:24>(v4872)
  t381 = extract<23:16>(v4872)
  t382 = extract<15:8>(v4872)
  t383 = extract<31:24>(v3702)
  t384 = extract<23:16>(v3702)
  t385 = extract<15:8>(v3702)
  t386 = extract<7:0>(v3702)
  t387 = extract<63:56>(v5915)
  t388 = extract<55:48>(v5915)
  t389 = extract<47:40>(v5915)
  t390 = extract<39:32>(v5915)
  t391 = extract<31:24>(v5915)
  t392 = extract<23:16>(v5915)
  t393 = extract<15:8>(v5915)
  t394 = extract<31:0>(v3080)
  t395 = extract<63:56>(v6007)
  t396 = extract<55:48>(v6007)
  t397 = extract<47:40>(v6007)
  t398 = extract<39:32>(v6007)
  t399 = extract<31:24>(v6007)
  t400 = extract<23:16>(v6007)
  t401 = extract<15:8>(v6007)
  t402 = extract<63:56>(v6067)
  t403 = extract<55:48>(v6067)
  t404 = extract<47:40>(v6067)
  t405 = extract<39:32>(v6067)
  t406 = extract<31:24>(v6067)
  t407 = extract<23:16>(v6067)
  t408 = extract<15:8>(v6067)
  t409 = extract<63:56>(v6330)
  t410 = extract<55:48>(v6330)
  t411 = extract<47:40>(v6330)
  t412 = extract<39:32>(v6330)
  t413 = extract<31:24>(v6330)
  t414 = extract<23:16>(v6330)
  t415 = extract<15:8>(v6330)
  t416 = extract<63:56>(v6345)
  t417 = extract<55:48>(v6345)
  t418 = extract<47:40>(v6345)
  t419 = extract<39:32>(v6345)
  t420 = extract<31:24>(v6345)
  t421 = extract<23:16>(v6345)
  t422 = extract<15:8>(v6345)
  t423 = extract<63:56>(v6480)
  t424 = extract<55:48>(v6480)
  t425 = extract<47:40>(v6480)
  t426 = extract<39:32>(v6480)
  t427 = extract<31:24>(v6480)
  t428 = extract<23:16>(v6480)
  t429 = extract<15:8>(v6480)
  t430 = extract<63:56>(v6511)
  t431 = extract<55:48>(v6511)
  t432 = extract<47:40>(v6511)
  t433 = extract<39:32>(v6511)
  t434 = extract<31:24>(v6511)
  t435 = extract<23:16>(v6511)
  t436 = extract<15:8>(v6511)
  t437 = extract<63:56>(v6575)
  t438 = extract<55:48>(v6575)
  t439 = extract<47:40>(v6575)
  t440 = extract<39:32>(v6575)
  t441 = extract<31:24>(v6575)
  t442 = extract<23:16>(v6575)
  t443 = extract<15:8>(v6575)
  t444 = extract<63:56>(v6810)
  t445 = extract<55:48>(v6810)
  t446 = extract<47:40>(v6810)
  t447 = extract<39:32>(v6810)
  t448 = extract<31:24>(v6810)
  t449 = extract<23:16>(v6810)
  t450 = extract<15:8>(v6810)
  t451 = extract<63:56>(v6845)
  t452 = extract<55:48>(v6845)
  t453 = extract<47:40>(v6845)
  t454 = extract<39:32>(v6845)
  t455 = extract<31:24>(v6845)
  t456 = extract<23:16>(v6845)
  t457 = extract<15:8>(v6845)
  t458 = extract<63:56>(v7188)
  t459 = extract<55:48>(v7188)
  t460 = extract<47:40>(v7188)
  t461 = extract<39:32>(v7188)
  t462 = extract<31:24>(v7188)
  t463 = extract<23:16>(v7188)
  t464 = extract<15:8>(v7188)
  t465 = extract<63:56>(v7471)
  t466 = extract<55:48>(v7471)
  t467 = extract<47:40>(v7471)
  t468 = extract<39:32>(v7471)
  t469 = extract<31:24>(v7471)
  t470 = extract<23:16>(v7471)
  t471 = extract<15:8>(v7471)
  t472 = extract<7:0>(v7697)
  t473 = (0x2 * extract<7:0>(v7697))
  t474 = (0x3 * extract<7:0>(v7697))
  t475 = (0x4 * extract<7:0>(v7697))
  t476 = (0x5 * extract<7:0>(v7697))
  t477 = (0x6 * extract<7:0>(v7697))
  t478 = (0x7 * extract<7:0>(v7697))
  t479 = (0x8 * extract<7:0>(v7697))
  t480 = (0x9 * extract<7:0>(v7697))
  t481 = (0xa * extract<7:0>(v7697))
  t482 = (0xb * extract<7:0>(v7697))
  t483 = (0xc * extract<7:0>(v7697))
  t484 = (0xd * extract<7:0>(v7697))
  t485 = (0xe * extract<7:0>(v7697))
  t486 = (0xf * extract<7:0>(v7697))
  t487 = (0x10 * extract<7:0>(v7697))
  t488 = (0x11 * extract<7:0>(v7697))
  t489 = (0x12 * extract<7:0>(v7697))
  t490 = (0x13 * extract<7:0>(v7697))
  t491 = (0x14 * extract<7:0>(v7697))
  t492 = (0x15 * extract<7:0>(v7697))
  t493 = (0x16 * extract<7:0>(v7697))
  t494 = (0x17 * extract<7:0>(v7697))
  t495 = (0x18 * extract<7:0>(v7697))
  t496 = (0x19 * extract<7:0>(v7697))
  t497 = (0x1a * extract<7:0>(v7697))
  t498 = (0x1b * extract<7:0>(v7697))
  t499 = (0x1c * extract<7:0>(v7697))
  t500 = (0x1d * extract<7:0>(v7697))
  t501 = (0x1e * extract<7:0>(v7697))
  t502 = (0x1f * extract<7:0>(v7697))
  t503 = (0x20 * extract<7:0>(v7697))
  t504 = (0x21 * extract<7:0>(v7697))
  t505 = (0x22 * extract<7:0>(v7697))
  t506 = (0x23 * extract<7:0>(v7697))
  t507 = (0x24 * extract<7:0>(v7697))
  t508 = (0x25 * extract<7:0>(v7697))
  t509 = (0x26 * extract<7:0>(v7697))
  t510 = (0x27 * extract<7:0>(v7697))
  t511 = (0x28 * extract<7:0>(v7697))
  t512 = (0x29 * extract<7:0>(v7697))
  t513 = (0x2a * extract<7:0>(v7697))
  t514 = (0x2b * extract<7:0>(v7697))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170ce62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bc37ad: mov rbp, rsp
    rbp = v2809;

    // 0x141bc37b7: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141bc37bf: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x141bc37d0: mov r15d, r10d
    r15 = t1;

    // 0x141bc37d3: and r15d, ecx
    r15 = t2;

    // 0x141bc37d6: lea r8d, [r10 + 0x1c]
    r8 = t3;

    // 0x141bc37da: and r8d, ecx
    r8 = t4;

    // 0x141bc37dd: mov r9, r10
    r9 = v2831;

    // 0x141bc37e7: shr r9, 0x1f
    r9 = t5;

    // 0x141bc37eb: mov rsi, r12
    rsi = v2673;

    // 0x141bc37ee: mov r12d, r9d
    r12 = t6;

    // 0x141bc37f1: and r12d, ecx
    r12 = t7;

    // 0x141bc37fa: setb al
    rax = t8;

    // 0x141bc37fd: lea ecx, [rax + r9]
    rcx = t9;

    // 0x141bc3801: mov rdx, rcx
    rdx = v2921;

    // 0x141bc3804: shl rdx, 0x1f
    rdx = t10;

    // 0x141bc3808: or r8, rdx
    r8 = t11;

    // 0x141bc380b: shr r10, 0x3e
    r10 = t12;

    // 0x141bc3815: sete cl
    rcx = t13;

    // 0x141bc3818: and al, cl
    rax = t14;

    // 0x141bc381a: add al, r10b
    rax = t15;

    // 0x141bc381d: movzx eax, al
    rax = t16;

    // 0x141bc3820: shl rax, 0x3e
    rax = t17;

    // 0x141bc382e: and r8, rcx
    r8 = t18;

    // 0x141bc3831: or r8, rax
    r8 = t19;

    // 0x141bc3851: mov r13, r11
    r13 = v3027;

    // 0x141bc3854: sub r13, r8
    r13 = t20;

    // 0x141bc3857: imul r13, rcx
    r13 = v3031;

    // 0x141bc385f: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x141bc3869: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x141bc3871: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x141bc3887: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x141bc388f: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x141bc389a: mov rax, qword ptr [rsi + 0xa8]
    rax = v2315;

    // 0x141bc38a5: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141bc38b0: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x141bc38bb: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x141bc38c6: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x141bc38f0: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x141bc38fb: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x141bc3909: mov rax, qword ptr [rsi + 0x198]
    rax = v2729;

    // 0x141bc3914: mov rax, qword ptr [rsi + 0x1a0]
    rax = v2742;

    // 0x141bc3975: mov rax, qword ptr [rbp - 0x98]
    rax = v2831;

    // 0x141bc397c: lea edx, [rax + 0x20]
    rdx = t21;

    // 0x141bc3984: and edx, ecx
    rdx = t22;

    // 0x141bc3989: adc r9d, 0
    r9 = t23;

    // 0x141bc398d: mov eax, r9d
    rax = t23;

    // 0x141bc3990: shl r9, 0x1f
    r9 = t24;

    // 0x141bc3994: or rdx, r9
    rdx = t25;

    // 0x141bc3997: and eax, ecx
    rax = t26;

    // 0x141bc399c: adc r10b, 0
    r10 = t27;

    // 0x141bc39a0: movzx eax, r10b
    rax = t28;

    // 0x141bc39a4: shl rax, 0x3e
    rax = t29;

    // 0x141bc39b2: and rdx, rcx
    rdx = t30;

    // 0x141bc39b5: or rdx, rax
    rdx = t31;

    // 0x141bc39bc: mov rax, r11
    rax = v3027;

    // 0x141bc39bf: sub rax, rdx
    rax = t32;

    // 0x141bc39c2: mov r8, qword ptr [rbp - 0x40]
    r8 = v3014;

    // 0x141bc39c6: imul rax, r8
    rax = v3542;

    // 0x141bc39d3: mov r9, qword ptr [rbp - 0x78]
    r9 = v3158;

    // 0x141bc39da: lea ecx, [rax + r9]
    rcx = t33;

    // 0x141bc39de: mov esi, ecx
    rsi = t33;

    // 0x141bc39e0: sub ecx, edx
    rcx = t33;

    // 0x141bc39e2: sub ecx, edx
    rcx = t33;

    // 0x141bc39e4: mov edi, r9d
    rdi = t34;

    // 0x141bc39e7: and edi, r14d
    rdi = t35;

    // 0x141bc39ea: and esi, r14d
    rsi = t36;

    // 0x141bc39ed: and ecx, r14d
    rcx = t37;

    // 0x141bc39f3: mov r15d, r9d
    r15 = t38;

    // 0x141bc39f6: shr r15d, 0x15
    r15 = t39;

    // 0x141bc3a05: adc r15w, ax
    r15 = t40;

    // 0x141bc3a09: sub r15d, edx
    r15 = t41;

    // 0x141bc3a0c: shl r15d, 0x15
    r15 = t42;

    // 0x141bc3a10: or r15d, ecx
    r15 = t43;

    // 0x141bc3a1d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2833;

    // 0x141bc3a41: imul rcx, r8
    rcx = v3740;

    // 0x141bc3a45: mov r9, r8
    r9 = v3550;

    // 0x141bc3a65: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3132;

    // 0x141bc3a86: add rdi, rax
    rdi = v3828;

    // 0x141bc3a90: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3171;

    // 0x141bc3a94: mov rsi, rdi
    rsi = v3859;

    // 0x141bc3aa5: mov rax, rsi
    rax = v3863;

    // 0x141bc3aab: mov rcx, rax
    rcx = v3874;

    // 0x141bc3abd: mov rdx, rdi
    rdx = v3859;

    // 0x141bc3ae4: mov r12, r10
    r12 = v3712;

    // 0x141bc3ae7: add rax, rcx
    rax = v3879;

    // 0x141bc3af9: add rsi, rsi
    rsi = v3963;

    // 0x141bc3b06: lea rcx, [rax + rdi]
    rcx = v3978;

    // 0x141bc3b0a: mov r10, rcx
    r10 = v3980;

    // 0x141bc3b0d: sub rcx, rsi
    rcx = v3980;

    // 0x141bc3b16: mov r13, rax
    r13 = v3945;

    // 0x141bc3b58: mov rax, r13
    rax = v4099;

    // 0x141bc3b78: imul rcx, r8
    rcx = v4126;

    // 0x141bc3ba6: mov rdi, rcx
    rdi = v4171;

    // 0x141bc3ba9: mov rsi, rcx
    rsi = v4171;

    // 0x141bc3bac: xor rdi, rax
    rdi = v4175;

    // 0x141bc3bb3: mov rcx, rdi
    rcx = v4188;

    // 0x141bc3bba: mov rdx, rdi
    rdx = v4188;

    // 0x141bc3bce: mov r11, rsi
    r11 = v4179;

    // 0x141bc3bd1: xor r11, r10
    r11 = v4217;

    // 0x141bc3bd8: mov rcx, r11
    rcx = v4228;

    // 0x141bc3bdf: mov rbx, r11
    rbx = v4228;

    // 0x141bc3c01: mov r10, rsi
    r10 = v4179;

    // 0x141bc3c04: xor r10, rdi
    r10 = v4279;

    // 0x141bc3c0b: mov rcx, r10
    rcx = v4290;

    // 0x141bc3c12: mov rax, r10
    rax = v4290;

    // 0x141bc3c30: mov r10, rsi
    r10 = v4179;

    // 0x141bc3c3a: xor r10, rdi
    r10 = v4337;

    // 0x141bc3c41: mov rcx, r10
    rcx = v4359;

    // 0x141bc3c48: mov r11, r10
    r11 = v4359;

    // 0x141bc3ca0: mov r11, rsi
    r11 = v4179;

    // 0x141bc3ca3: xor r11, r10
    r11 = v4468;

    // 0x141bc3caa: mov rcx, r11
    rcx = v4479;

    // 0x141bc3cb1: mov rbx, r11
    rbx = v4479;

    // 0x141bc3cdc: mov rsi, rcx
    rsi = v4540;

    // 0x141bc3ced: mov rax, qword ptr [rbp - 0x18]
    rax = v3106;

    // 0x141bc3cf1: mov r10, rax
    r10 = v4562;

    // 0x141bc3cf4: xor r10, rdi
    r10 = t44;

    // 0x141bc3cf7: imul r10, rdi
    r10 = t45;

    // 0x141bc3cfb: mov rcx, r10
    rcx = v4573;

    // 0x141bc3cfe: shr rcx, 0x3c
    rcx = t46;

    // 0x141bc3d02: mov rdx, r10
    rdx = v4573;

    // 0x141bc3d05: shr rdx, 0x20
    rdx = t47;

    // 0x141bc3d09: shr rdx, cl
    rdx = t48;

    // 0x141bc3d16: mov rbx, rax
    rbx = v4562;

    // 0x141bc3d19: xor rbx, r11
    rbx = t49;

    // 0x141bc3d1c: imul rbx, r11
    rbx = t50;

    // 0x141bc3d20: mov rcx, rbx
    rcx = v4613;

    // 0x141bc3d23: shr rcx, 0x3c
    rcx = t51;

    // 0x141bc3d27: mov r14, rbx
    r14 = v4613;

    // 0x141bc3d2a: shr r14, 0x20
    r14 = t52;

    // 0x141bc3d2e: shr r14, cl
    r14 = t53;

    // 0x141bc3d31: xor rdx, r10
    rdx = t54;

    // 0x141bc3d34: imul rdx, rdi
    rdx = t55;

    // 0x141bc3d38: xor r14, rbx
    r14 = t56;

    // 0x141bc3d3b: imul r14, r11
    r14 = t57;

    // 0x141bc3d3f: xor r14, rdx
    r14 = t58;

    // 0x141bc3d4c: xor r11, r14
    r11 = t59;

    // 0x141bc3d59: mov r10, rax
    r10 = v4562;

    // 0x141bc3d5c: xor r10, rdi
    r10 = t60;

    // 0x141bc3d5f: imul r10, rdi
    r10 = t61;

    // 0x141bc3d63: mov rcx, r10
    rcx = v4691;

    // 0x141bc3d66: shr rcx, 0x3c
    rcx = t62;

    // 0x141bc3d6a: mov r14, r10
    r14 = v4691;

    // 0x141bc3d6d: shr r14, 0x20
    r14 = t63;

    // 0x141bc3d71: shr r14, cl
    r14 = t64;

    // 0x141bc3d74: xor r14, r10
    r14 = t65;

    // 0x141bc3d77: imul r14, rdi
    r14 = t66;

    // 0x141bc3d7b: xor r14, rdx
    r14 = t67;

    // 0x141bc3d88: xor rbx, r14
    rbx = t68;

    // 0x141bc3d95: mov r10, rax
    r10 = v4562;

    // 0x141bc3d98: xor r10, rdi
    r10 = t69;

    // 0x141bc3d9b: imul r10, rdi
    r10 = t70;

    // 0x141bc3d9f: mov rcx, r10
    rcx = v4758;

    // 0x141bc3da2: shr rcx, 0x3c
    rcx = t71;

    // 0x141bc3da6: mov r14, r10
    r14 = v4758;

    // 0x141bc3da9: shr r14, 0x20
    r14 = t72;

    // 0x141bc3dad: shr r14, cl
    r14 = t73;

    // 0x141bc3db0: or rbx, r11
    rbx = t74;

    // 0x141bc3db3: xor r14, r10
    r14 = t75;

    // 0x141bc3db6: imul r14, rdi
    r14 = t76;

    // 0x141bc3dba: xor r14, rdx
    r14 = t77;

    // 0x141bc3dc7: xor rcx, r14
    rcx = t78;

    // 0x141bc3dd1: mov rdi, r9
    rdi = v3752;

    // 0x141bc3de4: sub r11, r8
    r11 = v4847;

    // 0x141bc3de7: imul r11, rsi
    r11 = v4849;

    // 0x141bc3deb: or rcx, rbx
    rcx = t79;

    // 0x141bc3df3: sete cl
    rcx = t80;

    // 0x141bc3df6: and ecx, edi
    rcx = t81;

    // 0x141bc3df8: mov rsi, rcx
    rsi = v4873;

    // 0x141bc3e09: xor rax, rdi
    rax = t82;

    // 0x141bc3e0c: imul rax, rdi
    rax = t83;

    // 0x141bc3e10: mov rcx, rax
    rcx = v4902;

    // 0x141bc3e13: shr rcx, 0x3c
    rcx = t84;

    // 0x141bc3e17: mov rbx, rax
    rbx = v4902;

    // 0x141bc3e1a: shr rbx, 0x20
    rbx = t85;

    // 0x141bc3e1e: shr rbx, cl
    rbx = t86;

    // 0x141bc3e21: xor rbx, rax
    rbx = t87;

    // 0x141bc3e24: imul rbx, rdi
    rbx = t88;

    // 0x141bc3e28: xor rbx, rdx
    rbx = t89;

    // 0x141bc3e2b: add r11, r8
    r11 = v4857;

    // 0x141bc3e2e: sub rbx, r11
    rbx = t90;

    // 0x141bc3e3b: add r10, rbx
    r10 = t91;

    // 0x141bc3e3e: imul r10, rsi
    r10 = t92;

    // 0x141bc3e42: add r10, r11
    r10 = t93;

    // 0x141bc3e4f: mov r8, qword ptr [rbp - 0x60]
    r8 = v3249;

    // 0x141bc3e53: mov rdi, r8
    rdi = v4989;

    // 0x141bc3e5d: mov rcx, rdi
    rcx = v5000;

    // 0x141bc3e64: mov rax, rdi
    rax = v5000;

    // 0x141bc3e78: mov rbx, r8
    rbx = v4989;

    // 0x141bc3e82: mov rcx, rbx
    rcx = v5040;

    // 0x141bc3e89: mov r14, rbx
    r14 = v5040;

    // 0x141bc3ebb: mov r11, r8
    r11 = v4989;

    // 0x141bc3ec5: mov rcx, r11
    rcx = v5118;

    // 0x141bc3ecc: mov rbx, r11
    rbx = v5118;

    // 0x141bc3eed: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3771;

    // 0x141bc3f03: sub r12, r10
    r12 = t94;

    // 0x141bc3f21: mov r11, r8
    r11 = v4989;

    // 0x141bc3f2b: mov rcx, r11
    rcx = v5232;

    // 0x141bc3f32: mov r14, r11
    r14 = v5232;

    // 0x141bc3f3c: mov rcx, qword ptr [rbp - 8]
    rcx = v3552;

    // 0x141bc3f40: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3522;

    // 0x141bc3f84: mov rcx, r8
    rcx = v5340;

    // 0x141bc3f8b: mov r11, r8
    r11 = v5340;

    // 0x141bc3f9f: sub r11, r10
    r11 = t95;

    // 0x141bc3fa2: sub r11, r12
    r11 = v5387;

    // 0x141bc3faf: add rdi, r11
    rdi = t96;

    // 0x141bc3fc2: mov r15, qword ptr [rbp - 0x48]
    r15 = v2833;

    // 0x141bc3fda: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3119;

    // 0x141bc3fde: mov r11, rsi
    r11 = v5451;

    // 0x141bc3fe1: xor r11, r8
    r11 = t97;

    // 0x141bc3fe4: imul r11, r8
    r11 = t98;

    // 0x141bc3fe8: mov rcx, r11
    rcx = v5462;

    // 0x141bc3feb: shr rcx, 0x3c
    rcx = t99;

    // 0x141bc3fef: mov rax, r11
    rax = v5462;

    // 0x141bc3ff2: shr rax, 0x20
    rax = t100;

    // 0x141bc3ff6: shr rax, cl
    rax = t101;

    // 0x141bc4003: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4148;

    // 0x141bc400a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3840;

    // 0x141bc4015: xor rax, r11
    rax = t102;

    // 0x141bc4018: imul rax, r8
    rax = t103;

    // 0x141bc4026: mov r11, rsi
    r11 = v5451;

    // 0x141bc4029: xor r11, r8
    r11 = t104;

    // 0x141bc402c: imul r11, r8
    r11 = t105;

    // 0x141bc4030: mov rcx, r11
    rcx = v5530;

    // 0x141bc4033: shr rcx, 0x3c
    rcx = t106;

    // 0x141bc4037: mov r9, r11
    r9 = v5530;

    // 0x141bc403a: shr r9, 0x20
    r9 = t107;

    // 0x141bc403e: shr r9, cl
    r9 = t108;

    // 0x141bc4041: xor r9, r11
    r9 = t109;

    // 0x141bc4044: imul r9, r8
    r9 = t110;

    // 0x141bc4048: xor rax, r9
    rax = t111;

    // 0x141bc4055: mov r11, rsi
    r11 = v5451;

    // 0x141bc4058: xor r11, r8
    r11 = t112;

    // 0x141bc405b: imul r11, r8
    r11 = t113;

    // 0x141bc405f: mov rcx, r11
    rcx = v5588;

    // 0x141bc4062: shr rcx, 0x3c
    rcx = t114;

    // 0x141bc4066: mov r14, r11
    r14 = v5588;

    // 0x141bc4069: shr r14, 0x20
    r14 = t115;

    // 0x141bc406d: shr r14, cl
    r14 = t116;

    // 0x141bc407a: xor rcx, rax
    rcx = t117;

    // 0x141bc407d: xor r14, r11
    r14 = t118;

    // 0x141bc4080: imul r14, r8
    r14 = t119;

    // 0x141bc4084: xor r14, r9
    r14 = t120;

    // 0x141bc4091: xor rbx, r14
    rbx = t121;

    // 0x141bc4094: or rbx, rcx
    rbx = t122;

    // 0x141bc40a1: mov r8, rsi
    r8 = v5451;

    // 0x141bc40a4: xor r8, rax
    r8 = t123;

    // 0x141bc40a7: imul r8, rax
    r8 = t124;

    // 0x141bc40ab: mov rcx, r8
    rcx = v5671;

    // 0x141bc40ae: shr rcx, 0x3c
    rcx = t125;

    // 0x141bc40b2: mov r11, r8
    r11 = v5671;

    // 0x141bc40b5: shr r11, 0x20
    r11 = t126;

    // 0x141bc40b9: shr r11, cl
    r11 = t127;

    // 0x141bc40bc: xor r11, r8
    r11 = t128;

    // 0x141bc40bf: imul r11, rax
    r11 = t129;

    // 0x141bc40c3: xor r11, r9
    r11 = t130;

    // 0x141bc40d0: xor rcx, r11
    rcx = t131;

    // 0x141bc40d6: mov r15, qword ptr [rbp - 8]
    r15 = v5436;

    // 0x141bc40e1: add r8, r10
    r8 = v4979;

    // 0x141bc40ee: sub r11, r8
    r11 = t132;

    // 0x141bc40fb: or rcx, rbx
    rcx = t133;

    // 0x141bc40fe: sete r14b
    r14 = t134;

    // 0x141bc410f: xor rsi, rbx
    rsi = t135;

    // 0x141bc4112: imul rsi, rbx
    rsi = t136;

    // 0x141bc4116: mov rcx, rsi
    rcx = v5796;

    // 0x141bc4119: shr rcx, 0x3c
    rcx = t137;

    // 0x141bc411d: mov r14, rsi
    r14 = v5796;

    // 0x141bc4120: shr r14, 0x20
    r14 = t138;

    // 0x141bc4124: shr r14, cl
    r14 = t139;

    // 0x141bc4127: xor r14, rsi
    r14 = t140;

    // 0x141bc412a: imul r14, rbx
    r14 = t141;

    // 0x141bc412e: xor r14, r9
    r14 = t142;

    // 0x141bc4131: sub r14, r10
    r14 = t143;

    // 0x141bc4134: sub r14, r12
    r14 = v5843;

    // 0x141bc4137: sub r14, rdi
    r14 = v5851;

    // 0x141bc413a: sub r14, r11
    r14 = v5859;

    // 0x141bc4147: add rcx, r14
    rcx = t144;

    // 0x141bc414a: add r8, qword ptr [rbp - 0xa0]
    r8 = t145;

    // 0x141bc4151: add r8, r11
    r8 = v5885;

    // 0x141bc415e: add rdx, r8
    rdx = t146;

    // 0x141bc4165: add rdx, rcx
    rdx = v5903;

    // 0x141bc416c: or r15, rax
    r15 = v5758;

    // 0x141bc4173: mov eax, dword ptr [rbp - 0x88]
    rax = t147;

    // 0x141bc4179: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3067;

    // 0x141bc417d: sub rsi, rax
    rsi = t148;

    // 0x141bc4180: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4540;

    // 0x141bc4188: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3223;

    // 0x141bc418c: sub rdx, rax
    rdx = t149;

    // 0x141bc418f: add rax, rcx
    rax = v5953;

    // 0x141bc4192: sub rdx, rcx
    rdx = v5973;

    // 0x141bc4195: sub rsi, rcx
    rsi = v5957;

    // 0x141bc4198: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4873;

    // 0x141bc419c: or rcx, qword ptr [rbp - 0x68]
    rcx = t150;

    // 0x141bc41a4: imul rdx, rcx
    rdx = t151;

    // 0x141bc41a8: add rax, rdx
    rax = t152;

    // 0x141bc41ab: sub rsi, rdx
    rsi = t153;

    // 0x141bc41ae: mov rdx, r15
    rdx = v5934;

    // 0x141bc41b1: or rdx, qword ptr [rbp - 0x18]
    rdx = v5195;

    // 0x141bc41b5: mov rcx, rdx
    rcx = v6047;

    // 0x141bc41b8: or rcx, qword ptr [rbp - 0x30]
    rcx = v5313;

    // 0x141bc41c0: add rsi, rax
    rsi = v6029;

    // 0x141bc41cc: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3093;

    // 0x141bc41f9: mov rdi, rsi
    rdi = v6088;

    // 0x141bc4200: mov rcx, rsi
    rcx = v6088;

    // 0x141bc4241: mov r8, rsi
    r8 = v6088;

    // 0x141bc4248: mov r14, rsi
    r14 = v6088;

    // 0x141bc426d: mov r15, qword ptr [rbp - 0x80]
    r15 = v2890;

    // 0x141bc4271: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5915;

    // 0x141bc427b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6067;

    // 0x141bc42b6: mov r14, qword ptr [rbp - 0x10]
    r14 = v6007;

    // 0x141bc42ba: mov rax, r14
    rax = v6446;

    // 0x141bc42bd: mov r10, qword ptr [rbp - 0x30]
    r10 = v5313;

    // 0x141bc42c1: or rax, r10
    rax = v6448;

    // 0x141bc42c4: or rax, rdx
    rax = v6452;

    // 0x141bc42c7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3080;

    // 0x141bc42ce: sub rcx, r9
    rcx = t154;

    // 0x141bc42d1: imul rcx, rax
    rcx = t155;

    // 0x141bc42d5: add rcx, r9
    rcx = t156;

    // 0x141bc42df: imul rsi, rax
    rsi = t157;

    // 0x141bc42e3: add rsi, r9
    rsi = t158;

    // 0x141bc42f4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2833;

    // 0x141bc42fb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3158;

    // 0x141bc42ff: sub rsi, rcx
    rsi = t159;

    // 0x141bc430c: add rdx, rsi
    rdx = t160;

    // 0x141bc430f: imul rdx, rax
    rdx = t161;

    // 0x141bc4320: add rax, rdx
    rax = t162;

    // 0x141bc432a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3275;

    // 0x141bc4338: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3171;

    // 0x141bc433c: mov rax, rsi
    rax = v6621;

    // 0x141bc433f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3249;

    // 0x141bc4346: imul rax, rcx
    rax = v6627;

    // 0x141bc437f: add rdx, rcx
    rdx = v6658;

    // 0x141bc4382: add rcx, rsi
    rcx = v6658;

    // 0x141bc4385: mov rsi, r14
    rsi = v6446;

    // 0x141bc4388: imul r13, r14
    r13 = t163;

    // 0x141bc438c: sub rdx, r13
    rdx = t164;

    // 0x141bc438f: sub rax, r13
    rax = t165;

    // 0x141bc4392: sub rcx, r13
    rcx = t166;

    // 0x141bc4395: add r13, rdi
    r13 = t167;

    // 0x141bc4398: mov r14, qword ptr [rbp - 0x18]
    r14 = v5195;

    // 0x141bc43a0: sub rax, rdx
    rax = v6720;

    // 0x141bc43a3: sub rcx, rdx
    rcx = v6728;

    // 0x141bc43a6: add r13, rdx
    r13 = v6736;

    // 0x141bc43ad: sub rcx, rax
    rcx = v6758;

    // 0x141bc43b0: add r13, rax
    r13 = v6766;

    // 0x141bc43bd: add rax, r13
    rax = t168;

    // 0x141bc43c0: mov r12, qword ptr [rbp - 8]
    r12 = v5934;

    // 0x141bc43c8: add rax, rcx
    rax = v6796;

    // 0x141bc43d2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3184;

    // 0x141bc43d9: mov rcx, r9
    rcx = v6625;

    // 0x141bc43dc: sub rcx, rax
    rcx = t169;

    // 0x141bc43e3: add rcx, rax
    rcx = v6829;

    // 0x141bc43fb: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3197;

    // 0x141bc4406: mov rax, rsi
    rax = v6706;

    // 0x141bc4409: mov r13, rsi
    r13 = v6706;

    // 0x141bc441a: mov rcx, rax
    rcx = v6878;

    // 0x141bc4421: add rcx, rdi
    rcx = v6870;

    // 0x141bc4432: mov r9, qword ptr [rbp - 0x58]
    r9 = v3145;

    // 0x141bc444f: add rdi, rax
    rdi = v6898;

    // 0x141bc4452: add rdx, rdi
    rdx = v6912;

    // 0x141bc4465: add r8, rdi
    r8 = v6951;

    // 0x141bc446c: sub r8, rdx
    r8 = v6959;

    // 0x141bc4480: sub rax, rdx
    rax = v6898;

    // 0x141bc4483: add rax, r11
    rax = v6989;

    // 0x141bc4486: add rdx, rcx
    rdx = v6890;

    // 0x141bc448d: mov r9, r10
    r9 = v6450;

    // 0x141bc4490: sub rax, rdi
    rax = v7001;

    // 0x141bc4493: add rdx, rdi
    rdx = v7017;

    // 0x141bc449a: add rdx, rax
    rdx = v7039;

    // 0x141bc44a4: mov r11, r13
    r11 = v6876;

    // 0x141bc44a7: mov r15, qword ptr [rbp - 0x90]
    r15 = v3210;

    // 0x141bc44bc: mov rax, r11
    rax = v7066;

    // 0x141bc44c3: add rax, qword ptr [rbp - 0xc0]
    rax = v4179;

    // 0x141bc44e2: add rcx, rax
    rcx = v7099;

    // 0x141bc4500: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3236;

    // 0x141bc4507: mov rbx, rcx
    rbx = v7141;

    // 0x141bc450a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3262;

    // 0x141bc4511: sub rcx, rdx
    rcx = t170;

    // 0x141bc4514: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7147;

    // 0x141bc4519: lea rax, [rcx + rdx]
    rax = t171;

    // 0x141bc4527: imul r14, rax
    r14 = t172;

    // 0x141bc452b: mov r12, qword ptr [rbp - 0x98]
    r12 = v2831;

    // 0x141bc4532: sub rbx, r12
    rbx = t173;

    // 0x141bc4535: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4540;

    // 0x141bc4539: mov rax, r13
    rax = v6876;

    // 0x141bc453c: or rax, rsi
    rax = v7179;

    // 0x141bc453f: imul rax, rbx
    rax = t174;

    // 0x141bc4547: add r12, rax
    r12 = t175;

    // 0x141bc454a: sub rdx, r12
    rdx = t176;

    // 0x141bc454d: add rdx, rcx
    rdx = t177;

    // 0x141bc4568: add r10, rax
    r10 = v7233;

    // 0x141bc456b: imul r10, qword ptr [rbp - 0x68]
    r10 = v7235;

    // 0x141bc4580: imul rdi, qword ptr [rbp - 0x40]
    rdi = t178;

    // 0x141bc4585: sub r14, r12
    r14 = t179;

    // 0x141bc4588: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5195;

    // 0x141bc4590: sub rdx, r14
    rdx = v7219;

    // 0x141bc4593: mov r13, r9
    r13 = v7021;

    // 0x141bc459a: sub rax, rdi
    rax = t180;

    // 0x141bc45a7: add rsi, rax
    rsi = t181;

    // 0x141bc45ae: mov r9, rcx
    r9 = v7277;

    // 0x141bc45b1: sub rax, rsi
    rax = v7297;

    // 0x141bc45be: add rcx, rax
    rcx = t182;

    // 0x141bc45c5: or r13, r9
    r13 = v7319;

    // 0x141bc45c8: add r8, r11
    r8 = v7133;

    // 0x141bc45cf: mov r13, r15
    r13 = v7064;

    // 0x141bc45e0: add r13, r11
    r13 = v7127;

    // 0x141bc45e3: mov r11, qword ptr [rbp - 0x28]
    r11 = v7078;

    // 0x141bc45e7: add r11, r8
    r11 = v7358;

    // 0x141bc45ea: sub r13, r8
    r13 = v7370;

    // 0x141bc45ed: mov r8, qword ptr [rbp - 8]
    r8 = v5934;

    // 0x141bc45f5: add r13, r11
    r13 = v7380;

    // 0x141bc45f8: mov r15, qword ptr [rbp - 0x80]
    r15 = v2890;

    // 0x141bc4603: mov r11, qword ptr [rbp - 0x10]
    r11 = v7188;

    // 0x141bc4607: add r11, r14
    r11 = v7423;

    // 0x141bc460a: sub rbx, r11
    rbx = t183;

    // 0x141bc460d: add r14, r12
    r14 = v7203;

    // 0x141bc4610: sub rbx, rdx
    rbx = v7433;

    // 0x141bc4613: add r14, rdx
    r14 = v7441;

    // 0x141bc461a: mov r11, r8
    r11 = v7396;

    // 0x141bc461d: add r14, rbx
    r14 = v7457;

    // 0x141bc4620: mov r12, r15
    r12 = v7410;

    // 0x141bc4634: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4424;

    // 0x141bc4656: add r9, r8
    r9 = v7518;

    // 0x141bc466f: sub rax, rcx
    rax = v7321;

    // 0x141bc467c: add r9, rax
    r9 = t184;

    // 0x141bc4683: add r8, qword ptr [rbp - 0x58]
    r8 = v3145;

    // 0x141bc468a: add r8, rdi
    r8 = t185;

    // 0x141bc468d: add r8, rsi
    r8 = v7589;

    // 0x141bc4690: add r8, rcx
    r8 = v7597;

    // 0x141bc4693: add r8, r9
    r8 = v7605;

    // 0x141bc46a0: add rax, r8
    rax = t186;

    // 0x141bc46a3: add rax, qword ptr [rbp - 0x38]
    rax = t187;

    // 0x141bc46ae: pop rbp
    rbp = v2057;

    // 0x14042221f: mov rsp, r12
    rsp = v7479;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6480;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6511;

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
    r9 = v6575;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6810;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6845;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7043;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7402;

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
    rdx = v7471;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042222f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x14042581c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170ce73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170ce81: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14170ce93: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe6;
    *(uint8_t*)0x7fff001fefe6 = 0xfd;
    *(uint8_t*)0x7fff001fefe5 = 0x95;
    *(uint8_t*)0x7fff001fefe4 = 0xac;
    *(uint8_t*)0x7fff001fefe3 = 0x2f;
    *(uint8_t*)0x7fff001fefe2 = 0xa9;
    *(uint8_t*)0x7fff001fefe1 = 0x3c;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14170cea5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x81;
    *(uint8_t*)0x7fff001fefee = 0x13;
    *(uint8_t*)0x7fff001fefed = 0x53;
    *(uint8_t*)0x7fff001fefec = 0xcc;
    *(uint8_t*)0x7fff001fefeb = 0xd2;
    *(uint8_t*)0x7fff001fefea = 0xe2;
    *(uint8_t*)0x7fff001fefe9 = 0xc;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14170ceba: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x5c;
    *(uint8_t*)0x7fff001feff6 = 0x5f;
    *(uint8_t*)0x7fff001feff5 = 0xdd;
    *(uint8_t*)0x7fff001feff4 = 0x14;
    *(uint8_t*)0x7fff001feff3 = 0x94;
    *(uint8_t*)0x7fff001feff2 = 0x5b;
    *(uint8_t*)0x7fff001feff1 = 0x3f;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141bc37ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bc37c7: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x5c;
    *(uint8_t*)0x7fff001fedee = 0x5f;
    *(uint8_t*)0x7fff001feded = 0xdd;
    *(uint8_t*)0x7fff001fedec = 0x14;
    *(uint8_t*)0x7fff001fedeb = 0x94;
    *(uint8_t*)0x7fff001fedea = 0x5b;
    *(uint8_t*)0x7fff001fede9 = 0x3f;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x141bc37d0: mov r15d, r10d
    *(bytes<0>*)<sym> = t272;

    // 0x141bc37d3: and r15d, ecx
    *(bytes<0>*)<sym> = t273;

    // 0x141bc37d6: lea r8d, [r10 + 0x1c]
    *(bytes<0>*)<sym> = t274;

    // 0x141bc37da: and r8d, ecx
    *(bytes<0>*)<sym> = t275;

    // 0x141bc37e0: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t276;
    *(uint8_t*)0x7fff001fed9e = t277;
    *(uint8_t*)0x7fff001fed9d = t278;
    *(uint8_t*)0x7fff001fed9c = t279;
    *(uint8_t*)0x7fff001fed9b = t280;
    *(uint8_t*)0x7fff001fed9a = t281;
    *(uint8_t*)0x7fff001fed99 = t282;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x141bc37ee: mov r12d, r9d
    *(bytes<0>*)<sym> = t283;

    // 0x141bc37f1: and r12d, ecx
    *(bytes<0>*)<sym> = t284;

    // 0x141bc37f6: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = t285;

    // 0x141bc37fd: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t286;

    // 0x141bc380f: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t287;

    // 0x141bc381d: movzx eax, al
    *(bytes<0>*)<sym> = t288;
    *(bytes<0>*)<sym> = t289;

    // 0x141bc3840: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2d0f6dd3c3173120;

    // 0x141bc3846: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x141bc385b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2890;

    // 0x141bc3862: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xda;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0x8a;
    *(uint8_t*)0x7fff001fed93 = 0x81;
    *(uint8_t*)0x7fff001fed92 = 0x26;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v3054;

    // 0x141bc386d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t290;
    *(uint8_t*)0x7fff001fee0e = t291;
    *(uint8_t*)0x7fff001fee0d = t292;
    *(uint8_t*)0x7fff001fee0c = t293;
    *(uint8_t*)0x7fff001fee0b = t294;
    *(uint8_t*)0x7fff001fee0a = t295;
    *(uint8_t*)0x7fff001fee09 = t296;
    *(uint64_t*)0x7fff001fee08 = v3067;

    // 0x141bc3875: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t297;
    *(uint8_t*)0x7fff001fedae = t298;
    *(uint8_t*)0x7fff001fedad = t299;
    *(uint8_t*)0x7fff001fedac = t300;
    *(uint8_t*)0x7fff001fedab = t301;
    *(uint8_t*)0x7fff001fedaa = t302;
    *(uint8_t*)0x7fff001feda9 = t303;
    *(uint64_t*)0x7fff001feda8 = v3080;

    // 0x141bc3880: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x141bc388b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t304;
    *(uint8_t*)0x7fff001fee1e = t305;
    *(uint8_t*)0x7fff001fee1d = t306;
    *(uint8_t*)0x7fff001fee1c = t307;
    *(uint8_t*)0x7fff001fee1b = t308;
    *(uint8_t*)0x7fff001fee1a = t309;
    *(uint8_t*)0x7fff001fee19 = t310;
    *(uint64_t*)0x7fff001fee18 = v3106;

    // 0x141bc3896: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3119;

    // 0x141bc38a1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3132;

    // 0x141bc38ac: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3145;

    // 0x141bc38b7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t318;
    *(uint8_t*)0x7fff001fedbe = t319;
    *(uint8_t*)0x7fff001fedbd = t320;
    *(uint8_t*)0x7fff001fedbc = t321;
    *(uint8_t*)0x7fff001fedbb = t322;
    *(uint8_t*)0x7fff001fedba = t323;
    *(uint8_t*)0x7fff001fedb9 = t324;
    *(uint64_t*)0x7fff001fedb8 = v3158;

    // 0x141bc38c2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3171;

    // 0x141bc38cd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v3184;

    // 0x141bc38db: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3197;

    // 0x141bc38e9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3210;

    // 0x141bc38f7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v3223;

    // 0x141bc3902: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t339;
    *(uint8_t*)0x7fff001fed4e = t340;
    *(uint8_t*)0x7fff001fed4d = t341;
    *(uint8_t*)0x7fff001fed4c = t342;
    *(uint8_t*)0x7fff001fed4b = t343;
    *(uint8_t*)0x7fff001fed4a = t344;
    *(uint8_t*)0x7fff001fed49 = t345;
    *(uint64_t*)0x7fff001fed48 = v3236;

    // 0x141bc3910: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xf6;
    *(uint8_t*)0x7fff001fedd6 = 0x78;
    *(uint8_t*)0x7fff001fedd5 = 0x4;
    *(uint8_t*)0x7fff001fedd4 = 0x92;
    *(uint8_t*)0x7fff001fedd3 = 0xb0;
    *(uint8_t*)0x7fff001fedd2 = 0x14;
    *(uint8_t*)0x7fff001fedd1 = 0x58;
    *(uint64_t*)0x7fff001fedd0 = v3249;

    // 0x141bc391b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe6;
    *(uint8_t*)0x7fff001fed46 = 0xfd;
    *(uint8_t*)0x7fff001fed45 = 0x95;
    *(uint8_t*)0x7fff001fed44 = 0xac;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x3c;
    *(uint64_t*)0x7fff001fed40 = v3262;

    // 0x141bc3928: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3275;

    // 0x141bc395e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc3964: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc397c: lea edx, [rax + 0x20]
    *(bytes<0>*)<sym> = t346;

    // 0x141bc3984: and edx, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x141bc3986: cmp edx, r15d
    *(bytes<0>*)<sym> = t348;

    // 0x141bc3989: adc r9d, 0
    *(bytes<0>*)<sym> = t349;

    // 0x141bc3997: and eax, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x141bc3999: cmp eax, r12d
    *(bytes<0>*)<sym> = t351;

    // 0x141bc39a0: movzx eax, r10b
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x141bc39b8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t354;
    *(uint8_t*)0x7fff001fee06 = t355;
    *(uint8_t*)0x7fff001fee05 = t356;
    *(uint8_t*)0x7fff001fee04 = t357;
    *(uint8_t*)0x7fff001fee03 = t358;
    *(uint8_t*)0x7fff001fee02 = t359;
    *(uint8_t*)0x7fff001fee01 = t360;
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x141bc39ca: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2d = t363;
    *(uint8_t*)0x7fff001fee2c = t364;
    *(uint8_t*)0x7fff001fee2b = t365;
    *(uint8_t*)0x7fff001fee2a = t366;
    *(uint8_t*)0x7fff001fee29 = t367;
    *(uint64_t*)0x7fff001fee28 = v3552;

    // 0x141bc39da: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t368;

    // 0x141bc39e4: mov edi, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x141bc39e7: and edi, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x141bc39ea: and esi, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x141bc39ed: and ecx, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x141bc39f3: mov r15d, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x141bc39f6: shr r15d, 0x15
    *(bytes<0>*)<sym> = t371;

    // 0x141bc39fd: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc3a03: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc3a09: sub r15d, edx
    *(bytes<0>*)<sym> = t372;

    // 0x141bc3a0c: shl r15d, 0x15
    *(bytes<0>*)<sym> = t373;

    // 0x141bc3a10: or r15d, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x141bc3a54: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb488936fd6e8a320;

    // 0x141bc3a5b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3771;

    // 0x141bc3a89: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x46;
    *(uint8_t*)0x7fff001fed8e = 0xb;
    *(uint8_t*)0x7fff001fed8d = 0xcf;
    *(uint8_t*)0x7fff001fed8c = 0x94;
    *(uint8_t*)0x7fff001fed8b = 0xa5;
    *(uint8_t*)0x7fff001fed8a = 0x5b;
    *(uint8_t*)0x7fff001fed89 = 0xa7;
    *(uint64_t*)0x7fff001fed88 = v3840;

    // 0x141bc3b36: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc3b40: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc3b7f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0xab;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v4148;

    // 0x141bc3c33: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4179;

    // 0x141bc3c79: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x69;
    *(uint8_t*)0x7fff001fed66 = 0xdc;
    *(uint8_t*)0x7fff001fed65 = 0x95;
    *(uint8_t*)0x7fff001fed64 = 0xbb;
    *(uint8_t*)0x7fff001fed63 = 0xf6;
    *(uint8_t*)0x7fff001fed62 = 0xed;
    *(uint8_t*)0x7fff001fed61 = 0xd9;
    *(uint64_t*)0x7fff001fed60 = v4424;

    // 0x141bc3ccf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe0e4220ac40afd9;

    // 0x141bc3cdf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4540;

    // 0x141bc3dd6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4829;

    // 0x141bc3df6: and ecx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x141bc3dfb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t376;
    *(uint8_t*)0x7fff001fedf6 = t377;
    *(uint8_t*)0x7fff001fedf5 = t378;
    *(uint8_t*)0x7fff001fedf4 = t379;
    *(uint8_t*)0x7fff001fedf3 = t380;
    *(uint8_t*)0x7fff001fedf2 = t381;
    *(uint8_t*)0x7fff001fedf1 = t382;
    *(uint64_t*)0x7fff001fedf0 = v4873;

    // 0x141bc3f09: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5195;

    // 0x141bc3f44: mov dword ptr [rcx + rsi], r15d
    *(uint8_t*)0x7fff001fed3b = t383;
    *(uint8_t*)0x7fff001fed3a = t384;
    *(uint8_t*)0x7fff001fed39 = t385;
    *(uint8_t*)0x7fff001fed38 = t386;
    *(uint32_t*)0x7fff001fed38 = v3702;

    // 0x141bc3f5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe2e896cbc635ec65;

    // 0x141bc3f6f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x141bc3fc6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x812c96efaea12cd6;

    // 0x141bc3fcc: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5436;

    // 0x141bc4011: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v5493;

    // 0x141bc4168: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t387;
    *(uint8_t*)0x7fff001fedfe = t388;
    *(uint8_t*)0x7fff001fedfd = t389;
    *(uint8_t*)0x7fff001fedfc = t390;
    *(uint8_t*)0x7fff001fedfb = t391;
    *(uint8_t*)0x7fff001fedfa = t392;
    *(uint8_t*)0x7fff001fedf9 = t393;
    *(uint64_t*)0x7fff001fedf8 = v5915;

    // 0x141bc416f: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5934;

    // 0x141bc4173: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t394;

    // 0x141bc41a0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v6007;

    // 0x141bc41c3: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t402;
    *(uint8_t*)0x7fff001fee0e = t403;
    *(uint8_t*)0x7fff001fee0d = t404;
    *(uint8_t*)0x7fff001fee0c = t405;
    *(uint8_t*)0x7fff001fee0b = t406;
    *(uint8_t*)0x7fff001fee0a = t407;
    *(uint8_t*)0x7fff001fee09 = t408;
    *(uint64_t*)0x7fff001fee08 = v6067;

    // 0x141bc4210: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x141bc4218: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x141bc4253: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xc000;

    // 0x141bc425a: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x141bc426a: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xffff0000;

    // 0x141bc4275: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v6330;

    // 0x141bc427f: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x141bc4287: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fff0000;

    // 0x141bc42d8: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v6480;

    // 0x141bc42e6: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t430;
    *(uint8_t*)0x7fff001fee8e = t431;
    *(uint8_t*)0x7fff001fee8d = t432;
    *(uint8_t*)0x7fff001fee8c = t433;
    *(uint8_t*)0x7fff001fee8b = t434;
    *(uint8_t*)0x7fff001fee8a = t435;
    *(uint8_t*)0x7fff001fee89 = t436;
    *(uint64_t*)0x7fff001fee88 = v6511;

    // 0x141bc4323: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t437;
    *(uint8_t*)0x7fff001fef2e = t438;
    *(uint8_t*)0x7fff001fef2d = t439;
    *(uint8_t*)0x7fff001fef2c = t440;
    *(uint8_t*)0x7fff001fef2b = t441;
    *(uint8_t*)0x7fff001fef2a = t442;
    *(uint8_t*)0x7fff001fef29 = t443;
    *(uint64_t*)0x7fff001fef28 = v6575;

    // 0x141bc4334: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6603;

    // 0x141bc43cb: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v6810;

    // 0x141bc43e6: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t451;
    *(uint8_t*)0x7fff001fef46 = t452;
    *(uint8_t*)0x7fff001fef45 = t453;
    *(uint8_t*)0x7fff001fef44 = t454;
    *(uint8_t*)0x7fff001fef43 = t455;
    *(uint8_t*)0x7fff001fef42 = t456;
    *(uint8_t*)0x7fff001fef41 = t457;
    *(uint64_t*)0x7fff001fef40 = v6845;

    // 0x141bc449d: mov qword ptr [r15 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7043;

    // 0x141bc44ca: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7078;

    // 0x141bc4543: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v7188;

    // 0x141bc45fc: mov qword ptr [r15 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7402;

    // 0x141bc4623: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v7471;

    // 0x141bc4659: mov qword ptr [r15 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0x9a;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0x63;
    *(uint64_t*)0x7fff001fefd8 = v7526;

    // 0x140422222: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x140422227;

    // 0x14042222f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x140422233;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t472;
    *(uint8_t*)0x152abe79db8e8ba = t472;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t473;
    *(uint8_t*)0x152abe79db8e8ba = t473;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t474;
    *(uint8_t*)0x152abe79db8e8ba = t474;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t475;
    *(uint8_t*)0x152abe79db8e8ba = t475;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t476;
    *(uint8_t*)0x152abe79db8e8ba = t476;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t477;
    *(uint8_t*)0x152abe79db8e8ba = t477;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t478;
    *(uint8_t*)0x152abe79db8e8ba = t478;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t479;
    *(uint8_t*)0x152abe79db8e8ba = t479;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t480;
    *(uint8_t*)0x152abe79db8e8ba = t480;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t481;
    *(uint8_t*)0x152abe79db8e8ba = t481;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t482;
    *(uint8_t*)0x152abe79db8e8ba = t482;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t483;
    *(uint8_t*)0x152abe79db8e8ba = t483;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t484;
    *(uint8_t*)0x152abe79db8e8ba = t484;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t485;
    *(uint8_t*)0x152abe79db8e8ba = t485;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t486;
    *(uint8_t*)0x152abe79db8e8ba = t486;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t487;
    *(uint8_t*)0x152abe79db8e8ba = t487;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t488;
    *(uint8_t*)0x152abe79db8e8ba = t488;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t489;
    *(uint8_t*)0x152abe79db8e8ba = t489;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t490;
    *(uint8_t*)0x152abe79db8e8ba = t490;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t491;
    *(uint8_t*)0x152abe79db8e8ba = t491;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t492;
    *(uint8_t*)0x152abe79db8e8ba = t492;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t493;
    *(uint8_t*)0x152abe79db8e8ba = t493;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t494;
    *(uint8_t*)0x152abe79db8e8ba = t494;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t495;
    *(uint8_t*)0x152abe79db8e8ba = t495;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t496;
    *(uint8_t*)0x152abe79db8e8ba = t496;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t497;
    *(uint8_t*)0x152abe79db8e8ba = t497;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t498;
    *(uint8_t*)0x152abe79db8e8ba = t498;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t499;
    *(uint8_t*)0x152abe79db8e8ba = t499;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t500;
    *(uint8_t*)0x152abe79db8e8ba = t500;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t501;
    *(uint8_t*)0x152abe79db8e8ba = t501;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t502;
    *(uint8_t*)0x152abe79db8e8ba = t502;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t503;
    *(uint8_t*)0x152abe79db8e8ba = t503;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t504;
    *(uint8_t*)0x152abe79db8e8ba = t504;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t505;
    *(uint8_t*)0x152abe79db8e8ba = t505;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t506;
    *(uint8_t*)0x152abe79db8e8ba = t506;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t507;
    *(uint8_t*)0x152abe79db8e8ba = t507;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t508;
    *(uint8_t*)0x152abe79db8e8ba = t508;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t509;
    *(uint8_t*)0x152abe79db8e8ba = t509;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t510;
    *(uint8_t*)0x152abe79db8e8ba = t510;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t511;
    *(uint8_t*)0x152abe79db8e8ba = t511;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t512;
    *(uint8_t*)0x152abe79db8e8ba = t512;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t513;
    *(uint8_t*)0x152abe79db8e8ba = t513;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t514;
    *(uint8_t*)0x152abe79db8e8ba = t514;
```
