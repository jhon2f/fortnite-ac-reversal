# Devirtualized pseudocode — chain bdll_1803bc249

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc249` |
| seed | `0xb5592b5f0714b9f1` |
| insns_emulated | `4000` |
| expected_insns | `1961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005d0a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2341 |
| raw mem_writes | 1846 |
| stmts after lifting | 4187 |
| constant-only writes before fold | 2626 |
| constant-only writes after fold  | 2626 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 1271 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18005d0ab
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v4322 ^ v4318)
    t3 = (v4324 * v4318)
    t4 = (v4335 >> 0x3c)
    t5 = (v4344 >> 0x20)
    t6 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
    t7 = (v4362 ^ v4360)
    t8 = (v4364 * v4360)
    t9 = (v4375 >> 0x3c)
   t10 = (v4384 >> 0x20)
   t11 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t12 = (v4353 ^ v4331)
   t13 = (v4400 * v4318)
   t14 = (v4393 ^ v4371)
   t15 = (v4411 * v4360)
   t16 = (v4418 ^ v4407)
   t17 = (v4516 ^ v4514)
   t18 = (v4518 * v4514)
   t19 = (v4529 >> 0x3c)
   t20 = (v4538 >> 0x20)
   t21 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
   t22 = (v4547 ^ v4525)
   t23 = (v4554 * v4514)
   t24 = (v4561 ^ v4407)
   t25 = (v4588 ^ v4586)
   t26 = (v4590 * v4586)
   t27 = (v4601 >> 0x3c)
   t28 = (v4610 >> 0x20)
   t29 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t30 = (v4619 ^ v4597)
   t31 = (v4626 * v4586)
   t32 = (v4633 ^ v4407)
   t33 = concat(extract<63:8>(v4493), ((v4652 == 1) ? 0x1 : 0x0))
   t34 = (v4662 ^ v4660)
   t35 = (v4664 * v4660)
   t36 = (v4675 >> 0x3c)
   t37 = (v4684 >> 0x20)
   t38 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t39 = (v4693 ^ v4671)
   t40 = (v4700 * v4660)
   t41 = (v4707 ^ v4407)
   t42 = (v4711 - v4310)
   t43 = (v4745 + v4726)
   t44 = concat(0x0, ((v4580 == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((v4580 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, ((((v4580 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)) & ((v4652 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v4876)
   t48 = zext<?>(v4879)
   t49 = (v4747 * v4880)
   t50 = -(v4926)
   t51 = (v5267 - v4898)
   t52 = (v5275 - v5283)
   t53 = (v5293 + v5285)
   t54 = (v5307 ^ v5303)
   t55 = (v5309 * v5303)
   t56 = (v5320 >> 0x3c)
   t57 = (v5329 >> 0x20)
   t58 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t59 = (v5338 ^ v5316)
   t60 = (v5354 ^ v5352)
   t61 = (v5356 * v5352)
   t62 = (v5367 >> 0x3c)
   t63 = (v5376 >> 0x20)
   t64 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t65 = (v5345 * v5303)
   t66 = (v5385 ^ v5363)
   t67 = (v5396 * v5352)
   t68 = (v5403 ^ v5392)
   t69 = (v5305 ^ v5414)
   t70 = (v5418 * v5414)
   t71 = (v5429 >> 0x3c)
   t72 = (v5438 >> 0x20)
   t73 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
   t74 = (v5454 ^ v5407)
   t75 = (v5447 ^ v5425)
   t76 = (v5463 * v5414)
   t77 = (v5470 ^ v5392)
   t78 = (v5481 ^ v5474)
   t79 = (v5483 | v5456)
   t80 = (v5499 ^ v5497)
   t81 = (v5501 * v5497)
   t82 = (v5512 >> 0x3c)
   t83 = (v5521 >> 0x20)
   t84 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t85 = (v5530 ^ v5508)
   t86 = (v5537 * v5497)
   t87 = (v5544 ^ v5392)
   t88 = (v5555 ^ v5548)
   t89 = (v5557 | v5490)
   t90 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
   t91 = (v5606 ^ v5604)
   t92 = (v5608 * v5604)
   t93 = (v5619 >> 0x3c)
   t94 = (v5628 >> 0x20)
   t95 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t96 = (v5637 ^ v5615)
   t97 = (v5661 * v5604)
   t98 = (v5668 ^ v5392)
   t99 = (v5672 - v4310)
  t100 = (v5687 - v4898)
  t101 = (v5695 - v5283)
  t102 = (v5703 - v5584)
  t103 = (v5719 + v5711)
  t104 = (v5729 + v4926)
  t105 = (v5737 + v5283)
  t106 = (v5745 + v5584)
  t107 = (v5761 + v5753)
  t108 = zext<?>(v5771)
  t109 = (v5721 * v5772)
  t110 = (v5763 + v5779)
  t111 = (v5811 - v5809)
  t112 = concat(extract<63:8>(v5779), 0x0)
  t113 = concat(extract<63:8>(v5584), 0x0)
  t114 = (v5813 * v5856)
  t115 = (v5863 + v5809)
  t116 = (v5888 - v5886)
  t117 = (v5890 * v5856)
  t118 = (v5898 + v5886)
  t119 = (v5934 ^ v5886)
  t120 = (v5949 * v5942)
  t121 = (v5955 * v5942)
  t122 = (v5957 + v5809)
  t123 = (v5973 | v5772)
  t124 = (v6000 | v5993)
  t125 = (v6007 | v5566)
  t126 = (v6014 | v4299)
  t127 = (v5961 * v6021)
  t128 = (v6028 + v5951)
  t129 = (v6062 ^ v5886)
  t130 = (v6077 * v6070)
  t131 = (v6083 * v6070)
  t132 = (v6085 + v3258)
  t133 = (v6089 * v6021)
  t134 = (v6097 + v6079)
  t135 = (v6131 ^ v5886)
  t136 = (v6146 * v6139)
  t137 = (v6152 * v6139)
  t138 = (v6154 + v2792)
  t139 = (v6158 * v6021)
  t140 = (v6166 + v6148)
  t141 = zext<?>(v6189)
  t142 = concat(extract<63:8>(v5886), 0x2)
  t143 = concat(extract<63:8>(v6190), 0x2)
  t144 = zext<?>(v6214)
  t145 = zext<?>(v6222)
  t146 = (v6249 * v6241)
  t147 = (v6283 * v6021)
  t148 = concat(extract<63:8>(v6295), ((v4580 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v6295), (((v4580 == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v6295), ((((v4580 == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)) & ((v4508 == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v6380)
  t152 = zext<?>(v6385)
  t153 = zext<?>(v6458)
  t154 = zext<?>(v6475)
  t155 = zext<?>(v6483)
  t156 = zext<?>(v6491)
  t157 = (v6499 * v6336)
  t158 = extract<127:64>((zext<?>(v6499) * 0xe4631b0fd8f6a22a))
  t159 = (v6344 * v6492)
  t160 = (v6502 + v6506)
  t161 = (v6501 + v6305)
  t162 = ((v6510 + v6322) + zext<?>(v6520))
  t163 = (v6534 + v6518)
  t164 = ((v6544 + v6526) + zext<?>(v6538))
  t165 = zext<?>(v6587)
  t166 = zext<?>(v6597)
  t167 = zext<?>(v6605)
  t168 = (v6606 | v5772)
  t169 = (v6613 | v6620)
  t170 = (v6629 * v6622)
  t171 = (v6635 + v6631)
  t172 = (v6674 + v3336)
  t173 = (v6676 + v6670)
  t174 = (v6684 * v6021)
  t175 = (v6698 + v6692)
  t176 = (v6821 * v6585)
  t177 = (v6811 - v6823)
  t178 = (v6796 + v6827)
  t179 = (v6827 - v6843)
  t180 = (v6819 + v6847)
  t181 = (v6847 - v6863)
  t182 = (v6875 + v6867)
  t183 = (v6877 * v5772)
  t184 = (v6889 + v6823)
  t185 = (v6897 + v6843)
  t186 = (v6905 + v6863)
  t187 = (v6913 + v6885)
  t188 = (v6929 + v6921)
  t189 = (v6931 + v5783)
  t190 = zext<?>(v7025)
  t191 = extract<63:56>(v2059)
  t192 = extract<55:48>(v2059)
  t193 = extract<47:40>(v2059)
  t194 = extract<39:32>(v2059)
  t195 = extract<31:24>(v2059)
  t196 = extract<23:16>(v2059)
  t197 = extract<15:8>(v2059)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2247)
  t248 = extract<55:48>(v2247)
  t249 = extract<47:40>(v2247)
  t250 = extract<39:32>(v2247)
  t251 = extract<31:24>(v2247)
  t252 = extract<23:16>(v2247)
  t253 = extract<15:8>(v2247)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2792)
  t276 = extract<55:48>(v2792)
  t277 = extract<47:40>(v2792)
  t278 = extract<39:32>(v2792)
  t279 = extract<31:24>(v2792)
  t280 = extract<23:16>(v2792)
  t281 = extract<15:8>(v2792)
  t282 = extract<63:56>(v3206)
  t283 = extract<55:48>(v3206)
  t284 = extract<47:40>(v3206)
  t285 = extract<39:32>(v3206)
  t286 = extract<31:24>(v3206)
  t287 = extract<23:16>(v3206)
  t288 = extract<15:8>(v3206)
  t289 = extract<63:56>(v3219)
  t290 = extract<55:48>(v3219)
  t291 = extract<47:40>(v3219)
  t292 = extract<39:32>(v3219)
  t293 = extract<31:24>(v3219)
  t294 = extract<23:16>(v3219)
  t295 = extract<15:8>(v3219)
  t296 = extract<63:56>(v3232)
  t297 = extract<55:48>(v3232)
  t298 = extract<47:40>(v3232)
  t299 = extract<39:32>(v3232)
  t300 = extract<31:24>(v3232)
  t301 = extract<23:16>(v3232)
  t302 = extract<15:8>(v3232)
  t303 = extract<63:56>(v3245)
  t304 = extract<55:48>(v3245)
  t305 = extract<47:40>(v3245)
  t306 = extract<39:32>(v3245)
  t307 = extract<31:24>(v3245)
  t308 = extract<23:16>(v3245)
  t309 = extract<15:8>(v3245)
  t310 = extract<63:56>(v3258)
  t311 = extract<55:48>(v3258)
  t312 = extract<47:40>(v3258)
  t313 = extract<39:32>(v3258)
  t314 = extract<31:24>(v3258)
  t315 = extract<23:16>(v3258)
  t316 = extract<15:8>(v3258)
  t317 = extract<63:56>(v3297)
  t318 = extract<55:48>(v3297)
  t319 = extract<47:40>(v3297)
  t320 = extract<39:32>(v3297)
  t321 = extract<31:24>(v3297)
  t322 = extract<23:16>(v3297)
  t323 = extract<15:8>(v3297)
  t324 = extract<63:56>(v3336)
  t325 = extract<55:48>(v3336)
  t326 = extract<47:40>(v3336)
  t327 = extract<39:32>(v3336)
  t328 = extract<31:24>(v3336)
  t329 = extract<23:16>(v3336)
  t330 = extract<15:8>(v3336)
  t331 = (v4493 - v4500)
  t332 = ((v4508 == 1) ? 0x1 : 0x0)
  t333 = (v4565 - v4572)
  t334 = ((v4580 == 1) ? 0x1 : 0x0)
  t335 = (v4637 - v4644)
  t336 = ((v4652 == 1) ? 0x1 : 0x0)
  t337 = ((((v4580 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)) & ((v4652 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v4875)
  t339 = (v4876 & 0x1)
  t340 = extract<63:56>(v4880)
  t341 = extract<55:48>(v4880)
  t342 = extract<47:40>(v4880)
  t343 = extract<39:32>(v4880)
  t344 = extract<31:24>(v4879)
  t345 = extract<23:16>(v4879)
  t346 = extract<15:8>(v4879)
  t347 = extract<63:56>(v4926)
  t348 = extract<55:48>(v4926)
  t349 = extract<47:40>(v4926)
  t350 = extract<39:32>(v4926)
  t351 = extract<31:24>(v4926)
  t352 = extract<23:16>(v4926)
  t353 = extract<15:8>(v4926)
  t354 = extract<63:56>(v4962)
  t355 = extract<55:48>(v4962)
  t356 = extract<47:40>(v4962)
  t357 = extract<39:32>(v4962)
  t358 = extract<31:24>(v4962)
  t359 = extract<23:16>(v4962)
  t360 = extract<15:8>(v4962)
  t361 = (extract<31:0>(v5602) & 0x1)
  t362 = extract<63:56>(v5783)
  t363 = extract<55:48>(v5783)
  t364 = extract<47:40>(v5783)
  t365 = extract<39:32>(v5783)
  t366 = extract<31:24>(v5783)
  t367 = extract<23:16>(v5783)
  t368 = extract<15:8>(v5783)
  t369 = extract<63:56>(v5867)
  t370 = extract<55:48>(v5867)
  t371 = extract<47:40>(v5867)
  t372 = extract<39:32>(v5867)
  t373 = extract<31:24>(v5867)
  t374 = extract<23:16>(v5867)
  t375 = extract<15:8>(v5867)
  t376 = extract<63:56>(v5902)
  t377 = extract<55:48>(v5902)
  t378 = extract<47:40>(v5902)
  t379 = extract<39:32>(v5902)
  t380 = extract<31:24>(v5902)
  t381 = extract<23:16>(v5902)
  t382 = extract<15:8>(v5902)
  t383 = extract<63:56>(v6032)
  t384 = extract<55:48>(v6032)
  t385 = extract<47:40>(v6032)
  t386 = extract<39:32>(v6032)
  t387 = extract<31:24>(v6032)
  t388 = extract<23:16>(v6032)
  t389 = extract<15:8>(v6032)
  t390 = extract<63:56>(v6101)
  t391 = extract<55:48>(v6101)
  t392 = extract<47:40>(v6101)
  t393 = extract<39:32>(v6101)
  t394 = extract<31:24>(v6101)
  t395 = extract<23:16>(v6101)
  t396 = extract<15:8>(v6101)
  t397 = extract<63:56>(v6170)
  t398 = extract<55:48>(v6170)
  t399 = extract<47:40>(v6170)
  t400 = extract<39:32>(v6170)
  t401 = extract<31:24>(v6170)
  t402 = extract<23:16>(v6170)
  t403 = extract<15:8>(v6170)
  t404 = extract<31:0>(v5843)
  t405 = (v4879 | 0x1)
  t406 = (v6214 | 0x1)
  t407 = extract<63:56>(v6260)
  t408 = extract<55:48>(v6260)
  t409 = extract<47:40>(v6260)
  t410 = extract<39:32>(v6260)
  t411 = extract<31:24>(v6260)
  t412 = extract<23:16>(v6260)
  t413 = extract<15:8>(v6260)
  t414 = extract<63:56>(v6295)
  t415 = extract<55:48>(v6295)
  t416 = extract<47:40>(v6295)
  t417 = extract<39:32>(v6295)
  t418 = extract<31:24>(v6295)
  t419 = extract<23:16>(v6295)
  t420 = extract<15:8>(v6295)
  t421 = ((((v4580 == 1) ? 0x1 : 0x0) & ((v4652 == 1) ? 0x1 : 0x0)) & ((v4508 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v6379)
  t423 = (v6380 & 0x1)
  t424 = (0x1 | v5771)
  t425 = (v6385 | v6458)
  t426 = (v6475 | 0x1)
  t427 = (v6483 | 0x1)
  t428 = extract<63:56>(v6536)
  t429 = extract<55:48>(v6536)
  t430 = extract<47:40>(v6536)
  t431 = extract<39:32>(v6536)
  t432 = extract<31:24>(v6536)
  t433 = extract<23:16>(v6536)
  t434 = extract<15:8>(v6536)
  t435 = extract<63:56>(v6546)
  t436 = extract<55:48>(v6546)
  t437 = extract<47:40>(v6546)
  t438 = extract<39:32>(v6546)
  t439 = extract<31:24>(v6546)
  t440 = extract<23:16>(v6546)
  t441 = extract<15:8>(v6546)
  t442 = (0x2 | v4879)
  t443 = (0x2 & v6587)
  t444 = (v6597 & 0x1)
  t445 = extract<63:56>(v6706)
  t446 = extract<55:48>(v6706)
  t447 = extract<47:40>(v6706)
  t448 = extract<39:32>(v6706)
  t449 = extract<31:24>(v6706)
  t450 = extract<23:16>(v6706)
  t451 = extract<15:8>(v6706)
  t452 = concat(v6566, v6567, v6568, v6569, v6570, v6571, v6572, v6573, v6555, v6556, v6557, v6558, v6559, v6560, v6561, v6562)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ede0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dcf471: mov rbp, rsp
    rbp = v2770;

    // 0x180dcf47b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x180dcf483: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180dcf492: mov rsi, rdx
    rsi = v2796;

    // 0x180dcf495: sub rsi, r14
    rsi = t1;

    // 0x180dcf49f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180dcf4cb: mov rbx, rdi
    rbx = v2852;

    // 0x180dcf4d8: mov r8, rcx
    r8 = v2794;

    // 0x180dcf4db: mov r10, rcx
    r10 = v2794;

    // 0x180dcf4de: xor r8, rdi
    r8 = v2856;

    // 0x180dcf4e5: mov rcx, r8
    rcx = v2869;

    // 0x180dcf4ec: mov rax, r8
    rax = v2869;

    // 0x180dcf4f3: shr rax, cl
    rax = v2884;

    // 0x180dcf503: mov r9, r10
    r9 = v2860;

    // 0x180dcf506: mov r11, r10
    r11 = v2860;

    // 0x180dcf509: xor r9, r8
    r9 = v2905;

    // 0x180dcf510: mov rcx, r9
    rcx = v2918;

    // 0x180dcf517: mov r10, r9
    r10 = v2918;

    // 0x180dcf51e: shr r10, cl
    r10 = v2933;

    // 0x180dcf521: imul rsi, rbx
    rsi = v2800;

    // 0x180dcf54a: mov r9, r11
    r9 = v2909;

    // 0x180dcf54d: xor r9, rdi
    r9 = v2982;

    // 0x180dcf554: mov rcx, r9
    rcx = v2993;

    // 0x180dcf55b: mov r10, r9
    r10 = v2993;

    // 0x180dcf58f: mov r9, r11
    r9 = v2909;

    // 0x180dcf599: xor r9, r8
    r9 = v3065;

    // 0x180dcf5a0: mov rcx, r9
    rcx = v3087;

    // 0x180dcf5a7: mov r10, r9
    r10 = v3087;

    // 0x180dcf5c8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180dcf5ee: mov r9, r8
    r9 = v3161;

    // 0x180dcf5f8: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180dcf604: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180dcf60d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180dcf619: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180dcf625: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180dcf634: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180dcf640: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180dcf65e: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180dcf68b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180dcf69b: mov rcx, rdx
    rcx = v2796;

    // 0x180dcf69e: sub rcx, r15
    rcx = v3351;

    // 0x180dcf6a5: imul rcx, rbx
    rcx = v3353;

    // 0x180dcf6cd: mov r14, rdi
    r14 = v3407;

    // 0x180dcf6e4: sub rsi, r15
    rsi = v3431;

    // 0x180dcf6f7: add rcx, r15
    rcx = v3372;

    // 0x180dcf6fa: imul rdi, r14
    rdi = v3457;

    // 0x180dcf722: imul rcx, rbx
    rcx = v3506;

    // 0x180dcf726: mov rdx, rcx
    rdx = v3514;

    // 0x180dcf733: mov rdi, r11
    rdi = v2909;

    // 0x180dcf736: xor rdi, rbx
    rdi = v3520;

    // 0x180dcf73d: mov rcx, rdi
    rcx = v3531;

    // 0x180dcf744: mov r8, rdi
    r8 = v3531;

    // 0x180dcf778: mov rax, r14
    rax = v3477;

    // 0x180dcf78d: mov r9, r14
    r9 = v3477;

    // 0x180dcf79d: mov r8, r15
    r8 = v3349;

    // 0x180dcf7a0: mov r14, r15
    r14 = v3349;

    // 0x180dcf7d5: or rcx, r9
    rcx = v3768;

    // 0x180dcf82a: or rdx, rcx
    rdx = v3897;

    // 0x180dcf837: mov rdi, rdx
    rdi = v3904;

    // 0x180dcf83a: xor rdi, rsi
    rdi = v3911;

    // 0x180dcf841: mov rcx, rdi
    rcx = v3922;

    // 0x180dcf848: mov r8, rdi
    r8 = v3922;

    // 0x180dcf859: mov r9, r8
    r9 = v3958;

    // 0x180dcf866: mov r8, rdx
    r8 = v3904;

    // 0x180dcf869: xor r8, rdi
    r8 = v3964;

    // 0x180dcf870: mov rcx, r8
    rcx = v3975;

    // 0x180dcf877: mov rsi, r8
    rsi = v3975;

    // 0x180dcf888: mov r8, r9
    r8 = v3962;

    // 0x180dcf895: sub r8, r10
    r8 = v4017;

    // 0x180dcf8a2: mov r11, rdx
    r11 = v3904;

    // 0x180dcf8a5: xor r11, r9
    r11 = v4043;

    // 0x180dcf8ac: mov rcx, r11
    rcx = v4054;

    // 0x180dcf8b3: mov rbx, r11
    rbx = v4054;

    // 0x180dcf8f1: mov r9, rdx
    r9 = v3904;

    // 0x180dcf8f4: xor r9, r8
    r9 = v4127;

    // 0x180dcf8fb: mov rcx, r9
    rcx = v4138;

    // 0x180dcf902: mov r11, r9
    r11 = v4138;

    // 0x180dcf936: xor rdx, r8
    rdx = v4211;

    // 0x180dcf93d: mov rcx, rdx
    rcx = v4220;

    // 0x180dcf944: mov r9, rdx
    r9 = v4220;

    // 0x180dcf97b: imul r14, r15
    r14 = v4085;

    // 0x180dcf97f: add r14, r10
    r14 = v4306;

    // 0x180dcf98c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3206;

    // 0x180dcf990: mov rsi, r9
    rsi = v4320;

    // 0x180dcf993: xor rsi, rdx
    rsi = t2;

    // 0x180dcf996: imul rsi, rdx
    rsi = t3;

    // 0x180dcf99a: mov rcx, rsi
    rcx = v4331;

    // 0x180dcf99d: shr rcx, 0x3c
    rcx = t4;

    // 0x180dcf9a1: mov rax, rsi
    rax = v4331;

    // 0x180dcf9a4: shr rax, 0x20
    rax = t5;

    // 0x180dcf9a8: shr rax, cl
    rax = t6;

    // 0x180dcf9b5: mov r11, r9
    r11 = v4320;

    // 0x180dcf9b8: xor r11, r8
    r11 = t7;

    // 0x180dcf9bb: imul r11, r8
    r11 = t8;

    // 0x180dcf9bf: mov rcx, r11
    rcx = v4371;

    // 0x180dcf9c2: shr rcx, 0x3c
    rcx = t9;

    // 0x180dcf9c6: mov rbx, r11
    rbx = v4371;

    // 0x180dcf9c9: shr rbx, 0x20
    rbx = t10;

    // 0x180dcf9cd: shr rbx, cl
    rbx = t11;

    // 0x180dcf9d0: xor rax, rsi
    rax = t12;

    // 0x180dcf9d3: imul rax, rdx
    rax = t13;

    // 0x180dcf9d7: xor rbx, r11
    rbx = t14;

    // 0x180dcf9da: imul rbx, r8
    rbx = t15;

    // 0x180dcf9ee: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2854;

    // 0x180dcfa0d: xor rbx, rax
    rbx = t16;

    // 0x180dcfa2b: mov rsi, r9
    rsi = v4320;

    // 0x180dcfa2e: xor rsi, rdx
    rsi = t17;

    // 0x180dcfa31: imul rsi, rdx
    rsi = t18;

    // 0x180dcfa35: mov rcx, rsi
    rcx = v4525;

    // 0x180dcfa38: shr rcx, 0x3c
    rcx = t19;

    // 0x180dcfa3c: mov r8, rsi
    r8 = v4525;

    // 0x180dcfa3f: shr r8, 0x20
    r8 = t20;

    // 0x180dcfa43: shr r8, cl
    r8 = t21;

    // 0x180dcfa46: xor r8, rsi
    r8 = t22;

    // 0x180dcfa49: imul r8, rdx
    r8 = t23;

    // 0x180dcfa4d: xor r8, rax
    r8 = t24;

    // 0x180dcfa6b: mov rsi, r9
    rsi = v4320;

    // 0x180dcfa6e: xor rsi, rdx
    rsi = t25;

    // 0x180dcfa71: imul rsi, rdx
    rsi = t26;

    // 0x180dcfa75: mov rcx, rsi
    rcx = v4597;

    // 0x180dcfa78: shr rcx, 0x3c
    rcx = t27;

    // 0x180dcfa7c: mov r8, rsi
    r8 = v4597;

    // 0x180dcfa7f: shr r8, 0x20
    r8 = t28;

    // 0x180dcfa83: shr r8, cl
    r8 = t29;

    // 0x180dcfa86: xor r8, rsi
    r8 = t30;

    // 0x180dcfa89: imul r8, rdx
    r8 = t31;

    // 0x180dcfa8d: xor r8, rax
    r8 = t32;

    // 0x180dcfa9d: sete bl
    rbx = t33;

    // 0x180dcfaad: mov r8, r9
    r8 = v4320;

    // 0x180dcfab0: xor r8, rdx
    r8 = t34;

    // 0x180dcfab3: imul r8, rdx
    r8 = t35;

    // 0x180dcfab7: mov rcx, r8
    rcx = v4671;

    // 0x180dcfaba: shr rcx, 0x3c
    rcx = t36;

    // 0x180dcfabe: mov rsi, r8
    rsi = v4671;

    // 0x180dcfac1: shr rsi, 0x20
    rsi = t37;

    // 0x180dcfac5: shr rsi, cl
    rsi = t38;

    // 0x180dcfac8: xor rsi, r8
    rsi = t39;

    // 0x180dcfacb: imul rsi, rdx
    rsi = t40;

    // 0x180dcfacf: xor rsi, rax
    rsi = t41;

    // 0x180dcfad2: sub rsi, r14
    rsi = t42;

    // 0x180dcfad5: sub rsi, r13
    rsi = v4718;

    // 0x180dcfae9: add r12, rsi
    r12 = t43;

    // 0x180dcfaf6: mov r11, qword ptr [rbp - 0x30]
    r11 = v3477;

    // 0x180dcfafa: mov rax, r11
    rax = v4757;

    // 0x180dcfafd: xor rax, rsi
    rax = v4755;

    // 0x180dcfb04: mov rcx, rax
    rcx = v4768;

    // 0x180dcfb0b: mov rdx, rax
    rdx = v4768;

    // 0x180dcfb22: mov r10, r11
    r10 = v4757;

    // 0x180dcfb25: xor r10, r8
    r10 = v4804;

    // 0x180dcfb2c: mov rcx, r10
    rcx = v4815;

    // 0x180dcfb33: mov rax, r10
    rax = v4815;

    // 0x180dcfb48: mov cl, byte ptr [rbp - 2]
    rcx = t44;

    // 0x180dcfb4b: and cl, byte ptr [rbp - 3]
    rcx = t45;

    // 0x180dcfb4e: and cl, bl
    rcx = t46;

    // 0x180dcfb50: movzx ecx, cl
    rcx = t47;

    // 0x180dcfb53: and ecx, edi
    rcx = t48;

    // 0x180dcfb59: imul r12, rcx
    r12 = t49;

    // 0x180dcfb5d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2819;

    // 0x180dcfb61: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3407;

    // 0x180dcfb68: mov r9, r13
    r9 = v4489;

    // 0x180dcfb72: lea r8, [r12 + r13]
    r8 = v4898;

    // 0x180dcfb7d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4470;

    // 0x180dcfb81: sub rsi, r8
    rsi = t50;

    // 0x180dcfb8b: imul rsi, rcx
    rsi = v4941;

    // 0x180dcfbbe: mov rsi, r11
    rsi = v4757;

    // 0x180dcfbc1: xor rsi, rdx
    rsi = v5022;

    // 0x180dcfbc8: mov rcx, rsi
    rcx = v5033;

    // 0x180dcfbcf: mov r8, rsi
    r8 = v5033;

    // 0x180dcfc02: mov rsi, r11
    rsi = v4757;

    // 0x180dcfc05: xor rsi, rdx
    rsi = v5095;

    // 0x180dcfc0c: mov rcx, rsi
    rcx = v5106;

    // 0x180dcfc13: mov r13, rsi
    r13 = v5106;

    // 0x180dcfc53: xor r11, rdx
    r11 = v5203;

    // 0x180dcfc5a: mov rcx, r11
    rcx = v5212;

    // 0x180dcfc61: mov r13, r11
    r13 = v5212;

    // 0x180dcfc78: sub r13, r9
    r13 = v5259;

    // 0x180dcfc7b: sub r13, r12
    r13 = t51;

    // 0x180dcfc7e: mov r11, qword ptr [rbp - 0x10]
    r11 = v4962;

    // 0x180dcfc82: sub r13, r11
    r13 = t52;

    // 0x180dcfc8f: add r8, r13
    r8 = t53;

    // 0x180dcfc9c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3258;

    // 0x180dcfca0: mov r13, rsi
    r13 = v5305;

    // 0x180dcfca3: xor r13, r9
    r13 = t54;

    // 0x180dcfca6: imul r13, r9
    r13 = t55;

    // 0x180dcfcaa: mov rcx, r13
    rcx = v5316;

    // 0x180dcfcad: shr rcx, 0x3c
    rcx = t56;

    // 0x180dcfcb1: mov rdx, r13
    rdx = v5316;

    // 0x180dcfcb4: shr rdx, 0x20
    rdx = t57;

    // 0x180dcfcb8: shr rdx, cl
    rdx = t58;

    // 0x180dcfcbb: xor rdx, r13
    rdx = t59;

    // 0x180dcfcc8: mov rax, rsi
    rax = v5305;

    // 0x180dcfccb: xor rax, rdi
    rax = t60;

    // 0x180dcfcce: imul rax, rdi
    rax = t61;

    // 0x180dcfcd2: mov rcx, rax
    rcx = v5363;

    // 0x180dcfcd5: shr rcx, 0x3c
    rcx = t62;

    // 0x180dcfcd9: mov r13, rax
    r13 = v5363;

    // 0x180dcfcdc: shr r13, 0x20
    r13 = t63;

    // 0x180dcfce0: shr r13, cl
    r13 = t64;

    // 0x180dcfce3: imul rdx, r9
    rdx = t65;

    // 0x180dcfce7: xor r13, rax
    r13 = t66;

    // 0x180dcfcea: imul r13, rdi
    r13 = t67;

    // 0x180dcfcee: xor r13, rdx
    r13 = t68;

    // 0x180dcfcfb: mov rdi, rsi
    rdi = v5305;

    // 0x180dcfcfe: xor rsi, rax
    rsi = t69;

    // 0x180dcfd01: imul rsi, rax
    rsi = t70;

    // 0x180dcfd05: mov rcx, rsi
    rcx = v5425;

    // 0x180dcfd08: shr rcx, 0x3c
    rcx = t71;

    // 0x180dcfd0c: mov r9, rsi
    r9 = v5425;

    // 0x180dcfd0f: shr r9, 0x20
    r9 = t72;

    // 0x180dcfd13: shr r9, cl
    r9 = t73;

    // 0x180dcfd20: xor rcx, r13
    rcx = t74;

    // 0x180dcfd23: xor r9, rsi
    r9 = t75;

    // 0x180dcfd26: imul r9, rax
    r9 = t76;

    // 0x180dcfd2a: xor r9, rdx
    r9 = t77;

    // 0x180dcfd37: xor rax, r9
    rax = t78;

    // 0x180dcfd3a: or rax, rcx
    rax = t79;

    // 0x180dcfd47: mov r9, rdi
    r9 = v5416;

    // 0x180dcfd4a: xor r9, rsi
    r9 = t80;

    // 0x180dcfd4d: imul r9, rsi
    r9 = t81;

    // 0x180dcfd51: mov rcx, r9
    rcx = v5508;

    // 0x180dcfd54: shr rcx, 0x3c
    rcx = t82;

    // 0x180dcfd58: mov r13, r9
    r13 = v5508;

    // 0x180dcfd5b: shr r13, 0x20
    r13 = t83;

    // 0x180dcfd5f: shr r13, cl
    r13 = t84;

    // 0x180dcfd62: xor r13, r9
    r13 = t85;

    // 0x180dcfd65: imul r13, rsi
    r13 = t86;

    // 0x180dcfd69: xor r13, rdx
    r13 = t87;

    // 0x180dcfd76: xor rcx, r13
    rcx = t88;

    // 0x180dcfd83: imul r8, rsi
    r8 = v5295;

    // 0x180dcfd8a: or rcx, rax
    rcx = t89;

    // 0x180dcfd8d: sete r13b
    r13 = t90;

    // 0x180dcfd9b: mov rsi, rdi
    rsi = v5416;

    // 0x180dcfd9e: xor rsi, rax
    rsi = t91;

    // 0x180dcfda1: imul rsi, rax
    rsi = t92;

    // 0x180dcfda5: mov rcx, rsi
    rcx = v5615;

    // 0x180dcfda8: shr rcx, 0x3c
    rcx = t93;

    // 0x180dcfdac: mov r9, rsi
    r9 = v5615;

    // 0x180dcfdaf: shr r9, 0x20
    r9 = t94;

    // 0x180dcfdb3: shr r9, cl
    r9 = t95;

    // 0x180dcfdc0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3560;

    // 0x180dcfdc7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3477;

    // 0x180dcfdcf: xor r9, rsi
    r9 = t96;

    // 0x180dcfdd2: imul r9, rax
    r9 = t97;

    // 0x180dcfdd6: xor r9, rdx
    r9 = t98;

    // 0x180dcfdd9: sub r9, r14
    r9 = t99;

    // 0x180dcfddc: sub r9, qword ptr [rbp - 0x98]
    r9 = v5679;

    // 0x180dcfde3: sub r9, r12
    r9 = t100;

    // 0x180dcfde6: sub r9, r11
    r9 = t101;

    // 0x180dcfde9: sub r9, r8
    r9 = t102;

    // 0x180dcfdf6: add rax, r9
    rax = t103;

    // 0x180dcfe00: add r14, qword ptr [rbp - 0xa8]
    r14 = t104;

    // 0x180dcfe07: add r14, r11
    r14 = t105;

    // 0x180dcfe0a: add r14, r8
    r14 = t106;

    // 0x180dcfe17: add rcx, r14
    rcx = t107;

    // 0x180dcfe1a: and r13d, dword ptr [rbp - 0x38]
    r13 = t108;

    // 0x180dcfe1e: imul rax, r13
    rax = t109;

    // 0x180dcfe22: add rcx, rax
    rcx = t110;

    // 0x180dcfe29: or r10, qword ptr [rbp - 0xb0]
    r10 = v4993;

    // 0x180dcfe30: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3245;

    // 0x180dcfe37: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3219;

    // 0x180dcfe3e: sub rdi, rsi
    rdi = t111;

    // 0x180dcfe41: or r10, qword ptr [rbp - 0xa0]
    r10 = v5176;

    // 0x180dcfe48: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x180dcfe52: setne al
    rax = t112;

    // 0x180dcfe55: mov r8b, byte ptr [rbp - 1]
    r8 = t113;

    // 0x180dcfe59: or al, r8b
    rax = t112;

    // 0x180dcfe5f: mov rcx, rax
    rcx = v5852;

    // 0x180dcfe62: or rcx, r13
    rcx = v5772;

    // 0x180dcfe65: imul rdi, rcx
    rdi = t114;

    // 0x180dcfe69: add rdi, rsi
    rdi = t115;

    // 0x180dcfe70: mov r14, qword ptr [rbp - 0x80]
    r14 = v3336;

    // 0x180dcfe74: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3232;

    // 0x180dcfe78: sub rdx, r14
    rdx = t116;

    // 0x180dcfe7b: imul rdx, rcx
    rdx = t117;

    // 0x180dcfe7f: add rdx, r14
    rdx = t118;

    // 0x180dcfe93: mov r10, qword ptr [rbp - 0x60]
    r10 = v2819;

    // 0x180dcfea7: xor rdx, r14
    rdx = t119;

    // 0x180dcfeb4: imul rdi, rdx
    rdi = t120;

    // 0x180dcfec2: imul r9, rdx
    r9 = t121;

    // 0x180dcfec6: add r9, rsi
    r9 = t122;

    // 0x180dcfec9: mov r11, qword ptr [rbp - 0x20]
    r11 = v4949;

    // 0x180dcfecd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4450;

    // 0x180dcfed1: or r11, rsi
    r11 = v5969;

    // 0x180dcfed8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3161;

    // 0x180dcfedf: or rcx, qword ptr [rbp - 0x70]
    rcx = v4880;

    // 0x180dcfee3: or r11, r13
    r11 = t123;

    // 0x180dcfee6: or r11, rcx
    r11 = t124;

    // 0x180dcfee9: or r11, qword ptr [rbp - 0x50]
    r11 = t125;

    // 0x180dcfeed: or r11, r15
    r11 = t126;

    // 0x180dcfef0: imul r9, r11
    r9 = t127;

    // 0x180dcfef4: add r9, rdi
    r9 = t128;

    // 0x180dcff18: xor rdi, r14
    rdi = t129;

    // 0x180dcff25: imul rdx, rdi
    rdx = t130;

    // 0x180dcff33: imul r9, rdi
    r9 = t131;

    // 0x180dcff37: add r9, qword ptr [rbp - 0x78]
    r9 = t132;

    // 0x180dcff3b: imul r9, r11
    r9 = t133;

    // 0x180dcff3f: add r9, rdx
    r9 = t134;

    // 0x180dcff63: xor rdi, r14
    rdi = t135;

    // 0x180dcff70: imul rdx, rdi
    rdx = t136;

    // 0x180dcff7e: imul r9, rdi
    r9 = t137;

    // 0x180dcff82: add r9, qword ptr [rbp - 0xe8]
    r9 = t138;

    // 0x180dcff89: imul r9, r11
    r9 = t139;

    // 0x180dcff8d: add r9, rdx
    r9 = t140;

    // 0x180dcff97: mov edx, r8d
    rdx = t141;

    // 0x180dcff9a: mov r14b, byte ptr [rbp - 6]
    r14 = t142;

    // 0x180dcff9e: or dl, r14b
    rdx = t143;

    // 0x180dcffa9: or ecx, esi
    rcx = t144;

    // 0x180dcffab: or ecx, r15d
    rcx = t145;

    // 0x180dcffb0: mov rax, qword ptr [rbp - 0xf0]
    rax = v3284;

    // 0x180dcffb7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3477;

    // 0x180dcffbb: sub rax, rdx
    rax = v6237;

    // 0x180dcffbe: or ecx, r13d
    rcx = t108;

    // 0x180dcffc1: imul rcx, rax
    rcx = t146;

    // 0x180dcffc5: add rcx, rdx
    rcx = v6256;

    // 0x180dcffcf: mov rax, qword ptr [rbp - 0xf8]
    rax = v3297;

    // 0x180dcffd6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3349;

    // 0x180dcffdd: sub rax, rcx
    rax = v6279;

    // 0x180dcffe0: imul rax, r11
    rax = t147;

    // 0x180dcffe4: add rax, rcx
    rax = v6291;

    // 0x180dcfff4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3323;

    // 0x180dd0008: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3310;

    // 0x180dd0029: mov al, byte ptr [rbp - 2]
    rax = t148;

    // 0x180dd002c: and al, byte ptr [rbp - 5]
    rax = t149;

    // 0x180dd002f: and al, byte ptr [rbp - 3]
    rax = t150;

    // 0x180dd0032: movzx ecx, al
    rcx = t151;

    // 0x180dd0035: mov rax, qword ptr [rbp - 0x58]
    rax = v2854;

    // 0x180dd0039: and ecx, eax
    rcx = t152;

    // 0x180dd003b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3407;

    // 0x180dd006c: or eax, r13d
    rax = t153;

    // 0x180dd006f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3161;

    // 0x180dd0076: or ecx, r9d
    rcx = t152;

    // 0x180dd0079: or ecx, eax
    rcx = t154;

    // 0x180dd007b: or ecx, r10d
    rcx = t155;

    // 0x180dd007e: or ecx, edx
    rcx = t156;

    // 0x180dd0080: mov rax, rcx
    rax = v6492;

    // 0x180dd0083: mul r8
    rax = t157;
    rdx = t158;

    // 0x180dd0086: imul rsi, rcx
    rsi = t159;

    // 0x180dd008a: add rdx, rsi
    rdx = t160;

    // 0x180dd008d: add rax, rdi
    rax = t161;

    // 0x180dd0090: adc rdx, r12
    rdx = t162;

    // 0x180dd009d: add rcx, rax
    rcx = t163;

    // 0x180dd00aa: adc rax, rdx
    rax = t164;

    // 0x180dd00bb: or r14b, byte ptr [rbp - 8]
    r14 = t142;

    // 0x180dd00c3: mov r8, qword ptr [rbp - 0x70]
    r8 = v4880;

    // 0x180dd00c7: or eax, r8d
    rax = t165;

    // 0x180dd00ce: and ecx, eax
    rcx = t166;

    // 0x180dd00d0: and ecx, 1
    rcx = t167;

    // 0x180dd00d3: or rcx, r13
    rcx = t168;

    // 0x180dd00d6: mov r10, qword ptr [rbp - 0x50]
    r10 = v5566;

    // 0x180dd00da: or rcx, r10
    rcx = t169;

    // 0x180dd00e7: imul rax, rcx
    rax = t170;

    // 0x180dd00f5: add rcx, rax
    rcx = t171;

    // 0x180dd0111: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3271;

    // 0x180dd0134: add rdx, qword ptr [rbp - 0x80]
    rdx = t172;

    // 0x180dd0138: add rdx, rcx
    rdx = t173;

    // 0x180dd013b: imul rdx, r11
    rdx = t174;

    // 0x180dd014c: add rcx, rdx
    rcx = t175;

    // 0x180dd0167: imul rax, r15
    rax = v6727;

    // 0x180dd0178: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6741;

    // 0x180dd01b3: lea rdx, [rcx + rax]
    rdx = v6796;

    // 0x180dd01b7: or r15, qword ptr [rbp - 0x68]
    r15 = v4299;

    // 0x180dd01bb: imul r15, rdx
    r15 = v6798;

    // 0x180dd01d0: imul rdi, r8
    rdi = t176;

    // 0x180dd01d4: sub rcx, rdi
    rcx = t177;

    // 0x180dd01d7: add rax, rcx
    rax = t178;

    // 0x180dd01da: imul rax, qword ptr [rbp - 0x20]
    rax = v6835;

    // 0x180dd01df: sub rcx, rax
    rcx = t179;

    // 0x180dd01e2: add rdx, rcx
    rdx = t180;

    // 0x180dd01e5: imul rdx, r10
    rdx = v6855;

    // 0x180dd01e9: sub rcx, rdx
    rcx = t181;

    // 0x180dd01f6: add r9, rcx
    r9 = t182;

    // 0x180dd01f9: imul r9, r13
    r9 = t183;

    // 0x180dd0204: add r15, rdi
    r15 = t184;

    // 0x180dd0207: add r15, rax
    r15 = t185;

    // 0x180dd020a: add r15, rdx
    r15 = t186;

    // 0x180dd020d: add r15, r9
    r15 = t187;

    // 0x180dd021a: add rax, r15
    rax = t188;

    // 0x180dd021d: add rax, qword ptr [rbp - 0x10]
    rax = t189;

    // 0x180dd0221: mov r12, rbx
    r12 = v5828;

    // 0x180dd022b: pop rbp
    rbp = v2057;

    // 0x1803d7dfa: mov rsp, r12
    rsp = v6947;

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
    rcx = v5867;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5902;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6032;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6101;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6170;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6260;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6295;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t190;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6645;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6706;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d7e0a: call 0x18005d07c
    rsp = 0x7fff001feff8;

    // 0x18005d07c: mov rax, rdx
    rax = v6991;

    // 0x18005d07f: mov rdx, qword ptr [rdx]
    rdx = 0x0;

    // 0x18005d0a8: mov rcx, r8
    rcx = v7058;
    rcx = v7071;
    rcx = v7084;
    rcx = v7097;
    rcx = v7110;
    rcx = v7123;
    rcx = v7136;
    rcx = v7149;
    rcx = v7162;
    rcx = v7175;
    rcx = v7188;
    rcx = v7201;
    rcx = v7214;
    rcx = v7227;
    rcx = v7240;
    rcx = v7253;
    rcx = v7266;
    rcx = v7279;
    rcx = v7292;
    rcx = v7305;
    rcx = v7318;
    rcx = v7331;
    rcx = v7344;
    rcx = v7357;
    rcx = v7370;
    rcx = v7383;
    rcx = v7396;
    rcx = v7409;
    rcx = v7422;
    rcx = v7435;
    rcx = v7448;
    rcx = v7461;
    rcx = v7474;
    rcx = v7487;
    rcx = v7500;
    rcx = v7513;
    rcx = v7526;
    rcx = v7539;
    rcx = v7552;
    rcx = v7565;
    rcx = v7578;
    rcx = v7591;
    rcx = v7604;
    rcx = v7617;
    rcx = v7630;
    rcx = v7643;
    rcx = v7656;
    rcx = v7669;
    rcx = v7682;
    rcx = v7695;
    rcx = v7708;
    rcx = v7721;
    rcx = v7734;
    rcx = v7747;
    rcx = v7760;
    rcx = v7773;
    rcx = v7786;
    rcx = v7799;
    rcx = v7812;
    rcx = v7825;
    rcx = v7838;
    rcx = v7851;
    rcx = v7864;
    rcx = v7877;
    rcx = v7890;
    rcx = v7903;
    rcx = v7916;
    rcx = v7929;
    rcx = v7942;
    rcx = v7955;
    rcx = v7968;
    rcx = v7981;
    rcx = v7994;
    rcx = v8007;
    rcx = v8020;
    rcx = v8033;
    rcx = v8046;
    rcx = v8059;
    rcx = v8072;
    rcx = v8085;
    rcx = v8098;
    rcx = v8111;
    rcx = v8124;
    rcx = v8137;
    rcx = v8150;
    rcx = v8163;
    rcx = v8176;
    rcx = v8189;
    rcx = v8202;
    rcx = v8215;
    rcx = v8228;
    rcx = v8241;
    rcx = v8254;
    rcx = v8267;
    rcx = v8280;
    rcx = v8293;
    rcx = v8306;
    rcx = v8319;
    rcx = v8332;
    rcx = v8345;
    rcx = v8358;
    rcx = v8371;
    rcx = v8384;
    rcx = v8397;
    rcx = v8410;
    rcx = v8423;
    rcx = v8436;
    rcx = v8449;
    rcx = v8462;
    rcx = v8475;
    rcx = v8488;
    rcx = v8501;
    rcx = v8514;
    rcx = v8527;
    rcx = v8540;
    rcx = v8553;
    rcx = v8566;
    rcx = v8579;
    rcx = v8592;
    rcx = v8605;
    rcx = v8618;
    rcx = v8631;
    rcx = v8644;
    rcx = v8657;
    rcx = v8670;
    rcx = v8683;
    rcx = v8696;
    rcx = v8709;
    rcx = v8722;
    rcx = v8735;
    rcx = v8748;
    rcx = v8761;
    rcx = v8774;
    rcx = v8787;
    rcx = v8800;
    rcx = v8813;
    rcx = v8826;
    rcx = v8839;
    rcx = v8852;
    rcx = v8865;
    rcx = v8878;
    rcx = v8891;
    rcx = v8904;
    rcx = v8917;
    rcx = v8930;
    rcx = v8943;
    rcx = v8956;
    rcx = v8969;
    rcx = v8982;
    rcx = v8995;
    rcx = v9008;
    rcx = v9021;
    rcx = v9034;
    rcx = v9047;
    rcx = v9060;
    rcx = v9073;
    rcx = v9086;
    rcx = v9099;
    rcx = v9112;
    rcx = v9125;
    rcx = v9138;
    rcx = v9151;
    rcx = v9164;
    rcx = v9177;
    rcx = v9190;
    rcx = v9203;
    rcx = v9216;
    rcx = v9229;
    rcx = v9242;
    rcx = v9255;
    rcx = v9268;
    rcx = v9281;
    rcx = v9294;
    rcx = v9307;
    rcx = v9320;
    rcx = v9333;
    rcx = v9346;
    rcx = v9359;
    rcx = v9372;
    rcx = v9385;
    rcx = v9398;
    rcx = v9411;
    rcx = v9424;
    rcx = v9437;
    rcx = v9450;
    rcx = v9463;
    rcx = v9476;
    rcx = v9489;
    rcx = v9502;
    rcx = v9515;
    rcx = v9528;
    rcx = v9541;
    rcx = v9554;
    rcx = v9567;
    rcx = v9580;
    rcx = v9593;
    rcx = v9606;
    rcx = v9619;
    rcx = v9632;
    rcx = v9645;
    rcx = v9658;
    rcx = v9671;
    rcx = v9684;
    rcx = v9697;
    rcx = v9710;
    rcx = v9723;
    rcx = v9736;
    rcx = v9749;
    rcx = v9762;
    rcx = v9775;
    rcx = v9788;
    rcx = v9801;
    rcx = v9814;
    rcx = v9827;
    rcx = v9840;
    rcx = v9853;
    rcx = v9866;
    rcx = v9879;
    rcx = v9892;
    rcx = v9905;
    rcx = v9918;
    rcx = v9931;
    rcx = v9944;
    rcx = v9957;
    rcx = v9970;
    rcx = v9983;
    rcx = v9996;
    rcx = v10009;
    rcx = v10022;
    rcx = v10035;
    rcx = v10048;
    rcx = v10061;
    rcx = v10074;
    rcx = v10087;
    rcx = v10100;
    rcx = v10113;
    rcx = v10126;
    rcx = v10139;
    rcx = v10152;
    rcx = v10165;
    rcx = v10178;
    rcx = v10191;
    rcx = v10204;
    rcx = v10217;
    rcx = v10230;
    rcx = v10243;
    rcx = v10256;
    rcx = v10269;
    rcx = v10282;
    rcx = v10295;
    rcx = v10308;
    rcx = v10321;
    rcx = v10334;
    rcx = v10347;
    rcx = v10360;
    rcx = v10373;
    rcx = v10386;
    rcx = v10399;
    rcx = v10412;
    rcx = v10425;
    rcx = v10438;
    rcx = v10451;
    rcx = v10464;
    rcx = v10477;
    rcx = v10490;
    rcx = v10503;
    rcx = v10516;
    rcx = v10529;
    rcx = v10542;
    rcx = v10555;
    rcx = v10568;
    rcx = v10581;
    rcx = v10594;
    rcx = v10607;
    rcx = v10620;
    rcx = v10633;
    rcx = v10646;
    rcx = v10659;
    rcx = v10672;
    rcx = v10685;
    rcx = v10698;
    rcx = v10711;
    rcx = v10724;
    rcx = v10737;
    rcx = v10750;
    rcx = v10763;
    rcx = v10776;
    rcx = v10789;
    rcx = v10802;
    rcx = v10815;
    rcx = v10828;
    rcx = v10841;
    rcx = v10854;
    rcx = v10867;
    rcx = v10880;
    rcx = v10893;
    rcx = v10906;
    rcx = v10919;
    rcx = v10932;
    rcx = v10945;
    rcx = v10958;
    rcx = v10971;
    rcx = v10984;
    rcx = v10997;
    rcx = v11010;
    rcx = v11023;
    rcx = v11036;
    rcx = v11049;
    rcx = v11062;
    rcx = v11075;
    rcx = v11088;
    rcx = v11101;
    rcx = v11114;
    rcx = v11127;
    rcx = v11140;
    rcx = v11153;
    rcx = v11166;
    rcx = v11179;
    rcx = v11192;
    rcx = v11205;
    rcx = v11218;
    rcx = v11231;
    rcx = v11244;
    rcx = v11257;
    rcx = v11270;
    rcx = v11283;
    rcx = v11296;
    rcx = v11309;
    rcx = v11322;
    rcx = v11335;
    rcx = v11348;
    rcx = v11361;
    rcx = v11374;
    rcx = v11387;
    rcx = v11400;
    rcx = v11413;
    rcx = v11426;
    rcx = v11439;
    rcx = v11452;
    rcx = v11465;
    rcx = v11478;
    rcx = v11491;
    rcx = v11504;
    rcx = v11517;
    rcx = v11530;
    rcx = v11543;
    rcx = v11556;
    rcx = v11569;
    rcx = v11582;
    rcx = v11595;
    rcx = v11608;
    rcx = v11621;
    rcx = v11634;
    rcx = v11647;
    rcx = v11660;
    rcx = v11673;
    rcx = v11686;
    rcx = v11699;
    rcx = v11712;
    rcx = v11725;
    rcx = v11738;
    rcx = v11751;
    rcx = v11764;
    rcx = v11777;
    rcx = v11790;
    rcx = v11803;
    rcx = v11816;
    rcx = v11829;
    rcx = v11842;
    rcx = v11855;
    rcx = v11868;
    rcx = v11881;
    rcx = v11894;
    rcx = v11907;
    rcx = v11920;
    rcx = v11933;
    rcx = v11946;
    rcx = v11959;
    rcx = v11972;
    rcx = v11985;
    rcx = v11998;
    rcx = v12011;
    rcx = v12024;
    rcx = v12037;
    rcx = v12050;
    rcx = v12063;
    rcx = v12076;
    rcx = v12089;
    rcx = v12102;
    rcx = v12115;
    rcx = v12128;
    rcx = v12141;
    rcx = v12154;
    rcx = v12167;
    rcx = v12180;
    rcx = v12193;
    rcx = v12206;
    rcx = v12219;
    rcx = v12232;
    rcx = v12245;
    rcx = v12258;
    rcx = v12271;
    rcx = v12284;
    rcx = v12297;
    rcx = v12310;
    rcx = v12323;
    rcx = v12336;
    rcx = v12349;
    rcx = v12362;
    rcx = v12375;
    rcx = v12388;
    rcx = v12401;
    rcx = v12414;
    rcx = v12427;
    rcx = v12440;
    rcx = v12453;
    rcx = v12466;
    rcx = v12479;
    rcx = v12492;
    rcx = v12505;
    rcx = v12518;
    rcx = v12531;
    rcx = v12544;
    rcx = v12557;
    rcx = v12570;
    rcx = v12583;
    rcx = v12596;
    rcx = v12609;
    rcx = v12622;
    rcx = v12635;
    rcx = v12648;
    rcx = v12661;
    rcx = v12674;
    rcx = v12687;
    rcx = v12700;
    rcx = v12713;
    rcx = v12726;
    rcx = v12739;
    rcx = v12752;
    rcx = v12765;
    rcx = v12778;
    rcx = v12791;
    rcx = v12804;
    rcx = v12817;
    rcx = v12830;
    rcx = v12843;
    rcx = v12856;
    rcx = v12869;
    rcx = v12882;
    rcx = v12895;
    rcx = v12908;
    rcx = v12921;
    rcx = v12934;
    rcx = v12947;
    rcx = v12960;
    rcx = v12973;
    rcx = v12986;
    rcx = v12999;
    rcx = v13012;
    rcx = v13025;
    rcx = v13038;
    rcx = v13051;
    rcx = v13064;
    rcx = v13077;
    rcx = v13090;
    rcx = v13103;
    rcx = v13116;
    rcx = v13129;
    rcx = v13142;
    rcx = v13155;
    rcx = v13168;
    rcx = v13181;
    rcx = v13194;
    rcx = v13207;
    rcx = v13220;
    rcx = v13233;
    rcx = v13246;
    rcx = v13259;
    rcx = v13272;
    rcx = v13285;
    rcx = v13298;
    rcx = v13311;
    rcx = v13324;
    rcx = v13337;
    rcx = v13350;
    rcx = v13363;
    rcx = v13376;
    rcx = v13389;
    rcx = v13402;
    rcx = v13415;
    rcx = v13428;
    rcx = v13441;
    rcx = v13454;
    rcx = v13467;
    rcx = v13480;
    rcx = v13493;
    rcx = v13506;
    rcx = v13519;
    rcx = v13532;
    rcx = v13545;
    rcx = v13558;
    rcx = v13571;
    rcx = v13584;
    rcx = v13597;
    rcx = v13610;
    rcx = v13623;
    rcx = v13636;
    rcx = v13649;
    rcx = v13662;
    rcx = v13675;
    rcx = v13688;
    rcx = v13701;
    rcx = v13714;
    rcx = v13727;
    rcx = v13740;
    rcx = v13753;
    rcx = v13766;
    rcx = v13779;
    rcx = v13792;
    rcx = v13805;
    rcx = v13818;
    rcx = v13831;
    rcx = v13844;
    rcx = v13857;
    rcx = v13870;
    rcx = v13883;
    rcx = v13896;
    rcx = v13909;
    rcx = v13922;
    rcx = v13935;
    rcx = v13948;
    rcx = v13961;
    rcx = v13974;
    rcx = v13987;
    rcx = v14000;
    rcx = v14013;
    rcx = v14026;
    rcx = v14039;
    rcx = v14052;
    rcx = v14065;
    rcx = v14078;
    rcx = v14091;
    rcx = v14104;
    rcx = v14117;
    rcx = v14130;
    rcx = v14143;
    rcx = v14156;
    rcx = v14169;
    rcx = v14182;
    rcx = v14195;
    rcx = v14208;
    rcx = v14221;
    rcx = v14234;
    rcx = v14247;
    rcx = v14260;
    rcx = v14273;
    rcx = v14286;
    rcx = v14299;
    rcx = v14312;
    rcx = v14325;
    rcx = v14338;
    rcx = v14351;
    rcx = v14364;
    rcx = v14377;
    rcx = v14390;
    rcx = v14403;
    rcx = v14416;
    rcx = v14429;
    rcx = v14442;
    rcx = v14455;
    rcx = v14468;
    rcx = v14481;
    rcx = v14494;
    rcx = v14507;
    rcx = v14520;
    rcx = v14533;
    rcx = v14546;
    rcx = v14559;
    rcx = v14572;
    rcx = v14585;
    rcx = v14598;
    rcx = v14611;
    rcx = v14624;
    rcx = v14637;
    rcx = v14650;
    rcx = v14663;
    rcx = v14676;
    rcx = v14689;
    rcx = v14702;
    rcx = v14715;
    rcx = v14728;
    rcx = v14741;
    rcx = v14754;
    rcx = v14767;
    rcx = v14780;
    rcx = v14793;
    rcx = v14806;
    rcx = v14819;
    rcx = v14832;
    rcx = v14845;
    rcx = v14858;
    rcx = v14871;
    rcx = v14884;
    rcx = v14897;
    rcx = v14910;
    rcx = v14923;
    rcx = v14936;
    rcx = v14949;
    rcx = v14962;
    rcx = v14975;
    rcx = v14988;
    rcx = v15001;
    rcx = v15014;
    rcx = v15027;
    rcx = v15040;
    rcx = v15053;
    rcx = v15066;
    rcx = v15079;
    rcx = v15092;
    rcx = v15105;
    rcx = v15118;
    rcx = v15131;
    rcx = v15144;
    rcx = v15157;
    rcx = v15170;
    rcx = v15183;
    rcx = v15196;
    rcx = v15209;
    rcx = v15222;
    rcx = v15235;
    rcx = v15248;
    rcx = v15261;
    rcx = v15274;
    rcx = v15287;
    rcx = v15300;
    rcx = v15313;
    rcx = v15326;
    rcx = v15339;
    rcx = v15352;
    rcx = v15365;
    rcx = v15378;
    rcx = v15391;
    rcx = v15404;
    rcx = v15417;
    rcx = v15430;
    rcx = v15443;
    rcx = v15456;
    rcx = v15469;
    rcx = v15482;
    rcx = v15495;
    rcx = v15508;
    rcx = v15521;
    rcx = v15534;
    rcx = v15547;
    rcx = v15560;
    rcx = v15573;
    rcx = v15586;
    rcx = v15599;
    rcx = v15612;
    rcx = v15625;
    rcx = v15638;
    rcx = v15651;
    rcx = v15664;
    rcx = v15677;
    rcx = v15690;
    rcx = v15703;
    rcx = v15716;
    rcx = v15729;
    rcx = v15742;
    rcx = v15755;
    rcx = v15768;
    rcx = v15781;
    rcx = v15794;
    rcx = v15807;
    rcx = v15820;
    rcx = v15833;
    rcx = v15846;
    rcx = v15859;
    rcx = v15872;
    rcx = v15885;
    rcx = v15898;
    rcx = v15911;
    rcx = v15924;
    rcx = v15937;
    rcx = v15950;
    rcx = v15963;
    rcx = v15976;
    rcx = v15989;
    rcx = v16002;
    rcx = v16015;
    rcx = v16028;
    rcx = v16041;
    rcx = v16054;
    rcx = v16067;
    rcx = v16080;
    rcx = v16093;
    rcx = v16106;
    rcx = v16119;
    rcx = v16132;
    rcx = v16145;
    rcx = v16158;
    rcx = v16171;
    rcx = v16184;
    rcx = v16197;
    rcx = v16210;
    rcx = v16223;
    rcx = v16236;
    rcx = v16249;
    rcx = v16262;
    rcx = v16275;
    rcx = v16288;
    rcx = v16301;
    rcx = v16314;
    rcx = v16327;
    rcx = v16340;
    rcx = v16353;
    rcx = v16366;
    rcx = v16379;
    rcx = v16392;
    rcx = v16405;
    rcx = v16418;
    rcx = v16431;
    rcx = v16444;
    rcx = v16457;
    rcx = v16470;
    rcx = v16483;
    rcx = v16496;
    rcx = v16509;
    rcx = v16522;
    rcx = v16535;
    rcx = v16548;
    rcx = v16561;
    rcx = v16574;
    rcx = v16587;
    rcx = v16600;
    rcx = v16613;
    rcx = v16626;
    rcx = v16639;
    rcx = v16652;
    rcx = v16665;
    rcx = v16678;
    rcx = v16691;
    rcx = v16704;
    rcx = v16717;
    rcx = v16730;
    rcx = v16743;
    rcx = v16756;
    rcx = v16769;
    rcx = v16782;
    rcx = v16795;
    rcx = v16808;
    rcx = v16821;
    rcx = v16834;
    rcx = v16847;
    rcx = v16860;
    rcx = v16873;
    rcx = v16886;
    rcx = v16899;
    rcx = v16912;
    rcx = v16925;
    rcx = v16938;
    rcx = v16951;
    rcx = v16964;
    rcx = v16977;
    rcx = v16990;
    rcx = v17003;
    rcx = v17016;
    rcx = v17029;
    rcx = v17042;
    rcx = v17055;
    rcx = v17068;
    rcx = v17081;

    // 0x18005d0ab: mov r8, qword ptr [r8]
    r8 = 0x0;

    // 0x18005d0a8: mov rcx, r8
    rcx = v17094;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee7f = t198;
    *(uint8_t*)0x7fff001fee7e = t199;
    *(uint8_t*)0x7fff001fee7d = t200;
    *(uint8_t*)0x7fff001fee7c = t201;
    *(uint8_t*)0x7fff001fee7b = t202;
    *(uint8_t*)0x7fff001fee7a = t203;
    *(uint8_t*)0x7fff001fee79 = t204;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001feebf = t212;
    *(uint8_t*)0x7fff001feebe = t213;
    *(uint8_t*)0x7fff001feebd = t214;
    *(uint8_t*)0x7fff001feebc = t215;
    *(uint8_t*)0x7fff001feebb = t216;
    *(uint8_t*)0x7fff001feeba = t217;
    *(uint8_t*)0x7fff001feeb9 = t218;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t219;
    *(uint8_t*)0x7fff001feec6 = t220;
    *(uint8_t*)0x7fff001feec5 = t221;
    *(uint8_t*)0x7fff001feec4 = t222;
    *(uint8_t*)0x7fff001feec3 = t223;
    *(uint8_t*)0x7fff001feec2 = t224;
    *(uint8_t*)0x7fff001feec1 = t225;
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
    *(uint8_t*)0x7fff001feee7 = t226;
    *(uint8_t*)0x7fff001feee6 = t227;
    *(uint8_t*)0x7fff001feee5 = t228;
    *(uint8_t*)0x7fff001feee4 = t229;
    *(uint8_t*)0x7fff001feee3 = t230;
    *(uint8_t*)0x7fff001feee2 = t231;
    *(uint8_t*)0x7fff001feee1 = t232;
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
    *(uint8_t*)0x7fff001feeff = t233;
    *(uint8_t*)0x7fff001feefe = t234;
    *(uint8_t*)0x7fff001feefd = t235;
    *(uint8_t*)0x7fff001feefc = t236;
    *(uint8_t*)0x7fff001feefb = t237;
    *(uint8_t*)0x7fff001feefa = t238;
    *(uint8_t*)0x7fff001feef9 = t239;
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
    *(uint8_t*)0x7fff001fef0f = t240;
    *(uint8_t*)0x7fff001fef0e = t241;
    *(uint8_t*)0x7fff001fef0d = t242;
    *(uint8_t*)0x7fff001fef0c = t243;
    *(uint8_t*)0x7fff001fef0b = t244;
    *(uint8_t*)0x7fff001fef0a = t245;
    *(uint8_t*)0x7fff001fef09 = t246;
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
    *(uint8_t*)0x7fff001fef37 = t247;
    *(uint8_t*)0x7fff001fef36 = t248;
    *(uint8_t*)0x7fff001fef35 = t249;
    *(uint8_t*)0x7fff001fef34 = t250;
    *(uint8_t*)0x7fff001fef33 = t251;
    *(uint8_t*)0x7fff001fef32 = t252;
    *(uint8_t*)0x7fff001fef31 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef7f = t261;
    *(uint8_t*)0x7fff001fef7e = t262;
    *(uint8_t*)0x7fff001fef7d = t263;
    *(uint8_t*)0x7fff001fef7c = t264;
    *(uint8_t*)0x7fff001fef7b = t265;
    *(uint8_t*)0x7fff001fef7a = t266;
    *(uint8_t*)0x7fff001fef79 = t267;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t268;
    *(uint8_t*)0x7fff001fefbe = t269;
    *(uint8_t*)0x7fff001fefbd = t270;
    *(uint8_t*)0x7fff001fefbc = t271;
    *(uint8_t*)0x7fff001fefbb = t272;
    *(uint8_t*)0x7fff001fefba = t273;
    *(uint8_t*)0x7fff001fefb9 = t274;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803bc260: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1edf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1ee02: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dcf470: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dcf498: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180dcf4b1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa7767687fa48dc87;

    // 0x180dcf4c4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa7767687fa48dc88;

    // 0x180dcf592: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2909;

    // 0x180dcf5c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3deeb54e34cfa13;

    // 0x180dcf5cc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0xe4;
    *(uint8_t*)0x7fff001feda5 = 0x5d;
    *(uint8_t*)0x7fff001feda4 = 0x1b;
    *(uint8_t*)0x7fff001feda3 = 0x35;
    *(uint8_t*)0x7fff001feda2 = 0xa3;
    *(uint8_t*)0x7fff001feda1 = 0x43;
    *(uint64_t*)0x7fff001feda0 = v3144;

    // 0x180dcf5f1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3161;

    // 0x180dcf5fd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3187;

    // 0x180dcf609: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t282;
    *(uint8_t*)0x7fff001fee16 = t283;
    *(uint8_t*)0x7fff001fee15 = t284;
    *(uint8_t*)0x7fff001fee14 = t285;
    *(uint8_t*)0x7fff001fee13 = t286;
    *(uint8_t*)0x7fff001fee12 = t287;
    *(uint8_t*)0x7fff001fee11 = t288;
    *(uint64_t*)0x7fff001fee10 = v3206;

    // 0x180dcf612: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t289;
    *(uint8_t*)0x7fff001fed5e = t290;
    *(uint8_t*)0x7fff001fed5d = t291;
    *(uint8_t*)0x7fff001fed5c = t292;
    *(uint8_t*)0x7fff001fed5b = t293;
    *(uint8_t*)0x7fff001fed5a = t294;
    *(uint8_t*)0x7fff001fed59 = t295;
    *(uint64_t*)0x7fff001fed58 = v3219;

    // 0x180dcf621: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v3232;

    // 0x180dcf62d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t303;
    *(uint8_t*)0x7fff001fed66 = t304;
    *(uint8_t*)0x7fff001fed65 = t305;
    *(uint8_t*)0x7fff001fed64 = t306;
    *(uint8_t*)0x7fff001fed63 = t307;
    *(uint8_t*)0x7fff001fed62 = t308;
    *(uint8_t*)0x7fff001fed61 = t309;
    *(uint64_t*)0x7fff001fed60 = v3245;

    // 0x180dcf63c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t310;
    *(uint8_t*)0x7fff001fedbe = t311;
    *(uint8_t*)0x7fff001fedbd = t312;
    *(uint8_t*)0x7fff001fedbc = t313;
    *(uint8_t*)0x7fff001fedbb = t314;
    *(uint8_t*)0x7fff001fedba = t315;
    *(uint8_t*)0x7fff001fedb9 = t316;
    *(uint64_t*)0x7fff001fedb8 = v3258;

    // 0x180dcf648: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v3271;

    // 0x180dcf657: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3284;

    // 0x180dcf666: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v3297;

    // 0x180dcf675: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3310;

    // 0x180dcf684: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3323;

    // 0x180dcf693: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t324;
    *(uint8_t*)0x7fff001fedb6 = t325;
    *(uint8_t*)0x7fff001fedb5 = t326;
    *(uint8_t*)0x7fff001fedb4 = t327;
    *(uint8_t*)0x7fff001fedb3 = t328;
    *(uint8_t*)0x7fff001fedb2 = t329;
    *(uint8_t*)0x7fff001fedb1 = t330;
    *(uint64_t*)0x7fff001fedb0 = v3336;

    // 0x180dcf6a1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2854;

    // 0x180dcf6b3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x575db59a87cd26d3;

    // 0x180dcf6c6: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x575db59a87cd26d4;

    // 0x180dcf6d0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3407;

    // 0x180dcf751: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0x44;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x1;
    *(uint8_t*)0x7fff001fed72 = 0x33;
    *(uint8_t*)0x7fff001fed71 = 0x84;
    *(uint64_t*)0x7fff001fed70 = v3560;

    // 0x180dcf790: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3477;

    // 0x180dcf7a3: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3349;

    // 0x180dcf7b0: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf7bb: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf7e3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf7e8: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf7f9: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf88e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x71;
    *(uint8_t*)0x7fff001fed56 = 0x2f;
    *(uint8_t*)0x7fff001fed55 = 0x85;
    *(uint8_t*)0x7fff001fed54 = 0xfb;
    *(uint8_t*)0x7fff001fed53 = 0x42;
    *(uint8_t*)0x7fff001fed52 = 0xd;
    *(uint8_t*)0x7fff001fed51 = 0xae;
    *(uint64_t*)0x7fff001fed50 = v4017;

    // 0x180dcf8de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf8e4: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x180dcf922: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf929: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x180dcf966: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dcf971: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180dcf9de: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xdc;
    *(uint8_t*)0x7fff001fedd6 = 0x83;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0x68;
    *(uint8_t*)0x7fff001fedd3 = 0x34;
    *(uint8_t*)0x7fff001fedd2 = 0x2d;
    *(uint8_t*)0x7fff001fedd1 = 0xcf;
    *(uint64_t*)0x7fff001fedd0 = v2819;

    // 0x180dcf9e8: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x2;

    // 0x180dcf9f4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4450;

    // 0x180dcfa05: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4470;

    // 0x180dcfa1a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x180dcfa1d: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t332;
    *(uint8_t*)0x7fff001fee2d = t332;

    // 0x180dcfa5a: cmp r8, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x180dcfa5d: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t334;
    *(uint8_t*)0x7fff001fee2e = t334;

    // 0x180dcfa9a: cmp r8, rcx
    *(bytes<0>*)<sym> = t335;

    // 0x180dcfaa0: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t336;
    *(uint8_t*)0x7fff001fee2b = t336;

    // 0x180dcfad8: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180dcfb50: movzx ecx, cl
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x180dcfb53: and ecx, edi
    *(bytes<0>*)<sym> = t339;

    // 0x180dcfb55: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t340;
    *(uint8_t*)0x7fff001fedc6 = t341;
    *(uint8_t*)0x7fff001fedc5 = t342;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint8_t*)0x7fff001fedc3 = t344;
    *(uint8_t*)0x7fff001fedc2 = t345;
    *(uint8_t*)0x7fff001fedc1 = t346;
    *(uint64_t*)0x7fff001fedc0 = v4880;

    // 0x180dcfb6b: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4489;

    // 0x180dcfb76: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v4926;

    // 0x180dcfb87: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4949;

    // 0x180dcfb8f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v4962;

    // 0x180dcfba5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4993;

    // 0x180dcfbb1: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x180dcfbf4: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180dcfc3c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5176;

    // 0x180dcfc46: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x180dcfd7f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5566;

    // 0x180dcfdcb: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5648;

    // 0x180dcfe1a: and r13d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t361;

    // 0x180dcfe25: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v5783;

    // 0x180dcfe4f: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v5783;

    // 0x180dcfe6c: mov qword ptr [rbx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t369;
    *(uint8_t*)0x7fff001feebe = t370;
    *(uint8_t*)0x7fff001feebd = t371;
    *(uint8_t*)0x7fff001feebc = t372;
    *(uint8_t*)0x7fff001feebb = t373;
    *(uint8_t*)0x7fff001feeba = t374;
    *(uint8_t*)0x7fff001feeb9 = t375;
    *(uint64_t*)0x7fff001feeb8 = v5867;

    // 0x180dcfe82: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t376;
    *(uint8_t*)0x7fff001feec6 = t377;
    *(uint8_t*)0x7fff001feec5 = t378;
    *(uint8_t*)0x7fff001feec4 = t379;
    *(uint8_t*)0x7fff001feec3 = t380;
    *(uint8_t*)0x7fff001feec2 = t381;
    *(uint8_t*)0x7fff001feec1 = t382;
    *(uint64_t*)0x7fff001feec0 = v5902;

    // 0x180dcfed4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5973;

    // 0x180dcfef7: mov qword ptr [rbx + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t383;
    *(uint8_t*)0x7fff001feee6 = t384;
    *(uint8_t*)0x7fff001feee5 = t385;
    *(uint8_t*)0x7fff001feee4 = t386;
    *(uint8_t*)0x7fff001feee3 = t387;
    *(uint8_t*)0x7fff001feee2 = t388;
    *(uint8_t*)0x7fff001feee1 = t389;
    *(uint64_t*)0x7fff001feee0 = v6032;

    // 0x180dcff42: mov qword ptr [rbx + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t390;
    *(uint8_t*)0x7fff001feefe = t391;
    *(uint8_t*)0x7fff001feefd = t392;
    *(uint8_t*)0x7fff001feefc = t393;
    *(uint8_t*)0x7fff001feefb = t394;
    *(uint8_t*)0x7fff001feefa = t395;
    *(uint8_t*)0x7fff001feef9 = t396;
    *(uint64_t*)0x7fff001feef8 = v6101;

    // 0x180dcff90: mov qword ptr [rbx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t397;
    *(uint8_t*)0x7fff001fef36 = t398;
    *(uint8_t*)0x7fff001fef35 = t399;
    *(uint8_t*)0x7fff001fef34 = t400;
    *(uint8_t*)0x7fff001fef33 = t401;
    *(uint8_t*)0x7fff001fef32 = t402;
    *(uint8_t*)0x7fff001fef31 = t403;
    *(uint64_t*)0x7fff001fef30 = v6170;

    // 0x180dcff97: mov edx, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x180dcffa1: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x2;

    // 0x180dcffa9: or ecx, esi
    *(bytes<0>*)<sym> = t405;

    // 0x180dcffab: or ecx, r15d
    *(bytes<0>*)<sym> = t406;

    // 0x180dcffc8: mov qword ptr [rbx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v6260;

    // 0x180dd0022: mov qword ptr [rbx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t414;
    *(uint8_t*)0x7fff001fef7e = t415;
    *(uint8_t*)0x7fff001fef7d = t416;
    *(uint8_t*)0x7fff001fef7c = t417;
    *(uint8_t*)0x7fff001fef7b = t418;
    *(uint8_t*)0x7fff001fef7a = t419;
    *(uint8_t*)0x7fff001fef79 = t420;
    *(uint64_t*)0x7fff001fef78 = v6295;

    // 0x180dd0032: movzx ecx, al
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x180dd0039: and ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x180dd006c: or eax, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x180dd0079: or ecx, eax
    *(bytes<0>*)<sym> = t425;

    // 0x180dd007b: or ecx, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x180dd007e: or ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x180dd00ad: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v6536;

    // 0x180dd00b4: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v6546;

    // 0x180dd00c7: or eax, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x180dd00ce: and ecx, eax
    *(bytes<0>*)<sym> = t443;

    // 0x180dd00d0: and ecx, 1
    *(bytes<0>*)<sym> = t444;

    // 0x180dd0100: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6645;

    // 0x180dd014f: mov qword ptr [rbx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t445;
    *(uint8_t*)0x7fff001fefbe = t446;
    *(uint8_t*)0x7fff001fefbd = t447;
    *(uint8_t*)0x7fff001fefbc = t448;
    *(uint8_t*)0x7fff001fefbb = t449;
    *(uint8_t*)0x7fff001fefba = t450;
    *(uint8_t*)0x7fff001fefb9 = t451;
    *(uint64_t*)0x7fff001fefb8 = v6706;

    // 0x180dd0194: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x51;
    *(uint8_t*)0x7fff001fefde = 0xfe;
    *(uint8_t*)0x7fff001fefdd = 0xdf;
    *(uint8_t*)0x7fff001fefdc = 0x33;
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0xca;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v6771;

    // 0x1803d7dfd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d7e02;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t452;

    // 0x1803d7e0a: call 0x18005d07c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d7e0f;

    // 0x18005d086: cmp byte ptr [r8 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d0ae: cmp byte ptr [r8 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
```
