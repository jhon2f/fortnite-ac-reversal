# Devirtualized pseudocode — chain bdll_1803b7369

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b7369` |
| seed | `0xc89270ff3a7c7d38` |
| insns_emulated | `3515` |
| expected_insns | `918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8e625104a1544937` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 935 |
| raw mem_writes | 6201 |
| stmts after lifting | 2296 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3e63baeea790ef0b
   rdx = 0x16d5a6de40000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x8e625104a1544939
```

## CSE common sub-expressions

```
    t1 = (v2930 ^ v2057)
    t2 = (v4685 ^ v4681)
    t3 = (v4687 * v4681)
    t4 = (v4698 >> 0x3c)
    t5 = (v4707 >> 0x20)
    t6 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
    t7 = (v4716 ^ v4694)
    t8 = (v4723 * v4681)
    t9 = (v4736 ^ v4734)
   t10 = (v4740 * v4734)
   t11 = (v4751 >> 0x3c)
   t12 = (v4760 >> 0x20)
   t13 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t14 = (v4769 ^ v4747)
   t15 = (v4776 * v4734)
   t16 = (v4783 ^ v4730)
   t17 = (v4839 ^ v4832)
   t18 = concat(0x0, ((v4853 == 0) ? 0x1 : 0x0))
   t19 = (v4870 ^ v4868)
   t20 = (v4874 * v4868)
   t21 = (v4885 >> 0x3c)
   t22 = (v4894 >> 0x20)
   t23 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t24 = (v4903 ^ v4881)
   t25 = (v4910 * v4868)
   t26 = (v4917 ^ v4730)
   t27 = (v4928 ^ v4921)
   t28 = concat(0x0, ((v4942 == 0) ? 0x1 : 0x0))
   t29 = (v4959 ^ v4957)
   t30 = (v4961 * v4957)
   t31 = (v4972 >> 0x3c)
   t32 = (v4981 >> 0x20)
   t33 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t34 = (v4990 ^ v4968)
   t35 = (v4997 * v4957)
   t36 = (v5004 ^ v4730)
   t37 = (v5015 ^ v5008)
   t38 = concat(0x0, ((v5029 == 0) ? 0x1 : 0x0))
   t39 = (v4937 | v4848)
   t40 = (v5044 | v5024)
   t41 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5062)
   t43 = (v5085 ^ v5083)
   t44 = (v5087 * v5083)
   t45 = (v5098 >> 0x3c)
   t46 = (v5107 >> 0x20)
   t47 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
   t48 = (v5116 ^ v5094)
   t49 = (v5123 * v5083)
   t50 = (v5130 ^ v4730)
   t51 = (v5160 - v5152)
   t52 = (v5170 + v5162)
   t53 = (v5172 * v5070)
   t54 = (v5188 ^ v5184)
   t55 = (v5190 * v5184)
   t56 = (v5201 >> 0x3c)
   t57 = (v5210 >> 0x20)
   t58 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t59 = (v5180 + v5152)
   t60 = (v5219 ^ v5197)
   t61 = (v5234 * v5184)
   t62 = (v5247 ^ v5245)
   t63 = (v5249 * v5245)
   t64 = (v5260 >> 0x3c)
   t65 = (v5269 >> 0x20)
   t66 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
   t67 = (v5278 ^ v5256)
   t68 = (v5285 * v5245)
   t69 = (v5241 ^ v5292)
   t70 = (v5303 ^ v5296)
   t71 = (v5327 ^ v5325)
   t72 = (v5329 * v5325)
   t73 = (v5340 >> 0x3c)
   t74 = (v5349 >> 0x20)
   t75 = (v5351 >> (zext<64>(extract<7:0>(v5342)) & 0x3f))
   t76 = (v5358 ^ v5336)
   t77 = (v5365 * v5325)
   t78 = (v5372 ^ v5292)
   t79 = (v5385 ^ v5383)
   t80 = (v5387 * v5383)
   t81 = (v5398 >> 0x3c)
   t82 = (v5407 >> 0x20)
   t83 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t84 = (v5423 ^ v5376)
   t85 = (v5416 ^ v5394)
   t86 = (v5445 * v5383)
   t87 = (v5452 ^ v5292)
   t88 = (v5463 ^ v5456)
   t89 = (v5483 - v5226)
   t90 = (v5510 | v5312)
   t91 = (v5512 | v5465)
   t92 = concat(0x0, ((v5531 == 1) ? 0x1 : 0x0))
   t93 = (v5186 ^ v5535)
   t94 = (v5537 * v5535)
   t95 = (v5548 >> 0x3c)
   t96 = (v5557 >> 0x20)
   t97 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t98 = zext<?>(v5588)
   t99 = (v5566 ^ v5544)
  t100 = (v5607 * v5535)
  t101 = (v5614 ^ v5292)
  t102 = (v5226 + v5506)
  t103 = (v5638 - v5636)
  t104 = (v5690 + v5640)
  t105 = (v5692 * v5589)
  t106 = -(v5636)
  t107 = (v5974 - v5919)
  t108 = (v5990 + v5982)
  t109 = (v5226 + v2792)
  t110 = (v6000 + v5506)
  t111 = (v6008 + v5919)
  t112 = (v6024 + v6016)
  t113 = (v5465 | v5425)
  t114 = (v6092 - v6090)
  t115 = (v6083 | v5305)
  t116 = concat(0x0, ((v6107 == 0) ? 0x1 : 0x0))
  t117 = zext<?>(v6119)
  t118 = zext<?>(v6124)
  t119 = (v6132 * v6094)
  t120 = (v6139 + v6090)
  t121 = (v6204 * v6206)
  t122 = (v6212 * v6208)
  t123 = (v6218 * v6208)
  t124 = (v6214 + v6206)
  t125 = (v6232 - v6206)
  t126 = (v6261 + v6234)
  t127 = (v6224 + v6276)
  t128 = (v6220 - v6276)
  t129 = (v6234 - v6276)
  t130 = (v6317 + v6324)
  t131 = (v6342 + v6324)
  t132 = (v6288 * v6357)
  t133 = (v6280 + v6359)
  t134 = (v6332 - v6359)
  t135 = (v6349 - v6359)
  t136 = (v6430 * v6432)
  t137 = (v6438 * v6434)
  t138 = (v6444 * v6434)
  t139 = (v6194 & v3027)
  t140 = (v6494 - v6432)
  t141 = (v6496 + v6487)
  t142 = (v6446 - v6508)
  t143 = (v6512 * v6357)
  t144 = (v6496 - v6508)
  t145 = (v6587 - v6520)
  t146 = (v6557 + v6595)
  t147 = (v6646 + v6595)
  t148 = (v6440 + v6432)
  t149 = (v6673 + v6508)
  t150 = (v6681 + v6520)
  t151 = (v6726 - v6728)
  t152 = (v6765 | v4855)
  t153 = (v6774 | v6767)
  t154 = (v6783 | v6506)
  t155 = (v6790 | v6797)
  t156 = (v6817 * v6815)
  t157 = (v6823 + v6819)
  t158 = (v6825 * v2999)
  t159 = (v6859 - v6728)
  t160 = (v6878 * v6861)
  t161 = (v6728 + v6885)
  t162 = (v6897 - v6885)
  t163 = (v6970 - v6962)
  t164 = (v6980 + v6972)
  t165 = (v6982 * v7010)
  t166 = (v7026 * v7010)
  t167 = (v7010 * v7038)
  t168 = (v7044 * v7040)
  t169 = (v7050 * v7040)
  t170 = (v7056 - v7038)
  t171 = (v7058 + v6487)
  t172 = (v6636 - v7038)
  t173 = (v7046 + v7038)
  t174 = (v7074 + v7052)
  t175 = (v7052 - v7100)
  t176 = (v7090 - v7100)
  t177 = (v7082 + v7100)
  t178 = (v7104 * v6797)
  t179 = (v7112 - v7128)
  t180 = (v7120 + v7128)
  t181 = (v7208 - v6962)
  t182 = (v7210 - v7012)
  t183 = (v7228 + v7226)
  t184 = (v7238 + v7012)
  t185 = (v7254 + v7246)
  t186 = (v7230 * v6797)
  t187 = (v7256 + v7264)
  t188 = (v7016 - v7034)
  t189 = (v7301 + v7293)
  t190 = (v7293 - v7311)
  t191 = (v7323 + v7315)
  t192 = (v7325 * v6797)
  t193 = (v7315 - v7333)
  t194 = (v7345 + v7337)
  t195 = (v7367 + v7034)
  t196 = (v7375 + v7311)
  t197 = (v7383 + v7333)
  t198 = (v7399 + v6062)
  t199 = (v7415 + v7407)
  t200 = (v7645 * v7643)
  t201 = (v7651 >> 0x20)
  t202 = (v7660 >> 0x3c)
  t203 = (v7653 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
  t204 = (v7669 ^ v7647)
  t205 = (v7678 * v7643)
  t206 = (v7685 ^ v7479)
  t207 = (v7633 << 0x1b)
  t208 = (v7707 | v7467)
  t209 = (v7676 * v7700)
  t210 = (v7768 ^ v7641)
  t211 = (v7735 | v7772)
  t212 = (v7786 * v7700)
  t213 = (v7792 ^ v7788)
  t214 = (v7639 * v7700)
  t215 = (v7801 ^ v7637)
  t216 = zext<?>(v7823)
  t217 = (((~(v7862) & ~(v7866)) == 1) ? v7779 : v7852)
  t218 = (v7870 + v7805)
  t219 = zext<?>(v7874)
  t220 = (v7872 << (zext<64>(extract<7:0>(v7805)) & 0x3f))
  t221 = (v7884 * v7700)
  t222 = (v7890 ^ v7479)
  t223 = (v7892 ^ v7886)
  t224 = (v7906 * v7700)
  t225 = (v7912 - v7908)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2247)
  t283 = extract<55:48>(v2247)
  t284 = extract<47:40>(v2247)
  t285 = extract<39:32>(v2247)
  t286 = extract<31:24>(v2247)
  t287 = extract<23:16>(v2247)
  t288 = extract<15:8>(v2247)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2805)
  t311 = extract<55:48>(v2805)
  t312 = extract<47:40>(v2805)
  t313 = extract<39:32>(v2805)
  t314 = extract<31:24>(v2805)
  t315 = extract<23:16>(v2805)
  t316 = extract<15:8>(v2805)
  t317 = extract<63:56>(v2818)
  t318 = extract<55:48>(v2818)
  t319 = extract<47:40>(v2818)
  t320 = extract<39:32>(v2818)
  t321 = extract<31:24>(v2818)
  t322 = extract<23:16>(v2818)
  t323 = extract<15:8>(v2818)
  t324 = extract<63:56>(v2844)
  t325 = extract<55:48>(v2844)
  t326 = extract<47:40>(v2844)
  t327 = extract<39:32>(v2844)
  t328 = extract<31:24>(v2844)
  t329 = extract<23:16>(v2844)
  t330 = extract<15:8>(v2844)
  t331 = extract<63:56>(v2949)
  t332 = extract<55:48>(v2949)
  t333 = extract<47:40>(v2949)
  t334 = extract<39:32>(v2949)
  t335 = extract<31:24>(v2949)
  t336 = extract<23:16>(v2949)
  t337 = extract<15:8>(v2949)
  t338 = extract<63:56>(v2964)
  t339 = extract<55:48>(v2964)
  t340 = extract<47:40>(v2964)
  t341 = extract<39:32>(v2964)
  t342 = extract<31:24>(v2964)
  t343 = extract<23:16>(v2964)
  t344 = extract<15:8>(v2964)
  t345 = extract<63:56>(v2986)
  t346 = extract<55:48>(v2986)
  t347 = extract<47:40>(v2986)
  t348 = extract<39:32>(v2986)
  t349 = extract<31:24>(v2986)
  t350 = extract<23:16>(v2986)
  t351 = extract<15:8>(v2986)
  t352 = extract<63:56>(v2999)
  t353 = extract<55:48>(v2999)
  t354 = extract<47:40>(v2999)
  t355 = extract<39:32>(v2999)
  t356 = extract<31:24>(v2999)
  t357 = extract<23:16>(v2999)
  t358 = extract<15:8>(v2999)
  t359 = extract<63:56>(v3014)
  t360 = extract<55:48>(v3014)
  t361 = extract<47:40>(v3014)
  t362 = extract<39:32>(v3014)
  t363 = extract<31:24>(v3014)
  t364 = extract<23:16>(v3014)
  t365 = extract<15:8>(v3014)
  t366 = extract<63:56>(v3027)
  t367 = extract<55:48>(v3027)
  t368 = extract<47:40>(v3027)
  t369 = extract<39:32>(v3027)
  t370 = extract<31:24>(v3027)
  t371 = extract<23:16>(v3027)
  t372 = extract<15:8>(v3027)
  t373 = extract<63:56>(v3040)
  t374 = extract<55:48>(v3040)
  t375 = extract<47:40>(v3040)
  t376 = extract<39:32>(v3040)
  t377 = extract<31:24>(v3040)
  t378 = extract<23:16>(v3040)
  t379 = extract<15:8>(v3040)
  t380 = (extract<31:0>(v5060) & 0x1)
  t381 = extract<63:56>(v5063)
  t382 = extract<55:48>(v5063)
  t383 = extract<47:40>(v5063)
  t384 = extract<39:32>(v5063)
  t385 = extract<31:24>(v5062)
  t386 = extract<23:16>(v5062)
  t387 = extract<15:8>(v5062)
  t388 = extract<63:56>(v5134)
  t389 = extract<55:48>(v5134)
  t390 = extract<47:40>(v5134)
  t391 = extract<39:32>(v5134)
  t392 = extract<31:24>(v5134)
  t393 = extract<23:16>(v5134)
  t394 = extract<15:8>(v5134)
  t395 = extract<63:56>(v5305)
  t396 = extract<55:48>(v5305)
  t397 = extract<47:40>(v5305)
  t398 = extract<39:32>(v5305)
  t399 = extract<31:24>(v5305)
  t400 = extract<23:16>(v5305)
  t401 = extract<15:8>(v5305)
  t402 = extract<63:56>(v5425)
  t403 = extract<55:48>(v5425)
  t404 = extract<47:40>(v5425)
  t405 = extract<39:32>(v5425)
  t406 = extract<31:24>(v5425)
  t407 = extract<23:16>(v5425)
  t408 = extract<15:8>(v5425)
  t409 = (extract<31:0>(v5533) & 0x1)
  t410 = extract<63:56>(v5589)
  t411 = extract<55:48>(v5589)
  t412 = extract<47:40>(v5589)
  t413 = extract<39:32>(v5589)
  t414 = extract<31:24>(v5588)
  t415 = extract<23:16>(v5588)
  t416 = extract<15:8>(v5588)
  t417 = extract<63:56>(v5618)
  t418 = extract<55:48>(v5618)
  t419 = extract<47:40>(v5618)
  t420 = extract<39:32>(v5618)
  t421 = extract<31:24>(v5618)
  t422 = extract<23:16>(v5618)
  t423 = extract<15:8>(v5618)
  t424 = extract<63:56>(v6062)
  t425 = extract<55:48>(v6062)
  t426 = extract<47:40>(v6062)
  t427 = extract<39:32>(v6062)
  t428 = extract<31:24>(v6062)
  t429 = extract<23:16>(v6062)
  t430 = extract<15:8>(v6062)
  t431 = ((v6107 == 0) ? 0x1 : 0x0)
  t432 = zext<?>(v6118)
  t433 = (v6119 & 0x1)
  t434 = extract<63:56>(v6070)
  t435 = extract<55:48>(v6070)
  t436 = extract<47:40>(v6070)
  t437 = extract<39:32>(v6070)
  t438 = extract<31:24>(v6070)
  t439 = extract<23:16>(v6070)
  t440 = extract<15:8>(v6070)
  t441 = extract<63:56>(v6143)
  t442 = extract<55:48>(v6143)
  t443 = extract<47:40>(v6143)
  t444 = extract<39:32>(v6143)
  t445 = extract<31:24>(v6143)
  t446 = extract<23:16>(v6143)
  t447 = extract<15:8>(v6143)
  t448 = extract<63:56>(v6411)
  t449 = extract<55:48>(v6411)
  t450 = extract<47:40>(v6411)
  t451 = extract<39:32>(v6411)
  t452 = extract<31:24>(v6411)
  t453 = extract<23:16>(v6411)
  t454 = extract<15:8>(v6411)
  t455 = extract<63:56>(v6705)
  t456 = extract<55:48>(v6705)
  t457 = extract<47:40>(v6705)
  t458 = extract<39:32>(v6705)
  t459 = extract<31:24>(v6705)
  t460 = extract<23:16>(v6705)
  t461 = extract<15:8>(v6705)
  t462 = extract<63:56>(v6746)
  t463 = extract<55:48>(v6746)
  t464 = extract<47:40>(v6746)
  t465 = extract<39:32>(v6746)
  t466 = extract<31:24>(v6746)
  t467 = extract<23:16>(v6746)
  t468 = extract<15:8>(v6746)
  t469 = extract<63:56>(v6833)
  t470 = extract<55:48>(v6833)
  t471 = extract<47:40>(v6833)
  t472 = extract<39:32>(v6833)
  t473 = extract<31:24>(v6833)
  t474 = extract<23:16>(v6833)
  t475 = extract<15:8>(v6833)
  t476 = extract<63:56>(v6911)
  t477 = extract<55:48>(v6911)
  t478 = extract<47:40>(v6911)
  t479 = extract<39:32>(v6911)
  t480 = extract<31:24>(v6911)
  t481 = extract<23:16>(v6911)
  t482 = extract<15:8>(v6911)
  t483 = extract<63:56>(v7152)
  t484 = extract<55:48>(v7152)
  t485 = extract<47:40>(v7152)
  t486 = extract<39:32>(v7152)
  t487 = extract<31:24>(v7152)
  t488 = extract<23:16>(v7152)
  t489 = extract<15:8>(v7152)
  t490 = extract<63:56>(v7268)
  t491 = extract<55:48>(v7268)
  t492 = extract<47:40>(v7268)
  t493 = extract<39:32>(v7268)
  t494 = extract<31:24>(v7268)
  t495 = extract<23:16>(v7268)
  t496 = extract<15:8>(v7268)
  t497 = extract<63:56>(v7473)
  t498 = extract<55:48>(v7473)
  t499 = extract<47:40>(v7473)
  t500 = extract<39:32>(v7473)
  t501 = extract<31:24>(v7473)
  t502 = extract<23:16>(v7473)
  t503 = extract<15:8>(v7473)
  t504 = extract<63:56>(v7477)
  t505 = extract<55:48>(v7477)
  t506 = extract<47:40>(v7477)
  t507 = extract<39:32>(v7477)
  t508 = extract<31:24>(v7477)
  t509 = extract<23:16>(v7477)
  t510 = extract<15:8>(v7477)
  t511 = extract<63:56>(v7497)
  t512 = extract<55:48>(v7497)
  t513 = extract<47:40>(v7497)
  t514 = extract<39:32>(v7497)
  t515 = extract<31:24>(v7497)
  t516 = extract<23:16>(v7497)
  t517 = extract<15:8>(v7497)
  t518 = extract<63:56>(v7493)
  t519 = extract<55:48>(v7493)
  t520 = extract<47:40>(v7493)
  t521 = extract<39:32>(v7493)
  t522 = extract<31:24>(v7493)
  t523 = extract<23:16>(v7493)
  t524 = extract<15:8>(v7493)
  t525 = extract<63:56>(v7451)
  t526 = extract<55:48>(v7451)
  t527 = extract<47:40>(v7451)
  t528 = extract<39:32>(v7451)
  t529 = extract<31:24>(v7451)
  t530 = extract<23:16>(v7451)
  t531 = extract<15:8>(v7451)
  t532 = extract<63:56>(v7507)
  t533 = extract<55:48>(v7507)
  t534 = extract<47:40>(v7507)
  t535 = extract<39:32>(v7507)
  t536 = extract<31:24>(v7507)
  t537 = extract<23:16>(v7507)
  t538 = extract<15:8>(v7507)
  t539 = extract<63:56>(v7485)
  t540 = extract<55:48>(v7485)
  t541 = extract<47:40>(v7485)
  t542 = extract<39:32>(v7485)
  t543 = extract<31:24>(v7485)
  t544 = extract<23:16>(v7485)
  t545 = extract<15:8>(v7485)
  t546 = extract<63:56>(v7479)
  t547 = extract<55:48>(v7479)
  t548 = extract<47:40>(v7479)
  t549 = extract<39:32>(v7479)
  t550 = extract<31:24>(v7479)
  t551 = extract<23:16>(v7479)
  t552 = extract<15:8>(v7479)
  t553 = extract<63:56>(v7457)
  t554 = extract<55:48>(v7457)
  t555 = extract<47:40>(v7457)
  t556 = extract<39:32>(v7457)
  t557 = extract<31:24>(v7457)
  t558 = extract<23:16>(v7457)
  t559 = extract<15:8>(v7457)
  t560 = (v7779 - v7794)
  t561 = extract<31:0>(v7805)
  t562 = -(v7835)
  t563 = extract<7:0>(v7908)
  t564 = (0x2 * extract<7:0>(v7908))
  t565 = (0x3 * extract<7:0>(v7908))
  t566 = (0x4 * extract<7:0>(v7908))
  t567 = (0x5 * extract<7:0>(v7908))
  t568 = (0x6 * extract<7:0>(v7908))
  t569 = (0x7 * extract<7:0>(v7908))
  t570 = (0x8 * extract<7:0>(v7908))
  t571 = (0x9 * extract<7:0>(v7908))
  t572 = (0xa * extract<7:0>(v7908))
  t573 = (0xb * extract<7:0>(v7908))
  t574 = (0xc * extract<7:0>(v7908))
  t575 = (0xd * extract<7:0>(v7908))
  t576 = (0xe * extract<7:0>(v7908))
  t577 = (0xf * extract<7:0>(v7908))
  t578 = (0x10 * extract<7:0>(v7908))
  t579 = (0x11 * extract<7:0>(v7908))
  t580 = (0x12 * extract<7:0>(v7908))
  t581 = (0x13 * extract<7:0>(v7908))
  t582 = (0x14 * extract<7:0>(v7908))
  t583 = (0x15 * extract<7:0>(v7908))
  t584 = (0x16 * extract<7:0>(v7908))
  t585 = (0x17 * extract<7:0>(v7908))
  t586 = (0x18 * extract<7:0>(v7908))
  t587 = (0x19 * extract<7:0>(v7908))
  t588 = (0x1a * extract<7:0>(v7908))
  t589 = (0x1b * extract<7:0>(v7908))
  t590 = (0x1c * extract<7:0>(v7908))
  t591 = (0x1d * extract<7:0>(v7908))
  t592 = (0x1e * extract<7:0>(v7908))
  t593 = (0x1f * extract<7:0>(v7908))
  t594 = (0x20 * extract<7:0>(v7908))
  t595 = (0x21 * extract<7:0>(v7908))
  t596 = (0x22 * extract<7:0>(v7908))
  t597 = (0x23 * extract<7:0>(v7908))
  t598 = (0x24 * extract<7:0>(v7908))
  t599 = (0x25 * extract<7:0>(v7908))
  t600 = (0x26 * extract<7:0>(v7908))
  t601 = (0x27 * extract<7:0>(v7908))
  t602 = (0x28 * extract<7:0>(v7908))
  t603 = (0x29 * extract<7:0>(v7908))
  t604 = (0x2a * extract<7:0>(v7908))
  t605 = (0x2b * extract<7:0>(v7908))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181461293: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805c6653: mov rbp, rsp
    rbp = v2770;

    // 0x1805c665d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805c6665: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805c666e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805c667a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805c6683: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805c668f: mov rsi, r12
    rsi = v2673;

    // 0x1805c6692: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1805c66fa: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x1805c670f: xor rdi, qword ptr [rsi + 0x178]
    rdi = t1;

    // 0x1805c6721: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x1805c672f: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1805c673a: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2398;

    // 0x1805c6741: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x1805c674f: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x1805c675a: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x1805c6768: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x1805c6815: mov rdx, r10
    rdx = v2878;

    // 0x1805c68a4: mov rax, rdi
    rax = v3012;

    // 0x1805c6907: mov rax, qword ptr [rdi + r13]
    rax = v3408;

    // 0x1805c6913: mov rdx, qword ptr [r8 + r13]
    rdx = v3408;

    // 0x1805c6917: mov rcx, rdx
    rcx = v3575;

    // 0x1805c691e: mov rdi, rdx
    rdi = v3575;

    // 0x1805c6952: mov rdi, rdx
    rdi = v3575;

    // 0x1805c6969: mov r8, rdx
    r8 = v3575;

    // 0x1805c6973: mov rcx, r8
    rcx = v3712;

    // 0x1805c697a: mov r11, r8
    r11 = v3712;

    // 0x1805c698e: mov rax, rdx
    rax = v3575;

    // 0x1805c6998: mov rcx, rax
    rcx = v3752;

    // 0x1805c699f: mov r10, rax
    r10 = v3752;

    // 0x1805c69d1: mov r8, rdx
    r8 = v3575;

    // 0x1805c69db: mov rcx, r8
    rcx = v3830;

    // 0x1805c69e2: mov r10, r8
    r10 = v3830;

    // 0x1805c6a17: mov rcx, rdx
    rcx = v3902;

    // 0x1805c6a1e: mov rsi, rdx
    rsi = v3902;

    // 0x1805c6a70: add rcx, r14
    rcx = v4033;

    // 0x1805c6a73: mov r11, qword ptr [rbp - 0x28]
    r11 = v2878;

    // 0x1805c6a9e: mov rdi, rdx
    rdi = v4086;

    // 0x1805c6ab5: mov r8, qword ptr [rbp - 0x10]
    r8 = v3450;

    // 0x1805c6ac9: mov rax, r8
    rax = v4110;

    // 0x1805c6ad0: mov rcx, qword ptr [rcx + r13]
    rcx = v3408;

    // 0x1805c6adb: imul rdx, rdi
    rdx = v4122;

    // 0x1805c6ae5: mov r14, rax
    r14 = v4165;

    // 0x1805c6af5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3558;

    // 0x1805c6b1a: add rcx, rdx
    rcx = v4206;

    // 0x1805c6b2b: mov r8, qword ptr [rbp - 0x60]
    r8 = v3053;

    // 0x1805c6b2f: mov rsi, r8
    rsi = v4239;

    // 0x1805c6b32: xor rsi, rax
    rsi = v4237;

    // 0x1805c6b39: mov rcx, rsi
    rcx = v4250;

    // 0x1805c6b40: mov rdx, rsi
    rdx = v4250;

    // 0x1805c6b57: mov rdi, r8
    rdi = v4239;

    // 0x1805c6b5a: xor rdi, rsi
    rdi = v4286;

    // 0x1805c6b61: mov rcx, rdi
    rcx = v4297;

    // 0x1805c6b68: mov r9, rdi
    r9 = v4297;

    // 0x1805c6b7d: mov r10, r9
    r10 = v4337;

    // 0x1805c6b8a: mov rsi, r8
    rsi = v4239;

    // 0x1805c6b8d: mov r9, r8
    r9 = v4239;

    // 0x1805c6b90: xor rsi, rax
    rsi = v4343;

    // 0x1805c6b97: mov rcx, rsi
    rcx = v4356;

    // 0x1805c6b9e: mov r8, rsi
    r8 = v4356;

    // 0x1805c6bc9: mov rsi, r9
    rsi = v4347;

    // 0x1805c6bcc: xor rsi, rax
    rsi = v4412;

    // 0x1805c6bd3: mov rcx, rsi
    rcx = v4423;

    // 0x1805c6bda: mov r8, rsi
    r8 = v4423;

    // 0x1805c6c2d: mov r8, r9
    r8 = v4347;

    // 0x1805c6c30: xor r8, rdi
    r8 = v4538;

    // 0x1805c6c37: mov rcx, r8
    rcx = v4549;

    // 0x1805c6c3e: mov r9, r8
    r9 = v4549;

    // 0x1805c6caa: mov r8, qword ptr [rbp - 0x50]
    r8 = v2999;

    // 0x1805c6cae: mov rdi, r8
    rdi = v4683;

    // 0x1805c6cb1: xor rdi, rdx
    rdi = t2;

    // 0x1805c6cb4: imul rdi, rdx
    rdi = t3;

    // 0x1805c6cb8: mov rcx, rdi
    rcx = v4694;

    // 0x1805c6cbb: shr rcx, 0x3c
    rcx = t4;

    // 0x1805c6cbf: mov r10, rdi
    r10 = v4694;

    // 0x1805c6cc2: shr r10, 0x20
    r10 = t5;

    // 0x1805c6cc6: shr r10, cl
    r10 = t6;

    // 0x1805c6cc9: xor r10, rdi
    r10 = t7;

    // 0x1805c6ccc: imul r10, rdx
    r10 = t8;

    // 0x1805c6cda: mov rdi, r8
    rdi = v4683;

    // 0x1805c6cdd: mov r11, r8
    r11 = v4683;

    // 0x1805c6ce0: xor rdi, rdx
    rdi = t9;

    // 0x1805c6ce3: imul rdi, rdx
    rdi = t10;

    // 0x1805c6ce7: mov rcx, rdi
    rcx = v4747;

    // 0x1805c6cea: shr rcx, 0x3c
    rcx = t11;

    // 0x1805c6cee: mov r8, rdi
    r8 = v4747;

    // 0x1805c6cf1: shr r8, 0x20
    r8 = t12;

    // 0x1805c6cf5: shr r8, cl
    r8 = t13;

    // 0x1805c6cf8: xor r8, rdi
    r8 = t14;

    // 0x1805c6cfb: imul r8, rdx
    r8 = t15;

    // 0x1805c6d1c: sub rdx, rax
    rdx = v4818;

    // 0x1805c6d1f: imul rdx, rcx
    rdx = v4820;

    // 0x1805c6d23: xor r8, r10
    r8 = t16;

    // 0x1805c6d32: xor rdi, r8
    rdi = t17;

    // 0x1805c6d35: setne cl
    rcx = t18;

    // 0x1805c6d49: mov r9, r11
    r9 = v4738;

    // 0x1805c6d4c: mov r15, r11
    r15 = v4738;

    // 0x1805c6d4f: xor r9, r8
    r9 = t19;

    // 0x1805c6d52: imul r9, r8
    r9 = t20;

    // 0x1805c6d56: mov rcx, r9
    rcx = v4881;

    // 0x1805c6d59: shr rcx, 0x3c
    rcx = t21;

    // 0x1805c6d5d: mov r14, r9
    r14 = v4881;

    // 0x1805c6d60: shr r14, 0x20
    r14 = t22;

    // 0x1805c6d64: shr r14, cl
    r14 = t23;

    // 0x1805c6d67: xor r14, r9
    r14 = t24;

    // 0x1805c6d6a: imul r14, r8
    r14 = t25;

    // 0x1805c6d6e: xor r14, r10
    r14 = t26;

    // 0x1805c6d7d: xor r11, r14
    r11 = t27;

    // 0x1805c6d80: setne cl
    rcx = t28;

    // 0x1805c6d94: mov r9, r15
    r9 = v4872;

    // 0x1805c6d97: xor r9, r8
    r9 = t29;

    // 0x1805c6d9a: imul r9, r8
    r9 = t30;

    // 0x1805c6d9e: mov rcx, r9
    rcx = v4968;

    // 0x1805c6da1: shr rcx, 0x3c
    rcx = t31;

    // 0x1805c6da5: mov r14, r9
    r14 = v4968;

    // 0x1805c6da8: shr r14, 0x20
    r14 = t32;

    // 0x1805c6dac: shr r14, cl
    r14 = t33;

    // 0x1805c6daf: xor r14, r9
    r14 = t34;

    // 0x1805c6db2: imul r14, r8
    r14 = t35;

    // 0x1805c6db6: xor r14, r10
    r14 = t36;

    // 0x1805c6dc6: xor rcx, r14
    rcx = t37;

    // 0x1805c6dc9: setne r8b
    r8 = t38;

    // 0x1805c6dd4: or r11, rdi
    r11 = t39;

    // 0x1805c6dd7: or r11, rcx
    r11 = t40;

    // 0x1805c6ddf: sete cl
    rcx = t41;

    // 0x1805c6de2: and ecx, esi
    rcx = t42;

    // 0x1805c6de4: mov r8, rcx
    r8 = v5063;

    // 0x1805c6df5: mov rdi, r15
    rdi = v4872;

    // 0x1805c6df8: xor rdi, rsi
    rdi = t43;

    // 0x1805c6dfb: imul rdi, rsi
    rdi = t44;

    // 0x1805c6dff: mov rcx, rdi
    rcx = v5094;

    // 0x1805c6e02: shr rcx, 0x3c
    rcx = t45;

    // 0x1805c6e06: mov r9, rdi
    r9 = v5094;

    // 0x1805c6e09: shr r9, 0x20
    r9 = t46;

    // 0x1805c6e0d: shr r9, cl
    r9 = t47;

    // 0x1805c6e10: xor r9, rdi
    r9 = t48;

    // 0x1805c6e13: imul r9, rsi
    r9 = t49;

    // 0x1805c6e17: xor r9, r10
    r9 = t50;

    // 0x1805c6e21: add rdx, rax
    rdx = v4828;

    // 0x1805c6e24: mov rax, r9
    rax = v5134;

    // 0x1805c6e27: sub rax, rdx
    rax = t51;

    // 0x1805c6e34: add r10, rax
    r10 = t52;

    // 0x1805c6e37: imul r10, r8
    r10 = t53;

    // 0x1805c6e45: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x1805c6e49: mov r8, rsi
    r8 = v5186;

    // 0x1805c6e4c: xor r8, rax
    r8 = t54;

    // 0x1805c6e4f: imul r8, rax
    r8 = t55;

    // 0x1805c6e53: mov rcx, r8
    rcx = v5197;

    // 0x1805c6e56: shr rcx, 0x3c
    rcx = t56;

    // 0x1805c6e5a: mov rdi, r8
    rdi = v5197;

    // 0x1805c6e5d: shr rdi, 0x20
    rdi = t57;

    // 0x1805c6e61: shr rdi, cl
    rdi = t58;

    // 0x1805c6e64: add r10, rdx
    r10 = t59;

    // 0x1805c6e67: xor rdi, r8
    rdi = t60;

    // 0x1805c6e6a: imul rdi, rax
    rdi = t61;

    // 0x1805c6e78: mov r8, rsi
    r8 = v5186;

    // 0x1805c6e7b: xor r8, rdx
    r8 = t62;

    // 0x1805c6e7e: imul r8, rdx
    r8 = t63;

    // 0x1805c6e82: mov rcx, r8
    rcx = v5256;

    // 0x1805c6e85: shr rcx, 0x3c
    rcx = t64;

    // 0x1805c6e89: mov rax, r8
    rax = v5256;

    // 0x1805c6e8c: shr rax, 0x20
    rax = t65;

    // 0x1805c6e90: shr rax, cl
    rax = t66;

    // 0x1805c6e93: xor rax, r8
    rax = t67;

    // 0x1805c6e96: imul rax, rdx
    rax = t68;

    // 0x1805c6e9a: xor rdi, rax
    rdi = t69;

    // 0x1805c6ea7: xor rcx, rdi
    rcx = t70;

    // 0x1805c6eaa: mov r14, rcx
    r14 = v5305;

    // 0x1805c6ebe: mov r8, rsi
    r8 = v5186;

    // 0x1805c6ec1: xor r8, rdi
    r8 = t71;

    // 0x1805c6ec4: imul r8, rdi
    r8 = t72;

    // 0x1805c6ec8: mov rcx, r8
    rcx = v5336;

    // 0x1805c6ecb: shr rcx, 0x3c
    rcx = t73;

    // 0x1805c6ecf: mov rdx, r8
    rdx = v5336;

    // 0x1805c6ed2: shr rdx, 0x20
    rdx = t74;

    // 0x1805c6ed6: shr rdx, cl
    rdx = t75;

    // 0x1805c6ed9: xor rdx, r8
    rdx = t76;

    // 0x1805c6edc: imul rdx, rdi
    rdx = t77;

    // 0x1805c6ee0: xor rdx, rax
    rdx = t78;

    // 0x1805c6eed: mov r8, rsi
    r8 = v5186;

    // 0x1805c6ef0: xor r8, rdi
    r8 = t79;

    // 0x1805c6ef3: imul r8, rdi
    r8 = t80;

    // 0x1805c6ef7: mov rcx, r8
    rcx = v5394;

    // 0x1805c6efa: shr rcx, 0x3c
    rcx = t81;

    // 0x1805c6efe: mov r9, r8
    r9 = v5394;

    // 0x1805c6f01: shr r9, 0x20
    r9 = t82;

    // 0x1805c6f05: shr r9, cl
    r9 = t83;

    // 0x1805c6f12: xor rcx, rdx
    rcx = t84;

    // 0x1805c6f15: mov rdx, rcx
    rdx = v5425;

    // 0x1805c6f1f: xor r9, r8
    r9 = t85;

    // 0x1805c6f22: imul r9, rdi
    r9 = t86;

    // 0x1805c6f26: xor r9, rax
    r9 = t87;

    // 0x1805c6f33: xor rbx, r9
    rbx = t88;

    // 0x1805c6f36: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4086;

    // 0x1805c6f4c: sub r15, r10
    r15 = t89;

    // 0x1805c6f56: imul r15, rcx
    r15 = v5485;

    // 0x1805c6f5a: mov rcx, rdx
    rcx = v5432;

    // 0x1805c6f5d: or rcx, r14
    rcx = t90;

    // 0x1805c6f63: or rcx, rbx
    rcx = t91;

    // 0x1805c6f66: sete r12b
    r12 = t92;

    // 0x1805c6f74: xor rsi, rdx
    rsi = t93;

    // 0x1805c6f77: imul rsi, rdx
    rsi = t94;

    // 0x1805c6f7b: mov rcx, rsi
    rcx = v5544;

    // 0x1805c6f7e: shr rcx, 0x3c
    rcx = t95;

    // 0x1805c6f82: mov r8, rsi
    r8 = v5544;

    // 0x1805c6f85: shr r8, 0x20
    r8 = t96;

    // 0x1805c6f89: shr r8, cl
    r8 = t97;

    // 0x1805c6f8c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4218;

    // 0x1805c6f90: mov r14, qword ptr [rbp - 0x10]
    r14 = v4479;

    // 0x1805c6f98: and r12d, edi
    r12 = t98;

    // 0x1805c6f9f: xor r8, rsi
    r8 = t99;

    // 0x1805c6fa2: imul r8, rdx
    r8 = t100;

    // 0x1805c6fa6: xor r8, rax
    r8 = t101;

    // 0x1805c6fad: lea r14, [r10 + r15]
    r14 = t102;

    // 0x1805c6fb1: mov rdx, r8
    rdx = v5618;

    // 0x1805c6fb4: sub rdx, r14
    rdx = t103;

    // 0x1805c6fc1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4140;

    // 0x1805c6fc8: mov rax, r8
    rax = v5650;

    // 0x1805c6fd2: mov rcx, rax
    rcx = v5661;

    // 0x1805c6fd9: mov rsi, rax
    rsi = v5661;

    // 0x1805c6fed: add r9, rdx
    r9 = t104;

    // 0x1805c7001: mov r13, r8
    r13 = v5650;

    // 0x1805c700b: mov rcx, r13
    rcx = v5722;

    // 0x1805c7012: mov rdx, r13
    rdx = v5722;

    // 0x1805c7030: mov rax, r8
    rax = v5650;

    // 0x1805c703a: mov rcx, rax
    rcx = v5780;

    // 0x1805c7041: mov r13, rax
    r13 = v5780;

    // 0x1805c707c: mov rdi, r8
    rdi = v5650;

    // 0x1805c7086: mov rcx, rdi
    rcx = v5863;

    // 0x1805c708d: mov r13, rdi
    r13 = v5863;

    // 0x1805c70ae: imul r9, r12
    r9 = t105;

    // 0x1805c70b2: mov r12, qword ptr [rbp - 0x88]
    r12 = v2859;

    // 0x1805c70bc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2878;

    // 0x1805c70d2: mov rsi, rcx
    rsi = v5954;

    // 0x1805c70d9: neg r14
    r14 = t106;

    // 0x1805c70dc: sub r14, r9
    r14 = t107;

    // 0x1805c70e9: add rcx, r14
    rcx = t108;

    // 0x1805c70ec: add r10, qword ptr [rbp - 0x78]
    r10 = t109;

    // 0x1805c70f0: add r10, r15
    r10 = t110;

    // 0x1805c70f3: add r10, r9
    r10 = t111;

    // 0x1805c7100: add rdx, r10
    rdx = t112;

    // 0x1805c7107: mov rax, rsi
    rax = v5961;

    // 0x1805c710a: or rax, r14
    rax = v6034;

    // 0x1805c7111: mov rdi, rax
    rdi = v6038;

    // 0x1805c7118: add rdx, rcx
    rdx = v6026;

    // 0x1805c711b: mov rsi, rdx
    rsi = v6062;

    // 0x1805c7122: or rbx, qword ptr [rbp - 0x98]
    rbx = t113;

    // 0x1805c7129: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2818;

    // 0x1805c7130: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3040;

    // 0x1805c7137: sub rdx, rcx
    rdx = t114;

    // 0x1805c713a: or rbx, qword ptr [rbp - 0xa0]
    rbx = t115;

    // 0x1805c7141: setne al
    rax = t116;

    // 0x1805c7144: or al, byte ptr [rbp - 1]
    rax = t116;

    // 0x1805c7147: movzx eax, al
    rax = t117;

    // 0x1805c714a: mov r11, qword ptr [rbp - 0x18]
    r11 = v5493;

    // 0x1805c714e: and eax, r11d
    rax = t118;

    // 0x1805c7151: or rax, rdi
    rax = v6125;

    // 0x1805c7154: imul rax, rdx
    rax = t119;

    // 0x1805c7158: add rax, rcx
    rax = t120;

    // 0x1805c715b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2857;

    // 0x1805c7184: mov r9, qword ptr [rbp - 0x48]
    r9 = v5063;

    // 0x1805c7188: mov rax, r9
    rax = v6202;

    // 0x1805c718b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2844;

    // 0x1805c7192: imul rax, rcx
    rax = t121;

    // 0x1805c71a0: imul rdx, rax
    rdx = t122;

    // 0x1805c71ae: imul rsi, rax
    rsi = t123;

    // 0x1805c71b2: add rdx, rcx
    rdx = t124;

    // 0x1805c71b5: mov rax, rsi
    rax = v6220;

    // 0x1805c71b8: sub rax, rcx
    rax = t125;

    // 0x1805c71c4: mov rdi, r13
    rdi = v6194;

    // 0x1805c71ca: add rdi, rax
    rdi = t126;

    // 0x1805c71cd: imul rdi, r11
    rdi = v6268;

    // 0x1805c71d1: add rdx, rdi
    rdx = t127;

    // 0x1805c71d4: sub rsi, rdi
    rsi = t128;

    // 0x1805c71da: mov r15, r12
    r15 = v5923;

    // 0x1805c71e3: mov r11, r8
    r11 = v5650;

    // 0x1805c71e9: sub rax, rdi
    rax = t129;

    // 0x1805c71ec: add r8, rax
    r8 = t130;

    // 0x1805c71ef: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3976;

    // 0x1805c71f6: add rdi, rax
    rdi = t131;

    // 0x1805c71f9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5589;

    // 0x1805c71fd: imul rsi, rbx
    rsi = t132;

    // 0x1805c7201: add rdx, rsi
    rdx = t133;

    // 0x1805c7204: sub r8, rsi
    r8 = t134;

    // 0x1805c7207: sub rdi, rsi
    rdi = t135;

    // 0x1805c720e: add rdx, r8
    rdx = v6363;

    // 0x1805c7211: sub rdi, r8
    rdi = v6379;

    // 0x1805c7219: add rdi, rdx
    rdi = v6391;

    // 0x1805c7220: mov rax, r9
    rax = v6202;

    // 0x1805c7223: mov r12, qword ptr [rbp - 0x108]
    r12 = v2949;

    // 0x1805c722a: imul rax, r12
    rax = t136;

    // 0x1805c7238: imul rdx, rax
    rdx = t137;

    // 0x1805c7246: imul rcx, rax
    rcx = t138;

    // 0x1805c724a: mov rax, r11
    rax = v6315;

    // 0x1805c7267: and r13, qword ptr [rbp - 0x70]
    r13 = t139;

    // 0x1805c726b: mov rsi, rcx
    rsi = v6446;

    // 0x1805c726e: sub rsi, r12
    rsi = t140;

    // 0x1805c7271: lea r9, [rsi + r13]
    r9 = t141;

    // 0x1805c7275: mov r10, qword ptr [rbp - 0x18]
    r10 = v5493;

    // 0x1805c7279: imul r9, r10
    r9 = v6504;

    // 0x1805c727d: sub rcx, r9
    rcx = t142;

    // 0x1805c7280: imul rcx, rbx
    rcx = t143;

    // 0x1805c72a9: sub rsi, r9
    rsi = t144;

    // 0x1805c72ac: sub rsi, rcx
    rsi = t145;

    // 0x1805c72af: add rdi, rsi
    rdi = t146;

    // 0x1805c72b2: add rdi, rax
    rdi = v6603;

    // 0x1805c72c3: mov r11, r15
    r11 = v6298;

    // 0x1805c72d6: mov rax, qword ptr [rbp - 0x58]
    rax = v3976;

    // 0x1805c72dd: add rax, rsi
    rax = t147;

    // 0x1805c72e0: sub rax, rdi
    rax = v6653;

    // 0x1805c72e8: add rdx, r12
    rdx = t148;

    // 0x1805c72eb: add rdx, r9
    rdx = t149;

    // 0x1805c72ee: add rdx, rcx
    rdx = t150;

    // 0x1805c72f1: add rdx, rdi
    rdx = v6689;

    // 0x1805c72f4: add rdx, rax
    rdx = v6697;

    // 0x1805c72f7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2857;

    // 0x1805c7302: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2964;

    // 0x1805c7309: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2986;

    // 0x1805c7310: sub rdx, rsi
    rdx = t151;

    // 0x1805c7313: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6038;

    // 0x1805c7317: mov rax, rdi
    rax = v6738;

    // 0x1805c731e: add rax, rsi
    rax = v6728;

    // 0x1805c7328: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5031;

    // 0x1805c732f: or rcx, qword ptr [rbp - 0xc0]
    rcx = t152;

    // 0x1805c7336: mov rax, qword ptr [rbp - 0xb8]
    rax = v4944;

    // 0x1805c733d: or rax, rcx
    rax = t153;

    // 0x1805c7340: or rax, qword ptr [rbp - 0xd0]
    rax = v6776;

    // 0x1805c7347: or rax, r10
    rax = t154;

    // 0x1805c734a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5589;

    // 0x1805c734e: or rax, rbx
    rax = t155;

    // 0x1805c7351: or rax, rdi
    rax = v6799;

    // 0x1805c7354: mov r15, rdi
    r15 = v6738;

    // 0x1805c7357: mov rcx, rax
    rcx = v6806;

    // 0x1805c7364: imul rax, rcx
    rax = t156;

    // 0x1805c7372: add rcx, rax
    rcx = t157;

    // 0x1805c7375: imul rcx, qword ptr [rbp - 0x50]
    rcx = t158;

    // 0x1805c7389: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3014;

    // 0x1805c7390: sub rcx, rsi
    rcx = t159;

    // 0x1805c7399: or rax, rbx
    rax = v6797;

    // 0x1805c739c: imul rax, rcx
    rax = t160;

    // 0x1805c73a0: add rsi, rax
    rsi = t161;

    // 0x1805c73a3: mov rcx, rdx
    rcx = v6730;

    // 0x1805c73a6: sub rcx, rax
    rcx = t162;

    // 0x1805c73ad: add rcx, rsi
    rcx = v6889;

    // 0x1805c73c8: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4610;

    // 0x1805c73dd: sub rdx, rax
    rdx = v6946;

    // 0x1805c73e0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4800;

    // 0x1805c73e7: imul rdx, rcx
    rdx = v6948;

    // 0x1805c73eb: add rdx, rax
    rdx = v6958;

    // 0x1805c73ee: mov rax, qword ptr [rbp - 0xc8]
    rax = v5134;

    // 0x1805c73f5: sub rax, rdx
    rax = t163;

    // 0x1805c7402: add rdi, rax
    rdi = t164;

    // 0x1805c741d: add rsi, r8
    rsi = v6996;

    // 0x1805c7420: imul rsi, rcx
    rsi = v6998;

    // 0x1805c7424: mov rax, qword ptr [rbp - 0x48]
    rax = v5063;

    // 0x1805c7428: imul rdi, rax
    rdi = t165;

    // 0x1805c743c: imul r11, rax
    r11 = t166;

    // 0x1805c7440: mov r12, qword ptr [rbp - 0x70]
    r12 = v3027;

    // 0x1805c7444: imul rax, r12
    rax = t167;

    // 0x1805c7452: imul rcx, rax
    rcx = t168;

    // 0x1805c7460: imul r9, rax
    r9 = t169;

    // 0x1805c7464: mov rax, r9
    rax = v7052;

    // 0x1805c7467: sub rax, r12
    rax = t170;

    // 0x1805c746a: add rax, r13
    rax = t171;

    // 0x1805c746d: sub r14, r12
    r14 = t172;

    // 0x1805c7470: add rcx, r12
    rcx = t173;

    // 0x1805c7473: add r14, r9
    r14 = t174;

    // 0x1805c7476: mov r13, qword ptr [rbp - 0x18]
    r13 = v5493;

    // 0x1805c747a: imul rax, r13
    rax = v7066;

    // 0x1805c747e: sub r9, rax
    r9 = t175;

    // 0x1805c7481: sub r14, rax
    r14 = t176;

    // 0x1805c7484: add rcx, rax
    rcx = t177;

    // 0x1805c7487: imul r9, rbx
    r9 = t178;

    // 0x1805c748b: sub r14, r9
    r14 = t179;

    // 0x1805c748e: add rcx, r9
    rcx = t180;

    // 0x1805c7495: add rcx, r14
    rcx = v7140;

    // 0x1805c7498: mov r12, qword ptr [rbp - 0x40]
    r12 = v2857;

    // 0x1805c74a4: mov rax, qword ptr [rbp - 0x60]
    rax = v3053;

    // 0x1805c74a8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3558;

    // 0x1805c74ac: sub rcx, rax
    rcx = v7175;

    // 0x1805c74b3: add rcx, rax
    rcx = v7173;

    // 0x1805c74be: mov rax, qword ptr [rbp - 0x30]
    rax = v5618;

    // 0x1805c74c2: sub rax, rdx
    rax = t181;

    // 0x1805c74c5: sub rax, rdi
    rax = t182;

    // 0x1805c74c8: mov rcx, rax
    rcx = v7218;

    // 0x1805c74d5: add rax, rcx
    rax = t183;

    // 0x1805c74dc: add rdx, rdi
    rdx = t184;

    // 0x1805c74e9: add rcx, rdx
    rcx = t185;

    // 0x1805c74ec: imul rax, rbx
    rax = t186;

    // 0x1805c74f0: add rcx, rax
    rcx = t187;

    // 0x1805c7509: sub r8, r11
    r8 = t188;

    // 0x1805c7516: add rcx, r8
    rcx = t189;

    // 0x1805c7519: imul rcx, r13
    rcx = v7303;

    // 0x1805c751d: sub r8, rcx
    r8 = t190;

    // 0x1805c752a: add rdx, r8
    rdx = t191;

    // 0x1805c752d: imul rdx, rbx
    rdx = t192;

    // 0x1805c7531: sub r8, rdx
    r8 = t193;

    // 0x1805c753e: add rdi, r8
    rdi = t194;

    // 0x1805c7545: add rax, qword ptr [rbp - 0x80]
    rax = v2831;

    // 0x1805c754c: add rax, r11
    rax = t195;

    // 0x1805c754f: add rax, rcx
    rax = t196;

    // 0x1805c7552: add rax, rdx
    rax = t197;

    // 0x1805c7555: add rax, rdi
    rax = v7391;

    // 0x1805c7558: add rax, qword ptr [rbp - 0x28]
    rax = t198;

    // 0x1805c7566: add rcx, rax
    rcx = t199;

    // 0x1805c7570: pop rbp
    rbp = v2057;

    // 0x1803d1e08: mov rsp, r12
    rsp = v7160;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6143;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6411;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6705;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6746;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6833;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6911;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7152;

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
    rax = v7189;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180011a82: mov r14, rcx
    r14 = v7465;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v5573;

    // 0x180011aa1: movabs r11, 0xcd4419f4915f21d5
    r11 = 0xcd4419f4915f21d5;

    // 0x180011ab5: mov r10, r9
    r10 = v7479;

    // 0x180011ab8: imul r10, rsi
    r10 = t200;

    // 0x180011abc: mov r12, r10
    r12 = v7647;

    // 0x180011abf: shr r12, 0x20
    r12 = t201;

    // 0x180011ac3: mov rcx, r10
    rcx = v7647;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t202;

    // 0x180011aca: shr r12, cl
    r12 = t203;

    // 0x180011ad7: xor r12, r10
    r12 = t204;

    // 0x180011ada: imul r12, rsi
    r12 = t205;

    // 0x180011ae3: xor r12, r9
    r12 = t206;

    // 0x180011ae6: shl r14, 0x1b
    r14 = t207;

    // 0x180011aea: or r14, rdx
    r14 = t208;

    // 0x180011aed: mov r13, qword ptr [r8 + 0x10]
    r13 = 0x0;

    // 0x180011af1: mov rbp, qword ptr [r8 + 0x18]
    rbp = 0x0;

    // 0x180011af5: mov rcx, rbp
    rcx = v7723;

    // 0x180011af8: sub rcx, r13
    rcx = v7725;

    // 0x180011afb: lea rdx, [rbx + r13]
    rdx = v7635;

    // 0x180011b12: imul rdi, r12
    rdi = t209;

    // 0x180011b16: xor rdi, r11
    rdi = t210;

    // 0x180011b19: or rdx, rdi
    rdx = t211;

    // 0x180011b26: imul rcx, r12
    rcx = t212;

    // 0x180011b34: xor rsi, rcx
    rsi = t213;

    // 0x180011b37: imul r15, r12
    r15 = t214;

    // 0x180011b3b: xor r15, rax
    r15 = t215;

    // 0x180011b43: mov rax, rbp
    rax = v7723;

    // 0x180011b46: mov ecx, r15d
    rcx = t216;

    // 0x180011b4c: mov rcx, rsi
    rcx = v7794;

    // 0x180011b4f: sub rcx, rax
    rcx = v7833;

    // 0x180011b57: add rax, rbp
    rax = v7723;

    // 0x180011b5d: cmova rax, rdx
    rax = t217;

    // 0x180011b61: mov rsi, rax
    rsi = v7868;

    // 0x180011b64: lea rdx, [rsi + r15]
    rdx = t218;

    // 0x180011b68: mov ecx, r15d
    rcx = t219;

    // 0x180011b6b: shl rdx, cl
    rdx = t220;

    // 0x180011b78: imul rax, r12
    rax = t221;

    // 0x180011b86: xor rcx, qword ptr [rsp + 0x40]
    rcx = t222;

    // 0x180011b8b: xor rcx, rax
    rcx = t223;

    // 0x180011b98: imul rax, r12
    rax = t224;

    // 0x180011ba3: sub r8, rax
    r8 = t225;

    // 0x180011ba6: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t254;
    *(uint8_t*)0x7fff001feec6 = t255;
    *(uint8_t*)0x7fff001feec5 = t256;
    *(uint8_t*)0x7fff001feec4 = t257;
    *(uint8_t*)0x7fff001feec3 = t258;
    *(uint8_t*)0x7fff001feec2 = t259;
    *(uint8_t*)0x7fff001feec1 = t260;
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
    *(uint8_t*)0x7fff001feee7 = t261;
    *(uint8_t*)0x7fff001feee6 = t262;
    *(uint8_t*)0x7fff001feee5 = t263;
    *(uint8_t*)0x7fff001feee4 = t264;
    *(uint8_t*)0x7fff001feee3 = t265;
    *(uint8_t*)0x7fff001feee2 = t266;
    *(uint8_t*)0x7fff001feee1 = t267;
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
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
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
    *(uint8_t*)0x7fff001fef0f = t275;
    *(uint8_t*)0x7fff001fef0e = t276;
    *(uint8_t*)0x7fff001fef0d = t277;
    *(uint8_t*)0x7fff001fef0c = t278;
    *(uint8_t*)0x7fff001fef0b = t279;
    *(uint8_t*)0x7fff001fef0a = t280;
    *(uint8_t*)0x7fff001fef09 = t281;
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
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t296;
    *(uint8_t*)0x7fff001fef7e = t297;
    *(uint8_t*)0x7fff001fef7d = t298;
    *(uint8_t*)0x7fff001fef7c = t299;
    *(uint8_t*)0x7fff001fef7b = t300;
    *(uint8_t*)0x7fff001fef7a = t301;
    *(uint8_t*)0x7fff001fef79 = t302;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t303;
    *(uint8_t*)0x7fff001fefbe = t304;
    *(uint8_t*)0x7fff001fefbd = t305;
    *(uint8_t*)0x7fff001fefbc = t306;
    *(uint8_t*)0x7fff001fefbb = t307;
    *(uint8_t*)0x7fff001fefba = t308;
    *(uint8_t*)0x7fff001fefb9 = t309;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b7380: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814612a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814612b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805c6652: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805c6661: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xb7;
    *(uint8_t*)0x7fff001fedbe = 0xd;
    *(uint8_t*)0x7fff001fedbd = 0x3a;
    *(uint8_t*)0x7fff001fedbc = 0xe6;
    *(uint8_t*)0x7fff001fedbb = 0x9e;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0x97;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1805c666a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1805c6673: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x1805c667f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1805c6688: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t324;
    *(uint8_t*)0x7fff001fed36 = t325;
    *(uint8_t*)0x7fff001fed35 = t326;
    *(uint8_t*)0x7fff001fed34 = t327;
    *(uint8_t*)0x7fff001fed33 = t328;
    *(uint8_t*)0x7fff001fed32 = t329;
    *(uint8_t*)0x7fff001fed31 = t330;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x1805c66a7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd40ebdcedff58b7c;

    // 0x1805c66f6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x1805c6701: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t331;
    *(uint8_t*)0x7fff001fed2e = t332;
    *(uint8_t*)0x7fff001fed2d = t333;
    *(uint8_t*)0x7fff001fed2c = t334;
    *(uint8_t*)0x7fff001fed2b = t335;
    *(uint8_t*)0x7fff001fed2a = t336;
    *(uint8_t*)0x7fff001fed29 = t337;
    *(uint64_t*)0x7fff001fed28 = v2949;

    // 0x1805c6716: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t338;
    *(uint8_t*)0x7fff001fed1e = t339;
    *(uint8_t*)0x7fff001fed1d = t340;
    *(uint8_t*)0x7fff001fed1c = t341;
    *(uint8_t*)0x7fff001fed1b = t342;
    *(uint8_t*)0x7fff001fed1a = t343;
    *(uint8_t*)0x7fff001fed19 = t344;
    *(uint64_t*)0x7fff001fed18 = v2964;

    // 0x1805c6728: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t345;
    *(uint8_t*)0x7fff001fed26 = t346;
    *(uint8_t*)0x7fff001fed25 = t347;
    *(uint8_t*)0x7fff001fed24 = t348;
    *(uint8_t*)0x7fff001fed23 = t349;
    *(uint8_t*)0x7fff001fed22 = t350;
    *(uint8_t*)0x7fff001fed21 = t351;
    *(uint64_t*)0x7fff001fed20 = v2986;

    // 0x1805c6736: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t352;
    *(uint8_t*)0x7fff001fede6 = t353;
    *(uint8_t*)0x7fff001fede5 = t354;
    *(uint8_t*)0x7fff001fede4 = t355;
    *(uint8_t*)0x7fff001fede3 = t356;
    *(uint8_t*)0x7fff001fede2 = t357;
    *(uint8_t*)0x7fff001fede1 = t358;
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x1805c6748: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t359;
    *(uint8_t*)0x7fff001fed16 = t360;
    *(uint8_t*)0x7fff001fed15 = t361;
    *(uint8_t*)0x7fff001fed14 = t362;
    *(uint8_t*)0x7fff001fed13 = t363;
    *(uint8_t*)0x7fff001fed12 = t364;
    *(uint8_t*)0x7fff001fed11 = t365;
    *(uint64_t*)0x7fff001fed10 = v3014;

    // 0x1805c6756: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1805c6761: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x1805c676f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3053;

    // 0x1805c67de: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3196;

    // 0x1805c681c: movups xmmword ptr [rdx + r13], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1805c6851: mov dword ptr [rsi + r13], edx
    *(uint32_t*)0x7fff001fecf0 = 0x598698d2;

    // 0x1805c6890: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x6;
    *(uint8_t*)0x7fff001fecf6 = 0xbe;
    *(uint8_t*)0x7fff001fecf5 = 0x82;
    *(uint8_t*)0x7fff001fecf4 = 0x5a;
    *(uint8_t*)0x7fff001fecf3 = 0x59;
    *(uint8_t*)0x7fff001fecf2 = 0x87;
    *(uint8_t*)0x7fff001fecf1 = 0x98;
    *(uint64_t*)0x7fff001fecf0 = v3408;

    // 0x1805c68aa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3450;

    // 0x1805c68ff: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x1805c690b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x6;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0x82;
    *(uint8_t*)0x7fff001fedcc = 0x5a;
    *(uint8_t*)0x7fff001fedcb = 0x59;
    *(uint8_t*)0x7fff001fedca = 0x87;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v3558;

    // 0x1805c693d: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x1a6786735;

    // 0x1805c6944: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1805c6a55: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xd5;
    *(uint8_t*)0x7fff001fedde = 0x42;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xa3;
    *(uint8_t*)0x7fff001feddb = 0x5e;
    *(uint8_t*)0x7fff001fedda = 0x99;
    *(uint8_t*)0x7fff001fedd9 = 0x4b;
    *(uint64_t*)0x7fff001fedd8 = v3976;

    // 0x1805c6a65: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4016;

    // 0x1805c6a85: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa5a8cbbccf1ea71;

    // 0x1805c6a88: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805c6a98: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa5a8cbbccf1ea72;

    // 0x1805c6aa1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4086;

    // 0x1805c6ad4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0xbe;
    *(uint8_t*)0x7fff001fed8d = 0x82;
    *(uint8_t*)0x7fff001fed8c = 0x5a;
    *(uint8_t*)0x7fff001fed8b = 0x59;
    *(uint8_t*)0x7fff001fed8a = 0x87;
    *(uint8_t*)0x7fff001fed89 = 0x98;
    *(uint64_t*)0x7fff001fed88 = v4140;

    // 0x1805c6b1d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4218;

    // 0x1805c6bff: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4479;

    // 0x1805c6c06: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xbb;
    *(uint8_t*)0x7fff001fed4e = 0x64;
    *(uint8_t*)0x7fff001fed4d = 0x33;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x35;
    *(uint8_t*)0x7fff001fed4a = 0xa2;
    *(uint8_t*)0x7fff001fed49 = 0x97;
    *(uint64_t*)0x7fff001fed48 = v4494;

    // 0x1805c6c5c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6151ad07dcf86e8;

    // 0x1805c6c69: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4610;

    // 0x1805c6c80: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f4349d603477b35;

    // 0x1805c6c86: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4649;

    // 0x1805c6c99: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f4349d603477b36;

    // 0x1805c6d02: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xc6;
    *(uint8_t*)0x7fff001fedae = 0x2f;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x79;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0xcb;
    *(uint64_t*)0x7fff001feda8 = v2859;

    // 0x1805c6d0b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4800;

    // 0x1805c6d38: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4855;

    // 0x1805c6d83: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4944;

    // 0x1805c6dcd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5031;

    // 0x1805c6de2: and ecx, esi
    *(bytes<0>*)<sym> = t380;

    // 0x1805c6de7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v5063;

    // 0x1805c6e1a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v5134;

    // 0x1805c6ead: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t395;
    *(uint8_t*)0x7fff001fed96 = t396;
    *(uint8_t*)0x7fff001fed95 = t397;
    *(uint8_t*)0x7fff001fed94 = t398;
    *(uint8_t*)0x7fff001fed93 = t399;
    *(uint8_t*)0x7fff001fed92 = t400;
    *(uint8_t*)0x7fff001fed91 = t401;
    *(uint64_t*)0x7fff001fed90 = v5305;

    // 0x1805c6f18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v5425;

    // 0x1805c6f52: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5493;

    // 0x1805c6f94: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5573;

    // 0x1805c6f98: and r12d, edi
    *(bytes<0>*)<sym> = t409;

    // 0x1805c6f9b: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t410;
    *(uint8_t*)0x7fff001fee16 = t411;
    *(uint8_t*)0x7fff001fee15 = t412;
    *(uint8_t*)0x7fff001fee14 = t413;
    *(uint8_t*)0x7fff001fee13 = t414;
    *(uint8_t*)0x7fff001fee12 = t415;
    *(uint8_t*)0x7fff001fee11 = t416;
    *(uint64_t*)0x7fff001fee10 = v5589;

    // 0x1805c6fa9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v5618;

    // 0x1805c70d5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5954;

    // 0x1805c7114: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6038;

    // 0x1805c711e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t424;
    *(uint8_t*)0x7fff001fee0e = t425;
    *(uint8_t*)0x7fff001fee0d = t426;
    *(uint8_t*)0x7fff001fee0c = t427;
    *(uint8_t*)0x7fff001fee0b = t428;
    *(uint8_t*)0x7fff001fee0a = t429;
    *(uint8_t*)0x7fff001fee09 = t430;
    *(uint64_t*)0x7fff001fee08 = v6062;

    // 0x1805c7147: movzx eax, al
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1805c714e: and eax, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x1805c715f: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v6070;

    // 0x1805c7162: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t441;
    *(uint8_t*)0x7fff001fee7e = t442;
    *(uint8_t*)0x7fff001fee7d = t443;
    *(uint8_t*)0x7fff001fee7c = t444;
    *(uint8_t*)0x7fff001fee7b = t445;
    *(uint8_t*)0x7fff001fee7a = t446;
    *(uint8_t*)0x7fff001fee79 = t447;
    *(uint64_t*)0x7fff001fee78 = v6143;

    // 0x1805c721c: mov qword ptr [r10 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t448;
    *(uint8_t*)0x7fff001feebe = t449;
    *(uint8_t*)0x7fff001feebd = t450;
    *(uint8_t*)0x7fff001feebc = t451;
    *(uint8_t*)0x7fff001feebb = t452;
    *(uint8_t*)0x7fff001feeba = t453;
    *(uint8_t*)0x7fff001feeb9 = t454;
    *(uint64_t*)0x7fff001feeb8 = v6411;

    // 0x1805c7296: cmp r11, r8
    *(bytes<0>*)<sym> = 0xfffffffff8000001;

    // 0x1805c729f: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x25fffffff;

    // 0x1805c72fb: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t455;
    *(uint8_t*)0x7fff001feec6 = t456;
    *(uint8_t*)0x7fff001feec5 = t457;
    *(uint8_t*)0x7fff001feec4 = t458;
    *(uint8_t*)0x7fff001feec3 = t459;
    *(uint8_t*)0x7fff001feec2 = t460;
    *(uint8_t*)0x7fff001feec1 = t461;
    *(uint64_t*)0x7fff001feec0 = v6705;

    // 0x1805c7321: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t462;
    *(uint8_t*)0x7fff001feee6 = t463;
    *(uint8_t*)0x7fff001feee5 = t464;
    *(uint8_t*)0x7fff001feee4 = t465;
    *(uint8_t*)0x7fff001feee3 = t466;
    *(uint8_t*)0x7fff001feee2 = t467;
    *(uint8_t*)0x7fff001feee1 = t468;
    *(uint64_t*)0x7fff001feee0 = v6746;

    // 0x1805c737a: mov qword ptr [r8 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t469;
    *(uint8_t*)0x7fff001feefe = t470;
    *(uint8_t*)0x7fff001feefd = t471;
    *(uint8_t*)0x7fff001feefc = t472;
    *(uint8_t*)0x7fff001feefb = t473;
    *(uint8_t*)0x7fff001feefa = t474;
    *(uint8_t*)0x7fff001feef9 = t475;
    *(uint64_t*)0x7fff001feef8 = v6833;

    // 0x1805c73b0: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t476;
    *(uint8_t*)0x7fff001fef0e = t477;
    *(uint8_t*)0x7fff001fef0d = t478;
    *(uint8_t*)0x7fff001fef0c = t479;
    *(uint8_t*)0x7fff001fef0b = t480;
    *(uint8_t*)0x7fff001fef0a = t481;
    *(uint8_t*)0x7fff001fef09 = t482;
    *(uint64_t*)0x7fff001fef08 = v6911;

    // 0x1805c749c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t483;
    *(uint8_t*)0x7fff001fef36 = t484;
    *(uint8_t*)0x7fff001fef35 = t485;
    *(uint8_t*)0x7fff001fef34 = t486;
    *(uint8_t*)0x7fff001fef33 = t487;
    *(uint8_t*)0x7fff001fef32 = t488;
    *(uint8_t*)0x7fff001fef31 = t489;
    *(uint64_t*)0x7fff001fef30 = v7152;

    // 0x1805c74b6: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7189;

    // 0x1805c74f3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t490;
    *(uint8_t*)0x7fff001fefde = t491;
    *(uint8_t*)0x7fff001fefdd = t492;
    *(uint8_t*)0x7fff001fefdc = t493;
    *(uint8_t*)0x7fff001fefdb = t494;
    *(uint8_t*)0x7fff001fefda = t495;
    *(uint8_t*)0x7fff001fefd9 = t496;
    *(uint64_t*)0x7fff001fefd8 = v7268;

    // 0x1803d1e0b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1e10;

    // 0x1803d1e18: call 0x180011a72
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1e1d;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t497;
    *(uint8_t*)0x7fff001feff6 = t498;
    *(uint8_t*)0x7fff001feff5 = t499;
    *(uint8_t*)0x7fff001feff4 = t500;
    *(uint8_t*)0x7fff001feff3 = t501;
    *(uint8_t*)0x7fff001feff2 = t502;
    *(uint8_t*)0x7fff001feff1 = t503;
    *(uint64_t*)0x7fff001feff0 = v7473;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t504;
    *(uint8_t*)0x7fff001fefee = t505;
    *(uint8_t*)0x7fff001fefed = t506;
    *(uint8_t*)0x7fff001fefec = t507;
    *(uint8_t*)0x7fff001fefeb = t508;
    *(uint8_t*)0x7fff001fefea = t509;
    *(uint8_t*)0x7fff001fefe9 = t510;
    *(uint64_t*)0x7fff001fefe8 = v7477;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t511;
    *(uint8_t*)0x7fff001fefe6 = t512;
    *(uint8_t*)0x7fff001fefe5 = t513;
    *(uint8_t*)0x7fff001fefe4 = t514;
    *(uint8_t*)0x7fff001fefe3 = t515;
    *(uint8_t*)0x7fff001fefe2 = t516;
    *(uint8_t*)0x7fff001fefe1 = t517;
    *(uint64_t*)0x7fff001fefe0 = v7497;

    // 0x180011a78: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7487;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t518;
    *(uint8_t*)0x7fff001fefd6 = t519;
    *(uint8_t*)0x7fff001fefd5 = t520;
    *(uint8_t*)0x7fff001fefd4 = t521;
    *(uint8_t*)0x7fff001fefd3 = t522;
    *(uint8_t*)0x7fff001fefd2 = t523;
    *(uint8_t*)0x7fff001fefd1 = t524;
    *(uint64_t*)0x7fff001fefd0 = v7493;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t525;
    *(uint8_t*)0x7fff001fefce = t526;
    *(uint8_t*)0x7fff001fefcd = t527;
    *(uint8_t*)0x7fff001fefcc = t528;
    *(uint8_t*)0x7fff001fefcb = t529;
    *(uint8_t*)0x7fff001fefca = t530;
    *(uint8_t*)0x7fff001fefc9 = t531;
    *(uint64_t*)0x7fff001fefc8 = v7451;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t532;
    *(uint8_t*)0x7fff001fefc6 = t533;
    *(uint8_t*)0x7fff001fefc5 = t534;
    *(uint8_t*)0x7fff001fefc4 = t535;
    *(uint8_t*)0x7fff001fefc3 = t536;
    *(uint8_t*)0x7fff001fefc2 = t537;
    *(uint8_t*)0x7fff001fefc1 = t538;
    *(uint64_t*)0x7fff001fefc0 = v7507;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t539;
    *(uint8_t*)0x7fff001fefbe = t540;
    *(uint8_t*)0x7fff001fefbd = t541;
    *(uint8_t*)0x7fff001fefbc = t542;
    *(uint8_t*)0x7fff001fefbb = t543;
    *(uint8_t*)0x7fff001fefba = t544;
    *(uint8_t*)0x7fff001fefb9 = t545;
    *(uint64_t*)0x7fff001fefb8 = v7485;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v7479;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v7635;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t553;
    *(uint8_t*)0x7fff001fefa6 = t554;
    *(uint8_t*)0x7fff001fefa5 = t555;
    *(uint8_t*)0x7fff001fefa4 = t556;
    *(uint8_t*)0x7fff001fefa3 = t557;
    *(uint8_t*)0x7fff001fefa2 = t558;
    *(uint8_t*)0x7fff001fefa1 = t559;
    *(uint64_t*)0x7fff001fefa0 = v7457;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7735;

    // 0x180011b3e: cmp rdx, rsi
    *(bytes<0>*)<sym> = t560;

    // 0x180011b46: mov ecx, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x180011b52: cmp rbp, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x180011b5a: cmp rdx, rax
    *(bytes<0>*)<sym> = v7779;

    // 0x180011b68: mov ecx, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x180011ba6: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1;
    *(uint8_t*)0x7fff001fef69 = 0x1b;
    *(uint64_t*)0x7fff001fef68 = 0x180011ba9;

    // 0x8e625104a15435fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8e625104a15435fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x8e625104a15435ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8e625104a1543601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8e625104a1543603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8e625104a1543605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8e625104a1543607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8e625104a1543609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x8e625104a154360b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x8e625104a154360d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8e625104a154360f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x8e625104a1543611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x8e625104a1543613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8e625104a1543615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8e625104a1543617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8e625104a1543619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8e625104a154361b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8e625104a154361d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8e625104a154361f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8e625104a1543621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8e625104a1543623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8e625104a1543625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8e625104a1543627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8e625104a1543629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8e625104a154362b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8e625104a154362d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8e625104a154362f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8e625104a1543631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8e625104a1543633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8e625104a1543635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8e625104a1543637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8e625104a1543639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8e625104a154363b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8e625104a154363d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8e625104a154363f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8e625104a1543641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8e625104a1543643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8e625104a1543645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8e625104a1543647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8e625104a1543649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8e625104a154364b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8e625104a154364d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8e625104a154364f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;
```
