# Devirtualized pseudocode — chain bdll_1803908db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803908db` |
| seed | `0xc5de2092862d2a25` |
| insns_emulated | `2958` |
| expected_insns | `738` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x517165f5becb6c69` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 749 |
| raw mem_writes | 5277 |
| stmts after lifting | 1882 |
| constant-only writes before fold | 893 |
| constant-only writes after fold  | 893 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 425 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x33b53d0d1fdcec74
   rcx = 0x0
   rdx = 0x0
   r12 = 0x98f2ac5228668a7a
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x517165f5becb6c6b
```

## CSE common sub-expressions

```
    t1 = (v2847 - v2801)
    t2 = (v2857 - v2807)
    t3 = (v2867 + v2859)
    t4 = (v2807 + v2801)
    t5 = (v2881 + v2877)
    t6 = (v2899 ^ v2897)
    t7 = (v2901 * v2897)
    t8 = (v2912 >> 0x3c)
    t9 = (v2921 >> 0x20)
   t10 = (v2923 >> (zext<64>(extract<7:0>(v2914)) & 0x3f))
   t11 = (v2939 ^ v2937)
   t12 = (v2941 * v2937)
   t13 = (v2952 >> 0x3c)
   t14 = (v2961 >> 0x20)
   t15 = (v2963 >> (zext<64>(extract<7:0>(v2954)) & 0x3f))
   t16 = (v2930 ^ v2908)
   t17 = (v2977 * v2897)
   t18 = (v2970 ^ v2948)
   t19 = (v2988 * v2937)
   t20 = (v2995 ^ v2984)
   t21 = (v3006 ^ v2999)
   t22 = (v3017 ^ v3015)
   t23 = (v3019 * v3015)
   t24 = (v3030 >> 0x3c)
   t25 = (v3039 >> 0x20)
   t26 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t27 = (v3048 ^ v3026)
   t28 = (v3055 * v3015)
   t29 = (v3062 ^ v2984)
   t30 = (v3073 ^ v3066)
   t31 = (v3075 | v3008)
   t32 = concat(0x0, ((v3094 == 1) ? 0x1 : 0x0))
   t33 = (v3100 ^ v3098)
   t34 = (v3115 * v3098)
   t35 = (v3126 >> 0x3c)
   t36 = (v3135 >> 0x20)
   t37 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t38 = (v3144 ^ v3122)
   t39 = (v3151 * v3098)
   t40 = (v3158 ^ v2984)
   t41 = concat(0x0, ((v3177 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3198)
   t43 = (v3199 * v3217)
   t44 = (v3219 + v2234)
   t45 = zext<?>(v3320)
   t46 = (v3362 - v3355)
   t47 = (v3372 + v3364)
   t48 = (v3355 + v2801)
   t49 = (v3388 + v3384)
   t50 = (v3432 - v3406)
   t51 = (v3442 + v3434)
   t52 = (v3406 + v2801)
   t53 = (v3478 + v3474)
   t54 = (v3547 - v3509)
   t55 = (v3549 - v3543)
   t56 = (v3565 + v3557)
   t57 = (v3509 + v2801)
   t58 = (v3575 + v3543)
   t59 = (v3583 + v3591)
   t60 = (v3625 - v3618)
   t61 = (v3635 + v3627)
   t62 = (v3618 + v2801)
   t63 = (v3662 + v3647)
   t64 = (v2849 - v3691)
   t65 = (v3708 + v3700)
   t66 = (v3691 + v2801)
   t67 = (v3722 + v3718)
   t68 = (v3751 ^ v3749)
   t69 = (v3753 * v3749)
   t70 = (v3764 >> 0x3c)
   t71 = (v3773 >> 0x20)
   t72 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t73 = (v3782 ^ v3760)
   t74 = (v3796 * v3749)
   t75 = (v3838 ^ v2984)
   t76 = (v4005 + v3842)
   t77 = (v4007 * v3199)
   t78 = (v4041 - v4015)
   t79 = (v4051 + v4015)
   t80 = (v4265 - v4257)
   t81 = (v4275 + v4267)
   t82 = (v4287 ^ v4285)
   t83 = (v4289 * v4285)
   t84 = (v4300 >> 0x3c)
   t85 = (v4309 >> 0x20)
   t86 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t87 = (v4318 ^ v4296)
   t88 = (v4337 * v4285)
   t89 = (v4350 ^ v4348)
   t90 = (v4352 * v4348)
   t91 = (v4363 >> 0x3c)
   t92 = (v4372 >> 0x20)
   t93 = (v4374 >> (zext<64>(extract<7:0>(v4365)) & 0x3f))
   t94 = (v4381 ^ v4359)
   t95 = (v4388 * v4348)
   t96 = (v4344 ^ v4395)
   t97 = (v4408 ^ v4406)
   t98 = (v4410 * v4406)
   t99 = (v4421 >> 0x3c)
  t100 = (v4430 >> 0x20)
  t101 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
  t102 = (v4446 ^ v4399)
  t103 = (v4439 ^ v4417)
  t104 = (v4455 * v4406)
  t105 = (v4462 ^ v4395)
  t106 = (v4473 ^ v4466)
  t107 = (v4493 - v4329)
  t108 = (v4475 | v4448)
  t109 = concat(extract<63:8>(v4520), ((v4525 == 1) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v4520), (((v4525 == 1) ? 0x1 : 0x0) & 0x1))
  t111 = (v4538 ^ v4536)
  t112 = (v4540 * v4536)
  t113 = (v4551 >> 0x3c)
  t114 = (v4560 >> 0x20)
  t115 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
  t116 = (v4569 ^ v4547)
  t117 = (v4576 * v4536)
  t118 = (v4583 ^ v4395)
  t119 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v4609)
  t121 = zext<?>(v4612)
  t122 = (v3305 ^ v4631)
  t123 = (v4633 * v4631)
  t124 = (v4644 >> 0x3c)
  t125 = (v4653 >> 0x20)
  t126 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
  t127 = (v4662 ^ v4640)
  t128 = (v4669 * v4631)
  t129 = (v4676 ^ v4395)
  t130 = (v4687 - v4329)
  t131 = (v4689 - v4516)
  t132 = (v4716 + v4697)
  t133 = (v4718 * v4613)
  t134 = concat(extract<63:8>(v4417), 0x1)
  t135 = (v4516 + v4726)
  t136 = (v4974 + v4329)
  t137 = (v4984 - v4976)
  t138 = (v5184 - v4329)
  t139 = (v5191 - v4516)
  t140 = (v5199 - v4726)
  t141 = (v5207 - v5007)
  t142 = (v5223 + v5215)
  t143 = (v4976 + v3179)
  t144 = (v5233 + v5007)
  t145 = (v5249 + v5241)
  t146 = (v5297 - v5295)
  t147 = (v5309 * v5299)
  t148 = (v5315 - v5295)
  t149 = (v5317 - v5311)
  t150 = (v5335 + v5311)
  t151 = (v5295 + v5339)
  t152 = (v5299 - v5339)
  t153 = (v5367 - v5339)
  t154 = (v5382 | v4503)
  t155 = (v5409 * v5355)
  t156 = (v5374 - v5411)
  t157 = (v5423 + v5415)
  t158 = (v5347 + v5411)
  t159 = (v5441 - v5411)
  t160 = (v5433 + v5451)
  t161 = (v5443 - v5451)
  t162 = (v5498 & v5494)
  t163 = (v5500 + v5500)
  t164 = (v5494 + v5496)
  t165 = (v5515 - v5507)
  t166 = (v5535 & v5533)
  t167 = (v5523 & v5533)
  t168 = (v5525 & v5533)
  t169 = (v5558 >> 0x28)
  t170 = (v5567 >> 0x27)
  t171 = zext<?>(v5576)
  t172 = concat(0x0, (((~(v5593) & ~(v5597)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5601)
  t174 = zext<?>(v5617)
  t175 = zext<?>(v5643)
  t176 = zext<?>(v5652)
  t177 = (v5653 << 0x28)
  t178 = (v5661 | v5551)
  t179 = (v5675 - v5668)
  t180 = (v5685 * v5307)
  t181 = (v5668 + v5687)
  t182 = (v5701 - v5691)
  t183 = (v5716 + v5708)
  t184 = (v5687 + v5726)
  t185 = (v5677 - v5730)
  t186 = (v5761 & v5757)
  t187 = zext<?>(v5770)
  t188 = zext<?>(v5773)
  t189 = (v5774 + v5774)
  t190 = (0x28668a7a + v5496)
  t191 = (v5789 & v5757)
  t192 = -(v5781)
  t193 = (v5496 + v5798)
  t194 = (v5806 + 0x28668a7a)
  t195 = (v5808 & v5757)
  t196 = (v5402 * v5738)
  t197 = (v5691 + v5726)
  t198 = (v5827 + v5823)
  t199 = (v5837 >> 0x21)
  t200 = (v5759 >> 0x20)
  t201 = zext<?>(v5853)
  t202 = concat(0x0, (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v5897)
  t204 = zext<?>(v5941)
  t205 = zext<?>(v5950)
  t206 = zext<?>(v5959)
  t207 = (v5960 << 0x21)
  t208 = (v5968 | v5816)
  t209 = concat(extract<63:8>(v5861), 0x0)
  t210 = concat(extract<63:8>(v5861), 0x16)
  t211 = (v6013 - v5975)
  t212 = (v5975 - v5691)
  t213 = (v6035 - v5726)
  t214 = (v6043 - v5823)
  t215 = (v6059 - v5823)
  t216 = (v5829 + v6071)
  t217 = (v6061 - v6071)
  t218 = (v6127 - v6125)
  t219 = (v6137 + v6129)
  t220 = (v6161 - v6153)
  t221 = (v4680 - v6153)
  t222 = (v6175 - v6171)
  t223 = (v6191 + v6183)
  t224 = (v6193 * v4613)
  t225 = (v6153 + v3179)
  t226 = (v6205 + v6171)
  t227 = (v6221 + v6213)
  t228 = (v6223 + v6201)
  t229 = (v6252 * v3199)
  t230 = (v6264 + v6260)
  t231 = (v6260 - v6274)
  t232 = (v6286 + v6278)
  t233 = (v6308 + v6300)
  t234 = (v6310 * v5384)
  t235 = (v6300 - v6318)
  t236 = (v6332 + v6322)
  t237 = (v6322 - v6342)
  t238 = (v6356 + v6354)
  t239 = (v6274 + v3234)
  t240 = (v6378 + v6330)
  t241 = (v6386 + v6342)
  t242 = (v6410 + v6402)
  t243 = (v6412 + v5913)
  t244 = (v6470 * v6604)
  t245 = (v6610 >> 0x20)
  t246 = (v6619 >> 0x3c)
  t247 = (v6612 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t248 = (v6628 ^ v6606)
  t249 = (v6635 * v6604)
  t250 = (v6642 ^ v6600)
  t251 = (v6664 * v6646)
  t252 = -(v6666)
  t253 = (v6682 * v6646)
  t254 = -(v6684)
  t255 = (v6700 * v6646)
  t256 = -(v6702)
  t257 = (v6718 * v6646)
  t258 = (v6724 ^ v6600)
  t259 = (v6726 ^ v6720)
  t260 = (v6740 * v6646)
  t261 = (v6746 - v6742)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2247)
  t319 = extract<55:48>(v2247)
  t320 = extract<47:40>(v2247)
  t321 = extract<39:32>(v2247)
  t322 = extract<31:24>(v2247)
  t323 = extract<23:16>(v2247)
  t324 = extract<15:8>(v2247)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2799)
  t347 = extract<55:48>(v2799)
  t348 = extract<47:40>(v2799)
  t349 = extract<39:32>(v2799)
  t350 = extract<31:24>(v2799)
  t351 = extract<23:16>(v2799)
  t352 = extract<15:8>(v2799)
  t353 = (v3162 - v3169)
  t354 = (extract<31:0>(v3196) & extract<31:0>(v3096))
  t355 = extract<63:56>(v3199)
  t356 = extract<55:48>(v3199)
  t357 = extract<47:40>(v3199)
  t358 = extract<39:32>(v3199)
  t359 = extract<31:24>(v3198)
  t360 = extract<23:16>(v3198)
  t361 = extract<15:8>(v3198)
  t362 = extract<63:56>(v3234)
  t363 = extract<55:48>(v3234)
  t364 = extract<47:40>(v3234)
  t365 = extract<39:32>(v3234)
  t366 = extract<31:24>(v3234)
  t367 = extract<23:16>(v3234)
  t368 = extract<15:8>(v3234)
  t369 = extract<63:56>(v3253)
  t370 = extract<55:48>(v3253)
  t371 = extract<47:40>(v3253)
  t372 = extract<39:32>(v3253)
  t373 = extract<31:24>(v3253)
  t374 = extract<23:16>(v3253)
  t375 = extract<15:8>(v3253)
  t376 = extract<63:56>(v3266)
  t377 = extract<55:48>(v3266)
  t378 = extract<47:40>(v3266)
  t379 = extract<39:32>(v3266)
  t380 = extract<31:24>(v3266)
  t381 = extract<23:16>(v3266)
  t382 = extract<15:8>(v3266)
  t383 = extract<63:56>(v3279)
  t384 = extract<55:48>(v3279)
  t385 = extract<47:40>(v3279)
  t386 = extract<39:32>(v3279)
  t387 = extract<31:24>(v3279)
  t388 = extract<23:16>(v3279)
  t389 = extract<15:8>(v3279)
  t390 = extract<63:56>(v3292)
  t391 = extract<55:48>(v3292)
  t392 = extract<47:40>(v3292)
  t393 = extract<39:32>(v3292)
  t394 = extract<31:24>(v3292)
  t395 = extract<23:16>(v3292)
  t396 = extract<15:8>(v3292)
  t397 = extract<31:0>(v2053)
  t398 = extract<63:56>(v3486)
  t399 = extract<55:48>(v3486)
  t400 = extract<47:40>(v3486)
  t401 = extract<39:32>(v3486)
  t402 = extract<31:24>(v3486)
  t403 = extract<23:16>(v3486)
  t404 = extract<15:8>(v3486)
  t405 = extract<63:56>(v3595)
  t406 = extract<55:48>(v3595)
  t407 = extract<47:40>(v3595)
  t408 = extract<39:32>(v3595)
  t409 = extract<31:24>(v3595)
  t410 = extract<23:16>(v3595)
  t411 = extract<15:8>(v3595)
  t412 = extract<63:56>(v2801)
  t413 = extract<55:48>(v2801)
  t414 = extract<47:40>(v2801)
  t415 = extract<39:32>(v2801)
  t416 = extract<31:24>(v2801)
  t417 = extract<23:16>(v2801)
  t418 = extract<15:8>(v2801)
  t419 = extract<63:56>(v3670)
  t420 = extract<55:48>(v3670)
  t421 = extract<47:40>(v3670)
  t422 = extract<39:32>(v3670)
  t423 = extract<31:24>(v3670)
  t424 = extract<23:16>(v3670)
  t425 = extract<15:8>(v3670)
  t426 = extract<63:56>(v3730)
  t427 = extract<55:48>(v3730)
  t428 = extract<47:40>(v3730)
  t429 = extract<39:32>(v3730)
  t430 = extract<31:24>(v3730)
  t431 = extract<23:16>(v3730)
  t432 = extract<15:8>(v3730)
  t433 = extract<63:56>(v3842)
  t434 = extract<55:48>(v3842)
  t435 = extract<47:40>(v3842)
  t436 = extract<39:32>(v3842)
  t437 = extract<31:24>(v3842)
  t438 = extract<23:16>(v3842)
  t439 = extract<15:8>(v3842)
  t440 = (v4587 - v4594)
  t441 = (((v4525 == 1) ? 0x1 : 0x0) & 0x1)
  t442 = zext<?>(v4608)
  t443 = (extract<31:0>(v4606) & v4609)
  t444 = extract<63:56>(v4613)
  t445 = extract<55:48>(v4613)
  t446 = extract<47:40>(v4613)
  t447 = extract<39:32>(v4613)
  t448 = extract<31:24>(v4612)
  t449 = extract<23:16>(v4612)
  t450 = extract<15:8>(v4612)
  t451 = extract<63:56>(v4516)
  t452 = extract<55:48>(v4516)
  t453 = extract<47:40>(v4516)
  t454 = extract<39:32>(v4516)
  t455 = extract<31:24>(v4516)
  t456 = extract<23:16>(v4516)
  t457 = extract<15:8>(v4516)
  t458 = extract<63:56>(v5276)
  t459 = extract<55:48>(v5276)
  t460 = extract<47:40>(v5276)
  t461 = extract<39:32>(v5276)
  t462 = extract<31:24>(v5276)
  t463 = extract<23:16>(v5276)
  t464 = extract<15:8>(v5276)
  t465 = extract<63:56>(v5384)
  t466 = extract<55:48>(v5384)
  t467 = extract<47:40>(v5384)
  t468 = extract<39:32>(v5384)
  t469 = extract<31:24>(v5384)
  t470 = extract<23:16>(v5384)
  t471 = extract<15:8>(v5384)
  t472 = extract<63:56>(v5475)
  t473 = extract<55:48>(v5475)
  t474 = extract<47:40>(v5475)
  t475 = extract<39:32>(v5475)
  t476 = extract<31:24>(v5475)
  t477 = extract<23:16>(v5475)
  t478 = extract<15:8>(v5475)
  t479 = (extract<31:0>(v5569) & 0xa245a6)
  t480 = (v5551 - v5544)
  t481 = (extract<31:0>(v5599) | v5576)
  t482 = (v5544 - v5537)
  t483 = (extract<31:0>(v5560) + zext<?>(v5611))
  t484 = extract<63:56>(v5628)
  t485 = extract<55:48>(v5628)
  t486 = extract<47:40>(v5628)
  t487 = extract<39:32>(v5628)
  t488 = extract<31:24>(v5628)
  t489 = extract<23:16>(v5628)
  t490 = extract<15:8>(v5628)
  t491 = (v5617 - v5601)
  t492 = (v5643 + 0x5122d3)
  t493 = extract<63:56>(v5738)
  t494 = extract<55:48>(v5738)
  t495 = extract<47:40>(v5738)
  t496 = extract<39:32>(v5738)
  t497 = extract<31:24>(v5738)
  t498 = extract<23:16>(v5738)
  t499 = extract<15:8>(v5738)
  t500 = extract<31:0>(v5759)
  t501 = (v5770 & 0x28668a7a)
  t502 = (extract<31:0>(v5846) & 0x18f2ac52)
  t503 = (v5816 - v5791)
  t504 = extract<63:56>(v5882)
  t505 = extract<55:48>(v5882)
  t506 = extract<47:40>(v5882)
  t507 = extract<39:32>(v5882)
  t508 = extract<31:24>(v5882)
  t509 = extract<23:16>(v5882)
  t510 = extract<15:8>(v5882)
  t511 = (extract<31:0>(v5878) | v5853)
  t512 = (v5791 - v5763)
  t513 = extract<63:56>(v5913)
  t514 = extract<55:48>(v5913)
  t515 = extract<47:40>(v5913)
  t516 = extract<39:32>(v5913)
  t517 = extract<31:24>(v5913)
  t518 = extract<23:16>(v5913)
  t519 = extract<15:8>(v5913)
  t520 = extract<63:56>(v5928)
  t521 = extract<55:48>(v5928)
  t522 = extract<47:40>(v5928)
  t523 = extract<39:32>(v5928)
  t524 = extract<31:24>(v5928)
  t525 = extract<23:16>(v5928)
  t526 = extract<15:8>(v5928)
  t527 = (extract<31:0>(v5839) + zext<?>(v5907))
  t528 = (v5941 - v5897)
  t529 = (v5950 + 0x4c795629)
  t530 = extract<63:56>(v6095)
  t531 = extract<55:48>(v6095)
  t532 = extract<47:40>(v6095)
  t533 = extract<39:32>(v6095)
  t534 = extract<31:24>(v6095)
  t535 = extract<23:16>(v6095)
  t536 = extract<15:8>(v6095)
  t537 = extract<63:56>(v6027)
  t538 = extract<55:48>(v6027)
  t539 = extract<47:40>(v6027)
  t540 = extract<39:32>(v6027)
  t541 = extract<31:24>(v6027)
  t542 = extract<23:16>(v6027)
  t543 = extract<15:8>(v6027)
  t544 = extract<63:56>(v6231)
  t545 = extract<55:48>(v6231)
  t546 = extract<47:40>(v6231)
  t547 = extract<31:24>(v6231)
  t548 = extract<23:16>(v6231)
  t549 = extract<15:8>(v6231)
  t550 = extract<63:56>(v6476)
  t551 = extract<55:48>(v6476)
  t552 = extract<47:40>(v6476)
  t553 = extract<39:32>(v6476)
  t554 = extract<31:24>(v6476)
  t555 = extract<23:16>(v6476)
  t556 = extract<15:8>(v6476)
  t557 = extract<63:56>(v6480)
  t558 = extract<55:48>(v6480)
  t559 = extract<47:40>(v6480)
  t560 = extract<39:32>(v6480)
  t561 = extract<31:24>(v6480)
  t562 = extract<23:16>(v6480)
  t563 = extract<15:8>(v6480)
  t564 = extract<63:56>(v6496)
  t565 = extract<55:48>(v6496)
  t566 = extract<47:40>(v6496)
  t567 = extract<39:32>(v6496)
  t568 = extract<31:24>(v6496)
  t569 = extract<23:16>(v6496)
  t570 = extract<15:8>(v6496)
  t571 = extract<63:56>(v6454)
  t572 = extract<55:48>(v6454)
  t573 = extract<47:40>(v6454)
  t574 = extract<31:24>(v6454)
  t575 = extract<23:16>(v6454)
  t576 = extract<15:8>(v6454)
  t577 = extract<63:56>(v6488)
  t578 = extract<55:48>(v6488)
  t579 = extract<47:40>(v6488)
  t580 = extract<39:32>(v6488)
  t581 = extract<31:24>(v6488)
  t582 = extract<23:16>(v6488)
  t583 = extract<15:8>(v6488)
  t584 = extract<7:0>(v6742)
  t585 = (0x2 * extract<7:0>(v6742))
  t586 = (0x3 * extract<7:0>(v6742))
  t587 = (0x4 * extract<7:0>(v6742))
  t588 = (0x5 * extract<7:0>(v6742))
  t589 = (0x6 * extract<7:0>(v6742))
  t590 = (0x7 * extract<7:0>(v6742))
  t591 = (0x8 * extract<7:0>(v6742))
  t592 = (0x9 * extract<7:0>(v6742))
  t593 = (0xa * extract<7:0>(v6742))
  t594 = (0xb * extract<7:0>(v6742))
  t595 = (0xc * extract<7:0>(v6742))
  t596 = (0xd * extract<7:0>(v6742))
  t597 = (0xe * extract<7:0>(v6742))
  t598 = (0xf * extract<7:0>(v6742))
  t599 = (0x10 * extract<7:0>(v6742))
  t600 = (0x11 * extract<7:0>(v6742))
  t601 = (0x12 * extract<7:0>(v6742))
  t602 = (0x13 * extract<7:0>(v6742))
  t603 = (0x14 * extract<7:0>(v6742))
  t604 = (0x15 * extract<7:0>(v6742))
  t605 = (0x16 * extract<7:0>(v6742))
  t606 = (0x17 * extract<7:0>(v6742))
  t607 = (0x18 * extract<7:0>(v6742))
  t608 = (0x19 * extract<7:0>(v6742))
  t609 = (0x1a * extract<7:0>(v6742))
  t610 = (0x1b * extract<7:0>(v6742))
  t611 = (0x1c * extract<7:0>(v6742))
  t612 = (0x1d * extract<7:0>(v6742))
  t613 = (0x1e * extract<7:0>(v6742))
  t614 = (0x1f * extract<7:0>(v6742))
  t615 = (0x20 * extract<7:0>(v6742))
  t616 = (0x21 * extract<7:0>(v6742))
  t617 = (0x22 * extract<7:0>(v6742))
  t618 = (0x23 * extract<7:0>(v6742))
  t619 = (0x24 * extract<7:0>(v6742))
  t620 = (0x25 * extract<7:0>(v6742))
  t621 = (0x26 * extract<7:0>(v6742))
  t622 = (0x27 * extract<7:0>(v6742))
  t623 = (0x28 * extract<7:0>(v6742))
  t624 = (0x29 * extract<7:0>(v6742))
  t625 = (0x2a * extract<7:0>(v6742))
  t626 = (0x2b * extract<7:0>(v6742))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180024955: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180637b43: mov rbp, rsp
    rbp = v2777;

    // 0x180637b4d: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180637b52: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180637b5a: mov rdi, qword ptr [r12 + 0x19c]
    rdi = v2738;

    // 0x180637b99: sub r10, r15
    r10 = t1;

    // 0x180637b9c: mov rcx, r10
    rcx = v2849;

    // 0x180637b9f: sub rcx, rsi
    rcx = t2;

    // 0x180637bac: add rdx, rcx
    rdx = t3;

    // 0x180637baf: imul rdx, rax
    rdx = v2869;

    // 0x180637bb3: add rsi, r15
    rsi = t4;

    // 0x180637bb6: add rsi, rdx
    rsi = t5;

    // 0x180637bc3: mov r9, r13
    r9 = v2799;

    // 0x180637bc6: xor r9, r8
    r9 = t6;

    // 0x180637bc9: imul r9, r8
    r9 = t7;

    // 0x180637bcd: mov rcx, r9
    rcx = v2908;

    // 0x180637bd0: shr rcx, 0x3c
    rcx = t8;

    // 0x180637bd4: mov rdx, r9
    rdx = v2908;

    // 0x180637bd7: shr rdx, 0x20
    rdx = t9;

    // 0x180637bdb: shr rdx, cl
    rdx = t10;

    // 0x180637be8: mov rbx, r13
    rbx = v2799;

    // 0x180637beb: xor rbx, r11
    rbx = t11;

    // 0x180637bee: imul rbx, r11
    rbx = t12;

    // 0x180637bf2: mov rcx, rbx
    rcx = v2948;

    // 0x180637bf5: shr rcx, 0x3c
    rcx = t13;

    // 0x180637bf9: mov r14, rbx
    r14 = v2948;

    // 0x180637bfc: shr r14, 0x20
    r14 = t14;

    // 0x180637c00: shr r14, cl
    r14 = t15;

    // 0x180637c03: xor rdx, r9
    rdx = t16;

    // 0x180637c06: imul rdx, r8
    rdx = t17;

    // 0x180637c0a: xor r14, rbx
    r14 = t18;

    // 0x180637c0d: imul r14, r11
    r14 = t19;

    // 0x180637c11: xor r14, rdx
    r14 = t20;

    // 0x180637c1e: xor r8, r14
    r8 = t21;

    // 0x180637c2b: mov r11, r13
    r11 = v2799;

    // 0x180637c2e: xor r11, r9
    r11 = t22;

    // 0x180637c31: imul r11, r9
    r11 = t23;

    // 0x180637c35: mov rcx, r11
    rcx = v3026;

    // 0x180637c38: shr rcx, 0x3c
    rcx = t24;

    // 0x180637c3c: mov rbx, r11
    rbx = v3026;

    // 0x180637c3f: shr rbx, 0x20
    rbx = t25;

    // 0x180637c43: shr rbx, cl
    rbx = t26;

    // 0x180637c46: xor rbx, r11
    rbx = t27;

    // 0x180637c49: imul rbx, r9
    rbx = t28;

    // 0x180637c4d: xor rbx, rdx
    rbx = t29;

    // 0x180637c5a: xor rcx, rbx
    rcx = t30;

    // 0x180637c5f: or rcx, r8
    rcx = t31;

    // 0x180637c62: sete bl
    rbx = t32;

    // 0x180637c6f: mov r9, r13
    r9 = v2799;

    // 0x180637c72: mov r14, r13
    r14 = v2799;

    // 0x180637c7c: xor r9, r8
    r9 = t33;

    // 0x180637c7f: imul r9, r8
    r9 = t34;

    // 0x180637c83: mov rcx, r9
    rcx = v3122;

    // 0x180637c86: shr rcx, 0x3c
    rcx = t35;

    // 0x180637c8a: mov r11, r9
    r11 = v3122;

    // 0x180637c8d: shr r11, 0x20
    r11 = t36;

    // 0x180637c91: shr r11, cl
    r11 = t37;

    // 0x180637c94: xor r11, r9
    r11 = t38;

    // 0x180637c97: imul r11, r8
    r11 = t39;

    // 0x180637c9b: xor r11, rdx
    r11 = t40;

    // 0x180637cab: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180637cc1: sete cl
    rcx = t41;

    // 0x180637cc4: and ecx, ebx
    rcx = t42;

    // 0x180637cd4: imul rcx, r8
    rcx = t43;

    // 0x180637cdf: add rcx, qword ptr [r12 + 0x50]
    rcx = t44;

    // 0x180637ceb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180637cf4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180637d00: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180637d0c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180637d18: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x180637d2f: mov ecx, dword ptr [r12 + 0x138]
    rcx = t45;

    // 0x180637d3a: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180637d5d: mov rcx, r10
    rcx = v2849;

    // 0x180637d60: sub rcx, rsi
    rcx = t46;

    // 0x180637d6d: add r8, rcx
    r8 = t47;

    // 0x180637d70: mov rbx, rax
    rbx = v2845;

    // 0x180637d73: imul r8, rax
    r8 = v3374;

    // 0x180637d77: add rsi, r15
    rsi = t48;

    // 0x180637d7a: add rsi, r8
    rsi = t49;

    // 0x180637d9e: mov rcx, r10
    rcx = v2849;

    // 0x180637da1: sub rcx, r9
    rcx = t50;

    // 0x180637dae: add r8, rcx
    r8 = t51;

    // 0x180637dbe: imul r8, rcx
    r8 = v3444;

    // 0x180637dc2: add r9, r15
    r9 = t52;

    // 0x180637dc5: add r9, r8
    r9 = t53;

    // 0x180637dd6: mov rax, rdi
    rax = v2803;

    // 0x180637df9: imul rdi, rbx
    rdi = v3535;

    // 0x180637dfd: mov rcx, r10
    rcx = v2849;

    // 0x180637e00: sub rcx, r9
    rcx = t54;

    // 0x180637e03: sub rcx, rdi
    rcx = t55;

    // 0x180637e10: add r8, rcx
    r8 = t56;

    // 0x180637e13: add r9, r15
    r9 = t57;

    // 0x180637e16: add r9, rdi
    r9 = t58;

    // 0x180637e19: imul r8, r11
    r8 = v3567;

    // 0x180637e1d: add r9, r8
    r9 = t59;

    // 0x180637e2e: mov r11, rax
    r11 = v3507;

    // 0x180637e34: mov rcx, r10
    rcx = v2849;

    // 0x180637e37: sub rcx, r8
    rcx = t60;

    // 0x180637e44: add rdi, rcx
    rdi = t61;

    // 0x180637e47: mov rax, rbx
    rax = v3382;

    // 0x180637e4a: imul rdi, rbx
    rdi = v3637;

    // 0x180637e55: add r8, r15
    r8 = t62;

    // 0x180637e58: add r8, rdi
    r8 = t63;

    // 0x180637e6f: mov rbx, r11
    rbx = v3616;

    // 0x180637e72: sub r10, rdi
    r10 = t64;

    // 0x180637e7f: add rcx, r10
    rcx = t65;

    // 0x180637e82: imul rcx, rax
    rcx = v3710;

    // 0x180637e86: add rdi, r15
    rdi = t66;

    // 0x180637e89: add rdi, rcx
    rdi = t67;

    // 0x180637e9d: mov r8, r14
    r8 = v3102;

    // 0x180637ea0: xor r8, rdi
    r8 = t68;

    // 0x180637ea3: imul r8, rdi
    r8 = t69;

    // 0x180637ea7: mov rcx, r8
    rcx = v3760;

    // 0x180637eaa: shr rcx, 0x3c
    rcx = t70;

    // 0x180637eae: mov r9, r8
    r9 = v3760;

    // 0x180637eb1: shr r9, 0x20
    r9 = t71;

    // 0x180637eb5: shr r9, cl
    r9 = t72;

    // 0x180637eb8: xor r9, r8
    r9 = t73;

    // 0x180637ebb: mov r11, r9
    r11 = v3789;

    // 0x180637ec8: mov r10, r12
    r10 = v3330;

    // 0x180637ecb: xor r10, r9
    r10 = v3798;

    // 0x180637ed2: mov rcx, r10
    rcx = v3809;

    // 0x180637ed9: mov r8, r10
    r8 = v3809;

    // 0x180637ee3: imul r11, rdi
    r11 = t74;

    // 0x180637ee7: xor r11, rdx
    r11 = t75;

    // 0x180637f02: mov r9, r12
    r9 = v3330;

    // 0x180637f05: xor r9, rdi
    r9 = v3871;

    // 0x180637f0c: mov rcx, r9
    rcx = v3882;

    // 0x180637f13: mov rdx, r9
    rdx = v3882;

    // 0x180637f31: mov r9, r12
    r9 = v3330;

    // 0x180637f34: xor r9, rdi
    r9 = v3929;

    // 0x180637f3b: mov rcx, r9
    rcx = v3940;

    // 0x180637f42: mov r10, r9
    r10 = v3940;

    // 0x180637f7a: add r8, r11
    r8 = t76;

    // 0x180637f7d: imul r8, qword ptr [rbp - 0x40]
    r8 = t77;

    // 0x180637f82: mov r15, rbx
    r15 = v3698;

    // 0x180637f99: sub rdi, r8
    rdi = t78;

    // 0x180637f9c: imul rdi, r10
    rdi = v4043;

    // 0x180637fb0: mov r10, r12
    r10 = v3330;

    // 0x180637fb3: mov r11, r12
    r11 = v3330;

    // 0x180637fb6: xor r10, r9
    r10 = v4064;

    // 0x180637fbd: mov rcx, r10
    rcx = v4077;

    // 0x180637fc4: mov r14, r10
    r14 = v4077;

    // 0x180638002: mov r9, rcx
    r9 = v4168;

    // 0x180638013: mov rsi, r12
    rsi = v3330;

    // 0x180638016: xor rsi, rax
    rsi = v4188;

    // 0x18063801d: mov rcx, rsi
    rcx = v4199;

    // 0x180638024: mov r10, rsi
    r10 = v4199;

    // 0x18063803f: add rdi, r8
    rdi = t79;

    // 0x180638042: mov rax, r10
    rax = v4239;

    // 0x180638045: sub rax, rdi
    rax = t80;

    // 0x180638052: add r8, rax
    r8 = t81;

    // 0x18063805f: mov rsi, r13
    rsi = v3305;

    // 0x180638062: xor rsi, rax
    rsi = t82;

    // 0x180638065: imul rsi, rax
    rsi = t83;

    // 0x180638069: mov rcx, rsi
    rcx = v4296;

    // 0x18063806c: shr rcx, 0x3c
    rcx = t84;

    // 0x180638070: mov rdx, rsi
    rdx = v4296;

    // 0x180638073: shr rdx, 0x20
    rdx = t85;

    // 0x180638077: shr rdx, cl
    rdx = t86;

    // 0x18063807e: add r8, rdi
    r8 = v4257;

    // 0x180638081: xor rdx, rsi
    rdx = t87;

    // 0x180638084: imul rdx, rax
    rdx = t88;

    // 0x180638092: mov rdi, r13
    rdi = v3305;

    // 0x180638095: xor rdi, rsi
    rdi = t89;

    // 0x180638098: imul rdi, rsi
    rdi = t90;

    // 0x18063809c: mov rcx, rdi
    rcx = v4359;

    // 0x18063809f: shr rcx, 0x3c
    rcx = t91;

    // 0x1806380a3: mov rax, rdi
    rax = v4359;

    // 0x1806380a6: shr rax, 0x20
    rax = t92;

    // 0x1806380aa: shr rax, cl
    rax = t93;

    // 0x1806380ad: xor rax, rdi
    rax = t94;

    // 0x1806380b0: imul rax, rsi
    rax = t95;

    // 0x1806380b4: xor rdx, rax
    rdx = t96;

    // 0x1806380c1: mov rdi, r13
    rdi = v3305;

    // 0x1806380c4: xor rdi, rsi
    rdi = t97;

    // 0x1806380c7: imul rdi, rsi
    rdi = t98;

    // 0x1806380cb: mov rcx, rdi
    rcx = v4417;

    // 0x1806380ce: shr rcx, 0x3c
    rcx = t99;

    // 0x1806380d2: mov r9, rdi
    r9 = v4417;

    // 0x1806380d5: shr r9, 0x20
    r9 = t100;

    // 0x1806380d9: shr r9, cl
    r9 = t101;

    // 0x1806380e6: xor rcx, rdx
    rcx = t102;

    // 0x1806380e9: xor r9, rdi
    r9 = t103;

    // 0x1806380ec: imul r9, rsi
    r9 = t104;

    // 0x1806380f0: xor r9, rax
    r9 = t105;

    // 0x1806380fd: xor rdx, r9
    rdx = t106;

    // 0x180638103: mov r9, qword ptr [rbp - 0x18]
    r9 = v3430;

    // 0x180638114: sub r12, r8
    r12 = t107;

    // 0x18063811e: imul r12, rsi
    r12 = v4495;

    // 0x180638122: or rdx, rcx
    rdx = t108;

    // 0x180638125: sete dl
    rdx = t109;

    // 0x180638128: and dl, r9b
    rdx = t110;

    // 0x180638135: mov r9, r13
    r9 = v3305;

    // 0x180638138: xor r9, rsi
    r9 = t111;

    // 0x18063813b: imul r9, rsi
    r9 = t112;

    // 0x18063813f: mov rcx, r9
    rcx = v4547;

    // 0x180638142: shr rcx, 0x3c
    rcx = t113;

    // 0x180638146: mov rbx, r9
    rbx = v4547;

    // 0x180638149: shr rbx, 0x20
    rbx = t114;

    // 0x18063814d: shr rbx, cl
    rbx = t115;

    // 0x180638150: xor rbx, r9
    rbx = t116;

    // 0x180638153: imul rbx, rsi
    rbx = t117;

    // 0x180638157: xor rbx, rax
    rbx = t118;

    // 0x18063816c: sete sil
    rsi = t119;

    // 0x180638170: movzx ecx, dl
    rcx = t120;

    // 0x180638173: and esi, ecx
    rsi = t121;

    // 0x180638183: xor r13, rdx
    r13 = t122;

    // 0x180638186: imul r13, rdx
    r13 = t123;

    // 0x18063818a: mov rcx, r13
    rcx = v4640;

    // 0x18063818d: shr rcx, 0x3c
    rcx = t124;

    // 0x180638191: mov r9, r13
    r9 = v4640;

    // 0x180638194: shr r9, 0x20
    r9 = t125;

    // 0x180638198: shr r9, cl
    r9 = t126;

    // 0x18063819b: xor r9, r13
    r9 = t127;

    // 0x18063819e: imul r9, rdx
    r9 = t128;

    // 0x1806381a2: xor r9, rax
    r9 = t129;

    // 0x1806381a5: mov rax, r9
    rax = v4680;

    // 0x1806381a8: sub rax, r8
    rax = t130;

    // 0x1806381ab: sub rax, r12
    rax = t131;

    // 0x1806381bc: add r13, rax
    r13 = t132;

    // 0x1806381bf: imul r13, rsi
    r13 = t133;

    // 0x1806381e5: seta dil
    rdi = t134;

    // 0x1806381f3: mov r14, r11
    r14 = v4068;

    // 0x1806381f6: mov rsi, r11
    rsi = v4068;

    // 0x1806381f9: xor rsi, rax
    rsi = v4767;

    // 0x180638200: mov rcx, rsi
    rcx = v4780;

    // 0x180638207: mov rdx, rsi
    rdx = v4780;

    // 0x18063821b: mov ebx, dword ptr [rbp - 0x10]
    rbx = t45;

    // 0x18063821e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3486;

    // 0x180638237: mov rbx, r11
    rbx = v4068;

    // 0x18063823a: xor rbx, rsi
    rbx = v4833;

    // 0x180638241: mov rcx, rbx
    rcx = v4844;

    // 0x180638248: mov rax, rbx
    rax = v4844;

    // 0x180638266: xor r11, rsi
    r11 = v4891;

    // 0x18063826d: mov rcx, r11
    rcx = v4900;

    // 0x180638274: mov rbx, r11
    rbx = v4900;

    // 0x1806382a8: lea rdx, [r12 + r13]
    rdx = t135;

    // 0x1806382ac: add rdx, r8
    rdx = t136;

    // 0x1806382b9: sub rsi, rdx
    rsi = t137;

    // 0x1806382c4: imul rsi, r10
    rsi = v4986;

    // 0x1806382d8: mov r12, r14
    r12 = v4769;

    // 0x1806382db: xor r12, r11
    r12 = v5020;

    // 0x1806382e2: mov rcx, r12
    rcx = v5031;

    // 0x1806382e9: mov r15, r12
    r15 = v5031;

    // 0x1806382fd: mov r10, qword ptr [rbp - 0x30]
    r10 = v3595;

    // 0x180638330: mov r15, r10
    r15 = v5124;

    // 0x18063833d: mov r10, r14
    r10 = v4769;

    // 0x180638340: xor r10, r11
    r10 = v5133;

    // 0x180638347: mov rcx, r10
    rcx = v5144;

    // 0x18063834e: mov rbx, r10
    rbx = v5144;

    // 0x180638362: sub rbx, r8
    rbx = t138;

    // 0x180638365: sub rbx, qword ptr [rbp - 0x80]
    rbx = t139;

    // 0x180638369: sub rbx, r13
    rbx = t140;

    // 0x18063836c: sub rbx, rsi
    rbx = t141;

    // 0x180638379: add rax, rbx
    rax = t142;

    // 0x18063837c: add rdx, qword ptr [rbp - 0x78]
    rdx = t143;

    // 0x180638380: add rdx, rsi
    rdx = t144;

    // 0x18063838d: add rcx, rdx
    rcx = t145;

    // 0x180638390: mov r10, r15
    r10 = v5131;

    // 0x18063839b: add rcx, rax
    rcx = v5251;

    // 0x1806383a2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2801;

    // 0x1806383a9: mov r8, qword ptr [rbp - 0x48]
    r8 = v3253;

    // 0x1806383ad: sub r8, rdx
    r8 = t146;

    // 0x1806383b0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3199;

    // 0x1806383b4: mov rax, r15
    rax = v5307;

    // 0x1806383b7: imul rax, r8
    rax = t147;

    // 0x1806383bb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3279;

    // 0x1806383bf: sub rcx, rdx
    rcx = t148;

    // 0x1806383c2: sub rcx, rax
    rcx = t149;

    // 0x1806383c5: mov r14, qword ptr [rbp - 0x60]
    r14 = v4023;

    // 0x1806383c9: imul rcx, r14
    rcx = v5325;

    // 0x1806383cd: add rcx, rax
    rcx = t150;

    // 0x1806383d0: add rdx, rcx
    rdx = t151;

    // 0x1806383d3: sub r8, rcx
    r8 = t152;

    // 0x1806383e0: mov r12, qword ptr [rbp - 0x58]
    r12 = v4019;

    // 0x1806383e7: sub rax, rcx
    rax = t153;

    // 0x1806383ea: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4613;

    // 0x1806383ee: or rdi, qword ptr [rbp - 0x68]
    rdi = t154;

    // 0x1806383f6: or rdi, qword ptr [rbp - 0x20]
    rdi = v5384;

    // 0x1806383fa: mov rcx, rdi
    rcx = v5402;

    // 0x1806383fd: imul rcx, r8
    rcx = t155;

    // 0x180638401: sub rax, rcx
    rax = t156;

    // 0x18063840e: add rsi, rax
    rsi = t157;

    // 0x180638411: add rdx, rcx
    rdx = t158;

    // 0x180638414: mov rax, r8
    rax = v5355;

    // 0x180638417: sub rax, rcx
    rax = t159;

    // 0x18063841a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5425;

    // 0x18063841f: add rdx, rsi
    rdx = t160;

    // 0x180638422: sub rax, rsi
    rax = t161;

    // 0x180638429: add rax, rdx
    rax = v5455;

    // 0x18063843a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2799;

    // 0x180638441: mov rsi, rdx
    rsi = v5496;

    // 0x180638444: and rsi, rax
    rsi = t162;

    // 0x180638447: add rsi, rsi
    rsi = t163;

    // 0x18063844a: add rax, rdx
    rax = t164;

    // 0x18063844d: mov rcx, rax
    rcx = v5515;

    // 0x180638450: sub rax, rsi
    rax = t165;

    // 0x18063845d: mov r11, rdx
    r11 = v5496;

    // 0x180638460: and r11, rsi
    r11 = t166;

    // 0x180638463: and rcx, rsi
    rcx = t167;

    // 0x180638466: and rax, rsi
    rax = t168;

    // 0x180638469: mov r8, rdx
    r8 = v5496;

    // 0x18063846c: shr r8, 0x28
    r8 = t169;

    // 0x180638470: mov rsi, rdx
    rsi = v5496;

    // 0x180638473: shr rsi, 0x27
    rsi = t170;

    // 0x180638477: and esi, 0xa245a6
    rsi = t171;

    // 0x180638482: seta bl
    rbx = t172;

    // 0x180638485: or ebx, esi
    rbx = t173;

    // 0x18063848a: adc r8d, 0
    r8 = t174;

    // 0x180638498: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3292;

    // 0x18063849c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3670;

    // 0x1806384a7: sub r8d, ebx
    r8 = t175;

    // 0x1806384aa: add r8d, 0x5122d3
    r8 = t176;

    // 0x1806384b1: shl r8, 0x28
    r8 = t177;

    // 0x1806384b5: or r8, rax
    r8 = t178;

    // 0x1806384b8: mov r10, qword ptr [rbp - 0x50]
    r10 = v3266;

    // 0x1806384bc: sub r10, r8
    r10 = t179;

    // 0x1806384bf: mov rax, r10
    rax = v5677;

    // 0x1806384c2: imul rax, r15
    rax = t180;

    // 0x1806384c6: add r8, rax
    r8 = t181;

    // 0x1806384d6: sub rcx, r8
    rcx = t182;

    // 0x1806384e3: add r11, rcx
    r11 = t183;

    // 0x1806384e6: imul r11, r14
    r11 = v5718;

    // 0x1806384ea: add rax, r11
    rax = t184;

    // 0x1806384ed: sub r10, rax
    r10 = t185;

    // 0x1806384fe: mov rbx, rdx
    rbx = v5496;

    // 0x180638501: mov r12, rdx
    r12 = v5496;

    // 0x180638504: and r12, rcx
    r12 = t186;

    // 0x180638507: mov esi, ebx
    rsi = t187;

    // 0x180638509: and esi, 0x28668a7a
    rsi = t188;

    // 0x18063850f: add rsi, rsi
    rsi = t189;

    // 0x180638512: lea rax, [rdx + 0x28668a7a]
    rax = t190;

    // 0x180638519: and rax, rcx
    rax = t191;

    // 0x18063851c: neg rsi
    rsi = t192;

    // 0x18063851f: lea r13, [rdx + rsi]
    r13 = t193;

    // 0x180638523: add r13, 0x28668a7a
    r13 = t194;

    // 0x18063852a: and r13, rcx
    r13 = t195;

    // 0x18063852d: imul rdi, r10
    rdi = t196;

    // 0x180638531: lea rdx, [r8 + r11]
    rdx = t197;

    // 0x180638535: add rdx, rdi
    rdx = t198;

    // 0x180638538: mov rsi, rbx
    rsi = v5759;

    // 0x18063853b: shr rsi, 0x21
    rsi = t199;

    // 0x18063853f: shr rbx, 0x20
    rbx = t200;

    // 0x180638543: and ebx, 0x18f2ac52
    rbx = t201;

    // 0x180638549: mov rcx, rbx
    rcx = v5854;

    // 0x180638551: seta bl
    rbx = t202;

    // 0x18063855e: mov r14, qword ptr [rbp - 0x70]
    r14 = v3292;

    // 0x180638562: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3730;

    // 0x18063856d: or ebx, ecx
    rbx = t203;

    // 0x180638572: mov r14, qword ptr [rbp - 0x30]
    r14 = v5276;

    // 0x180638576: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180638581: mov rax, qword ptr [rbp - 0x48]
    rax = v5475;

    // 0x18063858a: adc esi, 0
    rsi = t204;

    // 0x18063858d: sub esi, ebx
    rsi = t205;

    // 0x18063858f: add esi, 0x4c795629
    rsi = t206;

    // 0x180638595: shl rsi, 0x21
    rsi = t207;

    // 0x180638599: or rsi, r13
    rsi = t208;

    // 0x18063859c: mov rax, qword ptr [rbp - 0x58]
    rax = v4019;

    // 0x1806385a2: mov cl, byte ptr [rbp - 1]
    rcx = t209;

    // 0x1806385a5: or cl, al
    rcx = t210;

    // 0x1806385ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v5131;

    // 0x1806385b1: or rax, r10
    rax = v6004;

    // 0x1806385b4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3307;

    // 0x1806385bb: sub rcx, rsi
    rcx = t211;

    // 0x1806385c2: add rcx, rsi
    rcx = v5975;

    // 0x1806385c5: sub rsi, r8
    rsi = t212;

    // 0x1806385c8: sub rsi, r11
    rsi = t213;

    // 0x1806385cb: sub rsi, rdi
    rsi = t214;

    // 0x1806385ce: mov rax, qword ptr [rbp - 0x50]
    rax = v5738;

    // 0x1806385d2: sub rax, rdi
    rax = t215;

    // 0x1806385d5: mov r8, qword ptr [rbp - 0x10]
    r8 = v4994;

    // 0x1806385d9: imul rsi, r8
    rsi = v6051;

    // 0x1806385dd: add rdx, rsi
    rdx = t216;

    // 0x1806385e0: sub rax, rsi
    rax = t217;

    // 0x1806385e7: add rax, rdx
    rax = v6075;

    // 0x1806385fa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3842;

    // 0x180638601: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4239;

    // 0x180638608: sub rdx, rcx
    rdx = t218;

    // 0x180638615: add rax, rdx
    rax = t219;

    // 0x180638618: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4168;

    // 0x180638620: add rax, rcx
    rax = v6125;

    // 0x18063862d: sub rcx, rax
    rcx = t220;

    // 0x180638630: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6163;

    // 0x180638635: sub r9, rax
    r9 = t221;

    // 0x180638638: sub r9, rcx
    r9 = t222;

    // 0x180638645: add rsi, r9
    rsi = t223;

    // 0x180638648: imul rsi, qword ptr [rbp - 0x18]
    rsi = t224;

    // 0x18063864d: add rax, qword ptr [rbp - 0x78]
    rax = t225;

    // 0x180638651: add rax, rcx
    rax = t226;

    // 0x18063865e: add rcx, rax
    rcx = t227;

    // 0x180638661: add rcx, rsi
    rcx = t228;

    // 0x18063867d: imul rsi, qword ptr [rbp - 0x40]
    rsi = t229;

    // 0x18063868c: add rax, rsi
    rax = t230;

    // 0x18063868f: imul rax, qword ptr [rbp - 0x60]
    rax = v6266;

    // 0x180638694: sub rsi, rax
    rsi = t231;

    // 0x1806386a1: add rcx, rsi
    rcx = t232;

    // 0x1806386a8: sub rsi, rcx
    rsi = v6278;

    // 0x1806386b5: add rdx, rsi
    rdx = t233;

    // 0x1806386b8: imul rdx, qword ptr [rbp - 0x38]
    rdx = t234;

    // 0x1806386bd: sub rsi, rdx
    rsi = t235;

    // 0x1806386c0: mov rdi, rdx
    rdi = v6318;

    // 0x1806386cd: add rdx, rsi
    rdx = t236;

    // 0x1806386d0: imul rdx, r8
    rdx = v6334;

    // 0x1806386d4: sub rsi, rdx
    rsi = t237;

    // 0x1806386d7: mov r8, rsi
    r8 = v6346;

    // 0x1806386e4: add rsi, r8
    rsi = t238;

    // 0x1806386eb: add rax, qword ptr [rbp - 0xc8]
    rax = t239;

    // 0x1806386f2: add rax, rcx
    rax = v6370;

    // 0x1806386f5: add rax, rdi
    rax = t240;

    // 0x1806386f8: add rax, rdx
    rax = t241;

    // 0x1806386fb: add rax, rsi
    rax = v6394;

    // 0x180638708: add rcx, rax
    rcx = t242;

    // 0x18063870b: add rcx, r14
    rcx = t243;

    // 0x180638715: pop rbp
    rbp = v2057;

    // 0x1803eafc6: mov rsp, r12
    rsp = v5915;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5928;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6095;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6027;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e5fd9: mov rdi, rdx
    rdi = v6470;

    // 0x1800e5fdc: mov rsi, rcx
    rsi = v6468;

    // 0x1800e5fe9: imul rdx, rax
    rdx = t244;

    // 0x1800e5fed: mov r14, rdx
    r14 = v6606;

    // 0x1800e5ff0: shr r14, 0x20
    r14 = t245;

    // 0x1800e5ff4: mov rcx, rdx
    rcx = v6606;

    // 0x1800e5ff7: shr rcx, 0x3c
    rcx = t246;

    // 0x1800e5ffb: shr r14, cl
    r14 = t247;

    // 0x1800e5ffe: xor r14, rdx
    r14 = t248;

    // 0x1800e6001: imul r14, rax
    r14 = t249;

    // 0x1800e6005: xor r14, rdi
    r14 = t250;

    // 0x1800e6019: imul rax, r14
    rax = t251;

    // 0x1800e6024: neg rax
    rax = t252;

    // 0x1800e6027: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e6035: imul rax, r14
    rax = t253;

    // 0x1800e6040: neg rax
    rax = t254;

    // 0x1800e6043: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e6051: imul rax, r14
    rax = t255;

    // 0x1800e605c: neg rax
    rax = t256;

    // 0x1800e605f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e606d: imul rax, r14
    rax = t257;

    // 0x1800e607b: xor r8, rdi
    r8 = t258;

    // 0x1800e607e: xor r8, rax
    r8 = t259;

    // 0x1800e608b: imul rax, r14
    rax = t260;

    // 0x1800e6096: sub r9, rax
    r9 = t261;

    // 0x1800e6099: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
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
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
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
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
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
    *(uint8_t*)0x7fff001fef0f = t311;
    *(uint8_t*)0x7fff001fef0e = t312;
    *(uint8_t*)0x7fff001fef0d = t313;
    *(uint8_t*)0x7fff001fef0c = t314;
    *(uint8_t*)0x7fff001fef0b = t315;
    *(uint8_t*)0x7fff001fef0a = t316;
    *(uint8_t*)0x7fff001fef09 = t317;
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
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef7f = t332;
    *(uint8_t*)0x7fff001fef7e = t333;
    *(uint8_t*)0x7fff001fef7d = t334;
    *(uint8_t*)0x7fff001fef7c = t335;
    *(uint8_t*)0x7fff001fef7b = t336;
    *(uint8_t*)0x7fff001fef7a = t337;
    *(uint8_t*)0x7fff001fef79 = t338;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803908f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180024966: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18002496a: mov dword ptr [r12 + 0x198], 0x4f956e9d
    *(uint32_t*)0x7fff001fefd8 = 0x4f956e9d;

    // 0x180024983: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x180637b42: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180637b79: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x632c7a99612e5d49;

    // 0x180637b8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x632c7a99612e5d4a;

    // 0x180637c75: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t346;
    *(uint8_t*)0x7fff001fed9e = t347;
    *(uint8_t*)0x7fff001fed9d = t348;
    *(uint8_t*)0x7fff001fed9c = t349;
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint64_t*)0x7fff001fed98 = v2799;

    // 0x180637ca8: cmp r11, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x180637caf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xd4;
    *(uint8_t*)0x7fff001fedbe = 0x23;
    *(uint8_t*)0x7fff001fedbd = 0xe7;
    *(uint8_t*)0x7fff001fedbc = 0x8e;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0x62;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v3179;

    // 0x180637cc4: and ecx, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x180637cc6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t355;
    *(uint8_t*)0x7fff001fedf6 = t356;
    *(uint8_t*)0x7fff001fedf5 = t357;
    *(uint8_t*)0x7fff001fedf4 = t358;
    *(uint8_t*)0x7fff001fedf3 = t359;
    *(uint8_t*)0x7fff001fedf2 = t360;
    *(uint8_t*)0x7fff001fedf1 = t361;
    *(uint64_t*)0x7fff001fedf0 = v3199;

    // 0x180637cd8: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180637ce4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v3234;

    // 0x180637cf0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t369;
    *(uint8_t*)0x7fff001fedee = t370;
    *(uint8_t*)0x7fff001feded = t371;
    *(uint8_t*)0x7fff001fedec = t372;
    *(uint8_t*)0x7fff001fedeb = t373;
    *(uint8_t*)0x7fff001fedea = t374;
    *(uint8_t*)0x7fff001fede9 = t375;
    *(uint64_t*)0x7fff001fede8 = v3253;

    // 0x180637cfc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x180637d08: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v3279;

    // 0x180637d14: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t390;
    *(uint8_t*)0x7fff001fedc6 = t391;
    *(uint8_t*)0x7fff001fedc5 = t392;
    *(uint8_t*)0x7fff001fedc4 = t393;
    *(uint8_t*)0x7fff001fedc3 = t394;
    *(uint8_t*)0x7fff001fedc2 = t395;
    *(uint8_t*)0x7fff001fedc1 = t396;
    *(uint64_t*)0x7fff001fedc0 = v3292;

    // 0x180637d28: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3307;

    // 0x180637d2f: mov ecx, dword ptr [r12 + 0x138]
    *(bytes<0>*)<sym> = t397;

    // 0x180637d37: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint32_t*)0x7fff001fee20 = v3320;

    // 0x180637d97: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5ade52a613c07a30;

    // 0x180637db7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x180637dc8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t398;
    *(uint8_t*)0x7fff001fee0e = t399;
    *(uint8_t*)0x7fff001fee0d = t400;
    *(uint8_t*)0x7fff001fee0c = t401;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x180637e20: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v3595;

    // 0x180637e4e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t412;
    *(uint8_t*)0x7fff001feda6 = t413;
    *(uint8_t*)0x7fff001feda5 = t414;
    *(uint8_t*)0x7fff001feda4 = t415;
    *(uint8_t*)0x7fff001feda3 = t416;
    *(uint8_t*)0x7fff001feda2 = t417;
    *(uint8_t*)0x7fff001feda1 = t418;
    *(uint64_t*)0x7fff001feda0 = v2801;

    // 0x180637e5b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t419;
    *(uint8_t*)0x7fff001fed8e = t420;
    *(uint8_t*)0x7fff001fed8d = t421;
    *(uint8_t*)0x7fff001fed8c = t422;
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint64_t*)0x7fff001fed88 = v3670;

    // 0x180637e8c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t426;
    *(uint8_t*)0x7fff001fed7e = t427;
    *(uint8_t*)0x7fff001fed7d = t428;
    *(uint8_t*)0x7fff001fed7c = t429;
    *(uint8_t*)0x7fff001fed7b = t430;
    *(uint8_t*)0x7fff001fed7a = t431;
    *(uint8_t*)0x7fff001fed79 = t432;
    *(uint64_t*)0x7fff001fed78 = v3730;

    // 0x180637eea: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v3842;

    // 0x180637f8b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4023;

    // 0x180637ff2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9ab5f27fbbd7634f;

    // 0x180638005: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4168;

    // 0x180638038: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0xbb;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0x40;
    *(uint8_t*)0x7fff001fed93 = 0xa6;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v4239;

    // 0x18063811a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4503;

    // 0x180638164: cmp rbx, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x180638170: movzx ecx, dl
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x180638173: and esi, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x180638175: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
    *(uint64_t*)0x7fff001fee18 = v4613;

    // 0x1806381ae: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
    *(uint64_t*)0x7fff001fedb0 = v4516;

    // 0x1806381cd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3d13df849f6d7e9f;

    // 0x1806381d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806381de: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3d13df849f6d7ea0;

    // 0x1806381e1: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0xa4;
    *(uint8_t*)0x7fff001feddd = 0x55;
    *(uint8_t*)0x7fff001feddc = 0xca;
    *(uint8_t*)0x7fff001feddb = 0x6a;
    *(uint8_t*)0x7fff001fedda = 0x64;
    *(uint8_t*)0x7fff001fedd9 = 0xdf;
    *(uint64_t*)0x7fff001fedd8 = v4019;

    // 0x180638222: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001fed53 = t336;
    *(uint8_t*)0x7fff001fed52 = t337;
    *(uint8_t*)0x7fff001fed51 = t338;
    *(uint32_t*)0x7fff001fed50 = v3320;

    // 0x1806382c0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4994;

    // 0x180638301: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x18063831d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a3811dfe2fafd70;

    // 0x180638393: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5131;

    // 0x18063839e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t458;
    *(uint8_t*)0x7fff001fee06 = t459;
    *(uint8_t*)0x7fff001fee05 = t460;
    *(uint8_t*)0x7fff001fee04 = t461;
    *(uint8_t*)0x7fff001fee03 = t462;
    *(uint8_t*)0x7fff001fee02 = t463;
    *(uint8_t*)0x7fff001fee01 = t464;
    *(uint64_t*)0x7fff001fee00 = v5276;

    // 0x1806383f2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x18063842c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v5475;

    // 0x180638477: and esi, 0xa245a6
    *(bytes<0>*)<sym> = t479;

    // 0x18063847f: cmp rax, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x180638485: or ebx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x180638487: cmp rcx, r11
    *(bytes<0>*)<sym> = t482;

    // 0x18063848a: adc r8d, 0
    *(bytes<0>*)<sym> = t483;

    // 0x1806384a3: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed57 = t484;
    *(uint8_t*)0x7fff001fed56 = t485;
    *(uint8_t*)0x7fff001fed55 = t486;
    *(uint8_t*)0x7fff001fed54 = t487;
    *(uint8_t*)0x7fff001fed53 = t488;
    *(uint8_t*)0x7fff001fed52 = t489;
    *(uint8_t*)0x7fff001fed51 = t490;
    *(uint64_t*)0x7fff001fed50 = v5628;

    // 0x1806384a7: sub r8d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1806384aa: add r8d, 0x5122d3
    *(bytes<0>*)<sym> = t492;

    // 0x1806384f0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t493;
    *(uint8_t*)0x7fff001fede6 = t494;
    *(uint8_t*)0x7fff001fede5 = t495;
    *(uint8_t*)0x7fff001fede4 = t496;
    *(uint8_t*)0x7fff001fede3 = t497;
    *(uint8_t*)0x7fff001fede2 = t498;
    *(uint8_t*)0x7fff001fede1 = t499;
    *(uint64_t*)0x7fff001fede0 = v5738;

    // 0x180638507: mov esi, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x180638509: and esi, 0x28668a7a
    *(bytes<0>*)<sym> = t501;

    // 0x180638543: and ebx, 0x18f2ac52
    *(bytes<0>*)<sym> = t502;

    // 0x18063854e: cmp r13, rax
    *(bytes<0>*)<sym> = t503;

    // 0x180638569: mov qword ptr [r15 + r10], r14
    *(uint8_t*)0x7fff001fed57 = t504;
    *(uint8_t*)0x7fff001fed56 = t505;
    *(uint8_t*)0x7fff001fed55 = t506;
    *(uint8_t*)0x7fff001fed54 = t507;
    *(uint8_t*)0x7fff001fed53 = t508;
    *(uint8_t*)0x7fff001fed52 = t509;
    *(uint8_t*)0x7fff001fed51 = t510;
    *(uint64_t*)0x7fff001fed50 = v5882;

    // 0x18063856d: or ebx, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x18063856f: cmp rax, r12
    *(bytes<0>*)<sym> = t512;

    // 0x18063857d: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v5913;

    // 0x180638585: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v5928;

    // 0x18063858a: adc esi, 0
    *(bytes<0>*)<sym> = t527;

    // 0x18063858d: sub esi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x18063858f: add esi, 0x4c795629
    *(bytes<0>*)<sym> = t529;

    // 0x1806385ea: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v6095;

    // 0x1806385f2: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t537;
    *(uint8_t*)0x7fff001fef3e = t538;
    *(uint8_t*)0x7fff001fef3d = t539;
    *(uint8_t*)0x7fff001fef3c = t540;
    *(uint8_t*)0x7fff001fef3b = t541;
    *(uint8_t*)0x7fff001fef3a = t542;
    *(uint8_t*)0x7fff001fef39 = t543;
    *(uint64_t*)0x7fff001fef38 = v6027;

    // 0x180638664: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v6231;

    // 0x1803eafc9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803eafce;

    // 0x1803eafd6: call 0x1800e5fce
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803eafdb;

    // 0x1800e5fce: push r15
    *(uint8_t*)0x7fff001feff7 = t550;
    *(uint8_t*)0x7fff001feff6 = t551;
    *(uint8_t*)0x7fff001feff5 = t552;
    *(uint8_t*)0x7fff001feff4 = t553;
    *(uint8_t*)0x7fff001feff3 = t554;
    *(uint8_t*)0x7fff001feff2 = t555;
    *(uint8_t*)0x7fff001feff1 = t556;
    *(uint64_t*)0x7fff001feff0 = v6476;

    // 0x1800e5fd0: push r14
    *(uint8_t*)0x7fff001fefef = t557;
    *(uint8_t*)0x7fff001fefee = t558;
    *(uint8_t*)0x7fff001fefed = t559;
    *(uint8_t*)0x7fff001fefec = t560;
    *(uint8_t*)0x7fff001fefeb = t561;
    *(uint8_t*)0x7fff001fefea = t562;
    *(uint8_t*)0x7fff001fefe9 = t563;
    *(uint64_t*)0x7fff001fefe8 = v6480;

    // 0x1800e5fd2: push rsi
    *(uint8_t*)0x7fff001fefe7 = t564;
    *(uint8_t*)0x7fff001fefe6 = t565;
    *(uint8_t*)0x7fff001fefe5 = t566;
    *(uint8_t*)0x7fff001fefe4 = t567;
    *(uint8_t*)0x7fff001fefe3 = t568;
    *(uint8_t*)0x7fff001fefe2 = t569;
    *(uint8_t*)0x7fff001fefe1 = t570;
    *(uint64_t*)0x7fff001fefe0 = v6496;

    // 0x1800e5fd3: push rdi
    *(uint8_t*)0x7fff001fefdf = t571;
    *(uint8_t*)0x7fff001fefde = t572;
    *(uint8_t*)0x7fff001fefdd = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v6454;

    // 0x1800e5fd4: push rbx
    *(uint8_t*)0x7fff001fefd7 = t577;
    *(uint8_t*)0x7fff001fefd6 = t578;
    *(uint8_t*)0x7fff001fefd5 = t579;
    *(uint8_t*)0x7fff001fefd4 = t580;
    *(uint8_t*)0x7fff001fefd3 = t581;
    *(uint8_t*)0x7fff001fefd2 = t582;
    *(uint8_t*)0x7fff001fefd1 = t583;
    *(uint64_t*)0x7fff001fefd0 = v6488;

    // 0x1800e6008: mov qword ptr [rsi], 0
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint64_t*)0x40 = 0x0;

    // 0x1800e6099: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e609c;

    // 0x517165f5becb5be5: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t584;
    *(uint8_t*)0x33b53d0d1fdcec74 = t584;

    // 0x517165f5becb5be7: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t585;
    *(uint8_t*)0x33b53d0d1fdcec74 = t585;

    // 0x517165f5becb5be9: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t586;
    *(uint8_t*)0x33b53d0d1fdcec74 = t586;

    // 0x517165f5becb5beb: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t587;
    *(uint8_t*)0x33b53d0d1fdcec74 = t587;

    // 0x517165f5becb5bed: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t588;
    *(uint8_t*)0x33b53d0d1fdcec74 = t588;

    // 0x517165f5becb5bef: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t589;
    *(uint8_t*)0x33b53d0d1fdcec74 = t589;

    // 0x517165f5becb5bf1: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t590;
    *(uint8_t*)0x33b53d0d1fdcec74 = t590;

    // 0x517165f5becb5bf3: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t591;
    *(uint8_t*)0x33b53d0d1fdcec74 = t591;

    // 0x517165f5becb5bf5: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t592;
    *(uint8_t*)0x33b53d0d1fdcec74 = t592;

    // 0x517165f5becb5bf7: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t593;
    *(uint8_t*)0x33b53d0d1fdcec74 = t593;

    // 0x517165f5becb5bf9: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t594;
    *(uint8_t*)0x33b53d0d1fdcec74 = t594;

    // 0x517165f5becb5bfb: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t595;
    *(uint8_t*)0x33b53d0d1fdcec74 = t595;

    // 0x517165f5becb5bfd: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t596;
    *(uint8_t*)0x33b53d0d1fdcec74 = t596;

    // 0x517165f5becb5bff: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t597;
    *(uint8_t*)0x33b53d0d1fdcec74 = t597;

    // 0x517165f5becb5c01: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t598;
    *(uint8_t*)0x33b53d0d1fdcec74 = t598;

    // 0x517165f5becb5c03: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t599;
    *(uint8_t*)0x33b53d0d1fdcec74 = t599;

    // 0x517165f5becb5c05: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t600;
    *(uint8_t*)0x33b53d0d1fdcec74 = t600;

    // 0x517165f5becb5c07: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t601;
    *(uint8_t*)0x33b53d0d1fdcec74 = t601;

    // 0x517165f5becb5c09: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t602;
    *(uint8_t*)0x33b53d0d1fdcec74 = t602;

    // 0x517165f5becb5c0b: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t603;
    *(uint8_t*)0x33b53d0d1fdcec74 = t603;

    // 0x517165f5becb5c0d: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t604;
    *(uint8_t*)0x33b53d0d1fdcec74 = t604;

    // 0x517165f5becb5c0f: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t605;
    *(uint8_t*)0x33b53d0d1fdcec74 = t605;

    // 0x517165f5becb5c11: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t606;
    *(uint8_t*)0x33b53d0d1fdcec74 = t606;

    // 0x517165f5becb5c13: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t607;
    *(uint8_t*)0x33b53d0d1fdcec74 = t607;

    // 0x517165f5becb5c15: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t608;
    *(uint8_t*)0x33b53d0d1fdcec74 = t608;

    // 0x517165f5becb5c17: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t609;
    *(uint8_t*)0x33b53d0d1fdcec74 = t609;

    // 0x517165f5becb5c19: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t610;
    *(uint8_t*)0x33b53d0d1fdcec74 = t610;

    // 0x517165f5becb5c1b: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t611;
    *(uint8_t*)0x33b53d0d1fdcec74 = t611;

    // 0x517165f5becb5c1d: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t612;
    *(uint8_t*)0x33b53d0d1fdcec74 = t612;

    // 0x517165f5becb5c1f: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t613;
    *(uint8_t*)0x33b53d0d1fdcec74 = t613;

    // 0x517165f5becb5c21: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t614;
    *(uint8_t*)0x33b53d0d1fdcec74 = t614;

    // 0x517165f5becb5c23: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t615;
    *(uint8_t*)0x33b53d0d1fdcec74 = t615;

    // 0x517165f5becb5c25: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t616;
    *(uint8_t*)0x33b53d0d1fdcec74 = t616;

    // 0x517165f5becb5c27: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t617;
    *(uint8_t*)0x33b53d0d1fdcec74 = t617;

    // 0x517165f5becb5c29: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t618;
    *(uint8_t*)0x33b53d0d1fdcec74 = t618;

    // 0x517165f5becb5c2b: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t619;
    *(uint8_t*)0x33b53d0d1fdcec74 = t619;

    // 0x517165f5becb5c2d: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t620;
    *(uint8_t*)0x33b53d0d1fdcec74 = t620;

    // 0x517165f5becb5c2f: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t621;
    *(uint8_t*)0x33b53d0d1fdcec74 = t621;

    // 0x517165f5becb5c31: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t622;
    *(uint8_t*)0x33b53d0d1fdcec74 = t622;

    // 0x517165f5becb5c33: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t623;
    *(uint8_t*)0x33b53d0d1fdcec74 = t623;

    // 0x517165f5becb5c35: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t624;
    *(uint8_t*)0x33b53d0d1fdcec74 = t624;

    // 0x517165f5becb5c37: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t625;
    *(uint8_t*)0x33b53d0d1fdcec74 = t625;

    // 0x517165f5becb5c39: add byte ptr [rax], al
    *(uint8_t*)0x33b53d0d1fdcec74 = t626;
    *(uint8_t*)0x33b53d0d1fdcec74 = t626;
```
