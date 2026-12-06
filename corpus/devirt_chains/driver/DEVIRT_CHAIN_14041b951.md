# Devirtualized pseudocode — chain driver_14041b951

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b951` |
| seed | `0x27b9d18bb2f80628` |
| insns_emulated | `4000` |
| expected_insns | `723` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x191e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 697 |
| raw mem_writes | 7380 |
| stmts after lifting | 8077 |
| constant-only writes before fold | 7309 |
| constant-only writes after fold  | 7309 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 6809 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1920
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3203 - v2903)
    t4 = (v3104 - v2903)
    t5 = (v3223 + v2903)
    t6 = (v3213 - v3223)
    t7 = (v3482 ^ v3478)
    t8 = (v3484 * v3478)
    t9 = (v3495 >> 0x3c)
   t10 = (v3504 >> 0x20)
   t11 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t12 = (v3513 ^ v3491)
   t13 = (v3529 ^ v3527)
   t14 = (v3533 * v3527)
   t15 = (v3544 >> 0x3c)
   t16 = (v3553 >> 0x20)
   t17 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t18 = (v3520 * v3478)
   t19 = (v3562 ^ v3540)
   t20 = (v3573 * v3527)
   t21 = (v3588 ^ v3586)
   t22 = (v3590 * v3586)
   t23 = (v3601 >> 0x3c)
   t24 = (v3610 >> 0x20)
   t25 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t26 = (v3619 ^ v3597)
   t27 = (v3626 * v3586)
   t28 = (v3633 ^ v3569)
   t29 = (v3644 ^ v3637)
   t30 = (v3655 ^ v3653)
   t31 = (v3657 * v3653)
   t32 = (v3668 >> 0x3c)
   t33 = (v3677 >> 0x20)
   t34 = (v3679 >> (zext<64>(extract<7:0>(v3670)) & 0x3f))
   t35 = (v3686 ^ v3664)
   t36 = (v3693 * v3653)
   t37 = (v3700 ^ v3569)
   t38 = (v3711 ^ v3704)
   t39 = (v3584 ^ v3569)
   t40 = (v3738 + v3720)
   t41 = (v3713 | v3646)
   t42 = concat(0x0, ((v3760 == 1) ? 0x1 : 0x0))
   t43 = (v3766 ^ v3764)
   t44 = (v3768 * v3764)
   t45 = (v3779 >> 0x3c)
   t46 = (v3788 >> 0x20)
   t47 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t48 = (v3797 ^ v3775)
   t49 = (v3804 * v3764)
   t50 = (v3811 ^ v3569)
   t51 = concat(0x0, ((v3830 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3836)
   t53 = (v3740 * v3844)
   t54 = (v4131 - v4118)
   t55 = (v4154 + v4118)
   t56 = (v4266 - v4258)
   t57 = (v4276 + v4268)
   t58 = (v4288 ^ v4286)
   t59 = (v4290 * v4286)
   t60 = (v4301 >> 0x3c)
   t61 = (v4310 >> 0x20)
   t62 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t63 = (v4319 ^ v4297)
   t64 = (v4338 * v4286)
   t65 = (v4351 ^ v4349)
   t66 = (v4353 * v4349)
   t67 = (v4364 >> 0x3c)
   t68 = (v4373 >> 0x20)
   t69 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t70 = (v4382 ^ v4360)
   t71 = (v4389 * v4349)
   t72 = (v4396 ^ v4345)
   t73 = (v4409 ^ v4407)
   t74 = (v4411 * v4407)
   t75 = (v4422 >> 0x3c)
   t76 = (v4431 >> 0x20)
   t77 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t78 = (v4447 ^ v4400)
   t79 = (v4440 ^ v4418)
   t80 = (v4469 * v4407)
   t81 = (v4476 ^ v4345)
   t82 = (v4489 ^ v4487)
   t83 = (v4491 * v4487)
   t84 = (v4502 >> 0x3c)
   t85 = (v4511 >> 0x20)
   t86 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t87 = (v4527 ^ v4480)
   t88 = (v4520 ^ v4498)
   t89 = (v4549 * v4487)
   t90 = (v4556 ^ v4345)
   t91 = (v4578 ^ v4560)
   t92 = (v4609 - v4330)
   t93 = (v4636 | v4456)
   t94 = (v4638 | v4580)
   t95 = concat(0x0, ((v4650 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4656)
   t97 = (v4679 ^ v4677)
   t98 = (v4681 * v4677)
   t99 = (v4692 >> 0x3c)
  t100 = (v4701 >> 0x20)
  t101 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
  t102 = (v4710 ^ v4688)
  t103 = (v4717 * v4677)
  t104 = (v4724 ^ v4345)
  t105 = (v4746 - v4330)
  t106 = (v4748 - v4632)
  t107 = (v4764 + v4756)
  t108 = (v4766 * v4664)
  t109 = (v4632 + v4961)
  t110 = (v4976 + v4330)
  t111 = (v4986 - v4978)
  t112 = (v5177 - v4330)
  t113 = (v5179 - v4632)
  t114 = (v5187 - v4961)
  t115 = (v5195 - v5009)
  t116 = (v5211 + v5203)
  t117 = (v4978 + v2792)
  t118 = (v5221 + v5009)
  t119 = (v5237 + v5229)
  t120 = (v5272 & v5274)
  t121 = (v5276 + v5276)
  t122 = (v5291 + v5274)
  t123 = (v5293 - v5283)
  t124 = (v5313 & v5311)
  t125 = (v5301 & v5311)
  t126 = (v5329 >> 0x22)
  t127 = (v5274 >> 0x21)
  t128 = zext<?>(v5345)
  t129 = zext<?>(v5361)
  t130 = (v5303 & v5311)
  t131 = zext<?>(v5385)
  t132 = zext<?>(v5394)
  t133 = (v5395 << 0x22)
  t134 = (v5403 | v5370)
  t135 = (v5419 | v5437)
  t136 = (v5446 - v5410)
  t137 = (v5456 * v5439)
  t138 = (v5410 + v5458)
  t139 = (v5470 | v4619)
  t140 = (v5479 - v5462)
  t141 = (v5481 * v5472)
  t142 = (v5493 - v5462)
  t143 = (v5462 + v5489)
  t144 = (v5495 - v5489)
  t145 = (v5489 + v5458)
  t146 = (v5527 - v5519)
  t147 = (v5503 + v5539)
  t148 = (v5529 - v5539)
  t149 = (v4580 | v4449)
  t150 = (v5586 - v5584)
  t151 = (v5573 | v4529)
  t152 = concat(extract<63:8>(v5565), ((v5630 == 0) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v5565), (((v5630 == 0) ? 0x1 : 0x0) & 0x9a))
  t154 = zext<?>(v5673)
  t155 = (v5674 | v5598)
  t156 = (v5683 * v5676)
  t157 = (v5685 + v5584)
  t158 = (v5710 - v5708)
  t159 = (v5712 * v5676)
  t160 = (v5720 + v5708)
  t161 = (v5745 * v5437)
  t162 = (v5747 + v5751)
  t163 = (v5747 - v5755)
  t164 = (v5767 + v5759)
  t165 = (v5759 - v5779)
  t166 = (v5783 + v5751)
  t167 = (v5791 * v5793)
  t168 = (v5783 - v5795)
  t169 = (v5807 + v5799)
  t170 = (v5823 | v5793)
  t171 = (v5849 | v5439)
  t172 = (v5856 * v5834)
  t173 = (v5895 - v5897)
  t174 = (v5439 * v5899)
  t175 = (v5888 - v5897)
  t176 = (v5911 - v5907)
  t177 = (v5927 + v5919)
  t178 = (v5929 * v5472)
  t179 = (v5907 + v5897)
  t180 = (v5899 - v5907)
  t181 = (v5941 + v5937)
  t182 = (v5943 - v5937)
  t183 = (v5967 + v5951)
  t184 = (v5994 + v5992)
  t185 = (v6006 - v5996)
  t186 = (v6016 + v5996)
  t187 = (v6028 - v6020)
  t188 = (v6030 * v5793)
  t189 = (v6038 + v6020)
  t190 = (v6004 - v6042)
  t191 = (v6058 + v6042)
  t192 = (v6117 + v6109)
  t193 = (v6119 * v5793)
  t194 = (v6133 - v6127)
  t195 = (v6149 + v6141)
  t196 = (v6159 + v6127)
  t197 = (v6175 + v6167)
  t198 = (v6208 * v3837)
  t199 = (v5799 - v5819)
  t200 = (v6214 + v6222)
  t201 = (v6210 + v3026)
  t202 = (v6236 + v5755)
  t203 = (v6244 + v5779)
  t204 = (v6252 + v5795)
  t205 = (v6260 + v5819)
  t206 = (v6284 + v6276)
  t207 = (v6286 + v5251)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2805)
  t293 = extract<55:48>(v2805)
  t294 = extract<47:40>(v2805)
  t295 = extract<39:32>(v2805)
  t296 = extract<31:24>(v2805)
  t297 = extract<23:16>(v2805)
  t298 = extract<15:8>(v2805)
  t299 = extract<63:56>(v2974)
  t300 = extract<55:48>(v2974)
  t301 = extract<47:40>(v2974)
  t302 = extract<39:32>(v2974)
  t303 = extract<31:24>(v2974)
  t304 = extract<23:16>(v2974)
  t305 = extract<15:8>(v2974)
  t306 = extract<63:56>(v3000)
  t307 = extract<55:48>(v3000)
  t308 = extract<47:40>(v3000)
  t309 = extract<39:32>(v3000)
  t310 = extract<31:24>(v3000)
  t311 = extract<23:16>(v3000)
  t312 = extract<15:8>(v3000)
  t313 = extract<63:56>(v3013)
  t314 = extract<55:48>(v3013)
  t315 = extract<47:40>(v3013)
  t316 = extract<39:32>(v3013)
  t317 = extract<31:24>(v3013)
  t318 = extract<23:16>(v3013)
  t319 = extract<15:8>(v3013)
  t320 = extract<63:56>(v3039)
  t321 = extract<55:48>(v3039)
  t322 = extract<47:40>(v3039)
  t323 = extract<39:32>(v3039)
  t324 = extract<31:24>(v3039)
  t325 = extract<23:16>(v3039)
  t326 = extract<15:8>(v3039)
  t327 = extract<63:56>(v3065)
  t328 = extract<55:48>(v3065)
  t329 = extract<47:40>(v3065)
  t330 = extract<39:32>(v3065)
  t331 = extract<31:24>(v3065)
  t332 = extract<23:16>(v3065)
  t333 = extract<15:8>(v3065)
  t334 = extract<63:56>(v3078)
  t335 = extract<55:48>(v3078)
  t336 = extract<47:40>(v3078)
  t337 = extract<39:32>(v3078)
  t338 = extract<31:24>(v3078)
  t339 = extract<23:16>(v3078)
  t340 = extract<15:8>(v3078)
  t341 = extract<63:56>(v3091)
  t342 = extract<55:48>(v3091)
  t343 = extract<47:40>(v3091)
  t344 = extract<39:32>(v3091)
  t345 = extract<31:24>(v3091)
  t346 = extract<23:16>(v3091)
  t347 = extract<15:8>(v3091)
  t348 = extract<63:56>(v3106)
  t349 = extract<55:48>(v3106)
  t350 = extract<47:40>(v3106)
  t351 = extract<39:32>(v3106)
  t352 = extract<31:24>(v3106)
  t353 = extract<23:16>(v3106)
  t354 = extract<15:8>(v3106)
  t355 = extract<63:56>(v3720)
  t356 = extract<55:48>(v3720)
  t357 = extract<47:40>(v3720)
  t358 = extract<39:32>(v3720)
  t359 = extract<31:24>(v3720)
  t360 = extract<23:16>(v3720)
  t361 = extract<15:8>(v3720)
  t362 = (v3815 - v3822)
  t363 = (extract<31:0>(v3834) & extract<31:0>(v3762))
  t364 = extract<63:56>(v3837)
  t365 = extract<55:48>(v3837)
  t366 = extract<47:40>(v3837)
  t367 = extract<39:32>(v3837)
  t368 = extract<31:24>(v3836)
  t369 = extract<23:16>(v3836)
  t370 = extract<15:8>(v3836)
  t371 = extract<63:56>(v4449)
  t372 = extract<55:48>(v4449)
  t373 = extract<47:40>(v4449)
  t374 = extract<39:32>(v4449)
  t375 = extract<31:24>(v4449)
  t376 = extract<23:16>(v4449)
  t377 = extract<15:8>(v4449)
  t378 = extract<63:56>(v4529)
  t379 = extract<55:48>(v4529)
  t380 = extract<47:40>(v4529)
  t381 = extract<39:32>(v4529)
  t382 = extract<31:24>(v4529)
  t383 = extract<23:16>(v4529)
  t384 = extract<15:8>(v4529)
  t385 = (extract<31:0>(v4654) & 0x1)
  t386 = extract<63:56>(v4657)
  t387 = extract<55:48>(v4657)
  t388 = extract<47:40>(v4657)
  t389 = extract<39:32>(v4657)
  t390 = extract<31:24>(v4656)
  t391 = extract<23:16>(v4656)
  t392 = extract<15:8>(v4656)
  t393 = extract<63:56>(v4728)
  t394 = extract<55:48>(v4728)
  t395 = extract<47:40>(v4728)
  t396 = extract<39:32>(v4728)
  t397 = extract<31:24>(v4728)
  t398 = extract<23:16>(v4728)
  t399 = extract<15:8>(v4728)
  t400 = extract<63:56>(v5251)
  t401 = extract<55:48>(v5251)
  t402 = extract<47:40>(v5251)
  t403 = extract<39:32>(v5251)
  t404 = extract<31:24>(v5251)
  t405 = extract<23:16>(v5251)
  t406 = extract<15:8>(v5251)
  t407 = (extract<31:0>(v5338) & 0x5773e35)
  t408 = (v5322 - v5315)
  t409 = (extract<31:0>(v5331) + zext<?>(v5355))
  t410 = (v5322 - v5370)
  t411 = (v5361 - (v5345 + zext<?>(v5379)))
  t412 = (v5385 + 0x2bb9f1a)
  t413 = extract<63:56>(v5259)
  t414 = extract<55:48>(v5259)
  t415 = extract<47:40>(v5259)
  t416 = extract<39:32>(v5259)
  t417 = extract<31:24>(v5259)
  t418 = extract<23:16>(v5259)
  t419 = extract<15:8>(v5259)
  t420 = extract<63:56>(v5565)
  t421 = extract<55:48>(v5565)
  t422 = extract<47:40>(v5565)
  t423 = extract<39:32>(v5565)
  t424 = extract<31:24>(v5565)
  t425 = extract<23:16>(v5565)
  t426 = extract<15:8>(v5565)
  t427 = (((v5630 == 0) ? 0x1 : 0x0) & 0x9a)
  t428 = zext<?>(v5672)
  t429 = extract<63:56>(v5689)
  t430 = extract<55:48>(v5689)
  t431 = extract<47:40>(v5689)
  t432 = extract<39:32>(v5689)
  t433 = extract<31:24>(v5689)
  t434 = extract<23:16>(v5689)
  t435 = extract<15:8>(v5689)
  t436 = extract<63:56>(v5724)
  t437 = extract<55:48>(v5724)
  t438 = extract<47:40>(v5724)
  t439 = extract<39:32>(v5724)
  t440 = extract<31:24>(v5724)
  t441 = extract<23:16>(v5724)
  t442 = extract<15:8>(v5724)
  t443 = extract<63:56>(v5867)
  t444 = extract<55:48>(v5867)
  t445 = extract<47:40>(v5867)
  t446 = extract<39:32>(v5867)
  t447 = extract<31:24>(v5867)
  t448 = extract<23:16>(v5867)
  t449 = extract<15:8>(v5867)
  t450 = extract<63:56>(v5971)
  t451 = extract<55:48>(v5971)
  t452 = extract<47:40>(v5971)
  t453 = extract<39:32>(v5971)
  t454 = extract<31:24>(v5971)
  t455 = extract<23:16>(v5971)
  t456 = extract<15:8>(v5971)
  t457 = extract<63:56>(v6074)
  t458 = extract<55:48>(v6074)
  t459 = extract<47:40>(v6074)
  t460 = extract<39:32>(v6074)
  t461 = extract<31:24>(v6074)
  t462 = extract<23:16>(v6074)
  t463 = extract<15:8>(v6074)
  t464 = extract<63:56>(v6189)
  t465 = extract<55:48>(v6189)
  t466 = extract<47:40>(v6189)
  t467 = extract<39:32>(v6189)
  t468 = extract<31:24>(v6189)
  t469 = extract<23:16>(v6189)
  t470 = extract<15:8>(v6189)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419a7e10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14111629b: mov rbp, rsp
    rbp = v2770;

    // 0x1411162a5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411162ad: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411162b9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1411162c1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14111630f: setb bl
    rbx = t1;

    // 0x141116315: or bl, r15b
    rbx = t2;

    // 0x14111631f: mov rdx, r11
    rdx = v2903;

    // 0x141116325: mov rdi, rdx
    rdi = v2907;

    // 0x14111633c: imul r9, r8
    r9 = v2927;

    // 0x141116355: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14111636a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141116376: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141116382: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141116391: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411163a0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411163ac: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1411163bb: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1411163c7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1411163d6: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1411163de: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141116408: mov r9, rdx
    r9 = v2907;

    // 0x14111641b: imul r10, r8
    r10 = v3149;

    // 0x141116442: mov rsi, rax
    rsi = v3078;

    // 0x141116445: sub rsi, r11
    rsi = t3;

    // 0x141116448: sub rdi, r11
    rdi = t4;

    // 0x14111644b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2867;

    // 0x14111644f: imul rsi, r10
    rsi = v3205;

    // 0x141116453: lea rax, [rsi + r11]
    rax = t5;

    // 0x141116457: sub rdi, rsi
    rdi = t6;

    // 0x14111645e: imul rdi, r15
    rdi = v3229;

    // 0x141116495: imul rdi, rax
    rdi = v3292;

    // 0x1411164b9: imul r8, r10
    r8 = v3331;

    // 0x1411164e3: imul r9, r15
    r9 = v3370;

    // 0x141116517: imul rdx, r10
    rdx = v3433;

    // 0x14111651b: mov r15, r10
    r15 = v3221;

    // 0x141116539: mov r9, qword ptr [rbp - 0x10]
    r9 = v3013;

    // 0x14111653d: mov rdi, r9
    rdi = v3480;

    // 0x141116540: xor rdi, rdx
    rdi = t7;

    // 0x141116543: imul rdi, rdx
    rdi = t8;

    // 0x141116547: mov rcx, rdi
    rcx = v3491;

    // 0x14111654a: shr rcx, 0x3c
    rcx = t9;

    // 0x14111654e: mov rsi, rdi
    rsi = v3491;

    // 0x141116551: shr rsi, 0x20
    rsi = t10;

    // 0x141116555: shr rsi, cl
    rsi = t11;

    // 0x141116558: xor rsi, rdi
    rsi = t12;

    // 0x141116565: mov r8, r9
    r8 = v3480;

    // 0x141116568: mov r14, r9
    r14 = v3480;

    // 0x14111656b: xor r8, rdi
    r8 = t13;

    // 0x14111656e: imul r8, rdi
    r8 = t14;

    // 0x141116572: mov rcx, r8
    rcx = v3540;

    // 0x141116575: shr rcx, 0x3c
    rcx = t15;

    // 0x141116579: mov r9, r8
    r9 = v3540;

    // 0x14111657c: shr r9, 0x20
    r9 = t16;

    // 0x141116580: shr r9, cl
    r9 = t17;

    // 0x141116583: imul rsi, rdx
    rsi = t18;

    // 0x141116587: xor r9, r8
    r9 = t19;

    // 0x14111658a: imul r9, rdi
    r9 = t20;

    // 0x14111658e: mov r10, r9
    r10 = v3580;

    // 0x14111659b: mov rdi, r14
    rdi = v3531;

    // 0x14111659e: xor rdi, rdx
    rdi = t21;

    // 0x1411165a1: imul rdi, rdx
    rdi = t22;

    // 0x1411165a5: mov rcx, rdi
    rcx = v3597;

    // 0x1411165a8: shr rcx, 0x3c
    rcx = t23;

    // 0x1411165ac: mov r9, rdi
    r9 = v3597;

    // 0x1411165af: shr r9, 0x20
    r9 = t24;

    // 0x1411165b3: shr r9, cl
    r9 = t25;

    // 0x1411165b6: xor r9, rdi
    r9 = t26;

    // 0x1411165b9: imul r9, rdx
    r9 = t27;

    // 0x1411165bd: xor r9, rsi
    r9 = t28;

    // 0x1411165ca: xor r8, r9
    r8 = t29;

    // 0x1411165d7: mov rdi, r14
    rdi = v3531;

    // 0x1411165da: xor rdi, rdx
    rdi = t30;

    // 0x1411165dd: imul rdi, rdx
    rdi = t31;

    // 0x1411165e1: mov rcx, rdi
    rcx = v3664;

    // 0x1411165e4: shr rcx, 0x3c
    rcx = t32;

    // 0x1411165e8: mov r9, rdi
    r9 = v3664;

    // 0x1411165eb: shr r9, 0x20
    r9 = t33;

    // 0x1411165ef: shr r9, cl
    r9 = t34;

    // 0x1411165f2: xor r9, rdi
    r9 = t35;

    // 0x1411165f5: imul r9, rdx
    r9 = t36;

    // 0x1411165f9: xor r9, rsi
    r9 = t37;

    // 0x141116606: xor rcx, r9
    rcx = t38;

    // 0x141116609: xor r10, rsi
    r10 = t39;

    // 0x14111661d: add rdx, r10
    rdx = t40;

    // 0x141116622: or rcx, r8
    rcx = t41;

    // 0x141116625: sete dil
    rdi = t42;

    // 0x141116633: mov r9, r14
    r9 = v3531;

    // 0x141116636: xor r9, r8
    r9 = t43;

    // 0x141116639: imul r9, r8
    r9 = t44;

    // 0x14111663d: mov rcx, r9
    rcx = v3775;

    // 0x141116640: shr rcx, 0x3c
    rcx = t45;

    // 0x141116644: mov r10, r9
    r10 = v3775;

    // 0x141116647: shr r10, 0x20
    r10 = t46;

    // 0x14111664b: shr r10, cl
    r10 = t47;

    // 0x14111664e: xor r10, r9
    r10 = t48;

    // 0x141116651: imul r10, r8
    r10 = t49;

    // 0x141116655: xor r10, rsi
    r10 = t50;

    // 0x14111666a: sete cl
    rcx = t51;

    // 0x14111666d: and ecx, edi
    rcx = t52;

    // 0x14111666f: mov rbx, rcx
    rbx = v3837;

    // 0x141116680: mov r11, qword ptr [rbp - 0x50]
    r11 = v2987;

    // 0x141116684: mov r8, r11
    r8 = v3859;

    // 0x14111668e: mov rcx, r8
    rcx = v3870;

    // 0x141116695: mov rsi, r8
    rsi = v3870;

    // 0x1411166ac: mov r10, r11
    r10 = v3859;

    // 0x1411166b6: mov rcx, r10
    rcx = v3917;

    // 0x1411166bd: mov r8, r10
    r8 = v3917;

    // 0x1411166c4: shr r8, cl
    r8 = v3932;

    // 0x1411166df: mov r9, r11
    r9 = v3859;

    // 0x1411166e9: mov rcx, r9
    rcx = v3979;

    // 0x1411166f0: mov r10, r9
    r10 = v3979;

    // 0x14111672b: mov r9, r11
    r9 = v3859;

    // 0x141116735: mov rcx, r9
    rcx = v4062;

    // 0x14111673c: mov r10, r9
    r10 = v4062;

    // 0x14111675d: imul rdx, rbx
    rdx = t53;

    // 0x141116770: sub rdi, rdx
    rdi = t54;

    // 0x14111677b: imul rdi, r9
    rdi = v4133;

    // 0x14111678c: mov r9, rcx
    r9 = v4169;

    // 0x14111679d: mov r8, r11
    r8 = v3859;

    // 0x1411167a7: mov rcx, r8
    rcx = v4200;

    // 0x1411167ae: mov r10, r8
    r10 = v4200;

    // 0x1411167c9: add rdi, rdx
    rdi = t55;

    // 0x1411167cc: mov rax, r10
    rax = v4240;

    // 0x1411167cf: sub rax, rdi
    rax = t56;

    // 0x1411167dc: add r11, rax
    r11 = t57;

    // 0x1411167e9: mov rsi, r14
    rsi = v3531;

    // 0x1411167ec: xor rsi, rdx
    rsi = t58;

    // 0x1411167ef: imul rsi, rdx
    rsi = t59;

    // 0x1411167f3: mov rcx, rsi
    rcx = v4297;

    // 0x1411167f6: shr rcx, 0x3c
    rcx = t60;

    // 0x1411167fa: mov rax, rsi
    rax = v4297;

    // 0x1411167fd: shr rax, 0x20
    rax = t61;

    // 0x141116801: shr rax, cl
    rax = t62;

    // 0x141116808: add r11, rdi
    r11 = v4258;

    // 0x14111680b: xor rax, rsi
    rax = t63;

    // 0x14111680e: imul rax, rdx
    rax = t64;

    // 0x14111681c: mov rdi, r14
    rdi = v3531;

    // 0x14111681f: xor rdi, rdx
    rdi = t65;

    // 0x141116822: imul rdi, rdx
    rdi = t66;

    // 0x141116826: mov rcx, rdi
    rcx = v4360;

    // 0x141116829: shr rcx, 0x3c
    rcx = t67;

    // 0x14111682d: mov rsi, rdi
    rsi = v4360;

    // 0x141116830: shr rsi, 0x20
    rsi = t68;

    // 0x141116834: shr rsi, cl
    rsi = t69;

    // 0x141116837: xor rsi, rdi
    rsi = t70;

    // 0x14111683a: imul rsi, rdx
    rsi = t71;

    // 0x14111683e: xor rsi, rax
    rsi = t72;

    // 0x14111684b: mov r8, r14
    r8 = v3531;

    // 0x14111684e: xor r8, rdi
    r8 = t73;

    // 0x141116851: imul r8, rdi
    r8 = t74;

    // 0x141116855: mov rcx, r8
    rcx = v4418;

    // 0x141116858: shr rcx, 0x3c
    rcx = t75;

    // 0x14111685c: mov rdx, r8
    rdx = v4418;

    // 0x14111685f: shr rdx, 0x20
    rdx = t76;

    // 0x141116863: shr rdx, cl
    rdx = t77;

    // 0x141116870: xor rcx, rsi
    rcx = t78;

    // 0x141116873: mov r9, rcx
    r9 = v4449;

    // 0x14111687a: xor rdx, r8
    rdx = t79;

    // 0x14111687d: imul rdx, rdi
    rdx = t80;

    // 0x141116881: xor rdx, rax
    rdx = t81;

    // 0x14111688e: mov rdi, r14
    rdi = v3531;

    // 0x141116891: xor rdi, rsi
    rdi = t82;

    // 0x141116894: imul rdi, rsi
    rdi = t83;

    // 0x141116898: mov rcx, rdi
    rcx = v4498;

    // 0x14111689b: shr rcx, 0x3c
    rcx = t84;

    // 0x14111689f: mov r8, rdi
    r8 = v4498;

    // 0x1411168a2: shr r8, 0x20
    r8 = t85;

    // 0x1411168a6: shr r8, cl
    r8 = t86;

    // 0x1411168b3: xor rcx, rdx
    rcx = t87;

    // 0x1411168b6: mov rbx, rcx
    rbx = v4529;

    // 0x1411168c0: xor r8, rdi
    r8 = t88;

    // 0x1411168c3: imul r8, rsi
    r8 = t89;

    // 0x1411168c7: xor r8, rax
    r8 = t90;

    // 0x1411168db: xor r12, r8
    r12 = t91;

    // 0x1411168de: mov rdx, r15
    rdx = v3455;

    // 0x1411168f4: sub r10, r11
    r10 = t92;

    // 0x1411168fe: imul r10, rcx
    r10 = v4611;

    // 0x141116902: mov rcx, rbx
    rcx = v4536;

    // 0x141116905: or rcx, r9
    rcx = t93;

    // 0x141116908: or rcx, r12
    rcx = t94;

    // 0x141116910: sete cl
    rcx = t95;

    // 0x141116913: and ecx, edx
    rcx = t96;

    // 0x141116915: mov rbx, rcx
    rbx = v4657;

    // 0x141116926: mov rsi, r14
    rsi = v3531;

    // 0x141116929: xor rsi, rdx
    rsi = t97;

    // 0x14111692c: imul rsi, rdx
    rsi = t98;

    // 0x141116930: mov rcx, rsi
    rcx = v4688;

    // 0x141116933: shr rcx, 0x3c
    rcx = t99;

    // 0x141116937: mov rdi, rsi
    rdi = v4688;

    // 0x14111693a: shr rdi, 0x20
    rdi = t100;

    // 0x14111693e: shr rdi, cl
    rdi = t101;

    // 0x141116941: xor rdi, rsi
    rdi = t102;

    // 0x141116944: imul rdi, rdx
    rdi = t103;

    // 0x141116948: xor rdi, rax
    rdi = t104;

    // 0x141116952: mov rax, rdi
    rax = v4728;

    // 0x141116955: sub rax, r11
    rax = t105;

    // 0x141116958: sub rax, r10
    rax = t106;

    // 0x141116965: add r9, rax
    r9 = t107;

    // 0x141116972: mov r8, qword ptr [rbp - 0x58]
    r8 = v3052;

    // 0x141116976: mov rax, r8
    rax = v4776;

    // 0x141116979: xor rax, rsi
    rax = v4774;

    // 0x141116980: mov rcx, rax
    rcx = v4787;

    // 0x141116987: mov rdx, rax
    rdx = v4787;

    // 0x141116994: mov r14, r8
    r14 = v4776;

    // 0x1411169a1: xor r14, r15
    r14 = v4825;

    // 0x1411169a8: mov rcx, r14
    rcx = v4834;

    // 0x1411169af: mov rax, r14
    rax = v4834;

    // 0x1411169c7: mov rsi, r8
    rsi = v4776;

    // 0x1411169d4: xor rsi, r14
    rsi = v4887;

    // 0x1411169db: mov rcx, rsi
    rcx = v4896;

    // 0x1411169e2: mov r15, rsi
    r15 = v4896;

    // 0x141116a10: imul r9, rbx
    r9 = t108;

    // 0x141116a17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2848;

    // 0x141116a1e: lea r14, [r10 + r9]
    r14 = t109;

    // 0x141116a22: add r14, r11
    r14 = t110;

    // 0x141116a2f: sub rdx, r14
    rdx = t111;

    // 0x141116a3a: imul rdx, rbx
    rdx = v4988;

    // 0x141116a48: mov r13, r8
    r13 = v4776;

    // 0x141116a55: xor r13, rdi
    r13 = v5031;

    // 0x141116a5c: mov rcx, r13
    rcx = v5040;

    // 0x141116a63: mov r15, r13
    r15 = v5040;

    // 0x141116a9c: xor r8, r13
    r8 = v5110;

    // 0x141116aa3: mov rcx, r8
    rcx = v5119;

    // 0x141116aaa: mov rsi, r8
    rsi = v5119;

    // 0x141116ac2: mov rax, rsi
    rax = v5159;

    // 0x141116ac5: sub rax, r11
    rax = t112;

    // 0x141116ac8: sub rax, r10
    rax = t113;

    // 0x141116acb: sub rax, r9
    rax = t114;

    // 0x141116ace: sub rax, rdx
    rax = t115;

    // 0x141116adb: add rcx, rax
    rcx = t116;

    // 0x141116ade: add r14, qword ptr [rbp - 0x70]
    r14 = t117;

    // 0x141116ae2: add r14, rdx
    r14 = t118;

    // 0x141116aef: add rax, r14
    rax = t119;

    // 0x141116af6: add rax, rcx
    rax = v5239;

    // 0x141116af9: mov r13, rax
    r13 = v5251;

    // 0x141116b0a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3013;

    // 0x141116b0e: and rax, rdi
    rax = t120;

    // 0x141116b11: add rax, rax
    rax = t121;

    // 0x141116b1e: add rcx, rdi
    rcx = t122;

    // 0x141116b21: mov rdx, rcx
    rdx = v5293;

    // 0x141116b24: sub rcx, rax
    rcx = t123;

    // 0x141116b31: mov r9, rdi
    r9 = v5274;

    // 0x141116b34: and r9, r8
    r9 = t124;

    // 0x141116b37: and rdx, r8
    rdx = t125;

    // 0x141116b3a: mov rax, rdi
    rax = v5274;

    // 0x141116b3d: shr rax, 0x22
    rax = t126;

    // 0x141116b41: shr rdi, 0x21
    rdi = t127;

    // 0x141116b45: and edi, 0x5773e35
    rdi = t128;

    // 0x141116b4e: adc eax, 0
    rax = t129;

    // 0x141116b51: and rcx, r8
    rcx = t130;

    // 0x141116b57: sbb eax, edi
    rax = t131;

    // 0x141116b59: add eax, 0x2bb9f1a
    rax = t132;

    // 0x141116b5e: shl rax, 0x22
    rax = t133;

    // 0x141116b62: or rax, rcx
    rax = t134;

    // 0x141116b65: mov r10, qword ptr [rbp - 0x20]
    r10 = v4141;

    // 0x141116b69: or r10, qword ptr [rbp - 0x60]
    r10 = v5417;

    // 0x141116b71: mov r15, qword ptr [rbp - 0x48]
    r15 = v3837;

    // 0x141116b75: or r10, r15
    r10 = t135;

    // 0x141116b78: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x141116b7f: sub rdi, rax
    rdi = t136;

    // 0x141116b82: mov rcx, rdi
    rcx = v5448;

    // 0x141116b85: imul rcx, r10
    rcx = t137;

    // 0x141116b89: add rax, rcx
    rax = t138;

    // 0x141116b8c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4657;

    // 0x141116b90: or r14, qword ptr [rbp - 0x40]
    r14 = t139;

    // 0x141116b94: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3065;

    // 0x141116b9b: sub r9, rax
    r9 = t140;

    // 0x141116b9e: imul r9, r14
    r9 = t141;

    // 0x141116ba2: mov r8, qword ptr [rbp - 0x68]
    r8 = v3078;

    // 0x141116ba6: sub r8, rax
    r8 = t142;

    // 0x141116ba9: add rax, r9
    rax = t143;

    // 0x141116bac: sub r8, r9
    r8 = t144;

    // 0x141116baf: add r9, rcx
    r9 = t145;

    // 0x141116bb2: mov rcx, rdi
    rcx = v5448;

    // 0x141116bb5: sub rcx, r9
    rcx = t146;

    // 0x141116bb8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4996;

    // 0x141116bbc: imul r8, rdi
    r8 = v5511;

    // 0x141116bc0: add rax, r8
    rax = t147;

    // 0x141116bc3: sub rcx, r8
    rcx = t148;

    // 0x141116bc6: mov rsi, rbx
    rsi = v5103;

    // 0x141116bcd: add rcx, rax
    rcx = v5543;

    // 0x141116bd0: or r12, qword ptr [rbp - 0x80]
    r12 = t149;

    // 0x141116bd4: mov rax, qword ptr [rbp - 0x38]
    rax = v2820;

    // 0x141116bda: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3000;

    // 0x141116be1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2974;

    // 0x141116be8: sub r9, r8
    r9 = t150;

    // 0x141116beb: mov rdx, rbx
    rdx = v5103;

    // 0x141116bee: or rdx, rdi
    rdx = v5537;

    // 0x141116bfc: or r12, qword ptr [rbp - 0x88]
    r12 = t151;

    // 0x141116c03: mov r11, qword ptr [rbp - 0x90]
    r11 = v2673;

    // 0x141116c11: setne cl
    rcx = t152;

    // 0x141116c14: or cl, dil
    rcx = t152;

    // 0x141116c17: and cl, al
    rcx = t153;

    // 0x141116c19: movzx eax, cl
    rax = t154;

    // 0x141116c1c: or rax, rdx
    rax = t155;

    // 0x141116c1f: mov rcx, r9
    rcx = v5588;

    // 0x141116c22: imul rcx, rax
    rcx = t156;

    // 0x141116c26: add rcx, r8
    rcx = t157;

    // 0x141116c2d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2987;

    // 0x141116c31: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3039;

    // 0x141116c38: sub rdi, rcx
    rdi = t158;

    // 0x141116c3b: imul rdi, rax
    rdi = t159;

    // 0x141116c3f: add rdi, rcx
    rdi = t160;

    // 0x141116c49: mov rcx, r11
    rcx = v5632;

    // 0x141116c56: imul r9, r15
    r9 = t161;

    // 0x141116c64: lea r13, [r9 + rdx]
    r13 = t162;

    // 0x141116c68: imul r13, qword ptr [rbp - 0x20]
    r13 = v5753;

    // 0x141116c6d: sub r9, r13
    r9 = t163;

    // 0x141116c7a: add r11, r9
    r11 = t164;

    // 0x141116c7d: mov rax, qword ptr [rbp - 0x40]
    rax = v4619;

    // 0x141116c81: imul r11, rax
    r11 = v5769;

    // 0x141116c85: sub r9, r11
    r9 = t165;

    // 0x141116c88: lea r8, [r9 + rdx]
    r8 = t166;

    // 0x141116c8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4657;

    // 0x141116c90: imul r8, rbx
    r8 = t167;

    // 0x141116c94: sub r9, r8
    r9 = t168;

    // 0x141116ca1: add rdi, r9
    rdi = t169;

    // 0x141116ca4: mov r15, qword ptr [rbp - 0x30]
    r15 = v4996;

    // 0x141116ca8: imul rdi, r15
    rdi = v5809;

    // 0x141116cac: or r15, rax
    r15 = v5817;

    // 0x141116cb3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3091;

    // 0x141116cba: sub rax, r12
    rax = v5832;

    // 0x141116cbd: or r15, rbx
    r15 = t170;

    // 0x141116cc0: or r15, rsi
    r15 = v5842;

    // 0x141116cc3: or r15, r10
    r15 = t171;

    // 0x141116cc6: imul r15, rax
    r15 = t172;

    // 0x141116cca: add r15, r12
    r15 = v5863;

    // 0x141116ce2: mov rax, qword ptr [rbp - 0xe8]
    rax = v3106;

    // 0x141116ce9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3078;

    // 0x141116ced: sub rax, rdx
    rax = t173;

    // 0x141116cf0: imul r10, rax
    r10 = t174;

    // 0x141116cf4: sub r15, rdx
    r15 = t175;

    // 0x141116cf7: sub r15, r10
    r15 = t176;

    // 0x141116d04: add r12, r15
    r12 = t177;

    // 0x141116d07: imul r12, r14
    r12 = t178;

    // 0x141116d0b: lea r14, [r10 + rdx]
    r14 = t179;

    // 0x141116d0f: sub rax, r10
    rax = t180;

    // 0x141116d12: add r14, r12
    r14 = t181;

    // 0x141116d15: sub rax, r12
    rax = t182;

    // 0x141116d18: imul rax, qword ptr [rbp - 0x10]
    rax = v5959;

    // 0x141116d1d: add rax, r14
    rax = t183;

    // 0x141116d20: mov r12, rcx
    r12 = v5743;

    // 0x141116d2a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2792;

    // 0x141116d2e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3720;

    // 0x141116d35: add rax, r15
    rax = t184;

    // 0x141116d42: mov r10, rdx
    r10 = v6004;

    // 0x141116d45: sub r10, rax
    r10 = t185;

    // 0x141116d48: imul r10, qword ptr [rbp - 0x20]
    r10 = v6008;

    // 0x141116d4d: add r10, rax
    r10 = t186;

    // 0x141116d5a: sub r14, r10
    r14 = t187;

    // 0x141116d5d: imul r14, rbx
    r14 = t188;

    // 0x141116d61: add r14, r10
    r14 = t189;

    // 0x141116d64: sub rdx, r14
    rdx = t190;

    // 0x141116d71: add r10, r14
    r10 = t191;

    // 0x141116d74: mov rcx, rsi
    rcx = v5559;

    // 0x141116d7b: add r10, rdx
    r10 = v6060;

    // 0x141116d9c: mov rax, qword ptr [rbp - 0x98]
    rax = v4728;

    // 0x141116da3: sub rax, rdx
    rax = v6107;

    // 0x141116db0: add r10, rax
    r10 = t192;

    // 0x141116db3: imul r10, rbx
    r10 = t193;

    // 0x141116db7: mov rax, qword ptr [rbp - 0x78]
    rax = v5159;

    // 0x141116dbb: sub rax, rdx
    rax = v6131;

    // 0x141116dbe: sub rax, r10
    rax = t194;

    // 0x141116dcb: add rbx, rax
    rbx = t195;

    // 0x141116dce: add rdx, r15
    rdx = v5992;

    // 0x141116dd1: add rdx, r10
    rdx = t196;

    // 0x141116dde: add rsi, rdx
    rsi = t197;

    // 0x141116de5: add rsi, rbx
    rsi = v6177;

    // 0x141116dfa: imul rdx, qword ptr [rbp - 0x48]
    rdx = t198;

    // 0x141116dff: sub r9, rdi
    r9 = t199;

    // 0x141116e0c: add r9, rax
    r9 = t200;

    // 0x141116e13: add rdx, qword ptr [rbp - 0xd8]
    rdx = t201;

    // 0x141116e1a: add rdx, r13
    rdx = t202;

    // 0x141116e1d: add rdx, r11
    rdx = t203;

    // 0x141116e20: add rdx, r8
    rdx = t204;

    // 0x141116e23: add rdx, rdi
    rdx = t205;

    // 0x141116e26: add rdx, r9
    rdx = v6268;

    // 0x141116e33: add rax, rdx
    rax = t206;

    // 0x141116e36: add rax, qword ptr [rbp - 0x28]
    rax = t207;

    // 0x141116e41: pop rbp
    rbp = v2057;

    // 0x140451b1a: mov rsp, r12
    rsp = v5979;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5565;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5689;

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
    r9 = v5724;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5867;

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
    rdx = v5971;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140451b2a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x14041b968: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419a7e21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419a7e32: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111629a: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411162a9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe3;
    *(uint8_t*)0x7fff001fedc6 = 0xca;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x50;
    *(uint8_t*)0x7fff001fedc3 = 0x1e;
    *(uint8_t*)0x7fff001fedc2 = 0xfb;
    *(uint8_t*)0x7fff001fedc1 = 0x9b;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1411162b2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t292;
    *(uint8_t*)0x7fff001fed6e = t293;
    *(uint8_t*)0x7fff001fed6d = t294;
    *(uint8_t*)0x7fff001fed6c = t295;
    *(uint8_t*)0x7fff001fed6b = t296;
    *(uint8_t*)0x7fff001fed6a = t297;
    *(uint8_t*)0x7fff001fed69 = t298;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1411162e3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x78869e5de46ba58;

    // 0x1411162f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4edbfc958a23bb50;

    // 0x1411162fe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x14111630c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4edbfc958a23bb4f;

    // 0x141116312: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14111635a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t299;
    *(uint8_t*)0x7fff001fed76 = t300;
    *(uint8_t*)0x7fff001fed75 = t301;
    *(uint8_t*)0x7fff001fed74 = t302;
    *(uint8_t*)0x7fff001fed73 = t303;
    *(uint8_t*)0x7fff001fed72 = t304;
    *(uint8_t*)0x7fff001fed71 = t305;
    *(uint64_t*)0x7fff001fed70 = v2974;

    // 0x141116366: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x14111636f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v3000;

    // 0x14111637e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x14111638a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3026;

    // 0x141116399: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3039;

    // 0x1411163a8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x1411163b4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t327;
    *(uint8_t*)0x7fff001fed8e = t328;
    *(uint8_t*)0x7fff001fed8d = t329;
    *(uint8_t*)0x7fff001fed8c = t330;
    *(uint8_t*)0x7fff001fed8b = t331;
    *(uint8_t*)0x7fff001fed8a = t332;
    *(uint8_t*)0x7fff001fed89 = t333;
    *(uint64_t*)0x7fff001fed88 = v3065;

    // 0x1411163c3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t334;
    *(uint8_t*)0x7fff001fedce = t335;
    *(uint8_t*)0x7fff001fedcd = t336;
    *(uint8_t*)0x7fff001fedcc = t337;
    *(uint8_t*)0x7fff001fedcb = t338;
    *(uint8_t*)0x7fff001fedca = t339;
    *(uint8_t*)0x7fff001fedc9 = t340;
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1411163cf: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x1411163e6: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v3106;

    // 0x14111643e: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001fed43 = 0xde;
    *(uint8_t*)0x7fff001fed42 = 0xa3;
    *(uint8_t*)0x7fff001fed41 = 0xa7;
    *(uint8_t*)0x7fff001fed40 = 0xd7;
    *(uint32_t*)0x7fff001fed40 = 0xdea3a7d7;

    // 0x14111645a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x14111647f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x66b994a1f618b8fe;

    // 0x14111652b: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3457;

    // 0x14111660c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t355;
    *(uint8_t*)0x7fff001fed86 = t356;
    *(uint8_t*)0x7fff001fed85 = t357;
    *(uint8_t*)0x7fff001fed84 = t358;
    *(uint8_t*)0x7fff001fed83 = t359;
    *(uint8_t*)0x7fff001fed82 = t360;
    *(uint8_t*)0x7fff001fed81 = t361;
    *(uint64_t*)0x7fff001fed80 = v3720;

    // 0x141116662: cmp r10, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x14111666d: and ecx, edi
    *(bytes<0>*)<sym> = t363;

    // 0x141116672: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v3837;

    // 0x141116777: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4141;

    // 0x14111678f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4169;

    // 0x1411167c2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x68;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0x65;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v4240;

    // 0x141116876: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v4449;

    // 0x1411168b9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t378;
    *(uint8_t*)0x7fff001fedae = t379;
    *(uint8_t*)0x7fff001fedad = t380;
    *(uint8_t*)0x7fff001fedac = t381;
    *(uint8_t*)0x7fff001fedab = t382;
    *(uint8_t*)0x7fff001fedaa = t383;
    *(uint8_t*)0x7fff001feda9 = t384;
    *(uint64_t*)0x7fff001feda8 = v4529;

    // 0x1411168ca: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1411168e6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xd5;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0x8d;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x1c;
    *(uint8_t*)0x7fff001fedfa = 0x61;
    *(uint8_t*)0x7fff001fedf9 = 0xe6;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x1411168fa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4619;

    // 0x141116913: and ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x141116918: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v4657;

    // 0x14111694b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v4728;

    // 0x141116a36: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4996;

    // 0x141116a81: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x28f74bb53c92af97;

    // 0x141116abe: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x65;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0x23;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0xe9;
    *(uint8_t*)0x7fff001fedba = 0xd7;
    *(uint8_t*)0x7fff001fedb9 = 0x26;
    *(uint64_t*)0x7fff001fedb8 = v5159;

    // 0x141116afc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v5251;

    // 0x141116b45: and edi, 0x5773e35
    *(bytes<0>*)<sym> = t407;

    // 0x141116b4b: cmp rdx, r9
    *(bytes<0>*)<sym> = t408;

    // 0x141116b4e: adc eax, 0
    *(bytes<0>*)<sym> = t409;

    // 0x141116b54: cmp rdx, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x141116b57: sbb eax, edi
    *(bytes<0>*)<sym> = t411;

    // 0x141116b59: add eax, 0x2bb9f1a
    *(bytes<0>*)<sym> = t412;

    // 0x141116b6d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5419;

    // 0x141116bf1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5598;

    // 0x141116c0a: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t413;
    *(uint8_t*)0x7fff001fee46 = t414;
    *(uint8_t*)0x7fff001fee45 = t415;
    *(uint8_t*)0x7fff001fee44 = t416;
    *(uint8_t*)0x7fff001fee43 = t417;
    *(uint8_t*)0x7fff001fee42 = t418;
    *(uint8_t*)0x7fff001fee41 = t419;
    *(uint64_t*)0x7fff001fee40 = v5259;

    // 0x141116c0d: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
    *(uint64_t*)0x7fff001fee48 = v5565;

    // 0x141116c19: movzx eax, cl
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x141116c29: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v5689;

    // 0x141116c42: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v5724;

    // 0x141116ccd: mov qword ptr [rcx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v5867;

    // 0x141116d23: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v5971;

    // 0x141116d7e: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v6074;

    // 0x141116de8: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v6189;

    // 0x140451b1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140451b22;

    // 0x140451b2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140451b2e;

    // 0x191e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
