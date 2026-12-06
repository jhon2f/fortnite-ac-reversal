# Devirtualized pseudocode — chain bdll_1803b8b03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8b03` |
| seed | `0x642ecf37cf72a426` |
| insns_emulated | `1674` |
| expected_insns | `1536` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1509 |
| raw mem_writes | 1591 |
| stmts after lifting | 3100 |
| constant-only writes before fold | 1499 |
| constant-only writes after fold  | 1499 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 964 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2805 + v2822)
    t2 = (v2826 >> 0x24)
    t3 = (v2835 & v2824)
    t4 = zext<?>(v2852)
    t5 = (v2853 << 0x24)
    t6 = (v2861 | v2837)
    t7 = (v2919 - v2868)
    t8 = (v2997 - v2868)
    t9 = (v2807 - v2995)
   t10 = (v3139 - v2995)
   t11 = (v3187 ^ v3185)
   t12 = (v3191 * v3185)
   t13 = (v3202 >> 0x3c)
   t14 = (v3211 >> 0x20)
   t15 = (v3213 >> (zext<64>(extract<7:0>(v3204)) & 0x3f))
   t16 = (v3220 ^ v3198)
   t17 = (v3243 * v3185)
   t18 = (v3256 ^ v3254)
   t19 = (v3258 * v3254)
   t20 = (v3269 >> 0x3c)
   t21 = (v3278 >> 0x20)
   t22 = (v3280 >> (zext<64>(extract<7:0>(v3271)) & 0x3f))
   t23 = (v3287 ^ v3265)
   t24 = (v3294 * v3254)
   t25 = (v3301 ^ v3250)
   t26 = (v3314 ^ v3312)
   t27 = (v3318 * v3312)
   t28 = (v3329 >> 0x3c)
   t29 = (v3338 >> 0x20)
   t30 = (v3340 >> (zext<64>(extract<7:0>(v3331)) & 0x3f))
   t31 = (v3354 + v3305)
   t32 = (v3347 ^ v3325)
   t33 = (v3364 * v3312)
   t34 = (v3371 ^ v3250)
   t35 = (v3384 ^ v3382)
   t36 = (v3399 * v3382)
   t37 = (v3410 >> 0x3c)
   t38 = (v3419 >> 0x20)
   t39 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t40 = (v3435 ^ v3375)
   t41 = (v3428 ^ v3406)
   t42 = (v3444 * v3382)
   t43 = (v3451 ^ v3250)
   t44 = (v3462 ^ v3455)
   t45 = (v3464 | v3437)
   t46 = concat(0x0, ((v3487 == 1) ? 0x1 : 0x0))
   t47 = (v3504 ^ v3502)
   t48 = (v3506 * v3502)
   t49 = (v3517 >> 0x3c)
   t50 = (v3526 >> 0x20)
   t51 = (v3528 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t52 = (v3535 ^ v3513)
   t53 = (v3542 * v3502)
   t54 = (v3549 ^ v3250)
   t55 = (v3560 ^ v3553)
   t56 = concat(0x0, ((v3567 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v3584)
   t58 = (v3611 ^ v3609)
   t59 = (v3613 * v3609)
   t60 = (v3624 >> 0x3c)
   t61 = (v3633 >> 0x20)
   t62 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t63 = (v3651 ^ v3649)
   t64 = (v3653 * v3649)
   t65 = (v3664 >> 0x3c)
   t66 = (v3673 >> 0x20)
   t67 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
   t68 = (v3642 ^ v3620)
   t69 = (v3689 * v3609)
   t70 = (v3682 ^ v3660)
   t71 = (v3700 * v3649)
   t72 = (v3696 ^ v3707)
   t73 = (v3718 ^ v3711)
   t74 = (v3742 ^ v3740)
   t75 = (v3744 * v3740)
   t76 = (v3755 >> 0x3c)
   t77 = (v3764 >> 0x20)
   t78 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t79 = (v3773 ^ v3751)
   t80 = (v3780 * v3740)
   t81 = (v3787 ^ v3707)
   t82 = (v3798 ^ v3791)
   t83 = (v3822 ^ v3820)
   t84 = (v3824 * v3820)
   t85 = (v3835 >> 0x3c)
   t86 = (v3844 >> 0x20)
   t87 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t88 = (v3853 ^ v3831)
   t89 = (v3860 * v3820)
   t90 = (v3867 ^ v3707)
   t91 = (v3878 ^ v3871)
   t92 = (v3356 * v3592)
   t93 = (v3948 - v3900)
   t94 = (v3962 | v3727)
   t95 = (v3964 | v3887)
   t96 = concat(0x0, ((v3976 == 1) ? 0x1 : 0x0))
   t97 = (v4004 ^ v4002)
   t98 = (v4006 * v4002)
   t99 = (v4017 >> 0x3c)
  t100 = (v4026 >> 0x20)
  t101 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
  t102 = (v4035 ^ v4013)
  t103 = (v4042 * v4002)
  t104 = (v4049 ^ v3707)
  t105 = (v4079 - v4071)
  t106 = (v4089 + v4081)
  t107 = (v4105 ^ v4103)
  t108 = (v4107 * v4103)
  t109 = (v4118 >> 0x3c)
  t110 = (v4127 >> 0x20)
  t111 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
  t112 = (v4136 ^ v4114)
  t113 = (v4151 * v4103)
  t114 = (v4164 ^ v4162)
  t115 = (v4166 * v4162)
  t116 = (v4177 >> 0x3c)
  t117 = (v4186 >> 0x20)
  t118 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
  t119 = (v4195 ^ v4173)
  t120 = (v4202 * v4162)
  t121 = (v4158 ^ v4209)
  t122 = (v4220 ^ v4213)
  t123 = (v4231 ^ v4229)
  t124 = (v4233 * v4229)
  t125 = (v4244 >> 0x3c)
  t126 = (v4253 >> 0x20)
  t127 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
  t128 = (v4262 ^ v4240)
  t129 = (v4269 * v4229)
  t130 = (v4276 ^ v4209)
  t131 = (v4287 ^ v4280)
  t132 = (v2805 ^ v4296)
  t133 = (v4298 * v4296)
  t134 = (v4309 >> 0x3c)
  t135 = (v4318 >> 0x20)
  t136 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
  t137 = (v4289 | v4222)
  t138 = (v4327 ^ v4305)
  t139 = (v4341 * v4296)
  t140 = (v4348 ^ v4209)
  t141 = (v4359 ^ v4352)
  t142 = (v4379 - v4143)
  t143 = (v4361 | v4334)
  t144 = concat(0x0, ((v4418 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v4576)
  t146 = (v4668 - v4666)
  t147 = -(v4922)
  t148 = (v4952 + v4944)
  t149 = (v4143 + v4422)
  t150 = (v4994 + v4986)
  t151 = (v5033 * v3607)
  t152 = (v5066 * v3607)
  t153 = (v5074 * v5072)
  t154 = (v5076 + v5035)
  t155 = (v5097 * v3607)
  t156 = (v5099 + v5090)
  t157 = (v5068 * v5031)
  t158 = (v5115 + v5103)
  t159 = (v3607 * v5072)
  t160 = (v5117 + v5111)
  t161 = (v5125 + v5111)
  t162 = (v5271 * v5273)
  t163 = (v5059 * v5273)
  t164 = (v5285 * v5283)
  t165 = (v5287 + v5275)
  t166 = (v5279 * v5269)
  t167 = (v5303 * v5273)
  t168 = (v5273 * v5283)
  t169 = (v5305 + v5299)
  t170 = (v5321 + v5313)
  t171 = (v5335 + v5309)
  t172 = (v5351 + v5313)
  t173 = (v5313 + v5369)
  t174 = (v5481 - v5488)
  t175 = (v5498 + v5490)
  t176 = (v5522 - v5512)
  t177 = (v5537 + v5529)
  t178 = (v5553 - v5512)
  t179 = (v5622 + v5614)
  t180 = (v5655 - v5648)
  t181 = (v5665 + v5657)
  t182 = (v5667 * v5685)
  t183 = (v5677 + v5692)
  t184 = (v5713 - v5706)
  t185 = (v5723 + v5715)
  t186 = (v5725 * v5685)
  t187 = (v5739 + v5733)
  t188 = zext<?>(v5755)
  t189 = (v5758 - v5756)
  t190 = (v5768 + v5756)
  t191 = (v5846 | v3482)
  t192 = concat(extract<63:8>(v5848), ((v5853 == 0) ? 0x1 : 0x0))
  t193 = (v5857 | v3800)
  t194 = (v5859 | v3720)
  t195 = concat(extract<63:8>(v5772), ((v5871 == 0) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v5772), (((v5871 == 0) ? 0x1 : 0x0) | 0x1))
  t197 = concat(0x0, (0x6b & ((v5853 == 0) ? 0x1 : 0x0)))
  t198 = concat(0x0, ((0x6b & ((v5853 == 0) ? 0x1 : 0x0)) & (((v5871 == 0) ? 0x1 : 0x0) | 0x1)))
  t199 = zext<?>(v5991)
  t200 = zext<?>(v6003)
  t201 = (v6129 + v4053)
  t202 = (v6182 * v6184)
  t203 = (v6190 * v6184)
  t204 = (v6196 + v6192)
  t205 = (v6218 + v6210)
  t206 = (v6240 + v6232)
  t207 = (v6274 + v6266)
  t208 = (v6186 + v6143)
  t209 = (v6336 + v6328)
  t210 = (v6338 + v5012)
  t211 = zext<?>(v6397)
  t212 = zext<?>(v6402)
  t213 = (v6410 >> 0x1a)
  t214 = concat(0x0, ((v6428 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6436)
  t216 = (v6445 << 0x1a)
  t217 = (v6403 | v6447)
  t218 = (v6461 >> 0x34)
  t219 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6486)
  t221 = zext<?>(v6494)
  t222 = (v6495 << 0x34)
  t223 = (v6454 & v6510)
  t224 = (v6512 | v6503)
  t225 = (v6586 - v6519)
  t226 = (v6389 - v6991)
  t227 = (v7157 + v7164)
  t228 = (v7180 + v7172)
  t229 = (v7192 + v7164)
  t230 = (v6772 ^ v7220)
  t231 = (v7224 * v7220)
  t232 = (v7235 >> 0x3c)
  t233 = (v7244 >> 0x20)
  t234 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t235 = (v7260 + v7212)
  t236 = (v7253 ^ v7231)
  t237 = (v7270 * v7220)
  t238 = (v7283 ^ v7281)
  t239 = (v7287 * v7281)
  t240 = (v7298 >> 0x3c)
  t241 = (v7307 >> 0x20)
  t242 = (v7309 >> (zext<64>(extract<7:0>(v7300)) & 0x3f))
  t243 = (v7325 ^ v7323)
  t244 = (v7327 * v7323)
  t245 = (v7338 >> 0x3c)
  t246 = (v7358 >> 0x20)
  t247 = (v7360 >> (zext<64>(extract<7:0>(v7340)) & 0x3f))
  t248 = (v7316 ^ v7294)
  t249 = (v7374 * v7281)
  t250 = (v7367 ^ v7334)
  t251 = (v7385 * v7323)
  t252 = (v7392 ^ v7277)
  t253 = (v7403 ^ v7396)
  t254 = (v7425 ^ v7412)
  t255 = (v7427 * v7412)
  t256 = (v7438 >> 0x3c)
  t257 = (v7447 >> 0x20)
  t258 = (v7449 >> (zext<64>(extract<7:0>(v7440)) & 0x3f))
  t259 = (v7456 ^ v7434)
  t260 = (v7463 * v7412)
  t261 = (v7470 ^ v7277)
  t262 = (v7481 ^ v7474)
  t263 = (v7381 ^ v7277)
  t264 = (v7544 + v7526)
  t265 = (v7483 | v7405)
  t266 = concat(0x0, ((v7566 == 1) ? 0x1 : 0x0))
  t267 = (v7572 ^ v7570)
  t268 = (v7574 * v7570)
  t269 = (v7585 >> 0x3c)
  t270 = (v7594 >> 0x20)
  t271 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t272 = (v7603 ^ v7581)
  t273 = (v7610 * v7570)
  t274 = (v7617 ^ v7277)
  t275 = concat(0x0, ((v7636 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v7642)
  t277 = (v7667 ^ v7663)
  t278 = (v7669 * v7663)
  t279 = (v7680 >> 0x3c)
  t280 = (v7689 >> 0x20)
  t281 = (v7691 >> (zext<64>(extract<7:0>(v7682)) & 0x3f))
  t282 = (v7698 ^ v7676)
  t283 = (v7714 ^ v7712)
  t284 = (v7718 * v7712)
  t285 = (v7729 >> 0x3c)
  t286 = (v7738 >> 0x20)
  t287 = (v7740 >> (zext<64>(extract<7:0>(v7731)) & 0x3f))
  t288 = (v7705 * v7663)
  t289 = (v7747 ^ v7725)
  t290 = (v7758 * v7712)
  t291 = (v7754 ^ v7765)
  t292 = (v7778 ^ v7776)
  t293 = (v7780 * v7776)
  t294 = (v7791 >> 0x3c)
  t295 = (v7800 >> 0x20)
  t296 = (v7802 >> (zext<64>(extract<7:0>(v7793)) & 0x3f))
  t297 = (v7816 ^ v7769)
  t298 = (v7809 ^ v7787)
  t299 = (v7825 * v7776)
  t300 = (v7832 ^ v7765)
  t301 = (v7843 ^ v7836)
  t302 = (v7546 * v7650)
  t303 = (v7867 - v7852)
  t304 = (v7845 | v7818)
  t305 = concat(0x0, ((v7899 == 1) ? 0x1 : 0x0))
  t306 = (v7716 ^ v7903)
  t307 = (v7907 * v7903)
  t308 = (v7918 >> 0x3c)
  t309 = (v7927 >> 0x20)
  t310 = (v7929 >> (zext<64>(extract<7:0>(v7920)) & 0x3f))
  t311 = (v7936 ^ v7914)
  t312 = (v7959 * v7903)
  t313 = (v7966 ^ v7765)
  t314 = concat(0x0, ((v7992 == 1) ? 0x1 : 0x0))
  t315 = (v8006 ^ v8004)
  t316 = (v8008 * v8004)
  t317 = (v8019 >> 0x3c)
  t318 = (v8028 >> 0x20)
  t319 = (v8030 >> (zext<64>(extract<7:0>(v8021)) & 0x3f))
  t320 = (v8037 ^ v8015)
  t321 = (v8064 * v8004)
  t322 = (v8071 ^ v7765)
  t323 = (v8101 - v8093)
  t324 = (v8111 + v8103)
  t325 = -(v8374)
  t326 = (v8384 - v8125)
  t327 = (v8621 + v8611)
  t328 = (v8657 + v8649)
  t329 = (v9173 + v9163)
  t330 = (v8125 + v6752)
  t331 = (v9238 * v9240)
  t332 = (v9299 * v9240)
  t333 = (v9288 + v9301)
  t334 = (v9307 + v9305)
  t335 = (v9323 + v9315)
  t336 = (v9335 + v9301)
  t337 = (v9347 + v9339)
  t338 = (v9270 * v9240)
  t339 = (v9361 * v9240)
  t340 = (v9485 * v9487)
  t341 = (v9489 - v9493)
  t342 = (v9495 * v9503)
  t343 = (v9505 + v9493)
  t344 = (v9487 - v9509)
  t345 = (v9531 - v9509)
  t346 = (v9557 - v9509)
  t347 = (v9585 + v9577)
  t348 = (v9595 - v9509)
  t349 = (v9709 * v9711)
  t350 = (v9711 - v9717)
  t351 = (v9719 * v9729)
  t352 = (v9717 + v9747)
  t353 = (v9770 - v9751)
  t354 = (v9713 - v9751)
  t355 = -(v9800)
  t356 = (v9944 - v6903)
  t357 = (0x5a2f1 + (v9981 + v9983))
  t358 = concat(extract<63:8>(v9985), 0x1)
  t359 = (v10071 - v10073)
  t360 = -(v10097)
  t361 = (v10107 - v6752)
  t362 = (v10117 + v10109)
  t363 = (v10129 + v10143)
  t364 = (v10171 + v10163)
  t365 = (v10173 + v9148)
  t366 = (v10189 * v7643)
  t367 = (v10195 + v10191)
  t368 = (v10217 + v10209)
  t369 = (v10239 + v10231)
  t370 = (v10261 + v10253)
  t371 = (v10294 + v10286)
  t372 = (v10318 + v10310)
  t373 = (v10354 + v6903)
  t374 = (v10390 * v10379)
  t375 = (v10388 + v10398)
  t376 = (v10404 - v10398)
  t377 = (v10089 + v10451)
  t378 = (v10477 + v10469)
  t379 = (v10506 + v10451)
  t380 = (v10508 + v8075)
  t381 = (v10535 * v7643)
  t382 = (v10537 + v6812)
  t383 = (v10597 + v10589)
  t384 = (v10599 + v9985)
  t385 = (v10793 * v10791)
  t386 = (v10799 >> 0x20)
  t387 = (v10808 >> 0x3c)
  t388 = (v10801 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t389 = (v10817 ^ v10795)
  t390 = (v10826 * v10791)
  t391 = (v10833 ^ v10789)
  t392 = (v10844 * v10837)
  t393 = -(v10846)
  t394 = (v10862 * v10837)
  t395 = -(v10864)
  t396 = (v10880 * v10837)
  t397 = -(v10882)
  t398 = (v10898 * v10837)
  t399 = (v10904 ^ v10789)
  t400 = (v10906 ^ v10900)
  t401 = (v10920 * v10837)
  t402 = (v10926 - v10922)
  t403 = (v10990 * v10988)
  t404 = (v10996 >> 0x20)
  t405 = (v11005 >> 0x3c)
  t406 = (v10998 >> (zext<64>(extract<7:0>(v11007)) & 0x3f))
  t407 = (v11014 ^ v10992)
  t408 = (v11021 * v10988)
  t409 = (v11028 ^ v10913)
  t410 = (v11039 * v11032)
  t411 = (v11045 ^ v11041)
  t412 = (v11054 * v11032)
  t413 = (v11060 ^ v11056)
  t414 = (v11069 * v11032)
  t415 = (v11075 ^ v11071)
  t416 = extract<63:56>(v2059)
  t417 = extract<55:48>(v2059)
  t418 = extract<47:40>(v2059)
  t419 = extract<39:32>(v2059)
  t420 = extract<31:24>(v2059)
  t421 = extract<23:16>(v2059)
  t422 = extract<15:8>(v2059)
  t423 = extract<63:56>(v2050)
  t424 = extract<55:48>(v2050)
  t425 = extract<47:40>(v2050)
  t426 = extract<39:32>(v2050)
  t427 = extract<31:24>(v2050)
  t428 = extract<23:16>(v2050)
  t429 = extract<15:8>(v2050)
  t430 = extract<63:56>(v2056)
  t431 = extract<55:48>(v2056)
  t432 = extract<47:40>(v2056)
  t433 = extract<39:32>(v2056)
  t434 = extract<31:24>(v2056)
  t435 = extract<23:16>(v2056)
  t436 = extract<15:8>(v2056)
  t437 = extract<63:56>(v2048)
  t438 = extract<55:48>(v2048)
  t439 = extract<47:40>(v2048)
  t440 = extract<39:32>(v2048)
  t441 = extract<31:24>(v2048)
  t442 = extract<23:16>(v2048)
  t443 = extract<15:8>(v2048)
  t444 = extract<63:56>(v2049)
  t445 = extract<55:48>(v2049)
  t446 = extract<47:40>(v2049)
  t447 = extract<39:32>(v2049)
  t448 = extract<31:24>(v2049)
  t449 = extract<23:16>(v2049)
  t450 = extract<15:8>(v2049)
  t451 = extract<63:56>(v2055)
  t452 = extract<55:48>(v2055)
  t453 = extract<47:40>(v2055)
  t454 = extract<39:32>(v2055)
  t455 = extract<31:24>(v2055)
  t456 = extract<23:16>(v2055)
  t457 = extract<15:8>(v2055)
  t458 = extract<63:56>(v2054)
  t459 = extract<55:48>(v2054)
  t460 = extract<47:40>(v2054)
  t461 = extract<39:32>(v2054)
  t462 = extract<31:24>(v2054)
  t463 = extract<23:16>(v2054)
  t464 = extract<15:8>(v2054)
  t465 = extract<63:56>(v2051)
  t466 = extract<55:48>(v2051)
  t467 = extract<47:40>(v2051)
  t468 = extract<39:32>(v2051)
  t469 = extract<31:24>(v2051)
  t470 = extract<23:16>(v2051)
  t471 = extract<15:8>(v2051)
  t472 = extract<63:56>(v2247)
  t473 = extract<55:48>(v2247)
  t474 = extract<47:40>(v2247)
  t475 = extract<39:32>(v2247)
  t476 = extract<31:24>(v2247)
  t477 = extract<23:16>(v2247)
  t478 = extract<15:8>(v2247)
  t479 = extract<63:56>(v2058)
  t480 = extract<55:48>(v2058)
  t481 = extract<47:40>(v2058)
  t482 = extract<39:32>(v2058)
  t483 = extract<31:24>(v2058)
  t484 = extract<23:16>(v2058)
  t485 = extract<15:8>(v2058)
  t486 = extract<63:56>(v2053)
  t487 = extract<55:48>(v2053)
  t488 = extract<47:40>(v2053)
  t489 = extract<39:32>(v2053)
  t490 = extract<31:24>(v2053)
  t491 = extract<23:16>(v2053)
  t492 = extract<15:8>(v2053)
  t493 = extract<63:56>(v2057)
  t494 = extract<55:48>(v2057)
  t495 = extract<47:40>(v2057)
  t496 = extract<39:32>(v2057)
  t497 = extract<31:24>(v2057)
  t498 = extract<23:16>(v2057)
  t499 = extract<15:8>(v2057)
  t500 = extract<63:56>(v2807)
  t501 = extract<55:48>(v2807)
  t502 = extract<47:40>(v2807)
  t503 = extract<39:32>(v2807)
  t504 = extract<31:24>(v2807)
  t505 = extract<23:16>(v2807)
  t506 = extract<15:8>(v2807)
  t507 = (v2837 - v2822)
  t508 = (extract<31:0>(v2828) + zext<?>(v2846))
  t509 = extract<63:56>(v3062)
  t510 = extract<55:48>(v3062)
  t511 = extract<47:40>(v3062)
  t512 = extract<39:32>(v3062)
  t513 = extract<31:24>(v3062)
  t514 = extract<23:16>(v3062)
  t515 = extract<15:8>(v3062)
  t516 = extract<63:56>(v3139)
  t517 = extract<55:48>(v3139)
  t518 = extract<47:40>(v3139)
  t519 = extract<39:32>(v3139)
  t520 = extract<31:24>(v3139)
  t521 = extract<23:16>(v3139)
  t522 = extract<15:8>(v3139)
  t523 = extract<63:56>(v3316)
  t524 = extract<55:48>(v3316)
  t525 = extract<47:40>(v3316)
  t526 = extract<39:32>(v3316)
  t527 = extract<31:24>(v3316)
  t528 = extract<23:16>(v3316)
  t529 = extract<15:8>(v3316)
  t530 = extract<63:56>(v3482)
  t531 = extract<55:48>(v3482)
  t532 = extract<47:40>(v3482)
  t533 = extract<39:32>(v3482)
  t534 = extract<31:24>(v3482)
  t535 = extract<23:16>(v3482)
  t536 = extract<15:8>(v3482)
  t537 = extract<63:56>(v3562)
  t538 = extract<55:48>(v3562)
  t539 = extract<47:40>(v3562)
  t540 = extract<39:32>(v3562)
  t541 = extract<31:24>(v3562)
  t542 = extract<23:16>(v3562)
  t543 = extract<15:8>(v3562)
  t544 = (extract<31:0>(v3582) & extract<31:0>(v3500))
  t545 = extract<63:56>(v3585)
  t546 = extract<55:48>(v3585)
  t547 = extract<47:40>(v3585)
  t548 = extract<39:32>(v3585)
  t549 = extract<31:24>(v3584)
  t550 = extract<23:16>(v3584)
  t551 = extract<15:8>(v3584)
  t552 = extract<63:56>(v3720)
  t553 = extract<55:48>(v3720)
  t554 = extract<47:40>(v3720)
  t555 = extract<39:32>(v3720)
  t556 = extract<31:24>(v3720)
  t557 = extract<23:16>(v3720)
  t558 = extract<15:8>(v3720)
  t559 = extract<63:56>(v3800)
  t560 = extract<55:48>(v3800)
  t561 = extract<47:40>(v3800)
  t562 = extract<39:32>(v3800)
  t563 = extract<31:24>(v3800)
  t564 = extract<23:16>(v3800)
  t565 = extract<15:8>(v3800)
  t566 = extract<63:56>(v3880)
  t567 = extract<55:48>(v3880)
  t568 = extract<47:40>(v3880)
  t569 = extract<39:32>(v3880)
  t570 = extract<31:24>(v3880)
  t571 = extract<23:16>(v3880)
  t572 = extract<15:8>(v3880)
  t573 = extract<63:56>(v4053)
  t574 = extract<55:48>(v4053)
  t575 = extract<47:40>(v4053)
  t576 = extract<39:32>(v4053)
  t577 = extract<31:24>(v4053)
  t578 = extract<23:16>(v4053)
  t579 = extract<15:8>(v4053)
  t580 = extract<63:56>(v4448)
  t581 = extract<55:48>(v4448)
  t582 = extract<47:40>(v4448)
  t583 = extract<39:32>(v4448)
  t584 = extract<31:24>(v4448)
  t585 = extract<23:16>(v4448)
  t586 = extract<15:8>(v4448)
  t587 = extract<63:56>(v4461)
  t588 = extract<55:48>(v4461)
  t589 = extract<47:40>(v4461)
  t590 = extract<39:32>(v4461)
  t591 = extract<31:24>(v4461)
  t592 = extract<23:16>(v4461)
  t593 = extract<15:8>(v4461)
  t594 = extract<63:56>(v4474)
  t595 = extract<55:48>(v4474)
  t596 = extract<47:40>(v4474)
  t597 = extract<39:32>(v4474)
  t598 = extract<31:24>(v4474)
  t599 = extract<23:16>(v4474)
  t600 = extract<15:8>(v4474)
  t601 = extract<63:56>(v4487)
  t602 = extract<55:48>(v4487)
  t603 = extract<47:40>(v4487)
  t604 = extract<39:32>(v4487)
  t605 = extract<31:24>(v4487)
  t606 = extract<23:16>(v4487)
  t607 = extract<15:8>(v4487)
  t608 = extract<63:56>(v4500)
  t609 = extract<55:48>(v4500)
  t610 = extract<47:40>(v4500)
  t611 = extract<39:32>(v4500)
  t612 = extract<31:24>(v4500)
  t613 = extract<23:16>(v4500)
  t614 = extract<15:8>(v4500)
  t615 = (extract<31:0>(v4530) | 0x3ba8cda)
  t616 = extract<63:56>(v5012)
  t617 = extract<55:48>(v5012)
  t618 = extract<47:40>(v5012)
  t619 = extract<39:32>(v5012)
  t620 = extract<31:24>(v5012)
  t621 = extract<23:16>(v5012)
  t622 = extract<15:8>(v5012)
  t623 = extract<63:56>(v5225)
  t624 = extract<55:48>(v5225)
  t625 = extract<47:40>(v5225)
  t626 = extract<39:32>(v5225)
  t627 = extract<31:24>(v5225)
  t628 = extract<23:16>(v5225)
  t629 = extract<15:8>(v5225)
  t630 = extract<63:56>(v5458)
  t631 = extract<55:48>(v5458)
  t632 = extract<47:40>(v5458)
  t633 = extract<39:32>(v5458)
  t634 = extract<31:24>(v5458)
  t635 = extract<23:16>(v5458)
  t636 = extract<15:8>(v5458)
  t637 = extract<31:0>(v5369)
  t638 = extract<63:56>(v5875)
  t639 = extract<55:48>(v5875)
  t640 = extract<47:40>(v5875)
  t641 = extract<39:32>(v5875)
  t642 = extract<31:24>(v5875)
  t643 = extract<23:16>(v5875)
  t644 = extract<15:8>(v5875)
  t645 = extract<63:56>(v5888)
  t646 = extract<55:48>(v5888)
  t647 = extract<47:40>(v5888)
  t648 = extract<39:32>(v5888)
  t649 = extract<31:24>(v5888)
  t650 = extract<23:16>(v5888)
  t651 = extract<15:8>(v5888)
  t652 = extract<63:56>(v5901)
  t653 = extract<55:48>(v5901)
  t654 = extract<47:40>(v5901)
  t655 = extract<39:32>(v5901)
  t656 = extract<31:24>(v5901)
  t657 = extract<23:16>(v5901)
  t658 = extract<15:8>(v5901)
  t659 = extract<63:56>(v5636)
  t660 = extract<55:48>(v5636)
  t661 = extract<47:40>(v5636)
  t662 = extract<39:32>(v5636)
  t663 = extract<31:24>(v5636)
  t664 = extract<23:16>(v5636)
  t665 = extract<15:8>(v5636)
  t666 = extract<63:56>(v5696)
  t667 = extract<55:48>(v5696)
  t668 = extract<47:40>(v5696)
  t669 = extract<39:32>(v5696)
  t670 = extract<31:24>(v5696)
  t671 = extract<23:16>(v5696)
  t672 = extract<15:8>(v5696)
  t673 = extract<63:56>(v5747)
  t674 = extract<55:48>(v5747)
  t675 = extract<47:40>(v5747)
  t676 = extract<39:32>(v5747)
  t677 = extract<31:24>(v5747)
  t678 = extract<23:16>(v5747)
  t679 = extract<15:8>(v5747)
  t680 = extract<63:56>(v5772)
  t681 = extract<55:48>(v5772)
  t682 = extract<47:40>(v5772)
  t683 = extract<39:32>(v5772)
  t684 = extract<31:24>(v5772)
  t685 = extract<23:16>(v5772)
  t686 = extract<15:8>(v5772)
  t687 = ((0x6b & ((v5853 == 0) ? 0x1 : 0x0)) & (((v5871 == 0) ? 0x1 : 0x0) | 0x1))
  t688 = zext<?>(v5990)
  t689 = (v5991 & 0x1)
  t690 = extract<63:56>(v6362)
  t691 = extract<55:48>(v6362)
  t692 = extract<47:40>(v6362)
  t693 = extract<39:32>(v6362)
  t694 = extract<31:24>(v6362)
  t695 = extract<23:16>(v6362)
  t696 = extract<15:8>(v6362)
  t697 = extract<31:0>((v6389 + v6395))
  t698 = (v6397 & 0x3ffffff)
  t699 = (v6402 - 0x1ef8)
  t700 = (extract<31:0>(v6412) + extract<31:0>(v6434))
  t701 = (v6436 & 0x3ffffff)
  t702 = (extract<31:0>(v6484) & extract<31:0>(v6434))
  t703 = (v6486 + extract<31:0>(v6463))
  t704 = extract<63:56>(v6752)
  t705 = extract<55:48>(v6752)
  t706 = extract<47:40>(v6752)
  t707 = extract<39:32>(v6752)
  t708 = extract<31:24>(v6752)
  t709 = extract<23:16>(v6752)
  t710 = extract<15:8>(v6752)
  t711 = extract<63:56>(v6799)
  t712 = extract<55:48>(v6799)
  t713 = extract<47:40>(v6799)
  t714 = extract<39:32>(v6799)
  t715 = extract<31:24>(v6799)
  t716 = extract<23:16>(v6799)
  t717 = extract<15:8>(v6799)
  t718 = extract<63:56>(v6825)
  t719 = extract<55:48>(v6825)
  t720 = extract<47:40>(v6825)
  t721 = extract<39:32>(v6825)
  t722 = extract<31:24>(v6825)
  t723 = extract<23:16>(v6825)
  t724 = extract<15:8>(v6825)
  t725 = extract<63:56>(v6838)
  t726 = extract<55:48>(v6838)
  t727 = extract<47:40>(v6838)
  t728 = extract<39:32>(v6838)
  t729 = extract<31:24>(v6838)
  t730 = extract<23:16>(v6838)
  t731 = extract<15:8>(v6838)
  t732 = extract<63:56>(v6851)
  t733 = extract<55:48>(v6851)
  t734 = extract<47:40>(v6851)
  t735 = extract<39:32>(v6851)
  t736 = extract<31:24>(v6851)
  t737 = extract<23:16>(v6851)
  t738 = extract<15:8>(v6851)
  t739 = extract<63:56>(v6864)
  t740 = extract<55:48>(v6864)
  t741 = extract<47:40>(v6864)
  t742 = extract<39:32>(v6864)
  t743 = extract<31:24>(v6864)
  t744 = extract<23:16>(v6864)
  t745 = extract<15:8>(v6864)
  t746 = extract<63:56>(v6890)
  t747 = extract<55:48>(v6890)
  t748 = extract<47:40>(v6890)
  t749 = extract<39:32>(v6890)
  t750 = extract<31:24>(v6890)
  t751 = extract<23:16>(v6890)
  t752 = extract<15:8>(v6890)
  t753 = extract<63:56>(v6916)
  t754 = extract<55:48>(v6916)
  t755 = extract<47:40>(v6916)
  t756 = extract<39:32>(v6916)
  t757 = extract<31:24>(v6916)
  t758 = extract<23:16>(v6916)
  t759 = extract<15:8>(v6916)
  t760 = extract<63:56>(v7285)
  t761 = extract<55:48>(v7285)
  t762 = extract<47:40>(v7285)
  t763 = extract<39:32>(v7285)
  t764 = extract<31:24>(v7285)
  t765 = extract<23:16>(v7285)
  t766 = extract<15:8>(v7285)
  t767 = extract<63:56>(v7526)
  t768 = extract<55:48>(v7526)
  t769 = extract<47:40>(v7526)
  t770 = extract<39:32>(v7526)
  t771 = extract<31:24>(v7526)
  t772 = extract<23:16>(v7526)
  t773 = extract<15:8>(v7526)
  t774 = (v7621 - v7628)
  t775 = (extract<31:0>(v7640) & extract<31:0>(v7568))
  t776 = extract<63:56>(v7643)
  t777 = extract<55:48>(v7643)
  t778 = extract<47:40>(v7643)
  t779 = extract<39:32>(v7643)
  t780 = extract<31:24>(v7642)
  t781 = extract<23:16>(v7642)
  t782 = extract<15:8>(v7642)
  t783 = (v7970 - v7977)
  t784 = extract<63:56>(v8075)
  t785 = extract<55:48>(v8075)
  t786 = extract<47:40>(v8075)
  t787 = extract<39:32>(v8075)
  t788 = extract<31:24>(v8075)
  t789 = extract<23:16>(v8075)
  t790 = extract<15:8>(v8075)
  t791 = extract<63:56>(v9217)
  t792 = extract<55:48>(v9217)
  t793 = extract<47:40>(v9217)
  t794 = extract<39:32>(v9217)
  t795 = extract<31:24>(v9217)
  t796 = extract<23:16>(v9217)
  t797 = extract<15:8>(v9217)
  t798 = extract<63:56>(v9729)
  t799 = extract<55:48>(v9729)
  t800 = extract<47:40>(v9729)
  t801 = extract<39:32>(v9729)
  t802 = extract<63:56>(v9946)
  t803 = extract<55:48>(v9946)
  t804 = extract<47:40>(v9946)
  t805 = extract<39:32>(v9946)
  t806 = extract<31:24>(v9946)
  t807 = extract<23:16>(v9946)
  t808 = extract<15:8>(v9946)
  t809 = extract<63:56>(v9985)
  t810 = extract<55:48>(v9985)
  t811 = extract<47:40>(v9985)
  t812 = extract<39:32>(v9985)
  t813 = extract<31:24>(v9985)
  t814 = extract<23:16>(v9985)
  t815 = extract<15:8>(v9985)
  t816 = extract<63:56>(v9477)
  t817 = extract<55:48>(v9477)
  t818 = extract<47:40>(v9477)
  t819 = extract<39:32>(v9477)
  t820 = extract<31:24>(v9477)
  t821 = extract<23:16>(v9477)
  t822 = extract<15:8>(v9477)
  t823 = extract<63:56>(v9707)
  t824 = extract<55:48>(v9707)
  t825 = extract<47:40>(v9707)
  t826 = extract<39:32>(v9707)
  t827 = extract<31:24>(v9707)
  t828 = extract<23:16>(v9707)
  t829 = extract<15:8>(v9707)
  t830 = extract<63:56>(v9859)
  t831 = extract<55:48>(v9859)
  t832 = extract<47:40>(v9859)
  t833 = extract<39:32>(v9859)
  t834 = extract<31:24>(v9859)
  t835 = extract<23:16>(v9859)
  t836 = extract<15:8>(v9859)
  t837 = extract<63:56>(v10358)
  t838 = extract<55:48>(v10358)
  t839 = extract<47:40>(v10358)
  t840 = extract<39:32>(v10358)
  t841 = extract<31:24>(v10358)
  t842 = extract<23:16>(v10358)
  t843 = extract<15:8>(v10358)
  t844 = extract<63:56>(v10432)
  t845 = extract<55:48>(v10432)
  t846 = extract<47:40>(v10432)
  t847 = extract<39:32>(v10432)
  t848 = extract<31:24>(v10432)
  t849 = extract<23:16>(v10432)
  t850 = extract<15:8>(v10432)
  t851 = extract<63:56>(v10487)
  t852 = extract<55:48>(v10487)
  t853 = extract<47:40>(v10487)
  t854 = extract<39:32>(v10487)
  t855 = extract<31:24>(v10487)
  t856 = extract<23:16>(v10487)
  t857 = extract<15:8>(v10487)
  t858 = extract<63:56>(v10516)
  t859 = extract<55:48>(v10516)
  t860 = extract<47:40>(v10516)
  t861 = extract<39:32>(v10516)
  t862 = extract<31:24>(v10516)
  t863 = extract<23:16>(v10516)
  t864 = extract<15:8>(v10516)
  t865 = extract<63:56>(v10665)
  t866 = extract<55:48>(v10665)
  t867 = extract<47:40>(v10665)
  t868 = extract<39:32>(v10665)
  t869 = extract<31:24>(v10665)
  t870 = extract<23:16>(v10665)
  t871 = extract<15:8>(v10665)
  t872 = extract<63:56>(v10669)
  t873 = extract<55:48>(v10669)
  t874 = extract<47:40>(v10669)
  t875 = extract<39:32>(v10669)
  t876 = extract<31:24>(v10669)
  t877 = extract<23:16>(v10669)
  t878 = extract<15:8>(v10669)
  t879 = extract<63:56>(v10685)
  t880 = extract<55:48>(v10685)
  t881 = extract<47:40>(v10685)
  t882 = extract<39:32>(v10685)
  t883 = extract<31:24>(v10685)
  t884 = extract<23:16>(v10685)
  t885 = extract<15:8>(v10685)
  t886 = extract<63:56>(v10643)
  t887 = extract<55:48>(v10643)
  t888 = extract<47:40>(v10643)
  t889 = extract<39:32>(v10643)
  t890 = extract<31:24>(v10643)
  t891 = extract<23:16>(v10643)
  t892 = extract<15:8>(v10643)
  t893 = extract<63:56>(v10677)
  t894 = extract<55:48>(v10677)
  t895 = extract<47:40>(v10677)
  t896 = extract<39:32>(v10677)
  t897 = extract<31:24>(v10677)
  t898 = extract<23:16>(v10677)
  t899 = extract<15:8>(v10677)
  t900 = extract<63:56>(v10824)
  t901 = extract<55:48>(v10824)
  t902 = extract<47:40>(v10824)
  t903 = extract<39:32>(v10824)
  t904 = extract<31:24>(v10824)
  t905 = extract<23:16>(v10824)
  t906 = extract<15:8>(v10824)
  t907 = extract<63:56>(v10789)
  t908 = extract<55:48>(v10789)
  t909 = extract<47:40>(v10789)
  t910 = extract<39:32>(v10789)
  t911 = extract<31:24>(v10789)
  t912 = extract<23:16>(v10789)
  t913 = extract<15:8>(v10789)
  t914 = (v11062 & v11047)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180054621: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e0ff38: mov rbp, rsp
    rbp = v2783;

    // 0x180e0ff42: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180e0ff4a: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180e0ff59: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x180e0ff66: lea rdx, [r14 + rax]
    rdx = t1;

    // 0x180e0ff6a: mov rcx, r14
    rcx = v2805;

    // 0x180e0ff6d: shr rcx, 0x24
    rcx = t2;

    // 0x180e0ff7b: and rsi, rdx
    rsi = t3;

    // 0x180e0ff81: adc ecx, 0
    rcx = t4;

    // 0x180e0ff84: shl rcx, 0x24
    rcx = t5;

    // 0x180e0ff88: or rcx, rsi
    rcx = t6;

    // 0x180e0ffb9: sub rax, rcx
    rax = t7;

    // 0x180e0ffc0: lea r11, [rax + rcx]
    r11 = v2868;

    // 0x180e0fff7: mov r9, rsi
    r9 = v2995;

    // 0x180e0fffa: sub r9, rcx
    r9 = t8;

    // 0x180e0fffd: sub r8, rsi
    r8 = t9;

    // 0x180e10015: add r8, r9
    r8 = v2999;

    // 0x180e10018: sub r8, rax
    r8 = v3042;

    // 0x180e1001f: add r11, r8
    r11 = v2933;

    // 0x180e1004d: mov r13, rdx
    r13 = v3124;

    // 0x180e10054: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180e10063: sub rbx, rsi
    rbx = t10;

    // 0x180e1006a: add rbx, r9
    rbx = v2999;

    // 0x180e10071: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e10080: mov r11, rcx
    r11 = v3183;

    // 0x180e10083: mov rdx, rcx
    rdx = v3183;

    // 0x180e10086: xor r11, r9
    r11 = t11;

    // 0x180e10089: imul r11, r9
    r11 = t12;

    // 0x180e1008d: mov rcx, r11
    rcx = v3198;

    // 0x180e10090: shr rcx, 0x3c
    rcx = t13;

    // 0x180e10094: mov rsi, r11
    rsi = v3198;

    // 0x180e10097: shr rsi, 0x20
    rsi = t14;

    // 0x180e1009b: shr rsi, cl
    rsi = t15;

    // 0x180e1009e: sub rbx, rax
    rbx = v3164;

    // 0x180e100a1: sub rbx, r8
    rbx = v3227;

    // 0x180e100a4: xor rsi, r11
    rsi = t16;

    // 0x180e100a7: imul rsi, r9
    rsi = t17;

    // 0x180e100b5: mov r8, rdx
    r8 = v3189;

    // 0x180e100b8: xor r8, rax
    r8 = t18;

    // 0x180e100bb: imul r8, rax
    r8 = t19;

    // 0x180e100bf: mov rcx, r8
    rcx = v3265;

    // 0x180e100c2: shr rcx, 0x3c
    rcx = t20;

    // 0x180e100c6: mov r9, r8
    r9 = v3265;

    // 0x180e100c9: shr r9, 0x20
    r9 = t21;

    // 0x180e100cd: shr r9, cl
    r9 = t22;

    // 0x180e100d0: xor r9, r8
    r9 = t23;

    // 0x180e100d3: imul r9, rax
    r9 = t24;

    // 0x180e100d7: xor r9, rsi
    r9 = t25;

    // 0x180e100e4: mov r15, rdx
    r15 = v3189;

    // 0x180e100e7: mov rax, rdx
    rax = v3189;

    // 0x180e100ea: xor r15, r11
    r15 = t26;

    // 0x180e100ed: imul r15, r11
    r15 = t27;

    // 0x180e100f1: mov rcx, r15
    rcx = v3325;

    // 0x180e100f4: shr rcx, 0x3c
    rcx = t28;

    // 0x180e100f8: mov r8, r15
    r8 = v3325;

    // 0x180e100fb: shr r8, 0x20
    r8 = t29;

    // 0x180e100ff: shr r8, cl
    r8 = t30;

    // 0x180e1010c: add rdx, r9
    rdx = t31;

    // 0x180e1010f: xor r8, r15
    r8 = t32;

    // 0x180e10112: imul r8, r11
    r8 = t33;

    // 0x180e10116: xor r8, rsi
    r8 = t34;

    // 0x180e10123: mov r11, rax
    r11 = v3316;

    // 0x180e10126: mov r10, rax
    r10 = v3316;

    // 0x180e1012d: xor r11, r9
    r11 = t35;

    // 0x180e10130: imul r11, r9
    r11 = t36;

    // 0x180e10134: mov rcx, r11
    rcx = v3406;

    // 0x180e10137: shr rcx, 0x3c
    rcx = t37;

    // 0x180e1013b: mov r15, r11
    r15 = v3406;

    // 0x180e1013e: shr r15, 0x20
    r15 = t38;

    // 0x180e10142: shr r15, cl
    r15 = t39;

    // 0x180e1014f: xor rcx, r8
    rcx = t40;

    // 0x180e10152: xor r15, r11
    r15 = t41;

    // 0x180e10155: imul r15, r9
    r15 = t42;

    // 0x180e10159: xor r15, rsi
    r15 = t43;

    // 0x180e10166: xor rax, r15
    rax = t44;

    // 0x180e10170: or rax, rcx
    rax = t45;

    // 0x180e1017a: sete r8b
    r8 = t46;

    // 0x180e10188: mov r11, r10
    r11 = v3386;

    // 0x180e1018b: xor r11, r9
    r11 = t47;

    // 0x180e1018e: imul r11, r9
    r11 = t48;

    // 0x180e10192: mov rcx, r11
    rcx = v3513;

    // 0x180e10195: shr rcx, 0x3c
    rcx = t49;

    // 0x180e10199: mov r15, r11
    r15 = v3513;

    // 0x180e1019c: shr r15, 0x20
    r15 = t50;

    // 0x180e101a0: shr r15, cl
    r15 = t51;

    // 0x180e101a3: xor r15, r11
    r15 = t52;

    // 0x180e101a6: imul r15, r9
    r15 = t53;

    // 0x180e101aa: xor r15, rsi
    r15 = t54;

    // 0x180e101b7: xor rax, r15
    rax = t55;

    // 0x180e101c6: sete al
    rax = t56;

    // 0x180e101c9: and eax, r8d
    rax = t57;

    // 0x180e101cc: mov r10, rax
    r10 = v3585;

    // 0x180e101d3: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180e101d7: mov r12, qword ptr [rax + 0x38]
    r12 = v2050;

    // 0x180e101e5: mov r11, r12
    r11 = v3607;

    // 0x180e101e8: xor r11, r9
    r11 = t58;

    // 0x180e101eb: imul r11, r9
    r11 = t59;

    // 0x180e101ef: mov rcx, r11
    rcx = v3620;

    // 0x180e101f2: shr rcx, 0x3c
    rcx = t60;

    // 0x180e101f6: mov r8, r11
    r8 = v3620;

    // 0x180e101f9: shr r8, 0x20
    r8 = t61;

    // 0x180e101fd: shr r8, cl
    r8 = t62;

    // 0x180e1020a: mov rsi, r12
    rsi = v3607;

    // 0x180e1020d: xor rsi, r13
    rsi = t63;

    // 0x180e10210: imul rsi, r13
    rsi = t64;

    // 0x180e10214: mov rcx, rsi
    rcx = v3660;

    // 0x180e10217: shr rcx, 0x3c
    rcx = t65;

    // 0x180e1021b: mov rax, rsi
    rax = v3660;

    // 0x180e1021e: shr rax, 0x20
    rax = t66;

    // 0x180e10222: shr rax, cl
    rax = t67;

    // 0x180e10225: xor r8, r11
    r8 = t68;

    // 0x180e10228: imul r8, r9
    r8 = t69;

    // 0x180e1022c: xor rax, rsi
    rax = t70;

    // 0x180e1022f: imul rax, r13
    rax = t71;

    // 0x180e10233: xor r8, rax
    r8 = t72;

    // 0x180e10240: xor rcx, r8
    rcx = t73;

    // 0x180e10243: mov r11, rcx
    r11 = v3720;

    // 0x180e10257: mov r8, r12
    r8 = v3607;

    // 0x180e1025a: xor r8, rsi
    r8 = t74;

    // 0x180e1025d: imul r8, rsi
    r8 = t75;

    // 0x180e10261: mov rcx, r8
    rcx = v3751;

    // 0x180e10264: shr rcx, 0x3c
    rcx = t76;

    // 0x180e10268: mov r9, r8
    r9 = v3751;

    // 0x180e1026b: shr r9, 0x20
    r9 = t77;

    // 0x180e1026f: shr r9, cl
    r9 = t78;

    // 0x180e10272: xor r9, r8
    r9 = t79;

    // 0x180e10275: imul r9, rsi
    r9 = t80;

    // 0x180e10279: xor r9, rax
    r9 = t81;

    // 0x180e10286: xor rcx, r9
    rcx = t82;

    // 0x180e10289: mov r13, rcx
    r13 = v3800;

    // 0x180e1029d: mov r8, r12
    r8 = v3607;

    // 0x180e102a0: xor r8, rsi
    r8 = t83;

    // 0x180e102a3: imul r8, rsi
    r8 = t84;

    // 0x180e102a7: mov rcx, r8
    rcx = v3831;

    // 0x180e102aa: shr rcx, 0x3c
    rcx = t85;

    // 0x180e102ae: mov r9, r8
    r9 = v3831;

    // 0x180e102b1: shr r9, 0x20
    r9 = t86;

    // 0x180e102b5: shr r9, cl
    r9 = t87;

    // 0x180e102b8: xor r9, r8
    r9 = t88;

    // 0x180e102bb: imul r9, rsi
    r9 = t89;

    // 0x180e102bf: xor r9, rax
    r9 = t90;

    // 0x180e102cc: xor rcx, r9
    rcx = t91;

    // 0x180e102cf: mov rsi, rcx
    rsi = v3880;

    // 0x180e102d9: imul rdx, r10
    rdx = t92;

    // 0x180e102e9: mov r9, qword ptr [rbp - 0x20]
    r9 = v2906;

    // 0x180e102fe: sub r8, rdx
    r8 = t93;

    // 0x180e10305: mov rcx, r13
    rcx = v3807;

    // 0x180e10308: or rcx, r11
    rcx = t94;

    // 0x180e1030b: or rcx, rsi
    rcx = t95;

    // 0x180e10313: sete cl
    rcx = t96;

    // 0x180e10319: mov r10, rcx
    r10 = v3982;

    // 0x180e1032a: mov r9, r12
    r9 = v3607;

    // 0x180e1032d: xor r9, rsi
    r9 = t97;

    // 0x180e10330: imul r9, rsi
    r9 = t98;

    // 0x180e10334: mov rcx, r9
    rcx = v4013;

    // 0x180e10337: shr rcx, 0x3c
    rcx = t99;

    // 0x180e1033b: mov rdi, r9
    rdi = v4013;

    // 0x180e1033e: shr rdi, 0x20
    rdi = t100;

    // 0x180e10342: shr rdi, cl
    rdi = t101;

    // 0x180e10345: xor rdi, r9
    rdi = t102;

    // 0x180e10348: imul rdi, rsi
    rdi = t103;

    // 0x180e1034c: xor rdi, rax
    rdi = t104;

    // 0x180e10356: add r8, rdx
    r8 = v3900;

    // 0x180e10359: mov rax, rdi
    rax = v4053;

    // 0x180e1035c: sub rax, r8
    rax = t105;

    // 0x180e10369: add rdi, rax
    rdi = t106;

    // 0x180e1037a: mov rdx, r14
    rdx = v2805;

    // 0x180e1037d: xor rdx, rax
    rdx = t107;

    // 0x180e10380: imul rdx, rax
    rdx = t108;

    // 0x180e10384: mov rcx, rdx
    rcx = v4114;

    // 0x180e10387: shr rcx, 0x3c
    rcx = t109;

    // 0x180e1038b: mov r9, rdx
    r9 = v4114;

    // 0x180e1038e: shr r9, 0x20
    r9 = t110;

    // 0x180e10392: shr r9, cl
    r9 = t111;

    // 0x180e10395: add rdi, r8
    rdi = v4071;

    // 0x180e10398: xor r9, rdx
    r9 = t112;

    // 0x180e1039b: imul r9, rax
    r9 = t113;

    // 0x180e103a9: mov r8, r14
    r8 = v2805;

    // 0x180e103ac: xor r8, rdx
    r8 = t114;

    // 0x180e103af: imul r8, rdx
    r8 = t115;

    // 0x180e103b3: mov rcx, r8
    rcx = v4173;

    // 0x180e103b6: shr rcx, 0x3c
    rcx = t116;

    // 0x180e103ba: mov rax, r8
    rax = v4173;

    // 0x180e103bd: shr rax, 0x20
    rax = t117;

    // 0x180e103c1: shr rax, cl
    rax = t118;

    // 0x180e103c4: xor rax, r8
    rax = t119;

    // 0x180e103c7: imul rax, rdx
    rax = t120;

    // 0x180e103cb: xor r9, rax
    r9 = t121;

    // 0x180e103d8: xor rdx, r9
    rdx = t122;

    // 0x180e103e5: mov r9, r14
    r9 = v2805;

    // 0x180e103e8: xor r9, r8
    r9 = t123;

    // 0x180e103eb: imul r9, r8
    r9 = t124;

    // 0x180e103ef: mov rcx, r9
    rcx = v4240;

    // 0x180e103f2: shr rcx, 0x3c
    rcx = t125;

    // 0x180e103f6: mov r11, r9
    r11 = v4240;

    // 0x180e103f9: shr r11, 0x20
    r11 = t126;

    // 0x180e103fd: shr r11, cl
    r11 = t127;

    // 0x180e10400: xor r11, r9
    r11 = t128;

    // 0x180e10403: imul r11, r8
    r11 = t129;

    // 0x180e10407: xor r11, rax
    r11 = t130;

    // 0x180e10414: xor r8, r11
    r8 = t131;

    // 0x180e10421: xor r14, r9
    r14 = t132;

    // 0x180e10424: imul r14, r9
    r14 = t133;

    // 0x180e10428: mov rcx, r14
    rcx = v4305;

    // 0x180e1042b: shr rcx, 0x3c
    rcx = t134;

    // 0x180e1042f: mov r11, r14
    r11 = v4305;

    // 0x180e10432: shr r11, 0x20
    r11 = t135;

    // 0x180e10436: shr r11, cl
    r11 = t136;

    // 0x180e10439: or r8, rdx
    r8 = t137;

    // 0x180e1043c: xor r11, r14
    r11 = t138;

    // 0x180e1043f: imul r11, r9
    r11 = t139;

    // 0x180e10443: xor r11, rax
    r11 = t140;

    // 0x180e10450: xor rax, r11
    rax = t141;

    // 0x180e10453: mov r11, qword ptr [rbp - 0x38]
    r11 = v2982;

    // 0x180e10467: sub r15, rdi
    r15 = t142;

    // 0x180e10477: or rax, r8
    rax = t143;

    // 0x180e1047a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x180e1047e: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x180e10485: mov rax, qword ptr [rcx + 0x50]
    rax = v2234;

    // 0x180e10490: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x180e1049b: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x180e104a9: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x180e104b7: mov rax, qword ptr [rcx + 0xb8]
    rax = v2054;

    // 0x180e104c5: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x180e104d3: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2411;

    // 0x180e104da: mov rax, qword ptr [rbp - 0x10]
    rax = v3062;

    // 0x180e104e9: sete sil
    rsi = t144;

    // 0x180e104f7: mov rdx, rcx
    rdx = v4513;

    // 0x180e104fa: mov r9, rcx
    r9 = v4513;

    // 0x180e104fd: xor rdx, rax
    rdx = v4532;

    // 0x180e10504: mov rcx, rdx
    rcx = v4545;

    // 0x180e1050b: mov r8, rdx
    r8 = v4545;

    // 0x180e10519: or esi, r13d
    rsi = t145;

    // 0x180e10534: mov rdx, r9
    rdx = v4536;

    // 0x180e10537: mov r11, r9
    r11 = v4536;

    // 0x180e1053a: xor rdx, rax
    rdx = v4613;

    // 0x180e10541: mov rcx, rdx
    rcx = v4626;

    // 0x180e10548: mov rbx, rdx
    rbx = v4626;

    // 0x180e10559: lea rdx, [rdi + r15]
    rdx = v4143;

    // 0x180e10567: sub r9, rdx
    r9 = t146;

    // 0x180e10590: mov rax, r11
    rax = v4617;

    // 0x180e1059a: xor rax, rbx
    rax = v4714;

    // 0x180e105a1: mov rcx, rax
    rcx = v4736;

    // 0x180e105a8: mov r14, rax
    r14 = v4736;

    // 0x180e105da: mov rbx, r11
    rbx = v4617;

    // 0x180e105dd: xor rbx, r10
    rbx = v4803;

    // 0x180e105e4: mov rcx, rbx
    rcx = v4814;

    // 0x180e105eb: mov r14, rbx
    r14 = v4814;

    // 0x180e10620: mov rax, qword ptr [rbp - 0x30]
    rax = v3124;

    // 0x180e1062a: mov rsi, rax
    rsi = v4913;

    // 0x180e1062d: add rdx, r9
    rdx = v4666;

    // 0x180e10630: neg rdx
    rdx = t147;

    // 0x180e10633: mov rax, rdx
    rax = v4930;

    // 0x180e1063a: sub rdx, rax
    rdx = v4930;

    // 0x180e10647: add rcx, rdx
    rcx = t148;

    // 0x180e1064a: add rdi, qword ptr [rbp - 0x70]
    rdi = t149;

    // 0x180e1064e: add rdi, r15
    rdi = v4962;

    // 0x180e10651: add rdi, r9
    rdi = v4970;

    // 0x180e10654: add rdi, rax
    rdi = v4978;

    // 0x180e10661: add rax, rdi
    rax = t150;

    // 0x180e1066c: mov r8, rdx
    r8 = v5004;

    // 0x180e1066f: add rax, rcx
    rax = v4996;

    // 0x180e10684: imul r9, r12
    r9 = t151;

    // 0x180e10688: mov r14, qword ptr [rbp - 0x48]
    r14 = v3930;

    // 0x180e1068c: or r14, qword ptr [rbp - 0x20]
    r14 = v3982;

    // 0x180e10694: or r14, qword ptr [rbp - 0x78]
    r14 = v3585;

    // 0x180e10698: mov rax, r14
    rax = v5059;

    // 0x180e1069b: imul rax, r12
    rax = t152;

    // 0x180e106a9: mov rdx, rax
    rdx = v5068;

    // 0x180e106ac: imul rdx, rcx
    rdx = t153;

    // 0x180e106b0: add rdx, r9
    rdx = t154;

    // 0x180e106c5: imul r10, r12
    r10 = t155;

    // 0x180e106c9: add r10, r9
    r10 = t156;

    // 0x180e106cc: imul rax, rsi
    rax = t157;

    // 0x180e106da: add rsi, r10
    rsi = t158;

    // 0x180e106dd: imul r12, rcx
    r12 = t159;

    // 0x180e106e1: add rsi, rax
    rsi = t160;

    // 0x180e106e4: add r12, rax
    r12 = t161;

    // 0x180e106e7: mov r15, qword ptr [rbp - 0x68]
    r15 = v4389;

    // 0x180e106ef: add rdx, rsi
    rdx = v5080;

    // 0x180e106f2: sub r12, rsi
    r12 = v5137;

    // 0x180e106fe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2952;

    // 0x180e10702: or rcx, rsi
    rcx = v5178;

    // 0x180e10705: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4584;

    // 0x180e10709: mov rsi, rbx
    rsi = v5187;

    // 0x180e1070c: or rsi, r8
    rsi = v5010;

    // 0x180e1070f: mov r13, r11
    r13 = v4906;

    // 0x180e10712: or rcx, r11
    rcx = v5180;

    // 0x180e10715: or rcx, rsi
    rcx = v5200;

    // 0x180e10718: or rsi, r11
    rsi = v4906;

    // 0x180e1071f: add r12, rdx
    r12 = v5151;

    // 0x180e10726: mov rdx, r8
    rdx = v5010;

    // 0x180e10729: mov r12, r8
    r12 = v5010;

    // 0x180e1072c: or rdx, r15
    rdx = v5145;

    // 0x180e1072f: or rdx, rbx
    rdx = v5187;

    // 0x180e10732: or rdx, r14
    rdx = v5059;

    // 0x180e10743: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4448;

    // 0x180e1074a: imul r9, r11
    r9 = t162;

    // 0x180e1074e: imul r14, r11
    r14 = t163;

    // 0x180e1075c: mov rax, r14
    rax = v5279;

    // 0x180e1075f: imul rax, r10
    rax = t164;

    // 0x180e10763: add rax, r9
    rax = t165;

    // 0x180e10766: imul r14, rsi
    r14 = t166;

    // 0x180e1076e: imul rsi, r11
    rsi = t167;

    // 0x180e10772: imul r11, r10
    r11 = t168;

    // 0x180e10776: add rsi, r14
    rsi = t169;

    // 0x180e10779: mov r10, qword ptr [rbp - 0x58]
    r10 = v3316;

    // 0x180e1077d: add r10, rsi
    r10 = t170;

    // 0x180e10784: sub r14, r10
    r14 = v5299;

    // 0x180e10787: add r14, r11
    r14 = t171;

    // 0x180e1078a: mov r9, qword ptr [rbp - 0x110]
    r9 = v2807;

    // 0x180e10791: add r9, rsi
    r9 = t172;

    // 0x180e10794: sub r9, r10
    r9 = v5353;

    // 0x180e10797: mov r11, qword ptr [rbp - 0x108]
    r11 = v3139;

    // 0x180e1079e: add rsi, r11
    rsi = t173;

    // 0x180e107a1: sub rsi, r10
    rsi = v5371;

    // 0x180e107a4: add r10, rax
    r10 = v5291;

    // 0x180e107ab: sub r14, r9
    r14 = v5343;

    // 0x180e107ae: sub rsi, r9
    rsi = v5379;

    // 0x180e107b1: add r10, r9
    r10 = v5387;

    // 0x180e107b8: sub rsi, r14
    rsi = v5407;

    // 0x180e107bb: add r10, r14
    r10 = v5415;

    // 0x180e107c6: add r10, rsi
    r10 = v5435;

    // 0x180e107d7: mov r8, qword ptr [rbp - 0x28]
    r8 = v2820;

    // 0x180e107de: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4461;

    // 0x180e107e5: sub rax, r10
    rax = t174;

    // 0x180e107f2: add rsi, rax
    rsi = t175;

    // 0x180e107f9: add r10, rsi
    r10 = v5488;

    // 0x180e10809: sub rax, r10
    rax = t176;

    // 0x180e10816: add r9, rax
    r9 = t177;

    // 0x180e1082a: sub rax, r10
    rax = t178;

    // 0x180e1082d: add r10, r9
    r10 = v5512;

    // 0x180e10830: add rsi, r9
    rsi = v5547;

    // 0x180e10833: sub rax, r9
    rax = v5560;

    // 0x180e10839: mov r15, r13
    r15 = v5198;

    // 0x180e10840: add r10, rsi
    r10 = v5568;

    // 0x180e10843: sub rax, rsi
    rax = v5584;

    // 0x180e10850: add rsi, rax
    rsi = t179;

    // 0x180e10857: add rsi, r10
    rsi = v5606;

    // 0x180e10864: mov rbx, r8
    rbx = v5479;

    // 0x180e1086a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4474;

    // 0x180e10871: sub r8, rax
    r8 = t180;

    // 0x180e1087e: add r10, r8
    r10 = t181;

    // 0x180e1088e: or rdx, r13
    rdx = v5262;

    // 0x180e10891: imul r10, rdx
    r10 = t182;

    // 0x180e10895: add r9, r10
    r9 = t183;

    // 0x180e108a5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4487;

    // 0x180e108ac: sub r8, rax
    r8 = t184;

    // 0x180e108b9: add r10, r8
    r10 = t185;

    // 0x180e108bc: imul r10, rdx
    r10 = t186;

    // 0x180e108cd: add rdx, r10
    rdx = t187;

    // 0x180e108d0: mov eax, r11d
    rax = t188;

    // 0x180e108d3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4500;

    // 0x180e108da: sub r8, rax
    r8 = t189;

    // 0x180e108dd: imul rcx, r8
    rcx = v5760;

    // 0x180e108e1: add rcx, rax
    rcx = t190;

    // 0x180e108e4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4517;

    // 0x180e108eb: mov r11, qword ptr [rbp - 0x98]
    r11 = v4617;

    // 0x180e108f2: sub r8, r11
    r8 = v5780;

    // 0x180e108f7: mov r10, qword ptr [rbp - 0x88]
    r10 = v4863;

    // 0x180e10915: mov r14, qword ptr [rbp - 0x80]
    r14 = v2952;

    // 0x180e10923: mov rax, qword ptr [rbp - 0xf8]
    rax = v3562;

    // 0x180e1092a: or rax, qword ptr [rbp - 0x100]
    rax = t191;

    // 0x180e10931: setne al
    rax = t192;

    // 0x180e10934: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3880;

    // 0x180e1093b: or r13, qword ptr [rbp - 0xe0]
    r13 = t193;

    // 0x180e10942: or r13, qword ptr [rbp - 0xe8]
    r13 = t194;

    // 0x180e10949: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x180e1094d: mov r12, qword ptr [rbp - 0x18]
    r12 = v5012;

    // 0x180e10955: mov r12, qword ptr [rbp - 0x40]
    r12 = v5225;

    // 0x180e1095d: mov r12, qword ptr [rbp - 0x58]
    r12 = v5458;

    // 0x180e10981: mov r12, r13
    r12 = v5873;

    // 0x180e10984: setne cl
    rcx = t195;

    // 0x180e1098a: or cl, r10b
    rcx = t196;

    // 0x180e1098d: and dil, al
    rdi = t197;

    // 0x180e10990: and dil, cl
    rdi = t198;

    // 0x180e10993: movzx eax, dil
    rax = t199;

    // 0x180e10997: mov r9, qword ptr [rbp - 0x10]
    r9 = v4584;

    // 0x180e1099b: or eax, r9d
    rax = t199;

    // 0x180e1099e: and eax, ebx
    rax = t200;

    // 0x180e109a0: mov r10, qword ptr [rbp - 0x30]
    r10 = v5010;

    // 0x180e109a4: or rax, r10
    rax = v6004;

    // 0x180e109ab: add rax, r11
    rax = v5782;

    // 0x180e109c3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4422;

    // 0x180e109d7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5041;

    // 0x180e109e9: sub rax, rcx
    rax = v6078;

    // 0x180e109ec: add rcx, rsi
    rcx = v6052;

    // 0x180e10a00: add rdx, rax
    rdx = v6098;

    // 0x180e10a14: add rax, qword ptr [rbp - 0xf0]
    rax = t201;

    // 0x180e10a20: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4435;

    // 0x180e10a37: add rcx, rax
    rcx = v6155;

    // 0x180e10a4b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3585;

    // 0x180e10a4f: imul rax, rcx
    rax = t202;

    // 0x180e10a5d: imul rdx, rcx
    rdx = t203;

    // 0x180e10a6b: add rcx, rdx
    rcx = t204;

    // 0x180e10a72: sub rdx, rcx
    rdx = v6192;

    // 0x180e10a7f: add rsi, rdx
    rsi = t205;

    // 0x180e10a87: sub rdx, rsi
    rdx = v6210;

    // 0x180e10a94: add rdi, rdx
    rdi = t206;

    // 0x180e10a9b: sub rdx, rdi
    rdx = v6232;

    // 0x180e10aa2: sub rdx, r15
    rdx = v6254;

    // 0x180e10aaf: add r9, rdx
    r9 = t207;

    // 0x180e10ab6: add rax, r8
    rax = t208;

    // 0x180e10ab9: add rax, rcx
    rax = v6288;

    // 0x180e10abc: add rax, rsi
    rax = v6296;

    // 0x180e10abf: add rax, rdi
    rax = v6304;

    // 0x180e10ac2: add rax, r15
    rax = v6312;

    // 0x180e10ac5: add rax, r9
    rax = v6320;

    // 0x180e10ad2: add rcx, rax
    rcx = t209;

    // 0x180e10ad5: add rcx, qword ptr [rbp - 0x18]
    rcx = t210;

    // 0x180e10ae0: pop rbp
    rbp = v2057;

    // 0x180548c8f: mov rbp, rsp
    rbp = v6367;

    // 0x180548c99: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180548ca1: mov r11, qword ptr [r12 + 0x170]
    r11 = v6024;

    // 0x180548ca9: mov r8, qword ptr [r12 + 0x198]
    r8 = v6110;

    // 0x180548cb6: lea edx, [rcx + rax]
    rdx = t211;

    // 0x180548cbe: and edx, edi
    rdx = t212;

    // 0x180548cc0: mov rsi, rcx
    rsi = v6389;

    // 0x180548cc3: shr rsi, 0x1a
    rsi = t213;

    // 0x180548ccb: setb bl
    rbx = t214;

    // 0x180548cce: add esi, ebx
    rsi = t215;

    // 0x180548cd0: mov rax, rsi
    rax = v6437;

    // 0x180548cd3: shl rax, 0x1a
    rax = t216;

    // 0x180548cd7: or rdx, rax
    rdx = t217;

    // 0x180548cda: mov rax, rcx
    rax = v6389;

    // 0x180548cdd: shr rax, 0x34
    rax = t218;

    // 0x180548cea: sete r9b
    r9 = t219;

    // 0x180548cee: and r9d, ebx
    r9 = t220;

    // 0x180548cf1: add r9d, eax
    r9 = t221;

    // 0x180548cf4: shl r9, 0x34
    r9 = t222;

    // 0x180548d02: and rdx, r13
    rdx = t223;

    // 0x180548d05: or rdx, r9
    rdx = t224;

    // 0x180548d41: sub r9, rdx
    r9 = t225;

    // 0x180548d4e: mov rax, r11
    rax = v6391;

    // 0x180548d6e: mov r10, rdi
    r10 = v6656;

    // 0x180548d78: mov r10, rax
    r10 = v6602;

    // 0x180548da5: mov rax, qword ptr [r12]
    rax = v5875;

    // 0x180548db0: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180548dc3: mov rax, qword ptr [r12 + 0x38]
    rax = v5888;

    // 0x180548dcf: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180548ddb: mov rdi, qword ptr [r12 + 0x78]
    rdi = v5901;

    // 0x180548de7: mov rdi, qword ptr [r12 + 0x80]
    rdi = v5636;

    // 0x180548df6: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v5696;

    // 0x180548e05: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v5747;

    // 0x180548e11: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180548e1d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v5772;

    // 0x180548e38: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180548e78: mov r11, r8
    r11 = v6393;

    // 0x180548e8d: mov rdi, r15
    rdi = v6991;

    // 0x180548ea9: imul r8, rdi
    r8 = v7005;

    // 0x180548ec6: mov rax, r11
    rax = v6975;

    // 0x180548edc: mov rsi, rax
    rsi = v7062;

    // 0x180548ef1: mov r8, r15
    r8 = v6991;

    // 0x180548f0e: imul r13, r8
    r13 = v7111;

    // 0x180548f30: sub rcx, r15
    rcx = t226;

    // 0x180548f33: add r8, rcx
    r8 = t227;

    // 0x180548f40: add rdi, r8
    rdi = t228;

    // 0x180548f50: mov rbx, rsi
    rbx = v7089;

    // 0x180548f57: add r8, rcx
    r8 = t229;

    // 0x180548f64: mov rax, r14
    rax = v6772;

    // 0x180548f67: xor r14, r10
    r14 = t230;

    // 0x180548f6a: imul r14, r10
    r14 = t231;

    // 0x180548f6e: mov rcx, r14
    rcx = v7231;

    // 0x180548f71: shr rcx, 0x3c
    rcx = t232;

    // 0x180548f75: mov r9, r14
    r9 = v7231;

    // 0x180548f78: shr r9, 0x20
    r9 = t233;

    // 0x180548f7c: shr r9, cl
    r9 = t234;

    // 0x180548f89: add rdx, r8
    rdx = t235;

    // 0x180548f8c: xor r9, r14
    r9 = t236;

    // 0x180548f8f: imul r9, r10
    r9 = t237;

    // 0x180548f9d: mov r10, rax
    r10 = v7222;

    // 0x180548fa0: mov rsi, rax
    rsi = v7222;

    // 0x180548fa3: xor r10, r8
    r10 = t238;

    // 0x180548fa6: imul r10, r8
    r10 = t239;

    // 0x180548faa: mov rcx, r10
    rcx = v7294;

    // 0x180548fad: shr rcx, 0x3c
    rcx = t240;

    // 0x180548fb1: mov rax, r10
    rax = v7294;

    // 0x180548fb4: shr rax, 0x20
    rax = t241;

    // 0x180548fb8: shr rax, cl
    rax = t242;

    // 0x180548fc5: mov r15, rsi
    r15 = v7285;

    // 0x180548fc8: xor r15, r14
    r15 = t243;

    // 0x180548fcb: imul r15, r14
    r15 = t244;

    // 0x180548fcf: mov rcx, r15
    rcx = v7334;

    // 0x180548fd2: shr rcx, 0x3c
    rcx = t245;

    // 0x180548fda: mov r12, r15
    r12 = v7334;

    // 0x180548fdd: shr r12, 0x20
    r12 = t246;

    // 0x180548fe1: shr r12, cl
    r12 = t247;

    // 0x180548fe4: xor rax, r10
    rax = t248;

    // 0x180548fe7: imul rax, r8
    rax = t249;

    // 0x180548feb: xor r12, r15
    r12 = t250;

    // 0x180548fee: imul r12, r14
    r12 = t251;

    // 0x180548ff2: xor r12, r9
    r12 = t252;

    // 0x180548fff: xor r14, r12
    r14 = t253;

    // 0x180549013: mov r10, rsi
    r10 = v7285;

    // 0x180549016: xor r10, r8
    r10 = t254;

    // 0x180549019: imul r10, r8
    r10 = t255;

    // 0x18054901d: mov rcx, r10
    rcx = v7434;

    // 0x180549020: shr rcx, 0x3c
    rcx = t256;

    // 0x180549024: mov r15, r10
    r15 = v7434;

    // 0x180549027: shr r15, 0x20
    r15 = t257;

    // 0x18054902b: shr r15, cl
    r15 = t258;

    // 0x18054902e: xor r15, r10
    r15 = t259;

    // 0x180549031: imul r15, r8
    r15 = t260;

    // 0x180549035: xor r15, r9
    r15 = t261;

    // 0x180549042: xor rcx, r15
    rcx = t262;

    // 0x180549062: xor rax, r9
    rax = t263;

    // 0x180549076: add r10, rax
    r10 = t264;

    // 0x18054907c: or rcx, r14
    rcx = t265;

    // 0x18054907f: sete r15b
    r15 = t266;

    // 0x18054908d: mov rax, rsi
    rax = v7285;

    // 0x180549090: xor rax, r14
    rax = t267;

    // 0x180549093: imul rax, r14
    rax = t268;

    // 0x180549097: mov rcx, rax
    rcx = v7581;

    // 0x18054909a: shr rcx, 0x3c
    rcx = t269;

    // 0x18054909e: mov r12, rax
    r12 = v7581;

    // 0x1805490a1: shr r12, 0x20
    r12 = t270;

    // 0x1805490a5: shr r12, cl
    r12 = t271;

    // 0x1805490a8: xor r12, rax
    r12 = t272;

    // 0x1805490ab: imul r12, r14
    r12 = t273;

    // 0x1805490af: xor r12, r9
    r12 = t274;

    // 0x1805490c4: sete al
    rax = t275;

    // 0x1805490c7: and eax, r15d
    rax = t276;

    // 0x1805490ca: mov r11, rax
    r11 = v7643;

    // 0x1805490db: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6864;

    // 0x1805490df: mov rax, rsi
    rax = v7665;

    // 0x1805490e2: xor rax, r15
    rax = t277;

    // 0x1805490e5: imul rax, r15
    rax = t278;

    // 0x1805490e9: mov rcx, rax
    rcx = v7676;

    // 0x1805490ec: shr rcx, 0x3c
    rcx = t279;

    // 0x1805490f0: mov r14, rax
    r14 = v7676;

    // 0x1805490f3: shr r14, 0x20
    r14 = t280;

    // 0x1805490f7: shr r14, cl
    r14 = t281;

    // 0x1805490fa: xor r14, rax
    r14 = t282;

    // 0x180549107: mov r12, rsi
    r12 = v7665;

    // 0x18054910a: mov rbx, rsi
    rbx = v7665;

    // 0x18054910d: xor r12, rax
    r12 = t283;

    // 0x180549110: imul r12, rax
    r12 = t284;

    // 0x180549114: mov rcx, r12
    rcx = v7725;

    // 0x180549117: shr rcx, 0x3c
    rcx = t285;

    // 0x18054911b: mov r9, r12
    r9 = v7725;

    // 0x18054911e: shr r9, 0x20
    r9 = t286;

    // 0x180549122: shr r9, cl
    r9 = t287;

    // 0x180549125: imul r14, r15
    r14 = t288;

    // 0x180549129: xor r9, r12
    r9 = t289;

    // 0x18054912c: imul r9, rax
    r9 = t290;

    // 0x180549130: xor r14, r9
    r14 = t291;

    // 0x18054913d: mov r15, rsi
    r15 = v7665;

    // 0x180549140: xor r15, rax
    r15 = t292;

    // 0x180549143: imul r15, rax
    r15 = t293;

    // 0x180549147: mov rcx, r15
    rcx = v7787;

    // 0x18054914a: shr rcx, 0x3c
    rcx = t294;

    // 0x18054914e: mov r12, r15
    r12 = v7787;

    // 0x180549151: shr r12, 0x20
    r12 = t295;

    // 0x180549155: shr r12, cl
    r12 = t296;

    // 0x180549162: xor rcx, r14
    rcx = t297;

    // 0x180549165: xor r12, r15
    r12 = t298;

    // 0x180549168: imul r12, rax
    r12 = t299;

    // 0x18054916c: xor r12, r9
    r12 = t300;

    // 0x180549179: xor rax, r12
    rax = t301;

    // 0x18054917c: imul r10, r11
    r10 = t302;

    // 0x180549180: mov r11, qword ptr [rbp - 0x10]
    r11 = v6573;

    // 0x180549195: sub r14, r10
    r14 = t303;

    // 0x1805491a4: or rax, rcx
    rax = t304;

    // 0x1805491a7: sete r15b
    r15 = t305;

    // 0x1805491b5: mov rsi, rbx
    rsi = v7716;

    // 0x1805491b8: xor rbx, rax
    rbx = t306;

    // 0x1805491bb: imul rbx, rax
    rbx = t307;

    // 0x1805491bf: mov rcx, rbx
    rcx = v7914;

    // 0x1805491c2: shr rcx, 0x3c
    rcx = t308;

    // 0x1805491c6: mov r12, rbx
    r12 = v7914;

    // 0x1805491c9: shr r12, 0x20
    r12 = t309;

    // 0x1805491cd: shr r12, cl
    r12 = t310;

    // 0x1805491d0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7136;

    // 0x1805491dc: xor r12, rbx
    r12 = t311;

    // 0x1805491df: imul r12, rax
    r12 = t312;

    // 0x1805491e3: xor r12, r9
    r12 = t313;

    // 0x180549204: sete cl
    rcx = t314;

    // 0x180549207: mov rdi, rcx
    rdi = v8000;

    // 0x180549214: mov rdx, rsi
    rdx = v7905;

    // 0x180549217: xor rdx, rax
    rdx = t315;

    // 0x18054921a: imul rdx, rax
    rdx = t316;

    // 0x18054921e: mov rcx, rdx
    rcx = v8015;

    // 0x180549221: shr rcx, 0x3c
    rcx = t317;

    // 0x180549225: mov rsi, rdx
    rsi = v8015;

    // 0x180549228: shr rsi, 0x20
    rsi = t318;

    // 0x18054922c: shr rsi, cl
    rsi = t319;

    // 0x180549239: xor rsi, rdx
    rsi = t320;

    // 0x18054923c: imul rsi, rax
    rsi = t321;

    // 0x180549240: xor rsi, r9
    rsi = t322;

    // 0x18054924a: add r14, r10
    r14 = v7852;

    // 0x18054924d: mov rax, rsi
    rax = v8075;

    // 0x180549250: sub rax, r14
    rax = t323;

    // 0x18054925d: add r10, rax
    r10 = t324;

    // 0x180549264: add r10, r14
    r10 = v8093;

    // 0x180549271: mov r9, qword ptr [rbp - 0x60]
    r9 = v6391;

    // 0x180549275: mov rax, r9
    rax = v8135;

    // 0x180549278: xor rax, rsi
    rax = v8133;

    // 0x18054927f: mov rcx, rax
    rcx = v8146;

    // 0x180549286: mov rdx, rax
    rdx = v8146;

    // 0x18054929d: mov r8, r9
    r8 = v8135;

    // 0x1805492a0: xor r8, rdi
    r8 = v8182;

    // 0x1805492a7: mov rcx, r8
    rcx = v8193;

    // 0x1805492ae: mov rax, r8
    rax = v8193;

    // 0x1805492d0: mov rdi, r9
    rdi = v8135;

    // 0x1805492d3: mov rbx, r9
    rbx = v8135;

    // 0x1805492d6: xor rdi, rsi
    rdi = v8244;

    // 0x1805492dd: mov rcx, rdi
    rcx = v8257;

    // 0x1805492e4: mov r8, rdi
    r8 = v8257;

    // 0x1805492fb: mov r9, rcx
    r9 = v8288;

    // 0x18054931c: mov rsi, rcx
    rsi = v8328;

    // 0x180549326: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7089;

    // 0x18054933b: mov rdi, r10
    rdi = v8125;

    // 0x18054933e: neg rdi
    rdi = t325;

    // 0x18054934b: sub r8, r10
    r8 = t326;

    // 0x180549359: mov rcx, r9
    rcx = v8295;

    // 0x18054936c: mov r9, rbx
    r9 = v8248;

    // 0x18054936f: mov r14, rbx
    r14 = v8248;

    // 0x180549372: xor r9, rsi
    r9 = v8422;

    // 0x180549379: mov rcx, r9
    rcx = v8435;

    // 0x180549380: mov rbx, r9
    rbx = v8435;

    // 0x1805493b0: mov rbx, rcx
    rbx = v8516;

    // 0x1805493bd: mov r9, r14
    r9 = v8426;

    // 0x1805493c0: xor r9, rsi
    r9 = v8520;

    // 0x1805493c7: mov rcx, r9
    rcx = v8531;

    // 0x1805493ce: mov r14, r9
    r14 = v8531;

    // 0x1805493f5: mov rsi, rdi
    rsi = v8376;

    // 0x1805493f8: sub rsi, r8
    rsi = v8609;

    // 0x180549408: add rdx, rsi
    rdx = t327;

    // 0x18054940f: add r8, rdx
    r8 = v8637;

    // 0x180549412: sub rdi, r8
    rdi = v8376;

    // 0x18054941f: add r9, rdi
    r9 = t328;

    // 0x180549422: mov rcx, r11
    rcx = v7998;

    // 0x18054943c: mov rax, r12
    rax = v7996;

    // 0x180549445: mov r13, qword ptr [rbp - 0x28]
    r13 = v7091;

    // 0x18054945a: mov rdi, r12
    rdi = v7996;

    // 0x180549479: or rdi, rax
    rdi = v8707;

    // 0x180549486: mov rbx, rdi
    rbx = v8805;

    // 0x180549489: xor rbx, rax
    rbx = v8812;

    // 0x180549490: mov rcx, rbx
    rcx = v8823;

    // 0x180549497: mov r11, rbx
    r11 = v8823;

    // 0x1805494b2: mov r14, rdi
    r14 = v8805;

    // 0x1805494b5: xor r14, rbx
    r14 = v8863;

    // 0x1805494bc: mov rcx, r14
    rcx = v8874;

    // 0x1805494c3: mov rax, r14
    rax = v8874;

    // 0x1805494e1: mov r14, rdi
    r14 = v8805;

    // 0x1805494e4: xor r14, rbx
    r14 = v8921;

    // 0x1805494eb: mov rcx, r14
    rcx = v8932;

    // 0x1805494f2: mov r12, r14
    r12 = v8932;

    // 0x180549520: or r11, rcx
    r11 = v8963;

    // 0x180549531: mov rbx, rdi
    rbx = v8805;

    // 0x180549534: xor rbx, r11
    rbx = v9006;

    // 0x18054953b: mov rcx, rbx
    rcx = v9017;

    // 0x180549542: mov r14, rbx
    r14 = v9017;

    // 0x180549577: xor rdi, rbx
    rdi = v9090;

    // 0x18054957e: mov rcx, rdi
    rcx = v9099;

    // 0x180549585: mov r11, rdi
    r11 = v9099;

    // 0x1805495a0: sub rsi, rdx
    rsi = v8611;

    // 0x1805495a3: sub rsi, r9
    rsi = v9155;

    // 0x1805495b3: add rax, rsi
    rax = t329;

    // 0x1805495b6: add r10, qword ptr [rbp - 0x40]
    r10 = t330;

    // 0x1805495ba: add r10, r8
    r10 = v9189;

    // 0x1805495bd: add r10, r9
    r10 = v9197;

    // 0x1805495c4: add r10, rax
    r10 = v9205;

    // 0x1805495d9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6799;

    // 0x1805495e0: imul rcx, r14
    rcx = t331;

    // 0x1805495e4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8046;

    // 0x1805495e8: or rdi, qword ptr [rbp - 0x68]
    rdi = v7877;

    // 0x1805495fe: mov rsi, rdi
    rsi = v9266;

    // 0x180549605: add rsi, rcx
    rsi = v9242;

    // 0x18054961e: imul r8, r14
    r8 = t332;

    // 0x180549622: mov r12, qword ptr [rbp - 0x70]
    r12 = v6877;

    // 0x180549626: add rcx, r8
    rcx = t333;

    // 0x180549629: add rcx, r12
    rcx = t334;

    // 0x180549636: add rax, rcx
    rax = t335;

    // 0x180549647: add r9, r8
    r9 = t336;

    // 0x180549654: add rcx, r9
    rcx = t337;

    // 0x180549657: imul rdx, r14
    rdx = t338;

    // 0x180549665: imul r8, r14
    r8 = t339;

    // 0x180549669: add rax, rdi
    rax = v9325;

    // 0x18054966c: mov r14, qword ptr [rbp - 0x10]
    r14 = v8394;

    // 0x180549674: sub rdi, rax
    rdi = v9295;

    // 0x180549677: add rcx, rdi
    rcx = v9349;

    // 0x18054967a: add rdx, rdi
    rdx = v9357;

    // 0x18054967d: add r8, rdi
    r8 = v9363;

    // 0x180549680: add rax, rsi
    rax = v9278;

    // 0x180549683: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8562;

    // 0x18054968e: sub rdx, rcx
    rdx = v9397;

    // 0x180549691: sub r8, rcx
    r8 = v9405;

    // 0x180549694: add rax, rcx
    rax = v9413;

    // 0x180549697: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8725;

    // 0x18054969f: sub r8, rdx
    r8 = v9435;

    // 0x1805496a2: add rax, rdx
    rax = v9443;

    // 0x1805496a9: add rax, r8
    rax = v9465;

    // 0x1805496b6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v6825;

    // 0x1805496bd: imul rcx, r8
    rcx = t340;

    // 0x1805496c1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6851;

    // 0x1805496c8: sub rcx, rdx
    rcx = t341;

    // 0x1805496cb: mov r9, qword ptr [rbp - 0x30]
    r9 = v7643;

    // 0x1805496cf: imul rcx, r9
    rcx = t342;

    // 0x1805496d3: add rcx, rdx
    rcx = t343;

    // 0x1805496d6: sub r8, rcx
    r8 = t344;

    // 0x1805496d9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9248;

    // 0x1805496e1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7136;

    // 0x1805496e5: sub rsi, rcx
    rsi = t345;

    // 0x1805496e8: sub rsi, rdx
    rsi = v9533;

    // 0x1805496ef: mov r14, rsi
    r14 = v9549;

    // 0x180549700: sub rsi, rcx
    rsi = t346;

    // 0x180549703: sub rsi, rdx
    rsi = v9561;

    // 0x180549706: sub rsi, r14
    rsi = v9569;

    // 0x180549713: add rdi, rsi
    rdi = t347;

    // 0x180549716: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6864;

    // 0x18054971a: sub rsi, rcx
    rsi = t348;

    // 0x18054971d: sub rsi, rdx
    rsi = v9597;

    // 0x180549720: add rdx, r14
    rdx = v9553;

    // 0x180549723: sub rsi, r14
    rsi = v9605;

    // 0x180549726: add rcx, rdx
    rcx = v9509;

    // 0x180549729: sub r8, rdx
    r8 = v9517;

    // 0x180549730: add rcx, rdi
    rcx = v9629;

    // 0x180549733: sub rsi, rdi
    rsi = v9621;

    // 0x180549736: sub r8, rdi
    r8 = v9637;

    // 0x18054973d: add rcx, rsi
    rcx = v9649;

    // 0x180549740: sub r8, rsi
    r8 = v9665;

    // 0x180549743: mov r10, r15
    r10 = v9130;

    // 0x18054974a: add r8, rcx
    r8 = v9677;

    // 0x18054974d: mov r15, r8
    r15 = v9699;

    // 0x18054975a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6838;

    // 0x180549761: imul rsi, rcx
    rsi = t349;

    // 0x180549765: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6916;

    // 0x18054976c: sub rcx, rdx
    rcx = t350;

    // 0x18054976f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9248;

    // 0x180549773: or rdi, r9
    rdi = v9503;

    // 0x18054977a: imul rcx, rdi
    rcx = t351;

    // 0x18054977e: add rdx, rcx
    rdx = t352;

    // 0x180549781: mov r14, r13
    r14 = v9421;

    // 0x180549784: mov r12, r13
    r12 = v9421;

    // 0x180549787: or r14, qword ptr [rbp - 0x10]
    r14 = v8394;

    // 0x18054978b: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7285;

    // 0x180549792: sub rdi, rdx
    rdi = t353;

    // 0x180549799: sub rsi, rdx
    rsi = t354;

    // 0x18054979c: add rdx, rdi
    rdx = v9751;

    // 0x18054979f: add rcx, rdi
    rcx = v9747;

    // 0x1805497a2: sub rsi, rdi
    rsi = v9784;

    // 0x1805497a5: neg rcx
    rcx = t355;

    // 0x1805497ac: add rdx, rcx
    rdx = v9792;

    // 0x1805497af: sub rsi, rcx
    rsi = v9808;

    // 0x1805497bd: add rsi, rdx
    rsi = v9828;

    // 0x1805497c9: or rdx, qword ptr [rbp - 0x110]
    rdx = v6543;

    // 0x1805497d0: or rdx, rbx
    rdx = v9878;

    // 0x1805497d3: mov r8, qword ptr [rbp - 0x50]
    r8 = v8046;

    // 0x1805497d7: or rdx, r8
    rdx = v9885;

    // 0x1805497da: or rdx, r14
    rdx = v9894;

    // 0x1805497dd: or rdx, r10
    rdx = v9901;

    // 0x1805497ea: imul rdi, rdx
    rdi = v9915;

    // 0x1805497fb: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6877;

    // 0x180549800: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8498;

    // 0x18054980e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6890;

    // 0x180549812: sub rdi, qword ptr [rbp - 0x88]
    rdi = t356;

    // 0x180549835: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9217;

    // 0x180549839: lea r9, [r9 + rdi + 0x5a2f1]
    r9 = t357;

    // 0x180549845: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5958;

    // 0x180549862: setne r9b
    r9 = t358;

    // 0x180549866: or r9b, r13b
    r9 = t358;

    // 0x180549869: and r9b, cl
    r9 = t358;

    // 0x180549876: mov rax, qword ptr [rbp - 0xe8]
    rax = v7526;

    // 0x18054987d: sub rsi, rax
    rsi = t359;

    // 0x180549880: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7877;

    // 0x180549888: add rsi, rax
    rsi = v10073;

    // 0x18054988b: mov rax, rsi
    rax = v10089;

    // 0x18054988e: neg rax
    rax = t360;

    // 0x180549891: mov rcx, rax
    rcx = v10099;

    // 0x180549894: sub rcx, qword ptr [rbp - 0x40]
    rcx = t361;

    // 0x1805498a2: add rbx, rcx
    rbx = t362;

    // 0x1805498b6: mov rcx, r8
    rcx = v9892;

    // 0x1805498bd: sub rax, rbx
    rax = v10099;

    // 0x1805498c0: add r10, rax
    r10 = t363;

    // 0x1805498c7: sub rax, r10
    rax = v10143;

    // 0x1805498d4: add r8, rax
    r8 = t364;

    // 0x1805498d7: add r8, r11
    r8 = t365;

    // 0x1805498e4: imul rax, qword ptr [rbp - 0x30]
    rax = t366;

    // 0x1805498f3: add r11, rax
    r11 = t367;

    // 0x1805498fa: sub rax, r11
    rax = v10191;

    // 0x180549907: add r15, rax
    r15 = t368;

    // 0x18054990e: sub rax, r15
    rax = v10209;

    // 0x18054991b: add r13, rax
    r13 = t369;

    // 0x180549923: sub rax, r13
    rax = v10231;

    // 0x180549930: add rcx, rax
    rcx = t370;

    // 0x18054993b: sub rax, rcx
    rax = v10253;

    // 0x180549948: add rcx, rax
    rcx = t371;

    // 0x18054994b: mov r12, qword ptr [rbp - 0x48]
    r12 = v8725;

    // 0x180549953: sub rax, rcx
    rax = v10286;

    // 0x180549960: add rdi, rax
    rdi = t372;

    // 0x180549963: mov rax, qword ptr [rbp - 0x98]
    rax = v9693;

    // 0x180549972: or rax, r12
    rax = v10304;

    // 0x180549979: or r9, rax
    r9 = v10345;

    // 0x18054997c: imul r9, qword ptr [rbp - 0x38]
    r9 = v9946;

    // 0x180549981: add r9, qword ptr [rbp - 0x88]
    r9 = t373;

    // 0x180549988: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5958;

    // 0x180549993: or r14, qword ptr [rbp - 0x18]
    r14 = v9729;

    // 0x180549997: mov r12, qword ptr [rbp - 0x60]
    r12 = v6391;

    // 0x18054999b: mov r9, qword ptr [rbp - 0x118]
    r9 = v6781;

    // 0x1805499a5: imul r12, r14
    r12 = t374;

    // 0x1805499a9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7996;

    // 0x1805499b3: add r9, r12
    r9 = t375;

    // 0x1805499b6: sub r14, r12
    r14 = t376;

    // 0x1805499bd: add r14, r9
    r14 = v10412;

    // 0x1805499c7: mov r9, qword ptr [rbp - 0x40]
    r9 = v6752;

    // 0x1805499cb: add rsi, r9
    rsi = t377;

    // 0x1805499ce: add rsi, rbx
    rsi = v10453;

    // 0x1805499d1: add rsi, r10
    rsi = v10461;

    // 0x1805499de: add rax, rsi
    rax = t378;

    // 0x1805499e1: add rax, r8
    rax = v10479;

    // 0x1805499f5: add rax, r9
    rax = t379;

    // 0x1805499f8: add rax, qword ptr [rbp - 0xe0]
    rax = t380;

    // 0x180549a10: imul rax, qword ptr [rbp - 0x30]
    rax = t381;

    // 0x180549a15: add rax, qword ptr [rbp - 0x120]
    rax = t382;

    // 0x180549a1c: add rax, r11
    rax = v10541;

    // 0x180549a1f: add rax, r15
    rax = v10549;

    // 0x180549a22: add rax, r13
    rax = v10557;

    // 0x180549a25: add rax, qword ptr [rbp - 0x10]
    rax = v10565;

    // 0x180549a29: add rax, rcx
    rax = v10573;

    // 0x180549a2c: add rax, rdi
    rax = v10581;

    // 0x180549a39: add rcx, rax
    rcx = t383;

    // 0x180549a3c: add rcx, qword ptr [rbp - 0x20]
    rcx = t384;

    // 0x180549a40: mov r12, rdx
    r12 = v10366;

    // 0x180549a4a: pop rbp
    rbp = v6362;

    // 0x1803f3af3: mov rsp, r12
    rsp = v10615;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9477;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9707;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9859;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5696;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5747;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10358;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v10432;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10657;

    // 0x180198970: mov r8, rcx
    r8 = v10657;

    // 0x180198973: imul r8, rax
    r8 = t385;

    // 0x180198977: mov r14, r8
    r14 = v10795;

    // 0x18019897a: shr r14, 0x20
    r14 = t386;

    // 0x18019897e: mov rcx, r8
    rcx = v10795;

    // 0x180198981: shr rcx, 0x3c
    rcx = t387;

    // 0x180198985: shr r14, cl
    r14 = t388;

    // 0x180198988: mov rsi, rdx
    rsi = v10659;

    // 0x18019898b: xor r14, r8
    r14 = t389;

    // 0x18019898e: imul r14, rax
    r14 = t390;

    // 0x180198992: xor r14, rdi
    r14 = t391;

    // 0x18019899f: imul rax, r14
    rax = t392;

    // 0x1801989aa: neg rax
    rax = t393;

    // 0x1801989bb: imul rax, r14
    rax = t394;

    // 0x1801989c6: neg rax
    rax = t395;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t396;

    // 0x1801989e2: neg rax
    rax = t397;

    // 0x1801989f3: imul rax, r14
    rax = t398;

    // 0x180198a01: xor r8, rdi
    r8 = t399;

    // 0x180198a04: xor r8, rax
    r8 = t400;

    // 0x180198a11: imul rax, r14
    rax = t401;

    // 0x180198a1c: sub r9, rax
    r9 = t402;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v10896;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10860;

    // 0x18000fb89: mov rdx, r8
    rdx = v10913;

    // 0x18000fb8c: imul rdx, rax
    rdx = t403;

    // 0x18000fb90: mov r10, rdx
    r10 = v10992;

    // 0x18000fb93: shr r10, 0x20
    r10 = t404;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10992;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t405;

    // 0x18000fb9e: shr r10, cl
    r10 = t406;

    // 0x18000fba1: xor r10, rdx
    r10 = t407;

    // 0x18000fba4: imul r10, rax
    r10 = t408;

    // 0x18000fba8: xor r10, r8
    r10 = t409;

    // 0x18000fbb5: imul rax, r10
    rax = t410;

    // 0x18000fbc3: xor rcx, rax
    rcx = t411;

    // 0x18000fbd0: imul rax, r10
    rax = t412;

    // 0x18000fbde: xor r8, rax
    r8 = t413;

    // 0x18000fbeb: imul rax, r10
    rax = t414;

    // 0x18000fbf9: xor rsi, rax
    rsi = t415;

    // 0x18000fbfc: mov r10, rcx
    r10 = v11047;

    // 0x18000fc04: mov rax, r10
    rax = v11084;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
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
    *(uint8_t*)0x7fff001fee7f = t423;
    *(uint8_t*)0x7fff001fee7e = t424;
    *(uint8_t*)0x7fff001fee7d = t425;
    *(uint8_t*)0x7fff001fee7c = t426;
    *(uint8_t*)0x7fff001fee7b = t427;
    *(uint8_t*)0x7fff001fee7a = t428;
    *(uint8_t*)0x7fff001fee79 = t429;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t430;
    *(uint8_t*)0x7fff001fee26 = t431;
    *(uint8_t*)0x7fff001fee25 = t432;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint8_t*)0x7fff001fee23 = t434;
    *(uint8_t*)0x7fff001fee22 = t435;
    *(uint8_t*)0x7fff001fee21 = t436;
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
    *(uint8_t*)0x7fff001feebf = t437;
    *(uint8_t*)0x7fff001feebe = t438;
    *(uint8_t*)0x7fff001feebd = t439;
    *(uint8_t*)0x7fff001feebc = t440;
    *(uint8_t*)0x7fff001feebb = t441;
    *(uint8_t*)0x7fff001feeba = t442;
    *(uint8_t*)0x7fff001feeb9 = t443;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t444;
    *(uint8_t*)0x7fff001feec6 = t445;
    *(uint8_t*)0x7fff001feec5 = t446;
    *(uint8_t*)0x7fff001feec4 = t447;
    *(uint8_t*)0x7fff001feec3 = t448;
    *(uint8_t*)0x7fff001feec2 = t449;
    *(uint8_t*)0x7fff001feec1 = t450;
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
    *(uint8_t*)0x7fff001feee7 = t451;
    *(uint8_t*)0x7fff001feee6 = t452;
    *(uint8_t*)0x7fff001feee5 = t453;
    *(uint8_t*)0x7fff001feee4 = t454;
    *(uint8_t*)0x7fff001feee3 = t455;
    *(uint8_t*)0x7fff001feee2 = t456;
    *(uint8_t*)0x7fff001feee1 = t457;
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
    *(uint8_t*)0x7fff001feeff = t458;
    *(uint8_t*)0x7fff001feefe = t459;
    *(uint8_t*)0x7fff001feefd = t460;
    *(uint8_t*)0x7fff001feefc = t461;
    *(uint8_t*)0x7fff001feefb = t462;
    *(uint8_t*)0x7fff001feefa = t463;
    *(uint8_t*)0x7fff001feef9 = t464;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t465;
    *(uint8_t*)0x7fff001fef0e = t466;
    *(uint8_t*)0x7fff001fef0d = t467;
    *(uint8_t*)0x7fff001fef0c = t468;
    *(uint8_t*)0x7fff001fef0b = t469;
    *(uint8_t*)0x7fff001fef0a = t470;
    *(uint8_t*)0x7fff001fef09 = t471;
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
    *(uint8_t*)0x7fff001fef37 = t472;
    *(uint8_t*)0x7fff001fef36 = t473;
    *(uint8_t*)0x7fff001fef35 = t474;
    *(uint8_t*)0x7fff001fef34 = t475;
    *(uint8_t*)0x7fff001fef33 = t476;
    *(uint8_t*)0x7fff001fef32 = t477;
    *(uint8_t*)0x7fff001fef31 = t478;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef7f = t486;
    *(uint8_t*)0x7fff001fef7e = t487;
    *(uint8_t*)0x7fff001fef7d = t488;
    *(uint8_t*)0x7fff001fef7c = t489;
    *(uint8_t*)0x7fff001fef7b = t490;
    *(uint8_t*)0x7fff001fef7a = t491;
    *(uint8_t*)0x7fff001fef79 = t492;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t493;
    *(uint8_t*)0x7fff001fefbe = t494;
    *(uint8_t*)0x7fff001fefbd = t495;
    *(uint8_t*)0x7fff001fefbc = t496;
    *(uint8_t*)0x7fff001fefbb = t497;
    *(uint8_t*)0x7fff001fefba = t498;
    *(uint8_t*)0x7fff001fefb9 = t499;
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

    // 0x1803b8b1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180054632: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180054640: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180054655: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e0ff37: push rbp
    *(uint8_t*)0x7fff001fee37 = t493;
    *(uint8_t*)0x7fff001fee36 = t494;
    *(uint8_t*)0x7fff001fee35 = t495;
    *(uint8_t*)0x7fff001fee34 = t496;
    *(uint8_t*)0x7fff001fee33 = t497;
    *(uint8_t*)0x7fff001fee32 = t498;
    *(uint8_t*)0x7fff001fee31 = t499;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e0ff52: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t500;
    *(uint8_t*)0x7fff001fed26 = t501;
    *(uint8_t*)0x7fff001fed25 = t502;
    *(uint8_t*)0x7fff001fed24 = t503;
    *(uint8_t*)0x7fff001fed23 = t504;
    *(uint8_t*)0x7fff001fed22 = t505;
    *(uint8_t*)0x7fff001fed21 = t506;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x180e0ff7e: cmp rsi, rax
    *(bytes<0>*)<sym> = t507;

    // 0x180e0ff81: adc ecx, 0
    *(bytes<0>*)<sym> = t508;

    // 0x180e0ff95: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7c48249ef34ab25;

    // 0x180e0ffa8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7c48249ef34ab26;

    // 0x180e0ffae: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2906;

    // 0x180e0ffd0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe37b7668cf2a565b;

    // 0x180e0ffd6: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2952;

    // 0x180e0ffe6: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe37b7668cf2a565c;

    // 0x180e0ffec: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2982;

    // 0x180e1000b: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x3ba8cda;

    // 0x180e10022: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v3062;

    // 0x180e10032: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xa0065387706e3d7d;

    // 0x180e10038: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x180e10047: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xa0065387706e3d7e;

    // 0x180e10050: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3124;

    // 0x180e1005c: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t516;
    *(uint8_t*)0x7fff001fed2e = t517;
    *(uint8_t*)0x7fff001fed2d = t518;
    *(uint8_t*)0x7fff001fed2c = t519;
    *(uint8_t*)0x7fff001fed2b = t520;
    *(uint8_t*)0x7fff001fed2a = t521;
    *(uint8_t*)0x7fff001fed29 = t522;
    *(uint64_t*)0x7fff001fed28 = v3139;

    // 0x180e1006d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180e10129: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t523;
    *(uint8_t*)0x7fff001fedde = t524;
    *(uint8_t*)0x7fff001feddd = t525;
    *(uint8_t*)0x7fff001feddc = t526;
    *(uint8_t*)0x7fff001feddb = t527;
    *(uint8_t*)0x7fff001fedda = t528;
    *(uint8_t*)0x7fff001fedd9 = t529;
    *(uint64_t*)0x7fff001fedd8 = v3316;

    // 0x180e10173: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t530;
    *(uint8_t*)0x7fff001fed36 = t531;
    *(uint8_t*)0x7fff001fed35 = t532;
    *(uint8_t*)0x7fff001fed34 = t533;
    *(uint8_t*)0x7fff001fed33 = t534;
    *(uint8_t*)0x7fff001fed32 = t535;
    *(uint8_t*)0x7fff001fed31 = t536;
    *(uint64_t*)0x7fff001fed30 = v3482;

    // 0x180e101ba: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t537;
    *(uint8_t*)0x7fff001fed3e = t538;
    *(uint8_t*)0x7fff001fed3d = t539;
    *(uint8_t*)0x7fff001fed3c = t540;
    *(uint8_t*)0x7fff001fed3b = t541;
    *(uint8_t*)0x7fff001fed3a = t542;
    *(uint8_t*)0x7fff001fed39 = t543;
    *(uint64_t*)0x7fff001fed38 = v3562;

    // 0x180e101c9: and eax, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x180e101cf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t545;
    *(uint8_t*)0x7fff001fedbe = t546;
    *(uint8_t*)0x7fff001fedbd = t547;
    *(uint8_t*)0x7fff001fedbc = t548;
    *(uint8_t*)0x7fff001fedbb = t549;
    *(uint8_t*)0x7fff001fedba = t550;
    *(uint8_t*)0x7fff001fedb9 = t551;
    *(uint64_t*)0x7fff001fedb8 = v3585;

    // 0x180e10246: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t552;
    *(uint8_t*)0x7fff001fed4e = t553;
    *(uint8_t*)0x7fff001fed4d = t554;
    *(uint8_t*)0x7fff001fed4c = t555;
    *(uint8_t*)0x7fff001fed4b = t556;
    *(uint8_t*)0x7fff001fed4a = t557;
    *(uint8_t*)0x7fff001fed49 = t558;
    *(uint64_t*)0x7fff001fed48 = v3720;

    // 0x180e1028c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t559;
    *(uint8_t*)0x7fff001fed56 = t560;
    *(uint8_t*)0x7fff001fed55 = t561;
    *(uint8_t*)0x7fff001fed54 = t562;
    *(uint8_t*)0x7fff001fed53 = t563;
    *(uint8_t*)0x7fff001fed52 = t564;
    *(uint8_t*)0x7fff001fed51 = t565;
    *(uint64_t*)0x7fff001fed50 = v3800;

    // 0x180e102d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t566;
    *(uint8_t*)0x7fff001fed5e = t567;
    *(uint8_t*)0x7fff001fed5d = t568;
    *(uint8_t*)0x7fff001fed5c = t569;
    *(uint8_t*)0x7fff001fed5b = t570;
    *(uint8_t*)0x7fff001fed5a = t571;
    *(uint8_t*)0x7fff001fed59 = t572;
    *(uint64_t*)0x7fff001fed58 = v3880;

    // 0x180e102dd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x180e102f0: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3930;

    // 0x180e1031c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3982;

    // 0x180e1034f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t573;
    *(uint8_t*)0x7fff001fed46 = t574;
    *(uint8_t*)0x7fff001fed45 = t575;
    *(uint8_t*)0x7fff001fed44 = t576;
    *(uint8_t*)0x7fff001fed43 = t577;
    *(uint8_t*)0x7fff001fed42 = t578;
    *(uint8_t*)0x7fff001fed41 = t579;
    *(uint64_t*)0x7fff001fed40 = v4053;

    // 0x180e1046d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4389;

    // 0x180e10481: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4422;

    // 0x180e10489: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4435;

    // 0x180e10494: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t580;
    *(uint8_t*)0x7fff001fed96 = t581;
    *(uint8_t*)0x7fff001fed95 = t582;
    *(uint8_t*)0x7fff001fed94 = t583;
    *(uint8_t*)0x7fff001fed93 = t584;
    *(uint8_t*)0x7fff001fed92 = t585;
    *(uint8_t*)0x7fff001fed91 = t586;
    *(uint64_t*)0x7fff001fed90 = v4448;

    // 0x180e104a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t587;
    *(uint8_t*)0x7fff001fed8e = t588;
    *(uint8_t*)0x7fff001fed8d = t589;
    *(uint8_t*)0x7fff001fed8c = t590;
    *(uint8_t*)0x7fff001fed8b = t591;
    *(uint8_t*)0x7fff001fed8a = t592;
    *(uint8_t*)0x7fff001fed89 = t593;
    *(uint64_t*)0x7fff001fed88 = v4461;

    // 0x180e104b0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t594;
    *(uint8_t*)0x7fff001fed86 = t595;
    *(uint8_t*)0x7fff001fed85 = t596;
    *(uint8_t*)0x7fff001fed84 = t597;
    *(uint8_t*)0x7fff001fed83 = t598;
    *(uint8_t*)0x7fff001fed82 = t599;
    *(uint8_t*)0x7fff001fed81 = t600;
    *(uint64_t*)0x7fff001fed80 = v4474;

    // 0x180e104be: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t601;
    *(uint8_t*)0x7fff001fed7e = t602;
    *(uint8_t*)0x7fff001fed7d = t603;
    *(uint8_t*)0x7fff001fed7c = t604;
    *(uint8_t*)0x7fff001fed7b = t605;
    *(uint8_t*)0x7fff001fed7a = t606;
    *(uint8_t*)0x7fff001fed79 = t607;
    *(uint64_t*)0x7fff001fed78 = v4487;

    // 0x180e104cc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t608;
    *(uint8_t*)0x7fff001fed76 = t609;
    *(uint8_t*)0x7fff001fed75 = t610;
    *(uint8_t*)0x7fff001fed74 = t611;
    *(uint8_t*)0x7fff001fed73 = t612;
    *(uint8_t*)0x7fff001fed72 = t613;
    *(uint8_t*)0x7fff001fed71 = t614;
    *(uint64_t*)0x7fff001fed70 = v4500;

    // 0x180e104e2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4517;

    // 0x180e10519: or esi, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x180e1051f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4584;

    // 0x180e10583: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180e10593: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4617;

    // 0x180e105c9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xd7;
    *(uint8_t*)0x7fff001feda6 = 0x98;
    *(uint8_t*)0x7fff001feda5 = 0x81;
    *(uint8_t*)0x7fff001feda4 = 0x85;
    *(uint64_t*)0x7fff001feda0 = v4785;

    // 0x180e1060c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4863;

    // 0x180e10672: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t616;
    *(uint8_t*)0x7fff001fee1e = t617;
    *(uint8_t*)0x7fff001fee1d = t618;
    *(uint8_t*)0x7fff001fee1c = t619;
    *(uint8_t*)0x7fff001fee1b = t620;
    *(uint8_t*)0x7fff001fee1a = t621;
    *(uint8_t*)0x7fff001fee19 = t622;
    *(uint64_t*)0x7fff001fee18 = v5012;

    // 0x180e10690: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5041;

    // 0x180e10722: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v5225;

    // 0x180e107be: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5010;

    // 0x180e107c9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t630;
    *(uint8_t*)0x7fff001fedde = t631;
    *(uint8_t*)0x7fff001feddd = t632;
    *(uint8_t*)0x7fff001feddc = t633;
    *(uint8_t*)0x7fff001feddb = t634;
    *(uint8_t*)0x7fff001fedda = t635;
    *(uint8_t*)0x7fff001fedd9 = t636;
    *(uint64_t*)0x7fff001fedd8 = v5458;

    // 0x180e108d0: mov eax, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x180e10951: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t638;
    *(uint8_t*)0x7fff001fee46 = t639;
    *(uint8_t*)0x7fff001fee45 = t640;
    *(uint8_t*)0x7fff001fee44 = t641;
    *(uint8_t*)0x7fff001fee43 = t642;
    *(uint8_t*)0x7fff001fee42 = t643;
    *(uint8_t*)0x7fff001fee41 = t644;
    *(uint64_t*)0x7fff001fee40 = v5875;

    // 0x180e10959: mov qword ptr [r13 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t645;
    *(uint8_t*)0x7fff001fee7e = t646;
    *(uint8_t*)0x7fff001fee7d = t647;
    *(uint8_t*)0x7fff001fee7c = t648;
    *(uint8_t*)0x7fff001fee7b = t649;
    *(uint8_t*)0x7fff001fee7a = t650;
    *(uint8_t*)0x7fff001fee79 = t651;
    *(uint64_t*)0x7fff001fee78 = v5888;

    // 0x180e10961: mov qword ptr [r13 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t652;
    *(uint8_t*)0x7fff001feebe = t653;
    *(uint8_t*)0x7fff001feebd = t654;
    *(uint8_t*)0x7fff001feebc = t655;
    *(uint8_t*)0x7fff001feebb = t656;
    *(uint8_t*)0x7fff001feeba = t657;
    *(uint8_t*)0x7fff001feeb9 = t658;
    *(uint64_t*)0x7fff001feeb8 = v5901;

    // 0x180e10965: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t659;
    *(uint8_t*)0x7fff001feec6 = t660;
    *(uint8_t*)0x7fff001feec5 = t661;
    *(uint8_t*)0x7fff001feec4 = t662;
    *(uint8_t*)0x7fff001feec3 = t663;
    *(uint8_t*)0x7fff001feec2 = t664;
    *(uint8_t*)0x7fff001feec1 = t665;
    *(uint64_t*)0x7fff001feec0 = v5636;

    // 0x180e1096c: mov qword ptr [r13 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t666;
    *(uint8_t*)0x7fff001feee6 = t667;
    *(uint8_t*)0x7fff001feee5 = t668;
    *(uint8_t*)0x7fff001feee4 = t669;
    *(uint8_t*)0x7fff001feee3 = t670;
    *(uint8_t*)0x7fff001feee2 = t671;
    *(uint8_t*)0x7fff001feee1 = t672;
    *(uint64_t*)0x7fff001feee0 = v5696;

    // 0x180e10973: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t673;
    *(uint8_t*)0x7fff001feefe = t674;
    *(uint8_t*)0x7fff001feefd = t675;
    *(uint8_t*)0x7fff001feefc = t676;
    *(uint8_t*)0x7fff001feefb = t677;
    *(uint8_t*)0x7fff001feefa = t678;
    *(uint8_t*)0x7fff001feef9 = t679;
    *(uint64_t*)0x7fff001feef8 = v5747;

    // 0x180e1097a: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t680;
    *(uint8_t*)0x7fff001fef0e = t681;
    *(uint8_t*)0x7fff001fef0d = t682;
    *(uint8_t*)0x7fff001fef0c = t683;
    *(uint8_t*)0x7fff001fef0b = t684;
    *(uint8_t*)0x7fff001fef0a = t685;
    *(uint8_t*)0x7fff001fef09 = t686;
    *(uint64_t*)0x7fff001fef08 = v5772;

    // 0x180e10993: movzx eax, dil
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x180e1099e: and eax, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x180e109ae: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6024;

    // 0x180e10a03: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6110;

    // 0x180e10a3a: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6163;

    // 0x180548c8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t690;
    *(uint8_t*)0x7fff001fee36 = t691;
    *(uint8_t*)0x7fff001fee35 = t692;
    *(uint8_t*)0x7fff001fee34 = t693;
    *(uint8_t*)0x7fff001fee33 = t694;
    *(uint8_t*)0x7fff001fee32 = t695;
    *(uint8_t*)0x7fff001fee31 = t696;
    *(uint64_t*)0x7fff001fee30 = v6362;

    // 0x180548cb6: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t697;

    // 0x180548cbe: and edx, edi
    *(bytes<0>*)<sym> = t698;

    // 0x180548cc9: cmp edx, eax
    *(bytes<0>*)<sym> = t699;

    // 0x180548cce: add esi, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x180548ce4: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t701;

    // 0x180548cee: and r9d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x180548cf1: add r9d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x180548d14: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb8cf04d6d249201;

    // 0x180548d1b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6543;

    // 0x180548d2f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb8cf04d6d249202;

    // 0x180548d36: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6573;

    // 0x180548d58: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6391;

    // 0x180548d62: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180548d84: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180548d90: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180548da9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t704;
    *(uint8_t*)0x7fff001fedf6 = t705;
    *(uint8_t*)0x7fff001fedf5 = t706;
    *(uint8_t*)0x7fff001fedf4 = t707;
    *(uint8_t*)0x7fff001fedf3 = t708;
    *(uint8_t*)0x7fff001fedf2 = t709;
    *(uint8_t*)0x7fff001fedf1 = t710;
    *(uint64_t*)0x7fff001fedf0 = v6752;

    // 0x180548dbc: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6781;

    // 0x180548dc8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t711;
    *(uint8_t*)0x7fff001fed5e = t712;
    *(uint8_t*)0x7fff001fed5d = t713;
    *(uint8_t*)0x7fff001fed5c = t714;
    *(uint8_t*)0x7fff001fed5b = t715;
    *(uint8_t*)0x7fff001fed5a = t716;
    *(uint8_t*)0x7fff001fed59 = t717;
    *(uint64_t*)0x7fff001fed58 = v6799;

    // 0x180548dd4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v6812;

    // 0x180548de0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t718;
    *(uint8_t*)0x7fff001fed3e = t719;
    *(uint8_t*)0x7fff001fed3d = t720;
    *(uint8_t*)0x7fff001fed3c = t721;
    *(uint8_t*)0x7fff001fed3b = t722;
    *(uint8_t*)0x7fff001fed3a = t723;
    *(uint8_t*)0x7fff001fed39 = t724;
    *(uint64_t*)0x7fff001fed38 = v6825;

    // 0x180548def: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t725;
    *(uint8_t*)0x7fff001fed2e = t726;
    *(uint8_t*)0x7fff001fed2d = t727;
    *(uint8_t*)0x7fff001fed2c = t728;
    *(uint8_t*)0x7fff001fed2b = t729;
    *(uint8_t*)0x7fff001fed2a = t730;
    *(uint8_t*)0x7fff001fed29 = t731;
    *(uint64_t*)0x7fff001fed28 = v6838;

    // 0x180548dfe: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t732;
    *(uint8_t*)0x7fff001fed46 = t733;
    *(uint8_t*)0x7fff001fed45 = t734;
    *(uint8_t*)0x7fff001fed44 = t735;
    *(uint8_t*)0x7fff001fed43 = t736;
    *(uint8_t*)0x7fff001fed42 = t737;
    *(uint8_t*)0x7fff001fed41 = t738;
    *(uint64_t*)0x7fff001fed40 = v6851;

    // 0x180548e0d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t739;
    *(uint8_t*)0x7fff001fedde = t740;
    *(uint8_t*)0x7fff001feddd = t741;
    *(uint8_t*)0x7fff001feddc = t742;
    *(uint8_t*)0x7fff001feddb = t743;
    *(uint8_t*)0x7fff001fedda = t744;
    *(uint8_t*)0x7fff001fedd9 = t745;
    *(uint64_t*)0x7fff001fedd8 = v6864;

    // 0x180548e19: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v6877;

    // 0x180548e25: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t746;
    *(uint8_t*)0x7fff001fedfe = t747;
    *(uint8_t*)0x7fff001fedfd = t748;
    *(uint8_t*)0x7fff001fedfc = t749;
    *(uint8_t*)0x7fff001fedfb = t750;
    *(uint8_t*)0x7fff001fedfa = t751;
    *(uint8_t*)0x7fff001fedf9 = t752;
    *(uint64_t*)0x7fff001fedf8 = v6890;

    // 0x180548e31: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v6903;

    // 0x180548e40: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t753;
    *(uint8_t*)0x7fff001fed36 = t754;
    *(uint8_t*)0x7fff001fed35 = t755;
    *(uint8_t*)0x7fff001fed34 = t756;
    *(uint8_t*)0x7fff001fed33 = t757;
    *(uint8_t*)0x7fff001fed32 = t758;
    *(uint8_t*)0x7fff001fed31 = t759;
    *(uint64_t*)0x7fff001fed30 = v6916;

    // 0x180548e47: mov qword ptr [r9 + rdx], r15
    *(uint8_t*)0x1eff = 0xff;
    *(uint8_t*)0x1efe = 0xff;
    *(uint8_t*)0x1efd = 0xff;
    *(uint8_t*)0x1efc = 0xff;
    *(uint8_t*)0x1efb = 0xff;
    *(uint8_t*)0x1efa = 0xff;
    *(uint8_t*)0x1ef9 = 0xff;
    *(uint64_t*)0x1ef8 = v6781;

    // 0x180548e62: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xbfb7f858ee78b6a7;

    // 0x180548e68: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180548e75: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xbfb7f858ee78b6a8;

    // 0x180548ed9: cmp rax, r9
    *(bytes<0>*)<sym> = 0x56e04d7bde223e40;

    // 0x180548f1f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x67;
    *(uint8_t*)0x7fff001fedbe = 0x69;
    *(uint8_t*)0x7fff001fedbd = 0x66;
    *(uint8_t*)0x7fff001fedbc = 0x38;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0xf9;
    *(uint8_t*)0x7fff001fedb9 = 0xeb;
    *(uint64_t*)0x7fff001fedb8 = v7136;

    // 0x180548f53: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7089;

    // 0x180548fd6: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v5958;

    // 0x18054900c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t760;
    *(uint8_t*)0x7fff001fed66 = t761;
    *(uint8_t*)0x7fff001fed65 = t762;
    *(uint8_t*)0x7fff001fed64 = t763;
    *(uint8_t*)0x7fff001fed63 = t764;
    *(uint8_t*)0x7fff001fed62 = t765;
    *(uint8_t*)0x7fff001fed61 = t766;
    *(uint64_t*)0x7fff001fed60 = v7285;

    // 0x180549056: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7091;

    // 0x180549065: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t767;
    *(uint8_t*)0x7fff001fed4e = t768;
    *(uint8_t*)0x7fff001fed4d = t769;
    *(uint8_t*)0x7fff001fed4c = t770;
    *(uint8_t*)0x7fff001fed4b = t771;
    *(uint8_t*)0x7fff001fed4a = t772;
    *(uint8_t*)0x7fff001fed49 = t773;
    *(uint64_t*)0x7fff001fed48 = v7526;

    // 0x1805490bc: cmp r12, rax
    *(bytes<0>*)<sym> = t774;

    // 0x1805490c7: and eax, r15d
    *(bytes<0>*)<sym> = t775;

    // 0x1805490cd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t776;
    *(uint8_t*)0x7fff001fee06 = t777;
    *(uint8_t*)0x7fff001fee05 = t778;
    *(uint8_t*)0x7fff001fee04 = t779;
    *(uint8_t*)0x7fff001fee03 = t780;
    *(uint8_t*)0x7fff001fee02 = t781;
    *(uint8_t*)0x7fff001fee01 = t782;
    *(uint64_t*)0x7fff001fee00 = v7643;

    // 0x18054919c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7877;

    // 0x1805491d4: mov dword ptr [r13 + rcx], r8d
    *(uint8_t*)0x7fff001feda3 = 0xb;
    *(uint8_t*)0x7fff001feda2 = 0x5;
    *(uint8_t*)0x7fff001feda1 = 0xfc;
    *(uint32_t*)0x7fff001feda0 = 0xb05fcc8;

    // 0x1805491f2: cmp r12, rax
    *(bytes<0>*)<sym> = t783;

    // 0x180549235: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8046;

    // 0x180549243: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t784;
    *(uint8_t*)0x7fff001fed56 = t785;
    *(uint8_t*)0x7fff001fed55 = t786;
    *(uint8_t*)0x7fff001fed54 = t787;
    *(uint8_t*)0x7fff001fed53 = t788;
    *(uint8_t*)0x7fff001fed52 = t789;
    *(uint8_t*)0x7fff001fed51 = t790;
    *(uint64_t*)0x7fff001fed50 = v8075;

    // 0x1805492fe: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe;
    *(uint8_t*)0x7fff001fed7e = 0x84;
    *(uint8_t*)0x7fff001fed7d = 0x5;
    *(uint8_t*)0x7fff001fed7c = 0x8d;
    *(uint8_t*)0x7fff001fed7b = 0xf7;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0x4a;
    *(uint64_t*)0x7fff001fed78 = v8288;

    // 0x18054931f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xde;
    *(uint8_t*)0x7fff001fed76 = 0x3b;
    *(uint8_t*)0x7fff001fed75 = 0x43;
    *(uint8_t*)0x7fff001fed74 = 0xf8;
    *(uint8_t*)0x7fff001fed73 = 0xa6;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0xd4;
    *(uint64_t*)0x7fff001fed70 = v8328;

    // 0x18054932f: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x180549351: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8394;

    // 0x1805493a6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xc1;
    *(uint8_t*)0x7fff001fed86 = 0xbe;
    *(uint8_t*)0x7fff001fed85 = 0x3e;
    *(uint8_t*)0x7fff001fed84 = 0xa5;
    *(uint8_t*)0x7fff001fed83 = 0x64;
    *(uint8_t*)0x7fff001fed82 = 0xb0;
    *(uint8_t*)0x7fff001fed81 = 0xa0;
    *(uint64_t*)0x7fff001fed80 = v8498;

    // 0x1805493dd: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8562;

    // 0x1805493ee: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xb6;
    *(uint8_t*)0x7fff001fed8e = 0xe0;
    *(uint8_t*)0x7fff001fed8d = 0x62;
    *(uint8_t*)0x7fff001fed8c = 0xb7;
    *(uint8_t*)0x7fff001fed8b = 0xcc;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v8591;

    // 0x180549435: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xd7;
    *(uint8_t*)0x7fff001fed6e = 0x98;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x85;
    *(uint8_t*)0x7fff001fed6b = 0xb;
    *(uint8_t*)0x7fff001fed6a = 0x5;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v7996;

    // 0x180549452: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8725;

    // 0x180549465: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffff850b05fcc8;

    // 0x18054946b: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x7af4fa0337;

    // 0x180549566: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805495c7: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t791;
    *(uint8_t*)0x7fff001fee0e = t792;
    *(uint8_t*)0x7fff001fee0d = t793;
    *(uint8_t*)0x7fff001fee0c = t794;
    *(uint8_t*)0x7fff001fee0b = t795;
    *(uint8_t*)0x7fff001fee0a = t796;
    *(uint8_t*)0x7fff001fee09 = t797;
    *(uint64_t*)0x7fff001fee08 = v9217;

    // 0x1805495ec: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9248;

    // 0x180549776: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t798;
    *(uint8_t*)0x7fff001fee1e = t799;
    *(uint8_t*)0x7fff001fee1d = t800;
    *(uint8_t*)0x7fff001fee1c = t801;
    *(uint8_t*)0x7fff001fee1b = t780;
    *(uint8_t*)0x7fff001fee1a = t781;
    *(uint8_t*)0x7fff001fee19 = t782;
    *(uint64_t*)0x7fff001fee18 = v9729;

    // 0x1805497b2: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9693;

    // 0x180549819: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t802;
    *(uint8_t*)0x7fff001fedfe = t803;
    *(uint8_t*)0x7fff001fedfd = t804;
    *(uint8_t*)0x7fff001fedfc = t805;
    *(uint8_t*)0x7fff001fedfb = t806;
    *(uint8_t*)0x7fff001fedfa = t807;
    *(uint8_t*)0x7fff001fedf9 = t808;
    *(uint64_t*)0x7fff001fedf8 = v9946;

    // 0x180549841: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t809;
    *(uint8_t*)0x7fff001fee16 = t810;
    *(uint8_t*)0x7fff001fee15 = t811;
    *(uint8_t*)0x7fff001fee14 = t812;
    *(uint8_t*)0x7fff001fee13 = t813;
    *(uint8_t*)0x7fff001fee12 = t814;
    *(uint8_t*)0x7fff001fee11 = t815;
    *(uint64_t*)0x7fff001fee10 = v9985;

    // 0x180549849: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t809;
    *(uint8_t*)0x7fff001fee46 = t810;
    *(uint8_t*)0x7fff001fee45 = t811;
    *(uint8_t*)0x7fff001fee44 = t812;
    *(uint8_t*)0x7fff001fee43 = t813;
    *(uint8_t*)0x7fff001fee42 = t814;
    *(uint8_t*)0x7fff001fee41 = t815;
    *(uint64_t*)0x7fff001fee40 = v9985;

    // 0x18054984c: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t816;
    *(uint8_t*)0x7fff001fee7e = t817;
    *(uint8_t*)0x7fff001fee7d = t818;
    *(uint8_t*)0x7fff001fee7c = t819;
    *(uint8_t*)0x7fff001fee7b = t820;
    *(uint8_t*)0x7fff001fee7a = t821;
    *(uint8_t*)0x7fff001fee79 = t822;
    *(uint64_t*)0x7fff001fee78 = v9477;

    // 0x180549850: mov qword ptr [rdi + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t823;
    *(uint8_t*)0x7fff001feebe = t824;
    *(uint8_t*)0x7fff001feebd = t825;
    *(uint8_t*)0x7fff001feebc = t826;
    *(uint8_t*)0x7fff001feebb = t827;
    *(uint8_t*)0x7fff001feeba = t828;
    *(uint8_t*)0x7fff001feeb9 = t829;
    *(uint64_t*)0x7fff001feeb8 = v9707;

    // 0x180549854: mov qword ptr [rdi + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t830;
    *(uint8_t*)0x7fff001feec6 = t831;
    *(uint8_t*)0x7fff001feec5 = t832;
    *(uint8_t*)0x7fff001feec4 = t833;
    *(uint8_t*)0x7fff001feec3 = t834;
    *(uint8_t*)0x7fff001feec2 = t835;
    *(uint8_t*)0x7fff001feec1 = t836;
    *(uint64_t*)0x7fff001feec0 = v9859;

    // 0x18054985b: mov qword ptr [rdi + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9931;

    // 0x180549937: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10271;

    // 0x18054998c: mov qword ptr [rdx + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t837;
    *(uint8_t*)0x7fff001fef0e = t838;
    *(uint8_t*)0x7fff001fef0d = t839;
    *(uint8_t*)0x7fff001fef0c = t840;
    *(uint8_t*)0x7fff001fef0b = t841;
    *(uint8_t*)0x7fff001fef0a = t842;
    *(uint8_t*)0x7fff001fef09 = t843;
    *(uint64_t*)0x7fff001fef08 = v10358;

    // 0x1805499c0: mov qword ptr [rdx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t844;
    *(uint8_t*)0x7fff001fefb6 = t845;
    *(uint8_t*)0x7fff001fefb5 = t846;
    *(uint8_t*)0x7fff001fefb4 = t847;
    *(uint8_t*)0x7fff001fefb3 = t848;
    *(uint8_t*)0x7fff001fefb2 = t849;
    *(uint8_t*)0x7fff001fefb1 = t850;
    *(uint64_t*)0x7fff001fefb0 = v10432;

    // 0x1805499e4: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t851;
    *(uint8_t*)0x7fff001fefde = t852;
    *(uint8_t*)0x7fff001fefdd = t853;
    *(uint8_t*)0x7fff001fefdc = t854;
    *(uint8_t*)0x7fff001fefdb = t855;
    *(uint8_t*)0x7fff001fefda = t856;
    *(uint8_t*)0x7fff001fefd9 = t857;
    *(uint64_t*)0x7fff001fefd8 = v10487;

    // 0x1805499ff: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t858;
    *(uint8_t*)0x7fff001fefe6 = t859;
    *(uint8_t*)0x7fff001fefe5 = t860;
    *(uint8_t*)0x7fff001fefe4 = t861;
    *(uint8_t*)0x7fff001fefe3 = t862;
    *(uint8_t*)0x7fff001fefe2 = t863;
    *(uint8_t*)0x7fff001fefe1 = t864;
    *(uint64_t*)0x7fff001fefe0 = v10516;

    // 0x1803f3af6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f3afb;

    // 0x1803f3b03: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3b08;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t865;
    *(uint8_t*)0x7fff001feff6 = t866;
    *(uint8_t*)0x7fff001feff5 = t867;
    *(uint8_t*)0x7fff001feff4 = t868;
    *(uint8_t*)0x7fff001feff3 = t869;
    *(uint8_t*)0x7fff001feff2 = t870;
    *(uint8_t*)0x7fff001feff1 = t871;
    *(uint64_t*)0x7fff001feff0 = v10665;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t872;
    *(uint8_t*)0x7fff001fefee = t873;
    *(uint8_t*)0x7fff001fefed = t874;
    *(uint8_t*)0x7fff001fefec = t875;
    *(uint8_t*)0x7fff001fefeb = t876;
    *(uint8_t*)0x7fff001fefea = t877;
    *(uint8_t*)0x7fff001fefe9 = t878;
    *(uint64_t*)0x7fff001fefe8 = v10669;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t879;
    *(uint8_t*)0x7fff001fefe6 = t880;
    *(uint8_t*)0x7fff001fefe5 = t881;
    *(uint8_t*)0x7fff001fefe4 = t882;
    *(uint8_t*)0x7fff001fefe3 = t883;
    *(uint8_t*)0x7fff001fefe2 = t884;
    *(uint8_t*)0x7fff001fefe1 = t885;
    *(uint64_t*)0x7fff001fefe0 = v10685;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t886;
    *(uint8_t*)0x7fff001fefde = t887;
    *(uint8_t*)0x7fff001fefdd = t888;
    *(uint8_t*)0x7fff001fefdc = t889;
    *(uint8_t*)0x7fff001fefdb = t890;
    *(uint8_t*)0x7fff001fefda = t891;
    *(uint8_t*)0x7fff001fefd9 = t892;
    *(uint64_t*)0x7fff001fefd8 = v10643;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t893;
    *(uint8_t*)0x7fff001fefd6 = t894;
    *(uint8_t*)0x7fff001fefd5 = t895;
    *(uint8_t*)0x7fff001fefd4 = t896;
    *(uint8_t*)0x7fff001fefd3 = t897;
    *(uint8_t*)0x7fff001fefd2 = t898;
    *(uint8_t*)0x7fff001fefd1 = t899;
    *(uint64_t*)0x7fff001fefd0 = v10677;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t900;
    *(uint8_t*)0x7fff001fefa6 = t901;
    *(uint8_t*)0x7fff001fefa5 = t902;
    *(uint8_t*)0x7fff001fefa4 = t903;
    *(uint8_t*)0x7fff001fefa3 = t904;
    *(uint8_t*)0x7fff001fefa2 = t905;
    *(uint8_t*)0x7fff001fefa1 = t906;
    *(uint64_t*)0x7fff001fefa0 = v10824;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t907;
    *(uint8_t*)0x7fff001fef9e = t908;
    *(uint8_t*)0x7fff001fef9d = t909;
    *(uint8_t*)0x7fff001fef9c = t910;
    *(uint8_t*)0x7fff001fef9b = t911;
    *(uint8_t*)0x7fff001fef9a = t912;
    *(uint8_t*)0x7fff001fef99 = t913;
    *(uint64_t*)0x7fff001fef98 = v10789;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10878;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t914;
```
