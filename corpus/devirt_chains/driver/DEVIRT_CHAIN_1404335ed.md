# Devirtualized pseudocode — chain driver_1404335ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404335ed` |
| seed | `0xa081d0424fc85eca` |
| insns_emulated | `3650` |
| expected_insns | `1073` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ed86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6346 |
| stmts after lifting | 2404 |
| constant-only writes before fold | 1228 |
| constant-only writes after fold  | 1228 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 643 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032d534
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ed88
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
   t77 = (v4153 | v2835)
   t78 = (v4252 * v4245)
   t79 = (v4269 + v4254)
   t80 = (v4279 * v4245)
   t81 = (v4285 + v4281)
   t82 = (v4271 * v2053)
   t83 = (v4287 * v2055)
   t84 = (v4509 * v4340)
   t85 = (v4493 + v4511)
   t86 = (v4526 - v4534)
   t87 = (v4536 - v4505)
   t88 = zext<?>(v4966)
   t89 = zext<?>(v4975)
   t90 = (v5633 ^ v5629)
   t91 = (v5635 * v5629)
   t92 = (v5646 >> 0x3c)
   t93 = (v5655 >> 0x20)
   t94 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t95 = (v5664 ^ v5642)
   t96 = (v5698 * v5629)
   t97 = (v5711 ^ v5709)
   t98 = (v5713 * v5709)
   t99 = (v5724 >> 0x3c)
  t100 = (v5733 >> 0x20)
  t101 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t102 = (v5751 ^ v5749)
  t103 = (v5753 * v5749)
  t104 = (v5764 >> 0x3c)
  t105 = (v5773 >> 0x20)
  t106 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
  t107 = (v5742 ^ v5720)
  t108 = (v5789 * v5709)
  t109 = (v5782 ^ v5760)
  t110 = (v5800 * v5749)
  t111 = (v5807 ^ v5705)
  t112 = (v5818 ^ v5811)
  t113 = (v5829 ^ v5827)
  t114 = (v5831 * v5827)
  t115 = (v5842 >> 0x3c)
  t116 = (v5851 >> 0x20)
  t117 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t118 = (v5860 ^ v5838)
  t119 = (v5867 * v5827)
  t120 = (v5874 ^ v5705)
  t121 = (v5885 ^ v5878)
  t122 = (v5796 ^ v5705)
  t123 = (v5912 + v5894)
  t124 = (v5887 | v5820)
  t125 = concat(0x0, ((v5934 == 1) ? 0x1 : 0x0))
  t126 = (v5961 ^ v5959)
  t127 = (v5963 * v5959)
  t128 = (v5974 >> 0x3c)
  t129 = (v5983 >> 0x20)
  t130 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t131 = (v5992 ^ v5970)
  t132 = (v6014 * v5959)
  t133 = (v6021 ^ v5705)
  t134 = concat(0x0, ((v6040 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6046)
  t136 = (v6067 | v3258)
  t137 = (v5914 * v6054)
  t138 = (v6102 - v6076)
  t139 = (v6069 | v3465)
  t140 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t141 = (v6134 ^ v6132)
  t142 = (v6138 * v6132)
  t143 = (v6149 >> 0x3c)
  t144 = (v6158 >> 0x20)
  t145 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t146 = (v6167 ^ v6145)
  t147 = (v6181 * v6132)
  t148 = (v6188 ^ v3238)
  t149 = (v6218 - v6210)
  t150 = (v6228 + v6220)
  t151 = (v6319 - v6253)
  t152 = (v6312 - v6253)
  t153 = (v6349 + v6341)
  t154 = (v6375 - v6367)
  t155 = (v6136 ^ v6389)
  t156 = (v6391 * v6389)
  t157 = (v6402 >> 0x3c)
  t158 = (v6411 >> 0x20)
  t159 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
  t160 = (v6420 ^ v6398)
  t161 = (v6427 * v6389)
  t162 = (v6434 ^ v3865)
  t163 = (v6456 - v6253)
  t164 = (v6490 + v6482)
  t165 = (v6367 + v4327)
  t166 = (v6516 + v6508)
  t167 = (v6575 - v6573)
  t168 = (v6577 + v6585)
  t169 = (v6587 * v6047)
  t170 = (v6585 - v6589)
  t171 = (v6601 - v6571)
  t172 = (v6603 - v6564)
  t173 = (v6621 >> 0xc)
  t174 = (v6630 + v6623)
  t175 = (v6623 | v6630)
  t176 = (v6632 - v6634)
  t177 = (v6611 + v5944)
  t178 = (v6577 + v6593)
  t179 = (v6593 - v6573)
  t180 = (v6769 & v6767)
  t181 = (v6641 & v6767)
  t182 = (v6630 >> 0x2a)
  t183 = (v6619 >> 0x36)
  t184 = zext<?>(v6799)
  t185 = zext<?>(v6802)
  t186 = zext<?>(v6818)
  t187 = (v6643 & v6767)
  t188 = zext<?>(v6842)
  t189 = (v6868 << 0x2a)
  t190 = (v6870 + v6827)
  t191 = (v6877 + v6731)
  t192 = (v6589 + v6573)
  t193 = (v6949 + v6941)
  t194 = (v7020 * v7022)
  t195 = (v7012 + v7022)
  t196 = (v7030 + v7012)
  t197 = (v7024 + v7012)
  t198 = (v7083 - v7079)
  t199 = (v7040 - v7079)
  t200 = (v7079 + v7003)
  t201 = (v7131 + v7123)
  t202 = (v7166 * v4245)
  t203 = (v7172 + v7168)
  t204 = (v7174 * v4366)
  t205 = (v7208 + v7216)
  t206 = (v7224 | v7226)
  t207 = (v5940 + v7226)
  t208 = (v7235 - v7228)
  t209 = (v7237 & v7247)
  t210 = (v7226 >> 0x22)
  t211 = zext<?>(v7281)
  t212 = zext<?>(v7297)
  t213 = (v7239 & v7247)
  t214 = zext<?>(v7321)
  t215 = (v7322 << 0x22)
  t216 = (v7330 + v7306)
  t217 = (v7345 * v7216)
  t218 = (v7208 - v7220)
  t219 = (v7337 + v7351)
  t220 = (v7347 + v7351)
  t221 = (v7220 + v7377)
  t222 = (v7442 * v7461)
  t223 = (v7467 - v7463)
  t224 = concat(extract<63:8>(v7463), 0x0)
  t225 = concat(extract<63:8>(v7512), 0x0)
  t226 = (v7510 - v7516)
  t227 = (v7526 * v7461)
  t228 = (v7534 * v7461)
  t229 = (v7528 * v7518)
  t230 = (v7377 - v7516)
  t231 = (v7516 + v7540)
  t232 = (v7544 - v7540)
  t233 = (v7518 - v7594)
  t234 = (v7614 - v7612)
  t235 = (v7624 + v7616)
  t236 = (v7649 - v7612)
  t237 = (v7657 - v7667)
  t238 = (v7683 + v7675)
  t239 = (v7704 + v7536)
  t240 = (v7506 - v7491)
  t241 = (v7729 - v7440)
  t242 = (v7767 + v7759)
  t243 = (v7789 + v7781)
  t244 = (v7811 + v7803)
  t245 = (v7833 + v7825)
  t246 = (v7853 - v7552)
  t247 = (v7948 + v7946)
  t248 = (v7958 - v7946)
  t249 = (v8107 + v8105)
  t250 = (v8125 + v8117)
  t251 = (v8154 + v6438)
  t252 = (v7530 + v8168)
  t253 = (v8257 + v8249)
  t254 = (v8259 + v6530)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v3258)
  t340 = extract<55:48>(v3258)
  t341 = extract<47:40>(v3258)
  t342 = extract<39:32>(v3258)
  t343 = extract<31:24>(v3258)
  t344 = extract<23:16>(v3258)
  t345 = extract<15:8>(v3258)
  t346 = extract<63:56>(v3238)
  t347 = extract<55:48>(v3238)
  t348 = extract<47:40>(v3238)
  t349 = extract<39:32>(v3238)
  t350 = extract<31:24>(v3238)
  t351 = extract<23:16>(v3238)
  t352 = extract<15:8>(v3238)
  t353 = extract<63:56>(v3367)
  t354 = extract<55:48>(v3367)
  t355 = extract<47:40>(v3367)
  t356 = extract<39:32>(v3367)
  t357 = extract<31:24>(v3367)
  t358 = extract<23:16>(v3367)
  t359 = extract<15:8>(v3367)
  t360 = extract<63:56>(v3465)
  t361 = extract<55:48>(v3465)
  t362 = extract<47:40>(v3465)
  t363 = extract<39:32>(v3465)
  t364 = extract<31:24>(v3465)
  t365 = extract<23:16>(v3465)
  t366 = extract<15:8>(v3465)
  t367 = extract<63:56>(v3125)
  t368 = extract<55:48>(v3125)
  t369 = extract<47:40>(v3125)
  t370 = extract<39:32>(v3125)
  t371 = extract<31:24>(v3125)
  t372 = extract<23:16>(v3125)
  t373 = extract<15:8>(v3125)
  t374 = extract<63:56>(v3865)
  t375 = extract<55:48>(v3865)
  t376 = extract<47:40>(v3865)
  t377 = extract<39:32>(v3865)
  t378 = extract<31:24>(v3865)
  t379 = extract<23:16>(v3865)
  t380 = extract<15:8>(v3865)
  t381 = extract<63:56>(v4245)
  t382 = extract<55:48>(v4245)
  t383 = extract<47:40>(v4245)
  t384 = extract<39:32>(v4245)
  t385 = extract<31:24>(v4245)
  t386 = extract<23:16>(v4245)
  t387 = extract<15:8>(v4245)
  t388 = extract<63:56>(v4297)
  t389 = extract<55:48>(v4297)
  t390 = extract<47:40>(v4297)
  t391 = extract<39:32>(v4297)
  t392 = extract<31:24>(v4297)
  t393 = extract<23:16>(v4297)
  t394 = extract<15:8>(v4297)
  t395 = extract<63:56>(v4312)
  t396 = extract<55:48>(v4312)
  t397 = extract<47:40>(v4312)
  t398 = extract<39:32>(v4312)
  t399 = extract<31:24>(v4312)
  t400 = extract<23:16>(v4312)
  t401 = extract<15:8>(v4312)
  t402 = extract<63:56>(v4340)
  t403 = extract<55:48>(v4340)
  t404 = extract<47:40>(v4340)
  t405 = extract<39:32>(v4340)
  t406 = extract<31:24>(v4340)
  t407 = extract<23:16>(v4340)
  t408 = extract<15:8>(v4340)
  t409 = extract<63:56>(v4353)
  t410 = extract<55:48>(v4353)
  t411 = extract<47:40>(v4353)
  t412 = extract<39:32>(v4353)
  t413 = extract<31:24>(v4353)
  t414 = extract<23:16>(v4353)
  t415 = extract<15:8>(v4353)
  t416 = extract<63:56>(v4366)
  t417 = extract<55:48>(v4366)
  t418 = extract<47:40>(v4366)
  t419 = extract<39:32>(v4366)
  t420 = extract<31:24>(v4366)
  t421 = extract<23:16>(v4366)
  t422 = extract<15:8>(v4366)
  t423 = extract<63:56>(v4381)
  t424 = extract<55:48>(v4381)
  t425 = extract<47:40>(v4381)
  t426 = extract<39:32>(v4381)
  t427 = extract<31:24>(v4381)
  t428 = extract<23:16>(v4381)
  t429 = extract<15:8>(v4381)
  t430 = extract<63:56>(v4394)
  t431 = extract<55:48>(v4394)
  t432 = extract<47:40>(v4394)
  t433 = extract<39:32>(v4394)
  t434 = extract<31:24>(v4394)
  t435 = extract<23:16>(v4394)
  t436 = extract<15:8>(v4394)
  t437 = extract<63:56>(v4420)
  t438 = extract<55:48>(v4420)
  t439 = extract<47:40>(v4420)
  t440 = extract<39:32>(v4420)
  t441 = extract<31:24>(v4420)
  t442 = extract<23:16>(v4420)
  t443 = extract<15:8>(v4420)
  t444 = extract<63:56>(v4433)
  t445 = extract<55:48>(v4433)
  t446 = extract<47:40>(v4433)
  t447 = extract<39:32>(v4433)
  t448 = extract<31:24>(v4433)
  t449 = extract<23:16>(v4433)
  t450 = extract<15:8>(v4433)
  t451 = extract<63:56>(v4446)
  t452 = extract<55:48>(v4446)
  t453 = extract<47:40>(v4446)
  t454 = extract<39:32>(v4446)
  t455 = extract<31:24>(v4446)
  t456 = extract<23:16>(v4446)
  t457 = extract<15:8>(v4446)
  t458 = extract<63:56>(v4511)
  t459 = extract<55:48>(v4511)
  t460 = extract<47:40>(v4511)
  t461 = extract<39:32>(v4511)
  t462 = extract<31:24>(v4511)
  t463 = extract<23:16>(v4511)
  t464 = extract<15:8>(v4511)
  t465 = (extract<31:0>(v4964) - 0x285cc120)
  t466 = (v4966 + 0x76c720fe)
  t467 = extract<63:56>(v5894)
  t468 = extract<55:48>(v5894)
  t469 = extract<47:40>(v5894)
  t470 = extract<39:32>(v5894)
  t471 = extract<31:24>(v5894)
  t472 = extract<23:16>(v5894)
  t473 = extract<15:8>(v5894)
  t474 = extract<63:56>(v6001)
  t475 = extract<55:48>(v6001)
  t476 = extract<47:40>(v6001)
  t477 = extract<39:32>(v6001)
  t478 = extract<31:24>(v6001)
  t479 = extract<23:16>(v6001)
  t480 = extract<15:8>(v6001)
  t481 = (v6025 - v6032)
  t482 = (extract<31:0>(v6044) & extract<31:0>(v5957))
  t483 = extract<63:56>(v6047)
  t484 = extract<55:48>(v6047)
  t485 = extract<47:40>(v6047)
  t486 = extract<39:32>(v6047)
  t487 = extract<31:24>(v6046)
  t488 = extract<23:16>(v6046)
  t489 = extract<15:8>(v6046)
  t490 = extract<63:56>(v6192)
  t491 = extract<55:48>(v6192)
  t492 = extract<47:40>(v6192)
  t493 = extract<39:32>(v6192)
  t494 = extract<31:24>(v6192)
  t495 = extract<23:16>(v6192)
  t496 = extract<15:8>(v6192)
  t497 = extract<63:56>(v6438)
  t498 = extract<55:48>(v6438)
  t499 = extract<47:40>(v6438)
  t500 = extract<39:32>(v6438)
  t501 = extract<31:24>(v6438)
  t502 = extract<23:16>(v6438)
  t503 = extract<15:8>(v6438)
  t504 = extract<63:56>(v6530)
  t505 = extract<55:48>(v6530)
  t506 = extract<47:40>(v6530)
  t507 = extract<39:32>(v6530)
  t508 = extract<31:24>(v6530)
  t509 = extract<23:16>(v6530)
  t510 = extract<15:8>(v6530)
  t511 = extract<31:0>(v6785)
  t512 = (v6799 | extract<31:0>(v6792))
  t513 = (v6778 - v6771)
  t514 = ((extract<31:0>(v6785) + extract<31:0>(v6792)) + zext<?>(v6812))
  t515 = (v6778 - v6827)
  t516 = (v6818 - (v6802 + zext<?>(v6836)))
  t517 = extract<63:56>(v6975)
  t518 = extract<55:48>(v6975)
  t519 = extract<47:40>(v6975)
  t520 = extract<39:32>(v6975)
  t521 = extract<31:24>(v6975)
  t522 = extract<23:16>(v6975)
  t523 = extract<15:8>(v6975)
  t524 = extract<63:56>(v6965)
  t525 = extract<55:48>(v6965)
  t526 = extract<47:40>(v6965)
  t527 = extract<39:32>(v6965)
  t528 = extract<31:24>(v6965)
  t529 = extract<23:16>(v6965)
  t530 = extract<15:8>(v6965)
  t531 = extract<63:56>(v7147)
  t532 = extract<55:48>(v7147)
  t533 = extract<47:40>(v7147)
  t534 = extract<39:32>(v7147)
  t535 = extract<31:24>(v7147)
  t536 = extract<23:16>(v7147)
  t537 = extract<15:8>(v7147)
  t538 = extract<63:56>(v7182)
  t539 = extract<55:48>(v7182)
  t540 = extract<47:40>(v7182)
  t541 = extract<39:32>(v7182)
  t542 = extract<31:24>(v7182)
  t543 = extract<23:16>(v7182)
  t544 = extract<15:8>(v7182)
  t545 = extract<31:0>(v7265)
  t546 = (v7258 - v7251)
  t547 = (extract<31:0>(v7265) + zext<?>(v7291))
  t548 = (v7258 - v7306)
  t549 = (v7297 - (v7281 + zext<?>(v7315)))
  t550 = extract<63:56>(v7419)
  t551 = extract<55:48>(v7419)
  t552 = extract<47:40>(v7419)
  t553 = extract<39:32>(v7419)
  t554 = extract<31:24>(v7419)
  t555 = extract<23:16>(v7419)
  t556 = extract<15:8>(v7419)
  t557 = extract<63:56>(v7483)
  t558 = extract<55:48>(v7483)
  t559 = extract<47:40>(v7483)
  t560 = extract<39:32>(v7483)
  t561 = extract<31:24>(v7483)
  t562 = extract<23:16>(v7483)
  t563 = extract<15:8>(v7483)
  t564 = extract<63:56>(v7552)
  t565 = extract<55:48>(v7552)
  t566 = extract<47:40>(v7552)
  t567 = extract<39:32>(v7552)
  t568 = extract<31:24>(v7552)
  t569 = extract<23:16>(v7552)
  t570 = extract<15:8>(v7552)
  t571 = extract<63:56>(v7685)
  t572 = extract<55:48>(v7685)
  t573 = extract<47:40>(v7685)
  t574 = extract<39:32>(v7685)
  t575 = extract<31:24>(v7685)
  t576 = extract<23:16>(v7685)
  t577 = extract<15:8>(v7685)
  t578 = extract<63:56>(v7988)
  t579 = extract<55:48>(v7988)
  t580 = extract<47:40>(v7988)
  t581 = extract<39:32>(v7988)
  t582 = extract<31:24>(v7988)
  t583 = extract<23:16>(v7988)
  t584 = extract<15:8>(v7988)
  t585 = extract<63:56>(v8009)
  t586 = extract<55:48>(v8009)
  t587 = extract<47:40>(v8009)
  t588 = extract<39:32>(v8009)
  t589 = extract<31:24>(v8009)
  t590 = extract<23:16>(v8009)
  t591 = extract<15:8>(v8009)
  t592 = extract<63:56>(v8022)
  t593 = extract<55:48>(v8022)
  t594 = extract<47:40>(v8022)
  t595 = extract<39:32>(v8022)
  t596 = extract<31:24>(v8022)
  t597 = extract<23:16>(v8022)
  t598 = extract<15:8>(v8022)
  t599 = extract<63:56>(v8084)
  t600 = extract<55:48>(v8084)
  t601 = extract<47:40>(v8084)
  t602 = extract<39:32>(v8084)
  t603 = extract<31:24>(v8084)
  t604 = extract<23:16>(v8084)
  t605 = extract<15:8>(v8084)
  t606 = extract<63:56>(v8135)
  t607 = extract<55:48>(v8135)
  t608 = extract<47:40>(v8135)
  t609 = extract<39:32>(v8135)
  t610 = extract<31:24>(v8135)
  t611 = extract<23:16>(v8135)
  t612 = extract<15:8>(v8135)
  t613 = extract<7:0>(v8335)
  t614 = (0x2 * extract<7:0>(v8335))
  t615 = (0x3 * extract<7:0>(v8335))
  t616 = (0x4 * extract<7:0>(v8335))
  t617 = (0x5 * extract<7:0>(v8335))
  t618 = (0x6 * extract<7:0>(v8335))
  t619 = (0x7 * extract<7:0>(v8335))
  t620 = (0x8 * extract<7:0>(v8335))
  t621 = (0x9 * extract<7:0>(v8335))
  t622 = (0xa * extract<7:0>(v8335))
  t623 = (0xb * extract<7:0>(v8335))
  t624 = (0xc * extract<7:0>(v8335))
  t625 = (0xd * extract<7:0>(v8335))
  t626 = (0xe * extract<7:0>(v8335))
  t627 = (0xf * extract<7:0>(v8335))
  t628 = (0x10 * extract<7:0>(v8335))
  t629 = (0x11 * extract<7:0>(v8335))
  t630 = (0x12 * extract<7:0>(v8335))
  t631 = (0x13 * extract<7:0>(v8335))
  t632 = (0x14 * extract<7:0>(v8335))
  t633 = (0x15 * extract<7:0>(v8335))
  t634 = (0x16 * extract<7:0>(v8335))
  t635 = (0x17 * extract<7:0>(v8335))
  t636 = (0x18 * extract<7:0>(v8335))
  t637 = (0x19 * extract<7:0>(v8335))
  t638 = (0x1a * extract<7:0>(v8335))
  t639 = (0x1b * extract<7:0>(v8335))
  t640 = (0x1c * extract<7:0>(v8335))
  t641 = (0x1d * extract<7:0>(v8335))
  t642 = (0x1e * extract<7:0>(v8335))
  t643 = (0x1f * extract<7:0>(v8335))
  t644 = (0x20 * extract<7:0>(v8335))
  t645 = (0x21 * extract<7:0>(v8335))
  t646 = (0x22 * extract<7:0>(v8335))
  t647 = (0x23 * extract<7:0>(v8335))
  t648 = (0x24 * extract<7:0>(v8335))
  t649 = (0x25 * extract<7:0>(v8335))
  t650 = (0x26 * extract<7:0>(v8335))
  t651 = (0x27 * extract<7:0>(v8335))
  t652 = (0x28 * extract<7:0>(v8335))
  t653 = (0x29 * extract<7:0>(v8335))
  t654 = (0x2a * extract<7:0>(v8335))
  t655 = (0x2b * extract<7:0>(v8335))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14278b694: mov rax, qword ptr [r12]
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

    // 0x142a49595: add r10, rsi
    r10 = v2929;

    // 0x142a495a6: mov r10, rdx
    r10 = v2807;

    // 0x142a495cf: mov rcx, r8
    rcx = v2894;

    // 0x142a495e2: or rdi, rax
    rdi = v2837;

    // 0x142a495ec: mov r14, rax
    r14 = v3009;

    // 0x142a495ef: imul rsi, rdi
    rsi = v3023;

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
    r14 = t77;

    // 0x142a499a3: or r14, rax
    r14 = v4211;

    // 0x142a499a6: or r14, rsi
    r14 = v4231;

    // 0x142a499a9: or r14, r10
    r14 = v4238;

    // 0x142a499b6: imul rax, r14
    rax = t78;

    // 0x142a499c8: add rcx, rax
    rcx = t79;

    // 0x142a499d5: imul rax, r14
    rax = t80;

    // 0x142a499e3: add rdx, rax
    rdx = t81;

    // 0x142a499e6: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x142a499ed: imul rcx, qword ptr [rax + 0xf8]
    rcx = t82;

    // 0x142a499fc: imul rdx, qword ptr [rax + 0x100]
    rdx = t83;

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

    // 0x142a49ad8: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v4503;

    // 0x142a49aea: imul rsi, rdi
    rsi = t84;

    // 0x142a49af5: add rax, rsi
    rax = t85;

    // 0x142a49af8: mov r9, qword ptr [rbp - 0x98]
    r9 = v2805;

    // 0x142a49aff: sub rax, r9
    rax = t86;

    // 0x142a49b02: sub rax, rcx
    rax = t87;

    // 0x142a49b0f: add r14, rax
    r14 = v4560;

    // 0x142a49b43: mov r13, qword ptr [rbp - 0x38]
    r13 = v2867;

    // 0x142a49b4b: add rdi, rax
    rdi = v4593;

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

    // 0x142a49c08: sub rax, rsi
    rax = v4857;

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
    r8 = t88;

    // 0x142a49c69: add r8d, 0x76c720fe
    r8 = t89;

    // 0x142a49c74: lea rsi, [r10 + rbp]
    rsi = v2795;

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

    // 0x142a49e2e: mov r11, r15
    r11 = v4821;

    // 0x142a49e3f: sub rcx, rax
    rcx = v5586;

    // 0x142a49e54: mov r8, rdx
    r8 = v5623;

    // 0x142a49e61: mov r12, qword ptr [rbp - 0x78]
    r12 = v4433;

    // 0x142a49e65: mov rdi, r12
    rdi = v5631;

    // 0x142a49e68: xor rdi, rsi
    rdi = t90;

    // 0x142a49e6b: imul rdi, rsi
    rdi = t91;

    // 0x142a49e6f: mov rcx, rdi
    rcx = v5642;

    // 0x142a49e72: shr rcx, 0x3c
    rcx = t92;

    // 0x142a49e76: mov rdx, rdi
    rdx = v5642;

    // 0x142a49e79: shr rdx, 0x20
    rdx = t93;

    // 0x142a49e7d: shr rdx, cl
    rdx = t94;

    // 0x142a49e80: add rax, rbx
    rax = v5319;

    // 0x142a49e83: add r8, rax
    r8 = v5671;

    // 0x142a49e8d: xor rdx, rdi
    rdx = t95;

    // 0x142a49e90: imul rdx, rsi
    rdx = t96;

    // 0x142a49e9e: mov rsi, r12
    rsi = v5631;

    // 0x142a49ea1: xor rsi, rax
    rsi = t97;

    // 0x142a49ea4: imul rsi, rax
    rsi = t98;

    // 0x142a49ea8: mov rcx, rsi
    rcx = v5720;

    // 0x142a49eab: shr rcx, 0x3c
    rcx = t99;

    // 0x142a49eaf: mov r8, rsi
    r8 = v5720;

    // 0x142a49eb2: shr r8, 0x20
    r8 = t100;

    // 0x142a49eb6: shr r8, cl
    r8 = t101;

    // 0x142a49ec3: mov r9, r12
    r9 = v5631;

    // 0x142a49ec6: xor r9, rdi
    r9 = t102;

    // 0x142a49ec9: imul r9, rdi
    r9 = t103;

    // 0x142a49ecd: mov rcx, r9
    rcx = v5760;

    // 0x142a49ed0: shr rcx, 0x3c
    rcx = t104;

    // 0x142a49ed4: mov rbx, r9
    rbx = v5760;

    // 0x142a49ed7: shr rbx, 0x20
    rbx = t105;

    // 0x142a49edb: shr rbx, cl
    rbx = t106;

    // 0x142a49ede: xor r8, rsi
    r8 = t107;

    // 0x142a49ee1: imul r8, rax
    r8 = t108;

    // 0x142a49ee5: xor rbx, r9
    rbx = t109;

    // 0x142a49ee8: imul rbx, rdi
    rbx = t110;

    // 0x142a49eec: xor rbx, rdx
    rbx = t111;

    // 0x142a49ef9: xor rdi, rbx
    rdi = t112;

    // 0x142a49f06: mov rsi, r12
    rsi = v5631;

    // 0x142a49f09: xor rsi, rax
    rsi = t113;

    // 0x142a49f0c: imul rsi, rax
    rsi = t114;

    // 0x142a49f10: mov rcx, rsi
    rcx = v5838;

    // 0x142a49f13: shr rcx, 0x3c
    rcx = t115;

    // 0x142a49f17: mov r9, rsi
    r9 = v5838;

    // 0x142a49f1a: shr r9, 0x20
    r9 = t116;

    // 0x142a49f1e: shr r9, cl
    r9 = t117;

    // 0x142a49f21: xor r9, rsi
    r9 = t118;

    // 0x142a49f24: imul r9, rax
    r9 = t119;

    // 0x142a49f28: xor r9, rdx
    r9 = t120;

    // 0x142a49f35: xor rcx, r9
    rcx = t121;

    // 0x142a49f38: xor r8, rdx
    r8 = t122;

    // 0x142a49f49: add rax, r8
    rax = t123;

    // 0x142a49f4e: or rcx, rdi
    rcx = t124;

    // 0x142a49f5b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4800;

    // 0x142a49f63: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4990;

    // 0x142a49f6f: sete sil
    rsi = t125;

    // 0x142a49f7d: mov rdi, r12
    rdi = v5631;

    // 0x142a49f80: xor rdi, r9
    rdi = t126;

    // 0x142a49f83: imul rdi, r9
    rdi = t127;

    // 0x142a49f87: mov rcx, rdi
    rcx = v5970;

    // 0x142a49f8a: shr rcx, 0x3c
    rcx = t128;

    // 0x142a49f8e: mov r10, rdi
    r10 = v5970;

    // 0x142a49f91: shr r10, 0x20
    r10 = t129;

    // 0x142a49f95: shr r10, cl
    r10 = t130;

    // 0x142a49fa2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3125;

    // 0x142a49fad: xor r10, rdi
    r10 = t131;

    // 0x142a49fb0: imul r10, r9
    r10 = t132;

    // 0x142a49fb4: xor r10, rdx
    r10 = t133;

    // 0x142a49fc9: sete cl
    rcx = t134;

    // 0x142a49fcc: and ecx, esi
    rcx = t135;

    // 0x142a49fce: mov rdx, rcx
    rdx = v6047;

    // 0x142a49fd5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3367;

    // 0x142a49fd9: or rcx, qword ptr [rbp - 0x70]
    rcx = t136;

    // 0x142a49fdd: imul rax, rdx
    rax = t137;

    // 0x142a49fe4: mov r14, r11
    r14 = v5569;

    // 0x142a49ff8: sub rdx, rax
    rdx = t138;

    // 0x142a4a002: or rcx, qword ptr [rbp - 0xb0]
    rcx = t139;

    // 0x142a4a009: sete r11b
    r11 = t140;

    // 0x142a4a017: mov r9, r8
    r9 = v6001;

    // 0x142a4a01a: mov r12, r8
    r12 = v6001;

    // 0x142a4a01d: xor r9, rsi
    r9 = t141;

    // 0x142a4a020: imul r9, rsi
    r9 = t142;

    // 0x142a4a024: mov rcx, r9
    rcx = v6145;

    // 0x142a4a027: shr rcx, 0x3c
    rcx = t143;

    // 0x142a4a02b: mov r8, r9
    r8 = v6145;

    // 0x142a4a02e: shr r8, 0x20
    r8 = t144;

    // 0x142a4a032: shr r8, cl
    r8 = t145;

    // 0x142a4a038: xor r8, r9
    r8 = t146;

    // 0x142a4a03b: imul r8, rsi
    r8 = t147;

    // 0x142a4a03f: xor r8, qword ptr [rbp - 0x60]
    r8 = t148;

    // 0x142a4a047: add rdx, rax
    rdx = v6076;

    // 0x142a4a04a: mov rcx, r8
    rcx = v6192;

    // 0x142a4a04d: sub rcx, rdx
    rcx = t149;

    // 0x142a4a05a: add rax, rcx
    rax = t150;

    // 0x142a4a065: add rax, rdx
    rax = v6210;

    // 0x142a4a072: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3544;

    // 0x142a4a076: xor rsi, rdx
    rsi = v6261;

    // 0x142a4a07d: mov rcx, rsi
    rcx = v6272;

    // 0x142a4a084: mov r10, rsi
    r10 = v6272;

    // 0x142a4a0a6: sub rsi, rax
    rsi = t151;

    // 0x142a4a0b1: sub r10, rax
    r10 = t152;

    // 0x142a4a0b4: sub r10, rsi
    r10 = v6333;

    // 0x142a4a0c1: add r9, r10
    r9 = t153;

    // 0x142a4a0c4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4097;

    // 0x142a4a0d3: add rdx, rax
    rdx = v6253;

    // 0x142a4a0e0: sub r10, rdx
    r10 = t154;

    // 0x142a4a0f5: xor r12, rbx
    r12 = t155;

    // 0x142a4a0f8: imul r12, rbx
    r12 = t156;

    // 0x142a4a0fc: mov rcx, r12
    rcx = v6398;

    // 0x142a4a0ff: shr rcx, 0x3c
    rcx = t157;

    // 0x142a4a103: mov rdi, r12
    rdi = v6398;

    // 0x142a4a106: shr rdi, 0x20
    rdi = t158;

    // 0x142a4a10a: shr rdi, cl
    rdi = t159;

    // 0x142a4a10d: xor rdi, r12
    rdi = t160;

    // 0x142a4a110: imul rdi, rbx
    rdi = t161;

    // 0x142a4a114: xor rdi, qword ptr [rbp - 0x118]
    rdi = t162;

    // 0x142a4a122: mov rcx, rdi
    rcx = v6438;

    // 0x142a4a125: sub rcx, rax
    rcx = t163;

    // 0x142a4a128: sub rcx, rsi
    rcx = v6458;

    // 0x142a4a12b: sub rcx, r9
    rcx = v6466;

    // 0x142a4a12e: sub rcx, r10
    rcx = v6474;

    // 0x142a4a13b: add rax, rcx
    rax = t164;

    // 0x142a4a13e: add rdx, qword ptr [rbp - 0xd0]
    rdx = t165;

    // 0x142a4a145: add rdx, r10
    rdx = v6500;

    // 0x142a4a152: add rcx, rdx
    rcx = t166;

    // 0x142a4a15d: add rcx, rax
    rcx = v6518;

    // 0x142a4a16e: mov r10, r14
    r10 = v6082;

    // 0x142a4a17b: mov rax, qword ptr [rbp - 0x28]
    rax = v4379;

    // 0x142a4a183: mov r9, qword ptr [rbp - 0x108]
    r9 = v4340;

    // 0x142a4a18a: sub r9, r13
    r9 = t167;

    // 0x142a4a197: lea r12, [r9 + rsi]
    r12 = t168;

    // 0x142a4a19b: imul r12, qword ptr [rbp - 0x78]
    r12 = t169;

    // 0x142a4a1a0: sub rsi, r12
    rsi = t170;

    // 0x142a4a1a3: mov rdx, rsi
    rdx = v6593;

    // 0x142a4a1a6: sub rdx, rax
    rdx = t171;

    // 0x142a4a1a9: sub rdx, rcx
    rdx = t172;

    // 0x142a4a1ac: mov rax, qword ptr [rbp - 0xa8]
    rax = v4511;

    // 0x142a4a1b3: mov rcx, rax
    rcx = v6619;

    // 0x142a4a1b6: shr rcx, 0xc
    rcx = t173;

    // 0x142a4a1ba: mov r14, qword ptr [rbp - 0x100]
    r14 = v4394;

    // 0x142a4a1c1: lea rbx, [r14 + rcx]
    rbx = t174;

    // 0x142a4a1c5: or rcx, r14
    rcx = t175;

    // 0x142a4a1c8: mov rdi, rbx
    rdi = v6632;

    // 0x142a4a1cb: sub rbx, rcx
    rbx = t176;

    // 0x142a4a1ce: add rdx, qword ptr [rbp - 0x18]
    rdx = t177;

    // 0x142a4a1d7: add r9, rsi
    r9 = t178;

    // 0x142a4a1da: sub r9, rdx
    r9 = v6663;

    // 0x142a4a1e1: mov rcx, r8
    rcx = v6359;

    // 0x142a4a1e4: or rcx, qword ptr [rbp - 0xc8]
    rcx = v4218;

    // 0x142a4a1eb: mov r8, rcx
    r8 = v6685;

    // 0x142a4a1fb: mov r10, r15
    r10 = v5940;

    // 0x142a4a201: sub rsi, r13
    rsi = t179;

    // 0x142a4a204: add r10, rsi
    r10 = v6731;

    // 0x142a4a207: sub r10, rdx
    r10 = v6739;

    // 0x142a4a20a: sub r10, r9
    r10 = v6747;

    // 0x142a4a21b: mov r8, r14
    r8 = v6630;

    // 0x142a4a21e: and r8, r11
    r8 = t180;

    // 0x142a4a221: and rdi, r11
    rdi = t181;

    // 0x142a4a224: shr r14, 0x2a
    r14 = t182;

    // 0x142a4a228: shr rax, 0x36
    rax = t183;

    // 0x142a4a22c: mov ecx, r14d
    rcx = t184;

    // 0x142a4a22f: or ecx, eax
    rcx = t185;

    // 0x142a4a234: adc r14d, eax
    r14 = t186;

    // 0x142a4a237: and rbx, r11
    rbx = t187;

    // 0x142a4a23d: sbb r14d, ecx
    r14 = t188;

    // 0x142a4a24a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5033;

    // 0x142a4a251: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5679;

    // 0x142a4a25c: mov rcx, r14
    rcx = v6843;

    // 0x142a4a25f: shl rcx, 0x2a
    rcx = t189;

    // 0x142a4a263: add rcx, rbx
    rcx = t190;

    // 0x142a4a266: add rcx, rsi
    rcx = t191;

    // 0x142a4a269: add r12, r13
    r12 = t192;

    // 0x142a4a26c: sub rcx, rdx
    rcx = v6885;

    // 0x142a4a26f: add r12, rdx
    r12 = v6893;

    // 0x142a4a272: sub rcx, r9
    rcx = v6901;

    // 0x142a4a275: add r12, r9
    r12 = v6909;

    // 0x142a4a278: sub rcx, r10
    rcx = v6917;

    // 0x142a4a27b: add r12, r10
    r12 = v6925;

    // 0x142a4a288: add rax, r12
    rax = t193;

    // 0x142a4a28b: mov r8, qword ptr [rbp - 0x128]
    r8 = v4193;

    // 0x142a4a296: add rax, rcx
    rax = v6951;

    // 0x142a4a299: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x142a4a2a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6530;

    // 0x142a4a2b5: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6082;

    // 0x142a4a2d6: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4353;

    // 0x142a4a2dd: imul rcx, rsi
    rcx = t194;

    // 0x142a4a2e1: lea rdi, [rdx + rsi]
    rdi = t195;

    // 0x142a4a2e5: mov r9, qword ptr [rbp - 0x88]
    r9 = v3125;

    // 0x142a4a2ec: add r9, rdx
    r9 = t196;

    // 0x142a4a2ef: add rcx, rdx
    rcx = t197;

    // 0x142a4a2f5: mov rbx, r12
    rbx = v7001;

    // 0x142a4a2fa: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2835;

    // 0x142a4a308: or rsi, qword ptr [rbp - 0x68]
    rsi = v7065;

    // 0x142a4a30c: imul rdi, rsi
    rdi = v7028;

    // 0x142a4a310: mov rdx, r9
    rdx = v7032;

    // 0x142a4a313: sub rdx, rdi
    rdx = t198;

    // 0x142a4a316: sub rcx, rdi
    rcx = t199;

    // 0x142a4a319: add rdi, rax
    rdi = t200;

    // 0x142a4a31c: mov r13, qword ptr [rbp - 0x60]
    r13 = v6685;

    // 0x142a4a324: sub rcx, rdx
    rcx = v7093;

    // 0x142a4a327: add rdi, rdx
    rdi = v7101;

    // 0x142a4a334: add rax, rdi
    rax = t201;

    // 0x142a4a33b: mov r12, r8
    r12 = v6959;

    // 0x142a4a33e: add rax, rcx
    rax = v7133;

    // 0x142a4a34f: imul rax, qword ptr [rbp - 0x10]
    rax = t202;

    // 0x142a4a35e: add rcx, rax
    rcx = t203;

    // 0x142a4a361: imul rcx, qword ptr [rbp - 0x48]
    rcx = t204;

    // 0x142a4a384: mov r10, qword ptr [rbp - 0x138]
    r10 = v4381;

    // 0x142a4a38b: lea rax, [rcx + r10]
    rax = t205;

    // 0x142a4a38f: imul rax, rsi
    rax = v7218;

    // 0x142a4a393: mov rdi, r15
    rdi = v5940;

    // 0x142a4a396: mov r14, qword ptr [rbp - 0x140]
    r14 = v4420;

    // 0x142a4a39d: or rdi, r14
    rdi = t206;

    // 0x142a4a3a0: lea rsi, [r15 + r14]
    rsi = t207;

    // 0x142a4a3a4: mov r8, rsi
    r8 = v7235;

    // 0x142a4a3a7: sub rsi, rdi
    rsi = t208;

    // 0x142a4a3b4: mov r9, r15
    r9 = v5940;

    // 0x142a4a3ba: and r8, rdi
    r8 = t209;

    // 0x142a4a3bd: shr r14, 0x22
    r14 = t210;

    // 0x142a4a3c8: or ebx, r14d
    rbx = t211;

    // 0x142a4a3ce: adc r15d, r14d
    r15 = t212;

    // 0x142a4a3d1: and rsi, rdi
    rsi = t213;

    // 0x142a4a3d7: sbb r15d, ebx
    r15 = t214;

    // 0x142a4a3da: shl r15, 0x22
    r15 = t215;

    // 0x142a4a3de: add r15, rsi
    r15 = t216;

    // 0x142a4a3eb: imul rdi, r10
    rdi = t217;

    // 0x142a4a3ef: sub rcx, rax
    rcx = t218;

    // 0x142a4a3f2: add r15, rcx
    r15 = t219;

    // 0x142a4a3f5: add rdi, rcx
    rdi = t220;

    // 0x142a4a409: sub rdi, r15
    rdi = v7367;

    // 0x142a4a40c: add rax, r14
    rax = t221;

    // 0x142a4a40f: add rax, r15
    rax = v7397;

    // 0x142a4a416: mov r13, r12
    r13 = v7145;

    // 0x142a4a419: add rax, rdi
    rax = v7405;

    // 0x142a4a423: mov rax, qword ptr [rbp - 0x58]
    rax = v3544;

    // 0x142a4a427: mov r9, qword ptr [rbp - 0x80]
    r9 = v5319;

    // 0x142a4a432: mov r10, qword ptr [rbp - 0x78]
    r10 = v6047;

    // 0x142a4a436: imul rax, r10
    rax = t222;

    // 0x142a4a43a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5542;

    // 0x142a4a43e: sub rcx, rax
    rcx = t223;

    // 0x142a4a441: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6084;

    // 0x142a4a449: add rcx, rax
    rcx = v7463;

    // 0x142a4a44c: mov r15, rcx
    r15 = v7483;

    // 0x142a4a465: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4446;

    // 0x142a4a46c: mov rdx, rsi
    rdx = v7510;

    // 0x142a4a46f: mov al, byte ptr [rbp - 1]
    rax = t224;

    // 0x142a4a472: mov dl, al
    rdx = t225;

    // 0x142a4a474: sub rsi, rdx
    rsi = t226;

    // 0x142a4a481: mov rcx, r10
    rcx = v7461;

    // 0x142a4a484: imul r8, r10
    r8 = t227;

    // 0x142a4a492: imul rax, r10
    rax = t228;

    // 0x142a4a496: imul rcx, rsi
    rcx = t229;

    // 0x142a4a49a: sub r14, rdx
    r14 = t230;

    // 0x142a4a49d: add rdx, rcx
    rdx = t231;

    // 0x142a4a4a4: sub r14, rcx
    r14 = t232;

    // 0x142a4a4af: add rcx, r14
    rcx = v7540;

    // 0x142a4a4b2: sub rsi, rcx
    rsi = t233;

    // 0x142a4a4b5: mov r14, rsi
    r14 = v7602;

    // 0x142a4a4b8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5894;

    // 0x142a4a4bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6192;

    // 0x142a4a4c0: sub rcx, rdx
    rcx = t234;

    // 0x142a4a4cd: add r11, rcx
    r11 = t235;

    // 0x142a4a4e1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6174;

    // 0x142a4a4ed: sub rcx, rdx
    rcx = t236;

    // 0x142a4a4f0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4327;

    // 0x142a4a4f7: add rdx, r11
    rdx = v7665;

    // 0x142a4a4fa: sub rcx, rdx
    rcx = t237;

    // 0x142a4a507: add rdx, rcx
    rdx = t238;

    // 0x142a4a518: add rdx, rax
    rdx = t239;

    // 0x142a4a526: sub rbx, r15
    rbx = t240;

    // 0x142a4a529: sub rbx, r9
    rbx = t241;

    // 0x142a4a52c: mov rcx, rsi
    rcx = v7643;

    // 0x142a4a533: mov rdi, r14
    rdi = v7610;

    // 0x142a4a536: mov rsi, r14
    rsi = v7610;

    // 0x142a4a53d: sub rax, rdx
    rax = v7536;

    // 0x142a4a54a: add r9, rax
    r9 = t242;

    // 0x142a4a551: sub rax, r9
    rax = v7759;

    // 0x142a4a55e: add r14, rax
    r14 = t243;

    // 0x142a4a569: sub rax, r14
    rax = v7781;

    // 0x142a4a576: add r15, rax
    r15 = t244;

    // 0x142a4a581: sub rax, r15
    rax = v7803;

    // 0x142a4a58e: add r12, rax
    r12 = t245;

    // 0x142a4a5a7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5944;

    // 0x142a4a5ab: sub r10, qword ptr [rbp - 0x50]
    r10 = t246;

    // 0x142a4a5af: sub r10, qword ptr [rbp - 0x48]
    r10 = v7855;

    // 0x142a4a5b3: sub r10, rdi
    r10 = v7863;

    // 0x142a4a5b6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6685;

    // 0x142a4a5be: mov rcx, rsi
    rcx = v7753;

    // 0x142a4a5c1: sub rcx, rdi
    rcx = v7885;

    // 0x142a4a5c4: sub rcx, r10
    rcx = v7887;

    // 0x142a4a5d2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7685;

    // 0x142a4a5e2: or r13, rdx
    r13 = v7879;

    // 0x142a4a5e5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7483;

    // 0x142a4a5e9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5319;

    // 0x142a4a5ed: add rcx, rsi
    rcx = t247;

    // 0x142a4a5f0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7442;

    // 0x142a4a5f4: sub rdx, rsi
    rdx = t248;

    // 0x142a4a5f7: add rcx, rbx
    rcx = v7950;

    // 0x142a4a5fa: sub rdx, rbx
    rdx = v7960;

    // 0x142a4a601: add rdx, rcx
    rdx = v7968;

    // 0x142a4a604: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x142a4a612: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4297;

    // 0x142a4a620: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4312;

    // 0x142a4a62e: add rax, qword ptr [rbp - 0xe8]
    rax = v4407;

    // 0x142a4a63c: mov rax, qword ptr [rbp - 0x50]
    rax = v7552;

    // 0x142a4a640: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7579;

    // 0x142a4a644: add rax, rdx
    rax = v8054;

    // 0x142a4a647: add rax, rdi
    rax = v8058;

    // 0x142a4a64a: add rax, r10
    rax = v8066;

    // 0x142a4a64d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7903;

    // 0x142a4a654: add rdx, rax
    rdx = v8074;

    // 0x142a4a65e: mov rdx, rcx
    rdx = v7996;

    // 0x142a4a661: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4327;

    // 0x142a4a668: mov r10, qword ptr [rbp - 0x40]
    r10 = v5894;

    // 0x142a4a66c: add r10, rcx
    r10 = t249;

    // 0x142a4a66f: add r10, r11
    r10 = v8109;

    // 0x142a4a67c: add rax, r10
    rax = t250;

    // 0x142a4a67f: add rax, qword ptr [rbp - 0x10]
    rax = v8127;

    // 0x142a4a694: add rax, qword ptr [rbp - 0xb0]
    rax = t251;

    // 0x142a4a6a3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4379;

    // 0x142a4a6aa: mov rdi, rcx
    rdi = v8170;

    // 0x142a4a6ba: add rcx, rax
    rcx = v8182;

    // 0x142a4a6c4: add r8, rsi
    r8 = t252;

    // 0x142a4a6c7: add r8, qword ptr [rbp - 0x88]
    r8 = v8209;

    // 0x142a4a6ce: add r8, r9
    r8 = v8217;

    // 0x142a4a6d1: add r8, r14
    r8 = v8225;

    // 0x142a4a6d4: add r8, r15
    r8 = v8233;

    // 0x142a4a6d7: add r8, r12
    r8 = v8241;

    // 0x142a4a6e4: add rax, r8
    rax = t253;

    // 0x142a4a6e7: add rax, qword ptr [rbp - 0x38]
    rax = t254;

    // 0x142a4a6eb: mov r12, rdx
    r12 = v8103;

    // 0x142a4a6f5: pop rbp
    rbp = v2057;

    // 0x14046a0b7: mov rsp, r12
    rsp = v8275;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6965;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7147;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7182;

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
    r9 = v7419;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7988;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8009;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8022;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8035;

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
    rdx = v8084;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046a0c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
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
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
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

    // 0x140433604: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14278b6a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14278b6b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14278b6c8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142a49506: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a4953a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd7ef7bf3e7752839;

    // 0x142a49543: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x142a49553: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd7ef7bf3e775283a;

    // 0x142a4955c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2867;

    // 0x142a49570: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2884;

    // 0x142a4958e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x142a49598: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2948;

    // 0x142a495b6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x953dc7f2a1de99c7;

    // 0x142a495c9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x953dc7f2a1de99c8;

    // 0x142a495e5: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3031;

    // 0x142a49606: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0xd566dfde;

    // 0x142a49615: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x47c6d170186dac06;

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
    *(uint8_t*)0x7fff001fedc7 = t339;
    *(uint8_t*)0x7fff001fedc6 = t340;
    *(uint8_t*)0x7fff001fedc5 = t341;
    *(uint8_t*)0x7fff001fedc4 = t342;
    *(uint8_t*)0x7fff001fedc3 = t343;
    *(uint8_t*)0x7fff001fedc2 = t344;
    *(uint8_t*)0x7fff001fedc1 = t345;
    *(uint64_t*)0x7fff001fedc0 = v3258;

    // 0x142a496a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3276;

    // 0x142a496d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t346;
    *(uint8_t*)0x7fff001fedd6 = t347;
    *(uint8_t*)0x7fff001fedd5 = t348;
    *(uint8_t*)0x7fff001fedd4 = t349;
    *(uint8_t*)0x7fff001fedd3 = t350;
    *(uint8_t*)0x7fff001fedd2 = t351;
    *(uint8_t*)0x7fff001fedd1 = t352;
    *(uint64_t*)0x7fff001fedd0 = v3238;

    // 0x142a496e9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t353;
    *(uint8_t*)0x7fff001fedce = t354;
    *(uint8_t*)0x7fff001fedcd = t355;
    *(uint8_t*)0x7fff001fedcc = t356;
    *(uint8_t*)0x7fff001fedcb = t357;
    *(uint8_t*)0x7fff001fedca = t358;
    *(uint8_t*)0x7fff001fedc9 = t359;
    *(uint64_t*)0x7fff001fedc8 = v3367;

    // 0x142a496f1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3385;

    // 0x142a49734: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t360;
    *(uint8_t*)0x7fff001fed86 = t361;
    *(uint8_t*)0x7fff001fed85 = t362;
    *(uint8_t*)0x7fff001fed84 = t363;
    *(uint8_t*)0x7fff001fed83 = t364;
    *(uint8_t*)0x7fff001fed82 = t365;
    *(uint8_t*)0x7fff001fed81 = t366;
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
    *(uint8_t*)0x7fff001fedaf = t367;
    *(uint8_t*)0x7fff001fedae = t368;
    *(uint8_t*)0x7fff001fedad = t369;
    *(uint8_t*)0x7fff001fedac = t370;
    *(uint8_t*)0x7fff001fedab = t371;
    *(uint8_t*)0x7fff001fedaa = t372;
    *(uint8_t*)0x7fff001feda9 = t373;
    *(uint64_t*)0x7fff001feda8 = v3125;

    // 0x142a498fb: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t374;
    *(uint8_t*)0x7fff001fed1e = t375;
    *(uint8_t*)0x7fff001fed1d = t376;
    *(uint8_t*)0x7fff001fed1c = t377;
    *(uint8_t*)0x7fff001fed1b = t378;
    *(uint8_t*)0x7fff001fed1a = t379;
    *(uint8_t*)0x7fff001fed19 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
    *(uint64_t*)0x7fff001fee20 = v4245;

    // 0x142a499f5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t388;
    *(uint8_t*)0x7fff001fece6 = t389;
    *(uint8_t*)0x7fff001fece5 = t390;
    *(uint8_t*)0x7fff001fece4 = t391;
    *(uint8_t*)0x7fff001fece3 = t392;
    *(uint8_t*)0x7fff001fece2 = t393;
    *(uint8_t*)0x7fff001fece1 = t394;
    *(uint64_t*)0x7fff001fece0 = v4297;

    // 0x142a49a04: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t395;
    *(uint8_t*)0x7fff001fecee = t396;
    *(uint8_t*)0x7fff001feced = t397;
    *(uint8_t*)0x7fff001fecec = t398;
    *(uint8_t*)0x7fff001feceb = t399;
    *(uint8_t*)0x7fff001fecea = t400;
    *(uint8_t*)0x7fff001fece9 = t401;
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
    *(uint8_t*)0x7fff001fed2f = t402;
    *(uint8_t*)0x7fff001fed2e = t403;
    *(uint8_t*)0x7fff001fed2d = t404;
    *(uint8_t*)0x7fff001fed2c = t405;
    *(uint8_t*)0x7fff001fed2b = t406;
    *(uint8_t*)0x7fff001fed2a = t407;
    *(uint8_t*)0x7fff001fed29 = t408;
    *(uint64_t*)0x7fff001fed28 = v4340;

    // 0x142a49a24: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t409;
    *(uint8_t*)0x7fff001fed06 = t410;
    *(uint8_t*)0x7fff001fed05 = t411;
    *(uint8_t*)0x7fff001fed04 = t412;
    *(uint8_t*)0x7fff001fed03 = t413;
    *(uint8_t*)0x7fff001fed02 = t414;
    *(uint8_t*)0x7fff001fed01 = t415;
    *(uint64_t*)0x7fff001fed00 = v4353;

    // 0x142a49a2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t416;
    *(uint8_t*)0x7fff001fedee = t417;
    *(uint8_t*)0x7fff001feded = t418;
    *(uint8_t*)0x7fff001fedec = t419;
    *(uint8_t*)0x7fff001fedeb = t420;
    *(uint8_t*)0x7fff001fedea = t421;
    *(uint8_t*)0x7fff001fede9 = t422;
    *(uint64_t*)0x7fff001fede8 = v4366;

    // 0x142a49a41: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t423;
    *(uint8_t*)0x7fff001fecfe = t424;
    *(uint8_t*)0x7fff001fecfd = t425;
    *(uint8_t*)0x7fff001fecfc = t426;
    *(uint8_t*)0x7fff001fecfb = t427;
    *(uint8_t*)0x7fff001fecfa = t428;
    *(uint8_t*)0x7fff001fecf9 = t429;
    *(uint64_t*)0x7fff001fecf8 = v4381;

    // 0x142a49a4f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t430;
    *(uint8_t*)0x7fff001fed36 = t431;
    *(uint8_t*)0x7fff001fed35 = t432;
    *(uint8_t*)0x7fff001fed34 = t433;
    *(uint8_t*)0x7fff001fed33 = t434;
    *(uint8_t*)0x7fff001fed32 = t435;
    *(uint8_t*)0x7fff001fed31 = t436;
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
    *(uint8_t*)0x7fff001fecf7 = t437;
    *(uint8_t*)0x7fff001fecf6 = t438;
    *(uint8_t*)0x7fff001fecf5 = t439;
    *(uint8_t*)0x7fff001fecf4 = t440;
    *(uint8_t*)0x7fff001fecf3 = t441;
    *(uint8_t*)0x7fff001fecf2 = t442;
    *(uint8_t*)0x7fff001fecf1 = t443;
    *(uint64_t*)0x7fff001fecf0 = v4420;

    // 0x142a49a79: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v4433;

    // 0x142a49a84: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t451;
    *(uint8_t*)0x7fff001fed76 = t452;
    *(uint8_t*)0x7fff001fed75 = t453;
    *(uint8_t*)0x7fff001fed74 = t454;
    *(uint8_t*)0x7fff001fed73 = t455;
    *(uint8_t*)0x7fff001fed72 = t456;
    *(uint8_t*)0x7fff001fed71 = t457;
    *(uint64_t*)0x7fff001fed70 = v4446;

    // 0x142a49a9c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a49aee: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t458;
    *(uint8_t*)0x7fff001fed8e = t459;
    *(uint8_t*)0x7fff001fed8d = t460;
    *(uint8_t*)0x7fff001fed8c = t461;
    *(uint8_t*)0x7fff001fed8b = t462;
    *(uint8_t*)0x7fff001fed8a = t463;
    *(uint8_t*)0x7fff001fed89 = t464;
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
    *(bytes<0>*)<sym> = t465;

    // 0x142a49c69: add r8d, 0x76c720fe
    *(bytes<0>*)<sym> = t466;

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
    *(uint32_t*)0x7fff001fed38 = 0xb195a022;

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
    *(uint8_t*)0x7fff001feda7 = 0x95;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0x66;
    *(uint8_t*)0x7fff001feda4 = 0x91;
    *(uint8_t*)0x7fff001feda3 = 0xa7;
    *(uint8_t*)0x7fff001feda2 = 0x60;
    *(uint8_t*)0x7fff001feda1 = 0xd9;
    *(uint64_t*)0x7fff001feda0 = v5679;

    // 0x142a49f3b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v5894;

    // 0x142a49f6b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xb1;
    *(uint8_t*)0x7fff001fee1a = 0x95;
    *(uint8_t*)0x7fff001fee19 = 0xa0;
    *(uint64_t*)0x7fff001fee18 = v5944;

    // 0x142a49fa9: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001fed3f = t474;
    *(uint8_t*)0x7fff001fed3e = t475;
    *(uint8_t*)0x7fff001fed3d = t476;
    *(uint8_t*)0x7fff001fed3c = t477;
    *(uint8_t*)0x7fff001fed3b = t478;
    *(uint8_t*)0x7fff001fed3a = t479;
    *(uint8_t*)0x7fff001fed39 = t480;
    *(uint64_t*)0x7fff001fed38 = v6001;

    // 0x142a49fc1: cmp r10, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x142a49fcc: and ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x142a49fd1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t483;
    *(uint8_t*)0x7fff001fedbe = t484;
    *(uint8_t*)0x7fff001fedbd = t485;
    *(uint8_t*)0x7fff001fedbc = t486;
    *(uint8_t*)0x7fff001fedbb = t487;
    *(uint8_t*)0x7fff001fedba = t488;
    *(uint8_t*)0x7fff001fedb9 = t489;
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

    // 0x142a4a043: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t490;
    *(uint8_t*)0x7fff001fee06 = t491;
    *(uint8_t*)0x7fff001fee05 = t492;
    *(uint8_t*)0x7fff001fee04 = t493;
    *(uint8_t*)0x7fff001fee03 = t494;
    *(uint8_t*)0x7fff001fee02 = t495;
    *(uint8_t*)0x7fff001fee01 = t496;
    *(uint64_t*)0x7fff001fee00 = v6192;

    // 0x142a4a061: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6174;

    // 0x142a4a11b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t497;
    *(uint8_t*)0x7fff001fed86 = t498;
    *(uint8_t*)0x7fff001fed85 = t499;
    *(uint8_t*)0x7fff001fed84 = t500;
    *(uint8_t*)0x7fff001fed83 = t501;
    *(uint8_t*)0x7fff001fed82 = t502;
    *(uint8_t*)0x7fff001fed81 = t503;
    *(uint64_t*)0x7fff001fed80 = v6438;

    // 0x142a4a160: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v6530;

    // 0x142a4a171: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x2b;
    *(uint8_t*)0x7fff001fed5e = 0x2c;
    *(uint8_t*)0x7fff001fed5d = 0x1;
    *(uint8_t*)0x7fff001fed5c = 0xfc;
    *(uint8_t*)0x7fff001fed5b = 0xa7;
    *(uint8_t*)0x7fff001fed5a = 0x7e;
    *(uint8_t*)0x7fff001fed59 = 0x3b;
    *(uint64_t*)0x7fff001fed58 = v6082;

    // 0x142a4a1ee: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6685;

    // 0x142a4a22c: mov ecx, r14d
    *(bytes<0>*)<sym> = t511;

    // 0x142a4a22f: or ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x142a4a231: cmp rdi, r8
    *(bytes<0>*)<sym> = t513;

    // 0x142a4a234: adc r14d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x142a4a23a: cmp rdi, rbx
    *(bytes<0>*)<sym> = t515;

    // 0x142a4a23d: sbb r14d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x142a4a258: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v6855;

    // 0x142a4a2a4: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v6975;

    // 0x142a4a2a7: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v6965;

    // 0x142a4a341: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v7147;

    // 0x142a4a366: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t538;
    *(uint8_t*)0x7fff001fee96 = t539;
    *(uint8_t*)0x7fff001fee95 = t540;
    *(uint8_t*)0x7fff001fee94 = t541;
    *(uint8_t*)0x7fff001fee93 = t542;
    *(uint8_t*)0x7fff001fee92 = t543;
    *(uint8_t*)0x7fff001fee91 = t544;
    *(uint64_t*)0x7fff001fee90 = v7182;

    // 0x142a4a3c8: or ebx, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x142a4a3cb: cmp r8, r9
    *(bytes<0>*)<sym> = t546;

    // 0x142a4a3ce: adc r15d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x142a4a3d4: cmp r8, rsi
    *(bytes<0>*)<sym> = t548;

    // 0x142a4a3d7: sbb r15d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x142a4a41c: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v7419;

    // 0x142a4a42e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6a;
    *(uint8_t*)0x7fff001fedde = 0xc8;
    *(uint8_t*)0x7fff001feddd = 0x99;
    *(uint8_t*)0x7fff001feddc = 0x6e;
    *(uint8_t*)0x7fff001feddb = 0x58;
    *(uint8_t*)0x7fff001fedda = 0x9f;
    *(uint8_t*)0x7fff001fedd9 = 0x26;
    *(uint64_t*)0x7fff001fedd8 = v7442;

    // 0x142a4a44f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v7483;

    // 0x142a4a4a0: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v7552;

    // 0x142a4a4ab: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7579;

    // 0x142a4a50a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t571;
    *(uint8_t*)0x7fff001fee26 = t572;
    *(uint8_t*)0x7fff001fee25 = t573;
    *(uint8_t*)0x7fff001fee24 = t574;
    *(uint8_t*)0x7fff001fee23 = t575;
    *(uint8_t*)0x7fff001fee22 = t576;
    *(uint8_t*)0x7fff001fee21 = t577;
    *(uint64_t*)0x7fff001fee20 = v7685;

    // 0x142a4a51f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7714;

    // 0x142a4a5cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7903;

    // 0x142a4a5da: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7920;

    // 0x142a4a60b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v7988;

    // 0x142a4a619: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t585;
    *(uint8_t*)0x7fff001fef3e = t586;
    *(uint8_t*)0x7fff001fef3d = t587;
    *(uint8_t*)0x7fff001fef3c = t588;
    *(uint8_t*)0x7fff001fef3b = t589;
    *(uint8_t*)0x7fff001fef3a = t590;
    *(uint8_t*)0x7fff001fef39 = t591;
    *(uint64_t*)0x7fff001fef38 = v8009;

    // 0x142a4a627: mov qword ptr [rcx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t592;
    *(uint8_t*)0x7fff001fef46 = t593;
    *(uint8_t*)0x7fff001fef45 = t594;
    *(uint8_t*)0x7fff001fef44 = t595;
    *(uint8_t*)0x7fff001fef43 = t596;
    *(uint8_t*)0x7fff001fef42 = t597;
    *(uint8_t*)0x7fff001fef41 = t598;
    *(uint64_t*)0x7fff001fef40 = v8022;

    // 0x142a4a635: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8035;

    // 0x142a4a657: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v8084;

    // 0x142a4a683: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v8135;

    // 0x142a4a6bd: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0xa;
    *(uint64_t*)0x7fff001fefe0 = v8190;

    // 0x14046a0ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14046a0bf;

    // 0x14046a0c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14046a0cb;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t613;
    *(uint8_t*)0x95376691a760d9e0 = t613;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t614;
    *(uint8_t*)0x95376691a760d9e0 = t614;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t615;
    *(uint8_t*)0x95376691a760d9e0 = t615;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t616;
    *(uint8_t*)0x95376691a760d9e0 = t616;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t617;
    *(uint8_t*)0x95376691a760d9e0 = t617;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t618;
    *(uint8_t*)0x95376691a760d9e0 = t618;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t619;
    *(uint8_t*)0x95376691a760d9e0 = t619;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t620;
    *(uint8_t*)0x95376691a760d9e0 = t620;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t621;
    *(uint8_t*)0x95376691a760d9e0 = t621;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t622;
    *(uint8_t*)0x95376691a760d9e0 = t622;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t623;
    *(uint8_t*)0x95376691a760d9e0 = t623;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t624;
    *(uint8_t*)0x95376691a760d9e0 = t624;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t625;
    *(uint8_t*)0x95376691a760d9e0 = t625;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t626;
    *(uint8_t*)0x95376691a760d9e0 = t626;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t627;
    *(uint8_t*)0x95376691a760d9e0 = t627;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t628;
    *(uint8_t*)0x95376691a760d9e0 = t628;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t629;
    *(uint8_t*)0x95376691a760d9e0 = t629;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t630;
    *(uint8_t*)0x95376691a760d9e0 = t630;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t631;
    *(uint8_t*)0x95376691a760d9e0 = t631;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t632;
    *(uint8_t*)0x95376691a760d9e0 = t632;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t633;
    *(uint8_t*)0x95376691a760d9e0 = t633;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t634;
    *(uint8_t*)0x95376691a760d9e0 = t634;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t635;
    *(uint8_t*)0x95376691a760d9e0 = t635;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t636;
    *(uint8_t*)0x95376691a760d9e0 = t636;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t637;
    *(uint8_t*)0x95376691a760d9e0 = t637;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t638;
    *(uint8_t*)0x95376691a760d9e0 = t638;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t639;
    *(uint8_t*)0x95376691a760d9e0 = t639;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t640;
    *(uint8_t*)0x95376691a760d9e0 = t640;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t641;
    *(uint8_t*)0x95376691a760d9e0 = t641;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t642;
    *(uint8_t*)0x95376691a760d9e0 = t642;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t643;
    *(uint8_t*)0x95376691a760d9e0 = t643;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t644;
    *(uint8_t*)0x95376691a760d9e0 = t644;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t645;
    *(uint8_t*)0x95376691a760d9e0 = t645;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t646;
    *(uint8_t*)0x95376691a760d9e0 = t646;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t647;
    *(uint8_t*)0x95376691a760d9e0 = t647;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t648;
    *(uint8_t*)0x95376691a760d9e0 = t648;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t649;
    *(uint8_t*)0x95376691a760d9e0 = t649;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t650;
    *(uint8_t*)0x95376691a760d9e0 = t650;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t651;
    *(uint8_t*)0x95376691a760d9e0 = t651;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t652;
    *(uint8_t*)0x95376691a760d9e0 = t652;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t653;
    *(uint8_t*)0x95376691a760d9e0 = t653;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t654;
    *(uint8_t*)0x95376691a760d9e0 = t654;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t655;
    *(uint8_t*)0x95376691a760d9e0 = t655;
```
