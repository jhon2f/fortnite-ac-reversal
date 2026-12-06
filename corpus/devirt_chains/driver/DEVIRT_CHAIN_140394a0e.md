# Devirtualized pseudocode — chain driver_140394a0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394a0e` |
| seed | `0x3f66e2a8c43e7c4f` |
| insns_emulated | `3452` |
| expected_insns | `945` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f3fe12f7b60147` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 5912 |
| stmts after lifting | 2114 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xe4fd65b79cca17c
   rcx = 0x0
   rdx = 0x2f1d833a98202e7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6f3fe12f7b60149
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2829)
    t4 = zext<?>(v2832)
    t5 = (v2840 >> 0x18)
    t6 = zext<?>(v2849)
    t7 = zext<?>(v2852)
    t8 = concat(0x0, ((v2876 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2884)
   t10 = (v2887 << 0x18)
   t11 = (v2833 | v2889)
   t12 = (v2903 >> 0x30)
   t13 = concat(0x0, ((v2924 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2928)
   t15 = zext<?>(v2936)
   t16 = (v2937 << 0x30)
   t17 = (v2896 & v2952)
   t18 = (v2954 | v2945)
   t19 = (v3007 - v2961)
   t20 = zext<?>(v3085)
   t21 = zext<?>(v3088)
   t22 = zext<?>(v3103)
   t23 = zext<?>(v3106)
   t24 = (v3125 >> 0x1a)
   t25 = zext<?>(v3134)
   t26 = zext<?>(v3150)
   t27 = concat(0x0, ((v3174 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3182)
   t29 = (v3185 << 0x1a)
   t30 = (v3107 | v3187)
   t31 = (v3201 >> 0x34)
   t32 = concat(0x0, ((v3233 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3237)
   t34 = zext<?>(v3245)
   t35 = (v3246 << 0x34)
   t36 = (v3194 & v3261)
   t37 = (v3263 | v3254)
   t38 = (v3270 - v2961)
   t39 = (v3392 ^ v2059)
   t40 = zext<?>(v3422)
   t41 = zext<?>(v3427)
   t42 = zext<?>(v3443)
   t43 = zext<?>(v3446)
   t44 = (v3447 << 0x18)
   t45 = (v3428 | v3457)
   t46 = zext<?>(v3471)
   t47 = zext<?>(v3489)
   t48 = concat(extract<63:16>(v3490), (extract<15:0>(v2905) + zext<?>(v3483)))
   t49 = zext<?>(v3501)
   t50 = (v3502 << 0x30)
   t51 = (v3464 & v3511)
   t52 = (v3513 | v3504)
   t53 = (v3527 - v3520)
   t54 = zext<?>(v3545)
   t55 = zext<?>(v3552)
   t56 = zext<?>(v3570)
   t57 = (v3571 << 0x1a)
   t58 = (v3553 | v3581)
   t59 = zext<?>(v3595)
   t60 = zext<?>(v3613)
   t61 = concat(extract<63:16>(v3614), (extract<15:0>(v3611) + zext<?>(v3605)))
   t62 = zext<?>(v3625)
   t63 = (v3626 << 0x34)
   t64 = (v3588 & v3635)
   t65 = (v3637 | v3628)
   t66 = (v3644 - v3520)
   t67 = zext<?>(v3707)
   t68 = zext<?>(v3712)
   t69 = zext<?>(v3728)
   t70 = (v3729 << 0x18)
   t71 = (v3713 | v3739)
   t72 = zext<?>(v3753)
   t73 = concat(extract<63:16>(v2905), (extract<15:0>(v2905) + zext<?>(v3763)))
   t74 = zext<?>(v3778)
   t75 = (v3779 << 0x30)
   t76 = (v3746 & v3788)
   t77 = (v3790 | v3781)
   t78 = (v3804 - v3797)
   t79 = zext<?>(v3820)
   t80 = zext<?>(v3825)
   t81 = zext<?>(v3843)
   t82 = (v3844 << 0x1a)
   t83 = (v3826 | v3854)
   t84 = zext<?>(v3868)
   t85 = zext<?>(v3884)
   t86 = concat(extract<63:16>(v3885), (extract<15:0>(v3611) + zext<?>(v3878)))
   t87 = zext<?>(v4019)
   t88 = (v4020 << 0x34)
   t89 = (v3861 & v4029)
   t90 = (v4031 | v4022)
   t91 = (v4038 - v3797)
   t92 = zext<?>(v4375)
   t93 = zext<?>(v4378)
   t94 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4462)
   t96 = (v4471 << 0x1a)
   t97 = (v4379 | v4475)
   t98 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4505)
  t100 = zext<?>(v4513)
  t101 = (v4482 & v4029)
  t102 = (v4514 << 0x34)
  t103 = (v4522 + v4540)
  t104 = (v4548 - v4436)
  t105 = (v4556 + v4529)
  t106 = (v4795 ^ v4793)
  t107 = (v4797 * v4793)
  t108 = (v4808 >> 0x3c)
  t109 = (v4817 >> 0x20)
  t110 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
  t111 = (v4835 ^ v4833)
  t112 = (v4837 * v4833)
  t113 = (v4848 >> 0x3c)
  t114 = (v4857 >> 0x20)
  t115 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
  t116 = (v4826 ^ v4804)
  t117 = (v4873 * v4793)
  t118 = (v4866 ^ v4844)
  t119 = (v4884 * v4833)
  t120 = (v4880 ^ v4891)
  t121 = (v4902 + v4895)
  t122 = (v4914 ^ v4912)
  t123 = (v4916 * v4912)
  t124 = (v4927 >> 0x3c)
  t125 = (v4936 >> 0x20)
  t126 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t127 = (v4945 ^ v4923)
  t128 = (v4952 * v4912)
  t129 = (v4959 ^ v4891)
  t130 = (v4970 ^ v4963)
  t131 = (v4981 ^ v4979)
  t132 = (v4983 * v4979)
  t133 = (v4994 >> 0x3c)
  t134 = (v5003 >> 0x20)
  t135 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t136 = (v5012 ^ v4990)
  t137 = (v5019 * v4979)
  t138 = (v5026 ^ v4891)
  t139 = (v5037 ^ v5030)
  t140 = (v5039 | v4972)
  t141 = concat(0x0, ((v5058 == 1) ? 0x1 : 0x0))
  t142 = (v5064 ^ v5062)
  t143 = (v5066 * v5062)
  t144 = (v5077 >> 0x3c)
  t145 = (v5086 >> 0x20)
  t146 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
  t147 = (v5095 ^ v5073)
  t148 = (v5115 * v5062)
  t149 = (v5122 ^ v4891)
  t150 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5194)
  t152 = (v4904 * v5195)
  t153 = (v5427 - v5384)
  t154 = (v5655 - v5647)
  t155 = (v5665 + v5657)
  t156 = (v5677 ^ v5675)
  t157 = (v5679 * v5675)
  t158 = (v5690 >> 0x3c)
  t159 = (v5699 >> 0x20)
  t160 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t161 = (v5708 ^ v5686)
  t162 = (v5727 * v5675)
  t163 = (v5740 ^ v5738)
  t164 = (v5742 * v5738)
  t165 = (v5753 >> 0x3c)
  t166 = (v5762 >> 0x20)
  t167 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
  t168 = (v5771 ^ v5749)
  t169 = (v5778 * v5738)
  t170 = (v5734 ^ v5785)
  t171 = (v5798 ^ v5796)
  t172 = (v5800 * v5796)
  t173 = (v5811 >> 0x3c)
  t174 = (v5820 >> 0x20)
  t175 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t176 = (v5836 ^ v5789)
  t177 = (v5829 ^ v5807)
  t178 = (v5845 * v5796)
  t179 = (v5852 ^ v5785)
  t180 = (v5863 ^ v5856)
  t181 = (v5865 | v5838)
  t182 = (v5881 ^ v5879)
  t183 = (v5883 * v5879)
  t184 = (v5894 >> 0x3c)
  t185 = (v5903 >> 0x20)
  t186 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
  t187 = (v5912 ^ v5890)
  t188 = (v5919 * v5879)
  t189 = (v5926 ^ v5785)
  t190 = (v5937 ^ v5930)
  t191 = (v5959 - v5719)
  t192 = (v5939 | v5872)
  t193 = concat(0x0, ((v5998 == 1) ? 0x1 : 0x0))
  t194 = (v3548 ^ v6004)
  t195 = (v6006 * v6004)
  t196 = (v6017 >> 0x3c)
  t197 = (v6026 >> 0x20)
  t198 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t199 = (v6035 ^ v6013)
  t200 = (v6062 * v6004)
  t201 = (v6069 ^ v5785)
  t202 = (v6073 - v5719)
  t203 = (v6096 + v6088)
  t204 = (v6318 - v6310)
  t205 = (v6487 - v5719)
  t206 = (v6526 + v6518)
  t207 = (v6310 + v3897)
  t208 = (v6552 + v6544)
  t209 = (v6583 - v6581)
  t210 = (v6620 * v6585)
  t211 = (v6626 - v6628)
  t212 = (v6628 - v6581)
  t213 = (v6581 + v6622)
  t214 = (v6661 - v6622)
  t215 = (v6585 - v6622)
  t216 = (v6613 * v6740)
  t217 = (v6738 + v6748)
  t218 = (v6760 - v6748)
  t219 = (v6740 - v6748)
  t220 = (v7085 & 0xffffffffffffff00)
  t221 = (v7110 * v7094)
  t222 = concat(extract<63:8>(v6842), 0x1)
  t223 = (v7223 * v7094)
  t224 = (v7225 + v7083)
  t225 = (v7237 + v7112)
  t226 = (v7269 - v7262)
  t227 = (v7279 + v7271)
  t228 = (v7320 + v7314)
  t229 = (v7390 * v7392)
  t230 = (v7398 * v7392)
  t231 = (v7404 + v7400)
  t232 = (v7426 + v7418)
  t233 = (v7448 + v7440)
  t234 = (v7470 + v7462)
  t235 = (v7394 + v3949)
  t236 = (v7524 + v7516)
  t237 = (v7526 + v6566)
  t238 = (v7706 * v7704)
  t239 = (v7712 >> 0x20)
  t240 = (v7721 >> 0x3c)
  t241 = (v7714 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t242 = (v7730 ^ v7708)
  t243 = (v7737 * v7704)
  t244 = (v7744 ^ v7702)
  t245 = (v7757 * v7748)
  t246 = (v7763 ^ v7759)
  t247 = (v7780 * v7748)
  t248 = (v7786 ^ v7702)
  t249 = (v7788 ^ v7782)
  t250 = zext<?>(v7802)
  t251 = zext<?>(v7807)
  t252 = (v7815 * v7748)
  t253 = (v7821 - v7817)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<31:0>(v2805)
  t339 = (v2811 & 0xffffff)
  t340 = extract<31:24>(v2814)
  t341 = extract<23:16>(v2814)
  t342 = extract<15:8>(v2814)
  t343 = extract<31:0>((0x48 + v2805))
  t344 = (v2829 & 0xffffff)
  t345 = extract<31:0>(v2842)
  t346 = (v2849 & 0xffffff)
  t347 = extract<31:24>(v2852)
  t348 = extract<23:16>(v2852)
  t349 = extract<15:8>(v2852)
  t350 = (v2832 - 0x48)
  t351 = extract<31:0>((v2882 + v2842))
  t352 = (v2884 & 0xffffff)
  t353 = (extract<31:0>(v2926) & extract<31:0>(v2882))
  t354 = (v2928 + extract<31:0>(v2905))
  t355 = (v3085 & 0x3ffffff)
  t356 = extract<31:24>(v3088)
  t357 = extract<23:16>(v3088)
  t358 = extract<15:8>(v3088)
  t359 = extract<31:0>((0x30 + v2805))
  t360 = (v3103 & 0x3ffffff)
  t361 = extract<31:0>(v3127)
  t362 = extract<63:56>(v3127)
  t363 = extract<55:48>(v3127)
  t364 = extract<47:40>(v3127)
  t365 = extract<39:32>(v3127)
  t366 = extract<31:24>(v3127)
  t367 = extract<23:16>(v3127)
  t368 = extract<15:8>(v3127)
  t369 = (v3134 & 0x3ffffff)
  t370 = extract<31:24>(v3150)
  t371 = extract<23:16>(v3150)
  t372 = extract<15:8>(v3150)
  t373 = (v3106 - 0x30)
  t374 = extract<31:0>((v3180 + v3137))
  t375 = extract<63:56>(v3203)
  t376 = extract<55:48>(v3203)
  t377 = extract<47:40>(v3203)
  t378 = extract<39:32>(v3203)
  t379 = extract<31:24>(v3203)
  t380 = extract<23:16>(v3203)
  t381 = extract<15:8>(v3203)
  t382 = (v3182 & 0x3ffffff)
  t383 = (extract<31:0>(v3235) & extract<31:0>(v3180))
  t384 = (v3237 + extract<31:0>(v3203))
  t385 = extract<63:56>(v3305)
  t386 = extract<55:48>(v3305)
  t387 = extract<47:40>(v3305)
  t388 = extract<39:32>(v3305)
  t389 = extract<31:24>(v3305)
  t390 = extract<23:16>(v3305)
  t391 = extract<15:8>(v3305)
  t392 = extract<63:56>(v3404)
  t393 = extract<55:48>(v3404)
  t394 = extract<47:40>(v3404)
  t395 = extract<39:32>(v3404)
  t396 = extract<31:24>(v3404)
  t397 = extract<23:16>(v3404)
  t398 = extract<15:8>(v3404)
  t399 = extract<31:0>((0x50 + v2805))
  t400 = (v3422 & 0xffffff)
  t401 = (v3427 - v2814)
  t402 = (v3443 + zext<?>(v3437))
  t403 = (v3446 & 0xffffff)
  t404 = (v3471 - v2852)
  t405 = extract<31:0>(v2905)
  t406 = (extract<15:0>(v2905) + zext<?>(v3483))
  t407 = zext<?>(v3500)
  t408 = extract<31:0>((0x38 + v2805))
  t409 = (v3545 & 0x3ffffff)
  t410 = (v3552 - v3088)
  t411 = (extract<31:0>(v3568) + zext<?>(v3562))
  t412 = (v3570 & 0x3ffffff)
  t413 = (v3595 - v3150)
  t414 = extract<31:0>(v3611)
  t415 = (extract<15:0>(v3611) + zext<?>(v3605))
  t416 = zext<?>(v3624)
  t417 = extract<31:0>((0x58 + v3548))
  t418 = (v3707 & 0xffffff)
  t419 = (v3712 - v2814)
  t420 = (extract<31:0>(v2842) + zext<?>(v3722))
  t421 = (v3728 & 0xffffff)
  t422 = (v3753 - v2852)
  t423 = (extract<15:0>(v2905) + zext<?>(v3763))
  t424 = zext<?>(v3777)
  t425 = extract<31:0>((0x40 + v3548))
  t426 = (v3820 & 0x3ffffff)
  t427 = (v3825 - v3088)
  t428 = (extract<31:0>(v3841) + zext<?>(v3835))
  t429 = (v3843 & 0x3ffffff)
  t430 = (v3868 - v3150)
  t431 = extract<63:56>(v3910)
  t432 = extract<55:48>(v3910)
  t433 = extract<47:40>(v3910)
  t434 = extract<39:32>(v3910)
  t435 = extract<31:24>(v3910)
  t436 = extract<23:16>(v3910)
  t437 = extract<15:8>(v3910)
  t438 = extract<63:56>(v3923)
  t439 = extract<55:48>(v3923)
  t440 = extract<47:40>(v3923)
  t441 = extract<39:32>(v3923)
  t442 = extract<31:24>(v3923)
  t443 = extract<23:16>(v3923)
  t444 = extract<15:8>(v3923)
  t445 = extract<63:56>(v3975)
  t446 = extract<55:48>(v3975)
  t447 = extract<47:40>(v3975)
  t448 = extract<39:32>(v3975)
  t449 = extract<31:24>(v3975)
  t450 = extract<23:16>(v3975)
  t451 = extract<15:8>(v3975)
  t452 = extract<63:56>(v3988)
  t453 = extract<55:48>(v3988)
  t454 = extract<47:40>(v3988)
  t455 = extract<39:32>(v3988)
  t456 = extract<31:24>(v3988)
  t457 = extract<23:16>(v3988)
  t458 = extract<15:8>(v3988)
  t459 = (extract<15:0>(v3611) + zext<?>(v3878))
  t460 = zext<?>(v4018)
  t461 = extract<63:56>(v4083)
  t462 = extract<55:48>(v4083)
  t463 = extract<47:40>(v4083)
  t464 = extract<39:32>(v4083)
  t465 = extract<31:24>(v4083)
  t466 = extract<23:16>(v4083)
  t467 = extract<15:8>(v4083)
  t468 = extract<31:0>((0x70 + v3548))
  t469 = (v4375 & 0x3ffffff)
  t470 = (v4378 - 0x70)
  t471 = (extract<31:0>(v4460) + extract<31:0>(v4458))
  t472 = (v4462 & 0x3ffffff)
  t473 = (extract<31:0>(v4503) & extract<31:0>(v4458))
  t474 = (v4505 + extract<31:0>(v3203))
  t475 = (v5126 - v5133)
  t476 = (extract<31:0>(v5152) & extract<31:0>(v5060))
  t477 = extract<63:56>(v5195)
  t478 = extract<55:48>(v5195)
  t479 = extract<47:40>(v5195)
  t480 = extract<39:32>(v5195)
  t481 = extract<31:24>(v5194)
  t482 = extract<23:16>(v5194)
  t483 = extract<15:8>(v5194)
  t484 = extract<63:56>(v6642)
  t485 = extract<55:48>(v6642)
  t486 = extract<47:40>(v6642)
  t487 = extract<39:32>(v6642)
  t488 = extract<31:24>(v6642)
  t489 = extract<23:16>(v6642)
  t490 = extract<15:8>(v6642)
  t491 = extract<63:56>(v6566)
  t492 = extract<55:48>(v6566)
  t493 = extract<47:40>(v6566)
  t494 = extract<39:32>(v6566)
  t495 = extract<31:24>(v6566)
  t496 = extract<23:16>(v6566)
  t497 = extract<15:8>(v6566)
  t498 = extract<63:56>(v6728)
  t499 = extract<55:48>(v6728)
  t500 = extract<47:40>(v6728)
  t501 = extract<39:32>(v6728)
  t502 = extract<31:24>(v6728)
  t503 = extract<23:16>(v6728)
  t504 = extract<15:8>(v6728)
  t505 = extract<63:56>(v7167)
  t506 = extract<55:48>(v7167)
  t507 = extract<47:40>(v7167)
  t508 = extract<39:32>(v7167)
  t509 = extract<31:24>(v7167)
  t510 = extract<23:16>(v7167)
  t511 = extract<15:8>(v7167)
  t512 = extract<63:56>(v6842)
  t513 = extract<55:48>(v6842)
  t514 = extract<47:40>(v6842)
  t515 = extract<39:32>(v6842)
  t516 = extract<31:24>(v6842)
  t517 = extract<23:16>(v6842)
  t518 = extract<15:8>(v6842)
  t519 = extract<63:56>(v7241)
  t520 = extract<55:48>(v7241)
  t521 = extract<47:40>(v7241)
  t522 = extract<39:32>(v7241)
  t523 = extract<31:24>(v7241)
  t524 = extract<23:16>(v7241)
  t525 = extract<15:8>(v7241)
  t526 = extract<63:56>(v7328)
  t527 = extract<55:48>(v7328)
  t528 = extract<47:40>(v7328)
  t529 = extract<39:32>(v7328)
  t530 = extract<31:24>(v7328)
  t531 = extract<23:16>(v7328)
  t532 = extract<15:8>(v7328)
  t533 = extract<63:56>(v7580)
  t534 = extract<55:48>(v7580)
  t535 = extract<47:40>(v7580)
  t536 = extract<39:32>(v7580)
  t537 = extract<31:24>(v7580)
  t538 = extract<23:16>(v7580)
  t539 = extract<15:8>(v7580)
  t540 = extract<63:56>(v7588)
  t541 = extract<55:48>(v7588)
  t542 = extract<47:40>(v7588)
  t543 = extract<39:32>(v7588)
  t544 = extract<31:24>(v7588)
  t545 = extract<23:16>(v7588)
  t546 = extract<15:8>(v7588)
  t547 = extract<63:56>(v7620)
  t548 = extract<55:48>(v7620)
  t549 = extract<47:40>(v7620)
  t550 = extract<39:32>(v7620)
  t551 = extract<31:24>(v7620)
  t552 = extract<23:16>(v7620)
  t553 = extract<15:8>(v7620)
  t554 = extract<63:56>(v7618)
  t555 = extract<55:48>(v7618)
  t556 = extract<47:40>(v7618)
  t557 = extract<39:32>(v7618)
  t558 = extract<31:24>(v7618)
  t559 = extract<23:16>(v7618)
  t560 = extract<15:8>(v7618)
  t561 = (extract<31:0>(v7748) * 0xf9cdcad1)
  t562 = (v7802 ^ 0x6fb4020b)
  t563 = extract<7:0>(v7817)
  t564 = (0x2 * extract<7:0>(v7817))
  t565 = (0x3 * extract<7:0>(v7817))
  t566 = (0x4 * extract<7:0>(v7817))
  t567 = (0x5 * extract<7:0>(v7817))
  t568 = (0x6 * extract<7:0>(v7817))
  t569 = (0x7 * extract<7:0>(v7817))
  t570 = (0x8 * extract<7:0>(v7817))
  t571 = (0x9 * extract<7:0>(v7817))
  t572 = (0xa * extract<7:0>(v7817))
  t573 = (0xb * extract<7:0>(v7817))
  t574 = (0xc * extract<7:0>(v7817))
  t575 = (0xd * extract<7:0>(v7817))
  t576 = (0xe * extract<7:0>(v7817))
  t577 = (0xf * extract<7:0>(v7817))
  t578 = (0x10 * extract<7:0>(v7817))
  t579 = (0x11 * extract<7:0>(v7817))
  t580 = (0x12 * extract<7:0>(v7817))
  t581 = (0x13 * extract<7:0>(v7817))
  t582 = (0x14 * extract<7:0>(v7817))
  t583 = (0x15 * extract<7:0>(v7817))
  t584 = (0x16 * extract<7:0>(v7817))
  t585 = (0x17 * extract<7:0>(v7817))
  t586 = (0x18 * extract<7:0>(v7817))
  t587 = (0x19 * extract<7:0>(v7817))
  t588 = (0x1a * extract<7:0>(v7817))
  t589 = (0x1b * extract<7:0>(v7817))
  t590 = (0x1c * extract<7:0>(v7817))
  t591 = (0x1d * extract<7:0>(v7817))
  t592 = (0x1e * extract<7:0>(v7817))
  t593 = (0x1f * extract<7:0>(v7817))
  t594 = (0x20 * extract<7:0>(v7817))
  t595 = (0x21 * extract<7:0>(v7817))
  t596 = (0x22 * extract<7:0>(v7817))
  t597 = (0x23 * extract<7:0>(v7817))
  t598 = (0x24 * extract<7:0>(v7817))
  t599 = (0x25 * extract<7:0>(v7817))
  t600 = (0x26 * extract<7:0>(v7817))
  t601 = (0x27 * extract<7:0>(v7817))
  t602 = (0x28 * extract<7:0>(v7817))
  t603 = (0x29 * extract<7:0>(v7817))
  t604 = (0x2a * extract<7:0>(v7817))
  t605 = (0x2b * extract<7:0>(v7817))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427036ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f0cec3: mov rbp, rsp
    rbp = v2783;

    // 0x141f0cecd: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141f0ced5: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141f0cee2: mov eax, r8d
    rax = t1;

    // 0x141f0cee5: and eax, edx
    rax = t2;

    // 0x141f0ceea: lea eax, [r8 + 0x48]
    rax = t3;

    // 0x141f0ceee: and eax, edx
    rax = t4;

    // 0x141f0cef0: mov rbx, r8
    rbx = v2805;

    // 0x141f0cef3: shr rbx, 0x18
    rbx = t5;

    // 0x141f0cef7: mov ecx, ebx
    rcx = t6;

    // 0x141f0cef9: and ecx, edx
    rcx = t7;

    // 0x141f0cf03: setb cl
    rcx = t8;

    // 0x141f0cf06: lea edx, [rcx + rbx]
    rdx = t9;

    // 0x141f0cf09: mov rdi, rdx
    rdi = v2885;

    // 0x141f0cf0c: shl rdi, 0x18
    rdi = t10;

    // 0x141f0cf10: or rax, rdi
    rax = t11;

    // 0x141f0cf13: mov r13, r8
    r13 = v2805;

    // 0x141f0cf16: shr r13, 0x30
    r13 = t12;

    // 0x141f0cf22: sete dil
    rdi = t13;

    // 0x141f0cf26: and edi, ecx
    rdi = t14;

    // 0x141f0cf28: add edi, r13d
    rdi = t15;

    // 0x141f0cf2b: shl rdi, 0x30
    rdi = t16;

    // 0x141f0cf39: and rax, rcx
    rax = t17;

    // 0x141f0cf3c: or rax, rdi
    rax = t18;

    // 0x141f0cf6d: sub r10, rax
    r10 = t19;

    // 0x141f0cf70: mov r9, r10
    r9 = v3009;

    // 0x141f0cfad: mov ecx, r8d
    rcx = t20;

    // 0x141f0cfb0: and ecx, edi
    rcx = t21;

    // 0x141f0cfb5: lea ecx, [r8 + 0x30]
    rcx = t22;

    // 0x141f0cfb9: and ecx, edi
    rcx = t23;

    // 0x141f0cfbf: mov rdx, r8
    rdx = v2805;

    // 0x141f0cfc2: shr rdx, 0x1a
    rdx = t24;

    // 0x141f0cfc6: mov r14d, edx
    r14 = t25;

    // 0x141f0cfc9: mov rsi, rdx
    rsi = v3127;

    // 0x141f0cfd0: and r14d, edi
    r14 = t26;

    // 0x141f0cfdc: setb dl
    rdx = t27;

    // 0x141f0cfdf: lea edi, [rdx + rsi]
    rdi = t28;

    // 0x141f0cfe2: mov r14, rdi
    r14 = v3183;

    // 0x141f0cfe5: shl r14, 0x1a
    r14 = t29;

    // 0x141f0cfe9: or rcx, r14
    rcx = t30;

    // 0x141f0cfec: mov rsi, r8
    rsi = v2805;

    // 0x141f0cfef: shr rsi, 0x34
    rsi = t31;

    // 0x141f0d000: sete r14b
    r14 = t32;

    // 0x141f0d004: and r14d, edx
    r14 = t33;

    // 0x141f0d007: add r14d, esi
    r14 = t34;

    // 0x141f0d00a: shl r14, 0x34
    r14 = t35;

    // 0x141f0d018: and rcx, rdx
    rcx = t36;

    // 0x141f0d01b: or rcx, r14
    rcx = t37;

    // 0x141f0d01e: sub rcx, rax
    rcx = t38;

    // 0x141f0d021: add rax, r9
    rax = v2961;

    // 0x141f0d024: sub rcx, r9
    rcx = v3277;

    // 0x141f0d02b: add rax, rcx
    rax = v3285;

    // 0x141f0d04c: sub r10, r9
    r10 = v3009;

    // 0x141f0d04f: sub r10, rcx
    r10 = v3365;

    // 0x141f0d070: xor rcx, qword ptr [r12 + 0x158]
    rcx = t39;

    // 0x141f0d07f: lea r9d, [r8 + 0x50]
    r9 = t40;

    // 0x141f0d088: and r9d, edx
    r9 = t41;

    // 0x141f0d08f: mov eax, ebx
    rax = t42;

    // 0x141f0d091: adc eax, 0
    rax = t43;

    // 0x141f0d094: mov ecx, eax
    rcx = t43;

    // 0x141f0d096: shl rax, 0x18
    rax = t44;

    // 0x141f0d09a: or r9, rax
    r9 = t45;

    // 0x141f0d09d: and ecx, edx
    rcx = t46;

    // 0x141f0d09f: mov r14d, dword ptr [rbp - 0x60]
    r14 = t7;

    // 0x141f0d0a6: mov eax, r13d
    rax = t47;

    // 0x141f0d0a9: adc ax, 0
    rax = t48;

    // 0x141f0d0ad: movzx eax, ax
    rax = t49;

    // 0x141f0d0b0: shl rax, 0x30
    rax = t50;

    // 0x141f0d0be: and r9, rcx
    r9 = t51;

    // 0x141f0d0c1: or r9, rax
    r9 = t52;

    // 0x141f0d0c8: sub rdi, r9
    rdi = t53;

    // 0x141f0d0cb: mov rdx, rdi
    rdx = v3529;

    // 0x141f0d0ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v2994;

    // 0x141f0d0d6: lea eax, [r8 + 0x38]
    rax = t54;

    // 0x141f0d0da: mov r15, r8
    r15 = v2805;

    // 0x141f0d0e3: and eax, r8d
    rax = t55;

    // 0x141f0d0e9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3127;

    // 0x141f0d0ed: adc esi, 0
    rsi = t56;

    // 0x141f0d0f0: mov ecx, esi
    rcx = t56;

    // 0x141f0d0f2: shl rsi, 0x1a
    rsi = t57;

    // 0x141f0d0f6: or rax, rsi
    rax = t58;

    // 0x141f0d0f9: and ecx, r8d
    rcx = t59;

    // 0x141f0d0ff: mov r12, qword ptr [rbp - 0x30]
    r12 = v3203;

    // 0x141f0d103: mov ecx, r12d
    rcx = t60;

    // 0x141f0d106: adc cx, 0
    rcx = t61;

    // 0x141f0d10a: movzx ecx, cx
    rcx = t62;

    // 0x141f0d10d: shl rcx, 0x34
    rcx = t63;

    // 0x141f0d11b: and rax, rsi
    rax = t64;

    // 0x141f0d11e: or rax, rcx
    rax = t65;

    // 0x141f0d121: sub rax, r9
    rax = t66;

    // 0x141f0d124: add r9, rdx
    r9 = v3520;

    // 0x141f0d127: sub rax, rdx
    rax = v3651;

    // 0x141f0d12a: sub rdi, rdx
    rdi = v3529;

    // 0x141f0d132: add r9, rax
    r9 = v3659;

    // 0x141f0d135: sub rdi, rax
    rdi = v3675;

    // 0x141f0d13d: lea ecx, [r15 + 0x58]
    rcx = t67;

    // 0x141f0d146: and ecx, edx
    rcx = t68;

    // 0x141f0d14b: adc ebx, 0
    rbx = t69;

    // 0x141f0d14e: mov eax, ebx
    rax = t69;

    // 0x141f0d150: shl rbx, 0x18
    rbx = t70;

    // 0x141f0d154: or rcx, rbx
    rcx = t71;

    // 0x141f0d157: and eax, edx
    rax = t72;

    // 0x141f0d15c: adc r13w, 0
    r13 = t73;

    // 0x141f0d161: movzx eax, r13w
    rax = t74;

    // 0x141f0d165: shl rax, 0x30
    rax = t75;

    // 0x141f0d173: and rcx, rdx
    rcx = t76;

    // 0x141f0d176: or rcx, rax
    rcx = t77;

    // 0x141f0d17d: sub r8, rcx
    r8 = t78;

    // 0x141f0d180: mov r13, r8
    r13 = v3806;

    // 0x141f0d187: lea eax, [r15 + 0x40]
    rax = t79;

    // 0x141f0d191: and eax, r11d
    rax = t80;

    // 0x141f0d197: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3127;

    // 0x141f0d19b: adc edx, 0
    rdx = t81;

    // 0x141f0d19e: mov esi, edx
    rsi = t81;

    // 0x141f0d1a0: shl rdx, 0x1a
    rdx = t82;

    // 0x141f0d1a4: or rax, rdx
    rax = t83;

    // 0x141f0d1a7: and esi, r11d
    rsi = t84;

    // 0x141f0d1ad: mov edx, r12d
    rdx = t85;

    // 0x141f0d1b0: adc dx, 0
    rdx = t86;

    // 0x141f0d1b4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x141f0d1b8: mov r11, qword ptr [rsi]
    r11 = v2710;

    // 0x141f0d1bf: mov r11, qword ptr [rsi + 8]
    r11 = v2048;

    // 0x141f0d1ca: mov r11, qword ptr [rsi + 0x50]
    r11 = v2054;

    // 0x141f0d1d5: mov r11, qword ptr [rsi + 0xa8]
    r11 = v2315;

    // 0x141f0d1e0: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2390;

    // 0x141f0d1eb: mov r11, qword ptr [rsi + 0xf0]
    r11 = v2406;

    // 0x141f0d1f9: mov r11, qword ptr [rsi + 0x150]
    r11 = v2403;

    // 0x141f0d207: mov r11, qword ptr [rsi + 0x170]
    r11 = v2049;

    // 0x141f0d212: mov rsi, qword ptr [rsi + 0x198]
    rsi = v2729;

    // 0x141f0d21d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3305;

    // 0x141f0d225: movzx edx, dx
    rdx = t87;

    // 0x141f0d228: shl rdx, 0x34
    rdx = t88;

    // 0x141f0d236: and rax, r12
    rax = t89;

    // 0x141f0d239: or rax, rdx
    rax = t90;

    // 0x141f0d23c: sub rax, rcx
    rax = t91;

    // 0x141f0d23f: add rcx, r13
    rcx = v3797;

    // 0x141f0d242: sub rax, r13
    rax = v4045;

    // 0x141f0d245: sub r8, r13
    r8 = v3806;

    // 0x141f0d248: mov r13, qword ptr [rbp - 0x20]
    r13 = v3070;

    // 0x141f0d250: add rcx, rax
    rcx = v4053;

    // 0x141f0d257: sub r8, rax
    r8 = v4069;

    // 0x141f0d25a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3352;

    // 0x141f0d275: mov rcx, r11
    rcx = v4016;

    // 0x141f0d28b: or rsi, rcx
    rsi = v4129;

    // 0x141f0d28e: mov rax, r11
    rax = v4016;

    // 0x141f0d2b3: or rsi, rax
    rsi = v4229;

    // 0x141f0d2c9: mov rcx, r11
    rcx = v4016;

    // 0x141f0d2df: or rdi, rcx
    rdi = v4265;

    // 0x141f0d2fa: or rdi, rax
    rdi = v4361;

    // 0x141f0d2fd: lea ecx, [r15 + 0x70]
    rcx = t92;

    // 0x141f0d301: and ecx, ebx
    rcx = t93;

    // 0x141f0d30a: mov rbx, rdi
    rbx = v4368;

    // 0x141f0d314: mov r10, r13
    r10 = v4077;

    // 0x141f0d31b: add rbx, rsi
    rbx = v4245;

    // 0x141f0d328: mov r9, qword ptr [rbp - 0x68]
    r9 = v2807;

    // 0x141f0d334: setb al
    rax = t94;

    // 0x141f0d337: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3127;

    // 0x141f0d33b: add edi, eax
    rdi = t95;

    // 0x141f0d33d: mov rdx, rdi
    rdx = v4463;

    // 0x141f0d340: mov r11, rdi
    r11 = v4463;

    // 0x141f0d343: shl rdx, 0x1a
    rdx = t96;

    // 0x141f0d347: or rcx, rdx
    rcx = t97;

    // 0x141f0d353: sete dil
    rdi = t98;

    // 0x141f0d357: and edi, eax
    rdi = t99;

    // 0x141f0d359: add edi, dword ptr [rbp - 0x30]
    rdi = t100;

    // 0x141f0d35c: and rcx, r12
    rcx = t101;

    // 0x141f0d35f: shl rdi, 0x34
    rdi = t102;

    // 0x141f0d36d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3936;

    // 0x141f0d374: add rcx, rdx
    rcx = t103;

    // 0x141f0d377: sub rcx, rsi
    rcx = t104;

    // 0x141f0d37a: add rcx, rdi
    rcx = t105;

    // 0x141f0d37d: mov r11, qword ptr [rbp - 0x18]
    r11 = v2994;

    // 0x141f0d392: mov r12, r9
    r12 = v4434;

    // 0x141f0d395: lea rax, [rsi + rcx]
    rax = v4436;

    // 0x141f0d3b3: sub rdx, rcx
    rdx = v4619;

    // 0x141f0d3bd: sub rdx, r9
    rdx = v4627;

    // 0x141f0d3c0: add rax, r9
    rax = v4635;

    // 0x141f0d3c7: add rax, rdx
    rax = v4655;

    // 0x141f0d3d7: mov r13, qword ptr [rbp - 0x88]
    r13 = v3962;

    // 0x141f0d3de: mov rdx, r13
    rdx = v4684;

    // 0x141f0d3e1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3949;

    // 0x141f0d40c: sub rdx, rsi
    rdx = v4729;

    // 0x141f0d41f: add rcx, rsi
    rcx = v4755;

    // 0x141f0d433: add rsi, rdi
    rsi = v4773;

    // 0x141f0d440: mov r11, r15
    r11 = v3548;

    // 0x141f0d443: xor r11, rdx
    r11 = t106;

    // 0x141f0d446: imul r11, rdx
    r11 = t107;

    // 0x141f0d44a: mov rcx, r11
    rcx = v4804;

    // 0x141f0d44d: shr rcx, 0x3c
    rcx = t108;

    // 0x141f0d451: mov rdi, r11
    rdi = v4804;

    // 0x141f0d454: shr rdi, 0x20
    rdi = t109;

    // 0x141f0d458: shr rdi, cl
    rdi = t110;

    // 0x141f0d465: mov r12, r15
    r12 = v3548;

    // 0x141f0d468: xor r12, r14
    r12 = t111;

    // 0x141f0d46b: imul r12, r14
    r12 = t112;

    // 0x141f0d46f: mov rcx, r12
    rcx = v4844;

    // 0x141f0d472: shr rcx, 0x3c
    rcx = t113;

    // 0x141f0d476: mov r9, r12
    r9 = v4844;

    // 0x141f0d479: shr r9, 0x20
    r9 = t114;

    // 0x141f0d47d: shr r9, cl
    r9 = t115;

    // 0x141f0d480: xor rdi, r11
    rdi = t116;

    // 0x141f0d483: imul rdi, rdx
    rdi = t117;

    // 0x141f0d487: xor r9, r12
    r9 = t118;

    // 0x141f0d48a: imul r9, r14
    r9 = t119;

    // 0x141f0d48e: xor rdi, r9
    rdi = t120;

    // 0x141f0d49b: add rdx, rdi
    rdx = t121;

    // 0x141f0d4a8: mov r11, r15
    r11 = v3548;

    // 0x141f0d4ab: xor r11, rdi
    r11 = t122;

    // 0x141f0d4ae: imul r11, rdi
    r11 = t123;

    // 0x141f0d4b2: mov rcx, r11
    rcx = v4923;

    // 0x141f0d4b5: shr rcx, 0x3c
    rcx = t124;

    // 0x141f0d4b9: mov r14, r11
    r14 = v4923;

    // 0x141f0d4bc: shr r14, 0x20
    r14 = t125;

    // 0x141f0d4c0: shr r14, cl
    r14 = t126;

    // 0x141f0d4c3: xor r14, r11
    r14 = t127;

    // 0x141f0d4c6: imul r14, rdi
    r14 = t128;

    // 0x141f0d4ca: xor r14, r9
    r14 = t129;

    // 0x141f0d4d7: xor r11, r14
    r11 = t130;

    // 0x141f0d4e4: mov r14, r15
    r14 = v3548;

    // 0x141f0d4e7: xor r14, rdi
    r14 = t131;

    // 0x141f0d4ea: imul r14, rdi
    r14 = t132;

    // 0x141f0d4ee: mov rcx, r14
    rcx = v4990;

    // 0x141f0d4f1: shr rcx, 0x3c
    rcx = t133;

    // 0x141f0d4f5: mov r12, r14
    r12 = v4990;

    // 0x141f0d4f8: shr r12, 0x20
    r12 = t134;

    // 0x141f0d4fc: shr r12, cl
    r12 = t135;

    // 0x141f0d4ff: xor r12, r14
    r12 = t136;

    // 0x141f0d502: imul r12, rdi
    r12 = t137;

    // 0x141f0d506: xor r12, r9
    r12 = t138;

    // 0x141f0d513: xor rcx, r12
    rcx = t139;

    // 0x141f0d518: or rcx, r11
    rcx = t140;

    // 0x141f0d51b: sete dil
    rdi = t141;

    // 0x141f0d529: mov r14, r15
    r14 = v3548;

    // 0x141f0d52c: xor r14, r11
    r14 = t142;

    // 0x141f0d52f: imul r14, r11
    r14 = t143;

    // 0x141f0d533: mov rcx, r14
    rcx = v5073;

    // 0x141f0d536: shr rcx, 0x3c
    rcx = t144;

    // 0x141f0d53a: mov r12, r14
    r12 = v5073;

    // 0x141f0d53d: shr r12, 0x20
    r12 = t145;

    // 0x141f0d541: shr r12, cl
    r12 = t146;

    // 0x141f0d544: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4083;

    // 0x141f0d54c: xor r12, r14
    r12 = t147;

    // 0x141f0d54f: imul r12, r11
    r12 = t148;

    // 0x141f0d553: xor r12, r9
    r12 = t149;

    // 0x141f0d566: sete r8b
    r8 = t150;

    // 0x141f0d56a: mov r10, r8
    r10 = v5150;

    // 0x141f0d577: mov r11, r13
    r11 = v4684;

    // 0x141f0d57a: xor r11, r9
    r11 = v5154;

    // 0x141f0d581: mov rcx, r11
    rcx = v5165;

    // 0x141f0d588: mov r8, r11
    r8 = v5165;

    // 0x141f0d592: and r10d, edi
    r10 = t151;

    // 0x141f0d5aa: mov r11, r13
    r11 = v4684;

    // 0x141f0d5ad: xor r11, rdi
    r11 = v5224;

    // 0x141f0d5b4: mov rcx, r11
    rcx = v5235;

    // 0x141f0d5bb: mov r9, r11
    r9 = v5235;

    // 0x141f0d5dc: mov rbx, rcx
    rbx = v5284;

    // 0x141f0d5f0: mov r8, r13
    r8 = v4684;

    // 0x141f0d5f3: xor r8, rdi
    r8 = v5304;

    // 0x141f0d5fa: mov rcx, r8
    rcx = v5315;

    // 0x141f0d601: mov r11, r8
    r11 = v5315;

    // 0x141f0d622: mov rdi, rcx
    rdi = v5364;

    // 0x141f0d629: imul rdx, r10
    rdx = t152;

    // 0x141f0d62d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2807;

    // 0x141f0d63f: mov r12, rcx
    r12 = v5388;

    // 0x141f0d642: mov r10, qword ptr [rbp - 0x18]
    r10 = v2994;

    // 0x141f0d657: sub r14, rdx
    r14 = t153;

    // 0x141f0d65e: mov rcx, rbx
    rcx = v5291;

    // 0x141f0d671: mov r8, r13
    r8 = v4684;

    // 0x141f0d674: xor r8, rdi
    r8 = v5452;

    // 0x141f0d67b: mov rcx, r8
    rcx = v5463;

    // 0x141f0d682: mov r11, r8
    r11 = v5463;

    // 0x141f0d6a1: mov rax, r10
    rax = v5407;

    // 0x141f0d6ca: mov rdi, rcx
    rdi = v5558;

    // 0x141f0d6db: mov rsi, r13
    rsi = v4684;

    // 0x141f0d6de: xor rsi, rax
    rsi = v5578;

    // 0x141f0d6e5: mov rcx, rsi
    rcx = v5589;

    // 0x141f0d6ec: mov r8, rsi
    r8 = v5589;

    // 0x141f0d6f3: shr r8, cl
    r8 = v5604;

    // 0x141f0d707: add r14, rdx
    r14 = v5384;

    // 0x141f0d70a: mov rax, r8
    rax = v5629;

    // 0x141f0d70d: sub rax, r14
    rax = t154;

    // 0x141f0d71a: add r10, rax
    r10 = t155;

    // 0x141f0d727: mov rsi, r15
    rsi = v3548;

    // 0x141f0d72a: xor rsi, rdx
    rsi = t156;

    // 0x141f0d72d: imul rsi, rdx
    rsi = t157;

    // 0x141f0d731: mov rcx, rsi
    rcx = v5686;

    // 0x141f0d734: shr rcx, 0x3c
    rcx = t158;

    // 0x141f0d738: mov rax, rsi
    rax = v5686;

    // 0x141f0d73b: shr rax, 0x20
    rax = t159;

    // 0x141f0d73f: shr rax, cl
    rax = t160;

    // 0x141f0d746: add r10, r14
    r10 = v5647;

    // 0x141f0d749: xor rax, rsi
    rax = t161;

    // 0x141f0d74c: imul rax, rdx
    rax = t162;

    // 0x141f0d75a: mov rsi, r15
    rsi = v3548;

    // 0x141f0d75d: xor rsi, rdx
    rsi = t163;

    // 0x141f0d760: imul rsi, rdx
    rsi = t164;

    // 0x141f0d764: mov rcx, rsi
    rcx = v5749;

    // 0x141f0d767: shr rcx, 0x3c
    rcx = t165;

    // 0x141f0d76b: mov r9, rsi
    r9 = v5749;

    // 0x141f0d76e: shr r9, 0x20
    r9 = t166;

    // 0x141f0d772: shr r9, cl
    r9 = t167;

    // 0x141f0d775: xor r9, rsi
    r9 = t168;

    // 0x141f0d778: imul r9, rdx
    r9 = t169;

    // 0x141f0d77c: xor rax, r9
    rax = t170;

    // 0x141f0d789: mov rsi, r15
    rsi = v3548;

    // 0x141f0d78c: xor rsi, rdx
    rsi = t171;

    // 0x141f0d78f: imul rsi, rdx
    rsi = t172;

    // 0x141f0d793: mov rcx, rsi
    rcx = v5807;

    // 0x141f0d796: shr rcx, 0x3c
    rcx = t173;

    // 0x141f0d79a: mov r8, rsi
    r8 = v5807;

    // 0x141f0d79d: shr r8, 0x20
    r8 = t174;

    // 0x141f0d7a1: shr r8, cl
    r8 = t175;

    // 0x141f0d7ae: xor rcx, rax
    rcx = t176;

    // 0x141f0d7b1: xor r8, rsi
    r8 = t177;

    // 0x141f0d7b4: imul r8, rdx
    r8 = t178;

    // 0x141f0d7b8: xor r8, r9
    r8 = t179;

    // 0x141f0d7c5: xor rax, r8
    rax = t180;

    // 0x141f0d7c8: or rax, rcx
    rax = t181;

    // 0x141f0d7d5: mov rsi, r15
    rsi = v3548;

    // 0x141f0d7d8: xor rsi, rdx
    rsi = t182;

    // 0x141f0d7db: imul rsi, rdx
    rsi = t183;

    // 0x141f0d7df: mov rcx, rsi
    rcx = v5890;

    // 0x141f0d7e2: shr rcx, 0x3c
    rcx = t184;

    // 0x141f0d7e6: mov r8, rsi
    r8 = v5890;

    // 0x141f0d7e9: shr r8, 0x20
    r8 = t185;

    // 0x141f0d7ed: shr r8, cl
    r8 = t186;

    // 0x141f0d7f0: xor r8, rsi
    r8 = t187;

    // 0x141f0d7f3: imul r8, rdx
    r8 = t188;

    // 0x141f0d7f7: xor r8, r9
    r8 = t189;

    // 0x141f0d804: xor rcx, r8
    rcx = t190;

    // 0x141f0d807: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3070;

    // 0x141f0d80d: mov rdi, r12
    rdi = v5405;

    // 0x141f0d81d: sub r8, r10
    r8 = t191;

    // 0x141f0d830: or rcx, rax
    rcx = t192;

    // 0x141f0d833: sete dl
    rdx = t193;

    // 0x141f0d836: mov r11, rdx
    r11 = v6000;

    // 0x141f0d843: xor r15, rax
    r15 = t194;

    // 0x141f0d846: imul r15, rax
    r15 = t195;

    // 0x141f0d84a: mov rcx, r15
    rcx = v6013;

    // 0x141f0d84d: shr rcx, 0x3c
    rcx = t196;

    // 0x141f0d851: mov rdx, r15
    rdx = v6013;

    // 0x141f0d854: shr rdx, 0x20
    rdx = t197;

    // 0x141f0d858: shr rdx, cl
    rdx = t198;

    // 0x141f0d85e: mov rsi, r11
    rsi = v6042;

    // 0x141f0d865: xor rdx, r15
    rdx = t199;

    // 0x141f0d868: imul rdx, rax
    rdx = t200;

    // 0x141f0d86c: xor rdx, r9
    rdx = t201;

    // 0x141f0d86f: sub rdx, r10
    rdx = t202;

    // 0x141f0d872: sub rdx, r8
    rdx = v6080;

    // 0x141f0d87f: add r12, rdx
    r12 = t203;

    // 0x141f0d88c: mov rdx, r13
    rdx = v4684;

    // 0x141f0d88f: xor rdx, rax
    rdx = v6106;

    // 0x141f0d896: mov rcx, rdx
    rcx = v6117;

    // 0x141f0d89d: mov r14, rdx
    r14 = v6117;

    // 0x141f0d8b1: mov rbx, r13
    rbx = v4684;

    // 0x141f0d8b4: mov r11, r13
    r11 = v4684;

    // 0x141f0d8b7: xor rbx, r9
    rbx = v6146;

    // 0x141f0d8be: mov rcx, rbx
    rcx = v6159;

    // 0x141f0d8c5: mov r15, rbx
    r15 = v6159;

    // 0x141f0d8f7: mov rdx, r13
    rdx = v4684;

    // 0x141f0d8fa: xor rdx, rax
    rdx = v6226;

    // 0x141f0d901: mov rcx, rdx
    rcx = v6237;

    // 0x141f0d908: mov rbx, rdx
    rbx = v6237;

    // 0x141f0d92f: mov rax, qword ptr [rbp - 0x70]
    rax = v3352;

    // 0x141f0d939: add rdx, r10
    rdx = v5719;

    // 0x141f0d946: sub rsi, rdx
    rsi = t204;

    // 0x141f0d963: mov rax, r11
    rax = v6150;

    // 0x141f0d966: xor rax, r9
    rax = v6350;

    // 0x141f0d96d: mov rcx, rax
    rcx = v6361;

    // 0x141f0d974: mov r15, rax
    r15 = v6361;

    // 0x141f0d9a6: mov rax, r11
    rax = v6150;

    // 0x141f0d9a9: xor rax, rdi
    rax = v6427;

    // 0x141f0d9b0: mov rcx, rax
    rcx = v6438;

    // 0x141f0d9b7: mov r15, rax
    r15 = v6438;

    // 0x141f0d9d1: sub r15, r10
    r15 = t205;

    // 0x141f0d9d4: sub r15, r8
    r15 = v6494;

    // 0x141f0d9d7: sub r15, r12
    r15 = v6502;

    // 0x141f0d9da: sub r15, rsi
    r15 = v6510;

    // 0x141f0d9e7: add rax, r15
    rax = t206;

    // 0x141f0d9ea: add rdx, qword ptr [rbp - 0x40]
    rdx = t207;

    // 0x141f0d9ee: add rdx, rsi
    rdx = v6536;

    // 0x141f0d9fb: add r14, rdx
    r14 = t208;

    // 0x141f0da02: add r14, rax
    r14 = v6554;

    // 0x141f0da05: or r9, r13
    r9 = v6328;

    // 0x141f0da08: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3404;

    // 0x141f0da0f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3910;

    // 0x141f0da16: sub r13, rsi
    r13 = t209;

    // 0x141f0da19: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5409;

    // 0x141f0da1d: or rcx, qword ptr [rbp - 0x18]
    rcx = v5558;

    // 0x141f0da25: or rcx, qword ptr [rbp - 0x30]
    rcx = v5195;

    // 0x141f0da29: mov rax, rcx
    rax = v6613;

    // 0x141f0da2c: imul rax, r13
    rax = t210;

    // 0x141f0da30: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4001;

    // 0x141f0da34: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3923;

    // 0x141f0da3b: sub rdi, rdx
    rdi = t211;

    // 0x141f0da42: add rdi, rdx
    rdi = v6628;

    // 0x141f0da49: sub rdx, rsi
    rdx = t212;

    // 0x141f0da4c: add rsi, rax
    rsi = t213;

    // 0x141f0da4f: sub rdx, rax
    rdx = t214;

    // 0x141f0da52: sub r13, rax
    r13 = t215;

    // 0x141f0da55: mov r15, qword ptr [rbp - 0x90]
    r15 = v5969;

    // 0x141f0da60: add rsi, rdx
    rsi = v6669;

    // 0x141f0da63: sub r13, rdx
    r13 = v6685;

    // 0x141f0da66: mov rax, r9
    rax = v6574;

    // 0x141f0da69: or rax, qword ptr [rbp - 0x20]
    rax = v6042;

    // 0x141f0da71: add r13, rsi
    r13 = v6699;

    // 0x141f0da74: mov rdx, r11
    rdx = v6150;

    // 0x141f0da77: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4245;

    // 0x141f0da81: imul rcx, rdx
    rcx = t216;

    // 0x141f0da85: add r10, rcx
    r10 = t217;

    // 0x141f0da88: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4399;

    // 0x141f0da8c: sub rsi, rcx
    rsi = t218;

    // 0x141f0da8f: sub rdx, rcx
    rdx = t219;

    // 0x141f0da96: add r10, rsi
    r10 = v6752;

    // 0x141f0da99: sub rdx, rsi
    rdx = v6770;

    // 0x141f0daaa: mov r8, r11
    r8 = v6150;

    // 0x141f0daad: xor r8, rdi
    r8 = v6802;

    // 0x141f0dab4: mov rcx, r8
    rcx = v6813;

    // 0x141f0dabb: mov rsi, r8
    rsi = v6813;

    // 0x141f0dac5: add rdx, r10
    rdx = v6782;

    // 0x141f0dad9: mov r8, r11
    r8 = v6150;

    // 0x141f0dadc: xor r8, rdi
    r8 = v6861;

    // 0x141f0dae3: mov rcx, r8
    rcx = v6872;

    // 0x141f0daea: mov r10, r8
    r10 = v6872;

    // 0x141f0db15: mov r10, r11
    r10 = v6150;

    // 0x141f0db18: xor r10, r8
    r10 = v6928;

    // 0x141f0db1f: mov rcx, r10
    rcx = v6939;

    // 0x141f0db26: mov rbx, r10
    rbx = v6939;

    // 0x141f0db51: xor r11, r8
    r11 = v6995;

    // 0x141f0db58: mov rcx, r11
    rcx = v7004;

    // 0x141f0db5f: mov rbx, r11
    rbx = v7004;

    // 0x141f0db66: shr rbx, cl
    rbx = v7019;

    // 0x141f0db69: or r10, rdi
    r10 = v6921;

    // 0x141f0db85: or rsi, r10
    rsi = v7033;

    // 0x141f0db8b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3975;

    // 0x141f0db92: mov rsi, r10
    rsi = v7083;

    // 0x141f0db95: and rsi, 0xffffffffffffff00
    rsi = t220;

    // 0x141f0db9c: or rcx, rsi
    rcx = v7087;

    // 0x141f0db9f: mov r11, qword ptr [rbp - 0x98]
    r11 = v5534;

    // 0x141f0dbb7: imul rdi, rcx
    rdi = t221;

    // 0x141f0dbd0: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x141f0dbdd: mov r11, qword ptr [rbp - 0x28]
    r11 = v6642;

    // 0x141f0dbee: setne dl
    rdx = t222;

    // 0x141f0dbf1: or dl, bl
    rdx = t222;

    // 0x141f0dbf3: and dl, r8b
    rdx = t222;

    // 0x141f0dbf9: or rdx, r15
    rdx = v7207;

    // 0x141f0dbfc: or rdx, rax
    rdx = v7209;

    // 0x141f0dc09: imul rax, rcx
    rax = t223;

    // 0x141f0dc0d: add rax, r10
    rax = t224;

    // 0x141f0dc10: imul rax, rdx
    rax = v7229;

    // 0x141f0dc14: add rax, rdi
    rax = t225;

    // 0x141f0dc2d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3988;

    // 0x141f0dc31: sub rdx, rax
    rdx = t226;

    // 0x141f0dc3e: add rcx, rdx
    rcx = t227;

    // 0x141f0dc41: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3040;

    // 0x141f0dc48: or rdx, rsi
    rdx = v7289;

    // 0x141f0dc4b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6042;

    // 0x141f0dc4f: or rdx, r8
    rdx = v7291;

    // 0x141f0dc52: or rdx, r9
    rdx = v7300;

    // 0x141f0dc55: imul rdx, rcx
    rdx = v7281;

    // 0x141f0dc66: add rcx, rdx
    rcx = t228;

    // 0x141f0dc95: add rcx, rax
    rcx = v7363;

    // 0x141f0dcaa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5195;

    // 0x141f0dcae: imul rax, rcx
    rax = t229;

    // 0x141f0dcbc: imul rdx, rcx
    rdx = t230;

    // 0x141f0dcca: add rcx, rdx
    rcx = t231;

    // 0x141f0dcd2: sub rdx, rcx
    rdx = v7400;

    // 0x141f0dcdf: add rsi, rdx
    rsi = t232;

    // 0x141f0dce6: sub rdx, rsi
    rdx = v7418;

    // 0x141f0dcf3: add rdi, rdx
    rdi = t233;

    // 0x141f0dcfa: sub rdx, rdi
    rdx = v7440;

    // 0x141f0dd07: add r8, rdx
    r8 = t234;

    // 0x141f0dd0e: add rax, qword ptr [rbp - 0x38]
    rax = t235;

    // 0x141f0dd12: add rax, rcx
    rax = v7484;

    // 0x141f0dd15: add rax, rsi
    rax = v7492;

    // 0x141f0dd18: add rax, rdi
    rax = v7500;

    // 0x141f0dd1b: add rax, r8
    rax = v7508;

    // 0x141f0dd28: add rcx, rax
    rcx = t236;

    // 0x141f0dd2b: add rcx, r14
    rcx = t237;

    // 0x141f0dd35: pop rbp
    rbp = v2057;

    // 0x1403c1555: mov rsp, r12
    rsp = v7143;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6728;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7167;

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
    rax = v6842;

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
    rbx = v7241;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7328;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401a4975: mov rsi, rcx
    rsi = v7568;

    // 0x1401a4982: mov rdx, rcx
    rdx = v7568;

    // 0x1401a4985: imul rdx, rax
    rdx = t238;

    // 0x1401a4989: mov r14, rdx
    r14 = v7708;

    // 0x1401a498c: shr r14, 0x20
    r14 = t239;

    // 0x1401a4990: mov rcx, rdx
    rcx = v7708;

    // 0x1401a4993: shr rcx, 0x3c
    rcx = t240;

    // 0x1401a4997: shr r14, cl
    r14 = t241;

    // 0x1401a499a: xor r14, rdx
    r14 = t242;

    // 0x1401a499d: imul r14, rax
    r14 = t243;

    // 0x1401a49a1: xor r14, rsi
    r14 = t244;

    // 0x1401a49b2: imul rcx, r14
    rcx = t245;

    // 0x1401a49c0: xor rdx, rcx
    rdx = t246;

    // 0x1401a49d9: imul rax, r14
    rax = t247;

    // 0x1401a49e7: xor rdx, rsi
    rdx = t248;

    // 0x1401a49ea: xor rdx, rax
    rdx = t249;

    // 0x1401a49ed: imul r8d, r14d, 0xf9cdcad1
    r8 = t250;

    // 0x1401a49f4: xor r8d, 0x6fb4020b
    r8 = t251;

    // 0x1401a4a05: imul rax, r14
    rax = t252;

    // 0x1401a4a10: sub r9, rax
    r9 = t253;

    // 0x1401a4a13: xor ebx, ebx
    rbx = 0x0;

    // 0x1401a4a15: xor ecx, ecx
    rcx = 0x0;

    // 0x1401a4a17: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x140394a25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427036df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427036ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142703702: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f0cec2: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f0cee2: mov eax, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x141f0cee5: and eax, edx
    *(bytes<0>*)<sym> = t339;

    // 0x141f0cee7: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t340;
    *(uint8_t*)0x7fff001fee0a = t341;
    *(uint8_t*)0x7fff001fee09 = t342;
    *(uint32_t*)0x7fff001fee08 = v2814;

    // 0x141f0ceea: lea eax, [r8 + 0x48]
    *(bytes<0>*)<sym> = t343;

    // 0x141f0ceee: and eax, edx
    *(bytes<0>*)<sym> = t344;

    // 0x141f0cef7: mov ecx, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x141f0cef9: and ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x141f0cefb: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint32_t*)0x7fff001fedd0 = v2852;

    // 0x141f0cf00: cmp eax, 0x48
    *(bytes<0>*)<sym> = t350;

    // 0x141f0cf06: lea edx, [rcx + rbx]
    *(bytes<0>*)<sym> = t351;

    // 0x141f0cf1c: test edx, 0xffffff
    *(bytes<0>*)<sym> = t352;

    // 0x141f0cf26: and edi, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x141f0cf28: add edi, r13d
    *(bytes<0>*)<sym> = t354;

    // 0x141f0cf49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfff58278b068d0ad;

    // 0x141f0cf4c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141f0cf5a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfff58278b068d0ae;

    // 0x141f0cf65: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2994;

    // 0x141f0cf83: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5b42da9fa86f3c1;

    // 0x141f0cf89: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3040;

    // 0x141f0cf9d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5b42da9fa86f3c2;

    // 0x141f0cfa4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3070;

    // 0x141f0cfad: mov ecx, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x141f0cfb0: and ecx, edi
    *(bytes<0>*)<sym> = t355;

    // 0x141f0cfb2: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint32_t*)0x7fff001fedf8 = v3088;

    // 0x141f0cfb5: lea ecx, [r8 + 0x30]
    *(bytes<0>*)<sym> = t359;

    // 0x141f0cfb9: and ecx, edi
    *(bytes<0>*)<sym> = t360;

    // 0x141f0cfbb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141f0cfc6: mov r14d, edx
    *(bytes<0>*)<sym> = t361;

    // 0x141f0cfcc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v3127;

    // 0x141f0cfd0: and r14d, edi
    *(bytes<0>*)<sym> = t369;

    // 0x141f0cfd3: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint32_t*)0x7fff001fedf0 = v3150;

    // 0x141f0cfd9: cmp ecx, 0x30
    *(bytes<0>*)<sym> = t373;

    // 0x141f0cfdf: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t374;

    // 0x141f0cff3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t375;
    *(uint8_t*)0x7fff001fee06 = t376;
    *(uint8_t*)0x7fff001fee05 = t377;
    *(uint8_t*)0x7fff001fee04 = t378;
    *(uint8_t*)0x7fff001fee03 = t379;
    *(uint8_t*)0x7fff001fee02 = t380;
    *(uint8_t*)0x7fff001fee01 = t381;
    *(uint64_t*)0x7fff001fee00 = v3203;

    // 0x141f0cffa: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t382;

    // 0x141f0d004: and r14d, edx
    *(bytes<0>*)<sym> = t383;

    // 0x141f0d007: add r14d, esi
    *(bytes<0>*)<sym> = t384;

    // 0x141f0d02e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t385;
    *(uint8_t*)0x7fff001fedde = t386;
    *(uint8_t*)0x7fff001feddd = t387;
    *(uint8_t*)0x7fff001feddc = t388;
    *(uint8_t*)0x7fff001feddb = t389;
    *(uint8_t*)0x7fff001fedda = t390;
    *(uint8_t*)0x7fff001fedd9 = t391;
    *(uint64_t*)0x7fff001fedd8 = v3305;

    // 0x141f0d03e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x84;
    *(uint8_t*)0x7fff001fedce = 0x28;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0xc7;
    *(uint8_t*)0x7fff001fedcb = 0x44;
    *(uint8_t*)0x7fff001fedca = 0xf5;
    *(uint8_t*)0x7fff001fedc9 = 0xfa;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141f0d042: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb7c3fe12b1454d9e;

    // 0x141f0d048: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3352;

    // 0x141f0d078: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t392;
    *(uint8_t*)0x7fff001fed6e = t393;
    *(uint8_t*)0x7fff001fed6d = t394;
    *(uint8_t*)0x7fff001fed6c = t395;
    *(uint8_t*)0x7fff001fed6b = t396;
    *(uint8_t*)0x7fff001fed6a = t397;
    *(uint8_t*)0x7fff001fed69 = t398;
    *(uint64_t*)0x7fff001fed68 = v3404;

    // 0x141f0d07f: lea r9d, [r8 + 0x50]
    *(bytes<0>*)<sym> = t399;

    // 0x141f0d088: and r9d, edx
    *(bytes<0>*)<sym> = t400;

    // 0x141f0d08b: cmp r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t401;

    // 0x141f0d08f: mov eax, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x141f0d091: adc eax, 0
    *(bytes<0>*)<sym> = t402;

    // 0x141f0d09d: and ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141f0d0a3: cmp ecx, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x141f0d0a6: mov eax, r13d
    *(bytes<0>*)<sym> = t405;

    // 0x141f0d0ad: movzx eax, ax
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x141f0d0d6: lea eax, [r8 + 0x38]
    *(bytes<0>*)<sym> = t408;

    // 0x141f0d0e3: and eax, r8d
    *(bytes<0>*)<sym> = t409;

    // 0x141f0d0e6: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t410;

    // 0x141f0d0ed: adc esi, 0
    *(bytes<0>*)<sym> = t411;

    // 0x141f0d0f9: and ecx, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x141f0d0fc: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t413;

    // 0x141f0d103: mov ecx, r12d
    *(bytes<0>*)<sym> = t414;

    // 0x141f0d10a: movzx ecx, cx
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x141f0d13d: lea ecx, [r15 + 0x58]
    *(bytes<0>*)<sym> = t417;

    // 0x141f0d146: and ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x141f0d148: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t419;

    // 0x141f0d14b: adc ebx, 0
    *(bytes<0>*)<sym> = t420;

    // 0x141f0d157: and eax, edx
    *(bytes<0>*)<sym> = t421;

    // 0x141f0d159: cmp eax, r14d
    *(bytes<0>*)<sym> = t422;

    // 0x141f0d161: movzx eax, r13w
    *(bytes<0>*)<sym> = t423;
    *(bytes<0>*)<sym> = t424;

    // 0x141f0d187: lea eax, [r15 + 0x40]
    *(bytes<0>*)<sym> = t425;

    // 0x141f0d191: and eax, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141f0d194: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t427;

    // 0x141f0d19b: adc edx, 0
    *(bytes<0>*)<sym> = t428;

    // 0x141f0d1a7: and esi, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x141f0d1aa: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t430;

    // 0x141f0d1ad: mov edx, r12d
    *(bytes<0>*)<sym> = t414;

    // 0x141f0d1bb: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x25;
    *(uint8_t*)0x7fff001fedf6 = 0x10;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0x41;
    *(uint8_t*)0x7fff001fedf3 = 0xf0;
    *(uint8_t*)0x7fff001fedf2 = 0xa4;
    *(uint8_t*)0x7fff001fedf1 = 0x76;
    *(uint64_t*)0x7fff001fedf0 = v3897;

    // 0x141f0d1c3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t431;
    *(uint8_t*)0x7fff001fed7e = t432;
    *(uint8_t*)0x7fff001fed7d = t433;
    *(uint8_t*)0x7fff001fed7c = t434;
    *(uint8_t*)0x7fff001fed7b = t435;
    *(uint8_t*)0x7fff001fed7a = t436;
    *(uint8_t*)0x7fff001fed79 = t437;
    *(uint64_t*)0x7fff001fed78 = v3910;

    // 0x141f0d1ce: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t438;
    *(uint8_t*)0x7fff001fed76 = t439;
    *(uint8_t*)0x7fff001fed75 = t440;
    *(uint8_t*)0x7fff001fed74 = t441;
    *(uint8_t*)0x7fff001fed73 = t442;
    *(uint8_t*)0x7fff001fed72 = t443;
    *(uint8_t*)0x7fff001fed71 = t444;
    *(uint64_t*)0x7fff001fed70 = v3923;

    // 0x141f0d1dc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3936;

    // 0x141f0d1e7: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3949;

    // 0x141f0d1f2: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3962;

    // 0x141f0d200: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t445;
    *(uint8_t*)0x7fff001fed66 = t446;
    *(uint8_t*)0x7fff001fed65 = t447;
    *(uint8_t*)0x7fff001fed64 = t448;
    *(uint8_t*)0x7fff001fed63 = t449;
    *(uint8_t*)0x7fff001fed62 = t450;
    *(uint8_t*)0x7fff001fed61 = t451;
    *(uint64_t*)0x7fff001fed60 = v3975;

    // 0x141f0d20e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t452;
    *(uint8_t*)0x7fff001fedd6 = t453;
    *(uint8_t*)0x7fff001fedd5 = t454;
    *(uint8_t*)0x7fff001fedd4 = t455;
    *(uint8_t*)0x7fff001fedd3 = t456;
    *(uint8_t*)0x7fff001fedd2 = t457;
    *(uint8_t*)0x7fff001fedd1 = t458;
    *(uint64_t*)0x7fff001fedd0 = v3988;

    // 0x141f0d219: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4001;

    // 0x141f0d225: movzx edx, dx
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x141f0d253: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t461;
    *(uint8_t*)0x7fff001fede6 = t462;
    *(uint8_t*)0x7fff001fede5 = t463;
    *(uint8_t*)0x7fff001fede4 = t464;
    *(uint8_t*)0x7fff001fede3 = t465;
    *(uint8_t*)0x7fff001fede2 = t466;
    *(uint8_t*)0x7fff001fede1 = t467;
    *(uint64_t*)0x7fff001fede0 = v4083;

    // 0x141f0d280: cmp esi, eax
    *(bytes<0>*)<sym> = 0xa50;

    // 0x141f0d295: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0d29b: mov qword ptr [rdi + r9], r11
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v4016;

    // 0x141f0d2d4: cmp edi, eax
    *(bytes<0>*)<sym> = 0xaca8;

    // 0x141f0d2e8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0d2fd: lea ecx, [r15 + 0x70]
    *(bytes<0>*)<sym> = t468;

    // 0x141f0d301: and ecx, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x141f0d303: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xa;
    *(uint64_t*)0x7fff001fed80 = v4245;

    // 0x141f0d310: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0xa2;
    *(uint64_t*)0x7fff001fedd8 = v4399;

    // 0x141f0d331: cmp ecx, 0x70
    *(bytes<0>*)<sym> = t470;

    // 0x141f0d33b: add edi, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141f0d34c: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t472;

    // 0x141f0d357: and edi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x141f0d359: add edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t474;

    // 0x141f0d548: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0xa;
    *(uint64_t*)0x58 = v4424;

    // 0x141f0d563: cmp r12, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x141f0d592: and r10d, edi
    *(bytes<0>*)<sym> = t476;

    // 0x141f0d595: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint8_t*)0x7fff001fee03 = t481;
    *(uint8_t*)0x7fff001fee02 = t482;
    *(uint8_t*)0x7fff001fee01 = t483;
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x141f0d5df: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x9d;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x7e;
    *(uint8_t*)0x7fff001fed91 = 0xf5;
    *(uint64_t*)0x7fff001fed90 = v5284;

    // 0x141f0d625: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0x7b;
    *(uint8_t*)0x7fff001feded = 0x48;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0x86;
    *(uint64_t*)0x7fff001fede8 = v5364;

    // 0x141f0d649: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5409;

    // 0x141f0d696: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0x49;
    *(uint64_t*)0x7fff001ff008 = v4785;

    // 0x141f0d6b6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x7a;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x80;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x6;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v5534;

    // 0x141f0d6cd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x141f0d700: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x94;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0xfb;
    *(uint8_t*)0x7fff001fed8b = 0x3e;
    *(uint8_t*)0x7fff001fed8a = 0xf5;
    *(uint8_t*)0x7fff001fed89 = 0x86;
    *(uint64_t*)0x7fff001fed88 = v5629;

    // 0x141f0d823: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5969;

    // 0x141f0d861: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6042;

    // 0x141f0d995: cmp r15, rax
    *(bytes<0>*)<sym> = 0x862bcbe54f881a3f;

    // 0x141f0da21: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6595;

    // 0x141f0da45: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t484;
    *(uint8_t*)0x7fff001fee0e = t485;
    *(uint8_t*)0x7fff001fee0d = t486;
    *(uint8_t*)0x7fff001fee0c = t487;
    *(uint8_t*)0x7fff001fee0b = t488;
    *(uint8_t*)0x7fff001fee0a = t489;
    *(uint8_t*)0x7fff001fee09 = t490;
    *(uint64_t*)0x7fff001fee08 = v6642;

    // 0x141f0dbd4: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v6566;

    // 0x141f0dbd8: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v6728;

    // 0x141f0dbe1: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v7167;

    // 0x141f0dbe6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v6842;

    // 0x141f0dc17: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v7241;

    // 0x141f0dc69: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v7328;

    // 0x141f0dc98: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7371;

    // 0x1403c1558: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403c155d;

    // 0x1403c1565: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403c1569;

    // 0x1401a496c: push r14
    *(uint8_t*)0x7fff001feff7 = t533;
    *(uint8_t*)0x7fff001feff6 = t534;
    *(uint8_t*)0x7fff001feff5 = t535;
    *(uint8_t*)0x7fff001feff4 = t536;
    *(uint8_t*)0x7fff001feff3 = t537;
    *(uint8_t*)0x7fff001feff2 = t538;
    *(uint8_t*)0x7fff001feff1 = t539;
    *(uint64_t*)0x7fff001feff0 = v7580;

    // 0x1401a496e: push rsi
    *(uint8_t*)0x7fff001fefef = t540;
    *(uint8_t*)0x7fff001fefee = t541;
    *(uint8_t*)0x7fff001fefed = t542;
    *(uint8_t*)0x7fff001fefec = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v7588;

    // 0x1401a496f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t547;
    *(uint8_t*)0x7fff001fefe6 = t548;
    *(uint8_t*)0x7fff001fefe5 = t549;
    *(uint8_t*)0x7fff001fefe4 = t550;
    *(uint8_t*)0x7fff001fefe3 = t551;
    *(uint8_t*)0x7fff001fefe2 = t552;
    *(uint8_t*)0x7fff001fefe1 = t553;
    *(uint64_t*)0x7fff001fefe0 = v7620;

    // 0x1401a4970: push rbx
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v7618;

    // 0x1401a49c3: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a49ed: imul r8d, r14d, 0xf9cdcad1
    *(bytes<0>*)<sym> = t561;

    // 0x1401a49f4: xor r8d, 0x6fb4020b
    *(bytes<0>*)<sym> = t562;

    // 0x1401a4a17: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1a;
    *(uint8_t*)0x7fff001fefa9 = 0x4a;
    *(uint64_t*)0x7fff001fefa8 = 0x1401a4a1a;

    // 0x6f3fe12f7b5ee79: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t563;
    *(uint8_t*)0xe4fd65b79cca17c = t563;

    // 0x6f3fe12f7b5ee7b: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t564;
    *(uint8_t*)0xe4fd65b79cca17c = t564;

    // 0x6f3fe12f7b5ee7d: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t565;
    *(uint8_t*)0xe4fd65b79cca17c = t565;

    // 0x6f3fe12f7b5ee7f: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t566;
    *(uint8_t*)0xe4fd65b79cca17c = t566;

    // 0x6f3fe12f7b5ee81: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t567;
    *(uint8_t*)0xe4fd65b79cca17c = t567;

    // 0x6f3fe12f7b5ee83: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t568;
    *(uint8_t*)0xe4fd65b79cca17c = t568;

    // 0x6f3fe12f7b5ee85: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t569;
    *(uint8_t*)0xe4fd65b79cca17c = t569;

    // 0x6f3fe12f7b5ee87: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t570;
    *(uint8_t*)0xe4fd65b79cca17c = t570;

    // 0x6f3fe12f7b5ee89: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t571;
    *(uint8_t*)0xe4fd65b79cca17c = t571;

    // 0x6f3fe12f7b5ee8b: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t572;
    *(uint8_t*)0xe4fd65b79cca17c = t572;

    // 0x6f3fe12f7b5ee8d: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t573;
    *(uint8_t*)0xe4fd65b79cca17c = t573;

    // 0x6f3fe12f7b5ee8f: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t574;
    *(uint8_t*)0xe4fd65b79cca17c = t574;

    // 0x6f3fe12f7b5ee91: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t575;
    *(uint8_t*)0xe4fd65b79cca17c = t575;

    // 0x6f3fe12f7b5ee93: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t576;
    *(uint8_t*)0xe4fd65b79cca17c = t576;

    // 0x6f3fe12f7b5ee95: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t577;
    *(uint8_t*)0xe4fd65b79cca17c = t577;

    // 0x6f3fe12f7b5ee97: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t578;
    *(uint8_t*)0xe4fd65b79cca17c = t578;

    // 0x6f3fe12f7b5ee99: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t579;
    *(uint8_t*)0xe4fd65b79cca17c = t579;

    // 0x6f3fe12f7b5ee9b: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t580;
    *(uint8_t*)0xe4fd65b79cca17c = t580;

    // 0x6f3fe12f7b5ee9d: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t581;
    *(uint8_t*)0xe4fd65b79cca17c = t581;

    // 0x6f3fe12f7b5ee9f: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t582;
    *(uint8_t*)0xe4fd65b79cca17c = t582;

    // 0x6f3fe12f7b5eea1: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t583;
    *(uint8_t*)0xe4fd65b79cca17c = t583;

    // 0x6f3fe12f7b5eea3: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t584;
    *(uint8_t*)0xe4fd65b79cca17c = t584;

    // 0x6f3fe12f7b5eea5: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t585;
    *(uint8_t*)0xe4fd65b79cca17c = t585;

    // 0x6f3fe12f7b5eea7: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t586;
    *(uint8_t*)0xe4fd65b79cca17c = t586;

    // 0x6f3fe12f7b5eea9: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t587;
    *(uint8_t*)0xe4fd65b79cca17c = t587;

    // 0x6f3fe12f7b5eeab: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t588;
    *(uint8_t*)0xe4fd65b79cca17c = t588;

    // 0x6f3fe12f7b5eead: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t589;
    *(uint8_t*)0xe4fd65b79cca17c = t589;

    // 0x6f3fe12f7b5eeaf: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t590;
    *(uint8_t*)0xe4fd65b79cca17c = t590;

    // 0x6f3fe12f7b5eeb1: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t591;
    *(uint8_t*)0xe4fd65b79cca17c = t591;

    // 0x6f3fe12f7b5eeb3: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t592;
    *(uint8_t*)0xe4fd65b79cca17c = t592;

    // 0x6f3fe12f7b5eeb5: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t593;
    *(uint8_t*)0xe4fd65b79cca17c = t593;

    // 0x6f3fe12f7b5eeb7: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t594;
    *(uint8_t*)0xe4fd65b79cca17c = t594;

    // 0x6f3fe12f7b5eeb9: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t595;
    *(uint8_t*)0xe4fd65b79cca17c = t595;

    // 0x6f3fe12f7b5eebb: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t596;
    *(uint8_t*)0xe4fd65b79cca17c = t596;

    // 0x6f3fe12f7b5eebd: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t597;
    *(uint8_t*)0xe4fd65b79cca17c = t597;

    // 0x6f3fe12f7b5eebf: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t598;
    *(uint8_t*)0xe4fd65b79cca17c = t598;

    // 0x6f3fe12f7b5eec1: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t599;
    *(uint8_t*)0xe4fd65b79cca17c = t599;

    // 0x6f3fe12f7b5eec3: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t600;
    *(uint8_t*)0xe4fd65b79cca17c = t600;

    // 0x6f3fe12f7b5eec5: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t601;
    *(uint8_t*)0xe4fd65b79cca17c = t601;

    // 0x6f3fe12f7b5eec7: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t602;
    *(uint8_t*)0xe4fd65b79cca17c = t602;

    // 0x6f3fe12f7b5eec9: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t603;
    *(uint8_t*)0xe4fd65b79cca17c = t603;

    // 0x6f3fe12f7b5eecb: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t604;
    *(uint8_t*)0xe4fd65b79cca17c = t604;

    // 0x6f3fe12f7b5eecd: add byte ptr [rax], al
    *(uint8_t*)0xe4fd65b79cca17c = t605;
    *(uint8_t*)0xe4fd65b79cca17c = t605;
```
