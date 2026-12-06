# Devirtualized pseudocode — chain bdll_1803f8edd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f8edd` |
| seed | `0xe97d05275c99d93e` |
| insns_emulated | `3324` |
| expected_insns | `605` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8ff20a450654ee72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 642 |
| raw mem_writes | 6159 |
| stmts after lifting | 1683 |
| constant-only writes before fold | 912 |
| constant-only writes after fold  | 912 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 460 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x8ff20a450654da20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x20835ea651ece96a
   rsp = 0x7fff001fef18
   rip = 0x8ff20a450654ee74
```

## CSE common sub-expressions

```
    t1 = (v2987 ^ v2985)
    t2 = (v2991 * v2985)
    t3 = (v3002 >> 0x3c)
    t4 = (v3011 >> 0x20)
    t5 = (v3013 >> (zext<64>(extract<7:0>(v3004)) & 0x3f))
    t6 = (v3020 ^ v2998)
    t7 = (v3036 ^ v3034)
    t8 = (v3038 * v3034)
    t9 = (v3049 >> 0x3c)
   t10 = (v3058 >> 0x20)
   t11 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
   t12 = (v3027 * v2985)
   t13 = (v3067 ^ v3045)
   t14 = (v3078 * v3034)
   t15 = (v3074 ^ v3085)
   t16 = (v3098 ^ v3096)
   t17 = (v3102 * v3096)
   t18 = (v3113 >> 0x3c)
   t19 = (v3122 >> 0x20)
   t20 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t21 = (v3138 + v3089)
   t22 = (v3131 ^ v3109)
   t23 = (v3148 * v3096)
   t24 = (v3155 ^ v3085)
   t25 = (v3166 ^ v3159)
   t26 = (v3177 ^ v3175)
   t27 = (v3190 * v3175)
   t28 = (v3201 >> 0x3c)
   t29 = (v3210 >> 0x20)
   t30 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t31 = (v3219 ^ v3197)
   t32 = (v3226 * v3175)
   t33 = (v3237 ^ v3085)
   t34 = (v3248 ^ v3241)
   t35 = (v3250 | v3168)
   t36 = concat(0x0, ((v3269 == 1) ? 0x1 : 0x0))
   t37 = (v3275 ^ v3273)
   t38 = (v3277 * v3273)
   t39 = (v3288 >> 0x3c)
   t40 = (v3297 >> 0x20)
   t41 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t42 = (v3306 ^ v3284)
   t43 = (v3313 * v3273)
   t44 = (v3320 ^ v3085)
   t45 = concat(0x0, ((v3346 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3352)
   t47 = (v3353 * v3140)
   t48 = (v3385 ^ v3383)
   t49 = (v3387 * v3383)
   t50 = (v3398 >> 0x3c)
   t51 = (v3407 >> 0x20)
   t52 = (v3409 >> (zext<64>(extract<7:0>(v3400)) & 0x3f))
   t53 = (v3416 ^ v3394)
   t54 = (v3432 ^ v3430)
   t55 = (v3434 * v3430)
   t56 = (v3445 >> 0x3c)
   t57 = (v3454 >> 0x20)
   t58 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t59 = (v3423 * v3383)
   t60 = (v3463 ^ v3441)
   t61 = (v3474 * v3430)
   t62 = (v3470 ^ v3481)
   t63 = (v3494 ^ v3492)
   t64 = (v3496 * v3492)
   t65 = (v3507 >> 0x3c)
   t66 = (v3516 >> 0x20)
   t67 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t68 = (v3532 ^ v3485)
   t69 = (v3525 ^ v3503)
   t70 = (v3541 * v3492)
   t71 = (v3548 ^ v3481)
   t72 = (v3559 ^ v3552)
   t73 = (v3590 - v3360)
   t74 = (v3561 | v3534)
   t75 = concat(extract<63:8>(v3604), ((v3609 == 1) ? 0x1 : 0x0))
   t76 = (v3615 ^ v3613)
   t77 = (v3628 * v3613)
   t78 = (v3639 >> 0x3c)
   t79 = (v3650 >> 0x20)
   t80 = (v3652 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
   t81 = (v3659 ^ v3635)
   t82 = (v3666 * v3613)
   t83 = concat(0x0, (0x1 & ((v3609 == 1) ? 0x1 : 0x0)))
   t84 = (v3673 ^ v3481)
   t85 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3797)
   t87 = zext<?>(v3800)
   t88 = (v3348 ^ v3821)
   t89 = (v3823 * v3821)
   t90 = (v3834 >> 0x3c)
   t91 = (v3843 >> 0x20)
   t92 = (v3845 >> (zext<64>(extract<7:0>(v3836)) & 0x3f))
   t93 = (v3852 ^ v3830)
   t94 = (v3859 * v3821)
   t95 = (v3866 ^ v3481)
   t96 = (v3600 + v3360)
   t97 = (v3896 - v3888)
   t98 = (v3906 + v3898)
   t99 = (v3908 * v3808)
  t100 = (v3916 + v3888)
  t101 = (v4144 - v3960)
  t102 = (v4357 - v4146)
  t103 = (v4359 - v4169)
  t104 = (v4428 + v4380)
  t105 = (v4598 + v4367)
  t106 = (v4608 - v4600)
  t107 = (v4872 - v4146)
  t108 = (v4874 - v4169)
  t109 = (v4890 - v4631)
  t110 = (v4906 + v4898)
  t111 = (v4600 + v3712)
  t112 = (v4916 + v4631)
  t113 = (v4924 + v4936)
  t114 = (v5029 ^ v5031)
  t115 = (v5040 - v5033)
  t116 = (v5031 ^ v5021)
  t117 = (v5054 - v5033)
  t118 = (v5069 + v5095)
  t119 = (v5085 - v5095)
  t120 = (v5163 | v3801)
  t121 = (v5207 * v5165)
  t122 = (v5219 + v5215)
  t123 = (v5215 - v5229)
  t124 = (v5241 + v5233)
  t125 = (v5263 + v5255)
  t126 = (v5284 - v5286)
  t127 = (v5277 | v5165)
  t128 = (v5310 * v5288)
  t129 = (v5319 + v5286)
  t130 = (v5487 + v3870)
  t131 = (v5489 * v3801)
  t132 = (v4865 - v5497)
  t133 = (v5503 - v5501)
  t134 = (v5519 + v5511)
  t135 = (v5529 + v5497)
  t136 = (v5545 + v5537)
  t137 = (v5578 * v5165)
  t138 = (v5255 - v5273)
  t139 = (v5592 + v5584)
  t140 = (v5594 + 0x31256)
  t141 = (v5580 + v5501)
  t142 = (v5614 + v5229)
  t143 = (v5630 + v5273)
  t144 = (v5654 + v5646)
  t145 = (v5656 + v4946)
  t146 = (v5890 * v5888)
  t147 = (v5896 >> 0x20)
  t148 = (v5905 >> 0x3c)
  t149 = (v5898 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
  t150 = (v5914 ^ v5892)
  t151 = (v5925 * v5888)
  t152 = (v5932 ^ v5882)
  t153 = (v5969 * v5936)
  t154 = -(v5971)
  t155 = (v5987 * v5936)
  t156 = -(v5989)
  t157 = (v5886 * v5936)
  t158 = -(v6022)
  t159 = (v6034 * v5936)
  t160 = (v6040 ^ v5882)
  t161 = (v6042 ^ v6036)
  t162 = (v5921 * v5936)
  t163 = (v6060 - v6056)
  t164 = extract<63:56>(v2059)
  t165 = extract<55:48>(v2059)
  t166 = extract<47:40>(v2059)
  t167 = extract<39:32>(v2059)
  t168 = extract<31:24>(v2059)
  t169 = extract<23:16>(v2059)
  t170 = extract<15:8>(v2059)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2049)
  t193 = extract<55:48>(v2049)
  t194 = extract<47:40>(v2049)
  t195 = extract<39:32>(v2049)
  t196 = extract<31:24>(v2049)
  t197 = extract<23:16>(v2049)
  t198 = extract<15:8>(v2049)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2247)
  t221 = extract<55:48>(v2247)
  t222 = extract<47:40>(v2247)
  t223 = extract<39:32>(v2247)
  t224 = extract<31:24>(v2247)
  t225 = extract<23:16>(v2247)
  t226 = extract<15:8>(v2247)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v3100)
  t249 = extract<55:48>(v3100)
  t250 = extract<47:40>(v3100)
  t251 = extract<39:32>(v3100)
  t252 = extract<31:24>(v3100)
  t253 = extract<23:16>(v3100)
  t254 = extract<15:8>(v3100)
  t255 = (v3324 - v3331)
  t256 = (extract<31:0>(v3350) & extract<31:0>(v3271))
  t257 = extract<63:56>(v3348)
  t258 = extract<55:48>(v3348)
  t259 = extract<47:40>(v3348)
  t260 = extract<39:32>(v3348)
  t261 = extract<31:24>(v3348)
  t262 = extract<23:16>(v3348)
  t263 = extract<15:8>(v3348)
  t264 = (v3684 - v3691)
  t265 = extract<63:56>(v3738)
  t266 = extract<55:48>(v3738)
  t267 = extract<47:40>(v3738)
  t268 = extract<39:32>(v3738)
  t269 = extract<31:24>(v3738)
  t270 = extract<23:16>(v3738)
  t271 = extract<15:8>(v3738)
  t272 = extract<63:56>(v3751)
  t273 = extract<55:48>(v3751)
  t274 = extract<47:40>(v3751)
  t275 = extract<39:32>(v3751)
  t276 = extract<31:24>(v3751)
  t277 = extract<23:16>(v3751)
  t278 = extract<15:8>(v3751)
  t279 = (0x1 & ((v3609 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v3796)
  t281 = (extract<31:0>(v3794) & v3797)
  t282 = extract<63:56>(v3801)
  t283 = extract<55:48>(v3801)
  t284 = extract<47:40>(v3801)
  t285 = extract<39:32>(v3801)
  t286 = extract<31:24>(v3800)
  t287 = extract<23:16>(v3800)
  t288 = extract<15:8>(v3800)
  t289 = extract<63:56>(v3870)
  t290 = extract<55:48>(v3870)
  t291 = extract<47:40>(v3870)
  t292 = extract<39:32>(v3870)
  t293 = extract<31:24>(v3870)
  t294 = extract<23:16>(v3870)
  t295 = extract<15:8>(v3870)
  t296 = extract<63:56>(v4146)
  t297 = extract<55:48>(v4146)
  t298 = extract<47:40>(v4146)
  t299 = extract<39:32>(v4146)
  t300 = extract<31:24>(v4146)
  t301 = extract<23:16>(v4146)
  t302 = extract<15:8>(v4146)
  t303 = extract<63:56>(v4946)
  t304 = extract<55:48>(v4946)
  t305 = extract<47:40>(v4946)
  t306 = extract<39:32>(v4946)
  t307 = extract<31:24>(v4946)
  t308 = extract<23:16>(v4946)
  t309 = extract<15:8>(v4946)
  t310 = extract<63:56>(v5119)
  t311 = extract<55:48>(v5119)
  t312 = extract<47:40>(v5119)
  t313 = extract<39:32>(v5119)
  t314 = extract<31:24>(v5119)
  t315 = extract<23:16>(v5119)
  t316 = extract<15:8>(v5119)
  t317 = extract<63:56>(v5165)
  t318 = extract<55:48>(v5165)
  t319 = extract<47:40>(v5165)
  t320 = extract<39:32>(v5165)
  t321 = extract<31:24>(v5165)
  t322 = extract<23:16>(v5165)
  t323 = extract<15:8>(v5165)
  t324 = extract<63:56>(v5323)
  t325 = extract<55:48>(v5323)
  t326 = extract<47:40>(v5323)
  t327 = extract<39:32>(v5323)
  t328 = extract<31:24>(v5323)
  t329 = extract<23:16>(v5323)
  t330 = extract<15:8>(v5323)
  t331 = extract<63:56>(v5559)
  t332 = extract<55:48>(v5559)
  t333 = extract<47:40>(v5559)
  t334 = extract<39:32>(v5559)
  t335 = extract<31:24>(v5559)
  t336 = extract<23:16>(v5559)
  t337 = extract<15:8>(v5559)
  t338 = extract<63:56>(v5722)
  t339 = extract<55:48>(v5722)
  t340 = extract<47:40>(v5722)
  t341 = extract<39:32>(v5722)
  t342 = extract<31:24>(v5722)
  t343 = extract<23:16>(v5722)
  t344 = extract<15:8>(v5722)
  t345 = extract<63:56>(v5726)
  t346 = extract<55:48>(v5726)
  t347 = extract<47:40>(v5726)
  t348 = extract<39:32>(v5726)
  t349 = extract<31:24>(v5726)
  t350 = extract<23:16>(v5726)
  t351 = extract<15:8>(v5726)
  t352 = extract<63:56>(v5746)
  t353 = extract<55:48>(v5746)
  t354 = extract<47:40>(v5746)
  t355 = extract<39:32>(v5746)
  t356 = extract<31:24>(v5746)
  t357 = extract<23:16>(v5746)
  t358 = extract<15:8>(v5746)
  t359 = extract<63:56>(v5742)
  t360 = extract<55:48>(v5742)
  t361 = extract<47:40>(v5742)
  t362 = extract<39:32>(v5742)
  t363 = extract<31:24>(v5742)
  t364 = extract<23:16>(v5742)
  t365 = extract<15:8>(v5742)
  t366 = extract<63:56>(v5700)
  t367 = extract<55:48>(v5700)
  t368 = extract<47:40>(v5700)
  t369 = extract<39:32>(v5700)
  t370 = extract<31:24>(v5700)
  t371 = extract<23:16>(v5700)
  t372 = extract<15:8>(v5700)
  t373 = extract<63:56>(v5756)
  t374 = extract<55:48>(v5756)
  t375 = extract<47:40>(v5756)
  t376 = extract<39:32>(v5756)
  t377 = extract<31:24>(v5756)
  t378 = extract<23:16>(v5756)
  t379 = extract<15:8>(v5756)
  t380 = extract<63:56>(v5734)
  t381 = extract<55:48>(v5734)
  t382 = extract<47:40>(v5734)
  t383 = extract<39:32>(v5734)
  t384 = extract<31:24>(v5734)
  t385 = extract<23:16>(v5734)
  t386 = extract<15:8>(v5734)
  t387 = extract<63:56>(v6005)
  t388 = extract<55:48>(v6005)
  t389 = extract<47:40>(v6005)
  t390 = extract<39:32>(v6005)
  t391 = extract<31:24>(v6005)
  t392 = extract<23:16>(v6005)
  t393 = extract<15:8>(v6005)
  t394 = extract<63:56>(v6056)
  t395 = extract<55:48>(v6056)
  t396 = extract<47:40>(v6056)
  t397 = extract<39:32>(v6056)
  t398 = extract<31:24>(v6056)
  t399 = extract<23:16>(v6056)
  t400 = extract<15:8>(v6056)
  t401 = extract<7:0>(v6073)
  t402 = (0x2 * extract<7:0>(v6073))
  t403 = (0x3 * extract<7:0>(v6073))
  t404 = (0x4 * extract<7:0>(v6073))
  t405 = (0x5 * extract<7:0>(v6073))
  t406 = (0x6 * extract<7:0>(v6073))
  t407 = (0x7 * extract<7:0>(v6073))
  t408 = (0x8 * extract<7:0>(v6073))
  t409 = (0x9 * extract<7:0>(v6073))
  t410 = (0xa * extract<7:0>(v6073))
  t411 = (0xb * extract<7:0>(v6073))
  t412 = (0xc * extract<7:0>(v6073))
  t413 = (0xd * extract<7:0>(v6073))
  t414 = (0xe * extract<7:0>(v6073))
  t415 = (0xf * extract<7:0>(v6073))
  t416 = (0x10 * extract<7:0>(v6073))
  t417 = (0x11 * extract<7:0>(v6073))
  t418 = (0x12 * extract<7:0>(v6073))
  t419 = (0x13 * extract<7:0>(v6073))
  t420 = (0x14 * extract<7:0>(v6073))
  t421 = (0x15 * extract<7:0>(v6073))
  t422 = (0x16 * extract<7:0>(v6073))
  t423 = (0x17 * extract<7:0>(v6073))
  t424 = (0x18 * extract<7:0>(v6073))
  t425 = (0x19 * extract<7:0>(v6073))
  t426 = (0x1a * extract<7:0>(v6073))
  t427 = (0x1b * extract<7:0>(v6073))
  t428 = (0x1c * extract<7:0>(v6073))
  t429 = (0x1d * extract<7:0>(v6073))
  t430 = (0x1e * extract<7:0>(v6073))
  t431 = (0x1f * extract<7:0>(v6073))
  t432 = (0x20 * extract<7:0>(v6073))
  t433 = (0x21 * extract<7:0>(v6073))
  t434 = (0x22 * extract<7:0>(v6073))
  t435 = (0x23 * extract<7:0>(v6073))
  t436 = (0x24 * extract<7:0>(v6073))
  t437 = (0x25 * extract<7:0>(v6073))
  t438 = (0x26 * extract<7:0>(v6073))
  t439 = (0x27 * extract<7:0>(v6073))
  t440 = (0x28 * extract<7:0>(v6073))
  t441 = (0x29 * extract<7:0>(v6073))
  t442 = (0x2a * extract<7:0>(v6073))
  t443 = (0x2b * extract<7:0>(v6073))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18176f03c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18166d12d: mov rbp, rsp
    rbp = v2783;

    // 0x18166d137: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18166d13f: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x18166d195: imul rdi, rax
    rdi = v2882;

    // 0x18166d1c1: mov rax, r8
    rax = v2933;

    // 0x18166d1c8: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18166d1fa: mov rdi, r9
    rdi = v2948;

    // 0x18166d1fd: mov rbx, r9
    rbx = v2948;

    // 0x18166d200: xor rdi, r8
    rdi = t1;

    // 0x18166d203: imul rdi, r8
    rdi = t2;

    // 0x18166d207: mov rcx, rdi
    rcx = v2998;

    // 0x18166d20a: shr rcx, 0x3c
    rcx = t3;

    // 0x18166d20e: mov r9, rdi
    r9 = v2998;

    // 0x18166d211: shr r9, 0x20
    r9 = t4;

    // 0x18166d215: shr r9, cl
    r9 = t5;

    // 0x18166d218: xor r9, rdi
    r9 = t6;

    // 0x18166d225: mov r11, rbx
    r11 = v2989;

    // 0x18166d228: xor r11, r10
    r11 = t7;

    // 0x18166d22b: imul r11, r10
    r11 = t8;

    // 0x18166d22f: mov rcx, r11
    rcx = v3045;

    // 0x18166d232: shr rcx, 0x3c
    rcx = t9;

    // 0x18166d236: mov rdi, r11
    rdi = v3045;

    // 0x18166d239: shr rdi, 0x20
    rdi = t10;

    // 0x18166d23d: shr rdi, cl
    rdi = t11;

    // 0x18166d240: imul r9, r8
    r9 = t12;

    // 0x18166d244: xor rdi, r11
    rdi = t13;

    // 0x18166d247: imul rdi, r10
    rdi = t14;

    // 0x18166d24b: xor r9, rdi
    r9 = t15;

    // 0x18166d258: mov r11, rbx
    r11 = v2989;

    // 0x18166d25b: mov r15, rbx
    r15 = v2989;

    // 0x18166d25e: xor r11, r10
    r11 = t16;

    // 0x18166d261: imul r11, r10
    r11 = t17;

    // 0x18166d265: mov rcx, r11
    rcx = v3109;

    // 0x18166d268: shr rcx, 0x3c
    rcx = t18;

    // 0x18166d26c: mov rbx, r11
    rbx = v3109;

    // 0x18166d26f: shr rbx, 0x20
    rbx = t19;

    // 0x18166d273: shr rbx, cl
    rbx = t20;

    // 0x18166d280: add r8, r9
    r8 = t21;

    // 0x18166d283: xor rbx, r11
    rbx = t22;

    // 0x18166d286: imul rbx, r10
    rbx = t23;

    // 0x18166d28a: xor rbx, rdi
    rbx = t24;

    // 0x18166d297: xor r9, rbx
    r9 = t25;

    // 0x18166d2a4: mov r11, r15
    r11 = v3100;

    // 0x18166d2ae: xor r11, r10
    r11 = t26;

    // 0x18166d2b1: imul r11, r10
    r11 = t27;

    // 0x18166d2b5: mov rcx, r11
    rcx = v3197;

    // 0x18166d2b8: shr rcx, 0x3c
    rcx = t28;

    // 0x18166d2bc: mov rbx, r11
    rbx = v3197;

    // 0x18166d2bf: shr rbx, 0x20
    rbx = t29;

    // 0x18166d2c3: shr rbx, cl
    rbx = t30;

    // 0x18166d2c6: xor rbx, r11
    rbx = t31;

    // 0x18166d2c9: imul rsi, rax
    rsi = v2977;

    // 0x18166d2cd: imul rbx, r10
    rbx = t32;

    // 0x18166d2d1: xor rbx, rdi
    rbx = t33;

    // 0x18166d2de: xor rcx, rbx
    rcx = t34;

    // 0x18166d2e3: or rcx, r9
    rcx = t35;

    // 0x18166d2e6: sete bl
    rbx = t36;

    // 0x18166d2f3: mov r10, r15
    r10 = v3100;

    // 0x18166d2f6: xor r10, r9
    r10 = t37;

    // 0x18166d2f9: imul r10, r9
    r10 = t38;

    // 0x18166d2fd: mov rcx, r10
    rcx = v3284;

    // 0x18166d300: shr rcx, 0x3c
    rcx = t39;

    // 0x18166d304: mov r11, r10
    r11 = v3284;

    // 0x18166d307: shr r11, 0x20
    r11 = t40;

    // 0x18166d30b: shr r11, cl
    r11 = t41;

    // 0x18166d30e: xor r11, r10
    r11 = t42;

    // 0x18166d311: imul r11, r9
    r11 = t43;

    // 0x18166d315: xor r11, rdi
    r11 = t44;

    // 0x18166d327: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18166d32f: sete dil
    rdi = t45;

    // 0x18166d333: and edi, ebx
    rdi = t46;

    // 0x18166d335: imul rdi, r8
    rdi = t47;

    // 0x18166d355: mov r8, rax
    r8 = v3348;

    // 0x18166d358: xor r8, r10
    r8 = t48;

    // 0x18166d35b: imul r8, r10
    r8 = t49;

    // 0x18166d35f: mov rcx, r8
    rcx = v3394;

    // 0x18166d362: shr rcx, 0x3c
    rcx = t50;

    // 0x18166d366: mov r9, r8
    r9 = v3394;

    // 0x18166d369: shr r9, 0x20
    r9 = t51;

    // 0x18166d36d: shr r9, cl
    r9 = t52;

    // 0x18166d370: xor r9, r8
    r9 = t53;

    // 0x18166d37d: mov r15, rax
    r15 = v3348;

    // 0x18166d380: xor r15, r11
    r15 = t54;

    // 0x18166d383: imul r15, r11
    r15 = t55;

    // 0x18166d387: mov rcx, r15
    rcx = v3441;

    // 0x18166d38a: shr rcx, 0x3c
    rcx = t56;

    // 0x18166d38e: mov r8, r15
    r8 = v3441;

    // 0x18166d391: shr r8, 0x20
    r8 = t57;

    // 0x18166d395: shr r8, cl
    r8 = t58;

    // 0x18166d398: imul r9, r10
    r9 = t59;

    // 0x18166d39c: xor r8, r15
    r8 = t60;

    // 0x18166d39f: imul r8, r11
    r8 = t61;

    // 0x18166d3a3: xor r9, r8
    r9 = t62;

    // 0x18166d3b0: mov r11, rax
    r11 = v3348;

    // 0x18166d3b3: xor r11, r10
    r11 = t63;

    // 0x18166d3b6: imul r11, r10
    r11 = t64;

    // 0x18166d3ba: mov rcx, r11
    rcx = v3503;

    // 0x18166d3bd: shr rcx, 0x3c
    rcx = t65;

    // 0x18166d3c1: mov r15, r11
    r15 = v3503;

    // 0x18166d3c4: shr r15, 0x20
    r15 = t66;

    // 0x18166d3c8: shr r15, cl
    r15 = t67;

    // 0x18166d3d5: xor rcx, r9
    rcx = t68;

    // 0x18166d3d8: xor r15, r11
    r15 = t69;

    // 0x18166d3db: imul r15, r10
    r15 = t70;

    // 0x18166d3df: xor r15, r8
    r15 = t71;

    // 0x18166d3ec: xor r10, r15
    r10 = t72;

    // 0x18166d407: sub r9, rdi
    r9 = t73;

    // 0x18166d40a: imul r9, r11
    r9 = v3592;

    // 0x18166d40e: or r10, rcx
    r10 = t74;

    // 0x18166d411: sete r10b
    r10 = t75;

    // 0x18166d41f: mov r15, rax
    r15 = v3348;

    // 0x18166d426: xor r15, r11
    r15 = t76;

    // 0x18166d429: imul r15, r11
    r15 = t77;

    // 0x18166d42d: mov rcx, r15
    rcx = v3635;

    // 0x18166d430: shr rcx, 0x3c
    rcx = t78;

    // 0x18166d434: mov r13, r12
    r13 = v2673;

    // 0x18166d437: mov r12, r15
    r12 = v3635;

    // 0x18166d43a: shr r12, 0x20
    r12 = t79;

    // 0x18166d43e: shr r12, cl
    r12 = t80;

    // 0x18166d441: xor r12, r15
    r12 = t81;

    // 0x18166d444: imul r12, r11
    r12 = t82;

    // 0x18166d448: and bl, r10b
    rbx = t83;

    // 0x18166d44b: xor r12, r8
    r12 = t84;

    // 0x18166d45f: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x18166d467: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x18166d472: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x18166d47a: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x18166d488: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x18166d493: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x18166d4aa: sete dl
    rdx = t85;

    // 0x18166d4ad: movzx ecx, bl
    rcx = t86;

    // 0x18166d4b0: and edx, ecx
    rdx = t87;

    // 0x18166d4b2: mov rsi, rdx
    rsi = v3801;

    // 0x18166d4c3: xor rax, rdx
    rax = t88;

    // 0x18166d4c6: imul rax, rdx
    rax = t89;

    // 0x18166d4ca: mov rcx, rax
    rcx = v3830;

    // 0x18166d4cd: shr rcx, 0x3c
    rcx = t90;

    // 0x18166d4d1: mov r11, rax
    r11 = v3830;

    // 0x18166d4d4: shr r11, 0x20
    r11 = t91;

    // 0x18166d4d8: shr r11, cl
    r11 = t92;

    // 0x18166d4db: xor r11, rax
    r11 = t93;

    // 0x18166d4de: imul r11, rdx
    r11 = t94;

    // 0x18166d4e2: xor r11, r8
    r11 = t95;

    // 0x18166d4ec: add r9, rdi
    r9 = t96;

    // 0x18166d4ef: mov rcx, r11
    rcx = v3870;

    // 0x18166d4f2: sub rcx, r9
    rcx = t97;

    // 0x18166d4ff: add rax, rcx
    rax = t98;

    // 0x18166d502: imul rax, rsi
    rax = t99;

    // 0x18166d510: mov rdi, r15
    rdi = v3790;

    // 0x18166d513: xor rdi, rdx
    rdi = v3920;

    // 0x18166d51a: mov rcx, rdi
    rcx = v3931;

    // 0x18166d521: mov r8, rdi
    r8 = v3931;

    // 0x18166d528: shr r8, cl
    r8 = v3946;

    // 0x18166d52b: add rax, r9
    rax = t100;

    // 0x18166d53f: mov r9, r15
    r9 = v3790;

    // 0x18166d542: xor r9, rdi
    r9 = v3979;

    // 0x18166d549: mov rcx, r9
    rcx = v3990;

    // 0x18166d550: mov rdx, r9
    rdx = v3990;

    // 0x18166d57b: mov r9, r15
    r9 = v3790;

    // 0x18166d57e: xor r9, r8
    r9 = v4046;

    // 0x18166d585: mov rcx, r9
    rcx = v4057;

    // 0x18166d58c: mov r11, r9
    r11 = v4057;

    // 0x18166d5ba: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2840;

    // 0x18166d5cb: mov r10, rax
    r10 = v3960;

    // 0x18166d5ce: sub r11, rax
    r11 = t101;

    // 0x18166d5d9: imul r11, rax
    r11 = v4148;

    // 0x18166d5f1: mov r8, r15
    r8 = v3790;

    // 0x18166d5f4: xor r8, rax
    r8 = v4189;

    // 0x18166d5fb: mov rcx, r8
    rcx = v4200;

    // 0x18166d602: mov r9, r8
    r9 = v4200;

    // 0x18166d628: mov rsi, rcx
    rsi = v4264;

    // 0x18166d635: mov r8, r15
    r8 = v3790;

    // 0x18166d638: xor r8, rax
    r8 = v4268;

    // 0x18166d63f: mov rcx, r8
    rcx = v4279;

    // 0x18166d646: mov r9, r8
    r9 = v4279;

    // 0x18166d668: mov rax, r9
    rax = v4339;

    // 0x18166d66b: sub rax, r10
    rax = t102;

    // 0x18166d66e: mov r12, r10
    r12 = v4146;

    // 0x18166d675: sub rax, r11
    rax = t103;

    // 0x18166d682: mov r8, r15
    r8 = v3790;

    // 0x18166d685: xor r8, rdx
    r8 = v4388;

    // 0x18166d68c: mov rcx, r8
    rcx = v4399;

    // 0x18166d693: mov rdi, r8
    rdi = v4399;

    // 0x18166d6a7: add r13, rax
    r13 = t104;

    // 0x18166d6bb: mov r8, r15
    r8 = v3790;

    // 0x18166d6be: xor r8, rax
    r8 = v4449;

    // 0x18166d6c5: mov rcx, r8
    rcx = v4460;

    // 0x18166d6cc: mov rdx, r8
    rdx = v4460;

    // 0x18166d6f7: mov r8, r15
    r8 = v3790;

    // 0x18166d6fa: xor r8, rdi
    r8 = v4516;

    // 0x18166d701: mov rcx, r8
    rcx = v4527;

    // 0x18166d708: mov r9, r8
    r9 = v4527;

    // 0x18166d72d: mov r9, qword ptr [rbp - 0x78]
    r9 = v2933;

    // 0x18166d737: lea r10, [r11 + r13]
    r10 = v4169;

    // 0x18166d73b: add r10, r12
    r10 = t105;

    // 0x18166d748: sub rdi, r10
    rdi = t106;

    // 0x18166d753: imul rdi, rsi
    rdi = v4610;

    // 0x18166d767: mov r14, r15
    r14 = v3790;

    // 0x18166d76a: xor r14, r8
    r14 = v4644;

    // 0x18166d771: mov rcx, r14
    rcx = v4655;

    // 0x18166d778: mov rsi, r14
    rsi = v4655;

    // 0x18166d7b1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3738;

    // 0x18166d7b5: sub rcx, r15
    rcx = v4753;

    // 0x18166d7be: mov r9, qword ptr [rbp - 0x48]
    r9 = v4310;

    // 0x18166d7c2: or rbx, r9
    rbx = v4772;

    // 0x18166d7d4: add rax, r15
    rax = v3790;

    // 0x18166d7e1: xor r15, r14
    r15 = v4816;

    // 0x18166d7e8: mov rcx, r15
    rcx = v4825;

    // 0x18166d7ef: mov r8, r15
    r8 = v4825;

    // 0x18166d803: mov rcx, r8
    rcx = v4865;

    // 0x18166d806: sub rcx, qword ptr [rbp - 0x50]
    rcx = t107;

    // 0x18166d80a: sub rcx, r11
    rcx = t108;

    // 0x18166d80d: sub rcx, r13
    rcx = v4882;

    // 0x18166d810: sub rcx, rdi
    rcx = t109;

    // 0x18166d81d: add rdx, rcx
    rdx = t110;

    // 0x18166d820: add r10, qword ptr [rbp - 0x40]
    r10 = t111;

    // 0x18166d824: add r10, rdi
    r10 = t112;

    // 0x18166d835: add r10, rcx
    r10 = t113;

    // 0x18166d838: add r10, rdx
    r10 = v4938;

    // 0x18166d83f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3648;

    // 0x18166d855: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x18166d883: mov rdx, r10
    rdx = v5002;

    // 0x18166d886: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3100;

    // 0x18166d88d: xor rdx, rdi
    rdx = t114;

    // 0x18166d890: mov r11, qword ptr [rbp - 0x70]
    r11 = v3348;

    // 0x18166d894: sub r11, rdx
    r11 = t115;

    // 0x18166d89b: xor rdi, rsi
    rdi = t116;

    // 0x18166d89e: sub rdi, rdx
    rdi = t117;

    // 0x18166d8a1: add rdx, rbx
    rdx = v5033;

    // 0x18166d8a4: sub rdi, rbx
    rdi = v5061;

    // 0x18166d8a7: sub r11, rbx
    r11 = v5042;

    // 0x18166d8aa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4618;

    // 0x18166d8ae: imul rdi, rbx
    rdi = v5077;

    // 0x18166d8b2: add rdx, rdi
    rdx = t118;

    // 0x18166d8b5: sub r11, rdi
    r11 = t119;

    // 0x18166d8bc: add r11, rdx
    r11 = v5099;

    // 0x18166d8c6: mov r13, qword ptr [rbp - 0x80]
    r13 = v3764;

    // 0x18166d8ca: sub r10, r13
    r10 = v5002;

    // 0x18166d8cd: mov rcx, r9
    rcx = v4772;

    // 0x18166d8d0: mov rax, qword ptr [rbp - 0x60]
    rax = v4156;

    // 0x18166d8d4: or r9, rax
    r9 = v5150;

    // 0x18166d8d7: imul r9, r10
    r9 = v5140;

    // 0x18166d8db: mov r15, qword ptr [rbp - 0x20]
    r15 = v3577;

    // 0x18166d8df: or r15, qword ptr [rbp - 0x38]
    r15 = t120;

    // 0x18166d8e7: sub rsi, r13
    rsi = v5021;

    // 0x18166d8ed: imul rsi, rbx
    rsi = v5191;

    // 0x18166d8f1: mov rdi, rbx
    rdi = v5093;

    // 0x18166d905: imul r14, r15
    r14 = t121;

    // 0x18166d913: add r10, r14
    r10 = t122;

    // 0x18166d916: imul r10, rax
    r10 = v5221;

    // 0x18166d91a: sub r14, r10
    r14 = t123;

    // 0x18166d927: add r11, r14
    r11 = t124;

    // 0x18166d92e: sub r14, r11
    r14 = v5233;

    // 0x18166d93b: add rbx, r14
    rbx = t125;

    // 0x18166d93e: imul rbx, rdi
    rbx = v5265;

    // 0x18166d945: mov rax, qword ptr [rbp - 0x98]
    rax = v3751;

    // 0x18166d94c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3777;

    // 0x18166d953: sub rax, rdx
    rax = t126;

    // 0x18166d956: or rdi, r15
    rdi = t127;

    // 0x18166d959: or rdi, r12
    rdi = v5296;

    // 0x18166d95c: or rdi, rcx
    rdi = v5303;

    // 0x18166d95f: mov r15, rcx
    r15 = v5148;

    // 0x18166d962: imul rdi, rax
    rdi = t128;

    // 0x18166d966: add rdi, rdx
    rdi = t129;

    // 0x18166d969: mov rax, qword ptr [rbp - 0x30]
    rax = v3648;

    // 0x18166d977: add r13, rsi
    r13 = v5344;

    // 0x18166d981: add rsi, r13
    rsi = v5352;

    // 0x18166d98b: mov rsi, rax
    rsi = v5331;

    // 0x18166d99c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3712;

    // 0x18166d9a0: mov rdx, rcx
    rdx = v5402;

    // 0x18166d9bb: add rdi, rax
    rdi = v5395;

    // 0x18166d9dc: add rdx, rax
    rdx = v5456;

    // 0x18166d9f0: add rax, qword ptr [rbp - 0x88]
    rax = t130;

    // 0x18166d9f7: imul rax, qword ptr [rbp - 0x38]
    rax = t131;

    // 0x18166d9fc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3725;

    // 0x18166da03: sub r8, rax
    r8 = t132;

    // 0x18166da06: sub r8, rdi
    r8 = t133;

    // 0x18166da13: add rdx, r8
    rdx = t134;

    // 0x18166da19: add rcx, rax
    rcx = t135;

    // 0x18166da26: add rax, rcx
    rax = t136;

    // 0x18166da2d: add rax, rdx
    rax = v5547;

    // 0x18166da41: imul rax, qword ptr [rbp - 0x20]
    rax = t137;

    // 0x18166da46: sub r14, rbx
    r14 = t138;

    // 0x18166da53: add rcx, r14
    rcx = t139;

    // 0x18166da56: add rcx, 0x31256
    rcx = t140;

    // 0x18166da61: add rax, rdi
    rax = t141;

    // 0x18166da64: add rax, r10
    rax = t142;

    // 0x18166da67: add rax, r11
    rax = v5622;

    // 0x18166da6a: add rax, rbx
    rax = t143;

    // 0x18166da6d: add rax, rcx
    rax = v5638;

    // 0x18166da7a: add rcx, rax
    rcx = t144;

    // 0x18166da7d: add rcx, qword ptr [rbp - 0x18]
    rcx = t145;

    // 0x18166da81: mov r12, rsi
    r12 = v5391;

    // 0x18166da8b: pop rbp
    rbp = v2057;

    // 0x1803bd263: mov rsp, r12
    rsp = v5672;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4808;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5119;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5323;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v5372;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v5716;

    // 0x1801a268a: mov rax, rcx
    rax = v5714;

    // 0x1801a26a1: mov r8, rbx
    r8 = v5882;

    // 0x1801a26a4: imul r8, rdx
    r8 = t146;

    // 0x1801a26a8: mov r13, r8
    r13 = v5892;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t147;

    // 0x1801a26af: mov rcx, r8
    rcx = v5892;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t148;

    // 0x1801a26b6: shr r13, cl
    r13 = t149;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t150;

    // 0x1801a26d0: imul r13, rdx
    r13 = t151;

    // 0x1801a26d4: xor r13, rbx
    r13 = t152;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t153;

    // 0x1801a2706: neg rax
    rax = t154;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t155;

    // 0x1801a2722: neg rax
    rax = t156;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t157;

    // 0x1801a2739: mov rdx, r9
    rdx = v6005;

    // 0x1801a273c: neg rdx
    rdx = t158;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t159;

    // 0x1801a275b: xor rsi, rbx
    rsi = t160;

    // 0x1801a275e: xor rsi, rax
    rsi = t161;

    // 0x1801a2761: imul r10, r13
    r10 = t162;

    // 0x1801a2774: sub rax, r10
    rax = t163;

    // 0x1801a2777: mov r8, rsi
    r8 = v6049;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee7f = t171;
    *(uint8_t*)0x7fff001fee7e = t172;
    *(uint8_t*)0x7fff001fee7d = t173;
    *(uint8_t*)0x7fff001fee7c = t174;
    *(uint8_t*)0x7fff001fee7b = t175;
    *(uint8_t*)0x7fff001fee7a = t176;
    *(uint8_t*)0x7fff001fee79 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001feebf = t185;
    *(uint8_t*)0x7fff001feebe = t186;
    *(uint8_t*)0x7fff001feebd = t187;
    *(uint8_t*)0x7fff001feebc = t188;
    *(uint8_t*)0x7fff001feebb = t189;
    *(uint8_t*)0x7fff001feeba = t190;
    *(uint8_t*)0x7fff001feeb9 = t191;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t192;
    *(uint8_t*)0x7fff001feec6 = t193;
    *(uint8_t*)0x7fff001feec5 = t194;
    *(uint8_t*)0x7fff001feec4 = t195;
    *(uint8_t*)0x7fff001feec3 = t196;
    *(uint8_t*)0x7fff001feec2 = t197;
    *(uint8_t*)0x7fff001feec1 = t198;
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
    *(uint8_t*)0x7fff001feee7 = t199;
    *(uint8_t*)0x7fff001feee6 = t200;
    *(uint8_t*)0x7fff001feee5 = t201;
    *(uint8_t*)0x7fff001feee4 = t202;
    *(uint8_t*)0x7fff001feee3 = t203;
    *(uint8_t*)0x7fff001feee2 = t204;
    *(uint8_t*)0x7fff001feee1 = t205;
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
    *(uint8_t*)0x7fff001feeff = t206;
    *(uint8_t*)0x7fff001feefe = t207;
    *(uint8_t*)0x7fff001feefd = t208;
    *(uint8_t*)0x7fff001feefc = t209;
    *(uint8_t*)0x7fff001feefb = t210;
    *(uint8_t*)0x7fff001feefa = t211;
    *(uint8_t*)0x7fff001feef9 = t212;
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
    *(uint8_t*)0x7fff001fef0f = t213;
    *(uint8_t*)0x7fff001fef0e = t214;
    *(uint8_t*)0x7fff001fef0d = t215;
    *(uint8_t*)0x7fff001fef0c = t216;
    *(uint8_t*)0x7fff001fef0b = t217;
    *(uint8_t*)0x7fff001fef0a = t218;
    *(uint8_t*)0x7fff001fef09 = t219;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t220;
    *(uint8_t*)0x7fff001fef36 = t221;
    *(uint8_t*)0x7fff001fef35 = t222;
    *(uint8_t*)0x7fff001fef34 = t223;
    *(uint8_t*)0x7fff001fef33 = t224;
    *(uint8_t*)0x7fff001fef32 = t225;
    *(uint8_t*)0x7fff001fef31 = t226;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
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
    *(uint8_t*)0x7fff001fef7f = t234;
    *(uint8_t*)0x7fff001fef7e = t235;
    *(uint8_t*)0x7fff001fef7d = t236;
    *(uint8_t*)0x7fff001fef7c = t237;
    *(uint8_t*)0x7fff001fef7b = t238;
    *(uint8_t*)0x7fff001fef7a = t239;
    *(uint8_t*)0x7fff001fef79 = t240;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t241;
    *(uint8_t*)0x7fff001fefbe = t242;
    *(uint8_t*)0x7fff001fefbd = t243;
    *(uint8_t*)0x7fff001fefbc = t244;
    *(uint8_t*)0x7fff001fefbb = t245;
    *(uint8_t*)0x7fff001fefba = t246;
    *(uint8_t*)0x7fff001fefb9 = t247;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f8ef4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176f04d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18176f05b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18176f070: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18166d12c: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18166d151: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5395dc61b22bddef;

    // 0x18166d164: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x5395dc61b22bddf0;

    // 0x18166d16a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x18166d1a6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xca62fcd78892071;

    // 0x18166d1a9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18166d1ba: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xca62fcd78892072;

    // 0x18166d1c4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2933;

    // 0x18166d2a7: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t248;
    *(uint8_t*)0x7fff001fed96 = t249;
    *(uint8_t*)0x7fff001fed95 = t250;
    *(uint8_t*)0x7fff001fed94 = t251;
    *(uint8_t*)0x7fff001fed93 = t252;
    *(uint8_t*)0x7fff001fed92 = t253;
    *(uint8_t*)0x7fff001fed91 = t254;
    *(uint64_t*)0x7fff001fed90 = v3100;

    // 0x18166d324: cmp r11, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x18166d333: and edi, ebx
    *(bytes<0>*)<sym> = t256;

    // 0x18166d345: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xca64a844b829c214;

    // 0x18166d3f9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3577;

    // 0x18166d422: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t257;
    *(uint8_t*)0x7fff001fedc6 = t258;
    *(uint8_t*)0x7fff001fedc5 = t259;
    *(uint8_t*)0x7fff001fedc4 = t260;
    *(uint8_t*)0x7fff001fedc3 = t261;
    *(uint8_t*)0x7fff001fedc2 = t262;
    *(uint8_t*)0x7fff001fedc1 = t263;
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x18166d458: cmp r12, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x18166d45b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v3648;

    // 0x18166d463: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2a;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0xb2;
    *(uint8_t*)0x7fff001fedf4 = 0x19;
    *(uint8_t*)0x7fff001fedf3 = 0x77;
    *(uint8_t*)0x7fff001fedf2 = 0x5b;
    *(uint8_t*)0x7fff001fedf1 = 0x82;
    *(uint64_t*)0x7fff001fedf0 = v3712;

    // 0x18166d46b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3725;

    // 0x18166d476: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t265;
    *(uint8_t*)0x7fff001fedce = t266;
    *(uint8_t*)0x7fff001fedcd = t267;
    *(uint8_t*)0x7fff001fedcc = t268;
    *(uint8_t*)0x7fff001fedcb = t269;
    *(uint8_t*)0x7fff001fedca = t270;
    *(uint8_t*)0x7fff001fedc9 = t271;
    *(uint64_t*)0x7fff001fedc8 = v3738;

    // 0x18166d481: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v3751;

    // 0x18166d48f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3764;

    // 0x18166d49a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x38;
    *(uint8_t*)0x7fff001feda6 = 0xbd;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0x7b;
    *(uint8_t*)0x7fff001feda3 = 0x33;
    *(uint8_t*)0x7fff001feda2 = 0x95;
    *(uint8_t*)0x7fff001feda1 = 0xf;
    *(uint64_t*)0x7fff001feda0 = v3777;

    // 0x18166d4ad: movzx ecx, bl
    *(bytes<0>*)<sym> = t279;
    *(bytes<0>*)<sym> = t280;

    // 0x18166d4b0: and edx, ecx
    *(bytes<0>*)<sym> = t281;

    // 0x18166d4b5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t282;
    *(uint8_t*)0x7fff001fedfe = t283;
    *(uint8_t*)0x7fff001fedfd = t284;
    *(uint8_t*)0x7fff001fedfc = t285;
    *(uint8_t*)0x7fff001fedfb = t286;
    *(uint8_t*)0x7fff001fedfa = t287;
    *(uint8_t*)0x7fff001fedf9 = t288;
    *(uint64_t*)0x7fff001fedf8 = v3801;

    // 0x18166d4e5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t289;
    *(uint8_t*)0x7fff001fedae = t290;
    *(uint8_t*)0x7fff001fedad = t291;
    *(uint8_t*)0x7fff001fedac = t292;
    *(uint8_t*)0x7fff001fedab = t293;
    *(uint8_t*)0x7fff001fedaa = t294;
    *(uint8_t*)0x7fff001feda9 = t295;
    *(uint64_t*)0x7fff001feda8 = v3870;

    // 0x18166d5b6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xd9;
    *(uint8_t*)0x7fff001fee0e = 0x47;
    *(uint8_t*)0x7fff001fee0d = 0x4d;
    *(uint8_t*)0x7fff001fee0c = 0x49;
    *(uint8_t*)0x7fff001fee0b = 0x25;
    *(uint8_t*)0x7fff001fee0a = 0x69;
    *(uint8_t*)0x7fff001fee09 = 0xbf;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x18166d5d5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4156;

    // 0x18166d622: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe66b08c3a04afbb9;

    // 0x18166d656: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4310;

    // 0x18166d664: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x11;
    *(uint8_t*)0x7fff001fee26 = 0x4d;
    *(uint8_t*)0x7fff001fee25 = 0x62;
    *(uint8_t*)0x7fff001fee24 = 0x37;
    *(uint8_t*)0x7fff001fee23 = 0x4;
    *(uint8_t*)0x7fff001fee22 = 0x82;
    *(uint8_t*)0x7fff001fee21 = 0x3;
    *(uint64_t*)0x7fff001fee20 = v4339;

    // 0x18166d671: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t296;
    *(uint8_t*)0x7fff001fede6 = t297;
    *(uint8_t*)0x7fff001fede5 = t298;
    *(uint8_t*)0x7fff001fede4 = t299;
    *(uint8_t*)0x7fff001fede3 = t300;
    *(uint8_t*)0x7fff001fede2 = t301;
    *(uint8_t*)0x7fff001fede1 = t302;
    *(uint64_t*)0x7fff001fede0 = v4146;

    // 0x18166d74f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4618;

    // 0x18166d79c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3c2dd6c0f4a665a;

    // 0x18166d83b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t303;
    *(uint8_t*)0x7fff001fee1e = t304;
    *(uint8_t*)0x7fff001fee1d = t305;
    *(uint8_t*)0x7fff001fee1c = t306;
    *(uint8_t*)0x7fff001fee1b = t307;
    *(uint8_t*)0x7fff001fee1a = t308;
    *(uint8_t*)0x7fff001fee19 = t309;
    *(uint64_t*)0x7fff001fee18 = v4946;

    // 0x18166d843: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t303;
    *(uint8_t*)0x7fff001fee46 = t304;
    *(uint8_t*)0x7fff001fee45 = t305;
    *(uint8_t*)0x7fff001fee44 = t306;
    *(uint8_t*)0x7fff001fee43 = t307;
    *(uint8_t*)0x7fff001fee42 = t308;
    *(uint8_t*)0x7fff001fee41 = t309;
    *(uint64_t*)0x7fff001fee40 = v4946;

    // 0x18166d847: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v4808;

    // 0x18166d8bf: mov qword ptr [r13 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t310;
    *(uint8_t*)0x7fff001feec6 = t311;
    *(uint8_t*)0x7fff001feec5 = t312;
    *(uint8_t*)0x7fff001feec4 = t313;
    *(uint8_t*)0x7fff001feec3 = t314;
    *(uint8_t*)0x7fff001feec2 = t315;
    *(uint8_t*)0x7fff001feec1 = t316;
    *(uint64_t*)0x7fff001feec0 = v5119;

    // 0x18166d8e3: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v5165;

    // 0x18166d96d: mov qword ptr [rax + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t324;
    *(uint8_t*)0x7fff001feee6 = t325;
    *(uint8_t*)0x7fff001feee5 = t326;
    *(uint8_t*)0x7fff001feee4 = t327;
    *(uint8_t*)0x7fff001feee3 = t328;
    *(uint8_t*)0x7fff001feee2 = t329;
    *(uint8_t*)0x7fff001feee1 = t330;
    *(uint64_t*)0x7fff001feee0 = v5323;

    // 0x18166d984: mov qword ptr [rax + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v5372;

    // 0x18166d9df: mov qword ptr [rsi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5468;

    // 0x18166da30: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t331;
    *(uint8_t*)0x7fff001fefe6 = t332;
    *(uint8_t*)0x7fff001fefe5 = t333;
    *(uint8_t*)0x7fff001fefe4 = t334;
    *(uint8_t*)0x7fff001fefe3 = t335;
    *(uint8_t*)0x7fff001fefe2 = t336;
    *(uint8_t*)0x7fff001fefe1 = t337;
    *(uint64_t*)0x7fff001fefe0 = v5559;

    // 0x1803bd266: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x1803bd26b;

    // 0x1803bd273: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x1803bd278;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t338;
    *(uint8_t*)0x7fff001feff6 = t339;
    *(uint8_t*)0x7fff001feff5 = t340;
    *(uint8_t*)0x7fff001feff4 = t341;
    *(uint8_t*)0x7fff001feff3 = t342;
    *(uint8_t*)0x7fff001feff2 = t343;
    *(uint8_t*)0x7fff001feff1 = t344;
    *(uint64_t*)0x7fff001feff0 = v5722;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t345;
    *(uint8_t*)0x7fff001fefee = t346;
    *(uint8_t*)0x7fff001fefed = t347;
    *(uint8_t*)0x7fff001fefec = t348;
    *(uint8_t*)0x7fff001fefeb = t349;
    *(uint8_t*)0x7fff001fefea = t350;
    *(uint8_t*)0x7fff001fefe9 = t351;
    *(uint64_t*)0x7fff001fefe8 = v5726;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t352;
    *(uint8_t*)0x7fff001fefe6 = t353;
    *(uint8_t*)0x7fff001fefe5 = t354;
    *(uint8_t*)0x7fff001fefe4 = t355;
    *(uint8_t*)0x7fff001fefe3 = t356;
    *(uint8_t*)0x7fff001fefe2 = t357;
    *(uint8_t*)0x7fff001fefe1 = t358;
    *(uint64_t*)0x7fff001fefe0 = v5746;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5736;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t359;
    *(uint8_t*)0x7fff001fefd6 = t360;
    *(uint8_t*)0x7fff001fefd5 = t361;
    *(uint8_t*)0x7fff001fefd4 = t362;
    *(uint8_t*)0x7fff001fefd3 = t363;
    *(uint8_t*)0x7fff001fefd2 = t364;
    *(uint8_t*)0x7fff001fefd1 = t365;
    *(uint64_t*)0x7fff001fefd0 = v5742;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t366;
    *(uint8_t*)0x7fff001fefce = t367;
    *(uint8_t*)0x7fff001fefcd = t368;
    *(uint8_t*)0x7fff001fefcc = t369;
    *(uint8_t*)0x7fff001fefcb = t370;
    *(uint8_t*)0x7fff001fefca = t371;
    *(uint8_t*)0x7fff001fefc9 = t372;
    *(uint64_t*)0x7fff001fefc8 = v5700;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t373;
    *(uint8_t*)0x7fff001fefc6 = t374;
    *(uint8_t*)0x7fff001fefc5 = t375;
    *(uint8_t*)0x7fff001fefc4 = t376;
    *(uint8_t*)0x7fff001fefc3 = t377;
    *(uint8_t*)0x7fff001fefc2 = t378;
    *(uint8_t*)0x7fff001fefc1 = t379;
    *(uint64_t*)0x7fff001fefc0 = v5756;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t380;
    *(uint8_t*)0x7fff001fefbe = t381;
    *(uint8_t*)0x7fff001fefbd = t382;
    *(uint8_t*)0x7fff001fefbc = t383;
    *(uint8_t*)0x7fff001fefbb = t384;
    *(uint8_t*)0x7fff001fefba = t385;
    *(uint8_t*)0x7fff001fefb9 = t386;
    *(uint64_t*)0x7fff001fefb8 = v5734;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5884;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t387;
    *(uint8_t*)0x7fff001fef5e = t388;
    *(uint8_t*)0x7fff001fef5d = t389;
    *(uint8_t*)0x7fff001fef5c = t390;
    *(uint8_t*)0x7fff001fef5b = t391;
    *(uint8_t*)0x7fff001fef5a = t392;
    *(uint8_t*)0x7fff001fef59 = t393;
    *(uint64_t*)0x7fff001fef58 = v6005;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t394;
    *(uint8_t*)0x7fff001fefa6 = t395;
    *(uint8_t*)0x7fff001fefa5 = t396;
    *(uint8_t*)0x7fff001fefa4 = t397;
    *(uint8_t*)0x7fff001fefa3 = t398;
    *(uint8_t*)0x7fff001fefa2 = t399;
    *(uint8_t*)0x7fff001fefa1 = t400;
    *(uint64_t*)0x7fff001fefa0 = v6056;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x8ff20a450654da20: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t401;
    *(uint8_t*)0x8ff20a450654da20 = t401;

    // 0x8ff20a450654da22: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t402;
    *(uint8_t*)0x8ff20a450654da20 = t402;

    // 0x8ff20a450654da24: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t403;
    *(uint8_t*)0x8ff20a450654da20 = t403;

    // 0x8ff20a450654da26: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t404;
    *(uint8_t*)0x8ff20a450654da20 = t404;

    // 0x8ff20a450654da28: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t405;
    *(uint8_t*)0x8ff20a450654da20 = t405;

    // 0x8ff20a450654da2a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t406;
    *(uint8_t*)0x8ff20a450654da20 = t406;

    // 0x8ff20a450654da2c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t407;
    *(uint8_t*)0x8ff20a450654da20 = t407;

    // 0x8ff20a450654da2e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t408;
    *(uint8_t*)0x8ff20a450654da20 = t408;

    // 0x8ff20a450654da30: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t409;
    *(uint8_t*)0x8ff20a450654da20 = t409;

    // 0x8ff20a450654da32: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t410;
    *(uint8_t*)0x8ff20a450654da20 = t410;

    // 0x8ff20a450654da34: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t411;
    *(uint8_t*)0x8ff20a450654da20 = t411;

    // 0x8ff20a450654da36: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t412;
    *(uint8_t*)0x8ff20a450654da20 = t412;

    // 0x8ff20a450654da38: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t413;
    *(uint8_t*)0x8ff20a450654da20 = t413;

    // 0x8ff20a450654da3a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t414;
    *(uint8_t*)0x8ff20a450654da20 = t414;

    // 0x8ff20a450654da3c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t415;
    *(uint8_t*)0x8ff20a450654da20 = t415;

    // 0x8ff20a450654da3e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t416;
    *(uint8_t*)0x8ff20a450654da20 = t416;

    // 0x8ff20a450654da40: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t417;
    *(uint8_t*)0x8ff20a450654da20 = t417;

    // 0x8ff20a450654da42: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t418;
    *(uint8_t*)0x8ff20a450654da20 = t418;

    // 0x8ff20a450654da44: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t419;
    *(uint8_t*)0x8ff20a450654da20 = t419;

    // 0x8ff20a450654da46: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t420;
    *(uint8_t*)0x8ff20a450654da20 = t420;

    // 0x8ff20a450654da48: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t421;
    *(uint8_t*)0x8ff20a450654da20 = t421;

    // 0x8ff20a450654da4a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t422;
    *(uint8_t*)0x8ff20a450654da20 = t422;

    // 0x8ff20a450654da4c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t423;
    *(uint8_t*)0x8ff20a450654da20 = t423;

    // 0x8ff20a450654da4e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t424;
    *(uint8_t*)0x8ff20a450654da20 = t424;

    // 0x8ff20a450654da50: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t425;
    *(uint8_t*)0x8ff20a450654da20 = t425;

    // 0x8ff20a450654da52: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t426;
    *(uint8_t*)0x8ff20a450654da20 = t426;

    // 0x8ff20a450654da54: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t427;
    *(uint8_t*)0x8ff20a450654da20 = t427;

    // 0x8ff20a450654da56: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t428;
    *(uint8_t*)0x8ff20a450654da20 = t428;

    // 0x8ff20a450654da58: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t429;
    *(uint8_t*)0x8ff20a450654da20 = t429;

    // 0x8ff20a450654da5a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t430;
    *(uint8_t*)0x8ff20a450654da20 = t430;

    // 0x8ff20a450654da5c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t431;
    *(uint8_t*)0x8ff20a450654da20 = t431;

    // 0x8ff20a450654da5e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t432;
    *(uint8_t*)0x8ff20a450654da20 = t432;

    // 0x8ff20a450654da60: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t433;
    *(uint8_t*)0x8ff20a450654da20 = t433;

    // 0x8ff20a450654da62: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t434;
    *(uint8_t*)0x8ff20a450654da20 = t434;

    // 0x8ff20a450654da64: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t435;
    *(uint8_t*)0x8ff20a450654da20 = t435;

    // 0x8ff20a450654da66: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t436;
    *(uint8_t*)0x8ff20a450654da20 = t436;

    // 0x8ff20a450654da68: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t437;
    *(uint8_t*)0x8ff20a450654da20 = t437;

    // 0x8ff20a450654da6a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t438;
    *(uint8_t*)0x8ff20a450654da20 = t438;

    // 0x8ff20a450654da6c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t439;
    *(uint8_t*)0x8ff20a450654da20 = t439;

    // 0x8ff20a450654da6e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t440;
    *(uint8_t*)0x8ff20a450654da20 = t440;

    // 0x8ff20a450654da70: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t441;
    *(uint8_t*)0x8ff20a450654da20 = t441;

    // 0x8ff20a450654da72: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t442;
    *(uint8_t*)0x8ff20a450654da20 = t442;

    // 0x8ff20a450654da74: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t443;
    *(uint8_t*)0x8ff20a450654da20 = t443;
```
