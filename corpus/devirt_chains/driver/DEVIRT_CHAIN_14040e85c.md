# Devirtualized pseudocode — chain driver_14040e85c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e85c` |
| seed | `0xad52e275cd47068e` |
| insns_emulated | `4000` |
| expected_insns | `1101` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a254ff50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1025 |
| raw mem_writes | 6884 |
| stmts after lifting | 7909 |
| constant-only writes before fold | 6921 |
| constant-only writes after fold  | 6921 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 6322 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a254ff52
```

## CSE common sub-expressions

```
    t1 = (v2958 * v2792)
    t2 = zext<?>(v2966)
    t3 = zext<?>(v2969)
    t4 = zext<?>(v2979)
    t5 = zext<?>(v2982)
    t6 = zext<?>(v2991)
    t7 = zext<?>(v3005)
    t8 = zext<?>(v3014)
    t9 = (v3022 >> 0x18)
   t10 = zext<?>(v3031)
   t11 = zext<?>(v3034)
   t12 = (v2977 >> 0x18)
   t13 = concat(0x0, ((v3068 == 0) ? 0x1 : 0x0))
   t14 = concat(0x0, (((~(v3088) & ~(v3092)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3103)
   t16 = zext<?>(v3112)
   t17 = zext<?>(v3121)
   t18 = (v3122 << 0x18)
   t19 = (v3015 | v3143)
   t20 = (v3159 & v3157)
   t21 = (v3150 >> 0x16)
   t22 = (v3168 & v3157)
   t23 = zext<?>(v3184)
   t24 = zext<?>(v3193)
   t25 = (v3161 * 0x1758e2)
   t26 = (v3212 >> 0x16)
   t27 = (v3175 * 0x346dc)
   t28 = (v3225 << 0x16)
   t29 = (v3175 * 0x1758e2)
   t30 = (v3175 * 0x6594b)
   t31 = (v3253 >> 0x16)
   t32 = (v3161 * 0x346dc)
   t33 = (v3161 * 0x6594b)
   t34 = (v3249 << 0x16)
   t35 = (v3281 + v3277)
   t36 = (v3298 & v3296)
   t37 = concat(0x0, (((~(v3316) & ~(v3320)) == 1) ? 0x1 : 0x0))
   t38 = (v3208 << 0x16)
   t39 = (v3324 + v3288)
   t40 = (v3214 + v3234)
   t41 = (v3339 + v3255)
   t42 = (v3227 + v3262)
   t43 = (v3363 & v3355)
   t44 = (v3347 + v3355)
   t45 = (v3331 & v3296)
   t46 = ((v3372 + v3322) + zext<?>(v3389))
   t47 = (v3403 & v3296)
   t48 = zext<?>(v3416)
   t49 = (v2960 >> 0x30)
   t50 = (v3431 >> 0x30)
   t51 = concat(0x0, ((v3485 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3485 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3491)
   t54 = zext<?>(v3499)
   t55 = concat(0x0, (((~(v3516) & ~(v3520)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3524)
   t57 = zext<?>(v3529)
   t58 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3554)
   t60 = zext<?>(v3562)
   t61 = zext<?>(v3570)
   t62 = zext<?>(v3579)
   t63 = zext<?>(v3584)
   t64 = zext<?>(v3593)
   t65 = zext<?>(v3602)
   t66 = zext<?>(v3610)
   t67 = zext<?>(v3618)
   t68 = (v3619 * 0x1758e2)
   t69 = (v3630 << 0x16)
   t70 = (v3619 * 0x6594b)
   t71 = (v3632 + v3639)
   t72 = (v3395 + v3643)
   t73 = (v3651 & v3659)
   t74 = (v3668 >> 0x1f)
   t75 = (v3221 >> 0x16)
   t76 = concat(0x0, (((~(v3693) & ~(v3697)) == 1) ? 0x1 : 0x0))
   t77 = (v3643 & v3659)
   t78 = zext<?>(v3708)
   t79 = (v3626 >> 0x16)
   t80 = concat(0x0, (((~(v3729) & ~(v3733)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v3745)
   t82 = zext<?>(v3754)
   t83 = zext<?>(v3763)
   t84 = zext<?>(v3780)
   t85 = zext<?>(v3789)
   t86 = zext<?>(v3797)
   t87 = zext<?>(v3805)
   t88 = (v3813 << 0x16)
   t89 = (v3815 - v3806)
   t90 = (v3806 * 0x3fd8f0)
   t91 = (v3834 << 0x16)
   t92 = zext<?>(v3845)
   t93 = (v3846 * 0x3fd8f0)
   t94 = (v3857 << 0x16)
   t95 = (v3859 + v3830)
   t96 = (v3876 & v3874)
   t97 = (v3866 + v3836)
   t98 = (v3885 & v3874)
   t99 = zext<?>(v3900)
  t100 = zext<?>(v3908)
  t101 = zext<?>(v3917)
  t102 = zext<?>(v3926)
  t103 = zext<?>(v3935)
  t104 = (v3822 >> 0x16)
  t105 = zext<?>(v3950)
  t106 = zext<?>(v3959)
  t107 = concat(0x0, (((~(v3977) & ~(v3981)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v3993)
  t109 = (v3994 << 0x2c)
  t110 = (v4002 | v3893)
  t111 = concat(extract<63:8>(v4948), 0x0)
  t112 = (v6603 ^ v6601)
  t113 = (v6605 * v6601)
  t114 = (v6616 >> 0x3c)
  t115 = (v6625 >> 0x20)
  t116 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t117 = (v6634 ^ v6612)
  t118 = (v6650 ^ v6648)
  t119 = (v6652 * v6648)
  t120 = (v6663 >> 0x3c)
  t121 = (v6672 >> 0x20)
  t122 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t123 = (v6641 * v6601)
  t124 = (v6681 ^ v6659)
  t125 = (v6692 * v6648)
  t126 = (v6688 ^ v6699)
  t127 = (v6712 ^ v6710)
  t128 = (v6714 * v6710)
  t129 = (v6725 >> 0x3c)
  t130 = (v6734 >> 0x20)
  t131 = (v6736 >> (zext<64>(extract<7:0>(v6727)) & 0x3f))
  t132 = (v6750 ^ v6703)
  t133 = (v6743 ^ v6721)
  t134 = (v6759 * v6710)
  t135 = (v6766 ^ v6699)
  t136 = (v6777 ^ v6770)
  t137 = (v6779 | v6752)
  t138 = concat(extract<63:8>(v6849), ((v6854 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v6849), 0x0)
  t140 = (v6867 ^ v6865)
  t141 = (v6869 * v6865)
  t142 = (v6880 >> 0x3c)
  t143 = (v6889 >> 0x20)
  t144 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t145 = (v6898 ^ v6876)
  t146 = (v6905 * v6865)
  t147 = (v6912 ^ v6699)
  t148 = concat(0x0, ((v6931 == 1) ? 0x1 : 0x0))
  t149 = (v6950 ^ v6948)
  t150 = (v6952 * v6948)
  t151 = (v6963 >> 0x3c)
  t152 = (v6972 >> 0x20)
  t153 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t154 = (v6981 ^ v6959)
  t155 = (v6988 * v6948)
  t156 = (v6995 ^ v6699)
  t157 = (v7040 + v7032)
  t158 = (v7099 - v7101)
  t159 = (v7172 >> 0x2c)
  t160 = (v7174 - v7101)
  t161 = (v5121 - v7265)
  t162 = (v7265 * v7281)
  t163 = zext<?>(v7318)
  t164 = zext<?>(v7323)
  t165 = zext<?>(v7331)
  t166 = zext<?>(v7336)
  t167 = zext<?>(v7345)
  t168 = zext<?>(v7350)
  t169 = zext<?>(v7358)
  t170 = zext<?>(v7366)
  t171 = (v7374 >> 0x18)
  t172 = zext<?>(v7383)
  t173 = zext<?>(v7386)
  t174 = (v7396 >> 0x18)
  t175 = zext<?>(v7405)
  t176 = zext<?>(v7408)
  t177 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v6916), 0x4e)
  t180 = zext<?>(v7460)
  t181 = zext<?>(v7471)
  t182 = zext<?>(v7479)
  t183 = zext<?>(v7488)
  t184 = zext<?>(v7497)
  t185 = (v7489 << 0x18)
  t186 = (v7367 | v7505)
  t187 = (v7519 >> 0x30)
  t188 = (v7170 >> 0x30)
  t189 = zext<?>(v7535)
  t190 = zext<?>(v7538)
  t191 = concat(0x0, (((~(v7555) & ~(v7559)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7563)
  t193 = concat(0x0, ((v7584 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7588)
  t195 = zext<?>(v7596)
  t196 = concat(0x0, (((~(v7613) & ~(v7617)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7662)
  t198 = zext<?>(v7671)
  t199 = concat(0x0, ((v7692 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7696)
  t201 = zext<?>(v7704)
  t202 = zext<?>(v7712)
  t203 = zext<?>(v7721)
  t204 = zext<?>(v7726)
  t205 = zext<?>(v7735)
  t206 = zext<?>(v7744)
  t207 = (v7753 & v7512)
  t208 = (v7745 << 0x30)
  t209 = (v7755 | v7762)
  t210 = concat(extract<63:8>(v7672), 0x59)
  t211 = concat(extract<63:8>(v7672), 0xa6)
  t212 = (v7807 - v7769)
  t213 = (v7817 + v7769)
  t214 = (v7870 - v7862)
  t215 = (v7933 - v7321)
  t216 = (v7943 + v7321)
  t217 = (v8098 - v8096)
  t218 = (v8112 * v8096)
  t219 = (v6999 - v8207)
  t220 = (v8245 + v8237)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2403)
  t285 = extract<55:48>(v2403)
  t286 = extract<47:40>(v2403)
  t287 = extract<39:32>(v2403)
  t288 = extract<31:24>(v2403)
  t289 = extract<23:16>(v2403)
  t290 = extract<15:8>(v2403)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2792)
  t306 = extract<55:48>(v2792)
  t307 = extract<47:40>(v2792)
  t308 = extract<39:32>(v2792)
  t309 = extract<31:24>(v2792)
  t310 = extract<23:16>(v2792)
  t311 = extract<15:8>(v2792)
  t312 = extract<31:0>(v2960)
  t313 = (v2966 & 0xffffff)
  t314 = (v2979 - extract<31:0>(v2977))
  t315 = extract<31:0>(v2977)
  t316 = extract<63:56>(v2977)
  t317 = extract<55:48>(v2977)
  t318 = extract<47:40>(v2977)
  t319 = extract<39:32>(v2977)
  t320 = extract<31:24>(v2977)
  t321 = extract<23:16>(v2977)
  t322 = extract<15:8>(v2977)
  t323 = -(v2991)
  t324 = (v2982 & 0xffffff)
  t325 = extract<31:0>(v3024)
  t326 = (v3031 & 0xffffff)
  t327 = extract<31:24>(v3034)
  t328 = extract<23:16>(v3034)
  t329 = extract<15:8>(v3034)
  t330 = (v3005 & 0xffffff)
  t331 = extract<31:0>(v3070)
  t332 = (v2969 - v3014)
  t333 = extract<31:0>(v3094)
  t334 = (extract<31:0>(v3049) + extract<31:0>(v3070))
  t335 = (extract<31:0>(v3024) - v3103)
  t336 = (v3112 + extract<31:0>(v3094))
  t337 = -(v3103)
  t338 = (v3121 & 0xffffff)
  t339 = extract<31:24>(v3193)
  t340 = extract<23:16>(v3193)
  t341 = extract<15:8>(v3193)
  t342 = extract<63:56>(v3234)
  t343 = extract<55:48>(v3234)
  t344 = extract<47:40>(v3234)
  t345 = extract<39:32>(v3234)
  t346 = extract<31:24>(v3234)
  t347 = extract<23:16>(v3234)
  t348 = extract<15:8>(v3234)
  t349 = extract<63:56>(v3262)
  t350 = extract<55:48>(v3262)
  t351 = extract<47:40>(v3262)
  t352 = extract<39:32>(v3262)
  t353 = extract<31:24>(v3262)
  t354 = extract<23:16>(v3262)
  t355 = extract<15:8>(v3262)
  t356 = (v3277 - v3300)
  t357 = (v3380 - v3300)
  t358 = (v3193 >> 0x14)
  t359 = (v3184 & 0xffffff)
  t360 = (extract<31:0>(v3489) & extract<31:0>(v3070))
  t361 = (v3491 | extract<31:0>(v3487))
  t362 = (v3034 - v3193)
  t363 = (v3524 - v3103)
  t364 = (v3529 & 0xffffff)
  t365 = (extract<31:0>(v3552) & v3524)
  t366 = (v3554 | extract<31:0>(v3522))
  t367 = (v3499 + extract<31:0>(v3433))
  t368 = (v3570 * 0xb251d3b3)
  t369 = (v3579 + extract<31:0>(v3424))
  t370 = (v3584 + v3562)
  t371 = (v3593 << 0x4)
  t372 = (v3602 | v3416)
  t373 = (v3610 & 0xfffff)
  t374 = (v3262 - v3365)
  t375 = (v3618 * 0x346dc)
  t376 = (v3639 - v3701)
  t377 = (v3405 - v3365)
  t378 = ((extract<31:0>(v3677) + extract<31:0>(v3699)) + zext<?>(v3739))
  t379 = (extract<31:0>(v3713) + v3708)
  t380 = (v3754 + v3745)
  t381 = (v3661 - v3701)
  t382 = ((extract<31:0>(v3735) + v3763) + zext<?>(v3774))
  t383 = (v3780 << 0xd)
  t384 = (extract<31:0>(v3670) | v3789)
  t385 = (v3797 & 0x3fffff)
  t386 = (v3789 >> 0x16)
  t387 = (v3789 & 0xffc00000)
  t388 = (v3900 - v3845)
  t389 = (v3908 + extract<31:0>(v3822))
  t390 = (extract<31:0>(v3836) + v3917)
  t391 = (extract<31:0>(v3853) >> 0x16)
  t392 = (extract<31:0>(v3943) + v3935)
  t393 = (v3950 + v3926)
  t394 = (v3830 - v3878)
  t395 = (v3893 - v3878)
  t396 = ((extract<31:0>(v3983) + v3959) + zext<?>(v3987))
  t397 = extract<63:56>(v4009)
  t398 = extract<55:48>(v4009)
  t399 = extract<47:40>(v4009)
  t400 = extract<39:32>(v4009)
  t401 = extract<31:24>(v4009)
  t402 = extract<23:16>(v4009)
  t403 = extract<15:8>(v4009)
  t404 = extract<63:56>(v4870)
  t405 = extract<55:48>(v4870)
  t406 = extract<47:40>(v4870)
  t407 = extract<39:32>(v4870)
  t408 = extract<31:24>(v4870)
  t409 = extract<23:16>(v4870)
  t410 = extract<15:8>(v4870)
  t411 = extract<63:56>(v4883)
  t412 = extract<55:48>(v4883)
  t413 = extract<47:40>(v4883)
  t414 = extract<39:32>(v4883)
  t415 = extract<31:24>(v4883)
  t416 = extract<23:16>(v4883)
  t417 = extract<15:8>(v4883)
  t418 = extract<63:56>(v4896)
  t419 = extract<55:48>(v4896)
  t420 = extract<47:40>(v4896)
  t421 = extract<39:32>(v4896)
  t422 = extract<31:24>(v4896)
  t423 = extract<23:16>(v4896)
  t424 = extract<15:8>(v4896)
  t425 = extract<63:56>(v4909)
  t426 = extract<55:48>(v4909)
  t427 = extract<47:40>(v4909)
  t428 = extract<39:32>(v4909)
  t429 = extract<31:24>(v4909)
  t430 = extract<23:16>(v4909)
  t431 = extract<15:8>(v4909)
  t432 = extract<63:56>(v4922)
  t433 = extract<55:48>(v4922)
  t434 = extract<47:40>(v4922)
  t435 = extract<39:32>(v4922)
  t436 = extract<31:24>(v4922)
  t437 = extract<23:16>(v4922)
  t438 = extract<15:8>(v4922)
  t439 = extract<63:56>(v4935)
  t440 = extract<55:48>(v4935)
  t441 = extract<47:40>(v4935)
  t442 = extract<39:32>(v4935)
  t443 = extract<31:24>(v4935)
  t444 = extract<23:16>(v4935)
  t445 = extract<15:8>(v4935)
  t446 = extract<63:56>(v4948)
  t447 = extract<55:48>(v4948)
  t448 = extract<47:40>(v4948)
  t449 = extract<39:32>(v4948)
  t450 = extract<31:24>(v4948)
  t451 = extract<23:16>(v4948)
  t452 = extract<15:8>(v4948)
  t453 = extract<63:56>(v5091)
  t454 = extract<55:48>(v5091)
  t455 = extract<47:40>(v5091)
  t456 = extract<39:32>(v5091)
  t457 = extract<31:24>(v5091)
  t458 = extract<23:16>(v5091)
  t459 = extract<15:8>(v5091)
  t460 = extract<63:56>(v5106)
  t461 = extract<55:48>(v5106)
  t462 = extract<47:40>(v5106)
  t463 = extract<39:32>(v5106)
  t464 = extract<31:24>(v5106)
  t465 = extract<23:16>(v5106)
  t466 = extract<15:8>(v5106)
  t467 = (v6916 - v6923)
  t468 = extract<63:56>(v7246)
  t469 = extract<55:48>(v7246)
  t470 = extract<47:40>(v7246)
  t471 = extract<39:32>(v7246)
  t472 = extract<31:24>(v7246)
  t473 = extract<23:16>(v7246)
  t474 = extract<15:8>(v7246)
  t475 = extract<63:56>(v7299)
  t476 = extract<55:48>(v7299)
  t477 = extract<47:40>(v7299)
  t478 = extract<39:32>(v7299)
  t479 = extract<31:24>(v7299)
  t480 = extract<23:16>(v7299)
  t481 = extract<15:8>(v7299)
  t482 = extract<31:0>(v7170)
  t483 = (v7318 | extract<31:0>(v7321))
  t484 = extract<31:0>((v7170 + v7321))
  t485 = (v7331 - v7323)
  t486 = extract<31:0>(v7321)
  t487 = (v7345 & 0xffffff)
  t488 = (v7331 & 0xffffff)
  t489 = (v7336 & 0xffffff)
  t490 = extract<31:0>(v7376)
  t491 = (v7383 & 0xffffff)
  t492 = extract<31:0>((v7398 + v7376))
  t493 = (extract<31:0>(v7376) | extract<31:0>(v7398))
  t494 = (v7350 - v7358)
  t495 = (v7366 - v7358)
  t496 = (v7405 + extract<31:0>(v7431))
  t497 = (v7460 & 0xffffff)
  t498 = (v7460 - v7408)
  t499 = (v7479 - extract<31:0>(v7448))
  t500 = (0xffffff & v7488)
  t501 = extract<31:0>(v7528)
  t502 = (v7535 | extract<31:0>(v7521))
  t503 = (v7386 - v7471)
  t504 = (extract<31:0>(v7398) + extract<31:0>(v7431))
  t505 = (v7563 & 0xffffff)
  t506 = (extract<31:0>(v7586) & extract<31:0>(v7431))
  t507 = (v7588 | extract<31:0>(v7561))
  t508 = (v7497 - v7471)
  t509 = extract<63:56>(v7634)
  t510 = extract<55:48>(v7634)
  t511 = extract<47:40>(v7634)
  t512 = extract<39:32>(v7634)
  t513 = extract<31:24>(v7634)
  t514 = extract<23:16>(v7634)
  t515 = extract<15:8>(v7634)
  t516 = extract<63:56>(v7647)
  t517 = extract<55:48>(v7647)
  t518 = extract<47:40>(v7647)
  t519 = extract<39:32>(v7647)
  t520 = extract<31:24>(v7647)
  t521 = extract<23:16>(v7647)
  t522 = extract<15:8>(v7647)
  t523 = (v7408 + extract<31:0>(v7448))
  t524 = -(v7662)
  t525 = (v7671 & 0xffffff)
  t526 = (extract<31:0>(v7694) & extract<31:0>(v7448))
  t527 = (v7696 | extract<31:0>(v7660))
  t528 = (v7704 + v7538)
  t529 = (v7712 * 0xb251d3b3)
  t530 = (extract<31:0>(v7528) + extract<31:0>(v7521))
  t531 = (v7726 + v7596)
  t532 = (v7735 + v7721)
  t533 = extract<63:56>(v7821)
  t534 = extract<55:48>(v7821)
  t535 = extract<47:40>(v7821)
  t536 = extract<39:32>(v7821)
  t537 = extract<31:24>(v7821)
  t538 = extract<23:16>(v7821)
  t539 = extract<15:8>(v7821)
  t540 = extract<63:56>(v7947)
  t541 = extract<55:48>(v7947)
  t542 = extract<47:40>(v7947)
  t543 = extract<39:32>(v7947)
  t544 = extract<31:24>(v7947)
  t545 = extract<23:16>(v7947)
  t546 = extract<15:8>(v7947)
  t547 = extract<63:56>(v8027)
  t548 = extract<55:48>(v8027)
  t549 = extract<47:40>(v8027)
  t550 = extract<39:32>(v8027)
  t551 = extract<31:24>(v8027)
  t552 = extract<23:16>(v8027)
  t553 = extract<15:8>(v8027)
  t554 = extract<63:56>(v8081)
  t555 = extract<55:48>(v8081)
  t556 = extract<47:40>(v8081)
  t557 = extract<39:32>(v8081)
  t558 = extract<31:24>(v8081)
  t559 = extract<23:16>(v8081)
  t560 = extract<15:8>(v8081)
  t561 = extract<63:56>(v8138)
  t562 = extract<55:48>(v8138)
  t563 = extract<47:40>(v8138)
  t564 = extract<39:32>(v8138)
  t565 = extract<31:24>(v8138)
  t566 = extract<23:16>(v8138)
  t567 = extract<15:8>(v8138)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d53340: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143ed86: mov rbp, rsp
    rbp = v2770;

    // 0x14143ed90: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14143ed99: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14143eda5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14143eddc: mov r8, rcx
    r8 = v2878;

    // 0x14143ee24: imul r14, rdx
    r14 = t1;

    // 0x14143ee2d: mov edx, r14d
    rdx = t2;

    // 0x14143ee30: and edx, edi
    rdx = t3;

    // 0x14143ee32: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x14143ee37: mov eax, r14d
    rax = t4;

    // 0x14143ee3a: sub eax, ebx
    rax = t5;

    // 0x14143ee3c: mov esi, ebx
    rsi = t6;

    // 0x14143ee42: neg esi
    rsi = t7;

    // 0x14143ee44: and eax, edi
    rax = t8;

    // 0x14143ee46: mov rcx, r14
    rcx = v2960;

    // 0x14143ee49: shr rcx, 0x18
    rcx = t9;

    // 0x14143ee4d: mov r8d, ecx
    r8 = t10;

    // 0x14143ee50: and r8d, edi
    r8 = t11;

    // 0x14143ee57: shr rbx, 0x18
    rbx = t12;

    // 0x14143ee64: setne r8b
    r8 = t13;

    // 0x14143ee70: seta sil
    rsi = t14;

    // 0x14143ee77: add ebx, r8d
    rbx = t15;

    // 0x14143ee7a: sub ecx, ebx
    rcx = t16;

    // 0x14143ee7c: add ecx, esi
    rcx = t17;

    // 0x14143ee82: mov esi, ecx
    rsi = t17;

    // 0x14143ee84: shl rcx, 0x18
    rcx = t18;

    // 0x14143ee88: or rax, rcx
    rax = t19;

    // 0x14143ee90: mov rcx, rax
    rcx = v3150;

    // 0x14143ee93: and rcx, rdx
    rcx = t20;

    // 0x14143ee96: shr rax, 0x16
    rax = t21;

    // 0x14143ee9a: and rax, rdx
    rax = t22;

    // 0x14143ee9d: mov r15d, ebx
    r15 = t15;

    // 0x14143eea0: neg r15d
    r15 = t23;

    // 0x14143eea3: and esi, edi
    rsi = t24;

    // 0x14143eea8: imul rdx, rcx, 0x1758e2
    rdx = t25;

    // 0x14143eeaf: mov rdi, rdx
    rdi = v3208;

    // 0x14143eeb2: shr rdi, 0x16
    rdi = t26;

    // 0x14143eeb6: imul r13, rax, 0x346dc
    r13 = t27;

    // 0x14143eebd: mov r11, r13
    r11 = v3221;

    // 0x14143eec0: shl r11, 0x16
    r11 = t28;

    // 0x14143eec4: imul rsi, rax, 0x1758e2
    rsi = t29;

    // 0x14143eecf: imul rsi, rax, 0x6594b
    rsi = t30;

    // 0x14143eed6: mov r9, rsi
    r9 = v3249;

    // 0x14143eed9: shr r9, 0x16
    r9 = t31;

    // 0x14143eedd: imul r10, rcx, 0x346dc
    r10 = t32;

    // 0x14143eee8: imul rax, rcx, 0x6594b
    rax = t33;

    // 0x14143eeef: shl rsi, 0x16
    rsi = t34;

    // 0x14143eef3: add rsi, rax
    rsi = t35;

    // 0x14143ef00: mov rcx, rsi
    rcx = v3288;

    // 0x14143ef03: and rcx, r12
    rcx = t36;

    // 0x14143ef0c: seta r8b
    r8 = t37;

    // 0x14143ef10: shl rdx, 0x16
    rdx = t38;

    // 0x14143ef14: add rdx, rsi
    rdx = t39;

    // 0x14143ef17: add rdi, qword ptr [rbp - 0x10]
    rdi = t40;

    // 0x14143ef1b: add rdi, r9
    rdi = t41;

    // 0x14143ef1e: add r11, r10
    r11 = t42;

    // 0x14143ef2b: and r9, r11
    r9 = t43;

    // 0x14143ef2e: add rdi, r11
    rdi = t44;

    // 0x14143ef31: and rdx, r12
    rdx = t45;

    // 0x14143ef37: adc rdi, r8
    rdi = t46;

    // 0x14143ef3a: mov r11, rdi
    r11 = v3395;

    // 0x14143ef3d: and r11, r12
    r11 = t47;

    // 0x14143ef40: mov r8d, dword ptr [rbp - 0x18]
    r8 = t24;

    // 0x14143ef44: mov r12d, r8d
    r12 = t24;

    // 0x14143ef47: shr r12d, 0x14
    r12 = t48;

    // 0x14143ef4b: shr r14, 0x30
    r14 = t49;

    // 0x14143ef4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2977;

    // 0x14143ef53: shr rcx, 0x30
    rcx = t50;

    // 0x14143ef57: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x14143ef7a: setne sil
    rsi = t51;

    // 0x14143ef7e: sete al
    rax = t52;

    // 0x14143ef81: and eax, dword ptr [rbp - 0x38]
    rax = t53;

    // 0x14143ef84: or eax, esi
    rax = t54;

    // 0x14143ef8c: seta sil
    rsi = t55;

    // 0x14143ef90: mov r15d, dword ptr [rbp - 0x50]
    r15 = t56;

    // 0x14143ef94: mov r8d, r15d
    r8 = t56;

    // 0x14143ef97: sub r8d, ebx
    r8 = t57;

    // 0x14143efa4: sete r10b
    r10 = t58;

    // 0x14143efa8: and r10d, r15d
    r10 = t59;

    // 0x14143efab: or r10d, esi
    r10 = t60;

    // 0x14143efae: add eax, ecx
    rax = t61;

    // 0x14143efb0: imul eax, edx
    rax = t62;

    // 0x14143efb3: add eax, r14d
    rax = t63;

    // 0x14143efb6: add eax, r10d
    rax = t64;

    // 0x14143efb9: shl eax, 4
    rax = t65;

    // 0x14143efbc: or eax, r12d
    rax = t66;

    // 0x14143efbf: and eax, 0xfffff
    rax = t67;

    // 0x14143efc4: imul rcx, rax, 0x1758e2
    rcx = t68;

    // 0x14143efcb: mov rsi, rcx
    rsi = v3626;

    // 0x14143efce: shl rsi, 0x16
    rsi = t69;

    // 0x14143efd2: imul r8, rax, 0x6594b
    r8 = t70;

    // 0x14143efd9: add rsi, r8
    rsi = t71;

    // 0x14143efdc: add rdi, rsi
    rdi = t72;

    // 0x14143efe9: and rdi, r10
    rdi = t73;

    // 0x14143efec: mov rdx, rdi
    rdx = v3661;

    // 0x14143efef: shr rdx, 0x1f
    rdx = t74;

    // 0x14143eff3: shr r13, 0x16
    r13 = t75;

    // 0x14143effd: seta bl
    rbx = t76;

    // 0x14143f000: and rsi, r10
    rsi = t77;

    // 0x14143f003: imul r10d, eax, 0x346dc
    r10 = t78;

    // 0x14143f00a: shr rcx, 0x16
    rcx = t79;

    // 0x14143f013: seta al
    rax = t80;

    // 0x14143f019: adc r13d, ebx
    r13 = t81;

    // 0x14143f01c: add ecx, r10d
    rcx = t82;

    // 0x14143f01f: add ecx, r13d
    rcx = t83;

    // 0x14143f025: adc eax, ecx
    rax = t84;

    // 0x14143f027: shl eax, 0xd
    rax = t85;

    // 0x14143f02a: or edx, eax
    rdx = t86;

    // 0x14143f02c: and edx, 0x3fffff
    rdx = t87;

    // 0x14143f032: mov rcx, rdx
    rcx = v3806;

    // 0x14143f035: shl rcx, 0x16
    rcx = t88;

    // 0x14143f039: sub rcx, rdx
    rcx = t89;

    // 0x14143f03c: imul rsi, rdx, 0x3fd8f0
    rsi = t90;

    // 0x14143f043: mov rdi, rcx
    rdi = v3822;

    // 0x14143f046: shl rdi, 0x16
    rdi = t91;

    // 0x14143f04a: mov r10d, eax
    r10 = t85;

    // 0x14143f04d: shr r10d, 0x16
    r10 = t92;

    // 0x14143f051: imul r9, r10, 0x3fd8f0
    r9 = t93;

    // 0x14143f058: mov rdx, r9
    rdx = v3853;

    // 0x14143f05b: shl rdx, 0x16
    rdx = t94;

    // 0x14143f05f: add rdx, rsi
    rdx = t95;

    // 0x14143f06c: mov r8, rdx
    r8 = v3866;

    // 0x14143f06f: and r8, r11
    r8 = t96;

    // 0x14143f072: add rdx, rdi
    rdx = t97;

    // 0x14143f075: and rdx, r11
    rdx = t98;

    // 0x14143f078: and eax, 0xffc00000
    rax = t99;

    // 0x14143f07d: sub eax, r10d
    rax = t100;

    // 0x14143f080: add eax, ecx
    rax = t101;

    // 0x14143f082: add edi, eax
    rdi = t102;

    // 0x14143f084: shr r9d, 0x16
    r9 = t103;

    // 0x14143f088: shr rcx, 0x16
    rcx = t104;

    // 0x14143f08c: add ecx, r9d
    rcx = t105;

    // 0x14143f08f: add ecx, edi
    rcx = t106;

    // 0x14143f096: seta al
    rax = t107;

    // 0x14143f09c: adc eax, ecx
    rax = t108;

    // 0x14143f09e: shl rax, 0x2c
    rax = t109;

    // 0x14143f0a2: or rax, rdx
    rax = t110;

    // 0x14143f0a9: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x14143f0ad: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x14143f0cc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2818;

    // 0x14143f100: mov rcx, rax
    rcx = v4100;

    // 0x14143f121: mov rax, qword ptr [rbp - 0x28]
    rax = v2878;

    // 0x14143f13d: mov rsi, rax
    rsi = v4137;

    // 0x14143f172: mov r8, rdx
    r8 = v4054;

    // 0x14143f178: mov rdx, rcx
    rdx = v4244;

    // 0x14143f17f: mov rax, rdi
    rax = v4042;

    // 0x14143f182: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x14143f1ad: sub rax, rcx
    rax = v4302;

    // 0x14143f1c0: add r9, rcx
    r9 = v4328;

    // 0x14143f1c7: add r9, rdx
    r9 = v4336;

    // 0x14143f1ca: mov r8, qword ptr [r10 + 0xf0]
    r8 = v2406;

    // 0x14143f1d6: mov r12, r8
    r12 = v4356;

    // 0x14143f1dc: mov rcx, r8
    rcx = v4356;

    // 0x14143f1f1: mov rdx, r15
    rdx = v4396;

    // 0x14143f1ff: add rdx, r13
    rdx = v4409;

    // 0x14143f209: mov rsi, rdi
    rsi = v4421;

    // 0x14143f210: add rsi, rdx
    rsi = v4413;

    // 0x14143f271: add r12, rax
    r12 = v4553;

    // 0x14143f27b: add r12, rax
    r12 = v4576;

    // 0x14143f282: add r15, r12
    r15 = v4580;

    // 0x14143f289: add rdi, r15
    rdi = v4595;

    // 0x14143f28c: mov r15, r11
    r15 = v4451;

    // 0x14143f30c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x14143f310: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14143f31b: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x14143f329: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x14143f337: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x14143f345: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x14143f353: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x14143f361: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x14143f36f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4009;

    // 0x14143f373: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2941;

    // 0x14143f382: seta dl
    rdx = t111;

    // 0x14143f3b3: or rdx, rcx
    rdx = v5016;

    // 0x14143f3c0: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x14143f3ce: mov rdi, rdx
    rdi = v5032;

    // 0x14143f3e5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4139;

    // 0x14143f3e9: mov rsi, qword ptr [rsi + r8]
    rsi = v4948;

    // 0x14143f3f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4154;

    // 0x14143f3f8: mov rsi, qword ptr [rsi + r8]
    rsi = v4948;

    // 0x14143f403: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4169;

    // 0x14143f407: mov r13, qword ptr [rsi + r8]
    r13 = v4948;

    // 0x14143f40b: mov r10, r8
    r10 = v4952;

    // 0x14143f413: add rdx, rdi
    rdx = v5066;

    // 0x14143f42d: mov rdx, rax
    rdx = v4868;

    // 0x14143f43f: mov rdi, rdx
    rdi = v5185;

    // 0x14143f449: mov rdi, rax
    rdi = v4868;

    // 0x14143f474: or rdx, r8
    rdx = v5251;

    // 0x14143f477: mov rdi, rdx
    rdi = v5265;

    // 0x14143f4ad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4212;

    // 0x14143f4b3: mov rbx, rdx
    rbx = v5327;

    // 0x14143f4bc: imul r10, rcx
    r10 = v5340;

    // 0x14143f4d1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4356;

    // 0x14143f4d5: mov rdi, rsi
    rdi = v5367;

    // 0x14143f4d8: xor rdi, rdx
    rdi = v5365;

    // 0x14143f4df: mov rcx, rdi
    rcx = v5378;

    // 0x14143f4e6: mov r10, rdi
    r10 = v5378;

    // 0x14143f4fa: mov r9, rsi
    r9 = v5367;

    // 0x14143f4fd: mov r11, rsi
    r11 = v5367;

    // 0x14143f500: xor r9, r8
    r9 = v5407;

    // 0x14143f507: mov rcx, r9
    rcx = v5420;

    // 0x14143f50e: mov rsi, r9
    rsi = v5420;

    // 0x14143f530: mov r8, r11
    r8 = v5411;

    // 0x14143f533: xor r8, rdi
    r8 = v5471;

    // 0x14143f53a: mov rcx, r8
    rcx = v5482;

    // 0x14143f541: mov rdx, r8
    rdx = v5482;

    // 0x14143f55f: mov r8, r11
    r8 = v5411;

    // 0x14143f562: xor r8, rdi
    r8 = v5529;

    // 0x14143f569: mov rcx, r8
    rcx = v5540;

    // 0x14143f570: mov r9, r8
    r9 = v5540;

    // 0x14143f5d3: mov r9, r11
    r9 = v5411;

    // 0x14143f5d6: xor r9, r8
    r9 = v5670;

    // 0x14143f5dd: mov rcx, r9
    rcx = v5681;

    // 0x14143f5e4: mov r10, r9
    r10 = v5681;

    // 0x14143f60f: mov r11, rcx
    r11 = v5742;

    // 0x14143f623: mov r8, rax
    r8 = v4868;

    // 0x14143f62d: mov rcx, r8
    rcx = v5773;

    // 0x14143f634: mov rdx, r8
    rdx = v5773;

    // 0x14143f64b: mov r10, rax
    r10 = v4868;

    // 0x14143f655: mov rcx, r10
    rcx = v5820;

    // 0x14143f65c: mov r9, r10
    r9 = v5820;

    // 0x14143f67e: mov r8, rax
    r8 = v4868;

    // 0x14143f688: mov rcx, r8
    rcx = v5882;

    // 0x14143f68f: mov r10, r8
    r10 = v5882;

    // 0x14143f6ca: mov r8, rax
    r8 = v4868;

    // 0x14143f6d4: mov rcx, r8
    rcx = v5965;

    // 0x14143f6db: mov r10, r8
    r10 = v5965;

    // 0x14143f703: mov r10, qword ptr [rbp - 0x20]
    r10 = v4244;

    // 0x14143f718: sub rdx, rdi
    rdx = v6047;

    // 0x14143f72d: mov r10, rcx
    r10 = v6072;

    // 0x14143f73e: mov r8, rax
    r8 = v4868;

    // 0x14143f748: mov rcx, r8
    rcx = v6103;

    // 0x14143f74f: mov r11, r8
    r11 = v6103;

    // 0x14143f76a: add rdx, rdi
    rdx = v6021;

    // 0x14143f76d: mov rcx, r11
    rcx = v6143;

    // 0x14143f770: sub rcx, rdx
    rcx = v6169;

    // 0x14143f78e: mov r8, rax
    r8 = v4868;

    // 0x14143f798: mov rcx, r8
    rcx = v6204;

    // 0x14143f79f: mov rdi, r8
    rdi = v6204;

    // 0x14143f7a9: add r12, rdx
    r12 = v6161;

    // 0x14143f7bd: mov rsi, rax
    rsi = v4868;

    // 0x14143f7c7: mov rcx, rsi
    rcx = v6263;

    // 0x14143f7ce: mov r8, rsi
    r8 = v6263;

    // 0x14143f7f9: mov r9, rax
    r9 = v4868;

    // 0x14143f803: mov rcx, r9
    rcx = v6330;

    // 0x14143f80a: mov rsi, r9
    rsi = v6330;

    // 0x14143f828: mov r9, rax
    r9 = v4868;

    // 0x14143f832: mov rcx, r9
    rcx = v6388;

    // 0x14143f839: mov r11, r9
    r11 = v6388;

    // 0x14143f86a: mov r11, rbx
    r11 = v5338;

    // 0x14143f87a: sub r10, r12
    r10 = v6469;

    // 0x14143f8a5: mov rcx, rax
    rcx = v6528;

    // 0x14143f8ac: mov rsi, rax
    rsi = v6528;

    // 0x14143f8c0: sub rsi, r12
    rsi = v6568;

    // 0x14143f8c3: sub rsi, r10
    rsi = v6575;

    // 0x14143f8dd: mov rax, r13
    rax = v5121;

    // 0x14143f8e0: xor rax, rsi
    rax = t112;

    // 0x14143f8e3: imul rax, rsi
    rax = t113;

    // 0x14143f8e7: mov rcx, rax
    rcx = v6612;

    // 0x14143f8ea: shr rcx, 0x3c
    rcx = t114;

    // 0x14143f8ee: mov rdx, rax
    rdx = v6612;

    // 0x14143f8f1: shr rdx, 0x20
    rdx = t115;

    // 0x14143f8f5: shr rdx, cl
    rdx = t116;

    // 0x14143f8f8: xor rdx, rax
    rdx = t117;

    // 0x14143f905: mov r8, r13
    r8 = v5121;

    // 0x14143f908: xor r8, rdi
    r8 = t118;

    // 0x14143f90b: imul r8, rdi
    r8 = t119;

    // 0x14143f90f: mov rcx, r8
    rcx = v6659;

    // 0x14143f912: shr rcx, 0x3c
    rcx = t120;

    // 0x14143f916: mov rax, r8
    rax = v6659;

    // 0x14143f919: shr rax, 0x20
    rax = t121;

    // 0x14143f91d: shr rax, cl
    rax = t122;

    // 0x14143f920: imul rdx, rsi
    rdx = t123;

    // 0x14143f924: xor rax, r8
    rax = t124;

    // 0x14143f927: imul rax, rdi
    rax = t125;

    // 0x14143f92b: xor rdx, rax
    rdx = t126;

    // 0x14143f938: mov rdi, r13
    rdi = v5121;

    // 0x14143f93b: xor rdi, rsi
    rdi = t127;

    // 0x14143f93e: imul rdi, rsi
    rdi = t128;

    // 0x14143f942: mov rcx, rdi
    rcx = v6721;

    // 0x14143f945: shr rcx, 0x3c
    rcx = t129;

    // 0x14143f949: mov r8, rdi
    r8 = v6721;

    // 0x14143f94c: shr r8, 0x20
    r8 = t130;

    // 0x14143f950: shr r8, cl
    r8 = t131;

    // 0x14143f95d: xor rcx, rdx
    rcx = t132;

    // 0x14143f960: xor r8, rdi
    r8 = t133;

    // 0x14143f963: imul r8, rsi
    r8 = t134;

    // 0x14143f967: xor r8, rax
    r8 = t135;

    // 0x14143f974: xor rdi, r8
    rdi = t136;

    // 0x14143f985: mov r9, qword ptr [rbp - 0x28]
    r9 = v2878;

    // 0x14143f990: add rdx, r12
    rdx = v6233;

    // 0x14143f99d: sub rsi, rdx
    rsi = v6822;

    // 0x14143f9ac: or rdi, rcx
    rdi = t137;

    // 0x14143f9af: sete dil
    rdi = t138;

    // 0x14143f9b3: and dil, r9b
    rdi = t139;

    // 0x14143f9c0: mov r9, r13
    r9 = v5121;

    // 0x14143f9c3: xor r9, r8
    r9 = t140;

    // 0x14143f9c6: imul r9, r8
    r9 = t141;

    // 0x14143f9ca: mov rcx, r9
    rcx = v6876;

    // 0x14143f9cd: shr rcx, 0x3c
    rcx = t142;

    // 0x14143f9d1: mov r15, r9
    r15 = v6876;

    // 0x14143f9d4: shr r15, 0x20
    r15 = t143;

    // 0x14143f9d8: shr r15, cl
    r15 = t144;

    // 0x14143f9db: xor r15, r9
    r15 = t145;

    // 0x14143f9de: imul r15, r8
    r15 = t146;

    // 0x14143f9e2: xor r15, rax
    r15 = t147;

    // 0x14143f9f8: sete r8b
    r8 = t148;

    // 0x14143fa03: mov r9, r8
    r9 = v6939;

    // 0x14143fa10: mov r8, r13
    r8 = v5121;

    // 0x14143fa13: xor r8, rdi
    r8 = t149;

    // 0x14143fa16: imul r8, rdi
    r8 = t150;

    // 0x14143fa1a: mov rcx, r8
    rcx = v6959;

    // 0x14143fa1d: shr rcx, 0x3c
    rcx = t151;

    // 0x14143fa21: mov r14, r8
    r14 = v6959;

    // 0x14143fa24: shr r14, 0x20
    r14 = t152;

    // 0x14143fa28: shr r14, cl
    r14 = t153;

    // 0x14143fa2b: xor r14, r8
    r14 = t154;

    // 0x14143fa2e: imul r14, rdi
    r14 = t155;

    // 0x14143fa32: xor r14, rax
    r14 = t156;

    // 0x14143fa35: mov rax, r14
    rax = v6999;

    // 0x14143fa38: sub rax, r12
    rax = v7006;

    // 0x14143fa3b: sub rax, r10
    rax = v7008;

    // 0x14143fa3e: sub rax, rbx
    rax = v7016;

    // 0x14143fa41: sub rax, rsi
    rax = v7024;

    // 0x14143fa4e: add rcx, rax
    rcx = t157;

    // 0x14143fa51: add rdx, qword ptr [rbp - 0x40]
    rdx = v4855;

    // 0x14143fa55: add rdx, rsi
    rdx = v7050;

    // 0x14143fa69: add rax, rcx
    rax = v7068;

    // 0x14143fa70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2977;

    // 0x14143fa74: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4870;

    // 0x14143fa7b: sub rsi, rdi
    rsi = t158;

    // 0x14143fa7e: mov rax, qword ptr [rbp - 0x18]
    rax = v6479;

    // 0x14143fa82: or rax, qword ptr [rbp - 0x30]
    rax = v6029;

    // 0x14143fa86: or rax, qword ptr [rbp - 0x20]
    rax = v6072;

    // 0x14143fa8a: or rax, r11
    rax = v6512;

    // 0x14143fa98: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2818;

    // 0x14143faa5: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5091;

    // 0x14143faac: mov rdx, r12
    rdx = v7170;

    // 0x14143faaf: shr rdx, cl
    rdx = t159;

    // 0x14143fab2: sub rdx, rdi
    rdx = t160;

    // 0x14143fab5: lea rcx, [rax + rdi]
    rcx = v7101;

    // 0x14143fab9: sub rdx, rax
    rdx = v7181;

    // 0x14143fabc: sub rsi, rax
    rsi = v7103;

    // 0x14143fabf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6832;

    // 0x14143fac7: add rcx, rdx
    rcx = v7189;

    // 0x14143faca: mov rax, rsi
    rax = v7199;

    // 0x14143facd: sub rax, rdx
    rax = v7221;

    // 0x14143fadb: add rax, rcx
    rax = v7213;

    // 0x14143fae2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x14143fae6: sub r13, rcx
    r13 = t161;

    // 0x14143faed: lea rax, [rcx + r13]
    rax = v7265;

    // 0x14143fafb: imul rcx, rdx
    rcx = t162;

    // 0x14143faff: sub rcx, r13
    rcx = v7283;

    // 0x14143fb06: add rcx, rax
    rcx = v7279;

    // 0x14143fb0d: mov eax, r12d
    rax = t163;

    // 0x14143fb10: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4909;

    // 0x14143fb17: or eax, r11d
    rax = t164;

    // 0x14143fb1a: lea r9d, [r12 + r11]
    r9 = t165;

    // 0x14143fb1e: mov ecx, r9d
    rcx = t165;

    // 0x14143fb21: sub r9d, eax
    r9 = t166;

    // 0x14143fb24: mov edi, r11d
    rdi = t167;

    // 0x14143fb2c: and edi, edx
    rdi = t168;

    // 0x14143fb2e: and ecx, edx
    rcx = t169;

    // 0x14143fb30: and r9d, edx
    r9 = t170;

    // 0x14143fb33: mov rax, r11
    rax = v7321;

    // 0x14143fb36: shr rax, 0x18
    rax = t171;

    // 0x14143fb3a: mov r8d, eax
    r8 = t172;

    // 0x14143fb3d: and r8d, edx
    r8 = t173;

    // 0x14143fb46: mov rsi, r12
    rsi = v7170;

    // 0x14143fb49: shr rsi, 0x18
    rsi = t174;

    // 0x14143fb4d: lea ebx, [rsi + rax]
    rbx = t175;

    // 0x14143fb50: or eax, esi
    rax = t176;

    // 0x14143fb57: seta r13b
    r13 = t177;

    // 0x14143fb60: seta dil
    rdi = t178;

    // 0x14143fb64: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5265;

    // 0x14143fb6b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5350;

    // 0x14143fb72: mov r15b, byte ptr [rbp - 2]
    r15 = t179;

    // 0x14143fb7a: add ebx, r13d
    rbx = t180;

    // 0x14143fb7d: mov edx, ebx
    rdx = t180;

    // 0x14143fb7f: and edx, r10d
    rdx = t181;

    // 0x14143fb82: sub ebx, eax
    rbx = t182;

    // 0x14143fb84: sub ebx, edi
    rbx = t183;

    // 0x14143fb86: and r10d, ebx
    r10 = t184;

    // 0x14143fb89: shl rbx, 0x18
    rbx = t185;

    // 0x14143fb8d: or r9, rbx
    r9 = t186;

    // 0x14143fb90: mov r15, r11
    r15 = v7321;

    // 0x14143fb93: shr r15, 0x30
    r15 = t187;

    // 0x14143fb97: shr r12, 0x30
    r12 = t188;

    // 0x14143fb9b: mov ebx, r12d
    rbx = t189;

    // 0x14143fb9e: or ebx, r15d
    rbx = t190;

    // 0x14143fba6: seta cl
    rcx = t191;

    // 0x14143fba9: add esi, r13d
    rsi = t192;

    // 0x14143fbb5: sete r8b
    r8 = t193;

    // 0x14143fbb9: and r8d, r13d
    r8 = t194;

    // 0x14143fbbc: or r8d, ecx
    r8 = t195;

    // 0x14143fbc4: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x14143fbc8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7080;

    // 0x14143fbd0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7246;

    // 0x14143fbd8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7299;

    // 0x14143fbe0: seta cl
    rcx = t196;

    // 0x14143fbe3: add eax, edi
    rax = t197;

    // 0x14143fbe5: neg eax
    rax = t198;

    // 0x14143fbee: sete dl
    rdx = t199;

    // 0x14143fbf1: and edx, edi
    rdx = t200;

    // 0x14143fbf3: or edx, ecx
    rdx = t201;

    // 0x14143fbf5: add edx, ebx
    rdx = t202;

    // 0x14143fbf7: imul edx, dword ptr [rbp - 0x84]
    rdx = t203;

    // 0x14143fbfe: add r12d, r15d
    r12 = t204;

    // 0x14143fc01: add r12d, r8d
    r12 = t205;

    // 0x14143fc04: add r12d, edx
    r12 = t206;

    // 0x14143fc11: and rcx, r9
    rcx = t207;

    // 0x14143fc14: shl r12, 0x30
    r12 = t208;

    // 0x14143fc18: or rcx, r12
    rcx = t209;

    // 0x14143fc1b: mov al, byte ptr [rbp - 1]
    rax = t210;

    // 0x14143fc1e: not al
    rax = t211;

    // 0x14143fc26: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6946;

    // 0x14143fc2d: or rax, rbx
    rax = v7789;

    // 0x14143fc30: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2848;

    // 0x14143fc37: or rsi, rax
    rsi = v7798;

    // 0x14143fc3a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4883;

    // 0x14143fc41: sub rdx, rcx
    rdx = t212;

    // 0x14143fc44: imul rdx, rsi
    rdx = v7809;

    // 0x14143fc48: add rdx, rcx
    rdx = t213;

    // 0x14143fc5c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4356;

    // 0x14143fc64: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5032;

    // 0x14143fc76: add rdx, rdi
    rdx = v7848;

    // 0x14143fc79: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4009;

    // 0x14143fc7d: sub rdi, rdx
    rdi = t214;

    // 0x14143fc80: mov r10, qword ptr [rbp - 0x10]
    r10 = v6832;

    // 0x14143fc8b: add rdx, rdi
    rdx = v7862;

    // 0x14143fc8e: sub rcx, rdi
    rcx = v7886;

    // 0x14143fc95: add rcx, rdx
    rcx = v7894;

    // 0x14143fc9f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4896;

    // 0x14143fca6: sub rcx, r11
    rcx = t215;

    // 0x14143fca9: imul rcx, rsi
    rcx = v7935;

    // 0x14143fcad: add rcx, r11
    rcx = t216;

    // 0x14143fcb7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4212;

    // 0x14143fcbb: mov r8, qword ptr [rbp - 0x18]
    r8 = v6479;

    // 0x14143fcbf: or rcx, r8
    rcx = v7966;

    // 0x14143fcc2: or rcx, r10
    rcx = v7970;

    // 0x14143fcc5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6072;

    // 0x14143fcc9: or rcx, rdi
    rcx = v7977;

    // 0x14143fccc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6512;

    // 0x14143fcd3: or rcx, r9
    rcx = v7986;

    // 0x14143fcd6: or rcx, rax
    rcx = v7995;

    // 0x14143fcd9: mov rdx, rcx
    rdx = v8002;

    // 0x14143fce6: imul rcx, rdx
    rcx = v8011;

    // 0x14143fcf7: imul rdx, r11
    rdx = v7321;

    // 0x14143fd02: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5302;

    // 0x14143fd06: or rcx, r10
    rcx = v8042;

    // 0x14143fd09: or rcx, r9
    rcx = v8044;

    // 0x14143fd0c: or rcx, rax
    rcx = v8051;

    // 0x14143fd19: imul rax, rcx
    rax = v8065;

    // 0x14143fd2a: imul rcx, qword ptr [rbp - 0x110]
    rcx = v4922;

    // 0x14143fd39: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4935;

    // 0x14143fd40: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5106;

    // 0x14143fd47: sub rdx, rcx
    rdx = t217;

    // 0x14143fd58: imul rax, rcx
    rax = t218;

    // 0x14143fd5c: add rcx, rdx
    rcx = v8096;

    // 0x14143fd5f: sub rax, rdx
    rax = v8114;

    // 0x14143fd66: add rax, rcx
    rax = v8118;

    // 0x14143fd7a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5626;

    // 0x14143fd84: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6029;

    // 0x14143fd8c: add rax, rcx
    rax = v8159;

    // 0x14143fd8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6143;

    // 0x14143fdaa: add rcx, rax
    rcx = v8175;

    // 0x14143fdbe: sub r14, rcx
    r14 = t219;

    // 0x14143fdc1: sub r14, rax
    r14 = v8229;

    // 0x14143fdce: add rdx, r14
    rdx = t220;

    // 0x14143fdd5: add rcx, rax
    rcx = v8255;

    // 0x14143fde9: add rax, rdx
    rax = v8273;

    // 0x14143fdfd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5742;

    // 0x14143fe20: add rcx, rdx
    rcx = v8318;

    // 0x14143fe27: sub rdx, rcx
    rdx = v8314;

    // 0x14143fe34: add rsi, rdx
    rsi = v8340;

    // 0x14143fe3b: sub rdx, rsi
    rdx = v8332;

    // 0x14143fe48: add rdi, rdx
    rdi = v8362;

    // 0x14143fe4f: sub rdx, rdi
    rdx = v8354;

    // 0x14143fe5c: add r8, rdx
    r8 = v8384;

    // 0x14143fe63: sub rdx, r8
    rdx = v8376;

    // 0x14143fe70: add r9, rdx
    r9 = v8406;

    // 0x14143fe77: sub rdx, r9
    rdx = v8398;

    // 0x14143fe84: add r10, rdx
    r10 = v8428;

    // 0x14143fe8b: add rax, qword ptr [rbp - 0x58]
    rax = v4029;

    // 0x14143fe8f: add rax, rcx
    rax = v8442;

    // 0x14143fe92: add rax, rsi
    rax = v8450;

    // 0x14143fe95: add rax, rdi
    rax = v8458;

    // 0x14143fe98: add rax, r8
    rax = v8466;

    // 0x14143fe9b: add rax, r9
    rax = v8474;

    // 0x14143fe9e: add rax, r10
    rax = v8482;

    // 0x14143feb2: mov r12, r13
    r12 = v7619;

    // 0x14143febc: pop rbp
    rbp = v2057;

    // 0x140415ac4: mov rsp, r12
    rsp = v8516;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7634;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7647;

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
    r9 = v7821;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7914;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7947;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8027;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8081;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8138;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140415ad4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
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
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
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
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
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
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t263;
    *(uint8_t*)0x7fff001fef3e = t264;
    *(uint8_t*)0x7fff001fef3d = t265;
    *(uint8_t*)0x7fff001fef3c = t266;
    *(uint8_t*)0x7fff001fef3b = t267;
    *(uint8_t*)0x7fff001fef3a = t268;
    *(uint8_t*)0x7fff001fef39 = t269;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t270;
    *(uint8_t*)0x7fff001fef46 = t271;
    *(uint8_t*)0x7fff001fef45 = t272;
    *(uint8_t*)0x7fff001fef44 = t273;
    *(uint8_t*)0x7fff001fef43 = t274;
    *(uint8_t*)0x7fff001fef42 = t275;
    *(uint8_t*)0x7fff001fef41 = t276;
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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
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
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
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

    // 0x14040e873: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d53351: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d53362: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143ed85: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143ed95: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14143eda1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14143edad: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x36;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0xc;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0x4d;
    *(uint8_t*)0x7fff001fedd2 = 0xae;
    *(uint8_t*)0x7fff001fedd1 = 0xf4;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x14143edbd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x57b07afe60fa1601;

    // 0x14143edc3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2848;

    // 0x14143edd6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x57b07afe60fa1602;

    // 0x14143eddf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x14143edfa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2904;

    // 0x14143ee12: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2941;

    // 0x14143ee2d: mov edx, r14d
    *(bytes<0>*)<sym> = t312;

    // 0x14143ee30: and edx, edi
    *(bytes<0>*)<sym> = t313;

    // 0x14143ee37: mov eax, r14d
    *(bytes<0>*)<sym> = t312;

    // 0x14143ee3a: sub eax, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x14143ee3c: mov esi, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x14143ee3e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t316;
    *(uint8_t*)0x7fff001fedce = t317;
    *(uint8_t*)0x7fff001fedcd = t318;
    *(uint8_t*)0x7fff001fedcc = t319;
    *(uint8_t*)0x7fff001fedcb = t320;
    *(uint8_t*)0x7fff001fedca = t321;
    *(uint8_t*)0x7fff001fedc9 = t322;
    *(uint64_t*)0x7fff001fedc8 = v2977;

    // 0x14143ee42: neg esi
    *(bytes<0>*)<sym> = t323;

    // 0x14143ee44: and eax, edi
    *(bytes<0>*)<sym> = t324;

    // 0x14143ee4d: mov r8d, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x14143ee50: and r8d, edi
    *(bytes<0>*)<sym> = t326;

    // 0x14143ee53: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = t327;
    *(uint8_t*)0x7fff001fedda = t328;
    *(uint8_t*)0x7fff001fedd9 = t329;
    *(uint32_t*)0x7fff001fedd8 = v3034;

    // 0x14143ee5e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t330;

    // 0x14143ee68: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = t331;

    // 0x14143ee6e: cmp edx, eax
    *(bytes<0>*)<sym> = t332;

    // 0x14143ee74: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = t333;

    // 0x14143ee77: add ebx, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x14143ee7a: sub ecx, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x14143ee7c: add ecx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x14143ee7e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14143eea0: neg r15d
    *(bytes<0>*)<sym> = t337;

    // 0x14143eea3: and esi, edi
    *(bytes<0>*)<sym> = t338;

    // 0x14143eea5: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint32_t*)0x7fff001fee18 = v3193;

    // 0x14143eecb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x14143eee4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t349;
    *(uint8_t*)0x7fff001fee16 = t350;
    *(uint8_t*)0x7fff001fee15 = t351;
    *(uint8_t*)0x7fff001fee14 = t352;
    *(uint8_t*)0x7fff001fee13 = t353;
    *(uint8_t*)0x7fff001fee12 = t354;
    *(uint8_t*)0x7fff001fee11 = t355;
    *(uint64_t*)0x7fff001fee10 = v3262;

    // 0x14143ef09: cmp rax, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x14143ef34: cmp rdx, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x14143ef47: shr r12d, 0x14
    *(bytes<0>*)<sym> = t358;

    // 0x14143ef69: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0xb2;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint32_t*)0x7fff001fedac = 0xb251d3b3;

    // 0x14143ef73: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t359;

    // 0x14143ef81: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t360;

    // 0x14143ef84: or eax, esi
    *(bytes<0>*)<sym> = t361;

    // 0x14143ef88: cmp dword ptr [rbp - 0x58], r8d
    *(bytes<0>*)<sym> = t362;

    // 0x14143ef90: mov r15d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t333;

    // 0x14143ef97: sub r8d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x14143ef9d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t364;

    // 0x14143efa8: and r10d, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x14143efab: or r10d, esi
    *(bytes<0>*)<sym> = t366;

    // 0x14143efae: add eax, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x14143efb0: imul eax, edx
    *(bytes<0>*)<sym> = t368;

    // 0x14143efb3: add eax, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x14143efb6: add eax, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x14143efb9: shl eax, 4
    *(bytes<0>*)<sym> = t371;

    // 0x14143efbc: or eax, r12d
    *(bytes<0>*)<sym> = t372;

    // 0x14143efbf: and eax, 0xfffff
    *(bytes<0>*)<sym> = t373;

    // 0x14143eff9: cmp qword ptr [rbp - 0x20], r9
    *(bytes<0>*)<sym> = t374;

    // 0x14143f003: imul r10d, eax, 0x346dc
    *(bytes<0>*)<sym> = t375;

    // 0x14143f010: cmp r8, rsi
    *(bytes<0>*)<sym> = t376;

    // 0x14143f016: cmp r11, r9
    *(bytes<0>*)<sym> = t377;

    // 0x14143f019: adc r13d, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x14143f01c: add ecx, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x14143f01f: add ecx, r13d
    *(bytes<0>*)<sym> = t380;

    // 0x14143f022: cmp rdi, rsi
    *(bytes<0>*)<sym> = t381;

    // 0x14143f025: adc eax, ecx
    *(bytes<0>*)<sym> = t382;

    // 0x14143f027: shl eax, 0xd
    *(bytes<0>*)<sym> = t383;

    // 0x14143f02a: or edx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x14143f02c: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t385;

    // 0x14143f04d: shr r10d, 0x16
    *(bytes<0>*)<sym> = t386;

    // 0x14143f078: and eax, 0xffc00000
    *(bytes<0>*)<sym> = t387;

    // 0x14143f07d: sub eax, r10d
    *(bytes<0>*)<sym> = t388;

    // 0x14143f080: add eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x14143f082: add edi, eax
    *(bytes<0>*)<sym> = t390;

    // 0x14143f084: shr r9d, 0x16
    *(bytes<0>*)<sym> = t391;

    // 0x14143f08c: add ecx, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x14143f08f: add ecx, edi
    *(bytes<0>*)<sym> = t393;

    // 0x14143f093: cmp rsi, r8
    *(bytes<0>*)<sym> = t394;

    // 0x14143f099: cmp rdx, r8
    *(bytes<0>*)<sym> = t395;

    // 0x14143f09c: adc eax, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x14143f0a5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v4009;

    // 0x14143f0b4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v4029;

    // 0x14143f129: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4139;

    // 0x14143f131: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4154;

    // 0x14143f139: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4169;

    // 0x14143f159: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd014b7b02a0bde21;

    // 0x14143f15f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4212;

    // 0x14143f16f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd014b7b02a0bde22;

    // 0x14143f17b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4244;

    // 0x14143f1df: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4356;

    // 0x14143f24f: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f258: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f296: cmp r13, rdx
    *(bytes<0>*)<sym> = v4409;

    // 0x14143f29d: cmp r11, rdx
    *(bytes<0>*)<sym> = v4451;

    // 0x14143f2f5: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f2fa: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f30a: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f313: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd0;
    *(uint8_t*)0x7fff001fedf6 = 0x99;
    *(uint8_t*)0x7fff001fedf5 = 0x6f;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0xef;
    *(uint8_t*)0x7fff001fedf2 = 0xd5;
    *(uint8_t*)0x7fff001fedf1 = 0xc5;
    *(uint64_t*)0x7fff001fedf0 = v4855;

    // 0x14143f322: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t404;
    *(uint8_t*)0x7fff001fed5e = t405;
    *(uint8_t*)0x7fff001fed5d = t406;
    *(uint8_t*)0x7fff001fed5c = t407;
    *(uint8_t*)0x7fff001fed5b = t408;
    *(uint8_t*)0x7fff001fed5a = t409;
    *(uint8_t*)0x7fff001fed59 = t410;
    *(uint64_t*)0x7fff001fed58 = v4870;

    // 0x14143f330: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t411;
    *(uint8_t*)0x7fff001fed3e = t412;
    *(uint8_t*)0x7fff001fed3d = t413;
    *(uint8_t*)0x7fff001fed3c = t414;
    *(uint8_t*)0x7fff001fed3b = t415;
    *(uint8_t*)0x7fff001fed3a = t416;
    *(uint8_t*)0x7fff001fed39 = t417;
    *(uint64_t*)0x7fff001fed38 = v4883;

    // 0x14143f33e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v4896;

    // 0x14143f34c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t425;
    *(uint8_t*)0x7fff001fed56 = t426;
    *(uint8_t*)0x7fff001fed55 = t427;
    *(uint8_t*)0x7fff001fed54 = t428;
    *(uint8_t*)0x7fff001fed53 = t429;
    *(uint8_t*)0x7fff001fed52 = t430;
    *(uint8_t*)0x7fff001fed51 = t431;
    *(uint64_t*)0x7fff001fed50 = v4909;

    // 0x14143f35a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t432;
    *(uint8_t*)0x7fff001fed26 = t433;
    *(uint8_t*)0x7fff001fed25 = t434;
    *(uint8_t*)0x7fff001fed24 = t435;
    *(uint8_t*)0x7fff001fed23 = t436;
    *(uint8_t*)0x7fff001fed22 = t437;
    *(uint8_t*)0x7fff001fed21 = t438;
    *(uint64_t*)0x7fff001fed20 = v4922;

    // 0x14143f368: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t439;
    *(uint8_t*)0x7fff001fed1e = t440;
    *(uint8_t*)0x7fff001fed1d = t441;
    *(uint8_t*)0x7fff001fed1c = t442;
    *(uint8_t*)0x7fff001fed1b = t443;
    *(uint8_t*)0x7fff001fed1a = t444;
    *(uint8_t*)0x7fff001fed19 = t445;
    *(uint64_t*)0x7fff001fed18 = v4935;

    // 0x14143f37e: mov qword ptr [rsi + r8], rdx
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v4948;

    // 0x14143f385: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143f3d1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x33;
    *(uint8_t*)0x7fff001fed46 = 0x3b;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0x54;
    *(uint8_t*)0x7fff001fed41 = 0xe9;
    *(uint64_t*)0x7fff001fed40 = v5032;

    // 0x14143f3ed: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t453;
    *(uint8_t*)0x7fff001fed7e = t454;
    *(uint8_t*)0x7fff001fed7d = t455;
    *(uint8_t*)0x7fff001fed7c = t456;
    *(uint8_t*)0x7fff001fed7b = t457;
    *(uint8_t*)0x7fff001fed7a = t458;
    *(uint8_t*)0x7fff001fed79 = t459;
    *(uint64_t*)0x7fff001fed78 = v5091;

    // 0x14143f3fc: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t460;
    *(uint8_t*)0x7fff001fed2e = t461;
    *(uint8_t*)0x7fff001fed2d = t462;
    *(uint8_t*)0x7fff001fed2c = t463;
    *(uint8_t*)0x7fff001fed2b = t464;
    *(uint8_t*)0x7fff001fed2a = t465;
    *(uint8_t*)0x7fff001fed29 = t466;
    *(uint64_t*)0x7fff001fed28 = v5106;

    // 0x14143f420: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x33;
    *(uint8_t*)0x7fff001ff00e = 0x3b;
    *(uint8_t*)0x7fff001ff00d = 0x49;
    *(uint8_t*)0x7fff001ff00c = 0xf7;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v5129;

    // 0x14143f436: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x14143f453: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x14143f47a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v5265;

    // 0x14143f48d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6c7be6ee42768797;

    // 0x14143f494: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5302;

    // 0x14143f4a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6c7be6ee42768798;

    // 0x14143f4c0: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x1f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xe9;
    *(uint64_t*)0x7fff001fed70 = v5350;

    // 0x14143f5a7: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x4e;

    // 0x14143f5ad: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xd1;
    *(uint8_t*)0x7fff001fed4e = 0xc3;
    *(uint8_t*)0x7fff001fed4d = 0xac;
    *(uint8_t*)0x7fff001fed4c = 0xdf;
    *(uint8_t*)0x7fff001fed4b = 0xd9;
    *(uint8_t*)0x7fff001fed4a = 0x88;
    *(uint8_t*)0x7fff001fed49 = 0x88;
    *(uint64_t*)0x7fff001fed48 = v5626;

    // 0x14143f602: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3289bf6562c871c2;

    // 0x14143f612: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5742;

    // 0x14143f70a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6029;

    // 0x14143f730: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6072;

    // 0x14143f763: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x4f;
    *(uint8_t*)0x7fff001fed86 = 0x85;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0xa9;
    *(uint8_t*)0x7fff001fed83 = 0xe7;
    *(uint8_t*)0x7fff001fed82 = 0x59;
    *(uint8_t*)0x7fff001fed81 = 0x6f;
    *(uint64_t*)0x7fff001fed80 = v6143;

    // 0x14143f880: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6479;

    // 0x14143f97b: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6512;

    // 0x14143f9a4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6832;

    // 0x14143f9ef: cmp r15, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x14143fa6c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x79;
    *(uint8_t*)0x7fff001fee0e = 0xe;
    *(uint8_t*)0x7fff001fee0d = 0xca;
    *(uint8_t*)0x7fff001fee0c = 0xda;
    *(uint8_t*)0x7fff001fee0b = 0x67;
    *(uint8_t*)0x7fff001fee0a = 0xa2;
    *(uint8_t*)0x7fff001fee09 = 0xc6;
    *(uint64_t*)0x7fff001fee08 = v7080;

    // 0x14143fa8d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7127;

    // 0x14143fa9c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x59;

    // 0x14143fad0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6946;

    // 0x14143fade: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t468;
    *(uint8_t*)0x7fff001fedce = t469;
    *(uint8_t*)0x7fff001fedcd = t470;
    *(uint8_t*)0x7fff001fedcc = t471;
    *(uint8_t*)0x7fff001fedcb = t472;
    *(uint8_t*)0x7fff001fedca = t473;
    *(uint8_t*)0x7fff001fedc9 = t474;
    *(uint64_t*)0x7fff001fedc8 = v7246;

    // 0x14143fb09: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v7299;

    // 0x14143fb0d: mov eax, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x14143fb17: or eax, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x14143fb1a: lea r9d, [r12 + r11]
    *(bytes<0>*)<sym> = t484;

    // 0x14143fb21: sub r9d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14143fb24: mov edi, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x14143fb2c: and edi, edx
    *(bytes<0>*)<sym> = t487;

    // 0x14143fb2e: and ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x14143fb30: and r9d, edx
    *(bytes<0>*)<sym> = t489;

    // 0x14143fb3a: mov r8d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x14143fb3d: and r8d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14143fb4d: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t492;

    // 0x14143fb50: or eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x14143fb55: cmp edi, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x14143fb5d: cmp r9d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14143fb7a: add ebx, r13d
    *(bytes<0>*)<sym> = t496;

    // 0x14143fb7f: and edx, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14143fb82: sub ebx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x14143fb84: sub ebx, edi
    *(bytes<0>*)<sym> = t499;

    // 0x14143fb86: and r10d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x14143fb9b: mov ebx, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x14143fb9e: or ebx, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x14143fba3: cmp r8d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x14143fba9: add esi, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x14143fbaf: test esi, 0xffffff
    *(bytes<0>*)<sym> = t505;

    // 0x14143fbb9: and r8d, r13d
    *(bytes<0>*)<sym> = t506;

    // 0x14143fbbc: or r8d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x14143fbc1: cmp r10d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x14143fbcc: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0x79;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0xda;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0xa2;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v7621;

    // 0x14143fbd4: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v7634;

    // 0x14143fbdc: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v7647;

    // 0x14143fbe3: add eax, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14143fbe5: neg eax
    *(bytes<0>*)<sym> = t524;

    // 0x14143fbe9: test eax, 0xffffff
    *(bytes<0>*)<sym> = t525;

    // 0x14143fbf1: and edx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x14143fbf3: or edx, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x14143fbf5: add edx, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x14143fbf7: imul edx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t529;

    // 0x14143fbfe: add r12d, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x14143fc01: add r12d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x14143fc04: add r12d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x14143fc4b: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v7821;

    // 0x14143fc98: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x33;
    *(uint8_t*)0x7fff001fef36 = 0x3b;
    *(uint8_t*)0x7fff001fef35 = 0x49;
    *(uint8_t*)0x7fff001fef34 = 0xf7;
    *(uint8_t*)0x7fff001fef33 = 0xa2;
    *(uint8_t*)0x7fff001fef32 = 0x54;
    *(uint8_t*)0x7fff001fef31 = 0xe9;
    *(uint64_t*)0x7fff001fef30 = v7914;

    // 0x14143fcb0: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t540;
    *(uint8_t*)0x7fff001fef3e = t541;
    *(uint8_t*)0x7fff001fef3d = t542;
    *(uint8_t*)0x7fff001fef3c = t543;
    *(uint8_t*)0x7fff001fef3b = t544;
    *(uint8_t*)0x7fff001fef3a = t545;
    *(uint8_t*)0x7fff001fef39 = t546;
    *(uint64_t*)0x7fff001fef38 = v7947;

    // 0x14143fcfb: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v8027;

    // 0x14143fd32: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v8081;

    // 0x14143fd69: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v8138;

    // 0x14143fdec: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0xaa;
    *(uint8_t*)0x7fff001fefdd = 0xde;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0x6b;
    *(uint64_t*)0x7fff001fefd8 = v8285;

    // 0x140415ac7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x140415acc;

    // 0x140415ad4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x140415ad8;

    // 0x333b49f7a254ff50: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = 0x44;
```
