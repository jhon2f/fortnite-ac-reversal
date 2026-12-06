# Devirtualized pseudocode — chain driver_140455b89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455b89` |
| seed | `0x5523bd724ab5a682` |
| insns_emulated | `4000` |
| expected_insns | `2221` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25332` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2107 |
| raw mem_writes | 5262 |
| stmts after lifting | 4089 |
| constant-only writes before fold | 2402 |
| constant-only writes after fold  | 2402 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1739 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x6
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25334
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2834)
    t2 = (v2809 >> 0x18)
    t3 = (v2883 & v2861)
    t4 = (v2925 & v2861)
    t5 = (v2959 >> 0x27)
    t6 = (v2794 >> 0x26)
    t7 = zext<?>(v3006)
    t8 = (v2951 & v2861)
    t9 = (v3030 << 0x27)
   t10 = (v3038 | v3015)
   t11 = (v3045 - v3063)
   t12 = (v3077 & v2861)
   t13 = (v3086 + v2811)
   t14 = (v3088 & v2861)
   t15 = (v2811 >> 0x27)
   t16 = zext<?>(v3118)
   t17 = zext<?>(v3121)
   t18 = (v3122 << 0x27)
   t19 = (v3137 - v3063)
   t20 = (v3139 + v3130)
   t21 = (v3353 * v3351)
   t22 = (v3347 + v3422)
   t23 = zext<?>(v3542)
   t24 = (v3543 << 0x27)
   t25 = (v3551 | v3096)
   t26 = (v3579 - v3558)
   t27 = (v3639 - v3589)
   t28 = (v3647 - v3613)
   t29 = (v3663 + v3655)
   t30 = (v3888 ^ v3884)
   t31 = (v3890 * v3884)
   t32 = (v3901 >> 0x3c)
   t33 = (v3927 >> 0x16)
   t34 = zext<?>(v3938)
   t35 = (v3931 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t36 = (v3941 ^ v3897)
   t37 = (v3948 * v3884)
   t38 = (v3961 ^ v3959)
   t39 = (v3963 * v3959)
   t40 = (v3974 >> 0x3c)
   t41 = (v3983 >> 0x16)
   t42 = zext<?>(v3994)
   t43 = (v3987 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t44 = (v3997 ^ v3970)
   t45 = (v4004 * v3959)
   t46 = (v4011 ^ v3955)
   t47 = (v4022 + v4015)
   t48 = (v4034 ^ v4032)
   t49 = (v4036 * v4032)
   t50 = (v4047 >> 0x3c)
   t51 = (v4056 >> 0x16)
   t52 = zext<?>(v4067)
   t53 = (v4060 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t54 = (v4070 ^ v4043)
   t55 = (v4077 * v4032)
   t56 = (v4084 ^ v3955)
   t57 = (v4095 ^ v4088)
   t58 = (v4106 ^ v4104)
   t59 = (v4108 * v4104)
   t60 = (v4119 >> 0x3c)
   t61 = (v4128 >> 0x16)
   t62 = zext<?>(v4139)
   t63 = (v4132 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t64 = (v4142 ^ v4115)
   t65 = (v4149 * v4104)
   t66 = (v4156 ^ v3955)
   t67 = (v4167 ^ v4160)
   t68 = (v4169 | v4097)
   t69 = concat(0x0, ((v4203 == 1) ? 0x1 : 0x0))
   t70 = (v4209 ^ v4207)
   t71 = (v4211 * v4207)
   t72 = (v4222 >> 0x3c)
   t73 = (v4231 >> 0x16)
   t74 = zext<?>(v4242)
   t75 = (v4235 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t76 = (v4245 ^ v4218)
   t77 = (v4252 * v4207)
   t78 = (v4259 ^ v3955)
   t79 = concat(0x0, ((v4285 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4367)
   t81 = (v4024 * v4368)
   t82 = (v4604 - v4576)
   t83 = concat(extract<63:8>(v4576), 0x0)
   t84 = (v4614 + v4576)
   t85 = (v5173 - v5165)
   t86 = (v5194 + v5175)
   t87 = (v5473 - v5309)
   t88 = (v5696 - v5483)
   t89 = (v5703 - v5502)
   t90 = (v5749 ^ v5745)
   t91 = (v5751 * v5745)
   t92 = (v5762 >> 0x3c)
   t93 = (v5788 >> 0x18)
   t94 = zext<?>(v5799)
   t95 = (v5792 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t96 = (v5809 + v5724)
   t97 = (v5821 ^ v5819)
   t98 = (v5823 * v5819)
   t99 = (v5834 >> 0x3c)
  t100 = (v5843 >> 0x18)
  t101 = zext<?>(v5854)
  t102 = (v5847 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
  t103 = (v5802 ^ v5758)
  t104 = (v5864 * v5745)
  t105 = (v5857 ^ v5830)
  t106 = (v5875 * v5819)
  t107 = (v5871 ^ v5882)
  t108 = (v5895 ^ v5893)
  t109 = (v5897 * v5893)
  t110 = (v5908 >> 0x3c)
  t111 = (v5917 >> 0x18)
  t112 = zext<?>(v5928)
  t113 = (v5921 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
  t114 = (v5938 ^ v5886)
  t115 = (v5931 ^ v5904)
  t116 = (v5947 * v5893)
  t117 = (v5954 ^ v5882)
  t118 = (v5965 ^ v5958)
  t119 = (v5989 + v5711)
  t120 = (v5999 - v5991)
  t121 = (v5967 | v5940)
  t122 = (v6035 + v6033)
  t123 = concat(0x458387, ((v6031 == 1) ? 0x1 : 0x0))
  t124 = (v6058 ^ v6056)
  t125 = (v6060 * v6056)
  t126 = (v6071 >> 0x3c)
  t127 = (v6080 >> 0x18)
  t128 = zext<?>(v6091)
  t129 = (v6084 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t130 = (v6094 ^ v6067)
  t131 = (v6125 * v6056)
  t132 = (v6132 ^ v5882)
  t133 = concat(0x0, ((v6158 == 1) ? 0x1 : 0x0))
  t134 = (v5747 ^ v6164)
  t135 = (v6166 * v6164)
  t136 = (v6177 >> 0x3c)
  t137 = (v6186 >> 0x18)
  t138 = zext<?>(v6197)
  t139 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t140 = (v6200 ^ v6173)
  t141 = (v6216 * v6164)
  t142 = (v6223 ^ v5882)
  t143 = (v6227 - v5483)
  t144 = (v6234 - v5502)
  t145 = (v6266 + v6258)
  t146 = (v5991 + v3241)
  t147 = (v6292 + v6284)
  t148 = (v6364 - v6410)
  t149 = (v6410 + v3402)
  t150 = (v6430 + v6422)
  t151 = (v6481 - v6483)
  t152 = -(v7271)
  t153 = (v7329 * v7331)
  t154 = (v7343 * v7337)
  t155 = (v7350 + v7333)
  t156 = (v7337 * v7327)
  t157 = (v7362 + v3359)
  t158 = concat(extract<63:8>(v7354), 0x0)
  t159 = -(v7415)
  t160 = concat(extract<63:8>(v7295), 0x1)
  t161 = (v7726 * v7728)
  t162 = (v7734 * v7728)
  t163 = (v7740 + v7736)
  t164 = (v7736 - v7750)
  t165 = (v7762 + v7754)
  t166 = (v7754 - v7772)
  t167 = (v7784 + v7776)
  t168 = (v7806 + v7798)
  t169 = (v7828 + v7820)
  t170 = (v7730 + v3164)
  t171 = (v7842 + v7750)
  t172 = (v7850 + v7772)
  t173 = (v7890 + v7882)
  t174 = (v7892 + v7470)
  t175 = (v8256 + v8237)
  t176 = (v11150 ^ v11146)
  t177 = (v11152 * v11146)
  t178 = (v11163 >> 0x3c)
  t179 = (v11191 >> 0x10)
  t180 = zext<?>(v11202)
  t181 = (v11195 >> (zext<64>(extract<7:0>(v11165)) & 0x3f))
  t182 = (v11205 ^ v11159)
  t183 = (v11212 * v11146)
  t184 = (v11225 ^ v11223)
  t185 = (v11227 * v11223)
  t186 = (v11238 >> 0x3c)
  t187 = (v11247 >> 0x10)
  t188 = zext<?>(v11258)
  t189 = (v11251 >> (zext<64>(extract<7:0>(v11240)) & 0x3f))
  t190 = (v11261 ^ v11234)
  t191 = (v11268 * v11223)
  t192 = (v11219 ^ v11275)
  t193 = (v11286 ^ v11279)
  t194 = (v11297 ^ v11295)
  t195 = (v11299 * v11295)
  t196 = (v11310 >> 0x3c)
  t197 = (v11319 >> 0x10)
  t198 = zext<?>(v11330)
  t199 = (v11323 >> (zext<64>(extract<7:0>(v11312)) & 0x3f))
  t200 = (v11333 ^ v11306)
  t201 = (v11340 * v11295)
  t202 = (v11347 ^ v11275)
  t203 = (v11358 ^ v11351)
  t204 = (v11360 | v11288)
  t205 = concat(extract<63:8>(v11288), ((v11424 == 1) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v11288), 0x0)
  t207 = (v11437 ^ v11435)
  t208 = (v11439 * v11435)
  t209 = (v11450 >> 0x3c)
  t210 = (v11459 >> 0x10)
  t211 = zext<?>(v11470)
  t212 = (v11463 >> (zext<64>(extract<7:0>(v11452)) & 0x3f))
  t213 = (v11473 ^ v11446)
  t214 = (v11480 * v11435)
  t215 = (v11487 ^ v11275)
  t216 = concat(0x0, ((v11506 == 1) ? 0x1 : 0x0))
  t217 = (v11559 ^ v11557)
  t218 = (v11561 * v11557)
  t219 = (v11572 >> 0x3c)
  t220 = (v11581 >> 0x10)
  t221 = zext<?>(v11592)
  t222 = (v11585 >> (zext<64>(extract<7:0>(v11574)) & 0x3f))
  t223 = (v11595 ^ v11568)
  t224 = (v11602 * v11557)
  t225 = (v11609 ^ v11275)
  t226 = (v11631 - v10651)
  t227 = (v11665 + v11657)
  t228 = (v11384 + v8298)
  t229 = (v11691 + v11683)
  t230 = (v11148 - v11737)
  t231 = -(v11783)
  t232 = (v11739 - v11799)
  t233 = (v11824 - v11783)
  t234 = (v11826 + v11817)
  t235 = (v11834 - v11795)
  t236 = (v11866 + v11858)
  t237 = (v11795 + v11783)
  t238 = (v11982 - v12020)
  t239 = (v12055 - v12014)
  t240 = (v12079 + v12071)
  t241 = (v12715 & 0xffffffffffffff00)
  t242 = (v12724 | v12717)
  t243 = -(v12733)
  t244 = (v12967 - v12969)
  t245 = (v12979 + v12969)
  t246 = (v12969 - v13002)
  t247 = (v13012 + v13002)
  t248 = (v13035 - v13037)
  t249 = (v13037 + v12857)
  t250 = (v13039 - v12857)
  t251 = (v13132 - v13074)
  t252 = (v13558 + v13580)
  t253 = (v13580 + v13590)
  t254 = (v13590 - v13582)
  t255 = (v13608 + v13408)
  t256 = (v13636 + v13628)
  t257 = (v13652 - v13582)
  t258 = (v13680 + v13678)
  t259 = (v13706 + v13698)
  t260 = (v13741 + v11613)
  t261 = (v13751 + v13592)
  t262 = (v13946 + v11718)
  t263 = (v14130 * v14128)
  t264 = (v14136 >> 0x20)
  t265 = (v14145 >> 0x3c)
  t266 = (v14138 >> (zext<64>(extract<7:0>(v14147)) & 0x3f))
  t267 = (v14154 ^ v14132)
  t268 = (v14163 * v14128)
  t269 = (v14170 ^ v14124)
  t270 = (v14126 << 0x30)
  t271 = (v14181 | v14020)
  t272 = (v14195 * v14174)
  t273 = -(v14197)
  t274 = (v14213 * v14174)
  t275 = (v14219 ^ v14124)
  t276 = (v14221 ^ v14215)
  t277 = (v14235 * v14174)
  t278 = (v14241 - v14237)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<31:0>(v2809)
  t364 = (v2927 - v2885)
  t365 = (extract<31:0>(v2961) + zext<?>(v3000))
  t366 = extract<63:56>(v3045)
  t367 = extract<55:48>(v3045)
  t368 = extract<47:40>(v3045)
  t369 = extract<39:32>(v3045)
  t370 = extract<31:24>(v3045)
  t371 = extract<23:16>(v3045)
  t372 = extract<15:8>(v3045)
  t373 = (v3096 - v3079)
  t374 = extract<31:0>(v3103)
  t375 = (v3118 + zext<?>(v3112))
  t376 = extract<63:56>(v3254)
  t377 = extract<55:48>(v3254)
  t378 = extract<47:40>(v3254)
  t379 = extract<39:32>(v3254)
  t380 = extract<31:24>(v3254)
  t381 = extract<23:16>(v3254)
  t382 = extract<15:8>(v3254)
  t383 = extract<63:56>(v3269)
  t384 = extract<55:48>(v3269)
  t385 = extract<47:40>(v3269)
  t386 = extract<39:32>(v3269)
  t387 = extract<31:24>(v3269)
  t388 = extract<23:16>(v3269)
  t389 = extract<15:8>(v3269)
  t390 = extract<63:56>(v3295)
  t391 = extract<55:48>(v3295)
  t392 = extract<47:40>(v3295)
  t393 = extract<39:32>(v3295)
  t394 = extract<31:24>(v3295)
  t395 = extract<23:16>(v3295)
  t396 = extract<15:8>(v3295)
  t397 = extract<63:56>(v3308)
  t398 = extract<55:48>(v3308)
  t399 = extract<47:40>(v3308)
  t400 = extract<39:32>(v3308)
  t401 = extract<31:24>(v3308)
  t402 = extract<23:16>(v3308)
  t403 = extract<15:8>(v3308)
  t404 = extract<63:56>(v3321)
  t405 = extract<55:48>(v3321)
  t406 = extract<47:40>(v3321)
  t407 = extract<39:32>(v3321)
  t408 = extract<31:24>(v3321)
  t409 = extract<23:16>(v3321)
  t410 = extract<15:8>(v3321)
  t411 = extract<63:56>(v3334)
  t412 = extract<55:48>(v3334)
  t413 = extract<47:40>(v3334)
  t414 = extract<39:32>(v3334)
  t415 = extract<31:24>(v3334)
  t416 = extract<23:16>(v3334)
  t417 = extract<15:8>(v3334)
  t418 = extract<63:56>(v3359)
  t419 = extract<55:48>(v3359)
  t420 = extract<47:40>(v3359)
  t421 = extract<39:32>(v3359)
  t422 = extract<31:24>(v3359)
  t423 = extract<23:16>(v3359)
  t424 = extract<15:8>(v3359)
  t425 = extract<63:56>(v3441)
  t426 = extract<55:48>(v3441)
  t427 = extract<47:40>(v3441)
  t428 = extract<39:32>(v3441)
  t429 = extract<31:24>(v3441)
  t430 = extract<23:16>(v3441)
  t431 = extract<15:8>(v3441)
  t432 = (v3096 - v3532)
  t433 = (extract<31:0>(v3103) + zext<?>(v3536))
  t434 = extract<63:56>(v3558)
  t435 = extract<55:48>(v3558)
  t436 = extract<47:40>(v3558)
  t437 = extract<39:32>(v3558)
  t438 = extract<31:24>(v3558)
  t439 = extract<23:16>(v3558)
  t440 = extract<15:8>(v3558)
  t441 = extract<63:56>(v3613)
  t442 = extract<55:48>(v3613)
  t443 = extract<47:40>(v3613)
  t444 = extract<39:32>(v3613)
  t445 = extract<31:24>(v3613)
  t446 = extract<23:16>(v3613)
  t447 = extract<15:8>(v3613)
  t448 = extract<31:0>(v3903)
  t449 = extract<31:0>(v3976)
  t450 = extract<31:0>(v4049)
  t451 = extract<31:0>(v4121)
  t452 = extract<31:0>(v4224)
  t453 = (v4263 - v4270)
  t454 = (extract<31:0>(v4289) & extract<31:0>(v4205))
  t455 = extract<63:56>(v4368)
  t456 = extract<55:48>(v4368)
  t457 = extract<47:40>(v4368)
  t458 = extract<39:32>(v4368)
  t459 = extract<31:24>(v4367)
  t460 = extract<23:16>(v4367)
  t461 = extract<15:8>(v4367)
  t462 = extract<63:56>(v4576)
  t463 = extract<55:48>(v4576)
  t464 = extract<47:40>(v4576)
  t465 = extract<39:32>(v4576)
  t466 = extract<31:24>(v4576)
  t467 = extract<23:16>(v4576)
  t468 = extract<15:8>(v4576)
  t469 = extract<63:56>(v5483)
  t470 = extract<55:48>(v5483)
  t471 = extract<47:40>(v5483)
  t472 = extract<39:32>(v5483)
  t473 = extract<31:24>(v5483)
  t474 = extract<23:16>(v5483)
  t475 = extract<15:8>(v5483)
  t476 = extract<63:56>(v5502)
  t477 = extract<55:48>(v5502)
  t478 = extract<47:40>(v5502)
  t479 = extract<39:32>(v5502)
  t480 = extract<31:24>(v5502)
  t481 = extract<23:16>(v5502)
  t482 = extract<15:8>(v5502)
  t483 = extract<31:0>(v5764)
  t484 = extract<31:0>(v5836)
  t485 = extract<31:0>(v5910)
  t486 = extract<31:0>(v6073)
  t487 = (v6136 - v6143)
  t488 = extract<31:0>(v6179)
  t489 = extract<63:56>(v6317)
  t490 = extract<55:48>(v6317)
  t491 = extract<47:40>(v6317)
  t492 = extract<39:32>(v6317)
  t493 = extract<31:24>(v6317)
  t494 = extract<23:16>(v6317)
  t495 = extract<15:8>(v6317)
  t496 = extract<63:56>(v6462)
  t497 = extract<55:48>(v6462)
  t498 = extract<47:40>(v6462)
  t499 = extract<39:32>(v6462)
  t500 = extract<31:24>(v6462)
  t501 = extract<23:16>(v6462)
  t502 = extract<15:8>(v6462)
  t503 = extract<63:56>(v6497)
  t504 = extract<55:48>(v6497)
  t505 = extract<47:40>(v6497)
  t506 = extract<39:32>(v6497)
  t507 = extract<31:24>(v6497)
  t508 = extract<23:16>(v6497)
  t509 = extract<15:8>(v6497)
  t510 = extract<63:56>(v7470)
  t511 = extract<55:48>(v7470)
  t512 = extract<47:40>(v7470)
  t513 = extract<39:32>(v7470)
  t514 = extract<31:24>(v7470)
  t515 = extract<23:16>(v7470)
  t516 = extract<15:8>(v7470)
  t517 = extract<63:56>(v7483)
  t518 = extract<55:48>(v7483)
  t519 = extract<47:40>(v7483)
  t520 = extract<39:32>(v7483)
  t521 = extract<31:24>(v7483)
  t522 = extract<23:16>(v7483)
  t523 = extract<15:8>(v7483)
  t524 = extract<63:56>(v7496)
  t525 = extract<55:48>(v7496)
  t526 = extract<47:40>(v7496)
  t527 = extract<39:32>(v7496)
  t528 = extract<31:24>(v7496)
  t529 = extract<23:16>(v7496)
  t530 = extract<15:8>(v7496)
  t531 = extract<63:56>(v7295)
  t532 = extract<55:48>(v7295)
  t533 = extract<47:40>(v7295)
  t534 = extract<39:32>(v7295)
  t535 = extract<31:24>(v7295)
  t536 = extract<23:16>(v7295)
  t537 = extract<15:8>(v7295)
  t538 = extract<63:56>(v7378)
  t539 = extract<55:48>(v7378)
  t540 = extract<47:40>(v7378)
  t541 = extract<39:32>(v7378)
  t542 = extract<31:24>(v7378)
  t543 = extract<23:16>(v7378)
  t544 = extract<15:8>(v7378)
  t545 = extract<63:56>(v7617)
  t546 = extract<55:48>(v7617)
  t547 = extract<47:40>(v7617)
  t548 = extract<39:32>(v7617)
  t549 = extract<31:24>(v7617)
  t550 = extract<23:16>(v7617)
  t551 = extract<15:8>(v7617)
  t552 = extract<63:56>(v7916)
  t553 = extract<55:48>(v7916)
  t554 = extract<47:40>(v7916)
  t555 = extract<39:32>(v7916)
  t556 = extract<31:24>(v7916)
  t557 = extract<23:16>(v7916)
  t558 = extract<15:8>(v7916)
  t559 = extract<63:56>(v8258)
  t560 = extract<55:48>(v8258)
  t561 = extract<47:40>(v8258)
  t562 = extract<39:32>(v8258)
  t563 = extract<31:24>(v8258)
  t564 = extract<23:16>(v8258)
  t565 = extract<15:8>(v8258)
  t566 = extract<63:56>(v8298)
  t567 = extract<55:48>(v8298)
  t568 = extract<47:40>(v8298)
  t569 = extract<39:32>(v8298)
  t570 = extract<31:24>(v8298)
  t571 = extract<23:16>(v8298)
  t572 = extract<15:8>(v8298)
  t573 = extract<63:56>(v8311)
  t574 = extract<55:48>(v8311)
  t575 = extract<47:40>(v8311)
  t576 = extract<39:32>(v8311)
  t577 = extract<31:24>(v8311)
  t578 = extract<23:16>(v8311)
  t579 = extract<15:8>(v8311)
  t580 = extract<63:56>(v8324)
  t581 = extract<55:48>(v8324)
  t582 = extract<47:40>(v8324)
  t583 = extract<39:32>(v8324)
  t584 = extract<31:24>(v8324)
  t585 = extract<23:16>(v8324)
  t586 = extract<15:8>(v8324)
  t587 = extract<63:56>(v8350)
  t588 = extract<55:48>(v8350)
  t589 = extract<47:40>(v8350)
  t590 = extract<39:32>(v8350)
  t591 = extract<31:24>(v8350)
  t592 = extract<23:16>(v8350)
  t593 = extract<15:8>(v8350)
  t594 = extract<63:56>(v8365)
  t595 = extract<55:48>(v8365)
  t596 = extract<47:40>(v8365)
  t597 = extract<39:32>(v8365)
  t598 = extract<31:24>(v8365)
  t599 = extract<23:16>(v8365)
  t600 = extract<15:8>(v8365)
  t601 = extract<63:56>(v8391)
  t602 = extract<55:48>(v8391)
  t603 = extract<47:40>(v8391)
  t604 = extract<39:32>(v8391)
  t605 = extract<31:24>(v8391)
  t606 = extract<23:16>(v8391)
  t607 = extract<15:8>(v8391)
  t608 = extract<63:56>(v8404)
  t609 = extract<55:48>(v8404)
  t610 = extract<47:40>(v8404)
  t611 = extract<39:32>(v8404)
  t612 = extract<31:24>(v8404)
  t613 = extract<23:16>(v8404)
  t614 = extract<15:8>(v8404)
  t615 = extract<63:56>(v8417)
  t616 = extract<55:48>(v8417)
  t617 = extract<47:40>(v8417)
  t618 = extract<39:32>(v8417)
  t619 = extract<31:24>(v8417)
  t620 = extract<23:16>(v8417)
  t621 = extract<15:8>(v8417)
  t622 = extract<31:0>(v11165)
  t623 = extract<31:0>(v11240)
  t624 = extract<31:0>(v11312)
  t625 = extract<31:0>(v11452)
  t626 = (v11491 - v11498)
  t627 = extract<31:0>(v11574)
  t628 = extract<63:56>(v11613)
  t629 = extract<55:48>(v11613)
  t630 = extract<47:40>(v11613)
  t631 = extract<39:32>(v11613)
  t632 = extract<31:24>(v11613)
  t633 = extract<23:16>(v11613)
  t634 = extract<15:8>(v11613)
  t635 = extract<63:56>(v11718)
  t636 = extract<55:48>(v11718)
  t637 = extract<47:40>(v11718)
  t638 = extract<39:32>(v11718)
  t639 = extract<31:24>(v11718)
  t640 = extract<23:16>(v11718)
  t641 = extract<15:8>(v11718)
  t642 = extract<63:56>(v12530)
  t643 = extract<55:48>(v12530)
  t644 = extract<47:40>(v12530)
  t645 = extract<39:32>(v12530)
  t646 = extract<31:24>(v12530)
  t647 = extract<23:16>(v12530)
  t648 = extract<15:8>(v12530)
  t649 = extract<63:56>(v11970)
  t650 = extract<55:48>(v11970)
  t651 = extract<47:40>(v11970)
  t652 = extract<39:32>(v11970)
  t653 = extract<31:24>(v11970)
  t654 = extract<23:16>(v11970)
  t655 = extract<15:8>(v11970)
  t656 = extract<63:56>(v12155)
  t657 = extract<55:48>(v12155)
  t658 = extract<47:40>(v12155)
  t659 = extract<39:32>(v12155)
  t660 = extract<31:24>(v12155)
  t661 = extract<23:16>(v12155)
  t662 = extract<15:8>(v12155)
  t663 = extract<63:56>(v12726)
  t664 = extract<55:48>(v12726)
  t665 = extract<47:40>(v12726)
  t666 = extract<39:32>(v12726)
  t667 = extract<31:24>(v12726)
  t668 = extract<23:16>(v12726)
  t669 = extract<15:8>(v12726)
  t670 = extract<63:56>(v12983)
  t671 = extract<55:48>(v12983)
  t672 = extract<47:40>(v12983)
  t673 = extract<39:32>(v12983)
  t674 = extract<31:24>(v12983)
  t675 = extract<23:16>(v12983)
  t676 = extract<15:8>(v12983)
  t677 = extract<63:56>(v13016)
  t678 = extract<55:48>(v13016)
  t679 = extract<47:40>(v13016)
  t680 = extract<39:32>(v13016)
  t681 = extract<31:24>(v13016)
  t682 = extract<23:16>(v13016)
  t683 = extract<15:8>(v13016)
  t684 = extract<63:56>(v13047)
  t685 = extract<55:48>(v13047)
  t686 = extract<47:40>(v13047)
  t687 = extract<39:32>(v13047)
  t688 = extract<31:24>(v13047)
  t689 = extract<23:16>(v13047)
  t690 = extract<15:8>(v13047)
  t691 = extract<63:56>(v13227)
  t692 = extract<55:48>(v13227)
  t693 = extract<47:40>(v13227)
  t694 = extract<39:32>(v13227)
  t695 = extract<31:24>(v13227)
  t696 = extract<23:16>(v13227)
  t697 = extract<15:8>(v13227)
  t698 = extract<63:56>(v13500)
  t699 = extract<55:48>(v13500)
  t700 = extract<47:40>(v13500)
  t701 = extract<39:32>(v13500)
  t702 = extract<31:24>(v13500)
  t703 = extract<23:16>(v13500)
  t704 = extract<15:8>(v13500)
  t705 = extract<63:56>(v13722)
  t706 = extract<55:48>(v13722)
  t707 = extract<47:40>(v13722)
  t708 = extract<39:32>(v13722)
  t709 = extract<31:24>(v13722)
  t710 = extract<23:16>(v13722)
  t711 = extract<15:8>(v13722)
  t712 = extract<63:56>(v13765)
  t713 = extract<55:48>(v13765)
  t714 = extract<47:40>(v13765)
  t715 = extract<39:32>(v13765)
  t716 = extract<31:24>(v13765)
  t717 = extract<23:16>(v13765)
  t718 = extract<15:8>(v13765)
  t719 = extract<63:56>(v14002)
  t720 = extract<55:48>(v14002)
  t721 = extract<47:40>(v14002)
  t722 = extract<39:32>(v14002)
  t723 = extract<31:24>(v14002)
  t724 = extract<23:16>(v14002)
  t725 = extract<15:8>(v14002)
  t726 = extract<63:56>(v14010)
  t727 = extract<55:48>(v14010)
  t728 = extract<47:40>(v14010)
  t729 = extract<39:32>(v14010)
  t730 = extract<31:24>(v14010)
  t731 = extract<23:16>(v14010)
  t732 = extract<15:8>(v14010)
  t733 = extract<63:56>(v14042)
  t734 = extract<55:48>(v14042)
  t735 = extract<47:40>(v14042)
  t736 = extract<39:32>(v14042)
  t737 = extract<31:24>(v14042)
  t738 = extract<23:16>(v14042)
  t739 = extract<15:8>(v14042)
  t740 = extract<63:56>(v14040)
  t741 = extract<55:48>(v14040)
  t742 = extract<47:40>(v14040)
  t743 = extract<39:32>(v14040)
  t744 = extract<31:24>(v14040)
  t745 = extract<23:16>(v14040)
  t746 = extract<15:8>(v14040)
  t747 = extract<7:0>(v14188)
  t748 = (0x2 * extract<7:0>(v14188))
  t749 = (0x3 * extract<7:0>(v14188))
  t750 = (0x4 * extract<7:0>(v14188))
  t751 = (0x5 * extract<7:0>(v14188))
  t752 = (0x6 * extract<7:0>(v14188))
  t753 = (0x7 * extract<7:0>(v14188))
  t754 = (0x8 * extract<7:0>(v14188))
  t755 = (0x9 * extract<7:0>(v14188))
  t756 = (0xa * extract<7:0>(v14188))
  t757 = (0xb * extract<7:0>(v14188))
  t758 = (0xc * extract<7:0>(v14188))
  t759 = (0xd * extract<7:0>(v14188))
  t760 = (0xe * extract<7:0>(v14188))
  t761 = (0xf * extract<7:0>(v14188))
  t762 = (0x10 * extract<7:0>(v14188))
  t763 = (0x11 * extract<7:0>(v14188))
  t764 = (0x12 * extract<7:0>(v14188))
  t765 = (0x13 * extract<7:0>(v14188))
  t766 = (0x14 * extract<7:0>(v14188))
  t767 = (0x15 * extract<7:0>(v14188))
  t768 = (0x16 * extract<7:0>(v14188))
  t769 = (0x17 * extract<7:0>(v14188))
  t770 = (0x18 * extract<7:0>(v14188))
  t771 = (0x19 * extract<7:0>(v14188))
  t772 = (0x1a * extract<7:0>(v14188))
  t773 = (0x1b * extract<7:0>(v14188))
  t774 = (0x1c * extract<7:0>(v14188))
  t775 = (0x1d * extract<7:0>(v14188))
  t776 = (0x1e * extract<7:0>(v14188))
  t777 = (0x1f * extract<7:0>(v14188))
  t778 = (0x20 * extract<7:0>(v14188))
  t779 = (0x21 * extract<7:0>(v14188))
  t780 = (0x22 * extract<7:0>(v14188))
  t781 = (0x23 * extract<7:0>(v14188))
  t782 = (0x24 * extract<7:0>(v14188))
  t783 = (0x25 * extract<7:0>(v14188))
  t784 = (0x26 * extract<7:0>(v14188))
  t785 = (0x27 * extract<7:0>(v14188))
  t786 = (0x28 * extract<7:0>(v14188))
  t787 = (0x29 * extract<7:0>(v14188))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426a5f16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14056192a: mov rbp, rsp
    rbp = v2770;

    // 0x140561934: mov r13, r12
    r13 = v2673;

    // 0x140561937: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14056193c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140561948: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140561950: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140561958: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140561972: mov r8d, edx
    r8 = t1;

    // 0x14056197e: shr rdx, cl
    rdx = t2;

    // 0x140561998: mov rdi, rax
    rdi = v2794;

    // 0x14056199b: and rdi, r10
    rdi = t3;

    // 0x1405619a9: add rdx, r8
    rdx = v2903;

    // 0x1405619ac: add rsi, rdx
    rsi = v2907;

    // 0x1405619af: lea rcx, [rsi + rax]
    rcx = v2794;

    // 0x1405619b3: mov rdx, rcx
    rdx = v2923;

    // 0x1405619b6: and rdx, r10
    rdx = t4;

    // 0x1405619b9: mov r8, rsi
    r8 = v2915;

    // 0x1405619bf: add r8, r8
    r8 = v2936;

    // 0x1405619c2: sub rcx, r8
    rcx = v2923;

    // 0x1405619c5: mov r8, rax
    r8 = v2794;

    // 0x1405619c8: shr r8, 0x27
    r8 = t5;

    // 0x1405619cc: mov r9, rsi
    r9 = v2915;

    // 0x1405619d3: shr rax, 0x26
    rax = t6;

    // 0x1405619e0: adc r9d, r8d
    r9 = t7;

    // 0x1405619e3: and rcx, r10
    rcx = t8;

    // 0x1405619e9: sbb r9d, eax
    r9 = t7;

    // 0x1405619ec: shl r9, 0x27
    r9 = t9;

    // 0x1405619f0: or r9, rcx
    r9 = t10;

    // 0x140561a01: sub r9, r8
    r9 = t11;

    // 0x140561a08: mov rcx, r11
    rcx = v2811;

    // 0x140561a0b: and rcx, r10
    rcx = t12;

    // 0x140561a13: add rdx, r11
    rdx = t13;

    // 0x140561a16: and rdx, r10
    rdx = t14;

    // 0x140561a19: shr r11, 0x27
    r11 = t15;

    // 0x140561a20: mov ecx, r11d
    rcx = t16;

    // 0x140561a23: adc ecx, 0
    rcx = t17;

    // 0x140561a26: shl rcx, 0x27
    rcx = t18;

    // 0x140561a2a: mov r10, rdx
    r10 = v3096;

    // 0x140561a2d: sub r10, r8
    r10 = t19;

    // 0x140561a30: add r10, rcx
    r10 = t20;

    // 0x140561a40: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x140561a80: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140561a8b: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140561a9a: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140561aa5: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140561ab0: mov rbx, qword ptr [r13 + 0xe8]
    rbx = v2051;

    // 0x140561abe: mov r14, qword ptr [r13 + 0xf8]
    r14 = v2053;

    // 0x140561acc: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140561ad7: mov rbx, qword ptr [r13 + 0x170]
    rbx = v2049;

    // 0x140561ae5: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x140561af7: mov r9, r14
    r9 = v3308;

    // 0x140561afa: imul r9, rbx
    r9 = t21;

    // 0x140561afe: add r9, qword ptr [r10 + r8]
    r9 = v3355;

    // 0x140561b09: mov r10, r12
    r10 = v2813;

    // 0x140561b3a: add rcx, r10
    rcx = t22;

    // 0x140561b41: mov r10, rbx
    r10 = v3382;

    // 0x140561b48: imul r10, r15
    r10 = v3267;

    // 0x140561b6b: add rax, r9
    rax = v3494;

    // 0x140561b7d: adc r11d, 0
    r11 = t23;

    // 0x140561b81: shl r11, 0x27
    r11 = t24;

    // 0x140561b85: or r11, rdx
    r11 = t25;

    // 0x140561b99: mov rax, r8
    rax = v3063;

    // 0x140561b9c: sub rax, r11
    rax = t26;

    // 0x140561b9f: mov rcx, r11
    rcx = v3558;

    // 0x140561baa: imul rax, rsi
    rax = v3581;

    // 0x140561bc2: mov r11, qword ptr [rbp - 0x98]
    r11 = v3164;

    // 0x140561bcc: sub rdx, rcx
    rdx = t27;

    // 0x140561bcf: sub rdx, rax
    rdx = t28;

    // 0x140561bdc: add rax, rdx
    rax = t29;

    // 0x140561bdf: mov r15, rax
    r15 = v3665;

    // 0x140561bfa: mov r9, qword ptr [rbp - 0x20]
    r9 = v3282;

    // 0x140561c11: imul rdx, rsi
    rdx = v3717;

    // 0x140561c3b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2832;

    // 0x140561c43: add rcx, rdi
    rcx = v3772;

    // 0x140561c67: mov r8, r12
    r8 = v2813;

    // 0x140561c8e: add rcx, rdx
    rcx = v3853;

    // 0x140561ca2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3269;

    // 0x140561ca6: mov r9, rsi
    r9 = v3886;

    // 0x140561ca9: xor r9, rdi
    r9 = t30;

    // 0x140561cac: imul r9, rdi
    r9 = t31;

    // 0x140561cb0: mov rdx, r9
    rdx = v3897;

    // 0x140561cb3: shr rdx, 0x3c
    rdx = t32;

    // 0x140561cbe: mov r8, r9
    r8 = v3897;

    // 0x140561cc3: shr r8, cl
    r8 = t33;

    // 0x140561cc6: mov ecx, edx
    rcx = t34;

    // 0x140561cc8: shr r8, cl
    r8 = t35;

    // 0x140561ccb: xor r8, r9
    r8 = t36;

    // 0x140561cce: imul r8, rdi
    r8 = t37;

    // 0x140561cdc: mov r9, rsi
    r9 = v3886;

    // 0x140561cdf: xor r9, rdi
    r9 = t38;

    // 0x140561ce2: imul r9, rdi
    r9 = t39;

    // 0x140561ce6: mov rdx, r9
    rdx = v3970;

    // 0x140561ce9: shr rdx, 0x3c
    rdx = t40;

    // 0x140561ced: mov r10, r9
    r10 = v3970;

    // 0x140561cf2: shr r10, cl
    r10 = t41;

    // 0x140561cf5: mov ecx, edx
    rcx = t42;

    // 0x140561cf7: shr r10, cl
    r10 = t43;

    // 0x140561cfa: xor r10, r9
    r10 = t44;

    // 0x140561cfd: imul r10, rdi
    r10 = t45;

    // 0x140561d01: xor r10, r8
    r10 = t46;

    // 0x140561d0e: add rdi, r10
    rdi = t47;

    // 0x140561d1b: mov r10, rsi
    r10 = v3886;

    // 0x140561d1e: xor r10, r9
    r10 = t48;

    // 0x140561d21: imul r10, r9
    r10 = t49;

    // 0x140561d25: mov rdx, r10
    rdx = v4043;

    // 0x140561d28: shr rdx, 0x3c
    rdx = t50;

    // 0x140561d2c: mov r11, r10
    r11 = v4043;

    // 0x140561d31: shr r11, cl
    r11 = t51;

    // 0x140561d34: mov ecx, edx
    rcx = t52;

    // 0x140561d36: shr r11, cl
    r11 = t53;

    // 0x140561d39: xor r11, r10
    r11 = t54;

    // 0x140561d3c: imul r11, r9
    r11 = t55;

    // 0x140561d40: xor r11, r8
    r11 = t56;

    // 0x140561d4d: xor r9, r11
    r9 = t57;

    // 0x140561d5a: mov r11, rsi
    r11 = v3886;

    // 0x140561d5d: xor r11, r10
    r11 = t58;

    // 0x140561d60: imul r11, r10
    r11 = t59;

    // 0x140561d64: mov rdx, r11
    rdx = v4115;

    // 0x140561d67: shr rdx, 0x3c
    rdx = t60;

    // 0x140561d6b: mov rbx, r11
    rbx = v4115;

    // 0x140561d70: shr rbx, cl
    rbx = t61;

    // 0x140561d73: mov ecx, edx
    rcx = t62;

    // 0x140561d75: shr rbx, cl
    rbx = t63;

    // 0x140561d78: xor rbx, r11
    rbx = t64;

    // 0x140561d7b: imul rbx, r10
    rbx = t65;

    // 0x140561d7f: xor rbx, r8
    rbx = t66;

    // 0x140561d8c: xor rcx, rbx
    rcx = t67;

    // 0x140561d9c: or rcx, r9
    rcx = t68;

    // 0x140561d9f: sete bl
    rbx = t69;

    // 0x140561dac: mov r10, rsi
    r10 = v3886;

    // 0x140561daf: xor r10, r9
    r10 = t70;

    // 0x140561db2: imul r10, r9
    r10 = t71;

    // 0x140561db6: mov rdx, r10
    rdx = v4218;

    // 0x140561db9: shr rdx, 0x3c
    rdx = t72;

    // 0x140561dbd: mov r11, r10
    r11 = v4218;

    // 0x140561dc2: shr r11, cl
    r11 = t73;

    // 0x140561dc5: mov ecx, edx
    rcx = t74;

    // 0x140561dc7: shr r11, cl
    r11 = t75;

    // 0x140561dca: xor r11, r10
    r11 = t76;

    // 0x140561dcd: imul r11, r9
    r11 = t77;

    // 0x140561dd1: xor r11, r8
    r11 = t78;

    // 0x140561de3: sete cl
    rcx = t79;

    // 0x140561de6: mov r10, rcx
    r10 = v4287;

    // 0x140561df7: mov r9, rax
    r9 = v4291;

    // 0x140561dfa: mov rsi, rax
    rsi = v4291;

    // 0x140561dfd: xor r9, r8
    r9 = v4293;

    // 0x140561e04: mov rdx, r9
    rdx = v4306;

    // 0x140561e1a: mov rax, r9
    rax = v4306;

    // 0x140561e28: and r10d, ebx
    r10 = t80;

    // 0x140561e43: mov r9, rsi
    r9 = v4297;

    // 0x140561e46: mov r14, rsi
    r14 = v4297;

    // 0x140561e49: xor r9, r8
    r9 = v4397;

    // 0x140561e50: mov rdx, r9
    rdx = v4410;

    // 0x140561e57: mov rbx, r9
    rbx = v4410;

    // 0x140561e7c: mov rsi, rcx
    rsi = v4463;

    // 0x140561e97: mov r8, r14
    r8 = v4401;

    // 0x140561e9a: xor r8, rax
    r8 = v4483;

    // 0x140561ea1: mov rdx, r8
    rdx = v4505;

    // 0x140561ea8: mov r9, r8
    r9 = v4505;

    // 0x140561ed4: imul rdi, r10
    rdi = t81;

    // 0x140561eee: sub r12, rdi
    r12 = t82;

    // 0x140561ef1: imul r12, qword ptr [rbp - 0x38]
    r12 = v4606;

    // 0x140561ef6: mov rax, rsi
    rax = v4470;

    // 0x140561efc: sete dil
    rdi = t83;

    // 0x140561f0a: mov r10, r14
    r10 = v4401;

    // 0x140561f0d: xor r10, r9
    r10 = v4629;

    // 0x140561f14: mov rdx, r10
    rdx = v4640;

    // 0x140561f1b: mov r11, r10
    r11 = v4640;

    // 0x140561f57: mov r8, qword ptr [rbp - 0x60]
    r8 = v3267;

    // 0x140561f5b: mov r14, r8
    r14 = v4717;

    // 0x140561f65: mov rdx, r14
    rdx = v4728;

    // 0x140561f6c: mov r11, r14
    r11 = v4728;

    // 0x140561f8b: mov r15, r8
    r15 = v4717;

    // 0x140561f95: mov rdx, r15
    rdx = v4783;

    // 0x140561f9c: mov r9, r15
    r9 = v4783;

    // 0x140561fb3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3239;

    // 0x140561fe2: mov rsi, r8
    rsi = v4717;

    // 0x140561fe5: mov r11, r8
    r11 = v4717;

    // 0x140561fef: mov rdx, r11
    rdx = v4901;

    // 0x140561ff6: mov r14, r11
    r14 = v4901;

    // 0x140562028: mov r14, rsi
    r14 = v4890;

    // 0x140562032: mov rdx, r14
    rdx = v4974;

    // 0x140562039: mov r15, r14
    r15 = v4974;

    // 0x140562080: mov r10, qword ptr [rbp - 0x88]
    r10 = v4401;

    // 0x140562087: xor r10, rax
    r10 = v5072;

    // 0x14056208e: mov rdx, r10
    rdx = v5083;

    // 0x140562095: mov rsi, r10
    rsi = v5083;

    // 0x1405620bf: add r12, qword ptr [rbp - 0x18]
    r12 = t84;

    // 0x1405620c3: mov rax, rsi
    rax = v5147;

    // 0x1405620c6: sub rax, r12
    rax = t85;

    // 0x1405620da: add rdx, rax
    rdx = t86;

    // 0x1405620e1: mov r8, rdx
    r8 = v5204;

    // 0x1405620ee: mov r13, qword ptr [rbp - 0x58]
    r13 = v2813;

    // 0x140562113: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2796;

    // 0x140562117: mov r9, rdx
    r9 = v5240;

    // 0x14056211a: xor r9, rdi
    r9 = v5238;

    // 0x140562121: mov rsi, r9
    rsi = v5251;

    // 0x140562133: mov rax, r9
    rax = v5251;

    // 0x140562141: add r8, r12
    r8 = v5165;

    // 0x140562144: mov r15, r8
    r15 = v5301;

    // 0x140562158: mov r8, rdx
    r8 = v5240;

    // 0x14056215b: xor r8, rdi
    r8 = v5322;

    // 0x140562162: mov rsi, r8
    rsi = v5333;

    // 0x140562169: mov r9, r8
    r9 = v5333;

    // 0x140562198: mov r8, rdx
    r8 = v5240;

    // 0x14056219b: xor r8, rax
    r8 = v5393;

    // 0x1405621a2: mov rsi, r8
    rsi = v5404;

    // 0x1405621a9: mov r10, r8
    r10 = v5404;

    // 0x1405621dd: sub rsi, r15
    rsi = t87;

    // 0x1405621e0: mov r12, r15
    r12 = v5309;

    // 0x1405621ea: imul rsi, rax
    rsi = v5475;

    // 0x1405621ee: mov r15, rsi
    r15 = v5498;

    // 0x140562208: mov r8, rdx
    r8 = v5240;

    // 0x14056220b: xor r8, rdi
    r8 = v5524;

    // 0x140562212: mov rsi, r8
    rsi = v5535;

    // 0x140562219: mov r11, r8
    r11 = v5535;

    // 0x140562266: mov r8, rdx
    r8 = v5240;

    // 0x140562269: xor r8, rdi
    r8 = v5641;

    // 0x140562270: mov rsi, r8
    rsi = v5652;

    // 0x140562277: mov rax, r8
    rax = v5652;

    // 0x14056228f: sub rax, r12
    rax = t88;

    // 0x140562292: mov rdx, r12
    rdx = v5483;

    // 0x14056229c: sub rax, r15
    rax = t89;

    // 0x14056229f: mov r10, r15
    r10 = v5502;

    // 0x1405622b3: mov r12, qword ptr [rbp - 0x28]
    r12 = v3269;

    // 0x1405622b7: mov rdi, r12
    rdi = v5747;

    // 0x1405622ba: xor rdi, r15
    rdi = t90;

    // 0x1405622bd: imul rdi, r15
    rdi = t91;

    // 0x1405622c1: mov rsi, rdi
    rsi = v5758;

    // 0x1405622c4: shr rsi, 0x3c
    rsi = t92;

    // 0x1405622d1: mov r8, rdi
    r8 = v5758;

    // 0x1405622d6: shr r8, cl
    r8 = t93;

    // 0x1405622d9: mov ecx, esi
    rcx = t94;

    // 0x1405622db: shr r8, cl
    r8 = t95;

    // 0x1405622e8: add r9, rax
    r9 = t96;

    // 0x1405622f5: mov rsi, r12
    rsi = v5747;

    // 0x1405622f8: xor rsi, rax
    rsi = t97;

    // 0x1405622fb: imul rsi, rax
    rsi = t98;

    // 0x1405622ff: mov r14, rsi
    r14 = v5830;

    // 0x140562302: shr r14, 0x3c
    r14 = t99;

    // 0x140562306: mov r11, rsi
    r11 = v5830;

    // 0x14056230b: shr r11, cl
    r11 = t100;

    // 0x14056230e: mov ecx, r14d
    rcx = t101;

    // 0x140562311: shr r11, cl
    r11 = t102;

    // 0x140562314: xor r8, rdi
    r8 = t103;

    // 0x140562317: imul r8, r15
    r8 = t104;

    // 0x14056231b: xor r11, rsi
    r11 = t105;

    // 0x14056231e: imul r11, rax
    r11 = t106;

    // 0x140562322: xor r8, r11
    r8 = t107;

    // 0x14056232f: mov rdi, r12
    rdi = v5747;

    // 0x140562332: xor rdi, rax
    rdi = t108;

    // 0x140562335: imul rdi, rax
    rdi = t109;

    // 0x140562339: mov rsi, rdi
    rsi = v5904;

    // 0x14056233c: shr rsi, 0x3c
    rsi = t110;

    // 0x140562340: mov r14, rdi
    r14 = v5904;

    // 0x140562345: shr r14, cl
    r14 = t111;

    // 0x140562348: mov ecx, esi
    rcx = t112;

    // 0x14056234a: shr r14, cl
    r14 = t113;

    // 0x140562357: xor rcx, r8
    rcx = t114;

    // 0x14056235a: xor r14, rdi
    r14 = t115;

    // 0x14056235d: imul r14, rax
    r14 = t116;

    // 0x140562361: xor r14, r11
    r14 = t117;

    // 0x14056236e: xor rsi, r14
    rsi = t118;

    // 0x140562379: mov r13, qword ptr [rbp - 0x30]
    r13 = v2832;

    // 0x140562380: lea rax, [r10 + r9]
    rax = v5732;

    // 0x140562384: add rax, rdx
    rax = t119;

    // 0x140562391: sub r8, rax
    r8 = t120;

    // 0x1405623a0: or rsi, rcx
    rsi = t121;

    // 0x1405623a3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3558;

    // 0x1405623a7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3613;

    // 0x1405623ae: lea rcx, [rdx + rcx]
    rcx = t122;

    // 0x1405623b2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4176;

    // 0x1405623c1: sete dil
    rdi = t123;

    // 0x1405623cf: mov rsi, r12
    rsi = v5747;

    // 0x1405623d2: xor rsi, rdx
    rsi = t124;

    // 0x1405623d5: imul rsi, rdx
    rsi = t125;

    // 0x1405623d9: mov r14, rsi
    r14 = v6067;

    // 0x1405623dc: shr r14, 0x3c
    r14 = t126;

    // 0x1405623e0: mov r15, rsi
    r15 = v6067;

    // 0x1405623e5: shr r15, cl
    r15 = t127;

    // 0x1405623e8: mov ecx, r14d
    rcx = t128;

    // 0x1405623eb: shr r15, cl
    r15 = t129;

    // 0x1405623f8: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3786;

    // 0x1405623ff: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3865;

    // 0x14056240d: xor r15, rsi
    r15 = t130;

    // 0x140562410: imul r15, rdx
    r15 = t131;

    // 0x140562414: xor r15, r11
    r15 = t132;

    // 0x140562426: sete dl
    rdx = t133;

    // 0x140562429: mov r10, rdx
    r10 = v6160;

    // 0x140562436: xor r12, rdx
    r12 = t134;

    // 0x140562439: imul r12, rdx
    r12 = t135;

    // 0x14056243d: mov rsi, r12
    rsi = v6173;

    // 0x140562440: shr rsi, 0x3c
    rsi = t136;

    // 0x140562444: mov r14, r12
    r14 = v6173;

    // 0x140562449: shr r14, cl
    r14 = t137;

    // 0x14056244c: mov ecx, esi
    rcx = t138;

    // 0x14056244e: shr r14, cl
    r14 = t139;

    // 0x140562458: xor r14, r12
    r14 = t140;

    // 0x14056245b: imul r14, rdx
    r14 = t141;

    // 0x14056245f: xor r14, r11
    r14 = t142;

    // 0x140562462: sub r14, qword ptr [rbp - 0xa8]
    r14 = t143;

    // 0x140562469: sub r14, qword ptr [rbp - 0xb0]
    r14 = t144;

    // 0x140562470: sub r14, r9
    r14 = v6242;

    // 0x140562473: sub r14, r8
    r14 = v6250;

    // 0x140562480: add rcx, r14
    rcx = t145;

    // 0x140562483: add rax, qword ptr [rbp - 0xa0]
    rax = t146;

    // 0x14056248a: add rax, r8
    rax = v6276;

    // 0x140562497: add rdx, rax
    rdx = t147;

    // 0x1405624a2: add rdx, rcx
    rdx = v6294;

    // 0x1405624a9: mov rax, qword ptr [rbp - 0x58]
    rax = v2813;

    // 0x1405624b5: mov rax, qword ptr [rbp - 0x90]
    rax = v3675;

    // 0x1405624bf: add rax, qword ptr [rbp - 0x108]
    rax = v3422;

    // 0x1405624c6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3382;

    // 0x1405624ca: or rcx, qword ptr [rbp - 0x20]
    rcx = v6372;

    // 0x1405624d2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5485;

    // 0x1405624d6: or rdx, qword ptr [rbp - 0x10]
    rdx = v6392;

    // 0x1405624da: or rdx, rcx
    rdx = v6394;

    // 0x1405624dd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3441;

    // 0x1405624e1: imul rcx, rdx
    rcx = v6408;

    // 0x1405624e5: sub rax, rcx
    rax = t148;

    // 0x1405624e8: add rcx, qword ptr [rbp - 0x50]
    rcx = t149;

    // 0x1405624f6: add rsi, rcx
    rsi = t150;

    // 0x1405624f9: or r10, qword ptr [rbp - 0x80]
    r10 = v6009;

    // 0x140562505: add rsi, rax
    rsi = v6432;

    // 0x14056250c: mov rax, qword ptr [rbp - 0x70]
    rax = v3321;

    // 0x140562510: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3254;

    // 0x140562517: sub rax, rcx
    rax = t151;

    // 0x14056251e: add rax, rcx
    rax = v6483;

    // 0x14056252f: mov r8, qword ptr [rbp - 0x88]
    r8 = v4401;

    // 0x140562536: mov r10, r8
    r10 = v6518;

    // 0x140562539: xor r10, rdi
    r10 = v6516;

    // 0x140562540: mov rsi, r10
    rsi = v6529;

    // 0x140562547: mov rax, r10
    rax = v6529;

    // 0x140562568: mov rcx, r8
    rcx = v6518;

    // 0x14056256b: xor rcx, rdi
    rcx = v6575;

    // 0x140562572: mov rsi, rcx
    rsi = v6586;

    // 0x140562579: mov r10, rcx
    r10 = v6586;

    // 0x14056257c: mov r8, rcx
    r8 = v6586;

    // 0x1405625aa: mov r8, qword ptr [rbp - 0x128]
    r8 = v3473;

    // 0x1405625c6: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3494;

    // 0x1405625d3: mov r9, qword ptr [rbp - 0x60]
    r9 = v3267;

    // 0x1405625e4: mov rdi, r10
    rdi = v6689;

    // 0x1405625ee: mov rax, rdi
    rax = v6702;

    // 0x1405625f5: mov r11, rdi
    r11 = v6702;

    // 0x140562614: mov r12, r10
    r12 = v6689;

    // 0x14056261e: mov rax, r12
    rax = v6755;

    // 0x140562625: mov rdi, r12
    rdi = v6755;

    // 0x14056264b: mov r15, r10
    r15 = v6689;

    // 0x140562655: mov rax, r15
    rax = v6821;

    // 0x14056265c: mov r12, r15
    r12 = v6821;

    // 0x14056268e: mov r15, r8
    r15 = v6652;

    // 0x140562699: add r15, rsi
    r15 = v6892;

    // 0x14056269c: sub rbx, rsi
    rbx = v6669;

    // 0x14056269f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2813;

    // 0x1405626b0: mov r9, r8
    r9 = v6922;

    // 0x1405626d5: mov rax, r10
    rax = v6974;

    // 0x1405626dc: mov r12, r10
    r12 = v6974;

    // 0x1405626e7: shr r12, cl
    r12 = v6991;

    // 0x14056272a: mov r8, qword ptr [rbp - 0x140]
    r8 = v3513;

    // 0x140562731: sub r8, rsi
    r8 = v7087;

    // 0x140562734: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7071;

    // 0x140562747: add r15, rbx
    r15 = v7101;

    // 0x14056274a: sub r8, rbx
    r8 = v7117;

    // 0x14056274d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6440;

    // 0x140562755: add r8, r15
    r8 = v7129;

    // 0x140562758: mov r14, qword ptr [rbp - 0x90]
    r14 = v3675;

    // 0x14056275f: mov rcx, r14
    rcx = v7159;

    // 0x140562762: mov r11, qword ptr [rbp - 0x60]
    r11 = v3267;

    // 0x140562766: or rcx, r11
    rcx = v7163;

    // 0x140562769: lea rax, [r14 + r11]
    rax = v7163;

    // 0x14056276d: mov rsi, rax
    rsi = v7172;

    // 0x140562773: mov rcx, r14
    rcx = v7159;

    // 0x1405627a7: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3295;

    // 0x1405627ae: sub rax, rcx
    rax = t152;

    // 0x1405627b1: add rax, r14
    rax = v7273;

    // 0x1405627b4: mov r15, r9
    r15 = v7145;

    // 0x1405627bb: add rax, rcx
    rax = v7271;

    // 0x1405627be: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2796;

    // 0x1405627c2: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3045;

    // 0x1405627c9: sub rdi, rcx
    rdi = v7305;

    // 0x1405627d0: add rdi, rcx
    rdi = v7303;

    // 0x1405627e1: mov r10, qword ptr [rbp - 0x148]
    r10 = v3308;

    // 0x1405627e8: imul rsi, r10
    rsi = t153;

    // 0x1405627ec: imul rdx, r10
    rdx = v7331;

    // 0x1405627fd: imul r10, rdx
    r10 = t154;

    // 0x140562801: add r10, rsi
    r10 = t155;

    // 0x140562804: imul rdx, rcx
    rdx = t156;

    // 0x140562808: add rdx, qword ptr [rbp - 0x150]
    rdx = t157;

    // 0x140562813: add rdx, r10
    rdx = v7354;

    // 0x14056281b: mov r10b, byte ptr [rbp - 5]
    r10 = t158;

    // 0x14056282b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3334;

    // 0x140562832: mov r14, qword ptr [rbp - 0x40]
    r14 = v6041;

    // 0x140562836: sub r14, rsi
    r14 = t159;

    // 0x140562839: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5599;

    // 0x14056284a: mov r9, qword ptr [rbp - 0x100]
    r9 = v4695;

    // 0x140562864: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2792;

    // 0x14056286b: mov r9, qword ptr [rbp - 0x28]
    r9 = v6317;

    // 0x140562873: mov r11, qword ptr [rbp - 0x50]
    r11 = v6462;

    // 0x14056287c: mov r11, qword ptr [rbp - 0x70]
    r11 = v6497;

    // 0x1405628a2: setne al
    rax = t160;

    // 0x1405628a5: or al, r10b
    rax = t160;

    // 0x1405628c4: or rcx, r15
    rcx = v7289;

    // 0x1405628cb: add rcx, rsi
    rcx = v7415;

    // 0x1405628ec: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3241;

    // 0x1405628f3: add rax, rsi
    rax = v7650;

    // 0x140562910: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5485;

    // 0x140562914: imul rcx, rdi
    rcx = v7662;

    // 0x140562942: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4368;

    // 0x140562949: imul rax, rcx
    rax = t161;

    // 0x140562957: imul rdx, rcx
    rdx = t162;

    // 0x140562965: add rcx, rdx
    rcx = t163;

    // 0x140562968: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7742;

    // 0x14056296d: sub rdx, rcx
    rdx = t164;

    // 0x14056297a: add rsi, rdx
    rsi = t165;

    // 0x14056297d: imul rsi, rdi
    rsi = v7764;

    // 0x140562981: sub rdx, rsi
    rdx = t166;

    // 0x14056298e: add rdi, rdx
    rdi = t167;

    // 0x140562996: sub rdx, rdi
    rdx = v7776;

    // 0x1405629a3: add r8, rdx
    r8 = t168;

    // 0x1405629ab: sub rdx, r8
    rdx = v7798;

    // 0x1405629b8: add r10, rdx
    r10 = t169;

    // 0x1405629c0: add rax, qword ptr [rbp - 0x98]
    rax = t170;

    // 0x1405629c7: add rax, rcx
    rax = t171;

    // 0x1405629ca: add rax, rsi
    rax = t172;

    // 0x1405629cd: add rax, rdi
    rax = v7858;

    // 0x1405629d0: add rax, r8
    rax = v7866;

    // 0x1405629d3: add rax, r10
    rax = v7874;

    // 0x1405629e0: add rcx, rax
    rcx = t173;

    // 0x1405629e3: add rcx, r9
    rcx = t174;

    // 0x1405629ed: pop rbp
    rbp = v2057;

    // 0x141ba31ae: mov rbp, rsp
    rbp = v7921;

    // 0x141ba31b8: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v7707;

    // 0x141ba31fa: mov r8, rdx
    r8 = v8001;

    // 0x141ba31fd: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141ba320c: mov rcx, rdx
    rcx = v8007;

    // 0x141ba3212: mov rsi, rcx
    rsi = v8011;

    // 0x141ba3225: imul rdi, r8
    rdi = v8031;

    // 0x141ba3229: mov r13, r8
    r13 = v8003;

    // 0x141ba325c: mov rdi, rcx
    rdi = v8011;

    // 0x141ba326f: imul r8, r13
    r8 = v8109;

    // 0x141ba32ab: mov r8, rcx
    r8 = v8011;

    // 0x141ba32e3: mov rbx, qword ptr [r12 + 0x170]
    rbx = v7617;

    // 0x141ba32eb: add rbx, r8
    rbx = t175;

    // 0x141ba3307: mov r15, rbx
    r15 = v8294;

    // 0x141ba330a: mov r8, qword ptr [r12]
    r8 = v7470;

    // 0x141ba3315: mov r8, qword ptr [r12 + 8]
    r8 = v7483;

    // 0x141ba331e: mov r8, qword ptr [r12 + 0x30]
    r8 = v7496;

    // 0x141ba3327: mov r8, qword ptr [r12 + 0x48]
    r8 = v7151;

    // 0x141ba3330: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141ba333c: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ba3344: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7295;

    // 0x141ba3353: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7319;

    // 0x141ba335f: mov r8, qword ptr [r12 + 0xf8]
    r8 = v7378;

    // 0x141ba336e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141ba337d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141ba338c: mov r8, qword ptr [r12 + 0x198]
    r8 = v7686;

    // 0x141ba33a9: or r14, r15
    r14 = v8296;

    // 0x141ba33b3: add rax, rdi
    rax = v8467;

    // 0x141ba33e5: add r8, rdi
    r8 = v8514;

    // 0x141ba33f9: mov rsi, rbx
    rsi = v8363;

    // 0x141ba3426: imul rdx, r13
    rdx = v8609;

    // 0x141ba342a: mov rsi, rcx
    rsi = v8011;

    // 0x141ba344e: add r8, rdi
    r8 = v8668;

    // 0x141ba3483: imul rdi, r13
    rdi = v8749;

    // 0x141ba34c9: sub rcx, rsi
    rcx = v8830;

    // 0x141ba34dc: add rdi, rsi
    rdi = v8856;

    // 0x141ba34e3: add rdi, rdx
    rdi = v8864;

    // 0x141ba34f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v8378;

    // 0x141ba34f6: mov rsi, r11
    rsi = v8897;

    // 0x141ba350a: mov rax, rdx
    rax = v8922;

    // 0x141ba3518: mov r15, r8
    r15 = v8935;

    // 0x141ba352a: add r15, rcx
    r15 = v8948;

    // 0x141ba352d: mov r10, r15
    r10 = v8963;

    // 0x141ba3530: add r15, rax
    r15 = v8928;

    // 0x141ba3579: mov r9, r15
    r9 = v8973;

    // 0x141ba35d0: mov rax, qword ptr [rbp - 0x38]
    rax = v8378;

    // 0x141ba35e9: mov rsi, rcx
    rsi = v8990;

    // 0x141ba3662: mov r14, qword ptr [rbp - 0x30]
    r14 = v7943;

    // 0x141ba369d: btr r9, 0x3f
    r9 = v9468;

    // 0x141ba36bf: mov rax, qword ptr [rbp - 0x98]
    rax = v8363;

    // 0x141ba36dd: mov r10, r14
    r10 = v9482;

    // 0x141ba36e3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8043;

    // 0x141ba36ea: imul rcx, r14
    rcx = v9637;

    // 0x141ba3703: add rsi, r9
    rsi = v9590;

    // 0x141ba371a: mov r8, qword ptr [rbp - 0x38]
    r8 = v8378;

    // 0x141ba371e: mov rdi, r8
    rdi = v9721;

    // 0x141ba3721: xor rdi, rsi
    rdi = v9719;

    // 0x141ba3728: mov rdx, rdi
    rdx = v9732;

    // 0x141ba3732: mov r12, r10
    r12 = v9654;

    // 0x141ba3739: mov r15, rdi
    r15 = v9732;

    // 0x141ba3757: mov rdi, r8
    rdi = v9721;

    // 0x141ba375a: mov r11, r8
    r11 = v9721;

    // 0x141ba375d: xor rdi, rsi
    rdi = v9795;

    // 0x141ba3764: mov rdx, rdi
    rdx = v9808;

    // 0x141ba376b: mov r8, rdi
    r8 = v9808;

    // 0x141ba377b: mov r10, r8
    r10 = v9841;

    // 0x141ba3788: mov r9, r11
    r9 = v9799;

    // 0x141ba378b: xor r9, r8
    r9 = v9850;

    // 0x141ba3792: mov rdx, r9
    rdx = v9861;

    // 0x141ba3799: mov rdi, r9
    rdi = v9861;

    // 0x141ba37be: mov r8, r11
    r8 = v9799;

    // 0x141ba37c1: xor r8, rsi
    r8 = v9916;

    // 0x141ba37c8: mov rdx, r8
    rdx = v9927;

    // 0x141ba37cf: mov r9, r8
    r9 = v9927;

    // 0x141ba382a: mov r8, r11
    r8 = v9799;

    // 0x141ba382d: xor r8, rdi
    r8 = v10040;

    // 0x141ba3834: mov rdx, r8
    rdx = v10051;

    // 0x141ba383b: mov r9, r8
    r9 = v10051;

    // 0x141ba3852: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8129;

    // 0x141ba3856: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8167;

    // 0x141ba3881: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8475;

    // 0x141ba388c: mov r11, rcx
    r11 = v10142;

    // 0x141ba3899: mov r10, rax
    r10 = v10140;

    // 0x141ba389c: mov r8, rax
    r8 = v10140;

    // 0x141ba389f: xor r10, r9
    r10 = v10146;

    // 0x141ba38a6: mov rdx, r10
    rdx = v10159;

    // 0x141ba38b4: mov rdi, r10
    rdi = v10159;

    // 0x141ba38c4: mov r15, r11
    r15 = v10209;

    // 0x141ba38d5: mov r11, r8
    r11 = v10150;

    // 0x141ba38d8: mov rbx, r8
    rbx = v10150;

    // 0x141ba38db: xor r11, rsi
    r11 = v10229;

    // 0x141ba38e2: mov rdx, r11
    rdx = v10242;

    // 0x141ba38e9: mov r8, r11
    r8 = v10242;

    // 0x141ba3911: mov r11, rbx
    r11 = v10233;

    // 0x141ba3914: mov r9, rbx
    r9 = v10233;

    // 0x141ba3917: xor r9, rsi
    r9 = v10304;

    // 0x141ba391e: mov rdx, r9
    rdx = v10317;

    // 0x141ba3925: mov r10, r9
    r10 = v10317;

    // 0x141ba396a: sub rsi, r13
    rsi = v10399;

    // 0x141ba3974: imul rsi, rdi
    rsi = v10401;

    // 0x141ba398b: mov r9, r11
    r9 = v10306;

    // 0x141ba3995: xor r9, rdi
    r9 = v10442;

    // 0x141ba399c: mov rdx, r9
    rdx = v10464;

    // 0x141ba39a3: mov r10, r9
    r10 = v10464;

    // 0x141ba39d4: mov rbx, rdx
    rbx = v10531;

    // 0x141ba39e5: mov r9, r11
    r9 = v10306;

    // 0x141ba39e8: xor r9, rdi
    r9 = v10551;

    // 0x141ba39ef: mov rdx, r9
    rdx = v10562;

    // 0x141ba39f6: mov r10, r9
    r10 = v10562;

    // 0x141ba3a0d: add rsi, r13
    rsi = v10422;

    // 0x141ba3a24: add rax, rsi
    rax = v10613;

    // 0x141ba3a27: mov r11, rax
    r11 = v10643;

    // 0x141ba3a34: mov rax, qword ptr [rbp - 0x68]
    rax = v8337;

    // 0x141ba3a38: mov r8, rax
    r8 = v10655;

    // 0x141ba3a42: mov rdx, r8
    rdx = v10666;

    // 0x141ba3a52: mov rdi, r8
    rdi = v10666;

    // 0x141ba3a70: mov r8, rax
    r8 = v10655;

    // 0x141ba3a7a: mov rdx, r8
    rdx = v10738;

    // 0x141ba3a81: mov r9, r8
    r9 = v10738;

    // 0x141ba3aaf: mov r9, rax
    r9 = v10655;

    // 0x141ba3ab2: mov r15, rax
    r15 = v10655;

    // 0x141ba3abc: mov rdx, r9
    rdx = v10811;

    // 0x141ba3ac3: mov r10, r9
    r10 = v10811;

    // 0x141ba3aed: mov r14, qword ptr [rbp - 0x10]
    r14 = v8296;

    // 0x141ba3b1d: mov r9, r15
    r9 = v10802;

    // 0x141ba3b27: mov rdx, r9
    rdx = v10931;

    // 0x141ba3b2e: mov r10, r9
    r10 = v10931;

    // 0x141ba3b69: mov r9, r15
    r9 = v10802;

    // 0x141ba3b73: mov rdx, r9
    rdx = v11023;

    // 0x141ba3b7a: mov r10, r9
    r10 = v11023;

    // 0x141ba3ba3: mov rcx, r10
    rcx = v11087;

    // 0x141ba3ba9: mov r13, r11
    r13 = v10651;

    // 0x141ba3bb3: sub rcx, rbx
    rcx = v11107;

    // 0x141ba3bcd: mov r15, qword ptr [rbp - 0x40]
    r15 = v8311;

    // 0x141ba3bd1: mov r10, r15
    r10 = v11148;

    // 0x141ba3bd4: xor r10, r8
    r10 = t176;

    // 0x141ba3bd7: imul r10, r8
    r10 = t177;

    // 0x141ba3bdb: mov rsi, r10
    rsi = v11159;

    // 0x141ba3bde: shr rsi, 0x3c
    rsi = t178;

    // 0x141ba3be2: mov r11, r12
    r11 = v9747;

    // 0x141ba3bee: mov r9, r10
    r9 = v11159;

    // 0x141ba3bf3: shr r9, cl
    r9 = t179;

    // 0x141ba3bf6: mov ecx, esi
    rcx = t180;

    // 0x141ba3bf8: shr r9, cl
    r9 = t181;

    // 0x141ba3bfb: xor r9, r10
    r9 = t182;

    // 0x141ba3bfe: imul r9, r8
    r9 = t183;

    // 0x141ba3c0c: mov r14, r15
    r14 = v11148;

    // 0x141ba3c0f: xor r14, r10
    r14 = t184;

    // 0x141ba3c12: imul r14, r10
    r14 = t185;

    // 0x141ba3c16: mov rsi, r14
    rsi = v11234;

    // 0x141ba3c19: shr rsi, 0x3c
    rsi = t186;

    // 0x141ba3c1d: mov r8, r14
    r8 = v11234;

    // 0x141ba3c22: shr r8, cl
    r8 = t187;

    // 0x141ba3c25: mov ecx, esi
    rcx = t188;

    // 0x141ba3c27: shr r8, cl
    r8 = t189;

    // 0x141ba3c2a: xor r8, r14
    r8 = t190;

    // 0x141ba3c2d: imul r8, r10
    r8 = t191;

    // 0x141ba3c31: xor r9, r8
    r9 = t192;

    // 0x141ba3c3e: xor r14, r9
    r14 = t193;

    // 0x141ba3c4b: mov r10, r15
    r10 = v11148;

    // 0x141ba3c4e: xor r10, r9
    r10 = t194;

    // 0x141ba3c51: imul r10, r9
    r10 = t195;

    // 0x141ba3c55: mov rsi, r10
    rsi = v11306;

    // 0x141ba3c58: shr rsi, 0x3c
    rsi = t196;

    // 0x141ba3c5c: mov r12, r10
    r12 = v11306;

    // 0x141ba3c61: shr r12, cl
    r12 = t197;

    // 0x141ba3c64: mov ecx, esi
    rcx = t198;

    // 0x141ba3c66: shr r12, cl
    r12 = t199;

    // 0x141ba3c69: xor r12, r10
    r12 = t200;

    // 0x141ba3c6c: imul r12, r9
    r12 = t201;

    // 0x141ba3c70: xor r12, r8
    r12 = t202;

    // 0x141ba3c7d: xor rcx, r12
    rcx = t203;

    // 0x141ba3c84: mov rax, qword ptr [rbp - 0xa8]
    rax = v8817;

    // 0x141ba3c94: add r9, r13
    r9 = v11115;

    // 0x141ba3cb0: or rcx, r14
    rcx = t204;

    // 0x141ba3cb3: sete r14b
    r14 = t205;

    // 0x141ba3cb7: and r14b, al
    r14 = t206;

    // 0x141ba3cc4: mov rsi, r15
    rsi = v11148;

    // 0x141ba3cc7: xor rsi, r12
    rsi = t207;

    // 0x141ba3cca: imul rsi, r12
    rsi = t208;

    // 0x141ba3cce: mov rax, rsi
    rax = v11446;

    // 0x141ba3cd1: shr rax, 0x3c
    rax = t209;

    // 0x141ba3cd5: mov r13, rsi
    r13 = v11446;

    // 0x141ba3cda: shr r13, cl
    r13 = t210;

    // 0x141ba3cdd: mov ecx, eax
    rcx = t211;

    // 0x141ba3cdf: shr r13, cl
    r13 = t212;

    // 0x141ba3ce2: xor r13, rsi
    r13 = t213;

    // 0x141ba3ce5: imul r13, r12
    r13 = t214;

    // 0x141ba3ce9: xor r13, r8
    r13 = t215;

    // 0x141ba3d03: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8544;

    // 0x141ba3d1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8691;

    // 0x141ba3d2d: sete cl
    rcx = t216;

    // 0x141ba3d36: mov r12, rcx
    r12 = v11548;

    // 0x141ba3d43: mov r14, r15
    r14 = v11148;

    // 0x141ba3d46: xor r14, rax
    r14 = t217;

    // 0x141ba3d49: imul r14, rax
    r14 = t218;

    // 0x141ba3d4d: mov rsi, r14
    rsi = v11568;

    // 0x141ba3d50: shr rsi, 0x3c
    rsi = t219;

    // 0x141ba3d54: mov r13, r14
    r13 = v11568;

    // 0x141ba3d59: shr r13, cl
    r13 = t220;

    // 0x141ba3d5c: mov ecx, esi
    rcx = t221;

    // 0x141ba3d5e: shr r13, cl
    r13 = t222;

    // 0x141ba3d61: xor r13, r14
    r13 = t223;

    // 0x141ba3d64: imul r13, rax
    r13 = t224;

    // 0x141ba3d68: xor r13, r8
    r13 = t225;

    // 0x141ba3d72: mov rax, r13
    rax = v11613;

    // 0x141ba3d75: sub rax, qword ptr [rbp - 0xa0]
    rax = t226;

    // 0x141ba3d7c: sub rax, rbx
    rax = v11633;

    // 0x141ba3d7f: sub rax, rdi
    rax = v11641;

    // 0x141ba3d82: sub rax, r10
    rax = v11649;

    // 0x141ba3d8f: add rcx, rax
    rcx = t227;

    // 0x141ba3d92: add r9, qword ptr [rbp - 0xe0]
    r9 = t228;

    // 0x141ba3d99: add r9, r10
    r9 = v11675;

    // 0x141ba3da6: add rax, r9
    rax = t229;

    // 0x141ba3dad: mov r10, r12
    r10 = v11555;

    // 0x141ba3db7: add rax, rcx
    rax = v11693;

    // 0x141ba3dbe: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8404;

    // 0x141ba3dc5: sub r15, rdi
    r15 = t230;

    // 0x141ba3dc8: mov r9, qword ptr [rbp - 0x60]
    r9 = v10209;

    // 0x141ba3dcc: mov rdx, r9
    rdx = v11747;

    // 0x141ba3dd3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7943;

    // 0x141ba3ddf: mov rax, r11
    rax = v11512;

    // 0x141ba3de5: lea rcx, [rdi + rdx]
    rcx = v11737;

    // 0x141ba3de9: sub rax, rcx
    rax = t231;

    // 0x141ba3dec: mov r12, qword ptr [rbp - 0x50]
    r12 = v10409;

    // 0x141ba3df0: imul rax, r12
    rax = v11785;

    // 0x141ba3df4: add rdx, rax
    rdx = v11795;

    // 0x141ba3df7: sub r15, rdx
    r15 = t232;

    // 0x141ba3e07: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8363;

    // 0x141ba3e0e: sub rsi, rcx
    rsi = t233;

    // 0x141ba3e11: add rsi, rdx
    rsi = t234;

    // 0x141ba3e14: mov rdx, r15
    rdx = v11807;

    // 0x141ba3e17: mov r14, qword ptr [rbp - 0x18]
    r14 = v10531;

    // 0x141ba3e1f: sub rsi, rax
    rsi = t235;

    // 0x141ba3e22: sub rsi, rdx
    rsi = v11850;

    // 0x141ba3e2f: add rdi, rsi
    rdi = t236;

    // 0x141ba3e32: add rax, rcx
    rax = t237;

    // 0x141ba3e35: sub r15, rdx
    r15 = v11807;

    // 0x141ba3e38: add rax, rdx
    rax = v11876;

    // 0x141ba3e3b: mov r11, qword ptr [rbp - 0x20]
    r11 = v10894;

    // 0x141ba3e43: sub r15, rdi
    r15 = v11884;

    // 0x141ba3e46: add rax, rdi
    rax = v11892;

    // 0x141ba3e49: mov rcx, r10
    rcx = v11705;

    // 0x141ba3e4c: or rcx, qword ptr [rbp - 0x10]
    rcx = v11402;

    // 0x141ba3e50: mov rdx, rcx
    rdx = v11924;

    // 0x141ba3e53: mov rbx, rcx
    rbx = v11924;

    // 0x141ba3e5a: mov r10, qword ptr [rbp - 0x28]
    r10 = v11058;

    // 0x141ba3e5e: or rdx, r10
    rdx = v11946;

    // 0x141ba3e6c: add rax, r15
    rax = v11914;

    // 0x141ba3e6f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8324;

    // 0x141ba3e73: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11529;

    // 0x141ba3e77: sub rsi, rcx
    rsi = v11978;

    // 0x141ba3e7a: mov rdx, r9
    rdx = v11747;

    // 0x141ba3e81: add rcx, rdx
    rcx = v11992;

    // 0x141ba3e84: mov r13, qword ptr [rbp - 0x108]
    r13 = v8417;

    // 0x141ba3e8b: sub r13, rcx
    r13 = v12004;

    // 0x141ba3e8e: imul r13, r12
    r13 = v12006;

    // 0x141ba3e92: mov r15, r12
    r15 = v11793;

    // 0x141ba3e95: add rdx, r13
    rdx = v12014;

    // 0x141ba3e98: sub rsi, rdx
    rsi = t238;

    // 0x141ba3e9b: mov rdx, rsi
    rdx = v12028;

    // 0x141ba3e9e: mov rdi, rsi
    rdi = v12028;

    // 0x141ba3eaf: mov r12, qword ptr [rbp - 0x30]
    r12 = v7943;

    // 0x141ba3eb6: sub rsi, rcx
    rsi = v12048;

    // 0x141ba3eb9: sub rsi, r13
    rsi = t239;

    // 0x141ba3ebc: sub rsi, rdx
    rsi = v12063;

    // 0x141ba3ec9: add r8, rsi
    r8 = t240;

    // 0x141ba3ecc: add r13, rcx
    r13 = v12014;

    // 0x141ba3ecf: sub rdi, rdx
    rdi = v12038;

    // 0x141ba3ed2: add r13, rdx
    r13 = v12089;

    // 0x141ba3ed5: or r10, r11
    r10 = v11900;

    // 0x141ba3ee0: sub rdi, r8
    rdi = v12097;

    // 0x141ba3ee3: add r13, r8
    r13 = v12105;

    // 0x141ba3eea: add r13, rdi
    r13 = v12143;

    // 0x141ba3ef7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8337;

    // 0x141ba3f03: mov rsi, r14
    rsi = v11844;

    // 0x141ba3f06: or rsi, r15
    rsi = v12018;

    // 0x141ba3f09: imul rsi, rcx
    rsi = v12171;

    // 0x141ba3f1c: mov r9, r8
    r9 = v12192;

    // 0x141ba3f1f: xor r9, r11
    r9 = v12194;

    // 0x141ba3f26: mov rdx, r9
    rdx = v12205;

    // 0x141ba3f2d: mov r10, r9
    r10 = v12205;

    // 0x141ba3f4c: mov r14, r8
    r14 = v12192;

    // 0x141ba3f4f: xor r14, rbx
    r14 = v12247;

    // 0x141ba3f56: mov rdx, r14
    rdx = v12258;

    // 0x141ba3f5d: mov r9, r14
    r9 = v12258;

    // 0x141ba3f83: mov rbx, r8
    rbx = v12192;

    // 0x141ba3f86: xor rbx, r11
    rbx = v12313;

    // 0x141ba3f8d: mov rdx, rbx
    rdx = v12324;

    // 0x141ba3f94: mov r14, rbx
    r14 = v12324;

    // 0x141ba3fee: xor r8, rbx
    r8 = v12434;

    // 0x141ba3ff5: mov rdx, r8
    rdx = v12443;

    // 0x141ba3ffc: mov r14, r8
    r14 = v12443;

    // 0x141ba4014: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8876;

    // 0x141ba401b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9700;

    // 0x141ba403f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7468;

    // 0x141ba4046: mov r8, qword ptr [rbp - 0x70]
    r8 = v11718;

    // 0x141ba4055: mov r13, rcx
    r13 = v12528;

    // 0x141ba4064: mov r14, qword ptr [rbp - 0x78]
    r14 = v8237;

    // 0x141ba4079: sub rdi, rdx
    rdi = v12618;

    // 0x141ba4094: add rsi, rdx
    rsi = v12655;

    // 0x141ba4097: mov r12, qword ptr [rbp - 0x40]
    r12 = v11924;

    // 0x141ba409f: add rsi, rdi
    rsi = v12663;

    // 0x141ba40a6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7943;

    // 0x141ba40b0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8365;

    // 0x141ba40b7: and rdx, 0xffffffffffffff00
    rdx = t241;

    // 0x141ba40c1: or rax, rdx
    rax = t242;

    // 0x141ba40c4: mov rcx, rax
    rcx = v12726;

    // 0x141ba40d8: mov rax, qword ptr [rbp - 0xe8]
    rax = v11512;

    // 0x141ba40f6: sub r11, rcx
    r11 = t243;

    // 0x141ba40f9: add r11, rax
    r11 = v12804;

    // 0x141ba411a: add r14, qword ptr [rbp - 0x48]
    r14 = v12588;

    // 0x141ba411e: mov r10, qword ptr [rbp - 0x50]
    r10 = v10409;

    // 0x141ba4122: imul r11, r10
    r11 = v12812;

    // 0x141ba4126: imul rcx, r10
    rcx = v12839;

    // 0x141ba4138: mov r8, qword ptr [rbp - 0x60]
    r8 = v10209;

    // 0x141ba414e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8258;

    // 0x141ba4159: mov rdx, r14
    rdx = v12847;

    // 0x141ba415c: sub rdx, r8
    rdx = v12896;

    // 0x141ba415f: imul rdx, r10
    rdx = v12898;

    // 0x141ba416d: add rax, rbx
    rax = v12910;

    // 0x141ba4170: imul rax, r10
    rax = v12912;

    // 0x141ba4178: mov r15, qword ptr [rbp - 0x20]
    r15 = v10894;

    // 0x141ba417c: or r10, r15
    r10 = v12855;

    // 0x141ba417f: or r10, qword ptr [rbp - 0x28]
    r10 = v12937;

    // 0x141ba4183: or r10, r12
    r10 = v12944;

    // 0x141ba4186: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10531;

    // 0x141ba418a: or r10, rcx
    r10 = v12951;

    // 0x141ba418d: mov rax, qword ptr [rbp - 0x90]
    rax = v8404;

    // 0x141ba4194: mov r14, qword ptr [rbp - 0x120]
    r14 = v8350;

    // 0x141ba419b: sub rax, r14
    rax = t244;

    // 0x141ba419e: imul rax, r10
    rax = v12971;

    // 0x141ba41a2: add rax, r14
    rax = t245;

    // 0x141ba41ac: mov rax, qword ptr [rbp - 0xc8]
    rax = v8391;

    // 0x141ba41b3: sub r14, rax
    r14 = t246;

    // 0x141ba41b6: imul r14, r10
    r14 = v13004;

    // 0x141ba41ba: add r14, rax
    r14 = t247;

    // 0x141ba41c1: mov r14, qword ptr [rbp - 0x88]
    r14 = v8365;

    // 0x141ba41c8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12726;

    // 0x141ba41cf: sub r14, rsi
    r14 = t248;

    // 0x141ba41d2: add rsi, r11
    rsi = t249;

    // 0x141ba41d9: sub r14, r11
    r14 = t250;

    // 0x141ba41dc: lea r10, [r8 + rdx]
    r10 = v12906;

    // 0x141ba41e7: add r8, qword ptr [rbp - 0xd0]
    r8 = v8217;

    // 0x141ba41ee: mov r11, qword ptr [rbp - 0x98]
    r11 = v8363;

    // 0x141ba4202: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7943;

    // 0x141ba420f: mov rax, rdi
    rax = v12890;

    // 0x141ba4212: sub rax, r10
    rax = t251;

    // 0x141ba4215: mov r8, rax
    r8 = v13134;

    // 0x141ba421c: sub r11, r8
    r11 = v13124;

    // 0x141ba422c: mov r12, r15
    r12 = v12935;

    // 0x141ba4233: mov rdx, rax
    rdx = v13134;

    // 0x141ba4236: sub rdx, r8
    rdx = v13172;

    // 0x141ba4239: sub rdx, r10
    rdx = v13174;

    // 0x141ba423c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v11948;

    // 0x141ba424e: or r11, r15
    r11 = v12935;

    // 0x141ba4251: or r11, rcx
    r11 = v12958;

    // 0x141ba4254: mov rdi, rcx
    rdi = v12958;

    // 0x141ba425b: add r11, qword ptr [rbp - 0x50]
    r11 = v13047;

    // 0x141ba4266: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12861;

    // 0x141ba426e: mov rax, qword ptr [rbp - 0x38]
    rax = v8378;

    // 0x141ba4275: mov r11, rax
    r11 = v13258;

    // 0x141ba428c: sub r14, r11
    r14 = v13281;

    // 0x141ba42a1: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8430;

    // 0x141ba42ab: sub r14, r11
    r14 = v13313;

    // 0x141ba42ae: add r11, r15
    r11 = v13307;

    // 0x141ba42b1: sub r14, r15
    r14 = v13321;

    // 0x141ba42b4: add rdx, r11
    rdx = v13248;

    // 0x141ba42b7: sub rax, r11
    rax = v13258;

    // 0x141ba42bf: add rdx, r14
    rdx = v13345;

    // 0x141ba42c2: sub rax, r14
    rax = v13353;

    // 0x141ba42c5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11555;

    // 0x141ba42d0: add rax, rdx
    rax = v13365;

    // 0x141ba42f5: or r11, qword ptr [rbp - 0x128]
    r11 = v7971;

    // 0x141ba42fc: or r11, r12
    r11 = v13166;

    // 0x141ba42ff: mov r15, qword ptr [rbp - 0x28]
    r15 = v11058;

    // 0x141ba4303: or r11, r15
    r11 = v13442;

    // 0x141ba4306: or r11, qword ptr [rbp - 0x40]
    r11 = v11924;

    // 0x141ba430a: mov rax, qword ptr [rbp - 0x100]
    rax = v10306;

    // 0x141ba4311: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8391;

    // 0x141ba4318: sub rcx, rax
    rcx = v13460;

    // 0x141ba431b: or r11, rdi
    r11 = v13221;

    // 0x141ba4322: add r11, rax
    r11 = v13458;

    // 0x141ba432c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12983;

    // 0x141ba433a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12636;

    // 0x141ba4345: add rcx, r8
    rcx = v13144;

    // 0x141ba4348: add rcx, r10
    rcx = v13168;

    // 0x141ba434b: add rcx, qword ptr [rbp - 0xc0]
    rcx = v13192;

    // 0x141ba4359: mov rax, qword ptr [rbp - 0x118]
    rax = v9996;

    // 0x141ba4360: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11087;

    // 0x141ba4377: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8298;

    // 0x141ba437e: add rax, rdi
    rax = t252;

    // 0x141ba4381: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8363;

    // 0x141ba4388: add rdi, rsi
    rdi = t253;

    // 0x141ba438b: add r9, rsi
    r9 = v13590;

    // 0x141ba438e: sub rsi, rax
    rsi = t254;

    // 0x141ba4391: add rsi, rdx
    rsi = t255;

    // 0x141ba4398: sub rsi, rcx
    rsi = v13616;

    // 0x141ba43a5: add rdx, rsi
    rdx = t256;

    // 0x141ba43a8: mov r10, qword ptr [rbp - 0x10]
    r10 = v11402;

    // 0x141ba43b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8430;

    // 0x141ba43b7: sub rsi, rax
    rsi = t257;

    // 0x141ba43ba: sub rsi, rcx
    rsi = v13654;

    // 0x141ba43bd: sub rsi, rdx
    rsi = v13662;

    // 0x141ba43c0: mov r8, rsi
    r8 = v13670;

    // 0x141ba43cd: add rsi, r8
    rsi = t258;

    // 0x141ba43d0: add rax, rcx
    rax = v13582;

    // 0x141ba43d3: add rax, rdx
    rax = v13690;

    // 0x141ba43e0: add rcx, rax
    rcx = t259;

    // 0x141ba43e3: mov rax, r14
    rax = v13381;

    // 0x141ba43ea: add rcx, rsi
    rcx = v13708;

    // 0x141ba43fe: add rcx, qword ptr [rbp - 0xa8]
    rcx = t260;

    // 0x141ba440f: add rdx, rdi
    rdx = t261;

    // 0x141ba4416: add rdx, rcx
    rdx = v13753;

    // 0x141ba4420: mov r14, qword ptr [rbp - 0x60]
    r14 = v12920;

    // 0x141ba4439: sub rbx, rcx
    rbx = v13786;

    // 0x141ba444e: sub rbx, rdx
    rbx = v13808;

    // 0x141ba4462: sub rbx, rsi
    rbx = v13830;

    // 0x141ba4476: sub rbx, rdi
    rbx = v13852;

    // 0x141ba448d: add r9, rcx
    r9 = v13896;

    // 0x141ba4490: add r9, rdx
    r9 = v13904;

    // 0x141ba4493: add r9, rsi
    r9 = v13912;

    // 0x141ba4496: add r9, rdi
    r9 = v13920;

    // 0x141ba4499: add r9, r8
    r9 = v13928;

    // 0x141ba44a9: add rax, qword ptr [rbp - 0x70]
    rax = t262;

    // 0x141ba44ad: mov r12, r13
    r12 = v12565;

    // 0x141ba44b7: pop rbp
    rbp = v7916;

    // 0x140494260: mov rsp, r12
    rsp = v13962;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12155;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12677;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13016;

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
    r9 = v13227;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13387;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13481;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13500;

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
    rdx = v13539;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13996;

    // 0x14014ff7b: mov rax, rcx
    rax = v13990;

    // 0x14014ff88: mov r10, rsi
    r10 = v14124;

    // 0x14014ff8b: imul r10, r8
    r10 = t263;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14132;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t264;

    // 0x14014ff96: mov rcx, r10
    rcx = v14132;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t265;

    // 0x14014ff9d: shr rbx, cl
    rbx = t266;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14046;

    // 0x14014ffa3: xor rbx, r10
    rbx = t267;

    // 0x14014ffa6: imul rbx, r8
    rbx = t268;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t269;

    // 0x14014ffad: shl rax, 0x30
    rax = t270;

    // 0x14014ffb1: or rax, r9
    rax = t271;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t272;

    // 0x14014ffc9: neg rcx
    rcx = t273;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t274;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t275;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t276;

    // 0x14014fff8: imul rdx, rbx
    rdx = t277;

    // 0x140150003: sub r9, rdx
    r9 = t278;

    // 0x140150006: mov rdx, rax
    rdx = v14188;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x140455ba0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426a5f27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426a5f38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140561929: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140561944: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x14056196c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd4804540491ffbb2;

    // 0x140561972: mov r8d, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1405619dd: cmp rdx, rdi
    *(bytes<0>*)<sym> = t364;

    // 0x1405619e0: adc r9d, r8d
    *(bytes<0>*)<sym> = t365;

    // 0x1405619e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405619f3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t366;
    *(uint8_t*)0x7fff001fecce = t367;
    *(uint8_t*)0x7fff001feccd = t368;
    *(uint8_t*)0x7fff001feccc = t369;
    *(uint8_t*)0x7fff001feccb = t370;
    *(uint8_t*)0x7fff001fecca = t371;
    *(uint8_t*)0x7fff001fecc9 = t372;
    *(uint64_t*)0x7fff001fecc8 = v3045;

    // 0x140561a1d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x140561a20: mov ecx, r11d
    *(bytes<0>*)<sym> = t374;

    // 0x140561a23: adc ecx, 0
    *(bytes<0>*)<sym> = t375;

    // 0x140561a47: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3164;

    // 0x140561a61: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2832;

    // 0x140561a79: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1e194e921ed879d4;

    // 0x140561a84: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3241;

    // 0x140561a8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t376;
    *(uint8_t*)0x7fff001fed16 = t377;
    *(uint8_t*)0x7fff001fed15 = t378;
    *(uint8_t*)0x7fff001fed14 = t379;
    *(uint8_t*)0x7fff001fed13 = t380;
    *(uint8_t*)0x7fff001fed12 = t381;
    *(uint8_t*)0x7fff001fed11 = t382;
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x140561aa1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x140561aac: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3282;

    // 0x140561ab7: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t390;
    *(uint8_t*)0x7fff001fecde = t391;
    *(uint8_t*)0x7fff001fecdd = t392;
    *(uint8_t*)0x7fff001fecdc = t393;
    *(uint8_t*)0x7fff001fecdb = t394;
    *(uint8_t*)0x7fff001fecda = t395;
    *(uint8_t*)0x7fff001fecd9 = t396;
    *(uint64_t*)0x7fff001fecd8 = v3295;

    // 0x140561ac5: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t397;
    *(uint8_t*)0x7fff001fecee = t398;
    *(uint8_t*)0x7fff001feced = t399;
    *(uint8_t*)0x7fff001fecec = t400;
    *(uint8_t*)0x7fff001feceb = t401;
    *(uint8_t*)0x7fff001fecea = t402;
    *(uint8_t*)0x7fff001fece9 = t403;
    *(uint64_t*)0x7fff001fece8 = v3308;

    // 0x140561ad3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t404;
    *(uint8_t*)0x7fff001fedc6 = t405;
    *(uint8_t*)0x7fff001fedc5 = t406;
    *(uint8_t*)0x7fff001fedc4 = t407;
    *(uint8_t*)0x7fff001fedc3 = t408;
    *(uint8_t*)0x7fff001fedc2 = t409;
    *(uint8_t*)0x7fff001fedc1 = t410;
    *(uint64_t*)0x7fff001fedc0 = v3321;

    // 0x140561ade: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t411;
    *(uint8_t*)0x7fff001fecd6 = t412;
    *(uint8_t*)0x7fff001fecd5 = t413;
    *(uint8_t*)0x7fff001fecd4 = t414;
    *(uint8_t*)0x7fff001fecd3 = t415;
    *(uint8_t*)0x7fff001fecd2 = t416;
    *(uint8_t*)0x7fff001fecd1 = t417;
    *(uint64_t*)0x7fff001fecd0 = v3334;

    // 0x140561b02: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v3359;

    // 0x140561b11: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3382;

    // 0x140561b22: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3402;

    // 0x140561b33: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v3422;

    // 0x140561b3d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t425;
    *(uint8_t*)0x7fff001fedee = t426;
    *(uint8_t*)0x7fff001feded = t427;
    *(uint8_t*)0x7fff001fedec = t428;
    *(uint8_t*)0x7fff001fedeb = t429;
    *(uint8_t*)0x7fff001fedea = t430;
    *(uint8_t*)0x7fff001fede9 = t431;
    *(uint64_t*)0x7fff001fede8 = v3441;

    // 0x140561b44: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3267;

    // 0x140561b4c: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v3473;

    // 0x140561b64: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3494;

    // 0x140561b6e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xb8;
    *(uint8_t*)0x7fff001fecf6 = 0x14;
    *(uint8_t*)0x7fff001fecf5 = 0x58;
    *(uint8_t*)0x7fff001fecf4 = 0xb;
    *(uint8_t*)0x7fff001fecf3 = 0xcc;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x3c;
    *(uint64_t*)0x7fff001fecf0 = v3513;

    // 0x140561b7a: cmp rdx, rax
    *(bytes<0>*)<sym> = t432;

    // 0x140561b7d: adc r11d, 0
    *(bytes<0>*)<sym> = t433;

    // 0x140561b92: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x1e194e921ed879d3;

    // 0x140561b95: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140561ba2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v3558;

    // 0x140561ba6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x140561bae: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t441;
    *(uint8_t*)0x7fff001fed56 = t442;
    *(uint8_t*)0x7fff001fed55 = t443;
    *(uint8_t*)0x7fff001fed54 = t444;
    *(uint8_t*)0x7fff001fed53 = t445;
    *(uint8_t*)0x7fff001fed52 = t446;
    *(uint8_t*)0x7fff001fed51 = t447;
    *(uint64_t*)0x7fff001fed50 = v3613;

    // 0x140561be6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3675;

    // 0x140561c46: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3786;

    // 0x140561c91: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3865;

    // 0x140561cc6: mov ecx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x140561cf5: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x140561d34: mov ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x140561d73: mov ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x140561d93: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v4176;

    // 0x140561dc5: mov ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x140561de0: cmp r11, rax
    *(bytes<0>*)<sym> = t453;

    // 0x140561e0b: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x140561e28: and r10d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x140561e2b: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t455;
    *(uint8_t*)0x7fff001fecfe = t456;
    *(uint8_t*)0x7fff001fecfd = t457;
    *(uint8_t*)0x7fff001fecfc = t458;
    *(uint8_t*)0x7fff001fecfb = t459;
    *(uint8_t*)0x7fff001fecfa = t460;
    *(uint8_t*)0x7fff001fecf9 = t461;
    *(uint64_t*)0x7fff001fecf8 = v4368;

    // 0x140561e7f: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4463;

    // 0x140561e90: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4401;

    // 0x140561ecd: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x140561ed8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v4576;

    // 0x140561ee1: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x2;

    // 0x140561f43: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4695;

    // 0x140561fbc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x140561fd5: mov dword ptr [rbp - 0x74], ecx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x14056203c: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x24;

    // 0x140562065: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5038;

    // 0x1405620aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5118;

    // 0x1405620b8: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5147;

    // 0x1405620c9: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1405620f2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb5bda3a84622f01;

    // 0x1405620f5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140562103: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb5bda3a84622f02;

    // 0x1405621e6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5485;

    // 0x1405621f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5504;

    // 0x140562244: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5599;

    // 0x140562258: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5623;

    // 0x140562295: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t469;
    *(uint8_t*)0x7fff001fed8e = t470;
    *(uint8_t*)0x7fff001fed8d = t471;
    *(uint8_t*)0x7fff001fed8c = t472;
    *(uint8_t*)0x7fff001fed8b = t473;
    *(uint8_t*)0x7fff001fed8a = t474;
    *(uint8_t*)0x7fff001fed89 = t475;
    *(uint64_t*)0x7fff001fed88 = v5483;

    // 0x1405622a2: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t476;
    *(uint8_t*)0x7fff001fed86 = t477;
    *(uint8_t*)0x7fff001fed85 = t478;
    *(uint8_t*)0x7fff001fed84 = t479;
    *(uint8_t*)0x7fff001fed83 = t480;
    *(uint8_t*)0x7fff001fed82 = t481;
    *(uint8_t*)0x7fff001fed81 = t482;
    *(uint64_t*)0x7fff001fed80 = v5502;

    // 0x1405622d9: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14056230e: mov ecx, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x140562348: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x140562398: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6009;

    // 0x1405623bd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6041;

    // 0x1405623e8: mov ecx, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x140562406: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fecc7 = 0xbf;
    *(uint8_t*)0x7fff001fecc6 = 0xc8;
    *(uint8_t*)0x7fff001fecc5 = 0x99;
    *(uint8_t*)0x7fff001fecc4 = 0x2c;
    *(uint8_t*)0x7fff001fecc3 = 0x9f;
    *(uint8_t*)0x7fff001fecc2 = 0x39;
    *(uint8_t*)0x7fff001fecc1 = 0xb3;
    *(uint64_t*)0x7fff001fecc0 = v6105;

    // 0x140562423: cmp r15, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x14056244c: mov ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x14056249e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6209;

    // 0x1405624a5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t489;
    *(uint8_t*)0x7fff001fee0e = t490;
    *(uint8_t*)0x7fff001fee0d = t491;
    *(uint8_t*)0x7fff001fee0c = t492;
    *(uint8_t*)0x7fff001fee0b = t493;
    *(uint8_t*)0x7fff001fee0a = t494;
    *(uint8_t*)0x7fff001fee09 = t495;
    *(uint64_t*)0x7fff001fee08 = v6317;

    // 0x1405624ce: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6374;

    // 0x1405624fd: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6440;

    // 0x140562508: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v6462;

    // 0x140562521: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v6497;

    // 0x140562700: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb7c06377973e9cba;

    // 0x140562794: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7195;

    // 0x14056279d: cmp rsi, rax
    *(bytes<0>*)<sym> = v7195;

    // 0x14056286f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t510;
    *(uint8_t*)0x7fff001fee46 = t511;
    *(uint8_t*)0x7fff001fee45 = t512;
    *(uint8_t*)0x7fff001fee44 = t513;
    *(uint8_t*)0x7fff001fee43 = t514;
    *(uint8_t*)0x7fff001fee42 = t515;
    *(uint8_t*)0x7fff001fee41 = t516;
    *(uint64_t*)0x7fff001fee40 = v7470;

    // 0x140562877: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t517;
    *(uint8_t*)0x7fff001fee4e = t518;
    *(uint8_t*)0x7fff001fee4d = t519;
    *(uint8_t*)0x7fff001fee4c = t520;
    *(uint8_t*)0x7fff001fee4b = t521;
    *(uint8_t*)0x7fff001fee4a = t522;
    *(uint8_t*)0x7fff001fee49 = t523;
    *(uint64_t*)0x7fff001fee48 = v7483;

    // 0x140562880: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t524;
    *(uint8_t*)0x7fff001fee76 = t525;
    *(uint8_t*)0x7fff001fee75 = t526;
    *(uint8_t*)0x7fff001fee74 = t527;
    *(uint8_t*)0x7fff001fee73 = t528;
    *(uint8_t*)0x7fff001fee72 = t529;
    *(uint8_t*)0x7fff001fee71 = t530;
    *(uint64_t*)0x7fff001fee70 = v7496;

    // 0x140562885: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v7151;

    // 0x14056288a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v7295;

    // 0x140562892: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7319;

    // 0x14056289a: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v7378;

    // 0x1405628aa: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v5038;

    // 0x1405628ce: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v7617;

    // 0x14056291b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7686;

    // 0x140562930: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7707;

    // 0x141ba31ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v7916;

    // 0x141ba31da: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f5597fded25e5f;

    // 0x141ba31e1: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7971;

    // 0x141ba31f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f5597fded25e60;

    // 0x141ba3279: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8129;

    // 0x141ba329a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8167;

    // 0x141ba32cb: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xc;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x3b;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0xa;
    *(uint8_t*)0x7fff001fed61 = 0x42;
    *(uint64_t*)0x7fff001fed60 = v8217;

    // 0x141ba32df: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v8237;

    // 0x141ba32ee: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t559;
    *(uint8_t*)0x7fff001fed76 = t560;
    *(uint8_t*)0x7fff001fed75 = t561;
    *(uint8_t*)0x7fff001fed74 = t562;
    *(uint8_t*)0x7fff001fed73 = t563;
    *(uint8_t*)0x7fff001fed72 = t564;
    *(uint8_t*)0x7fff001fed71 = t565;
    *(uint64_t*)0x7fff001fed70 = v8258;

    // 0x141ba3301: cmp r11, r8
    *(bytes<0>*)<sym> = 0xf735fc2186ea4796;

    // 0x141ba330e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t566;
    *(uint8_t*)0x7fff001fed56 = t567;
    *(uint8_t*)0x7fff001fed55 = t568;
    *(uint8_t*)0x7fff001fed54 = t569;
    *(uint8_t*)0x7fff001fed53 = t570;
    *(uint8_t*)0x7fff001fed52 = t571;
    *(uint8_t*)0x7fff001fed51 = t572;
    *(uint64_t*)0x7fff001fed50 = v8298;

    // 0x141ba331a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t573;
    *(uint8_t*)0x7fff001fedf6 = t574;
    *(uint8_t*)0x7fff001fedf5 = t575;
    *(uint8_t*)0x7fff001fedf4 = t576;
    *(uint8_t*)0x7fff001fedf3 = t577;
    *(uint8_t*)0x7fff001fedf2 = t578;
    *(uint8_t*)0x7fff001fedf1 = t579;
    *(uint64_t*)0x7fff001fedf0 = v8311;

    // 0x141ba3323: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v8324;

    // 0x141ba332c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v8337;

    // 0x141ba3335: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t587;
    *(uint8_t*)0x7fff001fed16 = t588;
    *(uint8_t*)0x7fff001fed15 = t589;
    *(uint8_t*)0x7fff001fed14 = t590;
    *(uint8_t*)0x7fff001fed13 = t591;
    *(uint8_t*)0x7fff001fed12 = t592;
    *(uint8_t*)0x7fff001fed11 = t593;
    *(uint64_t*)0x7fff001fed10 = v8350;

    // 0x141ba334c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t594;
    *(uint8_t*)0x7fff001fedae = t595;
    *(uint8_t*)0x7fff001fedad = t596;
    *(uint8_t*)0x7fff001fedac = t597;
    *(uint8_t*)0x7fff001fedab = t598;
    *(uint8_t*)0x7fff001fedaa = t599;
    *(uint8_t*)0x7fff001feda9 = t600;
    *(uint64_t*)0x7fff001feda8 = v8365;

    // 0x141ba335b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8378;

    // 0x141ba3367: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t601;
    *(uint8_t*)0x7fff001fed6e = t602;
    *(uint8_t*)0x7fff001fed6d = t603;
    *(uint8_t*)0x7fff001fed6c = t604;
    *(uint8_t*)0x7fff001fed6b = t605;
    *(uint8_t*)0x7fff001fed6a = t606;
    *(uint8_t*)0x7fff001fed69 = t607;
    *(uint64_t*)0x7fff001fed68 = v8391;

    // 0x141ba3376: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint8_t*)0x7fff001feda3 = t612;
    *(uint8_t*)0x7fff001feda2 = t613;
    *(uint8_t*)0x7fff001feda1 = t614;
    *(uint64_t*)0x7fff001feda0 = v8404;

    // 0x141ba3385: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t615;
    *(uint8_t*)0x7fff001fed2e = t616;
    *(uint8_t*)0x7fff001fed2d = t617;
    *(uint8_t*)0x7fff001fed2c = t618;
    *(uint8_t*)0x7fff001fed2b = t619;
    *(uint8_t*)0x7fff001fed2a = t620;
    *(uint8_t*)0x7fff001fed29 = t621;
    *(uint64_t*)0x7fff001fed28 = v8417;

    // 0x141ba3394: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x6;
    *(uint8_t*)0x7fff001fed5e = 0x86;
    *(uint8_t*)0x7fff001fed5d = 0xbf;
    *(uint8_t*)0x7fff001fed5c = 0x22;
    *(uint8_t*)0x7fff001fed5b = 0xf6;
    *(uint8_t*)0x7fff001fed5a = 0x72;
    *(uint8_t*)0x7fff001fed59 = 0x5;
    *(uint64_t*)0x7fff001fed58 = v8430;

    // 0x141ba33a5: mov qword ptr [r8 + r9], rsi
    *(uint64_t*)0x7fff001fed00 = v8080;

    // 0x141ba33b6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8475;

    // 0x141ba33c7: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v8363;

    // 0x141ba33e8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8544;

    // 0x141ba341f: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v8043;

    // 0x141ba3446: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8296;

    // 0x141ba3451: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8691;

    // 0x141ba346f: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x85;
    *(uint8_t*)0x7fff001fee06 = 0x8;
    *(uint8_t*)0x7fff001fee05 = 0xc7;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0x31;
    *(uint8_t*)0x7fff001fee02 = 0x15;
    *(uint8_t*)0x7fff001fee01 = 0x4d;
    *(uint64_t*)0x7fff001fee00 = v7943;

    // 0x141ba34b8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcd9d4f7d9f307086;

    // 0x141ba34bf: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v8817;

    // 0x141ba34e6: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v8876;

    // 0x141ba3526: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8948;

    // 0x141ba3564: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v7468;

    // 0x141ba3593: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba359a: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xdb7f7;

    // 0x141ba35f2: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = v8948;

    // 0x141ba35f9: cmp rcx, r10
    *(bytes<0>*)<sym> = v8990;

    // 0x141ba360b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x13c976;

    // 0x141ba3636: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba3669: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffb714d;

    // 0x141ba3673: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba3684: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba36c9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x3a;
    *(uint8_t*)0x7fff001fedb5 = 0xce;
    *(uint8_t*)0x7fff001fedb4 = 0x79;
    *(uint8_t*)0x7fff001fedb3 = 0x2e;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v9590;

    // 0x141ba3709: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v9700;

    // 0x141ba3803: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x5a;
    *(uint8_t*)0x7fff001fed1e = 0x78;
    *(uint8_t*)0x7fff001fed1d = 0x1e;
    *(uint8_t*)0x7fff001fed1c = 0x47;
    *(uint8_t*)0x7fff001fed1b = 0x2b;
    *(uint8_t*)0x7fff001fed1a = 0x52;
    *(uint8_t*)0x7fff001fed19 = 0xb3;
    *(uint64_t*)0x7fff001fed18 = v9996;

    // 0x141ba385a: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed07 = 0x6d;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0xd5;
    *(uint8_t*)0x7fff001fed04 = 0xea;
    *(uint8_t*)0x7fff001fed03 = 0x7e;
    *(uint8_t*)0x7fff001fed02 = 0x2d;
    *(uint8_t*)0x7fff001fed01 = 0x1d;
    *(uint64_t*)0x7fff001fed00 = v10088;

    // 0x141ba3874: cmp r9, rax
    *(bytes<0>*)<sym> = 0x755d1ea42b4860d2;

    // 0x141ba38c7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v10209;

    // 0x141ba3970: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10409;

    // 0x141ba398e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10306;

    // 0x141ba39c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x550ba5763ed20f22;

    // 0x141ba39d7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10531;

    // 0x141ba3b04: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10894;

    // 0x141ba3b31: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x141ba3b59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbaa78634bdc662d4;

    // 0x141ba3b8e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11058;

    // 0x141ba3b9c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x9a;
    *(uint8_t*)0x7fff001fed86 = 0x94;
    *(uint8_t*)0x7fff001fed85 = 0x1b;
    *(uint8_t*)0x7fff001fed84 = 0x89;
    *(uint8_t*)0x7fff001fed83 = 0xb;
    *(uint8_t*)0x7fff001fed82 = 0xc0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11087;

    // 0x141ba3bac: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v10651;

    // 0x141ba3bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141ba3c25: mov ecx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x141ba3c64: mov ecx, esi
    *(bytes<0>*)<sym> = t624;

    // 0x141ba3ca8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11402;

    // 0x141ba3cdd: mov ecx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x141ba3cf6: cmp r13, rax
    *(bytes<0>*)<sym> = t626;

    // 0x141ba3d0b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11512;

    // 0x141ba3d24: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11529;

    // 0x141ba3d5c: mov ecx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x141ba3d6b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t628;
    *(uint8_t*)0x7fff001fed8e = t629;
    *(uint8_t*)0x7fff001fed8d = t630;
    *(uint8_t*)0x7fff001fed8c = t631;
    *(uint8_t*)0x7fff001fed8b = t632;
    *(uint8_t*)0x7fff001fed8a = t633;
    *(uint8_t*)0x7fff001fed89 = t634;
    *(uint64_t*)0x7fff001fed88 = v11613;

    // 0x141ba3db0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11555;

    // 0x141ba3dba: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t635;
    *(uint8_t*)0x7fff001fedc6 = t636;
    *(uint8_t*)0x7fff001fedc5 = t637;
    *(uint8_t*)0x7fff001fedc4 = t638;
    *(uint8_t*)0x7fff001fedc3 = t639;
    *(uint8_t*)0x7fff001fedc2 = t640;
    *(uint8_t*)0x7fff001fedc1 = t641;
    *(uint64_t*)0x7fff001fedc0 = v11718;

    // 0x141ba3e56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11924;

    // 0x141ba3e61: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11948;

    // 0x141ba3ed8: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12113;

    // 0x141ba4022: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12480;

    // 0x141ba403c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x72cbaef21bbf4019;

    // 0x141ba404a: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v12530;

    // 0x141ba404d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v11970;

    // 0x141ba4051: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v12155;

    // 0x141ba408d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2a;
    *(uint8_t*)0x7fff001fedce = 0x82;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0xe4;
    *(uint8_t*)0x7fff001fedcb = 0x81;
    *(uint8_t*)0x7fff001fedca = 0xcb;
    *(uint8_t*)0x7fff001fedc9 = 0x2e;
    *(uint64_t*)0x7fff001fedc8 = v12636;

    // 0x141ba40a2: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12677;

    // 0x141ba40c7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t663;
    *(uint8_t*)0x7fff001fed7e = t664;
    *(uint8_t*)0x7fff001fed7d = t665;
    *(uint8_t*)0x7fff001fed7c = t666;
    *(uint8_t*)0x7fff001fed7b = t667;
    *(uint8_t*)0x7fff001fed7a = t668;
    *(uint8_t*)0x7fff001fed79 = t669;
    *(uint64_t*)0x7fff001fed78 = v12726;

    // 0x141ba412a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x6d;
    *(uint8_t*)0x7fff001fedbe = 0xc6;
    *(uint8_t*)0x7fff001fedbd = 0x31;
    *(uint8_t*)0x7fff001fedbc = 0x86;
    *(uint8_t*)0x7fff001fedbb = 0xd1;
    *(uint8_t*)0x7fff001fedba = 0x32;
    *(uint8_t*)0x7fff001fedb9 = 0x48;
    *(uint64_t*)0x7fff001fedb8 = v12861;

    // 0x141ba4174: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x21;
    *(uint8_t*)0x7fff001fedd6 = 0x7f;
    *(uint8_t*)0x7fff001fedd5 = 0xb;
    *(uint8_t*)0x7fff001fedd4 = 0x2;
    *(uint8_t*)0x7fff001fedd3 = 0xa4;
    *(uint8_t*)0x7fff001fedd2 = 0x13;
    *(uint8_t*)0x7fff001fedd1 = 0x92;
    *(uint64_t*)0x7fff001fedd0 = v12920;

    // 0x141ba41a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t670;
    *(uint8_t*)0x7fff001feda6 = t671;
    *(uint8_t*)0x7fff001feda5 = t672;
    *(uint8_t*)0x7fff001feda4 = t673;
    *(uint8_t*)0x7fff001feda3 = t674;
    *(uint8_t*)0x7fff001feda2 = t675;
    *(uint8_t*)0x7fff001feda1 = t676;
    *(uint64_t*)0x7fff001feda0 = v12983;

    // 0x141ba41bd: mov qword ptr [r13 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t677;
    *(uint8_t*)0x7fff001fee96 = t678;
    *(uint8_t*)0x7fff001fee95 = t679;
    *(uint8_t*)0x7fff001fee94 = t680;
    *(uint8_t*)0x7fff001fee93 = t681;
    *(uint8_t*)0x7fff001fee92 = t682;
    *(uint8_t*)0x7fff001fee91 = t683;
    *(uint64_t*)0x7fff001fee90 = v13016;

    // 0x141ba41d5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t684;
    *(uint8_t*)0x7fff001fede6 = t685;
    *(uint8_t*)0x7fff001fede5 = t686;
    *(uint8_t*)0x7fff001fede4 = t687;
    *(uint8_t*)0x7fff001fede3 = t688;
    *(uint8_t*)0x7fff001fede2 = t689;
    *(uint8_t*)0x7fff001fede1 = t690;
    *(uint64_t*)0x7fff001fede0 = v13047;

    // 0x141ba41e0: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0x46;
    *(uint8_t*)0x7fff001fedac = 0x1b;
    *(uint8_t*)0x7fff001fedab = 0x7e;
    *(uint8_t*)0x7fff001fedaa = 0x34;
    *(uint8_t*)0x7fff001feda9 = 0xd1;
    *(uint64_t*)0x7fff001feda8 = v13074;

    // 0x141ba4247: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13192;

    // 0x141ba425f: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t691;
    *(uint8_t*)0x7fff001fef2e = t692;
    *(uint8_t*)0x7fff001fef2d = t693;
    *(uint8_t*)0x7fff001fef2c = t694;
    *(uint8_t*)0x7fff001fef2b = t695;
    *(uint8_t*)0x7fff001fef2a = t696;
    *(uint8_t*)0x7fff001fef29 = t697;
    *(uint64_t*)0x7fff001fef28 = v13227;

    // 0x141ba42d3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v13387;

    // 0x141ba4325: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13481;

    // 0x141ba4333: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t698;
    *(uint8_t*)0x7fff001fef66 = t699;
    *(uint8_t*)0x7fff001fef65 = t700;
    *(uint8_t*)0x7fff001fef64 = t701;
    *(uint8_t*)0x7fff001fef63 = t702;
    *(uint8_t*)0x7fff001fef62 = t703;
    *(uint8_t*)0x7fff001fef61 = t704;
    *(uint64_t*)0x7fff001fef60 = v13500;

    // 0x141ba4352: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13539;

    // 0x141ba43ed: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v13722;

    // 0x141ba4419: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t712;
    *(uint8_t*)0x7fff001fefe6 = t713;
    *(uint8_t*)0x7fff001fefe5 = t714;
    *(uint8_t*)0x7fff001fefe4 = t715;
    *(uint8_t*)0x7fff001fefe3 = t716;
    *(uint8_t*)0x7fff001fefe2 = t717;
    *(uint8_t*)0x7fff001fefe1 = t718;
    *(uint64_t*)0x7fff001fefe0 = v13765;

    // 0x140494263: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x140494268;

    // 0x140494270: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x140494274;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t719;
    *(uint8_t*)0x7fff001feff6 = t720;
    *(uint8_t*)0x7fff001feff5 = t721;
    *(uint8_t*)0x7fff001feff4 = t722;
    *(uint8_t*)0x7fff001feff3 = t723;
    *(uint8_t*)0x7fff001feff2 = t724;
    *(uint8_t*)0x7fff001feff1 = t725;
    *(uint64_t*)0x7fff001feff0 = v14002;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t726;
    *(uint8_t*)0x7fff001fefee = t727;
    *(uint8_t*)0x7fff001fefed = t728;
    *(uint8_t*)0x7fff001fefec = t729;
    *(uint8_t*)0x7fff001fefeb = t730;
    *(uint8_t*)0x7fff001fefea = t731;
    *(uint8_t*)0x7fff001fefe9 = t732;
    *(uint64_t*)0x7fff001fefe8 = v14010;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t733;
    *(uint8_t*)0x7fff001fefe6 = t734;
    *(uint8_t*)0x7fff001fefe5 = t735;
    *(uint8_t*)0x7fff001fefe4 = t736;
    *(uint8_t*)0x7fff001fefe3 = t737;
    *(uint8_t*)0x7fff001fefe2 = t738;
    *(uint8_t*)0x7fff001fefe1 = t739;
    *(uint64_t*)0x7fff001fefe0 = v14042;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v14040;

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
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;
```
