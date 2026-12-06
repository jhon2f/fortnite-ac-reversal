# Devirtualized pseudocode — chain bdll_1803c483c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c483c` |
| seed | `0xdca8cf923732ee3c` |
| insns_emulated | `3561` |
| expected_insns | `827` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 6499 |
| stmts after lifting | 2217 |
| constant-only writes before fold | 1102 |
| constant-only writes after fold  | 1102 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 600 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x600000000400
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2848)
    t2 = zext<?>(v2851)
    t3 = (v2859 * v2831)
    t4 = zext<?>(v2865)
    t5 = zext<?>(v2868)
    t6 = zext<?>(v2876)
    t7 = zext<?>(v2879)
    t8 = zext<?>(v2888)
    t9 = (v2896 >> 0x15)
   t10 = zext<?>(v2905)
   t11 = zext<?>(v2908)
   t12 = (v2916 >> 0x15)
   t13 = concat(0x0, (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2955)
   t15 = zext<?>(v2964)
   t16 = zext<?>(v2975)
   t17 = concat(0x0, ((v2992 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3000)
   t19 = (v3009 << 0x15)
   t20 = (v2889 | v3011)
   t21 = (v3025 >> 0x2a)
   t22 = zext<?>(v3034)
   t23 = zext<?>(v3037)
   t24 = (v3045 >> 0x2a)
   t25 = concat(0x0, (((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, ((v3094 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3098)
   t28 = zext<?>(v3101)
   t29 = zext<?>(v3109)
   t30 = zext<?>(v3117)
   t31 = zext<?>(v3126)
   t32 = zext<?>(v3135)
   t33 = concat(0x0, ((v3155 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3159)
   t35 = zext<?>(v3167)
   t36 = (v3176 & v3018)
   t37 = zext<?>(v3185)
   t38 = (v3168 << 0x2a)
   t39 = (v3178 | v3193)
   t40 = (v3207 >> 0x3f)
   t41 = (v2929 >> 0x3f)
   t42 = zext<?>(v3223)
   t43 = concat(extract<63:8>(v3136), (((~(v3233) & ~(v3237)) == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0))))
   t46 = concat(0x0, ((v3264 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, (((v3264 == 1) ? 0x1 : 0x0) & ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))))
   t48 = concat(0x0, ((((v3264 == 1) ? 0x1 : 0x0) & ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))) | (((~(v3233) & ~(v3237)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, (((((v3264 == 1) ? 0x1 : 0x0) & ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))) | (((~(v3233) & ~(v3237)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3223)))
   t50 = concat(extract<63:8>(v3186), ((v3294 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, (((v2992 == 1) ? 0x1 : 0x0) & ((v3294 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, ((((v2992 == 1) ? 0x1 : 0x0) & ((v3294 == 1) ? 0x1 : 0x0)) ^ (((((v3264 == 1) ? 0x1 : 0x0) & ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))) | (((~(v3233) & ~(v3237)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3223))))
   t53 = zext<?>(v3313)
   t54 = (v3314 << 0x3f)
   t55 = ((extract<0:0>((v3200 >> 0x3f)) == 0) ? v3200 : (v3200 & (v3200 - 0x8000000000000000)))
   t56 = (v3324 | v3316)
   t57 = (v3370 - v3326)
   t58 = (v2844 + v2831)
   t59 = (v3412 + v3405)
   t60 = (v3380 + v3326)
   t61 = (v3420 - v3326)
   t62 = (v3430 - v3380)
   t63 = (v3446 + v3438)
   t64 = (v3458 ^ v3456)
   t65 = (v3460 * v3456)
   t66 = (v3471 >> 0x3c)
   t67 = (v3480 >> 0x20)
   t68 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t69 = (v3489 ^ v3467)
   t70 = (v3505 ^ v3503)
   t71 = (v3507 * v3503)
   t72 = (v3518 >> 0x3c)
   t73 = (v3527 >> 0x20)
   t74 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t75 = (v3496 * v3456)
   t76 = (v3536 ^ v3514)
   t77 = (v3547 * v3503)
   t78 = (v3554 ^ v3543)
   t79 = (v3567 ^ v3565)
   t80 = (v3569 * v3565)
   t81 = (v3580 >> 0x3c)
   t82 = (v3589 >> 0x20)
   t83 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t84 = (v3605 ^ v3558)
   t85 = (v3598 ^ v3576)
   t86 = (v3627 * v3565)
   t87 = (v3634 ^ v3543)
   t88 = (v3645 ^ v3638)
   t89 = (v3647 | v3614)
   t90 = concat(0x0, ((v3681 == 1) ? 0x1 : 0x0))
   t91 = (v3687 ^ v3685)
   t92 = (v3700 * v3685)
   t93 = (v3711 >> 0x3c)
   t94 = (v3720 >> 0x20)
   t95 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t96 = (v3729 ^ v3707)
   t97 = (v3736 * v3685)
   t98 = (v3743 ^ v3543)
   t99 = (v3754 ^ v3747)
  t100 = concat(0x0, ((v3761 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v3778)
  t102 = (v3786 * v3779)
  t103 = (v3788 + v2234)
  t104 = (v3366 ^ v4376)
  t105 = (v4378 * v4376)
  t106 = (v4389 >> 0x3c)
  t107 = (v4398 >> 0x20)
  t108 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
  t109 = (v4407 ^ v4385)
  t110 = (v4414 * v4376)
  t111 = (v4421 ^ v3543)
  t112 = (v4443 + v4425)
  t113 = (v4445 * v3792)
  t114 = (v4477 - v4453)
  t115 = (v4487 + v4453)
  t116 = (v4733 - v4491)
  t117 = (v4971 - v4491)
  t118 = (v4989 + v4981)
  t119 = (v5213 - v5205)
  t120 = (v5378 - v4491)
  t121 = (v5401 - v5223)
  t122 = (v5417 + v5409)
  t123 = (v5205 + v3826)
  t124 = (v5427 + v5223)
  t125 = (v5443 + v5435)
  t126 = (v5478 * v5480)
  t127 = (v5486 * v5488)
  t128 = (v5490 + v5482)
  t129 = (v5482 + v5488)
  t130 = (v5510 * v5480)
  t131 = (v5480 * v5476)
  t132 = (v5494 * v3779)
  t133 = (v5502 - v5551)
  t134 = (v5563 - v5551)
  t135 = (v5551 + v5512)
  t136 = (v5573 + v5592)
  t137 = (v5565 - v5592)
  t138 = (v5637 + v5596)
  t139 = (v5649 | v3607)
  t140 = (v5662 * v5664)
  t141 = (v5686 * v5664)
  t142 = (v5692 + v5666)
  t143 = (v5651 | v3647)
  t144 = concat(0x0, ((v5782 == 0) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v5641), 0x1)
  t146 = (v5612 | v5784)
  t147 = concat(0x0, (((v5782 == 0) ? 0x1 : 0x0) & 0x48))
  t148 = zext<?>(v5863)
  t149 = zext<?>(v5868)
  t150 = (v5869 | v5876)
  t151 = (v5878 * -(v5704))
  t152 = (v5885 + v5704)
  t153 = (v5908 * v5910)
  t154 = (v5916 + v5912)
  t155 = (v5916 - v5920)
  t156 = (v5918 * v5944)
  t157 = (v5666 + v5946)
  t158 = (v5912 - v5946)
  t159 = (v5968 + v5958)
  t160 = (v5976 + v5958)
  t161 = (v5994 - v5990)
  t162 = (v5950 + v6016)
  t163 = (v5980 - v6016)
  t164 = (v6036 + v6002)
  t165 = (v6044 - v5990)
  t166 = (v6090 + v6082)
  t167 = (v6100 + v6074)
  t168 = (v6139 * v6132)
  t169 = (v6145 + v6141)
  t170 = (v6201 * v6203)
  t171 = (v6211 * v6209)
  t172 = (v6221 + v6205)
  t173 = (v6244 * v6213)
  t174 = (v6255 * v6257)
  t175 = (v6259 + v6251)
  t176 = (v6251 + v6257)
  t177 = (v6263 * v5944)
  t178 = (v6271 - v6279)
  t179 = (v6205 + v6279)
  t180 = (v6215 - v6279)
  t181 = (v6295 + v6291)
  t182 = (v6303 - v6291)
  t183 = (v6329 + v6311)
  t184 = (v6354 + v5512)
  t185 = (v6377 * v2831)
  t186 = (v6383 + v2929)
  t187 = (v6591 + v6589)
  t188 = (v6603 - v6593)
  t189 = (v6613 + v6593)
  t190 = (v6627 - v6619)
  t191 = (v6601 - v6643)
  t192 = (v6659 + v6643)
  t193 = (v6828 * v5944)
  t194 = (v6830 + v6834)
  t195 = (v6830 - v6838)
  t196 = (v6850 + v6842)
  t197 = (v6834 + v6864)
  t198 = (v6892 + v6884)
  t199 = (v6838 + v3807)
  t200 = (v6922 + v6902)
  t201 = (v6938 + v5457)
  t202 = (v6940 + v6930)
  t203 = (v7174 * v7172)
  t204 = (v7180 >> 0x20)
  t205 = (v7189 >> 0x3c)
  t206 = (v7182 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t207 = (v7176 ^ v7198)
  t208 = (v7236 * v7172)
  t209 = (v7243 ^ v7010)
  t210 = (v7298 * v7247)
  t211 = (v7304 ^ v7300)
  t212 = zext<?>(v7326)
  t213 = (v7336 * v7247)
  t214 = (v7342 ^ v7338)
  t215 = (((~(v7391) & ~(v7395)) == 1) ? v7344 : v7387)
  t216 = (v7399 * v7247)
  t217 = (v7405 ^ v7010)
  t218 = (v7418 ^ v7401)
  t219 = (v7432 * v7247)
  t220 = (v7438 - v7434)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2247)
  t278 = extract<55:48>(v2247)
  t279 = extract<47:40>(v2247)
  t280 = extract<39:32>(v2247)
  t281 = extract<31:24>(v2247)
  t282 = extract<23:16>(v2247)
  t283 = extract<15:8>(v2247)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2831)
  t306 = extract<55:48>(v2831)
  t307 = extract<47:40>(v2831)
  t308 = extract<39:32>(v2831)
  t309 = extract<31:24>(v2831)
  t310 = extract<23:16>(v2831)
  t311 = extract<15:8>(v2831)
  t312 = extract<31:0>(v2844)
  t313 = (v2848 & 0x1fffff)
  t314 = extract<31:0>((v2861 + v2844))
  t315 = (v2865 & 0x1fffff)
  t316 = extract<31:0>((v2844 + v2861))
  t317 = (v2876 + 0x10)
  t318 = (v2879 & 0x1fffff)
  t319 = extract<31:0>(v2898)
  t320 = (v2905 & 0x1fffff)
  t321 = (v2851 - v2868)
  t322 = (extract<31:0>(v2931) + extract<31:0>(v2953))
  t323 = (extract<31:0>(v2898) + v2955)
  t324 = (v2964 & 0x1fffff)
  t325 = (v2888 - 0x10)
  t326 = (v2964 + extract<31:0>(v2998))
  t327 = extract<31:0>(v3027)
  t328 = (v3034 & 0x1fffff)
  t329 = extract<63:56>(v2929)
  t330 = extract<55:48>(v2929)
  t331 = extract<47:40>(v2929)
  t332 = extract<39:32>(v2929)
  t333 = extract<31:24>(v2929)
  t334 = extract<23:16>(v2929)
  t335 = extract<15:8>(v2929)
  t336 = (v2908 - v2975)
  t337 = (v2955 & 0x1fffff)
  t338 = extract<31:0>(v3096)
  t339 = (v3098 & extract<31:0>(v2953))
  t340 = (v3101 | extract<31:0>(v3080))
  t341 = (v3109 + extract<31:0>(v3058))
  t342 = (extract<31:0>(v3027) + v3117)
  t343 = (0x1fffff & v3126)
  t344 = (v3000 & 0x1fffff)
  t345 = (extract<31:0>(v3157) & extract<31:0>(v2998))
  t346 = (v3159 + v3126)
  t347 = (v3000 | v3167)
  t348 = (extract<31:0>(v3209) ^ extract<31:0>(v3216))
  t349 = (v3037 - v3135)
  t350 = (v3117 & 0x1fffff)
  t351 = (v3185 & 0x1fffff)
  t352 = ((((v2992 == 1) ? 0x1 : 0x0) & ((v3294 == 1) ? 0x1 : 0x0)) ^ (((((v3264 == 1) ? 0x1 : 0x0) & ((((~(v3074) & ~(v3078)) == 1) ? 0x1 : 0x0) | (((v3094 == 1) ? 0x1 : 0x0) & (((~(v2947) & ~(v2951)) == 1) ? 0x1 : 0x0)))) | (((~(v3233) & ~(v3237)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3223)))
  t353 = zext<?>(v3312)
  t354 = extract<63:56>(v3607)
  t355 = extract<55:48>(v3607)
  t356 = extract<47:40>(v3607)
  t357 = extract<39:32>(v3607)
  t358 = extract<31:24>(v3607)
  t359 = extract<23:16>(v3607)
  t360 = extract<15:8>(v3607)
  t361 = extract<63:56>(v3647)
  t362 = extract<55:48>(v3647)
  t363 = extract<47:40>(v3647)
  t364 = extract<39:32>(v3647)
  t365 = extract<31:24>(v3647)
  t366 = extract<23:16>(v3647)
  t367 = extract<15:8>(v3647)
  t368 = extract<63:56>(v3366)
  t369 = extract<55:48>(v3366)
  t370 = extract<47:40>(v3366)
  t371 = extract<39:32>(v3366)
  t372 = extract<31:24>(v3366)
  t373 = extract<23:16>(v3366)
  t374 = extract<15:8>(v3366)
  t375 = extract<63:56>(v3756)
  t376 = extract<55:48>(v3756)
  t377 = extract<47:40>(v3756)
  t378 = extract<39:32>(v3756)
  t379 = extract<31:24>(v3756)
  t380 = extract<23:16>(v3756)
  t381 = extract<15:8>(v3756)
  t382 = (extract<31:0>(v3776) & extract<31:0>(v3683))
  t383 = extract<63:56>(v3779)
  t384 = extract<55:48>(v3779)
  t385 = extract<47:40>(v3779)
  t386 = extract<39:32>(v3779)
  t387 = extract<31:24>(v3778)
  t388 = extract<23:16>(v3778)
  t389 = extract<15:8>(v3778)
  t390 = extract<63:56>(v3807)
  t391 = extract<55:48>(v3807)
  t392 = extract<47:40>(v3807)
  t393 = extract<39:32>(v3807)
  t394 = extract<31:24>(v3807)
  t395 = extract<23:16>(v3807)
  t396 = extract<15:8>(v3807)
  t397 = extract<63:56>(v3839)
  t398 = extract<55:48>(v3839)
  t399 = extract<47:40>(v3839)
  t400 = extract<39:32>(v3839)
  t401 = extract<31:24>(v3839)
  t402 = extract<23:16>(v3839)
  t403 = extract<15:8>(v3839)
  t404 = extract<63:56>(v3852)
  t405 = extract<55:48>(v3852)
  t406 = extract<47:40>(v3852)
  t407 = extract<39:32>(v3852)
  t408 = extract<31:24>(v3852)
  t409 = extract<23:16>(v3852)
  t410 = extract<15:8>(v3852)
  t411 = extract<63:56>(v3865)
  t412 = extract<55:48>(v3865)
  t413 = extract<47:40>(v3865)
  t414 = extract<39:32>(v3865)
  t415 = extract<31:24>(v3865)
  t416 = extract<23:16>(v3865)
  t417 = extract<15:8>(v3865)
  t418 = extract<63:56>(v3891)
  t419 = extract<55:48>(v3891)
  t420 = extract<47:40>(v3891)
  t421 = extract<39:32>(v3891)
  t422 = extract<31:24>(v3891)
  t423 = extract<23:16>(v3891)
  t424 = extract<15:8>(v3891)
  t425 = extract<63:56>(v3904)
  t426 = extract<55:48>(v3904)
  t427 = extract<47:40>(v3904)
  t428 = extract<39:32>(v3904)
  t429 = extract<31:24>(v3904)
  t430 = extract<23:16>(v3904)
  t431 = extract<15:8>(v3904)
  t432 = extract<63:56>(v3919)
  t433 = extract<55:48>(v3919)
  t434 = extract<47:40>(v3919)
  t435 = extract<39:32>(v3919)
  t436 = extract<31:24>(v3919)
  t437 = extract<23:16>(v3919)
  t438 = extract<15:8>(v3919)
  t439 = extract<63:56>(v3932)
  t440 = extract<55:48>(v3932)
  t441 = extract<47:40>(v3932)
  t442 = extract<39:32>(v3932)
  t443 = extract<31:24>(v3932)
  t444 = extract<23:16>(v3932)
  t445 = extract<15:8>(v3932)
  t446 = extract<63:56>(v4425)
  t447 = extract<55:48>(v4425)
  t448 = extract<47:40>(v4425)
  t449 = extract<39:32>(v4425)
  t450 = extract<31:24>(v4425)
  t451 = extract<23:16>(v4425)
  t452 = extract<15:8>(v4425)
  t453 = extract<63:56>(v5457)
  t454 = extract<55:48>(v5457)
  t455 = extract<47:40>(v5457)
  t456 = extract<39:32>(v5457)
  t457 = extract<31:24>(v5457)
  t458 = extract<23:16>(v5457)
  t459 = extract<15:8>(v5457)
  t460 = extract<63:56>(v5512)
  t461 = extract<55:48>(v5512)
  t462 = extract<47:40>(v5512)
  t463 = extract<39:32>(v5512)
  t464 = extract<31:24>(v5512)
  t465 = extract<23:16>(v5512)
  t466 = extract<15:8>(v5512)
  t467 = extract<63:56>(v5527)
  t468 = extract<55:48>(v5527)
  t469 = extract<47:40>(v5527)
  t470 = extract<39:32>(v5527)
  t471 = extract<31:24>(v5527)
  t472 = extract<23:16>(v5527)
  t473 = extract<15:8>(v5527)
  t474 = extract<63:56>(-(v5704))
  t475 = extract<55:48>(-(v5704))
  t476 = extract<47:40>(-(v5704))
  t477 = extract<39:32>(-(v5704))
  t478 = extract<31:24>(-(v5704))
  t479 = extract<23:16>(-(v5704))
  t480 = extract<15:8>(-(v5704))
  t481 = -(v5704)
  t482 = extract<63:56>(v5797)
  t483 = extract<55:48>(v5797)
  t484 = extract<47:40>(v5797)
  t485 = extract<39:32>(v5797)
  t486 = extract<31:24>(v5797)
  t487 = extract<23:16>(v5797)
  t488 = extract<15:8>(v5797)
  t489 = extract<63:56>(v5696)
  t490 = extract<55:48>(v5696)
  t491 = extract<47:40>(v5696)
  t492 = extract<39:32>(v5696)
  t493 = extract<31:24>(v5696)
  t494 = extract<23:16>(v5696)
  t495 = extract<15:8>(v5696)
  t496 = extract<63:56>(v5641)
  t497 = extract<55:48>(v5641)
  t498 = extract<47:40>(v5641)
  t499 = extract<39:32>(v5641)
  t500 = extract<31:24>(v5641)
  t501 = extract<23:16>(v5641)
  t502 = extract<15:8>(v5641)
  t503 = (((v5782 == 0) ? 0x1 : 0x0) & 0x48)
  t504 = zext<?>(v5862)
  t505 = (0x1 & v5863)
  t506 = extract<63:56>(v5889)
  t507 = extract<55:48>(v5889)
  t508 = extract<47:40>(v5889)
  t509 = extract<39:32>(v5889)
  t510 = extract<31:24>(v5889)
  t511 = extract<23:16>(v5889)
  t512 = extract<15:8>(v5889)
  t513 = extract<63:56>(v6106)
  t514 = extract<55:48>(v6106)
  t515 = extract<47:40>(v6106)
  t516 = extract<39:32>(v6106)
  t517 = extract<31:24>(v6106)
  t518 = extract<23:16>(v6106)
  t519 = extract<15:8>(v6106)
  t520 = extract<63:56>(v6186)
  t521 = extract<55:48>(v6186)
  t522 = extract<47:40>(v6186)
  t523 = extract<39:32>(v6186)
  t524 = extract<31:24>(v6186)
  t525 = extract<23:16>(v6186)
  t526 = extract<15:8>(v6186)
  t527 = extract<63:56>(v6225)
  t528 = extract<55:48>(v6225)
  t529 = extract<47:40>(v6225)
  t530 = extract<39:32>(v6225)
  t531 = extract<31:24>(v6225)
  t532 = extract<23:16>(v6225)
  t533 = extract<15:8>(v6225)
  t534 = extract<63:56>(v6333)
  t535 = extract<55:48>(v6333)
  t536 = extract<47:40>(v6333)
  t537 = extract<39:32>(v6333)
  t538 = extract<31:24>(v6333)
  t539 = extract<23:16>(v6333)
  t540 = extract<15:8>(v6333)
  t541 = extract<63:56>(v6358)
  t542 = extract<55:48>(v6358)
  t543 = extract<47:40>(v6358)
  t544 = extract<39:32>(v6358)
  t545 = extract<31:24>(v6358)
  t546 = extract<23:16>(v6358)
  t547 = extract<15:8>(v6358)
  t548 = extract<63:56>(v6387)
  t549 = extract<55:48>(v6387)
  t550 = extract<47:40>(v6387)
  t551 = extract<39:32>(v6387)
  t552 = extract<31:24>(v6387)
  t553 = extract<23:16>(v6387)
  t554 = extract<15:8>(v6387)
  t555 = extract<63:56>(v6673)
  t556 = extract<55:48>(v6673)
  t557 = extract<47:40>(v6673)
  t558 = extract<39:32>(v6673)
  t559 = extract<31:24>(v6673)
  t560 = extract<23:16>(v6673)
  t561 = extract<15:8>(v6673)
  t562 = extract<63:56>(v7004)
  t563 = extract<55:48>(v7004)
  t564 = extract<47:40>(v7004)
  t565 = extract<39:32>(v7004)
  t566 = extract<31:24>(v7004)
  t567 = extract<23:16>(v7004)
  t568 = extract<15:8>(v7004)
  t569 = extract<63:56>(v7008)
  t570 = extract<55:48>(v7008)
  t571 = extract<47:40>(v7008)
  t572 = extract<39:32>(v7008)
  t573 = extract<31:24>(v7008)
  t574 = extract<23:16>(v7008)
  t575 = extract<15:8>(v7008)
  t576 = extract<63:56>(v7028)
  t577 = extract<55:48>(v7028)
  t578 = extract<47:40>(v7028)
  t579 = extract<39:32>(v7028)
  t580 = extract<31:24>(v7028)
  t581 = extract<23:16>(v7028)
  t582 = extract<15:8>(v7028)
  t583 = extract<63:56>(v7024)
  t584 = extract<55:48>(v7024)
  t585 = extract<47:40>(v7024)
  t586 = extract<39:32>(v7024)
  t587 = extract<31:24>(v7024)
  t588 = extract<23:16>(v7024)
  t589 = extract<15:8>(v7024)
  t590 = extract<63:56>(v6982)
  t591 = extract<55:48>(v6982)
  t592 = extract<47:40>(v6982)
  t593 = extract<39:32>(v6982)
  t594 = extract<31:24>(v6982)
  t595 = extract<23:16>(v6982)
  t596 = extract<15:8>(v6982)
  t597 = extract<63:56>(v7038)
  t598 = extract<55:48>(v7038)
  t599 = extract<47:40>(v7038)
  t600 = extract<39:32>(v7038)
  t601 = extract<31:24>(v7038)
  t602 = extract<23:16>(v7038)
  t603 = extract<15:8>(v7038)
  t604 = extract<63:56>(v7016)
  t605 = extract<55:48>(v7016)
  t606 = extract<47:40>(v7016)
  t607 = extract<39:32>(v7016)
  t608 = extract<31:24>(v7016)
  t609 = extract<23:16>(v7016)
  t610 = extract<15:8>(v7016)
  t611 = extract<63:56>(v7164)
  t612 = extract<55:48>(v7164)
  t613 = extract<47:40>(v7164)
  t614 = extract<39:32>(v7164)
  t615 = extract<31:24>(v7164)
  t616 = extract<23:16>(v7164)
  t617 = extract<15:8>(v7164)
  t618 = extract<63:56>(v7166)
  t619 = extract<55:48>(v7166)
  t620 = extract<47:40>(v7166)
  t621 = extract<39:32>(v7166)
  t622 = extract<31:24>(v7166)
  t623 = extract<23:16>(v7166)
  t624 = extract<15:8>(v7166)
  t625 = extract<31:0>(v7306)
  t626 = -(v7353)
  t627 = extract<63:56>(v7010)
  t628 = extract<55:48>(v7010)
  t629 = extract<47:40>(v7010)
  t630 = extract<39:32>(v7010)
  t631 = extract<31:24>(v7010)
  t632 = extract<23:16>(v7010)
  t633 = extract<15:8>(v7010)
  t634 = extract<7:0>(v7434)
  t635 = (0x2 * extract<7:0>(v7434))
  t636 = (0x3 * extract<7:0>(v7434))
  t637 = (0x4 * extract<7:0>(v7434))
  t638 = (0x5 * extract<7:0>(v7434))
  t639 = (0x6 * extract<7:0>(v7434))
  t640 = (0x7 * extract<7:0>(v7434))
  t641 = (0x8 * extract<7:0>(v7434))
  t642 = (0x9 * extract<7:0>(v7434))
  t643 = (0xa * extract<7:0>(v7434))
  t644 = (0xb * extract<7:0>(v7434))
  t645 = (0xc * extract<7:0>(v7434))
  t646 = (0xd * extract<7:0>(v7434))
  t647 = (0xe * extract<7:0>(v7434))
  t648 = (0xf * extract<7:0>(v7434))
  t649 = (0x10 * extract<7:0>(v7434))
  t650 = (0x11 * extract<7:0>(v7434))
  t651 = (0x12 * extract<7:0>(v7434))
  t652 = (0x13 * extract<7:0>(v7434))
  t653 = (0x14 * extract<7:0>(v7434))
  t654 = (0x15 * extract<7:0>(v7434))
  t655 = (0x16 * extract<7:0>(v7434))
  t656 = (0x17 * extract<7:0>(v7434))
  t657 = (0x18 * extract<7:0>(v7434))
  t658 = (0x19 * extract<7:0>(v7434))
  t659 = (0x1a * extract<7:0>(v7434))
  t660 = (0x1b * extract<7:0>(v7434))
  t661 = (0x1c * extract<7:0>(v7434))
  t662 = (0x1d * extract<7:0>(v7434))
  t663 = (0x1e * extract<7:0>(v7434))
  t664 = (0x1f * extract<7:0>(v7434))
  t665 = (0x20 * extract<7:0>(v7434))
  t666 = (0x21 * extract<7:0>(v7434))
  t667 = (0x22 * extract<7:0>(v7434))
  t668 = (0x23 * extract<7:0>(v7434))
  t669 = (0x24 * extract<7:0>(v7434))
  t670 = (0x25 * extract<7:0>(v7434))
  t671 = (0x26 * extract<7:0>(v7434))
  t672 = (0x27 * extract<7:0>(v7434))
  t673 = (0x28 * extract<7:0>(v7434))
  t674 = (0x29 * extract<7:0>(v7434))
  t675 = (0x2a * extract<7:0>(v7434))
  t676 = (0x2b * extract<7:0>(v7434))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812e7bb5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dfd7fd: mov rbp, rsp
    rbp = v2809;

    // 0x180dfd807: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180dfd813: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180dfd820: mov esi, eax
    rsi = t1;

    // 0x180dfd822: and esi, edx
    rsi = t2;

    // 0x180dfd82e: imul rdi, rcx
    rdi = t3;

    // 0x180dfd832: lea ebx, [rdi + rax]
    rbx = t4;

    // 0x180dfd835: and ebx, edx
    rbx = t5;

    // 0x180dfd837: lea r9d, [rax + rdi]
    r9 = t6;

    // 0x180dfd83b: add r9d, 0x10
    r9 = t7;

    // 0x180dfd83f: and r9d, edx
    r9 = t8;

    // 0x180dfd842: mov rcx, rax
    rcx = v2844;

    // 0x180dfd845: shr rcx, 0x15
    rcx = t9;

    // 0x180dfd849: mov r11d, ecx
    r11 = t10;

    // 0x180dfd84c: and r11d, edx
    r11 = t11;

    // 0x180dfd84f: mov r8, rdi
    r8 = v2861;

    // 0x180dfd856: mov r12, rdi
    r12 = v2861;

    // 0x180dfd859: shr r8, 0x15
    r8 = t12;

    // 0x180dfd861: seta dil
    rdi = t13;

    // 0x180dfd865: add r8d, edi
    r8 = t14;

    // 0x180dfd868: add ecx, r8d
    rcx = t15;

    // 0x180dfd86b: mov r14d, ecx
    r14 = t15;

    // 0x180dfd86e: and r14d, edx
    r14 = t16;

    // 0x180dfd877: setb sil
    rsi = t17;

    // 0x180dfd87b: add ecx, esi
    rcx = t18;

    // 0x180dfd87d: mov r10, rcx
    r10 = v3001;

    // 0x180dfd880: shl r10, 0x15
    r10 = t19;

    // 0x180dfd884: or r9, r10
    r9 = t20;

    // 0x180dfd887: mov r15, rax
    r15 = v2844;

    // 0x180dfd88a: shr r15, 0x2a
    r15 = t21;

    // 0x180dfd88e: mov r10d, r15d
    r10 = t22;

    // 0x180dfd891: and r10d, edx
    r10 = t23;

    // 0x180dfd894: mov r13, r12
    r13 = v2929;

    // 0x180dfd89e: shr r13, 0x2a
    r13 = t24;

    // 0x180dfd8a7: seta bl
    rbx = t25;

    // 0x180dfd8b4: sete r11b
    r11 = t26;

    // 0x180dfd8b8: mov r14d, r11d
    r14 = t27;

    // 0x180dfd8bb: and r14d, edi
    r14 = t28;

    // 0x180dfd8be: or r14d, ebx
    r14 = t29;

    // 0x180dfd8c1: add r14d, r13d
    r14 = t30;

    // 0x180dfd8c4: add r15d, r14d
    r15 = t31;

    // 0x180dfd8c7: and edx, r15d
    rdx = t32;

    // 0x180dfd8d3: sete r13b
    r13 = t33;

    // 0x180dfd8d7: and r13d, esi
    r13 = t34;

    // 0x180dfd8da: add r13d, r15d
    r13 = t35;

    // 0x180dfd8e7: and r8, r9
    r8 = t36;

    // 0x180dfd8ea: or ecx, r13d
    rcx = t37;

    // 0x180dfd8ed: shl r13, 0x2a
    r13 = t38;

    // 0x180dfd8f1: or r8, r13
    r8 = t39;

    // 0x180dfd8f4: mov r9, rax
    r9 = v2844;

    // 0x180dfd8f7: shr r9, 0x3f
    r9 = t40;

    // 0x180dfd8fb: shr r12, 0x3f
    r12 = t41;

    // 0x180dfd8ff: xor r9d, r12d
    r9 = t42;

    // 0x180dfd905: seta dl
    rdx = t43;

    // 0x180dfd908: and r11b, dil
    r11 = t44;

    // 0x180dfd90b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2673;

    // 0x180dfd90f: mov r13, qword ptr [r10 + 0x1b0]
    r13 = v2770;

    // 0x180dfd916: or bl, r11b
    rbx = t45;

    // 0x180dfd920: sete dil
    rdi = t46;

    // 0x180dfd924: and dil, bl
    rdi = t47;

    // 0x180dfd927: or dil, dl
    rdi = t48;

    // 0x180dfd92a: xor dil, r9b
    rdi = t49;

    // 0x180dfd933: sete cl
    rcx = t50;

    // 0x180dfd936: and sil, cl
    rsi = t51;

    // 0x180dfd939: xor sil, dil
    rsi = t52;

    // 0x180dfd93c: movzx ecx, sil
    rcx = t53;

    // 0x180dfd940: shl rcx, 0x3f
    rcx = t54;

    // 0x180dfd944: btr r8, 0x3f
    r8 = t55;

    // 0x180dfd949: or r8, rcx
    r8 = t56;

    // 0x180dfd971: mov r15, qword ptr [r10 + 0x38]
    r15 = v2050;

    // 0x180dfd97c: mov rcx, r9
    rcx = v3368;

    // 0x180dfd97f: sub rcx, r8
    rcx = t57;

    // 0x180dfd982: imul rcx, r11
    rcx = v3372;

    // 0x180dfd9a7: add rax, qword ptr [rbp - 0x80]
    rax = t58;

    // 0x180dfd9ab: add rax, rdx
    rax = t59;

    // 0x180dfd9ae: lea rdx, [rcx + r8]
    rdx = t60;

    // 0x180dfd9b2: sub rax, r8
    rax = t61;

    // 0x180dfd9b5: sub rax, rcx
    rax = t62;

    // 0x180dfd9c2: add rsi, rax
    rsi = t63;

    // 0x180dfd9cf: mov r8, r15
    r8 = v3366;

    // 0x180dfd9d2: xor r8, rdi
    r8 = t64;

    // 0x180dfd9d5: imul r8, rdi
    r8 = t65;

    // 0x180dfd9d9: mov rcx, r8
    rcx = v3467;

    // 0x180dfd9dc: shr rcx, 0x3c
    rcx = t66;

    // 0x180dfd9e0: mov rax, r8
    rax = v3467;

    // 0x180dfd9e3: shr rax, 0x20
    rax = t67;

    // 0x180dfd9e7: shr rax, cl
    rax = t68;

    // 0x180dfd9ea: xor rax, r8
    rax = t69;

    // 0x180dfd9f7: mov rbx, r15
    rbx = v3366;

    // 0x180dfd9fa: xor rbx, r10
    rbx = t70;

    // 0x180dfd9fd: imul rbx, r10
    rbx = t71;

    // 0x180dfda01: mov rcx, rbx
    rcx = v3514;

    // 0x180dfda04: shr rcx, 0x3c
    rcx = t72;

    // 0x180dfda08: mov r8, rbx
    r8 = v3514;

    // 0x180dfda0b: shr r8, 0x20
    r8 = t73;

    // 0x180dfda0f: shr r8, cl
    r8 = t74;

    // 0x180dfda12: imul rax, rdi
    rax = t75;

    // 0x180dfda16: xor r8, rbx
    r8 = t76;

    // 0x180dfda19: imul r8, r10
    r8 = t77;

    // 0x180dfda1d: xor r8, rax
    r8 = t78;

    // 0x180dfda2a: mov r10, r15
    r10 = v3366;

    // 0x180dfda2d: xor r10, rdi
    r10 = t79;

    // 0x180dfda30: imul r10, rdi
    r10 = t80;

    // 0x180dfda34: mov rcx, r10
    rcx = v3576;

    // 0x180dfda37: shr rcx, 0x3c
    rcx = t81;

    // 0x180dfda3b: mov rbx, r10
    rbx = v3576;

    // 0x180dfda3e: shr rbx, 0x20
    rbx = t82;

    // 0x180dfda42: shr rbx, cl
    rbx = t83;

    // 0x180dfda4f: xor rcx, r8
    rcx = t84;

    // 0x180dfda52: mov r8, rcx
    r8 = v3607;

    // 0x180dfda5c: xor rbx, r10
    rbx = t85;

    // 0x180dfda5f: imul rbx, rdi
    rbx = t86;

    // 0x180dfda63: xor rbx, rax
    rbx = t87;

    // 0x180dfda70: xor rcx, rbx
    rcx = t88;

    // 0x180dfda7a: imul rsi, r12
    rsi = v3448;

    // 0x180dfda80: or rcx, r8
    rcx = t89;

    // 0x180dfda83: sete dil
    rdi = t90;

    // 0x180dfda91: mov r10, r15
    r10 = v3366;

    // 0x180dfda98: xor r10, r8
    r10 = t91;

    // 0x180dfda9b: imul r10, r8
    r10 = t92;

    // 0x180dfda9f: mov rcx, r10
    rcx = v3707;

    // 0x180dfdaa2: shr rcx, 0x3c
    rcx = t93;

    // 0x180dfdaa6: mov rbx, r10
    rbx = v3707;

    // 0x180dfdaa9: shr rbx, 0x20
    rbx = t94;

    // 0x180dfdaad: shr rbx, cl
    rbx = t95;

    // 0x180dfdab0: xor rbx, r10
    rbx = t96;

    // 0x180dfdab3: imul rbx, r8
    rbx = t97;

    // 0x180dfdab7: xor rbx, rax
    rbx = t98;

    // 0x180dfdac4: xor rcx, rbx
    rcx = t99;

    // 0x180dfdad4: sete r8b
    r8 = t100;

    // 0x180dfdad8: and r8d, edi
    r8 = t101;

    // 0x180dfdae5: imul rcx, r8
    rcx = t102;

    // 0x180dfdae9: mov r10, r8
    r10 = v3779;

    // 0x180dfdaf0: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x180dfdaf4: add rcx, qword ptr [r8 + 0x50]
    rcx = t103;

    // 0x180dfdaff: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x180dfdb06: mov rcx, qword ptr [r8 + 8]
    rcx = v2059;

    // 0x180dfdb0e: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x180dfdb19: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x180dfdb35: mov rcx, qword ptr [r8 + 0xa0]
    rcx = v2055;

    // 0x180dfdb43: mov rcx, qword ptr [r8 + 0xb8]
    rcx = v2054;

    // 0x180dfdb51: mov rbx, qword ptr [r8 + 0xc0]
    rbx = v2398;

    // 0x180dfdb58: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x180dfdb66: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x180dfdb7c: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2411;

    // 0x180dfdb8a: mov rcx, qword ptr [r8 + 0x198]
    rcx = v2729;

    // 0x180dfdb98: mov rcx, qword ptr [r8 + 0x1a0]
    rcx = v2742;

    // 0x180dfdbc5: mov rdx, r9
    rdx = v4028;

    // 0x180dfdbd8: imul rsi, r11
    rsi = v4048;

    // 0x180dfdc09: imul rdi, r12
    rdi = v4098;

    // 0x180dfdc2b: mov rdx, r9
    rdx = v4028;

    // 0x180dfdc3e: imul rsi, r11
    rsi = v4168;

    // 0x180dfdc65: mov r14, rbx
    r14 = v3917;

    // 0x180dfdc72: imul rdi, r12
    rdi = v4207;

    // 0x180dfdcac: imul rcx, r11
    rcx = v4301;

    // 0x180dfdcd6: imul rsi, r12
    rsi = v4340;

    // 0x180dfdce7: xor r15, rdx
    r15 = t104;

    // 0x180dfdcea: imul r15, rdx
    r15 = t105;

    // 0x180dfdcee: mov rcx, r15
    rcx = v4385;

    // 0x180dfdcf1: shr rcx, 0x3c
    rcx = t106;

    // 0x180dfdcf5: mov rdi, r15
    rdi = v4385;

    // 0x180dfdcf8: shr rdi, 0x20
    rdi = t107;

    // 0x180dfdcfc: shr rdi, cl
    rdi = t108;

    // 0x180dfdcff: xor rdi, r15
    rdi = t109;

    // 0x180dfdd02: imul rdi, rdx
    rdi = t110;

    // 0x180dfdd06: xor rdi, rax
    rdi = t111;

    // 0x180dfdd1a: add rax, rdi
    rax = t112;

    // 0x180dfdd1d: imul rax, r10
    rax = t113;

    // 0x180dfdd35: sub r14, rax
    r14 = t114;

    // 0x180dfdd38: imul r14, rcx
    r14 = v4479;

    // 0x180dfdd3c: add r14, rax
    r14 = t115;

    // 0x180dfdd49: mov r8, qword ptr [rbp - 0x58]
    r8 = v3984;

    // 0x180dfdd4d: mov r9, r8
    r9 = v4501;

    // 0x180dfdd57: mov rcx, r9
    rcx = v4512;

    // 0x180dfdd5e: mov rdi, r9
    rdi = v4512;

    // 0x180dfdd72: mov rax, r8
    rax = v4501;

    // 0x180dfdd7c: mov rcx, rax
    rcx = v4552;

    // 0x180dfdd83: mov rdx, rax
    rdx = v4552;

    // 0x180dfddb5: mov rdi, r8
    rdi = v4501;

    // 0x180dfddbf: mov rcx, rdi
    rcx = v4630;

    // 0x180dfddc6: mov r9, rdi
    r9 = v4630;

    // 0x180dfdde7: mov rsi, rcx
    rsi = v4679;

    // 0x180dfde0e: sub r15, r14
    r15 = t116;

    // 0x180dfde33: mov r10, r8
    r10 = v4501;

    // 0x180dfde3d: mov rcx, r10
    rcx = v4791;

    // 0x180dfde44: mov r9, r10
    r9 = v4791;

    // 0x180dfde58: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3945;

    // 0x180dfdea6: mov rcx, r8
    rcx = v4913;

    // 0x180dfdead: mov rdi, r8
    rdi = v4913;

    // 0x180dfdec8: mov rax, rdi
    rax = v4953;

    // 0x180dfdecb: sub rax, r14
    rax = t117;

    // 0x180dfdece: sub rax, r15
    rax = v4973;

    // 0x180dfdedb: add rbx, rax
    rbx = t118;

    // 0x180dfdee8: mov r10, qword ptr [rbp - 0x50]
    r10 = v4006;

    // 0x180dfdeec: mov rax, r10
    rax = v5001;

    // 0x180dfdeef: xor rax, r9
    rax = v4999;

    // 0x180dfdef6: mov rcx, rax
    rcx = v5012;

    // 0x180dfdefd: mov r8, rax
    r8 = v5012;

    // 0x180dfdf14: mov r11, r10
    r11 = v5001;

    // 0x180dfdf17: xor r11, rsi
    r11 = v5048;

    // 0x180dfdf1e: mov rcx, r11
    rcx = v5059;

    // 0x180dfdf25: mov rdi, r11
    rdi = v5059;

    // 0x180dfdf47: mov r9, r10
    r9 = v5001;

    // 0x180dfdf4a: xor r9, rsi
    r9 = v5110;

    // 0x180dfdf51: mov rcx, r9
    rcx = v5121;

    // 0x180dfdf58: mov r11, r9
    r11 = v5121;

    // 0x180dfdf8d: mov rax, qword ptr [rbp - 0x20]
    rax = v3401;

    // 0x180dfdf9c: add r8, r14
    r8 = v4491;

    // 0x180dfdfa9: sub r11, r8
    r11 = t119;

    // 0x180dfdfac: imul r11, r13
    r11 = v5215;

    // 0x180dfdfc4: mov rdx, r10
    rdx = v5001;

    // 0x180dfdfc7: xor rdx, r9
    rdx = v5243;

    // 0x180dfdfce: mov rcx, rdx
    rcx = v5254;

    // 0x180dfdfd5: mov rax, rdx
    rax = v5254;

    // 0x180dfe00e: xor r10, rax
    r10 = v5329;

    // 0x180dfe015: mov rcx, r10
    rcx = v5338;

    // 0x180dfe01c: mov rsi, r10
    rsi = v5338;

    // 0x180dfe030: sub rsi, r14
    rsi = t120;

    // 0x180dfe033: sub rsi, r15
    rsi = v5385;

    // 0x180dfe036: sub rsi, rbx
    rsi = v5393;

    // 0x180dfe039: sub rsi, r11
    rsi = t121;

    // 0x180dfe046: add rax, rsi
    rax = t122;

    // 0x180dfe049: add r8, qword ptr [rbp - 0x78]
    r8 = t123;

    // 0x180dfe04d: add r8, r11
    r8 = t124;

    // 0x180dfe05a: add rcx, r8
    rcx = t125;

    // 0x180dfe061: add rcx, rax
    rcx = v5445;

    // 0x180dfe076: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3932;

    // 0x180dfe07a: imul rax, rsi
    rax = t126;

    // 0x180dfe088: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3366;

    // 0x180dfe08c: imul rcx, rdi
    rcx = t127;

    // 0x180dfe090: add rcx, rax
    rcx = t128;

    // 0x180dfe093: add rax, rdi
    rax = t129;

    // 0x180dfe0a0: imul rdi, rsi
    rdi = t130;

    // 0x180dfe0a8: imul rsi, rdx
    rsi = t131;

    // 0x180dfe0b0: mov r11, qword ptr [rbp - 0x40]
    r11 = v4459;

    // 0x180dfe0b4: or r11, qword ptr [rbp - 0x30]
    r11 = v5542;

    // 0x180dfe0b8: imul rcx, qword ptr [rbp - 0x60]
    rcx = t132;

    // 0x180dfe0bd: sub rax, rcx
    rax = t133;

    // 0x180dfe0c0: mov rdx, rsi
    rdx = v5527;

    // 0x180dfe0c3: sub rdx, rcx
    rdx = t134;

    // 0x180dfe0c6: add rcx, rdi
    rcx = t135;

    // 0x180dfe0c9: mov r14, r11
    r14 = v5544;

    // 0x180dfe0cc: mov r8, qword ptr [rbp - 0x18]
    r8 = v4886;

    // 0x180dfe0d0: or r11, r8
    r11 = v5544;

    // 0x180dfe0d3: imul rax, r11
    rax = v5555;

    // 0x180dfe0d7: add rcx, rax
    rcx = t136;

    // 0x180dfe0da: sub rdx, rax
    rdx = t137;

    // 0x180dfe0e0: or r13, r9
    r13 = v5201;

    // 0x180dfe0ea: imul rdx, r13
    rdx = v5604;

    // 0x180dfe0ee: add rdx, rcx
    rdx = t138;

    // 0x180dfe0f1: mov rax, qword ptr [rbp - 0xb0]
    rax = v3756;

    // 0x180dfe0f8: or rax, qword ptr [rbp - 0xb8]
    rax = t139;

    // 0x180dfe10e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3839;

    // 0x180dfe112: imul rsi, rcx
    rsi = t140;

    // 0x180dfe116: or r8, r14
    r8 = v5612;

    // 0x180dfe119: or r8, r9
    r8 = v5670;

    // 0x180dfe12a: imul r10, rcx
    r10 = t141;

    // 0x180dfe12e: imul r10, r8
    r10 = v5688;

    // 0x180dfe132: add r10, rsi
    r10 = t142;

    // 0x180dfe135: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3852;

    // 0x180dfe15e: or rax, qword ptr [rbp - 0xd0]
    rax = t143;

    // 0x180dfe165: setne cl
    rcx = t144;

    // 0x180dfe168: mov rax, qword ptr [rbp - 0x90]
    rax = v4862;

    // 0x180dfe176: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x180dfe17a: mov rax, qword ptr [rbp - 0x20]
    rax = v5457;

    // 0x180dfe18c: setne dl
    rdx = t145;

    // 0x180dfe192: or r14, rcx
    r14 = t146;

    // 0x180dfe195: and cl, dil
    rcx = t147;

    // 0x180dfe198: or dl, r15b
    rdx = t145;

    // 0x180dfe19b: movzx ecx, cl
    rcx = t148;

    // 0x180dfe1a1: and edx, ecx
    rdx = t149;

    // 0x180dfe1a3: mov rax, qword ptr [rbp - 0x88]
    rax = v5619;

    // 0x180dfe1aa: or rdx, rax
    rdx = t150;

    // 0x180dfe1ad: imul rdx, qword ptr [rbp - 0x70]
    rdx = t151;

    // 0x180dfe1b2: add rdx, r13
    rdx = t152;

    // 0x180dfe1ba: mov r10, qword ptr [rbp - 0x68]
    r10 = v3839;

    // 0x180dfe1c8: imul r10, rcx
    r10 = t153;

    // 0x180dfe1cc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3865;

    // 0x180dfe1d3: lea rcx, [rdx + r10]
    rcx = t154;

    // 0x180dfe1d7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3984;

    // 0x180dfe1db: sub rdx, rdi
    rdx = t155;

    // 0x180dfe1de: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4706;

    // 0x180dfe1e9: add rdx, rdi
    rdx = v5920;

    // 0x180dfe1ec: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3779;

    // 0x180dfe1f0: imul rcx, rbx
    rcx = t156;

    // 0x180dfe1f4: add rsi, rcx
    rsi = t157;

    // 0x180dfe1f7: sub r10, rcx
    r10 = t158;

    // 0x180dfe208: mov rdi, rdx
    rdi = v5936;

    // 0x180dfe219: add rcx, r10
    rcx = t159;

    // 0x180dfe21c: mov rdi, rcx
    rdi = v5980;

    // 0x180dfe21f: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5988;

    // 0x180dfe224: add rdx, r10
    rdx = t160;

    // 0x180dfe227: mov r15, r10
    r15 = v5958;

    // 0x180dfe22a: sub rdx, rdi
    rdx = t161;

    // 0x180dfe232: lea r10, [rdi + rdx]
    r10 = v5990;

    // 0x180dfe236: add rsi, r10
    rsi = t162;

    // 0x180dfe239: sub rcx, r10
    rcx = t163;

    // 0x180dfe23c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4062;

    // 0x180dfe24a: add r10, r15
    r10 = t164;

    // 0x180dfe24d: sub r10, rdi
    r10 = t165;

    // 0x180dfe250: sub r10, rdx
    r10 = v6052;

    // 0x180dfe253: mov r15, qword ptr [rbp - 0x18]
    r15 = v4886;

    // 0x180dfe25b: add rsi, rcx
    rsi = v6018;

    // 0x180dfe25e: sub r10, rcx
    r10 = v6060;

    // 0x180dfe26b: add rcx, r10
    rcx = t166;

    // 0x180dfe26e: imul rcx, rax
    rcx = v6092;

    // 0x180dfe272: mov r10, rax
    r10 = v5876;

    // 0x180dfe275: add rcx, rsi
    rcx = t167;

    // 0x180dfe280: or r14, r15
    r14 = v5841;

    // 0x180dfe283: or r14, r9
    r14 = v6125;

    // 0x180dfe290: imul rax, r14
    rax = t168;

    // 0x180dfe29e: add rcx, rax
    rcx = t169;

    // 0x180dfe2bb: imul rax, r8
    rax = v6170;

    // 0x180dfe2cc: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v3891;

    // 0x180dfe2e6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3904;

    // 0x180dfe2ed: imul rax, rdi
    rax = t170;

    // 0x180dfe2fb: mov rcx, rdi
    rcx = v6203;

    // 0x180dfe2fe: mov r9, rdi
    r9 = v6203;

    // 0x180dfe301: imul rcx, rdx
    rcx = t171;

    // 0x180dfe305: mov rdi, rcx
    rdi = v6215;

    // 0x180dfe308: imul rdi, r8
    rdi = v6219;

    // 0x180dfe30c: add rdi, rax
    rdi = t172;

    // 0x180dfe31a: imul rdx, r9
    rdx = t173;

    // 0x180dfe328: mov r9, qword ptr [rbp - 0x108]
    r9 = v3919;

    // 0x180dfe32f: imul rdi, r9
    rdi = t174;

    // 0x180dfe333: add rdi, rdx
    rdi = t175;

    // 0x180dfe336: add rdx, r9
    rdx = t176;

    // 0x180dfe339: imul rdi, rbx
    rdi = t177;

    // 0x180dfe33d: sub rdx, rdi
    rdx = t178;

    // 0x180dfe340: imul rdx, r11
    rdx = v6283;

    // 0x180dfe344: add rax, rdi
    rax = t179;

    // 0x180dfe347: sub rcx, rdi
    rcx = t180;

    // 0x180dfe34a: add rax, rdx
    rax = t181;

    // 0x180dfe34d: sub rcx, rdx
    rcx = t182;

    // 0x180dfe350: mov r11, r10
    r11 = v6104;

    // 0x180dfe353: imul rcx, r10
    rcx = v6319;

    // 0x180dfe357: add rcx, rax
    rcx = t183;

    // 0x180dfe362: mov rax, qword ptr [rbp - 0x38]
    rax = v5527;

    // 0x180dfe366: imul rax, r8
    rax = v6352;

    // 0x180dfe36a: add rax, qword ptr [rbp - 0x28]
    rax = t184;

    // 0x180dfe380: imul rax, qword ptr [rbp - 0x80]
    rax = t185;

    // 0x180dfe385: imul rax, r8
    rax = v6379;

    // 0x180dfe389: add rax, qword ptr [rbp - 0x128]
    rax = t186;

    // 0x180dfe398: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3958;

    // 0x180dfe39f: mov rax, rdx
    rax = v6406;

    // 0x180dfe3a2: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3971;

    // 0x180dfe3b0: add rdx, rcx
    rdx = v6410;

    // 0x180dfe3c1: mov rsi, rdx
    rsi = v6424;

    // 0x180dfe3d2: mov r8, qword ptr [rbp - 0x50]
    r8 = v4006;

    // 0x180dfe3d6: sub rax, r8
    rax = v6408;

    // 0x180dfe3dd: add r8, rax
    r8 = v6456;

    // 0x180dfe3e0: sub rcx, r8
    rcx = v6434;

    // 0x180dfe3e3: mov rsi, rcx
    rsi = v6468;

    // 0x180dfe3e6: mov r9, qword ptr [rbp - 0x40]
    r9 = v4459;

    // 0x180dfe3ea: imul rsi, r9
    rsi = v6476;

    // 0x180dfe3ee: sub rdx, r8
    rdx = v6442;

    // 0x180dfe3f4: mov r10, qword ptr [rbp - 0x30]
    r10 = v4743;

    // 0x180dfe3fc: add rdx, rsi
    rdx = v6480;

    // 0x180dfe3ff: add r8, rdx
    r8 = v6506;

    // 0x180dfe405: add rdx, rax
    rdx = v6506;

    // 0x180dfe40c: add r8, rcx
    r8 = v6514;

    // 0x180dfe40f: add rdx, rcx
    rdx = v6530;

    // 0x180dfe415: imul rdx, r11
    rdx = v6558;

    // 0x180dfe424: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3826;

    // 0x180dfe428: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4425;

    // 0x180dfe42f: add rdx, rsi
    rdx = t187;

    // 0x180dfe43c: mov rcx, rax
    rcx = v6601;

    // 0x180dfe43f: sub rcx, rdx
    rcx = t188;

    // 0x180dfe442: imul rcx, r9
    rcx = v6605;

    // 0x180dfe446: mov r8, r9
    r8 = v6478;

    // 0x180dfe449: add rcx, rdx
    rcx = t189;

    // 0x180dfe456: sub rdx, rcx
    rdx = t190;

    // 0x180dfe45d: mov r9, r10
    r9 = v6500;

    // 0x180dfe460: add rdx, rcx
    rdx = v6619;

    // 0x180dfe463: sub rax, rdx
    rax = t191;

    // 0x180dfe470: add rcx, rdx
    rcx = t192;

    // 0x180dfe477: add rcx, rax
    rcx = v6661;

    // 0x180dfe482: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5752;

    // 0x180dfe486: or rcx, r15
    rcx = v6692;

    // 0x180dfe493: imul rax, rcx
    rax = v6701;

    // 0x180dfe497: mov rdx, rcx
    rdx = v6694;

    // 0x180dfe4b9: imul rax, rdx
    rax = v6730;

    // 0x180dfe4ea: add rcx, rax
    rcx = v6763;

    // 0x180dfe502: add rax, rsi
    rax = v6589;

    // 0x180dfe516: add rdx, rcx
    rdx = v6797;

    // 0x180dfe52b: imul rdx, rbx
    rdx = t193;

    // 0x180dfe539: lea rax, [rdx + rcx]
    rax = t194;

    // 0x180dfe53d: imul rax, r8
    rax = v6836;

    // 0x180dfe541: sub rdx, rax
    rdx = t195;

    // 0x180dfe54e: add rsi, rdx
    rsi = t196;

    // 0x180dfe555: sub rdx, rsi
    rdx = v6842;

    // 0x180dfe558: add rcx, rdx
    rcx = t197;

    // 0x180dfe55f: sub rdx, rcx
    rdx = v6864;

    // 0x180dfe56c: add rdi, rdx
    rdi = t198;

    // 0x180dfe56f: imul rdi, r11
    rdi = v6894;

    // 0x180dfe573: add rax, qword ptr [rbp - 0x120]
    rax = t199;

    // 0x180dfe57a: add rax, rsi
    rax = v6906;

    // 0x180dfe57d: add rax, rcx
    rax = v6914;

    // 0x180dfe580: add rax, rdi
    rax = t200;

    // 0x180dfe58d: add rcx, qword ptr [rbp - 0x20]
    rcx = t201;

    // 0x180dfe591: add rcx, rax
    rcx = t202;

    // 0x180dfe59b: pop rbp
    rbp = v2057;

    // 0x18039f393: mov rsp, r12
    rsp = v5795;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5696;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5641;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5889;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6106;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6155;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6186;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6225;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6333;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6358;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6387;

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
    rax = v6570;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v6988;

    // 0x180019c53: mov rbp, rdx
    rbp = v6998;

    // 0x180019c56: mov rsi, rcx
    rsi = v6996;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4822;

    // 0x180019c6b: mov rdi, r9
    rdi = v7010;

    // 0x180019c6e: imul rdi, rdx
    rdi = t203;

    // 0x180019c72: mov r8, rdi
    r8 = v7176;

    // 0x180019c75: shr r8, 0x20
    r8 = t204;

    // 0x180019c79: mov rcx, rdi
    rcx = v7176;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t205;

    // 0x180019c80: shr r8, cl
    r8 = t206;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7215;

    // 0x180019c97: sub rcx, r12
    rcx = v7217;

    // 0x180019ca3: xor rdi, r8
    rdi = t207;

    // 0x180019ca6: imul rdi, rdx
    rdi = t208;

    // 0x180019caa: xor rdi, r9
    rdi = t209;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7213;

    // 0x180019cb8: sub rcx, r13
    rcx = v7267;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7170;

    // 0x180019cc4: sub rax, r13
    rax = v7215;

    // 0x180019cd1: imul rcx, rdi
    rcx = t210;

    // 0x180019cdf: xor r15, rcx
    r15 = t211;

    // 0x180019ce7: mov rbp, rax
    rbp = v7290;

    // 0x180019cea: mov ecx, r15d
    rcx = t212;

    // 0x180019cfa: imul rcx, rdi
    rcx = t213;

    // 0x180019d08: xor rdx, rcx
    rdx = t214;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7344;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7351;

    // 0x180019d11: add rbp, rax
    rbp = v7290;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7288;

    // 0x180019d23: cmova rbp, rdx
    rbp = t215;

    // 0x180019d31: imul rax, rdi
    rax = t216;

    // 0x180019d44: xor rcx, r9
    rcx = t217;

    // 0x180019d47: xor rcx, rax
    rcx = t218;

    // 0x180019d54: imul rax, rdi
    rax = t219;

    // 0x180019d5f: sub r8, rax
    r8 = t220;

    // 0x180019d62: mov rdx, rbp
    rdx = v7397;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee7f = t228;
    *(uint8_t*)0x7fff001fee7e = t229;
    *(uint8_t*)0x7fff001fee7d = t230;
    *(uint8_t*)0x7fff001fee7c = t231;
    *(uint8_t*)0x7fff001fee7b = t232;
    *(uint8_t*)0x7fff001fee7a = t233;
    *(uint8_t*)0x7fff001fee79 = t234;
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
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001feebf = t242;
    *(uint8_t*)0x7fff001feebe = t243;
    *(uint8_t*)0x7fff001feebd = t244;
    *(uint8_t*)0x7fff001feebc = t245;
    *(uint8_t*)0x7fff001feebb = t246;
    *(uint8_t*)0x7fff001feeba = t247;
    *(uint8_t*)0x7fff001feeb9 = t248;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t249;
    *(uint8_t*)0x7fff001feec6 = t250;
    *(uint8_t*)0x7fff001feec5 = t251;
    *(uint8_t*)0x7fff001feec4 = t252;
    *(uint8_t*)0x7fff001feec3 = t253;
    *(uint8_t*)0x7fff001feec2 = t254;
    *(uint8_t*)0x7fff001feec1 = t255;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t256;
    *(uint8_t*)0x7fff001feee6 = t257;
    *(uint8_t*)0x7fff001feee5 = t258;
    *(uint8_t*)0x7fff001feee4 = t259;
    *(uint8_t*)0x7fff001feee3 = t260;
    *(uint8_t*)0x7fff001feee2 = t261;
    *(uint8_t*)0x7fff001feee1 = t262;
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
    *(uint8_t*)0x7fff001feeff = t263;
    *(uint8_t*)0x7fff001feefe = t264;
    *(uint8_t*)0x7fff001feefd = t265;
    *(uint8_t*)0x7fff001feefc = t266;
    *(uint8_t*)0x7fff001feefb = t267;
    *(uint8_t*)0x7fff001feefa = t268;
    *(uint8_t*)0x7fff001feef9 = t269;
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
    *(uint8_t*)0x7fff001fef0f = t270;
    *(uint8_t*)0x7fff001fef0e = t271;
    *(uint8_t*)0x7fff001fef0d = t272;
    *(uint8_t*)0x7fff001fef0c = t273;
    *(uint8_t*)0x7fff001fef0b = t274;
    *(uint8_t*)0x7fff001fef0a = t275;
    *(uint8_t*)0x7fff001fef09 = t276;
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
    *(uint8_t*)0x7fff001fef37 = t277;
    *(uint8_t*)0x7fff001fef36 = t278;
    *(uint8_t*)0x7fff001fef35 = t279;
    *(uint8_t*)0x7fff001fef34 = t280;
    *(uint8_t*)0x7fff001fef33 = t281;
    *(uint8_t*)0x7fff001fef32 = t282;
    *(uint8_t*)0x7fff001fef31 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef7f = t291;
    *(uint8_t*)0x7fff001fef7e = t292;
    *(uint8_t*)0x7fff001fef7d = t293;
    *(uint8_t*)0x7fff001fef7c = t294;
    *(uint8_t*)0x7fff001fef7b = t295;
    *(uint8_t*)0x7fff001fef7a = t296;
    *(uint8_t*)0x7fff001fef79 = t297;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t298;
    *(uint8_t*)0x7fff001fefbe = t299;
    *(uint8_t*)0x7fff001fefbd = t300;
    *(uint8_t*)0x7fff001fefbc = t301;
    *(uint8_t*)0x7fff001fefbb = t302;
    *(uint8_t*)0x7fff001fefba = t303;
    *(uint8_t*)0x7fff001fefb9 = t304;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c4853: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812e7bc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812e7bd4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1812e7be6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1812e7bf8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1812e7c0d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180dfd7fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dfd80f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x180dfd820: mov esi, eax
    *(bytes<0>*)<sym> = t312;

    // 0x180dfd822: and esi, edx
    *(bytes<0>*)<sym> = t313;

    // 0x180dfd832: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t314;

    // 0x180dfd835: and ebx, edx
    *(bytes<0>*)<sym> = t315;

    // 0x180dfd837: lea r9d, [rax + rdi]
    *(bytes<0>*)<sym> = t316;

    // 0x180dfd83b: add r9d, 0x10
    *(bytes<0>*)<sym> = t317;

    // 0x180dfd83f: and r9d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x180dfd849: mov r11d, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x180dfd84c: and r11d, edx
    *(bytes<0>*)<sym> = t320;

    // 0x180dfd852: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x180dfd85f: cmp esi, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x180dfd865: add r8d, edi
    *(bytes<0>*)<sym> = t322;

    // 0x180dfd868: add ecx, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x180dfd86e: and r14d, edx
    *(bytes<0>*)<sym> = t324;

    // 0x180dfd873: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t325;

    // 0x180dfd87b: add ecx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x180dfd88e: mov r10d, r15d
    *(bytes<0>*)<sym> = t327;

    // 0x180dfd891: and r10d, edx
    *(bytes<0>*)<sym> = t328;

    // 0x180dfd897: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t329;
    *(uint8_t*)0x7fff001fed0e = t330;
    *(uint8_t*)0x7fff001fed0d = t331;
    *(uint8_t*)0x7fff001fed0c = t332;
    *(uint8_t*)0x7fff001fed0b = t333;
    *(uint8_t*)0x7fff001fed0a = t334;
    *(uint8_t*)0x7fff001fed09 = t335;
    *(uint64_t*)0x7fff001fed08 = v2929;

    // 0x180dfd8a4: cmp r11d, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x180dfd8ad: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t337;

    // 0x180dfd8b8: mov r14d, r11d
    *(bytes<0>*)<sym> = t338;

    // 0x180dfd8bb: and r14d, edi
    *(bytes<0>*)<sym> = t339;

    // 0x180dfd8be: or r14d, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x180dfd8c1: add r14d, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x180dfd8c4: add r15d, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x180dfd8c7: and edx, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x180dfd8cd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t344;

    // 0x180dfd8d7: and r13d, esi
    *(bytes<0>*)<sym> = t345;

    // 0x180dfd8da: add r13d, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x180dfd8ea: or ecx, r13d
    *(bytes<0>*)<sym> = t347;

    // 0x180dfd8ff: xor r9d, r12d
    *(bytes<0>*)<sym> = t348;

    // 0x180dfd902: cmp r10d, edx
    *(bytes<0>*)<sym> = t349;

    // 0x180dfd919: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t350;

    // 0x180dfd92d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t351;

    // 0x180dfd93c: movzx ecx, sil
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x180dfd956: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb45874fd48f9ed17;

    // 0x180dfd959: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180dfd96a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb45874fd48f9ed18;

    // 0x180dfd993: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb1b730545df52a4;

    // 0x180dfda55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v3607;

    // 0x180dfda73: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t361;
    *(uint8_t*)0x7fff001fed66 = t362;
    *(uint8_t*)0x7fff001fed65 = t363;
    *(uint8_t*)0x7fff001fed64 = t364;
    *(uint8_t*)0x7fff001fed63 = t365;
    *(uint8_t*)0x7fff001fed62 = t366;
    *(uint8_t*)0x7fff001fed61 = t367;
    *(uint64_t*)0x7fff001fed60 = v3647;

    // 0x180dfda94: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v3366;

    // 0x180dfdac7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t375;
    *(uint8_t*)0x7fff001fed86 = t376;
    *(uint8_t*)0x7fff001fed85 = t377;
    *(uint8_t*)0x7fff001fed84 = t378;
    *(uint8_t*)0x7fff001fed83 = t379;
    *(uint8_t*)0x7fff001fed82 = t380;
    *(uint8_t*)0x7fff001fed81 = t381;
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x180dfdad8: and r8d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x180dfdaec: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t383;
    *(uint8_t*)0x7fff001fedd6 = t384;
    *(uint8_t*)0x7fff001fedd5 = t385;
    *(uint8_t*)0x7fff001fedd4 = t386;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v3779;

    // 0x180dfdaf8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t390;
    *(uint8_t*)0x7fff001fed16 = t391;
    *(uint8_t*)0x7fff001fed15 = t392;
    *(uint8_t*)0x7fff001fed14 = t393;
    *(uint8_t*)0x7fff001fed13 = t394;
    *(uint8_t*)0x7fff001fed12 = t395;
    *(uint8_t*)0x7fff001fed11 = t396;
    *(uint64_t*)0x7fff001fed10 = v3807;

    // 0x180dfdb02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x53;
    *(uint8_t*)0x7fff001fedbe = 0xb3;
    *(uint8_t*)0x7fff001fedbd = 0xab;
    *(uint8_t*)0x7fff001fedbc = 0x32;
    *(uint8_t*)0x7fff001fedbb = 0x2d;
    *(uint8_t*)0x7fff001fedba = 0xd5;
    *(uint8_t*)0x7fff001fedb9 = 0x9b;
    *(uint64_t*)0x7fff001fedb8 = v3826;

    // 0x180dfdb0a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v3839;

    // 0x180dfdb12: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v3852;

    // 0x180dfdb20: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t411;
    *(uint8_t*)0x7fff001fed56 = t412;
    *(uint8_t*)0x7fff001fed55 = t413;
    *(uint8_t*)0x7fff001fed54 = t414;
    *(uint8_t*)0x7fff001fed53 = t415;
    *(uint8_t*)0x7fff001fed52 = t416;
    *(uint8_t*)0x7fff001fed51 = t417;
    *(uint64_t*)0x7fff001fed50 = v3865;

    // 0x180dfdb2e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3878;

    // 0x180dfdb3c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t418;
    *(uint8_t*)0x7fff001fed3e = t419;
    *(uint8_t*)0x7fff001fed3d = t420;
    *(uint8_t*)0x7fff001fed3c = t421;
    *(uint8_t*)0x7fff001fed3b = t422;
    *(uint8_t*)0x7fff001fed3a = t423;
    *(uint8_t*)0x7fff001fed39 = t424;
    *(uint64_t*)0x7fff001fed38 = v3891;

    // 0x180dfdb4a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t425;
    *(uint8_t*)0x7fff001fed36 = t426;
    *(uint8_t*)0x7fff001fed35 = t427;
    *(uint8_t*)0x7fff001fed34 = t428;
    *(uint8_t*)0x7fff001fed33 = t429;
    *(uint8_t*)0x7fff001fed32 = t430;
    *(uint8_t*)0x7fff001fed31 = t431;
    *(uint64_t*)0x7fff001fed30 = v3904;

    // 0x180dfdb5f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t432;
    *(uint8_t*)0x7fff001fed2e = t433;
    *(uint8_t*)0x7fff001fed2d = t434;
    *(uint8_t*)0x7fff001fed2c = t435;
    *(uint8_t*)0x7fff001fed2b = t436;
    *(uint8_t*)0x7fff001fed2a = t437;
    *(uint8_t*)0x7fff001fed29 = t438;
    *(uint64_t*)0x7fff001fed28 = v3919;

    // 0x180dfdb6d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v3932;

    // 0x180dfdb78: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3945;

    // 0x180dfdb83: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3958;

    // 0x180dfdb91: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0xcf;
    *(uint8_t*)0x7fff001fed1d = 0xce;
    *(uint8_t*)0x7fff001fed1c = 0x9b;
    *(uint8_t*)0x7fff001fed1b = 0x74;
    *(uint8_t*)0x7fff001fed1a = 0x53;
    *(uint8_t*)0x7fff001fed19 = 0x44;
    *(uint64_t*)0x7fff001fed18 = v3971;

    // 0x180dfdb9f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0x5e;
    *(uint8_t*)0x7fff001feddd = 0x34;
    *(uint8_t*)0x7fff001feddc = 0xdb;
    *(uint8_t*)0x7fff001feddb = 0xf7;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0x69;
    *(uint64_t*)0x7fff001fedd8 = v3984;

    // 0x180dfdbb1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4006;

    // 0x180dfdbe9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x6d;
    *(uint8_t*)0x7fff001fed5e = 0x9e;
    *(uint8_t*)0x7fff001fed5d = 0xdb;
    *(uint8_t*)0x7fff001fed5c = 0x5f;
    *(uint8_t*)0x7fff001fed5b = 0x85;
    *(uint8_t*)0x7fff001fed5a = 0xfa;
    *(uint8_t*)0x7fff001fed59 = 0x5a;
    *(uint64_t*)0x7fff001fed58 = v4062;

    // 0x180dfdc1a: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v4006;

    // 0x180dfdc68: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3917;

    // 0x180dfdc76: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3401;

    // 0x180dfdc8b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4269;

    // 0x180dfdd09: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t446;
    *(uint8_t*)0x7fff001fed4e = t447;
    *(uint8_t*)0x7fff001fed4d = t448;
    *(uint8_t*)0x7fff001fed4c = t449;
    *(uint8_t*)0x7fff001fed4b = t450;
    *(uint8_t*)0x7fff001fed4a = t451;
    *(uint8_t*)0x7fff001fed49 = t452;
    *(uint64_t*)0x7fff001fed48 = v4425;

    // 0x180dfdd27: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4459;

    // 0x180dfddf0: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x302716c;

    // 0x180dfddf8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4706;

    // 0x180dfde14: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4743;

    // 0x180dfde1f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xdf;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xba;
    *(uint8_t*)0x7fff001fed9c = 0x7f;
    *(uint8_t*)0x7fff001fed9b = 0x47;
    *(uint8_t*)0x7fff001fed9a = 0xfd;
    *(uint8_t*)0x7fff001fed99 = 0xef;
    *(uint64_t*)0x7fff001fed98 = v4760;

    // 0x180dfde5c: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v4822;

    // 0x180dfde7a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x9b;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0x4;
    *(uint8_t*)0x7fff001feda3 = 0xc4;
    *(uint8_t*)0x7fff001feda2 = 0x5b;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v4862;

    // 0x180dfde91: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4886;

    // 0x180dfdec1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x57;
    *(uint8_t*)0x7fff001fed6d = 0x4;
    *(uint8_t*)0x7fff001fed6c = 0x74;
    *(uint8_t*)0x7fff001fed6b = 0xa;
    *(uint8_t*)0x7fff001fed6a = 0x5a;
    *(uint8_t*)0x7fff001fed69 = 0x21;
    *(uint64_t*)0x7fff001fed68 = v4953;

    // 0x180dfdff6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6e9820761eabc603;

    // 0x180dfe064: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t453;
    *(uint8_t*)0x7fff001fee16 = t454;
    *(uint8_t*)0x7fff001fee15 = t455;
    *(uint8_t*)0x7fff001fee14 = t456;
    *(uint8_t*)0x7fff001fee13 = t457;
    *(uint8_t*)0x7fff001fee12 = t458;
    *(uint8_t*)0x7fff001fee11 = t459;
    *(uint64_t*)0x7fff001fee10 = v5457;

    // 0x180dfe0a4: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v5512;

    // 0x180dfe0ac: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t467;
    *(uint8_t*)0x7fff001fedfe = t468;
    *(uint8_t*)0x7fff001fedfd = t469;
    *(uint8_t*)0x7fff001fedfc = t470;
    *(uint8_t*)0x7fff001fedfb = t471;
    *(uint8_t*)0x7fff001fedfa = t472;
    *(uint8_t*)0x7fff001fedf9 = t473;
    *(uint64_t*)0x7fff001fedf8 = v5527;

    // 0x180dfe0e3: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5619;

    // 0x180dfe13c: sub qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t474;
    *(uint8_t*)0x7fff001fedc6 = t475;
    *(uint8_t*)0x7fff001fedc5 = t476;
    *(uint8_t*)0x7fff001fedc4 = t477;
    *(uint8_t*)0x7fff001fedc3 = t478;
    *(uint8_t*)0x7fff001fedc2 = t479;
    *(uint8_t*)0x7fff001fedc1 = t480;
    *(uint64_t*)0x7fff001fedc0 = t481;

    // 0x180dfe158: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5752;

    // 0x180dfe17e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t482;
    *(uint8_t*)0x7fff001fee46 = t483;
    *(uint8_t*)0x7fff001fee45 = t484;
    *(uint8_t*)0x7fff001fee44 = t485;
    *(uint8_t*)0x7fff001fee43 = t486;
    *(uint8_t*)0x7fff001fee42 = t487;
    *(uint8_t*)0x7fff001fee41 = t488;
    *(uint64_t*)0x7fff001fee40 = v5797;

    // 0x180dfe182: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v5696;

    // 0x180dfe187: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t496;
    *(uint8_t*)0x7fff001fee7e = t497;
    *(uint8_t*)0x7fff001fee7d = t498;
    *(uint8_t*)0x7fff001fee7c = t499;
    *(uint8_t*)0x7fff001fee7b = t500;
    *(uint8_t*)0x7fff001fee7a = t501;
    *(uint8_t*)0x7fff001fee79 = t502;
    *(uint64_t*)0x7fff001fee78 = v5641;

    // 0x180dfe19b: movzx ecx, cl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x180dfe1a1: and edx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x180dfe1b5: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v5889;

    // 0x180dfe278: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
    *(uint64_t*)0x7fff001feec0 = v6106;

    // 0x180dfe2a9: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6155;

    // 0x180dfe2d4: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t520;
    *(uint8_t*)0x7fff001feee6 = t521;
    *(uint8_t*)0x7fff001feee5 = t522;
    *(uint8_t*)0x7fff001feee4 = t523;
    *(uint8_t*)0x7fff001feee3 = t524;
    *(uint8_t*)0x7fff001feee2 = t525;
    *(uint8_t*)0x7fff001feee1 = t526;
    *(uint64_t*)0x7fff001feee0 = v6186;

    // 0x180dfe30f: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t527;
    *(uint8_t*)0x7fff001feefe = t528;
    *(uint8_t*)0x7fff001feefd = t529;
    *(uint8_t*)0x7fff001feefc = t530;
    *(uint8_t*)0x7fff001feefb = t531;
    *(uint8_t*)0x7fff001feefa = t532;
    *(uint8_t*)0x7fff001feef9 = t533;
    *(uint64_t*)0x7fff001feef8 = v6225;

    // 0x180dfe35a: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v6333;

    // 0x180dfe36e: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
    *(uint64_t*)0x7fff001fef30 = v6358;

    // 0x180dfe390: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t548;
    *(uint8_t*)0x7fff001fef66 = t549;
    *(uint8_t*)0x7fff001fef65 = t550;
    *(uint8_t*)0x7fff001fef64 = t551;
    *(uint8_t*)0x7fff001fef63 = t552;
    *(uint8_t*)0x7fff001fef62 = t553;
    *(uint8_t*)0x7fff001fef61 = t554;
    *(uint64_t*)0x7fff001fef60 = v6387;

    // 0x180dfe41c: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6570;

    // 0x180dfe47a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v6673;

    // 0x180dfe4a7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6711;

    // 0x180dfe4ca: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6738;

    // 0x180dfe519: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6809;

    // 0x18039f396: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x18039f39b;

    // 0x18039f3a3: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x18039f3a8;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t562;
    *(uint8_t*)0x7fff001feff6 = t563;
    *(uint8_t*)0x7fff001feff5 = t564;
    *(uint8_t*)0x7fff001feff4 = t565;
    *(uint8_t*)0x7fff001feff3 = t566;
    *(uint8_t*)0x7fff001feff2 = t567;
    *(uint8_t*)0x7fff001feff1 = t568;
    *(uint64_t*)0x7fff001feff0 = v7004;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t569;
    *(uint8_t*)0x7fff001fefee = t570;
    *(uint8_t*)0x7fff001fefed = t571;
    *(uint8_t*)0x7fff001fefec = t572;
    *(uint8_t*)0x7fff001fefeb = t573;
    *(uint8_t*)0x7fff001fefea = t574;
    *(uint8_t*)0x7fff001fefe9 = t575;
    *(uint64_t*)0x7fff001fefe8 = v7008;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t576;
    *(uint8_t*)0x7fff001fefe6 = t577;
    *(uint8_t*)0x7fff001fefe5 = t578;
    *(uint8_t*)0x7fff001fefe4 = t579;
    *(uint8_t*)0x7fff001fefe3 = t580;
    *(uint8_t*)0x7fff001fefe2 = t581;
    *(uint8_t*)0x7fff001fefe1 = t582;
    *(uint64_t*)0x7fff001fefe0 = v7028;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7018;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t583;
    *(uint8_t*)0x7fff001fefd6 = t584;
    *(uint8_t*)0x7fff001fefd5 = t585;
    *(uint8_t*)0x7fff001fefd4 = t586;
    *(uint8_t*)0x7fff001fefd3 = t587;
    *(uint8_t*)0x7fff001fefd2 = t588;
    *(uint8_t*)0x7fff001fefd1 = t589;
    *(uint64_t*)0x7fff001fefd0 = v7024;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t590;
    *(uint8_t*)0x7fff001fefce = t591;
    *(uint8_t*)0x7fff001fefcd = t592;
    *(uint8_t*)0x7fff001fefcc = t593;
    *(uint8_t*)0x7fff001fefcb = t594;
    *(uint8_t*)0x7fff001fefca = t595;
    *(uint8_t*)0x7fff001fefc9 = t596;
    *(uint64_t*)0x7fff001fefc8 = v6982;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t597;
    *(uint8_t*)0x7fff001fefc6 = t598;
    *(uint8_t*)0x7fff001fefc5 = t599;
    *(uint8_t*)0x7fff001fefc4 = t600;
    *(uint8_t*)0x7fff001fefc3 = t601;
    *(uint8_t*)0x7fff001fefc2 = t602;
    *(uint8_t*)0x7fff001fefc1 = t603;
    *(uint64_t*)0x7fff001fefc0 = v7038;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t604;
    *(uint8_t*)0x7fff001fefbe = t605;
    *(uint8_t*)0x7fff001fefbd = t606;
    *(uint8_t*)0x7fff001fefbc = t607;
    *(uint8_t*)0x7fff001fefbb = t608;
    *(uint8_t*)0x7fff001fefba = t609;
    *(uint8_t*)0x7fff001fefb9 = t610;
    *(uint64_t*)0x7fff001fefb8 = v7016;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7170;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7170;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v7164;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7269;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t618;
    *(uint8_t*)0x7fff001fef86 = t619;
    *(uint8_t*)0x7fff001fef85 = t620;
    *(uint8_t*)0x7fff001fef84 = t621;
    *(uint8_t*)0x7fff001fef83 = t622;
    *(uint8_t*)0x7fff001fef82 = t623;
    *(uint8_t*)0x7fff001fef81 = t624;
    *(uint64_t*)0x7fff001fef80 = v7166;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffff9ffffffffc00;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x60;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x4;
    *(uint64_t*)0x7fff001fefa8 = v7288;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t627;
    *(uint8_t*)0x7fff001fefa6 = t628;
    *(uint8_t*)0x7fff001fefa5 = t629;
    *(uint8_t*)0x7fff001fefa4 = t630;
    *(uint8_t*)0x7fff001fefa3 = t631;
    *(uint8_t*)0x7fff001fefa2 = t632;
    *(uint8_t*)0x7fff001fefa1 = t633;
    *(uint64_t*)0x7fff001fefa0 = v7010;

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
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;
```
