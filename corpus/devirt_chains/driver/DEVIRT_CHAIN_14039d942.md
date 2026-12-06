# Devirtualized pseudocode — chain driver_14039d942

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039d942` |
| seed | `0x4208f7d7904ac321` |
| insns_emulated | `10000` |
| expected_insns | `854` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140ed3ffe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 8994 |
| raw mem_writes | 7306 |
| stmts after lifting | 16300 |
| constant-only writes before fold | 12799 |
| constant-only writes after fold  | 12799 |
| byte-stores coalesced | 751 |
| stmts killed by DCE | 11334 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.46 |

## Final register state (meta.final_regs)

```
   rax = 0xfc6b1146fddb8508
   rcx = 0xf
   rdx = 0x1a855b531019fac
   r12 = 0x720074
   r13 = 0x682d9742
   rsp = 0x7fff001fece0
   rip = 0x140ed4001
```

## CSE common sub-expressions

```
    t1 = (v3253 ^ v3251)
    t2 = (v3255 * v3251)
    t3 = (v3266 >> 0x3c)
    t4 = (v3275 >> 0x20)
    t5 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
    t6 = (v3304 ^ v3291)
    t7 = (v3306 * v3291)
    t8 = (v3317 >> 0x3c)
    t9 = (v3326 >> 0x20)
   t10 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t11 = (v3284 ^ v3262)
   t12 = (v3342 * v3251)
   t13 = (v3335 ^ v3313)
   t14 = (v3353 * v3291)
   t15 = (v3360 ^ v3349)
   t16 = (v3371 ^ v3364)
   t17 = (v3393 ^ v3380)
   t18 = (v3395 * v3380)
   t19 = (v3406 >> 0x3c)
   t20 = (v3415 >> 0x20)
   t21 = (v3417 >> (zext<64>(extract<7:0>(v3408)) & 0x3f))
   t22 = (v3424 ^ v3402)
   t23 = (v3431 * v3380)
   t24 = (v3438 ^ v3349)
   t25 = (v3460 ^ v3442)
   t26 = (v3249 ^ v3469)
   t27 = (v3471 * v3469)
   t28 = (v3482 >> 0x3c)
   t29 = (v3491 >> 0x20)
   t30 = (v3493 >> (zext<64>(extract<7:0>(v3484)) & 0x3f))
   t31 = (v3462 | v3373)
   t32 = (v3500 ^ v3478)
   t33 = (v3514 * v3469)
   t34 = (v3521 ^ v3349)
   t35 = (v3532 ^ v3525)
   t36 = (v3534 | v3507)
   t37 = concat(0x0, ((v3561 == 1) ? 0x1 : 0x0))
   t38 = (v4553 ^ v4549)
   t39 = (v4555 * v4549)
   t40 = (v4566 >> 0x3c)
   t41 = (v4575 >> 0x20)
   t42 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t43 = (v4593 ^ v4591)
   t44 = (v4595 * v4591)
   t45 = (v4606 >> 0x3c)
   t46 = (v4615 >> 0x20)
   t47 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t48 = (v4584 ^ v4562)
   t49 = (v4631 * v4549)
   t50 = (v4624 ^ v4602)
   t51 = (v4642 * v4591)
   t52 = (v4638 ^ v4649)
   t53 = (v4660 ^ v4653)
   t54 = (v4671 ^ v4669)
   t55 = (v4673 * v4669)
   t56 = (v4684 >> 0x3c)
   t57 = (v4693 >> 0x20)
   t58 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t59 = (v4702 ^ v4680)
   t60 = (v4709 * v4669)
   t61 = (v4716 ^ v4649)
   t62 = (v4727 ^ v4720)
   t63 = (v4738 ^ v4736)
   t64 = (v4740 * v4736)
   t65 = (v4751 >> 0x3c)
   t66 = (v4760 >> 0x20)
   t67 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t68 = (v4729 | v4662)
   t69 = (v4769 ^ v4747)
   t70 = (v4783 * v4736)
   t71 = (v4790 ^ v4649)
   t72 = (v4801 ^ v4794)
   t73 = (v4803 | v4776)
   t74 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
   t75 = (v4881 ^ v4879)
   t76 = (v4883 * v4879)
   t77 = (v4894 >> 0x3c)
   t78 = (v4903 >> 0x20)
   t79 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t80 = (v4912 ^ v4890)
   t81 = (v4919 * v4879)
   t82 = (v4926 ^ v4649)
   t83 = (v4966 + v4958)
   t84 = concat(extract<63:8>(v4747), 0x0)
   t85 = (v5212 * v5219)
   t86 = (v5253 * v5219)
   t87 = (v5219 ^ v5270)
   t88 = (v5272 * v5270)
   t89 = (v5283 >> 0x3c)
   t90 = (v5292 >> 0x20)
   t91 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t92 = (v5301 ^ v5279)
   t93 = (v5308 * v5270)
   t94 = (v5315 ^ v3349)
   t95 = (v5163 + v5319)
   t96 = (v5422 + v5414)
   t97 = (v5483 * v4551)
   t98 = (v5489 - v5491)
   t99 = -(v5577)
  t100 = (v5668 - v5650)
  t101 = (v5670 + v5689)
  t102 = (v5640 + v5767)
  t103 = (v5797 * v5767)
  t104 = (v5799 + v5640)
  t105 = (v5825 * v3733)
  t106 = (v5899 + v5907)
  t107 = (v5909 - v5911)
  t108 = (v5936 * v5907)
  t109 = (v5938 + v5899)
  t110 = (v5942 - v5911)
  t111 = (v5485 - v5516)
  t112 = (v6298 * v3707)
  t113 = (v6300 + v5640)
  t114 = (v6433 * v6435)
  t115 = (v6437 + v5221)
  t116 = (v6435 * v6449)
  t117 = (v6451 + v5255)
  t118 = (v6644 - v2893)
  t119 = (v6654 + v6646)
  t120 = (v6700 + v2913)
  t121 = (v5899 + v5670)
  t122 = (v6884 + v6876)
  t123 = (v6937 + v4930)
  t124 = (v8335 - v8331)
  t125 = (v8507 - v8505)
  t126 = (v8601 - v8505)
  t127 = (v8614 + v8594)
  t128 = (v8657 + v8649)
  t129 = (v9658 - v9406)
  t130 = (v9660 + v9651)
  t131 = (v9688 + v9680)
  t132 = (v10861 - v10852)
  t133 = (v10871 + v10863)
  t134 = (v10852 + v10887)
  t135 = (v10889 + v10883)
  t136 = (v10925 - v10918)
  t137 = (v10935 + v10927)
  t138 = (v10918 + v10887)
  t139 = (v10949 + v10945)
  t140 = (v11026 - v11028)
  t141 = (v11052 + v8528)
  t142 = (v11005 + v11028)
  t143 = (v12044 - v12036)
  t144 = (v12046 - v12054)
  t145 = (v12064 + v12056)
  t146 = concat(extract<63:8>(v12607), 0x1)
  t147 = (v14911 + v14919)
  t148 = (v14921 - v14900)
  t149 = (v14984 * v14919)
  t150 = (v14986 + v14911)
  t151 = (v15000 - v14900)
  t152 = (v15008 - v14980)
  t153 = (v14980 + v15028)
  t154 = (v15065 - v11465)
  t155 = (v15075 + v15067)
  t156 = (v15151 + v11485)
  t157 = (v15998 - v15996)
  t158 = (v16012 * v15996)
  t159 = (v16109 & 0xffffffffffffff00)
  t160 = (v16118 | v16111)
  t161 = (v16127 * v16120)
  t162 = (v16133 * v16120)
  t163 = (v16111 + v16135)
  t164 = (v16265 + v16263)
  t165 = (v16135 + v16107)
  t166 = (v16129 + v16300)
  t167 = (v16290 - v16300)
  t168 = (v16557 - v16322)
  t169 = (v16559 + v16332)
  t170 = (v21812 - v21800)
  t171 = (v22090 * v22092)
  t172 = (v22236 * v22232)
  t173 = (v22238 + v22094)
  t174 = (v22250 * v22092)
  t175 = (v22232 * v22088)
  t176 = (v22256 + v22252)
  t177 = (v22942 * v22922)
  t178 = (v22934 + v22962)
  t179 = -(v22962)
  t180 = (v22984 + v22966)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v3249)
  t266 = extract<55:48>(v3249)
  t267 = extract<47:40>(v3249)
  t268 = extract<39:32>(v3249)
  t269 = extract<31:24>(v3249)
  t270 = extract<23:16>(v3249)
  t271 = extract<15:8>(v3249)
  t272 = extract<63:56>(v3349)
  t273 = extract<55:48>(v3349)
  t274 = extract<47:40>(v3349)
  t275 = extract<39:32>(v3349)
  t276 = extract<31:24>(v3349)
  t277 = extract<23:16>(v3349)
  t278 = extract<15:8>(v3349)
  t279 = extract<63:56>(v3694)
  t280 = extract<55:48>(v3694)
  t281 = extract<47:40>(v3694)
  t282 = extract<39:32>(v3694)
  t283 = extract<31:24>(v3694)
  t284 = extract<23:16>(v3694)
  t285 = extract<15:8>(v3694)
  t286 = extract<63:56>(v3707)
  t287 = extract<55:48>(v3707)
  t288 = extract<47:40>(v3707)
  t289 = extract<39:32>(v3707)
  t290 = extract<31:24>(v3707)
  t291 = extract<23:16>(v3707)
  t292 = extract<15:8>(v3707)
  t293 = extract<63:56>(v3733)
  t294 = extract<55:48>(v3733)
  t295 = extract<47:40>(v3733)
  t296 = extract<39:32>(v3733)
  t297 = extract<31:24>(v3733)
  t298 = extract<23:16>(v3733)
  t299 = extract<15:8>(v3733)
  t300 = extract<63:56>(v3761)
  t301 = extract<55:48>(v3761)
  t302 = extract<47:40>(v3761)
  t303 = extract<39:32>(v3761)
  t304 = extract<31:24>(v3761)
  t305 = extract<23:16>(v3761)
  t306 = extract<15:8>(v3761)
  t307 = extract<63:56>(v3787)
  t308 = extract<55:48>(v3787)
  t309 = extract<47:40>(v3787)
  t310 = extract<39:32>(v3787)
  t311 = extract<31:24>(v3787)
  t312 = extract<23:16>(v3787)
  t313 = extract<15:8>(v3787)
  t314 = extract<63:56>(v3800)
  t315 = extract<55:48>(v3800)
  t316 = extract<47:40>(v3800)
  t317 = extract<39:32>(v3800)
  t318 = extract<31:24>(v3800)
  t319 = extract<23:16>(v3800)
  t320 = extract<15:8>(v3800)
  t321 = extract<63:56>(v3813)
  t322 = extract<55:48>(v3813)
  t323 = extract<47:40>(v3813)
  t324 = extract<39:32>(v3813)
  t325 = extract<31:24>(v3813)
  t326 = extract<23:16>(v3813)
  t327 = extract<15:8>(v3813)
  t328 = extract<63:56>(v4930)
  t329 = extract<55:48>(v4930)
  t330 = extract<47:40>(v4930)
  t331 = extract<39:32>(v4930)
  t332 = extract<31:24>(v4930)
  t333 = extract<23:16>(v4930)
  t334 = extract<15:8>(v4930)
  t335 = extract<63:56>(v5221)
  t336 = extract<55:48>(v5221)
  t337 = extract<47:40>(v5221)
  t338 = extract<39:32>(v5221)
  t339 = extract<31:24>(v5221)
  t340 = extract<23:16>(v5221)
  t341 = extract<15:8>(v5221)
  t342 = extract<63:56>(v5238)
  t343 = extract<55:48>(v5238)
  t344 = extract<47:40>(v5238)
  t345 = extract<39:32>(v5238)
  t346 = extract<31:24>(v5238)
  t347 = extract<23:16>(v5238)
  t348 = extract<15:8>(v5238)
  t349 = extract<63:56>(v5255)
  t350 = extract<55:48>(v5255)
  t351 = extract<47:40>(v5255)
  t352 = extract<39:32>(v5255)
  t353 = extract<31:24>(v5255)
  t354 = extract<23:16>(v5255)
  t355 = extract<15:8>(v5255)
  t356 = extract<63:56>(v5342)
  t357 = extract<55:48>(v5342)
  t358 = extract<47:40>(v5342)
  t359 = extract<39:32>(v5342)
  t360 = extract<31:24>(v5342)
  t361 = extract<23:16>(v5342)
  t362 = extract<15:8>(v5342)
  t363 = extract<63:56>(v5670)
  t364 = extract<55:48>(v5670)
  t365 = extract<47:40>(v5670)
  t366 = extract<39:32>(v5670)
  t367 = extract<31:24>(v5670)
  t368 = extract<23:16>(v5670)
  t369 = extract<15:8>(v5670)
  t370 = extract<63:56>(v6393)
  t371 = extract<55:48>(v6393)
  t372 = extract<47:40>(v6393)
  t373 = extract<39:32>(v6393)
  t374 = extract<31:24>(v6393)
  t375 = extract<23:16>(v6393)
  t376 = extract<15:8>(v6393)
  t377 = extract<63:56>(v6467)
  t378 = extract<55:48>(v6467)
  t379 = extract<47:40>(v6467)
  t380 = extract<39:32>(v6467)
  t381 = extract<31:24>(v6467)
  t382 = extract<23:16>(v6467)
  t383 = extract<15:8>(v6467)
  t384 = extract<63:56>(v6512)
  t385 = extract<55:48>(v6512)
  t386 = extract<47:40>(v6512)
  t387 = extract<39:32>(v6512)
  t388 = extract<31:24>(v6512)
  t389 = extract<23:16>(v6512)
  t390 = extract<15:8>(v6512)
  t391 = extract<63:56>(v6704)
  t392 = extract<55:48>(v6704)
  t393 = extract<47:40>(v6704)
  t394 = extract<39:32>(v6704)
  t395 = extract<31:24>(v6704)
  t396 = extract<23:16>(v6704)
  t397 = extract<15:8>(v6704)
  t398 = extract<63:56>(v7154)
  t399 = extract<55:48>(v7154)
  t400 = extract<47:40>(v7154)
  t401 = extract<39:32>(v7154)
  t402 = extract<31:24>(v7154)
  t403 = extract<23:16>(v7154)
  t404 = extract<15:8>(v7154)
  t405 = extract<63:56>(v7162)
  t406 = extract<55:48>(v7162)
  t407 = extract<47:40>(v7162)
  t408 = extract<39:32>(v7162)
  t409 = extract<31:24>(v7162)
  t410 = extract<23:16>(v7162)
  t411 = extract<15:8>(v7162)
  t412 = extract<63:56>(v7176)
  t413 = extract<55:48>(v7176)
  t414 = extract<47:40>(v7176)
  t415 = extract<39:32>(v7176)
  t416 = extract<31:24>(v7176)
  t417 = extract<23:16>(v7176)
  t418 = extract<15:8>(v7176)
  t419 = extract<63:56>(v7178)
  t420 = extract<55:48>(v7178)
  t421 = extract<47:40>(v7178)
  t422 = extract<39:32>(v7178)
  t423 = extract<31:24>(v7178)
  t424 = extract<23:16>(v7178)
  t425 = extract<15:8>(v7178)
  t426 = extract<63:56>(v7184)
  t427 = extract<55:48>(v7184)
  t428 = extract<47:40>(v7184)
  t429 = extract<39:32>(v7184)
  t430 = extract<31:24>(v7184)
  t431 = extract<23:16>(v7184)
  t432 = extract<15:8>(v7184)
  t433 = extract<63:56>(v7194)
  t434 = extract<55:48>(v7194)
  t435 = extract<47:40>(v7194)
  t436 = extract<39:32>(v7194)
  t437 = extract<31:24>(v7194)
  t438 = extract<23:16>(v7194)
  t439 = extract<15:8>(v7194)
  t440 = extract<63:56>(v8339)
  t441 = extract<55:48>(v8339)
  t442 = extract<47:40>(v8339)
  t443 = extract<39:32>(v8339)
  t444 = extract<31:24>(v8339)
  t445 = extract<23:16>(v8339)
  t446 = extract<15:8>(v8339)
  t447 = extract<63:56>(v8461)
  t448 = extract<55:48>(v8461)
  t449 = extract<47:40>(v8461)
  t450 = extract<39:32>(v8461)
  t451 = extract<31:24>(v8461)
  t452 = extract<23:16>(v8461)
  t453 = extract<15:8>(v8461)
  t454 = extract<63:56>(v8505)
  t455 = extract<55:48>(v8505)
  t456 = extract<47:40>(v8505)
  t457 = extract<39:32>(v8505)
  t458 = extract<31:24>(v8505)
  t459 = extract<23:16>(v8505)
  t460 = extract<15:8>(v8505)
  t461 = extract<63:56>(v8331)
  t462 = extract<55:48>(v8331)
  t463 = extract<47:40>(v8331)
  t464 = extract<39:32>(v8331)
  t465 = extract<31:24>(v8331)
  t466 = extract<23:16>(v8331)
  t467 = extract<15:8>(v8331)
  t468 = extract<63:56>(v8528)
  t469 = extract<55:48>(v8528)
  t470 = extract<47:40>(v8528)
  t471 = extract<39:32>(v8528)
  t472 = extract<31:24>(v8528)
  t473 = extract<23:16>(v8528)
  t474 = extract<15:8>(v8528)
  t475 = extract<63:56>(v8904)
  t476 = extract<55:48>(v8904)
  t477 = extract<47:40>(v8904)
  t478 = extract<39:32>(v8904)
  t479 = extract<31:24>(v8904)
  t480 = extract<23:16>(v8904)
  t481 = extract<15:8>(v8904)
  t482 = extract<63:56>(v8984)
  t483 = extract<55:48>(v8984)
  t484 = extract<47:40>(v8984)
  t485 = extract<39:32>(v8984)
  t486 = extract<31:24>(v8984)
  t487 = extract<23:16>(v8984)
  t488 = extract<15:8>(v8984)
  t489 = extract<63:56>(v8997)
  t490 = extract<55:48>(v8997)
  t491 = extract<47:40>(v8997)
  t492 = extract<39:32>(v8997)
  t493 = extract<31:24>(v8997)
  t494 = extract<23:16>(v8997)
  t495 = extract<15:8>(v8997)
  t496 = extract<63:56>(v9023)
  t497 = extract<55:48>(v9023)
  t498 = extract<47:40>(v9023)
  t499 = extract<39:32>(v9023)
  t500 = extract<31:24>(v9023)
  t501 = extract<23:16>(v9023)
  t502 = extract<15:8>(v9023)
  t503 = extract<63:56>(v10897)
  t504 = extract<55:48>(v10897)
  t505 = extract<47:40>(v10897)
  t506 = extract<39:32>(v10897)
  t507 = extract<31:24>(v10897)
  t508 = extract<23:16>(v10897)
  t509 = extract<15:8>(v10897)
  t510 = extract<63:56>(v10957)
  t511 = extract<55:48>(v10957)
  t512 = extract<47:40>(v10957)
  t513 = extract<39:32>(v10957)
  t514 = extract<31:24>(v10957)
  t515 = extract<23:16>(v10957)
  t516 = extract<15:8>(v10957)
  t517 = extract<63:56>(v11112)
  t518 = extract<55:48>(v11112)
  t519 = extract<47:40>(v11112)
  t520 = extract<39:32>(v11112)
  t521 = extract<31:24>(v11112)
  t522 = extract<23:16>(v11112)
  t523 = extract<15:8>(v11112)
  t524 = extract<63:56>(v12607)
  t525 = extract<55:48>(v12607)
  t526 = extract<47:40>(v12607)
  t527 = extract<39:32>(v12607)
  t528 = extract<31:24>(v12607)
  t529 = extract<23:16>(v12607)
  t530 = extract<15:8>(v12607)
  t531 = extract<63:56>(v15044)
  t532 = extract<55:48>(v15044)
  t533 = extract<47:40>(v15044)
  t534 = extract<39:32>(v15044)
  t535 = extract<31:24>(v15044)
  t536 = extract<23:16>(v15044)
  t537 = extract<15:8>(v15044)
  t538 = extract<63:56>(v15155)
  t539 = extract<55:48>(v15155)
  t540 = extract<47:40>(v15155)
  t541 = extract<39:32>(v15155)
  t542 = extract<31:24>(v15155)
  t543 = extract<23:16>(v15155)
  t544 = extract<15:8>(v15155)
  t545 = extract<63:56>(v16071)
  t546 = extract<55:48>(v16071)
  t547 = extract<47:40>(v16071)
  t548 = extract<39:32>(v16071)
  t549 = extract<31:24>(v16071)
  t550 = extract<23:16>(v16071)
  t551 = extract<15:8>(v16071)
  t552 = extract<63:56>(v16473)
  t553 = extract<55:48>(v16473)
  t554 = extract<47:40>(v16473)
  t555 = extract<39:32>(v16473)
  t556 = extract<31:24>(v16473)
  t557 = extract<23:16>(v16473)
  t558 = extract<15:8>(v16473)
  t559 = extract<63:56>(v17028)
  t560 = extract<55:48>(v17028)
  t561 = extract<47:40>(v17028)
  t562 = extract<39:32>(v17028)
  t563 = extract<31:24>(v17028)
  t564 = extract<23:16>(v17028)
  t565 = extract<15:8>(v17028)
  t566 = extract<63:56>(v17036)
  t567 = extract<55:48>(v17036)
  t568 = extract<47:40>(v17036)
  t569 = extract<39:32>(v17036)
  t570 = extract<31:24>(v17036)
  t571 = extract<23:16>(v17036)
  t572 = extract<15:8>(v17036)
  t573 = extract<63:56>(v17050)
  t574 = extract<55:48>(v17050)
  t575 = extract<47:40>(v17050)
  t576 = extract<39:32>(v17050)
  t577 = extract<31:24>(v17050)
  t578 = extract<23:16>(v17050)
  t579 = extract<15:8>(v17050)
  t580 = extract<63:56>(v17052)
  t581 = extract<55:48>(v17052)
  t582 = extract<47:40>(v17052)
  t583 = extract<39:32>(v17052)
  t584 = extract<31:24>(v17052)
  t585 = extract<23:16>(v17052)
  t586 = extract<15:8>(v17052)
  t587 = extract<63:56>(v17058)
  t588 = extract<55:48>(v17058)
  t589 = extract<47:40>(v17058)
  t590 = extract<39:32>(v17058)
  t591 = extract<31:24>(v17058)
  t592 = extract<23:16>(v17058)
  t593 = extract<15:8>(v17058)
  t594 = extract<63:56>(v18736)
  t595 = extract<55:48>(v18736)
  t596 = extract<47:40>(v18736)
  t597 = extract<39:32>(v18736)
  t598 = extract<31:24>(v18736)
  t599 = extract<23:16>(v18736)
  t600 = extract<15:8>(v18736)
  t601 = extract<63:56>(v18794)
  t602 = extract<55:48>(v18794)
  t603 = extract<47:40>(v18794)
  t604 = extract<39:32>(v18794)
  t605 = extract<31:24>(v18794)
  t606 = extract<23:16>(v18794)
  t607 = extract<15:8>(v18794)
  t608 = extract<63:56>(v18833)
  t609 = extract<55:48>(v18833)
  t610 = extract<47:40>(v18833)
  t611 = extract<39:32>(v18833)
  t612 = extract<31:24>(v18833)
  t613 = extract<23:16>(v18833)
  t614 = extract<15:8>(v18833)
  t615 = extract<63:56>(v22274)
  t616 = extract<55:48>(v22274)
  t617 = extract<47:40>(v22274)
  t618 = extract<39:32>(v22274)
  t619 = extract<31:24>(v22274)
  t620 = extract<23:16>(v22274)
  t621 = extract<15:8>(v22274)
  t622 = extract<63:56>(v22988)
  t623 = extract<55:48>(v22988)
  t624 = extract<47:40>(v22988)
  t625 = extract<39:32>(v22988)
  t626 = extract<31:24>(v22988)
  t627 = extract<23:16>(v22988)
  t628 = extract<15:8>(v22988)
  t629 = extract<63:56>(v23536)
  t630 = extract<55:48>(v23536)
  t631 = extract<47:40>(v23536)
  t632 = extract<39:32>(v23536)
  t633 = extract<31:24>(v23536)
  t634 = extract<23:16>(v23536)
  t635 = extract<15:8>(v23536)
  t636 = extract<63:56>(v32771)
  t637 = extract<55:48>(v32771)
  t638 = extract<47:40>(v32771)
  t639 = extract<39:32>(v32771)
  t640 = extract<31:24>(v32771)
  t641 = extract<23:16>(v32771)
  t642 = extract<15:8>(v32771)
  t643 = extract<63:56>(v42006)
  t644 = extract<55:48>(v42006)
  t645 = extract<47:40>(v42006)
  t646 = extract<39:32>(v42006)
  t647 = extract<31:24>(v42006)
  t648 = extract<23:16>(v42006)
  t649 = extract<15:8>(v42006)
  t650 = extract<63:56>(v51241)
  t651 = extract<55:48>(v51241)
  t652 = extract<47:40>(v51241)
  t653 = extract<39:32>(v51241)
  t654 = extract<31:24>(v51241)
  t655 = extract<23:16>(v51241)
  t656 = extract<15:8>(v51241)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425ba0d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bb70fa: mov rbp, rsp
    rbp = v2770;

    // 0x142bb7104: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142bb710c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142bb7137: mov rdi, rax
    rdi = v2827;

    // 0x142bb71be: mov r9, rdx
    r9 = v2792;

    // 0x142bb71c1: xor r9, rdi
    r9 = v2944;

    // 0x142bb71c8: mov rcx, r9
    rcx = v2955;

    // 0x142bb71cf: mov rax, r9
    rax = v2955;

    // 0x142bb71e3: mov r11, rdx
    r11 = v2792;

    // 0x142bb71e6: xor r11, r10
    r11 = v2984;

    // 0x142bb71ed: mov rcx, r11
    rcx = v2995;

    // 0x142bb71f4: mov r14, r11
    r14 = v2995;

    // 0x142bb722e: mov r10, rdx
    r10 = v2792;

    // 0x142bb7231: xor r10, r9
    r10 = v3073;

    // 0x142bb7238: mov rcx, r10
    rcx = v3095;

    // 0x142bb723f: mov r11, r10
    r11 = v3095;

    // 0x142bb726e: mov r10, rdx
    r10 = v2792;

    // 0x142bb7271: xor r10, r9
    r10 = v3162;

    // 0x142bb7278: mov rcx, r10
    rcx = v3173;

    // 0x142bb727f: mov r11, r10
    r11 = v3173;

    // 0x142bb72a9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142bb72bb: mov r11, rdx
    r11 = v3249;

    // 0x142bb72be: xor r11, r10
    r11 = t1;

    // 0x142bb72c1: imul r11, r10
    r11 = t2;

    // 0x142bb72c5: mov rcx, r11
    rcx = v3262;

    // 0x142bb72c8: shr rcx, 0x3c
    rcx = t3;

    // 0x142bb72cc: mov rax, r11
    rax = v3262;

    // 0x142bb72cf: shr rax, 0x20
    rax = t4;

    // 0x142bb72d3: shr rax, cl
    rax = t5;

    // 0x142bb72e7: mov r12, rdx
    r12 = v3249;

    // 0x142bb72ea: xor r12, r14
    r12 = t6;

    // 0x142bb72ed: imul r12, r14
    r12 = t7;

    // 0x142bb72f1: mov rcx, r12
    rcx = v3313;

    // 0x142bb72f4: shr rcx, 0x3c
    rcx = t8;

    // 0x142bb72f8: mov r13, r12
    r13 = v3313;

    // 0x142bb72fb: shr r13, 0x20
    r13 = t9;

    // 0x142bb72ff: shr r13, cl
    r13 = t10;

    // 0x142bb7302: xor rax, r11
    rax = t11;

    // 0x142bb7305: imul rax, r10
    rax = t12;

    // 0x142bb7309: xor r13, r12
    r13 = t13;

    // 0x142bb730c: imul r13, r14
    r13 = t14;

    // 0x142bb7310: xor r13, rax
    r13 = t15;

    // 0x142bb731d: xor r10, r13
    r10 = t16;

    // 0x142bb732e: mov r14, rdx
    r14 = v3249;

    // 0x142bb7331: xor r14, r11
    r14 = t17;

    // 0x142bb7334: imul r14, r11
    r14 = t18;

    // 0x142bb7338: mov rcx, r14
    rcx = v3402;

    // 0x142bb733b: shr rcx, 0x3c
    rcx = t19;

    // 0x142bb733f: mov r12, r14
    r12 = v3402;

    // 0x142bb7342: shr r12, 0x20
    r12 = t20;

    // 0x142bb7346: shr r12, cl
    r12 = t21;

    // 0x142bb7349: xor r12, r14
    r12 = t22;

    // 0x142bb734c: imul r12, r11
    r12 = t23;

    // 0x142bb7350: xor r12, rax
    r12 = t24;

    // 0x142bb7361: xor r11, r12
    r11 = t25;

    // 0x142bb736e: xor rdx, r14
    rdx = t26;

    // 0x142bb7371: imul rdx, r14
    rdx = t27;

    // 0x142bb7375: mov rcx, rdx
    rcx = v3478;

    // 0x142bb7378: shr rcx, 0x3c
    rcx = t28;

    // 0x142bb737c: mov r13, rdx
    r13 = v3478;

    // 0x142bb737f: shr r13, 0x20
    r13 = t29;

    // 0x142bb7383: shr r13, cl
    r13 = t30;

    // 0x142bb7386: or r11, r10
    r11 = t31;

    // 0x142bb7389: xor r13, rdx
    r13 = t32;

    // 0x142bb738c: imul r13, r14
    r13 = t33;

    // 0x142bb7390: xor r13, rax
    r13 = t34;

    // 0x142bb739d: xor rcx, r13
    rcx = t35;

    // 0x142bb73a0: mov r12, qword ptr [rbp - 0x38]
    r12 = v2827;

    // 0x142bb73ac: or rcx, r11
    rcx = t36;

    // 0x142bb73b4: sete cl
    rcx = t37;

    // 0x142bb73c2: mov rdx, rcx
    rdx = v3585;

    // 0x142bb73e0: or rcx, rdx
    rcx = v3628;

    // 0x142bb73ed: imul rdi, rcx
    rdi = v3648;

    // 0x142bb73fe: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142bb7414: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142bb741e: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142bb7426: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142bb7439: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142bb7447: mov r9, qword ptr [rax + 0xa8]
    r9 = v2315;

    // 0x142bb744e: mov r14, qword ptr [rax + 0xc0]
    r14 = v2390;

    // 0x142bb745c: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142bb7475: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142bb7483: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142bb7491: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x142bb749f: mov rax, qword ptr [rbp - 0xd0]
    rax = v2913;

    // 0x142bb74c9: mov rax, r9
    rax = v3746;

    // 0x142bb74f7: add rcx, rdi
    rcx = v3841;

    // 0x142bb7521: mov r10, rax
    r10 = v3867;

    // 0x142bb754a: sub r10, r9
    r10 = v4000;

    // 0x142bb755d: add rcx, r9
    rcx = v4030;

    // 0x142bb7564: add rcx, rdi
    rcx = v4038;

    // 0x142bb75a2: mov r15, rbx
    r15 = v2794;

    // 0x142bb75a8: sub r9, r10
    r9 = v4109;

    // 0x142bb75bf: add rdi, r10
    rdi = v4139;

    // 0x142bb75cf: add rax, r11
    rax = v4157;

    // 0x142bb75ea: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x142bb75ee: mov r9, r13
    r9 = v4188;

    // 0x142bb75f1: xor r9, rax
    r9 = v4186;

    // 0x142bb75f8: mov rcx, r9
    rcx = v4199;

    // 0x142bb75ff: mov rdi, r9
    rdi = v4199;

    // 0x142bb7613: mov r11, r13
    r11 = v4188;

    // 0x142bb7616: xor r11, r10
    r11 = v4228;

    // 0x142bb761d: mov rcx, r11
    rcx = v4239;

    // 0x142bb7624: mov rbx, r11
    rbx = v4239;

    // 0x142bb762b: shr rbx, cl
    rbx = v4254;

    // 0x142bb7656: mov r10, r13
    r10 = v4188;

    // 0x142bb7659: xor r10, r9
    r10 = v4307;

    // 0x142bb7660: mov rcx, r10
    rcx = v4318;

    // 0x142bb7667: mov r11, r10
    r11 = v4318;

    // 0x142bb7692: mov r11, r13
    r11 = v4188;

    // 0x142bb7695: xor r11, r10
    r11 = v4374;

    // 0x142bb769c: mov rcx, r11
    rcx = v4385;

    // 0x142bb76a3: mov rbx, r11
    rbx = v4385;

    // 0x142bb76d6: mov r10, r13
    r10 = v4188;

    // 0x142bb76d9: xor r10, r9
    r10 = v4457;

    // 0x142bb76e0: mov rcx, r10
    rcx = v4468;

    // 0x142bb76e7: mov r11, r10
    r11 = v4468;

    // 0x142bb7712: mov rsi, rcx
    rsi = v4529;

    // 0x142bb7723: mov r12, qword ptr [rbp - 0x40]
    r12 = v3694;

    // 0x142bb7727: mov r11, r12
    r11 = v4551;

    // 0x142bb772a: xor r11, r9
    r11 = t38;

    // 0x142bb772d: imul r11, r9
    r11 = t39;

    // 0x142bb7731: mov rcx, r11
    rcx = v4562;

    // 0x142bb7734: shr rcx, 0x3c
    rcx = t40;

    // 0x142bb7738: mov r10, r11
    r10 = v4562;

    // 0x142bb773b: shr r10, 0x20
    r10 = t41;

    // 0x142bb773f: shr r10, cl
    r10 = t42;

    // 0x142bb774c: mov r14, r12
    r14 = v4551;

    // 0x142bb774f: xor r14, rbx
    r14 = t43;

    // 0x142bb7752: imul r14, rbx
    r14 = t44;

    // 0x142bb7756: mov rcx, r14
    rcx = v4602;

    // 0x142bb7759: shr rcx, 0x3c
    rcx = t45;

    // 0x142bb775d: mov rdi, r14
    rdi = v4602;

    // 0x142bb7760: shr rdi, 0x20
    rdi = t46;

    // 0x142bb7764: shr rdi, cl
    rdi = t47;

    // 0x142bb7767: xor r10, r11
    r10 = t48;

    // 0x142bb776a: imul r10, r9
    r10 = t49;

    // 0x142bb776e: xor rdi, r14
    rdi = t50;

    // 0x142bb7771: imul rdi, rbx
    rdi = t51;

    // 0x142bb7775: xor r10, rdi
    r10 = t52;

    // 0x142bb7782: xor r9, r10
    r9 = t53;

    // 0x142bb778f: mov r11, r12
    r11 = v4551;

    // 0x142bb7792: xor r11, r10
    r11 = t54;

    // 0x142bb7795: imul r11, r10
    r11 = t55;

    // 0x142bb7799: mov rcx, r11
    rcx = v4680;

    // 0x142bb779c: shr rcx, 0x3c
    rcx = t56;

    // 0x142bb77a0: mov rbx, r11
    rbx = v4680;

    // 0x142bb77a3: shr rbx, 0x20
    rbx = t57;

    // 0x142bb77a7: shr rbx, cl
    rbx = t58;

    // 0x142bb77aa: xor rbx, r11
    rbx = t59;

    // 0x142bb77ad: imul rbx, r10
    rbx = t60;

    // 0x142bb77b1: xor rbx, rdi
    rbx = t61;

    // 0x142bb77be: xor r10, rbx
    r10 = t62;

    // 0x142bb77cb: mov rbx, r12
    rbx = v4551;

    // 0x142bb77ce: xor rbx, r11
    rbx = t63;

    // 0x142bb77d1: imul rbx, r11
    rbx = t64;

    // 0x142bb77d5: mov rcx, rbx
    rcx = v4747;

    // 0x142bb77d8: shr rcx, 0x3c
    rcx = t65;

    // 0x142bb77dc: mov r14, rbx
    r14 = v4747;

    // 0x142bb77df: shr r14, 0x20
    r14 = t66;

    // 0x142bb77e3: shr r14, cl
    r14 = t67;

    // 0x142bb77e6: or r10, r9
    r10 = t68;

    // 0x142bb77e9: xor r14, rbx
    r14 = t69;

    // 0x142bb77ec: imul r14, r11
    r14 = t70;

    // 0x142bb77f0: xor r14, rdi
    r14 = t71;

    // 0x142bb77fd: xor rcx, r14
    rcx = t72;

    // 0x142bb7817: sub r9, rax
    r9 = v4834;

    // 0x142bb781e: or rcx, r10
    rcx = t73;

    // 0x142bb7826: sete cl
    rcx = t74;

    // 0x142bb782b: mov rsi, rcx
    rsi = v4859;

    // 0x142bb783f: mov r10, r12
    r10 = v4551;

    // 0x142bb7842: xor r10, rdx
    r10 = t75;

    // 0x142bb7845: imul r10, rdx
    r10 = t76;

    // 0x142bb7849: mov rcx, r10
    rcx = v4890;

    // 0x142bb784c: shr rcx, 0x3c
    rcx = t77;

    // 0x142bb7850: mov r11, r10
    r11 = v4890;

    // 0x142bb7853: shr r11, 0x20
    r11 = t78;

    // 0x142bb7857: shr r11, cl
    r11 = t79;

    // 0x142bb785a: xor r11, r10
    r11 = t80;

    // 0x142bb785d: imul r11, rdx
    r11 = t81;

    // 0x142bb7861: xor r11, rdi
    r11 = t82;

    // 0x142bb786b: add r9, rax
    r9 = v4810;

    // 0x142bb786e: mov rcx, r11
    rcx = v4930;

    // 0x142bb7871: sub rcx, r9
    rcx = v4956;

    // 0x142bb787e: add rax, rcx
    rax = t83;

    // 0x142bb7885: add rax, r9
    rax = v4948;

    // 0x142bb788b: mov rsi, r15
    rsi = v4107;

    // 0x142bb78a2: sub rdx, rax
    rdx = v5010;

    // 0x142bb78b5: sete bl
    rbx = t84;

    // 0x142bb78b8: and bl, r8b
    rbx = t84;

    // 0x142bb78c5: xor r13, rdi
    r13 = v5054;

    // 0x142bb78cc: mov rcx, r13
    rcx = v5063;

    // 0x142bb78d3: mov r15, r13
    r15 = v5063;

    // 0x142bb78e0: mov r11, qword ptr [rbp - 0x60]
    r11 = v3236;

    // 0x142bb7903: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3681;

    // 0x142bb790a: mov rsi, r10
    rsi = v5141;

    // 0x142bb791d: mov rbx, rsi
    rbx = v5145;

    // 0x142bb7927: sub r15, rax
    r15 = v5114;

    // 0x142bb792a: sub r15, rdx
    r15 = v5184;

    // 0x142bb7947: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3249;

    // 0x142bb794b: imul rcx, rdi
    rcx = t85;

    // 0x142bb7956: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3628;

    // 0x142bb795d: imul rcx, rdi
    rcx = v5219;

    // 0x142bb7972: imul rcx, rdi
    rcx = t86;

    // 0x142bb7987: xor rdi, r8
    rdi = t87;

    // 0x142bb798a: imul rdi, r8
    rdi = t88;

    // 0x142bb798e: mov rcx, rdi
    rcx = v5279;

    // 0x142bb7991: shr rcx, 0x3c
    rcx = t89;

    // 0x142bb7995: mov r9, rdi
    r9 = v5279;

    // 0x142bb7998: shr r9, 0x20
    r9 = t90;

    // 0x142bb799c: shr r9, cl
    r9 = t91;

    // 0x142bb799f: xor r9, rdi
    r9 = t92;

    // 0x142bb79a2: imul r9, r8
    r9 = t93;

    // 0x142bb79a6: xor r9, qword ptr [rbp - 0x28]
    r9 = t94;

    // 0x142bb79aa: mov rdi, r11
    rdi = v5096;

    // 0x142bb79b5: add rcx, rax
    rcx = v4980;

    // 0x142bb79b8: add rbx, r9
    rbx = t95;

    // 0x142bb79bf: sub r9, rax
    r9 = v5319;

    // 0x142bb79c2: sub r9, rdx
    r9 = v5361;

    // 0x142bb79c5: sub r9, rsi
    r9 = v5369;

    // 0x142bb79d2: sub rax, rcx
    rax = v5385;

    // 0x142bb79dd: mov r11, rdx
    r11 = v5395;

    // 0x142bb79e7: sub r9, rax
    r9 = v5377;

    // 0x142bb79f4: add rdx, r9
    rdx = t96;

    // 0x142bb79f7: add rcx, r10
    rcx = v5141;

    // 0x142bb79fa: add rcx, rax
    rcx = v5432;

    // 0x142bb7a0a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3585;

    // 0x142bb7a12: add rax, rdx
    rax = v5450;

    // 0x142bb7a23: imul r8, r12
    r8 = t97;

    // 0x142bb7a27: mov r14, r12
    r14 = v4551;

    // 0x142bb7a2a: mov rax, qword ptr [rbp - 0x68]
    rax = v3720;

    // 0x142bb7a2e: sub r14, rax
    r14 = t98;

    // 0x142bb7a31: mov r12, qword ptr [rbp - 0x58]
    r12 = v4816;

    // 0x142bb7a35: or r12, qword ptr [rbp - 0x98]
    r12 = v4859;

    // 0x142bb7a40: mov rsi, r12
    rsi = v5503;

    // 0x142bb7a43: add r14, rax
    r14 = v5491;

    // 0x142bb7a50: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x142bb7a58: or rbx, r11
    rbx = v5401;

    // 0x142bb7a5f: add rax, rcx
    rax = v5526;

    // 0x142bb7a6c: mov rax, rdx
    rax = v5562;

    // 0x142bb7a6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3761;

    // 0x142bb7a73: sub rax, rcx
    rax = t99;

    // 0x142bb7a76: mov r10, qword ptr [rbp - 0x50]
    r10 = v5020;

    // 0x142bb7a8c: sub r13, rcx
    r13 = t99;

    // 0x142bb7a8f: sub r13, rax
    r13 = v5599;

    // 0x142bb7a96: add r13, rax
    r13 = v5589;

    // 0x142bb7aa3: mov rax, qword ptr [rbp - 0x90]
    rax = v4107;

    // 0x142bb7acb: mov rax, qword ptr [rbp - 0x88]
    rax = v3813;

    // 0x142bb7ad2: sub rax, rcx
    rax = t100;

    // 0x142bb7ae6: add rax, r15
    rax = t101;

    // 0x142bb7aed: mov r9, rax
    r9 = v5699;

    // 0x142bb7b10: add rax, r11
    rax = v5722;

    // 0x142bb7b1b: mov rcx, r10
    rcx = v5587;

    // 0x142bb7b1e: or rsi, r10
    rsi = v5587;

    // 0x142bb7b28: mov rax, qword ptr [rbp - 0xb0]
    rax = v3707;

    // 0x142bb7b36: lea r10, [rdx + rax]
    r10 = t102;

    // 0x142bb7b4f: imul rsi, rax
    rsi = t103;

    // 0x142bb7b53: add rsi, rdx
    rsi = t104;

    // 0x142bb7b56: sub rsi, r10
    rsi = v5803;

    // 0x142bb7b59: mov rdx, rdi
    rdx = v5326;

    // 0x142bb7b6a: imul rax, qword ptr [rbp - 0xc8]
    rax = t105;

    // 0x142bb7b7d: mov rax, qword ptr [rbp - 0x20]
    rax = v3968;

    // 0x142bb7b94: or rbx, rdi
    rbx = v5326;

    // 0x142bb7b97: sub r15, r9
    r15 = v5689;

    // 0x142bb7b9a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3800;

    // 0x142bb7ba1: lea r9, [r15 + rax]
    r9 = t106;

    // 0x142bb7ba5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5650;

    // 0x142bb7ba9: sub r9, rdi
    r9 = t107;

    // 0x142bb7bc1: imul r10, rax
    r10 = t108;

    // 0x142bb7bc5: add r10, r15
    r10 = t109;

    // 0x142bb7bc8: sub r10, rdi
    r10 = t110;

    // 0x142bb7bcb: sub r10, r9
    r10 = v5950;

    // 0x142bb7bd2: mov rax, qword ptr [rbp - 0x18]
    rax = v5165;

    // 0x142bb7bde: sub r11, qword ptr [rbp - 0x10]
    r11 = v5718;

    // 0x142bb7bec: add rax, r11
    rax = v5995;

    // 0x142bb7bf7: sub r11, rax
    r11 = v5987;

    // 0x142bb7c0b: add rax, r11
    rax = v6039;

    // 0x142bb7c16: or rdx, rcx
    rdx = v5747;

    // 0x142bb7c23: mov r9, qword ptr [rbp - 0x90]
    r9 = v4107;

    // 0x142bb7c51: sub rcx, rax
    rcx = v6113;

    // 0x142bb7c61: sub r8, r14
    r8 = t111;

    // 0x142bb7c64: lea rcx, [r14 + rax]
    rcx = v5516;

    // 0x142bb7c68: sub r8, rax
    r8 = v6139;

    // 0x142bb7c6b: mov r14, qword ptr [rbp - 0x100]
    r14 = v5395;

    // 0x142bb7c76: add rcx, rdx
    rcx = v6147;

    // 0x142bb7c79: sub r8, rdx
    r8 = v6149;

    // 0x142bb7c81: add r8, rcx
    r8 = v6163;

    // 0x142bb7c84: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142bb7c8b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5464;

    // 0x142bb7c96: mov r8, rax
    r8 = v6191;

    // 0x142bb7cb3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3867;

    // 0x142bb7cc2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5782;

    // 0x142bb7cc9: add r12, r11
    r12 = v5631;

    // 0x142bb7cd2: sub rcx, rsi
    rcx = v6272;

    // 0x142bb7cec: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t112;

    // 0x142bb7cf4: add rcx, qword ptr [rbp - 0xe0]
    rcx = t113;

    // 0x142bb7cfb: sub rcx, r11
    rcx = v6304;

    // 0x142bb7cfe: sub rcx, rsi
    rcx = v6312;

    // 0x142bb7d01: add r12, rsi
    r12 = v6256;

    // 0x142bb7d08: sub rcx, rax
    rcx = v6320;

    // 0x142bb7d0b: add r12, rax
    r12 = v6328;

    // 0x142bb7d1b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3585;

    // 0x142bb7d23: add rax, rcx
    rax = v6358;

    // 0x142bb7d2a: mov rax, qword ptr [rbp - 0xe8]
    rax = v5831;

    // 0x142bb7d31: add rax, qword ptr [rbp - 0xc8]
    rax = v3733;

    // 0x142bb7d3f: mov rax, qword ptr [rbp - 0x20]
    rax = v5848;

    // 0x142bb7d43: add rax, rdx
    rax = v6237;

    // 0x142bb7d57: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5238;

    // 0x142bb7d5e: imul rax, rcx
    rax = t114;

    // 0x142bb7d62: add rax, qword ptr [rbp - 0x128]
    rax = t115;

    // 0x142bb7d73: imul rcx, rdx
    rcx = t116;

    // 0x142bb7d77: add rcx, qword ptr [rbp - 0x120]
    rcx = t117;

    // 0x142bb7d82: add rcx, rax
    rcx = v6441;

    // 0x142bb7d8c: mov rax, qword ptr [rbp - 0x68]
    rax = v5543;

    // 0x142bb7d97: mov rax, qword ptr [rbp - 0x150]
    rax = v3666;

    // 0x142bb7da5: add r13, qword ptr [rbp - 0x80]
    r13 = v3761;

    // 0x142bb7dbe: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3774;

    // 0x142bb7dc9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3628;

    // 0x142bb7de2: add rdx, rcx
    rdx = v6537;

    // 0x142bb7df7: add rsi, rcx
    rsi = v6563;

    // 0x142bb7dfe: add rsi, rdx
    rsi = v6553;

    // 0x142bb7e08: or rbx, qword ptr [rbp - 0xf8]
    rbx = v5749;

    // 0x142bb7e0f: mov rax, qword ptr [rbp - 0x158]
    rax = v3787;

    // 0x142bb7e16: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5562;

    // 0x142bb7e1a: sub rax, rcx
    rax = v6609;

    // 0x142bb7e21: add rbx, rcx
    rbx = v6611;

    // 0x142bb7e2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3800;

    // 0x142bb7e32: sub rax, qword ptr [rbp - 0x160]
    rax = t118;

    // 0x142bb7e43: add rcx, rax
    rcx = t119;

    // 0x142bb7e61: or rdx, r11
    rdx = v6686;

    // 0x142bb7e64: imul rdx, rcx
    rdx = v6656;

    // 0x142bb7e68: add rdx, qword ptr [rbp - 0xd0]
    rdx = t120;

    // 0x142bb7e76: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5699;

    // 0x142bb7e7d: add rdx, qword ptr [rbp - 0x28]
    rdx = v5650;

    // 0x142bb7e81: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6239;

    // 0x142bb7e8b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5921;

    // 0x142bb7e92: sub rcx, rsi
    rcx = v6743;

    // 0x142bb7e95: sub rcx, r10
    rcx = v6753;

    // 0x142bb7ea5: add r15, qword ptr [rbp - 0x88]
    r15 = t121;

    // 0x142bb7eac: sub r15, rsi
    r15 = v6779;

    // 0x142bb7eaf: add rdx, rsi
    rdx = v6725;

    // 0x142bb7eb2: sub r15, r10
    r15 = v6787;

    // 0x142bb7eb5: add rdx, r10
    rdx = v6795;

    // 0x142bb7ebc: sub r15, rax
    r15 = v6803;

    // 0x142bb7ebf: add rdx, rax
    rdx = v6811;

    // 0x142bb7ed3: add rax, r15
    rax = v6849;

    // 0x142bb7edd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5972;

    // 0x142bb7ee1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5342;

    // 0x142bb7ee5: sub rsi, rcx
    rsi = v6874;

    // 0x142bb7ef2: add rax, rsi
    rax = t122;

    // 0x142bb7ef5: add rcx, qword ptr [rbp - 0x60]
    rcx = v5123;

    // 0x142bb7ef9: mov rsi, rcx
    rsi = v6894;

    // 0x142bb7f0d: add rcx, rax
    rcx = v6906;

    // 0x142bb7f21: add rax, qword ptr [rbp - 0x130]
    rax = t123;

    // 0x142bb7f30: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3748;

    // 0x142bb7f37: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3681;

    // 0x142bb7f4e: add rcx, rax
    rcx = v6965;

    // 0x142bb7f67: mov r10, qword ptr [rbp - 0x40]
    r10 = v6049;

    // 0x142bb7f6b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6020;

    // 0x142bb7f72: sub rdx, r10
    rdx = v7000;

    // 0x142bb7f7f: add rcx, rdx
    rcx = v7010;

    // 0x142bb7f86: sub rdx, rcx
    rdx = v7002;

    // 0x142bb7f89: mov r9, rdx
    r9 = v7024;

    // 0x142bb7f96: add rdx, r9
    rdx = v7034;

    // 0x142bb7f9d: add rax, rdi
    rax = v6951;

    // 0x142bb7fa0: add rax, qword ptr [rbp - 0x10]
    rax = v7048;

    // 0x142bb7fa4: add rax, qword ptr [rbp - 0x58]
    rax = v7056;

    // 0x142bb7fa8: add rax, r10
    rax = v7064;

    // 0x142bb7fab: add rax, rcx
    rax = v7072;

    // 0x142bb7fae: add rax, rdx
    rax = v7080;

    // 0x142bb7fc2: mov r12, r8
    r12 = v6217;

    // 0x142bb7fcc: pop rbp
    rbp = v2057;

    // 0x140407cd2: mov rsp, r12
    rsp = v7114;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6183;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6372;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6393;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6467;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6486;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6499;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6512;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6583;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6625;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6704;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6853;

    // 0x14027c200: mov rax, rcx
    rax = v7142;

    // 0x14038d0ae: pop rax
    rax = v7220;

    // 0x14038d0c9: pop rax
    rax = v7820;

    // 0x14038d18b: pop rbx
    rbx = v7192;

    // 0x14038d18c: pop rax
    rax = v7867;

    // 0x142b15637: mov rax, qword ptr [r12]
    rax = v8216;

    // 0x140a62e82: mov rbp, rsp
    rbp = v8309;

    // 0x140a62e8c: mov r9, qword ptr [r12 + 0x50]
    r9 = v7154;

    // 0x140a62e98: mov rax, rdx
    rax = v8333;

    // 0x140a62e9b: mov r8, rdx
    r8 = v8333;

    // 0x140a62e9e: sub rax, r9
    rax = t124;

    // 0x140a62ea1: mov rdi, rax
    rdi = v8339;

    // 0x140a62ea8: mov r13, qword ptr [r12 + 0x198]
    r13 = v8270;

    // 0x140a62ef1: or rcx, r14
    rcx = v8417;

    // 0x140a62eff: mov rax, rcx
    rax = v8430;

    // 0x140a62f02: imul rax, rdi
    rax = v8347;

    // 0x140a62f2d: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v7176;

    // 0x140a62f35: mov rsi, r8
    rsi = v8337;

    // 0x140a62f38: sub rsi, rbx
    rsi = t125;

    // 0x140a62f3f: mov r10, rsi
    r10 = v8509;

    // 0x140a62f70: mov r8, rdi
    r8 = v8577;

    // 0x140a62f87: mov rdi, r9
    rdi = v8331;

    // 0x140a62f8e: sub rdi, rbx
    rdi = t126;

    // 0x140a62f91: add rdi, rsi
    rdi = t127;

    // 0x140a62f94: mov rsi, r8
    rsi = v8579;

    // 0x140a62f97: mov r8, r10
    r8 = v8528;

    // 0x140a62fa2: sub rdi, rsi
    rdi = v8622;

    // 0x140a62faf: add r10, rdi
    r10 = t128;

    // 0x140a62fb2: mov rdi, r8
    rdi = v8632;

    // 0x140a62fb5: sub rdi, rsi
    rdi = v8667;

    // 0x140a62fb8: lea r8, [rsi + rbx]
    r8 = v8505;

    // 0x140a62fc0: add r8, r10
    r8 = v8677;

    // 0x140a62fc3: sub rdi, r10
    rdi = v8669;

    // 0x140a62fda: mov rbx, rsi
    rbx = v8705;

    // 0x140a6304f: add rdx, r10
    rdx = v8788;

    // 0x140a63063: mov rax, qword ptr [r12]
    rax = v8249;

    // 0x140a6306e: mov rax, qword ptr [r12 + 8]
    rax = v7467;

    // 0x140a63077: mov rax, qword ptr [r12 + 0x30]
    rax = v7475;

    // 0x140a63083: mov rax, qword ptr [r12 + 0x48]
    rax = v7152;

    // 0x140a6308f: mov rax, qword ptr [r12 + 0x88]
    rax = v7162;

    // 0x140a6309e: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v7854;

    // 0x140a630a6: mov rax, qword ptr [r12 + 0xc0]
    rax = v7929;

    // 0x140a630d3: mov rax, qword ptr [r12 + 0xe8]
    rax = v7323;

    // 0x140a630e2: mov r10, qword ptr [r12 + 0xf0]
    r10 = v7945;

    // 0x140a630f1: mov rax, qword ptr [r12 + 0x100]
    rax = v7178;

    // 0x140a63100: mov rax, qword ptr [r12 + 0x120]
    rax = v7184;

    // 0x140a6310f: mov rax, qword ptr [r12 + 0x150]
    rax = v7942;

    // 0x140a6311e: mov rax, qword ptr [r12 + 0x158]
    rax = v7194;

    // 0x140a6312d: mov rax, qword ptr [r12 + 0x170]
    rax = v7319;

    // 0x140a6313c: mov rax, qword ptr [rbp - 0x38]
    rax = v8461;

    // 0x140a63167: mov rcx, rdi
    rcx = v9102;

    // 0x140a6317a: or r15, r11
    r15 = v8547;

    // 0x140a63181: imul rdx, r15
    rdx = v9122;

    // 0x140a63188: mov r11, rsi
    r11 = v8917;

    // 0x140a631c8: mov rsi, rax
    rsi = v9183;

    // 0x140a631cb: mov r15, rax
    r15 = v9183;

    // 0x140a631d6: mov rbx, r8
    rbx = v9187;

    // 0x140a63207: mov r10, r15
    r10 = v9213;

    // 0x140a6320e: mov r15, r8
    r15 = v9187;

    // 0x140a63250: mov rax, r12
    rax = v9406;

    // 0x140a63256: mov r9, qword ptr [rbp - 0x20]
    r9 = v9130;

    // 0x140a6325a: imul rax, r9
    rax = v9410;

    // 0x140a6327e: imul rdx, r9
    rdx = v9445;

    // 0x140a632a2: mov rdi, rax
    rdi = v9475;

    // 0x140a63305: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8331;

    // 0x140a63309: sub rcx, r12
    rcx = t129;

    // 0x140a6330c: add rcx, rax
    rcx = t130;

    // 0x140a63317: sub rcx, r8
    rcx = v9668;

    // 0x140a63324: add rdi, rcx
    rdi = t131;

    // 0x140a6334a: mov r9, qword ptr [rbp - 0x60]
    r9 = v8398;

    // 0x140a63352: add rdi, r8
    rdi = v9676;

    // 0x140a63357: mov r11, r13
    r11 = v8360;

    // 0x140a6338c: lea rax, [rdi + rbp]
    rax = v8321;

    // 0x140a633c8: mov rdi, rdx
    rdi = v9834;

    // 0x140a63495: mov r15, qword ptr [rbp - 0x88]
    r15 = v8917;

    // 0x140a634cb: mov r8, r13
    r8 = v10329;

    // 0x140a634d5: mov rcx, r8
    rcx = v10344;

    // 0x140a634dc: mov rax, r8
    rax = v10344;

    // 0x140a634f0: mov r14, r13
    r14 = v10329;

    // 0x140a634fa: mov rcx, r14
    rcx = v10384;

    // 0x140a63501: mov r12, r14
    r12 = v10384;

    // 0x140a6351c: mov r9, rax
    r9 = v10420;

    // 0x140a6354d: mov r8, r13
    r8 = v10329;

    // 0x140a63557: mov rcx, r8
    rcx = v10501;

    // 0x140a6355e: mov r10, r8
    r10 = v10501;

    // 0x140a635a5: mov r8, r13
    r8 = v10329;

    // 0x140a635af: mov rcx, r8
    rcx = v10616;

    // 0x140a635b6: mov r10, r8
    r10 = v10616;

    // 0x140a635bd: shr r10, cl
    r10 = v10631;

    // 0x140a6362f: mov rdx, rcx
    rdx = v10775;

    // 0x140a63632: sub rdx, rbx
    rdx = v10783;

    // 0x140a63635: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9130;

    // 0x140a63639: imul rdx, rsi
    rdx = v10785;

    // 0x140a63645: mov r10, rax
    r10 = v10749;

    // 0x140a6364c: sub rcx, r12
    rcx = v10775;

    // 0x140a6364f: imul rcx, rsi
    rcx = v10827;

    // 0x140a63667: mov r8, qword ptr [rbp - 0x48]
    r8 = v8339;

    // 0x140a6366b: mov rcx, r8
    rcx = v10859;

    // 0x140a6366e: sub rcx, rdx
    rcx = t132;

    // 0x140a6367b: add rsi, rcx
    rsi = t133;

    // 0x140a6367e: mov r9, qword ptr [rbp - 0x50]
    r9 = v8430;

    // 0x140a63682: imul rsi, r9
    rsi = v10873;

    // 0x140a63686: mov rax, qword ptr [rbp - 0x28]
    rax = v8331;

    // 0x140a6368a: add rdx, rax
    rdx = t134;

    // 0x140a6368d: add rdx, rsi
    rdx = t135;

    // 0x140a636a4: mov rsi, r8
    rsi = v10859;

    // 0x140a636a7: sub rsi, rdx
    rsi = t136;

    // 0x140a636b4: add rcx, rsi
    rcx = t137;

    // 0x140a636b7: imul rcx, r9
    rcx = v10937;

    // 0x140a636bb: add rdx, rax
    rdx = t138;

    // 0x140a636be: add rdx, rcx
    rdx = t139;

    // 0x140a63707: mov rax, qword ptr [rbp - 0x18]
    rax = v8505;

    // 0x140a6370b: sub r9, rax
    r9 = t140;

    // 0x140a6370e: add r9, r8
    r9 = v11030;

    // 0x140a63711: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8577;

    // 0x140a6371c: sub rcx, r9
    rcx = v11018;

    // 0x140a6371f: mov r8, rcx
    r8 = v11052;

    // 0x140a63722: add rcx, qword ptr [rbp - 0x58]
    rcx = t141;

    // 0x140a63726: add rdx, rax
    rdx = t142;

    // 0x140a63729: add rdx, r9
    rdx = v11070;

    // 0x140a6372c: mov r9, qword ptr [rbp - 0x60]
    r9 = v8398;

    // 0x140a63734: sub rcx, r8
    rcx = v11062;

    // 0x140a63737: add rdx, r8
    rdx = v11078;

    // 0x140a63742: add rdx, rcx
    rdx = v11100;

    // 0x140a63766: mov rbx, r11
    rbx = v9782;

    // 0x140a63773: mov rdx, rax
    rdx = v11133;

    // 0x140a637a5: sub rcx, r10
    rcx = v11214;

    // 0x140a637cd: add r10, rax
    r10 = v11246;

    // 0x140a637d0: add r10, r8
    r10 = v11240;

    // 0x140a637fb: mov r9, rax
    r9 = v11309;

    // 0x140a637fe: xor r9, r11
    r9 = v11311;

    // 0x140a63805: mov rcx, r9
    rcx = v11322;

    // 0x140a6380c: mov rdx, r9
    rdx = v11322;

    // 0x140a63834: mov r10, rax
    r10 = v11309;

    // 0x140a63837: mov rsi, rax
    rsi = v11309;

    // 0x140a6383a: xor r10, r9
    r10 = v11372;

    // 0x140a63841: mov rcx, r10
    rcx = v11385;

    // 0x140a63848: mov r11, r10
    r11 = v11385;

    // 0x140a6385d: add r12, r14
    r12 = v10773;

    // 0x140a63867: mov r12, r14
    r12 = v10773;

    // 0x140a638c3: mov rax, rsi
    rax = v11376;

    // 0x140a638c6: mov r14, rsi
    r14 = v11376;

    // 0x140a638c9: xor rax, r9
    rax = v11564;

    // 0x140a638d0: mov rcx, rax
    rcx = v11577;

    // 0x140a638d7: mov r11, rax
    r11 = v11577;

    // 0x140a63907: or rax, r10
    rax = v11544;

    // 0x140a63918: mov r10, rsi
    r10 = v11376;

    // 0x140a63922: xor r10, rax
    r10 = v11669;

    // 0x140a63929: mov rcx, r10
    rcx = v11691;

    // 0x140a63930: mov r9, r10
    r9 = v11691;

    // 0x140a6393a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9869;

    // 0x140a63941: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9896;

    // 0x140a63995: imul r8, r10
    r8 = v11353;

    // 0x140a639a1: mov r9, qword ptr [rbp - 0x98]
    r9 = v8577;

    // 0x140a639bf: sub rax, rcx
    rax = v11861;

    // 0x140a639df: mov rsi, r12
    rsi = v11461;

    // 0x140a639e8: add rsi, rcx
    rsi = v11906;

    // 0x140a639eb: sub rax, rcx
    rax = v11914;

    // 0x140a639ee: mov r8, qword ptr [rbp - 0x60]
    r8 = v8398;

    // 0x140a639f6: add rsi, rdi
    rsi = v11922;

    // 0x140a63a00: sub rax, rdi
    rax = v11930;

    // 0x140a63a10: mov r15, rcx
    r15 = v11973;

    // 0x140a63a48: mov r12, r9
    r12 = v11838;

    // 0x140a63a4b: add rcx, rax
    rcx = v11985;

    // 0x140a63a4e: mov rax, qword ptr [rbp - 0x28]
    rax = v8331;

    // 0x140a63a52: sub rax, rcx
    rax = t143;

    // 0x140a63a55: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8919;

    // 0x140a63a5c: sub rax, rsi
    rax = t144;

    // 0x140a63a69: add rdi, rax
    rdi = t145;

    // 0x140a63a80: sub rax, rdi
    rax = v12087;

    // 0x140a63a93: add rcx, rdi
    rcx = v12113;

    // 0x140a63aa3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8379;

    // 0x140a63aae: add rax, r8
    rax = v12131;

    // 0x140a63ac2: xor r14, rax
    r14 = v12164;

    // 0x140a63ac9: mov rcx, r14
    rcx = v12173;

    // 0x140a63ad0: mov r8, r14
    r8 = v12173;

    // 0x140a63afb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8971;

    // 0x140a63b02: mov r9, rbx
    r9 = v12232;

    // 0x140a63b0c: mov rcx, r9
    rcx = v12243;

    // 0x140a63b13: mov rdi, r9
    rdi = v12243;

    // 0x140a63b27: mov r11, rbx
    r11 = v12232;

    // 0x140a63b2a: mov r14, rbx
    r14 = v12232;

    // 0x140a63b34: mov rcx, r11
    rcx = v12285;

    // 0x140a63b3b: mov rbx, r11
    rbx = v12285;

    // 0x140a63b6d: mov r9, r14
    r9 = v12276;

    // 0x140a63b77: mov rcx, r9
    rcx = v12363;

    // 0x140a63b7e: mov r11, r9
    r11 = v12363;

    // 0x140a63b9f: mov rbx, rax
    rbx = v12412;

    // 0x140a63bac: mov r9, r14
    r9 = v12276;

    // 0x140a63bb6: mov rcx, r9
    rcx = v12432;

    // 0x140a63bbd: mov r11, r9
    r11 = v12432;

    // 0x140a63be6: mov r15, rsi
    r15 = v12139;

    // 0x140a63c07: mov rsi, rcx
    rsi = v12557;

    // 0x140a63c14: mov r11, qword ptr [rbp - 0x40]
    r11 = v9183;

    // 0x140a63c18: mov r8, r11
    r8 = v12563;

    // 0x140a63c22: mov rcx, r8
    rcx = v12574;

    // 0x140a63c29: mov rdi, r8
    rdi = v12574;

    // 0x140a63c33: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10773;

    // 0x140a63c37: mov r9, qword ptr [rbp - 0x80]
    r9 = v10795;

    // 0x140a63c3b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8505;

    // 0x140a63c5b: mov r9, r11
    r9 = v12563;

    // 0x140a63c65: mov rcx, r9
    rcx = v12660;

    // 0x140a63c6c: mov rax, r9
    rax = v12660;

    // 0x140a63c7d: imul rdx, rsi
    rdx = v12222;

    // 0x140a63c91: setne bl
    rbx = t146;

    // 0x140a63ca1: mov r8, r11
    r8 = v12563;

    // 0x140a63cab: mov rcx, r8
    rcx = v12738;

    // 0x140a63cb2: mov r9, r8
    r9 = v12738;

    // 0x140a63ce5: mov rsi, r11
    rsi = v12563;

    // 0x140a63cef: mov rcx, rsi
    rcx = v12812;

    // 0x140a63cf6: mov r8, rsi
    r8 = v12812;

    // 0x140a63d00: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11485;

    // 0x140a63d04: mov r10, qword ptr [rbp - 0xf8]
    r10 = v10835;

    // 0x140a63d0b: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11442;

    // 0x140a63d32: setne bl
    rbx = t146;

    // 0x140a63d4c: mov rcx, r13
    rcx = v12910;

    // 0x140a63d53: mov r8, r13
    r8 = v12910;

    // 0x140a63d6d: mov rsi, r12
    rsi = v12034;

    // 0x140a63d87: add rcx, rdx
    rcx = v12700;

    // 0x140a63d9a: mov rax, qword ptr [rbp - 0x68]
    rax = v10749;

    // 0x140a63da8: add rdx, rcx
    rdx = v13000;

    // 0x140a63dab: mov r12, rdx
    r12 = v13050;

    // 0x140a63db8: mov r9, r14
    r9 = v12276;

    // 0x140a63dc2: mov rcx, r9
    rcx = v13071;

    // 0x140a63dc9: mov r8, r9
    r8 = v13071;

    // 0x140a63ddd: mov r11, r14
    r11 = v12276;

    // 0x140a63de7: mov rcx, r11
    rcx = v13111;

    // 0x140a63dee: mov rdi, r11
    rdi = v13111;

    // 0x140a63e06: mov r13, qword ptr [rbp - 0x90]
    r13 = v11149;

    // 0x140a63e10: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8398;

    // 0x140a63e2b: mov rdx, rcx
    rdx = v13196;

    // 0x140a63e5f: mov r9, r14
    r9 = v12276;

    // 0x140a63e69: mov rcx, r9
    rcx = v13266;

    // 0x140a63e70: mov r10, r9
    r10 = v13266;

    // 0x140a63eb8: mov r10, r14
    r10 = v12276;

    // 0x140a63ec2: mov rcx, r10
    rcx = v13379;

    // 0x140a63ec9: mov r11, r10
    r11 = v13379;

    // 0x140a63edd: mov rax, qword ptr [rbp - 0xe8]
    rax = v10897;

    // 0x140a63f2e: mov r10, r14
    r10 = v12276;

    // 0x140a63f38: mov rcx, r10
    rcx = v13498;

    // 0x140a63f3f: mov rsi, r10
    rsi = v13498;

    // 0x140a63f60: mov rdi, rsi
    rdi = v13556;

    // 0x140a63f6d: mov r9, rdx
    r9 = v13200;

    // 0x140a63f77: sub rdi, rdx
    rdi = v13587;

    // 0x140a63f84: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9036;

    // 0x140a63f8b: mov r11, rbx
    r11 = v13618;

    // 0x140a63f95: mov rcx, r11
    rcx = v13629;

    // 0x140a63f9c: mov r14, r11
    r14 = v13629;

    // 0x140a63fc4: mov r10, rbx
    r10 = v13618;

    // 0x140a63fc7: mov rsi, rbx
    rsi = v13618;

    // 0x140a63fd1: mov rcx, r10
    rcx = v13692;

    // 0x140a63fd8: mov rbx, r10
    rbx = v13692;

    // 0x140a63ff0: mov rdx, r15
    rdx = v12512;

    // 0x140a63ff9: add rdi, r12
    rdi = v13058;

    // 0x140a6403c: mov rbx, rsi
    rbx = v13683;

    // 0x140a6403f: mov r9, rsi
    r9 = v13683;

    // 0x140a64049: mov rcx, rbx
    rcx = v13830;

    // 0x140a64050: mov r13, rbx
    r13 = v13830;

    // 0x140a64064: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10957;

    // 0x140a64087: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8461;

    // 0x140a6408b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8331;

    // 0x140a640a4: mov rbx, r9
    rbx = v13821;

    // 0x140a640ae: mov rcx, rbx
    rcx = v13950;

    // 0x140a640b5: mov r13, rbx
    r13 = v13950;

    // 0x140a640c9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11273;

    // 0x140a640d0: mov r12, qword ptr [rbp - 0x168]
    r12 = v11112;

    // 0x140a64112: mov r12, r9
    r12 = v13821;

    // 0x140a6411c: mov rcx, r12
    rcx = v14069;

    // 0x140a64123: mov rax, r12
    rax = v14069;

    // 0x140a6412d: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11944;

    // 0x140a64134: mov r9, qword ptr [rbp - 0x178]
    r9 = v12145;

    // 0x140a6413b: mov rbx, qword ptr [rbp - 0x170]
    rbx = v12497;

    // 0x140a64157: mov rcx, rax
    rcx = v14126;

    // 0x140a64161: sub rcx, qword ptr [rbp - 0x160]
    rcx = v14146;

    // 0x140a64168: sub rcx, r8
    rcx = v14154;

    // 0x140a6416b: sub rcx, r11
    rcx = v14162;

    // 0x140a64182: add rdi, r11
    rdi = v14188;

    // 0x140a6418f: mov r9, rcx
    r9 = v14206;

    // 0x140a64192: add rdi, rax
    rdi = v14196;

    // 0x140a641a7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8891;

    // 0x140a641ae: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8865;

    // 0x140a641b5: imul rsi, qword ptr [rbp - 0x80]
    rsi = v14237;

    // 0x140a641ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11485;

    // 0x140a641c7: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12968;

    // 0x140a641cf: add rdx, rax
    rdx = v14259;

    // 0x140a641d5: mov r10, rsi
    r10 = v14245;

    // 0x140a641d8: sub rcx, rax
    rcx = v14289;

    // 0x140a641db: mov r14, qword ptr [rbp - 0x68]
    r14 = v13028;

    // 0x140a641e3: mov r8, rdx
    r8 = v14281;

    // 0x140a641e9: sub r8, rcx
    r8 = v14315;

    // 0x140a641f9: add rax, r10
    rax = v14297;

    // 0x140a64206: mov r11, qword ptr [rbp - 0x90]
    r11 = v11149;

    // 0x140a64213: add rdx, rcx
    rdx = v14281;

    // 0x140a64216: add rax, rcx
    rax = v14341;

    // 0x140a64219: sub r8, rcx
    r8 = v14360;

    // 0x140a6421c: mov r13, qword ptr [rbp - 0x10]
    r13 = v13168;

    // 0x140a64224: add rdx, rsi
    rdx = v14368;

    // 0x140a64227: add rax, rsi
    rax = v14376;

    // 0x140a6422a: sub r8, rsi
    r8 = v14384;

    // 0x140a64230: mov rcx, rax
    rcx = v14422;

    // 0x140a64233: mov r12, qword ptr [rbp - 0x18]
    r12 = v13527;

    // 0x140a6423b: sub r8, rcx
    r8 = v14414;

    // 0x140a6424b: add rdx, rcx
    rdx = v14398;

    // 0x140a6424e: sub rax, rcx
    rax = v14422;

    // 0x140a64251: mov r15, qword ptr [rbp - 0x40]
    r15 = v13767;

    // 0x140a64259: add rdx, rsi
    rdx = v14456;

    // 0x140a6425c: sub rax, rsi
    rax = v14464;

    // 0x140a64267: add rax, rdx
    rax = v14478;

    // 0x140a64285: mov r10, qword ptr [rbp - 0x70]
    r10 = v8212;

    // 0x140a6429d: mov r11, qword ptr [rbp - 0x110]
    r11 = v8878;

    // 0x140a642a4: mov rax, r11
    rax = v14579;

    // 0x140a642c5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12530;

    // 0x140a642cf: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11773;

    // 0x140a642d6: or r8, qword ptr [rbp - 0x190]
    r8 = v11640;

    // 0x140a642dd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11551;

    // 0x140a642e1: or rsi, r8
    rsi = v14640;

    // 0x140a642e8: or rsi, rdi
    rsi = v14620;

    // 0x140a642eb: or rsi, rbx
    rsi = v14275;

    // 0x140a642f5: mov rdi, rsi
    rdi = v14674;

    // 0x140a642fc: add rcx, rdi
    rcx = v14572;

    // 0x140a642ff: mov r8, qword ptr [rbp - 0x58]
    r8 = v11465;

    // 0x140a64317: add rdi, rsi
    rdi = v14726;

    // 0x140a6431a: sub rax, rdi
    rax = v14593;

    // 0x140a6432b: mov r8, rax
    r8 = v14738;

    // 0x140a64335: sub rdi, rsi
    rdi = v14758;

    // 0x140a64338: sub rdi, r8
    rdi = v14766;

    // 0x140a6433e: add rsi, rcx
    rsi = v14698;

    // 0x140a64341: sub rax, r8
    rax = v14738;

    // 0x140a64344: add rsi, r8
    rsi = v14790;

    // 0x140a64347: mov r8, r12
    r8 = v14432;

    // 0x140a6434e: sub rax, rdi
    rax = v14798;

    // 0x140a64351: add rsi, rdi
    rsi = v14806;

    // 0x140a64361: or r9, r15
    r9 = v14472;

    // 0x140a6436c: add rcx, rax
    rcx = v14838;

    // 0x140a64373: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v10696;

    // 0x140a6438b: mov r14, qword ptr [rbp - 0x90]
    r14 = v11149;

    // 0x140a6439f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8917;

    // 0x140a643a9: mov r13, qword ptr [rbp - 0x28]
    r13 = v8331;

    // 0x140a643ad: lea rax, [rcx + r13]
    rax = t147;

    // 0x140a643b8: sub rax, r12
    rax = t148;

    // 0x140a643bb: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v8547;

    // 0x140a643c2: mov r10, rbx
    r10 = v14942;

    // 0x140a643c5: mov r9, qword ptr [rbp - 0x10]
    r9 = v13168;

    // 0x140a643c9: or r10, r9
    r10 = v14944;

    // 0x140a643cc: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v10583;

    // 0x140a643d6: or r10, r11
    r10 = v14957;

    // 0x140a643d9: mov rdx, r10
    rdx = v14964;

    // 0x140a643dc: or rdx, r8
    rdx = v14971;

    // 0x140a643df: imul rdx, rax
    rdx = v14934;

    // 0x140a643ed: imul rax, r13
    rax = t149;

    // 0x140a643fe: add rax, rcx
    rax = t150;

    // 0x140a64401: sub rax, r12
    rax = t151;

    // 0x140a64404: sub rax, rdx
    rax = t152;

    // 0x140a6440f: add rdx, r13
    rdx = t153;

    // 0x140a64412: add rdx, rax
    rdx = v15036;

    // 0x140a64415: mov rax, qword ptr [rbp - 0x70]
    rax = v8212;

    // 0x140a6441d: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v8904;

    // 0x140a64424: sub rdx, qword ptr [rbp - 0x58]
    rdx = t154;

    // 0x140a64432: add rax, rdx
    rax = t155;

    // 0x140a64435: or rbx, rsi
    rbx = v14942;

    // 0x140a64438: or r15, r9
    r15 = v14946;

    // 0x140a6443f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14217;

    // 0x140a64443: or rcx, r8
    rcx = v14814;

    // 0x140a6444d: or rbx, rcx
    rbx = v15085;

    // 0x140a64450: or r11, r15
    r11 = v14889;

    // 0x140a64456: imul r11, rax
    r11 = v15077;

    // 0x140a6445a: add r11, qword ptr [rbp - 0x20]
    r11 = t156;

    // 0x140a6445e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v8945;

    // 0x140a6446c: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v8932;

    // 0x140a64496: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8398;

    // 0x140a644a4: mov rdi, rsi
    rdi = v15223;

    // 0x140a644a7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8379;

    // 0x140a644ef: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8577;

    // 0x140a64518: add rdx, r8
    rdx = v15375;

    // 0x140a6451b: add rax, qword ptr [rbp - 0x200]
    rax = v8788;

    // 0x140a64529: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8212;

    // 0x140a64542: mov rax, qword ptr [rbp - 0x1f8]
    rax = v8958;

    // 0x140a64549: mov r11, qword ptr [rbp - 0x110]
    r11 = v14911;

    // 0x140a64557: imul rdx, r10
    rdx = v15449;

    // 0x140a6458d: mov r9, rcx
    r9 = v15469;

    // 0x140a645a8: mov rdi, rbx
    rdi = v15499;

    // 0x140a645ae: mov rax, rcx
    rax = v15469;

    // 0x140a6461b: sub rbx, rsi
    rbx = v15696;

    // 0x140a6461e: sub rcx, rsi
    rcx = v15704;

    // 0x140a64621: add rdx, rsi
    rdx = v15712;

    // 0x140a64624: mov r10, qword ptr [rbp - 0x40]
    r10 = v13767;

    // 0x140a6462c: sub rcx, rbx
    rcx = v15728;

    // 0x140a6462f: add rdx, rbx
    rdx = v15736;

    // 0x140a64637: add rdx, rcx
    rdx = v15758;

    // 0x140a6463a: mov r11, qword ptr [rbp - 0x70]
    r11 = v8212;

    // 0x140a64660: mov r12, qword ptr [rbp - 0x78]
    r12 = v12968;

    // 0x140a64668: mov rax, rdx
    rax = v15805;

    // 0x140a6466b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8971;

    // 0x140a64678: mov r15, qword ptr [rbp - 0x68]
    r15 = v13028;

    // 0x140a64692: sub rdx, rcx
    rdx = v15805;

    // 0x140a64695: add rax, rdx
    rax = v15837;

    // 0x140a646b6: add rdi, rdx
    rdi = v15877;

    // 0x140a646bd: add r8, rdx
    r8 = v15889;

    // 0x140a646ce: add rax, r9
    rax = v15811;

    // 0x140a646d1: add rax, rcx
    rax = v15907;

    // 0x140a646d4: mov r9, qword ptr [rbp - 0x10]
    r9 = v13168;

    // 0x140a646dc: sub rdi, rsi
    rdi = v15881;

    // 0x140a646df: sub r8, rsi
    r8 = v15893;

    // 0x140a646e2: add rax, rsi
    rax = v15915;

    // 0x140a646ea: sub r8, rdi
    r8 = v15937;

    // 0x140a646ed: add rax, rdi
    rax = v15945;

    // 0x140a646f5: add rax, r8
    rax = v15965;

    // 0x140a646ff: mov rcx, qword ptr [rbp - 0x210]
    rcx = v8984;

    // 0x140a64706: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11485;

    // 0x140a6470a: sub rdx, rcx
    rdx = t157;

    // 0x140a6471b: imul rax, rcx
    rax = t158;

    // 0x140a6471f: sub rax, rdx
    rax = v16014;

    // 0x140a64726: add rax, rdx
    rax = v16008;

    // 0x140a64729: add rcx, rax
    rcx = v15996;

    // 0x140a6472c: mov rdx, rcx
    rdx = v16038;

    // 0x140a6472f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v15112;

    // 0x140a64736: mov rcx, rbx
    rcx = v16048;

    // 0x140a64739: or rcx, r10
    rcx = v15744;

    // 0x140a64743: add rax, rdx
    rax = v16046;

    // 0x140a6474d: mov rax, qword ptr [rbp - 0x90]
    rax = v11149;

    // 0x140a64758: mov r11, qword ptr [rbp - 0x218]
    r11 = v8997;

    // 0x140a6475f: mov rsi, r11
    rsi = v16107;

    // 0x140a64762: and rsi, 0xffffffffffffff00
    rsi = t159;

    // 0x140a6476c: or rcx, rsi
    rcx = t160;

    // 0x140a64779: imul rax, rcx
    rax = t161;

    // 0x140a64787: imul rdx, rcx
    rdx = t162;

    // 0x140a64795: mov r14, qword ptr [rbp - 0x198]
    r14 = v11376;

    // 0x140a6479c: mov r8, r14
    r8 = v16141;

    // 0x140a6479f: xor r8, rdi
    r8 = v16139;

    // 0x140a647a6: mov rcx, r8
    rcx = v16152;

    // 0x140a647ad: mov r9, r8
    r9 = v16152;

    // 0x140a647c4: xor r14, r9
    r14 = v16188;

    // 0x140a647cb: mov rcx, r14
    rcx = v16197;

    // 0x140a647d2: mov r10, r14
    r10 = v16197;

    // 0x140a647f6: add rsi, rdx
    rsi = t163;

    // 0x140a647f9: add rsi, rcx
    rsi = t164;

    // 0x140a647fc: mov r9, rbx
    r9 = v16048;

    // 0x140a647ff: or r9, qword ptr [rbp - 0x28]
    r9 = v15092;

    // 0x140a64803: add rdx, r11
    rdx = t165;

    // 0x140a64806: mov r8, qword ptr [rbp - 0x80]
    r8 = v12620;

    // 0x140a6480a: imul rsi, r8
    rsi = v16273;

    // 0x140a6480e: add rax, rsi
    rax = t166;

    // 0x140a64811: sub rdx, rsi
    rdx = t167;

    // 0x140a64814: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9036;

    // 0x140a6481b: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v11133;

    // 0x140a64839: mov r13, qword ptr [rbp - 0x100]
    r13 = v14674;

    // 0x140a64844: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11465;

    // 0x140a6484b: sub rcx, r13
    rcx = v16361;

    // 0x140a6485b: mov r14, qword ptr [rbp - 0x48]
    r14 = v14620;

    // 0x140a6485f: or r14, r9
    r14 = v16283;

    // 0x140a64862: mov rcx, r9
    rcx = v16283;

    // 0x140a64865: mov r9, r15
    r9 = v15829;

    // 0x140a64868: or r14, r15
    r14 = v15829;

    // 0x140a64879: imul rdi, r8
    rdi = v16411;

    // 0x140a6487d: mov r15, r8
    r15 = v16298;

    // 0x140a64891: sub rdi, rbx
    rdi = v16413;

    // 0x140a648a5: or r9, rcx
    r9 = v16396;

    // 0x140a648a8: or r9, r12
    r9 = v15803;

    // 0x140a648af: add rdx, rax
    rdx = v16304;

    // 0x140a648b2: mov r9, qword ptr [rbp - 0x70]
    r9 = v8212;

    // 0x140a648bd: mov rax, qword ptr [rbp - 0xf8]
    rax = v13233;

    // 0x140a648cb: or rax, qword ptr [rbp - 0xe8]
    rax = v16496;

    // 0x140a648d9: or rax, qword ptr [rbp - 0x30]
    rax = v16510;

    // 0x140a648dd: mov rdx, rax
    rdx = v16517;

    // 0x140a648ea: imul rax, rdx
    rax = v16526;

    // 0x140a6490a: mov rax, qword ptr [rbp - 0x220]
    rax = v9023;

    // 0x140a64911: sub rax, r11
    rax = t168;

    // 0x140a64914: add rax, rsi
    rax = t169;

    // 0x140a64917: mov rsi, r14
    rsi = v16400;

    // 0x140a6491a: or rsi, qword ptr [rbp - 0x50]
    rsi = v14649;

    // 0x140a6491e: or rsi, r12
    rsi = v15803;

    // 0x140a64925: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v11246;

    // 0x140a6492c: add rsi, rdx
    rsi = v16595;

    // 0x140a64936: mov rax, qword ptr [rbp - 0xb8]
    rax = v16334;

    // 0x140a6493d: sub rax, r13
    rax = v16616;

    // 0x140a64940: sub rax, r10
    rax = v16618;

    // 0x140a64947: add r13, rdx
    r13 = v16595;

    // 0x140a6494a: add r13, r10
    r13 = v16407;

    // 0x140a6494d: add r13, rax
    r13 = v16634;

    // 0x140a64957: mov r14, r9
    r14 = v16481;

    // 0x140a64991: add rsi, rcx
    rsi = v16697;

    // 0x140a64994: mov r12, qword ptr [rbp - 0x10]
    r12 = v13168;

    // 0x140a6499c: sub rcx, rsi
    rcx = v16683;

    // 0x140a6499f: add rdx, rcx
    rdx = v16689;

    // 0x140a649a2: add rcx, qword ptr [rbp - 0xd8]
    rcx = v14126;

    // 0x140a649a9: mov r10, qword ptr [rbp - 0x18]
    r10 = v13527;

    // 0x140a649b1: sub rcx, rdx
    rcx = v16729;

    // 0x140a649c1: add rax, qword ptr [rbp - 0x140]
    rax = v8852;

    // 0x140a649c8: add rax, rsi
    rax = v16761;

    // 0x140a649cb: add rax, rdx
    rax = v16769;

    // 0x140a649db: mov r11, qword ptr [rbp - 0x38]
    r11 = v14217;

    // 0x140a649e3: add rcx, r9
    rcx = v16787;

    // 0x140a649f7: imul rax, r15
    rax = v16820;

    // 0x140a649fb: sub rdi, r8
    rdi = v16433;

    // 0x140a64a0f: sub rdi, rcx
    rdi = v16826;

    // 0x140a64a23: sub rdi, rdx
    rdi = v16848;

    // 0x140a64a38: sub rdi, rsi
    rdi = v16870;

    // 0x140a64a53: add rax, rbx
    rax = v16914;

    // 0x140a64a56: add rax, r8
    rax = v16922;

    // 0x140a64a59: add rax, rcx
    rax = v16930;

    // 0x140a64a5c: add rax, rdx
    rax = v16938;

    // 0x140a64a5f: add rax, rsi
    rax = v16946;

    // 0x140a64a62: add rax, r9
    rax = v16954;

    // 0x140a64a79: mov r12, r14
    r12 = v16673;

    // 0x140a64a83: pop rbp
    rbp = v7184;

    // 0x1404124af: mov rsp, r12
    rsp = v16988;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14509;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14868;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7152;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15044;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15155;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15770;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15977;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7176;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16071;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7180;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v16473;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7186;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16542;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16597;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16654;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v17016;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v17094;

    // 0x14038d0c9: pop rax
    rax = v17694;

    // 0x14038d18b: pop rbx
    rbx = v17066;

    // 0x14038d18c: pop rax
    rax = v17741;

    // 0x140ff279d: mov rax, qword ptr [r12]
    rax = v18090;

    // 0x141d848ed: mov rbp, rsp
    rbp = v18183;

    // 0x141d848f7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v17728;

    // 0x141d848ff: mov r10, qword ptr [r12 + 0xf0]
    r10 = v17819;

    // 0x141d84907: mov r11, qword ptr [r12 + 0x198]
    r11 = v18144;

    // 0x141d8493a: mov rcx, rax
    rcx = v18241;

    // 0x141d8494d: imul rsi, r14
    rsi = v18261;

    // 0x141d84961: mov rdi, r10
    rdi = v18207;

    // 0x141d8496b: mov rcx, rdi
    rcx = v18300;

    // 0x141d84972: mov rbx, rdi
    rbx = v18300;

    // 0x141d84986: mov r9, r10
    r9 = v18207;

    // 0x141d84989: mov r13, r10
    r13 = v18207;

    // 0x141d84993: mov rcx, r9
    rcx = v18342;

    // 0x141d8499a: mov r10, r9
    r10 = v18342;

    // 0x141d849cc: mov r8, r13
    r8 = v18333;

    // 0x141d849da: mov rcx, r8
    rcx = v18431;

    // 0x141d849e1: mov r9, r8
    r9 = v18431;

    // 0x141d849f4: mov r10, rcx
    r10 = v18469;

    // 0x141d84a24: mov rdi, r13
    rdi = v18333;

    // 0x141d84a2e: mov rcx, rdi
    rcx = v18540;

    // 0x141d84a35: mov r8, rdi
    r8 = v18540;

    // 0x141d84a60: mov r9, qword ptr [r12 + 8]
    r9 = v17341;

    // 0x141d84a7a: mov r8, rsi
    r8 = v18636;

    // 0x141d84a92: mov rdi, qword ptr [r12 + 0x158]
    rdi = v17068;

    // 0x141d84aa1: lea rcx, [rdi + r9]
    rcx = v18658;

    // 0x141d84aa5: imul rcx, r10
    rcx = v18675;

    // 0x141d84ab7: mov rdi, r9
    rdi = v18658;

    // 0x141d84abd: add rdi, rsi
    rdi = v18683;

    // 0x141d84ac4: add rdi, rcx
    rdi = v18677;

    // 0x141d84ace: add r9, qword ptr [r12 + 0x88]
    r9 = v17036;

    // 0x141d84ada: mov rcx, qword ptr [r12]
    rcx = v18123;

    // 0x141d84ae5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v17349;

    // 0x141d84af1: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17026;

    // 0x141d84afa: mov rcx, qword ptr [r12 + 0x50]
    rcx = v17028;

    // 0x141d84b06: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v17803;

    // 0x141d84b15: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17197;

    // 0x141d84b24: mov rcx, qword ptr [r12 + 0x100]
    rcx = v17052;

    // 0x141d84b33: mov rcx, qword ptr [r12 + 0x108]
    rcx = v17054;

    // 0x141d84b42: mov rcx, qword ptr [r12 + 0x128]
    rcx = v17060;

    // 0x141d84b51: mov rcx, qword ptr [r12 + 0x170]
    rcx = v17193;

    // 0x141d84b77: mov rdx, rax
    rdx = v18241;

    // 0x141d84b8a: imul rdi, r14
    rdi = v18910;

    // 0x141d84c14: mov r14, r11
    r14 = v18209;

    // 0x141d84c28: imul rdi, rax
    rdi = v18957;

    // 0x141d84c54: mov rsi, r15
    rsi = v18205;

    // 0x141d84c6b: mov rdi, rcx
    rdi = v19109;

    // 0x141d84c6e: mov r9, rcx
    r9 = v19109;

    // 0x141d84c78: mov rcx, rdi
    rcx = v19164;

    // 0x141d84c7f: mov r8, rdi
    r8 = v19164;

    // 0x141d84cae: mov rsi, r9
    rsi = v19155;

    // 0x141d84cb1: mov r10, r9
    r10 = v19155;

    // 0x141d84cbb: mov rcx, rsi
    rcx = v19238;

    // 0x141d84cc2: mov rdi, rsi
    rdi = v19238;

    // 0x141d84cd6: mov r9, r8
    r9 = v19221;

    // 0x141d84d01: mov rdi, r10
    rdi = v19229;

    // 0x141d84d0f: mov rcx, rdi
    rcx = v19344;

    // 0x141d84d16: mov r8, rdi
    r8 = v19344;

    // 0x141d84d60: mov rsi, r10
    rsi = v19229;

    // 0x141d84d6a: mov rcx, rsi
    rcx = v19459;

    // 0x141d84d71: mov rdi, rsi
    rdi = v19459;

    // 0x141d84dbe: mov r11, rcx
    r11 = v19567;

    // 0x141d84dc4: sub r11, r12
    r11 = v19571;

    // 0x141d84dc7: imul r11, rax
    r11 = v19579;

    // 0x141d84ddf: mov rcx, r14
    rcx = v19065;

    // 0x141d84e10: mov r8, qword ptr [rbp - 0x58]
    r8 = v18333;

    // 0x141d84e14: mov rsi, r8
    rsi = v19661;

    // 0x141d84e1e: mov rcx, rsi
    rcx = v19672;

    // 0x141d84e25: mov r10, rsi
    r10 = v19672;

    // 0x141d84e54: mov rsi, r8
    rsi = v19661;

    // 0x141d84e5e: mov rcx, rsi
    rcx = v19741;

    // 0x141d84e65: mov rdi, rsi
    rdi = v19741;

    // 0x141d84e79: mov rax, r8
    rax = v19661;

    // 0x141d84e83: mov rcx, rax
    rcx = v19781;

    // 0x141d84e8a: mov rdx, rax
    rdx = v19781;

    // 0x141d84e91: shr rdx, cl
    rdx = v19796;

    // 0x141d84eb3: mov rcx, r8
    rcx = v19841;

    // 0x141d84eba: mov r9, r8
    r9 = v19841;

    // 0x141d84ecb: add r12, r13
    r12 = v19120;

    // 0x141d84ece: mov r15, qword ptr [rbp - 0x110]
    r15 = v18996;

    // 0x141d84ed5: imul r14, r15
    r14 = v19642;

    // 0x141d84f01: mov rsi, rcx
    rsi = v19953;

    // 0x141d84f53: mov r9, rsi
    r9 = v20057;

    // 0x141d84f60: mov r8, qword ptr [rbp - 0x18]
    r8 = v19065;

    // 0x141d84f67: mov rsi, qword ptr [rbp - 0x90]
    rsi = v19591;

    // 0x141d84f7e: imul rax, qword ptr [rbp - 0x10]
    rax = v20089;

    // 0x141d84fa9: mov rcx, rdi
    rcx = v20042;

    // 0x141d84fb2: mov rdi, rcx
    rdi = v20134;

    // 0x141d84fb5: add r13, rdx
    r13 = v20142;

    // 0x141d84fcb: mov r14, qword ptr [rbp - 0x128]
    r14 = v19026;

    // 0x141d84fd2: imul r13, r14
    r13 = v20152;

    // 0x141d84ff0: mov r12, rax
    r12 = v20220;

    // 0x141d84ffd: mov r13, r8
    r13 = v20068;

    // 0x141d85020: imul rdx, r14
    rdx = v20260;

    // 0x141d85024: mov rbx, qword ptr [rbp - 0x68]
    rbx = v18781;

    // 0x141d85028: mov rcx, rbx
    rcx = v20272;

    // 0x141d8502e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v18807;

    // 0x141d8505b: imul rsi, r15
    rsi = v20304;

    // 0x141d85073: mov r11, qword ptr [rbp - 0x58]
    r11 = v18333;

    // 0x141d85077: mov rdx, r11
    rdx = v20363;

    // 0x141d85081: mov rcx, rdx
    rcx = v20374;

    // 0x141d85088: mov rsi, rdx
    rsi = v20374;

    // 0x141d85095: mov rdi, rsi
    rdi = v20403;

    // 0x141d850a2: mov rsi, r11
    rsi = v20363;

    // 0x141d850ac: mov rcx, rsi
    rcx = v20423;

    // 0x141d850b3: mov r11, rsi
    r11 = v20423;

    // 0x141d850d6: mov rcx, r11
    rcx = v20485;

    // 0x141d85102: sub rdx, rax
    rdx = v20530;

    // 0x141d85105: imul rdx, qword ptr [rbp - 0x28]
    rdx = v20532;

    // 0x141d8510a: add rdx, rax
    rdx = v20540;

    // 0x141d85127: mov r8, rbx
    r8 = v20272;

    // 0x141d85131: mov rcx, r8
    rcx = v20581;

    // 0x141d85138: mov rsi, r8
    rsi = v20581;

    // 0x141d8514a: add r11, rdx
    r11 = v20544;

    // 0x141d8515e: mov rdi, rbx
    rdi = v20272;

    // 0x141d85168: mov rcx, rdi
    rcx = v20644;

    // 0x141d8516f: mov r8, rdi
    r8 = v20644;

    // 0x141d85194: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18872;

    // 0x141d851b7: sub rdx, rcx
    rdx = v20725;

    // 0x141d851cf: imul r12, r15
    r12 = v20228;

    // 0x141d851da: mov r12, r15
    r12 = v19889;

    // 0x141d85200: imul rdx, rax
    rdx = v20846;

    // 0x141d85204: mov rdi, rdx
    rdi = v20867;

    // 0x141d8522c: mov r9, rbx
    r9 = v20272;

    // 0x141d85236: mov rcx, r9
    rcx = v20916;

    // 0x141d8523d: mov r10, r9
    r10 = v20916;

    // 0x141d8525e: mov r10, rax
    r10 = v20965;

    // 0x141d85272: mov rax, rbx
    rax = v20272;

    // 0x141d8527c: mov rcx, rax
    rcx = v20996;

    // 0x141d85283: mov r9, rax
    r9 = v20996;

    // 0x141d852c3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v19229;

    // 0x141d852ce: mov rcx, rsi
    rcx = v21104;

    // 0x141d852d5: mov rdx, rsi
    rdx = v21104;

    // 0x141d8530b: mov r15, qword ptr [rbp - 0x58]
    r15 = v18333;

    // 0x141d8530f: mov rbx, r15
    rbx = v21205;

    // 0x141d85319: mov rcx, rbx
    rcx = v21216;

    // 0x141d85320: mov r9, rbx
    r9 = v21216;

    // 0x141d85348: mov r10, r15
    r10 = v21205;

    // 0x141d85352: mov rcx, r10
    rcx = v21277;

    // 0x141d85359: mov rbx, r10
    rbx = v21277;

    // 0x141d85384: mov rbx, r15
    rbx = v21205;

    // 0x141d8538e: mov rcx, rbx
    rcx = v21344;

    // 0x141d85395: mov r14, rbx
    r14 = v21344;

    // 0x141d853bd: mov rax, r12
    rax = v20820;

    // 0x141d853c2: lea r10, [rdi + r8]
    r10 = v20871;

    // 0x141d853dd: imul r12, rsi
    r12 = v21427;

    // 0x141d853f1: mov rsi, r15
    rsi = v21205;

    // 0x141d853f4: mov r14, r15
    r14 = v21205;

    // 0x141d853fe: mov rcx, r14
    rcx = v21474;

    // 0x141d85405: mov r15, r14
    r15 = v21474;

    // 0x141d8540f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v20191;

    // 0x141d85416: mov r13, qword ptr [rbp - 0x130]
    r13 = v20342;

    // 0x141d8541d: mov rdi, qword ptr [rbp - 0x108]
    rdi = v20805;

    // 0x141d8544e: mov rbx, rax
    rbx = v21561;

    // 0x141d8545b: mov r15, rsi
    r15 = v21463;

    // 0x141d85465: mov rcx, r15
    rcx = v21581;

    // 0x141d8546c: mov rax, r15
    rax = v21581;

    // 0x141d85473: shr rax, cl
    rax = v21596;

    // 0x141d85484: mov rcx, rax
    rcx = v21621;

    // 0x141d85491: sub rcx, r8
    rcx = v21649;

    // 0x141d854bb: mov rsi, rbx
    rsi = v21568;

    // 0x141d854c6: add r12, rax
    r12 = v21701;

    // 0x141d854d7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v18617;

    // 0x141d85501: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18709;

    // 0x141d8550e: mov r13, qword ptr [rbp - 0x10]
    r13 = v20854;

    // 0x141d85512: imul rcx, r13
    rcx = v21782;

    // 0x141d85516: add rax, rcx
    rax = v21800;

    // 0x141d85519: mov rdx, qword ptr [rbp - 0x80]
    rdx = v18736;

    // 0x141d8551d: sub rdx, rcx
    rdx = t170;

    // 0x141d85523: mov rbx, qword ptr [rbp - 0x40]
    rbx = v21140;

    // 0x141d8552b: add rax, rdx
    rax = v21804;

    // 0x141d8552e: sub r15, rdx
    r15 = v21822;

    // 0x141d85531: mov r11, qword ptr [rbp - 0x30]
    r11 = v21435;

    // 0x141d85535: or rsi, r11
    rsi = v21852;

    // 0x141d85538: imul r15, rsi
    r15 = v21844;

    // 0x141d8554d: mov r10, qword ptr [rbp - 0x88]
    r10 = v18768;

    // 0x141d85558: mov r14, qword ptr [rbp - 0xd8]
    r14 = v20064;

    // 0x141d8555f: mov rdi, r14
    rdi = v21892;

    // 0x141d85574: add rcx, rax
    rcx = v21888;

    // 0x141d8558f: mov r8, r10
    r8 = v21886;

    // 0x141d85596: add r8, rdx
    r8 = v21916;

    // 0x141d855b4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v18636;

    // 0x141d855bb: or rdi, qword ptr [rbp - 0x28]
    rdi = v18469;

    // 0x141d855c3: add r9, rdx
    r9 = v21947;

    // 0x141d855c6: imul r9, rdi
    r9 = v21975;

    // 0x141d855ca: add rcx, r9
    rcx = v21983;

    // 0x141d855e5: add r8, rdx
    r8 = v21995;

    // 0x141d855e8: add rax, rdx
    rax = v21995;

    // 0x141d855eb: mov rdx, rbx
    rdx = v21830;

    // 0x141d855ee: or rdx, r13
    rdx = v21798;

    // 0x141d855f8: imul r8, rdx
    r8 = v22020;

    // 0x141d85606: add rax, rcx
    rax = v22060;

    // 0x141d85617: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v18794;

    // 0x141d8561e: imul rdx, rbx
    rdx = t171;

    // 0x141d85632: mov rsi, qword ptr [rbp - 0x118]
    rsi = v21045;

    // 0x141d85640: mov r10, qword ptr [rbp - 0xe0]
    r10 = v18086;

    // 0x141d85684: or rax, r11
    rax = v21852;

    // 0x141d85687: mov rsi, r11
    rsi = v21852;

    // 0x141d8568a: imul rax, rbx
    rax = v22092;

    // 0x141d85698: imul r8, rax
    r8 = t172;

    // 0x141d8569c: add r8, rdx
    r8 = t173;

    // 0x141d856a9: imul rdx, rbx
    rdx = t174;

    // 0x141d856ad: imul rax, rdi
    rax = t175;

    // 0x141d856b1: add rax, rdx
    rax = t176;

    // 0x141d856b4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v21568;

    // 0x141d856bc: add rax, r8
    rax = v22242;

    // 0x141d856cd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v18820;

    // 0x141d856d8: mov rcx, r14
    rcx = v21892;

    // 0x141d856db: mov rdi, r14
    rdi = v21892;

    // 0x141d856f0: add r8, rax
    r8 = v22297;

    // 0x141d85701: mov rax, qword ptr [rbp - 0x158]
    rax = v19940;

    // 0x141d8570f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v19973;

    // 0x141d85727: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20735;

    // 0x141d8572b: add rcx, qword ptr [rbp - 0x140]
    rcx = v20686;

    // 0x141d85746: imul r11, qword ptr [rbp - 0x78]
    r11 = v22387;

    // 0x141d85779: add rax, r13
    rax = v22419;

    // 0x141d8577c: mov r12, qword ptr [rbp - 0x28]
    r12 = v18469;

    // 0x141d85780: imul rax, r12
    rax = v22421;

    // 0x141d85784: mov r15, rax
    r15 = v22431;

    // 0x141d8578b: mov rdx, rsi
    rdx = v22230;

    // 0x141d85791: mov rax, qword ptr [rbp - 0x10]
    rax = v20854;

    // 0x141d85798: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v18636;

    // 0x141d8579f: or r12, rcx
    r12 = v22459;

    // 0x141d857a2: mov rsi, r10
    rsi = v22340;

    // 0x141d857a5: or rsi, rbx
    rsi = v22475;

    // 0x141d857ab: mov r10, qword ptr [rbp - 0x40]
    r10 = v21140;

    // 0x141d857af: or rsi, r10
    rsi = v22484;

    // 0x141d857bc: imul r14, rax
    r14 = v22511;

    // 0x141d857c0: mov rsi, rax
    rsi = v22457;

    // 0x141d857ed: mov r15, rcx
    r15 = v22466;

    // 0x141d857f0: sub r13, rax
    r13 = v22558;

    // 0x141d85800: imul rax, rsi
    rax = v22603;

    // 0x141d85823: or r10, r12
    r10 = v22468;

    // 0x141d85830: mov rax, qword ptr [rbp - 0xe8]
    rax = v18820;

    // 0x141d85849: add rsi, r9
    rsi = v22670;

    // 0x141d8584c: add r12, r9
    r12 = v22676;

    // 0x141d8584f: imul rsi, r10
    rsi = v22680;

    // 0x141d85859: mov rcx, rbx
    rcx = v22268;

    // 0x141d85860: add r12, r8
    r12 = v22700;

    // 0x141d85863: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v18086;

    // 0x141d85871: mov rsi, r15
    rsi = v22591;

    // 0x141d85874: mov rax, qword ptr [rbp - 0x58]
    rax = v18333;

    // 0x141d85898: add r8, rax
    r8 = v22745;

    // 0x141d858a9: add rsi, r9
    rsi = v22773;

    // 0x141d858ac: mov rbx, qword ptr [rbp - 0x88]
    rbx = v22038;

    // 0x141d858b3: imul rsi, rbx
    rsi = v22777;

    // 0x141d858de: imul rax, rdx
    rax = v22823;

    // 0x141d858ec: add rsi, r12
    rsi = v22851;

    // 0x141d85907: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v20064;

    // 0x141d85912: mov rax, qword ptr [rbp - 0x90]
    rax = v20485;

    // 0x141d85919: sub rax, r9
    rax = v22898;

    // 0x141d8592d: mov rax, qword ptr [rbp - 0x178]
    rax = v18833;

    // 0x141d85946: add rsi, rax
    rsi = v22922;

    // 0x141d85953: imul r12, rax
    r12 = t177;

    // 0x141d85965: add r12, rax
    r12 = v22944;

    // 0x141d85968: imul r12, rbx
    r12 = v22954;

    // 0x141d8596c: add rsi, r12
    rsi = t178;

    // 0x141d8596f: sub rax, r12
    rax = t179;

    // 0x141d85972: mov r15, qword ptr [rbp - 0x80]
    r15 = v21854;

    // 0x141d85976: imul rax, r15
    rax = v22974;

    // 0x141d8597a: add rax, rsi
    rax = t180;

    // 0x141d8598e: imul rax, qword ptr [rbp - 0xa8]
    rax = v23007;

    // 0x141d859b2: mov rbx, rdi
    rbx = v22730;

    // 0x141d859bf: mov rcx, rdx
    rcx = v22892;

    // 0x141d859d0: mov rdi, qword ptr [rbp - 0x188]
    rdi = v18859;

    // 0x141d859ed: add r12, rax
    r12 = v23052;

    // 0x141d85a0c: add rax, rdx
    rax = v23076;

    // 0x141d85a0f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21568;

    // 0x141d85a13: or r10, rcx
    r10 = v22659;

    // 0x141d85a1a: add r10, r12
    r10 = v23066;

    // 0x141d85a30: or rax, rcx
    rax = v23094;

    // 0x141d85a33: mov r10, rcx
    r10 = v23094;

    // 0x141d85a4e: add rax, rcx
    rax = v23159;

    // 0x141d85a60: mov rax, qword ptr [rbp - 0x168]
    rax = v20750;

    // 0x141d85a74: mov rdx, qword ptr [rbp - 0x60]
    rdx = v22543;

    // 0x141d85a78: sub rax, rdx
    rax = v23202;

    // 0x141d85a7b: imul rax, r15
    rax = v23212;

    // 0x141d85a7f: mov rcx, rax
    rcx = v23220;

    // 0x141d85a89: add r11, rdx
    r11 = v23234;

    // 0x141d85aa3: add r8, r9
    r8 = v22894;

    // 0x141d85ab0: sub rax, r8
    rax = v23287;

    // 0x141d85ab3: imul rax, qword ptr [rbp - 0x10]
    rax = v23289;

    // 0x141d85ab8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v21621;

    // 0x141d85abc: sub rdx, r8
    rdx = v23301;

    // 0x141d85abf: lea rcx, [r8 + rax]
    rcx = v23297;

    // 0x141d85ad3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21435;

    // 0x141d85ad7: imul rax, rdi
    rax = v23323;

    // 0x141d85ade: mov r8, rdx
    r8 = v23337;

    // 0x141d85b09: add rax, rdx
    rax = v23375;

    // 0x141d85b13: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v22644;

    // 0x141d85b1a: sub r13, rdx
    r13 = v22626;

    // 0x141d85b2a: imul rax, rdi
    rax = v23418;

    // 0x141d85b42: add rsi, qword ptr [rbp - 0xb8]
    rsi = v18807;

    // 0x141d85b4d: add rsi, qword ptr [rbp - 0x28]
    rsi = v23460;

    // 0x141d85b55: add rsi, rdx
    rsi = v23476;

    // 0x141d85b5b: add rsi, rcx
    rsi = v23492;

    // 0x141d85b6f: mov r12, rbx
    r12 = v23038;

    // 0x141d85b79: pop rbp
    rbp = v17058;

    // 0x140ed3250: mov rbp, rsp
    rbp = v23541;

    // 0x140ed325a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v17728;

    // 0x140ed3262: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v22722;

    // 0x140ed3271: mov r8, qword ptr [r12 + 0x198]
    r8 = v23387;

    // 0x140ed32a4: mov rax, rcx
    rax = v23619;

    // 0x140ed32a7: mov r9, rcx
    r9 = v23619;

    // 0x140ed32c8: mov rsi, rdi
    rsi = v23563;

    // 0x140ed32d2: add r10, rcx
    r10 = v23666;

    // 0x140ed32ef: mov r15, rcx
    r15 = v23734;

    // 0x140ed331e: mov rax, rcx
    rax = v23749;

    // 0x140ed3324: mov r13, rax
    r13 = v23799;

    // 0x140ed338b: mov r10, rsi
    r10 = v23965;

    // 0x140ed3395: mov rcx, r10
    rcx = v23978;

    // 0x140ed339c: mov r8, r10
    r8 = v23978;

    // 0x140ed33b0: mov rbx, rsi
    rbx = v23965;

    // 0x140ed33ba: mov rcx, rbx
    rcx = v24018;

    // 0x140ed33c1: mov rdi, rbx
    rdi = v24018;

    // 0x140ed33f3: mov r10, rsi
    r10 = v23965;

    // 0x140ed33fd: mov rcx, r10
    rcx = v24096;

    // 0x140ed3404: mov r11, r10
    r11 = v24096;

    // 0x140ed3439: mov rcx, rsi
    rcx = v24168;

    // 0x140ed3440: mov r10, rsi
    r10 = v24168;

    // 0x140ed347a: add r14, r13
    r14 = v23807;

    // 0x140ed348c: mov rax, qword ptr [r12 + 0x30]
    rax = v22080;

    // 0x140ed34a7: mov rcx, qword ptr [r12 + 8]
    rcx = v21876;

    // 0x140ed35c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v23578;

    // 0x140ed365a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v24811;

    // 0x140ed38c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v23799;

    // 0x140ed38ca: add rax, r13
    rax = v26059;

    // 0x140ed38cd: mov r12, qword ptr [rbp - 0x20]
    r12 = v23734;

    // 0x140ed38d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v23526;

    // 0x140ed38d9: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v22863;

    // 0x140ed38e9: mov r15, qword ptr [rbp - 8]
    r15 = v23824;

    // 0x140ed38f4: mov rdi, rcx
    rdi = v26077;

    // 0x140ed38f7: mov r10, rcx
    r10 = v26077;

    // 0x140ed392a: mov rdi, r10
    rdi = v26103;

    // 0x140ed393a: mov r10, qword ptr [r14]
    r10 = v21726;

    // 0x140ed3941: mov r10, qword ptr [r14 + 0xc0]
    r10 = v17803;

    // 0x140ed394f: mov r10, qword ptr [r14 + 0x150]
    r10 = v17816;

    // 0x140ed395d: mov r10, qword ptr [r14 + 0x158]
    r10 = v23169;

    // 0x140ed3972: mov rbx, qword ptr [rbp - 0x70]
    rbx = v23687;

    // 0x140ed3976: mov rsi, qword ptr [rsi + rbx]
    rsi = v19711;

    // 0x140ed39ad: add r11, r13
    r11 = v26059;

    // 0x140ed39dc: mov r14, qword ptr [rbp - 0xa8]
    r14 = v24281;

    // 0x140ed3a85: mov rcx, qword ptr [rbp - 0x50]
    rcx = v26281;

    // 0x140ed3aa2: mov r8, rcx
    r8 = v26728;

    // 0x140ed3aa5: mov r10, rcx
    r10 = v26728;

    // 0x140ed3ab2: mov r13, rsi
    r13 = v26741;

    // 0x140ed3b18: or rax, rdx
    rax = v26941;

    // 0x140ed3b25: mov r15, qword ptr [rbp - 0x40]
    r15 = v23578;

    // 0x140ed3b2c: mov r14, qword ptr [rbp - 0x38]
    r14 = v23760;

    // 0x140ed3b40: mov rdx, r12
    rdx = v26445;

    // 0x140ed3b46: mov rbx, qword ptr [rbp - 0x18]
    rbx = v23606;

    // 0x140ed3b4e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v24256;

    // 0x140ed3b5a: lea r10, [rcx + r11]
    r10 = v27008;

    // 0x140ed3b61: add rax, rdx
    rax = v26948;

    // 0x140ed3b64: sub r10, rdx
    r10 = v27012;

    // 0x140ed3b67: mov r9, qword ptr [rbp - 0x20]
    r9 = v23734;

    // 0x140ed3b77: mov r8, qword ptr [rbp - 0x10]
    r8 = v23799;

    // 0x140ed3b7b: add rcx, r8
    rcx = v27055;

    // 0x140ed3bcb: mov r12, r14
    r12 = v26966;

    // 0x140ed3be8: mov r14, r15
    r14 = v26957;

    // 0x140ed3bf8: mov r10, qword ptr [rbp - 0x30]
    r10 = v23625;

    // 0x140ed3c03: mov r15, r10
    r15 = v27222;

    // 0x140ed3c0d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v23563;

    // 0x140ed3c17: sub rdx, r15
    rdx = v27242;

    // 0x140ed3c1a: add rdx, rcx
    rdx = v27250;

    // 0x140ed3c20: add rax, r15
    rax = v27266;

    // 0x140ed3c27: add rax, rdx
    rax = v27274;

    // 0x140ed3c34: mov rcx, qword ptr [rcx + rax]
    rcx = v21505;

    // 0x140ed3c59: add rdx, r8
    rdx = v27055;

    // 0x140ed3c67: mov rax, rcx
    rax = v27296;

    // 0x140ed3c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v26741;

    // 0x140ed3c7f: mov rdx, rax
    rdx = v27352;

    // 0x140ed3c82: mov r10, rax
    r10 = v27352;

    // 0x140ed3ca8: mov rdx, r10
    rdx = v27376;

    // 0x140ed3d15: mov r14, rdx
    r14 = v27607;

    // 0x140ed3d21: mov rsi, rdx
    rsi = v27607;

    // 0x140ed3d34: mov rcx, rdx
    rcx = v27607;

    // 0x140ed3d41: mov r8, rdx
    r8 = v27607;

    // 0x140ed3d96: mov r13, qword ptr [rbp - 0x70]
    r13 = v27042;

    // 0x140ed3de3: mov r9, qword ptr [rbp - 8]
    r9 = v27549;

    // 0x140ed3df6: mov r11, qword ptr [rbp - 0x10]
    r11 = v27586;

    // 0x140ed3e03: add r11, rax
    r11 = v28003;

    // 0x140ed3e09: sub r11, rbx
    r11 = v28013;

    // 0x140ed3e4b: mov r10, rdx
    r10 = v27607;

    // 0x140ed3e65: mov r9, rdx
    r9 = v27607;

    // 0x140ed3f61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v27337;

    // 0x140ed3f8a: mov r14, qword ptr [rbp - 0x40]
    r14 = v23578;

    // 0x140ed3fb1: mov rdi, rcx
    rdi = v28694;

    // 0x140ed3fb4: mov r8, rcx
    r8 = v28694;

    // 0x140ed3fb7: xor rdi, rsi
    rdi = v28698;

    // 0x140ed3fbe: mov rcx, rdi
    rcx = v28711;

    // 0x140ed3fc5: mov rdx, rdi
    rdx = v28711;

    // 0x140ed3fed: mov rdi, r8
    rdi = v28702;

    // 0x140ed3ff0: xor rdi, rsi
    rdi = v28761;

    // 0x140ed3ff7: mov rcx, rdi
    rcx = v28772;

    // 0x140ed3ffe: mov rax, rdi
    rax = v28772;

    // 0x140ed4029: mov rdi, r8
    rdi = v28702;

    // 0x140ed402c: mov r9, r8
    r9 = v28702;

    // 0x140ed402f: xor rdi, rdx
    rdi = v28828;

    // 0x140ed4036: mov rcx, rdi
    rcx = v28841;

    // 0x140ed403d: mov r8, rdi
    r8 = v28841;

    // 0x140ed4044: shr r8, cl
    r8 = v28856;

    // 0x140ed4070: mov rdi, r9
    rdi = v28832;

    // 0x140ed4073: mov r11, r9
    r11 = v28832;

    // 0x140ed407d: xor rdi, rsi
    rdi = v28913;

    // 0x140ed4084: mov rcx, rdi
    rcx = v28937;

    // 0x140ed408b: mov r8, rdi
    r8 = v28937;

    // 0x140ed40b6: mov rbx, rcx
    rbx = v28998;

    // 0x140ed40d0: mov r13, qword ptr [rbp - 0x50]
    r13 = v26281;

    // 0x140ed40d4: mov r8, r13
    r8 = v29018;

    // 0x140ed40de: mov rcx, r8
    rcx = v29029;

    // 0x140ed40e5: mov rsi, r8
    rsi = v29029;

    // 0x140ed4114: mov rdi, r13
    rdi = v29018;

    // 0x140ed411e: mov rcx, rdi
    rcx = v29101;

    // 0x140ed4125: mov r8, rdi
    r8 = v29101;

    // 0x140ed4150: mov r9, r13
    r9 = v29018;

    // 0x140ed415a: mov rcx, r9
    rcx = v29169;

    // 0x140ed4161: mov rdi, r9
    rdi = v29169;

    // 0x140ed417f: mov r9, r13
    r9 = v29018;

    // 0x140ed4189: mov rcx, r9
    rcx = v29227;

    // 0x140ed4190: mov r10, r9
    r10 = v29227;

    // 0x140ed4197: shr r10, cl
    r10 = v29242;

    // 0x140ed41de: sub rdi, r15
    rdi = v29322;

    // 0x140ed41e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v23606;

    // 0x140ed4203: mov r10, r13
    r10 = v29018;

    // 0x140ed420d: mov rcx, r10
    rcx = v29382;

    // 0x140ed4214: mov r9, r10
    r9 = v29382;

    // 0x140ed4246: mov r8, r11
    r8 = v28917;

    // 0x140ed4249: xor r8, rsi
    r8 = v29448;

    // 0x140ed4250: mov rcx, r8
    rcx = v29459;

    // 0x140ed4257: mov r9, r8
    r9 = v29459;

    // 0x140ed427a: mov rax, r9
    rax = v29517;

    // 0x140ed427d: sub rax, rdx
    rax = v29539;

    // 0x140ed4291: add r11, rdx
    r11 = v29535;

    // 0x140ed429e: mov rax, qword ptr [rbp - 0x58]
    rax = v26077;

    // 0x140ed42a2: mov r8, rax
    r8 = v29573;

    // 0x140ed42ac: mov rcx, r8
    rcx = v29584;

    // 0x140ed42b3: mov rdx, r8
    rdx = v29584;

    // 0x140ed42c7: mov r10, rax
    r10 = v29573;

    // 0x140ed42ca: mov rdi, rax
    rdi = v29573;

    // 0x140ed42d4: mov rcx, r10
    rcx = v29626;

    // 0x140ed42db: mov rax, r10
    rax = v29626;

    // 0x140ed430d: mov r8, rdi
    r8 = v29617;

    // 0x140ed4310: mov rbx, rdi
    rbx = v29617;

    // 0x140ed431a: mov rcx, r8
    rcx = v29706;

    // 0x140ed4321: mov r9, r8
    r9 = v29706;

    // 0x140ed4342: mov r10, r14
    r10 = v28668;

    // 0x140ed4348: mov rdi, r15
    rdi = v29338;

    // 0x140ed435e: sub r8, r11
    r8 = v29786;

    // 0x140ed4365: mov r14, r8
    r14 = v29796;

    // 0x140ed4378: mov r8, rbx
    r8 = v29697;

    // 0x140ed4382: mov rcx, r8
    rcx = v29822;

    // 0x140ed4389: mov r9, r8
    r9 = v29822;

    // 0x140ed439a: mov rsi, r15
    rsi = v29338;

    // 0x140ed43b5: mov rdi, rdx
    rdi = v29895;

    // 0x140ed43c6: mov r8, rbx
    r8 = v29697;

    // 0x140ed43d0: mov rcx, r8
    rcx = v29912;

    // 0x140ed43d7: mov r9, r8
    r9 = v29912;

    // 0x140ed43fb: mov rax, r9
    rax = v29970;

    // 0x140ed43fe: sub rax, r11
    rax = v29988;

    // 0x140ed4408: sub rax, r14
    rax = v29990;

    // 0x140ed4418: mov rdx, rcx
    rdx = v30019;

    // 0x140ed441e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v23734;

    // 0x140ed4424: mov rsi, qword ptr [rbp - 0x28]
    rsi = v24256;

    // 0x140ed4436: mov rcx, qword ptr [rbp - 0x78]
    rcx = v26225;

    // 0x140ed443a: lea r9, [r11 + rcx]
    r9 = v30064;

    // 0x140ed4442: add r9, rcx
    r9 = v30066;

    // 0x140ed4445: add rcx, r11
    rcx = v29563;

    // 0x140ed4452: sub r8, rcx
    r8 = v30086;

    // 0x140ed4460: add rcx, r8
    rcx = v30109;

    // 0x140ed446d: sub rbx, rcx
    rbx = v30121;

    // 0x140ed447a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v27352;

    // 0x140ed447e: mov r13, rdx
    r13 = v30133;

    // 0x140ed4488: mov rcx, r13
    rcx = v30144;

    // 0x140ed448f: mov r10, r13
    r10 = v30144;

    // 0x140ed44a3: mov rax, rdx
    rax = v30133;

    // 0x140ed44a6: mov rdi, rdx
    rdi = v30133;

    // 0x140ed44b0: mov rcx, rax
    rcx = v30186;

    // 0x140ed44b7: mov rdx, rax
    rdx = v30186;

    // 0x140ed44cf: add r9, r8
    r9 = v30070;

    // 0x140ed44de: add r9, rbx
    r9 = v30237;

    // 0x140ed44ff: mov r10, rdi
    r10 = v30177;

    // 0x140ed4509: mov rcx, r10
    rcx = v30302;

    // 0x140ed4510: mov r14, r10
    r14 = v30302;

    // 0x140ed451a: mov rcx, qword ptr [rbp - 8]
    rcx = v27549;

    // 0x140ed451e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v27982;

    // 0x140ed4525: add rcx, rsi
    rcx = v30331;

    // 0x140ed4528: mov rsi, qword ptr [rbp - 0x10]
    rsi = v28029;

    // 0x140ed4555: mov r14, rdi
    r14 = v30177;

    // 0x140ed455f: mov rcx, r14
    rcx = v30393;

    // 0x140ed4566: mov r15, r14
    r15 = v30393;

    // 0x140ed4597: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v24357;

    // 0x140ed459e: mov rax, rsi
    rax = v30461;

    // 0x140ed45a8: mov rcx, rax
    rcx = v30472;

    // 0x140ed45af: mov r15, rax
    r15 = v30472;

    // 0x140ed45c6: mov r14, rsi
    r14 = v30461;

    // 0x140ed45d0: mov rcx, r14
    rcx = v30519;

    // 0x140ed45d7: mov r13, r14
    r13 = v30519;

    // 0x140ed45f9: mov r14, rsi
    r14 = v30461;

    // 0x140ed4603: mov rcx, r14
    rcx = v30581;

    // 0x140ed460a: mov r12, r14
    r12 = v30581;

    // 0x140ed464c: mov rcx, rsi
    rcx = v30662;

    // 0x140ed4653: mov r12, rsi
    r12 = v30662;

    // 0x140ed465a: shr r12, cl
    r12 = v30677;

    // 0x140ed467a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v30245;

    // 0x140ed4697: mov r10, qword ptr [rbp - 0x30]
    r10 = v27352;

    // 0x140ed46a2: mov rcx, r10
    rcx = v30772;

    // 0x140ed46a9: mov r14, r10
    r14 = v30772;

    // 0x140ed46c1: mov rax, r14
    rax = v30812;

    // 0x140ed46c4: sub rax, r11
    rax = v30830;

    // 0x140ed46c7: sub rax, qword ptr [rbp - 0xd8]
    rax = v30832;

    // 0x140ed46ce: sub rax, qword ptr [rbp - 0xe0]
    rax = v30840;

    // 0x140ed46d5: sub rax, r8
    rax = v30848;

    // 0x140ed46d8: sub rax, rbx
    rax = v30856;

    // 0x140ed46ec: add rcx, r9
    rcx = v30262;

    // 0x140ed46ef: mov r14, rcx
    r14 = v30886;

    // 0x140ed46f9: mov rdx, rsi
    rdx = v30727;

    // 0x140ed46fc: mov r12, rsi
    r12 = v30727;

    // 0x140ed46ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v30096;

    // 0x140ed4703: or rdx, rcx
    rdx = v30911;

    // 0x140ed4706: or rdx, rdi
    rdx = v30754;

    // 0x140ed470d: mov r15, rdi
    r15 = v30754;

    // 0x140ed471a: mov rax, qword ptr [rbp - 0x140]
    rax = v24335;

    // 0x140ed4729: add r9, rax
    r9 = v30942;

    // 0x140ed472c: mov rdx, rcx
    rdx = v30911;

    // 0x140ed472f: mov r13, rcx
    r13 = v30911;

    // 0x140ed4732: mov rsi, qword ptr [rbp - 0x148]
    rsi = v24307;

    // 0x140ed4759: add rax, rsi
    rax = v30964;

    // 0x140ed475c: sub rcx, rsi
    rcx = v30978;

    // 0x140ed475f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v26584;

    // 0x140ed4777: mov r10, qword ptr [rbp - 0x130]
    r10 = v26625;

    // 0x140ed4788: mov r11, rdi
    r11 = v31029;

    // 0x140ed479a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v29292;

    // 0x140ed47a1: add rdi, r8
    rdi = v31074;

    // 0x140ed47a4: mov r8, rsi
    r8 = v31066;

    // 0x140ed47ae: mov r8, r10
    r8 = v31095;

    // 0x140ed47b9: mov r10, qword ptr [rbp - 0xf8]
    r10 = v29060;

    // 0x140ed47c0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v29340;

    // 0x140ed47cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v23526;

    // 0x140ed47d8: mov r9, rdx
    r9 = v31144;

    // 0x140ed47e9: mov rsi, r8
    rsi = v31102;

    // 0x140ed47f6: or rsi, rdx
    rsi = v31182;

    // 0x140ed4807: mov rdi, rsi
    rdi = v31198;

    // 0x140ed4818: add rdx, rcx
    rdx = v31207;

    // 0x140ed481b: add rsi, rcx
    rsi = v31215;

    // 0x140ed4822: add rax, rdx
    rax = v31235;

    // 0x140ed4825: sub rsi, rdx
    rsi = v31227;

    // 0x140ed4830: add rsi, rax
    rsi = v31239;

    // 0x140ed4837: mov r14, r9
    r14 = v31168;

    // 0x140ed483a: mov rax, r13
    rax = v30962;

    // 0x140ed483d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v23565;

    // 0x140ed4864: add r9, rcx
    r9 = v31293;

    // 0x140ed4886: mov r10, qword ptr [rbp - 0x30]
    r10 = v27352;

    // 0x140ed488a: mov rdi, r10
    rdi = v31335;

    // 0x140ed4894: mov rcx, rdi
    rcx = v31346;

    // 0x140ed489b: mov r8, rdi
    r8 = v31346;

    // 0x140ed48b5: mov r8, r10
    r8 = v31335;

    // 0x140ed48bf: mov rcx, r8
    rcx = v31397;

    // 0x140ed48c2: mov r10, r8
    r10 = v31397;

    // 0x140ed48df: mov rax, qword ptr [rbp - 0x70]
    rax = v27042;

    // 0x140ed48f8: add r9, rdx
    r9 = v31311;

    // 0x140ed4921: mov r8, qword ptr [rbp - 0x40]
    r8 = v23578;

    // 0x140ed492e: mov r10, qword ptr [rbp - 0x98]
    r10 = v28185;

    // 0x140ed494a: sub rsi, rdx
    rsi = v31319;

    // 0x140ed498d: add rsi, r9
    rsi = v31490;

    // 0x140ed49b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v23563;

    // 0x140ed49e5: add r11, rax
    r11 = v31754;

    // 0x140ed49e8: sub r12, rax
    r12 = v31760;

    // 0x140ed4a06: mov r13, qword ptr [rbp - 0x120]
    r13 = v29005;

    // 0x140ed4a1b: sub r9, rax
    r9 = v31844;

    // 0x140ed4a1e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v29768;

    // 0x140ed4a29: add r9, rax
    r9 = v31840;

    // 0x140ed4a2c: mov rax, qword ptr [rbp - 0x110]
    rax = v29970;

    // 0x140ed4a33: sub rax, r9
    rax = v31868;

    // 0x140ed4a43: mov rbx, qword ptr [rbp - 0x108]
    rbx = v29941;

    // 0x140ed4a4e: or rbx, rcx
    rbx = v31854;

    // 0x140ed4a5b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v28832;

    // 0x140ed4a62: mov rdx, rdi
    rdx = v31903;

    // 0x140ed4a65: xor rdx, rax
    rdx = v31901;

    // 0x140ed4a6c: mov rcx, rdx
    rcx = v31914;

    // 0x140ed4a73: mov rsi, rdx
    rsi = v31914;

    // 0x140ed4a8a: xor rdi, rdx
    rdi = v31950;

    // 0x140ed4a91: mov rcx, rdi
    rcx = v31959;

    // 0x140ed4a98: mov r10, rdi
    r10 = v31959;

    // 0x140ed4abd: mov r15, qword ptr [rbp - 0x60]
    r15 = v26264;

    // 0x140ed4ad9: add rdx, rsi
    rdx = v32027;

    // 0x140ed4afb: add rsi, rax
    rsi = v32047;

    // 0x140ed4afe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v29488;

    // 0x140ed4b06: sub rsi, rdx
    rsi = v32057;

    // 0x140ed4b16: mov rax, r13
    rax = v31838;

    // 0x140ed4b1d: add rdi, rdx
    rdi = v32067;

    // 0x140ed4b3f: add r10, r13
    r10 = v32121;

    // 0x140ed4b50: sub rsi, rdi
    rsi = v32135;

    // 0x140ed4b61: add rcx, rsi
    rcx = v32137;

    // 0x140ed4b6c: sub r13, r10
    r13 = v32117;

    // 0x140ed4b79: add rsi, r13
    rsi = v32182;

    // 0x140ed4b80: mov rdx, qword ptr [rbp - 0x28]
    rdx = v30096;

    // 0x140ed4b84: or rbx, rdx
    rbx = v32196;

    // 0x140ed4b87: mov rax, qword ptr [rbp - 0x58]
    rax = v26077;

    // 0x140ed4b8e: sub rax, r14
    rax = v32207;

    // 0x140ed4b95: mov rbx, qword ptr [rbp - 0x30]
    rbx = v31679;

    // 0x140ed4b9c: sub rbx, r14
    rbx = v32229;

    // 0x140ed4b9f: sub rbx, rax
    rbx = v32237;

    // 0x140ed4ba2: mov r15, rbx
    r15 = v32245;

    // 0x140ed4bc7: add r11, r14
    r11 = v31802;

    // 0x140ed4bca: sub r15, r14
    r15 = v32271;

    // 0x140ed4bcd: add r11, rax
    r11 = v32279;

    // 0x140ed4bd0: sub r15, rax
    r15 = v32287;

    // 0x140ed4bd3: mov r14, qword ptr [rbp - 0x20]
    r14 = v30245;

    // 0x140ed4bdb: add r11, rbx
    r11 = v32295;

    // 0x140ed4bde: sub r15, rbx
    r15 = v32303;

    // 0x140ed4be6: add r15, r11
    r15 = v32317;

    // 0x140ed4be9: mov rax, qword ptr [rbp - 0x80]
    rax = v23526;

    // 0x140ed4bf4: add r8, r9
    r8 = v31860;

    // 0x140ed4c01: sub r11, r8
    r11 = v32366;

    // 0x140ed4c12: sub rbx, r8
    rbx = v32380;

    // 0x140ed4c15: sub rbx, r11
    rbx = v32382;

    // 0x140ed4c18: sub r13, rsi
    r13 = v32174;

    // 0x140ed4c25: add r12, r13
    r12 = v32406;

    // 0x140ed4c30: sub r13, r12
    r13 = v32398;

    // 0x140ed4c3d: add r9, r13
    r9 = v32432;

    // 0x140ed4c44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v26251;

    // 0x140ed4c5d: add r15, rdx
    r15 = v32446;

    // 0x140ed4c7c: add rdx, rax
    rdx = v32468;

    // 0x140ed4c7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v30938;

    // 0x140ed4c87: add rdx, r15
    rdx = v32458;

    // 0x140ed4c8a: mov r15, qword ptr [rbp - 0x80]
    r15 = v23526;

    // 0x140ed4c95: mov rax, qword ptr [rbp - 0x40]
    rax = v32159;

    // 0x140ed4c99: sub rcx, rax
    rcx = v32151;

    // 0x140ed4ca1: add rdi, qword ptr [rbp - 0x60]
    rdi = v26264;

    // 0x140ed4ca5: add rdi, rax
    rdi = v32513;

    // 0x140ed4cb2: add rax, rdi
    rax = v32543;

    // 0x140ed4cb5: add rax, rcx
    rax = v32545;

    // 0x140ed4cbf: mov rax, qword ptr [rbp - 0x10]
    rax = v30812;

    // 0x140ed4cc3: sub rax, r8
    rax = v32572;

    // 0x140ed4cc6: sub rax, r11
    rax = v32574;

    // 0x140ed4cc9: sub rax, rbx
    rax = v32582;

    // 0x140ed4ccc: mov rcx, rax
    rcx = v32590;

    // 0x140ed4cdc: add r8, qword ptr [rbp - 0x78]
    r8 = v26225;

    // 0x140ed4ce0: add r8, r11
    r8 = v32610;

    // 0x140ed4ce3: add r8, rbx
    r8 = v32618;

    // 0x140ed4cf7: add rcx, rax
    rcx = v32636;

    // 0x140ed4d10: add rax, qword ptr [rbp - 0xc0]
    rax = v26238;

    // 0x140ed4d17: sub r13, r9
    r13 = v32424;

    // 0x140ed4d24: add rcx, r13
    rcx = v32689;

    // 0x140ed4d2b: add r10, rax
    r10 = v32673;

    // 0x140ed4d2e: add r10, rsi
    r10 = v32703;

    // 0x140ed4d31: add r10, r12
    r10 = v32711;

    // 0x140ed4d34: add r10, r9
    r10 = v32719;

    // 0x140ed4d37: add r10, rcx
    r10 = v32727;

    // 0x140ed4d4e: mov r12, r15
    r12 = v32500;

    // 0x140ed4d58: pop rbp
    rbp = v23536;

    // 0x140ed3250: mov rbp, rsp
    rbp = v32776;

    // 0x140ed325a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v17728;

    // 0x140ed3262: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v31719;

    // 0x140ed3271: mov r8, qword ptr [r12 + 0x198]
    r8 = v32648;

    // 0x140ed32a4: mov rax, rcx
    rax = v32854;

    // 0x140ed32a7: mov r9, rcx
    r9 = v32854;

    // 0x140ed32c8: mov rsi, rdi
    rsi = v32798;

    // 0x140ed32d2: add r10, rcx
    r10 = v32901;

    // 0x140ed32ef: mov r15, rcx
    r15 = v32969;

    // 0x140ed331e: mov rax, rcx
    rax = v32984;

    // 0x140ed3324: mov r13, rax
    r13 = v33034;

    // 0x140ed338b: mov r10, rsi
    r10 = v33200;

    // 0x140ed3395: mov rcx, r10
    rcx = v33213;

    // 0x140ed339c: mov r8, r10
    r8 = v33213;

    // 0x140ed33b0: mov rbx, rsi
    rbx = v33200;

    // 0x140ed33ba: mov rcx, rbx
    rcx = v33253;

    // 0x140ed33c1: mov rdi, rbx
    rdi = v33253;

    // 0x140ed33f3: mov r10, rsi
    r10 = v33200;

    // 0x140ed33fd: mov rcx, r10
    rcx = v33331;

    // 0x140ed3404: mov r11, r10
    r11 = v33331;

    // 0x140ed3439: mov rcx, rsi
    rcx = v33403;

    // 0x140ed3440: mov r10, rsi
    r10 = v33403;

    // 0x140ed347a: add r14, r13
    r14 = v33042;

    // 0x140ed348c: mov rax, qword ptr [r12 + 0x30]
    rax = v31270;

    // 0x140ed34a7: mov rcx, qword ptr [r12 + 8]
    rcx = v30952;

    // 0x140ed35c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v32813;

    // 0x140ed365a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v34046;

    // 0x140ed38c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v33034;

    // 0x140ed38ca: add rax, r13
    rax = v35294;

    // 0x140ed38cd: mov r12, qword ptr [rbp - 0x20]
    r12 = v32969;

    // 0x140ed38d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v32761;

    // 0x140ed38d9: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v32337;

    // 0x140ed38e9: mov r15, qword ptr [rbp - 8]
    r15 = v33059;

    // 0x140ed38f4: mov rdi, rcx
    rdi = v35312;

    // 0x140ed38f7: mov r10, rcx
    r10 = v35312;

    // 0x140ed392a: mov rdi, r10
    rdi = v35338;

    // 0x140ed393a: mov r10, qword ptr [r14]
    r10 = v30894;

    // 0x140ed3941: mov r10, qword ptr [r14 + 0xc0]
    r10 = v17803;

    // 0x140ed394f: mov r10, qword ptr [r14 + 0x150]
    r10 = v32492;

    // 0x140ed395d: mov r10, qword ptr [r14 + 0x158]
    r10 = v32553;

    // 0x140ed3972: mov rbx, qword ptr [rbp - 0x70]
    rbx = v32922;

    // 0x140ed3976: mov rsi, qword ptr [rsi + rbx]
    rsi = v19711;

    // 0x140ed39ad: add r11, r13
    r11 = v35294;

    // 0x140ed39dc: mov r14, qword ptr [rbp - 0xa8]
    r14 = v33516;

    // 0x140ed3a85: mov rcx, qword ptr [rbp - 0x50]
    rcx = v35516;

    // 0x140ed3aa2: mov r8, rcx
    r8 = v35963;

    // 0x140ed3aa5: mov r10, rcx
    r10 = v35963;

    // 0x140ed3ab2: mov r13, rsi
    r13 = v35976;

    // 0x140ed3b18: or rax, rdx
    rax = v36176;

    // 0x140ed3b25: mov r15, qword ptr [rbp - 0x40]
    r15 = v32813;

    // 0x140ed3b2c: mov r14, qword ptr [rbp - 0x38]
    r14 = v32995;

    // 0x140ed3b40: mov rdx, r12
    rdx = v35680;

    // 0x140ed3b46: mov rbx, qword ptr [rbp - 0x18]
    rbx = v32841;

    // 0x140ed3b4e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v33491;

    // 0x140ed3b5a: lea r10, [rcx + r11]
    r10 = v36243;

    // 0x140ed3b61: add rax, rdx
    rax = v36183;

    // 0x140ed3b64: sub r10, rdx
    r10 = v36247;

    // 0x140ed3b67: mov r9, qword ptr [rbp - 0x20]
    r9 = v32969;

    // 0x140ed3b77: mov r8, qword ptr [rbp - 0x10]
    r8 = v33034;

    // 0x140ed3b7b: add rcx, r8
    rcx = v36290;

    // 0x140ed3bcb: mov r12, r14
    r12 = v36201;

    // 0x140ed3be8: mov r14, r15
    r14 = v36192;

    // 0x140ed3bf8: mov r10, qword ptr [rbp - 0x30]
    r10 = v32860;

    // 0x140ed3c03: mov r15, r10
    r15 = v36457;

    // 0x140ed3c0d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v32798;

    // 0x140ed3c17: sub rdx, r15
    rdx = v36477;

    // 0x140ed3c1a: add rdx, rcx
    rdx = v36485;

    // 0x140ed3c20: add rax, r15
    rax = v36501;

    // 0x140ed3c27: add rax, rdx
    rax = v36509;

    // 0x140ed3c34: mov rcx, qword ptr [rcx + rax]
    rcx = v21505;

    // 0x140ed3c59: add rdx, r8
    rdx = v36290;

    // 0x140ed3c67: mov rax, rcx
    rax = v36531;

    // 0x140ed3c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v35976;

    // 0x140ed3c7f: mov rdx, rax
    rdx = v36587;

    // 0x140ed3c82: mov r10, rax
    r10 = v36587;

    // 0x140ed3ca8: mov rdx, r10
    rdx = v36611;

    // 0x140ed3d15: mov r14, rdx
    r14 = v36842;

    // 0x140ed3d21: mov rsi, rdx
    rsi = v36842;

    // 0x140ed3d34: mov rcx, rdx
    rcx = v36842;

    // 0x140ed3d41: mov r8, rdx
    r8 = v36842;

    // 0x140ed3d96: mov r13, qword ptr [rbp - 0x70]
    r13 = v36277;

    // 0x140ed3de3: mov r9, qword ptr [rbp - 8]
    r9 = v36784;

    // 0x140ed3df6: mov r11, qword ptr [rbp - 0x10]
    r11 = v36821;

    // 0x140ed3e03: add r11, rax
    r11 = v37238;

    // 0x140ed3e09: sub r11, rbx
    r11 = v37248;

    // 0x140ed3e4b: mov r10, rdx
    r10 = v36842;

    // 0x140ed3e65: mov r9, rdx
    r9 = v36842;

    // 0x140ed3f61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v36572;

    // 0x140ed3f8a: mov r14, qword ptr [rbp - 0x40]
    r14 = v32813;

    // 0x140ed3fb1: mov rdi, rcx
    rdi = v37929;

    // 0x140ed3fb4: mov r8, rcx
    r8 = v37929;

    // 0x140ed3fbe: mov rcx, rdi
    rcx = v37946;

    // 0x140ed3fc5: mov rdx, rdi
    rdx = v37946;

    // 0x140ed3fed: mov rdi, r8
    rdi = v37937;

    // 0x140ed3ff7: mov rcx, rdi
    rcx = v38007;

    // 0x140ed3ffe: mov rax, rdi
    rax = v38007;

    // 0x140ed4029: mov rdi, r8
    rdi = v37937;

    // 0x140ed402c: mov r9, r8
    r9 = v37937;

    // 0x140ed4036: mov rcx, rdi
    rcx = v38076;

    // 0x140ed403d: mov r8, rdi
    r8 = v38076;

    // 0x140ed4070: mov rdi, r9
    rdi = v38067;

    // 0x140ed4073: mov r11, r9
    r11 = v38067;

    // 0x140ed4084: mov rcx, rdi
    rcx = v38172;

    // 0x140ed408b: mov r8, rdi
    r8 = v38172;

    // 0x140ed40b6: mov rbx, rcx
    rbx = v38233;

    // 0x140ed40d0: mov r13, qword ptr [rbp - 0x50]
    r13 = v35516;

    // 0x140ed40d4: mov r8, r13
    r8 = v38253;

    // 0x140ed40de: mov rcx, r8
    rcx = v38264;

    // 0x140ed40e5: mov rsi, r8
    rsi = v38264;

    // 0x140ed4114: mov rdi, r13
    rdi = v38253;

    // 0x140ed411e: mov rcx, rdi
    rcx = v38336;

    // 0x140ed4125: mov r8, rdi
    r8 = v38336;

    // 0x140ed4150: mov r9, r13
    r9 = v38253;

    // 0x140ed415a: mov rcx, r9
    rcx = v38404;

    // 0x140ed4161: mov rdi, r9
    rdi = v38404;

    // 0x140ed417f: mov r9, r13
    r9 = v38253;

    // 0x140ed4189: mov rcx, r9
    rcx = v38462;

    // 0x140ed4190: mov r10, r9
    r10 = v38462;

    // 0x140ed4197: shr r10, cl
    r10 = v38477;

    // 0x140ed41de: sub rdi, r15
    rdi = v38557;

    // 0x140ed41e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v32841;

    // 0x140ed4203: mov r10, r13
    r10 = v38253;

    // 0x140ed420d: mov rcx, r10
    rcx = v38617;

    // 0x140ed4214: mov r9, r10
    r9 = v38617;

    // 0x140ed4246: mov r8, r11
    r8 = v38152;

    // 0x140ed4250: mov rcx, r8
    rcx = v38694;

    // 0x140ed4257: mov r9, r8
    r9 = v38694;

    // 0x140ed425e: shr r9, cl
    r9 = v38709;

    // 0x140ed427a: mov rax, r9
    rax = v38752;

    // 0x140ed427d: sub rax, rdx
    rax = v38774;

    // 0x140ed4291: add r11, rdx
    r11 = v38770;

    // 0x140ed429e: mov rax, qword ptr [rbp - 0x58]
    rax = v35312;

    // 0x140ed42a2: mov r8, rax
    r8 = v38808;

    // 0x140ed42ac: mov rcx, r8
    rcx = v38819;

    // 0x140ed42b3: mov rdx, r8
    rdx = v38819;

    // 0x140ed42c7: mov r10, rax
    r10 = v38808;

    // 0x140ed42ca: mov rdi, rax
    rdi = v38808;

    // 0x140ed42d4: mov rcx, r10
    rcx = v38861;

    // 0x140ed42db: mov rax, r10
    rax = v38861;

    // 0x140ed430d: mov r8, rdi
    r8 = v38852;

    // 0x140ed4310: mov rbx, rdi
    rbx = v38852;

    // 0x140ed431a: mov rcx, r8
    rcx = v38941;

    // 0x140ed4321: mov r9, r8
    r9 = v38941;

    // 0x140ed4342: mov r10, r14
    r10 = v37903;

    // 0x140ed4348: mov rdi, r15
    rdi = v38573;

    // 0x140ed435e: sub r8, r11
    r8 = v39021;

    // 0x140ed4365: mov r14, r8
    r14 = v39031;

    // 0x140ed4378: mov r8, rbx
    r8 = v38932;

    // 0x140ed4382: mov rcx, r8
    rcx = v39057;

    // 0x140ed4389: mov r9, r8
    r9 = v39057;

    // 0x140ed439a: mov rsi, r15
    rsi = v38573;

    // 0x140ed43b5: mov rdi, rdx
    rdi = v39130;

    // 0x140ed43c6: mov r8, rbx
    r8 = v38932;

    // 0x140ed43d0: mov rcx, r8
    rcx = v39147;

    // 0x140ed43d7: mov r9, r8
    r9 = v39147;

    // 0x140ed43fb: mov rax, r9
    rax = v39205;

    // 0x140ed43fe: sub rax, r11
    rax = v39223;

    // 0x140ed4408: sub rax, r14
    rax = v39225;

    // 0x140ed4418: mov rdx, rcx
    rdx = v39254;

    // 0x140ed441e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v32969;

    // 0x140ed4424: mov rsi, qword ptr [rbp - 0x28]
    rsi = v33491;

    // 0x140ed4436: mov rcx, qword ptr [rbp - 0x78]
    rcx = v35460;

    // 0x140ed443a: lea r9, [r11 + rcx]
    r9 = v39299;

    // 0x140ed4442: add r9, rcx
    r9 = v39301;

    // 0x140ed4445: add rcx, r11
    rcx = v38798;

    // 0x140ed4452: sub r8, rcx
    r8 = v39321;

    // 0x140ed4460: add rcx, r8
    rcx = v39344;

    // 0x140ed446d: sub rbx, rcx
    rbx = v39356;

    // 0x140ed447a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v36587;

    // 0x140ed447e: mov r13, rdx
    r13 = v39368;

    // 0x140ed4488: mov rcx, r13
    rcx = v39379;

    // 0x140ed448f: mov r10, r13
    r10 = v39379;

    // 0x140ed44a3: mov rax, rdx
    rax = v39368;

    // 0x140ed44a6: mov rdi, rdx
    rdi = v39368;

    // 0x140ed44b0: mov rcx, rax
    rcx = v39421;

    // 0x140ed44b7: mov rdx, rax
    rdx = v39421;

    // 0x140ed44cf: add r9, r8
    r9 = v39305;

    // 0x140ed44de: add r9, rbx
    r9 = v39472;

    // 0x140ed44ff: mov r10, rdi
    r10 = v39412;

    // 0x140ed4509: mov rcx, r10
    rcx = v39537;

    // 0x140ed4510: mov r14, r10
    r14 = v39537;

    // 0x140ed451a: mov rcx, qword ptr [rbp - 8]
    rcx = v36784;

    // 0x140ed451e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v37217;

    // 0x140ed4525: add rcx, rsi
    rcx = v39566;

    // 0x140ed4528: mov rsi, qword ptr [rbp - 0x10]
    rsi = v37264;

    // 0x140ed4555: mov r14, rdi
    r14 = v39412;

    // 0x140ed455f: mov rcx, r14
    rcx = v39628;

    // 0x140ed4566: mov r15, r14
    r15 = v39628;

    // 0x140ed4597: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v33592;

    // 0x140ed459e: mov rax, rsi
    rax = v39696;

    // 0x140ed45a8: mov rcx, rax
    rcx = v39707;

    // 0x140ed45af: mov r15, rax
    r15 = v39707;

    // 0x140ed45c6: mov r14, rsi
    r14 = v39696;

    // 0x140ed45d0: mov rcx, r14
    rcx = v39754;

    // 0x140ed45d7: mov r13, r14
    r13 = v39754;

    // 0x140ed45f9: mov r14, rsi
    r14 = v39696;

    // 0x140ed4603: mov rcx, r14
    rcx = v39816;

    // 0x140ed460a: mov r12, r14
    r12 = v39816;

    // 0x140ed464c: mov rcx, rsi
    rcx = v39897;

    // 0x140ed4653: mov r12, rsi
    r12 = v39897;

    // 0x140ed465a: shr r12, cl
    r12 = v39912;

    // 0x140ed467a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v39480;

    // 0x140ed4697: mov r10, qword ptr [rbp - 0x30]
    r10 = v36587;

    // 0x140ed46a2: mov rcx, r10
    rcx = v40007;

    // 0x140ed46a9: mov r14, r10
    r14 = v40007;

    // 0x140ed46c1: mov rax, r14
    rax = v40047;

    // 0x140ed46c4: sub rax, r11
    rax = v40065;

    // 0x140ed46c7: sub rax, qword ptr [rbp - 0xd8]
    rax = v40067;

    // 0x140ed46ce: sub rax, qword ptr [rbp - 0xe0]
    rax = v40075;

    // 0x140ed46d5: sub rax, r8
    rax = v40083;

    // 0x140ed46d8: sub rax, rbx
    rax = v40091;

    // 0x140ed46ec: add rcx, r9
    rcx = v39497;

    // 0x140ed46ef: mov r14, rcx
    r14 = v40121;

    // 0x140ed46f9: mov rdx, rsi
    rdx = v39962;

    // 0x140ed46fc: mov r12, rsi
    r12 = v39962;

    // 0x140ed46ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v39331;

    // 0x140ed4703: or rdx, rcx
    rdx = v40146;

    // 0x140ed4706: or rdx, rdi
    rdx = v39989;

    // 0x140ed470d: mov r15, rdi
    r15 = v39989;

    // 0x140ed471a: mov rax, qword ptr [rbp - 0x140]
    rax = v33570;

    // 0x140ed4729: add r9, rax
    r9 = v40177;

    // 0x140ed472c: mov rdx, rcx
    rdx = v40146;

    // 0x140ed472f: mov r13, rcx
    r13 = v40146;

    // 0x140ed4732: mov rsi, qword ptr [rbp - 0x148]
    rsi = v33542;

    // 0x140ed4759: add rax, rsi
    rax = v40199;

    // 0x140ed475c: sub rcx, rsi
    rcx = v40213;

    // 0x140ed475f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v35819;

    // 0x140ed4777: mov r10, qword ptr [rbp - 0x130]
    r10 = v35860;

    // 0x140ed4788: mov r11, rdi
    r11 = v40264;

    // 0x140ed479a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v38527;

    // 0x140ed47a1: add rdi, r8
    rdi = v40309;

    // 0x140ed47a4: mov r8, rsi
    r8 = v40301;

    // 0x140ed47ae: mov r8, r10
    r8 = v40330;

    // 0x140ed47b9: mov r10, qword ptr [rbp - 0xf8]
    r10 = v38295;

    // 0x140ed47c0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v38575;

    // 0x140ed47cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v32761;

    // 0x140ed47d8: mov r9, rdx
    r9 = v40379;

    // 0x140ed47e9: mov rsi, r8
    rsi = v40337;

    // 0x140ed47f6: or rsi, rdx
    rsi = v40417;

    // 0x140ed4807: mov rdi, rsi
    rdi = v40433;

    // 0x140ed4818: add rdx, rcx
    rdx = v40442;

    // 0x140ed481b: add rsi, rcx
    rsi = v40450;

    // 0x140ed4822: add rax, rdx
    rax = v40470;

    // 0x140ed4825: sub rsi, rdx
    rsi = v40462;

    // 0x140ed4830: add rsi, rax
    rsi = v40474;

    // 0x140ed4837: mov r14, r9
    r14 = v40403;

    // 0x140ed483a: mov rax, r13
    rax = v40197;

    // 0x140ed483d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v32800;

    // 0x140ed4864: add r9, rcx
    r9 = v40528;

    // 0x140ed4886: mov r10, qword ptr [rbp - 0x30]
    r10 = v36587;

    // 0x140ed488a: mov rdi, r10
    rdi = v40570;

    // 0x140ed4894: mov rcx, rdi
    rcx = v40581;

    // 0x140ed489b: mov r8, rdi
    r8 = v40581;

    // 0x140ed48b5: mov r8, r10
    r8 = v40570;

    // 0x140ed48bf: mov rcx, r8
    rcx = v40632;

    // 0x140ed48c2: mov r10, r8
    r10 = v40632;

    // 0x140ed48df: mov rax, qword ptr [rbp - 0x70]
    rax = v36277;

    // 0x140ed48f8: add r9, rdx
    r9 = v40546;

    // 0x140ed4921: mov r8, qword ptr [rbp - 0x40]
    r8 = v32813;

    // 0x140ed492e: mov r10, qword ptr [rbp - 0x98]
    r10 = v37420;

    // 0x140ed494a: sub rsi, rdx
    rsi = v40554;

    // 0x140ed498d: add rsi, r9
    rsi = v40725;

    // 0x140ed49b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v32798;

    // 0x140ed49e5: add r11, rax
    r11 = v40989;

    // 0x140ed49e8: sub r12, rax
    r12 = v40995;

    // 0x140ed4a06: mov r13, qword ptr [rbp - 0x120]
    r13 = v38240;

    // 0x140ed4a1b: sub r9, rax
    r9 = v41079;

    // 0x140ed4a1e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v39003;

    // 0x140ed4a29: add r9, rax
    r9 = v41075;

    // 0x140ed4a2c: mov rax, qword ptr [rbp - 0x110]
    rax = v39205;

    // 0x140ed4a33: sub rax, r9
    rax = v41103;

    // 0x140ed4a43: mov rbx, qword ptr [rbp - 0x108]
    rbx = v39176;

    // 0x140ed4a4e: or rbx, rcx
    rbx = v41089;

    // 0x140ed4a5b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v38067;

    // 0x140ed4a62: mov rdx, rdi
    rdx = v41138;

    // 0x140ed4a6c: mov rcx, rdx
    rcx = v41149;

    // 0x140ed4a73: mov rsi, rdx
    rsi = v41149;

    // 0x140ed4a91: mov rcx, rdi
    rcx = v41194;

    // 0x140ed4a98: mov r10, rdi
    r10 = v41194;

    // 0x140ed4abd: mov r15, qword ptr [rbp - 0x60]
    r15 = v35499;

    // 0x140ed4afe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v38723;

    // 0x140ed4b06: sub rsi, rdx
    rsi = v41292;

    // 0x140ed4b16: mov rax, r13
    rax = v41073;

    // 0x140ed4b1d: add rdi, rdx
    rdi = v41302;

    // 0x140ed4b3f: add r10, r13
    r10 = v41356;

    // 0x140ed4b50: sub rsi, rdi
    rsi = v41370;

    // 0x140ed4b6c: sub r13, r10
    r13 = v41352;

    // 0x140ed4b79: add rsi, r13
    rsi = v41417;

    // 0x140ed4b80: mov rdx, qword ptr [rbp - 0x28]
    rdx = v39331;

    // 0x140ed4b84: or rbx, rdx
    rbx = v41431;

    // 0x140ed4b87: mov rax, qword ptr [rbp - 0x58]
    rax = v35312;

    // 0x140ed4b8e: sub rax, r14
    rax = v41442;

    // 0x140ed4b95: mov rbx, qword ptr [rbp - 0x30]
    rbx = v40914;

    // 0x140ed4b9c: sub rbx, r14
    rbx = v41464;

    // 0x140ed4b9f: sub rbx, rax
    rbx = v41472;

    // 0x140ed4ba2: mov r15, rbx
    r15 = v41480;

    // 0x140ed4bc7: add r11, r14
    r11 = v41037;

    // 0x140ed4bca: sub r15, r14
    r15 = v41506;

    // 0x140ed4bcd: add r11, rax
    r11 = v41514;

    // 0x140ed4bd0: sub r15, rax
    r15 = v41522;

    // 0x140ed4bd3: mov r14, qword ptr [rbp - 0x20]
    r14 = v39480;

    // 0x140ed4bdb: add r11, rbx
    r11 = v41530;

    // 0x140ed4bde: sub r15, rbx
    r15 = v41538;

    // 0x140ed4be6: add r15, r11
    r15 = v41552;

    // 0x140ed4be9: mov rax, qword ptr [rbp - 0x80]
    rax = v32761;

    // 0x140ed4bf4: add r8, r9
    r8 = v41095;

    // 0x140ed4c01: sub r11, r8
    r11 = v41601;

    // 0x140ed4c12: sub rbx, r8
    rbx = v41615;

    // 0x140ed4c15: sub rbx, r11
    rbx = v41617;

    // 0x140ed4c18: sub r13, rsi
    r13 = v41409;

    // 0x140ed4c25: add r12, r13
    r12 = v41641;

    // 0x140ed4c30: sub r13, r12
    r13 = v41633;

    // 0x140ed4c3d: add r9, r13
    r9 = v41667;

    // 0x140ed4c44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v35486;

    // 0x140ed4c5d: add r15, rdx
    r15 = v41681;

    // 0x140ed4c7c: add rdx, rax
    rdx = v41703;

    // 0x140ed4c7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v40173;

    // 0x140ed4c87: add rdx, r15
    rdx = v41693;

    // 0x140ed4c8a: mov r15, qword ptr [rbp - 0x80]
    r15 = v32761;

    // 0x140ed4c95: mov rax, qword ptr [rbp - 0x40]
    rax = v41394;

    // 0x140ed4c99: sub rcx, rax
    rcx = v41386;

    // 0x140ed4ca1: add rdi, qword ptr [rbp - 0x60]
    rdi = v35499;

    // 0x140ed4ca5: add rdi, rax
    rdi = v41762;

    // 0x140ed4cb5: add rax, rcx
    rax = v41780;

    // 0x140ed4cbf: mov rax, qword ptr [rbp - 0x10]
    rax = v40047;

    // 0x140ed4cc3: sub rax, r8
    rax = v41807;

    // 0x140ed4cc6: sub rax, r11
    rax = v41809;

    // 0x140ed4cc9: sub rax, rbx
    rax = v41817;

    // 0x140ed4ccc: mov rcx, rax
    rcx = v41825;

    // 0x140ed4cdc: add r8, qword ptr [rbp - 0x78]
    r8 = v35460;

    // 0x140ed4ce0: add r8, r11
    r8 = v41845;

    // 0x140ed4ce3: add r8, rbx
    r8 = v41853;

    // 0x140ed4cf7: add rcx, rax
    rcx = v41871;

    // 0x140ed4d10: add rax, qword ptr [rbp - 0xc0]
    rax = v35473;

    // 0x140ed4d17: sub r13, r9
    r13 = v41659;

    // 0x140ed4d24: add rcx, r13
    rcx = v41924;

    // 0x140ed4d2b: add r10, rax
    r10 = v41908;

    // 0x140ed4d2e: add r10, rsi
    r10 = v41938;

    // 0x140ed4d31: add r10, r12
    r10 = v41946;

    // 0x140ed4d34: add r10, r9
    r10 = v41954;

    // 0x140ed4d37: add r10, rcx
    r10 = v41962;

    // 0x140ed4d4e: mov r12, r15
    r12 = v41735;

    // 0x140ed4d58: pop rbp
    rbp = v32771;

    // 0x140ed3250: mov rbp, rsp
    rbp = v42011;

    // 0x140ed325a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v17728;

    // 0x140ed3262: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v40954;

    // 0x140ed3271: mov r8, qword ptr [r12 + 0x198]
    r8 = v41883;

    // 0x140ed32a4: mov rax, rcx
    rax = v42089;

    // 0x140ed32a7: mov r9, rcx
    r9 = v42089;

    // 0x140ed32c8: mov rsi, rdi
    rsi = v42033;

    // 0x140ed32d2: add r10, rcx
    r10 = v42136;

    // 0x140ed32ef: mov r15, rcx
    r15 = v42204;

    // 0x140ed331e: mov rax, rcx
    rax = v42219;

    // 0x140ed3324: mov r13, rax
    r13 = v42269;

    // 0x140ed338b: mov r10, rsi
    r10 = v42435;

    // 0x140ed3395: mov rcx, r10
    rcx = v42448;

    // 0x140ed339c: mov r8, r10
    r8 = v42448;

    // 0x140ed33b0: mov rbx, rsi
    rbx = v42435;

    // 0x140ed33ba: mov rcx, rbx
    rcx = v42488;

    // 0x140ed33c1: mov rdi, rbx
    rdi = v42488;

    // 0x140ed33f3: mov r10, rsi
    r10 = v42435;

    // 0x140ed33fd: mov rcx, r10
    rcx = v42566;

    // 0x140ed3404: mov r11, r10
    r11 = v42566;

    // 0x140ed3439: mov rcx, rsi
    rcx = v42638;

    // 0x140ed3440: mov r10, rsi
    r10 = v42638;

    // 0x140ed347a: add r14, r13
    r14 = v42277;

    // 0x140ed348c: mov rax, qword ptr [r12 + 0x30]
    rax = v40505;

    // 0x140ed34a7: mov rcx, qword ptr [r12 + 8]
    rcx = v40187;

    // 0x140ed35c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v42048;

    // 0x140ed365a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v43281;

    // 0x140ed38c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v42269;

    // 0x140ed38ca: add rax, r13
    rax = v44529;

    // 0x140ed38cd: mov r12, qword ptr [rbp - 0x20]
    r12 = v42204;

    // 0x140ed38d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v41996;

    // 0x140ed38d9: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v41572;

    // 0x140ed38e9: mov r15, qword ptr [rbp - 8]
    r15 = v42294;

    // 0x140ed38f4: mov rdi, rcx
    rdi = v44547;

    // 0x140ed38f7: mov r10, rcx
    r10 = v44547;

    // 0x140ed392a: mov rdi, r10
    rdi = v44573;

    // 0x140ed393a: mov r10, qword ptr [r14]
    r10 = v40129;

    // 0x140ed3941: mov r10, qword ptr [r14 + 0xc0]
    r10 = v17803;

    // 0x140ed394f: mov r10, qword ptr [r14 + 0x150]
    r10 = v41727;

    // 0x140ed395d: mov r10, qword ptr [r14 + 0x158]
    r10 = v41788;

    // 0x140ed3972: mov rbx, qword ptr [rbp - 0x70]
    rbx = v42157;

    // 0x140ed3976: mov rsi, qword ptr [rsi + rbx]
    rsi = v19711;

    // 0x140ed39ad: add r11, r13
    r11 = v44529;

    // 0x140ed39dc: mov r14, qword ptr [rbp - 0xa8]
    r14 = v42751;

    // 0x140ed3a85: mov rcx, qword ptr [rbp - 0x50]
    rcx = v44751;

    // 0x140ed3aa2: mov r8, rcx
    r8 = v45198;

    // 0x140ed3aa5: mov r10, rcx
    r10 = v45198;

    // 0x140ed3ab2: mov r13, rsi
    r13 = v45211;

    // 0x140ed3b18: or rax, rdx
    rax = v45411;

    // 0x140ed3b25: mov r15, qword ptr [rbp - 0x40]
    r15 = v42048;

    // 0x140ed3b2c: mov r14, qword ptr [rbp - 0x38]
    r14 = v42230;

    // 0x140ed3b40: mov rdx, r12
    rdx = v44915;

    // 0x140ed3b46: mov rbx, qword ptr [rbp - 0x18]
    rbx = v42076;

    // 0x140ed3b4e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v42726;

    // 0x140ed3b5a: lea r10, [rcx + r11]
    r10 = v45478;

    // 0x140ed3b61: add rax, rdx
    rax = v45418;

    // 0x140ed3b64: sub r10, rdx
    r10 = v45482;

    // 0x140ed3b67: mov r9, qword ptr [rbp - 0x20]
    r9 = v42204;

    // 0x140ed3b77: mov r8, qword ptr [rbp - 0x10]
    r8 = v42269;

    // 0x140ed3b7b: add rcx, r8
    rcx = v45525;

    // 0x140ed3bcb: mov r12, r14
    r12 = v45436;

    // 0x140ed3be8: mov r14, r15
    r14 = v45427;

    // 0x140ed3bf8: mov r10, qword ptr [rbp - 0x30]
    r10 = v42095;

    // 0x140ed3c03: mov r15, r10
    r15 = v45692;

    // 0x140ed3c0d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v42033;

    // 0x140ed3c17: sub rdx, r15
    rdx = v45712;

    // 0x140ed3c1a: add rdx, rcx
    rdx = v45720;

    // 0x140ed3c20: add rax, r15
    rax = v45736;

    // 0x140ed3c27: add rax, rdx
    rax = v45744;

    // 0x140ed3c34: mov rcx, qword ptr [rcx + rax]
    rcx = v21505;

    // 0x140ed3c59: add rdx, r8
    rdx = v45525;

    // 0x140ed3c67: mov rax, rcx
    rax = v45766;

    // 0x140ed3c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v45211;

    // 0x140ed3c7f: mov rdx, rax
    rdx = v45822;

    // 0x140ed3c82: mov r10, rax
    r10 = v45822;

    // 0x140ed3ca8: mov rdx, r10
    rdx = v45846;

    // 0x140ed3d15: mov r14, rdx
    r14 = v46077;

    // 0x140ed3d21: mov rsi, rdx
    rsi = v46077;

    // 0x140ed3d34: mov rcx, rdx
    rcx = v46077;

    // 0x140ed3d41: mov r8, rdx
    r8 = v46077;

    // 0x140ed3d96: mov r13, qword ptr [rbp - 0x70]
    r13 = v45512;

    // 0x140ed3de3: mov r9, qword ptr [rbp - 8]
    r9 = v46019;

    // 0x140ed3df6: mov r11, qword ptr [rbp - 0x10]
    r11 = v46056;

    // 0x140ed3e03: add r11, rax
    r11 = v46473;

    // 0x140ed3e09: sub r11, rbx
    r11 = v46483;

    // 0x140ed3e4b: mov r10, rdx
    r10 = v46077;

    // 0x140ed3e65: mov r9, rdx
    r9 = v46077;

    // 0x140ed3f61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v45807;

    // 0x140ed3f8a: mov r14, qword ptr [rbp - 0x40]
    r14 = v42048;

    // 0x140ed3fb1: mov rdi, rcx
    rdi = v47164;

    // 0x140ed3fb4: mov r8, rcx
    r8 = v47164;

    // 0x140ed3fbe: mov rcx, rdi
    rcx = v47181;

    // 0x140ed3fc5: mov rdx, rdi
    rdx = v47181;

    // 0x140ed3fcc: shr rdx, cl
    rdx = v47196;

    // 0x140ed3fed: mov rdi, r8
    rdi = v47172;

    // 0x140ed3ff7: mov rcx, rdi
    rcx = v47242;

    // 0x140ed3ffe: mov rax, rdi
    rax = v47242;

    // 0x140ed4029: mov rdi, r8
    rdi = v47172;

    // 0x140ed402c: mov r9, r8
    r9 = v47172;

    // 0x140ed4036: mov rcx, rdi
    rcx = v47311;

    // 0x140ed403d: mov r8, rdi
    r8 = v47311;

    // 0x140ed4070: mov rdi, r9
    rdi = v47302;

    // 0x140ed4073: mov r11, r9
    r11 = v47302;

    // 0x140ed4084: mov rcx, rdi
    rcx = v47407;

    // 0x140ed408b: mov r8, rdi
    r8 = v47407;

    // 0x140ed40b6: mov rbx, rcx
    rbx = v47468;

    // 0x140ed40d0: mov r13, qword ptr [rbp - 0x50]
    r13 = v44751;

    // 0x140ed40d4: mov r8, r13
    r8 = v47488;

    // 0x140ed40de: mov rcx, r8
    rcx = v47499;

    // 0x140ed40e5: mov rsi, r8
    rsi = v47499;

    // 0x140ed4114: mov rdi, r13
    rdi = v47488;

    // 0x140ed411e: mov rcx, rdi
    rcx = v47571;

    // 0x140ed4125: mov r8, rdi
    r8 = v47571;

    // 0x140ed4150: mov r9, r13
    r9 = v47488;

    // 0x140ed415a: mov rcx, r9
    rcx = v47639;

    // 0x140ed4161: mov rdi, r9
    rdi = v47639;

    // 0x140ed417f: mov r9, r13
    r9 = v47488;

    // 0x140ed4189: mov rcx, r9
    rcx = v47697;

    // 0x140ed4190: mov r10, r9
    r10 = v47697;

    // 0x140ed4197: shr r10, cl
    r10 = v47712;

    // 0x140ed41de: sub rdi, r15
    rdi = v47792;

    // 0x140ed41e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v42076;

    // 0x140ed4203: mov r10, r13
    r10 = v47488;

    // 0x140ed420d: mov rcx, r10
    rcx = v47852;

    // 0x140ed4214: mov r9, r10
    r9 = v47852;

    // 0x140ed4246: mov r8, r11
    r8 = v47387;

    // 0x140ed4250: mov rcx, r8
    rcx = v47929;

    // 0x140ed4257: mov r9, r8
    r9 = v47929;

    // 0x140ed427a: mov rax, r9
    rax = v47987;

    // 0x140ed427d: sub rax, rdx
    rax = v48009;

    // 0x140ed4291: add r11, rdx
    r11 = v48005;

    // 0x140ed429e: mov rax, qword ptr [rbp - 0x58]
    rax = v44547;

    // 0x140ed42a2: mov r8, rax
    r8 = v48043;

    // 0x140ed42ac: mov rcx, r8
    rcx = v48054;

    // 0x140ed42b3: mov rdx, r8
    rdx = v48054;

    // 0x140ed42c7: mov r10, rax
    r10 = v48043;

    // 0x140ed42ca: mov rdi, rax
    rdi = v48043;

    // 0x140ed42d4: mov rcx, r10
    rcx = v48096;

    // 0x140ed42db: mov rax, r10
    rax = v48096;

    // 0x140ed430d: mov r8, rdi
    r8 = v48087;

    // 0x140ed4310: mov rbx, rdi
    rbx = v48087;

    // 0x140ed431a: mov rcx, r8
    rcx = v48176;

    // 0x140ed4321: mov r9, r8
    r9 = v48176;

    // 0x140ed4342: mov r10, r14
    r10 = v47138;

    // 0x140ed4348: mov rdi, r15
    rdi = v47808;

    // 0x140ed435e: sub r8, r11
    r8 = v48256;

    // 0x140ed4365: mov r14, r8
    r14 = v48266;

    // 0x140ed4378: mov r8, rbx
    r8 = v48167;

    // 0x140ed4382: mov rcx, r8
    rcx = v48292;

    // 0x140ed4389: mov r9, r8
    r9 = v48292;

    // 0x140ed439a: mov rsi, r15
    rsi = v47808;

    // 0x140ed43b5: mov rdi, rdx
    rdi = v48365;

    // 0x140ed43c6: mov r8, rbx
    r8 = v48167;

    // 0x140ed43d0: mov rcx, r8
    rcx = v48382;

    // 0x140ed43d7: mov r9, r8
    r9 = v48382;

    // 0x140ed43fb: mov rax, r9
    rax = v48440;

    // 0x140ed43fe: sub rax, r11
    rax = v48458;

    // 0x140ed4408: sub rax, r14
    rax = v48460;

    // 0x140ed4418: mov rdx, rcx
    rdx = v48489;

    // 0x140ed441e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v42204;

    // 0x140ed4424: mov rsi, qword ptr [rbp - 0x28]
    rsi = v42726;

    // 0x140ed4436: mov rcx, qword ptr [rbp - 0x78]
    rcx = v44695;

    // 0x140ed443a: lea r9, [r11 + rcx]
    r9 = v48534;

    // 0x140ed4442: add r9, rcx
    r9 = v48536;

    // 0x140ed4445: add rcx, r11
    rcx = v48033;

    // 0x140ed4452: sub r8, rcx
    r8 = v48556;

    // 0x140ed4460: add rcx, r8
    rcx = v48579;

    // 0x140ed446d: sub rbx, rcx
    rbx = v48591;

    // 0x140ed447a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v45822;

    // 0x140ed447e: mov r13, rdx
    r13 = v48603;

    // 0x140ed4488: mov rcx, r13
    rcx = v48614;

    // 0x140ed448f: mov r10, r13
    r10 = v48614;

    // 0x140ed44a3: mov rax, rdx
    rax = v48603;

    // 0x140ed44a6: mov rdi, rdx
    rdi = v48603;

    // 0x140ed44b0: mov rcx, rax
    rcx = v48656;

    // 0x140ed44b7: mov rdx, rax
    rdx = v48656;

    // 0x140ed44cf: add r9, r8
    r9 = v48540;

    // 0x140ed44de: add r9, rbx
    r9 = v48707;

    // 0x140ed44ff: mov r10, rdi
    r10 = v48647;

    // 0x140ed4509: mov rcx, r10
    rcx = v48772;

    // 0x140ed4510: mov r14, r10
    r14 = v48772;

    // 0x140ed451a: mov rcx, qword ptr [rbp - 8]
    rcx = v46019;

    // 0x140ed451e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v46452;

    // 0x140ed4525: add rcx, rsi
    rcx = v48801;

    // 0x140ed4528: mov rsi, qword ptr [rbp - 0x10]
    rsi = v46499;

    // 0x140ed4555: mov r14, rdi
    r14 = v48647;

    // 0x140ed455f: mov rcx, r14
    rcx = v48863;

    // 0x140ed4566: mov r15, r14
    r15 = v48863;

    // 0x140ed4597: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v42827;

    // 0x140ed459e: mov rax, rsi
    rax = v48931;

    // 0x140ed45a8: mov rcx, rax
    rcx = v48942;

    // 0x140ed45af: mov r15, rax
    r15 = v48942;

    // 0x140ed45c6: mov r14, rsi
    r14 = v48931;

    // 0x140ed45d0: mov rcx, r14
    rcx = v48989;

    // 0x140ed45d7: mov r13, r14
    r13 = v48989;

    // 0x140ed45f9: mov r14, rsi
    r14 = v48931;

    // 0x140ed4603: mov rcx, r14
    rcx = v49051;

    // 0x140ed460a: mov r12, r14
    r12 = v49051;

    // 0x140ed464c: mov rcx, rsi
    rcx = v49132;

    // 0x140ed4653: mov r12, rsi
    r12 = v49132;

    // 0x140ed465a: shr r12, cl
    r12 = v49147;

    // 0x140ed467a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v48715;

    // 0x140ed4697: mov r10, qword ptr [rbp - 0x30]
    r10 = v45822;

    // 0x140ed46a2: mov rcx, r10
    rcx = v49242;

    // 0x140ed46a9: mov r14, r10
    r14 = v49242;

    // 0x140ed46c1: mov rax, r14
    rax = v49282;

    // 0x140ed46c4: sub rax, r11
    rax = v49300;

    // 0x140ed46c7: sub rax, qword ptr [rbp - 0xd8]
    rax = v49302;

    // 0x140ed46ce: sub rax, qword ptr [rbp - 0xe0]
    rax = v49310;

    // 0x140ed46d5: sub rax, r8
    rax = v49318;

    // 0x140ed46d8: sub rax, rbx
    rax = v49326;

    // 0x140ed46ec: add rcx, r9
    rcx = v48732;

    // 0x140ed46ef: mov r14, rcx
    r14 = v49356;

    // 0x140ed46f9: mov rdx, rsi
    rdx = v49197;

    // 0x140ed46fc: mov r12, rsi
    r12 = v49197;

    // 0x140ed46ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v48566;

    // 0x140ed4703: or rdx, rcx
    rdx = v49381;

    // 0x140ed4706: or rdx, rdi
    rdx = v49224;

    // 0x140ed470d: mov r15, rdi
    r15 = v49224;

    // 0x140ed471a: mov rax, qword ptr [rbp - 0x140]
    rax = v42805;

    // 0x140ed4729: add r9, rax
    r9 = v49412;

    // 0x140ed472c: mov rdx, rcx
    rdx = v49381;

    // 0x140ed472f: mov r13, rcx
    r13 = v49381;

    // 0x140ed4732: mov rsi, qword ptr [rbp - 0x148]
    rsi = v42777;

    // 0x140ed4759: add rax, rsi
    rax = v49434;

    // 0x140ed475c: sub rcx, rsi
    rcx = v49448;

    // 0x140ed475f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v45054;

    // 0x140ed4777: mov r10, qword ptr [rbp - 0x130]
    r10 = v45095;

    // 0x140ed4788: mov r11, rdi
    r11 = v49499;

    // 0x140ed479a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v47762;

    // 0x140ed47a1: add rdi, r8
    rdi = v49544;

    // 0x140ed47a4: mov r8, rsi
    r8 = v49536;

    // 0x140ed47ae: mov r8, r10
    r8 = v49565;

    // 0x140ed47b9: mov r10, qword ptr [rbp - 0xf8]
    r10 = v47530;

    // 0x140ed47c0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v47810;

    // 0x140ed47cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v41996;

    // 0x140ed47d8: mov r9, rdx
    r9 = v49614;

    // 0x140ed47e9: mov rsi, r8
    rsi = v49572;

    // 0x140ed47f6: or rsi, rdx
    rsi = v49652;

    // 0x140ed4807: mov rdi, rsi
    rdi = v49668;

    // 0x140ed4818: add rdx, rcx
    rdx = v49677;

    // 0x140ed481b: add rsi, rcx
    rsi = v49685;

    // 0x140ed4822: add rax, rdx
    rax = v49705;

    // 0x140ed4825: sub rsi, rdx
    rsi = v49697;

    // 0x140ed4830: add rsi, rax
    rsi = v49709;

    // 0x140ed4837: mov r14, r9
    r14 = v49638;

    // 0x140ed483a: mov rax, r13
    rax = v49432;

    // 0x140ed483d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v42035;

    // 0x140ed4864: add r9, rcx
    r9 = v49763;

    // 0x140ed4886: mov r10, qword ptr [rbp - 0x30]
    r10 = v45822;

    // 0x140ed488a: mov rdi, r10
    rdi = v49805;

    // 0x140ed4894: mov rcx, rdi
    rcx = v49816;

    // 0x140ed489b: mov r8, rdi
    r8 = v49816;

    // 0x140ed48b5: mov r8, r10
    r8 = v49805;

    // 0x140ed48bf: mov rcx, r8
    rcx = v49867;

    // 0x140ed48c2: mov r10, r8
    r10 = v49867;

    // 0x140ed48df: mov rax, qword ptr [rbp - 0x70]
    rax = v45512;

    // 0x140ed48f8: add r9, rdx
    r9 = v49781;

    // 0x140ed4921: mov r8, qword ptr [rbp - 0x40]
    r8 = v42048;

    // 0x140ed492e: mov r10, qword ptr [rbp - 0x98]
    r10 = v46655;

    // 0x140ed494a: sub rsi, rdx
    rsi = v49789;

    // 0x140ed498d: add rsi, r9
    rsi = v49960;

    // 0x140ed49b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v42033;

    // 0x140ed49e5: add r11, rax
    r11 = v50224;

    // 0x140ed49e8: sub r12, rax
    r12 = v50230;

    // 0x140ed4a06: mov r13, qword ptr [rbp - 0x120]
    r13 = v47475;

    // 0x140ed4a1b: sub r9, rax
    r9 = v50314;

    // 0x140ed4a1e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v48238;

    // 0x140ed4a29: add r9, rax
    r9 = v50310;

    // 0x140ed4a2c: mov rax, qword ptr [rbp - 0x110]
    rax = v48440;

    // 0x140ed4a33: sub rax, r9
    rax = v50338;

    // 0x140ed4a43: mov rbx, qword ptr [rbp - 0x108]
    rbx = v48411;

    // 0x140ed4a4e: or rbx, rcx
    rbx = v50324;

    // 0x140ed4a5b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v47302;

    // 0x140ed4a62: mov rdx, rdi
    rdx = v50373;

    // 0x140ed4a6c: mov rcx, rdx
    rcx = v50384;

    // 0x140ed4a73: mov rsi, rdx
    rsi = v50384;

    // 0x140ed4a91: mov rcx, rdi
    rcx = v50429;

    // 0x140ed4a98: mov r10, rdi
    r10 = v50429;

    // 0x140ed4a9f: shr r10, cl
    r10 = v50444;

    // 0x140ed4abd: mov r15, qword ptr [rbp - 0x60]
    r15 = v44734;

    // 0x140ed4afe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v47958;

    // 0x140ed4b06: sub rsi, rdx
    rsi = v50527;

    // 0x140ed4b16: mov rax, r13
    rax = v50308;

    // 0x140ed4b1d: add rdi, rdx
    rdi = v50537;

    // 0x140ed4b3f: add r10, r13
    r10 = v50591;

    // 0x140ed4b50: sub rsi, rdi
    rsi = v50605;

    // 0x140ed4b6c: sub r13, r10
    r13 = v50587;

    // 0x140ed4b79: add rsi, r13
    rsi = v50652;

    // 0x140ed4b80: mov rdx, qword ptr [rbp - 0x28]
    rdx = v48566;

    // 0x140ed4b84: or rbx, rdx
    rbx = v50666;

    // 0x140ed4b87: mov rax, qword ptr [rbp - 0x58]
    rax = v44547;

    // 0x140ed4b8e: sub rax, r14
    rax = v50677;

    // 0x140ed4b95: mov rbx, qword ptr [rbp - 0x30]
    rbx = v50149;

    // 0x140ed4b9c: sub rbx, r14
    rbx = v50699;

    // 0x140ed4b9f: sub rbx, rax
    rbx = v50707;

    // 0x140ed4ba2: mov r15, rbx
    r15 = v50715;

    // 0x140ed4bc7: add r11, r14
    r11 = v50272;

    // 0x140ed4bca: sub r15, r14
    r15 = v50741;

    // 0x140ed4bcd: add r11, rax
    r11 = v50749;

    // 0x140ed4bd0: sub r15, rax
    r15 = v50757;

    // 0x140ed4bd3: mov r14, qword ptr [rbp - 0x20]
    r14 = v48715;

    // 0x140ed4bdb: add r11, rbx
    r11 = v50765;

    // 0x140ed4bde: sub r15, rbx
    r15 = v50773;

    // 0x140ed4be6: add r15, r11
    r15 = v50787;

    // 0x140ed4be9: mov rax, qword ptr [rbp - 0x80]
    rax = v41996;

    // 0x140ed4bf4: add r8, r9
    r8 = v50330;

    // 0x140ed4c01: sub r11, r8
    r11 = v50836;

    // 0x140ed4c12: sub rbx, r8
    rbx = v50850;

    // 0x140ed4c15: sub rbx, r11
    rbx = v50852;

    // 0x140ed4c18: sub r13, rsi
    r13 = v50644;

    // 0x140ed4c25: add r12, r13
    r12 = v50876;

    // 0x140ed4c30: sub r13, r12
    r13 = v50868;

    // 0x140ed4c3d: add r9, r13
    r9 = v50902;

    // 0x140ed4c44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v44721;

    // 0x140ed4c5d: add r15, rdx
    r15 = v50916;

    // 0x140ed4c7c: add rdx, rax
    rdx = v50938;

    // 0x140ed4c7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v49408;

    // 0x140ed4c87: add rdx, r15
    rdx = v50928;

    // 0x140ed4c8a: mov r15, qword ptr [rbp - 0x80]
    r15 = v41996;

    // 0x140ed4c95: mov rax, qword ptr [rbp - 0x40]
    rax = v50629;

    // 0x140ed4c99: sub rcx, rax
    rcx = v50621;

    // 0x140ed4ca1: add rdi, qword ptr [rbp - 0x60]
    rdi = v44734;

    // 0x140ed4ca5: add rdi, rax
    rdi = v50997;

    // 0x140ed4cb5: add rax, rcx
    rax = v51015;

    // 0x140ed4cbf: mov rax, qword ptr [rbp - 0x10]
    rax = v49282;

    // 0x140ed4cc3: sub rax, r8
    rax = v51042;

    // 0x140ed4cc6: sub rax, r11
    rax = v51044;

    // 0x140ed4cc9: sub rax, rbx
    rax = v51052;

    // 0x140ed4ccc: mov rcx, rax
    rcx = v51060;

    // 0x140ed4cdc: add r8, qword ptr [rbp - 0x78]
    r8 = v44695;

    // 0x140ed4ce0: add r8, r11
    r8 = v51080;

    // 0x140ed4ce3: add r8, rbx
    r8 = v51088;

    // 0x140ed4cf7: add rcx, rax
    rcx = v51106;

    // 0x140ed4d10: add rax, qword ptr [rbp - 0xc0]
    rax = v44708;

    // 0x140ed4d17: sub r13, r9
    r13 = v50894;

    // 0x140ed4d24: add rcx, r13
    rcx = v51159;

    // 0x140ed4d2b: add r10, rax
    r10 = v51143;

    // 0x140ed4d2e: add r10, rsi
    r10 = v51173;

    // 0x140ed4d31: add r10, r12
    r10 = v51181;

    // 0x140ed4d34: add r10, r9
    r10 = v51189;

    // 0x140ed4d37: add r10, rcx
    r10 = v51197;

    // 0x140ed4d4e: mov r12, r15
    r12 = v50970;

    // 0x140ed4d58: pop rbp
    rbp = v42006;

    // 0x140ed3250: mov rbp, rsp
    rbp = v51246;

    // 0x140ed3253: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x140ed325a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v17728;

    // 0x140ed3262: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v50189;

    // 0x140ed3271: mov r8, qword ptr [r12 + 0x198]
    r8 = v51118;

    // 0x140ed32a4: mov rax, rcx
    rax = v51324;

    // 0x140ed32a7: mov r9, rcx
    r9 = v51324;

    // 0x140ed32c8: mov rsi, rdi
    rsi = v51268;

    // 0x140ed32d2: add r10, rcx
    r10 = v51371;

    // 0x140ed32ef: mov r15, rcx
    r15 = v51439;

    // 0x140ed331e: mov rax, rcx
    rax = v51454;

    // 0x140ed3324: mov r13, rax
    r13 = v51504;

    // 0x140ed338b: mov r10, rsi
    r10 = v51670;

    // 0x140ed3395: mov rcx, r10
    rcx = v51683;

    // 0x140ed339c: mov r8, r10
    r8 = v51683;

    // 0x140ed33b0: mov rbx, rsi
    rbx = v51670;

    // 0x140ed33ba: mov rcx, rbx
    rcx = v51723;

    // 0x140ed33c1: mov rdi, rbx
    rdi = v51723;

    // 0x140ed33f3: mov r10, rsi
    r10 = v51670;

    // 0x140ed33fd: mov rcx, r10
    rcx = v51801;

    // 0x140ed3404: mov r11, r10
    r11 = v51801;

    // 0x140ed3439: mov rcx, rsi
    rcx = v51873;

    // 0x140ed3440: mov r10, rsi
    r10 = v51873;

    // 0x140ed347a: add r14, r13
    r14 = v51512;

    // 0x140ed348c: mov rax, qword ptr [r12 + 0x30]
    rax = v49740;

    // 0x140ed34a7: mov rcx, qword ptr [r12 + 8]
    rcx = v49422;

    // 0x140ed35c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v51283;

    // 0x140ed365a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v52516;

    // 0x140ed38c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v51504;

    // 0x140ed38ca: add rax, r13
    rax = v53764;

    // 0x140ed38cd: mov r12, qword ptr [rbp - 0x20]
    r12 = v51439;

    // 0x140ed38d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v51231;

    // 0x140ed38d9: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v50807;

    // 0x140ed38e9: mov r15, qword ptr [rbp - 8]
    r15 = v51529;

    // 0x140ed38f4: mov rdi, rcx
    rdi = v53782;

    // 0x140ed38f7: mov r10, rcx
    r10 = v53782;

    // 0x140ed392a: mov rdi, r10
    rdi = v53808;

    // 0x140ed393a: mov r10, qword ptr [r14]
    r10 = v49364;

    // 0x140ed3941: mov r10, qword ptr [r14 + 0xc0]
    r10 = v17803;

    // 0x140ed394f: mov r10, qword ptr [r14 + 0x150]
    r10 = v50962;

    // 0x140ed395d: mov r10, qword ptr [r14 + 0x158]
    r10 = v51023;

    // 0x140ed3972: mov rbx, qword ptr [rbp - 0x70]
    rbx = v51392;

    // 0x140ed3976: mov rsi, qword ptr [rsi + rbx]
    rsi = v19711;

    // 0x140ed39ad: add r11, r13
    r11 = v53764;

    // 0x140ed39dc: mov r14, qword ptr [rbp - 0xa8]
    r14 = v51986;

    // 0x140ed3a85: mov rcx, qword ptr [rbp - 0x50]
    rcx = v53986;

    // 0x140ed3aa2: mov r8, rcx
    r8 = v54433;

    // 0x140ed3aa5: mov r10, rcx
    r10 = v54433;

    // 0x140ed3ab2: mov r13, rsi
    r13 = v54446;

    // 0x140ed3b18: or rax, rdx
    rax = v54646;

    // 0x140ed3b25: mov r15, qword ptr [rbp - 0x40]
    r15 = v51283;

    // 0x140ed3b2c: mov r14, qword ptr [rbp - 0x38]
    r14 = v51465;

    // 0x140ed3b40: mov rdx, r12
    rdx = v54150;

    // 0x140ed3b46: mov rbx, qword ptr [rbp - 0x18]
    rbx = v51311;

    // 0x140ed3b4e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v51961;

    // 0x140ed3b5a: lea r10, [rcx + r11]
    r10 = v54713;

    // 0x140ed3b61: add rax, rdx
    rax = v54653;

    // 0x140ed3b64: sub r10, rdx
    r10 = v54717;

    // 0x140ed3b67: mov r9, qword ptr [rbp - 0x20]
    r9 = v51439;

    // 0x140ed3b77: mov r8, qword ptr [rbp - 0x10]
    r8 = v51504;

    // 0x140ed3b7b: add rcx, r8
    rcx = v54760;

    // 0x140ed3bcb: mov r12, r14
    r12 = v54671;

    // 0x140ed3be8: mov r14, r15
    r14 = v54662;

    // 0x140ed3bf8: mov r10, qword ptr [rbp - 0x30]
    r10 = v51330;

    // 0x140ed3c03: mov r15, r10
    r15 = v54927;

    // 0x140ed3c0d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v51268;

    // 0x140ed3c17: sub rdx, r15
    rdx = v54947;

    // 0x140ed3c1a: add rdx, rcx
    rdx = v54955;

    // 0x140ed3c20: add rax, r15
    rax = v54971;

    // 0x140ed3c27: add rax, rdx
    rax = v54979;

    // 0x140ed3c34: mov rcx, qword ptr [rcx + rax]
    rcx = v21505;

    // 0x140ed3c59: add rdx, r8
    rdx = v54760;

    // 0x140ed3c67: mov rax, rcx
    rax = v55001;

    // 0x140ed3c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v54446;

    // 0x140ed3c7f: mov rdx, rax
    rdx = v55057;

    // 0x140ed3c82: mov r10, rax
    r10 = v55057;

    // 0x140ed3ca8: mov rdx, r10
    rdx = v55081;

    // 0x140ed3d15: mov r14, rdx
    r14 = v55312;

    // 0x140ed3d21: mov rsi, rdx
    rsi = v55312;

    // 0x140ed3d34: mov rcx, rdx
    rcx = v55312;

    // 0x140ed3d41: mov r8, rdx
    r8 = v55312;

    // 0x140ed3d96: mov r13, qword ptr [rbp - 0x70]
    r13 = v54747;

    // 0x140ed3de3: mov r9, qword ptr [rbp - 8]
    r9 = v55254;

    // 0x140ed3df6: mov r11, qword ptr [rbp - 0x10]
    r11 = v55291;

    // 0x140ed3e03: add r11, rax
    r11 = v55708;

    // 0x140ed3e09: sub r11, rbx
    r11 = v55718;

    // 0x140ed3e4b: mov r10, rdx
    r10 = v55312;

    // 0x140ed3e65: mov r9, rdx
    r9 = v55312;

    // 0x140ed3e98: and ebx, edi
    rbx = 0x640;

    // 0x140ed3f03: shr r10d, 0x16
    r10 = 0x1a0;

    // 0x140ed3f26: or r9d, r14d
    r9 = 0x1;

    // 0x140ed3f2f: seta r11b
    r11 = 0x1;

    // 0x140ed3f61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v55042;

    // 0x140ed3f7d: add r12d, edi
    r12 = 0x720074;

    // 0x140ed3f8a: mov r14, qword ptr [rbp - 0x40]
    r14 = v51283;

    // 0x140ed3fb1: mov rdi, rcx
    rdi = v56399;

    // 0x140ed3fb4: mov r8, rcx
    r8 = v56399;

    // 0x140ed3fbe: mov rcx, rdi
    rcx = v56416;

    // 0x140ed3fc5: mov rdx, rdi
    rdx = v56416;

    // 0x140ed3fd9: add r15, rax
    r15 = 0x290;

    // 0x140ed3fdf: imul rdx, rsi
    rdx = 0x1a855b531019fac;

    // 0x140ed3fe3: movabs rsi, 0x1467758b1ab7339b
    rsi = 0x1467758b1ab7339b;

    // 0x140ed3fed: mov rdi, r8
    rdi = v56407;

    // 0x140ed3ff3: imul rdi, rsi
    rdi = 0xfc6b1146fddb8508;

    // 0x140ed3ff7: mov rcx, rdi
    rcx = v56477;

    // 0x140ed3ffa: shr rcx, 0x3c
    rcx = 0xf;

    // 0x140ed3ffe: mov rax, rdi
    rax = v56477;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039d959: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425ba0e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425ba0fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bb70f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bb711e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x21d2a8fc63c0ef8b;

    // 0x142bb7131: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x21d2a8fc63c0ef8c;

    // 0x142bb713a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2827;

    // 0x142bb7188: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v2893;

    // 0x142bb719c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2913;

    // 0x142bb71ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5cfeb5916e8dc925;

    // 0x142bb721c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3055;

    // 0x142bb722a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bb7250: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3031;

    // 0x142bb72a5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3236;

    // 0x142bb72e0: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142bb732a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t265;
    *(uint8_t*)0x7fff001fee06 = t266;
    *(uint8_t*)0x7fff001fee05 = t267;
    *(uint8_t*)0x7fff001fee04 = t268;
    *(uint8_t*)0x7fff001fee03 = t269;
    *(uint8_t*)0x7fff001fee02 = t270;
    *(uint8_t*)0x7fff001fee01 = t271;
    *(uint64_t*)0x7fff001fee00 = v3249;

    // 0x142bb7353: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x142bb73bb: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3567;

    // 0x142bb73c5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3585;

    // 0x142bb73d9: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3628;

    // 0x142bb740d: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3666;

    // 0x142bb7417: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3681;

    // 0x142bb7422: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t279;
    *(uint8_t*)0x7fff001fedf6 = t280;
    *(uint8_t*)0x7fff001fedf5 = t281;
    *(uint8_t*)0x7fff001fedf4 = t282;
    *(uint8_t*)0x7fff001fedf3 = t283;
    *(uint8_t*)0x7fff001fedf2 = t284;
    *(uint8_t*)0x7fff001fedf1 = t285;
    *(uint64_t*)0x7fff001fedf0 = v3694;

    // 0x142bb742a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t286;
    *(uint8_t*)0x7fff001fed86 = t287;
    *(uint8_t*)0x7fff001fed85 = t288;
    *(uint8_t*)0x7fff001fed84 = t289;
    *(uint8_t*)0x7fff001fed83 = t290;
    *(uint8_t*)0x7fff001fed82 = t291;
    *(uint8_t*)0x7fff001fed81 = t292;
    *(uint64_t*)0x7fff001fed80 = v3707;

    // 0x142bb7435: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3720;

    // 0x142bb7440: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t293;
    *(uint8_t*)0x7fff001fed6e = t294;
    *(uint8_t*)0x7fff001fed6d = t295;
    *(uint8_t*)0x7fff001fed6c = t296;
    *(uint8_t*)0x7fff001fed6b = t297;
    *(uint8_t*)0x7fff001fed6a = t298;
    *(uint8_t*)0x7fff001fed69 = t299;
    *(uint64_t*)0x7fff001fed68 = v3733;

    // 0x142bb7455: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v3748;

    // 0x142bb7463: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t300;
    *(uint8_t*)0x7fff001fedb6 = t301;
    *(uint8_t*)0x7fff001fedb5 = t302;
    *(uint8_t*)0x7fff001fedb4 = t303;
    *(uint8_t*)0x7fff001fedb3 = t304;
    *(uint8_t*)0x7fff001fedb2 = t305;
    *(uint8_t*)0x7fff001fedb1 = t306;
    *(uint64_t*)0x7fff001fedb0 = v3761;

    // 0x142bb746e: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3774;

    // 0x142bb747c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t307;
    *(uint8_t*)0x7fff001fecde = t308;
    *(uint8_t*)0x7fff001fecdd = t309;
    *(uint8_t*)0x7fff001fecdc = t310;
    *(uint8_t*)0x7fff001fecdb = t311;
    *(uint8_t*)0x7fff001fecda = t312;
    *(uint8_t*)0x7fff001fecd9 = t313;
    *(uint64_t*)0x7fff001fecd8 = v3787;

    // 0x142bb748a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v3800;

    // 0x142bb7498: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v3813;

    // 0x142bb74a6: mov qword ptr [r8 + r15], rax
    *(uint64_t*)0x7fff001fecc8 = v3826;

    // 0x142bb74c3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xef7de4079d068058;

    // 0x142bb74f0: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5cfeb5916e8dc926;

    // 0x142bb7524: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3867;

    // 0x142bb752f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3968;

    // 0x142bb75dc: mov qword ptr [rdi + rcx], rax
    *(uint64_t*)0x7fff001ff008 = v4165;

    // 0x142bb7705: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xec038e444d554aeb;

    // 0x142bb7715: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4529;

    // 0x142bb7809: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4816;

    // 0x142bb782e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4859;

    // 0x142bb7864: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t328;
    *(uint8_t*)0x7fff001fed06 = t329;
    *(uint8_t*)0x7fff001fed05 = t330;
    *(uint8_t*)0x7fff001fed04 = t331;
    *(uint8_t*)0x7fff001fed03 = t332;
    *(uint8_t*)0x7fff001fed02 = t333;
    *(uint8_t*)0x7fff001fed01 = t334;
    *(uint64_t*)0x7fff001fed00 = v4930;

    // 0x142bb788e: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4107;

    // 0x142bb78a8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5020;

    // 0x142bb78b0: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v3567;

    // 0x142bb78ff: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5123;

    // 0x142bb7923: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5165;

    // 0x142bb794f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t335;
    *(uint8_t*)0x7fff001fed0e = t336;
    *(uint8_t*)0x7fff001fed0d = t337;
    *(uint8_t*)0x7fff001fed0c = t338;
    *(uint8_t*)0x7fff001fed0b = t339;
    *(uint8_t*)0x7fff001fed0a = t340;
    *(uint8_t*)0x7fff001fed09 = t341;
    *(uint64_t*)0x7fff001fed08 = v5221;

    // 0x142bb7961: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t342;
    *(uint8_t*)0x7fff001fed1e = t343;
    *(uint8_t*)0x7fff001fed1d = t344;
    *(uint8_t*)0x7fff001fed1c = t345;
    *(uint8_t*)0x7fff001fed1b = t346;
    *(uint8_t*)0x7fff001fed1a = t347;
    *(uint8_t*)0x7fff001fed19 = t348;
    *(uint64_t*)0x7fff001fed18 = v5238;

    // 0x142bb7976: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t349;
    *(uint8_t*)0x7fff001fed16 = t350;
    *(uint8_t*)0x7fff001fed15 = t351;
    *(uint8_t*)0x7fff001fed14 = t352;
    *(uint8_t*)0x7fff001fed13 = t353;
    *(uint8_t*)0x7fff001fed12 = t354;
    *(uint8_t*)0x7fff001fed11 = t355;
    *(uint64_t*)0x7fff001fed10 = v5255;

    // 0x142bb79bb: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v5342;

    // 0x142bb79e0: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5395;

    // 0x142bb7a15: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5464;

    // 0x142bb7a62: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5543;

    // 0x142bb7a68: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5562;

    // 0x142bb7ac7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5650;

    // 0x142bb7ad5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t363;
    *(uint8_t*)0x7fff001fedae = t364;
    *(uint8_t*)0x7fff001fedad = t365;
    *(uint8_t*)0x7fff001fedac = t366;
    *(uint8_t*)0x7fff001fedab = t367;
    *(uint8_t*)0x7fff001fedaa = t368;
    *(uint8_t*)0x7fff001feda9 = t369;
    *(uint64_t*)0x7fff001feda8 = v5670;

    // 0x142bb7af0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5699;

    // 0x142bb7b17: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5732;

    // 0x142bb7b21: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5749;

    // 0x142bb7b2f: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5640;

    // 0x142bb7b3e: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5782;

    // 0x142bb7b76: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5831;

    // 0x142bb7b85: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5848;

    // 0x142bb7b89: add qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t300;
    *(uint8_t*)0x7fff001fedb6 = t301;
    *(uint8_t*)0x7fff001fedb5 = t302;
    *(uint8_t*)0x7fff001fedb4 = t303;
    *(uint8_t*)0x7fff001fedb3 = t304;
    *(uint8_t*)0x7fff001fedb2 = t305;
    *(uint8_t*)0x7fff001fedb1 = t306;
    *(uint64_t*)0x7fff001fedb0 = v3761;

    // 0x142bb7bb0: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v5921;

    // 0x142bb7bda: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5972;

    // 0x142bb7bf3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6005;

    // 0x142bb7bfa: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v6020;

    // 0x142bb7c12: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6049;

    // 0x142bb7c8f: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v6193;

    // 0x142bb7c92: mov qword ptr [rax + 8], r8
    *(uint64_t*)0x7fff001fee48 = v6183;

    // 0x142bb7cbe: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6239;

    // 0x142bb7d26: mov qword ptr [r8 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v6372;

    // 0x142bb7d38: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
    *(uint64_t*)0x7fff001feec8 = v6393;

    // 0x142bb7d46: mov qword ptr [r8 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v6414;

    // 0x142bb7d85: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v6467;

    // 0x142bb7d90: mov qword ptr [r8 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6486;

    // 0x142bb7d9e: mov qword ptr [r8 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v6499;

    // 0x142bb7da9: mov qword ptr [r8 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
    *(uint64_t*)0x7fff001fef60 = v6512;

    // 0x142bb7e01: mov qword ptr [r8 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v6583;

    // 0x142bb7e24: mov qword ptr [r8 + 0x150], rbx
    *(uint64_t*)0x7fff001fef90 = v6625;

    // 0x142bb7e6f: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
    *(uint64_t*)0x7fff001fef98 = v6704;

    // 0x142bb7ed6: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6853;

    // 0x142bb7f10: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6918;

    // 0x142bb7f51: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0xef;
    *(uint64_t*)0x7fff001fefe0 = v6973;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x54;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd74;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x44;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7467;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v7475;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v7152;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t398;
    *(uint8_t*)0x7fff001fee96 = t399;
    *(uint8_t*)0x7fff001fee95 = t400;
    *(uint8_t*)0x7fff001fee94 = t401;
    *(uint8_t*)0x7fff001fee93 = t402;
    *(uint8_t*)0x7fff001fee92 = t403;
    *(uint8_t*)0x7fff001fee91 = t404;
    *(uint64_t*)0x7fff001fee90 = v7154;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t405;
    *(uint8_t*)0x7fff001feece = t406;
    *(uint8_t*)0x7fff001feecd = t407;
    *(uint8_t*)0x7fff001feecc = t408;
    *(uint8_t*)0x7fff001feecb = t409;
    *(uint8_t*)0x7fff001feeca = t410;
    *(uint8_t*)0x7fff001feec9 = t411;
    *(uint64_t*)0x7fff001feec8 = v7162;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7220;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v7806;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v7820;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7854;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v7867;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee20 = v7192;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v7929;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v7323;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7945;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v7176;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v7178;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7180;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
    *(uint64_t*)0x7fff001fef60 = v7184;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7186;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint64_t*)0x7fff001fef90 = v7942;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
    *(uint64_t*)0x7fff001fef98 = v7194;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x140407cfd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8216;

    // 0x142b15648: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8249;

    // 0x142b15659: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8270;

    // 0x140a62e81: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v7184;

    // 0x140a62ea4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v8339;

    // 0x140a62ebd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6dfb654815cc3b2a;

    // 0x140a62ed1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8ab6ff44c2f4afa8;

    // 0x140a62ee4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8ab6ff44c2f4afa7;

    // 0x140a62eea: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8417;

    // 0x140a62ef4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8430;

    // 0x140a62ef8: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v8379;

    // 0x140a62f06: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t451;
    *(uint8_t*)0x7fff001fedfa = t452;
    *(uint8_t*)0x7fff001fedf9 = t453;
    *(uint64_t*)0x7fff001fedf8 = v8461;

    // 0x140a62f3b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v8505;

    // 0x140a62f4f: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd5ee8f28432f7a1f;

    // 0x140a62f56: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8547;

    // 0x140a62f69: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd5ee8f28432f7a20;

    // 0x140a62f73: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v8577;

    // 0x140a62f8a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v8331;

    // 0x140a62f9a: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t468;
    *(uint8_t*)0x7fff001fedde = t469;
    *(uint8_t*)0x7fff001feddd = t470;
    *(uint8_t*)0x7fff001feddc = t471;
    *(uint8_t*)0x7fff001feddb = t472;
    *(uint8_t*)0x7fff001fedda = t473;
    *(uint8_t*)0x7fff001fedd9 = t474;
    *(uint64_t*)0x7fff001fedd8 = v8528;

    // 0x140a62fdd: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0xab;
    *(uint8_t*)0x7fff001fec46 = 0x1b;
    *(uint8_t*)0x7fff001fec45 = 0x6c;
    *(uint8_t*)0x7fff001fec44 = 0xd2;
    *(uint8_t*)0x7fff001fec43 = 0x96;
    *(uint8_t*)0x7fff001fec42 = 0x44;
    *(uint8_t*)0x7fff001fec41 = 0x17;
    *(uint64_t*)0x7fff001fec40 = v8705;

    // 0x140a63022: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v8398;

    // 0x140a63033: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8788;

    // 0x140a63043: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8809;

    // 0x140a63067: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v8852;

    // 0x140a63073: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8865;

    // 0x140a6307c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v8878;

    // 0x140a63088: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v8891;

    // 0x140a63097: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t475;
    *(uint8_t*)0x7fff001fec5e = t476;
    *(uint8_t*)0x7fff001fec5d = t477;
    *(uint8_t*)0x7fff001fec5c = t478;
    *(uint8_t*)0x7fff001fec5b = t479;
    *(uint8_t*)0x7fff001fec5a = t480;
    *(uint8_t*)0x7fff001fec59 = t481;
    *(uint64_t*)0x7fff001fec58 = v8904;

    // 0x140a630ae: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8919;

    // 0x140a630bd: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8932;

    // 0x140a630cc: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8945;

    // 0x140a630db: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x60;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v8958;

    // 0x140a630ea: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v8971;

    // 0x140a630f9: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t482;
    *(uint8_t*)0x7fff001fec26 = t483;
    *(uint8_t*)0x7fff001fec25 = t484;
    *(uint8_t*)0x7fff001fec24 = t485;
    *(uint8_t*)0x7fff001fec23 = t486;
    *(uint8_t*)0x7fff001fec22 = t487;
    *(uint8_t*)0x7fff001fec21 = t488;
    *(uint64_t*)0x7fff001fec20 = v8984;

    // 0x140a63108: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t489;
    *(uint8_t*)0x7fff001fec1e = t490;
    *(uint8_t*)0x7fff001fec1d = t491;
    *(uint8_t*)0x7fff001fec1c = t492;
    *(uint8_t*)0x7fff001fec1b = t493;
    *(uint8_t*)0x7fff001fec1a = t494;
    *(uint8_t*)0x7fff001fec19 = t495;
    *(uint64_t*)0x7fff001fec18 = v8997;

    // 0x140a63117: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v9010;

    // 0x140a63126: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t496;
    *(uint8_t*)0x7fff001fec16 = t497;
    *(uint8_t*)0x7fff001fec15 = t498;
    *(uint8_t*)0x7fff001fec14 = t499;
    *(uint8_t*)0x7fff001fec13 = t500;
    *(uint8_t*)0x7fff001fec12 = t501;
    *(uint8_t*)0x7fff001fec11 = t502;
    *(uint64_t*)0x7fff001fec10 = v9023;

    // 0x140a63135: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9036;

    // 0x140a6314a: movdqu xmmword ptr [rdi + r8], xmm3
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x140a6317d: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9130;

    // 0x140a6318b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8917;

    // 0x140a631ce: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9183;

    // 0x140a631ea: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xeb14da;

    // 0x140a631f6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v8212;

    // 0x140a63218: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x1a5cb2c;

    // 0x140a6321f: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0xe5a34d4;

    // 0x140a632ab: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xeb14da;

    // 0x140a632c9: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x1a5cb2c;

    // 0x140a632cf: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xe5a34d4;

    // 0x140a63396: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9869;

    // 0x140a633a8: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v9896;

    // 0x140a633cb: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v9834;

    // 0x140a633e5: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x14da;

    // 0x140a633ef: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0xfbc0;

    // 0x140a6341c: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x3ac;

    // 0x140a63425: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x3c54;

    // 0x140a63431: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0xfff;

    // 0x140a6343e: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0xfff;

    // 0x140a6352d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe6532f5562361a69;

    // 0x140a63533: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10468;

    // 0x140a6353d: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140a6356f: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v10442;

    // 0x140a63584: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x44aac94f4fcd0ca5;

    // 0x140a6358b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10583;

    // 0x140a63595: mov dword ptr [rbp - 0x12c], edx
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140a635dc: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x9562a6480b83fbd6;

    // 0x140a635e2: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10696;

    // 0x140a635ee: mov dword ptr [rbp - 0x124], eax
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140a6361a: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v10756;

    // 0x140a6363d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10795;

    // 0x140a63648: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10749;

    // 0x140a63653: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v10835;

    // 0x140a63690: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t503;
    *(uint8_t*)0x7fff001fed4e = t504;
    *(uint8_t*)0x7fff001fed4d = t505;
    *(uint8_t*)0x7fff001fed4c = t506;
    *(uint8_t*)0x7fff001fed4b = t507;
    *(uint8_t*)0x7fff001fed4a = t508;
    *(uint8_t*)0x7fff001fed49 = t509;
    *(uint64_t*)0x7fff001fed48 = v10897;

    // 0x140a636c1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v10957;

    // 0x140a63745: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t517;
    *(uint8_t*)0x7fff001fecce = t518;
    *(uint8_t*)0x7fff001feccd = t519;
    *(uint8_t*)0x7fff001feccc = t520;
    *(uint8_t*)0x7fff001feccb = t521;
    *(uint8_t*)0x7fff001fecca = t522;
    *(uint8_t*)0x7fff001fecc9 = t523;
    *(uint64_t*)0x7fff001fecc8 = v11112;

    // 0x140a63769: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x2c;
    *(uint8_t*)0x7fff001fec7e = 0x24;
    *(uint8_t*)0x7fff001fec7d = 0xfd;
    *(uint8_t*)0x7fff001fec7c = 0x2b;
    *(uint8_t*)0x7fff001fec7b = 0xde;
    *(uint8_t*)0x7fff001fec7a = 0xfd;
    *(uint8_t*)0x7fff001fec79 = 0xe1;
    *(uint64_t*)0x7fff001fec78 = v11142;

    // 0x140a63776: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x9c;
    *(uint8_t*)0x7fff001fec76 = 0xb0;
    *(uint8_t*)0x7fff001fec75 = 0xfc;
    *(uint8_t*)0x7fff001fec74 = 0x4a;
    *(uint8_t*)0x7fff001fec73 = 0x54;
    *(uint8_t*)0x7fff001fec72 = 0x4e;
    *(uint8_t*)0x7fff001fec71 = 0x97;
    *(uint64_t*)0x7fff001fec70 = v11133;

    // 0x140a637c6: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v11246;

    // 0x140a637d3: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v11273;

    // 0x140a63859: add qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10773;

    // 0x140a63860: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v11442;

    // 0x140a63877: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11465;

    // 0x140a63888: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v11485;

    // 0x140a6389a: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x1bb2b4e6;

    // 0x140a638b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11551;

    // 0x140a638fd: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v11640;

    // 0x140a6391b: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11376;

    // 0x140a63948: mov dword ptr [rsi + rcx], edi
    *(uint32_t*)0x7fff001fece0 = 0x4937cd47;

    // 0x140a63964: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6396a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v11773;

    // 0x140a639f9: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v11944;

    // 0x140a63a2d: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v11149;

    // 0x140a63ab1: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v12145;

    // 0x140a63bca: mov qword ptr [rbp - 0x180], rbx
    *(uint64_t*)0x7fff001fecb0 = v12461;

    // 0x140a63bdf: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v12497;

    // 0x140a63bfb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12530;

    // 0x140a63c3f: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001fece7 = t524;
    *(uint8_t*)0x7fff001fece6 = t525;
    *(uint8_t*)0x7fff001fece5 = t526;
    *(uint8_t*)0x7fff001fece4 = t527;
    *(uint8_t*)0x7fff001fece3 = t528;
    *(uint8_t*)0x7fff001fece2 = t529;
    *(uint8_t*)0x7fff001fece1 = t530;
    *(uint64_t*)0x7fff001fece0 = v12607;

    // 0x140a63c46: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v12620;

    // 0x140a63c8e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x15ffb704c67fd833;

    // 0x140a63cd0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xde50ed11630e9fd4;

    // 0x140a63d12: mov qword ptr [r10 + r11], rcx
    *(uint64_t*)0x7fff001fece0 = v12841;

    // 0x140a63d2f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x47420eccf7d2b850;

    // 0x140a63d72: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v12968;

    // 0x140a63da0: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13028;

    // 0x140a63e16: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13168;

    // 0x140a63e3f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x61e5615fb5e9044c;

    // 0x140a63e45: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v13233;

    // 0x140a63e4f: mov dword ptr [rbp - 0x120], ebx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140a63e94: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8ab27ff9f9392ede;

    // 0x140a63e9a: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v13344;

    // 0x140a63ea8: mov dword ptr [rbp - 0x11c], esi
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140a63eea: mov word ptr [rcx + rax], si
    *(uint16_t*)0x7fff001fece0 = 0xb4e6;

    // 0x140a63f04: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90b7940054faa8b1;

    // 0x140a63f0a: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13454;

    // 0x140a63f19: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140a63f4b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13527;

    // 0x140a63f59: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v13556;

    // 0x140a63f63: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v13058;

    // 0x140a63f70: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v13200;

    // 0x140a6400c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13767;

    // 0x140a64024: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72e95534b929afad;

    // 0x140a6402b: mov dword ptr [rbp - 0x114], r15d
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140a64084: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x400e5281c8bc26fe;

    // 0x140a6408f: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffff88e5a34d3f14eb26;

    // 0x140a640d7: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v13981;

    // 0x140a640fa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5ec772619c9a46ee;

    // 0x140a64142: mov qword ptr [rbx + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v14100;

    // 0x140a64150: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v14126;

    // 0x140a64263: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v14217;

    // 0x140a6427e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v14527;

    // 0x140a64289: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v14527;

    // 0x140a6428c: mov qword ptr [r10 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v14509;

    // 0x140a642b9: cmp qword ptr [rbp - 0x180], 0
    *(bytes<0>*)<sym> = v12461;

    // 0x140a642cb: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v14620;

    // 0x140a642e4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v14649;

    // 0x140a642ee: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v14674;

    // 0x140a64364: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v14846;

    // 0x140a6436f: mov qword ptr [r10 + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v14868;

    // 0x140a643b1: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v14911;

    // 0x140a64419: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t531;
    *(uint8_t*)0x7fff001fee96 = t532;
    *(uint8_t*)0x7fff001fee95 = t533;
    *(uint8_t*)0x7fff001fee94 = t534;
    *(uint8_t*)0x7fff001fee93 = t535;
    *(uint8_t*)0x7fff001fee92 = t536;
    *(uint8_t*)0x7fff001fee91 = t537;
    *(uint64_t*)0x7fff001fee90 = v15044;

    // 0x140a6443b: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v15092;

    // 0x140a64446: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v15112;

    // 0x140a6452d: mov qword ptr [rcx + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t538;
    *(uint8_t*)0x7fff001feece = t539;
    *(uint8_t*)0x7fff001feecd = t540;
    *(uint8_t*)0x7fff001feecc = t541;
    *(uint8_t*)0x7fff001feecb = t542;
    *(uint8_t*)0x7fff001feeca = t543;
    *(uint8_t*)0x7fff001feec9 = t544;
    *(uint64_t*)0x7fff001feec8 = v15155;

    // 0x140a64534: mov qword ptr [rcx + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v15400;

    // 0x140a6453b: mov qword ptr [rcx + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v15392;

    // 0x140a645f0: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x153c051400;

    // 0x140a645f9: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6463e: mov qword ptr [r11 + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v15770;

    // 0x140a646f8: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v15977;

    // 0x140a64746: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
    *(uint64_t*)0x7fff001fef40 = v16071;

    // 0x140a64832: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v16334;

    // 0x140a648b6: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v16473;

    // 0x140a64903: mov qword ptr [r9 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v16542;

    // 0x140a6492f: mov qword ptr [r9 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v16597;

    // 0x140a64950: mov qword ptr [r9 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v16654;

    // 0x140a649e6: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v16801;

    // 0x1404124bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404124c3;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x54;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd74;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x44;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000041f = 0x0;
    *(uint8_t*)0x60000000041e = 0x0;
    *(uint8_t*)0x60000000041d = 0x0;
    *(uint8_t*)0x60000000041c = 0x0;
    *(uint8_t*)0x60000000041b = 0x0;
    *(uint8_t*)0x60000000041a = 0x0;
    *(uint8_t*)0x600000000419 = 0x0;
    *(uint8_t*)0x600000000418 = 0x0;
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint128_t*)0x600000000410 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x60000000042f = 0x0;
    *(uint8_t*)0x60000000042e = 0x0;
    *(uint8_t*)0x60000000042d = 0x0;
    *(uint8_t*)0x60000000042c = 0x0;
    *(uint8_t*)0x60000000042b = 0x0;
    *(uint8_t*)0x60000000042a = 0x0;
    *(uint8_t*)0x600000000429 = 0x0;
    *(uint8_t*)0x600000000428 = 0x0;
    *(uint8_t*)0x600000000427 = 0x0;
    *(uint8_t*)0x600000000426 = 0x0;
    *(uint8_t*)0x600000000425 = 0x0;
    *(uint8_t*)0x600000000424 = 0x0;
    *(uint8_t*)0x600000000423 = 0x0;
    *(uint8_t*)0x600000000422 = 0x0;
    *(uint8_t*)0x600000000421 = 0x0;
    *(uint128_t*)0x600000000420 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x60000000043f = 0x0;
    *(uint8_t*)0x60000000043e = 0x0;
    *(uint8_t*)0x60000000043d = 0x0;
    *(uint8_t*)0x60000000043c = 0x0;
    *(uint8_t*)0x60000000043b = 0x0;
    *(uint8_t*)0x60000000043a = 0x0;
    *(uint8_t*)0x600000000439 = 0x0;
    *(uint8_t*)0x600000000438 = 0x0;
    *(uint8_t*)0x600000000437 = 0x0;
    *(uint8_t*)0x600000000436 = 0x0;
    *(uint8_t*)0x600000000435 = 0x0;
    *(uint8_t*)0x600000000434 = 0x0;
    *(uint8_t*)0x600000000433 = 0x0;
    *(uint8_t*)0x600000000432 = 0x0;
    *(uint8_t*)0x600000000431 = 0x0;
    *(uint128_t*)0x600000000430 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x60000000044f = 0x0;
    *(uint8_t*)0x60000000044e = 0x0;
    *(uint8_t*)0x60000000044d = 0x0;
    *(uint8_t*)0x60000000044c = 0x0;
    *(uint8_t*)0x60000000044b = 0x0;
    *(uint8_t*)0x60000000044a = 0x0;
    *(uint8_t*)0x600000000449 = 0x0;
    *(uint8_t*)0x600000000448 = 0x0;
    *(uint8_t*)0x600000000447 = 0x0;
    *(uint8_t*)0x600000000446 = 0x0;
    *(uint8_t*)0x600000000445 = 0x0;
    *(uint8_t*)0x600000000444 = 0x0;
    *(uint8_t*)0x600000000443 = 0x0;
    *(uint8_t*)0x600000000442 = 0x0;
    *(uint8_t*)0x600000000441 = 0x0;
    *(uint128_t*)0x600000000440 = 0x0;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000045f = 0x0;
    *(uint8_t*)0x60000000045e = 0x0;
    *(uint8_t*)0x60000000045d = 0x0;
    *(uint8_t*)0x60000000045c = 0x0;
    *(uint8_t*)0x60000000045b = 0x0;
    *(uint8_t*)0x60000000045a = 0x0;
    *(uint8_t*)0x600000000459 = 0x0;
    *(uint8_t*)0x600000000458 = 0x0;
    *(uint8_t*)0x600000000457 = 0x0;
    *(uint8_t*)0x600000000456 = 0x0;
    *(uint8_t*)0x600000000455 = 0x0;
    *(uint8_t*)0x600000000454 = 0x0;
    *(uint8_t*)0x600000000453 = 0x0;
    *(uint8_t*)0x600000000452 = 0x0;
    *(uint8_t*)0x600000000451 = 0x0;
    *(uint128_t*)0x600000000450 = 0x0;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint8_t*)0x60000000046f = 0x0;
    *(uint8_t*)0x60000000046e = 0x0;
    *(uint8_t*)0x60000000046d = 0x0;
    *(uint8_t*)0x60000000046c = 0x0;
    *(uint8_t*)0x60000000046b = 0x0;
    *(uint8_t*)0x60000000046a = 0x0;
    *(uint8_t*)0x600000000469 = 0x0;
    *(uint8_t*)0x600000000468 = 0x0;
    *(uint8_t*)0x600000000467 = 0x0;
    *(uint8_t*)0x600000000466 = 0x0;
    *(uint8_t*)0x600000000465 = 0x0;
    *(uint8_t*)0x600000000464 = 0x0;
    *(uint8_t*)0x600000000463 = 0x0;
    *(uint8_t*)0x600000000462 = 0x0;
    *(uint8_t*)0x600000000461 = 0x0;
    *(uint128_t*)0x600000000460 = 0x0;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint8_t*)0x60000000047f = 0x0;
    *(uint8_t*)0x60000000047e = 0x0;
    *(uint8_t*)0x60000000047d = 0x0;
    *(uint8_t*)0x60000000047c = 0x0;
    *(uint8_t*)0x60000000047b = 0x0;
    *(uint8_t*)0x60000000047a = 0x0;
    *(uint8_t*)0x600000000479 = 0x0;
    *(uint8_t*)0x600000000478 = 0x0;
    *(uint8_t*)0x600000000477 = 0x0;
    *(uint8_t*)0x600000000476 = 0x0;
    *(uint8_t*)0x600000000475 = 0x0;
    *(uint8_t*)0x600000000474 = 0x0;
    *(uint8_t*)0x600000000473 = 0x0;
    *(uint8_t*)0x600000000472 = 0x0;
    *(uint8_t*)0x600000000471 = 0x0;
    *(uint128_t*)0x600000000470 = 0x0;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint8_t*)0x600000000483 = 0x0;
    *(uint8_t*)0x600000000482 = 0x0;
    *(uint8_t*)0x600000000481 = 0x0;
    *(uint128_t*)0x600000000480 = 0x0;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x600000000493 = 0x0;
    *(uint8_t*)0x600000000492 = 0x0;
    *(uint8_t*)0x600000000491 = 0x0;
    *(uint8_t*)0x600000000490 = 0x0;
    *(uint8_t*)0x60000000048f = 0x0;
    *(uint8_t*)0x60000000048e = 0x0;
    *(uint8_t*)0x60000000048d = 0x0;
    *(uint8_t*)0x60000000048c = 0x0;
    *(uint8_t*)0x60000000048b = 0x0;
    *(uint8_t*)0x60000000048a = 0x0;
    *(uint8_t*)0x600000000489 = 0x0;
    *(uint8_t*)0x600000000488 = 0x0;
    *(uint8_t*)0x600000000487 = 0x0;
    *(uint8_t*)0x600000000486 = 0x0;
    *(uint8_t*)0x600000000485 = 0x0;
    *(uint128_t*)0x600000000484 = 0x0;

    // 0x1404124cb: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1404124d0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v17341;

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
    *(uint64_t*)0x7fff001fee70 = v17349;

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
    *(uint64_t*)0x7fff001fee88 = v17026;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v17028;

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
    *(uint8_t*)0x7fff001feecf = t566;
    *(uint8_t*)0x7fff001feece = t567;
    *(uint8_t*)0x7fff001feecd = t568;
    *(uint8_t*)0x7fff001feecc = t569;
    *(uint8_t*)0x7fff001feecb = t570;
    *(uint8_t*)0x7fff001feeca = t571;
    *(uint8_t*)0x7fff001feec9 = t572;
    *(uint64_t*)0x7fff001feec8 = v17036;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v17094;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v17680;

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
    *(uint64_t*)0x7fff001fee30 = v17694;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v17728;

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
    *(uint64_t*)0x7fff001fee28 = v17741;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee20 = v17066;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v17803;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v17197;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v17819;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t573;
    *(uint8_t*)0x7fff001fef3e = t574;
    *(uint8_t*)0x7fff001fef3d = t575;
    *(uint8_t*)0x7fff001fef3c = t576;
    *(uint8_t*)0x7fff001fef3b = t577;
    *(uint8_t*)0x7fff001fef3a = t578;
    *(uint8_t*)0x7fff001fef39 = t579;
    *(uint64_t*)0x7fff001fef38 = v17050;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t580;
    *(uint8_t*)0x7fff001fef46 = t581;
    *(uint8_t*)0x7fff001fef45 = t582;
    *(uint8_t*)0x7fff001fef44 = t583;
    *(uint8_t*)0x7fff001fef43 = t584;
    *(uint8_t*)0x7fff001fef42 = t585;
    *(uint8_t*)0x7fff001fef41 = t586;
    *(uint64_t*)0x7fff001fef40 = v17052;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v17054;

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
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
    *(uint64_t*)0x7fff001fef60 = v17058;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v17060;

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
    *(uint64_t*)0x7fff001fef90 = v17816;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint64_t*)0x7fff001fef98 = v17068;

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
    *(uint64_t*)0x7fff001fefb0 = v17193;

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

    // 0x1404124da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v18090;

    // 0x140ff27ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v18123;

    // 0x140ff27bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v18144;

    // 0x141d848ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v17058;

    // 0x141d84929: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8d9811bb0622f084;

    // 0x141d849cf: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v18333;

    // 0x141d849f7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18469;

    // 0x141d84a02: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v18378;

    // 0x141d84a45: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v18237;

    // 0x141d84a5d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe237347d749f454e;

    // 0x141d84a65: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v18617;

    // 0x141d84a7d: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v18636;

    // 0x141d84a9a: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18662;

    // 0x141d84ac7: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v18709;

    // 0x141d84ad6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t594;
    *(uint8_t*)0x7fff001fedb6 = t595;
    *(uint8_t*)0x7fff001fedb5 = t596;
    *(uint8_t*)0x7fff001fedb4 = t597;
    *(uint8_t*)0x7fff001fedb3 = t598;
    *(uint8_t*)0x7fff001fedb2 = t599;
    *(uint8_t*)0x7fff001fedb1 = t600;
    *(uint64_t*)0x7fff001fedb0 = v18736;

    // 0x141d84ade: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v18755;

    // 0x141d84aea: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v18768;

    // 0x141d84af6: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18781;

    // 0x141d84aff: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t601;
    *(uint8_t*)0x7fff001fed96 = t602;
    *(uint8_t*)0x7fff001fed95 = t603;
    *(uint8_t*)0x7fff001fed94 = t604;
    *(uint8_t*)0x7fff001fed93 = t605;
    *(uint8_t*)0x7fff001fed92 = t606;
    *(uint8_t*)0x7fff001fed91 = t607;
    *(uint64_t*)0x7fff001fed90 = v18794;

    // 0x141d84b0e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v18807;

    // 0x141d84b1d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v18820;

    // 0x141d84b2c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t608;
    *(uint8_t*)0x7fff001fecbe = t609;
    *(uint8_t*)0x7fff001fecbd = t610;
    *(uint8_t*)0x7fff001fecbc = t611;
    *(uint8_t*)0x7fff001fecbb = t612;
    *(uint8_t*)0x7fff001fecba = t613;
    *(uint8_t*)0x7fff001fecb9 = t614;
    *(uint64_t*)0x7fff001fecb8 = v18833;

    // 0x141d84b3b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18846;

    // 0x141d84b4a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v18859;

    // 0x141d84b59: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v18872;

    // 0x141d84bbb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3bb76bb2a218f73d;

    // 0x141d84bcf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3bb76bb2a218f73e;

    // 0x141d84bd6: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v18996;

    // 0x141d84bea: cmp r11, rax
    *(bytes<0>*)<sym> = 0x65d8cedfaacbda2c;

    // 0x141d84bf1: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v19026;

    // 0x141d84c02: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141d84c11: cmp r11, rax
    *(bytes<0>*)<sym> = 0x65d8cedfaacbda2b;

    // 0x141d84c1a: mov dword ptr [rbp - 0xcc], ecx
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141d84c5a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3;
    *(uint64_t*)0x7fff001fede8 = v19124;

    // 0x141d84c89: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v18086;

    // 0x141d84ce7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xefa07a07323b520c;

    // 0x141d84cee: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x141d84d04: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v19229;

    // 0x141d84d2a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v19285;

    // 0x141d84d3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x24dd57531806ac63;

    // 0x141d84d53: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141d84d91: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe1b5af4e92d882ba;

    // 0x141d84d97: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141d84da5: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141d84dac: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v19545;

    // 0x141d84dce: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v19591;

    // 0x141d84de2: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v19065;

    // 0x141d84ef0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4c068ba7e6d01090;

    // 0x141d84ef7: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19940;

    // 0x141d84f16: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v19973;

    // 0x141d84f2f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v20002;

    // 0x141d84f3f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v20029;

    // 0x141d84f4a: mov qword ptr [r14 + rdi], rbx
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x1;
    *(uint8_t*)0x7fff001ff143 = 0x40;
    *(uint8_t*)0x7fff001ff142 = 0x30;
    *(uint8_t*)0x7fff001ff141 = 0x33;
    *(uint64_t*)0x7fff001ff140 = v19711;

    // 0x141d84fd9: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v20191;

    // 0x141d85062: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v20342;

    // 0x141d850c4: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v20456;

    // 0x141d850d9: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v20485;

    // 0x141d850ed: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v20064;

    // 0x141d8518d: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v20686;

    // 0x141d8519b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x50;
    *(uint8_t*)0x7fff001fecc6 = 0x35;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x90;
    *(uint8_t*)0x7fff001fecc3 = 0x8b;
    *(uint8_t*)0x7fff001fecc2 = 0xaf;
    *(uint8_t*)0x7fff001fecc1 = 0xaa;
    *(uint64_t*)0x7fff001fecc0 = v20706;

    // 0x141d851b3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20735;

    // 0x141d851ba: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x59;
    *(uint8_t*)0x7fff001fecce = 0x97;
    *(uint8_t*)0x7fff001feccd = 0x74;
    *(uint8_t*)0x7fff001feccc = 0xdd;
    *(uint8_t*)0x7fff001feccb = 0x65;
    *(uint8_t*)0x7fff001fecca = 0x32;
    *(uint8_t*)0x7fff001fecc9 = 0x26;
    *(uint64_t*)0x7fff001fecc8 = v20750;

    // 0x141d851c4: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v20769;

    // 0x141d851d3: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v20805;

    // 0x141d851fc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20854;

    // 0x141d8521c: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141d85261: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v20965;

    // 0x141d852a4: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v21045;

    // 0x141d852e5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v21140;

    // 0x141d852f7: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v20871;

    // 0x141d853d9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v21435;

    // 0x141d85424: mov qword ptr [rdi + rcx], r13
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x60;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x4;
    *(uint64_t*)0x7fff001ff048 = v21505;

    // 0x141d8543e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfd40b0fae3434b0f;

    // 0x141d85480: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v21621;

    // 0x141d854be: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v21568;

    // 0x141d854c9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v21726;

    // 0x141d8553c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v21854;

    // 0x141d855bf: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v21957;

    // 0x141d855f1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22038;

    // 0x141d85647: mov qword ptr [r10], r12
    *(uint64_t*)0x7fff001fee40 = v21726;

    // 0x141d8564a: mov qword ptr [r10 + 8], r15
    *(uint64_t*)0x7fff001fee48 = v21876;

    // 0x141d8564e: mov qword ptr [r10 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v22080;

    // 0x141d856bf: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t615;
    *(uint8_t*)0x7fff001fee96 = t616;
    *(uint8_t*)0x7fff001fee95 = t617;
    *(uint8_t*)0x7fff001fee94 = t618;
    *(uint8_t*)0x7fff001fee93 = t619;
    *(uint8_t*)0x7fff001fee92 = t620;
    *(uint8_t*)0x7fff001fee91 = t621;
    *(uint64_t*)0x7fff001fee90 = v22274;

    // 0x141d85732: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v22358;

    // 0x141d85787: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v22431;

    // 0x141d857b2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v22493;

    // 0x141d857d1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v22543;

    // 0x141d857e9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v22576;

    // 0x141d85804: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v22611;

    // 0x141d8581c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v22644;

    // 0x141d8586a: mov qword ptr [rdi + 0xe8], r12
    *(uint64_t*)0x7fff001fef28 = v22722;

    // 0x141d858ef: mov qword ptr [rdi + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v22863;

    // 0x141d8597d: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t622;
    *(uint8_t*)0x7fff001fef46 = t623;
    *(uint8_t*)0x7fff001fef45 = t624;
    *(uint8_t*)0x7fff001fef44 = t625;
    *(uint8_t*)0x7fff001fef43 = t626;
    *(uint8_t*)0x7fff001fef42 = t627;
    *(uint8_t*)0x7fff001fef41 = t628;
    *(uint64_t*)0x7fff001fef40 = v22988;

    // 0x141d859ab: mov qword ptr [rdi + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23023;

    // 0x141d85a1d: mov qword ptr [rbx + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23107;

    // 0x141d85a59: mov qword ptr [rbx + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v23169;

    // 0x141d85a9c: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v23260;

    // 0x141d85b0c: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v23387;

    // 0x140ed324f: push rbp
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v23536;

    // 0x140ed326a: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v23565;

    // 0x140ed3292: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27ac9c71e671328;

    // 0x140ed3299: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v23606;

    // 0x140ed32ad: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v23625;

    // 0x140ed32cb: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v23563;

    // 0x140ed32d5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v23687;

    // 0x140ed32e5: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v23578;

    // 0x140ed32e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc4ecc0cd19eeb2e0;

    // 0x140ed32f2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v23734;

    // 0x140ed330a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v23760;

    // 0x140ed3327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v23799;

    // 0x140ed3354: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v23824;

    // 0x140ed335a: cmp eax, 1
    *(bytes<0>*)<sym> = 0x5b1f;

    // 0x140ed3366: cmp edx, eax
    *(bytes<0>*)<sym> = 0x5b20;

    // 0x140ed3472: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v24256;

    // 0x140ed3481: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v24281;

    // 0x140ed3488: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v23526;

    // 0x140ed3491: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v24307;

    // 0x140ed34ac: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v24335;

    // 0x140ed34c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v24357;

    // 0x140ed34d5: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x140ed34dc: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ed3510: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3516: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed35d4: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x516e;

    // 0x140ed35e2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v24811;

    // 0x140ed361d: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3626: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3644: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36b6: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x6000;

    // 0x140ed3711: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x7533;

    // 0x140ed3718: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x2200;

    // 0x140ed3778: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x18c0;

    // 0x140ed377f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6c77;

    // 0x140ed3810: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff6b6000;

    // 0x140ed381b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff120000;

    // 0x140ed3826: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x523f;

    // 0x140ed385f: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xd16e;

    // 0x140ed3894: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x32a;

    // 0x140ed38fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v26077;

    // 0x140ed3914: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfc985b20;

    // 0x140ed3934: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed393d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v26225;

    // 0x140ed3948: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v26238;

    // 0x140ed3956: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v26251;

    // 0x140ed3964: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v26264;

    // 0x140ed397a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v26281;

    // 0x140ed3980: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed39bf: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed39c9: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140ed3a17: cmp bl, sil
    *(bytes<0>*)<sym> = 0xa;

    // 0x140ed3a20: cmp bl, dl
    *(bytes<0>*)<sym> = 0x14;

    // 0x140ed3a34: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v26584;

    // 0x140ed3a50: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v26625;

    // 0x140ed3a65: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xe300;

    // 0x140ed3a70: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ab5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v26741;

    // 0x140ed3ac2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ae3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v26851;

    // 0x140ed3aed: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3af6: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3b73: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v27042;

    // 0x140ed3ba1: cmp eax, 1
    *(bytes<0>*)<sym> = 0x64f1;

    // 0x140ed3bb0: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v27137;

    // 0x140ed3c60: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v27337;

    // 0x140ed3c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v27352;

    // 0x140ed3c93: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3cb6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3cbd: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ce1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v27549;

    // 0x140ed3d02: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v27586;

    // 0x140ed3def: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v27982;

    // 0x140ed3e11: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v28029;

    // 0x140ed3e37: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x30f;

    // 0x140ed3e8d: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0xfebe;

    // 0x140ed3ea0: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v28185;

    // 0x140ed3f0a: cmp word ptr [rbp - 0x90], cx
    *(bytes<0>*)<sym> = 0xfd33;

    // 0x140ed3f18: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x2cd;

    // 0x140ed3f2c: cmp bx, cx
    *(bytes<0>*)<sym> = 0xfee7;

    // 0x140ed3f35: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x119;

    // 0x140ed3f6b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v28631;

    // 0x140ed4076: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v28832;

    // 0x140ed40a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x74f001129119ff3a;

    // 0x140ed40fc: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v29060;

    // 0x140ed41c2: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v29292;

    // 0x140ed41c9: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v29005;

    // 0x140ed41e9: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v29340;

    // 0x140ed4235: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5e60b761eb6066;

    // 0x140ed4264: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v29488;

    // 0x140ed4272: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v29517;

    // 0x140ed434d: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v29768;

    // 0x140ed43af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xec4ed46e297663cd;

    // 0x140ed43e3: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v29941;

    // 0x140ed43f4: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v29970;

    // 0x140ed4401: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v29800;

    // 0x140ed442f: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v30049;

    // 0x140ed4458: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v30096;

    // 0x140ed44d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v30245;

    // 0x140ed44ee: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92cbfc331c5ce615;

    // 0x140ed452c: mov dword ptr [rsi + rcx], r12d
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x52;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint32_t*)0x600000000400 = 0x52005c;

    // 0x140ed4544: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa1148f36e2e2dfd8;

    // 0x140ed4586: cmp r15, rax
    *(bytes<0>*)<sym> = 0x848ceba84f0682ff;

    // 0x140ed46bd: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v30812;

    // 0x140ed46f2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v30886;

    // 0x140ed4709: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v30920;

    // 0x140ed4784: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x2a;

    // 0x140ed478e: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47b3: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47c7: mov qword ptr [r11 + rdi], r10
    *(uint64_t*)0x7fff001fedc8 = v31121;

    // 0x140ed47cb: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47d1: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v30894;

    // 0x140ed47d4: mov qword ptr [rdx + 8], r9
    *(uint64_t*)0x7fff001fee48 = v30952;

    // 0x140ed482c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v30938;

    // 0x140ed4833: mov qword ptr [r9 + 0x30], rsi
    *(uint64_t*)0x7fff001fee70 = v31270;

    // 0x140ed4904: cmp eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xf593;

    // 0x140ed497b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v31679;

    // 0x140ed4990: mov qword ptr [r14 + 0xe8], rsi
    *(uint64_t*)0x7fff001fef28 = v31719;

    // 0x140ed4b68: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v32159;

    // 0x140ed4bed: mov qword ptr [rax + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v32337;

    // 0x140ed4c8e: mov qword ptr [r15 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v32492;

    // 0x140ed4cb8: mov qword ptr [r15 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v32553;

    // 0x140ed4cfa: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v32648;

    // 0x140ed324f: push rbp
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v32771;

    // 0x140ed326a: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v32800;

    // 0x140ed3292: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27ac9c71e671328;

    // 0x140ed3299: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v32841;

    // 0x140ed32ad: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v32860;

    // 0x140ed32cb: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v32798;

    // 0x140ed32d5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v32922;

    // 0x140ed32e5: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v32813;

    // 0x140ed32e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc4ecc0cd19eeb2e0;

    // 0x140ed32f2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v32969;

    // 0x140ed330a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v32995;

    // 0x140ed3327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v33034;

    // 0x140ed3354: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v33059;

    // 0x140ed335a: cmp eax, 1
    *(bytes<0>*)<sym> = 0x5b1f;

    // 0x140ed3366: cmp edx, eax
    *(bytes<0>*)<sym> = 0x5b20;

    // 0x140ed3472: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v33491;

    // 0x140ed3481: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v33516;

    // 0x140ed3488: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v32761;

    // 0x140ed3491: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v33542;

    // 0x140ed34ac: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v33570;

    // 0x140ed34c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v33592;

    // 0x140ed34d5: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x140ed34dc: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ed3510: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3516: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed35d4: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x516e;

    // 0x140ed35e2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v34046;

    // 0x140ed361d: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3626: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3644: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36b6: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x6000;

    // 0x140ed3711: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x7533;

    // 0x140ed3718: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x2200;

    // 0x140ed3778: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x18c0;

    // 0x140ed377f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6c77;

    // 0x140ed3810: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff6b6000;

    // 0x140ed381b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff120000;

    // 0x140ed3826: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x523f;

    // 0x140ed385f: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xd16e;

    // 0x140ed3894: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x32a;

    // 0x140ed38fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v35312;

    // 0x140ed3914: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x985b20;

    // 0x140ed3934: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ed393d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v35460;

    // 0x140ed3948: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v35473;

    // 0x140ed3956: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v35486;

    // 0x140ed3964: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v35499;

    // 0x140ed397a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v35516;

    // 0x140ed3980: test edx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ed39bf: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed39c9: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140ed3a17: cmp bl, sil
    *(bytes<0>*)<sym> = 0xa;

    // 0x140ed3a20: cmp bl, dl
    *(bytes<0>*)<sym> = 0x14;

    // 0x140ed3a34: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v35819;

    // 0x140ed3a50: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v35860;

    // 0x140ed3a65: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xe300;

    // 0x140ed3a70: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ab5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v35976;

    // 0x140ed3ac2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x140ed3ae3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v36086;

    // 0x140ed3aed: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3af6: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3b73: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v36277;

    // 0x140ed3ba1: cmp eax, 1
    *(bytes<0>*)<sym> = 0x166f3;

    // 0x140ed3bb0: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v36372;

    // 0x140ed3c60: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v36572;

    // 0x140ed3c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v36587;

    // 0x140ed3c93: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x140ed3cb6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3cbd: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ce1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v36784;

    // 0x140ed3d02: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v36821;

    // 0x140ed3def: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v37217;

    // 0x140ed3e11: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v37264;

    // 0x140ed3e37: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x10d;

    // 0x140ed3e8d: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0xfadc;

    // 0x140ed3ea0: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v37420;

    // 0x140ed3f0a: cmp word ptr [rbp - 0x90], cx
    *(bytes<0>*)<sym> = 0x53;

    // 0x140ed3f18: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x7ad;

    // 0x140ed3f2c: cmp bx, cx
    *(bytes<0>*)<sym> = 0x1e7;

    // 0x140ed3f35: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x619;

    // 0x140ed3f6b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v37866;

    // 0x140ed4076: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v38067;

    // 0x140ed40a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xab423e53122057a2;

    // 0x140ed40fc: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v38295;

    // 0x140ed41c2: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v38527;

    // 0x140ed41c9: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v38240;

    // 0x140ed41e9: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v38575;

    // 0x140ed4235: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5e60b761eb6066;

    // 0x140ed4264: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v38723;

    // 0x140ed4272: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v38752;

    // 0x140ed434d: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v39003;

    // 0x140ed43af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2463abf654819fa4;

    // 0x140ed43e3: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v39176;

    // 0x140ed43f4: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v39205;

    // 0x140ed4401: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v39035;

    // 0x140ed442f: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v39284;

    // 0x140ed4458: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v39331;

    // 0x140ed44d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v39480;

    // 0x140ed44ee: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92cbfc331c5ce615;

    // 0x140ed452c: mov dword ptr [rsi + rcx], r12d
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x67;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x65;
    *(uint32_t*)0x600000000404 = 0x670065;

    // 0x140ed4544: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa1148f36e2e2dfd8;

    // 0x140ed4586: cmp r15, rax
    *(bytes<0>*)<sym> = 0x848ceba84f0682ff;

    // 0x140ed46bd: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v40047;

    // 0x140ed46f2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v40121;

    // 0x140ed4709: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v40155;

    // 0x140ed4784: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x2a;

    // 0x140ed478e: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47b3: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47c7: mov qword ptr [r11 + rdi], r10
    *(uint64_t*)0x7fff001fedc8 = v40356;

    // 0x140ed47cb: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47d1: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v40129;

    // 0x140ed47d4: mov qword ptr [rdx + 8], r9
    *(uint64_t*)0x7fff001fee48 = v40187;

    // 0x140ed482c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v40173;

    // 0x140ed4833: mov qword ptr [r9 + 0x30], rsi
    *(uint64_t*)0x7fff001fee70 = v40505;

    // 0x140ed4904: cmp eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xfffef593;

    // 0x140ed497b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v40914;

    // 0x140ed4990: mov qword ptr [r14 + 0xe8], rsi
    *(uint64_t*)0x7fff001fef28 = v40954;

    // 0x140ed4b68: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v41394;

    // 0x140ed4bed: mov qword ptr [rax + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v41572;

    // 0x140ed4c8e: mov qword ptr [r15 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v41727;

    // 0x140ed4cb8: mov qword ptr [r15 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v41788;

    // 0x140ed4cfa: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v41883;

    // 0x140ed324f: push rbp
    *(uint8_t*)0x7fff001fee37 = t643;
    *(uint8_t*)0x7fff001fee36 = t644;
    *(uint8_t*)0x7fff001fee35 = t645;
    *(uint8_t*)0x7fff001fee34 = t646;
    *(uint8_t*)0x7fff001fee33 = t647;
    *(uint8_t*)0x7fff001fee32 = t648;
    *(uint8_t*)0x7fff001fee31 = t649;
    *(uint64_t*)0x7fff001fee30 = v42006;

    // 0x140ed326a: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v42035;

    // 0x140ed3292: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27ac9c71e671328;

    // 0x140ed3299: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v42076;

    // 0x140ed32ad: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v42095;

    // 0x140ed32cb: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v42033;

    // 0x140ed32d5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v42157;

    // 0x140ed32e5: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v42048;

    // 0x140ed32e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc4ecc0cd19eeb2e0;

    // 0x140ed32f2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v42204;

    // 0x140ed330a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v42230;

    // 0x140ed3327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v42269;

    // 0x140ed3354: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v42294;

    // 0x140ed335a: cmp eax, 1
    *(bytes<0>*)<sym> = 0x5b1f;

    // 0x140ed3366: cmp edx, eax
    *(bytes<0>*)<sym> = 0x5b20;

    // 0x140ed3472: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v42726;

    // 0x140ed3481: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v42751;

    // 0x140ed3488: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v41996;

    // 0x140ed3491: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v42777;

    // 0x140ed34ac: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v42805;

    // 0x140ed34c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v42827;

    // 0x140ed34d5: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x140ed34dc: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ed3510: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3516: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed35d4: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x516e;

    // 0x140ed35e2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v43281;

    // 0x140ed361d: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3626: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3644: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36b6: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x6000;

    // 0x140ed3711: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x7533;

    // 0x140ed3718: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x2200;

    // 0x140ed3778: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x18c0;

    // 0x140ed377f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6c77;

    // 0x140ed3810: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff6b6000;

    // 0x140ed381b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff120000;

    // 0x140ed3826: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x523f;

    // 0x140ed385f: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xd16e;

    // 0x140ed3894: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x32a;

    // 0x140ed38fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v44547;

    // 0x140ed3914: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x985b20;

    // 0x140ed3934: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ed393d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v44695;

    // 0x140ed3948: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v44708;

    // 0x140ed3956: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v44721;

    // 0x140ed3964: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v44734;

    // 0x140ed397a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v44751;

    // 0x140ed3980: test edx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ed39bf: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed39c9: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140ed3a17: cmp bl, sil
    *(bytes<0>*)<sym> = 0xa;

    // 0x140ed3a20: cmp bl, dl
    *(bytes<0>*)<sym> = 0x14;

    // 0x140ed3a34: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v45054;

    // 0x140ed3a50: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v45095;

    // 0x140ed3a65: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xe300;

    // 0x140ed3a70: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ab5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v45211;

    // 0x140ed3ac2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140ed3ae3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v45321;

    // 0x140ed3aed: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3af6: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3b73: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v45512;

    // 0x140ed3ba1: cmp eax, 1
    *(bytes<0>*)<sym> = 0x91a1;

    // 0x140ed3bb0: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v45607;

    // 0x140ed3c60: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v45807;

    // 0x140ed3c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v45822;

    // 0x140ed3c93: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140ed3cb6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3cbd: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ce1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v46019;

    // 0x140ed3d02: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v46056;

    // 0x140ed3def: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v46452;

    // 0x140ed3e11: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v46499;

    // 0x140ed3e37: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xfe5f;

    // 0x140ed3e8d: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x140ed3ea0: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v46655;

    // 0x140ed3f0a: cmp word ptr [rbp - 0x90], cx
    *(bytes<0>*)<sym> = 0xffee;

    // 0x140ed3f18: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x12;

    // 0x140ed3f2c: cmp bx, cx
    *(bytes<0>*)<sym> = 0xffdc;

    // 0x140ed3f35: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x24;

    // 0x140ed3f6b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v47101;

    // 0x140ed4076: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v47302;

    // 0x140ed40a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xba60090092c0191a;

    // 0x140ed40fc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v47530;

    // 0x140ed41c2: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v47762;

    // 0x140ed41c9: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v47475;

    // 0x140ed41e9: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v47810;

    // 0x140ed4235: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5e60b761eb6066;

    // 0x140ed4264: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v47958;

    // 0x140ed4272: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v47987;

    // 0x140ed434d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v48238;

    // 0x140ed43af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8b09f27bb3e3329c;

    // 0x140ed43e3: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v48411;

    // 0x140ed43f4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xcd;
    *(uint8_t*)0x7fff001fed26 = 0xce;
    *(uint8_t*)0x7fff001fed25 = 0x89;
    *(uint8_t*)0x7fff001fed24 = 0x71;
    *(uint8_t*)0x7fff001fed23 = 0x3e;
    *(uint8_t*)0x7fff001fed22 = 0x6;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v48440;

    // 0x140ed4401: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v48270;

    // 0x140ed442f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v48519;

    // 0x140ed4458: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v48566;

    // 0x140ed44d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v48715;

    // 0x140ed44ee: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92cbfc331c5ce615;

    // 0x140ed452c: mov dword ptr [rsi + rcx], r12d
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x73;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x69;
    *(uint32_t*)0x600000000408 = 0x730069;

    // 0x140ed4544: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa1148f36e2e2dfd8;

    // 0x140ed4586: cmp r15, rax
    *(bytes<0>*)<sym> = 0x848ceba84f0682ff;

    // 0x140ed46bd: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v49282;

    // 0x140ed46f2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v49356;

    // 0x140ed4709: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v49390;

    // 0x140ed4784: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x2a;

    // 0x140ed478e: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47b3: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47c7: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v49591;

    // 0x140ed47cb: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed47d1: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0x69;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x30;
    *(uint8_t*)0x7fff001fee42 = 0x4a;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v49364;

    // 0x140ed47d4: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v49422;

    // 0x140ed482c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v49408;

    // 0x140ed4833: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v49740;

    // 0x140ed4904: cmp eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xf593;

    // 0x140ed497b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v50149;

    // 0x140ed4990: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x60;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x4;
    *(uint64_t*)0x7fff001fef28 = v50189;

    // 0x140ed4b68: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v50629;

    // 0x140ed4bed: mov qword ptr [rax + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0xc;
    *(uint8_t*)0x7fff001fef36 = 0x5;
    *(uint8_t*)0x7fff001fef35 = 0xc;
    *(uint8_t*)0x7fff001fef34 = 0xd3;
    *(uint8_t*)0x7fff001fef33 = 0x2c;
    *(uint8_t*)0x7fff001fef32 = 0xe0;
    *(uint8_t*)0x7fff001fef31 = 0xde;
    *(uint64_t*)0x7fff001fef30 = v50807;

    // 0x140ed4c8e: mov qword ptr [r15 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v50962;

    // 0x140ed4cb8: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0xcf;
    *(uint8_t*)0x7fff001fef9e = 0xb8;
    *(uint8_t*)0x7fff001fef9d = 0xca;
    *(uint8_t*)0x7fff001fef9c = 0xc5;
    *(uint8_t*)0x7fff001fef9b = 0x95;
    *(uint8_t*)0x7fff001fef9a = 0xd3;
    *(uint8_t*)0x7fff001fef99 = 0xa0;
    *(uint64_t*)0x7fff001fef98 = v51023;

    // 0x140ed4cfa: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x53;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0x16;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x98;
    *(uint8_t*)0x7fff001fefd9 = 0xab;
    *(uint64_t*)0x7fff001fefd8 = v51118;

    // 0x140ed324f: push rbp
    *(uint8_t*)0x7fff001fee37 = t650;
    *(uint8_t*)0x7fff001fee36 = t651;
    *(uint8_t*)0x7fff001fee35 = t652;
    *(uint8_t*)0x7fff001fee34 = t653;
    *(uint8_t*)0x7fff001fee33 = t654;
    *(uint8_t*)0x7fff001fee32 = t655;
    *(uint8_t*)0x7fff001fee31 = t656;
    *(uint64_t*)0x7fff001fee30 = v51241;

    // 0x140ed326a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v51270;

    // 0x140ed3292: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27ac9c71e671328;

    // 0x140ed3299: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v51311;

    // 0x140ed32ad: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v51330;

    // 0x140ed32cb: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v51268;

    // 0x140ed32d5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v51392;

    // 0x140ed32e5: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x53;
    *(uint8_t*)0x7fff001fedf6 = 0xdc;
    *(uint8_t*)0x7fff001fedf5 = 0x16;
    *(uint8_t*)0x7fff001fedf4 = 0xdd;
    *(uint8_t*)0x7fff001fedf3 = 0xb2;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0xab;
    *(uint64_t*)0x7fff001fedf0 = v51283;

    // 0x140ed32e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc4ecc0cd19eeb2e0;

    // 0x140ed32f2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v51439;

    // 0x140ed330a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x2;
    *(uint64_t*)0x7fff001fedf8 = v51465;

    // 0x140ed3327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v51504;

    // 0x140ed3354: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v51529;

    // 0x140ed335a: cmp eax, 1
    *(bytes<0>*)<sym> = 0x5b1f;

    // 0x140ed3366: cmp edx, eax
    *(bytes<0>*)<sym> = 0x5b20;

    // 0x140ed3472: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v51961;

    // 0x140ed3481: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v51986;

    // 0x140ed3488: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v51231;

    // 0x140ed3491: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v52012;

    // 0x140ed34ac: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v52040;

    // 0x140ed34c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xbb;
    *(uint8_t*)0x7fff001fed86 = 0x2f;
    *(uint8_t*)0x7fff001fed85 = 0x9e;
    *(uint8_t*)0x7fff001fed84 = 0xed;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0xb9;
    *(uint8_t*)0x7fff001fed81 = 0x4a;
    *(uint64_t*)0x7fff001fed80 = v52062;

    // 0x140ed34d5: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x140ed34dc: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ed3510: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3516: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed353f: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140ed354b: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140ed355b: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140ed35bb: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x1533;

    // 0x140ed35d1: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0xb2990e92;

    // 0x140ed35d4: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x516e;

    // 0x140ed35e2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v52516;

    // 0x140ed361d: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3626: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3644: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed36b6: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x6000;

    // 0x140ed3711: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x7533;

    // 0x140ed3718: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x2200;

    // 0x140ed3778: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x18c0;

    // 0x140ed377f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6c77;

    // 0x140ed3810: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff6b6000;

    // 0x140ed381b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff120000;

    // 0x140ed3826: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x523f;

    // 0x140ed385f: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xd16e;

    // 0x140ed3894: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x32a;

    // 0x140ed38fa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc;
    *(uint8_t*)0x7fff001fedde = 0x5;
    *(uint8_t*)0x7fff001feddd = 0xc;
    *(uint8_t*)0x7fff001feddc = 0xd3;
    *(uint8_t*)0x7fff001feddb = 0x2c;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0xde;
    *(uint64_t*)0x7fff001fedd8 = v53782;

    // 0x140ed3914: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x985b20;

    // 0x140ed3934: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ed393d: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x1a;
    *(uint8_t*)0x7fff001fedbe = 0x69;
    *(uint8_t*)0x7fff001fedbd = 0x40;
    *(uint8_t*)0x7fff001fedbc = 0xb4;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0x4a;
    *(uint8_t*)0x7fff001fedb9 = 0xc5;
    *(uint64_t*)0x7fff001fedb8 = v53930;

    // 0x140ed3948: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v53943;

    // 0x140ed3956: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v53956;

    // 0x140ed3964: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xcf;
    *(uint8_t*)0x7fff001fedd6 = 0xb8;
    *(uint8_t*)0x7fff001fedd5 = 0xca;
    *(uint8_t*)0x7fff001fedd4 = 0xc5;
    *(uint8_t*)0x7fff001fedd3 = 0x95;
    *(uint8_t*)0x7fff001fedd2 = 0xd3;
    *(uint8_t*)0x7fff001fedd1 = 0xa0;
    *(uint64_t*)0x7fff001fedd0 = v53969;

    // 0x140ed397a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x30;
    *(uint8_t*)0x7fff001fede1 = 0x33;
    *(uint64_t*)0x7fff001fede0 = v53986;

    // 0x140ed3980: test edx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ed39bf: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed39c9: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140ed3a17: cmp bl, sil
    *(bytes<0>*)<sym> = 0xa;

    // 0x140ed3a20: cmp bl, dl
    *(bytes<0>*)<sym> = 0x14;

    // 0x140ed3a34: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xb9;
    *(uint8_t*)0x7fff001fecfa = 0xe2;
    *(uint8_t*)0x7fff001fecf9 = 0xe3;
    *(uint64_t*)0x7fff001fecf8 = v54289;

    // 0x140ed3a44: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0xb9;
    *(uint8_t*)0x7fff001fed6e = 0xe2;
    *(uint8_t*)0x7fff001fed6d = 0xe3;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint32_t*)0x7fff001fed6c = 0xb9e2e32a;

    // 0x140ed3a50: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xb9;
    *(uint8_t*)0x7fff001fed02 = 0xe2;
    *(uint8_t*)0x7fff001fed01 = 0xe3;
    *(uint64_t*)0x7fff001fed00 = v54330;

    // 0x140ed3a65: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xe300;

    // 0x140ed3a70: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ab5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v54446;

    // 0x140ed3ac2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffffff4;

    // 0x140ed3ae3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v54556;

    // 0x140ed3aed: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3af6: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3b73: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x68;
    *(uint8_t*)0x7fff001fedc2 = 0x2d;
    *(uint8_t*)0x7fff001fedc1 = 0x97;
    *(uint64_t*)0x7fff001fedc0 = v54747;

    // 0x140ed3b8b: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0x97;
    *(uint32_t*)0x7fff001fed88 = 0x19742;

    // 0x140ed3b98: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x34;
    *(uint8_t*)0x7fff001fedec = 0x16;
    *(uint32_t*)0x7fff001fedec = 0x3416;

    // 0x140ed3ba1: cmp eax, 1
    *(bytes<0>*)<sym> = 0x19742;

    // 0x140ed3bb0: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x68;
    *(uint8_t*)0x7fff001fed0a = 0x2d;
    *(uint8_t*)0x7fff001fed09 = 0x97;
    *(uint64_t*)0x7fff001fed08 = v54842;

    // 0x140ed3bb7: mov dword ptr [rcx + r12], edx
    *(uint8_t*)0x7fff001fedab = 0x68;
    *(uint8_t*)0x7fff001fedaa = 0x2d;
    *(uint8_t*)0x7fff001feda9 = 0x97;
    *(uint32_t*)0x7fff001feda8 = 0x682d9743;

    // 0x140ed3c60: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v55042;

    // 0x140ed3c85: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v55057;

    // 0x140ed3c93: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfffffff4;

    // 0x140ed3cb6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3cbd: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed3ce1: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x60;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x4;
    *(uint64_t*)0x7fff001fee28 = v55254;

    // 0x140ed3d02: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v55291;

    // 0x140ed3def: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v55687;

    // 0x140ed3e11: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v55734;

    // 0x140ed3e2e: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint32_t*)0x7fff001feda0 = 0x3f2;

    // 0x140ed3e37: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xbe;

    // 0x140ed3e8d: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0xf9fc;

    // 0x140ed3ea0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x81;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v55890;

    // 0x140ed3f0a: cmp word ptr [rbp - 0x90], cx
    *(bytes<0>*)<sym> = 0x24d;

    // 0x140ed3f18: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x5b3;

    // 0x140ed3f2c: cmp bx, cx
    *(bytes<0>*)<sym> = 0x49b;

    // 0x140ed3f35: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x365;

    // 0x140ed3f6b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x68;
    *(uint8_t*)0x7fff001fed92 = 0x2d;
    *(uint8_t*)0x7fff001fed91 = 0x97;
    *(uint64_t*)0x7fff001fed90 = v56336;
```
