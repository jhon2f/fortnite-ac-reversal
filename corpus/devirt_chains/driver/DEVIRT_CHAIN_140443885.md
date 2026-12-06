# Devirtualized pseudocode — chain driver_140443885

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443885` |
| seed | `0xccbcb3bcffe29a56` |
| insns_emulated | `3660` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590ca1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 933 |
| raw mem_writes | 6413 |
| stmts after lifting | 2232 |
| constant-only writes before fold | 1009 |
| constant-only writes after fold  | 1009 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 508 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590ca20
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = zext<?>(v2847)
    t3 = zext<?>(v2855)
    t4 = zext<?>(v2858)
    t5 = (v2866 >> 0x17)
    t6 = zext<?>(v2877)
    t7 = zext<?>(v2880)
    t8 = zext<?>(v2896)
    t9 = zext<?>(v2899)
   t10 = zext<?>(v2910)
   t11 = (v2900 << 0x17)
   t12 = (v2859 | v2918)
   t13 = (v2932 >> 0x2e)
   t14 = zext<?>(v2951)
   t15 = zext<?>(v2954)
   t16 = (v2955 << 0x2e)
   t17 = (v2925 & v2970)
   t18 = (v2972 - v2979)
   t19 = (v2981 + v2963)
   t20 = zext<?>(v3012)
   t21 = zext<?>(v3015)
   t22 = zext<?>(v3031)
   t23 = (v3032 << 0x17)
   t24 = (v3016 | v3042)
   t25 = zext<?>(v3056)
   t26 = zext<?>(v3072)
   t27 = (v3073 << 0x2e)
   t28 = (v3049 & v2970)
   t29 = (v3088 | v3081)
   t30 = (v3134 ^ v3132)
   t31 = (v3136 * v3132)
   t32 = (v3147 >> 0x3c)
   t33 = (v3156 >> 0x20)
   t34 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t35 = (v3165 ^ v3143)
   t36 = (v3172 * v3132)
   t37 = (v3187 ^ v3185)
   t38 = (v3189 * v3185)
   t39 = (v3200 >> 0x3c)
   t40 = (v3209 >> 0x20)
   t41 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t42 = (v3218 ^ v3196)
   t43 = (v3225 * v3185)
   t44 = (v3232 ^ v3183)
   t45 = (v3247 ^ v3245)
   t46 = (v3260 * v3245)
   t47 = (v3271 >> 0x3c)
   t48 = (v3280 >> 0x20)
   t49 = (v3282 >> (zext<64>(extract<7:0>(v3273)) & 0x3f))
   t50 = (v3296 ^ v3236)
   t51 = (v3289 ^ v3267)
   t52 = (v3305 * v3245)
   t53 = (v3312 ^ v3243)
   t54 = (v3334 ^ v3316)
   t55 = (v3336 | v3298)
   t56 = (v3352 ^ v3350)
   t57 = (v3354 * v3350)
   t58 = (v3365 >> 0x3c)
   t59 = (v3374 >> 0x20)
   t60 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t61 = (v3383 ^ v3361)
   t62 = (v3390 * v3350)
   t63 = (v3397 ^ v3243)
   t64 = (v3408 ^ v3401)
   t65 = (v3410 | v3343)
   t66 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v3450)
   t68 = (v3585 * v3598)
   t69 = (v3615 + v3600)
   t70 = (v3655 * v3636)
   t71 = (v3674 * v3672)
   t72 = (v3657 + v3676)
   t73 = (v3680 * v3451)
   t74 = (v3676 - v3688)
   t75 = (v3724 * v3636)
   t76 = (v3731 + v3703)
   t77 = (v3735 + v2403)
   t78 = (v3762 - v3491)
   t79 = concat(extract<63:8>(v4581), 0x0)
   t80 = (v4615 * v4547)
   t81 = (v4600 * v4632)
   t82 = (v4617 + v4634)
   t83 = (v4638 * v4646)
   t84 = (v4634 - v4648)
   t85 = (v4684 * v4547)
   t86 = (v4691 + v4663)
   t87 = (v4695 + v4549)
   t88 = (v4814 * v4816)
   t89 = (v4824 ^ v4822)
   t90 = (v4826 * v4822)
   t91 = (v4837 >> 0x3c)
   t92 = (v4846 >> 0x20)
   t93 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t94 = (v4855 ^ v4833)
   t95 = (v4872 * v4822)
   t96 = (v4885 ^ v4883)
   t97 = (v4887 * v4883)
   t98 = (v4898 >> 0x3c)
   t99 = (v4907 >> 0x20)
  t100 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
  t101 = (v4916 ^ v4894)
  t102 = (v4923 * v4883)
  t103 = (v4930 ^ v4879)
  t104 = (v4943 ^ v4941)
  t105 = (v4945 * v4941)
  t106 = (v4956 >> 0x3c)
  t107 = (v4965 >> 0x20)
  t108 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t109 = (v4981 + v4934)
  t110 = (v4974 ^ v4952)
  t111 = (v4991 * v4941)
  t112 = (v4998 ^ v4879)
  t113 = (v5011 ^ v5009)
  t114 = (v5013 * v5009)
  t115 = (v5024 >> 0x3c)
  t116 = (v5033 >> 0x20)
  t117 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
  t118 = (v5049 ^ v5002)
  t119 = (v5042 ^ v5020)
  t120 = (v5058 * v5009)
  t121 = (v5065 ^ v4879)
  t122 = (v5076 ^ v5069)
  t123 = (v5078 | v5051)
  t124 = concat(0x0, ((v5109 == 1) ? 0x1 : 0x0))
  t125 = (v4818 ^ v5113)
  t126 = (v5115 * v5113)
  t127 = (v5126 >> 0x3c)
  t128 = (v5135 >> 0x20)
  t129 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
  t130 = (v5144 ^ v5122)
  t131 = (v5166 * v5113)
  t132 = (v5173 ^ v4879)
  t133 = concat(0x0, ((v5199 == 1) ? 0x1 : 0x0))
  t134 = (v5205 ^ v5203)
  t135 = (v5207 * v5203)
  t136 = (v5218 >> 0x3c)
  t137 = (v5227 >> 0x20)
  t138 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t139 = zext<?>(v5243)
  t140 = (v5244 * v4983)
  t141 = (v5236 ^ v5214)
  t142 = (v5257 * v5203)
  t143 = (v5264 ^ v3243)
  t144 = (v5268 - v5251)
  t145 = (v5283 + v5275)
  t146 = (v5310 ^ v5306)
  t147 = (v5312 * v5306)
  t148 = (v5323 >> 0x3c)
  t149 = (v5332 >> 0x20)
  t150 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t151 = (v5350 ^ v5348)
  t152 = (v5354 * v5348)
  t153 = (v5365 >> 0x3c)
  t154 = (v5374 >> 0x20)
  t155 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
  t156 = (v5341 ^ v5319)
  t157 = (v5390 * v5306)
  t158 = (v5383 ^ v5361)
  t159 = (v5401 * v5348)
  t160 = (v5397 ^ v5408)
  t161 = (v5419 ^ v5412)
  t162 = (v5430 ^ v5428)
  t163 = (v5432 * v5428)
  t164 = (v5443 >> 0x3c)
  t165 = (v5452 >> 0x20)
  t166 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
  t167 = (v5461 ^ v5439)
  t168 = (v5468 * v5428)
  t169 = (v5475 ^ v5408)
  t170 = (v5486 ^ v5479)
  t171 = (v5497 ^ v5495)
  t172 = (v5499 * v5495)
  t173 = (v5510 >> 0x3c)
  t174 = (v5519 >> 0x20)
  t175 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t176 = (v5488 | v5421)
  t177 = (v5528 ^ v5506)
  t178 = (v5542 * v5495)
  t179 = (v5549 ^ v5408)
  t180 = (v5560 ^ v5553)
  t181 = (v5584 - v5255)
  t182 = (v5597 + 0x7c279)
  t183 = (v5617 - v5613)
  t184 = (v5619 * v4646)
  t185 = (v5255 + v5613)
  t186 = (v5653 + v5627)
  t187 = (v5663 - v5655)
  t188 = (v5562 | v5535)
  t189 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
  t190 = (v5726 ^ v5724)
  t191 = (v5728 * v5724)
  t192 = (v5739 >> 0x3c)
  t193 = (v5748 >> 0x20)
  t194 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
  t195 = (v5757 ^ v5735)
  t196 = (v5764 * v5724)
  t197 = (v5771 ^ v5408)
  t198 = (v5793 - v5655)
  t199 = (v5811 + v5803)
  t200 = (v5888 - v5880)
  t201 = (v6226 - v5655)
  t202 = (v6265 + v6257)
  t203 = (v6275 + v6277)
  t204 = (v5613 + v6279)
  t205 = (v6298 + v5627)
  t206 = (v6330 + v6322)
  t207 = (v6367 | v6369)
  t208 = (v6371 * v3617)
  t209 = (v6382 * v6384)
  t210 = (v6411 >> 0x3e)
  t211 = (v6422 * v6384)
  t212 = (v6413 + v3600)
  t213 = (v6386 + v6378)
  t214 = (v6429 - v6378)
  t215 = (v6433 - v6378)
  t216 = (v6553 * v6560)
  t217 = (v6568 * v6570)
  t218 = (v6572 + v6566)
  t219 = (v6576 + v3688)
  t220 = (v6560 * v6570)
  t221 = (v6594 + v3703)
  t222 = (v6712 * v6714)
  t223 = (v6714 - v6705)
  t224 = (v6720 + v6728)
  t225 = (v6716 - v6740)
  t226 = (v6744 - v6705)
  t227 = (v6752 + v6728)
  t228 = (v6760 * v6365)
  t229 = (v6730 - v6740)
  t230 = (v6788 - v6768)
  t231 = (v6740 + v6705)
  t232 = (v6808 + v6768)
  t233 = (v6824 + v6816)
  t234 = zext<?>(v6844)
  t235 = zext<?>(v6849)
  t236 = zext<?>(v6857)
  t237 = zext<?>(v6862)
  t238 = zext<?>(v6871)
  t239 = zext<?>(v6876)
  t240 = zext<?>(v6884)
  t241 = zext<?>(v6892)
  t242 = (v6902 >> 0x17)
  t243 = (v6911 >> 0x17)
  t244 = zext<?>(v6920)
  t245 = zext<?>(v6923)
  t246 = zext<?>(v6931)
  t247 = zext<?>(v6934)
  t248 = concat(0x0, (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((~(v6968) & ~(v6972)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v6976)
  t251 = zext<?>(v6987)
  t252 = zext<?>(v6995)
  t253 = zext<?>(v7004)
  t254 = zext<?>(v7013)
  t255 = (v7005 << 0x17)
  t256 = (v6893 | v7021)
  t257 = (v6842 >> 0x2e)
  t258 = (v6847 >> 0x2e)
  t259 = zext<?>(v7049)
  t260 = zext<?>(v7052)
  t261 = concat(0x0, (((~(v7069) & ~(v7073)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7077)
  t263 = concat(0x0, ((v7098 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v7102)
  t265 = zext<?>(v7110)
  t266 = concat(0x0, (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7187)
  t268 = zext<?>(v7196)
  t269 = concat(0x0, ((v7217 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v7221)
  t271 = zext<?>(v7229)
  t272 = zext<?>(v7237)
  t273 = zext<?>(v7248)
  t274 = zext<?>(v7257)
  t275 = zext<?>(v7266)
  t276 = (v7028 & v7275)
  t277 = (v7267 << 0x2e)
  t278 = (v7277 | v7284)
  t279 = (v7339 - v7291)
  t280 = (v7349 + v7291)
  t281 = (v7374 * v7381)
  t282 = (v7381 * v7398)
  t283 = (v7400 + v4663)
  t284 = (v7434 * v7425)
  t285 = (v7442 - v5255)
  t286 = (v7449 - v7436)
  t287 = (v7459 - v7457)
  t288 = (v7475 + v7467)
  t289 = (v7495 * v7427)
  t290 = (v7501 + v7497)
  t291 = (v7515 * v7526)
  t292 = (v7538 - v7524)
  t293 = (v7524 + v7534)
  t294 = (v7540 - v7534)
  t295 = (v7526 - v7534)
  t296 = (v7621 * v7623)
  t297 = (v7625 + v7383)
  t298 = (v7629 + v4648)
  t299 = (v7436 + v6279)
  t300 = (v7728 + v7720)
  t301 = (v7757 + v5775)
  t302 = (v7810 * v7427)
  t303 = (v7824 + v7816)
  t304 = (v7846 + v7838)
  t305 = (v7860 + v7771)
  t306 = (v7894 + v7886)
  t307 = (v7896 + v6346)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<31:0>(v2840)
  t393 = (v2844 & 0x7fffff)
  t394 = extract<31:0>((0xf8 + v2840))
  t395 = (v2855 & 0x7fffff)
  t396 = extract<31:0>(v2870)
  t397 = (v2877 & 0x7fffff)
  t398 = (v2858 - v2847)
  t399 = (v2896 + zext<?>(v2890))
  t400 = (v2899 & 0x7fffff)
  t401 = (v2910 - v2880)
  t402 = extract<31:0>(v2936)
  t403 = (v2951 + zext<?>(v2945))
  t404 = extract<31:0>((0xf0 + v2934))
  t405 = (v3012 & 0x7fffff)
  t406 = (v3015 - v2847)
  t407 = (extract<31:0>(v2870) + zext<?>(v3025))
  t408 = (v3031 & 0x7fffff)
  t409 = (v3056 - v2880)
  t410 = (extract<31:0>(v2936) + zext<?>(v3066))
  t411 = extract<63:56>(v3095)
  t412 = extract<55:48>(v3095)
  t413 = extract<47:40>(v3095)
  t414 = extract<39:32>(v3095)
  t415 = extract<31:24>(v3095)
  t416 = extract<23:16>(v3095)
  t417 = extract<15:8>(v3095)
  t418 = extract<63:56>(v2934)
  t419 = extract<55:48>(v2934)
  t420 = extract<47:40>(v2934)
  t421 = extract<39:32>(v2934)
  t422 = extract<31:24>(v2934)
  t423 = extract<23:16>(v2934)
  t424 = extract<15:8>(v2934)
  t425 = extract<63:56>(v3243)
  t426 = extract<55:48>(v3243)
  t427 = extract<47:40>(v3243)
  t428 = extract<39:32>(v3243)
  t429 = extract<31:24>(v3243)
  t430 = extract<23:16>(v3243)
  t431 = extract<15:8>(v3243)
  t432 = (extract<31:0>(v3448) & 0x1)
  t433 = extract<63:56>(v3451)
  t434 = extract<55:48>(v3451)
  t435 = extract<47:40>(v3451)
  t436 = extract<39:32>(v3451)
  t437 = extract<31:24>(v3450)
  t438 = extract<23:16>(v3450)
  t439 = extract<15:8>(v3450)
  t440 = extract<63:56>(v3585)
  t441 = extract<55:48>(v3585)
  t442 = extract<47:40>(v3585)
  t443 = extract<39:32>(v3585)
  t444 = extract<31:24>(v3585)
  t445 = extract<23:16>(v3585)
  t446 = extract<15:8>(v3585)
  t447 = extract<63:56>(v3600)
  t448 = extract<55:48>(v3600)
  t449 = extract<47:40>(v3600)
  t450 = extract<39:32>(v3600)
  t451 = extract<31:24>(v3600)
  t452 = extract<23:16>(v3600)
  t453 = extract<15:8>(v3600)
  t454 = extract<63:56>(v3617)
  t455 = extract<55:48>(v3617)
  t456 = extract<47:40>(v3617)
  t457 = extract<39:32>(v3617)
  t458 = extract<31:24>(v3617)
  t459 = extract<23:16>(v3617)
  t460 = extract<15:8>(v3617)
  t461 = extract<63:56>(v3640)
  t462 = extract<55:48>(v3640)
  t463 = extract<47:40>(v3640)
  t464 = extract<39:32>(v3640)
  t465 = extract<31:24>(v3640)
  t466 = extract<23:16>(v3640)
  t467 = extract<15:8>(v3640)
  t468 = extract<63:56>(v3636)
  t469 = extract<55:48>(v3636)
  t470 = extract<47:40>(v3636)
  t471 = extract<39:32>(v3636)
  t472 = extract<31:24>(v3636)
  t473 = extract<23:16>(v3636)
  t474 = extract<15:8>(v3636)
  t475 = extract<63:56>(v3688)
  t476 = extract<55:48>(v3688)
  t477 = extract<47:40>(v3688)
  t478 = extract<39:32>(v3688)
  t479 = extract<31:24>(v3688)
  t480 = extract<23:16>(v3688)
  t481 = extract<15:8>(v3688)
  t482 = extract<63:56>(v3703)
  t483 = extract<55:48>(v3703)
  t484 = extract<47:40>(v3703)
  t485 = extract<39:32>(v3703)
  t486 = extract<31:24>(v3703)
  t487 = extract<23:16>(v3703)
  t488 = extract<15:8>(v3703)
  t489 = extract<63:56>(v3743)
  t490 = extract<55:48>(v3743)
  t491 = extract<47:40>(v3743)
  t492 = extract<39:32>(v3743)
  t493 = extract<31:24>(v3743)
  t494 = extract<23:16>(v3743)
  t495 = extract<15:8>(v3743)
  t496 = extract<63:56>(v4521)
  t497 = extract<55:48>(v4521)
  t498 = extract<47:40>(v4521)
  t499 = extract<39:32>(v4521)
  t500 = extract<31:24>(v4521)
  t501 = extract<23:16>(v4521)
  t502 = extract<15:8>(v4521)
  t503 = extract<63:56>(v4534)
  t504 = extract<55:48>(v4534)
  t505 = extract<47:40>(v4534)
  t506 = extract<39:32>(v4534)
  t507 = extract<31:24>(v4534)
  t508 = extract<23:16>(v4534)
  t509 = extract<15:8>(v4534)
  t510 = extract<63:56>(v4549)
  t511 = extract<55:48>(v4549)
  t512 = extract<47:40>(v4549)
  t513 = extract<39:32>(v4549)
  t514 = extract<31:24>(v4549)
  t515 = extract<23:16>(v4549)
  t516 = extract<15:8>(v4549)
  t517 = extract<63:56>(v4581)
  t518 = extract<55:48>(v4581)
  t519 = extract<47:40>(v4581)
  t520 = extract<39:32>(v4581)
  t521 = extract<31:24>(v4581)
  t522 = extract<23:16>(v4581)
  t523 = extract<15:8>(v4581)
  t524 = extract<63:56>(v4600)
  t525 = extract<55:48>(v4600)
  t526 = extract<47:40>(v4600)
  t527 = extract<39:32>(v4600)
  t528 = extract<31:24>(v4600)
  t529 = extract<23:16>(v4600)
  t530 = extract<15:8>(v4600)
  t531 = extract<63:56>(v4547)
  t532 = extract<55:48>(v4547)
  t533 = extract<47:40>(v4547)
  t534 = extract<39:32>(v4547)
  t535 = extract<31:24>(v4547)
  t536 = extract<23:16>(v4547)
  t537 = extract<15:8>(v4547)
  t538 = extract<63:56>(v4648)
  t539 = extract<55:48>(v4648)
  t540 = extract<47:40>(v4648)
  t541 = extract<39:32>(v4648)
  t542 = extract<31:24>(v4648)
  t543 = extract<23:16>(v4648)
  t544 = extract<15:8>(v4648)
  t545 = extract<63:56>(v4663)
  t546 = extract<55:48>(v4663)
  t547 = extract<47:40>(v4663)
  t548 = extract<39:32>(v4663)
  t549 = extract<31:24>(v4663)
  t550 = extract<23:16>(v4663)
  t551 = extract<15:8>(v4663)
  t552 = extract<63:56>(v4705)
  t553 = extract<55:48>(v4705)
  t554 = extract<47:40>(v4705)
  t555 = extract<39:32>(v4705)
  t556 = extract<31:24>(v4705)
  t557 = extract<23:16>(v4705)
  t558 = extract<15:8>(v4705)
  t559 = (v5177 - v5184)
  t560 = (extract<31:0>(v5201) & extract<31:0>(v5111))
  t561 = extract<63:56>(v5285)
  t562 = extract<55:48>(v5285)
  t563 = extract<47:40>(v5285)
  t564 = extract<39:32>(v5285)
  t565 = extract<31:24>(v5285)
  t566 = extract<23:16>(v5285)
  t567 = extract<15:8>(v5285)
  t568 = extract<63:56>(v5255)
  t569 = extract<55:48>(v5255)
  t570 = extract<47:40>(v5255)
  t571 = extract<39:32>(v5255)
  t572 = extract<31:24>(v5255)
  t573 = extract<23:16>(v5255)
  t574 = extract<15:8>(v5255)
  t575 = extract<63:56>(v5627)
  t576 = extract<55:48>(v5627)
  t577 = extract<47:40>(v5627)
  t578 = extract<39:32>(v5627)
  t579 = extract<31:24>(v5627)
  t580 = extract<23:16>(v5627)
  t581 = extract<15:8>(v5627)
  t582 = extract<63:56>(v5775)
  t583 = extract<55:48>(v5775)
  t584 = extract<47:40>(v5775)
  t585 = extract<39:32>(v5775)
  t586 = extract<31:24>(v5775)
  t587 = extract<23:16>(v5775)
  t588 = extract<15:8>(v5775)
  t589 = extract<63:56>(v6279)
  t590 = extract<55:48>(v6279)
  t591 = extract<47:40>(v6279)
  t592 = extract<39:32>(v6279)
  t593 = extract<31:24>(v6279)
  t594 = extract<23:16>(v6279)
  t595 = extract<15:8>(v6279)
  t596 = extract<63:56>(v6346)
  t597 = extract<55:48>(v6346)
  t598 = extract<47:40>(v6346)
  t599 = extract<39:32>(v6346)
  t600 = extract<31:24>(v6346)
  t601 = extract<23:16>(v6346)
  t602 = extract<15:8>(v6346)
  t603 = extract<63:56>(v6532)
  t604 = extract<55:48>(v6532)
  t605 = extract<47:40>(v6532)
  t606 = extract<39:32>(v6532)
  t607 = extract<31:24>(v6532)
  t608 = extract<23:16>(v6532)
  t609 = extract<15:8>(v6532)
  t610 = extract<63:56>(v6684)
  t611 = extract<55:48>(v6684)
  t612 = extract<47:40>(v6684)
  t613 = extract<39:32>(v6684)
  t614 = extract<31:24>(v6684)
  t615 = extract<23:16>(v6684)
  t616 = extract<15:8>(v6684)
  t617 = extract<31:0>(v6842)
  t618 = (v6844 | extract<31:0>(v6847))
  t619 = extract<31:0>((v6409 + v6847))
  t620 = (v6857 - v6849)
  t621 = (v6871 & 0x7fffff)
  t622 = (v6857 & 0x7fffff)
  t623 = (v6862 & 0x7fffff)
  t624 = extract<31:0>(v6913)
  t625 = (v6920 & 0x7fffff)
  t626 = extract<31:0>((v6913 + v6904))
  t627 = (extract<31:0>(v6913) | extract<31:0>(v6904))
  t628 = (v6876 - v6884)
  t629 = (v6892 - v6884)
  t630 = (v6931 + extract<31:0>(v6957))
  t631 = (v6976 & 0x7fffff)
  t632 = (v6976 - v6934)
  t633 = (v6995 - extract<31:0>(v6974))
  t634 = (0x7fffff & v7004)
  t635 = extract<31:0>(v7035)
  t636 = (v7049 | extract<31:0>(v7042))
  t637 = (v6923 - v6987)
  t638 = (extract<31:0>(v6904) + extract<31:0>(v6957))
  t639 = (v7077 & 0x7fffff)
  t640 = (extract<31:0>(v7100) & extract<31:0>(v6957))
  t641 = (v7102 | extract<31:0>(v7075))
  t642 = (v7013 - v6987)
  t643 = extract<63:56>(v7135)
  t644 = extract<55:48>(v7135)
  t645 = extract<47:40>(v7135)
  t646 = extract<39:32>(v7135)
  t647 = extract<31:24>(v7135)
  t648 = extract<23:16>(v7135)
  t649 = extract<15:8>(v7135)
  t650 = extract<63:56>(v7148)
  t651 = extract<55:48>(v7148)
  t652 = extract<47:40>(v7148)
  t653 = extract<39:32>(v7148)
  t654 = extract<31:24>(v7148)
  t655 = extract<23:16>(v7148)
  t656 = extract<15:8>(v7148)
  t657 = extract<63:56>(v7161)
  t658 = extract<55:48>(v7161)
  t659 = extract<47:40>(v7161)
  t660 = extract<39:32>(v7161)
  t661 = extract<31:24>(v7161)
  t662 = extract<23:16>(v7161)
  t663 = extract<15:8>(v7161)
  t664 = extract<63:56>(v6834)
  t665 = extract<55:48>(v6834)
  t666 = extract<47:40>(v6834)
  t667 = extract<39:32>(v6834)
  t668 = extract<31:24>(v6834)
  t669 = extract<23:16>(v6834)
  t670 = extract<15:8>(v6834)
  t671 = (v6934 + extract<31:0>(v6974))
  t672 = -(v7187)
  t673 = (v7196 & 0x7fffff)
  t674 = (extract<31:0>(v7219) & extract<31:0>(v6974))
  t675 = (v7221 | extract<31:0>(v7174))
  t676 = (v7229 + v7052)
  t677 = (extract<31:0>(v7246) + extract<31:0>(v7042))
  t678 = (v7248 + v7110)
  t679 = (v7257 - v7237)
  t680 = extract<63:56>(v7353)
  t681 = extract<55:48>(v7353)
  t682 = extract<47:40>(v7353)
  t683 = extract<39:32>(v7353)
  t684 = extract<31:24>(v7353)
  t685 = extract<23:16>(v7353)
  t686 = extract<15:8>(v7353)
  t687 = extract<63:56>(v7383)
  t688 = extract<55:48>(v7383)
  t689 = extract<47:40>(v7383)
  t690 = extract<39:32>(v7383)
  t691 = extract<31:24>(v7383)
  t692 = extract<23:16>(v7383)
  t693 = extract<15:8>(v7383)
  t694 = extract<63:56>(v7404)
  t695 = extract<55:48>(v7404)
  t696 = extract<47:40>(v7404)
  t697 = extract<39:32>(v7404)
  t698 = extract<31:24>(v7404)
  t699 = extract<23:16>(v7404)
  t700 = extract<15:8>(v7404)
  t701 = extract<63:56>(v7600)
  t702 = extract<55:48>(v7600)
  t703 = extract<47:40>(v7600)
  t704 = extract<39:32>(v7600)
  t705 = extract<31:24>(v7600)
  t706 = extract<23:16>(v7600)
  t707 = extract<15:8>(v7600)
  t708 = extract<63:56>(v7701)
  t709 = extract<55:48>(v7701)
  t710 = extract<47:40>(v7701)
  t711 = extract<39:32>(v7701)
  t712 = extract<31:24>(v7701)
  t713 = extract<23:16>(v7701)
  t714 = extract<15:8>(v7701)
  t715 = extract<63:56>(v7738)
  t716 = extract<55:48>(v7738)
  t717 = extract<47:40>(v7738)
  t718 = extract<39:32>(v7738)
  t719 = extract<31:24>(v7738)
  t720 = extract<23:16>(v7738)
  t721 = extract<15:8>(v7738)
  t722 = extract<7:0>(v7972)
  t723 = (0x2 * extract<7:0>(v7972))
  t724 = (0x3 * extract<7:0>(v7972))
  t725 = (0x4 * extract<7:0>(v7972))
  t726 = (0x5 * extract<7:0>(v7972))
  t727 = (0x6 * extract<7:0>(v7972))
  t728 = (0x7 * extract<7:0>(v7972))
  t729 = (0x8 * extract<7:0>(v7972))
  t730 = (0x9 * extract<7:0>(v7972))
  t731 = (0xa * extract<7:0>(v7972))
  t732 = (0xb * extract<7:0>(v7972))
  t733 = (0xc * extract<7:0>(v7972))
  t734 = (0xd * extract<7:0>(v7972))
  t735 = (0xe * extract<7:0>(v7972))
  t736 = (0xf * extract<7:0>(v7972))
  t737 = (0x10 * extract<7:0>(v7972))
  t738 = (0x11 * extract<7:0>(v7972))
  t739 = (0x12 * extract<7:0>(v7972))
  t740 = (0x13 * extract<7:0>(v7972))
  t741 = (0x14 * extract<7:0>(v7972))
  t742 = (0x15 * extract<7:0>(v7972))
  t743 = (0x16 * extract<7:0>(v7972))
  t744 = (0x17 * extract<7:0>(v7972))
  t745 = (0x18 * extract<7:0>(v7972))
  t746 = (0x19 * extract<7:0>(v7972))
  t747 = (0x1a * extract<7:0>(v7972))
  t748 = (0x1b * extract<7:0>(v7972))
  t749 = (0x1c * extract<7:0>(v7972))
  t750 = (0x1d * extract<7:0>(v7972))
  t751 = (0x1e * extract<7:0>(v7972))
  t752 = (0x1f * extract<7:0>(v7972))
  t753 = (0x20 * extract<7:0>(v7972))
  t754 = (0x21 * extract<7:0>(v7972))
  t755 = (0x22 * extract<7:0>(v7972))
  t756 = (0x23 * extract<7:0>(v7972))
  t757 = (0x24 * extract<7:0>(v7972))
  t758 = (0x25 * extract<7:0>(v7972))
  t759 = (0x26 * extract<7:0>(v7972))
  t760 = (0x27 * extract<7:0>(v7972))
  t761 = (0x28 * extract<7:0>(v7972))
  t762 = (0x29 * extract<7:0>(v7972))
  t763 = (0x2a * extract<7:0>(v7972))
  t764 = (0x2b * extract<7:0>(v7972))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14148b7fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405d229d: mov rbp, rsp
    rbp = v2770;

    // 0x1405d22a7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1405d22d2: mov r10, rdx
    r10 = v2825;

    // 0x1405d22d9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1405d22e6: mov edx, ecx
    rdx = t1;

    // 0x1405d22e8: and edx, ebx
    rdx = t2;

    // 0x1405d22ea: lea r11d, [rcx + 0xf8]
    r11 = t3;

    // 0x1405d22f1: and r11d, ebx
    r11 = t4;

    // 0x1405d22f4: mov rax, rcx
    rax = v2840;

    // 0x1405d22f7: mov r8, rcx
    r8 = v2840;

    // 0x1405d22fa: shr rax, 0x17
    rax = t5;

    // 0x1405d22fe: mov ecx, eax
    rcx = t6;

    // 0x1405d2300: and ecx, ebx
    rcx = t7;

    // 0x1405d2305: mov esi, eax
    rsi = t8;

    // 0x1405d2307: adc esi, 0
    rsi = t9;

    // 0x1405d230a: mov edi, esi
    rdi = t9;

    // 0x1405d230c: and edi, ebx
    rdi = t10;

    // 0x1405d230e: shl rsi, 0x17
    rsi = t11;

    // 0x1405d2312: or r11, rsi
    r11 = t12;

    // 0x1405d2315: mov rsi, r8
    rsi = v2868;

    // 0x1405d2318: mov r9, r8
    r9 = v2868;

    // 0x1405d231b: shr rsi, 0x2e
    rsi = t13;

    // 0x1405d2321: mov edi, esi
    rdi = t14;

    // 0x1405d2323: adc edi, 0
    rdi = t15;

    // 0x1405d2326: shl rdi, 0x2e
    rdi = t16;

    // 0x1405d2334: and r11, r8
    r11 = t17;

    // 0x1405d233e: sub r11, r15
    r11 = t18;

    // 0x1405d2341: add r11, rdi
    r11 = t19;

    // 0x1405d234c: lea edi, [r9 + 0xf0]
    rdi = t20;

    // 0x1405d2353: and edi, ebx
    rdi = t21;

    // 0x1405d2357: adc eax, 0
    rax = t22;

    // 0x1405d235a: mov edx, eax
    rdx = t22;

    // 0x1405d235c: shl rax, 0x17
    rax = t23;

    // 0x1405d2360: or rdi, rax
    rdi = t24;

    // 0x1405d2363: and edx, ebx
    rdx = t25;

    // 0x1405d2367: adc esi, 0
    rsi = t26;

    // 0x1405d236a: shl rsi, 0x2e
    rsi = t27;

    // 0x1405d236e: and rdi, r8
    rdi = t28;

    // 0x1405d2371: or rdi, rsi
    rdi = t29;

    // 0x1405d2398: mov rdx, r9
    rdx = v2934;

    // 0x1405d239b: xor rdx, rax
    rdx = t30;

    // 0x1405d239e: imul rdx, rax
    rdx = t31;

    // 0x1405d23a2: mov rcx, rdx
    rcx = v3143;

    // 0x1405d23a5: shr rcx, 0x3c
    rcx = t32;

    // 0x1405d23a9: mov rdi, rdx
    rdi = v3143;

    // 0x1405d23ac: shr rdi, 0x20
    rdi = t33;

    // 0x1405d23b0: shr rdi, cl
    rdi = t34;

    // 0x1405d23b3: xor rdi, rdx
    rdi = t35;

    // 0x1405d23b6: imul rdi, rax
    rdi = t36;

    // 0x1405d23ba: mov r8, rdi
    r8 = v3179;

    // 0x1405d23c7: mov rdi, r9
    rdi = v2934;

    // 0x1405d23ca: xor rdi, rdx
    rdi = t37;

    // 0x1405d23cd: imul rdi, rdx
    rdi = t38;

    // 0x1405d23d1: mov rcx, rdi
    rcx = v3196;

    // 0x1405d23d4: shr rcx, 0x3c
    rcx = t39;

    // 0x1405d23d8: mov rax, rdi
    rax = v3196;

    // 0x1405d23db: shr rax, 0x20
    rax = t40;

    // 0x1405d23df: shr rax, cl
    rax = t41;

    // 0x1405d23e2: xor rax, rdi
    rax = t42;

    // 0x1405d23e5: imul rax, rdx
    rax = t43;

    // 0x1405d23e9: xor rax, r8
    rax = t44;

    // 0x1405d23ec: mov r11, r8
    r11 = v3183;

    // 0x1405d23f9: mov rdi, r9
    rdi = v2934;

    // 0x1405d2403: xor rdi, rdx
    rdi = t45;

    // 0x1405d2406: imul rdi, rdx
    rdi = t46;

    // 0x1405d240a: mov rcx, rdi
    rcx = v3267;

    // 0x1405d240d: shr rcx, 0x3c
    rcx = t47;

    // 0x1405d2411: mov r8, rdi
    r8 = v3267;

    // 0x1405d2414: shr r8, 0x20
    r8 = t48;

    // 0x1405d2418: shr r8, cl
    r8 = t49;

    // 0x1405d2425: xor rcx, rax
    rcx = t50;

    // 0x1405d2428: xor r8, rdi
    r8 = t51;

    // 0x1405d242b: imul r8, rdx
    r8 = t52;

    // 0x1405d242f: xor r8, r11
    r8 = t53;

    // 0x1405d2440: xor rax, r8
    rax = t54;

    // 0x1405d2443: or rax, rcx
    rax = t55;

    // 0x1405d2450: mov rdi, r9
    rdi = v2934;

    // 0x1405d2453: xor rdi, rdx
    rdi = t56;

    // 0x1405d2456: imul rdi, rdx
    rdi = t57;

    // 0x1405d245a: mov rcx, rdi
    rcx = v3361;

    // 0x1405d245d: shr rcx, 0x3c
    rcx = t58;

    // 0x1405d2461: mov r8, rdi
    r8 = v3361;

    // 0x1405d2464: shr r8, 0x20
    r8 = t59;

    // 0x1405d2468: shr r8, cl
    r8 = t60;

    // 0x1405d246b: xor r8, rdi
    r8 = t61;

    // 0x1405d246e: imul r8, rdx
    r8 = t62;

    // 0x1405d2472: xor r8, r11
    r8 = t63;

    // 0x1405d247f: xor rcx, r8
    rcx = t64;

    // 0x1405d2487: mov rdi, rdx
    rdi = v3419;

    // 0x1405d2491: or rcx, rax
    rcx = t65;

    // 0x1405d249a: sete r14b
    r14 = t66;

    // 0x1405d249e: and r14d, esi
    r14 = t67;

    // 0x1405d24b2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405d24c1: mov r10, r15
    r10 = v2979;

    // 0x1405d2501: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1405d2509: mov rdx, r15
    rdx = v2979;

    // 0x1405d251f: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1405d2532: imul r8, r9
    r8 = t68;

    // 0x1405d253d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1405d2545: add rdx, r8
    rdx = t69;

    // 0x1405d254f: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1405d2554: mov r8, rdi
    r8 = v3426;

    // 0x1405d2557: imul r8, r9
    r8 = v3636;

    // 0x1405d256c: imul rdx, r9
    rdx = t70;

    // 0x1405d257e: mov rdi, r8
    rdi = v3640;

    // 0x1405d2581: imul rdi, r11
    rdi = t71;

    // 0x1405d2585: add rdx, rdi
    rdx = t72;

    // 0x1405d2588: imul rdx, r14
    rdx = t73;

    // 0x1405d2593: sub rdi, rdx
    rdi = t74;

    // 0x1405d25aa: imul rdx, r9
    rdx = t75;

    // 0x1405d25ae: add rdx, rdi
    rdx = t76;

    // 0x1405d25b1: add rdx, qword ptr [r12 + 0x150]
    rdx = t77;

    // 0x1405d25c0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3095;

    // 0x1405d25c7: sub rdx, r10
    rdx = t78;

    // 0x1405d25ca: mov r10, qword ptr [rbp - 0x10]
    r10 = v2825;

    // 0x1405d2637: sub rcx, rdx
    rcx = v3914;

    // 0x1405d264a: add rbx, rdx
    rbx = v3940;

    // 0x1405d2651: add rbx, rsi
    rbx = v3948;

    // 0x1405d2658: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1405d2665: mov rcx, rdx
    rcx = v3979;

    // 0x1405d266b: mov r8, rdx
    r8 = v3979;

    // 0x1405d266e: mov r13, rdx
    r13 = v3979;

    // 0x1405d267f: mov rsi, r15
    rsi = v4010;

    // 0x1405d2698: mov r11, rdx
    r11 = v4038;

    // 0x1405d269f: add r11, rax
    r11 = v4023;

    // 0x1405d26a2: mov r14, r11
    r14 = v4051;

    // 0x1405d26a5: add r11, rsi
    r11 = v4016;

    // 0x1405d26b5: mov r10, r11
    r10 = v4061;

    // 0x1405d26e8: mov rsi, r10
    rsi = v4080;

    // 0x1405d2707: mov rcx, rax
    rcx = v4146;

    // 0x1405d2730: mov rcx, r13
    rcx = v3994;

    // 0x1405d27a5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1405d27a9: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1405d27b3: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x1405d27be: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1405d27cc: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1405d27d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3095;

    // 0x1405d27e1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2997;

    // 0x1405d27e9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3774;

    // 0x1405d27f1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3789;

    // 0x1405d27f5: mov rcx, qword ptr [rcx + r10]
    rcx = v4549;

    // 0x1405d2800: seta cl
    rcx = t79;

    // 0x1405d2803: mov r15, qword ptr [rbp - 0x90]
    r15 = v3419;

    // 0x1405d280a: mov rdi, r15
    rdi = v4596;

    // 0x1405d280d: imul rdi, r8
    rdi = v4547;

    // 0x1405d281f: imul rsi, r8
    rsi = t80;

    // 0x1405d2831: imul rdi, r9
    rdi = t81;

    // 0x1405d2835: add rsi, rdi
    rsi = t82;

    // 0x1405d2838: mov r13, qword ptr [rbp - 0x70]
    r13 = v3451;

    // 0x1405d283c: imul rsi, r13
    rsi = t83;

    // 0x1405d2844: sub rdi, rsi
    rdi = t84;

    // 0x1405d285b: imul rsi, r8
    rsi = t85;

    // 0x1405d285f: add rsi, rdi
    rsi = t86;

    // 0x1405d2862: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3804;

    // 0x1405d2866: add rsi, qword ptr [rdi + r10]
    rsi = t87;

    // 0x1405d2871: or cl, r12b
    rcx = t79;

    // 0x1405d2874: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4269;

    // 0x1405d28ad: mov r14, rsi
    r14 = v4769;

    // 0x1405d28be: mov r11, qword ptr [rbp - 0x98]
    r11 = v2934;

    // 0x1405d28c5: imul rdx, r11
    rdx = t88;

    // 0x1405d28d3: mov r9, rdx
    r9 = v4818;

    // 0x1405d28d6: xor r9, rdi
    r9 = t89;

    // 0x1405d28d9: imul r9, rdi
    r9 = t90;

    // 0x1405d28dd: mov rcx, r9
    rcx = v4833;

    // 0x1405d28e0: shr rcx, 0x3c
    rcx = t91;

    // 0x1405d28e4: mov rsi, r9
    rsi = v4833;

    // 0x1405d28e7: shr rsi, 0x20
    rsi = t92;

    // 0x1405d28eb: shr rsi, cl
    rsi = t93;

    // 0x1405d28fb: xor rsi, r9
    rsi = t94;

    // 0x1405d28fe: imul rsi, rdi
    rsi = t95;

    // 0x1405d290c: mov rdi, rdx
    rdi = v4818;

    // 0x1405d290f: xor rdi, rax
    rdi = t96;

    // 0x1405d2912: imul rdi, rax
    rdi = t97;

    // 0x1405d2916: mov rcx, rdi
    rcx = v4894;

    // 0x1405d2919: shr rcx, 0x3c
    rcx = t98;

    // 0x1405d291d: mov r9, rdi
    r9 = v4894;

    // 0x1405d2920: shr r9, 0x20
    r9 = t99;

    // 0x1405d2924: shr r9, cl
    r9 = t100;

    // 0x1405d2927: xor r9, rdi
    r9 = t101;

    // 0x1405d292a: imul r9, rax
    r9 = t102;

    // 0x1405d292e: xor r9, rsi
    r9 = t103;

    // 0x1405d293b: mov rbx, rdx
    rbx = v4818;

    // 0x1405d293e: xor rbx, r10
    rbx = t104;

    // 0x1405d2941: imul rbx, r10
    rbx = t105;

    // 0x1405d2945: mov rcx, rbx
    rcx = v4952;

    // 0x1405d2948: shr rcx, 0x3c
    rcx = t106;

    // 0x1405d294c: mov rdi, rbx
    rdi = v4952;

    // 0x1405d294f: shr rdi, 0x20
    rdi = t107;

    // 0x1405d2953: shr rdi, cl
    rdi = t108;

    // 0x1405d2960: add rax, r9
    rax = t109;

    // 0x1405d2963: xor rdi, rbx
    rdi = t110;

    // 0x1405d2966: imul rdi, r10
    rdi = t111;

    // 0x1405d296a: xor rdi, rsi
    rdi = t112;

    // 0x1405d2977: mov r10, rdx
    r10 = v4818;

    // 0x1405d297a: xor r10, r9
    r10 = t113;

    // 0x1405d297d: imul r10, r9
    r10 = t114;

    // 0x1405d2981: mov rcx, r10
    rcx = v5020;

    // 0x1405d2984: shr rcx, 0x3c
    rcx = t115;

    // 0x1405d2988: mov rbx, r10
    rbx = v5020;

    // 0x1405d298b: shr rbx, 0x20
    rbx = t116;

    // 0x1405d298f: shr rbx, cl
    rbx = t117;

    // 0x1405d299c: xor rcx, rdi
    rcx = t118;

    // 0x1405d299f: xor rbx, r10
    rbx = t119;

    // 0x1405d29a2: imul rbx, r9
    rbx = t120;

    // 0x1405d29a6: xor rbx, rsi
    rbx = t121;

    // 0x1405d29b3: xor r9, rbx
    r9 = t122;

    // 0x1405d29bb: add r8, r14
    r8 = v4801;

    // 0x1405d29c0: or r9, rcx
    r9 = t123;

    // 0x1405d29c3: sete dil
    rdi = t124;

    // 0x1405d29d1: xor rdx, r9
    rdx = t125;

    // 0x1405d29d4: imul rdx, r9
    rdx = t126;

    // 0x1405d29d8: mov rcx, rdx
    rcx = v5122;

    // 0x1405d29db: shr rcx, 0x3c
    rcx = t127;

    // 0x1405d29df: mov r10, rdx
    r10 = v5122;

    // 0x1405d29e2: shr r10, 0x20
    r10 = t128;

    // 0x1405d29e6: shr r10, cl
    r10 = t129;

    // 0x1405d29f3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3960;

    // 0x1405d29fb: xor r10, rdx
    r10 = t130;

    // 0x1405d29fe: imul r10, r9
    r10 = t131;

    // 0x1405d2a02: xor r10, rsi
    r10 = t132;

    // 0x1405d2a15: sete r9b
    r9 = t133;

    // 0x1405d2a23: mov rsi, r11
    rsi = v4816;

    // 0x1405d2a26: xor rsi, rdx
    rsi = t134;

    // 0x1405d2a29: imul rsi, rdx
    rsi = t135;

    // 0x1405d2a2d: mov rcx, rsi
    rcx = v5214;

    // 0x1405d2a30: shr rcx, 0x3c
    rcx = t136;

    // 0x1405d2a34: mov r8, rsi
    r8 = v5214;

    // 0x1405d2a37: shr r8, 0x20
    r8 = t137;

    // 0x1405d2a3b: shr r8, cl
    r8 = t138;

    // 0x1405d2a3e: and r9d, edi
    r9 = t139;

    // 0x1405d2a41: imul r9, rax
    r9 = t140;

    // 0x1405d2a45: mov r10, r9
    r10 = v5251;

    // 0x1405d2a48: xor r8, rsi
    r8 = t141;

    // 0x1405d2a4b: imul r8, rdx
    r8 = t142;

    // 0x1405d2a4f: xor r8, qword ptr [rbp - 0x18]
    r8 = t143;

    // 0x1405d2a53: sub r8, r9
    r8 = t144;

    // 0x1405d2a60: add rax, r8
    rax = t145;

    // 0x1405d2a63: mov r12, rax
    r12 = v5285;

    // 0x1405d2a77: mov rax, qword ptr [rbp - 0x40]
    rax = v3585;

    // 0x1405d2a7b: mov rdi, rax
    rdi = v5308;

    // 0x1405d2a7e: xor rdi, rsi
    rdi = t146;

    // 0x1405d2a81: imul rdi, rsi
    rdi = t147;

    // 0x1405d2a85: mov rcx, rdi
    rcx = v5319;

    // 0x1405d2a88: shr rcx, 0x3c
    rcx = t148;

    // 0x1405d2a8c: mov rdx, rdi
    rdx = v5319;

    // 0x1405d2a8f: shr rdx, 0x20
    rdx = t149;

    // 0x1405d2a93: shr rdx, cl
    rdx = t150;

    // 0x1405d2aa0: mov r9, rax
    r9 = v5308;

    // 0x1405d2aa3: mov r11, rax
    r11 = v5308;

    // 0x1405d2aa6: xor r9, r8
    r9 = t151;

    // 0x1405d2aa9: imul r9, r8
    r9 = t152;

    // 0x1405d2aad: mov rcx, r9
    rcx = v5361;

    // 0x1405d2ab0: shr rcx, 0x3c
    rcx = t153;

    // 0x1405d2ab4: mov rax, r9
    rax = v5361;

    // 0x1405d2ab7: shr rax, 0x20
    rax = t154;

    // 0x1405d2abb: shr rax, cl
    rax = t155;

    // 0x1405d2abe: xor rdx, rdi
    rdx = t156;

    // 0x1405d2ac1: imul rdx, rsi
    rdx = t157;

    // 0x1405d2ac5: xor rax, r9
    rax = t158;

    // 0x1405d2ac8: imul rax, r8
    rax = t159;

    // 0x1405d2acc: xor rdx, rax
    rdx = t160;

    // 0x1405d2ad9: xor rsi, rdx
    rsi = t161;

    // 0x1405d2ae6: mov rdi, r11
    rdi = v5352;

    // 0x1405d2ae9: xor rdi, rdx
    rdi = t162;

    // 0x1405d2aec: imul rdi, rdx
    rdi = t163;

    // 0x1405d2af0: mov rcx, rdi
    rcx = v5439;

    // 0x1405d2af3: shr rcx, 0x3c
    rcx = t164;

    // 0x1405d2af7: mov r8, rdi
    r8 = v5439;

    // 0x1405d2afa: shr r8, 0x20
    r8 = t165;

    // 0x1405d2afe: shr r8, cl
    r8 = t166;

    // 0x1405d2b01: xor r8, rdi
    r8 = t167;

    // 0x1405d2b04: imul r8, rdx
    r8 = t168;

    // 0x1405d2b08: xor r8, rax
    r8 = t169;

    // 0x1405d2b15: xor rdx, r8
    rdx = t170;

    // 0x1405d2b22: mov r8, r11
    r8 = v5352;

    // 0x1405d2b25: xor r8, rdi
    r8 = t171;

    // 0x1405d2b28: imul r8, rdi
    r8 = t172;

    // 0x1405d2b2c: mov rcx, r8
    rcx = v5506;

    // 0x1405d2b2f: shr rcx, 0x3c
    rcx = t173;

    // 0x1405d2b33: mov r9, r8
    r9 = v5506;

    // 0x1405d2b36: shr r9, 0x20
    r9 = t174;

    // 0x1405d2b3a: shr r9, cl
    r9 = t175;

    // 0x1405d2b3d: or rdx, rsi
    rdx = t176;

    // 0x1405d2b40: xor r9, r8
    r9 = t177;

    // 0x1405d2b43: imul r9, rdi
    r9 = t178;

    // 0x1405d2b47: xor r9, rax
    r9 = t179;

    // 0x1405d2b54: xor rcx, r9
    rcx = t180;

    // 0x1405d2b57: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x1405d2b71: sub r9, r10
    r9 = t181;

    // 0x1405d2b74: add r9, 0x7c279
    r9 = t182;

    // 0x1405d2b7b: imul r9, r15
    r9 = v5605;

    // 0x1405d2b7f: mov rdi, r12
    rdi = v5293;

    // 0x1405d2b82: sub rdi, r9
    rdi = t183;

    // 0x1405d2b85: imul rdi, r13
    rdi = t184;

    // 0x1405d2b92: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3836;

    // 0x1405d2b99: lea r12, [r10 + r9]
    r12 = t185;

    // 0x1405d2b9d: add r12, rdi
    r12 = t186;

    // 0x1405d2baa: sub r15, r12
    r15 = t187;

    // 0x1405d2bba: or rcx, rdx
    rcx = t188;

    // 0x1405d2bbd: sete bl
    rbx = t189;

    // 0x1405d2bd0: mov r10, r11
    r10 = v5352;

    // 0x1405d2bd3: xor r10, rdx
    r10 = t190;

    // 0x1405d2bd6: imul r10, rdx
    r10 = t191;

    // 0x1405d2bda: mov rcx, r10
    rcx = v5735;

    // 0x1405d2bdd: shr rcx, 0x3c
    rcx = t192;

    // 0x1405d2be1: mov rdi, r10
    rdi = v5735;

    // 0x1405d2be4: shr rdi, 0x20
    rdi = t193;

    // 0x1405d2be8: shr rdi, cl
    rdi = t194;

    // 0x1405d2beb: xor rdi, r10
    rdi = t195;

    // 0x1405d2bee: imul rdi, rdx
    rdi = t196;

    // 0x1405d2bf2: xor rdi, rax
    rdi = t197;

    // 0x1405d2bfc: mov rax, rdi
    rax = v5775;

    // 0x1405d2bff: sub rax, r12
    rax = t198;

    // 0x1405d2c02: sub rax, r15
    rax = v5795;

    // 0x1405d2c0f: add r11, rax
    r11 = t199;

    // 0x1405d2c1c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4287;

    // 0x1405d2c23: mov r13, rdi
    r13 = v5823;

    // 0x1405d2c26: xor r13, r14
    r13 = v5821;

    // 0x1405d2c2d: mov rcx, r13
    rcx = v5834;

    // 0x1405d2c34: mov r10, r13
    r10 = v5834;

    // 0x1405d2c3b: shr r10, cl
    r10 = v5849;

    // 0x1405d2c4d: add rcx, r12
    rcx = v5655;

    // 0x1405d2c5a: sub r8, rcx
    r8 = t200;

    // 0x1405d2c6e: mov r14, rdi
    r14 = v5823;

    // 0x1405d2c71: xor r14, r13
    r14 = v5909;

    // 0x1405d2c78: mov rcx, r14
    rcx = v5920;

    // 0x1405d2c7f: mov rdx, r14
    rdx = v5920;

    // 0x1405d2caa: mov rax, rdi
    rax = v5823;

    // 0x1405d2cad: xor rax, r10
    rax = v5976;

    // 0x1405d2cb4: mov rcx, rax
    rcx = v5987;

    // 0x1405d2cbb: mov r14, rax
    r14 = v5987;

    // 0x1405d2cdc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2825;

    // 0x1405d2ce2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

    // 0x1405d2d07: mov r10, rdi
    r10 = v5823;

    // 0x1405d2d0a: xor r10, rax
    r10 = v6089;

    // 0x1405d2d11: mov rcx, r10
    rcx = v6100;

    // 0x1405d2d18: mov r14, r10
    r14 = v6100;

    // 0x1405d2d3e: mov r10, rcx
    r10 = v6164;

    // 0x1405d2d4b: xor rdi, rsi
    rdi = v6168;

    // 0x1405d2d52: mov rcx, rdi
    rcx = v6177;

    // 0x1405d2d59: mov r14, rdi
    r14 = v6177;

    // 0x1405d2d74: sub r14, r12
    r14 = t201;

    // 0x1405d2d77: sub r14, r15
    r14 = v6233;

    // 0x1405d2d7a: sub r14, r11
    r14 = v6241;

    // 0x1405d2d7d: sub r14, r8
    r14 = v6249;

    // 0x1405d2d8a: add rax, r14
    rax = t202;

    // 0x1405d2d8d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4508;

    // 0x1405d2d94: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5255;

    // 0x1405d2d98: add rcx, rdx
    rcx = t203;

    // 0x1405d2da2: add r9, rcx
    r9 = t204;

    // 0x1405d2da5: add r9, qword ptr [rbp - 0xc0]
    r9 = t205;

    // 0x1405d2dac: add r9, qword ptr [rbp - 0xb8]
    r9 = v6306;

    // 0x1405d2db3: add r9, r8
    r9 = v6314;

    // 0x1405d2dc0: add rcx, r9
    rcx = t206;

    // 0x1405d2dc7: mov r14, r10
    r14 = v6208;

    // 0x1405d2dca: add rcx, rax
    rcx = v6332;

    // 0x1405d2dd1: mov r15, qword ptr [rbp - 0x70]
    r15 = v3451;

    // 0x1405d2dd5: mov rdx, r15
    rdx = v6365;

    // 0x1405d2dd8: mov r8, qword ptr [rbp - 0x90]
    r8 = v3419;

    // 0x1405d2ddf: or rdx, r8
    rdx = t207;

    // 0x1405d2de2: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t208;

    // 0x1405d2df4: mov r11, qword ptr [rbp - 0x40]
    r11 = v3585;

    // 0x1405d2df8: imul rax, r11
    rax = t209;

    // 0x1405d2dfc: mov r10, rbx
    r10 = v6047;

    // 0x1405d2e08: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4581;

    // 0x1405d2e0f: mov rsi, r9
    rsi = v6409;

    // 0x1405d2e12: shr rsi, cl
    rsi = t210;

    // 0x1405d2e22: imul rdi, r11
    rdi = t211;

    // 0x1405d2e26: add rsi, qword ptr [rbp - 0xf8]
    rsi = t212;

    // 0x1405d2e2d: add rax, rdx
    rax = t213;

    // 0x1405d2e30: sub rdi, rdx
    rdi = t214;

    // 0x1405d2e33: sub rsi, rdx
    rsi = t215;

    // 0x1405d2e36: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5673;

    // 0x1405d2e3a: or rdx, qword ptr [rbp - 0x58]
    rdx = v5706;

    // 0x1405d2e3e: mov rcx, rdi
    rcx = v6449;

    // 0x1405d2e45: mov rbx, rdx
    rbx = v6467;

    // 0x1405d2e48: add rax, rcx
    rax = v6441;

    // 0x1405d2e4b: sub rsi, rcx
    rsi = v6457;

    // 0x1405d2e4e: sub rdi, rcx
    rdi = v6449;

    // 0x1405d2e51: mov r11, qword ptr [rbp - 0x30]
    r11 = v6056;

    // 0x1405d2e59: add rax, rsi
    rax = v6482;

    // 0x1405d2e5c: sub rdi, rsi
    rdi = v6498;

    // 0x1405d2e63: add rdi, rax
    rdi = v6512;

    // 0x1405d2e77: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3636;

    // 0x1405d2e7b: imul rax, rcx
    rax = t216;

    // 0x1405d2e7f: mov rdx, rax
    rdx = v6562;

    // 0x1405d2e82: mov rax, qword ptr [rbp - 0x100]
    rax = v3640;

    // 0x1405d2e93: imul rax, rsi
    rax = t217;

    // 0x1405d2e97: add rax, rdx
    rax = t218;

    // 0x1405d2e9a: add rax, qword ptr [rbp - 0x108]
    rax = t219;

    // 0x1405d2ea1: mov rdx, rax
    rdx = v6584;

    // 0x1405d2ea4: imul rcx, rsi
    rcx = t220;

    // 0x1405d2ea8: add rcx, qword ptr [rbp - 0x110]
    rcx = t221;

    // 0x1405d2eaf: mov rax, rcx
    rax = v6598;

    // 0x1405d2eba: add rdx, rax
    rdx = v6592;

    // 0x1405d2ebd: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3743;

    // 0x1405d2ec4: sub rsi, rax
    rsi = v6631;

    // 0x1405d2ec7: sub rcx, rax
    rcx = v6598;

    // 0x1405d2ece: add rdx, rsi
    rdx = v6623;

    // 0x1405d2ed1: sub rcx, rsi
    rcx = v6641;

    // 0x1405d2edc: add rcx, rdx
    rcx = v6653;

    // 0x1405d2efa: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2934;

    // 0x1405d2f01: imul rdx, rcx
    rdx = t222;

    // 0x1405d2f05: sub rcx, rax
    rcx = t223;

    // 0x1405d2f12: add rcx, rsi
    rcx = t224;

    // 0x1405d2f15: mov rdi, r8
    rdi = v6369;

    // 0x1405d2f18: imul rdi, rcx
    rdi = v6730;

    // 0x1405d2f1c: sub rdx, rdi
    rdx = t225;

    // 0x1405d2f1f: sub rdx, rax
    rdx = t226;

    // 0x1405d2f22: add rdx, rsi
    rdx = t227;

    // 0x1405d2f25: imul rdx, r15
    rdx = t228;

    // 0x1405d2f29: mov rsi, r11
    rsi = v6506;

    // 0x1405d2f2c: or rsi, r14
    rsi = v6344;

    // 0x1405d2f2f: or rsi, rbx
    rsi = v6480;

    // 0x1405d2f32: sub rcx, rdi
    rcx = t229;

    // 0x1405d2f35: sub rcx, rdx
    rcx = t230;

    // 0x1405d2f3c: add rdi, rax
    rdi = t231;

    // 0x1405d2f3f: add rdi, rdx
    rdi = t232;

    // 0x1405d2f4c: add rax, rdi
    rax = t233;

    // 0x1405d2f4f: add rax, rcx
    rax = v6826;

    // 0x1405d2f52: mov r13, r9
    r13 = v6409;

    // 0x1405d2f55: mov edx, r13d
    rdx = t234;

    // 0x1405d2f58: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4521;

    // 0x1405d2f5f: or edx, r10d
    rdx = t235;

    // 0x1405d2f62: lea ecx, [r9 + r10]
    rcx = t236;

    // 0x1405d2f66: mov r11d, ecx
    r11 = t236;

    // 0x1405d2f69: sub ecx, edx
    rcx = t237;

    // 0x1405d2f6b: mov esi, r13d
    rsi = t238;

    // 0x1405d2f73: and esi, edx
    rsi = t239;

    // 0x1405d2f75: and r11d, edx
    r11 = t240;

    // 0x1405d2f78: and ecx, edx
    rcx = t241;

    // 0x1405d2f80: mov rdi, r10
    rdi = v6847;

    // 0x1405d2f83: shr rdi, 0x17
    rdi = t242;

    // 0x1405d2f87: mov rdx, r9
    rdx = v6409;

    // 0x1405d2f8a: shr rdx, 0x17
    rdx = t243;

    // 0x1405d2f8e: mov r9d, edx
    r9 = t244;

    // 0x1405d2f91: and r9d, r12d
    r9 = t245;

    // 0x1405d2f94: lea r14d, [rdx + rdi]
    r14 = t246;

    // 0x1405d2f98: or edx, edi
    rdx = t247;

    // 0x1405d2fa0: seta r8b
    r8 = t248;

    // 0x1405d2fa9: seta sil
    rsi = t249;

    // 0x1405d2fad: add r14d, r8d
    r14 = t250;

    // 0x1405d2fb0: mov r15d, r14d
    r15 = t250;

    // 0x1405d2fb3: and r15d, r12d
    r15 = t251;

    // 0x1405d2fb6: sub r14d, edx
    r14 = t252;

    // 0x1405d2fb9: sub r14d, esi
    r14 = t253;

    // 0x1405d2fbc: and r12d, r14d
    r12 = t254;

    // 0x1405d2fbf: shl r14, 0x17
    r14 = t255;

    // 0x1405d2fc3: or rcx, r14
    rcx = t256;

    // 0x1405d2fc6: shr r13, 0x2e
    r13 = t257;

    // 0x1405d2fca: shr r10, 0x2e
    r10 = t258;

    // 0x1405d2fce: mov r14d, r13d
    r14 = t259;

    // 0x1405d2fd1: or r14d, r10d
    r14 = t260;

    // 0x1405d2fda: seta r11b
    r11 = t261;

    // 0x1405d2fde: add edi, r8d
    rdi = t262;

    // 0x1405d2fea: sete r9b
    r9 = t263;

    // 0x1405d2fee: and r9d, r8d
    r9 = t264;

    // 0x1405d2ff1: or r9d, r11d
    r9 = t265;

    // 0x1405d2ff9: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1405d2ffd: mov r8, qword ptr [rbp - 0x10]
    r8 = v6346;

    // 0x1405d3005: mov r8, qword ptr [rbp - 0x40]
    r8 = v6532;

    // 0x1405d300e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6684;

    // 0x1405d3017: seta dil
    rdi = t266;

    // 0x1405d3023: add edx, esi
    rdx = t267;

    // 0x1405d3025: neg edx
    rdx = t268;

    // 0x1405d302f: sete al
    rax = t269;

    // 0x1405d3032: and eax, esi
    rax = t270;

    // 0x1405d3034: or eax, edi
    rax = t271;

    // 0x1405d3036: add eax, r14d
    rax = t272;

    // 0x1405d3039: mov rdx, r13
    rdx = v7035;

    // 0x1405d303c: add edx, r10d
    rdx = t273;

    // 0x1405d303f: add edx, r9d
    rdx = t274;

    // 0x1405d3042: sub edx, eax
    rdx = t275;

    // 0x1405d304e: and rcx, rax
    rcx = t276;

    // 0x1405d3051: shl rdx, 0x2e
    rdx = t277;

    // 0x1405d3055: or rcx, rdx
    rcx = t278;

    // 0x1405d3063: or r15, qword ptr [rbp - 0x138]
    r15 = v3877;

    // 0x1405d3073: or rdx, qword ptr [rbp - 0x38]
    rdx = v7325;

    // 0x1405d3077: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4534;

    // 0x1405d307e: sub rsi, rcx
    rsi = t279;

    // 0x1405d3081: imul rsi, rdx
    rsi = v7341;

    // 0x1405d3085: add rsi, rcx
    rsi = t280;

    // 0x1405d309d: mov r10, qword ptr [rbp - 0x28]
    r10 = v4547;

    // 0x1405d30a1: imul rax, r10
    rax = t281;

    // 0x1405d30b3: imul r10, rcx
    r10 = t282;

    // 0x1405d30b7: add r10, qword ptr [rbp - 0x120]
    r10 = t283;

    // 0x1405d30be: mov rdi, r10
    rdi = v7404;

    // 0x1405d30c5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3451;

    // 0x1405d30c9: or r15, rcx
    r15 = v7425;

    // 0x1405d30cc: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5285;

    // 0x1405d30d3: imul r12, rcx
    r12 = t284;

    // 0x1405d30e5: sub rdx, qword ptr [rbp - 0x48]
    rdx = t285;

    // 0x1405d30e9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4508;

    // 0x1405d30f0: sub rdx, r12
    rdx = t286;

    // 0x1405d30f3: sub rdx, r13
    rdx = t287;

    // 0x1405d3100: add rbx, rdx
    rbx = t288;

    // 0x1405d3103: mov r8, qword ptr [rbp - 0x18]
    r8 = v6480;

    // 0x1405d3119: imul rsi, r15
    rsi = t289;

    // 0x1405d3127: add r10, rsi
    r10 = t290;

    // 0x1405d312e: or r8, r15
    r8 = v7427;

    // 0x1405d3131: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4287;

    // 0x1405d3138: mov r9, qword ptr [rbp - 0x80]
    r9 = v4769;

    // 0x1405d313f: imul r8, r14
    r8 = t291;

    // 0x1405d3143: mov r11, qword ptr [rbp - 0x88]
    r11 = v3095;

    // 0x1405d314a: sub r11, r9
    r11 = t292;

    // 0x1405d314d: add r9, r8
    r9 = t293;

    // 0x1405d3150: sub r11, r8
    r11 = t294;

    // 0x1405d3153: sub r14, r8
    r14 = t295;

    // 0x1405d3156: mov rax, qword ptr [rbp - 0x30]
    rax = v6056;

    // 0x1405d315e: add r9, r11
    r9 = v7548;

    // 0x1405d3161: sub r14, r11
    r14 = v7564;

    // 0x1405d3164: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6344;

    // 0x1405d316c: add r14, r9
    r14 = v7578;

    // 0x1405d316f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1405d317a: mov r9, qword ptr [rbp - 0x68]
    r9 = v4600;

    // 0x1405d3188: imul r9, r8
    r9 = t296;

    // 0x1405d318c: add r9, qword ptr [rbp - 0x20]
    r9 = t297;

    // 0x1405d3190: add r9, qword ptr [rbp - 0x60]
    r9 = t298;

    // 0x1405d3194: add r9, rdi
    r9 = v7637;

    // 0x1405d3197: mov r11, qword ptr [rbp - 0x130]
    r11 = v4705;

    // 0x1405d319e: sub r11, rdi
    r11 = v7653;

    // 0x1405d31a1: mov r8, qword ptr [rbp - 0x28]
    r8 = v7404;

    // 0x1405d31a5: sub r8, rdi
    r8 = v7663;

    // 0x1405d31ac: mov r14, rax
    r14 = v7572;

    // 0x1405d31af: add r9, r11
    r9 = v7645;

    // 0x1405d31b2: sub r8, r11
    r8 = v7665;

    // 0x1405d31b9: mov r11, rcx
    r11 = v7594;

    // 0x1405d31bc: add r8, r9
    r8 = v7679;

    // 0x1405d31c6: add r12, qword ptr [rbp - 0xc8]
    r12 = t299;

    // 0x1405d31d7: add rdi, r12
    rdi = t300;

    // 0x1405d31da: add rdi, rbx
    rdi = v7730;

    // 0x1405d31ee: add rcx, qword ptr [rbp - 0xe0]
    rcx = t301;

    // 0x1405d31fa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3478;

    // 0x1405d3211: add rdi, rcx
    rdi = v7783;

    // 0x1405d3225: imul rdi, r15
    rdi = t302;

    // 0x1405d3229: sub rsi, r10
    rsi = v7497;

    // 0x1405d3236: add rax, rsi
    rax = t303;

    // 0x1405d323d: sub rsi, rax
    rsi = v7816;

    // 0x1405d324a: add rcx, rsi
    rcx = t304;

    // 0x1405d3251: mov rsi, rdi
    rsi = v7812;

    // 0x1405d3254: add rsi, r8
    rsi = t305;

    // 0x1405d3257: add rsi, r10
    rsi = v7862;

    // 0x1405d325a: add rsi, rax
    rsi = v7870;

    // 0x1405d325d: add rsi, rcx
    rsi = v7878;

    // 0x1405d326a: add rax, rsi
    rax = t306;

    // 0x1405d326d: add rax, qword ptr [rbp - 0x10]
    rax = t307;

    // 0x1405d3271: mov r12, rdx
    r12 = v7608;

    // 0x1405d327b: pop rbp
    rbp = v2057;

    // 0x140498346: mov rsp, r12
    rsp = v7912;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7148;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7161;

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
    rsi = v6834;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7353;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7600;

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
    rdx = v7701;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140498356: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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

    // 0x14044389c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14148b80f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14148b820: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405d229c: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405d22b9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x74df2bc0d7c6f447;

    // 0x1405d22bc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1405d22cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x74df2bc0d7c6f448;

    // 0x1405d22d5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2825;

    // 0x1405d22e6: mov edx, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x1405d22e8: and edx, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x1405d22ea: lea r11d, [rcx + 0xf8]
    *(bytes<0>*)<sym> = t394;

    // 0x1405d22f1: and r11d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1405d22fe: mov ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1405d2300: and ecx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x1405d2302: cmp r11d, edx
    *(bytes<0>*)<sym> = t398;

    // 0x1405d2305: mov esi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1405d2307: adc esi, 0
    *(bytes<0>*)<sym> = t399;

    // 0x1405d230c: and edi, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x1405d231f: cmp edi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x1405d2321: mov edi, esi
    *(bytes<0>*)<sym> = t402;

    // 0x1405d2323: adc edi, 0
    *(bytes<0>*)<sym> = t403;

    // 0x1405d2348: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2997;

    // 0x1405d234c: lea edi, [r9 + 0xf0]
    *(bytes<0>*)<sym> = t404;

    // 0x1405d2353: and edi, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1405d2355: cmp edi, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1405d2357: adc eax, 0
    *(bytes<0>*)<sym> = t407;

    // 0x1405d2363: and edx, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1405d2365: cmp edx, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1405d2367: adc esi, 0
    *(bytes<0>*)<sym> = t410;

    // 0x1405d2374: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v3095;

    // 0x1405d2387: cmp r13, rax
    *(bytes<0>*)<sym> = 0x196866436476ff7c;

    // 0x1405d23fc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v2934;

    // 0x1405d2432: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x1405d248a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3419;

    // 0x1405d249e: and r14d, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1405d24a1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t433;
    *(uint8_t*)0x7fff001fedc6 = t434;
    *(uint8_t*)0x7fff001fedc5 = t435;
    *(uint8_t*)0x7fff001fedc4 = t436;
    *(uint8_t*)0x7fff001fedc3 = t437;
    *(uint8_t*)0x7fff001fedc2 = t438;
    *(uint8_t*)0x7fff001fedc1 = t439;
    *(uint64_t*)0x7fff001fedc0 = v3451;

    // 0x1405d24ba: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3478;

    // 0x1405d2524: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v3585;

    // 0x1405d2536: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t447;
    *(uint8_t*)0x7fff001fed3e = t448;
    *(uint8_t*)0x7fff001fed3d = t449;
    *(uint8_t*)0x7fff001fed3c = t450;
    *(uint8_t*)0x7fff001fed3b = t451;
    *(uint8_t*)0x7fff001fed3a = t452;
    *(uint8_t*)0x7fff001fed39 = t453;
    *(uint64_t*)0x7fff001fed38 = v3600;

    // 0x1405d2548: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v3617;

    // 0x1405d255b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t461;
    *(uint8_t*)0x7fff001fed36 = t462;
    *(uint8_t*)0x7fff001fed35 = t463;
    *(uint8_t*)0x7fff001fed34 = t464;
    *(uint8_t*)0x7fff001fed33 = t465;
    *(uint8_t*)0x7fff001fed32 = t466;
    *(uint8_t*)0x7fff001fed31 = t467;
    *(uint64_t*)0x7fff001fed30 = v3640;

    // 0x1405d2570: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t468;
    *(uint8_t*)0x7fff001fee16 = t469;
    *(uint8_t*)0x7fff001fee15 = t470;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint8_t*)0x7fff001fee13 = t472;
    *(uint8_t*)0x7fff001fee12 = t473;
    *(uint8_t*)0x7fff001fee11 = t474;
    *(uint64_t*)0x7fff001fee10 = v3636;

    // 0x1405d258c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t475;
    *(uint8_t*)0x7fff001fed2e = t476;
    *(uint8_t*)0x7fff001fed2d = t477;
    *(uint8_t*)0x7fff001fed2c = t478;
    *(uint8_t*)0x7fff001fed2b = t479;
    *(uint8_t*)0x7fff001fed2a = t480;
    *(uint8_t*)0x7fff001fed29 = t481;
    *(uint64_t*)0x7fff001fed28 = v3688;

    // 0x1405d2596: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t482;
    *(uint8_t*)0x7fff001fed26 = t483;
    *(uint8_t*)0x7fff001fed25 = t484;
    *(uint8_t*)0x7fff001fed24 = t485;
    *(uint8_t*)0x7fff001fed23 = t486;
    *(uint8_t*)0x7fff001fed22 = t487;
    *(uint8_t*)0x7fff001fed21 = t488;
    *(uint64_t*)0x7fff001fed20 = v3703;

    // 0x1405d25b9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v3743;

    // 0x1405d25d2: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x1405d25da: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3789;

    // 0x1405d25e2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3804;

    // 0x1405d25f2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd20423314ddc42b8;

    // 0x1405d25f9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3836;

    // 0x1405d2609: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x196866436476ff7b;

    // 0x1405d260c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x5d;
    *(uint8_t*)0x7fff001fede6 = 0x48;
    *(uint8_t*)0x7fff001fede5 = 0xa4;
    *(uint8_t*)0x7fff001fede4 = 0x2e;
    *(uint8_t*)0x7fff001fede3 = 0xa7;
    *(uint8_t*)0x7fff001fede2 = 0xcd;
    *(uint8_t*)0x7fff001fede1 = 0x2f;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1405d2614: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3877;

    // 0x1405d2654: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3960;

    // 0x1405d268d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4023;

    // 0x1405d26bb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1405d26fc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2705: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d272c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4269;

    // 0x1405d273b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4287;

    // 0x1405d2764: cmp qword ptr [rbp - 0x28], r14
    *(bytes<0>*)<sym> = v4023;

    // 0x1405d2770: cmp r14, r10
    *(bytes<0>*)<sym> = v4071;

    // 0x1405d2778: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2788: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d2795: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d27a2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d27ac: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xbf;
    *(uint8_t*)0x7fff001fed8e = 0x2c;
    *(uint8_t*)0x7fff001fed8d = 0x67;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0xa7;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0xdf;
    *(uint64_t*)0x7fff001fed88 = v4508;

    // 0x1405d27b7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v4521;

    // 0x1405d27c5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t503;
    *(uint8_t*)0x7fff001fed0e = t504;
    *(uint8_t*)0x7fff001fed0d = t505;
    *(uint8_t*)0x7fff001fed0c = t506;
    *(uint8_t*)0x7fff001fed0b = t507;
    *(uint8_t*)0x7fff001fed0a = t508;
    *(uint8_t*)0x7fff001fed09 = t509;
    *(uint64_t*)0x7fff001fed08 = v4534;

    // 0x1405d27e5: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x7fff001fecf7 = t510;
    *(uint8_t*)0x7fff001fecf6 = t511;
    *(uint8_t*)0x7fff001fecf5 = t512;
    *(uint8_t*)0x7fff001fecf4 = t513;
    *(uint8_t*)0x7fff001fecf3 = t514;
    *(uint8_t*)0x7fff001fecf2 = t515;
    *(uint8_t*)0x7fff001fecf1 = t516;
    *(uint64_t*)0x7fff001fecf0 = v4549;

    // 0x1405d27ed: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x7fff001fecf7 = t510;
    *(uint8_t*)0x7fff001fecf6 = t511;
    *(uint8_t*)0x7fff001fecf5 = t512;
    *(uint8_t*)0x7fff001fecf4 = t513;
    *(uint8_t*)0x7fff001fecf3 = t514;
    *(uint8_t*)0x7fff001fecf2 = t515;
    *(uint8_t*)0x7fff001fecf1 = t516;
    *(uint64_t*)0x7fff001fecf0 = v4549;

    // 0x1405d27f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t517;
    *(uint8_t*)0x7fff001fed5e = t518;
    *(uint8_t*)0x7fff001fed5d = t519;
    *(uint8_t*)0x7fff001fed5c = t520;
    *(uint8_t*)0x7fff001fed5b = t521;
    *(uint8_t*)0x7fff001fed5a = t522;
    *(uint8_t*)0x7fff001fed59 = t523;
    *(uint64_t*)0x7fff001fed58 = v4581;

    // 0x1405d2811: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t524;
    *(uint8_t*)0x7fff001fedce = t525;
    *(uint8_t*)0x7fff001fedcd = t526;
    *(uint8_t*)0x7fff001fedcc = t527;
    *(uint8_t*)0x7fff001fedcb = t528;
    *(uint8_t*)0x7fff001fedca = t529;
    *(uint8_t*)0x7fff001fedc9 = t530;
    *(uint64_t*)0x7fff001fedc8 = v4600;

    // 0x1405d2823: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t531;
    *(uint8_t*)0x7fff001fee0e = t532;
    *(uint8_t*)0x7fff001fee0d = t533;
    *(uint8_t*)0x7fff001fee0c = t534;
    *(uint8_t*)0x7fff001fee0b = t535;
    *(uint8_t*)0x7fff001fee0a = t536;
    *(uint8_t*)0x7fff001fee09 = t537;
    *(uint64_t*)0x7fff001fee08 = v4547;

    // 0x1405d2840: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t542;
    *(uint8_t*)0x7fff001fedd2 = t543;
    *(uint8_t*)0x7fff001fedd1 = t544;
    *(uint64_t*)0x7fff001fedd0 = v4648;

    // 0x1405d2847: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t545;
    *(uint8_t*)0x7fff001fed16 = t546;
    *(uint8_t*)0x7fff001fed15 = t547;
    *(uint8_t*)0x7fff001fed14 = t548;
    *(uint8_t*)0x7fff001fed13 = t549;
    *(uint8_t*)0x7fff001fed12 = t550;
    *(uint8_t*)0x7fff001fed11 = t551;
    *(uint64_t*)0x7fff001fed10 = v4663;

    // 0x1405d286a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t552;
    *(uint8_t*)0x7fff001fed06 = t553;
    *(uint8_t*)0x7fff001fed05 = t554;
    *(uint8_t*)0x7fff001fed04 = t555;
    *(uint8_t*)0x7fff001fed03 = t556;
    *(uint8_t*)0x7fff001fed02 = t557;
    *(uint8_t*)0x7fff001fed01 = t558;
    *(uint64_t*)0x7fff001fed00 = v4705;

    // 0x1405d28b0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0x32;
    *(uint8_t*)0x7fff001fedb3 = 0x15;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xb5;
    *(uint64_t*)0x7fff001fedb0 = v4769;

    // 0x1405d29f7: mov qword ptr [rcx + rbx], r8
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v5089;

    // 0x1405d2a12: cmp r10, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x1405d2a3e: and r9d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1405d2a66: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t561;
    *(uint8_t*)0x7fff001fed66 = t562;
    *(uint8_t*)0x7fff001fed65 = t563;
    *(uint8_t*)0x7fff001fed64 = t564;
    *(uint8_t*)0x7fff001fed63 = t565;
    *(uint8_t*)0x7fff001fed62 = t566;
    *(uint8_t*)0x7fff001fed61 = t567;
    *(uint64_t*)0x7fff001fed60 = v5285;

    // 0x1405d2b60: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x40;

    // 0x1405d2b6d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v5255;

    // 0x1405d2b89: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t575;
    *(uint8_t*)0x7fff001fed76 = t576;
    *(uint8_t*)0x7fff001fed75 = t577;
    *(uint8_t*)0x7fff001fed74 = t578;
    *(uint8_t*)0x7fff001fed73 = t579;
    *(uint8_t*)0x7fff001fed72 = t580;
    *(uint8_t*)0x7fff001fed71 = t581;
    *(uint64_t*)0x7fff001fed70 = v5627;

    // 0x1405d2bb0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5673;

    // 0x1405d2bc2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5706;

    // 0x1405d2bf5: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t582;
    *(uint8_t*)0x7fff001fed56 = t583;
    *(uint8_t*)0x7fff001fed55 = t584;
    *(uint8_t*)0x7fff001fed54 = t585;
    *(uint8_t*)0x7fff001fed53 = t586;
    *(uint8_t*)0x7fff001fed52 = t587;
    *(uint8_t*)0x7fff001fed51 = t588;
    *(uint64_t*)0x7fff001fed50 = v5775;

    // 0x1405d2c46: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5867;

    // 0x1405d2ceb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6056;

    // 0x1405d2d38: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1f785bf7daf32047;

    // 0x1405d2d9b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t589;
    *(uint8_t*)0x7fff001fed6e = t590;
    *(uint8_t*)0x7fff001fed6d = t591;
    *(uint8_t*)0x7fff001fed6c = t592;
    *(uint8_t*)0x7fff001fed6b = t593;
    *(uint8_t*)0x7fff001fed6a = t594;
    *(uint8_t*)0x7fff001fed69 = t595;
    *(uint64_t*)0x7fff001fed68 = v6279;

    // 0x1405d2dcd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v6346;

    // 0x1405d2e66: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t603;
    *(uint8_t*)0x7fff001fedf6 = t604;
    *(uint8_t*)0x7fff001fedf5 = t605;
    *(uint8_t*)0x7fff001fedf4 = t606;
    *(uint8_t*)0x7fff001fedf3 = t607;
    *(uint8_t*)0x7fff001fedf2 = t608;
    *(uint8_t*)0x7fff001fedf1 = t609;
    *(uint64_t*)0x7fff001fedf0 = v6532;

    // 0x1405d2eb6: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6480;

    // 0x1405d2ed4: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6344;

    // 0x1405d2edf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t610;
    *(uint8_t*)0x7fff001fee16 = t611;
    *(uint8_t*)0x7fff001fee15 = t612;
    *(uint8_t*)0x7fff001fee14 = t613;
    *(uint8_t*)0x7fff001fee13 = t614;
    *(uint8_t*)0x7fff001fee12 = t615;
    *(uint8_t*)0x7fff001fee11 = t616;
    *(uint64_t*)0x7fff001fee10 = v6684;

    // 0x1405d2f55: mov edx, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x1405d2f5f: or edx, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x1405d2f62: lea ecx, [r9 + r10]
    *(bytes<0>*)<sym> = t619;

    // 0x1405d2f69: sub ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1405d2f6b: mov esi, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x1405d2f73: and esi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x1405d2f75: and r11d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1405d2f78: and ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1405d2f8e: mov r9d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1405d2f91: and r9d, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x1405d2f94: lea r14d, [rdx + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x1405d2f98: or edx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x1405d2f9d: cmp esi, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x1405d2fa6: cmp ecx, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x1405d2fad: add r14d, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1405d2fb3: and r15d, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1405d2fb6: sub r14d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x1405d2fb9: sub r14d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x1405d2fbc: and r12d, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x1405d2fce: mov r14d, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x1405d2fd1: or r14d, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1405d2fd7: cmp r9d, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x1405d2fde: add edi, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x1405d2fe4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t639;

    // 0x1405d2fee: and r9d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x1405d2ff1: or r9d, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x1405d2ff6: cmp r12d, r15d
    *(bytes<0>*)<sym> = t642;

    // 0x1405d3001: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t643;
    *(uint8_t*)0x7fff001fee46 = t644;
    *(uint8_t*)0x7fff001fee45 = t645;
    *(uint8_t*)0x7fff001fee44 = t646;
    *(uint8_t*)0x7fff001fee43 = t647;
    *(uint8_t*)0x7fff001fee42 = t648;
    *(uint8_t*)0x7fff001fee41 = t649;
    *(uint64_t*)0x7fff001fee40 = v7135;

    // 0x1405d3009: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t650;
    *(uint8_t*)0x7fff001fee4e = t651;
    *(uint8_t*)0x7fff001fee4d = t652;
    *(uint8_t*)0x7fff001fee4c = t653;
    *(uint8_t*)0x7fff001fee4b = t654;
    *(uint8_t*)0x7fff001fee4a = t655;
    *(uint8_t*)0x7fff001fee49 = t656;
    *(uint64_t*)0x7fff001fee48 = v7148;

    // 0x1405d3012: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t657;
    *(uint8_t*)0x7fff001fee76 = t658;
    *(uint8_t*)0x7fff001fee75 = t659;
    *(uint8_t*)0x7fff001fee74 = t660;
    *(uint8_t*)0x7fff001fee73 = t661;
    *(uint8_t*)0x7fff001fee72 = t662;
    *(uint8_t*)0x7fff001fee71 = t663;
    *(uint64_t*)0x7fff001fee70 = v7161;

    // 0x1405d301b: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t664;
    *(uint8_t*)0x7fff001feece = t665;
    *(uint8_t*)0x7fff001feecd = t666;
    *(uint8_t*)0x7fff001feecc = t667;
    *(uint8_t*)0x7fff001feecb = t668;
    *(uint8_t*)0x7fff001feeca = t669;
    *(uint8_t*)0x7fff001feec9 = t670;
    *(uint64_t*)0x7fff001feec8 = v6834;

    // 0x1405d3023: add edx, esi
    *(bytes<0>*)<sym> = t671;

    // 0x1405d3025: neg edx
    *(bytes<0>*)<sym> = t672;

    // 0x1405d3029: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t673;

    // 0x1405d3032: and eax, esi
    *(bytes<0>*)<sym> = t674;

    // 0x1405d3034: or eax, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1405d3036: add eax, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x1405d303c: add edx, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x1405d303f: add edx, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x1405d3042: sub edx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x1405d3088: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v7353;

    // 0x1405d30a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t687;
    *(uint8_t*)0x7fff001fee16 = t688;
    *(uint8_t*)0x7fff001fee15 = t689;
    *(uint8_t*)0x7fff001fee14 = t690;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v7383;

    // 0x1405d30c1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t694;
    *(uint8_t*)0x7fff001fee0e = t695;
    *(uint8_t*)0x7fff001fee0d = t696;
    *(uint8_t*)0x7fff001fee0c = t697;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v7404;

    // 0x1405d3173: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t701;
    *(uint8_t*)0x7fff001fef36 = t702;
    *(uint8_t*)0x7fff001fef35 = t703;
    *(uint8_t*)0x7fff001fef34 = t704;
    *(uint8_t*)0x7fff001fef33 = t705;
    *(uint8_t*)0x7fff001fef32 = t706;
    *(uint8_t*)0x7fff001fef31 = t707;
    *(uint64_t*)0x7fff001fef30 = v7600;

    // 0x1405d31bf: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t708;
    *(uint8_t*)0x7fff001fefb6 = t709;
    *(uint8_t*)0x7fff001fefb5 = t710;
    *(uint8_t*)0x7fff001fefb4 = t711;
    *(uint8_t*)0x7fff001fefb3 = t712;
    *(uint8_t*)0x7fff001fefb2 = t713;
    *(uint8_t*)0x7fff001fefb1 = t714;
    *(uint64_t*)0x7fff001fefb0 = v7701;

    // 0x1405d31dd: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t715;
    *(uint8_t*)0x7fff001fefde = t716;
    *(uint8_t*)0x7fff001fefdd = t717;
    *(uint8_t*)0x7fff001fefdc = t718;
    *(uint8_t*)0x7fff001fefdb = t719;
    *(uint8_t*)0x7fff001fefda = t720;
    *(uint8_t*)0x7fff001fefd9 = t721;
    *(uint64_t*)0x7fff001fefd8 = v7738;

    // 0x1405d3214: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xb0;
    *(uint64_t*)0x7fff001fefe0 = v7791;

    // 0x140498349: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x14049834e;

    // 0x140498356: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x14049835a;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t722;
    *(uint8_t*)0xd7ffbe321590b5d0 = t722;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t723;
    *(uint8_t*)0xd7ffbe321590b5d0 = t723;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t724;
    *(uint8_t*)0xd7ffbe321590b5d0 = t724;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t725;
    *(uint8_t*)0xd7ffbe321590b5d0 = t725;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t726;
    *(uint8_t*)0xd7ffbe321590b5d0 = t726;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t727;
    *(uint8_t*)0xd7ffbe321590b5d0 = t727;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t728;
    *(uint8_t*)0xd7ffbe321590b5d0 = t728;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t729;
    *(uint8_t*)0xd7ffbe321590b5d0 = t729;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t730;
    *(uint8_t*)0xd7ffbe321590b5d0 = t730;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t731;
    *(uint8_t*)0xd7ffbe321590b5d0 = t731;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t732;
    *(uint8_t*)0xd7ffbe321590b5d0 = t732;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t733;
    *(uint8_t*)0xd7ffbe321590b5d0 = t733;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t734;
    *(uint8_t*)0xd7ffbe321590b5d0 = t734;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t735;
    *(uint8_t*)0xd7ffbe321590b5d0 = t735;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t736;
    *(uint8_t*)0xd7ffbe321590b5d0 = t736;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t737;
    *(uint8_t*)0xd7ffbe321590b5d0 = t737;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t738;
    *(uint8_t*)0xd7ffbe321590b5d0 = t738;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t739;
    *(uint8_t*)0xd7ffbe321590b5d0 = t739;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t740;
    *(uint8_t*)0xd7ffbe321590b5d0 = t740;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t741;
    *(uint8_t*)0xd7ffbe321590b5d0 = t741;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t742;
    *(uint8_t*)0xd7ffbe321590b5d0 = t742;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t743;
    *(uint8_t*)0xd7ffbe321590b5d0 = t743;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t744;
    *(uint8_t*)0xd7ffbe321590b5d0 = t744;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t745;
    *(uint8_t*)0xd7ffbe321590b5d0 = t745;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t746;
    *(uint8_t*)0xd7ffbe321590b5d0 = t746;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t747;
    *(uint8_t*)0xd7ffbe321590b5d0 = t747;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t748;
    *(uint8_t*)0xd7ffbe321590b5d0 = t748;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t749;
    *(uint8_t*)0xd7ffbe321590b5d0 = t749;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t750;
    *(uint8_t*)0xd7ffbe321590b5d0 = t750;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t751;
    *(uint8_t*)0xd7ffbe321590b5d0 = t751;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t752;
    *(uint8_t*)0xd7ffbe321590b5d0 = t752;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t753;
    *(uint8_t*)0xd7ffbe321590b5d0 = t753;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t754;
    *(uint8_t*)0xd7ffbe321590b5d0 = t754;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t755;
    *(uint8_t*)0xd7ffbe321590b5d0 = t755;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t756;
    *(uint8_t*)0xd7ffbe321590b5d0 = t756;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t757;
    *(uint8_t*)0xd7ffbe321590b5d0 = t757;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t758;
    *(uint8_t*)0xd7ffbe321590b5d0 = t758;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t759;
    *(uint8_t*)0xd7ffbe321590b5d0 = t759;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t760;
    *(uint8_t*)0xd7ffbe321590b5d0 = t760;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t761;
    *(uint8_t*)0xd7ffbe321590b5d0 = t761;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t762;
    *(uint8_t*)0xd7ffbe321590b5d0 = t762;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t763;
    *(uint8_t*)0xd7ffbe321590b5d0 = t763;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t764;
    *(uint8_t*)0xd7ffbe321590b5d0 = t764;
```
