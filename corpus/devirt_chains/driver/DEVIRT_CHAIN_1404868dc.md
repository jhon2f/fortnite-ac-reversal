# Devirtualized pseudocode — chain driver_1404868dc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404868dc` |
| seed | `0xc32b6b5bcf319c52` |
| insns_emulated | `3776` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1042 |
| raw mem_writes | 6456 |
| stmts after lifting | 2358 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2834)
    t2 = (v2809 >> 0x20)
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
   t33 = (v3927 >> 0x2e)
   t34 = zext<?>(v3938)
   t35 = (v3931 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t36 = (v3941 ^ v3897)
   t37 = (v3948 * v3884)
   t38 = (v3961 ^ v3959)
   t39 = (v3963 * v3959)
   t40 = (v3974 >> 0x3c)
   t41 = (v3983 >> 0x2e)
   t42 = zext<?>(v3994)
   t43 = (v3987 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t44 = (v3997 ^ v3970)
   t45 = (v4004 * v3959)
   t46 = (v4011 ^ v3955)
   t47 = (v4022 + v4015)
   t48 = (v4034 ^ v4032)
   t49 = (v4036 * v4032)
   t50 = (v4047 >> 0x3c)
   t51 = (v4056 >> 0x2e)
   t52 = zext<?>(v4067)
   t53 = (v4060 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t54 = (v4070 ^ v4043)
   t55 = (v4077 * v4032)
   t56 = (v4084 ^ v3955)
   t57 = (v4095 ^ v4088)
   t58 = (v4106 ^ v4104)
   t59 = (v4108 * v4104)
   t60 = (v4119 >> 0x3c)
   t61 = (v4128 >> 0x2e)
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
   t73 = (v4231 >> 0x2e)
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
   t93 = (v5788 >> 0x20)
   t94 = zext<?>(v5799)
   t95 = (v5792 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t96 = (v5809 + v5724)
   t97 = (v5821 ^ v5819)
   t98 = (v5823 * v5819)
   t99 = (v5834 >> 0x3c)
  t100 = (v5843 >> 0x20)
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
  t111 = (v5917 >> 0x20)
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
  t123 = concat(0x49b499, ((v6031 == 1) ? 0x1 : 0x0))
  t124 = (v6058 ^ v6056)
  t125 = (v6060 * v6056)
  t126 = (v6071 >> 0x3c)
  t127 = (v6080 >> 0x20)
  t128 = zext<?>(v6091)
  t129 = (v6084 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t130 = concat(0x49b499, (((v6031 == 1) ? 0x1 : 0x0) & 0x1))
  t131 = (v6094 ^ v6067)
  t132 = (v6125 * v6056)
  t133 = (v6132 ^ v5882)
  t134 = concat(0x0, ((v6158 == 1) ? 0x1 : 0x0))
  t135 = (v5747 ^ v6164)
  t136 = (v6166 * v6164)
  t137 = (v6177 >> 0x3c)
  t138 = (v6186 >> 0x20)
  t139 = zext<?>(v6197)
  t140 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t141 = zext<?>(v6208)
  t142 = zext<?>(v6211)
  t143 = (v6200 ^ v6173)
  t144 = (v6219 * v6164)
  t145 = (v6226 ^ v5882)
  t146 = (v6230 - v5483)
  t147 = (v6237 - v5502)
  t148 = (v6253 - v6022)
  t149 = (v6269 + v6261)
  t150 = (v5991 + v3241)
  t151 = (v6279 + v6022)
  t152 = (v6295 + v6287)
  t153 = (v6271 * v6212)
  t154 = (v6297 + v6305)
  t155 = (v6367 - v6413)
  t156 = (v6413 + v3402)
  t157 = (v6433 + v6425)
  t158 = (v6212 | v6009)
  t159 = (v6417 * v6443)
  t160 = (v6435 + v6461)
  t161 = (v6484 - v6486)
  t162 = (v6488 * v6443)
  t163 = (v6496 + v6486)
  t164 = (v7140 * v7148)
  t165 = (v7150 + v7132)
  t166 = -(v7274)
  t167 = (v7284 * v7148)
  t168 = (v7294 + v7274)
  t169 = (v7310 * v7148)
  t170 = (v7332 * v7334)
  t171 = (v7346 * v7340)
  t172 = (v7353 + v7336)
  t173 = (v7340 * v7330)
  t174 = (v7365 + v3359)
  t175 = (v7369 * v7148)
  t176 = (v7377 + v7357)
  t177 = concat(extract<63:8>(v7357), 0x0)
  t178 = -(v7418)
  t179 = concat(extract<63:8>(v7298), 0x1)
  t180 = (v7609 * v7422)
  t181 = (v7616 + v7418)
  t182 = (v7729 * v7731)
  t183 = (v7737 * v7731)
  t184 = (v7743 + v7739)
  t185 = (v7739 - v7753)
  t186 = (v7765 + v7757)
  t187 = (v7757 - v7775)
  t188 = (v7787 + v7779)
  t189 = (v7809 + v7801)
  t190 = (v7801 - v7819)
  t191 = (v7831 + v7823)
  t192 = (v7833 * v6212)
  t193 = (v7733 + v3164)
  t194 = (v7845 + v7753)
  t195 = (v7853 + v7775)
  t196 = (v7869 + v7819)
  t197 = (v7877 + v7841)
  t198 = (v7893 + v7885)
  t199 = (v7895 + v7473)
  t200 = (v8077 * v8075)
  t201 = (v8083 >> 0x20)
  t202 = (v8092 >> 0x3c)
  t203 = (v8085 >> (zext<64>(extract<7:0>(v8094)) & 0x3f))
  t204 = (v8101 ^ v8079)
  t205 = (v8110 * v8075)
  t206 = (v8117 ^ v8071)
  t207 = (v8073 << 0x30)
  t208 = (v8128 | v7967)
  t209 = (v8142 * v8121)
  t210 = -(v8144)
  t211 = (v8160 * v8121)
  t212 = (v8166 ^ v8071)
  t213 = (v8168 ^ v8162)
  t214 = (v8182 * v8121)
  t215 = (v8188 - v8184)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<31:0>(v2809)
  t301 = (v2927 - v2885)
  t302 = (extract<31:0>(v2961) + zext<?>(v3000))
  t303 = extract<63:56>(v3045)
  t304 = extract<55:48>(v3045)
  t305 = extract<47:40>(v3045)
  t306 = extract<39:32>(v3045)
  t307 = extract<31:24>(v3045)
  t308 = extract<23:16>(v3045)
  t309 = extract<15:8>(v3045)
  t310 = (v3096 - v3079)
  t311 = extract<31:0>(v3103)
  t312 = (v3118 + zext<?>(v3112))
  t313 = extract<63:56>(v3254)
  t314 = extract<55:48>(v3254)
  t315 = extract<47:40>(v3254)
  t316 = extract<39:32>(v3254)
  t317 = extract<31:24>(v3254)
  t318 = extract<23:16>(v3254)
  t319 = extract<15:8>(v3254)
  t320 = extract<63:56>(v3269)
  t321 = extract<55:48>(v3269)
  t322 = extract<47:40>(v3269)
  t323 = extract<39:32>(v3269)
  t324 = extract<31:24>(v3269)
  t325 = extract<23:16>(v3269)
  t326 = extract<15:8>(v3269)
  t327 = extract<63:56>(v3295)
  t328 = extract<55:48>(v3295)
  t329 = extract<47:40>(v3295)
  t330 = extract<39:32>(v3295)
  t331 = extract<31:24>(v3295)
  t332 = extract<23:16>(v3295)
  t333 = extract<15:8>(v3295)
  t334 = extract<63:56>(v3308)
  t335 = extract<55:48>(v3308)
  t336 = extract<47:40>(v3308)
  t337 = extract<39:32>(v3308)
  t338 = extract<31:24>(v3308)
  t339 = extract<23:16>(v3308)
  t340 = extract<15:8>(v3308)
  t341 = extract<63:56>(v3321)
  t342 = extract<55:48>(v3321)
  t343 = extract<47:40>(v3321)
  t344 = extract<39:32>(v3321)
  t345 = extract<31:24>(v3321)
  t346 = extract<23:16>(v3321)
  t347 = extract<15:8>(v3321)
  t348 = extract<63:56>(v3334)
  t349 = extract<55:48>(v3334)
  t350 = extract<47:40>(v3334)
  t351 = extract<39:32>(v3334)
  t352 = extract<31:24>(v3334)
  t353 = extract<23:16>(v3334)
  t354 = extract<15:8>(v3334)
  t355 = extract<63:56>(v3359)
  t356 = extract<55:48>(v3359)
  t357 = extract<47:40>(v3359)
  t358 = extract<39:32>(v3359)
  t359 = extract<31:24>(v3359)
  t360 = extract<23:16>(v3359)
  t361 = extract<15:8>(v3359)
  t362 = extract<63:56>(v3441)
  t363 = extract<55:48>(v3441)
  t364 = extract<47:40>(v3441)
  t365 = extract<39:32>(v3441)
  t366 = extract<31:24>(v3441)
  t367 = extract<23:16>(v3441)
  t368 = extract<15:8>(v3441)
  t369 = (v3096 - v3532)
  t370 = (extract<31:0>(v3103) + zext<?>(v3536))
  t371 = extract<63:56>(v3558)
  t372 = extract<55:48>(v3558)
  t373 = extract<47:40>(v3558)
  t374 = extract<39:32>(v3558)
  t375 = extract<31:24>(v3558)
  t376 = extract<23:16>(v3558)
  t377 = extract<15:8>(v3558)
  t378 = extract<63:56>(v3613)
  t379 = extract<55:48>(v3613)
  t380 = extract<47:40>(v3613)
  t381 = extract<39:32>(v3613)
  t382 = extract<31:24>(v3613)
  t383 = extract<23:16>(v3613)
  t384 = extract<15:8>(v3613)
  t385 = extract<31:0>(v3903)
  t386 = extract<31:0>(v3976)
  t387 = extract<31:0>(v4049)
  t388 = extract<31:0>(v4121)
  t389 = extract<63:56>(v4176)
  t390 = extract<55:48>(v4176)
  t391 = extract<47:40>(v4176)
  t392 = extract<39:32>(v4176)
  t393 = extract<31:24>(v4176)
  t394 = extract<23:16>(v4176)
  t395 = extract<15:8>(v4176)
  t396 = extract<31:0>(v4224)
  t397 = (v4263 - v4270)
  t398 = (extract<31:0>(v4289) & extract<31:0>(v4205))
  t399 = extract<63:56>(v4368)
  t400 = extract<55:48>(v4368)
  t401 = extract<47:40>(v4368)
  t402 = extract<39:32>(v4368)
  t403 = extract<31:24>(v4367)
  t404 = extract<23:16>(v4367)
  t405 = extract<15:8>(v4367)
  t406 = extract<63:56>(v4576)
  t407 = extract<55:48>(v4576)
  t408 = extract<47:40>(v4576)
  t409 = extract<39:32>(v4576)
  t410 = extract<31:24>(v4576)
  t411 = extract<23:16>(v4576)
  t412 = extract<15:8>(v4576)
  t413 = extract<63:56>(v5483)
  t414 = extract<55:48>(v5483)
  t415 = extract<47:40>(v5483)
  t416 = extract<39:32>(v5483)
  t417 = extract<31:24>(v5483)
  t418 = extract<23:16>(v5483)
  t419 = extract<15:8>(v5483)
  t420 = extract<63:56>(v5502)
  t421 = extract<55:48>(v5502)
  t422 = extract<47:40>(v5502)
  t423 = extract<39:32>(v5502)
  t424 = extract<31:24>(v5502)
  t425 = extract<23:16>(v5502)
  t426 = extract<15:8>(v5502)
  t427 = extract<31:0>(v5764)
  t428 = extract<31:0>(v5836)
  t429 = extract<31:0>(v5910)
  t430 = extract<31:0>(v6073)
  t431 = (v6136 - v6143)
  t432 = extract<31:0>(v6179)
  t433 = (((v6031 == 1) ? 0x1 : 0x0) & 0x1)
  t434 = zext<?>(v6207)
  t435 = (extract<31:0>(v6162) & v6208)
  t436 = extract<63:56>(v6212)
  t437 = extract<55:48>(v6212)
  t438 = extract<47:40>(v6212)
  t439 = extract<39:32>(v6212)
  t440 = extract<31:24>(v6211)
  t441 = extract<23:16>(v6211)
  t442 = extract<15:8>(v6211)
  t443 = extract<63:56>(v6320)
  t444 = extract<55:48>(v6320)
  t445 = extract<47:40>(v6320)
  t446 = extract<39:32>(v6320)
  t447 = extract<31:24>(v6320)
  t448 = extract<23:16>(v6320)
  t449 = extract<15:8>(v6320)
  t450 = extract<63:56>(v6443)
  t451 = extract<55:48>(v6443)
  t452 = extract<47:40>(v6443)
  t453 = extract<39:32>(v6443)
  t454 = extract<31:24>(v6443)
  t455 = extract<23:16>(v6443)
  t456 = extract<15:8>(v6443)
  t457 = extract<63:56>(v6465)
  t458 = extract<55:48>(v6465)
  t459 = extract<47:40>(v6465)
  t460 = extract<39:32>(v6465)
  t461 = extract<31:24>(v6465)
  t462 = extract<23:16>(v6465)
  t463 = extract<15:8>(v6465)
  t464 = extract<63:56>(v6500)
  t465 = extract<55:48>(v6500)
  t466 = extract<47:40>(v6500)
  t467 = extract<39:32>(v6500)
  t468 = extract<31:24>(v6500)
  t469 = extract<23:16>(v6500)
  t470 = extract<15:8>(v6500)
  t471 = extract<63:56>(v7473)
  t472 = extract<55:48>(v7473)
  t473 = extract<47:40>(v7473)
  t474 = extract<39:32>(v7473)
  t475 = extract<31:24>(v7473)
  t476 = extract<23:16>(v7473)
  t477 = extract<15:8>(v7473)
  t478 = extract<63:56>(v7486)
  t479 = extract<55:48>(v7486)
  t480 = extract<47:40>(v7486)
  t481 = extract<39:32>(v7486)
  t482 = extract<31:24>(v7486)
  t483 = extract<23:16>(v7486)
  t484 = extract<15:8>(v7486)
  t485 = extract<63:56>(v7499)
  t486 = extract<55:48>(v7499)
  t487 = extract<47:40>(v7499)
  t488 = extract<39:32>(v7499)
  t489 = extract<31:24>(v7499)
  t490 = extract<23:16>(v7499)
  t491 = extract<15:8>(v7499)
  t492 = extract<63:56>(v7154)
  t493 = extract<55:48>(v7154)
  t494 = extract<47:40>(v7154)
  t495 = extract<39:32>(v7154)
  t496 = extract<31:24>(v7154)
  t497 = extract<23:16>(v7154)
  t498 = extract<15:8>(v7154)
  t499 = extract<63:56>(v7298)
  t500 = extract<55:48>(v7298)
  t501 = extract<47:40>(v7298)
  t502 = extract<39:32>(v7298)
  t503 = extract<31:24>(v7298)
  t504 = extract<23:16>(v7298)
  t505 = extract<15:8>(v7298)
  t506 = extract<63:56>(v7322)
  t507 = extract<55:48>(v7322)
  t508 = extract<47:40>(v7322)
  t509 = extract<39:32>(v7322)
  t510 = extract<31:24>(v7322)
  t511 = extract<23:16>(v7322)
  t512 = extract<15:8>(v7322)
  t513 = extract<63:56>(v7381)
  t514 = extract<55:48>(v7381)
  t515 = extract<47:40>(v7381)
  t516 = extract<39:32>(v7381)
  t517 = extract<31:24>(v7381)
  t518 = extract<23:16>(v7381)
  t519 = extract<15:8>(v7381)
  t520 = extract<63:56>(v7620)
  t521 = extract<55:48>(v7620)
  t522 = extract<47:40>(v7620)
  t523 = extract<39:32>(v7620)
  t524 = extract<31:24>(v7620)
  t525 = extract<23:16>(v7620)
  t526 = extract<15:8>(v7620)
  t527 = extract<63:56>(v7949)
  t528 = extract<55:48>(v7949)
  t529 = extract<47:40>(v7949)
  t530 = extract<39:32>(v7949)
  t531 = extract<31:24>(v7949)
  t532 = extract<23:16>(v7949)
  t533 = extract<15:8>(v7949)
  t534 = extract<63:56>(v7957)
  t535 = extract<55:48>(v7957)
  t536 = extract<47:40>(v7957)
  t537 = extract<39:32>(v7957)
  t538 = extract<31:24>(v7957)
  t539 = extract<23:16>(v7957)
  t540 = extract<15:8>(v7957)
  t541 = extract<63:56>(v7989)
  t542 = extract<55:48>(v7989)
  t543 = extract<47:40>(v7989)
  t544 = extract<39:32>(v7989)
  t545 = extract<31:24>(v7989)
  t546 = extract<23:16>(v7989)
  t547 = extract<15:8>(v7989)
  t548 = extract<63:56>(v7987)
  t549 = extract<55:48>(v7987)
  t550 = extract<47:40>(v7987)
  t551 = extract<39:32>(v7987)
  t552 = extract<31:24>(v7987)
  t553 = extract<23:16>(v7987)
  t554 = extract<15:8>(v7987)
  t555 = extract<7:0>(v8135)
  t556 = (0x2 * extract<7:0>(v8135))
  t557 = (0x3 * extract<7:0>(v8135))
  t558 = (0x4 * extract<7:0>(v8135))
  t559 = (0x5 * extract<7:0>(v8135))
  t560 = (0x6 * extract<7:0>(v8135))
  t561 = (0x7 * extract<7:0>(v8135))
  t562 = (0x8 * extract<7:0>(v8135))
  t563 = (0x9 * extract<7:0>(v8135))
  t564 = (0xa * extract<7:0>(v8135))
  t565 = (0xb * extract<7:0>(v8135))
  t566 = (0xc * extract<7:0>(v8135))
  t567 = (0xd * extract<7:0>(v8135))
  t568 = (0xe * extract<7:0>(v8135))
  t569 = (0xf * extract<7:0>(v8135))
  t570 = (0x10 * extract<7:0>(v8135))
  t571 = (0x11 * extract<7:0>(v8135))
  t572 = (0x12 * extract<7:0>(v8135))
  t573 = (0x13 * extract<7:0>(v8135))
  t574 = (0x14 * extract<7:0>(v8135))
  t575 = (0x15 * extract<7:0>(v8135))
  t576 = (0x16 * extract<7:0>(v8135))
  t577 = (0x17 * extract<7:0>(v8135))
  t578 = (0x18 * extract<7:0>(v8135))
  t579 = (0x19 * extract<7:0>(v8135))
  t580 = (0x1a * extract<7:0>(v8135))
  t581 = (0x1b * extract<7:0>(v8135))
  t582 = (0x1c * extract<7:0>(v8135))
  t583 = (0x1d * extract<7:0>(v8135))
  t584 = (0x1e * extract<7:0>(v8135))
  t585 = (0x1f * extract<7:0>(v8135))
  t586 = (0x20 * extract<7:0>(v8135))
  t587 = (0x21 * extract<7:0>(v8135))
  t588 = (0x22 * extract<7:0>(v8135))
  t589 = (0x23 * extract<7:0>(v8135))
  t590 = (0x24 * extract<7:0>(v8135))
  t591 = (0x25 * extract<7:0>(v8135))
  t592 = (0x26 * extract<7:0>(v8135))
  t593 = (0x27 * extract<7:0>(v8135))
  t594 = (0x28 * extract<7:0>(v8135))
  t595 = (0x29 * extract<7:0>(v8135))
  t596 = (0x2a * extract<7:0>(v8135))
  t597 = (0x2b * extract<7:0>(v8135))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425307d2: mov rax, qword ptr [r12]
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

    // 0x140561a04: imul r9, rbx
    r9 = v3065;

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

    // 0x140561a65: imul r10, rbx
    r10 = v3147;

    // 0x140561a69: imul rdi, rbx
    rdi = v3195;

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

    // 0x140561c3f: imul rdi, r14
    rdi = v3756;

    // 0x140561c67: mov r8, r12
    r8 = v2813;

    // 0x140561c8a: imul rdx, r14
    rdx = v3835;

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

    // 0x140561d8f: imul r15, r14
    r15 = v3673;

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

    // 0x140561e32: xor rax, r9
    rax = v4306;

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

    // 0x140561e65: xor rbx, r9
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

    // 0x140561eb6: xor r9, r8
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

    // 0x140561f2c: xor r11, r10
    r11 = v4640;

    // 0x140561f57: mov r8, qword ptr [rbp - 0x60]
    r8 = v3267;

    // 0x140561f5b: mov r14, r8
    r14 = v4717;

    // 0x140561f65: mov rdx, r14
    rdx = v4728;

    // 0x140561f6c: mov r11, r14
    r11 = v4728;

    // 0x140561f7a: xor r11, r14
    r11 = v4728;

    // 0x140561f8b: mov r15, r8
    r15 = v4717;

    // 0x140561f95: mov rdx, r15
    rdx = v4783;

    // 0x140561f9c: mov r9, r15
    r9 = v4783;

    // 0x140561fac: xor r9, r15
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

    // 0x140562007: xor r14, r11
    r14 = v4901;

    // 0x140562028: mov r14, rsi
    r14 = v4890;

    // 0x140562032: mov rdx, r14
    rdx = v4974;

    // 0x140562039: mov r15, r14
    r15 = v4974;

    // 0x14056204b: xor r15, r14
    r15 = v4974;

    // 0x140562080: mov r10, qword ptr [rbp - 0x88]
    r10 = v4401;

    // 0x140562087: xor r10, rax
    r10 = v5072;

    // 0x14056208e: mov rdx, r10
    rdx = v5083;

    // 0x140562095: mov rsi, r10
    rsi = v5083;

    // 0x1405620ae: xor rsi, r10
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

    // 0x14056239c: imul r8, rdx
    r8 = v6001;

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

    // 0x14056240a: and dil, r13b
    rdi = t130;

    // 0x14056240d: xor r15, rsi
    r15 = t131;

    // 0x140562410: imul r15, rdx
    r15 = t132;

    // 0x140562414: xor r15, r11
    r15 = t133;

    // 0x140562426: sete dl
    rdx = t134;

    // 0x140562429: mov r10, rdx
    r10 = v6160;

    // 0x140562436: xor r12, rdx
    r12 = t135;

    // 0x140562439: imul r12, rdx
    r12 = t136;

    // 0x14056243d: mov rsi, r12
    rsi = v6173;

    // 0x140562440: shr rsi, 0x3c
    rsi = t137;

    // 0x140562444: mov r14, r12
    r14 = v6173;

    // 0x140562449: shr r14, cl
    r14 = t138;

    // 0x14056244c: mov ecx, esi
    rcx = t139;

    // 0x14056244e: shr r14, cl
    r14 = t140;

    // 0x140562451: movzx ecx, dil
    rcx = t141;

    // 0x140562455: and r10d, ecx
    r10 = t142;

    // 0x140562458: xor r14, r12
    r14 = t143;

    // 0x14056245b: imul r14, rdx
    r14 = t144;

    // 0x14056245f: xor r14, r11
    r14 = t145;

    // 0x140562462: sub r14, qword ptr [rbp - 0xa8]
    r14 = t146;

    // 0x140562469: sub r14, qword ptr [rbp - 0xb0]
    r14 = t147;

    // 0x140562470: sub r14, r9
    r14 = v6245;

    // 0x140562473: sub r14, r8
    r14 = t148;

    // 0x140562480: add rcx, r14
    rcx = t149;

    // 0x140562483: add rax, qword ptr [rbp - 0xa0]
    rax = t150;

    // 0x14056248a: add rax, r8
    rax = t151;

    // 0x140562497: add rdx, rax
    rdx = t152;

    // 0x14056249a: imul rcx, r10
    rcx = t153;

    // 0x1405624a2: add rdx, rcx
    rdx = t154;

    // 0x1405624a9: mov rax, qword ptr [rbp - 0x58]
    rax = v2813;

    // 0x1405624b5: mov rax, qword ptr [rbp - 0x90]
    rax = v3675;

    // 0x1405624bf: add rax, qword ptr [rbp - 0x108]
    rax = v3422;

    // 0x1405624c6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3382;

    // 0x1405624ca: or rcx, qword ptr [rbp - 0x20]
    rcx = v6375;

    // 0x1405624d2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5485;

    // 0x1405624d6: or rdx, qword ptr [rbp - 0x10]
    rdx = v6395;

    // 0x1405624da: or rdx, rcx
    rdx = v6397;

    // 0x1405624dd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3441;

    // 0x1405624e1: imul rcx, rdx
    rcx = v6411;

    // 0x1405624e5: sub rax, rcx
    rax = t155;

    // 0x1405624e8: add rcx, qword ptr [rbp - 0x50]
    rcx = t156;

    // 0x1405624f6: add rsi, rcx
    rsi = t157;

    // 0x1405624f9: or r10, qword ptr [rbp - 0x80]
    r10 = t158;

    // 0x140562501: imul rax, r10
    rax = t159;

    // 0x140562505: add rsi, rax
    rsi = t160;

    // 0x14056250c: mov rax, qword ptr [rbp - 0x70]
    rax = v3321;

    // 0x140562510: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3254;

    // 0x140562517: sub rax, rcx
    rax = t161;

    // 0x14056251a: imul rax, r10
    rax = t162;

    // 0x14056251e: add rax, rcx
    rax = t163;

    // 0x14056252f: mov r8, qword ptr [rbp - 0x88]
    r8 = v4401;

    // 0x140562536: mov r10, r8
    r10 = v6521;

    // 0x140562539: xor r10, rdi
    r10 = v6519;

    // 0x140562540: mov rsi, r10
    rsi = v6532;

    // 0x140562547: mov rax, r10
    rax = v6532;

    // 0x140562557: xor rax, r10
    rax = v6532;

    // 0x140562568: mov rcx, r8
    rcx = v6521;

    // 0x14056256b: xor rcx, rdi
    rcx = v6578;

    // 0x140562572: mov rsi, rcx
    rsi = v6589;

    // 0x140562579: mov r10, rcx
    r10 = v6589;

    // 0x14056257c: mov r8, rcx
    r8 = v6589;

    // 0x140562589: xor r10, r8
    r10 = v6604;

    // 0x1405625aa: mov r8, qword ptr [rbp - 0x128]
    r8 = v3473;

    // 0x1405625c6: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3494;

    // 0x1405625d3: mov r9, qword ptr [rbp - 0x60]
    r9 = v3267;

    // 0x1405625e4: mov rdi, r10
    rdi = v6692;

    // 0x1405625ee: mov rax, rdi
    rax = v6705;

    // 0x1405625f5: mov r11, rdi
    r11 = v6705;

    // 0x140562614: mov r12, r10
    r12 = v6692;

    // 0x14056261e: mov rax, r12
    rax = v6758;

    // 0x140562625: mov rdi, r12
    rdi = v6758;

    // 0x14056264b: mov r15, r10
    r15 = v6692;

    // 0x140562655: mov rax, r15
    rax = v6824;

    // 0x14056265c: mov r12, r15
    r12 = v6824;

    // 0x14056268e: mov r15, r8
    r15 = v6655;

    // 0x140562699: add r15, rsi
    r15 = v6895;

    // 0x14056269c: sub rbx, rsi
    rbx = v6672;

    // 0x14056269f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2813;

    // 0x1405626b0: mov r9, r8
    r9 = v6925;

    // 0x1405626d5: mov rax, r10
    rax = v6977;

    // 0x1405626dc: mov r12, r10
    r12 = v6977;

    // 0x1405626e7: shr r12, cl
    r12 = v6994;

    // 0x14056272a: mov r8, qword ptr [rbp - 0x140]
    r8 = v3513;

    // 0x140562731: sub r8, rsi
    r8 = v7090;

    // 0x140562734: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7074;

    // 0x140562747: add r15, rbx
    r15 = v7104;

    // 0x14056274a: sub r8, rbx
    r8 = v7120;

    // 0x14056274d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6443;

    // 0x140562751: imul r8, r9
    r8 = t164;

    // 0x140562755: add r8, r15
    r8 = t165;

    // 0x140562758: mov r14, qword ptr [rbp - 0x90]
    r14 = v3675;

    // 0x14056275f: mov rcx, r14
    rcx = v7162;

    // 0x140562762: mov r11, qword ptr [rbp - 0x60]
    r11 = v3267;

    // 0x140562766: or rcx, r11
    rcx = v7166;

    // 0x140562769: lea rax, [r14 + r11]
    rax = v7166;

    // 0x14056276d: mov rsi, rax
    rsi = v7175;

    // 0x140562773: mov rcx, r14
    rcx = v7162;

    // 0x1405627a7: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3295;

    // 0x1405627ae: sub rax, rcx
    rax = t166;

    // 0x1405627b1: add rax, r14
    rax = v7276;

    // 0x1405627b4: mov r15, r9
    r15 = v7148;

    // 0x1405627b7: imul rax, r9
    rax = t167;

    // 0x1405627bb: add rax, rcx
    rax = t168;

    // 0x1405627be: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2796;

    // 0x1405627c2: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3045;

    // 0x1405627c9: sub rdi, rcx
    rdi = v7308;

    // 0x1405627cc: imul rdi, r9
    rdi = t169;

    // 0x1405627d0: add rdi, rcx
    rdi = v7318;

    // 0x1405627e1: mov r10, qword ptr [rbp - 0x148]
    r10 = v3308;

    // 0x1405627e8: imul rsi, r10
    rsi = t170;

    // 0x1405627ec: imul rdx, r10
    rdx = v7334;

    // 0x1405627fd: imul r10, rdx
    r10 = t171;

    // 0x140562801: add r10, rsi
    r10 = t172;

    // 0x140562804: imul rdx, rcx
    rdx = t173;

    // 0x140562808: add rdx, qword ptr [rbp - 0x150]
    rdx = t174;

    // 0x14056280f: imul rdx, r9
    rdx = t175;

    // 0x140562813: add rdx, r10
    rdx = t176;

    // 0x14056281b: mov r10b, byte ptr [rbp - 5]
    r10 = t177;

    // 0x14056282b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3334;

    // 0x140562832: mov r14, qword ptr [rbp - 0x40]
    r14 = v6041;

    // 0x140562836: sub r14, rsi
    r14 = t178;

    // 0x140562839: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5599;

    // 0x14056284a: mov r9, qword ptr [rbp - 0x100]
    r9 = v4695;

    // 0x140562864: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2792;

    // 0x14056286b: mov r9, qword ptr [rbp - 0x28]
    r9 = v6320;

    // 0x140562873: mov r11, qword ptr [rbp - 0x50]
    r11 = v6465;

    // 0x14056287c: mov r11, qword ptr [rbp - 0x70]
    r11 = v6500;

    // 0x1405628a2: setne al
    rax = t179;

    // 0x1405628a5: or al, r10b
    rax = t179;

    // 0x1405628c4: or rcx, r15
    rcx = v7292;

    // 0x1405628c7: imul rcx, r14
    rcx = t180;

    // 0x1405628cb: add rcx, rsi
    rcx = t181;

    // 0x1405628ec: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3241;

    // 0x1405628f3: add rax, rsi
    rax = v7653;

    // 0x140562910: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5485;

    // 0x140562914: imul rcx, rdi
    rcx = v7665;

    // 0x140562942: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4368;

    // 0x140562949: imul rax, rcx
    rax = t182;

    // 0x140562957: imul rdx, rcx
    rdx = t183;

    // 0x140562965: add rcx, rdx
    rcx = t184;

    // 0x140562968: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7745;

    // 0x14056296d: sub rdx, rcx
    rdx = t185;

    // 0x14056297a: add rsi, rdx
    rsi = t186;

    // 0x14056297d: imul rsi, rdi
    rsi = v7767;

    // 0x140562981: sub rdx, rsi
    rdx = t187;

    // 0x14056298e: add rdi, rdx
    rdi = t188;

    // 0x140562996: sub rdx, rdi
    rdx = v7779;

    // 0x1405629a3: add r8, rdx
    r8 = t189;

    // 0x1405629a6: imul r8, qword ptr [rbp - 0x80]
    r8 = v7811;

    // 0x1405629ab: sub rdx, r8
    rdx = t190;

    // 0x1405629b8: add r10, rdx
    r10 = t191;

    // 0x1405629bb: imul r10, qword ptr [rbp - 0x30]
    r10 = t192;

    // 0x1405629c0: add rax, qword ptr [rbp - 0x98]
    rax = t193;

    // 0x1405629c7: add rax, rcx
    rax = t194;

    // 0x1405629ca: add rax, rsi
    rax = t195;

    // 0x1405629cd: add rax, rdi
    rax = v7861;

    // 0x1405629d0: add rax, r8
    rax = t196;

    // 0x1405629d3: add rax, r10
    rax = t197;

    // 0x1405629e0: add rcx, rax
    rcx = t198;

    // 0x1405629e3: add rcx, r9
    rcx = t199;

    // 0x1405629ed: pop rbp
    rbp = v2057;

    // 0x1403a399c: mov rsp, r12
    rsp = v7471;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7499;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7154;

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
    r9 = v7298;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7322;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7381;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7620;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7943;

    // 0x14014ff7b: mov rax, rcx
    rax = v7937;

    // 0x14014ff88: mov r10, rsi
    r10 = v8071;

    // 0x14014ff8b: imul r10, r8
    r10 = t200;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8079;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t201;

    // 0x14014ff96: mov rcx, r10
    rcx = v8079;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t202;

    // 0x14014ff9d: shr rbx, cl
    rbx = t203;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7993;

    // 0x14014ffa3: xor rbx, r10
    rbx = t204;

    // 0x14014ffa6: imul rbx, r8
    rbx = t205;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t206;

    // 0x14014ffad: shl rax, 0x30
    rax = t207;

    // 0x14014ffb1: or rax, r9
    rax = t208;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t209;

    // 0x14014ffc9: neg rcx
    rcx = t210;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t211;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t212;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t213;

    // 0x14014fff8: imul rdx, rbx
    rdx = t214;

    // 0x140150003: sub r9, rdx
    r9 = t215;

    // 0x140150006: mov rdx, rax
    rdx = v8135;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x1404868f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425307e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425307f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140561929: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140561944: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x14056196c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x75a779504d510dea;

    // 0x140561972: mov r8d, edx
    *(bytes<0>*)<sym> = t300;

    // 0x1405619dd: cmp rdx, rdi
    *(bytes<0>*)<sym> = t301;

    // 0x1405619e0: adc r9d, r8d
    *(bytes<0>*)<sym> = t302;

    // 0x1405619e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405619f3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t303;
    *(uint8_t*)0x7fff001fecce = t304;
    *(uint8_t*)0x7fff001feccd = t305;
    *(uint8_t*)0x7fff001feccc = t306;
    *(uint8_t*)0x7fff001feccb = t307;
    *(uint8_t*)0x7fff001fecca = t308;
    *(uint8_t*)0x7fff001fecc9 = t309;
    *(uint64_t*)0x7fff001fecc8 = v3045;

    // 0x140561a1d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x140561a20: mov ecx, r11d
    *(bytes<0>*)<sym> = t311;

    // 0x140561a23: adc ecx, 0
    *(bytes<0>*)<sym> = t312;

    // 0x140561a47: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3164;

    // 0x140561a61: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2832;

    // 0x140561a79: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbf4082a223098c0c;

    // 0x140561a84: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xce;
    *(uint8_t*)0x7fff001fed96 = 0xaa;
    *(uint8_t*)0x7fff001fed95 = 0xbc;
    *(uint8_t*)0x7fff001fed94 = 0x35;
    *(uint8_t*)0x7fff001fed93 = 0x7c;
    *(uint8_t*)0x7fff001fed92 = 0x33;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v3241;

    // 0x140561a8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t313;
    *(uint8_t*)0x7fff001fed16 = t314;
    *(uint8_t*)0x7fff001fed15 = t315;
    *(uint8_t*)0x7fff001fed14 = t316;
    *(uint8_t*)0x7fff001fed13 = t317;
    *(uint8_t*)0x7fff001fed12 = t318;
    *(uint8_t*)0x7fff001fed11 = t319;
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x140561aa1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t320;
    *(uint8_t*)0x7fff001fee0e = t321;
    *(uint8_t*)0x7fff001fee0d = t322;
    *(uint8_t*)0x7fff001fee0c = t323;
    *(uint8_t*)0x7fff001fee0b = t324;
    *(uint8_t*)0x7fff001fee0a = t325;
    *(uint8_t*)0x7fff001fee09 = t326;
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x140561aac: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3282;

    // 0x140561ab7: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t327;
    *(uint8_t*)0x7fff001fecde = t328;
    *(uint8_t*)0x7fff001fecdd = t329;
    *(uint8_t*)0x7fff001fecdc = t330;
    *(uint8_t*)0x7fff001fecdb = t331;
    *(uint8_t*)0x7fff001fecda = t332;
    *(uint8_t*)0x7fff001fecd9 = t333;
    *(uint64_t*)0x7fff001fecd8 = v3295;

    // 0x140561ac5: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t334;
    *(uint8_t*)0x7fff001fecee = t335;
    *(uint8_t*)0x7fff001feced = t336;
    *(uint8_t*)0x7fff001fecec = t337;
    *(uint8_t*)0x7fff001feceb = t338;
    *(uint8_t*)0x7fff001fecea = t339;
    *(uint8_t*)0x7fff001fece9 = t340;
    *(uint64_t*)0x7fff001fece8 = v3308;

    // 0x140561ad3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v3321;

    // 0x140561ade: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t348;
    *(uint8_t*)0x7fff001fecd6 = t349;
    *(uint8_t*)0x7fff001fecd5 = t350;
    *(uint8_t*)0x7fff001fecd4 = t351;
    *(uint8_t*)0x7fff001fecd3 = t352;
    *(uint8_t*)0x7fff001fecd2 = t353;
    *(uint8_t*)0x7fff001fecd1 = t354;
    *(uint64_t*)0x7fff001fecd0 = v3334;

    // 0x140561b02: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t355;
    *(uint8_t*)0x7fff001fece6 = t356;
    *(uint8_t*)0x7fff001fece5 = t357;
    *(uint8_t*)0x7fff001fece4 = t358;
    *(uint8_t*)0x7fff001fece3 = t359;
    *(uint8_t*)0x7fff001fece2 = t360;
    *(uint8_t*)0x7fff001fece1 = t361;
    *(uint64_t*)0x7fff001fece0 = v3359;

    // 0x140561b11: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3382;

    // 0x140561b22: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3402;

    // 0x140561b33: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x6b;
    *(uint8_t*)0x7fff001fed2e = 0x79;
    *(uint8_t*)0x7fff001fed2d = 0x39;
    *(uint8_t*)0x7fff001fed2c = 0xf;
    *(uint8_t*)0x7fff001fed2b = 0x87;
    *(uint8_t*)0x7fff001fed2a = 0xea;
    *(uint8_t*)0x7fff001fed29 = 0x57;
    *(uint64_t*)0x7fff001fed28 = v3422;

    // 0x140561b3d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v3441;

    // 0x140561b44: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3267;

    // 0x140561b4c: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3473;

    // 0x140561b64: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xb8;
    *(uint8_t*)0x7fff001fed06 = 0x14;
    *(uint8_t*)0x7fff001fed05 = 0x58;
    *(uint8_t*)0x7fff001fed04 = 0xb;
    *(uint8_t*)0x7fff001fed03 = 0xcc;
    *(uint8_t*)0x7fff001fed02 = 0xaf;
    *(uint8_t*)0x7fff001fed01 = 0x3c;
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
    *(bytes<0>*)<sym> = t369;

    // 0x140561b7d: adc r11d, 0
    *(bytes<0>*)<sym> = t370;

    // 0x140561b92: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xbf4082a223098c0b;

    // 0x140561b95: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140561ba2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v3558;

    // 0x140561ba6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x140561bae: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t378;
    *(uint8_t*)0x7fff001fed56 = t379;
    *(uint8_t*)0x7fff001fed55 = t380;
    *(uint8_t*)0x7fff001fed54 = t381;
    *(uint8_t*)0x7fff001fed53 = t382;
    *(uint8_t*)0x7fff001fed52 = t383;
    *(uint8_t*)0x7fff001fed51 = t384;
    *(uint64_t*)0x7fff001fed50 = v3613;

    // 0x140561be6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3675;

    // 0x140561c46: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb3;
    *(uint8_t*)0x7fff001fed5e = 0x8e;
    *(uint8_t*)0x7fff001fed5d = 0xf0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x93;
    *(uint8_t*)0x7fff001fed5a = 0x74;
    *(uint8_t*)0x7fff001fed59 = 0x83;
    *(uint64_t*)0x7fff001fed58 = v3786;

    // 0x140561c91: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3865;

    // 0x140561cc6: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x140561cf5: mov ecx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x140561d34: mov ecx, edx
    *(bytes<0>*)<sym> = t387;

    // 0x140561d73: mov ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x140561d93: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t389;
    *(uint8_t*)0x7fff001fed7e = t390;
    *(uint8_t*)0x7fff001fed7d = t391;
    *(uint8_t*)0x7fff001fed7c = t392;
    *(uint8_t*)0x7fff001fed7b = t393;
    *(uint8_t*)0x7fff001fed7a = t394;
    *(uint8_t*)0x7fff001fed79 = t395;
    *(uint64_t*)0x7fff001fed78 = v4176;

    // 0x140561dc5: mov ecx, edx
    *(bytes<0>*)<sym> = t396;

    // 0x140561de0: cmp r11, rax
    *(bytes<0>*)<sym> = t397;

    // 0x140561e0b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0xe9;
    *(uint8_t*)0x7fff001fedde = 0x72;
    *(uint8_t*)0x7fff001feddd = 0x93;
    *(uint8_t*)0x7fff001feddc = 0x80;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0xb4;
    *(uint8_t*)0x7fff001fedd9 = 0x99;
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x140561e28: and r10d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x140561e2b: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t399;
    *(uint8_t*)0x7fff001fecfe = t400;
    *(uint8_t*)0x7fff001fecfd = t401;
    *(uint8_t*)0x7fff001fecfc = t402;
    *(uint8_t*)0x7fff001fecfb = t403;
    *(uint8_t*)0x7fff001fecfa = t404;
    *(uint8_t*)0x7fff001fecf9 = t405;
    *(uint64_t*)0x7fff001fecf8 = v4368;

    // 0x140561e7f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x97;
    *(uint8_t*)0x7fff001fed26 = 0xe6;
    *(uint8_t*)0x7fff001fed25 = 0x77;
    *(uint8_t*)0x7fff001fed24 = 0x4f;
    *(uint8_t*)0x7fff001fed23 = 0x35;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0x1d;
    *(uint64_t*)0x7fff001fed20 = v4463;

    // 0x140561e90: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4401;

    // 0x140561ecd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x49;
    *(uint8_t*)0x7fff001fed1e = 0xa8;
    *(uint8_t*)0x7fff001fed1d = 0xdc;
    *(uint8_t*)0x7fff001fed1c = 0x12;
    *(uint8_t*)0x7fff001fed1b = 0xb1;
    *(uint8_t*)0x7fff001fed1a = 0xa5;
    *(uint8_t*)0x7fff001fed19 = 0xe8;
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x140561ed8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v4576;

    // 0x140561ee1: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x3a;

    // 0x140561f43: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xf6;
    *(uint8_t*)0x7fff001fed36 = 0x3e;
    *(uint8_t*)0x7fff001fed35 = 0xe9;
    *(uint8_t*)0x7fff001fed34 = 0x5d;
    *(uint8_t*)0x7fff001fed33 = 0x98;
    *(uint8_t*)0x7fff001fed32 = 0xbd;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v4695;

    // 0x140561fbc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x140561fd5: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x14056203c: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x3c;

    // 0x140562065: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xe5;
    *(uint8_t*)0x7fff001fed3e = 0xf7;
    *(uint8_t*)0x7fff001fed3d = 0xfe;
    *(uint8_t*)0x7fff001fed3c = 0xa7;
    *(uint8_t*)0x7fff001fed3b = 0x9d;
    *(uint8_t*)0x7fff001fed3a = 0x3b;
    *(uint8_t*)0x7fff001fed39 = 0xf7;
    *(uint64_t*)0x7fff001fed38 = v5038;

    // 0x1405620aa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5118;

    // 0x1405620b8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xab;
    *(uint8_t*)0x7fff001fed46 = 0xab;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0xf3;
    *(uint8_t*)0x7fff001fed43 = 0xcc;
    *(uint8_t*)0x7fff001fed42 = 0x50;
    *(uint8_t*)0x7fff001fed41 = 0x31;
    *(uint64_t*)0x7fff001fed40 = v5147;

    // 0x1405620c9: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1405620f2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac830e4a88934139;

    // 0x1405620f5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140562103: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac830e4a8893413a;

    // 0x1405621e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5485;

    // 0x1405621f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xec;
    *(uint8_t*)0x7fff001fed6e = 0x6f;
    *(uint8_t*)0x7fff001fed6d = 0xeb;
    *(uint8_t*)0x7fff001fed6c = 0x32;
    *(uint8_t*)0x7fff001fed6b = 0xdd;
    *(uint8_t*)0x7fff001fed6a = 0xfc;
    *(uint8_t*)0x7fff001fed69 = 0x4a;
    *(uint64_t*)0x7fff001fed68 = v5504;

    // 0x14056221f: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x8;

    // 0x140562244: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x8;
    *(uint8_t*)0x7fff001fed76 = 0xa;
    *(uint8_t*)0x7fff001fed75 = 0x16;
    *(uint8_t*)0x7fff001fed74 = 0x84;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0xc2;
    *(uint8_t*)0x7fff001fed71 = 0xca;
    *(uint64_t*)0x7fff001fed70 = v5599;

    // 0x140562258: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5623;

    // 0x140562295: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v5483;

    // 0x1405622a2: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t420;
    *(uint8_t*)0x7fff001fed86 = t421;
    *(uint8_t*)0x7fff001fed85 = t422;
    *(uint8_t*)0x7fff001fed84 = t423;
    *(uint8_t*)0x7fff001fed83 = t424;
    *(uint8_t*)0x7fff001fed82 = t425;
    *(uint8_t*)0x7fff001fed81 = t426;
    *(uint64_t*)0x7fff001fed80 = v5502;

    // 0x1405622d9: mov ecx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x14056230e: mov ecx, r14d
    *(bytes<0>*)<sym> = t428;

    // 0x140562348: mov ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x140562398: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6009;

    // 0x1405623bd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6041;

    // 0x1405623e8: mov ecx, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x140562406: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6105;

    // 0x140562423: cmp r15, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14056244c: mov ecx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x140562451: movzx ecx, dil
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x140562455: and r10d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x14056249e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v6212;

    // 0x1405624a5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t443;
    *(uint8_t*)0x7fff001fee0e = t444;
    *(uint8_t*)0x7fff001fee0d = t445;
    *(uint8_t*)0x7fff001fee0c = t446;
    *(uint8_t*)0x7fff001fee0b = t447;
    *(uint8_t*)0x7fff001fee0a = t448;
    *(uint8_t*)0x7fff001fee09 = t449;
    *(uint64_t*)0x7fff001fee08 = v6320;

    // 0x1405624ce: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6377;

    // 0x1405624fd: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v6443;

    // 0x140562508: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v6465;

    // 0x140562521: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t464;
    *(uint8_t*)0x7fff001fedc6 = t465;
    *(uint8_t*)0x7fff001fedc5 = t466;
    *(uint8_t*)0x7fff001fedc4 = t467;
    *(uint8_t*)0x7fff001fedc3 = t468;
    *(uint8_t*)0x7fff001fedc2 = t469;
    *(uint8_t*)0x7fff001fedc1 = t470;
    *(uint64_t*)0x7fff001fedc0 = v6500;

    // 0x140562700: cmp r12, rax
    *(bytes<0>*)<sym> = 0xef1e118dd4253773;

    // 0x140562794: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7198;

    // 0x14056279d: cmp rsi, rax
    *(bytes<0>*)<sym> = v7198;

    // 0x14056286f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v7473;

    // 0x140562877: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v7486;

    // 0x140562880: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v7499;

    // 0x140562885: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t492;
    *(uint8_t*)0x7fff001fee8e = t493;
    *(uint8_t*)0x7fff001fee8d = t494;
    *(uint8_t*)0x7fff001fee8c = t495;
    *(uint8_t*)0x7fff001fee8b = t496;
    *(uint8_t*)0x7fff001fee8a = t497;
    *(uint8_t*)0x7fff001fee89 = t498;
    *(uint64_t*)0x7fff001fee88 = v7154;

    // 0x14056288a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v7298;

    // 0x140562892: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t506;
    *(uint8_t*)0x7fff001fef36 = t507;
    *(uint8_t*)0x7fff001fef35 = t508;
    *(uint8_t*)0x7fff001fef34 = t509;
    *(uint8_t*)0x7fff001fef33 = t510;
    *(uint8_t*)0x7fff001fef32 = t511;
    *(uint8_t*)0x7fff001fef31 = t512;
    *(uint64_t*)0x7fff001fef30 = v7322;

    // 0x14056289a: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t513;
    *(uint8_t*)0x7fff001fef3e = t514;
    *(uint8_t*)0x7fff001fef3d = t515;
    *(uint8_t*)0x7fff001fef3c = t516;
    *(uint8_t*)0x7fff001fef3b = t517;
    *(uint8_t*)0x7fff001fef3a = t518;
    *(uint8_t*)0x7fff001fef39 = t519;
    *(uint64_t*)0x7fff001fef38 = v7381;

    // 0x1405628aa: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v5038;

    // 0x1405628ce: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v7620;

    // 0x14056291b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7689;

    // 0x140562930: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7710;

    // 0x1403a399f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1403a39a4;

    // 0x1403a39ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1403a39b0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t527;
    *(uint8_t*)0x7fff001feff6 = t528;
    *(uint8_t*)0x7fff001feff5 = t529;
    *(uint8_t*)0x7fff001feff4 = t530;
    *(uint8_t*)0x7fff001feff3 = t531;
    *(uint8_t*)0x7fff001feff2 = t532;
    *(uint8_t*)0x7fff001feff1 = t533;
    *(uint64_t*)0x7fff001feff0 = v7949;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t534;
    *(uint8_t*)0x7fff001fefee = t535;
    *(uint8_t*)0x7fff001fefed = t536;
    *(uint8_t*)0x7fff001fefec = t537;
    *(uint8_t*)0x7fff001fefeb = t538;
    *(uint8_t*)0x7fff001fefea = t539;
    *(uint8_t*)0x7fff001fefe9 = t540;
    *(uint64_t*)0x7fff001fefe8 = v7957;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t541;
    *(uint8_t*)0x7fff001fefe6 = t542;
    *(uint8_t*)0x7fff001fefe5 = t543;
    *(uint8_t*)0x7fff001fefe4 = t544;
    *(uint8_t*)0x7fff001fefe3 = t545;
    *(uint8_t*)0x7fff001fefe2 = t546;
    *(uint8_t*)0x7fff001fefe1 = t547;
    *(uint64_t*)0x7fff001fefe0 = v7989;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t548;
    *(uint8_t*)0x7fff001fefde = t549;
    *(uint8_t*)0x7fff001fefdd = t550;
    *(uint8_t*)0x7fff001fefdc = t551;
    *(uint8_t*)0x7fff001fefdb = t552;
    *(uint8_t*)0x7fff001fefda = t553;
    *(uint8_t*)0x7fff001fefd9 = t554;
    *(uint64_t*)0x7fff001fefd8 = v7987;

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
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;
```
