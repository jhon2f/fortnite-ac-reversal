# Devirtualized pseudocode — chain bdll_1803d3275

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3275` |
| seed | `0x5b97c6835a48cbf4` |
| insns_emulated | `3750` |
| expected_insns | `1116` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xab9caf17ef6f5c34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1081 |
| raw mem_writes | 6353 |
| stmts after lifting | 2474 |
| constant-only writes before fold | 1453 |
| constant-only writes after fold  | 1453 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 814 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x895f3f7fbe3487e0
   rdx = 0x20
   r12 = 0x895f3f7fbe3487e0
   r13 = 0xab9caf17ef6f4880
   rsp = 0x7fff001fef58
   rip = 0xab9caf17ef6f5c36
```

## CSE common sub-expressions

```
    t1 = (v2977 & v2996)
    t2 = zext<?>(v3357)
    t3 = zext<?>(v3365)
    t4 = zext<?>(v3370)
    t5 = zext<?>(v3390)
    t6 = zext<?>(v3398)
    t7 = (v3406 >> 0x17)
    t8 = zext<?>(v3444)
    t9 = zext<?>(v3447)
   t10 = concat(0x0, (((~(v3464) & ~(v3468)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, (((~(v3481) & ~(v3485)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3489)
   t13 = zext<?>(v3500)
   t14 = zext<?>(v3508)
   t15 = zext<?>(v3517)
   t16 = zext<?>(v3526)
   t17 = (v3518 << 0x17)
   t18 = (v3399 | v3534)
   t19 = (v3088 >> 0x2e)
   t20 = zext<?>(v3566)
   t21 = concat(0x0, (((~(v3594) & ~(v3598)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3602)
   t23 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3627)
   t25 = zext<?>(v3635)
   t26 = concat(0x0, (((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3660)
   t28 = zext<?>(v3669)
   t29 = concat(0x0, ((v3690 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3694)
   t31 = zext<?>(v3702)
   t32 = zext<?>(v3710)
   t33 = zext<?>(v3719)
   t34 = zext<?>(v3728)
   t35 = zext<?>(v3737)
   t36 = (v3746 & v3541)
   t37 = (v3738 << 0x2e)
   t38 = (v3748 | v3755)
   t39 = zext<?>(v3786)
   t40 = zext<?>(v3789)
   t41 = zext<?>(v3797)
   t42 = zext<?>(v3800)
   t43 = (v3808 >> 0x1f)
   t44 = zext<?>(v3819)
   t45 = zext<?>(v3822)
   t46 = zext<?>(v3840)
   t47 = zext<?>(v3843)
   t48 = (v3844 << 0x1f)
   t49 = (v3801 | v3854)
   t50 = zext<?>(v3868)
   t51 = (v3876 >> 0x3e)
   t52 = zext<?>(v3895)
   t53 = concat(extract<63:8>(v3896), (extract<7:0>(v3880) + zext<?>(v3889)))
   t54 = zext<?>(v3907)
   t55 = (v3908 << 0x3e)
   t56 = (v3861 & v3917)
   t57 = (v3919 - v3926)
   t58 = (v3928 + v3910)
   t59 = zext<?>(v3950)
   t60 = zext<?>(v3953)
   t61 = zext<?>(v3969)
   t62 = (v3970 << 0x1f)
   t63 = (v3954 | v3980)
   t64 = zext<?>(v3994)
   t65 = concat(extract<63:8>(v3880), (extract<7:0>(v3880) + zext<?>(v4004)))
   t66 = zext<?>(v4021)
   t67 = (v4022 << 0x3e)
   t68 = (v3987 & v3917)
   t69 = (v4071 | v4024)
   t70 = (v4247 - v4080)
   t71 = (v4080 - v3926)
   t72 = (v4371 + v4257)
   t73 = (v6183 ^ v6179)
   t74 = (v6185 * v6179)
   t75 = (v6196 >> 0x3c)
   t76 = (v6205 >> 0x20)
   t77 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t78 = (v6214 ^ v6192)
   t79 = (v6231 * v6179)
   t80 = (v6244 ^ v6242)
   t81 = (v6246 * v6242)
   t82 = (v6257 >> 0x3c)
   t83 = (v6266 >> 0x20)
   t84 = (v6268 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
   t85 = (v6275 ^ v6253)
   t86 = (v6282 * v6242)
   t87 = (v6289 ^ v6238)
   t88 = concat(0x0, ((v6339 == 1) ? 0x1 : 0x0))
   t89 = (v6345 ^ v6343)
   t90 = (v6349 * v6343)
   t91 = (v6360 >> 0x3c)
   t92 = (v6369 >> 0x20)
   t93 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
   t94 = (v6378 ^ v6356)
   t95 = (v6392 * v6343)
   t96 = (v6399 ^ v6238)
   t97 = concat(0x0, ((v6425 == 1) ? 0x1 : 0x0))
   t98 = (v6431 ^ v6429)
   t99 = (v6435 * v6429)
  t100 = (v6446 >> 0x3c)
  t101 = (v6455 >> 0x20)
  t102 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t103 = (v6464 ^ v6442)
  t104 = (v6471 * v6429)
  t105 = (v6478 ^ v6238)
  t106 = concat(0x0, ((v6504 == 1) ? 0x1 : 0x0))
  t107 = (v6433 ^ v6512)
  t108 = (v6514 * v6512)
  t109 = (v6525 >> 0x3c)
  t110 = (v6534 >> 0x20)
  t111 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
  t112 = zext<?>(v6550)
  t113 = (v6543 ^ v6521)
  t114 = (v6576 * v6512)
  t115 = (v6583 ^ v6238)
  t116 = (v6618 + v6610)
  t117 = (v6715 - v6706)
  t118 = (v6739 * v6713)
  t119 = (v6741 - v6731)
  t120 = concat(extract<63:8>(v6610), 0x1)
  t121 = (v7210 * v3090)
  t122 = (v7212 - v6757)
  t123 = (v7351 * v7353)
  t124 = (v7359 * v7353)
  t125 = (v7353 - v7365)
  t126 = (v7355 - v7381)
  t127 = (v7422 ^ v3194)
  t128 = (v7424 - v7381)
  t129 = (v7361 - v7381)
  t130 = (v7544 - v7542)
  t131 = (v7651 - v7567)
  t132 = -(v7567)
  t133 = (v7805 >> 0x33)
  t134 = (v7835 - v7807)
  t135 = -(v7875)
  t136 = -(v7922)
  t137 = (v8114 - v2792)
  t138 = (v8116 - v3319)
  t139 = (v8134 + v8132)
  t140 = -(v8169)
  t141 = (v7400 - v8169)
  t142 = (v8307 - v8309)
  t143 = (v8319 + v8309)
  t144 = (v8593 * v8763)
  t145 = (v8769 >> 0x20)
  t146 = (v8778 >> 0x3c)
  t147 = (v8771 >> (zext<64>(extract<7:0>(v8780)) & 0x3f))
  t148 = (v8787 ^ v8765)
  t149 = (v8805 * v8763)
  t150 = (v8812 ^ v8759)
  t151 = (v8605 << 0x33)
  t152 = (v8823 | v3016)
  t153 = concat(extract<63:8>(v8633), 0x1)
  t154 = (v8876 * v8816)
  t155 = (v8882 ^ v8759)
  t156 = (v8884 ^ v8878)
  t157 = zext<?>(v8898)
  t158 = (v8903 * v8816)
  t159 = (v8909 - v8905)
  t160 = (v8925 & v8874)
  t161 = (v8923 >> 0x27)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2247)
  t219 = extract<55:48>(v2247)
  t220 = extract<47:40>(v2247)
  t221 = extract<39:32>(v2247)
  t222 = extract<31:24>(v2247)
  t223 = extract<23:16>(v2247)
  t224 = extract<15:8>(v2247)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2996)
  t247 = extract<55:48>(v2996)
  t248 = extract<47:40>(v2996)
  t249 = extract<39:32>(v2996)
  t250 = extract<31:24>(v2996)
  t251 = extract<23:16>(v2996)
  t252 = extract<15:8>(v2996)
  t253 = extract<63:56>(v3009)
  t254 = extract<55:48>(v3009)
  t255 = extract<47:40>(v3009)
  t256 = extract<39:32>(v3009)
  t257 = extract<31:24>(v3009)
  t258 = extract<23:16>(v3009)
  t259 = extract<15:8>(v3009)
  t260 = extract<63:56>(v3090)
  t261 = extract<55:48>(v3090)
  t262 = extract<47:40>(v3090)
  t263 = extract<39:32>(v3090)
  t264 = extract<31:24>(v3090)
  t265 = extract<23:16>(v3090)
  t266 = extract<15:8>(v3090)
  t267 = extract<63:56>(v3103)
  t268 = extract<55:48>(v3103)
  t269 = extract<47:40>(v3103)
  t270 = extract<39:32>(v3103)
  t271 = extract<31:24>(v3103)
  t272 = extract<23:16>(v3103)
  t273 = extract<15:8>(v3103)
  t274 = extract<63:56>(v3116)
  t275 = extract<55:48>(v3116)
  t276 = extract<47:40>(v3116)
  t277 = extract<39:32>(v3116)
  t278 = extract<31:24>(v3116)
  t279 = extract<23:16>(v3116)
  t280 = extract<15:8>(v3116)
  t281 = extract<63:56>(v3129)
  t282 = extract<55:48>(v3129)
  t283 = extract<47:40>(v3129)
  t284 = extract<39:32>(v3129)
  t285 = extract<31:24>(v3129)
  t286 = extract<23:16>(v3129)
  t287 = extract<15:8>(v3129)
  t288 = extract<63:56>(v3142)
  t289 = extract<55:48>(v3142)
  t290 = extract<47:40>(v3142)
  t291 = extract<39:32>(v3142)
  t292 = extract<31:24>(v3142)
  t293 = extract<23:16>(v3142)
  t294 = extract<15:8>(v3142)
  t295 = extract<63:56>(v3155)
  t296 = extract<55:48>(v3155)
  t297 = extract<47:40>(v3155)
  t298 = extract<39:32>(v3155)
  t299 = extract<31:24>(v3155)
  t300 = extract<23:16>(v3155)
  t301 = extract<15:8>(v3155)
  t302 = extract<63:56>(v3181)
  t303 = extract<55:48>(v3181)
  t304 = extract<47:40>(v3181)
  t305 = extract<39:32>(v3181)
  t306 = extract<31:24>(v3181)
  t307 = extract<23:16>(v3181)
  t308 = extract<15:8>(v3181)
  t309 = extract<63:56>(v3194)
  t310 = extract<55:48>(v3194)
  t311 = extract<47:40>(v3194)
  t312 = extract<39:32>(v3194)
  t313 = extract<31:24>(v3194)
  t314 = extract<23:16>(v3194)
  t315 = extract<15:8>(v3194)
  t316 = extract<63:56>(v3016)
  t317 = extract<55:48>(v3016)
  t318 = extract<47:40>(v3016)
  t319 = extract<39:32>(v3016)
  t320 = extract<31:24>(v3016)
  t321 = extract<23:16>(v3016)
  t322 = extract<15:8>(v3016)
  t323 = (0x1ff040 | extract<31:0>(v3088))
  t324 = extract<31:0>((v3347 + v3088))
  t325 = (v3365 - v3357)
  t326 = (v3365 & 0x7fffff)
  t327 = (v3370 & 0x7fffff)
  t328 = extract<31:0>((v3428 + v3408))
  t329 = (0xfffe00 | extract<31:0>(v3408))
  t330 = (0x1ff040 - v3390)
  t331 = (v3398 - v3390)
  t332 = (v3444 + extract<31:0>(v3470))
  t333 = (v3489 & 0x7fffff)
  t334 = (v3489 - v3447)
  t335 = (v3508 - extract<31:0>(v3487))
  t336 = (0x7fffff & v3517)
  t337 = (0x1 | extract<31:0>(v3548))
  t338 = (0x7ffe00 - v3500)
  t339 = (extract<31:0>(v3408) + extract<31:0>(v3470))
  t340 = (v3602 & 0x7fffff)
  t341 = (extract<31:0>(v3625) & extract<31:0>(v3470))
  t342 = (v3627 | extract<31:0>(v3600))
  t343 = (v3526 - v3500)
  t344 = (v3447 + extract<31:0>(v3487))
  t345 = -(v3660)
  t346 = (v3669 & 0x7fffff)
  t347 = (extract<31:0>(v3692) & extract<31:0>(v3487))
  t348 = (v3694 | extract<31:0>(v3658))
  t349 = (v3702 + v3566)
  t350 = (0x1 + extract<31:0>(v3548))
  t351 = (v3719 + v3635)
  t352 = (v3728 - v3710)
  t353 = extract<63:56>(v3762)
  t354 = extract<55:48>(v3762)
  t355 = extract<47:40>(v3762)
  t356 = extract<39:32>(v3762)
  t357 = extract<31:24>(v3762)
  t358 = extract<23:16>(v3762)
  t359 = extract<15:8>(v3762)
  t360 = extract<31:0>(v3784)
  t361 = (v3786 & 0x7fffffff)
  t362 = extract<31:0>((0x48 + v3784))
  t363 = (v3797 & 0x7fffffff)
  t364 = extract<31:0>(v3812)
  t365 = (v3819 & 0x7fffffff)
  t366 = (v3800 - v3789)
  t367 = (v3840 + zext<?>(v3834))
  t368 = (v3843 & 0x7fffffff)
  t369 = (v3868 - v3822)
  t370 = extract<31:0>(v3880)
  t371 = (extract<7:0>(v3880) + zext<?>(v3889))
  t372 = zext<?>(v3906)
  t373 = extract<31:0>((0x58 + v3878))
  t374 = (v3950 & 0x7fffffff)
  t375 = (v3953 - v3789)
  t376 = (extract<31:0>(v3812) + zext<?>(v3963))
  t377 = (v3969 & 0x7fffffff)
  t378 = (v3994 - v3822)
  t379 = (extract<7:0>(v3880) + zext<?>(v4004))
  t380 = zext<?>(v4020)
  t381 = (v6317 - v6324)
  t382 = (v6403 - v6410)
  t383 = (v6482 - v6489)
  t384 = (extract<31:0>(v6510) & extract<31:0>(v6427))
  t385 = extract<63:56>(v7424)
  t386 = extract<55:48>(v7424)
  t387 = extract<47:40>(v7424)
  t388 = extract<39:32>(v7424)
  t389 = extract<31:24>(v7424)
  t390 = extract<23:16>(v7424)
  t391 = extract<15:8>(v7424)
  t392 = extract<63:56>(v7506)
  t393 = extract<55:48>(v7506)
  t394 = extract<47:40>(v7506)
  t395 = extract<39:32>(v7506)
  t396 = extract<31:24>(v7506)
  t397 = extract<23:16>(v7506)
  t398 = extract<15:8>(v7506)
  t399 = extract<63:56>(v7814)
  t400 = extract<55:48>(v7814)
  t401 = extract<47:40>(v7814)
  t402 = extract<39:32>(v7814)
  t403 = extract<31:24>(v7814)
  t404 = extract<23:16>(v7814)
  t405 = extract<15:8>(v7814)
  t406 = extract<63:56>(v8024)
  t407 = extract<55:48>(v8024)
  t408 = extract<47:40>(v8024)
  t409 = extract<39:32>(v8024)
  t410 = extract<31:24>(v8024)
  t411 = extract<23:16>(v8024)
  t412 = extract<15:8>(v8024)
  t413 = extract<63:56>(v8243)
  t414 = extract<55:48>(v8243)
  t415 = extract<47:40>(v8243)
  t416 = extract<39:32>(v8243)
  t417 = extract<31:24>(v8243)
  t418 = extract<23:16>(v8243)
  t419 = extract<15:8>(v8243)
  t420 = extract<63:56>(v8323)
  t421 = extract<55:48>(v8323)
  t422 = extract<47:40>(v8323)
  t423 = extract<39:32>(v8323)
  t424 = extract<31:24>(v8323)
  t425 = extract<23:16>(v8323)
  t426 = extract<15:8>(v8323)
  t427 = extract<63:56>(v8599)
  t428 = extract<55:48>(v8599)
  t429 = extract<47:40>(v8599)
  t430 = extract<39:32>(v8599)
  t431 = extract<31:24>(v8599)
  t432 = extract<23:16>(v8599)
  t433 = extract<15:8>(v8599)
  t434 = extract<63:56>(v8603)
  t435 = extract<55:48>(v8603)
  t436 = extract<47:40>(v8603)
  t437 = extract<39:32>(v8603)
  t438 = extract<31:24>(v8603)
  t439 = extract<23:16>(v8603)
  t440 = extract<15:8>(v8603)
  t441 = extract<63:56>(v8623)
  t442 = extract<55:48>(v8623)
  t443 = extract<47:40>(v8623)
  t444 = extract<39:32>(v8623)
  t445 = extract<31:24>(v8623)
  t446 = extract<23:16>(v8623)
  t447 = extract<15:8>(v8623)
  t448 = extract<63:56>(v8577)
  t449 = extract<55:48>(v8577)
  t450 = extract<47:40>(v8577)
  t451 = extract<39:32>(v8577)
  t452 = extract<31:24>(v8577)
  t453 = extract<23:16>(v8577)
  t454 = extract<15:8>(v8577)
  t455 = extract<63:56>(v8633)
  t456 = extract<55:48>(v8633)
  t457 = extract<47:40>(v8633)
  t458 = extract<39:32>(v8633)
  t459 = extract<31:24>(v8633)
  t460 = extract<23:16>(v8633)
  t461 = extract<15:8>(v8633)
  t462 = extract<63:56>(v8611)
  t463 = extract<55:48>(v8611)
  t464 = extract<47:40>(v8611)
  t465 = extract<39:32>(v8611)
  t466 = extract<31:24>(v8611)
  t467 = extract<23:16>(v8611)
  t468 = extract<15:8>(v8611)
  t469 = extract<63:56>(v8830)
  t470 = extract<55:48>(v8830)
  t471 = extract<47:40>(v8830)
  t472 = extract<39:32>(v8830)
  t473 = extract<31:24>(v8830)
  t474 = extract<23:16>(v8830)
  t475 = extract<15:8>(v8830)
  t476 = extract<63:56>(v8759)
  t477 = extract<55:48>(v8759)
  t478 = extract<47:40>(v8759)
  t479 = extract<39:32>(v8759)
  t480 = extract<31:24>(v8759)
  t481 = extract<23:16>(v8759)
  t482 = extract<15:8>(v8759)
  t483 = (extract<31:0>(v8816) * 0xb7752ab)
  t484 = extract<7:0>(v8905)
  t485 = (0x2 * extract<7:0>(v8905))
  t486 = (0x3 * extract<7:0>(v8905))
  t487 = (0x4 * extract<7:0>(v8905))
  t488 = (0x5 * extract<7:0>(v8905))
  t489 = (0x6 * extract<7:0>(v8905))
  t490 = (0x7 * extract<7:0>(v8905))
  t491 = (0x8 * extract<7:0>(v8905))
  t492 = (0x9 * extract<7:0>(v8905))
  t493 = (0xa * extract<7:0>(v8905))
  t494 = (0xb * extract<7:0>(v8905))
  t495 = (0xc * extract<7:0>(v8905))
  t496 = (0xd * extract<7:0>(v8905))
  t497 = (0xe * extract<7:0>(v8905))
  t498 = (0xf * extract<7:0>(v8905))
  t499 = (0x10 * extract<7:0>(v8905))
  t500 = (0x11 * extract<7:0>(v8905))
  t501 = (0x12 * extract<7:0>(v8905))
  t502 = (0x13 * extract<7:0>(v8905))
  t503 = (0x14 * extract<7:0>(v8905))
  t504 = (0x15 * extract<7:0>(v8905))
  t505 = (0x16 * extract<7:0>(v8905))
  t506 = (0x17 * extract<7:0>(v8905))
  t507 = (0x18 * extract<7:0>(v8905))
  t508 = (0x19 * extract<7:0>(v8905))
  t509 = (0x1a * extract<7:0>(v8905))
  t510 = (0x1b * extract<7:0>(v8905))
  t511 = (0x1c * extract<7:0>(v8905))
  t512 = (0x1d * extract<7:0>(v8905))
  t513 = (0x1e * extract<7:0>(v8905))
  t514 = (0x1f * extract<7:0>(v8905))
  t515 = (0x20 * extract<7:0>(v8905))
  t516 = (0x21 * extract<7:0>(v8905))
  t517 = (0x22 * extract<7:0>(v8905))
  t518 = (0x23 * extract<7:0>(v8905))
  t519 = (0x24 * extract<7:0>(v8905))
  t520 = (0x25 * extract<7:0>(v8905))
  t521 = (0x26 * extract<7:0>(v8905))
  t522 = (0x27 * extract<7:0>(v8905))
  t523 = (0x28 * extract<7:0>(v8905))
  t524 = (0x29 * extract<7:0>(v8905))
  t525 = (0x2a * extract<7:0>(v8905))
  t526 = (0x2b * extract<7:0>(v8905))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181006d5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a7e709: mov rbp, rsp
    rbp = v2770;

    // 0x180a7e713: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180a7e71b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180a7e72a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180a7e744: mov rsi, rdx
    rsi = v2820;

    // 0x180a7e766: mov rbx, rsi
    rbx = v2827;

    // 0x180a7e79b: sub rcx, rdi
    rcx = v2900;

    // 0x180a7e7a1: add rax, rdi
    rax = v2916;

    // 0x180a7e7ac: add rax, rcx
    rax = v2924;

    // 0x180a7e7d7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180a7e7e6: and rcx, rdi
    rcx = t1;

    // 0x180a7e7e9: mov r9, rcx
    r9 = v3009;

    // 0x180a7e80d: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a7e819: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a7e824: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180a7e829: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180a7e832: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180a7e83e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a7e84d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180a7e85c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180a7e86b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180a7e889: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180a7e895: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180a7e8da: sub rdi, rdx
    rdi = v3258;

    // 0x180a7e8e7: add rax, rdx
    rax = v3289;

    // 0x180a7e8ee: add rax, rdi
    rax = v3297;

    // 0x180a7e917: or esi, r13d
    rsi = t2;

    // 0x180a7e91a: lea edx, [rcx + r13]
    rdx = t3;

    // 0x180a7e91e: mov r8d, edx
    r8 = t3;

    // 0x180a7e921: sub edx, esi
    rdx = t4;

    // 0x180a7e92c: and r8d, esi
    r8 = t5;

    // 0x180a7e92f: and edx, esi
    rdx = t6;

    // 0x180a7e931: mov r9, r13
    r9 = v3088;

    // 0x180a7e934: shr r9, 0x17
    r9 = t7;

    // 0x180a7e938: mov rdi, rcx
    rdi = v3347;

    // 0x180a7e94c: lea r15d, [rdi + r9]
    r15 = t8;

    // 0x180a7e950: or edi, r9d
    rdi = t9;

    // 0x180a7e959: seta r10b
    r10 = t10;

    // 0x180a7e962: seta bl
    rbx = t11;

    // 0x180a7e965: add r15d, r10d
    r15 = t12;

    // 0x180a7e968: mov r14d, r15d
    r14 = t12;

    // 0x180a7e96b: and r14d, esi
    r14 = t13;

    // 0x180a7e96e: sub r15d, edi
    r15 = t14;

    // 0x180a7e971: sub r15d, ebx
    r15 = t15;

    // 0x180a7e974: and esi, r15d
    rsi = t16;

    // 0x180a7e977: shl r15, 0x17
    r15 = t17;

    // 0x180a7e97b: or rdx, r15
    rdx = t18;

    // 0x180a7e97e: shr r13, 0x2e
    r13 = t19;

    // 0x180a7e982: mov r8, rcx
    r8 = v3347;

    // 0x180a7e98c: or r15d, r13d
    r15 = t20;

    // 0x180a7e99c: seta r12b
    r12 = t21;

    // 0x180a7e9a0: add r9d, r10d
    r9 = t22;

    // 0x180a7e9ad: sete r11b
    r11 = t23;

    // 0x180a7e9b1: and r11d, r10d
    r11 = t24;

    // 0x180a7e9b4: or r11d, r12d
    r11 = t25;

    // 0x180a7e9bd: seta r9b
    r9 = t26;

    // 0x180a7e9c1: add edi, ebx
    rdi = t27;

    // 0x180a7e9c3: neg edi
    rdi = t28;

    // 0x180a7e9cd: sete sil
    rsi = t29;

    // 0x180a7e9d1: and esi, ebx
    rsi = t30;

    // 0x180a7e9d3: or esi, r9d
    rsi = t31;

    // 0x180a7e9d6: add esi, r15d
    rsi = t32;

    // 0x180a7e9d9: add r8d, r13d
    r8 = t33;

    // 0x180a7e9dc: add r8d, r11d
    r8 = t34;

    // 0x180a7e9df: sub r8d, esi
    r8 = t35;

    // 0x180a7e9ec: and rcx, rdx
    rcx = t36;

    // 0x180a7e9ef: shl r8, 0x2e
    r8 = t37;

    // 0x180a7e9f3: or rcx, r8
    rcx = t38;

    // 0x180a7ea0a: mov rax, qword ptr [rbp - 0x70]
    rax = v3181;

    // 0x180a7ea0e: mov edi, eax
    rdi = t39;

    // 0x180a7ea10: and edi, r8d
    rdi = t40;

    // 0x180a7ea13: lea ecx, [rax + 0x48]
    rcx = t41;

    // 0x180a7ea16: and ecx, r8d
    rcx = t42;

    // 0x180a7ea19: mov rdx, rax
    rdx = v3784;

    // 0x180a7ea1c: mov r9, rax
    r9 = v3784;

    // 0x180a7ea1f: shr rdx, 0x1f
    rdx = t43;

    // 0x180a7ea23: mov esi, edx
    rsi = t44;

    // 0x180a7ea25: and esi, r8d
    rsi = t45;

    // 0x180a7ea30: mov eax, edx
    rax = t46;

    // 0x180a7ea32: adc eax, 0
    rax = t47;

    // 0x180a7ea35: mov ebx, eax
    rbx = t47;

    // 0x180a7ea37: shl rax, 0x1f
    rax = t48;

    // 0x180a7ea3b: or rcx, rax
    rcx = t49;

    // 0x180a7ea3e: and ebx, r14d
    rbx = t50;

    // 0x180a7ea41: mov r8, r9
    r8 = v3810;

    // 0x180a7ea44: mov r10, r9
    r10 = v3810;

    // 0x180a7ea47: shr r8, 0x3e
    r8 = t51;

    // 0x180a7ea4d: mov eax, r8d
    rax = t52;

    // 0x180a7ea50: adc al, 0
    rax = t53;

    // 0x180a7ea52: movzx eax, al
    rax = t54;

    // 0x180a7ea55: shl rax, 0x3e
    rax = t55;

    // 0x180a7ea63: and rcx, r9
    rcx = t56;

    // 0x180a7ea6d: sub rcx, r13
    rcx = t57;

    // 0x180a7ea70: add rcx, rax
    rcx = t58;

    // 0x180a7ea73: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2888;

    // 0x180a7ea7b: lea eax, [r10 + 0x58]
    rax = t59;

    // 0x180a7ea7f: and eax, r14d
    rax = t60;

    // 0x180a7ea84: adc edx, 0
    rdx = t61;

    // 0x180a7ea87: mov edi, edx
    rdi = t61;

    // 0x180a7ea89: shl rdx, 0x1f
    rdx = t62;

    // 0x180a7ea8d: or rax, rdx
    rax = t63;

    // 0x180a7ea90: and edi, r14d
    rdi = t64;

    // 0x180a7ea99: adc r8b, 0
    r8 = t65;

    // 0x180a7ea9d: movzx edx, r8b
    rdx = t66;

    // 0x180a7eaa1: shl rdx, 0x3e
    rdx = t67;

    // 0x180a7eaaf: mov rdi, r11
    rdi = v4010;

    // 0x180a7eab2: xor rdi, rsi
    rdi = v4031;

    // 0x180a7eab9: mov rcx, rdi
    rcx = v4042;

    // 0x180a7eac0: mov r10, rdi
    r10 = v4042;

    // 0x180a7eaca: and rax, r9
    rax = t68;

    // 0x180a7eacd: mov r8, r9
    r8 = v3917;

    // 0x180a7ead0: or rax, rdx
    rax = t69;

    // 0x180a7eae4: mov rdi, r11
    rdi = v4010;

    // 0x180a7eae7: xor rdi, rsi
    rdi = v4098;

    // 0x180a7eaee: mov rcx, rdi
    rcx = v4109;

    // 0x180a7eaf5: mov rdx, rdi
    rdx = v4109;

    // 0x180a7eb13: mov rdi, r11
    rdi = v4010;

    // 0x180a7eb16: xor rdi, rsi
    rdi = v4156;

    // 0x180a7eb1d: mov rcx, rdi
    rcx = v4167;

    // 0x180a7eb24: mov r9, rdi
    r9 = v4167;

    // 0x180a7eb45: mov r15, r10
    r15 = v4094;

    // 0x180a7eb60: mov rdx, r12
    rdx = v4245;

    // 0x180a7eb63: sub rdx, rax
    rdx = t70;

    // 0x180a7eb66: sub rax, r13
    rax = t71;

    // 0x180a7eb6b: or rdi, rcx
    rdi = v4198;

    // 0x180a7eb7c: mov r9, r11
    r9 = v4010;

    // 0x180a7eb7f: xor r9, rdi
    r9 = v4281;

    // 0x180a7eb86: mov rcx, r9
    rcx = v4292;

    // 0x180a7eb8d: mov r10, r9
    r10 = v4292;

    // 0x180a7ebbc: imul rdx, rcx
    rdx = v4249;

    // 0x180a7ebc0: add rdx, rax
    rdx = t72;

    // 0x180a7ebc7: mov r10, r11
    r10 = v4010;

    // 0x180a7ebe5: mov rax, r11
    rax = v4010;

    // 0x180a7ec08: mov rcx, r9
    rcx = v4473;

    // 0x180a7ec12: mov rax, r11
    rax = v4010;

    // 0x180a7ec3b: mov r9, rax
    r9 = v4504;

    // 0x180a7ec6a: mov rcx, r14
    rcx = v4598;

    // 0x180a7ec75: mov r8, r14
    r8 = v4598;

    // 0x180a7ecde: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4420;

    // 0x180a7ed3d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4010;

    // 0x180a7edca: or rdx, r11
    rdx = v5167;

    // 0x180a7ede1: or rdx, rax
    rdx = v5183;

    // 0x180a7edf5: mov rdi, rdx
    rdi = v5199;

    // 0x180a7edf8: xor rdi, rax
    rdi = v5222;

    // 0x180a7edff: mov rcx, rdi
    rcx = v5233;

    // 0x180a7ee06: mov r11, rdi
    r11 = v5233;

    // 0x180a7ee29: mov rdi, rdx
    rdi = v5199;

    // 0x180a7ee2c: xor rdi, rax
    rdi = v5289;

    // 0x180a7ee33: mov rcx, rdi
    rcx = v5300;

    // 0x180a7ee3a: mov r9, rdi
    r9 = v5300;

    // 0x180a7ee58: mov r10, rdx
    r10 = v5199;

    // 0x180a7ee5b: xor r10, rax
    r10 = v5347;

    // 0x180a7ee62: mov rcx, r10
    rcx = v5358;

    // 0x180a7ee69: mov rdi, r10
    rdi = v5358;

    // 0x180a7ee94: xor rdx, rax
    rdx = v5414;

    // 0x180a7ee9b: mov rcx, rdx
    rcx = v5423;

    // 0x180a7eea2: mov r10, rdx
    r10 = v5423;

    // 0x180a7eee6: mov r11, rax
    r11 = v5527;

    // 0x180a7eee9: mov r15, rax
    r15 = v5527;

    // 0x180a7ef01: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x180a7ef08: mov rsi, rdx
    rsi = v5553;

    // 0x180a7ef0b: xor rsi, rax
    rsi = v5551;

    // 0x180a7ef12: mov rcx, rsi
    rcx = v5564;

    // 0x180a7ef19: mov rdi, rsi
    rdi = v5564;

    // 0x180a7ef23: imul r11, qword ptr [rbp - 0x28]
    r11 = v4600;

    // 0x180a7ef33: mov rbx, rdi
    rbx = v5612;

    // 0x180a7ef40: mov rdi, rdx
    rdi = v5553;

    // 0x180a7ef43: xor rdi, rsi
    rdi = v5618;

    // 0x180a7ef4a: mov rcx, rdi
    rcx = v5629;

    // 0x180a7ef51: mov rax, rdi
    rax = v5629;

    // 0x180a7ef65: mov r9, rdx
    r9 = v5553;

    // 0x180a7ef68: xor r9, r8
    r9 = v5658;

    // 0x180a7ef6f: mov rcx, r9
    rcx = v5669;

    // 0x180a7ef76: mov r10, r9
    r10 = v5669;

    // 0x180a7efa8: mov r8, rdx
    r8 = v5553;

    // 0x180a7efab: mov r13, rdx
    r13 = v5553;

    // 0x180a7efae: xor r8, rdi
    r8 = v5736;

    // 0x180a7efb5: mov rcx, r8
    rcx = v5749;

    // 0x180a7efbc: mov r9, r8
    r9 = v5749;

    // 0x180a7efdd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2888;

    // 0x180a7eff7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2855;

    // 0x180a7f022: add r14, rdi
    r14 = v5864;

    // 0x180a7f025: mov rdx, rdi
    rdx = v5842;

    // 0x180a7f03d: mov r8, r13
    r8 = v5740;

    // 0x180a7f040: xor r8, rsi
    r8 = v5900;

    // 0x180a7f047: mov rcx, r8
    rcx = v5911;

    // 0x180a7f04e: mov r9, r8
    r9 = v5911;

    // 0x180a7f07f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4010;

    // 0x180a7f083: xor rsi, rax
    rsi = v5977;

    // 0x180a7f08a: mov rcx, rsi
    rcx = v5988;

    // 0x180a7f091: mov r8, rsi
    r8 = v5988;

    // 0x180a7f0ac: mov rcx, r8
    rcx = v6046;

    // 0x180a7f0ba: mov rax, rdx
    rax = v5874;

    // 0x180a7f0bd: sub rax, r14
    rax = v6070;

    // 0x180a7f0ca: add rdi, rax
    rdi = v6080;

    // 0x180a7f0cd: mov rdx, rax
    rdx = v6072;

    // 0x180a7f0d7: mov r8, qword ptr [rbp - 0x80]
    r8 = v2807;

    // 0x180a7f0db: mov rsi, r10
    rsi = v5805;

    // 0x180a7f0f2: or rax, r8
    rax = v6107;

    // 0x180a7f0fd: lea rax, [rdx + rcx]
    rax = v6053;

    // 0x180a7f101: sub rax, rdi
    rax = v6169;

    // 0x180a7f10e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3181;

    // 0x180a7f112: mov r15, rdx
    r15 = v6181;

    // 0x180a7f115: xor r15, rbx
    r15 = t73;

    // 0x180a7f118: imul r15, rbx
    r15 = t74;

    // 0x180a7f11c: mov rcx, r15
    rcx = v6192;

    // 0x180a7f11f: shr rcx, 0x3c
    rcx = t75;

    // 0x180a7f123: mov r10, r15
    r10 = v6192;

    // 0x180a7f126: shr r10, 0x20
    r10 = t76;

    // 0x180a7f12a: shr r10, cl
    r10 = t77;

    // 0x180a7f13a: xor r10, r15
    r10 = t78;

    // 0x180a7f13d: imul r10, rbx
    r10 = t79;

    // 0x180a7f14b: mov rbx, rdx
    rbx = v6181;

    // 0x180a7f14e: xor rbx, rax
    rbx = t80;

    // 0x180a7f151: imul rbx, rax
    rbx = t81;

    // 0x180a7f155: mov rcx, rbx
    rcx = v6253;

    // 0x180a7f158: shr rcx, 0x3c
    rcx = t82;

    // 0x180a7f15c: mov r15, rbx
    r15 = v6253;

    // 0x180a7f15f: shr r15, 0x20
    r15 = t83;

    // 0x180a7f163: shr r15, cl
    r15 = t84;

    // 0x180a7f166: xor r15, rbx
    r15 = t85;

    // 0x180a7f169: imul r15, rax
    r15 = t86;

    // 0x180a7f16d: mov rax, qword ptr [rbp - 0x30]
    rax = v4353;

    // 0x180a7f17b: xor r15, r10
    r15 = t87;

    // 0x180a7f18d: sete bl
    rbx = t88;

    // 0x180a7f19a: mov r15, rdx
    r15 = v6181;

    // 0x180a7f19d: mov r8, rdx
    r8 = v6181;

    // 0x180a7f1a0: xor r15, rax
    r15 = t89;

    // 0x180a7f1a3: imul r15, rax
    r15 = t90;

    // 0x180a7f1a7: mov rcx, r15
    rcx = v6356;

    // 0x180a7f1aa: shr rcx, 0x3c
    rcx = t91;

    // 0x180a7f1ae: mov r13, r15
    r13 = v6356;

    // 0x180a7f1b1: shr r13, 0x20
    r13 = t92;

    // 0x180a7f1b5: shr r13, cl
    r13 = t93;

    // 0x180a7f1ba: xor r13, r15
    r13 = t94;

    // 0x180a7f1bd: imul r13, rax
    r13 = t95;

    // 0x180a7f1c1: xor r13, r10
    r13 = t96;

    // 0x180a7f1d3: sete dl
    rdx = t97;

    // 0x180a7f1e0: mov rax, r8
    rax = v6347;

    // 0x180a7f1e3: mov rsi, r8
    rsi = v6347;

    // 0x180a7f1e6: xor rax, r15
    rax = t98;

    // 0x180a7f1e9: imul rax, r15
    rax = t99;

    // 0x180a7f1ed: mov rcx, rax
    rcx = v6442;

    // 0x180a7f1f0: shr rcx, 0x3c
    rcx = t100;

    // 0x180a7f1f4: mov r13, rax
    r13 = v6442;

    // 0x180a7f1f7: shr r13, 0x20
    r13 = t101;

    // 0x180a7f1fb: shr r13, cl
    r13 = t102;

    // 0x180a7f1fe: xor r13, rax
    r13 = t103;

    // 0x180a7f201: imul r13, r15
    r13 = t104;

    // 0x180a7f205: xor r13, r10
    r13 = t105;

    // 0x180a7f223: sete r8b
    r8 = t106;

    // 0x180a7f231: xor rsi, r15
    rsi = t107;

    // 0x180a7f234: imul rsi, r15
    rsi = t108;

    // 0x180a7f238: mov rcx, rsi
    rcx = v6521;

    // 0x180a7f23b: shr rcx, 0x3c
    rcx = t109;

    // 0x180a7f23f: mov r11, rsi
    r11 = v6521;

    // 0x180a7f242: shr r11, 0x20
    r11 = t110;

    // 0x180a7f246: shr r11, cl
    r11 = t111;

    // 0x180a7f249: and r8d, edx
    r8 = t112;

    // 0x180a7f253: xor r11, rsi
    r11 = t113;

    // 0x180a7f256: imul r11, r15
    r11 = t114;

    // 0x180a7f25a: xor r11, r10
    r11 = t115;

    // 0x180a7f25d: add r11, qword ptr [rbp - 0xb8]
    r11 = v6587;

    // 0x180a7f264: sub r11, rdi
    r11 = v6594;

    // 0x180a7f267: sub r11, r9
    r11 = v6602;

    // 0x180a7f274: add rax, r11
    rax = t116;

    // 0x180a7f277: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5825;

    // 0x180a7f27b: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3075;

    // 0x180a7f282: add rcx, r14
    rcx = v6630;

    // 0x180a7f285: add rcx, rdi
    rcx = v6638;

    // 0x180a7f288: add rcx, r9
    rcx = v6646;

    // 0x180a7f28f: add rcx, rax
    rcx = v6654;

    // 0x180a7f296: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x180a7f2a3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3347;

    // 0x180a7f2ad: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3090;

    // 0x180a7f2b1: mov rcx, rdx
    rcx = v6713;

    // 0x180a7f2b4: sub rcx, rax
    rcx = t117;

    // 0x180a7f2b7: mov r15, qword ptr [rbp - 0x78]
    r15 = v2855;

    // 0x180a7f2bf: add rcx, rax
    rcx = v6706;

    // 0x180a7f2cc: imul r8, rdx
    r8 = t118;

    // 0x180a7f2d0: sub r8, rcx
    r8 = t119;

    // 0x180a7f2d8: add r8, rcx
    r8 = v6731;

    // 0x180a7f310: mov r9, rdx
    r9 = v6854;

    // 0x180a7f317: or rcx, r9
    rcx = v6864;

    // 0x180a7f327: sete r11b
    r11 = t120;

    // 0x180a7f35b: add rcx, rdx
    rcx = v6966;

    // 0x180a7f363: mov rax, qword ptr [rbp - 0x58]
    rax = v4010;

    // 0x180a7f3a4: mov rsi, rdx
    rsi = v7077;

    // 0x180a7f3ab: or r9, rsi
    r9 = v7087;

    // 0x180a7f3ae: mov rax, qword ptr [rbp - 0x50]
    rax = v4420;

    // 0x180a7f3e1: add r9, rdx
    r9 = v7194;

    // 0x180a7f3ee: imul rdx, qword ptr [rbp - 0x20]
    rdx = t121;

    // 0x180a7f3f3: sub rdx, r8
    rdx = t122;

    // 0x180a7f3f6: lea rax, [r8 + rcx]
    rax = v6757;

    // 0x180a7f3fa: sub r9, rcx
    r9 = v7202;

    // 0x180a7f3fd: sub rdx, rcx
    rdx = v7216;

    // 0x180a7f405: add rax, r9
    rax = v7224;

    // 0x180a7f408: sub rdx, r9
    rdx = v7234;

    // 0x180a7f40b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6295;

    // 0x180a7f40f: or rcx, qword ptr [rbp - 0x18]
    rcx = v6558;

    // 0x180a7f417: mov r8, rcx
    r8 = v7264;

    // 0x180a7f41e: add rdx, rax
    rdx = v7246;

    // 0x180a7f42b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6666;

    // 0x180a7f43c: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2673;

    // 0x180a7f454: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3103;

    // 0x180a7f45b: imul rax, rdx
    rax = t123;

    // 0x180a7f469: imul rcx, rdx
    rcx = t124;

    // 0x180a7f46d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3142;

    // 0x180a7f474: sub rdx, rdi
    rdx = t125;

    // 0x180a7f477: mov rsi, r15
    rsi = v6725;

    // 0x180a7f47e: add rdx, rdi
    rdx = v7365;

    // 0x180a7f49b: sub rax, rdx
    rax = t126;

    // 0x180a7f49e: mov r10, qword ptr [rbp - 0x28]
    r10 = v6017;

    // 0x180a7f4a6: mov rdi, rbx
    rdi = v7400;

    // 0x180a7f4a9: xor rdi, qword ptr [rbp - 0xa8]
    rdi = t127;

    // 0x180a7f4b4: sub rdi, rdx
    rdi = t128;

    // 0x180a7f4b7: sub rcx, rdx
    rcx = t129;

    // 0x180a7f4ba: add rdx, rax
    rdx = v7381;

    // 0x180a7f4bd: sub rdi, rax
    rdi = v7442;

    // 0x180a7f4c0: sub rcx, rax
    rcx = v7450;

    // 0x180a7f4c8: add rdx, rdi
    rdx = v7458;

    // 0x180a7f4cb: sub rcx, rdi
    rcx = v7474;

    // 0x180a7f4d2: add rcx, rdx
    rcx = v7486;

    // 0x180a7f4d9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5018;

    // 0x180a7f4e7: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3129;

    // 0x180a7f4ee: mov r15, qword ptr [rbp - 0x100]
    r15 = v3116;

    // 0x180a7f4f5: sub r15, r14
    r15 = t130;

    // 0x180a7f4f8: or r10, rsi
    r10 = v7375;

    // 0x180a7f4fb: mov rsi, r10
    rsi = v7554;

    // 0x180a7f502: add r14, rsi
    r14 = v7542;

    // 0x180a7f50e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5075;

    // 0x180a7f518: mov r11, rdi
    r11 = v7594;

    // 0x180a7f51f: or r8, r11
    r8 = v7535;

    // 0x180a7f545: mov r11, r8
    r11 = v7605;

    // 0x180a7f54b: sub r11, r14
    r11 = t131;

    // 0x180a7f54e: add r11, rdx
    r11 = v7658;

    // 0x180a7f555: or r12, rcx
    r12 = v7674;

    // 0x180a7f562: sub r12, r14
    r12 = t132;

    // 0x180a7f565: add r12, rdx
    r12 = v7704;

    // 0x180a7f568: mov rdx, r11
    rdx = v7666;

    // 0x180a7f56b: mov rax, qword ptr [rbp - 0x38]
    rax = v6107;

    // 0x180a7f573: add r14, rdx
    r14 = v7567;

    // 0x180a7f576: sub r12, rdx
    r12 = v7712;

    // 0x180a7f579: add rdx, rsi
    rdx = v7563;

    // 0x180a7f57c: sub r15, rdx
    r15 = v7546;

    // 0x180a7f57f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6134;

    // 0x180a7f587: add r14, r12
    r14 = v7728;

    // 0x180a7f58a: sub r15, r12
    r15 = v7752;

    // 0x180a7f592: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x180a7f59e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2996;

    // 0x180a7f5a5: shr rdx, cl
    rdx = t133;

    // 0x180a7f5a8: add r15, r14
    r15 = v7766;

    // 0x180a7f5b2: mov r15, r9
    r15 = v7327;

    // 0x180a7f5b5: mov r11, qword ptr [rbp - 0x108]
    r11 = v3155;

    // 0x180a7f5bc: sub r11, rdx
    r11 = t134;

    // 0x180a7f5bf: mov r12, r10
    r12 = v7554;

    // 0x180a7f5c6: mov rcx, rdi
    rcx = v7786;

    // 0x180a7f5d2: add rdx, r12
    rdx = v7807;

    // 0x180a7f5d5: sub r13, rdx
    r13 = t135;

    // 0x180a7f5dc: mov r8, qword ptr [rbp - 0x58]
    r8 = v4010;

    // 0x180a7f5e0: mov r14, r8
    r14 = v7895;

    // 0x180a7f5e6: add r12, r13
    r12 = v7891;

    // 0x180a7f5e9: sub r11, r12
    r11 = v7837;

    // 0x180a7f5ec: mov rcx, rdx
    rcx = v7875;

    // 0x180a7f5ef: sub r14, rdx
    r14 = t135;

    // 0x180a7f5f2: sub r14, r13
    r14 = v7924;

    // 0x180a7f5f5: mov rdx, r8
    rdx = v7895;

    // 0x180a7f5f8: sub rdx, rcx
    rdx = t136;

    // 0x180a7f5fb: sub rdx, r13
    rdx = v7942;

    // 0x180a7f5fe: add r13, rcx
    r13 = v7922;

    // 0x180a7f605: sub rdx, r14
    rdx = v7950;

    // 0x180a7f608: mov rcx, r11
    rcx = v7914;

    // 0x180a7f60b: sub rcx, r14
    rcx = v7978;

    // 0x180a7f60e: add r13, r14
    r13 = v7958;

    // 0x180a7f611: mov r9, qword ptr [rbp - 0x30]
    r9 = v6295;

    // 0x180a7f619: sub rcx, rdx
    rcx = v7980;

    // 0x180a7f61c: add r13, rdx
    r13 = v7988;

    // 0x180a7f61f: mov r11, qword ptr [rbp - 0x18]
    r11 = v6558;

    // 0x180a7f627: add r13, rcx
    r13 = v8010;

    // 0x180a7f631: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3168;

    // 0x180a7f64c: or rax, r11
    rax = v8018;

    // 0x180a7f64f: or rax, r10
    rax = v7554;

    // 0x180a7f652: or rax, r9
    rax = v7996;

    // 0x180a7f655: or rax, rsi
    rax = v7760;

    // 0x180a7f65c: add rcx, qword ptr [rbp - 0x140]
    rcx = v2977;

    // 0x180a7f66a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3181;

    // 0x180a7f66e: sub rcx, qword ptr [rbp - 0x120]
    rcx = t137;

    // 0x180a7f675: sub rcx, qword ptr [rbp - 0x118]
    rcx = t138;

    // 0x180a7f67c: mov rdx, rcx
    rdx = v8124;

    // 0x180a7f689: add rcx, rdx
    rcx = t139;

    // 0x180a7f690: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3347;

    // 0x180a7f69e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x180a7f6a5: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3009;

    // 0x180a7f6ac: sub rdx, rcx
    rdx = t140;

    // 0x180a7f6b3: sub rbx, rcx
    rbx = t141;

    // 0x180a7f6b6: add rcx, r10
    rcx = v8169;

    // 0x180a7f6b9: sub rbx, r10
    rbx = v8183;

    // 0x180a7f6bc: sub rdx, r10
    rdx = v8171;

    // 0x180a7f6bf: mov r8, qword ptr [rbp - 0x48]
    r8 = v6147;

    // 0x180a7f6c7: add rcx, rbx
    rcx = v8191;

    // 0x180a7f6ca: sub rdx, rbx
    rdx = v8207;

    // 0x180a7f6cd: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7264;

    // 0x180a7f6d5: add rdx, rcx
    rdx = v8221;

    // 0x180a7f6e8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5527;

    // 0x180a7f6fc: or rax, rsi
    rax = v8293;

    // 0x180a7f6ff: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3194;

    // 0x180a7f706: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7424;

    // 0x180a7f70a: sub rcx, rdx
    rcx = t142;

    // 0x180a7f70d: imul rax, rcx
    rax = v8311;

    // 0x180a7f711: add rax, rdx
    rax = t143;

    // 0x180a7f729: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6017;

    // 0x180a7f731: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6046;

    // 0x180a7f738: sub rdx, rax
    rdx = v8358;

    // 0x180a7f748: add rax, qword ptr [rbp - 0xb0]
    rax = v3075;

    // 0x180a7f760: add rdx, rcx
    rdx = v8388;

    // 0x180a7f76a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2855;

    // 0x180a7f786: add r10, rdi
    r10 = v8427;

    // 0x180a7f78d: sub rdi, r10
    rdi = v8423;

    // 0x180a7f79a: lea rcx, [rdi + rax]
    rcx = v8449;

    // 0x180a7f7a2: sub rdi, rcx
    rdi = v8441;

    // 0x180a7f7af: add rdx, rdi
    rdx = v8465;

    // 0x180a7f7b6: sub rdi, rdx
    rdi = v8457;

    // 0x180a7f7b9: add rdi, rax
    rdi = v8449;

    // 0x180a7f7c0: add r10, qword ptr [rbp - 0x148]
    r10 = v3056;

    // 0x180a7f7c7: add r10, rcx
    r10 = v8499;

    // 0x180a7f7ca: add r10, rdx
    r10 = v8507;

    // 0x180a7f7cd: add r10, rdi
    r10 = v8515;

    // 0x180a7f7e1: mov r12, r15
    r12 = v7833;

    // 0x180a7f7eb: pop rbp
    rbp = v2057;

    // 0x1803bdf60: mov rsp, r12
    rsp = v8549;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7288;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7506;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7814;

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
    r9 = v8024;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8095;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8148;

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
    rax = v8243;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8323;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d0ce: mov r13, rdx
    r13 = v8593;

    // 0x18005d0d1: mov r15, rcx
    r15 = v8591;

    // 0x18005d0de: imul rdx, rax
    rdx = t144;

    // 0x18005d0e2: mov rsi, rdx
    rsi = v8765;

    // 0x18005d0e5: shr rsi, 0x20
    rsi = t145;

    // 0x18005d0e9: mov rcx, rdx
    rcx = v8765;

    // 0x18005d0ec: shr rcx, 0x3c
    rcx = t146;

    // 0x18005d0f0: shr rsi, cl
    rsi = t147;

    // 0x18005d0f8: xor rsi, rdx
    rsi = t148;

    // 0x18005d0fb: imul rsi, rax
    rsi = t149;

    // 0x18005d0ff: xor rsi, r13
    rsi = t150;

    // 0x18005d102: shl r9, 0x33
    r9 = t151;

    // 0x18005d106: or r9, qword ptr [rsp + 0xc8]
    r9 = t152;

    // 0x18005d113: mov rbx, qword ptr [r9]
    rbx = 0x0;

    // 0x18005d11a: mov bpl, 1
    rbp = t153;

    // 0x18005d130: movabs rdi, 0x7fffffffff
    rdi = 0x7fffffffff;

    // 0x18005d144: imul rax, rsi
    rax = t154;

    // 0x18005d152: xor r12, r13
    r12 = t155;

    // 0x18005d155: xor r12, rax
    r12 = t156;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    rbp = t157;

    // 0x18005d168: imul rax, rsi
    rax = t158;

    // 0x18005d173: sub r13, rax
    r13 = t159;

    // 0x18005d176: mov r14, rcx
    r14 = v8850;

    // 0x18005d179: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005d17d: mov r8, r15
    r8 = v8761;

    // 0x18005d180: mov r9, r8
    r9 = v8923;

    // 0x18005d183: and r9, rdi
    r9 = t160;

    // 0x18005d186: shr r8, 0x27
    r8 = t161;

    // 0x18005d18a: mov rcx, r12
    rcx = v8891;

    // 0x18005d18d: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee7f = t169;
    *(uint8_t*)0x7fff001fee7e = t170;
    *(uint8_t*)0x7fff001fee7d = t171;
    *(uint8_t*)0x7fff001fee7c = t172;
    *(uint8_t*)0x7fff001fee7b = t173;
    *(uint8_t*)0x7fff001fee7a = t174;
    *(uint8_t*)0x7fff001fee79 = t175;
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
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001feebf = t183;
    *(uint8_t*)0x7fff001feebe = t184;
    *(uint8_t*)0x7fff001feebd = t185;
    *(uint8_t*)0x7fff001feebc = t186;
    *(uint8_t*)0x7fff001feebb = t187;
    *(uint8_t*)0x7fff001feeba = t188;
    *(uint8_t*)0x7fff001feeb9 = t189;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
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
    *(uint8_t*)0x7fff001feee7 = t197;
    *(uint8_t*)0x7fff001feee6 = t198;
    *(uint8_t*)0x7fff001feee5 = t199;
    *(uint8_t*)0x7fff001feee4 = t200;
    *(uint8_t*)0x7fff001feee3 = t201;
    *(uint8_t*)0x7fff001feee2 = t202;
    *(uint8_t*)0x7fff001feee1 = t203;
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
    *(uint8_t*)0x7fff001feeff = t204;
    *(uint8_t*)0x7fff001feefe = t205;
    *(uint8_t*)0x7fff001feefd = t206;
    *(uint8_t*)0x7fff001feefc = t207;
    *(uint8_t*)0x7fff001feefb = t208;
    *(uint8_t*)0x7fff001feefa = t209;
    *(uint8_t*)0x7fff001feef9 = t210;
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
    *(uint8_t*)0x7fff001fef0f = t211;
    *(uint8_t*)0x7fff001fef0e = t212;
    *(uint8_t*)0x7fff001fef0d = t213;
    *(uint8_t*)0x7fff001fef0c = t214;
    *(uint8_t*)0x7fff001fef0b = t215;
    *(uint8_t*)0x7fff001fef0a = t216;
    *(uint8_t*)0x7fff001fef09 = t217;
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
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef7f = t232;
    *(uint8_t*)0x7fff001fef7e = t233;
    *(uint8_t*)0x7fff001fef7d = t234;
    *(uint8_t*)0x7fff001fef7c = t235;
    *(uint8_t*)0x7fff001fef7b = t236;
    *(uint8_t*)0x7fff001fef7a = t237;
    *(uint8_t*)0x7fff001fef79 = t238;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d328c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181006d6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181006d7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a7e708: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a7e723: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x180a7e773: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb078d22d27ade74f;

    // 0x180a7e776: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180a7e787: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb078d22d27ade750;

    // 0x180a7e7a8: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x180a7e7bc: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x60;
    *(uint8_t*)0x7fff001fed06 = 0x6d;
    *(uint8_t*)0x7fff001fed05 = 0xc;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0x60;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0xf;
    *(uint64_t*)0x7fff001fed00 = v2957;

    // 0x180a7e7d0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x7;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v2977;

    // 0x180a7e7df: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t246;
    *(uint8_t*)0x7fff001fed26 = t247;
    *(uint8_t*)0x7fff001fed25 = t248;
    *(uint8_t*)0x7fff001fed24 = t249;
    *(uint8_t*)0x7fff001fed23 = t250;
    *(uint8_t*)0x7fff001fed22 = t251;
    *(uint8_t*)0x7fff001fed21 = t252;
    *(uint64_t*)0x7fff001fed20 = v2996;

    // 0x180a7e7ec: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t253;
    *(uint8_t*)0x7fff001fecfe = t254;
    *(uint8_t*)0x7fff001fecfd = t255;
    *(uint8_t*)0x7fff001fecfc = t256;
    *(uint8_t*)0x7fff001fecfb = t257;
    *(uint8_t*)0x7fff001fecfa = t258;
    *(uint8_t*)0x7fff001fecf9 = t259;
    *(uint64_t*)0x7fff001fecf8 = v3009;

    // 0x180a7e809: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2855;

    // 0x180a7e812: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v3056;

    // 0x180a7e81d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0x78;
    *(uint8_t*)0x7fff001fed85 = 0x10;
    *(uint8_t*)0x7fff001fed84 = 0x9d;
    *(uint8_t*)0x7fff001fed83 = 0x32;
    *(uint8_t*)0x7fff001fed82 = 0x36;
    *(uint8_t*)0x7fff001fed81 = 0xda;
    *(uint64_t*)0x7fff001fed80 = v3075;

    // 0x180a7e82e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t260;
    *(uint8_t*)0x7fff001fee16 = t261;
    *(uint8_t*)0x7fff001fee15 = t262;
    *(uint8_t*)0x7fff001fee14 = t263;
    *(uint8_t*)0x7fff001fee13 = t264;
    *(uint8_t*)0x7fff001fee12 = t265;
    *(uint8_t*)0x7fff001fee11 = t266;
    *(uint64_t*)0x7fff001fee10 = v3090;

    // 0x180a7e837: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t267;
    *(uint8_t*)0x7fff001fed4e = t268;
    *(uint8_t*)0x7fff001fed4d = t269;
    *(uint8_t*)0x7fff001fed4c = t270;
    *(uint8_t*)0x7fff001fed4b = t271;
    *(uint8_t*)0x7fff001fed4a = t272;
    *(uint8_t*)0x7fff001fed49 = t273;
    *(uint64_t*)0x7fff001fed48 = v3103;

    // 0x180a7e846: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v3116;

    // 0x180a7e855: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t281;
    *(uint8_t*)0x7fff001fed3e = t282;
    *(uint8_t*)0x7fff001fed3d = t283;
    *(uint8_t*)0x7fff001fed3c = t284;
    *(uint8_t*)0x7fff001fed3b = t285;
    *(uint8_t*)0x7fff001fed3a = t286;
    *(uint8_t*)0x7fff001fed39 = t287;
    *(uint64_t*)0x7fff001fed38 = v3129;

    // 0x180a7e864: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t288;
    *(uint8_t*)0x7fff001fed46 = t289;
    *(uint8_t*)0x7fff001fed45 = t290;
    *(uint8_t*)0x7fff001fed44 = t291;
    *(uint8_t*)0x7fff001fed43 = t292;
    *(uint8_t*)0x7fff001fed42 = t293;
    *(uint8_t*)0x7fff001fed41 = t294;
    *(uint64_t*)0x7fff001fed40 = v3142;

    // 0x180a7e873: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t295;
    *(uint8_t*)0x7fff001fed2e = t296;
    *(uint8_t*)0x7fff001fed2d = t297;
    *(uint8_t*)0x7fff001fed2c = t298;
    *(uint8_t*)0x7fff001fed2b = t299;
    *(uint8_t*)0x7fff001fed2a = t300;
    *(uint8_t*)0x7fff001fed29 = t301;
    *(uint64_t*)0x7fff001fed28 = v3155;

    // 0x180a7e882: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3168;

    // 0x180a7e891: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t302;
    *(uint8_t*)0x7fff001fedc6 = t303;
    *(uint8_t*)0x7fff001fedc5 = t304;
    *(uint8_t*)0x7fff001fedc4 = t305;
    *(uint8_t*)0x7fff001fedc3 = t306;
    *(uint8_t*)0x7fff001fedc2 = t307;
    *(uint8_t*)0x7fff001fedc1 = t308;
    *(uint64_t*)0x7fff001fedc0 = v3181;

    // 0x180a7e89d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t309;
    *(uint8_t*)0x7fff001fed8e = t310;
    *(uint8_t*)0x7fff001fed8d = t311;
    *(uint8_t*)0x7fff001fed8c = t312;
    *(uint8_t*)0x7fff001fed8b = t313;
    *(uint8_t*)0x7fff001fed8a = t314;
    *(uint8_t*)0x7fff001fed89 = t315;
    *(uint64_t*)0x7fff001fed88 = v3194;

    // 0x180a7e8ae: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001ff02f = t316;
    *(uint8_t*)0x7fff001ff02e = t317;
    *(uint8_t*)0x7fff001ff02d = t318;
    *(uint8_t*)0x7fff001ff02c = t319;
    *(uint8_t*)0x7fff001ff02b = t320;
    *(uint8_t*)0x7fff001ff02a = t321;
    *(uint8_t*)0x7fff001ff029 = t322;
    *(uint64_t*)0x7fff001ff028 = v3016;

    // 0x180a7e8bc: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x4f;
    *(uint8_t*)0x7fff001fedb6 = 0x12;
    *(uint8_t*)0x7fff001fedb5 = 0x9e;
    *(uint8_t*)0x7fff001fedb4 = 0x8f;
    *(uint8_t*)0x7fff001fedb3 = 0x55;
    *(uint8_t*)0x7fff001fedb2 = 0xe4;
    *(uint8_t*)0x7fff001fedb1 = 0x90;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x180a7e8dd: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x180a7e8fe: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0x47;
    *(uint8_t*)0x7fff001fed1d = 0x69;
    *(uint8_t*)0x7fff001fed1c = 0x93;
    *(uint8_t*)0x7fff001fed1b = 0xb7;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v3319;

    // 0x180a7e917: or esi, r13d
    *(bytes<0>*)<sym> = t323;

    // 0x180a7e91a: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t324;

    // 0x180a7e921: sub edx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x180a7e92c: and r8d, esi
    *(bytes<0>*)<sym> = t326;

    // 0x180a7e92f: and edx, esi
    *(bytes<0>*)<sym> = t327;

    // 0x180a7e93b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3347;

    // 0x180a7e94c: lea r15d, [rdi + r9]
    *(bytes<0>*)<sym> = t328;

    // 0x180a7e950: or edi, r9d
    *(bytes<0>*)<sym> = t329;

    // 0x180a7e956: cmp ebx, r8d
    *(bytes<0>*)<sym> = t330;

    // 0x180a7e95f: cmp edx, r8d
    *(bytes<0>*)<sym> = t331;

    // 0x180a7e965: add r15d, r10d
    *(bytes<0>*)<sym> = t332;

    // 0x180a7e96b: and r14d, esi
    *(bytes<0>*)<sym> = t333;

    // 0x180a7e96e: sub r15d, edi
    *(bytes<0>*)<sym> = t334;

    // 0x180a7e971: sub r15d, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x180a7e974: and esi, r15d
    *(bytes<0>*)<sym> = t336;

    // 0x180a7e98c: or r15d, r13d
    *(bytes<0>*)<sym> = t337;

    // 0x180a7e98f: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180a7e999: cmp r11d, r14d
    *(bytes<0>*)<sym> = t338;

    // 0x180a7e9a0: add r9d, r10d
    *(bytes<0>*)<sym> = t339;

    // 0x180a7e9a6: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t340;

    // 0x180a7e9b1: and r11d, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x180a7e9b4: or r11d, r12d
    *(bytes<0>*)<sym> = t342;

    // 0x180a7e9ba: cmp esi, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x180a7e9c1: add edi, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x180a7e9c3: neg edi
    *(bytes<0>*)<sym> = t345;

    // 0x180a7e9c7: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t346;

    // 0x180a7e9d1: and esi, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x180a7e9d3: or esi, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x180a7e9d6: add esi, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x180a7e9d9: add r8d, r13d
    *(bytes<0>*)<sym> = t350;

    // 0x180a7e9dc: add r8d, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x180a7e9df: sub r8d, esi
    *(bytes<0>*)<sym> = t352;

    // 0x180a7ea00: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t353;
    *(uint8_t*)0x7fff001ff026 = t354;
    *(uint8_t*)0x7fff001ff025 = t355;
    *(uint8_t*)0x7fff001ff024 = t356;
    *(uint8_t*)0x7fff001ff023 = t357;
    *(uint8_t*)0x7fff001ff022 = t358;
    *(uint8_t*)0x7fff001ff021 = t359;
    *(uint64_t*)0x7fff001ff020 = v3762;

    // 0x180a7ea0e: mov edi, eax
    *(bytes<0>*)<sym> = t360;

    // 0x180a7ea10: and edi, r8d
    *(bytes<0>*)<sym> = t361;

    // 0x180a7ea13: lea ecx, [rax + 0x48]
    *(bytes<0>*)<sym> = t362;

    // 0x180a7ea16: and ecx, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x180a7ea23: mov esi, edx
    *(bytes<0>*)<sym> = t364;

    // 0x180a7ea25: and esi, r8d
    *(bytes<0>*)<sym> = t365;

    // 0x180a7ea2e: cmp ecx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x180a7ea30: mov eax, edx
    *(bytes<0>*)<sym> = t364;

    // 0x180a7ea32: adc eax, 0
    *(bytes<0>*)<sym> = t367;

    // 0x180a7ea3e: and ebx, r14d
    *(bytes<0>*)<sym> = t368;

    // 0x180a7ea4b: cmp ebx, esi
    *(bytes<0>*)<sym> = t369;

    // 0x180a7ea4d: mov eax, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x180a7ea52: movzx eax, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x180a7ea7b: lea eax, [r10 + 0x58]
    *(bytes<0>*)<sym> = t373;

    // 0x180a7ea7f: and eax, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x180a7ea82: cmp eax, edi
    *(bytes<0>*)<sym> = t375;

    // 0x180a7ea84: adc edx, 0
    *(bytes<0>*)<sym> = t376;

    // 0x180a7ea90: and edi, r14d
    *(bytes<0>*)<sym> = t377;

    // 0x180a7ea93: cmp edi, esi
    *(bytes<0>*)<sym> = t378;

    // 0x180a7ea9d: movzx edx, r8b
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x180a7eb48: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4094;

    // 0x180a7ebab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ebb8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4353;

    // 0x180a7ebd3: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180a7ebee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4420;

    // 0x180a7ebf5: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180a7ebfa: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ec15: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4010;

    // 0x180a7ec1d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ec2c: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ec3e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4504;

    // 0x180a7ec5f: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4600;

    // 0x180a7ec66: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4619;

    // 0x180a7ec71: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4640;

    // 0x180a7ec86: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180a7ec9b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ecae: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ecd3: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ecec: cmp dword ptr [rbp - 0x38], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ecf4: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed1d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed28: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed47: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed59: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed71: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5018;

    // 0x180a7ed85: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7ed95: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5075;

    // 0x180a7eda1: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7eda7: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7edc3: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180a7eeec: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5527;

    // 0x180a7efff: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5825;

    // 0x180a7f014: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xb;
    *(uint8_t*)0x7fff001fedd6 = 0x67;
    *(uint8_t*)0x7fff001fedd5 = 0x54;
    *(uint8_t*)0x7fff001fedd4 = 0x46;
    *(uint8_t*)0x7fff001fedd3 = 0xf4;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x37;
    *(uint64_t*)0x7fff001fedd0 = v5846;

    // 0x180a7f06e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2cc0466ea6e303f1;

    // 0x180a7f09d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6017;

    // 0x180a7f0af: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xcc;
    *(uint8_t*)0x7fff001fed6e = 0xa3;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0xd;
    *(uint8_t*)0x7fff001fed6b = 0x5b;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0xf5;
    *(uint64_t*)0x7fff001fed68 = v6046;

    // 0x180a7f0d0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6072;

    // 0x180a7f0e1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6107;

    // 0x180a7f0ee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6134;

    // 0x180a7f0f5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6147;

    // 0x180a7f173: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6295;

    // 0x180a7f18a: cmp r15, rax
    *(bytes<0>*)<sym> = t381;

    // 0x180a7f1d0: cmp r13, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x180a7f215: cmp r13, rax
    *(bytes<0>*)<sym> = t383;

    // 0x180a7f249: and r8d, edx
    *(bytes<0>*)<sym> = t384;

    // 0x180a7f24f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6558;

    // 0x180a7f292: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6666;

    // 0x180a7f2ff: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f307: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180a7f32e: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f38e: cmp dword ptr [rbp - 0x8c], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180a7f399: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180a7f3b7: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f3ca: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f41a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7264;

    // 0x180a7f438: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x9f;
    *(uint8_t*)0x7fff001fee26 = 0x22;
    *(uint8_t*)0x7fff001fee25 = 0xca;
    *(uint8_t*)0x7fff001fee24 = 0x8d;
    *(uint8_t*)0x7fff001fee23 = 0xc9;
    *(uint8_t*)0x7fff001fee22 = 0xce;
    *(uint8_t*)0x7fff001fee21 = 0xc7;
    *(uint64_t*)0x7fff001fee20 = v7308;

    // 0x180a7f443: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = 0x9f;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0xc9;
    *(uint8_t*)0x7fff001fee42 = 0xce;
    *(uint8_t*)0x7fff001fee41 = 0xc7;
    *(uint64_t*)0x7fff001fee40 = v7308;

    // 0x180a7f446: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7288;

    // 0x180a7f4b0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t385;
    *(uint8_t*)0x7fff001fede6 = t386;
    *(uint8_t*)0x7fff001fede5 = t387;
    *(uint8_t*)0x7fff001fede4 = t388;
    *(uint8_t*)0x7fff001fede3 = t389;
    *(uint8_t*)0x7fff001fede2 = t390;
    *(uint8_t*)0x7fff001fede1 = t391;
    *(uint64_t*)0x7fff001fede0 = v7424;

    // 0x180a7f4d5: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v7506;

    // 0x180a7f507: cmp r8d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f522: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7f5ab: mov qword ptr [r9 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t399;
    *(uint8_t*)0x7fff001feec6 = t400;
    *(uint8_t*)0x7fff001feec5 = t401;
    *(uint8_t*)0x7fff001feec4 = t402;
    *(uint8_t*)0x7fff001feec3 = t403;
    *(uint8_t*)0x7fff001feec2 = t404;
    *(uint8_t*)0x7fff001feec1 = t405;
    *(uint64_t*)0x7fff001feec0 = v7814;

    // 0x180a7f62a: mov qword ptr [r15 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t406;
    *(uint8_t*)0x7fff001fef0e = t407;
    *(uint8_t*)0x7fff001fef0d = t408;
    *(uint8_t*)0x7fff001fef0c = t409;
    *(uint8_t*)0x7fff001fef0b = t410;
    *(uint8_t*)0x7fff001fef0a = t411;
    *(uint8_t*)0x7fff001fef09 = t412;
    *(uint64_t*)0x7fff001fef08 = v8024;

    // 0x180a7f663: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x7;
    *(uint8_t*)0x7fff001fef3d = 0xff;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0xff;
    *(uint8_t*)0x7fff001fef3a = 0xff;
    *(uint8_t*)0x7fff001fef39 = 0xff;
    *(uint64_t*)0x7fff001fef38 = v8095;

    // 0x180a7f697: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v8148;

    // 0x180a7f6d8: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
    *(uint64_t*)0x7fff001fefb0 = v8243;

    // 0x180a7f714: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
    *(uint64_t*)0x7fff001fefb8 = v8323;

    // 0x180a7f763: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8400;

    // 0x1803bdf63: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x1803bdf68;

    // 0x1803bdf70: call 0x18005d0be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x1803bdf75;

    // 0x18005d0be: push r15
    *(uint8_t*)0x7fff001feff7 = t427;
    *(uint8_t*)0x7fff001feff6 = t428;
    *(uint8_t*)0x7fff001feff5 = t429;
    *(uint8_t*)0x7fff001feff4 = t430;
    *(uint8_t*)0x7fff001feff3 = t431;
    *(uint8_t*)0x7fff001feff2 = t432;
    *(uint8_t*)0x7fff001feff1 = t433;
    *(uint64_t*)0x7fff001feff0 = v8599;

    // 0x18005d0c0: push r14
    *(uint8_t*)0x7fff001fefef = t434;
    *(uint8_t*)0x7fff001fefee = t435;
    *(uint8_t*)0x7fff001fefed = t436;
    *(uint8_t*)0x7fff001fefec = t437;
    *(uint8_t*)0x7fff001fefeb = t438;
    *(uint8_t*)0x7fff001fefea = t439;
    *(uint8_t*)0x7fff001fefe9 = t440;
    *(uint64_t*)0x7fff001fefe8 = v8603;

    // 0x18005d0c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v8623;

    // 0x18005d0c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v8613;

    // 0x18005d0c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint64_t*)0x7fff001fefd0 = v8619;

    // 0x18005d0c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t448;
    *(uint8_t*)0x7fff001fefce = t449;
    *(uint8_t*)0x7fff001fefcd = t450;
    *(uint8_t*)0x7fff001fefcc = t451;
    *(uint8_t*)0x7fff001fefcb = t452;
    *(uint8_t*)0x7fff001fefca = t453;
    *(uint8_t*)0x7fff001fefc9 = t454;
    *(uint64_t*)0x7fff001fefc8 = v8577;

    // 0x18005d0c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t455;
    *(uint8_t*)0x7fff001fefc6 = t456;
    *(uint8_t*)0x7fff001fefc5 = t457;
    *(uint8_t*)0x7fff001fefc4 = t458;
    *(uint8_t*)0x7fff001fefc3 = t459;
    *(uint8_t*)0x7fff001fefc2 = t460;
    *(uint8_t*)0x7fff001fefc1 = t461;
    *(uint64_t*)0x7fff001fefc0 = v8633;

    // 0x18005d0c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t462;
    *(uint8_t*)0x7fff001fefbe = t463;
    *(uint8_t*)0x7fff001fefbd = t464;
    *(uint8_t*)0x7fff001fefbc = t465;
    *(uint8_t*)0x7fff001fefbb = t466;
    *(uint8_t*)0x7fff001fefba = t467;
    *(uint8_t*)0x7fff001fefb9 = t468;
    *(uint64_t*)0x7fff001fefb8 = v8611;

    // 0x18005d0f3: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8583;

    // 0x18005d10e: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v8830;

    // 0x18005d11d: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d121: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v8759;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    *(bytes<0>*)<sym> = t483;

    // 0x18005d18d: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd1;
    *(uint64_t*)0x7fff001fef58 = 0x18005d190;

    // 0xab9caf17ef6f4880: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xab9caf17ef6f4882: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xab9caf17ef6f4884: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xab9caf17ef6f4886: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xab9caf17ef6f4888: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xab9caf17ef6f488a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xab9caf17ef6f488c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xab9caf17ef6f488e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xab9caf17ef6f4890: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xab9caf17ef6f4892: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xab9caf17ef6f4894: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xab9caf17ef6f4896: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xab9caf17ef6f4898: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xab9caf17ef6f489a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xab9caf17ef6f489c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xab9caf17ef6f489e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xab9caf17ef6f48a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xab9caf17ef6f48a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xab9caf17ef6f48a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xab9caf17ef6f48a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xab9caf17ef6f48a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xab9caf17ef6f48aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xab9caf17ef6f48ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xab9caf17ef6f48ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xab9caf17ef6f48b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xab9caf17ef6f48b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xab9caf17ef6f48b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xab9caf17ef6f48b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xab9caf17ef6f48b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xab9caf17ef6f48ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xab9caf17ef6f48bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xab9caf17ef6f48be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xab9caf17ef6f48c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xab9caf17ef6f48c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xab9caf17ef6f48c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xab9caf17ef6f48c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xab9caf17ef6f48c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xab9caf17ef6f48ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xab9caf17ef6f48cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xab9caf17ef6f48ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xab9caf17ef6f48d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xab9caf17ef6f48d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xab9caf17ef6f48d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;
```
