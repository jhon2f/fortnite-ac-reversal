# Devirtualized pseudocode — chain driver_14043eefe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043eefe` |
| seed | `0x13493d638d94bced` |
| insns_emulated | `1312` |
| expected_insns | `1181` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1185 |
| raw mem_writes | 1319 |
| stmts after lifting | 2504 |
| constant-only writes before fold | 1365 |
| constant-only writes after fold  | 1365 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 766 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2790 ^ v2788)
    t2 = (v2792 * v2788)
    t3 = (v2803 >> 0x3c)
    t4 = (v2829 >> 0x20)
    t5 = zext<?>(v2840)
    t6 = (v2833 >> (zext<64>(extract<7:0>(v2805)) & 0x3f))
    t7 = (v2843 ^ v2799)
    t8 = (v2859 ^ v2857)
    t9 = (v2861 * v2857)
   t10 = (v2872 >> 0x3c)
   t11 = (v2881 >> 0x20)
   t12 = zext<?>(v2892)
   t13 = (v2885 >> (zext<64>(extract<7:0>(v2874)) & 0x3f))
   t14 = (v2850 * v2788)
   t15 = (v2895 ^ v2868)
   t16 = (v2906 * v2857)
   t17 = (v2913 ^ v2902)
   t18 = (v2924 - v2917)
   t19 = (v2964 ^ v2962)
   t20 = (v2966 * v2962)
   t21 = (v2977 >> 0x3c)
   t22 = (v2986 >> 0x20)
   t23 = zext<?>(v2997)
   t24 = (v2990 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t25 = (v3000 ^ v2973)
   t26 = (v3007 * v2962)
   t27 = (v3014 ^ v2902)
   t28 = concat(0x0, ((v3040 == 0) ? 0x1 : 0x0))
   t29 = (v3053 ^ v3051)
   t30 = (v3055 * v3051)
   t31 = (v3066 >> 0x3c)
   t32 = (v3075 >> 0x20)
   t33 = zext<?>(v3086)
   t34 = (v3079 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t35 = (v3089 ^ v3062)
   t36 = (v3096 * v3051)
   t37 = (v3103 ^ v2902)
   t38 = concat(0x0, ((v3129 == 0) ? 0x1 : 0x0))
   t39 = (v2782 ^ v3133)
   t40 = (v3135 * v3133)
   t41 = (v3146 >> 0x3c)
   t42 = (v3155 >> 0x20)
   t43 = zext<?>(v3166)
   t44 = (v3159 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t45 = (v3169 ^ v3142)
   t46 = (v3176 * v3133)
   t47 = (v3183 ^ v2902)
   t48 = concat(0x0, ((v3209 == 0) ? 0x1 : 0x0))
   t49 = (v3211 | v3131)
   t50 = (v3213 | v3044)
   t51 = (v2926 * v3220)
   t52 = (v3233 ^ v3231)
   t53 = (v3235 * v3231)
   t54 = (v3246 >> 0x3c)
   t55 = (v3270 >> 0xa)
   t56 = zext<?>(v3281)
   t57 = (v3274 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t58 = (v3284 ^ v3242)
   t59 = (v3291 * v3231)
   t60 = (v3304 ^ v3302)
   t61 = (v3306 * v3302)
   t62 = (v3317 >> 0x3c)
   t63 = (v3326 >> 0xa)
   t64 = zext<?>(v3337)
   t65 = (v3330 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t66 = (v3340 ^ v3313)
   t67 = (v3347 * v3302)
   t68 = (v3298 ^ v3354)
   t69 = (v3365 ^ v3358)
   t70 = (v3376 ^ v3374)
   t71 = (v3378 * v3374)
   t72 = (v3389 >> 0x3c)
   t73 = (v3398 >> 0xa)
   t74 = zext<?>(v3409)
   t75 = (v3402 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t76 = (v3412 ^ v3385)
   t77 = (v3419 * v3374)
   t78 = (v3426 ^ v3354)
   t79 = (v3437 ^ v3430)
   t80 = (v3439 | v3367)
   t81 = concat(extract<63:8>(v3446), ((v3451 == 1) ? 0x1 : 0x0))
   t82 = (v3464 ^ v3462)
   t83 = (v3466 * v3462)
   t84 = (v3477 >> 0x3c)
   t85 = (v3486 >> 0xa)
   t86 = zext<?>(v3497)
   t87 = (v3490 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t88 = (v3500 ^ v3473)
   t89 = (v3507 * v3462)
   t90 = (v3514 ^ v3354)
   t91 = concat(0x0, ((v3540 == 1) ? 0x1 : 0x0))
   t92 = (v2784 ^ v3544)
   t93 = (v3546 * v3544)
   t94 = (v3557 >> 0x3c)
   t95 = (v3566 >> 0xa)
   t96 = zext<?>(v3577)
   t97 = (v3570 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
   t98 = (v3580 ^ v3553)
   t99 = (v3596 * v3544)
  t100 = (v3603 ^ v3354)
  t101 = (v3614 + v3607)
  t102 = (v3607 - v2917)
  t103 = (v3624 - v3227)
  t104 = (v3640 + v3632)
  t105 = (v2917 + v3650)
  t106 = (v3652 + v3227)
  t107 = (v3668 + v3660)
  t108 = (v3701 * v3692)
  t109 = (v3705 + v3678)
  t110 = (v3741 * v3717)
  t111 = (v3743 * v3692)
  t112 = (v3747 + v3717)
  t113 = (v3842 * v3692)
  t114 = (v3848 + v3844)
  t115 = (v3684 + v2390)
  t116 = (v3850 + v3858)
  t117 = (v3920 & v3918)
  t118 = (0x30 + v3901)
  t119 = (v3929 & v3918)
  t120 = (v3938 >> 0x25)
  t121 = zext<?>(v3955)
  t122 = zext<?>(v3958)
  t123 = (v3959 << 0x25)
  t124 = (v3967 | v3931)
  t125 = concat(extract<63:8>(v3931), 0x0)
  t126 = (v4038 - v3974)
  t127 = (v4080 * v3903)
  t128 = (v4097 >> 0x25)
  t129 = (v4082 + 0x14)
  t130 = (v4106 & v3918)
  t131 = zext<?>(v4129)
  t132 = (v4130 << 0x25)
  t133 = (v4138 | v4114)
  t134 = (v4152 - v4145)
  t135 = (v3901 + 0x38)
  t136 = (v4177 & v3918)
  t137 = zext<?>(v4200)
  t138 = (v4201 << 0x25)
  t139 = (v4209 | v4185)
  t140 = (v4364 - v4216)
  t141 = (v4402 * v4389)
  t142 = (v4419 >> 0x25)
  t143 = (0x8 + v4404)
  t144 = (v4428 & v3918)
  t145 = zext<?>(v4445)
  t146 = (v4446 << 0x25)
  t147 = (v4454 | v4430)
  t148 = (v4036 - v4461)
  t149 = (v6030 ^ v6026)
  t150 = (v6032 * v6026)
  t151 = (v6043 >> 0x3c)
  t152 = (v6069 >> 0x20)
  t153 = zext<?>(v6080)
  t154 = (v6073 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
  t155 = (v6102 ^ v6100)
  t156 = (v6104 * v6100)
  t157 = (v6115 >> 0x3c)
  t158 = (v6124 >> 0x20)
  t159 = zext<?>(v6135)
  t160 = (v6128 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
  t161 = (v6083 ^ v6039)
  t162 = (v6145 * v6026)
  t163 = (v6138 ^ v6111)
  t164 = (v6156 * v6100)
  t165 = (v6152 ^ v6163)
  t166 = (v6176 ^ v6174)
  t167 = (v6178 * v6174)
  t168 = (v6189 >> 0x3c)
  t169 = (v6198 >> 0x20)
  t170 = zext<?>(v6209)
  t171 = (v6202 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t172 = (v6219 ^ v6167)
  t173 = (v6212 ^ v6185)
  t174 = (v6228 * v6174)
  t175 = (v6235 ^ v6163)
  t176 = (v6246 ^ v6239)
  t177 = concat(extract<63:8>(v6239), 0x1)
  t178 = (v6255 | v6221)
  t179 = concat(extract<63:8>(v6111), ((v6330 == 1) ? 0x1 : 0x0))
  t180 = (v6347 ^ v6345)
  t181 = (v6349 * v6345)
  t182 = (v6360 >> 0x3c)
  t183 = (v6369 >> 0x20)
  t184 = zext<?>(v6380)
  t185 = (v6373 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t186 = (v6383 ^ v6356)
  t187 = (v6390 * v6345)
  t188 = concat(extract<63:8>(v6111), (((v6330 == 1) ? 0x1 : 0x0) & 0x1))
  t189 = (v6397 ^ v6163)
  t190 = (v6415 ^ v6408)
  t191 = concat(0x0, ((v6429 == 1) ? 0x1 : 0x0))
  t192 = (v6448 ^ v6446)
  t193 = (v6450 * v6446)
  t194 = (v6461 >> 0x3c)
  t195 = (v6470 >> 0x20)
  t196 = zext<?>(v6481)
  t197 = (v6474 >> (zext<64>(extract<7:0>(v6463)) & 0x3f))
  t198 = zext<?>(v6492)
  t199 = zext<?>(v6495)
  t200 = (v6484 ^ v6457)
  t201 = (v6516 * v6446)
  t202 = (v6523 ^ v6163)
  t203 = (v6545 - v6293)
  t204 = (v6547 - v6312)
  t205 = (v6576 + v6568)
  t206 = (v6578 * v6503)
  t207 = concat(extract<63:8>(v6503), 0x0)
  t208 = zext<?>(v6810)
  t209 = concat(extract<63:8>(v6811), 0x0)
  t210 = (v6820 + v6804)
  t211 = (v6822 + v6555)
  t212 = (v6838 - v6830)
  t213 = (v7056 - v6804)
  t214 = (v7080 + v7072)
  t215 = (v6830 + v4869)
  t216 = (v7106 + v7098)
  t217 = (v7178 * v7237)
  t218 = (v7267 - v7143)
  t219 = (v7277 + v7269)
  t220 = (v7279 * v7237)
  t221 = (v7289 + v7297)
  t222 = (v7316 | v6325)
  t223 = concat(0x7b567b3d614329, ((v7323 == 0) ? 0x1 : 0x0))
  t224 = concat(0x7b567b3d614329, (((v7323 == 0) ? 0x1 : 0x0) & 0x5a))
  t225 = zext<?>(v7342)
  t226 = (v7352 * v4389)
  t227 = (v7354 * v7345)
  t228 = (v7358 + v4404)
  t229 = (v7431 * v7237)
  t230 = (v7692 * v3903)
  t231 = (v7694 * v7345)
  t232 = (v7698 + v4082)
  t233 = (v7712 * v7237)
  t234 = (v7998 - v7988)
  t235 = (v8000 + v6527)
  t236 = (v8008 - v8028)
  t237 = (v8048 + v8040)
  t238 = (v8050 * v8058)
  t239 = (v8060 + v8032)
  t240 = (v7970 - v8064)
  t241 = (v7996 + v8105)
  t242 = (v8113 - v8107)
  t243 = (v8135 - v8127)
  t244 = (v8145 + v8127)
  t245 = (v8111 - v8149)
  t246 = (v8165 + v8149)
  t247 = (v8198 + v8109)
  t248 = (v8109 + v8208)
  t249 = (v8220 - v8210)
  t250 = (v8212 - v8230)
  t251 = (v8242 + v8234)
  t252 = (v8230 + v8210)
  t253 = (v8260 + v8252)
  t254 = (v8378 * v8058)
  t255 = (v8368 - v8386)
  t256 = (v8398 + v8390)
  t257 = (v8418 + v8412)
  t258 = (v8454 + v8386)
  t259 = (v8486 + v8478)
  t260 = (v8488 + v7843)
  t261 = (v8672 * v8670)
  t262 = (v8678 >> 0x20)
  t263 = (v8687 >> 0x3c)
  t264 = (v8680 >> (zext<64>(extract<7:0>(v8689)) & 0x3f))
  t265 = (v8696 ^ v8674)
  t266 = (v8705 * v8670)
  t267 = (v8712 ^ v8666)
  t268 = (v8668 << 0x30)
  t269 = (v8723 | v8562)
  t270 = (v8737 * v8716)
  t271 = -(v8739)
  t272 = (v8755 * v8716)
  t273 = (v8761 ^ v8666)
  t274 = (v8763 ^ v8757)
  t275 = (v8777 * v8716)
  t276 = (v8783 - v8779)
  t277 = (v8849 * v8847)
  t278 = (v8855 >> 0x20)
  t279 = (v8864 >> 0x3c)
  t280 = (v8857 >> (zext<64>(extract<7:0>(v8866)) & 0x3f))
  t281 = (v8873 ^ v8851)
  t282 = (v8880 * v8847)
  t283 = (v8887 ^ v8845)
  t284 = (v8898 * v8891)
  t285 = (v8904 ^ v8900)
  t286 = (v8913 * v8891)
  t287 = (v8919 ^ v8915)
  t288 = (v8928 * v8891)
  t289 = (v8934 ^ v8930)
  t290 = (v8953 * v8843)
  t291 = extract<127:64>((zext<?>(v8953) * zext<?>(v8843)))
  t292 = extract<63:0>(bvudiv(concat(v8956, v8955), 0x0))
  t293 = extract<63:0>(bvurem(concat(v8956, v8955), 0x0))
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2051)
  t330 = extract<55:48>(v2051)
  t331 = extract<47:40>(v2051)
  t332 = extract<39:32>(v2051)
  t333 = extract<31:24>(v2051)
  t334 = extract<23:16>(v2051)
  t335 = extract<15:8>(v2051)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2403)
  t358 = extract<55:48>(v2403)
  t359 = extract<47:40>(v2403)
  t360 = extract<39:32>(v2403)
  t361 = extract<31:24>(v2403)
  t362 = extract<23:16>(v2403)
  t363 = extract<15:8>(v2403)
  t364 = extract<63:56>(v2059)
  t365 = extract<55:48>(v2059)
  t366 = extract<47:40>(v2059)
  t367 = extract<39:32>(v2059)
  t368 = extract<31:24>(v2059)
  t369 = extract<23:16>(v2059)
  t370 = extract<15:8>(v2059)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<31:0>(v2805)
  t379 = extract<31:0>(v2874)
  t380 = extract<31:0>(v2979)
  t381 = (v3018 - v3025)
  t382 = extract<31:0>(v3068)
  t383 = (v3107 - v3114)
  t384 = extract<31:0>(v3148)
  t385 = (v3187 - v3194)
  t386 = extract<31:0>(v3248)
  t387 = extract<31:0>(v3319)
  t388 = extract<31:0>(v3391)
  t389 = extract<31:0>(v3479)
  t390 = (v3518 - v3525)
  t391 = extract<31:0>(v3559)
  t392 = extract<63:56>(v3684)
  t393 = extract<55:48>(v3684)
  t394 = extract<47:40>(v3684)
  t395 = extract<39:32>(v3684)
  t396 = extract<31:24>(v3684)
  t397 = extract<23:16>(v3684)
  t398 = extract<15:8>(v3684)
  t399 = extract<63:56>(v3709)
  t400 = extract<55:48>(v3709)
  t401 = extract<47:40>(v3709)
  t402 = extract<39:32>(v3709)
  t403 = extract<31:24>(v3709)
  t404 = extract<23:16>(v3709)
  t405 = extract<15:8>(v3709)
  t406 = extract<63:56>(v3751)
  t407 = extract<55:48>(v3751)
  t408 = extract<47:40>(v3751)
  t409 = extract<39:32>(v3751)
  t410 = extract<31:24>(v3751)
  t411 = extract<23:16>(v3751)
  t412 = extract<15:8>(v3751)
  t413 = extract<63:56>(v3874)
  t414 = extract<55:48>(v3874)
  t415 = extract<47:40>(v3874)
  t416 = extract<39:32>(v3874)
  t417 = extract<31:24>(v3874)
  t418 = extract<23:16>(v3874)
  t419 = extract<15:8>(v3874)
  t420 = extract<63:56>(v3903)
  t421 = extract<55:48>(v3903)
  t422 = extract<47:40>(v3903)
  t423 = extract<39:32>(v3903)
  t424 = extract<31:24>(v3903)
  t425 = extract<23:16>(v3903)
  t426 = extract<15:8>(v3903)
  t427 = (v3931 - v3922)
  t428 = extract<31:0>(v3940)
  t429 = (v3955 + zext<?>(v3949))
  t430 = extract<63:56>(v4082)
  t431 = extract<55:48>(v4082)
  t432 = extract<47:40>(v4082)
  t433 = extract<39:32>(v4082)
  t434 = extract<31:24>(v4082)
  t435 = extract<23:16>(v4082)
  t436 = extract<15:8>(v4082)
  t437 = (v4114 - 0x14)
  t438 = (extract<31:0>(v4099) + zext<?>(v4123))
  t439 = (v4185 - 0x38)
  t440 = (extract<31:0>(v3940) + zext<?>(v4194))
  t441 = extract<63:56>(v4389)
  t442 = extract<55:48>(v4389)
  t443 = extract<47:40>(v4389)
  t444 = extract<39:32>(v4389)
  t445 = extract<31:24>(v4389)
  t446 = extract<23:16>(v4389)
  t447 = extract<15:8>(v4389)
  t448 = extract<63:56>(v4404)
  t449 = extract<55:48>(v4404)
  t450 = extract<47:40>(v4404)
  t451 = extract<39:32>(v4404)
  t452 = extract<31:24>(v4404)
  t453 = extract<23:16>(v4404)
  t454 = extract<15:8>(v4404)
  t455 = (v4430 - 0x8)
  t456 = (extract<31:0>(v4421) + zext<?>(v4439))
  t457 = extract<63:56>(v4461)
  t458 = extract<55:48>(v4461)
  t459 = extract<47:40>(v4461)
  t460 = extract<39:32>(v4461)
  t461 = extract<31:24>(v4461)
  t462 = extract<23:16>(v4461)
  t463 = extract<15:8>(v4461)
  t464 = extract<63:56>(v4869)
  t465 = extract<55:48>(v4869)
  t466 = extract<47:40>(v4869)
  t467 = extract<39:32>(v4869)
  t468 = extract<31:24>(v4869)
  t469 = extract<23:16>(v4869)
  t470 = extract<15:8>(v4869)
  t471 = extract<63:56>(v4882)
  t472 = extract<55:48>(v4882)
  t473 = extract<47:40>(v4882)
  t474 = extract<39:32>(v4882)
  t475 = extract<31:24>(v4882)
  t476 = extract<23:16>(v4882)
  t477 = extract<15:8>(v4882)
  t478 = extract<63:56>(v4895)
  t479 = extract<55:48>(v4895)
  t480 = extract<47:40>(v4895)
  t481 = extract<39:32>(v4895)
  t482 = extract<31:24>(v4895)
  t483 = extract<23:16>(v4895)
  t484 = extract<15:8>(v4895)
  t485 = extract<63:56>(v4908)
  t486 = extract<55:48>(v4908)
  t487 = extract<47:40>(v4908)
  t488 = extract<39:32>(v4908)
  t489 = extract<31:24>(v4908)
  t490 = extract<23:16>(v4908)
  t491 = extract<15:8>(v4908)
  t492 = extract<63:56>(v4934)
  t493 = extract<55:48>(v4934)
  t494 = extract<47:40>(v4934)
  t495 = extract<39:32>(v4934)
  t496 = extract<31:24>(v4934)
  t497 = extract<23:16>(v4934)
  t498 = extract<15:8>(v4934)
  t499 = extract<31:0>(v6045)
  t500 = extract<31:0>(v6117)
  t501 = extract<31:0>(v6191)
  t502 = extract<63:56>(v6325)
  t503 = extract<55:48>(v6325)
  t504 = extract<47:40>(v6325)
  t505 = extract<39:32>(v6325)
  t506 = extract<31:24>(v6325)
  t507 = extract<23:16>(v6325)
  t508 = extract<15:8>(v6325)
  t509 = extract<31:0>(v6362)
  t510 = extract<63:56>(v6424)
  t511 = extract<55:48>(v6424)
  t512 = extract<47:40>(v6424)
  t513 = extract<39:32>(v6424)
  t514 = extract<31:24>(v6424)
  t515 = extract<23:16>(v6424)
  t516 = extract<15:8>(v6424)
  t517 = extract<31:0>(v6463)
  t518 = (((v6330 == 1) ? 0x1 : 0x0) & 0x1)
  t519 = zext<?>(v6491)
  t520 = (extract<31:0>(v6444) & v6492)
  t521 = extract<63:56>(v6496)
  t522 = extract<55:48>(v6496)
  t523 = extract<47:40>(v6496)
  t524 = extract<39:32>(v6496)
  t525 = extract<31:24>(v6495)
  t526 = extract<23:16>(v6495)
  t527 = extract<15:8>(v6495)
  t528 = extract<63:56>(v6527)
  t529 = extract<55:48>(v6527)
  t530 = extract<47:40>(v6527)
  t531 = extract<39:32>(v6527)
  t532 = extract<31:24>(v6527)
  t533 = extract<23:16>(v6527)
  t534 = extract<15:8>(v6527)
  t535 = extract<31:0>(v6808)
  t536 = extract<63:56>(v7120)
  t537 = extract<55:48>(v7120)
  t538 = extract<47:40>(v7120)
  t539 = extract<39:32>(v7120)
  t540 = extract<31:24>(v7120)
  t541 = extract<23:16>(v7120)
  t542 = extract<15:8>(v7120)
  t543 = extract<63:56>(v7248)
  t544 = extract<55:48>(v7248)
  t545 = extract<47:40>(v7248)
  t546 = extract<39:32>(v7248)
  t547 = extract<31:24>(v7248)
  t548 = extract<23:16>(v7248)
  t549 = extract<15:8>(v7248)
  t550 = (((v7323 == 0) ? 0x1 : 0x0) & 0x5a)
  t551 = zext<?>(v7341)
  t552 = extract<63:56>(v7443)
  t553 = extract<55:48>(v7443)
  t554 = extract<47:40>(v7443)
  t555 = extract<39:32>(v7443)
  t556 = extract<31:24>(v7443)
  t557 = extract<23:16>(v7443)
  t558 = extract<15:8>(v7443)
  t559 = extract<63:56>(v7843)
  t560 = extract<55:48>(v7843)
  t561 = extract<47:40>(v7843)
  t562 = extract<39:32>(v7843)
  t563 = extract<31:24>(v7843)
  t564 = extract<23:16>(v7843)
  t565 = extract<15:8>(v7843)
  t566 = extract<63:56>(v7856)
  t567 = extract<55:48>(v7856)
  t568 = extract<47:40>(v7856)
  t569 = extract<39:32>(v7856)
  t570 = extract<31:24>(v7856)
  t571 = extract<23:16>(v7856)
  t572 = extract<15:8>(v7856)
  t573 = extract<63:56>(v7301)
  t574 = extract<55:48>(v7301)
  t575 = extract<47:40>(v7301)
  t576 = extract<39:32>(v7301)
  t577 = extract<31:24>(v7301)
  t578 = extract<23:16>(v7301)
  t579 = extract<15:8>(v7301)
  t580 = extract<63:56>(v7362)
  t581 = extract<55:48>(v7362)
  t582 = extract<47:40>(v7362)
  t583 = extract<39:32>(v7362)
  t584 = extract<31:24>(v7362)
  t585 = extract<23:16>(v7362)
  t586 = extract<15:8>(v7362)
  t587 = extract<63:56>(v7891)
  t588 = extract<55:48>(v7891)
  t589 = extract<47:40>(v7891)
  t590 = extract<39:32>(v7891)
  t591 = extract<31:24>(v7891)
  t592 = extract<23:16>(v7891)
  t593 = extract<15:8>(v7891)
  t594 = extract<63:56>(v7702)
  t595 = extract<55:48>(v7702)
  t596 = extract<47:40>(v7702)
  t597 = extract<39:32>(v7702)
  t598 = extract<31:24>(v7702)
  t599 = extract<23:16>(v7702)
  t600 = extract<15:8>(v7702)
  t601 = extract<63:56>(v7724)
  t602 = extract<55:48>(v7724)
  t603 = extract<47:40>(v7724)
  t604 = extract<39:32>(v7724)
  t605 = extract<31:24>(v7724)
  t606 = extract<23:16>(v7724)
  t607 = extract<15:8>(v7724)
  t608 = extract<63:56>(v8086)
  t609 = extract<55:48>(v8086)
  t610 = extract<47:40>(v8086)
  t611 = extract<39:32>(v8086)
  t612 = extract<31:24>(v8086)
  t613 = extract<23:16>(v8086)
  t614 = extract<15:8>(v8086)
  t615 = extract<63:56>(v8179)
  t616 = extract<55:48>(v8179)
  t617 = extract<47:40>(v8179)
  t618 = extract<39:32>(v8179)
  t619 = extract<31:24>(v8179)
  t620 = extract<23:16>(v8179)
  t621 = extract<15:8>(v8179)
  t622 = extract<63:56>(v8274)
  t623 = extract<55:48>(v8274)
  t624 = extract<47:40>(v8274)
  t625 = extract<39:32>(v8274)
  t626 = extract<31:24>(v8274)
  t627 = extract<23:16>(v8274)
  t628 = extract<15:8>(v8274)
  t629 = extract<63:56>(v8307)
  t630 = extract<55:48>(v8307)
  t631 = extract<47:40>(v8307)
  t632 = extract<39:32>(v8307)
  t633 = extract<31:24>(v8307)
  t634 = extract<23:16>(v8307)
  t635 = extract<15:8>(v8307)
  t636 = extract<63:56>(v8544)
  t637 = extract<55:48>(v8544)
  t638 = extract<47:40>(v8544)
  t639 = extract<39:32>(v8544)
  t640 = extract<31:24>(v8544)
  t641 = extract<23:16>(v8544)
  t642 = extract<15:8>(v8544)
  t643 = extract<63:56>(v8552)
  t644 = extract<55:48>(v8552)
  t645 = extract<47:40>(v8552)
  t646 = extract<39:32>(v8552)
  t647 = extract<31:24>(v8552)
  t648 = extract<23:16>(v8552)
  t649 = extract<15:8>(v8552)
  t650 = extract<63:56>(v8584)
  t651 = extract<55:48>(v8584)
  t652 = extract<47:40>(v8584)
  t653 = extract<39:32>(v8584)
  t654 = extract<31:24>(v8584)
  t655 = extract<23:16>(v8584)
  t656 = extract<15:8>(v8584)
  t657 = extract<63:56>(v8582)
  t658 = extract<55:48>(v8582)
  t659 = extract<47:40>(v8582)
  t660 = extract<39:32>(v8582)
  t661 = extract<31:24>(v8582)
  t662 = extract<23:16>(v8582)
  t663 = extract<15:8>(v8582)
  t664 = extract<63:56>(v8666)
  t665 = extract<55:48>(v8666)
  t666 = extract<47:40>(v8666)
  t667 = extract<39:32>(v8666)
  t668 = extract<31:24>(v8666)
  t669 = extract<23:16>(v8666)
  t670 = extract<15:8>(v8666)
  t671 = extract<63:56>(v8703)
  t672 = extract<55:48>(v8703)
  t673 = extract<47:40>(v8703)
  t674 = extract<39:32>(v8703)
  t675 = extract<31:24>(v8703)
  t676 = extract<23:16>(v8703)
  t677 = extract<15:8>(v8703)
  t678 = extract<63:56>(v8716)
  t679 = extract<55:48>(v8716)
  t680 = extract<47:40>(v8716)
  t681 = extract<39:32>(v8716)
  t682 = extract<31:24>(v8716)
  t683 = extract<23:16>(v8716)
  t684 = extract<15:8>(v8716)
  t685 = (v8921 & v8906)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140247f1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401d5ca9: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1401d5cb1: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1401d5cb9: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1401d5ccb: mov rdi, r10
    rdi = v2782;

    // 0x1401d5cce: xor rdi, r8
    rdi = t1;

    // 0x1401d5cd1: imul rdi, r8
    rdi = t2;

    // 0x1401d5cd5: mov rsi, rdi
    rsi = v2799;

    // 0x1401d5cd8: shr rsi, 0x3c
    rsi = t3;

    // 0x1401d5ce4: mov r11, rdi
    r11 = v2799;

    // 0x1401d5ce9: shr r11, cl
    r11 = t4;

    // 0x1401d5cec: mov ecx, esi
    rcx = t5;

    // 0x1401d5cee: shr r11, cl
    r11 = t6;

    // 0x1401d5cf1: xor r11, rdi
    r11 = t7;

    // 0x1401d5cfe: mov r14, r10
    r14 = v2782;

    // 0x1401d5d01: xor r14, rbx
    r14 = t8;

    // 0x1401d5d04: imul r14, rbx
    r14 = t9;

    // 0x1401d5d08: mov rsi, r14
    rsi = v2868;

    // 0x1401d5d0b: shr rsi, 0x3c
    rsi = t10;

    // 0x1401d5d0f: mov rdi, r14
    rdi = v2868;

    // 0x1401d5d14: shr rdi, cl
    rdi = t11;

    // 0x1401d5d17: mov ecx, esi
    rcx = t12;

    // 0x1401d5d19: shr rdi, cl
    rdi = t13;

    // 0x1401d5d1c: imul r11, r8
    r11 = t14;

    // 0x1401d5d20: xor rdi, r14
    rdi = t15;

    // 0x1401d5d23: imul rdi, rbx
    rdi = t16;

    // 0x1401d5d27: xor rdi, r11
    rdi = t17;

    // 0x1401d5d34: sub r8, rdi
    r8 = t18;

    // 0x1401d5d59: mov r13, r10
    r13 = v2782;

    // 0x1401d5d5c: xor r13, r14
    r13 = t19;

    // 0x1401d5d5f: imul r13, r14
    r13 = t20;

    // 0x1401d5d63: mov rsi, r13
    rsi = v2973;

    // 0x1401d5d66: shr rsi, 0x3c
    rsi = t21;

    // 0x1401d5d6a: mov rbp, r13
    rbp = v2973;

    // 0x1401d5d6f: shr rbp, cl
    rbp = t22;

    // 0x1401d5d72: mov ecx, esi
    rcx = t23;

    // 0x1401d5d74: shr rbp, cl
    rbp = t24;

    // 0x1401d5d77: xor rbp, r13
    rbp = t25;

    // 0x1401d5d7a: imul rbp, r14
    rbp = t26;

    // 0x1401d5d7e: xor rbp, r11
    rbp = t27;

    // 0x1401d5d91: setne r14b
    r14 = t28;

    // 0x1401d5d95: or r14, r15
    r14 = v3042;

    // 0x1401d5da2: mov r13, r10
    r13 = v2782;

    // 0x1401d5da5: xor r13, r15
    r13 = t29;

    // 0x1401d5da8: imul r13, r15
    r13 = t30;

    // 0x1401d5dac: mov rsi, r13
    rsi = v3062;

    // 0x1401d5daf: shr rsi, 0x3c
    rsi = t31;

    // 0x1401d5db3: mov rbp, r13
    rbp = v3062;

    // 0x1401d5db8: shr rbp, cl
    rbp = t32;

    // 0x1401d5dbb: mov ecx, esi
    rcx = t33;

    // 0x1401d5dbd: shr rbp, cl
    rbp = t34;

    // 0x1401d5dc0: xor rbp, r13
    rbp = t35;

    // 0x1401d5dc3: imul rbp, r15
    rbp = t36;

    // 0x1401d5dc7: xor rbp, r11
    rbp = t37;

    // 0x1401d5dda: setne r15b
    r15 = t38;

    // 0x1401d5de8: xor r10, r13
    r10 = t39;

    // 0x1401d5deb: imul r10, r13
    r10 = t40;

    // 0x1401d5def: mov rsi, r10
    rsi = v3142;

    // 0x1401d5df2: shr rsi, 0x3c
    rsi = t41;

    // 0x1401d5df6: mov rbp, r10
    rbp = v3142;

    // 0x1401d5dfb: shr rbp, cl
    rbp = t42;

    // 0x1401d5dfe: mov ecx, esi
    rcx = t43;

    // 0x1401d5e00: shr rbp, cl
    rbp = t44;

    // 0x1401d5e03: xor rbp, r10
    rbp = t45;

    // 0x1401d5e06: imul rbp, r13
    rbp = t46;

    // 0x1401d5e0a: xor rbp, r11
    rbp = t47;

    // 0x1401d5e1c: setne sil
    rsi = t48;

    // 0x1401d5e20: or rsi, r15
    rsi = t49;

    // 0x1401d5e23: or rsi, r14
    rsi = t50;

    // 0x1401d5e26: imul r8, rsi
    r8 = t51;

    // 0x1401d5e34: mov r14, r9
    r14 = v2784;

    // 0x1401d5e37: xor r14, r11
    r14 = t52;

    // 0x1401d5e3a: imul r14, r11
    r14 = t53;

    // 0x1401d5e3e: mov rdx, r14
    rdx = v3242;

    // 0x1401d5e41: shr rdx, 0x3c
    rdx = t54;

    // 0x1401d5e49: mov r10, r14
    r10 = v3242;

    // 0x1401d5e4e: shr r10, cl
    r10 = t55;

    // 0x1401d5e51: mov ecx, edx
    rcx = t56;

    // 0x1401d5e53: shr r10, cl
    r10 = t57;

    // 0x1401d5e56: xor r10, r14
    r10 = t58;

    // 0x1401d5e59: imul r10, r11
    r10 = t59;

    // 0x1401d5e67: mov r15, r9
    r15 = v2784;

    // 0x1401d5e6a: xor r15, r14
    r15 = t60;

    // 0x1401d5e6d: imul r15, r14
    r15 = t61;

    // 0x1401d5e71: mov rdx, r15
    rdx = v3313;

    // 0x1401d5e74: shr rdx, 0x3c
    rdx = t62;

    // 0x1401d5e78: mov r11, r15
    r11 = v3313;

    // 0x1401d5e7d: shr r11, cl
    r11 = t63;

    // 0x1401d5e80: mov ecx, edx
    rcx = t64;

    // 0x1401d5e82: shr r11, cl
    r11 = t65;

    // 0x1401d5e85: xor r11, r15
    r11 = t66;

    // 0x1401d5e88: imul r11, r14
    r11 = t67;

    // 0x1401d5e8c: xor r10, r11
    r10 = t68;

    // 0x1401d5e99: xor r14, r10
    r14 = t69;

    // 0x1401d5ea6: mov r15, r9
    r15 = v2784;

    // 0x1401d5ea9: xor r15, r10
    r15 = t70;

    // 0x1401d5eac: imul r15, r10
    r15 = t71;

    // 0x1401d5eb0: mov rdx, r15
    rdx = v3385;

    // 0x1401d5eb3: shr rdx, 0x3c
    rdx = t72;

    // 0x1401d5eb7: mov r13, r15
    r13 = v3385;

    // 0x1401d5ebc: shr r13, cl
    r13 = t73;

    // 0x1401d5ebf: mov ecx, edx
    rcx = t74;

    // 0x1401d5ec1: shr r13, cl
    r13 = t75;

    // 0x1401d5ec4: xor r13, r15
    r13 = t76;

    // 0x1401d5ec7: imul r13, r10
    r13 = t77;

    // 0x1401d5ecb: xor r13, r11
    r13 = t78;

    // 0x1401d5ed8: xor rcx, r13
    rcx = t79;

    // 0x1401d5edb: or rcx, r14
    rcx = t80;

    // 0x1401d5ede: sete cl
    rcx = t81;

    // 0x1401d5eed: mov r14, r9
    r14 = v2784;

    // 0x1401d5ef0: xor r14, r10
    r14 = t82;

    // 0x1401d5ef3: imul r14, r10
    r14 = t83;

    // 0x1401d5ef7: mov rdx, r14
    rdx = v3473;

    // 0x1401d5efa: shr rdx, 0x3c
    rdx = t84;

    // 0x1401d5efe: mov r15, r14
    r15 = v3473;

    // 0x1401d5f03: shr r15, cl
    r15 = t85;

    // 0x1401d5f06: mov ecx, edx
    rcx = t86;

    // 0x1401d5f08: shr r15, cl
    r15 = t87;

    // 0x1401d5f0b: xor r15, r14
    r15 = t88;

    // 0x1401d5f0e: imul r15, r10
    r15 = t89;

    // 0x1401d5f12: xor r15, r11
    r15 = t90;

    // 0x1401d5f25: sete r10b
    r10 = t91;

    // 0x1401d5f33: xor r9, r15
    r9 = t92;

    // 0x1401d5f36: imul r9, r15
    r9 = t93;

    // 0x1401d5f3a: mov rdx, r9
    rdx = v3553;

    // 0x1401d5f3d: shr rdx, 0x3c
    rdx = t94;

    // 0x1401d5f41: mov r14, r9
    r14 = v3553;

    // 0x1401d5f46: shr r14, cl
    r14 = t95;

    // 0x1401d5f49: mov ecx, edx
    rcx = t96;

    // 0x1401d5f4b: shr r14, cl
    r14 = t97;

    // 0x1401d5f54: xor r14, r9
    r14 = t98;

    // 0x1401d5f57: imul r14, r15
    r14 = t99;

    // 0x1401d5f5b: xor r14, r11
    r14 = t100;

    // 0x1401d5f68: add rcx, r14
    rcx = t101;

    // 0x1401d5f6b: sub r14, rdi
    r14 = t102;

    // 0x1401d5f6e: sub r14, r8
    r14 = t103;

    // 0x1401d5f7b: add r9, r14
    r9 = t104;

    // 0x1401d5f7e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1401d5f82: add rdi, rdx
    rdi = t105;

    // 0x1401d5f85: add rdi, r8
    rdi = t106;

    // 0x1401d5f92: add rax, rdi
    rax = t107;

    // 0x1401d5f95: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1401d5fa1: add rax, r9
    rax = v3670;

    // 0x1401d5fa4: or rsi, r10
    rsi = v3220;

    // 0x1401d5fb5: imul r8, rsi
    r8 = t108;

    // 0x1401d5fb9: add r8, rdi
    r8 = t109;

    // 0x1401d5fbc: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1401d5fda: imul r8, rdi
    r8 = t110;

    // 0x1401d5fde: imul r8, rsi
    r8 = t111;

    // 0x1401d5fe2: add r8, rdi
    r8 = t112;

    // 0x1401d6034: add rdi, rcx
    rdi = v3815;

    // 0x1401d6049: imul rcx, rsi
    rcx = t113;

    // 0x1401d6057: add rdx, rcx
    rdx = t114;

    // 0x1401d605a: add rax, qword ptr [r12 + 0xc0]
    rax = t115;

    // 0x1401d6062: add rdx, rax
    rdx = t116;

    // 0x1401d6065: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v3879;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v3751;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v3823;

    // 0x1418a23a5: mov rax, rcx
    rax = v3901;

    // 0x1418a23a8: and rax, r10
    rax = t117;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t118;

    // 0x1418a23af: and rdx, r10
    rdx = t119;

    // 0x1418a23b2: mov r13, rcx
    r13 = v3901;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t120;

    // 0x1418a23bc: mov esi, r13d
    rsi = t121;

    // 0x1418a23bf: adc esi, 0
    rsi = t122;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t123;

    // 0x1418a23c6: or rsi, rdx
    rsi = t124;

    // 0x1418a23d6: seta dl
    rdx = t125;

    // 0x1418a240c: mov rdx, r9
    rdx = v4036;

    // 0x1418a240f: sub rdx, rsi
    rdx = t126;

    // 0x1418a2433: imul rdx, rdi
    rdx = t127;

    // 0x1418a243e: mov r11, rdx
    r11 = v4082;

    // 0x1418a2441: shr r11, 0x25
    r11 = t128;

    // 0x1418a2445: add rdx, 0x14
    rdx = t129;

    // 0x1418a2449: and rdx, r10
    rdx = t130;

    // 0x1418a2450: adc r11d, 0
    r11 = t131;

    // 0x1418a2454: shl r11, 0x25
    r11 = t132;

    // 0x1418a2458: or r11, rdx
    r11 = t133;

    // 0x1418a245b: mov rdx, r9
    rdx = v4036;

    // 0x1418a245e: sub rdx, r11
    rdx = t134;

    // 0x1418a2469: add rcx, 0x38
    rcx = t135;

    // 0x1418a246d: and rcx, r10
    rcx = t136;

    // 0x1418a2474: adc r13d, 0
    r13 = t137;

    // 0x1418a2478: shl r13, 0x25
    r13 = t138;

    // 0x1418a247c: or r13, rcx
    r13 = t139;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v4036;

    // 0x1418a249a: mov rdx, rcx
    rdx = v4236;

    // 0x1418a24b4: add r14, r8
    r14 = v4268;

    // 0x1418a24e9: add r8, rdx
    r8 = v4326;

    // 0x1418a24f3: mov rcx, r9
    rcx = v4036;

    // 0x1418a24f6: sub rcx, r13
    rcx = t140;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v3709;

    // 0x1418a251a: imul r8, rcx
    r8 = t141;

    // 0x1418a2525: mov rdx, r8
    rdx = v4404;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t142;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t143;

    // 0x1418a2530: and rcx, r10
    rcx = t144;

    // 0x1418a2537: adc edx, 0
    rdx = t145;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t146;

    // 0x1418a253e: or rdx, rcx
    rdx = t147;

    // 0x1418a2548: sub r9, rdx
    r9 = t148;

    // 0x1418a2574: mov rdi, rax
    rdi = v4524;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v3796;

    // 0x1418a258d: mov r12, r14
    r12 = v4534;

    // 0x1418a2597: mov rdx, r12
    rdx = v4558;

    // 0x1418a25a5: mov r15, r12
    r15 = v4558;

    // 0x1418a25c6: mov rdx, r14
    rdx = v4534;

    // 0x1418a25d0: mov r8, rdx
    r8 = v4638;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v4638;

    // 0x1418a25fd: mov r8, r14
    r8 = v4534;

    // 0x1418a2607: mov rdx, r8
    rdx = v4704;

    // 0x1418a260e: mov r9, r8
    r9 = v4704;

    // 0x1418a2663: mov rdx, r14
    rdx = v4534;

    // 0x1418a266d: mov r8, rdx
    r8 = v4834;

    // 0x1418a2674: mov r9, rdx
    r9 = v4834;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v3684;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v2406;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v3770;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v3783;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4048;

    // 0x1418a2714: mov rdx, r14
    rdx = v5034;

    // 0x1418a271b: mov r8, r14
    r8 = v5034;

    // 0x1418a275d: mov rsi, r10
    rsi = v4960;

    // 0x1418a2760: mov r15, r10
    r15 = v4960;

    // 0x1418a276a: mov rdx, r15
    rdx = v5143;

    // 0x1418a2771: mov r10, r15
    r10 = v5143;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4162;

    // 0x1418a2797: mov r8, rsi
    r8 = v5132;

    // 0x1418a279a: mov r12, rsi
    r12 = v5132;

    // 0x1418a27a4: mov rdx, r8
    rdx = v5204;

    // 0x1418a27ab: mov rsi, r8
    rsi = v5204;

    // 0x1418a27d3: mov r8, r12
    r8 = v5195;

    // 0x1418a27dd: mov rdx, r8
    rdx = v5277;

    // 0x1418a27e4: mov r9, r8
    r9 = v5277;

    // 0x1418a27fe: mov r14, rcx
    r14 = v5312;

    // 0x1418a2835: mov r8, r12
    r8 = v5195;

    // 0x1418a283f: mov rdx, r8
    rdx = v5390;

    // 0x1418a2846: mov r9, r8
    r9 = v5390;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v4768;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v3916;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v4374;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v4921;

    // 0x1418a28b9: mov r8, r10
    r8 = v5544;

    // 0x1418a28bc: xor r8, rsi
    r8 = v5542;

    // 0x1418a28c3: mov rdx, r8
    rdx = v5555;

    // 0x1418a28d1: mov rdi, r8
    rdi = v5555;

    // 0x1418a28ef: mov r9, r10
    r9 = v5544;

    // 0x1418a28f2: xor r9, r8
    r9 = v5616;

    // 0x1418a28f9: mov rdx, r9
    rdx = v5627;

    // 0x1418a2900: mov rsi, r9
    rsi = v5627;

    // 0x1418a292e: mov r8, r10
    r8 = v5544;

    // 0x1418a2931: mov r11, r10
    r11 = v5544;

    // 0x1418a2934: xor r8, rdi
    r8 = v5687;

    // 0x1418a293b: mov rdx, r8
    rdx = v5700;

    // 0x1418a2942: mov r10, r8
    r10 = v5700;

    // 0x1418a297c: mov r13, r14
    r13 = v5504;

    // 0x1418a297f: sub rdi, r14
    rdi = v5782;

    // 0x1418a2982: imul rdi, rdx
    rdi = v5786;

    // 0x1418a2997: mov r10, r11
    r10 = v5691;

    // 0x1418a299a: mov r14, r11
    r14 = v5691;

    // 0x1418a299d: xor r10, r9
    r10 = v5807;

    // 0x1418a29a4: mov rdx, r10
    rdx = v5820;

    // 0x1418a29ab: mov r11, r10
    r11 = v5820;

    // 0x1418a29d7: mov r10, rdx
    r10 = v5895;

    // 0x1418a29e7: mov r9, r14
    r9 = v5811;

    // 0x1418a29ea: xor r9, r8
    r9 = v5901;

    // 0x1418a29f1: mov rdx, r9
    rdx = v5912;

    // 0x1418a29f8: mov r11, r9
    r11 = v5912;

    // 0x1418a2a1d: add rdi, r13
    rdi = v5794;

    // 0x1418a2a20: mov rax, r11
    rax = v5974;

    // 0x1418a2a37: mov r10, rcx
    r10 = v6020;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v4895;

    // 0x1418a2a48: mov r9, r14
    r9 = v6028;

    // 0x1418a2a4b: xor r9, r8
    r9 = t149;

    // 0x1418a2a4e: imul r9, r8
    r9 = t150;

    // 0x1418a2a52: mov rdx, r9
    rdx = v6039;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t151;

    // 0x1418a2a60: mov rsi, r9
    rsi = v6039;

    // 0x1418a2a65: shr rsi, cl
    rsi = t152;

    // 0x1418a2a68: mov ecx, edx
    rcx = t153;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t154;

    // 0x1418a2a6d: add r10, rdi
    r10 = v5992;

    // 0x1418a2a70: mov r11, r10
    r11 = v6090;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v6028;

    // 0x1418a2a80: xor rbx, r10
    rbx = t155;

    // 0x1418a2a83: imul rbx, r10
    rbx = t156;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v6111;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t157;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v6111;

    // 0x1418a2a93: shr rdi, cl
    rdi = t158;

    // 0x1418a2a96: mov ecx, edx
    rcx = t159;

    // 0x1418a2a98: shr rdi, cl
    rdi = t160;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t161;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t162;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t163;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t164;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t165;

    // 0x1418a2ab6: mov r9, r14
    r9 = v6028;

    // 0x1418a2ab9: xor r9, r8
    r9 = t166;

    // 0x1418a2abc: imul r9, r8
    r9 = t167;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v6185;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t168;

    // 0x1418a2ac7: mov r10, r9
    r10 = v6185;

    // 0x1418a2acc: shr r10, cl
    r10 = t169;

    // 0x1418a2acf: mov ecx, edx
    rcx = t170;

    // 0x1418a2ad1: shr r10, cl
    r10 = t171;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t172;

    // 0x1418a2ae1: xor r10, r9
    r10 = t173;

    // 0x1418a2ae4: imul r10, r8
    r10 = t174;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t175;

    // 0x1418a2af5: xor rdx, r10
    rdx = t176;

    // 0x1418a2af8: mov r8, rdx
    r8 = v6248;

    // 0x1418a2afb: mov rsi, r15
    rsi = v5517;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t177;

    // 0x1418a2b1c: mov r15, r11
    r15 = v6098;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v6285;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v6308;

    // 0x1418a2b31: or r8, rcx
    r8 = t178;

    // 0x1418a2b3b: sete bl
    rbx = t179;

    // 0x1418a2b48: mov r8, r14
    r8 = v6028;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t180;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t181;

    // 0x1418a2b52: mov rdx, r8
    rdx = v6356;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t182;

    // 0x1418a2b59: mov r9, r8
    r9 = v6356;

    // 0x1418a2b5e: shr r9, cl
    r9 = t183;

    // 0x1418a2b61: mov ecx, edx
    rcx = t184;

    // 0x1418a2b63: shr r9, cl
    r9 = t185;

    // 0x1418a2b66: xor r9, r8
    r9 = t186;

    // 0x1418a2b69: imul r9, rsi
    r9 = t187;

    // 0x1418a2b6d: and bl, r10b
    rbx = t188;

    // 0x1418a2b70: xor r9, rdi
    r9 = t189;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t190;

    // 0x1418a2b89: sete cl
    rcx = t191;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v6442;

    // 0x1418a2b99: mov r8, r14
    r8 = v6028;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t192;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t193;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v6457;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t194;

    // 0x1418a2baa: mov r11, r8
    r11 = v6457;

    // 0x1418a2baf: shr r11, cl
    r11 = t195;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t196;

    // 0x1418a2bb4: shr r11, cl
    r11 = t197;

    // 0x1418a2bb7: movzx eax, bl
    rax = t198;

    // 0x1418a2bba: and r9d, eax
    r9 = t199;

    // 0x1418a2bbd: mov r10, r9
    r10 = v6496;

    // 0x1418a2bc4: xor r11, r8
    r11 = t200;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t201;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t202;

    // 0x1418a2bd5: mov rax, r11
    rax = v6527;

    // 0x1418a2bd8: sub rax, r15
    rax = t203;

    // 0x1418a2bdb: mov r14, r15
    r14 = v6293;

    // 0x1418a2be2: sub rax, r13
    rax = t204;

    // 0x1418a2bef: add r13, rax
    r13 = t205;

    // 0x1418a2bfc: mov r11, r12
    r11 = v5195;

    // 0x1418a2bff: mov r8, r12
    r8 = v5195;

    // 0x1418a2c09: mov rdx, r8
    rdx = v6599;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v3916;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v6599;

    // 0x1418a2c39: mov r8, r12
    r8 = v5195;

    // 0x1418a2c43: mov rdx, r8
    rdx = v6673;

    // 0x1418a2c4a: mov r9, r8
    r9 = v6673;

    // 0x1418a2c78: mov rdi, r12
    rdi = v5195;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v6744;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v6744;

    // 0x1418a2cad: imul r13, r10
    r13 = t206;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t207;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t208;

    // 0x1418a2cb8: and dl, r15b
    rdx = t209;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6308;

    // 0x1418a2cbf: add rsi, r13
    rsi = t210;

    // 0x1418a2cc2: add rsi, r14
    rsi = t211;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t212;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v6894;

    // 0x1418a2d02: mov r15, r12
    r15 = v6894;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4276;

    // 0x1418a2d56: mov r8, r11
    r8 = v6986;

    // 0x1418a2d5d: mov r12, r11
    r12 = v6986;

    // 0x1418a2d7b: mov rax, r12
    rax = v7039;

    // 0x1418a2d86: sub rax, r13
    rax = t213;

    // 0x1418a2d89: sub rax, rdi
    rax = v7064;

    // 0x1418a2d96: add rcx, rax
    rcx = t214;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t215;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v7090;

    // 0x1418a2daa: add rax, rsi
    rax = t216;

    // 0x1418a2db1: add rax, rcx
    rax = v7108;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v3916;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v6973;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v4882;

    // 0x1418a2ddb: sub rax, rsi
    rax = v7176;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v6848;

    // 0x1418a2e00: or r9, r14
    r9 = v7021;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v6496;

    // 0x1418a2e07: imul rax, r9
    rax = t217;

    // 0x1418a2e0b: add rax, rsi
    rax = v7244;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v4895;

    // 0x1418a2e16: sub rax, rdx
    rax = t218;

    // 0x1418a2e23: add rsi, rax
    rsi = t219;

    // 0x1418a2e33: imul rsi, r9
    rsi = t220;

    // 0x1418a2e37: add r13, rsi
    r13 = t221;

    // 0x1418a2e3a: or r14, r8
    r14 = v7197;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v6424;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t222;

    // 0x1418a2e4b: setne bl
    rbx = t223;

    // 0x1418a2e4e: or bl, dil
    rbx = t223;

    // 0x1418a2e51: and bl, r10b
    rbx = t224;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t225;

    // 0x1418a2e58: or r8, r14
    r8 = v7343;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t226;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t227;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t228;

    // 0x1418a2e78: mov rsi, r15
    rsi = v6973;

    // 0x1418a2e9d: or r15, rsi
    r15 = v7415;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v4908;

    // 0x1418a2ea4: sub rax, r15
    rax = v7429;

    // 0x1418a2ea7: imul rax, r9
    rax = t229;

    // 0x1418a2eab: add rax, r15
    rax = v7439;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v5195;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v4921;

    // 0x1418a2ed9: add r15, r14
    r15 = v7466;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v5443;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v4345;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v5366;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5005;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v7521;

    // 0x1418a2f22: or rcx, rax
    rcx = v7528;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v5769;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v7542;

    // 0x1418a2f31: or rcx, rax
    rcx = v7535;

    // 0x1418a2f34: mov rax, r15
    rax = v7478;

    // 0x1418a2f37: imul rcx, r15
    rcx = v7478;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5178;

    // 0x1418a2f45: add rbx, r14
    rbx = v7575;

    // 0x1418a2f50: sub rax, rbx
    rax = v7597;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v6496;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v7613;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4947;

    // 0x1418a2f6a: add rsi, r14
    rsi = v7628;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v7632;

    // 0x1418a2f73: add rcx, rbx
    rcx = v7593;

    // 0x1418a2f76: sub rsi, rax
    rsi = v7648;

    // 0x1418a2f79: add rcx, rax
    rcx = v7622;

    // 0x1418a2f81: add rcx, rsi
    rcx = v7680;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t230;

    // 0x1418a2f96: imul rsi, r8
    rsi = t231;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t232;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v4934;

    // 0x1418a2fa8: sub rax, rdi
    rax = v7710;

    // 0x1418a2fab: imul rax, r9
    rax = t233;

    // 0x1418a2faf: add rax, rdi
    rax = v7720;

    // 0x1418a2fc3: mov r9, r10
    r9 = v7626;

    // 0x1418a2fc6: mov r15, r10
    r15 = v7626;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v4461;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v4487;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v4608;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v2673;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v7120;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v7248;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7443;

    // 0x1418a3069: mov rdx, rcx
    rdx = v7970;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5484;

    // 0x1418a307a: add rdx, rsi
    rdx = v7963;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v4869;

    // 0x1418a3081: mov rsi, r8
    rsi = v7996;

    // 0x1418a3084: sub rsi, rdx
    rsi = t234;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t235;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7544;

    // 0x1418a309f: imul rdi, r9
    rdi = v8018;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t236;

    // 0x1418a30b3: add rdi, rsi
    rdi = t237;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v6496;

    // 0x1418a30ba: imul rdi, rax
    rdi = t238;

    // 0x1418a30be: add rdi, rdx
    rdi = t239;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t240;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v7021;

    // 0x1418a30cc: add rcx, rdi
    rcx = v8064;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4232;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t241;

    // 0x1418a30e1: mov rdi, r8
    rdi = v7996;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v8111;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t242;

    // 0x1418a30f8: add rsi, rcx
    rsi = v8107;

    // 0x1418a3105: sub rcx, rsi
    rcx = t243;

    // 0x1418a3108: imul rcx, r9
    rcx = v8137;

    // 0x1418a310c: add rcx, rsi
    rcx = t244;

    // 0x1418a310f: sub rdx, rcx
    rdx = t245;

    // 0x1418a311c: add rsi, rcx
    rsi = t246;

    // 0x1418a3123: add rsi, rdx
    rsi = v8167;

    // 0x1418a3137: add rcx, rdi
    rcx = t247;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4748;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t248;

    // 0x1418a3152: sub rsi, rdx
    rsi = t249;

    // 0x1418a3155: imul rsi, r9
    rsi = v8222;

    // 0x1418a3159: sub r12, rsi
    r12 = t250;

    // 0x1418a3166: add rdi, r12
    rdi = t251;

    // 0x1418a3169: add rsi, rdx
    rsi = t252;

    // 0x1418a3176: add rdx, rsi
    rdx = t253;

    // 0x1418a317d: add rdx, rdi
    rdx = v8262;

    // 0x1418a319d: add rcx, rdx
    rcx = v8200;

    // 0x1418a31bf: add rdx, rcx
    rdx = v8332;

    // 0x1418a31c2: imul rdx, r9
    rdx = v8334;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8356;

    // 0x1418a31eb: imul rdi, rax
    rdi = t254;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t255;

    // 0x1418a31fc: add r8, rcx
    r8 = t256;

    // 0x1418a3212: sub rcx, r8
    rcx = v8390;

    // 0x1418a3215: add rcx, r9
    rcx = t257;

    // 0x1418a321c: add r10, rbx
    r10 = v8105;

    // 0x1418a3225: add r10, rdi
    r10 = t258;

    // 0x1418a3228: add r10, r8
    r10 = v8462;

    // 0x1418a322b: add r10, rcx
    r10 = v8470;

    // 0x1418a3238: add rcx, r10
    rcx = t259;

    // 0x1418a323b: add rcx, r14
    rcx = t260;

    // 0x1418a323e: mov r12, r11
    r12 = v7841;

    // 0x1418a3248: pop rbp
    rbp = v3874;

    // 0x1403a06c4: mov rsp, r12
    rsp = v8504;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7856;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7301;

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
    r9 = v7891;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7684;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7702;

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
    rdx = v7724;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8538;

    // 0x14014ff7b: mov rax, rcx
    rax = v8532;

    // 0x14014ff88: mov r10, rsi
    r10 = v8666;

    // 0x14014ff8b: imul r10, r8
    r10 = t261;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8674;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t262;

    // 0x14014ff96: mov rcx, r10
    rcx = v8674;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t263;

    // 0x14014ff9d: shr rbx, cl
    rbx = t264;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8588;

    // 0x14014ffa3: xor rbx, r10
    rbx = t265;

    // 0x14014ffa6: imul rbx, r8
    rbx = t266;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t267;

    // 0x14014ffad: shl rax, 0x30
    rax = t268;

    // 0x14014ffb1: or rax, r9
    rax = t269;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t270;

    // 0x14014ffc9: neg rcx
    rcx = t271;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t272;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t273;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t274;

    // 0x14014fff8: imul rdx, rbx
    rdx = t275;

    // 0x140150003: sub r9, rdx
    r9 = t276;

    // 0x140150006: mov rdx, rax
    rdx = v8730;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v8793;

    // 0x140097d94: mov rax, rcx
    rax = v8770;

    // 0x140097da1: mov r10, rcx
    r10 = v8770;

    // 0x140097da4: imul r10, rdx
    r10 = t277;

    // 0x140097da8: mov rsi, r10
    rsi = v8851;

    // 0x140097dab: shr rsi, 0x20
    rsi = t278;

    // 0x140097daf: mov rcx, r10
    rcx = v8851;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t279;

    // 0x140097db6: shr rsi, cl
    rsi = t280;

    // 0x140097db9: xor rsi, r10
    rsi = t281;

    // 0x140097dbc: imul rsi, rdx
    rsi = t282;

    // 0x140097dc0: xor rsi, rax
    rsi = t283;

    // 0x140097dcd: imul rax, rsi
    rax = t284;

    // 0x140097ddb: xor rcx, rax
    rcx = t285;

    // 0x140097de8: imul rax, rsi
    rax = t286;

    // 0x140097df6: xor r11, rax
    r11 = t287;

    // 0x140097e03: imul rax, rsi
    rax = t288;

    // 0x140097e11: xor rsi, rax
    rsi = t289;

    // 0x140097e14: mov r10, rcx
    r10 = v8906;

    // 0x140097e1c: mov rax, r10
    rax = v8943;

    // 0x140097e1f: mul r9
    rax = t290;
    rdx = t291;

    // 0x140097e22: div r8
    rax = t292;
    rdx = t293;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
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
    *(uint8_t*)0x7fff001fee77 = t301;
    *(uint8_t*)0x7fff001fee76 = t302;
    *(uint8_t*)0x7fff001fee75 = t303;
    *(uint8_t*)0x7fff001fee74 = t304;
    *(uint8_t*)0x7fff001fee73 = t305;
    *(uint8_t*)0x7fff001fee72 = t306;
    *(uint8_t*)0x7fff001fee71 = t307;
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
    *(uint8_t*)0x7fff001fee97 = t308;
    *(uint8_t*)0x7fff001fee96 = t309;
    *(uint8_t*)0x7fff001fee95 = t310;
    *(uint8_t*)0x7fff001fee94 = t311;
    *(uint8_t*)0x7fff001fee93 = t312;
    *(uint8_t*)0x7fff001fee92 = t313;
    *(uint8_t*)0x7fff001fee91 = t314;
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
    *(uint8_t*)0x7fff001feecf = t315;
    *(uint8_t*)0x7fff001feece = t316;
    *(uint8_t*)0x7fff001feecd = t317;
    *(uint8_t*)0x7fff001feecc = t318;
    *(uint8_t*)0x7fff001feecb = t319;
    *(uint8_t*)0x7fff001feeca = t320;
    *(uint8_t*)0x7fff001feec9 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t336;
    *(uint8_t*)0x7fff001fef3e = t337;
    *(uint8_t*)0x7fff001fef3d = t338;
    *(uint8_t*)0x7fff001fef3c = t339;
    *(uint8_t*)0x7fff001fef3b = t340;
    *(uint8_t*)0x7fff001fef3a = t341;
    *(uint8_t*)0x7fff001fef39 = t342;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t343;
    *(uint8_t*)0x7fff001fef46 = t344;
    *(uint8_t*)0x7fff001fef45 = t345;
    *(uint8_t*)0x7fff001fef44 = t346;
    *(uint8_t*)0x7fff001fef43 = t347;
    *(uint8_t*)0x7fff001fef42 = t348;
    *(uint8_t*)0x7fff001fef41 = t349;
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
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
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
    *(uint8_t*)0x7fff001fef97 = t357;
    *(uint8_t*)0x7fff001fef96 = t358;
    *(uint8_t*)0x7fff001fef95 = t359;
    *(uint8_t*)0x7fff001fef94 = t360;
    *(uint8_t*)0x7fff001fef93 = t361;
    *(uint8_t*)0x7fff001fef92 = t362;
    *(uint8_t*)0x7fff001fef91 = t363;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t364;
    *(uint8_t*)0x7fff001fef9e = t365;
    *(uint8_t*)0x7fff001fef9d = t366;
    *(uint8_t*)0x7fff001fef9c = t367;
    *(uint8_t*)0x7fff001fef9b = t368;
    *(uint8_t*)0x7fff001fef9a = t369;
    *(uint8_t*)0x7fff001fef99 = t370;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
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

    // 0x14043ef15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140247f2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140247f3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401d5ca8: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401d5cec: mov ecx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1401d5d17: mov ecx, esi
    *(bytes<0>*)<sym> = t379;

    // 0x1401d5d43: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe480da649b009968;

    // 0x1401d5d72: mov ecx, esi
    *(bytes<0>*)<sym> = t380;

    // 0x1401d5d8e: cmp rbp, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x1401d5dbb: mov ecx, esi
    *(bytes<0>*)<sym> = t382;

    // 0x1401d5dd7: cmp rbp, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1401d5dfe: mov ecx, esi
    *(bytes<0>*)<sym> = t384;

    // 0x1401d5e19: cmp rbp, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x1401d5e51: mov ecx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1401d5e80: mov ecx, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1401d5ebf: mov ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1401d5f06: mov ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1401d5f22: cmp r15, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x1401d5f49: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1401d5fc4: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v3684;

    // 0x1401d5fc8: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t399;
    *(uint8_t*)0x7fff001feeee = t400;
    *(uint8_t*)0x7fff001feeed = t401;
    *(uint8_t*)0x7fff001feeec = t402;
    *(uint8_t*)0x7fff001feeeb = t403;
    *(uint8_t*)0x7fff001feeea = t404;
    *(uint8_t*)0x7fff001feee9 = t405;
    *(uint64_t*)0x7fff001feee8 = v3709;

    // 0x1401d5fe5: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v3751;

    // 0x1401d5ff7: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v3770;

    // 0x1401d6009: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v3783;

    // 0x1401d601b: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v3796;

    // 0x1401d6037: mov qword ptr [r12 + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v3823;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v3874;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t420;
    *(uint8_t*)0x7fff001fece6 = t421;
    *(uint8_t*)0x7fff001fece5 = t422;
    *(uint8_t*)0x7fff001fece4 = t423;
    *(uint8_t*)0x7fff001fece3 = t424;
    *(uint8_t*)0x7fff001fece2 = t425;
    *(uint8_t*)0x7fff001fece1 = t426;
    *(uint64_t*)0x7fff001fece0 = v3903;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t427;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4048;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t430;
    *(uint8_t*)0x7fff001fecee = t431;
    *(uint8_t*)0x7fff001feced = t432;
    *(uint8_t*)0x7fff001fecec = t433;
    *(uint8_t*)0x7fff001feceb = t434;
    *(uint8_t*)0x7fff001fecea = t435;
    *(uint8_t*)0x7fff001fece9 = t436;
    *(uint64_t*)0x7fff001fece8 = v4082;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t437;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t438;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4162;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t439;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t440;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v4276;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v4232;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v4345;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4374;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t441;
    *(uint8_t*)0x7fff001fed2e = t442;
    *(uint8_t*)0x7fff001fed2d = t443;
    *(uint8_t*)0x7fff001fed2c = t444;
    *(uint8_t*)0x7fff001fed2b = t445;
    *(uint8_t*)0x7fff001fed2a = t446;
    *(uint8_t*)0x7fff001fed29 = t447;
    *(uint64_t*)0x7fff001fed28 = v4389;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t448;
    *(uint8_t*)0x7fff001fed26 = t449;
    *(uint8_t*)0x7fff001fed25 = t450;
    *(uint8_t*)0x7fff001fed24 = t451;
    *(uint8_t*)0x7fff001fed23 = t452;
    *(uint8_t*)0x7fff001fed22 = t453;
    *(uint8_t*)0x7fff001fed21 = t454;
    *(uint64_t*)0x7fff001fed20 = v4404;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t455;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t456;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t457;
    *(uint8_t*)0x7fff001fed06 = t458;
    *(uint8_t*)0x7fff001fed05 = t459;
    *(uint8_t*)0x7fff001fed04 = t460;
    *(uint8_t*)0x7fff001fed03 = t461;
    *(uint8_t*)0x7fff001fed02 = t462;
    *(uint8_t*)0x7fff001fed01 = t463;
    *(uint64_t*)0x7fff001fed00 = v4461;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4487;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v3916;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4608;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v4748;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4768;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4810;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v4869;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t471;
    *(uint8_t*)0x7fff001fede6 = t472;
    *(uint8_t*)0x7fff001fede5 = t473;
    *(uint8_t*)0x7fff001fede4 = t474;
    *(uint8_t*)0x7fff001fede3 = t475;
    *(uint8_t*)0x7fff001fede2 = t476;
    *(uint8_t*)0x7fff001fede1 = t477;
    *(uint64_t*)0x7fff001fede0 = v4882;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t478;
    *(uint8_t*)0x7fff001fedd6 = t479;
    *(uint8_t*)0x7fff001fedd5 = t480;
    *(uint8_t*)0x7fff001fedd4 = t481;
    *(uint8_t*)0x7fff001fedd3 = t482;
    *(uint8_t*)0x7fff001fedd2 = t483;
    *(uint8_t*)0x7fff001fedd1 = t484;
    *(uint64_t*)0x7fff001fedd0 = v4895;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v4908;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4921;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t492;
    *(uint8_t*)0x7fff001fed36 = t493;
    *(uint8_t*)0x7fff001fed35 = t494;
    *(uint8_t*)0x7fff001fed34 = t495;
    *(uint8_t*)0x7fff001fed33 = t496;
    *(uint8_t*)0x7fff001fed32 = t497;
    *(uint8_t*)0x7fff001fed31 = t498;
    *(uint64_t*)0x7fff001fed30 = v4934;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v4947;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5005;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5101;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5178;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v5312;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5366;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v5443;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5484;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v5178;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5769;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5945;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v5974;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6295;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6308;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t502;
    *(uint8_t*)0x7fff001fed9e = t503;
    *(uint8_t*)0x7fff001fed9d = t504;
    *(uint8_t*)0x7fff001fed9c = t505;
    *(uint8_t*)0x7fff001fed9b = t506;
    *(uint8_t*)0x7fff001fed9a = t507;
    *(uint8_t*)0x7fff001fed99 = t508;
    *(uint64_t*)0x7fff001fed98 = v6325;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t510;
    *(uint8_t*)0x7fff001feda6 = t511;
    *(uint8_t*)0x7fff001feda5 = t512;
    *(uint8_t*)0x7fff001feda4 = t513;
    *(uint8_t*)0x7fff001feda3 = t514;
    *(uint8_t*)0x7fff001feda2 = t515;
    *(uint8_t*)0x7fff001feda1 = t516;
    *(uint64_t*)0x7fff001feda0 = v6424;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v6496;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t528;
    *(uint8_t*)0x7fff001fed96 = t529;
    *(uint8_t*)0x7fff001fed95 = t530;
    *(uint8_t*)0x7fff001fed94 = t531;
    *(uint8_t*)0x7fff001fed93 = t532;
    *(uint8_t*)0x7fff001fed92 = t533;
    *(uint8_t*)0x7fff001fed91 = t534;
    *(uint64_t*)0x7fff001fed90 = v6527;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v6293;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6848;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v5195;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t536;
    *(uint8_t*)0x7fff001fee0e = t537;
    *(uint8_t*)0x7fff001fee0d = t538;
    *(uint8_t*)0x7fff001fee0c = t539;
    *(uint8_t*)0x7fff001fee0b = t540;
    *(uint8_t*)0x7fff001fee0a = t541;
    *(uint8_t*)0x7fff001fee09 = t542;
    *(uint64_t*)0x7fff001fee08 = v7120;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7021;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t543;
    *(uint8_t*)0x7fff001fede6 = t544;
    *(uint8_t*)0x7fff001fede5 = t545;
    *(uint8_t*)0x7fff001fede4 = t546;
    *(uint8_t*)0x7fff001fede3 = t547;
    *(uint8_t*)0x7fff001fede2 = t548;
    *(uint8_t*)0x7fff001fede1 = t549;
    *(uint64_t*)0x7fff001fede0 = v7248;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t552;
    *(uint8_t*)0x7fff001fedde = t553;
    *(uint8_t*)0x7fff001feddd = t554;
    *(uint8_t*)0x7fff001feddc = t555;
    *(uint8_t*)0x7fff001feddb = t556;
    *(uint8_t*)0x7fff001fedda = t557;
    *(uint8_t*)0x7fff001fedd9 = t558;
    *(uint64_t*)0x7fff001fedd8 = v7443;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7544;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7792;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v7843;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v7856;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
    *(uint64_t*)0x7fff001fee70 = v7301;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t580;
    *(uint8_t*)0x7fff001feeee = t581;
    *(uint8_t*)0x7fff001feeed = t582;
    *(uint8_t*)0x7fff001feeec = t583;
    *(uint8_t*)0x7fff001feeeb = t584;
    *(uint8_t*)0x7fff001feeea = t585;
    *(uint8_t*)0x7fff001feee9 = t586;
    *(uint64_t*)0x7fff001feee8 = v7362;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t587;
    *(uint8_t*)0x7fff001fef2e = t588;
    *(uint8_t*)0x7fff001fef2d = t589;
    *(uint8_t*)0x7fff001fef2c = t590;
    *(uint8_t*)0x7fff001fef2b = t591;
    *(uint8_t*)0x7fff001fef2a = t592;
    *(uint8_t*)0x7fff001fef29 = t593;
    *(uint64_t*)0x7fff001fef28 = v7891;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7684;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t594;
    *(uint8_t*)0x7fff001fef66 = t595;
    *(uint8_t*)0x7fff001fef65 = t596;
    *(uint8_t*)0x7fff001fef64 = t597;
    *(uint8_t*)0x7fff001fef63 = t598;
    *(uint8_t*)0x7fff001fef62 = t599;
    *(uint8_t*)0x7fff001fef61 = t600;
    *(uint64_t*)0x7fff001fef60 = v7702;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v7724;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v8086;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t615;
    *(uint8_t*)0x7fff001fefe6 = t616;
    *(uint8_t*)0x7fff001fefe5 = t617;
    *(uint8_t*)0x7fff001fefe4 = t618;
    *(uint8_t*)0x7fff001fefe3 = t619;
    *(uint8_t*)0x7fff001fefe2 = t620;
    *(uint8_t*)0x7fff001fefe1 = t621;
    *(uint64_t*)0x7fff001fefe0 = v8179;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v8274;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t629;
    *(uint8_t*)0x7fff001feff6 = t630;
    *(uint8_t*)0x7fff001feff5 = t631;
    *(uint8_t*)0x7fff001feff4 = t632;
    *(uint8_t*)0x7fff001feff3 = t633;
    *(uint8_t*)0x7fff001feff2 = t634;
    *(uint8_t*)0x7fff001feff1 = t635;
    *(uint64_t*)0x7fff001feff0 = v8307;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t636;
    *(uint8_t*)0x7fff001feff6 = t637;
    *(uint8_t*)0x7fff001feff5 = t638;
    *(uint8_t*)0x7fff001feff4 = t639;
    *(uint8_t*)0x7fff001feff3 = t640;
    *(uint8_t*)0x7fff001feff2 = t641;
    *(uint8_t*)0x7fff001feff1 = t642;
    *(uint64_t*)0x7fff001feff0 = v8544;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v8552;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t650;
    *(uint8_t*)0x7fff001fefe6 = t651;
    *(uint8_t*)0x7fff001fefe5 = t652;
    *(uint8_t*)0x7fff001fefe4 = t653;
    *(uint8_t*)0x7fff001fefe3 = t654;
    *(uint8_t*)0x7fff001fefe2 = t655;
    *(uint8_t*)0x7fff001fefe1 = t656;
    *(uint64_t*)0x7fff001fefe0 = v8584;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t657;
    *(uint8_t*)0x7fff001fefde = t658;
    *(uint8_t*)0x7fff001fefdd = t659;
    *(uint8_t*)0x7fff001fefdc = t660;
    *(uint8_t*)0x7fff001fefdb = t661;
    *(uint8_t*)0x7fff001fefda = t662;
    *(uint8_t*)0x7fff001fefd9 = t663;
    *(uint64_t*)0x7fff001fefd8 = v8582;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t664;
    *(uint8_t*)0x7fff001fefa6 = t665;
    *(uint8_t*)0x7fff001fefa5 = t666;
    *(uint8_t*)0x7fff001fefa4 = t667;
    *(uint8_t*)0x7fff001fefa3 = t668;
    *(uint8_t*)0x7fff001fefa2 = t669;
    *(uint8_t*)0x7fff001fefa1 = t670;
    *(uint64_t*)0x7fff001fefa0 = v8666;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t671;
    *(uint8_t*)0x7fff001fef9e = t672;
    *(uint8_t*)0x7fff001fef9d = t673;
    *(uint8_t*)0x7fff001fef9c = t674;
    *(uint8_t*)0x7fff001fef9b = t675;
    *(uint8_t*)0x7fff001fef9a = t676;
    *(uint8_t*)0x7fff001fef99 = t677;
    *(uint64_t*)0x7fff001fef98 = v8703;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t678;
    *(uint8_t*)0x7fff001fef96 = t679;
    *(uint8_t*)0x7fff001fef95 = t680;
    *(uint8_t*)0x7fff001fef94 = t681;
    *(uint8_t*)0x7fff001fef93 = t682;
    *(uint8_t*)0x7fff001fef92 = t683;
    *(uint8_t*)0x7fff001fef91 = t684;
    *(uint64_t*)0x7fff001fef90 = v8716;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t685;
```
