# Devirtualized pseudocode — chain driver_140442057

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140442057` |
| seed | `0x87c7c559f6d5beb1` |
| insns_emulated | `4000` |
| expected_insns | `1365` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cead` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 6848 |
| stmts after lifting | 3027 |
| constant-only writes before fold | 1655 |
| constant-only writes after fold  | 1655 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 946 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ceaf
```

## CSE common sub-expressions

```
    t1 = (v2992 ^ v2990)
    t2 = (v2996 * v2990)
    t3 = (v3007 >> 0x3c)
    t4 = (v3016 >> 0x20)
    t5 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
    t6 = (v3025 ^ v3003)
    t7 = (v3032 * v2990)
    t8 = (v3045 ^ v3043)
    t9 = (v3047 * v3043)
   t10 = (v3058 >> 0x3c)
   t11 = (v3067 >> 0x20)
   t12 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t13 = (v3076 ^ v3054)
   t14 = (v3083 * v3043)
   t15 = (v3039 ^ v3090)
   t16 = (v3114 ^ v3107)
   t17 = (v3140 ^ v3138)
   t18 = (v3155 * v3138)
   t19 = (v3166 >> 0x3c)
   t20 = (v3175 >> 0x20)
   t21 = (v3177 >> (zext<64>(extract<7:0>(v3168)) & 0x3f))
   t22 = (v3184 ^ v3162)
   t23 = (v3191 * v3138)
   t24 = (v3198 ^ v3090)
   t25 = (v3222 ^ v3202)
   t26 = (v3142 ^ v3246)
   t27 = (v3248 * v3246)
   t28 = (v3259 >> 0x3c)
   t29 = (v3268 >> 0x20)
   t30 = (v3270 >> (zext<64>(extract<7:0>(v3261)) & 0x3f))
   t31 = (v3277 ^ v3255)
   t32 = (v3284 * v3246)
   t33 = (v3299 ^ v3297)
   t34 = (v3303 * v3297)
   t35 = (v3314 >> 0x3c)
   t36 = (v3323 >> 0x20)
   t37 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t38 = (v3332 ^ v3310)
   t39 = (v3348 ^ v3346)
   t40 = (v3350 * v3346)
   t41 = (v3361 >> 0x3c)
   t42 = (v3370 >> 0x20)
   t43 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t44 = (v3339 * v3297)
   t45 = (v3379 ^ v3357)
   t46 = (v3390 * v3346)
   t47 = (v3291 ^ v3209)
   t48 = (v3397 ^ v3386)
   t49 = concat(0x0, ((v3437 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3437 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3476 == 1) ? 0x1 : 0x0))
   t52 = (v3508 ^ v3495)
   t53 = (v3510 * v3495)
   t54 = (v3521 >> 0x3c)
   t55 = (v3530 >> 0x20)
   t56 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t57 = (v3539 ^ v3517)
   t58 = (v3546 * v3495)
   t59 = (v3553 ^ v3386)
   t60 = (v3575 ^ v3568)
   t61 = concat(0x0, ((v3589 == 0) ? 0x1 : 0x0))
   t62 = (v3613 ^ v3611)
   t63 = (v3615 * v3611)
   t64 = (v3626 >> 0x3c)
   t65 = (v3635 >> 0x20)
   t66 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t67 = (v3644 ^ v3622)
   t68 = (v3651 * v3611)
   t69 = (v3658 ^ v3386)
   t70 = (v3669 ^ v3662)
   t71 = concat(0x0, ((v3683 == 0) ? 0x1 : 0x0))
   t72 = (v3709 ^ v3707)
   t73 = (v3711 * v3707)
   t74 = (v3722 >> 0x3c)
   t75 = (v3731 >> 0x20)
   t76 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t77 = (v3749 ^ v3747)
   t78 = (v3751 * v3747)
   t79 = (v3762 >> 0x3c)
   t80 = (v3771 >> 0x20)
   t81 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t82 = (v3740 ^ v3718)
   t83 = (v3787 * v3707)
   t84 = (v3780 ^ v3758)
   t85 = (v3798 * v3747)
   t86 = (v3805 ^ v3794)
   t87 = (v3816 ^ v3809)
   t88 = (v3838 ^ v3825)
   t89 = (v3840 * v3825)
   t90 = (v3851 >> 0x3c)
   t91 = (v3860 >> 0x20)
   t92 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t93 = (v3869 ^ v3847)
   t94 = (v3876 * v3825)
   t95 = (v3883 ^ v3794)
   t96 = (v3905 ^ v3887)
   t97 = (v3705 ^ v3914)
   t98 = (v3916 * v3914)
   t99 = (v3927 >> 0x3c)
  t100 = (v3936 >> 0x20)
  t101 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
  t102 = (v3907 | v3818)
  t103 = (v3945 ^ v3923)
  t104 = (v3959 * v3914)
  t105 = (v3966 ^ v3794)
  t106 = (v3977 ^ v3970)
  t107 = (v3979 | v3952)
  t108 = concat(0x0, ((v3998 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v4022)
  t110 = zext<?>(v4030)
  t111 = zext<?>(v4035)
  t112 = zext<?>(v4043)
  t113 = zext<?>(v4071)
  t114 = concat(0x0, ((v3229 == 0) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v3584), ((v3476 == 0) ? 0x1 : 0x0))
  t117 = concat(0x0, ((((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)) | ((v3476 == 0) ? 0x1 : 0x0)))
  t118 = zext<?>(v4104)
  t119 = zext<?>(v4107)
  t120 = zext<?>(v4136)
  t121 = zext<?>(v4146)
  t122 = (v4161 * v4154)
  t123 = (v4167 * v4154)
  t124 = (v4173 + v4169)
  t125 = ((v4196 + v4163) + zext<?>(v4177))
  t126 = (v4522 & v4520)
  t127 = (v4531 >> 0x26)
  t128 = (v4288 + v4540)
  t129 = (v4544 & v4520)
  t130 = zext<?>(v4561)
  t131 = zext<?>(v4564)
  t132 = (v4565 << 0x26)
  t133 = (v4546 - v4409)
  t134 = (v4580 + v4573)
  t135 = (v4678 & v4676)
  t136 = (v4542 & v4676)
  t137 = (v4694 >> 0x24)
  t138 = zext<?>(v4711)
  t139 = (v4712 << 0x24)
  t140 = (v4720 | v4687)
  t141 = (v4764 - v4727)
  t142 = (v4288 + 0x598)
  t143 = (v4789 & v4797)
  t144 = zext<?>(v4816)
  t145 = (v4817 << 0x26)
  t146 = (v4836 | v4799)
  t147 = (v4843 - v4727)
  t148 = (v5202 - v4774)
  t149 = (v6004 + v6006)
  t150 = (v6303 + v6312)
  t151 = (v6025 - v6314)
  t152 = (v6330 + v6322)
  t153 = (v6353 + v6314)
  t154 = (v6839 | v3116)
  t155 = concat(extract<63:8>(v6841), ((v6846 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, (0x1 & ((v6846 == 1) ? 0x1 : 0x0)))
  t157 = zext<?>(v6858)
  t158 = zext<?>(v6863)
  t159 = (v6873 ^ v6871)
  t160 = (v6875 * v6871)
  t161 = (v6886 >> 0x3c)
  t162 = (v6895 >> 0x20)
  t163 = (v6897 >> (zext<64>(extract<7:0>(v6888)) & 0x3f))
  t164 = (v6904 ^ v6882)
  t165 = (v6911 * v6871)
  t166 = (v6918 ^ v3090)
  t167 = (v6948 - v6940)
  t168 = (v6958 + v6950)
  t169 = (v6960 * v6864)
  t170 = (v6968 + v6940)
  t171 = (v7004 - v6983)
  t172 = (v7031 | v3584)
  t173 = concat(0x570c99833256f8, ((v7038 == 1) ? 0x1 : 0x0))
  t174 = (v7051 ^ v7049)
  t175 = (v7053 * v7049)
  t176 = (v7064 >> 0x3c)
  t177 = (v7073 >> 0x20)
  t178 = (v7075 >> (zext<64>(extract<7:0>(v7066)) & 0x3f))
  t179 = (v7082 ^ v7060)
  t180 = (v7100 * v7049)
  t181 = (v7107 ^ v3386)
  t182 = (v7129 - v6983)
  t183 = (v7147 + v7139)
  t184 = (v7177 ^ v7175)
  t185 = (v7179 * v7175)
  t186 = (v7190 >> 0x3c)
  t187 = (v7199 >> 0x20)
  t188 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t189 = (v7208 ^ v7186)
  t190 = (v7215 * v7175)
  t191 = (v7222 ^ v3794)
  t192 = (v7226 - v6983)
  t193 = (v7284 - v7252)
  t194 = (v7321 + v7313)
  t195 = (v7252 + v4223)
  t196 = (v7411 - v7404)
  t197 = (v7437 - v7429)
  t198 = (v7413 - v7453)
  t199 = (v7497 - v7461)
  t200 = (v7461 + v7429)
  t201 = (v7546 * v7539)
  t202 = (v7505 - v7548)
  t203 = (v7513 + v7548)
  t204 = (v7664 & v7666)
  t205 = (v7668 * 0x2)
  t206 = (v7666 + v7686)
  t207 = (v7688 - v7684)
  t208 = (v7702 - v7700)
  t209 = (v7712 | v7447)
  t210 = (v7704 * v7721)
  t211 = (v7690 & v7734)
  t212 = (v7743 >> 0x26)
  t213 = (v7666 >> 0x25)
  t214 = zext<?>(v7759)
  t215 = zext<?>(v7775)
  t216 = (v7692 & v7734)
  t217 = zext<?>(v7799)
  t218 = zext<?>(v7808)
  t219 = (v7809 << 0x26)
  t220 = (v7784 - v7700)
  t221 = (v7824 + v7817)
  t222 = (v7840 - v7732)
  t223 = (v7854 + v7700)
  t224 = (v7960 | v7962)
  t225 = (v7958 + v7962)
  t226 = (v7971 - v7964)
  t227 = (v7973 & v7985)
  t228 = (v7962 >> 0x24)
  t229 = zext<?>(v8019)
  t230 = zext<?>(v8035)
  t231 = (v7975 & v7985)
  t232 = zext<?>(v8059)
  t233 = (v8060 << 0x24)
  t234 = (v8085 | v8044)
  t235 = (v8099 - v8092)
  t236 = (v8101 * v7721)
  t237 = (v8207 - v8092)
  t238 = (v8092 + v8109)
  t239 = (v8214 - v8109)
  t240 = (v8272 * v7539)
  t241 = (v8298 + v8306)
  t242 = (v8290 - v8306)
  t243 = (v8362 - v8372)
  t244 = (v8374 + v4880)
  t245 = (v8413 - v8415)
  t246 = (v8417 * v7721)
  t247 = (v8415 + v8425)
  t248 = (v8429 - v8425)
  t249 = (v8445 + v8453)
  t250 = (v8486 * v8488)
  t251 = (v8494 * v8490)
  t252 = (v8490 * v8500)
  t253 = (v8502 + v8488)
  t254 = (v8556 - v8488)
  t255 = (v9158 + v8558)
  t256 = (v9218 - v9225)
  t257 = (v9235 + v9227)
  t258 = (v9336 - v9334)
  t259 = (0x847ec + (v9362 + v9364))
  t260 = zext<?>(v9577)
  t261 = concat(extract<63:8>(v9578), (((v3589 == 0) ? 0x1 : 0x0) | v3458))
  t262 = zext<?>(v9587)
  t263 = concat(extract<63:8>(v9588), (((v3683 == 0) ? 0x1 : 0x0) | 0x1))
  t264 = concat(extract<63:8>(v9588), ((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)))
  t265 = concat(extract<63:8>(v9588), (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x40))
  t266 = concat(extract<63:8>(v9611), (v4135 & (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x40)))
  t267 = zext<?>(v9621)
  t268 = zext<?>(v9624)
  t269 = (v9632 * v9338)
  t270 = (v9639 + v9334)
  t271 = (v9664 - v9662)
  t272 = (v9674 + v9666)
  t273 = (v9676 * v6864)
  t274 = (v9684 + v9662)
  t275 = (v9696 - v9688)
  t276 = (v9710 - v9688)
  t277 = (v9730 + v9728)
  t278 = (v9688 + v4223)
  t279 = (v9760 + v9752)
  t280 = (v9825 * v7539)
  t281 = (v9815 - v9833)
  t282 = (v9845 + v9837)
  t283 = (v9867 + v9859)
  t284 = (v9889 + v9833)
  t285 = (v9921 + v9913)
  t286 = (v9923 + v9366)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v3116)
  t372 = extract<55:48>(v3116)
  t373 = extract<47:40>(v3116)
  t374 = extract<39:32>(v3116)
  t375 = extract<31:24>(v3116)
  t376 = extract<23:16>(v3116)
  t377 = extract<15:8>(v3116)
  t378 = extract<63:56>(v2994)
  t379 = extract<55:48>(v2994)
  t380 = extract<47:40>(v2994)
  t381 = extract<39:32>(v2994)
  t382 = extract<31:24>(v2994)
  t383 = extract<23:16>(v2994)
  t384 = extract<15:8>(v2994)
  t385 = extract<63:56>(v3090)
  t386 = extract<55:48>(v3090)
  t387 = extract<47:40>(v3090)
  t388 = extract<39:32>(v3090)
  t389 = extract<31:24>(v3090)
  t390 = extract<23:16>(v3090)
  t391 = extract<15:8>(v3090)
  t392 = extract<63:56>(v3224)
  t393 = extract<55:48>(v3224)
  t394 = extract<47:40>(v3224)
  t395 = extract<39:32>(v3224)
  t396 = extract<31:24>(v3224)
  t397 = extract<23:16>(v3224)
  t398 = extract<15:8>(v3224)
  t399 = (v3408 - v3415)
  t400 = ((v3437 == 0) ? 0x1 : 0x0)
  t401 = extract<31:0>(v3452)
  t402 = (v3401 - v3461)
  t403 = extract<63:56>(v3301)
  t404 = extract<55:48>(v3301)
  t405 = extract<47:40>(v3301)
  t406 = extract<39:32>(v3301)
  t407 = extract<31:24>(v3301)
  t408 = extract<23:16>(v3301)
  t409 = extract<15:8>(v3301)
  t410 = extract<63:56>(v3386)
  t411 = extract<55:48>(v3386)
  t412 = extract<47:40>(v3386)
  t413 = extract<39:32>(v3386)
  t414 = extract<31:24>(v3386)
  t415 = extract<23:16>(v3386)
  t416 = extract<15:8>(v3386)
  t417 = extract<63:56>(v3584)
  t418 = extract<55:48>(v3584)
  t419 = extract<47:40>(v3584)
  t420 = extract<39:32>(v3584)
  t421 = extract<31:24>(v3584)
  t422 = extract<23:16>(v3584)
  t423 = extract<15:8>(v3584)
  t424 = ((v3589 == 0) ? 0x1 : 0x0)
  t425 = extract<31:0>(v3602)
  t426 = extract<63:56>(v3678)
  t427 = extract<55:48>(v3678)
  t428 = extract<47:40>(v3678)
  t429 = extract<39:32>(v3678)
  t430 = extract<31:24>(v3678)
  t431 = extract<23:16>(v3678)
  t432 = extract<15:8>(v3678)
  t433 = ((v3683 == 0) ? 0x1 : 0x0)
  t434 = extract<31:0>(v3696)
  t435 = extract<63:56>(v3705)
  t436 = extract<55:48>(v3705)
  t437 = extract<47:40>(v3705)
  t438 = extract<39:32>(v3705)
  t439 = extract<31:24>(v3705)
  t440 = extract<23:16>(v3705)
  t441 = extract<15:8>(v3705)
  t442 = extract<63:56>(v3794)
  t443 = extract<55:48>(v3794)
  t444 = extract<47:40>(v3794)
  t445 = extract<39:32>(v3794)
  t446 = extract<31:24>(v3794)
  t447 = extract<23:16>(v3794)
  t448 = extract<15:8>(v3794)
  t449 = (extract<31:0>(v3696) | 0x1)
  t450 = (v4030 | extract<31:0>(v3602))
  t451 = (v4035 | v4022)
  t452 = (v4043 & 0x41)
  t453 = extract<31:0>(v4002)
  t454 = (v4104 | 0xa21d1d41)
  t455 = ((((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)) | ((v3476 == 0) ? 0x1 : 0x0))
  t456 = zext<?>(v4135)
  t457 = extract<31:24>(v4136)
  t458 = extract<23:16>(v4136)
  t459 = extract<15:8>(v4136)
  t460 = (v4071 & v4136)
  t461 = extract<63:56>(v4175)
  t462 = extract<55:48>(v4175)
  t463 = extract<47:40>(v4175)
  t464 = extract<39:32>(v4175)
  t465 = extract<31:24>(v4175)
  t466 = extract<23:16>(v4175)
  t467 = extract<15:8>(v4175)
  t468 = extract<63:56>(v4198)
  t469 = extract<55:48>(v4198)
  t470 = extract<47:40>(v4198)
  t471 = extract<39:32>(v4198)
  t472 = extract<31:24>(v4198)
  t473 = extract<23:16>(v4198)
  t474 = extract<15:8>(v4198)
  t475 = extract<63:56>(v4236)
  t476 = extract<55:48>(v4236)
  t477 = extract<47:40>(v4236)
  t478 = extract<39:32>(v4236)
  t479 = extract<31:24>(v4236)
  t480 = extract<23:16>(v4236)
  t481 = extract<15:8>(v4236)
  t482 = extract<63:56>(v4275)
  t483 = extract<55:48>(v4275)
  t484 = extract<47:40>(v4275)
  t485 = extract<39:32>(v4275)
  t486 = extract<31:24>(v4275)
  t487 = extract<23:16>(v4275)
  t488 = extract<15:8>(v4275)
  t489 = extract<63:56>(v4316)
  t490 = extract<55:48>(v4316)
  t491 = extract<47:40>(v4316)
  t492 = extract<39:32>(v4316)
  t493 = extract<31:24>(v4316)
  t494 = extract<23:16>(v4316)
  t495 = extract<15:8>(v4316)
  t496 = extract<63:56>(v4329)
  t497 = extract<55:48>(v4329)
  t498 = extract<47:40>(v4329)
  t499 = extract<39:32>(v4329)
  t500 = extract<31:24>(v4329)
  t501 = extract<23:16>(v4329)
  t502 = extract<15:8>(v4329)
  t503 = extract<63:56>(v4342)
  t504 = extract<55:48>(v4342)
  t505 = extract<47:40>(v4342)
  t506 = extract<39:32>(v4342)
  t507 = extract<31:24>(v4342)
  t508 = extract<23:16>(v4342)
  t509 = extract<15:8>(v4342)
  t510 = extract<63:56>(v4355)
  t511 = extract<55:48>(v4355)
  t512 = extract<47:40>(v4355)
  t513 = extract<39:32>(v4355)
  t514 = extract<31:24>(v4355)
  t515 = extract<23:16>(v4355)
  t516 = extract<15:8>(v4355)
  t517 = extract<63:56>(v4394)
  t518 = extract<55:48>(v4394)
  t519 = extract<47:40>(v4394)
  t520 = extract<39:32>(v4394)
  t521 = extract<31:24>(v4394)
  t522 = extract<23:16>(v4394)
  t523 = extract<15:8>(v4394)
  t524 = (v4546 - v4540)
  t525 = extract<31:0>(v4533)
  t526 = (v4561 + zext<?>(v4555))
  t527 = (v4687 - v4680)
  t528 = (extract<31:0>(v4696) + zext<?>(v4705))
  t529 = extract<63:56>(v4727)
  t530 = extract<55:48>(v4727)
  t531 = extract<47:40>(v4727)
  t532 = extract<39:32>(v4727)
  t533 = extract<31:24>(v4727)
  t534 = extract<23:16>(v4727)
  t535 = extract<15:8>(v4727)
  t536 = extract<63:56>(v4774)
  t537 = extract<55:48>(v4774)
  t538 = extract<47:40>(v4774)
  t539 = extract<39:32>(v4774)
  t540 = extract<31:24>(v4774)
  t541 = extract<23:16>(v4774)
  t542 = extract<15:8>(v4774)
  t543 = (v4799 - v4524)
  t544 = (extract<31:0>(v4533) + zext<?>(v4808))
  t545 = extract<63:56>(v6357)
  t546 = extract<55:48>(v6357)
  t547 = extract<47:40>(v6357)
  t548 = extract<39:32>(v6357)
  t549 = extract<31:24>(v6357)
  t550 = extract<23:16>(v6357)
  t551 = extract<15:8>(v6357)
  t552 = (0x1 & ((v6846 == 1) ? 0x1 : 0x0))
  t553 = zext<?>(v6857)
  t554 = (extract<31:0>(v6861) & v6858)
  t555 = extract<63:56>(v6922)
  t556 = extract<55:48>(v6922)
  t557 = extract<47:40>(v6922)
  t558 = extract<39:32>(v6922)
  t559 = extract<31:24>(v6922)
  t560 = extract<23:16>(v6922)
  t561 = extract<15:8>(v6922)
  t562 = extract<63:56>(v6864)
  t563 = extract<55:48>(v6864)
  t564 = extract<47:40>(v6864)
  t565 = extract<39:32>(v6864)
  t566 = extract<31:24>(v6863)
  t567 = extract<23:16>(v6863)
  t568 = extract<15:8>(v6863)
  t569 = extract<63:56>(v7111)
  t570 = extract<55:48>(v7111)
  t571 = extract<47:40>(v7111)
  t572 = extract<39:32>(v7111)
  t573 = extract<31:24>(v7111)
  t574 = extract<23:16>(v7111)
  t575 = extract<15:8>(v7111)
  t576 = extract<63:56>(v7362)
  t577 = extract<55:48>(v7362)
  t578 = extract<47:40>(v7362)
  t579 = extract<39:32>(v7362)
  t580 = extract<31:24>(v7362)
  t581 = extract<23:16>(v7362)
  t582 = extract<15:8>(v7362)
  t583 = extract<63:56>(v7539)
  t584 = extract<55:48>(v7539)
  t585 = extract<47:40>(v7539)
  t586 = extract<39:32>(v7539)
  t587 = extract<63:56>(v7592)
  t588 = extract<55:48>(v7592)
  t589 = extract<47:40>(v7592)
  t590 = extract<39:32>(v7592)
  t591 = extract<31:24>(v7592)
  t592 = extract<23:16>(v7592)
  t593 = extract<15:8>(v7592)
  t594 = (extract<31:0>(v7752) & 0x3592299)
  t595 = (v7736 - v7686)
  t596 = (extract<31:0>(v7745) + zext<?>(v7769))
  t597 = (v7736 - v7784)
  t598 = (v7775 - (v7759 + zext<?>(v7793)))
  t599 = (v7799 + 0x3ac914c)
  t600 = extract<63:56>(v7862)
  t601 = extract<55:48>(v7862)
  t602 = extract<47:40>(v7862)
  t603 = extract<39:32>(v7862)
  t604 = extract<31:24>(v7862)
  t605 = extract<23:16>(v7862)
  t606 = extract<15:8>(v7862)
  t607 = (0x893f968 | extract<31:0>(v8001))
  t608 = (v7994 - v7987)
  t609 = ((0x893f968 + extract<31:0>(v8001)) + zext<?>(v8029))
  t610 = (v7994 - v8044)
  t611 = (v8035 - (v8019 + zext<?>(v8053)))
  t612 = extract<63:56>(v8341)
  t613 = extract<55:48>(v8341)
  t614 = extract<47:40>(v8341)
  t615 = extract<39:32>(v8341)
  t616 = extract<31:24>(v8341)
  t617 = extract<23:16>(v8341)
  t618 = extract<15:8>(v8341)
  t619 = extract<63:56>(v8394)
  t620 = extract<55:48>(v8394)
  t621 = extract<47:40>(v8394)
  t622 = extract<39:32>(v8394)
  t623 = extract<31:24>(v8394)
  t624 = extract<23:16>(v8394)
  t625 = extract<15:8>(v8394)
  t626 = extract<63:56>(v8467)
  t627 = extract<55:48>(v8467)
  t628 = extract<47:40>(v8467)
  t629 = extract<39:32>(v8467)
  t630 = extract<31:24>(v8467)
  t631 = extract<23:16>(v8467)
  t632 = extract<15:8>(v8467)
  t633 = extract<63:56>(v8558)
  t634 = extract<55:48>(v8558)
  t635 = extract<47:40>(v8558)
  t636 = extract<39:32>(v8558)
  t637 = extract<31:24>(v8558)
  t638 = extract<23:16>(v8558)
  t639 = extract<15:8>(v8558)
  t640 = extract<63:56>(v9366)
  t641 = extract<55:48>(v9366)
  t642 = extract<47:40>(v9366)
  t643 = extract<39:32>(v9366)
  t644 = extract<31:24>(v9366)
  t645 = extract<23:16>(v9366)
  t646 = extract<15:8>(v9366)
  t647 = extract<63:56>(v9392)
  t648 = extract<55:48>(v9392)
  t649 = extract<47:40>(v9392)
  t650 = extract<39:32>(v9392)
  t651 = extract<31:24>(v9392)
  t652 = extract<23:16>(v9392)
  t653 = extract<15:8>(v9392)
  t654 = extract<63:56>(v9431)
  t655 = extract<55:48>(v9431)
  t656 = extract<47:40>(v9431)
  t657 = extract<39:32>(v9431)
  t658 = extract<31:24>(v9431)
  t659 = extract<23:16>(v9431)
  t660 = extract<15:8>(v9431)
  t661 = extract<63:56>(v8242)
  t662 = extract<55:48>(v8242)
  t663 = extract<47:40>(v8242)
  t664 = extract<39:32>(v8242)
  t665 = extract<31:24>(v8242)
  t666 = extract<23:16>(v8242)
  t667 = extract<15:8>(v8242)
  t668 = extract<63:56>(v9481)
  t669 = extract<55:48>(v9481)
  t670 = extract<47:40>(v9481)
  t671 = extract<39:32>(v9481)
  t672 = extract<31:24>(v9481)
  t673 = extract<23:16>(v9481)
  t674 = extract<15:8>(v9481)
  t675 = extract<63:56>(v9494)
  t676 = extract<55:48>(v9494)
  t677 = extract<47:40>(v9494)
  t678 = extract<39:32>(v9494)
  t679 = extract<31:24>(v9494)
  t680 = extract<23:16>(v9494)
  t681 = extract<15:8>(v9494)
  t682 = extract<63:56>(v9507)
  t683 = extract<55:48>(v9507)
  t684 = extract<47:40>(v9507)
  t685 = extract<39:32>(v9507)
  t686 = extract<31:24>(v9507)
  t687 = extract<23:16>(v9507)
  t688 = extract<15:8>(v9507)
  t689 = extract<63:56>(v9196)
  t690 = extract<55:48>(v9196)
  t691 = extract<47:40>(v9196)
  t692 = extract<39:32>(v9196)
  t693 = extract<31:24>(v9196)
  t694 = extract<23:16>(v9196)
  t695 = extract<15:8>(v9196)
  t696 = extract<63:56>(v9208)
  t697 = extract<55:48>(v9208)
  t698 = extract<47:40>(v9208)
  t699 = extract<39:32>(v9208)
  t700 = extract<31:24>(v9208)
  t701 = extract<23:16>(v9208)
  t702 = extract<15:8>(v9208)
  t703 = extract<63:56>(v9249)
  t704 = extract<55:48>(v9249)
  t705 = extract<47:40>(v9249)
  t706 = extract<39:32>(v9249)
  t707 = extract<31:24>(v9249)
  t708 = extract<23:16>(v9249)
  t709 = extract<15:8>(v9249)
  t710 = (v4135 & (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x40))
  t711 = zext<?>(v9620)
  t712 = (v9621 & 0x1)
  t713 = extract<63:56>(v9643)
  t714 = extract<55:48>(v9643)
  t715 = extract<47:40>(v9643)
  t716 = extract<39:32>(v9643)
  t717 = extract<31:24>(v9643)
  t718 = extract<23:16>(v9643)
  t719 = extract<15:8>(v9643)
  t720 = extract<63:56>(v9770)
  t721 = extract<55:48>(v9770)
  t722 = extract<47:40>(v9770)
  t723 = extract<39:32>(v9770)
  t724 = extract<31:24>(v9770)
  t725 = extract<23:16>(v9770)
  t726 = extract<15:8>(v9770)
  t727 = extract<7:0>(v9997)
  t728 = (0x2 * extract<7:0>(v9997))
  t729 = (0x3 * extract<7:0>(v9997))
  t730 = (0x4 * extract<7:0>(v9997))
  t731 = (0x5 * extract<7:0>(v9997))
  t732 = (0x6 * extract<7:0>(v9997))
  t733 = (0x7 * extract<7:0>(v9997))
  t734 = (0x8 * extract<7:0>(v9997))
  t735 = (0x9 * extract<7:0>(v9997))
  t736 = (0xa * extract<7:0>(v9997))
  t737 = (0xb * extract<7:0>(v9997))
  t738 = (0xc * extract<7:0>(v9997))
  t739 = (0xd * extract<7:0>(v9997))
  t740 = (0xe * extract<7:0>(v9997))
  t741 = (0xf * extract<7:0>(v9997))
  t742 = (0x10 * extract<7:0>(v9997))
  t743 = (0x11 * extract<7:0>(v9997))
  t744 = (0x12 * extract<7:0>(v9997))
  t745 = (0x13 * extract<7:0>(v9997))
  t746 = (0x14 * extract<7:0>(v9997))
  t747 = (0x15 * extract<7:0>(v9997))
  t748 = (0x16 * extract<7:0>(v9997))
  t749 = (0x17 * extract<7:0>(v9997))
  t750 = (0x18 * extract<7:0>(v9997))
  t751 = (0x19 * extract<7:0>(v9997))
  t752 = (0x1a * extract<7:0>(v9997))
  t753 = (0x1b * extract<7:0>(v9997))
  t754 = (0x1c * extract<7:0>(v9997))
  t755 = (0x1d * extract<7:0>(v9997))
  t756 = (0x1e * extract<7:0>(v9997))
  t757 = (0x1f * extract<7:0>(v9997))
  t758 = (0x20 * extract<7:0>(v9997))
  t759 = (0x21 * extract<7:0>(v9997))
  t760 = (0x22 * extract<7:0>(v9997))
  t761 = (0x23 * extract<7:0>(v9997))
  t762 = (0x24 * extract<7:0>(v9997))
  t763 = (0x25 * extract<7:0>(v9997))
  t764 = (0x26 * extract<7:0>(v9997))
  t765 = (0x27 * extract<7:0>(v9997))
  t766 = (0x28 * extract<7:0>(v9997))
  t767 = (0x29 * extract<7:0>(v9997))
  t768 = (0x2a * extract<7:0>(v9997))
  t769 = (0x2b * extract<7:0>(v9997))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a97db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ae34d8: mov rbp, rsp
    rbp = v2770;

    // 0x140ae34e2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ae34f1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ae350b: mov rax, rcx
    rax = v2824;

    // 0x140ae357d: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140ae35b5: mov rdi, rsi
    rdi = v2953;

    // 0x140ae35b8: mov r10, rsi
    r10 = v2953;

    // 0x140ae35bb: xor rdi, rdx
    rdi = t1;

    // 0x140ae35be: imul rdi, rdx
    rdi = t2;

    // 0x140ae35c2: mov rcx, rdi
    rcx = v3003;

    // 0x140ae35c5: shr rcx, 0x3c
    rcx = t3;

    // 0x140ae35c9: mov rsi, rdi
    rsi = v3003;

    // 0x140ae35cc: shr rsi, 0x20
    rsi = t4;

    // 0x140ae35d0: shr rsi, cl
    rsi = t5;

    // 0x140ae35d3: xor rsi, rdi
    rsi = t6;

    // 0x140ae35d6: imul rsi, rdx
    rsi = t7;

    // 0x140ae35e4: mov rdi, r10
    rdi = v2994;

    // 0x140ae35e7: xor rdi, rdx
    rdi = t8;

    // 0x140ae35ea: imul rdi, rdx
    rdi = t9;

    // 0x140ae35ee: mov rcx, rdi
    rcx = v3054;

    // 0x140ae35f1: shr rcx, 0x3c
    rcx = t10;

    // 0x140ae35f5: mov rax, rdi
    rax = v3054;

    // 0x140ae35f8: shr rax, 0x20
    rax = t11;

    // 0x140ae35fc: shr rax, cl
    rax = t12;

    // 0x140ae35ff: xor rax, rdi
    rax = t13;

    // 0x140ae3602: imul rax, rdx
    rax = t14;

    // 0x140ae360f: xor rsi, rax
    rsi = t15;

    // 0x140ae361c: xor rcx, rsi
    rcx = t16;

    // 0x140ae3631: mov rdi, r10
    rdi = v2994;

    // 0x140ae3634: mov r11, r10
    r11 = v2994;

    // 0x140ae363b: xor rdi, rsi
    rdi = t17;

    // 0x140ae363e: imul rdi, rsi
    rdi = t18;

    // 0x140ae3642: mov rcx, rdi
    rcx = v3162;

    // 0x140ae3645: shr rcx, 0x3c
    rcx = t19;

    // 0x140ae3649: mov r10, rdi
    r10 = v3162;

    // 0x140ae364c: shr r10, 0x20
    r10 = t20;

    // 0x140ae3650: shr r10, cl
    r10 = t21;

    // 0x140ae3653: xor r10, rdi
    r10 = t22;

    // 0x140ae3656: imul r10, rsi
    r10 = t23;

    // 0x140ae365a: xor r10, rax
    r10 = t24;

    // 0x140ae365d: mov rdx, rax
    rdx = v3090;

    // 0x140ae3671: xor rax, r10
    rax = t25;

    // 0x140ae3689: xor r11, r10
    r11 = t26;

    // 0x140ae368c: imul r11, r10
    r11 = t27;

    // 0x140ae3690: mov rcx, r11
    rcx = v3255;

    // 0x140ae3693: shr rcx, 0x3c
    rcx = t28;

    // 0x140ae3697: mov rdi, r11
    rdi = v3255;

    // 0x140ae369a: shr rdi, 0x20
    rdi = t29;

    // 0x140ae369e: shr rdi, cl
    rdi = t30;

    // 0x140ae36a1: xor rdi, r11
    rdi = t31;

    // 0x140ae36a4: imul rdi, r10
    rdi = t32;

    // 0x140ae36a8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140ae36ba: mov r11, rcx
    r11 = v3295;

    // 0x140ae36bd: mov r15, rcx
    r15 = v3295;

    // 0x140ae36c0: xor r11, r10
    r11 = t33;

    // 0x140ae36c3: imul r11, r10
    r11 = t34;

    // 0x140ae36c7: mov rcx, r11
    rcx = v3310;

    // 0x140ae36ca: shr rcx, 0x3c
    rcx = t35;

    // 0x140ae36ce: mov rax, r11
    rax = v3310;

    // 0x140ae36d1: shr rax, 0x20
    rax = t36;

    // 0x140ae36d5: shr rax, cl
    rax = t37;

    // 0x140ae36d8: xor rax, r11
    rax = t38;

    // 0x140ae36e5: mov rbx, r15
    rbx = v3301;

    // 0x140ae36e8: xor rbx, r11
    rbx = t39;

    // 0x140ae36eb: imul rbx, r11
    rbx = t40;

    // 0x140ae36ef: mov rcx, rbx
    rcx = v3357;

    // 0x140ae36f2: shr rcx, 0x3c
    rcx = t41;

    // 0x140ae36f6: mov r14, rbx
    r14 = v3357;

    // 0x140ae36f9: shr r14, 0x20
    r14 = t42;

    // 0x140ae36fd: shr r14, cl
    r14 = t43;

    // 0x140ae3700: imul rax, r10
    rax = t44;

    // 0x140ae3704: xor r14, rbx
    r14 = t45;

    // 0x140ae3707: imul r14, r11
    r14 = t46;

    // 0x140ae370b: xor rdi, rdx
    rdi = t47;

    // 0x140ae370e: xor r14, rax
    r14 = t48;

    // 0x140ae3723: sete r10b
    r10 = t49;

    // 0x140ae372e: setne dl
    rdx = t50;

    // 0x140ae3743: sete dl
    rdx = t51;

    // 0x140ae3762: mov r11, r15
    r11 = v3301;

    // 0x140ae3765: xor r11, r10
    r11 = t52;

    // 0x140ae3768: imul r11, r10
    r11 = t53;

    // 0x140ae376c: mov rcx, r11
    rcx = v3517;

    // 0x140ae376f: shr rcx, 0x3c
    rcx = t54;

    // 0x140ae3773: mov rbx, r11
    rbx = v3517;

    // 0x140ae3776: shr rbx, 0x20
    rbx = t55;

    // 0x140ae377a: shr rbx, cl
    rbx = t56;

    // 0x140ae377d: xor rbx, r11
    rbx = t57;

    // 0x140ae3780: imul rbx, r10
    rbx = t58;

    // 0x140ae378b: xor rbx, rax
    rbx = t59;

    // 0x140ae379a: xor rdx, rbx
    rdx = t60;

    // 0x140ae37a4: setne cl
    rcx = t61;

    // 0x140ae37b4: mov r11, r15
    r11 = v3301;

    // 0x140ae37b7: xor r11, r10
    r11 = t62;

    // 0x140ae37ba: imul r11, r10
    r11 = t63;

    // 0x140ae37be: mov rcx, r11
    rcx = v3622;

    // 0x140ae37c1: shr rcx, 0x3c
    rcx = t64;

    // 0x140ae37c5: mov rbx, r11
    rbx = v3622;

    // 0x140ae37c8: shr rbx, 0x20
    rbx = t65;

    // 0x140ae37cc: shr rbx, cl
    rbx = t66;

    // 0x140ae37cf: xor rbx, r11
    rbx = t67;

    // 0x140ae37d2: imul rbx, r10
    rbx = t68;

    // 0x140ae37d6: xor rbx, rax
    rbx = t69;

    // 0x140ae37e5: xor rax, rbx
    rax = t70;

    // 0x140ae37ef: setne dil
    rdi = t71;

    // 0x140ae37f9: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140ae3808: mov r11, rsi
    r11 = v3705;

    // 0x140ae380b: xor r11, r10
    r11 = t72;

    // 0x140ae380e: imul r11, r10
    r11 = t73;

    // 0x140ae3812: mov rcx, r11
    rcx = v3718;

    // 0x140ae3815: shr rcx, 0x3c
    rcx = t74;

    // 0x140ae3819: mov rax, r11
    rax = v3718;

    // 0x140ae381c: shr rax, 0x20
    rax = t75;

    // 0x140ae3820: shr rax, cl
    rax = t76;

    // 0x140ae382d: mov r14, rsi
    r14 = v3705;

    // 0x140ae3830: xor r14, rbx
    r14 = t77;

    // 0x140ae3833: imul r14, rbx
    r14 = t78;

    // 0x140ae3837: mov rcx, r14
    rcx = v3758;

    // 0x140ae383a: shr rcx, 0x3c
    rcx = t79;

    // 0x140ae383e: mov r15, r14
    r15 = v3758;

    // 0x140ae3841: shr r15, 0x20
    r15 = t80;

    // 0x140ae3845: shr r15, cl
    r15 = t81;

    // 0x140ae3848: xor rax, r11
    rax = t82;

    // 0x140ae384b: imul rax, r10
    rax = t83;

    // 0x140ae384f: xor r15, r14
    r15 = t84;

    // 0x140ae3852: imul r15, rbx
    r15 = t85;

    // 0x140ae3856: xor r15, rax
    r15 = t86;

    // 0x140ae3863: xor r10, r15
    r10 = t87;

    // 0x140ae3874: mov rbx, rsi
    rbx = v3705;

    // 0x140ae3877: xor rbx, r11
    rbx = t88;

    // 0x140ae387a: imul rbx, r11
    rbx = t89;

    // 0x140ae387e: mov rcx, rbx
    rcx = v3847;

    // 0x140ae3881: shr rcx, 0x3c
    rcx = t90;

    // 0x140ae3885: mov r14, rbx
    r14 = v3847;

    // 0x140ae3888: shr r14, 0x20
    r14 = t91;

    // 0x140ae388c: shr r14, cl
    r14 = t92;

    // 0x140ae388f: xor r14, rbx
    r14 = t93;

    // 0x140ae3892: imul r14, r11
    r14 = t94;

    // 0x140ae3896: xor r14, rax
    r14 = t95;

    // 0x140ae38aa: xor r11, r14
    r11 = t96;

    // 0x140ae38b7: xor rsi, rbx
    rsi = t97;

    // 0x140ae38ba: imul rsi, rbx
    rsi = t98;

    // 0x140ae38be: mov rcx, rsi
    rcx = v3923;

    // 0x140ae38c1: shr rcx, 0x3c
    rcx = t99;

    // 0x140ae38c5: mov r15, rsi
    r15 = v3923;

    // 0x140ae38c8: shr r15, 0x20
    r15 = t100;

    // 0x140ae38cc: shr r15, cl
    r15 = t101;

    // 0x140ae38cf: or r11, r10
    r11 = t102;

    // 0x140ae38d2: xor r15, rsi
    r15 = t103;

    // 0x140ae38d5: imul r15, rbx
    r15 = t104;

    // 0x140ae38d9: xor r15, rax
    r15 = t105;

    // 0x140ae38e6: xor rcx, r15
    rcx = t106;

    // 0x140ae38ec: or rcx, r11
    rcx = t107;

    // 0x140ae38ef: sete r10b
    r10 = t108;

    // 0x140ae38f3: mov rax, r10
    rax = v4000;

    // 0x140ae3901: or edi, r13d
    rdi = t109;

    // 0x140ae3904: mov ebx, dword ptr [rbp - 0x5c]
    rbx = t110;

    // 0x140ae3907: mov r10d, ebx
    r10 = t110;

    // 0x140ae390a: or r10d, dword ptr [rbp - 0x58]
    r10 = t111;

    // 0x140ae390e: or r10d, edi
    r10 = t112;

    // 0x140ae391f: and r10d, ecx
    r10 = t113;

    // 0x140ae3922: mov cl, byte ptr [rbp - 0x38]
    rcx = t114;

    // 0x140ae3925: or cl, byte ptr [rbp - 0x40]
    rcx = t115;

    // 0x140ae3928: mov dl, byte ptr [rbp - 0x10]
    rdx = t116;

    // 0x140ae392b: or dl, byte ptr [rbp - 1]
    rdx = t116;

    // 0x140ae392e: or cl, dl
    rcx = t117;

    // 0x140ae3930: mov edx, eax
    rdx = t118;

    // 0x140ae3932: or edx, r9d
    rdx = t119;

    // 0x140ae3935: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2824;

    // 0x140ae3942: movzx ecx, cl
    rcx = t120;

    // 0x140ae394b: and r10d, ecx
    r10 = t121;

    // 0x140ae394e: or r10d, edx
    r10 = t121;

    // 0x140ae395b: imul rcx, r10
    rcx = t122;

    // 0x140ae3969: imul rdx, r10
    rdx = t123;

    // 0x140ae3977: add rax, rdx
    rax = t124;

    // 0x140ae397a: mov rdi, rax
    rdi = v4175;

    // 0x140ae398e: adc rax, rcx
    rax = t125;

    // 0x140ae39ab: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140ae39b6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ae39da: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140ae39e6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ae39ee: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140ae39fd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ae3a09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140ae3a18: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140ae3a27: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140ae3a33: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140ae3a60: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ae3a7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2882;

    // 0x140ae3ac8: mov rax, rcx
    rax = v4288;

    // 0x140ae3acb: and rax, r8
    rax = t126;

    // 0x140ae3ace: mov r11, rcx
    r11 = v4288;

    // 0x140ae3ad1: shr r11, 0x26
    r11 = t127;

    // 0x140ae3ada: lea rsi, [rcx + rdi]
    rsi = t128;

    // 0x140ae3ade: mov rdx, rsi
    rdx = v4542;

    // 0x140ae3ae1: and rdx, r8
    rdx = t129;

    // 0x140ae3ae7: mov edi, r11d
    rdi = t130;

    // 0x140ae3aea: adc edi, 0
    rdi = t131;

    // 0x140ae3aed: shl rdi, 0x26
    rdi = t132;

    // 0x140ae3af1: sub rdx, r10
    rdx = t133;

    // 0x140ae3af4: add rdx, rdi
    rdx = t134;

    // 0x140ae3b13: mov r14, rdi
    r14 = v4609;

    // 0x140ae3b48: mov r8, rcx
    r8 = v4288;

    // 0x140ae3b4b: and r8, r15
    r8 = t135;

    // 0x140ae3b4e: and rsi, r15
    rsi = t136;

    // 0x140ae3b51: mov r15, rcx
    r15 = v4288;

    // 0x140ae3b54: shr r15, 0x24
    r15 = t137;

    // 0x140ae3b5b: adc r15d, 0
    r15 = t138;

    // 0x140ae3b5f: shl r15, 0x24
    r15 = t139;

    // 0x140ae3b63: or r15, rsi
    r15 = t140;

    // 0x140ae3b7e: mov rsi, r10
    rsi = v4409;

    // 0x140ae3b81: sub rsi, r15
    rsi = t141;

    // 0x140ae3b84: imul rsi, r8
    rsi = v4766;

    // 0x140ae3b8c: add rcx, 0x598
    rcx = t142;

    // 0x140ae3b9d: and rcx, rsi
    rcx = t143;

    // 0x140ae3ba7: adc r11d, 0
    r11 = t144;

    // 0x140ae3baf: shl r11, 0x26
    r11 = t145;

    // 0x140ae3bb3: or r11, rcx
    r11 = t146;

    // 0x140ae3c1c: mov rax, r10
    rax = v4409;

    // 0x140ae3c1f: mov r10, qword ptr [rbp - 0x50]
    r10 = v4303;

    // 0x140ae3c26: mov rcx, rax
    rcx = v4942;

    // 0x140ae3c39: imul rdx, r8
    rdx = v4962;

    // 0x140ae3c67: add r15, rsi
    r15 = v5017;

    // 0x140ae3c92: imul rcx, r8
    rcx = v5067;

    // 0x140ae3cc0: add rsi, rdx
    rsi = v5133;

    // 0x140ae3ce4: mov rsi, r9
    rsi = v2805;

    // 0x140ae3cf7: sub r11, qword ptr [rbp - 0x28]
    r11 = t147;

    // 0x140ae3cfb: sub r11, qword ptr [rbp - 0x10]
    r11 = t148;

    // 0x140ae3d26: mov rdi, rbx
    rdi = v4115;

    // 0x140ae3d29: imul r9, r8
    r9 = v5194;

    // 0x140ae3d39: mov r8, rsi
    r8 = v5182;

    // 0x140ae3d42: mov rsi, rdx
    rsi = v5304;

    // 0x140ae3d59: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4290;

    // 0x140ae3da0: sub rdx, rcx
    rdx = v5402;

    // 0x140ae3db3: add r9, rcx
    r9 = v5432;

    // 0x140ae3dba: add r9, rax
    r9 = v5440;

    // 0x140ae3dc6: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140ae3dcd: mov rbx, rdi
    rbx = v5473;

    // 0x140ae3de1: mov rax, r13
    rax = v5498;

    // 0x140ae3df6: mov r12, r9
    r12 = v5511;

    // 0x140ae3e0b: add r12, rcx
    r12 = v5535;

    // 0x140ae3e0e: mov rsi, r12
    rsi = v5550;

    // 0x140ae3e11: add r12, rax
    r12 = v5504;

    // 0x140ae3e1e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4051;

    // 0x140ae3e6f: mov rdx, r8
    rdx = v5630;

    // 0x140ae3ec4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2792;

    // 0x140ae3eee: mov rcx, r8
    rcx = v5630;

    // 0x140ae3ef7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5612;

    // 0x140ae3f33: mov r14, qword ptr [rbp - 0x120]
    r14 = v5294;

    // 0x140ae3f58: mov r8, qword ptr [rbp - 0x10]
    r8 = v4774;

    // 0x140ae3f5c: mov r10, qword ptr [rbp - 0x28]
    r10 = v4727;

    // 0x140ae3f60: lea r8, [r8 + r10]
    r8 = t149;

    // 0x140ae3f64: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5218;

    // 0x140ae3f6b: mov r8, qword ptr [r10 + r8]
    r8 = v4814;

    // 0x140ae3f7d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5241;

    // 0x140ae3f88: mov r8, qword ptr [rbp - 0x18]
    r8 = v4910;

    // 0x140ae3f8c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5264;

    // 0x140ae3fa1: mov r10, qword ptr [rbp - 0x70]
    r10 = v5029;

    // 0x140ae3fa5: mov r8, qword ptr [r8 + r10]
    r8 = v6040;

    // 0x140ae3fb7: mov r8, qword ptr [rbp - 0x98]
    r8 = v5145;

    // 0x140ae3fbe: mov r8, qword ptr [r10 + r8]
    r8 = v6040;

    // 0x140ae400f: mov rax, qword ptr [rbp - 0x50]
    rax = v4303;

    // 0x140ae4013: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5592;

    // 0x140ae4037: mov rdi, r14
    rdi = v5961;

    // 0x140ae4040: mov r14, qword ptr [rbp - 0x188]
    r14 = v4762;

    // 0x140ae4047: imul rdx, r14
    rdx = v6218;

    // 0x140ae406b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2824;

    // 0x140ae4073: add rax, rsi
    rax = v6279;

    // 0x140ae4083: mov r15, rdi
    r15 = v6228;

    // 0x140ae4086: mov r12, qword ptr [rbp - 0x78]
    r12 = v4342;

    // 0x140ae408a: add rcx, r12
    rcx = t150;

    // 0x140ae408d: sub r13, rcx
    r13 = t151;

    // 0x140ae409a: add rdx, r13
    rdx = t152;

    // 0x140ae40a8: imul rsi, rdx
    rsi = v6332;

    // 0x140ae40ac: add rsi, rcx
    rsi = t153;

    // 0x140ae40c0: mov rdi, r8
    rdi = v6076;

    // 0x140ae40ca: mov rcx, rdi
    rcx = v6387;

    // 0x140ae40d1: mov rdx, rdi
    rdx = v6387;

    // 0x140ae40e8: mov r10, r8
    r10 = v6076;

    // 0x140ae40eb: mov r11, r8
    r11 = v6076;

    // 0x140ae40f5: mov rcx, r10
    rcx = v6436;

    // 0x140ae40fc: mov r8, r10
    r8 = v6436;

    // 0x140ae4111: mov rbx, r8
    rbx = v6476;

    // 0x140ae411e: mov r8, r11
    r8 = v6427;

    // 0x140ae4121: mov rdi, r11
    rdi = v6427;

    // 0x140ae412b: mov rcx, rdi
    rcx = v6495;

    // 0x140ae4132: mov r11, rdi
    r11 = v6495;

    // 0x140ae415d: mov rdi, r8
    rdi = v6484;

    // 0x140ae416e: mov rcx, rdi
    rcx = v6573;

    // 0x140ae4175: mov r11, rdi
    r11 = v6573;

    // 0x140ae41c7: mov r11, r8
    r11 = v6484;

    // 0x140ae41d1: mov rcx, r11
    rcx = v6695;

    // 0x140ae41d8: mov rbx, r11
    rbx = v6695;

    // 0x140ae41ec: mov r8, qword ptr [rbp - 0x80]
    r8 = v5452;

    // 0x140ae4227: mov rcx, r14
    rcx = v6245;

    // 0x140ae423a: sub rdx, rsi
    rdx = v6825;

    // 0x140ae423d: imul rdx, rax
    rdx = v6827;

    // 0x140ae4241: mov rax, qword ptr [rbp - 0x110]
    rax = v3224;

    // 0x140ae4248: or rax, qword ptr [rbp - 0x68]
    rax = t154;

    // 0x140ae424c: sete al
    rax = t155;

    // 0x140ae424f: and cl, al
    rcx = t156;

    // 0x140ae4251: movzx eax, cl
    rax = t157;

    // 0x140ae4254: mov r13, qword ptr [rbp - 0x90]
    r13 = v3478;

    // 0x140ae425b: and r13d, eax
    r13 = t158;

    // 0x140ae4268: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2994;

    // 0x140ae426c: xor rdi, rax
    rdi = t159;

    // 0x140ae426f: imul rdi, rax
    rdi = t160;

    // 0x140ae4273: mov rcx, rdi
    rcx = v6882;

    // 0x140ae4276: shr rcx, 0x3c
    rcx = t161;

    // 0x140ae427a: mov r10, rdi
    r10 = v6882;

    // 0x140ae427d: shr r10, 0x20
    r10 = t162;

    // 0x140ae4281: shr r10, cl
    r10 = t163;

    // 0x140ae4284: xor r10, rdi
    r10 = t164;

    // 0x140ae4287: imul r10, rax
    r10 = t165;

    // 0x140ae428b: xor r10, qword ptr [rbp - 0x108]
    r10 = t166;

    // 0x140ae4299: add rdx, rsi
    rdx = v6835;

    // 0x140ae429c: mov rcx, r10
    rcx = v6922;

    // 0x140ae429f: sub rcx, rdx
    rcx = t167;

    // 0x140ae42ac: add rax, rcx
    rax = t168;

    // 0x140ae42af: imul rax, r13
    rax = t169;

    // 0x140ae42ba: add rax, rdx
    rax = t170;

    // 0x140ae42c0: mov r14, r15
    r14 = v6310;

    // 0x140ae42c3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5304;

    // 0x140ae42d7: sub rdx, rax
    rdx = t171;

    // 0x140ae42e5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3678;

    // 0x140ae42ec: or rcx, qword ptr [rbp - 0xf0]
    rcx = t172;

    // 0x140ae42f3: sete bl
    rbx = t173;

    // 0x140ae4303: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3301;

    // 0x140ae430a: xor rdi, rsi
    rdi = t174;

    // 0x140ae430d: imul rdi, rsi
    rdi = t175;

    // 0x140ae4311: mov rcx, rdi
    rcx = v7060;

    // 0x140ae4314: shr rcx, 0x3c
    rcx = t176;

    // 0x140ae4318: mov r10, rdi
    r10 = v7060;

    // 0x140ae431b: shr r10, 0x20
    r10 = t177;

    // 0x140ae431f: shr r10, cl
    r10 = t178;

    // 0x140ae4325: mov r8, qword ptr [rbp - 0x140]
    r8 = v3439;

    // 0x140ae432f: xor r10, rdi
    r10 = t179;

    // 0x140ae4332: imul r10, rsi
    r10 = t180;

    // 0x140ae4336: xor r10, qword ptr [rbp - 0x100]
    r10 = t181;

    // 0x140ae4344: mov rcx, r10
    rcx = v7111;

    // 0x140ae4347: sub rcx, rax
    rcx = t182;

    // 0x140ae434a: sub rcx, rdx
    rcx = v7131;

    // 0x140ae4357: add rsi, rcx
    rsi = t183;

    // 0x140ae4360: mov r15, qword ptr [rbp - 0x130]
    r15 = v4000;

    // 0x140ae4374: mov r10, qword ptr [rbp - 0x30]
    r10 = v3705;

    // 0x140ae4378: xor r10, rdi
    r10 = t184;

    // 0x140ae437b: imul r10, rdi
    r10 = t185;

    // 0x140ae437f: mov rcx, r10
    rcx = v7186;

    // 0x140ae4382: shr rcx, 0x3c
    rcx = t186;

    // 0x140ae4386: mov r11, r10
    r11 = v7186;

    // 0x140ae4389: shr r11, 0x20
    r11 = t187;

    // 0x140ae438d: shr r11, cl
    r11 = t188;

    // 0x140ae4390: xor r11, r10
    r11 = t189;

    // 0x140ae4393: imul r11, rdi
    r11 = t190;

    // 0x140ae4397: xor r11, qword ptr [rbp - 0xd0]
    r11 = t191;

    // 0x140ae43a2: mov r9, r8
    r9 = v7093;

    // 0x140ae43b0: add rdi, rax
    rdi = v6983;

    // 0x140ae43b3: sub r11, rax
    r11 = t192;

    // 0x140ae43b6: sub r11, rdx
    r11 = v7260;

    // 0x140ae43b9: sub r11, rsi
    r11 = v7268;

    // 0x140ae43c6: sub rax, rdi
    rax = t193;

    // 0x140ae43d0: mov r10, rcx
    r10 = v7294;

    // 0x140ae43da: sub r11, rax
    r11 = v7276;

    // 0x140ae43e7: add rcx, r11
    rcx = t194;

    // 0x140ae43ea: add rdi, qword ptr [rbp - 0x158]
    rdi = t195;

    // 0x140ae43f1: add rdi, rax
    rdi = v7331;

    // 0x140ae43ff: add rdi, rcx
    rdi = v7339;

    // 0x140ae4409: mov rsi, r14
    rsi = v6993;

    // 0x140ae4414: mov r8, qword ptr [rbp - 0x70]
    r8 = v6059;

    // 0x140ae4418: mov rax, r8
    rax = v7400;

    // 0x140ae441e: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4236;

    // 0x140ae4425: sub rdi, rax
    rdi = t196;

    // 0x140ae4428: mov r14, qword ptr [rbp - 0x80]
    r14 = v6781;

    // 0x140ae442c: mov rdx, r14
    rdx = v7421;

    // 0x140ae4433: add rax, rdx
    rax = v7404;

    // 0x140ae4436: mov rcx, r12
    rcx = v6312;

    // 0x140ae4439: sub rcx, rax
    rcx = t197;

    // 0x140ae443c: mov r11, qword ptr [rbp - 0x10]
    r11 = v6807;

    // 0x140ae4440: imul rcx, r11
    rcx = v7439;

    // 0x140ae4444: add rdx, rcx
    rdx = v7449;

    // 0x140ae4447: mov rbx, rcx
    rbx = v7449;

    // 0x140ae444c: mov r12, rsi
    r12 = v7381;

    // 0x140ae4458: sub rdi, rdx
    rdi = t198;

    // 0x140ae445e: sub r8, rbx
    r8 = t199;

    // 0x140ae4461: add rbx, rax
    rbx = t200;

    // 0x140ae4464: or r9, qword ptr [rbp - 0x28]
    r9 = v7014;

    // 0x140ae446f: or r9, r13
    r9 = v6864;

    // 0x140ae4472: mov rax, rdi
    rax = v7489;

    // 0x140ae4475: imul rax, r9
    rax = t201;

    // 0x140ae447d: sub r8, rax
    r8 = t202;

    // 0x140ae4480: add rbx, rax
    rbx = t203;

    // 0x140ae4483: mov r13, r15
    r13 = v7168;

    // 0x140ae4486: or r13, r10
    r13 = v7300;

    // 0x140ae448d: add rbx, r8
    rbx = v7571;

    // 0x140ae4497: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4198;

    // 0x140ae449e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4249;

    // 0x140ae44a9: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4175;

    // 0x140ae44ba: add rdx, rcx
    rdx = v7615;

    // 0x140ae44bd: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v4505;

    // 0x140ae44d5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4275;

    // 0x140ae44dc: and rax, r10
    rax = t204;

    // 0x140ae44df: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4051;

    // 0x140ae44e9: lea rax, [rcx + rax*2]
    rax = t205;

    // 0x140ae44f7: lea r15, [r10 + rdx]
    r15 = t206;

    // 0x140ae44fb: mov rsi, r15
    rsi = v7688;

    // 0x140ae44fe: sub r15, rax
    r15 = t207;

    // 0x140ae4501: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3301;

    // 0x140ae4508: mov rax, qword ptr [rbp - 0x30]
    rax = v3705;

    // 0x140ae450c: sub rax, rdi
    rax = t208;

    // 0x140ae450f: mov rcx, r9
    rcx = v7539;

    // 0x140ae4512: or rcx, r11
    rcx = t209;

    // 0x140ae4515: or rcx, r14
    rcx = v7714;

    // 0x140ae4518: imul rax, rcx
    rax = t210;

    // 0x140ae451c: mov r8, rax
    r8 = v7728;

    // 0x140ae4529: and rsi, r11
    rsi = t211;

    // 0x140ae452c: mov rax, r10
    rax = v7666;

    // 0x140ae452f: shr rax, 0x26
    rax = t212;

    // 0x140ae4533: shr r10, 0x25
    r10 = t213;

    // 0x140ae4537: and r10d, 0x3592299
    r10 = t214;

    // 0x140ae4541: adc eax, 0
    rax = t215;

    // 0x140ae4544: and r15, r11
    r15 = t216;

    // 0x140ae454a: sbb eax, r10d
    rax = t217;

    // 0x140ae454d: add eax, 0x3ac914c
    rax = t218;

    // 0x140ae4552: shl rax, 0x26
    rax = t219;

    // 0x140ae4556: sub r15, rdi
    r15 = t220;

    // 0x140ae4559: add r15, rax
    r15 = t221;

    // 0x140ae455c: mov rsi, r15
    rsi = v7832;

    // 0x140ae455f: sub rsi, r8
    rsi = t222;

    // 0x140ae4566: add rsi, r8
    rsi = v7732;

    // 0x140ae4569: add rsi, rdi
    rsi = t223;

    // 0x140ae4580: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4262;

    // 0x140ae459b: add rsi, rdx
    rsi = v7890;

    // 0x140ae45a5: mov rax, qword ptr [rbp - 0x38]
    rax = v5359;

    // 0x140ae45ad: add rax, qword ptr [rbp - 0x88]
    rax = v4290;

    // 0x140ae45b8: mov r9, qword ptr [rbp - 0x70]
    r9 = v6059;

    // 0x140ae45bc: mov rax, r9
    rax = v7958;

    // 0x140ae45bf: mov r10, qword ptr [rbp - 0x48]
    r10 = v2994;

    // 0x140ae45c3: or rax, r10
    rax = t224;

    // 0x140ae45c6: lea rdx, [r9 + r10]
    rdx = t225;

    // 0x140ae45ca: mov rsi, rdx
    rsi = v7971;

    // 0x140ae45cd: sub rdx, rax
    rdx = t226;

    // 0x140ae45d0: mov rdi, r9
    rdi = v7958;

    // 0x140ae45e0: and rsi, r12
    rsi = t227;

    // 0x140ae45e3: shr r10, 0x24
    r10 = t228;

    // 0x140ae45e7: mov rax, r9
    rax = v7958;

    // 0x140ae45f0: or ebx, r10d
    rbx = t229;

    // 0x140ae45f6: adc eax, r10d
    rax = t230;

    // 0x140ae45f9: and rdx, r12
    rdx = t231;

    // 0x140ae45ff: sbb eax, ebx
    rax = t232;

    // 0x140ae460b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6357;

    // 0x140ae4619: shl rax, 0x24
    rax = t233;

    // 0x140ae461d: or rax, rdx
    rax = t234;

    // 0x140ae4620: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v4316;

    // 0x140ae4627: sub rdi, rax
    rdi = t235;

    // 0x140ae462a: imul rdi, rcx
    rdi = t236;

    // 0x140ae462e: mov rdx, r9
    rdx = v7958;

    // 0x140ae4642: mov r8, r11
    r8 = v7734;

    // 0x140ae4668: sub r11, rax
    r11 = t237;

    // 0x140ae466b: add rax, rdi
    rax = t238;

    // 0x140ae466e: sub r11, rdi
    r11 = t239;

    // 0x140ae4675: add r11, rax
    r11 = v8222;

    // 0x140ae4678: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140ae467f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6178;

    // 0x140ae4686: sub rdx, rdi
    rdx = v8252;

    // 0x140ae4689: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8254;

    // 0x140ae469f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4910;

    // 0x140ae46a3: sub rsi, rdi
    rsi = v8280;

    // 0x140ae46a9: add rdx, rdi
    rdx = v8262;

    // 0x140ae46ac: imul rax, qword ptr [rbp - 0x20]
    rax = t240;

    // 0x140ae46b1: add rdx, rax
    rdx = t241;

    // 0x140ae46b4: sub rsi, rax
    rsi = t242;

    // 0x140ae46bf: add rsi, rdx
    rsi = v8310;

    // 0x140ae46c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4636;

    // 0x140ae46ca: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4609;

    // 0x140ae46d4: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4329;

    // 0x140ae46db: sub rsi, rax
    rsi = t243;

    // 0x140ae46de: add rsi, qword ptr [rbp - 0x1b0]
    rsi = t244;

    // 0x140ae46e9: add rsi, rax
    rsi = v8372;

    // 0x140ae46f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4342;

    // 0x140ae46f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v6012;

    // 0x140ae46fe: sub rsi, rax
    rsi = t245;

    // 0x140ae4701: imul rsi, rcx
    rsi = t246;

    // 0x140ae4708: add rax, rsi
    rax = t247;

    // 0x140ae470b: sub rdx, rsi
    rdx = t248;

    // 0x140ae4718: add rdx, rcx
    rdx = t249;

    // 0x140ae471f: add rdx, rax
    rdx = v8437;

    // 0x140ae4726: mov r12, qword ptr [rbp - 0x90]
    r12 = v6864;

    // 0x140ae472d: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4355;

    // 0x140ae4734: imul r12, r8
    r12 = t250;

    // 0x140ae4742: imul r14, r12
    r14 = t251;

    // 0x140ae4750: imul r12, r10
    r12 = t252;

    // 0x140ae4754: add r12, r8
    r12 = t253;

    // 0x140ae4761: mov r9, qword ptr [rbp - 0x30]
    r9 = v8072;

    // 0x140ae4765: mov rsi, r9
    rsi = v8516;

    // 0x140ae476f: mov rcx, rsi
    rcx = v8527;

    // 0x140ae4776: mov rdx, rsi
    rdx = v8527;

    // 0x140ae4780: mov rcx, r14
    rcx = v8496;

    // 0x140ae4783: sub rcx, r8
    rcx = t254;

    // 0x140ae479b: mov rbx, r9
    rbx = v8516;

    // 0x140ae47a5: mov rcx, rbx
    rcx = v8599;

    // 0x140ae47ac: mov rax, rbx
    rax = v8599;

    // 0x140ae47d7: mov rsi, r9
    rsi = v8516;

    // 0x140ae47e1: mov rcx, rsi
    rcx = v8666;

    // 0x140ae47e8: mov r13, rsi
    r13 = v8666;

    // 0x140ae47ef: shr r13, cl
    r13 = v8681;

    // 0x140ae4809: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5294;

    // 0x140ae483e: mov rcx, r9
    rcx = v8774;

    // 0x140ae4845: mov rbx, r9
    rbx = v8774;

    // 0x140ae487b: mov rax, r8
    rax = v8840;

    // 0x140ae487e: xor rax, rbx
    rax = v8842;

    // 0x140ae4885: mov rcx, rax
    rcx = v8853;

    // 0x140ae488c: mov rdx, rax
    rdx = v8853;

    // 0x140ae48aa: mov rbx, r8
    rbx = v8840;

    // 0x140ae48ad: xor rbx, rax
    rbx = v8900;

    // 0x140ae48b4: mov rcx, rbx
    rcx = v8911;

    // 0x140ae48bb: mov rsi, rbx
    rsi = v8911;

    // 0x140ae48d9: mov rdi, r8
    rdi = v8840;

    // 0x140ae48dc: xor rdi, rax
    rdi = v8958;

    // 0x140ae48e3: mov rcx, rdi
    rcx = v8969;

    // 0x140ae48ea: mov rbx, rdi
    rbx = v8969;

    // 0x140ae491a: or rax, rcx
    rax = v9000;

    // 0x140ae492b: xor r8, rax
    r8 = v9050;

    // 0x140ae4932: mov rcx, r8
    rcx = v9059;

    // 0x140ae4939: mov rdi, r8
    rdi = v9059;

    // 0x140ae4972: add r10, qword ptr [rbp - 0x78]
    r10 = t255;

    // 0x140ae497e: add r12, r10
    r12 = v8506;

    // 0x140ae4981: sub r14, r10
    r14 = v8496;

    // 0x140ae4984: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7581;

    // 0x140ae498c: add r14, r12
    r14 = v9174;

    // 0x140ae4993: add r15, qword ptr [rbp - 0x138]
    r15 = v3301;

    // 0x140ae49ab: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2994;

    // 0x140ae49af: sub rcx, rdx
    rcx = t256;

    // 0x140ae49bc: add rax, rcx
    rax = t257;

    // 0x140ae49c3: add rax, rdx
    rax = v9225;

    // 0x140ae49c6: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2915;

    // 0x140ae49cd: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v4381;

    // 0x140ae49d4: sub rdi, rsi
    rdi = v9257;

    // 0x140ae49d7: mov r8, qword ptr [rbp - 0x160]
    r8 = v2934;

    // 0x140ae49de: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v4368;

    // 0x140ae49e5: sbb r8, rdx
    r8 = v9269;

    // 0x140ae49e8: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v4117;

    // 0x140ae49f7: add rdi, rsi
    rdi = v9259;

    // 0x140ae4a00: mov r9, qword ptr [rbp - 0x148]
    r9 = v4051;

    // 0x140ae4a13: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v4394;

    // 0x140ae4a1a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6484;

    // 0x140ae4a21: sub r13, r10
    r13 = t258;

    // 0x140ae4a26: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6759;

    // 0x140ae4a3e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7362;

    // 0x140ae4a45: lea rcx, [rdx + rcx + 0x847ec]
    rcx = t259;

    // 0x140ae4a51: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x140ae4a5c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7592;

    // 0x140ae4a68: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7645;

    // 0x140ae4a74: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7621;

    // 0x140ae4a80: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7862;

    // 0x140ae4a8c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7914;

    // 0x140ae4a98: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7939;

    // 0x140ae4aac: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8341;

    // 0x140ae4ab8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8394;

    // 0x140ae4ac7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8467;

    // 0x140ae4aff: mov eax, dword ptr [rbp - 0x58]
    rax = t260;

    // 0x140ae4b02: or al, byte ptr [rbp - 0x5c]
    rax = t261;

    // 0x140ae4b05: mov edi, dword ptr [rbp - 0x150]
    rdi = t262;

    // 0x140ae4b0b: or dil, bl
    rdi = t263;

    // 0x140ae4b0e: or dil, al
    rdi = t264;

    // 0x140ae4b11: and dil, r9b
    rdi = t265;

    // 0x140ae4b14: mov eax, dword ptr [rbp - 0x14c]
    rax = t120;

    // 0x140ae4b1a: and al, dil
    rax = t266;

    // 0x140ae4b1d: movzx eax, al
    rax = t267;

    // 0x140ae4b20: and eax, esi
    rax = t268;

    // 0x140ae4b22: or rax, qword ptr [rbp - 0x68]
    rax = v9625;

    // 0x140ae4b26: imul rax, r13
    rax = t269;

    // 0x140ae4b2a: add rax, r10
    rax = t270;

    // 0x140ae4b35: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6629;

    // 0x140ae4b3c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6922;

    // 0x140ae4b43: sub rdi, rsi
    rdi = t271;

    // 0x140ae4b50: add rax, rdi
    rax = t272;

    // 0x140ae4b53: imul rax, qword ptr [rbp - 0x90]
    rax = t273;

    // 0x140ae4b5b: add rax, rsi
    rax = t274;

    // 0x140ae4b68: sub rsi, rax
    rsi = t275;

    // 0x140ae4b70: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7111;

    // 0x140ae4b77: sub rdi, rax
    rdi = t276;

    // 0x140ae4b7a: sub rdi, rsi
    rdi = v9712;

    // 0x140ae4b7d: mov r8, rdi
    r8 = v9720;

    // 0x140ae4b8a: add rdi, r8
    rdi = t277;

    // 0x140ae4b95: add rax, qword ptr [rbp - 0x158]
    rax = t278;

    // 0x140ae4b9c: add rax, rsi
    rax = v9744;

    // 0x140ae4ba9: add rsi, rax
    rsi = t279;

    // 0x140ae4bac: add rsi, rdi
    rsi = v9762;

    // 0x140ae4bb7: mov rax, qword ptr [rbp - 0x80]
    rax = v6781;

    // 0x140ae4bd7: add rax, rsi
    rax = v9801;

    // 0x140ae4bda: imul rax, qword ptr [rbp - 0x10]
    rax = v9803;

    // 0x140ae4bef: imul rdi, qword ptr [rbp - 0x20]
    rdi = t280;

    // 0x140ae4bf4: sub rsi, rdi
    rsi = t281;

    // 0x140ae4c01: add r8, rsi
    r8 = t282;

    // 0x140ae4c0c: sub rsi, r8
    rsi = v9837;

    // 0x140ae4c19: add r9, rsi
    r9 = t283;

    // 0x140ae4c24: add rdx, qword ptr [rbp - 0x50]
    rdx = v4303;

    // 0x140ae4c2b: add rdx, rdi
    rdx = t284;

    // 0x140ae4c2e: add rdx, r8
    rdx = v9897;

    // 0x140ae4c31: add rdx, r9
    rdx = v9905;

    // 0x140ae4c3e: add rax, rdx
    rax = t285;

    // 0x140ae4c41: add rax, qword ptr [rbp - 0x48]
    rax = t286;

    // 0x140ae4c4c: pop rbp
    rbp = v2057;

    // 0x14047ae60: mov rsp, r12
    rsp = v9379;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9392;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9431;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9444;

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
    r9 = v8242;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9481;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9494;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9507;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9196;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9208;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9249;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9643;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047ae70: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x14044206e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a97ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a97fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ae34d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ae34ea: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x140ae3505: cmp r9, rax
    *(bytes<0>*)<sym> = 0xef0ae09c30458ea6;

    // 0x140ae350e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x140ae354b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x140ae356b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x56;
    *(uint8_t*)0x7fff001fecce = 0xc1;
    *(uint8_t*)0x7fff001feccd = 0x97;
    *(uint8_t*)0x7fff001feccc = 0x7a;
    *(uint8_t*)0x7fff001feccb = 0x11;
    *(uint8_t*)0x7fff001fecca = 0x66;
    *(uint8_t*)0x7fff001fecc9 = 0x2c;
    *(uint64_t*)0x7fff001fecc8 = v2915;

    // 0x140ae3576: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v2934;

    // 0x140ae358f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1d27e913cc37aaa7;

    // 0x140ae3592: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ae35a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfc508d5e889f6ab9;

    // 0x140ae361f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x140ae3637: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t378;
    *(uint8_t*)0x7fff001fedee = t379;
    *(uint8_t*)0x7fff001feded = t380;
    *(uint8_t*)0x7fff001fedec = t381;
    *(uint8_t*)0x7fff001fedeb = t382;
    *(uint8_t*)0x7fff001fedea = t383;
    *(uint8_t*)0x7fff001fede9 = t384;
    *(uint64_t*)0x7fff001fede8 = v2994;

    // 0x140ae3660: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t385;
    *(uint8_t*)0x7fff001fed2e = t386;
    *(uint8_t*)0x7fff001fed2d = t387;
    *(uint8_t*)0x7fff001fed2c = t388;
    *(uint8_t*)0x7fff001fed2b = t389;
    *(uint8_t*)0x7fff001fed2a = t390;
    *(uint8_t*)0x7fff001fed29 = t391;
    *(uint64_t*)0x7fff001fed28 = v3090;

    // 0x140ae3674: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t392;
    *(uint8_t*)0x7fff001fed26 = t393;
    *(uint8_t*)0x7fff001fed25 = t394;
    *(uint8_t*)0x7fff001fed24 = t395;
    *(uint8_t*)0x7fff001fed23 = t396;
    *(uint8_t*)0x7fff001fed22 = t397;
    *(uint8_t*)0x7fff001fed21 = t398;
    *(uint64_t*)0x7fff001fed20 = v3224;

    // 0x140ae3720: cmp r14, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x140ae3727: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v3439;

    // 0x140ae3731: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint32_t*)0x7fff001fedd4 = t401;

    // 0x140ae3740: cmp rdi, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x140ae3746: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3478;

    // 0x140ae375b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t403;
    *(uint8_t*)0x7fff001fecfe = t404;
    *(uint8_t*)0x7fff001fecfd = t405;
    *(uint8_t*)0x7fff001fecfc = t406;
    *(uint8_t*)0x7fff001fecfb = t407;
    *(uint8_t*)0x7fff001fecfa = t408;
    *(uint8_t*)0x7fff001fecf9 = t409;
    *(uint64_t*)0x7fff001fecf8 = v3301;

    // 0x140ae3784: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t410;
    *(uint8_t*)0x7fff001fed36 = t411;
    *(uint8_t*)0x7fff001fed35 = t412;
    *(uint8_t*)0x7fff001fed34 = t413;
    *(uint8_t*)0x7fff001fed33 = t414;
    *(uint8_t*)0x7fff001fed32 = t415;
    *(uint8_t*)0x7fff001fed31 = t416;
    *(uint64_t*)0x7fff001fed30 = v3386;

    // 0x140ae379d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t417;
    *(uint8_t*)0x7fff001fed46 = t418;
    *(uint8_t*)0x7fff001fed45 = t419;
    *(uint8_t*)0x7fff001fed44 = t420;
    *(uint8_t*)0x7fff001fed43 = t421;
    *(uint8_t*)0x7fff001fed42 = t422;
    *(uint8_t*)0x7fff001fed41 = t423;
    *(uint64_t*)0x7fff001fed40 = v3584;

    // 0x140ae37a7: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t424;
    *(uint32_t*)0x7fff001fedd8 = t425;

    // 0x140ae37e8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t426;
    *(uint8_t*)0x7fff001fed5e = t427;
    *(uint8_t*)0x7fff001fed5d = t428;
    *(uint8_t*)0x7fff001fed5c = t429;
    *(uint8_t*)0x7fff001fed5b = t430;
    *(uint8_t*)0x7fff001fed5a = t431;
    *(uint8_t*)0x7fff001fed59 = t432;
    *(uint64_t*)0x7fff001fed58 = v3678;

    // 0x140ae37f3: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = t433;
    *(uint32_t*)0x7fff001fece0 = t434;

    // 0x140ae3870: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v3705;

    // 0x140ae3899: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t442;
    *(uint8_t*)0x7fff001fed66 = t443;
    *(uint8_t*)0x7fff001fed65 = t444;
    *(uint8_t*)0x7fff001fed64 = t445;
    *(uint8_t*)0x7fff001fed63 = t446;
    *(uint8_t*)0x7fff001fed62 = t447;
    *(uint8_t*)0x7fff001fed61 = t448;
    *(uint64_t*)0x7fff001fed60 = v3794;

    // 0x140ae38f6: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v4000;

    // 0x140ae38fd: mov dword ptr [rbp - 0x54], r13d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x140ae3901: or edi, r13d
    *(bytes<0>*)<sym> = t449;

    // 0x140ae3904: mov ebx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t401;

    // 0x140ae390a: or r10d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t450;

    // 0x140ae390e: or r10d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x140ae3915: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4051;

    // 0x140ae391f: and r10d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x140ae3930: mov edx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x140ae3932: or edx, r9d
    *(bytes<0>*)<sym> = t454;

    // 0x140ae393b: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4117;

    // 0x140ae3942: movzx ecx, cl
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x140ae3945: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = t457;
    *(uint8_t*)0x7fff001fece6 = t458;
    *(uint8_t*)0x7fff001fece5 = t459;
    *(uint8_t*)0x7fff001fece4 = v4135;
    *(uint32_t*)0x7fff001fece4 = v4136;

    // 0x140ae394b: and r10d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x140ae397d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t461;
    *(uint8_t*)0x7fff001fec96 = t462;
    *(uint8_t*)0x7fff001fec95 = t463;
    *(uint8_t*)0x7fff001fec94 = t464;
    *(uint8_t*)0x7fff001fec93 = t465;
    *(uint8_t*)0x7fff001fec92 = t466;
    *(uint8_t*)0x7fff001fec91 = t467;
    *(uint64_t*)0x7fff001fec90 = v4175;

    // 0x140ae3991: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v4198;

    // 0x140ae39af: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xe5;
    *(uint8_t*)0x7fff001fecde = 0xbe;
    *(uint8_t*)0x7fff001fecdd = 0x65;
    *(uint8_t*)0x7fff001fecdc = 0xe5;
    *(uint8_t*)0x7fff001fecdb = 0xb1;
    *(uint8_t*)0x7fff001fecda = 0x46;
    *(uint8_t*)0x7fff001fecd9 = 0x83;
    *(uint64_t*)0x7fff001fecd8 = v4223;

    // 0x140ae39bb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t475;
    *(uint8_t*)0x7fff001fec9e = t476;
    *(uint8_t*)0x7fff001fec9d = t477;
    *(uint8_t*)0x7fff001fec9c = t478;
    *(uint8_t*)0x7fff001fec9b = t479;
    *(uint8_t*)0x7fff001fec9a = t480;
    *(uint8_t*)0x7fff001fec99 = t481;
    *(uint64_t*)0x7fff001fec98 = v4236;

    // 0x140ae39c7: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4249;

    // 0x140ae39d3: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4262;

    // 0x140ae39df: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t482;
    *(uint8_t*)0x7fff001fed3e = t483;
    *(uint8_t*)0x7fff001fed3d = t484;
    *(uint8_t*)0x7fff001fed3c = t485;
    *(uint8_t*)0x7fff001fed3b = t486;
    *(uint8_t*)0x7fff001fed3a = t487;
    *(uint8_t*)0x7fff001fed39 = t488;
    *(uint64_t*)0x7fff001fed38 = v4275;

    // 0x140ae39f6: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4290;

    // 0x140ae3a05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4303;

    // 0x140ae3a11: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t489;
    *(uint8_t*)0x7fff001fec7e = t490;
    *(uint8_t*)0x7fff001fec7d = t491;
    *(uint8_t*)0x7fff001fec7c = t492;
    *(uint8_t*)0x7fff001fec7b = t493;
    *(uint8_t*)0x7fff001fec7a = t494;
    *(uint8_t*)0x7fff001fec79 = t495;
    *(uint64_t*)0x7fff001fec78 = v4316;

    // 0x140ae3a20: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t496;
    *(uint8_t*)0x7fff001fec6e = t497;
    *(uint8_t*)0x7fff001fec6d = t498;
    *(uint8_t*)0x7fff001fec6c = t499;
    *(uint8_t*)0x7fff001fec6b = t500;
    *(uint8_t*)0x7fff001fec6a = t501;
    *(uint8_t*)0x7fff001fec69 = t502;
    *(uint64_t*)0x7fff001fec68 = v4329;

    // 0x140ae3a2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t503;
    *(uint8_t*)0x7fff001fedbe = t504;
    *(uint8_t*)0x7fff001fedbd = t505;
    *(uint8_t*)0x7fff001fedbc = t506;
    *(uint8_t*)0x7fff001fedbb = t507;
    *(uint8_t*)0x7fff001fedba = t508;
    *(uint8_t*)0x7fff001fedb9 = t509;
    *(uint64_t*)0x7fff001fedb8 = v4342;

    // 0x140ae3a3b: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t510;
    *(uint8_t*)0x7fff001fec66 = t511;
    *(uint8_t*)0x7fff001fec65 = t512;
    *(uint8_t*)0x7fff001fec64 = t513;
    *(uint8_t*)0x7fff001fec63 = t514;
    *(uint8_t*)0x7fff001fec62 = t515;
    *(uint8_t*)0x7fff001fec61 = t516;
    *(uint64_t*)0x7fff001fec60 = v4355;

    // 0x140ae3a4a: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4368;

    // 0x140ae3a59: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4381;

    // 0x140ae3a68: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t517;
    *(uint8_t*)0x7fff001fec46 = t518;
    *(uint8_t*)0x7fff001fec45 = t519;
    *(uint8_t*)0x7fff001fec44 = t520;
    *(uint8_t*)0x7fff001fec43 = t521;
    *(uint8_t*)0x7fff001fec42 = t522;
    *(uint8_t*)0x7fff001fec41 = t523;
    *(uint64_t*)0x7fff001fec40 = v4394;

    // 0x140ae3aae: movups xmmword ptr [r8 + r10], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff56c1977a11662c44;

    // 0x140ae3ab7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4505;

    // 0x140ae3ae4: cmp rdx, rdi
    *(bytes<0>*)<sym> = t524;

    // 0x140ae3ae7: mov edi, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x140ae3aea: adc edi, 0
    *(bytes<0>*)<sym> = t526;

    // 0x140ae3b0c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x42;
    *(uint8_t*)0x7fff001fec76 = 0xe5;
    *(uint8_t*)0x7fff001fec75 = 0xf;
    *(uint8_t*)0x7fff001fec74 = 0x37;
    *(uint8_t*)0x7fff001fec73 = 0xef;
    *(uint8_t*)0x7fff001fec72 = 0x40;
    *(uint8_t*)0x7fff001fec71 = 0x30;
    *(uint64_t*)0x7fff001fec70 = v4609;

    // 0x140ae3b26: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4636;

    // 0x140ae3b58: cmp rsi, r8
    *(bytes<0>*)<sym> = t527;

    // 0x140ae3b5b: adc r15d, 0
    *(bytes<0>*)<sym> = t528;

    // 0x140ae3b66: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t529;
    *(uint8_t*)0x7fff001fee0e = t530;
    *(uint8_t*)0x7fff001fee0d = t531;
    *(uint8_t*)0x7fff001fee0c = t532;
    *(uint8_t*)0x7fff001fee0b = t533;
    *(uint8_t*)0x7fff001fee0a = t534;
    *(uint8_t*)0x7fff001fee09 = t535;
    *(uint64_t*)0x7fff001fee08 = v4727;

    // 0x140ae3b77: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x1d27e913cc37aaa8;

    // 0x140ae3b88: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint8_t*)0x7fff001fee23 = t540;
    *(uint8_t*)0x7fff001fee22 = t541;
    *(uint8_t*)0x7fff001fee21 = t542;
    *(uint64_t*)0x7fff001fee20 = v4774;

    // 0x140ae3ba0: cmp rcx, rax
    *(bytes<0>*)<sym> = t543;

    // 0x140ae3ba7: adc r11d, 0
    *(bytes<0>*)<sym> = t544;

    // 0x140ae3bab: mov qword ptr [rdi + r10], rax
    *(uint64_t*)0x7fff001fecb0 = v4814;

    // 0x140ae3bea: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x56;
    *(uint8_t*)0x7fff001fec86 = 0x40;
    *(uint8_t*)0x7fff001fec85 = 0x58;
    *(uint8_t*)0x7fff001fec84 = 0x86;
    *(uint8_t*)0x7fff001fec83 = 0xc;
    *(uint8_t*)0x7fff001fec82 = 0x66;
    *(uint8_t*)0x7fff001fec81 = 0x33;
    *(uint64_t*)0x7fff001fec80 = v4880;

    // 0x140ae3c0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x140ae3c6a: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5029;

    // 0x140ae3c8b: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4762;

    // 0x140ae3cc3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5145;

    // 0x140ae3d03: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5218;

    // 0x140ae3d11: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5241;

    // 0x140ae3d1f: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v5264;

    // 0x140ae3d3c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfc508d5e889f6aba;

    // 0x140ae3d45: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5304;

    // 0x140ae3d7e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5359;

    // 0x140ae3d8f: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x6b;
    *(uint8_t*)0x7fff001fed16 = 0x8a;
    *(uint8_t*)0x7fff001fed15 = 0x28;
    *(uint8_t*)0x7fff001fed14 = 0xc6;
    *(uint8_t*)0x7fff001fed13 = 0xa2;
    *(uint8_t*)0x7fff001fed12 = 0x1d;
    *(uint8_t*)0x7fff001fed11 = 0x1d;
    *(uint64_t*)0x7fff001fed10 = v5294;

    // 0x140ae3dbd: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5452;

    // 0x140ae3def: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x140ae3e04: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5535;

    // 0x140ae3e38: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5592;

    // 0x140ae3e4c: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5612;

    // 0x140ae3e83: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3e8c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3efe: cmp qword ptr [rbp - 0xa8], r14
    *(bytes<0>*)<sym> = v5535;

    // 0x140ae3f0f: cmp r14, r8
    *(bytes<0>*)<sym> = v5881;

    // 0x140ae3f19: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f2a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f55: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f6f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x56;
    *(uint8_t*)0x7fff001fed8e = 0xc1;
    *(uint8_t*)0x7fff001fed8d = 0x97;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0x11;
    *(uint8_t*)0x7fff001fed8a = 0x66;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v6012;

    // 0x140ae3f84: mov qword ptr [r10 + r13], r8
    *(uint64_t*)0x7fff001fecb0 = v6012;

    // 0x140ae3f93: mov qword ptr [r10 + r13], r8
    *(uint8_t*)0x7fff001fecb7 = 0x89;
    *(uint8_t*)0x7fff001fecb6 = 0x3f;
    *(uint8_t*)0x7fff001fecb5 = 0x96;
    *(uint8_t*)0x7fff001fecb4 = 0x85;
    *(uint8_t*)0x7fff001fecb3 = 0x5d;
    *(uint8_t*)0x7fff001fecb2 = 0x51;
    *(uint8_t*)0x7fff001fecb1 = 0xcd;
    *(uint64_t*)0x7fff001fecb0 = v6040;

    // 0x140ae3fa9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x89;
    *(uint8_t*)0x7fff001fedc6 = 0x3f;
    *(uint8_t*)0x7fff001fedc5 = 0x96;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x51;
    *(uint8_t*)0x7fff001fedc1 = 0xcd;
    *(uint64_t*)0x7fff001fedc0 = v6059;

    // 0x140ae3fcc: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae4008: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v6178;

    // 0x140ae40af: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t545;
    *(uint8_t*)0x7fff001fed9e = t546;
    *(uint8_t*)0x7fff001fed9d = t547;
    *(uint8_t*)0x7fff001fed9c = t548;
    *(uint8_t*)0x7fff001fed9b = t549;
    *(uint8_t*)0x7fff001fed9a = t550;
    *(uint8_t*)0x7fff001fed99 = t551;
    *(uint64_t*)0x7fff001fed98 = v6357;

    // 0x140ae4160: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x89;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0x96;
    *(uint8_t*)0x7fff001fed7c = 0x85;
    *(uint8_t*)0x7fff001fed7b = 0x5d;
    *(uint8_t*)0x7fff001fed7a = 0x51;
    *(uint8_t*)0x7fff001fed79 = 0xcd;
    *(uint64_t*)0x7fff001fed78 = v6484;

    // 0x140ae4199: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x4e;
    *(uint8_t*)0x7fff001fed6e = 0xb1;
    *(uint8_t*)0x7fff001fed6d = 0xc1;
    *(uint8_t*)0x7fff001fed6c = 0x21;
    *(uint8_t*)0x7fff001fed6b = 0xd2;
    *(uint8_t*)0x7fff001fed6a = 0xcd;
    *(uint8_t*)0x7fff001fed69 = 0x17;
    *(uint64_t*)0x7fff001fed68 = v6629;

    // 0x140ae41b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0x7f;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0xd5;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xaf;
    *(uint8_t*)0x7fff001fed71 = 0xa4;
    *(uint64_t*)0x7fff001fed70 = v6664;

    // 0x140ae41f0: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6293;

    // 0x140ae420b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x91;
    *(uint8_t*)0x7fff001fed86 = 0x13;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0xc;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0xf9;
    *(uint8_t*)0x7fff001fed81 = 0x55;
    *(uint64_t*)0x7fff001fed80 = v6759;

    // 0x140ae421c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6781;

    // 0x140ae422c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6807;

    // 0x140ae4251: movzx eax, cl
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x140ae425b: and r13d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x140ae4292: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t555;
    *(uint8_t*)0x7fff001fed26 = t556;
    *(uint8_t*)0x7fff001fed25 = t557;
    *(uint8_t*)0x7fff001fed24 = t558;
    *(uint8_t*)0x7fff001fed23 = t559;
    *(uint8_t*)0x7fff001fed22 = t560;
    *(uint8_t*)0x7fff001fed21 = t561;
    *(uint64_t*)0x7fff001fed20 = v6922;

    // 0x140ae42b3: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t562;
    *(uint8_t*)0x7fff001feda6 = t563;
    *(uint8_t*)0x7fff001feda5 = t564;
    *(uint8_t*)0x7fff001feda4 = t565;
    *(uint8_t*)0x7fff001feda3 = t566;
    *(uint8_t*)0x7fff001feda2 = t567;
    *(uint8_t*)0x7fff001feda1 = t568;
    *(uint64_t*)0x7fff001feda0 = v6864;

    // 0x140ae42dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7014;

    // 0x140ae433d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t569;
    *(uint8_t*)0x7fff001fed2e = t570;
    *(uint8_t*)0x7fff001fed2d = t571;
    *(uint8_t*)0x7fff001fed2c = t572;
    *(uint8_t*)0x7fff001fed2b = t573;
    *(uint8_t*)0x7fff001fed2a = t574;
    *(uint8_t*)0x7fff001fed29 = t575;
    *(uint64_t*)0x7fff001fed28 = v7111;

    // 0x140ae43a5: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7093;

    // 0x140ae43d3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7294;

    // 0x140ae43f8: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7168;

    // 0x140ae4402: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t576;
    *(uint8_t*)0x7fff001fed46 = t577;
    *(uint8_t*)0x7fff001fed45 = t578;
    *(uint8_t*)0x7fff001fed44 = t579;
    *(uint8_t*)0x7fff001fed43 = t580;
    *(uint8_t*)0x7fff001fed42 = t581;
    *(uint8_t*)0x7fff001fed41 = t582;
    *(uint64_t*)0x7fff001fed40 = v7362;

    // 0x140ae4468: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7521;

    // 0x140ae4479: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t583;
    *(uint8_t*)0x7fff001fee16 = t584;
    *(uint8_t*)0x7fff001fee15 = t585;
    *(uint8_t*)0x7fff001fee14 = t586;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v7539;

    // 0x140ae4490: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t587;
    *(uint8_t*)0x7fff001fed5e = t588;
    *(uint8_t*)0x7fff001fed5d = t589;
    *(uint8_t*)0x7fff001fed5c = t590;
    *(uint8_t*)0x7fff001fed5b = t591;
    *(uint8_t*)0x7fff001fed5a = t592;
    *(uint8_t*)0x7fff001fed59 = t593;
    *(uint64_t*)0x7fff001fed58 = v7592;

    // 0x140ae44b3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7621;

    // 0x140ae44c4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7645;

    // 0x140ae4537: and r10d, 0x3592299
    *(bytes<0>*)<sym> = t594;

    // 0x140ae453e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t595;

    // 0x140ae4541: adc eax, 0
    *(bytes<0>*)<sym> = t596;

    // 0x140ae4547: cmp rsi, r15
    *(bytes<0>*)<sym> = t597;

    // 0x140ae454a: sbb eax, r10d
    *(bytes<0>*)<sym> = t598;

    // 0x140ae454d: add eax, 0x3ac914c
    *(bytes<0>*)<sym> = t599;

    // 0x140ae456c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v7862;

    // 0x140ae459e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v7914;

    // 0x140ae45b4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7939;

    // 0x140ae45f0: or ebx, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x140ae45f3: cmp rsi, rdi
    *(bytes<0>*)<sym> = t608;

    // 0x140ae45f6: adc eax, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x140ae45fc: cmp rsi, rdx
    *(bytes<0>*)<sym> = t610;

    // 0x140ae45ff: sbb eax, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140ae4615: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x5d;
    *(uint8_t*)0x7fff001fee02 = 0x51;
    *(uint8_t*)0x7fff001fee01 = 0xcd;
    *(uint64_t*)0x7fff001fee00 = v8072;

    // 0x140ae464b: cmp r10, r8
    *(bytes<0>*)<sym> = 0xffffffc55d51cdb4;

    // 0x140ae4658: cmp r10, r9
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140ae46bb: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7581;

    // 0x140ae46c2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t612;
    *(uint8_t*)0x7fff001fee1e = t613;
    *(uint8_t*)0x7fff001fee1d = t614;
    *(uint8_t*)0x7fff001fee1c = t615;
    *(uint8_t*)0x7fff001fee1b = t616;
    *(uint8_t*)0x7fff001fee1a = t617;
    *(uint8_t*)0x7fff001fee19 = t618;
    *(uint64_t*)0x7fff001fee18 = v8341;

    // 0x140ae46ec: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t619;
    *(uint8_t*)0x7fff001fedae = t620;
    *(uint8_t*)0x7fff001fedad = t621;
    *(uint8_t*)0x7fff001fedac = t622;
    *(uint8_t*)0x7fff001fedab = t623;
    *(uint8_t*)0x7fff001fedaa = t624;
    *(uint8_t*)0x7fff001feda9 = t625;
    *(uint64_t*)0x7fff001feda8 = v8394;

    // 0x140ae4722: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v8467;

    // 0x140ae4786: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t633;
    *(uint8_t*)0x7fff001fedbe = t634;
    *(uint8_t*)0x7fff001fedbd = t635;
    *(uint8_t*)0x7fff001fedbc = t636;
    *(uint8_t*)0x7fff001fedbb = t637;
    *(uint8_t*)0x7fff001fedba = t638;
    *(uint8_t*)0x7fff001fedb9 = t639;
    *(uint64_t*)0x7fff001fedb8 = v8558;

    // 0x140ae4866: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa7218f18e6bc4317;

    // 0x140ae4959: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae4a4d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t640;
    *(uint8_t*)0x7fff001fedee = t641;
    *(uint8_t*)0x7fff001feded = t642;
    *(uint8_t*)0x7fff001fedec = t643;
    *(uint8_t*)0x7fff001fedeb = t644;
    *(uint8_t*)0x7fff001fedea = t645;
    *(uint8_t*)0x7fff001fede9 = t646;
    *(uint64_t*)0x7fff001fede8 = v9366;

    // 0x140ae4a58: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v9366;

    // 0x140ae4a63: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v9392;

    // 0x140ae4a6f: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9405;

    // 0x140ae4a7b: mov qword ptr [r12 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9418;

    // 0x140ae4a87: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t654;
    *(uint8_t*)0x7fff001fee76 = t655;
    *(uint8_t*)0x7fff001fee75 = t656;
    *(uint8_t*)0x7fff001fee74 = t657;
    *(uint8_t*)0x7fff001fee73 = t658;
    *(uint8_t*)0x7fff001fee72 = t659;
    *(uint8_t*)0x7fff001fee71 = t660;
    *(uint64_t*)0x7fff001fee70 = v9431;

    // 0x140ae4a93: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9444;

    // 0x140ae4a9c: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9457;

    // 0x140ae4aa4: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t661;
    *(uint8_t*)0x7fff001fef2e = t662;
    *(uint8_t*)0x7fff001fef2d = t663;
    *(uint8_t*)0x7fff001fef2c = t664;
    *(uint8_t*)0x7fff001fef2b = t665;
    *(uint8_t*)0x7fff001fef2a = t666;
    *(uint8_t*)0x7fff001fef29 = t667;
    *(uint64_t*)0x7fff001fef28 = v8242;

    // 0x140ae4ab0: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t668;
    *(uint8_t*)0x7fff001fef36 = t669;
    *(uint8_t*)0x7fff001fef35 = t670;
    *(uint8_t*)0x7fff001fef34 = t671;
    *(uint8_t*)0x7fff001fef33 = t672;
    *(uint8_t*)0x7fff001fef32 = t673;
    *(uint8_t*)0x7fff001fef31 = t674;
    *(uint64_t*)0x7fff001fef30 = v9481;

    // 0x140ae4abf: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t675;
    *(uint8_t*)0x7fff001fef3e = t676;
    *(uint8_t*)0x7fff001fef3d = t677;
    *(uint8_t*)0x7fff001fef3c = t678;
    *(uint8_t*)0x7fff001fef3b = t679;
    *(uint8_t*)0x7fff001fef3a = t680;
    *(uint8_t*)0x7fff001fef39 = t681;
    *(uint64_t*)0x7fff001fef38 = v9494;

    // 0x140ae4acb: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t682;
    *(uint8_t*)0x7fff001fef46 = t683;
    *(uint8_t*)0x7fff001fef45 = t684;
    *(uint8_t*)0x7fff001fef44 = t685;
    *(uint8_t*)0x7fff001fef43 = t686;
    *(uint8_t*)0x7fff001fef42 = t687;
    *(uint8_t*)0x7fff001fef41 = t688;
    *(uint64_t*)0x7fff001fef40 = v9507;

    // 0x140ae4ad3: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t689;
    *(uint8_t*)0x7fff001fef66 = t690;
    *(uint8_t*)0x7fff001fef65 = t691;
    *(uint8_t*)0x7fff001fef64 = t692;
    *(uint8_t*)0x7fff001fef63 = t693;
    *(uint8_t*)0x7fff001fef62 = t694;
    *(uint8_t*)0x7fff001fef61 = t695;
    *(uint64_t*)0x7fff001fef60 = v9196;

    // 0x140ae4adb: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t696;
    *(uint8_t*)0x7fff001fef96 = t697;
    *(uint8_t*)0x7fff001fef95 = t698;
    *(uint8_t*)0x7fff001fef94 = t699;
    *(uint8_t*)0x7fff001fef93 = t700;
    *(uint8_t*)0x7fff001fef92 = t701;
    *(uint8_t*)0x7fff001fef91 = t702;
    *(uint64_t*)0x7fff001fef90 = v9208;

    // 0x140ae4ae3: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t703;
    *(uint8_t*)0x7fff001fef9e = t704;
    *(uint8_t*)0x7fff001fef9d = t705;
    *(uint8_t*)0x7fff001fef9c = t706;
    *(uint8_t*)0x7fff001fef9b = t707;
    *(uint8_t*)0x7fff001fef9a = t708;
    *(uint8_t*)0x7fff001fef99 = t709;
    *(uint64_t*)0x7fff001fef98 = v9249;

    // 0x140ae4aeb: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9299;

    // 0x140ae4af3: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9291;

    // 0x140ae4aff: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t425;

    // 0x140ae4b05: mov edi, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t434;

    // 0x140ae4b1d: movzx eax, al
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x140ae4b20: and eax, esi
    *(bytes<0>*)<sym> = t712;

    // 0x140ae4b2d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v9643;

    // 0x140ae4baf: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v9770;

    // 0x14047ae63: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14047ae68;

    // 0x14047ae70: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x14047ae74;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t766;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t766;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t767;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t767;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t768;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t768;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t769;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t769;
```
