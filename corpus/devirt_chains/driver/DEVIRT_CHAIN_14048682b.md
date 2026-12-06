# Devirtualized pseudocode — chain driver_14048682b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048682b` |
| seed | `0x180f3705d9ea6aa6` |
| insns_emulated | `3562` |
| expected_insns | `854` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 6345 |
| stmts after lifting | 2053 |
| constant-only writes before fold | 923 |
| constant-only writes after fold  | 923 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a76
```

## CSE common sub-expressions

```
    t1 = (v3027 ^ v3025)
    t2 = (v3029 * v3025)
    t3 = (v3040 >> 0x3c)
    t4 = (v3049 >> 0x20)
    t5 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
    t6 = (v3058 ^ v3036)
    t7 = (v3074 ^ v3072)
    t8 = (v3076 * v3072)
    t9 = (v3087 >> 0x3c)
   t10 = (v3096 >> 0x20)
   t11 = (v3098 >> (zext<64>(extract<7:0>(v3089)) & 0x3f))
   t12 = (v3065 * v3025)
   t13 = (v3105 ^ v3083)
   t14 = (v3116 * v3072)
   t15 = (v3123 ^ v3112)
   t16 = (v3136 ^ v3134)
   t17 = (v3138 * v3134)
   t18 = (v3149 >> 0x3c)
   t19 = (v3158 >> 0x20)
   t20 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t21 = (v3174 + v3127)
   t22 = (v3167 ^ v3145)
   t23 = (v3184 * v3134)
   t24 = (v3191 ^ v3112)
   t25 = (v3202 ^ v3195)
   t26 = (v3213 ^ v3211)
   t27 = (v3226 * v3211)
   t28 = (v3237 >> 0x3c)
   t29 = (v3246 >> 0x20)
   t30 = (v3248 >> (zext<64>(extract<7:0>(v3239)) & 0x3f))
   t31 = (v3255 ^ v3233)
   t32 = (v3262 * v3211)
   t33 = (v3269 ^ v3112)
   t34 = (v3280 ^ v3273)
   t35 = (v3282 | v3204)
   t36 = concat(0x0, ((v3301 == 1) ? 0x1 : 0x0))
   t37 = (v3307 ^ v3305)
   t38 = (v3309 * v3305)
   t39 = (v3320 >> 0x3c)
   t40 = (v3329 >> 0x20)
   t41 = (v3331 >> (zext<64>(extract<7:0>(v3322)) & 0x3f))
   t42 = (v3338 ^ v3316)
   t43 = (v3345 * v3305)
   t44 = (v3352 ^ v3112)
   t45 = concat(0x0, ((v3371 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3377)
   t47 = (v3400 ^ v3398)
   t48 = (v3402 * v3398)
   t49 = (v3413 >> 0x3c)
   t50 = (v3422 >> 0x20)
   t51 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t52 = (v3440 ^ v3438)
   t53 = (v3442 * v3438)
   t54 = (v3453 >> 0x3c)
   t55 = (v3473 >> 0x20)
   t56 = (v3475 >> (zext<64>(extract<7:0>(v3455)) & 0x3f))
   t57 = (v3431 ^ v3409)
   t58 = (v3489 * v3398)
   t59 = (v3482 ^ v3449)
   t60 = (v3500 * v3438)
   t61 = (v3507 ^ v3496)
   t62 = (v3518 ^ v3511)
   t63 = (v3542 ^ v3540)
   t64 = (v3544 * v3540)
   t65 = (v3555 >> 0x3c)
   t66 = (v3564 >> 0x20)
   t67 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t68 = (v3573 ^ v3551)
   t69 = (v3580 * v3540)
   t70 = (v3587 ^ v3496)
   t71 = (v3598 ^ v3591)
   t72 = (v3622 ^ v3620)
   t73 = (v3635 * v3620)
   t74 = (v3646 >> 0x3c)
   t75 = (v3655 >> 0x20)
   t76 = (v3657 >> (zext<64>(extract<7:0>(v3648)) & 0x3f))
   t77 = (v3664 ^ v3642)
   t78 = (v3671 * v3620)
   t79 = (v3678 ^ v3496)
   t80 = (v3689 ^ v3682)
   t81 = (v3176 * v3378)
   t82 = (v3733 - v3709)
   t83 = (v3747 | v3527)
   t84 = (v3749 | v3691)
   t85 = concat(0x0, ((v3768 == 1) ? 0x1 : 0x0))
   t86 = (v3396 ^ v3772)
   t87 = (v3774 * v3772)
   t88 = (v3785 >> 0x3c)
   t89 = (v3794 >> 0x20)
   t90 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t91 = (v3803 ^ v3781)
   t92 = (v3810 * v3772)
   t93 = (v3817 ^ v3496)
   t94 = (v3743 + v3709)
   t95 = (v3821 - v3828)
   t96 = (v3844 + v3836)
   t97 = zext<?>(v3854)
   t98 = (v3846 * v3855)
   t99 = (v3875 + v3828)
  t100 = (v3961 + v3887)
  t101 = (v4012 + v4004)
  t102 = (v4033 + v4004)
  t103 = (v4004 + v2058)
  t104 = (v4318 & v4152)
  t105 = (v4152 >> 0x2a)
  t106 = zext<?>(v4424)
  t107 = (v4437 >> 0x18)
  t108 = zext<?>(v4473)
  t109 = zext<?>(v4481)
  t110 = (v4489 >> 0x19)
  t111 = zext<?>(v4516)
  t112 = concat(0x0, (((~(v4534) & ~(v4538)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4559)
  t114 = zext<?>(v4570)
  t115 = zext<?>(v4596)
  t116 = (v4586 << 0x19)
  t117 = (v4604 | v4482)
  t118 = (v4137 >> 0x32)
  t119 = concat(0x0, (((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v4679)
  t121 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v4704)
  t123 = zext<?>(v4712)
  t124 = zext<?>(v4791)
  t125 = zext<?>(v4800)
  t126 = (v4817 & v4611)
  t127 = (v4809 << 0x32)
  t128 = (v4819 | v4826)
  t129 = (v4905 - v4840)
  t130 = (v4921 + v4913)
  t131 = (v4942 - v4944)
  t132 = (v4944 + v4967)
  t133 = (v4973 - v4971)
  t134 = (v5170 + v4833)
  t135 = (v5382 - v3879)
  t136 = (v5389 - v4967)
  t137 = (v5413 + v5405)
  t138 = (v4967 + v3963)
  t139 = (v5439 + v5431)
  t140 = (v5472 | v3715)
  t141 = (v5492 - v5494)
  t142 = (v5474 | v3378)
  t143 = (v5496 * v5504)
  t144 = (v5511 + v5494)
  t145 = -(v5515)
  t146 = zext<?>(v5580)
  t147 = zext<?>(v5583)
  t148 = zext<?>(v5591)
  t149 = zext<?>(v5600)
  t150 = zext<?>(v5605)
  t151 = zext<?>(v5613)
  t152 = zext<?>(v5622)
  t153 = zext<?>(v5631)
  t154 = zext<?>(v5640)
  t155 = (v5648 >> 0x1f)
  t156 = (v5657 >> 0x1e)
  t157 = zext<?>(v5668)
  t158 = concat(0x0, ((v5685 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v5710)
  t161 = zext<?>(v5721)
  t162 = zext<?>(v5726)
  t163 = zext<?>(v5735)
  t164 = (v5736 << 0x1f)
  t165 = (v5641 | v5746)
  t166 = zext<?>(v5760)
  t167 = zext<?>(v5768)
  t168 = (v5778 >> 0x3e)
  t169 = (v5659 >> 0x3d)
  t170 = concat(extract<63:8>(v5711), ((v5799 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x5c30e7, ((v5814 == 1) ? 0x1 : 0x0))
  t173 = concat(0x5c30e7, (((v5814 == 1) ? 0x1 : 0x0) | (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0))))
  t174 = concat(extract<63:8>(v5761), (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5839)
  t176 = zext<?>(v5847)
  t177 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, ((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, (((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) | (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) | (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5787)))
  t181 = concat(0x5c30e7, ((((v5814 == 1) ? 0x1 : 0x0) | (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5780)))
  t182 = concat(0x5c30e7, (((((v5814 == 1) ? 0x1 : 0x0) | (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5780)) - ((((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) | (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5787))))
  t183 = concat(0x5c30e7, ((((((v5814 == 1) ? 0x1 : 0x0) | (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5780)) - ((((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) | (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5787))) + 0x1))
  t184 = zext<?>(v5911)
  t185 = (v5912 << 0x3e)
  t186 = (v5753 & v5921)
  t187 = (v5923 | v5914)
  t188 = (v5776 - v5930)
  t189 = (v5974 + v5930)
  t190 = (v5930 - v5997)
  t191 = (v5997 + v5572)
  t192 = (v5999 - v5572)
  t193 = (v5562 - v5572)
  t194 = (v6076 * v6078)
  t195 = (v6086 - v6084)
  t196 = (v6088 - v6080)
  t197 = (v6096 + v6104)
  t198 = (v6078 - v6080)
  t199 = (v6122 - v6118)
  t200 = (v6106 - v6118)
  t201 = (v6080 + v6148)
  t202 = (v6167 + v6118)
  t203 = zext<?>(v6223)
  t204 = zext<?>(v6231)
  t205 = zext<?>(v6267)
  t206 = (v6282 >> 0x1f)
  t207 = zext<?>(v6309)
  t208 = zext<?>(v6312)
  t209 = concat(0x0, (((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6354)
  t212 = zext<?>(v6365)
  t213 = zext<?>(v6373)
  t214 = zext<?>(v6382)
  t215 = zext<?>(v6391)
  t216 = (v6383 << 0x1f)
  t217 = (v6221 >> 0x3e)
  t218 = concat(0x0, extract<7:0>(v6420))
  t219 = concat(0x0, (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6446)
  t221 = concat(extract<63:8>(v6447), ((v6460 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, ((((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)))
  t223 = concat(0x0, (((((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)) | (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v6366), (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6488)
  t226 = zext<?>(v6497)
  t227 = concat(extract<63:8>(v6392), ((v6511 == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, (extract<7:0>(v6420) + (((((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)) | (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))))
  t229 = concat(0x0, ((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6511 == 1) ? 0x1 : 0x0)))
  t230 = concat(0x0, (((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6511 == 1) ? 0x1 : 0x0)) | (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6511 == 1) ? 0x1 : 0x0)) | (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6420)))
  t232 = concat(0x0, ((extract<7:0>(v6420) + (((((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)) | (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))) - ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6511 == 1) ? 0x1 : 0x0)) | (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6420))))
  t233 = (v6406 & v6561)
  t234 = zext<?>(v6571)
  t235 = (v6572 << 0x3e)
  t236 = (v6563 - v6581)
  t237 = (v6583 + v6574)
  t238 = (v6599 + v6581)
  t239 = (v6611 | v6613)
  t240 = -(v6624)
  t241 = (v6615 * v6626)
  t242 = (v6642 - v6624)
  t243 = (v6649 - v6634)
  t244 = (v6665 + v6657)
  t245 = (v6634 + v6624)
  t246 = (v6626 - v6634)
  t247 = (v6725 | v3600)
  t248 = (v6738 - v6740)
  t249 = (v6727 | v3520)
  t250 = concat(extract<63:8>(v6723), ((v6773 == 0) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v6723), (((v6773 == 0) ? 0x1 : 0x0) & 0xe2))
  t252 = zext<?>(v6866)
  t253 = (v6867 | v6752)
  t254 = (v6876 * v6742)
  t255 = (v6885 + v6740)
  t256 = (v5504 * v4035)
  t257 = (v6912 + v6908)
  t258 = -(v6914)
  t259 = (v6924 + v6932)
  t260 = (v6942 - v6908)
  t261 = (v6908 + v6148)
  t262 = (v6944 - v6962)
  t263 = (v6934 - v6962)
  t264 = (v6952 + v6962)
  t265 = (v7035 * v7037)
  t266 = (v7043 * v7037)
  t267 = (v7049 + v7045)
  t268 = (v7051 * v5474)
  t269 = (v7045 - v7059)
  t270 = (v7071 + v7063)
  t271 = (v7063 - v7081)
  t272 = (v7093 + v7085)
  t273 = (v7115 + v7107)
  t274 = (v7039 + v2805)
  t275 = (v7129 + v7059)
  t276 = (v7137 + v7081)
  t277 = (v7169 + v7161)
  t278 = (v7171 + v5453)
  t279 = (v7353 * v7351)
  t280 = (v7359 >> 0x20)
  t281 = (v7368 >> 0x3c)
  t282 = (v7361 >> (zext<64>(extract<7:0>(v7370)) & 0x3f))
  t283 = (v7377 ^ v7355)
  t284 = (v7386 * v7351)
  t285 = (v7393 ^ v7347)
  t286 = (v7349 << 0x30)
  t287 = (v7404 | v7243)
  t288 = (v7418 * v7397)
  t289 = -(v7420)
  t290 = (v7436 * v7397)
  t291 = (v7442 ^ v7347)
  t292 = (v7444 ^ v7438)
  t293 = (v7458 * v7397)
  t294 = (v7464 - v7460)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v3021)
  t380 = extract<55:48>(v3021)
  t381 = extract<47:40>(v3021)
  t382 = extract<39:32>(v3021)
  t383 = extract<31:24>(v3021)
  t384 = extract<23:16>(v3021)
  t385 = extract<15:8>(v3021)
  t386 = (v3356 - v3363)
  t387 = (extract<31:0>(v3375) & extract<31:0>(v3303))
  t388 = extract<63:56>(v3378)
  t389 = extract<55:48>(v3378)
  t390 = extract<47:40>(v3378)
  t391 = extract<39:32>(v3378)
  t392 = extract<31:24>(v3377)
  t393 = extract<23:16>(v3377)
  t394 = extract<15:8>(v3377)
  t395 = extract<63:56>(v3520)
  t396 = extract<55:48>(v3520)
  t397 = extract<47:40>(v3520)
  t398 = extract<39:32>(v3520)
  t399 = extract<31:24>(v3520)
  t400 = extract<23:16>(v3520)
  t401 = extract<15:8>(v3520)
  t402 = extract<63:56>(v3600)
  t403 = extract<55:48>(v3600)
  t404 = extract<47:40>(v3600)
  t405 = extract<39:32>(v3600)
  t406 = extract<31:24>(v3600)
  t407 = extract<23:16>(v3600)
  t408 = extract<15:8>(v3600)
  t409 = extract<63:56>(v3396)
  t410 = extract<55:48>(v3396)
  t411 = extract<47:40>(v3396)
  t412 = extract<39:32>(v3396)
  t413 = extract<31:24>(v3396)
  t414 = extract<23:16>(v3396)
  t415 = extract<15:8>(v3396)
  t416 = extract<63:56>(v3691)
  t417 = extract<55:48>(v3691)
  t418 = extract<47:40>(v3691)
  t419 = extract<39:32>(v3691)
  t420 = extract<31:24>(v3691)
  t421 = extract<23:16>(v3691)
  t422 = extract<15:8>(v3691)
  t423 = (extract<31:0>(v3770) & 0x1)
  t424 = extract<63:56>(v3855)
  t425 = extract<55:48>(v3855)
  t426 = extract<47:40>(v3855)
  t427 = extract<39:32>(v3855)
  t428 = extract<31:24>(v3854)
  t429 = extract<23:16>(v3854)
  t430 = extract<15:8>(v3854)
  t431 = extract<63:56>(v3879)
  t432 = extract<55:48>(v3879)
  t433 = extract<47:40>(v3879)
  t434 = extract<39:32>(v3879)
  t435 = extract<31:24>(v3879)
  t436 = extract<23:16>(v3879)
  t437 = extract<15:8>(v3879)
  t438 = extract<63:56>(v3963)
  t439 = extract<55:48>(v3963)
  t440 = extract<47:40>(v3963)
  t441 = extract<39:32>(v3963)
  t442 = extract<31:24>(v3963)
  t443 = extract<23:16>(v3963)
  t444 = extract<15:8>(v3963)
  t445 = extract<63:56>(v4014)
  t446 = extract<55:48>(v4014)
  t447 = extract<47:40>(v4014)
  t448 = extract<39:32>(v4014)
  t449 = extract<31:24>(v4014)
  t450 = extract<23:16>(v4014)
  t451 = extract<15:8>(v4014)
  t452 = extract<63:56>(v4035)
  t453 = extract<55:48>(v4035)
  t454 = extract<47:40>(v4035)
  t455 = extract<39:32>(v4035)
  t456 = extract<31:24>(v4035)
  t457 = extract<23:16>(v4035)
  t458 = extract<15:8>(v4035)
  t459 = extract<63:56>(v4054)
  t460 = extract<55:48>(v4054)
  t461 = extract<47:40>(v4054)
  t462 = extract<39:32>(v4054)
  t463 = extract<31:24>(v4054)
  t464 = extract<23:16>(v4054)
  t465 = extract<15:8>(v4054)
  t466 = extract<63:56>(v4109)
  t467 = extract<55:48>(v4109)
  t468 = extract<47:40>(v4109)
  t469 = extract<39:32>(v4109)
  t470 = extract<31:24>(v4109)
  t471 = extract<23:16>(v4109)
  t472 = extract<15:8>(v4109)
  t473 = extract<63:56>(v4139)
  t474 = extract<55:48>(v4139)
  t475 = extract<47:40>(v4139)
  t476 = extract<39:32>(v4139)
  t477 = extract<31:24>(v4139)
  t478 = extract<23:16>(v4139)
  t479 = extract<15:8>(v4139)
  t480 = extract<63:56>(v4154)
  t481 = extract<55:48>(v4154)
  t482 = extract<47:40>(v4154)
  t483 = extract<39:32>(v4154)
  t484 = extract<31:24>(v4154)
  t485 = extract<23:16>(v4154)
  t486 = extract<15:8>(v4154)
  t487 = extract<63:56>(v4167)
  t488 = extract<55:48>(v4167)
  t489 = extract<47:40>(v4167)
  t490 = extract<39:32>(v4167)
  t491 = extract<31:24>(v4167)
  t492 = extract<23:16>(v4167)
  t493 = extract<15:8>(v4167)
  t494 = extract<31:0>(v4137)
  t495 = (v4424 & 0x1ffffff)
  t496 = extract<31:0>(v4491)
  t497 = -(v4473)
  t498 = (v4516 + extract<31:0>(v4540))
  t499 = (v4559 & 0x1ffffff)
  t500 = -(v4570)
  t501 = (extract<31:0>(v4491) + extract<31:0>(v4540))
  t502 = (v4679 & 0x1ffffff)
  t503 = (extract<31:0>(v4702) & extract<31:0>(v4540))
  t504 = (v4704 | extract<31:0>(v4677))
  t505 = extract<31:0>(v4648)
  t506 = (v4791 + v4712)
  t507 = extract<63:56>(v4833)
  t508 = extract<55:48>(v4833)
  t509 = extract<47:40>(v4833)
  t510 = extract<39:32>(v4833)
  t511 = extract<31:24>(v4833)
  t512 = extract<23:16>(v4833)
  t513 = extract<15:8>(v4833)
  t514 = extract<63:56>(v5174)
  t515 = extract<55:48>(v5174)
  t516 = extract<47:40>(v5174)
  t517 = extract<39:32>(v5174)
  t518 = extract<31:24>(v5174)
  t519 = extract<23:16>(v5174)
  t520 = extract<15:8>(v5174)
  t521 = extract<63:56>(v5453)
  t522 = extract<55:48>(v5453)
  t523 = extract<47:40>(v5453)
  t524 = extract<39:32>(v5453)
  t525 = extract<31:24>(v5453)
  t526 = extract<23:16>(v5453)
  t527 = extract<15:8>(v5453)
  t528 = extract<63:56>(v5474)
  t529 = extract<55:48>(v5474)
  t530 = extract<47:40>(v5474)
  t531 = extract<39:32>(v5474)
  t532 = extract<31:24>(v5474)
  t533 = extract<23:16>(v5474)
  t534 = extract<15:8>(v5474)
  t535 = extract<63:56>(v5515)
  t536 = extract<55:48>(v5515)
  t537 = extract<47:40>(v5515)
  t538 = extract<39:32>(v5515)
  t539 = extract<31:24>(v5515)
  t540 = extract<23:16>(v5515)
  t541 = extract<15:8>(v5515)
  t542 = extract<31:0>(v5578)
  t543 = (v5580 & 0x26779ec8)
  t544 = (v5583 + v5583)
  t545 = extract<31:0>((v5578 + v5576))
  t546 = (v5600 & 0x7fffffff)
  t547 = -(v5591)
  t548 = (v5613 + extract<31:0>(v5578))
  t549 = (v5622 + 0x26779ec8)
  t550 = (v5631 & 0x7fffffff)
  t551 = (extract<31:0>(v5661) & 0x3861ce6c)
  t552 = (v5605 - 0x26779ec8)
  t553 = (v5640 - v5605)
  t554 = (extract<31:0>(v5650) + extract<31:0>(v5691))
  t555 = extract<31:0>((v5711 + v5719))
  t556 = (v5721 - v5668)
  t557 = (v5726 - extract<31:0>(v5708))
  t558 = (v5721 & 0x7fffffff)
  t559 = (v5735 & 0x7fffffff)
  t560 = (v5710 & 0x7fffffff)
  t561 = (v5760 - 0x5c30e736)
  t562 = (v5768 - v5760)
  t563 = (v5668 | extract<31:0>(v5708))
  t564 = -(v5839)
  t565 = (v5847 & 0x7fffffff)
  t566 = ((((((v5814 == 1) ? 0x1 : 0x0) | (((v5685 == 1) ? 0x1 : 0x0) & ((v5799 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5780)) - ((((((~(v5702) & ~(v5706)) == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) | (((~(v5831) & ~(v5835)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5787))) + 0x1)
  t567 = zext<?>(v5910)
  t568 = extract<63:56>(v5978)
  t569 = extract<55:48>(v5978)
  t570 = extract<47:40>(v5978)
  t571 = extract<39:32>(v5978)
  t572 = extract<31:24>(v5978)
  t573 = extract<23:16>(v5978)
  t574 = extract<15:8>(v5978)
  t575 = extract<63:56>(v6057)
  t576 = extract<55:48>(v6057)
  t577 = extract<47:40>(v6057)
  t578 = extract<39:32>(v6057)
  t579 = extract<31:24>(v6057)
  t580 = extract<23:16>(v6057)
  t581 = extract<15:8>(v6057)
  t582 = extract<31:0>(v6221)
  t583 = (v6231 & 0x7fffffff)
  t584 = extract<31:0>(v6284)
  t585 = -(v6267)
  t586 = (v6309 + extract<31:0>(v6335))
  t587 = (v6354 & 0x7fffffff)
  t588 = (v6354 - v6312)
  t589 = (v6373 - extract<31:0>(v6352))
  t590 = (0x7fffffff & v6382)
  t591 = -(v6365)
  t592 = (extract<31:0>(v6284) + extract<31:0>(v6335))
  t593 = (v6446 & 0x7fffffff)
  t594 = (v6391 - v6365)
  t595 = (v6312 + extract<31:0>(v6352))
  t596 = -(v6488)
  t597 = (v6497 & 0x7fffffff)
  t598 = ((extract<7:0>(v6420) + (((((~(v6329) & ~(v6333)) == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)) | (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))) - ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6511 == 1) ? 0x1 : 0x0)) | (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6420)))
  t599 = zext<?>(v6570)
  t600 = extract<63:56>(v6777)
  t601 = extract<55:48>(v6777)
  t602 = extract<47:40>(v6777)
  t603 = extract<39:32>(v6777)
  t604 = extract<31:24>(v6777)
  t605 = extract<23:16>(v6777)
  t606 = extract<15:8>(v6777)
  t607 = extract<63:56>(v6790)
  t608 = extract<55:48>(v6790)
  t609 = extract<47:40>(v6790)
  t610 = extract<39:32>(v6790)
  t611 = extract<31:24>(v6790)
  t612 = extract<23:16>(v6790)
  t613 = extract<15:8>(v6790)
  t614 = extract<63:56>(v6209)
  t615 = extract<55:48>(v6209)
  t616 = extract<47:40>(v6209)
  t617 = extract<39:32>(v6209)
  t618 = extract<31:24>(v6209)
  t619 = extract<23:16>(v6209)
  t620 = extract<15:8>(v6209)
  t621 = extract<63:56>(v6814)
  t622 = extract<55:48>(v6814)
  t623 = extract<47:40>(v6814)
  t624 = extract<39:32>(v6814)
  t625 = extract<31:24>(v6814)
  t626 = extract<23:16>(v6814)
  t627 = extract<15:8>(v6814)
  t628 = extract<63:56>(v6603)
  t629 = extract<55:48>(v6603)
  t630 = extract<47:40>(v6603)
  t631 = extract<39:32>(v6603)
  t632 = extract<31:24>(v6603)
  t633 = extract<23:16>(v6603)
  t634 = extract<15:8>(v6603)
  t635 = extract<63:56>(v6723)
  t636 = extract<55:48>(v6723)
  t637 = extract<47:40>(v6723)
  t638 = extract<39:32>(v6723)
  t639 = extract<31:24>(v6723)
  t640 = extract<23:16>(v6723)
  t641 = extract<15:8>(v6723)
  t642 = (((v6773 == 0) ? 0x1 : 0x0) & 0xe2)
  t643 = zext<?>(v6865)
  t644 = extract<63:56>(v6889)
  t645 = extract<55:48>(v6889)
  t646 = extract<47:40>(v6889)
  t647 = extract<39:32>(v6889)
  t648 = extract<31:24>(v6889)
  t649 = extract<23:16>(v6889)
  t650 = extract<15:8>(v6889)
  t651 = extract<63:56>(v7016)
  t652 = extract<55:48>(v7016)
  t653 = extract<47:40>(v7016)
  t654 = extract<39:32>(v7016)
  t655 = extract<31:24>(v7016)
  t656 = extract<23:16>(v7016)
  t657 = extract<15:8>(v7016)
  t658 = extract<63:56>(v7225)
  t659 = extract<55:48>(v7225)
  t660 = extract<47:40>(v7225)
  t661 = extract<39:32>(v7225)
  t662 = extract<31:24>(v7225)
  t663 = extract<23:16>(v7225)
  t664 = extract<15:8>(v7225)
  t665 = extract<63:56>(v7233)
  t666 = extract<55:48>(v7233)
  t667 = extract<47:40>(v7233)
  t668 = extract<39:32>(v7233)
  t669 = extract<31:24>(v7233)
  t670 = extract<23:16>(v7233)
  t671 = extract<15:8>(v7233)
  t672 = extract<63:56>(v7265)
  t673 = extract<55:48>(v7265)
  t674 = extract<47:40>(v7265)
  t675 = extract<39:32>(v7265)
  t676 = extract<31:24>(v7265)
  t677 = extract<23:16>(v7265)
  t678 = extract<15:8>(v7265)
  t679 = extract<63:56>(v7263)
  t680 = extract<55:48>(v7263)
  t681 = extract<47:40>(v7263)
  t682 = extract<39:32>(v7263)
  t683 = extract<31:24>(v7263)
  t684 = extract<23:16>(v7263)
  t685 = extract<15:8>(v7263)
  t686 = extract<7:0>(v7411)
  t687 = (0x2 * extract<7:0>(v7411))
  t688 = (0x3 * extract<7:0>(v7411))
  t689 = (0x4 * extract<7:0>(v7411))
  t690 = (0x5 * extract<7:0>(v7411))
  t691 = (0x6 * extract<7:0>(v7411))
  t692 = (0x7 * extract<7:0>(v7411))
  t693 = (0x8 * extract<7:0>(v7411))
  t694 = (0x9 * extract<7:0>(v7411))
  t695 = (0xa * extract<7:0>(v7411))
  t696 = (0xb * extract<7:0>(v7411))
  t697 = (0xc * extract<7:0>(v7411))
  t698 = (0xd * extract<7:0>(v7411))
  t699 = (0xe * extract<7:0>(v7411))
  t700 = (0xf * extract<7:0>(v7411))
  t701 = (0x10 * extract<7:0>(v7411))
  t702 = (0x11 * extract<7:0>(v7411))
  t703 = (0x12 * extract<7:0>(v7411))
  t704 = (0x13 * extract<7:0>(v7411))
  t705 = (0x14 * extract<7:0>(v7411))
  t706 = (0x15 * extract<7:0>(v7411))
  t707 = (0x16 * extract<7:0>(v7411))
  t708 = (0x17 * extract<7:0>(v7411))
  t709 = (0x18 * extract<7:0>(v7411))
  t710 = (0x19 * extract<7:0>(v7411))
  t711 = (0x1a * extract<7:0>(v7411))
  t712 = (0x1b * extract<7:0>(v7411))
  t713 = (0x1c * extract<7:0>(v7411))
  t714 = (0x1d * extract<7:0>(v7411))
  t715 = (0x1e * extract<7:0>(v7411))
  t716 = (0x1f * extract<7:0>(v7411))
  t717 = (0x20 * extract<7:0>(v7411))
  t718 = (0x21 * extract<7:0>(v7411))
  t719 = (0x22 * extract<7:0>(v7411))
  t720 = (0x23 * extract<7:0>(v7411))
  t721 = (0x24 * extract<7:0>(v7411))
  t722 = (0x25 * extract<7:0>(v7411))
  t723 = (0x26 * extract<7:0>(v7411))
  t724 = (0x27 * extract<7:0>(v7411))
  t725 = (0x28 * extract<7:0>(v7411))
  t726 = (0x29 * extract<7:0>(v7411))
  t727 = (0x2a * extract<7:0>(v7411))
  t728 = (0x2b * extract<7:0>(v7411))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14147c328: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14189347f: mov rbp, rsp
    rbp = v2783;

    // 0x141893489: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141893498: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1418934a4: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1418934cf: mov rdi, rcx
    rdi = v2864;

    // 0x1418934e8: mov rsi, rax
    rsi = v2890;

    // 0x14189352f: add r9, rdx
    r9 = v2984;

    // 0x141893532: imul r9, rdi
    r9 = v2992;

    // 0x141893545: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141893557: mov r11, rax
    r11 = v3021;

    // 0x14189355a: xor r11, r8
    r11 = t1;

    // 0x14189355d: imul r11, r8
    r11 = t2;

    // 0x141893561: mov rcx, r11
    rcx = v3036;

    // 0x141893564: shr rcx, 0x3c
    rcx = t3;

    // 0x141893568: mov r10, r11
    r10 = v3036;

    // 0x14189356b: shr r10, 0x20
    r10 = t4;

    // 0x14189356f: shr r10, cl
    r10 = t5;

    // 0x141893572: xor r10, r11
    r10 = t6;

    // 0x14189357f: mov r14, rax
    r14 = v3021;

    // 0x141893582: xor r14, rbx
    r14 = t7;

    // 0x141893585: imul r14, rbx
    r14 = t8;

    // 0x141893589: mov rcx, r14
    rcx = v3083;

    // 0x14189358c: shr rcx, 0x3c
    rcx = t9;

    // 0x141893590: mov r11, r14
    r11 = v3083;

    // 0x141893593: shr r11, 0x20
    r11 = t10;

    // 0x141893597: shr r11, cl
    r11 = t11;

    // 0x14189359a: imul r10, r8
    r10 = t12;

    // 0x14189359e: xor r11, r14
    r11 = t13;

    // 0x1418935a1: imul r11, rbx
    r11 = t14;

    // 0x1418935a5: xor r11, r10
    r11 = t15;

    // 0x1418935b2: mov r14, rax
    r14 = v3021;

    // 0x1418935b5: xor r14, rbx
    r14 = t16;

    // 0x1418935b8: imul r14, rbx
    r14 = t17;

    // 0x1418935bc: mov rcx, r14
    rcx = v3145;

    // 0x1418935bf: shr rcx, 0x3c
    rcx = t18;

    // 0x1418935c3: mov r15, r14
    r15 = v3145;

    // 0x1418935c6: shr r15, 0x20
    r15 = t19;

    // 0x1418935ca: shr r15, cl
    r15 = t20;

    // 0x1418935d7: add r8, r11
    r8 = t21;

    // 0x1418935da: xor r15, r14
    r15 = t22;

    // 0x1418935dd: imul r15, rbx
    r15 = t23;

    // 0x1418935e1: xor r15, r10
    r15 = t24;

    // 0x1418935ee: xor r11, r15
    r11 = t25;

    // 0x1418935fb: mov r14, rax
    r14 = v3021;

    // 0x141893602: xor r14, rbx
    r14 = t26;

    // 0x141893605: imul r14, rbx
    r14 = t27;

    // 0x141893609: mov rcx, r14
    rcx = v3233;

    // 0x14189360c: shr rcx, 0x3c
    rcx = t28;

    // 0x141893610: mov r15, r14
    r15 = v3233;

    // 0x141893613: shr r15, 0x20
    r15 = t29;

    // 0x141893617: shr r15, cl
    r15 = t30;

    // 0x14189361a: xor r15, r14
    r15 = t31;

    // 0x14189361d: imul r15, rbx
    r15 = t32;

    // 0x141893621: xor r15, r10
    r15 = t33;

    // 0x14189362e: xor rcx, r15
    rcx = t34;

    // 0x141893633: or rcx, r11
    rcx = t35;

    // 0x141893636: sete bl
    rbx = t36;

    // 0x141893643: mov r14, rax
    r14 = v3021;

    // 0x141893646: xor r14, r11
    r14 = t37;

    // 0x141893649: imul r14, r11
    r14 = t38;

    // 0x14189364d: mov rcx, r14
    rcx = v3316;

    // 0x141893650: shr rcx, 0x3c
    rcx = t39;

    // 0x141893654: mov r15, r14
    r15 = v3316;

    // 0x141893657: shr r15, 0x20
    r15 = t40;

    // 0x14189365b: shr r15, cl
    r15 = t41;

    // 0x14189365e: xor r15, r14
    r15 = t42;

    // 0x141893661: imul r15, r11
    r15 = t43;

    // 0x141893665: xor r15, r10
    r15 = t44;

    // 0x14189367a: sete sil
    rsi = t45;

    // 0x14189367e: and esi, ebx
    rsi = t46;

    // 0x141893687: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141893699: mov rbx, rdi
    rbx = v3396;

    // 0x14189369c: xor rbx, r11
    rbx = t47;

    // 0x14189369f: imul rbx, r11
    rbx = t48;

    // 0x1418936a3: mov rcx, rbx
    rcx = v3409;

    // 0x1418936a6: shr rcx, 0x3c
    rcx = t49;

    // 0x1418936aa: mov r10, rbx
    r10 = v3409;

    // 0x1418936ad: shr r10, 0x20
    r10 = t50;

    // 0x1418936b1: shr r10, cl
    r10 = t51;

    // 0x1418936be: mov r15, rdi
    r15 = v3396;

    // 0x1418936c1: xor r15, r14
    r15 = t52;

    // 0x1418936c4: imul r15, r14
    r15 = t53;

    // 0x1418936c8: mov rcx, r15
    rcx = v3449;

    // 0x1418936cb: shr rcx, 0x3c
    rcx = t54;

    // 0x1418936d3: mov r12, r15
    r12 = v3449;

    // 0x1418936d6: shr r12, 0x20
    r12 = t55;

    // 0x1418936da: shr r12, cl
    r12 = t56;

    // 0x1418936dd: xor r10, rbx
    r10 = t57;

    // 0x1418936e0: imul r10, r11
    r10 = t58;

    // 0x1418936e4: xor r12, r15
    r12 = t59;

    // 0x1418936e7: imul r12, r14
    r12 = t60;

    // 0x1418936eb: xor r12, r10
    r12 = t61;

    // 0x1418936f8: xor rcx, r12
    rcx = t62;

    // 0x1418936fb: mov r15, rcx
    r15 = v3520;

    // 0x14189370f: mov rbx, rdi
    rbx = v3396;

    // 0x141893712: xor rbx, r11
    rbx = t63;

    // 0x141893715: imul rbx, r11
    rbx = t64;

    // 0x141893719: mov rcx, rbx
    rcx = v3551;

    // 0x14189371c: shr rcx, 0x3c
    rcx = t65;

    // 0x141893720: mov r14, rbx
    r14 = v3551;

    // 0x141893723: shr r14, 0x20
    r14 = t66;

    // 0x141893727: shr r14, cl
    r14 = t67;

    // 0x14189372a: xor r14, rbx
    r14 = t68;

    // 0x14189372d: imul r14, r11
    r14 = t69;

    // 0x141893731: xor r14, r10
    r14 = t70;

    // 0x14189373e: xor rcx, r14
    rcx = t71;

    // 0x141893741: mov r12, rcx
    r12 = v3600;

    // 0x141893755: mov rbx, rdi
    rbx = v3396;

    // 0x14189375f: xor rbx, r11
    rbx = t72;

    // 0x141893762: imul rbx, r11
    rbx = t73;

    // 0x141893766: mov rcx, rbx
    rcx = v3642;

    // 0x141893769: shr rcx, 0x3c
    rcx = t74;

    // 0x14189376d: mov r14, rbx
    r14 = v3642;

    // 0x141893770: shr r14, 0x20
    r14 = t75;

    // 0x141893774: shr r14, cl
    r14 = t76;

    // 0x141893777: xor r14, rbx
    r14 = t77;

    // 0x14189377a: imul r14, r11
    r14 = t78;

    // 0x14189377e: xor r14, r10
    r14 = t79;

    // 0x14189378b: xor rax, r14
    rax = t80;

    // 0x141893795: imul r8, rsi
    r8 = t81;

    // 0x1418937af: sub r11, r8
    r11 = t82;

    // 0x1418937b2: imul r11, rcx
    r11 = v3735;

    // 0x1418937b6: mov rcx, r12
    rcx = v3607;

    // 0x1418937b9: or rcx, r15
    rcx = t83;

    // 0x1418937be: or rcx, rax
    rcx = t84;

    // 0x1418937c1: sete sil
    rsi = t85;

    // 0x1418937cf: xor rdi, rbx
    rdi = t86;

    // 0x1418937d2: imul rdi, rbx
    rdi = t87;

    // 0x1418937d6: mov rcx, rdi
    rcx = v3781;

    // 0x1418937d9: shr rcx, 0x3c
    rcx = t88;

    // 0x1418937dd: mov r15, rdi
    r15 = v3781;

    // 0x1418937e0: shr r15, 0x20
    r15 = t89;

    // 0x1418937e4: shr r15, cl
    r15 = t90;

    // 0x1418937e7: xor r15, rdi
    r15 = t91;

    // 0x1418937ea: imul r15, rbx
    r15 = t92;

    // 0x1418937ee: xor r15, r10
    r15 = t93;

    // 0x1418937f1: add r11, r8
    r11 = t94;

    // 0x1418937f4: sub r15, r11
    r15 = t95;

    // 0x141893801: add rax, r15
    rax = t96;

    // 0x141893804: and esi, edx
    rsi = t97;

    // 0x141893806: mov r14, rdx
    r14 = v3023;

    // 0x14189380d: imul rax, rsi
    rax = t98;

    // 0x141893811: add rax, r11
    rax = t99;

    // 0x141893814: mov rdx, rax
    rdx = v3879;

    // 0x141893828: mov rax, qword ptr [rbp - 0x10]
    rax = v2912;

    // 0x141893852: add rcx, r10
    rcx = v3939;

    // 0x141893855: mov r10, qword ptr [rbp - 0x80]
    r10 = v2673;

    // 0x141893859: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x14189385c: add rax, rdx
    rax = t100;

    // 0x141893884: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x141893888: add rdx, rax
    rdx = t101;

    // 0x141893892: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2049;

    // 0x141893899: add rdx, rax
    rdx = t102;

    // 0x1418938a3: add rax, qword ptr [r10 + 0x88]
    rax = t103;

    // 0x1418938b1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2864;

    // 0x1418938b5: imul rcx, rdi
    rcx = v3951;

    // 0x1418938d7: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x1418938ea: mov rsi, qword ptr [r10 + 0xa8]
    rsi = v2315;

    // 0x1418938f1: mov r8, qword ptr [r10 + 0xf8]
    r8 = v2053;

    // 0x1418938f8: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x141893906: mov rbx, qword ptr [r10 + 0x120]
    rbx = v2057;

    // 0x14189390d: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x14189391b: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x141893929: mov rax, qword ptr [r10 + 0x198]
    rax = v2729;

    // 0x141893968: imul rcx, r14
    rcx = v4243;

    // 0x141893992: imul rdx, rdi
    rdx = v4282;

    // 0x1418939a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x1418939a7: mov rcx, rsi
    rcx = v4320;

    // 0x1418939ad: and rax, rbx
    rax = t104;

    // 0x1418939b0: mov rdx, rsi
    rdx = v4320;

    // 0x1418939bb: shr rbx, 0x2a
    rbx = t105;

    // 0x1418939c3: add rbx, rdx
    rbx = v4347;

    // 0x1418939c9: mov r9, rbx
    r9 = v4362;

    // 0x1418939d4: add rbx, rax
    rbx = v4370;

    // 0x1418939e1: lea ecx, [rbx + r8]
    rcx = t106;

    // 0x1418939e5: mov r13d, ecx
    r13 = t106;

    // 0x1418939e8: sub ecx, eax
    rcx = t106;

    // 0x1418939ea: mov rax, r8
    rax = v4137;

    // 0x1418939ed: shr rax, 0x18
    rax = t107;

    // 0x1418939f1: mov rdx, rbx
    rdx = v4391;

    // 0x141893a06: and r13d, r14d
    r13 = t108;

    // 0x141893a09: and ecx, r14d
    rcx = t109;

    // 0x141893a0c: mov rsi, r8
    rsi = v4137;

    // 0x141893a0f: shr rsi, 0x19
    rsi = t110;

    // 0x141893a13: mov rax, rbx
    rax = v4391;

    // 0x141893a20: add eax, esi
    rax = t111;

    // 0x141893a27: seta dil
    rdi = t112;

    // 0x141893a35: add eax, edi
    rax = t113;

    // 0x141893a37: mov r13d, eax
    r13 = t113;

    // 0x141893a3a: and r13d, r14d
    r13 = t114;

    // 0x141893a3d: sub eax, edx
    rax = t113;

    // 0x141893a3f: sub eax, r10d
    rax = t113;

    // 0x141893a42: mov r11d, eax
    r11 = t113;

    // 0x141893a45: and r11d, r14d
    r11 = t115;

    // 0x141893a48: shl rax, 0x19
    rax = t116;

    // 0x141893a4c: or rax, rcx
    rax = t117;

    // 0x141893a53: mov rcx, rbx
    rcx = v4391;

    // 0x141893a60: shr r8, 0x32
    r8 = t118;

    // 0x141893a6e: seta r14b
    r14 = t119;

    // 0x141893a72: add esi, edi
    rsi = t120;

    // 0x141893a7d: sete r9b
    r9 = t121;

    // 0x141893a81: and r9d, edi
    r9 = t122;

    // 0x141893a84: or r9d, r14d
    r9 = t123;

    // 0x141893aa8: add r8d, ecx
    r8 = t124;

    // 0x141893aab: add r8d, r9d
    r8 = t125;

    // 0x141893aae: sub r8d, edi
    r8 = t125;

    // 0x141893abb: and rcx, rax
    rcx = t126;

    // 0x141893abe: shl r8, 0x32
    r8 = t127;

    // 0x141893ac2: or rcx, r8
    rcx = t128;

    // 0x141893ac5: mov rdi, rcx
    rdi = v4833;

    // 0x141893ad6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2831;

    // 0x141893afa: mov r15, qword ptr [rbp - 0x28]
    r15 = v2890;

    // 0x141893b09: add rax, rdx
    rax = v4897;

    // 0x141893b0c: sub rax, rdi
    rax = t129;

    // 0x141893b19: add rdi, rax
    rdi = t130;

    // 0x141893b1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2864;

    // 0x141893b2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3879;

    // 0x141893b33: sub rax, rdx
    rax = t131;

    // 0x141893b3d: imul rax, rcx
    rax = v4946;

    // 0x141893b41: lea rcx, [rdx + rax]
    rcx = t132;

    // 0x141893b4f: sub rdx, rcx
    rdx = t133;

    // 0x141893b5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v4195;

    // 0x141893b60: mov rsi, r14
    rsi = v4985;

    // 0x141893b63: xor rsi, r9
    rsi = v4983;

    // 0x141893b6a: mov rcx, rsi
    rcx = v4996;

    // 0x141893b71: mov r8, rsi
    r8 = v4996;

    // 0x141893b88: mov r11, r14
    r11 = v4985;

    // 0x141893b8b: xor r11, r10
    r11 = v5032;

    // 0x141893b92: mov rcx, r11
    rcx = v5043;

    // 0x141893b99: mov rsi, r11
    rsi = v5043;

    // 0x141893bbb: mov r10, r14
    r10 = v4985;

    // 0x141893bbe: xor r10, r9
    r10 = v5094;

    // 0x141893bc5: mov rcx, r10
    rcx = v5105;

    // 0x141893bcc: mov r11, r10
    r11 = v5105;

    // 0x141893bfa: imul rdi, r13
    rdi = v4923;

    // 0x141893bfe: add rdi, qword ptr [rbp - 0x68]
    rdi = t134;

    // 0x141893c24: mov r9, r14
    r9 = v4985;

    // 0x141893c27: xor r9, r8
    r9 = v5217;

    // 0x141893c2e: mov rcx, r9
    rcx = v5228;

    // 0x141893c35: mov r10, r9
    r10 = v5228;

    // 0x141893c75: mov r10, rdi
    r10 = v5311;

    // 0x141893c86: mov r8, r14
    r8 = v4985;

    // 0x141893c89: xor r8, rdi
    r8 = v5331;

    // 0x141893c90: mov rcx, r8
    rcx = v5342;

    // 0x141893c97: mov r9, r8
    r9 = v5342;

    // 0x141893cab: sub r9, qword ptr [rbp - 0x58]
    r9 = t135;

    // 0x141893caf: sub r9, rax
    r9 = t136;

    // 0x141893cb2: sub r9, rdx
    r9 = v5397;

    // 0x141893cbf: add rcx, r9
    rcx = t137;

    // 0x141893cc2: add rax, qword ptr [rbp - 0xa0]
    rax = t138;

    // 0x141893cc9: add rax, rdx
    rax = v5423;

    // 0x141893cd6: add rdx, rax
    rdx = t139;

    // 0x141893cdd: add rdx, rcx
    rdx = v5441;

    // 0x141893ce4: mov r11, qword ptr [rbp - 0x38]
    r11 = v3855;

    // 0x141893ce8: or r11, qword ptr [rbp - 0xa8]
    r11 = t140;

    // 0x141893cf3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4109;

    // 0x141893cf7: mov rax, qword ptr [rbp - 0x98]
    rax = v4122;

    // 0x141893cfe: sub rdx, rax
    rdx = t141;

    // 0x141893d01: or r11, qword ptr [rbp - 0x88]
    r11 = t142;

    // 0x141893d08: imul rdx, r11
    rdx = t143;

    // 0x141893d0c: add rdx, rax
    rdx = t144;

    // 0x141893d13: mov rax, qword ptr [rbp - 0x30]
    rax = v2831;

    // 0x141893d1f: mov r8, r14
    r8 = v4985;

    // 0x141893d25: sub r8, rdx
    r8 = t145;

    // 0x141893d28: mov r15, r8
    r15 = v5562;

    // 0x141893d2b: imul r15, qword ptr [rbp - 0x20]
    r15 = v5570;

    // 0x141893d35: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3021;

    // 0x141893d39: mov eax, esi
    rax = t146;

    // 0x141893d3b: and eax, ecx
    rax = t147;

    // 0x141893d3d: add eax, eax
    rax = t148;

    // 0x141893d3f: lea r14d, [rsi + rcx]
    r14 = t149;

    // 0x141893d48: and r14d, edi
    r14 = t150;

    // 0x141893d4b: neg eax
    rax = t151;

    // 0x141893d4d: add eax, esi
    rax = t152;

    // 0x141893d4f: add eax, 0x26779ec8
    rax = t153;

    // 0x141893d54: and eax, edi
    rax = t154;

    // 0x141893d56: mov r9, rsi
    r9 = v5578;

    // 0x141893d59: shr r9, 0x1f
    r9 = t155;

    // 0x141893d5d: mov r10, rsi
    r10 = v5578;

    // 0x141893d60: mov r13, rsi
    r13 = v5578;

    // 0x141893d63: shr r10, 0x1e
    r10 = t156;

    // 0x141893d67: and r10d, 0x3861ce6c
    r10 = t157;

    // 0x141893d73: setb bl
    rbx = t158;

    // 0x141893d7b: seta sil
    rsi = t159;

    // 0x141893d7f: add r9d, ebx
    r9 = t160;

    // 0x141893d87: lea r14d, [r9 + rcx]
    r14 = t161;

    // 0x141893d8b: mov ecx, r14d
    rcx = t161;

    // 0x141893d8e: sub r14d, r10d
    r14 = t162;

    // 0x141893d91: sub r14d, esi
    r14 = t163;

    // 0x141893d94: mov r12d, r14d
    r12 = t163;

    // 0x141893d97: shl r14, 0x1f
    r14 = t164;

    // 0x141893d9b: or rax, r14
    rax = t165;

    // 0x141893d9e: and ecx, edi
    rcx = t166;

    // 0x141893da0: and r12d, edi
    r12 = t167;

    // 0x141893da3: mov r14, r13
    r14 = v5659;

    // 0x141893da6: mov rdx, r13
    rdx = v5659;

    // 0x141893da9: shr rdx, 0x3e
    rdx = t168;

    // 0x141893dad: shr r13, 0x3d
    r13 = t169;

    // 0x141893db8: sete r9b
    r9 = t170;

    // 0x141893dbc: and bl, r9b
    rbx = t171;

    // 0x141893dc8: setb r9b
    r9 = t172;

    // 0x141893dcc: or r9b, bl
    r9 = t173;

    // 0x141893dd2: seta cl
    rcx = t174;

    // 0x141893dd5: or r10d, esi
    r10 = t175;

    // 0x141893dd8: neg r10d
    r10 = t176;

    // 0x141893de2: sete bl
    rbx = t177;

    // 0x141893de5: and sil, bl
    rsi = t178;

    // 0x141893de8: or sil, cl
    rsi = t179;

    // 0x141893deb: add sil, r13b
    rsi = t180;

    // 0x141893dee: add r9b, dl
    r9 = t181;

    // 0x141893df1: sub r9b, sil
    r9 = t182;

    // 0x141893df4: inc r9b
    r9 = t183;

    // 0x141893df7: movzx ecx, r9b
    rcx = t184;

    // 0x141893dfb: shl rcx, 0x3e
    rcx = t185;

    // 0x141893e09: and rax, rsi
    rax = t186;

    // 0x141893e0c: or rax, rcx
    rax = t187;

    // 0x141893e0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2890;

    // 0x141893e1c: mov rcx, rbx
    rcx = v5953;

    // 0x141893e1f: mov r10, qword ptr [rbp - 0x48]
    r10 = v5311;

    // 0x141893e23: or rcx, r10
    rcx = v5955;

    // 0x141893e26: sub r14, rax
    r14 = t188;

    // 0x141893e29: imul r14, rcx
    r14 = v5966;

    // 0x141893e2d: add r14, rax
    r14 = t189;

    // 0x141893e34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5515;

    // 0x141893e38: sub rax, rcx
    rax = t190;

    // 0x141893e3b: add rcx, r15
    rcx = t191;

    // 0x141893e3e: sub rax, r15
    rax = t192;

    // 0x141893e41: sub r8, r15
    r8 = t193;

    // 0x141893e44: mov r9, qword ptr [rbp - 0x60]
    r9 = v5191;

    // 0x141893e4c: add rcx, rax
    rcx = v6007;

    // 0x141893e4f: sub r8, rax
    r8 = v6023;

    // 0x141893e56: add r8, rcx
    r8 = v6037;

    // 0x141893e5d: mov r8, r11
    r8 = v5504;

    // 0x141893e60: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4014;

    // 0x141893e67: imul r8, rdx
    r8 = t194;

    // 0x141893e6b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3984;

    // 0x141893e6f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4154;

    // 0x141893e76: sub rsi, rcx
    rsi = t195;

    // 0x141893e79: sub rsi, r8
    rsi = t196;

    // 0x141893e86: add rsi, rax
    rsi = t197;

    // 0x141893e89: mov rax, rsi
    rax = v6106;

    // 0x141893e8c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4954;

    // 0x141893e90: imul rax, r14
    rax = v6114;

    // 0x141893e94: sub rdx, r8
    rdx = t198;

    // 0x141893e97: sub rdx, rax
    rdx = t199;

    // 0x141893e9a: sub rsi, rax
    rsi = t200;

    // 0x141893eae: add r8, r15
    r8 = t201;

    // 0x141893eb1: add r8, rax
    r8 = t202;

    // 0x141893eb8: sub rsi, rdx
    rsi = v6138;

    // 0x141893ebb: add r8, rdx
    r8 = v6175;

    // 0x141893ec2: mov r15, r10
    r15 = v5957;

    // 0x141893ec5: add r8, rsi
    r8 = v6195;

    // 0x141893ec8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4195;

    // 0x141893ece: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4167;

    // 0x141893ed5: or eax, esi
    rax = t203;

    // 0x141893ed7: lea r9d, [rdx + rsi]
    r9 = t204;

    // 0x141893edb: mov ecx, r9d
    rcx = t204;

    // 0x141893eed: and ecx, edi
    rcx = t205;

    // 0x141893ef2: mov r12, rsi
    r12 = v6221;

    // 0x141893ef5: shr r12, 0x1f
    r12 = t206;

    // 0x141893ef9: mov r10, rdx
    r10 = v6217;

    // 0x141893f06: lea r13d, [r10 + r12]
    r13 = t207;

    // 0x141893f0a: or r10d, r12d
    r10 = t208;

    // 0x141893f12: seta al
    rax = t209;

    // 0x141893f1b: seta r15b
    r15 = t210;

    // 0x141893f1f: add r13d, eax
    r13 = t211;

    // 0x141893f22: mov ecx, r13d
    rcx = t211;

    // 0x141893f25: and ecx, edi
    rcx = t212;

    // 0x141893f27: sub r13d, r10d
    r13 = t213;

    // 0x141893f2a: sub r13d, r15d
    r13 = t214;

    // 0x141893f2d: and edi, r13d
    rdi = t215;

    // 0x141893f30: shl r13, 0x1f
    r13 = t216;

    // 0x141893f34: or r9, r13
    r9 = v6399;

    // 0x141893f3b: shr rsi, 0x3e
    rsi = t217;

    // 0x141893f42: or r13b, sil
    r13 = t218;

    // 0x141893f48: seta r14b
    r14 = t219;

    // 0x141893f4c: add r12d, eax
    r12 = t220;

    // 0x141893f56: sete r12b
    r12 = t221;

    // 0x141893f5a: and al, r12b
    rax = t222;

    // 0x141893f5d: or al, r14b
    rax = t223;

    // 0x141893f62: seta cl
    rcx = t224;

    // 0x141893f65: add r10d, r15d
    r10 = t225;

    // 0x141893f68: neg r10d
    r10 = t226;

    // 0x141893f72: sete dil
    rdi = t227;

    // 0x141893f76: add dl, sil
    rdx = t218;

    // 0x141893f79: add dl, al
    rdx = t228;

    // 0x141893f7b: and r15b, dil
    r15 = t229;

    // 0x141893f7e: or r15b, cl
    r15 = t230;

    // 0x141893f81: add r15b, r13b
    r15 = t231;

    // 0x141893f84: sub dl, r15b
    rdx = t232;

    // 0x141893f91: and r9, rax
    r9 = t233;

    // 0x141893f94: movzx eax, dl
    rax = t234;

    // 0x141893f97: shl rax, 0x3e
    rax = t235;

    // 0x141893f9b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3396;

    // 0x141893fa2: sub r9, rcx
    r9 = t236;

    // 0x141893fa5: add r9, rax
    r9 = t237;

    // 0x141893fa8: imul r9, rbx
    r9 = v6591;

    // 0x141893fac: add r9, rcx
    r9 = t238;

    // 0x141893faf: mov rax, r11
    rax = v5504;

    // 0x141893fb2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4954;

    // 0x141893fb6: or rax, rbx
    rax = t239;

    // 0x141893fb9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x141893fbd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4833;

    // 0x141893fc1: sub rsi, rdi
    rsi = t240;

    // 0x141893fc4: imul rax, rsi
    rax = t241;

    // 0x141893fd2: mov r10, qword ptr [rbp - 0x30]
    r10 = v2831;

    // 0x141893fd9: sub rcx, rdi
    rcx = t242;

    // 0x141893fdc: sub rcx, rax
    rcx = t243;

    // 0x141893fe9: add rdx, rcx
    rdx = t244;

    // 0x141893fec: lea rcx, [rax + rdi]
    rcx = t245;

    // 0x141893ff0: sub rsi, rax
    rsi = t246;

    // 0x141893ff3: mov r13, qword ptr [rbp - 0x60]
    r13 = v5191;

    // 0x141893ffb: add rcx, rdx
    rcx = v6675;

    // 0x141893ffe: mov rax, rsi
    rax = v6677;

    // 0x141894001: sub rax, rdx
    rax = v6699;

    // 0x141894004: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5311;

    // 0x14189400c: add rax, rcx
    rax = v6691;

    // 0x14189400f: mov rdx, rax
    rdx = v6715;

    // 0x141894012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3691;

    // 0x141894019: or rsi, qword ptr [rbp - 0x100]
    rsi = t247;

    // 0x141894025: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4139;

    // 0x14189402c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4180;

    // 0x141894033: sub r10, r14
    r10 = t248;

    // 0x141894036: mov rcx, rbx
    rcx = v6613;

    // 0x141894039: or rcx, r13
    rcx = v6750;

    // 0x141894043: or rsi, qword ptr [rbp - 0x108]
    rsi = t249;

    // 0x14189404a: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14189404e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5453;

    // 0x141894056: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6057;

    // 0x141894064: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5978;

    // 0x14189407d: setne dl
    rdx = t250;

    // 0x141894080: or dl, r15b
    rdx = t250;

    // 0x141894083: and dl, al
    rdx = t251;

    // 0x141894085: movzx eax, dl
    rax = t252;

    // 0x141894088: or rax, rcx
    rax = t253;

    // 0x14189408b: or rax, rdi
    rax = v6869;

    // 0x14189408e: mov r9, rdi
    r9 = v6709;

    // 0x141894091: imul rax, r10
    rax = t254;

    // 0x141894095: add rax, r14
    rax = t255;

    // 0x1418940a0: imul r11, qword ptr [rbp - 0xe8]
    r11 = t256;

    // 0x1418940a8: mov rax, qword ptr [rbp - 0x70]
    rax = v3984;

    // 0x1418940ac: add rax, r11
    rax = t257;

    // 0x1418940af: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4208;

    // 0x1418940b6: sub rdx, rax
    rdx = t258;

    // 0x1418940c3: add rdx, rax
    rdx = t259;

    // 0x1418940c6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4054;

    // 0x1418940cd: sub rcx, r11
    rcx = t260;

    // 0x1418940d0: add r11, qword ptr [rbp - 0x28]
    r11 = t261;

    // 0x1418940d4: mov rax, rdx
    rax = v6934;

    // 0x1418940d7: imul rax, rbx
    rax = v6960;

    // 0x1418940db: sub rcx, rax
    rcx = t262;

    // 0x1418940de: sub rdx, rax
    rdx = t263;

    // 0x1418940e1: add r11, rax
    r11 = t264;

    // 0x1418940e4: mov rax, rcx
    rax = v6966;

    // 0x1418940eb: sub rdx, rax
    rdx = v6974;

    // 0x1418940ee: add r11, rax
    r11 = v6982;

    // 0x1418940f5: add r11, rdx
    r11 = v7004;

    // 0x14189410a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3378;

    // 0x141894111: imul rax, rcx
    rax = t265;

    // 0x14189411f: imul rdx, rcx
    rdx = t266;

    // 0x14189412d: add rcx, rdx
    rcx = t267;

    // 0x141894130: imul rcx, qword ptr [rbp - 0x38]
    rcx = t268;

    // 0x141894135: sub rdx, rcx
    rdx = t269;

    // 0x141894142: add rsi, rdx
    rsi = t270;

    // 0x141894145: imul rsi, rbx
    rsi = v7073;

    // 0x141894149: sub rdx, rsi
    rdx = t271;

    // 0x141894156: add rdi, rdx
    rdi = t272;

    // 0x14189415d: sub rdx, rdi
    rdx = v7085;

    // 0x14189416a: add r8, rdx
    r8 = t273;

    // 0x141894171: add rax, qword ptr [rbp - 0x90]
    rax = t274;

    // 0x141894178: add rax, rcx
    rax = t275;

    // 0x14189417b: add rax, rsi
    rax = t276;

    // 0x14189417e: add rax, rdi
    rax = v7145;

    // 0x141894181: add rax, r8
    rax = v7153;

    // 0x14189418e: add rcx, rax
    rcx = t277;

    // 0x141894191: add rcx, qword ptr [rbp - 0x18]
    rcx = t278;

    // 0x14189419c: pop rbp
    rbp = v2057;

    // 0x1403a51f9: mov rsp, r12
    rsp = v6775;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6790;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6209;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6814;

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
    r9 = v6603;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6889;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7016;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7219;

    // 0x14014ff7b: mov rax, rcx
    rax = v7213;

    // 0x14014ff88: mov r10, rsi
    r10 = v7347;

    // 0x14014ff8b: imul r10, r8
    r10 = t279;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7355;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t280;

    // 0x14014ff96: mov rcx, r10
    rcx = v7355;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t281;

    // 0x14014ff9d: shr rbx, cl
    rbx = t282;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7269;

    // 0x14014ffa3: xor rbx, r10
    rbx = t283;

    // 0x14014ffa6: imul rbx, r8
    rbx = t284;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t285;

    // 0x14014ffad: shl rax, 0x30
    rax = t286;

    // 0x14014ffb1: or rax, r9
    rax = t287;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t288;

    // 0x14014ffc9: neg rcx
    rcx = t289;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t290;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t291;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t292;

    // 0x14014fff8: imul rdx, rbx
    rdx = t293;

    // 0x140150003: sub r9, rdx
    r9 = t294;

    // 0x140150006: mov rdx, rax
    rdx = v7411;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x140486842: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14147c339: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14147c347: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14147c35c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14189347e: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141893491: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1418934a0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1418934b6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x325d87c4a2ef317;

    // 0x1418934b9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418934c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x325d87c4a2ef318;

    // 0x1418934d2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x1418934eb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x1418934f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2912;

    // 0x14189351b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2955;

    // 0x141893542: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3c486645488df6d4;

    // 0x1418935fe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = v3021;

    // 0x141893672: cmp r15, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x14189367e: and esi, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x141893680: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t388;
    *(uint8_t*)0x7fff001fedae = t389;
    *(uint8_t*)0x7fff001fedad = t390;
    *(uint8_t*)0x7fff001fedac = t391;
    *(uint8_t*)0x7fff001fedab = t392;
    *(uint8_t*)0x7fff001fedaa = t393;
    *(uint8_t*)0x7fff001feda9 = t394;
    *(uint64_t*)0x7fff001feda8 = v3378;

    // 0x1418936cf: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1418936fe: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t395;
    *(uint8_t*)0x7fff001fed2e = t396;
    *(uint8_t*)0x7fff001fed2d = t397;
    *(uint8_t*)0x7fff001fed2c = t398;
    *(uint8_t*)0x7fff001fed2b = t399;
    *(uint8_t*)0x7fff001fed2a = t400;
    *(uint8_t*)0x7fff001fed29 = t401;
    *(uint64_t*)0x7fff001fed28 = v3520;

    // 0x141893744: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t402;
    *(uint8_t*)0x7fff001fed36 = t403;
    *(uint8_t*)0x7fff001fed35 = t404;
    *(uint8_t*)0x7fff001fed34 = t405;
    *(uint8_t*)0x7fff001fed33 = t406;
    *(uint8_t*)0x7fff001fed32 = t407;
    *(uint8_t*)0x7fff001fed31 = t408;
    *(uint64_t*)0x7fff001fed30 = v3600;

    // 0x141893758: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t409;
    *(uint8_t*)0x7fff001fed56 = t410;
    *(uint8_t*)0x7fff001fed55 = t411;
    *(uint8_t*)0x7fff001fed54 = t412;
    *(uint8_t*)0x7fff001fed53 = t413;
    *(uint8_t*)0x7fff001fed52 = t414;
    *(uint8_t*)0x7fff001fed51 = t415;
    *(uint64_t*)0x7fff001fed50 = v3396;

    // 0x14189378e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t416;
    *(uint8_t*)0x7fff001fed3e = t417;
    *(uint8_t*)0x7fff001fed3d = t418;
    *(uint8_t*)0x7fff001fed3c = t419;
    *(uint8_t*)0x7fff001fed3b = t420;
    *(uint8_t*)0x7fff001fed3a = t421;
    *(uint8_t*)0x7fff001fed39 = t422;
    *(uint64_t*)0x7fff001fed38 = v3691;

    // 0x14189379e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3715;

    // 0x141893804: and esi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141893809: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t424;
    *(uint8_t*)0x7fff001fedfe = t425;
    *(uint8_t*)0x7fff001fedfd = t426;
    *(uint8_t*)0x7fff001fedfc = t427;
    *(uint8_t*)0x7fff001fedfb = t428;
    *(uint8_t*)0x7fff001fedfa = t429;
    *(uint8_t*)0x7fff001fedf9 = t430;
    *(uint64_t*)0x7fff001fedf8 = v3855;

    // 0x141893817: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3879;

    // 0x14189385f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t438;
    *(uint8_t*)0x7fff001fed96 = t439;
    *(uint8_t*)0x7fff001fed95 = t440;
    *(uint8_t*)0x7fff001fed94 = t441;
    *(uint8_t*)0x7fff001fed93 = t442;
    *(uint8_t*)0x7fff001fed92 = t443;
    *(uint8_t*)0x7fff001fed91 = t444;
    *(uint64_t*)0x7fff001fed90 = v3963;

    // 0x141893873: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x90;
    *(uint8_t*)0x7fff001fedc6 = 0xea;
    *(uint8_t*)0x7fff001fedc5 = 0x49;
    *(uint8_t*)0x7fff001fedc4 = 0xe7;
    *(uint8_t*)0x7fff001fedc3 = 0xe6;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x84;
    *(uint64_t*)0x7fff001fedc0 = v3984;

    // 0x14189388b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t445;
    *(uint8_t*)0x7fff001fed7e = t446;
    *(uint8_t*)0x7fff001fed7d = t447;
    *(uint8_t*)0x7fff001fed7c = t448;
    *(uint8_t*)0x7fff001fed7b = t449;
    *(uint8_t*)0x7fff001fed7a = t450;
    *(uint8_t*)0x7fff001fed79 = t451;
    *(uint64_t*)0x7fff001fed78 = v4014;

    // 0x14189389c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t452;
    *(uint8_t*)0x7fff001fed4e = t453;
    *(uint8_t*)0x7fff001fed4d = t454;
    *(uint8_t*)0x7fff001fed4c = t455;
    *(uint8_t*)0x7fff001fed4b = t456;
    *(uint8_t*)0x7fff001fed4a = t457;
    *(uint8_t*)0x7fff001fed49 = t458;
    *(uint64_t*)0x7fff001fed48 = v4035;

    // 0x1418938aa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t459;
    *(uint8_t*)0x7fff001fed46 = t460;
    *(uint8_t*)0x7fff001fed45 = t461;
    *(uint8_t*)0x7fff001fed44 = t462;
    *(uint8_t*)0x7fff001fed43 = t463;
    *(uint8_t*)0x7fff001fed42 = t464;
    *(uint8_t*)0x7fff001fed41 = t465;
    *(uint64_t*)0x7fff001fed40 = v4054;

    // 0x1418938d0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x3c486645488df6d3;

    // 0x1418938d3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xf5;
    *(uint8_t*)0x7fff001fee06 = 0x14;
    *(uint8_t*)0x7fff001fee05 = 0x8b;
    *(uint8_t*)0x7fff001fee04 = 0x95;
    *(uint8_t*)0x7fff001fee03 = 0x74;
    *(uint8_t*)0x7fff001fee02 = 0x37;
    *(uint8_t*)0x7fff001fee01 = 0xd;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1418938db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v4109;

    // 0x1418938e3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v4122;

    // 0x1418938ff: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t473;
    *(uint8_t*)0x7fff001fed66 = t474;
    *(uint8_t*)0x7fff001fed65 = t475;
    *(uint8_t*)0x7fff001fed64 = t476;
    *(uint8_t*)0x7fff001fed63 = t477;
    *(uint8_t*)0x7fff001fed62 = t478;
    *(uint8_t*)0x7fff001fed61 = t479;
    *(uint64_t*)0x7fff001fed60 = v4139;

    // 0x141893914: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v4154;

    // 0x141893922: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t487;
    *(uint8_t*)0x7fff001fed76 = t488;
    *(uint8_t*)0x7fff001fed75 = t489;
    *(uint8_t*)0x7fff001fed74 = t490;
    *(uint8_t*)0x7fff001fed73 = t491;
    *(uint8_t*)0x7fff001fed72 = t492;
    *(uint8_t*)0x7fff001fed71 = t493;
    *(uint64_t*)0x7fff001fed70 = v4167;

    // 0x141893930: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x47;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0xab;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0xa9;
    *(uint8_t*)0x7fff001fed6a = 0x4b;
    *(uint8_t*)0x7fff001fed69 = 0x2e;
    *(uint64_t*)0x7fff001fed68 = v4180;

    // 0x141893942: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4195;

    // 0x14189394a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4208;

    // 0x141893951: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1418939e1: lea ecx, [rbx + r8]
    *(bytes<0>*)<sym> = t494;

    // 0x141893a06: and r13d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x141893a09: and ecx, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x141893a20: add eax, esi
    *(bytes<0>*)<sym> = t496;

    // 0x141893a24: cmp r10d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x141893a2e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a35: add eax, edi
    *(bytes<0>*)<sym> = t498;

    // 0x141893a3a: and r13d, r14d
    *(bytes<0>*)<sym> = t499;

    // 0x141893a45: and r11d, r14d
    *(bytes<0>*)<sym> = t499;

    // 0x141893a6b: cmp r15d, r13d
    *(bytes<0>*)<sym> = t500;

    // 0x141893a72: add esi, edi
    *(bytes<0>*)<sym> = t501;

    // 0x141893a77: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t502;

    // 0x141893a81: and r9d, edi
    *(bytes<0>*)<sym> = t503;

    // 0x141893a84: or r9d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x141893a89: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a97: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893aa8: add r8d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141893aab: add r8d, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x141893ac8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v4833;

    // 0x141893b39: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4954;

    // 0x141893c0c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5191;

    // 0x141893c49: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = t514;
    *(uint8_t*)0x7fff001ff00e = t515;
    *(uint8_t*)0x7fff001ff00d = t516;
    *(uint8_t*)0x7fff001ff00c = t517;
    *(uint8_t*)0x7fff001ff00b = t518;
    *(uint8_t*)0x7fff001ff00a = t519;
    *(uint8_t*)0x7fff001ff009 = t520;
    *(uint64_t*)0x7fff001ff008 = v5174;

    // 0x141893c64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc57a14bc64c22997;

    // 0x141893c78: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5311;

    // 0x141893ce0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x141893cef: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t528;
    *(uint8_t*)0x7fff001fedfe = t529;
    *(uint8_t*)0x7fff001fedfd = t530;
    *(uint8_t*)0x7fff001fedfc = t531;
    *(uint8_t*)0x7fff001fedfb = t532;
    *(uint8_t*)0x7fff001fedfa = t533;
    *(uint8_t*)0x7fff001fedf9 = t534;
    *(uint64_t*)0x7fff001fedf8 = v5474;

    // 0x141893d0f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
    *(uint64_t*)0x7fff001fee20 = v5515;

    // 0x141893d39: mov eax, esi
    *(bytes<0>*)<sym> = t542;

    // 0x141893d3b: and eax, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x141893d3d: add eax, eax
    *(bytes<0>*)<sym> = t544;

    // 0x141893d3f: lea r14d, [rsi + rcx]
    *(bytes<0>*)<sym> = t545;

    // 0x141893d48: and r14d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x141893d4b: neg eax
    *(bytes<0>*)<sym> = t547;

    // 0x141893d4d: add eax, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141893d4f: add eax, 0x26779ec8
    *(bytes<0>*)<sym> = t549;

    // 0x141893d54: and eax, edi
    *(bytes<0>*)<sym> = t550;

    // 0x141893d67: and r10d, 0x3861ce6c
    *(bytes<0>*)<sym> = t551;

    // 0x141893d70: cmp r14d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x141893d78: cmp eax, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x141893d7f: add r9d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x141893d87: lea r14d, [r9 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x141893d8e: sub r14d, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x141893d91: sub r14d, esi
    *(bytes<0>*)<sym> = t557;

    // 0x141893d9e: and ecx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x141893da0: and r12d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x141893db1: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t560;

    // 0x141893dc5: cmp ecx, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x141893dcf: cmp r12d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141893dd5: or r10d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x141893dd8: neg r10d
    *(bytes<0>*)<sym> = t564;

    // 0x141893ddb: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t565;

    // 0x141893df7: movzx ecx, r9b
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x141893e30: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t568;
    *(uint8_t*)0x7fff001fedf6 = t569;
    *(uint8_t*)0x7fff001fedf5 = t570;
    *(uint8_t*)0x7fff001fedf4 = t571;
    *(uint8_t*)0x7fff001fedf3 = t572;
    *(uint8_t*)0x7fff001fedf2 = t573;
    *(uint8_t*)0x7fff001fedf1 = t574;
    *(uint64_t*)0x7fff001fedf0 = v5978;

    // 0x141893e59: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v6057;

    // 0x141893eaa: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x4f;
    *(uint8_t*)0x7fff001fee0e = 0x28;
    *(uint8_t*)0x7fff001fee0d = 0xa4;
    *(uint8_t*)0x7fff001fee0c = 0x88;
    *(uint8_t*)0x7fff001fee0b = 0x2b;
    *(uint8_t*)0x7fff001fee0a = 0x33;
    *(uint8_t*)0x7fff001fee09 = 0xf7;
    *(uint64_t*)0x7fff001fee08 = v6148;

    // 0x141893ed5: or eax, esi
    *(bytes<0>*)<sym> = t582;

    // 0x141893ed7: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t582;

    // 0x141893eed: and ecx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x141893f06: lea r13d, [r10 + r12]
    *(bytes<0>*)<sym> = t584;

    // 0x141893f0a: or r10d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x141893f0f: cmp r15d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x141893f18: cmp r9d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x141893f1f: add r13d, eax
    *(bytes<0>*)<sym> = t586;

    // 0x141893f25: and ecx, edi
    *(bytes<0>*)<sym> = t587;

    // 0x141893f27: sub r13d, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x141893f2a: sub r13d, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x141893f2d: and edi, r13d
    *(bytes<0>*)<sym> = t590;

    // 0x141893f45: cmp r14d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x141893f4c: add r12d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x141893f4f: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t593;

    // 0x141893f60: cmp edi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141893f65: add r10d, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x141893f68: neg r10d
    *(bytes<0>*)<sym> = t596;

    // 0x141893f6b: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x141893f94: movzx eax, dl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x141894052: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v6777;

    // 0x14189405a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v6790;

    // 0x14189405f: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t614;
    *(uint8_t*)0x7fff001fee76 = t615;
    *(uint8_t*)0x7fff001fee75 = t616;
    *(uint8_t*)0x7fff001fee74 = t617;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = t620;
    *(uint64_t*)0x7fff001fee70 = v6209;

    // 0x141894068: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t621;
    *(uint8_t*)0x7fff001fee96 = t622;
    *(uint8_t*)0x7fff001fee95 = t623;
    *(uint8_t*)0x7fff001fee94 = t624;
    *(uint8_t*)0x7fff001fee93 = t625;
    *(uint8_t*)0x7fff001fee92 = t626;
    *(uint8_t*)0x7fff001fee91 = t627;
    *(uint64_t*)0x7fff001fee90 = v6814;

    // 0x14189406d: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v6603;

    // 0x141894075: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t635;
    *(uint8_t*)0x7fff001fef36 = t636;
    *(uint8_t*)0x7fff001fef35 = t637;
    *(uint8_t*)0x7fff001fef34 = t638;
    *(uint8_t*)0x7fff001fef33 = t639;
    *(uint8_t*)0x7fff001fef32 = t640;
    *(uint8_t*)0x7fff001fef31 = t641;
    *(uint64_t*)0x7fff001fef30 = v6723;

    // 0x141894085: movzx eax, dl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x141894098: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t644;
    *(uint8_t*)0x7fff001fef46 = t645;
    *(uint8_t*)0x7fff001fef45 = t646;
    *(uint8_t*)0x7fff001fef44 = t647;
    *(uint8_t*)0x7fff001fef43 = t648;
    *(uint8_t*)0x7fff001fef42 = t649;
    *(uint8_t*)0x7fff001fef41 = t650;
    *(uint64_t*)0x7fff001fef40 = v6889;

    // 0x1418940f8: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v7016;

    // 0x1403a51fc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5201;

    // 0x1403a5209: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403a520d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t658;
    *(uint8_t*)0x7fff001feff6 = t659;
    *(uint8_t*)0x7fff001feff5 = t660;
    *(uint8_t*)0x7fff001feff4 = t661;
    *(uint8_t*)0x7fff001feff3 = t662;
    *(uint8_t*)0x7fff001feff2 = t663;
    *(uint8_t*)0x7fff001feff1 = t664;
    *(uint64_t*)0x7fff001feff0 = v7225;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t665;
    *(uint8_t*)0x7fff001fefee = t666;
    *(uint8_t*)0x7fff001fefed = t667;
    *(uint8_t*)0x7fff001fefec = t668;
    *(uint8_t*)0x7fff001fefeb = t669;
    *(uint8_t*)0x7fff001fefea = t670;
    *(uint8_t*)0x7fff001fefe9 = t671;
    *(uint64_t*)0x7fff001fefe8 = v7233;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v7265;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v7263;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;
```
