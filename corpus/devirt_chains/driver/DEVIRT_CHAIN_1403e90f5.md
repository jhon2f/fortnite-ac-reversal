# Devirtualized pseudocode — chain driver_1403e90f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e90f5` |
| seed | `0xf9953da7de140369` |
| insns_emulated | `4000` |
| expected_insns | `1477` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0a055692017224a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1411 |
| raw mem_writes | 6472 |
| stmts after lifting | 3115 |
| constant-only writes before fold | 1599 |
| constant-only writes after fold  | 1599 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1093 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x50ca87fe36ac79d9
   rdx = 0x0
   r12 = 0x8cdb2407f6bb0710
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc0a055692017224c
```

## CSE common sub-expressions

```
    t1 = (v4111 ^ v4107)
    t2 = (v4113 * v4107)
    t3 = (v4124 >> 0x3c)
    t4 = (v4133 >> 0x20)
    t5 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
    t6 = (v4142 ^ v4120)
    t7 = (v4158 ^ v4156)
    t8 = (v4160 * v4156)
    t9 = (v4171 >> 0x3c)
   t10 = (v4180 >> 0x20)
   t11 = (v4182 >> (zext<64>(extract<7:0>(v4173)) & 0x3f))
   t12 = (v4149 * v4107)
   t13 = (v4189 ^ v4167)
   t14 = (v4200 * v4156)
   t15 = (v4196 ^ v4207)
   t16 = (v4222 ^ v4218)
   t17 = (v4224 * v4218)
   t18 = (v4235 >> 0x3c)
   t19 = (v4244 >> 0x20)
   t20 = (v4246 >> (zext<64>(extract<7:0>(v4237)) & 0x3f))
   t21 = (v4260 + v4211)
   t22 = (v4253 ^ v4231)
   t23 = (v4270 * v4218)
   t24 = (v4277 ^ v4207)
   t25 = concat(0x84593cdb0ede91, ((v4296 == 1) ? 0x1 : 0x0))
   t26 = (v4306 ^ v4304)
   t27 = (v4308 * v4304)
   t28 = (v4319 >> 0x3c)
   t29 = (v4328 >> 0x20)
   t30 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t31 = (v4337 ^ v4315)
   t32 = (v4344 * v4304)
   t33 = (v4351 ^ v4207)
   t34 = concat(0x0, ((v4377 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4381)
   t36 = (v4393 ^ v4391)
   t37 = (v4395 * v4391)
   t38 = (v4406 >> 0x3c)
   t39 = (v4415 >> 0x20)
   t40 = (v4417 >> (zext<64>(extract<7:0>(v4408)) & 0x3f))
   t41 = (v4424 ^ v4402)
   t42 = (v4431 * v4391)
   t43 = (v4438 ^ v4207)
   t44 = concat(extract<63:8>(v4449), (((v4377 == 1) ? 0x1 : 0x0) & ((v4296 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v4473 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4477)
   t47 = (v4491 ^ v4487)
   t48 = (v4493 * v4487)
   t49 = (v4504 >> 0x3c)
   t50 = (v4513 >> 0x20)
   t51 = (v4515 >> (zext<64>(extract<7:0>(v4506)) & 0x3f))
   t52 = (v4531 ^ v4529)
   t53 = (v4533 * v4529)
   t54 = (v4544 >> 0x3c)
   t55 = (v4553 >> 0x20)
   t56 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
   t57 = (v4522 ^ v4500)
   t58 = (v4569 * v4487)
   t59 = (v4562 ^ v4540)
   t60 = (v4580 * v4529)
   t61 = (v4587 ^ v4576)
   t62 = (v4598 ^ v4591)
   t63 = (v4609 ^ v4607)
   t64 = (v4611 * v4607)
   t65 = (v4622 >> 0x3c)
   t66 = (v4631 >> 0x20)
   t67 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t68 = (v4640 ^ v4618)
   t69 = (v4647 * v4607)
   t70 = (v4654 ^ v4576)
   t71 = (v4665 ^ v4658)
   t72 = (v4676 ^ v4674)
   t73 = (v4678 * v4674)
   t74 = (v4689 >> 0x3c)
   t75 = (v4698 >> 0x20)
   t76 = (v4700 >> (zext<64>(extract<7:0>(v4691)) & 0x3f))
   t77 = (v4667 | v4600)
   t78 = (v4707 ^ v4685)
   t79 = (v4721 * v4674)
   t80 = (v4728 ^ v4576)
   t81 = (v4739 ^ v4732)
   t82 = zext<?>(v4749)
   t83 = zext<?>(v4752)
   t84 = (v4262 * v4753)
   t85 = (v4797 - v4771)
   t86 = (v4741 | v4714)
   t87 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4838)
   t89 = zext<?>(v4841)
   t90 = (v4865 * v4858)
   t91 = (v4873 ^ v4871)
   t92 = (v4875 * v4871)
   t93 = (v4886 >> 0x3c)
   t94 = (v4895 >> 0x20)
   t95 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t96 = (v4911 + v4867)
   t97 = (v4913 * v4489)
   t98 = (v4904 ^ v4882)
   t99 = (v4925 * v4871)
  t100 = (v4932 ^ v4576)
  t101 = (v4936 - v4771)
  t102 = (v4943 - v4807)
  t103 = (v4959 + v4951)
  t104 = (v4771 + v2792)
  t105 = (v4969 + v4807)
  t106 = (v4985 + v4977)
  t107 = (v4961 * v4842)
  t108 = (v4987 + v4995)
  t109 = (v5016 | v4753)
  t110 = (v5018 | v4842)
  t111 = (v5034 - v5032)
  t112 = (v5036 * v5025)
  t113 = (v5044 + v5032)
  t114 = (v5032 - v5009)
  t115 = (v5064 + v5056)
  t116 = (v5066 * v5025)
  t117 = (v5076 + v5084)
  t118 = (v5131 - v5133)
  t119 = (v5135 * v5025)
  t120 = (v5143 + v5133)
  t121 = (v5179 * v5025)
  t122 = (v5199 + v5207)
  t123 = (v5232 + v3004)
  t124 = (v5240 * v5025)
  t125 = (v5248 + v3984)
  t126 = zext<?>(v5311)
  t127 = concat(extract<63:8>(v5312), (((v4473 == 1) ? 0x1 : 0x0) & ((v4296 == 1) ? 0x1 : 0x0)))
  t128 = zext<?>(v5322)
  t129 = zext<?>(v5325)
  t130 = zext<?>(v5328)
  t131 = zext<?>(v5336)
  t132 = zext<?>(v5344)
  t133 = zext<?>(v5352)
  t134 = (v5284 * v5353)
  t135 = (v5364 + v3728)
  t136 = (v3747 + zext<?>(v5370))
  t137 = (v5549 * v5551)
  t138 = (v5557 * v5551)
  t139 = (v5563 + v5559)
  t140 = (v5559 - v5573)
  t141 = (v5585 + v5577)
  t142 = (v5587 * v4842)
  t143 = (v5553 + v5481)
  t144 = (v5599 + v5573)
  t145 = (v5607 + v5595)
  t146 = (v5615 + v4999)
  t147 = (v5631 + v5623)
  t148 = (v5793 - v5691)
  t149 = (v5805 - v5697)
  t150 = (v5815 + v5807)
  t151 = (v5697 + v5691)
  t152 = (v5847 * v5678)
  t153 = (v6107 - v6027)
  t154 = (v6109 + v6100)
  t155 = (v6125 + v6117)
  t156 = (v5797 - v6170)
  t157 = (v6170 + v5691)
  t158 = (v5691 - v5936)
  t159 = (v6241 + v6223)
  t160 = (v6249 - v6139)
  t161 = (v6273 + v6265)
  t162 = (v6205 - v6332)
  t163 = (v6344 + v6336)
  t164 = (v6213 + v6332)
  t165 = (v7372 ^ v7368)
  t166 = (v7374 * v7368)
  t167 = (v7385 >> 0x3c)
  t168 = (v7394 >> 0x20)
  t169 = (v7396 >> (zext<64>(extract<7:0>(v7387)) & 0x3f))
  t170 = (v7412 ^ v7410)
  t171 = (v7416 * v7410)
  t172 = (v7427 >> 0x3c)
  t173 = (v7436 >> 0x20)
  t174 = (v7438 >> (zext<64>(extract<7:0>(v7429)) & 0x3f))
  t175 = (v7403 ^ v7381)
  t176 = (v7452 * v7368)
  t177 = (v7445 ^ v7423)
  t178 = (v7463 * v7410)
  t179 = (v7459 ^ v7470)
  t180 = (v7481 ^ v7474)
  t181 = (v7505 ^ v7503)
  t182 = (v7507 * v7503)
  t183 = (v7518 >> 0x3c)
  t184 = (v7527 >> 0x20)
  t185 = (v7529 >> (zext<64>(extract<7:0>(v7520)) & 0x3f))
  t186 = (v7536 ^ v7514)
  t187 = (v7543 * v7503)
  t188 = (v7550 ^ v7470)
  t189 = (v7561 ^ v7554)
  t190 = (v7585 ^ v7583)
  t191 = (v7587 * v7583)
  t192 = (v7598 >> 0x3c)
  t193 = (v7607 >> 0x20)
  t194 = (v7609 >> (zext<64>(extract<7:0>(v7600)) & 0x3f))
  t195 = (v7616 ^ v7594)
  t196 = (v7623 * v7583)
  t197 = (v7630 ^ v7470)
  t198 = (v7641 ^ v7634)
  t199 = (v7703 | v7490)
  t200 = (v7705 | v7650)
  t201 = concat(0x0, ((v7724 == 1) ? 0x1 : 0x0))
  t202 = (v7732 ^ v7730)
  t203 = (v7734 * v7730)
  t204 = (v7745 >> 0x3c)
  t205 = (v7754 >> 0x20)
  t206 = (v7756 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
  t207 = zext<?>(v7770)
  t208 = (v7763 ^ v7741)
  t209 = (v7789 * v7730)
  t210 = (v7796 ^ v7470)
  t211 = (v7800 - v7807)
  t212 = (v7823 + v7815)
  t213 = (v7825 * v7771)
  t214 = (v7873 + v7807)
  t215 = (v8045 - v7877)
  t216 = (v8251 - v7877)
  t217 = (v8269 + v8261)
  t218 = (v8489 - v8481)
  t219 = (v8680 - v7877)
  t220 = (v8714 + v8706)
  t221 = (v8481 + v5871)
  t222 = (v8740 + v8732)
  t223 = (v8864 | v7671)
  t224 = (v8947 & v8943)
  t225 = (v8949 + v8949)
  t226 = (v8943 + v8945)
  t227 = (v8964 - v8956)
  t228 = (v8984 & v8982)
  t229 = (v8972 & v8982)
  t230 = (v9000 >> 0x26)
  t231 = (v8945 >> 0x25)
  t232 = zext<?>(v9016)
  t233 = (v8974 & v8982)
  t234 = concat(0x0, (((~(v9042) & ~(v9046)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v9050)
  t236 = zext<?>(v9066)
  t237 = zext<?>(v9075)
  t238 = zext<?>(v9084)
  t239 = (v9085 << 0x26)
  t240 = (v9093 | v9026)
  t241 = (v9107 | v7563)
  t242 = (v9120 - v9100)
  t243 = concat(extract<63:8>(v9051), 0x0)
  t244 = (v9109 | v7483)
  t245 = concat(extract<63:8>(v9139), ((v9144 == 0) ? 0x1 : 0x0))
  t246 = concat(extract<63:8>(v9139), (((v9144 == 0) ? 0x1 : 0x0) & 0xa4))
  t247 = zext<?>(v9163)
  t248 = (v9122 * v9168)
  t249 = (v9175 + v9100)
  t250 = (v9198 - v9100)
  t251 = (v9200 * v9168)
  t252 = (v9208 + v9100)
  t253 = (v9249 * v9256)
  t254 = (v9264 * v9262)
  t255 = (v9266 + v5854)
  t256 = (v9258 * v9278)
  t257 = (v9284 * v9256)
  t258 = (v9256 * v9262)
  t259 = (v9294 + v9280)
  t260 = (v9290 + v9280)
  t261 = (v9466 * v9168)
  t262 = (v9508 * v9497)
  t263 = (v9516 + v9506)
  t264 = (v9548 - v9541)
  t265 = (v9558 + v9550)
  t266 = (v9560 * v9168)
  t267 = (v9570 + v9620)
  t268 = (v9969 & 0xffffffffffffff00)
  t269 = (v9985 * v9978)
  t270 = (v9987 - v9967)
  t271 = (v9978 - v9967)
  t272 = (v10058 * v9168)
  t273 = (v10105 + v5871)
  t274 = (v10221 + v10213)
  t275 = (v10288 * v7771)
  t276 = (v10278 - v10296)
  t277 = (v10300 + v10308)
  t278 = (v10324 + v10316)
  t279 = (v10338 + v10308)
  t280 = (v10366 + v10296)
  t281 = (v10406 + v10398)
  t282 = (v10408 + v9865)
  t283 = zext<?>(v10504)
  t284 = (v10591 * v10589)
  t285 = (v10597 >> 0x20)
  t286 = (v10606 >> 0x3c)
  t287 = (v10599 >> (zext<64>(extract<7:0>(v10608)) & 0x3f))
  t288 = (v10615 ^ v10593)
  t289 = (v10624 * v10589)
  t290 = (v10631 ^ v10585)
  t291 = (v10656 * v10635)
  t292 = -(v10658)
  t293 = (v10674 * v10635)
  t294 = (v10680 ^ v10585)
  t295 = (v10682 ^ v10676)
  t296 = (v10696 * v10635)
  t297 = (v10702 - v10698)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v2805)
  t383 = extract<55:48>(v2805)
  t384 = extract<47:40>(v2805)
  t385 = extract<39:32>(v2805)
  t386 = extract<31:24>(v2805)
  t387 = extract<23:16>(v2805)
  t388 = extract<15:8>(v2805)
  t389 = extract<63:56>(v2902)
  t390 = extract<55:48>(v2902)
  t391 = extract<47:40>(v2902)
  t392 = extract<39:32>(v2902)
  t393 = extract<31:24>(v2902)
  t394 = extract<23:16>(v2902)
  t395 = extract<15:8>(v2902)
  t396 = extract<63:56>(v2948)
  t397 = extract<55:48>(v2948)
  t398 = extract<47:40>(v2948)
  t399 = extract<39:32>(v2948)
  t400 = extract<31:24>(v2948)
  t401 = extract<23:16>(v2948)
  t402 = extract<15:8>(v2948)
  t403 = extract<63:56>(v2974)
  t404 = extract<55:48>(v2974)
  t405 = extract<47:40>(v2974)
  t406 = extract<39:32>(v2974)
  t407 = extract<31:24>(v2974)
  t408 = extract<23:16>(v2974)
  t409 = extract<15:8>(v2974)
  t410 = extract<63:56>(v2991)
  t411 = extract<55:48>(v2991)
  t412 = extract<47:40>(v2991)
  t413 = extract<39:32>(v2991)
  t414 = extract<31:24>(v2991)
  t415 = extract<23:16>(v2991)
  t416 = extract<15:8>(v2991)
  t417 = extract<63:56>(v3004)
  t418 = extract<55:48>(v3004)
  t419 = extract<47:40>(v3004)
  t420 = extract<39:32>(v3004)
  t421 = extract<31:24>(v3004)
  t422 = extract<23:16>(v3004)
  t423 = extract<15:8>(v3004)
  t424 = extract<63:56>(v3045)
  t425 = extract<55:48>(v3045)
  t426 = extract<47:40>(v3045)
  t427 = extract<39:32>(v3045)
  t428 = extract<31:24>(v3045)
  t429 = extract<23:16>(v3045)
  t430 = extract<15:8>(v3045)
  t431 = extract<63:56>(v2989)
  t432 = extract<55:48>(v2989)
  t433 = extract<47:40>(v2989)
  t434 = extract<39:32>(v2989)
  t435 = extract<31:24>(v2989)
  t436 = extract<23:16>(v2989)
  t437 = extract<15:8>(v2989)
  t438 = extract<63:56>(v2987)
  t439 = extract<55:48>(v2987)
  t440 = extract<47:40>(v2987)
  t441 = extract<39:32>(v2987)
  t442 = extract<31:24>(v2987)
  t443 = extract<23:16>(v2987)
  t444 = extract<15:8>(v2987)
  t445 = extract<63:56>(v3017)
  t446 = extract<55:48>(v3017)
  t447 = extract<47:40>(v3017)
  t448 = extract<39:32>(v3017)
  t449 = extract<31:24>(v3017)
  t450 = extract<23:16>(v3017)
  t451 = extract<15:8>(v3017)
  t452 = extract<63:56>(v3432)
  t453 = extract<55:48>(v3432)
  t454 = extract<47:40>(v3432)
  t455 = extract<39:32>(v3432)
  t456 = extract<31:24>(v3432)
  t457 = extract<23:16>(v3432)
  t458 = extract<15:8>(v3432)
  t459 = extract<63:56>(v3496)
  t460 = extract<55:48>(v3496)
  t461 = extract<47:40>(v3496)
  t462 = extract<39:32>(v3496)
  t463 = extract<31:24>(v3496)
  t464 = extract<23:16>(v3496)
  t465 = extract<15:8>(v3496)
  t466 = (v4281 - v4288)
  t467 = ((v4296 == 1) ? 0x1 : 0x0)
  t468 = (v4355 - v4362)
  t469 = extract<31:0>(v4379)
  t470 = (v4442 - v4458)
  t471 = extract<31:0>(v4475)
  t472 = ((v4473 == 1) ? 0x1 : 0x0)
  t473 = (((v4377 == 1) ? 0x1 : 0x0) & ((v4296 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v4748)
  t475 = (v4749 & v4477)
  t476 = extract<63:56>(v4753)
  t477 = extract<55:48>(v4753)
  t478 = extract<47:40>(v4753)
  t479 = extract<39:32>(v4753)
  t480 = extract<31:24>(v4752)
  t481 = extract<23:16>(v4752)
  t482 = extract<15:8>(v4752)
  t483 = extract<31:0>(v4829)
  t484 = (v4838 & 0x1)
  t485 = extract<63:56>(v4999)
  t486 = extract<55:48>(v4999)
  t487 = extract<47:40>(v4999)
  t488 = extract<39:32>(v4999)
  t489 = extract<31:24>(v4999)
  t490 = extract<23:16>(v4999)
  t491 = extract<15:8>(v4999)
  t492 = extract<63:56>(v5088)
  t493 = extract<55:48>(v5088)
  t494 = extract<47:40>(v5088)
  t495 = extract<39:32>(v5088)
  t496 = extract<31:24>(v5088)
  t497 = extract<23:16>(v5088)
  t498 = extract<15:8>(v5088)
  t499 = extract<63:56>(v4921)
  t500 = extract<55:48>(v4921)
  t501 = extract<47:40>(v4921)
  t502 = extract<39:32>(v4921)
  t503 = extract<31:24>(v4921)
  t504 = extract<23:16>(v4921)
  t505 = extract<15:8>(v4921)
  t506 = extract<63:56>(v5147)
  t507 = extract<55:48>(v5147)
  t508 = extract<47:40>(v5147)
  t509 = extract<39:32>(v5147)
  t510 = extract<31:24>(v5147)
  t511 = extract<23:16>(v5147)
  t512 = extract<15:8>(v5147)
  t513 = extract<63:56>(v5211)
  t514 = extract<55:48>(v5211)
  t515 = extract<47:40>(v5211)
  t516 = extract<39:32>(v5211)
  t517 = extract<31:24>(v5211)
  t518 = extract<23:16>(v5211)
  t519 = extract<15:8>(v5211)
  t520 = extract<63:56>(v5048)
  t521 = extract<55:48>(v5048)
  t522 = extract<47:40>(v5048)
  t523 = extract<39:32>(v5048)
  t524 = extract<31:24>(v5048)
  t525 = extract<23:16>(v5048)
  t526 = extract<15:8>(v5048)
  t527 = (((v4473 == 1) ? 0x1 : 0x0) & ((v4296 == 1) ? 0x1 : 0x0))
  t528 = zext<?>(v5321)
  t529 = (v5325 & v5322)
  t530 = (extract<31:0>(v4829) | 0xefc297c9)
  t531 = (v5336 & 0x1)
  t532 = (v5344 | v5328)
  t533 = extract<63:56>(v5252)
  t534 = extract<55:48>(v5252)
  t535 = extract<47:40>(v5252)
  t536 = extract<39:32>(v5252)
  t537 = extract<31:24>(v5252)
  t538 = extract<23:16>(v5252)
  t539 = extract<15:8>(v5252)
  t540 = extract<63:56>(v5376)
  t541 = extract<55:48>(v5376)
  t542 = extract<47:40>(v5376)
  t543 = extract<39:32>(v5376)
  t544 = extract<31:24>(v5376)
  t545 = extract<23:16>(v5376)
  t546 = extract<15:8>(v5376)
  t547 = extract<63:56>(v5368)
  t548 = extract<55:48>(v5368)
  t549 = extract<47:40>(v5368)
  t550 = extract<39:32>(v5368)
  t551 = extract<31:24>(v5368)
  t552 = extract<23:16>(v5368)
  t553 = extract<15:8>(v5368)
  t554 = extract<63:56>(v5651)
  t555 = extract<55:48>(v5651)
  t556 = extract<47:40>(v5651)
  t557 = extract<39:32>(v5651)
  t558 = extract<31:24>(v5651)
  t559 = extract<23:16>(v5651)
  t560 = extract<15:8>(v5651)
  t561 = extract<63:56>(v5678)
  t562 = extract<55:48>(v5678)
  t563 = extract<47:40>(v5678)
  t564 = extract<39:32>(v5678)
  t565 = extract<31:24>(v5678)
  t566 = extract<23:16>(v5678)
  t567 = extract<15:8>(v5678)
  t568 = extract<63:56>(v5854)
  t569 = extract<55:48>(v5854)
  t570 = extract<47:40>(v5854)
  t571 = extract<39:32>(v5854)
  t572 = extract<31:24>(v5854)
  t573 = extract<23:16>(v5854)
  t574 = extract<15:8>(v5854)
  t575 = extract<63:56>(v5871)
  t576 = extract<55:48>(v5871)
  t577 = extract<47:40>(v5871)
  t578 = extract<39:32>(v5871)
  t579 = extract<31:24>(v5871)
  t580 = extract<23:16>(v5871)
  t581 = extract<15:8>(v5871)
  t582 = extract<63:56>(v5884)
  t583 = extract<55:48>(v5884)
  t584 = extract<47:40>(v5884)
  t585 = extract<39:32>(v5884)
  t586 = extract<31:24>(v5884)
  t587 = extract<23:16>(v5884)
  t588 = extract<15:8>(v5884)
  t589 = extract<63:56>(v5897)
  t590 = extract<55:48>(v5897)
  t591 = extract<47:40>(v5897)
  t592 = extract<39:32>(v5897)
  t593 = extract<31:24>(v5897)
  t594 = extract<23:16>(v5897)
  t595 = extract<15:8>(v5897)
  t596 = extract<63:56>(v5923)
  t597 = extract<55:48>(v5923)
  t598 = extract<47:40>(v5923)
  t599 = extract<39:32>(v5923)
  t600 = extract<31:24>(v5923)
  t601 = extract<23:16>(v5923)
  t602 = extract<15:8>(v5923)
  t603 = extract<63:56>(v5938)
  t604 = extract<55:48>(v5938)
  t605 = extract<47:40>(v5938)
  t606 = extract<39:32>(v5938)
  t607 = extract<31:24>(v5938)
  t608 = extract<23:16>(v5938)
  t609 = extract<15:8>(v5938)
  t610 = extract<63:56>(v5953)
  t611 = extract<55:48>(v5953)
  t612 = extract<47:40>(v5953)
  t613 = extract<39:32>(v5953)
  t614 = extract<31:24>(v5953)
  t615 = extract<23:16>(v5953)
  t616 = extract<15:8>(v5953)
  t617 = extract<63:56>(v5966)
  t618 = extract<55:48>(v5966)
  t619 = extract<47:40>(v5966)
  t620 = extract<39:32>(v5966)
  t621 = extract<31:24>(v5966)
  t622 = extract<23:16>(v5966)
  t623 = extract<15:8>(v5966)
  t624 = extract<63:56>(v5979)
  t625 = extract<55:48>(v5979)
  t626 = extract<47:40>(v5979)
  t627 = extract<39:32>(v5979)
  t628 = extract<31:24>(v5979)
  t629 = extract<23:16>(v5979)
  t630 = extract<15:8>(v5979)
  t631 = extract<63:56>(v5858)
  t632 = extract<55:48>(v5858)
  t633 = extract<47:40>(v5858)
  t634 = extract<39:32>(v5858)
  t635 = extract<31:24>(v5858)
  t636 = extract<23:16>(v5858)
  t637 = extract<15:8>(v5858)
  t638 = extract<63:56>(v7483)
  t639 = extract<55:48>(v7483)
  t640 = extract<47:40>(v7483)
  t641 = extract<39:32>(v7483)
  t642 = extract<31:24>(v7483)
  t643 = extract<23:16>(v7483)
  t644 = extract<15:8>(v7483)
  t645 = extract<63:56>(v7563)
  t646 = extract<55:48>(v7563)
  t647 = extract<47:40>(v7563)
  t648 = extract<39:32>(v7563)
  t649 = extract<31:24>(v7563)
  t650 = extract<23:16>(v7563)
  t651 = extract<15:8>(v7563)
  t652 = extract<63:56>(v7643)
  t653 = extract<55:48>(v7643)
  t654 = extract<47:40>(v7643)
  t655 = extract<39:32>(v7643)
  t656 = extract<31:24>(v7643)
  t657 = extract<23:16>(v7643)
  t658 = extract<15:8>(v7643)
  t659 = (extract<31:0>(v7728) & 0x1)
  t660 = extract<63:56>(v7771)
  t661 = extract<55:48>(v7771)
  t662 = extract<47:40>(v7771)
  t663 = extract<39:32>(v7771)
  t664 = extract<31:24>(v7770)
  t665 = extract<23:16>(v7770)
  t666 = extract<15:8>(v7770)
  t667 = extract<63:56>(v8767)
  t668 = extract<55:48>(v8767)
  t669 = extract<47:40>(v8767)
  t670 = extract<39:32>(v8767)
  t671 = extract<31:24>(v8767)
  t672 = extract<23:16>(v8767)
  t673 = extract<15:8>(v8767)
  t674 = extract<63:56>(v8866)
  t675 = extract<55:48>(v8866)
  t676 = extract<47:40>(v8866)
  t677 = extract<39:32>(v8866)
  t678 = extract<31:24>(v8866)
  t679 = extract<23:16>(v8866)
  t680 = extract<15:8>(v8866)
  t681 = (extract<31:0>(v9009) & 0x66d920)
  t682 = (v9026 - v8993)
  t683 = (extract<31:0>(v9048) | v9016)
  t684 = (v8993 - v8986)
  t685 = (extract<31:0>(v9002) + zext<?>(v9060))
  t686 = (v9066 - v9050)
  t687 = (v9075 + 0x2336c90)
  t688 = (((v9144 == 0) ? 0x1 : 0x0) & 0xa4)
  t689 = zext<?>(v9162)
  t690 = extract<63:56>(v9179)
  t691 = extract<55:48>(v9179)
  t692 = extract<47:40>(v9179)
  t693 = extract<39:32>(v9179)
  t694 = extract<31:24>(v9179)
  t695 = extract<23:16>(v9179)
  t696 = extract<15:8>(v9179)
  t697 = extract<63:56>(v9212)
  t698 = extract<55:48>(v9212)
  t699 = extract<47:40>(v9212)
  t700 = extract<39:32>(v9212)
  t701 = extract<31:24>(v9212)
  t702 = extract<23:16>(v9212)
  t703 = extract<15:8>(v9212)
  t704 = extract<63:56>(v9344)
  t705 = extract<55:48>(v9344)
  t706 = extract<47:40>(v9344)
  t707 = extract<39:32>(v9344)
  t708 = extract<31:24>(v9344)
  t709 = extract<23:16>(v9344)
  t710 = extract<15:8>(v9344)
  t711 = extract<63:56>(v9478)
  t712 = extract<55:48>(v9478)
  t713 = extract<47:40>(v9478)
  t714 = extract<39:32>(v9478)
  t715 = extract<31:24>(v9478)
  t716 = extract<23:16>(v9478)
  t717 = extract<15:8>(v9478)
  t718 = extract<63:56>(v9520)
  t719 = extract<55:48>(v9520)
  t720 = extract<47:40>(v9520)
  t721 = extract<39:32>(v9520)
  t722 = extract<31:24>(v9520)
  t723 = extract<23:16>(v9520)
  t724 = extract<15:8>(v9520)
  t725 = extract<63:56>(v9865)
  t726 = extract<55:48>(v9865)
  t727 = extract<47:40>(v9865)
  t728 = extract<39:32>(v9865)
  t729 = extract<31:24>(v9865)
  t730 = extract<23:16>(v9865)
  t731 = extract<15:8>(v9865)
  t732 = extract<63:56>(v9889)
  t733 = extract<55:48>(v9889)
  t734 = extract<47:40>(v9889)
  t735 = extract<39:32>(v9889)
  t736 = extract<31:24>(v9889)
  t737 = extract<23:16>(v9889)
  t738 = extract<15:8>(v9889)
  t739 = extract<63:56>(v9902)
  t740 = extract<55:48>(v9902)
  t741 = extract<47:40>(v9902)
  t742 = extract<39:32>(v9902)
  t743 = extract<31:24>(v9902)
  t744 = extract<23:16>(v9902)
  t745 = extract<15:8>(v9902)
  t746 = extract<63:56>(v9915)
  t747 = extract<55:48>(v9915)
  t748 = extract<47:40>(v9915)
  t749 = extract<39:32>(v9915)
  t750 = extract<31:24>(v9915)
  t751 = extract<23:16>(v9915)
  t752 = extract<15:8>(v9915)
  t753 = extract<63:56>(v9928)
  t754 = extract<55:48>(v9928)
  t755 = extract<47:40>(v9928)
  t756 = extract<39:32>(v9928)
  t757 = extract<31:24>(v9928)
  t758 = extract<23:16>(v9928)
  t759 = extract<15:8>(v9928)
  t760 = extract<63:56>(v9941)
  t761 = extract<55:48>(v9941)
  t762 = extract<47:40>(v9941)
  t763 = extract<39:32>(v9941)
  t764 = extract<31:24>(v9941)
  t765 = extract<23:16>(v9941)
  t766 = extract<15:8>(v9941)
  t767 = extract<63:56>(v9624)
  t768 = extract<55:48>(v9624)
  t769 = extract<47:40>(v9624)
  t770 = extract<39:32>(v9624)
  t771 = extract<31:24>(v9624)
  t772 = extract<23:16>(v9624)
  t773 = extract<15:8>(v9624)
  t774 = extract<63:56>(v10035)
  t775 = extract<55:48>(v10035)
  t776 = extract<47:40>(v10035)
  t777 = extract<39:32>(v10035)
  t778 = extract<31:24>(v10035)
  t779 = extract<23:16>(v10035)
  t780 = extract<15:8>(v10035)
  t781 = extract<63:56>(v10070)
  t782 = extract<55:48>(v10070)
  t783 = extract<47:40>(v10070)
  t784 = extract<39:32>(v10070)
  t785 = extract<31:24>(v10070)
  t786 = extract<23:16>(v10070)
  t787 = extract<15:8>(v10070)
  t788 = extract<63:56>(v10231)
  t789 = extract<55:48>(v10231)
  t790 = extract<47:40>(v10231)
  t791 = extract<39:32>(v10231)
  t792 = extract<31:24>(v10231)
  t793 = extract<23:16>(v10231)
  t794 = extract<15:8>(v10231)
  t795 = concat(v5396, v5397, v5398, v5399, v5400, v5401, v5402, v5403, v5407, v5408, v5409, v5410, v5411, v5412, v5413, v5414)
  t796 = extract<63:56>(v10462)
  t797 = extract<55:48>(v10462)
  t798 = extract<47:40>(v10462)
  t799 = extract<39:32>(v10462)
  t800 = extract<31:24>(v10462)
  t801 = extract<23:16>(v10462)
  t802 = extract<15:8>(v10462)
  t803 = extract<63:56>(v10470)
  t804 = extract<55:48>(v10470)
  t805 = extract<47:40>(v10470)
  t806 = extract<39:32>(v10470)
  t807 = extract<31:24>(v10470)
  t808 = extract<23:16>(v10470)
  t809 = extract<15:8>(v10470)
  t810 = extract<63:56>(v10502)
  t811 = extract<55:48>(v10502)
  t812 = extract<47:40>(v10502)
  t813 = extract<39:32>(v10502)
  t814 = extract<31:24>(v10502)
  t815 = extract<23:16>(v10502)
  t816 = extract<15:8>(v10502)
  t817 = extract<63:56>(v10500)
  t818 = extract<55:48>(v10500)
  t819 = extract<47:40>(v10500)
  t820 = extract<39:32>(v10500)
  t821 = extract<31:24>(v10500)
  t822 = extract<23:16>(v10500)
  t823 = extract<15:8>(v10500)
  t824 = extract<7:0>(v10649)
  t825 = (0x2 * extract<7:0>(v10649))
  t826 = (0x3 * extract<7:0>(v10649))
  t827 = (0x4 * extract<7:0>(v10649))
  t828 = (0x5 * extract<7:0>(v10649))
  t829 = (0x6 * extract<7:0>(v10649))
  t830 = (0x7 * extract<7:0>(v10649))
  t831 = (0x8 * extract<7:0>(v10649))
  t832 = (0x9 * extract<7:0>(v10649))
  t833 = (0xa * extract<7:0>(v10649))
  t834 = (0xb * extract<7:0>(v10649))
  t835 = (0xc * extract<7:0>(v10649))
  t836 = (0xd * extract<7:0>(v10649))
  t837 = (0xe * extract<7:0>(v10649))
  t838 = (0xf * extract<7:0>(v10649))
  t839 = (0x10 * extract<7:0>(v10649))
  t840 = (0x11 * extract<7:0>(v10649))
  t841 = (0x12 * extract<7:0>(v10649))
  t842 = (0x13 * extract<7:0>(v10649))
  t843 = (0x14 * extract<7:0>(v10649))
  t844 = (0x15 * extract<7:0>(v10649))
  t845 = (0x16 * extract<7:0>(v10649))
  t846 = (0x17 * extract<7:0>(v10649))
  t847 = (0x18 * extract<7:0>(v10649))
  t848 = (0x19 * extract<7:0>(v10649))
  t849 = (0x1a * extract<7:0>(v10649))
  t850 = (0x1b * extract<7:0>(v10649))
  t851 = (0x1c * extract<7:0>(v10649))
  t852 = (0x1d * extract<7:0>(v10649))
  t853 = (0x1e * extract<7:0>(v10649))
  t854 = (0x1f * extract<7:0>(v10649))
  t855 = (0x20 * extract<7:0>(v10649))
  t856 = (0x21 * extract<7:0>(v10649))
  t857 = (0x22 * extract<7:0>(v10649))
  t858 = (0x23 * extract<7:0>(v10649))
  t859 = (0x24 * extract<7:0>(v10649))
  t860 = (0x25 * extract<7:0>(v10649))
  t861 = (0x26 * extract<7:0>(v10649))
  t862 = (0x27 * extract<7:0>(v10649))
  t863 = (0x28 * extract<7:0>(v10649))
  t864 = (0x29 * extract<7:0>(v10649))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14277bd71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14271b277: mov rbp, rsp
    rbp = v2770;

    // 0x14271b281: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14271b289: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14271b29a: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14271b2a2: mov r8, r12
    r8 = v2673;

    // 0x14271b2a5: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14271b2dd: mov r15, rcx
    r15 = v2866;

    // 0x14271b2e7: mov rax, r10
    rax = v2870;

    // 0x14271b2ed: mov rsi, rax
    rsi = v2874;

    // 0x14271b300: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x14271b308: imul rdi, r15
    rdi = v2894;

    // 0x14271b312: mov r11, r8
    r11 = v2822;

    // 0x14271b319: mov rdi, qword ptr [r8 + 0x88]
    rdi = v2058;

    // 0x14271b327: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2390;

    // 0x14271b332: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x14271b340: mov rsi, qword ptr [r8 + 0xf8]
    rsi = v2053;

    // 0x14271b347: mov rbx, qword ptr [r8 + 0x100]
    rbx = v2055;

    // 0x14271b34e: mov r8, qword ptr [r8 + 0x120]
    r8 = v2057;

    // 0x14271b359: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x14271b364: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x14271b387: mov r14, qword ptr [r11 + 0x170]
    r14 = v2049;

    // 0x14271b3ad: mov rbx, rax
    rbx = v2874;

    // 0x14271b3c0: imul r14, r15
    r14 = v3092;

    // 0x14271b3e5: mov rbx, rax
    rbx = v2874;

    // 0x14271b3f8: imul r14, r15
    r14 = v3154;

    // 0x14271b41d: mov r9, rax
    r9 = v2874;

    // 0x14271b430: imul rbx, r15
    rbx = v3216;

    // 0x14271b455: mov rsi, rax
    rsi = v2874;

    // 0x14271b468: imul r9, r15
    r9 = v3278;

    // 0x14271b48d: mov rsi, rax
    rsi = v2874;

    // 0x14271b4a0: imul r9, r15
    r9 = v3340;

    // 0x14271b4c5: mov rsi, rax
    rsi = v2874;

    // 0x14271b4d8: imul r8, r15
    r8 = v3402;

    // 0x14271b4ec: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2991;

    // 0x14271b501: mov rsi, rax
    rsi = v2874;

    // 0x14271b514: imul rdi, r15
    rdi = v3466;

    // 0x14271b528: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3004;

    // 0x14271b53d: mov rsi, rax
    rsi = v2874;

    // 0x14271b57a: imul rdi, r15
    rdi = v3530;

    // 0x14271b5a3: imul rdi, r15
    rdi = v3617;

    // 0x14271b5c5: mov rdx, rax
    rdx = v2874;

    // 0x14271b5d8: imul rsi, r15
    rsi = v3671;

    // 0x14271b638: mov rdx, rax
    rdx = v2874;

    // 0x14271b64b: imul rsi, r15
    rsi = v3814;

    // 0x14271b671: mov rdx, rax
    rdx = v2874;

    // 0x14271b684: imul rsi, r15
    rsi = v3884;

    // 0x14271b6d7: imul rcx, r15
    rcx = v4003;

    // 0x14271b6fd: imul rdx, r15
    rdx = v4047;

    // 0x14271b739: mov r9, qword ptr [rbp - 0x20]
    r9 = v3045;

    // 0x14271b73d: mov rax, r9
    rax = v4109;

    // 0x14271b740: xor rax, rsi
    rax = t1;

    // 0x14271b743: imul rax, rsi
    rax = t2;

    // 0x14271b747: mov rcx, rax
    rcx = v4120;

    // 0x14271b74a: shr rcx, 0x3c
    rcx = t3;

    // 0x14271b74e: mov rdx, rax
    rdx = v4120;

    // 0x14271b751: shr rdx, 0x20
    rdx = t4;

    // 0x14271b755: shr rdx, cl
    rdx = t5;

    // 0x14271b758: xor rdx, rax
    rdx = t6;

    // 0x14271b765: mov r8, r9
    r8 = v4109;

    // 0x14271b768: xor r8, rdi
    r8 = t7;

    // 0x14271b76b: imul r8, rdi
    r8 = t8;

    // 0x14271b76f: mov rcx, r8
    rcx = v4167;

    // 0x14271b772: shr rcx, 0x3c
    rcx = t9;

    // 0x14271b776: mov rax, r8
    rax = v4167;

    // 0x14271b779: shr rax, 0x20
    rax = t10;

    // 0x14271b77d: shr rax, cl
    rax = t11;

    // 0x14271b780: imul rdx, rsi
    rdx = t12;

    // 0x14271b784: xor rax, r8
    rax = t13;

    // 0x14271b787: imul rax, rdi
    rax = t14;

    // 0x14271b78b: xor rdx, rax
    rdx = t15;

    // 0x14271b798: mov r8, r9
    r8 = v4109;

    // 0x14271b79b: mov rdi, r9
    rdi = v4109;

    // 0x14271b79e: xor rdi, rsi
    rdi = t16;

    // 0x14271b7a1: imul rdi, rsi
    rdi = t17;

    // 0x14271b7a5: mov rcx, rdi
    rcx = v4231;

    // 0x14271b7a8: shr rcx, 0x3c
    rcx = t18;

    // 0x14271b7ac: mov r9, rdi
    r9 = v4231;

    // 0x14271b7af: shr r9, 0x20
    r9 = t19;

    // 0x14271b7b3: shr r9, cl
    r9 = t20;

    // 0x14271b7c0: add r14, rdx
    r14 = t21;

    // 0x14271b7c3: xor r9, rdi
    r9 = t22;

    // 0x14271b7c6: imul r9, rsi
    r9 = t23;

    // 0x14271b7ca: xor r9, rax
    r9 = t24;

    // 0x14271b7da: sete bl
    rbx = t25;

    // 0x14271b7ea: mov rsi, r8
    rsi = v4220;

    // 0x14271b7ed: xor rsi, rdx
    rsi = t26;

    // 0x14271b7f0: imul rsi, rdx
    rsi = t27;

    // 0x14271b7f4: mov rcx, rsi
    rcx = v4315;

    // 0x14271b7f7: shr rcx, 0x3c
    rcx = t28;

    // 0x14271b7fb: mov rdi, rsi
    rdi = v4315;

    // 0x14271b7fe: shr rdi, 0x20
    rdi = t29;

    // 0x14271b802: shr rdi, cl
    rdi = t30;

    // 0x14271b805: xor rdi, rsi
    rdi = t31;

    // 0x14271b808: imul rdi, rdx
    rdi = t32;

    // 0x14271b80c: xor rdi, rax
    rdi = t33;

    // 0x14271b81e: sete dl
    rdx = t34;

    // 0x14271b821: mov edi, edx
    rdi = t35;

    // 0x14271b830: mov rsi, r8
    rsi = v4220;

    // 0x14271b833: xor rsi, rdx
    rsi = t36;

    // 0x14271b836: imul rsi, rdx
    rsi = t37;

    // 0x14271b83a: mov rcx, rsi
    rcx = v4402;

    // 0x14271b83d: shr rcx, 0x3c
    rcx = t38;

    // 0x14271b841: mov r9, rsi
    r9 = v4402;

    // 0x14271b844: shr r9, 0x20
    r9 = t39;

    // 0x14271b848: shr r9, cl
    r9 = t40;

    // 0x14271b84b: xor r9, rsi
    r9 = t41;

    // 0x14271b84e: imul r9, rdx
    r9 = t42;

    // 0x14271b852: xor r9, rax
    r9 = t43;

    // 0x14271b855: mov edx, edi
    rdx = t35;

    // 0x14271b857: and dl, bl
    rdx = t44;

    // 0x14271b868: sete cl
    rcx = t45;

    // 0x14271b86b: mov r10d, ecx
    r10 = t46;

    // 0x14271b87b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2902;

    // 0x14271b87f: mov rsi, rdi
    rsi = v4489;

    // 0x14271b882: xor rsi, rax
    rsi = t47;

    // 0x14271b885: imul rsi, rax
    rsi = t48;

    // 0x14271b889: mov rcx, rsi
    rcx = v4500;

    // 0x14271b88c: shr rcx, 0x3c
    rcx = t49;

    // 0x14271b890: mov r8, rsi
    r8 = v4500;

    // 0x14271b893: shr r8, 0x20
    r8 = t50;

    // 0x14271b897: shr r8, cl
    r8 = t51;

    // 0x14271b8a4: mov rbx, rdi
    rbx = v4489;

    // 0x14271b8a7: xor rbx, r9
    rbx = t52;

    // 0x14271b8aa: imul rbx, r9
    rbx = t53;

    // 0x14271b8ae: mov rcx, rbx
    rcx = v4540;

    // 0x14271b8b1: shr rcx, 0x3c
    rcx = t54;

    // 0x14271b8b5: mov r13, rbx
    r13 = v4540;

    // 0x14271b8b8: shr r13, 0x20
    r13 = t55;

    // 0x14271b8bc: shr r13, cl
    r13 = t56;

    // 0x14271b8bf: xor r8, rsi
    r8 = t57;

    // 0x14271b8c2: imul r8, rax
    r8 = t58;

    // 0x14271b8c6: xor r13, rbx
    r13 = t59;

    // 0x14271b8c9: imul r13, r9
    r13 = t60;

    // 0x14271b8cd: xor r13, r8
    r13 = t61;

    // 0x14271b8da: xor rax, r13
    rax = t62;

    // 0x14271b8e7: mov r9, rdi
    r9 = v4489;

    // 0x14271b8ea: xor r9, rsi
    r9 = t63;

    // 0x14271b8ed: imul r9, rsi
    r9 = t64;

    // 0x14271b8f1: mov rcx, r9
    rcx = v4618;

    // 0x14271b8f4: shr rcx, 0x3c
    rcx = t65;

    // 0x14271b8f8: mov rbx, r9
    rbx = v4618;

    // 0x14271b8fb: shr rbx, 0x20
    rbx = t66;

    // 0x14271b8ff: shr rbx, cl
    rbx = t67;

    // 0x14271b902: xor rbx, r9
    rbx = t68;

    // 0x14271b905: imul rbx, rsi
    rbx = t69;

    // 0x14271b909: xor rbx, r8
    rbx = t70;

    // 0x14271b916: xor r9, rbx
    r9 = t71;

    // 0x14271b923: mov rbx, rdi
    rbx = v4489;

    // 0x14271b926: xor rbx, rsi
    rbx = t72;

    // 0x14271b929: imul rbx, rsi
    rbx = t73;

    // 0x14271b92d: mov rcx, rbx
    rcx = v4685;

    // 0x14271b930: shr rcx, 0x3c
    rcx = t74;

    // 0x14271b934: mov r13, rbx
    r13 = v4685;

    // 0x14271b937: shr r13, 0x20
    r13 = t75;

    // 0x14271b93b: shr r13, cl
    r13 = t76;

    // 0x14271b93e: or r9, rax
    r9 = t77;

    // 0x14271b941: xor r13, rbx
    r13 = t78;

    // 0x14271b944: imul r13, rsi
    r13 = t79;

    // 0x14271b948: xor r13, r8
    r13 = t80;

    // 0x14271b955: xor rax, r13
    rax = t81;

    // 0x14271b958: movzx ecx, dl
    rcx = t82;

    // 0x14271b95b: and ecx, r10d
    rcx = t83;

    // 0x14271b962: imul r14, rcx
    r14 = t84;

    // 0x14271b969: mov rdx, r15
    rdx = v2868;

    // 0x14271b97d: sub r10, r14
    r10 = t85;

    // 0x14271b980: imul r10, r13
    r10 = v4799;

    // 0x14271b986: or rax, r9
    rax = t86;

    // 0x14271b98e: sete bl
    rbx = t87;

    // 0x14271b994: mov r15d, ebx
    r15 = t88;

    // 0x14271b997: and r15d, edx
    r15 = t89;

    // 0x14271b9a0: or rax, r15
    rax = v4842;

    // 0x14271b9ad: imul rsi, rax
    rsi = t90;

    // 0x14271b9bb: mov rdx, rdi
    rdx = v4489;

    // 0x14271b9be: xor rdx, r11
    rdx = t91;

    // 0x14271b9c1: imul rdx, r11
    rdx = t92;

    // 0x14271b9c5: mov rcx, rdx
    rcx = v4882;

    // 0x14271b9c8: shr rcx, 0x3c
    rcx = t93;

    // 0x14271b9cc: mov rax, rdx
    rax = v4882;

    // 0x14271b9cf: shr rax, 0x20
    rax = t94;

    // 0x14271b9d3: shr rax, cl
    rax = t95;

    // 0x14271b9e0: add r9, rsi
    r9 = t96;

    // 0x14271b9e3: imul r9, rdi
    r9 = t97;

    // 0x14271b9e7: xor rax, rdx
    rax = t98;

    // 0x14271b9ea: imul rax, r11
    rax = t99;

    // 0x14271b9ee: xor rax, r8
    rax = t100;

    // 0x14271b9f1: sub rax, r14
    rax = t101;

    // 0x14271b9f4: sub rax, r10
    rax = t102;

    // 0x14271ba01: add rcx, rax
    rcx = t103;

    // 0x14271ba04: add r14, qword ptr [rbp - 0x28]
    r14 = t104;

    // 0x14271ba08: add r14, r10
    r14 = t105;

    // 0x14271ba15: add rdx, r14
    rdx = t106;

    // 0x14271ba18: imul rcx, r15
    rcx = t107;

    // 0x14271ba1c: add rdx, rcx
    rdx = t108;

    // 0x14271ba2c: mov rcx, r13
    rcx = v4790;

    // 0x14271ba2f: or rcx, qword ptr [rbp - 0x10]
    rcx = t109;

    // 0x14271ba33: or rcx, r15
    rcx = t110;

    // 0x14271ba36: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x14271ba3d: mov r10, qword ptr [rbp - 0x90]
    r10 = v2974;

    // 0x14271ba44: sub r10, rax
    r10 = t111;

    // 0x14271ba47: imul r10, rcx
    r10 = t112;

    // 0x14271ba4b: add r10, rax
    r10 = t113;

    // 0x14271ba4e: sub rax, rsi
    rax = t114;

    // 0x14271ba5b: add r8, rax
    r8 = t115;

    // 0x14271ba6b: imul r8, rcx
    r8 = t116;

    // 0x14271ba6f: add rax, r8
    rax = t117;

    // 0x14271ba72: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2822;

    // 0x14271ba81: mov rax, qword ptr [rbp - 0x88]
    rax = v2948;

    // 0x14271ba88: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3045;

    // 0x14271ba8c: sub rax, rsi
    rax = t118;

    // 0x14271ba8f: imul rax, rcx
    rax = t119;

    // 0x14271ba93: add rax, rsi
    rax = t120;

    // 0x14271ba9d: mov r9, rdi
    r9 = v5096;

    // 0x14271baba: mov r14, qword ptr [rbp - 0x58]
    r14 = v2820;

    // 0x14271bace: imul rsi, rcx
    rsi = t121;

    // 0x14271bad2: add rdi, rsi
    rdi = t122;

    // 0x14271badc: mov r8, qword ptr [rbp - 0x60]
    r8 = v3944;

    // 0x14271bae3: add r8, qword ptr [rbp - 0x30]
    r8 = t123;

    // 0x14271bae7: imul r8, rcx
    r8 = t124;

    // 0x14271baeb: add r8, qword ptr [rbp - 0x68]
    r8 = t125;

    // 0x14271baef: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3032;

    // 0x14271bb04: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3019;

    // 0x14271bb25: mov ecx, dword ptr [rbp - 0x14]
    rcx = t126;

    // 0x14271bb28: and cl, byte ptr [rbp - 1]
    rcx = t127;

    // 0x14271bb2b: movzx ecx, cl
    rcx = t128;

    // 0x14271bb2e: mov edi, dword ptr [rbp - 0x18]
    rdi = t129;

    // 0x14271bb31: and edi, ecx
    rdi = t130;

    // 0x14271bb33: or ebx, r12d
    rbx = t131;

    // 0x14271bb36: and ebx, dword ptr [rbp - 0x48]
    rbx = t132;

    // 0x14271bb39: or ebx, edi
    rbx = t133;

    // 0x14271bb3f: imul rax, rbx
    rax = t134;

    // 0x14271bb43: add rax, qword ptr [rbp - 0x78]
    rax = t135;

    // 0x14271bb47: adc rsi, qword ptr [rbp - 0x80]
    rsi = t136;

    // 0x14271bb71: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2792;

    // 0x14271bb97: mov r8, qword ptr [rbp - 0x38]
    r8 = v2961;

    // 0x14271bbd3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4753;

    // 0x14271bbd7: imul rax, rsi
    rax = t137;

    // 0x14271bbe5: imul rcx, rsi
    rcx = t138;

    // 0x14271bbf3: add rsi, rcx
    rsi = t139;

    // 0x14271bbf6: imul rsi, r13
    rsi = v5565;

    // 0x14271bbfa: sub rcx, rsi
    rcx = t140;

    // 0x14271bc07: add rdi, rcx
    rdi = t141;

    // 0x14271bc0a: imul rdi, r15
    rdi = t142;

    // 0x14271bc0e: add rax, r8
    rax = t143;

    // 0x14271bc11: add rax, rsi
    rax = t144;

    // 0x14271bc14: add rax, rdi
    rax = t145;

    // 0x14271bc17: add rax, rdx
    rax = t146;

    // 0x14271bc24: add rcx, rax
    rcx = t147;

    // 0x14271bc27: mov r12, r9
    r12 = v5166;

    // 0x14271bc31: pop rbp
    rbp = v2057;

    // 0x1420b16b4: mov rbp, rsp
    rbp = v5656;

    // 0x1420b16be: mov r9, qword ptr [r12 + 0x50]
    r9 = v4921;

    // 0x1420b16c7: mov rax, qword ptr [r12 + 0xa8]
    rax = v5211;

    // 0x1420b1725: mov r13, rdi
    r13 = v5721;

    // 0x1420b1736: mov rcx, rdi
    rcx = v5791;

    // 0x1420b1739: mov rbx, rdi
    rbx = v5791;

    // 0x1420b173c: sub rcx, rax
    rcx = t148;

    // 0x1420b173f: mov rdi, rcx
    rdi = v5797;

    // 0x1420b1742: sub rdi, rsi
    rdi = t149;

    // 0x1420b174f: add r8, rdi
    r8 = t150;

    // 0x1420b1756: add rsi, rax
    rsi = t151;

    // 0x1420b1759: add rsi, r8
    rsi = v5829;

    // 0x1420b1769: imul rdi, r9
    rdi = t152;

    // 0x1420b176d: mov r8, rdi
    r8 = v5854;

    // 0x1420b1774: mov rdi, qword ptr [r12]
    rdi = v4999;

    // 0x1420b177f: mov rdi, qword ptr [r12 + 8]
    rdi = v5088;

    // 0x1420b1788: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1420b179a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v5147;

    // 0x1420b17a9: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1420b17b1: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v5048;

    // 0x1420b17bd: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1420b17c5: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1420b17d4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1420b17e3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1420b1814: mov rdi, rbx
    rdi = v5795;

    // 0x1420b1817: mov r14, rbx
    r14 = v5795;

    // 0x1420b181d: mov rsi, rdi
    rsi = v6029;

    // 0x1420b1837: add r12, r8
    r12 = v6061;

    // 0x1420b184e: mov rbx, r8
    rbx = v6094;

    // 0x1420b185e: mov r8, rax
    r8 = v5691;

    // 0x1420b1861: sub r8, r14
    r8 = t153;

    // 0x1420b1864: add r8, rsi
    r8 = t154;

    // 0x1420b1871: add rsi, r8
    rsi = t155;

    // 0x1420b1874: mov r8, rsi
    r8 = v6127;

    // 0x1420b18b9: sub rcx, r15
    rcx = t156;

    // 0x1420b18bc: add r15, rax
    r15 = t157;

    // 0x1420b18d3: sub rax, r9
    rax = t158;

    // 0x1420b18d6: add rax, rdi
    rax = t159;

    // 0x1420b18d9: sub rax, r14
    rax = t160;

    // 0x1420b18dc: sub rax, rsi
    rax = v6257;

    // 0x1420b18e9: add rdi, rax
    rdi = t161;

    // 0x1420b18ef: add r14, rsi
    r14 = v6283;

    // 0x1420b18fa: add r14, rdi
    r14 = v6291;

    // 0x1420b190a: imul rax, qword ptr [rbp - 8]
    rax = v6324;

    // 0x1420b190f: sub rcx, rax
    rcx = t162;

    // 0x1420b191c: add rdx, rcx
    rdx = t163;

    // 0x1420b191f: add r15, rax
    r15 = t164;

    // 0x1420b1926: add r15, rdx
    r15 = v6354;

    // 0x1420b1929: mov rsi, r11
    rsi = v5951;

    // 0x1420b193a: mov rax, rsi
    rax = v6376;

    // 0x1420b1940: mov rcx, rax
    rcx = v6387;

    // 0x1420b197c: mov rdi, rax
    rdi = v6437;

    // 0x1420b197f: add rdi, rcx
    rdi = v6392;

    // 0x1420b19ae: mov r11, rdi
    r11 = v6475;

    // 0x1420b19b1: mov rcx, rdi
    rcx = v6475;

    // 0x1420b1a01: mov r10, rcx
    r10 = v6548;

    // 0x1420b1a0b: mov rsi, rcx
    rsi = v6548;

    // 0x1420b1a61: mov r9, qword ptr [rbp - 0x20]
    r9 = v6458;

    // 0x1420b1ad5: mov r14, qword ptr [rbp - 8]
    r14 = v5740;

    // 0x1420b1ad9: imul rcx, r14
    rcx = v6957;

    // 0x1420b1af8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5951;

    // 0x1420b1afc: mov rsi, rdx
    rsi = v6994;

    // 0x1420b1aff: xor rsi, rax
    rsi = v6992;

    // 0x1420b1b06: mov rcx, rsi
    rcx = v7005;

    // 0x1420b1b0d: mov r9, rsi
    r9 = v7005;

    // 0x1420b1b21: mov r8, rdx
    r8 = v6994;

    // 0x1420b1b24: mov rbx, rdx
    rbx = v6994;

    // 0x1420b1b27: xor r8, rdi
    r8 = v7034;

    // 0x1420b1b2e: mov rcx, r8
    rcx = v7047;

    // 0x1420b1b35: mov rdx, r8
    rdx = v7047;

    // 0x1420b1b57: mov rdi, rbx
    rdi = v7038;

    // 0x1420b1b5a: xor rdi, rsi
    rdi = v7098;

    // 0x1420b1b61: mov rcx, rdi
    rcx = v7109;

    // 0x1420b1b68: mov rax, rdi
    rax = v7109;

    // 0x1420b1b86: mov rdi, rbx
    rdi = v7038;

    // 0x1420b1b89: xor rdi, rsi
    rdi = v7156;

    // 0x1420b1b90: mov rcx, rdi
    rcx = v7167;

    // 0x1420b1b97: mov r8, rdi
    r8 = v7167;

    // 0x1420b1bef: mov r8, rbx
    r8 = v7038;

    // 0x1420b1bf2: xor r8, rdi
    r8 = v7276;

    // 0x1420b1bf9: mov rcx, r8
    rcx = v7287;

    // 0x1420b1c00: mov r9, r8
    r9 = v7287;

    // 0x1420b1c2b: mov r11, rcx
    r11 = v7348;

    // 0x1420b1c3c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5854;

    // 0x1420b1c40: mov r8, rdx
    r8 = v7370;

    // 0x1420b1c43: xor r8, rdi
    r8 = t165;

    // 0x1420b1c46: imul r8, rdi
    r8 = t166;

    // 0x1420b1c4a: mov rcx, r8
    rcx = v7381;

    // 0x1420b1c4d: shr rcx, 0x3c
    rcx = t167;

    // 0x1420b1c51: mov rsi, r8
    rsi = v7381;

    // 0x1420b1c54: shr rsi, 0x20
    rsi = t168;

    // 0x1420b1c58: shr rsi, cl
    rsi = t169;

    // 0x1420b1c65: mov r10, rdx
    r10 = v7370;

    // 0x1420b1c68: mov r15, rdx
    r15 = v7370;

    // 0x1420b1c6b: xor r10, r9
    r10 = t170;

    // 0x1420b1c6e: imul r10, r9
    r10 = t171;

    // 0x1420b1c72: mov rcx, r10
    rcx = v7423;

    // 0x1420b1c75: shr rcx, 0x3c
    rcx = t172;

    // 0x1420b1c79: mov rdx, r10
    rdx = v7423;

    // 0x1420b1c7c: shr rdx, 0x20
    rdx = t173;

    // 0x1420b1c80: shr rdx, cl
    rdx = t174;

    // 0x1420b1c83: xor rsi, r8
    rsi = t175;

    // 0x1420b1c86: imul rsi, rdi
    rsi = t176;

    // 0x1420b1c8a: xor rdx, r10
    rdx = t177;

    // 0x1420b1c8d: imul rdx, r9
    rdx = t178;

    // 0x1420b1c91: xor rsi, rdx
    rsi = t179;

    // 0x1420b1c9e: xor rcx, rsi
    rcx = t180;

    // 0x1420b1ca1: mov r12, rcx
    r12 = v7483;

    // 0x1420b1cb5: mov rdi, r15
    rdi = v7414;

    // 0x1420b1cb8: xor rdi, rsi
    rdi = t181;

    // 0x1420b1cbb: imul rdi, rsi
    rdi = t182;

    // 0x1420b1cbf: mov rcx, rdi
    rcx = v7514;

    // 0x1420b1cc2: shr rcx, 0x3c
    rcx = t183;

    // 0x1420b1cc6: mov r8, rdi
    r8 = v7514;

    // 0x1420b1cc9: shr r8, 0x20
    r8 = t184;

    // 0x1420b1ccd: shr r8, cl
    r8 = t185;

    // 0x1420b1cd0: xor r8, rdi
    r8 = t186;

    // 0x1420b1cd3: imul r8, rsi
    r8 = t187;

    // 0x1420b1cd7: xor r8, rdx
    r8 = t188;

    // 0x1420b1ce4: xor rcx, r8
    rcx = t189;

    // 0x1420b1ce7: mov r13, rcx
    r13 = v7563;

    // 0x1420b1cfb: mov rdi, r15
    rdi = v7414;

    // 0x1420b1cfe: xor rdi, rsi
    rdi = t190;

    // 0x1420b1d01: imul rdi, rsi
    rdi = t191;

    // 0x1420b1d05: mov rcx, rdi
    rcx = v7594;

    // 0x1420b1d08: shr rcx, 0x3c
    rcx = t192;

    // 0x1420b1d0c: mov r8, rdi
    r8 = v7594;

    // 0x1420b1d0f: shr r8, 0x20
    r8 = t193;

    // 0x1420b1d13: shr r8, cl
    r8 = t194;

    // 0x1420b1d16: xor r8, rdi
    r8 = t195;

    // 0x1420b1d19: imul r8, rsi
    r8 = t196;

    // 0x1420b1d1d: xor r8, rdx
    r8 = t197;

    // 0x1420b1d2a: xor rcx, r8
    rcx = t198;

    // 0x1420b1d2d: mov r8, rcx
    r8 = v7643;

    // 0x1420b1d3b: mov r9, qword ptr [rbp - 0x40]
    r9 = v5693;

    // 0x1420b1d56: sub rsi, rax
    rsi = v7689;

    // 0x1420b1d59: imul rsi, rcx
    rsi = v7691;

    // 0x1420b1d5d: mov rcx, r13
    rcx = v7570;

    // 0x1420b1d60: or rcx, r12
    rcx = t199;

    // 0x1420b1d65: or rcx, r8
    rcx = t200;

    // 0x1420b1d68: sete dil
    rdi = t201;

    // 0x1420b1d6c: mov r11, rdi
    r11 = v7726;

    // 0x1420b1d79: mov r8, r15
    r8 = v7414;

    // 0x1420b1d7c: xor r8, rdi
    r8 = t202;

    // 0x1420b1d7f: imul r8, rdi
    r8 = t203;

    // 0x1420b1d83: mov rcx, r8
    rcx = v7741;

    // 0x1420b1d86: shr rcx, 0x3c
    rcx = t204;

    // 0x1420b1d8a: mov r10, r8
    r10 = v7741;

    // 0x1420b1d8d: shr r10, 0x20
    r10 = t205;

    // 0x1420b1d91: shr r10, cl
    r10 = t206;

    // 0x1420b1d94: and r11d, r14d
    r11 = t207;

    // 0x1420b1d9b: xor r10, r8
    r10 = t208;

    // 0x1420b1d9e: imul r10, rdi
    r10 = t209;

    // 0x1420b1da2: xor r10, rdx
    r10 = t210;

    // 0x1420b1da5: add rsi, rax
    rsi = v7699;

    // 0x1420b1da8: sub r10, rsi
    r10 = t211;

    // 0x1420b1db5: add r14, r10
    r14 = t212;

    // 0x1420b1dc2: mov rdi, rbx
    rdi = v7038;

    // 0x1420b1dc5: xor rdi, rdx
    rdi = v7833;

    // 0x1420b1dcc: mov rcx, rdi
    rcx = v7844;

    // 0x1420b1dd3: mov rax, rdi
    rax = v7844;

    // 0x1420b1ddd: imul r14, r11
    r14 = t213;

    // 0x1420b1de1: add r14, rsi
    r14 = t214;

    // 0x1420b1df5: mov rdi, rbx
    rdi = v7038;

    // 0x1420b1df8: mov r11, rbx
    r11 = v7038;

    // 0x1420b1dfb: xor rdi, rsi
    rdi = v7896;

    // 0x1420b1e02: mov rcx, rdi
    rcx = v7909;

    // 0x1420b1e09: mov rdx, rdi
    rdx = v7909;

    // 0x1420b1e27: mov rdi, rbx
    rdi = v7038;

    // 0x1420b1e2a: xor rdi, rsi
    rdi = v7956;

    // 0x1420b1e31: mov rcx, rdi
    rcx = v7967;

    // 0x1420b1e38: mov r8, rdi
    r8 = v7967;

    // 0x1420b1e69: mov r15, r9
    r15 = v7667;

    // 0x1420b1e6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5721;

    // 0x1420b1e7d: sub r8, r14
    r8 = t215;

    // 0x1420b1e9e: mov rdi, r11
    rdi = v7900;

    // 0x1420b1ea1: xor rdi, rsi
    rdi = v8088;

    // 0x1420b1ea8: mov rcx, rdi
    rcx = v8099;

    // 0x1420b1eaf: mov r10, rdi
    r10 = v8099;

    // 0x1420b1ede: mov r9, rsi
    r9 = v8162;

    // 0x1420b1eef: mov rsi, r11
    rsi = v7900;

    // 0x1420b1ef2: xor rsi, rdx
    rsi = v8182;

    // 0x1420b1ef9: mov rcx, rsi
    rcx = v8193;

    // 0x1420b1f00: mov rdi, rsi
    rdi = v8193;

    // 0x1420b1f1b: mov rax, rdi
    rax = v8233;

    // 0x1420b1f1e: sub rax, r14
    rax = t216;

    // 0x1420b1f21: sub rax, r8
    rax = v8253;

    // 0x1420b1f2e: add rsi, rax
    rsi = t217;

    // 0x1420b1f3b: mov rdi, r11
    rdi = v7900;

    // 0x1420b1f3e: xor rdi, rdx
    rdi = v8279;

    // 0x1420b1f45: mov rcx, rdi
    rcx = v8290;

    // 0x1420b1f4c: mov rax, rdi
    rax = v8290;

    // 0x1420b1f60: mov rbx, r11
    rbx = v7900;

    // 0x1420b1f63: xor rbx, r10
    rbx = v8319;

    // 0x1420b1f6a: mov rcx, rbx
    rcx = v8330;

    // 0x1420b1f71: mov r12, rbx
    r12 = v8330;

    // 0x1420b1fa3: mov r10, r11
    r10 = v7900;

    // 0x1420b1fa6: xor r10, rdx
    r10 = v8397;

    // 0x1420b1fad: mov rcx, r10
    rcx = v8408;

    // 0x1420b1fb4: mov rbx, r10
    rbx = v8408;

    // 0x1420b1fdc: mov r9, qword ptr [rbp - 0x18]
    r9 = v6096;

    // 0x1420b1fe7: add rdx, r14
    rdx = v7877;

    // 0x1420b1ff4: sub r13, rdx
    r13 = t218;

    // 0x1420b2017: mov r9, r11
    r9 = v7900;

    // 0x1420b201a: mov rbx, r11
    rbx = v7900;

    // 0x1420b201d: xor rbx, rdi
    rbx = v8532;

    // 0x1420b2024: mov rcx, rbx
    rcx = v8545;

    // 0x1420b202b: mov r12, rbx
    r12 = v8545;

    // 0x1420b2052: mov r11, rdi
    r11 = v8609;

    // 0x1420b205f: mov rdi, r9
    rdi = v8534;

    // 0x1420b2062: xor rdi, r12
    rdi = v8613;

    // 0x1420b2069: mov rcx, rdi
    rcx = v8624;

    // 0x1420b2070: mov r9, rdi
    r9 = v8624;

    // 0x1420b208b: mov rax, r9
    rax = v8673;

    // 0x1420b208e: sub rax, r14
    rax = t219;

    // 0x1420b2091: sub rax, r8
    rax = v8682;

    // 0x1420b2094: sub rax, rsi
    rax = v8690;

    // 0x1420b2097: sub rax, r13
    rax = v8698;

    // 0x1420b20a4: add rcx, rax
    rcx = t220;

    // 0x1420b20a7: add rdx, qword ptr [rbp - 0xa0]
    rdx = t221;

    // 0x1420b20ae: add rdx, r13
    rdx = v8724;

    // 0x1420b20bb: add rax, rdx
    rax = t222;

    // 0x1420b20c2: mov rdi, r11
    rdi = v8655;

    // 0x1420b20c9: add rax, rcx
    rax = v8742;

    // 0x1420b20d3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5884;

    // 0x1420b20d7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6548;

    // 0x1420b20de: sub rbx, rsi
    rbx = v8786;

    // 0x1420b20e1: mov rax, qword ptr [rbp - 0x80]
    rax = v7348;

    // 0x1420b20e9: mov r14, qword ptr [rbp - 0x40]
    r14 = v5693;

    // 0x1420b20f6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6811;

    // 0x1420b2100: sub rdx, rsi
    rdx = v8825;

    // 0x1420b2103: add rsi, rax
    rsi = v8800;

    // 0x1420b2106: sub rdx, rax
    rdx = v8832;

    // 0x1420b2109: sub rbx, rax
    rbx = v8790;

    // 0x1420b210c: mov rax, qword ptr [rbp - 8]
    rax = v7771;

    // 0x1420b2110: or rax, qword ptr [rbp - 0x88]
    rax = t223;

    // 0x1420b211f: add rsi, rdx
    rsi = v8884;

    // 0x1420b2122: sub rbx, rdx
    rbx = v8856;

    // 0x1420b2125: mov r10, r15
    r10 = v8499;

    // 0x1420b2128: mov r11, qword ptr [rbp - 0x70]
    r11 = v8055;

    // 0x1420b212c: or r10, r11
    r10 = v8906;

    // 0x1420b212f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8162;

    // 0x1420b2133: or r10, rcx
    r10 = v8915;

    // 0x1420b2136: or r10, rdi
    r10 = v8754;

    // 0x1420b213d: add rbx, rsi
    rbx = v8888;

    // 0x1420b214a: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5923;

    // 0x1420b2151: mov rax, r12
    rax = v8945;

    // 0x1420b2154: and rax, rdx
    rax = t224;

    // 0x1420b2157: add rax, rax
    rax = t225;

    // 0x1420b215a: add rdx, r12
    rdx = t226;

    // 0x1420b215d: mov rdi, rdx
    rdi = v8964;

    // 0x1420b2160: sub rdx, rax
    rdx = t227;

    // 0x1420b216d: mov r8, r12
    r8 = v8945;

    // 0x1420b2170: and r8, rsi
    r8 = t228;

    // 0x1420b2173: and rdi, rsi
    rdi = t229;

    // 0x1420b2176: mov rax, r12
    rax = v8945;

    // 0x1420b2179: shr rax, 0x26
    rax = t230;

    // 0x1420b217d: shr r12, 0x25
    r12 = t231;

    // 0x1420b2181: and r12d, 0x66d920
    r12 = t232;

    // 0x1420b2188: mov r13, r12
    r13 = v9017;

    // 0x1420b218b: and rdx, rsi
    rdx = t233;

    // 0x1420b2194: seta r12b
    r12 = t234;

    // 0x1420b2198: or r12d, r13d
    r12 = t235;

    // 0x1420b219e: adc eax, 0
    rax = t236;

    // 0x1420b21a1: sub eax, r12d
    rax = t237;

    // 0x1420b21a4: add eax, 0x2336c90
    rax = t238;

    // 0x1420b21a9: shl rax, 0x26
    rax = t239;

    // 0x1420b21ad: or rax, rdx
    rax = t240;

    // 0x1420b21b0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7643;

    // 0x1420b21b7: or rdi, qword ptr [rbp - 0xb8]
    rdi = t241;

    // 0x1420b21c3: mov r8, qword ptr [rbp - 0x48]
    r8 = v5897;

    // 0x1420b21c7: sub r8, rax
    r8 = t242;

    // 0x1420b21ca: mov r12b, byte ptr [rbp - 0x38]
    r12 = t243;

    // 0x1420b21d1: or rdi, qword ptr [rbp - 0xc0]
    rdi = t244;

    // 0x1420b21d8: setne dil
    rdi = t245;

    // 0x1420b21dc: or dil, r12b
    rdi = t245;

    // 0x1420b21df: and dil, dl
    rdi = t246;

    // 0x1420b21e2: movzx edx, dil
    rdx = t247;

    // 0x1420b21e6: mov rdi, r10
    rdi = v8924;

    // 0x1420b21e9: or rdi, rdx
    rdi = v9164;

    // 0x1420b21ec: imul r8, rdi
    r8 = t248;

    // 0x1420b21f0: add r8, rax
    r8 = t249;

    // 0x1420b21f7: mov r8, qword ptr [rbp - 0x50]
    r8 = v5910;

    // 0x1420b21fb: sub r8, rax
    r8 = t250;

    // 0x1420b21fe: imul r8, rdi
    r8 = t251;

    // 0x1420b2202: add r8, rax
    r8 = t252;

    // 0x1420b2209: or rcx, r11
    rcx = v8906;

    // 0x1420b2210: or rdx, rcx
    rdx = v9164;

    // 0x1420b2213: mov r13, qword ptr [rbp - 0x58]
    r13 = v5678;

    // 0x1420b2217: imul rdx, r13
    rdx = t253;

    // 0x1420b2225: mov r8, rdx
    r8 = v9258;

    // 0x1420b2228: imul r8, r15
    r8 = t254;

    // 0x1420b222c: add r8, qword ptr [rbp - 0x78]
    r8 = t255;

    // 0x1420b223a: imul rdx, r12
    rdx = t256;

    // 0x1420b2242: imul r12, r13
    r12 = t257;

    // 0x1420b2246: imul r13, r15
    r13 = t258;

    // 0x1420b224a: add r12, qword ptr [rbp - 0x20]
    r12 = v9286;

    // 0x1420b224e: add r12, rdx
    r12 = t259;

    // 0x1420b2251: add r13, rdx
    r13 = t260;

    // 0x1420b2259: add r8, r12
    r8 = v9270;

    // 0x1420b225c: mov rax, r13
    rax = v9310;

    // 0x1420b225f: sub rax, r12
    rax = v9330;

    // 0x1420b2267: add rax, r8
    rax = v9322;

    // 0x1420b226e: mov rax, qword ptr [rbp - 0x90]
    rax = v6811;

    // 0x1420b2275: mov rdx, rax
    rdx = v9363;

    // 0x1420b228c: and r12, rsi
    r12 = v8982;

    // 0x1420b22ac: or r13, rax
    r13 = v9419;

    // 0x1420b22af: mov rax, qword ptr [rbp - 0x60]
    rax = v5938;

    // 0x1420b22b3: sub rax, r13
    rax = v9464;

    // 0x1420b22b6: imul rax, rdi
    rax = t261;

    // 0x1420b22ba: add rax, r13
    rax = v9474;

    // 0x1420b22c1: or r10, qword ptr [rbp - 0x30]
    r10 = v8866;

    // 0x1420b22c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5951;

    // 0x1420b22c9: mov rax, qword ptr [rbp - 0xd8]
    rax = v6912;

    // 0x1420b22d3: imul rcx, r10
    rcx = t262;

    // 0x1420b22d7: add rcx, rax
    rcx = t263;

    // 0x1420b22eb: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5953;

    // 0x1420b22f2: sub rsi, rcx
    rsi = t264;

    // 0x1420b22ff: add rdx, rsi
    rdx = t265;

    // 0x1420b2319: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6828;

    // 0x1420b2320: mov r15, r14
    r15 = v9580;

    // 0x1420b2323: xor r15, r10
    r15 = v9578;

    // 0x1420b232a: mov rcx, r15
    rcx = v9591;

    // 0x1420b2331: mov r8, r15
    r8 = v9591;

    // 0x1420b233b: imul rdx, rdi
    rdx = t266;

    // 0x1420b233f: add rsi, rdx
    rsi = t267;

    // 0x1420b2353: mov r15, r14
    r15 = v9580;

    // 0x1420b2356: xor r15, r10
    r15 = v9643;

    // 0x1420b235d: mov rcx, r15
    rcx = v9654;

    // 0x1420b2364: mov rdx, r15
    rdx = v9654;

    // 0x1420b2382: mov r12, r14
    r12 = v9580;

    // 0x1420b2385: xor r12, r15
    r12 = v9701;

    // 0x1420b238c: mov rcx, r12
    rcx = v9712;

    // 0x1420b2393: mov r10, r12
    r10 = v9712;

    // 0x1420b23be: xor r14, r8
    r14 = v9768;

    // 0x1420b23c5: mov rcx, r14
    rcx = v9777;

    // 0x1420b23cc: mov r15, r14
    r15 = v9777;

    // 0x1420b23e3: or r12, r13
    r12 = v9743;

    // 0x1420b23ff: or rdx, r12
    rdx = v9815;

    // 0x1420b2402: mov r12, qword ptr [rbp - 0x100]
    r12 = v5641;

    // 0x1420b2409: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8767;

    // 0x1420b2419: mov rax, qword ptr [rbp - 0x48]
    rax = v9179;

    // 0x1420b2422: mov rax, qword ptr [rbp - 0x50]
    rax = v9212;

    // 0x1420b242b: mov rax, qword ptr [rbp - 0x58]
    rax = v9344;

    // 0x1420b2434: mov rax, qword ptr [rbp - 0x60]
    rax = v9478;

    // 0x1420b2440: mov rax, qword ptr [rbp - 0x28]
    rax = v9520;

    // 0x1420b2457: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5966;

    // 0x1420b245e: mov rdx, rsi
    rdx = v9967;

    // 0x1420b2461: and rdx, 0xffffffffffffff00
    rdx = t268;

    // 0x1420b2468: or rcx, rdx
    rcx = v9971;

    // 0x1420b2475: imul rdx, rcx
    rdx = t269;

    // 0x1420b2479: sub rdx, rsi
    rdx = t270;

    // 0x1420b247c: mov r10, qword ptr [rbp - 0x10]
    r10 = v8499;

    // 0x1420b2484: sub rcx, rsi
    rcx = t271;

    // 0x1420b2487: add rsi, rdx
    rsi = v9967;

    // 0x1420b248a: sub rcx, rdx
    rcx = v10005;

    // 0x1420b248d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8655;

    // 0x1420b2495: add rcx, rsi
    rcx = v10013;

    // 0x1420b24a0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5979;

    // 0x1420b24a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6845;

    // 0x1420b24ab: sub rcx, rdx
    rcx = v10054;

    // 0x1420b24ae: imul rcx, rdi
    rcx = t272;

    // 0x1420b24b2: add rcx, rdx
    rcx = v10066;

    // 0x1420b24c7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7232;

    // 0x1420b24d6: add rcx, rdx
    rcx = v10091;

    // 0x1420b24d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v8233;

    // 0x1420b2502: sub rdi, rdx
    rdi = v10139;

    // 0x1420b250c: sub r9, rdx
    r9 = v10159;

    // 0x1420b250f: sub r9, rdi
    r9 = v10167;

    // 0x1420b251f: add rcx, qword ptr [rbp - 0xa0]
    rcx = t273;

    // 0x1420b2526: add rcx, rdx
    rcx = v10193;

    // 0x1420b252d: add rcx, rdi
    rcx = v10201;

    // 0x1420b253a: add rdx, rcx
    rdx = t274;

    // 0x1420b253d: add rdx, rsi
    rdx = v10223;

    // 0x1420b2552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7348;

    // 0x1420b2572: add rsi, rdx
    rsi = v10264;

    // 0x1420b2575: imul rsi, qword ptr [rbp - 0x88]
    rsi = v10266;

    // 0x1420b258d: imul rdi, qword ptr [rbp - 8]
    rdi = t275;

    // 0x1420b2592: sub rdx, rdi
    rdx = t276;

    // 0x1420b259f: lea r9, [rdx + r8]
    r9 = t277;

    // 0x1420b25a8: sub rdx, r9
    rdx = v10300;

    // 0x1420b25b5: add rax, rdx
    rax = t278;

    // 0x1420b25bc: sub rdx, rax
    rdx = v10316;

    // 0x1420b25bf: add rdx, r8
    rdx = t279;

    // 0x1420b25c6: add rcx, qword ptr [rbp - 0x98]
    rcx = v5936;

    // 0x1420b25d0: add rcx, rdi
    rcx = t280;

    // 0x1420b25d3: add rcx, r9
    rcx = v10374;

    // 0x1420b25d6: add rcx, rax
    rcx = v10382;

    // 0x1420b25d9: add rcx, rdx
    rcx = v10390;

    // 0x1420b25e6: add rax, rcx
    rax = t281;

    // 0x1420b25e9: add rax, r11
    rax = t282;

    // 0x1420b25f3: pop rbp
    rbp = v5651;

    // 0x140429295: mov rsp, r12
    rsp = v9863;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8935;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9889;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9902;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9915;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5147;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9941;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9624;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10035;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5252;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t283;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10070;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10456;

    // 0x14014ff7b: mov rax, rcx
    rax = v10450;

    // 0x14014ff88: mov r10, rsi
    r10 = v10585;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10593;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v10593;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10507;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffb1: or rax, r9
    rax = v10480;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t291;

    // 0x14014ffc9: neg rcx
    rcx = t292;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t293;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t294;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t295;

    // 0x14014fff8: imul rdx, rbx
    rdx = t296;

    // 0x140150003: sub r9, rdx
    r9 = t297;

    // 0x140150006: mov rdx, rax
    rdx = v10649;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x1403e910c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14277bd82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14277bd93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14271b276: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14271b285: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x14271b28e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t382;
    *(uint8_t*)0x7fff001fed8e = t383;
    *(uint8_t*)0x7fff001fed8d = t384;
    *(uint8_t*)0x7fff001fed8c = t385;
    *(uint8_t*)0x7fff001fed8b = t386;
    *(uint8_t*)0x7fff001fed8a = t387;
    *(uint8_t*)0x7fff001fed89 = t388;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14271b2c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6c8c7a1d5647cdd9;

    // 0x14271b2d7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6c8c7a1d5647cdda;

    // 0x14271b304: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v2902;

    // 0x14271b315: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x14271b320: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t396;
    *(uint8_t*)0x7fff001fedae = t397;
    *(uint8_t*)0x7fff001fedad = t398;
    *(uint8_t*)0x7fff001fedac = t399;
    *(uint8_t*)0x7fff001fedab = t400;
    *(uint8_t*)0x7fff001fedaa = t401;
    *(uint8_t*)0x7fff001feda9 = t402;
    *(uint64_t*)0x7fff001feda8 = v2948;

    // 0x14271b32e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x14271b339: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v2974;

    // 0x14271b355: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v2991;

    // 0x14271b360: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v3004;

    // 0x14271b372: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3019;

    // 0x14271b380: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3032;

    // 0x14271b38e: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v3045;

    // 0x14271b39c: mov qword ptr [r14 + r9], rbx
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v2989;

    // 0x14271b3d4: mov qword ptr [rbx + r9], rcx
    *(uint8_t*)0x7fff001fed77 = t389;
    *(uint8_t*)0x7fff001fed76 = t390;
    *(uint8_t*)0x7fff001fed75 = t391;
    *(uint8_t*)0x7fff001fed74 = t392;
    *(uint8_t*)0x7fff001fed73 = t393;
    *(uint8_t*)0x7fff001fed72 = t394;
    *(uint8_t*)0x7fff001fed71 = t395;
    *(uint64_t*)0x7fff001fed70 = v2902;

    // 0x14271b40c: mov qword ptr [rbx + r9], rsi
    *(uint8_t*)0x7fff001fed77 = t438;
    *(uint8_t*)0x7fff001fed76 = t439;
    *(uint8_t*)0x7fff001fed75 = t440;
    *(uint8_t*)0x7fff001fed74 = t441;
    *(uint8_t*)0x7fff001fed73 = t442;
    *(uint8_t*)0x7fff001fed72 = t443;
    *(uint8_t*)0x7fff001fed71 = t444;
    *(uint64_t*)0x7fff001fed70 = v2987;

    // 0x14271b444: mov qword ptr [r9 + rsi], rdx
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14271b47c: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v2948;

    // 0x14271b4b4: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fed77 = t445;
    *(uint8_t*)0x7fff001fed76 = t446;
    *(uint8_t*)0x7fff001fed75 = t447;
    *(uint8_t*)0x7fff001fed74 = t448;
    *(uint8_t*)0x7fff001fed73 = t449;
    *(uint8_t*)0x7fff001fed72 = t450;
    *(uint8_t*)0x7fff001fed71 = t451;
    *(uint64_t*)0x7fff001fed70 = v3017;

    // 0x14271b4f0: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed77 = t452;
    *(uint8_t*)0x7fff001fed76 = t453;
    *(uint8_t*)0x7fff001fed75 = t454;
    *(uint8_t*)0x7fff001fed74 = t455;
    *(uint8_t*)0x7fff001fed73 = t456;
    *(uint8_t*)0x7fff001fed72 = t457;
    *(uint8_t*)0x7fff001fed71 = t458;
    *(uint64_t*)0x7fff001fed70 = v3432;

    // 0x14271b52c: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed77 = t459;
    *(uint8_t*)0x7fff001fed76 = t460;
    *(uint8_t*)0x7fff001fed75 = t461;
    *(uint8_t*)0x7fff001fed74 = t462;
    *(uint8_t*)0x7fff001fed73 = t463;
    *(uint8_t*)0x7fff001fed72 = t464;
    *(uint8_t*)0x7fff001fed71 = t465;
    *(uint64_t*)0x7fff001fed70 = v3496;

    // 0x14271b57e: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed70 = v3567;

    // 0x14271b5b4: mov qword ptr [rcx + rdi], rsi
    *(uint64_t*)0x7fff001fed70 = v3548;

    // 0x14271b5ef: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3701;

    // 0x14271b602: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3728;

    // 0x14271b60a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3747;

    // 0x14271b6b7: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3944;

    // 0x14271b6c5: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x14271b6cf: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3984;

    // 0x14271b6db: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff83a5b29d10de5460;

    // 0x14271b72b: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed70 = v4086;

    // 0x14271b7d7: cmp r9, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x14271b7dd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t467;
    *(uint8_t*)0x7fff001fee2f = t467;

    // 0x14271b81b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x14271b821: mov edi, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14271b823: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = t469;

    // 0x14271b865: cmp r9, rax
    *(bytes<0>*)<sym> = t470;

    // 0x14271b86b: mov r10d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x14271b86e: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint32_t*)0x7fff001fee1c = t471;

    // 0x14271b958: movzx ecx, dl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x14271b95b: and ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x14271b95e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v4753;

    // 0x14271b96c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2868;

    // 0x14271b994: mov r15d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x14271b997: and r15d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x14271ba76: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t485;
    *(uint8_t*)0x7fff001fee46 = t486;
    *(uint8_t*)0x7fff001fee45 = t487;
    *(uint8_t*)0x7fff001fee44 = t488;
    *(uint8_t*)0x7fff001fee43 = t489;
    *(uint8_t*)0x7fff001fee42 = t490;
    *(uint8_t*)0x7fff001fee41 = t491;
    *(uint64_t*)0x7fff001fee40 = v4999;

    // 0x14271ba79: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v5088;

    // 0x14271ba7d: mov qword ptr [rdi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t499;
    *(uint8_t*)0x7fff001fee96 = t500;
    *(uint8_t*)0x7fff001fee95 = t501;
    *(uint8_t*)0x7fff001fee94 = t502;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
    *(uint64_t*)0x7fff001fee90 = v4921;

    // 0x14271ba96: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v5147;

    // 0x14271bad5: mov qword ptr [r9 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t513;
    *(uint8_t*)0x7fff001feeee = t514;
    *(uint8_t*)0x7fff001feeed = t515;
    *(uint8_t*)0x7fff001feeec = t516;
    *(uint8_t*)0x7fff001feeeb = t517;
    *(uint8_t*)0x7fff001feeea = t518;
    *(uint8_t*)0x7fff001feee9 = t519;
    *(uint64_t*)0x7fff001feee8 = v5211;

    // 0x14271bb1e: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v5048;

    // 0x14271bb25: mov ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t471;

    // 0x14271bb2b: movzx ecx, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x14271bb2e: mov edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t469;

    // 0x14271bb31: and edi, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14271bb33: or ebx, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x14271bb36: and ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t531;

    // 0x14271bb39: or ebx, edi
    *(bytes<0>*)<sym> = t532;

    // 0x14271bb4b: mov qword ptr [r9 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v5252;

    // 0x14271bb52: mov qword ptr [r9 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t540;
    *(uint8_t*)0x7fff001fefae = t541;
    *(uint8_t*)0x7fff001fefad = t542;
    *(uint8_t*)0x7fff001fefac = t543;
    *(uint8_t*)0x7fff001fefab = t544;
    *(uint8_t*)0x7fff001fefaa = t545;
    *(uint8_t*)0x7fff001fefa9 = t546;
    *(uint64_t*)0x7fff001fefa8 = v5376;

    // 0x14271bb59: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t547;
    *(uint8_t*)0x7fff001fefa6 = t548;
    *(uint8_t*)0x7fff001fefa5 = t549;
    *(uint8_t*)0x7fff001fefa4 = t550;
    *(uint8_t*)0x7fff001fefa3 = t551;
    *(uint8_t*)0x7fff001fefa2 = t552;
    *(uint8_t*)0x7fff001fefa1 = t553;
    *(uint64_t*)0x7fff001fefa0 = v5368;

    // 0x14271bb90: mov dword ptr [r9 + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0x5dc2315b;

    // 0x14271bbb7: mov dword ptr [r9 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x84fbb8e4;

    // 0x14271bbc2: mov dword ptr [r9 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x1420b16b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v5651;

    // 0x1420b16c3: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t561;
    *(uint8_t*)0x7fff001fedde = t562;
    *(uint8_t*)0x7fff001feddd = t563;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint8_t*)0x7fff001feddb = t565;
    *(uint8_t*)0x7fff001fedda = t566;
    *(uint8_t*)0x7fff001fedd9 = t567;
    *(uint64_t*)0x7fff001fedd8 = v5678;

    // 0x1420b16f0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8cbc72bd569428a;

    // 0x1420b1704: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ee2f8d4a5949c6;

    // 0x1420b170b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5740;

    // 0x1420b1719: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ee2f8d4a5949c5;

    // 0x1420b1728: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5721;

    // 0x1420b1770: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t568;
    *(uint8_t*)0x7fff001fedbe = t569;
    *(uint8_t*)0x7fff001fedbd = t570;
    *(uint8_t*)0x7fff001fedbc = t571;
    *(uint8_t*)0x7fff001fedbb = t572;
    *(uint8_t*)0x7fff001fedba = t573;
    *(uint8_t*)0x7fff001fedb9 = t574;
    *(uint64_t*)0x7fff001fedb8 = v5854;

    // 0x1420b1778: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t575;
    *(uint8_t*)0x7fff001fed96 = t576;
    *(uint8_t*)0x7fff001fed95 = t577;
    *(uint8_t*)0x7fff001fed94 = t578;
    *(uint8_t*)0x7fff001fed93 = t579;
    *(uint8_t*)0x7fff001fed92 = t580;
    *(uint8_t*)0x7fff001fed91 = t581;
    *(uint64_t*)0x7fff001fed90 = v5871;

    // 0x1420b1784: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t582;
    *(uint8_t*)0x7fff001fee06 = t583;
    *(uint8_t*)0x7fff001fee05 = t584;
    *(uint8_t*)0x7fff001fee04 = t585;
    *(uint8_t*)0x7fff001fee03 = t586;
    *(uint8_t*)0x7fff001fee02 = t587;
    *(uint8_t*)0x7fff001fee01 = t588;
    *(uint64_t*)0x7fff001fee00 = v5884;

    // 0x1420b178d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t589;
    *(uint8_t*)0x7fff001fedee = t590;
    *(uint8_t*)0x7fff001feded = t591;
    *(uint8_t*)0x7fff001fedec = t592;
    *(uint8_t*)0x7fff001fedeb = t593;
    *(uint8_t*)0x7fff001fedea = t594;
    *(uint8_t*)0x7fff001fede9 = t595;
    *(uint64_t*)0x7fff001fede8 = v5897;

    // 0x1420b1796: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5910;

    // 0x1420b17a2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t596;
    *(uint8_t*)0x7fff001fed46 = t597;
    *(uint8_t*)0x7fff001fed45 = t598;
    *(uint8_t*)0x7fff001fed44 = t599;
    *(uint8_t*)0x7fff001fed43 = t600;
    *(uint8_t*)0x7fff001fed42 = t601;
    *(uint8_t*)0x7fff001fed41 = t602;
    *(uint64_t*)0x7fff001fed40 = v5923;

    // 0x1420b17b9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t603;
    *(uint8_t*)0x7fff001fedd6 = t604;
    *(uint8_t*)0x7fff001fedd5 = t605;
    *(uint8_t*)0x7fff001fedd4 = t606;
    *(uint8_t*)0x7fff001fedd3 = t607;
    *(uint8_t*)0x7fff001fedd2 = t608;
    *(uint8_t*)0x7fff001fedd1 = t609;
    *(uint64_t*)0x7fff001fedd0 = v5938;

    // 0x1420b17cd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t610;
    *(uint8_t*)0x7fff001fed3e = t611;
    *(uint8_t*)0x7fff001fed3d = t612;
    *(uint8_t*)0x7fff001fed3c = t613;
    *(uint8_t*)0x7fff001fed3b = t614;
    *(uint8_t*)0x7fff001fed3a = t615;
    *(uint8_t*)0x7fff001fed39 = t616;
    *(uint64_t*)0x7fff001fed38 = v5953;

    // 0x1420b17dc: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t617;
    *(uint8_t*)0x7fff001fed2e = t618;
    *(uint8_t*)0x7fff001fed2d = t619;
    *(uint8_t*)0x7fff001fed2c = t620;
    *(uint8_t*)0x7fff001fed2b = t621;
    *(uint8_t*)0x7fff001fed2a = t622;
    *(uint8_t*)0x7fff001fed29 = t623;
    *(uint64_t*)0x7fff001fed28 = v5966;

    // 0x1420b17eb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t624;
    *(uint8_t*)0x7fff001fed26 = t625;
    *(uint8_t*)0x7fff001fed25 = t626;
    *(uint8_t*)0x7fff001fed24 = t627;
    *(uint8_t*)0x7fff001fed23 = t628;
    *(uint8_t*)0x7fff001fed22 = t629;
    *(uint8_t*)0x7fff001fed21 = t630;
    *(uint64_t*)0x7fff001fed20 = v5979;

    // 0x1420b17fc: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff087 = t631;
    *(uint8_t*)0x7fff001ff086 = t632;
    *(uint8_t*)0x7fff001ff085 = t633;
    *(uint8_t*)0x7fff001ff084 = t634;
    *(uint8_t*)0x7fff001ff083 = t635;
    *(uint8_t*)0x7fff001ff082 = t636;
    *(uint8_t*)0x7fff001ff081 = t637;
    *(uint64_t*)0x7fff001ff080 = v5858;

    // 0x1420b1800: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v5641;

    // 0x1420b1847: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xa3c0c4bbe4d3940e;

    // 0x1420b18b2: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x84;
    *(uint8_t*)0x7fff001fedf6 = 0xfb;
    *(uint8_t*)0x7fff001fedf5 = 0xb8;
    *(uint8_t*)0x7fff001fedf4 = 0xe4;
    *(uint8_t*)0x7fff001fedf3 = 0x5d;
    *(uint8_t*)0x7fff001fedf2 = 0xc2;
    *(uint8_t*)0x7fff001fedf1 = 0x31;
    *(uint64_t*)0x7fff001fedf0 = v5693;

    // 0x1420b18cc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v5936;

    // 0x1420b18f2: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6096;

    // 0x1420b195b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5951;

    // 0x1420b1978: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6458;

    // 0x1420b19c5: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19cf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b19fa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6548;

    // 0x1420b1a1f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a26: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a42: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1a53: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6811;

    // 0x1420b1a69: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6828;

    // 0x1420b1a82: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6845;

    // 0x1420b1aa9: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xb3;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x12;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v6912;

    // 0x1420b1aea: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6971;

    // 0x1420b1bc8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9e;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x5d;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v7232;

    // 0x1420b1c1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76334e05058f1d72;

    // 0x1420b1c2e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7348;

    // 0x1420b1ca4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t638;
    *(uint8_t*)0x7fff001fed76 = t639;
    *(uint8_t*)0x7fff001fed75 = t640;
    *(uint8_t*)0x7fff001fed74 = t641;
    *(uint8_t*)0x7fff001fed73 = t642;
    *(uint8_t*)0x7fff001fed72 = t643;
    *(uint8_t*)0x7fff001fed71 = t644;
    *(uint64_t*)0x7fff001fed70 = v7483;

    // 0x1420b1cea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t645;
    *(uint8_t*)0x7fff001fed7e = t646;
    *(uint8_t*)0x7fff001fed7d = t647;
    *(uint8_t*)0x7fff001fed7c = t648;
    *(uint8_t*)0x7fff001fed7b = t649;
    *(uint8_t*)0x7fff001fed7a = t650;
    *(uint8_t*)0x7fff001fed79 = t651;
    *(uint64_t*)0x7fff001fed78 = v7563;

    // 0x1420b1d30: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t652;
    *(uint8_t*)0x7fff001fed86 = t653;
    *(uint8_t*)0x7fff001fed85 = t654;
    *(uint8_t*)0x7fff001fed84 = t655;
    *(uint8_t*)0x7fff001fed83 = t656;
    *(uint8_t*)0x7fff001fed82 = t657;
    *(uint8_t*)0x7fff001fed81 = t658;
    *(uint64_t*)0x7fff001fed80 = v7643;

    // 0x1420b1d45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7671;

    // 0x1420b1d94: and r11d, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x1420b1d97: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t660;
    *(uint8_t*)0x7fff001fee2e = t661;
    *(uint8_t*)0x7fff001fee2d = t662;
    *(uint8_t*)0x7fff001fee2c = t663;
    *(uint8_t*)0x7fff001fee2b = t664;
    *(uint8_t*)0x7fff001fee2a = t665;
    *(uint8_t*)0x7fff001fee29 = t666;
    *(uint64_t*)0x7fff001fee28 = v7771;

    // 0x1420b1e83: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8055;

    // 0x1420b1ecd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa09ef00862ced5e8;

    // 0x1420b1ee1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8162;

    // 0x1420b1f14: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x1a;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0xa8;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x6e;
    *(uint64_t*)0x7fff001fed68 = v8233;

    // 0x1420b1fff: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8499;

    // 0x1420b204b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2d2f1af15f1ed092;

    // 0x1420b20c5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8655;

    // 0x1420b20cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t667;
    *(uint8_t*)0x7fff001fed8e = t668;
    *(uint8_t*)0x7fff001fed8d = t669;
    *(uint8_t*)0x7fff001fed8c = t670;
    *(uint8_t*)0x7fff001fed8b = t671;
    *(uint8_t*)0x7fff001fed8a = t672;
    *(uint8_t*)0x7fff001fed89 = t673;
    *(uint64_t*)0x7fff001fed88 = v8767;

    // 0x1420b2117: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t674;
    *(uint8_t*)0x7fff001fee06 = t675;
    *(uint8_t*)0x7fff001fee05 = t676;
    *(uint8_t*)0x7fff001fee04 = t677;
    *(uint8_t*)0x7fff001fee03 = t678;
    *(uint8_t*)0x7fff001fee02 = t679;
    *(uint8_t*)0x7fff001fee01 = t680;
    *(uint64_t*)0x7fff001fee00 = v8866;

    // 0x1420b2181: and r12d, 0x66d920
    *(bytes<0>*)<sym> = t681;

    // 0x1420b2191: cmp rdx, rdi
    *(bytes<0>*)<sym> = t682;

    // 0x1420b2198: or r12d, r13d
    *(bytes<0>*)<sym> = t683;

    // 0x1420b219b: cmp rdi, r8
    *(bytes<0>*)<sym> = t684;

    // 0x1420b219e: adc eax, 0
    *(bytes<0>*)<sym> = t685;

    // 0x1420b21a1: sub eax, r12d
    *(bytes<0>*)<sym> = t686;

    // 0x1420b21a4: add eax, 0x2336c90
    *(bytes<0>*)<sym> = t687;

    // 0x1420b21e2: movzx edx, dil
    *(bytes<0>*)<sym> = t688;
    *(bytes<0>*)<sym> = t689;

    // 0x1420b21f3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v9179;

    // 0x1420b2205: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t697;
    *(uint8_t*)0x7fff001fede6 = t698;
    *(uint8_t*)0x7fff001fede5 = t699;
    *(uint8_t*)0x7fff001fede4 = t700;
    *(uint8_t*)0x7fff001fede3 = t701;
    *(uint8_t*)0x7fff001fede2 = t702;
    *(uint8_t*)0x7fff001fede1 = t703;
    *(uint64_t*)0x7fff001fede0 = v9212;

    // 0x1420b220c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9231;

    // 0x1420b226a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t704;
    *(uint8_t*)0x7fff001fedde = t705;
    *(uint8_t*)0x7fff001feddd = t706;
    *(uint8_t*)0x7fff001feddc = t707;
    *(uint8_t*)0x7fff001feddb = t708;
    *(uint8_t*)0x7fff001fedda = t709;
    *(uint8_t*)0x7fff001fedd9 = t710;
    *(uint64_t*)0x7fff001fedd8 = v9344;

    // 0x1420b2292: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b229f: cmp r12, rax
    *(bytes<0>*)<sym> = v9387;

    // 0x1420b22bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t711;
    *(uint8_t*)0x7fff001fedd6 = t712;
    *(uint8_t*)0x7fff001fedd5 = t713;
    *(uint8_t*)0x7fff001fedd4 = t714;
    *(uint8_t*)0x7fff001fedd3 = t715;
    *(uint8_t*)0x7fff001fedd2 = t716;
    *(uint8_t*)0x7fff001fedd1 = t717;
    *(uint64_t*)0x7fff001fedd0 = v9478;

    // 0x1420b22da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t718;
    *(uint8_t*)0x7fff001fee0e = t719;
    *(uint8_t*)0x7fff001fee0d = t720;
    *(uint8_t*)0x7fff001fee0c = t721;
    *(uint8_t*)0x7fff001fee0b = t722;
    *(uint8_t*)0x7fff001fee0a = t723;
    *(uint8_t*)0x7fff001fee09 = t724;
    *(uint64_t*)0x7fff001fee08 = v9520;

    // 0x1420b2410: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v9865;

    // 0x1420b2414: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8935;

    // 0x1420b241d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v9889;

    // 0x1420b2426: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t739;
    *(uint8_t*)0x7fff001fee8e = t740;
    *(uint8_t*)0x7fff001fee8d = t741;
    *(uint8_t*)0x7fff001fee8c = t742;
    *(uint8_t*)0x7fff001fee8b = t743;
    *(uint8_t*)0x7fff001fee8a = t744;
    *(uint8_t*)0x7fff001fee89 = t745;
    *(uint64_t*)0x7fff001fee88 = v9902;

    // 0x1420b242f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t746;
    *(uint8_t*)0x7fff001fee96 = t747;
    *(uint8_t*)0x7fff001fee95 = t748;
    *(uint8_t*)0x7fff001fee94 = t749;
    *(uint8_t*)0x7fff001fee93 = t750;
    *(uint8_t*)0x7fff001fee92 = t751;
    *(uint8_t*)0x7fff001fee91 = t752;
    *(uint64_t*)0x7fff001fee90 = v9915;

    // 0x1420b2438: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t753;
    *(uint8_t*)0x7fff001fef2e = t754;
    *(uint8_t*)0x7fff001fef2d = t755;
    *(uint8_t*)0x7fff001fef2c = t756;
    *(uint8_t*)0x7fff001fef2b = t757;
    *(uint8_t*)0x7fff001fef2a = t758;
    *(uint8_t*)0x7fff001fef29 = t759;
    *(uint64_t*)0x7fff001fef28 = v9928;

    // 0x1420b2444: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t760;
    *(uint8_t*)0x7fff001fef36 = t761;
    *(uint8_t*)0x7fff001fef35 = t762;
    *(uint8_t*)0x7fff001fef34 = t763;
    *(uint8_t*)0x7fff001fef33 = t764;
    *(uint8_t*)0x7fff001fef32 = t765;
    *(uint8_t*)0x7fff001fef31 = t766;
    *(uint64_t*)0x7fff001fef30 = v9941;

    // 0x1420b244c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t767;
    *(uint8_t*)0x7fff001fef46 = t768;
    *(uint8_t*)0x7fff001fef45 = t769;
    *(uint8_t*)0x7fff001fef44 = t770;
    *(uint8_t*)0x7fff001fef43 = t771;
    *(uint8_t*)0x7fff001fef42 = t772;
    *(uint8_t*)0x7fff001fef41 = t773;
    *(uint64_t*)0x7fff001fef40 = v9624;

    // 0x1420b2498: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t774;
    *(uint8_t*)0x7fff001fef66 = t775;
    *(uint8_t*)0x7fff001fef65 = t776;
    *(uint8_t*)0x7fff001fef64 = t777;
    *(uint8_t*)0x7fff001fef63 = t778;
    *(uint8_t*)0x7fff001fef62 = t779;
    *(uint8_t*)0x7fff001fef61 = t780;
    *(uint64_t*)0x7fff001fef60 = v10035;

    // 0x1420b24b5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint64_t*)0x7fff001fefb0 = v10070;

    // 0x1420b2540: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v10231;

    // 0x140429298: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x14042929d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t795;

    // 0x1404292a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1404292a9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t796;
    *(uint8_t*)0x7fff001feff6 = t797;
    *(uint8_t*)0x7fff001feff5 = t798;
    *(uint8_t*)0x7fff001feff4 = t799;
    *(uint8_t*)0x7fff001feff3 = t800;
    *(uint8_t*)0x7fff001feff2 = t801;
    *(uint8_t*)0x7fff001feff1 = t802;
    *(uint64_t*)0x7fff001feff0 = v10462;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t803;
    *(uint8_t*)0x7fff001fefee = t804;
    *(uint8_t*)0x7fff001fefed = t805;
    *(uint8_t*)0x7fff001fefec = t806;
    *(uint8_t*)0x7fff001fefeb = t807;
    *(uint8_t*)0x7fff001fefea = t808;
    *(uint8_t*)0x7fff001fefe9 = t809;
    *(uint64_t*)0x7fff001fefe8 = v10470;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t810;
    *(uint8_t*)0x7fff001fefe6 = t811;
    *(uint8_t*)0x7fff001fefe5 = t812;
    *(uint8_t*)0x7fff001fefe4 = t813;
    *(uint8_t*)0x7fff001fefe3 = t814;
    *(uint8_t*)0x7fff001fefe2 = t815;
    *(uint8_t*)0x7fff001fefe1 = t816;
    *(uint64_t*)0x7fff001fefe0 = v10502;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t817;
    *(uint8_t*)0x7fff001fefde = t818;
    *(uint8_t*)0x7fff001fefdd = t819;
    *(uint8_t*)0x7fff001fefdc = t820;
    *(uint8_t*)0x7fff001fefdb = t821;
    *(uint8_t*)0x7fff001fefda = t822;
    *(uint8_t*)0x7fff001fefd9 = t823;
    *(uint64_t*)0x7fff001fefd8 = v10500;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xc0a0556920170f5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xc0a0556920170f5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xc0a0556920170f5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xc0a0556920170f60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xc0a0556920170f62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xc0a0556920170f64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xc0a0556920170f66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xc0a0556920170f68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xc0a0556920170f6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xc0a0556920170f6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xc0a0556920170f6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xc0a0556920170f70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xc0a0556920170f72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xc0a0556920170f74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xc0a0556920170f76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xc0a0556920170f78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xc0a0556920170f7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xc0a0556920170f7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xc0a0556920170f7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xc0a0556920170f80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xc0a0556920170f82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xc0a0556920170f84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xc0a0556920170f86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xc0a0556920170f88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xc0a0556920170f8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xc0a0556920170f8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xc0a0556920170f8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xc0a0556920170f90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xc0a0556920170f92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xc0a0556920170f94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xc0a0556920170f96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xc0a0556920170f98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xc0a0556920170f9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xc0a0556920170f9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xc0a0556920170f9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xc0a0556920170fa0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xc0a0556920170fa2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xc0a0556920170fa4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xc0a0556920170fa6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xc0a0556920170fa8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xc0a0556920170faa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;
```
