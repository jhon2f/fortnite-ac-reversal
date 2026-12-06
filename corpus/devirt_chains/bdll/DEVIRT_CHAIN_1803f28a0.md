# Devirtualized pseudocode — chain bdll_1803f28a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f28a0` |
| seed | `0xa4aebee738a66422` |
| insns_emulated | `4000` |
| expected_insns | `661` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9b138b83e11e090b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1519 |
| raw mem_writes | 6798 |
| stmts after lifting | 3821 |
| constant-only writes before fold | 1946 |
| constant-only writes after fold  | 1946 |
| byte-stores coalesced | 216 |
| stmts killed by DCE | 1384 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0xd718a7e530978a0
   rcx = 0x33a3faa917cdaee4
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0x9b138b83e11e090d
```

## CSE common sub-expressions

```
    t1 = (v2835 ^ v2833)
    t2 = (v2837 * v2833)
    t3 = (v2848 >> 0x3c)
    t4 = (v2857 >> 0x20)
    t5 = (v2859 >> (zext<64>(extract<7:0>(v2850)) & 0x3f))
    t6 = (v2875 ^ v2873)
    t7 = (v2877 * v2873)
    t8 = (v2888 >> 0x3c)
    t9 = (v2897 >> 0x20)
   t10 = (v2899 >> (zext<64>(extract<7:0>(v2890)) & 0x3f))
   t11 = (v2866 ^ v2844)
   t12 = (v2913 * v2833)
   t13 = (v2906 ^ v2884)
   t14 = (v2924 * v2873)
   t15 = (v2920 ^ v2931)
   t16 = (v2942 + v2935)
   t17 = (v2954 ^ v2952)
   t18 = (v2956 * v2952)
   t19 = (v2967 >> 0x3c)
   t20 = (v2976 >> 0x20)
   t21 = (v2978 >> (zext<64>(extract<7:0>(v2969)) & 0x3f))
   t22 = (v2985 ^ v2963)
   t23 = (v2992 * v2952)
   t24 = (v2999 ^ v2931)
   t25 = (v3010 ^ v3003)
   t26 = (v3021 ^ v3019)
   t27 = (v3023 * v3019)
   t28 = (v3034 >> 0x3c)
   t29 = (v3043 >> 0x20)
   t30 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t31 = (v3052 ^ v3030)
   t32 = (v3059 * v3019)
   t33 = (v3066 ^ v2931)
   t34 = (v3077 ^ v3070)
   t35 = (v3079 | v3012)
   t36 = concat(0x0, ((v3098 == 1) ? 0x1 : 0x0))
   t37 = (v2829 ^ v3102)
   t38 = (v3104 * v3102)
   t39 = (v3115 >> 0x3c)
   t40 = (v3124 >> 0x20)
   t41 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t42 = (v3133 ^ v3111)
   t43 = (v3140 * v3102)
   t44 = (v3147 ^ v2931)
   t45 = concat(0x0, ((v3166 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3172)
   t47 = (v2944 * v3173)
   t48 = (v3256 ^ v3254)
   t49 = (v3260 * v3254)
   t50 = (v3271 >> 0x3c)
   t51 = (v3280 >> 0x20)
   t52 = (v3282 >> (zext<64>(extract<7:0>(v3273)) & 0x3f))
   t53 = (v3252 - v3191)
   t54 = (v3289 ^ v3267)
   t55 = (v3308 * v3254)
   t56 = (v3321 ^ v3319)
   t57 = (v3323 * v3319)
   t58 = (v3334 >> 0x3c)
   t59 = (v3343 >> 0x20)
   t60 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t61 = (v3352 ^ v3330)
   t62 = (v3359 * v3319)
   t63 = (v3366 ^ v3315)
   t64 = (v3379 ^ v3377)
   t65 = (v3383 * v3377)
   t66 = (v3394 >> 0x3c)
   t67 = (v3403 >> 0x20)
   t68 = (v3405 >> (zext<64>(extract<7:0>(v3396)) & 0x3f))
   t69 = (v3412 ^ v3370)
   t70 = (v3414 ^ v3390)
   t71 = (v3428 * v3377)
   t72 = (v3435 ^ v3315)
   t73 = (v3446 ^ v3439)
   t74 = (v3448 | v3421)
   t75 = (v3464 ^ v3462)
   t76 = (v3477 * v3462)
   t77 = (v3488 >> 0x3c)
   t78 = (v3497 >> 0x20)
   t79 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t80 = (v3506 ^ v3484)
   t81 = (v3513 * v3462)
   t82 = (v3520 ^ v3315)
   t83 = (v3531 ^ v3524)
   t84 = (v3533 | v3455)
   t85 = concat(0x0, ((v3552 == 1) ? 0x1 : 0x0))
   t86 = (v3560 ^ v3558)
   t87 = (v3562 * v3558)
   t88 = (v3573 >> 0x3c)
   t89 = (v3582 >> 0x20)
   t90 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t91 = zext<?>(v3600)
   t92 = (v3593 ^ v3569)
   t93 = (v3619 * v3558)
   t94 = (v3626 ^ v3315)
   t95 = (v3304 + v3191)
   t96 = (v3656 - v3648)
   t97 = (v3666 + v3658)
   t98 = (v3668 * v3601)
   t99 = (v3676 + v3648)
  t100 = (v3725 ^ v3723)
  t101 = (v3727 * v3723)
  t102 = (v3738 >> 0x3c)
  t103 = (v3747 >> 0x20)
  t104 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
  t105 = (v3756 ^ v3734)
  t106 = (v3772 ^ v3770)
  t107 = (v3774 * v3770)
  t108 = (v3785 >> 0x3c)
  t109 = (v3794 >> 0x20)
  t110 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
  t111 = (v3763 * v3723)
  t112 = (v3803 ^ v3781)
  t113 = (v3814 * v3770)
  t114 = (v3810 ^ v3821)
  t115 = (v3834 ^ v3832)
  t116 = (v3836 * v3832)
  t117 = (v3847 >> 0x3c)
  t118 = (v3856 >> 0x20)
  t119 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
  t120 = (v3872 ^ v3825)
  t121 = (v3865 ^ v3843)
  t122 = (v3894 * v3832)
  t123 = (v3901 ^ v3821)
  t124 = (v3912 ^ v3905)
  t125 = (v3934 ^ v3932)
  t126 = (v3936 * v3932)
  t127 = (v3947 >> 0x3c)
  t128 = (v3956 >> 0x20)
  t129 = (v3958 >> (zext<64>(extract<7:0>(v3949)) & 0x3f))
  t130 = (v3965 ^ v3943)
  t131 = (v3972 * v3932)
  t132 = (v3979 ^ v3821)
  t133 = (v3990 ^ v3983)
  t134 = (v4021 - v3715)
  t135 = (v4048 | v3881)
  t136 = (v4050 | v3999)
  t137 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v4073)
  t139 = (v3591 ^ v4092)
  t140 = (v4094 * v4092)
  t141 = (v4105 >> 0x3c)
  t142 = (v4114 >> 0x20)
  t143 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
  t144 = (v4123 ^ v4101)
  t145 = (v4130 * v4092)
  t146 = (v4137 ^ v3821)
  t147 = (v4141 - v3715)
  t148 = (v4148 - v4044)
  t149 = (v4164 + v4156)
  t150 = (v4166 * v4074)
  t151 = concat(extract<63:8>(v3821), 0x0)
  t152 = (v4044 + v4174)
  t153 = (v4392 + v3715)
  t154 = (v4402 - v4394)
  t155 = (v4617 - v3715)
  t156 = (v4619 - v4044)
  t157 = (v4627 - v4174)
  t158 = (v4651 + v4643)
  t159 = (v4394 + v4661)
  t160 = (v4690 + v4682)
  t161 = (v4775 - v4788)
  t162 = (v4824 * v4809)
  t163 = (v4830 + v4826)
  t164 = (v4842 * v4844)
  t165 = (v4862 | v3874)
  t166 = (v4882 ^ v2053)
  t167 = (v4902 + v4834)
  t168 = (v4925 * v4927)
  t169 = (v4929 + v2234)
  t170 = (v4952 - v4884)
  t171 = concat(extract<63:8>(v4954), 0x0)
  t172 = concat(extract<63:8>(v4954), 0x18)
  t173 = (v4864 | v3914)
  t174 = (v5067 * v4927)
  t175 = (v5077 | v5084)
  t176 = (v5093 + v5069)
  t177 = (v5069 - v5105)
  t178 = (v5117 + v5109)
  t179 = (v5119 * v5127)
  t180 = (v5109 - v5129)
  t181 = (v5152 + v5144)
  t182 = (v5144 - v5162)
  t183 = (v5185 + v5177)
  t184 = (v5187 * v5084)
  t185 = (v5084 | v5075)
  t186 = (v5219 + v4904)
  t187 = (v5086 | v5250)
  t188 = (v5266 + v4912)
  t189 = (v5250 * v5268)
  t190 = (v5226 - v5276)
  t191 = (v5288 + v5280)
  t192 = (v5290 * v5210)
  t193 = (v5371 * v5257)
  t194 = concat(0x8dc66aae315d8f, ((v4998 == 0) ? 0x1 : 0x0))
  t195 = concat(0x8dc66aae315d8f, (((v4998 == 0) ? 0x1 : 0x0) & 0x18))
  t196 = (v5276 + v5298)
  t197 = (v5268 - v5399)
  t198 = (v5367 - v5379)
  t199 = (v5434 + v5426)
  t200 = (v5177 - v5195)
  t201 = (v5456 + v5448)
  t202 = concat(0x0, (((v4998 == 0) ? 0x1 : 0x0) & 0x18))
  t203 = zext<?>(v5478)
  t204 = (v5483 * v4954)
  t205 = (v5490 + v4884)
  t206 = (v5515 * v4775)
  t207 = (v5517 + v4834)
  t208 = (v5521 - v5276)
  t209 = (v5529 - v5298)
  t210 = (v5545 + v4788)
  t211 = (v5555 * v5547)
  t212 = (v5557 + v5399)
  t213 = (v5639 * v5641)
  t214 = (v5670 * v5672)
  t215 = (v5426 + v4599)
  t216 = (v5798 + v5790)
  t217 = (v5810 + v5379)
  t218 = (v5834 + v5826)
  t219 = (v5869 + v3630)
  t220 = (v5904 + v5896)
  t221 = (v5105 + v4933)
  t222 = (v5918 + v5129)
  t223 = (v5926 + v5162)
  t224 = (v5934 + v5195)
  t225 = (v5966 + v5958)
  t226 = (v5968 + v4715)
  t227 = (v6198 * v6196)
  t228 = (v6204 >> 0x20)
  t229 = (v6213 >> 0x3c)
  t230 = (v6206 >> (zext<64>(extract<7:0>(v6215)) & 0x3f))
  t231 = zext<?>(v7214)
  t232 = (v8307 ^ v8305)
  t233 = (v8309 * v8305)
  t234 = (v8320 >> 0x3c)
  t235 = (v8329 >> 0x20)
  t236 = (v8331 >> (zext<64>(extract<7:0>(v8322)) & 0x3f))
  t237 = (v8338 ^ v8316)
  t238 = (v8354 ^ v8352)
  t239 = (v8356 * v8352)
  t240 = (v8367 >> 0x3c)
  t241 = (v8376 >> 0x20)
  t242 = (v8378 >> (zext<64>(extract<7:0>(v8369)) & 0x3f))
  t243 = (v8345 * v8305)
  t244 = (v8385 ^ v8363)
  t245 = (v8396 * v8352)
  t246 = (v8403 ^ v8392)
  t247 = (v8416 ^ v8414)
  t248 = (v8418 * v8414)
  t249 = (v8429 >> 0x3c)
  t250 = (v8438 >> 0x20)
  t251 = (v8440 >> (zext<64>(extract<7:0>(v8431)) & 0x3f))
  t252 = (v8454 ^ v8407)
  t253 = (v8447 ^ v8425)
  t254 = (v8474 * v8414)
  t255 = (v8481 ^ v8392)
  t256 = (v8492 ^ v8485)
  t257 = (v8516 ^ v8514)
  t258 = (v8518 * v8514)
  t259 = (v8529 >> 0x3c)
  t260 = (v8538 >> 0x20)
  t261 = (v8540 >> (zext<64>(extract<7:0>(v8531)) & 0x3f))
  t262 = (v8547 ^ v8525)
  t263 = (v8554 * v8514)
  t264 = (v8561 ^ v8392)
  t265 = (v8572 ^ v8565)
  t266 = (v8636 | v8456)
  t267 = (v8638 | v8581)
  t268 = concat(0x0, ((v8657 == 1) ? 0x1 : 0x0))
  t269 = (v7021 ^ v8661)
  t270 = (v8663 * v8661)
  t271 = (v8674 >> 0x3c)
  t272 = (v8683 >> 0x20)
  t273 = (v8685 >> (zext<64>(extract<7:0>(v8676)) & 0x3f))
  t274 = zext<?>(v8705)
  t275 = (v8692 ^ v8670)
  t276 = (v8724 * v8661)
  t277 = (v8731 ^ v8392)
  t278 = (v8735 - v8742)
  t279 = (v8758 + v8750)
  t280 = (v8760 * v8706)
  t281 = (v8768 + v8742)
  t282 = (v8978 - v8772)
  t283 = (v9191 - v8772)
  t284 = (v9251 + v9201)
  t285 = (v9433 - v9425)
  t286 = (v9635 - v8772)
  t287 = (v9669 + v9661)
  t288 = (v9425 + v7008)
  t289 = (v9695 + v9687)
  t290 = (v9739 | v8619)
  t291 = (v9791 * v9741)
  t292 = (v9799 - v9815)
  t293 = zext<?>(v9920)
  t294 = zext<?>(v9928)
  t295 = zext<?>(v10003)
  t296 = zext<?>(v10006)
  t297 = zext<?>(v10014)
  t298 = (v9931 >> 0x1b)
  t299 = zext<?>(v10036)
  t300 = zext<?>(v10039)
  t301 = zext<?>(v10056)
  t302 = zext<?>(v10059)
  t303 = concat(0x0, (((~(v10076) & ~(v10080)) == 1) ? 0x1 : 0x0))
  t304 = concat(0x0, (((~(v10093) & ~(v10097)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v10101)
  t306 = zext<?>(v10112)
  t307 = zext<?>(v10120)
  t308 = zext<?>(v10129)
  t309 = zext<?>(v10138)
  t310 = (v10130 << 0x1b)
  t311 = (v10167 >> 0x36)
  t312 = zext<?>(v10178)
  t313 = concat(0x0, (((~(v10195) & ~(v10199)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v10203)
  t315 = concat(0x0, ((v10224 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v10228)
  t317 = zext<?>(v10236)
  t318 = concat(0x0, (((~(v10253) & ~(v10257)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v10261)
  t320 = zext<?>(v10270)
  t321 = concat(0x0, ((v10291 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v10295)
  t323 = zext<?>(v10303)
  t324 = zext<?>(v10311)
  t325 = zext<?>(v10320)
  t326 = zext<?>(v10329)
  t327 = zext<?>(v10338)
  t328 = (v10347 & v10153)
  t329 = (v10339 << 0x36)
  t330 = (v10349 | v10356)
  t331 = (v10370 * v10372)
  t332 = -(v10374)
  t333 = (v10404 - v10378)
  t334 = (v10529 * v10372)
  t335 = (v10550 - v10537)
  t336 = (v10566 + v10558)
  t337 = (v10584 - v10576)
  t338 = (v10664 * v10638)
  t339 = (v10713 * v10372)
  t340 = (v10729 - v10737)
  t341 = (v10775 | v8494)
  t342 = (v10790 - v10788)
  t343 = (v10777 | v8456)
  t344 = concat(extract<63:8>(v10626), ((v10814 == 0) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v10626), (((v10814 == 0) ? 0x1 : 0x0) & 0x42))
  t346 = zext<?>(v10907)
  t347 = (v10917 * v10910)
  t348 = (v10919 + v10788)
  t349 = (v10946 * v10910)
  t350 = (v11122 * v10372)
  t351 = -(v11130)
  t352 = (v11142 + v11134)
  t353 = (v11164 + v11156)
  t354 = (v11186 + v11178)
  t355 = (v11208 + v11200)
  t356 = (v11222 + v11130)
  t357 = (v11270 + v11262)
  t358 = (v11272 + v10816)
  t359 = concat(extract<63:8>(v11350), 0x1)
  t360 = (v11322 * v11508)
  t361 = (v11514 >> 0x20)
  t362 = (v11523 >> 0x3c)
  t363 = (v11516 >> (zext<64>(extract<7:0>(v11525)) & 0x3f))
  t364 = (v11532 ^ v11510)
  t365 = (v11539 * v11508)
  t366 = (v11546 ^ v11498)
  t367 = (0x23e0 + v11564)
  t368 = (v11587 * v11550)
  t369 = (v11593 ^ v11498)
  t370 = (v11595 ^ v11589)
  t371 = (v11609 * v11550)
  t372 = (v11615 - v11611)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2049)
  t402 = extract<55:48>(v2049)
  t403 = extract<47:40>(v2049)
  t404 = extract<39:32>(v2049)
  t405 = extract<31:24>(v2049)
  t406 = extract<23:16>(v2049)
  t407 = extract<15:8>(v2049)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2054)
  t416 = extract<55:48>(v2054)
  t417 = extract<47:40>(v2054)
  t418 = extract<39:32>(v2054)
  t419 = extract<31:24>(v2054)
  t420 = extract<23:16>(v2054)
  t421 = extract<15:8>(v2054)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2247)
  t430 = extract<55:48>(v2247)
  t431 = extract<47:40>(v2247)
  t432 = extract<39:32>(v2247)
  t433 = extract<31:24>(v2247)
  t434 = extract<23:16>(v2247)
  t435 = extract<15:8>(v2247)
  t436 = extract<63:56>(v2058)
  t437 = extract<55:48>(v2058)
  t438 = extract<47:40>(v2058)
  t439 = extract<39:32>(v2058)
  t440 = extract<31:24>(v2058)
  t441 = extract<23:16>(v2058)
  t442 = extract<15:8>(v2058)
  t443 = extract<63:56>(v2053)
  t444 = extract<55:48>(v2053)
  t445 = extract<47:40>(v2053)
  t446 = extract<39:32>(v2053)
  t447 = extract<31:24>(v2053)
  t448 = extract<23:16>(v2053)
  t449 = extract<15:8>(v2053)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = (v3151 - v3158)
  t458 = (extract<31:0>(v3170) & extract<31:0>(v3100))
  t459 = extract<63:56>(v3173)
  t460 = extract<55:48>(v3173)
  t461 = extract<47:40>(v3173)
  t462 = extract<39:32>(v3173)
  t463 = extract<31:24>(v3172)
  t464 = extract<23:16>(v3172)
  t465 = extract<15:8>(v3172)
  t466 = extract<63:56>(v3381)
  t467 = extract<55:48>(v3381)
  t468 = extract<47:40>(v3381)
  t469 = extract<39:32>(v3381)
  t470 = extract<31:24>(v3381)
  t471 = extract<23:16>(v3381)
  t472 = extract<15:8>(v3381)
  t473 = (extract<31:0>(v3556) & 0x1)
  t474 = extract<63:56>(v3601)
  t475 = extract<55:48>(v3601)
  t476 = extract<47:40>(v3601)
  t477 = extract<39:32>(v3601)
  t478 = extract<31:24>(v3600)
  t479 = extract<23:16>(v3600)
  t480 = extract<15:8>(v3600)
  t481 = extract<63:56>(v3630)
  t482 = extract<55:48>(v3630)
  t483 = extract<47:40>(v3630)
  t484 = extract<39:32>(v3630)
  t485 = extract<31:24>(v3630)
  t486 = extract<23:16>(v3630)
  t487 = extract<15:8>(v3630)
  t488 = extract<63:56>(v3874)
  t489 = extract<55:48>(v3874)
  t490 = extract<47:40>(v3874)
  t491 = extract<39:32>(v3874)
  t492 = extract<31:24>(v3874)
  t493 = extract<23:16>(v3874)
  t494 = extract<15:8>(v3874)
  t495 = extract<63:56>(v3914)
  t496 = extract<55:48>(v3914)
  t497 = extract<47:40>(v3914)
  t498 = extract<39:32>(v3914)
  t499 = extract<31:24>(v3914)
  t500 = extract<23:16>(v3914)
  t501 = extract<15:8>(v3914)
  t502 = extract<63:56>(v3992)
  t503 = extract<55:48>(v3992)
  t504 = extract<47:40>(v3992)
  t505 = extract<39:32>(v3992)
  t506 = extract<31:24>(v3992)
  t507 = extract<23:16>(v3992)
  t508 = extract<15:8>(v3992)
  t509 = (0x1 & extract<31:0>(v4071))
  t510 = extract<63:56>(v4074)
  t511 = extract<55:48>(v4074)
  t512 = extract<47:40>(v4074)
  t513 = extract<39:32>(v4074)
  t514 = extract<31:24>(v4073)
  t515 = extract<23:16>(v4073)
  t516 = extract<15:8>(v4073)
  t517 = extract<63:56>(v4715)
  t518 = extract<55:48>(v4715)
  t519 = extract<47:40>(v4715)
  t520 = extract<39:32>(v4715)
  t521 = extract<31:24>(v4715)
  t522 = extract<23:16>(v4715)
  t523 = extract<15:8>(v4715)
  t524 = extract<63:56>(v4775)
  t525 = extract<55:48>(v4775)
  t526 = extract<47:40>(v4775)
  t527 = extract<39:32>(v4775)
  t528 = extract<31:24>(v4775)
  t529 = extract<23:16>(v4775)
  t530 = extract<15:8>(v4775)
  t531 = extract<63:56>(v4809)
  t532 = extract<55:48>(v4809)
  t533 = extract<47:40>(v4809)
  t534 = extract<39:32>(v4809)
  t535 = extract<31:24>(v4809)
  t536 = extract<23:16>(v4809)
  t537 = extract<15:8>(v4809)
  t538 = extract<63:56>(v4884)
  t539 = extract<55:48>(v4884)
  t540 = extract<47:40>(v4884)
  t541 = extract<39:32>(v4884)
  t542 = extract<31:24>(v4884)
  t543 = extract<23:16>(v4884)
  t544 = extract<15:8>(v4884)
  t545 = extract<63:56>(v4834)
  t546 = extract<55:48>(v4834)
  t547 = extract<47:40>(v4834)
  t548 = extract<39:32>(v4834)
  t549 = extract<31:24>(v4834)
  t550 = extract<23:16>(v4834)
  t551 = extract<15:8>(v4834)
  t552 = extract<63:56>(v4933)
  t553 = extract<55:48>(v4933)
  t554 = extract<47:40>(v4933)
  t555 = extract<39:32>(v4933)
  t556 = extract<31:24>(v4933)
  t557 = extract<23:16>(v4933)
  t558 = extract<15:8>(v4933)
  t559 = extract<63:56>(v4954)
  t560 = extract<55:48>(v4954)
  t561 = extract<47:40>(v4954)
  t562 = extract<39:32>(v4954)
  t563 = extract<31:24>(v4954)
  t564 = extract<23:16>(v4954)
  t565 = extract<15:8>(v4954)
  t566 = extract<63:56>(v5013)
  t567 = extract<55:48>(v5013)
  t568 = extract<47:40>(v5013)
  t569 = extract<39:32>(v5013)
  t570 = extract<31:24>(v5013)
  t571 = extract<23:16>(v5013)
  t572 = extract<15:8>(v5013)
  t573 = extract<63:56>(v5026)
  t574 = extract<55:48>(v5026)
  t575 = extract<47:40>(v5026)
  t576 = extract<39:32>(v5026)
  t577 = extract<31:24>(v5026)
  t578 = extract<23:16>(v5026)
  t579 = extract<15:8>(v5026)
  t580 = extract<63:56>(v4723)
  t581 = extract<55:48>(v4723)
  t582 = extract<47:40>(v4723)
  t583 = extract<39:32>(v4723)
  t584 = extract<31:24>(v4723)
  t585 = extract<23:16>(v4723)
  t586 = extract<15:8>(v4723)
  t587 = extract<63:56>(v4854)
  t588 = extract<55:48>(v4854)
  t589 = extract<47:40>(v4854)
  t590 = extract<39:32>(v4854)
  t591 = extract<31:24>(v4854)
  t592 = extract<23:16>(v4854)
  t593 = extract<15:8>(v4854)
  t594 = ((v4998 == 0) ? 0x1 : 0x0)
  t595 = extract<63:56>(v5129)
  t596 = extract<55:48>(v5129)
  t597 = extract<47:40>(v5129)
  t598 = extract<39:32>(v5129)
  t599 = extract<31:24>(v5129)
  t600 = extract<23:16>(v5129)
  t601 = extract<15:8>(v5129)
  t602 = extract<63:56>(v5162)
  t603 = extract<55:48>(v5162)
  t604 = extract<47:40>(v5162)
  t605 = extract<39:32>(v5162)
  t606 = extract<31:24>(v5162)
  t607 = extract<23:16>(v5162)
  t608 = extract<15:8>(v5162)
  t609 = extract<63:56>(v5195)
  t610 = extract<55:48>(v5195)
  t611 = extract<47:40>(v5195)
  t612 = extract<39:32>(v5195)
  t613 = extract<31:24>(v5195)
  t614 = extract<23:16>(v5195)
  t615 = extract<15:8>(v5195)
  t616 = extract<63:56>(v5399)
  t617 = extract<55:48>(v5399)
  t618 = extract<47:40>(v5399)
  t619 = extract<39:32>(v5399)
  t620 = extract<31:24>(v5399)
  t621 = extract<23:16>(v5399)
  t622 = extract<15:8>(v5399)
  t623 = (((v4998 == 0) ? 0x1 : 0x0) & 0x18)
  t624 = zext<?>(v5477)
  t625 = extract<63:56>(v5494)
  t626 = extract<55:48>(v5494)
  t627 = extract<47:40>(v5494)
  t628 = extract<39:32>(v5494)
  t629 = extract<31:24>(v5494)
  t630 = extract<23:16>(v5494)
  t631 = extract<15:8>(v5494)
  t632 = extract<63:56>(v5589)
  t633 = extract<55:48>(v5589)
  t634 = extract<47:40>(v5589)
  t635 = extract<39:32>(v5589)
  t636 = extract<31:24>(v5589)
  t637 = extract<23:16>(v5589)
  t638 = extract<15:8>(v5589)
  t639 = extract<63:56>(v5651)
  t640 = extract<55:48>(v5651)
  t641 = extract<47:40>(v5651)
  t642 = extract<39:32>(v5651)
  t643 = extract<31:24>(v5651)
  t644 = extract<23:16>(v5651)
  t645 = extract<15:8>(v5651)
  t646 = extract<63:56>(v5682)
  t647 = extract<55:48>(v5682)
  t648 = extract<47:40>(v5682)
  t649 = extract<39:32>(v5682)
  t650 = extract<31:24>(v5682)
  t651 = extract<23:16>(v5682)
  t652 = extract<15:8>(v5682)
  t653 = extract<63:56>(v5848)
  t654 = extract<55:48>(v5848)
  t655 = extract<47:40>(v5848)
  t656 = extract<39:32>(v5848)
  t657 = extract<31:24>(v5848)
  t658 = extract<23:16>(v5848)
  t659 = extract<15:8>(v5848)
  t660 = extract<63:56>(v5877)
  t661 = extract<55:48>(v5877)
  t662 = extract<47:40>(v5877)
  t663 = extract<39:32>(v5877)
  t664 = extract<31:24>(v5877)
  t665 = extract<23:16>(v5877)
  t666 = extract<15:8>(v5877)
  t667 = extract<63:56>(v6034)
  t668 = extract<55:48>(v6034)
  t669 = extract<47:40>(v6034)
  t670 = extract<39:32>(v6034)
  t671 = extract<31:24>(v6034)
  t672 = extract<23:16>(v6034)
  t673 = extract<15:8>(v6034)
  t674 = extract<63:56>(v6038)
  t675 = extract<55:48>(v6038)
  t676 = extract<47:40>(v6038)
  t677 = extract<39:32>(v6038)
  t678 = extract<31:24>(v6038)
  t679 = extract<23:16>(v6038)
  t680 = extract<15:8>(v6038)
  t681 = extract<63:56>(v6058)
  t682 = extract<55:48>(v6058)
  t683 = extract<47:40>(v6058)
  t684 = extract<39:32>(v6058)
  t685 = extract<31:24>(v6058)
  t686 = extract<23:16>(v6058)
  t687 = extract<15:8>(v6058)
  t688 = extract<63:56>(v6054)
  t689 = extract<55:48>(v6054)
  t690 = extract<47:40>(v6054)
  t691 = extract<39:32>(v6054)
  t692 = extract<31:24>(v6054)
  t693 = extract<23:16>(v6054)
  t694 = extract<15:8>(v6054)
  t695 = extract<63:56>(v6012)
  t696 = extract<55:48>(v6012)
  t697 = extract<47:40>(v6012)
  t698 = extract<39:32>(v6012)
  t699 = extract<31:24>(v6012)
  t700 = extract<23:16>(v6012)
  t701 = extract<15:8>(v6012)
  t702 = extract<63:56>(v6068)
  t703 = extract<55:48>(v6068)
  t704 = extract<47:40>(v6068)
  t705 = extract<39:32>(v6068)
  t706 = extract<31:24>(v6068)
  t707 = extract<23:16>(v6068)
  t708 = extract<15:8>(v6068)
  t709 = extract<63:56>(v6046)
  t710 = extract<55:48>(v6046)
  t711 = extract<47:40>(v6046)
  t712 = extract<39:32>(v6046)
  t713 = extract<31:24>(v6046)
  t714 = extract<23:16>(v6046)
  t715 = extract<15:8>(v6046)
  t716 = extract<63:56>(v6254)
  t717 = extract<55:48>(v6254)
  t718 = extract<47:40>(v6254)
  t719 = extract<39:32>(v6254)
  t720 = extract<31:24>(v6254)
  t721 = extract<23:16>(v6254)
  t722 = extract<15:8>(v6254)
  t723 = extract<63:56>(v6222)
  t724 = extract<55:48>(v6222)
  t725 = extract<47:40>(v6222)
  t726 = extract<39:32>(v6222)
  t727 = extract<31:24>(v6222)
  t728 = extract<23:16>(v6222)
  t729 = extract<15:8>(v6222)
  t730 = extract<63:56>(v6248)
  t731 = extract<55:48>(v6248)
  t732 = extract<47:40>(v6248)
  t733 = extract<39:32>(v6248)
  t734 = extract<31:24>(v6248)
  t735 = extract<23:16>(v6248)
  t736 = extract<15:8>(v6248)
  t737 = extract<63:56>(v6215)
  t738 = extract<55:48>(v6215)
  t739 = extract<47:40>(v6215)
  t740 = extract<39:32>(v6215)
  t741 = extract<31:24>(v6215)
  t742 = extract<23:16>(v6215)
  t743 = extract<15:8>(v6215)
  t744 = extract<63:56>(v6028)
  t745 = extract<55:48>(v6028)
  t746 = extract<47:40>(v6028)
  t747 = extract<39:32>(v6028)
  t748 = extract<31:24>(v6028)
  t749 = extract<23:16>(v6028)
  t750 = extract<15:8>(v6028)
  t751 = extract<63:56>(v6269)
  t752 = extract<55:48>(v6269)
  t753 = extract<47:40>(v6269)
  t754 = extract<39:32>(v6269)
  t755 = extract<31:24>(v6269)
  t756 = extract<23:16>(v6269)
  t757 = extract<15:8>(v6269)
  t758 = extract<63:56>(v6266)
  t759 = extract<55:48>(v6266)
  t760 = extract<47:40>(v6266)
  t761 = extract<39:32>(v6266)
  t762 = extract<31:24>(v6266)
  t763 = extract<23:16>(v6266)
  t764 = extract<15:8>(v6266)
  t765 = extract<63:56>(v6040)
  t766 = extract<55:48>(v6040)
  t767 = extract<47:40>(v6040)
  t768 = extract<39:32>(v6040)
  t769 = extract<31:24>(v6040)
  t770 = extract<23:16>(v6040)
  t771 = extract<15:8>(v6040)
  t772 = extract<63:56>(v6461)
  t773 = extract<55:48>(v6461)
  t774 = extract<47:40>(v6461)
  t775 = extract<39:32>(v6461)
  t776 = extract<31:24>(v6461)
  t777 = extract<23:16>(v6461)
  t778 = extract<15:8>(v6461)
  t779 = extract<63:56>(v6257)
  t780 = extract<55:48>(v6257)
  t781 = extract<47:40>(v6257)
  t782 = extract<39:32>(v6257)
  t783 = extract<31:24>(v6257)
  t784 = extract<23:16>(v6257)
  t785 = extract<15:8>(v6257)
  t786 = extract<63:56>(v6263)
  t787 = extract<55:48>(v6263)
  t788 = extract<47:40>(v6263)
  t789 = extract<39:32>(v6263)
  t790 = extract<31:24>(v6263)
  t791 = extract<23:16>(v6263)
  t792 = extract<15:8>(v6263)
  t793 = extract<63:56>(v6251)
  t794 = extract<55:48>(v6251)
  t795 = extract<47:40>(v6251)
  t796 = extract<39:32>(v6251)
  t797 = extract<31:24>(v6251)
  t798 = extract<23:16>(v6251)
  t799 = extract<15:8>(v6251)
  t800 = extract<63:56>(v7023)
  t801 = extract<55:48>(v7023)
  t802 = extract<47:40>(v7023)
  t803 = extract<39:32>(v7023)
  t804 = extract<31:24>(v7023)
  t805 = extract<23:16>(v7023)
  t806 = extract<15:8>(v7023)
  t807 = extract<63:56>(v7147)
  t808 = extract<55:48>(v7147)
  t809 = extract<47:40>(v7147)
  t810 = extract<39:32>(v7147)
  t811 = extract<31:24>(v7147)
  t812 = extract<23:16>(v7147)
  t813 = extract<15:8>(v7147)
  t814 = extract<63:56>(v7162)
  t815 = extract<55:48>(v7162)
  t816 = extract<47:40>(v7162)
  t817 = extract<39:32>(v7162)
  t818 = extract<31:24>(v7162)
  t819 = extract<23:16>(v7162)
  t820 = extract<15:8>(v7162)
  t821 = extract<63:56>(v7175)
  t822 = extract<55:48>(v7175)
  t823 = extract<47:40>(v7175)
  t824 = extract<39:32>(v7175)
  t825 = extract<31:24>(v7175)
  t826 = extract<23:16>(v7175)
  t827 = extract<15:8>(v7175)
  t828 = extract<63:56>(v7188)
  t829 = extract<55:48>(v7188)
  t830 = extract<47:40>(v7188)
  t831 = extract<39:32>(v7188)
  t832 = extract<31:24>(v7188)
  t833 = extract<23:16>(v7188)
  t834 = extract<15:8>(v7188)
  t835 = extract<63:56>(v7201)
  t836 = extract<55:48>(v7201)
  t837 = extract<47:40>(v7201)
  t838 = extract<39:32>(v7201)
  t839 = extract<31:24>(v7201)
  t840 = extract<23:16>(v7201)
  t841 = extract<15:8>(v7201)
  t842 = extract<31:0>(v6461)
  t843 = extract<63:56>(v7215)
  t844 = extract<55:48>(v7215)
  t845 = extract<47:40>(v7215)
  t846 = extract<39:32>(v7215)
  t847 = extract<63:56>(v8456)
  t848 = extract<55:48>(v8456)
  t849 = extract<47:40>(v8456)
  t850 = extract<39:32>(v8456)
  t851 = extract<31:24>(v8456)
  t852 = extract<23:16>(v8456)
  t853 = extract<15:8>(v8456)
  t854 = extract<63:56>(v8494)
  t855 = extract<55:48>(v8494)
  t856 = extract<47:40>(v8494)
  t857 = extract<39:32>(v8494)
  t858 = extract<31:24>(v8494)
  t859 = extract<23:16>(v8494)
  t860 = extract<15:8>(v8494)
  t861 = extract<63:56>(v8574)
  t862 = extract<55:48>(v8574)
  t863 = extract<47:40>(v8574)
  t864 = extract<39:32>(v8574)
  t865 = extract<31:24>(v8574)
  t866 = extract<23:16>(v8574)
  t867 = extract<15:8>(v8574)
  t868 = (extract<31:0>(v8659) & 0x1)
  t869 = extract<63:56>(v8706)
  t870 = extract<55:48>(v8706)
  t871 = extract<47:40>(v8706)
  t872 = extract<39:32>(v8706)
  t873 = extract<31:24>(v8705)
  t874 = extract<23:16>(v8705)
  t875 = extract<15:8>(v8705)
  t876 = extract<63:56>(v9720)
  t877 = extract<55:48>(v9720)
  t878 = extract<47:40>(v9720)
  t879 = extract<39:32>(v9720)
  t880 = extract<31:24>(v9720)
  t881 = extract<23:16>(v9720)
  t882 = extract<15:8>(v9720)
  t883 = extract<63:56>(v9741)
  t884 = extract<55:48>(v9741)
  t885 = extract<47:40>(v9741)
  t886 = extract<39:32>(v9741)
  t887 = extract<31:24>(v9741)
  t888 = extract<23:16>(v9741)
  t889 = extract<15:8>(v9741)
  t890 = extract<63:56>(v9895)
  t891 = extract<55:48>(v9895)
  t892 = extract<47:40>(v9895)
  t893 = extract<39:32>(v9895)
  t894 = extract<31:24>(v9895)
  t895 = extract<23:16>(v9895)
  t896 = extract<15:8>(v9895)
  t897 = extract<31:0>(v9918)
  t898 = extract<63:56>(v9968)
  t899 = extract<55:48>(v9968)
  t900 = extract<47:40>(v9968)
  t901 = extract<39:32>(v9968)
  t902 = extract<31:24>(v9968)
  t903 = extract<23:16>(v9968)
  t904 = extract<15:8>(v9968)
  t905 = extract<31:0>(v9931)
  t906 = (v10003 & 0x7ffffff)
  t907 = (v9928 & 0x7ffffff)
  t908 = extract<31:0>(v10029)
  t909 = (v10036 & 0x7ffffff)
  t910 = (v10006 - v10014)
  t911 = -(v10014)
  t912 = (v10056 + extract<31:0>(v10082))
  t913 = (v10101 & 0x7ffffff)
  t914 = (v10101 - v10059)
  t915 = (v10120 - extract<31:0>(v10099))
  t916 = (0x7ffffff & v10129)
  t917 = extract<31:0>(v10169)
  t918 = (v10039 - v10112)
  t919 = extract<31:0>(v10082)
  t920 = (v10203 & 0x7ffffff)
  t921 = (extract<31:0>(v10226) & extract<31:0>(v10082))
  t922 = (v10228 | extract<31:0>(v10201))
  t923 = (v10138 - v10112)
  t924 = (v10059 + extract<31:0>(v10099))
  t925 = -(v10261)
  t926 = (v10270 & 0x7ffffff)
  t927 = (extract<31:0>(v10293) & extract<31:0>(v10099))
  t928 = (v10295 | extract<31:0>(v10259))
  t929 = (v10303 + v10178)
  t930 = (v10320 + v10236)
  t931 = (v10329 - v10311)
  t932 = extract<63:56>(v10461)
  t933 = extract<55:48>(v10461)
  t934 = extract<47:40>(v10461)
  t935 = extract<39:32>(v10461)
  t936 = extract<31:24>(v10461)
  t937 = extract<23:16>(v10461)
  t938 = extract<15:8>(v10461)
  t939 = extract<63:56>(v10816)
  t940 = extract<55:48>(v10816)
  t941 = extract<47:40>(v10816)
  t942 = extract<39:32>(v10816)
  t943 = extract<31:24>(v10816)
  t944 = extract<23:16>(v10816)
  t945 = extract<15:8>(v10816)
  t946 = extract<63:56>(v10831)
  t947 = extract<55:48>(v10831)
  t948 = extract<47:40>(v10831)
  t949 = extract<39:32>(v10831)
  t950 = extract<31:24>(v10831)
  t951 = extract<23:16>(v10831)
  t952 = extract<15:8>(v10831)
  t953 = extract<63:56>(v10844)
  t954 = extract<55:48>(v10844)
  t955 = extract<47:40>(v10844)
  t956 = extract<39:32>(v10844)
  t957 = extract<31:24>(v10844)
  t958 = extract<23:16>(v10844)
  t959 = extract<15:8>(v10844)
  t960 = extract<63:56>(v10626)
  t961 = extract<55:48>(v10626)
  t962 = extract<47:40>(v10626)
  t963 = extract<39:32>(v10626)
  t964 = extract<31:24>(v10626)
  t965 = extract<23:16>(v10626)
  t966 = extract<15:8>(v10626)
  t967 = extract<63:56>(v10675)
  t968 = extract<55:48>(v10675)
  t969 = extract<47:40>(v10675)
  t970 = extract<39:32>(v10675)
  t971 = extract<31:24>(v10675)
  t972 = extract<23:16>(v10675)
  t973 = extract<15:8>(v10675)
  t974 = extract<63:56>(v10773)
  t975 = extract<55:48>(v10773)
  t976 = extract<47:40>(v10773)
  t977 = extract<39:32>(v10773)
  t978 = extract<31:24>(v10773)
  t979 = extract<23:16>(v10773)
  t980 = extract<15:8>(v10773)
  t981 = (((v10814 == 0) ? 0x1 : 0x0) & 0x42)
  t982 = zext<?>(v10906)
  t983 = extract<63:56>(v10923)
  t984 = extract<55:48>(v10923)
  t985 = extract<47:40>(v10923)
  t986 = extract<39:32>(v10923)
  t987 = extract<31:24>(v10923)
  t988 = extract<23:16>(v10923)
  t989 = extract<15:8>(v10923)
  t990 = extract<63:56>(v10958)
  t991 = extract<55:48>(v10958)
  t992 = extract<47:40>(v10958)
  t993 = extract<39:32>(v10958)
  t994 = extract<31:24>(v10958)
  t995 = extract<23:16>(v10958)
  t996 = extract<15:8>(v10958)
  t997 = extract<63:56>(v11338)
  t998 = extract<55:48>(v11338)
  t999 = extract<47:40>(v11338)
  t1000 = extract<39:32>(v11338)
  t1001 = extract<31:24>(v11338)
  t1002 = extract<23:16>(v11338)
  t1003 = extract<15:8>(v11338)
  t1004 = extract<63:56>(v11342)
  t1005 = extract<55:48>(v11342)
  t1006 = extract<47:40>(v11342)
  t1007 = extract<39:32>(v11342)
  t1008 = extract<31:24>(v11342)
  t1009 = extract<23:16>(v11342)
  t1010 = extract<15:8>(v11342)
  t1011 = extract<63:56>(v11362)
  t1012 = extract<55:48>(v11362)
  t1013 = extract<47:40>(v11362)
  t1014 = extract<39:32>(v11362)
  t1015 = extract<31:24>(v11362)
  t1016 = extract<23:16>(v11362)
  t1017 = extract<15:8>(v11362)
  t1018 = extract<63:56>(v11358)
  t1019 = extract<55:48>(v11358)
  t1020 = extract<47:40>(v11358)
  t1021 = extract<39:32>(v11358)
  t1022 = extract<31:24>(v11358)
  t1023 = extract<23:16>(v11358)
  t1024 = extract<15:8>(v11358)
  t1025 = extract<63:56>(v11316)
  t1026 = extract<55:48>(v11316)
  t1027 = extract<47:40>(v11316)
  t1028 = extract<39:32>(v11316)
  t1029 = extract<31:24>(v11316)
  t1030 = extract<23:16>(v11316)
  t1031 = extract<15:8>(v11316)
  t1032 = extract<63:56>(v11372)
  t1033 = extract<55:48>(v11372)
  t1034 = extract<47:40>(v11372)
  t1035 = extract<39:32>(v11372)
  t1036 = extract<31:24>(v11372)
  t1037 = extract<23:16>(v11372)
  t1038 = extract<15:8>(v11372)
  t1039 = extract<63:56>(v11350)
  t1040 = extract<55:48>(v11350)
  t1041 = extract<47:40>(v11350)
  t1042 = extract<39:32>(v11350)
  t1043 = extract<31:24>(v11350)
  t1044 = extract<23:16>(v11350)
  t1045 = extract<15:8>(v11350)
  t1046 = extract<31:24>(v11344)
  t1047 = extract<23:16>(v11344)
  t1048 = extract<15:8>(v11344)
  t1049 = extract<31:0>(v11344)
  t1050 = extract<7:0>(v11344)
  t1051 = extract<7:0>(v11611)
  t1052 = (0x2 * extract<7:0>(v11611))
  t1053 = (0x3 * extract<7:0>(v11611))
  t1054 = (0x4 * extract<7:0>(v11611))
  t1055 = (0x5 * extract<7:0>(v11611))
  t1056 = (0x6 * extract<7:0>(v11611))
  t1057 = (0x7 * extract<7:0>(v11611))
  t1058 = (0x8 * extract<7:0>(v11611))
  t1059 = (0x9 * extract<7:0>(v11611))
  t1060 = (0xa * extract<7:0>(v11611))
  t1061 = (0xb * extract<7:0>(v11611))
  t1062 = (0xc * extract<7:0>(v11611))
  t1063 = (0xd * extract<7:0>(v11611))
  t1064 = (0xe * extract<7:0>(v11611))
  t1065 = (0xf * extract<7:0>(v11611))
  t1066 = (0x10 * extract<7:0>(v11611))
  t1067 = (0x11 * extract<7:0>(v11611))
  t1068 = (0x12 * extract<7:0>(v11611))
  t1069 = (0x13 * extract<7:0>(v11611))
  t1070 = (0x14 * extract<7:0>(v11611))
  t1071 = (0x15 * extract<7:0>(v11611))
  t1072 = (0x16 * extract<7:0>(v11611))
  t1073 = (0x17 * extract<7:0>(v11611))
  t1074 = (0x18 * extract<7:0>(v11611))
  t1075 = (0x19 * extract<7:0>(v11611))
  t1076 = (0x1a * extract<7:0>(v11611))
  t1077 = (0x1b * extract<7:0>(v11611))
  t1078 = (0x1c * extract<7:0>(v11611))
  t1079 = (0x1d * extract<7:0>(v11611))
  t1080 = (0x1e * extract<7:0>(v11611))
  t1081 = (0x1f * extract<7:0>(v11611))
  t1082 = (0x20 * extract<7:0>(v11611))
  t1083 = (0x21 * extract<7:0>(v11611))
  t1084 = (0x22 * extract<7:0>(v11611))
  t1085 = (0x23 * extract<7:0>(v11611))
  t1086 = (0x24 * extract<7:0>(v11611))
  t1087 = (0x25 * extract<7:0>(v11611))
  t1088 = (0x26 * extract<7:0>(v11611))
  t1089 = (0x27 * extract<7:0>(v11611))
  t1090 = (0x28 * extract<7:0>(v11611))
  t1091 = (0x29 * extract<7:0>(v11611))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18162d45e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f07bec: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180f07bf4: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x180f07c06: mov r8, rdx
    r8 = v2829;

    // 0x180f07c09: xor r8, rax
    r8 = t1;

    // 0x180f07c0c: imul r8, rax
    r8 = t2;

    // 0x180f07c10: mov rcx, r8
    rcx = v2844;

    // 0x180f07c13: shr rcx, 0x3c
    rcx = t3;

    // 0x180f07c17: mov rdi, r8
    rdi = v2844;

    // 0x180f07c1a: shr rdi, 0x20
    rdi = t4;

    // 0x180f07c1e: shr rdi, cl
    rdi = t5;

    // 0x180f07c2b: mov r10, rdx
    r10 = v2829;

    // 0x180f07c2e: xor r10, r9
    r10 = t6;

    // 0x180f07c31: imul r10, r9
    r10 = t7;

    // 0x180f07c35: mov rcx, r10
    rcx = v2884;

    // 0x180f07c38: shr rcx, 0x3c
    rcx = t8;

    // 0x180f07c3c: mov rsi, r10
    rsi = v2884;

    // 0x180f07c3f: shr rsi, 0x20
    rsi = t9;

    // 0x180f07c43: shr rsi, cl
    rsi = t10;

    // 0x180f07c46: xor rdi, r8
    rdi = t11;

    // 0x180f07c49: imul rdi, rax
    rdi = t12;

    // 0x180f07c4d: xor rsi, r10
    rsi = t13;

    // 0x180f07c50: imul rsi, r9
    rsi = t14;

    // 0x180f07c54: xor rdi, rsi
    rdi = t15;

    // 0x180f07c61: add rax, rdi
    rax = t16;

    // 0x180f07c6e: mov r8, rdx
    r8 = v2829;

    // 0x180f07c71: xor r8, rdi
    r8 = t17;

    // 0x180f07c74: imul r8, rdi
    r8 = t18;

    // 0x180f07c78: mov rcx, r8
    rcx = v2963;

    // 0x180f07c7b: shr rcx, 0x3c
    rcx = t19;

    // 0x180f07c7f: mov r9, r8
    r9 = v2963;

    // 0x180f07c82: shr r9, 0x20
    r9 = t20;

    // 0x180f07c86: shr r9, cl
    r9 = t21;

    // 0x180f07c89: xor r9, r8
    r9 = t22;

    // 0x180f07c8c: imul r9, rdi
    r9 = t23;

    // 0x180f07c90: xor r9, rsi
    r9 = t24;

    // 0x180f07c9d: xor r8, r9
    r8 = t25;

    // 0x180f07caa: mov r9, rdx
    r9 = v2829;

    // 0x180f07cad: xor r9, rdi
    r9 = t26;

    // 0x180f07cb0: imul r9, rdi
    r9 = t27;

    // 0x180f07cb4: mov rcx, r9
    rcx = v3030;

    // 0x180f07cb7: shr rcx, 0x3c
    rcx = t28;

    // 0x180f07cbb: mov r10, r9
    r10 = v3030;

    // 0x180f07cbe: shr r10, 0x20
    r10 = t29;

    // 0x180f07cc2: shr r10, cl
    r10 = t30;

    // 0x180f07cc5: xor r10, r9
    r10 = t31;

    // 0x180f07cc8: imul r10, rdi
    r10 = t32;

    // 0x180f07ccc: xor r10, rsi
    r10 = t33;

    // 0x180f07cd9: xor rcx, r10
    rcx = t34;

    // 0x180f07cde: or rcx, r8
    rcx = t35;

    // 0x180f07ce1: sete dil
    rdi = t36;

    // 0x180f07cef: xor rdx, r8
    rdx = t37;

    // 0x180f07cf2: imul rdx, r8
    rdx = t38;

    // 0x180f07cf6: mov rcx, rdx
    rcx = v3111;

    // 0x180f07cf9: shr rcx, 0x3c
    rcx = t39;

    // 0x180f07cfd: mov r9, rdx
    r9 = v3111;

    // 0x180f07d00: shr r9, 0x20
    r9 = t40;

    // 0x180f07d04: shr r9, cl
    r9 = t41;

    // 0x180f07d07: xor r9, rdx
    r9 = t42;

    // 0x180f07d0a: imul r9, r8
    r9 = t43;

    // 0x180f07d0e: xor r9, rsi
    r9 = t44;

    // 0x180f07d23: sete cl
    rcx = t45;

    // 0x180f07d26: and ecx, edi
    rcx = t46;

    // 0x180f07d2d: imul rax, rcx
    rax = t47;

    // 0x180f07d56: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x180f07d60: mov r10, rcx
    r10 = v3232;

    // 0x180f07d7c: mov r9, r8
    r9 = v3228;

    // 0x180f07d7f: mov r11, r8
    r11 = v3228;

    // 0x180f07d82: xor r9, rdi
    r9 = t48;

    // 0x180f07d85: imul r9, rdi
    r9 = t49;

    // 0x180f07d89: mov rcx, r9
    rcx = v3267;

    // 0x180f07d8c: shr rcx, 0x3c
    rcx = t50;

    // 0x180f07d90: mov r8, r9
    r8 = v3267;

    // 0x180f07d93: shr r8, 0x20
    r8 = t51;

    // 0x180f07d97: shr r8, cl
    r8 = t52;

    // 0x180f07d9a: sub rdx, rax
    rdx = t53;

    // 0x180f07d9d: imul rdx, r10
    rdx = v3296;

    // 0x180f07da1: xor r8, r9
    r8 = t54;

    // 0x180f07da4: imul r8, rdi
    r8 = t55;

    // 0x180f07db2: mov r9, r11
    r9 = v3258;

    // 0x180f07db5: xor r9, rdi
    r9 = t56;

    // 0x180f07db8: imul r9, rdi
    r9 = t57;

    // 0x180f07dbc: mov rcx, r9
    rcx = v3330;

    // 0x180f07dbf: shr rcx, 0x3c
    rcx = t58;

    // 0x180f07dc3: mov r10, r9
    r10 = v3330;

    // 0x180f07dc6: shr r10, 0x20
    r10 = t59;

    // 0x180f07dca: shr r10, cl
    r10 = t60;

    // 0x180f07dcd: xor r10, r9
    r10 = t61;

    // 0x180f07dd0: imul r10, rdi
    r10 = t62;

    // 0x180f07dd4: xor r10, r8
    r10 = t63;

    // 0x180f07de1: mov r9, r11
    r9 = v3258;

    // 0x180f07de4: mov r15, r11
    r15 = v3258;

    // 0x180f07de7: xor r9, rdi
    r9 = t64;

    // 0x180f07dea: imul r9, rdi
    r9 = t65;

    // 0x180f07dee: mov rcx, r9
    rcx = v3390;

    // 0x180f07df1: shr rcx, 0x3c
    rcx = t66;

    // 0x180f07df5: mov r11, r9
    r11 = v3390;

    // 0x180f07df8: shr r11, 0x20
    r11 = t67;

    // 0x180f07e06: shr r11, cl
    r11 = t68;

    // 0x180f07e09: xor rbx, r10
    rbx = t69;

    // 0x180f07e0c: xor r11, r9
    r11 = t70;

    // 0x180f07e0f: imul r11, rdi
    r11 = t71;

    // 0x180f07e13: xor r11, r8
    r11 = t72;

    // 0x180f07e20: xor rdi, r11
    rdi = t73;

    // 0x180f07e23: or rdi, rbx
    rdi = t74;

    // 0x180f07e30: mov r10, r15
    r10 = v3381;

    // 0x180f07e38: xor r10, r9
    r10 = t75;

    // 0x180f07e3b: imul r10, r9
    r10 = t76;

    // 0x180f07e3f: mov rcx, r10
    rcx = v3484;

    // 0x180f07e42: shr rcx, 0x3c
    rcx = t77;

    // 0x180f07e46: mov r11, r10
    r11 = v3484;

    // 0x180f07e49: shr r11, 0x20
    r11 = t78;

    // 0x180f07e4d: shr r11, cl
    r11 = t79;

    // 0x180f07e50: xor r11, r10
    r11 = t80;

    // 0x180f07e53: imul r11, r9
    r11 = t81;

    // 0x180f07e57: xor r11, r8
    r11 = t82;

    // 0x180f07e64: xor rcx, r11
    rcx = t83;

    // 0x180f07e6a: or rcx, rdi
    rcx = t84;

    // 0x180f07e6d: sete r9b
    r9 = t85;

    // 0x180f07e71: mov rbx, r9
    rbx = v3554;

    // 0x180f07e7e: mov r10, r15
    r10 = v3381;

    // 0x180f07e81: xor r10, r9
    r10 = t86;

    // 0x180f07e84: imul r10, r9
    r10 = t87;

    // 0x180f07e88: mov rcx, r10
    rcx = v3569;

    // 0x180f07e8b: shr rcx, 0x3c
    rcx = t88;

    // 0x180f07e8f: mov r11, r10
    r11 = v3569;

    // 0x180f07e92: shr r11, 0x20
    r11 = t89;

    // 0x180f07e96: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180f07e9b: shr r11, cl
    r11 = t90;

    // 0x180f07e9e: and ebx, esi
    rbx = t91;

    // 0x180f07ea8: xor r11, r10
    r11 = t92;

    // 0x180f07eab: imul r11, r9
    r11 = t93;

    // 0x180f07eaf: xor r11, r8
    r11 = t94;

    // 0x180f07eba: add rdx, rax
    rdx = t95;

    // 0x180f07ebd: mov rcx, r11
    rcx = v3630;

    // 0x180f07ec0: sub rcx, rdx
    rcx = t96;

    // 0x180f07ecd: add rbp, rcx
    rbp = t97;

    // 0x180f07ed0: imul rbp, rbx
    rbp = t98;

    // 0x180f07ef9: mov r11, rsi
    r11 = v3711;

    // 0x180f07efc: add rbp, rdx
    rbp = t99;

    // 0x180f07f09: mov r8, rdi
    r8 = v3591;

    // 0x180f07f0c: xor r8, rsi
    r8 = t100;

    // 0x180f07f0f: imul r8, rsi
    r8 = t101;

    // 0x180f07f13: mov rcx, r8
    rcx = v3734;

    // 0x180f07f16: shr rcx, 0x3c
    rcx = t102;

    // 0x180f07f1a: mov rdx, r8
    rdx = v3734;

    // 0x180f07f1d: shr rdx, 0x20
    rdx = t103;

    // 0x180f07f21: shr rdx, cl
    rdx = t104;

    // 0x180f07f24: xor rdx, r8
    rdx = t105;

    // 0x180f07f31: mov r10, rdi
    r10 = v3591;

    // 0x180f07f34: xor r10, r9
    r10 = t106;

    // 0x180f07f37: imul r10, r9
    r10 = t107;

    // 0x180f07f3b: mov rcx, r10
    rcx = v3781;

    // 0x180f07f3e: shr rcx, 0x3c
    rcx = t108;

    // 0x180f07f42: mov r8, r10
    r8 = v3781;

    // 0x180f07f45: shr r8, 0x20
    r8 = t109;

    // 0x180f07f49: shr r8, cl
    r8 = t110;

    // 0x180f07f4c: imul rdx, rsi
    rdx = t111;

    // 0x180f07f50: xor r8, r10
    r8 = t112;

    // 0x180f07f53: imul r8, r9
    r8 = t113;

    // 0x180f07f57: xor rdx, r8
    rdx = t114;

    // 0x180f07f64: mov r9, rdi
    r9 = v3591;

    // 0x180f07f67: xor r9, rsi
    r9 = t115;

    // 0x180f07f6a: imul r9, rsi
    r9 = t116;

    // 0x180f07f6e: mov rcx, r9
    rcx = v3843;

    // 0x180f07f71: shr rcx, 0x3c
    rcx = t117;

    // 0x180f07f75: mov r10, r9
    r10 = v3843;

    // 0x180f07f78: shr r10, 0x20
    r10 = t118;

    // 0x180f07f7c: shr r10, cl
    r10 = t119;

    // 0x180f07f89: xor rax, rdx
    rax = t120;

    // 0x180f07f8c: mov rbx, rax
    rbx = v3874;

    // 0x180f07f94: xor r10, r9
    r10 = t121;

    // 0x180f07f97: imul r10, rsi
    r10 = t122;

    // 0x180f07f9b: xor r10, r8
    r10 = t123;

    // 0x180f07fa8: xor rax, r10
    rax = t124;

    // 0x180f07fba: mov rsi, rdi
    rsi = v3591;

    // 0x180f07fbd: xor rsi, rdx
    rsi = t125;

    // 0x180f07fc0: imul rsi, rdx
    rsi = t126;

    // 0x180f07fc4: mov rcx, rsi
    rcx = v3943;

    // 0x180f07fc7: shr rcx, 0x3c
    rcx = t127;

    // 0x180f07fcb: mov r9, rsi
    r9 = v3943;

    // 0x180f07fce: shr r9, 0x20
    r9 = t128;

    // 0x180f07fd2: shr r9, cl
    r9 = t129;

    // 0x180f07fd5: xor r9, rsi
    r9 = t130;

    // 0x180f07fd8: imul r9, rdx
    r9 = t131;

    // 0x180f07fdc: xor r9, r8
    r9 = t132;

    // 0x180f07fe9: xor rcx, r9
    rcx = t133;

    // 0x180f07fec: mov rdx, rcx
    rdx = v3992;

    // 0x180f08004: sub rsi, rbp
    rsi = t134;

    // 0x180f08012: imul rsi, rcx
    rsi = v4023;

    // 0x180f08016: mov rcx, rax
    rcx = v3914;

    // 0x180f08019: or rcx, rbx
    rcx = t135;

    // 0x180f0801f: or rcx, rdx
    rcx = t136;

    // 0x180f08022: sete r9b
    r9 = t137;

    // 0x180f08026: and r11d, r9d
    r11 = t138;

    // 0x180f0803b: xor rdi, r9
    rdi = t139;

    // 0x180f0803e: imul rdi, r9
    rdi = t140;

    // 0x180f08042: mov rcx, rdi
    rcx = v4101;

    // 0x180f08045: shr rcx, 0x3c
    rcx = t141;

    // 0x180f08049: mov r10, rdi
    r10 = v4101;

    // 0x180f0804c: shr r10, 0x20
    r10 = t142;

    // 0x180f08050: shr r10, cl
    r10 = t143;

    // 0x180f08053: xor r10, rdi
    r10 = t144;

    // 0x180f08056: imul r10, r9
    r10 = t145;

    // 0x180f0805a: xor r10, r8
    r10 = t146;

    // 0x180f0805d: sub r10, rbp
    r10 = t147;

    // 0x180f08060: sub r10, rsi
    r10 = t148;

    // 0x180f0806d: add rdi, r10
    rdi = t149;

    // 0x180f08070: imul rdi, r11
    rdi = t150;

    // 0x180f08081: mov rbx, r14
    rbx = v2831;

    // 0x180f08084: seta r8b
    r8 = t151;

    // 0x180f08088: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f0809a: mov r11, rcx
    r11 = v4192;

    // 0x180f0809d: mov r15, rcx
    r15 = v4192;

    // 0x180f080a0: xor r11, r9
    r11 = v4194;

    // 0x180f080a7: mov rcx, r11
    rcx = v4207;

    // 0x180f080ae: mov r10, r11
    r10 = v4207;

    // 0x180f080b5: shr r10, cl
    r10 = v4222;

    // 0x180f080c9: mov r14, r15
    r14 = v4198;

    // 0x180f080cc: xor r14, r11
    r14 = v4247;

    // 0x180f080d3: mov rcx, r14
    rcx = v4258;

    // 0x180f080da: mov r9, r14
    r9 = v4258;

    // 0x180f08105: mov r11, r15
    r11 = v4198;

    // 0x180f08108: mov r13, r15
    r13 = v4198;

    // 0x180f0810b: xor r11, r10
    r11 = v4314;

    // 0x180f08112: mov rcx, r11
    rcx = v4327;

    // 0x180f08119: mov r15, r11
    r15 = v4327;

    // 0x180f08140: lea r10, [rsi + rdi]
    r10 = t152;

    // 0x180f08144: add r10, rbp
    r10 = t153;

    // 0x180f08151: sub r11, r10
    r11 = t154;

    // 0x180f08172: mov rdx, r12
    rdx = v2673;

    // 0x180f08175: mov r12, r13
    r12 = v4318;

    // 0x180f08178: mov rax, r13
    rax = v4318;

    // 0x180f08180: xor r12, r15
    r12 = v4438;

    // 0x180f08187: mov rcx, r12
    rcx = v4464;

    // 0x180f0818e: mov r13, r12
    r13 = v4464;

    // 0x180f081b9: mov r12, r8
    r12 = v4535;

    // 0x180f081c6: mov r15, rax
    r15 = v4444;

    // 0x180f081c9: xor r15, r8
    r15 = v4539;

    // 0x180f081d0: mov rcx, r15
    rcx = v4550;

    // 0x180f081d7: mov rax, r15
    rax = v4550;

    // 0x180f081fa: mov rcx, rax
    rcx = v4599;

    // 0x180f081fd: sub rcx, rbp
    rcx = t155;

    // 0x180f08200: sub rcx, rsi
    rcx = t156;

    // 0x180f08203: sub rcx, rdi
    rcx = t157;

    // 0x180f08206: sub rcx, r11
    rcx = v4635;

    // 0x180f08213: add rax, rcx
    rax = t158;

    // 0x180f08216: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x180f0821e: add r10, rcx
    r10 = t159;

    // 0x180f08221: add r10, r11
    r10 = v4674;

    // 0x180f0822e: add rcx, r10
    rcx = t160;

    // 0x180f0823d: add rcx, rax
    rcx = v4692;

    // 0x180f08240: mov rdi, rcx
    rdi = v4715;

    // 0x180f08255: mov r9, rbx
    r9 = v4188;

    // 0x180f08268: mov rsi, rcx
    rsi = v4749;

    // 0x180f0827a: mov r8, qword ptr [rdx + 0x80]
    r8 = v2049;

    // 0x180f08286: mov rax, qword ptr [rdx + 0x1a0]
    rax = v2742;

    // 0x180f08295: sub r8, rax
    r8 = t161;

    // 0x180f08298: imul r8, r11
    r8 = v4801;

    // 0x180f082b2: imul r10, r8
    r10 = t162;

    // 0x180f082b6: add r10, rax
    r10 = t163;

    // 0x180f082c3: mov rax, qword ptr [rsp + 0x30]
    rax = v3381;

    // 0x180f082c8: imul rcx, rax
    rcx = t164;

    // 0x180f082d0: add rcx, rax
    rcx = v4844;

    // 0x180f082d3: mov r14, qword ptr [rsp + 0x18]
    r14 = v3992;

    // 0x180f082d8: or r14, qword ptr [rsp + 0x20]
    r14 = t165;

    // 0x180f082e5: mov r8, rsi
    r8 = v4757;

    // 0x180f082e8: xor r8, qword ptr [rdx + 0x138]
    r8 = t166;

    // 0x180f082f7: mov rbp, qword ptr [rdx + 0xc0]
    rbp = v2398;

    // 0x180f082fe: add rbp, r10
    rbp = t167;

    // 0x180f08301: mov r12, r10
    r12 = v4834;

    // 0x180f08313: mov rsi, qword ptr [rsp + 8]
    rsi = v3173;

    // 0x180f08318: imul rax, rsi
    rax = t168;

    // 0x180f0831c: add rax, qword ptr [rdx + 0x50]
    rax = t169;

    // 0x180f08325: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x180f08329: sub rax, r8
    rax = t170;

    // 0x180f08337: mov al, byte ptr [rsp + 0x10]
    rax = t171;

    // 0x180f0833b: or al, bl
    rax = t172;

    // 0x180f08341: or r14, qword ptr [rsp + 0x28]
    r14 = t173;

    // 0x180f08352: mov rax, qword ptr [rdx + 0xa0]
    rax = v2055;

    // 0x180f0835e: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x180f0836a: mov rax, qword ptr [rdx + 0x198]
    rax = v2729;

    // 0x180f08387: imul rcx, rsi
    rcx = t174;

    // 0x180f0838b: mov r13, qword ptr [rsp + 0x50]
    r13 = v4412;

    // 0x180f08390: mov rdi, qword ptr [rsp + 0xc8]
    rdi = v4031;

    // 0x180f08398: or r13, rdi
    r13 = v5075;

    // 0x180f0839b: mov r8, qword ptr [rsp + 0xc0]
    r8 = v4074;

    // 0x180f083a3: or r13, r8
    r13 = t175;

    // 0x180f083b0: add rdx, rcx
    rdx = t176;

    // 0x180f083b3: mov r15, qword ptr [rsp + 0x60]
    r15 = v3232;

    // 0x180f083b8: imul rdx, r15
    rdx = v5095;

    // 0x180f083bc: sub rcx, rdx
    rcx = t177;

    // 0x180f083c9: add r10, rcx
    r10 = t178;

    // 0x180f083cc: mov rsi, qword ptr [rsp + 0xd0]
    rsi = v3601;

    // 0x180f083d4: imul r10, rsi
    r10 = t179;

    // 0x180f083dd: sub rcx, r10
    rcx = t180;

    // 0x180f083ea: add r10, rcx
    r10 = t181;

    // 0x180f083ed: imul r10, rdi
    r10 = v5154;

    // 0x180f083f6: sub rcx, r10
    rcx = t182;

    // 0x180f08403: add r10, rcx
    r10 = t183;

    // 0x180f08406: imul r10, r8
    r10 = t184;

    // 0x180f0840f: or r8, rdi
    r8 = t185;

    // 0x180f0841f: add r10, rbp
    r10 = t186;

    // 0x180f0842e: or r14, rsi
    r14 = v5127;

    // 0x180f08431: mov rbp, rsi
    rbp = v5127;

    // 0x180f08434: or r13, r14
    r13 = t187;

    // 0x180f08437: mov rsi, qword ptr [rsp + 0x40]
    rsi = v4775;

    // 0x180f0843c: add rsi, r12
    rsi = t188;

    // 0x180f0843f: imul r14, rsi
    r14 = t189;

    // 0x180f08443: sub r10, r14
    r10 = t190;

    // 0x180f08450: add rdi, r10
    rdi = t191;

    // 0x180f08453: imul rdi, r8
    rdi = t192;

    // 0x180f08457: mov rbx, qword ptr [rsp + 0x48]
    rbx = v4318;

    // 0x180f0845f: imul rbx, r11
    rbx = v5304;

    // 0x180f0846d: mov r9, rax
    r9 = v5039;

    // 0x180f0849c: imul rax, r15
    rax = v5365;

    // 0x180f084a3: imul r11, rbp
    r11 = t193;

    // 0x180f084a7: mov r9b, byte ptr [rsp + 6]
    r9 = t194;

    // 0x180f084ac: or r9b, byte ptr [rsp + 0x10]
    r9 = t194;

    // 0x180f084b1: and r9b, byte ptr [rsp + 7]
    r9 = t195;

    // 0x180f084b6: lea r10, [r14 + rdi]
    r10 = t196;

    // 0x180f084bf: sub rsi, r10
    rsi = t197;

    // 0x180f084c2: mov rbp, qword ptr [rsp + 0x50]
    rbp = v4412;

    // 0x180f084cb: sub rax, r11
    rax = t198;

    // 0x180f084d8: add r12, rax
    r12 = t199;

    // 0x180f084df: sub rcx, qword ptr [rsp + 8]
    rcx = t200;

    // 0x180f084ee: add r15, rcx
    r15 = t201;

    // 0x180f084f5: or bpl, r9b
    rbp = t202;

    // 0x180f084f8: movzx ebp, bpl
    rbp = t203;

    // 0x180f084fc: mov r9, qword ptr [rsp + 0x98]
    r9 = v4581;

    // 0x180f08504: or rbp, r9
    rbp = v5479;

    // 0x180f08507: imul rbp, qword ptr [rsp + 0x88]
    rbp = t204;

    // 0x180f08510: add rbp, qword ptr [rsp + 0x90]
    rbp = t205;

    // 0x180f08518: mov r10, qword ptr [rsp + 0x80]
    r10 = v4440;

    // 0x180f0852e: imul rbp, qword ptr [rsp + 0x40]
    rbp = t206;

    // 0x180f08534: add rbp, qword ptr [rsp + 0x68]
    rbp = t207;

    // 0x180f08539: sub rbp, r14
    rbp = t208;

    // 0x180f0853c: sub rbp, rdi
    rbp = t209;

    // 0x180f0853f: mov r14, qword ptr [rsp + 0xa0]
    r14 = v4809;

    // 0x180f08547: add r14, qword ptr [rsp + 0xa8]
    r14 = t210;

    // 0x180f08559: imul rdi, r14
    rdi = t211;

    // 0x180f0855d: add rdi, qword ptr [rsp + 0x10]
    rdi = t212;

    // 0x180f08562: sub rbp, rsi
    rbp = v5537;

    // 0x180f08565: add rdi, rsi
    rdi = v5561;

    // 0x180f0856c: add rdi, rbp
    rdi = v5577;

    // 0x180f08580: mov rdi, qword ptr [rsp + 0x18]
    rdi = v5000;

    // 0x180f0858d: add rsi, rdi
    rsi = v5610;

    // 0x180f085a1: mov rdi, qword ptr [rsp + 0x20]
    rdi = v5013;

    // 0x180f085a6: imul rsi, rdi
    rsi = t213;

    // 0x180f085ae: add rsi, rdi
    rsi = v5641;

    // 0x180f085c2: mov rdi, qword ptr [rsp + 0x28]
    rdi = v5026;

    // 0x180f085c7: imul rsi, rdi
    rsi = t214;

    // 0x180f085cf: add rsi, rdi
    rsi = v5672;

    // 0x180f085de: mov rdi, qword ptr [rsp + 0x48]
    rdi = v4318;

    // 0x180f085f9: add rsi, r8
    rsi = v5701;

    // 0x180f0860a: sub rsi, r13
    rsi = v5723;

    // 0x180f0860d: add rdi, r13
    rdi = v5713;

    // 0x180f08614: add rdi, rsi
    rdi = v5753;

    // 0x180f08628: imul rsi, qword ptr [rsp + 0x60]
    rsi = v5776;

    // 0x180f0862e: add rax, qword ptr [rsp + 0xb8]
    rax = t215;

    // 0x180f08636: sub rax, r12
    rax = v5782;

    // 0x180f08643: add rdi, rax
    rdi = t216;

    // 0x180f08646: mov r8, qword ptr [rsp + 0x58]
    r8 = v4661;

    // 0x180f0864e: add rsi, r11
    rsi = t217;

    // 0x180f08651: add rsi, r12
    rsi = v5818;

    // 0x180f0865e: add rax, rsi
    rax = t218;

    // 0x180f08665: add rax, rdi
    rax = v5836;

    // 0x180f0867c: add rax, qword ptr [rsp + 0xd8]
    rax = t219;

    // 0x180f0868b: sub rcx, r15
    rcx = v5448;

    // 0x180f08698: add rax, rcx
    rax = t220;

    // 0x180f0869f: add rdx, qword ptr [rsp + 0x30]
    rdx = t221;

    // 0x180f086a4: add rdx, qword ptr [rsp + 0x78]
    rdx = t222;

    // 0x180f086a9: add rdx, qword ptr [rsp + 0x70]
    rdx = t223;

    // 0x180f086ae: add rdx, qword ptr [rsp + 8]
    rdx = t224;

    // 0x180f086b3: add rdx, r15
    rdx = v5942;

    // 0x180f086b6: add rdx, rax
    rdx = v5950;

    // 0x180f086c3: add rax, rdx
    rax = t225;

    // 0x180f086c6: add rax, qword ptr [rsp + 0xb0]
    rax = t226;

    // 0x180f086ce: mov r12, r10
    r12 = v5502;

    // 0x180f086d8: pop rbp
    rbp = v2057;

    // 0x18040068c: mov rsp, r12
    rsp = v5984;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4854;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5494;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5589;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5620;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5651;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5682;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5757;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18004a298: mov rdi, rcx
    rdi = v6026;

    // 0x18004a2a5: mov r15, rcx
    r15 = v6026;

    // 0x18004a2a8: imul r15, rax
    r15 = t227;

    // 0x18004a2ac: mov r8, r15
    r8 = v6200;

    // 0x18004a2af: shr r8, 0x20
    r8 = t228;

    // 0x18004a2b3: mov rcx, r15
    rcx = v6200;

    // 0x18004a2b6: shr rcx, 0x3c
    rcx = t229;

    // 0x18004a2ba: shr r8, cl
    r8 = t230;

    // 0x18004a40e: pop rbx
    rbx = v6046;

    // 0x18004a40f: pop rbp
    rbp = v6068;

    // 0x18004a410: pop rdi
    rdi = v6012;

    // 0x18004a411: pop rsi
    rsi = v6054;

    // 0x18004a412: pop r12
    r12 = v6048;

    // 0x18004a414: pop r13
    r13 = v6058;

    // 0x18004a416: pop r14
    r14 = v6038;

    // 0x18004a418: pop r15
    r15 = v6034;

    // 0x180390143: pop rax
    rax = v6196;

    // 0x18039025e: pop rbx
    rbx = v6248;

    // 0x18039025f: pop rax
    rax = v6337;

    // 0x1803901b4: pop rax
    rax = v6464;

    // 0x18137b1c3: mov rax, qword ptr [r12]
    rax = v6891;

    // 0x180a55545: mov rbp, rsp
    rbp = v6984;

    // 0x180a5554f: mov rsi, r12
    rsi = v6887;

    // 0x180a55552: mov rax, qword ptr [r12]
    rax = v6924;

    // 0x180a5555d: mov r12, qword ptr [r12 + 8]
    r12 = v6254;

    // 0x180a55562: mov rax, qword ptr [rsi + 0x38]
    rax = v6222;

    // 0x180a5556a: mov r8, qword ptr [rsi + 0xc0]
    r8 = v6612;

    // 0x180a55571: mov rbx, qword ptr [rsi + 0x198]
    rbx = v6945;

    // 0x180a555b1: mov r10, rcx
    r10 = v7082;

    // 0x180a555b7: mov rdi, r10
    rdi = v7086;

    // 0x180a555ca: mov r14, qword ptr [rsi + 0x50]
    r14 = v6448;

    // 0x180a555ce: imul r9, r13
    r9 = v7106;

    // 0x180a555df: mov rax, qword ptr [rsi + 0x78]
    rax = v6215;

    // 0x180a555ee: mov rdi, qword ptr [rsi + 0x80]
    rdi = v6028;

    // 0x180a555fc: mov rdi, qword ptr [rsi + 0xa0]
    rdi = v6269;

    // 0x180a5560a: mov rax, qword ptr [rsi + 0xb8]
    rax = v6266;

    // 0x180a55615: mov rdi, qword ptr [rsi + 0xc8]
    rdi = v6040;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    rdi = t231;

    // 0x180a55630: mov rax, qword ptr [rsi + 0xf8]
    rax = v6260;

    // 0x180a5563b: mov rax, qword ptr [rsi + 0x170]
    rax = v6625;

    // 0x180a55665: mov rdx, r10
    rdx = v7086;

    // 0x180a55678: imul r9, r13
    r9 = v7290;

    // 0x180a55692: mov r11, rcx
    r11 = v7327;

    // 0x180a556ea: mov rsi, rbx
    rsi = v7038;

    // 0x180a556fa: imul r9, r11
    r9 = v7347;

    // 0x180a5573d: imul r9, r11
    r9 = v7507;

    // 0x180a55769: mov rdx, r14
    rdx = v7114;

    // 0x180a5578f: imul rcx, r13
    rcx = v7613;

    // 0x180a557bb: mov rdx, r10
    rdx = v7086;

    // 0x180a557c1: sub rdx, r9
    rdx = v7677;

    // 0x180a557d4: add rcx, r9
    rcx = v7703;

    // 0x180a557db: add rcx, r11
    rcx = v7711;

    // 0x180a557fd: mov rcx, r10
    rcx = v7086;

    // 0x180a55833: add rdx, r11
    rdx = v7825;

    // 0x180a55851: mov rdi, rsi
    rdi = v7418;

    // 0x180a5586f: add rdx, rcx
    rdx = v7898;

    // 0x180a5587c: mov r9, qword ptr [rbp - 0x20]
    r9 = v7376;

    // 0x180a55880: mov r10, r9
    r10 = v7916;

    // 0x180a55883: xor r10, r8
    r10 = v7914;

    // 0x180a5588a: mov rcx, r10
    rcx = v7927;

    // 0x180a55891: mov rax, r10
    rax = v7927;

    // 0x180a558a5: mov rbx, r9
    rbx = v7916;

    // 0x180a558a8: mov rsi, r9
    rsi = v7916;

    // 0x180a558ab: xor rbx, r11
    rbx = v7956;

    // 0x180a558b2: mov rcx, rbx
    rcx = v7969;

    // 0x180a558b9: mov r9, rbx
    r9 = v7969;

    // 0x180a558db: mov r11, rsi
    r11 = v7960;

    // 0x180a558de: xor r11, r10
    r11 = v8020;

    // 0x180a558e5: mov rcx, r11
    rcx = v8031;

    // 0x180a558ec: mov r8, r11
    r8 = v8031;

    // 0x180a5590a: mov r11, rsi
    r11 = v7960;

    // 0x180a5590d: mov r14, rsi
    r14 = v7960;

    // 0x180a55910: xor r11, r10
    r11 = v8078;

    // 0x180a55917: mov rcx, r11
    rcx = v8091;

    // 0x180a5591e: mov rbx, r11
    rbx = v8091;

    // 0x180a55980: xor r14, r11
    r14 = v8217;

    // 0x180a55987: mov rcx, r14
    rcx = v8226;

    // 0x180a5598e: mov r15, r14
    r15 = v8226;

    // 0x180a559c8: mov rbx, r12
    rbx = v7021;

    // 0x180a559cb: xor rbx, r11
    rbx = t232;

    // 0x180a559ce: imul rbx, r11
    rbx = t233;

    // 0x180a559d2: mov rcx, rbx
    rcx = v8316;

    // 0x180a559d5: shr rcx, 0x3c
    rcx = t234;

    // 0x180a559d9: mov r9, rbx
    r9 = v8316;

    // 0x180a559dc: shr r9, 0x20
    r9 = t235;

    // 0x180a559e0: shr r9, cl
    r9 = t236;

    // 0x180a559e3: xor r9, rbx
    r9 = t237;

    // 0x180a559f0: mov r15, r12
    r15 = v7021;

    // 0x180a559f3: xor r15, r14
    r15 = t238;

    // 0x180a559f6: imul r15, r14
    r15 = t239;

    // 0x180a559fa: mov rcx, r15
    rcx = v8363;

    // 0x180a559fd: shr rcx, 0x3c
    rcx = t240;

    // 0x180a55a01: mov rbx, r15
    rbx = v8363;

    // 0x180a55a04: shr rbx, 0x20
    rbx = t241;

    // 0x180a55a08: shr rbx, cl
    rbx = t242;

    // 0x180a55a0b: imul r9, r11
    r9 = t243;

    // 0x180a55a0f: xor rbx, r15
    rbx = t244;

    // 0x180a55a12: imul rbx, r14
    rbx = t245;

    // 0x180a55a16: xor rbx, r9
    rbx = t246;

    // 0x180a55a23: mov r14, r12
    r14 = v7021;

    // 0x180a55a26: xor r14, r11
    r14 = t247;

    // 0x180a55a29: imul r14, r11
    r14 = t248;

    // 0x180a55a2d: mov rcx, r14
    rcx = v8425;

    // 0x180a55a30: shr rcx, 0x3c
    rcx = t249;

    // 0x180a55a34: mov r15, r14
    r15 = v8425;

    // 0x180a55a37: shr r15, 0x20
    r15 = t250;

    // 0x180a55a3b: shr r15, cl
    r15 = t251;

    // 0x180a55a48: xor rax, rbx
    rax = t252;

    // 0x180a55a52: xor r15, r14
    r15 = t253;

    // 0x180a55a55: imul r15, r11
    r15 = t254;

    // 0x180a55a59: xor r15, r9
    r15 = t255;

    // 0x180a55a66: xor rcx, r15
    rcx = t256;

    // 0x180a55a69: mov rsi, rcx
    rsi = v8494;

    // 0x180a55a7d: mov rbx, r12
    rbx = v7021;

    // 0x180a55a80: xor rbx, r11
    rbx = t257;

    // 0x180a55a83: imul rbx, r11
    rbx = t258;

    // 0x180a55a87: mov rcx, rbx
    rcx = v8525;

    // 0x180a55a8a: shr rcx, 0x3c
    rcx = t259;

    // 0x180a55a8e: mov r14, rbx
    r14 = v8525;

    // 0x180a55a91: shr r14, 0x20
    r14 = t260;

    // 0x180a55a95: shr r14, cl
    r14 = t261;

    // 0x180a55a98: xor r14, rbx
    r14 = t262;

    // 0x180a55a9b: imul r14, r11
    r14 = t263;

    // 0x180a55a9f: xor r14, r9
    r14 = t264;

    // 0x180a55aac: xor rcx, r14
    rcx = t265;

    // 0x180a55aaf: mov rbx, rcx
    rbx = v8574;

    // 0x180a55ac0: mov r15, qword ptr [rbp - 0x68]
    r15 = v7418;

    // 0x180a55ad1: sub r11, r8
    r11 = v8609;

    // 0x180a55adb: imul r11, rcx
    r11 = v8611;

    // 0x180a55adf: mov rcx, rsi
    rcx = v8501;

    // 0x180a55ae2: or rcx, rax
    rcx = t266;

    // 0x180a55ae7: or rcx, rbx
    rcx = t267;

    // 0x180a55aea: sete al
    rax = t268;

    // 0x180a55af7: xor r12, rbx
    r12 = t269;

    // 0x180a55afa: imul r12, rbx
    r12 = t270;

    // 0x180a55afe: mov rcx, r12
    rcx = v8670;

    // 0x180a55b01: shr rcx, 0x3c
    rcx = t271;

    // 0x180a55b05: mov r14, r12
    r14 = v8670;

    // 0x180a55b08: shr r14, 0x20
    r14 = t272;

    // 0x180a55b0c: shr r14, cl
    r14 = t273;

    // 0x180a55b1d: and eax, r13d
    rax = t274;

    // 0x180a55b24: xor r14, r12
    r14 = t275;

    // 0x180a55b27: imul r14, rbx
    r14 = t276;

    // 0x180a55b2b: xor r14, r9
    r14 = t277;

    // 0x180a55b2e: add r11, r8
    r11 = v8632;

    // 0x180a55b31: sub r14, r11
    r14 = t278;

    // 0x180a55b3e: add rdx, r14
    rdx = t279;

    // 0x180a55b41: imul rdx, rax
    rdx = t280;

    // 0x180a55b45: add rdx, r11
    rdx = t281;

    // 0x180a55b52: mov r13, qword ptr [rbp - 0x40]
    r13 = v7733;

    // 0x180a55b56: mov r8, r13
    r8 = v8782;

    // 0x180a55b59: xor r8, rax
    r8 = v8780;

    // 0x180a55b60: mov rcx, r8
    rcx = v8793;

    // 0x180a55b67: mov rsi, r8
    rsi = v8793;

    // 0x180a55b7e: mov r10, r13
    r10 = v8782;

    // 0x180a55b81: xor r10, r9
    r10 = v8829;

    // 0x180a55b88: mov rcx, r10
    rcx = v8840;

    // 0x180a55b8f: mov r8, r10
    r8 = v8840;

    // 0x180a55bb1: mov r9, r13
    r9 = v8782;

    // 0x180a55bb4: xor r9, rax
    r9 = v8891;

    // 0x180a55bbb: mov rcx, r9
    rcx = v8902;

    // 0x180a55bc2: mov r10, r9
    r10 = v8902;

    // 0x180a55bf3: mov r9, qword ptr [rbp - 0x18]
    r9 = v7406;

    // 0x180a55c04: sub r12, rdx
    r12 = t282;

    // 0x180a55c25: mov r8, r13
    r8 = v8782;

    // 0x180a55c28: xor r8, rdi
    r8 = v9021;

    // 0x180a55c2f: mov rcx, r8
    rcx = v9032;

    // 0x180a55c36: mov r9, r8
    r9 = v9032;

    // 0x180a55c5d: mov r9, rdi
    r9 = v9096;

    // 0x180a55c6a: mov r8, r13
    r8 = v8782;

    // 0x180a55c6d: xor r8, rdi
    r8 = v9100;

    // 0x180a55c74: mov rcx, r8
    rcx = v9111;

    // 0x180a55c7b: mov r10, r8
    r10 = v9111;

    // 0x180a55c8b: mov rax, r9
    rax = v9142;

    // 0x180a55ca3: mov rdi, r10
    rdi = v9173;

    // 0x180a55ca6: sub rdi, rdx
    rdi = t283;

    // 0x180a55ca9: sub rdi, r12
    rdi = v9193;

    // 0x180a55cb6: mov r11, qword ptr [rbp - 0x78]
    r11 = v7241;

    // 0x180a55cba: mov r10, r11
    r10 = v9211;

    // 0x180a55cc4: mov rcx, r10
    rcx = v9222;

    // 0x180a55ccb: mov r8, r10
    r8 = v9222;

    // 0x180a55cdf: add rsi, rdi
    rsi = t284;

    // 0x180a55cf3: mov r9, r11
    r9 = v9211;

    // 0x180a55cfd: mov rcx, r9
    rcx = v9283;

    // 0x180a55d04: mov r10, r9
    r10 = v9283;

    // 0x180a55d2f: mov r10, r11
    r10 = v9211;

    // 0x180a55d32: mov r14, r11
    r14 = v9211;

    // 0x180a55d3c: mov rcx, r10
    rcx = v9352;

    // 0x180a55d43: mov r11, r10
    r11 = v9352;

    // 0x180a55d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v7372;

    // 0x180a55d76: add rdi, rdx
    rdi = v8772;

    // 0x180a55d83: sub r10, rdi
    r10 = t285;

    // 0x180a55da5: mov r11, r14
    r11 = v9343;

    // 0x180a55da8: mov rax, r14
    rax = v9343;

    // 0x180a55db2: mov rcx, r11
    rcx = v9482;

    // 0x180a55db9: mov r14, r11
    r14 = v9482;

    // 0x180a55de4: mov r14, r9
    r14 = v9553;

    // 0x180a55df1: mov r11, rax
    r11 = v9473;

    // 0x180a55dfb: mov rcx, r11
    rcx = v9568;

    // 0x180a55e02: mov rax, r11
    rax = v9568;

    // 0x180a55e20: mov rcx, rax
    rcx = v9617;

    // 0x180a55e23: sub rcx, rdx
    rcx = t286;

    // 0x180a55e26: sub rcx, r12
    rcx = v9637;

    // 0x180a55e29: sub rcx, rsi
    rcx = v9645;

    // 0x180a55e2c: sub rcx, r10
    rcx = v9653;

    // 0x180a55e39: add rax, rcx
    rax = t287;

    // 0x180a55e3c: add rdi, qword ptr [rbp - 0x88]
    rdi = t288;

    // 0x180a55e43: add rdi, r10
    rdi = v9679;

    // 0x180a55e50: add rcx, rdi
    rcx = t289;

    // 0x180a55e5e: add rcx, rax
    rcx = v9697;

    // 0x180a55e68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8706;

    // 0x180a55e6c: or rdi, qword ptr [rbp - 0x28]
    rdi = t290;

    // 0x180a55e74: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7023;

    // 0x180a55e78: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7256;

    // 0x180a55e7c: sub rcx, rdx
    rcx = v9759;

    // 0x180a55e7f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8287;

    // 0x180a55e83: mov rax, rsi
    rax = v9771;

    // 0x180a55e8a: mov r8, rcx
    r8 = v9763;

    // 0x180a55e8d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7228;

    // 0x180a55e91: sub rcx, rdx
    rcx = v9781;

    // 0x180a55e94: sub rcx, rax
    rcx = v9783;

    // 0x180a55e97: sub r8, rax
    r8 = v9779;

    // 0x180a55e9a: add rax, rdx
    rax = v9761;

    // 0x180a55e9d: imul rcx, rdi
    rcx = t291;

    // 0x180a55ea1: add rax, rcx
    rax = v9815;

    // 0x180a55ea4: sub r8, rcx
    r8 = t292;

    // 0x180a55ea7: or r14, r13
    r14 = v9443;

    // 0x180a55eb1: mov rcx, r14
    rcx = v9835;

    // 0x180a55eb4: or rcx, qword ptr [rbp - 0x50]
    rcx = v8988;

    // 0x180a55ebc: or rcx, qword ptr [rbp - 0x18]
    rcx = v9142;

    // 0x180a55ec8: add r8, rax
    r8 = v9819;

    // 0x180a55ecf: mov r15, qword ptr [rbp - 0x40]
    r15 = v7733;

    // 0x180a55ed6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7188;

    // 0x180a55eda: or eax, ecx
    rax = t293;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    r10 = t294;

    // 0x180a55ee0: mov rdx, rcx
    rdx = v9918;

    // 0x180a55ee3: mov ebx, r10d
    rbx = t294;

    // 0x180a55ee9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7376;

    // 0x180a55eed: mov r9, rcx
    r9 = v9943;

    // 0x180a55efa: mov rax, qword ptr [rbp - 0x10]
    rax = v7147;

    // 0x180a55efe: sub rax, rcx
    rax = v9966;

    // 0x180a55f05: mov r13, rsi
    r13 = v9771;

    // 0x180a55f0c: sub r9, r13
    r9 = v9947;

    // 0x180a55f14: mov r8d, edx
    r8 = t295;

    // 0x180a55f17: and r8d, esi
    r8 = t296;

    // 0x180a55f1a: and ebx, esi
    rbx = t297;

    // 0x180a55f1f: shr rdx, 0x1b
    rdx = t298;

    // 0x180a55f23: mov r14d, edx
    r14 = t299;

    // 0x180a55f26: and r14d, esi
    r14 = t300;

    // 0x180a55f29: mov rax, r15
    rax = v9914;

    // 0x180a55f30: lea r11d, [rax + rdx]
    r11 = t301;

    // 0x180a55f34: or edx, eax
    rdx = t302;

    // 0x180a55f3b: seta dil
    rdi = t303;

    // 0x180a55f45: seta r12b
    r12 = t304;

    // 0x180a55f49: add r11d, edi
    r11 = t305;

    // 0x180a55f4c: mov ebx, r11d
    rbx = t305;

    // 0x180a55f4f: and ebx, esi
    rbx = t306;

    // 0x180a55f51: sub r11d, edx
    r11 = t307;

    // 0x180a55f54: sub r11d, r12d
    r11 = t308;

    // 0x180a55f57: and esi, r11d
    rsi = t309;

    // 0x180a55f5a: shl r11, 0x1b
    r11 = t310;

    // 0x180a55f5e: or r10, r11
    r10 = v10146;

    // 0x180a55f65: mov r8, qword ptr [rbp - 0x60]
    r8 = v7188;

    // 0x180a55f69: shr r8, 0x36
    r8 = t311;

    // 0x180a55f70: or r11d, r8d
    r11 = t312;

    // 0x180a55f78: seta cl
    rcx = t313;

    // 0x180a55f7b: add eax, edi
    rax = t314;

    // 0x180a55f85: sete r14b
    r14 = t315;

    // 0x180a55f89: and r14d, edi
    r14 = t316;

    // 0x180a55f8c: or r14d, ecx
    r14 = t317;

    // 0x180a55f93: seta al
    rax = t318;

    // 0x180a55f96: add edx, r12d
    rdx = t319;

    // 0x180a55f99: neg edx
    rdx = t320;

    // 0x180a55fa3: sete cl
    rcx = t321;

    // 0x180a55fa6: and ecx, r12d
    rcx = t322;

    // 0x180a55fa9: or ecx, eax
    rcx = t323;

    // 0x180a55fab: add ecx, r11d
    rcx = t324;

    // 0x180a55fae: add r15d, r8d
    r15 = t325;

    // 0x180a55fb1: add r15d, r14d
    r15 = t326;

    // 0x180a55fb4: sub r15d, ecx
    r15 = t327;

    // 0x180a55fc1: and rbx, r10
    rbx = t328;

    // 0x180a55fc4: shl r15, 0x36
    r15 = t329;

    // 0x180a55fc8: or rbx, r15
    rbx = t330;

    // 0x180a55fcb: lea rax, [r9 + rbx]
    rax = v10363;

    // 0x180a55fcf: mov r12, qword ptr [rbp - 0x48]
    r12 = v9741;

    // 0x180a55fd3: imul rax, r12
    rax = t331;

    // 0x180a55fd7: add r13, rax
    r13 = v10374;

    // 0x180a55fda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7733;

    // 0x180a55fde: add r9, rcx
    r9 = v10386;

    // 0x180a55fe1: sub r9, rax
    r9 = t332;

    // 0x180a55fe4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9968;

    // 0x180a55fe8: sub rdx, r13
    rdx = t333;

    // 0x180a55feb: mov rax, qword ptr [rbp - 0x20]
    rax = v7376;

    // 0x180a55fef: add rax, r13
    rax = v10378;

    // 0x180a55ff2: mov r14, qword ptr [rbp - 0x50]
    r14 = v8988;

    // 0x180a55ffa: add rax, r9
    rax = v10416;

    // 0x180a55ffd: sub rdx, r9
    rdx = v10406;

    // 0x180a56000: mov r15, qword ptr [rbp - 0x18]
    r15 = v9142;

    // 0x180a56004: mov r11, qword ptr [rbp - 0x90]
    r11 = v9835;

    // 0x180a5600b: or r11, r15
    r11 = v10446;

    // 0x180a56012: add rdx, rax
    rdx = v10430;

    // 0x180a56019: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7162;

    // 0x180a56020: mov rdx, rcx
    rdx = v10386;

    // 0x180a56023: sub r9, rcx
    r9 = v10480;

    // 0x180a56026: mov r8, qword ptr [rbp - 0x70]
    r8 = v8287;

    // 0x180a5602a: mov rcx, r8
    rcx = v10492;

    // 0x180a5603b: mov r13, qword ptr [rbp - 0x68]
    r13 = v7418;

    // 0x180a56042: add rdx, rcx
    rdx = v10496;

    // 0x180a56045: sub rsi, rdx
    rsi = v10504;

    // 0x180a56055: imul rax, r12
    rax = t334;

    // 0x180a56066: sub rsi, rdx
    rsi = v10543;

    // 0x180a56069: sub rsi, rax
    rsi = t335;

    // 0x180a56076: add rdi, rsi
    rdi = t336;

    // 0x180a56079: add rcx, rax
    rcx = v10537;

    // 0x180a5607c: mov rsi, r9
    rsi = v10484;

    // 0x180a5607f: sub rsi, rcx
    rsi = t337;

    // 0x180a56086: sub rsi, rdi
    rsi = v10586;

    // 0x180a5608d: add rax, rdx
    rax = v10537;

    // 0x180a56090: add rax, rdi
    rax = v10610;

    // 0x180a56093: add rax, rsi
    rax = v10618;

    // 0x180a56096: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7175;

    // 0x180a5609d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7256;

    // 0x180a560a1: sub rcx, rsi
    rcx = v10634;

    // 0x180a560a4: mov r10, qword ptr [rbp - 0x28]
    r10 = v9855;

    // 0x180a560a8: or r10, r12
    r10 = v10372;

    // 0x180a560ab: mov rdi, r8
    rdi = v10492;

    // 0x180a560ae: or r10, r8
    r10 = v10648;

    // 0x180a560b1: or r10, r15
    r10 = v10657;

    // 0x180a560b4: imul r10, rcx
    r10 = t338;

    // 0x180a560b8: add r10, rsi
    r10 = v10671;

    // 0x180a560bb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7188;

    // 0x180a560bf: mov r8, qword ptr [rbp - 0x20]
    r8 = v7376;

    // 0x180a560c3: sub rsi, r8
    rsi = v10683;

    // 0x180a560c6: mov rcx, rdi
    rcx = v10655;

    // 0x180a560c9: mov r11, rdi
    r11 = v10655;

    // 0x180a560d0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9947;

    // 0x180a560d7: sub rdi, rcx
    rdi = v10703;

    // 0x180a560da: add rdi, rbx
    rdi = v10363;

    // 0x180a560dd: add r8, rcx
    r8 = v10699;

    // 0x180a560e0: sub rsi, rcx
    rsi = v10687;

    // 0x180a560e3: imul rdi, r12
    rdi = t339;

    // 0x180a560e7: add r8, rdi
    r8 = v10737;

    // 0x180a560ea: mov rcx, r8
    rcx = v10741;

    // 0x180a560ed: sub rsi, rdi
    rsi = t340;

    // 0x180a560f0: mov r8, qword ptr [rbp - 0x38]
    r8 = v9873;

    // 0x180a560f8: add rsi, rcx
    rsi = v10749;

    // 0x180a560fb: mov r9, rsi
    r9 = v10765;

    // 0x180a560fe: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8574;

    // 0x180a56105: or rbx, qword ptr [rbp - 0xc8]
    rbx = t341;

    // 0x180a56111: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7215;

    // 0x180a56118: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7201;

    // 0x180a5611f: sub rdi, rsi
    rdi = t342;

    // 0x180a56127: or rbx, qword ptr [rbp - 0xd0]
    rbx = t343;

    // 0x180a5612e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9720;

    // 0x180a56135: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7006;

    // 0x180a56140: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9895;

    // 0x180a56148: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10461;

    // 0x180a56165: setne al
    rax = t344;

    // 0x180a56168: or al, dl
    rax = t344;

    // 0x180a5616a: and al, cl
    rax = t345;

    // 0x180a5616c: movzx eax, al
    rax = t346;

    // 0x180a5616f: or rax, r8
    rax = v10908;

    // 0x180a56172: mov rcx, rdi
    rcx = v10792;

    // 0x180a56175: imul rcx, rax
    rcx = t347;

    // 0x180a56179: add rcx, rsi
    rcx = t348;

    // 0x180a56183: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7241;

    // 0x180a56187: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7807;

    // 0x180a5618e: sub rcx, rdx
    rcx = v10942;

    // 0x180a56191: imul rcx, rax
    rcx = t349;

    // 0x180a56195: add rcx, rdx
    rcx = v10954;

    // 0x180a5619f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8173;

    // 0x180a561a6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9173;

    // 0x180a561c1: add rax, rcx
    rax = v10977;

    // 0x180a561d1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9443;

    // 0x180a561dc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9617;

    // 0x180a561e3: sub rdx, rcx
    rdx = v11029;

    // 0x180a561e6: mov rsi, rdx
    rsi = v11037;

    // 0x180a561fd: add rax, rcx
    rax = v11057;

    // 0x180a5620d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9599;

    // 0x180a56218: add rcx, rdx
    rcx = v11075;

    // 0x180a56248: add rcx, rdx
    rcx = v11120;

    // 0x180a5624b: imul rcx, r12
    rcx = t350;

    // 0x180a5624f: sub rdx, rcx
    rdx = t351;

    // 0x180a5625c: add rsi, rdx
    rsi = t352;

    // 0x180a56264: sub rdx, rsi
    rdx = v11134;

    // 0x180a56271: add rdi, rdx
    rdi = t353;

    // 0x180a56278: sub rdx, rdi
    rdx = v11156;

    // 0x180a56285: add r8, rdx
    r8 = t354;

    // 0x180a5628c: sub rdx, r8
    rdx = v11178;

    // 0x180a56299: add r9, rdx
    r9 = t355;

    // 0x180a562a0: add rax, qword ptr [rbp - 0x110]
    rax = v7114;

    // 0x180a562a7: add rax, rcx
    rax = t356;

    // 0x180a562aa: add rax, rsi
    rax = v11230;

    // 0x180a562ad: add rax, rdi
    rax = v11238;

    // 0x180a562b0: add rax, r8
    rax = v11246;

    // 0x180a562b3: add rax, r9
    rax = v11254;

    // 0x180a562c0: add rcx, rax
    rcx = t357;

    // 0x180a562c3: add rcx, r14
    rcx = t358;

    // 0x180a562c6: mov r12, r13
    r12 = v10818;

    // 0x180a562d0: pop rbp
    rbp = v6251;

    // 0x18039cf96: mov rsp, r12
    rsp = v11288;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6254;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10831;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10844;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10626;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6030;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10675;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10773;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10923;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6461;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6260;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6257;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6263;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10958;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6251;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6072;

    // 0x1801ddadf: mov r15, r8
    r15 = v11322;

    // 0x1801ddae2: mov r14, rdx
    r14 = v11332;

    // 0x1801ddae5: mov rax, rcx
    rax = v11330;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t359;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7807;

    // 0x1801ddb01: imul r8, rdx
    r8 = t360;

    // 0x1801ddb05: mov rdi, r8
    rdi = v11510;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t361;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v11510;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t362;

    // 0x1801ddb13: shr rdi, cl
    rdi = t363;

    // 0x1801ddb16: xor rdi, r8
    rdi = t364;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t365;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t366;

    // 0x1801ddb24: or rsi, rax
    rsi = v11502;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t367;

    // 0x1801ddb42: imul rax, rdi
    rax = t368;

    // 0x1801ddb50: xor rcx, r15
    rcx = t369;

    // 0x1801ddb53: xor rcx, rax
    rcx = t370;

    // 0x1801ddb60: imul rax, rdi
    rax = t371;

    // 0x1801ddb6b: sub r8, rax
    r8 = t372;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v11585;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t380;
    *(uint8_t*)0x7fff001fee7e = t381;
    *(uint8_t*)0x7fff001fee7d = t382;
    *(uint8_t*)0x7fff001fee7c = t383;
    *(uint8_t*)0x7fff001fee7b = t384;
    *(uint8_t*)0x7fff001fee7a = t385;
    *(uint8_t*)0x7fff001fee79 = t386;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t394;
    *(uint8_t*)0x7fff001feebe = t395;
    *(uint8_t*)0x7fff001feebd = t396;
    *(uint8_t*)0x7fff001feebc = t397;
    *(uint8_t*)0x7fff001feebb = t398;
    *(uint8_t*)0x7fff001feeba = t399;
    *(uint8_t*)0x7fff001feeb9 = t400;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t401;
    *(uint8_t*)0x7fff001feec6 = t402;
    *(uint8_t*)0x7fff001feec5 = t403;
    *(uint8_t*)0x7fff001feec4 = t404;
    *(uint8_t*)0x7fff001feec3 = t405;
    *(uint8_t*)0x7fff001feec2 = t406;
    *(uint8_t*)0x7fff001feec1 = t407;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t408;
    *(uint8_t*)0x7fff001feee6 = t409;
    *(uint8_t*)0x7fff001feee5 = t410;
    *(uint8_t*)0x7fff001feee4 = t411;
    *(uint8_t*)0x7fff001feee3 = t412;
    *(uint8_t*)0x7fff001feee2 = t413;
    *(uint8_t*)0x7fff001feee1 = t414;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t415;
    *(uint8_t*)0x7fff001feefe = t416;
    *(uint8_t*)0x7fff001feefd = t417;
    *(uint8_t*)0x7fff001feefc = t418;
    *(uint8_t*)0x7fff001feefb = t419;
    *(uint8_t*)0x7fff001feefa = t420;
    *(uint8_t*)0x7fff001feef9 = t421;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t422;
    *(uint8_t*)0x7fff001fef0e = t423;
    *(uint8_t*)0x7fff001fef0d = t424;
    *(uint8_t*)0x7fff001fef0c = t425;
    *(uint8_t*)0x7fff001fef0b = t426;
    *(uint8_t*)0x7fff001fef0a = t427;
    *(uint8_t*)0x7fff001fef09 = t428;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t443;
    *(uint8_t*)0x7fff001fef7e = t444;
    *(uint8_t*)0x7fff001fef7d = t445;
    *(uint8_t*)0x7fff001fef7c = t446;
    *(uint8_t*)0x7fff001fef7b = t447;
    *(uint8_t*)0x7fff001fef7a = t448;
    *(uint8_t*)0x7fff001fef79 = t449;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t450;
    *(uint8_t*)0x7fff001fefbe = t451;
    *(uint8_t*)0x7fff001fefbd = t452;
    *(uint8_t*)0x7fff001fefbc = t453;
    *(uint8_t*)0x7fff001fefbb = t454;
    *(uint8_t*)0x7fff001fefba = t455;
    *(uint8_t*)0x7fff001fefb9 = t456;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f28b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18162d46f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18162d47d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18162d48f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18162d4a1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18162d4b6: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180f07be4: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f07d1b: cmp r9, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x180f07d26: and ecx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x180f07d28: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed5f = t459;
    *(uint8_t*)0x7fff001fed5e = t460;
    *(uint8_t*)0x7fff001fed5d = t461;
    *(uint8_t*)0x7fff001fed5c = t462;
    *(uint8_t*)0x7fff001fed5b = t463;
    *(uint8_t*)0x7fff001fed5a = t464;
    *(uint8_t*)0x7fff001fed59 = t465;
    *(uint64_t*)0x7fff001fed58 = v3173;

    // 0x180f07d3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x380d079331da452b;

    // 0x180f07d4f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x380d079331da452c;

    // 0x180f07d63: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fedb0 = v3232;

    // 0x180f07e33: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fed87 = t466;
    *(uint8_t*)0x7fff001fed86 = t467;
    *(uint8_t*)0x7fff001fed85 = t468;
    *(uint8_t*)0x7fff001fed84 = t469;
    *(uint8_t*)0x7fff001fed83 = t470;
    *(uint8_t*)0x7fff001fed82 = t471;
    *(uint8_t*)0x7fff001fed81 = t472;
    *(uint64_t*)0x7fff001fed80 = v3381;

    // 0x180f07e9e: and ebx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x180f07ea0: mov qword ptr [rsp + 0xd0], rbx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v3601;

    // 0x180f07eb2: mov qword ptr [rsp + 0xd8], r11
    *(uint8_t*)0x7fff001fee2f = t481;
    *(uint8_t*)0x7fff001fee2e = t482;
    *(uint8_t*)0x7fff001fee2d = t483;
    *(uint8_t*)0x7fff001fee2c = t484;
    *(uint8_t*)0x7fff001fee2b = t485;
    *(uint8_t*)0x7fff001fee2a = t486;
    *(uint8_t*)0x7fff001fee29 = t487;
    *(uint64_t*)0x7fff001fee28 = v3630;

    // 0x180f07ede: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94bf3626707dd59;

    // 0x180f07ef2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94bf3626707dd5a;

    // 0x180f07f8f: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed77 = t488;
    *(uint8_t*)0x7fff001fed76 = t489;
    *(uint8_t*)0x7fff001fed75 = t490;
    *(uint8_t*)0x7fff001fed74 = t491;
    *(uint8_t*)0x7fff001fed73 = t492;
    *(uint8_t*)0x7fff001fed72 = t493;
    *(uint8_t*)0x7fff001fed71 = t494;
    *(uint64_t*)0x7fff001fed70 = v3874;

    // 0x180f07fab: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed7f = t495;
    *(uint8_t*)0x7fff001fed7e = t496;
    *(uint8_t*)0x7fff001fed7d = t497;
    *(uint8_t*)0x7fff001fed7c = t498;
    *(uint8_t*)0x7fff001fed7b = t499;
    *(uint8_t*)0x7fff001fed7a = t500;
    *(uint8_t*)0x7fff001fed79 = t501;
    *(uint64_t*)0x7fff001fed78 = v3914;

    // 0x180f07fef: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed6f = t502;
    *(uint8_t*)0x7fff001fed6e = t503;
    *(uint8_t*)0x7fff001fed6d = t504;
    *(uint8_t*)0x7fff001fed6c = t505;
    *(uint8_t*)0x7fff001fed6b = t506;
    *(uint8_t*)0x7fff001fed6a = t507;
    *(uint8_t*)0x7fff001fed69 = t508;
    *(uint64_t*)0x7fff001fed68 = v3992;

    // 0x180f0800a: mov qword ptr [rsp + 0xc8], rcx
    *(uint64_t*)0x7fff001fee18 = v4031;

    // 0x180f08026: and r11d, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x180f08029: mov qword ptr [rsp + 0xc0], r11
    *(uint8_t*)0x7fff001fee17 = t510;
    *(uint8_t*)0x7fff001fee16 = t511;
    *(uint8_t*)0x7fff001fee15 = t512;
    *(uint8_t*)0x7fff001fee14 = t513;
    *(uint8_t*)0x7fff001fee13 = t514;
    *(uint8_t*)0x7fff001fee12 = t515;
    *(uint8_t*)0x7fff001fee11 = t516;
    *(uint64_t*)0x7fff001fee10 = v4074;

    // 0x180f0807e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd4ffda3f9d9b3dd0;

    // 0x180f08158: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001feda0 = v4412;

    // 0x180f0817b: mov qword ptr [rsp + 0x48], r13
    *(uint64_t*)0x7fff001fed98 = v4318;

    // 0x180f081b2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9be3bec341d36d8f;

    // 0x180f081f2: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001fee08 = v4599;

    // 0x180f08219: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001feda8 = v4661;

    // 0x180f08235: mov qword ptr [rsp + 0x98], r12
    *(uint64_t*)0x7fff001fede8 = v4581;

    // 0x180f08243: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee07 = t517;
    *(uint8_t*)0x7fff001fee06 = t518;
    *(uint8_t*)0x7fff001fee05 = t519;
    *(uint8_t*)0x7fff001fee04 = t520;
    *(uint8_t*)0x7fff001fee03 = t521;
    *(uint8_t*)0x7fff001fee02 = t522;
    *(uint8_t*)0x7fff001fee01 = t523;
    *(uint64_t*)0x7fff001fee00 = v4715;

    // 0x180f08281: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fed97 = t524;
    *(uint8_t*)0x7fff001fed96 = t525;
    *(uint8_t*)0x7fff001fed95 = t526;
    *(uint8_t*)0x7fff001fed94 = t527;
    *(uint8_t*)0x7fff001fed93 = t528;
    *(uint8_t*)0x7fff001fed92 = t529;
    *(uint8_t*)0x7fff001fed91 = t530;
    *(uint64_t*)0x7fff001fed90 = v4775;

    // 0x180f0828d: mov qword ptr [rsp + 0xa8], rax
    *(uint64_t*)0x7fff001fedf8 = v4788;

    // 0x180f0829c: mov qword ptr [rsp + 0xa0], r8
    *(uint8_t*)0x7fff001fedf7 = t531;
    *(uint8_t*)0x7fff001fedf6 = t532;
    *(uint8_t*)0x7fff001fedf5 = t533;
    *(uint8_t*)0x7fff001fedf4 = t534;
    *(uint8_t*)0x7fff001fedf3 = t535;
    *(uint8_t*)0x7fff001fedf2 = t536;
    *(uint8_t*)0x7fff001fedf1 = t537;
    *(uint64_t*)0x7fff001fedf0 = v4809;

    // 0x180f082dd: mov qword ptr [rsp + 0x80], rdx
    *(uint64_t*)0x7fff001fedd0 = v4440;

    // 0x180f082ef: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fede7 = t538;
    *(uint8_t*)0x7fff001fede6 = t539;
    *(uint8_t*)0x7fff001fede5 = t540;
    *(uint8_t*)0x7fff001fede4 = t541;
    *(uint8_t*)0x7fff001fede3 = t542;
    *(uint8_t*)0x7fff001fede2 = t543;
    *(uint8_t*)0x7fff001fede1 = t544;
    *(uint64_t*)0x7fff001fede0 = v4884;

    // 0x180f08304: mov qword ptr [rsp + 0x68], r10
    *(uint8_t*)0x7fff001fedbf = t545;
    *(uint8_t*)0x7fff001fedbe = t546;
    *(uint8_t*)0x7fff001fedbd = t547;
    *(uint8_t*)0x7fff001fedbc = t548;
    *(uint8_t*)0x7fff001fedbb = t549;
    *(uint8_t*)0x7fff001fedba = t550;
    *(uint8_t*)0x7fff001fedb9 = t551;
    *(uint64_t*)0x7fff001fedb8 = v4834;

    // 0x180f08320: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fed87 = t552;
    *(uint8_t*)0x7fff001fed86 = t553;
    *(uint8_t*)0x7fff001fed85 = t554;
    *(uint8_t*)0x7fff001fed84 = t555;
    *(uint8_t*)0x7fff001fed83 = t556;
    *(uint8_t*)0x7fff001fed82 = t557;
    *(uint8_t*)0x7fff001fed81 = t558;
    *(uint64_t*)0x7fff001fed80 = v4933;

    // 0x180f0832c: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001feddf = t559;
    *(uint8_t*)0x7fff001fedde = t560;
    *(uint8_t*)0x7fff001feddd = t561;
    *(uint8_t*)0x7fff001feddc = t562;
    *(uint8_t*)0x7fff001feddb = t563;
    *(uint8_t*)0x7fff001fedda = t564;
    *(uint8_t*)0x7fff001fedd9 = t565;
    *(uint64_t*)0x7fff001fedd8 = v4954;

    // 0x180f0834d: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fed68 = v5000;

    // 0x180f08359: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed77 = t566;
    *(uint8_t*)0x7fff001fed76 = t567;
    *(uint8_t*)0x7fff001fed75 = t568;
    *(uint8_t*)0x7fff001fed74 = t569;
    *(uint8_t*)0x7fff001fed73 = t570;
    *(uint8_t*)0x7fff001fed72 = t571;
    *(uint8_t*)0x7fff001fed71 = t572;
    *(uint64_t*)0x7fff001fed70 = v5013;

    // 0x180f08365: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed7f = t573;
    *(uint8_t*)0x7fff001fed7e = t574;
    *(uint8_t*)0x7fff001fed7d = t575;
    *(uint8_t*)0x7fff001fed7c = t576;
    *(uint8_t*)0x7fff001fed7b = t577;
    *(uint8_t*)0x7fff001fed7a = t578;
    *(uint8_t*)0x7fff001fed79 = t579;
    *(uint64_t*)0x7fff001fed78 = v5026;

    // 0x180f08371: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v4723;

    // 0x180f08374: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v4854;

    // 0x180f08378: setne byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fed56 = t594;
    *(uint8_t*)0x7fff001fed56 = t594;

    // 0x180f083d8: mov qword ptr [rsp + 0x78], r10
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v5129;

    // 0x180f083f1: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v5162;

    // 0x180f0840a: mov qword ptr [rsp + 8], r10
    *(uint8_t*)0x7fff001fed5f = t609;
    *(uint8_t*)0x7fff001fed5e = t610;
    *(uint8_t*)0x7fff001fed5d = t611;
    *(uint8_t*)0x7fff001fed5c = t612;
    *(uint8_t*)0x7fff001fed5b = t613;
    *(uint8_t*)0x7fff001fed5a = t614;
    *(uint8_t*)0x7fff001fed59 = t615;
    *(uint64_t*)0x7fff001fed58 = v5195;

    // 0x180f08474: mov qword ptr [rsp + 0x38], r9
    *(uint64_t*)0x7fff001fed88 = v5320;

    // 0x180f084ba: mov qword ptr [rsp + 0x10], r10
    *(uint8_t*)0x7fff001fed67 = t616;
    *(uint8_t*)0x7fff001fed66 = t617;
    *(uint8_t*)0x7fff001fed65 = t618;
    *(uint8_t*)0x7fff001fed64 = t619;
    *(uint8_t*)0x7fff001fed63 = t620;
    *(uint8_t*)0x7fff001fed62 = t621;
    *(uint8_t*)0x7fff001fed61 = t622;
    *(uint64_t*)0x7fff001fed60 = v5399;

    // 0x180f084f8: movzx ebp, bpl
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x180f08520: mov qword ptr [r10 + 0x78], rbp
    *(uint8_t*)0x7fff001feebf = t625;
    *(uint8_t*)0x7fff001feebe = t626;
    *(uint8_t*)0x7fff001feebd = t627;
    *(uint8_t*)0x7fff001feebc = t628;
    *(uint8_t*)0x7fff001feebb = t629;
    *(uint8_t*)0x7fff001feeba = t630;
    *(uint8_t*)0x7fff001feeb9 = t631;
    *(uint64_t*)0x7fff001feeb8 = v5494;

    // 0x180f0856f: mov qword ptr [r10 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t632;
    *(uint8_t*)0x7fff001feec6 = t633;
    *(uint8_t*)0x7fff001feec5 = t634;
    *(uint8_t*)0x7fff001feec4 = t635;
    *(uint8_t*)0x7fff001feec3 = t636;
    *(uint8_t*)0x7fff001feec2 = t637;
    *(uint8_t*)0x7fff001feec1 = t638;
    *(uint64_t*)0x7fff001feec0 = v5589;

    // 0x180f08590: mov qword ptr [r10 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v5620;

    // 0x180f085b1: mov qword ptr [r10 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t639;
    *(uint8_t*)0x7fff001feee6 = t640;
    *(uint8_t*)0x7fff001feee5 = t641;
    *(uint8_t*)0x7fff001feee4 = t642;
    *(uint8_t*)0x7fff001feee3 = t643;
    *(uint8_t*)0x7fff001feee2 = t644;
    *(uint8_t*)0x7fff001feee1 = t645;
    *(uint64_t*)0x7fff001feee0 = v5651;

    // 0x180f085d2: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t646;
    *(uint8_t*)0x7fff001fef0e = t647;
    *(uint8_t*)0x7fff001fef0d = t648;
    *(uint8_t*)0x7fff001fef0c = t649;
    *(uint8_t*)0x7fff001fef0b = t650;
    *(uint8_t*)0x7fff001fef0a = t651;
    *(uint8_t*)0x7fff001fef09 = t652;
    *(uint64_t*)0x7fff001fef08 = v5682;

    // 0x180f08617: mov qword ptr [r10 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v5757;

    // 0x180f08668: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t653;
    *(uint8_t*)0x7fff001fefde = t654;
    *(uint8_t*)0x7fff001fefdd = t655;
    *(uint8_t*)0x7fff001fefdc = t656;
    *(uint8_t*)0x7fff001fefdb = t657;
    *(uint8_t*)0x7fff001fefda = t658;
    *(uint8_t*)0x7fff001fefd9 = t659;
    *(uint64_t*)0x7fff001fefd8 = v5848;

    // 0x180f08684: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t660;
    *(uint8_t*)0x7fff001feff6 = t661;
    *(uint8_t*)0x7fff001feff5 = t662;
    *(uint8_t*)0x7fff001feff4 = t663;
    *(uint8_t*)0x7fff001feff3 = t664;
    *(uint8_t*)0x7fff001feff2 = t665;
    *(uint8_t*)0x7fff001feff1 = t666;
    *(uint64_t*)0x7fff001feff0 = v5877;

    // 0x18004a288: push r15
    *(uint8_t*)0x7fff001feff7 = t667;
    *(uint8_t*)0x7fff001feff6 = t668;
    *(uint8_t*)0x7fff001feff5 = t669;
    *(uint8_t*)0x7fff001feff4 = t670;
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint64_t*)0x7fff001feff0 = v6034;

    // 0x18004a28a: push r14
    *(uint8_t*)0x7fff001fefef = t674;
    *(uint8_t*)0x7fff001fefee = t675;
    *(uint8_t*)0x7fff001fefed = t676;
    *(uint8_t*)0x7fff001fefec = t677;
    *(uint8_t*)0x7fff001fefeb = t678;
    *(uint8_t*)0x7fff001fefea = t679;
    *(uint8_t*)0x7fff001fefe9 = t680;
    *(uint64_t*)0x7fff001fefe8 = v6038;

    // 0x18004a28c: push r13
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v6058;

    // 0x18004a28e: push r12
    *(uint64_t*)0x7fff001fefd8 = v6048;

    // 0x18004a290: push rsi
    *(uint8_t*)0x7fff001fefd7 = t688;
    *(uint8_t*)0x7fff001fefd6 = t689;
    *(uint8_t*)0x7fff001fefd5 = t690;
    *(uint8_t*)0x7fff001fefd4 = t691;
    *(uint8_t*)0x7fff001fefd3 = t692;
    *(uint8_t*)0x7fff001fefd2 = t693;
    *(uint8_t*)0x7fff001fefd1 = t694;
    *(uint64_t*)0x7fff001fefd0 = v6054;

    // 0x18004a291: push rdi
    *(uint8_t*)0x7fff001fefcf = t695;
    *(uint8_t*)0x7fff001fefce = t696;
    *(uint8_t*)0x7fff001fefcd = t697;
    *(uint8_t*)0x7fff001fefcc = t698;
    *(uint8_t*)0x7fff001fefcb = t699;
    *(uint8_t*)0x7fff001fefca = t700;
    *(uint8_t*)0x7fff001fefc9 = t701;
    *(uint64_t*)0x7fff001fefc8 = v6012;

    // 0x18004a292: push rbp
    *(uint8_t*)0x7fff001fefc7 = t702;
    *(uint8_t*)0x7fff001fefc6 = t703;
    *(uint8_t*)0x7fff001fefc5 = t704;
    *(uint8_t*)0x7fff001fefc4 = t705;
    *(uint8_t*)0x7fff001fefc3 = t706;
    *(uint8_t*)0x7fff001fefc2 = t707;
    *(uint8_t*)0x7fff001fefc1 = t708;
    *(uint64_t*)0x7fff001fefc0 = v6068;

    // 0x18004a293: push rbx
    *(uint8_t*)0x7fff001fefbf = t709;
    *(uint8_t*)0x7fff001fefbe = t710;
    *(uint8_t*)0x7fff001fefbd = t711;
    *(uint8_t*)0x7fff001fefbc = t712;
    *(uint8_t*)0x7fff001fefbb = t713;
    *(uint8_t*)0x7fff001fefba = t714;
    *(uint8_t*)0x7fff001fefb9 = t715;
    *(uint64_t*)0x7fff001fefb8 = v6046;

    // 0x18004a2c0: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v6254;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6196;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6323;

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
    *(uint8_t*)0x7fff001fee7f = t723;
    *(uint8_t*)0x7fff001fee7e = t724;
    *(uint8_t*)0x7fff001fee7d = t725;
    *(uint8_t*)0x7fff001fee7c = t726;
    *(uint8_t*)0x7fff001fee7b = t727;
    *(uint8_t*)0x7fff001fee7a = t728;
    *(uint8_t*)0x7fff001fee79 = t729;
    *(uint64_t*)0x7fff001fee78 = v6222;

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
    *(uint8_t*)0x7fff001fee2e = 0xd0;
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint8_t*)0x7fff001fee2c = 0xbb;
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0x31;
    *(uint8_t*)0x7fff001fee29 = 0x11;
    *(uint64_t*)0x7fff001fee28 = v6337;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t730;
    *(uint8_t*)0x7fff001fee26 = t731;
    *(uint8_t*)0x7fff001fee25 = t732;
    *(uint8_t*)0x7fff001fee24 = t733;
    *(uint8_t*)0x7fff001fee23 = t734;
    *(uint8_t*)0x7fff001fee22 = t735;
    *(uint8_t*)0x7fff001fee21 = t736;
    *(uint64_t*)0x7fff001fee20 = v6248;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6448;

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
    *(uint8_t*)0x7fff001feebf = t737;
    *(uint8_t*)0x7fff001feebe = t738;
    *(uint8_t*)0x7fff001feebd = t739;
    *(uint8_t*)0x7fff001feebc = t740;
    *(uint8_t*)0x7fff001feebb = t741;
    *(uint8_t*)0x7fff001feeba = t742;
    *(uint8_t*)0x7fff001feeb9 = t743;
    *(uint64_t*)0x7fff001feeb8 = v6215;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t744;
    *(uint8_t*)0x7fff001feec6 = t745;
    *(uint8_t*)0x7fff001feec5 = t746;
    *(uint8_t*)0x7fff001feec4 = t747;
    *(uint8_t*)0x7fff001feec3 = t748;
    *(uint8_t*)0x7fff001feec2 = t749;
    *(uint8_t*)0x7fff001feec1 = t750;
    *(uint64_t*)0x7fff001feec0 = v6028;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6030;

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
    *(uint8_t*)0x7fff001feee7 = t751;
    *(uint8_t*)0x7fff001feee6 = t752;
    *(uint8_t*)0x7fff001feee5 = t753;
    *(uint8_t*)0x7fff001feee4 = t754;
    *(uint8_t*)0x7fff001feee3 = t755;
    *(uint8_t*)0x7fff001feee2 = t756;
    *(uint8_t*)0x7fff001feee1 = t757;
    *(uint64_t*)0x7fff001feee0 = v6269;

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
    *(uint8_t*)0x7fff001feeff = t758;
    *(uint8_t*)0x7fff001feefe = t759;
    *(uint8_t*)0x7fff001feefd = t760;
    *(uint8_t*)0x7fff001feefc = t761;
    *(uint8_t*)0x7fff001feefb = t762;
    *(uint8_t*)0x7fff001feefa = t763;
    *(uint8_t*)0x7fff001feef9 = t764;
    *(uint64_t*)0x7fff001feef8 = v6266;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6464;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6612;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t765;
    *(uint8_t*)0x7fff001fef0e = t766;
    *(uint8_t*)0x7fff001fef0d = t767;
    *(uint8_t*)0x7fff001fef0c = t768;
    *(uint8_t*)0x7fff001fef0b = t769;
    *(uint8_t*)0x7fff001fef0a = t770;
    *(uint8_t*)0x7fff001fef09 = t771;
    *(uint64_t*)0x7fff001fef08 = v6040;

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
    *(uint8_t*)0x7fff001fef37 = t772;
    *(uint8_t*)0x7fff001fef36 = t773;
    *(uint8_t*)0x7fff001fef35 = t774;
    *(uint8_t*)0x7fff001fef34 = t775;
    *(uint8_t*)0x7fff001fef33 = t776;
    *(uint8_t*)0x7fff001fef32 = t777;
    *(uint8_t*)0x7fff001fef31 = t778;
    *(uint64_t*)0x7fff001fef30 = v6461;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6260;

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
    *(uint8_t*)0x7fff001fef67 = t779;
    *(uint8_t*)0x7fff001fef66 = t780;
    *(uint8_t*)0x7fff001fef65 = t781;
    *(uint8_t*)0x7fff001fef64 = t782;
    *(uint8_t*)0x7fff001fef63 = t783;
    *(uint8_t*)0x7fff001fef62 = t784;
    *(uint8_t*)0x7fff001fef61 = t785;
    *(uint64_t*)0x7fff001fef60 = v6257;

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
    *(uint8_t*)0x7fff001fef7f = t786;
    *(uint8_t*)0x7fff001fef7e = t787;
    *(uint8_t*)0x7fff001fef7d = t788;
    *(uint8_t*)0x7fff001fef7c = t789;
    *(uint8_t*)0x7fff001fef7b = t790;
    *(uint8_t*)0x7fff001fef7a = t791;
    *(uint8_t*)0x7fff001fef79 = t792;
    *(uint64_t*)0x7fff001fef78 = v6263;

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
    *(uint64_t*)0x7fff001fefb0 = v6625;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t793;
    *(uint8_t*)0x7fff001fefbe = t794;
    *(uint8_t*)0x7fff001fefbd = t795;
    *(uint8_t*)0x7fff001fefbc = t796;
    *(uint8_t*)0x7fff001fefbb = t797;
    *(uint8_t*)0x7fff001fefba = t798;
    *(uint8_t*)0x7fff001fefb9 = t799;
    *(uint64_t*)0x7fff001fefb8 = v6251;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6072;

    // 0x1804006b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6891;

    // 0x18137b1d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6924;

    // 0x18137b1e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6945;

    // 0x180a55544: push rbp
    *(uint8_t*)0x7fff001fee37 = t793;
    *(uint8_t*)0x7fff001fee36 = t794;
    *(uint8_t*)0x7fff001fee35 = t795;
    *(uint8_t*)0x7fff001fee34 = t796;
    *(uint8_t*)0x7fff001fee33 = t797;
    *(uint8_t*)0x7fff001fee32 = t798;
    *(uint8_t*)0x7fff001fee31 = t799;
    *(uint64_t*)0x7fff001fee30 = v6251;

    // 0x180a55556: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x62;
    *(uint8_t*)0x7fff001fedad = 0x87;
    *(uint8_t*)0x7fff001fedac = 0xc8;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xb;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v7008;

    // 0x180a55566: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t800;
    *(uint8_t*)0x7fff001fedde = t801;
    *(uint8_t*)0x7fff001feddd = t802;
    *(uint8_t*)0x7fff001feddc = t803;
    *(uint8_t*)0x7fff001feddb = t804;
    *(uint8_t*)0x7fff001fedda = t805;
    *(uint8_t*)0x7fff001fedd9 = t806;
    *(uint64_t*)0x7fff001fedd8 = v7023;

    // 0x180a5558f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf5f56f06ad70aed;

    // 0x180a55592: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a555a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf5f56f06ad70aee;

    // 0x180a555d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v7006;

    // 0x180a555e3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t807;
    *(uint8_t*)0x7fff001fee26 = t808;
    *(uint8_t*)0x7fff001fee25 = t809;
    *(uint8_t*)0x7fff001fee24 = t810;
    *(uint8_t*)0x7fff001fee23 = t811;
    *(uint8_t*)0x7fff001fee22 = t812;
    *(uint8_t*)0x7fff001fee21 = t813;
    *(uint64_t*)0x7fff001fee20 = v7147;

    // 0x180a555f5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t814;
    *(uint8_t*)0x7fff001fed46 = t815;
    *(uint8_t*)0x7fff001fed45 = t816;
    *(uint8_t*)0x7fff001fed44 = t817;
    *(uint8_t*)0x7fff001fed43 = t818;
    *(uint8_t*)0x7fff001fed42 = t819;
    *(uint8_t*)0x7fff001fed41 = t820;
    *(uint64_t*)0x7fff001fed40 = v7162;

    // 0x180a55603: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t821;
    *(uint8_t*)0x7fff001fed3e = t822;
    *(uint8_t*)0x7fff001fed3d = t823;
    *(uint8_t*)0x7fff001fed3c = t824;
    *(uint8_t*)0x7fff001fed3b = t825;
    *(uint8_t*)0x7fff001fed3a = t826;
    *(uint8_t*)0x7fff001fed39 = t827;
    *(uint64_t*)0x7fff001fed38 = v7175;

    // 0x180a55611: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t828;
    *(uint8_t*)0x7fff001fedd6 = t829;
    *(uint8_t*)0x7fff001fedd5 = t830;
    *(uint8_t*)0x7fff001fedd4 = t831;
    *(uint8_t*)0x7fff001fedd3 = t832;
    *(uint8_t*)0x7fff001fedd2 = t833;
    *(uint8_t*)0x7fff001fedd1 = t834;
    *(uint64_t*)0x7fff001fedd0 = v7188;

    // 0x180a5561c: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t835;
    *(uint8_t*)0x7fff001fed2e = t836;
    *(uint8_t*)0x7fff001fed2d = t837;
    *(uint8_t*)0x7fff001fed2c = t838;
    *(uint8_t*)0x7fff001fed2b = t839;
    *(uint8_t*)0x7fff001fed2a = t840;
    *(uint8_t*)0x7fff001fed29 = t841;
    *(uint64_t*)0x7fff001fed28 = v7201;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    *(bytes<0>*)<sym> = t842;

    // 0x180a55629: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t843;
    *(uint8_t*)0x7fff001fed36 = t844;
    *(uint8_t*)0x7fff001fed35 = t845;
    *(uint8_t*)0x7fff001fed34 = t846;
    *(uint8_t*)0x7fff001fed33 = t776;
    *(uint8_t*)0x7fff001fed32 = t777;
    *(uint8_t*)0x7fff001fed31 = t778;
    *(uint64_t*)0x7fff001fed30 = v7215;

    // 0x180a55637: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7228;

    // 0x180a55642: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x94;
    *(uint8_t*)0x7fff001fedbe = 0xd0;
    *(uint8_t*)0x7fff001fedbd = 0x49;
    *(uint8_t*)0x7fff001fedbc = 0xbb;
    *(uint8_t*)0x7fff001fedbb = 0x13;
    *(uint8_t*)0x7fff001fedba = 0x31;
    *(uint8_t*)0x7fff001fedb9 = 0x11;
    *(uint64_t*)0x7fff001fedb8 = v7241;

    // 0x180a55654: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7256;

    // 0x180a556b1: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xd52d383bba471e9a;

    // 0x180a556c5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7376;

    // 0x180a556d6: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xeefcc319aab5c5ee;

    // 0x180a556e7: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xeefcc319aab5c5ed;

    // 0x180a556f2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7372;

    // 0x180a5571c: mov dword ptr [r9 + rdx], ebx
    *(uint32_t*)0x7fff001fed10 = 0x5f5af99e;

    // 0x180a55741: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v7114;

    // 0x180a55758: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x180a557b3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7406;

    // 0x180a557ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7733;

    // 0x180a55829: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7807;

    // 0x180a55840: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7807;

    // 0x180a55854: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x65;
    *(uint8_t*)0x7fff001fedce = 0x45;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0x7b;
    *(uint8_t*)0x7fff001fedcb = 0xef;
    *(uint8_t*)0x7fff001fedca = 0x22;
    *(uint8_t*)0x7fff001fedc9 = 0x92;
    *(uint64_t*)0x7fff001fedc8 = v7418;

    // 0x180a5595a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0x58;
    *(uint8_t*)0x7fff001fed54 = 0xd4;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0xd6;
    *(uint64_t*)0x7fff001fed50 = v8173;

    // 0x180a559ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69c1a8ca9b8df089;

    // 0x180a559ba: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8287;

    // 0x180a55a4b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t847;
    *(uint8_t*)0x7fff001fed66 = t848;
    *(uint8_t*)0x7fff001fed65 = t849;
    *(uint8_t*)0x7fff001fed64 = t850;
    *(uint8_t*)0x7fff001fed63 = t851;
    *(uint8_t*)0x7fff001fed62 = t852;
    *(uint8_t*)0x7fff001fed61 = t853;
    *(uint64_t*)0x7fff001fed60 = v8456;

    // 0x180a55a6c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t854;
    *(uint8_t*)0x7fff001fed6e = t855;
    *(uint8_t*)0x7fff001fed6d = t856;
    *(uint8_t*)0x7fff001fed6c = t857;
    *(uint8_t*)0x7fff001fed6b = t858;
    *(uint8_t*)0x7fff001fed6a = t859;
    *(uint8_t*)0x7fff001fed69 = t860;
    *(uint64_t*)0x7fff001fed68 = v8494;

    // 0x180a55ab2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t861;
    *(uint8_t*)0x7fff001fed76 = t862;
    *(uint8_t*)0x7fff001fed75 = t863;
    *(uint8_t*)0x7fff001fed74 = t864;
    *(uint8_t*)0x7fff001fed73 = t865;
    *(uint8_t*)0x7fff001fed72 = t866;
    *(uint8_t*)0x7fff001fed71 = t867;
    *(uint64_t*)0x7fff001fed70 = v8574;

    // 0x180a55ad7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8619;

    // 0x180a55b19: mov byte ptr [rcx + rdx], r10b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180a55b1d: and eax, r13d
    *(bytes<0>*)<sym> = t868;

    // 0x180a55b20: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t869;
    *(uint8_t*)0x7fff001fedee = t870;
    *(uint8_t*)0x7fff001feded = t871;
    *(uint8_t*)0x7fff001fedec = t872;
    *(uint8_t*)0x7fff001fedeb = t873;
    *(uint8_t*)0x7fff001fedea = t874;
    *(uint8_t*)0x7fff001fede9 = t875;
    *(uint64_t*)0x7fff001fede8 = v8706;

    // 0x180a55c0a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8988;

    // 0x180a55c56: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6eaf82002ae11fe3;

    // 0x180a55c8e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9142;

    // 0x180a55c9c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xb;
    *(uint8_t*)0x7fff001fed7e = 0xcb;
    *(uint8_t*)0x7fff001fed7d = 0xb8;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xbb;
    *(uint64_t*)0x7fff001fed78 = v9173;

    // 0x180a55d8e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9443;

    // 0x180a55ddd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b44a79ab0835dc;

    // 0x180a55e1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xdb;
    *(uint8_t*)0x7fff001fee06 = 0x2a;
    *(uint8_t*)0x7fff001fee05 = 0xb0;
    *(uint8_t*)0x7fff001fee04 = 0x5e;
    *(uint8_t*)0x7fff001fee03 = 0x65;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0xaa;
    *(uint64_t*)0x7fff001fee00 = v9617;

    // 0x180a55e57: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9599;

    // 0x180a55e61: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t876;
    *(uint8_t*)0x7fff001fed96 = t877;
    *(uint8_t*)0x7fff001fed95 = t878;
    *(uint8_t*)0x7fff001fed94 = t879;
    *(uint8_t*)0x7fff001fed93 = t880;
    *(uint8_t*)0x7fff001fed92 = t881;
    *(uint8_t*)0x7fff001fed91 = t882;
    *(uint64_t*)0x7fff001fed90 = v9720;

    // 0x180a55e70: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t883;
    *(uint8_t*)0x7fff001fedee = t884;
    *(uint8_t*)0x7fff001feded = t885;
    *(uint8_t*)0x7fff001fedec = t886;
    *(uint8_t*)0x7fff001fedeb = t887;
    *(uint8_t*)0x7fff001fedea = t888;
    *(uint8_t*)0x7fff001fede9 = t889;
    *(uint64_t*)0x7fff001fede8 = v9741;

    // 0x180a55eaa: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9835;

    // 0x180a55eb8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9855;

    // 0x180a55ec0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9873;

    // 0x180a55ecb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t890;
    *(uint8_t*)0x7fff001fedde = t891;
    *(uint8_t*)0x7fff001feddd = t892;
    *(uint8_t*)0x7fff001feddc = t893;
    *(uint8_t*)0x7fff001feddb = t894;
    *(uint8_t*)0x7fff001fedda = t895;
    *(uint8_t*)0x7fff001fedd9 = t896;
    *(uint64_t*)0x7fff001fedd8 = v9895;

    // 0x180a55eda: or eax, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t897;

    // 0x180a55ef3: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9947;

    // 0x180a55f01: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t898;
    *(uint8_t*)0x7fff001fee26 = t899;
    *(uint8_t*)0x7fff001fee25 = t900;
    *(uint8_t*)0x7fff001fee24 = t901;
    *(uint8_t*)0x7fff001fee23 = t902;
    *(uint8_t*)0x7fff001fee22 = t903;
    *(uint8_t*)0x7fff001fee21 = t904;
    *(uint64_t*)0x7fff001fee20 = v9968;

    // 0x180a55f14: mov r8d, edx
    *(bytes<0>*)<sym> = t905;

    // 0x180a55f17: and r8d, esi
    *(bytes<0>*)<sym> = t906;

    // 0x180a55f1a: and ebx, esi
    *(bytes<0>*)<sym> = t907;

    // 0x180a55f23: mov r14d, edx
    *(bytes<0>*)<sym> = t908;

    // 0x180a55f26: and r14d, esi
    *(bytes<0>*)<sym> = t909;

    // 0x180a55f30: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t908;

    // 0x180a55f34: or edx, eax
    *(bytes<0>*)<sym> = t908;

    // 0x180a55f38: cmp r8d, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x180a55f42: cmp r10d, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x180a55f49: add r11d, edi
    *(bytes<0>*)<sym> = t912;

    // 0x180a55f4f: and ebx, esi
    *(bytes<0>*)<sym> = t913;

    // 0x180a55f51: sub r11d, edx
    *(bytes<0>*)<sym> = t914;

    // 0x180a55f54: sub r11d, r12d
    *(bytes<0>*)<sym> = t915;

    // 0x180a55f57: and esi, r11d
    *(bytes<0>*)<sym> = t916;

    // 0x180a55f70: or r11d, r8d
    *(bytes<0>*)<sym> = t917;

    // 0x180a55f75: cmp r14d, ebx
    *(bytes<0>*)<sym> = t918;

    // 0x180a55f7b: add eax, edi
    *(bytes<0>*)<sym> = t919;

    // 0x180a55f80: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t920;

    // 0x180a55f89: and r14d, edi
    *(bytes<0>*)<sym> = t921;

    // 0x180a55f8c: or r14d, ecx
    *(bytes<0>*)<sym> = t922;

    // 0x180a55f91: cmp esi, ebx
    *(bytes<0>*)<sym> = t923;

    // 0x180a55f96: add edx, r12d
    *(bytes<0>*)<sym> = t924;

    // 0x180a55f99: neg edx
    *(bytes<0>*)<sym> = t925;

    // 0x180a55f9d: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t926;

    // 0x180a55fa6: and ecx, r12d
    *(bytes<0>*)<sym> = t927;

    // 0x180a55fa9: or ecx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x180a55fab: add ecx, r11d
    *(bytes<0>*)<sym> = t929;

    // 0x180a55fae: add r15d, r8d
    *(bytes<0>*)<sym> = t917;

    // 0x180a55fb1: add r15d, r14d
    *(bytes<0>*)<sym> = t930;

    // 0x180a55fb4: sub r15d, ecx
    *(bytes<0>*)<sym> = t931;

    // 0x180a56015: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t932;
    *(uint8_t*)0x7fff001fee26 = t933;
    *(uint8_t*)0x7fff001fee25 = t934;
    *(uint8_t*)0x7fff001fee24 = t935;
    *(uint8_t*)0x7fff001fee23 = t936;
    *(uint8_t*)0x7fff001fee22 = t937;
    *(uint8_t*)0x7fff001fee21 = t938;
    *(uint64_t*)0x7fff001fee20 = v10461;

    // 0x180a5613c: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = t939;
    *(uint8_t*)0x7fff001fee46 = t940;
    *(uint8_t*)0x7fff001fee45 = t941;
    *(uint8_t*)0x7fff001fee44 = t942;
    *(uint8_t*)0x7fff001fee43 = t943;
    *(uint8_t*)0x7fff001fee42 = t944;
    *(uint8_t*)0x7fff001fee41 = t945;
    *(uint64_t*)0x7fff001fee40 = v10816;

    // 0x180a56144: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t946;
    *(uint8_t*)0x7fff001fee7e = t947;
    *(uint8_t*)0x7fff001fee7d = t948;
    *(uint8_t*)0x7fff001fee7c = t949;
    *(uint8_t*)0x7fff001fee7b = t950;
    *(uint8_t*)0x7fff001fee7a = t951;
    *(uint8_t*)0x7fff001fee79 = t952;
    *(uint64_t*)0x7fff001fee78 = v10831;

    // 0x180a5614c: mov qword ptr [r13 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t953;
    *(uint8_t*)0x7fff001feebe = t954;
    *(uint8_t*)0x7fff001feebd = t955;
    *(uint8_t*)0x7fff001feebc = t956;
    *(uint8_t*)0x7fff001feebb = t957;
    *(uint8_t*)0x7fff001feeba = t958;
    *(uint8_t*)0x7fff001feeb9 = t959;
    *(uint64_t*)0x7fff001feeb8 = v10844;

    // 0x180a56150: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t960;
    *(uint8_t*)0x7fff001feec6 = t961;
    *(uint8_t*)0x7fff001feec5 = t962;
    *(uint8_t*)0x7fff001feec4 = t963;
    *(uint8_t*)0x7fff001feec3 = t964;
    *(uint8_t*)0x7fff001feec2 = t965;
    *(uint8_t*)0x7fff001feec1 = t966;
    *(uint64_t*)0x7fff001feec0 = v10626;

    // 0x180a56157: mov qword ptr [r13 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t967;
    *(uint8_t*)0x7fff001feee6 = t968;
    *(uint8_t*)0x7fff001feee5 = t969;
    *(uint8_t*)0x7fff001feee4 = t970;
    *(uint8_t*)0x7fff001feee3 = t971;
    *(uint8_t*)0x7fff001feee2 = t972;
    *(uint8_t*)0x7fff001feee1 = t973;
    *(uint64_t*)0x7fff001feee0 = v10675;

    // 0x180a5615e: mov qword ptr [r13 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t974;
    *(uint8_t*)0x7fff001feefe = t975;
    *(uint8_t*)0x7fff001feefd = t976;
    *(uint8_t*)0x7fff001feefc = t977;
    *(uint8_t*)0x7fff001feefb = t978;
    *(uint8_t*)0x7fff001feefa = t979;
    *(uint8_t*)0x7fff001feef9 = t980;
    *(uint64_t*)0x7fff001feef8 = v10773;

    // 0x180a5616c: movzx eax, al
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x180a5617c: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t983;
    *(uint8_t*)0x7fff001fef0e = t984;
    *(uint8_t*)0x7fff001fef0d = t985;
    *(uint8_t*)0x7fff001fef0c = t986;
    *(uint8_t*)0x7fff001fef0b = t987;
    *(uint8_t*)0x7fff001fef0a = t988;
    *(uint8_t*)0x7fff001fef09 = t989;
    *(uint64_t*)0x7fff001fef08 = v10923;

    // 0x180a56198: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t990;
    *(uint8_t*)0x7fff001fefb6 = t991;
    *(uint8_t*)0x7fff001fefb5 = t992;
    *(uint8_t*)0x7fff001fefb4 = t993;
    *(uint8_t*)0x7fff001fefb3 = t994;
    *(uint8_t*)0x7fff001fefb2 = t995;
    *(uint8_t*)0x7fff001fefb1 = t996;
    *(uint64_t*)0x7fff001fefb0 = v10958;

    // 0x180a5621b: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11089;

    // 0x18039cf99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x18039cf9e;

    // 0x18039cfa6: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x18039cfab;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t997;
    *(uint8_t*)0x7fff001feff6 = t998;
    *(uint8_t*)0x7fff001feff5 = t999;
    *(uint8_t*)0x7fff001feff4 = t1000;
    *(uint8_t*)0x7fff001feff3 = t1001;
    *(uint8_t*)0x7fff001feff2 = t1002;
    *(uint8_t*)0x7fff001feff1 = t1003;
    *(uint64_t*)0x7fff001feff0 = v11338;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t1004;
    *(uint8_t*)0x7fff001fefee = t1005;
    *(uint8_t*)0x7fff001fefed = t1006;
    *(uint8_t*)0x7fff001fefec = t1007;
    *(uint8_t*)0x7fff001fefeb = t1008;
    *(uint8_t*)0x7fff001fefea = t1009;
    *(uint8_t*)0x7fff001fefe9 = t1010;
    *(uint64_t*)0x7fff001fefe8 = v11342;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1011;
    *(uint8_t*)0x7fff001fefe6 = t1012;
    *(uint8_t*)0x7fff001fefe5 = t1013;
    *(uint8_t*)0x7fff001fefe4 = t1014;
    *(uint8_t*)0x7fff001fefe3 = t1015;
    *(uint8_t*)0x7fff001fefe2 = t1016;
    *(uint8_t*)0x7fff001fefe1 = t1017;
    *(uint64_t*)0x7fff001fefe0 = v11362;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11352;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1018;
    *(uint8_t*)0x7fff001fefd6 = t1019;
    *(uint8_t*)0x7fff001fefd5 = t1020;
    *(uint8_t*)0x7fff001fefd4 = t1021;
    *(uint8_t*)0x7fff001fefd3 = t1022;
    *(uint8_t*)0x7fff001fefd2 = t1023;
    *(uint8_t*)0x7fff001fefd1 = t1024;
    *(uint64_t*)0x7fff001fefd0 = v11358;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1025;
    *(uint8_t*)0x7fff001fefce = t1026;
    *(uint8_t*)0x7fff001fefcd = t1027;
    *(uint8_t*)0x7fff001fefcc = t1028;
    *(uint8_t*)0x7fff001fefcb = t1029;
    *(uint8_t*)0x7fff001fefca = t1030;
    *(uint8_t*)0x7fff001fefc9 = t1031;
    *(uint64_t*)0x7fff001fefc8 = v11316;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1032;
    *(uint8_t*)0x7fff001fefc6 = t1033;
    *(uint8_t*)0x7fff001fefc5 = t1034;
    *(uint8_t*)0x7fff001fefc4 = t1035;
    *(uint8_t*)0x7fff001fefc3 = t1036;
    *(uint8_t*)0x7fff001fefc2 = t1037;
    *(uint8_t*)0x7fff001fefc1 = t1038;
    *(uint64_t*)0x7fff001fefc0 = v11372;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1039;
    *(uint8_t*)0x7fff001fefbe = t1040;
    *(uint8_t*)0x7fff001fefbd = t1041;
    *(uint8_t*)0x7fff001fefbc = t1042;
    *(uint8_t*)0x7fff001fefbb = t1043;
    *(uint8_t*)0x7fff001fefba = t1044;
    *(uint8_t*)0x7fff001fefb9 = t1045;
    *(uint64_t*)0x7fff001fefb8 = v11350;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t1046;
    *(uint8_t*)0x7fff001fef42 = t1047;
    *(uint8_t*)0x7fff001fef41 = t1048;
    *(uint32_t*)0x7fff001fef40 = t1049;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t1046;
    *(uint8_t*)0x7fff001fef7e = t1047;
    *(uint8_t*)0x7fff001fef7d = t1048;
    *(uint8_t*)0x7fff001fef7c = t1050;
    *(uint32_t*)0x7fff001fef7c = t1049;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0x9b138b83e11df72b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1051;
    *(uint8_t*)0xd718a7e530978a0 = t1051;

    // 0x9b138b83e11df72d: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1052;
    *(uint8_t*)0xd718a7e530978a0 = t1052;

    // 0x9b138b83e11df72f: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1053;
    *(uint8_t*)0xd718a7e530978a0 = t1053;

    // 0x9b138b83e11df731: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1054;
    *(uint8_t*)0xd718a7e530978a0 = t1054;

    // 0x9b138b83e11df733: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1055;
    *(uint8_t*)0xd718a7e530978a0 = t1055;

    // 0x9b138b83e11df735: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1056;
    *(uint8_t*)0xd718a7e530978a0 = t1056;

    // 0x9b138b83e11df737: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1057;
    *(uint8_t*)0xd718a7e530978a0 = t1057;

    // 0x9b138b83e11df739: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1058;
    *(uint8_t*)0xd718a7e530978a0 = t1058;

    // 0x9b138b83e11df73b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1059;
    *(uint8_t*)0xd718a7e530978a0 = t1059;

    // 0x9b138b83e11df73d: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1060;
    *(uint8_t*)0xd718a7e530978a0 = t1060;

    // 0x9b138b83e11df73f: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1061;
    *(uint8_t*)0xd718a7e530978a0 = t1061;

    // 0x9b138b83e11df741: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1062;
    *(uint8_t*)0xd718a7e530978a0 = t1062;

    // 0x9b138b83e11df743: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1063;
    *(uint8_t*)0xd718a7e530978a0 = t1063;

    // 0x9b138b83e11df745: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1064;
    *(uint8_t*)0xd718a7e530978a0 = t1064;

    // 0x9b138b83e11df747: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1065;
    *(uint8_t*)0xd718a7e530978a0 = t1065;

    // 0x9b138b83e11df749: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1066;
    *(uint8_t*)0xd718a7e530978a0 = t1066;

    // 0x9b138b83e11df74b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1067;
    *(uint8_t*)0xd718a7e530978a0 = t1067;

    // 0x9b138b83e11df74d: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1068;
    *(uint8_t*)0xd718a7e530978a0 = t1068;

    // 0x9b138b83e11df74f: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1069;
    *(uint8_t*)0xd718a7e530978a0 = t1069;

    // 0x9b138b83e11df751: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1070;
    *(uint8_t*)0xd718a7e530978a0 = t1070;

    // 0x9b138b83e11df753: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1071;
    *(uint8_t*)0xd718a7e530978a0 = t1071;

    // 0x9b138b83e11df755: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1072;
    *(uint8_t*)0xd718a7e530978a0 = t1072;

    // 0x9b138b83e11df757: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1073;
    *(uint8_t*)0xd718a7e530978a0 = t1073;

    // 0x9b138b83e11df759: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1074;
    *(uint8_t*)0xd718a7e530978a0 = t1074;

    // 0x9b138b83e11df75b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1075;
    *(uint8_t*)0xd718a7e530978a0 = t1075;

    // 0x9b138b83e11df75d: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1076;
    *(uint8_t*)0xd718a7e530978a0 = t1076;

    // 0x9b138b83e11df75f: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1077;
    *(uint8_t*)0xd718a7e530978a0 = t1077;

    // 0x9b138b83e11df761: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1078;
    *(uint8_t*)0xd718a7e530978a0 = t1078;

    // 0x9b138b83e11df763: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1079;
    *(uint8_t*)0xd718a7e530978a0 = t1079;

    // 0x9b138b83e11df765: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1080;
    *(uint8_t*)0xd718a7e530978a0 = t1080;

    // 0x9b138b83e11df767: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1081;
    *(uint8_t*)0xd718a7e530978a0 = t1081;

    // 0x9b138b83e11df769: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1082;
    *(uint8_t*)0xd718a7e530978a0 = t1082;

    // 0x9b138b83e11df76b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1083;
    *(uint8_t*)0xd718a7e530978a0 = t1083;

    // 0x9b138b83e11df76d: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1084;
    *(uint8_t*)0xd718a7e530978a0 = t1084;

    // 0x9b138b83e11df76f: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1085;
    *(uint8_t*)0xd718a7e530978a0 = t1085;

    // 0x9b138b83e11df771: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1086;
    *(uint8_t*)0xd718a7e530978a0 = t1086;

    // 0x9b138b83e11df773: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1087;
    *(uint8_t*)0xd718a7e530978a0 = t1087;

    // 0x9b138b83e11df775: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1088;
    *(uint8_t*)0xd718a7e530978a0 = t1088;

    // 0x9b138b83e11df777: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1089;
    *(uint8_t*)0xd718a7e530978a0 = t1089;

    // 0x9b138b83e11df779: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1090;
    *(uint8_t*)0xd718a7e530978a0 = t1090;

    // 0x9b138b83e11df77b: add byte ptr [rax], al
    *(uint8_t*)0xd718a7e530978a0 = t1091;
    *(uint8_t*)0xd718a7e530978a0 = t1091;
```
