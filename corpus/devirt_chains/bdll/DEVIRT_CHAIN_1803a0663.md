# Devirtualized pseudocode — chain bdll_1803a0663

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a0663` |
| seed | `0x19c7fb24b5c6d20c` |
| insns_emulated | `3863` |
| expected_insns | `647` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68188b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1417 |
| raw mem_writes | 6651 |
| stmts after lifting | 3620 |
| constant-only writes before fold | 1881 |
| constant-only writes after fold  | 1881 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1398 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db68188d
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v3126 ^ v3124)
    t3 = (v3128 * v3124)
    t4 = (v3139 >> 0x3c)
    t5 = (v3148 >> 0x20)
    t6 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
    t7 = (v3157 ^ v3135)
    t8 = (v3173 ^ v3171)
    t9 = (v3175 * v3171)
   t10 = (v3186 >> 0x3c)
   t11 = (v3195 >> 0x20)
   t12 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
   t13 = (v3164 * v3124)
   t14 = (v3204 ^ v3182)
   t15 = (v3215 * v3171)
   t16 = (v3211 ^ v3222)
   t17 = (v3235 ^ v3233)
   t18 = (v3237 * v3233)
   t19 = (v3248 >> 0x3c)
   t20 = (v3257 >> 0x20)
   t21 = (v3259 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t22 = (v3273 + v3226)
   t23 = (v3266 ^ v3244)
   t24 = (v3283 * v3233)
   t25 = (v3290 ^ v3222)
   t26 = (v3301 ^ v3294)
   t27 = (v3312 ^ v3310)
   t28 = (v3325 * v3310)
   t29 = (v3336 >> 0x3c)
   t30 = (v3345 >> 0x20)
   t31 = (v3347 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t32 = (v3354 ^ v3332)
   t33 = (v3361 * v3310)
   t34 = (v3368 ^ v3222)
   t35 = (v3379 ^ v3372)
   t36 = (v3381 | v3303)
   t37 = concat(0x0, ((v3400 == 1) ? 0x1 : 0x0))
   t38 = (v3406 ^ v3404)
   t39 = (v3408 * v3404)
   t40 = (v3419 >> 0x3c)
   t41 = (v3428 >> 0x20)
   t42 = (v3430 >> (zext<64>(extract<7:0>(v3421)) & 0x3f))
   t43 = (v3437 ^ v3415)
   t44 = (v3444 * v3404)
   t45 = (v3451 ^ v3222)
   t46 = concat(0x0, ((v3477 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3483)
   t48 = (v3493 ^ v3491)
   t49 = (v3495 * v3491)
   t50 = (v3506 >> 0x3c)
   t51 = (v3515 >> 0x20)
   t52 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t53 = (v3484 * v3275)
   t54 = (v3524 ^ v3502)
   t55 = (v3535 * v3491)
   t56 = (v3548 ^ v3546)
   t57 = (v3550 * v3546)
   t58 = (v3561 >> 0x3c)
   t59 = (v3570 >> 0x20)
   t60 = (v3572 >> (zext<64>(extract<7:0>(v3563)) & 0x3f))
   t61 = (v3579 ^ v3557)
   t62 = (v3586 * v3546)
   t63 = (v3593 ^ v3542)
   t64 = (v3604 ^ v3597)
   t65 = (v3628 ^ v3626)
   t66 = (v3630 * v3626)
   t67 = (v3641 >> 0x3c)
   t68 = (v3650 >> 0x20)
   t69 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t70 = (v3659 ^ v3637)
   t71 = (v3666 * v3626)
   t72 = (v3673 ^ v3542)
   t73 = (v3684 ^ v3677)
   t74 = (v3720 - v3531)
   t75 = (v3722 + 0x5ce36)
   t76 = (v3768 | v3686)
   t77 = concat(extract<63:8>(v3686), ((v3775 == 1) ? 0x1 : 0x0))
   t78 = (v3781 ^ v3779)
   t79 = (v3796 * v3779)
   t80 = (v3807 >> 0x3c)
   t81 = (v3816 >> 0x20)
   t82 = (v3818 >> (zext<64>(extract<7:0>(v3809)) & 0x3f))
   t83 = (v3825 ^ v3803)
   t84 = (v3832 * v3779)
   t85 = concat(0x0, (0x1 & ((v3775 == 1) ? 0x1 : 0x0)))
   t86 = (v3839 ^ v3542)
   t87 = (v3857 ^ v3850)
   t88 = concat(0x0, ((v3871 == 1) ? 0x1 : 0x0))
   t89 = (v3890 ^ v3888)
   t90 = (v3892 * v3888)
   t91 = (v3903 >> 0x3c)
   t92 = (v3912 >> 0x20)
   t93 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t94 = zext<?>(v3929)
   t95 = zext<?>(v3932)
   t96 = (v3921 ^ v3899)
   t97 = (v3953 * v3888)
   t98 = (v3960 ^ v3542)
   t99 = (v3982 + v3531)
  t100 = (v3531 + v3755)
  t101 = (v4022 - v4014)
  t102 = (v4076 + v4024)
  t103 = (v4078 * v3940)
  t104 = (v4032 + v4255)
  t105 = (v4300 - v4292)
  t106 = (v4502 - v4310)
  t107 = (v4549 + v4541)
  t108 = (v4578 - v4576)
  t109 = (v5060 - v4310)
  t110 = (v5094 + v5086)
  t111 = (v5104 + v3995)
  t112 = (v5106 + v4255)
  t113 = (v5130 + v5142)
  t114 = (v4875 - v5202)
  t115 = (v5237 | v3606)
  t116 = (v5239 | v3686)
  t117 = concat(0x0, ((v5258 == 0) ? 0x1 : 0x0))
  t118 = zext<?>(v5272)
  t119 = zext<?>(v5275)
  t120 = zext<?>(v5285)
  t121 = (v5204 * v5293)
  t122 = (v5300 + v5202)
  t123 = -(v5336)
  t124 = (v5338 * v5293)
  t125 = (v5346 + v5336)
  t126 = (v5378 - v5376)
  t127 = (v5408 * v5380)
  t128 = (v5376 + v5415)
  t129 = (v5431 - v5415)
  t130 = (v5446 + v5438)
  t131 = (v5479 - v5481)
  t132 = (v5483 * v5293)
  t133 = (v5491 + v5481)
  t134 = (v5535 + v3964)
  t135 = (v5543 * v5397)
  t136 = (v5525 - v5551)
  t137 = (v5565 + v5557)
  t138 = (v5557 + v5053)
  t139 = (v5599 + v5597)
  t140 = (v5551 + v5516)
  t141 = (v5625 + v5617)
  t142 = (v5662 + v3995)
  t143 = (v5705 * v5555)
  t144 = (v5699 - v5713)
  t145 = (v5725 + v5717)
  t146 = (v5747 + v5739)
  t147 = (v5769 + v5761)
  t148 = (v5791 + v5783)
  t149 = (v5793 + 0x116a6)
  t150 = (v5813 + v5713)
  t151 = (v5861 + v5853)
  t152 = (v5863 + v5152)
  t153 = (v6099 * v6097)
  t154 = (v6105 >> 0x20)
  t155 = (v6114 >> 0x3c)
  t156 = (v6107 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
  t157 = (v7241 - v7187)
  t158 = (v7267 + v7259)
  t159 = (v7279 ^ v7277)
  t160 = (v7281 * v7277)
  t161 = (v7292 >> 0x3c)
  t162 = (v7301 >> 0x20)
  t163 = (v7303 >> (zext<64>(extract<7:0>(v7294)) & 0x3f))
  t164 = (v7317 + v7187)
  t165 = (v7310 ^ v7288)
  t166 = (v7340 * v7277)
  t167 = (v7353 ^ v7351)
  t168 = (v7355 * v7351)
  t169 = (v7366 >> 0x3c)
  t170 = (v7375 >> 0x20)
  t171 = (v7377 >> (zext<64>(extract<7:0>(v7368)) & 0x3f))
  t172 = (v7384 ^ v7362)
  t173 = (v7391 * v7351)
  t174 = (v7398 ^ v7347)
  t175 = (v7411 ^ v7409)
  t176 = (v7413 * v7409)
  t177 = (v7424 >> 0x3c)
  t178 = (v7433 >> 0x20)
  t179 = (v7435 >> (zext<64>(extract<7:0>(v7426)) & 0x3f))
  t180 = (v7449 + v7402)
  t181 = (v7442 ^ v7420)
  t182 = (v7459 * v7409)
  t183 = (v7466 ^ v7347)
  t184 = (v7479 ^ v7477)
  t185 = (v7481 * v7477)
  t186 = (v7492 >> 0x3c)
  t187 = (v7501 >> 0x20)
  t188 = (v7503 >> (zext<64>(extract<7:0>(v7494)) & 0x3f))
  t189 = (v7517 ^ v7470)
  t190 = (v7510 ^ v7488)
  t191 = (v7526 * v7477)
  t192 = (v7533 ^ v7347)
  t193 = (v7589 ^ v7582)
  t194 = (v7591 | v7519)
  t195 = concat(0x0, ((v7610 == 1) ? 0x1 : 0x0))
  t196 = (v7616 ^ v7614)
  t197 = (v7618 * v7614)
  t198 = (v7629 >> 0x3c)
  t199 = (v7638 >> 0x20)
  t200 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t201 = (v7647 ^ v7625)
  t202 = (v7654 * v7614)
  t203 = (v7661 ^ v7347)
  t204 = concat(0x0, ((v7687 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7812)
  t206 = (v7813 * v7451)
  t207 = (v8035 - v7820)
  t208 = (v8037 + 0x14046)
  t209 = (v7820 + v7689)
  t210 = (v7820 + v8053)
  t211 = (v8241 - v8261)
  t212 = (v8277 + v8269)
  t213 = (v8289 ^ v8287)
  t214 = (v8291 * v8287)
  t215 = (v8302 >> 0x3c)
  t216 = (v8311 >> 0x20)
  t217 = (v8313 >> (zext<64>(extract<7:0>(v8304)) & 0x3f))
  t218 = (v8320 ^ v8298)
  t219 = (v8336 ^ v8334)
  t220 = (v8338 * v8334)
  t221 = (v8349 >> 0x3c)
  t222 = (v8358 >> 0x20)
  t223 = (v8360 >> (zext<64>(extract<7:0>(v8351)) & 0x3f))
  t224 = (v8327 * v8287)
  t225 = (v8367 ^ v8345)
  t226 = (v8378 * v8334)
  t227 = (v8385 ^ v8374)
  t228 = (v8398 ^ v8396)
  t229 = (v8400 * v8396)
  t230 = (v8411 >> 0x3c)
  t231 = (v8420 >> 0x20)
  t232 = (v8422 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
  t233 = (v8436 ^ v8389)
  t234 = (v8429 ^ v8407)
  t235 = (v8445 * v8396)
  t236 = (v8452 ^ v8374)
  t237 = (v8463 ^ v8456)
  t238 = concat(extract<63:8>(v8389), 0x1)
  t239 = (v8523 - v8515)
  t240 = (v8472 | v8438)
  t241 = concat(0x0, ((v8555 == 1) ? 0x1 : 0x0))
  t242 = (v8583 ^ v8570)
  t243 = (v8585 * v8570)
  t244 = (v8596 >> 0x3c)
  t245 = (v8616 >> 0x20)
  t246 = (v8618 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t247 = (v8625 ^ v8592)
  t248 = (v8632 * v8570)
  t249 = concat(0x0, (((v8555 == 1) ? 0x1 : 0x0) & 0x1))
  t250 = (v8639 ^ v8374)
  t251 = (v8657 ^ v8650)
  t252 = concat(0x0, ((v8671 == 1) ? 0x1 : 0x0))
  t253 = (v7091 ^ v8688)
  t254 = (v8690 * v8688)
  t255 = (v8701 >> 0x3c)
  t256 = (v8710 >> 0x20)
  t257 = (v8712 >> (zext<64>(extract<7:0>(v8703)) & 0x3f))
  t258 = zext<?>(v8727)
  t259 = zext<?>(v8730)
  t260 = (v8719 ^ v8697)
  t261 = (v8749 * v8688)
  t262 = (v8756 ^ v8374)
  t263 = (v8760 - v8515)
  t264 = (v8767 - v8546)
  t265 = (v8794 + v8786)
  t266 = (v8796 * v8731)
  t267 = (v8546 + v8846)
  t268 = (v8850 + v8515)
  t269 = (v8871 - v8863)
  t270 = (v9241 - v8515)
  t271 = (v9243 - v8546)
  t272 = (v9251 - v8846)
  t273 = (v9259 - v9052)
  t274 = (v9275 + v9267)
  t275 = (v8053 + v8248)
  t276 = (v9293 + v8850)
  t277 = (v9301 + v9052)
  t278 = (v9317 + v9309)
  t279 = (v9376 - v9374)
  t280 = (v9442 | v8550)
  t281 = concat(extract<63:8>(v9444), ((v9449 == 0) ? 0x1 : 0x0))
  t282 = zext<?>(v9461)
  t283 = (v9487 + v9374)
  t284 = (v9527 * v9523)
  t285 = (v9541 * v9525)
  t286 = (v9547 * v9525)
  t287 = (v9543 + v9560)
  t288 = (v9554 - v9560)
  t289 = (v9533 - v9560)
  t290 = (v9651 * v9661)
  t291 = (v9661 | v9635)
  t292 = (v9572 * v9681)
  t293 = (v9564 + v9690)
  t294 = (v9580 - v9690)
  t295 = (v9710 + v9694)
  t296 = (v9739 + v7767)
  t297 = (v9754 - v9746)
  t298 = (v9764 + v9756)
  t299 = (v9774 * v9766)
  t300 = (v9796 - v9746)
  t301 = (v9798 + v9787)
  t302 = (v9806 - v9781)
  t303 = (v9822 + v9814)
  t304 = (v9832 * v9794)
  t305 = (v9834 - v9746)
  t306 = (v9844 - v9781)
  t307 = (v9852 - v9840)
  t308 = (v9868 + v9860)
  t309 = (v9781 + v9746)
  t310 = (v9878 + v9840)
  t311 = (v9894 + v9886)
  t312 = (v9933 * v9929)
  t313 = (v9935 + v7091)
  t314 = (v9947 * v9931)
  t315 = (v9953 * v9931)
  t316 = (v9949 + v9966)
  t317 = (v9960 - v9966)
  t318 = (v9939 - v9966)
  t319 = (v9681 * v9978)
  t320 = (v9970 + v9994)
  t321 = (v9986 - v9994)
  t322 = (v9978 - v9994)
  t323 = (v9998 + v10022)
  t324 = (v10014 - v10022)
  t325 = (v10076 * v9794)
  t326 = (v10082 - v10084)
  t327 = (v10086 + v10069)
  t328 = (v10102 + v10094)
  t329 = (v10078 - v10084)
  t330 = (v10112 + v10084)
  t331 = (v10116 - v10112)
  t332 = (v10134 + v10126)
  t333 = (v10301 + v8248)
  t334 = (v9659 - v9663)
  t335 = (v10330 + v10322)
  t336 = (v10322 - v10340)
  t337 = (v10352 + v10344)
  t338 = (v10374 + v9663)
  t339 = (v10382 + v10340)
  t340 = (v10406 + v10398)
  t341 = (v10408 + v9344)
  t342 = (v10642 * v10640)
  t343 = (v10648 >> 0x20)
  t344 = (v10657 >> 0x3c)
  t345 = (v10650 >> (zext<64>(extract<7:0>(v10659)) & 0x3f))
  t346 = (v10644 ^ v10666)
  t347 = (v10704 * v10640)
  t348 = (v10711 ^ v10478)
  t349 = (v10766 * v10715)
  t350 = (v10772 ^ v10768)
  t351 = zext<?>(v10794)
  t352 = (v10804 * v10715)
  t353 = (v10810 ^ v10806)
  t354 = (((v10838 | v10842) == 1) ? v10756 : v10828)
  t355 = (((~(v10859) & ~(v10863)) == 1) ? v10812 : v10855)
  t356 = (v10867 * v10715)
  t357 = (v10873 ^ v10478)
  t358 = (v10886 ^ v10869)
  t359 = (v10900 * v10715)
  t360 = (v10906 - v10902)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2247)
  t418 = extract<55:48>(v2247)
  t419 = extract<47:40>(v2247)
  t420 = extract<39:32>(v2247)
  t421 = extract<31:24>(v2247)
  t422 = extract<23:16>(v2247)
  t423 = extract<15:8>(v2247)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2974)
  t446 = extract<55:48>(v2974)
  t447 = extract<47:40>(v2974)
  t448 = extract<39:32>(v2974)
  t449 = extract<31:24>(v2974)
  t450 = extract<23:16>(v2974)
  t451 = extract<15:8>(v2974)
  t452 = (v3455 - v3462)
  t453 = (extract<31:0>(v3481) & extract<31:0>(v3402))
  t454 = extract<63:56>(v3606)
  t455 = extract<55:48>(v3606)
  t456 = extract<47:40>(v3606)
  t457 = extract<39:32>(v3606)
  t458 = extract<31:24>(v3606)
  t459 = extract<23:16>(v3606)
  t460 = extract<15:8>(v3606)
  t461 = extract<63:56>(v3686)
  t462 = extract<55:48>(v3686)
  t463 = extract<47:40>(v3686)
  t464 = extract<39:32>(v3686)
  t465 = extract<31:24>(v3686)
  t466 = extract<23:16>(v3686)
  t467 = extract<15:8>(v3686)
  t468 = extract<63:56>(v3751)
  t469 = extract<55:48>(v3751)
  t470 = extract<47:40>(v3751)
  t471 = extract<39:32>(v3751)
  t472 = extract<31:24>(v3751)
  t473 = extract<23:16>(v3751)
  t474 = extract<15:8>(v3751)
  t475 = extract<63:56>(v3479)
  t476 = extract<55:48>(v3479)
  t477 = extract<47:40>(v3479)
  t478 = extract<39:32>(v3479)
  t479 = extract<31:24>(v3479)
  t480 = extract<23:16>(v3479)
  t481 = extract<15:8>(v3479)
  t482 = extract<63:56>(v3866)
  t483 = extract<55:48>(v3866)
  t484 = extract<47:40>(v3866)
  t485 = extract<39:32>(v3866)
  t486 = extract<31:24>(v3866)
  t487 = extract<23:16>(v3866)
  t488 = extract<15:8>(v3866)
  t489 = (0x1 & ((v3775 == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v3928)
  t491 = (extract<31:0>(v3886) & v3929)
  t492 = extract<63:56>(v3933)
  t493 = extract<55:48>(v3933)
  t494 = extract<47:40>(v3933)
  t495 = extract<39:32>(v3933)
  t496 = extract<31:24>(v3932)
  t497 = extract<23:16>(v3932)
  t498 = extract<15:8>(v3932)
  t499 = extract<63:56>(v3964)
  t500 = extract<55:48>(v3964)
  t501 = extract<47:40>(v3964)
  t502 = extract<39:32>(v3964)
  t503 = extract<31:24>(v3964)
  t504 = extract<23:16>(v3964)
  t505 = extract<15:8>(v3964)
  t506 = extract<63:56>(v3995)
  t507 = extract<55:48>(v3995)
  t508 = extract<47:40>(v3995)
  t509 = extract<39:32>(v3995)
  t510 = extract<31:24>(v3995)
  t511 = extract<23:16>(v3995)
  t512 = extract<15:8>(v3995)
  t513 = extract<63:56>(v4255)
  t514 = extract<55:48>(v4255)
  t515 = extract<47:40>(v4255)
  t516 = extract<39:32>(v4255)
  t517 = extract<31:24>(v4255)
  t518 = extract<23:16>(v4255)
  t519 = extract<15:8>(v4255)
  t520 = extract<63:56>(v4310)
  t521 = extract<55:48>(v4310)
  t522 = extract<47:40>(v4310)
  t523 = extract<39:32>(v4310)
  t524 = extract<31:24>(v4310)
  t525 = extract<23:16>(v4310)
  t526 = extract<15:8>(v4310)
  t527 = extract<63:56>(v4821)
  t528 = extract<55:48>(v4821)
  t529 = extract<47:40>(v4821)
  t530 = extract<39:32>(v4821)
  t531 = extract<31:24>(v4821)
  t532 = extract<23:16>(v4821)
  t533 = extract<15:8>(v4821)
  t534 = extract<63:56>(v4834)
  t535 = extract<55:48>(v4834)
  t536 = extract<47:40>(v4834)
  t537 = extract<39:32>(v4834)
  t538 = extract<31:24>(v4834)
  t539 = extract<23:16>(v4834)
  t540 = extract<15:8>(v4834)
  t541 = extract<63:56>(v4847)
  t542 = extract<55:48>(v4847)
  t543 = extract<47:40>(v4847)
  t544 = extract<39:32>(v4847)
  t545 = extract<31:24>(v4847)
  t546 = extract<23:16>(v4847)
  t547 = extract<15:8>(v4847)
  t548 = extract<63:56>(v4860)
  t549 = extract<55:48>(v4860)
  t550 = extract<47:40>(v4860)
  t551 = extract<39:32>(v4860)
  t552 = extract<31:24>(v4860)
  t553 = extract<23:16>(v4860)
  t554 = extract<15:8>(v4860)
  t555 = extract<63:56>(v4873)
  t556 = extract<55:48>(v4873)
  t557 = extract<47:40>(v4873)
  t558 = extract<39:32>(v4873)
  t559 = extract<31:24>(v4873)
  t560 = extract<23:16>(v4873)
  t561 = extract<15:8>(v4873)
  t562 = ((v5258 == 0) ? 0x1 : 0x0)
  t563 = zext<?>(v5271)
  t564 = (v5272 & 0x1)
  t565 = (0x1 & v5275)
  t566 = extract<63:56>(v5152)
  t567 = extract<55:48>(v5152)
  t568 = extract<47:40>(v5152)
  t569 = extract<39:32>(v5152)
  t570 = extract<31:24>(v5152)
  t571 = extract<23:16>(v5152)
  t572 = extract<15:8>(v5152)
  t573 = extract<63:56>(v5304)
  t574 = extract<55:48>(v5304)
  t575 = extract<47:40>(v5304)
  t576 = extract<39:32>(v5304)
  t577 = extract<31:24>(v5304)
  t578 = extract<23:16>(v5304)
  t579 = extract<15:8>(v5304)
  t580 = extract<63:56>(v5350)
  t581 = extract<55:48>(v5350)
  t582 = extract<47:40>(v5350)
  t583 = extract<39:32>(v5350)
  t584 = extract<31:24>(v5350)
  t585 = extract<23:16>(v5350)
  t586 = extract<15:8>(v5350)
  t587 = extract<63:56>(v5460)
  t588 = extract<55:48>(v5460)
  t589 = extract<47:40>(v5460)
  t590 = extract<39:32>(v5460)
  t591 = extract<31:24>(v5460)
  t592 = extract<23:16>(v5460)
  t593 = extract<15:8>(v5460)
  t594 = extract<63:56>(v5495)
  t595 = extract<55:48>(v5495)
  t596 = extract<47:40>(v5495)
  t597 = extract<39:32>(v5495)
  t598 = extract<31:24>(v5495)
  t599 = extract<23:16>(v5495)
  t600 = extract<15:8>(v5495)
  t601 = extract<63:56>(v5639)
  t602 = extract<55:48>(v5639)
  t603 = extract<47:40>(v5639)
  t604 = extract<39:32>(v5639)
  t605 = extract<31:24>(v5639)
  t606 = extract<23:16>(v5639)
  t607 = extract<15:8>(v5639)
  t608 = extract<63:56>(v5670)
  t609 = extract<55:48>(v5670)
  t610 = extract<47:40>(v5670)
  t611 = extract<39:32>(v5670)
  t612 = extract<31:24>(v5670)
  t613 = extract<23:16>(v5670)
  t614 = extract<15:8>(v5670)
  t615 = extract<63:56>(v5929)
  t616 = extract<55:48>(v5929)
  t617 = extract<47:40>(v5929)
  t618 = extract<39:32>(v5929)
  t619 = extract<31:24>(v5929)
  t620 = extract<23:16>(v5929)
  t621 = extract<15:8>(v5929)
  t622 = extract<63:56>(v5933)
  t623 = extract<55:48>(v5933)
  t624 = extract<47:40>(v5933)
  t625 = extract<39:32>(v5933)
  t626 = extract<31:24>(v5933)
  t627 = extract<23:16>(v5933)
  t628 = extract<15:8>(v5933)
  t629 = extract<63:56>(v5953)
  t630 = extract<55:48>(v5953)
  t631 = extract<47:40>(v5953)
  t632 = extract<39:32>(v5953)
  t633 = extract<31:24>(v5953)
  t634 = extract<23:16>(v5953)
  t635 = extract<15:8>(v5953)
  t636 = extract<63:56>(v5949)
  t637 = extract<55:48>(v5949)
  t638 = extract<47:40>(v5949)
  t639 = extract<39:32>(v5949)
  t640 = extract<31:24>(v5949)
  t641 = extract<23:16>(v5949)
  t642 = extract<15:8>(v5949)
  t643 = extract<63:56>(v5907)
  t644 = extract<55:48>(v5907)
  t645 = extract<47:40>(v5907)
  t646 = extract<39:32>(v5907)
  t647 = extract<31:24>(v5907)
  t648 = extract<23:16>(v5907)
  t649 = extract<15:8>(v5907)
  t650 = extract<63:56>(v5963)
  t651 = extract<55:48>(v5963)
  t652 = extract<47:40>(v5963)
  t653 = extract<39:32>(v5963)
  t654 = extract<31:24>(v5963)
  t655 = extract<23:16>(v5963)
  t656 = extract<15:8>(v5963)
  t657 = extract<63:56>(v5941)
  t658 = extract<55:48>(v5941)
  t659 = extract<47:40>(v5941)
  t660 = extract<39:32>(v5941)
  t661 = extract<31:24>(v5941)
  t662 = extract<23:16>(v5941)
  t663 = extract<15:8>(v5941)
  t664 = extract<63:56>(v6153)
  t665 = extract<55:48>(v6153)
  t666 = extract<47:40>(v6153)
  t667 = extract<39:32>(v6153)
  t668 = extract<31:24>(v6153)
  t669 = extract<23:16>(v6153)
  t670 = extract<15:8>(v6153)
  t671 = extract<63:56>(v6123)
  t672 = extract<55:48>(v6123)
  t673 = extract<47:40>(v6123)
  t674 = extract<39:32>(v6123)
  t675 = extract<31:24>(v6123)
  t676 = extract<23:16>(v6123)
  t677 = extract<15:8>(v6123)
  t678 = extract<63:56>(v6147)
  t679 = extract<55:48>(v6147)
  t680 = extract<47:40>(v6147)
  t681 = extract<39:32>(v6147)
  t682 = extract<31:24>(v6147)
  t683 = extract<23:16>(v6147)
  t684 = extract<15:8>(v6147)
  t685 = extract<63:56>(v6116)
  t686 = extract<55:48>(v6116)
  t687 = extract<47:40>(v6116)
  t688 = extract<39:32>(v6116)
  t689 = extract<31:24>(v6116)
  t690 = extract<23:16>(v6116)
  t691 = extract<15:8>(v6116)
  t692 = extract<63:56>(v6168)
  t693 = extract<55:48>(v6168)
  t694 = extract<47:40>(v6168)
  t695 = extract<39:32>(v6168)
  t696 = extract<31:24>(v6168)
  t697 = extract<23:16>(v6168)
  t698 = extract<15:8>(v6168)
  t699 = extract<63:56>(v6165)
  t700 = extract<55:48>(v6165)
  t701 = extract<47:40>(v6165)
  t702 = extract<39:32>(v6165)
  t703 = extract<31:24>(v6165)
  t704 = extract<23:16>(v6165)
  t705 = extract<15:8>(v6165)
  t706 = extract<63:56>(v5935)
  t707 = extract<55:48>(v5935)
  t708 = extract<47:40>(v5935)
  t709 = extract<39:32>(v5935)
  t710 = extract<31:24>(v5935)
  t711 = extract<23:16>(v5935)
  t712 = extract<15:8>(v5935)
  t713 = extract<63:56>(v6360)
  t714 = extract<55:48>(v6360)
  t715 = extract<47:40>(v6360)
  t716 = extract<39:32>(v6360)
  t717 = extract<31:24>(v6360)
  t718 = extract<23:16>(v6360)
  t719 = extract<15:8>(v6360)
  t720 = extract<63:56>(v6156)
  t721 = extract<55:48>(v6156)
  t722 = extract<47:40>(v6156)
  t723 = extract<39:32>(v6156)
  t724 = extract<31:24>(v6156)
  t725 = extract<23:16>(v6156)
  t726 = extract<15:8>(v6156)
  t727 = extract<63:56>(v6162)
  t728 = extract<55:48>(v6162)
  t729 = extract<47:40>(v6162)
  t730 = extract<39:32>(v6162)
  t731 = extract<31:24>(v6162)
  t732 = extract<23:16>(v6162)
  t733 = extract<15:8>(v6162)
  t734 = extract<63:56>(v6150)
  t735 = extract<55:48>(v6150)
  t736 = extract<47:40>(v6150)
  t737 = extract<39:32>(v6150)
  t738 = extract<31:24>(v6150)
  t739 = extract<23:16>(v6150)
  t740 = extract<15:8>(v6150)
  t741 = extract<63:56>(v7321)
  t742 = extract<55:48>(v7321)
  t743 = extract<47:40>(v7321)
  t744 = extract<39:32>(v7321)
  t745 = extract<31:24>(v7321)
  t746 = extract<23:16>(v7321)
  t747 = extract<15:8>(v7321)
  t748 = (v7665 - v7672)
  t749 = extract<63:56>(v7702)
  t750 = extract<55:48>(v7702)
  t751 = extract<47:40>(v7702)
  t752 = extract<39:32>(v7702)
  t753 = extract<31:24>(v7702)
  t754 = extract<23:16>(v7702)
  t755 = extract<15:8>(v7702)
  t756 = extract<63:56>(v7715)
  t757 = extract<55:48>(v7715)
  t758 = extract<47:40>(v7715)
  t759 = extract<39:32>(v7715)
  t760 = extract<31:24>(v7715)
  t761 = extract<23:16>(v7715)
  t762 = extract<15:8>(v7715)
  t763 = extract<63:56>(v7741)
  t764 = extract<55:48>(v7741)
  t765 = extract<47:40>(v7741)
  t766 = extract<39:32>(v7741)
  t767 = extract<31:24>(v7741)
  t768 = extract<23:16>(v7741)
  t769 = extract<15:8>(v7741)
  t770 = extract<63:56>(v7754)
  t771 = extract<55:48>(v7754)
  t772 = extract<47:40>(v7754)
  t773 = extract<39:32>(v7754)
  t774 = extract<31:24>(v7754)
  t775 = extract<23:16>(v7754)
  t776 = extract<15:8>(v7754)
  t777 = extract<63:56>(v7767)
  t778 = extract<55:48>(v7767)
  t779 = extract<47:40>(v7767)
  t780 = extract<39:32>(v7767)
  t781 = extract<31:24>(v7767)
  t782 = extract<23:16>(v7767)
  t783 = extract<15:8>(v7767)
  t784 = extract<63:56>(v7793)
  t785 = extract<55:48>(v7793)
  t786 = extract<47:40>(v7793)
  t787 = extract<39:32>(v7793)
  t788 = extract<31:24>(v7793)
  t789 = extract<23:16>(v7793)
  t790 = extract<15:8>(v7793)
  t791 = (extract<31:0>(v7810) & extract<31:0>(v7612))
  t792 = extract<63:56>(v8248)
  t793 = extract<55:48>(v8248)
  t794 = extract<47:40>(v8248)
  t795 = extract<39:32>(v8248)
  t796 = extract<31:24>(v8248)
  t797 = extract<23:16>(v8248)
  t798 = extract<15:8>(v8248)
  t799 = extract<63:56>(v8550)
  t800 = extract<55:48>(v8550)
  t801 = extract<47:40>(v8550)
  t802 = extract<39:32>(v8550)
  t803 = extract<31:24>(v8550)
  t804 = extract<23:16>(v8550)
  t805 = extract<15:8>(v8550)
  t806 = extract<63:56>(v7091)
  t807 = extract<55:48>(v7091)
  t808 = extract<47:40>(v7091)
  t809 = extract<39:32>(v7091)
  t810 = extract<31:24>(v7091)
  t811 = extract<23:16>(v7091)
  t812 = extract<15:8>(v7091)
  t813 = extract<63:56>(v8666)
  t814 = extract<55:48>(v8666)
  t815 = extract<47:40>(v8666)
  t816 = extract<39:32>(v8666)
  t817 = extract<31:24>(v8666)
  t818 = extract<23:16>(v8666)
  t819 = extract<15:8>(v8666)
  t820 = (((v8555 == 1) ? 0x1 : 0x0) & 0x1)
  t821 = zext<?>(v8726)
  t822 = (extract<31:0>(v8686) & v8727)
  t823 = extract<63:56>(v8731)
  t824 = extract<55:48>(v8731)
  t825 = extract<47:40>(v8731)
  t826 = extract<39:32>(v8731)
  t827 = extract<31:24>(v8730)
  t828 = extract<23:16>(v8730)
  t829 = extract<15:8>(v8730)
  t830 = extract<63:56>(v8546)
  t831 = extract<55:48>(v8546)
  t832 = extract<47:40>(v8546)
  t833 = extract<39:32>(v8546)
  t834 = extract<31:24>(v8546)
  t835 = extract<23:16>(v8546)
  t836 = extract<15:8>(v8546)
  t837 = extract<63:56>(v8850)
  t838 = extract<55:48>(v8850)
  t839 = extract<47:40>(v8850)
  t840 = extract<39:32>(v8850)
  t841 = extract<31:24>(v8850)
  t842 = extract<23:16>(v8850)
  t843 = extract<15:8>(v8850)
  t844 = extract<63:56>(v9109)
  t845 = extract<55:48>(v9109)
  t846 = extract<47:40>(v9109)
  t847 = extract<39:32>(v9109)
  t848 = extract<31:24>(v9109)
  t849 = extract<23:16>(v9109)
  t850 = extract<15:8>(v9109)
  t851 = extract<63:56>(v9344)
  t852 = extract<55:48>(v9344)
  t853 = extract<47:40>(v9344)
  t854 = extract<39:32>(v9344)
  t855 = extract<31:24>(v9344)
  t856 = extract<23:16>(v9344)
  t857 = extract<15:8>(v9344)
  t858 = ((v9449 == 0) ? 0x1 : 0x0)
  t859 = zext<?>(v9460)
  t860 = extract<63:56>(v9352)
  t861 = extract<55:48>(v9352)
  t862 = extract<47:40>(v9352)
  t863 = extract<39:32>(v9352)
  t864 = extract<31:24>(v9352)
  t865 = extract<23:16>(v9352)
  t866 = extract<15:8>(v9352)
  t867 = extract<63:56>(v9491)
  t868 = extract<55:48>(v9491)
  t869 = extract<47:40>(v9491)
  t870 = extract<39:32>(v9491)
  t871 = extract<31:24>(v9491)
  t872 = extract<23:16>(v9491)
  t873 = extract<15:8>(v9491)
  t874 = extract<63:56>(v9714)
  t875 = extract<55:48>(v9714)
  t876 = extract<47:40>(v9714)
  t877 = extract<39:32>(v9714)
  t878 = extract<31:24>(v9714)
  t879 = extract<23:16>(v9714)
  t880 = extract<15:8>(v9714)
  t881 = extract<63:56>(v9910)
  t882 = extract<55:48>(v9910)
  t883 = extract<47:40>(v9910)
  t884 = extract<39:32>(v9910)
  t885 = extract<31:24>(v9910)
  t886 = extract<23:16>(v9910)
  t887 = extract<15:8>(v9910)
  t888 = extract<63:56>(v10048)
  t889 = extract<55:48>(v10048)
  t890 = extract<47:40>(v10048)
  t891 = extract<39:32>(v10048)
  t892 = extract<31:24>(v10048)
  t893 = extract<23:16>(v10048)
  t894 = extract<15:8>(v10048)
  t895 = extract<63:56>(v10148)
  t896 = extract<55:48>(v10148)
  t897 = extract<47:40>(v10148)
  t898 = extract<39:32>(v10148)
  t899 = extract<31:24>(v10148)
  t900 = extract<23:16>(v10148)
  t901 = extract<15:8>(v10148)
  t902 = extract<63:56>(v10303)
  t903 = extract<55:48>(v10303)
  t904 = extract<47:40>(v10303)
  t905 = extract<39:32>(v10303)
  t906 = extract<31:24>(v10303)
  t907 = extract<23:16>(v10303)
  t908 = extract<15:8>(v10303)
  t909 = extract<63:56>(v10472)
  t910 = extract<55:48>(v10472)
  t911 = extract<47:40>(v10472)
  t912 = extract<39:32>(v10472)
  t913 = extract<31:24>(v10472)
  t914 = extract<23:16>(v10472)
  t915 = extract<15:8>(v10472)
  t916 = extract<63:56>(v10476)
  t917 = extract<55:48>(v10476)
  t918 = extract<47:40>(v10476)
  t919 = extract<39:32>(v10476)
  t920 = extract<31:24>(v10476)
  t921 = extract<23:16>(v10476)
  t922 = extract<15:8>(v10476)
  t923 = extract<63:56>(v10496)
  t924 = extract<55:48>(v10496)
  t925 = extract<47:40>(v10496)
  t926 = extract<39:32>(v10496)
  t927 = extract<31:24>(v10496)
  t928 = extract<23:16>(v10496)
  t929 = extract<15:8>(v10496)
  t930 = extract<63:56>(v10492)
  t931 = extract<55:48>(v10492)
  t932 = extract<47:40>(v10492)
  t933 = extract<39:32>(v10492)
  t934 = extract<31:24>(v10492)
  t935 = extract<23:16>(v10492)
  t936 = extract<15:8>(v10492)
  t937 = extract<63:56>(v10450)
  t938 = extract<55:48>(v10450)
  t939 = extract<47:40>(v10450)
  t940 = extract<39:32>(v10450)
  t941 = extract<31:24>(v10450)
  t942 = extract<23:16>(v10450)
  t943 = extract<15:8>(v10450)
  t944 = extract<63:56>(v10506)
  t945 = extract<55:48>(v10506)
  t946 = extract<47:40>(v10506)
  t947 = extract<39:32>(v10506)
  t948 = extract<31:24>(v10506)
  t949 = extract<23:16>(v10506)
  t950 = extract<15:8>(v10506)
  t951 = extract<63:56>(v10484)
  t952 = extract<55:48>(v10484)
  t953 = extract<47:40>(v10484)
  t954 = extract<39:32>(v10484)
  t955 = extract<31:24>(v10484)
  t956 = extract<23:16>(v10484)
  t957 = extract<15:8>(v10484)
  t958 = extract<63:56>(v10632)
  t959 = extract<55:48>(v10632)
  t960 = extract<47:40>(v10632)
  t961 = extract<39:32>(v10632)
  t962 = extract<31:24>(v10632)
  t963 = extract<23:16>(v10632)
  t964 = extract<15:8>(v10632)
  t965 = extract<63:56>(v10634)
  t966 = extract<55:48>(v10634)
  t967 = extract<47:40>(v10634)
  t968 = extract<39:32>(v10634)
  t969 = extract<31:24>(v10634)
  t970 = extract<23:16>(v10634)
  t971 = extract<15:8>(v10634)
  t972 = extract<31:0>(v10774)
  t973 = -(v10756)
  t974 = extract<63:56>(v10756)
  t975 = extract<55:48>(v10756)
  t976 = extract<47:40>(v10756)
  t977 = extract<39:32>(v10756)
  t978 = extract<31:24>(v10756)
  t979 = extract<23:16>(v10756)
  t980 = extract<15:8>(v10756)
  t981 = -(v10821)
  t982 = extract<63:56>(v10478)
  t983 = extract<55:48>(v10478)
  t984 = extract<47:40>(v10478)
  t985 = extract<39:32>(v10478)
  t986 = extract<31:24>(v10478)
  t987 = extract<23:16>(v10478)
  t988 = extract<15:8>(v10478)
  t989 = extract<7:0>(v10902)
  t990 = (0x2 * extract<7:0>(v10902))
  t991 = (0x3 * extract<7:0>(v10902))
  t992 = (0x4 * extract<7:0>(v10902))
  t993 = (0x5 * extract<7:0>(v10902))
  t994 = (0x6 * extract<7:0>(v10902))
  t995 = (0x7 * extract<7:0>(v10902))
  t996 = (0x8 * extract<7:0>(v10902))
  t997 = (0x9 * extract<7:0>(v10902))
  t998 = (0xa * extract<7:0>(v10902))
  t999 = (0xb * extract<7:0>(v10902))
  t1000 = (0xc * extract<7:0>(v10902))
  t1001 = (0xd * extract<7:0>(v10902))
  t1002 = (0xe * extract<7:0>(v10902))
  t1003 = (0xf * extract<7:0>(v10902))
  t1004 = (0x10 * extract<7:0>(v10902))
  t1005 = (0x11 * extract<7:0>(v10902))
  t1006 = (0x12 * extract<7:0>(v10902))
  t1007 = (0x13 * extract<7:0>(v10902))
  t1008 = (0x14 * extract<7:0>(v10902))
  t1009 = (0x15 * extract<7:0>(v10902))
  t1010 = (0x16 * extract<7:0>(v10902))
  t1011 = (0x17 * extract<7:0>(v10902))
  t1012 = (0x18 * extract<7:0>(v10902))
  t1013 = (0x19 * extract<7:0>(v10902))
  t1014 = (0x1a * extract<7:0>(v10902))
  t1015 = (0x1b * extract<7:0>(v10902))
  t1016 = (0x1c * extract<7:0>(v10902))
  t1017 = (0x1d * extract<7:0>(v10902))
  t1018 = (0x1e * extract<7:0>(v10902))
  t1019 = (0x1f * extract<7:0>(v10902))
  t1020 = (0x20 * extract<7:0>(v10902))
  t1021 = (0x21 * extract<7:0>(v10902))
  t1022 = (0x22 * extract<7:0>(v10902))
  t1023 = (0x23 * extract<7:0>(v10902))
  t1024 = (0x24 * extract<7:0>(v10902))
  t1025 = (0x25 * extract<7:0>(v10902))
  t1026 = (0x26 * extract<7:0>(v10902))
  t1027 = (0x27 * extract<7:0>(v10902))
  t1028 = (0x28 * extract<7:0>(v10902))
  t1029 = (0x29 * extract<7:0>(v10902))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d69c4c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180675876: mov rbp, rsp
    rbp = v2770;

    // 0x180675880: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1806758b3: seta r13b
    r13 = t1;

    // 0x1806758c9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1806758fd: mov rdi, rsi
    rdi = v2886;

    // 0x180675928: mov r14, r9
    r14 = v2935;

    // 0x18067593b: sub rdi, r8
    rdi = v2948;

    // 0x18067594b: mov r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x180675957: add rbx, r8
    rbx = v2980;

    // 0x18067595a: add rbx, r9
    rbx = v2988;

    // 0x18067598f: mov rbx, r10
    rbx = v2792;

    // 0x180675995: sub rdx, rdi
    rdx = v3057;

    // 0x1806759a9: mov r15, r14
    r15 = v2937;

    // 0x1806759af: add r8, rdi
    r8 = v3089;

    // 0x1806759b2: add r8, rsi
    r8 = v3097;

    // 0x1806759c6: mov rdx, r11
    rdx = v2974;

    // 0x1806759c9: xor rdx, rsi
    rdx = t2;

    // 0x1806759cc: imul rdx, rsi
    rdx = t3;

    // 0x1806759d0: mov rcx, rdx
    rcx = v3135;

    // 0x1806759d3: shr rcx, 0x3c
    rcx = t4;

    // 0x1806759d7: mov rdi, rdx
    rdi = v3135;

    // 0x1806759da: shr rdi, 0x20
    rdi = t5;

    // 0x1806759de: shr rdi, cl
    rdi = t6;

    // 0x1806759e1: xor rdi, rdx
    rdi = t7;

    // 0x1806759ee: mov r9, r11
    r9 = v2974;

    // 0x1806759f1: xor r9, r8
    r9 = t8;

    // 0x1806759f4: imul r9, r8
    r9 = t9;

    // 0x1806759f8: mov rcx, r9
    rcx = v3182;

    // 0x1806759fb: shr rcx, 0x3c
    rcx = t10;

    // 0x1806759ff: mov rdx, r9
    rdx = v3182;

    // 0x180675a02: shr rdx, 0x20
    rdx = t11;

    // 0x180675a06: shr rdx, cl
    rdx = t12;

    // 0x180675a09: imul rdi, rsi
    rdi = t13;

    // 0x180675a0d: xor rdx, r9
    rdx = t14;

    // 0x180675a10: imul rdx, r8
    rdx = t15;

    // 0x180675a14: xor rdi, rdx
    rdi = t16;

    // 0x180675a21: mov r9, r11
    r9 = v2974;

    // 0x180675a24: xor r9, r8
    r9 = t17;

    // 0x180675a27: imul r9, r8
    r9 = t18;

    // 0x180675a2b: mov rcx, r9
    rcx = v3244;

    // 0x180675a2e: shr rcx, 0x3c
    rcx = t19;

    // 0x180675a32: mov r10, r9
    r10 = v3244;

    // 0x180675a35: shr r10, 0x20
    r10 = t20;

    // 0x180675a39: shr r10, cl
    r10 = t21;

    // 0x180675a46: add rsi, rdi
    rsi = t22;

    // 0x180675a49: xor r10, r9
    r10 = t23;

    // 0x180675a4c: imul r10, r8
    r10 = t24;

    // 0x180675a50: xor r10, rdx
    r10 = t25;

    // 0x180675a5d: xor r8, r10
    r8 = t26;

    // 0x180675a6a: mov r9, r11
    r9 = v2974;

    // 0x180675a74: xor r9, rdi
    r9 = t27;

    // 0x180675a77: imul r9, rdi
    r9 = t28;

    // 0x180675a7b: mov rcx, r9
    rcx = v3332;

    // 0x180675a7e: shr rcx, 0x3c
    rcx = t29;

    // 0x180675a82: mov r10, r9
    r10 = v3332;

    // 0x180675a85: shr r10, 0x20
    r10 = t30;

    // 0x180675a89: shr r10, cl
    r10 = t31;

    // 0x180675a8c: xor r10, r9
    r10 = t32;

    // 0x180675a8f: imul r10, rdi
    r10 = t33;

    // 0x180675a93: xor r10, rdx
    r10 = t34;

    // 0x180675aa0: xor rcx, r10
    rcx = t35;

    // 0x180675aa5: or rcx, r8
    rcx = t36;

    // 0x180675aa8: sete dil
    rdi = t37;

    // 0x180675ab6: mov r9, r11
    r9 = v2974;

    // 0x180675ab9: xor r9, r8
    r9 = t38;

    // 0x180675abc: imul r9, r8
    r9 = t39;

    // 0x180675ac0: mov rcx, r9
    rcx = v3415;

    // 0x180675ac3: shr rcx, 0x3c
    rcx = t40;

    // 0x180675ac7: mov r10, r9
    r10 = v3415;

    // 0x180675aca: shr r10, 0x20
    r10 = t41;

    // 0x180675ace: shr r10, cl
    r10 = t42;

    // 0x180675ad1: xor r10, r9
    r10 = t43;

    // 0x180675ad4: imul r10, r8
    r10 = t44;

    // 0x180675ad8: xor r10, rdx
    r10 = t45;

    // 0x180675aeb: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x180675af3: sete r11b
    r11 = t46;

    // 0x180675af7: and r11d, edi
    r11 = t47;

    // 0x180675b04: mov r8, r9
    r8 = v3479;

    // 0x180675b07: xor r8, rdi
    r8 = t48;

    // 0x180675b0a: imul r8, rdi
    r8 = t49;

    // 0x180675b0e: mov rcx, r8
    rcx = v3502;

    // 0x180675b11: shr rcx, 0x3c
    rcx = t50;

    // 0x180675b15: mov rdx, r8
    rdx = v3502;

    // 0x180675b18: shr rdx, 0x20
    rdx = t51;

    // 0x180675b1c: shr rdx, cl
    rdx = t52;

    // 0x180675b1f: imul r11, rsi
    r11 = t53;

    // 0x180675b23: xor rdx, r8
    rdx = t54;

    // 0x180675b26: imul rdx, rdi
    rdx = t55;

    // 0x180675b34: mov rdi, r9
    rdi = v3479;

    // 0x180675b37: xor rdi, rsi
    rdi = t56;

    // 0x180675b3a: imul rdi, rsi
    rdi = t57;

    // 0x180675b3e: mov rcx, rdi
    rcx = v3557;

    // 0x180675b41: shr rcx, 0x3c
    rcx = t58;

    // 0x180675b45: mov r8, rdi
    r8 = v3557;

    // 0x180675b48: shr r8, 0x20
    r8 = t59;

    // 0x180675b4c: shr r8, cl
    r8 = t60;

    // 0x180675b4f: xor r8, rdi
    r8 = t61;

    // 0x180675b52: imul r8, rsi
    r8 = t62;

    // 0x180675b56: xor r8, rdx
    r8 = t63;

    // 0x180675b63: xor rcx, r8
    rcx = t64;

    // 0x180675b66: mov r10, rcx
    r10 = v3606;

    // 0x180675b7a: mov rdi, r9
    rdi = v3479;

    // 0x180675b7d: xor rdi, rsi
    rdi = t65;

    // 0x180675b80: imul rdi, rsi
    rdi = t66;

    // 0x180675b84: mov rcx, rdi
    rcx = v3637;

    // 0x180675b87: shr rcx, 0x3c
    rcx = t67;

    // 0x180675b8b: mov r8, rdi
    r8 = v3637;

    // 0x180675b8e: shr r8, 0x20
    r8 = t68;

    // 0x180675b92: shr r8, cl
    r8 = t69;

    // 0x180675b95: xor r8, rdi
    r8 = t70;

    // 0x180675b98: imul r8, rsi
    r8 = t71;

    // 0x180675b9c: xor r8, rdx
    r8 = t72;

    // 0x180675ba9: xor rsi, r8
    rsi = t73;

    // 0x180675bc4: sub r8, r11
    r8 = t74;

    // 0x180675bc7: add r8, 0x5ce36
    r8 = t75;

    // 0x180675bd9: imul r8, rcx
    r8 = v3730;

    // 0x180675bdd: mov r14, r8
    r14 = v3751;

    // 0x180675be7: mov rcx, r10
    rcx = v3613;

    // 0x180675bea: or rcx, rsi
    rcx = t76;

    // 0x180675bed: sete sil
    rsi = t77;

    // 0x180675bfb: mov r8, r9
    r8 = v3479;

    // 0x180675bfe: mov r10, r9
    r10 = v3479;

    // 0x180675c08: xor r8, rdi
    r8 = t78;

    // 0x180675c0b: imul r8, rdi
    r8 = t79;

    // 0x180675c0f: mov rcx, r8
    rcx = v3803;

    // 0x180675c12: shr rcx, 0x3c
    rcx = t80;

    // 0x180675c16: mov r9, r8
    r9 = v3803;

    // 0x180675c19: shr r9, 0x20
    r9 = t81;

    // 0x180675c1d: shr r9, cl
    r9 = t82;

    // 0x180675c20: xor r9, r8
    r9 = t83;

    // 0x180675c23: imul r9, rdi
    r9 = t84;

    // 0x180675c27: and al, sil
    rax = t85;

    // 0x180675c2a: xor r9, rdx
    r9 = t86;

    // 0x180675c39: xor rsi, r9
    rsi = t87;

    // 0x180675c43: sete cl
    rcx = t88;

    // 0x180675c46: mov r8, rcx
    r8 = v3884;

    // 0x180675c53: mov rdi, r10
    rdi = v3783;

    // 0x180675c56: xor rdi, rsi
    rdi = t89;

    // 0x180675c59: imul rdi, rsi
    rdi = t90;

    // 0x180675c5d: mov rcx, rdi
    rcx = v3899;

    // 0x180675c60: shr rcx, 0x3c
    rcx = t91;

    // 0x180675c64: mov r9, rdi
    r9 = v3899;

    // 0x180675c67: shr r9, 0x20
    r9 = t92;

    // 0x180675c6b: shr r9, cl
    r9 = t93;

    // 0x180675c6e: movzx eax, al
    rax = t94;

    // 0x180675c71: and r8d, eax
    r8 = t95;

    // 0x180675c74: mov r10, r8
    r10 = v3933;

    // 0x180675c7e: xor r9, rdi
    r9 = t96;

    // 0x180675c81: imul r9, rsi
    r9 = t97;

    // 0x180675c85: xor r9, rdx
    r9 = t98;

    // 0x180675c8f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180675c9a: add rax, r11
    rax = t99;

    // 0x180675ca1: add r11, r14
    r11 = t100;

    // 0x180675ca4: mov rdx, r9
    rdx = v3964;

    // 0x180675ca7: sub rdx, r11
    rdx = t101;

    // 0x180675caa: mov rsi, r11
    rsi = v4014;

    // 0x180675cad: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180675cbf: mov r8, r11
    r8 = v4034;

    // 0x180675cc2: xor r8, rdi
    r8 = v4036;

    // 0x180675cc9: mov rcx, r8
    rcx = v4047;

    // 0x180675cd0: mov rax, r8
    rax = v4047;

    // 0x180675ce4: add r14, rdx
    r14 = t102;

    // 0x180675cf8: mov rdi, r11
    rdi = v4034;

    // 0x180675cfb: xor rdi, rdx
    rdi = v4097;

    // 0x180675d02: mov rcx, rdi
    rcx = v4108;

    // 0x180675d09: mov r8, rdi
    r8 = v4108;

    // 0x180675d2a: mov r9, rcx
    r9 = v4157;

    // 0x180675d3e: mov rdi, r11
    rdi = v4034;

    // 0x180675d41: xor rdi, rdx
    rdi = v4177;

    // 0x180675d48: mov rcx, rdi
    rcx = v4188;

    // 0x180675d4f: mov r8, rdi
    r8 = v4188;

    // 0x180675d77: imul r14, r10
    r14 = t103;

    // 0x180675d81: mov r10, rbx
    r10 = v3055;

    // 0x180675d8b: add rsi, r14
    rsi = t104;

    // 0x180675d98: sub rdi, rsi
    rdi = t105;

    // 0x180675d9b: mov r14, rsi
    r14 = v4292;

    // 0x180675dac: mov rbx, rdi
    rbx = v4325;

    // 0x180675daf: mov rcx, r9
    rcx = v4164;

    // 0x180675dc2: mov r8, r11
    r8 = v4034;

    // 0x180675dc5: xor r8, rdi
    r8 = v4342;

    // 0x180675dcc: mov rcx, r8
    rcx = v4353;

    // 0x180675dd3: mov r9, r8
    r9 = v4353;

    // 0x180675e1a: mov rdi, r11
    rdi = v4034;

    // 0x180675e1d: xor rdi, rdx
    rdi = v4451;

    // 0x180675e24: mov rcx, rdi
    rcx = v4462;

    // 0x180675e2b: mov r9, rdi
    r9 = v4462;

    // 0x180675e43: sub r9, r14
    r9 = t106;

    // 0x180675e46: mov rax, rbx
    rax = v4329;

    // 0x180675e4d: sub r9, rbx
    r9 = v4520;

    // 0x180675e5a: add rbx, r9
    rbx = t107;

    // 0x180675e69: lea rax, [r14 + rcx]
    rax = v4310;

    // 0x180675e77: sub r14, rax
    r14 = t108;

    // 0x180675e84: mov r9, r11
    r9 = v4034;

    // 0x180675e87: xor r9, rdi
    r9 = v4588;

    // 0x180675e8e: mov rcx, r9
    rcx = v4599;

    // 0x180675e95: mov rdx, r9
    rdx = v4599;

    // 0x180675ea9: mov rax, r11
    rax = v4034;

    // 0x180675eac: xor rax, r13
    rax = v4628;

    // 0x180675eb3: mov rcx, rax
    rcx = v4639;

    // 0x180675eba: mov rsi, rax
    rsi = v4639;

    // 0x180675eec: mov rdx, r11
    rdx = v4034;

    // 0x180675eef: xor rdx, rax
    rdx = v4706;

    // 0x180675ef6: mov rcx, rdx
    rcx = v4717;

    // 0x180675efd: mov r9, rdx
    r9 = v4717;

    // 0x180675f1e: mov r8, r15
    r8 = v3087;

    // 0x180675f35: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180675f3e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180675f47: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180675f53: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180675f5f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180675f6b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180675f73: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180675f85: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2996;

    // 0x180675f9e: mov r12, r11
    r12 = v4034;

    // 0x180675fa1: xor r12, r13
    r12 = v4885;

    // 0x180675fa8: mov rcx, r12
    rcx = v4907;

    // 0x180675faf: mov r10, r12
    r10 = v4907;

    // 0x180675fc3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3105;

    // 0x180675ff9: xor r11, rax
    r11 = v4995;

    // 0x180676000: mov rcx, r11
    rcx = v5004;

    // 0x180676007: mov r13, r11
    r13 = v5004;

    // 0x180676021: mov rax, r13
    rax = v5053;

    // 0x180676024: sub rax, qword ptr [rbp - 0x38]
    rax = t109;

    // 0x180676028: sub rax, qword ptr [rbp - 0x40]
    rax = v5062;

    // 0x18067602c: sub rax, rbx
    rax = v5070;

    // 0x18067602f: sub rax, r14
    rax = v5078;

    // 0x18067603c: add rdx, rax
    rdx = t110;

    // 0x18067603f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3751;

    // 0x180676046: add r15, qword ptr [rbp - 0x28]
    r15 = t111;

    // 0x18067604a: add r15, qword ptr [rbp - 0x80]
    r15 = t112;

    // 0x18067604e: add r15, qword ptr [rbp - 0x60]
    r15 = v5114;

    // 0x180676052: add r15, r14
    r15 = v5122;

    // 0x180676063: add r15, rax
    r15 = t113;

    // 0x180676066: add r15, rdx
    r15 = v5144;

    // 0x180676069: mov r14, qword ptr [rbp - 0x30]
    r14 = v3055;

    // 0x180676084: mov r10, qword ptr [rbp - 0x70]
    r10 = v4409;

    // 0x18067608f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2974;

    // 0x180676096: sub rdi, rcx
    rdi = t114;

    // 0x180676099: mov rdx, r12
    rdx = v5035;

    // 0x18067609c: or rdx, qword ptr [rbp - 0x20]
    rdx = v4784;

    // 0x1806760ad: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3866;

    // 0x1806760b4: or r10, qword ptr [rbp - 0xc0]
    r10 = t115;

    // 0x1806760be: or r10, qword ptr [rbp - 0xc8]
    r10 = t116;

    // 0x1806760c5: setne r8b
    r8 = t117;

    // 0x1806760c9: mov r11, qword ptr [rbp - 0x100]
    r11 = v2862;

    // 0x1806760d0: or r8b, r11b
    r8 = t117;

    // 0x1806760d3: movzx r10d, r8b
    r10 = t118;

    // 0x1806760d7: and r10d, esi
    r10 = t119;

    // 0x1806760de: and r8d, r10d
    r8 = t120;

    // 0x1806760e1: or r8, rdx
    r8 = v5286;

    // 0x1806760e4: imul rdi, r8
    rdi = t121;

    // 0x1806760e8: add rdi, rcx
    rdi = t122;

    // 0x1806760eb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2673;

    // 0x1806760f6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4821;

    // 0x1806760fa: sub r9, rcx
    r9 = t123;

    // 0x1806760fd: imul r9, r8
    r9 = t124;

    // 0x180676101: add r9, rcx
    r9 = t125;

    // 0x180676108: or rax, r11
    rax = v5262;

    // 0x18067610b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4860;

    // 0x18067610f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4834;

    // 0x180676113: sub rdi, rsi
    rdi = t126;

    // 0x180676116: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4312;

    // 0x18067611d: or rax, r9
    rax = v5388;

    // 0x180676120: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3933;

    // 0x180676127: or rax, rcx
    rax = v5397;

    // 0x18067612a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4433;

    // 0x180676131: or rax, r11
    rax = v5399;

    // 0x180676134: imul rax, rdi
    rax = t127;

    // 0x180676138: add rsi, rax
    rsi = t128;

    // 0x18067613b: mov r10, rsi
    r10 = v5419;

    // 0x18067614b: sub rsi, rax
    rsi = t129;

    // 0x180676158: add rax, rsi
    rax = t130;

    // 0x18067615f: add rax, r10
    rax = v5427;

    // 0x180676169: mov rax, qword ptr [rbp - 0xe0]
    rax = v3479;

    // 0x180676170: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4847;

    // 0x180676174: sub rax, rdx
    rax = t131;

    // 0x180676177: imul rax, r8
    rax = t132;

    // 0x18067617b: add rax, rdx
    rax = t133;

    // 0x180676192: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3982;

    // 0x1806761a9: add rdx, qword ptr [rbp - 0xd8]
    rdx = t134;

    // 0x1806761b0: imul rdx, rcx
    rdx = t135;

    // 0x1806761b4: mov r8, rcx
    r8 = v5397;

    // 0x1806761b7: sub rdi, rdx
    rdi = t136;

    // 0x1806761c4: add rsi, rdi
    rsi = t137;

    // 0x1806761c7: add rdi, r13
    rdi = t138;

    // 0x1806761ce: mov r10, r9
    r10 = v5388;

    // 0x1806761d1: sub rdi, rsi
    rdi = v5575;

    // 0x1806761d4: mov rcx, rdi
    rcx = v5589;

    // 0x1806761e1: add rdi, rcx
    rdi = t139;

    // 0x1806761e4: add rdx, rax
    rdx = t140;

    // 0x1806761e7: add rdx, rsi
    rdx = v5609;

    // 0x1806761f4: add rax, rdx
    rax = t141;

    // 0x1806761fb: add rax, rdi
    rax = v5627;

    // 0x18067620f: mov r14, qword ptr [rbp - 0x78]
    r14 = v4808;

    // 0x180676216: add rax, qword ptr [rbp - 0x28]
    rax = t142;

    // 0x18067622b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3738;

    // 0x180676232: imul rax, r9
    rax = v5689;

    // 0x180676240: imul r9, rcx
    r9 = v5697;

    // 0x180676251: imul rdx, r8
    rdx = t143;

    // 0x180676255: sub r9, rdx
    r9 = t144;

    // 0x180676262: add rsi, r9
    rsi = t145;

    // 0x180676269: sub r9, rsi
    r9 = v5717;

    // 0x180676276: add rdi, r9
    rdi = t146;

    // 0x18067627d: sub r9, rdi
    r9 = v5739;

    // 0x18067628a: add r8, r9
    r8 = t147;

    // 0x180676292: sub r9, r8
    r9 = v5761;

    // 0x18067629f: add rcx, r9
    rcx = t148;

    // 0x1806762a2: add rcx, 0x116a6
    rcx = t149;

    // 0x1806762b0: add rax, rdx
    rax = t150;

    // 0x1806762b3: add rax, rsi
    rax = v5821;

    // 0x1806762b6: add rax, rdi
    rax = v5829;

    // 0x1806762b9: add rax, r8
    rax = v5837;

    // 0x1806762bc: add rax, rcx
    rax = v5845;

    // 0x1806762c9: add rcx, rax
    rcx = t151;

    // 0x1806762cc: add rcx, r15
    rcx = t152;

    // 0x1806762cf: mov r12, rbx
    r12 = v5312;

    // 0x1806762d9: pop rbp
    rbp = v2057;

    // 0x1803ed3be: mov rsp, r12
    rsp = v5879;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5304;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5350;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5460;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5495;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v5913;

    // 0x180019c53: mov rbp, rdx
    rbp = v5923;

    // 0x180019c56: mov rsi, rcx
    rsi = v5921;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4873;

    // 0x180019c6b: mov rdi, r9
    rdi = v5935;

    // 0x180019c6e: imul rdi, rdx
    rdi = t153;

    // 0x180019c72: mov r8, rdi
    r8 = v6101;

    // 0x180019c75: shr r8, 0x20
    r8 = t154;

    // 0x180019c79: mov rcx, rdi
    rcx = v6101;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t155;

    // 0x180019c80: shr r8, cl
    r8 = t156;

    // 0x180019e8d: pop rbx
    rbx = v5941;

    // 0x180019e8e: pop rbp
    rbp = v5963;

    // 0x180019e8f: pop rdi
    rdi = v5907;

    // 0x180019e90: pop rsi
    rsi = v5949;

    // 0x180019e91: pop r12
    r12 = v5943;

    // 0x180019e93: pop r13
    r13 = v5953;

    // 0x180019e95: pop r14
    r14 = v5933;

    // 0x180019e97: pop r15
    r15 = v5929;

    // 0x180390143: pop rax
    rax = v5961;

    // 0x18039025e: pop rbx
    rbx = v6147;

    // 0x18039025f: pop rax
    rax = v6236;

    // 0x1803901b4: pop rax
    rax = v6363;

    // 0x18097897c: mov rax, qword ptr [r12]
    rax = v6790;

    // 0x180c0d7a2: mov rbp, rsp
    rbp = v6883;

    // 0x180c0d7ac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v6511;

    // 0x180c0d7b4: mov r14, qword ptr [r12 + 0x198]
    r14 = v6844;

    // 0x180c0d7d3: mov rax, rdx
    rax = v6920;

    // 0x180c0d844: imul r8, rdi
    r8 = v6940;

    // 0x180c0d87a: mov r13, qword ptr [r12 + 0xb8]
    r13 = v6165;

    // 0x180c0d882: imul r11, rax
    r11 = v7083;

    // 0x180c0d8ac: imul r8, rdi
    r8 = v7140;

    // 0x180c0d8d0: mov rdi, qword ptr [r12 + 0x138]
    rdi = v6162;

    // 0x180c0d8dc: imul r9, rax
    r9 = v7179;

    // 0x180c0d8fe: sub rcx, rdi
    rcx = t157;

    // 0x180c0d90b: add r11, rcx
    r11 = t158;

    // 0x180c0d918: mov r9, r13
    r9 = v7091;

    // 0x180c0d91b: xor r9, r8
    r9 = t159;

    // 0x180c0d91e: imul r9, r8
    r9 = t160;

    // 0x180c0d922: mov rcx, r9
    rcx = v7288;

    // 0x180c0d925: shr rcx, 0x3c
    rcx = t161;

    // 0x180c0d929: mov rdx, r9
    rdx = v7288;

    // 0x180c0d92c: shr rdx, 0x20
    rdx = t162;

    // 0x180c0d930: shr rdx, cl
    rdx = t163;

    // 0x180c0d933: imul r11, rax
    r11 = v7269;

    // 0x180c0d937: add r11, rdi
    r11 = t164;

    // 0x180c0d93e: xor rdx, r9
    rdx = t165;

    // 0x180c0d941: imul rdx, r8
    rdx = t166;

    // 0x180c0d94f: mov r8, r13
    r8 = v7091;

    // 0x180c0d952: xor r8, rdi
    r8 = t167;

    // 0x180c0d955: imul r8, rdi
    r8 = t168;

    // 0x180c0d959: mov rcx, r8
    rcx = v7362;

    // 0x180c0d95c: shr rcx, 0x3c
    rcx = t169;

    // 0x180c0d960: mov r9, r8
    r9 = v7362;

    // 0x180c0d963: shr r9, 0x20
    r9 = t170;

    // 0x180c0d967: shr r9, cl
    r9 = t171;

    // 0x180c0d96a: xor r9, r8
    r9 = t172;

    // 0x180c0d96d: imul r9, rdi
    r9 = t173;

    // 0x180c0d971: xor r9, rdx
    r9 = t174;

    // 0x180c0d97e: mov rbx, r13
    rbx = v7091;

    // 0x180c0d981: xor rbx, r11
    rbx = t175;

    // 0x180c0d984: imul rbx, r11
    rbx = t176;

    // 0x180c0d988: mov rcx, rbx
    rcx = v7420;

    // 0x180c0d98b: shr rcx, 0x3c
    rcx = t177;

    // 0x180c0d98f: mov rdi, rbx
    rdi = v7420;

    // 0x180c0d992: shr rdi, 0x20
    rdi = t178;

    // 0x180c0d996: shr rdi, cl
    rdi = t179;

    // 0x180c0d9a3: add r8, r9
    r8 = t180;

    // 0x180c0d9a6: xor rdi, rbx
    rdi = t181;

    // 0x180c0d9a9: imul rdi, r11
    rdi = t182;

    // 0x180c0d9ad: xor rdi, rdx
    rdi = t183;

    // 0x180c0d9ba: mov r11, r13
    r11 = v7091;

    // 0x180c0d9bd: xor r11, r9
    r11 = t184;

    // 0x180c0d9c0: imul r11, r9
    r11 = t185;

    // 0x180c0d9c4: mov rcx, r11
    rcx = v7488;

    // 0x180c0d9c7: shr rcx, 0x3c
    rcx = t186;

    // 0x180c0d9cb: mov rbx, r11
    rbx = v7488;

    // 0x180c0d9ce: shr rbx, 0x20
    rbx = t187;

    // 0x180c0d9d2: shr rbx, cl
    rbx = t188;

    // 0x180c0d9df: xor rcx, rdi
    rcx = t189;

    // 0x180c0d9e2: xor rbx, r11
    rbx = t190;

    // 0x180c0d9e5: imul rbx, r9
    rbx = t191;

    // 0x180c0d9f9: imul rdi, rax
    rdi = v7546;

    // 0x180c0da0d: xor rbx, rdx
    rbx = t192;

    // 0x180c0da1a: xor rdi, rbx
    rdi = t193;

    // 0x180c0da1f: or rdi, rcx
    rdi = t194;

    // 0x180c0da22: sete bl
    rbx = t195;

    // 0x180c0da2f: mov r9, r13
    r9 = v7091;

    // 0x180c0da32: xor r9, rdi
    r9 = t196;

    // 0x180c0da35: imul r9, rdi
    r9 = t197;

    // 0x180c0da39: mov rcx, r9
    rcx = v7625;

    // 0x180c0da3c: shr rcx, 0x3c
    rcx = t198;

    // 0x180c0da40: mov r11, r9
    r11 = v7625;

    // 0x180c0da43: shr r11, 0x20
    r11 = t199;

    // 0x180c0da47: shr r11, cl
    r11 = t200;

    // 0x180c0da4a: xor r11, r9
    r11 = t201;

    // 0x180c0da4d: imul r11, rdi
    r11 = t202;

    // 0x180c0da51: xor r11, rdx
    r11 = t203;

    // 0x180c0da64: mov rdi, qword ptr [r12]
    rdi = v6823;

    // 0x180c0da6f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6123;

    // 0x180c0da7b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6116;

    // 0x180c0da87: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6097;

    // 0x180c0da96: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6168;

    // 0x180c0daa5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5935;

    // 0x180c0dab4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6156;

    // 0x180c0dac0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6524;

    // 0x180c0dacc: mov rcx, qword ptr [r12 + 0x178]
    rcx = v6150;

    // 0x180c0dae9: sete r14b
    r14 = t204;

    // 0x180c0daed: and r14d, ebx
    r14 = t205;

    // 0x180c0daf0: imul r14, r8
    r14 = t206;

    // 0x180c0dafe: mov r8, r15
    r8 = v7808;

    // 0x180c0db01: xor r8, rsi
    r8 = v7824;

    // 0x180c0db08: mov rcx, r8
    rcx = v7835;

    // 0x180c0db0f: mov rdx, r8
    rdx = v7835;

    // 0x180c0db23: mov r11, r15
    r11 = v7808;

    // 0x180c0db26: xor r11, r9
    r11 = v7864;

    // 0x180c0db2d: mov rcx, r11
    rcx = v7875;

    // 0x180c0db34: mov rbx, r11
    rbx = v7875;

    // 0x180c0db5c: mov rbx, rcx
    rbx = v7935;

    // 0x180c0db70: mov r11, r15
    r11 = v7808;

    // 0x180c0db73: mov r8, r15
    r8 = v7808;

    // 0x180c0db76: xor r8, rsi
    r8 = v7955;

    // 0x180c0db7d: mov rcx, r8
    rcx = v7968;

    // 0x180c0db84: mov r9, r8
    r9 = v7968;

    // 0x180c0dbb6: sub r15, r14
    r15 = t207;

    // 0x180c0dbb9: add r15, 0x14046
    r15 = t208;

    // 0x180c0dbc0: imul r15, rax
    r15 = v8045;

    // 0x180c0dbc4: mov rcx, rbx
    rcx = v7942;

    // 0x180c0dbd7: mov r8, r11
    r8 = v7957;

    // 0x180c0dbe1: xor r8, rsi
    r8 = v8068;

    // 0x180c0dbe8: mov rcx, r8
    rcx = v8090;

    // 0x180c0dbef: mov r9, r8
    r9 = v8090;

    // 0x180c0dc29: mov r9, rsi
    r9 = v8170;

    // 0x180c0dc3d: mov r8, r11
    r8 = v7957;

    // 0x180c0dc40: xor r8, rsi
    r8 = v8190;

    // 0x180c0dc47: mov rcx, r8
    rcx = v8201;

    // 0x180c0dc4e: mov r10, r8
    r10 = v8201;

    // 0x180c0dc62: lea rcx, [r14 + rdi]
    rcx = t209;

    // 0x180c0dc6a: add r14, r15
    r14 = t210;

    // 0x180c0dc6d: sub r10, r14
    r10 = t211;

    // 0x180c0dc7a: add rdi, r10
    rdi = t212;

    // 0x180c0dc87: mov r8, r13
    r8 = v7091;

    // 0x180c0dc8a: xor r8, rsi
    r8 = t213;

    // 0x180c0dc8d: imul r8, rsi
    r8 = t214;

    // 0x180c0dc91: mov rcx, r8
    rcx = v8298;

    // 0x180c0dc94: shr rcx, 0x3c
    rcx = t215;

    // 0x180c0dc98: mov rdx, r8
    rdx = v8298;

    // 0x180c0dc9b: shr rdx, 0x20
    rdx = t216;

    // 0x180c0dc9f: shr rdx, cl
    rdx = t217;

    // 0x180c0dca2: xor rdx, r8
    rdx = t218;

    // 0x180c0dcaf: mov r11, r13
    r11 = v7091;

    // 0x180c0dcb2: xor r11, r10
    r11 = t219;

    // 0x180c0dcb5: imul r11, r10
    r11 = t220;

    // 0x180c0dcb9: mov rcx, r11
    rcx = v8345;

    // 0x180c0dcbc: shr rcx, 0x3c
    rcx = t221;

    // 0x180c0dcc0: mov r8, r11
    r8 = v8345;

    // 0x180c0dcc3: shr r8, 0x20
    r8 = t222;

    // 0x180c0dcc7: shr r8, cl
    r8 = t223;

    // 0x180c0dcca: imul rdx, rsi
    rdx = t224;

    // 0x180c0dcce: xor r8, r11
    r8 = t225;

    // 0x180c0dcd1: imul r8, r10
    r8 = t226;

    // 0x180c0dcd5: xor r8, rdx
    r8 = t227;

    // 0x180c0dce2: mov r10, r13
    r10 = v7091;

    // 0x180c0dce5: xor r10, rsi
    r10 = t228;

    // 0x180c0dce8: imul r10, rsi
    r10 = t229;

    // 0x180c0dcec: mov rcx, r10
    rcx = v8407;

    // 0x180c0dcef: shr rcx, 0x3c
    rcx = t230;

    // 0x180c0dcf3: mov r11, r10
    r11 = v8407;

    // 0x180c0dcf6: shr r11, 0x20
    r11 = t231;

    // 0x180c0dcfa: shr r11, cl
    r11 = t232;

    // 0x180c0dd07: xor rcx, r8
    rcx = t233;

    // 0x180c0dd0a: xor r11, r10
    r11 = t234;

    // 0x180c0dd0d: imul r11, rsi
    r11 = t235;

    // 0x180c0dd11: xor r11, rdx
    r11 = t236;

    // 0x180c0dd1e: xor rsi, r11
    rsi = t237;

    // 0x180c0dd21: mov r10, rsi
    r10 = v8465;

    // 0x180c0dd2c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6907;

    // 0x180c0dd3a: mov r8b, byte ptr [rbp - 0x10]
    r8 = t238;

    // 0x180c0dd41: add r14, rdi
    r14 = v8261;

    // 0x180c0dd4e: sub rdi, r14
    rdi = t239;

    // 0x180c0dd58: imul rdi, rsi
    rdi = v8525;

    // 0x180c0dd5c: or r10, rcx
    r10 = t240;

    // 0x180c0dd66: sete sil
    rsi = t241;

    // 0x180c0dd7b: mov rbx, r13
    rbx = v7091;

    // 0x180c0dd7e: xor rbx, r11
    rbx = t242;

    // 0x180c0dd81: imul rbx, r11
    rbx = t243;

    // 0x180c0dd85: mov rcx, rbx
    rcx = v8592;

    // 0x180c0dd88: shr rcx, 0x3c
    rcx = t244;

    // 0x180c0dd90: mov r12, rbx
    r12 = v8592;

    // 0x180c0dd93: shr r12, 0x20
    r12 = t245;

    // 0x180c0dd97: shr r12, cl
    r12 = t246;

    // 0x180c0dd9a: xor r12, rbx
    r12 = t247;

    // 0x180c0dd9d: imul r12, r11
    r12 = t248;

    // 0x180c0dda1: and sil, r8b
    rsi = t249;

    // 0x180c0dda4: xor r12, rdx
    r12 = t250;

    // 0x180c0ddb3: xor rcx, r12
    rcx = t251;

    // 0x180c0ddba: sete al
    rax = t252;

    // 0x180c0ddbd: mov r8, rax
    r8 = v8684;

    // 0x180c0ddca: xor r13, rax
    r13 = t253;

    // 0x180c0ddcd: imul r13, rax
    r13 = t254;

    // 0x180c0ddd1: mov rcx, r13
    rcx = v8697;

    // 0x180c0ddd4: shr rcx, 0x3c
    rcx = t255;

    // 0x180c0ddd8: mov r12, r13
    r12 = v8697;

    // 0x180c0dddb: shr r12, 0x20
    r12 = t256;

    // 0x180c0dddf: shr r12, cl
    r12 = t257;

    // 0x180c0dde2: movzx ecx, sil
    rcx = t258;

    // 0x180c0dde6: and r8d, ecx
    r8 = t259;

    // 0x180c0ddf0: xor r12, r13
    r12 = t260;

    // 0x180c0ddf3: imul r12, rax
    r12 = t261;

    // 0x180c0ddf7: xor r12, rdx
    r12 = t262;

    // 0x180c0ddfa: sub r12, r14
    r12 = t263;

    // 0x180c0de01: sub r12, rdi
    r12 = t264;

    // 0x180c0de0e: add r10, r12
    r10 = t265;

    // 0x180c0de1b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7780;

    // 0x180c0de1f: mov r13, rdx
    r13 = v8806;

    // 0x180c0de22: xor r13, rax
    r13 = v8804;

    // 0x180c0de29: mov rcx, r13
    rcx = v8817;

    // 0x180c0de30: mov r12, r13
    r12 = v8817;

    // 0x180c0de3a: imul r10, r8
    r10 = t266;

    // 0x180c0de3e: lea rcx, [rdi + r10]
    rcx = t267;

    // 0x180c0de46: add rcx, r14
    rcx = t268;

    // 0x180c0de53: sub r9, rcx
    r9 = t269;

    // 0x180c0de67: mov rax, rdx
    rax = v8806;

    // 0x180c0de6a: mov r8, rdx
    r8 = v8806;

    // 0x180c0de6d: xor rax, r13
    rax = v8892;

    // 0x180c0de74: mov rcx, rax
    rcx = v8905;

    // 0x180c0de7b: mov rdx, rax
    rdx = v8905;

    // 0x180c0dea6: mov rax, r8
    rax = v8896;

    // 0x180c0dea9: xor rax, rsi
    rax = v8961;

    // 0x180c0deb0: mov rcx, rax
    rcx = v8972;

    // 0x180c0deb7: mov r12, rax
    r12 = v8972;

    // 0x180c0ded8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6907;

    // 0x180c0dedc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7054;

    // 0x180c0deea: imul r9, rcx
    r9 = v8873;

    // 0x180c0deff: mov r12, r8
    r12 = v8896;

    // 0x180c0df02: xor r12, rax
    r12 = v9065;

    // 0x180c0df09: mov rcx, r12
    rcx = v9076;

    // 0x180c0df10: mov rsi, r12
    rsi = v9076;

    // 0x180c0df24: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7220;

    // 0x180c0df28: mov r11, qword ptr [rbp - 0x28]
    r11 = v7321;

    // 0x180c0df58: mov rdi, rcx
    rdi = v9163;

    // 0x180c0df65: mov rsi, r8
    rsi = v8896;

    // 0x180c0df68: xor rsi, rax
    rsi = v9172;

    // 0x180c0df6f: mov rcx, rsi
    rcx = v9183;

    // 0x180c0df76: mov r8, rsi
    r8 = v9183;

    // 0x180c0df8e: mov rax, r8
    rax = v9223;

    // 0x180c0df91: sub rax, r14
    rax = t270;

    // 0x180c0df94: sub rax, qword ptr [rbp - 0x68]
    rax = t271;

    // 0x180c0df98: sub rax, r10
    rax = t272;

    // 0x180c0df9b: sub rax, r9
    rax = t273;

    // 0x180c0dfa8: add rcx, rax
    rcx = t274;

    // 0x180c0dfab: add r15, qword ptr [rbp - 0x58]
    r15 = t275;

    // 0x180c0dfaf: add r15, qword ptr [rbp - 0x78]
    r15 = v9285;

    // 0x180c0dfb3: add r15, qword ptr [rbp - 0x70]
    r15 = t276;

    // 0x180c0dfb7: add r15, r9
    r15 = t277;

    // 0x180c0dfc4: add rax, r15
    rax = t278;

    // 0x180c0dfc7: mov rdx, rdi
    rdx = v9170;

    // 0x180c0dfd2: add rax, rcx
    rax = v9319;

    // 0x180c0dfd5: mov r11, rax
    r11 = v9344;

    // 0x180c0dfdc: mov rax, qword ptr [rbp - 0x90]
    rax = v8146;

    // 0x180c0dfea: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7702;

    // 0x180c0dff1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7793;

    // 0x180c0dff8: sub r10, r9
    r10 = t279;

    // 0x180c0dffb: or rdx, qword ptr [rbp - 0x10]
    rdx = v9039;

    // 0x180c0e013: mov r14, qword ptr [rbp - 0x48]
    r14 = v7539;

    // 0x180c0e025: mov rax, qword ptr [rbp - 0xe8]
    rax = v7009;

    // 0x180c0e02f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8666;

    // 0x180c0e033: or rbx, qword ptr [rbp - 0x88]
    rbx = t280;

    // 0x180c0e03a: setne bl
    rbx = t281;

    // 0x180c0e03d: or bl, r8b
    rbx = t281;

    // 0x180c0e040: movzx ebx, bl
    rbx = t282;

    // 0x180c0e04b: or rsi, rdx
    rsi = v9386;

    // 0x180c0e04e: imul rsi, r10
    rsi = v9378;

    // 0x180c0e052: add rsi, r9
    rsi = t283;

    // 0x180c0e055: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6786;

    // 0x180c0e06a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7715;

    // 0x180c0e071: mov r9, rsi
    r9 = v9525;

    // 0x180c0e074: imul r9, r10
    r9 = t284;

    // 0x180c0e078: add r9, qword ptr [rbp - 0xa0]
    r9 = v9529;

    // 0x180c0e089: imul r11, rsi
    r11 = t285;

    // 0x180c0e090: imul r10, rsi
    r10 = t286;

    // 0x180c0e094: mov rsi, r14
    rsi = v9415;

    // 0x180c0e097: imul rsi, r9
    rsi = v9533;

    // 0x180c0e09b: add r11, rsi
    r11 = t287;

    // 0x180c0e09e: sub r10, rsi
    r10 = t288;

    // 0x180c0e0a1: sub r9, rsi
    r9 = t289;

    // 0x180c0e0a4: or rcx, rax
    rcx = v9433;

    // 0x180c0e0b1: imul rax, r14
    rax = v9595;

    // 0x180c0e0c2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8170;

    // 0x180c0e0cd: sub rax, rbx
    rax = v9597;

    // 0x180c0e0dd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8533;

    // 0x180c0e0e1: imul r13, rsi
    r13 = v9627;

    // 0x180c0e0f5: mov r14, rax
    r14 = v9641;

    // 0x180c0e0f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8731;

    // 0x180c0e0ff: imul r15, rdi
    r15 = t290;

    // 0x180c0e103: or rdi, rsi
    rdi = t291;

    // 0x180c0e106: or rcx, rdi
    rcx = v9667;

    // 0x180c0e109: or rdi, r8
    rdi = v9667;

    // 0x180c0e10c: mov rax, r8
    rax = v9611;

    // 0x180c0e10f: imul r10, rdi
    r10 = t292;

    // 0x180c0e113: add r11, r10
    r11 = t293;

    // 0x180c0e116: sub r9, r10
    r9 = t294;

    // 0x180c0e119: imul r9, rdx
    r9 = v9702;

    // 0x180c0e11d: add r9, r11
    r9 = t295;

    // 0x180c0e120: mov r12, qword ptr [rbp - 0x38]
    r12 = v6786;

    // 0x180c0e133: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6907;

    // 0x180c0e13a: add rdx, qword ptr [rbp - 0x60]
    rdx = t296;

    // 0x180c0e13e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7728;

    // 0x180c0e145: sub r9, rdx
    r9 = t297;

    // 0x180c0e152: add r8, r9
    r8 = t298;

    // 0x180c0e155: or rcx, rax
    rcx = v9674;

    // 0x180c0e158: imul rcx, r8
    rcx = t299;

    // 0x180c0e169: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7741;

    // 0x180c0e170: mov r9, r11
    r9 = v9794;

    // 0x180c0e173: sub r9, rdx
    r9 = t300;

    // 0x180c0e176: add r9, r8
    r9 = t301;

    // 0x180c0e179: sub r9, rcx
    r9 = t302;

    // 0x180c0e186: add r8, r9
    r8 = t303;

    // 0x180c0e193: imul r9, r11
    r9 = t304;

    // 0x180c0e197: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9039;

    // 0x180c0e19b: imul r8, rsi
    r8 = v9824;

    // 0x180c0e19f: sub r9, rdx
    r9 = t305;

    // 0x180c0e1a2: sub r9, rcx
    r9 = t306;

    // 0x180c0e1a5: sub r9, r8
    r9 = t307;

    // 0x180c0e1b2: add r10, r9
    r10 = t308;

    // 0x180c0e1b5: add rcx, rdx
    rcx = t309;

    // 0x180c0e1b8: add rcx, r8
    rcx = t310;

    // 0x180c0e1c5: add rdx, rcx
    rdx = t311;

    // 0x180c0e1c8: mov rax, qword ptr [rbp - 0x20]
    rax = v9170;

    // 0x180c0e1d0: add rdx, r10
    rdx = v9896;

    // 0x180c0e1e5: mov r9, qword ptr [rbp - 0x100]
    r9 = v7754;

    // 0x180c0e1ec: mov rdx, r9
    rdx = v9931;

    // 0x180c0e1ef: imul rdx, rcx
    rdx = t312;

    // 0x180c0e1f3: add rdx, qword ptr [rbp - 0xd0]
    rdx = t313;

    // 0x180c0e204: imul r8, r9
    r8 = t314;

    // 0x180c0e20b: imul rcx, r9
    rcx = t315;

    // 0x180c0e20f: mov r9, qword ptr [rbp - 0x48]
    r9 = v7539;

    // 0x180c0e213: imul r9, rdx
    r9 = v9939;

    // 0x180c0e217: add r8, r9
    r8 = t316;

    // 0x180c0e21a: sub rcx, r9
    rcx = t317;

    // 0x180c0e21d: sub rdx, r9
    rdx = t318;

    // 0x180c0e220: imul rdi, rcx
    rdi = t319;

    // 0x180c0e224: add r8, rdi
    r8 = t320;

    // 0x180c0e227: sub rdx, rdi
    rdx = t321;

    // 0x180c0e22a: sub rcx, rdi
    rcx = t322;

    // 0x180c0e22d: imul rdx, rsi
    rdx = v10006;

    // 0x180c0e231: add r8, rdx
    r8 = t323;

    // 0x180c0e234: sub rcx, rdx
    rcx = t324;

    // 0x180c0e237: mov r10, rax
    r10 = v9904;

    // 0x180c0e23e: add rcx, r8
    rcx = v10026;

    // 0x180c0e261: imul rdx, r11
    rdx = t325;

    // 0x180c0e265: mov rdi, r11
    rdi = v9794;

    // 0x180c0e268: mov r8, qword ptr [rbp - 0x60]
    r8 = v7767;

    // 0x180c0e26c: sub rdi, r8
    rdi = t326;

    // 0x180c0e26f: add rdi, rcx
    rdi = t327;

    // 0x180c0e27c: add rcx, rdi
    rcx = t328;

    // 0x180c0e27f: imul rcx, rsi
    rcx = v10104;

    // 0x180c0e283: sub rdx, r8
    rdx = t329;

    // 0x180c0e286: lea rdi, [rcx + r8]
    rdi = t330;

    // 0x180c0e28a: sub rdx, rcx
    rdx = t331;

    // 0x180c0e297: add rcx, rdx
    rcx = t332;

    // 0x180c0e29e: add rcx, rdi
    rcx = v10124;

    // 0x180c0e2b3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7780;

    // 0x180c0e2bf: add rcx, rdx
    rcx = v10169;

    // 0x180c0e2d4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7689;

    // 0x180c0e2de: imul rcx, qword ptr [rbp - 0x50]
    rcx = v10202;

    // 0x180c0e2e6: mov rdi, rdx
    rdi = v10214;

    // 0x180c0e30b: add rdi, rdx
    rdi = v10244;

    // 0x180c0e344: add rcx, qword ptr [rbp - 0x58]
    rcx = t333;

    // 0x180c0e350: sub r14, r15
    r14 = t334;

    // 0x180c0e35d: add rcx, r14
    rcx = t335;

    // 0x180c0e360: imul rcx, rsi
    rcx = v10332;

    // 0x180c0e364: sub r14, rcx
    r14 = t336;

    // 0x180c0e371: add rdx, r14
    rdx = t337;

    // 0x180c0e378: add rbx, qword ptr [rbp - 0x108]
    rbx = v7563;

    // 0x180c0e382: add rbx, r15
    rbx = t338;

    // 0x180c0e385: add rbx, rcx
    rbx = t339;

    // 0x180c0e388: add rbx, rdx
    rbx = v10390;

    // 0x180c0e395: add rcx, rbx
    rcx = t340;

    // 0x180c0e398: add rcx, qword ptr [rbp - 0x30]
    rcx = t341;

    // 0x180c0e3a3: pop rbp
    rbp = v6150;

    // 0x1803cefaa: mov rsp, r12
    rsp = v9722;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6153;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9491;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9714;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9910;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5925;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6168;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6165;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10048;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6360;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6159;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10148;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6162;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10179;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6150;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5967;

    // 0x180019c50: mov r15, r8
    r15 = v10456;

    // 0x180019c53: mov rbp, rdx
    rbp = v10466;

    // 0x180019c56: mov rsi, rcx
    rsi = v10464;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v9109;

    // 0x180019c6b: mov rdi, r9
    rdi = v10478;

    // 0x180019c6e: imul rdi, rdx
    rdi = t342;

    // 0x180019c72: mov r8, rdi
    r8 = v10644;

    // 0x180019c75: shr r8, 0x20
    r8 = t343;

    // 0x180019c79: mov rcx, rdi
    rcx = v10644;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t344;

    // 0x180019c80: shr r8, cl
    r8 = t345;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10683;

    // 0x180019c97: sub rcx, r12
    rcx = v10685;

    // 0x180019ca3: xor rdi, r8
    rdi = t346;

    // 0x180019ca6: imul rdi, rdx
    rdi = t347;

    // 0x180019caa: xor rdi, r9
    rdi = t348;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10681;

    // 0x180019cb8: sub rcx, r13
    rcx = v10735;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v10638;

    // 0x180019cc4: sub rax, r13
    rax = v10683;

    // 0x180019cd1: imul rcx, rdi
    rcx = t349;

    // 0x180019cdf: xor r15, rcx
    r15 = t350;

    // 0x180019ce7: mov rbp, rax
    rbp = v10758;

    // 0x180019cea: mov ecx, r15d
    rcx = t351;

    // 0x180019cfa: imul rcx, rdi
    rcx = t352;

    // 0x180019d08: xor rdx, rcx
    rdx = t353;

    // 0x180019d0b: mov rcx, rdx
    rcx = v10812;

    // 0x180019d0e: xor rcx, rbp
    rcx = v10819;

    // 0x180019d11: add rbp, rax
    rbp = v10758;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t354;

    // 0x180019d23: cmova rbp, rdx
    rbp = t355;

    // 0x180019d31: imul rax, rdi
    rax = t356;

    // 0x180019d44: xor rcx, r9
    rcx = t357;

    // 0x180019d47: xor rcx, rax
    rcx = t358;

    // 0x180019d54: imul rax, rdi
    rax = t359;

    // 0x180019d5f: sub r8, rax
    r8 = t360;

    // 0x180019d62: mov rdx, rbp
    rdx = v10865;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t368;
    *(uint8_t*)0x7fff001fee7e = t369;
    *(uint8_t*)0x7fff001fee7d = t370;
    *(uint8_t*)0x7fff001fee7c = t371;
    *(uint8_t*)0x7fff001fee7b = t372;
    *(uint8_t*)0x7fff001fee7a = t373;
    *(uint8_t*)0x7fff001fee79 = t374;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t382;
    *(uint8_t*)0x7fff001feebe = t383;
    *(uint8_t*)0x7fff001feebd = t384;
    *(uint8_t*)0x7fff001feebc = t385;
    *(uint8_t*)0x7fff001feebb = t386;
    *(uint8_t*)0x7fff001feeba = t387;
    *(uint8_t*)0x7fff001feeb9 = t388;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t389;
    *(uint8_t*)0x7fff001feec6 = t390;
    *(uint8_t*)0x7fff001feec5 = t391;
    *(uint8_t*)0x7fff001feec4 = t392;
    *(uint8_t*)0x7fff001feec3 = t393;
    *(uint8_t*)0x7fff001feec2 = t394;
    *(uint8_t*)0x7fff001feec1 = t395;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t396;
    *(uint8_t*)0x7fff001feee6 = t397;
    *(uint8_t*)0x7fff001feee5 = t398;
    *(uint8_t*)0x7fff001feee4 = t399;
    *(uint8_t*)0x7fff001feee3 = t400;
    *(uint8_t*)0x7fff001feee2 = t401;
    *(uint8_t*)0x7fff001feee1 = t402;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t403;
    *(uint8_t*)0x7fff001feefe = t404;
    *(uint8_t*)0x7fff001feefd = t405;
    *(uint8_t*)0x7fff001feefc = t406;
    *(uint8_t*)0x7fff001feefb = t407;
    *(uint8_t*)0x7fff001feefa = t408;
    *(uint8_t*)0x7fff001feef9 = t409;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t410;
    *(uint8_t*)0x7fff001fef0e = t411;
    *(uint8_t*)0x7fff001fef0d = t412;
    *(uint8_t*)0x7fff001fef0c = t413;
    *(uint8_t*)0x7fff001fef0b = t414;
    *(uint8_t*)0x7fff001fef0a = t415;
    *(uint8_t*)0x7fff001fef09 = t416;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t417;
    *(uint8_t*)0x7fff001fef36 = t418;
    *(uint8_t*)0x7fff001fef35 = t419;
    *(uint8_t*)0x7fff001fef34 = t420;
    *(uint8_t*)0x7fff001fef33 = t421;
    *(uint8_t*)0x7fff001fef32 = t422;
    *(uint8_t*)0x7fff001fef31 = t423;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t431;
    *(uint8_t*)0x7fff001fef7e = t432;
    *(uint8_t*)0x7fff001fef7d = t433;
    *(uint8_t*)0x7fff001fef7c = t434;
    *(uint8_t*)0x7fff001fef7b = t435;
    *(uint8_t*)0x7fff001fef7a = t436;
    *(uint8_t*)0x7fff001fef79 = t437;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t438;
    *(uint8_t*)0x7fff001fefbe = t439;
    *(uint8_t*)0x7fff001fefbd = t440;
    *(uint8_t*)0x7fff001fefbc = t441;
    *(uint8_t*)0x7fff001fefbb = t442;
    *(uint8_t*)0x7fff001fefba = t443;
    *(uint8_t*)0x7fff001fefb9 = t444;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a067a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d69c5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d69c6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180675875: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18067589f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf4debeb7fcc3ff2f;

    // 0x1806758b0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf4debeb7fcc3ff30;

    // 0x1806758c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20aa48654aaf51c2;

    // 0x1806758db: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x20aa48654aaf51c1;

    // 0x1806758e6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2862;

    // 0x180675921: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xe3bf6775117b3e72;

    // 0x18067595d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2996;

    // 0x1806759b5: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3105;

    // 0x180675a6d: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t445;
    *(uint8_t*)0x7fff001fed4e = t446;
    *(uint8_t*)0x7fff001fed4d = t447;
    *(uint8_t*)0x7fff001fed4c = t448;
    *(uint8_t*)0x7fff001fed4b = t449;
    *(uint8_t*)0x7fff001fed4a = t450;
    *(uint8_t*)0x7fff001fed49 = t451;
    *(uint64_t*)0x7fff001fed48 = v2974;

    // 0x180675ae8: cmp r10, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x180675af7: and r11d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x180675b69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t454;
    *(uint8_t*)0x7fff001fed76 = t455;
    *(uint8_t*)0x7fff001fed75 = t456;
    *(uint8_t*)0x7fff001fed74 = t457;
    *(uint8_t*)0x7fff001fed73 = t458;
    *(uint8_t*)0x7fff001fed72 = t459;
    *(uint8_t*)0x7fff001fed71 = t460;
    *(uint64_t*)0x7fff001fed70 = v3606;

    // 0x180675bac: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t461;
    *(uint8_t*)0x7fff001fed6e = t462;
    *(uint8_t*)0x7fff001fed6d = t463;
    *(uint8_t*)0x7fff001fed6c = t464;
    *(uint8_t*)0x7fff001fed6b = t465;
    *(uint8_t*)0x7fff001fed6a = t466;
    *(uint8_t*)0x7fff001fed69 = t467;
    *(uint64_t*)0x7fff001fed68 = v3686;

    // 0x180675bb7: mov dword ptr [rbp - 0x14], edi
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x180675bd2: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3738;

    // 0x180675be0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t468;
    *(uint8_t*)0x7fff001fed86 = t469;
    *(uint8_t*)0x7fff001fed85 = t470;
    *(uint8_t*)0x7fff001fed84 = t471;
    *(uint8_t*)0x7fff001fed83 = t472;
    *(uint8_t*)0x7fff001fed82 = t473;
    *(uint8_t*)0x7fff001fed81 = t474;
    *(uint64_t*)0x7fff001fed80 = v3751;

    // 0x180675c01: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t475;
    *(uint8_t*)0x7fff001fed56 = t476;
    *(uint8_t*)0x7fff001fed55 = t477;
    *(uint8_t*)0x7fff001fed54 = t478;
    *(uint8_t*)0x7fff001fed53 = t479;
    *(uint8_t*)0x7fff001fed52 = t480;
    *(uint8_t*)0x7fff001fed51 = t481;
    *(uint64_t*)0x7fff001fed50 = v3479;

    // 0x180675c3c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t482;
    *(uint8_t*)0x7fff001fed7e = t483;
    *(uint8_t*)0x7fff001fed7d = t484;
    *(uint8_t*)0x7fff001fed7c = t485;
    *(uint8_t*)0x7fff001fed7b = t486;
    *(uint8_t*)0x7fff001fed7a = t487;
    *(uint8_t*)0x7fff001fed79 = t488;
    *(uint64_t*)0x7fff001fed78 = v3866;

    // 0x180675c6e: movzx eax, al
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x180675c71: and r8d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x180675c77: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v3933;

    // 0x180675c88: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t499;
    *(uint8_t*)0x7fff001fed5e = t500;
    *(uint8_t*)0x7fff001fed5d = t501;
    *(uint8_t*)0x7fff001fed5c = t502;
    *(uint8_t*)0x7fff001fed5b = t503;
    *(uint8_t*)0x7fff001fed5a = t504;
    *(uint8_t*)0x7fff001fed59 = t505;
    *(uint64_t*)0x7fff001fed58 = v3964;

    // 0x180675c93: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3982;

    // 0x180675c9d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t506;
    *(uint8_t*)0x7fff001fee0e = t507;
    *(uint8_t*)0x7fff001fee0d = t508;
    *(uint8_t*)0x7fff001fee0c = t509;
    *(uint8_t*)0x7fff001fee0b = t510;
    *(uint8_t*)0x7fff001fee0a = t511;
    *(uint8_t*)0x7fff001fee09 = t512;
    *(uint64_t*)0x7fff001fee08 = v3995;

    // 0x180675d2d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4157;

    // 0x180675d70: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4237;

    // 0x180675d7b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t513;
    *(uint8_t*)0x7fff001fedb6 = t514;
    *(uint8_t*)0x7fff001fedb5 = t515;
    *(uint8_t*)0x7fff001fedb4 = t516;
    *(uint8_t*)0x7fff001fedb3 = t517;
    *(uint8_t*)0x7fff001fedb2 = t518;
    *(uint8_t*)0x7fff001fedb1 = t519;
    *(uint64_t*)0x7fff001fedb0 = v4255;

    // 0x180675d84: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3055;

    // 0x180675da1: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4312;

    // 0x180675df7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4409;

    // 0x180675e09: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4433;

    // 0x180675e3f: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v4310;

    // 0x180675e49: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4329;

    // 0x180675e65: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4563;

    // 0x180675f2a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4784;

    // 0x180675f3a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4808;

    // 0x180675f43: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t527;
    *(uint8_t*)0x7fff001fedee = t528;
    *(uint8_t*)0x7fff001feded = t529;
    *(uint8_t*)0x7fff001fedec = t530;
    *(uint8_t*)0x7fff001fedeb = t531;
    *(uint8_t*)0x7fff001fedea = t532;
    *(uint8_t*)0x7fff001fede9 = t533;
    *(uint64_t*)0x7fff001fede8 = v4821;

    // 0x180675f4f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v4834;

    // 0x180675f5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v4847;

    // 0x180675f67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t548;
    *(uint8_t*)0x7fff001fede6 = t549;
    *(uint8_t*)0x7fff001fede5 = t550;
    *(uint8_t*)0x7fff001fede4 = t551;
    *(uint8_t*)0x7fff001fede3 = t552;
    *(uint8_t*)0x7fff001fede2 = t553;
    *(uint8_t*)0x7fff001fede1 = t554;
    *(uint64_t*)0x7fff001fede0 = v4860;

    // 0x180675f9a: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x180675fca: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff027 = t555;
    *(uint8_t*)0x7fff001ff026 = t556;
    *(uint8_t*)0x7fff001ff025 = t557;
    *(uint8_t*)0x7fff001ff024 = t558;
    *(uint8_t*)0x7fff001ff023 = t559;
    *(uint8_t*)0x7fff001ff022 = t560;
    *(uint8_t*)0x7fff001ff021 = t561;
    *(uint64_t*)0x7fff001ff020 = v4873;

    // 0x180675fe8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb3302f17b9ec8f75;

    // 0x1806760d3: movzx r10d, r8b
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x1806760d7: and r10d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1806760de: and r8d, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x1806760ef: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t566;
    *(uint8_t*)0x7fff001fee46 = t567;
    *(uint8_t*)0x7fff001fee45 = t568;
    *(uint8_t*)0x7fff001fee44 = t569;
    *(uint8_t*)0x7fff001fee43 = t570;
    *(uint8_t*)0x7fff001fee42 = t571;
    *(uint8_t*)0x7fff001fee41 = t572;
    *(uint64_t*)0x7fff001fee40 = v5152;

    // 0x1806760f2: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t573;
    *(uint8_t*)0x7fff001fee7e = t574;
    *(uint8_t*)0x7fff001fee7d = t575;
    *(uint8_t*)0x7fff001fee7c = t576;
    *(uint8_t*)0x7fff001fee7b = t577;
    *(uint8_t*)0x7fff001fee7a = t578;
    *(uint8_t*)0x7fff001fee79 = t579;
    *(uint64_t*)0x7fff001fee78 = v5304;

    // 0x180676104: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v5350;

    // 0x180676162: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
    *(uint64_t*)0x7fff001feec0 = v5460;

    // 0x18067617e: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t594;
    *(uint8_t*)0x7fff001fef0e = t595;
    *(uint8_t*)0x7fff001fef0d = t596;
    *(uint8_t*)0x7fff001fef0c = t597;
    *(uint8_t*)0x7fff001fef0b = t598;
    *(uint8_t*)0x7fff001fef0a = t599;
    *(uint8_t*)0x7fff001fef09 = t600;
    *(uint64_t*)0x7fff001fef08 = v5495;

    // 0x1806761fe: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v5639;

    // 0x18067621a: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t608;
    *(uint8_t*)0x7fff001fefe6 = t609;
    *(uint8_t*)0x7fff001fefe5 = t610;
    *(uint8_t*)0x7fff001fefe4 = t611;
    *(uint8_t*)0x7fff001fefe3 = t612;
    *(uint8_t*)0x7fff001fefe2 = t613;
    *(uint8_t*)0x7fff001fefe1 = t614;
    *(uint64_t*)0x7fff001fefe0 = v5670;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v5929;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v5933;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v5953;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v5943;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t636;
    *(uint8_t*)0x7fff001fefd6 = t637;
    *(uint8_t*)0x7fff001fefd5 = t638;
    *(uint8_t*)0x7fff001fefd4 = t639;
    *(uint8_t*)0x7fff001fefd3 = t640;
    *(uint8_t*)0x7fff001fefd2 = t641;
    *(uint8_t*)0x7fff001fefd1 = t642;
    *(uint64_t*)0x7fff001fefd0 = v5949;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t643;
    *(uint8_t*)0x7fff001fefce = t644;
    *(uint8_t*)0x7fff001fefcd = t645;
    *(uint8_t*)0x7fff001fefcc = t646;
    *(uint8_t*)0x7fff001fefcb = t647;
    *(uint8_t*)0x7fff001fefca = t648;
    *(uint8_t*)0x7fff001fefc9 = t649;
    *(uint64_t*)0x7fff001fefc8 = v5907;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t650;
    *(uint8_t*)0x7fff001fefc6 = t651;
    *(uint8_t*)0x7fff001fefc5 = t652;
    *(uint8_t*)0x7fff001fefc4 = t653;
    *(uint8_t*)0x7fff001fefc3 = t654;
    *(uint8_t*)0x7fff001fefc2 = t655;
    *(uint8_t*)0x7fff001fefc1 = t656;
    *(uint64_t*)0x7fff001fefc0 = v5963;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t657;
    *(uint8_t*)0x7fff001fefbe = t658;
    *(uint8_t*)0x7fff001fefbd = t659;
    *(uint8_t*)0x7fff001fefbc = t660;
    *(uint8_t*)0x7fff001fefbb = t661;
    *(uint8_t*)0x7fff001fefba = t662;
    *(uint8_t*)0x7fff001fefb9 = t663;
    *(uint64_t*)0x7fff001fefb8 = v5941;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v6095;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v6153;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v5961;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6222;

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
    *(uint8_t*)0x7fff001fee7f = t671;
    *(uint8_t*)0x7fff001fee7e = t672;
    *(uint8_t*)0x7fff001fee7d = t673;
    *(uint8_t*)0x7fff001fee7c = t674;
    *(uint8_t*)0x7fff001fee7b = t675;
    *(uint8_t*)0x7fff001fee7a = t676;
    *(uint8_t*)0x7fff001fee79 = t677;
    *(uint64_t*)0x7fff001fee78 = v6123;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6236;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t678;
    *(uint8_t*)0x7fff001fee26 = t679;
    *(uint8_t*)0x7fff001fee25 = t680;
    *(uint8_t*)0x7fff001fee24 = t681;
    *(uint8_t*)0x7fff001fee23 = t682;
    *(uint8_t*)0x7fff001fee22 = t683;
    *(uint8_t*)0x7fff001fee21 = t684;
    *(uint64_t*)0x7fff001fee20 = v6147;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6347;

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
    *(uint8_t*)0x7fff001feebf = t685;
    *(uint8_t*)0x7fff001feebe = t686;
    *(uint8_t*)0x7fff001feebd = t687;
    *(uint8_t*)0x7fff001feebc = t688;
    *(uint8_t*)0x7fff001feebb = t689;
    *(uint8_t*)0x7fff001feeba = t690;
    *(uint8_t*)0x7fff001feeb9 = t691;
    *(uint64_t*)0x7fff001feeb8 = v6116;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6097;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5925;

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
    *(uint8_t*)0x7fff001feee7 = t692;
    *(uint8_t*)0x7fff001feee6 = t693;
    *(uint8_t*)0x7fff001feee5 = t694;
    *(uint8_t*)0x7fff001feee4 = t695;
    *(uint8_t*)0x7fff001feee3 = t696;
    *(uint8_t*)0x7fff001feee2 = t697;
    *(uint8_t*)0x7fff001feee1 = t698;
    *(uint64_t*)0x7fff001feee0 = v6168;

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
    *(uint8_t*)0x7fff001feeff = t699;
    *(uint8_t*)0x7fff001feefe = t700;
    *(uint8_t*)0x7fff001feefd = t701;
    *(uint8_t*)0x7fff001feefc = t702;
    *(uint8_t*)0x7fff001feefb = t703;
    *(uint8_t*)0x7fff001feefa = t704;
    *(uint8_t*)0x7fff001feef9 = t705;
    *(uint64_t*)0x7fff001feef8 = v6165;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6363;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6511;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t706;
    *(uint8_t*)0x7fff001fef0e = t707;
    *(uint8_t*)0x7fff001fef0d = t708;
    *(uint8_t*)0x7fff001fef0c = t709;
    *(uint8_t*)0x7fff001fef0b = t710;
    *(uint8_t*)0x7fff001fef0a = t711;
    *(uint8_t*)0x7fff001fef09 = t712;
    *(uint64_t*)0x7fff001fef08 = v5935;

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
    *(uint8_t*)0x7fff001fef37 = t713;
    *(uint8_t*)0x7fff001fef36 = t714;
    *(uint8_t*)0x7fff001fef35 = t715;
    *(uint8_t*)0x7fff001fef34 = t716;
    *(uint8_t*)0x7fff001fef33 = t717;
    *(uint8_t*)0x7fff001fef32 = t718;
    *(uint8_t*)0x7fff001fef31 = t719;
    *(uint64_t*)0x7fff001fef30 = v6360;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6159;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v6156;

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
    *(uint8_t*)0x7fff001fef7f = t727;
    *(uint8_t*)0x7fff001fef7e = t728;
    *(uint8_t*)0x7fff001fef7d = t729;
    *(uint8_t*)0x7fff001fef7c = t730;
    *(uint8_t*)0x7fff001fef7b = t731;
    *(uint8_t*)0x7fff001fef7a = t732;
    *(uint8_t*)0x7fff001fef79 = t733;
    *(uint64_t*)0x7fff001fef78 = v6162;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v6524;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t734;
    *(uint8_t*)0x7fff001fefbe = t735;
    *(uint8_t*)0x7fff001fefbd = t736;
    *(uint8_t*)0x7fff001fefbc = t737;
    *(uint8_t*)0x7fff001fefbb = t738;
    *(uint8_t*)0x7fff001fefba = t739;
    *(uint8_t*)0x7fff001fefb9 = t740;
    *(uint64_t*)0x7fff001fefb8 = v6150;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v5967;

    // 0x1803ed3ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6790;

    // 0x18097898d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6823;

    // 0x18097899e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6844;

    // 0x180c0d7a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t734;
    *(uint8_t*)0x7fff001fee36 = t735;
    *(uint8_t*)0x7fff001fee35 = t736;
    *(uint8_t*)0x7fff001fee34 = t737;
    *(uint8_t*)0x7fff001fee33 = t738;
    *(uint8_t*)0x7fff001fee32 = t739;
    *(uint8_t*)0x7fff001fee31 = t740;
    *(uint64_t*)0x7fff001fee30 = v6150;

    // 0x180c0d7f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a297;

    // 0x180c0d7f3: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c0d801: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a298;

    // 0x180c0d819: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c4a;

    // 0x180c0d82a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c49;

    // 0x180c0d835: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7009;

    // 0x180c0d854: cmp r14, r9
    *(bytes<0>*)<sym> = 0xa4fb6b5f1162b4;

    // 0x180c0d8d8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7054;

    // 0x180c0d8e9: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v7220;

    // 0x180c0d8fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xe4;
    *(uint8_t*)0x7fff001fee1e = 0x24;
    *(uint8_t*)0x7fff001fee1d = 0x8;
    *(uint8_t*)0x7fff001fee1c = 0x46;
    *(uint8_t*)0x7fff001fee1b = 0xe0;
    *(uint8_t*)0x7fff001fee1a = 0xf2;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v6907;

    // 0x180c0d93a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t741;
    *(uint8_t*)0x7fff001fee0e = t742;
    *(uint8_t*)0x7fff001fee0d = t743;
    *(uint8_t*)0x7fff001fee0c = t744;
    *(uint8_t*)0x7fff001fee0b = t745;
    *(uint8_t*)0x7fff001fee0a = t746;
    *(uint8_t*)0x7fff001fee09 = t747;
    *(uint64_t*)0x7fff001fee08 = v7321;

    // 0x180c0d9fd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7539;

    // 0x180c0da06: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0xc8;
    *(uint8_t*)0x7fff001fed2d = 0x84;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x6f;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xbf;
    *(uint64_t*)0x7fff001fed28 = v7563;

    // 0x180c0da61: cmp r11, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x180c0da68: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xd;
    *(uint8_t*)0x7fff001fed56 = 0x51;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x11;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x4d;
    *(uint64_t*)0x7fff001fed50 = v7689;

    // 0x180c0da74: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t749;
    *(uint8_t*)0x7fff001fed6e = t750;
    *(uint8_t*)0x7fff001fed6d = t751;
    *(uint8_t*)0x7fff001fed6c = t752;
    *(uint8_t*)0x7fff001fed6b = t753;
    *(uint8_t*)0x7fff001fed6a = t754;
    *(uint8_t*)0x7fff001fed69 = t755;
    *(uint64_t*)0x7fff001fed68 = v7702;

    // 0x180c0da80: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t756;
    *(uint8_t*)0x7fff001fed5e = t757;
    *(uint8_t*)0x7fff001fed5d = t758;
    *(uint8_t*)0x7fff001fed5c = t759;
    *(uint8_t*)0x7fff001fed5b = t760;
    *(uint8_t*)0x7fff001fed5a = t761;
    *(uint8_t*)0x7fff001fed59 = t762;
    *(uint64_t*)0x7fff001fed58 = v7715;

    // 0x180c0da8f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x94;
    *(uint8_t*)0x7fff001fed46 = 0xd0;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0x13;
    *(uint8_t*)0x7fff001fed42 = 0x31;
    *(uint8_t*)0x7fff001fed41 = 0x11;
    *(uint64_t*)0x7fff001fed40 = v7728;

    // 0x180c0da9e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t763;
    *(uint8_t*)0x7fff001fed3e = t764;
    *(uint8_t*)0x7fff001fed3d = t765;
    *(uint8_t*)0x7fff001fed3c = t766;
    *(uint8_t*)0x7fff001fed3b = t767;
    *(uint8_t*)0x7fff001fed3a = t768;
    *(uint8_t*)0x7fff001fed39 = t769;
    *(uint64_t*)0x7fff001fed38 = v7741;

    // 0x180c0daad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t770;
    *(uint8_t*)0x7fff001fed36 = t771;
    *(uint8_t*)0x7fff001fed35 = t772;
    *(uint8_t*)0x7fff001fed34 = t773;
    *(uint8_t*)0x7fff001fed33 = t774;
    *(uint8_t*)0x7fff001fed32 = t775;
    *(uint8_t*)0x7fff001fed31 = t776;
    *(uint64_t*)0x7fff001fed30 = v7754;

    // 0x180c0dabc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t777;
    *(uint8_t*)0x7fff001fedd6 = t778;
    *(uint8_t*)0x7fff001fedd5 = t779;
    *(uint8_t*)0x7fff001fedd4 = t780;
    *(uint8_t*)0x7fff001fedd3 = t781;
    *(uint8_t*)0x7fff001fedd2 = t782;
    *(uint8_t*)0x7fff001fedd1 = t783;
    *(uint64_t*)0x7fff001fedd0 = v7767;

    // 0x180c0dac8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7780;

    // 0x180c0dad4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t784;
    *(uint8_t*)0x7fff001fed7e = t785;
    *(uint8_t*)0x7fff001fed7d = t786;
    *(uint8_t*)0x7fff001fed7c = t787;
    *(uint8_t*)0x7fff001fed7b = t788;
    *(uint8_t*)0x7fff001fed7a = t789;
    *(uint8_t*)0x7fff001fed79 = t790;
    *(uint64_t*)0x7fff001fed78 = v7793;

    // 0x180c0daed: and r14d, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x180c0db5f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc0;
    *(uint8_t*)0x7fff001fed9e = 0xb4;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x8c;
    *(uint8_t*)0x7fff001fed99 = 0x37;
    *(uint64_t*)0x7fff001fed98 = v7935;

    // 0x180c0dba5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x96;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0x41;
    *(uint8_t*)0x7fff001fed83 = 0x13;
    *(uint8_t*)0x7fff001fed82 = 0x20;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v8017;

    // 0x180c0dbda: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7957;

    // 0x180c0dc13: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x70;
    *(uint8_t*)0x7fff001feda6 = 0x79;
    *(uint8_t*)0x7fff001feda5 = 0x4c;
    *(uint8_t*)0x7fff001feda4 = 0x9b;
    *(uint8_t*)0x7fff001feda3 = 0xcc;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v8146;

    // 0x180c0dc2c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8170;

    // 0x180c0dc66: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t792;
    *(uint8_t*)0x7fff001fedde = t793;
    *(uint8_t*)0x7fff001feddd = t794;
    *(uint8_t*)0x7fff001feddc = t795;
    *(uint8_t*)0x7fff001feddb = t796;
    *(uint8_t*)0x7fff001fedda = t797;
    *(uint8_t*)0x7fff001fedd9 = t798;
    *(uint64_t*)0x7fff001fedd8 = v8248;

    // 0x180c0dd28: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8474;

    // 0x180c0dd35: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x180c0dd54: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8533;

    // 0x180c0dd5f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t799;
    *(uint8_t*)0x7fff001fedae = t800;
    *(uint8_t*)0x7fff001fedad = t801;
    *(uint8_t*)0x7fff001fedac = t802;
    *(uint8_t*)0x7fff001fedab = t803;
    *(uint8_t*)0x7fff001fedaa = t804;
    *(uint8_t*)0x7fff001feda9 = t805;
    *(uint64_t*)0x7fff001feda8 = v8550;

    // 0x180c0dd74: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t806;
    *(uint8_t*)0x7fff001fed66 = t807;
    *(uint8_t*)0x7fff001fed65 = t808;
    *(uint8_t*)0x7fff001fed64 = t809;
    *(uint8_t*)0x7fff001fed63 = t810;
    *(uint8_t*)0x7fff001fed62 = t811;
    *(uint8_t*)0x7fff001fed61 = t812;
    *(uint64_t*)0x7fff001fed60 = v7091;

    // 0x180c0dd8c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6786;

    // 0x180c0ddb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t813;
    *(uint8_t*)0x7fff001fedb6 = t814;
    *(uint8_t*)0x7fff001fedb5 = t815;
    *(uint8_t*)0x7fff001fedb4 = t816;
    *(uint8_t*)0x7fff001fedb3 = t817;
    *(uint8_t*)0x7fff001fedb2 = t818;
    *(uint8_t*)0x7fff001fedb1 = t819;
    *(uint64_t*)0x7fff001fedb0 = v8666;

    // 0x180c0dde2: movzx ecx, sil
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x180c0dde6: and r8d, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x180c0dde9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t823;
    *(uint8_t*)0x7fff001fed8e = t824;
    *(uint8_t*)0x7fff001fed8d = t825;
    *(uint8_t*)0x7fff001fed8c = t826;
    *(uint8_t*)0x7fff001fed8b = t827;
    *(uint8_t*)0x7fff001fed8a = t828;
    *(uint8_t*)0x7fff001fed89 = t829;
    *(uint64_t*)0x7fff001fed88 = v8731;

    // 0x180c0ddfd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t830;
    *(uint8_t*)0x7fff001fedce = t831;
    *(uint8_t*)0x7fff001fedcd = t832;
    *(uint8_t*)0x7fff001fedcc = t833;
    *(uint8_t*)0x7fff001fedcb = t834;
    *(uint8_t*)0x7fff001fedca = t835;
    *(uint8_t*)0x7fff001fedc9 = t836;
    *(uint64_t*)0x7fff001fedc8 = v8546;

    // 0x180c0de42: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t837;
    *(uint8_t*)0x7fff001fedc6 = t838;
    *(uint8_t*)0x7fff001fedc5 = t839;
    *(uint8_t*)0x7fff001fedc4 = t840;
    *(uint8_t*)0x7fff001fedc3 = t841;
    *(uint8_t*)0x7fff001fedc2 = t842;
    *(uint8_t*)0x7fff001fedc1 = t843;
    *(uint64_t*)0x7fff001fedc0 = v8850;

    // 0x180c0dee6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9039;

    // 0x180c0df2c: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff027 = t844;
    *(uint8_t*)0x7fff001ff026 = t845;
    *(uint8_t*)0x7fff001ff025 = t846;
    *(uint8_t*)0x7fff001ff024 = t847;
    *(uint8_t*)0x7fff001ff023 = t848;
    *(uint8_t*)0x7fff001ff022 = t849;
    *(uint8_t*)0x7fff001ff021 = t850;
    *(uint64_t*)0x7fff001ff020 = v9109;

    // 0x180c0df47: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5aab4eb49d444e85;

    // 0x180c0df8a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xb3;
    *(uint8_t*)0x7fff001fee0e = 0x6a;
    *(uint8_t*)0x7fff001fee0d = 0x6d;
    *(uint8_t*)0x7fff001fee0c = 0x2d;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0x78;
    *(uint8_t*)0x7fff001fee09 = 0xf5;
    *(uint64_t*)0x7fff001fee08 = v9223;

    // 0x180c0dfca: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9170;

    // 0x180c0dfd8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t851;
    *(uint8_t*)0x7fff001fee06 = t852;
    *(uint8_t*)0x7fff001fee05 = t853;
    *(uint8_t*)0x7fff001fee04 = t854;
    *(uint8_t*)0x7fff001fee03 = t855;
    *(uint8_t*)0x7fff001fee02 = t856;
    *(uint8_t*)0x7fff001fee01 = t857;
    *(uint64_t*)0x7fff001fee00 = v9344;

    // 0x180c0e040: movzx ebx, bl
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x180c0e059: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t860;
    *(uint8_t*)0x7fff001fee46 = t861;
    *(uint8_t*)0x7fff001fee45 = t862;
    *(uint8_t*)0x7fff001fee44 = t863;
    *(uint8_t*)0x7fff001fee43 = t864;
    *(uint8_t*)0x7fff001fee42 = t865;
    *(uint8_t*)0x7fff001fee41 = t866;
    *(uint64_t*)0x7fff001fee40 = v9352;

    // 0x180c0e05c: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t867;
    *(uint8_t*)0x7fff001fee7e = t868;
    *(uint8_t*)0x7fff001fee7d = t869;
    *(uint8_t*)0x7fff001fee7c = t870;
    *(uint8_t*)0x7fff001fee7b = t871;
    *(uint8_t*)0x7fff001fee7a = t872;
    *(uint8_t*)0x7fff001fee79 = t873;
    *(uint64_t*)0x7fff001fee78 = v9491;

    // 0x180c0e124: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t874;
    *(uint8_t*)0x7fff001feebe = t875;
    *(uint8_t*)0x7fff001feebd = t876;
    *(uint8_t*)0x7fff001feebc = t877;
    *(uint8_t*)0x7fff001feebb = t878;
    *(uint8_t*)0x7fff001feeba = t879;
    *(uint8_t*)0x7fff001feeb9 = t880;
    *(uint64_t*)0x7fff001feeb8 = v9714;

    // 0x180c0e1d3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t881;
    *(uint8_t*)0x7fff001feec6 = t882;
    *(uint8_t*)0x7fff001feec5 = t883;
    *(uint8_t*)0x7fff001feec4 = t884;
    *(uint8_t*)0x7fff001feec3 = t885;
    *(uint8_t*)0x7fff001feec2 = t886;
    *(uint8_t*)0x7fff001feec1 = t887;
    *(uint64_t*)0x7fff001feec0 = v9910;

    // 0x180c0e241: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t888;
    *(uint8_t*)0x7fff001fef0e = t889;
    *(uint8_t*)0x7fff001fef0d = t890;
    *(uint8_t*)0x7fff001fef0c = t891;
    *(uint8_t*)0x7fff001fef0b = t892;
    *(uint8_t*)0x7fff001fef0a = t893;
    *(uint8_t*)0x7fff001fef09 = t894;
    *(uint64_t*)0x7fff001fef08 = v10048;

    // 0x180c0e2a1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t895;
    *(uint8_t*)0x7fff001fef66 = t896;
    *(uint8_t*)0x7fff001fef65 = t897;
    *(uint8_t*)0x7fff001fef64 = t898;
    *(uint8_t*)0x7fff001fef63 = t899;
    *(uint8_t*)0x7fff001fef62 = t900;
    *(uint8_t*)0x7fff001fef61 = t901;
    *(uint64_t*)0x7fff001fef60 = v10148;

    // 0x180c0e2c2: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v10179;

    // 0x180c0e30e: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v10256;

    // 0x180c0e320: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10275;

    // 0x180c0e332: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10288;

    // 0x180c0e348: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t902;
    *(uint8_t*)0x7fff001feff6 = t903;
    *(uint8_t*)0x7fff001feff5 = t904;
    *(uint8_t*)0x7fff001feff4 = t905;
    *(uint8_t*)0x7fff001feff3 = t906;
    *(uint8_t*)0x7fff001feff2 = t907;
    *(uint8_t*)0x7fff001feff1 = t908;
    *(uint64_t*)0x7fff001feff0 = v10303;

    // 0x1803cefad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1803cefb2;

    // 0x1803cefba: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803cefbf;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t909;
    *(uint8_t*)0x7fff001feff6 = t910;
    *(uint8_t*)0x7fff001feff5 = t911;
    *(uint8_t*)0x7fff001feff4 = t912;
    *(uint8_t*)0x7fff001feff3 = t913;
    *(uint8_t*)0x7fff001feff2 = t914;
    *(uint8_t*)0x7fff001feff1 = t915;
    *(uint64_t*)0x7fff001feff0 = v10472;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t916;
    *(uint8_t*)0x7fff001fefee = t917;
    *(uint8_t*)0x7fff001fefed = t918;
    *(uint8_t*)0x7fff001fefec = t919;
    *(uint8_t*)0x7fff001fefeb = t920;
    *(uint8_t*)0x7fff001fefea = t921;
    *(uint8_t*)0x7fff001fefe9 = t922;
    *(uint64_t*)0x7fff001fefe8 = v10476;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t923;
    *(uint8_t*)0x7fff001fefe6 = t924;
    *(uint8_t*)0x7fff001fefe5 = t925;
    *(uint8_t*)0x7fff001fefe4 = t926;
    *(uint8_t*)0x7fff001fefe3 = t927;
    *(uint8_t*)0x7fff001fefe2 = t928;
    *(uint8_t*)0x7fff001fefe1 = t929;
    *(uint64_t*)0x7fff001fefe0 = v10496;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10486;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t930;
    *(uint8_t*)0x7fff001fefd6 = t931;
    *(uint8_t*)0x7fff001fefd5 = t932;
    *(uint8_t*)0x7fff001fefd4 = t933;
    *(uint8_t*)0x7fff001fefd3 = t934;
    *(uint8_t*)0x7fff001fefd2 = t935;
    *(uint8_t*)0x7fff001fefd1 = t936;
    *(uint64_t*)0x7fff001fefd0 = v10492;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t937;
    *(uint8_t*)0x7fff001fefce = t938;
    *(uint8_t*)0x7fff001fefcd = t939;
    *(uint8_t*)0x7fff001fefcc = t940;
    *(uint8_t*)0x7fff001fefcb = t941;
    *(uint8_t*)0x7fff001fefca = t942;
    *(uint8_t*)0x7fff001fefc9 = t943;
    *(uint64_t*)0x7fff001fefc8 = v10450;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t944;
    *(uint8_t*)0x7fff001fefc6 = t945;
    *(uint8_t*)0x7fff001fefc5 = t946;
    *(uint8_t*)0x7fff001fefc4 = t947;
    *(uint8_t*)0x7fff001fefc3 = t948;
    *(uint8_t*)0x7fff001fefc2 = t949;
    *(uint8_t*)0x7fff001fefc1 = t950;
    *(uint64_t*)0x7fff001fefc0 = v10506;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t951;
    *(uint8_t*)0x7fff001fefbe = t952;
    *(uint8_t*)0x7fff001fefbd = t953;
    *(uint8_t*)0x7fff001fefbc = t954;
    *(uint8_t*)0x7fff001fefbb = t955;
    *(uint8_t*)0x7fff001fefba = t956;
    *(uint8_t*)0x7fff001fefb9 = t957;
    *(uint64_t*)0x7fff001fefb8 = v10484;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10638;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10638;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t958;
    *(uint8_t*)0x7fff001fefb6 = t959;
    *(uint8_t*)0x7fff001fefb5 = t960;
    *(uint8_t*)0x7fff001fefb4 = t961;
    *(uint8_t*)0x7fff001fefb3 = t962;
    *(uint8_t*)0x7fff001fefb2 = t963;
    *(uint8_t*)0x7fff001fefb1 = t964;
    *(uint64_t*)0x7fff001fefb0 = v10632;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10737;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t965;
    *(uint8_t*)0x7fff001fef86 = t966;
    *(uint8_t*)0x7fff001fef85 = t967;
    *(uint8_t*)0x7fff001fef84 = t968;
    *(uint8_t*)0x7fff001fef83 = t969;
    *(uint8_t*)0x7fff001fef82 = t970;
    *(uint8_t*)0x7fff001fef81 = t971;
    *(uint64_t*)0x7fff001fef80 = v10634;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t972;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t973;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t974;
    *(uint8_t*)0x7fff001fefae = t975;
    *(uint8_t*)0x7fff001fefad = t976;
    *(uint8_t*)0x7fff001fefac = t977;
    *(uint8_t*)0x7fff001fefab = t978;
    *(uint8_t*)0x7fff001fefaa = t979;
    *(uint8_t*)0x7fff001fefa9 = t980;
    *(uint64_t*)0x7fff001fefa8 = v10756;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t981;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t982;
    *(uint8_t*)0x7fff001fefa6 = t983;
    *(uint8_t*)0x7fff001fefa5 = t984;
    *(uint8_t*)0x7fff001fefa4 = t985;
    *(uint8_t*)0x7fff001fefa3 = t986;
    *(uint8_t*)0x7fff001fefa2 = t987;
    *(uint8_t*)0x7fff001fefa1 = t988;
    *(uint64_t*)0x7fff001fefa0 = v10478;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;
```
