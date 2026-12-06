# Devirtualized pseudocode — chain bdll_180390792

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390792` |
| seed | `0xb8d4479f15fa513a` |
| insns_emulated | `3322` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaaebb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 5642 |
| stmts after lifting | 2503 |
| constant-only writes before fold | 1215 |
| constant-only writes after fold  | 1215 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x4
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaaebd
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2909 ^ v2907)
    t3 = (v2911 * v2907)
    t4 = (v2922 >> 0x3c)
    t5 = (v2931 >> 0x20)
    t6 = (v2933 >> (zext<64>(extract<7:0>(v2924)) & 0x3f))
    t7 = (v2940 ^ v2918)
    t8 = (v2947 * v2907)
    t9 = (v2960 ^ v2958)
   t10 = (v2962 * v2958)
   t11 = (v2973 >> 0x3c)
   t12 = (v2982 >> 0x20)
   t13 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
   t14 = (v2991 ^ v2969)
   t15 = (v2998 * v2958)
   t16 = (v3005 ^ v2954)
   t17 = (v3016 ^ v3009)
   t18 = (v3027 ^ v3025)
   t19 = (v3029 * v3025)
   t20 = (v3040 >> 0x3c)
   t21 = (v3049 >> 0x20)
   t22 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t23 = (v3058 ^ v3036)
   t24 = (v3065 * v3025)
   t25 = (v3072 ^ v2954)
   t26 = (v3094 ^ v3076)
   t27 = concat(extract<63:8>(v2247), 0x1)
   t28 = (v3096 | v3018)
   t29 = concat(0x0, ((v3128 == 1) ? 0x1 : 0x0))
   t30 = (v3134 ^ v3132)
   t31 = (v3136 * v3132)
   t32 = (v3147 >> 0x3c)
   t33 = (v3156 >> 0x20)
   t34 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t35 = (v3165 ^ v3143)
   t36 = (v3172 * v3132)
   t37 = (v3179 ^ v2954)
   t38 = concat(0x0, ((v3198 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3204)
   t40 = (v3249 - v3234)
   t41 = (v3227 + v3251)
   t42 = (v3267 + v3259)
   t43 = (v3277 * v3212)
   t44 = (v3279 + v2234)
   t45 = (v3466 - v3234)
   t46 = (v3476 - v3462)
   t47 = (v3462 + v3234)
   t48 = (v3515 + v3251)
   t49 = (v3522 - v3532)
   t50 = (v3547 + v3539)
   t51 = (v3468 - v3532)
   t52 = (v3561 - v3557)
   t53 = (v3577 + v3569)
   t54 = (v3532 + v3234)
   t55 = (v3587 + v3557)
   t56 = (v3595 + v3603)
   t57 = (v3849 & v3847)
   t58 = (0x8 + v2889)
   t59 = (v3858 & v3847)
   t60 = (v3867 >> 0x23)
   t61 = zext<?>(v3884)
   t62 = (v3885 << 0x23)
   t63 = (v3893 | v3860)
   t64 = zext<?>(v3911)
   t65 = zext<?>(v3914)
   t66 = zext<?>(v3922)
   t67 = zext<?>(v3927)
   t68 = (v3937 >> 0x1e)
   t69 = zext<?>(v3946)
   t70 = zext<?>(v3949)
   t71 = zext<?>(v3965)
   t72 = (v3966 << 0x1e)
   t73 = (v3928 | v3976)
   t74 = zext<?>(v3990)
   t75 = (v3998 >> 0x3c)
   t76 = concat(extract<63:8>(v4000), (extract<7:0>(v4000) + zext<?>(v4009)))
   t77 = (v4027 & v3983)
   t78 = zext<?>(v4037)
   t79 = (v4038 << 0x3c)
   t80 = (v4029 - v3900)
   t81 = (v4047 + v4040)
   t82 = zext<?>(v4069)
   t83 = (v4088 >> 0x1f)
   t84 = concat(0x0, ((v4106 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4114)
   t86 = (v4123 << 0x1f)
   t87 = (v4070 | v4125)
   t88 = (v3909 >> 0x3e)
   t89 = concat(extract<63:8>(v4115), ((v4151 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139)))
   t92 = (v4170 & v4132)
   t93 = zext<?>(v4180)
   t94 = (v4181 << 0x3e)
   t95 = (v4172 - v3900)
   t96 = (v4190 + v4183)
   t97 = (v4198 - v4065)
   t98 = (v4216 + v4065)
   t99 = (v3900 + v4451)
  t100 = -(v4451)
  t101 = (v4708 ^ v4706)
  t102 = (v4710 * v4706)
  t103 = (v4721 >> 0x3c)
  t104 = (v4730 >> 0x20)
  t105 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t106 = (v4739 ^ v4717)
  t107 = (v4746 * v4706)
  t108 = (v4793 ^ v2954)
  t109 = (v4988 + v4804)
  t110 = (v4990 * v3205)
  t111 = (v5015 - v4998)
  t112 = (v5038 + v4998)
  t113 = (v5226 - v5233)
  t114 = (v5249 + v5241)
  t115 = (v5267 ^ v5263)
  t116 = (v5269 * v5263)
  t117 = (v5280 >> 0x3c)
  t118 = (v5289 >> 0x20)
  t119 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t120 = (v5298 ^ v5276)
  t121 = (v5313 * v5263)
  t122 = (v5326 ^ v5324)
  t123 = (v5330 * v5324)
  t124 = (v5341 >> 0x3c)
  t125 = (v5350 >> 0x20)
  t126 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
  t127 = (v5359 ^ v5337)
  t128 = (v5366 * v5324)
  t129 = (v5386 - v5305)
  t130 = (v5373 ^ v5320)
  t131 = (v5422 ^ v5415)
  t132 = concat(0x0, ((v5436 == 0) ? 0x1 : 0x0))
  t133 = (v5453 ^ v5451)
  t134 = (v5455 * v5451)
  t135 = (v5466 >> 0x3c)
  t136 = (v5475 >> 0x20)
  t137 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t138 = (v5484 ^ v5462)
  t139 = (v5502 * v5451)
  t140 = (v5509 ^ v5320)
  t141 = (v5520 ^ v5513)
  t142 = concat(0x0, ((v5534 == 0) ? 0x1 : 0x0))
  t143 = (v5529 | v5431)
  t144 = concat(0x0, ((v5554 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v5554 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v5567 ^ v5565)
  t147 = (v5569 * v5565)
  t148 = (v5580 >> 0x3c)
  t149 = (v5589 >> 0x20)
  t150 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t151 = (v5598 ^ v5576)
  t152 = (v5605 * v5565)
  t153 = (v5612 ^ v5320)
  t154 = concat(0x0, ((v5638 == 0) ? 0x1 : 0x0))
  t155 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5658)
  t157 = zext<?>(v5661)
  t158 = (v5684 ^ v5682)
  t159 = (v5686 * v5682)
  t160 = (v5697 >> 0x3c)
  t161 = (v5706 >> 0x20)
  t162 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
  t163 = (v5715 ^ v5693)
  t164 = (v5722 * v5682)
  t165 = (v5729 ^ v5320)
  t166 = (v5751 - v5305)
  t167 = (v5753 - v5413)
  t168 = (v5780 + v5772)
  t169 = (v5782 * v5669)
  t170 = (v5413 + v5894)
  t171 = (v5924 + v5305)
  t172 = (v5934 - v5926)
  t173 = (v6242 - v5305)
  t174 = (v6249 - v5413)
  t175 = (v6257 - v5894)
  t176 = (v6265 - v5957)
  t177 = (v6281 + v6273)
  t178 = (v5926 + v3302)
  t179 = (v6291 + v5957)
  t180 = (v6307 + v6299)
  t181 = (v6355 - v6362)
  t182 = (v6372 + v6364)
  t183 = (v6406 + v6362)
  t184 = (v6418 - v6410)
  t185 = (v6434 - v6410)
  t186 = (v6436 - v6430)
  t187 = (v6444 * v6452)
  t188 = (v6462 - v6410)
  t189 = (v6469 - v6430)
  t190 = (v6477 - v6458)
  t191 = (v6493 + v6485)
  t192 = (v6430 + v6410)
  t193 = (v6503 + v6458)
  t194 = (v6511 + v6526)
  t195 = (v6547 | v6540)
  t196 = (v6556 | v6549)
  t197 = -(v6565)
  t198 = (v6558 | v6519)
  t199 = (v6577 * v6569)
  t200 = (v6584 + v6565)
  t201 = (v6652 - v6646)
  t202 = (v6611 - v6646)
  t203 = (v6660 * v6452)
  t204 = (v6676 + v6684)
  t205 = (v6668 - v6684)
  t206 = (v6704 + v6688)
  t207 = (v6738 ^ v6755)
  t208 = (v6766 - v6757)
  t209 = (v6778 | v6452)
  t210 = (v6838 ^ v6755)
  t211 = (v6768 * v6869)
  t212 = (v6887 + v6757)
  t213 = (v6757 - v6846)
  t214 = (v6907 + v6846)
  t215 = (v6919 - v6911)
  t216 = (v6935 - v6911)
  t217 = (v6937 - v6931)
  t218 = (v6921 - v6931)
  t219 = (v6931 + v6911)
  t220 = (v6945 * v6452)
  t221 = (v6953 - v6969)
  t222 = (v6961 + v6969)
  t223 = (v6983 + v6991)
  t224 = (v7268 * v7276)
  t225 = (v7294 * v7276)
  t226 = concat(extract<63:8>(v7372), 0x1)
  t227 = (v7762 * v7276)
  t228 = (v7863 | v6973)
  t229 = (v7935 - v7933)
  t230 = (v7945 + v7937)
  t231 = (v7933 + v3302)
  t232 = (v7965 + v7963)
  t233 = (v7947 * v6973)
  t234 = (v7967 + v7975)
  t235 = (v7998 * v7809)
  t236 = (v8004 + v8000)
  t237 = (v8000 - v8014)
  t238 = (v8026 + v8018)
  t239 = (v8018 - v8036)
  t240 = (v8048 + v8040)
  t241 = (v8050 * v6973)
  t242 = (v8040 - v8058)
  t243 = (v8070 + v8062)
  t244 = (v8062 - v8080)
  t245 = (v8092 + v8084)
  t246 = (v8014 + v3283)
  t247 = (v8106 + v8036)
  t248 = (v8114 + v8058)
  t249 = (v8122 + v8080)
  t250 = (v8146 + v8138)
  t251 = (v8148 + v6332)
  t252 = (v8382 * v8380)
  t253 = (v8388 >> 0x20)
  t254 = (v8397 >> 0x3c)
  t255 = (v8390 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
  t256 = (v8384 ^ v8406)
  t257 = (v8446 * v8380)
  t258 = (v8453 ^ v8220)
  t259 = (v8508 * v8457)
  t260 = (v8525 ^ v8510)
  t261 = zext<?>(v8536)
  t262 = (v8546 * v8457)
  t263 = (v8552 ^ v8548)
  t264 = (((v8580 | v8584) == 1) ? v8498 : v8570)
  t265 = (((~(v8601) & ~(v8605)) == 1) ? v8554 : v8597)
  t266 = (v8609 * v8457)
  t267 = (v8615 ^ v8220)
  t268 = (v8628 ^ v8611)
  t269 = (v8642 * v8457)
  t270 = (v8648 - v8644)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2954)
  t356 = extract<55:48>(v2954)
  t357 = extract<47:40>(v2954)
  t358 = extract<39:32>(v2954)
  t359 = extract<31:24>(v2954)
  t360 = extract<23:16>(v2954)
  t361 = extract<15:8>(v2954)
  t362 = (v3183 - v3190)
  t363 = (extract<31:0>(v3202) & extract<31:0>(v3130))
  t364 = extract<63:56>(v3205)
  t365 = extract<55:48>(v3205)
  t366 = extract<47:40>(v3205)
  t367 = extract<39:32>(v3205)
  t368 = extract<31:24>(v3204)
  t369 = extract<23:16>(v3204)
  t370 = extract<15:8>(v3204)
  t371 = extract<63:56>(v3283)
  t372 = extract<55:48>(v3283)
  t373 = extract<47:40>(v3283)
  t374 = extract<39:32>(v3283)
  t375 = extract<31:24>(v3283)
  t376 = extract<23:16>(v3283)
  t377 = extract<15:8>(v3283)
  t378 = extract<63:56>(v3315)
  t379 = extract<55:48>(v3315)
  t380 = extract<47:40>(v3315)
  t381 = extract<39:32>(v3315)
  t382 = extract<31:24>(v3315)
  t383 = extract<23:16>(v3315)
  t384 = extract<15:8>(v3315)
  t385 = extract<63:56>(v3328)
  t386 = extract<55:48>(v3328)
  t387 = extract<47:40>(v3328)
  t388 = extract<39:32>(v3328)
  t389 = extract<31:24>(v3328)
  t390 = extract<23:16>(v3328)
  t391 = extract<15:8>(v3328)
  t392 = extract<63:56>(v3341)
  t393 = extract<55:48>(v3341)
  t394 = extract<47:40>(v3341)
  t395 = extract<39:32>(v3341)
  t396 = extract<31:24>(v3341)
  t397 = extract<23:16>(v3341)
  t398 = extract<15:8>(v3341)
  t399 = extract<63:56>(v3354)
  t400 = extract<55:48>(v3354)
  t401 = extract<47:40>(v3354)
  t402 = extract<39:32>(v3354)
  t403 = extract<31:24>(v3354)
  t404 = extract<23:16>(v3354)
  t405 = extract<15:8>(v3354)
  t406 = extract<63:56>(v3367)
  t407 = extract<55:48>(v3367)
  t408 = extract<47:40>(v3367)
  t409 = extract<39:32>(v3367)
  t410 = extract<31:24>(v3367)
  t411 = extract<23:16>(v3367)
  t412 = extract<15:8>(v3367)
  t413 = extract<63:56>(v3382)
  t414 = extract<55:48>(v3382)
  t415 = extract<47:40>(v3382)
  t416 = extract<39:32>(v3382)
  t417 = extract<31:24>(v3382)
  t418 = extract<23:16>(v3382)
  t419 = extract<15:8>(v3382)
  t420 = extract<63:56>(v3395)
  t421 = extract<55:48>(v3395)
  t422 = extract<47:40>(v3395)
  t423 = extract<39:32>(v3395)
  t424 = extract<31:24>(v3395)
  t425 = extract<23:16>(v3395)
  t426 = extract<15:8>(v3395)
  t427 = extract<63:56>(v3408)
  t428 = extract<55:48>(v3408)
  t429 = extract<47:40>(v3408)
  t430 = extract<39:32>(v3408)
  t431 = extract<31:24>(v3408)
  t432 = extract<23:16>(v3408)
  t433 = extract<15:8>(v3408)
  t434 = extract<63:56>(v3421)
  t435 = extract<55:48>(v3421)
  t436 = extract<47:40>(v3421)
  t437 = extract<39:32>(v3421)
  t438 = extract<31:24>(v3421)
  t439 = extract<23:16>(v3421)
  t440 = extract<15:8>(v3421)
  t441 = (v3860 - v3851)
  t442 = (extract<31:0>(v3869) + zext<?>(v3878))
  t443 = extract<31:0>(v3909)
  t444 = (v3911 & 0x3fffffff)
  t445 = extract<31:0>((0x8 + v2889))
  t446 = (v3922 & 0x3fffffff)
  t447 = extract<31:0>(v3939)
  t448 = (v3946 & 0x3fffffff)
  t449 = (v3927 - v3914)
  t450 = (extract<31:0>(v3939) + zext<?>(v3959))
  t451 = (v3965 & 0x3fffffff)
  t452 = (v3990 - v3949)
  t453 = (extract<7:0>(v4000) + zext<?>(v4009))
  t454 = zext<?>(v4036)
  t455 = (v3922 & 0x7fffffff)
  t456 = extract<63:56>(v3909)
  t457 = extract<55:48>(v3909)
  t458 = extract<47:40>(v3909)
  t459 = extract<39:32>(v3909)
  t460 = extract<31:24>(v3909)
  t461 = extract<23:16>(v3909)
  t462 = extract<15:8>(v3909)
  t463 = (v4069 - 0x8)
  t464 = (extract<31:0>(v4090) + extract<31:0>(v4112))
  t465 = (v4114 & 0x7fffffff)
  t466 = ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139))
  t467 = zext<?>(v4179)
  t468 = extract<63:56>(v4220)
  t469 = extract<55:48>(v4220)
  t470 = extract<47:40>(v4220)
  t471 = extract<39:32>(v4220)
  t472 = extract<31:24>(v4220)
  t473 = extract<23:16>(v4220)
  t474 = extract<15:8>(v4220)
  t475 = extract<63:56>(v4453)
  t476 = extract<55:48>(v4453)
  t477 = extract<47:40>(v4453)
  t478 = extract<39:32>(v4453)
  t479 = extract<31:24>(v4453)
  t480 = extract<23:16>(v4453)
  t481 = extract<15:8>(v4453)
  t482 = extract<63:56>(v4480)
  t483 = extract<55:48>(v4480)
  t484 = extract<47:40>(v4480)
  t485 = extract<39:32>(v4480)
  t486 = extract<31:24>(v4480)
  t487 = extract<23:16>(v4480)
  t488 = extract<15:8>(v4480)
  t489 = extract<63:56>(v4797)
  t490 = extract<55:48>(v4797)
  t491 = extract<47:40>(v4797)
  t492 = extract<39:32>(v4797)
  t493 = extract<31:24>(v4797)
  t494 = extract<23:16>(v4797)
  t495 = extract<15:8>(v4797)
  t496 = (v5616 - v5623)
  t497 = (((v5554 == 1) ? 0x1 : 0x0) & 0x1)
  t498 = zext<?>(v5657)
  t499 = (extract<31:0>(v5655) & v5658)
  t500 = extract<63:56>(v5662)
  t501 = extract<55:48>(v5662)
  t502 = extract<47:40>(v5662)
  t503 = extract<39:32>(v5662)
  t504 = extract<31:24>(v5661)
  t505 = extract<23:16>(v5661)
  t506 = extract<15:8>(v5661)
  t507 = extract<63:56>(v5733)
  t508 = extract<55:48>(v5733)
  t509 = extract<47:40>(v5733)
  t510 = extract<39:32>(v5733)
  t511 = extract<31:24>(v5733)
  t512 = extract<23:16>(v5733)
  t513 = extract<15:8>(v5733)
  t514 = extract<63:56>(v5413)
  t515 = extract<55:48>(v5413)
  t516 = extract<47:40>(v5413)
  t517 = extract<39:32>(v5413)
  t518 = extract<31:24>(v5413)
  t519 = extract<23:16>(v5413)
  t520 = extract<15:8>(v5413)
  t521 = extract<63:56>(v6332)
  t522 = extract<55:48>(v6332)
  t523 = extract<47:40>(v6332)
  t524 = extract<39:32>(v6332)
  t525 = extract<31:24>(v6332)
  t526 = extract<23:16>(v6332)
  t527 = extract<15:8>(v6332)
  t528 = extract<63:56>(v6588)
  t529 = extract<55:48>(v6588)
  t530 = extract<47:40>(v6588)
  t531 = extract<39:32>(v6588)
  t532 = extract<31:24>(v6588)
  t533 = extract<23:16>(v6588)
  t534 = extract<15:8>(v6588)
  t535 = extract<63:56>(v6708)
  t536 = extract<55:48>(v6708)
  t537 = extract<47:40>(v6708)
  t538 = extract<39:32>(v6708)
  t539 = extract<31:24>(v6708)
  t540 = extract<23:16>(v6708)
  t541 = extract<15:8>(v6708)
  t542 = extract<63:56>(v6785)
  t543 = extract<55:48>(v6785)
  t544 = extract<47:40>(v6785)
  t545 = extract<39:32>(v6785)
  t546 = extract<31:24>(v6785)
  t547 = extract<23:16>(v6785)
  t548 = extract<15:8>(v6785)
  t549 = extract<63:56>(v6869)
  t550 = extract<55:48>(v6869)
  t551 = extract<47:40>(v6869)
  t552 = extract<39:32>(v6869)
  t553 = extract<31:24>(v6869)
  t554 = extract<23:16>(v6869)
  t555 = extract<15:8>(v6869)
  t556 = extract<63:56>(v7335)
  t557 = extract<55:48>(v7335)
  t558 = extract<47:40>(v7335)
  t559 = extract<39:32>(v7335)
  t560 = extract<31:24>(v7335)
  t561 = extract<23:16>(v7335)
  t562 = extract<15:8>(v7335)
  t563 = extract<63:56>(v6530)
  t564 = extract<55:48>(v6530)
  t565 = extract<47:40>(v6530)
  t566 = extract<39:32>(v6530)
  t567 = extract<31:24>(v6530)
  t568 = extract<23:16>(v6530)
  t569 = extract<15:8>(v6530)
  t570 = extract<63:56>(v7359)
  t571 = extract<55:48>(v7359)
  t572 = extract<47:40>(v7359)
  t573 = extract<39:32>(v7359)
  t574 = extract<31:24>(v7359)
  t575 = extract<23:16>(v7359)
  t576 = extract<15:8>(v7359)
  t577 = extract<63:56>(v7372)
  t578 = extract<55:48>(v7372)
  t579 = extract<47:40>(v7372)
  t580 = extract<39:32>(v7372)
  t581 = extract<31:24>(v7372)
  t582 = extract<23:16>(v7372)
  t583 = extract<15:8>(v7372)
  t584 = extract<63:56>(v6891)
  t585 = extract<55:48>(v6891)
  t586 = extract<47:40>(v6891)
  t587 = extract<39:32>(v6891)
  t588 = extract<31:24>(v6891)
  t589 = extract<23:16>(v6891)
  t590 = extract<15:8>(v6891)
  t591 = extract<63:56>(v7282)
  t592 = extract<55:48>(v7282)
  t593 = extract<47:40>(v7282)
  t594 = extract<39:32>(v7282)
  t595 = extract<31:24>(v7282)
  t596 = extract<23:16>(v7282)
  t597 = extract<15:8>(v7282)
  t598 = extract<63:56>(v6995)
  t599 = extract<55:48>(v6995)
  t600 = extract<47:40>(v6995)
  t601 = extract<39:32>(v6995)
  t602 = extract<31:24>(v6995)
  t603 = extract<23:16>(v6995)
  t604 = extract<15:8>(v6995)
  t605 = extract<63:56>(v7314)
  t606 = extract<55:48>(v7314)
  t607 = extract<47:40>(v7314)
  t608 = extract<39:32>(v7314)
  t609 = extract<31:24>(v7314)
  t610 = extract<23:16>(v7314)
  t611 = extract<15:8>(v7314)
  t612 = extract<63:56>(v7774)
  t613 = extract<55:48>(v7774)
  t614 = extract<47:40>(v7774)
  t615 = extract<39:32>(v7774)
  t616 = extract<31:24>(v7774)
  t617 = extract<23:16>(v7774)
  t618 = extract<15:8>(v7774)
  t619 = extract<63:56>(v7979)
  t620 = extract<55:48>(v7979)
  t621 = extract<47:40>(v7979)
  t622 = extract<39:32>(v7979)
  t623 = extract<31:24>(v7979)
  t624 = extract<23:16>(v7979)
  t625 = extract<15:8>(v7979)
  t626 = extract<63:56>(v8214)
  t627 = extract<55:48>(v8214)
  t628 = extract<47:40>(v8214)
  t629 = extract<39:32>(v8214)
  t630 = extract<31:24>(v8214)
  t631 = extract<23:16>(v8214)
  t632 = extract<15:8>(v8214)
  t633 = extract<63:56>(v8218)
  t634 = extract<55:48>(v8218)
  t635 = extract<47:40>(v8218)
  t636 = extract<39:32>(v8218)
  t637 = extract<31:24>(v8218)
  t638 = extract<23:16>(v8218)
  t639 = extract<15:8>(v8218)
  t640 = extract<63:56>(v8238)
  t641 = extract<55:48>(v8238)
  t642 = extract<47:40>(v8238)
  t643 = extract<39:32>(v8238)
  t644 = extract<31:24>(v8238)
  t645 = extract<23:16>(v8238)
  t646 = extract<15:8>(v8238)
  t647 = extract<63:56>(v8234)
  t648 = extract<55:48>(v8234)
  t649 = extract<47:40>(v8234)
  t650 = extract<39:32>(v8234)
  t651 = extract<31:24>(v8234)
  t652 = extract<23:16>(v8234)
  t653 = extract<15:8>(v8234)
  t654 = extract<63:56>(v8192)
  t655 = extract<55:48>(v8192)
  t656 = extract<47:40>(v8192)
  t657 = extract<39:32>(v8192)
  t658 = extract<31:24>(v8192)
  t659 = extract<23:16>(v8192)
  t660 = extract<15:8>(v8192)
  t661 = extract<63:56>(v8248)
  t662 = extract<55:48>(v8248)
  t663 = extract<47:40>(v8248)
  t664 = extract<39:32>(v8248)
  t665 = extract<31:24>(v8248)
  t666 = extract<23:16>(v8248)
  t667 = extract<15:8>(v8248)
  t668 = extract<63:56>(v8226)
  t669 = extract<55:48>(v8226)
  t670 = extract<47:40>(v8226)
  t671 = extract<39:32>(v8226)
  t672 = extract<31:24>(v8226)
  t673 = extract<23:16>(v8226)
  t674 = extract<15:8>(v8226)
  t675 = extract<63:56>(v8376)
  t676 = extract<55:48>(v8376)
  t677 = extract<47:40>(v8376)
  t678 = extract<39:32>(v8376)
  t679 = extract<31:24>(v8376)
  t680 = extract<23:16>(v8376)
  t681 = extract<15:8>(v8376)
  t682 = extract<31:0>(v8527)
  t683 = -(v8498)
  t684 = extract<63:56>(v8498)
  t685 = extract<55:48>(v8498)
  t686 = extract<47:40>(v8498)
  t687 = extract<39:32>(v8498)
  t688 = extract<31:24>(v8498)
  t689 = extract<23:16>(v8498)
  t690 = extract<15:8>(v8498)
  t691 = -(v8563)
  t692 = extract<63:56>(v8220)
  t693 = extract<55:48>(v8220)
  t694 = extract<47:40>(v8220)
  t695 = extract<39:32>(v8220)
  t696 = extract<31:24>(v8220)
  t697 = extract<23:16>(v8220)
  t698 = extract<15:8>(v8220)
  t699 = extract<7:0>(v8644)
  t700 = (0x2 * extract<7:0>(v8644))
  t701 = (0x3 * extract<7:0>(v8644))
  t702 = (0x4 * extract<7:0>(v8644))
  t703 = (0x5 * extract<7:0>(v8644))
  t704 = (0x6 * extract<7:0>(v8644))
  t705 = (0x7 * extract<7:0>(v8644))
  t706 = (0x8 * extract<7:0>(v8644))
  t707 = (0x9 * extract<7:0>(v8644))
  t708 = (0xa * extract<7:0>(v8644))
  t709 = (0xb * extract<7:0>(v8644))
  t710 = (0xc * extract<7:0>(v8644))
  t711 = (0xd * extract<7:0>(v8644))
  t712 = (0xe * extract<7:0>(v8644))
  t713 = (0xf * extract<7:0>(v8644))
  t714 = (0x10 * extract<7:0>(v8644))
  t715 = (0x11 * extract<7:0>(v8644))
  t716 = (0x12 * extract<7:0>(v8644))
  t717 = (0x13 * extract<7:0>(v8644))
  t718 = (0x14 * extract<7:0>(v8644))
  t719 = (0x15 * extract<7:0>(v8644))
  t720 = (0x16 * extract<7:0>(v8644))
  t721 = (0x17 * extract<7:0>(v8644))
  t722 = (0x18 * extract<7:0>(v8644))
  t723 = (0x19 * extract<7:0>(v8644))
  t724 = (0x1a * extract<7:0>(v8644))
  t725 = (0x1b * extract<7:0>(v8644))
  t726 = (0x1c * extract<7:0>(v8644))
  t727 = (0x1d * extract<7:0>(v8644))
  t728 = (0x1e * extract<7:0>(v8644))
  t729 = (0x1f * extract<7:0>(v8644))
  t730 = (0x20 * extract<7:0>(v8644))
  t731 = (0x21 * extract<7:0>(v8644))
  t732 = (0x22 * extract<7:0>(v8644))
  t733 = (0x23 * extract<7:0>(v8644))
  t734 = (0x24 * extract<7:0>(v8644))
  t735 = (0x25 * extract<7:0>(v8644))
  t736 = (0x26 * extract<7:0>(v8644))
  t737 = (0x27 * extract<7:0>(v8644))
  t738 = (0x28 * extract<7:0>(v8644))
  t739 = (0x29 * extract<7:0>(v8644))
  t740 = (0x2a * extract<7:0>(v8644))
  t741 = (0x2b * extract<7:0>(v8644))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18006b4e9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d9d952: mov rbp, rsp
    rbp = v2770;

    // 0x180d9d964: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d9d973: mov rsi, rdx
    rsi = v2796;

    // 0x180d9d9a1: mov r13, rcx
    r13 = v2855;

    // 0x180d9d9ba: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180d9d9cc: setb bl
    rbx = t1;

    // 0x180d9d9dc: mov r8, r14
    r8 = v2889;

    // 0x180d9d9df: xor r8, rdi
    r8 = t2;

    // 0x180d9d9e2: imul r8, rdi
    r8 = t3;

    // 0x180d9d9e6: mov rcx, r8
    rcx = v2918;

    // 0x180d9d9e9: shr rcx, 0x3c
    rcx = t4;

    // 0x180d9d9ed: mov rax, r8
    rax = v2918;

    // 0x180d9d9f0: shr rax, 0x20
    rax = t5;

    // 0x180d9d9f4: shr rax, cl
    rax = t6;

    // 0x180d9d9f7: xor rax, r8
    rax = t7;

    // 0x180d9d9fa: imul rax, rdi
    rax = t8;

    // 0x180d9da08: mov r8, r14
    r8 = v2889;

    // 0x180d9da0b: xor r8, rdi
    r8 = t9;

    // 0x180d9da0e: imul r8, rdi
    r8 = t10;

    // 0x180d9da12: mov rcx, r8
    rcx = v2969;

    // 0x180d9da15: shr rcx, 0x3c
    rcx = t11;

    // 0x180d9da19: mov r9, r8
    r9 = v2969;

    // 0x180d9da1c: shr r9, 0x20
    r9 = t12;

    // 0x180d9da20: shr r9, cl
    r9 = t13;

    // 0x180d9da23: xor r9, r8
    r9 = t14;

    // 0x180d9da26: imul r9, rdi
    r9 = t15;

    // 0x180d9da2a: xor r9, rax
    r9 = t16;

    // 0x180d9da37: xor r8, r9
    r8 = t17;

    // 0x180d9da44: mov r9, r14
    r9 = v2889;

    // 0x180d9da47: xor r9, rdi
    r9 = t18;

    // 0x180d9da4a: imul r9, rdi
    r9 = t19;

    // 0x180d9da4e: mov rcx, r9
    rcx = v3036;

    // 0x180d9da51: shr rcx, 0x3c
    rcx = t20;

    // 0x180d9da55: mov r10, r9
    r10 = v3036;

    // 0x180d9da58: shr r10, 0x20
    r10 = t21;

    // 0x180d9da5c: shr r10, cl
    r10 = t22;

    // 0x180d9da5f: xor r10, r9
    r10 = t23;

    // 0x180d9da62: imul r10, rdi
    r10 = t24;

    // 0x180d9da66: xor r10, rax
    r10 = t25;

    // 0x180d9da77: xor rcx, r10
    rcx = t26;

    // 0x180d9da7a: or bl, r13b
    rbx = t27;

    // 0x180d9da80: imul rsi, rdi
    rsi = v2800;

    // 0x180d9da86: or rcx, r8
    rcx = t28;

    // 0x180d9da89: sete bl
    rbx = t29;

    // 0x180d9da96: mov r9, r14
    r9 = v2889;

    // 0x180d9da99: xor r9, r8
    r9 = t30;

    // 0x180d9da9c: imul r9, r8
    r9 = t31;

    // 0x180d9daa0: mov rcx, r9
    rcx = v3143;

    // 0x180d9daa3: shr rcx, 0x3c
    rcx = t32;

    // 0x180d9daa7: mov r10, r9
    r10 = v3143;

    // 0x180d9daaa: shr r10, 0x20
    r10 = t33;

    // 0x180d9daae: shr r10, cl
    r10 = t34;

    // 0x180d9dab1: xor r10, r9
    r10 = t35;

    // 0x180d9dab4: imul r10, r8
    r10 = t36;

    // 0x180d9dab8: xor r10, rax
    r10 = t37;

    // 0x180d9dacd: sete cl
    rcx = t38;

    // 0x180d9dad0: and ecx, ebx
    rcx = t39;

    // 0x180d9dad2: mov rbx, rcx
    rbx = v3205;

    // 0x180d9dae9: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180d9daf1: mov r10, r11
    r10 = v2792;

    // 0x180d9dafb: mov r9, r11
    r9 = v2792;

    // 0x180d9dafe: sub r9, r8
    r9 = t40;

    // 0x180d9db01: add rcx, r9
    rcx = t41;

    // 0x180d9db0e: add r11, rcx
    r11 = t42;

    // 0x180d9db1b: imul rcx, rbx
    rcx = t43;

    // 0x180d9db1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t44;

    // 0x180d9db2b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d9db36: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d9db42: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d9db4e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d9db5a: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d9db69: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d9db78: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d9db80: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d9db8f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180d9db9e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d9dbad: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180d9dbbc: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d9dbd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2876;

    // 0x180d9dbda: imul r11, rbx
    r11 = v3269;

    // 0x180d9dbde: mov r10, rdx
    r10 = v2796;

    // 0x180d9dbe1: sub r10, r8
    r10 = t45;

    // 0x180d9dbe4: mov rsi, r10
    rsi = v3468;

    // 0x180d9dbe7: sub rsi, r11
    rsi = t46;

    // 0x180d9dbea: add r11, r8
    r11 = t47;

    // 0x180d9dbed: mov rax, r13
    rax = v2857;

    // 0x180d9dbf4: imul rsi, r13
    rsi = v3478;

    // 0x180d9dc09: add r11, r9
    r11 = t48;

    // 0x180d9dc19: sub r11, rsi
    r11 = t49;

    // 0x180d9dc26: add r9, r11
    r9 = t50;

    // 0x180d9dc29: imul r9, rbx
    r9 = v3549;

    // 0x180d9dc2d: sub r10, rsi
    r10 = t51;

    // 0x180d9dc30: sub r10, r9
    r10 = t52;

    // 0x180d9dc3d: add r11, r10
    r11 = t53;

    // 0x180d9dc40: add rsi, r8
    rsi = t54;

    // 0x180d9dc43: add rsi, r9
    rsi = t55;

    // 0x180d9dc46: imul r11, rax
    r11 = v3579;

    // 0x180d9dc4a: add rsi, r11
    rsi = t56;

    // 0x180d9dc5a: mov r9, rcx
    r9 = v3380;

    // 0x180d9dc74: imul rax, rdi
    rax = v3655;

    // 0x180d9dc78: mov rcx, rax
    rcx = v3663;

    // 0x180d9dc9a: mov rdx, r10
    rdx = v3690;

    // 0x180d9dccb: imul rdi, rax
    rdi = v3717;

    // 0x180d9dd00: mov r8, r14
    r8 = v2889;

    // 0x180d9dd03: and r8, rax
    r8 = t57;

    // 0x180d9dd06: lea r9, [r14 + 8]
    r9 = t58;

    // 0x180d9dd0a: and r9, rax
    r9 = t59;

    // 0x180d9dd0d: mov r13, r14
    r13 = v2889;

    // 0x180d9dd10: shr r13, 0x23
    r13 = t60;

    // 0x180d9dd17: adc r13d, 0
    r13 = t61;

    // 0x180d9dd1b: shl r13, 0x23
    r13 = t62;

    // 0x180d9dd1f: or r13, r9
    r13 = t63;

    // 0x180d9dd28: mov rax, r14
    rax = v2889;

    // 0x180d9dd2b: mov ebx, eax
    rbx = t64;

    // 0x180d9dd2d: and ebx, r11d
    rbx = t65;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    r8 = t66;

    // 0x180d9dd34: mov r9d, r8d
    r9 = t66;

    // 0x180d9dd37: and r9d, r11d
    r9 = t67;

    // 0x180d9dd3f: mov r11, r14
    r11 = v2889;

    // 0x180d9dd42: shr r11, 0x1e
    r11 = t68;

    // 0x180d9dd46: mov r14d, r11d
    r14 = t69;

    // 0x180d9dd49: and r14d, edi
    r14 = t70;

    // 0x180d9dd4f: adc r11d, 0
    r11 = t71;

    // 0x180d9dd53: mov ebx, r11d
    rbx = t71;

    // 0x180d9dd56: shl r11, 0x1e
    r11 = t72;

    // 0x180d9dd5a: or r9, r11
    r9 = t73;

    // 0x180d9dd5d: and ebx, edi
    rbx = t74;

    // 0x180d9dd5f: mov r11, rax
    r11 = v3909;

    // 0x180d9dd62: shr r11, 0x3c
    r11 = t75;

    // 0x180d9dd77: adc r11b, 0
    r11 = t76;

    // 0x180d9dd85: and rsi, r9
    rsi = t77;

    // 0x180d9dd88: movzx r9d, r11b
    r9 = t78;

    // 0x180d9dd8c: shl r9, 0x3c
    r9 = t79;

    // 0x180d9dd90: sub rsi, r13
    rsi = t80;

    // 0x180d9dd93: add rsi, r9
    rsi = t81;

    // 0x180d9dd96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2876;

    // 0x180d9dd9a: imul rsi, rcx
    rsi = v4055;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    r8 = t82;

    // 0x180d9dda9: mov r9, rax
    r9 = v3909;

    // 0x180d9ddac: shr r9, 0x1f
    r9 = t83;

    // 0x180d9ddb6: setb bl
    rbx = t84;

    // 0x180d9ddb9: add r9d, ebx
    r9 = t85;

    // 0x180d9ddbc: mov r11, r9
    r11 = v4115;

    // 0x180d9ddbf: shl r11, 0x1f
    r11 = t86;

    // 0x180d9ddc3: or r8, r11
    r8 = t87;

    // 0x180d9ddc6: shr rax, 0x3e
    rax = t88;

    // 0x180d9ddd1: sete r9b
    r9 = t89;

    // 0x180d9ddd5: and bl, r9b
    rbx = t90;

    // 0x180d9ddd8: add bl, al
    rbx = t91;

    // 0x180d9dde4: and rax, r8
    rax = t92;

    // 0x180d9dde7: movzx r8d, bl
    r8 = t93;

    // 0x180d9ddeb: shl r8, 0x3e
    r8 = t94;

    // 0x180d9ddef: sub rax, r13
    rax = t95;

    // 0x180d9ddf2: add rax, r8
    rax = t96;

    // 0x180d9ddf5: sub rax, rsi
    rax = t97;

    // 0x180d9ddf8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2857;

    // 0x180d9ddfc: imul rax, r14
    rax = v4206;

    // 0x180d9de00: add rax, rsi
    rax = t98;

    // 0x180d9de35: mov rbx, rcx
    rbx = v4063;

    // 0x180d9de38: imul r11, rcx
    r11 = v4278;

    // 0x180d9de5c: imul r8, r14
    r8 = v4319;

    // 0x180d9de80: mov r15, qword ptr [rbp - 0x38]
    r15 = v3380;

    // 0x180d9de8a: mov rax, qword ptr [rbp - 0x58]
    rax = v3686;

    // 0x180d9de8e: imul r9, rax
    r9 = v4358;

    // 0x180d9de99: mov r9, qword ptr [rbp - 0x80]
    r9 = v3511;

    // 0x180d9de9d: mov r8, r9
    r8 = v4409;

    // 0x180d9deb0: mov r11, rdi
    r11 = v4017;

    // 0x180d9deb3: mov rsi, rdi
    rsi = v4017;

    // 0x180d9deb6: sub rsi, r9
    rsi = v4432;

    // 0x180d9deb9: mov rdi, r9
    rdi = v4409;

    // 0x180d9debf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4220;

    // 0x180d9dec3: add r13, rcx
    r13 = t99;

    // 0x180d9deca: neg rcx
    rcx = t100;

    // 0x180d9decd: imul rcx, rax
    rcx = v4472;

    // 0x180d9ded5: mov r13, rax
    r13 = v4384;

    // 0x180d9ded8: mov rax, r11
    rax = v4430;

    // 0x180d9def6: or rax, rsi
    rax = v4444;

    // 0x180d9def9: mov rsi, rax
    rsi = v4560;

    // 0x180d9df06: sub r10, rax
    r10 = v4580;

    // 0x180d9df1d: sub r12, rsi
    r12 = v3746;

    // 0x180d9df20: imul r12, rbx
    r12 = v4617;

    // 0x180d9df24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x180d9df2b: sub rcx, rsi
    rcx = v4629;

    // 0x180d9df34: add rsi, r12
    rsi = v4625;

    // 0x180d9df37: imul rcx, r14
    rcx = v4639;

    // 0x180d9df41: imul rax, r13
    rax = v4675;

    // 0x180d9df59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3909;

    // 0x180d9df5d: xor rdi, rsi
    rdi = t101;

    // 0x180d9df60: imul rdi, rsi
    rdi = t102;

    // 0x180d9df64: mov rcx, rdi
    rcx = v4717;

    // 0x180d9df67: shr rcx, 0x3c
    rcx = t103;

    // 0x180d9df6b: mov rax, rdi
    rax = v4717;

    // 0x180d9df6e: shr rax, 0x20
    rax = t104;

    // 0x180d9df72: shr rax, cl
    rax = t105;

    // 0x180d9df75: xor rax, rdi
    rax = t106;

    // 0x180d9df82: mov r9, r11
    r9 = v4430;

    // 0x180d9df85: xor r9, r8
    r9 = v4753;

    // 0x180d9df8c: mov rcx, r9
    rcx = v4764;

    // 0x180d9df93: mov rdi, r9
    rdi = v4764;

    // 0x180d9df9d: imul rax, rsi
    rax = t107;

    // 0x180d9dfa1: xor rax, qword ptr [rbp - 0x40]
    rax = t108;

    // 0x180d9dfa5: mov r10, rax
    r10 = v4797;

    // 0x180d9dfc0: mov r8, r11
    r8 = v4430;

    // 0x180d9dfc3: xor r8, rsi
    r8 = v4828;

    // 0x180d9dfca: mov rcx, r8
    rcx = v4839;

    // 0x180d9dfd1: mov rax, r8
    rax = v4839;

    // 0x180d9dfef: mov r8, r11
    r8 = v4430;

    // 0x180d9dff2: xor r8, rsi
    r8 = v4886;

    // 0x180d9dff9: mov rcx, r8
    rcx = v4897;

    // 0x180d9e000: mov r9, r8
    r9 = v4897;

    // 0x180d9e017: mov r15, rcx
    r15 = v4928;

    // 0x180d9e038: mov r8, rcx
    r8 = v4968;

    // 0x180d9e04c: add rdi, r10
    rdi = t109;

    // 0x180d9e04f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t110;

    // 0x180d9e057: mov r9, rbx
    r9 = v4286;

    // 0x180d9e05d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x180d9e06d: sub rsi, rdi
    rsi = t111;

    // 0x180d9e077: imul rsi, rcx
    rsi = v5017;

    // 0x180d9e07b: mov rcx, r15
    rcx = v4935;

    // 0x180d9e092: mov r10, r11
    r10 = v4430;

    // 0x180d9e09c: xor r10, r9
    r10 = v5060;

    // 0x180d9e0a3: mov rcx, r10
    rcx = v5082;

    // 0x180d9e0aa: mov r12, r10
    r12 = v5082;

    // 0x180d9e0e3: mov r10, r9
    r10 = v5155;

    // 0x180d9e0f4: mov r9, r11
    r9 = v4430;

    // 0x180d9e0f7: xor r9, r8
    r9 = v5175;

    // 0x180d9e0fe: mov rcx, r9
    rcx = v5186;

    // 0x180d9e105: mov r12, r9
    r12 = v5186;

    // 0x180d9e119: add rsi, rdi
    rsi = t112;

    // 0x180d9e11c: sub r12, rsi
    r12 = t113;

    // 0x180d9e129: add r15, r12
    r15 = t114;

    // 0x180d9e13a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3408;

    // 0x180d9e141: mov r8, r9
    r8 = v5265;

    // 0x180d9e144: xor r8, rdi
    r8 = t115;

    // 0x180d9e147: imul r8, rdi
    r8 = t116;

    // 0x180d9e14b: mov rcx, r8
    rcx = v5276;

    // 0x180d9e14e: shr rcx, 0x3c
    rcx = t117;

    // 0x180d9e152: mov rax, r8
    rax = v5276;

    // 0x180d9e155: shr rax, 0x20
    rax = t118;

    // 0x180d9e159: shr rax, cl
    rax = t119;

    // 0x180d9e15c: add r15, rsi
    r15 = v5233;

    // 0x180d9e15f: xor rax, r8
    rax = t120;

    // 0x180d9e162: imul rax, rdi
    rax = t121;

    // 0x180d9e170: mov rdi, r9
    rdi = v5265;

    // 0x180d9e173: mov r11, r9
    r11 = v5265;

    // 0x180d9e176: xor rdi, rsi
    rdi = t122;

    // 0x180d9e179: imul rdi, rsi
    rdi = t123;

    // 0x180d9e17d: mov rcx, rdi
    rcx = v5337;

    // 0x180d9e180: shr rcx, 0x3c
    rcx = t124;

    // 0x180d9e184: mov r8, rdi
    r8 = v5337;

    // 0x180d9e187: shr r8, 0x20
    r8 = t125;

    // 0x180d9e18b: shr r8, cl
    r8 = t126;

    // 0x180d9e18e: xor r8, rdi
    r8 = t127;

    // 0x180d9e191: imul r8, rsi
    r8 = t128;

    // 0x180d9e1a4: sub rsi, r15
    rsi = t129;

    // 0x180d9e1b1: imul rsi, rcx
    rsi = v5388;

    // 0x180d9e1b5: mov r12, rsi
    r12 = v5409;

    // 0x180d9e1b8: xor r8, rax
    r8 = t130;

    // 0x180d9e1c7: xor rsi, r8
    rsi = t131;

    // 0x180d9e1ca: setne cl
    rcx = t132;

    // 0x180d9e1db: mov r8, r9
    r8 = v5265;

    // 0x180d9e1de: xor r8, rdi
    r8 = t133;

    // 0x180d9e1e1: imul r8, rdi
    r8 = t134;

    // 0x180d9e1e5: mov rcx, r8
    rcx = v5462;

    // 0x180d9e1e8: shr rcx, 0x3c
    rcx = t135;

    // 0x180d9e1ec: mov r9, r8
    r9 = v5462;

    // 0x180d9e1ef: shr r9, 0x20
    r9 = t136;

    // 0x180d9e1f3: shr r9, cl
    r9 = t137;

    // 0x180d9e1f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3765;

    // 0x180d9e1fa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3780;

    // 0x180d9e202: xor r9, r8
    r9 = t138;

    // 0x180d9e205: imul r9, rdi
    r9 = t139;

    // 0x180d9e209: xor r9, rax
    r9 = t140;

    // 0x180d9e218: xor rcx, r9
    rcx = t141;

    // 0x180d9e21b: setne dl
    rdx = t142;

    // 0x180d9e225: or rcx, rsi
    rcx = t143;

    // 0x180d9e228: sete dl
    rdx = t144;

    // 0x180d9e22b: and dl, r14b
    rdx = t145;

    // 0x180d9e238: mov rdi, r11
    rdi = v5328;

    // 0x180d9e23b: xor rdi, rsi
    rdi = t146;

    // 0x180d9e23e: imul rdi, rsi
    rdi = t147;

    // 0x180d9e242: mov rcx, rdi
    rcx = v5576;

    // 0x180d9e245: shr rcx, 0x3c
    rcx = t148;

    // 0x180d9e249: mov r8, rdi
    r8 = v5576;

    // 0x180d9e24c: shr r8, 0x20
    r8 = t149;

    // 0x180d9e250: shr r8, cl
    r8 = t150;

    // 0x180d9e253: xor r8, rdi
    r8 = t151;

    // 0x180d9e256: imul r8, rsi
    r8 = t152;

    // 0x180d9e25a: xor r8, rax
    r8 = t153;

    // 0x180d9e26c: setne sil
    rsi = t154;

    // 0x180d9e27c: sete sil
    rsi = t155;

    // 0x180d9e280: movzx ecx, dl
    rcx = t156;

    // 0x180d9e283: and esi, ecx
    rsi = t157;

    // 0x180d9e285: mov r9, rsi
    r9 = v5662;

    // 0x180d9e299: mov rsi, r11
    rsi = v5328;

    // 0x180d9e29c: xor rsi, rdx
    rsi = t158;

    // 0x180d9e29f: imul rsi, rdx
    rsi = t159;

    // 0x180d9e2a3: mov rcx, rsi
    rcx = v5693;

    // 0x180d9e2a6: shr rcx, 0x3c
    rcx = t160;

    // 0x180d9e2aa: mov rdi, rsi
    rdi = v5693;

    // 0x180d9e2ad: shr rdi, 0x20
    rdi = t161;

    // 0x180d9e2b1: shr rdi, cl
    rdi = t162;

    // 0x180d9e2b4: xor rdi, rsi
    rdi = t163;

    // 0x180d9e2b7: imul rdi, rdx
    rdi = t164;

    // 0x180d9e2bb: xor rdi, rax
    rdi = t165;

    // 0x180d9e2c2: mov rax, rdi
    rax = v5733;

    // 0x180d9e2c5: sub rax, r15
    rax = t166;

    // 0x180d9e2cf: sub rax, r12
    rax = t167;

    // 0x180d9e2dc: add r11, rax
    r11 = t168;

    // 0x180d9e2e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3434;

    // 0x180d9e2f0: mov rsi, r14
    rsi = v5792;

    // 0x180d9e2f3: xor rsi, rax
    rsi = v5790;

    // 0x180d9e2fa: mov rcx, rsi
    rcx = v5803;

    // 0x180d9e301: mov rdx, rsi
    rdx = v5803;

    // 0x180d9e318: mov r8, r14
    r8 = v5792;

    // 0x180d9e31b: xor r8, rsi
    r8 = v5839;

    // 0x180d9e322: mov rcx, r8
    rcx = v5850;

    // 0x180d9e329: mov rdi, r8
    rdi = v5850;

    // 0x180d9e33e: imul r11, r9
    r11 = t169;

    // 0x180d9e342: mov rsi, rbx
    rsi = v5006;

    // 0x180d9e34c: mov r10, r13
    r10 = v4495;

    // 0x180d9e355: lea r8, [r12 + r11]
    r8 = t170;

    // 0x180d9e359: add r8, r15
    r8 = t171;

    // 0x180d9e366: sub r9, r8
    r9 = t172;

    // 0x180d9e370: imul r9, rax
    r9 = v5936;

    // 0x180d9e397: mov rax, r14
    rax = v5792;

    // 0x180d9e39a: xor rax, r10
    rax = v5994;

    // 0x180d9e3a1: mov rcx, rax
    rcx = v6005;

    // 0x180d9e3a8: mov rdi, rax
    rdi = v6005;

    // 0x180d9e3cb: mov rax, qword ptr [rbp - 0x60]
    rax = v4453;

    // 0x180d9e3cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4480;

    // 0x180d9e3e8: mov rdi, r14
    rdi = v5792;

    // 0x180d9e3eb: mov rax, r14
    rax = v5792;

    // 0x180d9e3ee: xor rax, r10
    rax = v6088;

    // 0x180d9e3f5: mov rcx, rax
    rcx = v6101;

    // 0x180d9e3fc: mov r14, rax
    r14 = v6101;

    // 0x180d9e410: mov r12, qword ptr [rbp - 0x30]
    r12 = v4390;

    // 0x180d9e414: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4687;

    // 0x180d9e450: xor rdi, rax
    rdi = v6193;

    // 0x180d9e457: mov rcx, rdi
    rcx = v6202;

    // 0x180d9e45e: mov r10, rdi
    r10 = v6202;

    // 0x180d9e472: sub r10, r15
    r10 = t173;

    // 0x180d9e475: sub r10, qword ptr [rbp - 0xc0]
    r10 = t174;

    // 0x180d9e47c: sub r10, r11
    r10 = t175;

    // 0x180d9e47f: sub r10, r9
    r10 = t176;

    // 0x180d9e48c: add rax, r10
    rax = t177;

    // 0x180d9e48f: add r8, qword ptr [rbp - 0xb8]
    r8 = t178;

    // 0x180d9e496: add r8, r9
    r8 = t179;

    // 0x180d9e4a3: add rcx, r8
    rcx = t180;

    // 0x180d9e4ae: add rcx, rax
    rcx = v6309;

    // 0x180d9e4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x180d9e4c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3909;

    // 0x180d9e4ca: sub rcx, r9
    rcx = t181;

    // 0x180d9e4d7: add rax, rcx
    rax = t182;

    // 0x180d9e4da: mov r10, qword ptr [rbp - 0x38]
    r10 = v5155;

    // 0x180d9e4de: mov rcx, r10
    rcx = v6382;

    // 0x180d9e4e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5025;

    // 0x180d9e4e5: or rcx, rsi
    rcx = v6386;

    // 0x180d9e4ec: imul rax, rcx
    rax = v6374;

    // 0x180d9e4f0: add rax, r9
    rax = t183;

    // 0x180d9e4f3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3421;

    // 0x180d9e4fa: sub r14, rax
    r14 = t184;

    // 0x180d9e4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5396;

    // 0x180d9e504: imul r14, rdi
    r14 = v6420;

    // 0x180d9e508: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3315;

    // 0x180d9e50f: sub rcx, rax
    rcx = t185;

    // 0x180d9e512: sub rcx, r14
    rcx = t186;

    // 0x180d9e515: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5662;

    // 0x180d9e51c: imul rcx, r11
    rcx = t187;

    // 0x180d9e520: mov rdx, rcx
    rdx = v6454;

    // 0x180d9e530: sub rcx, rax
    rcx = t188;

    // 0x180d9e533: sub rcx, r14
    rcx = t189;

    // 0x180d9e536: sub rcx, rdx
    rcx = t190;

    // 0x180d9e543: add r8, rcx
    r8 = t191;

    // 0x180d9e546: add r14, rax
    r14 = t192;

    // 0x180d9e549: add r14, rdx
    r14 = t193;

    // 0x180d9e54c: or r12, qword ptr [rbp - 0x48]
    r12 = v5944;

    // 0x180d9e550: imul r8, r12
    r8 = v6495;

    // 0x180d9e554: add r14, r8
    r14 = t194;

    // 0x180d9e557: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5640;

    // 0x180d9e55e: or rcx, qword ptr [rbp - 0x78]
    rcx = v6538;

    // 0x180d9e562: mov rax, qword ptr [rbp - 0xd8]
    rax = v5536;

    // 0x180d9e569: or rax, rcx
    rax = t195;

    // 0x180d9e56c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5438;

    // 0x180d9e570: or rcx, rax
    rcx = t196;

    // 0x180d9e573: mov rax, qword ptr [rbp - 0x118]
    rax = v3328;

    // 0x180d9e57a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6073;

    // 0x180d9e57e: sub rdx, rax
    rdx = t197;

    // 0x180d9e581: or rcx, r12
    rcx = t198;

    // 0x180d9e584: imul rcx, rdx
    rcx = t199;

    // 0x180d9e588: add rcx, rax
    rcx = t200;

    // 0x180d9e58f: mov rcx, r9
    rcx = v6362;

    // 0x180d9e592: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3511;

    // 0x180d9e596: sub rcx, rdx
    rcx = v6607;

    // 0x180d9e599: mov rax, r10
    rax = v6382;

    // 0x180d9e59c: or rax, rdi
    rax = v6428;

    // 0x180d9e5a6: imul rax, rcx
    rax = v6611;

    // 0x180d9e5aa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3341;

    // 0x180d9e5ae: sub rsi, rdx
    rsi = v6650;

    // 0x180d9e5b1: sub rsi, rax
    rsi = t201;

    // 0x180d9e5b4: sub rcx, rax
    rcx = t202;

    // 0x180d9e5b7: add rax, rdx
    rax = v6646;

    // 0x180d9e5ba: imul rsi, r11
    rsi = t203;

    // 0x180d9e5be: add rax, rsi
    rax = t204;

    // 0x180d9e5c1: sub rcx, rsi
    rcx = t205;

    // 0x180d9e5c4: imul rcx, r12
    rcx = v6696;

    // 0x180d9e5c8: add rcx, rax
    rcx = t206;

    // 0x180d9e5e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v5131;

    // 0x180d9e5f7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3408;

    // 0x180d9e5fe: xor rcx, r10
    rcx = t207;

    // 0x180d9e601: mov r13, qword ptr [rbp - 0x130]
    r13 = v3354;

    // 0x180d9e608: mov r15, r13
    r15 = v6764;

    // 0x180d9e60b: sub r15, rcx
    r15 = t208;

    // 0x180d9e60e: mov rsi, r12
    rsi = v6519;

    // 0x180d9e614: or rsi, r11
    rsi = t209;

    // 0x180d9e64b: xor r9, r10
    r9 = t210;

    // 0x180d9e655: or rax, rsi
    rax = v6785;

    // 0x180d9e65c: imul r15, rax
    r15 = t211;

    // 0x180d9e660: add r15, rcx
    r15 = t212;

    // 0x180d9e663: sub rcx, r9
    rcx = t213;

    // 0x180d9e666: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6899;

    // 0x180d9e66b: add rcx, r9
    rcx = t214;

    // 0x180d9e66e: mov rax, r13
    rax = v6764;

    // 0x180d9e671: sub rax, rcx
    rax = t215;

    // 0x180d9e674: mov rdx, rax
    rdx = v6921;

    // 0x180d9e677: imul rdx, rdi
    rdx = v6929;

    // 0x180d9e67b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3382;

    // 0x180d9e682: sub rsi, rcx
    rsi = t216;

    // 0x180d9e685: sub rsi, rdx
    rsi = t217;

    // 0x180d9e688: sub rax, rdx
    rax = t218;

    // 0x180d9e68b: add rdx, rcx
    rdx = t219;

    // 0x180d9e68e: imul rsi, r11
    rsi = t220;

    // 0x180d9e692: mov r13, r11
    r13 = v6452;

    // 0x180d9e695: sub rax, rsi
    rax = t221;

    // 0x180d9e698: add rdx, rsi
    rdx = t222;

    // 0x180d9e69b: imul rax, r12
    rax = v6975;

    // 0x180d9e69f: add rdx, rax
    rdx = t223;

    // 0x180d9e6ac: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4430;

    // 0x180d9e6b3: mov rbx, rsi
    rbx = v7005;

    // 0x180d9e6b6: xor rbx, r9
    rbx = v7003;

    // 0x180d9e6bd: mov rcx, rbx
    rcx = v7016;

    // 0x180d9e6c4: mov r10, rbx
    r10 = v7016;

    // 0x180d9e6cb: shr r10, cl
    r10 = v7031;

    // 0x180d9e6d8: mov r8, rsi
    r8 = v7005;

    // 0x180d9e6db: xor r8, r11
    r8 = v7045;

    // 0x180d9e6e2: mov rcx, r8
    rcx = v7056;

    // 0x180d9e6e9: mov rax, r8
    rax = v7056;

    // 0x180d9e71b: mov r10, rsi
    r10 = v7005;

    // 0x180d9e71e: xor r10, r8
    r10 = v7123;

    // 0x180d9e725: mov rcx, r10
    rcx = v7134;

    // 0x180d9e72c: mov r11, r10
    r11 = v7134;

    // 0x180d9e757: mov r10, rsi
    r10 = v7005;

    // 0x180d9e75a: xor r10, r8
    r10 = v7190;

    // 0x180d9e761: mov rcx, r10
    rcx = v7201;

    // 0x180d9e768: mov r11, r10
    r11 = v7201;

    // 0x180d9e78c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3367;

    // 0x180d9e793: mov r9, rsi
    r9 = v7005;

    // 0x180d9e796: sub rcx, rsi
    rcx = v7264;

    // 0x180d9e799: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6869;

    // 0x180d9e79d: imul rcx, rdi
    rcx = t224;

    // 0x180d9e7a1: add rcx, rsi
    rcx = v7278;

    // 0x180d9e7a4: mov r11, qword ptr [rbp - 0x148]
    r11 = v3447;

    // 0x180d9e7ab: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3395;

    // 0x180d9e7b2: sub rsi, r11
    rsi = v7292;

    // 0x180d9e7b5: imul rsi, rdi
    rsi = t225;

    // 0x180d9e7b9: add rsi, r11
    rsi = v7302;

    // 0x180d9e7bc: mov r8, rsi
    r8 = v7306;

    // 0x180d9e7bf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x180d9e7c6: sub rsi, r11
    rsi = v7316;

    // 0x180d9e7cc: mov r10, qword ptr [rbp - 0x140]
    r10 = v2673;

    // 0x180d9e7d3: mov rax, qword ptr [rbp - 0x18]
    rax = v6332;

    // 0x180d9e7de: mov rax, qword ptr [rbp - 0x10]
    rax = v6588;

    // 0x180d9e7e6: mov rax, qword ptr [rbp - 0x50]
    rax = v6708;

    // 0x180d9e80d: setne al
    rax = t226;

    // 0x180d9e815: mov rcx, r9
    rcx = v7266;

    // 0x180d9e821: mov r8, r9
    r8 = v7266;

    // 0x180d9e82e: mov r14, rcx
    r14 = v7433;

    // 0x180d9e89f: imul rcx, rsi
    rcx = v7318;

    // 0x180d9e8a3: imul rax, rsi
    rax = v7318;

    // 0x180d9e8af: add r11, rcx
    r11 = v7681;

    // 0x180d9e8b5: add r11, rax
    r11 = v7701;

    // 0x180d9e8b8: sub rsi, rax
    rsi = v7709;

    // 0x180d9e8c0: add rsi, r11
    rsi = v7717;

    // 0x180d9e8ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v3511;

    // 0x180d9e8d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3421;

    // 0x180d9e8d8: sub rcx, rax
    rcx = v7760;

    // 0x180d9e8db: imul rcx, rdi
    rcx = t227;

    // 0x180d9e8df: add rcx, rax
    rcx = v7770;

    // 0x180d9e8e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3434;

    // 0x180d9e8f0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4560;

    // 0x180d9e8f7: sub rcx, rsi
    rcx = v7793;

    // 0x180d9e8fa: mov rax, rcx
    rax = v7797;

    // 0x180d9e8fd: mov rdi, rcx
    rdi = v7797;

    // 0x180d9e900: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3205;

    // 0x180d9e90b: mov rcx, r8
    rcx = v7756;

    // 0x180d9e90e: sub rcx, rsi
    rcx = v7815;

    // 0x180d9e911: sub rcx, rax
    rcx = v7817;

    // 0x180d9e919: mov r8, rcx
    r8 = v7833;

    // 0x180d9e91c: add rcx, rax
    rcx = v7811;

    // 0x180d9e91f: add rsi, rcx
    rsi = v7839;

    // 0x180d9e922: sub rdi, rcx
    rdi = v7807;

    // 0x180d9e925: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5396;

    // 0x180d9e92c: or rcx, r13
    rcx = t228;

    // 0x180d9e933: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4598;

    // 0x180d9e93a: sub rcx, rax
    rcx = v7876;

    // 0x180d9e93d: sub rcx, r8
    rcx = v7878;

    // 0x180d9e940: add rsi, rdi
    rsi = v7872;

    // 0x180d9e943: sub rcx, rdi
    rcx = v7886;

    // 0x180d9e946: imul rcx, r12
    rcx = v7902;

    // 0x180d9e94a: add rcx, rsi
    rcx = v7910;

    // 0x180d9e954: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4797;

    // 0x180d9e95b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5733;

    // 0x180d9e95f: sub rsi, rcx
    rsi = t229;

    // 0x180d9e96c: add rax, rsi
    rax = t230;

    // 0x180d9e96f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t231;

    // 0x180d9e976: mov rsi, rcx
    rsi = v7955;

    // 0x180d9e983: add rcx, rsi
    rcx = t232;

    // 0x180d9e986: imul rax, r13
    rax = t233;

    // 0x180d9e98a: add rcx, rax
    rcx = t234;

    // 0x180d9e99e: imul rcx, rdx
    rcx = t235;

    // 0x180d9e9ac: add rax, rcx
    rax = t236;

    // 0x180d9e9af: imul rax, qword ptr [rbp - 0x40]
    rax = v8006;

    // 0x180d9e9b4: sub rcx, rax
    rcx = t237;

    // 0x180d9e9c1: add rdx, rcx
    rdx = t238;

    // 0x180d9e9c4: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8028;

    // 0x180d9e9c9: sub rcx, rdx
    rcx = t239;

    // 0x180d9e9d6: add rsi, rcx
    rsi = t240;

    // 0x180d9e9d9: imul rsi, r13
    rsi = t241;

    // 0x180d9e9dd: sub rcx, rsi
    rcx = t242;

    // 0x180d9e9ea: add rdi, rcx
    rdi = t243;

    // 0x180d9e9ed: imul rdi, qword ptr [rbp - 0x48]
    rdi = v8072;

    // 0x180d9e9f2: sub rcx, rdi
    rcx = t244;

    // 0x180d9e9ff: add r8, rcx
    r8 = t245;

    // 0x180d9ea07: add rax, qword ptr [rbp - 0x160]
    rax = t246;

    // 0x180d9ea0e: add rax, rdx
    rax = t247;

    // 0x180d9ea11: add rax, rsi
    rax = t248;

    // 0x180d9ea14: add rax, rdi
    rax = t249;

    // 0x180d9ea17: add rax, r8
    rax = v8130;

    // 0x180d9ea24: add rcx, rax
    rcx = t250;

    // 0x180d9ea27: add rcx, qword ptr [rbp - 0x18]
    rcx = t251;

    // 0x180d9ea2b: mov r12, r10
    r12 = v7333;

    // 0x180d9ea35: pop rbp
    rbp = v2057;

    // 0x1803f64a7: mov rsp, r12
    rsp = v8164;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6530;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7359;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7372;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6891;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7282;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6995;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7314;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7737;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7774;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7914;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v8198;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8208;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8206;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8220;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t252;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8384;

    // 0x18006d501: shr r8, 0x20
    r8 = t253;

    // 0x18006d505: mov rcx, rdi
    rcx = v8384;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t254;

    // 0x18006d50c: shr r8, cl
    r8 = t255;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v6134;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8425;

    // 0x18006d52d: sub rcx, r15
    rcx = v8427;

    // 0x18006d539: xor rdi, r8
    rdi = t256;

    // 0x18006d53c: imul rdi, rdx
    rdi = t257;

    // 0x18006d540: xor rdi, r9
    rdi = t258;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8423;

    // 0x18006d54f: sub rcx, r12
    rcx = v8477;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v8374;

    // 0x18006d55b: sub rax, r12
    rax = v8425;

    // 0x18006d568: imul rcx, rdi
    rcx = t259;

    // 0x18006d57b: xor r13, rcx
    r13 = t260;

    // 0x18006d57e: mov rbp, rax
    rbp = v8500;

    // 0x18006d581: mov ecx, r13d
    rcx = t261;

    // 0x18006d591: imul rcx, rdi
    rcx = t262;

    // 0x18006d59f: xor rdx, rcx
    rdx = t263;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8554;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8561;

    // 0x18006d5a8: add rbp, rax
    rbp = v8500;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t264;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t265;

    // 0x18006d5c8: imul rax, rdi
    rax = t266;

    // 0x18006d5db: xor rcx, r9
    rcx = t267;

    // 0x18006d5de: xor rcx, rax
    rcx = t268;

    // 0x18006d5eb: imul rax, rdi
    rax = t269;

    // 0x18006d5f6: sub r8, rax
    r8 = t270;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8607;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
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
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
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
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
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
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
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
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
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
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803907a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18006b4fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18006b50b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d9d951: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d9d985: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3e28c2069bd56301;

    // 0x180d9d98b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2825;

    // 0x180d9d99b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3e28c2069bd56302;

    // 0x180d9d9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x644e8c4e3523cd6e;

    // 0x180d9d9b6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x180d9d9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x644e8c4e3523cd6d;

    // 0x180d9d9cf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d9da69: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t355;
    *(uint8_t*)0x7fff001fedf6 = t356;
    *(uint8_t*)0x7fff001fedf5 = t357;
    *(uint8_t*)0x7fff001fedf4 = t358;
    *(uint8_t*)0x7fff001fedf3 = t359;
    *(uint8_t*)0x7fff001fedf2 = t360;
    *(uint8_t*)0x7fff001fedf1 = t361;
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x180d9dac5: cmp r10, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x180d9dad0: and ecx, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x180d9dad5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v3205;

    // 0x180d9daf4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180d9db24: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t371;
    *(uint8_t*)0x7fff001fecd6 = t372;
    *(uint8_t*)0x7fff001fecd5 = t373;
    *(uint8_t*)0x7fff001fecd4 = t374;
    *(uint8_t*)0x7fff001fecd3 = t375;
    *(uint8_t*)0x7fff001fecd2 = t376;
    *(uint8_t*)0x7fff001fecd1 = t377;
    *(uint64_t*)0x7fff001fecd0 = v3283;

    // 0x180d9db2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x20;
    *(uint8_t*)0x7fff001fed7e = 0x4c;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x4;
    *(uint8_t*)0x7fff001fed7b = 0x3c;
    *(uint8_t*)0x7fff001fed7a = 0xea;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v3302;

    // 0x180d9db3b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t378;
    *(uint8_t*)0x7fff001fed26 = t379;
    *(uint8_t*)0x7fff001fed25 = t380;
    *(uint8_t*)0x7fff001fed24 = t381;
    *(uint8_t*)0x7fff001fed23 = t382;
    *(uint8_t*)0x7fff001fed22 = t383;
    *(uint8_t*)0x7fff001fed21 = t384;
    *(uint64_t*)0x7fff001fed20 = v3315;

    // 0x180d9db47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t385;
    *(uint8_t*)0x7fff001fed1e = t386;
    *(uint8_t*)0x7fff001fed1d = t387;
    *(uint8_t*)0x7fff001fed1c = t388;
    *(uint8_t*)0x7fff001fed1b = t389;
    *(uint8_t*)0x7fff001fed1a = t390;
    *(uint8_t*)0x7fff001fed19 = t391;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x180d9db56: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t392;
    *(uint8_t*)0x7fff001fedc6 = t393;
    *(uint8_t*)0x7fff001fedc5 = t394;
    *(uint8_t*)0x7fff001fedc4 = t395;
    *(uint8_t*)0x7fff001fedc3 = t396;
    *(uint8_t*)0x7fff001fedc2 = t397;
    *(uint8_t*)0x7fff001fedc1 = t398;
    *(uint64_t*)0x7fff001fedc0 = v3341;

    // 0x180d9db62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t399;
    *(uint8_t*)0x7fff001fed06 = t400;
    *(uint8_t*)0x7fff001fed05 = t401;
    *(uint8_t*)0x7fff001fed04 = t402;
    *(uint8_t*)0x7fff001fed03 = t403;
    *(uint8_t*)0x7fff001fed02 = t404;
    *(uint8_t*)0x7fff001fed01 = t405;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x180d9db71: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t406;
    *(uint8_t*)0x7fff001fece6 = t407;
    *(uint8_t*)0x7fff001fece5 = t408;
    *(uint8_t*)0x7fff001fece4 = t409;
    *(uint8_t*)0x7fff001fece3 = t410;
    *(uint8_t*)0x7fff001fece2 = t411;
    *(uint8_t*)0x7fff001fece1 = t412;
    *(uint64_t*)0x7fff001fece0 = v3367;

    // 0x180d9db88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t413;
    *(uint8_t*)0x7fff001fecfe = t414;
    *(uint8_t*)0x7fff001fecfd = t415;
    *(uint8_t*)0x7fff001fecfc = t416;
    *(uint8_t*)0x7fff001fecfb = t417;
    *(uint8_t*)0x7fff001fecfa = t418;
    *(uint8_t*)0x7fff001fecf9 = t419;
    *(uint64_t*)0x7fff001fecf8 = v3382;

    // 0x180d9db97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t420;
    *(uint8_t*)0x7fff001fecde = t421;
    *(uint8_t*)0x7fff001fecdd = t422;
    *(uint8_t*)0x7fff001fecdc = t423;
    *(uint8_t*)0x7fff001fecdb = t424;
    *(uint8_t*)0x7fff001fecda = t425;
    *(uint8_t*)0x7fff001fecd9 = t426;
    *(uint64_t*)0x7fff001fecd8 = v3395;

    // 0x180d9dba6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x180d9dbb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t434;
    *(uint8_t*)0x7fff001fed86 = t435;
    *(uint8_t*)0x7fff001fed85 = t436;
    *(uint8_t*)0x7fff001fed84 = t437;
    *(uint8_t*)0x7fff001fed83 = t438;
    *(uint8_t*)0x7fff001fed82 = t439;
    *(uint8_t*)0x7fff001fed81 = t440;
    *(uint64_t*)0x7fff001fed80 = v3421;

    // 0x180d9dbc4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3434;

    // 0x180d9dbcf: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3447;

    // 0x180d9dbf0: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2857;

    // 0x180d9dc5d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3380;

    // 0x180d9dc87: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x116e6c420f3f7774;

    // 0x180d9dcb0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180d9dcc7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3686;

    // 0x180d9dccf: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3;
    *(uint64_t*)0x7fff001fee08 = v3765;

    // 0x180d9dcd6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3780;

    // 0x180d9dce3: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x180d9dd14: cmp r9, r8
    *(bytes<0>*)<sym> = t441;

    // 0x180d9dd17: adc r13d, 0
    *(bytes<0>*)<sym> = t442;

    // 0x180d9dd2b: mov ebx, eax
    *(bytes<0>*)<sym> = t443;

    // 0x180d9dd2d: and ebx, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    *(bytes<0>*)<sym> = t445;

    // 0x180d9dd37: and r9d, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x180d9dd46: mov r14d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x180d9dd49: and r14d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x180d9dd4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x180d9dd4f: adc r11d, 0
    *(bytes<0>*)<sym> = t450;

    // 0x180d9dd5d: and ebx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x180d9dd66: cmp ebx, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x180d9dd88: movzx r9d, r11b
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t455;

    // 0x180d9dda5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t456;
    *(uint8_t*)0x7fff001fede6 = t457;
    *(uint8_t*)0x7fff001fede5 = t458;
    *(uint8_t*)0x7fff001fede4 = t459;
    *(uint8_t*)0x7fff001fede3 = t460;
    *(uint8_t*)0x7fff001fede2 = t461;
    *(uint8_t*)0x7fff001fede1 = t462;
    *(uint64_t*)0x7fff001fede0 = v3909;

    // 0x180d9ddb2: cmp r8d, 8
    *(bytes<0>*)<sym> = t463;

    // 0x180d9ddb9: add r9d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x180d9ddca: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t465;

    // 0x180d9dde7: movzx r8d, bl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x180d9de03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t468;
    *(uint8_t*)0x7fff001fee1e = t469;
    *(uint8_t*)0x7fff001fee1d = t470;
    *(uint8_t*)0x7fff001fee1c = t471;
    *(uint8_t*)0x7fff001fee1b = t472;
    *(uint8_t*)0x7fff001fee1a = t473;
    *(uint8_t*)0x7fff001fee19 = t474;
    *(uint64_t*)0x7fff001fee18 = v4220;

    // 0x180d9de21: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x180d9de95: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4390;

    // 0x180d9dec6: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t475;
    *(uint8_t*)0x7fff001fedd6 = t476;
    *(uint8_t*)0x7fff001fedd5 = t477;
    *(uint8_t*)0x7fff001fedd4 = t478;
    *(uint8_t*)0x7fff001fedd3 = t479;
    *(uint8_t*)0x7fff001fedd2 = t480;
    *(uint8_t*)0x7fff001fedd1 = t481;
    *(uint64_t*)0x7fff001fedd0 = v4453;

    // 0x180d9ded1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t482;
    *(uint8_t*)0x7fff001fee1e = t483;
    *(uint8_t*)0x7fff001fee1d = t484;
    *(uint8_t*)0x7fff001fee1c = t485;
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint64_t*)0x7fff001fee18 = v4480;

    // 0x180d9dee3: cmp rsi, r8
    *(bytes<0>*)<sym> = v4444;

    // 0x180d9dee9: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d9defc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4560;

    // 0x180d9df16: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v4598;

    // 0x180d9df48: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4687;

    // 0x180d9dfa8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t489;
    *(uint8_t*)0x7fff001fed2e = t490;
    *(uint8_t*)0x7fff001fed2d = t491;
    *(uint8_t*)0x7fff001fed2c = t492;
    *(uint8_t*)0x7fff001fed2b = t493;
    *(uint8_t*)0x7fff001fed2a = t494;
    *(uint8_t*)0x7fff001fed29 = t495;
    *(uint64_t*)0x7fff001fed28 = v4797;

    // 0x180d9e01a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x79;
    *(uint8_t*)0x7fff001fed3e = 0x36;
    *(uint8_t*)0x7fff001fed3d = 0x32;
    *(uint8_t*)0x7fff001fed3c = 0x63;
    *(uint8_t*)0x7fff001fed3b = 0x91;
    *(uint8_t*)0x7fff001fed3a = 0xd;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v4928;

    // 0x180d9e03b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0x69;
    *(uint8_t*)0x7fff001fed45 = 0x78;
    *(uint8_t*)0x7fff001fed44 = 0xe1;
    *(uint8_t*)0x7fff001fed43 = 0x5e;
    *(uint8_t*)0x7fff001fed42 = 0x2a;
    *(uint8_t*)0x7fff001fed41 = 0xb1;
    *(uint64_t*)0x7fff001fed40 = v4968;

    // 0x180d9e073: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5025;

    // 0x180d9e095: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4430;

    // 0x180d9e0cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0xbd;
    *(uint8_t*)0x7fff001fed4c = 0x2f;
    *(uint8_t*)0x7fff001fed4b = 0x7e;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v5131;

    // 0x180d9e0e6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5155;

    // 0x180d9e1aa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5396;

    // 0x180d9e1cd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5438;

    // 0x180d9e1fe: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x10;
    *(uint32_t*)0x7fff001ff03c = 0x10;

    // 0x180d9e21e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5536;

    // 0x180d9e269: cmp r8, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x180d9e270: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5640;

    // 0x180d9e280: movzx ecx, dl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x180d9e283: and esi, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x180d9e288: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v5662;

    // 0x180d9e2be: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v5733;

    // 0x180d9e2c8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t514;
    *(uint8_t*)0x7fff001fed76 = t515;
    *(uint8_t*)0x7fff001fed75 = t516;
    *(uint8_t*)0x7fff001fed74 = t517;
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint64_t*)0x7fff001fed70 = v5413;

    // 0x180d9e36c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5944;

    // 0x180d9e383: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9951470a061120cd;

    // 0x180d9e3c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf1a498c5f141a99;

    // 0x180d9e3d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6073;

    // 0x180d9e41b: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v6134;

    // 0x180d9e433: cmp r14, rax
    *(bytes<0>*)<sym> = 0x163071fc0b54f45a;

    // 0x180d9e4a6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6186;

    // 0x180d9e4b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v6332;

    // 0x180d9e4e8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6388;

    // 0x180d9e58b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v6588;

    // 0x180d9e59f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6621;

    // 0x180d9e5cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t535;
    *(uint8_t*)0x7fff001fede6 = t536;
    *(uint8_t*)0x7fff001fede5 = t537;
    *(uint8_t*)0x7fff001fede4 = t538;
    *(uint8_t*)0x7fff001fede3 = t539;
    *(uint8_t*)0x7fff001fede2 = t540;
    *(uint8_t*)0x7fff001fede1 = t541;
    *(uint64_t*)0x7fff001fede0 = v6708;

    // 0x180d9e617: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v6785;

    // 0x180d9e658: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t549;
    *(uint8_t*)0x7fff001fee16 = t550;
    *(uint8_t*)0x7fff001fee15 = t551;
    *(uint8_t*)0x7fff001fee14 = t552;
    *(uint8_t*)0x7fff001fee13 = t553;
    *(uint8_t*)0x7fff001fee12 = t554;
    *(uint8_t*)0x7fff001fee11 = t555;
    *(uint64_t*)0x7fff001fee10 = v6869;

    // 0x180d9e7d7: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t556;
    *(uint8_t*)0x7fff001fee46 = t557;
    *(uint8_t*)0x7fff001fee45 = t558;
    *(uint8_t*)0x7fff001fee44 = t559;
    *(uint8_t*)0x7fff001fee43 = t560;
    *(uint8_t*)0x7fff001fee42 = t561;
    *(uint8_t*)0x7fff001fee41 = t562;
    *(uint64_t*)0x7fff001fee40 = v7335;

    // 0x180d9e7da: mov qword ptr [r10 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t563;
    *(uint8_t*)0x7fff001fee7e = t564;
    *(uint8_t*)0x7fff001fee7d = t565;
    *(uint8_t*)0x7fff001fee7c = t566;
    *(uint8_t*)0x7fff001fee7b = t567;
    *(uint8_t*)0x7fff001fee7a = t568;
    *(uint8_t*)0x7fff001fee79 = t569;
    *(uint64_t*)0x7fff001fee78 = v6530;

    // 0x180d9e7e2: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t570;
    *(uint8_t*)0x7fff001feebe = t571;
    *(uint8_t*)0x7fff001feebd = t572;
    *(uint8_t*)0x7fff001feebc = t573;
    *(uint8_t*)0x7fff001feebb = t574;
    *(uint8_t*)0x7fff001feeba = t575;
    *(uint8_t*)0x7fff001feeb9 = t576;
    *(uint64_t*)0x7fff001feeb8 = v7359;

    // 0x180d9e7ea: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t577;
    *(uint8_t*)0x7fff001feec6 = t578;
    *(uint8_t*)0x7fff001feec5 = t579;
    *(uint8_t*)0x7fff001feec4 = t580;
    *(uint8_t*)0x7fff001feec3 = t581;
    *(uint8_t*)0x7fff001feec2 = t582;
    *(uint8_t*)0x7fff001feec1 = t583;
    *(uint64_t*)0x7fff001feec0 = v7372;

    // 0x180d9e7f1: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t584;
    *(uint8_t*)0x7fff001feee6 = t585;
    *(uint8_t*)0x7fff001feee5 = t586;
    *(uint8_t*)0x7fff001feee4 = t587;
    *(uint8_t*)0x7fff001feee3 = t588;
    *(uint8_t*)0x7fff001feee2 = t589;
    *(uint8_t*)0x7fff001feee1 = t590;
    *(uint64_t*)0x7fff001feee0 = v6891;

    // 0x180d9e7f8: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t591;
    *(uint8_t*)0x7fff001feefe = t592;
    *(uint8_t*)0x7fff001feefd = t593;
    *(uint8_t*)0x7fff001feefc = t594;
    *(uint8_t*)0x7fff001feefb = t595;
    *(uint8_t*)0x7fff001feefa = t596;
    *(uint8_t*)0x7fff001feef9 = t597;
    *(uint64_t*)0x7fff001feef8 = v7282;

    // 0x180d9e7ff: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t598;
    *(uint8_t*)0x7fff001fef0e = t599;
    *(uint8_t*)0x7fff001fef0d = t600;
    *(uint8_t*)0x7fff001fef0c = t601;
    *(uint8_t*)0x7fff001fef0b = t602;
    *(uint8_t*)0x7fff001fef0a = t603;
    *(uint8_t*)0x7fff001fef09 = t604;
    *(uint64_t*)0x7fff001fef08 = v6995;

    // 0x180d9e806: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v7314;

    // 0x180d9e835: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e83d: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e851: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e85c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e8c3: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7737;

    // 0x180d9e8e2: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t612;
    *(uint8_t*)0x7fff001fef7e = t613;
    *(uint8_t*)0x7fff001fef7d = t614;
    *(uint8_t*)0x7fff001fef7c = t615;
    *(uint8_t*)0x7fff001fef7b = t616;
    *(uint8_t*)0x7fff001fef7a = t617;
    *(uint8_t*)0x7fff001fef79 = t618;
    *(uint64_t*)0x7fff001fef78 = v7774;

    // 0x180d9e94d: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7914;

    // 0x180d9e98d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v7979;

    // 0x1803f64aa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803f64af;

    // 0x1803f64b7: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803f64bc;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v8214;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t633;
    *(uint8_t*)0x7fff001fefee = t634;
    *(uint8_t*)0x7fff001fefed = t635;
    *(uint8_t*)0x7fff001fefec = t636;
    *(uint8_t*)0x7fff001fefeb = t637;
    *(uint8_t*)0x7fff001fefea = t638;
    *(uint8_t*)0x7fff001fefe9 = t639;
    *(uint64_t*)0x7fff001fefe8 = v8218;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint8_t*)0x7fff001fefe3 = t644;
    *(uint8_t*)0x7fff001fefe2 = t645;
    *(uint8_t*)0x7fff001fefe1 = t646;
    *(uint64_t*)0x7fff001fefe0 = v8238;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8228;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t647;
    *(uint8_t*)0x7fff001fefd6 = t648;
    *(uint8_t*)0x7fff001fefd5 = t649;
    *(uint8_t*)0x7fff001fefd4 = t650;
    *(uint8_t*)0x7fff001fefd3 = t651;
    *(uint8_t*)0x7fff001fefd2 = t652;
    *(uint8_t*)0x7fff001fefd1 = t653;
    *(uint64_t*)0x7fff001fefd0 = v8234;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t654;
    *(uint8_t*)0x7fff001fefce = t655;
    *(uint8_t*)0x7fff001fefcd = t656;
    *(uint8_t*)0x7fff001fefcc = t657;
    *(uint8_t*)0x7fff001fefcb = t658;
    *(uint8_t*)0x7fff001fefca = t659;
    *(uint8_t*)0x7fff001fefc9 = t660;
    *(uint64_t*)0x7fff001fefc8 = v8192;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t661;
    *(uint8_t*)0x7fff001fefc6 = t662;
    *(uint8_t*)0x7fff001fefc5 = t663;
    *(uint8_t*)0x7fff001fefc4 = t664;
    *(uint8_t*)0x7fff001fefc3 = t665;
    *(uint8_t*)0x7fff001fefc2 = t666;
    *(uint8_t*)0x7fff001fefc1 = t667;
    *(uint64_t*)0x7fff001fefc0 = v8248;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t668;
    *(uint8_t*)0x7fff001fefbe = t669;
    *(uint8_t*)0x7fff001fefbd = t670;
    *(uint8_t*)0x7fff001fefbc = t671;
    *(uint8_t*)0x7fff001fefbb = t672;
    *(uint8_t*)0x7fff001fefba = t673;
    *(uint8_t*)0x7fff001fefb9 = t674;
    *(uint64_t*)0x7fff001fefb8 = v8226;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8374;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v8374;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t675;
    *(uint8_t*)0x7fff001fefb6 = t676;
    *(uint8_t*)0x7fff001fefb5 = t677;
    *(uint8_t*)0x7fff001fefb4 = t678;
    *(uint8_t*)0x7fff001fefb3 = t679;
    *(uint8_t*)0x7fff001fefb2 = t680;
    *(uint8_t*)0x7fff001fefb1 = t681;
    *(uint64_t*)0x7fff001fefb0 = v8376;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8479;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v8421;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t682;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t683;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t684;
    *(uint8_t*)0x7fff001fefae = t685;
    *(uint8_t*)0x7fff001fefad = t686;
    *(uint8_t*)0x7fff001fefac = t687;
    *(uint8_t*)0x7fff001fefab = t688;
    *(uint8_t*)0x7fff001fefaa = t689;
    *(uint8_t*)0x7fff001fefa9 = t690;
    *(uint64_t*)0x7fff001fefa8 = v8498;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t692;
    *(uint8_t*)0x7fff001fefa6 = t693;
    *(uint8_t*)0x7fff001fefa5 = t694;
    *(uint8_t*)0x7fff001fefa4 = t695;
    *(uint8_t*)0x7fff001fefa3 = t696;
    *(uint8_t*)0x7fff001fefa2 = t697;
    *(uint8_t*)0x7fff001fefa1 = t698;
    *(uint64_t*)0x7fff001fefa0 = v8220;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;
```
