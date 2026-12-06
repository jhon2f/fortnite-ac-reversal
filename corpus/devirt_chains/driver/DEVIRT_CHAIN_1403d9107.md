# Devirtualized pseudocode — chain driver_1403d9107

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9107` |
| seed | `0xd758886cf0dceba` |
| insns_emulated | `3652` |
| expected_insns | `948` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcea506235f8c5228` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1078 |
| raw mem_writes | 7023 |
| stmts after lifting | 3521 |
| constant-only writes before fold | 1977 |
| constant-only writes after fold  | 1977 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 1074 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0xc0cb3e3546809b42
   rcx = 0x319ff9e398c44e5f
   rdx = 0x0
   r12 = 0x4328290f3748dc60
   r13 = 0x0
   rsp = 0x7fff001fec88
   rip = 0xcea506235f8c522a
```

## CSE common sub-expressions

```
    t1 = (v4242 ^ v4238)
    t2 = (v4244 * v4238)
    t3 = (v4255 >> 0x3c)
    t4 = (v4264 >> 0x20)
    t5 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
    t6 = (v4273 ^ v4251)
    t7 = (v4300 * v4238)
    t8 = (v4313 ^ v4311)
    t9 = (v4317 * v4311)
   t10 = (v4328 >> 0x3c)
   t11 = (v4337 >> 0x20)
   t12 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t13 = (v4346 ^ v4324)
   t14 = (v4353 * v4311)
   t15 = (v4307 ^ v4360)
   t16 = (v4371 ^ v4364)
   t17 = (v4382 ^ v4380)
   t18 = (v4384 * v4380)
   t19 = (v4395 >> 0x3c)
   t20 = (v4404 >> 0x20)
   t21 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t22 = (v4413 ^ v4391)
   t23 = (v4420 * v4380)
   t24 = (v4427 ^ v4360)
   t25 = (v4315 ^ v4438)
   t26 = (v4440 * v4438)
   t27 = (v4451 >> 0x3c)
   t28 = (v4460 >> 0x20)
   t29 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t30 = (v4476 ^ v4431)
   t31 = (v4478 | v4373)
   t32 = (v4469 ^ v4447)
   t33 = (v4492 * v4438)
   t34 = (v4499 ^ v4360)
   t35 = (v4510 ^ v4503)
   t36 = (v4512 | v4485)
   t37 = concat(0x0, ((v4534 == 0) ? 0x1 : 0x0))
   t38 = zext<?>(v4574)
   t39 = (v4521 * v4582)
   t40 = (v4834 - v4808)
   t41 = (v4844 + v4808)
   t42 = (v5065 - v5057)
   t43 = (v5075 + v5067)
   t44 = (v5101 ^ v5097)
   t45 = (v5103 * v5097)
   t46 = (v5114 >> 0x3c)
   t47 = (v5123 >> 0x20)
   t48 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t49 = (v5141 ^ v5139)
   t50 = (v5143 * v5139)
   t51 = (v5154 >> 0x3c)
   t52 = (v5163 >> 0x20)
   t53 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t54 = (v5132 ^ v5110)
   t55 = (v5179 * v5097)
   t56 = (v5172 ^ v5150)
   t57 = (v5190 * v5139)
   t58 = (v5186 ^ v5197)
   t59 = (v5208 ^ v5201)
   t60 = (v5219 ^ v5217)
   t61 = (v5221 * v5217)
   t62 = (v5232 >> 0x3c)
   t63 = (v5241 >> 0x20)
   t64 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t65 = (v5250 ^ v5228)
   t66 = (v5257 * v5217)
   t67 = (v5264 ^ v5197)
   t68 = (v5275 ^ v5268)
   t69 = (v5286 ^ v5284)
   t70 = (v5288 * v5284)
   t71 = (v5299 >> 0x3c)
   t72 = (v5308 >> 0x20)
   t73 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t74 = (v5277 | v5210)
   t75 = (v5317 ^ v5295)
   t76 = (v5331 * v5284)
   t77 = (v5338 ^ v5197)
   t78 = (v5349 ^ v5342)
   t79 = (v5382 - v5089)
   t80 = (v5351 | v5324)
   t81 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5420)
   t83 = (v5430 ^ v5428)
   t84 = (v5432 * v5428)
   t85 = (v5443 >> 0x3c)
   t86 = (v5452 >> 0x20)
   t87 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t88 = (v5461 ^ v5439)
   t89 = (v5468 * v5428)
   t90 = (v5475 ^ v5197)
   t91 = (v5497 - v5089)
   t92 = (v5499 - v5405)
   t93 = (v5515 + v5507)
   t94 = (v5529 ^ v5525)
   t95 = (v5531 * v5525)
   t96 = (v5542 >> 0x3c)
   t97 = (v5551 >> 0x20)
   t98 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
   t99 = (v5560 ^ v5538)
  t100 = (v5576 ^ v5574)
  t101 = (v5578 * v5574)
  t102 = (v5589 >> 0x3c)
  t103 = (v5598 >> 0x20)
  t104 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
  t105 = (v5567 * v5525)
  t106 = (v5607 ^ v5585)
  t107 = (v5618 * v5574)
  t108 = (v5614 ^ v5625)
  t109 = (v5638 ^ v5636)
  t110 = (v5640 * v5636)
  t111 = (v5651 >> 0x3c)
  t112 = (v5660 >> 0x20)
  t113 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t114 = (v5676 ^ v5629)
  t115 = (v5669 ^ v5647)
  t116 = (v5685 * v5636)
  t117 = (v5692 ^ v5625)
  t118 = (v5703 ^ v5696)
  t119 = (v5705 | v5678)
  t120 = (v5721 ^ v5719)
  t121 = (v5723 * v5719)
  t122 = (v5734 >> 0x3c)
  t123 = (v5743 >> 0x20)
  t124 = (v5745 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
  t125 = (v5752 ^ v5730)
  t126 = (v5759 * v5719)
  t127 = (v5766 ^ v5625)
  t128 = (v5777 ^ v5770)
  t129 = (v5517 * v5421)
  t130 = (v5405 + v5786)
  t131 = (v5812 + v5089)
  t132 = (v5822 - v5814)
  t133 = (v5779 | v5712)
  t134 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
  t135 = (v5884 ^ v5882)
  t136 = (v5886 * v5882)
  t137 = (v5897 >> 0x3c)
  t138 = (v5906 >> 0x20)
  t139 = (v5908 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
  t140 = zext<?>(v5939)
  t141 = (v5915 ^ v5893)
  t142 = (v5947 * v5882)
  t143 = (v5954 ^ v5625)
  t144 = (v5965 - v5089)
  t145 = (v5967 - v5405)
  t146 = (v5975 - v5786)
  t147 = (v5983 - v5845)
  t148 = (v5999 + v5991)
  t149 = (v5814 + v3558)
  t150 = (v6009 + v5845)
  t151 = (v6025 + v6017)
  t152 = (v6001 * v5940)
  t153 = (v6027 + v6035)
  t154 = (v6060 & v6062)
  t155 = (v6064 + v6064)
  t156 = (v6079 + v6062)
  t157 = (v6081 - v6071)
  t158 = (v6133 | v5421)
  t159 = (v6153 | v6155)
  t160 = (v6157 | v6113)
  t161 = (v6171 * v6103)
  t162 = (v6179 & v6177)
  t163 = (v6089 & v6177)
  t164 = (v6195 >> 0x26)
  t165 = (v6062 >> 0x25)
  t166 = zext<?>(v6211)
  t167 = zext<?>(v6227)
  t168 = (v6091 & v6177)
  t169 = zext<?>(v6251)
  t170 = zext<?>(v6260)
  t171 = (v6261 << 0x26)
  t172 = (v6276 + v6269)
  t173 = (v6284 - v6173)
  t174 = (v6103 - v6173)
  t175 = (v6308 + v6318)
  t176 = (v6300 - v6318)
  t177 = (v6330 * v6039)
  t178 = (v6351 + v6322)
  t179 = (v6376 - v6369)
  t180 = (v6386 + v6378)
  t181 = (v6406 | v5421)
  t182 = (v6413 | v6338)
  t183 = (v6427 | v6155)
  t184 = (v6429 | v6436)
  t185 = (v6388 * v6438)
  t186 = (v6398 + v6445)
  t187 = concat(extract<63:8>(v6449), 0x1)
  t188 = concat(extract<63:8>(v6449), 0x0)
  t189 = (v6600 * v6593)
  t190 = (v6637 * v6639)
  t191 = (v6645 * v6639)
  t192 = (v6639 * v6629)
  t193 = (v6629 - v6651)
  t194 = -(v6655)
  t195 = (v6655 + v6679)
  t196 = (v6663 - v6679)
  t197 = (v6691 * v6420)
  t198 = (v6699 + v6683)
  t199 = (v6726 * v6593)
  t200 = (v6761 * v6593)
  t201 = (v6803 - v6796)
  t202 = (v6813 + v6805)
  t203 = (v6815 * v6438)
  t204 = (v6829 + v6823)
  t205 = (v6860 * v6593)
  t206 = (v6895 * v6593)
  t207 = (v6930 * v6593)
  t208 = (v6970 - v6963)
  t209 = (v6972 + v6980)
  t210 = (v6164 * v6982)
  t211 = (v6994 - v6990)
  t212 = (v6996 - v6963)
  t213 = (v7004 + v6980)
  t214 = (v6982 - v7020)
  t215 = (v7024 - v6990)
  t216 = (v6990 + v6963)
  t217 = (v7040 + v7020)
  t218 = (v7056 + v7048)
  t219 = (v7032 * v7066)
  t220 = (v7058 + v7068)
  t221 = (v5958 - v7158)
  t222 = (v7150 * v7174)
  t223 = (v7166 - v7176)
  t224 = (v7188 + v7180)
  t225 = (v7198 + v7176)
  t226 = (v7214 + v7206)
  t227 = (v7190 * v7066)
  t228 = (v7216 + v7224)
  t229 = (v7278 + v5479)
  t230 = (v7300 - v7296)
  t231 = (v7316 + v7308)
  t232 = (v7318 * v5421)
  t233 = (v7340 + v7326)
  t234 = (v7400 + v6647)
  t235 = (v6647 - v7410)
  t236 = (v7422 + v7414)
  t237 = (v7424 * v7174)
  t238 = (v7414 - v7432)
  t239 = (v7444 + v7436)
  t240 = (v7436 - v7454)
  t241 = (v7466 + v7458)
  t242 = (v7468 * v7066)
  t243 = (v6641 + v7256)
  t244 = (v7480 + v7410)
  t245 = (v7488 + v7432)
  t246 = (v7496 + v7454)
  t247 = (v7504 + v7476)
  t248 = (v7520 + v7512)
  t249 = (v7522 + v6041)
  t250 = zext<?>(v8346)
  t251 = zext<?>(v8423)
  t252 = zext<?>(v8500)
  t253 = zext<?>(v8653)
  t254 = zext<?>(v8882)
  t255 = zext<?>(v8921)
  t256 = zext<?>(v8998)
  t257 = zext<?>(v9113)
  t258 = zext<?>(v9152)
  t259 = zext<?>(v9191)
  t260 = (v9513 ^ v9325)
  t261 = (v9739 * v9737)
  t262 = (v9745 >> 0x20)
  t263 = (v9754 >> 0x3c)
  t264 = (v9747 >> (zext<64>(extract<7:0>(v9756)) & 0x3f))
  t265 = (v9763 ^ v9741)
  t266 = (v9770 * v9737)
  t267 = (v9777 ^ v9735)
  t268 = (v9788 * v9781)
  t269 = (v9794 ^ v9735)
  t270 = (v9796 ^ v9790)
  t271 = (v9810 * v9781)
  t272 = (v9816 ^ v9812)
  t273 = (v9825 * v9781)
  t274 = (v9831 - v9827)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v3571)
  t360 = extract<55:48>(v3571)
  t361 = extract<47:40>(v3571)
  t362 = extract<39:32>(v3571)
  t363 = extract<31:24>(v3571)
  t364 = extract<23:16>(v3571)
  t365 = extract<15:8>(v3571)
  t366 = extract<63:56>(v3584)
  t367 = extract<55:48>(v3584)
  t368 = extract<47:40>(v3584)
  t369 = extract<39:32>(v3584)
  t370 = extract<31:24>(v3584)
  t371 = extract<23:16>(v3584)
  t372 = extract<15:8>(v3584)
  t373 = extract<63:56>(v3610)
  t374 = extract<55:48>(v3610)
  t375 = extract<47:40>(v3610)
  t376 = extract<39:32>(v3610)
  t377 = extract<31:24>(v3610)
  t378 = extract<23:16>(v3610)
  t379 = extract<15:8>(v3610)
  t380 = extract<63:56>(v3623)
  t381 = extract<55:48>(v3623)
  t382 = extract<47:40>(v3623)
  t383 = extract<39:32>(v3623)
  t384 = extract<31:24>(v3623)
  t385 = extract<23:16>(v3623)
  t386 = extract<15:8>(v3623)
  t387 = extract<63:56>(v3636)
  t388 = extract<55:48>(v3636)
  t389 = extract<47:40>(v3636)
  t390 = extract<39:32>(v3636)
  t391 = extract<31:24>(v3636)
  t392 = extract<23:16>(v3636)
  t393 = extract<15:8>(v3636)
  t394 = extract<63:56>(v3649)
  t395 = extract<55:48>(v3649)
  t396 = extract<47:40>(v3649)
  t397 = extract<39:32>(v3649)
  t398 = extract<31:24>(v3649)
  t399 = extract<23:16>(v3649)
  t400 = extract<15:8>(v3649)
  t401 = extract<63:56>(v3662)
  t402 = extract<55:48>(v3662)
  t403 = extract<47:40>(v3662)
  t404 = extract<39:32>(v3662)
  t405 = extract<31:24>(v3662)
  t406 = extract<23:16>(v3662)
  t407 = extract<15:8>(v3662)
  t408 = extract<63:56>(v3675)
  t409 = extract<55:48>(v3675)
  t410 = extract<47:40>(v3675)
  t411 = extract<39:32>(v3675)
  t412 = extract<31:24>(v3675)
  t413 = extract<23:16>(v3675)
  t414 = extract<15:8>(v3675)
  t415 = extract<63:56>(v3688)
  t416 = extract<55:48>(v3688)
  t417 = extract<47:40>(v3688)
  t418 = extract<39:32>(v3688)
  t419 = extract<31:24>(v3688)
  t420 = extract<23:16>(v3688)
  t421 = extract<15:8>(v3688)
  t422 = extract<63:56>(v3701)
  t423 = extract<55:48>(v3701)
  t424 = extract<47:40>(v3701)
  t425 = extract<39:32>(v3701)
  t426 = extract<31:24>(v3701)
  t427 = extract<23:16>(v3701)
  t428 = extract<15:8>(v3701)
  t429 = extract<63:56>(v3714)
  t430 = extract<55:48>(v3714)
  t431 = extract<47:40>(v3714)
  t432 = extract<39:32>(v3714)
  t433 = extract<31:24>(v3714)
  t434 = extract<23:16>(v3714)
  t435 = extract<15:8>(v3714)
  t436 = (extract<31:0>(v4572) & 0x1)
  t437 = extract<63:56>(v4575)
  t438 = extract<55:48>(v4575)
  t439 = extract<47:40>(v4575)
  t440 = extract<39:32>(v4575)
  t441 = extract<31:24>(v4574)
  t442 = extract<23:16>(v4574)
  t443 = extract<15:8>(v4574)
  t444 = (extract<31:0>(v5418) & 0x1)
  t445 = extract<63:56>(v5479)
  t446 = extract<55:48>(v5479)
  t447 = extract<47:40>(v5479)
  t448 = extract<39:32>(v5479)
  t449 = extract<31:24>(v5479)
  t450 = extract<23:16>(v5479)
  t451 = extract<15:8>(v5479)
  t452 = extract<63:56>(v5421)
  t453 = extract<55:48>(v5421)
  t454 = extract<47:40>(v5421)
  t455 = extract<39:32>(v5421)
  t456 = extract<31:24>(v5420)
  t457 = extract<23:16>(v5420)
  t458 = extract<15:8>(v5420)
  t459 = (extract<31:0>(v5880) & 0x1)
  t460 = extract<63:56>(v6041)
  t461 = extract<55:48>(v6041)
  t462 = extract<47:40>(v6041)
  t463 = extract<39:32>(v6041)
  t464 = extract<31:24>(v6041)
  t465 = extract<23:16>(v6041)
  t466 = extract<15:8>(v6041)
  t467 = extract<63:56>(v6135)
  t468 = extract<55:48>(v6135)
  t469 = extract<47:40>(v6135)
  t470 = extract<39:32>(v6135)
  t471 = extract<31:24>(v6135)
  t472 = extract<23:16>(v6135)
  t473 = extract<15:8>(v6135)
  t474 = (extract<31:0>(v6204) & 0x1220d0d)
  t475 = (v6188 - v6181)
  t476 = (extract<31:0>(v6197) + zext<?>(v6221))
  t477 = (v6188 - v6236)
  t478 = (v6227 - (v6211 + zext<?>(v6245)))
  t479 = (v6251 + 0x910686)
  t480 = extract<63:56>(v6039)
  t481 = extract<55:48>(v6039)
  t482 = extract<47:40>(v6039)
  t483 = extract<39:32>(v6039)
  t484 = extract<31:24>(v5939)
  t485 = extract<23:16>(v5939)
  t486 = extract<15:8>(v5939)
  t487 = extract<63:56>(v6540)
  t488 = extract<55:48>(v6540)
  t489 = extract<47:40>(v6540)
  t490 = extract<39:32>(v6540)
  t491 = extract<31:24>(v6540)
  t492 = extract<23:16>(v6540)
  t493 = extract<15:8>(v6540)
  t494 = extract<63:56>(v6363)
  t495 = extract<55:48>(v6363)
  t496 = extract<47:40>(v6363)
  t497 = extract<39:32>(v6363)
  t498 = extract<31:24>(v6363)
  t499 = extract<23:16>(v6363)
  t500 = extract<15:8>(v6363)
  t501 = extract<63:56>(v6449)
  t502 = extract<55:48>(v6449)
  t503 = extract<47:40>(v6449)
  t504 = extract<39:32>(v6449)
  t505 = extract<31:24>(v6449)
  t506 = extract<23:16>(v6449)
  t507 = extract<15:8>(v6449)
  t508 = extract<63:56>(v6606)
  t509 = extract<55:48>(v6606)
  t510 = extract<47:40>(v6606)
  t511 = extract<39:32>(v6606)
  t512 = extract<31:24>(v6606)
  t513 = extract<23:16>(v6606)
  t514 = extract<15:8>(v6606)
  t515 = extract<63:56>(v6703)
  t516 = extract<55:48>(v6703)
  t517 = extract<47:40>(v6703)
  t518 = extract<39:32>(v6703)
  t519 = extract<31:24>(v6703)
  t520 = extract<23:16>(v6703)
  t521 = extract<15:8>(v6703)
  t522 = extract<63:56>(v6738)
  t523 = extract<55:48>(v6738)
  t524 = extract<47:40>(v6738)
  t525 = extract<39:32>(v6738)
  t526 = extract<31:24>(v6738)
  t527 = extract<23:16>(v6738)
  t528 = extract<15:8>(v6738)
  t529 = extract<63:56>(v6773)
  t530 = extract<55:48>(v6773)
  t531 = extract<47:40>(v6773)
  t532 = extract<39:32>(v6773)
  t533 = extract<31:24>(v6773)
  t534 = extract<23:16>(v6773)
  t535 = extract<15:8>(v6773)
  t536 = extract<63:56>(v6837)
  t537 = extract<55:48>(v6837)
  t538 = extract<47:40>(v6837)
  t539 = extract<39:32>(v6837)
  t540 = extract<31:24>(v6837)
  t541 = extract<23:16>(v6837)
  t542 = extract<15:8>(v6837)
  t543 = extract<63:56>(v6872)
  t544 = extract<55:48>(v6872)
  t545 = extract<47:40>(v6872)
  t546 = extract<39:32>(v6872)
  t547 = extract<31:24>(v6872)
  t548 = extract<23:16>(v6872)
  t549 = extract<15:8>(v6872)
  t550 = extract<63:56>(v6907)
  t551 = extract<55:48>(v6907)
  t552 = extract<47:40>(v6907)
  t553 = extract<39:32>(v6907)
  t554 = extract<31:24>(v6907)
  t555 = extract<23:16>(v6907)
  t556 = extract<15:8>(v6907)
  t557 = extract<63:56>(v6942)
  t558 = extract<55:48>(v6942)
  t559 = extract<47:40>(v6942)
  t560 = extract<39:32>(v6942)
  t561 = extract<31:24>(v6942)
  t562 = extract<23:16>(v6942)
  t563 = extract<15:8>(v6942)
  t564 = extract<63:56>(v7072)
  t565 = extract<55:48>(v7072)
  t566 = extract<47:40>(v7072)
  t567 = extract<39:32>(v7072)
  t568 = extract<31:24>(v7072)
  t569 = extract<23:16>(v7072)
  t570 = extract<15:8>(v7072)
  t571 = extract<63:56>(v7228)
  t572 = extract<55:48>(v7228)
  t573 = extract<47:40>(v7228)
  t574 = extract<39:32>(v7228)
  t575 = extract<31:24>(v7228)
  t576 = extract<23:16>(v7228)
  t577 = extract<15:8>(v7228)
  t578 = extract<63:56>(v7348)
  t579 = extract<55:48>(v7348)
  t580 = extract<47:40>(v7348)
  t581 = extract<39:32>(v7348)
  t582 = extract<31:24>(v7348)
  t583 = extract<23:16>(v7348)
  t584 = extract<15:8>(v7348)
  t585 = extract<63:56>(v7566)
  t586 = extract<55:48>(v7566)
  t587 = extract<47:40>(v7566)
  t588 = extract<39:32>(v7566)
  t589 = extract<31:24>(v7566)
  t590 = extract<23:16>(v7566)
  t591 = extract<15:8>(v7566)
  t592 = extract<63:56>(v7572)
  t593 = extract<55:48>(v7572)
  t594 = extract<47:40>(v7572)
  t595 = extract<39:32>(v7572)
  t596 = extract<31:24>(v7572)
  t597 = extract<23:16>(v7572)
  t598 = extract<15:8>(v7572)
  t599 = extract<63:56>(v7576)
  t600 = extract<55:48>(v7576)
  t601 = extract<47:40>(v7576)
  t602 = extract<39:32>(v7576)
  t603 = extract<31:24>(v7576)
  t604 = extract<23:16>(v7576)
  t605 = extract<15:8>(v7576)
  t606 = extract<63:56>(v7578)
  t607 = extract<55:48>(v7578)
  t608 = extract<47:40>(v7578)
  t609 = extract<39:32>(v7578)
  t610 = extract<31:24>(v7578)
  t611 = extract<23:16>(v7578)
  t612 = extract<15:8>(v7578)
  t613 = extract<63:56>(v7586)
  t614 = extract<55:48>(v7586)
  t615 = extract<47:40>(v7586)
  t616 = extract<39:32>(v7586)
  t617 = extract<31:24>(v7586)
  t618 = extract<23:16>(v7586)
  t619 = extract<15:8>(v7586)
  t620 = extract<63:56>(v7616)
  t621 = extract<55:48>(v7616)
  t622 = extract<47:40>(v7616)
  t623 = extract<39:32>(v7616)
  t624 = extract<31:24>(v7616)
  t625 = extract<23:16>(v7616)
  t626 = extract<15:8>(v7616)
  t627 = extract<63:56>(v7596)
  t628 = extract<55:48>(v7596)
  t629 = extract<47:40>(v7596)
  t630 = extract<39:32>(v7596)
  t631 = extract<31:24>(v7596)
  t632 = extract<23:16>(v7596)
  t633 = extract<15:8>(v7596)
  t634 = extract<63:56>(v7600)
  t635 = extract<55:48>(v7600)
  t636 = extract<47:40>(v7600)
  t637 = extract<39:32>(v7600)
  t638 = extract<31:24>(v7600)
  t639 = extract<23:16>(v7600)
  t640 = extract<15:8>(v7600)
  t641 = extract<63:56>(v7602)
  t642 = extract<55:48>(v7602)
  t643 = extract<47:40>(v7602)
  t644 = extract<39:32>(v7602)
  t645 = extract<31:24>(v7602)
  t646 = extract<23:16>(v7602)
  t647 = extract<15:8>(v7602)
  t648 = extract<63:56>(v7608)
  t649 = extract<55:48>(v7608)
  t650 = extract<47:40>(v7608)
  t651 = extract<39:32>(v7608)
  t652 = extract<31:24>(v7608)
  t653 = extract<23:16>(v7608)
  t654 = extract<15:8>(v7608)
  t655 = extract<63:56>(v7988)
  t656 = extract<55:48>(v7988)
  t657 = extract<47:40>(v7988)
  t658 = extract<39:32>(v7988)
  t659 = extract<31:24>(v7988)
  t660 = extract<23:16>(v7988)
  t661 = extract<15:8>(v7988)
  t662 = extract<63:56>(v7618)
  t663 = extract<55:48>(v7618)
  t664 = extract<47:40>(v7618)
  t665 = extract<39:32>(v7618)
  t666 = extract<31:24>(v7618)
  t667 = extract<23:16>(v7618)
  t668 = extract<15:8>(v7618)
  t669 = extract<63:56>(v7622)
  t670 = extract<55:48>(v7622)
  t671 = extract<47:40>(v7622)
  t672 = extract<39:32>(v7622)
  t673 = extract<31:24>(v7622)
  t674 = extract<23:16>(v7622)
  t675 = extract<15:8>(v7622)
  t676 = concat(v7679, v7680, v7681, v7682, v7683, v7684, v7685, v7686, v7660, v7661, v7662, v7663, v7664, v7665, v7666, v7667)
  t677 = concat(v7709, v7710, v7711, v7712, v7713, v7714, v7715, v7716, v7690, v7691, v7692, v7693, v7694, v7695, v7696, v7697)
  t678 = concat(v7750, v7751, v7752, v7753, v7754, v7755, v7756, v7757, v7739, v7740, v7741, v7742, v7743, v7744, v7745, v7746)
  t679 = concat(v7856, v7857, v7858, v7859, v7860, v7861, v7862, v7863, v7818, v7819, v7820, v7821, v7822, v7823, v7824, v7825)
  t680 = concat(v8046, v8047, v8048, v8049, v8050, v8051, v8052, v8053, v8035, v8036, v8037, v8038, v8039, v8040, v8041, v8042)
  t681 = concat(v8068, v8069, v8070, v8071, v8072, v8073, v8074, v8075, v8057, v8058, v8059, v8060, v8061, v8062, v8063, v8064)
  t682 = concat(v8109, v8110, v8111, v8112, v8113, v8114, v8115, v8116, v8090, v8091, v8092, v8093, v8094, v8095, v8096, v8097)
  t683 = concat(v8169, v8170, v8171, v8172, v8173, v8174, v8175, v8176, v8150, v8151, v8152, v8153, v8154, v8155, v8156, v8157)
  t684 = concat(v8199, v8200, v8201, v8202, v8203, v8204, v8205, v8206, v8180, v8181, v8182, v8183, v8184, v8185, v8186, v8187)
  t685 = concat(v8210, v8211, v8212, v8213, v8214, v8215, v8216, v8217, v8191, v8192, v8193, v8194, v8195, v8196, v8197, v8198)
  t686 = extract<63:56>(v9341)
  t687 = extract<55:48>(v9341)
  t688 = extract<47:40>(v9341)
  t689 = extract<39:32>(v9341)
  t690 = extract<31:24>(v9341)
  t691 = extract<23:16>(v9341)
  t692 = extract<15:8>(v9341)
  t693 = extract<63:56>(v9329)
  t694 = extract<55:48>(v9329)
  t695 = extract<47:40>(v9329)
  t696 = extract<39:32>(v9329)
  t697 = extract<31:24>(v9329)
  t698 = extract<23:16>(v9329)
  t699 = extract<15:8>(v9329)
  t700 = extract<63:56>(v9339)
  t701 = extract<55:48>(v9339)
  t702 = extract<47:40>(v9339)
  t703 = extract<39:32>(v9339)
  t704 = extract<31:24>(v9339)
  t705 = extract<23:16>(v9339)
  t706 = extract<15:8>(v9339)
  t707 = extract<63:56>(v9327)
  t708 = extract<55:48>(v9327)
  t709 = extract<47:40>(v9327)
  t710 = extract<39:32>(v9327)
  t711 = extract<31:24>(v9327)
  t712 = extract<23:16>(v9327)
  t713 = extract<15:8>(v9327)
  t714 = extract<63:56>(v9331)
  t715 = extract<55:48>(v9331)
  t716 = extract<47:40>(v9331)
  t717 = extract<39:32>(v9331)
  t718 = extract<31:24>(v9331)
  t719 = extract<23:16>(v9331)
  t720 = extract<15:8>(v9331)
  t721 = extract<63:56>(v9347)
  t722 = extract<55:48>(v9347)
  t723 = extract<47:40>(v9347)
  t724 = extract<39:32>(v9347)
  t725 = extract<31:24>(v9347)
  t726 = extract<23:16>(v9347)
  t727 = extract<15:8>(v9347)
  t728 = extract<63:56>(v9343)
  t729 = extract<55:48>(v9343)
  t730 = extract<47:40>(v9343)
  t731 = extract<39:32>(v9343)
  t732 = extract<31:24>(v9343)
  t733 = extract<23:16>(v9343)
  t734 = extract<15:8>(v9343)
  t735 = extract<63:56>(v9345)
  t736 = extract<55:48>(v9345)
  t737 = extract<47:40>(v9345)
  t738 = extract<39:32>(v9345)
  t739 = extract<31:24>(v9345)
  t740 = extract<23:16>(v9345)
  t741 = extract<15:8>(v9345)
  t742 = extract<63:56>(v9515)
  t743 = extract<55:48>(v9515)
  t744 = extract<47:40>(v9515)
  t745 = extract<39:32>(v9515)
  t746 = extract<31:24>(v9515)
  t747 = extract<23:16>(v9515)
  t748 = extract<15:8>(v9515)
  t749 = extract<63:56>(v9325)
  t750 = extract<55:48>(v9325)
  t751 = extract<47:40>(v9325)
  t752 = extract<39:32>(v9325)
  t753 = extract<31:24>(v9325)
  t754 = extract<23:16>(v9325)
  t755 = extract<15:8>(v9325)
  t756 = extract<63:56>(v9349)
  t757 = extract<55:48>(v9349)
  t758 = extract<47:40>(v9349)
  t759 = extract<39:32>(v9349)
  t760 = extract<31:24>(v9349)
  t761 = extract<23:16>(v9349)
  t762 = extract<15:8>(v9349)
  t763 = extract<63:56>(v9631)
  t764 = extract<55:48>(v9631)
  t765 = extract<47:40>(v9631)
  t766 = extract<39:32>(v9631)
  t767 = extract<31:24>(v9631)
  t768 = extract<23:16>(v9631)
  t769 = extract<15:8>(v9631)
  t770 = extract<63:56>(v9663)
  t771 = extract<55:48>(v9663)
  t772 = extract<47:40>(v9663)
  t773 = extract<39:32>(v9663)
  t774 = extract<31:24>(v9663)
  t775 = extract<23:16>(v9663)
  t776 = extract<15:8>(v9663)
  t777 = extract<63:56>(v9661)
  t778 = extract<55:48>(v9661)
  t779 = extract<47:40>(v9661)
  t780 = extract<39:32>(v9661)
  t781 = extract<31:24>(v9661)
  t782 = extract<23:16>(v9661)
  t783 = extract<15:8>(v9661)
  t784 = extract<7:0>(v9827)
  t785 = (0x2 * extract<7:0>(v9827))
  t786 = (0x3 * extract<7:0>(v9827))
  t787 = (0x4 * extract<7:0>(v9827))
  t788 = (0x5 * extract<7:0>(v9827))
  t789 = (0x6 * extract<7:0>(v9827))
  t790 = (0x7 * extract<7:0>(v9827))
  t791 = (0x8 * extract<7:0>(v9827))
  t792 = (0x9 * extract<7:0>(v9827))
  t793 = (0xa * extract<7:0>(v9827))
  t794 = (0xb * extract<7:0>(v9827))
  t795 = (0xc * extract<7:0>(v9827))
  t796 = (0xd * extract<7:0>(v9827))
  t797 = (0xe * extract<7:0>(v9827))
  t798 = (0xf * extract<7:0>(v9827))
  t799 = (0x10 * extract<7:0>(v9827))
  t800 = (0x11 * extract<7:0>(v9827))
  t801 = (0x12 * extract<7:0>(v9827))
  t802 = (0x13 * extract<7:0>(v9827))
  t803 = (0x14 * extract<7:0>(v9827))
  t804 = (0x15 * extract<7:0>(v9827))
  t805 = (0x16 * extract<7:0>(v9827))
  t806 = (0x17 * extract<7:0>(v9827))
  t807 = (0x18 * extract<7:0>(v9827))
  t808 = (0x19 * extract<7:0>(v9827))
  t809 = (0x1a * extract<7:0>(v9827))
  t810 = (0x1b * extract<7:0>(v9827))
  t811 = (0x1c * extract<7:0>(v9827))
  t812 = (0x1d * extract<7:0>(v9827))
  t813 = (0x1e * extract<7:0>(v9827))
  t814 = (0x1f * extract<7:0>(v9827))
  t815 = (0x20 * extract<7:0>(v9827))
  t816 = (0x21 * extract<7:0>(v9827))
  t817 = (0x22 * extract<7:0>(v9827))
  t818 = (0x23 * extract<7:0>(v9827))
  t819 = (0x24 * extract<7:0>(v9827))
  t820 = (0x25 * extract<7:0>(v9827))
  t821 = (0x26 * extract<7:0>(v9827))
  t822 = (0x27 * extract<7:0>(v9827))
  t823 = (0x28 * extract<7:0>(v9827))
  t824 = (0x29 * extract<7:0>(v9827))
  t825 = (0x2a * extract<7:0>(v9827))
  t826 = (0x2b * extract<7:0>(v9827))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b8516: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405eafa0: mov rbp, rsp
    rbp = v2770;

    // 0x1405eafaa: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1405eafb2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1405eafc1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1405eaff7: mov r9, rcx
    r9 = v2794;

    // 0x1405eaffa: mov r11, rcx
    r11 = v2794;

    // 0x1405eaffd: xor r9, rax
    r9 = v2838;

    // 0x1405eb004: mov rcx, r9
    rcx = v2851;

    // 0x1405eb00b: mov rsi, r9
    rsi = v2851;

    // 0x1405eb029: mov r10, r11
    r10 = v2842;

    // 0x1405eb02c: xor r10, r9
    r10 = v2899;

    // 0x1405eb033: mov rcx, r10
    rcx = v2910;

    // 0x1405eb03a: mov r14, r10
    r14 = v2910;

    // 0x1405eb065: mov r10, r11
    r10 = v2842;

    // 0x1405eb068: mov rax, r11
    rax = v2842;

    // 0x1405eb06f: xor r10, rsi
    r10 = v2966;

    // 0x1405eb076: mov rcx, r10
    rcx = v2990;

    // 0x1405eb07d: mov r11, r10
    r11 = v2990;

    // 0x1405eb0a0: or rcx, r9
    rcx = v2959;

    // 0x1405eb0b0: mov r9, rax
    r9 = v2970;

    // 0x1405eb0b3: xor r9, rsi
    r9 = v3062;

    // 0x1405eb0ba: mov rcx, r9
    rcx = v3073;

    // 0x1405eb0c1: mov r10, r9
    r10 = v3073;

    // 0x1405eb0f0: imul rdi, rax
    rdi = v2880;

    // 0x1405eb0fe: mov rsi, r13
    rsi = v2807;

    // 0x1405eb13a: imul r8, rbx
    r8 = v3218;

    // 0x1405eb160: mov r9, rcx
    r9 = v3262;

    // 0x1405eb16c: imul r9, r12
    r9 = v3288;

    // 0x1405eb1b2: imul r10, rax
    r10 = v3365;

    // 0x1405eb1b6: mov r11, rax
    r11 = v3328;

    // 0x1405eb1da: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x1405eb1e1: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1405eb202: imul r9, rbx
    r9 = v3473;

    // 0x1405eb239: imul r10, r11
    r10 = v3512;

    // 0x1405eb240: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1405eb24b: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1405eb253: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1405eb263: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x1405eb26b: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1405eb276: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1405eb281: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1405eb28f: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1405eb29d: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x1405eb2ab: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1405eb2b9: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x1405eb2c7: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1405eb2f0: mov r8, rcx
    r8 = v3262;

    // 0x1405eb30d: imul r9, r13
    r9 = v3761;

    // 0x1405eb324: mov r9, rcx
    r9 = v3262;

    // 0x1405eb337: imul r10, r13
    r10 = v3821;

    // 0x1405eb34e: mov r10, rcx
    r10 = v3262;

    // 0x1405eb361: imul r11, r13
    r11 = v3870;

    // 0x1405eb378: mov r11, rcx
    r11 = v3262;

    // 0x1405eb38b: imul rbx, r13
    rbx = v3919;

    // 0x1405eb39f: mov r12, rsi
    r12 = v3158;

    // 0x1405eb3a5: mov r11, rcx
    r11 = v3262;

    // 0x1405eb3b8: imul rax, r13
    rax = v3970;

    // 0x1405eb3d3: mov rax, rcx
    rax = v3262;

    // 0x1405eb3e6: imul r11, r13
    r11 = v4030;

    // 0x1405eb404: mov rax, rcx
    rax = v3262;

    // 0x1405eb417: imul r11, r13
    r11 = v4090;

    // 0x1405eb445: imul rax, r13
    rax = v4148;

    // 0x1405eb453: mov r13, qword ptr [rbp - 0x68]
    r13 = v2842;

    // 0x1405eb457: xor r13, r11
    r13 = v4160;

    // 0x1405eb45e: mov rcx, r13
    rcx = v4171;

    // 0x1405eb465: mov rdx, r13
    rdx = v4171;

    // 0x1405eb48d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3623;

    // 0x1405eb491: mov r15, rbx
    r15 = v4240;

    // 0x1405eb494: xor r15, rax
    r15 = t1;

    // 0x1405eb497: imul r15, rax
    r15 = t2;

    // 0x1405eb49b: mov rcx, r15
    rcx = v4251;

    // 0x1405eb49e: shr rcx, 0x3c
    rcx = t3;

    // 0x1405eb4a2: mov r11, r15
    r11 = v4251;

    // 0x1405eb4a5: shr r11, 0x20
    r11 = t4;

    // 0x1405eb4a9: shr r11, cl
    r11 = t5;

    // 0x1405eb4af: mov rsi, rdx
    rsi = v4280;

    // 0x1405eb4b9: xor r11, r15
    r11 = t6;

    // 0x1405eb4bc: imul r11, rax
    r11 = t7;

    // 0x1405eb4ca: mov r15, rbx
    r15 = v4240;

    // 0x1405eb4cd: mov rax, rbx
    rax = v4240;

    // 0x1405eb4d0: xor r15, r14
    r15 = t8;

    // 0x1405eb4d3: imul r15, r14
    r15 = t9;

    // 0x1405eb4d7: mov rcx, r15
    rcx = v4324;

    // 0x1405eb4da: shr rcx, 0x3c
    rcx = t10;

    // 0x1405eb4de: mov rdx, r15
    rdx = v4324;

    // 0x1405eb4e1: shr rdx, 0x20
    rdx = t11;

    // 0x1405eb4e5: shr rdx, cl
    rdx = t12;

    // 0x1405eb4e8: xor rdx, r15
    rdx = t13;

    // 0x1405eb4eb: imul rdx, r14
    rdx = t14;

    // 0x1405eb4ef: xor r11, rdx
    r11 = t15;

    // 0x1405eb4fc: xor r15, r11
    r15 = t16;

    // 0x1405eb509: mov r13, rbx
    r13 = v4240;

    // 0x1405eb50c: xor r13, r14
    r13 = t17;

    // 0x1405eb50f: imul r13, r14
    r13 = t18;

    // 0x1405eb513: mov rcx, r13
    rcx = v4391;

    // 0x1405eb516: shr rcx, 0x3c
    rcx = t19;

    // 0x1405eb51a: mov r11, r13
    r11 = v4391;

    // 0x1405eb51d: shr r11, 0x20
    r11 = t20;

    // 0x1405eb521: shr r11, cl
    r11 = t21;

    // 0x1405eb524: xor r11, r13
    r11 = t22;

    // 0x1405eb527: imul r11, r14
    r11 = t23;

    // 0x1405eb52b: xor r11, rdx
    r11 = t24;

    // 0x1405eb538: xor rax, r14
    rax = t25;

    // 0x1405eb53b: imul rax, r14
    rax = t26;

    // 0x1405eb53f: mov rcx, rax
    rcx = v4447;

    // 0x1405eb542: shr rcx, 0x3c
    rcx = t27;

    // 0x1405eb546: mov r13, rax
    r13 = v4447;

    // 0x1405eb549: shr r13, 0x20
    r13 = t28;

    // 0x1405eb54d: shr r13, cl
    r13 = t29;

    // 0x1405eb55a: xor rcx, r11
    rcx = t30;

    // 0x1405eb55d: or rcx, r15
    rcx = t31;

    // 0x1405eb560: xor r13, rax
    r13 = t32;

    // 0x1405eb563: imul r13, r14
    r13 = t33;

    // 0x1405eb567: xor r13, rdx
    r13 = t34;

    // 0x1405eb574: xor rdx, r13
    rdx = t35;

    // 0x1405eb584: or rdx, rcx
    rdx = t36;

    // 0x1405eb5c4: setne dl
    rdx = t37;

    // 0x1405eb5c7: and edx, dword ptr [rbp - 0x10]
    rdx = t38;

    // 0x1405eb5ca: mov rbx, rdx
    rbx = v4575;

    // 0x1405eb5db: mov rdx, rcx
    rdx = v4568;

    // 0x1405eb5de: mov r8, rcx
    r8 = v4568;

    // 0x1405eb5e1: xor rdx, rdi
    rdx = v4595;

    // 0x1405eb5e8: mov rcx, rdx
    rcx = v4608;

    // 0x1405eb5ef: mov rsi, rdx
    rsi = v4608;

    // 0x1405eb606: mov r9, r8
    r9 = v4599;

    // 0x1405eb609: mov r11, r8
    r11 = v4599;

    // 0x1405eb60c: xor r9, rdx
    r9 = v4644;

    // 0x1405eb613: mov rcx, r9
    rcx = v4657;

    // 0x1405eb61a: mov r8, r9
    r8 = v4657;

    // 0x1405eb63c: mov rdi, r11
    rdi = v4648;

    // 0x1405eb63f: xor rdi, rdx
    rdi = v4708;

    // 0x1405eb646: mov rcx, rdi
    rcx = v4719;

    // 0x1405eb64d: mov r9, rdi
    r9 = v4719;

    // 0x1405eb664: mov r8, rcx
    r8 = v4750;

    // 0x1405eb68c: imul rax, rbx
    rax = t39;

    // 0x1405eb693: mov r14, qword ptr [rbp - 0x30]
    r14 = v3189;

    // 0x1405eb6a8: sub rdi, rax
    rdi = t40;

    // 0x1405eb6ab: imul rdi, rcx
    rdi = v4836;

    // 0x1405eb6af: mov rcx, r8
    rcx = v4757;

    // 0x1405eb6c2: mov r9, r11
    r9 = v4648;

    // 0x1405eb6c5: mov rbx, r11
    rbx = v4648;

    // 0x1405eb6cf: xor r9, r8
    r9 = v4859;

    // 0x1405eb6d6: mov rcx, r9
    rcx = v4883;

    // 0x1405eb6dd: mov r11, r9
    r11 = v4883;

    // 0x1405eb70d: mov r9, rcx
    r9 = v4964;

    // 0x1405eb71a: mov r8, rbx
    r8 = v4863;

    // 0x1405eb71d: xor r8, rdx
    r8 = v4968;

    // 0x1405eb724: mov rcx, r8
    rcx = v4979;

    // 0x1405eb72b: mov r11, r8
    r11 = v4979;

    // 0x1405eb751: add rdi, rax
    rdi = t41;

    // 0x1405eb754: mov rax, r11
    rax = v5039;

    // 0x1405eb757: sub rax, rdi
    rax = t42;

    // 0x1405eb764: add rbx, rax
    rbx = t43;

    // 0x1405eb76b: add rbx, rdi
    rbx = v5057;

    // 0x1405eb778: mov r9, qword ptr [rbp - 0x18]
    r9 = v3636;

    // 0x1405eb77c: mov r8, r9
    r8 = v5099;

    // 0x1405eb77f: xor r8, rsi
    r8 = t44;

    // 0x1405eb782: imul r8, rsi
    r8 = t45;

    // 0x1405eb786: mov rcx, r8
    rcx = v5110;

    // 0x1405eb789: shr rcx, 0x3c
    rcx = t46;

    // 0x1405eb78d: mov rax, r8
    rax = v5110;

    // 0x1405eb790: shr rax, 0x20
    rax = t47;

    // 0x1405eb794: shr rax, cl
    rax = t48;

    // 0x1405eb7a1: mov r11, r9
    r11 = v5099;

    // 0x1405eb7a4: xor r11, rdx
    r11 = t49;

    // 0x1405eb7a7: imul r11, rdx
    r11 = t50;

    // 0x1405eb7ab: mov rcx, r11
    rcx = v5150;

    // 0x1405eb7ae: shr rcx, 0x3c
    rcx = t51;

    // 0x1405eb7b2: mov rdi, r11
    rdi = v5150;

    // 0x1405eb7b5: shr rdi, 0x20
    rdi = t52;

    // 0x1405eb7b9: shr rdi, cl
    rdi = t53;

    // 0x1405eb7bc: xor rax, r8
    rax = t54;

    // 0x1405eb7bf: imul rax, rsi
    rax = t55;

    // 0x1405eb7c3: xor rdi, r11
    rdi = t56;

    // 0x1405eb7c6: imul rdi, rdx
    rdi = t57;

    // 0x1405eb7ca: xor rax, rdi
    rax = t58;

    // 0x1405eb7d7: xor rsi, rax
    rsi = t59;

    // 0x1405eb7e4: mov rdx, r9
    rdx = v5099;

    // 0x1405eb7e7: xor rdx, rax
    rdx = t60;

    // 0x1405eb7ea: imul rdx, rax
    rdx = t61;

    // 0x1405eb7ee: mov rcx, rdx
    rcx = v5228;

    // 0x1405eb7f1: shr rcx, 0x3c
    rcx = t62;

    // 0x1405eb7f5: mov r8, rdx
    r8 = v5228;

    // 0x1405eb7f8: shr r8, 0x20
    r8 = t63;

    // 0x1405eb7fc: shr r8, cl
    r8 = t64;

    // 0x1405eb7ff: xor r8, rdx
    r8 = t65;

    // 0x1405eb802: imul r8, rax
    r8 = t66;

    // 0x1405eb806: xor r8, rdi
    r8 = t67;

    // 0x1405eb813: xor rax, r8
    rax = t68;

    // 0x1405eb820: mov r8, r9
    r8 = v5099;

    // 0x1405eb823: xor r8, rdx
    r8 = t69;

    // 0x1405eb826: imul r8, rdx
    r8 = t70;

    // 0x1405eb82a: mov rcx, r8
    rcx = v5295;

    // 0x1405eb82d: shr rcx, 0x3c
    rcx = t71;

    // 0x1405eb831: mov r11, r8
    r11 = v5295;

    // 0x1405eb834: shr r11, 0x20
    r11 = t72;

    // 0x1405eb838: shr r11, cl
    r11 = t73;

    // 0x1405eb83b: or rax, rsi
    rax = t74;

    // 0x1405eb83e: xor r11, r8
    r11 = t75;

    // 0x1405eb841: imul r11, rdx
    r11 = t76;

    // 0x1405eb845: xor r11, rdi
    r11 = t77;

    // 0x1405eb852: xor rcx, r11
    rcx = t78;

    // 0x1405eb855: mov r11, r12
    r11 = v3949;

    // 0x1405eb85f: mov r8, qword ptr [rbp - 0x20]
    r8 = v3258;

    // 0x1405eb870: sub rsi, rbx
    rsi = t79;

    // 0x1405eb87a: imul rsi, rdx
    rsi = v5384;

    // 0x1405eb87e: or rcx, rax
    rcx = t80;

    // 0x1405eb887: sete r12b
    r12 = t81;

    // 0x1405eb88b: and r12d, r8d
    r12 = t82;

    // 0x1405eb898: mov r8, r9
    r8 = v5099;

    // 0x1405eb89b: xor r8, rax
    r8 = t83;

    // 0x1405eb89e: imul r8, rax
    r8 = t84;

    // 0x1405eb8a2: mov rcx, r8
    rcx = v5439;

    // 0x1405eb8a5: shr rcx, 0x3c
    rcx = t85;

    // 0x1405eb8a9: mov rdx, r8
    rdx = v5439;

    // 0x1405eb8ac: shr rdx, 0x20
    rdx = t86;

    // 0x1405eb8b0: shr rdx, cl
    rdx = t87;

    // 0x1405eb8b3: xor rdx, r8
    rdx = t88;

    // 0x1405eb8b6: imul rdx, rax
    rdx = t89;

    // 0x1405eb8ba: xor rdx, rdi
    rdx = t90;

    // 0x1405eb8c4: mov rax, rdx
    rax = v5479;

    // 0x1405eb8c7: sub rax, rbx
    rax = t91;

    // 0x1405eb8ca: sub rax, rsi
    rax = t92;

    // 0x1405eb8d7: add rdx, rax
    rdx = t93;

    // 0x1405eb8e4: mov r13, qword ptr [rbp - 0x60]
    r13 = v3610;

    // 0x1405eb8e8: mov rdi, r13
    rdi = v5527;

    // 0x1405eb8eb: xor rdi, rax
    rdi = t94;

    // 0x1405eb8ee: imul rdi, rax
    rdi = t95;

    // 0x1405eb8f2: mov rcx, rdi
    rcx = v5538;

    // 0x1405eb8f5: shr rcx, 0x3c
    rcx = t96;

    // 0x1405eb8f9: mov r8, rdi
    r8 = v5538;

    // 0x1405eb8fc: shr r8, 0x20
    r8 = t97;

    // 0x1405eb900: shr r8, cl
    r8 = t98;

    // 0x1405eb903: xor r8, rdi
    r8 = t99;

    // 0x1405eb910: mov r15, r13
    r15 = v5527;

    // 0x1405eb913: xor r15, r14
    r15 = t100;

    // 0x1405eb916: imul r15, r14
    r15 = t101;

    // 0x1405eb91a: mov rcx, r15
    rcx = v5585;

    // 0x1405eb91d: shr rcx, 0x3c
    rcx = t102;

    // 0x1405eb921: mov rdi, r15
    rdi = v5585;

    // 0x1405eb924: shr rdi, 0x20
    rdi = t103;

    // 0x1405eb928: shr rdi, cl
    rdi = t104;

    // 0x1405eb92b: imul r8, rax
    r8 = t105;

    // 0x1405eb92f: xor rdi, r15
    rdi = t106;

    // 0x1405eb932: imul rdi, r14
    rdi = t107;

    // 0x1405eb936: xor r8, rdi
    r8 = t108;

    // 0x1405eb943: mov r14, r13
    r14 = v5527;

    // 0x1405eb946: xor r14, rax
    r14 = t109;

    // 0x1405eb949: imul r14, rax
    r14 = t110;

    // 0x1405eb94d: mov rcx, r14
    rcx = v5647;

    // 0x1405eb950: shr rcx, 0x3c
    rcx = t111;

    // 0x1405eb954: mov r15, r14
    r15 = v5647;

    // 0x1405eb957: shr r15, 0x20
    r15 = t112;

    // 0x1405eb95b: shr r15, cl
    r15 = t113;

    // 0x1405eb968: xor rcx, r8
    rcx = t114;

    // 0x1405eb96b: xor r15, r14
    r15 = t115;

    // 0x1405eb96e: imul r15, rax
    r15 = t116;

    // 0x1405eb972: xor r15, rdi
    r15 = t117;

    // 0x1405eb97f: xor rax, r15
    rax = t118;

    // 0x1405eb982: or rax, rcx
    rax = t119;

    // 0x1405eb98f: mov r14, r13
    r14 = v5527;

    // 0x1405eb992: xor r14, r8
    r14 = t120;

    // 0x1405eb995: imul r14, r8
    r14 = t121;

    // 0x1405eb999: mov rcx, r14
    rcx = v5730;

    // 0x1405eb99c: shr rcx, 0x3c
    rcx = t122;

    // 0x1405eb9a0: mov r15, r14
    r15 = v5730;

    // 0x1405eb9a3: shr r15, 0x20
    r15 = t123;

    // 0x1405eb9a7: shr r15, cl
    r15 = t124;

    // 0x1405eb9aa: xor r15, r14
    r15 = t125;

    // 0x1405eb9ad: imul r15, r8
    r15 = t126;

    // 0x1405eb9b1: xor r15, rdi
    r15 = t127;

    // 0x1405eb9be: xor rcx, r15
    rcx = t128;

    // 0x1405eb9c1: imul rdx, r12
    rdx = t129;

    // 0x1405eb9c9: mov r9, qword ptr [rbp - 0x28]
    r9 = v3328;

    // 0x1405eb9d3: lea r8, [rsi + rdx]
    r8 = t130;

    // 0x1405eb9d7: add r8, rbx
    r8 = t131;

    // 0x1405eb9e4: sub r14, r8
    r14 = t132;

    // 0x1405eb9ef: imul r14, r11
    r14 = v5824;

    // 0x1405eb9f6: or rcx, rax
    rcx = t133;

    // 0x1405eba0e: sete r11b
    r11 = t134;

    // 0x1405eba12: mov r15, r11
    r15 = v5878;

    // 0x1405eba1f: mov r10, r13
    r10 = v5527;

    // 0x1405eba22: xor r10, rax
    r10 = t135;

    // 0x1405eba25: imul r10, rax
    r10 = t136;

    // 0x1405eba29: mov rcx, r10
    rcx = v5893;

    // 0x1405eba2c: shr rcx, 0x3c
    rcx = t137;

    // 0x1405eba30: mov r13, r10
    r13 = v5893;

    // 0x1405eba33: shr r13, 0x20
    r13 = t138;

    // 0x1405eba37: shr r13, cl
    r13 = t139;

    // 0x1405eba44: mov r11, qword ptr [rbp - 0x38]
    r11 = v3990;

    // 0x1405eba53: and r15d, r9d
    r15 = t140;

    // 0x1405eba56: xor r13, r10
    r13 = t141;

    // 0x1405eba59: imul r13, rax
    r13 = t142;

    // 0x1405eba5d: xor r13, rdi
    r13 = t143;

    // 0x1405eba60: mov rax, r13
    rax = v5958;

    // 0x1405eba63: sub rax, rbx
    rax = t144;

    // 0x1405eba66: sub rax, rsi
    rax = t145;

    // 0x1405eba69: sub rax, rdx
    rax = t146;

    // 0x1405eba6c: sub rax, r14
    rax = t147;

    // 0x1405eba79: add rdx, rax
    rdx = t148;

    // 0x1405eba7c: add r8, qword ptr [rbp - 0x90]
    r8 = t149;

    // 0x1405eba83: add r8, r14
    r8 = t150;

    // 0x1405eba90: add rax, r8
    rax = t151;

    // 0x1405eba93: imul rdx, r15
    rdx = t152;

    // 0x1405eba97: mov r9, r15
    r9 = v5940;

    // 0x1405eba9a: add rax, rdx
    rax = t153;

    // 0x1405ebaab: mov r14, qword ptr [rbp - 0x58]
    r14 = v3623;

    // 0x1405ebaaf: and rdx, r14
    rdx = t154;

    // 0x1405ebab2: add rdx, rdx
    rdx = t155;

    // 0x1405ebabf: add rax, r14
    rax = t156;

    // 0x1405ebac2: mov rsi, rax
    rsi = v6081;

    // 0x1405ebac5: sub rax, rdx
    rax = t157;

    // 0x1405ebac8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2842;

    // 0x1405ebacc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3571;

    // 0x1405ebad0: sub r15, rcx
    r15 = v6101;

    // 0x1405ebad3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4816;

    // 0x1405ebad7: or rdx, qword ptr [rbp - 0x30]
    rdx = v6111;

    // 0x1405ebadf: mov r11, qword ptr [rbp - 0x78]
    r11 = v5392;

    // 0x1405ebae3: mov rdi, r11
    rdi = v6131;

    // 0x1405ebae6: or rdi, r12
    rdi = t158;

    // 0x1405ebaed: mov r12, rdi
    r12 = v6135;

    // 0x1405ebaf0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4575;

    // 0x1405ebaf4: or r12, rbx
    r12 = t159;

    // 0x1405ebaf7: or r12, rdx
    r12 = t160;

    // 0x1405ebafa: mov rdx, r12
    rdx = v6164;

    // 0x1405ebafd: imul rdx, r15
    rdx = t161;

    // 0x1405ebb0b: mov r8, r14
    r8 = v6062;

    // 0x1405ebb0e: and r8, rdi
    r8 = t162;

    // 0x1405ebb11: and rsi, rdi
    rsi = t163;

    // 0x1405ebb14: mov r10, r14
    r10 = v6062;

    // 0x1405ebb17: shr r10, 0x26
    r10 = t164;

    // 0x1405ebb1b: shr r14, 0x25
    r14 = t165;

    // 0x1405ebb1f: and r14d, 0x1220d0d
    r14 = t166;

    // 0x1405ebb29: adc r10d, 0
    r10 = t167;

    // 0x1405ebb2d: and rax, rdi
    rax = t168;

    // 0x1405ebb33: sbb r10d, r14d
    r10 = t169;

    // 0x1405ebb36: add r10d, 0x910686
    r10 = t170;

    // 0x1405ebb3d: shl r10, 0x26
    r10 = t171;

    // 0x1405ebb41: sub rax, rcx
    rax = v6236;

    // 0x1405ebb44: add rax, r10
    rax = t172;

    // 0x1405ebb47: sub rax, rdx
    rax = t173;

    // 0x1405ebb4a: sub r15, rdx
    r15 = t174;

    // 0x1405ebb4d: add rdx, rcx
    rdx = v6173;

    // 0x1405ebb50: mov r8, qword ptr [rbp - 0x18]
    r8 = v5832;

    // 0x1405ebb54: imul rax, r8
    rax = v6292;

    // 0x1405ebb58: add rdx, rax
    rdx = t175;

    // 0x1405ebb5b: sub r15, rax
    r15 = t176;

    // 0x1405ebb5e: mov rcx, r9
    rcx = v6039;

    // 0x1405ebb65: imul r15, r9
    r15 = t177;

    // 0x1405ebb69: add r15, rdx
    r15 = t178;

    // 0x1405ebb6c: mov r14, r15
    r14 = v6355;

    // 0x1405ebb79: mov r9, qword ptr [rbp - 0x70]
    r9 = v3949;

    // 0x1405ebb80: mov rax, qword ptr [rbp - 0x48]
    rax = v3584;

    // 0x1405ebb84: sub rax, rdx
    rax = t179;

    // 0x1405ebb91: add rdi, rax
    rdi = t180;

    // 0x1405ebba1: or r8, r11
    r8 = v6316;

    // 0x1405ebba4: or r8, qword ptr [rbp - 0x20]
    r8 = t181;

    // 0x1405ebba8: or r8, rcx
    r8 = t182;

    // 0x1405ebbab: mov r15, r8
    r15 = v6420;

    // 0x1405ebbae: or r15, rbx
    r15 = t183;

    // 0x1405ebbb1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6113;

    // 0x1405ebbb5: or r15, rbx
    r15 = t184;

    // 0x1405ebbb8: imul rdi, r15
    rdi = t185;

    // 0x1405ebbbc: add rax, rdi
    rax = t186;

    // 0x1405ebbbf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4946;

    // 0x1405ebbcd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3597;

    // 0x1405ebbd1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5926;

    // 0x1405ebbd8: sub rcx, rsi
    rcx = v6466;

    // 0x1405ebbf8: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4050;

    // 0x1405ebc11: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4110;

    // 0x1405ebc26: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4208;

    // 0x1405ebc35: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x1405ebc3c: mov r10, qword ptr [rbp - 0x28]
    r10 = v6041;

    // 0x1405ebc4b: setne al
    rax = t187;

    // 0x1405ebc4e: or al, r9b
    rax = t187;

    // 0x1405ebc51: and al, dl
    rax = t188;

    // 0x1405ebc56: or rdx, r8
    rdx = v6420;

    // 0x1405ebc59: mov rax, rcx
    rax = v6470;

    // 0x1405ebc5c: imul rax, rdx
    rax = t189;

    // 0x1405ebc60: add rax, rsi
    rax = v6602;

    // 0x1405ebc67: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3610;

    // 0x1405ebc6b: mov rax, qword ptr [rbp - 0x68]
    rax = v2842;

    // 0x1405ebc6f: sub rcx, rax
    rcx = v6625;

    // 0x1405ebc7c: mov r10, qword ptr [rbp - 0x80]
    r10 = v4575;

    // 0x1405ebc80: imul r14, r10
    r14 = t190;

    // 0x1405ebc8e: imul r9, r10
    r9 = t191;

    // 0x1405ebc92: imul r10, rcx
    r10 = t192;

    // 0x1405ebc96: add rax, r10
    rax = v6651;

    // 0x1405ebc99: sub rcx, r10
    rcx = t193;

    // 0x1405ebc9c: sub rdi, rax
    rdi = t194;

    // 0x1405ebc9f: imul rdi, rbx
    rdi = v6671;

    // 0x1405ebca3: add rax, rdi
    rax = t195;

    // 0x1405ebca6: sub rcx, rdi
    rcx = t196;

    // 0x1405ebca9: imul rcx, r8
    rcx = t197;

    // 0x1405ebcad: add rcx, rax
    rcx = t198;

    // 0x1405ebcb4: mov rax, qword ptr [rbp - 0x58]
    rax = v3623;

    // 0x1405ebcb8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5865;

    // 0x1405ebcbf: sub rax, rcx
    rax = v6722;

    // 0x1405ebcc2: imul rax, rdx
    rax = t199;

    // 0x1405ebcc6: add rax, rcx
    rax = v6734;

    // 0x1405ebcd0: mov rax, qword ptr [rbp - 0x108]
    rax = v3649;

    // 0x1405ebcd7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6502;

    // 0x1405ebcdb: sub rax, rcx
    rax = v6757;

    // 0x1405ebcde: imul rax, rdx
    rax = t200;

    // 0x1405ebce2: add rax, rcx
    rax = v6769;

    // 0x1405ebcf6: mov r10, qword ptr [rbp - 0x70]
    r10 = v3949;

    // 0x1405ebcfd: mov rax, qword ptr [rbp - 0x110]
    rax = v3662;

    // 0x1405ebd04: sub rax, rcx
    rax = t201;

    // 0x1405ebd11: add rsi, rax
    rsi = t202;

    // 0x1405ebd14: imul rsi, r15
    rsi = t203;

    // 0x1405ebd25: add rdi, rsi
    rdi = t204;

    // 0x1405ebd2f: mov rax, qword ptr [rbp - 0x118]
    rax = v3675;

    // 0x1405ebd36: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4553;

    // 0x1405ebd3d: sub rax, rcx
    rax = v6856;

    // 0x1405ebd40: imul rax, rdx
    rax = t205;

    // 0x1405ebd44: add rax, rcx
    rax = v6868;

    // 0x1405ebd4e: mov rax, qword ptr [rbp - 0x120]
    rax = v3688;

    // 0x1405ebd55: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4538;

    // 0x1405ebd5c: sub rax, rcx
    rax = v6891;

    // 0x1405ebd5f: imul rax, rdx
    rax = t206;

    // 0x1405ebd63: add rax, rcx
    rax = v6903;

    // 0x1405ebd6d: mov rax, qword ptr [rbp - 0x128]
    rax = v3701;

    // 0x1405ebd74: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4648;

    // 0x1405ebd7b: sub rax, rcx
    rax = v6926;

    // 0x1405ebd7e: imul rax, rdx
    rax = t207;

    // 0x1405ebd82: add rax, rcx
    rax = v6938;

    // 0x1405ebd99: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3714;

    // 0x1405ebda0: sub rsi, rcx
    rsi = t208;

    // 0x1405ebdad: add rsi, rdx
    rsi = t209;

    // 0x1405ebdb0: imul r12, rsi
    r12 = t210;

    // 0x1405ebdb4: mov rax, qword ptr [rbp - 0x60]
    rax = v3610;

    // 0x1405ebdb8: sub rax, r12
    rax = t211;

    // 0x1405ebdbb: sub rax, rcx
    rax = t212;

    // 0x1405ebdbe: add rax, rdx
    rax = t213;

    // 0x1405ebdc1: imul rax, qword ptr [rbp - 0x18]
    rax = v7012;

    // 0x1405ebdc6: sub rsi, rax
    rsi = t214;

    // 0x1405ebdc9: sub rsi, r12
    rsi = t215;

    // 0x1405ebdcc: add r12, rcx
    r12 = t216;

    // 0x1405ebdcf: add r12, rax
    r12 = t217;

    // 0x1405ebddc: add rcx, r12
    rcx = t218;

    // 0x1405ebddf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6039;

    // 0x1405ebde3: imul rsi, rbx
    rsi = t219;

    // 0x1405ebde7: add rcx, rsi
    rcx = t220;

    // 0x1405ebdf1: mov r8, qword ptr [rbp - 0x90]
    r8 = v3558;

    // 0x1405ebdf8: mov rax, qword ptr [rbp - 0x100]
    rax = v4280;

    // 0x1405ebe03: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6525;

    // 0x1405ebe17: mov r12, qword ptr [rbp - 0x10]
    r12 = v6113;

    // 0x1405ebe1b: imul rdx, r12
    rdx = v7109;

    // 0x1405ebe42: sub r13, rax
    r13 = t221;

    // 0x1405ebe45: mov r15, qword ptr [rbp - 0x40]
    r15 = v6135;

    // 0x1405ebe49: imul rdi, r15
    rdi = t222;

    // 0x1405ebe4d: sub r13, rdi
    r13 = t223;

    // 0x1405ebe5a: add rsi, r13
    rsi = t224;

    // 0x1405ebe60: add rdx, rdi
    rdx = t225;

    // 0x1405ebe6d: add rcx, rdx
    rcx = t226;

    // 0x1405ebe70: imul rsi, rbx
    rsi = t227;

    // 0x1405ebe74: add rcx, rsi
    rcx = t228;

    // 0x1405ebe8b: mov rax, qword ptr [rbp - 0x138]
    rax = v3442;

    // 0x1405ebe92: mov rsi, r8
    rsi = v7091;

    // 0x1405ebeb5: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7288;

    // 0x1405ebeba: add rsi, qword ptr [rbp - 0xc0]
    rsi = t229;

    // 0x1405ebec1: sub rsi, rdi
    rsi = t230;

    // 0x1405ebece: add r8, rsi
    r8 = t231;

    // 0x1405ebed1: imul r8, qword ptr [rbp - 0x20]
    r8 = t232;

    // 0x1405ebee6: add rcx, r8
    rcx = t233;

    // 0x1405ebf06: add rdx, rcx
    rdx = v7270;

    // 0x1405ebf1a: add rcx, r9
    rcx = t234;

    // 0x1405ebf1d: imul rcx, r12
    rcx = v7402;

    // 0x1405ebf21: sub r9, rcx
    r9 = t235;

    // 0x1405ebf2e: add rdx, r9
    rdx = t236;

    // 0x1405ebf31: imul rdx, r15
    rdx = t237;

    // 0x1405ebf35: sub r9, rdx
    r9 = t238;

    // 0x1405ebf42: add rsi, r9
    rsi = t239;

    // 0x1405ebf45: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7446;

    // 0x1405ebf4a: sub r9, rsi
    r9 = t240;

    // 0x1405ebf57: add rdi, r9
    rdi = t241;

    // 0x1405ebf5a: imul rdi, rbx
    rdi = t242;

    // 0x1405ebf5e: add r14, rax
    r14 = t243;

    // 0x1405ebf61: add r14, rcx
    r14 = t244;

    // 0x1405ebf64: add r14, rdx
    r14 = t245;

    // 0x1405ebf67: add r14, rsi
    r14 = t246;

    // 0x1405ebf6a: add r14, rdi
    r14 = t247;

    // 0x1405ebf77: add rax, r14
    rax = t248;

    // 0x1405ebf7a: add rax, qword ptr [rbp - 0x28]
    rax = t249;

    // 0x1405ebf7e: mov r12, r11
    r12 = v6538;

    // 0x1405ebf88: pop rbp
    rbp = v2057;

    // 0x1403b79f7: mov rsp, r12
    rsp = v7538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6363;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6449;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6606;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6703;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6738;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6773;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6837;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6872;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6907;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6942;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7072;

    // 0x14038d2f8: pop rax
    rax = v7598;

    // 0x14038d313: pop rax
    rax = v7866;

    // 0x14038d3d5: pop rbx
    rbx = v7616;

    // 0x14038d3d6: pop rax
    rax = v7913;

    // 0x141712209: mov rax, qword ptr [r12 + 0xb8]
    rax = v7975;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8291;

    // 0x14038efcd: mov rsp, r12
    rsp = v8258;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t250;
    zmm0 = t251;
    zmm0 = t252;
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;
    zmm0 = t256;
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;

    // 0x14038f004: mov r12, rsp
    r12 = v8331;

    // 0x1412b6a8a: mov rcx, qword ptr [r12]
    rcx = v7566;

    // 0x1412b6a8e: mov rdx, qword ptr [r12 + 0x40]
    rdx = v7576;

    // 0x1412b6a93: mov rsi, qword ptr [r12 + 0x48]
    rsi = v7578;

    // 0x1412b6a98: mov rdi, qword ptr [r12 + 0x80]
    rdi = v7586;

    // 0x1412b6ab9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v7600;

    // 0x1412b6ac1: mov r10, qword ptr [r12 + 0xf8]
    r10 = v7602;

    // 0x1412b6ac9: mov r11, qword ptr [r12 + 0x118]
    r11 = v7608;

    // 0x1412b6ad1: mov rbx, qword ptr [r12 + 0x148]
    rbx = v7988;

    // 0x1412b6ad9: mov r14, qword ptr [r12 + 0x150]
    r14 = v7618;

    // 0x1412b6ae1: mov r15, qword ptr [r12 + 0x168]
    r15 = v7622;

    // 0x1412b6b55: xor rsi, rcx
    rsi = t260;

    // 0x140394b3c: mov rsp, r12
    rsp = v9306;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9515;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v7572;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9515;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v7578;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9325;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v7596;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9458;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7600;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7602;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7608;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9349;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7618;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9667;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9611;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9611;

    // 0x1401b0898: imul rdx, rax
    rdx = t261;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9741;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t262;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9741;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t263;

    // 0x1401b08aa: shr rbx, cl
    rbx = t264;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t265;

    // 0x1401b08b0: imul rbx, rax
    rbx = t266;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t267;

    // 0x1401b08c1: imul rax, rbx
    rax = t268;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t269;

    // 0x1401b08d2: xor rcx, rax
    rcx = t270;

    // 0x1401b08df: imul rax, rbx
    rax = t271;

    // 0x1401b08ed: xor r8, rax
    r8 = t272;

    // 0x1401b08fa: imul rax, rbx
    rax = t273;

    // 0x1401b0905: sub r9, rax
    r9 = t274;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fec88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d911e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b8527: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b8538: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405eaf9f: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405eafba: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1405eb06b: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2842;

    // 0x1405eb0df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405eb0ec: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3134;

    // 0x1405eb101: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa76e782218f3015b;

    // 0x1405eb114: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa76e782218f3015c;

    // 0x1405eb13e: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3189;

    // 0x1405eb14f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x64c21d5132053636;

    // 0x1405eb170: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3258;

    // 0x1405eb180: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2c80b5ed050d32bc;

    // 0x1405eb1b9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3328;

    // 0x1405eb1eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3442;

    // 0x1405eb244: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xbd;
    *(uint8_t*)0x7fff001feda6 = 0x5b;
    *(uint8_t*)0x7fff001feda5 = 0x27;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0xcf;
    *(uint8_t*)0x7fff001feda1 = 0xa3;
    *(uint64_t*)0x7fff001feda0 = v3558;

    // 0x1405eb24f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v3571;

    // 0x1405eb257: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v3584;

    // 0x1405eb25f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3597;

    // 0x1405eb267: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v3610;

    // 0x1405eb272: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v3623;

    // 0x1405eb27d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t387;
    *(uint8_t*)0x7fff001fee1e = t388;
    *(uint8_t*)0x7fff001fee1d = t389;
    *(uint8_t*)0x7fff001fee1c = t390;
    *(uint8_t*)0x7fff001fee1b = t391;
    *(uint8_t*)0x7fff001fee1a = t392;
    *(uint8_t*)0x7fff001fee19 = t393;
    *(uint64_t*)0x7fff001fee18 = v3636;

    // 0x1405eb288: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t394;
    *(uint8_t*)0x7fff001fed2e = t395;
    *(uint8_t*)0x7fff001fed2d = t396;
    *(uint8_t*)0x7fff001fed2c = t397;
    *(uint8_t*)0x7fff001fed2b = t398;
    *(uint8_t*)0x7fff001fed2a = t399;
    *(uint8_t*)0x7fff001fed29 = t400;
    *(uint64_t*)0x7fff001fed28 = v3649;

    // 0x1405eb296: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t401;
    *(uint8_t*)0x7fff001fed26 = t402;
    *(uint8_t*)0x7fff001fed25 = t403;
    *(uint8_t*)0x7fff001fed24 = t404;
    *(uint8_t*)0x7fff001fed23 = t405;
    *(uint8_t*)0x7fff001fed22 = t406;
    *(uint8_t*)0x7fff001fed21 = t407;
    *(uint64_t*)0x7fff001fed20 = v3662;

    // 0x1405eb2a4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t408;
    *(uint8_t*)0x7fff001fed1e = t409;
    *(uint8_t*)0x7fff001fed1d = t410;
    *(uint8_t*)0x7fff001fed1c = t411;
    *(uint8_t*)0x7fff001fed1b = t412;
    *(uint8_t*)0x7fff001fed1a = t413;
    *(uint8_t*)0x7fff001fed19 = t414;
    *(uint64_t*)0x7fff001fed18 = v3675;

    // 0x1405eb2b2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t415;
    *(uint8_t*)0x7fff001fed16 = t416;
    *(uint8_t*)0x7fff001fed15 = t417;
    *(uint8_t*)0x7fff001fed14 = t418;
    *(uint8_t*)0x7fff001fed13 = t419;
    *(uint8_t*)0x7fff001fed12 = t420;
    *(uint8_t*)0x7fff001fed11 = t421;
    *(uint64_t*)0x7fff001fed10 = v3688;

    // 0x1405eb2c0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t422;
    *(uint8_t*)0x7fff001fed0e = t423;
    *(uint8_t*)0x7fff001fed0d = t424;
    *(uint8_t*)0x7fff001fed0c = t425;
    *(uint8_t*)0x7fff001fed0b = t426;
    *(uint8_t*)0x7fff001fed0a = t427;
    *(uint8_t*)0x7fff001fed09 = t428;
    *(uint64_t*)0x7fff001fed08 = v3701;

    // 0x1405eb2ce: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t429;
    *(uint8_t*)0x7fff001fed06 = t430;
    *(uint8_t*)0x7fff001fed05 = t431;
    *(uint8_t*)0x7fff001fed04 = t432;
    *(uint8_t*)0x7fff001fed03 = t433;
    *(uint8_t*)0x7fff001fed02 = t434;
    *(uint8_t*)0x7fff001fed01 = t435;
    *(uint64_t*)0x7fff001fed00 = v3714;

    // 0x1405eb2df: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x3;
    *(uint64_t*)0x7fff001ff008 = v3550;

    // 0x1405eb3c2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3990;

    // 0x1405eb3f0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x4c;
    *(uint8_t*)0x7fff001fed56 = 0x30;
    *(uint8_t*)0x7fff001fed55 = 0x4a;
    *(uint8_t*)0x7fff001fed54 = 0x9f;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0xb4;
    *(uint8_t*)0x7fff001fed51 = 0x1c;
    *(uint64_t*)0x7fff001fed50 = v4050;

    // 0x1405eb421: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0x3d;
    *(uint8_t*)0x7fff001fed5c = 0xf3;
    *(uint8_t*)0x7fff001fed5b = 0x77;
    *(uint8_t*)0x7fff001fed5a = 0xd9;
    *(uint8_t*)0x7fff001fed59 = 0xd0;
    *(uint64_t*)0x7fff001fed58 = v4110;

    // 0x1405eb475: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xa8;
    *(uint8_t*)0x7fff001fed6e = 0x54;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0xca;
    *(uint8_t*)0x7fff001fed6b = 0xc0;
    *(uint8_t*)0x7fff001fed6a = 0x57;
    *(uint8_t*)0x7fff001fed69 = 0x37;
    *(uint64_t*)0x7fff001fed68 = v4208;

    // 0x1405eb4b2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0x7c;
    *(uint8_t*)0x7fff001fed34 = 0x11;
    *(uint8_t*)0x7fff001fed33 = 0x6e;
    *(uint8_t*)0x7fff001fed32 = 0xe6;
    *(uint8_t*)0x7fff001fed31 = 0x2d;
    *(uint64_t*)0x7fff001fed30 = v4280;

    // 0x1405eb595: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4538;

    // 0x1405eb5aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4553;

    // 0x1405eb5c7: and edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t436;

    // 0x1405eb5cd: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v4575;

    // 0x1405eb667: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x9d;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0x40;
    *(uint8_t*)0x7fff001fed7c = 0x33;
    *(uint8_t*)0x7fff001fed7b = 0xf1;
    *(uint8_t*)0x7fff001fed7a = 0x1b;
    *(uint8_t*)0x7fff001fed79 = 0x22;
    *(uint64_t*)0x7fff001fed78 = v4750;

    // 0x1405eb685: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xaf;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0x54;
    *(uint8_t*)0x7fff001fed84 = 0x1b;
    *(uint8_t*)0x7fff001fed83 = 0xae;
    *(uint8_t*)0x7fff001fed82 = 0x48;
    *(uint8_t*)0x7fff001fed81 = 0x7f;
    *(uint64_t*)0x7fff001fed80 = v4790;

    // 0x1405eb69a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4816;

    // 0x1405eb6c8: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4648;

    // 0x1405eb703: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xeb;
    *(uint8_t*)0x7fff001fed8e = 0xbd;
    *(uint8_t*)0x7fff001fed8d = 0xbd;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0xd1;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0x58;
    *(uint64_t*)0x7fff001fed88 = v4946;

    // 0x1405eb73c: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5010;

    // 0x1405eb74a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xcf;
    *(uint8_t*)0x7fff001fed4e = 0x35;
    *(uint8_t*)0x7fff001fed4d = 0xc2;
    *(uint8_t*)0x7fff001fed4c = 0x11;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x70;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v5039;

    // 0x1405eb858: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc3 = 0x7e;
    *(uint8_t*)0x7fff001fedc2 = 0x7e;
    *(uint8_t*)0x7fff001fedc1 = 0x6c;
    *(uint64_t*)0x7fff001fedc0 = v3949;

    // 0x1405eb876: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5392;

    // 0x1405eb88b: and r12d, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x1405eb8bd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t445;
    *(uint8_t*)0x7fff001fed76 = t446;
    *(uint8_t*)0x7fff001fed75 = t447;
    *(uint8_t*)0x7fff001fed74 = t448;
    *(uint8_t*)0x7fff001fed73 = t449;
    *(uint8_t*)0x7fff001fed72 = t450;
    *(uint8_t*)0x7fff001fed71 = t451;
    *(uint64_t*)0x7fff001fed70 = v5479;

    // 0x1405eb9c5: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t452;
    *(uint8_t*)0x7fff001fee16 = t453;
    *(uint8_t*)0x7fff001fee15 = t454;
    *(uint8_t*)0x7fff001fee14 = t455;
    *(uint8_t*)0x7fff001fee13 = t456;
    *(uint8_t*)0x7fff001fee12 = t457;
    *(uint8_t*)0x7fff001fee11 = t458;
    *(uint64_t*)0x7fff001fee10 = v5421;

    // 0x1405eb9eb: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5832;

    // 0x1405eba07: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5865;

    // 0x1405eba4c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5926;

    // 0x1405eba53: and r15d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1405eba9d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v6041;

    // 0x1405ebadb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6113;

    // 0x1405ebae9: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v6135;

    // 0x1405ebb1f: and r14d, 0x1220d0d
    *(bytes<0>*)<sym> = t474;

    // 0x1405ebb26: cmp rsi, r8
    *(bytes<0>*)<sym> = t475;

    // 0x1405ebb29: adc r10d, 0
    *(bytes<0>*)<sym> = t476;

    // 0x1405ebb30: cmp rsi, rax
    *(bytes<0>*)<sym> = t477;

    // 0x1405ebb33: sbb r10d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x1405ebb36: add r10d, 0x910686
    *(bytes<0>*)<sym> = t479;

    // 0x1405ebb61: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v6039;

    // 0x1405ebc03: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6502;

    // 0x1405ebc31: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6525;

    // 0x1405ebc40: mov qword ptr [r11], r10
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v6540;

    // 0x1405ebc43: mov qword ptr [r11 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v6363;

    // 0x1405ebc47: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v6449;

    // 0x1405ebc63: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t508;
    *(uint8_t*)0x7fff001fee8e = t509;
    *(uint8_t*)0x7fff001fee8d = t510;
    *(uint8_t*)0x7fff001fee8c = t511;
    *(uint8_t*)0x7fff001fee8b = t512;
    *(uint8_t*)0x7fff001fee8a = t513;
    *(uint8_t*)0x7fff001fee89 = t514;
    *(uint64_t*)0x7fff001fee88 = v6606;

    // 0x1405ebcb0: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v6703;

    // 0x1405ebcc9: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
    *(uint64_t*)0x7fff001feec8 = v6738;

    // 0x1405ebce5: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v6773;

    // 0x1405ebd28: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
    *(uint64_t*)0x7fff001fef40 = v6837;

    // 0x1405ebd47: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v6872;

    // 0x1405ebd66: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v6907;

    // 0x1405ebd85: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v6942;

    // 0x1405ebdea: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
    *(uint64_t*)0x7fff001fefb0 = v7072;

    // 0x1405ebe77: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t571;
    *(uint8_t*)0x7fff001fefde = t572;
    *(uint8_t*)0x7fff001fefdd = t573;
    *(uint8_t*)0x7fff001fefdc = t574;
    *(uint8_t*)0x7fff001fefdb = t575;
    *(uint8_t*)0x7fff001fefda = t576;
    *(uint8_t*)0x7fff001fefd9 = t577;
    *(uint64_t*)0x7fff001fefd8 = v7228;

    // 0x1405ebee9: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v7348;

    // 0x1405ebf09: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7381;

    // 0x1403b7a07: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b7a0b;

    // 0x140415bc7: call 0x14038d2b0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x41;
    *(uint8_t*)0x7fff001fee31 = 0x5b;
    *(uint64_t*)0x7fff001fee30 = 0x140415bcc;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t585;
    *(uint8_t*)0x7fff001fee3e = t586;
    *(uint8_t*)0x7fff001fee3d = t587;
    *(uint8_t*)0x7fff001fee3c = t588;
    *(uint8_t*)0x7fff001fee3b = t589;
    *(uint8_t*)0x7fff001fee3a = t590;
    *(uint8_t*)0x7fff001fee39 = t591;
    *(uint64_t*)0x7fff001fee38 = v7566;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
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

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t592;
    *(uint8_t*)0x7fff001fee66 = t593;
    *(uint8_t*)0x7fff001fee65 = t594;
    *(uint8_t*)0x7fff001fee64 = t595;
    *(uint8_t*)0x7fff001fee63 = t596;
    *(uint8_t*)0x7fff001fee62 = t597;
    *(uint8_t*)0x7fff001fee61 = t598;
    *(uint64_t*)0x7fff001fee60 = v7572;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t599;
    *(uint8_t*)0x7fff001fee7e = t600;
    *(uint8_t*)0x7fff001fee7d = t601;
    *(uint8_t*)0x7fff001fee7c = t602;
    *(uint8_t*)0x7fff001fee7b = t603;
    *(uint8_t*)0x7fff001fee7a = t604;
    *(uint8_t*)0x7fff001fee79 = t605;
    *(uint64_t*)0x7fff001fee78 = v7576;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t606;
    *(uint8_t*)0x7fff001fee86 = t607;
    *(uint8_t*)0x7fff001fee85 = t608;
    *(uint8_t*)0x7fff001fee84 = t609;
    *(uint8_t*)0x7fff001fee83 = t610;
    *(uint8_t*)0x7fff001fee82 = t611;
    *(uint8_t*)0x7fff001fee81 = t612;
    *(uint64_t*)0x7fff001fee80 = v7578;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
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

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v7586;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v7598;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7852;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v7866;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v7900;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd3;
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7913;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v7616;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x3d;
    *(uint64_t*)0x7fff001feef0 = v7975;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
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

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t627;
    *(uint8_t*)0x7fff001fef1e = t628;
    *(uint8_t*)0x7fff001fef1d = t629;
    *(uint8_t*)0x7fff001fef1c = t630;
    *(uint8_t*)0x7fff001fef1b = t631;
    *(uint8_t*)0x7fff001fef1a = t632;
    *(uint8_t*)0x7fff001fef19 = t633;
    *(uint64_t*)0x7fff001fef18 = v7596;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7991;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v7600;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t641;
    *(uint8_t*)0x7fff001fef36 = t642;
    *(uint8_t*)0x7fff001fef35 = t643;
    *(uint8_t*)0x7fff001fef34 = t644;
    *(uint8_t*)0x7fff001fef33 = t645;
    *(uint8_t*)0x7fff001fef32 = t646;
    *(uint8_t*)0x7fff001fef31 = t647;
    *(uint64_t*)0x7fff001fef30 = v7602;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7604;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t648;
    *(uint8_t*)0x7fff001fef56 = t649;
    *(uint8_t*)0x7fff001fef55 = t650;
    *(uint8_t*)0x7fff001fef54 = t651;
    *(uint8_t*)0x7fff001fef53 = t652;
    *(uint8_t*)0x7fff001fef52 = t653;
    *(uint8_t*)0x7fff001fef51 = t654;
    *(uint64_t*)0x7fff001fef50 = v7608;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v7610;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t655;
    *(uint8_t*)0x7fff001fef86 = t656;
    *(uint8_t*)0x7fff001fef85 = t657;
    *(uint8_t*)0x7fff001fef84 = t658;
    *(uint8_t*)0x7fff001fef83 = t659;
    *(uint8_t*)0x7fff001fef82 = t660;
    *(uint8_t*)0x7fff001fef81 = t661;
    *(uint64_t*)0x7fff001fef80 = v7988;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t662;
    *(uint8_t*)0x7fff001fef8e = t663;
    *(uint8_t*)0x7fff001fef8d = t664;
    *(uint8_t*)0x7fff001fef8c = t665;
    *(uint8_t*)0x7fff001fef8b = t666;
    *(uint8_t*)0x7fff001fef8a = t667;
    *(uint8_t*)0x7fff001fef89 = t668;
    *(uint64_t*)0x7fff001fef88 = v7618;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t669;
    *(uint8_t*)0x7fff001fefa6 = t670;
    *(uint8_t*)0x7fff001fefa5 = t671;
    *(uint8_t*)0x7fff001fefa4 = t672;
    *(uint8_t*)0x7fff001fefa3 = t673;
    *(uint8_t*)0x7fff001fefa2 = t674;
    *(uint8_t*)0x7fff001fefa1 = t675;
    *(uint64_t*)0x7fff001fefa0 = v7622;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141712224: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8291;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8313;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t676;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb1f = v7679;
    *(uint8_t*)0x7fff001feb1e = v7680;
    *(uint8_t*)0x7fff001feb1d = v7681;
    *(uint8_t*)0x7fff001feb1c = v7682;
    *(uint8_t*)0x7fff001feb1b = v7683;
    *(uint8_t*)0x7fff001feb1a = v7684;
    *(uint8_t*)0x7fff001feb19 = v7685;
    *(uint8_t*)0x7fff001feb18 = v7686;
    *(uint8_t*)0x7fff001feb17 = v7660;
    *(uint8_t*)0x7fff001feb16 = v7661;
    *(uint8_t*)0x7fff001feb15 = v7662;
    *(uint8_t*)0x7fff001feb14 = v7663;
    *(uint8_t*)0x7fff001feb13 = v7664;
    *(uint8_t*)0x7fff001feb12 = v7665;
    *(uint8_t*)0x7fff001feb11 = v7666;
    *(uint128_t*)0x7fff001feb10 = v8346;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint128_t*)0x7fff001feb20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t677;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb3f = v7709;
    *(uint8_t*)0x7fff001feb3e = v7710;
    *(uint8_t*)0x7fff001feb3d = v7711;
    *(uint8_t*)0x7fff001feb3c = v7712;
    *(uint8_t*)0x7fff001feb3b = v7713;
    *(uint8_t*)0x7fff001feb3a = v7714;
    *(uint8_t*)0x7fff001feb39 = v7715;
    *(uint8_t*)0x7fff001feb38 = v7716;
    *(uint8_t*)0x7fff001feb37 = v7690;
    *(uint8_t*)0x7fff001feb36 = v7691;
    *(uint8_t*)0x7fff001feb35 = v7692;
    *(uint8_t*)0x7fff001feb34 = v7693;
    *(uint8_t*)0x7fff001feb33 = v7694;
    *(uint8_t*)0x7fff001feb32 = v7695;
    *(uint8_t*)0x7fff001feb31 = v7696;
    *(uint128_t*)0x7fff001feb30 = v8423;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint128_t*)0x7fff001feb40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t678;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb5f = v7750;
    *(uint8_t*)0x7fff001feb5e = v7751;
    *(uint8_t*)0x7fff001feb5d = v7752;
    *(uint8_t*)0x7fff001feb5c = v7753;
    *(uint8_t*)0x7fff001feb5b = v7754;
    *(uint8_t*)0x7fff001feb5a = v7755;
    *(uint8_t*)0x7fff001feb59 = v7756;
    *(uint8_t*)0x7fff001feb58 = v7757;
    *(uint8_t*)0x7fff001feb57 = v7739;
    *(uint8_t*)0x7fff001feb56 = v7740;
    *(uint8_t*)0x7fff001feb55 = v7741;
    *(uint8_t*)0x7fff001feb54 = v7742;
    *(uint8_t*)0x7fff001feb53 = v7743;
    *(uint8_t*)0x7fff001feb52 = v7744;
    *(uint8_t*)0x7fff001feb51 = v7745;
    *(uint128_t*)0x7fff001feb50 = v8500;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint128_t*)0x7fff001feb60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint128_t*)0x7fff001feb70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint128_t*)0x7fff001feb80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feb9f = v7856;
    *(uint8_t*)0x7fff001feb9e = v7857;
    *(uint8_t*)0x7fff001feb9d = v7858;
    *(uint8_t*)0x7fff001feb9c = v7859;
    *(uint8_t*)0x7fff001feb9b = v7860;
    *(uint8_t*)0x7fff001feb9a = v7861;
    *(uint8_t*)0x7fff001feb99 = v7862;
    *(uint8_t*)0x7fff001feb98 = v7863;
    *(uint8_t*)0x7fff001feb97 = v7818;
    *(uint8_t*)0x7fff001feb96 = v7819;
    *(uint8_t*)0x7fff001feb95 = v7820;
    *(uint8_t*)0x7fff001feb94 = v7821;
    *(uint8_t*)0x7fff001feb93 = v7822;
    *(uint8_t*)0x7fff001feb92 = v7823;
    *(uint8_t*)0x7fff001feb91 = v7824;
    *(uint128_t*)0x7fff001feb90 = v8653;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint128_t*)0x7fff001feba0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xef;
    *(uint128_t*)0x7fff001febb0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x40;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x3d;
    *(uint8_t*)0x7fff001febc8 = 0xc3;
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint128_t*)0x7fff001febc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint128_t*)0x7fff001febd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint128_t*)0x7fff001febe0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t680;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001febff = v8046;
    *(uint8_t*)0x7fff001febfe = v8047;
    *(uint8_t*)0x7fff001febfd = v8048;
    *(uint8_t*)0x7fff001febfc = v8049;
    *(uint8_t*)0x7fff001febfb = v8050;
    *(uint8_t*)0x7fff001febfa = v8051;
    *(uint8_t*)0x7fff001febf9 = v8052;
    *(uint8_t*)0x7fff001febf7 = v8035;
    *(uint8_t*)0x7fff001febf6 = v8036;
    *(uint8_t*)0x7fff001febf5 = v8037;
    *(uint8_t*)0x7fff001febf4 = v8038;
    *(uint8_t*)0x7fff001febf3 = v8039;
    *(uint8_t*)0x7fff001febf2 = v8040;
    *(uint8_t*)0x7fff001febf1 = v8041;
    *(uint128_t*)0x7fff001febf0 = v8882;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec0f = v8068;
    *(uint8_t*)0x7fff001fec0e = v8069;
    *(uint8_t*)0x7fff001fec0d = v8070;
    *(uint8_t*)0x7fff001fec0c = v8071;
    *(uint8_t*)0x7fff001fec0b = v8072;
    *(uint8_t*)0x7fff001fec0a = v8073;
    *(uint8_t*)0x7fff001fec09 = v8074;
    *(uint8_t*)0x7fff001fec08 = v8075;
    *(uint8_t*)0x7fff001fec07 = v8057;
    *(uint8_t*)0x7fff001fec06 = v8058;
    *(uint8_t*)0x7fff001fec05 = v8059;
    *(uint8_t*)0x7fff001fec04 = v8060;
    *(uint8_t*)0x7fff001fec03 = v8061;
    *(uint8_t*)0x7fff001fec02 = v8062;
    *(uint8_t*)0x7fff001fec01 = v8063;
    *(uint128_t*)0x7fff001fec00 = v8921;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint128_t*)0x7fff001fec10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec2f = v8109;
    *(uint8_t*)0x7fff001fec2e = v8110;
    *(uint8_t*)0x7fff001fec2d = v8111;
    *(uint8_t*)0x7fff001fec2c = v8112;
    *(uint8_t*)0x7fff001fec2b = v8113;
    *(uint8_t*)0x7fff001fec2a = v8114;
    *(uint8_t*)0x7fff001fec29 = v8115;
    *(uint8_t*)0x7fff001fec28 = v8116;
    *(uint8_t*)0x7fff001fec27 = v8090;
    *(uint8_t*)0x7fff001fec26 = v8091;
    *(uint8_t*)0x7fff001fec25 = v8092;
    *(uint8_t*)0x7fff001fec24 = v8093;
    *(uint8_t*)0x7fff001fec23 = v8094;
    *(uint8_t*)0x7fff001fec22 = v8095;
    *(uint8_t*)0x7fff001fec21 = v8096;
    *(uint128_t*)0x7fff001fec20 = v8998;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = v8169;
    *(uint8_t*)0x7fff001fec5e = v8170;
    *(uint8_t*)0x7fff001fec5d = v8171;
    *(uint8_t*)0x7fff001fec5c = v8172;
    *(uint8_t*)0x7fff001fec5b = v8173;
    *(uint8_t*)0x7fff001fec5a = v8174;
    *(uint8_t*)0x7fff001fec59 = v8175;
    *(uint8_t*)0x7fff001fec57 = v8150;
    *(uint8_t*)0x7fff001fec56 = v8151;
    *(uint8_t*)0x7fff001fec55 = v8152;
    *(uint8_t*)0x7fff001fec54 = v8153;
    *(uint8_t*)0x7fff001fec53 = v8154;
    *(uint8_t*)0x7fff001fec52 = v8155;
    *(uint8_t*)0x7fff001fec51 = v8156;
    *(uint128_t*)0x7fff001fec50 = v9113;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t684;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = v8199;
    *(uint8_t*)0x7fff001fec6e = v8200;
    *(uint8_t*)0x7fff001fec6d = v8201;
    *(uint8_t*)0x7fff001fec6c = v8202;
    *(uint8_t*)0x7fff001fec6b = v8203;
    *(uint8_t*)0x7fff001fec6a = v8204;
    *(uint8_t*)0x7fff001fec69 = v8205;
    *(uint8_t*)0x7fff001fec68 = v8206;
    *(uint8_t*)0x7fff001fec67 = v8180;
    *(uint8_t*)0x7fff001fec66 = v8181;
    *(uint8_t*)0x7fff001fec65 = v8182;
    *(uint8_t*)0x7fff001fec64 = v8183;
    *(uint8_t*)0x7fff001fec63 = v8184;
    *(uint8_t*)0x7fff001fec62 = v8185;
    *(uint8_t*)0x7fff001fec61 = v8186;
    *(uint128_t*)0x7fff001fec60 = v9152;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = v8210;
    *(uint8_t*)0x7fff001fec7e = v8211;
    *(uint8_t*)0x7fff001fec7d = v8212;
    *(uint8_t*)0x7fff001fec7c = v8213;
    *(uint8_t*)0x7fff001fec7b = v8214;
    *(uint8_t*)0x7fff001fec7a = v8215;
    *(uint8_t*)0x7fff001fec79 = v8216;
    *(uint8_t*)0x7fff001fec77 = v8191;
    *(uint8_t*)0x7fff001fec76 = v8192;
    *(uint8_t*)0x7fff001fec75 = v8193;
    *(uint8_t*)0x7fff001fec74 = v8194;
    *(uint8_t*)0x7fff001fec73 = v8195;
    *(uint8_t*)0x7fff001fec72 = v8196;
    *(uint8_t*)0x7fff001fec71 = v8197;
    *(uint128_t*)0x7fff001fec70 = v9191;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412b6ae9: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t686;
    *(uint8_t*)0x7fff001feff6 = t687;
    *(uint8_t*)0x7fff001feff5 = t688;
    *(uint8_t*)0x7fff001feff4 = t689;
    *(uint8_t*)0x7fff001feff3 = t690;
    *(uint8_t*)0x7fff001feff2 = t691;
    *(uint8_t*)0x7fff001feff1 = t692;
    *(uint64_t*)0x7fff001feff0 = v9341;

    // 0x1412b6aed: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t693;
    *(uint8_t*)0x7fff001fefee = t694;
    *(uint8_t*)0x7fff001fefed = t695;
    *(uint8_t*)0x7fff001fefec = t696;
    *(uint8_t*)0x7fff001fefeb = t697;
    *(uint8_t*)0x7fff001fefea = t698;
    *(uint8_t*)0x7fff001fefe9 = t699;
    *(uint64_t*)0x7fff001fefe8 = v9329;

    // 0x1412b6af1: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t700;
    *(uint8_t*)0x7fff001fefe6 = t701;
    *(uint8_t*)0x7fff001fefe5 = t702;
    *(uint8_t*)0x7fff001fefe4 = t703;
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint64_t*)0x7fff001fefe0 = v9339;

    // 0x1412b6af5: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v9327;

    // 0x1412b6af9: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t714;
    *(uint8_t*)0x7fff001fefd6 = t715;
    *(uint8_t*)0x7fff001fefd5 = t716;
    *(uint8_t*)0x7fff001fefd4 = t717;
    *(uint8_t*)0x7fff001fefd3 = t718;
    *(uint8_t*)0x7fff001fefd2 = t719;
    *(uint8_t*)0x7fff001fefd1 = t720;
    *(uint64_t*)0x7fff001fefd0 = v9331;

    // 0x1412b6afd: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t721;
    *(uint8_t*)0x7fff001fefce = t722;
    *(uint8_t*)0x7fff001fefcd = t723;
    *(uint8_t*)0x7fff001fefcc = t724;
    *(uint8_t*)0x7fff001fefcb = t725;
    *(uint8_t*)0x7fff001fefca = t726;
    *(uint8_t*)0x7fff001fefc9 = t727;
    *(uint64_t*)0x7fff001fefc8 = v9347;

    // 0x1412b6b01: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t728;
    *(uint8_t*)0x7fff001fefc6 = t729;
    *(uint8_t*)0x7fff001fefc5 = t730;
    *(uint8_t*)0x7fff001fefc4 = t731;
    *(uint8_t*)0x7fff001fefc3 = t732;
    *(uint8_t*)0x7fff001fefc2 = t733;
    *(uint8_t*)0x7fff001fefc1 = t734;
    *(uint64_t*)0x7fff001fefc0 = v9343;

    // 0x1412b6b05: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t735;
    *(uint8_t*)0x7fff001fefbe = t736;
    *(uint8_t*)0x7fff001fefbd = t737;
    *(uint8_t*)0x7fff001fefbc = t738;
    *(uint8_t*)0x7fff001fefbb = t739;
    *(uint8_t*)0x7fff001fefba = t740;
    *(uint8_t*)0x7fff001fefb9 = t741;
    *(uint64_t*)0x7fff001fefb8 = v9345;

    // 0x1412b6b09: movups xmmword ptr [r8 - 0x58], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x1412b6b15: mov qword ptr [r8 - 0x160], 0xeacfb4a
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xfb;
    *(uint64_t*)0x7fff001fee98 = 0xeacfb4a;

    // 0x1412b6b20: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v9458;

    // 0x1412b6b27: mov dword ptr [r8 - 0x234], 0
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1412b6b32: mov qword ptr [r8 - 0x240], 0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = 0x0;

    // 0x1412b6b44: mov qword ptr [r8 - 0x320], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x1b;
    *(uint8_t*)0x7fff001fecd9 = 0x8;
    *(uint64_t*)0x7fff001fecd8 = v9500;

    // 0x1412b6b58: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001feb17 = t742;
    *(uint8_t*)0x7fff001feb16 = t743;
    *(uint8_t*)0x7fff001feb15 = t744;
    *(uint8_t*)0x7fff001feb14 = t745;
    *(uint8_t*)0x7fff001feb13 = t746;
    *(uint8_t*)0x7fff001feb12 = t747;
    *(uint8_t*)0x7fff001feb11 = t748;
    *(uint64_t*)0x7fff001feb10 = v9515;

    // 0x1412b6b5c: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001feb57 = t742;
    *(uint8_t*)0x7fff001feb56 = t743;
    *(uint8_t*)0x7fff001feb55 = t744;
    *(uint8_t*)0x7fff001feb54 = t745;
    *(uint8_t*)0x7fff001feb53 = t746;
    *(uint8_t*)0x7fff001feb52 = t747;
    *(uint8_t*)0x7fff001feb51 = t748;
    *(uint64_t*)0x7fff001feb50 = v9515;

    // 0x1412b6b61: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feb97 = t749;
    *(uint8_t*)0x7fff001feb96 = t750;
    *(uint8_t*)0x7fff001feb95 = t751;
    *(uint8_t*)0x7fff001feb94 = t752;
    *(uint8_t*)0x7fff001feb93 = t753;
    *(uint8_t*)0x7fff001feb92 = t754;
    *(uint8_t*)0x7fff001feb91 = t755;
    *(uint64_t*)0x7fff001feb90 = v9325;

    // 0x1412b6b69: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xee;
    *(uint64_t*)0x7fff001febf8 = v9458;

    // 0x1412b6b71: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fec5f = t756;
    *(uint8_t*)0x7fff001fec5e = t757;
    *(uint8_t*)0x7fff001fec5d = t758;
    *(uint8_t*)0x7fff001fec5c = t759;
    *(uint8_t*)0x7fff001fec5b = t760;
    *(uint8_t*)0x7fff001fec5a = t761;
    *(uint8_t*)0x7fff001fec59 = t762;
    *(uint64_t*)0x7fff001fec58 = v9349;

    // 0x1412b6b79: mov qword ptr [r12 + 0x168], 0x400
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint64_t*)0x7fff001fec78 = 0x400;

    // 0x140394b3f: call 0x14038d3d8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x1;
    *(uint8_t*)0x7fff001feb0b = 0x40;
    *(uint8_t*)0x7fff001feb0a = 0x39;
    *(uint8_t*)0x7fff001feb09 = 0x4b;
    *(uint64_t*)0x7fff001feb08 = 0x140394b44;

    // 0x140394b4c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x39;
    *(uint8_t*)0x7fff001fecc9 = 0x4b;
    *(uint64_t*)0x7fff001fecc8 = 0x140394b50;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fecc7 = t763;
    *(uint8_t*)0x7fff001fecc6 = t764;
    *(uint8_t*)0x7fff001fecc5 = t765;
    *(uint8_t*)0x7fff001fecc4 = t766;
    *(uint8_t*)0x7fff001fecc3 = t767;
    *(uint8_t*)0x7fff001fecc2 = t768;
    *(uint8_t*)0x7fff001fecc1 = t769;
    *(uint64_t*)0x7fff001fecc0 = v9631;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fecbf = t770;
    *(uint8_t*)0x7fff001fecbe = t771;
    *(uint8_t*)0x7fff001fecbd = t772;
    *(uint8_t*)0x7fff001fecbc = t773;
    *(uint8_t*)0x7fff001fecbb = t774;
    *(uint8_t*)0x7fff001fecba = t775;
    *(uint8_t*)0x7fff001fecb9 = t776;
    *(uint64_t*)0x7fff001fecb8 = v9663;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fecb7 = t777;
    *(uint8_t*)0x7fff001fecb6 = t778;
    *(uint8_t*)0x7fff001fecb5 = t779;
    *(uint8_t*)0x7fff001fecb4 = t780;
    *(uint8_t*)0x7fff001fecb3 = t781;
    *(uint8_t*)0x7fff001fecb2 = t782;
    *(uint8_t*)0x7fff001fecb1 = t783;
    *(uint64_t*)0x7fff001fecb0 = v9661;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x1b;
    *(uint8_t*)0x7fff001fec89 = 0x9;
    *(uint64_t*)0x7fff001fec88 = 0x1401b090d;

    // 0xcea506235f8c3ff0: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t784;
    *(uint8_t*)0xc0cb3e3546809b42 = t784;

    // 0xcea506235f8c3ff2: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t785;
    *(uint8_t*)0xc0cb3e3546809b42 = t785;

    // 0xcea506235f8c3ff4: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t786;
    *(uint8_t*)0xc0cb3e3546809b42 = t786;

    // 0xcea506235f8c3ff6: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t787;
    *(uint8_t*)0xc0cb3e3546809b42 = t787;

    // 0xcea506235f8c3ff8: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t788;
    *(uint8_t*)0xc0cb3e3546809b42 = t788;

    // 0xcea506235f8c3ffa: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t789;
    *(uint8_t*)0xc0cb3e3546809b42 = t789;

    // 0xcea506235f8c3ffc: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t790;
    *(uint8_t*)0xc0cb3e3546809b42 = t790;

    // 0xcea506235f8c3ffe: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t791;
    *(uint8_t*)0xc0cb3e3546809b42 = t791;

    // 0xcea506235f8c4000: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t792;
    *(uint8_t*)0xc0cb3e3546809b42 = t792;

    // 0xcea506235f8c4002: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t793;
    *(uint8_t*)0xc0cb3e3546809b42 = t793;

    // 0xcea506235f8c4004: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t794;
    *(uint8_t*)0xc0cb3e3546809b42 = t794;

    // 0xcea506235f8c4006: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t795;
    *(uint8_t*)0xc0cb3e3546809b42 = t795;

    // 0xcea506235f8c4008: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t796;
    *(uint8_t*)0xc0cb3e3546809b42 = t796;

    // 0xcea506235f8c400a: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t797;
    *(uint8_t*)0xc0cb3e3546809b42 = t797;

    // 0xcea506235f8c400c: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t798;
    *(uint8_t*)0xc0cb3e3546809b42 = t798;

    // 0xcea506235f8c400e: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t799;
    *(uint8_t*)0xc0cb3e3546809b42 = t799;

    // 0xcea506235f8c4010: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t800;
    *(uint8_t*)0xc0cb3e3546809b42 = t800;

    // 0xcea506235f8c4012: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t801;
    *(uint8_t*)0xc0cb3e3546809b42 = t801;

    // 0xcea506235f8c4014: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t802;
    *(uint8_t*)0xc0cb3e3546809b42 = t802;

    // 0xcea506235f8c4016: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t803;
    *(uint8_t*)0xc0cb3e3546809b42 = t803;

    // 0xcea506235f8c4018: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t804;
    *(uint8_t*)0xc0cb3e3546809b42 = t804;

    // 0xcea506235f8c401a: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t805;
    *(uint8_t*)0xc0cb3e3546809b42 = t805;

    // 0xcea506235f8c401c: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t806;
    *(uint8_t*)0xc0cb3e3546809b42 = t806;

    // 0xcea506235f8c401e: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t807;
    *(uint8_t*)0xc0cb3e3546809b42 = t807;

    // 0xcea506235f8c4020: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t808;
    *(uint8_t*)0xc0cb3e3546809b42 = t808;

    // 0xcea506235f8c4022: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t809;
    *(uint8_t*)0xc0cb3e3546809b42 = t809;

    // 0xcea506235f8c4024: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t810;
    *(uint8_t*)0xc0cb3e3546809b42 = t810;

    // 0xcea506235f8c4026: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t811;
    *(uint8_t*)0xc0cb3e3546809b42 = t811;

    // 0xcea506235f8c4028: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t812;
    *(uint8_t*)0xc0cb3e3546809b42 = t812;

    // 0xcea506235f8c402a: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t813;
    *(uint8_t*)0xc0cb3e3546809b42 = t813;

    // 0xcea506235f8c402c: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t814;
    *(uint8_t*)0xc0cb3e3546809b42 = t814;

    // 0xcea506235f8c402e: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t815;
    *(uint8_t*)0xc0cb3e3546809b42 = t815;

    // 0xcea506235f8c4030: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t816;
    *(uint8_t*)0xc0cb3e3546809b42 = t816;

    // 0xcea506235f8c4032: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t817;
    *(uint8_t*)0xc0cb3e3546809b42 = t817;

    // 0xcea506235f8c4034: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t818;
    *(uint8_t*)0xc0cb3e3546809b42 = t818;

    // 0xcea506235f8c4036: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t819;
    *(uint8_t*)0xc0cb3e3546809b42 = t819;

    // 0xcea506235f8c4038: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t820;
    *(uint8_t*)0xc0cb3e3546809b42 = t820;

    // 0xcea506235f8c403a: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t821;
    *(uint8_t*)0xc0cb3e3546809b42 = t821;

    // 0xcea506235f8c403c: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t822;
    *(uint8_t*)0xc0cb3e3546809b42 = t822;

    // 0xcea506235f8c403e: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t823;
    *(uint8_t*)0xc0cb3e3546809b42 = t823;

    // 0xcea506235f8c4040: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t824;
    *(uint8_t*)0xc0cb3e3546809b42 = t824;

    // 0xcea506235f8c4042: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t825;
    *(uint8_t*)0xc0cb3e3546809b42 = t825;

    // 0xcea506235f8c4044: add byte ptr [rax], al
    *(uint8_t*)0xc0cb3e3546809b42 = t826;
    *(uint8_t*)0xc0cb3e3546809b42 = t826;
```
