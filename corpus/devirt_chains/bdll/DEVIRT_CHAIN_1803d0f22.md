# Devirtualized pseudocode — chain bdll_1803d0f22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0f22` |
| seed | `0x44ee154b02367267` |
| insns_emulated | `4000` |
| expected_insns | `1055` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaaf29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1602 |
| raw mem_writes | 6636 |
| stmts after lifting | 3940 |
| constant-only writes before fold | 2181 |
| constant-only writes after fold  | 2181 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 1585 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x4
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaaf2b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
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
   t27 = (v3096 | v3018)
   t28 = concat(0x0, ((v3128 == 1) ? 0x1 : 0x0))
   t29 = (v3134 ^ v3132)
   t30 = (v3136 * v3132)
   t31 = (v3147 >> 0x3c)
   t32 = (v3156 >> 0x20)
   t33 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t34 = (v3165 ^ v3143)
   t35 = (v3172 * v3132)
   t36 = (v3179 ^ v2954)
   t37 = concat(0x0, ((v3198 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3204)
   t39 = (v3249 - v3234)
   t40 = (v3227 + v3251)
   t41 = (v3267 + v3259)
   t42 = (v3277 * v3212)
   t43 = (v3279 + v2234)
   t44 = (v3466 - v3234)
   t45 = (v3515 + v3251)
   t46 = (v3522 - v3532)
   t47 = (v3547 + v3539)
   t48 = (v3468 - v3532)
   t49 = (v3577 + v3569)
   t50 = (v3532 + v3234)
   t51 = (v3849 & v3847)
   t52 = (0x8 + v2889)
   t53 = (v3858 & v3847)
   t54 = (v3867 >> 0x23)
   t55 = zext<?>(v3884)
   t56 = (v3885 << 0x23)
   t57 = (v3893 | v3860)
   t58 = zext<?>(v3911)
   t59 = zext<?>(v3914)
   t60 = zext<?>(v3922)
   t61 = zext<?>(v3927)
   t62 = (v3937 >> 0x1e)
   t63 = zext<?>(v3946)
   t64 = zext<?>(v3949)
   t65 = zext<?>(v3965)
   t66 = (v3966 << 0x1e)
   t67 = (v3928 | v3976)
   t68 = zext<?>(v3990)
   t69 = (v3998 >> 0x3c)
   t70 = concat(extract<63:8>(v4000), (extract<7:0>(v4000) + zext<?>(v4009)))
   t71 = (v4027 & v3983)
   t72 = zext<?>(v4037)
   t73 = (v4038 << 0x3c)
   t74 = (v4029 - v3900)
   t75 = (v4047 + v4040)
   t76 = zext<?>(v4069)
   t77 = (v4088 >> 0x1f)
   t78 = concat(0x0, ((v4106 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4114)
   t80 = (v4123 << 0x1f)
   t81 = (v4070 | v4125)
   t82 = (v3909 >> 0x3e)
   t83 = concat(extract<63:8>(v4115), ((v4151 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)))
   t85 = concat(0x0, ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139)))
   t86 = (v4170 & v4132)
   t87 = zext<?>(v4180)
   t88 = (v4181 << 0x3e)
   t89 = (v4172 - v3900)
   t90 = (v4190 + v4183)
   t91 = (v4708 ^ v4706)
   t92 = (v4710 * v4706)
   t93 = (v4721 >> 0x3c)
   t94 = (v4730 >> 0x20)
   t95 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t96 = (v4739 ^ v4717)
   t97 = (v4746 * v4706)
   t98 = (v4793 ^ v2954)
   t99 = (v4988 + v4804)
  t100 = (v4990 * v3205)
  t101 = (v5015 - v4998)
  t102 = (v5226 - v5233)
  t103 = (v5249 + v5241)
  t104 = (v5267 ^ v5263)
  t105 = (v5269 * v5263)
  t106 = (v5280 >> 0x3c)
  t107 = (v5289 >> 0x20)
  t108 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t109 = (v5298 ^ v5276)
  t110 = (v5313 * v5263)
  t111 = (v5326 ^ v5324)
  t112 = (v5330 * v5324)
  t113 = (v5341 >> 0x3c)
  t114 = (v5350 >> 0x20)
  t115 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
  t116 = (v5359 ^ v5337)
  t117 = (v5366 * v5324)
  t118 = (v5386 - v5305)
  t119 = (v5373 ^ v5320)
  t120 = (v5422 ^ v5415)
  t121 = concat(0x0, ((v5436 == 0) ? 0x1 : 0x0))
  t122 = (v5453 ^ v5451)
  t123 = (v5455 * v5451)
  t124 = (v5466 >> 0x3c)
  t125 = (v5475 >> 0x20)
  t126 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t127 = (v5484 ^ v5462)
  t128 = (v5502 * v5451)
  t129 = (v5509 ^ v5320)
  t130 = (v5520 ^ v5513)
  t131 = concat(0x0, ((v5534 == 0) ? 0x1 : 0x0))
  t132 = (v5529 | v5431)
  t133 = concat(0x0, ((v5554 == 1) ? 0x1 : 0x0))
  t134 = (v5567 ^ v5565)
  t135 = (v5569 * v5565)
  t136 = (v5580 >> 0x3c)
  t137 = (v5589 >> 0x20)
  t138 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t139 = (v5598 ^ v5576)
  t140 = (v5605 * v5565)
  t141 = (v5612 ^ v5320)
  t142 = concat(0x0, ((v5638 == 0) ? 0x1 : 0x0))
  t143 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
  t144 = (v5681 ^ v5679)
  t145 = (v5683 * v5679)
  t146 = (v5694 >> 0x3c)
  t147 = (v5703 >> 0x20)
  t148 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
  t149 = (v5712 ^ v5690)
  t150 = (v5719 * v5679)
  t151 = (v5726 ^ v5320)
  t152 = (v5748 - v5305)
  t153 = (v5777 + v5769)
  t154 = (v5931 - v5923)
  t155 = (v6239 - v5305)
  t156 = (v6278 + v6270)
  t157 = (v5923 + v3302)
  t158 = (v6304 + v6296)
  t159 = (v6352 - v6359)
  t160 = (v6369 + v6361)
  t161 = (v6415 - v6407)
  t162 = (v6431 - v6407)
  t163 = (v6459 - v6407)
  t164 = (v6490 + v6482)
  t165 = (v6535 | v2825)
  t166 = (v6544 | v6537)
  t167 = (v6553 | v6546)
  t168 = -(v6562)
  t169 = (v6574 * v6566)
  t170 = (v6581 + v6562)
  t171 = (v6735 ^ v6752)
  t172 = (v6763 - v6754)
  t173 = (v6835 ^ v6752)
  t174 = (v6884 + v6754)
  t175 = (v6754 - v6843)
  t176 = (v6916 - v6908)
  t177 = (v6932 - v6908)
  t178 = (v7932 - v7930)
  t179 = (v7942 + v7934)
  t180 = (v7930 + v3302)
  t181 = (v7962 + v7960)
  t182 = (v7995 * v7806)
  t183 = (v8001 + v7997)
  t184 = (v8023 + v8015)
  t185 = (v8045 + v8037)
  t186 = (v8067 + v8059)
  t187 = (v8089 + v8081)
  t188 = (v8143 + v8135)
  t189 = (v8145 + v6329)
  t190 = (v8381 * v8379)
  t191 = (v8387 >> 0x20)
  t192 = (v8396 >> 0x3c)
  t193 = (v8389 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
  t194 = zext<?>(v9260)
  t195 = zext<?>(v9263)
  t196 = (v9271 >> 0x18)
  t197 = concat(0x0, ((v9289 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v9297)
  t199 = (v9306 << 0x18)
  t200 = (v9264 | v9308)
  t201 = (v9322 >> 0x30)
  t202 = concat(0x0, ((v9343 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v9347)
  t204 = zext<?>(v9355)
  t205 = (v9356 << 0x30)
  t206 = (v9371 & v9315)
  t207 = (v9392 + v9373)
  t208 = (v9400 + v9364)
  t209 = (v9451 - v9416)
  t210 = (v9471 + v9416)
  t211 = zext<?>(v9699)
  t212 = (0x8 + v9213)
  t213 = (v9739 & v9737)
  t214 = (v9748 >> 0x25)
  t215 = zext<?>(v9765)
  t216 = (v9766 << 0x25)
  t217 = (v9774 | v9741)
  t218 = (v9228 - v9781)
  t219 = (v9799 + v9868)
  t220 = (v9439 - v9781)
  t221 = (v9884 + v9781)
  t222 = (v9888 - v9884)
  t223 = (v10750 ^ v10746)
  t224 = (v10752 * v10746)
  t225 = (v10763 >> 0x3c)
  t226 = (v10772 >> 0x20)
  t227 = (v10774 >> (zext<64>(extract<7:0>(v10765)) & 0x3f))
  t228 = (v10781 ^ v10759)
  t229 = (v10820 * v10746)
  t230 = (v10833 ^ v10831)
  t231 = (v10835 * v10831)
  t232 = (v10846 >> 0x3c)
  t233 = (v10855 >> 0x20)
  t234 = (v10857 >> (zext<64>(extract<7:0>(v10848)) & 0x3f))
  t235 = (v10864 ^ v10842)
  t236 = (v10871 * v10831)
  t237 = (v10827 ^ v10878)
  t238 = (v10889 ^ v10882)
  t239 = (v10900 ^ v10898)
  t240 = (v10902 * v10898)
  t241 = (v10913 >> 0x3c)
  t242 = (v10922 >> 0x20)
  t243 = (v10924 >> (zext<64>(extract<7:0>(v10915)) & 0x3f))
  t244 = (v10931 ^ v10909)
  t245 = (v10938 * v10898)
  t246 = (v10945 ^ v10878)
  t247 = (v10956 ^ v10949)
  t248 = (v10958 | v10891)
  t249 = concat(extract<63:8>(v10993), ((v10998 == 1) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v10993), 0x0)
  t251 = (v11011 ^ v11009)
  t252 = (v11013 * v11009)
  t253 = (v11024 >> 0x3c)
  t254 = (v11033 >> 0x20)
  t255 = (v11035 >> (zext<64>(extract<7:0>(v11026)) & 0x3f))
  t256 = (v11042 ^ v11020)
  t257 = (v11049 * v11009)
  t258 = (v11056 ^ v10878)
  t259 = concat(0x0, ((v11082 == 1) ? 0x1 : 0x0))
  t260 = (v10748 ^ v11095)
  t261 = (v11097 * v11095)
  t262 = (v11108 >> 0x3c)
  t263 = (v11117 >> 0x20)
  t264 = (v11119 >> (zext<64>(extract<7:0>(v11110)) & 0x3f))
  t265 = (v11126 ^ v11104)
  t266 = (v11133 * v11095)
  t267 = (v11140 ^ v10878)
  t268 = (v11144 - v10728)
  t269 = (v11175 + v11167)
  t270 = (v11275 - v11235)
  t271 = (v11277 - v11271)
  t272 = (v11295 + v11293)
  t273 = (v11470 - v11468)
  t274 = (v11505 - v11503)
  t275 = (v11538 - v11503)
  t276 = -(v11571)
  t277 = (v11571 + v11581)
  t278 = (v11587 - v11581)
  t279 = (v11935 * v11933)
  t280 = (v11941 >> 0x20)
  t281 = (v11950 >> 0x3c)
  t282 = (v11943 >> (zext<64>(extract<7:0>(v11952)) & 0x3f))
  t283 = (v11937 ^ v11959)
  t284 = (v11999 * v11933)
  t285 = (v12006 ^ v11773)
  t286 = (v12061 * v12010)
  t287 = (v12078 ^ v12063)
  t288 = zext<?>(v12089)
  t289 = (v12099 * v12010)
  t290 = (v12105 ^ v12101)
  t291 = (((~(v12154) & ~(v12158)) == 1) ? v12107 : v12150)
  t292 = (v12162 * v12010)
  t293 = (v12168 ^ v11773)
  t294 = (v12181 ^ v12164)
  t295 = (v12195 * v12010)
  t296 = (v12201 - v12197)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2247)
  t354 = extract<55:48>(v2247)
  t355 = extract<47:40>(v2247)
  t356 = extract<39:32>(v2247)
  t357 = extract<31:24>(v2247)
  t358 = extract<23:16>(v2247)
  t359 = extract<15:8>(v2247)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2954)
  t382 = extract<55:48>(v2954)
  t383 = extract<47:40>(v2954)
  t384 = extract<39:32>(v2954)
  t385 = extract<31:24>(v2954)
  t386 = extract<23:16>(v2954)
  t387 = extract<15:8>(v2954)
  t388 = (v3183 - v3190)
  t389 = (extract<31:0>(v3202) & extract<31:0>(v3130))
  t390 = extract<63:56>(v3205)
  t391 = extract<55:48>(v3205)
  t392 = extract<47:40>(v3205)
  t393 = extract<39:32>(v3205)
  t394 = extract<31:24>(v3204)
  t395 = extract<23:16>(v3204)
  t396 = extract<15:8>(v3204)
  t397 = extract<63:56>(v3283)
  t398 = extract<55:48>(v3283)
  t399 = extract<47:40>(v3283)
  t400 = extract<39:32>(v3283)
  t401 = extract<31:24>(v3283)
  t402 = extract<23:16>(v3283)
  t403 = extract<15:8>(v3283)
  t404 = extract<63:56>(v3315)
  t405 = extract<55:48>(v3315)
  t406 = extract<47:40>(v3315)
  t407 = extract<39:32>(v3315)
  t408 = extract<31:24>(v3315)
  t409 = extract<23:16>(v3315)
  t410 = extract<15:8>(v3315)
  t411 = extract<63:56>(v3328)
  t412 = extract<55:48>(v3328)
  t413 = extract<47:40>(v3328)
  t414 = extract<39:32>(v3328)
  t415 = extract<31:24>(v3328)
  t416 = extract<23:16>(v3328)
  t417 = extract<15:8>(v3328)
  t418 = extract<63:56>(v3341)
  t419 = extract<55:48>(v3341)
  t420 = extract<47:40>(v3341)
  t421 = extract<39:32>(v3341)
  t422 = extract<31:24>(v3341)
  t423 = extract<23:16>(v3341)
  t424 = extract<15:8>(v3341)
  t425 = extract<63:56>(v3354)
  t426 = extract<55:48>(v3354)
  t427 = extract<47:40>(v3354)
  t428 = extract<39:32>(v3354)
  t429 = extract<31:24>(v3354)
  t430 = extract<23:16>(v3354)
  t431 = extract<15:8>(v3354)
  t432 = extract<63:56>(v3367)
  t433 = extract<55:48>(v3367)
  t434 = extract<47:40>(v3367)
  t435 = extract<39:32>(v3367)
  t436 = extract<31:24>(v3367)
  t437 = extract<23:16>(v3367)
  t438 = extract<15:8>(v3367)
  t439 = extract<63:56>(v3382)
  t440 = extract<55:48>(v3382)
  t441 = extract<47:40>(v3382)
  t442 = extract<39:32>(v3382)
  t443 = extract<31:24>(v3382)
  t444 = extract<23:16>(v3382)
  t445 = extract<15:8>(v3382)
  t446 = extract<63:56>(v3395)
  t447 = extract<55:48>(v3395)
  t448 = extract<47:40>(v3395)
  t449 = extract<39:32>(v3395)
  t450 = extract<31:24>(v3395)
  t451 = extract<23:16>(v3395)
  t452 = extract<15:8>(v3395)
  t453 = extract<63:56>(v3408)
  t454 = extract<55:48>(v3408)
  t455 = extract<47:40>(v3408)
  t456 = extract<39:32>(v3408)
  t457 = extract<31:24>(v3408)
  t458 = extract<23:16>(v3408)
  t459 = extract<15:8>(v3408)
  t460 = extract<63:56>(v3421)
  t461 = extract<55:48>(v3421)
  t462 = extract<47:40>(v3421)
  t463 = extract<39:32>(v3421)
  t464 = extract<31:24>(v3421)
  t465 = extract<23:16>(v3421)
  t466 = extract<15:8>(v3421)
  t467 = (v3860 - v3851)
  t468 = (extract<31:0>(v3869) + zext<?>(v3878))
  t469 = extract<31:0>(v3909)
  t470 = (v3911 & 0x3fffffff)
  t471 = extract<31:0>((0x8 + v2889))
  t472 = (v3922 & 0x3fffffff)
  t473 = extract<31:0>(v3939)
  t474 = (v3946 & 0x3fffffff)
  t475 = (v3927 - v3914)
  t476 = (extract<31:0>(v3939) + zext<?>(v3959))
  t477 = (v3965 & 0x3fffffff)
  t478 = (v3990 - v3949)
  t479 = (extract<7:0>(v4000) + zext<?>(v4009))
  t480 = zext<?>(v4036)
  t481 = (v3922 & 0x7fffffff)
  t482 = extract<63:56>(v3909)
  t483 = extract<55:48>(v3909)
  t484 = extract<47:40>(v3909)
  t485 = extract<39:32>(v3909)
  t486 = extract<31:24>(v3909)
  t487 = extract<23:16>(v3909)
  t488 = extract<15:8>(v3909)
  t489 = (v4069 - 0x8)
  t490 = (extract<31:0>(v4090) + extract<31:0>(v4112))
  t491 = (v4114 & 0x7fffffff)
  t492 = ((((v4106 == 1) ? 0x1 : 0x0) & ((v4151 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4139))
  t493 = zext<?>(v4179)
  t494 = extract<63:56>(v4453)
  t495 = extract<55:48>(v4453)
  t496 = extract<47:40>(v4453)
  t497 = extract<39:32>(v4453)
  t498 = extract<31:24>(v4453)
  t499 = extract<23:16>(v4453)
  t500 = extract<15:8>(v4453)
  t501 = extract<63:56>(v4797)
  t502 = extract<55:48>(v4797)
  t503 = extract<47:40>(v4797)
  t504 = extract<39:32>(v4797)
  t505 = extract<31:24>(v4797)
  t506 = extract<23:16>(v4797)
  t507 = extract<15:8>(v4797)
  t508 = (v5616 - v5623)
  t509 = extract<63:56>(v5730)
  t510 = extract<55:48>(v5730)
  t511 = extract<47:40>(v5730)
  t512 = extract<39:32>(v5730)
  t513 = extract<31:24>(v5730)
  t514 = extract<23:16>(v5730)
  t515 = extract<15:8>(v5730)
  t516 = extract<63:56>(v6329)
  t517 = extract<55:48>(v6329)
  t518 = extract<47:40>(v6329)
  t519 = extract<39:32>(v6329)
  t520 = extract<31:24>(v6329)
  t521 = extract<23:16>(v6329)
  t522 = extract<15:8>(v6329)
  t523 = extract<63:56>(v6585)
  t524 = extract<55:48>(v6585)
  t525 = extract<47:40>(v6585)
  t526 = extract<39:32>(v6585)
  t527 = extract<31:24>(v6585)
  t528 = extract<23:16>(v6585)
  t529 = extract<15:8>(v6585)
  t530 = extract<63:56>(v7332)
  t531 = extract<55:48>(v7332)
  t532 = extract<47:40>(v7332)
  t533 = extract<39:32>(v7332)
  t534 = extract<31:24>(v7332)
  t535 = extract<23:16>(v7332)
  t536 = extract<15:8>(v7332)
  t537 = extract<63:56>(v6527)
  t538 = extract<55:48>(v6527)
  t539 = extract<47:40>(v6527)
  t540 = extract<39:32>(v6527)
  t541 = extract<31:24>(v6527)
  t542 = extract<23:16>(v6527)
  t543 = extract<15:8>(v6527)
  t544 = extract<63:56>(v7356)
  t545 = extract<55:48>(v7356)
  t546 = extract<47:40>(v7356)
  t547 = extract<39:32>(v7356)
  t548 = extract<31:24>(v7356)
  t549 = extract<23:16>(v7356)
  t550 = extract<15:8>(v7356)
  t551 = extract<63:56>(v6888)
  t552 = extract<55:48>(v6888)
  t553 = extract<47:40>(v6888)
  t554 = extract<39:32>(v6888)
  t555 = extract<31:24>(v6888)
  t556 = extract<23:16>(v6888)
  t557 = extract<15:8>(v6888)
  t558 = extract<63:56>(v7279)
  t559 = extract<55:48>(v7279)
  t560 = extract<47:40>(v7279)
  t561 = extract<39:32>(v7279)
  t562 = extract<31:24>(v7279)
  t563 = extract<23:16>(v7279)
  t564 = extract<15:8>(v7279)
  t565 = extract<63:56>(v6992)
  t566 = extract<55:48>(v6992)
  t567 = extract<47:40>(v6992)
  t568 = extract<39:32>(v6992)
  t569 = extract<31:24>(v6992)
  t570 = extract<23:16>(v6992)
  t571 = extract<15:8>(v6992)
  t572 = extract<63:56>(v7311)
  t573 = extract<55:48>(v7311)
  t574 = extract<47:40>(v7311)
  t575 = extract<39:32>(v7311)
  t576 = extract<31:24>(v7311)
  t577 = extract<23:16>(v7311)
  t578 = extract<15:8>(v7311)
  t579 = extract<63:56>(v7771)
  t580 = extract<55:48>(v7771)
  t581 = extract<47:40>(v7771)
  t582 = extract<39:32>(v7771)
  t583 = extract<31:24>(v7771)
  t584 = extract<23:16>(v7771)
  t585 = extract<15:8>(v7771)
  t586 = extract<63:56>(v7976)
  t587 = extract<55:48>(v7976)
  t588 = extract<47:40>(v7976)
  t589 = extract<39:32>(v7976)
  t590 = extract<31:24>(v7976)
  t591 = extract<23:16>(v7976)
  t592 = extract<15:8>(v7976)
  t593 = extract<63:56>(v8211)
  t594 = extract<55:48>(v8211)
  t595 = extract<47:40>(v8211)
  t596 = extract<39:32>(v8211)
  t597 = extract<31:24>(v8211)
  t598 = extract<23:16>(v8211)
  t599 = extract<15:8>(v8211)
  t600 = extract<63:56>(v8215)
  t601 = extract<55:48>(v8215)
  t602 = extract<47:40>(v8215)
  t603 = extract<39:32>(v8215)
  t604 = extract<31:24>(v8215)
  t605 = extract<23:16>(v8215)
  t606 = extract<15:8>(v8215)
  t607 = extract<63:56>(v8235)
  t608 = extract<55:48>(v8235)
  t609 = extract<47:40>(v8235)
  t610 = extract<39:32>(v8235)
  t611 = extract<31:24>(v8235)
  t612 = extract<23:16>(v8235)
  t613 = extract<15:8>(v8235)
  t614 = extract<63:56>(v8231)
  t615 = extract<55:48>(v8231)
  t616 = extract<47:40>(v8231)
  t617 = extract<39:32>(v8231)
  t618 = extract<31:24>(v8231)
  t619 = extract<23:16>(v8231)
  t620 = extract<15:8>(v8231)
  t621 = extract<63:56>(v8189)
  t622 = extract<55:48>(v8189)
  t623 = extract<47:40>(v8189)
  t624 = extract<39:32>(v8189)
  t625 = extract<31:24>(v8189)
  t626 = extract<23:16>(v8189)
  t627 = extract<15:8>(v8189)
  t628 = extract<63:56>(v8245)
  t629 = extract<55:48>(v8245)
  t630 = extract<47:40>(v8245)
  t631 = extract<39:32>(v8245)
  t632 = extract<31:24>(v8245)
  t633 = extract<23:16>(v8245)
  t634 = extract<15:8>(v8245)
  t635 = extract<63:56>(v8223)
  t636 = extract<55:48>(v8223)
  t637 = extract<47:40>(v8223)
  t638 = extract<39:32>(v8223)
  t639 = extract<31:24>(v8223)
  t640 = extract<23:16>(v8223)
  t641 = extract<15:8>(v8223)
  t642 = extract<63:56>(v8435)
  t643 = extract<55:48>(v8435)
  t644 = extract<47:40>(v8435)
  t645 = extract<39:32>(v8435)
  t646 = extract<31:24>(v8435)
  t647 = extract<23:16>(v8435)
  t648 = extract<15:8>(v8435)
  t649 = extract<63:56>(v8405)
  t650 = extract<55:48>(v8405)
  t651 = extract<47:40>(v8405)
  t652 = extract<39:32>(v8405)
  t653 = extract<31:24>(v8405)
  t654 = extract<23:16>(v8405)
  t655 = extract<15:8>(v8405)
  t656 = extract<63:56>(v8429)
  t657 = extract<55:48>(v8429)
  t658 = extract<47:40>(v8429)
  t659 = extract<39:32>(v8429)
  t660 = extract<31:24>(v8429)
  t661 = extract<23:16>(v8429)
  t662 = extract<15:8>(v8429)
  t663 = extract<63:56>(v8398)
  t664 = extract<55:48>(v8398)
  t665 = extract<47:40>(v8398)
  t666 = extract<39:32>(v8398)
  t667 = extract<31:24>(v8398)
  t668 = extract<23:16>(v8398)
  t669 = extract<15:8>(v8398)
  t670 = extract<63:56>(v8450)
  t671 = extract<55:48>(v8450)
  t672 = extract<47:40>(v8450)
  t673 = extract<39:32>(v8450)
  t674 = extract<31:24>(v8450)
  t675 = extract<23:16>(v8450)
  t676 = extract<15:8>(v8450)
  t677 = extract<63:56>(v8447)
  t678 = extract<55:48>(v8447)
  t679 = extract<47:40>(v8447)
  t680 = extract<39:32>(v8447)
  t681 = extract<31:24>(v8447)
  t682 = extract<23:16>(v8447)
  t683 = extract<15:8>(v8447)
  t684 = extract<63:56>(v8217)
  t685 = extract<55:48>(v8217)
  t686 = extract<47:40>(v8217)
  t687 = extract<39:32>(v8217)
  t688 = extract<31:24>(v8217)
  t689 = extract<23:16>(v8217)
  t690 = extract<15:8>(v8217)
  t691 = extract<63:56>(v8642)
  t692 = extract<55:48>(v8642)
  t693 = extract<47:40>(v8642)
  t694 = extract<39:32>(v8642)
  t695 = extract<31:24>(v8642)
  t696 = extract<23:16>(v8642)
  t697 = extract<15:8>(v8642)
  t698 = extract<63:56>(v8438)
  t699 = extract<55:48>(v8438)
  t700 = extract<47:40>(v8438)
  t701 = extract<39:32>(v8438)
  t702 = extract<31:24>(v8438)
  t703 = extract<23:16>(v8438)
  t704 = extract<15:8>(v8438)
  t705 = extract<63:56>(v8444)
  t706 = extract<55:48>(v8444)
  t707 = extract<47:40>(v8444)
  t708 = extract<39:32>(v8444)
  t709 = extract<31:24>(v8444)
  t710 = extract<23:16>(v8444)
  t711 = extract<15:8>(v8444)
  t712 = extract<63:56>(v8432)
  t713 = extract<55:48>(v8432)
  t714 = extract<47:40>(v8432)
  t715 = extract<39:32>(v8432)
  t716 = extract<31:24>(v8432)
  t717 = extract<23:16>(v8432)
  t718 = extract<15:8>(v8432)
  t719 = extract<63:56>(v9215)
  t720 = extract<55:48>(v9215)
  t721 = extract<47:40>(v9215)
  t722 = extract<39:32>(v9215)
  t723 = extract<31:24>(v9215)
  t724 = extract<23:16>(v9215)
  t725 = extract<15:8>(v9215)
  t726 = extract<31:0>((0x8 + v9213))
  t727 = (v9260 & 0xffffff)
  t728 = (v9263 - 0x8)
  t729 = (extract<31:0>(v9273) + extract<31:0>(v9295))
  t730 = (v9297 & 0xffffff)
  t731 = (extract<31:0>(v9345) & extract<31:0>(v9295))
  t732 = (v9347 + extract<31:0>(v9324))
  t733 = extract<63:56>(v9542)
  t734 = extract<55:48>(v9542)
  t735 = extract<47:40>(v9542)
  t736 = extract<39:32>(v9542)
  t737 = extract<31:24>(v9542)
  t738 = extract<23:16>(v9542)
  t739 = extract<15:8>(v9542)
  t740 = extract<63:56>(v9568)
  t741 = extract<55:48>(v9568)
  t742 = extract<47:40>(v9568)
  t743 = extract<39:32>(v9568)
  t744 = extract<31:24>(v9568)
  t745 = extract<23:16>(v9568)
  t746 = extract<15:8>(v9568)
  t747 = extract<63:56>(v9581)
  t748 = extract<55:48>(v9581)
  t749 = extract<47:40>(v9581)
  t750 = extract<39:32>(v9581)
  t751 = extract<31:24>(v9581)
  t752 = extract<23:16>(v9581)
  t753 = extract<15:8>(v9581)
  t754 = extract<63:56>(v9594)
  t755 = extract<55:48>(v9594)
  t756 = extract<47:40>(v9594)
  t757 = extract<39:32>(v9594)
  t758 = extract<31:24>(v9594)
  t759 = extract<23:16>(v9594)
  t760 = extract<15:8>(v9594)
  t761 = extract<31:0>(v3408)
  t762 = extract<63:56>(v9700)
  t763 = extract<55:48>(v9700)
  t764 = extract<47:40>(v9700)
  t765 = extract<39:32>(v9700)
  t766 = extract<63:56>(v9213)
  t767 = extract<55:48>(v9213)
  t768 = extract<47:40>(v9213)
  t769 = extract<39:32>(v9213)
  t770 = extract<31:24>(v9213)
  t771 = extract<23:16>(v9213)
  t772 = extract<15:8>(v9213)
  t773 = (v9741 - 0x8)
  t774 = (extract<31:0>(v9750) + zext<?>(v9759))
  t775 = (v11060 - v11067)
  t776 = extract<63:56>(v11484)
  t777 = extract<55:48>(v11484)
  t778 = extract<47:40>(v11484)
  t779 = extract<39:32>(v11484)
  t780 = extract<31:24>(v11484)
  t781 = extract<23:16>(v11484)
  t782 = extract<15:8>(v11484)
  t783 = extract<63:56>(v11519)
  t784 = extract<55:48>(v11519)
  t785 = extract<47:40>(v11519)
  t786 = extract<39:32>(v11519)
  t787 = extract<31:24>(v11519)
  t788 = extract<23:16>(v11519)
  t789 = extract<15:8>(v11519)
  t790 = extract<63:56>(v11552)
  t791 = extract<55:48>(v11552)
  t792 = extract<47:40>(v11552)
  t793 = extract<39:32>(v11552)
  t794 = extract<31:24>(v11552)
  t795 = extract<23:16>(v11552)
  t796 = extract<15:8>(v11552)
  t797 = extract<63:56>(v11615)
  t798 = extract<55:48>(v11615)
  t799 = extract<47:40>(v11615)
  t800 = extract<39:32>(v11615)
  t801 = extract<31:24>(v11615)
  t802 = extract<23:16>(v11615)
  t803 = extract<15:8>(v11615)
  t804 = extract<63:56>(v11767)
  t805 = extract<55:48>(v11767)
  t806 = extract<47:40>(v11767)
  t807 = extract<39:32>(v11767)
  t808 = extract<31:24>(v11767)
  t809 = extract<23:16>(v11767)
  t810 = extract<15:8>(v11767)
  t811 = extract<63:56>(v11771)
  t812 = extract<55:48>(v11771)
  t813 = extract<47:40>(v11771)
  t814 = extract<39:32>(v11771)
  t815 = extract<31:24>(v11771)
  t816 = extract<23:16>(v11771)
  t817 = extract<15:8>(v11771)
  t818 = extract<63:56>(v11791)
  t819 = extract<55:48>(v11791)
  t820 = extract<47:40>(v11791)
  t821 = extract<39:32>(v11791)
  t822 = extract<31:24>(v11791)
  t823 = extract<23:16>(v11791)
  t824 = extract<15:8>(v11791)
  t825 = extract<63:56>(v11787)
  t826 = extract<55:48>(v11787)
  t827 = extract<47:40>(v11787)
  t828 = extract<39:32>(v11787)
  t829 = extract<31:24>(v11787)
  t830 = extract<23:16>(v11787)
  t831 = extract<15:8>(v11787)
  t832 = extract<63:56>(v11745)
  t833 = extract<55:48>(v11745)
  t834 = extract<47:40>(v11745)
  t835 = extract<39:32>(v11745)
  t836 = extract<31:24>(v11745)
  t837 = extract<23:16>(v11745)
  t838 = extract<15:8>(v11745)
  t839 = extract<63:56>(v11801)
  t840 = extract<55:48>(v11801)
  t841 = extract<47:40>(v11801)
  t842 = extract<39:32>(v11801)
  t843 = extract<31:24>(v11801)
  t844 = extract<23:16>(v11801)
  t845 = extract<15:8>(v11801)
  t846 = extract<63:56>(v11779)
  t847 = extract<55:48>(v11779)
  t848 = extract<47:40>(v11779)
  t849 = extract<39:32>(v11779)
  t850 = extract<31:24>(v11779)
  t851 = extract<23:16>(v11779)
  t852 = extract<15:8>(v11779)
  t853 = extract<63:56>(v11929)
  t854 = extract<55:48>(v11929)
  t855 = extract<47:40>(v11929)
  t856 = extract<39:32>(v11929)
  t857 = extract<31:24>(v11929)
  t858 = extract<23:16>(v11929)
  t859 = extract<15:8>(v11929)
  t860 = extract<31:0>(v12080)
  t861 = -(v12116)
  t862 = extract<63:56>(v11773)
  t863 = extract<55:48>(v11773)
  t864 = extract<47:40>(v11773)
  t865 = extract<39:32>(v11773)
  t866 = extract<31:24>(v11773)
  t867 = extract<23:16>(v11773)
  t868 = extract<15:8>(v11773)
  t869 = extract<7:0>(v12197)
  t870 = (0x2 * extract<7:0>(v12197))
  t871 = (0x3 * extract<7:0>(v12197))
  t872 = (0x4 * extract<7:0>(v12197))
  t873 = (0x5 * extract<7:0>(v12197))
  t874 = (0x6 * extract<7:0>(v12197))
  t875 = (0x7 * extract<7:0>(v12197))
  t876 = (0x8 * extract<7:0>(v12197))
  t877 = (0x9 * extract<7:0>(v12197))
  t878 = (0xa * extract<7:0>(v12197))
  t879 = (0xb * extract<7:0>(v12197))
  t880 = (0xc * extract<7:0>(v12197))
  t881 = (0xd * extract<7:0>(v12197))
  t882 = (0xe * extract<7:0>(v12197))
  t883 = (0xf * extract<7:0>(v12197))
  t884 = (0x10 * extract<7:0>(v12197))
  t885 = (0x11 * extract<7:0>(v12197))
  t886 = (0x12 * extract<7:0>(v12197))
  t887 = (0x13 * extract<7:0>(v12197))
  t888 = (0x14 * extract<7:0>(v12197))
  t889 = (0x15 * extract<7:0>(v12197))
  t890 = (0x16 * extract<7:0>(v12197))
  t891 = (0x17 * extract<7:0>(v12197))
  t892 = (0x18 * extract<7:0>(v12197))
  t893 = (0x19 * extract<7:0>(v12197))
  t894 = (0x1a * extract<7:0>(v12197))
  t895 = (0x1b * extract<7:0>(v12197))
  t896 = (0x1c * extract<7:0>(v12197))
  t897 = (0x1d * extract<7:0>(v12197))
  t898 = (0x1e * extract<7:0>(v12197))
  t899 = (0x1f * extract<7:0>(v12197))
  t900 = (0x20 * extract<7:0>(v12197))
  t901 = (0x21 * extract<7:0>(v12197))
  t902 = (0x22 * extract<7:0>(v12197))
  t903 = (0x23 * extract<7:0>(v12197))
  t904 = (0x24 * extract<7:0>(v12197))
  t905 = (0x25 * extract<7:0>(v12197))
  t906 = (0x26 * extract<7:0>(v12197))
  t907 = (0x27 * extract<7:0>(v12197))
  t908 = (0x28 * extract<7:0>(v12197))
  t909 = (0x29 * extract<7:0>(v12197))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cacf21: mov rax, qword ptr [r12]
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
    rbx = t1;

    // 0x180d9da80: imul rsi, rdi
    rsi = v2800;

    // 0x180d9da86: or rcx, r8
    rcx = t27;

    // 0x180d9da89: sete bl
    rbx = t28;

    // 0x180d9da96: mov r9, r14
    r9 = v2889;

    // 0x180d9da99: xor r9, r8
    r9 = t29;

    // 0x180d9da9c: imul r9, r8
    r9 = t30;

    // 0x180d9daa0: mov rcx, r9
    rcx = v3143;

    // 0x180d9daa3: shr rcx, 0x3c
    rcx = t31;

    // 0x180d9daa7: mov r10, r9
    r10 = v3143;

    // 0x180d9daaa: shr r10, 0x20
    r10 = t32;

    // 0x180d9daae: shr r10, cl
    r10 = t33;

    // 0x180d9dab1: xor r10, r9
    r10 = t34;

    // 0x180d9dab4: imul r10, r8
    r10 = t35;

    // 0x180d9dab8: xor r10, rax
    r10 = t36;

    // 0x180d9dacd: sete cl
    rcx = t37;

    // 0x180d9dad0: and ecx, ebx
    rcx = t38;

    // 0x180d9dad2: mov rbx, rcx
    rbx = v3205;

    // 0x180d9dae9: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180d9daf1: mov r10, r11
    r10 = v2792;

    // 0x180d9dafb: mov r9, r11
    r9 = v2792;

    // 0x180d9dafe: sub r9, r8
    r9 = t39;

    // 0x180d9db01: add rcx, r9
    rcx = t40;

    // 0x180d9db0e: add r11, rcx
    r11 = t41;

    // 0x180d9db1b: imul rcx, rbx
    rcx = t42;

    // 0x180d9db1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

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

    // 0x180d9dbde: mov r10, rdx
    r10 = v2796;

    // 0x180d9dbe1: sub r10, r8
    r10 = t44;

    // 0x180d9dbe4: mov rsi, r10
    rsi = v3468;

    // 0x180d9dbe7: sub rsi, r11
    rsi = v3476;

    // 0x180d9dbea: add r11, r8
    r11 = v3234;

    // 0x180d9dbed: mov rax, r13
    rax = v2857;

    // 0x180d9dc09: add r11, r9
    r11 = t45;

    // 0x180d9dc19: sub r11, rsi
    r11 = t46;

    // 0x180d9dc26: add r9, r11
    r9 = t47;

    // 0x180d9dc2d: sub r10, rsi
    r10 = t48;

    // 0x180d9dc30: sub r10, r9
    r10 = v3561;

    // 0x180d9dc3d: add r11, r10
    r11 = t49;

    // 0x180d9dc40: add rsi, r8
    rsi = t50;

    // 0x180d9dc43: add rsi, r9
    rsi = v3587;

    // 0x180d9dc4a: add rsi, r11
    rsi = v3595;

    // 0x180d9dc5a: mov r9, rcx
    r9 = v3380;

    // 0x180d9dc74: imul rax, rdi
    rax = v3655;

    // 0x180d9dc78: mov rcx, rax
    rcx = v3663;

    // 0x180d9dc9a: mov rdx, r10
    rdx = v3690;

    // 0x180d9dd00: mov r8, r14
    r8 = v2889;

    // 0x180d9dd03: and r8, rax
    r8 = t51;

    // 0x180d9dd06: lea r9, [r14 + 8]
    r9 = t52;

    // 0x180d9dd0a: and r9, rax
    r9 = t53;

    // 0x180d9dd0d: mov r13, r14
    r13 = v2889;

    // 0x180d9dd10: shr r13, 0x23
    r13 = t54;

    // 0x180d9dd17: adc r13d, 0
    r13 = t55;

    // 0x180d9dd1b: shl r13, 0x23
    r13 = t56;

    // 0x180d9dd1f: or r13, r9
    r13 = t57;

    // 0x180d9dd28: mov rax, r14
    rax = v2889;

    // 0x180d9dd2b: mov ebx, eax
    rbx = t58;

    // 0x180d9dd2d: and ebx, r11d
    rbx = t59;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    r8 = t60;

    // 0x180d9dd34: mov r9d, r8d
    r9 = t60;

    // 0x180d9dd37: and r9d, r11d
    r9 = t61;

    // 0x180d9dd3f: mov r11, r14
    r11 = v2889;

    // 0x180d9dd42: shr r11, 0x1e
    r11 = t62;

    // 0x180d9dd46: mov r14d, r11d
    r14 = t63;

    // 0x180d9dd49: and r14d, edi
    r14 = t64;

    // 0x180d9dd4f: adc r11d, 0
    r11 = t65;

    // 0x180d9dd53: mov ebx, r11d
    rbx = t65;

    // 0x180d9dd56: shl r11, 0x1e
    r11 = t66;

    // 0x180d9dd5a: or r9, r11
    r9 = t67;

    // 0x180d9dd5d: and ebx, edi
    rbx = t68;

    // 0x180d9dd5f: mov r11, rax
    r11 = v3909;

    // 0x180d9dd62: shr r11, 0x3c
    r11 = t69;

    // 0x180d9dd77: adc r11b, 0
    r11 = t70;

    // 0x180d9dd85: and rsi, r9
    rsi = t71;

    // 0x180d9dd88: movzx r9d, r11b
    r9 = t72;

    // 0x180d9dd8c: shl r9, 0x3c
    r9 = t73;

    // 0x180d9dd90: sub rsi, r13
    rsi = t74;

    // 0x180d9dd93: add rsi, r9
    rsi = t75;

    // 0x180d9dd96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2876;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    r8 = t76;

    // 0x180d9dda9: mov r9, rax
    r9 = v3909;

    // 0x180d9ddac: shr r9, 0x1f
    r9 = t77;

    // 0x180d9ddb6: setb bl
    rbx = t78;

    // 0x180d9ddb9: add r9d, ebx
    r9 = t79;

    // 0x180d9ddbc: mov r11, r9
    r11 = v4115;

    // 0x180d9ddbf: shl r11, 0x1f
    r11 = t80;

    // 0x180d9ddc3: or r8, r11
    r8 = t81;

    // 0x180d9ddc6: shr rax, 0x3e
    rax = t82;

    // 0x180d9ddd1: sete r9b
    r9 = t83;

    // 0x180d9ddd5: and bl, r9b
    rbx = t84;

    // 0x180d9ddd8: add bl, al
    rbx = t85;

    // 0x180d9dde4: and rax, r8
    rax = t86;

    // 0x180d9dde7: movzx r8d, bl
    r8 = t87;

    // 0x180d9ddeb: shl r8, 0x3e
    r8 = t88;

    // 0x180d9ddef: sub rax, r13
    rax = t89;

    // 0x180d9ddf2: add rax, r8
    rax = t90;

    // 0x180d9ddf5: sub rax, rsi
    rax = v4198;

    // 0x180d9ddf8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2857;

    // 0x180d9de00: add rax, rsi
    rax = v4065;

    // 0x180d9de35: mov rbx, rcx
    rbx = v4063;

    // 0x180d9de3c: add r11, rsi
    r11 = v4241;

    // 0x180d9de70: sub rsi, r8
    rsi = v4340;

    // 0x180d9de80: mov r15, qword ptr [rbp - 0x38]
    r15 = v3380;

    // 0x180d9de87: add r11, r8
    r11 = v4368;

    // 0x180d9de8a: mov rax, qword ptr [rbp - 0x58]
    rax = v3686;

    // 0x180d9de92: add r11, r9
    r11 = v4376;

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
    r13 = v3900;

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

    // 0x180d9df24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x180d9df2b: sub rcx, rsi
    rcx = v4629;

    // 0x180d9df2e: sub rcx, r12
    rcx = v4631;

    // 0x180d9df31: sub rax, r12
    rax = v4598;

    // 0x180d9df34: add rsi, r12
    rsi = v4625;

    // 0x180d9df3b: add rsi, rcx
    rsi = v4663;

    // 0x180d9df3e: sub rax, rcx
    rax = v4647;

    // 0x180d9df45: add rax, rsi
    rax = v4667;

    // 0x180d9df59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3909;

    // 0x180d9df5d: xor rdi, rsi
    rdi = t91;

    // 0x180d9df60: imul rdi, rsi
    rdi = t92;

    // 0x180d9df64: mov rcx, rdi
    rcx = v4717;

    // 0x180d9df67: shr rcx, 0x3c
    rcx = t93;

    // 0x180d9df6b: mov rax, rdi
    rax = v4717;

    // 0x180d9df6e: shr rax, 0x20
    rax = t94;

    // 0x180d9df72: shr rax, cl
    rax = t95;

    // 0x180d9df75: xor rax, rdi
    rax = t96;

    // 0x180d9df82: mov r9, r11
    r9 = v4430;

    // 0x180d9df85: xor r9, r8
    r9 = v4753;

    // 0x180d9df8c: mov rcx, r9
    rcx = v4764;

    // 0x180d9df93: mov rdi, r9
    rdi = v4764;

    // 0x180d9df9d: imul rax, rsi
    rax = t97;

    // 0x180d9dfa1: xor rax, qword ptr [rbp - 0x40]
    rax = t98;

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
    rdi = t99;

    // 0x180d9e04f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t100;

    // 0x180d9e057: mov r9, rbx
    r9 = v4286;

    // 0x180d9e05d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x180d9e06d: sub rsi, rdi
    rsi = t101;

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
    rsi = v4998;

    // 0x180d9e11c: sub r12, rsi
    r12 = t102;

    // 0x180d9e129: add r15, r12
    r15 = t103;

    // 0x180d9e13a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3408;

    // 0x180d9e141: mov r8, r9
    r8 = v5265;

    // 0x180d9e144: xor r8, rdi
    r8 = t104;

    // 0x180d9e147: imul r8, rdi
    r8 = t105;

    // 0x180d9e14b: mov rcx, r8
    rcx = v5276;

    // 0x180d9e14e: shr rcx, 0x3c
    rcx = t106;

    // 0x180d9e152: mov rax, r8
    rax = v5276;

    // 0x180d9e155: shr rax, 0x20
    rax = t107;

    // 0x180d9e159: shr rax, cl
    rax = t108;

    // 0x180d9e15c: add r15, rsi
    r15 = v5233;

    // 0x180d9e15f: xor rax, r8
    rax = t109;

    // 0x180d9e162: imul rax, rdi
    rax = t110;

    // 0x180d9e170: mov rdi, r9
    rdi = v5265;

    // 0x180d9e173: mov r11, r9
    r11 = v5265;

    // 0x180d9e176: xor rdi, rsi
    rdi = t111;

    // 0x180d9e179: imul rdi, rsi
    rdi = t112;

    // 0x180d9e17d: mov rcx, rdi
    rcx = v5337;

    // 0x180d9e180: shr rcx, 0x3c
    rcx = t113;

    // 0x180d9e184: mov r8, rdi
    r8 = v5337;

    // 0x180d9e187: shr r8, 0x20
    r8 = t114;

    // 0x180d9e18b: shr r8, cl
    r8 = t115;

    // 0x180d9e18e: xor r8, rdi
    r8 = t116;

    // 0x180d9e191: imul r8, rsi
    r8 = t117;

    // 0x180d9e1a4: sub rsi, r15
    rsi = t118;

    // 0x180d9e1b5: mov r12, rsi
    r12 = v5409;

    // 0x180d9e1b8: xor r8, rax
    r8 = t119;

    // 0x180d9e1c7: xor rsi, r8
    rsi = t120;

    // 0x180d9e1ca: setne cl
    rcx = t121;

    // 0x180d9e1db: mov r8, r9
    r8 = v5265;

    // 0x180d9e1de: xor r8, rdi
    r8 = t122;

    // 0x180d9e1e1: imul r8, rdi
    r8 = t123;

    // 0x180d9e1e5: mov rcx, r8
    rcx = v5462;

    // 0x180d9e1e8: shr rcx, 0x3c
    rcx = t124;

    // 0x180d9e1ec: mov r9, r8
    r9 = v5462;

    // 0x180d9e1ef: shr r9, 0x20
    r9 = t125;

    // 0x180d9e1f3: shr r9, cl
    r9 = t126;

    // 0x180d9e1f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3765;

    // 0x180d9e1fa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3780;

    // 0x180d9e202: xor r9, r8
    r9 = t127;

    // 0x180d9e205: imul r9, rdi
    r9 = t128;

    // 0x180d9e209: xor r9, rax
    r9 = t129;

    // 0x180d9e218: xor rcx, r9
    rcx = t130;

    // 0x180d9e21b: setne dl
    rdx = t131;

    // 0x180d9e225: or rcx, rsi
    rcx = t132;

    // 0x180d9e228: sete dl
    rdx = t133;

    // 0x180d9e238: mov rdi, r11
    rdi = v5328;

    // 0x180d9e23b: xor rdi, rsi
    rdi = t134;

    // 0x180d9e23e: imul rdi, rsi
    rdi = t135;

    // 0x180d9e242: mov rcx, rdi
    rcx = v5576;

    // 0x180d9e245: shr rcx, 0x3c
    rcx = t136;

    // 0x180d9e249: mov r8, rdi
    r8 = v5576;

    // 0x180d9e24c: shr r8, 0x20
    r8 = t137;

    // 0x180d9e250: shr r8, cl
    r8 = t138;

    // 0x180d9e253: xor r8, rdi
    r8 = t139;

    // 0x180d9e256: imul r8, rsi
    r8 = t140;

    // 0x180d9e25a: xor r8, rax
    r8 = t141;

    // 0x180d9e26c: setne sil
    rsi = t142;

    // 0x180d9e27c: sete sil
    rsi = t143;

    // 0x180d9e285: mov r9, rsi
    r9 = v5659;

    // 0x180d9e299: mov rsi, r11
    rsi = v5328;

    // 0x180d9e29c: xor rsi, rdx
    rsi = t144;

    // 0x180d9e29f: imul rsi, rdx
    rsi = t145;

    // 0x180d9e2a3: mov rcx, rsi
    rcx = v5690;

    // 0x180d9e2a6: shr rcx, 0x3c
    rcx = t146;

    // 0x180d9e2aa: mov rdi, rsi
    rdi = v5690;

    // 0x180d9e2ad: shr rdi, 0x20
    rdi = t147;

    // 0x180d9e2b1: shr rdi, cl
    rdi = t148;

    // 0x180d9e2b4: xor rdi, rsi
    rdi = t149;

    // 0x180d9e2b7: imul rdi, rdx
    rdi = t150;

    // 0x180d9e2bb: xor rdi, rax
    rdi = t151;

    // 0x180d9e2c2: mov rax, rdi
    rax = v5730;

    // 0x180d9e2c5: sub rax, r15
    rax = t152;

    // 0x180d9e2cf: sub rax, r12
    rax = v5750;

    // 0x180d9e2dc: add r11, rax
    r11 = t153;

    // 0x180d9e2e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3434;

    // 0x180d9e2f0: mov rsi, r14
    rsi = v5789;

    // 0x180d9e2f3: xor rsi, rax
    rsi = v5787;

    // 0x180d9e2fa: mov rcx, rsi
    rcx = v5800;

    // 0x180d9e301: mov rdx, rsi
    rdx = v5800;

    // 0x180d9e318: mov r8, r14
    r8 = v5789;

    // 0x180d9e31b: xor r8, rsi
    r8 = v5836;

    // 0x180d9e322: mov rcx, r8
    rcx = v5847;

    // 0x180d9e329: mov rdi, r8
    rdi = v5847;

    // 0x180d9e342: mov rsi, rbx
    rsi = v5006;

    // 0x180d9e34c: mov r10, r13
    r10 = v4495;

    // 0x180d9e359: add r8, r15
    r8 = v5305;

    // 0x180d9e366: sub r9, r8
    r9 = t154;

    // 0x180d9e397: mov rax, r14
    rax = v5789;

    // 0x180d9e39a: xor rax, r10
    rax = v5991;

    // 0x180d9e3a1: mov rcx, rax
    rcx = v6002;

    // 0x180d9e3a8: mov rdi, rax
    rdi = v6002;

    // 0x180d9e3cb: mov rax, qword ptr [rbp - 0x60]
    rax = v4453;

    // 0x180d9e3cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4480;

    // 0x180d9e3e8: mov rdi, r14
    rdi = v5789;

    // 0x180d9e3eb: mov rax, r14
    rax = v5789;

    // 0x180d9e3ee: xor rax, r10
    rax = v6085;

    // 0x180d9e3f5: mov rcx, rax
    rcx = v6098;

    // 0x180d9e3fc: mov r14, rax
    r14 = v6098;

    // 0x180d9e410: mov r12, qword ptr [rbp - 0x30]
    r12 = v4390;

    // 0x180d9e414: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4687;

    // 0x180d9e450: xor rdi, rax
    rdi = v6190;

    // 0x180d9e457: mov rcx, rdi
    rcx = v6199;

    // 0x180d9e45e: mov r10, rdi
    r10 = v6199;

    // 0x180d9e472: sub r10, r15
    r10 = t155;

    // 0x180d9e475: sub r10, qword ptr [rbp - 0xc0]
    r10 = v6246;

    // 0x180d9e47c: sub r10, r11
    r10 = v6254;

    // 0x180d9e47f: sub r10, r9
    r10 = v6262;

    // 0x180d9e48c: add rax, r10
    rax = t156;

    // 0x180d9e48f: add r8, qword ptr [rbp - 0xb8]
    r8 = t157;

    // 0x180d9e496: add r8, r9
    r8 = v6288;

    // 0x180d9e4a3: add rcx, r8
    rcx = t158;

    // 0x180d9e4ae: add rcx, rax
    rcx = v6306;

    // 0x180d9e4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x180d9e4c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3909;

    // 0x180d9e4ca: sub rcx, r9
    rcx = t159;

    // 0x180d9e4d7: add rax, rcx
    rax = t160;

    // 0x180d9e4da: mov r10, qword ptr [rbp - 0x38]
    r10 = v5155;

    // 0x180d9e4de: mov rcx, r10
    rcx = v6379;

    // 0x180d9e4e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5025;

    // 0x180d9e4e5: or rcx, rsi
    rcx = v6383;

    // 0x180d9e4f0: add rax, r9
    rax = v6359;

    // 0x180d9e4f3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3421;

    // 0x180d9e4fa: sub r14, rax
    r14 = t161;

    // 0x180d9e4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5396;

    // 0x180d9e508: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3315;

    // 0x180d9e50f: sub rcx, rax
    rcx = t162;

    // 0x180d9e512: sub rcx, r14
    rcx = v6433;

    // 0x180d9e515: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5659;

    // 0x180d9e520: mov rdx, rcx
    rdx = v6451;

    // 0x180d9e530: sub rcx, rax
    rcx = t163;

    // 0x180d9e533: sub rcx, r14
    rcx = v6466;

    // 0x180d9e536: sub rcx, rdx
    rcx = v6474;

    // 0x180d9e543: add r8, rcx
    r8 = t164;

    // 0x180d9e546: add r14, rax
    r14 = v6407;

    // 0x180d9e549: add r14, rdx
    r14 = v6500;

    // 0x180d9e54c: or r12, qword ptr [rbp - 0x48]
    r12 = v5941;

    // 0x180d9e554: add r14, r8
    r14 = v6508;

    // 0x180d9e557: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5640;

    // 0x180d9e55e: or rcx, qword ptr [rbp - 0x78]
    rcx = t165;

    // 0x180d9e562: mov rax, qword ptr [rbp - 0xd8]
    rax = v5536;

    // 0x180d9e569: or rax, rcx
    rax = t166;

    // 0x180d9e56c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5438;

    // 0x180d9e570: or rcx, rax
    rcx = t167;

    // 0x180d9e573: mov rax, qword ptr [rbp - 0x118]
    rax = v3328;

    // 0x180d9e57a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6070;

    // 0x180d9e57e: sub rdx, rax
    rdx = t168;

    // 0x180d9e581: or rcx, r12
    rcx = v6555;

    // 0x180d9e584: imul rcx, rdx
    rcx = t169;

    // 0x180d9e588: add rcx, rax
    rcx = t170;

    // 0x180d9e58f: mov rcx, r9
    rcx = v6359;

    // 0x180d9e592: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3511;

    // 0x180d9e596: sub rcx, rdx
    rcx = v6604;

    // 0x180d9e599: mov rax, r10
    rax = v6379;

    // 0x180d9e59c: or rax, rdi
    rax = v6425;

    // 0x180d9e5a3: or rax, rsi
    rax = v6383;

    // 0x180d9e5aa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3341;

    // 0x180d9e5ae: sub rsi, rdx
    rsi = v6647;

    // 0x180d9e5b1: sub rsi, rax
    rsi = v6649;

    // 0x180d9e5b4: sub rcx, rax
    rcx = v6608;

    // 0x180d9e5b7: add rax, rdx
    rax = v6606;

    // 0x180d9e5be: add rax, rsi
    rax = v6681;

    // 0x180d9e5c1: sub rcx, rsi
    rcx = v6665;

    // 0x180d9e5c8: add rcx, rax
    rcx = v6685;

    // 0x180d9e5e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v5131;

    // 0x180d9e5f7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3408;

    // 0x180d9e5fe: xor rcx, r10
    rcx = t171;

    // 0x180d9e601: mov r13, qword ptr [rbp - 0x130]
    r13 = v3354;

    // 0x180d9e608: mov r15, r13
    r15 = v6761;

    // 0x180d9e60b: sub r15, rcx
    r15 = t172;

    // 0x180d9e60e: mov rsi, r12
    rsi = v6516;

    // 0x180d9e611: or rsi, rdi
    rsi = v6425;

    // 0x180d9e614: or rsi, r11
    rsi = v6449;

    // 0x180d9e64b: xor r9, r10
    r9 = t173;

    // 0x180d9e655: or rax, rsi
    rax = v6864;

    // 0x180d9e65c: imul r15, rax
    r15 = v6765;

    // 0x180d9e660: add r15, rcx
    r15 = t174;

    // 0x180d9e663: sub rcx, r9
    rcx = t175;

    // 0x180d9e66b: add rcx, r9
    rcx = v6843;

    // 0x180d9e66e: mov rax, r13
    rax = v6761;

    // 0x180d9e671: sub rax, rcx
    rax = t176;

    // 0x180d9e674: mov rdx, rax
    rdx = v6918;

    // 0x180d9e67b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3382;

    // 0x180d9e682: sub rsi, rcx
    rsi = t177;

    // 0x180d9e685: sub rsi, rdx
    rsi = v6934;

    // 0x180d9e688: sub rax, rdx
    rax = v6918;

    // 0x180d9e68b: add rdx, rcx
    rdx = v6908;

    // 0x180d9e692: mov r13, r11
    r13 = v6449;

    // 0x180d9e695: sub rax, rsi
    rax = v6950;

    // 0x180d9e698: add rdx, rsi
    rdx = v6958;

    // 0x180d9e69f: add rdx, rax
    rdx = v6980;

    // 0x180d9e6ac: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4430;

    // 0x180d9e6b3: mov rbx, rsi
    rbx = v7002;

    // 0x180d9e6b6: xor rbx, r9
    rbx = v7000;

    // 0x180d9e6bd: mov rcx, rbx
    rcx = v7013;

    // 0x180d9e6c4: mov r10, rbx
    r10 = v7013;

    // 0x180d9e6cb: shr r10, cl
    r10 = v7028;

    // 0x180d9e6d8: mov r8, rsi
    r8 = v7002;

    // 0x180d9e6db: xor r8, r11
    r8 = v7042;

    // 0x180d9e6e2: mov rcx, r8
    rcx = v7053;

    // 0x180d9e6e9: mov rax, r8
    rax = v7053;

    // 0x180d9e71b: mov r10, rsi
    r10 = v7002;

    // 0x180d9e71e: xor r10, r8
    r10 = v7120;

    // 0x180d9e725: mov rcx, r10
    rcx = v7131;

    // 0x180d9e72c: mov r11, r10
    r11 = v7131;

    // 0x180d9e757: mov r10, rsi
    r10 = v7002;

    // 0x180d9e75a: xor r10, r8
    r10 = v7187;

    // 0x180d9e761: mov rcx, r10
    rcx = v7198;

    // 0x180d9e768: mov r11, r10
    r11 = v7198;

    // 0x180d9e78c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3367;

    // 0x180d9e793: mov r9, rsi
    r9 = v7002;

    // 0x180d9e796: sub rcx, rsi
    rcx = v7261;

    // 0x180d9e799: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6866;

    // 0x180d9e79d: imul rcx, rdi
    rcx = v7265;

    // 0x180d9e7a1: add rcx, rsi
    rcx = v7275;

    // 0x180d9e7a4: mov r11, qword ptr [rbp - 0x148]
    r11 = v3447;

    // 0x180d9e7ab: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3395;

    // 0x180d9e7b2: sub rsi, r11
    rsi = v7289;

    // 0x180d9e7b5: imul rsi, rdi
    rsi = v7291;

    // 0x180d9e7b9: add rsi, r11
    rsi = v7299;

    // 0x180d9e7bc: mov r8, rsi
    r8 = v7303;

    // 0x180d9e7bf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x180d9e7c6: sub rsi, r11
    rsi = v7313;

    // 0x180d9e7cc: mov r10, qword ptr [rbp - 0x140]
    r10 = v2673;

    // 0x180d9e7d3: mov rax, qword ptr [rbp - 0x18]
    rax = v6329;

    // 0x180d9e7de: mov rax, qword ptr [rbp - 0x10]
    rax = v6585;

    // 0x180d9e7e6: mov rax, qword ptr [rbp - 0x50]
    rax = v6705;

    // 0x180d9e815: mov rcx, r9
    rcx = v7263;

    // 0x180d9e821: mov r8, r9
    r8 = v7263;

    // 0x180d9e82e: mov r14, rcx
    r14 = v7430;

    // 0x180d9e89f: imul rcx, rsi
    rcx = v7315;

    // 0x180d9e8a3: imul rax, rsi
    rax = v7315;

    // 0x180d9e8af: add r11, rcx
    r11 = v7678;

    // 0x180d9e8b5: add r11, rax
    r11 = v7698;

    // 0x180d9e8b8: sub rsi, rax
    rsi = v7706;

    // 0x180d9e8c0: add rsi, r11
    rsi = v7714;

    // 0x180d9e8ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v3511;

    // 0x180d9e8d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3421;

    // 0x180d9e8d8: sub rcx, rax
    rcx = v7757;

    // 0x180d9e8db: imul rcx, rdi
    rcx = v7759;

    // 0x180d9e8df: add rcx, rax
    rcx = v7767;

    // 0x180d9e8e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3434;

    // 0x180d9e8f0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4560;

    // 0x180d9e8f7: sub rcx, rsi
    rcx = v7790;

    // 0x180d9e8fa: mov rax, rcx
    rax = v7794;

    // 0x180d9e8fd: mov rdi, rcx
    rdi = v7794;

    // 0x180d9e900: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3205;

    // 0x180d9e90b: mov rcx, r8
    rcx = v7753;

    // 0x180d9e90e: sub rcx, rsi
    rcx = v7812;

    // 0x180d9e911: sub rcx, rax
    rcx = v7814;

    // 0x180d9e919: mov r8, rcx
    r8 = v7830;

    // 0x180d9e91c: add rcx, rax
    rcx = v7808;

    // 0x180d9e91f: add rsi, rcx
    rsi = v7836;

    // 0x180d9e922: sub rdi, rcx
    rdi = v7804;

    // 0x180d9e925: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5396;

    // 0x180d9e92c: or rcx, r13
    rcx = v6970;

    // 0x180d9e933: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4598;

    // 0x180d9e93a: sub rcx, rax
    rcx = v7873;

    // 0x180d9e93d: sub rcx, r8
    rcx = v7875;

    // 0x180d9e940: add rsi, rdi
    rsi = v7869;

    // 0x180d9e943: sub rcx, rdi
    rcx = v7883;

    // 0x180d9e94a: add rcx, rsi
    rcx = v7891;

    // 0x180d9e954: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4797;

    // 0x180d9e95b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5730;

    // 0x180d9e95f: sub rsi, rcx
    rsi = t178;

    // 0x180d9e96c: add rax, rsi
    rax = t179;

    // 0x180d9e96f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t180;

    // 0x180d9e976: mov rsi, rcx
    rsi = v7952;

    // 0x180d9e983: add rcx, rsi
    rcx = t181;

    // 0x180d9e98a: add rcx, rax
    rcx = v7964;

    // 0x180d9e99e: imul rcx, rdx
    rcx = t182;

    // 0x180d9e9ac: add rax, rcx
    rax = t183;

    // 0x180d9e9b4: sub rcx, rax
    rcx = v7997;

    // 0x180d9e9c1: add rdx, rcx
    rdx = t184;

    // 0x180d9e9c9: sub rcx, rdx
    rcx = v8015;

    // 0x180d9e9d6: add rsi, rcx
    rsi = t185;

    // 0x180d9e9dd: sub rcx, rsi
    rcx = v8037;

    // 0x180d9e9ea: add rdi, rcx
    rdi = t186;

    // 0x180d9e9f2: sub rcx, rdi
    rcx = v8059;

    // 0x180d9e9ff: add r8, rcx
    r8 = t187;

    // 0x180d9ea07: add rax, qword ptr [rbp - 0x160]
    rax = v3283;

    // 0x180d9ea0e: add rax, rdx
    rax = v8103;

    // 0x180d9ea11: add rax, rsi
    rax = v8111;

    // 0x180d9ea14: add rax, rdi
    rax = v8119;

    // 0x180d9ea17: add rax, r8
    rax = v8127;

    // 0x180d9ea24: add rcx, rax
    rcx = t188;

    // 0x180d9ea27: add rcx, qword ptr [rbp - 0x18]
    rcx = t189;

    // 0x180d9ea2b: mov r12, r10
    r12 = v7330;

    // 0x180d9ea35: pop rbp
    rbp = v2057;

    // 0x1803e7d9a: mov rsp, r12
    rsp = v8161;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6527;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7356;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7369;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6888;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7279;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6992;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7311;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7734;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7771;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7911;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v8195;

    // 0x180019c53: mov rbp, rdx
    rbp = v8205;

    // 0x180019c56: mov rsi, rcx
    rsi = v8203;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6131;

    // 0x180019c6b: mov rdi, r9
    rdi = v8217;

    // 0x180019c6e: imul rdi, rdx
    rdi = t190;

    // 0x180019c72: mov r8, rdi
    r8 = v8383;

    // 0x180019c75: shr r8, 0x20
    r8 = t191;

    // 0x180019c79: mov rcx, rdi
    rcx = v8383;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t192;

    // 0x180019c80: shr r8, cl
    r8 = t193;

    // 0x180019e8d: pop rbx
    rbx = v8223;

    // 0x180019e8e: pop rbp
    rbp = v8245;

    // 0x180019e8f: pop rdi
    rdi = v8189;

    // 0x180019e90: pop rsi
    rsi = v8231;

    // 0x180019e91: pop r12
    r12 = v8225;

    // 0x180019e93: pop r13
    r13 = v8235;

    // 0x180019e95: pop r14
    r14 = v8215;

    // 0x180019e97: pop r15
    r15 = v8211;

    // 0x180390143: pop rax
    rax = v8243;

    // 0x18039025e: pop rbx
    rbx = v8429;

    // 0x18039025f: pop rax
    rax = v8518;

    // 0x1803901b4: pop rax
    rax = v8645;

    // 0x18021b957: mov rax, qword ptr [r12]
    rax = v9072;

    // 0x1801c3276: mov rbp, rsp
    rbp = v9178;

    // 0x1801c3280: mov rax, qword ptr [r12]
    rax = v9105;

    // 0x1801c3288: mov r11, qword ptr [r12 + 8]
    r11 = v8435;

    // 0x1801c328d: mov rax, qword ptr [r12 + 0x38]
    rax = v8405;

    // 0x1801c3296: mov rax, qword ptr [r12 + 0xc0]
    rax = v8793;

    // 0x1801c329e: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v9139;

    // 0x1801c32c6: lea ecx, [r11 + 8]
    rcx = t194;

    // 0x1801c32ca: and ecx, 0xffffff
    rcx = t195;

    // 0x1801c32d0: mov rdx, r11
    rdx = v9213;

    // 0x1801c32d3: shr rdx, 0x18
    rdx = t196;

    // 0x1801c32dc: setb bl
    rbx = t197;

    // 0x1801c32df: add edx, ebx
    rdx = t198;

    // 0x1801c32e1: mov r8, rdx
    r8 = v9298;

    // 0x1801c32e4: shl r8, 0x18
    r8 = t199;

    // 0x1801c32e8: or rcx, r8
    rcx = t200;

    // 0x1801c32eb: mov r8, r11
    r8 = v9213;

    // 0x1801c32ee: shr r8, 0x30
    r8 = t201;

    // 0x1801c32fb: sete r9b
    r9 = t202;

    // 0x1801c32ff: and r9d, ebx
    r9 = t203;

    // 0x1801c3302: add r9d, r8d
    r9 = t204;

    // 0x1801c3305: shl r9, 0x30
    r9 = t205;

    // 0x1801c3313: and rdx, rcx
    rdx = t206;

    // 0x1801c3323: mov r10, r8
    r10 = v9382;

    // 0x1801c3329: add r10, rdx
    r10 = t207;

    // 0x1801c332c: add r10, r9
    r10 = t208;

    // 0x1801c332f: imul r10, rdi
    r10 = v9408;

    // 0x1801c334c: mov rcx, rdx
    rcx = v9439;

    // 0x1801c3355: sub r8, r10
    r8 = t209;

    // 0x1801c335f: add rsi, r10
    rsi = t210;

    // 0x1801c3362: add rsi, r8
    rsi = v9479;

    // 0x1801c3379: imul r8, r13
    r8 = v9506;

    // 0x1801c338d: mov r8, qword ptr [r12 + 0x78]
    r8 = v8398;

    // 0x1801c3396: mov r8, qword ptr [r12 + 0x80]
    r8 = v8379;

    // 0x1801c33a2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v8450;

    // 0x1801c33ae: mov r8, qword ptr [r12 + 0xc8]
    r8 = v8217;

    // 0x1801c33ba: mov r8, qword ptr [r12 + 0xf0]
    r8 = v8642;

    // 0x1801c33c6: mov r8, qword ptr [r12 + 0x170]
    r8 = v8806;

    // 0x1801c33d2: mov r8, qword ptr [r12 + 0x198]
    r8 = v9124;

    // 0x1801c341a: mov r8, rdx
    r8 = v9439;

    // 0x1801c341d: sub r8, r10
    r8 = v9685;

    // 0x1801c3420: imul r8, rdi
    r8 = v9687;

    // 0x1801c3424: mov r14d, dword ptr [r8 + r10]
    r14 = t211;

    // 0x1801c3430: imul r8, rdi
    r8 = v9713;

    // 0x1801c343c: lea r8, [r11 + 8]
    r8 = t212;

    // 0x1801c344a: and r10, r8
    r10 = t213;

    // 0x1801c344d: mov r8, r11
    r8 = v9213;

    // 0x1801c3450: shr r8, 0x25
    r8 = t214;

    // 0x1801c3458: adc r8d, 0
    r8 = t215;

    // 0x1801c345c: shl r8, 0x25
    r8 = t216;

    // 0x1801c3460: or r8, r10
    r8 = t217;

    // 0x1801c34a7: sub rax, r8
    rax = t218;

    // 0x1801c34aa: add r10, rax
    r10 = t219;

    // 0x1801c34ad: imul r10, rdi
    r10 = v9876;

    // 0x1801c34b1: sub rdx, r8
    rdx = t220;

    // 0x1801c34b4: lea rax, [r10 + r8]
    rax = t221;

    // 0x1801c34b8: sub rdx, r10
    rdx = t222;

    // 0x1801c34d0: imul rax, rdi
    rax = v9914;

    // 0x1801c34eb: add r11, rdx
    r11 = v9944;

    // 0x1801c34ee: add rsi, r15
    rsi = v9860;

    // 0x1801c34f1: imul rsi, rdi
    rsi = v9964;

    // 0x1801c3510: mov r8, r15
    r8 = v9910;

    // 0x1801c3513: xor r8, rdx
    r8 = v9997;

    // 0x1801c351a: mov rcx, r8
    rcx = v10008;

    // 0x1801c3521: mov rsi, r8
    rsi = v10008;

    // 0x1801c3528: shr rsi, cl
    rsi = v10023;

    // 0x1801c3535: mov r11, r15
    r11 = v9910;

    // 0x1801c3538: xor r11, r9
    r11 = v10037;

    // 0x1801c353f: mov rcx, r11
    rcx = v10048;

    // 0x1801c3546: mov rax, r11
    rax = v10048;

    // 0x1801c3578: mov r8, r15
    r8 = v9910;

    // 0x1801c357b: xor r8, rsi
    r8 = v10116;

    // 0x1801c3582: mov rcx, r8
    rcx = v10127;

    // 0x1801c3589: mov r9, r8
    r9 = v10127;

    // 0x1801c35b4: mov r9, r15
    r9 = v9910;

    // 0x1801c35b7: xor r9, rsi
    r9 = v10183;

    // 0x1801c35be: mov rcx, r9
    rcx = v10194;

    // 0x1801c35c5: mov r11, r9
    r11 = v10194;

    // 0x1801c35cc: shr r11, cl
    r11 = v10209;

    // 0x1801c35f9: mov r9, r15
    r9 = v9910;

    // 0x1801c35fc: xor r9, r8
    r9 = v10266;

    // 0x1801c3603: mov rcx, r9
    rcx = v10277;

    // 0x1801c360a: mov r11, r9
    r11 = v10277;

    // 0x1801c363c: mov r10, qword ptr [rbp - 8]
    r10 = v9607;

    // 0x1801c3640: mov r9, r10
    r9 = v10352;

    // 0x1801c3643: xor r9, r8
    r9 = v10350;

    // 0x1801c364a: mov rcx, r9
    rcx = v10363;

    // 0x1801c3651: mov rsi, r9
    rsi = v10363;

    // 0x1801c3658: shr rsi, cl
    rsi = v10378;

    // 0x1801c3670: mov r8, r10
    r8 = v10352;

    // 0x1801c3673: xor r8, rdx
    r8 = v10407;

    // 0x1801c367a: mov rcx, r8
    rcx = v10418;

    // 0x1801c3681: mov r9, r8
    r9 = v10418;

    // 0x1801c36ac: mov r9, r10
    r9 = v10352;

    // 0x1801c36af: xor r9, rdx
    r9 = v10474;

    // 0x1801c36b6: mov rcx, r9
    rcx = v10485;

    // 0x1801c36bd: mov r11, r9
    r11 = v10485;

    // 0x1801c36c4: shr r11, cl
    r11 = v10500;

    // 0x1801c36e8: sub r9, rax
    r9 = v10541;

    // 0x1801c36eb: imul r9, r13
    r9 = v10543;

    // 0x1801c3703: mov rdi, r10
    rdi = v10352;

    // 0x1801c3706: xor rdi, rdx
    rdi = v10571;

    // 0x1801c370d: mov rcx, rdi
    rcx = v10582;

    // 0x1801c3714: mov r8, rdi
    r8 = v10582;

    // 0x1801c373a: mov r8, rdx
    r8 = v10646;

    // 0x1801c3747: mov rdi, r10
    rdi = v10352;

    // 0x1801c374a: xor rdi, rdx
    rdi = v10650;

    // 0x1801c3751: mov rcx, rdi
    rcx = v10661;

    // 0x1801c3758: mov r10, rdi
    r10 = v10661;

    // 0x1801c3777: add r9, rax
    r9 = v10551;

    // 0x1801c377a: mov rax, r10
    rax = v10721;

    // 0x1801c378a: mov r11, qword ptr [rbp - 0x30]
    r11 = v9594;

    // 0x1801c378e: mov r13, r11
    r13 = v10748;

    // 0x1801c3791: xor r13, rdx
    r13 = t223;

    // 0x1801c3794: imul r13, rdx
    r13 = t224;

    // 0x1801c3798: mov rcx, r13
    rcx = v10759;

    // 0x1801c379b: shr rcx, 0x3c
    rcx = t225;

    // 0x1801c379f: mov r14, r13
    r14 = v10759;

    // 0x1801c37a2: shr r14, 0x20
    r14 = t226;

    // 0x1801c37a6: shr r14, cl
    r14 = t227;

    // 0x1801c37c7: sub r8, rdi
    r8 = v10804;

    // 0x1801c37ca: xor r14, r13
    r14 = t228;

    // 0x1801c37cd: imul r14, rdx
    r14 = t229;

    // 0x1801c37db: mov r13, r11
    r13 = v10748;

    // 0x1801c37de: xor r13, rax
    r13 = t230;

    // 0x1801c37e1: imul r13, rax
    r13 = t231;

    // 0x1801c37e5: mov rcx, r13
    rcx = v10842;

    // 0x1801c37e8: shr rcx, 0x3c
    rcx = t232;

    // 0x1801c37ec: mov rdx, r13
    rdx = v10842;

    // 0x1801c37ef: shr rdx, 0x20
    rdx = t233;

    // 0x1801c37f3: shr rdx, cl
    rdx = t234;

    // 0x1801c37f6: xor rdx, r13
    rdx = t235;

    // 0x1801c37f9: imul rdx, rax
    rdx = t236;

    // 0x1801c37fd: xor r14, rdx
    r14 = t237;

    // 0x1801c380a: xor rsi, r14
    rsi = t238;

    // 0x1801c3817: mov rax, r11
    rax = v10748;

    // 0x1801c381a: xor rax, r14
    rax = t239;

    // 0x1801c381d: imul rax, r14
    rax = t240;

    // 0x1801c3821: mov rcx, rax
    rcx = v10909;

    // 0x1801c3824: shr rcx, 0x3c
    rcx = t241;

    // 0x1801c3828: mov r13, rax
    r13 = v10909;

    // 0x1801c382b: shr r13, 0x20
    r13 = t242;

    // 0x1801c382f: shr r13, cl
    r13 = t243;

    // 0x1801c3832: xor r13, rax
    r13 = t244;

    // 0x1801c3835: imul r13, r14
    r13 = t245;

    // 0x1801c3839: xor r13, rdx
    r13 = t246;

    // 0x1801c3846: xor rax, r13
    rax = t247;

    // 0x1801c3849: mov r14, qword ptr [rbp - 0x28]
    r14 = v9230;

    // 0x1801c385d: or rax, rsi
    rax = t248;

    // 0x1801c3860: sete al
    rax = t249;

    // 0x1801c3863: and al, bl
    rax = t250;

    // 0x1801c386f: mov rbx, r11
    rbx = v10748;

    // 0x1801c3872: xor rbx, rsi
    rbx = t251;

    // 0x1801c3875: imul rbx, rsi
    rbx = t252;

    // 0x1801c3879: mov rcx, rbx
    rcx = v11020;

    // 0x1801c387c: shr rcx, 0x3c
    rcx = t253;

    // 0x1801c3880: mov r13, rbx
    r13 = v11020;

    // 0x1801c3883: shr r13, 0x20
    r13 = t254;

    // 0x1801c3887: shr r13, cl
    r13 = t255;

    // 0x1801c388a: xor r13, rbx
    r13 = t256;

    // 0x1801c388d: imul r13, rsi
    r13 = t257;

    // 0x1801c3891: xor r13, rdx
    r13 = t258;

    // 0x1801c38a3: sete bl
    rbx = t259;

    // 0x1801c38b5: xor r11, rax
    r11 = t260;

    // 0x1801c38b8: imul r11, rax
    r11 = t261;

    // 0x1801c38bc: mov rcx, r11
    rcx = v11104;

    // 0x1801c38bf: shr rcx, 0x3c
    rcx = t262;

    // 0x1801c38c3: mov rsi, r11
    rsi = v11104;

    // 0x1801c38c6: shr rsi, 0x20
    rsi = t263;

    // 0x1801c38ca: shr rsi, cl
    rsi = t264;

    // 0x1801c38cd: xor rsi, r11
    rsi = t265;

    // 0x1801c38d0: imul rsi, rax
    rsi = t266;

    // 0x1801c38d4: xor rsi, rdx
    rsi = t267;

    // 0x1801c38d7: sub rsi, r9
    rsi = t268;

    // 0x1801c38da: sub rsi, rdi
    rsi = v11151;

    // 0x1801c38dd: sub rsi, r8
    rsi = v11159;

    // 0x1801c38ea: add rax, rsi
    rax = t269;

    // 0x1801c38ed: mov r13, qword ptr [rbp - 0x50]
    r13 = v9200;

    // 0x1801c38f4: add r9, rdi
    r9 = v11187;

    // 0x1801c38f7: add r9, r8
    r9 = v11195;

    // 0x1801c390b: add rcx, rax
    rcx = v11213;

    // 0x1801c3938: mov r8, qword ptr [rbp - 0x20]
    r8 = v9504;

    // 0x1801c393c: imul rsi, r8
    rsi = v11261;

    // 0x1801c3940: mov rax, qword ptr [rbp - 0x78]
    rax = v9215;

    // 0x1801c3944: sub rax, rdx
    rax = t270;

    // 0x1801c3947: sub rax, rsi
    rax = t271;

    // 0x1801c394a: mov rdi, rax
    rdi = v11285;

    // 0x1801c3957: add rax, rdi
    rax = t272;

    // 0x1801c395a: or rbx, qword ptr [rbp - 0x10]
    rbx = v10976;

    // 0x1801c397f: mov rdi, r8
    rdi = v11269;

    // 0x1801c3982: imul r9, r8
    r9 = v11332;

    // 0x1801c3993: mov r8, r9
    r8 = v11342;

    // 0x1801c3996: mov r11, qword ptr [rbp - 0x18]
    r11 = v10692;

    // 0x1801c399e: or r11, rbx
    r11 = v11305;

    // 0x1801c39a5: add rdx, rax
    rdx = v11322;

    // 0x1801c39b1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9635;

    // 0x1801c39b5: sub rdx, r15
    rdx = v11405;

    // 0x1801c39bc: mov rax, qword ptr [rbp - 0x58]
    rax = v9542;

    // 0x1801c39c0: sub rax, r15
    rax = v11419;

    // 0x1801c39c3: sub rax, rdx
    rax = v11421;

    // 0x1801c39c6: add rdx, r15
    rdx = v9910;

    // 0x1801c39cd: add rax, rdx
    rax = v11437;

    // 0x1801c39d5: mov rax, qword ptr [rbp - 0x38]
    rax = v9213;

    // 0x1801c39d9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9555;

    // 0x1801c39dd: sub rdx, rax
    rdx = t273;

    // 0x1801c39e4: add rdx, rax
    rdx = v11468;

    // 0x1801c39ef: mov rax, qword ptr [rbp - 0x70]
    rax = v9568;

    // 0x1801c39f3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9620;

    // 0x1801c39f7: sub rdx, rax
    rdx = t274;

    // 0x1801c39fe: add rdx, rax
    rdx = v11503;

    // 0x1801c3a09: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9581;

    // 0x1801c3a0d: sub rdx, rax
    rdx = t275;

    // 0x1801c3a14: add rdx, rax
    rdx = v11503;

    // 0x1801c3a1f: mov rax, qword ptr [rbp - 0x48]
    rax = v9700;

    // 0x1801c3a23: sub r15, rax
    r15 = t276;

    // 0x1801c3a26: imul r15, rdi
    r15 = v11573;

    // 0x1801c3a2a: mov rdx, qword ptr [rbp - 8]
    rdx = v9607;

    // 0x1801c3a2e: sub rdx, rax
    rdx = t276;

    // 0x1801c3a31: add rax, r15
    rax = t277;

    // 0x1801c3a34: sub rdx, r15
    rdx = t278;

    // 0x1801c3a3b: add rdx, rax
    rdx = v11595;

    // 0x1801c3a5e: sub r8, rsi
    r8 = v11356;

    // 0x1801c3a72: add rsi, qword ptr [rbp - 0x88]
    rsi = v9523;

    // 0x1801c3a79: add rsi, rax
    rsi = v11685;

    // 0x1801c3a93: pop rbp
    rbp = v8432;

    // 0x1803b638a: mov rsp, r12
    rsp = v9068;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8435;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11375;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11449;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11484;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8207;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11519;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8447;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11552;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8642;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8441;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8438;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8444;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11615;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8432;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8249;

    // 0x18006d4e4: mov r14, r8
    r14 = v11751;

    // 0x18006d4e7: mov r12, rdx
    r12 = v11761;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v11759;

    // 0x18006d4f7: mov rdi, r9
    rdi = v11773;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t279;

    // 0x18006d4fe: mov r8, rdi
    r8 = v11937;

    // 0x18006d501: shr r8, 0x20
    r8 = t280;

    // 0x18006d505: mov rcx, rdi
    rcx = v11937;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t281;

    // 0x18006d50c: shr r8, cl
    r8 = t282;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v9976;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v11978;

    // 0x18006d52d: sub rcx, r15
    rcx = v11980;

    // 0x18006d539: xor rdi, r8
    rdi = t283;

    // 0x18006d53c: imul rdi, rdx
    rdi = t284;

    // 0x18006d540: xor rdi, r9
    rdi = t285;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v11976;

    // 0x18006d54f: sub rcx, r12
    rcx = v12030;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v11927;

    // 0x18006d55b: sub rax, r12
    rax = v11978;

    // 0x18006d568: imul rcx, rdi
    rcx = t286;

    // 0x18006d57b: xor r13, rcx
    r13 = t287;

    // 0x18006d57e: mov rbp, rax
    rbp = v12053;

    // 0x18006d581: mov ecx, r13d
    rcx = t288;

    // 0x18006d591: imul rcx, rdi
    rcx = t289;

    // 0x18006d59f: xor rdx, rcx
    rdx = t290;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v12107;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v12114;

    // 0x18006d5a8: add rbp, rax
    rbp = v12053;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = v12051;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t291;

    // 0x18006d5c8: imul rax, rdi
    rax = t292;

    // 0x18006d5db: xor rcx, r9
    rcx = t293;

    // 0x18006d5de: xor rcx, rax
    rcx = t294;

    // 0x18006d5eb: imul rax, rdi
    rax = t295;

    // 0x18006d5f6: sub r8, rax
    r8 = t296;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v12160;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t304;
    *(uint8_t*)0x7fff001fee7e = t305;
    *(uint8_t*)0x7fff001fee7d = t306;
    *(uint8_t*)0x7fff001fee7c = t307;
    *(uint8_t*)0x7fff001fee7b = t308;
    *(uint8_t*)0x7fff001fee7a = t309;
    *(uint8_t*)0x7fff001fee79 = t310;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t318;
    *(uint8_t*)0x7fff001feebe = t319;
    *(uint8_t*)0x7fff001feebd = t320;
    *(uint8_t*)0x7fff001feebc = t321;
    *(uint8_t*)0x7fff001feebb = t322;
    *(uint8_t*)0x7fff001feeba = t323;
    *(uint8_t*)0x7fff001feeb9 = t324;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t325;
    *(uint8_t*)0x7fff001feec6 = t326;
    *(uint8_t*)0x7fff001feec5 = t327;
    *(uint8_t*)0x7fff001feec4 = t328;
    *(uint8_t*)0x7fff001feec3 = t329;
    *(uint8_t*)0x7fff001feec2 = t330;
    *(uint8_t*)0x7fff001feec1 = t331;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t332;
    *(uint8_t*)0x7fff001feee6 = t333;
    *(uint8_t*)0x7fff001feee5 = t334;
    *(uint8_t*)0x7fff001feee4 = t335;
    *(uint8_t*)0x7fff001feee3 = t336;
    *(uint8_t*)0x7fff001feee2 = t337;
    *(uint8_t*)0x7fff001feee1 = t338;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t346;
    *(uint8_t*)0x7fff001fef0e = t347;
    *(uint8_t*)0x7fff001fef0d = t348;
    *(uint8_t*)0x7fff001fef0c = t349;
    *(uint8_t*)0x7fff001fef0b = t350;
    *(uint8_t*)0x7fff001fef0a = t351;
    *(uint8_t*)0x7fff001fef09 = t352;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t367;
    *(uint8_t*)0x7fff001fef7e = t368;
    *(uint8_t*)0x7fff001fef7d = t369;
    *(uint8_t*)0x7fff001fef7c = t370;
    *(uint8_t*)0x7fff001fef7b = t371;
    *(uint8_t*)0x7fff001fef7a = t372;
    *(uint8_t*)0x7fff001fef79 = t373;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t374;
    *(uint8_t*)0x7fff001fefbe = t375;
    *(uint8_t*)0x7fff001fefbd = t376;
    *(uint8_t*)0x7fff001fefbc = t377;
    *(uint8_t*)0x7fff001fefbb = t378;
    *(uint8_t*)0x7fff001fefba = t379;
    *(uint8_t*)0x7fff001fefb9 = t380;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d0f39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cacf32: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cacf43: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d9d951: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d9d985: cmp r15, rax
    *(bytes<0>*)<sym> = 0xab1d43ee996209c5;

    // 0x180d9d98b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2825;

    // 0x180d9d99b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xab1d43ee996209c6;

    // 0x180d9d9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd1430e3632b07432;

    // 0x180d9d9b6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x180d9d9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd1430e3632b07431;

    // 0x180d9da69: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x180d9dac5: cmp r10, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x180d9dad0: and ecx, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x180d9dad5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t390;
    *(uint8_t*)0x7fff001fed8e = t391;
    *(uint8_t*)0x7fff001fed8d = t392;
    *(uint8_t*)0x7fff001fed8c = t393;
    *(uint8_t*)0x7fff001fed8b = t394;
    *(uint8_t*)0x7fff001fed8a = t395;
    *(uint8_t*)0x7fff001fed89 = t396;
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
    *(uint8_t*)0x7fff001fecd7 = t397;
    *(uint8_t*)0x7fff001fecd6 = t398;
    *(uint8_t*)0x7fff001fecd5 = t399;
    *(uint8_t*)0x7fff001fecd4 = t400;
    *(uint8_t*)0x7fff001fecd3 = t401;
    *(uint8_t*)0x7fff001fecd2 = t402;
    *(uint8_t*)0x7fff001fecd1 = t403;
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
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v3315;

    // 0x180d9db47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t411;
    *(uint8_t*)0x7fff001fed1e = t412;
    *(uint8_t*)0x7fff001fed1d = t413;
    *(uint8_t*)0x7fff001fed1c = t414;
    *(uint8_t*)0x7fff001fed1b = t415;
    *(uint8_t*)0x7fff001fed1a = t416;
    *(uint8_t*)0x7fff001fed19 = t417;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x180d9db56: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = v3341;

    // 0x180d9db62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t425;
    *(uint8_t*)0x7fff001fed06 = t426;
    *(uint8_t*)0x7fff001fed05 = t427;
    *(uint8_t*)0x7fff001fed04 = t428;
    *(uint8_t*)0x7fff001fed03 = t429;
    *(uint8_t*)0x7fff001fed02 = t430;
    *(uint8_t*)0x7fff001fed01 = t431;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x180d9db71: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t432;
    *(uint8_t*)0x7fff001fece6 = t433;
    *(uint8_t*)0x7fff001fece5 = t434;
    *(uint8_t*)0x7fff001fece4 = t435;
    *(uint8_t*)0x7fff001fece3 = t436;
    *(uint8_t*)0x7fff001fece2 = t437;
    *(uint8_t*)0x7fff001fece1 = t438;
    *(uint64_t*)0x7fff001fece0 = v3367;

    // 0x180d9db88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t439;
    *(uint8_t*)0x7fff001fecfe = t440;
    *(uint8_t*)0x7fff001fecfd = t441;
    *(uint8_t*)0x7fff001fecfc = t442;
    *(uint8_t*)0x7fff001fecfb = t443;
    *(uint8_t*)0x7fff001fecfa = t444;
    *(uint8_t*)0x7fff001fecf9 = t445;
    *(uint64_t*)0x7fff001fecf8 = v3382;

    // 0x180d9db97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t446;
    *(uint8_t*)0x7fff001fecde = t447;
    *(uint8_t*)0x7fff001fecdd = t448;
    *(uint8_t*)0x7fff001fecdc = t449;
    *(uint8_t*)0x7fff001fecdb = t450;
    *(uint8_t*)0x7fff001fecda = t451;
    *(uint8_t*)0x7fff001fecd9 = t452;
    *(uint64_t*)0x7fff001fecd8 = v3395;

    // 0x180d9dba6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x180d9dbb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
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
    *(bytes<0>*)<sym> = 0x7e62ee2a0ccc1e38;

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
    *(uint64_t*)0x7fff001fee08 = v3765;

    // 0x180d9dcd6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3780;

    // 0x180d9dce3: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x180d9dd14: cmp r9, r8
    *(bytes<0>*)<sym> = t467;

    // 0x180d9dd17: adc r13d, 0
    *(bytes<0>*)<sym> = t468;

    // 0x180d9dd2b: mov ebx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x180d9dd2d: and ebx, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    *(bytes<0>*)<sym> = t471;

    // 0x180d9dd37: and r9d, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x180d9dd46: mov r14d, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x180d9dd49: and r14d, edi
    *(bytes<0>*)<sym> = t474;

    // 0x180d9dd4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x180d9dd4f: adc r11d, 0
    *(bytes<0>*)<sym> = t476;

    // 0x180d9dd5d: and ebx, edi
    *(bytes<0>*)<sym> = t477;

    // 0x180d9dd66: cmp ebx, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x180d9dd88: movzx r9d, r11b
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t481;

    // 0x180d9dda5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v3909;

    // 0x180d9ddb2: cmp r8d, 8
    *(bytes<0>*)<sym> = t489;

    // 0x180d9ddb9: add r9d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x180d9ddca: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t491;

    // 0x180d9dde7: movzx r8d, bl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x180d9de03: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4220;

    // 0x180d9de21: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x180d9de95: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4390;

    // 0x180d9dec6: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t494;
    *(uint8_t*)0x7fff001fedd6 = t495;
    *(uint8_t*)0x7fff001fedd5 = t496;
    *(uint8_t*)0x7fff001fedd4 = t497;
    *(uint8_t*)0x7fff001fedd3 = t498;
    *(uint8_t*)0x7fff001fedd2 = t499;
    *(uint8_t*)0x7fff001fedd1 = t500;
    *(uint64_t*)0x7fff001fedd0 = v4453;

    // 0x180d9ded1: mov qword ptr [rbp - 0x18], rcx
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
    *(uint8_t*)0x7fff001fed0f = 0x2b;
    *(uint8_t*)0x7fff001fed0e = 0x14;
    *(uint8_t*)0x7fff001fed0d = 0x29;
    *(uint8_t*)0x7fff001fed0c = 0xc6;
    *(uint8_t*)0x7fff001fed0b = 0xf2;
    *(uint8_t*)0x7fff001fed0a = 0x94;
    *(uint8_t*)0x7fff001fed09 = 0x97;
    *(uint64_t*)0x7fff001fed08 = v4598;

    // 0x180d9df48: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4687;

    // 0x180d9dfa8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t501;
    *(uint8_t*)0x7fff001fed2e = t502;
    *(uint8_t*)0x7fff001fed2d = t503;
    *(uint8_t*)0x7fff001fed2c = t504;
    *(uint8_t*)0x7fff001fed2b = t505;
    *(uint8_t*)0x7fff001fed2a = t506;
    *(uint8_t*)0x7fff001fed29 = t507;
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
    *(uint64_t*)0x7fff001fedf8 = v5155;

    // 0x180d9e1aa: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5396;

    // 0x180d9e1cd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5438;

    // 0x180d9e1fe: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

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
    *(bytes<0>*)<sym> = t508;

    // 0x180d9e270: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5640;

    // 0x180d9e288: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5659;

    // 0x180d9e2be: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t509;
    *(uint8_t*)0x7fff001fedce = t510;
    *(uint8_t*)0x7fff001fedcd = t511;
    *(uint8_t*)0x7fff001fedcc = t512;
    *(uint8_t*)0x7fff001fedcb = t513;
    *(uint8_t*)0x7fff001fedca = t514;
    *(uint8_t*)0x7fff001fedc9 = t515;
    *(uint64_t*)0x7fff001fedc8 = v5730;

    // 0x180d9e2c8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5413;

    // 0x180d9e36c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5941;

    // 0x180d9e383: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9951470a061120cd;

    // 0x180d9e3c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf1a498c5f141a99;

    // 0x180d9e3d7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6070;

    // 0x180d9e41b: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001ff020 = v6131;

    // 0x180d9e433: cmp r14, rax
    *(bytes<0>*)<sym> = 0x163071fc0b54f45a;

    // 0x180d9e4a6: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6183;

    // 0x180d9e4b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v6329;

    // 0x180d9e4e8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6385;

    // 0x180d9e58b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v6585;

    // 0x180d9e59f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6618;

    // 0x180d9e5cb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6705;

    // 0x180d9e617: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6782;

    // 0x180d9e658: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6866;

    // 0x180d9e7d7: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t530;
    *(uint8_t*)0x7fff001fee46 = t531;
    *(uint8_t*)0x7fff001fee45 = t532;
    *(uint8_t*)0x7fff001fee44 = t533;
    *(uint8_t*)0x7fff001fee43 = t534;
    *(uint8_t*)0x7fff001fee42 = t535;
    *(uint8_t*)0x7fff001fee41 = t536;
    *(uint64_t*)0x7fff001fee40 = v7332;

    // 0x180d9e7da: mov qword ptr [r10 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t537;
    *(uint8_t*)0x7fff001fee7e = t538;
    *(uint8_t*)0x7fff001fee7d = t539;
    *(uint8_t*)0x7fff001fee7c = t540;
    *(uint8_t*)0x7fff001fee7b = t541;
    *(uint8_t*)0x7fff001fee7a = t542;
    *(uint8_t*)0x7fff001fee79 = t543;
    *(uint64_t*)0x7fff001fee78 = v6527;

    // 0x180d9e7e2: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t544;
    *(uint8_t*)0x7fff001feebe = t545;
    *(uint8_t*)0x7fff001feebd = t546;
    *(uint8_t*)0x7fff001feebc = t547;
    *(uint8_t*)0x7fff001feebb = t548;
    *(uint8_t*)0x7fff001feeba = t549;
    *(uint8_t*)0x7fff001feeb9 = t550;
    *(uint64_t*)0x7fff001feeb8 = v7356;

    // 0x180d9e7ea: mov qword ptr [r10 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v7369;

    // 0x180d9e7f1: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t551;
    *(uint8_t*)0x7fff001feee6 = t552;
    *(uint8_t*)0x7fff001feee5 = t553;
    *(uint8_t*)0x7fff001feee4 = t554;
    *(uint8_t*)0x7fff001feee3 = t555;
    *(uint8_t*)0x7fff001feee2 = t556;
    *(uint8_t*)0x7fff001feee1 = t557;
    *(uint64_t*)0x7fff001feee0 = v6888;

    // 0x180d9e7f8: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t558;
    *(uint8_t*)0x7fff001feefe = t559;
    *(uint8_t*)0x7fff001feefd = t560;
    *(uint8_t*)0x7fff001feefc = t561;
    *(uint8_t*)0x7fff001feefb = t562;
    *(uint8_t*)0x7fff001feefa = t563;
    *(uint8_t*)0x7fff001feef9 = t564;
    *(uint64_t*)0x7fff001feef8 = v7279;

    // 0x180d9e7ff: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t565;
    *(uint8_t*)0x7fff001fef0e = t566;
    *(uint8_t*)0x7fff001fef0d = t567;
    *(uint8_t*)0x7fff001fef0c = t568;
    *(uint8_t*)0x7fff001fef0b = t569;
    *(uint8_t*)0x7fff001fef0a = t570;
    *(uint8_t*)0x7fff001fef09 = t571;
    *(uint64_t*)0x7fff001fef08 = v6992;

    // 0x180d9e806: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t572;
    *(uint8_t*)0x7fff001fef36 = t573;
    *(uint8_t*)0x7fff001fef35 = t574;
    *(uint8_t*)0x7fff001fef34 = t575;
    *(uint8_t*)0x7fff001fef33 = t576;
    *(uint8_t*)0x7fff001fef32 = t577;
    *(uint8_t*)0x7fff001fef31 = t578;
    *(uint64_t*)0x7fff001fef30 = v7311;

    // 0x180d9e835: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e83d: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e851: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e85c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9e8c3: mov qword ptr [r10 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v7734;

    // 0x180d9e8e2: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t579;
    *(uint8_t*)0x7fff001fef7e = t580;
    *(uint8_t*)0x7fff001fef7d = t581;
    *(uint8_t*)0x7fff001fef7c = t582;
    *(uint8_t*)0x7fff001fef7b = t583;
    *(uint8_t*)0x7fff001fef7a = t584;
    *(uint8_t*)0x7fff001fef79 = t585;
    *(uint64_t*)0x7fff001fef78 = v7771;

    // 0x180d9e94d: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7911;

    // 0x180d9e98d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v7976;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t593;
    *(uint8_t*)0x7fff001feff6 = t594;
    *(uint8_t*)0x7fff001feff5 = t595;
    *(uint8_t*)0x7fff001feff4 = t596;
    *(uint8_t*)0x7fff001feff3 = t597;
    *(uint8_t*)0x7fff001feff2 = t598;
    *(uint8_t*)0x7fff001feff1 = t599;
    *(uint64_t*)0x7fff001feff0 = v8211;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t600;
    *(uint8_t*)0x7fff001fefee = t601;
    *(uint8_t*)0x7fff001fefed = t602;
    *(uint8_t*)0x7fff001fefec = t603;
    *(uint8_t*)0x7fff001fefeb = t604;
    *(uint8_t*)0x7fff001fefea = t605;
    *(uint8_t*)0x7fff001fefe9 = t606;
    *(uint64_t*)0x7fff001fefe8 = v8215;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t607;
    *(uint8_t*)0x7fff001fefe6 = t608;
    *(uint8_t*)0x7fff001fefe5 = t609;
    *(uint8_t*)0x7fff001fefe4 = t610;
    *(uint8_t*)0x7fff001fefe3 = t611;
    *(uint8_t*)0x7fff001fefe2 = t612;
    *(uint8_t*)0x7fff001fefe1 = t613;
    *(uint64_t*)0x7fff001fefe0 = v8235;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v8225;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t614;
    *(uint8_t*)0x7fff001fefd6 = t615;
    *(uint8_t*)0x7fff001fefd5 = t616;
    *(uint8_t*)0x7fff001fefd4 = t617;
    *(uint8_t*)0x7fff001fefd3 = t618;
    *(uint8_t*)0x7fff001fefd2 = t619;
    *(uint8_t*)0x7fff001fefd1 = t620;
    *(uint64_t*)0x7fff001fefd0 = v8231;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t621;
    *(uint8_t*)0x7fff001fefce = t622;
    *(uint8_t*)0x7fff001fefcd = t623;
    *(uint8_t*)0x7fff001fefcc = t624;
    *(uint8_t*)0x7fff001fefcb = t625;
    *(uint8_t*)0x7fff001fefca = t626;
    *(uint8_t*)0x7fff001fefc9 = t627;
    *(uint64_t*)0x7fff001fefc8 = v8189;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t628;
    *(uint8_t*)0x7fff001fefc6 = t629;
    *(uint8_t*)0x7fff001fefc5 = t630;
    *(uint8_t*)0x7fff001fefc4 = t631;
    *(uint8_t*)0x7fff001fefc3 = t632;
    *(uint8_t*)0x7fff001fefc2 = t633;
    *(uint8_t*)0x7fff001fefc1 = t634;
    *(uint64_t*)0x7fff001fefc0 = v8245;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t635;
    *(uint8_t*)0x7fff001fefbe = t636;
    *(uint8_t*)0x7fff001fefbd = t637;
    *(uint8_t*)0x7fff001fefbc = t638;
    *(uint8_t*)0x7fff001fefbb = t639;
    *(uint8_t*)0x7fff001fefba = t640;
    *(uint8_t*)0x7fff001fefb9 = t641;
    *(uint64_t*)0x7fff001fefb8 = v8223;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v8435;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8243;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8504;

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
    *(uint8_t*)0x7fff001fee7f = t649;
    *(uint8_t*)0x7fff001fee7e = t650;
    *(uint8_t*)0x7fff001fee7d = t651;
    *(uint8_t*)0x7fff001fee7c = t652;
    *(uint8_t*)0x7fff001fee7b = t653;
    *(uint8_t*)0x7fff001fee7a = t654;
    *(uint8_t*)0x7fff001fee79 = t655;
    *(uint64_t*)0x7fff001fee78 = v8405;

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
    *(uint64_t*)0x7fff001fee28 = v8518;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t656;
    *(uint8_t*)0x7fff001fee26 = t657;
    *(uint8_t*)0x7fff001fee25 = t658;
    *(uint8_t*)0x7fff001fee24 = t659;
    *(uint8_t*)0x7fff001fee23 = t660;
    *(uint8_t*)0x7fff001fee22 = t661;
    *(uint8_t*)0x7fff001fee21 = t662;
    *(uint64_t*)0x7fff001fee20 = v8429;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8629;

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
    *(uint8_t*)0x7fff001feebf = t663;
    *(uint8_t*)0x7fff001feebe = t664;
    *(uint8_t*)0x7fff001feebd = t665;
    *(uint8_t*)0x7fff001feebc = t666;
    *(uint8_t*)0x7fff001feebb = t667;
    *(uint8_t*)0x7fff001feeba = t668;
    *(uint8_t*)0x7fff001feeb9 = t669;
    *(uint64_t*)0x7fff001feeb8 = v8398;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8379;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8207;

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
    *(uint8_t*)0x7fff001feee7 = t670;
    *(uint8_t*)0x7fff001feee6 = t671;
    *(uint8_t*)0x7fff001feee5 = t672;
    *(uint8_t*)0x7fff001feee4 = t673;
    *(uint8_t*)0x7fff001feee3 = t674;
    *(uint8_t*)0x7fff001feee2 = t675;
    *(uint8_t*)0x7fff001feee1 = t676;
    *(uint64_t*)0x7fff001feee0 = v8450;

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
    *(uint8_t*)0x7fff001feeff = t677;
    *(uint8_t*)0x7fff001feefe = t678;
    *(uint8_t*)0x7fff001feefd = t679;
    *(uint8_t*)0x7fff001feefc = t680;
    *(uint8_t*)0x7fff001feefb = t681;
    *(uint8_t*)0x7fff001feefa = t682;
    *(uint8_t*)0x7fff001feef9 = t683;
    *(uint64_t*)0x7fff001feef8 = v8447;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8645;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8793;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t684;
    *(uint8_t*)0x7fff001fef0e = t685;
    *(uint8_t*)0x7fff001fef0d = t686;
    *(uint8_t*)0x7fff001fef0c = t687;
    *(uint8_t*)0x7fff001fef0b = t688;
    *(uint8_t*)0x7fff001fef0a = t689;
    *(uint8_t*)0x7fff001fef09 = t690;
    *(uint64_t*)0x7fff001fef08 = v8217;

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
    *(uint8_t*)0x7fff001fef37 = t691;
    *(uint8_t*)0x7fff001fef36 = t692;
    *(uint8_t*)0x7fff001fef35 = t693;
    *(uint8_t*)0x7fff001fef34 = t694;
    *(uint8_t*)0x7fff001fef33 = t695;
    *(uint8_t*)0x7fff001fef32 = t696;
    *(uint8_t*)0x7fff001fef31 = t697;
    *(uint64_t*)0x7fff001fef30 = v8642;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8441;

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
    *(uint8_t*)0x7fff001fef67 = t698;
    *(uint8_t*)0x7fff001fef66 = t699;
    *(uint8_t*)0x7fff001fef65 = t700;
    *(uint8_t*)0x7fff001fef64 = t701;
    *(uint8_t*)0x7fff001fef63 = t702;
    *(uint8_t*)0x7fff001fef62 = t703;
    *(uint8_t*)0x7fff001fef61 = t704;
    *(uint64_t*)0x7fff001fef60 = v8438;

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
    *(uint8_t*)0x7fff001fef7f = t705;
    *(uint8_t*)0x7fff001fef7e = t706;
    *(uint8_t*)0x7fff001fef7d = t707;
    *(uint8_t*)0x7fff001fef7c = t708;
    *(uint8_t*)0x7fff001fef7b = t709;
    *(uint8_t*)0x7fff001fef7a = t710;
    *(uint8_t*)0x7fff001fef79 = t711;
    *(uint64_t*)0x7fff001fef78 = v8444;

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
    *(uint64_t*)0x7fff001fefb0 = v8806;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t712;
    *(uint8_t*)0x7fff001fefbe = t713;
    *(uint8_t*)0x7fff001fefbd = t714;
    *(uint8_t*)0x7fff001fefbc = t715;
    *(uint8_t*)0x7fff001fefbb = t716;
    *(uint8_t*)0x7fff001fefba = t717;
    *(uint8_t*)0x7fff001fefb9 = t718;
    *(uint64_t*)0x7fff001fefb8 = v8432;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8249;

    // 0x1803e7dc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9072;

    // 0x18021b968: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9105;

    // 0x18021b976: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9124;

    // 0x18021b98b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9139;

    // 0x1801c3275: push rbp
    *(uint8_t*)0x7fff001fee37 = t712;
    *(uint8_t*)0x7fff001fee36 = t713;
    *(uint8_t*)0x7fff001fee35 = t714;
    *(uint8_t*)0x7fff001fee34 = t715;
    *(uint8_t*)0x7fff001fee33 = t716;
    *(uint8_t*)0x7fff001fee32 = t717;
    *(uint8_t*)0x7fff001fee31 = t718;
    *(uint64_t*)0x7fff001fee30 = v8432;

    // 0x1801c3284: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa8;
    *(uint8_t*)0x7fff001fede6 = 0x81;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0xa3;
    *(uint8_t*)0x7fff001fede3 = 0xf0;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v9200;

    // 0x1801c3292: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t719;
    *(uint8_t*)0x7fff001fedbe = t720;
    *(uint8_t*)0x7fff001fedbd = t721;
    *(uint8_t*)0x7fff001fedbc = t722;
    *(uint8_t*)0x7fff001fedbb = t723;
    *(uint8_t*)0x7fff001fedba = t724;
    *(uint8_t*)0x7fff001fedb9 = t725;
    *(uint64_t*)0x7fff001fedb8 = v9215;

    // 0x1801c32bf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x85f68772a0ea338;

    // 0x1801c32c6: lea ecx, [r11 + 8]
    *(bytes<0>*)<sym> = t726;

    // 0x1801c32ca: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t727;

    // 0x1801c32d9: cmp ecx, 8
    *(bytes<0>*)<sym> = t728;

    // 0x1801c32df: add edx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x1801c32f5: test edx, 0xffffff
    *(bytes<0>*)<sym> = t730;

    // 0x1801c32ff: and r9d, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x1801c3302: add r9d, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x1801c333f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfef7f4cbb70488b2;

    // 0x1801c337d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9504;

    // 0x1801c3386: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xe2;
    *(uint8_t*)0x7fff001fedae = 0x67;
    *(uint8_t*)0x7fff001fedad = 0xf4;
    *(uint8_t*)0x7fff001fedac = 0x7d;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xcc;
    *(uint8_t*)0x7fff001feda9 = 0xa7;
    *(uint64_t*)0x7fff001feda8 = v9523;

    // 0x1801c3392: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t733;
    *(uint8_t*)0x7fff001fedde = t734;
    *(uint8_t*)0x7fff001feddd = t735;
    *(uint8_t*)0x7fff001feddc = t736;
    *(uint8_t*)0x7fff001feddb = t737;
    *(uint8_t*)0x7fff001fedda = t738;
    *(uint8_t*)0x7fff001fedd9 = t739;
    *(uint64_t*)0x7fff001fedd8 = v9542;

    // 0x1801c339e: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x94;
    *(uint8_t*)0x7fff001fedce = 0xd0;
    *(uint8_t*)0x7fff001fedcd = 0x49;
    *(uint8_t*)0x7fff001fedcc = 0xbb;
    *(uint8_t*)0x7fff001fedcb = 0x13;
    *(uint8_t*)0x7fff001fedca = 0x31;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v9555;

    // 0x1801c33aa: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t740;
    *(uint8_t*)0x7fff001fedc6 = t741;
    *(uint8_t*)0x7fff001fedc5 = t742;
    *(uint8_t*)0x7fff001fedc4 = t743;
    *(uint8_t*)0x7fff001fedc3 = t744;
    *(uint8_t*)0x7fff001fedc2 = t745;
    *(uint8_t*)0x7fff001fedc1 = t746;
    *(uint64_t*)0x7fff001fedc0 = v9568;

    // 0x1801c33b6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t747;
    *(uint8_t*)0x7fff001fedb6 = t748;
    *(uint8_t*)0x7fff001fedb5 = t749;
    *(uint8_t*)0x7fff001fedb4 = t750;
    *(uint8_t*)0x7fff001fedb3 = t751;
    *(uint8_t*)0x7fff001fedb2 = t752;
    *(uint8_t*)0x7fff001fedb1 = t753;
    *(uint64_t*)0x7fff001fedb0 = v9581;

    // 0x1801c33c2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t754;
    *(uint8_t*)0x7fff001fee06 = t755;
    *(uint8_t*)0x7fff001fee05 = t756;
    *(uint8_t*)0x7fff001fee04 = t757;
    *(uint8_t*)0x7fff001fee03 = t758;
    *(uint8_t*)0x7fff001fee02 = t759;
    *(uint8_t*)0x7fff001fee01 = t760;
    *(uint64_t*)0x7fff001fee00 = v9594;

    // 0x1801c33ce: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9607;

    // 0x1801c33da: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xfb;
    *(uint8_t*)0x7fff001fedd6 = 0x97;
    *(uint8_t*)0x7fff001fedd5 = 0x11;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint8_t*)0x7fff001fedd3 = 0xc8;
    *(uint8_t*)0x7fff001fedd2 = 0xd7;
    *(uint8_t*)0x7fff001fedd1 = 0xd4;
    *(uint64_t*)0x7fff001fedd0 = v9620;

    // 0x1801c33ec: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9635;

    // 0x1801c3424: mov r14d, dword ptr [r8 + r10]
    *(bytes<0>*)<sym> = t761;

    // 0x1801c3428: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t762;
    *(uint8_t*)0x7fff001fedee = t763;
    *(uint8_t*)0x7fff001feded = t764;
    *(uint8_t*)0x7fff001fedec = t765;
    *(uint8_t*)0x7fff001fedeb = t457;
    *(uint8_t*)0x7fff001fedea = t458;
    *(uint8_t*)0x7fff001fede9 = t459;
    *(uint64_t*)0x7fff001fede8 = v9700;

    // 0x1801c3434: mov dword ptr [r8 + r9], r14d
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint32_t*)0x7fff001feda0 = v9699;

    // 0x1801c3438: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t766;
    *(uint8_t*)0x7fff001fedfe = t767;
    *(uint8_t*)0x7fff001fedfd = t768;
    *(uint8_t*)0x7fff001fedfc = t769;
    *(uint8_t*)0x7fff001fedfb = t770;
    *(uint8_t*)0x7fff001fedfa = t771;
    *(uint8_t*)0x7fff001fedf9 = t772;
    *(uint64_t*)0x7fff001fedf8 = v9213;

    // 0x1801c3454: cmp r10, 8
    *(bytes<0>*)<sym> = t773;

    // 0x1801c3458: adc r8d, 0
    *(bytes<0>*)<sym> = t774;

    // 0x1801c348a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x36;
    *(uint8_t*)0x7fff001fee0e = 0xde;
    *(uint8_t*)0x7fff001fee0d = 0x8e;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x7b;
    *(uint8_t*)0x7fff001fee0a = 0xcf;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v9230;

    // 0x1801c3502: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9976;

    // 0x1801c362a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x88992ab20e881fa9;

    // 0x1801c3734: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x892cffa9f3cf8bba;

    // 0x1801c3769: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10692;

    // 0x1801c3855: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10976;

    // 0x1801c38a0: cmp r13, rcx
    *(bytes<0>*)<sym> = t775;

    // 0x1801c39a8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xde;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0xfd;
    *(uint8_t*)0x7fff001fee44 = 0x41;
    *(uint8_t*)0x7fff001fee43 = 0xa2;
    *(uint8_t*)0x7fff001fee42 = 0x71;
    *(uint8_t*)0x7fff001fee41 = 0x69;
    *(uint64_t*)0x7fff001fee40 = v11225;

    // 0x1801c39ac: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11375;

    // 0x1801c39d0: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11449;

    // 0x1801c39e7: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t776;
    *(uint8_t*)0x7fff001feec6 = t777;
    *(uint8_t*)0x7fff001feec5 = t778;
    *(uint8_t*)0x7fff001feec4 = t779;
    *(uint8_t*)0x7fff001feec3 = t780;
    *(uint8_t*)0x7fff001feec2 = t781;
    *(uint8_t*)0x7fff001feec1 = t782;
    *(uint64_t*)0x7fff001feec0 = v11484;

    // 0x1801c3a01: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t783;
    *(uint8_t*)0x7fff001feee6 = t784;
    *(uint8_t*)0x7fff001feee5 = t785;
    *(uint8_t*)0x7fff001feee4 = t786;
    *(uint8_t*)0x7fff001feee3 = t787;
    *(uint8_t*)0x7fff001feee2 = t788;
    *(uint8_t*)0x7fff001feee1 = t789;
    *(uint64_t*)0x7fff001feee0 = v11519;

    // 0x1801c3a17: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t790;
    *(uint8_t*)0x7fff001fef0e = t791;
    *(uint8_t*)0x7fff001fef0d = t792;
    *(uint8_t*)0x7fff001fef0c = t793;
    *(uint8_t*)0x7fff001fef0b = t794;
    *(uint8_t*)0x7fff001fef0a = t795;
    *(uint8_t*)0x7fff001fef09 = t796;
    *(uint64_t*)0x7fff001fef08 = v11552;

    // 0x1801c3a3e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t797;
    *(uint8_t*)0x7fff001fefb6 = t798;
    *(uint8_t*)0x7fff001fefb5 = t799;
    *(uint8_t*)0x7fff001fefb4 = t800;
    *(uint8_t*)0x7fff001fefb3 = t801;
    *(uint8_t*)0x7fff001fefb2 = t802;
    *(uint8_t*)0x7fff001fefb1 = t803;
    *(uint64_t*)0x7fff001fefb0 = v11615;

    // 0x1801c3a56: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11644;

    // 0x1803b638d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6392;

    // 0x1803b639a: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1803b639f;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t804;
    *(uint8_t*)0x7fff001feff6 = t805;
    *(uint8_t*)0x7fff001feff5 = t806;
    *(uint8_t*)0x7fff001feff4 = t807;
    *(uint8_t*)0x7fff001feff3 = t808;
    *(uint8_t*)0x7fff001feff2 = t809;
    *(uint8_t*)0x7fff001feff1 = t810;
    *(uint64_t*)0x7fff001feff0 = v11767;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t811;
    *(uint8_t*)0x7fff001fefee = t812;
    *(uint8_t*)0x7fff001fefed = t813;
    *(uint8_t*)0x7fff001fefec = t814;
    *(uint8_t*)0x7fff001fefeb = t815;
    *(uint8_t*)0x7fff001fefea = t816;
    *(uint8_t*)0x7fff001fefe9 = t817;
    *(uint64_t*)0x7fff001fefe8 = v11771;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t818;
    *(uint8_t*)0x7fff001fefe6 = t819;
    *(uint8_t*)0x7fff001fefe5 = t820;
    *(uint8_t*)0x7fff001fefe4 = t821;
    *(uint8_t*)0x7fff001fefe3 = t822;
    *(uint8_t*)0x7fff001fefe2 = t823;
    *(uint8_t*)0x7fff001fefe1 = t824;
    *(uint64_t*)0x7fff001fefe0 = v11791;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11781;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t825;
    *(uint8_t*)0x7fff001fefd6 = t826;
    *(uint8_t*)0x7fff001fefd5 = t827;
    *(uint8_t*)0x7fff001fefd4 = t828;
    *(uint8_t*)0x7fff001fefd3 = t829;
    *(uint8_t*)0x7fff001fefd2 = t830;
    *(uint8_t*)0x7fff001fefd1 = t831;
    *(uint64_t*)0x7fff001fefd0 = v11787;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t832;
    *(uint8_t*)0x7fff001fefce = t833;
    *(uint8_t*)0x7fff001fefcd = t834;
    *(uint8_t*)0x7fff001fefcc = t835;
    *(uint8_t*)0x7fff001fefcb = t836;
    *(uint8_t*)0x7fff001fefca = t837;
    *(uint8_t*)0x7fff001fefc9 = t838;
    *(uint64_t*)0x7fff001fefc8 = v11745;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t839;
    *(uint8_t*)0x7fff001fefc6 = t840;
    *(uint8_t*)0x7fff001fefc5 = t841;
    *(uint8_t*)0x7fff001fefc4 = t842;
    *(uint8_t*)0x7fff001fefc3 = t843;
    *(uint8_t*)0x7fff001fefc2 = t844;
    *(uint8_t*)0x7fff001fefc1 = t845;
    *(uint64_t*)0x7fff001fefc0 = v11801;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t846;
    *(uint8_t*)0x7fff001fefbe = t847;
    *(uint8_t*)0x7fff001fefbd = t848;
    *(uint8_t*)0x7fff001fefbc = t849;
    *(uint8_t*)0x7fff001fefbb = t850;
    *(uint8_t*)0x7fff001fefba = t851;
    *(uint8_t*)0x7fff001fefb9 = t852;
    *(uint64_t*)0x7fff001fefb8 = v11779;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v11927;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v11927;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t853;
    *(uint8_t*)0x7fff001fefb6 = t854;
    *(uint8_t*)0x7fff001fefb5 = t855;
    *(uint8_t*)0x7fff001fefb4 = t856;
    *(uint8_t*)0x7fff001fefb3 = t857;
    *(uint8_t*)0x7fff001fefb2 = t858;
    *(uint8_t*)0x7fff001fefb1 = t859;
    *(uint64_t*)0x7fff001fefb0 = v11929;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12032;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11974;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12051;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t861;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t862;
    *(uint8_t*)0x7fff001fefa6 = t863;
    *(uint8_t*)0x7fff001fefa5 = t864;
    *(uint8_t*)0x7fff001fefa4 = t865;
    *(uint8_t*)0x7fff001fefa3 = t866;
    *(uint8_t*)0x7fff001fefa2 = t867;
    *(uint8_t*)0x7fff001fefa1 = t868;
    *(uint64_t*)0x7fff001fefa0 = v11773;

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
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;
```
