# Devirtualized pseudocode — chain bdll_1803e648c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e648c` |
| seed | `0x13dc1cf0c7cc898e` |
| insns_emulated | `4000` |
| expected_insns | `588` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd019f262c5cd9a7b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1759 |
| raw mem_writes | 6249 |
| stmts after lifting | 3978 |
| constant-only writes before fold | 2337 |
| constant-only writes after fold  | 2337 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 1720 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.87 |

## Final register state (meta.final_regs)

```
   rax = 0xd019f262c5cd8a6d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xd34dfc384ff81fc3
   rsp = 0x7fff001fef68
   rip = 0xd019f262c5cd9a7d
```

## CSE common sub-expressions

```
    t1 = (v3267 ^ v3265)
    t2 = (v3269 * v3265)
    t3 = (v3280 >> 0x3c)
    t4 = (v3289 >> 0x20)
    t5 = (v3291 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
    t6 = (v3298 ^ v3276)
    t7 = (v3305 * v3265)
    t8 = (v3318 ^ v3316)
    t9 = (v3320 * v3316)
   t10 = (v3331 >> 0x3c)
   t11 = (v3340 >> 0x20)
   t12 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t13 = (v3349 ^ v3327)
   t14 = (v3356 * v3316)
   t15 = (v3312 ^ v3363)
   t16 = (v3374 ^ v3367)
   t17 = (v3398 ^ v3396)
   t18 = (v3400 * v3396)
   t19 = (v3411 >> 0x3c)
   t20 = (v3420 >> 0x20)
   t21 = (v3422 >> (zext<64>(extract<7:0>(v3413)) & 0x3f))
   t22 = (v3429 ^ v3407)
   t23 = (v3436 * v3396)
   t24 = (v3443 ^ v3363)
   t25 = (v3456 ^ v3454)
   t26 = (v3458 * v3454)
   t27 = (v3469 >> 0x3c)
   t28 = (v3478 >> 0x20)
   t29 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t30 = (v3494 ^ v3447)
   t31 = (v3487 ^ v3465)
   t32 = (v3516 * v3454)
   t33 = (v3523 ^ v3363)
   t34 = (v3534 ^ v3527)
   t35 = (v3588 | v3383)
   t36 = (v3590 | v3536)
   t37 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t38 = (v3617 ^ v3615)
   t39 = (v3619 * v3615)
   t40 = (v3630 >> 0x3c)
   t41 = (v3639 >> 0x20)
   t42 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t43 = (v3648 ^ v3626)
   t44 = (v3675 * v3615)
   t45 = (v3682 ^ v3363)
   t46 = (v3722 + v3714)
   t47 = concat(extract<63:8>(v3363), 0x0)
   t48 = (v3762 ^ v3760)
   t49 = (v3764 * v3760)
   t50 = (v3775 >> 0x3c)
   t51 = (v3784 >> 0x20)
   t52 = (v3786 >> (zext<64>(extract<7:0>(v3777)) & 0x3f))
   t53 = (v3802 ^ v3800)
   t54 = (v3804 * v3800)
   t55 = (v3815 >> 0x3c)
   t56 = (v3824 >> 0x20)
   t57 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t58 = (v3793 ^ v3771)
   t59 = (v3840 * v3760)
   t60 = (v3833 ^ v3811)
   t61 = (v3851 * v3800)
   t62 = (v3847 ^ v3858)
   t63 = (v3869 ^ v3862)
   t64 = (v3880 ^ v3878)
   t65 = (v3882 * v3878)
   t66 = (v3893 >> 0x3c)
   t67 = (v3902 >> 0x20)
   t68 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t69 = (v3911 ^ v3889)
   t70 = (v3918 * v3878)
   t71 = (v3925 ^ v3858)
   t72 = (v3936 ^ v3929)
   t73 = (v3938 | v3871)
   t74 = concat(extract<63:8>(v3871), ((v3986 == 1) ? 0x1 : 0x0))
   t75 = (v3992 ^ v3990)
   t76 = (v3994 * v3990)
   t77 = (v4005 >> 0x3c)
   t78 = (v4014 >> 0x20)
   t79 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t80 = (v4023 ^ v4001)
   t81 = (v4030 * v3990)
   t82 = concat(extract<63:8>(v3871), 0x0)
   t83 = (v4037 ^ v3858)
   t84 = concat(0x0, ((v4070 == 1) ? 0x1 : 0x0))
   t85 = (v3758 ^ v4076)
   t86 = (v4078 * v4076)
   t87 = (v4089 >> 0x3c)
   t88 = (v4098 >> 0x20)
   t89 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t90 = (v4107 ^ v4085)
   t91 = (v4134 * v4076)
   t92 = (v4141 ^ v3858)
   t93 = (v4181 + v4173)
   t94 = (v4227 ^ v4225)
   t95 = (v4229 * v4225)
   t96 = (v4240 >> 0x3c)
   t97 = (v4249 >> 0x20)
   t98 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t99 = (v4258 ^ v4236)
  t100 = (v4274 ^ v4272)
  t101 = (v4276 * v4272)
  t102 = (v4287 >> 0x3c)
  t103 = (v4296 >> 0x20)
  t104 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
  t105 = (v4265 * v4225)
  t106 = (v4305 ^ v4283)
  t107 = (v4316 * v4272)
  t108 = (v4312 ^ v4323)
  t109 = (v4336 ^ v4334)
  t110 = (v4338 * v4334)
  t111 = (v4349 >> 0x3c)
  t112 = (v4358 >> 0x20)
  t113 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
  t114 = (v4374 ^ v4327)
  t115 = (v4367 ^ v4345)
  t116 = (v4383 * v4334)
  t117 = (v4390 ^ v4323)
  t118 = (v4401 ^ v4394)
  t119 = (v4403 | v4376)
  t120 = (v4419 ^ v4417)
  t121 = (v4421 * v4417)
  t122 = (v4432 >> 0x3c)
  t123 = (v4441 >> 0x20)
  t124 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
  t125 = (v4450 ^ v4428)
  t126 = (v4457 * v4417)
  t127 = (v4464 ^ v4323)
  t128 = (v4475 ^ v4468)
  t129 = (v4477 | v4410)
  t130 = concat(0x0, ((v4531 == 1) ? 0x1 : 0x0))
  t131 = (v4537 ^ v4535)
  t132 = (v4539 * v4535)
  t133 = (v4550 >> 0x3c)
  t134 = (v4559 >> 0x20)
  t135 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
  t136 = (v4568 ^ v4546)
  t137 = (v4582 * v4535)
  t138 = (v4589 ^ v4323)
  t139 = (v4632 + v4624)
  t140 = (v4706 ^ v4743)
  t141 = (v4752 - v4745)
  t142 = (v4786 - v4745)
  t143 = (v4817 + v4809)
  t144 = (v4899 - v3051)
  t145 = (v4852 - v4913)
  t146 = (v4891 ^ v4743)
  t147 = (v4933 - v4913)
  t148 = (v4987 ^ v4743)
  t149 = (v4856 - v5072)
  t150 = (v5087 + v5079)
  t151 = (v5097 | v3376)
  t152 = (v5099 | v3496)
  t153 = concat(extract<63:8>(v5119), ((v5124 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5119), (((v5124 == 0) ? 0x1 : 0x0) | 0x1))
  t155 = concat(extract<63:8>(v5119), ((((v5124 == 0) ? 0x1 : 0x0) | 0x1) & 0x5f))
  t156 = zext<?>(v5165)
  t157 = (v5175 * v5089)
  t158 = (v5188 + v5182)
  t159 = (v4743 - v4989)
  t160 = (v5295 + v4989)
  t161 = (v5318 + v3686)
  t162 = (v5409 + v4145)
  t163 = (v5596 * v5776)
  t164 = (v5782 >> 0x20)
  t165 = (v5791 >> 0x3c)
  t166 = (v5784 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t167 = (v5800 ^ v5778)
  t168 = (v5811 * v5776)
  t169 = (v5818 ^ v5772)
  t170 = (v5822 * v5809)
  t171 = (v5853 ^ v5807)
  t172 = zext<?>(v7890)
  t173 = (v10179 ^ v10175)
  t174 = (v10181 * v10175)
  t175 = (v10192 >> 0x3c)
  t176 = (v10201 >> 0x20)
  t177 = (v10203 >> (zext<64>(extract<7:0>(v10194)) & 0x3f))
  t178 = (v10210 ^ v10188)
  t179 = (v10226 ^ v10224)
  t180 = (v10228 * v10224)
  t181 = (v10239 >> 0x3c)
  t182 = (v10248 >> 0x20)
  t183 = (v10250 >> (zext<64>(extract<7:0>(v10241)) & 0x3f))
  t184 = (v10217 * v10175)
  t185 = (v10257 ^ v10235)
  t186 = (v10268 * v10224)
  t187 = (v10275 ^ v10264)
  t188 = (v10288 ^ v10286)
  t189 = (v10290 * v10286)
  t190 = (v10301 >> 0x3c)
  t191 = (v10310 >> 0x20)
  t192 = (v10312 >> (zext<64>(extract<7:0>(v10303)) & 0x3f))
  t193 = (v10326 ^ v10279)
  t194 = (v10319 ^ v10297)
  t195 = (v10335 * v10286)
  t196 = (v10342 ^ v10264)
  t197 = (v10353 ^ v10346)
  t198 = (v10355 | v10328)
  t199 = (v10371 ^ v10369)
  t200 = (v10373 * v10369)
  t201 = (v10384 >> 0x3c)
  t202 = (v10393 >> 0x20)
  t203 = (v10395 >> (zext<64>(extract<7:0>(v10386)) & 0x3f))
  t204 = (v10402 ^ v10380)
  t205 = (v10409 * v10369)
  t206 = (v10416 ^ v10264)
  t207 = (v10427 ^ v10420)
  t208 = (v10429 | v10362)
  t209 = concat(0x0, ((v10467 == 1) ? 0x1 : 0x0))
  t210 = (v10177 ^ v10471)
  t211 = (v10473 * v10471)
  t212 = (v10484 >> 0x3c)
  t213 = (v10493 >> 0x20)
  t214 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t215 = zext<?>(v10509)
  t216 = (v10502 ^ v10480)
  t217 = (v10517 * v10471)
  t218 = (v10524 ^ v10264)
  t219 = (v10528 - v9560)
  t220 = (v10535 - v9629)
  t221 = (v10559 - v10451)
  t222 = (v10575 + v10567)
  t223 = (v10577 * v10510)
  t224 = (v10623 + v10617)
  t225 = (v10663 - v10665)
  t226 = (v10667 + v10654)
  t227 = (v10683 + v10675)
  t228 = (v10744 - v10665)
  t229 = (v10746 + v10735)
  t230 = (v10774 + v10766)
  t231 = (v10510 | v10449)
  t232 = (v10805 + v10790)
  t233 = -(v10790)
  t234 = (v10846 * v10828)
  t235 = (v10854 + v10807)
  t236 = (v10948 - v10941)
  t237 = (v10941 + v10962)
  t238 = (v10968 - v10966)
  t239 = (v10978 - v10966)
  t240 = (v11006 - v11002)
  t241 = (v10950 - v10962)
  t242 = (v11038 + v10962)
  t243 = (v11078 - v11002)
  t244 = (v11046 + v11002)
  t245 = (v11086 * v10798)
  t246 = (v11102 + v11110)
  t247 = (v11124 ^ v7943)
  t248 = (v11126 - v11144)
  t249 = (v11144 + v11156)
  t250 = -(v11160)
  t251 = (v11176 - v11160)
  t252 = (v11205 + v11197)
  t253 = (v11221 - v11217)
  t254 = (v11146 - v11156)
  t255 = (v11253 + v11156)
  t256 = (v11275 - v11217)
  t257 = (v11261 + v11217)
  t258 = (v11283 * v10798)
  t259 = (v11299 + v11307)
  t260 = (v11332 ^ v11122)
  t261 = (v11340 - v11347)
  t262 = (v11401 * v10828)
  t263 = (v11409 + v11393)
  t264 = (v11545 - v11547)
  t265 = (v11547 + v11557)
  t266 = (v11541 - v11561)
  t267 = (v11579 + v11569)
  t268 = -(v11601)
  t269 = (v11629 * v11622)
  t270 = (v11637 + v11593)
  t271 = (v11714 * v11672)
  t272 = (v11727 + v11721)
  t273 = (v11752 - v11754)
  t274 = concat(extract<63:8>(v11641), 0x1)
  t275 = (v11956 * v11756)
  t276 = (v11963 + v11754)
  t277 = (v11998 | v12000)
  t278 = (v12002 * v11990)
  t279 = (v12261 * v11954)
  t280 = (v12297 + v12269)
  t281 = (v12313 + v12305)
  t282 = (v12315 + v10631)
  t283 = (v12557 * v12555)
  t284 = (v12563 >> 0x20)
  t285 = (v12572 >> 0x3c)
  t286 = (v12565 >> (zext<64>(extract<7:0>(v12574)) & 0x3f))
  t287 = (v12581 ^ v12559)
  t288 = (v12592 * v12555)
  t289 = (v12601 ^ v12539)
  t290 = (v12599 * v12605)
  t291 = (v12590 ^ v12539)
  t292 = (v12635 ^ v12631)
  t293 = (v12588 * v12605)
  t294 = (v12547 ^ v12539)
  t295 = (v12653 ^ v12649)
  t296 = (v12545 * v12605)
  t297 = (v12667 ^ v12543)
  t298 = (v12553 * v12605)
  t299 = -(v12678)
  t300 = (v12694 * v12605)
  t301 = -(v12696)
  t302 = (v12712 * v12605)
  t303 = -(v12714)
  t304 = (v12551 * v12605)
  t305 = -(v12730)
  t306 = (v12549 * v12605)
  t307 = (v12750 - v12746)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2247)
  t365 = extract<55:48>(v2247)
  t366 = extract<47:40>(v2247)
  t367 = extract<39:32>(v2247)
  t368 = extract<31:24>(v2247)
  t369 = extract<23:16>(v2247)
  t370 = extract<15:8>(v2247)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v3376)
  t393 = extract<55:48>(v3376)
  t394 = extract<47:40>(v3376)
  t395 = extract<39:32>(v3376)
  t396 = extract<31:24>(v3376)
  t397 = extract<23:16>(v3376)
  t398 = extract<15:8>(v3376)
  t399 = extract<63:56>(v3496)
  t400 = extract<55:48>(v3496)
  t401 = extract<47:40>(v3496)
  t402 = extract<39:32>(v3496)
  t403 = extract<31:24>(v3496)
  t404 = extract<23:16>(v3496)
  t405 = extract<15:8>(v3496)
  t406 = extract<63:56>(v3536)
  t407 = extract<55:48>(v3536)
  t408 = extract<47:40>(v3536)
  t409 = extract<39:32>(v3536)
  t410 = extract<31:24>(v3536)
  t411 = extract<23:16>(v3536)
  t412 = extract<15:8>(v3536)
  t413 = extract<63:56>(v3686)
  t414 = extract<55:48>(v3686)
  t415 = extract<47:40>(v3686)
  t416 = extract<39:32>(v3686)
  t417 = extract<31:24>(v3686)
  t418 = extract<23:16>(v3686)
  t419 = extract<15:8>(v3686)
  t420 = (v4048 - v4055)
  t421 = extract<63:56>(v4145)
  t422 = extract<55:48>(v4145)
  t423 = extract<47:40>(v4145)
  t424 = extract<39:32>(v4145)
  t425 = extract<31:24>(v4145)
  t426 = extract<23:16>(v4145)
  t427 = extract<15:8>(v4145)
  t428 = extract<63:56>(v4831)
  t429 = extract<55:48>(v4831)
  t430 = extract<47:40>(v4831)
  t431 = extract<39:32>(v4831)
  t432 = extract<31:24>(v4831)
  t433 = extract<23:16>(v4831)
  t434 = extract<15:8>(v4831)
  t435 = extract<63:56>(v4968)
  t436 = extract<55:48>(v4968)
  t437 = extract<47:40>(v4968)
  t438 = extract<39:32>(v4968)
  t439 = extract<31:24>(v4968)
  t440 = extract<23:16>(v4968)
  t441 = extract<15:8>(v4968)
  t442 = ((((v5124 == 0) ? 0x1 : 0x0) | 0x1) & 0x5f)
  t443 = zext<?>(v5164)
  t444 = extract<63:56>(v5196)
  t445 = extract<55:48>(v5196)
  t446 = extract<47:40>(v5196)
  t447 = extract<39:32>(v5196)
  t448 = extract<31:24>(v5196)
  t449 = extract<23:16>(v5196)
  t450 = extract<15:8>(v5196)
  t451 = extract<63:56>(v5299)
  t452 = extract<55:48>(v5299)
  t453 = extract<47:40>(v5299)
  t454 = extract<39:32>(v5299)
  t455 = extract<31:24>(v5299)
  t456 = extract<23:16>(v5299)
  t457 = extract<15:8>(v5299)
  t458 = extract<63:56>(v5612)
  t459 = extract<55:48>(v5612)
  t460 = extract<47:40>(v5612)
  t461 = extract<39:32>(v5612)
  t462 = extract<31:24>(v5612)
  t463 = extract<23:16>(v5612)
  t464 = extract<15:8>(v5612)
  t465 = extract<63:56>(v5616)
  t466 = extract<55:48>(v5616)
  t467 = extract<47:40>(v5616)
  t468 = extract<39:32>(v5616)
  t469 = extract<31:24>(v5616)
  t470 = extract<23:16>(v5616)
  t471 = extract<15:8>(v5616)
  t472 = extract<63:56>(v5636)
  t473 = extract<55:48>(v5636)
  t474 = extract<47:40>(v5636)
  t475 = extract<39:32>(v5636)
  t476 = extract<31:24>(v5636)
  t477 = extract<23:16>(v5636)
  t478 = extract<15:8>(v5636)
  t479 = extract<63:56>(v5632)
  t480 = extract<55:48>(v5632)
  t481 = extract<47:40>(v5632)
  t482 = extract<39:32>(v5632)
  t483 = extract<31:24>(v5632)
  t484 = extract<23:16>(v5632)
  t485 = extract<15:8>(v5632)
  t486 = extract<63:56>(v5590)
  t487 = extract<55:48>(v5590)
  t488 = extract<47:40>(v5590)
  t489 = extract<39:32>(v5590)
  t490 = extract<31:24>(v5590)
  t491 = extract<23:16>(v5590)
  t492 = extract<15:8>(v5590)
  t493 = extract<63:56>(v5646)
  t494 = extract<55:48>(v5646)
  t495 = extract<47:40>(v5646)
  t496 = extract<39:32>(v5646)
  t497 = extract<31:24>(v5646)
  t498 = extract<23:16>(v5646)
  t499 = extract<15:8>(v5646)
  t500 = extract<63:56>(v5624)
  t501 = extract<55:48>(v5624)
  t502 = extract<47:40>(v5624)
  t503 = extract<39:32>(v5624)
  t504 = extract<31:24>(v5624)
  t505 = extract<23:16>(v5624)
  t506 = extract<15:8>(v5624)
  t507 = -(v5857)
  t508 = extract<63:56>(v5893)
  t509 = extract<55:48>(v5893)
  t510 = extract<47:40>(v5893)
  t511 = extract<39:32>(v5893)
  t512 = extract<31:24>(v5893)
  t513 = extract<23:16>(v5893)
  t514 = extract<15:8>(v5893)
  t515 = extract<63:56>(v5778)
  t516 = extract<55:48>(v5778)
  t517 = extract<47:40>(v5778)
  t518 = extract<39:32>(v5778)
  t519 = extract<31:24>(v5778)
  t520 = extract<23:16>(v5778)
  t521 = extract<15:8>(v5778)
  t522 = extract<63:56>(v5887)
  t523 = extract<55:48>(v5887)
  t524 = extract<47:40>(v5887)
  t525 = extract<39:32>(v5887)
  t526 = extract<31:24>(v5887)
  t527 = extract<23:16>(v5887)
  t528 = extract<15:8>(v5887)
  t529 = extract<63:56>(v5793)
  t530 = extract<55:48>(v5793)
  t531 = extract<47:40>(v5793)
  t532 = extract<39:32>(v5793)
  t533 = extract<31:24>(v5793)
  t534 = extract<23:16>(v5793)
  t535 = extract<15:8>(v5793)
  t536 = extract<63:56>(v5908)
  t537 = extract<55:48>(v5908)
  t538 = extract<47:40>(v5908)
  t539 = extract<39:32>(v5908)
  t540 = extract<31:24>(v5908)
  t541 = extract<23:16>(v5908)
  t542 = extract<15:8>(v5908)
  t543 = extract<63:56>(v5905)
  t544 = extract<55:48>(v5905)
  t545 = extract<47:40>(v5905)
  t546 = extract<39:32>(v5905)
  t547 = extract<31:24>(v5905)
  t548 = extract<23:16>(v5905)
  t549 = extract<15:8>(v5905)
  t550 = extract<63:56>(v6100)
  t551 = extract<55:48>(v6100)
  t552 = extract<47:40>(v6100)
  t553 = extract<39:32>(v6100)
  t554 = extract<31:24>(v6100)
  t555 = extract<23:16>(v6100)
  t556 = extract<15:8>(v6100)
  t557 = extract<63:56>(v5896)
  t558 = extract<55:48>(v5896)
  t559 = extract<47:40>(v5896)
  t560 = extract<39:32>(v5896)
  t561 = extract<31:24>(v5896)
  t562 = extract<23:16>(v5896)
  t563 = extract<15:8>(v5896)
  t564 = extract<63:56>(v5902)
  t565 = extract<55:48>(v5902)
  t566 = extract<47:40>(v5902)
  t567 = extract<39:32>(v5902)
  t568 = extract<31:24>(v5902)
  t569 = extract<23:16>(v5902)
  t570 = extract<15:8>(v5902)
  t571 = extract<63:56>(v5890)
  t572 = extract<55:48>(v5890)
  t573 = extract<47:40>(v5890)
  t574 = extract<39:32>(v5890)
  t575 = extract<31:24>(v5890)
  t576 = extract<23:16>(v5890)
  t577 = extract<15:8>(v5890)
  t578 = extract<63:56>(v7825)
  t579 = extract<55:48>(v7825)
  t580 = extract<47:40>(v7825)
  t581 = extract<39:32>(v7825)
  t582 = extract<31:24>(v7825)
  t583 = extract<23:16>(v7825)
  t584 = extract<15:8>(v7825)
  t585 = extract<63:56>(v7838)
  t586 = extract<55:48>(v7838)
  t587 = extract<47:40>(v7838)
  t588 = extract<39:32>(v7838)
  t589 = extract<31:24>(v7838)
  t590 = extract<23:16>(v7838)
  t591 = extract<15:8>(v7838)
  t592 = extract<63:56>(v7864)
  t593 = extract<55:48>(v7864)
  t594 = extract<47:40>(v7864)
  t595 = extract<39:32>(v7864)
  t596 = extract<31:24>(v7864)
  t597 = extract<23:16>(v7864)
  t598 = extract<15:8>(v7864)
  t599 = extract<31:0>(v5908)
  t600 = extract<63:56>(v7891)
  t601 = extract<55:48>(v7891)
  t602 = extract<47:40>(v7891)
  t603 = extract<39:32>(v7891)
  t604 = extract<63:56>(v7904)
  t605 = extract<55:48>(v7904)
  t606 = extract<47:40>(v7904)
  t607 = extract<39:32>(v7904)
  t608 = extract<31:24>(v7904)
  t609 = extract<23:16>(v7904)
  t610 = extract<15:8>(v7904)
  t611 = extract<63:56>(v7930)
  t612 = extract<55:48>(v7930)
  t613 = extract<47:40>(v7930)
  t614 = extract<39:32>(v7930)
  t615 = extract<31:24>(v7930)
  t616 = extract<23:16>(v7930)
  t617 = extract<15:8>(v7930)
  t618 = extract<63:56>(v7956)
  t619 = extract<55:48>(v7956)
  t620 = extract<47:40>(v7956)
  t621 = extract<39:32>(v7956)
  t622 = extract<31:24>(v7956)
  t623 = extract<23:16>(v7956)
  t624 = extract<15:8>(v7956)
  t625 = extract<63:56>(v7969)
  t626 = extract<55:48>(v7969)
  t627 = extract<47:40>(v7969)
  t628 = extract<39:32>(v7969)
  t629 = extract<31:24>(v7969)
  t630 = extract<23:16>(v7969)
  t631 = extract<15:8>(v7969)
  t632 = extract<63:56>(v8950)
  t633 = extract<55:48>(v8950)
  t634 = extract<47:40>(v8950)
  t635 = extract<39:32>(v8950)
  t636 = extract<31:24>(v8950)
  t637 = extract<23:16>(v8950)
  t638 = extract<15:8>(v8950)
  t639 = extract<63:56>(v9087)
  t640 = extract<55:48>(v9087)
  t641 = extract<47:40>(v9087)
  t642 = extract<39:32>(v9087)
  t643 = extract<31:24>(v9087)
  t644 = extract<23:16>(v9087)
  t645 = extract<15:8>(v9087)
  t646 = (0x1 & extract<31:0>(v10469))
  t647 = extract<63:56>(v10631)
  t648 = extract<55:48>(v10631)
  t649 = extract<47:40>(v10631)
  t650 = extract<39:32>(v10631)
  t651 = extract<31:24>(v10631)
  t652 = extract<23:16>(v10631)
  t653 = extract<15:8>(v10631)
  t654 = extract<63:56>(v10828)
  t655 = extract<55:48>(v10828)
  t656 = extract<47:40>(v10828)
  t657 = extract<39:32>(v10828)
  t658 = extract<31:24>(v10828)
  t659 = extract<23:16>(v10828)
  t660 = extract<15:8>(v10828)
  t661 = extract<63:56>(v11126)
  t662 = extract<55:48>(v11126)
  t663 = extract<47:40>(v11126)
  t664 = extract<39:32>(v11126)
  t665 = extract<31:24>(v11126)
  t666 = extract<23:16>(v11126)
  t667 = extract<15:8>(v11126)
  t668 = extract<63:56>(v11311)
  t669 = extract<55:48>(v11311)
  t670 = extract<47:40>(v11311)
  t671 = extract<39:32>(v11311)
  t672 = extract<31:24>(v11311)
  t673 = extract<23:16>(v11311)
  t674 = extract<15:8>(v11311)
  t675 = extract<63:56>(v11825)
  t676 = extract<55:48>(v11825)
  t677 = extract<47:40>(v11825)
  t678 = extract<39:32>(v11825)
  t679 = extract<31:24>(v11825)
  t680 = extract<23:16>(v11825)
  t681 = extract<15:8>(v11825)
  t682 = extract<63:56>(v10858)
  t683 = extract<55:48>(v10858)
  t684 = extract<47:40>(v10858)
  t685 = extract<39:32>(v10858)
  t686 = extract<31:24>(v10858)
  t687 = extract<23:16>(v10858)
  t688 = extract<15:8>(v10858)
  t689 = extract<63:56>(v11114)
  t690 = extract<55:48>(v11114)
  t691 = extract<47:40>(v11114)
  t692 = extract<39:32>(v11114)
  t693 = extract<31:24>(v11114)
  t694 = extract<23:16>(v11114)
  t695 = extract<15:8>(v11114)
  t696 = extract<63:56>(v11313)
  t697 = extract<55:48>(v11313)
  t698 = extract<47:40>(v11313)
  t699 = extract<39:32>(v11313)
  t700 = extract<31:24>(v11313)
  t701 = extract<23:16>(v11313)
  t702 = extract<15:8>(v11313)
  t703 = extract<63:56>(v11413)
  t704 = extract<55:48>(v11413)
  t705 = extract<47:40>(v11413)
  t706 = extract<39:32>(v11413)
  t707 = extract<31:24>(v11413)
  t708 = extract<23:16>(v11413)
  t709 = extract<15:8>(v11413)
  t710 = extract<63:56>(v11641)
  t711 = extract<55:48>(v11641)
  t712 = extract<47:40>(v11641)
  t713 = extract<39:32>(v11641)
  t714 = extract<31:24>(v11641)
  t715 = extract<23:16>(v11641)
  t716 = extract<15:8>(v11641)
  t717 = extract<63:56>(v11735)
  t718 = extract<55:48>(v11735)
  t719 = extract<47:40>(v11735)
  t720 = extract<39:32>(v11735)
  t721 = extract<31:24>(v11735)
  t722 = extract<23:16>(v11735)
  t723 = extract<15:8>(v11735)
  t724 = extract<63:56>(v11967)
  t725 = extract<55:48>(v11967)
  t726 = extract<47:40>(v11967)
  t727 = extract<39:32>(v11967)
  t728 = extract<31:24>(v11967)
  t729 = extract<23:16>(v11967)
  t730 = extract<15:8>(v11967)
  t731 = extract<63:56>(v12013)
  t732 = extract<55:48>(v12013)
  t733 = extract<47:40>(v12013)
  t734 = extract<39:32>(v12013)
  t735 = extract<31:24>(v12013)
  t736 = extract<23:16>(v12013)
  t737 = extract<15:8>(v12013)
  t738 = extract<63:56>(v12379)
  t739 = extract<55:48>(v12379)
  t740 = extract<47:40>(v12379)
  t741 = extract<39:32>(v12379)
  t742 = extract<31:24>(v12379)
  t743 = extract<23:16>(v12379)
  t744 = extract<15:8>(v12379)
  t745 = extract<63:56>(v12383)
  t746 = extract<55:48>(v12383)
  t747 = extract<47:40>(v12383)
  t748 = extract<39:32>(v12383)
  t749 = extract<31:24>(v12383)
  t750 = extract<23:16>(v12383)
  t751 = extract<15:8>(v12383)
  t752 = extract<63:56>(v12403)
  t753 = extract<55:48>(v12403)
  t754 = extract<47:40>(v12403)
  t755 = extract<39:32>(v12403)
  t756 = extract<31:24>(v12403)
  t757 = extract<23:16>(v12403)
  t758 = extract<15:8>(v12403)
  t759 = extract<63:56>(v12393)
  t760 = extract<55:48>(v12393)
  t761 = extract<47:40>(v12393)
  t762 = extract<39:32>(v12393)
  t763 = extract<31:24>(v12393)
  t764 = extract<23:16>(v12393)
  t765 = extract<15:8>(v12393)
  t766 = extract<63:56>(v12399)
  t767 = extract<55:48>(v12399)
  t768 = extract<47:40>(v12399)
  t769 = extract<39:32>(v12399)
  t770 = extract<31:24>(v12399)
  t771 = extract<23:16>(v12399)
  t772 = extract<15:8>(v12399)
  t773 = extract<63:56>(v12357)
  t774 = extract<55:48>(v12357)
  t775 = extract<47:40>(v12357)
  t776 = extract<39:32>(v12357)
  t777 = extract<31:24>(v12357)
  t778 = extract<23:16>(v12357)
  t779 = extract<15:8>(v12357)
  t780 = extract<63:56>(v12413)
  t781 = extract<55:48>(v12413)
  t782 = extract<47:40>(v12413)
  t783 = extract<39:32>(v12413)
  t784 = extract<31:24>(v12413)
  t785 = extract<23:16>(v12413)
  t786 = extract<15:8>(v12413)
  t787 = extract<63:56>(v12391)
  t788 = extract<55:48>(v12391)
  t789 = extract<47:40>(v12391)
  t790 = extract<39:32>(v12391)
  t791 = extract<31:24>(v12391)
  t792 = extract<23:16>(v12391)
  t793 = extract<15:8>(v12391)
  t794 = extract<63:56>(v12541)
  t795 = extract<55:48>(v12541)
  t796 = extract<47:40>(v12541)
  t797 = extract<39:32>(v12541)
  t798 = extract<31:24>(v12541)
  t799 = extract<23:16>(v12541)
  t800 = extract<15:8>(v12541)
  t801 = extract<7:0>(v12752)
  t802 = (0x2 * extract<7:0>(v12752))
  t803 = (0x3 * extract<7:0>(v12752))
  t804 = (0x4 * extract<7:0>(v12752))
  t805 = (0x5 * extract<7:0>(v12752))
  t806 = (0x6 * extract<7:0>(v12752))
  t807 = (0x7 * extract<7:0>(v12752))
  t808 = (0x8 * extract<7:0>(v12752))
  t809 = (0x9 * extract<7:0>(v12752))
  t810 = (0xa * extract<7:0>(v12752))
  t811 = (0xb * extract<7:0>(v12752))
  t812 = (0xc * extract<7:0>(v12752))
  t813 = (0xd * extract<7:0>(v12752))
  t814 = (0xe * extract<7:0>(v12752))
  t815 = (0xf * extract<7:0>(v12752))
  t816 = (0x10 * extract<7:0>(v12752))
  t817 = (0x11 * extract<7:0>(v12752))
  t818 = (0x12 * extract<7:0>(v12752))
  t819 = (0x13 * extract<7:0>(v12752))
  t820 = (0x14 * extract<7:0>(v12752))
  t821 = (0x15 * extract<7:0>(v12752))
  t822 = (0x16 * extract<7:0>(v12752))
  t823 = (0x17 * extract<7:0>(v12752))
  t824 = (0x18 * extract<7:0>(v12752))
  t825 = (0x19 * extract<7:0>(v12752))
  t826 = (0x1a * extract<7:0>(v12752))
  t827 = (0x1b * extract<7:0>(v12752))
  t828 = (0x1c * extract<7:0>(v12752))
  t829 = (0x1d * extract<7:0>(v12752))
  t830 = (0x1e * extract<7:0>(v12752))
  t831 = (0x1f * extract<7:0>(v12752))
  t832 = (0x20 * extract<7:0>(v12752))
  t833 = (0x21 * extract<7:0>(v12752))
  t834 = (0x22 * extract<7:0>(v12752))
  t835 = (0x23 * extract<7:0>(v12752))
  t836 = (0x24 * extract<7:0>(v12752))
  t837 = (0x25 * extract<7:0>(v12752))
  t838 = (0x26 * extract<7:0>(v12752))
  t839 = (0x27 * extract<7:0>(v12752))
  t840 = (0x28 * extract<7:0>(v12752))
  t841 = (0x29 * extract<7:0>(v12752))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a10348: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f00261: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f00273: mov rdx, rcx
    rdx = v2790;

    // 0x180f00276: mov r8, rcx
    r8 = v2790;

    // 0x180f00279: xor rdx, rax
    rdx = v2792;

    // 0x180f00280: mov rcx, rdx
    rcx = v2805;

    // 0x180f00287: mov rsi, rdx
    rsi = v2805;

    // 0x180f002a2: mov rdi, r8
    rdi = v2796;

    // 0x180f002a5: xor rdi, rax
    rdi = v2845;

    // 0x180f002ac: mov rcx, rdi
    rcx = v2856;

    // 0x180f002b3: mov rdx, rdi
    rdx = v2856;

    // 0x180f002db: mov r10, r8
    r10 = v2796;

    // 0x180f002de: xor r8, rdi
    r8 = v2905;

    // 0x180f002e5: mov rcx, r8
    rcx = v2916;

    // 0x180f002ec: mov r9, r8
    r9 = v2916;

    // 0x180f00327: mov r8, r10
    r8 = v2907;

    // 0x180f0032f: xor r8, rsi
    r8 = v3000;

    // 0x180f00336: mov rcx, r8
    rcx = v3022;

    // 0x180f0033d: mov r9, r8
    r9 = v3022;

    // 0x180f00347: mov rbp, qword ptr [r12 + 8]
    rbp = v2059;

    // 0x180f00384: mov r8, r10
    r8 = v2907;

    // 0x180f00387: xor r8, rdi
    r8 = v3116;

    // 0x180f0038e: mov rcx, r8
    rcx = v3127;

    // 0x180f00395: mov r9, r8
    r9 = v3127;

    // 0x180f0039f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180f00409: mov r8, rbp
    r8 = v3051;

    // 0x180f0040c: xor r8, rsi
    r8 = t1;

    // 0x180f0040f: imul r8, rsi
    r8 = t2;

    // 0x180f00413: mov rcx, r8
    rcx = v3276;

    // 0x180f00416: shr rcx, 0x3c
    rcx = t3;

    // 0x180f0041a: mov rdi, r8
    rdi = v3276;

    // 0x180f0041d: shr rdi, 0x20
    rdi = t4;

    // 0x180f00421: shr rdi, cl
    rdi = t5;

    // 0x180f00424: xor rdi, r8
    rdi = t6;

    // 0x180f00427: imul rdi, rsi
    rdi = t7;

    // 0x180f00435: mov r9, rbp
    r9 = v3051;

    // 0x180f00438: xor r9, r8
    r9 = t8;

    // 0x180f0043b: imul r9, r8
    r9 = t9;

    // 0x180f0043f: mov rcx, r9
    rcx = v3327;

    // 0x180f00442: shr rcx, 0x3c
    rcx = t10;

    // 0x180f00446: mov rsi, r9
    rsi = v3327;

    // 0x180f00449: shr rsi, 0x20
    rsi = t11;

    // 0x180f0044d: shr rsi, cl
    rsi = t12;

    // 0x180f00450: xor rsi, r9
    rsi = t13;

    // 0x180f00453: imul rsi, r8
    rsi = t14;

    // 0x180f00457: xor rdi, rsi
    rdi = t15;

    // 0x180f00464: xor rcx, rdi
    rcx = t16;

    // 0x180f00467: mov r11, rcx
    r11 = v3376;

    // 0x180f00479: mov r8, rbp
    r8 = v3051;

    // 0x180f0047c: xor r8, rdi
    r8 = t17;

    // 0x180f0047f: imul r8, rdi
    r8 = t18;

    // 0x180f00483: mov rcx, r8
    rcx = v3407;

    // 0x180f00486: shr rcx, 0x3c
    rcx = t19;

    // 0x180f0048a: mov r9, r8
    r9 = v3407;

    // 0x180f0048d: shr r9, 0x20
    r9 = t20;

    // 0x180f00491: shr r9, cl
    r9 = t21;

    // 0x180f00494: xor r9, r8
    r9 = t22;

    // 0x180f00497: imul r9, rdi
    r9 = t23;

    // 0x180f0049b: xor r9, rsi
    r9 = t24;

    // 0x180f004a8: mov r8, rbp
    r8 = v3051;

    // 0x180f004ab: xor r8, rdi
    r8 = t25;

    // 0x180f004ae: imul r8, rdi
    r8 = t26;

    // 0x180f004b2: mov rcx, r8
    rcx = v3465;

    // 0x180f004b5: shr rcx, 0x3c
    rcx = t27;

    // 0x180f004b9: mov r10, r8
    r10 = v3465;

    // 0x180f004bc: shr r10, 0x20
    r10 = t28;

    // 0x180f004c0: shr r10, cl
    r10 = t29;

    // 0x180f004cd: xor rcx, r9
    rcx = t30;

    // 0x180f004d0: mov r9, rcx
    r9 = v3496;

    // 0x180f004d8: xor r10, r8
    r10 = t31;

    // 0x180f004db: imul r10, rdi
    r10 = t32;

    // 0x180f004df: xor r10, rsi
    r10 = t33;

    // 0x180f004ec: xor rbx, r10
    rbx = t34;

    // 0x180f00508: sub rdi, rax
    rdi = v3574;

    // 0x180f0050f: mov rcx, r9
    rcx = v3503;

    // 0x180f00512: or rcx, r11
    rcx = t35;

    // 0x180f00518: or rcx, rbx
    rcx = t36;

    // 0x180f0051b: sete r8b
    r8 = t37;

    // 0x180f0051f: mov r10, r8
    r10 = v3611;

    // 0x180f0052c: mov r9, rbp
    r9 = v3051;

    // 0x180f0052f: xor r9, r8
    r9 = t38;

    // 0x180f00532: imul r9, r8
    r9 = t39;

    // 0x180f00536: mov rcx, r9
    rcx = v3626;

    // 0x180f00539: shr rcx, 0x3c
    rcx = t40;

    // 0x180f0053d: mov r11, r9
    r11 = v3626;

    // 0x180f00540: shr r11, 0x20
    r11 = t41;

    // 0x180f00544: shr r11, cl
    r11 = t42;

    // 0x180f00547: mov rcx, r10
    rcx = v3613;

    // 0x180f00551: xor r11, r9
    r11 = t43;

    // 0x180f00554: imul r11, r8
    r11 = t44;

    // 0x180f00558: xor r11, rsi
    r11 = t45;

    // 0x180f00560: add rdi, rax
    rdi = v3228;

    // 0x180f00563: mov rax, r11
    rax = v3686;

    // 0x180f00566: sub rax, rdi
    rax = v3712;

    // 0x180f00573: add r10, rax
    r10 = t46;

    // 0x180f00584: mov rbx, r14
    rbx = v3156;

    // 0x180f0058a: seta sil
    rsi = t47;

    // 0x180f0058e: add r10, rdi
    r10 = v3704;

    // 0x180f00591: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180f005a3: mov r9, rdx
    r9 = v3758;

    // 0x180f005a6: xor r9, rdi
    r9 = t48;

    // 0x180f005a9: imul r9, rdi
    r9 = t49;

    // 0x180f005ad: mov rcx, r9
    rcx = v3771;

    // 0x180f005b0: shr rcx, 0x3c
    rcx = t50;

    // 0x180f005b4: mov rax, r9
    rax = v3771;

    // 0x180f005b7: shr rax, 0x20
    rax = t51;

    // 0x180f005bb: shr rax, cl
    rax = t52;

    // 0x180f005c8: mov r14, rdx
    r14 = v3758;

    // 0x180f005cb: xor r14, r11
    r14 = t53;

    // 0x180f005ce: imul r14, r11
    r14 = t54;

    // 0x180f005d2: mov rcx, r14
    rcx = v3811;

    // 0x180f005d5: shr rcx, 0x3c
    rcx = t55;

    // 0x180f005d9: mov r8, r14
    r8 = v3811;

    // 0x180f005dc: shr r8, 0x20
    r8 = t56;

    // 0x180f005e0: shr r8, cl
    r8 = t57;

    // 0x180f005e3: xor rax, r9
    rax = t58;

    // 0x180f005e6: imul rax, rdi
    rax = t59;

    // 0x180f005ea: xor r8, r14
    r8 = t60;

    // 0x180f005ed: imul r8, r11
    r8 = t61;

    // 0x180f005f1: xor rax, r8
    rax = t62;

    // 0x180f005fe: xor rdi, rax
    rdi = t63;

    // 0x180f0060b: mov r9, rdx
    r9 = v3758;

    // 0x180f0060e: xor r9, rax
    r9 = t64;

    // 0x180f00611: imul r9, rax
    r9 = t65;

    // 0x180f00615: mov rcx, r9
    rcx = v3889;

    // 0x180f00618: shr rcx, 0x3c
    rcx = t66;

    // 0x180f0061c: mov r11, r9
    r11 = v3889;

    // 0x180f0061f: shr r11, 0x20
    r11 = t67;

    // 0x180f00623: shr r11, cl
    r11 = t68;

    // 0x180f00626: xor r11, r9
    r11 = t69;

    // 0x180f00629: imul r11, rax
    r11 = t70;

    // 0x180f0062d: xor r11, r8
    r11 = t71;

    // 0x180f0063a: xor rax, r11
    rax = t72;

    // 0x180f0064c: sub r13, r10
    r13 = v3954;

    // 0x180f0065b: or rax, rdi
    rax = t73;

    // 0x180f0065e: sete dil
    rdi = t74;

    // 0x180f0066c: mov r9, rdx
    r9 = v3758;

    // 0x180f0066f: xor r9, rax
    r9 = t75;

    // 0x180f00672: imul r9, rax
    r9 = t76;

    // 0x180f00676: mov rcx, r9
    rcx = v4001;

    // 0x180f00679: shr rcx, 0x3c
    rcx = t77;

    // 0x180f0067d: mov r11, r9
    r11 = v4001;

    // 0x180f00680: shr r11, 0x20
    r11 = t78;

    // 0x180f00684: shr r11, cl
    r11 = t79;

    // 0x180f00687: xor r11, r9
    r11 = t80;

    // 0x180f0068a: imul r11, rax
    r11 = t81;

    // 0x180f0068e: and dil, sil
    rdi = t82;

    // 0x180f00691: xor r11, r8
    r11 = t83;

    // 0x180f006a3: sete cl
    rcx = t84;

    // 0x180f006a6: mov rsi, rcx
    rsi = v4072;

    // 0x180f006b3: xor rdx, rax
    rdx = t85;

    // 0x180f006b6: imul rdx, rax
    rdx = t86;

    // 0x180f006ba: mov rcx, rdx
    rcx = v4085;

    // 0x180f006bd: shr rcx, 0x3c
    rcx = t87;

    // 0x180f006c1: mov r9, rdx
    r9 = v4085;

    // 0x180f006c4: shr r9, 0x20
    r9 = t88;

    // 0x180f006c8: shr r9, cl
    r9 = t89;

    // 0x180f006d6: xor r9, rdx
    r9 = t90;

    // 0x180f006d9: imul r9, rax
    r9 = t91;

    // 0x180f006dd: xor r9, r8
    r9 = t92;

    // 0x180f006e5: mov rax, r9
    rax = v4145;

    // 0x180f006e8: sub rax, r10
    rax = v4163;

    // 0x180f006eb: sub rax, r13
    rax = v4165;

    // 0x180f006f8: add r8, rax
    r8 = t93;

    // 0x180f00722: mov rdi, rbp
    rdi = v3051;

    // 0x180f00725: xor rdi, rax
    rdi = t94;

    // 0x180f00728: imul rdi, rax
    rdi = t95;

    // 0x180f0072c: mov rcx, rdi
    rcx = v4236;

    // 0x180f0072f: shr rcx, 0x3c
    rcx = t96;

    // 0x180f00733: mov rsi, rdi
    rsi = v4236;

    // 0x180f00736: shr rsi, 0x20
    rsi = t97;

    // 0x180f0073a: shr rsi, cl
    rsi = t98;

    // 0x180f0073d: xor rsi, rdi
    rsi = t99;

    // 0x180f0074a: mov r11, rbp
    r11 = v3051;

    // 0x180f0074d: xor r11, rdi
    r11 = t100;

    // 0x180f00750: imul r11, rdi
    r11 = t101;

    // 0x180f00754: mov rcx, r11
    rcx = v4283;

    // 0x180f00757: shr rcx, 0x3c
    rcx = t102;

    // 0x180f0075b: mov r9, r11
    r9 = v4283;

    // 0x180f0075e: shr r9, 0x20
    r9 = t103;

    // 0x180f00762: shr r9, cl
    r9 = t104;

    // 0x180f00765: imul rsi, rax
    rsi = t105;

    // 0x180f00769: xor r9, r11
    r9 = t106;

    // 0x180f0076c: imul r9, rdi
    r9 = t107;

    // 0x180f00770: xor rsi, r9
    rsi = t108;

    // 0x180f0077d: mov rdi, rbp
    rdi = v3051;

    // 0x180f00780: xor rdi, rax
    rdi = t109;

    // 0x180f00783: imul rdi, rax
    rdi = t110;

    // 0x180f00787: mov rcx, rdi
    rcx = v4345;

    // 0x180f0078a: shr rcx, 0x3c
    rcx = t111;

    // 0x180f0078e: mov r11, rdi
    r11 = v4345;

    // 0x180f00791: shr r11, 0x20
    r11 = t112;

    // 0x180f00795: shr r11, cl
    r11 = t113;

    // 0x180f007a2: xor rcx, rsi
    rcx = t114;

    // 0x180f007a5: xor r11, rdi
    r11 = t115;

    // 0x180f007a8: imul r11, rax
    r11 = t116;

    // 0x180f007ac: xor r11, r9
    r11 = t117;

    // 0x180f007b9: xor rax, r11
    rax = t118;

    // 0x180f007bc: or rax, rcx
    rax = t119;

    // 0x180f007c9: mov rdi, rbp
    rdi = v3051;

    // 0x180f007cc: xor rdi, rsi
    rdi = t120;

    // 0x180f007cf: imul rdi, rsi
    rdi = t121;

    // 0x180f007d3: mov rcx, rdi
    rcx = v4428;

    // 0x180f007d6: shr rcx, 0x3c
    rcx = t122;

    // 0x180f007da: mov r11, rdi
    r11 = v4428;

    // 0x180f007dd: shr r11, 0x20
    r11 = t123;

    // 0x180f007e1: shr r11, cl
    r11 = t124;

    // 0x180f007e4: xor r11, rdi
    r11 = t125;

    // 0x180f007e7: imul r11, rsi
    r11 = t126;

    // 0x180f007eb: xor r11, r9
    r11 = t127;

    // 0x180f007f8: xor rcx, r11
    rcx = t128;

    // 0x180f00804: add rsi, r10
    rsi = v3750;

    // 0x180f00811: sub r11, rsi
    r11 = v4503;

    // 0x180f0081e: or rcx, rax
    rcx = t129;

    // 0x180f00821: sete dl
    rdx = t130;

    // 0x180f0082e: mov r15, rbp
    r15 = v3051;

    // 0x180f00831: xor r15, rax
    r15 = t131;

    // 0x180f00834: imul r15, rax
    r15 = t132;

    // 0x180f00838: mov rcx, r15
    rcx = v4546;

    // 0x180f0083b: shr rcx, 0x3c
    rcx = t133;

    // 0x180f0083f: mov rbx, r15
    rbx = v4546;

    // 0x180f00842: shr rbx, 0x20
    rbx = t134;

    // 0x180f00846: shr rbx, cl
    rbx = t135;

    // 0x180f0084c: xor rbx, r15
    rbx = t136;

    // 0x180f0084f: imul rbx, rax
    rbx = t137;

    // 0x180f00853: xor rbx, r9
    rbx = t138;

    // 0x180f00856: sub rbx, r10
    rbx = v4593;

    // 0x180f00859: sub rbx, r13
    rbx = v4600;

    // 0x180f0085c: sub rbx, r8
    rbx = v4608;

    // 0x180f0085f: sub rbx, r11
    rbx = v4616;

    // 0x180f0086c: add rax, rbx
    rax = t139;

    // 0x180f0086f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180f00878: add rsi, rcx
    rsi = v4642;

    // 0x180f0087b: add rsi, r11
    rsi = v4655;

    // 0x180f0088f: add r13, rax
    r13 = v4673;

    // 0x180f0089c: mov rbx, qword ptr [rsp + 8]
    rbx = v3738;

    // 0x180f008b1: mov r8, qword ptr [rsp + 0x30]
    r8 = v3964;

    // 0x180f008b6: mov rax, r8
    rax = v4714;

    // 0x180f008b9: or rax, qword ptr [rsp + 0x10]
    rax = v3556;

    // 0x180f008be: mov r9, qword ptr [rsp + 0x20]
    r9 = v4116;

    // 0x180f008c3: mov r11, r9
    r11 = v4725;

    // 0x180f008c6: or r11, qword ptr [rsp + 0x18]
    r11 = v3657;

    // 0x180f008cb: or r11, rax
    r11 = v4718;

    // 0x180f008ce: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180f008d6: xor rcx, rsi
    rcx = t140;

    // 0x180f008d9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f008de: sub rax, rcx
    rax = t141;

    // 0x180f008e1: mov rdx, r11
    rdx = v4736;

    // 0x180f008e4: mov r15, qword ptr [rsp + 0x60]
    r15 = v3210;

    // 0x180f008e9: or rdx, r15
    rdx = v4764;

    // 0x180f008f0: or r14, rdi
    r14 = v4513;

    // 0x180f00900: sub rax, rcx
    rax = t142;

    // 0x180f00903: add rcx, rdx
    rcx = v4745;

    // 0x180f00906: sub rax, rdx
    rax = v4793;

    // 0x180f00913: add rdx, rax
    rdx = t143;

    // 0x180f0091a: add rdx, rcx
    rdx = v4801;

    // 0x180f0091d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f00927: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f0092c: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180f00934: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f0095f: mov rdx, rax
    rdx = v4856;

    // 0x180f00962: sub rdx, rbp
    rdx = t144;

    // 0x180f00969: add rdx, rbp
    rdx = v3051;

    // 0x180f0096c: sub rcx, rdx
    rcx = t145;

    // 0x180f00973: xor r10, rsi
    r10 = t146;

    // 0x180f00976: sub r10, rdx
    r10 = t147;

    // 0x180f00979: sub r10, rcx
    r10 = v4940;

    // 0x180f0097c: add rcx, rdx
    rcx = v4913;

    // 0x180f00983: add rcx, r10
    rcx = v4956;

    // 0x180f00993: xor rcx, rsi
    rcx = t148;

    // 0x180f00996: mov rdx, rcx
    rdx = v4989;

    // 0x180f00999: mov r10, qword ptr [rsp + 0x70]
    r10 = v2907;

    // 0x180f0099e: sub rdx, r10
    rdx = v4996;

    // 0x180f009a5: add rdx, r10
    rdx = v4998;

    // 0x180f009a8: sub rdi, rdx
    rdi = v4854;

    // 0x180f009af: sub rbp, rdx
    rbp = v3051;

    // 0x180f009b2: sub rbp, rdi
    rbp = v5032;

    // 0x180f009b5: add rdi, rdx
    rdi = v5012;

    // 0x180f009bc: add rdi, rbp
    rdi = v5056;

    // 0x180f009c9: mov r10, rbx
    r10 = v4695;

    // 0x180f009cf: sub rax, r11
    rax = t149;

    // 0x180f009dc: add rdx, rax
    rdx = t150;

    // 0x180f009df: mov rbx, qword ptr [rsp + 0x48]
    rbx = v3536;

    // 0x180f009e4: or rbx, qword ptr [rsp + 0x50]
    rbx = t151;

    // 0x180f009f6: or rbx, qword ptr [rsp + 0x58]
    rbx = t152;

    // 0x180f00a03: setne bl
    rbx = t153;

    // 0x180f00a06: or bl, r10b
    rbx = t154;

    // 0x180f00a09: and bl, al
    rbx = t155;

    // 0x180f00a0b: mov r10, r14
    r10 = v4777;

    // 0x180f00a0e: or r10, r8
    r10 = v4714;

    // 0x180f00a11: mov rbp, r8
    rbp = v4714;

    // 0x180f00a14: movzx eax, bl
    rax = t156;

    // 0x180f00a17: or rax, r9
    rax = v5166;

    // 0x180f00a1a: or rax, r10
    rax = v5168;

    // 0x180f00a1d: imul rax, rdx
    rax = t157;

    // 0x180f00a2e: add rdx, rax
    rdx = t158;

    // 0x180f00a39: mov rax, qword ptr [rsp + 0x88]
    rax = v2987;

    // 0x180f00a46: mov r11, qword ptr [rsp + 0x80]
    r11 = v3087;

    // 0x180f00a51: mov rdx, qword ptr [rsp + 0x10]
    rdx = v3556;

    // 0x180f00a56: mov rbx, qword ptr [rsp + 0x18]
    rbx = v3657;

    // 0x180f00a5b: or rdx, rbx
    rdx = v5235;

    // 0x180f00a76: add r8, rdi
    r8 = v5250;

    // 0x180f00a7d: mov rax, r9
    rax = v4725;

    // 0x180f00a80: or rdx, r9
    rdx = v4725;

    // 0x180f00a83: or rdx, r10
    rdx = v5155;

    // 0x180f00a86: or rdx, r11
    rdx = v5226;

    // 0x180f00a89: sub rsi, rcx
    rsi = t159;

    // 0x180f00a8c: imul rdx, rsi
    rdx = v5287;

    // 0x180f00a90: add rdx, rcx
    rdx = t160;

    // 0x180f00aa5: add rcx, qword ptr [rsp + 0x68]
    rcx = t161;

    // 0x180f00abd: mov r9, qword ptr [rsp + 0x38]
    r9 = v4642;

    // 0x180f00ac2: add rcx, r9
    rcx = v5341;

    // 0x180f00ae2: or rbp, rax
    rbp = v5264;

    // 0x180f00ae9: add rdx, rsi
    rdx = v5371;

    // 0x180f00afe: add rcx, qword ptr [rsp + 0x40]
    rcx = t162;

    // 0x180f00b07: mov rax, r9
    rax = v5341;

    // 0x180f00b0a: mov r9, qword ptr [rsp + 0x28]
    r9 = v4839;

    // 0x180f00b1f: add rdx, rcx
    rdx = v5437;

    // 0x180f00b38: sub rdi, r8
    rdi = v5246;

    // 0x180f00b45: add rdx, rdi
    rdx = v5478;

    // 0x180f00b4c: sub rdi, rdx
    rdi = v5470;

    // 0x180f00b59: add rsi, rdi
    rsi = v5500;

    // 0x180f00b60: add rcx, r9
    rcx = v5425;

    // 0x180f00b63: add rcx, r8
    rcx = v5514;

    // 0x180f00b66: add rcx, rdx
    rcx = v5522;

    // 0x180f00b69: add rcx, rsi
    rcx = v5530;

    // 0x180f00b83: pop rbp
    rbp = v2057;

    // 0x1803dc443: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4831;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4968;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5060;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5196;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5299;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18001253c: mov rbx, r8
    rbx = v5596;

    // 0x18001253f: mov rsi, rcx
    rsi = v5604;

    // 0x18001254c: imul r8, r9
    r8 = t163;

    // 0x180012550: mov r13, r8
    r13 = v5778;

    // 0x180012553: shr r13, 0x20
    r13 = t164;

    // 0x180012557: mov rcx, r8
    rcx = v5778;

    // 0x18001255a: shr rcx, 0x3c
    rcx = t165;

    // 0x18001255e: shr r13, cl
    r13 = t166;

    // 0x180012575: xor r13, r8
    r13 = t167;

    // 0x180012578: imul r13, r9
    r13 = t168;

    // 0x18001257c: xor r13, rbx
    r13 = t169;

    // 0x180012583: mov rbp, rdx
    rbp = v5606;

    // 0x180012586: sub rbp, r14
    rbp = v5831;

    // 0x18001279d: imul r13, r12
    r13 = t170;

    // 0x1800127a1: xor r13, rax
    r13 = t171;

    // 0x180012831: pop rbx
    rbx = v5624;

    // 0x180012832: pop rbp
    rbp = v5646;

    // 0x180012833: pop rdi
    rdi = v5590;

    // 0x180012834: pop rsi
    rsi = v5632;

    // 0x180012835: pop r12
    r12 = v5626;

    // 0x180012837: pop r13
    r13 = v5636;

    // 0x180012839: pop r14
    r14 = v5616;

    // 0x18001283b: pop r15
    r15 = v5612;

    // 0x180390143: pop rax
    rax = v5807;

    // 0x18039025e: pop rbx
    rbx = v5887;

    // 0x18039025f: pop rax
    rax = v5976;

    // 0x1803901b4: pop rax
    rax = v6103;

    // 0x181193cf1: mov rax, qword ptr [r12]
    rax = v6530;

    // 0x180f08e30: mov rbp, rsp
    rbp = v6623;

    // 0x180f08e3a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v6251;

    // 0x180f08e42: mov r15, qword ptr [r12 + 0x198]
    r15 = v6584;

    // 0x180f08e86: mov rdi, qword ptr [r12 + 0x170]
    rdi = v6264;

    // 0x180f08e98: mov rax, r14
    rax = v6722;

    // 0x180f08eab: imul rdx, rcx
    rdx = v6742;

    // 0x180f08eb9: mov r8, rdi
    r8 = v6718;

    // 0x180f08ec3: mov rcx, r8
    rcx = v6765;

    // 0x180f08eca: mov rax, r8
    rax = v6765;

    // 0x180f08eef: mov rsi, rdi
    rsi = v6718;

    // 0x180f08ef9: mov rcx, rsi
    rcx = v6843;

    // 0x180f08f00: mov rbx, rsi
    rbx = v6843;

    // 0x180f08f1e: mov rdx, rdi
    rdx = v6718;

    // 0x180f08f21: mov r10, rdi
    r10 = v6718;

    // 0x180f08f2f: mov rcx, rdx
    rcx = v6914;

    // 0x180f08f36: mov r8, rdx
    r8 = v6914;

    // 0x180f08fad: mov rcx, r10
    rcx = v7055;

    // 0x180f08fb4: mov r11, r10
    r11 = v7055;

    // 0x180f08fee: mov r10, rdx
    r10 = v7126;

    // 0x180f0900a: sub rax, rcx
    rax = v7171;

    // 0x180f09010: add rdi, rcx
    rdi = v7187;

    // 0x180f09013: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6675;

    // 0x180f0901f: imul rax, rcx
    rax = v7179;

    // 0x180f0904f: sub rax, r8
    rax = v7262;

    // 0x180f09055: add rsi, r8
    rsi = v7278;

    // 0x180f09058: imul rax, rcx
    rax = v7270;

    // 0x180f09088: sub rax, r8
    rax = v7342;

    // 0x180f09092: add rdx, r8
    rdx = v7358;

    // 0x180f09095: imul rax, rcx
    rax = v7350;

    // 0x180f090c4: sub rax, r9
    rax = v7435;

    // 0x180f090c7: imul rax, rcx
    rax = v7447;

    // 0x180f090ce: add rdx, r9
    rdx = v7459;

    // 0x180f090e5: mov r11, rdi
    r11 = v7494;

    // 0x180f090ef: mov rcx, r11
    rcx = v7507;

    // 0x180f090f6: mov r8, r11
    r8 = v7507;

    // 0x180f0910a: mov r14, rdi
    r14 = v7494;

    // 0x180f09114: mov rcx, r14
    rcx = v7547;

    // 0x180f0911b: mov r9, r14
    r9 = v7547;

    // 0x180f0914d: mov r10, rdi
    r10 = v7494;

    // 0x180f09157: mov rcx, r10
    rcx = v7625;

    // 0x180f0915e: mov r11, r10
    r11 = v7625;

    // 0x180f09165: shr r11, cl
    r11 = v7640;

    // 0x180f09193: mov rcx, rdi
    rcx = v7697;

    // 0x180f0919a: mov r10, rdi
    r10 = v7697;

    // 0x180f091e5: mov rax, qword ptr [r12]
    rax = v6563;

    // 0x180f091f0: mov rax, qword ptr [r12 + 8]
    rax = v5893;

    // 0x180f091fc: mov rax, qword ptr [r12 + 0x38]
    rax = v5778;

    // 0x180f09208: mov rax, qword ptr [r12 + 0x50]
    rax = v6087;

    // 0x180f09214: mov rax, qword ptr [r12 + 0x78]
    rax = v5793;

    // 0x180f0921d: mov rax, qword ptr [r12 + 0x80]
    rax = v5606;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    rax = t172;

    // 0x180f09238: mov rax, qword ptr [r12 + 0xb8]
    rax = v5905;

    // 0x180f09244: mov rax, qword ptr [r12 + 0xc8]
    rax = v5776;

    // 0x180f09253: mov rax, qword ptr [r12 + 0xf0]
    rax = v6100;

    // 0x180f09262: mov rax, qword ptr [r12 + 0xf8]
    rax = v5899;

    // 0x180f09271: mov rax, qword ptr [r12 + 0x120]
    rax = v5896;

    // 0x180f09280: mov rax, qword ptr [r12 + 0x138]
    rax = v5902;

    // 0x180f09296: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6802;

    // 0x180f092ac: mov r14, r10
    r14 = v7986;

    // 0x180f092af: xor r14, r8
    r14 = v7990;

    // 0x180f092b6: mov rcx, r14
    rcx = v8001;

    // 0x180f092bd: mov rbx, r14
    rbx = v8001;

    // 0x180f092d1: mov rax, r10
    rax = v7986;

    // 0x180f092d4: xor rax, rdi
    rax = v8030;

    // 0x180f092db: mov rcx, rax
    rcx = v8041;

    // 0x180f092e9: mov r12, rax
    r12 = v8041;

    // 0x180f092f0: shr r12, cl
    r12 = v8067;

    // 0x180f0931b: mov r14, r10
    r14 = v7986;

    // 0x180f0931e: xor r14, rax
    r14 = v8119;

    // 0x180f09325: mov rcx, r14
    rcx = v8130;

    // 0x180f0932c: mov r12, r14
    r12 = v8130;

    // 0x180f09357: mov rax, r10
    rax = v7986;

    // 0x180f0935a: xor rax, rdx
    rax = v8186;

    // 0x180f09361: mov rcx, rax
    rcx = v8197;

    // 0x180f09368: mov r12, rax
    r12 = v8197;

    // 0x180f093a3: mov r15, r10
    r15 = v7986;

    // 0x180f09440: mov rax, rbx
    rax = v8591;

    // 0x180f0944a: mov rcx, rax
    rcx = v8604;

    // 0x180f09451: mov r8, rax
    r8 = v8604;

    // 0x180f09468: mov rdx, rbx
    rdx = v8591;

    // 0x180f09472: mov rcx, rdx
    rcx = v8651;

    // 0x180f09479: mov r14, rdx
    r14 = v8651;

    // 0x180f0949b: mov rdx, rbx
    rdx = v8591;

    // 0x180f094a5: mov rcx, rdx
    rcx = v8713;

    // 0x180f094ac: mov r10, rdx
    r10 = v8713;

    // 0x180f094f4: mov rdx, rbx
    rdx = v8591;

    // 0x180f094fe: mov rcx, rdx
    rcx = v8820;

    // 0x180f09505: mov r10, rdx
    r10 = v8820;

    // 0x180f0954b: mov rcx, rbx
    rcx = v8917;

    // 0x180f09552: mov rdx, rbx
    rdx = v8917;

    // 0x180f09566: mov r15, qword ptr [rbp - 0x40]
    r15 = v7218;

    // 0x180f0956a: mov r12, qword ptr [rbp - 0x68]
    r12 = v7904;

    // 0x180f095b6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6718;

    // 0x180f095ba: mov r8, rbx
    r8 = v9045;

    // 0x180f095c4: mov rcx, r8
    rcx = v9056;

    // 0x180f095cb: mov rdx, r8
    rdx = v9056;

    // 0x180f095df: mov r15, qword ptr [rbp - 0x60]
    r15 = v7969;

    // 0x180f095f8: mov rsi, rbx
    rsi = v9045;

    // 0x180f09602: mov rcx, rsi
    rcx = v9122;

    // 0x180f09609: mov r8, rsi
    r8 = v9122;

    // 0x180f0962a: mov r15, rax
    r15 = v9171;

    // 0x180f0963e: mov rsi, rbx
    rsi = v9045;

    // 0x180f09648: mov rcx, rsi
    rcx = v9202;

    // 0x180f0964f: mov r8, rsi
    r8 = v9202;

    // 0x180f0967e: imul r11, rax
    r11 = v8744;

    // 0x180f09684: mov rax, rcx
    rax = v9251;

    // 0x180f09698: mov r8, rbx
    r8 = v9045;

    // 0x180f096a2: mov rcx, r8
    rcx = v9322;

    // 0x180f096a9: mov r10, r8
    r10 = v9322;

    // 0x180f096d6: mov r10, rax
    r10 = v9396;

    // 0x180f096e3: mov r8, rbx
    r8 = v9045;

    // 0x180f096ed: mov rcx, r8
    rcx = v9411;

    // 0x180f096f4: mov r14, r8
    r14 = v9411;

    // 0x180f09708: mov r15, qword ptr [rbp - 0x30]
    r15 = v7389;

    // 0x180f09728: mov rax, r14
    rax = v9480;

    // 0x180f0973b: mov rax, rbx
    rax = v9045;

    // 0x180f09745: mov rcx, rax
    rcx = v9527;

    // 0x180f0974c: mov rdx, rax
    rdx = v9527;

    // 0x180f0975a: add r14, r11
    r14 = v9289;

    // 0x180f0976f: mov rax, qword ptr [rbp - 0x50]
    rax = v6647;

    // 0x180f09773: mov r11, qword ptr [rbp - 8]
    r11 = v6705;

    // 0x180f0978b: imul r12, rax
    r12 = v9621;

    // 0x180f0978f: mov rcx, rdx
    rcx = v9579;

    // 0x180f097a5: mov rdi, rax
    rdi = v9653;

    // 0x180f097b2: mov r8, rbx
    r8 = v9045;

    // 0x180f097bc: mov rcx, r8
    rcx = v9674;

    // 0x180f097c3: mov rdx, r8
    rdx = v9674;

    // 0x180f097da: mov r10, rbx
    r10 = v9045;

    // 0x180f097e4: mov rcx, r10
    rcx = v9721;

    // 0x180f097eb: mov r8, r10
    r8 = v9721;

    // 0x180f0980d: mov r9, rbx
    r9 = v9045;

    // 0x180f09817: mov rcx, r9
    rcx = v9783;

    // 0x180f0981e: mov r10, r9
    r10 = v9783;

    // 0x180f09835: mov rcx, rax
    rcx = v9814;

    // 0x180f0985d: mov rax, qword ptr [rbp - 0x20]
    rax = v7139;

    // 0x180f0987d: mov r9, rbx
    r9 = v9045;

    // 0x180f09880: mov r15, rbx
    r15 = v9045;

    // 0x180f0988a: mov rcx, r9
    rcx = v9918;

    // 0x180f09891: mov r10, r9
    r10 = v9918;

    // 0x180f098a5: mov rax, qword ptr [rbp - 0x38]
    rax = v7475;

    // 0x180f098b6: mov rax, r11
    rax = v9599;

    // 0x180f098e1: mov rax, rsi
    rax = v10013;

    // 0x180f098f2: mov r8, r15
    r8 = v9909;

    // 0x180f098fc: mov rcx, r8
    rcx = v10044;

    // 0x180f09903: mov r9, r8
    r9 = v10044;

    // 0x180f0991b: mov rcx, r9
    rcx = v10084;

    // 0x180f0992b: sub rcx, rdi
    rcx = v10112;

    // 0x180f0993f: lea rdx, [r12 + rdi]
    rdx = v9629;

    // 0x180f09947: add rcx, rsi
    rcx = v10155;

    // 0x180f09961: mov rax, qword ptr [rbp - 0x90]
    rax = v7825;

    // 0x180f09968: mov r9, rax
    r9 = v10177;

    // 0x180f0996b: xor r9, r8
    r9 = t173;

    // 0x180f0996e: imul r9, r8
    r9 = t174;

    // 0x180f09972: mov rcx, r9
    rcx = v10188;

    // 0x180f09975: shr rcx, 0x3c
    rcx = t175;

    // 0x180f09979: mov r15, r9
    r15 = v10188;

    // 0x180f0997c: shr r15, 0x20
    r15 = t176;

    // 0x180f09980: shr r15, cl
    r15 = t177;

    // 0x180f09983: xor r15, r9
    r15 = t178;

    // 0x180f09990: mov r13, rax
    r13 = v10177;

    // 0x180f09993: xor r13, r9
    r13 = t179;

    // 0x180f09996: imul r13, r9
    r13 = t180;

    // 0x180f0999a: mov rcx, r13
    rcx = v10235;

    // 0x180f0999d: shr rcx, 0x3c
    rcx = t181;

    // 0x180f099a1: mov r10, r13
    r10 = v10235;

    // 0x180f099a4: shr r10, 0x20
    r10 = t182;

    // 0x180f099a8: shr r10, cl
    r10 = t183;

    // 0x180f099ab: imul r15, r8
    r15 = t184;

    // 0x180f099af: xor r10, r13
    r10 = t185;

    // 0x180f099b2: imul r10, r9
    r10 = t186;

    // 0x180f099b6: xor r10, r15
    r10 = t187;

    // 0x180f099c3: mov r9, rax
    r9 = v10177;

    // 0x180f099c6: xor r9, r8
    r9 = t188;

    // 0x180f099c9: imul r9, r8
    r9 = t189;

    // 0x180f099cd: mov rcx, r9
    rcx = v10297;

    // 0x180f099d0: shr rcx, 0x3c
    rcx = t190;

    // 0x180f099d4: mov r13, r9
    r13 = v10297;

    // 0x180f099d7: shr r13, 0x20
    r13 = t191;

    // 0x180f099db: shr r13, cl
    r13 = t192;

    // 0x180f099e8: xor rcx, r10
    rcx = t193;

    // 0x180f099eb: xor r13, r9
    r13 = t194;

    // 0x180f099ee: imul r13, r8
    r13 = t195;

    // 0x180f099f2: xor r13, r15
    r13 = t196;

    // 0x180f099ff: xor r10, r13
    r10 = t197;

    // 0x180f09a02: or r10, rcx
    r10 = t198;

    // 0x180f09a0f: mov r9, rax
    r9 = v10177;

    // 0x180f09a12: xor r9, r8
    r9 = t199;

    // 0x180f09a15: imul r9, r8
    r9 = t200;

    // 0x180f09a19: mov rcx, r9
    rcx = v10380;

    // 0x180f09a1c: shr rcx, 0x3c
    rcx = t201;

    // 0x180f09a20: mov r13, r9
    r13 = v10380;

    // 0x180f09a23: shr r13, 0x20
    r13 = t202;

    // 0x180f09a27: shr r13, cl
    r13 = t203;

    // 0x180f09a2a: xor r13, r9
    r13 = t204;

    // 0x180f09a2d: imul r13, r8
    r13 = t205;

    // 0x180f09a31: xor r13, r15
    r13 = t206;

    // 0x180f09a3e: xor rcx, r13
    rcx = t207;

    // 0x180f09a41: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6647;

    // 0x180f09a48: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7158;

    // 0x180f09a53: imul r11, r13
    r11 = v10167;

    // 0x180f09a5a: or rcx, r10
    rcx = t208;

    // 0x180f09a5d: sete r8b
    r8 = t209;

    // 0x180f09a6b: xor rax, r9
    rax = t210;

    // 0x180f09a6e: imul rax, r9
    rax = t211;

    // 0x180f09a72: mov rcx, rax
    rcx = v10480;

    // 0x180f09a75: shr rcx, 0x3c
    rcx = t212;

    // 0x180f09a79: mov r10, rax
    r10 = v10480;

    // 0x180f09a7c: shr r10, 0x20
    r10 = t213;

    // 0x180f09a80: shr r10, cl
    r10 = t214;

    // 0x180f09a83: and ebx, r8d
    rbx = t215;

    // 0x180f09a86: xor r10, rax
    r10 = t216;

    // 0x180f09a89: imul r10, r9
    r10 = t217;

    // 0x180f09a8d: xor r10, r15
    r10 = t218;

    // 0x180f09a90: sub r10, r14
    r10 = t219;

    // 0x180f09a93: sub r10, r12
    r10 = t220;

    // 0x180f09a96: sub r10, qword ptr [rbp - 0xc8]
    r10 = v10543;

    // 0x180f09a9d: sub r10, rsi
    r10 = v10551;

    // 0x180f09aa0: sub r10, r11
    r10 = t221;

    // 0x180f09aad: add rax, r10
    rax = t222;

    // 0x180f09aba: add r14, rsi
    r14 = v10593;

    // 0x180f09ac0: imul rax, rbx
    rax = t223;

    // 0x180f09ad1: add r14, rax
    r14 = t224;

    // 0x180f09ae2: mov rdx, rdi
    rdx = v10436;

    // 0x180f09ae8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7930;

    // 0x180f09aef: mov rcx, rdi
    rcx = v10661;

    // 0x180f09af2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7838;

    // 0x180f09af9: sub rcx, rsi
    rcx = t225;

    // 0x180f09afc: add rcx, rax
    rcx = t226;

    // 0x180f09b09: add rax, rcx
    rax = t227;

    // 0x180f09b0c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8794;

    // 0x180f09b10: or rcx, qword ptr [rbp - 0xd8]
    rcx = v8891;

    // 0x180f09b17: mov r14, qword ptr [rbp - 0x30]
    r14 = v9451;

    // 0x180f09b1b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9019;

    // 0x180f09b22: or r9, r14
    r9 = v10702;

    // 0x180f09b25: or rcx, r9
    rcx = v10706;

    // 0x180f09b28: mov r9, rcx
    r9 = v10713;

    // 0x180f09b3c: mov r10, rdx
    r10 = v10652;

    // 0x180f09b3f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6645;

    // 0x180f09b43: sub rdx, rsi
    rdx = t228;

    // 0x180f09b46: add rdx, rcx
    rdx = t229;

    // 0x180f09b4d: sub rdx, rax
    rdx = v10754;

    // 0x180f09b5a: add r15, rdx
    r15 = t230;

    // 0x180f09b5d: mov r12, qword ptr [rbp - 0x10]
    r12 = v9601;

    // 0x180f09b61: imul r15, r12
    r15 = v10776;

    // 0x180f09b65: add r15, rax
    r15 = v10786;

    // 0x180f09b68: or rbx, r13
    rbx = t231;

    // 0x180f09b6b: mov rcx, rsi
    rcx = v10665;

    // 0x180f09b6e: add rcx, r15
    rcx = t232;

    // 0x180f09b71: mov rdx, rbx
    rdx = v10798;

    // 0x180f09b74: mov r13, qword ptr [rbp - 0x20]
    r13 = v9874;

    // 0x180f09b78: or rdx, r13
    rdx = v10815;

    // 0x180f09b7b: mov r11, qword ptr [rbp - 8]
    r11 = v10013;

    // 0x180f09b7f: or rdx, r11
    rdx = v10819;

    // 0x180f09b86: neg r15
    r15 = t233;

    // 0x180f09b89: imul r15, rdx
    r15 = t234;

    // 0x180f09b8d: add r15, rcx
    r15 = t235;

    // 0x180f09b9a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8289;

    // 0x180f09ba1: add rcx, rax
    rcx = v10866;

    // 0x180f09bcc: mov rax, rdi
    rax = v10661;

    // 0x180f09bcf: sub rax, rdx
    rax = t236;

    // 0x180f09bd2: mov r9, qword ptr [rbp - 0x40]
    r9 = v9271;

    // 0x180f09bd6: mov rcx, r9
    rcx = v10958;

    // 0x180f09bd9: imul rcx, rax
    rcx = v10950;

    // 0x180f09bdd: lea rsi, [rdx + rcx]
    rsi = t237;

    // 0x180f09be1: mov r8, qword ptr [rbp - 0x70]
    r8 = v7864;

    // 0x180f09be5: sub r8, rsi
    r8 = t238;

    // 0x180f09be8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7891;

    // 0x180f09bec: sub rdi, rsi
    rdi = t239;

    // 0x180f09bef: mov r10, r8
    r10 = v10970;

    // 0x180f09bf6: sub rdi, r10
    rdi = v10980;

    // 0x180f09bf9: imul rdi, r12
    rdi = v10994;

    // 0x180f09bfd: sub r8, r10
    r8 = v10970;

    // 0x180f09c00: sub r8, rdi
    r8 = t240;

    // 0x180f09c03: sub rax, rcx
    rax = t241;

    // 0x180f09c06: sub rax, r10
    rax = v11022;

    // 0x180f09c09: add r10, rdx
    r10 = v10941;

    // 0x180f09c0c: add r10, rcx
    r10 = t242;

    // 0x180f09c0f: or r11, r13
    r11 = v10817;

    // 0x180f09c12: mov rcx, r8
    rcx = v11014;

    // 0x180f09c1d: sub rax, rcx
    rax = v11030;

    // 0x180f09c20: sub rax, rdi
    rax = t243;

    // 0x180f09c23: add r10, rdi
    r10 = t244;

    // 0x180f09c26: add r10, rcx
    r10 = v11094;

    // 0x180f09c29: imul rax, rbx
    rax = t245;

    // 0x180f09c2d: add r10, rax
    r10 = t246;

    // 0x180f09c30: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7956;

    // 0x180f09c37: mov rcx, rsi
    rcx = v11122;

    // 0x180f09c3a: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t247;

    // 0x180f09c45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7825;

    // 0x180f09c4c: sub rcx, rdi
    rcx = t248;

    // 0x180f09c4f: mov rdx, r9
    rdx = v10958;

    // 0x180f09c52: imul rdx, rcx
    rdx = v11146;

    // 0x180f09c56: lea rax, [rdi + rdx]
    rax = t249;

    // 0x180f09c5a: mov r12, qword ptr [rbp - 0x120]
    r12 = v7877;

    // 0x180f09c61: sub r12, rax
    r12 = t250;

    // 0x180f09c6e: mov r13, qword ptr [rbp - 0x50]
    r13 = v6647;

    // 0x180f09c75: sub r9, rax
    r9 = t251;

    // 0x180f09c78: mov r8, r14
    r8 = v10702;

    // 0x180f09c7f: sub r9, r8
    r9 = v11183;

    // 0x180f09c8c: add rax, r9
    rax = t252;

    // 0x180f09c8f: mov r14, qword ptr [rbp - 0x10]
    r14 = v9601;

    // 0x180f09c93: imul rax, r14
    rax = v11207;

    // 0x180f09c97: sub r12, r8
    r12 = v11164;

    // 0x180f09c9a: sub r12, rax
    r12 = t253;

    // 0x180f09c9d: sub rcx, rdx
    rcx = t254;

    // 0x180f09ca0: sub rcx, r8
    rcx = v11237;

    // 0x180f09ca3: add r8, rdi
    r8 = v11144;

    // 0x180f09ca6: add r8, rdx
    r8 = t255;

    // 0x180f09ca9: mov rdx, r12
    rdx = v11229;

    // 0x180f09cb0: sub rcx, rdx
    rcx = v11245;

    // 0x180f09cb3: sub rcx, rax
    rcx = t256;

    // 0x180f09cb6: add r8, rax
    r8 = t257;

    // 0x180f09cb9: add r8, rdx
    r8 = v11291;

    // 0x180f09cbc: imul rcx, rbx
    rcx = t258;

    // 0x180f09cc0: mov r11, rbx
    r11 = v10798;

    // 0x180f09cc3: add r8, rcx
    r8 = t259;

    // 0x180f09ce0: xor rcx, rsi
    rcx = t260;

    // 0x180f09ce3: mov rax, qword ptr [rbp - 0x128]
    rax = v7917;

    // 0x180f09cea: sub rcx, rax
    rcx = t261;

    // 0x180f09cf2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6718;

    // 0x180f09cf6: mov r13, rdx
    r13 = v11361;

    // 0x180f09cfc: sub r13, rcx
    r13 = v11365;

    // 0x180f09cff: imul r13, r14
    r13 = v11373;

    // 0x180f09d03: add r13, rcx
    r13 = v11381;

    // 0x180f09d0c: imul r13, qword ptr [rbp - 0x28]
    r13 = t262;

    // 0x180f09d11: add r13, rax
    r13 = t263;

    // 0x180f09d1e: mov rdi, rdx
    rdi = v11361;

    // 0x180f09d28: mov rcx, rdi
    rcx = v11432;

    // 0x180f09d2f: mov rsi, rdi
    rsi = v11432;

    // 0x180f09d43: mov rbx, rdx
    rbx = v11361;

    // 0x180f09d4d: mov rcx, rdx
    rcx = v11472;

    // 0x180f09d54: mov rax, rdx
    rax = v11472;

    // 0x180f09d8a: mov rdx, rbx
    rdx = v11463;

    // 0x180f09d8d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7930;

    // 0x180f09d94: sub rdx, rcx
    rdx = t264;

    // 0x180f09d97: imul rdx, r14
    rdx = v11549;

    // 0x180f09d9b: add rcx, rdx
    rcx = t265;

    // 0x180f09d9e: sub rax, rcx
    rax = t266;

    // 0x180f09da1: mov rsi, rcx
    rsi = v11561;

    // 0x180f09dae: add rcx, rax
    rcx = t267;

    // 0x180f09db6: add rsi, rcx
    rsi = v11577;

    // 0x180f09db9: add rcx, rdx
    rcx = v11557;

    // 0x180f09dbc: mov rax, qword ptr [rbp - 8]
    rax = v10013;

    // 0x180f09dc4: or rax, r11
    rax = v11311;

    // 0x180f09dc7: neg rcx
    rcx = t268;

    // 0x180f09dca: imul rcx, rax
    rcx = t269;

    // 0x180f09dce: add rcx, rsi
    rcx = t270;

    // 0x180f09ddb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6647;

    // 0x180f09de2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7943;

    // 0x180f09e04: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6675;

    // 0x180f09e0b: or rdi, r9
    rdi = v11698;

    // 0x180f09e0e: or rdi, r11
    rdi = v11311;

    // 0x180f09e11: or rdi, qword ptr [rbp - 0x70]
    rdi = v11707;

    // 0x180f09e15: imul rdi, rsi
    rdi = t271;

    // 0x180f09e26: add r11, rdi
    r11 = t272;

    // 0x180f09e29: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9378;

    // 0x180f09e37: mov rbx, qword ptr [rbp - 0x78]
    rbx = v11126;

    // 0x180f09e3b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7956;

    // 0x180f09e42: sub rbx, r14
    rbx = t273;

    // 0x180f09e45: mov rdi, r9
    rdi = v11698;

    // 0x180f09e54: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7104;

    // 0x180f09e66: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9989;

    // 0x180f09e7e: mov r12, qword ptr [rbp - 0x130]
    r12 = v6526;

    // 0x180f09e85: mov r9, qword ptr [rbp - 0x38]
    r9 = v10631;

    // 0x180f09eb7: setne cl
    rcx = t274;

    // 0x180f09eba: or cl, dil
    rcx = t274;

    // 0x180f09ed6: mov r10, qword ptr [rbp - 0x80]
    r10 = v11311;

    // 0x180f09eda: or rax, r10
    rax = v11954;

    // 0x180f09edd: imul rax, rbx
    rax = t275;

    // 0x180f09ee1: add rax, r14
    rax = t276;

    // 0x180f09eec: mov rax, qword ptr [rbp - 0x48]
    rax = v6718;

    // 0x180f09ef0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8289;

    // 0x180f09ef7: sub rax, rcx
    rax = v11986;

    // 0x180f09efa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10828;

    // 0x180f09efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9601;

    // 0x180f09f02: or rdx, rdi
    rdx = t277;

    // 0x180f09f05: imul rdx, rax
    rdx = t278;

    // 0x180f09f09: add rdx, rcx
    rdx = v12009;

    // 0x180f09f14: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9480;

    // 0x180f09f1b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9579;

    // 0x180f09f32: mov r8, qword ptr [rbp - 0x20]
    r8 = v9874;

    // 0x180f09f3a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10084;

    // 0x180f09f41: sub rcx, rax
    rcx = v12062;

    // 0x180f09f44: mov rsi, rcx
    rsi = v12070;

    // 0x180f09f5b: add rdx, rax
    rdx = v12090;

    // 0x180f09f6b: mov r9, qword ptr [rbp - 8]
    r9 = v10013;

    // 0x180f09f73: add rax, rcx
    rax = v12108;

    // 0x180f09f88: mov rax, qword ptr [rbp - 0x40]
    rax = v9271;

    // 0x180f09f8c: imul rcx, rax
    rcx = v12141;

    // 0x180f09fa1: imul rdx, rax
    rdx = v12157;

    // 0x180f09fbd: sub rdx, rax
    rdx = v12159;

    // 0x180f09fcd: imul rsi, rdi
    rsi = v12195;

    // 0x180f09fe5: sub rdx, rdi
    rdx = v12207;

    // 0x180f09ff9: sub rdx, r8
    rdx = v12229;

    // 0x180f0a009: imul r9, r10
    r9 = t279;

    // 0x180f0a00d: add rax, rcx
    rax = v12149;

    // 0x180f0a013: add rax, rdi
    rax = v12281;

    // 0x180f0a016: add rax, r8
    rax = v12289;

    // 0x180f0a019: add rax, r9
    rax = t280;

    // 0x180f0a026: add rcx, rax
    rcx = t281;

    // 0x180f0a029: add rcx, qword ptr [rbp - 0x38]
    rcx = t282;

    // 0x180f0a034: pop rbp
    rbp = v5890;

    // 0x1803bc935: mov rsp, r12
    rsp = v11823;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5893;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10858;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11114;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11313;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5608;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5908;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5905;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11413;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11641;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11735;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11967;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5902;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12013;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5890;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5650;

    // 0x180185c29: mov r15, rdx
    r15 = v12373;

    // 0x180185c2c: mov r8, rcx
    r8 = v12371;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v12539;

    // 0x180185c78: imul rax, rdx
    rax = t283;

    // 0x180185c7c: mov rbp, rax
    rbp = v12559;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t284;

    // 0x180185c83: mov rcx, rax
    rcx = v12559;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t285;

    // 0x180185c8a: shr rbp, cl
    rbp = t286;

    // 0x180185ca1: xor rbp, rax
    rbp = t287;

    // 0x180185cae: imul rbp, rdx
    rbp = t288;

    // 0x180185cb2: xor rbp, r15
    rbp = t289;

    // 0x180185e2a: imul rax, rbp
    rax = t290;

    // 0x180185e2e: xor r14, r15
    r14 = t291;

    // 0x180185e31: xor r14, rax
    r14 = t292;

    // 0x180185e34: imul rsi, rbp
    rsi = t293;

    // 0x180185e38: xor rbx, r15
    rbx = t294;

    // 0x180185e3b: xor rbx, rsi
    rbx = t295;

    // 0x180185e3e: imul rdi, rbp
    rdi = t296;

    // 0x180185e42: xor rdi, r10
    rdi = t297;

    // 0x180185e45: imul r12, rbp
    r12 = t298;

    // 0x180185e50: neg r12
    r12 = t299;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t300;

    // 0x180185e6c: neg rax
    rax = t301;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t302;

    // 0x180185e88: neg rax
    rax = t303;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t304;

    // 0x180185e9a: neg r13
    r13 = t305;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t306;

    // 0x180185eac: sub rax, r9
    rax = t307;

    // 0x180185eaf: mov r8, r14
    r8 = v12642;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t315;
    *(uint8_t*)0x7fff001fee7e = t316;
    *(uint8_t*)0x7fff001fee7d = t317;
    *(uint8_t*)0x7fff001fee7c = t318;
    *(uint8_t*)0x7fff001fee7b = t319;
    *(uint8_t*)0x7fff001fee7a = t320;
    *(uint8_t*)0x7fff001fee79 = t321;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t336;
    *(uint8_t*)0x7fff001feec6 = t337;
    *(uint8_t*)0x7fff001feec5 = t338;
    *(uint8_t*)0x7fff001feec4 = t339;
    *(uint8_t*)0x7fff001feec3 = t340;
    *(uint8_t*)0x7fff001feec2 = t341;
    *(uint8_t*)0x7fff001feec1 = t342;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t343;
    *(uint8_t*)0x7fff001feee6 = t344;
    *(uint8_t*)0x7fff001feee5 = t345;
    *(uint8_t*)0x7fff001feee4 = t346;
    *(uint8_t*)0x7fff001feee3 = t347;
    *(uint8_t*)0x7fff001feee2 = t348;
    *(uint8_t*)0x7fff001feee1 = t349;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t350;
    *(uint8_t*)0x7fff001feefe = t351;
    *(uint8_t*)0x7fff001feefd = t352;
    *(uint8_t*)0x7fff001feefc = t353;
    *(uint8_t*)0x7fff001feefb = t354;
    *(uint8_t*)0x7fff001feefa = t355;
    *(uint8_t*)0x7fff001feef9 = t356;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e64a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a10359: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a1036a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f00259: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f00315: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fee28 = v2987;

    // 0x180f0032a: mov qword ptr [rsp + 0x70], r10
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x180f00369: mov qword ptr [rsp + 0x80], rsi
    *(uint64_t*)0x7fff001fee20 = v3087;

    // 0x180f003bd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9e7befb77bb7bd6;

    // 0x180f003c3: mov qword ptr [rsp + 0x78], rdx
    *(uint64_t*)0x7fff001fee18 = v3193;

    // 0x180f003d2: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x180f003e5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeaaca0f3d3fa6e37;

    // 0x180f003f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeaaca0f3d3fa6e38;

    // 0x180f0046a: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedf7 = t392;
    *(uint8_t*)0x7fff001fedf6 = t393;
    *(uint8_t*)0x7fff001fedf5 = t394;
    *(uint8_t*)0x7fff001fedf4 = t395;
    *(uint8_t*)0x7fff001fedf3 = t396;
    *(uint8_t*)0x7fff001fedf2 = t397;
    *(uint8_t*)0x7fff001fedf1 = t398;
    *(uint64_t*)0x7fff001fedf0 = v3376;

    // 0x180f004d3: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fedff = t399;
    *(uint8_t*)0x7fff001fedfe = t400;
    *(uint8_t*)0x7fff001fedfd = t401;
    *(uint8_t*)0x7fff001fedfc = t402;
    *(uint8_t*)0x7fff001fedfb = t403;
    *(uint8_t*)0x7fff001fedfa = t404;
    *(uint8_t*)0x7fff001fedf9 = t405;
    *(uint64_t*)0x7fff001fedf8 = v3496;

    // 0x180f004ef: mov qword ptr [rsp + 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v3536;

    // 0x180f004f9: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedb0 = v3556;

    // 0x180f0054c: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x180f0055b: mov qword ptr [rsp + 0x68], r11
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v3686;

    // 0x180f00587: cmp r14, rax
    *(bytes<0>*)<sym> = 0xae5d82d236500d6e;

    // 0x180f00652: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x180f006a0: cmp r11, rax
    *(bytes<0>*)<sym> = t420;

    // 0x180f006d1: mov qword ptr [rsp + 0x20], rsi
    *(uint64_t*)0x7fff001fedc0 = v4116;

    // 0x180f006e0: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v4145;

    // 0x180f0070c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5634b6487b7007be;

    // 0x180f0070f: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0xc1;
    *(uint8_t*)0x7fff001feda9 = 0x93;
    *(uint64_t*)0x7fff001feda8 = v3738;

    // 0x180f00873: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fedd8 = v4642;

    // 0x180f00922: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fedc8 = v4839;

    // 0x180f0093c: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v4685;

    // 0x180f00940: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t428;
    *(uint8_t*)0x7fff001fee7e = t429;
    *(uint8_t*)0x7fff001fee7d = t430;
    *(uint8_t*)0x7fff001fee7c = t431;
    *(uint8_t*)0x7fff001fee7b = t432;
    *(uint8_t*)0x7fff001fee7a = t433;
    *(uint8_t*)0x7fff001fee79 = t434;
    *(uint64_t*)0x7fff001fee78 = v4831;

    // 0x180f00986: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t435;
    *(uint8_t*)0x7fff001feebe = t436;
    *(uint8_t*)0x7fff001feebd = t437;
    *(uint8_t*)0x7fff001feebc = t438;
    *(uint8_t*)0x7fff001feebb = t439;
    *(uint8_t*)0x7fff001feeba = t440;
    *(uint8_t*)0x7fff001feeb9 = t441;
    *(uint64_t*)0x7fff001feeb8 = v4968;

    // 0x180f009fb: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v5060;

    // 0x180f00a14: movzx eax, bl
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x180f00a31: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v5196;

    // 0x180f00a93: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
    *(uint64_t*)0x7fff001fef60 = v5299;

    // 0x180f00aec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5390;

    // 0x180f00b22: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5445;

    // 0x18001252c: push r15
    *(uint8_t*)0x7fff001feff7 = t458;
    *(uint8_t*)0x7fff001feff6 = t459;
    *(uint8_t*)0x7fff001feff5 = t460;
    *(uint8_t*)0x7fff001feff4 = t461;
    *(uint8_t*)0x7fff001feff3 = t462;
    *(uint8_t*)0x7fff001feff2 = t463;
    *(uint8_t*)0x7fff001feff1 = t464;
    *(uint64_t*)0x7fff001feff0 = v5612;

    // 0x18001252e: push r14
    *(uint8_t*)0x7fff001fefef = t465;
    *(uint8_t*)0x7fff001fefee = t466;
    *(uint8_t*)0x7fff001fefed = t467;
    *(uint8_t*)0x7fff001fefec = t468;
    *(uint8_t*)0x7fff001fefeb = t469;
    *(uint8_t*)0x7fff001fefea = t470;
    *(uint8_t*)0x7fff001fefe9 = t471;
    *(uint64_t*)0x7fff001fefe8 = v5616;

    // 0x180012530: push r13
    *(uint8_t*)0x7fff001fefe7 = t472;
    *(uint8_t*)0x7fff001fefe6 = t473;
    *(uint8_t*)0x7fff001fefe5 = t474;
    *(uint8_t*)0x7fff001fefe4 = t475;
    *(uint8_t*)0x7fff001fefe3 = t476;
    *(uint8_t*)0x7fff001fefe2 = t477;
    *(uint8_t*)0x7fff001fefe1 = t478;
    *(uint64_t*)0x7fff001fefe0 = v5636;

    // 0x180012532: push r12
    *(uint64_t*)0x7fff001fefd8 = v5626;

    // 0x180012534: push rsi
    *(uint8_t*)0x7fff001fefd7 = t479;
    *(uint8_t*)0x7fff001fefd6 = t480;
    *(uint8_t*)0x7fff001fefd5 = t481;
    *(uint8_t*)0x7fff001fefd4 = t482;
    *(uint8_t*)0x7fff001fefd3 = t483;
    *(uint8_t*)0x7fff001fefd2 = t484;
    *(uint8_t*)0x7fff001fefd1 = t485;
    *(uint64_t*)0x7fff001fefd0 = v5632;

    // 0x180012535: push rdi
    *(uint8_t*)0x7fff001fefcf = t486;
    *(uint8_t*)0x7fff001fefce = t487;
    *(uint8_t*)0x7fff001fefcd = t488;
    *(uint8_t*)0x7fff001fefcc = t489;
    *(uint8_t*)0x7fff001fefcb = t490;
    *(uint8_t*)0x7fff001fefca = t491;
    *(uint8_t*)0x7fff001fefc9 = t492;
    *(uint64_t*)0x7fff001fefc8 = v5590;

    // 0x180012536: push rbp
    *(uint8_t*)0x7fff001fefc7 = t493;
    *(uint8_t*)0x7fff001fefc6 = t494;
    *(uint8_t*)0x7fff001fefc5 = t495;
    *(uint8_t*)0x7fff001fefc4 = t496;
    *(uint8_t*)0x7fff001fefc3 = t497;
    *(uint8_t*)0x7fff001fefc2 = t498;
    *(uint8_t*)0x7fff001fefc1 = t499;
    *(uint64_t*)0x7fff001fefc0 = v5646;

    // 0x180012537: push rbx
    *(uint8_t*)0x7fff001fefbf = t500;
    *(uint8_t*)0x7fff001fefbe = t501;
    *(uint8_t*)0x7fff001fefbd = t502;
    *(uint8_t*)0x7fff001fefbc = t503;
    *(uint8_t*)0x7fff001fefbb = t504;
    *(uint8_t*)0x7fff001fefba = t505;
    *(uint8_t*)0x7fff001fefb9 = t506;
    *(uint64_t*)0x7fff001fefb8 = v5624;

    // 0x180012799: mov qword ptr [rsi + 0x10], rdx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5606;

    // 0x1800127a4: cmp qword ptr [rsi + 0x18], r13
    *(bytes<0>*)<sym> = t507;

    // 0x1800127db: mov word ptr [rsi + rdx*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v5893;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v5807;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5962;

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
    *(uint8_t*)0x7fff001fee7f = t515;
    *(uint8_t*)0x7fff001fee7e = t516;
    *(uint8_t*)0x7fff001fee7d = t517;
    *(uint8_t*)0x7fff001fee7c = t518;
    *(uint8_t*)0x7fff001fee7b = t519;
    *(uint8_t*)0x7fff001fee7a = t520;
    *(uint8_t*)0x7fff001fee79 = t521;
    *(uint64_t*)0x7fff001fee78 = v5778;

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
    *(uint64_t*)0x7fff001fee28 = v5976;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v5887;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6087;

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
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v5793;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v5606;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5608;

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
    *(uint8_t*)0x7fff001feee7 = t536;
    *(uint8_t*)0x7fff001feee6 = t537;
    *(uint8_t*)0x7fff001feee5 = t538;
    *(uint8_t*)0x7fff001feee4 = t539;
    *(uint8_t*)0x7fff001feee3 = t540;
    *(uint8_t*)0x7fff001feee2 = t541;
    *(uint8_t*)0x7fff001feee1 = t542;
    *(uint64_t*)0x7fff001feee0 = v5908;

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
    *(uint8_t*)0x7fff001feeff = t543;
    *(uint8_t*)0x7fff001feefe = t544;
    *(uint8_t*)0x7fff001feefd = t545;
    *(uint8_t*)0x7fff001feefc = t546;
    *(uint8_t*)0x7fff001feefb = t547;
    *(uint8_t*)0x7fff001feefa = t548;
    *(uint8_t*)0x7fff001feef9 = t549;
    *(uint64_t*)0x7fff001feef8 = v5905;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6103;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6251;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v5776;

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
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v6100;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v5899;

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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v5896;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t564;
    *(uint8_t*)0x7fff001fef7e = t565;
    *(uint8_t*)0x7fff001fef7d = t566;
    *(uint8_t*)0x7fff001fef7c = t567;
    *(uint8_t*)0x7fff001fef7b = t568;
    *(uint8_t*)0x7fff001fef7a = t569;
    *(uint8_t*)0x7fff001fef79 = t570;
    *(uint64_t*)0x7fff001fef78 = v5902;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v6264;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t571;
    *(uint8_t*)0x7fff001fefbe = t572;
    *(uint8_t*)0x7fff001fefbd = t573;
    *(uint8_t*)0x7fff001fefbc = t574;
    *(uint8_t*)0x7fff001fefbb = t575;
    *(uint8_t*)0x7fff001fefba = t576;
    *(uint8_t*)0x7fff001fefb9 = t577;
    *(uint64_t*)0x7fff001fefb8 = v5890;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v5650;

    // 0x1803dc46f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6530;

    // 0x181193d02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6563;

    // 0x181193d13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6584;

    // 0x180f08e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v5890;

    // 0x180f08e63: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1915d465bd5fbb7;

    // 0x180f08e69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6675;

    // 0x180f08e7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1915d465bd5fbb8;

    // 0x180f08e82: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6705;

    // 0x180f08eda: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6802;

    // 0x180f08f24: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xb6;
    *(uint8_t*)0x7fff001fedee = 0x55;
    *(uint8_t*)0x7fff001feded = 0xe3;
    *(uint8_t*)0x7fff001fedec = 0xed;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0xb2;
    *(uint8_t*)0x7fff001fede9 = 0x5b;
    *(uint64_t*)0x7fff001fede8 = v6718;

    // 0x180f08f64: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6879;

    // 0x180f08f91: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xdf;
    *(uint8_t*)0x7fff001feced = 0xdd;
    *(uint8_t*)0x7fff001fecec = 0xf9;
    *(uint8_t*)0x7fff001feceb = 0x67;
    *(uint8_t*)0x7fff001fecea = 0x19;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v7026;

    // 0x180f08fd5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xfd;
    *(uint8_t*)0x7fff001fecf6 = 0xb8;
    *(uint8_t*)0x7fff001fecf5 = 0xb4;
    *(uint8_t*)0x7fff001fecf4 = 0x94;
    *(uint8_t*)0x7fff001fecf3 = 0xd8;
    *(uint8_t*)0x7fff001fecf2 = 0x56;
    *(uint8_t*)0x7fff001fecf1 = 0xa3;
    *(uint64_t*)0x7fff001fecf0 = v7104;

    // 0x180f08ffd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x495ab218acb853f2;

    // 0x180f09003: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7158;

    // 0x180f09026: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7218;

    // 0x180f09081: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7139;

    // 0x180f0908e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6645;

    // 0x180f0909c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7389;

    // 0x180f090d4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7475;

    // 0x180f091bb: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xf3;
    *(uint8_t*)0x7fff001fede6 = 0x49;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x50;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x30;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6647;

    // 0x180f091df: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x60de5340;

    // 0x180f091e9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x5b;
    *(uint8_t*)0x7fff001fed7d = 0x85;
    *(uint8_t*)0x7fff001fed7c = 0xe1;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x30;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v7812;

    // 0x180f091f5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t578;
    *(uint8_t*)0x7fff001feda6 = t579;
    *(uint8_t*)0x7fff001feda5 = t580;
    *(uint8_t*)0x7fff001feda4 = t581;
    *(uint8_t*)0x7fff001feda3 = t582;
    *(uint8_t*)0x7fff001feda2 = t583;
    *(uint8_t*)0x7fff001feda1 = t584;
    *(uint64_t*)0x7fff001feda0 = v7825;

    // 0x180f09201: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t585;
    *(uint8_t*)0x7fff001fed1e = t586;
    *(uint8_t*)0x7fff001fed1d = t587;
    *(uint8_t*)0x7fff001fed1c = t588;
    *(uint8_t*)0x7fff001fed1b = t589;
    *(uint8_t*)0x7fff001fed1a = t590;
    *(uint8_t*)0x7fff001fed19 = t591;
    *(uint64_t*)0x7fff001fed18 = v7838;

    // 0x180f0920d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v7851;

    // 0x180f09219: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t592;
    *(uint8_t*)0x7fff001fedc6 = t593;
    *(uint8_t*)0x7fff001fedc5 = t594;
    *(uint8_t*)0x7fff001fedc4 = t595;
    *(uint8_t*)0x7fff001fedc3 = t596;
    *(uint8_t*)0x7fff001fedc2 = t597;
    *(uint8_t*)0x7fff001fedc1 = t598;
    *(uint64_t*)0x7fff001fedc0 = v7864;

    // 0x180f09225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7877;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    *(bytes<0>*)<sym> = t599;

    // 0x180f09234: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t600;
    *(uint8_t*)0x7fff001fedbe = t601;
    *(uint8_t*)0x7fff001fedbd = t602;
    *(uint8_t*)0x7fff001fedbc = t603;
    *(uint8_t*)0x7fff001fedbb = t540;
    *(uint8_t*)0x7fff001fedba = t541;
    *(uint8_t*)0x7fff001fedb9 = t542;
    *(uint64_t*)0x7fff001fedb8 = v7891;

    // 0x180f09240: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t604;
    *(uint8_t*)0x7fff001fedce = t605;
    *(uint8_t*)0x7fff001fedcd = t606;
    *(uint8_t*)0x7fff001fedcc = t607;
    *(uint8_t*)0x7fff001fedcb = t608;
    *(uint8_t*)0x7fff001fedca = t609;
    *(uint8_t*)0x7fff001fedc9 = t610;
    *(uint64_t*)0x7fff001fedc8 = v7904;

    // 0x180f0924c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x94;
    *(uint8_t*)0x7fff001fed0e = 0xd0;
    *(uint8_t*)0x7fff001fed0d = 0x49;
    *(uint8_t*)0x7fff001fed0c = 0xbb;
    *(uint8_t*)0x7fff001fed0b = 0x13;
    *(uint8_t*)0x7fff001fed0a = 0x31;
    *(uint8_t*)0x7fff001fed09 = 0x11;
    *(uint64_t*)0x7fff001fed08 = v7917;

    // 0x180f0925b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t611;
    *(uint8_t*)0x7fff001fed9e = t612;
    *(uint8_t*)0x7fff001fed9d = t613;
    *(uint8_t*)0x7fff001fed9c = t614;
    *(uint8_t*)0x7fff001fed9b = t615;
    *(uint8_t*)0x7fff001fed9a = t616;
    *(uint8_t*)0x7fff001fed99 = t617;
    *(uint64_t*)0x7fff001fed98 = v7930;

    // 0x180f0926a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v7943;

    // 0x180f09279: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t618;
    *(uint8_t*)0x7fff001fed96 = t619;
    *(uint8_t*)0x7fff001fed95 = t620;
    *(uint8_t*)0x7fff001fed94 = t621;
    *(uint8_t*)0x7fff001fed93 = t622;
    *(uint8_t*)0x7fff001fed92 = t623;
    *(uint8_t*)0x7fff001fed91 = t624;
    *(uint64_t*)0x7fff001fed90 = v7956;

    // 0x180f09288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t625;
    *(uint8_t*)0x7fff001fedd6 = t626;
    *(uint8_t*)0x7fff001fedd5 = t627;
    *(uint8_t*)0x7fff001fedd4 = t628;
    *(uint8_t*)0x7fff001fedd3 = t629;
    *(uint8_t*)0x7fff001fedd2 = t630;
    *(uint8_t*)0x7fff001fedd1 = t631;
    *(uint64_t*)0x7fff001fedd0 = v7969;

    // 0x180f092e2: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v6526;

    // 0x180f093c9: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8289;

    // 0x180f093d3: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x5;

    // 0x180f093e2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f093f2: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09421: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180f09427: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f094dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f094e2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8794;

    // 0x180f09527: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f0952d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8891;

    // 0x180f0956e: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001fecdf = t632;
    *(uint8_t*)0x7fff001fecde = t633;
    *(uint8_t*)0x7fff001fecdd = t634;
    *(uint8_t*)0x7fff001fecdc = t635;
    *(uint8_t*)0x7fff001fecdb = t636;
    *(uint8_t*)0x7fff001fecda = t637;
    *(uint8_t*)0x7fff001fecd9 = t638;
    *(uint64_t*)0x7fff001fecd8 = v8950;

    // 0x180f09575: mov dword ptr [rbp - 0x68], r10d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180f09592: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09599: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9019;

    // 0x180f095a6: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x180f095e3: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fecdf = t639;
    *(uint8_t*)0x7fff001fecde = t640;
    *(uint8_t*)0x7fff001fecdd = t641;
    *(uint8_t*)0x7fff001fecdc = t642;
    *(uint8_t*)0x7fff001fecdb = t643;
    *(uint8_t*)0x7fff001fecda = t644;
    *(uint8_t*)0x7fff001fecd9 = t645;
    *(uint64_t*)0x7fff001fecd8 = v9087;

    // 0x180f0962d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0x47;
    *(uint8_t*)0x7fff001fed2d = 0x7b;
    *(uint8_t*)0x7fff001fed2c = 0x9f;
    *(uint8_t*)0x7fff001fed2b = 0xc3;
    *(uint8_t*)0x7fff001fed2a = 0x62;
    *(uint8_t*)0x7fff001fed29 = 0x11;
    *(uint64_t*)0x7fff001fed28 = v9171;

    // 0x180f09670: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe9;
    *(uint8_t*)0x7fff001fedd6 = 0x9;
    *(uint8_t*)0x7fff001fedd5 = 0x72;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0xd;
    *(uint8_t*)0x7fff001fedd2 = 0x6d;
    *(uint8_t*)0x7fff001fedd1 = 0xc2;
    *(uint64_t*)0x7fff001fedd0 = v9251;

    // 0x180f0967a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9271;

    // 0x180f096cc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xd4;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0xd9;
    *(uint8_t*)0x7fff001fed34 = 0xa2;
    *(uint8_t*)0x7fff001fed33 = 0x78;
    *(uint8_t*)0x7fff001fed32 = 0x54;
    *(uint8_t*)0x7fff001fed31 = 0x73;
    *(uint64_t*)0x7fff001fed30 = v9378;

    // 0x180f09713: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9451;

    // 0x180f09721: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xf3;
    *(uint8_t*)0x7fff001fed26 = 0x5;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0x77;
    *(uint8_t*)0x7fff001fed23 = 0x51;
    *(uint8_t*)0x7fff001fed22 = 0x74;
    *(uint8_t*)0x7fff001fed21 = 0xdd;
    *(uint64_t*)0x7fff001fed20 = v9480;

    // 0x180f09768: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0x50;
    *(uint8_t*)0x7fff001fed3d = 0xd3;
    *(uint8_t*)0x7fff001fed3c = 0x49;
    *(uint8_t*)0x7fff001fed3b = 0x90;
    *(uint8_t*)0x7fff001fed3a = 0xa3;
    *(uint8_t*)0x7fff001fed39 = 0xf6;
    *(uint64_t*)0x7fff001fed38 = v9579;

    // 0x180f0977a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9601;

    // 0x180f09838: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x7f;
    *(uint8_t*)0x7fff001fed4e = 0x32;
    *(uint8_t*)0x7fff001fed4d = 0x21;
    *(uint8_t*)0x7fff001fed4c = 0x2c;
    *(uint8_t*)0x7fff001fed4b = 0xc1;
    *(uint8_t*)0x7fff001fed4a = 0x3c;
    *(uint8_t*)0x7fff001fed49 = 0x1a;
    *(uint64_t*)0x7fff001fed48 = v9814;

    // 0x180f09856: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x63;
    *(uint8_t*)0x7fff001fed45 = 0x3f;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0xda;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v9854;

    // 0x180f09864: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9874;

    // 0x180f098ac: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fecdb = 0x60;
    *(uint8_t*)0x7fff001fecda = 0xde;
    *(uint8_t*)0x7fff001fecd9 = 0x53;
    *(uint32_t*)0x7fff001fecd8 = 0x60de5340;

    // 0x180f098cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xab;
    *(uint8_t*)0x7fff001fed56 = 0x57;
    *(uint8_t*)0x7fff001fed55 = 0x57;
    *(uint8_t*)0x7fff001fed54 = 0xcd;
    *(uint8_t*)0x7fff001fed53 = 0x52;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v9989;

    // 0x180f098e4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10013;

    // 0x180f09917: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xf8;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0xb9;
    *(uint8_t*)0x7fff001feddc = 0x7f;
    *(uint8_t*)0x7fff001feddb = 0xcd;
    *(uint8_t*)0x7fff001fedda = 0x35;
    *(uint8_t*)0x7fff001fedd9 = 0xa1;
    *(uint64_t*)0x7fff001fedd8 = v10084;

    // 0x180f09924: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9892;

    // 0x180f09a83: and ebx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x180f09ad4: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t647;
    *(uint8_t*)0x7fff001fedfe = t648;
    *(uint8_t*)0x7fff001fedfd = t649;
    *(uint8_t*)0x7fff001fedfc = t650;
    *(uint8_t*)0x7fff001fedfb = t651;
    *(uint8_t*)0x7fff001fedfa = t652;
    *(uint8_t*)0x7fff001fedf9 = t653;
    *(uint64_t*)0x7fff001fedf8 = v10631;

    // 0x180f09b2b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10713;

    // 0x180f09b82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t654;
    *(uint8_t*)0x7fff001fee0e = t655;
    *(uint8_t*)0x7fff001fee0d = t656;
    *(uint8_t*)0x7fff001fee0c = t657;
    *(uint8_t*)0x7fff001fee0b = t658;
    *(uint8_t*)0x7fff001fee0a = t659;
    *(uint8_t*)0x7fff001fee09 = t660;
    *(uint64_t*)0x7fff001fee08 = v10828;

    // 0x180f09bbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09c19: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11054;

    // 0x180f09c41: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t661;
    *(uint8_t*)0x7fff001fedbe = t662;
    *(uint8_t*)0x7fff001fedbd = t663;
    *(uint8_t*)0x7fff001fedbc = t664;
    *(uint8_t*)0x7fff001fedbb = t665;
    *(uint8_t*)0x7fff001fedba = t666;
    *(uint8_t*)0x7fff001fedb9 = t667;
    *(uint64_t*)0x7fff001fedb8 = v11126;

    // 0x180f09dc0: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t668;
    *(uint8_t*)0x7fff001fedb6 = t669;
    *(uint8_t*)0x7fff001fedb5 = t670;
    *(uint8_t*)0x7fff001fedb4 = t671;
    *(uint8_t*)0x7fff001fedb3 = t672;
    *(uint8_t*)0x7fff001fedb2 = t673;
    *(uint8_t*)0x7fff001fedb1 = t674;
    *(uint64_t*)0x7fff001fedb0 = v11311;

    // 0x180f09e89: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v11825;

    // 0x180f09e8d: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t682;
    *(uint8_t*)0x7fff001fee7e = t683;
    *(uint8_t*)0x7fff001fee7d = t684;
    *(uint8_t*)0x7fff001fee7c = t685;
    *(uint8_t*)0x7fff001fee7b = t686;
    *(uint8_t*)0x7fff001fee7a = t687;
    *(uint8_t*)0x7fff001fee79 = t688;
    *(uint64_t*)0x7fff001fee78 = v10858;

    // 0x180f09e92: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t689;
    *(uint8_t*)0x7fff001feebe = t690;
    *(uint8_t*)0x7fff001feebd = t691;
    *(uint8_t*)0x7fff001feebc = t692;
    *(uint8_t*)0x7fff001feebb = t693;
    *(uint8_t*)0x7fff001feeba = t694;
    *(uint8_t*)0x7fff001feeb9 = t695;
    *(uint64_t*)0x7fff001feeb8 = v11114;

    // 0x180f09e97: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t696;
    *(uint8_t*)0x7fff001feec6 = t697;
    *(uint8_t*)0x7fff001feec5 = t698;
    *(uint8_t*)0x7fff001feec4 = t699;
    *(uint8_t*)0x7fff001feec3 = t700;
    *(uint8_t*)0x7fff001feec2 = t701;
    *(uint8_t*)0x7fff001feec1 = t702;
    *(uint64_t*)0x7fff001feec0 = v11313;

    // 0x180f09e9f: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t703;
    *(uint8_t*)0x7fff001fef0e = t704;
    *(uint8_t*)0x7fff001fef0d = t705;
    *(uint8_t*)0x7fff001fef0c = t706;
    *(uint8_t*)0x7fff001fef0b = t707;
    *(uint8_t*)0x7fff001fef0a = t708;
    *(uint8_t*)0x7fff001fef09 = t709;
    *(uint64_t*)0x7fff001fef08 = v11413;

    // 0x180f09ea7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t710;
    *(uint8_t*)0x7fff001fef36 = t711;
    *(uint8_t*)0x7fff001fef35 = t712;
    *(uint8_t*)0x7fff001fef34 = t713;
    *(uint8_t*)0x7fff001fef33 = t714;
    *(uint8_t*)0x7fff001fef32 = t715;
    *(uint8_t*)0x7fff001fef31 = t716;
    *(uint64_t*)0x7fff001fef30 = v11641;

    // 0x180f09eaf: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t717;
    *(uint8_t*)0x7fff001fef3e = t718;
    *(uint8_t*)0x7fff001fef3d = t719;
    *(uint8_t*)0x7fff001fef3c = t720;
    *(uint8_t*)0x7fff001fef3b = t721;
    *(uint8_t*)0x7fff001fef3a = t722;
    *(uint8_t*)0x7fff001fef39 = t723;
    *(uint64_t*)0x7fff001fef38 = v11735;

    // 0x180f09ee4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t724;
    *(uint8_t*)0x7fff001fef66 = t725;
    *(uint8_t*)0x7fff001fef65 = t726;
    *(uint8_t*)0x7fff001fef64 = t727;
    *(uint8_t*)0x7fff001fef63 = t728;
    *(uint8_t*)0x7fff001fef62 = t729;
    *(uint8_t*)0x7fff001fef61 = t730;
    *(uint64_t*)0x7fff001fef60 = v11967;

    // 0x180f09f0c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v12013;

    // 0x180f09f76: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12122;

    // 0x1803bc938: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc93d;

    // 0x1803bc945: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc94a;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v12379;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v12383;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v12403;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = t759;
    *(uint8_t*)0x7fff001fefde = t760;
    *(uint8_t*)0x7fff001fefdd = t761;
    *(uint8_t*)0x7fff001fefdc = t762;
    *(uint8_t*)0x7fff001fefdb = t763;
    *(uint8_t*)0x7fff001fefda = t764;
    *(uint8_t*)0x7fff001fefd9 = t765;
    *(uint64_t*)0x7fff001fefd8 = v12393;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t766;
    *(uint8_t*)0x7fff001fefd6 = t767;
    *(uint8_t*)0x7fff001fefd5 = t768;
    *(uint8_t*)0x7fff001fefd4 = t769;
    *(uint8_t*)0x7fff001fefd3 = t770;
    *(uint8_t*)0x7fff001fefd2 = t771;
    *(uint8_t*)0x7fff001fefd1 = t772;
    *(uint64_t*)0x7fff001fefd0 = v12399;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t773;
    *(uint8_t*)0x7fff001fefce = t774;
    *(uint8_t*)0x7fff001fefcd = t775;
    *(uint8_t*)0x7fff001fefcc = t776;
    *(uint8_t*)0x7fff001fefcb = t777;
    *(uint8_t*)0x7fff001fefca = t778;
    *(uint8_t*)0x7fff001fefc9 = t779;
    *(uint64_t*)0x7fff001fefc8 = v12357;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t780;
    *(uint8_t*)0x7fff001fefc6 = t781;
    *(uint8_t*)0x7fff001fefc5 = t782;
    *(uint8_t*)0x7fff001fefc4 = t783;
    *(uint8_t*)0x7fff001fefc3 = t784;
    *(uint8_t*)0x7fff001fefc2 = t785;
    *(uint8_t*)0x7fff001fefc1 = t786;
    *(uint64_t*)0x7fff001fefc0 = v12413;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t787;
    *(uint8_t*)0x7fff001fefbe = t788;
    *(uint8_t*)0x7fff001fefbd = t789;
    *(uint8_t*)0x7fff001fefbc = t790;
    *(uint8_t*)0x7fff001fefbb = t791;
    *(uint8_t*)0x7fff001fefba = t792;
    *(uint8_t*)0x7fff001fefb9 = t793;
    *(uint64_t*)0x7fff001fefb8 = v12391;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v12541;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t794;
    *(uint8_t*)0x7fff001fef9e = t795;
    *(uint8_t*)0x7fff001fef9d = t796;
    *(uint8_t*)0x7fff001fef9c = t797;
    *(uint8_t*)0x7fff001fef9b = t798;
    *(uint8_t*)0x7fff001fef9a = t799;
    *(uint8_t*)0x7fff001fef99 = t800;
    *(uint64_t*)0x7fff001fef98 = v12541;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xd019f262c5cd8a6d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t801;
    *(uint8_t*)0xd019f262c5cd8a6d = t801;

    // 0xd019f262c5cd8a6f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t802;
    *(uint8_t*)0xd019f262c5cd8a6d = t802;

    // 0xd019f262c5cd8a71: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t803;
    *(uint8_t*)0xd019f262c5cd8a6d = t803;

    // 0xd019f262c5cd8a73: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t804;
    *(uint8_t*)0xd019f262c5cd8a6d = t804;

    // 0xd019f262c5cd8a75: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t805;
    *(uint8_t*)0xd019f262c5cd8a6d = t805;

    // 0xd019f262c5cd8a77: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t806;
    *(uint8_t*)0xd019f262c5cd8a6d = t806;

    // 0xd019f262c5cd8a79: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t807;
    *(uint8_t*)0xd019f262c5cd8a6d = t807;

    // 0xd019f262c5cd8a7b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t808;
    *(uint8_t*)0xd019f262c5cd8a6d = t808;

    // 0xd019f262c5cd8a7d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t809;
    *(uint8_t*)0xd019f262c5cd8a6d = t809;

    // 0xd019f262c5cd8a7f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t810;
    *(uint8_t*)0xd019f262c5cd8a6d = t810;

    // 0xd019f262c5cd8a81: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t811;
    *(uint8_t*)0xd019f262c5cd8a6d = t811;

    // 0xd019f262c5cd8a83: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t812;
    *(uint8_t*)0xd019f262c5cd8a6d = t812;

    // 0xd019f262c5cd8a85: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t813;
    *(uint8_t*)0xd019f262c5cd8a6d = t813;

    // 0xd019f262c5cd8a87: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t814;
    *(uint8_t*)0xd019f262c5cd8a6d = t814;

    // 0xd019f262c5cd8a89: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t815;
    *(uint8_t*)0xd019f262c5cd8a6d = t815;

    // 0xd019f262c5cd8a8b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t816;
    *(uint8_t*)0xd019f262c5cd8a6d = t816;

    // 0xd019f262c5cd8a8d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t817;
    *(uint8_t*)0xd019f262c5cd8a6d = t817;

    // 0xd019f262c5cd8a8f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t818;
    *(uint8_t*)0xd019f262c5cd8a6d = t818;

    // 0xd019f262c5cd8a91: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t819;
    *(uint8_t*)0xd019f262c5cd8a6d = t819;

    // 0xd019f262c5cd8a93: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t820;
    *(uint8_t*)0xd019f262c5cd8a6d = t820;

    // 0xd019f262c5cd8a95: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t821;
    *(uint8_t*)0xd019f262c5cd8a6d = t821;

    // 0xd019f262c5cd8a97: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t822;
    *(uint8_t*)0xd019f262c5cd8a6d = t822;

    // 0xd019f262c5cd8a99: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t823;
    *(uint8_t*)0xd019f262c5cd8a6d = t823;

    // 0xd019f262c5cd8a9b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t824;
    *(uint8_t*)0xd019f262c5cd8a6d = t824;

    // 0xd019f262c5cd8a9d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t825;
    *(uint8_t*)0xd019f262c5cd8a6d = t825;

    // 0xd019f262c5cd8a9f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t826;
    *(uint8_t*)0xd019f262c5cd8a6d = t826;

    // 0xd019f262c5cd8aa1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t827;
    *(uint8_t*)0xd019f262c5cd8a6d = t827;

    // 0xd019f262c5cd8aa3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t828;
    *(uint8_t*)0xd019f262c5cd8a6d = t828;

    // 0xd019f262c5cd8aa5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t829;
    *(uint8_t*)0xd019f262c5cd8a6d = t829;

    // 0xd019f262c5cd8aa7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t830;
    *(uint8_t*)0xd019f262c5cd8a6d = t830;

    // 0xd019f262c5cd8aa9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t831;
    *(uint8_t*)0xd019f262c5cd8a6d = t831;

    // 0xd019f262c5cd8aab: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t832;
    *(uint8_t*)0xd019f262c5cd8a6d = t832;

    // 0xd019f262c5cd8aad: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t833;
    *(uint8_t*)0xd019f262c5cd8a6d = t833;

    // 0xd019f262c5cd8aaf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t834;
    *(uint8_t*)0xd019f262c5cd8a6d = t834;

    // 0xd019f262c5cd8ab1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t835;
    *(uint8_t*)0xd019f262c5cd8a6d = t835;

    // 0xd019f262c5cd8ab3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t836;
    *(uint8_t*)0xd019f262c5cd8a6d = t836;

    // 0xd019f262c5cd8ab5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t837;
    *(uint8_t*)0xd019f262c5cd8a6d = t837;

    // 0xd019f262c5cd8ab7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t838;
    *(uint8_t*)0xd019f262c5cd8a6d = t838;

    // 0xd019f262c5cd8ab9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t839;
    *(uint8_t*)0xd019f262c5cd8a6d = t839;

    // 0xd019f262c5cd8abb: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t840;
    *(uint8_t*)0xd019f262c5cd8a6d = t840;

    // 0xd019f262c5cd8abd: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t841;
    *(uint8_t*)0xd019f262c5cd8a6d = t841;
```
