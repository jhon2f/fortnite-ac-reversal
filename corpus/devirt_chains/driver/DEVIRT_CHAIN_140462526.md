# Devirtualized pseudocode — chain driver_140462526

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462526` |
| seed | `0xb85e3e152748d508` |
| insns_emulated | `3659` |
| expected_insns | `993` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d256a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 930 |
| raw mem_writes | 6345 |
| stmts after lifting | 2151 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 661 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d256a4
```

## CSE common sub-expressions

```
    t1 = (v2976 ^ v3101)
    t2 = (v3105 * v3101)
    t3 = (v3116 >> 0x3c)
    t4 = (v3125 >> 0x20)
    t5 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
    t6 = (v3134 ^ v3112)
    t7 = (v3150 ^ v3148)
    t8 = (v3152 * v3148)
    t9 = (v3163 >> 0x3c)
   t10 = (v3172 >> 0x20)
   t11 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
   t12 = (v3141 * v3101)
   t13 = (v3181 ^ v3159)
   t14 = (v3192 * v3148)
   t15 = (v3199 ^ v3188)
   t16 = (v3214 ^ v3212)
   t17 = (v3229 * v3212)
   t18 = (v3240 >> 0x3c)
   t19 = (v3249 >> 0x20)
   t20 = (v3251 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t21 = (v3265 ^ v3203)
   t22 = (v3258 ^ v3236)
   t23 = (v3274 * v3212)
   t24 = (v3281 ^ v3210)
   t25 = (v3303 ^ v3285)
   t26 = (v3305 | v3267)
   t27 = concat(0x0, ((v3379 == 1) ? 0x1 : 0x0))
   t28 = (v3216 ^ v3383)
   t29 = (v3385 * v3383)
   t30 = (v3396 >> 0x3c)
   t31 = (v3405 >> 0x20)
   t32 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t33 = (v3414 ^ v3392)
   t34 = (v3421 * v3383)
   t35 = (v3428 ^ v3210)
   t36 = concat(0x0, ((v3447 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3453)
   t38 = (v3735 * v3733)
   t39 = (v3737 + v2390)
   t40 = (v5320 ^ v5318)
   t41 = (v5322 * v5318)
   t42 = (v5333 >> 0x3c)
   t43 = (v5342 >> 0x20)
   t44 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t45 = (v5351 ^ v5329)
   t46 = (v5385 ^ v5383)
   t47 = (v5387 * v5383)
   t48 = (v5398 >> 0x3c)
   t49 = (v5407 >> 0x20)
   t50 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t51 = (v5377 * v5318)
   t52 = (v5423 ^ v3210)
   t53 = (v5416 ^ v5394)
   t54 = (v5447 * v5383)
   t55 = (v5460 ^ v5458)
   t56 = (v5462 * v5458)
   t57 = (v5473 >> 0x3c)
   t58 = (v5482 >> 0x20)
   t59 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t60 = (v5491 ^ v5469)
   t61 = (v5498 * v5458)
   t62 = (v5505 ^ v5454)
   t63 = (v5518 ^ v5516)
   t64 = (v5520 * v5516)
   t65 = (v5531 >> 0x3c)
   t66 = (v5540 >> 0x20)
   t67 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t68 = (v5556 ^ v5509)
   t69 = (v5549 ^ v5527)
   t70 = (v5565 * v5516)
   t71 = (v5572 ^ v5454)
   t72 = (v5583 ^ v5576)
   t73 = (v5592 + v5434)
   t74 = (v5594 * v3454)
   t75 = (v5630 - v5602)
   t76 = (v5585 | v5558)
   t77 = concat(0x301, ((v5649 == 1) ? 0x1 : 0x0))
   t78 = (v5655 ^ v5653)
   t79 = (v5657 * v5653)
   t80 = (v5668 >> 0x3c)
   t81 = (v5677 >> 0x20)
   t82 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t83 = (v5686 ^ v5664)
   t84 = (v5777 * v5653)
   t85 = concat(0x0, (0x1 & ((v5649 == 1) ? 0x1 : 0x0)))
   t86 = (v5784 ^ v5454)
   t87 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5819)
   t89 = zext<?>(v5822)
   t90 = (v5845 ^ v5843)
   t91 = (v5847 * v5843)
   t92 = (v5858 >> 0x3c)
   t93 = (v5867 >> 0x20)
   t94 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
   t95 = (v5876 ^ v5854)
   t96 = (v5883 * v5843)
   t97 = (v5890 ^ v5454)
   t98 = (v5640 + v5602)
   t99 = (v5920 - v5912)
  t100 = (v5930 + v5922)
  t101 = (v5932 * v5830)
  t102 = (v5946 ^ v5944)
  t103 = (v5948 * v5944)
  t104 = (v5959 >> 0x3c)
  t105 = (v5968 >> 0x20)
  t106 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t107 = (v5940 + v5912)
  t108 = (v5977 ^ v5955)
  t109 = (v5992 * v5944)
  t110 = (v6005 ^ v6003)
  t111 = (v6007 * v6003)
  t112 = (v6018 >> 0x3c)
  t113 = (v6027 >> 0x20)
  t114 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
  t115 = (v6036 ^ v6014)
  t116 = (v6043 * v6003)
  t117 = (v5999 ^ v6050)
  t118 = (v6061 ^ v6054)
  t119 = (v6072 ^ v6070)
  t120 = (v6074 * v6070)
  t121 = (v6085 >> 0x3c)
  t122 = (v6094 >> 0x20)
  t123 = (v6096 >> (zext<64>(extract<7:0>(v6087)) & 0x3f))
  t124 = (v6103 ^ v6081)
  t125 = (v6110 * v6070)
  t126 = (v6117 ^ v6050)
  t127 = (v6128 ^ v6121)
  t128 = (v6148 - v5984)
  t129 = (v6130 | v6063)
  t130 = concat(0xb9b04f0225840e, ((v6180 == 1) ? 0x1 : 0x0))
  t131 = (v6203 ^ v6201)
  t132 = (v6216 * v6201)
  t133 = (v6227 >> 0x3c)
  t134 = (v6236 >> 0x20)
  t135 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
  t136 = concat(0xb9b04f0225840e, (((v6180 == 1) ? 0x1 : 0x0) & 0x1))
  t137 = (v6245 ^ v6223)
  t138 = (v6274 * v6201)
  t139 = (v6281 ^ v6050)
  t140 = concat(0x0, ((v6300 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6307)
  t142 = zext<?>(v6310)
  t143 = (v5381 ^ v6320)
  t144 = (v6322 * v6320)
  t145 = (v6333 >> 0x3c)
  t146 = (v6342 >> 0x20)
  t147 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
  t148 = (v6351 ^ v6329)
  t149 = (v6358 * v6320)
  t150 = (v6365 ^ v6050)
  t151 = (v6369 - v5984)
  t152 = (v6376 - v6171)
  t153 = (v6434 + v6384)
  t154 = (v6436 * v6318)
  t155 = (v6171 + v6589)
  t156 = (v6619 + v5984)
  t157 = (v6629 - v6621)
  t158 = (v6809 - v5984)
  t159 = (v6816 - v6171)
  t160 = (v6824 - v6589)
  t161 = (v6848 + v6840)
  t162 = (v6621 + v5695)
  t163 = (v6874 + v6866)
  t164 = (v6907 - v5427)
  t165 = (v6934 * v6936)
  t166 = (v6942 + v6938)
  t167 = (v6917 | v6936)
  t168 = (v6938 - v6952)
  t169 = (v6971 + v6963)
  t170 = (v6973 * v6981)
  t171 = (v6963 - v6983)
  t172 = (v7006 + v6998)
  t173 = (v6998 - v7018)
  t174 = (v7041 + v7033)
  t175 = (v7043 * v6593)
  t176 = (v7051 | v7016)
  t177 = (v7077 - v7075)
  t178 = (v7087 - v7075)
  t179 = (v7097 - v7075)
  t180 = (v7079 + v7107)
  t181 = (v7089 + v7107)
  t182 = (v7099 + v7107)
  t183 = (v6956 | v6981)
  t184 = (v7196 * v7170)
  t185 = (v7202 * v7109)
  t186 = (v7210 - v7204)
  t187 = (v7212 * v7068)
  t188 = (v7224 * v7136)
  t189 = (v7230 - v7226)
  t190 = (v7234 * v7068)
  t191 = (v7248 * v7189)
  t192 = -(v7267)
  t193 = (v7273 * v7068)
  t194 = (v7189 * v7149)
  t195 = (v7232 - v7285)
  t196 = (v7289 * v7068)
  t197 = (v7325 - v7198)
  t198 = (v7333 * v7314)
  t199 = (v7347 - v7198)
  t200 = (v7345 + v7341)
  t201 = (v7349 - v7341)
  t202 = (v7281 + v7267)
  t203 = (v7033 - v7053)
  t204 = (v7429 + v7421)
  t205 = (v7451 + v7443)
  t206 = (v7474 - v7461)
  t207 = (v7490 - v7461)
  t208 = (v7527 - v7204)
  t209 = (v7529 - v7220)
  t210 = (v7204 + v7545)
  t211 = (v7547 + v7220)
  t212 = (v7588 - v7226)
  t213 = (v7590 - v7242)
  t214 = (v7226 + v7545)
  t215 = (v7606 + v7242)
  t216 = (v7645 + v7413)
  t217 = (v7682 - v7285)
  t218 = (v7684 - v7692)
  t219 = (v7285 + v7545)
  t220 = (v7706 + v7692)
  t221 = (v7745 - v7743)
  t222 = (v7747 - v7755)
  t223 = (v7767 + v7765)
  t224 = (v7769 * v5823)
  t225 = (v7743 + v5695)
  t226 = (v7781 + v7755)
  t227 = (v7799 + v7797)
  t228 = (v7801 + v7777)
  t229 = (v6952 + v3741)
  t230 = (v7828 + v6983)
  t231 = (v7836 + v7018)
  t232 = (v7844 + v7053)
  t233 = (v7876 + v7868)
  t234 = (v7878 + v6888)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v3103)
  t320 = extract<55:48>(v3103)
  t321 = extract<47:40>(v3103)
  t322 = extract<39:32>(v3103)
  t323 = extract<31:24>(v3103)
  t324 = extract<23:16>(v3103)
  t325 = extract<15:8>(v3103)
  t326 = extract<63:56>(v3210)
  t327 = extract<55:48>(v3210)
  t328 = extract<47:40>(v3210)
  t329 = extract<39:32>(v3210)
  t330 = extract<31:24>(v3210)
  t331 = extract<23:16>(v3210)
  t332 = extract<15:8>(v3210)
  t333 = (v3432 - v3439)
  t334 = (extract<31:0>(v3451) & extract<31:0>(v3381))
  t335 = extract<63:56>(v3454)
  t336 = extract<55:48>(v3454)
  t337 = extract<47:40>(v3454)
  t338 = extract<39:32>(v3454)
  t339 = extract<31:24>(v3453)
  t340 = extract<23:16>(v3453)
  t341 = extract<15:8>(v3453)
  t342 = extract<63:56>(v3741)
  t343 = extract<55:48>(v3741)
  t344 = extract<47:40>(v3741)
  t345 = extract<39:32>(v3741)
  t346 = extract<31:24>(v3741)
  t347 = extract<23:16>(v3741)
  t348 = extract<15:8>(v3741)
  t349 = extract<63:56>(v5427)
  t350 = extract<55:48>(v5427)
  t351 = extract<47:40>(v5427)
  t352 = extract<39:32>(v5427)
  t353 = extract<31:24>(v5427)
  t354 = extract<23:16>(v5427)
  t355 = extract<15:8>(v5427)
  t356 = extract<63:56>(v5708)
  t357 = extract<55:48>(v5708)
  t358 = extract<47:40>(v5708)
  t359 = extract<39:32>(v5708)
  t360 = extract<31:24>(v5708)
  t361 = extract<23:16>(v5708)
  t362 = extract<15:8>(v5708)
  t363 = extract<63:56>(v5721)
  t364 = extract<55:48>(v5721)
  t365 = extract<47:40>(v5721)
  t366 = extract<39:32>(v5721)
  t367 = extract<31:24>(v5721)
  t368 = extract<23:16>(v5721)
  t369 = extract<15:8>(v5721)
  t370 = extract<63:56>(v5734)
  t371 = extract<55:48>(v5734)
  t372 = extract<47:40>(v5734)
  t373 = extract<39:32>(v5734)
  t374 = extract<31:24>(v5734)
  t375 = extract<23:16>(v5734)
  t376 = extract<15:8>(v5734)
  t377 = extract<63:56>(v5747)
  t378 = extract<55:48>(v5747)
  t379 = extract<47:40>(v5747)
  t380 = extract<39:32>(v5747)
  t381 = extract<31:24>(v5747)
  t382 = extract<23:16>(v5747)
  t383 = extract<15:8>(v5747)
  t384 = (v5797 - v5804)
  t385 = (0x1 & ((v5649 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v5818)
  t387 = (extract<31:0>(v5816) & v5819)
  t388 = extract<63:56>(v5823)
  t389 = extract<55:48>(v5823)
  t390 = extract<47:40>(v5823)
  t391 = extract<39:32>(v5823)
  t392 = extract<31:24>(v5822)
  t393 = extract<23:16>(v5822)
  t394 = extract<15:8>(v5822)
  t395 = extract<63:56>(v5894)
  t396 = extract<55:48>(v5894)
  t397 = extract<47:40>(v5894)
  t398 = extract<39:32>(v5894)
  t399 = extract<31:24>(v5894)
  t400 = extract<23:16>(v5894)
  t401 = extract<15:8>(v5894)
  t402 = extract<63:56>(v5381)
  t403 = extract<55:48>(v5381)
  t404 = extract<47:40>(v5381)
  t405 = extract<39:32>(v5381)
  t406 = extract<31:24>(v5381)
  t407 = extract<23:16>(v5381)
  t408 = extract<15:8>(v5381)
  t409 = (v6285 - v6292)
  t410 = (((v6180 == 1) ? 0x1 : 0x0) & 0x1)
  t411 = zext<?>(v6306)
  t412 = (extract<31:0>(v6304) & v6307)
  t413 = extract<63:56>(v6888)
  t414 = extract<55:48>(v6888)
  t415 = extract<47:40>(v6888)
  t416 = extract<39:32>(v6888)
  t417 = extract<31:24>(v6888)
  t418 = extract<23:16>(v6888)
  t419 = extract<15:8>(v6888)
  t420 = extract<63:56>(v6919)
  t421 = extract<55:48>(v6919)
  t422 = extract<47:40>(v6919)
  t423 = extract<39:32>(v6919)
  t424 = extract<31:24>(v6919)
  t425 = extract<23:16>(v6919)
  t426 = extract<15:8>(v6919)
  t427 = extract<63:56>(v6983)
  t428 = extract<55:48>(v6983)
  t429 = extract<47:40>(v6983)
  t430 = extract<39:32>(v6983)
  t431 = extract<31:24>(v6983)
  t432 = extract<23:16>(v6983)
  t433 = extract<15:8>(v6983)
  t434 = extract<63:56>(v7018)
  t435 = extract<55:48>(v7018)
  t436 = extract<47:40>(v7018)
  t437 = extract<39:32>(v7018)
  t438 = extract<31:24>(v7018)
  t439 = extract<23:16>(v7018)
  t440 = extract<15:8>(v7018)
  t441 = extract<63:56>(v7053)
  t442 = extract<55:48>(v7053)
  t443 = extract<47:40>(v7053)
  t444 = extract<39:32>(v7053)
  t445 = extract<31:24>(v7053)
  t446 = extract<23:16>(v7053)
  t447 = extract<15:8>(v7053)
  t448 = extract<63:56>(v7109)
  t449 = extract<55:48>(v7109)
  t450 = extract<47:40>(v7109)
  t451 = extract<39:32>(v7109)
  t452 = extract<31:24>(v7109)
  t453 = extract<23:16>(v7109)
  t454 = extract<15:8>(v7109)
  t455 = extract<63:56>(v7128)
  t456 = extract<55:48>(v7128)
  t457 = extract<47:40>(v7128)
  t458 = extract<39:32>(v7128)
  t459 = extract<31:24>(v7128)
  t460 = extract<23:16>(v7128)
  t461 = extract<15:8>(v7128)
  t462 = extract<63:56>(v7149)
  t463 = extract<55:48>(v7149)
  t464 = extract<47:40>(v7149)
  t465 = extract<39:32>(v7149)
  t466 = extract<31:24>(v7149)
  t467 = extract<23:16>(v7149)
  t468 = extract<15:8>(v7149)
  t469 = extract<63:56>(v7170)
  t470 = extract<55:48>(v7170)
  t471 = extract<47:40>(v7170)
  t472 = extract<39:32>(v7170)
  t473 = extract<31:24>(v7170)
  t474 = extract<23:16>(v7170)
  t475 = extract<15:8>(v7170)
  t476 = extract<63:56>(v7297)
  t477 = extract<55:48>(v7297)
  t478 = extract<47:40>(v7297)
  t479 = extract<39:32>(v7297)
  t480 = extract<31:24>(v7297)
  t481 = extract<23:16>(v7297)
  t482 = extract<15:8>(v7297)
  t483 = extract<63:56>(v7389)
  t484 = extract<55:48>(v7389)
  t485 = extract<47:40>(v7389)
  t486 = extract<39:32>(v7389)
  t487 = extract<31:24>(v7389)
  t488 = extract<23:16>(v7389)
  t489 = extract<15:8>(v7389)
  t490 = extract<63:56>(v7385)
  t491 = extract<55:48>(v7385)
  t492 = extract<47:40>(v7385)
  t493 = extract<39:32>(v7385)
  t494 = extract<31:24>(v7385)
  t495 = extract<23:16>(v7385)
  t496 = extract<15:8>(v7385)
  t497 = extract<63:56>(v7413)
  t498 = extract<55:48>(v7413)
  t499 = extract<47:40>(v7413)
  t500 = extract<39:32>(v7413)
  t501 = extract<31:24>(v7413)
  t502 = extract<23:16>(v7413)
  t503 = extract<15:8>(v7413)
  t504 = extract<63:56>(v7567)
  t505 = extract<55:48>(v7567)
  t506 = extract<47:40>(v7567)
  t507 = extract<39:32>(v7567)
  t508 = extract<31:24>(v7567)
  t509 = extract<23:16>(v7567)
  t510 = extract<15:8>(v7567)
  t511 = extract<63:56>(v7626)
  t512 = extract<55:48>(v7626)
  t513 = extract<47:40>(v7626)
  t514 = extract<39:32>(v7626)
  t515 = extract<31:24>(v7626)
  t516 = extract<23:16>(v7626)
  t517 = extract<15:8>(v7626)
  t518 = extract<63:56>(v7663)
  t519 = extract<55:48>(v7663)
  t520 = extract<47:40>(v7663)
  t521 = extract<39:32>(v7663)
  t522 = extract<31:24>(v7663)
  t523 = extract<23:16>(v7663)
  t524 = extract<15:8>(v7663)
  t525 = extract<63:56>(v7722)
  t526 = extract<55:48>(v7722)
  t527 = extract<47:40>(v7722)
  t528 = extract<39:32>(v7722)
  t529 = extract<31:24>(v7722)
  t530 = extract<23:16>(v7722)
  t531 = extract<15:8>(v7722)
  t532 = extract<63:56>(v7809)
  t533 = extract<55:48>(v7809)
  t534 = extract<47:40>(v7809)
  t535 = extract<39:32>(v7809)
  t536 = extract<31:24>(v7809)
  t537 = extract<23:16>(v7809)
  t538 = extract<15:8>(v7809)
  t539 = extract<7:0>(v7952)
  t540 = (0x2 * extract<7:0>(v7952))
  t541 = (0x3 * extract<7:0>(v7952))
  t542 = (0x4 * extract<7:0>(v7952))
  t543 = (0x5 * extract<7:0>(v7952))
  t544 = (0x6 * extract<7:0>(v7952))
  t545 = (0x7 * extract<7:0>(v7952))
  t546 = (0x8 * extract<7:0>(v7952))
  t547 = (0x9 * extract<7:0>(v7952))
  t548 = (0xa * extract<7:0>(v7952))
  t549 = (0xb * extract<7:0>(v7952))
  t550 = (0xc * extract<7:0>(v7952))
  t551 = (0xd * extract<7:0>(v7952))
  t552 = (0xe * extract<7:0>(v7952))
  t553 = (0xf * extract<7:0>(v7952))
  t554 = (0x10 * extract<7:0>(v7952))
  t555 = (0x11 * extract<7:0>(v7952))
  t556 = (0x12 * extract<7:0>(v7952))
  t557 = (0x13 * extract<7:0>(v7952))
  t558 = (0x14 * extract<7:0>(v7952))
  t559 = (0x15 * extract<7:0>(v7952))
  t560 = (0x16 * extract<7:0>(v7952))
  t561 = (0x17 * extract<7:0>(v7952))
  t562 = (0x18 * extract<7:0>(v7952))
  t563 = (0x19 * extract<7:0>(v7952))
  t564 = (0x1a * extract<7:0>(v7952))
  t565 = (0x1b * extract<7:0>(v7952))
  t566 = (0x1c * extract<7:0>(v7952))
  t567 = (0x1d * extract<7:0>(v7952))
  t568 = (0x1e * extract<7:0>(v7952))
  t569 = (0x1f * extract<7:0>(v7952))
  t570 = (0x20 * extract<7:0>(v7952))
  t571 = (0x21 * extract<7:0>(v7952))
  t572 = (0x22 * extract<7:0>(v7952))
  t573 = (0x23 * extract<7:0>(v7952))
  t574 = (0x24 * extract<7:0>(v7952))
  t575 = (0x25 * extract<7:0>(v7952))
  t576 = (0x26 * extract<7:0>(v7952))
  t577 = (0x27 * extract<7:0>(v7952))
  t578 = (0x28 * extract<7:0>(v7952))
  t579 = (0x29 * extract<7:0>(v7952))
  t580 = (0x2a * extract<7:0>(v7952))
  t581 = (0x2b * extract<7:0>(v7952))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411d823e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14093cd4a: mov rbp, rsp
    rbp = v2770;

    // 0x14093cd54: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14093cd5c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14093cd87: mov r13, rcx
    r13 = v2833;

    // 0x14093cd98: mov rcx, rbx
    rcx = v2839;

    // 0x14093cdab: mov rcx, rax
    rcx = v2870;

    // 0x14093cdae: imul rcx, r13
    rcx = v2878;

    // 0x14093cdc6: mov r10, r8
    r10 = v2901;

    // 0x14093cde9: imul r8, r10
    r8 = v2932;

    // 0x14093cded: mov r15, r10
    r15 = v2903;

    // 0x14093ce07: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14093ce22: add r11, rax
    r11 = v3014;

    // 0x14093ce33: mov r12, r9
    r12 = v2794;

    // 0x14093ce6e: mov rax, rsi
    rax = v2976;

    // 0x14093ce71: xor rsi, rdi
    rsi = t1;

    // 0x14093ce74: imul rsi, rdi
    rsi = t2;

    // 0x14093ce78: mov rcx, rsi
    rcx = v3112;

    // 0x14093ce7b: shr rcx, 0x3c
    rcx = t3;

    // 0x14093ce7f: mov r8, rsi
    r8 = v3112;

    // 0x14093ce82: shr r8, 0x20
    r8 = t4;

    // 0x14093ce86: shr r8, cl
    r8 = t5;

    // 0x14093ce89: xor r8, rsi
    r8 = t6;

    // 0x14093ce96: mov r9, rax
    r9 = v3103;

    // 0x14093ce99: xor r9, rdx
    r9 = t7;

    // 0x14093ce9c: imul r9, rdx
    r9 = t8;

    // 0x14093cea0: mov rcx, r9
    rcx = v3159;

    // 0x14093cea3: shr rcx, 0x3c
    rcx = t9;

    // 0x14093cea7: mov rsi, r9
    rsi = v3159;

    // 0x14093ceaa: shr rsi, 0x20
    rsi = t10;

    // 0x14093ceae: shr rsi, cl
    rsi = t11;

    // 0x14093ceb1: imul r8, rdi
    r8 = t12;

    // 0x14093ceb5: xor rsi, r9
    rsi = t13;

    // 0x14093ceb8: imul rsi, rdx
    rsi = t14;

    // 0x14093cebc: xor rsi, r8
    rsi = t15;

    // 0x14093cebf: mov rdx, r8
    rdx = v3188;

    // 0x14093cecc: mov r8, rax
    r8 = v3103;

    // 0x14093cecf: mov rdi, rax
    rdi = v3103;

    // 0x14093ced6: xor r8, r10
    r8 = t16;

    // 0x14093ced9: imul r8, r10
    r8 = t17;

    // 0x14093cedd: mov rcx, r8
    rcx = v3236;

    // 0x14093cee0: shr rcx, 0x3c
    rcx = t18;

    // 0x14093cee4: mov r9, r8
    r9 = v3236;

    // 0x14093cee7: shr r9, 0x20
    r9 = t19;

    // 0x14093ceeb: shr r9, cl
    r9 = t20;

    // 0x14093cef8: xor rcx, rsi
    rcx = t21;

    // 0x14093cefb: xor r9, r8
    r9 = t22;

    // 0x14093cefe: imul r9, r10
    r9 = t23;

    // 0x14093cf02: xor r9, rdx
    r9 = t24;

    // 0x14093cf13: xor rsi, r9
    rsi = t25;

    // 0x14093cf1a: imul r11, r15
    r11 = v3082;

    // 0x14093cf3e: or rsi, rcx
    rsi = t26;

    // 0x14093cf41: sete al
    rax = t27;

    // 0x14093cf4e: xor rdi, rsi
    rdi = t28;

    // 0x14093cf51: imul rdi, rsi
    rdi = t29;

    // 0x14093cf55: mov rcx, rdi
    rcx = v3392;

    // 0x14093cf58: shr rcx, 0x3c
    rcx = t30;

    // 0x14093cf5c: mov r9, rdi
    r9 = v3392;

    // 0x14093cf5f: shr r9, 0x20
    r9 = t31;

    // 0x14093cf63: shr r9, cl
    r9 = t32;

    // 0x14093cf66: xor r9, rdi
    r9 = t33;

    // 0x14093cf69: imul r9, rsi
    r9 = t34;

    // 0x14093cf6d: xor r9, rdx
    r9 = t35;

    // 0x14093cf82: sete cl
    rcx = t36;

    // 0x14093cf85: and ecx, eax
    rcx = t37;

    // 0x14093cf87: mov rsi, rcx
    rsi = v3454;

    // 0x14093cf9b: mov rax, rbx
    rax = v2839;

    // 0x14093cfb5: imul rcx, r13
    rcx = v3495;

    // 0x14093cfb9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2792;

    // 0x14093cfe4: imul r8, r13
    r8 = v3566;

    // 0x14093d00c: imul rcx, r15
    rcx = v3616;

    // 0x14093d03b: add r8, rdx
    r8 = v3671;

    // 0x14093d045: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x14093d049: mov r12, qword ptr [rdi + 0xf0]
    r12 = v2406;

    // 0x14093d055: mov rbx, r12
    rbx = v3704;

    // 0x14093d05b: mov rax, r12
    rax = v3704;

    // 0x14093d06f: mov rcx, rsi
    rcx = v3461;

    // 0x14093d072: imul rcx, rdx
    rcx = t38;

    // 0x14093d076: add rcx, qword ptr [rdi + 0xc0]
    rcx = t39;

    // 0x14093d08b: mov rcx, r14
    rcx = v3760;

    // 0x14093d099: add rcx, r8
    rcx = v3773;

    // 0x14093d0a6: mov rdx, rcx
    rdx = v3777;

    // 0x14093d0b7: mov r15, r13
    r15 = v3807;

    // 0x14093d0be: add rcx, r15
    rcx = v3813;

    // 0x14093d0c1: mov rdx, rcx
    rdx = v3820;

    // 0x14093d11b: mov rax, r12
    rax = v3704;

    // 0x14093d12e: add r15, r8
    r15 = v3773;

    // 0x14093d13e: mov r13, rdx
    r13 = v3830;

    // 0x14093d15e: mov r15, rdx
    r15 = v3830;

    // 0x14093d1ed: mov r11, rdi
    r11 = v4295;

    // 0x14093d201: mov rdi, rcx
    rdi = v3820;

    // 0x14093d207: mov rax, rcx
    rax = v3820;

    // 0x14093d20a: add rcx, rsi
    rcx = v4315;

    // 0x14093d20d: add rdi, rdi
    rdi = v4319;

    // 0x14093d210: mov rsi, rcx
    rsi = v4328;

    // 0x14093d213: sub rcx, rdi
    rcx = v4328;

    // 0x14093d232: mov r10, rdx
    r10 = v3830;

    // 0x14093d23c: mov r14, qword ptr [rbp - 0x48]
    r14 = v3789;

    // 0x14093d27d: mov r8, r10
    r8 = v4521;

    // 0x14093d289: mov rsi, r12
    rsi = v3704;

    // 0x14093d28f: mov rcx, r12
    rcx = v3704;

    // 0x14093d2a0: mov rax, r14
    rax = v4568;

    // 0x14093d2ae: mov r10, rdi
    r10 = v4581;

    // 0x14093d2c0: add r10, rdx
    r10 = v4594;

    // 0x14093d2c3: mov rdx, r10
    rdx = v4609;

    // 0x14093d2c6: add r10, rax
    r10 = v4574;

    // 0x14093d2ea: mov r11, r10
    r11 = v4619;

    // 0x14093d320: mov r12, r11
    r12 = v4683;

    // 0x14093d378: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3704;

    // 0x14093d390: mov r8, qword ptr [rbp - 0x68]
    r8 = v4663;

    // 0x14093d42b: mov r15, qword ptr [rbp - 0x78]
    r15 = v3043;

    // 0x14093d459: btr r9, 0x3f
    r9 = v5169;

    // 0x14093d461: mov rax, qword ptr [rbp - 0xa8]
    rax = v4295;

    // 0x14093d472: mov r11, r9
    r11 = v5285;

    // 0x14093d475: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4646;

    // 0x14093d479: sub r11, rcx
    r11 = v5304;

    // 0x14093d47c: lea rdx, [rcx + rax]
    rdx = v5283;

    // 0x14093d48a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3103;

    // 0x14093d48e: xor rdi, rax
    rdi = t40;

    // 0x14093d491: imul rdi, rax
    rdi = t41;

    // 0x14093d495: mov rcx, rdi
    rcx = v5329;

    // 0x14093d498: shr rcx, 0x3c
    rcx = t42;

    // 0x14093d49c: mov rsi, rdi
    rsi = v5329;

    // 0x14093d49f: shr rsi, 0x20
    rsi = t43;

    // 0x14093d4a3: shr rsi, cl
    rsi = t44;

    // 0x14093d4ab: add r11, rdx
    r11 = v5316;

    // 0x14093d4ae: xor rsi, rdi
    rsi = t45;

    // 0x14093d4b1: mov r8, rsi
    r8 = v5370;

    // 0x14093d4b4: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x14093d4b8: mov r10, qword ptr [r14 + 0x88]
    r10 = v2058;

    // 0x14093d4c9: mov rdi, r10
    rdi = v5381;

    // 0x14093d4cc: xor rdi, rsi
    rdi = t46;

    // 0x14093d4cf: imul rdi, rsi
    rdi = t47;

    // 0x14093d4d3: mov rcx, rdi
    rcx = v5394;

    // 0x14093d4d6: shr rcx, 0x3c
    rcx = t48;

    // 0x14093d4da: mov rdx, rdi
    rdx = v5394;

    // 0x14093d4dd: shr rdx, 0x20
    rdx = t49;

    // 0x14093d4e1: shr rdx, cl
    rdx = t50;

    // 0x14093d4e4: imul r8, rax
    r8 = t51;

    // 0x14093d4e8: xor r8, qword ptr [rbp - 0x10]
    r8 = t52;

    // 0x14093d4ec: mov r9, r8
    r9 = v5427;

    // 0x14093d4f3: xor rdx, rdi
    rdx = t53;

    // 0x14093d4f6: imul rdx, rsi
    rdx = t54;

    // 0x14093d504: mov rdi, r10
    rdi = v5381;

    // 0x14093d507: xor rdi, rsi
    rdi = t55;

    // 0x14093d50a: imul rdi, rsi
    rdi = t56;

    // 0x14093d50e: mov rcx, rdi
    rcx = v5469;

    // 0x14093d511: shr rcx, 0x3c
    rcx = t57;

    // 0x14093d515: mov rax, rdi
    rax = v5469;

    // 0x14093d518: shr rax, 0x20
    rax = t58;

    // 0x14093d51c: shr rax, cl
    rax = t59;

    // 0x14093d51f: xor rax, rdi
    rax = t60;

    // 0x14093d522: imul rax, rsi
    rax = t61;

    // 0x14093d526: xor rax, rdx
    rax = t62;

    // 0x14093d533: mov rdi, r10
    rdi = v5381;

    // 0x14093d536: xor rdi, rsi
    rdi = t63;

    // 0x14093d539: imul rdi, rsi
    rdi = t64;

    // 0x14093d53d: mov rcx, rdi
    rcx = v5527;

    // 0x14093d540: shr rcx, 0x3c
    rcx = t65;

    // 0x14093d544: mov r8, rdi
    r8 = v5527;

    // 0x14093d547: shr r8, 0x20
    r8 = t66;

    // 0x14093d54b: shr r8, cl
    r8 = t67;

    // 0x14093d558: xor rcx, rax
    rcx = t68;

    // 0x14093d55b: xor r8, rdi
    r8 = t69;

    // 0x14093d55e: imul r8, rsi
    r8 = t70;

    // 0x14093d562: xor r8, rdx
    r8 = t71;

    // 0x14093d56f: xor rsi, r8
    rsi = t72;

    // 0x14093d57c: add rax, r9
    rax = t73;

    // 0x14093d57f: imul rax, qword ptr [rbp - 0x28]
    rax = t74;

    // 0x14093d587: mov r12, r15
    r12 = v5183;

    // 0x14093d58a: mov r13, qword ptr [rbp - 0x88]
    r13 = v2835;

    // 0x14093d5a2: sub rdi, rax
    rdi = t75;

    // 0x14093d5a5: imul rdi, r8
    rdi = v5632;

    // 0x14093d5a9: or rsi, rcx
    rsi = t76;

    // 0x14093d5ac: sete bl
    rbx = t77;

    // 0x14093d5b9: mov r8, r10
    r8 = v5381;

    // 0x14093d5bc: xor r8, rsi
    r8 = t78;

    // 0x14093d5bf: imul r8, rsi
    r8 = t79;

    // 0x14093d5c3: mov rcx, r8
    rcx = v5664;

    // 0x14093d5c6: shr rcx, 0x3c
    rcx = t80;

    // 0x14093d5ca: mov r9, r8
    r9 = v5664;

    // 0x14093d5cd: shr r9, 0x20
    r9 = t81;

    // 0x14093d5d1: shr r9, cl
    r9 = t82;

    // 0x14093d5d4: mov rcx, r14
    rcx = v5379;

    // 0x14093d5d7: mov r14, qword ptr [r14]
    r14 = v2710;

    // 0x14093d5de: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x14093d5e6: mov r14, qword ptr [rcx + 0x30]
    r14 = v2050;

    // 0x14093d5ee: mov r14, qword ptr [rcx + 0xe8]
    r14 = v2051;

    // 0x14093d5f9: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x14093d60e: mov r14, qword ptr [rbp - 0x58]
    r14 = v3022;

    // 0x14093d612: mov r15, qword ptr [rbp - 0x90]
    r15 = v3348;

    // 0x14093d61d: xor r9, r8
    r9 = t83;

    // 0x14093d620: imul r9, rsi
    r9 = t84;

    // 0x14093d624: mov rsi, r13
    rsi = v5610;

    // 0x14093d627: and sil, bl
    rsi = t85;

    // 0x14093d62a: xor r9, rdx
    r9 = t86;

    // 0x14093d640: sete r8b
    r8 = t87;

    // 0x14093d644: movzx ecx, sil
    rcx = t88;

    // 0x14093d648: and r8d, ecx
    r8 = t89;

    // 0x14093d64b: mov rbx, r8
    rbx = v5823;

    // 0x14093d65c: mov r8, r10
    r8 = v5381;

    // 0x14093d65f: xor r8, rsi
    r8 = t90;

    // 0x14093d662: imul r8, rsi
    r8 = t91;

    // 0x14093d666: mov rcx, r8
    rcx = v5854;

    // 0x14093d669: shr rcx, 0x3c
    rcx = t92;

    // 0x14093d66d: mov r9, r8
    r9 = v5854;

    // 0x14093d670: shr r9, 0x20
    r9 = t93;

    // 0x14093d674: shr r9, cl
    r9 = t94;

    // 0x14093d677: xor r9, r8
    r9 = t95;

    // 0x14093d67a: imul r9, rsi
    r9 = t96;

    // 0x14093d67e: xor r9, rdx
    r9 = t97;

    // 0x14093d688: add rdi, rax
    rdi = t98;

    // 0x14093d68b: mov rax, r9
    rax = v5894;

    // 0x14093d68e: sub rax, rdi
    rax = t99;

    // 0x14093d69b: add rsi, rax
    rsi = t100;

    // 0x14093d69e: imul rsi, rbx
    rsi = t101;

    // 0x14093d6ac: mov r8, r10
    r8 = v5381;

    // 0x14093d6af: xor r8, rax
    r8 = t102;

    // 0x14093d6b2: imul r8, rax
    r8 = t103;

    // 0x14093d6b6: mov rcx, r8
    rcx = v5955;

    // 0x14093d6b9: shr rcx, 0x3c
    rcx = t104;

    // 0x14093d6bd: mov rdx, r8
    rdx = v5955;

    // 0x14093d6c0: shr rdx, 0x20
    rdx = t105;

    // 0x14093d6c4: shr rdx, cl
    rdx = t106;

    // 0x14093d6c7: add rsi, rdi
    rsi = t107;

    // 0x14093d6ca: xor rdx, r8
    rdx = t108;

    // 0x14093d6cd: imul rdx, rax
    rdx = t109;

    // 0x14093d6db: mov r8, r10
    r8 = v5381;

    // 0x14093d6de: xor r8, rdi
    r8 = t110;

    // 0x14093d6e1: imul r8, rdi
    r8 = t111;

    // 0x14093d6e5: mov rcx, r8
    rcx = v6014;

    // 0x14093d6e8: shr rcx, 0x3c
    rcx = t112;

    // 0x14093d6ec: mov rax, r8
    rax = v6014;

    // 0x14093d6ef: shr rax, 0x20
    rax = t113;

    // 0x14093d6f3: shr rax, cl
    rax = t114;

    // 0x14093d6f6: xor rax, r8
    rax = t115;

    // 0x14093d6f9: imul rax, rdi
    rax = t116;

    // 0x14093d6fd: xor rdx, rax
    rdx = t117;

    // 0x14093d70a: xor r8, rdx
    r8 = t118;

    // 0x14093d717: mov rdi, r10
    rdi = v5381;

    // 0x14093d71a: xor rdi, rdx
    rdi = t119;

    // 0x14093d71d: imul rdi, rdx
    rdi = t120;

    // 0x14093d721: mov rcx, rdi
    rcx = v6081;

    // 0x14093d724: shr rcx, 0x3c
    rcx = t121;

    // 0x14093d728: mov r9, rdi
    r9 = v6081;

    // 0x14093d72b: shr r9, 0x20
    r9 = t122;

    // 0x14093d72f: shr r9, cl
    r9 = t123;

    // 0x14093d732: xor r9, rdi
    r9 = t124;

    // 0x14093d735: imul r9, rdx
    r9 = t125;

    // 0x14093d739: xor r9, rax
    r9 = t126;

    // 0x14093d746: xor rcx, r9
    rcx = t127;

    // 0x14093d74c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2944;

    // 0x14093d75d: sub rdi, rsi
    rdi = t128;

    // 0x14093d76a: imul rdi, rdx
    rdi = v6150;

    // 0x14093d76e: or rcx, r8
    rcx = t129;

    // 0x14093d77b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3528;

    // 0x14093d787: sete dl
    rdx = t130;

    // 0x14093d794: mov r9, r10
    r9 = v5381;

    // 0x14093d79e: xor r9, r8
    r9 = t131;

    // 0x14093d7a1: imul r9, r8
    r9 = t132;

    // 0x14093d7a5: mov rcx, r9
    rcx = v6223;

    // 0x14093d7a8: shr rcx, 0x3c
    rcx = t133;

    // 0x14093d7ac: mov rbx, r9
    rbx = v6223;

    // 0x14093d7af: shr rbx, 0x20
    rbx = t134;

    // 0x14093d7b3: shr rbx, cl
    rbx = t135;

    // 0x14093d7c0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3683;

    // 0x14093d7cb: and dl, r14b
    rdx = t136;

    // 0x14093d7ce: xor rbx, r9
    rbx = t137;

    // 0x14093d7d1: imul rbx, r8
    rbx = t138;

    // 0x14093d7d5: xor rbx, rax
    rbx = t139;

    // 0x14093d7eb: sete r8b
    r8 = t140;

    // 0x14093d7ef: movzx ecx, dl
    rcx = t141;

    // 0x14093d7f2: and r8d, ecx
    r8 = t142;

    // 0x14093d7f5: mov r14, r8
    r14 = v6311;

    // 0x14093d802: xor r10, rdx
    r10 = t143;

    // 0x14093d805: imul r10, rdx
    r10 = t144;

    // 0x14093d809: mov rcx, r10
    rcx = v6329;

    // 0x14093d80c: shr rcx, 0x3c
    rcx = t145;

    // 0x14093d810: mov r8, r10
    r8 = v6329;

    // 0x14093d813: shr r8, 0x20
    r8 = t146;

    // 0x14093d817: shr r8, cl
    r8 = t147;

    // 0x14093d81a: xor r8, r10
    r8 = t148;

    // 0x14093d81d: imul r8, rdx
    r8 = t149;

    // 0x14093d821: xor r8, rax
    r8 = t150;

    // 0x14093d824: sub r8, rsi
    r8 = t151;

    // 0x14093d827: sub r8, rdi
    r8 = t152;

    // 0x14093d834: mov r13, qword ptr [rbp - 0x18]
    r13 = v3704;

    // 0x14093d838: mov r11, r13
    r11 = v6394;

    // 0x14093d83b: xor r11, r9
    r11 = v6392;

    // 0x14093d842: mov rcx, r11
    rcx = v6405;

    // 0x14093d849: mov rax, r11
    rax = v6405;

    // 0x14093d85d: add rdx, r8
    rdx = t153;

    // 0x14093d871: mov r11, r13
    r11 = v6394;

    // 0x14093d874: xor r11, r9
    r11 = v6455;

    // 0x14093d87b: mov rcx, r11
    rcx = v6466;

    // 0x14093d882: mov r8, r11
    r8 = v6466;

    // 0x14093d8a0: mov r11, r13
    r11 = v6394;

    // 0x14093d8a3: xor r11, r9
    r11 = v6513;

    // 0x14093d8aa: mov rcx, r11
    rcx = v6524;

    // 0x14093d8b1: mov rbx, r11
    rbx = v6524;

    // 0x14093d8df: imul rdx, r14
    rdx = t154;

    // 0x14093d8e3: mov r10, r14
    r10 = v6318;

    // 0x14093d8e6: mov r15, qword ptr [rbp - 8]
    r15 = v2963;

    // 0x14093d8ea: mov r8, r12
    r8 = v5608;

    // 0x14093d8fb: lea r8, [rdi + rdx]
    r8 = t155;

    // 0x14093d8ff: add r8, rsi
    r8 = t156;

    // 0x14093d90c: sub r11, r8
    r11 = t157;

    // 0x14093d923: mov r14, r13
    r14 = v6394;

    // 0x14093d926: xor r14, r9
    r14 = v6652;

    // 0x14093d92d: mov rcx, r14
    rcx = v6663;

    // 0x14093d934: mov r12, r14
    r12 = v6663;

    // 0x14093d95f: mov r15, r9
    r15 = v6734;

    // 0x14093d96c: mov r14, r13
    r14 = v6394;

    // 0x14093d96f: xor r14, r9
    r14 = v6738;

    // 0x14093d976: mov rcx, r14
    rcx = v6749;

    // 0x14093d97d: mov r12, r14
    r12 = v6749;

    // 0x14093d99b: sub r12, rsi
    r12 = t158;

    // 0x14093d99e: sub r12, rdi
    r12 = t159;

    // 0x14093d9a1: sub r12, rdx
    r12 = t160;

    // 0x14093d9a4: sub r12, r11
    r12 = v6832;

    // 0x14093d9b1: add rax, r12
    rax = t161;

    // 0x14093d9b4: add r8, qword ptr [rbp - 0x60]
    r8 = t162;

    // 0x14093d9b8: add r8, r11
    r8 = v6858;

    // 0x14093d9c5: add rcx, r8
    rcx = t163;

    // 0x14093d9cc: add rcx, rax
    rcx = v6876;

    // 0x14093d9dd: sub rax, qword ptr [rbp - 0x68]
    rax = t164;

    // 0x14093d9e1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5612;

    // 0x14093d9e5: imul rax, rdi
    rax = v6909;

    // 0x14093d9f7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3454;

    // 0x14093d9fb: imul rsi, rdx
    rsi = t165;

    // 0x14093da09: add rbx, rsi
    rbx = t166;

    // 0x14093da0c: imul rbx, rdi
    rbx = v6944;

    // 0x14093da10: or rdi, rdx
    rdi = t167;

    // 0x14093da13: sub rsi, rbx
    rsi = t168;

    // 0x14093da20: add rax, rsi
    rax = t169;

    // 0x14093da23: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5823;

    // 0x14093da27: imul rax, rcx
    rax = t170;

    // 0x14093da2f: sub rsi, rax
    rsi = t171;

    // 0x14093da3c: add rdx, rsi
    rdx = t172;

    // 0x14093da3f: mov rax, qword ptr [rbp - 0x88]
    rax = v6158;

    // 0x14093da46: imul rdx, rax
    rdx = v7008;

    // 0x14093da51: sub rsi, rdx
    rsi = t173;

    // 0x14093da5e: add rdx, rsi
    rdx = t174;

    // 0x14093da61: mov r9, r10
    r9 = v6593;

    // 0x14093da64: imul rdx, r10
    rdx = t175;

    // 0x14093da6c: or r9, rax
    r9 = t176;

    // 0x14093da6f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3045;

    // 0x14093da76: mov r11, qword ptr [rbp - 0x38]
    r11 = v5721;

    // 0x14093da7a: sub r11, rdx
    r11 = t177;

    // 0x14093da7d: mov r8, qword ptr [rbp - 0x30]
    r8 = v5734;

    // 0x14093da81: sub r8, rdx
    r8 = t178;

    // 0x14093da84: mov rax, qword ptr [rbp - 0x10]
    rax = v5747;

    // 0x14093da88: sub rax, rdx
    rax = t179;

    // 0x14093da95: add r11, rdx
    r11 = t180;

    // 0x14093da9c: add r8, rdx
    r8 = t181;

    // 0x14093da9f: mov r14, r8
    r14 = v7128;

    // 0x14093daa6: add rax, rdx
    rax = t182;

    // 0x14093daad: mov rax, qword ptr [rbp - 0x40]
    rax = v5708;

    // 0x14093dab1: sub rax, qword ptr [rbp - 0x50]
    rax = v7168;

    // 0x14093dab9: or rdi, rcx
    rdi = t183;

    // 0x14093dabc: mov r10, rdi
    r10 = v7189;

    // 0x14093dabf: imul r10, rax
    r10 = t184;

    // 0x14093dac3: mov rdx, rdi
    rdx = v7189;

    // 0x14093dac6: imul rdx, r11
    rdx = t185;

    // 0x14093daca: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3082;

    // 0x14093dad1: mov r11, r8
    r11 = v7208;

    // 0x14093dad4: sub r11, rdx
    r11 = t186;

    // 0x14093dad7: imul r11, r9
    r11 = t187;

    // 0x14093dadb: mov r12, rdi
    r12 = v7189;

    // 0x14093dade: imul r12, r14
    r12 = t188;

    // 0x14093dae2: mov r15, r8
    r15 = v7208;

    // 0x14093dae5: mov rax, r8
    rax = v7208;

    // 0x14093dae8: sub r15, r12
    r15 = t189;

    // 0x14093daeb: imul r15, r9
    r15 = t190;

    // 0x14093daef: mov r8, r13
    r8 = v6394;

    // 0x14093dafd: imul r8, rdi
    r8 = t191;

    // 0x14093db01: mov r14, qword ptr [rbp - 0x48]
    r14 = v4627;

    // 0x14093db05: sub r14, r8
    r14 = t192;

    // 0x14093db08: imul r14, r9
    r14 = t193;

    // 0x14093db0c: imul rdi, qword ptr [rbp - 0x10]
    rdi = t194;

    // 0x14093db11: sub rax, rdi
    rax = t195;

    // 0x14093db14: imul rax, r9
    rax = t196;

    // 0x14093db1f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6606;

    // 0x14093db26: or r9, r13
    r9 = v7068;

    // 0x14093db29: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5381;

    // 0x14093db30: mov rax, qword ptr [rbp - 0x50]
    rax = v6186;

    // 0x14093db34: sub rcx, rax
    rcx = v7321;

    // 0x14093db37: sub rcx, r10
    rcx = t197;

    // 0x14093db3a: imul rcx, r9
    rcx = t198;

    // 0x14093db3e: lea r9, [r10 + rax]
    r9 = v7198;

    // 0x14093db42: mov rax, qword ptr [rbp - 0x40]
    rax = v7170;

    // 0x14093db46: sub rax, r10
    rax = t199;

    // 0x14093db49: add r9, rcx
    r9 = t200;

    // 0x14093db4c: sub rax, rcx
    rax = t201;

    // 0x14093db54: add rax, r9
    rax = v7357;

    // 0x14093db57: mov rcx, rax
    rcx = v7377;

    // 0x14093db5a: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x14093db5e: mov r9, qword ptr [rbp - 8]
    r9 = v6888;

    // 0x14093db69: add r14, r8
    r14 = t202;

    // 0x14093db6c: sub rsi, qword ptr [rbp - 0x28]
    rsi = t203;

    // 0x14093db7a: add r10, rsi
    r10 = t204;

    // 0x14093db81: sub rsi, r10
    rsi = v7421;

    // 0x14093db8e: add r9, rsi
    r9 = t205;

    // 0x14093db91: mov rsi, r14
    rsi = v7413;

    // 0x14093db98: mov r14, qword ptr [rbp - 0x98]
    r14 = v5285;

    // 0x14093db9f: sub r14, rsi
    r14 = t206;

    // 0x14093dba6: mov rcx, r13
    rcx = v7312;

    // 0x14093dba9: mov rax, qword ptr [rbp - 0x18]
    rax = v7248;

    // 0x14093dbad: sub rax, rsi
    rax = t207;

    // 0x14093dbb0: sub rax, r14
    rax = v7492;

    // 0x14093dbb3: mov r13, qword ptr [rbp - 0x20]
    r13 = v6780;

    // 0x14093dbbb: mov r8, rax
    r8 = v7510;

    // 0x14093dbc2: or r13, rcx
    r13 = v7488;

    // 0x14093dbc5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7109;

    // 0x14093dbc9: sub rcx, rdx
    rcx = t208;

    // 0x14093dbcc: sub rcx, r11
    rcx = t209;

    // 0x14093dbcf: mov rax, qword ptr [rbp - 0xd8]
    rax = v3329;

    // 0x14093dbd6: add rdx, rax
    rdx = t210;

    // 0x14093dbd9: add rdx, r11
    rdx = t211;

    // 0x14093dbe0: add rdx, rcx
    rdx = v7555;

    // 0x14093dbe3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x14093dbeb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7128;

    // 0x14093dbef: sub rcx, r12
    rcx = t212;

    // 0x14093dbf2: sub rcx, r15
    rcx = t213;

    // 0x14093dbf5: add r12, rax
    r12 = t214;

    // 0x14093dbf8: add r12, r15
    r12 = t215;

    // 0x14093dbff: add r12, rcx
    r12 = v7614;

    // 0x14093dc09: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4295;

    // 0x14093dc10: add rdx, qword ptr [rbp - 0x48]
    rdx = t216;

    // 0x14093dc14: add rdx, r14
    rdx = v7647;

    // 0x14093dc17: add r8, rdx
    r8 = v7655;

    // 0x14093dc21: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7149;

    // 0x14093dc25: sub rcx, rdi
    rcx = t217;

    // 0x14093dc28: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7297;

    // 0x14093dc2f: sub rcx, rdx
    rcx = t218;

    // 0x14093dc36: add rdi, rax
    rdi = t219;

    // 0x14093dc39: add rdi, rdx
    rdi = t220;

    // 0x14093dc3c: add rdi, rcx
    rdi = v7714;

    // 0x14093dc46: mov r12, rsi
    r12 = v7575;

    // 0x14093dc49: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5427;

    // 0x14093dc4d: mov rax, qword ptr [rbp - 0x90]
    rax = v5894;

    // 0x14093dc54: sub rax, rcx
    rax = t221;

    // 0x14093dc57: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6919;

    // 0x14093dc5b: sub rax, rsi
    rax = t222;

    // 0x14093dc5e: mov rdx, rax
    rdx = v7757;

    // 0x14093dc6b: add rax, rdx
    rax = t223;

    // 0x14093dc6e: imul rax, qword ptr [rbp - 0x58]
    rax = t224;

    // 0x14093dc73: add rcx, qword ptr [rbp - 0x60]
    rcx = t225;

    // 0x14093dc77: add rcx, rsi
    rcx = t226;

    // 0x14093dc7a: mov rdx, rcx
    rdx = v7789;

    // 0x14093dc87: add rcx, rdx
    rcx = t227;

    // 0x14093dc8a: add rcx, rax
    rcx = t228;

    // 0x14093dc95: add rbx, qword ptr [rbp - 0xc8]
    rbx = t229;

    // 0x14093dc9c: add rbx, qword ptr [rbp - 0x80]
    rbx = t230;

    // 0x14093dca0: add rbx, qword ptr [rbp - 0xb8]
    rbx = t231;

    // 0x14093dca7: add rbx, qword ptr [rbp - 0x28]
    rbx = t232;

    // 0x14093dcab: add rbx, r10
    rbx = v7852;

    // 0x14093dcae: add rbx, r9
    rbx = v7860;

    // 0x14093dcbb: add rax, rbx
    rax = t233;

    // 0x14093dcbe: add rax, qword ptr [rbp - 8]
    rax = t234;

    // 0x14093dcc9: pop rbp
    rbp = v2057;

    // 0x1403c8198: mov rsp, r12
    rsp = v7741;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7385;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7567;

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
    r9 = v7626;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7663;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7722;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c81a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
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
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x14046253d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411d824f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411d8260: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14093cd49: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14093cd64: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14093cd81: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1e5a04e947dee61c;

    // 0x14093cd94: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14093cdbf: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x54ac4a77180e6f2;

    // 0x14093cdfc: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xff83bfcb1e45c1c8;

    // 0x14093ce03: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2963;

    // 0x14093ce25: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3022;

    // 0x14093ce49: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0x8a;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0x88;
    *(uint8_t*)0x7fff001fed63 = 0x13;
    *(uint8_t*)0x7fff001fed62 = 0x62;
    *(uint8_t*)0x7fff001fed61 = 0xdc;
    *(uint64_t*)0x7fff001fed60 = v3045;

    // 0x14093ce5d: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3082;

    // 0x14093ced2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v3103;

    // 0x14093cf05: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v3210;

    // 0x14093cf16: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x14093cf2b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x70;
    *(uint8_t*)0x7fff001fed5e = 0x11;
    *(uint8_t*)0x7fff001fed5d = 0xb9;
    *(uint8_t*)0x7fff001fed5c = 0xa;
    *(uint8_t*)0x7fff001fed5b = 0x9b;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0x9d;
    *(uint64_t*)0x7fff001fed58 = v3329;

    // 0x14093cf35: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3348;

    // 0x14093cf7a: cmp r9, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x14093cf85: and ecx, eax
    *(bytes<0>*)<sym> = t334;

    // 0x14093cf8a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t335;
    *(uint8_t*)0x7fff001fee0e = t336;
    *(uint8_t*)0x7fff001fee0d = t337;
    *(uint8_t*)0x7fff001fee0c = t338;
    *(uint8_t*)0x7fff001fee0b = t339;
    *(uint8_t*)0x7fff001fee0a = t340;
    *(uint8_t*)0x7fff001fee09 = t341;
    *(uint64_t*)0x7fff001fee08 = v3454;

    // 0x14093cfae: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2835;

    // 0x14093cfc3: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3528;

    // 0x14093cff8: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3043;

    // 0x14093d03e: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3683;

    // 0x14093d07d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t342;
    *(uint8_t*)0x7fff001fed6e = t343;
    *(uint8_t*)0x7fff001fed6d = t344;
    *(uint8_t*)0x7fff001fed6c = t345;
    *(uint8_t*)0x7fff001fed6b = t346;
    *(uint8_t*)0x7fff001fed6a = t347;
    *(uint8_t*)0x7fff001fed69 = t348;
    *(uint64_t*)0x7fff001fed68 = v3741;

    // 0x14093d0ac: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3789;

    // 0x14093d0fb: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d148: cmp r8, r15
    *(bytes<0>*)<sym> = v3773;

    // 0x14093d14f: cmp rdx, r15
    *(bytes<0>*)<sym> = v3830;

    // 0x14093d17b: cmp esi, edi
    *(bytes<0>*)<sym> = 0x38d2424a;

    // 0x14093d1ae: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d1bc: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d1c9: cmp edi, eax
    *(bytes<0>*)<sym> = 0xf5d5478;

    // 0x14093d1f0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x1e;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v4295;

    // 0x14093d22b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d240: cmp r8, r14
    *(bytes<0>*)<sym> = v3773;

    // 0x14093d247: cmp rdx, r14
    *(bytes<0>*)<sym> = v3830;

    // 0x14093d266: cmp rsi, rax
    *(bytes<0>*)<sym> = v4363;

    // 0x14093d285: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3704;

    // 0x14093d2bc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4594;

    // 0x14093d2cc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4627;

    // 0x14093d2d5: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4646;

    // 0x14093d2e6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4663;

    // 0x14093d334: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d33d: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14093d343: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xbe578;

    // 0x14093d364: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x16b231;

    // 0x14093d394: cmp r8, r11
    *(bytes<0>*)<sym> = v4936;

    // 0x14093d3b3: cmp r8, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v4936;

    // 0x14093d3c2: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x16b231;

    // 0x14093d3e5: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d3f9: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d432: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfffcfe77;

    // 0x14093d449: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093d46b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0x2e;
    *(uint8_t*)0x7fff001fed9d = 0xd1;
    *(uint8_t*)0x7fff001fed9c = 0xb8;
    *(uint8_t*)0x7fff001fed9b = 0xd;
    *(uint8_t*)0x7fff001fed9a = 0x59;
    *(uint8_t*)0x7fff001fed99 = 0xa3;
    *(uint64_t*)0x7fff001fed98 = v5285;

    // 0x14093d4ef: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t349;
    *(uint8_t*)0x7fff001fedce = t350;
    *(uint8_t*)0x7fff001fedcd = t351;
    *(uint8_t*)0x7fff001fedcc = t352;
    *(uint8_t*)0x7fff001fedcb = t353;
    *(uint8_t*)0x7fff001fedca = t354;
    *(uint8_t*)0x7fff001fedc9 = t355;
    *(uint64_t*)0x7fff001fedc8 = v5427;

    // 0x14093d594: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5612;

    // 0x14093d5da: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x48;
    *(uint8_t*)0x7fff001fedd6 = 0x55;
    *(uint8_t*)0x7fff001fedd5 = 0x2;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0xb5;
    *(uint8_t*)0x7fff001fedd1 = 0x75;
    *(uint64_t*)0x7fff001fedd0 = v5695;

    // 0x14093d5e2: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t356;
    *(uint8_t*)0x7fff001fedf6 = t357;
    *(uint8_t*)0x7fff001fedf5 = t358;
    *(uint8_t*)0x7fff001fedf4 = t359;
    *(uint8_t*)0x7fff001fedf3 = t360;
    *(uint8_t*)0x7fff001fedf2 = t361;
    *(uint8_t*)0x7fff001fedf1 = t362;
    *(uint64_t*)0x7fff001fedf0 = v5708;

    // 0x14093d5ea: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v5721;

    // 0x14093d5f5: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t370;
    *(uint8_t*)0x7fff001fee06 = t371;
    *(uint8_t*)0x7fff001fee05 = t372;
    *(uint8_t*)0x7fff001fee04 = t373;
    *(uint8_t*)0x7fff001fee03 = t374;
    *(uint8_t*)0x7fff001fee02 = t375;
    *(uint8_t*)0x7fff001fee01 = t376;
    *(uint64_t*)0x7fff001fee00 = v5734;

    // 0x14093d600: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v5747;

    // 0x14093d619: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5764;

    // 0x14093d637: cmp r9, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x14093d644: movzx ecx, sil
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x14093d648: and r8d, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x14093d64e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v5823;

    // 0x14093d681: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v5894;

    // 0x14093d763: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6158;

    // 0x14093d783: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6186;

    // 0x14093d797: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t402;
    *(uint8_t*)0x7fff001fed76 = t403;
    *(uint8_t*)0x7fff001fed75 = t404;
    *(uint8_t*)0x7fff001fed74 = t405;
    *(uint8_t*)0x7fff001fed73 = t406;
    *(uint8_t*)0x7fff001fed72 = t407;
    *(uint8_t*)0x7fff001fed71 = t408;
    *(uint64_t*)0x7fff001fed70 = v5381;

    // 0x14093d7c7: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v5362;

    // 0x14093d7e2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x14093d7ef: movzx ecx, dl
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x14093d7f2: and r8d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x14093d8f4: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6606;

    // 0x14093d958: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd502639314002b73;

    // 0x14093d98d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6780;

    // 0x14093d9cf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t413;
    *(uint8_t*)0x7fff001fee2e = t414;
    *(uint8_t*)0x7fff001fee2d = t415;
    *(uint8_t*)0x7fff001fee2c = t416;
    *(uint8_t*)0x7fff001fee2b = t417;
    *(uint8_t*)0x7fff001fee2a = t418;
    *(uint8_t*)0x7fff001fee29 = t419;
    *(uint64_t*)0x7fff001fee28 = v6888;

    // 0x14093d9e9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v6919;

    // 0x14093da2b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v6983;

    // 0x14093da4a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t434;
    *(uint8_t*)0x7fff001fed7e = t435;
    *(uint8_t*)0x7fff001fed7d = t436;
    *(uint8_t*)0x7fff001fed7c = t437;
    *(uint8_t*)0x7fff001fed7b = t438;
    *(uint8_t*)0x7fff001fed7a = t439;
    *(uint8_t*)0x7fff001fed79 = t440;
    *(uint64_t*)0x7fff001fed78 = v7018;

    // 0x14093da68: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t441;
    *(uint8_t*)0x7fff001fee0e = t442;
    *(uint8_t*)0x7fff001fee0d = t443;
    *(uint8_t*)0x7fff001fee0c = t444;
    *(uint8_t*)0x7fff001fee0b = t445;
    *(uint8_t*)0x7fff001fee0a = t446;
    *(uint8_t*)0x7fff001fee09 = t447;
    *(uint64_t*)0x7fff001fee08 = v7053;

    // 0x14093da98: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t448;
    *(uint8_t*)0x7fff001fedfe = t449;
    *(uint8_t*)0x7fff001fedfd = t450;
    *(uint8_t*)0x7fff001fedfc = t451;
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint64_t*)0x7fff001fedf8 = v7109;

    // 0x14093daa2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v7128;

    // 0x14093daa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v7149;

    // 0x14093dab5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t469;
    *(uint8_t*)0x7fff001fedf6 = t470;
    *(uint8_t*)0x7fff001fedf5 = t471;
    *(uint8_t*)0x7fff001fedf4 = t472;
    *(uint8_t*)0x7fff001fedf3 = t473;
    *(uint8_t*)0x7fff001fedf2 = t474;
    *(uint8_t*)0x7fff001fedf1 = t475;
    *(uint64_t*)0x7fff001fedf0 = v7170;

    // 0x14093daf9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0xec;
    *(uint8_t*)0x7fff001fee1e = 0x28;
    *(uint8_t*)0x7fff001fee1d = 0xaa;
    *(uint8_t*)0x7fff001fee1c = 0xe1;
    *(uint8_t*)0x7fff001fee1b = 0xc7;
    *(uint8_t*)0x7fff001fee1a = 0x2d;
    *(uint8_t*)0x7fff001fee19 = 0xbd;
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x14093db18: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t476;
    *(uint8_t*)0x7fff001fed86 = t477;
    *(uint8_t*)0x7fff001fed85 = t478;
    *(uint8_t*)0x7fff001fed84 = t479;
    *(uint8_t*)0x7fff001fed83 = t480;
    *(uint8_t*)0x7fff001fed82 = t481;
    *(uint8_t*)0x7fff001fed81 = t482;
    *(uint64_t*)0x7fff001fed80 = v7297;

    // 0x14093db62: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t483;
    *(uint8_t*)0x7fff001fee46 = t484;
    *(uint8_t*)0x7fff001fee45 = t485;
    *(uint8_t*)0x7fff001fee44 = t486;
    *(uint8_t*)0x7fff001fee43 = t487;
    *(uint8_t*)0x7fff001fee42 = t488;
    *(uint8_t*)0x7fff001fee41 = t489;
    *(uint64_t*)0x7fff001fee40 = v7389;

    // 0x14093db65: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v7385;

    // 0x14093db94: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v7413;

    // 0x14093dbe7: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t504;
    *(uint8_t*)0x7fff001fee76 = t505;
    *(uint8_t*)0x7fff001fee75 = t506;
    *(uint8_t*)0x7fff001fee74 = t507;
    *(uint8_t*)0x7fff001fee73 = t508;
    *(uint8_t*)0x7fff001fee72 = t509;
    *(uint8_t*)0x7fff001fee71 = t510;
    *(uint64_t*)0x7fff001fee70 = v7567;

    // 0x14093dc02: mov qword ptr [rsi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v7626;

    // 0x14093dc1a: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v7663;

    // 0x14093dc3f: mov qword ptr [rsi + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v7722;

    // 0x14093dc8d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v7809;

    // 0x1403c819b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403c81a0;

    // 0x1403c81a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403c81ac;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t539;
    *(uint8_t*)0x13d7551e38d2424a = t539;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t540;
    *(uint8_t*)0x13d7551e38d2424a = t540;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t541;
    *(uint8_t*)0x13d7551e38d2424a = t541;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t542;
    *(uint8_t*)0x13d7551e38d2424a = t542;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t543;
    *(uint8_t*)0x13d7551e38d2424a = t543;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t544;
    *(uint8_t*)0x13d7551e38d2424a = t544;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t545;
    *(uint8_t*)0x13d7551e38d2424a = t545;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t546;
    *(uint8_t*)0x13d7551e38d2424a = t546;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t547;
    *(uint8_t*)0x13d7551e38d2424a = t547;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t548;
    *(uint8_t*)0x13d7551e38d2424a = t548;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t549;
    *(uint8_t*)0x13d7551e38d2424a = t549;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t550;
    *(uint8_t*)0x13d7551e38d2424a = t550;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t551;
    *(uint8_t*)0x13d7551e38d2424a = t551;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t552;
    *(uint8_t*)0x13d7551e38d2424a = t552;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t553;
    *(uint8_t*)0x13d7551e38d2424a = t553;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t554;
    *(uint8_t*)0x13d7551e38d2424a = t554;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t555;
    *(uint8_t*)0x13d7551e38d2424a = t555;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t556;
    *(uint8_t*)0x13d7551e38d2424a = t556;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t557;
    *(uint8_t*)0x13d7551e38d2424a = t557;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t558;
    *(uint8_t*)0x13d7551e38d2424a = t558;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t559;
    *(uint8_t*)0x13d7551e38d2424a = t559;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t560;
    *(uint8_t*)0x13d7551e38d2424a = t560;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t561;
    *(uint8_t*)0x13d7551e38d2424a = t561;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t562;
    *(uint8_t*)0x13d7551e38d2424a = t562;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t563;
    *(uint8_t*)0x13d7551e38d2424a = t563;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t564;
    *(uint8_t*)0x13d7551e38d2424a = t564;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t565;
    *(uint8_t*)0x13d7551e38d2424a = t565;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t566;
    *(uint8_t*)0x13d7551e38d2424a = t566;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t567;
    *(uint8_t*)0x13d7551e38d2424a = t567;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t568;
    *(uint8_t*)0x13d7551e38d2424a = t568;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t569;
    *(uint8_t*)0x13d7551e38d2424a = t569;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t570;
    *(uint8_t*)0x13d7551e38d2424a = t570;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t571;
    *(uint8_t*)0x13d7551e38d2424a = t571;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t572;
    *(uint8_t*)0x13d7551e38d2424a = t572;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t573;
    *(uint8_t*)0x13d7551e38d2424a = t573;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t574;
    *(uint8_t*)0x13d7551e38d2424a = t574;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t575;
    *(uint8_t*)0x13d7551e38d2424a = t575;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t576;
    *(uint8_t*)0x13d7551e38d2424a = t576;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t577;
    *(uint8_t*)0x13d7551e38d2424a = t577;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t578;
    *(uint8_t*)0x13d7551e38d2424a = t578;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t579;
    *(uint8_t*)0x13d7551e38d2424a = t579;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t580;
    *(uint8_t*)0x13d7551e38d2424a = t580;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t581;
    *(uint8_t*)0x13d7551e38d2424a = t581;
```
