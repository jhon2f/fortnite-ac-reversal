# Devirtualized pseudocode — chain driver_140470c5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140470c5d` |
| seed | `0xa3d5f1b958bc94d7` |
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
| constant-only writes before fold | 7314 |
| constant-only writes after fold  | 7314 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 6809 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x80
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1920
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3203 - v2903)
    t3 = (v3104 - v2903)
    t4 = (v3223 + v2903)
    t5 = (v3213 - v3223)
    t6 = (v3482 ^ v3478)
    t7 = (v3484 * v3478)
    t8 = (v3495 >> 0x3c)
    t9 = (v3504 >> 0x20)
   t10 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t11 = (v3513 ^ v3491)
   t12 = (v3529 ^ v3527)
   t13 = (v3533 * v3527)
   t14 = (v3544 >> 0x3c)
   t15 = (v3553 >> 0x20)
   t16 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t17 = (v3520 * v3478)
   t18 = (v3562 ^ v3540)
   t19 = (v3573 * v3527)
   t20 = (v3588 ^ v3586)
   t21 = (v3590 * v3586)
   t22 = (v3601 >> 0x3c)
   t23 = (v3610 >> 0x20)
   t24 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t25 = (v3619 ^ v3597)
   t26 = (v3626 * v3586)
   t27 = (v3633 ^ v3569)
   t28 = (v3644 ^ v3637)
   t29 = (v3655 ^ v3653)
   t30 = (v3657 * v3653)
   t31 = (v3668 >> 0x3c)
   t32 = (v3677 >> 0x20)
   t33 = (v3679 >> (zext<64>(extract<7:0>(v3670)) & 0x3f))
   t34 = (v3686 ^ v3664)
   t35 = (v3693 * v3653)
   t36 = (v3700 ^ v3569)
   t37 = (v3711 ^ v3704)
   t38 = (v3584 ^ v3569)
   t39 = (v3738 + v3720)
   t40 = (v3713 | v3646)
   t41 = concat(0x0, ((v3760 == 1) ? 0x1 : 0x0))
   t42 = (v3766 ^ v3764)
   t43 = (v3768 * v3764)
   t44 = (v3779 >> 0x3c)
   t45 = (v3788 >> 0x20)
   t46 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t47 = (v3797 ^ v3775)
   t48 = (v3804 * v3764)
   t49 = (v3811 ^ v3569)
   t50 = concat(0x0, ((v3830 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3836)
   t52 = (v3740 * v3844)
   t53 = (v4131 - v4118)
   t54 = (v4154 + v4118)
   t55 = (v4266 - v4258)
   t56 = (v4276 + v4268)
   t57 = (v4288 ^ v4286)
   t58 = (v4290 * v4286)
   t59 = (v4301 >> 0x3c)
   t60 = (v4310 >> 0x20)
   t61 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t62 = (v4319 ^ v4297)
   t63 = (v4338 * v4286)
   t64 = (v4351 ^ v4349)
   t65 = (v4353 * v4349)
   t66 = (v4364 >> 0x3c)
   t67 = (v4373 >> 0x20)
   t68 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t69 = (v4382 ^ v4360)
   t70 = (v4389 * v4349)
   t71 = (v4396 ^ v4345)
   t72 = (v4409 ^ v4407)
   t73 = (v4411 * v4407)
   t74 = (v4422 >> 0x3c)
   t75 = (v4431 >> 0x20)
   t76 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t77 = (v4447 ^ v4400)
   t78 = (v4440 ^ v4418)
   t79 = (v4469 * v4407)
   t80 = (v4476 ^ v4345)
   t81 = (v4489 ^ v4487)
   t82 = (v4491 * v4487)
   t83 = (v4502 >> 0x3c)
   t84 = (v4511 >> 0x20)
   t85 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t86 = (v4527 ^ v4480)
   t87 = (v4520 ^ v4498)
   t88 = (v4549 * v4487)
   t89 = (v4556 ^ v4345)
   t90 = (v4578 ^ v4560)
   t91 = (v4609 - v4330)
   t92 = (v4636 | v4456)
   t93 = (v4638 | v4580)
   t94 = concat(0x0, ((v4650 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4656)
   t96 = (v4679 ^ v4677)
   t97 = (v4681 * v4677)
   t98 = (v4692 >> 0x3c)
   t99 = (v4701 >> 0x20)
  t100 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
  t101 = (v4710 ^ v4688)
  t102 = (v4717 * v4677)
  t103 = (v4724 ^ v4345)
  t104 = (v4746 - v4330)
  t105 = (v4748 - v4632)
  t106 = (v4764 + v4756)
  t107 = (v4766 * v4664)
  t108 = (v4632 + v4961)
  t109 = (v4976 + v4330)
  t110 = (v4986 - v4978)
  t111 = (v5177 - v4330)
  t112 = (v5179 - v4632)
  t113 = (v5187 - v4961)
  t114 = (v5211 + v5203)
  t115 = (v4978 + v2792)
  t116 = (v5237 + v5229)
  t117 = (v5272 & v5274)
  t118 = (v5276 + v5276)
  t119 = (v5291 + v5274)
  t120 = (v5293 - v5283)
  t121 = (v5313 & v5311)
  t122 = (v5301 & v5311)
  t123 = (v5329 >> 0x22)
  t124 = (v5274 >> 0x21)
  t125 = zext<?>(v5345)
  t126 = zext<?>(v5361)
  t127 = (v5303 & v5311)
  t128 = zext<?>(v5385)
  t129 = zext<?>(v5394)
  t130 = (v5395 << 0x22)
  t131 = (v5403 | v5370)
  t132 = (v5419 | v5437)
  t133 = (v5446 - v5410)
  t134 = (v5456 * v5439)
  t135 = (v5410 + v5458)
  t136 = (v5470 | v4619)
  t137 = (v5479 - v5462)
  t138 = (v5481 * v5472)
  t139 = (v5493 - v5462)
  t140 = (v5462 + v5489)
  t141 = (v5495 - v5489)
  t142 = (v5489 + v5458)
  t143 = (v5527 - v5519)
  t144 = (v4580 | v4449)
  t145 = (v5586 - v5584)
  t146 = (v5573 | v4529)
  t147 = concat(extract<63:8>(v5565), ((v5630 == 0) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5565), (((v5630 == 0) ? 0x1 : 0x0) & 0xca))
  t149 = zext<?>(v5673)
  t150 = (v5683 * v5676)
  t151 = (v5685 + v5584)
  t152 = (v5710 - v5708)
  t153 = (v5712 * v5676)
  t154 = (v5720 + v5708)
  t155 = (v5745 * v5437)
  t156 = (v5747 + v5751)
  t157 = (v5747 - v5755)
  t158 = (v5767 + v5759)
  t159 = (v5759 - v5779)
  t160 = (v5783 + v5751)
  t161 = (v5791 * v5793)
  t162 = (v5783 - v5795)
  t163 = (v5807 + v5799)
  t164 = (v5823 | v5793)
  t165 = (v5849 | v5439)
  t166 = (v5856 * v5834)
  t167 = (v5895 - v5897)
  t168 = (v5439 * v5899)
  t169 = (v5888 - v5897)
  t170 = (v5911 - v5907)
  t171 = (v5927 + v5919)
  t172 = (v5929 * v5472)
  t173 = (v5907 + v5897)
  t174 = (v5899 - v5907)
  t175 = (v5941 + v5937)
  t176 = (v5943 - v5937)
  t177 = (v5994 + v5992)
  t178 = (v6006 - v5996)
  t179 = (v6016 + v5996)
  t180 = (v6028 - v6020)
  t181 = (v6030 * v5793)
  t182 = (v6038 + v6020)
  t183 = (v6004 - v6042)
  t184 = (v6058 + v6042)
  t185 = (v6117 + v6109)
  t186 = (v6119 * v5793)
  t187 = (v6133 - v6127)
  t188 = (v6149 + v6141)
  t189 = (v6159 + v6127)
  t190 = (v6175 + v6167)
  t191 = (v6208 * v3837)
  t192 = (v6214 + v6222)
  t193 = (v6210 + v3026)
  t194 = (v6236 + v5755)
  t195 = (v6244 + v5779)
  t196 = (v6252 + v5795)
  t197 = (v6284 + v6276)
  t198 = (v6286 + v5251)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v2805)
  t284 = extract<55:48>(v2805)
  t285 = extract<47:40>(v2805)
  t286 = extract<39:32>(v2805)
  t287 = extract<31:24>(v2805)
  t288 = extract<23:16>(v2805)
  t289 = extract<15:8>(v2805)
  t290 = extract<63:56>(v2974)
  t291 = extract<55:48>(v2974)
  t292 = extract<47:40>(v2974)
  t293 = extract<39:32>(v2974)
  t294 = extract<31:24>(v2974)
  t295 = extract<23:16>(v2974)
  t296 = extract<15:8>(v2974)
  t297 = extract<63:56>(v3000)
  t298 = extract<55:48>(v3000)
  t299 = extract<47:40>(v3000)
  t300 = extract<39:32>(v3000)
  t301 = extract<31:24>(v3000)
  t302 = extract<23:16>(v3000)
  t303 = extract<15:8>(v3000)
  t304 = extract<63:56>(v3013)
  t305 = extract<55:48>(v3013)
  t306 = extract<47:40>(v3013)
  t307 = extract<39:32>(v3013)
  t308 = extract<31:24>(v3013)
  t309 = extract<23:16>(v3013)
  t310 = extract<15:8>(v3013)
  t311 = extract<63:56>(v3039)
  t312 = extract<55:48>(v3039)
  t313 = extract<47:40>(v3039)
  t314 = extract<39:32>(v3039)
  t315 = extract<31:24>(v3039)
  t316 = extract<23:16>(v3039)
  t317 = extract<15:8>(v3039)
  t318 = extract<63:56>(v3065)
  t319 = extract<55:48>(v3065)
  t320 = extract<47:40>(v3065)
  t321 = extract<39:32>(v3065)
  t322 = extract<31:24>(v3065)
  t323 = extract<23:16>(v3065)
  t324 = extract<15:8>(v3065)
  t325 = extract<63:56>(v3078)
  t326 = extract<55:48>(v3078)
  t327 = extract<47:40>(v3078)
  t328 = extract<39:32>(v3078)
  t329 = extract<31:24>(v3078)
  t330 = extract<23:16>(v3078)
  t331 = extract<15:8>(v3078)
  t332 = extract<63:56>(v3091)
  t333 = extract<55:48>(v3091)
  t334 = extract<47:40>(v3091)
  t335 = extract<39:32>(v3091)
  t336 = extract<31:24>(v3091)
  t337 = extract<23:16>(v3091)
  t338 = extract<15:8>(v3091)
  t339 = extract<63:56>(v3106)
  t340 = extract<55:48>(v3106)
  t341 = extract<47:40>(v3106)
  t342 = extract<39:32>(v3106)
  t343 = extract<31:24>(v3106)
  t344 = extract<23:16>(v3106)
  t345 = extract<15:8>(v3106)
  t346 = extract<63:56>(v3720)
  t347 = extract<55:48>(v3720)
  t348 = extract<47:40>(v3720)
  t349 = extract<39:32>(v3720)
  t350 = extract<31:24>(v3720)
  t351 = extract<23:16>(v3720)
  t352 = extract<15:8>(v3720)
  t353 = (v3815 - v3822)
  t354 = (extract<31:0>(v3834) & extract<31:0>(v3762))
  t355 = extract<63:56>(v3837)
  t356 = extract<55:48>(v3837)
  t357 = extract<47:40>(v3837)
  t358 = extract<39:32>(v3837)
  t359 = extract<31:24>(v3836)
  t360 = extract<23:16>(v3836)
  t361 = extract<15:8>(v3836)
  t362 = extract<63:56>(v4449)
  t363 = extract<55:48>(v4449)
  t364 = extract<47:40>(v4449)
  t365 = extract<39:32>(v4449)
  t366 = extract<31:24>(v4449)
  t367 = extract<23:16>(v4449)
  t368 = extract<15:8>(v4449)
  t369 = extract<63:56>(v4529)
  t370 = extract<55:48>(v4529)
  t371 = extract<47:40>(v4529)
  t372 = extract<39:32>(v4529)
  t373 = extract<31:24>(v4529)
  t374 = extract<23:16>(v4529)
  t375 = extract<15:8>(v4529)
  t376 = (extract<31:0>(v4654) & 0x1)
  t377 = extract<63:56>(v4657)
  t378 = extract<55:48>(v4657)
  t379 = extract<47:40>(v4657)
  t380 = extract<39:32>(v4657)
  t381 = extract<31:24>(v4656)
  t382 = extract<23:16>(v4656)
  t383 = extract<15:8>(v4656)
  t384 = extract<63:56>(v4728)
  t385 = extract<55:48>(v4728)
  t386 = extract<47:40>(v4728)
  t387 = extract<39:32>(v4728)
  t388 = extract<31:24>(v4728)
  t389 = extract<23:16>(v4728)
  t390 = extract<15:8>(v4728)
  t391 = extract<63:56>(v5251)
  t392 = extract<55:48>(v5251)
  t393 = extract<47:40>(v5251)
  t394 = extract<39:32>(v5251)
  t395 = extract<31:24>(v5251)
  t396 = extract<23:16>(v5251)
  t397 = extract<15:8>(v5251)
  t398 = (extract<31:0>(v5338) & 0x5773e35)
  t399 = (v5322 - v5315)
  t400 = (extract<31:0>(v5331) + zext<?>(v5355))
  t401 = (v5322 - v5370)
  t402 = (v5361 - (v5345 + zext<?>(v5379)))
  t403 = (v5385 + 0x2bb9f1a)
  t404 = extract<63:56>(v5259)
  t405 = extract<55:48>(v5259)
  t406 = extract<47:40>(v5259)
  t407 = extract<39:32>(v5259)
  t408 = extract<31:24>(v5259)
  t409 = extract<23:16>(v5259)
  t410 = extract<15:8>(v5259)
  t411 = extract<63:56>(v5565)
  t412 = extract<55:48>(v5565)
  t413 = extract<47:40>(v5565)
  t414 = extract<39:32>(v5565)
  t415 = extract<31:24>(v5565)
  t416 = extract<23:16>(v5565)
  t417 = extract<15:8>(v5565)
  t418 = (((v5630 == 0) ? 0x1 : 0x0) & 0xca)
  t419 = zext<?>(v5672)
  t420 = extract<63:56>(v5689)
  t421 = extract<55:48>(v5689)
  t422 = extract<47:40>(v5689)
  t423 = extract<39:32>(v5689)
  t424 = extract<31:24>(v5689)
  t425 = extract<23:16>(v5689)
  t426 = extract<15:8>(v5689)
  t427 = extract<63:56>(v5724)
  t428 = extract<55:48>(v5724)
  t429 = extract<47:40>(v5724)
  t430 = extract<39:32>(v5724)
  t431 = extract<31:24>(v5724)
  t432 = extract<23:16>(v5724)
  t433 = extract<15:8>(v5724)
  t434 = extract<63:56>(v5867)
  t435 = extract<55:48>(v5867)
  t436 = extract<47:40>(v5867)
  t437 = extract<39:32>(v5867)
  t438 = extract<31:24>(v5867)
  t439 = extract<23:16>(v5867)
  t440 = extract<15:8>(v5867)
  t441 = extract<63:56>(v5971)
  t442 = extract<55:48>(v5971)
  t443 = extract<47:40>(v5971)
  t444 = extract<39:32>(v5971)
  t445 = extract<31:24>(v5971)
  t446 = extract<23:16>(v5971)
  t447 = extract<15:8>(v5971)
  t448 = extract<63:56>(v6074)
  t449 = extract<55:48>(v6074)
  t450 = extract<47:40>(v6074)
  t451 = extract<39:32>(v6074)
  t452 = extract<31:24>(v6074)
  t453 = extract<23:16>(v6074)
  t454 = extract<15:8>(v6074)
  t455 = extract<63:56>(v6189)
  t456 = extract<55:48>(v6189)
  t457 = extract<47:40>(v6189)
  t458 = extract<39:32>(v6189)
  t459 = extract<31:24>(v6189)
  t460 = extract<23:16>(v6189)
  t461 = extract<15:8>(v6189)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140176aef: mov rax, qword ptr [r12]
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
    rbx = t1;

    // 0x14111631f: mov rdx, r11
    rdx = v2903;

    // 0x141116325: mov rdi, rdx
    rdi = v2907;

    // 0x141116343: add rsi, r9
    rsi = v2941;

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

    // 0x141116422: add rsi, r10
    rsi = v3161;

    // 0x141116442: mov rsi, rax
    rsi = v3078;

    // 0x141116445: sub rsi, r11
    rsi = t2;

    // 0x141116448: sub rdi, r11
    rdi = t3;

    // 0x14111644b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2867;

    // 0x14111644f: imul rsi, r10
    rsi = v3205;

    // 0x141116453: lea rax, [rsi + r11]
    rax = t4;

    // 0x141116457: sub rdi, rsi
    rdi = t5;

    // 0x141116495: imul rdi, rax
    rdi = v3292;

    // 0x1411164b9: imul r8, r10
    r8 = v3331;

    // 0x1411164e7: add rdi, r9
    rdi = v3386;

    // 0x141116517: imul rdx, r10
    rdx = v3433;

    // 0x14111651b: mov r15, r10
    r15 = v3221;

    // 0x141116539: mov r9, qword ptr [rbp - 0x10]
    r9 = v3013;

    // 0x14111653d: mov rdi, r9
    rdi = v3480;

    // 0x141116540: xor rdi, rdx
    rdi = t6;

    // 0x141116543: imul rdi, rdx
    rdi = t7;

    // 0x141116547: mov rcx, rdi
    rcx = v3491;

    // 0x14111654a: shr rcx, 0x3c
    rcx = t8;

    // 0x14111654e: mov rsi, rdi
    rsi = v3491;

    // 0x141116551: shr rsi, 0x20
    rsi = t9;

    // 0x141116555: shr rsi, cl
    rsi = t10;

    // 0x141116558: xor rsi, rdi
    rsi = t11;

    // 0x141116565: mov r8, r9
    r8 = v3480;

    // 0x141116568: mov r14, r9
    r14 = v3480;

    // 0x14111656b: xor r8, rdi
    r8 = t12;

    // 0x14111656e: imul r8, rdi
    r8 = t13;

    // 0x141116572: mov rcx, r8
    rcx = v3540;

    // 0x141116575: shr rcx, 0x3c
    rcx = t14;

    // 0x141116579: mov r9, r8
    r9 = v3540;

    // 0x14111657c: shr r9, 0x20
    r9 = t15;

    // 0x141116580: shr r9, cl
    r9 = t16;

    // 0x141116583: imul rsi, rdx
    rsi = t17;

    // 0x141116587: xor r9, r8
    r9 = t18;

    // 0x14111658a: imul r9, rdi
    r9 = t19;

    // 0x14111658e: mov r10, r9
    r10 = v3580;

    // 0x14111659b: mov rdi, r14
    rdi = v3531;

    // 0x14111659e: xor rdi, rdx
    rdi = t20;

    // 0x1411165a1: imul rdi, rdx
    rdi = t21;

    // 0x1411165a5: mov rcx, rdi
    rcx = v3597;

    // 0x1411165a8: shr rcx, 0x3c
    rcx = t22;

    // 0x1411165ac: mov r9, rdi
    r9 = v3597;

    // 0x1411165af: shr r9, 0x20
    r9 = t23;

    // 0x1411165b3: shr r9, cl
    r9 = t24;

    // 0x1411165b6: xor r9, rdi
    r9 = t25;

    // 0x1411165b9: imul r9, rdx
    r9 = t26;

    // 0x1411165bd: xor r9, rsi
    r9 = t27;

    // 0x1411165ca: xor r8, r9
    r8 = t28;

    // 0x1411165d7: mov rdi, r14
    rdi = v3531;

    // 0x1411165da: xor rdi, rdx
    rdi = t29;

    // 0x1411165dd: imul rdi, rdx
    rdi = t30;

    // 0x1411165e1: mov rcx, rdi
    rcx = v3664;

    // 0x1411165e4: shr rcx, 0x3c
    rcx = t31;

    // 0x1411165e8: mov r9, rdi
    r9 = v3664;

    // 0x1411165eb: shr r9, 0x20
    r9 = t32;

    // 0x1411165ef: shr r9, cl
    r9 = t33;

    // 0x1411165f2: xor r9, rdi
    r9 = t34;

    // 0x1411165f5: imul r9, rdx
    r9 = t35;

    // 0x1411165f9: xor r9, rsi
    r9 = t36;

    // 0x141116606: xor rcx, r9
    rcx = t37;

    // 0x141116609: xor r10, rsi
    r10 = t38;

    // 0x14111661d: add rdx, r10
    rdx = t39;

    // 0x141116622: or rcx, r8
    rcx = t40;

    // 0x141116625: sete dil
    rdi = t41;

    // 0x141116633: mov r9, r14
    r9 = v3531;

    // 0x141116636: xor r9, r8
    r9 = t42;

    // 0x141116639: imul r9, r8
    r9 = t43;

    // 0x14111663d: mov rcx, r9
    rcx = v3775;

    // 0x141116640: shr rcx, 0x3c
    rcx = t44;

    // 0x141116644: mov r10, r9
    r10 = v3775;

    // 0x141116647: shr r10, 0x20
    r10 = t45;

    // 0x14111664b: shr r10, cl
    r10 = t46;

    // 0x14111664e: xor r10, r9
    r10 = t47;

    // 0x141116651: imul r10, r8
    r10 = t48;

    // 0x141116655: xor r10, rsi
    r10 = t49;

    // 0x14111666a: sete cl
    rcx = t50;

    // 0x14111666d: and ecx, edi
    rcx = t51;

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
    rdx = t52;

    // 0x141116770: sub rdi, rdx
    rdi = t53;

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
    rdi = t54;

    // 0x1411167cc: mov rax, r10
    rax = v4240;

    // 0x1411167cf: sub rax, rdi
    rax = t55;

    // 0x1411167dc: add r11, rax
    r11 = t56;

    // 0x1411167e9: mov rsi, r14
    rsi = v3531;

    // 0x1411167ec: xor rsi, rdx
    rsi = t57;

    // 0x1411167ef: imul rsi, rdx
    rsi = t58;

    // 0x1411167f3: mov rcx, rsi
    rcx = v4297;

    // 0x1411167f6: shr rcx, 0x3c
    rcx = t59;

    // 0x1411167fa: mov rax, rsi
    rax = v4297;

    // 0x1411167fd: shr rax, 0x20
    rax = t60;

    // 0x141116801: shr rax, cl
    rax = t61;

    // 0x141116808: add r11, rdi
    r11 = v4258;

    // 0x14111680b: xor rax, rsi
    rax = t62;

    // 0x14111680e: imul rax, rdx
    rax = t63;

    // 0x14111681c: mov rdi, r14
    rdi = v3531;

    // 0x14111681f: xor rdi, rdx
    rdi = t64;

    // 0x141116822: imul rdi, rdx
    rdi = t65;

    // 0x141116826: mov rcx, rdi
    rcx = v4360;

    // 0x141116829: shr rcx, 0x3c
    rcx = t66;

    // 0x14111682d: mov rsi, rdi
    rsi = v4360;

    // 0x141116830: shr rsi, 0x20
    rsi = t67;

    // 0x141116834: shr rsi, cl
    rsi = t68;

    // 0x141116837: xor rsi, rdi
    rsi = t69;

    // 0x14111683a: imul rsi, rdx
    rsi = t70;

    // 0x14111683e: xor rsi, rax
    rsi = t71;

    // 0x14111684b: mov r8, r14
    r8 = v3531;

    // 0x14111684e: xor r8, rdi
    r8 = t72;

    // 0x141116851: imul r8, rdi
    r8 = t73;

    // 0x141116855: mov rcx, r8
    rcx = v4418;

    // 0x141116858: shr rcx, 0x3c
    rcx = t74;

    // 0x14111685c: mov rdx, r8
    rdx = v4418;

    // 0x14111685f: shr rdx, 0x20
    rdx = t75;

    // 0x141116863: shr rdx, cl
    rdx = t76;

    // 0x141116870: xor rcx, rsi
    rcx = t77;

    // 0x141116873: mov r9, rcx
    r9 = v4449;

    // 0x14111687a: xor rdx, r8
    rdx = t78;

    // 0x14111687d: imul rdx, rdi
    rdx = t79;

    // 0x141116881: xor rdx, rax
    rdx = t80;

    // 0x14111688e: mov rdi, r14
    rdi = v3531;

    // 0x141116891: xor rdi, rsi
    rdi = t81;

    // 0x141116894: imul rdi, rsi
    rdi = t82;

    // 0x141116898: mov rcx, rdi
    rcx = v4498;

    // 0x14111689b: shr rcx, 0x3c
    rcx = t83;

    // 0x14111689f: mov r8, rdi
    r8 = v4498;

    // 0x1411168a2: shr r8, 0x20
    r8 = t84;

    // 0x1411168a6: shr r8, cl
    r8 = t85;

    // 0x1411168b3: xor rcx, rdx
    rcx = t86;

    // 0x1411168b6: mov rbx, rcx
    rbx = v4529;

    // 0x1411168c0: xor r8, rdi
    r8 = t87;

    // 0x1411168c3: imul r8, rsi
    r8 = t88;

    // 0x1411168c7: xor r8, rax
    r8 = t89;

    // 0x1411168db: xor r12, r8
    r12 = t90;

    // 0x1411168de: mov rdx, r15
    rdx = v3455;

    // 0x1411168f4: sub r10, r11
    r10 = t91;

    // 0x1411168fe: imul r10, rcx
    r10 = v4611;

    // 0x141116902: mov rcx, rbx
    rcx = v4536;

    // 0x141116905: or rcx, r9
    rcx = t92;

    // 0x141116908: or rcx, r12
    rcx = t93;

    // 0x141116910: sete cl
    rcx = t94;

    // 0x141116913: and ecx, edx
    rcx = t95;

    // 0x141116915: mov rbx, rcx
    rbx = v4657;

    // 0x141116926: mov rsi, r14
    rsi = v3531;

    // 0x141116929: xor rsi, rdx
    rsi = t96;

    // 0x14111692c: imul rsi, rdx
    rsi = t97;

    // 0x141116930: mov rcx, rsi
    rcx = v4688;

    // 0x141116933: shr rcx, 0x3c
    rcx = t98;

    // 0x141116937: mov rdi, rsi
    rdi = v4688;

    // 0x14111693a: shr rdi, 0x20
    rdi = t99;

    // 0x14111693e: shr rdi, cl
    rdi = t100;

    // 0x141116941: xor rdi, rsi
    rdi = t101;

    // 0x141116944: imul rdi, rdx
    rdi = t102;

    // 0x141116948: xor rdi, rax
    rdi = t103;

    // 0x141116952: mov rax, rdi
    rax = v4728;

    // 0x141116955: sub rax, r11
    rax = t104;

    // 0x141116958: sub rax, r10
    rax = t105;

    // 0x141116965: add r9, rax
    r9 = t106;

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
    r9 = t107;

    // 0x141116a17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2848;

    // 0x141116a1e: lea r14, [r10 + r9]
    r14 = t108;

    // 0x141116a22: add r14, r11
    r14 = t109;

    // 0x141116a2f: sub rdx, r14
    rdx = t110;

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
    rax = t111;

    // 0x141116ac8: sub rax, r10
    rax = t112;

    // 0x141116acb: sub rax, r9
    rax = t113;

    // 0x141116ace: sub rax, rdx
    rax = v5195;

    // 0x141116adb: add rcx, rax
    rcx = t114;

    // 0x141116ade: add r14, qword ptr [rbp - 0x70]
    r14 = t115;

    // 0x141116ae2: add r14, rdx
    r14 = v5221;

    // 0x141116aef: add rax, r14
    rax = t116;

    // 0x141116af6: add rax, rcx
    rax = v5239;

    // 0x141116af9: mov r13, rax
    r13 = v5251;

    // 0x141116b0a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3013;

    // 0x141116b0e: and rax, rdi
    rax = t117;

    // 0x141116b11: add rax, rax
    rax = t118;

    // 0x141116b1e: add rcx, rdi
    rcx = t119;

    // 0x141116b21: mov rdx, rcx
    rdx = v5293;

    // 0x141116b24: sub rcx, rax
    rcx = t120;

    // 0x141116b31: mov r9, rdi
    r9 = v5274;

    // 0x141116b34: and r9, r8
    r9 = t121;

    // 0x141116b37: and rdx, r8
    rdx = t122;

    // 0x141116b3a: mov rax, rdi
    rax = v5274;

    // 0x141116b3d: shr rax, 0x22
    rax = t123;

    // 0x141116b41: shr rdi, 0x21
    rdi = t124;

    // 0x141116b45: and edi, 0x5773e35
    rdi = t125;

    // 0x141116b4e: adc eax, 0
    rax = t126;

    // 0x141116b51: and rcx, r8
    rcx = t127;

    // 0x141116b57: sbb eax, edi
    rax = t128;

    // 0x141116b59: add eax, 0x2bb9f1a
    rax = t129;

    // 0x141116b5e: shl rax, 0x22
    rax = t130;

    // 0x141116b62: or rax, rcx
    rax = t131;

    // 0x141116b65: mov r10, qword ptr [rbp - 0x20]
    r10 = v4141;

    // 0x141116b69: or r10, qword ptr [rbp - 0x60]
    r10 = v5417;

    // 0x141116b71: mov r15, qword ptr [rbp - 0x48]
    r15 = v3837;

    // 0x141116b75: or r10, r15
    r10 = t132;

    // 0x141116b78: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x141116b7f: sub rdi, rax
    rdi = t133;

    // 0x141116b82: mov rcx, rdi
    rcx = v5448;

    // 0x141116b85: imul rcx, r10
    rcx = t134;

    // 0x141116b89: add rax, rcx
    rax = t135;

    // 0x141116b8c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4657;

    // 0x141116b90: or r14, qword ptr [rbp - 0x40]
    r14 = t136;

    // 0x141116b94: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3065;

    // 0x141116b9b: sub r9, rax
    r9 = t137;

    // 0x141116b9e: imul r9, r14
    r9 = t138;

    // 0x141116ba2: mov r8, qword ptr [rbp - 0x68]
    r8 = v3078;

    // 0x141116ba6: sub r8, rax
    r8 = t139;

    // 0x141116ba9: add rax, r9
    rax = t140;

    // 0x141116bac: sub r8, r9
    r8 = t141;

    // 0x141116baf: add r9, rcx
    r9 = t142;

    // 0x141116bb2: mov rcx, rdi
    rcx = v5448;

    // 0x141116bb5: sub rcx, r9
    rcx = t143;

    // 0x141116bb8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4996;

    // 0x141116bc0: add rax, r8
    rax = v5503;

    // 0x141116bc3: sub rcx, r8
    rcx = v5529;

    // 0x141116bc6: mov rsi, rbx
    rsi = v5103;

    // 0x141116bcd: add rcx, rax
    rcx = v5543;

    // 0x141116bd0: or r12, qword ptr [rbp - 0x80]
    r12 = t144;

    // 0x141116bd4: mov rax, qword ptr [rbp - 0x38]
    rax = v2820;

    // 0x141116bda: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3000;

    // 0x141116be1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2974;

    // 0x141116be8: sub r9, r8
    r9 = t145;

    // 0x141116beb: mov rdx, rbx
    rdx = v5103;

    // 0x141116bee: or rdx, rdi
    rdx = v5537;

    // 0x141116bfc: or r12, qword ptr [rbp - 0x88]
    r12 = t146;

    // 0x141116c03: mov r11, qword ptr [rbp - 0x90]
    r11 = v2673;

    // 0x141116c11: setne cl
    rcx = t147;

    // 0x141116c14: or cl, dil
    rcx = t147;

    // 0x141116c17: and cl, al
    rcx = t148;

    // 0x141116c19: movzx eax, cl
    rax = t149;

    // 0x141116c1c: or rax, rdx
    rax = v5674;

    // 0x141116c1f: mov rcx, r9
    rcx = v5588;

    // 0x141116c22: imul rcx, rax
    rcx = t150;

    // 0x141116c26: add rcx, r8
    rcx = t151;

    // 0x141116c2d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2987;

    // 0x141116c31: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3039;

    // 0x141116c38: sub rdi, rcx
    rdi = t152;

    // 0x141116c3b: imul rdi, rax
    rdi = t153;

    // 0x141116c3f: add rdi, rcx
    rdi = t154;

    // 0x141116c49: mov rcx, r11
    rcx = v5632;

    // 0x141116c56: imul r9, r15
    r9 = t155;

    // 0x141116c64: lea r13, [r9 + rdx]
    r13 = t156;

    // 0x141116c68: imul r13, qword ptr [rbp - 0x20]
    r13 = v5753;

    // 0x141116c6d: sub r9, r13
    r9 = t157;

    // 0x141116c7a: add r11, r9
    r11 = t158;

    // 0x141116c7d: mov rax, qword ptr [rbp - 0x40]
    rax = v4619;

    // 0x141116c81: imul r11, rax
    r11 = v5769;

    // 0x141116c85: sub r9, r11
    r9 = t159;

    // 0x141116c88: lea r8, [r9 + rdx]
    r8 = t160;

    // 0x141116c8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4657;

    // 0x141116c90: imul r8, rbx
    r8 = t161;

    // 0x141116c94: sub r9, r8
    r9 = t162;

    // 0x141116ca1: add rdi, r9
    rdi = t163;

    // 0x141116ca4: mov r15, qword ptr [rbp - 0x30]
    r15 = v4996;

    // 0x141116cac: or r15, rax
    r15 = v5777;

    // 0x141116cb3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3091;

    // 0x141116cba: sub rax, r12
    rax = v5832;

    // 0x141116cbd: or r15, rbx
    r15 = t164;

    // 0x141116cc0: or r15, rsi
    r15 = v5842;

    // 0x141116cc3: or r15, r10
    r15 = t165;

    // 0x141116cc6: imul r15, rax
    r15 = t166;

    // 0x141116cca: add r15, r12
    r15 = v5863;

    // 0x141116ce2: mov rax, qword ptr [rbp - 0xe8]
    rax = v3106;

    // 0x141116ce9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3078;

    // 0x141116ced: sub rax, rdx
    rax = t167;

    // 0x141116cf0: imul r10, rax
    r10 = t168;

    // 0x141116cf4: sub r15, rdx
    r15 = t169;

    // 0x141116cf7: sub r15, r10
    r15 = t170;

    // 0x141116d04: add r12, r15
    r12 = t171;

    // 0x141116d07: imul r12, r14
    r12 = t172;

    // 0x141116d0b: lea r14, [r10 + rdx]
    r14 = t173;

    // 0x141116d0f: sub rax, r10
    rax = t174;

    // 0x141116d12: add r14, r12
    r14 = t175;

    // 0x141116d15: sub rax, r12
    rax = t176;

    // 0x141116d1d: add rax, r14
    rax = v5951;

    // 0x141116d20: mov r12, rcx
    r12 = v5743;

    // 0x141116d2a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2792;

    // 0x141116d2e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3720;

    // 0x141116d35: add rax, r15
    rax = t177;

    // 0x141116d42: mov r10, rdx
    r10 = v6004;

    // 0x141116d45: sub r10, rax
    r10 = t178;

    // 0x141116d48: imul r10, qword ptr [rbp - 0x20]
    r10 = v6008;

    // 0x141116d4d: add r10, rax
    r10 = t179;

    // 0x141116d5a: sub r14, r10
    r14 = t180;

    // 0x141116d5d: imul r14, rbx
    r14 = t181;

    // 0x141116d61: add r14, r10
    r14 = t182;

    // 0x141116d64: sub rdx, r14
    rdx = t183;

    // 0x141116d71: add r10, r14
    r10 = t184;

    // 0x141116d74: mov rcx, rsi
    rcx = v5559;

    // 0x141116d7b: add r10, rdx
    r10 = v6060;

    // 0x141116d9c: mov rax, qword ptr [rbp - 0x98]
    rax = v4728;

    // 0x141116da3: sub rax, rdx
    rax = v6107;

    // 0x141116db0: add r10, rax
    r10 = t185;

    // 0x141116db3: imul r10, rbx
    r10 = t186;

    // 0x141116db7: mov rax, qword ptr [rbp - 0x78]
    rax = v5159;

    // 0x141116dbb: sub rax, rdx
    rax = v6131;

    // 0x141116dbe: sub rax, r10
    rax = t187;

    // 0x141116dcb: add rbx, rax
    rbx = t188;

    // 0x141116dce: add rdx, r15
    rdx = v5992;

    // 0x141116dd1: add rdx, r10
    rdx = t189;

    // 0x141116dde: add rsi, rdx
    rsi = t190;

    // 0x141116de5: add rsi, rbx
    rsi = v6177;

    // 0x141116dfa: imul rdx, qword ptr [rbp - 0x48]
    rdx = t191;

    // 0x141116dff: sub r9, rdi
    r9 = v5799;

    // 0x141116e0c: add r9, rax
    r9 = t192;

    // 0x141116e13: add rdx, qword ptr [rbp - 0xd8]
    rdx = t193;

    // 0x141116e1a: add rdx, r13
    rdx = t194;

    // 0x141116e1d: add rdx, r11
    rdx = t195;

    // 0x141116e20: add rdx, r8
    rdx = t196;

    // 0x141116e23: add rdx, rdi
    rdx = v6260;

    // 0x141116e26: add rdx, r9
    rdx = v6268;

    // 0x141116e33: add rax, rdx
    rax = t197;

    // 0x141116e36: add rax, qword ptr [rbp - 0x28]
    rax = t198;

    // 0x141116e41: pop rbp
    rbp = v2057;

    // 0x14040ed2f: mov rsp, r12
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

    // 0x14040ed3f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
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
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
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
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x140470c74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140176b00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140176b11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111629a: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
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
    *(uint8_t*)0x7fff001fed6f = t283;
    *(uint8_t*)0x7fff001fed6e = t284;
    *(uint8_t*)0x7fff001fed6d = t285;
    *(uint8_t*)0x7fff001fed6c = t286;
    *(uint8_t*)0x7fff001fed6b = t287;
    *(uint8_t*)0x7fff001fed6a = t288;
    *(uint8_t*)0x7fff001fed69 = t289;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1411162e3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc56b65b3fce72228;

    // 0x1411162f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbef863a8c42320;

    // 0x1411162fe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x14111630c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbef863a8c4231f;

    // 0x141116312: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14111635a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t290;
    *(uint8_t*)0x7fff001fed76 = t291;
    *(uint8_t*)0x7fff001fed75 = t292;
    *(uint8_t*)0x7fff001fed74 = t293;
    *(uint8_t*)0x7fff001fed73 = t294;
    *(uint8_t*)0x7fff001fed72 = t295;
    *(uint8_t*)0x7fff001fed71 = t296;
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
    *(uint8_t*)0x7fff001fed7f = t297;
    *(uint8_t*)0x7fff001fed7e = t298;
    *(uint8_t*)0x7fff001fed7d = t299;
    *(uint8_t*)0x7fff001fed7c = t300;
    *(uint8_t*)0x7fff001fed7b = t301;
    *(uint8_t*)0x7fff001fed7a = t302;
    *(uint8_t*)0x7fff001fed79 = t303;
    *(uint64_t*)0x7fff001fed78 = v3000;

    // 0x14111637e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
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
    *(uint8_t*)0x7fff001fed8f = t318;
    *(uint8_t*)0x7fff001fed8e = t319;
    *(uint8_t*)0x7fff001fed8d = t320;
    *(uint8_t*)0x7fff001fed8c = t321;
    *(uint8_t*)0x7fff001fed8b = t322;
    *(uint8_t*)0x7fff001fed8a = t323;
    *(uint8_t*)0x7fff001fed89 = t324;
    *(uint64_t*)0x7fff001fed88 = v3065;

    // 0x1411163c3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1411163cf: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t332;
    *(uint8_t*)0x7fff001fed56 = t333;
    *(uint8_t*)0x7fff001fed55 = t334;
    *(uint8_t*)0x7fff001fed54 = t335;
    *(uint8_t*)0x7fff001fed53 = t336;
    *(uint8_t*)0x7fff001fed52 = t337;
    *(uint8_t*)0x7fff001fed51 = t338;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x1411163e6: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t339;
    *(uint8_t*)0x7fff001fed4e = t340;
    *(uint8_t*)0x7fff001fed4d = t341;
    *(uint8_t*)0x7fff001fed4c = t342;
    *(uint8_t*)0x7fff001fed4b = t343;
    *(uint8_t*)0x7fff001fed4a = t344;
    *(uint8_t*)0x7fff001fed49 = t345;
    *(uint64_t*)0x7fff001fed48 = v3106;

    // 0x1411163f7: mov dword ptr [r9 + rsi], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x1;
    *(uint32_t*)0x7fff001ff028 = 0x1;

    // 0x14111643e: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x7;
    *(uint32_t*)0x7fff001ff020 = 0x7;

    // 0x14111645a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x14111647f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x249c907014b920ce;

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
    *(uint8_t*)0x7fff001fed87 = t346;
    *(uint8_t*)0x7fff001fed86 = t347;
    *(uint8_t*)0x7fff001fed85 = t348;
    *(uint8_t*)0x7fff001fed84 = t349;
    *(uint8_t*)0x7fff001fed83 = t350;
    *(uint8_t*)0x7fff001fed82 = t351;
    *(uint8_t*)0x7fff001fed81 = t352;
    *(uint64_t*)0x7fff001fed80 = v3720;

    // 0x141116662: cmp r10, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x14111666d: and ecx, edi
    *(bytes<0>*)<sym> = t354;

    // 0x141116672: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t355;
    *(uint8_t*)0x7fff001fedee = t356;
    *(uint8_t*)0x7fff001feded = t357;
    *(uint8_t*)0x7fff001fedec = t358;
    *(uint8_t*)0x7fff001fedeb = t359;
    *(uint8_t*)0x7fff001fedea = t360;
    *(uint8_t*)0x7fff001fede9 = t361;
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
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v4449;

    // 0x1411168b9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t369;
    *(uint8_t*)0x7fff001fedae = t370;
    *(uint8_t*)0x7fff001fedad = t371;
    *(uint8_t*)0x7fff001fedac = t372;
    *(uint8_t*)0x7fff001fedab = t373;
    *(uint8_t*)0x7fff001fedaa = t374;
    *(uint8_t*)0x7fff001feda9 = t375;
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
    *(uint8_t*)0x7fff001fedff = 0x93;
    *(uint8_t*)0x7fff001fedfe = 0x57;
    *(uint8_t*)0x7fff001fedfd = 0x89;
    *(uint8_t*)0x7fff001fedfc = 0xcd;
    *(uint8_t*)0x7fff001fedfb = 0x3b;
    *(uint8_t*)0x7fff001fedfa = 0x2;
    *(uint8_t*)0x7fff001fedf9 = 0x4e;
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
    *(bytes<0>*)<sym> = t376;

    // 0x141116918: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t377;
    *(uint8_t*)0x7fff001fee1e = t378;
    *(uint8_t*)0x7fff001fee1d = t379;
    *(uint8_t*)0x7fff001fee1c = t380;
    *(uint8_t*)0x7fff001fee1b = t381;
    *(uint8_t*)0x7fff001fee1a = t382;
    *(uint8_t*)0x7fff001fee19 = t383;
    *(uint64_t*)0x7fff001fee18 = v4657;

    // 0x14111694b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t384;
    *(uint8_t*)0x7fff001fed9e = t385;
    *(uint8_t*)0x7fff001fed9d = t386;
    *(uint8_t*)0x7fff001fed9c = t387;
    *(uint8_t*)0x7fff001fed9b = t388;
    *(uint8_t*)0x7fff001fed9a = t389;
    *(uint8_t*)0x7fff001fed99 = t390;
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
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v5251;

    // 0x141116b45: and edi, 0x5773e35
    *(bytes<0>*)<sym> = t398;

    // 0x141116b4b: cmp rdx, r9
    *(bytes<0>*)<sym> = t399;

    // 0x141116b4e: adc eax, 0
    *(bytes<0>*)<sym> = t400;

    // 0x141116b54: cmp rdx, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x141116b57: sbb eax, edi
    *(bytes<0>*)<sym> = t402;

    // 0x141116b59: add eax, 0x2bb9f1a
    *(bytes<0>*)<sym> = t403;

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
    *(uint8_t*)0x7fff001fee47 = t404;
    *(uint8_t*)0x7fff001fee46 = t405;
    *(uint8_t*)0x7fff001fee45 = t406;
    *(uint8_t*)0x7fff001fee44 = t407;
    *(uint8_t*)0x7fff001fee43 = t408;
    *(uint8_t*)0x7fff001fee42 = t409;
    *(uint8_t*)0x7fff001fee41 = t410;
    *(uint64_t*)0x7fff001fee40 = v5259;

    // 0x141116c0d: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v5565;

    // 0x141116c19: movzx eax, cl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x141116c29: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v5689;

    // 0x141116c42: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v5724;

    // 0x141116ccd: mov qword ptr [rcx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v5867;

    // 0x141116d23: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v5971;

    // 0x141116d7e: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v6074;

    // 0x141116de8: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v6189;

    // 0x14040ed32: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x14040ed37;

    // 0x14040ed3f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x14040ed43;

    // 0x191e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
