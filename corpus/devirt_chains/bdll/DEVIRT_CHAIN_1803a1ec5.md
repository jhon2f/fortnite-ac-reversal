# Devirtualized pseudocode — chain bdll_1803a1ec5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a1ec5` |
| seed | `0xd40789acaee2535d` |
| insns_emulated | `3320` |
| expected_insns | `907` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x56288e07fc88a497` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 5788 |
| stmts after lifting | 2118 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 570 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x178
   rdx = 0x5387c07f65ceb628
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x56288e07fc88a499
```

## CSE common sub-expressions

```
    t1 = -(v2876)
    t2 = (v2878 & v2886)
    t3 = (v2895 - v2792)
    t4 = (v2796 >> 0x21)
    t5 = (v2792 >> 0x21)
    t6 = zext<?>(v2927)
    t7 = zext<?>(v2936)
    t8 = (v2897 & v2886)
    t9 = zext<?>(v2960)
   t10 = (v2961 << 0x21)
   t11 = (v2969 | v2945)
   t12 = (v2985 ^ v2983)
   t13 = (v2987 * v2983)
   t14 = (v2998 >> 0x3c)
   t15 = (v3007 >> 0x20)
   t16 = (v3009 >> (zext<64>(extract<7:0>(v3000)) & 0x3f))
   t17 = (v3016 ^ v2994)
   t18 = (v3023 * v2983)
   t19 = (v3036 ^ v3034)
   t20 = (v3038 * v3034)
   t21 = (v3049 >> 0x3c)
   t22 = (v3058 >> 0x20)
   t23 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
   t24 = (v3067 ^ v3045)
   t25 = (v3074 * v3034)
   t26 = (v3081 ^ v3030)
   t27 = (v3092 ^ v3085)
   t28 = (v3103 ^ v3101)
   t29 = (v3105 * v3101)
   t30 = (v3116 >> 0x3c)
   t31 = (v3125 >> 0x20)
   t32 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t33 = (v3134 ^ v3112)
   t34 = (v3141 * v3101)
   t35 = (v3148 ^ v3030)
   t36 = (v3159 ^ v3152)
   t37 = (v3161 | v3094)
   t38 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t39 = (v3186 ^ v3184)
   t40 = (v3188 * v3184)
   t41 = (v3199 >> 0x3c)
   t42 = (v3208 >> 0x20)
   t43 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t44 = (v3217 ^ v3195)
   t45 = (v3224 * v3184)
   t46 = (v3231 ^ v3030)
   t47 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3256)
   t49 = (v2874 * v3257)
   t50 = (v3275 + v2811)
   t51 = (v3422 * v3407)
   t52 = zext<?>(v3430)
   t53 = zext<?>(v3433)
   t54 = zext<?>(v3472)
   t55 = (v3502 >> 0x19)
   t56 = concat(0x0, (((~(v3520) & ~(v3524)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v3552)
   t58 = zext<?>(v3555)
   t59 = zext<?>(v3579)
   t60 = zext<?>(v3588)
   t61 = (v3580 << 0x19)
   t62 = (v3473 | v3596)
   t63 = (v3424 >> 0x32)
   t64 = zext<?>(v3626)
   t65 = concat(0x0, ((v3647 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v3651)
   t67 = concat(0x0, (((~(v3668) & ~(v3672)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v3676)
   t69 = zext<?>(v3731)
   t70 = zext<?>(v3740)
   t71 = (v3749 & v3603)
   t72 = (v3741 << 0x32)
   t73 = (v3751 | v3758)
   t74 = (v3774 ^ v3772)
   t75 = (v3776 * v3772)
   t76 = (v3787 >> 0x3c)
   t77 = (v3796 >> 0x20)
   t78 = (v3798 >> (zext<64>(extract<7:0>(v3789)) & 0x3f))
   t79 = (v3805 ^ v3783)
   t80 = (v3812 * v3772)
   t81 = (v3825 ^ v3823)
   t82 = (v3827 * v3823)
   t83 = (v3838 >> 0x3c)
   t84 = (v3847 >> 0x20)
   t85 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t86 = (v3856 ^ v3834)
   t87 = (v3863 * v3823)
   t88 = (v3819 ^ v3870)
   t89 = (v3881 ^ v3874)
   t90 = (v3892 ^ v3890)
   t91 = (v3894 * v3890)
   t92 = (v3905 >> 0x3c)
   t93 = (v3914 >> 0x20)
   t94 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t95 = (v3923 ^ v3901)
   t96 = (v3930 * v3890)
   t97 = (v3937 ^ v3870)
   t98 = (v3959 ^ v3941)
   t99 = (v3961 | v3883)
  t100 = concat(0x0, ((v3980 == 1) ? 0x1 : 0x0))
  t101 = (v3997 ^ v3995)
  t102 = (v3999 * v3995)
  t103 = (v4010 >> 0x3c)
  t104 = (v4019 >> 0x20)
  t105 = (v4021 >> (zext<64>(extract<7:0>(v4012)) & 0x3f))
  t106 = (v4028 ^ v4006)
  t107 = (v4035 * v3995)
  t108 = (v4042 ^ v3870)
  t109 = (v4053 ^ v4046)
  t110 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v4077)
  t112 = (v4087 - v4095)
  t113 = (v4105 + v4097)
  t114 = (v3399 * v4078)
  t115 = (v4107 + v4115)
  t116 = (v4200 - v4095)
  t117 = (v4224 + v4216)
  t118 = (v4382 * v4119)
  t119 = (v4414 + v4422)
  t120 = (v4494 - v4333)
  t121 = (v4509 + v4501)
  t122 = (v2976 ^ v4918)
  t123 = (v4920 * v4918)
  t124 = (v4931 >> 0x3c)
  t125 = (v4940 >> 0x20)
  t126 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t127 = (v4949 ^ v4927)
  t128 = (v4974 * v4918)
  t129 = (v4981 ^ v3030)
  t130 = (v5017 + v5009)
  t131 = (v5019 * v3257)
  t132 = (v5180 - v5031)
  t133 = (v5497 - v5031)
  t134 = (v3765 ^ v5520)
  t135 = (v5522 * v5520)
  t136 = (v5533 >> 0x3c)
  t137 = (v5542 >> 0x20)
  t138 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t139 = (v5558 + v5512)
  t140 = (v5551 ^ v5529)
  t141 = (v5588 * v5520)
  t142 = (v5595 ^ v3870)
  t143 = (v5621 - v5031)
  t144 = (v5647 + v5639)
  t145 = (v5732 - v5682)
  t146 = (v6075 - v5031)
  t147 = (v6117 + v6109)
  t148 = (v5031 + v4242)
  t149 = (v6159 + v6151)
  t150 = concat(extract<63:8>(v6173), 0xca)
  t151 = (v6237 - v6239)
  t152 = (v6274 + v6239)
  t153 = (v6306 + v6288)
  t154 = (v6316 - v6308)
  t155 = -(v6308)
  t156 = (v6336 + v6308)
  t157 = (v6318 + v6359)
  t158 = (v6361 * v6363)
  t159 = (v6328 + v6359)
  t160 = (v6388 - v6365)
  t161 = (v6406 - v6365)
  t162 = (v6365 + v6346)
  t163 = (v6416 + v6359)
  t164 = (v6518 * v6520)
  t165 = (v6520 - v6526)
  t166 = (v6536 * v6528)
  t167 = (v6542 * v6544)
  t168 = (v6546 - v6538)
  t169 = (v6579 * v6526)
  t170 = (v6581 - v6562)
  t171 = (v6596 + v6572)
  t172 = (v6522 - v6562)
  t173 = (v6612 - v6526)
  t174 = (v6640 + v6632)
  t175 = (v6528 - v6562)
  t176 = (v6562 + v6526)
  t177 = (v6729 - v6727)
  t178 = (v6773 | v3975)
  t179 = concat(0x7fff001fee, ((v6780 == 0) ? 0x1 : 0x0))
  t180 = concat(0x7fff001fee, (((v6780 == 0) ? 0x1 : 0x0) | 0x1))
  t181 = zext<?>(v6842)
  t182 = (v6882 * v6884)
  t183 = (v6890 + v6886)
  t184 = (v6359 - v6892)
  t185 = (v6886 + v6338)
  t186 = (v7047 - v7045)
  t187 = (v7057 + v7049)
  t188 = (v6068 - v7045)
  t189 = (v7089 + v7081)
  t190 = (v7045 + v4242)
  t191 = (v7115 + v7107)
  t192 = (v7174 * v6884)
  t193 = -(v7182)
  t194 = (v7194 + v7186)
  t195 = (v7216 + v7208)
  t196 = (v7238 + v7230)
  t197 = (v7260 + v7252)
  t198 = (v7282 + v7274)
  t199 = (v7182 + v7158)
  t200 = (v7344 + v7336)
  t201 = (v7346 + v6173)
  t202 = (v7406 * v7540)
  t203 = (v7546 >> 0x20)
  t204 = (v7555 >> 0x3c)
  t205 = (v7548 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
  t206 = (v7564 ^ v7542)
  t207 = (v7571 * v7540)
  t208 = (v7578 ^ v7536)
  t209 = (0xb0 + v7538)
  t210 = (v7591 * v7582)
  t211 = (v7597 ^ v7536)
  t212 = (v7599 ^ v7593)
  t213 = (v7613 * v7582)
  t214 = (v7619 - v7615)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2247)
  t272 = extract<55:48>(v2247)
  t273 = extract<47:40>(v2247)
  t274 = extract<39:32>(v2247)
  t275 = extract<31:24>(v2247)
  t276 = extract<23:16>(v2247)
  t277 = extract<15:8>(v2247)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2796)
  t300 = extract<55:48>(v2796)
  t301 = extract<47:40>(v2796)
  t302 = extract<39:32>(v2796)
  t303 = extract<31:24>(v2796)
  t304 = extract<23:16>(v2796)
  t305 = extract<15:8>(v2796)
  t306 = (v2888 - 0x1)
  t307 = ((extract<31:0>(v2905) + 0xffffffff) + zext<?>(v2921))
  t308 = (v2927 - extract<31:0>(v2912))
  t309 = (v2945 - v2888)
  t310 = (v2936 + zext<?>(v2954))
  t311 = (v3235 - v3242)
  t312 = (extract<31:0>(v3254) & extract<31:0>(v3182))
  t313 = extract<63:56>(v3257)
  t314 = extract<55:48>(v3257)
  t315 = extract<47:40>(v3257)
  t316 = extract<39:32>(v3257)
  t317 = extract<31:24>(v3256)
  t318 = extract<23:16>(v3256)
  t319 = extract<15:8>(v3256)
  t320 = extract<63:56>(v3275)
  t321 = extract<55:48>(v3275)
  t322 = extract<47:40>(v3275)
  t323 = extract<39:32>(v3275)
  t324 = extract<31:24>(v3275)
  t325 = extract<23:16>(v3275)
  t326 = extract<15:8>(v3275)
  t327 = extract<63:56>(v3366)
  t328 = extract<55:48>(v3366)
  t329 = extract<47:40>(v3366)
  t330 = extract<39:32>(v3366)
  t331 = extract<31:24>(v3366)
  t332 = extract<23:16>(v3366)
  t333 = extract<15:8>(v3366)
  t334 = extract<63:56>(v3407)
  t335 = extract<55:48>(v3407)
  t336 = extract<47:40>(v3407)
  t337 = extract<39:32>(v3407)
  t338 = extract<31:24>(v3407)
  t339 = extract<23:16>(v3407)
  t340 = extract<15:8>(v3407)
  t341 = extract<31:0>(v3424)
  t342 = (v3430 - 0x400)
  t343 = (v3433 & 0x1ffffff)
  t344 = (0x1fffc00 - v3472)
  t345 = extract<31:0>(v3504)
  t346 = (v3552 - 0x300001)
  t347 = (v3555 + extract<31:0>(v3526))
  t348 = (0x1ffffff & v3579)
  t349 = (extract<31:0>(v3504) + extract<31:0>(v3526))
  t350 = (v3626 & 0x1ffffff)
  t351 = (extract<31:0>(v3649) & extract<31:0>(v3526))
  t352 = (0x1cfffff - v3588)
  t353 = (extract<31:0>(v3674) | v3651)
  t354 = (v3676 + extract<31:0>(v3619))
  t355 = (v3731 - 0x1)
  t356 = extract<63:56>(v3870)
  t357 = extract<55:48>(v3870)
  t358 = extract<47:40>(v3870)
  t359 = extract<39:32>(v3870)
  t360 = extract<31:24>(v3870)
  t361 = extract<23:16>(v3870)
  t362 = extract<15:8>(v3870)
  t363 = extract<63:56>(v3975)
  t364 = extract<55:48>(v3975)
  t365 = extract<47:40>(v3975)
  t366 = extract<39:32>(v3975)
  t367 = extract<31:24>(v3975)
  t368 = extract<23:16>(v3975)
  t369 = extract<15:8>(v3975)
  t370 = extract<63:56>(v4055)
  t371 = extract<55:48>(v4055)
  t372 = extract<47:40>(v4055)
  t373 = extract<39:32>(v4055)
  t374 = extract<31:24>(v4055)
  t375 = extract<23:16>(v4055)
  t376 = extract<15:8>(v4055)
  t377 = (extract<31:0>(v4075) & extract<31:0>(v3993))
  t378 = extract<63:56>(v4078)
  t379 = extract<55:48>(v4078)
  t380 = extract<47:40>(v4078)
  t381 = extract<39:32>(v4078)
  t382 = extract<31:24>(v4077)
  t383 = extract<23:16>(v4077)
  t384 = extract<15:8>(v4077)
  t385 = extract<63:56>(v4255)
  t386 = extract<55:48>(v4255)
  t387 = extract<47:40>(v4255)
  t388 = extract<39:32>(v4255)
  t389 = extract<31:24>(v4255)
  t390 = extract<23:16>(v4255)
  t391 = extract<15:8>(v4255)
  t392 = extract<63:56>(v4281)
  t393 = extract<55:48>(v4281)
  t394 = extract<47:40>(v4281)
  t395 = extract<39:32>(v4281)
  t396 = extract<31:24>(v4281)
  t397 = extract<23:16>(v4281)
  t398 = extract<15:8>(v4281)
  t399 = extract<63:56>(v4294)
  t400 = extract<55:48>(v4294)
  t401 = extract<47:40>(v4294)
  t402 = extract<39:32>(v4294)
  t403 = extract<31:24>(v4294)
  t404 = extract<23:16>(v4294)
  t405 = extract<15:8>(v4294)
  t406 = extract<63:56>(v4307)
  t407 = extract<55:48>(v4307)
  t408 = extract<47:40>(v4307)
  t409 = extract<39:32>(v4307)
  t410 = extract<31:24>(v4307)
  t411 = extract<23:16>(v4307)
  t412 = extract<15:8>(v4307)
  t413 = extract<63:56>(v4320)
  t414 = extract<55:48>(v4320)
  t415 = extract<47:40>(v4320)
  t416 = extract<39:32>(v4320)
  t417 = extract<31:24>(v4320)
  t418 = extract<23:16>(v4320)
  t419 = extract<15:8>(v4320)
  t420 = extract<63:56>(v4348)
  t421 = extract<55:48>(v4348)
  t422 = extract<47:40>(v4348)
  t423 = extract<39:32>(v4348)
  t424 = extract<31:24>(v4348)
  t425 = extract<23:16>(v4348)
  t426 = extract<15:8>(v4348)
  t427 = extract<63:56>(v4985)
  t428 = extract<55:48>(v4985)
  t429 = extract<47:40>(v4985)
  t430 = extract<39:32>(v4985)
  t431 = extract<31:24>(v4985)
  t432 = extract<23:16>(v4985)
  t433 = extract<15:8>(v4985)
  t434 = extract<63:56>(v4536)
  t435 = extract<55:48>(v4536)
  t436 = extract<47:40>(v4536)
  t437 = extract<39:32>(v4536)
  t438 = extract<31:24>(v4536)
  t439 = extract<23:16>(v4536)
  t440 = extract<15:8>(v4536)
  t441 = extract<63:56>(v5599)
  t442 = extract<55:48>(v5599)
  t443 = extract<47:40>(v5599)
  t444 = extract<39:32>(v5599)
  t445 = extract<31:24>(v5599)
  t446 = extract<23:16>(v5599)
  t447 = extract<15:8>(v5599)
  t448 = extract<63:56>(v6173)
  t449 = extract<55:48>(v6173)
  t450 = extract<47:40>(v6173)
  t451 = extract<39:32>(v6173)
  t452 = extract<31:24>(v6173)
  t453 = extract<23:16>(v6173)
  t454 = extract<15:8>(v6173)
  t455 = extract<63:56>(v6338)
  t456 = extract<55:48>(v6338)
  t457 = extract<47:40>(v6338)
  t458 = extract<39:32>(v6338)
  t459 = extract<31:24>(v6338)
  t460 = extract<23:16>(v6338)
  t461 = extract<15:8>(v6338)
  t462 = extract<63:56>(v6369)
  t463 = extract<55:48>(v6369)
  t464 = extract<47:40>(v6369)
  t465 = extract<39:32>(v6369)
  t466 = extract<31:24>(v6369)
  t467 = extract<23:16>(v6369)
  t468 = extract<15:8>(v6369)
  t469 = extract<63:56>(v6581)
  t470 = extract<55:48>(v6581)
  t471 = extract<47:40>(v6581)
  t472 = extract<39:32>(v6581)
  t473 = extract<31:24>(v6581)
  t474 = extract<23:16>(v6581)
  t475 = extract<15:8>(v6581)
  t476 = extract<63:56>(v6784)
  t477 = extract<55:48>(v6784)
  t478 = extract<47:40>(v6784)
  t479 = extract<39:32>(v6784)
  t480 = extract<31:24>(v6784)
  t481 = extract<23:16>(v6784)
  t482 = extract<15:8>(v6784)
  t483 = extract<63:56>(v6278)
  t484 = extract<55:48>(v6278)
  t485 = extract<47:40>(v6278)
  t486 = extract<39:32>(v6278)
  t487 = extract<31:24>(v6278)
  t488 = extract<23:16>(v6278)
  t489 = extract<15:8>(v6278)
  t490 = extract<63:56>(v6510)
  t491 = extract<55:48>(v6510)
  t492 = extract<47:40>(v6510)
  t493 = extract<39:32>(v6510)
  t494 = extract<31:24>(v6510)
  t495 = extract<23:16>(v6510)
  t496 = extract<15:8>(v6510)
  t497 = extract<63:56>(v6710)
  t498 = extract<55:48>(v6710)
  t499 = extract<47:40>(v6710)
  t500 = extract<39:32>(v6710)
  t501 = extract<31:24>(v6710)
  t502 = extract<23:16>(v6710)
  t503 = extract<15:8>(v6710)
  t504 = (((v6780 == 0) ? 0x1 : 0x0) | 0x1)
  t505 = zext<?>(v6841)
  t506 = extract<63:56>(v6863)
  t507 = extract<55:48>(v6863)
  t508 = extract<47:40>(v6863)
  t509 = extract<39:32>(v6863)
  t510 = extract<31:24>(v6863)
  t511 = extract<23:16>(v6863)
  t512 = extract<15:8>(v6863)
  t513 = extract<63:56>(v6938)
  t514 = extract<55:48>(v6938)
  t515 = extract<47:40>(v6938)
  t516 = extract<39:32>(v6938)
  t517 = extract<31:24>(v6938)
  t518 = extract<23:16>(v6938)
  t519 = extract<15:8>(v6938)
  t520 = extract<63:56>(v7026)
  t521 = extract<55:48>(v7026)
  t522 = extract<47:40>(v7026)
  t523 = extract<39:32>(v7026)
  t524 = extract<31:24>(v7026)
  t525 = extract<23:16>(v7026)
  t526 = extract<15:8>(v7026)
  t527 = extract<63:56>(v7131)
  t528 = extract<55:48>(v7131)
  t529 = extract<47:40>(v7131)
  t530 = extract<39:32>(v7131)
  t531 = extract<31:24>(v7131)
  t532 = extract<23:16>(v7131)
  t533 = extract<15:8>(v7131)
  t534 = extract<63:56>(v7412)
  t535 = extract<55:48>(v7412)
  t536 = extract<47:40>(v7412)
  t537 = extract<39:32>(v7412)
  t538 = extract<31:24>(v7412)
  t539 = extract<23:16>(v7412)
  t540 = extract<15:8>(v7412)
  t541 = extract<63:56>(v7416)
  t542 = extract<55:48>(v7416)
  t543 = extract<47:40>(v7416)
  t544 = extract<39:32>(v7416)
  t545 = extract<31:24>(v7416)
  t546 = extract<23:16>(v7416)
  t547 = extract<15:8>(v7416)
  t548 = extract<63:56>(v7432)
  t549 = extract<55:48>(v7432)
  t550 = extract<47:40>(v7432)
  t551 = extract<39:32>(v7432)
  t552 = extract<31:24>(v7432)
  t553 = extract<23:16>(v7432)
  t554 = extract<15:8>(v7432)
  t555 = extract<63:56>(v7390)
  t556 = extract<55:48>(v7390)
  t557 = extract<47:40>(v7390)
  t558 = extract<39:32>(v7390)
  t559 = extract<31:24>(v7390)
  t560 = extract<23:16>(v7390)
  t561 = extract<15:8>(v7390)
  t562 = extract<63:56>(v7424)
  t563 = extract<55:48>(v7424)
  t564 = extract<47:40>(v7424)
  t565 = extract<39:32>(v7424)
  t566 = extract<31:24>(v7424)
  t567 = extract<23:16>(v7424)
  t568 = extract<15:8>(v7424)
  t569 = extract<7:0>(v7615)
  t570 = (0x2 * extract<7:0>(v7615))
  t571 = (0x3 * extract<7:0>(v7615))
  t572 = (0x4 * extract<7:0>(v7615))
  t573 = (0x5 * extract<7:0>(v7615))
  t574 = (0x6 * extract<7:0>(v7615))
  t575 = (0x7 * extract<7:0>(v7615))
  t576 = (0x8 * extract<7:0>(v7615))
  t577 = (0x9 * extract<7:0>(v7615))
  t578 = (0xa * extract<7:0>(v7615))
  t579 = (0xb * extract<7:0>(v7615))
  t580 = (0xc * extract<7:0>(v7615))
  t581 = (0xd * extract<7:0>(v7615))
  t582 = (0xe * extract<7:0>(v7615))
  t583 = (0xf * extract<7:0>(v7615))
  t584 = (0x10 * extract<7:0>(v7615))
  t585 = (0x11 * extract<7:0>(v7615))
  t586 = (0x12 * extract<7:0>(v7615))
  t587 = (0x13 * extract<7:0>(v7615))
  t588 = (0x14 * extract<7:0>(v7615))
  t589 = (0x15 * extract<7:0>(v7615))
  t590 = (0x16 * extract<7:0>(v7615))
  t591 = (0x17 * extract<7:0>(v7615))
  t592 = (0x18 * extract<7:0>(v7615))
  t593 = (0x19 * extract<7:0>(v7615))
  t594 = (0x1a * extract<7:0>(v7615))
  t595 = (0x1b * extract<7:0>(v7615))
  t596 = (0x1c * extract<7:0>(v7615))
  t597 = (0x1d * extract<7:0>(v7615))
  t598 = (0x1e * extract<7:0>(v7615))
  t599 = (0x1f * extract<7:0>(v7615))
  t600 = (0x20 * extract<7:0>(v7615))
  t601 = (0x21 * extract<7:0>(v7615))
  t602 = (0x22 * extract<7:0>(v7615))
  t603 = (0x23 * extract<7:0>(v7615))
  t604 = (0x24 * extract<7:0>(v7615))
  t605 = (0x25 * extract<7:0>(v7615))
  t606 = (0x26 * extract<7:0>(v7615))
  t607 = (0x27 * extract<7:0>(v7615))
  t608 = (0x28 * extract<7:0>(v7615))
  t609 = (0x29 * extract<7:0>(v7615))
  t610 = (0x2a * extract<7:0>(v7615))
  t611 = (0x2b * extract<7:0>(v7615))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811293fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18063512f: mov rbp, rsp
    rbp = v2770;

    // 0x180635139: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18063513e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180635146: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180635152: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180635161: mov rdx, rax
    rdx = v2794;

    // 0x180635164: mov r8, rax
    r8 = v2794;

    // 0x18063518f: mov r11, rdx
    r11 = v2866;

    // 0x180635192: mov rax, rcx
    rax = v2792;

    // 0x180635195: neg rax
    rax = t1;

    // 0x1806351a2: and rax, rdx
    rax = t2;

    // 0x1806351a5: mov rsi, r9
    rsi = v2796;

    // 0x1806351a8: sub rsi, rcx
    rsi = t3;

    // 0x1806351ab: shr r9, 0x21
    r9 = t4;

    // 0x1806351af: shr rcx, 0x21
    rcx = t5;

    // 0x1806351b7: adc r9d, -1
    r9 = t6;

    // 0x1806351bb: sub r9d, ecx
    r9 = t7;

    // 0x1806351be: and rsi, rdx
    rsi = t8;

    // 0x1806351c4: adc r9d, 0
    r9 = t9;

    // 0x1806351c8: shl r9, 0x21
    r9 = t10;

    // 0x1806351cc: or r9, rsi
    r9 = t11;

    // 0x1806351d9: mov rdx, r9
    rdx = v2976;

    // 0x1806351dc: xor rdx, rax
    rdx = t12;

    // 0x1806351df: imul rdx, rax
    rdx = t13;

    // 0x1806351e3: mov rcx, rdx
    rcx = v2994;

    // 0x1806351e6: shr rcx, 0x3c
    rcx = t14;

    // 0x1806351ea: mov r13, rdx
    r13 = v2994;

    // 0x1806351ed: shr r13, 0x20
    r13 = t15;

    // 0x1806351f1: shr r13, cl
    r13 = t16;

    // 0x1806351f4: xor r13, rdx
    r13 = t17;

    // 0x1806351f7: imul r13, rax
    r13 = t18;

    // 0x180635205: mov rdx, r9
    rdx = v2976;

    // 0x180635208: xor rdx, rax
    rdx = t19;

    // 0x18063520b: imul rdx, rax
    rdx = t20;

    // 0x18063520f: mov rcx, rdx
    rcx = v3045;

    // 0x180635212: shr rcx, 0x3c
    rcx = t21;

    // 0x180635216: mov rsi, rdx
    rsi = v3045;

    // 0x180635219: shr rsi, 0x20
    rsi = t22;

    // 0x18063521d: shr rsi, cl
    rsi = t23;

    // 0x180635220: xor rsi, rdx
    rsi = t24;

    // 0x180635223: imul rsi, rax
    rsi = t25;

    // 0x180635227: xor rsi, r13
    rsi = t26;

    // 0x180635234: xor rdx, rsi
    rdx = t27;

    // 0x180635241: mov rsi, r9
    rsi = v2976;

    // 0x180635244: xor rsi, rax
    rsi = t28;

    // 0x180635247: imul rsi, rax
    rsi = t29;

    // 0x18063524b: mov rcx, rsi
    rcx = v3112;

    // 0x18063524e: shr rcx, 0x3c
    rcx = t30;

    // 0x180635252: mov rdi, rsi
    rdi = v3112;

    // 0x180635255: shr rdi, 0x20
    rdi = t31;

    // 0x180635259: shr rdi, cl
    rdi = t32;

    // 0x18063525c: xor rdi, rsi
    rdi = t33;

    // 0x18063525f: imul rdi, rax
    rdi = t34;

    // 0x180635263: xor rdi, r13
    rdi = t35;

    // 0x180635270: xor rcx, rdi
    rcx = t36;

    // 0x180635275: or rcx, rdx
    rcx = t37;

    // 0x180635278: sete al
    rax = t38;

    // 0x180635285: mov rsi, r9
    rsi = v2976;

    // 0x180635288: xor rsi, rdx
    rsi = t39;

    // 0x18063528b: imul rsi, rdx
    rsi = t40;

    // 0x18063528f: mov rcx, rsi
    rcx = v3195;

    // 0x180635292: shr rcx, 0x3c
    rcx = t41;

    // 0x180635296: mov rdi, rsi
    rdi = v3195;

    // 0x180635299: shr rdi, 0x20
    rdi = t42;

    // 0x18063529d: shr rdi, cl
    rdi = t43;

    // 0x1806352a0: xor rdi, rsi
    rdi = t44;

    // 0x1806352a3: imul rdi, rdx
    rdi = t45;

    // 0x1806352a7: xor rdi, r13
    rdi = t46;

    // 0x1806352bc: sete cl
    rcx = t47;

    // 0x1806352bf: and ecx, eax
    rcx = t48;

    // 0x1806352c5: imul r11, rcx
    r11 = t49;

    // 0x180635309: lea rax, [r11 + r10]
    rax = t50;

    // 0x180635314: mov rax, r10
    rax = v3379;

    // 0x180635327: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180635344: imul r8, rcx
    r8 = t51;

    // 0x180635350: mov edx, r8d
    rdx = t52;

    // 0x180635353: sub edx, eax
    rdx = t53;

    // 0x180635369: and edx, r12d
    rdx = t54;

    // 0x18063536c: mov r11, rax
    r11 = v3428;

    // 0x18063536f: mov rcx, rax
    rcx = v3428;

    // 0x18063537a: mov rsi, r8
    rsi = v3424;

    // 0x18063537d: shr rsi, 0x19
    rsi = t55;

    // 0x180635385: seta al
    rax = t56;

    // 0x180635392: mov edi, esi
    rdi = t57;

    // 0x180635394: sub edi, r11d
    rdi = t58;

    // 0x18063539d: add edi, eax
    rdi = t59;

    // 0x18063539f: and r12d, edi
    r12 = t60;

    // 0x1806353a2: shl rdi, 0x19
    rdi = t61;

    // 0x1806353a6: or rdx, rdi
    rdx = t62;

    // 0x1806353a9: mov rdi, rcx
    rdi = v3482;

    // 0x1806353b0: shr r8, 0x32
    r8 = t63;

    // 0x1806353b4: add esi, eax
    rsi = t64;

    // 0x1806353be: sete cl
    rcx = t65;

    // 0x1806353c1: and ecx, eax
    rcx = t66;

    // 0x1806353c8: seta al
    rax = t67;

    // 0x1806353cb: or eax, ecx
    rax = t68;

    // 0x1806353e1: add eax, r8d
    rax = t69;

    // 0x1806353e4: sub eax, esi
    rax = t70;

    // 0x1806353f0: and rbx, rdx
    rbx = t71;

    // 0x1806353f3: shl rax, 0x32
    rax = t72;

    // 0x1806353f7: or rbx, rax
    rbx = t73;

    // 0x180635404: mov rsi, rbx
    rsi = v3765;

    // 0x180635407: xor rsi, rdx
    rsi = t74;

    // 0x18063540a: imul rsi, rdx
    rsi = t75;

    // 0x18063540e: mov rcx, rsi
    rcx = v3783;

    // 0x180635411: shr rcx, 0x3c
    rcx = t76;

    // 0x180635415: mov rax, rsi
    rax = v3783;

    // 0x180635418: shr rax, 0x20
    rax = t77;

    // 0x18063541c: shr rax, cl
    rax = t78;

    // 0x18063541f: xor rax, rsi
    rax = t79;

    // 0x180635422: imul rax, rdx
    rax = t80;

    // 0x180635430: mov rdi, rbx
    rdi = v3765;

    // 0x180635433: xor rdi, rdx
    rdi = t81;

    // 0x180635436: imul rdi, rdx
    rdi = t82;

    // 0x18063543a: mov rcx, rdi
    rcx = v3834;

    // 0x18063543d: shr rcx, 0x3c
    rcx = t83;

    // 0x180635441: mov rsi, rdi
    rsi = v3834;

    // 0x180635444: shr rsi, 0x20
    rsi = t84;

    // 0x180635448: shr rsi, cl
    rsi = t85;

    // 0x18063544b: xor rsi, rdi
    rsi = t86;

    // 0x18063544e: imul rsi, rdx
    rsi = t87;

    // 0x180635452: xor rax, rsi
    rax = t88;

    // 0x18063545f: xor rdx, rax
    rdx = t89;

    // 0x18063546c: mov rdi, rbx
    rdi = v3765;

    // 0x18063546f: xor rdi, rax
    rdi = t90;

    // 0x180635472: imul rdi, rax
    rdi = t91;

    // 0x180635476: mov rcx, rdi
    rcx = v3901;

    // 0x180635479: shr rcx, 0x3c
    rcx = t92;

    // 0x18063547d: mov r8, rdi
    r8 = v3901;

    // 0x180635480: shr r8, 0x20
    r8 = t93;

    // 0x180635484: shr r8, cl
    r8 = t94;

    // 0x180635487: xor r8, rdi
    r8 = t95;

    // 0x18063548a: imul r8, rax
    r8 = t96;

    // 0x18063548e: xor r8, rsi
    r8 = t97;

    // 0x18063549f: xor rcx, r8
    rcx = t98;

    // 0x1806354a4: or rcx, rdx
    rcx = t99;

    // 0x1806354ae: sete al
    rax = t100;

    // 0x1806354bb: mov rdi, rbx
    rdi = v3765;

    // 0x1806354be: xor rdi, rdx
    rdi = t101;

    // 0x1806354c1: imul rdi, rdx
    rdi = t102;

    // 0x1806354c5: mov rcx, rdi
    rcx = v4006;

    // 0x1806354c8: shr rcx, 0x3c
    rcx = t103;

    // 0x1806354cc: mov r8, rdi
    r8 = v4006;

    // 0x1806354cf: shr r8, 0x20
    r8 = t104;

    // 0x1806354d3: shr r8, cl
    r8 = t105;

    // 0x1806354d6: xor r8, rdi
    r8 = t106;

    // 0x1806354d9: imul r8, rdx
    r8 = t107;

    // 0x1806354dd: xor r8, rsi
    r8 = t108;

    // 0x1806354ea: xor rcx, r8
    rcx = t109;

    // 0x1806354f9: sete cl
    rcx = t110;

    // 0x1806354fc: and ecx, eax
    rcx = t111;

    // 0x1806354fe: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2828;

    // 0x180635505: mov r12, qword ptr [rbp - 0x48]
    r12 = v3275;

    // 0x180635509: sub r14, r12
    r14 = t112;

    // 0x180635516: add rax, r14
    rax = t113;

    // 0x180635519: imul r15, rcx
    r15 = t114;

    // 0x18063551d: mov r11, rcx
    r11 = v4078;

    // 0x180635524: add rax, r15
    rax = t115;

    // 0x180635527: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3344;

    // 0x18063552f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3366;

    // 0x180635533: add r8, rax
    r8 = v4146;

    // 0x180635540: mov r14, qword ptr [rbp - 0x28]
    r14 = v2809;

    // 0x18063556d: sub rcx, r12
    rcx = t116;

    // 0x180635570: sub rcx, rax
    rcx = v4208;

    // 0x18063557d: add rax, rcx
    rax = t117;

    // 0x180635584: mov r15, rdx
    r15 = v4189;

    // 0x180635587: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x18063558e: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x180635595: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x1806355a0: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1806355ab: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1806355b6: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1806355c4: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x1806355d2: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x1806355e0: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x1806355e7: mov rdi, qword ptr [rdx + 0x170]
    rdi = v2411;

    // 0x1806355f2: mov rdx, qword ptr [rdx + 0x178]
    rdx = v2057;

    // 0x180635628: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x180635632: mov r10, rdi
    r10 = v4394;

    // 0x180635642: imul rdx, r11
    rdx = t118;

    // 0x180635646: add rdi, rdx
    rdi = t119;

    // 0x18063565d: add r12, rdi
    r12 = v4390;

    // 0x180635664: sub rax, rdi
    rax = v4443;

    // 0x180635681: sub rdx, rcx
    rdx = t120;

    // 0x18063568e: add r11, rdx
    r11 = t121;

    // 0x180635695: mov r14, r15
    r14 = v4238;

    // 0x18063569f: add r11, rcx
    r11 = v4333;

    // 0x1806356ac: mov rax, r8
    rax = v4361;

    // 0x1806356af: mov rdi, r8
    rdi = v4361;

    // 0x1806356b2: xor rdi, rdx
    rdi = v4544;

    // 0x1806356b9: mov rcx, rdi
    rcx = v4557;

    // 0x1806356c0: mov r10, rdi
    r10 = v4557;

    // 0x1806356d7: mov r15, rax
    r15 = v4546;

    // 0x1806356da: xor r15, r8
    r15 = v4593;

    // 0x1806356e1: mov rcx, r15
    rcx = v4604;

    // 0x1806356e8: mov rdi, r15
    rdi = v4604;

    // 0x18063570a: mov r15, rax
    r15 = v4546;

    // 0x18063570d: xor r15, rdx
    r15 = v4655;

    // 0x180635714: mov rcx, r15
    rcx = v4666;

    // 0x18063571b: mov r12, r15
    r12 = v4666;

    // 0x180635753: mov r15, rax
    r15 = v4546;

    // 0x18063575a: xor r15, rdi
    r15 = v4732;

    // 0x180635761: mov rcx, r15
    rcx = v4754;

    // 0x180635768: mov r12, r15
    r12 = v4754;

    // 0x1806357a5: mov rdi, rax
    rdi = v4546;

    // 0x1806357a8: xor rdi, rdx
    rdi = v4841;

    // 0x1806357af: mov rcx, rdi
    rcx = v4852;

    // 0x1806357b6: mov r12, rdi
    r12 = v4852;

    // 0x1806357e6: xor r9, rdx
    r9 = t122;

    // 0x1806357e9: imul r9, rdx
    r9 = t123;

    // 0x1806357ed: mov rcx, r9
    rcx = v4927;

    // 0x1806357f0: shr rcx, 0x3c
    rcx = t124;

    // 0x1806357f4: mov rdi, r9
    rdi = v4927;

    // 0x1806357f7: shr rdi, 0x20
    rdi = t125;

    // 0x1806357fb: shr rdi, cl
    rdi = t126;

    // 0x180635808: xor rdi, r9
    rdi = t127;

    // 0x18063580b: imul rdi, rdx
    rdi = t128;

    // 0x18063580f: xor rdi, r13
    rdi = t129;

    // 0x18063581d: mov rcx, rdi
    rcx = v4985;

    // 0x180635820: sub rcx, r8
    rcx = v5007;

    // 0x18063582d: add rdx, rcx
    rdx = t130;

    // 0x180635830: imul rdx, qword ptr [rbp - 0x78]
    rdx = t131;

    // 0x180635835: add rdx, r8
    rdx = v5027;

    // 0x180635842: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3428;

    // 0x180635846: mov r9, rsi
    r9 = v5041;

    // 0x180635850: mov rcx, r9
    rcx = v5052;

    // 0x180635857: mov r15, r9
    r15 = v5052;

    // 0x18063586b: mov r13, rsi
    r13 = v5041;

    // 0x180635875: mov rcx, r13
    rcx = v5092;

    // 0x18063587c: mov rdi, r13
    rdi = v5092;

    // 0x180635894: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x1806358a2: mov r14, qword ptr [rbp - 0x20]
    r14 = v3344;

    // 0x1806358b7: sub r8, rdx
    r8 = t132;

    // 0x1806358e6: mov r15, rsi
    r15 = v5041;

    // 0x1806358f0: mov rcx, r15
    rcx = v5241;

    // 0x1806358f7: mov r13, r15
    r13 = v5241;

    // 0x180635933: mov rax, rsi
    rax = v5041;

    // 0x18063593d: mov rcx, rax
    rcx = v5335;

    // 0x180635944: mov r13, rax
    r13 = v5335;

    // 0x18063594e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4455;

    // 0x180635952: mov r12, qword ptr [rbp - 0x60]
    r12 = v4810;

    // 0x180635986: mov r11, rax
    r11 = v5428;

    // 0x18063599e: mov rcx, rsi
    rcx = v5457;

    // 0x1806359a5: mov rax, rsi
    rax = v5457;

    // 0x1806359b9: sub rax, rdx
    rax = t133;

    // 0x1806359bc: sub rax, r8
    rax = v5504;

    // 0x1806359c9: xor rbx, rsi
    rbx = t134;

    // 0x1806359cc: imul rbx, rsi
    rbx = t135;

    // 0x1806359d0: mov rcx, rbx
    rcx = v5529;

    // 0x1806359d3: shr rcx, 0x3c
    rcx = t136;

    // 0x1806359d7: mov rdi, rbx
    rdi = v5529;

    // 0x1806359da: shr rdi, 0x20
    rdi = t137;

    // 0x1806359de: shr rdi, cl
    rdi = t138;

    // 0x1806359eb: add r13, rax
    r13 = t139;

    // 0x1806359ee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4078;

    // 0x1806359f9: xor rdi, rbx
    rdi = t140;

    // 0x1806359fc: imul rdi, rsi
    rdi = t141;

    // 0x180635a00: xor rdi, qword ptr [rbp - 0x10]
    rdi = t142;

    // 0x180635a0c: mov rax, rdi
    rax = v5599;

    // 0x180635a0f: sub rax, rdx
    rax = t143;

    // 0x180635a12: sub rax, r8
    rax = v5623;

    // 0x180635a15: sub rax, r13
    rax = v5631;

    // 0x180635a22: add rdi, rax
    rdi = t144;

    // 0x180635a31: add rax, rdx
    rax = v5031;

    // 0x180635a34: add rax, rdi
    rax = v5674;

    // 0x180635a41: mov r9, qword ptr [rbp - 0x40]
    r9 = v4335;

    // 0x180635a45: mov r15, r9
    r15 = v5692;

    // 0x180635a48: xor r15, rbx
    r15 = v5690;

    // 0x180635a4f: mov rcx, r15
    rcx = v5703;

    // 0x180635a56: mov r10, r15
    r10 = v5703;

    // 0x180635a6a: sub rsi, rax
    rsi = t145;

    // 0x180635a7e: mov r15, r9
    r15 = v5692;

    // 0x180635a81: xor r15, rbx
    r15 = v5753;

    // 0x180635a88: mov rcx, r15
    rcx = v5764;

    // 0x180635a8f: mov rax, r15
    rax = v5764;

    // 0x180635aad: mov r14, r9
    r14 = v5692;

    // 0x180635ab0: xor r14, rbx
    r14 = v5811;

    // 0x180635ab7: mov rcx, r14
    rcx = v5822;

    // 0x180635abe: mov r15, r14
    r15 = v5822;

    // 0x180635aec: mov r11, qword ptr [rbp - 0x90]
    r11 = v4238;

    // 0x180635af6: mov r12, qword ptr [rbp - 0x28]
    r12 = v2809;

    // 0x180635b19: mov r15, r9
    r15 = v5692;

    // 0x180635b1c: xor r15, rbx
    r15 = v5926;

    // 0x180635b23: mov rcx, r15
    rcx = v5937;

    // 0x180635b2a: mov r14, r15
    r14 = v5937;

    // 0x180635b5f: xor r9, r14
    r9 = v6010;

    // 0x180635b66: mov rcx, r9
    rcx = v6019;

    // 0x180635b6d: mov rbx, r9
    rbx = v6019;

    // 0x180635b74: shr rbx, cl
    rbx = v6034;

    // 0x180635b88: mov rax, rbx
    rax = v6068;

    // 0x180635b8b: sub rax, rdx
    rax = t146;

    // 0x180635b8e: sub rax, r8
    rax = v6077;

    // 0x180635b91: sub rax, r13
    rax = v6085;

    // 0x180635b94: sub rax, rdi
    rax = v6093;

    // 0x180635b97: sub rax, rsi
    rax = v6101;

    // 0x180635ba4: add rcx, rax
    rcx = t147;

    // 0x180635ba7: add rdx, qword ptr [rbp - 0x50]
    rdx = t148;

    // 0x180635bab: add rdx, qword ptr [rbp - 0x10]
    rdx = v6127;

    // 0x180635baf: add rdx, rdi
    rdx = v6135;

    // 0x180635bb2: add rdx, rsi
    rdx = v6143;

    // 0x180635bbf: add rax, rdx
    rax = t149;

    // 0x180635bc6: add rax, rcx
    rax = v6161;

    // 0x180635bd0: mov al, byte ptr [rbp - 1]
    rax = t150;

    // 0x180635bd5: mov r9, qword ptr [rbp - 0x58]
    r9 = v5570;

    // 0x180635bd9: or r9, qword ptr [rbp - 0x18]
    r9 = v5428;

    // 0x180635bed: mov rax, qword ptr [rbp - 0xc0]
    rax = v4255;

    // 0x180635bf4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4348;

    // 0x180635bfb: sub rax, rcx
    rax = t151;

    // 0x180635c09: imul r14, rax
    r14 = v6241;

    // 0x180635c0d: add r14, rcx
    r14 = t152;

    // 0x180635c21: mov rax, qword ptr [rbp - 0x70]
    rax = v2796;

    // 0x180635c25: add rax, rcx
    rax = t153;

    // 0x180635c28: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4281;

    // 0x180635c2f: sub rsi, rax
    rsi = t154;

    // 0x180635c32: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4546;

    // 0x180635c36: sub rdx, rax
    rdx = t155;

    // 0x180635c43: add rcx, rax
    rcx = t156;

    // 0x180635c46: mov r10, rcx
    r10 = v6338;

    // 0x180635c57: lea r8, [rsi + r13]
    r8 = t157;

    // 0x180635c5b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3257;

    // 0x180635c5f: imul r8, rcx
    r8 = t158;

    // 0x180635c63: add rdx, r13
    rdx = t159;

    // 0x180635c6a: mov rax, rdx
    rax = v6369;

    // 0x180635c6d: sub rax, r8
    rax = t160;

    // 0x180635c70: mov rdi, rax
    rdi = v6390;

    // 0x180635c73: mov r12, qword ptr [rbp - 0x48]
    r12 = v5162;

    // 0x180635c7b: mov rdx, rsi
    rdx = v6318;

    // 0x180635c7e: sub rdx, r8
    rdx = t161;

    // 0x180635c81: sub rdx, rdi
    rdx = v6408;

    // 0x180635c84: sub rax, rdi
    rax = v6390;

    // 0x180635c87: add r8, r10
    r8 = t162;

    // 0x180635c8a: add r8, rdi
    r8 = v6432;

    // 0x180635c8d: add rdx, r13
    rdx = t163;

    // 0x180635c90: mov rdi, r9
    rdi = v6205;

    // 0x180635c97: sub rax, rdi
    rax = v6424;

    // 0x180635c9a: sub rdx, rdi
    rdx = v6448;

    // 0x180635c9d: add r8, rdi
    r8 = v6440;

    // 0x180635ca5: sub rdx, rax
    rdx = v6470;

    // 0x180635ca8: add r8, rax
    r8 = v6478;

    // 0x180635caf: add r8, rdx
    r8 = v6498;

    // 0x180635cbc: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4294;

    // 0x180635cc3: imul r10, rdi
    r10 = t164;

    // 0x180635cc7: mov r15, qword ptr [rbp - 0x108]
    r15 = v3407;

    // 0x180635cce: sub rdi, r15
    rdi = t165;

    // 0x180635cd1: mov r11, rcx
    r11 = v6363;

    // 0x180635cd4: imul r11, rdi
    r11 = t166;

    // 0x180635cd8: mov rax, r15
    rax = v6526;

    // 0x180635ce5: imul rax, rcx
    rax = t167;

    // 0x180635ce9: sub rax, r11
    rax = t168;

    // 0x180635cf0: add rax, r11
    rax = v6538;

    // 0x180635d0b: imul r11, r15
    r11 = t169;

    // 0x180635d13: sub r11, rax
    r11 = t170;

    // 0x180635d16: add r11, rcx
    r11 = t171;

    // 0x180635d19: sub r10, rax
    r10 = t172;

    // 0x180635d1c: sub r10, r15
    r10 = t173;

    // 0x180635d23: sub r11, r10
    r11 = v6604;

    // 0x180635d30: add rcx, r11
    rcx = t174;

    // 0x180635d33: sub rdi, rax
    rdi = t175;

    // 0x180635d36: add rax, r15
    rax = t176;

    // 0x180635d39: add rax, r10
    rax = v6658;

    // 0x180635d3c: sub rdi, r10
    rdi = v6650;

    // 0x180635d3f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5900;

    // 0x180635d47: add rax, rcx
    rax = v6666;

    // 0x180635d4a: sub rdi, rcx
    rdi = v6674;

    // 0x180635d4d: mov r10, qword ptr [rbp - 0x40]
    r10 = v6050;

    // 0x180635d55: add rdi, rax
    rdi = v6688;

    // 0x180635d58: mov rax, qword ptr [rbp - 0x98]
    rax = v5399;

    // 0x180635d66: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4320;

    // 0x180635d6d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4307;

    // 0x180635d74: sub rdx, rsi
    rdx = t177;

    // 0x180635d77: or r10, r11
    r10 = v6682;

    // 0x180635d91: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4055;

    // 0x180635d98: or rcx, qword ptr [rbp - 0xf8]
    rcx = t178;

    // 0x180635d9f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180635da6: mov r12, qword ptr [rbp - 0x10]
    r12 = v6173;

    // 0x180635dbc: mov r14, rcx
    r14 = v6782;

    // 0x180635dbf: setne cl
    rcx = t179;

    // 0x180635dc2: or cl, r11b
    rcx = t180;

    // 0x180635dc5: movzx ecx, cl
    rcx = t181;

    // 0x180635dca: or rcx, r10
    rcx = v6739;

    // 0x180635dd1: add rcx, rsi
    rcx = v6727;

    // 0x180635ddb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6369;

    // 0x180635ddf: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3257;

    // 0x180635de3: imul rcx, rdi
    rcx = t182;

    // 0x180635de7: mov rax, qword ptr [rbp - 0x68]
    rax = v6288;

    // 0x180635deb: add rax, rcx
    rax = t183;

    // 0x180635dee: sub r13, rax
    r13 = t184;

    // 0x180635df1: mov r8, qword ptr [rbp - 0x48]
    r8 = v5162;

    // 0x180635df5: or r9, r8
    r9 = v6908;

    // 0x180635df8: mov rax, r9
    rax = v6910;

    // 0x180635dfb: or rax, r10
    rax = v6739;

    // 0x180635e02: add rcx, qword ptr [rbp - 0x70]
    rcx = t185;

    // 0x180635e06: add rcx, rax
    rcx = v6930;

    // 0x180635e1a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3428;

    // 0x180635e26: add rax, rcx
    rax = v6959;

    // 0x180635e42: add rax, r15
    rax = v6526;

    // 0x180635e45: mov rcx, rax
    rcx = v6998;

    // 0x180635e56: add rax, qword ptr [rbp - 0x28]
    rax = v6581;

    // 0x180635e5e: add rax, rcx
    rax = v7006;

    // 0x180635e68: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4985;

    // 0x180635e6f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5599;

    // 0x180635e73: sub rcx, rdx
    rcx = t186;

    // 0x180635e80: add rax, rcx
    rax = t187;

    // 0x180635e83: mov r9, qword ptr [rbp - 0x58]
    r9 = v5570;

    // 0x180635e8b: sub rbx, rdx
    rbx = t188;

    // 0x180635e8e: sub rbx, rax
    rbx = v7073;

    // 0x180635e9b: add rcx, rbx
    rcx = t189;

    // 0x180635e9e: add rdx, qword ptr [rbp - 0x50]
    rdx = t190;

    // 0x180635ea2: add rdx, rax
    rdx = v7099;

    // 0x180635eaf: add rax, rdx
    rax = t191;

    // 0x180635eb2: mov r11, qword ptr [rbp - 0x40]
    r11 = v6050;

    // 0x180635eba: add rax, rcx
    rax = v7117;

    // 0x180635ece: mov rax, qword ptr [rbp - 0xd0]
    rax = v4956;

    // 0x180635ed9: add rdx, qword ptr [rbp - 0x100]
    rdx = v4268;

    // 0x180635ef8: add rax, rsi
    rax = v7172;

    // 0x180635efb: imul rax, rdi
    rax = t192;

    // 0x180635eff: sub rsi, rax
    rsi = t193;

    // 0x180635f0c: add rcx, rsi
    rcx = t194;

    // 0x180635f13: sub rsi, rcx
    rsi = v7186;

    // 0x180635f20: add rdi, rsi
    rdi = t195;

    // 0x180635f28: sub rsi, rdi
    rsi = v7208;

    // 0x180635f35: add r8, rsi
    r8 = t196;

    // 0x180635f3c: sub rsi, r8
    rsi = v7230;

    // 0x180635f49: add r9, rsi
    r9 = t197;

    // 0x180635f51: sub rsi, r9
    rsi = v7252;

    // 0x180635f5e: add r10, rsi
    r10 = t198;

    // 0x180635f65: add rax, rdx
    rax = t199;

    // 0x180635f68: add rax, rcx
    rax = v7296;

    // 0x180635f6b: add rax, rdi
    rax = v7304;

    // 0x180635f6e: add rax, r8
    rax = v7312;

    // 0x180635f71: add rax, r9
    rax = v7320;

    // 0x180635f74: add rax, r10
    rax = v7328;

    // 0x180635f81: add rcx, rax
    rcx = t200;

    // 0x180635f84: add rcx, qword ptr [rbp - 0x10]
    rcx = t201;

    // 0x180635f88: mov r12, r14
    r12 = v6830;

    // 0x180635f92: pop rbp
    rbp = v2057;

    // 0x1803a1eb0: mov rsp, r12
    rsp = v7362;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6278;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6510;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6710;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6863;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6938;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6969;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7026;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001895f: mov rdi, rdx
    rdi = v7406;

    // 0x180018962: mov rsi, rcx
    rsi = v7404;

    // 0x18001896f: imul rdx, rax
    rdx = t202;

    // 0x180018973: mov r14, rdx
    r14 = v7542;

    // 0x180018976: shr r14, 0x20
    r14 = t203;

    // 0x18001897a: mov rcx, rdx
    rcx = v7542;

    // 0x18001897d: shr rcx, 0x3c
    rcx = t204;

    // 0x180018981: shr r14, cl
    r14 = t205;

    // 0x180018984: xor r14, rdx
    r14 = t206;

    // 0x180018987: imul r14, rax
    r14 = t207;

    // 0x18001898b: xor r14, rdi
    r14 = t208;

    // 0x18001898e: lea rcx, [rsi + 0xb0]
    rcx = t209;

    // 0x18001899f: imul rax, r14
    rax = t210;

    // 0x1800189ad: xor rdx, rdi
    rdx = t211;

    // 0x1800189b0: xor rdx, rax
    rdx = t212;

    // 0x1800189bd: imul rax, r14
    rax = t213;

    // 0x1800189c8: sub r8, rax
    r8 = t214;

    // 0x1800189cb: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee7f = t222;
    *(uint8_t*)0x7fff001fee7e = t223;
    *(uint8_t*)0x7fff001fee7d = t224;
    *(uint8_t*)0x7fff001fee7c = t225;
    *(uint8_t*)0x7fff001fee7b = t226;
    *(uint8_t*)0x7fff001fee7a = t227;
    *(uint8_t*)0x7fff001fee79 = t228;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t243;
    *(uint8_t*)0x7fff001feec6 = t244;
    *(uint8_t*)0x7fff001feec5 = t245;
    *(uint8_t*)0x7fff001feec4 = t246;
    *(uint8_t*)0x7fff001feec3 = t247;
    *(uint8_t*)0x7fff001feec2 = t248;
    *(uint8_t*)0x7fff001feec1 = t249;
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
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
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
    *(uint8_t*)0x7fff001feeff = t257;
    *(uint8_t*)0x7fff001feefe = t258;
    *(uint8_t*)0x7fff001feefd = t259;
    *(uint8_t*)0x7fff001feefc = t260;
    *(uint8_t*)0x7fff001feefb = t261;
    *(uint8_t*)0x7fff001feefa = t262;
    *(uint8_t*)0x7fff001feef9 = t263;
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
    *(uint8_t*)0x7fff001fef0f = t264;
    *(uint8_t*)0x7fff001fef0e = t265;
    *(uint8_t*)0x7fff001fef0d = t266;
    *(uint8_t*)0x7fff001fef0c = t267;
    *(uint8_t*)0x7fff001fef0b = t268;
    *(uint8_t*)0x7fff001fef0a = t269;
    *(uint8_t*)0x7fff001fef09 = t270;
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
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef7f = t285;
    *(uint8_t*)0x7fff001fef7e = t286;
    *(uint8_t*)0x7fff001fef7d = t287;
    *(uint8_t*)0x7fff001fef7c = t288;
    *(uint8_t*)0x7fff001fef7b = t289;
    *(uint8_t*)0x7fff001fef7a = t290;
    *(uint8_t*)0x7fff001fef79 = t291;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t292;
    *(uint8_t*)0x7fff001fefbe = t293;
    *(uint8_t*)0x7fff001fefbd = t294;
    *(uint8_t*)0x7fff001fefbc = t295;
    *(uint8_t*)0x7fff001fefbb = t296;
    *(uint8_t*)0x7fff001fefba = t297;
    *(uint8_t*)0x7fff001fefb9 = t298;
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

    // 0x1803a1edc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18112940e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18112941f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18063512e: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18063514e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t299;
    *(uint8_t*)0x7fff001fedc6 = t300;
    *(uint8_t*)0x7fff001fedc5 = t301;
    *(uint8_t*)0x7fff001fedc4 = t302;
    *(uint8_t*)0x7fff001fedc3 = t303;
    *(uint8_t*)0x7fff001fedc2 = t304;
    *(uint8_t*)0x7fff001fedc1 = t305;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x180635167: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x18063516e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2828;

    // 0x1806351b3: cmp rax, 1
    *(bytes<0>*)<sym> = t306;

    // 0x1806351b7: adc r9d, -1
    *(bytes<0>*)<sym> = t307;

    // 0x1806351bb: sub r9d, ecx
    *(bytes<0>*)<sym> = t308;

    // 0x1806351c1: cmp rsi, rax
    *(bytes<0>*)<sym> = t309;

    // 0x1806351c4: adc r9d, 0
    *(bytes<0>*)<sym> = t310;

    // 0x1806352b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x1806352bf: and ecx, eax
    *(bytes<0>*)<sym> = t312;

    // 0x1806352c1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t313;
    *(uint8_t*)0x7fff001fedbe = t314;
    *(uint8_t*)0x7fff001fedbd = t315;
    *(uint8_t*)0x7fff001fedbc = t316;
    *(uint8_t*)0x7fff001fedbb = t317;
    *(uint8_t*)0x7fff001fedba = t318;
    *(uint8_t*)0x7fff001fedb9 = t319;
    *(uint64_t*)0x7fff001fedb8 = v3257;

    // 0x1806352c9: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t320;
    *(uint8_t*)0x7fff001fedee = t321;
    *(uint8_t*)0x7fff001feded = t322;
    *(uint8_t*)0x7fff001fedec = t323;
    *(uint8_t*)0x7fff001fedeb = t324;
    *(uint8_t*)0x7fff001fedea = t325;
    *(uint8_t*)0x7fff001fede9 = t326;
    *(uint64_t*)0x7fff001fede8 = v3275;

    // 0x1806352d9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x1806352dd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd072f1923fbf3941;

    // 0x1806352e3: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x1806352f2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd072f1923fbf3942;

    // 0x1806352f8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3344;

    // 0x18063530d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t327;
    *(uint8_t*)0x7fff001fede6 = t328;
    *(uint8_t*)0x7fff001fede5 = t329;
    *(uint8_t*)0x7fff001fede4 = t330;
    *(uint8_t*)0x7fff001fede3 = t331;
    *(uint8_t*)0x7fff001fede2 = t332;
    *(uint8_t*)0x7fff001fede1 = t333;
    *(uint64_t*)0x7fff001fede0 = v3366;

    // 0x18063532f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t334;
    *(uint8_t*)0x7fff001fed2e = t335;
    *(uint8_t*)0x7fff001fed2d = t336;
    *(uint8_t*)0x7fff001fed2c = t337;
    *(uint8_t*)0x7fff001fed2b = t338;
    *(uint8_t*)0x7fff001fed2a = t339;
    *(uint8_t*)0x7fff001fed29 = t340;
    *(uint64_t*)0x7fff001fed28 = v3407;

    // 0x180635350: mov edx, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x180635353: sub edx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x180635359: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180635369: and edx, r12d
    *(bytes<0>*)<sym> = t343;

    // 0x180635372: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3428;

    // 0x180635383: cmp edi, edx
    *(bytes<0>*)<sym> = t344;

    // 0x18063538a: test edi, edi
    *(bytes<0>*)<sym> = 0x1fffc00;

    // 0x180635392: mov edi, esi
    *(bytes<0>*)<sym> = t345;

    // 0x180635394: sub edi, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x18063539d: add edi, eax
    *(bytes<0>*)<sym> = t347;

    // 0x18063539f: and r12d, edi
    *(bytes<0>*)<sym> = t348;

    // 0x1806353b4: add esi, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1806353b8: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t350;

    // 0x1806353c1: and ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x1806353c5: cmp r11d, r12d
    *(bytes<0>*)<sym> = t352;

    // 0x1806353cb: or eax, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x1806353d1: test r11d, r11d
    *(bytes<0>*)<sym> = 0x1cfffff;

    // 0x1806353e1: add eax, r8d
    *(bytes<0>*)<sym> = t354;

    // 0x1806353e4: sub eax, esi
    *(bytes<0>*)<sym> = t355;

    // 0x180635491: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v3870;

    // 0x1806354a7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t363;
    *(uint8_t*)0x7fff001fed3e = t364;
    *(uint8_t*)0x7fff001fed3d = t365;
    *(uint8_t*)0x7fff001fed3c = t366;
    *(uint8_t*)0x7fff001fed3b = t367;
    *(uint8_t*)0x7fff001fed3a = t368;
    *(uint8_t*)0x7fff001fed39 = t369;
    *(uint64_t*)0x7fff001fed38 = v3975;

    // 0x1806354ed: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t370;
    *(uint8_t*)0x7fff001fed46 = t371;
    *(uint8_t*)0x7fff001fed45 = t372;
    *(uint8_t*)0x7fff001fed44 = t373;
    *(uint8_t*)0x7fff001fed43 = t374;
    *(uint8_t*)0x7fff001fed42 = t375;
    *(uint8_t*)0x7fff001fed41 = t376;
    *(uint64_t*)0x7fff001fed40 = v4055;

    // 0x1806354fc: and ecx, eax
    *(bytes<0>*)<sym> = t377;

    // 0x180635520: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v4078;

    // 0x180635544: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ece384400986917;

    // 0x180635557: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ece384400986918;

    // 0x180635591: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x11;
    *(uint8_t*)0x7fff001fede6 = 0x23;
    *(uint8_t*)0x7fff001fede5 = 0xfc;
    *(uint8_t*)0x7fff001fede4 = 0x67;
    *(uint8_t*)0x7fff001fede3 = 0x10;
    *(uint8_t*)0x7fff001fede2 = 0xb2;
    *(uint8_t*)0x7fff001fede1 = 0xc;
    *(uint64_t*)0x7fff001fede0 = v4242;

    // 0x180635599: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t385;
    *(uint8_t*)0x7fff001fed76 = t386;
    *(uint8_t*)0x7fff001fed75 = t387;
    *(uint8_t*)0x7fff001fed74 = t388;
    *(uint8_t*)0x7fff001fed73 = t389;
    *(uint8_t*)0x7fff001fed72 = t390;
    *(uint8_t*)0x7fff001fed71 = t391;
    *(uint64_t*)0x7fff001fed70 = v4255;

    // 0x1806355a4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v4268;

    // 0x1806355af: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v4281;

    // 0x1806355bd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
    *(uint64_t*)0x7fff001fed58 = v4294;

    // 0x1806355cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t406;
    *(uint8_t*)0x7fff001fed4e = t407;
    *(uint8_t*)0x7fff001fed4d = t408;
    *(uint8_t*)0x7fff001fed4c = t409;
    *(uint8_t*)0x7fff001fed4b = t410;
    *(uint8_t*)0x7fff001fed4a = t411;
    *(uint8_t*)0x7fff001fed49 = t412;
    *(uint64_t*)0x7fff001fed48 = v4307;

    // 0x1806355d9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t413;
    *(uint8_t*)0x7fff001fed56 = t414;
    *(uint8_t*)0x7fff001fed55 = t415;
    *(uint8_t*)0x7fff001fed54 = t416;
    *(uint8_t*)0x7fff001fed53 = t417;
    *(uint8_t*)0x7fff001fed52 = t418;
    *(uint8_t*)0x7fff001fed51 = t419;
    *(uint64_t*)0x7fff001fed50 = v4320;

    // 0x1806355ee: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4335;

    // 0x1806355f9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t420;
    *(uint8_t*)0x7fff001fed7e = t421;
    *(uint8_t*)0x7fff001fed7d = t422;
    *(uint8_t*)0x7fff001fed7c = t423;
    *(uint8_t*)0x7fff001fed7b = t424;
    *(uint8_t*)0x7fff001fed7a = t425;
    *(uint8_t*)0x7fff001fed79 = t426;
    *(uint64_t*)0x7fff001fed78 = v4348;

    // 0x180635660: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4455;

    // 0x180635698: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4238;

    // 0x180635756: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4546;

    // 0x18063578d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4810;

    // 0x1806357d6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7b3a8ffa9a460711;

    // 0x180635801: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4956;

    // 0x180635812: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t427;
    *(uint8_t*)0x7fff001fed6e = t428;
    *(uint8_t*)0x7fff001fed6d = t429;
    *(uint8_t*)0x7fff001fed6c = t430;
    *(uint8_t*)0x7fff001fed6b = t431;
    *(uint8_t*)0x7fff001fed6a = t432;
    *(uint8_t*)0x7fff001fed69 = t433;
    *(uint64_t*)0x7fff001fed68 = v4985;

    // 0x18063589d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xca;

    // 0x1806358a9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5162;

    // 0x1806358d1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd2;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0xa4;
    *(uint8_t*)0x7fff001fed8c = 0x6c;
    *(uint8_t*)0x7fff001fed8b = 0x27;
    *(uint8_t*)0x7fff001fed8a = 0xf5;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v5210;

    // 0x18063591e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0x5d;
    *(uint8_t*)0x7fff001fed95 = 0x69;
    *(uint8_t*)0x7fff001fed94 = 0x97;
    *(uint8_t*)0x7fff001fed93 = 0x28;
    *(uint8_t*)0x7fff001fed92 = 0xb1;
    *(uint8_t*)0x7fff001fed91 = 0x2e;
    *(uint64_t*)0x7fff001fed90 = v5304;

    // 0x180635956: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x7fff001fed1f = t434;
    *(uint8_t*)0x7fff001fed1e = t435;
    *(uint8_t*)0x7fff001fed1d = t436;
    *(uint8_t*)0x7fff001fed1c = t437;
    *(uint8_t*)0x7fff001fed1b = t438;
    *(uint8_t*)0x7fff001fed1a = t439;
    *(uint8_t*)0x7fff001fed19 = t440;
    *(uint64_t*)0x7fff001fed18 = v4536;

    // 0x180635971: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc9;
    *(uint8_t*)0x7fff001fed9e = 0x6d;
    *(uint8_t*)0x7fff001fed9d = 0x72;
    *(uint8_t*)0x7fff001fed9c = 0x34;
    *(uint8_t*)0x7fff001fed9b = 0x60;
    *(uint8_t*)0x7fff001fed9a = 0x48;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v5399;

    // 0x180635989: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5428;

    // 0x1806359f5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5570;

    // 0x180635a04: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t441;
    *(uint8_t*)0x7fff001fedd6 = t442;
    *(uint8_t*)0x7fff001fedd5 = t443;
    *(uint8_t*)0x7fff001fedd4 = t444;
    *(uint8_t*)0x7fff001fedd3 = t445;
    *(uint8_t*)0x7fff001fedd2 = t446;
    *(uint8_t*)0x7fff001fedd1 = t447;
    *(uint64_t*)0x7fff001fedd0 = v5599;

    // 0x180635a2d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5661;

    // 0x180635b00: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5900;

    // 0x180635b4e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x88fcc9f26dc026ab;

    // 0x180635bc9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v6173;

    // 0x180635c05: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6050;

    // 0x180635c1d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x7c;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0xd4;
    *(uint8_t*)0x7fff001fedcc = 0x99;
    *(uint8_t*)0x7fff001fedcb = 0x1f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0x96;
    *(uint64_t*)0x7fff001fedc8 = v6288;

    // 0x180635c49: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t455;
    *(uint8_t*)0x7fff001fedc6 = t456;
    *(uint8_t*)0x7fff001fedc5 = t457;
    *(uint8_t*)0x7fff001fedc4 = t458;
    *(uint8_t*)0x7fff001fedc3 = t459;
    *(uint8_t*)0x7fff001fedc2 = t460;
    *(uint8_t*)0x7fff001fedc1 = t461;
    *(uint64_t*)0x7fff001fedc0 = v6338;

    // 0x180635c66: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t462;
    *(uint8_t*)0x7fff001fee06 = t463;
    *(uint8_t*)0x7fff001fee05 = t464;
    *(uint8_t*)0x7fff001fee04 = t465;
    *(uint8_t*)0x7fff001fee03 = t466;
    *(uint8_t*)0x7fff001fee02 = t467;
    *(uint8_t*)0x7fff001fee01 = t468;
    *(uint64_t*)0x7fff001fee00 = v6369;

    // 0x180635d0f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t469;
    *(uint8_t*)0x7fff001fee0e = t470;
    *(uint8_t*)0x7fff001fee0d = t471;
    *(uint8_t*)0x7fff001fee0c = t472;
    *(uint8_t*)0x7fff001fee0b = t473;
    *(uint8_t*)0x7fff001fee0a = t474;
    *(uint8_t*)0x7fff001fee09 = t475;
    *(uint64_t*)0x7fff001fee08 = v6581;

    // 0x180635daa: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v6784;

    // 0x180635dad: mov qword ptr [rcx + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t483;
    *(uint8_t*)0x7fff001fee7e = t484;
    *(uint8_t*)0x7fff001fee7d = t485;
    *(uint8_t*)0x7fff001fee7c = t486;
    *(uint8_t*)0x7fff001fee7b = t487;
    *(uint8_t*)0x7fff001fee7a = t488;
    *(uint8_t*)0x7fff001fee79 = t489;
    *(uint64_t*)0x7fff001fee78 = v6278;

    // 0x180635db1: mov qword ptr [rcx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t490;
    *(uint8_t*)0x7fff001feebe = t491;
    *(uint8_t*)0x7fff001feebd = t492;
    *(uint8_t*)0x7fff001feebc = t493;
    *(uint8_t*)0x7fff001feebb = t494;
    *(uint8_t*)0x7fff001feeba = t495;
    *(uint8_t*)0x7fff001feeb9 = t496;
    *(uint64_t*)0x7fff001feeb8 = v6510;

    // 0x180635db5: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t497;
    *(uint8_t*)0x7fff001feec6 = t498;
    *(uint8_t*)0x7fff001feec5 = t499;
    *(uint8_t*)0x7fff001feec4 = t500;
    *(uint8_t*)0x7fff001feec3 = t501;
    *(uint8_t*)0x7fff001feec2 = t502;
    *(uint8_t*)0x7fff001feec1 = t503;
    *(uint64_t*)0x7fff001feec0 = v6710;

    // 0x180635dc5: movzx ecx, cl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x180635dd4: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t506;
    *(uint8_t*)0x7fff001fef0e = t507;
    *(uint8_t*)0x7fff001fef0d = t508;
    *(uint8_t*)0x7fff001fef0c = t509;
    *(uint8_t*)0x7fff001fef0b = t510;
    *(uint8_t*)0x7fff001fef0a = t511;
    *(uint8_t*)0x7fff001fef09 = t512;
    *(uint64_t*)0x7fff001fef08 = v6863;

    // 0x180635e09: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v6938;

    // 0x180635e29: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6969;

    // 0x180635e61: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v7026;

    // 0x180635ebd: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v7131;

    // 0x1803a1eb3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803a1eb8;

    // 0x1803a1ec0: call 0x180018954
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x1803a1ec5;

    // 0x180018954: push r15
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v7412;

    // 0x180018956: push r14
    *(uint8_t*)0x7fff001fefef = t541;
    *(uint8_t*)0x7fff001fefee = t542;
    *(uint8_t*)0x7fff001fefed = t543;
    *(uint8_t*)0x7fff001fefec = t544;
    *(uint8_t*)0x7fff001fefeb = t545;
    *(uint8_t*)0x7fff001fefea = t546;
    *(uint8_t*)0x7fff001fefe9 = t547;
    *(uint64_t*)0x7fff001fefe8 = v7416;

    // 0x180018958: push rsi
    *(uint8_t*)0x7fff001fefe7 = t548;
    *(uint8_t*)0x7fff001fefe6 = t549;
    *(uint8_t*)0x7fff001fefe5 = t550;
    *(uint8_t*)0x7fff001fefe4 = t551;
    *(uint8_t*)0x7fff001fefe3 = t552;
    *(uint8_t*)0x7fff001fefe2 = t553;
    *(uint8_t*)0x7fff001fefe1 = t554;
    *(uint64_t*)0x7fff001fefe0 = v7432;

    // 0x180018959: push rdi
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v7390;

    // 0x18001895a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t562;
    *(uint8_t*)0x7fff001fefd6 = t563;
    *(uint8_t*)0x7fff001fefd5 = t564;
    *(uint8_t*)0x7fff001fefd4 = t565;
    *(uint8_t*)0x7fff001fefd3 = t566;
    *(uint8_t*)0x7fff001fefd2 = t567;
    *(uint8_t*)0x7fff001fefd1 = t568;
    *(uint64_t*)0x7fff001fefd0 = v7424;

    // 0x1800189cb: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x89;
    *(uint64_t*)0x7fff001fefa8 = 0x1800189ce;

    // 0x56288e07fc889273: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x56288e07fc889275: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x56288e07fc889277: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x56288e07fc889279: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x56288e07fc88927b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x56288e07fc88927d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x56288e07fc88927f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x56288e07fc889281: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x56288e07fc889283: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x56288e07fc889285: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x56288e07fc889287: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x56288e07fc889289: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x56288e07fc88928b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x56288e07fc88928d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x56288e07fc88928f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x56288e07fc889291: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x56288e07fc889293: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x56288e07fc889295: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x56288e07fc889297: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x56288e07fc889299: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x56288e07fc88929b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x56288e07fc88929d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x56288e07fc88929f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x56288e07fc8892a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x56288e07fc8892a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x56288e07fc8892a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x56288e07fc8892a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x56288e07fc8892a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x56288e07fc8892ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x56288e07fc8892ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x56288e07fc8892af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x56288e07fc8892b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x56288e07fc8892b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x56288e07fc8892b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x56288e07fc8892b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x56288e07fc8892b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x56288e07fc8892bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x56288e07fc8892bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x56288e07fc8892bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x56288e07fc8892c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x56288e07fc8892c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x56288e07fc8892c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x56288e07fc8892c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;
```
