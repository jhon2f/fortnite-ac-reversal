# Devirtualized pseudocode — chain driver_1404819f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404819f1` |
| seed | `0x23b44e3539bf30da` |
| insns_emulated | `3605` |
| expected_insns | `907` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 6338 |
| stmts after lifting | 2124 |
| constant-only writes before fold | 1105 |
| constant-only writes after fold  | 1105 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a62
```

## CSE common sub-expressions

```
    t1 = (v3442 + v3550)
    t2 = (v3444 + v3550)
    t3 = (v4227 ^ v4225)
    t4 = (v4229 * v4225)
    t5 = (v4240 >> 0x3c)
    t6 = (v4249 >> 0x20)
    t7 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
    t8 = (v4267 ^ v4265)
    t9 = (v4269 * v4265)
   t10 = (v4280 >> 0x3c)
   t11 = (v4289 >> 0x20)
   t12 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t13 = (v4258 ^ v4236)
   t14 = (v4305 * v4225)
   t15 = (v4298 ^ v4276)
   t16 = (v4316 * v4265)
   t17 = (v4329 ^ v4327)
   t18 = (v4331 * v4327)
   t19 = (v4342 >> 0x3c)
   t20 = (v4351 >> 0x20)
   t21 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t22 = (v4360 ^ v4338)
   t23 = (v4367 * v4327)
   t24 = (v4374 ^ v4323)
   t25 = (v4387 ^ v4385)
   t26 = (v4389 * v4385)
   t27 = (v4400 >> 0x3c)
   t28 = (v4409 >> 0x20)
   t29 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t30 = (v4425 ^ v4378)
   t31 = (v4418 ^ v4396)
   t32 = (v4434 * v4385)
   t33 = (v4441 ^ v4323)
   t34 = (v4452 ^ v4445)
   t35 = (v4312 ^ v4323)
   t36 = (v4479 + v4461)
   t37 = (v4454 | v4427)
   t38 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t39 = (v4507 ^ v4505)
   t40 = (v4509 * v4505)
   t41 = (v4520 >> 0x3c)
   t42 = (v4529 >> 0x20)
   t43 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t44 = (v4538 ^ v4516)
   t45 = (v4545 * v4505)
   t46 = (v4552 ^ v4323)
   t47 = concat(0x0, ((v4571 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4577)
   t49 = (v4598 ^ v4596)
   t50 = (v4600 * v4596)
   t51 = (v4611 >> 0x3c)
   t52 = (v4620 >> 0x20)
   t53 = (v4622 >> (zext<64>(extract<7:0>(v4613)) & 0x3f))
   t54 = (v4638 ^ v4636)
   t55 = (v4640 * v4636)
   t56 = (v4651 >> 0x3c)
   t57 = (v4660 >> 0x20)
   t58 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t59 = (v4629 ^ v4607)
   t60 = (v4676 * v4596)
   t61 = (v4669 ^ v4647)
   t62 = (v4687 * v4636)
   t63 = (v4694 ^ v4683)
   t64 = (v4705 ^ v4698)
   t65 = (v4716 ^ v4714)
   t66 = (v4718 * v4714)
   t67 = (v4729 >> 0x3c)
   t68 = (v4738 >> 0x20)
   t69 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t70 = (v4747 ^ v4725)
   t71 = (v4754 * v4714)
   t72 = (v4761 ^ v4683)
   t73 = (v4772 ^ v4765)
   t74 = (v4783 ^ v4781)
   t75 = (v4785 * v4781)
   t76 = (v4796 >> 0x3c)
   t77 = (v4805 >> 0x20)
   t78 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t79 = (v4774 | v4707)
   t80 = (v4814 ^ v4792)
   t81 = (v4828 * v4781)
   t82 = (v4835 ^ v4683)
   t83 = (v4846 ^ v4839)
   t84 = (v4481 * v4578)
   t85 = (v4879 - v4855)
   t86 = (v4848 | v4821)
   t87 = concat(0x0, ((v4898 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4904)
   t89 = (v3399 ^ v4925)
   t90 = (v4927 * v4925)
   t91 = (v4938 >> 0x3c)
   t92 = (v4947 >> 0x20)
   t93 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t94 = (v4956 ^ v4934)
   t95 = (v4963 * v4925)
   t96 = (v4970 ^ v4683)
   t97 = (v4889 + v4855)
   t98 = (v4974 - v4981)
   t99 = (v4997 + v4989)
  t100 = (v4999 * v4912)
  t101 = (v5007 + v4981)
  t102 = (v5106 - v5011)
  t103 = (v5070 - v5011)
  t104 = (v5133 - v5129)
  t105 = (v5191 + v5141)
  t106 = (v5129 + v5348)
  t107 = (v5363 + v5011)
  t108 = (v5373 - v5365)
  t109 = (v5573 - v5011)
  t110 = (v5575 - v5129)
  t111 = (v5583 - v5348)
  t112 = (v5607 + v5599)
  t113 = (v5365 + v3347)
  t114 = (v5633 + v5625)
  t115 = (v5680 | v4861)
  t116 = (v5682 | v5689)
  t117 = (v5698 * v5672)
  t118 = (v5760 - v5767)
  t119 = (v5767 + v5779)
  t120 = (v5779 + v5713)
  t121 = -(v5791)
  t122 = (v5783 + v5857)
  t123 = (v5829 - v5857)
  t124 = (v5869 + v5672)
  t125 = (v5966 * v5968)
  t126 = (v5958 - v5970)
  t127 = (v5982 - v5970)
  t128 = (v5968 - v5970)
  t129 = (v5970 + v3529)
  t130 = (v5984 - v6010)
  t131 = (v5992 - v6010)
  t132 = (v6000 + v6010)
  t133 = (v6042 - v6038)
  t134 = (v6030 + v6038)
  t135 = (v6060 + v6052)
  t136 = (v6133 | v5689)
  t137 = (v6147 | v5855)
  t138 = (v6163 * v6161)
  t139 = (v6169 + v6165)
  t140 = zext<?>(v6183)
  t141 = zext<?>(v6191)
  t142 = (v6171 * v3373)
  t143 = -(v6223)
  t144 = (v6223 + v6233)
  t145 = zext<?>(v6267)
  t146 = (v6282 >> 0x16)
  t147 = zext<?>(v6311)
  t148 = zext<?>(v6314)
  t149 = concat(0x0, (((~(v6331) & ~(v6335)) == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, (((~(v6348) & ~(v6352)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6356)
  t152 = zext<?>(v6367)
  t153 = zext<?>(v6375)
  t154 = zext<?>(v6384)
  t155 = zext<?>(v6393)
  t156 = (v6385 << 0x16)
  t157 = (v6284 >> 0x2c)
  t158 = zext<?>(v6442)
  t159 = concat(0x0, (((~(v6459) & ~(v6463)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6467)
  t161 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6492)
  t163 = zext<?>(v6500)
  t164 = concat(0x0, (((~(v6517) & ~(v6521)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6579)
  t166 = zext<?>(v6588)
  t167 = concat(0x0, ((v6609 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6613)
  t169 = zext<?>(v6621)
  t170 = zext<?>(v6629)
  t171 = zext<?>(v6638)
  t172 = zext<?>(v6647)
  t173 = zext<?>(v6656)
  t174 = (v6665 & v6408)
  t175 = (v6657 << 0x2c)
  t176 = (v6667 - v6681)
  t177 = (v6683 + v6674)
  t178 = (v6681 + v6701)
  t179 = (v6701 + v6233)
  t180 = -(v6715)
  t181 = (v6890 - v6892)
  t182 = (v6902 * v6894)
  t183 = (v6892 + v6904)
  t184 = (v6916 - v6908)
  t185 = (v6904 + v6928)
  t186 = (v6894 - v6932)
  t187 = -(v6908)
  t188 = (v6950 - v6928)
  t189 = (v6968 - v6928)
  t190 = (v6928 + v6908)
  t191 = (v6976 - v6992)
  t192 = (v6940 - v6992)
  t193 = (v6984 + v6992)
  t194 = (v7069 - v7067)
  t195 = (v7067 + v7079)
  t196 = (v7089 - v7081)
  t197 = (v7071 - v7101)
  t198 = (v7115 + v7113)
  t199 = (v7101 + v7081)
  t200 = (v7133 + v7125)
  t201 = (v7187 * v7189)
  t202 = (v7195 * v7189)
  t203 = (v7201 + v7197)
  t204 = (v7197 - v7211)
  t205 = (v7223 + v7215)
  t206 = (v7225 * v4905)
  t207 = (v7215 - v7233)
  t208 = (v7245 + v7237)
  t209 = (v7237 - v7255)
  t210 = (v7267 + v7259)
  t211 = (v7259 - v7277)
  t212 = (v7289 + v7281)
  t213 = (v7311 + v7303)
  t214 = (v7191 + v3401)
  t215 = (v7325 + v7211)
  t216 = (v7333 + v7233)
  t217 = (v7341 + v7255)
  t218 = (v7349 + v7277)
  t219 = (v7381 + v7373)
  t220 = (v7383 + v5649)
  t221 = (v7565 * v7563)
  t222 = (v7571 >> 0x20)
  t223 = (v7580 >> 0x3c)
  t224 = (v7573 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t225 = (v7589 ^ v7567)
  t226 = (v7598 * v7563)
  t227 = (v7605 ^ v7559)
  t228 = (v7561 << 0x30)
  t229 = (v7616 | v7455)
  t230 = (v7630 * v7609)
  t231 = -(v7632)
  t232 = (v7648 * v7609)
  t233 = (v7654 ^ v7559)
  t234 = (v7656 ^ v7650)
  t235 = (v7670 * v7609)
  t236 = (v7676 - v7672)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v3360)
  t322 = extract<55:48>(v3360)
  t323 = extract<47:40>(v3360)
  t324 = extract<39:32>(v3360)
  t325 = extract<31:24>(v3360)
  t326 = extract<23:16>(v3360)
  t327 = extract<15:8>(v3360)
  t328 = extract<63:56>(v3386)
  t329 = extract<55:48>(v3386)
  t330 = extract<47:40>(v3386)
  t331 = extract<39:32>(v3386)
  t332 = extract<31:24>(v3386)
  t333 = extract<23:16>(v3386)
  t334 = extract<15:8>(v3386)
  t335 = extract<63:56>(v3403)
  t336 = extract<55:48>(v3403)
  t337 = extract<47:40>(v3403)
  t338 = extract<39:32>(v3403)
  t339 = extract<31:24>(v3403)
  t340 = extract<23:16>(v3403)
  t341 = extract<15:8>(v3403)
  t342 = extract<63:56>(v3416)
  t343 = extract<55:48>(v3416)
  t344 = extract<47:40>(v3416)
  t345 = extract<39:32>(v3416)
  t346 = extract<31:24>(v3416)
  t347 = extract<23:16>(v3416)
  t348 = extract<15:8>(v3416)
  t349 = extract<63:56>(v3429)
  t350 = extract<55:48>(v3429)
  t351 = extract<47:40>(v3429)
  t352 = extract<39:32>(v3429)
  t353 = extract<31:24>(v3429)
  t354 = extract<23:16>(v3429)
  t355 = extract<15:8>(v3429)
  t356 = extract<63:56>(v3569)
  t357 = extract<55:48>(v3569)
  t358 = extract<47:40>(v3569)
  t359 = extract<39:32>(v3569)
  t360 = extract<31:24>(v3569)
  t361 = extract<23:16>(v3569)
  t362 = extract<15:8>(v3569)
  t363 = extract<63:56>(v3588)
  t364 = extract<55:48>(v3588)
  t365 = extract<47:40>(v3588)
  t366 = extract<39:32>(v3588)
  t367 = extract<31:24>(v3588)
  t368 = extract<23:16>(v3588)
  t369 = extract<15:8>(v3588)
  t370 = extract<63:56>(v4461)
  t371 = extract<55:48>(v4461)
  t372 = extract<47:40>(v4461)
  t373 = extract<39:32>(v4461)
  t374 = extract<31:24>(v4461)
  t375 = extract<23:16>(v4461)
  t376 = extract<15:8>(v4461)
  t377 = (v4556 - v4563)
  t378 = (extract<31:0>(v4575) & extract<31:0>(v4503))
  t379 = extract<63:56>(v4578)
  t380 = extract<55:48>(v4578)
  t381 = extract<47:40>(v4578)
  t382 = extract<39:32>(v4578)
  t383 = extract<31:24>(v4577)
  t384 = extract<23:16>(v4577)
  t385 = extract<15:8>(v4577)
  t386 = (extract<31:0>(v4902) & 0x1)
  t387 = extract<63:56>(v4905)
  t388 = extract<55:48>(v4905)
  t389 = extract<47:40>(v4905)
  t390 = extract<39:32>(v4905)
  t391 = extract<31:24>(v4904)
  t392 = extract<23:16>(v4904)
  t393 = extract<15:8>(v4904)
  t394 = extract<63:56>(v5649)
  t395 = extract<55:48>(v5649)
  t396 = extract<47:40>(v5649)
  t397 = extract<39:32>(v5649)
  t398 = extract<31:24>(v5649)
  t399 = extract<23:16>(v5649)
  t400 = extract<15:8>(v5649)
  t401 = extract<63:56>(v5691)
  t402 = extract<55:48>(v5691)
  t403 = extract<47:40>(v5691)
  t404 = extract<39:32>(v5691)
  t405 = extract<31:24>(v5691)
  t406 = extract<23:16>(v5691)
  t407 = extract<15:8>(v5691)
  t408 = extract<63:56>(v6092)
  t409 = extract<55:48>(v6092)
  t410 = extract<47:40>(v6092)
  t411 = extract<39:32>(v6092)
  t412 = extract<31:24>(v6092)
  t413 = extract<23:16>(v6092)
  t414 = extract<15:8>(v6092)
  t415 = extract<31:0>(v6181)
  t416 = extract<63:56>(v6206)
  t417 = extract<55:48>(v6206)
  t418 = extract<47:40>(v6206)
  t419 = extract<39:32>(v6206)
  t420 = extract<31:24>(v6206)
  t421 = extract<23:16>(v6206)
  t422 = extract<15:8>(v6206)
  t423 = extract<63:56>(v6237)
  t424 = extract<55:48>(v6237)
  t425 = extract<47:40>(v6237)
  t426 = extract<39:32>(v6237)
  t427 = extract<31:24>(v6237)
  t428 = extract<23:16>(v6237)
  t429 = extract<15:8>(v6237)
  t430 = (v6191 & 0x3fffff)
  t431 = extract<31:0>(v6286)
  t432 = -(v6267)
  t433 = (v6311 + extract<31:0>(v6337))
  t434 = (v6356 & 0x3fffff)
  t435 = (v6356 - v6314)
  t436 = (v6375 - extract<31:0>(v6354))
  t437 = (0x3fffff & v6384)
  t438 = extract<63:56>(v6415)
  t439 = extract<55:48>(v6415)
  t440 = extract<47:40>(v6415)
  t441 = extract<39:32>(v6415)
  t442 = extract<31:24>(v6415)
  t443 = extract<23:16>(v6415)
  t444 = extract<15:8>(v6415)
  t445 = extract<31:0>(v6415)
  t446 = -(v6367)
  t447 = (extract<31:0>(v6286) + extract<31:0>(v6337))
  t448 = (v6467 & 0x3fffff)
  t449 = (extract<31:0>(v6490) & extract<31:0>(v6337))
  t450 = (v6492 | extract<31:0>(v6465))
  t451 = (v6393 - v6367)
  t452 = extract<63:56>(v6525)
  t453 = extract<55:48>(v6525)
  t454 = extract<47:40>(v6525)
  t455 = extract<39:32>(v6525)
  t456 = extract<31:24>(v6525)
  t457 = extract<23:16>(v6525)
  t458 = extract<15:8>(v6525)
  t459 = extract<63:56>(v5950)
  t460 = extract<55:48>(v5950)
  t461 = extract<47:40>(v5950)
  t462 = extract<39:32>(v5950)
  t463 = extract<31:24>(v5950)
  t464 = extract<23:16>(v5950)
  t465 = extract<15:8>(v5950)
  t466 = extract<63:56>(v6549)
  t467 = extract<55:48>(v6549)
  t468 = extract<47:40>(v6549)
  t469 = extract<39:32>(v6549)
  t470 = extract<31:24>(v6549)
  t471 = extract<23:16>(v6549)
  t472 = extract<15:8>(v6549)
  t473 = extract<63:56>(v6562)
  t474 = extract<55:48>(v6562)
  t475 = extract<47:40>(v6562)
  t476 = extract<39:32>(v6562)
  t477 = extract<31:24>(v6562)
  t478 = extract<23:16>(v6562)
  t479 = extract<15:8>(v6562)
  t480 = (v6314 + extract<31:0>(v6354))
  t481 = -(v6579)
  t482 = (v6588 & 0x3fffff)
  t483 = (extract<31:0>(v6611) & extract<31:0>(v6354))
  t484 = (v6613 | extract<31:0>(v6577))
  t485 = (v6621 + v6442)
  t486 = (v6638 + v6500)
  t487 = (v6647 - v6629)
  t488 = extract<63:56>(v6737)
  t489 = extract<55:48>(v6737)
  t490 = extract<47:40>(v6737)
  t491 = extract<39:32>(v6737)
  t492 = extract<31:24>(v6737)
  t493 = extract<23:16>(v6737)
  t494 = extract<15:8>(v6737)
  t495 = extract<63:56>(v7048)
  t496 = extract<55:48>(v7048)
  t497 = extract<47:40>(v7048)
  t498 = extract<39:32>(v7048)
  t499 = extract<31:24>(v7048)
  t500 = extract<23:16>(v7048)
  t501 = extract<15:8>(v7048)
  t502 = extract<63:56>(v7147)
  t503 = extract<55:48>(v7147)
  t504 = extract<47:40>(v7147)
  t505 = extract<39:32>(v7147)
  t506 = extract<31:24>(v7147)
  t507 = extract<23:16>(v7147)
  t508 = extract<15:8>(v7147)
  t509 = extract<63:56>(v7437)
  t510 = extract<55:48>(v7437)
  t511 = extract<47:40>(v7437)
  t512 = extract<39:32>(v7437)
  t513 = extract<31:24>(v7437)
  t514 = extract<23:16>(v7437)
  t515 = extract<15:8>(v7437)
  t516 = extract<63:56>(v7445)
  t517 = extract<55:48>(v7445)
  t518 = extract<47:40>(v7445)
  t519 = extract<39:32>(v7445)
  t520 = extract<31:24>(v7445)
  t521 = extract<23:16>(v7445)
  t522 = extract<15:8>(v7445)
  t523 = extract<63:56>(v7477)
  t524 = extract<55:48>(v7477)
  t525 = extract<47:40>(v7477)
  t526 = extract<39:32>(v7477)
  t527 = extract<31:24>(v7477)
  t528 = extract<23:16>(v7477)
  t529 = extract<15:8>(v7477)
  t530 = extract<63:56>(v7475)
  t531 = extract<55:48>(v7475)
  t532 = extract<47:40>(v7475)
  t533 = extract<39:32>(v7475)
  t534 = extract<31:24>(v7475)
  t535 = extract<23:16>(v7475)
  t536 = extract<15:8>(v7475)
  t537 = extract<7:0>(v7623)
  t538 = (0x2 * extract<7:0>(v7623))
  t539 = (0x3 * extract<7:0>(v7623))
  t540 = (0x4 * extract<7:0>(v7623))
  t541 = (0x5 * extract<7:0>(v7623))
  t542 = (0x6 * extract<7:0>(v7623))
  t543 = (0x7 * extract<7:0>(v7623))
  t544 = (0x8 * extract<7:0>(v7623))
  t545 = (0x9 * extract<7:0>(v7623))
  t546 = (0xa * extract<7:0>(v7623))
  t547 = (0xb * extract<7:0>(v7623))
  t548 = (0xc * extract<7:0>(v7623))
  t549 = (0xd * extract<7:0>(v7623))
  t550 = (0xe * extract<7:0>(v7623))
  t551 = (0xf * extract<7:0>(v7623))
  t552 = (0x10 * extract<7:0>(v7623))
  t553 = (0x11 * extract<7:0>(v7623))
  t554 = (0x12 * extract<7:0>(v7623))
  t555 = (0x13 * extract<7:0>(v7623))
  t556 = (0x14 * extract<7:0>(v7623))
  t557 = (0x15 * extract<7:0>(v7623))
  t558 = (0x16 * extract<7:0>(v7623))
  t559 = (0x17 * extract<7:0>(v7623))
  t560 = (0x18 * extract<7:0>(v7623))
  t561 = (0x19 * extract<7:0>(v7623))
  t562 = (0x1a * extract<7:0>(v7623))
  t563 = (0x1b * extract<7:0>(v7623))
  t564 = (0x1c * extract<7:0>(v7623))
  t565 = (0x1d * extract<7:0>(v7623))
  t566 = (0x1e * extract<7:0>(v7623))
  t567 = (0x1f * extract<7:0>(v7623))
  t568 = (0x20 * extract<7:0>(v7623))
  t569 = (0x21 * extract<7:0>(v7623))
  t570 = (0x22 * extract<7:0>(v7623))
  t571 = (0x23 * extract<7:0>(v7623))
  t572 = (0x24 * extract<7:0>(v7623))
  t573 = (0x25 * extract<7:0>(v7623))
  t574 = (0x26 * extract<7:0>(v7623))
  t575 = (0x27 * extract<7:0>(v7623))
  t576 = (0x28 * extract<7:0>(v7623))
  t577 = (0x29 * extract<7:0>(v7623))
  t578 = (0x2a * extract<7:0>(v7623))
  t579 = (0x2b * extract<7:0>(v7623))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e1444: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d6262: mov rbp, rsp
    rbp = v2770;

    // 0x1428d626c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1428d6274: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1428d6283: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1428d629f: mov rcx, r13
    rcx = v2792;

    // 0x1428d62c3: mov r10, rcx
    r10 = v2848;

    // 0x1428d62c6: mov rsi, rcx
    rsi = v2848;

    // 0x1428d62c9: xor r10, rax
    r10 = v2850;

    // 0x1428d62d0: mov rcx, r10
    rcx = v2863;

    // 0x1428d62d7: mov r8, r10
    r8 = v2863;

    // 0x1428d62de: shr r8, cl
    r8 = v2878;

    // 0x1428d62ee: mov r11, rsi
    r11 = v2854;

    // 0x1428d62f1: xor r11, r10
    r11 = v2899;

    // 0x1428d62f8: mov rcx, r11
    rcx = v2910;

    // 0x1428d62ff: mov r14, r11
    r14 = v2910;

    // 0x1428d6306: shr r14, cl
    r14 = v2925;

    // 0x1428d633a: mov r11, rsi
    r11 = v2854;

    // 0x1428d6341: xor r11, rax
    r11 = v2990;

    // 0x1428d6348: mov rcx, r11
    rcx = v3012;

    // 0x1428d634f: mov r14, r11
    r14 = v3012;

    // 0x1428d6382: or rcx, r10
    rcx = v2970;

    // 0x1428d6392: mov r11, rsi
    r11 = v2854;

    // 0x1428d6395: xor r11, r10
    r11 = v3115;

    // 0x1428d639c: mov rcx, r11
    rcx = v3126;

    // 0x1428d63a3: mov r14, r11
    r14 = v3126;

    // 0x1428d63db: imul rdx, rbx
    rdx = v2840;

    // 0x1428d63f1: mov rsi, rcx
    rsi = v3235;

    // 0x1428d6420: mov r10, rcx
    r10 = v3297;

    // 0x1428d6431: mov rcx, rax
    rcx = v3312;

    // 0x1428d6437: mov r11, rcx
    r11 = v3316;

    // 0x1428d6441: or r10, rsi
    r10 = v3237;

    // 0x1428d6448: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1428d6453: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1428d6465: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1428d646e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1428d6476: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428d647e: mov r15, qword ptr [r12 + 0xe8]
    r15 = v2051;

    // 0x1428d648a: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1428d6499: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x1428d64a8: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x1428d64ad: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1428d64cd: mov r14, rdx
    r14 = v3401;

    // 0x1428d64e3: imul r11, rbx
    r11 = v3488;

    // 0x1428d6519: add r15, r11
    r15 = t1;

    // 0x1428d6520: add r8, r11
    r8 = t2;

    // 0x1428d6571: mov rdi, rax
    rdi = v3678;

    // 0x1428d6591: mov r15, rdx
    r15 = v3401;

    // 0x1428d6594: mov r10, rdx
    r10 = v3401;

    // 0x1428d65c8: imul rcx, r11
    rcx = v3698;

    // 0x1428d65df: mov rdx, rbx
    rdx = v3207;

    // 0x1428d65e6: imul r12, rbx
    r12 = v3776;

    // 0x1428d65ed: mov r12, qword ptr [rbp - 8]
    r12 = v3267;

    // 0x1428d65f1: imul r14, r12
    r14 = v3831;

    // 0x1428d661b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3235;

    // 0x1428d6623: add rcx, r15
    rcx = v3888;

    // 0x1428d6655: imul rcx, r11
    rcx = v3944;

    // 0x1428d6679: imul rdi, r12
    rdi = v3983;

    // 0x1428d66a7: add rcx, r14
    rcx = v4038;

    // 0x1428d66b4: mov r13, r9
    r13 = v2807;

    // 0x1428d66f4: imul rbx, rdx
    rbx = v4088;

    // 0x1428d66fb: imul r14, r12
    r14 = v4127;

    // 0x1428d6736: add rdi, rbx
    rdi = v4192;

    // 0x1428d6751: mov rbx, rsi
    rbx = v3399;

    // 0x1428d6754: xor rbx, rax
    rbx = t3;

    // 0x1428d6757: imul rbx, rax
    rbx = t4;

    // 0x1428d675b: mov rcx, rbx
    rcx = v4236;

    // 0x1428d675e: shr rcx, 0x3c
    rcx = t5;

    // 0x1428d6762: mov rdx, rbx
    rdx = v4236;

    // 0x1428d6765: shr rdx, 0x20
    rdx = t6;

    // 0x1428d6769: shr rdx, cl
    rdx = t7;

    // 0x1428d6776: mov r15, rsi
    r15 = v3399;

    // 0x1428d6779: xor r15, r14
    r15 = t8;

    // 0x1428d677c: imul r15, r14
    r15 = t9;

    // 0x1428d6780: mov rcx, r15
    rcx = v4276;

    // 0x1428d6783: shr rcx, 0x3c
    rcx = t10;

    // 0x1428d6787: mov rdi, r15
    rdi = v4276;

    // 0x1428d678a: shr rdi, 0x20
    rdi = t11;

    // 0x1428d678e: shr rdi, cl
    rdi = t12;

    // 0x1428d6791: xor rdx, rbx
    rdx = t13;

    // 0x1428d6794: imul rdx, rax
    rdx = t14;

    // 0x1428d6798: xor rdi, r15
    rdi = t15;

    // 0x1428d679b: imul rdi, r14
    rdi = t16;

    // 0x1428d67a9: mov r14, rsi
    r14 = v3399;

    // 0x1428d67ac: xor r14, rbx
    r14 = t17;

    // 0x1428d67af: imul r14, rbx
    r14 = t18;

    // 0x1428d67b3: mov rcx, r14
    rcx = v4338;

    // 0x1428d67b6: shr rcx, 0x3c
    rcx = t19;

    // 0x1428d67ba: mov rax, r14
    rax = v4338;

    // 0x1428d67bd: shr rax, 0x20
    rax = t20;

    // 0x1428d67c1: shr rax, cl
    rax = t21;

    // 0x1428d67c4: xor rax, r14
    rax = t22;

    // 0x1428d67c7: imul rax, rbx
    rax = t23;

    // 0x1428d67cb: xor rax, rdi
    rax = t24;

    // 0x1428d67d8: mov r14, rsi
    r14 = v3399;

    // 0x1428d67db: xor r14, rbx
    r14 = t25;

    // 0x1428d67de: imul r14, rbx
    r14 = t26;

    // 0x1428d67e2: mov rcx, r14
    rcx = v4396;

    // 0x1428d67e5: shr rcx, 0x3c
    rcx = t27;

    // 0x1428d67e9: mov r15, r14
    r15 = v4396;

    // 0x1428d67ec: shr r15, 0x20
    r15 = t28;

    // 0x1428d67f0: shr r15, cl
    r15 = t29;

    // 0x1428d67fd: xor rcx, rax
    rcx = t30;

    // 0x1428d6800: xor r15, r14
    r15 = t31;

    // 0x1428d6803: imul r15, rbx
    r15 = t32;

    // 0x1428d6807: xor r15, rdi
    r15 = t33;

    // 0x1428d6814: xor r14, r15
    r14 = t34;

    // 0x1428d6817: xor rdx, rdi
    rdx = t35;

    // 0x1428d682b: add rax, rdx
    rax = t36;

    // 0x1428d6830: or r14, rcx
    r14 = t37;

    // 0x1428d6833: sete bl
    rbx = t38;

    // 0x1428d6840: mov r15, rsi
    r15 = v3399;

    // 0x1428d6843: xor r15, r14
    r15 = t39;

    // 0x1428d6846: imul r15, r14
    r15 = t40;

    // 0x1428d684a: mov rcx, r15
    rcx = v4516;

    // 0x1428d684d: shr rcx, 0x3c
    rcx = t41;

    // 0x1428d6851: mov r12, r15
    r12 = v4516;

    // 0x1428d6854: shr r12, 0x20
    r12 = t42;

    // 0x1428d6858: shr r12, cl
    r12 = t43;

    // 0x1428d685b: xor r12, r15
    r12 = t44;

    // 0x1428d685e: imul r12, r14
    r12 = t45;

    // 0x1428d6862: xor r12, rdi
    r12 = t46;

    // 0x1428d6878: sete r8b
    r8 = t47;

    // 0x1428d687c: and r8d, ebx
    r8 = t48;

    // 0x1428d688d: mov r14, rsi
    r14 = v3399;

    // 0x1428d6890: xor r14, rdi
    r14 = t49;

    // 0x1428d6893: imul r14, rdi
    r14 = t50;

    // 0x1428d6897: mov rcx, r14
    rcx = v4607;

    // 0x1428d689a: shr rcx, 0x3c
    rcx = t51;

    // 0x1428d689e: mov rbx, r14
    rbx = v4607;

    // 0x1428d68a1: shr rbx, 0x20
    rbx = t52;

    // 0x1428d68a5: shr rbx, cl
    rbx = t53;

    // 0x1428d68b2: mov rdx, rsi
    rdx = v3399;

    // 0x1428d68b5: xor rdx, r15
    rdx = t54;

    // 0x1428d68b8: imul rdx, r15
    rdx = t55;

    // 0x1428d68bc: mov rcx, rdx
    rcx = v4647;

    // 0x1428d68bf: shr rcx, 0x3c
    rcx = t56;

    // 0x1428d68c3: mov r12, rdx
    r12 = v4647;

    // 0x1428d68c6: shr r12, 0x20
    r12 = t57;

    // 0x1428d68ca: shr r12, cl
    r12 = t58;

    // 0x1428d68cd: xor rbx, r14
    rbx = t59;

    // 0x1428d68d0: imul rbx, rdi
    rbx = t60;

    // 0x1428d68d4: xor r12, rdx
    r12 = t61;

    // 0x1428d68d7: imul r12, r15
    r12 = t62;

    // 0x1428d68db: xor r12, rbx
    r12 = t63;

    // 0x1428d68e8: xor rdi, r12
    rdi = t64;

    // 0x1428d68f5: mov r14, rsi
    r14 = v3399;

    // 0x1428d68f8: xor r14, rdx
    r14 = t65;

    // 0x1428d68fb: imul r14, rdx
    r14 = t66;

    // 0x1428d68ff: mov rcx, r14
    rcx = v4725;

    // 0x1428d6902: shr rcx, 0x3c
    rcx = t67;

    // 0x1428d6906: mov r15, r14
    r15 = v4725;

    // 0x1428d6909: shr r15, 0x20
    r15 = t68;

    // 0x1428d690d: shr r15, cl
    r15 = t69;

    // 0x1428d6910: xor r15, r14
    r15 = t70;

    // 0x1428d6913: imul r15, rdx
    r15 = t71;

    // 0x1428d6917: xor r15, rbx
    r15 = t72;

    // 0x1428d6924: xor r14, r15
    r14 = t73;

    // 0x1428d6931: mov r15, rsi
    r15 = v3399;

    // 0x1428d6934: xor r15, rdx
    r15 = t74;

    // 0x1428d6937: imul r15, rdx
    r15 = t75;

    // 0x1428d693b: mov rcx, r15
    rcx = v4792;

    // 0x1428d693e: shr rcx, 0x3c
    rcx = t76;

    // 0x1428d6942: mov r12, r15
    r12 = v4792;

    // 0x1428d6945: shr r12, 0x20
    r12 = t77;

    // 0x1428d6949: shr r12, cl
    r12 = t78;

    // 0x1428d694c: or r14, rdi
    r14 = t79;

    // 0x1428d694f: xor r12, r15
    r12 = t80;

    // 0x1428d6952: imul r12, rdx
    r12 = t81;

    // 0x1428d6956: xor r12, rbx
    r12 = t82;

    // 0x1428d6963: xor rcx, r12
    rcx = t83;

    // 0x1428d6966: imul rax, r8
    rax = t84;

    // 0x1428d697e: sub rdi, rax
    rdi = t85;

    // 0x1428d6981: imul rdi, rdx
    rdi = v4881;

    // 0x1428d6985: or rcx, r14
    rcx = t86;

    // 0x1428d698d: sete cl
    rcx = t87;

    // 0x1428d6990: and ecx, r11d
    rcx = t88;

    // 0x1428d6993: mov r8, rcx
    r8 = v4905;

    // 0x1428d69a4: xor rsi, rdx
    rsi = t89;

    // 0x1428d69a7: imul rsi, rdx
    rsi = t90;

    // 0x1428d69ab: mov rcx, rsi
    rcx = v4934;

    // 0x1428d69ae: shr rcx, 0x3c
    rcx = t91;

    // 0x1428d69b2: mov r10, rsi
    r10 = v4934;

    // 0x1428d69b5: shr r10, 0x20
    r10 = t92;

    // 0x1428d69b9: shr r10, cl
    r10 = t93;

    // 0x1428d69bc: xor r10, rsi
    r10 = t94;

    // 0x1428d69bf: imul r10, rdx
    r10 = t95;

    // 0x1428d69c3: xor r10, rbx
    r10 = t96;

    // 0x1428d69c6: add rdi, rax
    rdi = t97;

    // 0x1428d69c9: sub r10, rdi
    r10 = t98;

    // 0x1428d69d6: add r9, r10
    r9 = t99;

    // 0x1428d69d9: imul r9, r8
    r9 = t100;

    // 0x1428d69dd: add r9, rdi
    r9 = t101;

    // 0x1428d69ea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2854;

    // 0x1428d69ee: xor rsi, rax
    rsi = v5019;

    // 0x1428d69f5: mov rcx, rsi
    rcx = v5030;

    // 0x1428d69fc: mov rdi, rsi
    rdi = v5030;

    // 0x1428d6a11: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3207;

    // 0x1428d6a15: mov rcx, qword ptr [rbp - 8]
    rcx = v3267;

    // 0x1428d6a2c: sub r11, r9
    r11 = t102;

    // 0x1428d6a36: imul r11, rax
    r11 = v5108;

    // 0x1428d6a3a: sub rdi, r9
    rdi = t103;

    // 0x1428d6a3d: sub rdi, r11
    rdi = t104;

    // 0x1428d6a4a: mov r14, qword ptr [rbp - 0x88]
    r14 = v2794;

    // 0x1428d6a51: mov rbx, r14
    rbx = v5151;

    // 0x1428d6a54: xor rbx, r8
    rbx = v5149;

    // 0x1428d6a5b: mov rcx, rbx
    rcx = v5162;

    // 0x1428d6a62: mov r10, rbx
    r10 = v5162;

    // 0x1428d6a76: add rsi, rdi
    rsi = t105;

    // 0x1428d6a8a: mov rbx, r14
    rbx = v5151;

    // 0x1428d6a8d: xor rbx, r8
    rbx = v5212;

    // 0x1428d6a94: mov rcx, rbx
    rcx = v5223;

    // 0x1428d6a9b: mov rdi, rbx
    rdi = v5223;

    // 0x1428d6ac6: mov rbx, r14
    rbx = v5151;

    // 0x1428d6ac9: mov r12, r14
    r12 = v5151;

    // 0x1428d6acc: xor rbx, r10
    rbx = v5279;

    // 0x1428d6ad3: mov rcx, rbx
    rcx = v5292;

    // 0x1428d6ada: mov r14, rbx
    r14 = v5292;

    // 0x1428d6afb: imul rsi, rdx
    rsi = v5193;

    // 0x1428d6b02: mov rax, qword ptr [rbp - 0x10]
    rax = v3235;

    // 0x1428d6b09: lea r10, [r11 + rsi]
    r10 = t106;

    // 0x1428d6b0d: add r10, r9
    r10 = t107;

    // 0x1428d6b1a: sub rbx, r10
    rbx = t108;

    // 0x1428d6b3a: mov r15, r12
    r15 = v5283;

    // 0x1428d6b3d: mov rdx, r12
    rdx = v5283;

    // 0x1428d6b40: xor r15, r14
    r15 = v5409;

    // 0x1428d6b47: mov rcx, r15
    rcx = v5422;

    // 0x1428d6b4e: mov r12, r15
    r12 = v5422;

    // 0x1428d6b79: mov r12, r14
    r12 = v5493;

    // 0x1428d6b86: xor rdx, r14
    rdx = v5497;

    // 0x1428d6b8d: mov rcx, rdx
    rcx = v5506;

    // 0x1428d6b94: mov rax, rdx
    rax = v5506;

    // 0x1428d6bb3: mov rcx, rax
    rcx = v5555;

    // 0x1428d6bb6: sub rcx, r9
    rcx = t109;

    // 0x1428d6bb9: sub rcx, r11
    rcx = t110;

    // 0x1428d6bbc: sub rcx, rsi
    rcx = t111;

    // 0x1428d6bbf: sub rcx, rbx
    rcx = v5591;

    // 0x1428d6bcc: add rax, rcx
    rax = t112;

    // 0x1428d6bcf: add r10, qword ptr [rbp - 0x90]
    r10 = t113;

    // 0x1428d6bd6: add r10, rbx
    r10 = v5617;

    // 0x1428d6be3: add rcx, r10
    rcx = t114;

    // 0x1428d6bea: mov r11, r12
    r11 = v5537;

    // 0x1428d6bed: add rcx, rax
    rcx = v5635;

    // 0x1428d6bf4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3912;

    // 0x1428d6bf8: mov r8, qword ptr [rbp - 0x30]
    r8 = v3360;

    // 0x1428d6bfc: sub r8, rbx
    r8 = v5670;

    // 0x1428d6bff: mov rax, qword ptr [rbp - 0x80]
    rax = v4578;

    // 0x1428d6c03: or rax, qword ptr [rbp - 0x78]
    rax = t115;

    // 0x1428d6c07: mov r10, qword ptr [rbp - 0x70]
    r10 = v4905;

    // 0x1428d6c0b: or rax, r10
    rax = t116;

    // 0x1428d6c0e: mov rcx, rax
    rcx = v5691;

    // 0x1428d6c11: mov r14, rax
    r14 = v5691;

    // 0x1428d6c1b: imul rcx, r8
    rcx = t117;

    // 0x1428d6c44: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3373;

    // 0x1428d6c4b: lea rax, [rcx + rbx]
    rax = v5713;

    // 0x1428d6c4f: sub rsi, rax
    rsi = t118;

    // 0x1428d6c52: mov r15, qword ptr [rbp - 0x18]
    r15 = v5116;

    // 0x1428d6c56: imul rsi, r15
    rsi = v5769;

    // 0x1428d6c5a: add rax, rsi
    rax = t119;

    // 0x1428d6c5d: add rsi, rcx
    rsi = t120;

    // 0x1428d6c63: mov r9, r13
    r9 = v4060;

    // 0x1428d6c6c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3665;

    // 0x1428d6c73: mov rdx, r12
    rdx = v5818;

    // 0x1428d6c79: neg rsi
    rsi = t121;

    // 0x1428d6c7c: mov rcx, rsi
    rcx = v5829;

    // 0x1428d6c7f: sub rcx, rbx
    rcx = v5837;

    // 0x1428d6c82: add rcx, rdx
    rcx = v5839;

    // 0x1428d6c85: mov r13, qword ptr [rbp - 0x20]
    r13 = v5081;

    // 0x1428d6c89: imul rcx, r13
    rcx = v5847;

    // 0x1428d6c8d: add rax, rcx
    rax = t122;

    // 0x1428d6c90: sub rsi, rcx
    rsi = t123;

    // 0x1428d6c93: mov rcx, rsi
    rcx = v5869;

    // 0x1428d6c96: add rsi, r8
    rsi = t124;

    // 0x1428d6c99: mov rbx, qword ptr [rbp - 8]
    rbx = v5383;

    // 0x1428d6ca1: add rax, rcx
    rax = v5861;

    // 0x1428d6ca4: sub rsi, rcx
    rsi = v5879;

    // 0x1428d6cbb: mov rdx, rdi
    rdx = v5758;

    // 0x1428d6cc1: add rsi, rax
    rsi = v5893;

    // 0x1428d6ccb: mov rax, r14
    rax = v5700;

    // 0x1428d6cce: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3569;

    // 0x1428d6cd2: imul rax, rdi
    rax = t125;

    // 0x1428d6cd6: sub rdx, rax
    rdx = t126;

    // 0x1428d6cd9: mov r8, qword ptr [rbp - 0x40]
    r8 = v3588;

    // 0x1428d6cdd: sub r8, rax
    r8 = t127;

    // 0x1428d6ce0: sub rdi, rax
    rdi = t128;

    // 0x1428d6ce3: add rax, qword ptr [rbp - 0x48]
    rax = t129;

    // 0x1428d6ce7: mov r14, r15
    r14 = v5777;

    // 0x1428d6cea: imul rdx, r15
    rdx = v5974;

    // 0x1428d6cee: sub r8, rdx
    r8 = t130;

    // 0x1428d6cf1: sub rdi, rdx
    rdi = t131;

    // 0x1428d6cf4: add rax, rdx
    rax = t132;

    // 0x1428d6cf7: imul r8, r13
    r8 = v6014;

    // 0x1428d6cfb: mov rdx, rdi
    rdx = v6022;

    // 0x1428d6cfe: sub rdx, r8
    rdx = t133;

    // 0x1428d6d01: add rax, r8
    rax = t134;

    // 0x1428d6d0e: add rdi, rax
    rdi = t135;

    // 0x1428d6d11: or r11, rbx
    r11 = v5887;

    // 0x1428d6d1c: add rdi, rdx
    rdi = v6062;

    // 0x1428d6d23: mov rax, r9
    rax = v5801;

    // 0x1428d6d30: mov rax, qword ptr [rbp - 0xb0]
    rax = v3633;

    // 0x1428d6d37: or rax, r15
    rax = v6117;

    // 0x1428d6d3a: or rax, r14
    rax = v6008;

    // 0x1428d6d3d: or rax, r10
    rax = t136;

    // 0x1428d6d40: or rax, r11
    rax = v6140;

    // 0x1428d6d43: or rax, r13
    rax = t137;

    // 0x1428d6d46: mov rdi, rax
    rdi = v6154;

    // 0x1428d6d53: imul rax, rdi
    rax = t138;

    // 0x1428d6d61: add rcx, rax
    rcx = t139;

    // 0x1428d6d67: mov r13, qword ptr [rbp - 0x60]
    r13 = v3386;

    // 0x1428d6d6b: or eax, r13d
    rax = t140;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    r11 = t141;

    // 0x1428d6d72: mov r8, r13
    r8 = v6181;

    // 0x1428d6d75: mov edi, r11d
    rdi = t141;

    // 0x1428d6d7b: imul rcx, qword ptr [rbp - 0x58]
    rcx = t142;

    // 0x1428d6d84: mov r13, qword ptr [rbp - 0x50]
    r13 = v3912;

    // 0x1428d6d88: mov rax, qword ptr [rbp - 0x68]
    rax = v3403;

    // 0x1428d6d8c: sub r13, rax
    r13 = t143;

    // 0x1428d6d8f: imul r13, r14
    r13 = v6225;

    // 0x1428d6d93: add rax, r13
    rax = t144;

    // 0x1428d6da4: and edi, edx
    rdi = t145;

    // 0x1428d6da9: mov rax, r8
    rax = v6194;

    // 0x1428d6dac: mov rcx, r8
    rcx = v6194;

    // 0x1428d6daf: shr rax, 0x16
    rax = t146;

    // 0x1428d6db3: mov r14, r12
    r14 = v5818;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    r8 = t147;

    // 0x1428d6dc4: or r14d, eax
    r14 = t148;

    // 0x1428d6dcc: seta r9b
    r9 = t149;

    // 0x1428d6dd5: seta bl
    rbx = t150;

    // 0x1428d6dd8: add r8d, r9d
    r8 = t151;

    // 0x1428d6ddb: mov edi, r8d
    rdi = t151;

    // 0x1428d6dde: and edi, edx
    rdi = t152;

    // 0x1428d6de0: sub r8d, r14d
    r8 = t153;

    // 0x1428d6de3: sub r8d, ebx
    r8 = t154;

    // 0x1428d6de6: and edx, r8d
    rdx = t155;

    // 0x1428d6de9: shl r8, 0x16
    r8 = t156;

    // 0x1428d6ded: or r11, r8
    r11 = v6401;

    // 0x1428d6df0: shr rcx, 0x2c
    rcx = t157;

    // 0x1428d6dff: or r8d, ecx
    r8 = t158;

    // 0x1428d6e07: seta cl
    rcx = t159;

    // 0x1428d6e0a: add eax, r9d
    rax = t160;

    // 0x1428d6e15: sete r10b
    r10 = t161;

    // 0x1428d6e19: and r10d, r9d
    r10 = t162;

    // 0x1428d6e1c: or r10d, ecx
    r10 = t163;

    // 0x1428d6e23: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x1428d6e2a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5649;

    // 0x1428d6e35: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6092;

    // 0x1428d6e3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6206;

    // 0x1428d6e45: mov rsi, rcx
    rsi = v6523;

    // 0x1428d6e48: seta al
    rax = t164;

    // 0x1428d6e4b: add r14d, ebx
    r14 = t165;

    // 0x1428d6e4e: neg r14d
    r14 = t166;

    // 0x1428d6e5a: sete cl
    rcx = t167;

    // 0x1428d6e5d: and ecx, ebx
    rcx = t168;

    // 0x1428d6e5f: or ecx, eax
    rcx = t169;

    // 0x1428d6e61: add ecx, r8d
    rcx = t170;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    r12 = t171;

    // 0x1428d6e68: add r12d, r10d
    r12 = t172;

    // 0x1428d6e6b: sub r12d, ecx
    r12 = t173;

    // 0x1428d6e78: and rax, r11
    rax = t174;

    // 0x1428d6e7b: shl r12, 0x2c
    r12 = t175;

    // 0x1428d6e7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6237;

    // 0x1428d6e83: sub rax, rdx
    rax = t176;

    // 0x1428d6e86: add rax, r12
    rax = t177;

    // 0x1428d6e89: mov r9, qword ptr [rbp - 0x20]
    r9 = v5081;

    // 0x1428d6e8d: imul rax, r9
    rax = v6691;

    // 0x1428d6e91: add rdx, rax
    rdx = t178;

    // 0x1428d6e94: mov rcx, rdx
    rcx = v6705;

    // 0x1428d6e97: add rax, r13
    rax = t179;

    // 0x1428d6e9a: neg rax
    rax = t180;

    // 0x1428d6e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6070;

    // 0x1428d6ea5: add rax, rcx
    rax = v6713;

    // 0x1428d6eaf: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x1428d6eb6: mov rax, r8
    rax = v6756;

    // 0x1428d6ecd: mov rax, rdx
    rax = v6731;

    // 0x1428d6ed0: or rax, qword ptr [rbp - 0xe0]
    rax = v3297;

    // 0x1428d6ed7: or r15, r9
    r15 = v6699;

    // 0x1428d6eda: or r15, rax
    r15 = v6787;

    // 0x1428d6edd: mov rdx, rax
    rdx = v6780;

    // 0x1428d6ee0: imul r15, rcx
    r15 = v6770;

    // 0x1428d6eef: mov r12, rsi
    r12 = v6575;

    // 0x1428d6ef2: mov rax, qword ptr [rbp - 0x108]
    rax = v3086;

    // 0x1428d6ef9: or rax, qword ptr [rbp - 0x100]
    rax = v3190;

    // 0x1428d6f00: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2977;

    // 0x1428d6f07: or rcx, rax
    rcx = v6830;

    // 0x1428d6f0a: or rcx, rdx
    rcx = v6801;

    // 0x1428d6f0d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3416;

    // 0x1428d6f14: mov rax, rdi
    rax = v6853;

    // 0x1428d6f17: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3446;

    // 0x1428d6f1e: sub rax, rdx
    rax = v6855;

    // 0x1428d6f25: add rcx, rdx
    rcx = v6857;

    // 0x1428d6f2f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3429;

    // 0x1428d6f36: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3373;

    // 0x1428d6f3a: sub rdx, rsi
    rdx = t181;

    // 0x1428d6f3d: mov rax, qword ptr [rbp - 0x98]
    rax = v5691;

    // 0x1428d6f44: imul rax, rdx
    rax = t182;

    // 0x1428d6f48: add rsi, rax
    rsi = t183;

    // 0x1428d6f4b: mov rcx, rdi
    rcx = v6853;

    // 0x1428d6f4e: sub rcx, rsi
    rcx = t184;

    // 0x1428d6f51: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5116;

    // 0x1428d6f55: imul rcx, rbx
    rcx = v6918;

    // 0x1428d6f59: add rax, rcx
    rax = t185;

    // 0x1428d6f5c: sub rdx, rax
    rdx = t186;

    // 0x1428d6f5f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3912;

    // 0x1428d6f63: sub rdi, rsi
    rdi = t187;

    // 0x1428d6f66: sub rdi, rcx
    rdi = t188;

    // 0x1428d6f69: mov rax, r8
    rax = v6756;

    // 0x1428d6f6c: sub rax, rsi
    rax = t187;

    // 0x1428d6f6f: sub rax, rcx
    rax = t189;

    // 0x1428d6f72: add rcx, rsi
    rcx = t190;

    // 0x1428d6f75: imul rdi, r9
    rdi = v6958;

    // 0x1428d6f79: sub rax, rdi
    rax = t191;

    // 0x1428d6f7c: sub rdx, rdi
    rdx = t192;

    // 0x1428d6f7f: add rcx, rdi
    rcx = t193;

    // 0x1428d6f82: mov r10, qword ptr [rbp - 8]
    r10 = v5383;

    // 0x1428d6f8a: sub rdx, rax
    rdx = v7004;

    // 0x1428d6f8d: add rcx, rax
    rcx = v7012;

    // 0x1428d6f90: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5647;

    // 0x1428d6f9b: add rcx, rdx
    rcx = v7034;

    // 0x1428d6fa6: mov rax, qword ptr [rbp - 0xc8]
    rax = v4461;

    // 0x1428d6fad: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5555;

    // 0x1428d6fb1: sub rdx, rax
    rdx = t194;

    // 0x1428d6fb4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3347;

    // 0x1428d6fbb: add rax, rsi
    rax = t195;

    // 0x1428d6fc8: sub rcx, rax
    rcx = t196;

    // 0x1428d6fcb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4861;

    // 0x1428d6fcf: imul rcx, rdi
    rcx = v7091;

    // 0x1428d6fd3: sub rdx, rcx
    rdx = t197;

    // 0x1428d6fd6: mov r8, rdx
    r8 = v7105;

    // 0x1428d6fe3: add rdx, r8
    rdx = t198;

    // 0x1428d6fe6: add rcx, rax
    rcx = t199;

    // 0x1428d6ff3: add rax, rcx
    rax = t200;

    // 0x1428d6ffa: add rax, rdx
    rax = v7135;

    // 0x1428d7024: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4578;

    // 0x1428d7028: imul rax, rcx
    rax = t201;

    // 0x1428d7036: imul rdx, rcx
    rdx = t202;

    // 0x1428d7044: add rcx, rdx
    rcx = t203;

    // 0x1428d7047: imul rcx, rdi
    rcx = v7203;

    // 0x1428d704b: sub rdx, rcx
    rdx = t204;

    // 0x1428d7058: add rsi, rdx
    rsi = t205;

    // 0x1428d705b: imul rsi, qword ptr [rbp - 0x70]
    rsi = t206;

    // 0x1428d7060: sub rdx, rsi
    rdx = t207;

    // 0x1428d706d: add rdi, rdx
    rdi = t208;

    // 0x1428d7070: imul rdi, rbx
    rdi = v7247;

    // 0x1428d7074: sub rdx, rdi
    rdx = t209;

    // 0x1428d7081: add r8, rdx
    r8 = t210;

    // 0x1428d7084: imul r8, r9
    r8 = v7269;

    // 0x1428d7088: sub rdx, r8
    rdx = t211;

    // 0x1428d7095: add r9, rdx
    r9 = t212;

    // 0x1428d709c: sub rdx, r9
    rdx = v7281;

    // 0x1428d70a9: add r10, rdx
    r10 = t213;

    // 0x1428d70b0: add rax, qword ptr [rbp - 0xd8]
    rax = t214;

    // 0x1428d70b7: add rax, rcx
    rax = t215;

    // 0x1428d70ba: add rax, rsi
    rax = t216;

    // 0x1428d70bd: add rax, rdi
    rax = t217;

    // 0x1428d70c0: add rax, r8
    rax = t218;

    // 0x1428d70c3: add rax, r9
    rax = v7357;

    // 0x1428d70c6: add rax, r10
    rax = v7365;

    // 0x1428d70d3: add rcx, rax
    rcx = t219;

    // 0x1428d70d6: add rcx, qword ptr [rbp - 0x10]
    rcx = t220;

    // 0x1428d70e1: pop rbp
    rbp = v2057;

    // 0x1403f0848: mov rsp, r12
    rsp = v6826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6549;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6562;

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
    r9 = v6737;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6807;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6871;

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
    rdx = v7048;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7431;

    // 0x14014ff7b: mov rax, rcx
    rax = v7425;

    // 0x14014ff88: mov r10, rsi
    r10 = v7559;

    // 0x14014ff8b: imul r10, r8
    r10 = t221;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7567;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t222;

    // 0x14014ff96: mov rcx, r10
    rcx = v7567;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t223;

    // 0x14014ff9d: shr rbx, cl
    rbx = t224;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7481;

    // 0x14014ffa3: xor rbx, r10
    rbx = t225;

    // 0x14014ffa6: imul rbx, r8
    rbx = t226;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t227;

    // 0x14014ffad: shl rax, 0x30
    rax = t228;

    // 0x14014ffb1: or rax, r9
    rax = t229;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t230;

    // 0x14014ffc9: neg rcx
    rcx = t231;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t232;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t233;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t234;

    // 0x14014fff8: imul rdx, rbx
    rdx = t235;

    // 0x140150003: sub r9, rdx
    r9 = t236;

    // 0x140150006: mov rdx, rax
    rdx = v7623;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140481a08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e1455: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e1466: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d6261: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d627c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1428d6329: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2977;

    // 0x1428d633d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x1428d6363: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x1428d6379: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3086;

    // 0x1428d63c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d63ca: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3190;

    // 0x1428d63eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe74592e41889226c;

    // 0x1428d63f4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3235;

    // 0x1428d6404: cmp r9, rax
    *(bytes<0>*)<sym> = 0x142f0a5733e19a1c;

    // 0x1428d640a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3267;

    // 0x1428d641a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x142f0a5733e19a1b;

    // 0x1428d6423: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3297;

    // 0x1428d644c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0x8b;
    *(uint8_t*)0x7fff001feda4 = 0x22;
    *(uint8_t*)0x7fff001feda3 = 0xf3;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xe5;
    *(uint64_t*)0x7fff001feda0 = v3347;

    // 0x1428d6458: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x1428d6461: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3373;

    // 0x1428d646a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t328;
    *(uint8_t*)0x7fff001fedd6 = t329;
    *(uint8_t*)0x7fff001fedd5 = t330;
    *(uint8_t*)0x7fff001fedd4 = t331;
    *(uint8_t*)0x7fff001fedd3 = t332;
    *(uint8_t*)0x7fff001fedd2 = t333;
    *(uint8_t*)0x7fff001fedd1 = t334;
    *(uint64_t*)0x7fff001fedd0 = v3386;

    // 0x1428d6486: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t335;
    *(uint8_t*)0x7fff001fedce = t336;
    *(uint8_t*)0x7fff001fedcd = t337;
    *(uint8_t*)0x7fff001fedcc = t338;
    *(uint8_t*)0x7fff001fedcb = t339;
    *(uint8_t*)0x7fff001fedca = t340;
    *(uint8_t*)0x7fff001fedc9 = t341;
    *(uint64_t*)0x7fff001fedc8 = v3403;

    // 0x1428d6492: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t342;
    *(uint8_t*)0x7fff001fed46 = t343;
    *(uint8_t*)0x7fff001fed45 = t344;
    *(uint8_t*)0x7fff001fed44 = t345;
    *(uint8_t*)0x7fff001fed43 = t346;
    *(uint8_t*)0x7fff001fed42 = t347;
    *(uint8_t*)0x7fff001fed41 = t348;
    *(uint64_t*)0x7fff001fed40 = v3416;

    // 0x1428d64a1: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t349;
    *(uint8_t*)0x7fff001fed3e = t350;
    *(uint8_t*)0x7fff001fed3d = t351;
    *(uint8_t*)0x7fff001fed3c = t352;
    *(uint8_t*)0x7fff001fed3b = t353;
    *(uint8_t*)0x7fff001fed3a = t354;
    *(uint8_t*)0x7fff001fed39 = t355;
    *(uint64_t*)0x7fff001fed38 = v3429;

    // 0x1428d64b9: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3446;

    // 0x1428d6501: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3529;

    // 0x1428d6512: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x3;
    *(uint8_t*)0x7fff001fed76 = 0x18;
    *(uint8_t*)0x7fff001fed75 = 0x1b;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0xe7;
    *(uint8_t*)0x7fff001fed71 = 0xf1;
    *(uint64_t*)0x7fff001fed70 = v3550;

    // 0x1428d651c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v3569;

    // 0x1428d6523: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3588;

    // 0x1428d6541: cmp r9, r10
    *(bytes<0>*)<sym> = 0x7b44c43b58404d47;

    // 0x1428d6548: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3633;

    // 0x1428d655c: cmp r9, r15
    *(bytes<0>*)<sym> = 0x7b44c43b58404d48;

    // 0x1428d6567: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3665;

    // 0x1428d6597: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3401;

    // 0x1428d65b4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1428d65e2: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3207;

    // 0x1428d6634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x1428d6743: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4204;

    // 0x1428d681a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v4461;

    // 0x1428d686f: cmp r12, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x1428d687c: and r8d, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1428d687f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t379;
    *(uint8_t*)0x7fff001fedb6 = t380;
    *(uint8_t*)0x7fff001fedb5 = t381;
    *(uint8_t*)0x7fff001fedb4 = t382;
    *(uint8_t*)0x7fff001fedb3 = t383;
    *(uint8_t*)0x7fff001fedb2 = t384;
    *(uint8_t*)0x7fff001fedb1 = t385;
    *(uint64_t*)0x7fff001fedb0 = v4578;

    // 0x1428d6970: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4861;

    // 0x1428d6990: and ecx, r11d
    *(bytes<0>*)<sym> = t386;

    // 0x1428d6996: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t387;
    *(uint8_t*)0x7fff001fedc6 = t388;
    *(uint8_t*)0x7fff001fedc5 = t389;
    *(uint8_t*)0x7fff001fedc4 = t390;
    *(uint8_t*)0x7fff001fedc3 = t391;
    *(uint8_t*)0x7fff001fedc2 = t392;
    *(uint8_t*)0x7fff001fedc1 = t393;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1428d6a1b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5081;

    // 0x1428d6a32: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5116;

    // 0x1428d6b21: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5383;

    // 0x1428d6b72: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb9ce4f775ad618ac;

    // 0x1428d6baf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xee;
    *(uint8_t*)0x7fff001fee0e = 0x46;
    *(uint8_t*)0x7fff001fee0d = 0x93;
    *(uint8_t*)0x7fff001fee0c = 0x29;
    *(uint8_t*)0x7fff001fee0b = 0x6e;
    *(uint8_t*)0x7fff001fee0a = 0x77;
    *(uint8_t*)0x7fff001fee09 = 0x53;
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1428d6bf0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v5649;

    // 0x1428d6c14: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t401;
    *(uint8_t*)0x7fff001fed9e = t402;
    *(uint8_t*)0x7fff001fed9d = t403;
    *(uint8_t*)0x7fff001fed9c = t404;
    *(uint8_t*)0x7fff001fed9b = t405;
    *(uint8_t*)0x7fff001fed9a = t406;
    *(uint8_t*)0x7fff001fed99 = t407;
    *(uint64_t*)0x7fff001fed98 = v5691;

    // 0x1428d6c2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x70;
    *(uint8_t*)0x7fff001fed8c = 0x58;
    *(uint8_t*)0x7fff001fed8b = 0xd1;
    *(uint8_t*)0x7fff001fed8a = 0xb3;
    *(uint8_t*)0x7fff001fed89 = 0xd0;
    *(uint64_t*)0x7fff001fed88 = v5719;

    // 0x1428d6c40: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v5739;

    // 0x1428d6cab: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5647;

    // 0x1428d6d18: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6070;

    // 0x1428d6d1f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v6092;

    // 0x1428d6d6b: or eax, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x1428d6d6e: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t415;

    // 0x1428d6d80: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t416;
    *(uint8_t*)0x7fff001fedfe = t417;
    *(uint8_t*)0x7fff001fedfd = t418;
    *(uint8_t*)0x7fff001fedfc = t419;
    *(uint8_t*)0x7fff001fedfb = t420;
    *(uint8_t*)0x7fff001fedfa = t421;
    *(uint8_t*)0x7fff001fedf9 = t422;
    *(uint64_t*)0x7fff001fedf8 = v6206;

    // 0x1428d6d96: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t423;
    *(uint8_t*)0x7fff001fedce = t424;
    *(uint8_t*)0x7fff001fedcd = t425;
    *(uint8_t*)0x7fff001fedcc = t426;
    *(uint8_t*)0x7fff001fedcb = t427;
    *(uint8_t*)0x7fff001fedca = t428;
    *(uint8_t*)0x7fff001fedc9 = t429;
    *(uint64_t*)0x7fff001fedc8 = v6237;

    // 0x1428d6da4: and edi, edx
    *(bytes<0>*)<sym> = t430;

    // 0x1428d6dc0: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t431;

    // 0x1428d6dc4: or r14d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1428d6dca: cmp ebx, edi
    *(bytes<0>*)<sym> = t432;

    // 0x1428d6dd2: cmp r11d, edi
    *(bytes<0>*)<sym> = t432;

    // 0x1428d6dd8: add r8d, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x1428d6dde: and edi, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1428d6de0: sub r8d, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x1428d6de3: sub r8d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x1428d6de6: and edx, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x1428d6df4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t438;
    *(uint8_t*)0x7fff001fedd6 = t439;
    *(uint8_t*)0x7fff001fedd5 = t440;
    *(uint8_t*)0x7fff001fedd4 = t441;
    *(uint8_t*)0x7fff001fedd3 = t442;
    *(uint8_t*)0x7fff001fedd2 = t443;
    *(uint8_t*)0x7fff001fedd1 = t444;
    *(uint64_t*)0x7fff001fedd0 = v6415;

    // 0x1428d6dff: or r8d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1428d6e04: cmp r10d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1428d6e0a: add eax, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1428d6e10: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t448;

    // 0x1428d6e19: and r10d, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x1428d6e1c: or r10d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1428d6e21: cmp edx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1428d6e2e: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v6525;

    // 0x1428d6e31: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v5950;

    // 0x1428d6e39: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v6549;

    // 0x1428d6e41: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t473;
    *(uint8_t*)0x7fff001fee8e = t474;
    *(uint8_t*)0x7fff001fee8d = t475;
    *(uint8_t*)0x7fff001fee8c = t476;
    *(uint8_t*)0x7fff001fee8b = t477;
    *(uint8_t*)0x7fff001fee8a = t478;
    *(uint8_t*)0x7fff001fee89 = t479;
    *(uint64_t*)0x7fff001fee88 = v6562;

    // 0x1428d6e4b: add r14d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x1428d6e4e: neg r14d
    *(bytes<0>*)<sym> = t481;

    // 0x1428d6e53: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t482;

    // 0x1428d6e5d: and ecx, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1428d6e5f: or ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1428d6e61: add ecx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x1428d6e64: add r12d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t445;

    // 0x1428d6e68: add r12d, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x1428d6e6b: sub r12d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1428d6ea8: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v6737;

    // 0x1428d6ee8: mov qword ptr [rsi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6807;

    // 0x1428d6f28: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6871;

    // 0x1428d6f9e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v7048;

    // 0x1428d6ffd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v7147;

    // 0x1428d7012: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7168;

    // 0x1403f084b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1403f0850;

    // 0x1403f0858: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1403f085c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v7437;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v7445;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v7477;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v7475;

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
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;
```
