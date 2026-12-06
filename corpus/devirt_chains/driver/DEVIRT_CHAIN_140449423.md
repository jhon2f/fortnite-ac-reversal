# Devirtualized pseudocode — chain driver_140449423

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449423` |
| seed | `0x1688183da8003f78` |
| insns_emulated | `3415` |
| expected_insns | `786` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3273e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 748 |
| raw mem_writes | 6166 |
| stmts after lifting | 1864 |
| constant-only writes before fold | 986 |
| constant-only writes after fold  | 986 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3273e7
```

## CSE common sub-expressions

```
    t1 = (v3292 ^ v3290)
    t2 = (v3294 * v3290)
    t3 = (v3305 >> 0x3c)
    t4 = (v3314 >> 0x20)
    t5 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
    t6 = (v3323 ^ v3301)
    t7 = (v3350 * v3290)
    t8 = (v3363 ^ v3361)
    t9 = (v3365 * v3361)
   t10 = (v3376 >> 0x3c)
   t11 = (v3385 >> 0x20)
   t12 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
   t13 = (v3394 ^ v3372)
   t14 = (v3401 * v3361)
   t15 = (v3357 ^ v3408)
   t16 = (v3423 ^ v3421)
   t17 = (v3436 * v3421)
   t18 = (v3447 >> 0x3c)
   t19 = (v3456 >> 0x20)
   t20 = (v3458 >> (zext<64>(extract<7:0>(v3449)) & 0x3f))
   t21 = (v3472 ^ v3412)
   t22 = (v3465 ^ v3443)
   t23 = (v3481 * v3421)
   t24 = (v3488 ^ v3419)
   t25 = (v3510 ^ v3503)
   t26 = (v3512 | v3474)
   t27 = (v3528 ^ v3526)
   t28 = (v3530 * v3526)
   t29 = (v3541 >> 0x3c)
   t30 = (v3550 >> 0x20)
   t31 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t32 = (v3559 ^ v3537)
   t33 = (v3566 * v3526)
   t34 = (v3573 ^ v3419)
   t35 = (v3584 ^ v3577)
   t36 = (v3586 | v3519)
   t37 = concat(0x0, ((v3607 == 1) ? 0x1 : 0x0))
   t38 = (v4550 ^ v4548)
   t39 = (v4552 * v4548)
   t40 = (v4563 >> 0x3c)
   t41 = (v4572 >> 0x20)
   t42 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t43 = (v4590 ^ v4588)
   t44 = (v4592 * v4588)
   t45 = (v4603 >> 0x3c)
   t46 = (v4612 >> 0x20)
   t47 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t48 = (v4581 ^ v4559)
   t49 = (v4628 * v4548)
   t50 = (v4621 ^ v4599)
   t51 = (v4639 * v4588)
   t52 = (v4646 ^ v4635)
   t53 = (v4657 + v4650)
   t54 = (v4669 ^ v4667)
   t55 = (v4671 * v4667)
   t56 = (v4682 >> 0x3c)
   t57 = (v4691 >> 0x20)
   t58 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t59 = (v4700 ^ v4678)
   t60 = (v4707 * v4667)
   t61 = (v4714 ^ v4635)
   t62 = (v4725 ^ v4718)
   t63 = (v4736 ^ v4734)
   t64 = (v4738 * v4734)
   t65 = (v4749 >> 0x3c)
   t66 = (v4758 >> 0x20)
   t67 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
   t68 = (v4767 ^ v4745)
   t69 = (v4774 * v4734)
   t70 = (v4781 ^ v4635)
   t71 = (v4792 ^ v4785)
   t72 = (v4794 | v4727)
   t73 = concat(0x0, ((v4813 == 1) ? 0x1 : 0x0))
   t74 = (v4819 ^ v4817)
   t75 = (v4821 * v4817)
   t76 = (v4832 >> 0x3c)
   t77 = (v4841 >> 0x20)
   t78 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t79 = (v4850 ^ v4828)
   t80 = (v4857 * v4817)
   t81 = (v4864 ^ v4635)
   t82 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4889)
   t84 = (v4901 ^ v4899)
   t85 = (v4903 * v4899)
   t86 = (v4914 >> 0x3c)
   t87 = (v4923 >> 0x20)
   t88 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t89 = (v4941 ^ v4939)
   t90 = (v4943 * v4939)
   t91 = (v4954 >> 0x3c)
   t92 = (v4963 >> 0x20)
   t93 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t94 = (v4932 ^ v4910)
   t95 = (v4979 * v4899)
   t96 = (v4972 ^ v4950)
   t97 = (v4990 * v4939)
   t98 = (v4997 ^ v4986)
   t99 = (v5008 ^ v5001)
  t100 = (v5019 ^ v5017)
  t101 = (v5021 * v5017)
  t102 = (v5032 >> 0x3c)
  t103 = (v5041 >> 0x20)
  t104 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t105 = (v5050 ^ v5028)
  t106 = (v5057 * v5017)
  t107 = (v5064 ^ v4986)
  t108 = (v5075 ^ v5068)
  t109 = (v5086 ^ v5084)
  t110 = (v5088 * v5084)
  t111 = (v5099 >> 0x3c)
  t112 = (v5108 >> 0x20)
  t113 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
  t114 = (v5077 | v5010)
  t115 = (v5117 ^ v5095)
  t116 = (v5131 * v5084)
  t117 = (v5138 ^ v4986)
  t118 = (v5149 ^ v5142)
  t119 = (v4659 * v4897)
  t120 = (v5188 - v5158)
  t121 = (v5151 | v5124)
  t122 = concat(0x0, ((v5225 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5233)
  t124 = concat(extract<63:8>(v5124), 0x0)
  t125 = (v5250 | v5181)
  t126 = (v5279 | v5268)
  t127 = (v5304 * v5286)
  t128 = (v5310 + v5306)
  t129 = (v5312 * v3786)
  t130 = (v3786 ^ v5324)
  t131 = (v5326 * v5324)
  t132 = (v5337 >> 0x3c)
  t133 = (v5346 >> 0x20)
  t134 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
  t135 = (v5355 ^ v5333)
  t136 = (v5362 * v5324)
  t137 = (v5369 ^ v4986)
  t138 = (v5198 + v5158)
  t139 = (v5373 - v5380)
  t140 = (v5396 + v5388)
  t141 = (v5398 * v5234)
  t142 = (v5406 + v5380)
  t143 = (v5487 - v5410)
  t144 = (v5501 - v5410)
  t145 = (v5521 ^ v5519)
  t146 = (v5523 * v5519)
  t147 = (v5534 >> 0x3c)
  t148 = (v5543 >> 0x20)
  t149 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t150 = (v5559 + v5511)
  t151 = (v5552 ^ v5530)
  t152 = (v5569 * v5519)
  t153 = (v5576 ^ v3419)
  t154 = (v5580 - v5410)
  t155 = (v5625 - v5593)
  t156 = (v5647 + v5639)
  t157 = (v5593 + v3760)
  t158 = (v5673 + v5665)
  t159 = (v5712 * v5708)
  t160 = (v5718 * v5710)
  t161 = (v5726 + v5720)
  t162 = (v5720 - v5738)
  t163 = (v5708 + v5753)
  t164 = (v5761 * v5234)
  t165 = (v5234 | v5736)
  t166 = -(v5800)
  t167 = (v5810 * v5784)
  t168 = (v5822 * v5800)
  t169 = (v5824 - v5818)
  t170 = (v5840 + v5800)
  t171 = -(v5840)
  t172 = (v5858 - v5800)
  t173 = (v5860 + v3814)
  t174 = concat(extract<63:8>(v5977), 0x0)
  t175 = concat(extract<63:8>(v5800), ((v5225 == 0) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v5800), (((v5225 == 0) ? 0x1 : 0x0) & 0x6c))
  t177 = (v5784 | v5724)
  t178 = (v6035 * v6042)
  t179 = (v6026 + v6044)
  t180 = (v6056 + v6048)
  t181 = (v6017 * v6042)
  t182 = (v6066 * v6070)
  t183 = (v6058 + v6074)
  t184 = (v5753 - v5769)
  t185 = (v6112 + v6104)
  t186 = zext<?>(v6154)
  t187 = (v6170 * v6157)
  t188 = (v6178 + v6168)
  t189 = (v6201 * v6203)
  t190 = (v6209 + v6205)
  t191 = (v6211 * v6219)
  t192 = (v6236 * v6203)
  t193 = (v6242 + v6238)
  t194 = (v6244 * v3814)
  t195 = (v6269 * v6271)
  t196 = (v6072 * v6277)
  t197 = (v6279 + v6273)
  t198 = (v6301 * v6271)
  t199 = (v6271 * v6277)
  t200 = (v6303 + v6311)
  t201 = (v6293 + v6311)
  t202 = (v6307 + v6311)
  t203 = (v6435 - v6219)
  t204 = (v6452 + v6219)
  t205 = (v6569 + v6561)
  t206 = (v6591 + v6583)
  t207 = (v6613 + v6605)
  t208 = (v5714 + v3788)
  t209 = (v6627 + v5738)
  t210 = (v6635 + v5769)
  t211 = (v6683 + v6675)
  t212 = (v6685 + v5689)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v3288)
  t298 = extract<55:48>(v3288)
  t299 = extract<47:40>(v3288)
  t300 = extract<39:32>(v3288)
  t301 = extract<31:24>(v3288)
  t302 = extract<23:16>(v3288)
  t303 = extract<15:8>(v3288)
  t304 = extract<63:56>(v3419)
  t305 = extract<55:48>(v3419)
  t306 = extract<47:40>(v3419)
  t307 = extract<39:32>(v3419)
  t308 = extract<31:24>(v3419)
  t309 = extract<23:16>(v3419)
  t310 = extract<15:8>(v3419)
  t311 = extract<63:56>(v3745)
  t312 = extract<55:48>(v3745)
  t313 = extract<47:40>(v3745)
  t314 = extract<39:32>(v3745)
  t315 = extract<31:24>(v3745)
  t316 = extract<23:16>(v3745)
  t317 = extract<15:8>(v3745)
  t318 = extract<63:56>(v3773)
  t319 = extract<55:48>(v3773)
  t320 = extract<47:40>(v3773)
  t321 = extract<39:32>(v3773)
  t322 = extract<31:24>(v3773)
  t323 = extract<23:16>(v3773)
  t324 = extract<15:8>(v3773)
  t325 = extract<63:56>(v3801)
  t326 = extract<55:48>(v3801)
  t327 = extract<47:40>(v3801)
  t328 = extract<39:32>(v3801)
  t329 = extract<31:24>(v3801)
  t330 = extract<23:16>(v3801)
  t331 = extract<15:8>(v3801)
  t332 = extract<63:56>(v3814)
  t333 = extract<55:48>(v3814)
  t334 = extract<47:40>(v3814)
  t335 = extract<39:32>(v3814)
  t336 = extract<31:24>(v3814)
  t337 = extract<23:16>(v3814)
  t338 = extract<15:8>(v3814)
  t339 = extract<63:56>(v3827)
  t340 = extract<55:48>(v3827)
  t341 = extract<47:40>(v3827)
  t342 = extract<39:32>(v3827)
  t343 = extract<31:24>(v3827)
  t344 = extract<23:16>(v3827)
  t345 = extract<15:8>(v3827)
  t346 = extract<63:56>(v3840)
  t347 = extract<55:48>(v3840)
  t348 = extract<47:40>(v3840)
  t349 = extract<39:32>(v3840)
  t350 = extract<31:24>(v3840)
  t351 = extract<23:16>(v3840)
  t352 = extract<15:8>(v3840)
  t353 = (v4868 - v4875)
  t354 = (extract<31:0>(v4887) & extract<31:0>(v4815))
  t355 = extract<63:56>(v4897)
  t356 = extract<55:48>(v4897)
  t357 = extract<47:40>(v4897)
  t358 = extract<39:32>(v4897)
  t359 = extract<31:24>(v4889)
  t360 = extract<23:16>(v4889)
  t361 = extract<15:8>(v4889)
  t362 = (extract<31:0>(v5227) & 0x1)
  t363 = extract<63:56>(v5286)
  t364 = extract<55:48>(v5286)
  t365 = extract<47:40>(v5286)
  t366 = extract<39:32>(v5286)
  t367 = extract<31:24>(v5286)
  t368 = extract<23:16>(v5286)
  t369 = extract<15:8>(v5286)
  t370 = extract<63:56>(v5689)
  t371 = extract<55:48>(v5689)
  t372 = extract<47:40>(v5689)
  t373 = extract<39:32>(v5689)
  t374 = extract<31:24>(v5689)
  t375 = extract<23:16>(v5689)
  t376 = extract<15:8>(v5689)
  t377 = extract<63:56>(v5738)
  t378 = extract<55:48>(v5738)
  t379 = extract<47:40>(v5738)
  t380 = extract<39:32>(v5738)
  t381 = extract<31:24>(v5738)
  t382 = extract<23:16>(v5738)
  t383 = extract<15:8>(v5738)
  t384 = extract<63:56>(v5769)
  t385 = extract<55:48>(v5769)
  t386 = extract<47:40>(v5769)
  t387 = extract<39:32>(v5769)
  t388 = extract<31:24>(v5769)
  t389 = extract<23:16>(v5769)
  t390 = extract<15:8>(v5769)
  t391 = extract<63:56>(v5942)
  t392 = extract<55:48>(v5942)
  t393 = extract<47:40>(v5942)
  t394 = extract<39:32>(v5942)
  t395 = extract<31:24>(v5942)
  t396 = extract<23:16>(v5942)
  t397 = extract<15:8>(v5942)
  t398 = extract<63:56>(v5932)
  t399 = extract<55:48>(v5932)
  t400 = extract<47:40>(v5932)
  t401 = extract<39:32>(v5932)
  t402 = extract<31:24>(v5932)
  t403 = extract<23:16>(v5932)
  t404 = extract<15:8>(v5932)
  t405 = extract<63:56>(v5320)
  t406 = extract<55:48>(v5320)
  t407 = extract<47:40>(v5320)
  t408 = extract<39:32>(v5320)
  t409 = extract<31:24>(v5320)
  t410 = extract<23:16>(v5320)
  t411 = extract<15:8>(v5320)
  t412 = extract<63:56>(v5977)
  t413 = extract<55:48>(v5977)
  t414 = extract<47:40>(v5977)
  t415 = extract<39:32>(v5977)
  t416 = extract<31:24>(v5977)
  t417 = extract<23:16>(v5977)
  t418 = extract<15:8>(v5977)
  t419 = (((v5225 == 0) ? 0x1 : 0x0) & 0x6c)
  t420 = zext<?>(v6153)
  t421 = extract<63:56>(v6182)
  t422 = extract<55:48>(v6182)
  t423 = extract<47:40>(v6182)
  t424 = extract<39:32>(v6182)
  t425 = extract<31:24>(v6182)
  t426 = extract<23:16>(v6182)
  t427 = extract<15:8>(v6182)
  t428 = extract<63:56>(v6221)
  t429 = extract<55:48>(v6221)
  t430 = extract<47:40>(v6221)
  t431 = extract<39:32>(v6221)
  t432 = extract<31:24>(v6221)
  t433 = extract<23:16>(v6221)
  t434 = extract<15:8>(v6221)
  t435 = extract<63:56>(v6252)
  t436 = extract<55:48>(v6252)
  t437 = extract<47:40>(v6252)
  t438 = extract<39:32>(v6252)
  t439 = extract<31:24>(v6252)
  t440 = extract<23:16>(v6252)
  t441 = extract<15:8>(v6252)
  t442 = extract<63:56>(v6407)
  t443 = extract<55:48>(v6407)
  t444 = extract<47:40>(v6407)
  t445 = extract<39:32>(v6407)
  t446 = extract<31:24>(v6407)
  t447 = extract<23:16>(v6407)
  t448 = extract<15:8>(v6407)
  t449 = extract<63:56>(v6456)
  t450 = extract<55:48>(v6456)
  t451 = extract<47:40>(v6456)
  t452 = extract<39:32>(v6456)
  t453 = extract<31:24>(v6456)
  t454 = extract<23:16>(v6456)
  t455 = extract<15:8>(v6456)
  t456 = extract<7:0>(v6761)
  t457 = (0x2 * extract<7:0>(v6761))
  t458 = (0x3 * extract<7:0>(v6761))
  t459 = (0x4 * extract<7:0>(v6761))
  t460 = (0x5 * extract<7:0>(v6761))
  t461 = (0x6 * extract<7:0>(v6761))
  t462 = (0x7 * extract<7:0>(v6761))
  t463 = (0x8 * extract<7:0>(v6761))
  t464 = (0x9 * extract<7:0>(v6761))
  t465 = (0xa * extract<7:0>(v6761))
  t466 = (0xb * extract<7:0>(v6761))
  t467 = (0xc * extract<7:0>(v6761))
  t468 = (0xd * extract<7:0>(v6761))
  t469 = (0xe * extract<7:0>(v6761))
  t470 = (0xf * extract<7:0>(v6761))
  t471 = (0x10 * extract<7:0>(v6761))
  t472 = (0x11 * extract<7:0>(v6761))
  t473 = (0x12 * extract<7:0>(v6761))
  t474 = (0x13 * extract<7:0>(v6761))
  t475 = (0x14 * extract<7:0>(v6761))
  t476 = (0x15 * extract<7:0>(v6761))
  t477 = (0x16 * extract<7:0>(v6761))
  t478 = (0x17 * extract<7:0>(v6761))
  t479 = (0x18 * extract<7:0>(v6761))
  t480 = (0x19 * extract<7:0>(v6761))
  t481 = (0x1a * extract<7:0>(v6761))
  t482 = (0x1b * extract<7:0>(v6761))
  t483 = (0x1c * extract<7:0>(v6761))
  t484 = (0x1d * extract<7:0>(v6761))
  t485 = (0x1e * extract<7:0>(v6761))
  t486 = (0x1f * extract<7:0>(v6761))
  t487 = (0x20 * extract<7:0>(v6761))
  t488 = (0x21 * extract<7:0>(v6761))
  t489 = (0x22 * extract<7:0>(v6761))
  t490 = (0x23 * extract<7:0>(v6761))
  t491 = (0x24 * extract<7:0>(v6761))
  t492 = (0x25 * extract<7:0>(v6761))
  t493 = (0x26 * extract<7:0>(v6761))
  t494 = (0x27 * extract<7:0>(v6761))
  t495 = (0x28 * extract<7:0>(v6761))
  t496 = (0x29 * extract<7:0>(v6761))
  t497 = (0x2a * extract<7:0>(v6761))
  t498 = (0x2b * extract<7:0>(v6761))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14013298f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a672ae: mov rbp, rsp
    rbp = v2770;

    // 0x142a672b8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a672c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142a67300: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142a67326: imul rsi, rax
    rsi = v2893;

    // 0x142a67376: mov rax, r11
    rax = v2860;

    // 0x142a67379: xor r11, r10
    r11 = v2975;

    // 0x142a67380: mov rcx, r11
    rcx = v2986;

    // 0x142a67387: mov r9, r11
    r9 = v2986;

    // 0x142a67394: mov r11, rax
    r11 = v2977;

    // 0x142a673a1: xor r11, rbx
    r11 = v3024;

    // 0x142a673a8: mov rcx, r11
    rcx = v3033;

    // 0x142a673af: mov r14, r11
    r14 = v3033;

    // 0x142a673c4: mov r10, rax
    r10 = v2977;

    // 0x142a673c7: mov r13, rax
    r13 = v2977;

    // 0x142a673d1: mov rax, r14
    rax = v3073;

    // 0x142a673de: xor r10, r11
    r10 = v3101;

    // 0x142a673e5: mov rcx, r10
    rcx = v3110;

    // 0x142a673ec: mov rbx, r10
    rbx = v3110;

    // 0x142a67426: mov r10, r13
    r10 = v3079;

    // 0x142a67437: xor r10, r11
    r10 = v3206;

    // 0x142a6743e: mov rcx, r10
    rcx = v3215;

    // 0x142a67445: mov r14, r10
    r14 = v3215;

    // 0x142a6746f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a67481: mov r14, rax
    r14 = v3288;

    // 0x142a67484: xor r14, r11
    r14 = t1;

    // 0x142a67487: imul r14, r11
    r14 = t2;

    // 0x142a6748b: mov rcx, r14
    rcx = v3301;

    // 0x142a6748e: shr rcx, 0x3c
    rcx = t3;

    // 0x142a67492: mov r10, r14
    r10 = v3301;

    // 0x142a67495: shr r10, 0x20
    r10 = t4;

    // 0x142a67499: shr r10, cl
    r10 = t5;

    // 0x142a674a6: xor r10, r14
    r10 = t6;

    // 0x142a674a9: imul r10, r11
    r10 = t7;

    // 0x142a674b7: mov r11, rax
    r11 = v3288;

    // 0x142a674ba: xor r11, r9
    r11 = t8;

    // 0x142a674bd: imul r11, r9
    r11 = t9;

    // 0x142a674c1: mov rcx, r11
    rcx = v3372;

    // 0x142a674c4: shr rcx, 0x3c
    rcx = t10;

    // 0x142a674c8: mov r14, r11
    r14 = v3372;

    // 0x142a674cb: shr r14, 0x20
    r14 = t11;

    // 0x142a674cf: shr r14, cl
    r14 = t12;

    // 0x142a674d2: xor r14, r11
    r14 = t13;

    // 0x142a674d5: imul r14, r9
    r14 = t14;

    // 0x142a674d9: xor r10, r14
    r10 = t15;

    // 0x142a674dc: mov r13, r14
    r13 = v3408;

    // 0x142a674e9: mov r11, rax
    r11 = v3288;

    // 0x142a674f0: xor r11, r9
    r11 = t16;

    // 0x142a674f3: imul r11, r9
    r11 = t17;

    // 0x142a674f7: mov rcx, r11
    rcx = v3443;

    // 0x142a674fa: shr rcx, 0x3c
    rcx = t18;

    // 0x142a674fe: mov r14, r11
    r14 = v3443;

    // 0x142a67501: shr r14, 0x20
    r14 = t19;

    // 0x142a67505: shr r14, cl
    r14 = t20;

    // 0x142a67512: xor rcx, r10
    rcx = t21;

    // 0x142a67515: xor r14, r11
    r14 = t22;

    // 0x142a67518: imul r14, r9
    r14 = t23;

    // 0x142a67523: xor r14, r13
    r14 = t24;

    // 0x142a67530: xor r9, r14
    r9 = t25;

    // 0x142a67533: or r9, rcx
    r9 = t26;

    // 0x142a67540: mov r11, rax
    r11 = v3288;

    // 0x142a67543: xor r11, r10
    r11 = t27;

    // 0x142a67546: imul r11, r10
    r11 = t28;

    // 0x142a6754a: mov rcx, r11
    rcx = v3537;

    // 0x142a6754d: shr rcx, 0x3c
    rcx = t29;

    // 0x142a67551: mov r14, r11
    r14 = v3537;

    // 0x142a67554: shr r14, 0x20
    r14 = t30;

    // 0x142a67558: shr r14, cl
    r14 = t31;

    // 0x142a6755b: xor r14, r11
    r14 = t32;

    // 0x142a6755e: imul r14, r10
    r14 = t33;

    // 0x142a67562: xor r14, r13
    r14 = t34;

    // 0x142a6756f: xor rcx, r14
    rcx = t35;

    // 0x142a67578: or rcx, r9
    rcx = t36;

    // 0x142a67580: sete al
    rax = t37;

    // 0x142a67596: mov r10, rax
    r10 = v3613;

    // 0x142a67599: or r10, r9
    r10 = v3642;

    // 0x142a675b4: or rdi, rcx
    rdi = v2938;

    // 0x142a675b7: or rdi, rsi
    rdi = v3706;

    // 0x142a675ba: or rdi, r10
    rdi = v3713;

    // 0x142a675c7: imul rcx, rdi
    rcx = v3727;

    // 0x142a675e1: imul rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142a675f1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a675f9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a67605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x142a6760a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a67619: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a67628: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a67637: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a67643: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a6766b: mov rsi, rdx
    rsi = v2805;

    // 0x142a67675: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2864;

    // 0x142a67679: mov rcx, rdx
    rcx = v3896;

    // 0x142a6768c: imul r8, qword ptr [rbp - 8]
    r8 = v3910;

    // 0x142a67691: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x142a676ed: sub r8, rdx
    r8 = v4021;

    // 0x142a67700: add rcx, rdx
    rcx = v4047;

    // 0x142a67707: add rcx, r10
    rcx = v4055;

    // 0x142a6770a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2977;

    // 0x142a6770e: mov r15, rdi
    r15 = v4075;

    // 0x142a6771d: mov r12, rdi
    r12 = v4075;

    // 0x142a6772e: mov rax, rdx
    rax = v4115;

    // 0x142a6773c: mov r8, r10
    r8 = v4128;

    // 0x142a6774a: add r8, r14
    r8 = v4141;

    // 0x142a6774d: mov rbx, r8
    rbx = v4145;

    // 0x142a67750: add r8, rax
    r8 = v4121;

    // 0x142a67760: add rax, rax
    rax = v4165;

    // 0x142a6776d: add r11, r8
    r11 = v4180;

    // 0x142a67770: mov rsi, r11
    rsi = v4182;

    // 0x142a67773: sub r11, rax
    r11 = v4182;

    // 0x142a67784: add r15, rax
    r15 = v4200;

    // 0x142a6778b: add r10, r15
    r10 = v4208;

    // 0x142a6779d: add rdx, rax
    rdx = v4238;

    // 0x142a677a0: add rdx, r10
    rdx = v4223;

    // 0x142a677b3: mov r15, r8
    r15 = v4155;

    // 0x142a677c6: mov rdi, r10
    rdi = v4274;

    // 0x142a677f3: mov rax, r10
    rax = v4274;

    // 0x142a67838: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x142a6785b: add rdx, rdi
    rdx = v4468;

    // 0x142a67876: mov rsi, r13
    rsi = v3786;

    // 0x142a67879: xor rsi, rdx
    rsi = t38;

    // 0x142a6787c: imul rsi, rdx
    rsi = t39;

    // 0x142a67880: mov rcx, rsi
    rcx = v4559;

    // 0x142a67883: shr rcx, 0x3c
    rcx = t40;

    // 0x142a67887: mov rax, rsi
    rax = v4559;

    // 0x142a6788a: shr rax, 0x20
    rax = t41;

    // 0x142a6788e: shr rax, cl
    rax = t42;

    // 0x142a6789b: mov r9, r13
    r9 = v3786;

    // 0x142a6789e: xor r9, r8
    r9 = t43;

    // 0x142a678a1: imul r9, r8
    r9 = t44;

    // 0x142a678a5: mov rcx, r9
    rcx = v4599;

    // 0x142a678a8: shr rcx, 0x3c
    rcx = t45;

    // 0x142a678ac: mov r11, r9
    r11 = v4599;

    // 0x142a678af: shr r11, 0x20
    r11 = t46;

    // 0x142a678b3: shr r11, cl
    r11 = t47;

    // 0x142a678b6: xor rax, rsi
    rax = t48;

    // 0x142a678b9: imul rax, rdx
    rax = t49;

    // 0x142a678bd: xor r11, r9
    r11 = t50;

    // 0x142a678c0: imul r11, r8
    r11 = t51;

    // 0x142a678c4: xor r11, rax
    r11 = t52;

    // 0x142a678d1: add r14, r11
    r14 = t53;

    // 0x142a678de: mov rsi, r13
    rsi = v3786;

    // 0x142a678e1: xor rsi, rdx
    rsi = t54;

    // 0x142a678e4: imul rsi, rdx
    rsi = t55;

    // 0x142a678e8: mov rcx, rsi
    rcx = v4678;

    // 0x142a678eb: shr rcx, 0x3c
    rcx = t56;

    // 0x142a678ef: mov r8, rsi
    r8 = v4678;

    // 0x142a678f2: shr r8, 0x20
    r8 = t57;

    // 0x142a678f6: shr r8, cl
    r8 = t58;

    // 0x142a678f9: xor r8, rsi
    r8 = t59;

    // 0x142a678fc: imul r8, rdx
    r8 = t60;

    // 0x142a67900: xor r8, rax
    r8 = t61;

    // 0x142a6790d: xor rsi, r8
    rsi = t62;

    // 0x142a6791a: mov r8, r13
    r8 = v3786;

    // 0x142a6791d: xor r8, rdx
    r8 = t63;

    // 0x142a67920: imul r8, rdx
    r8 = t64;

    // 0x142a67924: mov rcx, r8
    rcx = v4745;

    // 0x142a67927: shr rcx, 0x3c
    rcx = t65;

    // 0x142a6792b: mov r9, r8
    r9 = v4745;

    // 0x142a6792e: shr r9, 0x20
    r9 = t66;

    // 0x142a67932: shr r9, cl
    r9 = t67;

    // 0x142a67935: xor r9, r8
    r9 = t68;

    // 0x142a67938: imul r9, rdx
    r9 = t69;

    // 0x142a6793c: xor r9, rax
    r9 = t70;

    // 0x142a67949: xor rcx, r9
    rcx = t71;

    // 0x142a6794e: or rcx, rsi
    rcx = t72;

    // 0x142a67951: sete dl
    rdx = t73;

    // 0x142a6795e: mov r8, r13
    r8 = v3786;

    // 0x142a67961: xor r8, rsi
    r8 = t74;

    // 0x142a67964: imul r8, rsi
    r8 = t75;

    // 0x142a67968: mov rcx, r8
    rcx = v4828;

    // 0x142a6796b: shr rcx, 0x3c
    rcx = t76;

    // 0x142a6796f: mov r9, r8
    r9 = v4828;

    // 0x142a67972: shr r9, 0x20
    r9 = t77;

    // 0x142a67976: shr r9, cl
    r9 = t78;

    // 0x142a67979: xor r9, r8
    r9 = t79;

    // 0x142a6797c: imul r9, rsi
    r9 = t80;

    // 0x142a67980: xor r9, rax
    r9 = t81;

    // 0x142a67995: sete al
    rax = t82;

    // 0x142a67998: and eax, edx
    rax = t83;

    // 0x142a6799a: mov rdi, rax
    rdi = v4890;

    // 0x142a679a7: mov rsi, r13
    rsi = v3786;

    // 0x142a679aa: xor rsi, rdx
    rsi = t84;

    // 0x142a679ad: imul rsi, rdx
    rsi = t85;

    // 0x142a679b1: mov rcx, rsi
    rcx = v4910;

    // 0x142a679b4: shr rcx, 0x3c
    rcx = t86;

    // 0x142a679b8: mov rax, rsi
    rax = v4910;

    // 0x142a679bb: shr rax, 0x20
    rax = t87;

    // 0x142a679bf: shr rax, cl
    rax = t88;

    // 0x142a679cc: mov r9, r13
    r9 = v3786;

    // 0x142a679cf: xor r9, r8
    r9 = t89;

    // 0x142a679d2: imul r9, r8
    r9 = t90;

    // 0x142a679d6: mov rcx, r9
    rcx = v4950;

    // 0x142a679d9: shr rcx, 0x3c
    rcx = t91;

    // 0x142a679dd: mov r11, r9
    r11 = v4950;

    // 0x142a679e0: shr r11, 0x20
    r11 = t92;

    // 0x142a679e4: shr r11, cl
    r11 = t93;

    // 0x142a679e7: xor rax, rsi
    rax = t94;

    // 0x142a679ea: imul rax, rdx
    rax = t95;

    // 0x142a679ee: xor r11, r9
    r11 = t96;

    // 0x142a679f1: imul r11, r8
    r11 = t97;

    // 0x142a679f5: xor r11, rax
    r11 = t98;

    // 0x142a67a02: xor rdx, r11
    rdx = t99;

    // 0x142a67a0f: mov r8, r13
    r8 = v3786;

    // 0x142a67a12: xor r8, rsi
    r8 = t100;

    // 0x142a67a15: imul r8, rsi
    r8 = t101;

    // 0x142a67a19: mov rcx, r8
    rcx = v5028;

    // 0x142a67a1c: shr rcx, 0x3c
    rcx = t102;

    // 0x142a67a20: mov r9, r8
    r9 = v5028;

    // 0x142a67a23: shr r9, 0x20
    r9 = t103;

    // 0x142a67a27: shr r9, cl
    r9 = t104;

    // 0x142a67a2a: xor r9, r8
    r9 = t105;

    // 0x142a67a2d: imul r9, rsi
    r9 = t106;

    // 0x142a67a31: xor r9, rax
    r9 = t107;

    // 0x142a67a3e: xor rsi, r9
    rsi = t108;

    // 0x142a67a4b: mov r9, r13
    r9 = v3786;

    // 0x142a67a4e: xor r9, r8
    r9 = t109;

    // 0x142a67a51: imul r9, r8
    r9 = t110;

    // 0x142a67a55: mov rcx, r9
    rcx = v5095;

    // 0x142a67a58: shr rcx, 0x3c
    rcx = t111;

    // 0x142a67a5c: mov r11, r9
    r11 = v5095;

    // 0x142a67a5f: shr r11, 0x20
    r11 = t112;

    // 0x142a67a63: shr r11, cl
    r11 = t113;

    // 0x142a67a66: or rsi, rdx
    rsi = t114;

    // 0x142a67a69: xor r11, r9
    r11 = t115;

    // 0x142a67a6c: imul r11, r8
    r11 = t116;

    // 0x142a67a70: xor r11, rax
    r11 = t117;

    // 0x142a67a7d: xor rcx, r11
    rcx = t118;

    // 0x142a67a80: imul r14, rdi
    r14 = t119;

    // 0x142a67a84: mov r11, rdi
    r11 = v4897;

    // 0x142a67a8e: mov rdi, rbx
    rdi = v4488;

    // 0x142a67a94: mov r8, qword ptr [rbp - 8]
    r8 = v2847;

    // 0x142a67aa5: sub rdx, r14
    rdx = t120;

    // 0x142a67aa8: imul rdx, r9
    rdx = v5190;

    // 0x142a67ab5: or rcx, rsi
    rcx = t121;

    // 0x142a67ab8: sete bl
    rbx = t122;

    // 0x142a67abf: and ebx, r8d
    rbx = t123;

    // 0x142a67ac2: mov sil, byte ptr [rbp - 0x10]
    rsi = t124;

    // 0x142a67ac6: and sil, dil
    rsi = t124;

    // 0x142a67ac9: mov rcx, r11
    rcx = v5162;

    // 0x142a67acc: or rcx, r9
    rcx = t125;

    // 0x142a67ad3: or rcx, r12
    rcx = v5252;

    // 0x142a67ad6: or rcx, qword ptr [rbp - 0x80]
    rcx = v5261;

    // 0x142a67ada: mov rsi, rbx
    rsi = v5234;

    // 0x142a67add: mov r9, qword ptr [rbp - 0x68]
    r9 = v3332;

    // 0x142a67ae1: or rsi, r9
    rsi = v5275;

    // 0x142a67ae4: or rsi, rcx
    rsi = t126;

    // 0x142a67af8: imul rcx, rsi
    rcx = t127;

    // 0x142a67b06: add r15, rcx
    r15 = t128;

    // 0x142a67b09: imul r15, r13
    r15 = t129;

    // 0x142a67b17: xor r13, rsi
    r13 = t130;

    // 0x142a67b1a: imul r13, rsi
    r13 = t131;

    // 0x142a67b1e: mov rcx, r13
    rcx = v5333;

    // 0x142a67b21: shr rcx, 0x3c
    rcx = t132;

    // 0x142a67b25: mov r8, r13
    r8 = v5333;

    // 0x142a67b28: shr r8, 0x20
    r8 = t133;

    // 0x142a67b2c: shr r8, cl
    r8 = t134;

    // 0x142a67b2f: xor r8, r13
    r8 = t135;

    // 0x142a67b32: imul r8, rsi
    r8 = t136;

    // 0x142a67b36: xor r8, rax
    r8 = t137;

    // 0x142a67b39: add rdx, r14
    rdx = t138;

    // 0x142a67b3c: sub r8, rdx
    r8 = t139;

    // 0x142a67b49: add rax, r8
    rax = t140;

    // 0x142a67b4c: imul rax, rbx
    rax = t141;

    // 0x142a67b50: add rax, rdx
    rax = t142;

    // 0x142a67b53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2977;

    // 0x142a67b61: xor rdx, rsi
    rdx = v5420;

    // 0x142a67b68: mov rcx, rdx
    rcx = v5429;

    // 0x142a67b6f: mov rdi, rdx
    rdi = v5429;

    // 0x142a67b92: sub rdx, rax
    rdx = t143;

    // 0x142a67b99: mov rsi, rdi
    rsi = v5469;

    // 0x142a67b9c: sub rsi, rax
    rsi = t144;

    // 0x142a67b9f: sub rsi, rdx
    rsi = v5503;

    // 0x142a67bac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3288;

    // 0x142a67bb0: xor rdi, r8
    rdi = t145;

    // 0x142a67bb3: imul rdi, r8
    rdi = t146;

    // 0x142a67bb7: mov rcx, rdi
    rcx = v5530;

    // 0x142a67bba: shr rcx, 0x3c
    rcx = t147;

    // 0x142a67bbe: mov r11, rdi
    r11 = v5530;

    // 0x142a67bc1: shr r11, 0x20
    r11 = t148;

    // 0x142a67bc5: shr r11, cl
    r11 = t149;

    // 0x142a67bd2: add rcx, rsi
    rcx = t150;

    // 0x142a67bd5: xor r11, rdi
    r11 = t151;

    // 0x142a67bd8: imul r11, r8
    r11 = t152;

    // 0x142a67bdc: xor r11, qword ptr [rbp - 0xb8]
    r11 = t153;

    // 0x142a67beb: add rsi, rax
    rsi = v5410;

    // 0x142a67bee: sub r11, rax
    r11 = t154;

    // 0x142a67bf1: sub r11, rdx
    r11 = v5601;

    // 0x142a67bf4: sub r11, rcx
    r11 = v5609;

    // 0x142a67c01: sub rax, rsi
    rax = t155;

    // 0x142a67c09: sub r11, rax
    r11 = v5617;

    // 0x142a67c16: add rcx, r11
    rcx = t156;

    // 0x142a67c19: add rsi, qword ptr [rbp - 0x50]
    rsi = t157;

    // 0x142a67c1d: add rsi, rax
    rsi = v5657;

    // 0x142a67c2a: add rax, rsi
    rax = t158;

    // 0x142a67c2d: mov r14, qword ptr [rbp - 0x70]
    r14 = v3613;

    // 0x142a67c35: add rax, rcx
    rax = v5675;

    // 0x142a67c46: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4897;

    // 0x142a67c4d: mov r9, rcx
    r9 = v5710;

    // 0x142a67c50: imul r9, rax
    r9 = t159;

    // 0x142a67c5e: imul r13, rcx
    r13 = t160;

    // 0x142a67c62: mov rdi, rcx
    rdi = v5710;

    // 0x142a67c6f: add rsi, r13
    rsi = t161;

    // 0x142a67c72: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5181;

    // 0x142a67c79: imul rsi, rcx
    rsi = v5728;

    // 0x142a67c81: sub r13, rsi
    r13 = t162;

    // 0x142a67c84: add rax, r13
    rax = t163;

    // 0x142a67c87: imul rax, rbx
    rax = t164;

    // 0x142a67c8f: or rbx, rcx
    rbx = t165;

    // 0x142a67c92: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4354;

    // 0x142a67c9d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3773;

    // 0x142a67ca4: sub r10, rsi
    r10 = t166;

    // 0x142a67ca7: add r10, rcx
    r10 = v5802;

    // 0x142a67caa: imul r10, rbx
    r10 = t167;

    // 0x142a67cb8: imul rcx, rsi
    rcx = t168;

    // 0x142a67cbc: sub rcx, r10
    rcx = t169;

    // 0x142a67cc3: add rcx, r10
    rcx = v5818;

    // 0x142a67cc6: lea rdx, [rcx + rsi]
    rdx = t170;

    // 0x142a67cca: neg rcx
    rcx = t171;

    // 0x142a67ccd: mov r8, rcx
    r8 = v5850;

    // 0x142a67cd0: sub r8, rsi
    r8 = t172;

    // 0x142a67cd3: mov r10, rcx
    r10 = v5850;

    // 0x142a67cd6: mov r11, qword ptr [rbp - 0x68]
    r11 = v3332;

    // 0x142a67cde: add rdx, r10
    rdx = v5848;

    // 0x142a67ce1: add r8, qword ptr [rbp - 0x88]
    r8 = t173;

    // 0x142a67ce8: sub r8, r10
    r8 = v5884;

    // 0x142a67ceb: sub rcx, r10
    rcx = v5850;

    // 0x142a67cf3: add rdx, r8
    rdx = v5876;

    // 0x142a67cf6: sub rcx, r8
    rcx = v5900;

    // 0x142a67cfd: add rcx, rdx
    rcx = v5912;

    // 0x142a67d00: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x142a67d04: mov rdx, qword ptr [rbp - 8]
    rdx = v5689;

    // 0x142a67d13: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3745;

    // 0x142a67d21: mov cl, byte ptr [rbp - 0x18]
    rcx = t174;

    // 0x142a67d24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3675;

    // 0x142a67d2d: mov sil, byte ptr [rbp - 0x20]
    rsi = t175;

    // 0x142a67d31: or sil, cl
    rsi = t175;

    // 0x142a67d34: and sil, dl
    rsi = t176;

    // 0x142a67d37: or rbx, rdi
    rbx = t177;

    // 0x142a67d55: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3827;

    // 0x142a67d59: imul rdx, rdi
    rdx = t178;

    // 0x142a67d5d: add rcx, rdx
    rcx = t179;

    // 0x142a67d6a: add r15, rcx
    r15 = t180;

    // 0x142a67d6d: imul rbx, rdi
    rbx = t181;

    // 0x142a67d7b: mov rcx, rbx
    rcx = v6066;

    // 0x142a67d7e: imul rbx, rdi
    rbx = t182;

    // 0x142a67d82: add r15, rbx
    r15 = t183;

    // 0x142a67d9b: sub r13, rax
    r13 = t184;

    // 0x142a67da8: add rax, r13
    rax = t185;

    // 0x142a67db3: or r12, r11
    r12 = v5870;

    // 0x142a67db6: mov r8, r11
    r8 = v5870;

    // 0x142a67db9: or r12, qword ptr [rbp - 0x80]
    r12 = v3657;

    // 0x142a67dbd: movzx r11d, sil
    r11 = t186;

    // 0x142a67dc1: or r12, r11
    r12 = v6155;

    // 0x142a67dc4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2977;

    // 0x142a67dc8: mov r11, rsi
    r11 = v6164;

    // 0x142a67dcb: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4468;

    // 0x142a67dd5: imul r11, r12
    r11 = t187;

    // 0x142a67dd9: add r11, rdi
    r11 = t188;

    // 0x142a67ded: mov rax, qword ptr [rbp - 0xa8]
    rax = v5286;

    // 0x142a67df4: imul r11, rax
    r11 = t189;

    // 0x142a67e02: add r12, r11
    r12 = t190;

    // 0x142a67e05: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3801;

    // 0x142a67e0c: imul r12, rdi
    r12 = t191;

    // 0x142a67e21: imul r11, rax
    r11 = t192;

    // 0x142a67e2f: add r12, r11
    r12 = t193;

    // 0x142a67e32: imul r12, qword ptr [rbp - 0x88]
    r12 = t194;

    // 0x142a67e4f: mov r12, qword ptr [rbp - 0x78]
    r12 = v3827;

    // 0x142a67e53: imul r11, r12
    r11 = t195;

    // 0x142a67e61: imul rcx, rax
    rcx = t196;

    // 0x142a67e65: add rcx, r11
    rcx = t197;

    // 0x142a67e6b: add r11, rdx
    r11 = v6044;

    // 0x142a67e78: imul rdx, r12
    rdx = t198;

    // 0x142a67e7c: imul r12, rax
    r12 = t199;

    // 0x142a67e80: sub rbx, r15
    rbx = v6074;

    // 0x142a67e83: add rdx, rbx
    rdx = t200;

    // 0x142a67e86: add r11, rbx
    r11 = t201;

    // 0x142a67e89: add r12, rbx
    r12 = t202;

    // 0x142a67e8c: add r15, rcx
    r15 = v6283;

    // 0x142a67e93: sub r11, rdx
    r11 = v6327;

    // 0x142a67e96: sub r12, rdx
    r12 = v6335;

    // 0x142a67e99: add r15, rdx
    r15 = v6343;

    // 0x142a67e9c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3642;

    // 0x142a67ea4: sub r12, r11
    r12 = v6363;

    // 0x142a67ea7: add r15, r11
    r15 = v6371;

    // 0x142a67eaa: mov r11, qword ptr [rbp - 0x70]
    r11 = v3613;

    // 0x142a67eb2: add r15, r12
    r15 = v6393;

    // 0x142a67ebc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3999;

    // 0x142a67ec0: or r15, qword ptr [rbp - 0xf0]
    r15 = v6426;

    // 0x142a67ec7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3840;

    // 0x142a67ece: sub rdx, rdi
    rdx = t203;

    // 0x142a67ed1: or r15, r11
    r15 = v6428;

    // 0x142a67ed4: imul r15, rdx
    r15 = v6437;

    // 0x142a67ed8: add r15, rdi
    r15 = t204;

    // 0x142a67ee2: mov r15, qword ptr [rbp - 0x50]
    r15 = v3760;

    // 0x142a67ee6: mov rax, qword ptr [rbp - 0x10]
    rax = v5469;

    // 0x142a67eed: sub rax, r10
    rax = v6479;

    // 0x142a67f07: add rdx, r10
    rdx = v6505;

    // 0x142a67f0e: add rdx, rcx
    rdx = v6507;

    // 0x142a67f2c: mov rax, qword ptr [rbp - 0x18]
    rax = v6122;

    // 0x142a67f30: sub r13, rax
    r13 = v6104;

    // 0x142a67f3d: add rcx, r13
    rcx = t205;

    // 0x142a67f44: sub r13, rcx
    r13 = v6561;

    // 0x142a67f51: add rdx, r13
    rdx = t206;

    // 0x142a67f58: sub r13, rdx
    r13 = v6583;

    // 0x142a67f65: add rdi, r13
    rdi = t207;

    // 0x142a67f6c: add r9, qword ptr [rbp - 0x90]
    r9 = t208;

    // 0x142a67f73: add r9, qword ptr [rbp - 0x30]
    r9 = t209;

    // 0x142a67f77: add r9, qword ptr [rbp - 0x28]
    r9 = t210;

    // 0x142a67f7b: add r9, rax
    r9 = v6643;

    // 0x142a67f7e: add r9, rcx
    r9 = v6651;

    // 0x142a67f81: add r9, rdx
    r9 = v6659;

    // 0x142a67f84: add r9, rdi
    r9 = v6667;

    // 0x142a67f91: add rcx, r9
    rcx = t211;

    // 0x142a67f94: add rcx, qword ptr [rbp - 8]
    rcx = t212;

    // 0x142a67f98: mov r12, r14
    r12 = v5940;

    // 0x142a67fa2: pop rbp
    rbp = v2057;

    // 0x1403b4a0f: mov rsp, r12
    rsp = v6701;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5932;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5320;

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
    r9 = v5977;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6182;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6221;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6252;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6407;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6456;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b4a1f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x14044943a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401329a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401329b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a672ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a672c0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142a672e3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1b75047554421199;

    // 0x142a672f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1b7504755442119a;

    // 0x142a672fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2847;

    // 0x142a67312: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x142a6733c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9750601c4a6f397;

    // 0x142a6734d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9750601c4a6f398;

    // 0x142a67365: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb7586098dc10428c;

    // 0x142a673ca: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x142a6740d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3073;

    // 0x142a67468: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f00a770912c707e;

    // 0x142a674a2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3332;

    // 0x142a674ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v3288;

    // 0x142a6751c: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t304;
    *(uint8_t*)0x7fff001fed7e = t305;
    *(uint8_t*)0x7fff001fed7d = t306;
    *(uint8_t*)0x7fff001fed7c = t307;
    *(uint8_t*)0x7fff001fed7b = t308;
    *(uint8_t*)0x7fff001fed7a = t309;
    *(uint8_t*)0x7fff001fed79 = t310;
    *(uint64_t*)0x7fff001fed78 = v3419;

    // 0x142a67586: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x142a6758a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3613;

    // 0x142a67592: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3642;

    // 0x142a6759c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3657;

    // 0x142a675a3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3675;

    // 0x142a675ad: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3688;

    // 0x142a675ea: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
    *(uint64_t*)0x7fff001fed60 = v3745;

    // 0x142a675f5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x81;
    *(uint8_t*)0x7fff001fede6 = 0xb5;
    *(uint8_t*)0x7fff001fede5 = 0x39;
    *(uint8_t*)0x7fff001fede4 = 0x4f;
    *(uint8_t*)0x7fff001fede3 = 0x2e;
    *(uint8_t*)0x7fff001fede2 = 0x48;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v3760;

    // 0x142a675fe: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v3773;

    // 0x142a67612: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3788;

    // 0x142a67621: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t325;
    *(uint8_t*)0x7fff001fed56 = t326;
    *(uint8_t*)0x7fff001fed55 = t327;
    *(uint8_t*)0x7fff001fed54 = t328;
    *(uint8_t*)0x7fff001fed53 = t329;
    *(uint8_t*)0x7fff001fed52 = t330;
    *(uint8_t*)0x7fff001fed51 = t331;
    *(uint64_t*)0x7fff001fed50 = v3801;

    // 0x142a67630: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t332;
    *(uint8_t*)0x7fff001fedae = t333;
    *(uint8_t*)0x7fff001fedad = t334;
    *(uint8_t*)0x7fff001fedac = t335;
    *(uint8_t*)0x7fff001fedab = t336;
    *(uint8_t*)0x7fff001fedaa = t337;
    *(uint8_t*)0x7fff001feda9 = t338;
    *(uint64_t*)0x7fff001feda8 = v3814;

    // 0x142a6763f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t339;
    *(uint8_t*)0x7fff001fedbe = t340;
    *(uint8_t*)0x7fff001fedbd = t341;
    *(uint8_t*)0x7fff001fedbc = t342;
    *(uint8_t*)0x7fff001fedbb = t343;
    *(uint8_t*)0x7fff001fedba = t344;
    *(uint8_t*)0x7fff001fedb9 = t345;
    *(uint64_t*)0x7fff001fedb8 = v3827;

    // 0x142a6764b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t346;
    *(uint8_t*)0x7fff001fed4e = t347;
    *(uint8_t*)0x7fff001fed4d = t348;
    *(uint8_t*)0x7fff001fed4c = t349;
    *(uint8_t*)0x7fff001fed4b = t350;
    *(uint8_t*)0x7fff001fed4a = t351;
    *(uint8_t*)0x7fff001fed49 = t352;
    *(uint64_t*)0x7fff001fed48 = v3840;

    // 0x142a6766e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x84;
    *(uint8_t*)0x7fff001fedd6 = 0x3e;
    *(uint8_t*)0x7fff001fedd5 = 0xe3;
    *(uint8_t*)0x7fff001fedd4 = 0x4b;
    *(uint8_t*)0x7fff001fedd3 = 0xa8;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142a676d2: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xb7586098dc10428b;

    // 0x142a676d9: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3999;

    // 0x142a67719: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x142a677d0: cmp r14, rbx
    *(bytes<0>*)<sym> = v4141;

    // 0x142a677e1: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x142a677e6: cmp r10, rbx
    *(bytes<0>*)<sym> = v4274;

    // 0x142a677ec: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4354;

    // 0x142a6780d: cmp rsi, r15
    *(bytes<0>*)<sym> = v4292;

    // 0x142a67815: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a67827: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0x4b;
    *(uint8_t*)0x7fff001fed75 = 0x40;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0x2f;
    *(uint8_t*)0x7fff001fed72 = 0x32;
    *(uint8_t*)0x7fff001fed71 = 0x5f;
    *(uint64_t*)0x7fff001fed70 = v4468;

    // 0x142a67868: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4527;

    // 0x142a6798d: cmp r9, rax
    *(bytes<0>*)<sym> = t353;

    // 0x142a67998: and eax, edx
    *(bytes<0>*)<sym> = t354;

    // 0x142a67a87: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t355;
    *(uint8_t*)0x7fff001fed9e = t356;
    *(uint8_t*)0x7fff001fed9d = t357;
    *(uint8_t*)0x7fff001fed9c = t358;
    *(uint8_t*)0x7fff001fed9b = t359;
    *(uint8_t*)0x7fff001fed9a = t360;
    *(uint8_t*)0x7fff001fed99 = t361;
    *(uint64_t*)0x7fff001fed98 = v4897;

    // 0x142a67aac: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5181;

    // 0x142a67abf: and ebx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x142a67ae7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t363;
    *(uint8_t*)0x7fff001fed8e = t364;
    *(uint8_t*)0x7fff001fed8d = t365;
    *(uint8_t*)0x7fff001fed8c = t366;
    *(uint8_t*)0x7fff001fed8b = t367;
    *(uint8_t*)0x7fff001fed8a = t368;
    *(uint8_t*)0x7fff001fed89 = t369;
    *(uint64_t*)0x7fff001fed88 = v5286;

    // 0x142a67b84: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xd2;
    *(uint8_t*)0x7fff001fee26 = 0x2c;
    *(uint8_t*)0x7fff001fee25 = 0xe5;
    *(uint8_t*)0x7fff001fee24 = 0x1e;
    *(uint8_t*)0x7fff001fee23 = 0x42;
    *(uint8_t*)0x7fff001fee22 = 0x4c;
    *(uint8_t*)0x7fff001fee21 = 0xc2;
    *(uint64_t*)0x7fff001fee20 = v5469;

    // 0x142a67c38: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t370;
    *(uint8_t*)0x7fff001fee2e = t371;
    *(uint8_t*)0x7fff001fee2d = t372;
    *(uint8_t*)0x7fff001fee2c = t373;
    *(uint8_t*)0x7fff001fee2b = t374;
    *(uint8_t*)0x7fff001fee2a = t375;
    *(uint8_t*)0x7fff001fee29 = t376;
    *(uint64_t*)0x7fff001fee28 = v5689;

    // 0x142a67c7d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t377;
    *(uint8_t*)0x7fff001fee06 = t378;
    *(uint8_t*)0x7fff001fee05 = t379;
    *(uint8_t*)0x7fff001fee04 = t380;
    *(uint8_t*)0x7fff001fee03 = t381;
    *(uint8_t*)0x7fff001fee02 = t382;
    *(uint8_t*)0x7fff001fee01 = t383;
    *(uint64_t*)0x7fff001fee00 = v5738;

    // 0x142a67c8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v5769;

    // 0x142a67d08: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t391;
    *(uint8_t*)0x7fff001fee46 = t392;
    *(uint8_t*)0x7fff001fee45 = t393;
    *(uint8_t*)0x7fff001fee44 = t394;
    *(uint8_t*)0x7fff001fee43 = t395;
    *(uint8_t*)0x7fff001fee42 = t396;
    *(uint8_t*)0x7fff001fee41 = t397;
    *(uint64_t*)0x7fff001fee40 = v5942;

    // 0x142a67d0b: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v5932;

    // 0x142a67d0f: mov qword ptr [r14 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
    *(uint64_t*)0x7fff001fee90 = v5320;

    // 0x142a67d1a: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v5977;

    // 0x142a67daf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6122;

    // 0x142a67dbd: movzx r11d, sil
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x142a67ddc: mov qword ptr [r14 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v6182;

    // 0x142a67e10: mov qword ptr [r14 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
    *(uint64_t*)0x7fff001fef40 = v6221;

    // 0x142a67e3a: mov qword ptr [r14 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
    *(uint64_t*)0x7fff001fef60 = v6252;

    // 0x142a67eb5: mov qword ptr [r14 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
    *(uint64_t*)0x7fff001fef98 = v6407;

    // 0x142a67edb: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v6456;

    // 0x142a67f11: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd4;
    *(uint8_t*)0x7fff001fefde = 0x40;
    *(uint8_t*)0x7fff001fefdd = 0x9;
    *(uint8_t*)0x7fff001fefdc = 0x74;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v6519;

    // 0x142a67f25: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0x6e;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0xea;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v6540;

    // 0x1403b4a12: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4a17;

    // 0x1403b4a1f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4a23;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t456;
    *(uint8_t*)0xeb4b40642f325fd7 = t456;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t457;
    *(uint8_t*)0xeb4b40642f325fd7 = t457;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t458;
    *(uint8_t*)0xeb4b40642f325fd7 = t458;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t459;
    *(uint8_t*)0xeb4b40642f325fd7 = t459;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t460;
    *(uint8_t*)0xeb4b40642f325fd7 = t460;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t461;
    *(uint8_t*)0xeb4b40642f325fd7 = t461;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t462;
    *(uint8_t*)0xeb4b40642f325fd7 = t462;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t463;
    *(uint8_t*)0xeb4b40642f325fd7 = t463;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t464;
    *(uint8_t*)0xeb4b40642f325fd7 = t464;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t465;
    *(uint8_t*)0xeb4b40642f325fd7 = t465;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t466;
    *(uint8_t*)0xeb4b40642f325fd7 = t466;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t467;
    *(uint8_t*)0xeb4b40642f325fd7 = t467;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t468;
    *(uint8_t*)0xeb4b40642f325fd7 = t468;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t469;
    *(uint8_t*)0xeb4b40642f325fd7 = t469;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t470;
    *(uint8_t*)0xeb4b40642f325fd7 = t470;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t471;
    *(uint8_t*)0xeb4b40642f325fd7 = t471;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t472;
    *(uint8_t*)0xeb4b40642f325fd7 = t472;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t473;
    *(uint8_t*)0xeb4b40642f325fd7 = t473;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t474;
    *(uint8_t*)0xeb4b40642f325fd7 = t474;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t475;
    *(uint8_t*)0xeb4b40642f325fd7 = t475;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t476;
    *(uint8_t*)0xeb4b40642f325fd7 = t476;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t477;
    *(uint8_t*)0xeb4b40642f325fd7 = t477;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t478;
    *(uint8_t*)0xeb4b40642f325fd7 = t478;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t479;
    *(uint8_t*)0xeb4b40642f325fd7 = t479;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t480;
    *(uint8_t*)0xeb4b40642f325fd7 = t480;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t481;
    *(uint8_t*)0xeb4b40642f325fd7 = t481;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t482;
    *(uint8_t*)0xeb4b40642f325fd7 = t482;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t483;
    *(uint8_t*)0xeb4b40642f325fd7 = t483;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t484;
    *(uint8_t*)0xeb4b40642f325fd7 = t484;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t485;
    *(uint8_t*)0xeb4b40642f325fd7 = t485;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t486;
    *(uint8_t*)0xeb4b40642f325fd7 = t486;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t487;
    *(uint8_t*)0xeb4b40642f325fd7 = t487;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t488;
    *(uint8_t*)0xeb4b40642f325fd7 = t488;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t489;
    *(uint8_t*)0xeb4b40642f325fd7 = t489;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t490;
    *(uint8_t*)0xeb4b40642f325fd7 = t490;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t491;
    *(uint8_t*)0xeb4b40642f325fd7 = t491;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t492;
    *(uint8_t*)0xeb4b40642f325fd7 = t492;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t493;
    *(uint8_t*)0xeb4b40642f325fd7 = t493;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t494;
    *(uint8_t*)0xeb4b40642f325fd7 = t494;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t495;
    *(uint8_t*)0xeb4b40642f325fd7 = t495;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t496;
    *(uint8_t*)0xeb4b40642f325fd7 = t496;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t497;
    *(uint8_t*)0xeb4b40642f325fd7 = t497;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t498;
    *(uint8_t*)0xeb4b40642f325fd7 = t498;
```
