# Devirtualized pseudocode — chain driver_14049afb1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049afb1` |
| seed | `0xfaae7e06f05723d1` |
| insns_emulated | `3911` |
| expected_insns | `1073` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f407405` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6869 |
| stmts after lifting | 2405 |
| constant-only writes before fold | 1196 |
| constant-only writes after fold  | 1196 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 626 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f407407
```

## CSE common sub-expressions

```
    t1 = (v3129 ^ v3127)
    t2 = (v3131 * v3127)
    t3 = (v3142 >> 0x3c)
    t4 = (v3151 >> 0x20)
    t5 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
    t6 = (v3160 ^ v3138)
    t7 = (v3189 ^ v3174)
    t8 = (v3191 * v3174)
    t9 = (v3202 >> 0x3c)
   t10 = (v3211 >> 0x20)
   t11 = (v3213 >> (zext<64>(extract<7:0>(v3204)) & 0x3f))
   t12 = (v3167 * v3127)
   t13 = (v3220 ^ v3198)
   t14 = (v3231 * v3174)
   t15 = (v3227 ^ v3238)
   t16 = (v3249 ^ v3242)
   t17 = concat(0x0, ((v3263 == 0) ? 0x1 : 0x0))
   t18 = (v3291 ^ v3289)
   t19 = (v3293 * v3289)
   t20 = (v3304 >> 0x3c)
   t21 = (v3313 >> 0x20)
   t22 = (v3315 >> (zext<64>(extract<7:0>(v3306)) & 0x3f))
   t23 = (v3322 ^ v3300)
   t24 = (v3329 * v3289)
   t25 = (v3336 ^ v3238)
   t26 = (v3358 ^ v3340)
   t27 = concat(0x0, ((v3372 == 0) ? 0x1 : 0x0))
   t28 = (v3400 ^ v3398)
   t29 = (v3402 * v3398)
   t30 = (v3413 >> 0x3c)
   t31 = (v3422 >> 0x20)
   t32 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t33 = (v3431 ^ v3409)
   t34 = (v3438 * v3398)
   t35 = (v3445 ^ v3238)
   t36 = (v3456 ^ v3449)
   t37 = concat(0x0, ((v3470 == 0) ? 0x1 : 0x0))
   t38 = (v3820 ^ v3818)
   t39 = (v3822 * v3818)
   t40 = (v3833 >> 0x3c)
   t41 = (v3842 >> 0x20)
   t42 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t43 = (v3851 ^ v3829)
   t44 = (v3858 * v3818)
   t45 = (v3871 ^ v3869)
   t46 = (v3873 * v3869)
   t47 = (v3884 >> 0x3c)
   t48 = (v3893 >> 0x20)
   t49 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t50 = (v3902 ^ v3880)
   t51 = (v3909 * v3869)
   t52 = (v3916 ^ v3865)
   t53 = (v3927 ^ v3920)
   t54 = (v3938 ^ v3936)
   t55 = (v3951 * v3936)
   t56 = (v3962 >> 0x3c)
   t57 = (v3971 >> 0x20)
   t58 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t59 = (v3980 ^ v3958)
   t60 = (v3987 * v3936)
   t61 = (v3994 ^ v3865)
   t62 = (v3125 ^ v4016)
   t63 = (v4018 * v4016)
   t64 = (v4029 >> 0x3c)
   t65 = (v4038 >> 0x20)
   t66 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t67 = (v4054 ^ v3998)
   t68 = (v4056 | v3929)
   t69 = (v4047 ^ v4025)
   t70 = (v4070 * v4016)
   t71 = (v4077 ^ v3865)
   t72 = (v4088 ^ v4081)
   t73 = (v4090 | v4063)
   t74 = concat(0x0, ((v4140 == 1) ? 0x1 : 0x0))
   t75 = (v3483 | v3276)
   t76 = (v4151 | v4144)
   t77 = (v4252 * v4245)
   t78 = (v4269 + v4254)
   t79 = (v4279 * v4245)
   t80 = (v4285 + v4281)
   t81 = (v4271 * v2053)
   t82 = (v4287 * v2055)
   t83 = (v4509 * v4340)
   t84 = (v4493 + v4511)
   t85 = (v4526 - v4534)
   t86 = zext<?>(v4966)
   t87 = zext<?>(v4975)
   t88 = (v5633 ^ v5629)
   t89 = (v5635 * v5629)
   t90 = (v5646 >> 0x3c)
   t91 = (v5655 >> 0x20)
   t92 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t93 = (v5664 ^ v5642)
   t94 = (v5698 * v5629)
   t95 = (v5711 ^ v5709)
   t96 = (v5713 * v5709)
   t97 = (v5724 >> 0x3c)
   t98 = (v5733 >> 0x20)
   t99 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t100 = (v5751 ^ v5749)
  t101 = (v5753 * v5749)
  t102 = (v5764 >> 0x3c)
  t103 = (v5773 >> 0x20)
  t104 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
  t105 = (v5742 ^ v5720)
  t106 = (v5789 * v5709)
  t107 = (v5782 ^ v5760)
  t108 = (v5800 * v5749)
  t109 = (v5807 ^ v5705)
  t110 = (v5818 ^ v5811)
  t111 = (v5829 ^ v5827)
  t112 = (v5831 * v5827)
  t113 = (v5842 >> 0x3c)
  t114 = (v5851 >> 0x20)
  t115 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t116 = (v5860 ^ v5838)
  t117 = (v5867 * v5827)
  t118 = (v5874 ^ v5705)
  t119 = (v5885 ^ v5878)
  t120 = (v5796 ^ v5705)
  t121 = (v5912 + v5894)
  t122 = (v5887 | v5820)
  t123 = concat(0x0, ((v5934 == 1) ? 0x1 : 0x0))
  t124 = (v5961 ^ v5959)
  t125 = (v5963 * v5959)
  t126 = (v5974 >> 0x3c)
  t127 = (v5983 >> 0x20)
  t128 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t129 = (v5992 ^ v5970)
  t130 = (v6014 * v5959)
  t131 = (v6021 ^ v5705)
  t132 = concat(0x0, ((v6040 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6046)
  t134 = (v6067 | v3258)
  t135 = (v5914 * v6054)
  t136 = (v6102 - v6076)
  t137 = (v6069 | v3465)
  t138 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t139 = (v6134 ^ v6132)
  t140 = (v6138 * v6132)
  t141 = (v6149 >> 0x3c)
  t142 = (v6158 >> 0x20)
  t143 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t144 = zext<?>(v6174)
  t145 = (v6167 ^ v6145)
  t146 = (v6182 * v6132)
  t147 = (v6189 ^ v3238)
  t148 = (v6112 + v6076)
  t149 = (v6219 - v6211)
  t150 = (v6229 + v6221)
  t151 = (v6231 * v6175)
  t152 = (v6239 + v6211)
  t153 = (v6320 - v6254)
  t154 = (v6313 - v6254)
  t155 = (v6350 + v6342)
  t156 = (v6376 - v6368)
  t157 = (v6136 ^ v6390)
  t158 = (v6392 * v6390)
  t159 = (v6403 >> 0x3c)
  t160 = (v6412 >> 0x20)
  t161 = (v6414 >> (zext<64>(extract<7:0>(v6405)) & 0x3f))
  t162 = (v6421 ^ v6399)
  t163 = (v6428 * v6390)
  t164 = (v6435 ^ v3865)
  t165 = (v6457 - v6254)
  t166 = (v6491 + v6483)
  t167 = (v6368 + v4327)
  t168 = (v6517 + v6509)
  t169 = (v6576 - v6574)
  t170 = (v6578 + v6586)
  t171 = (v6588 * v6047)
  t172 = (v6586 - v6590)
  t173 = (v6602 - v6572)
  t174 = (v6604 - v6565)
  t175 = (v6622 >> 0xc)
  t176 = (v6631 + v6624)
  t177 = (v6624 | v6631)
  t178 = (v6633 - v6635)
  t179 = (v6578 + v6594)
  t180 = (v6664 - v6660)
  t181 = (v6672 * v6175)
  t182 = (v6594 - v6574)
  t183 = (v6740 - v6660)
  t184 = (v6748 - v6680)
  t185 = (v6770 & v6768)
  t186 = (v6642 & v6768)
  t187 = (v6631 >> 0x2a)
  t188 = (v6620 >> 0x36)
  t189 = zext<?>(v6800)
  t190 = zext<?>(v6803)
  t191 = zext<?>(v6819)
  t192 = (v6644 & v6768)
  t193 = zext<?>(v6843)
  t194 = (v6869 << 0x2a)
  t195 = (v6871 + v6828)
  t196 = (v6878 + v6732)
  t197 = (v6590 + v6574)
  t198 = (v6886 - v6660)
  t199 = (v6894 + v6660)
  t200 = (v6902 - v6680)
  t201 = (v6910 + v6680)
  t202 = (v6950 + v6942)
  t203 = (v7021 * v7023)
  t204 = (v7013 + v7023)
  t205 = (v7031 + v7013)
  t206 = (v7025 + v7013)
  t207 = (v7029 * v7073)
  t208 = (v7084 - v7080)
  t209 = (v7041 - v7080)
  t210 = (v7080 + v7004)
  t211 = (v7132 + v7124)
  t212 = (v7167 * v4245)
  t213 = (v7173 + v7169)
  t214 = (v7175 * v4366)
  t215 = (v7219 * v7073)
  t216 = (v7238 & v7248)
  t217 = (v7227 >> 0x22)
  t218 = zext<?>(v7282)
  t219 = zext<?>(v7298)
  t220 = zext<?>(v7322)
  t221 = (v7323 << 0x22)
  t222 = (v7346 * v7217)
  t223 = -(v7221)
  t224 = (v7338 + v7352)
  t225 = (v7348 + v7352)
  t226 = (v7443 * v7462)
  t227 = (v7468 - v7464)
  t228 = (v7480 + v7464)
  t229 = concat(extract<63:8>(v7464), 0x0)
  t230 = concat(extract<63:8>(v7513), 0x0)
  t231 = (v7511 - v7517)
  t232 = (v7527 * v7462)
  t233 = (v7535 * v7462)
  t234 = (v7529 * v7519)
  t235 = -(v7517)
  t236 = (v7517 + v7541)
  t237 = (v7545 - v7541)
  t238 = (v7541 + v7580)
  t239 = (v7519 - v7595)
  t240 = (v7615 - v7613)
  t241 = (v7625 + v7617)
  t242 = (v7627 * v7644)
  t243 = (v7650 - v7613)
  t244 = (v7666 + v7646)
  t245 = (v7658 - v7668)
  t246 = (v7684 + v7676)
  t247 = (v7705 + v7537)
  t248 = (v7507 - v7492)
  t249 = (v7730 - v7441)
  t250 = (v7738 * v7644)
  t251 = (v7752 * v7746)
  t252 = (v7537 - v7715)
  t253 = (v7768 + v7760)
  t254 = (v7770 * v7746)
  t255 = (v7760 - v7778)
  t256 = (v7790 + v7782)
  t257 = (v7812 + v7804)
  t258 = (v7834 + v7826)
  t259 = -(v7553)
  t260 = (v7856 - v7580)
  t261 = (v7864 - v7756)
  t262 = (v7886 - v7756)
  t263 = (v7949 + v7947)
  t264 = (v7959 - v7947)
  t265 = (v7951 + v7748)
  t266 = (v7961 - v7748)
  t267 = (v8055 + v8057)
  t268 = (v8059 + v7756)
  t269 = (v8108 + v8106)
  t270 = (v8110 + v7646)
  t271 = (v8126 + v8118)
  t272 = (v8155 + v6439)
  t273 = (v7531 + v8169)
  t274 = (v8210 + v7715)
  t275 = (v8218 + v7778)
  t276 = (v8258 + v8250)
  t277 = (v8260 + v6531)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<63:56>(v3258)
  t363 = extract<55:48>(v3258)
  t364 = extract<47:40>(v3258)
  t365 = extract<39:32>(v3258)
  t366 = extract<31:24>(v3258)
  t367 = extract<23:16>(v3258)
  t368 = extract<15:8>(v3258)
  t369 = extract<63:56>(v3238)
  t370 = extract<55:48>(v3238)
  t371 = extract<47:40>(v3238)
  t372 = extract<39:32>(v3238)
  t373 = extract<31:24>(v3238)
  t374 = extract<23:16>(v3238)
  t375 = extract<15:8>(v3238)
  t376 = extract<63:56>(v3367)
  t377 = extract<55:48>(v3367)
  t378 = extract<47:40>(v3367)
  t379 = extract<39:32>(v3367)
  t380 = extract<31:24>(v3367)
  t381 = extract<23:16>(v3367)
  t382 = extract<15:8>(v3367)
  t383 = extract<63:56>(v3465)
  t384 = extract<55:48>(v3465)
  t385 = extract<47:40>(v3465)
  t386 = extract<39:32>(v3465)
  t387 = extract<31:24>(v3465)
  t388 = extract<23:16>(v3465)
  t389 = extract<15:8>(v3465)
  t390 = extract<63:56>(v3125)
  t391 = extract<55:48>(v3125)
  t392 = extract<47:40>(v3125)
  t393 = extract<39:32>(v3125)
  t394 = extract<31:24>(v3125)
  t395 = extract<23:16>(v3125)
  t396 = extract<15:8>(v3125)
  t397 = extract<63:56>(v3865)
  t398 = extract<55:48>(v3865)
  t399 = extract<47:40>(v3865)
  t400 = extract<39:32>(v3865)
  t401 = extract<31:24>(v3865)
  t402 = extract<23:16>(v3865)
  t403 = extract<15:8>(v3865)
  t404 = extract<63:56>(v4245)
  t405 = extract<55:48>(v4245)
  t406 = extract<47:40>(v4245)
  t407 = extract<39:32>(v4245)
  t408 = extract<31:24>(v4245)
  t409 = extract<23:16>(v4245)
  t410 = extract<15:8>(v4245)
  t411 = extract<63:56>(v4297)
  t412 = extract<55:48>(v4297)
  t413 = extract<47:40>(v4297)
  t414 = extract<39:32>(v4297)
  t415 = extract<31:24>(v4297)
  t416 = extract<23:16>(v4297)
  t417 = extract<15:8>(v4297)
  t418 = extract<63:56>(v4312)
  t419 = extract<55:48>(v4312)
  t420 = extract<47:40>(v4312)
  t421 = extract<39:32>(v4312)
  t422 = extract<31:24>(v4312)
  t423 = extract<23:16>(v4312)
  t424 = extract<15:8>(v4312)
  t425 = extract<63:56>(v4340)
  t426 = extract<55:48>(v4340)
  t427 = extract<47:40>(v4340)
  t428 = extract<39:32>(v4340)
  t429 = extract<31:24>(v4340)
  t430 = extract<23:16>(v4340)
  t431 = extract<15:8>(v4340)
  t432 = extract<63:56>(v4353)
  t433 = extract<55:48>(v4353)
  t434 = extract<47:40>(v4353)
  t435 = extract<39:32>(v4353)
  t436 = extract<31:24>(v4353)
  t437 = extract<23:16>(v4353)
  t438 = extract<15:8>(v4353)
  t439 = extract<63:56>(v4366)
  t440 = extract<55:48>(v4366)
  t441 = extract<47:40>(v4366)
  t442 = extract<39:32>(v4366)
  t443 = extract<31:24>(v4366)
  t444 = extract<23:16>(v4366)
  t445 = extract<15:8>(v4366)
  t446 = extract<63:56>(v4381)
  t447 = extract<55:48>(v4381)
  t448 = extract<47:40>(v4381)
  t449 = extract<39:32>(v4381)
  t450 = extract<31:24>(v4381)
  t451 = extract<23:16>(v4381)
  t452 = extract<15:8>(v4381)
  t453 = extract<63:56>(v4394)
  t454 = extract<55:48>(v4394)
  t455 = extract<47:40>(v4394)
  t456 = extract<39:32>(v4394)
  t457 = extract<31:24>(v4394)
  t458 = extract<23:16>(v4394)
  t459 = extract<15:8>(v4394)
  t460 = extract<63:56>(v4420)
  t461 = extract<55:48>(v4420)
  t462 = extract<47:40>(v4420)
  t463 = extract<39:32>(v4420)
  t464 = extract<31:24>(v4420)
  t465 = extract<23:16>(v4420)
  t466 = extract<15:8>(v4420)
  t467 = extract<63:56>(v4433)
  t468 = extract<55:48>(v4433)
  t469 = extract<47:40>(v4433)
  t470 = extract<39:32>(v4433)
  t471 = extract<31:24>(v4433)
  t472 = extract<23:16>(v4433)
  t473 = extract<15:8>(v4433)
  t474 = extract<63:56>(v4446)
  t475 = extract<55:48>(v4446)
  t476 = extract<47:40>(v4446)
  t477 = extract<39:32>(v4446)
  t478 = extract<31:24>(v4446)
  t479 = extract<23:16>(v4446)
  t480 = extract<15:8>(v4446)
  t481 = extract<63:56>(v4511)
  t482 = extract<55:48>(v4511)
  t483 = extract<47:40>(v4511)
  t484 = extract<39:32>(v4511)
  t485 = extract<31:24>(v4511)
  t486 = extract<23:16>(v4511)
  t487 = extract<15:8>(v4511)
  t488 = (extract<31:0>(v4964) - 0x76c72102)
  t489 = (v4966 + 0x76c720fe)
  t490 = extract<63:56>(v5894)
  t491 = extract<55:48>(v5894)
  t492 = extract<47:40>(v5894)
  t493 = extract<39:32>(v5894)
  t494 = extract<31:24>(v5894)
  t495 = extract<23:16>(v5894)
  t496 = extract<15:8>(v5894)
  t497 = extract<63:56>(v6001)
  t498 = extract<55:48>(v6001)
  t499 = extract<47:40>(v6001)
  t500 = extract<39:32>(v6001)
  t501 = extract<31:24>(v6001)
  t502 = extract<23:16>(v6001)
  t503 = extract<15:8>(v6001)
  t504 = (v6025 - v6032)
  t505 = (extract<31:0>(v6044) & extract<31:0>(v5957))
  t506 = extract<63:56>(v6047)
  t507 = extract<55:48>(v6047)
  t508 = extract<47:40>(v6047)
  t509 = extract<39:32>(v6047)
  t510 = extract<31:24>(v6046)
  t511 = extract<23:16>(v6046)
  t512 = extract<15:8>(v6046)
  t513 = (extract<31:0>(v6130) & 0x1)
  t514 = extract<63:56>(v6193)
  t515 = extract<55:48>(v6193)
  t516 = extract<47:40>(v6193)
  t517 = extract<39:32>(v6193)
  t518 = extract<31:24>(v6193)
  t519 = extract<23:16>(v6193)
  t520 = extract<15:8>(v6193)
  t521 = extract<63:56>(v6175)
  t522 = extract<55:48>(v6175)
  t523 = extract<47:40>(v6175)
  t524 = extract<39:32>(v6175)
  t525 = extract<31:24>(v6174)
  t526 = extract<23:16>(v6174)
  t527 = extract<15:8>(v6174)
  t528 = extract<63:56>(v6439)
  t529 = extract<55:48>(v6439)
  t530 = extract<47:40>(v6439)
  t531 = extract<39:32>(v6439)
  t532 = extract<31:24>(v6439)
  t533 = extract<23:16>(v6439)
  t534 = extract<15:8>(v6439)
  t535 = extract<63:56>(v6531)
  t536 = extract<55:48>(v6531)
  t537 = extract<47:40>(v6531)
  t538 = extract<39:32>(v6531)
  t539 = extract<31:24>(v6531)
  t540 = extract<23:16>(v6531)
  t541 = extract<15:8>(v6531)
  t542 = extract<31:0>(v6786)
  t543 = (v6800 | extract<31:0>(v6793))
  t544 = (v6779 - v6772)
  t545 = ((extract<31:0>(v6786) + extract<31:0>(v6793)) + zext<?>(v6813))
  t546 = (v6779 - v6828)
  t547 = (v6819 - (v6803 + zext<?>(v6837)))
  t548 = extract<63:56>(v6976)
  t549 = extract<55:48>(v6976)
  t550 = extract<47:40>(v6976)
  t551 = extract<39:32>(v6976)
  t552 = extract<31:24>(v6976)
  t553 = extract<23:16>(v6976)
  t554 = extract<15:8>(v6976)
  t555 = extract<63:56>(v6966)
  t556 = extract<55:48>(v6966)
  t557 = extract<47:40>(v6966)
  t558 = extract<39:32>(v6966)
  t559 = extract<31:24>(v6966)
  t560 = extract<23:16>(v6966)
  t561 = extract<15:8>(v6966)
  t562 = extract<63:56>(v7148)
  t563 = extract<55:48>(v7148)
  t564 = extract<47:40>(v7148)
  t565 = extract<39:32>(v7148)
  t566 = extract<31:24>(v7148)
  t567 = extract<23:16>(v7148)
  t568 = extract<15:8>(v7148)
  t569 = extract<63:56>(v7183)
  t570 = extract<55:48>(v7183)
  t571 = extract<47:40>(v7183)
  t572 = extract<39:32>(v7183)
  t573 = extract<31:24>(v7183)
  t574 = extract<23:16>(v7183)
  t575 = extract<15:8>(v7183)
  t576 = extract<31:0>(v7266)
  t577 = (extract<31:0>(v7266) + zext<?>(v7292))
  t578 = (v7298 - (v7282 + zext<?>(v7316)))
  t579 = extract<63:56>(v7420)
  t580 = extract<55:48>(v7420)
  t581 = extract<47:40>(v7420)
  t582 = extract<39:32>(v7420)
  t583 = extract<31:24>(v7420)
  t584 = extract<23:16>(v7420)
  t585 = extract<15:8>(v7420)
  t586 = extract<63:56>(v7484)
  t587 = extract<55:48>(v7484)
  t588 = extract<47:40>(v7484)
  t589 = extract<39:32>(v7484)
  t590 = extract<31:24>(v7484)
  t591 = extract<23:16>(v7484)
  t592 = extract<15:8>(v7484)
  t593 = extract<63:56>(v7553)
  t594 = extract<55:48>(v7553)
  t595 = extract<47:40>(v7553)
  t596 = extract<39:32>(v7553)
  t597 = extract<31:24>(v7553)
  t598 = extract<23:16>(v7553)
  t599 = extract<15:8>(v7553)
  t600 = extract<63:56>(v7580)
  t601 = extract<55:48>(v7580)
  t602 = extract<47:40>(v7580)
  t603 = extract<39:32>(v7580)
  t604 = extract<31:24>(v7580)
  t605 = extract<23:16>(v7580)
  t606 = extract<15:8>(v7580)
  t607 = extract<63:56>(v7686)
  t608 = extract<55:48>(v7686)
  t609 = extract<47:40>(v7686)
  t610 = extract<39:32>(v7686)
  t611 = extract<31:24>(v7686)
  t612 = extract<23:16>(v7686)
  t613 = extract<15:8>(v7686)
  t614 = extract<63:56>(v7715)
  t615 = extract<55:48>(v7715)
  t616 = extract<47:40>(v7715)
  t617 = extract<39:32>(v7715)
  t618 = extract<31:24>(v7715)
  t619 = extract<23:16>(v7715)
  t620 = extract<15:8>(v7715)
  t621 = extract<63:56>(v7989)
  t622 = extract<55:48>(v7989)
  t623 = extract<47:40>(v7989)
  t624 = extract<39:32>(v7989)
  t625 = extract<31:24>(v7989)
  t626 = extract<23:16>(v7989)
  t627 = extract<15:8>(v7989)
  t628 = extract<63:56>(v8010)
  t629 = extract<55:48>(v8010)
  t630 = extract<47:40>(v8010)
  t631 = extract<39:32>(v8010)
  t632 = extract<31:24>(v8010)
  t633 = extract<23:16>(v8010)
  t634 = extract<15:8>(v8010)
  t635 = extract<63:56>(v8023)
  t636 = extract<55:48>(v8023)
  t637 = extract<47:40>(v8023)
  t638 = extract<39:32>(v8023)
  t639 = extract<31:24>(v8023)
  t640 = extract<23:16>(v8023)
  t641 = extract<15:8>(v8023)
  t642 = extract<63:56>(v8085)
  t643 = extract<55:48>(v8085)
  t644 = extract<47:40>(v8085)
  t645 = extract<39:32>(v8085)
  t646 = extract<31:24>(v8085)
  t647 = extract<23:16>(v8085)
  t648 = extract<15:8>(v8085)
  t649 = extract<63:56>(v8136)
  t650 = extract<55:48>(v8136)
  t651 = extract<47:40>(v8136)
  t652 = extract<39:32>(v8136)
  t653 = extract<31:24>(v8136)
  t654 = extract<23:16>(v8136)
  t655 = extract<15:8>(v8136)
  t656 = extract<7:0>(v8336)
  t657 = (0x2 * extract<7:0>(v8336))
  t658 = (0x3 * extract<7:0>(v8336))
  t659 = (0x4 * extract<7:0>(v8336))
  t660 = (0x5 * extract<7:0>(v8336))
  t661 = (0x6 * extract<7:0>(v8336))
  t662 = (0x7 * extract<7:0>(v8336))
  t663 = (0x8 * extract<7:0>(v8336))
  t664 = (0x9 * extract<7:0>(v8336))
  t665 = (0xa * extract<7:0>(v8336))
  t666 = (0xb * extract<7:0>(v8336))
  t667 = (0xc * extract<7:0>(v8336))
  t668 = (0xd * extract<7:0>(v8336))
  t669 = (0xe * extract<7:0>(v8336))
  t670 = (0xf * extract<7:0>(v8336))
  t671 = (0x10 * extract<7:0>(v8336))
  t672 = (0x11 * extract<7:0>(v8336))
  t673 = (0x12 * extract<7:0>(v8336))
  t674 = (0x13 * extract<7:0>(v8336))
  t675 = (0x14 * extract<7:0>(v8336))
  t676 = (0x15 * extract<7:0>(v8336))
  t677 = (0x16 * extract<7:0>(v8336))
  t678 = (0x17 * extract<7:0>(v8336))
  t679 = (0x18 * extract<7:0>(v8336))
  t680 = (0x19 * extract<7:0>(v8336))
  t681 = (0x1a * extract<7:0>(v8336))
  t682 = (0x1b * extract<7:0>(v8336))
  t683 = (0x1c * extract<7:0>(v8336))
  t684 = (0x1d * extract<7:0>(v8336))
  t685 = (0x1e * extract<7:0>(v8336))
  t686 = (0x1f * extract<7:0>(v8336))
  t687 = (0x20 * extract<7:0>(v8336))
  t688 = (0x21 * extract<7:0>(v8336))
  t689 = (0x22 * extract<7:0>(v8336))
  t690 = (0x23 * extract<7:0>(v8336))
  t691 = (0x24 * extract<7:0>(v8336))
  t692 = (0x25 * extract<7:0>(v8336))
  t693 = (0x26 * extract<7:0>(v8336))
  t694 = (0x27 * extract<7:0>(v8336))
  t695 = (0x28 * extract<7:0>(v8336))
  t696 = (0x29 * extract<7:0>(v8336))
  t697 = (0x2a * extract<7:0>(v8336))
  t698 = (0x2b * extract<7:0>(v8336))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141963803: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a49507: mov rbp, rsp
    rbp = v2783;

    // 0x142a49511: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142a49519: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x142a49540: mov rdi, rcx
    rdi = v2835;

    // 0x142a49559: mov rax, rcx
    rax = v2867;

    // 0x142a4956a: mov rcx, rsi
    rcx = v2884;

    // 0x142a4956d: mov r8, rsi
    r8 = v2884;

    // 0x142a49587: imul rsi, rax
    rsi = v2917;

    // 0x142a495a6: mov r10, rdx
    r10 = v2807;

    // 0x142a495cf: mov rcx, r8
    rcx = v2894;

    // 0x142a495e2: or rdi, rax
    rdi = v3009;

    // 0x142a495ec: mov r14, rax
    r14 = v3009;

    // 0x142a495f6: add r15, rsi
    r15 = v3055;

    // 0x142a4961f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142a49631: mov rbx, rsi
    rbx = v3125;

    // 0x142a49634: xor rbx, rdi
    rbx = t1;

    // 0x142a49637: imul rbx, rdi
    rbx = t2;

    // 0x142a4963b: mov rcx, rbx
    rcx = v3138;

    // 0x142a4963e: shr rcx, 0x3c
    rcx = t3;

    // 0x142a49642: mov r8, rbx
    r8 = v3138;

    // 0x142a49645: shr r8, 0x20
    r8 = t4;

    // 0x142a49649: shr r8, cl
    r8 = t5;

    // 0x142a4964c: xor r8, rbx
    r8 = t6;

    // 0x142a49659: mov rdx, r12
    rdx = v2673;

    // 0x142a49663: mov r12, rsi
    r12 = v3125;

    // 0x142a49666: xor r12, rbx
    r12 = t7;

    // 0x142a49669: imul r12, rbx
    r12 = t8;

    // 0x142a4966d: mov rcx, r12
    rcx = v3198;

    // 0x142a49670: shr rcx, 0x3c
    rcx = t9;

    // 0x142a49674: mov rax, r12
    rax = v3198;

    // 0x142a49677: shr rax, 0x20
    rax = t10;

    // 0x142a4967b: shr rax, cl
    rax = t11;

    // 0x142a4967e: imul r8, rdi
    r8 = t12;

    // 0x142a49682: xor rax, r12
    rax = t13;

    // 0x142a49685: imul rax, rbx
    rax = t14;

    // 0x142a49689: xor r8, rax
    r8 = t15;

    // 0x142a49698: xor rcx, r8
    rcx = t16;

    // 0x142a4969f: setne dil
    rdi = t17;

    // 0x142a496b1: mov rbx, rsi
    rbx = v3125;

    // 0x142a496b4: xor rbx, r8
    rbx = t18;

    // 0x142a496b7: imul rbx, r8
    rbx = t19;

    // 0x142a496bb: mov rcx, rbx
    rcx = v3300;

    // 0x142a496be: shr rcx, 0x3c
    rcx = t20;

    // 0x142a496c2: mov r12, rbx
    r12 = v3300;

    // 0x142a496c5: shr r12, 0x20
    r12 = t21;

    // 0x142a496c9: shr r12, cl
    r12 = t22;

    // 0x142a496cc: xor r12, rbx
    r12 = t23;

    // 0x142a496cf: imul r12, r8
    r12 = t24;

    // 0x142a496d3: xor r12, rax
    r12 = t25;

    // 0x142a496e6: xor rcx, r12
    rcx = t26;

    // 0x142a496ed: setne dil
    rdi = t27;

    // 0x142a496ff: mov rbx, rsi
    rbx = v3125;

    // 0x142a49702: xor rbx, r8
    rbx = t28;

    // 0x142a49705: imul rbx, r8
    rbx = t29;

    // 0x142a49709: mov rcx, rbx
    rcx = v3409;

    // 0x142a4970c: shr rcx, 0x3c
    rcx = t30;

    // 0x142a49710: mov r12, rbx
    r12 = v3409;

    // 0x142a49713: shr r12, 0x20
    r12 = t31;

    // 0x142a49717: shr r12, cl
    r12 = t32;

    // 0x142a4971a: xor r12, rbx
    r12 = t33;

    // 0x142a4971d: imul r12, r8
    r12 = t34;

    // 0x142a49721: xor r12, rax
    r12 = t35;

    // 0x142a49731: xor rax, r12
    rax = t36;

    // 0x142a4973b: setne r11b
    r11 = t37;

    // 0x142a4973f: mov rax, qword ptr [rdx + 0xf0]
    rax = v2406;

    // 0x142a49750: mov r12, rax
    r12 = v3485;

    // 0x142a49753: mov rdx, rax
    rdx = v3485;

    // 0x142a49756: xor r12, r8
    r12 = v3487;

    // 0x142a4975d: mov rcx, r12
    rcx = v3500;

    // 0x142a49764: mov rax, r12
    rax = v3500;

    // 0x142a4977f: mov r12, rdx
    r12 = v3491;

    // 0x142a49782: mov rdi, rdx
    rdi = v3491;

    // 0x142a49785: xor r12, r8
    r12 = v3540;

    // 0x142a4978c: mov rcx, r12
    rcx = v3553;

    // 0x142a49793: mov r13, r12
    r13 = v3553;

    // 0x142a497a7: mov rdx, rax
    rdx = v3536;

    // 0x142a497c1: mov rax, rdi
    rax = v3544;

    // 0x142a497c4: mov r9, rdi
    r9 = v3544;

    // 0x142a497cb: xor rax, r13
    rax = v3611;

    // 0x142a497d2: mov rcx, rax
    rcx = v3635;

    // 0x142a497d9: mov r12, rax
    r12 = v3635;

    // 0x142a497ed: mov rdi, rdx
    rdi = v3600;

    // 0x142a49801: mov rax, r9
    rax = v3615;

    // 0x142a49804: xor rax, rdx
    rax = v3695;

    // 0x142a4980b: mov rcx, rax
    rcx = v3706;

    // 0x142a49812: mov r13, rax
    r13 = v3706;

    // 0x142a49843: mov r9, r14
    r9 = v3049;

    // 0x142a4984d: mov r14, r10
    r14 = v2969;

    // 0x142a49867: mov rdx, rsi
    rdx = v3125;

    // 0x142a4986a: xor rdx, rax
    rdx = t38;

    // 0x142a4986d: imul rdx, rax
    rdx = t39;

    // 0x142a49871: mov rcx, rdx
    rcx = v3829;

    // 0x142a49874: shr rcx, 0x3c
    rcx = t40;

    // 0x142a49878: mov r12, rdx
    r12 = v3829;

    // 0x142a4987b: shr r12, 0x20
    r12 = t41;

    // 0x142a4987f: shr r12, cl
    r12 = t42;

    // 0x142a49882: xor r12, rdx
    r12 = t43;

    // 0x142a49885: imul r12, rax
    r12 = t44;

    // 0x142a49893: mov rdx, rsi
    rdx = v3125;

    // 0x142a49896: xor rdx, rax
    rdx = t45;

    // 0x142a49899: imul rdx, rax
    rdx = t46;

    // 0x142a4989d: mov rcx, rdx
    rcx = v3880;

    // 0x142a498a0: shr rcx, 0x3c
    rcx = t47;

    // 0x142a498a4: mov r13, rdx
    r13 = v3880;

    // 0x142a498a7: shr r13, 0x20
    r13 = t48;

    // 0x142a498ab: shr r13, cl
    r13 = t49;

    // 0x142a498ae: xor r13, rdx
    r13 = t50;

    // 0x142a498b1: imul r13, rax
    r13 = t51;

    // 0x142a498b5: xor r13, r12
    r13 = t52;

    // 0x142a498c2: xor rdi, r13
    rdi = t53;

    // 0x142a498cf: mov rdx, rsi
    rdx = v3125;

    // 0x142a498d9: xor rdx, rax
    rdx = t54;

    // 0x142a498dc: imul rdx, rax
    rdx = t55;

    // 0x142a498e0: mov rcx, rdx
    rcx = v3958;

    // 0x142a498e3: shr rcx, 0x3c
    rcx = t56;

    // 0x142a498e7: mov r13, rdx
    r13 = v3958;

    // 0x142a498ea: shr r13, 0x20
    r13 = t57;

    // 0x142a498ee: shr r13, cl
    r13 = t58;

    // 0x142a498f1: xor r13, rdx
    r13 = t59;

    // 0x142a498f4: imul r13, rax
    r13 = t60;

    // 0x142a498f8: xor r13, r12
    r13 = t61;

    // 0x142a4990c: xor rsi, r8
    rsi = t62;

    // 0x142a4990f: imul rsi, r8
    rsi = t63;

    // 0x142a49913: mov rcx, rsi
    rcx = v4025;

    // 0x142a49916: shr rcx, 0x3c
    rcx = t64;

    // 0x142a4991a: mov rdx, rsi
    rdx = v4025;

    // 0x142a4991d: shr rdx, 0x20
    rdx = t65;

    // 0x142a49921: shr rdx, cl
    rdx = t66;

    // 0x142a4992e: xor rcx, r13
    rcx = t67;

    // 0x142a49931: or rcx, rdi
    rcx = t68;

    // 0x142a49934: xor rdx, rsi
    rdx = t69;

    // 0x142a49937: imul rdx, r8
    rdx = t70;

    // 0x142a4993b: xor rdx, r12
    rdx = t71;

    // 0x142a49948: xor rax, rdx
    rax = t72;

    // 0x142a49955: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3112;

    // 0x142a4995b: mov r8, r14
    r8 = v3793;

    // 0x142a49963: or rax, rcx
    rax = t73;

    // 0x142a49966: sete sil
    rsi = t74;

    // 0x142a4996a: or r11, qword ptr [rbp - 0x28]
    r11 = t75;

    // 0x142a4996e: mov r14, qword ptr [rbp - 0x10]
    r14 = v3385;

    // 0x142a49972: or r14, r11
    r14 = t76;

    // 0x142a49977: mov r11, rdi
    r11 = v4115;

    // 0x142a4998b: or rsi, rax
    rsi = v4180;

    // 0x142a49995: or r14, qword ptr [rbp - 0x50]
    r14 = v4153;

    // 0x142a499a3: or r14, rax
    r14 = v4211;

    // 0x142a499a6: or r14, rsi
    r14 = v4231;

    // 0x142a499a9: or r14, r10
    r14 = v4238;

    // 0x142a499b6: imul rax, r14
    rax = t77;

    // 0x142a499c8: add rcx, rax
    rcx = t78;

    // 0x142a499d5: imul rax, r14
    rax = t79;

    // 0x142a499e3: add rdx, rax
    rdx = t80;

    // 0x142a499e6: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x142a499ed: imul rcx, qword ptr [rax + 0xf8]
    rcx = t81;

    // 0x142a499fc: imul rdx, qword ptr [rax + 0x100]
    rdx = t82;

    // 0x142a49a0b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142a49a15: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x142a49a20: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142a49a2b: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x142a49a33: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x142a49a3a: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142a49a48: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142a49a64: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142a49a72: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142a49a7d: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142a49a95: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2948;

    // 0x142a49abd: mov r10, r8
    r10 = v4119;

    // 0x142a49acd: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2884;

    // 0x142a49aea: imul rsi, rdi
    rsi = t83;

    // 0x142a49af5: add rax, rsi
    rax = t84;

    // 0x142a49af8: mov r9, qword ptr [rbp - 0x98]
    r9 = v2805;

    // 0x142a49aff: sub rax, r9
    rax = t85;

    // 0x142a49b02: sub rax, rcx
    rax = v4536;

    // 0x142a49b08: add r14, rcx
    r14 = v4552;

    // 0x142a49b0f: add r14, rax
    r14 = v4560;

    // 0x142a49b43: mov r13, qword ptr [rbp - 0x38]
    r13 = v2867;

    // 0x142a49b47: imul rdi, r13
    rdi = v4619;

    // 0x142a49b68: mov r8, r12
    r8 = v4501;

    // 0x142a49b7e: mov r11, r10
    r11 = v4489;

    // 0x142a49b8a: mov r10, r9
    r10 = v4534;

    // 0x142a49b97: mov r9, rdx
    r9 = v4379;

    // 0x142a49b9e: mov rax, rdx
    rax = v4379;

    // 0x142a49ba4: mov rdx, rsi
    rdx = v4714;

    // 0x142a49bbd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3112;

    // 0x142a49bc6: imul rsi, rdx
    rsi = v4767;

    // 0x142a49bde: mov r15, r11
    r15 = v4686;

    // 0x142a49c04: imul rsi, r13
    rsi = v4840;

    // 0x142a49c18: mov r9, qword ptr [rbp - 0x40]
    r9 = v3049;

    // 0x142a49c20: add r10, rsi
    r10 = v4865;

    // 0x142a49c30: imul rax, rdx
    rax = v4903;

    // 0x142a49c48: sub r12, rax
    r12 = v4696;

    // 0x142a49c62: mov r8, qword ptr [rbp - 0x48]
    r8 = v4366;

    // 0x142a49c66: sub r8d, r9d
    r8 = t86;

    // 0x142a49c69: add r8d, 0x76c720fe
    r8 = t87;

    // 0x142a49c8e: add rdi, rax
    rdi = v4704;

    // 0x142a49c91: add rdi, rcx
    rdi = v5025;

    // 0x142a49c9b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3544;

    // 0x142a49c9f: mov rsi, rdi
    rsi = v5052;

    // 0x142a49cb0: mov rax, rsi
    rax = v5056;

    // 0x142a49cb6: mov rcx, rax
    rcx = v5067;

    // 0x142a49ccb: mov rdx, rdi
    rdx = v5052;

    // 0x142a49ce7: add rax, rcx
    rax = v5072;

    // 0x142a49cf6: lea r11, [rax + rsi]
    r11 = v5145;

    // 0x142a49cfd: add rsi, rsi
    rsi = v5149;

    // 0x142a49d00: mov rcx, r11
    rcx = v5147;

    // 0x142a49d03: sub r11, rsi
    r11 = v5147;

    // 0x142a49d09: mov rbx, rax
    rbx = v5129;

    // 0x142a49d1c: mov rsi, rax
    rsi = v5129;

    // 0x142a49d4d: mov rcx, rdi
    rcx = v5052;

    // 0x142a49d5e: mov rax, rcx
    rax = v5301;

    // 0x142a49d64: mov rsi, rax
    rsi = v5312;

    // 0x142a49d8c: add rax, rsi
    rax = v5317;

    // 0x142a49da3: add rsi, rsi
    rsi = v5382;

    // 0x142a49db0: lea r8, [rax + rdi]
    r8 = v5397;

    // 0x142a49db4: mov r9, r8
    r9 = v5399;

    // 0x142a49db7: sub r8, rsi
    r8 = v5399;

    // 0x142a49dba: mov rsi, rax
    rsi = v5354;

    // 0x142a49df4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4572;

    // 0x142a49e12: mov rax, rdx
    rax = v5522;

    // 0x142a49e1c: mov r13, qword ptr [rbp - 0x38]
    r13 = v2867;

    // 0x142a49e20: imul rax, r13
    rax = v5542;

    // 0x142a49e2e: mov r11, r15
    r11 = v4821;

    // 0x142a49e54: mov r8, rdx
    r8 = v5623;

    // 0x142a49e61: mov r12, qword ptr [rbp - 0x78]
    r12 = v4433;

    // 0x142a49e65: mov rdi, r12
    rdi = v5631;

    // 0x142a49e68: xor rdi, rsi
    rdi = t88;

    // 0x142a49e6b: imul rdi, rsi
    rdi = t89;

    // 0x142a49e6f: mov rcx, rdi
    rcx = v5642;

    // 0x142a49e72: shr rcx, 0x3c
    rcx = t90;

    // 0x142a49e76: mov rdx, rdi
    rdx = v5642;

    // 0x142a49e79: shr rdx, 0x20
    rdx = t91;

    // 0x142a49e7d: shr rdx, cl
    rdx = t92;

    // 0x142a49e83: add r8, rax
    r8 = v5671;

    // 0x142a49e8d: xor rdx, rdi
    rdx = t93;

    // 0x142a49e90: imul rdx, rsi
    rdx = t94;

    // 0x142a49e9e: mov rsi, r12
    rsi = v5631;

    // 0x142a49ea1: xor rsi, rax
    rsi = t95;

    // 0x142a49ea4: imul rsi, rax
    rsi = t96;

    // 0x142a49ea8: mov rcx, rsi
    rcx = v5720;

    // 0x142a49eab: shr rcx, 0x3c
    rcx = t97;

    // 0x142a49eaf: mov r8, rsi
    r8 = v5720;

    // 0x142a49eb2: shr r8, 0x20
    r8 = t98;

    // 0x142a49eb6: shr r8, cl
    r8 = t99;

    // 0x142a49ec3: mov r9, r12
    r9 = v5631;

    // 0x142a49ec6: xor r9, rdi
    r9 = t100;

    // 0x142a49ec9: imul r9, rdi
    r9 = t101;

    // 0x142a49ecd: mov rcx, r9
    rcx = v5760;

    // 0x142a49ed0: shr rcx, 0x3c
    rcx = t102;

    // 0x142a49ed4: mov rbx, r9
    rbx = v5760;

    // 0x142a49ed7: shr rbx, 0x20
    rbx = t103;

    // 0x142a49edb: shr rbx, cl
    rbx = t104;

    // 0x142a49ede: xor r8, rsi
    r8 = t105;

    // 0x142a49ee1: imul r8, rax
    r8 = t106;

    // 0x142a49ee5: xor rbx, r9
    rbx = t107;

    // 0x142a49ee8: imul rbx, rdi
    rbx = t108;

    // 0x142a49eec: xor rbx, rdx
    rbx = t109;

    // 0x142a49ef9: xor rdi, rbx
    rdi = t110;

    // 0x142a49f06: mov rsi, r12
    rsi = v5631;

    // 0x142a49f09: xor rsi, rax
    rsi = t111;

    // 0x142a49f0c: imul rsi, rax
    rsi = t112;

    // 0x142a49f10: mov rcx, rsi
    rcx = v5838;

    // 0x142a49f13: shr rcx, 0x3c
    rcx = t113;

    // 0x142a49f17: mov r9, rsi
    r9 = v5838;

    // 0x142a49f1a: shr r9, 0x20
    r9 = t114;

    // 0x142a49f1e: shr r9, cl
    r9 = t115;

    // 0x142a49f21: xor r9, rsi
    r9 = t116;

    // 0x142a49f24: imul r9, rax
    r9 = t117;

    // 0x142a49f28: xor r9, rdx
    r9 = t118;

    // 0x142a49f35: xor rcx, r9
    rcx = t119;

    // 0x142a49f38: xor r8, rdx
    r8 = t120;

    // 0x142a49f49: add rax, r8
    rax = t121;

    // 0x142a49f4e: or rcx, rdi
    rcx = t122;

    // 0x142a49f5b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4800;

    // 0x142a49f63: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4990;

    // 0x142a49f6f: sete sil
    rsi = t123;

    // 0x142a49f7d: mov rdi, r12
    rdi = v5631;

    // 0x142a49f80: xor rdi, r9
    rdi = t124;

    // 0x142a49f83: imul rdi, r9
    rdi = t125;

    // 0x142a49f87: mov rcx, rdi
    rcx = v5970;

    // 0x142a49f8a: shr rcx, 0x3c
    rcx = t126;

    // 0x142a49f8e: mov r10, rdi
    r10 = v5970;

    // 0x142a49f91: shr r10, 0x20
    r10 = t127;

    // 0x142a49f95: shr r10, cl
    r10 = t128;

    // 0x142a49fa2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3125;

    // 0x142a49fad: xor r10, rdi
    r10 = t129;

    // 0x142a49fb0: imul r10, r9
    r10 = t130;

    // 0x142a49fb4: xor r10, rdx
    r10 = t131;

    // 0x142a49fc9: sete cl
    rcx = t132;

    // 0x142a49fcc: and ecx, esi
    rcx = t133;

    // 0x142a49fce: mov rdx, rcx
    rdx = v6047;

    // 0x142a49fd5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3367;

    // 0x142a49fd9: or rcx, qword ptr [rbp - 0x70]
    rcx = t134;

    // 0x142a49fdd: imul rax, rdx
    rax = t135;

    // 0x142a49fe4: mov r14, r11
    r14 = v5569;

    // 0x142a49ff8: sub rdx, rax
    rdx = t136;

    // 0x142a49ffb: imul rdx, rsi
    rdx = v6104;

    // 0x142a4a002: or rcx, qword ptr [rbp - 0xb0]
    rcx = t137;

    // 0x142a4a009: sete r11b
    r11 = t138;

    // 0x142a4a017: mov r9, r8
    r9 = v6001;

    // 0x142a4a01a: mov r12, r8
    r12 = v6001;

    // 0x142a4a01d: xor r9, rsi
    r9 = t139;

    // 0x142a4a020: imul r9, rsi
    r9 = t140;

    // 0x142a4a024: mov rcx, r9
    rcx = v6145;

    // 0x142a4a027: shr rcx, 0x3c
    rcx = t141;

    // 0x142a4a02b: mov r8, r9
    r8 = v6145;

    // 0x142a4a02e: shr r8, 0x20
    r8 = t142;

    // 0x142a4a032: shr r8, cl
    r8 = t143;

    // 0x142a4a035: and r11d, r13d
    r11 = t144;

    // 0x142a4a038: xor r8, r9
    r8 = t145;

    // 0x142a4a03b: imul r8, rsi
    r8 = t146;

    // 0x142a4a03f: xor r8, qword ptr [rbp - 0x60]
    r8 = t147;

    // 0x142a4a047: add rdx, rax
    rdx = t148;

    // 0x142a4a04a: mov rcx, r8
    rcx = v6193;

    // 0x142a4a04d: sub rcx, rdx
    rcx = t149;

    // 0x142a4a05a: add rax, rcx
    rax = t150;

    // 0x142a4a05d: imul rax, r11
    rax = t151;

    // 0x142a4a065: add rax, rdx
    rax = t152;

    // 0x142a4a072: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3544;

    // 0x142a4a076: xor rsi, rdx
    rsi = v6262;

    // 0x142a4a07d: mov rcx, rsi
    rcx = v6273;

    // 0x142a4a084: mov r10, rsi
    r10 = v6273;

    // 0x142a4a0a6: sub rsi, rax
    rsi = t153;

    // 0x142a4a0b1: sub r10, rax
    r10 = t154;

    // 0x142a4a0b4: sub r10, rsi
    r10 = v6334;

    // 0x142a4a0c1: add r9, r10
    r9 = t155;

    // 0x142a4a0c4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4097;

    // 0x142a4a0d3: add rdx, rax
    rdx = v6254;

    // 0x142a4a0e0: sub r10, rdx
    r10 = t156;

    // 0x142a4a0f5: xor r12, rbx
    r12 = t157;

    // 0x142a4a0f8: imul r12, rbx
    r12 = t158;

    // 0x142a4a0fc: mov rcx, r12
    rcx = v6399;

    // 0x142a4a0ff: shr rcx, 0x3c
    rcx = t159;

    // 0x142a4a103: mov rdi, r12
    rdi = v6399;

    // 0x142a4a106: shr rdi, 0x20
    rdi = t160;

    // 0x142a4a10a: shr rdi, cl
    rdi = t161;

    // 0x142a4a10d: xor rdi, r12
    rdi = t162;

    // 0x142a4a110: imul rdi, rbx
    rdi = t163;

    // 0x142a4a114: xor rdi, qword ptr [rbp - 0x118]
    rdi = t164;

    // 0x142a4a122: mov rcx, rdi
    rcx = v6439;

    // 0x142a4a125: sub rcx, rax
    rcx = t165;

    // 0x142a4a128: sub rcx, rsi
    rcx = v6459;

    // 0x142a4a12b: sub rcx, r9
    rcx = v6467;

    // 0x142a4a12e: sub rcx, r10
    rcx = v6475;

    // 0x142a4a13b: add rax, rcx
    rax = t166;

    // 0x142a4a13e: add rdx, qword ptr [rbp - 0xd0]
    rdx = t167;

    // 0x142a4a145: add rdx, r10
    rdx = v6501;

    // 0x142a4a152: add rcx, rdx
    rcx = t168;

    // 0x142a4a15d: add rcx, rax
    rcx = v6519;

    // 0x142a4a16e: mov r10, r14
    r10 = v6082;

    // 0x142a4a17b: mov rax, qword ptr [rbp - 0x28]
    rax = v4379;

    // 0x142a4a183: mov r9, qword ptr [rbp - 0x108]
    r9 = v4340;

    // 0x142a4a18a: sub r9, r13
    r9 = t169;

    // 0x142a4a197: lea r12, [r9 + rsi]
    r12 = t170;

    // 0x142a4a19b: imul r12, qword ptr [rbp - 0x78]
    r12 = t171;

    // 0x142a4a1a0: sub rsi, r12
    rsi = t172;

    // 0x142a4a1a3: mov rdx, rsi
    rdx = v6594;

    // 0x142a4a1a6: sub rdx, rax
    rdx = t173;

    // 0x142a4a1a9: sub rdx, rcx
    rdx = t174;

    // 0x142a4a1ac: mov rax, qword ptr [rbp - 0xa8]
    rax = v4511;

    // 0x142a4a1b3: mov rcx, rax
    rcx = v6620;

    // 0x142a4a1b6: shr rcx, 0xc
    rcx = t175;

    // 0x142a4a1ba: mov r14, qword ptr [rbp - 0x100]
    r14 = v4394;

    // 0x142a4a1c1: lea rbx, [r14 + rcx]
    rbx = t176;

    // 0x142a4a1c5: or rcx, r14
    rcx = t177;

    // 0x142a4a1c8: mov rdi, rbx
    rdi = v6633;

    // 0x142a4a1cb: sub rbx, rcx
    rbx = t178;

    // 0x142a4a1ce: add rdx, qword ptr [rbp - 0x18]
    rdx = v6612;

    // 0x142a4a1d2: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6652;

    // 0x142a4a1d7: add r9, rsi
    r9 = t179;

    // 0x142a4a1da: sub r9, rdx
    r9 = t180;

    // 0x142a4a1dd: imul r9, r11
    r9 = t181;

    // 0x142a4a1e1: mov rcx, r8
    rcx = v6360;

    // 0x142a4a1e4: or rcx, qword ptr [rbp - 0xc8]
    rcx = v4218;

    // 0x142a4a1eb: mov r8, rcx
    r8 = v6686;

    // 0x142a4a1fb: mov r10, r15
    r10 = v5940;

    // 0x142a4a201: sub rsi, r13
    rsi = t182;

    // 0x142a4a204: add r10, rsi
    r10 = v6732;

    // 0x142a4a207: sub r10, rdx
    r10 = t183;

    // 0x142a4a20a: sub r10, r9
    r10 = t184;

    // 0x142a4a21b: mov r8, r14
    r8 = v6631;

    // 0x142a4a21e: and r8, r11
    r8 = t185;

    // 0x142a4a221: and rdi, r11
    rdi = t186;

    // 0x142a4a224: shr r14, 0x2a
    r14 = t187;

    // 0x142a4a228: shr rax, 0x36
    rax = t188;

    // 0x142a4a22c: mov ecx, r14d
    rcx = t189;

    // 0x142a4a22f: or ecx, eax
    rcx = t190;

    // 0x142a4a234: adc r14d, eax
    r14 = t191;

    // 0x142a4a237: and rbx, r11
    rbx = t192;

    // 0x142a4a23d: sbb r14d, ecx
    r14 = t193;

    // 0x142a4a24a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5033;

    // 0x142a4a251: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5679;

    // 0x142a4a25c: mov rcx, r14
    rcx = v6844;

    // 0x142a4a25f: shl rcx, 0x2a
    rcx = t194;

    // 0x142a4a263: add rcx, rbx
    rcx = t195;

    // 0x142a4a266: add rcx, rsi
    rcx = t196;

    // 0x142a4a269: add r12, r13
    r12 = t197;

    // 0x142a4a26c: sub rcx, rdx
    rcx = t198;

    // 0x142a4a26f: add r12, rdx
    r12 = t199;

    // 0x142a4a272: sub rcx, r9
    rcx = t200;

    // 0x142a4a275: add r12, r9
    r12 = t201;

    // 0x142a4a278: sub rcx, r10
    rcx = v6918;

    // 0x142a4a27b: add r12, r10
    r12 = v6926;

    // 0x142a4a288: add rax, r12
    rax = t202;

    // 0x142a4a28b: mov r8, qword ptr [rbp - 0x128]
    r8 = v4193;

    // 0x142a4a296: add rax, rcx
    rax = v6952;

    // 0x142a4a299: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x142a4a2a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6531;

    // 0x142a4a2b5: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6082;

    // 0x142a4a2d6: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4353;

    // 0x142a4a2dd: imul rcx, rsi
    rcx = t203;

    // 0x142a4a2e1: lea rdi, [rdx + rsi]
    rdi = t204;

    // 0x142a4a2e5: mov r9, qword ptr [rbp - 0x88]
    r9 = v3125;

    // 0x142a4a2ec: add r9, rdx
    r9 = t205;

    // 0x142a4a2ef: add rcx, rdx
    rcx = t206;

    // 0x142a4a2f5: mov rbx, r12
    rbx = v7002;

    // 0x142a4a2fa: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2835;

    // 0x142a4a308: or rsi, qword ptr [rbp - 0x68]
    rsi = v6175;

    // 0x142a4a30c: imul rdi, rsi
    rdi = t207;

    // 0x142a4a310: mov rdx, r9
    rdx = v7033;

    // 0x142a4a313: sub rdx, rdi
    rdx = t208;

    // 0x142a4a316: sub rcx, rdi
    rcx = t209;

    // 0x142a4a319: add rdi, rax
    rdi = t210;

    // 0x142a4a31c: mov r13, qword ptr [rbp - 0x60]
    r13 = v6686;

    // 0x142a4a324: sub rcx, rdx
    rcx = v7094;

    // 0x142a4a327: add rdi, rdx
    rdi = v7102;

    // 0x142a4a334: add rax, rdi
    rax = t211;

    // 0x142a4a33b: mov r12, r8
    r12 = v6960;

    // 0x142a4a33e: add rax, rcx
    rax = v7134;

    // 0x142a4a34f: imul rax, qword ptr [rbp - 0x10]
    rax = t212;

    // 0x142a4a35e: add rcx, rax
    rcx = t213;

    // 0x142a4a361: imul rcx, qword ptr [rbp - 0x48]
    rcx = t214;

    // 0x142a4a384: mov r10, qword ptr [rbp - 0x138]
    r10 = v4381;

    // 0x142a4a38b: lea rax, [rcx + r10]
    rax = v7217;

    // 0x142a4a38f: imul rax, rsi
    rax = t215;

    // 0x142a4a393: mov rdi, r15
    rdi = v5940;

    // 0x142a4a396: mov r14, qword ptr [rbp - 0x140]
    r14 = v4420;

    // 0x142a4a39d: or rdi, r14
    rdi = v7227;

    // 0x142a4a3a0: lea rsi, [r15 + r14]
    rsi = v7227;

    // 0x142a4a3a4: mov r8, rsi
    r8 = v7236;

    // 0x142a4a3b4: mov r9, r15
    r9 = v5940;

    // 0x142a4a3ba: and r8, rdi
    r8 = t216;

    // 0x142a4a3bd: shr r14, 0x22
    r14 = t217;

    // 0x142a4a3c8: or ebx, r14d
    rbx = t218;

    // 0x142a4a3ce: adc r15d, r14d
    r15 = t219;

    // 0x142a4a3d7: sbb r15d, ebx
    r15 = t220;

    // 0x142a4a3da: shl r15, 0x22
    r15 = t221;

    // 0x142a4a3de: add r15, rsi
    r15 = v7331;

    // 0x142a4a3eb: imul rdi, r10
    rdi = t222;

    // 0x142a4a3ef: sub rcx, rax
    rcx = t223;

    // 0x142a4a3f2: add r15, rcx
    r15 = t224;

    // 0x142a4a3f5: add rdi, rcx
    rdi = t225;

    // 0x142a4a409: sub rdi, r15
    rdi = v7368;

    // 0x142a4a40c: add rax, r14
    rax = v7221;

    // 0x142a4a40f: add rax, r15
    rax = v7398;

    // 0x142a4a416: mov r13, r12
    r13 = v7146;

    // 0x142a4a419: add rax, rdi
    rax = v7406;

    // 0x142a4a423: mov rax, qword ptr [rbp - 0x58]
    rax = v3544;

    // 0x142a4a427: mov r9, qword ptr [rbp - 0x80]
    r9 = v5319;

    // 0x142a4a432: mov r10, qword ptr [rbp - 0x78]
    r10 = v6047;

    // 0x142a4a436: imul rax, r10
    rax = t226;

    // 0x142a4a43a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5542;

    // 0x142a4a43e: sub rcx, rax
    rcx = t227;

    // 0x142a4a441: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6084;

    // 0x142a4a445: imul rcx, rdi
    rcx = v7470;

    // 0x142a4a449: add rcx, rax
    rcx = t228;

    // 0x142a4a44c: mov r15, rcx
    r15 = v7484;

    // 0x142a4a465: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4446;

    // 0x142a4a46c: mov rdx, rsi
    rdx = v7511;

    // 0x142a4a46f: mov al, byte ptr [rbp - 1]
    rax = t229;

    // 0x142a4a472: mov dl, al
    rdx = t230;

    // 0x142a4a474: sub rsi, rdx
    rsi = t231;

    // 0x142a4a481: mov rcx, r10
    rcx = v7462;

    // 0x142a4a484: imul r8, r10
    r8 = t232;

    // 0x142a4a492: imul rax, r10
    rax = t233;

    // 0x142a4a496: imul rcx, rsi
    rcx = t234;

    // 0x142a4a49a: sub r14, rdx
    r14 = t235;

    // 0x142a4a49d: add rdx, rcx
    rdx = t236;

    // 0x142a4a4a4: sub r14, rcx
    r14 = t237;

    // 0x142a4a4a7: imul r14, rdi
    r14 = v7572;

    // 0x142a4a4af: add rcx, r14
    rcx = t238;

    // 0x142a4a4b2: sub rsi, rcx
    rsi = t239;

    // 0x142a4a4b5: mov r14, rsi
    r14 = v7603;

    // 0x142a4a4b8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5894;

    // 0x142a4a4bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6193;

    // 0x142a4a4c0: sub rcx, rdx
    rcx = t240;

    // 0x142a4a4cd: add r11, rcx
    r11 = t241;

    // 0x142a4a4e1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6175;

    // 0x142a4a4e5: imul r11, rsi
    r11 = t242;

    // 0x142a4a4ed: sub rcx, rdx
    rcx = t243;

    // 0x142a4a4f0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4327;

    // 0x142a4a4f7: add rdx, r11
    rdx = t244;

    // 0x142a4a4fa: sub rcx, rdx
    rcx = t245;

    // 0x142a4a507: add rdx, rcx
    rdx = t246;

    // 0x142a4a518: add rdx, rax
    rdx = t247;

    // 0x142a4a51b: imul rdx, rdi
    rdx = v7707;

    // 0x142a4a526: sub rbx, r15
    rbx = t248;

    // 0x142a4a529: sub rbx, r9
    rbx = t249;

    // 0x142a4a52c: mov rcx, rsi
    rcx = v7644;

    // 0x142a4a52f: imul rbx, rsi
    rbx = t250;

    // 0x142a4a533: mov rdi, r14
    rdi = v7611;

    // 0x142a4a536: mov rsi, r14
    rsi = v7611;

    // 0x142a4a539: imul rdi, rcx
    rdi = t251;

    // 0x142a4a53d: sub rax, rdx
    rax = t252;

    // 0x142a4a54a: add r9, rax
    r9 = t253;

    // 0x142a4a54d: imul r9, rcx
    r9 = t254;

    // 0x142a4a551: sub rax, r9
    rax = t255;

    // 0x142a4a55e: add r14, rax
    r14 = t256;

    // 0x142a4a569: sub rax, r14
    rax = v7782;

    // 0x142a4a576: add r15, rax
    r15 = t257;

    // 0x142a4a581: sub rax, r15
    rax = v7804;

    // 0x142a4a58e: add r12, rax
    r12 = t258;

    // 0x142a4a5a7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5944;

    // 0x142a4a5ab: sub r10, qword ptr [rbp - 0x50]
    r10 = t259;

    // 0x142a4a5af: sub r10, qword ptr [rbp - 0x48]
    r10 = t260;

    // 0x142a4a5b3: sub r10, rdi
    r10 = t261;

    // 0x142a4a5b6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6686;

    // 0x142a4a5be: mov rcx, rsi
    rcx = v7754;

    // 0x142a4a5c1: sub rcx, rdi
    rcx = t262;

    // 0x142a4a5c4: sub rcx, r10
    rcx = v7888;

    // 0x142a4a5d2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7686;

    // 0x142a4a5e2: or r13, rdx
    r13 = v7880;

    // 0x142a4a5e5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7484;

    // 0x142a4a5e9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5319;

    // 0x142a4a5ed: add rcx, rsi
    rcx = t263;

    // 0x142a4a5f0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7443;

    // 0x142a4a5f4: sub rdx, rsi
    rdx = t264;

    // 0x142a4a5f7: add rcx, rbx
    rcx = t265;

    // 0x142a4a5fa: sub rdx, rbx
    rdx = t266;

    // 0x142a4a601: add rdx, rcx
    rdx = v7969;

    // 0x142a4a604: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x142a4a612: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4297;

    // 0x142a4a620: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4312;

    // 0x142a4a62e: add rax, qword ptr [rbp - 0xe8]
    rax = v4407;

    // 0x142a4a63c: mov rax, qword ptr [rbp - 0x50]
    rax = v7553;

    // 0x142a4a640: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7580;

    // 0x142a4a644: add rax, rdx
    rax = t267;

    // 0x142a4a647: add rax, rdi
    rax = t268;

    // 0x142a4a64a: add rax, r10
    rax = v8067;

    // 0x142a4a64d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7904;

    // 0x142a4a654: add rdx, rax
    rdx = v8075;

    // 0x142a4a65e: mov rdx, rcx
    rdx = v7997;

    // 0x142a4a661: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4327;

    // 0x142a4a668: mov r10, qword ptr [rbp - 0x40]
    r10 = v5894;

    // 0x142a4a66c: add r10, rcx
    r10 = t269;

    // 0x142a4a66f: add r10, r11
    r10 = t270;

    // 0x142a4a67c: add rax, r10
    rax = t271;

    // 0x142a4a67f: add rax, qword ptr [rbp - 0x10]
    rax = v8128;

    // 0x142a4a694: add rax, qword ptr [rbp - 0xb0]
    rax = t272;

    // 0x142a4a6a3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4379;

    // 0x142a4a6aa: mov rdi, rcx
    rdi = v8171;

    // 0x142a4a6ba: add rcx, rax
    rcx = v8183;

    // 0x142a4a6c4: add r8, rsi
    r8 = t273;

    // 0x142a4a6c7: add r8, qword ptr [rbp - 0x88]
    r8 = t274;

    // 0x142a4a6ce: add r8, r9
    r8 = t275;

    // 0x142a4a6d1: add r8, r14
    r8 = v8226;

    // 0x142a4a6d4: add r8, r15
    r8 = v8234;

    // 0x142a4a6d7: add r8, r12
    r8 = v8242;

    // 0x142a4a6e4: add rax, r8
    rax = t276;

    // 0x142a4a6e7: add rax, qword ptr [rbp - 0x38]
    rax = t277;

    // 0x142a4a6eb: mov r12, rdx
    r12 = v8104;

    // 0x142a4a6f5: pop rbp
    rbp = v2057;

    // 0x140419f1e: mov rsp, r12
    rsp = v8276;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6966;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7148;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7183;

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
    r9 = v7420;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7989;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8010;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8023;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8036;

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
    rdx = v8085;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140419f2e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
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
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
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

    // 0x14049afc8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141963814: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141963822: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141963837: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142a49506: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a4953a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2cd6d6839dcc857;

    // 0x142a49543: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x142a49553: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2cd6d6839dcc858;

    // 0x142a4955c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2867;

    // 0x142a49570: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2884;

    // 0x142a4958e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x142a49598: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2948;

    // 0x142a495b6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc01bb966f44639e5;

    // 0x142a495c9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc01bb966f44639e6;

    // 0x142a495e5: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3031;

    // 0x142a49606: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x80000000;

    // 0x142a49615: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x72a4c2e46ad54c24;

    // 0x142a4961b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3112;

    // 0x142a4965c: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142a4969b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t362;
    *(uint8_t*)0x7fff001fedc6 = t363;
    *(uint8_t*)0x7fff001fedc5 = t364;
    *(uint8_t*)0x7fff001fedc4 = t365;
    *(uint8_t*)0x7fff001fedc3 = t366;
    *(uint8_t*)0x7fff001fedc2 = t367;
    *(uint8_t*)0x7fff001fedc1 = t368;
    *(uint64_t*)0x7fff001fedc0 = v3258;

    // 0x142a496a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3276;

    // 0x142a496d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t369;
    *(uint8_t*)0x7fff001fedd6 = t370;
    *(uint8_t*)0x7fff001fedd5 = t371;
    *(uint8_t*)0x7fff001fedd4 = t372;
    *(uint8_t*)0x7fff001fedd3 = t373;
    *(uint8_t*)0x7fff001fedd2 = t374;
    *(uint8_t*)0x7fff001fedd1 = t375;
    *(uint64_t*)0x7fff001fedd0 = v3238;

    // 0x142a496e9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v3367;

    // 0x142a496f1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3385;

    // 0x142a49734: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t383;
    *(uint8_t*)0x7fff001fed86 = t384;
    *(uint8_t*)0x7fff001fed85 = t385;
    *(uint8_t*)0x7fff001fed84 = t386;
    *(uint8_t*)0x7fff001fed83 = t387;
    *(uint8_t*)0x7fff001fed82 = t388;
    *(uint8_t*)0x7fff001fed81 = t389;
    *(uint64_t*)0x7fff001fed80 = v3465;

    // 0x142a497c7: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3544;

    // 0x142a497f0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x37;
    *(uint8_t*)0x7fff001fed16 = 0x46;
    *(uint8_t*)0x7fff001fed15 = 0x62;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0xc5;
    *(uint8_t*)0x7fff001fed12 = 0x29;
    *(uint8_t*)0x7fff001fed11 = 0xb;
    *(uint64_t*)0x7fff001fed10 = v3600;

    // 0x142a49846: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x142a498d2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v3125;

    // 0x142a498fb: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v3865;

    // 0x142a4994e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4097;

    // 0x142a4997a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4160;

    // 0x142a49984: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4180;

    // 0x142a4998e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4193;

    // 0x142a4999c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4218;

    // 0x142a499ba: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v4245;

    // 0x142a499f5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t411;
    *(uint8_t*)0x7fff001fece6 = t412;
    *(uint8_t*)0x7fff001fece5 = t413;
    *(uint8_t*)0x7fff001fece4 = t414;
    *(uint8_t*)0x7fff001fece3 = t415;
    *(uint8_t*)0x7fff001fece2 = t416;
    *(uint8_t*)0x7fff001fece1 = t417;
    *(uint64_t*)0x7fff001fece0 = v4297;

    // 0x142a49a04: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t418;
    *(uint8_t*)0x7fff001fecee = t419;
    *(uint8_t*)0x7fff001feced = t420;
    *(uint8_t*)0x7fff001fecec = t421;
    *(uint8_t*)0x7fff001feceb = t422;
    *(uint8_t*)0x7fff001fecea = t423;
    *(uint8_t*)0x7fff001fece9 = t424;
    *(uint64_t*)0x7fff001fece8 = v4312;

    // 0x142a49a0e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x2f;
    *(uint8_t*)0x7fff001fed66 = 0xfc;
    *(uint8_t*)0x7fff001fed65 = 0xd4;
    *(uint8_t*)0x7fff001fed64 = 0xa4;
    *(uint8_t*)0x7fff001fed63 = 0x62;
    *(uint8_t*)0x7fff001fed62 = 0x6d;
    *(uint8_t*)0x7fff001fed61 = 0xd;
    *(uint64_t*)0x7fff001fed60 = v4327;

    // 0x142a49a19: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t425;
    *(uint8_t*)0x7fff001fed2e = t426;
    *(uint8_t*)0x7fff001fed2d = t427;
    *(uint8_t*)0x7fff001fed2c = t428;
    *(uint8_t*)0x7fff001fed2b = t429;
    *(uint8_t*)0x7fff001fed2a = t430;
    *(uint8_t*)0x7fff001fed29 = t431;
    *(uint64_t*)0x7fff001fed28 = v4340;

    // 0x142a49a24: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t432;
    *(uint8_t*)0x7fff001fed06 = t433;
    *(uint8_t*)0x7fff001fed05 = t434;
    *(uint8_t*)0x7fff001fed04 = t435;
    *(uint8_t*)0x7fff001fed03 = t436;
    *(uint8_t*)0x7fff001fed02 = t437;
    *(uint8_t*)0x7fff001fed01 = t438;
    *(uint64_t*)0x7fff001fed00 = v4353;

    // 0x142a49a2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t439;
    *(uint8_t*)0x7fff001fedee = t440;
    *(uint8_t*)0x7fff001feded = t441;
    *(uint8_t*)0x7fff001fedec = t442;
    *(uint8_t*)0x7fff001fedeb = t443;
    *(uint8_t*)0x7fff001fedea = t444;
    *(uint8_t*)0x7fff001fede9 = t445;
    *(uint64_t*)0x7fff001fede8 = v4366;

    // 0x142a49a41: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t446;
    *(uint8_t*)0x7fff001fecfe = t447;
    *(uint8_t*)0x7fff001fecfd = t448;
    *(uint8_t*)0x7fff001fecfc = t449;
    *(uint8_t*)0x7fff001fecfb = t450;
    *(uint8_t*)0x7fff001fecfa = t451;
    *(uint8_t*)0x7fff001fecf9 = t452;
    *(uint64_t*)0x7fff001fecf8 = v4381;

    // 0x142a49a4f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t453;
    *(uint8_t*)0x7fff001fed36 = t454;
    *(uint8_t*)0x7fff001fed35 = t455;
    *(uint8_t*)0x7fff001fed34 = t456;
    *(uint8_t*)0x7fff001fed33 = t457;
    *(uint8_t*)0x7fff001fed32 = t458;
    *(uint8_t*)0x7fff001fed31 = t459;
    *(uint64_t*)0x7fff001fed30 = v4394;

    // 0x142a49a5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4407;

    // 0x142a49a6b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t460;
    *(uint8_t*)0x7fff001fecf6 = t461;
    *(uint8_t*)0x7fff001fecf5 = t462;
    *(uint8_t*)0x7fff001fecf4 = t463;
    *(uint8_t*)0x7fff001fecf3 = t464;
    *(uint8_t*)0x7fff001fecf2 = t465;
    *(uint8_t*)0x7fff001fecf1 = t466;
    *(uint64_t*)0x7fff001fecf0 = v4420;

    // 0x142a49a79: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v4433;

    // 0x142a49a84: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t474;
    *(uint8_t*)0x7fff001fed76 = t475;
    *(uint8_t*)0x7fff001fed75 = t476;
    *(uint8_t*)0x7fff001fed74 = t477;
    *(uint8_t*)0x7fff001fed73 = t478;
    *(uint8_t*)0x7fff001fed72 = t479;
    *(uint8_t*)0x7fff001fed71 = t480;
    *(uint64_t*)0x7fff001fed70 = v4446;

    // 0x142a49a9c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a49aac: mov dword ptr [rax + r15], ecx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x142a49aee: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t481;
    *(uint8_t*)0x7fff001fed8e = t482;
    *(uint8_t*)0x7fff001fed8d = t483;
    *(uint8_t*)0x7fff001fed8c = t484;
    *(uint8_t*)0x7fff001fed8b = t485;
    *(uint8_t*)0x7fff001fed8a = t486;
    *(uint8_t*)0x7fff001fed89 = t487;
    *(uint64_t*)0x7fff001fed88 = v4511;

    // 0x142a49b12: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4572;

    // 0x142a49b9a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v4379;

    // 0x142a49bd0: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4800;

    // 0x142a49c66: sub r8d, r9d
    *(bytes<0>*)<sym> = t488;

    // 0x142a49c69: add r8d, 0x76c720fe
    *(bytes<0>*)<sym> = t489;

    // 0x142a49c7f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4990;

    // 0x142a49c94: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x8c;
    *(uint8_t*)0x7fff001fed9e = 0xca;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0x38;
    *(uint8_t*)0x7fff001fed9b = 0xa0;
    *(uint8_t*)0x7fff001fed9a = 0xf6;
    *(uint8_t*)0x7fff001fed99 = 0x23;
    *(uint64_t*)0x7fff001fed98 = v5033;

    // 0x142a49d33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a49d3b: cmp rcx, rsi
    *(bytes<0>*)<sym> = v5208;

    // 0x142a49ddc: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a49de5: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a49dfb: mov dword ptr [rax + rsi], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

    // 0x142a49e0b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x8;
    *(uint8_t*)0x7fff001fed96 = 0xb3;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0x33;
    *(uint8_t*)0x7fff001fed93 = 0x3f;
    *(uint8_t*)0x7fff001fed92 = 0x40;
    *(uint8_t*)0x7fff001fed91 = 0x5e;
    *(uint64_t*)0x7fff001fed90 = v5522;

    // 0x142a49e18: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5542;

    // 0x142a49e3b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x95;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x91;
    *(uint8_t*)0x7fff001fedb3 = 0xa7;
    *(uint8_t*)0x7fff001fedb2 = 0x60;
    *(uint8_t*)0x7fff001fedb1 = 0xd9;
    *(uint64_t*)0x7fff001fedb0 = v5319;

    // 0x142a49e86: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x8;
    *(uint8_t*)0x7fff001feda6 = 0xb3;
    *(uint8_t*)0x7fff001feda5 = 0xd6;
    *(uint8_t*)0x7fff001feda4 = 0x33;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0x5e;
    *(uint64_t*)0x7fff001feda0 = v5679;

    // 0x142a49f3b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v5894;

    // 0x142a49f6b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5944;

    // 0x142a49fa9: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001fed3f = t497;
    *(uint8_t*)0x7fff001fed3e = t498;
    *(uint8_t*)0x7fff001fed3d = t499;
    *(uint8_t*)0x7fff001fed3c = t500;
    *(uint8_t*)0x7fff001fed3b = t501;
    *(uint8_t*)0x7fff001fed3a = t502;
    *(uint8_t*)0x7fff001fed39 = t503;
    *(uint64_t*)0x7fff001fed38 = v6001;

    // 0x142a49fc1: cmp r10, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x142a49fcc: and ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x142a49fd1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t506;
    *(uint8_t*)0x7fff001fedbe = t507;
    *(uint8_t*)0x7fff001fedbd = t508;
    *(uint8_t*)0x7fff001fedbc = t509;
    *(uint8_t*)0x7fff001fedbb = t510;
    *(uint8_t*)0x7fff001fedba = t511;
    *(uint8_t*)0x7fff001fedb9 = t512;
    *(uint64_t*)0x7fff001fedb8 = v6047;

    // 0x142a49fea: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6084;

    // 0x142a4a035: and r11d, r13d
    *(bytes<0>*)<sym> = t513;

    // 0x142a4a043: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t514;
    *(uint8_t*)0x7fff001fee06 = t515;
    *(uint8_t*)0x7fff001fee05 = t516;
    *(uint8_t*)0x7fff001fee04 = t517;
    *(uint8_t*)0x7fff001fee03 = t518;
    *(uint8_t*)0x7fff001fee02 = t519;
    *(uint8_t*)0x7fff001fee01 = t520;
    *(uint64_t*)0x7fff001fee00 = v6193;

    // 0x142a4a061: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t521;
    *(uint8_t*)0x7fff001fedce = t522;
    *(uint8_t*)0x7fff001fedcd = t523;
    *(uint8_t*)0x7fff001fedcc = t524;
    *(uint8_t*)0x7fff001fedcb = t525;
    *(uint8_t*)0x7fff001fedca = t526;
    *(uint8_t*)0x7fff001fedc9 = t527;
    *(uint64_t*)0x7fff001fedc8 = v6175;

    // 0x142a4a11b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t528;
    *(uint8_t*)0x7fff001fed86 = t529;
    *(uint8_t*)0x7fff001fed85 = t530;
    *(uint8_t*)0x7fff001fed84 = t531;
    *(uint8_t*)0x7fff001fed83 = t532;
    *(uint8_t*)0x7fff001fed82 = t533;
    *(uint8_t*)0x7fff001fed81 = t534;
    *(uint64_t*)0x7fff001fed80 = v6439;

    // 0x142a4a160: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t535;
    *(uint8_t*)0x7fff001fedfe = t536;
    *(uint8_t*)0x7fff001fedfd = t537;
    *(uint8_t*)0x7fff001fedfc = t538;
    *(uint8_t*)0x7fff001fedfb = t539;
    *(uint8_t*)0x7fff001fedfa = t540;
    *(uint8_t*)0x7fff001fedf9 = t541;
    *(uint64_t*)0x7fff001fedf8 = v6531;

    // 0x142a4a171: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x56;
    *(uint8_t*)0x7fff001fed5e = 0x9;
    *(uint8_t*)0x7fff001fed5d = 0xf3;
    *(uint8_t*)0x7fff001fed5c = 0x70;
    *(uint8_t*)0x7fff001fed5b = 0xf9;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0xdb;
    *(uint64_t*)0x7fff001fed58 = v6082;

    // 0x142a4a1ee: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6686;

    // 0x142a4a22c: mov ecx, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x142a4a22f: or ecx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x142a4a231: cmp rdi, r8
    *(bytes<0>*)<sym> = t544;

    // 0x142a4a234: adc r14d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x142a4a23a: cmp rdi, rbx
    *(bytes<0>*)<sym> = t546;

    // 0x142a4a23d: sbb r14d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x142a4a258: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0xd6;
    *(uint8_t*)0x7fff001ff00c = 0x33;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x40;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v6856;

    // 0x142a4a2a4: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v6976;

    // 0x142a4a2a7: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v6966;

    // 0x142a4a341: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v7148;

    // 0x142a4a366: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t569;
    *(uint8_t*)0x7fff001fee96 = t570;
    *(uint8_t*)0x7fff001fee95 = t571;
    *(uint8_t*)0x7fff001fee94 = t572;
    *(uint8_t*)0x7fff001fee93 = t573;
    *(uint8_t*)0x7fff001fee92 = t574;
    *(uint8_t*)0x7fff001fee91 = t575;
    *(uint64_t*)0x7fff001fee90 = v7183;

    // 0x142a4a3c8: or ebx, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x142a4a3cb: cmp r8, r9
    *(bytes<0>*)<sym> = v7259;

    // 0x142a4a3ce: adc r15d, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x142a4a3d4: cmp r8, rsi
    *(bytes<0>*)<sym> = v7259;

    // 0x142a4a3d7: sbb r15d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x142a4a41c: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t579;
    *(uint8_t*)0x7fff001fef2e = t580;
    *(uint8_t*)0x7fff001fef2d = t581;
    *(uint8_t*)0x7fff001fef2c = t582;
    *(uint8_t*)0x7fff001fef2b = t583;
    *(uint8_t*)0x7fff001fef2a = t584;
    *(uint8_t*)0x7fff001fef29 = t585;
    *(uint64_t*)0x7fff001fef28 = v7420;

    // 0x142a4a42e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6a;
    *(uint8_t*)0x7fff001fedde = 0xc8;
    *(uint8_t*)0x7fff001feddd = 0x99;
    *(uint8_t*)0x7fff001feddc = 0x6e;
    *(uint8_t*)0x7fff001feddb = 0x58;
    *(uint8_t*)0x7fff001fedda = 0x9f;
    *(uint8_t*)0x7fff001fedd9 = 0x26;
    *(uint64_t*)0x7fff001fedd8 = v7443;

    // 0x142a4a44f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v7484;

    // 0x142a4a4a0: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v7553;

    // 0x142a4a4ab: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t600;
    *(uint8_t*)0x7fff001fedee = t601;
    *(uint8_t*)0x7fff001feded = t602;
    *(uint8_t*)0x7fff001fedec = t603;
    *(uint8_t*)0x7fff001fedeb = t604;
    *(uint8_t*)0x7fff001fedea = t605;
    *(uint8_t*)0x7fff001fede9 = t606;
    *(uint64_t*)0x7fff001fede8 = v7580;

    // 0x142a4a50a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t607;
    *(uint8_t*)0x7fff001fee26 = t608;
    *(uint8_t*)0x7fff001fee25 = t609;
    *(uint8_t*)0x7fff001fee24 = t610;
    *(uint8_t*)0x7fff001fee23 = t611;
    *(uint8_t*)0x7fff001fee22 = t612;
    *(uint8_t*)0x7fff001fee21 = t613;
    *(uint64_t*)0x7fff001fee20 = v7686;

    // 0x142a4a51f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t614;
    *(uint8_t*)0x7fff001fedae = t615;
    *(uint8_t*)0x7fff001fedad = t616;
    *(uint8_t*)0x7fff001fedac = t617;
    *(uint8_t*)0x7fff001fedab = t618;
    *(uint8_t*)0x7fff001fedaa = t619;
    *(uint8_t*)0x7fff001feda9 = t620;
    *(uint64_t*)0x7fff001feda8 = v7715;

    // 0x142a4a5cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7904;

    // 0x142a4a5da: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7921;

    // 0x142a4a60b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v7989;

    // 0x142a4a619: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v8010;

    // 0x142a4a627: mov qword ptr [rcx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t635;
    *(uint8_t*)0x7fff001fef46 = t636;
    *(uint8_t*)0x7fff001fef45 = t637;
    *(uint8_t*)0x7fff001fef44 = t638;
    *(uint8_t*)0x7fff001fef43 = t639;
    *(uint8_t*)0x7fff001fef42 = t640;
    *(uint8_t*)0x7fff001fef41 = t641;
    *(uint64_t*)0x7fff001fef40 = v8023;

    // 0x142a4a635: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8036;

    // 0x142a4a657: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t642;
    *(uint8_t*)0x7fff001fefb6 = t643;
    *(uint8_t*)0x7fff001fefb5 = t644;
    *(uint8_t*)0x7fff001fefb4 = t645;
    *(uint8_t*)0x7fff001fefb3 = t646;
    *(uint8_t*)0x7fff001fefb2 = t647;
    *(uint8_t*)0x7fff001fefb1 = t648;
    *(uint64_t*)0x7fff001fefb0 = v8085;

    // 0x142a4a683: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t649;
    *(uint8_t*)0x7fff001fefde = t650;
    *(uint8_t*)0x7fff001fefdd = t651;
    *(uint8_t*)0x7fff001fefdc = t652;
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint64_t*)0x7fff001fefd8 = v8136;

    // 0x142a4a6bd: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0xa;
    *(uint64_t*)0x7fff001fefe0 = v8191;

    // 0x140419f21: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140419f26;

    // 0x140419f2e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140419f32;

    // 0x8b3d6333f405e55: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t656;
    *(uint8_t*)0x8b3d6333f405e55 = t656;

    // 0x8b3d6333f405e57: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t657;
    *(uint8_t*)0x8b3d6333f405e55 = t657;

    // 0x8b3d6333f405e59: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t658;
    *(uint8_t*)0x8b3d6333f405e55 = t658;

    // 0x8b3d6333f405e5b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t659;
    *(uint8_t*)0x8b3d6333f405e55 = t659;

    // 0x8b3d6333f405e5d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t660;
    *(uint8_t*)0x8b3d6333f405e55 = t660;

    // 0x8b3d6333f405e5f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t661;
    *(uint8_t*)0x8b3d6333f405e55 = t661;

    // 0x8b3d6333f405e61: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t662;
    *(uint8_t*)0x8b3d6333f405e55 = t662;

    // 0x8b3d6333f405e63: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t663;
    *(uint8_t*)0x8b3d6333f405e55 = t663;

    // 0x8b3d6333f405e65: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t664;
    *(uint8_t*)0x8b3d6333f405e55 = t664;

    // 0x8b3d6333f405e67: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t665;
    *(uint8_t*)0x8b3d6333f405e55 = t665;

    // 0x8b3d6333f405e69: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t666;
    *(uint8_t*)0x8b3d6333f405e55 = t666;

    // 0x8b3d6333f405e6b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t667;
    *(uint8_t*)0x8b3d6333f405e55 = t667;

    // 0x8b3d6333f405e6d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t668;
    *(uint8_t*)0x8b3d6333f405e55 = t668;

    // 0x8b3d6333f405e6f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t669;
    *(uint8_t*)0x8b3d6333f405e55 = t669;

    // 0x8b3d6333f405e71: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t670;
    *(uint8_t*)0x8b3d6333f405e55 = t670;

    // 0x8b3d6333f405e73: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t671;
    *(uint8_t*)0x8b3d6333f405e55 = t671;

    // 0x8b3d6333f405e75: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t672;
    *(uint8_t*)0x8b3d6333f405e55 = t672;

    // 0x8b3d6333f405e77: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t673;
    *(uint8_t*)0x8b3d6333f405e55 = t673;

    // 0x8b3d6333f405e79: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t674;
    *(uint8_t*)0x8b3d6333f405e55 = t674;

    // 0x8b3d6333f405e7b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t675;
    *(uint8_t*)0x8b3d6333f405e55 = t675;

    // 0x8b3d6333f405e7d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t676;
    *(uint8_t*)0x8b3d6333f405e55 = t676;

    // 0x8b3d6333f405e7f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t677;
    *(uint8_t*)0x8b3d6333f405e55 = t677;

    // 0x8b3d6333f405e81: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t678;
    *(uint8_t*)0x8b3d6333f405e55 = t678;

    // 0x8b3d6333f405e83: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t679;
    *(uint8_t*)0x8b3d6333f405e55 = t679;

    // 0x8b3d6333f405e85: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t680;
    *(uint8_t*)0x8b3d6333f405e55 = t680;

    // 0x8b3d6333f405e87: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t681;
    *(uint8_t*)0x8b3d6333f405e55 = t681;

    // 0x8b3d6333f405e89: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t682;
    *(uint8_t*)0x8b3d6333f405e55 = t682;

    // 0x8b3d6333f405e8b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t683;
    *(uint8_t*)0x8b3d6333f405e55 = t683;

    // 0x8b3d6333f405e8d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t684;
    *(uint8_t*)0x8b3d6333f405e55 = t684;

    // 0x8b3d6333f405e8f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t685;
    *(uint8_t*)0x8b3d6333f405e55 = t685;

    // 0x8b3d6333f405e91: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t686;
    *(uint8_t*)0x8b3d6333f405e55 = t686;

    // 0x8b3d6333f405e93: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t687;
    *(uint8_t*)0x8b3d6333f405e55 = t687;

    // 0x8b3d6333f405e95: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t688;
    *(uint8_t*)0x8b3d6333f405e55 = t688;

    // 0x8b3d6333f405e97: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t689;
    *(uint8_t*)0x8b3d6333f405e55 = t689;

    // 0x8b3d6333f405e99: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t690;
    *(uint8_t*)0x8b3d6333f405e55 = t690;

    // 0x8b3d6333f405e9b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t691;
    *(uint8_t*)0x8b3d6333f405e55 = t691;

    // 0x8b3d6333f405e9d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t692;
    *(uint8_t*)0x8b3d6333f405e55 = t692;

    // 0x8b3d6333f405e9f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t693;
    *(uint8_t*)0x8b3d6333f405e55 = t693;

    // 0x8b3d6333f405ea1: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t694;
    *(uint8_t*)0x8b3d6333f405e55 = t694;

    // 0x8b3d6333f405ea3: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t695;
    *(uint8_t*)0x8b3d6333f405e55 = t695;

    // 0x8b3d6333f405ea5: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t696;
    *(uint8_t*)0x8b3d6333f405e55 = t696;

    // 0x8b3d6333f405ea7: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t697;
    *(uint8_t*)0x8b3d6333f405e55 = t697;

    // 0x8b3d6333f405ea9: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t698;
    *(uint8_t*)0x8b3d6333f405e55 = t698;
```
