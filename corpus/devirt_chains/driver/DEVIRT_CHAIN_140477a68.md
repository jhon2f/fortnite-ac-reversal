# Devirtualized pseudocode — chain driver_140477a68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477a68` |
| seed | `0xdbe1e84173dc652` |
| insns_emulated | `3520` |
| expected_insns | `854` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1458` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 805 |
| raw mem_writes | 6289 |
| stmts after lifting | 1970 |
| constant-only writes before fold | 928 |
| constant-only writes after fold  | 928 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 415 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x145a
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
   t94 = (v3821 - v3828)
   t95 = (v3844 + v3836)
   t96 = (v3960 + v3886)
   t97 = (v4317 & v4151)
   t98 = (v4151 >> 0x2a)
   t99 = zext<?>(v4423)
  t100 = (v4436 >> 0x18)
  t101 = zext<?>(v4472)
  t102 = zext<?>(v4480)
  t103 = (v4488 >> 0x19)
  t104 = zext<?>(v4515)
  t105 = concat(0x0, (((~(v4533) & ~(v4537)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4558)
  t107 = zext<?>(v4569)
  t108 = zext<?>(v4595)
  t109 = (v4585 << 0x19)
  t110 = (v4603 | v4481)
  t111 = (v4136 >> 0x32)
  t112 = concat(0x0, (((~(v4670) & ~(v4674)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4678)
  t114 = concat(0x0, ((v4699 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4703)
  t116 = zext<?>(v4711)
  t117 = zext<?>(v4790)
  t118 = zext<?>(v4799)
  t119 = (v4816 & v4610)
  t120 = (v4808 << 0x32)
  t121 = (v4818 | v4825)
  t122 = (v4904 - v4839)
  t123 = (v4920 + v4912)
  t124 = (v4941 - v4943)
  t125 = (v4972 - v4970)
  t126 = (v5381 - v3878)
  t127 = (v5412 + v5404)
  t128 = (v5438 + v5430)
  t129 = (v5491 - v5493)
  t130 = (v5495 * v5503)
  t131 = (v5510 + v5493)
  t132 = -(v5514)
  t133 = zext<?>(v5579)
  t134 = zext<?>(v5582)
  t135 = zext<?>(v5590)
  t136 = zext<?>(v5599)
  t137 = zext<?>(v5604)
  t138 = zext<?>(v5612)
  t139 = zext<?>(v5621)
  t140 = zext<?>(v5630)
  t141 = zext<?>(v5639)
  t142 = (v5647 >> 0x1f)
  t143 = (v5656 >> 0x1e)
  t144 = zext<?>(v5667)
  t145 = concat(0x0, ((v5684 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5709)
  t148 = zext<?>(v5720)
  t149 = zext<?>(v5725)
  t150 = zext<?>(v5734)
  t151 = (v5735 << 0x1f)
  t152 = (v5640 | v5745)
  t153 = zext<?>(v5759)
  t154 = zext<?>(v5767)
  t155 = (v5777 >> 0x3e)
  t156 = (v5658 >> 0x3d)
  t157 = concat(extract<63:8>(v5710), ((v5798 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x5c30e7, ((v5813 == 1) ? 0x1 : 0x0))
  t160 = concat(0x5c30e7, (((v5813 == 1) ? 0x1 : 0x0) | (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0))))
  t161 = concat(extract<63:8>(v5760), (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5838)
  t163 = zext<?>(v5846)
  t164 = concat(0x0, ((v5860 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, ((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, (((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)) | (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, ((((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)) | (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5786)))
  t168 = concat(0x5c30e7, ((((v5813 == 1) ? 0x1 : 0x0) | (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5779)))
  t169 = concat(0x5c30e7, (((((v5813 == 1) ? 0x1 : 0x0) | (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5779)) - ((((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)) | (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5786))))
  t170 = concat(0x5c30e7, ((((((v5813 == 1) ? 0x1 : 0x0) | (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5779)) - ((((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)) | (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5786))) + 0x1))
  t171 = zext<?>(v5910)
  t172 = (v5911 << 0x3e)
  t173 = (v5752 & v5920)
  t174 = (v5922 | v5913)
  t175 = (v5775 - v5929)
  t176 = (v5973 + v5929)
  t177 = (v5929 - v5996)
  t178 = (v6075 * v6077)
  t179 = (v6085 - v6083)
  t180 = (v6087 - v6079)
  t181 = (v6095 + v6103)
  t182 = (v6077 - v6079)
  t183 = zext<?>(v6222)
  t184 = zext<?>(v6230)
  t185 = zext<?>(v6266)
  t186 = (v6281 >> 0x1f)
  t187 = zext<?>(v6308)
  t188 = zext<?>(v6311)
  t189 = concat(0x0, (((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6353)
  t192 = zext<?>(v6364)
  t193 = zext<?>(v6372)
  t194 = zext<?>(v6381)
  t195 = zext<?>(v6390)
  t196 = (v6382 << 0x1f)
  t197 = (v6220 >> 0x3e)
  t198 = concat(0x0, extract<7:0>(v6419))
  t199 = concat(0x0, (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6445)
  t201 = concat(extract<63:8>(v6446), ((v6459 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) | (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v6365), (((~(v6479) & ~(v6483)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6487)
  t206 = zext<?>(v6496)
  t207 = concat(extract<63:8>(v6391), ((v6510 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (extract<7:0>(v6419) + (((((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) | (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))))
  t209 = concat(0x0, ((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6479) & ~(v6483)) == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6479) & ~(v6483)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6419)))
  t212 = concat(0x0, ((extract<7:0>(v6419) + (((((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) | (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))) - ((((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6479) & ~(v6483)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6419))))
  t213 = (v6405 & v6560)
  t214 = zext<?>(v6570)
  t215 = (v6571 << 0x3e)
  t216 = (v6562 - v6580)
  t217 = (v6582 + v6573)
  t218 = -(v6623)
  t219 = (v6614 * v6625)
  t220 = (v6641 - v6623)
  t221 = (v6648 - v6633)
  t222 = (v6664 + v6656)
  t223 = (v6633 + v6623)
  t224 = (v6625 - v6633)
  t225 = (v6724 | v3600)
  t226 = (v6737 - v6739)
  t227 = (v6726 | v3520)
  t228 = concat(extract<63:8>(v6722), ((v6772 == 0) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v6722), (((v6772 == 0) ? 0x1 : 0x0) | 0x1))
  t230 = concat(extract<63:8>(v6722), ((((v6772 == 0) ? 0x1 : 0x0) | 0x1) & 0x21))
  t231 = zext<?>(v6865)
  t232 = (v6875 * v6741)
  t233 = (v6884 + v6739)
  t234 = (v5503 * v4034)
  t235 = (v6911 + v6907)
  t236 = -(v6913)
  t237 = (v6923 + v6931)
  t238 = (v6941 - v6907)
  t239 = (v7034 * v7036)
  t240 = (v7042 * v7036)
  t241 = (v7048 + v7044)
  t242 = (v7070 + v7062)
  t243 = (v7092 + v7084)
  t244 = (v7114 + v7106)
  t245 = (v7038 + v2805)
  t246 = (v7168 + v7160)
  t247 = (v7170 + v5452)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v3021)
  t333 = extract<55:48>(v3021)
  t334 = extract<47:40>(v3021)
  t335 = extract<39:32>(v3021)
  t336 = extract<31:24>(v3021)
  t337 = extract<23:16>(v3021)
  t338 = extract<15:8>(v3021)
  t339 = (v3356 - v3363)
  t340 = (extract<31:0>(v3375) & extract<31:0>(v3303))
  t341 = extract<63:56>(v3378)
  t342 = extract<55:48>(v3378)
  t343 = extract<47:40>(v3378)
  t344 = extract<39:32>(v3378)
  t345 = extract<31:24>(v3377)
  t346 = extract<23:16>(v3377)
  t347 = extract<15:8>(v3377)
  t348 = extract<63:56>(v3520)
  t349 = extract<55:48>(v3520)
  t350 = extract<47:40>(v3520)
  t351 = extract<39:32>(v3520)
  t352 = extract<31:24>(v3520)
  t353 = extract<23:16>(v3520)
  t354 = extract<15:8>(v3520)
  t355 = extract<63:56>(v3600)
  t356 = extract<55:48>(v3600)
  t357 = extract<47:40>(v3600)
  t358 = extract<39:32>(v3600)
  t359 = extract<31:24>(v3600)
  t360 = extract<23:16>(v3600)
  t361 = extract<15:8>(v3600)
  t362 = extract<63:56>(v3396)
  t363 = extract<55:48>(v3396)
  t364 = extract<47:40>(v3396)
  t365 = extract<39:32>(v3396)
  t366 = extract<31:24>(v3396)
  t367 = extract<23:16>(v3396)
  t368 = extract<15:8>(v3396)
  t369 = extract<63:56>(v3691)
  t370 = extract<55:48>(v3691)
  t371 = extract<47:40>(v3691)
  t372 = extract<39:32>(v3691)
  t373 = extract<31:24>(v3691)
  t374 = extract<23:16>(v3691)
  t375 = extract<15:8>(v3691)
  t376 = extract<63:56>(v3878)
  t377 = extract<55:48>(v3878)
  t378 = extract<47:40>(v3878)
  t379 = extract<39:32>(v3878)
  t380 = extract<31:24>(v3878)
  t381 = extract<23:16>(v3878)
  t382 = extract<15:8>(v3878)
  t383 = extract<63:56>(v3962)
  t384 = extract<55:48>(v3962)
  t385 = extract<47:40>(v3962)
  t386 = extract<39:32>(v3962)
  t387 = extract<31:24>(v3962)
  t388 = extract<23:16>(v3962)
  t389 = extract<15:8>(v3962)
  t390 = extract<63:56>(v4013)
  t391 = extract<55:48>(v4013)
  t392 = extract<47:40>(v4013)
  t393 = extract<39:32>(v4013)
  t394 = extract<31:24>(v4013)
  t395 = extract<23:16>(v4013)
  t396 = extract<15:8>(v4013)
  t397 = extract<63:56>(v4034)
  t398 = extract<55:48>(v4034)
  t399 = extract<47:40>(v4034)
  t400 = extract<39:32>(v4034)
  t401 = extract<31:24>(v4034)
  t402 = extract<23:16>(v4034)
  t403 = extract<15:8>(v4034)
  t404 = extract<63:56>(v4053)
  t405 = extract<55:48>(v4053)
  t406 = extract<47:40>(v4053)
  t407 = extract<39:32>(v4053)
  t408 = extract<31:24>(v4053)
  t409 = extract<23:16>(v4053)
  t410 = extract<15:8>(v4053)
  t411 = extract<63:56>(v4108)
  t412 = extract<55:48>(v4108)
  t413 = extract<47:40>(v4108)
  t414 = extract<39:32>(v4108)
  t415 = extract<31:24>(v4108)
  t416 = extract<23:16>(v4108)
  t417 = extract<15:8>(v4108)
  t418 = extract<63:56>(v4138)
  t419 = extract<55:48>(v4138)
  t420 = extract<47:40>(v4138)
  t421 = extract<39:32>(v4138)
  t422 = extract<31:24>(v4138)
  t423 = extract<23:16>(v4138)
  t424 = extract<15:8>(v4138)
  t425 = extract<63:56>(v4153)
  t426 = extract<55:48>(v4153)
  t427 = extract<47:40>(v4153)
  t428 = extract<39:32>(v4153)
  t429 = extract<31:24>(v4153)
  t430 = extract<23:16>(v4153)
  t431 = extract<15:8>(v4153)
  t432 = extract<63:56>(v4166)
  t433 = extract<55:48>(v4166)
  t434 = extract<47:40>(v4166)
  t435 = extract<39:32>(v4166)
  t436 = extract<31:24>(v4166)
  t437 = extract<23:16>(v4166)
  t438 = extract<15:8>(v4166)
  t439 = extract<31:0>(v4136)
  t440 = (v4423 & 0x1ffffff)
  t441 = extract<31:0>(v4490)
  t442 = -(v4472)
  t443 = (v4515 + extract<31:0>(v4539))
  t444 = (v4558 & 0x1ffffff)
  t445 = -(v4569)
  t446 = (extract<31:0>(v4490) + extract<31:0>(v4539))
  t447 = (v4678 & 0x1ffffff)
  t448 = (extract<31:0>(v4701) & extract<31:0>(v4539))
  t449 = (v4703 | extract<31:0>(v4676))
  t450 = extract<31:0>(v4647)
  t451 = (v4790 + v4711)
  t452 = extract<63:56>(v4832)
  t453 = extract<55:48>(v4832)
  t454 = extract<47:40>(v4832)
  t455 = extract<39:32>(v4832)
  t456 = extract<31:24>(v4832)
  t457 = extract<23:16>(v4832)
  t458 = extract<15:8>(v4832)
  t459 = extract<63:56>(v5173)
  t460 = extract<55:48>(v5173)
  t461 = extract<47:40>(v5173)
  t462 = extract<39:32>(v5173)
  t463 = extract<31:24>(v5173)
  t464 = extract<23:16>(v5173)
  t465 = extract<15:8>(v5173)
  t466 = extract<63:56>(v5452)
  t467 = extract<55:48>(v5452)
  t468 = extract<47:40>(v5452)
  t469 = extract<39:32>(v5452)
  t470 = extract<31:24>(v5452)
  t471 = extract<23:16>(v5452)
  t472 = extract<15:8>(v5452)
  t473 = extract<63:56>(v5514)
  t474 = extract<55:48>(v5514)
  t475 = extract<47:40>(v5514)
  t476 = extract<39:32>(v5514)
  t477 = extract<31:24>(v5514)
  t478 = extract<23:16>(v5514)
  t479 = extract<15:8>(v5514)
  t480 = extract<31:0>(v5577)
  t481 = (v5579 & 0x26779ec8)
  t482 = (v5582 + v5582)
  t483 = extract<31:0>((v5577 + v5575))
  t484 = (v5599 & 0x7fffffff)
  t485 = -(v5590)
  t486 = (v5612 + extract<31:0>(v5577))
  t487 = (v5621 + 0x26779ec8)
  t488 = (v5630 & 0x7fffffff)
  t489 = (extract<31:0>(v5660) & 0x3861ce6c)
  t490 = (v5604 - 0x26779ec8)
  t491 = (v5639 - v5604)
  t492 = (extract<31:0>(v5649) + extract<31:0>(v5690))
  t493 = extract<31:0>((v5710 + v5718))
  t494 = (v5720 - v5667)
  t495 = (v5725 - extract<31:0>(v5707))
  t496 = (v5720 & 0x7fffffff)
  t497 = (v5734 & 0x7fffffff)
  t498 = (v5709 & 0x7fffffff)
  t499 = (v5759 - 0x5c30e736)
  t500 = (v5767 - v5759)
  t501 = (v5667 | extract<31:0>(v5707))
  t502 = -(v5838)
  t503 = (v5846 & 0x7fffffff)
  t504 = ((((((v5813 == 1) ? 0x1 : 0x0) | (((v5684 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5779)) - ((((((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0) & ((v5860 == 1) ? 0x1 : 0x0)) | (((~(v5830) & ~(v5834)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5786))) + 0x1)
  t505 = zext<?>(v5909)
  t506 = extract<63:56>(v5977)
  t507 = extract<55:48>(v5977)
  t508 = extract<47:40>(v5977)
  t509 = extract<39:32>(v5977)
  t510 = extract<31:24>(v5977)
  t511 = extract<23:16>(v5977)
  t512 = extract<15:8>(v5977)
  t513 = extract<63:56>(v6056)
  t514 = extract<55:48>(v6056)
  t515 = extract<47:40>(v6056)
  t516 = extract<39:32>(v6056)
  t517 = extract<31:24>(v6056)
  t518 = extract<23:16>(v6056)
  t519 = extract<15:8>(v6056)
  t520 = extract<31:0>(v6220)
  t521 = (v6230 & 0x7fffffff)
  t522 = extract<31:0>(v6283)
  t523 = -(v6266)
  t524 = (v6308 + extract<31:0>(v6334))
  t525 = (v6353 & 0x7fffffff)
  t526 = (v6353 - v6311)
  t527 = (v6372 - extract<31:0>(v6351))
  t528 = (0x7fffffff & v6381)
  t529 = -(v6364)
  t530 = (extract<31:0>(v6283) + extract<31:0>(v6334))
  t531 = (v6445 & 0x7fffffff)
  t532 = (v6390 - v6364)
  t533 = (v6311 + extract<31:0>(v6351))
  t534 = -(v6487)
  t535 = (v6496 & 0x7fffffff)
  t536 = ((extract<7:0>(v6419) + (((((~(v6328) & ~(v6332)) == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) | (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))) - ((((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6479) & ~(v6483)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6419)))
  t537 = zext<?>(v6569)
  t538 = extract<63:56>(v6776)
  t539 = extract<55:48>(v6776)
  t540 = extract<47:40>(v6776)
  t541 = extract<39:32>(v6776)
  t542 = extract<31:24>(v6776)
  t543 = extract<23:16>(v6776)
  t544 = extract<15:8>(v6776)
  t545 = extract<63:56>(v6789)
  t546 = extract<55:48>(v6789)
  t547 = extract<47:40>(v6789)
  t548 = extract<39:32>(v6789)
  t549 = extract<31:24>(v6789)
  t550 = extract<23:16>(v6789)
  t551 = extract<15:8>(v6789)
  t552 = extract<63:56>(v6208)
  t553 = extract<55:48>(v6208)
  t554 = extract<47:40>(v6208)
  t555 = extract<39:32>(v6208)
  t556 = extract<31:24>(v6208)
  t557 = extract<23:16>(v6208)
  t558 = extract<15:8>(v6208)
  t559 = extract<63:56>(v6813)
  t560 = extract<55:48>(v6813)
  t561 = extract<47:40>(v6813)
  t562 = extract<39:32>(v6813)
  t563 = extract<31:24>(v6813)
  t564 = extract<23:16>(v6813)
  t565 = extract<15:8>(v6813)
  t566 = extract<63:56>(v6602)
  t567 = extract<55:48>(v6602)
  t568 = extract<47:40>(v6602)
  t569 = extract<39:32>(v6602)
  t570 = extract<31:24>(v6602)
  t571 = extract<23:16>(v6602)
  t572 = extract<15:8>(v6602)
  t573 = extract<63:56>(v6722)
  t574 = extract<55:48>(v6722)
  t575 = extract<47:40>(v6722)
  t576 = extract<39:32>(v6722)
  t577 = extract<31:24>(v6722)
  t578 = extract<23:16>(v6722)
  t579 = extract<15:8>(v6722)
  t580 = ((((v6772 == 0) ? 0x1 : 0x0) | 0x1) & 0x21)
  t581 = zext<?>(v6864)
  t582 = extract<63:56>(v6888)
  t583 = extract<55:48>(v6888)
  t584 = extract<47:40>(v6888)
  t585 = extract<39:32>(v6888)
  t586 = extract<31:24>(v6888)
  t587 = extract<23:16>(v6888)
  t588 = extract<15:8>(v6888)
  t589 = extract<63:56>(v7015)
  t590 = extract<55:48>(v7015)
  t591 = extract<47:40>(v7015)
  t592 = extract<39:32>(v7015)
  t593 = extract<31:24>(v7015)
  t594 = extract<23:16>(v7015)
  t595 = extract<15:8>(v7015)
  t596 = extract<7:0>(v7244)
  t597 = (0x2 * extract<7:0>(v7244))
  t598 = (0x3 * extract<7:0>(v7244))
  t599 = (0x4 * extract<7:0>(v7244))
  t600 = (0x5 * extract<7:0>(v7244))
  t601 = (0x6 * extract<7:0>(v7244))
  t602 = (0x7 * extract<7:0>(v7244))
  t603 = (0x8 * extract<7:0>(v7244))
  t604 = (0x9 * extract<7:0>(v7244))
  t605 = (0xa * extract<7:0>(v7244))
  t606 = (0xb * extract<7:0>(v7244))
  t607 = (0xc * extract<7:0>(v7244))
  t608 = (0xd * extract<7:0>(v7244))
  t609 = (0xe * extract<7:0>(v7244))
  t610 = (0xf * extract<7:0>(v7244))
  t611 = (0x10 * extract<7:0>(v7244))
  t612 = (0x11 * extract<7:0>(v7244))
  t613 = (0x12 * extract<7:0>(v7244))
  t614 = (0x13 * extract<7:0>(v7244))
  t615 = (0x14 * extract<7:0>(v7244))
  t616 = (0x15 * extract<7:0>(v7244))
  t617 = (0x16 * extract<7:0>(v7244))
  t618 = (0x17 * extract<7:0>(v7244))
  t619 = (0x18 * extract<7:0>(v7244))
  t620 = (0x19 * extract<7:0>(v7244))
  t621 = (0x1a * extract<7:0>(v7244))
  t622 = (0x1b * extract<7:0>(v7244))
  t623 = (0x1c * extract<7:0>(v7244))
  t624 = (0x1d * extract<7:0>(v7244))
  t625 = (0x1e * extract<7:0>(v7244))
  t626 = (0x1f * extract<7:0>(v7244))
  t627 = (0x20 * extract<7:0>(v7244))
  t628 = (0x21 * extract<7:0>(v7244))
  t629 = (0x22 * extract<7:0>(v7244))
  t630 = (0x23 * extract<7:0>(v7244))
  t631 = (0x24 * extract<7:0>(v7244))
  t632 = (0x25 * extract<7:0>(v7244))
  t633 = (0x26 * extract<7:0>(v7244))
  t634 = (0x27 * extract<7:0>(v7244))
  t635 = (0x28 * extract<7:0>(v7244))
  t636 = (0x29 * extract<7:0>(v7244))
  t637 = (0x2a * extract<7:0>(v7244))
  t638 = (0x2b * extract<7:0>(v7244))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b9f9a0: mov rax, qword ptr [r12]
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
    r11 = v3709;

    // 0x1418937f4: sub r15, r11
    r15 = t94;

    // 0x141893801: add rax, r15
    rax = t95;

    // 0x141893806: mov r14, rdx
    r14 = v3023;

    // 0x141893811: add rax, r11
    rax = v3828;

    // 0x141893814: mov rdx, rax
    rdx = v3878;

    // 0x141893828: mov rax, qword ptr [rbp - 0x10]
    rax = v2912;

    // 0x141893852: add rcx, r10
    rcx = v3938;

    // 0x141893855: mov r10, qword ptr [rbp - 0x80]
    r10 = v2673;

    // 0x141893859: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x14189385c: add rax, rdx
    rax = t96;

    // 0x141893884: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x141893888: add rdx, rax
    rdx = v4011;

    // 0x141893892: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2049;

    // 0x141893899: add rdx, rax
    rdx = v4032;

    // 0x1418938a3: add rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x1418938b1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2864;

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

    // 0x14189397c: sub rax, rcx
    rax = v4263;

    // 0x14189398f: add r12, rcx
    r12 = v4289;

    // 0x141893996: add r12, rdx
    r12 = v4297;

    // 0x1418939a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x1418939a7: mov rcx, rsi
    rcx = v4319;

    // 0x1418939ad: and rax, rbx
    rax = t97;

    // 0x1418939b0: mov rdx, rsi
    rdx = v4319;

    // 0x1418939bb: shr rbx, 0x2a
    rbx = t98;

    // 0x1418939c3: add rbx, rdx
    rbx = v4346;

    // 0x1418939c9: mov r9, rbx
    r9 = v4361;

    // 0x1418939d4: add rbx, rax
    rbx = v4369;

    // 0x1418939e1: lea ecx, [rbx + r8]
    rcx = t99;

    // 0x1418939e5: mov r13d, ecx
    r13 = t99;

    // 0x1418939e8: sub ecx, eax
    rcx = t99;

    // 0x1418939ea: mov rax, r8
    rax = v4136;

    // 0x1418939ed: shr rax, 0x18
    rax = t100;

    // 0x1418939f1: mov rdx, rbx
    rdx = v4390;

    // 0x141893a06: and r13d, r14d
    r13 = t101;

    // 0x141893a09: and ecx, r14d
    rcx = t102;

    // 0x141893a0c: mov rsi, r8
    rsi = v4136;

    // 0x141893a0f: shr rsi, 0x19
    rsi = t103;

    // 0x141893a13: mov rax, rbx
    rax = v4390;

    // 0x141893a20: add eax, esi
    rax = t104;

    // 0x141893a27: seta dil
    rdi = t105;

    // 0x141893a35: add eax, edi
    rax = t106;

    // 0x141893a37: mov r13d, eax
    r13 = t106;

    // 0x141893a3a: and r13d, r14d
    r13 = t107;

    // 0x141893a3d: sub eax, edx
    rax = t106;

    // 0x141893a3f: sub eax, r10d
    rax = t106;

    // 0x141893a42: mov r11d, eax
    r11 = t106;

    // 0x141893a45: and r11d, r14d
    r11 = t108;

    // 0x141893a48: shl rax, 0x19
    rax = t109;

    // 0x141893a4c: or rax, rcx
    rax = t110;

    // 0x141893a53: mov rcx, rbx
    rcx = v4390;

    // 0x141893a60: shr r8, 0x32
    r8 = t111;

    // 0x141893a6e: seta r14b
    r14 = t112;

    // 0x141893a72: add esi, edi
    rsi = t113;

    // 0x141893a7d: sete r9b
    r9 = t114;

    // 0x141893a81: and r9d, edi
    r9 = t115;

    // 0x141893a84: or r9d, r14d
    r9 = t116;

    // 0x141893aa8: add r8d, ecx
    r8 = t117;

    // 0x141893aab: add r8d, r9d
    r8 = t118;

    // 0x141893aae: sub r8d, edi
    r8 = t118;

    // 0x141893abb: and rcx, rax
    rcx = t119;

    // 0x141893abe: shl r8, 0x32
    r8 = t120;

    // 0x141893ac2: or rcx, r8
    rcx = t121;

    // 0x141893ac5: mov rdi, rcx
    rdi = v4832;

    // 0x141893ad6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2831;

    // 0x141893afa: mov r15, qword ptr [rbp - 0x28]
    r15 = v2890;

    // 0x141893b09: add rax, rdx
    rax = v4896;

    // 0x141893b0c: sub rax, rdi
    rax = t122;

    // 0x141893b19: add rdi, rax
    rdi = t123;

    // 0x141893b1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2864;

    // 0x141893b2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3878;

    // 0x141893b33: sub rax, rdx
    rax = t124;

    // 0x141893b41: lea rcx, [rdx + rax]
    rcx = v4943;

    // 0x141893b4f: sub rdx, rcx
    rdx = t125;

    // 0x141893b5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v4194;

    // 0x141893b60: mov rsi, r14
    rsi = v4984;

    // 0x141893b63: xor rsi, r9
    rsi = v4982;

    // 0x141893b6a: mov rcx, rsi
    rcx = v4995;

    // 0x141893b71: mov r8, rsi
    r8 = v4995;

    // 0x141893b88: mov r11, r14
    r11 = v4984;

    // 0x141893b8b: xor r11, r10
    r11 = v5031;

    // 0x141893b92: mov rcx, r11
    rcx = v5042;

    // 0x141893b99: mov rsi, r11
    rsi = v5042;

    // 0x141893bbb: mov r10, r14
    r10 = v4984;

    // 0x141893bbe: xor r10, r9
    r10 = v5093;

    // 0x141893bc5: mov rcx, r10
    rcx = v5104;

    // 0x141893bcc: mov r11, r10
    r11 = v5104;

    // 0x141893bfe: add rdi, qword ptr [rbp - 0x68]
    rdi = v4832;

    // 0x141893c24: mov r9, r14
    r9 = v4984;

    // 0x141893c27: xor r9, r8
    r9 = v5216;

    // 0x141893c2e: mov rcx, r9
    rcx = v5227;

    // 0x141893c35: mov r10, r9
    r10 = v5227;

    // 0x141893c75: mov r10, rdi
    r10 = v5310;

    // 0x141893c86: mov r8, r14
    r8 = v4984;

    // 0x141893c89: xor r8, rdi
    r8 = v5330;

    // 0x141893c90: mov rcx, r8
    rcx = v5341;

    // 0x141893c97: mov r9, r8
    r9 = v5341;

    // 0x141893cab: sub r9, qword ptr [rbp - 0x58]
    r9 = t126;

    // 0x141893caf: sub r9, rax
    r9 = v5388;

    // 0x141893cb2: sub r9, rdx
    r9 = v5396;

    // 0x141893cbf: add rcx, r9
    rcx = t127;

    // 0x141893cc2: add rax, qword ptr [rbp - 0xa0]
    rax = v3962;

    // 0x141893cc9: add rax, rdx
    rax = v5422;

    // 0x141893cd6: add rdx, rax
    rdx = t128;

    // 0x141893cdd: add rdx, rcx
    rdx = v5440;

    // 0x141893ce4: mov r11, qword ptr [rbp - 0x38]
    r11 = v3854;

    // 0x141893ce8: or r11, qword ptr [rbp - 0xa8]
    r11 = v3715;

    // 0x141893cf3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4108;

    // 0x141893cf7: mov rax, qword ptr [rbp - 0x98]
    rax = v4121;

    // 0x141893cfe: sub rdx, rax
    rdx = t129;

    // 0x141893d01: or r11, qword ptr [rbp - 0x88]
    r11 = v3378;

    // 0x141893d08: imul rdx, r11
    rdx = t130;

    // 0x141893d0c: add rdx, rax
    rdx = t131;

    // 0x141893d13: mov rax, qword ptr [rbp - 0x30]
    rax = v2831;

    // 0x141893d1f: mov r8, r14
    r8 = v4984;

    // 0x141893d25: sub r8, rdx
    r8 = t132;

    // 0x141893d28: mov r15, r8
    r15 = v5561;

    // 0x141893d35: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3021;

    // 0x141893d39: mov eax, esi
    rax = t133;

    // 0x141893d3b: and eax, ecx
    rax = t134;

    // 0x141893d3d: add eax, eax
    rax = t135;

    // 0x141893d3f: lea r14d, [rsi + rcx]
    r14 = t136;

    // 0x141893d48: and r14d, edi
    r14 = t137;

    // 0x141893d4b: neg eax
    rax = t138;

    // 0x141893d4d: add eax, esi
    rax = t139;

    // 0x141893d4f: add eax, 0x26779ec8
    rax = t140;

    // 0x141893d54: and eax, edi
    rax = t141;

    // 0x141893d56: mov r9, rsi
    r9 = v5577;

    // 0x141893d59: shr r9, 0x1f
    r9 = t142;

    // 0x141893d5d: mov r10, rsi
    r10 = v5577;

    // 0x141893d60: mov r13, rsi
    r13 = v5577;

    // 0x141893d63: shr r10, 0x1e
    r10 = t143;

    // 0x141893d67: and r10d, 0x3861ce6c
    r10 = t144;

    // 0x141893d73: setb bl
    rbx = t145;

    // 0x141893d7b: seta sil
    rsi = t146;

    // 0x141893d7f: add r9d, ebx
    r9 = t147;

    // 0x141893d87: lea r14d, [r9 + rcx]
    r14 = t148;

    // 0x141893d8b: mov ecx, r14d
    rcx = t148;

    // 0x141893d8e: sub r14d, r10d
    r14 = t149;

    // 0x141893d91: sub r14d, esi
    r14 = t150;

    // 0x141893d94: mov r12d, r14d
    r12 = t150;

    // 0x141893d97: shl r14, 0x1f
    r14 = t151;

    // 0x141893d9b: or rax, r14
    rax = t152;

    // 0x141893d9e: and ecx, edi
    rcx = t153;

    // 0x141893da0: and r12d, edi
    r12 = t154;

    // 0x141893da3: mov r14, r13
    r14 = v5658;

    // 0x141893da6: mov rdx, r13
    rdx = v5658;

    // 0x141893da9: shr rdx, 0x3e
    rdx = t155;

    // 0x141893dad: shr r13, 0x3d
    r13 = t156;

    // 0x141893db8: sete r9b
    r9 = t157;

    // 0x141893dbc: and bl, r9b
    rbx = t158;

    // 0x141893dc8: setb r9b
    r9 = t159;

    // 0x141893dcc: or r9b, bl
    r9 = t160;

    // 0x141893dd2: seta cl
    rcx = t161;

    // 0x141893dd5: or r10d, esi
    r10 = t162;

    // 0x141893dd8: neg r10d
    r10 = t163;

    // 0x141893de2: sete bl
    rbx = t164;

    // 0x141893de5: and sil, bl
    rsi = t165;

    // 0x141893de8: or sil, cl
    rsi = t166;

    // 0x141893deb: add sil, r13b
    rsi = t167;

    // 0x141893dee: add r9b, dl
    r9 = t168;

    // 0x141893df1: sub r9b, sil
    r9 = t169;

    // 0x141893df4: inc r9b
    r9 = t170;

    // 0x141893df7: movzx ecx, r9b
    rcx = t171;

    // 0x141893dfb: shl rcx, 0x3e
    rcx = t172;

    // 0x141893e09: and rax, rsi
    rax = t173;

    // 0x141893e0c: or rax, rcx
    rax = t174;

    // 0x141893e0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2890;

    // 0x141893e1c: mov rcx, rbx
    rcx = v5952;

    // 0x141893e1f: mov r10, qword ptr [rbp - 0x48]
    r10 = v5310;

    // 0x141893e23: or rcx, r10
    rcx = v5954;

    // 0x141893e26: sub r14, rax
    r14 = t175;

    // 0x141893e29: imul r14, rcx
    r14 = v5965;

    // 0x141893e2d: add r14, rax
    r14 = t176;

    // 0x141893e34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5514;

    // 0x141893e38: sub rax, rcx
    rax = t177;

    // 0x141893e3b: add rcx, r15
    rcx = v5996;

    // 0x141893e3e: sub rax, r15
    rax = v5998;

    // 0x141893e41: sub r8, r15
    r8 = v5561;

    // 0x141893e44: mov r9, qword ptr [rbp - 0x60]
    r9 = v5190;

    // 0x141893e4c: add rcx, rax
    rcx = v6006;

    // 0x141893e4f: sub r8, rax
    r8 = v6022;

    // 0x141893e56: add r8, rcx
    r8 = v6036;

    // 0x141893e5d: mov r8, r11
    r8 = v5503;

    // 0x141893e60: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4013;

    // 0x141893e67: imul r8, rdx
    r8 = t178;

    // 0x141893e6b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3983;

    // 0x141893e6f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4153;

    // 0x141893e76: sub rsi, rcx
    rsi = t179;

    // 0x141893e79: sub rsi, r8
    rsi = t180;

    // 0x141893e86: add rsi, rax
    rsi = t181;

    // 0x141893e89: mov rax, rsi
    rax = v6105;

    // 0x141893e8c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4953;

    // 0x141893e94: sub rdx, r8
    rdx = t182;

    // 0x141893e97: sub rdx, rax
    rdx = v6121;

    // 0x141893e9a: sub rsi, rax
    rsi = v6105;

    // 0x141893eae: add r8, r15
    r8 = v6079;

    // 0x141893eb1: add r8, rax
    r8 = v6166;

    // 0x141893eb8: sub rsi, rdx
    rsi = v6137;

    // 0x141893ebb: add r8, rdx
    r8 = v6174;

    // 0x141893ec2: mov r15, r10
    r15 = v5956;

    // 0x141893ec5: add r8, rsi
    r8 = v6194;

    // 0x141893ec8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4194;

    // 0x141893ece: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4166;

    // 0x141893ed5: or eax, esi
    rax = t183;

    // 0x141893ed7: lea r9d, [rdx + rsi]
    r9 = t184;

    // 0x141893edb: mov ecx, r9d
    rcx = t184;

    // 0x141893eed: and ecx, edi
    rcx = t185;

    // 0x141893ef2: mov r12, rsi
    r12 = v6220;

    // 0x141893ef5: shr r12, 0x1f
    r12 = t186;

    // 0x141893ef9: mov r10, rdx
    r10 = v6216;

    // 0x141893f06: lea r13d, [r10 + r12]
    r13 = t187;

    // 0x141893f0a: or r10d, r12d
    r10 = t188;

    // 0x141893f12: seta al
    rax = t189;

    // 0x141893f1b: seta r15b
    r15 = t190;

    // 0x141893f1f: add r13d, eax
    r13 = t191;

    // 0x141893f22: mov ecx, r13d
    rcx = t191;

    // 0x141893f25: and ecx, edi
    rcx = t192;

    // 0x141893f27: sub r13d, r10d
    r13 = t193;

    // 0x141893f2a: sub r13d, r15d
    r13 = t194;

    // 0x141893f2d: and edi, r13d
    rdi = t195;

    // 0x141893f30: shl r13, 0x1f
    r13 = t196;

    // 0x141893f34: or r9, r13
    r9 = v6398;

    // 0x141893f3b: shr rsi, 0x3e
    rsi = t197;

    // 0x141893f42: or r13b, sil
    r13 = t198;

    // 0x141893f48: seta r14b
    r14 = t199;

    // 0x141893f4c: add r12d, eax
    r12 = t200;

    // 0x141893f56: sete r12b
    r12 = t201;

    // 0x141893f5a: and al, r12b
    rax = t202;

    // 0x141893f5d: or al, r14b
    rax = t203;

    // 0x141893f62: seta cl
    rcx = t204;

    // 0x141893f65: add r10d, r15d
    r10 = t205;

    // 0x141893f68: neg r10d
    r10 = t206;

    // 0x141893f72: sete dil
    rdi = t207;

    // 0x141893f76: add dl, sil
    rdx = t198;

    // 0x141893f79: add dl, al
    rdx = t208;

    // 0x141893f7b: and r15b, dil
    r15 = t209;

    // 0x141893f7e: or r15b, cl
    r15 = t210;

    // 0x141893f81: add r15b, r13b
    r15 = t211;

    // 0x141893f84: sub dl, r15b
    rdx = t212;

    // 0x141893f91: and r9, rax
    r9 = t213;

    // 0x141893f94: movzx eax, dl
    rax = t214;

    // 0x141893f97: shl rax, 0x3e
    rax = t215;

    // 0x141893f9b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3396;

    // 0x141893fa2: sub r9, rcx
    r9 = t216;

    // 0x141893fa5: add r9, rax
    r9 = t217;

    // 0x141893fac: add r9, rcx
    r9 = v6580;

    // 0x141893faf: mov rax, r11
    rax = v5503;

    // 0x141893fb2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4953;

    // 0x141893fb6: or rax, rbx
    rax = v6610;

    // 0x141893fb9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x141893fbd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4832;

    // 0x141893fc1: sub rsi, rdi
    rsi = t218;

    // 0x141893fc4: imul rax, rsi
    rax = t219;

    // 0x141893fd2: mov r10, qword ptr [rbp - 0x30]
    r10 = v2831;

    // 0x141893fd9: sub rcx, rdi
    rcx = t220;

    // 0x141893fdc: sub rcx, rax
    rcx = t221;

    // 0x141893fe9: add rdx, rcx
    rdx = t222;

    // 0x141893fec: lea rcx, [rax + rdi]
    rcx = t223;

    // 0x141893ff0: sub rsi, rax
    rsi = t224;

    // 0x141893ff3: mov r13, qword ptr [rbp - 0x60]
    r13 = v5190;

    // 0x141893ffb: add rcx, rdx
    rcx = v6674;

    // 0x141893ffe: mov rax, rsi
    rax = v6676;

    // 0x141894001: sub rax, rdx
    rax = v6698;

    // 0x141894004: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5310;

    // 0x14189400c: add rax, rcx
    rax = v6690;

    // 0x14189400f: mov rdx, rax
    rdx = v6714;

    // 0x141894012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3691;

    // 0x141894019: or rsi, qword ptr [rbp - 0x100]
    rsi = t225;

    // 0x141894025: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4138;

    // 0x14189402c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4179;

    // 0x141894033: sub r10, r14
    r10 = t226;

    // 0x141894036: mov rcx, rbx
    rcx = v6612;

    // 0x141894039: or rcx, r13
    rcx = v6684;

    // 0x141894043: or rsi, qword ptr [rbp - 0x108]
    rsi = t227;

    // 0x14189404a: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14189404e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5452;

    // 0x141894056: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6056;

    // 0x141894064: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5977;

    // 0x14189407d: setne dl
    rdx = t228;

    // 0x141894080: or dl, r15b
    rdx = t229;

    // 0x141894083: and dl, al
    rdx = t230;

    // 0x141894085: movzx eax, dl
    rax = t231;

    // 0x141894088: or rax, rcx
    rax = v6866;

    // 0x14189408b: or rax, rdi
    rax = v6868;

    // 0x14189408e: mov r9, rdi
    r9 = v6708;

    // 0x141894091: imul rax, r10
    rax = t232;

    // 0x141894095: add rax, r14
    rax = t233;

    // 0x1418940a0: imul r11, qword ptr [rbp - 0xe8]
    r11 = t234;

    // 0x1418940a8: mov rax, qword ptr [rbp - 0x70]
    rax = v3983;

    // 0x1418940ac: add rax, r11
    rax = t235;

    // 0x1418940af: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4207;

    // 0x1418940b6: sub rdx, rax
    rdx = t236;

    // 0x1418940c3: add rdx, rax
    rdx = t237;

    // 0x1418940c6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4053;

    // 0x1418940cd: sub rcx, r11
    rcx = t238;

    // 0x1418940d0: add r11, qword ptr [rbp - 0x28]
    r11 = v6907;

    // 0x1418940d4: mov rax, rdx
    rax = v6933;

    // 0x1418940db: sub rcx, rax
    rcx = v6943;

    // 0x1418940de: sub rdx, rax
    rdx = v6933;

    // 0x1418940e1: add r11, rax
    r11 = v6951;

    // 0x1418940e4: mov rax, rcx
    rax = v6965;

    // 0x1418940eb: sub rdx, rax
    rdx = v6973;

    // 0x1418940ee: add r11, rax
    r11 = v6981;

    // 0x1418940f5: add r11, rdx
    r11 = v7003;

    // 0x14189410a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3378;

    // 0x141894111: imul rax, rcx
    rax = t239;

    // 0x14189411f: imul rdx, rcx
    rdx = t240;

    // 0x14189412d: add rcx, rdx
    rcx = t241;

    // 0x141894135: sub rdx, rcx
    rdx = v7044;

    // 0x141894142: add rsi, rdx
    rsi = t242;

    // 0x141894149: sub rdx, rsi
    rdx = v7062;

    // 0x141894156: add rdi, rdx
    rdi = t243;

    // 0x14189415d: sub rdx, rdi
    rdx = v7084;

    // 0x14189416a: add r8, rdx
    r8 = t244;

    // 0x141894171: add rax, qword ptr [rbp - 0x90]
    rax = t245;

    // 0x141894178: add rax, rcx
    rax = v7128;

    // 0x14189417b: add rax, rsi
    rax = v7136;

    // 0x14189417e: add rax, rdi
    rax = v7144;

    // 0x141894181: add rax, r8
    rax = v7152;

    // 0x14189418e: add rcx, rax
    rcx = t246;

    // 0x141894191: add rcx, qword ptr [rbp - 0x18]
    rcx = t247;

    // 0x14189419c: pop rbp
    rbp = v2057;

    // 0x14043320f: mov rsp, r12
    rsp = v6774;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6789;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6208;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6813;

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
    r9 = v6602;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6722;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6888;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7015;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043321f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x140477a7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b9f9b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b9f9bf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xab;
    *(uint8_t*)0x7fff001fefde = 0xc1;
    *(uint8_t*)0x7fff001fefdd = 0x3c;
    *(uint8_t*)0x7fff001fefdc = 0x7e;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x64;
    *(uint8_t*)0x7fff001fefd9 = 0x7d;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b9f9d4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x24;
    *(uint8_t*)0x7fff001fefe6 = 0x3f;
    *(uint8_t*)0x7fff001fefe5 = 0x67;
    *(uint8_t*)0x7fff001fefe4 = 0x2d;
    *(uint8_t*)0x7fff001fefe3 = 0x29;
    *(uint8_t*)0x7fff001fefe2 = 0x6b;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14189347e: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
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
    *(bytes<0>*)<sym> = 0x3250b413ff62ead9;

    // 0x1418934b9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1418934c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3250b413ff62eada;

    // 0x1418934d2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x1418934eb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x1418934f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2912;

    // 0x14189351b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2955;

    // 0x141893542: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6b7341dcfdc1ee96;

    // 0x1418935fe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t332;
    *(uint8_t*)0x7fff001fedf6 = t333;
    *(uint8_t*)0x7fff001fedf5 = t334;
    *(uint8_t*)0x7fff001fedf4 = t335;
    *(uint8_t*)0x7fff001fedf3 = t336;
    *(uint8_t*)0x7fff001fedf2 = t337;
    *(uint8_t*)0x7fff001fedf1 = t338;
    *(uint64_t*)0x7fff001fedf0 = v3021;

    // 0x141893672: cmp r15, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x14189367e: and esi, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x141893680: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t341;
    *(uint8_t*)0x7fff001fedae = t342;
    *(uint8_t*)0x7fff001fedad = t343;
    *(uint8_t*)0x7fff001fedac = t344;
    *(uint8_t*)0x7fff001fedab = t345;
    *(uint8_t*)0x7fff001fedaa = t346;
    *(uint8_t*)0x7fff001feda9 = t347;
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
    *(uint8_t*)0x7fff001fed2f = t348;
    *(uint8_t*)0x7fff001fed2e = t349;
    *(uint8_t*)0x7fff001fed2d = t350;
    *(uint8_t*)0x7fff001fed2c = t351;
    *(uint8_t*)0x7fff001fed2b = t352;
    *(uint8_t*)0x7fff001fed2a = t353;
    *(uint8_t*)0x7fff001fed29 = t354;
    *(uint64_t*)0x7fff001fed28 = v3520;

    // 0x141893744: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t355;
    *(uint8_t*)0x7fff001fed36 = t356;
    *(uint8_t*)0x7fff001fed35 = t357;
    *(uint8_t*)0x7fff001fed34 = t358;
    *(uint8_t*)0x7fff001fed33 = t359;
    *(uint8_t*)0x7fff001fed32 = t360;
    *(uint8_t*)0x7fff001fed31 = t361;
    *(uint64_t*)0x7fff001fed30 = v3600;

    // 0x141893758: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t362;
    *(uint8_t*)0x7fff001fed56 = t363;
    *(uint8_t*)0x7fff001fed55 = t364;
    *(uint8_t*)0x7fff001fed54 = t365;
    *(uint8_t*)0x7fff001fed53 = t366;
    *(uint8_t*)0x7fff001fed52 = t367;
    *(uint8_t*)0x7fff001fed51 = t368;
    *(uint64_t*)0x7fff001fed50 = v3396;

    // 0x14189378e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t369;
    *(uint8_t*)0x7fff001fed3e = t370;
    *(uint8_t*)0x7fff001fed3d = t371;
    *(uint8_t*)0x7fff001fed3c = t372;
    *(uint8_t*)0x7fff001fed3b = t373;
    *(uint8_t*)0x7fff001fed3a = t374;
    *(uint8_t*)0x7fff001fed39 = t375;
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

    // 0x141893809: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3854;

    // 0x141893817: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v3878;

    // 0x14189385f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t383;
    *(uint8_t*)0x7fff001fed96 = t384;
    *(uint8_t*)0x7fff001fed95 = t385;
    *(uint8_t*)0x7fff001fed94 = t386;
    *(uint8_t*)0x7fff001fed93 = t387;
    *(uint8_t*)0x7fff001fed92 = t388;
    *(uint8_t*)0x7fff001fed91 = t389;
    *(uint64_t*)0x7fff001fed90 = v3962;

    // 0x141893873: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x41;
    *(uint8_t*)0x7fff001fedc6 = 0xc1;
    *(uint8_t*)0x7fff001fedc5 = 0xa5;
    *(uint8_t*)0x7fff001fedc4 = 0x5f;
    *(uint8_t*)0x7fff001fedc3 = 0xbb;
    *(uint8_t*)0x7fff001fedc2 = 0x16;
    *(uint8_t*)0x7fff001fedc1 = 0x8d;
    *(uint64_t*)0x7fff001fedc0 = v3983;

    // 0x14189388b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v4013;

    // 0x14189389c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t397;
    *(uint8_t*)0x7fff001fed4e = t398;
    *(uint8_t*)0x7fff001fed4d = t399;
    *(uint8_t*)0x7fff001fed4c = t400;
    *(uint8_t*)0x7fff001fed4b = t401;
    *(uint8_t*)0x7fff001fed4a = t402;
    *(uint8_t*)0x7fff001fed49 = t403;
    *(uint64_t*)0x7fff001fed48 = v4034;

    // 0x1418938aa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v4053;

    // 0x1418938d0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6b7341dcfdc1ee95;

    // 0x1418938d3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x24;
    *(uint8_t*)0x7fff001fee06 = 0x3f;
    *(uint8_t*)0x7fff001fee05 = 0x67;
    *(uint8_t*)0x7fff001fee04 = 0x2d;
    *(uint8_t*)0x7fff001fee03 = 0x29;
    *(uint8_t*)0x7fff001fee02 = 0x6b;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1418938db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v4108;

    // 0x1418938e3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v4121;

    // 0x1418938ff: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v4138;

    // 0x141893914: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v4153;

    // 0x141893922: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t432;
    *(uint8_t*)0x7fff001fed76 = t433;
    *(uint8_t*)0x7fff001fed75 = t434;
    *(uint8_t*)0x7fff001fed74 = t435;
    *(uint8_t*)0x7fff001fed73 = t436;
    *(uint8_t*)0x7fff001fed72 = t437;
    *(uint8_t*)0x7fff001fed71 = t438;
    *(uint64_t*)0x7fff001fed70 = v4166;

    // 0x141893930: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xab;
    *(uint8_t*)0x7fff001fed6e = 0xc1;
    *(uint8_t*)0x7fff001fed6d = 0x3c;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0x69;
    *(uint8_t*)0x7fff001fed6a = 0x64;
    *(uint8_t*)0x7fff001fed69 = 0x7d;
    *(uint64_t*)0x7fff001fed68 = v4179;

    // 0x141893942: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4194;

    // 0x14189394a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4207;

    // 0x141893951: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1418939e1: lea ecx, [rbx + r8]
    *(bytes<0>*)<sym> = t439;

    // 0x141893a06: and r13d, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x141893a09: and ecx, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x141893a20: add eax, esi
    *(bytes<0>*)<sym> = t441;

    // 0x141893a24: cmp r10d, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x141893a2e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a35: add eax, edi
    *(bytes<0>*)<sym> = t443;

    // 0x141893a3a: and r13d, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x141893a45: and r11d, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x141893a6b: cmp r15d, r13d
    *(bytes<0>*)<sym> = t445;

    // 0x141893a72: add esi, edi
    *(bytes<0>*)<sym> = t446;

    // 0x141893a77: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t447;

    // 0x141893a81: and r9d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x141893a84: or r9d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x141893a89: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a97: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893aa8: add r8d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x141893aab: add r8d, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x141893ac8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t452;
    *(uint8_t*)0x7fff001fedce = t453;
    *(uint8_t*)0x7fff001fedcd = t454;
    *(uint8_t*)0x7fff001fedcc = t455;
    *(uint8_t*)0x7fff001fedcb = t456;
    *(uint8_t*)0x7fff001fedca = t457;
    *(uint8_t*)0x7fff001fedc9 = t458;
    *(uint64_t*)0x7fff001fedc8 = v4832;

    // 0x141893b39: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4953;

    // 0x141893c0c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5190;

    // 0x141893c49: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = t459;
    *(uint8_t*)0x7fff001ff00e = t460;
    *(uint8_t*)0x7fff001ff00d = t461;
    *(uint8_t*)0x7fff001ff00c = t462;
    *(uint8_t*)0x7fff001ff00b = t463;
    *(uint8_t*)0x7fff001ff00a = t464;
    *(uint8_t*)0x7fff001ff009 = t465;
    *(uint64_t*)0x7fff001ff008 = v5173;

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
    *(uint64_t*)0x7fff001fede8 = v5310;

    // 0x141893ce0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v5452;

    // 0x141893cef: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5473;

    // 0x141893d0f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
    *(uint64_t*)0x7fff001fee20 = v5514;

    // 0x141893d39: mov eax, esi
    *(bytes<0>*)<sym> = t480;

    // 0x141893d3b: and eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x141893d3d: add eax, eax
    *(bytes<0>*)<sym> = t482;

    // 0x141893d3f: lea r14d, [rsi + rcx]
    *(bytes<0>*)<sym> = t483;

    // 0x141893d48: and r14d, edi
    *(bytes<0>*)<sym> = t484;

    // 0x141893d4b: neg eax
    *(bytes<0>*)<sym> = t485;

    // 0x141893d4d: add eax, esi
    *(bytes<0>*)<sym> = t486;

    // 0x141893d4f: add eax, 0x26779ec8
    *(bytes<0>*)<sym> = t487;

    // 0x141893d54: and eax, edi
    *(bytes<0>*)<sym> = t488;

    // 0x141893d67: and r10d, 0x3861ce6c
    *(bytes<0>*)<sym> = t489;

    // 0x141893d70: cmp r14d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x141893d78: cmp eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x141893d7f: add r9d, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x141893d87: lea r14d, [r9 + rcx]
    *(bytes<0>*)<sym> = t493;

    // 0x141893d8e: sub r14d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x141893d91: sub r14d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x141893d9e: and ecx, edi
    *(bytes<0>*)<sym> = t496;

    // 0x141893da0: and r12d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141893db1: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t498;

    // 0x141893dc5: cmp ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x141893dcf: cmp r12d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141893dd5: or r10d, esi
    *(bytes<0>*)<sym> = t501;

    // 0x141893dd8: neg r10d
    *(bytes<0>*)<sym> = t502;

    // 0x141893ddb: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t503;

    // 0x141893df7: movzx ecx, r9b
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x141893e30: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t506;
    *(uint8_t*)0x7fff001fedf6 = t507;
    *(uint8_t*)0x7fff001fedf5 = t508;
    *(uint8_t*)0x7fff001fedf4 = t509;
    *(uint8_t*)0x7fff001fedf3 = t510;
    *(uint8_t*)0x7fff001fedf2 = t511;
    *(uint8_t*)0x7fff001fedf1 = t512;
    *(uint64_t*)0x7fff001fedf0 = v5977;

    // 0x141893e59: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
    *(uint64_t*)0x7fff001fee20 = v6056;

    // 0x141893eaa: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6147;

    // 0x141893ed5: or eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141893ed7: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t520;

    // 0x141893eed: and ecx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x141893f06: lea r13d, [r10 + r12]
    *(bytes<0>*)<sym> = t522;

    // 0x141893f0a: or r10d, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x141893f0f: cmp r15d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141893f18: cmp r9d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141893f1f: add r13d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x141893f25: and ecx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x141893f27: sub r13d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x141893f2a: sub r13d, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x141893f2d: and edi, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x141893f45: cmp r14d, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x141893f4c: add r12d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141893f4f: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t531;

    // 0x141893f60: cmp edi, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x141893f65: add r10d, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x141893f68: neg r10d
    *(bytes<0>*)<sym> = t534;

    // 0x141893f6b: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t535;

    // 0x141893f94: movzx eax, dl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x141894052: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v6776;

    // 0x14189405a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v6789;

    // 0x14189405f: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v6208;

    // 0x141894068: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v6813;

    // 0x14189406d: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t566;
    *(uint8_t*)0x7fff001fef2e = t567;
    *(uint8_t*)0x7fff001fef2d = t568;
    *(uint8_t*)0x7fff001fef2c = t569;
    *(uint8_t*)0x7fff001fef2b = t570;
    *(uint8_t*)0x7fff001fef2a = t571;
    *(uint8_t*)0x7fff001fef29 = t572;
    *(uint64_t*)0x7fff001fef28 = v6602;

    // 0x141894075: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t573;
    *(uint8_t*)0x7fff001fef36 = t574;
    *(uint8_t*)0x7fff001fef35 = t575;
    *(uint8_t*)0x7fff001fef34 = t576;
    *(uint8_t*)0x7fff001fef33 = t577;
    *(uint8_t*)0x7fff001fef32 = t578;
    *(uint8_t*)0x7fff001fef31 = t579;
    *(uint64_t*)0x7fff001fef30 = v6722;

    // 0x141894085: movzx eax, dl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141894098: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t582;
    *(uint8_t*)0x7fff001fef46 = t583;
    *(uint8_t*)0x7fff001fef45 = t584;
    *(uint8_t*)0x7fff001fef44 = t585;
    *(uint8_t*)0x7fff001fef43 = t586;
    *(uint8_t*)0x7fff001fef42 = t587;
    *(uint8_t*)0x7fff001fef41 = t588;
    *(uint64_t*)0x7fff001fef40 = v6888;

    // 0x1418940f8: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v7015;

    // 0x140433212: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x140433217;

    // 0x14043321f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x140433223;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;
```
