# Devirtualized pseudocode — chain driver_140499e88

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140499e88` |
| seed | `0x4a63d5a6d4c743fb` |
| insns_emulated | `3792` |
| expected_insns | `950` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 6819 |
| stmts after lifting | 2230 |
| constant-only writes before fold | 1099 |
| constant-only writes after fold  | 1099 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15ba
```

## CSE common sub-expressions

```
    t1 = -(v3537)
    t2 = (v3614 + v3595)
    t3 = (v3639 * v3637)
    t4 = (v3652 + v2729)
    t5 = (v3732 - v3635)
    t6 = (v3747 + v3739)
    t7 = (v4185 + v3635)
    t8 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t9 = (v4552 - v4539)
   t10 = (v4575 + v4539)
   t11 = (v4653 ^ v4651)
   t12 = (v4655 * v4651)
   t13 = (v4666 >> 0x3c)
   t14 = (v4675 >> 0x20)
   t15 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t16 = (v4684 ^ v4662)
   t17 = (v4711 * v4651)
   t18 = (v4724 ^ v4722)
   t19 = (v4726 * v4722)
   t20 = (v4737 >> 0x3c)
   t21 = (v4746 >> 0x20)
   t22 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t23 = (v4755 ^ v4733)
   t24 = (v4762 * v4722)
   t25 = (v4769 ^ v4718)
   t26 = (v4780 ^ v4773)
   t27 = (v4804 ^ v4802)
   t28 = (v4806 * v4802)
   t29 = (v4817 >> 0x3c)
   t30 = (v4826 >> 0x20)
   t31 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t32 = (v4835 ^ v4813)
   t33 = (v4842 * v4802)
   t34 = (v4849 ^ v4718)
   t35 = (v4860 ^ v4853)
   t36 = (v4934 | v4869)
   t37 = concat(0x0, ((v4941 == 1) ? 0x1 : 0x0))
   t38 = (v4947 ^ v4945)
   t39 = (v4949 * v4945)
   t40 = (v4960 >> 0x3c)
   t41 = (v4969 >> 0x20)
   t42 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t43 = (v4978 ^ v4956)
   t44 = (v4985 * v4945)
   t45 = concat(0x0, (0x1 & ((v4941 == 1) ? 0x1 : 0x0)))
   t46 = (v4992 ^ v4718)
   t47 = (v5012 ^ v5005)
   t48 = concat(0x0, ((v5026 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5044)
   t50 = (v4387 ^ v5047)
   t51 = (v5049 * v5047)
   t52 = (v5060 >> 0x3c)
   t53 = (v5069 >> 0x20)
   t54 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t55 = zext<?>(v5085)
   t56 = (v5078 ^ v5056)
   t57 = (v5093 * v5047)
   t58 = (v5100 ^ v4718)
   t59 = (v5130 - v5122)
   t60 = (v5140 + v5132)
   t61 = (v5142 * v5086)
   t62 = (v5150 + v5122)
   t63 = (v5164 ^ v5162)
   t64 = (v5166 * v5162)
   t65 = (v5177 >> 0x3c)
   t66 = (v5186 >> 0x20)
   t67 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t68 = (v5195 ^ v5173)
   t69 = (v5211 ^ v5209)
   t70 = (v5213 * v5209)
   t71 = (v5224 >> 0x3c)
   t72 = (v5233 >> 0x20)
   t73 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t74 = (v5202 * v5162)
   t75 = (v5242 ^ v5220)
   t76 = (v5253 * v5209)
   t77 = (v5260 ^ v5249)
   t78 = (v5273 ^ v5271)
   t79 = (v5275 * v5271)
   t80 = (v5286 >> 0x3c)
   t81 = (v5295 >> 0x20)
   t82 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t83 = (v5311 ^ v5264)
   t84 = (v5304 ^ v5282)
   t85 = (v5320 * v5271)
   t86 = (v5327 ^ v5249)
   t87 = (v5338 ^ v5331)
   t88 = (v5360 - v5154)
   t89 = (v5340 | v5313)
   t90 = concat(0x1284e5, ((v5392 == 1) ? 0x1 : 0x0))
   t91 = concat(0x1284e5, (((v5392 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v5405 ^ v5403)
   t93 = (v5407 * v5403)
   t94 = (v5418 >> 0x3c)
   t95 = (v5427 >> 0x20)
   t96 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
   t97 = (v5436 ^ v5414)
   t98 = (v5443 * v5403)
   t99 = (v5450 ^ v5249)
  t100 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5476)
  t102 = zext<?>(v5479)
  t103 = (v4550 ^ v5489)
  t104 = (v5491 * v5489)
  t105 = (v5502 >> 0x3c)
  t106 = (v5511 >> 0x20)
  t107 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t108 = (v5520 ^ v5498)
  t109 = (v5527 * v5489)
  t110 = (v5534 ^ v5249)
  t111 = (v5538 - v5154)
  t112 = (v5545 - v5383)
  t113 = (v5561 + v5553)
  t114 = (v5575 ^ v5571)
  t115 = (v5577 * v5571)
  t116 = (v5588 >> 0x3c)
  t117 = (v5597 >> 0x20)
  t118 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
  t119 = (v5606 ^ v5584)
  t120 = (v5622 ^ v5620)
  t121 = (v5624 * v5620)
  t122 = (v5635 >> 0x3c)
  t123 = (v5644 >> 0x20)
  t124 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t125 = (v5613 * v5571)
  t126 = (v5653 ^ v5631)
  t127 = (v5664 * v5620)
  t128 = (v5671 ^ v5660)
  t129 = (v5684 ^ v5682)
  t130 = (v5688 * v5682)
  t131 = (v5699 >> 0x3c)
  t132 = (v5708 >> 0x20)
  t133 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t134 = (v5724 ^ v5675)
  t135 = (v5717 ^ v5695)
  t136 = (v5733 * v5682)
  t137 = (v5740 ^ v5660)
  t138 = (v5751 ^ v5744)
  t139 = (v5563 * v5487)
  t140 = (v5383 + v5760)
  t141 = (v5788 + v5154)
  t142 = (v5798 - v5790)
  t143 = (v5753 | v5726)
  t144 = concat(0x1284e5, ((v5830 == 1) ? 0x1 : 0x0))
  t145 = (v5843 ^ v5841)
  t146 = (v5845 * v5841)
  t147 = (v5856 >> 0x3c)
  t148 = (v5865 >> 0x20)
  t149 = (v5867 >> (zext<64>(extract<7:0>(v5858)) & 0x3f))
  t150 = (v5874 ^ v5852)
  t151 = (v5881 * v5841)
  t152 = (v5888 ^ v5660)
  t153 = concat(0x0, ((v5907 == 1) ? 0x1 : 0x0))
  t154 = (v5926 ^ v5924)
  t155 = (v5928 * v5924)
  t156 = (v5939 >> 0x3c)
  t157 = (v5948 >> 0x20)
  t158 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t159 = (v5957 ^ v5935)
  t160 = (v5964 * v5924)
  t161 = (v5971 ^ v5660)
  t162 = (v5975 - v5154)
  t163 = (v5982 - v5383)
  t164 = (v5990 - v5760)
  t165 = (v6014 + v6006)
  t166 = (v5790 + v4322)
  t167 = (v6040 + v6032)
  t168 = (v6098 + v4348)
  t169 = -(v6110)
  t170 = (v6124 - v6110)
  t171 = (v6090 + v6110)
  t172 = (v6153 * v6116)
  t173 = (v6126 - v6155)
  t174 = (v6116 - v6155)
  t175 = (v6134 + v6155)
  t176 = (v6167 - v6183)
  t177 = (v6175 + v6183)
  t178 = (v6187 * v6221)
  t179 = (v6195 + v6228)
  t180 = (v6263 - v6265)
  t181 = (v6275 | v6108)
  t182 = (v6267 * v6277)
  t183 = (v6330 - v6265)
  t184 = (v6332 - v6295)
  t185 = (v6350 + v6295)
  t186 = (v6265 + v6354)
  t187 = -(v6354)
  t188 = (v6370 * v6232)
  t189 = (v6378 + v6362)
  t190 = (v6423 | v4862)
  t191 = (v6382 | v6348)
  t192 = (v6425 | v4782)
  t193 = concat(extract<63:8>(v6474), ((v6479 == 0) ? 0x1 : 0x0))
  t194 = concat(0x0, ((v6479 == 0) ? 0x1 : 0x0))
  t195 = zext<?>(v6530)
  t196 = (v6544 * v6415)
  t197 = (v6551 + v6255)
  t198 = (v6574 - v6312)
  t199 = (v6576 - v6301)
  t200 = (v6594 + v6592)
  t201 = (v6620 * v6596)
  t202 = (v6627 + v6322)
  t203 = (v6654 - v6661)
  t204 = (v6671 + v6663)
  t205 = (v6673 * v6277)
  t206 = (v6687 - v6661)
  t207 = (v6694 - v6681)
  t208 = (v6710 + v6702)
  t209 = (v6729 - v6722)
  t210 = (v6752 + v6731)
  t211 = (v6775 * v6754)
  t212 = (v6797 - v6782)
  t213 = (v6813 + v6805)
  t214 = (v6878 * v6773)
  t215 = (v6868 - v6886)
  t216 = (v6898 + v6890)
  t217 = (v6919 | v6773)
  t218 = (v6932 | v6923)
  t219 = (v6939 | v6946)
  t220 = (v6955 | v6912)
  t221 = (v6987 | v6773)
  t222 = (v6994 | v6203)
  t223 = (v7008 * v7001)
  t224 = (v7014 + v7010)
  t225 = (v7016 * v3086)
  t226 = (v6825 + v6681)
  t227 = (v6661 + v7041)
  t228 = -(v7041)
  t229 = (v7057 * v6232)
  t230 = (v7065 + v7049)
  t231 = (v7159 * v6277)
  t232 = -(v7167)
  t233 = (v7191 * v6436)
  t234 = (v7199 + v7183)
  t235 = (v7108 | v7222)
  t236 = (v7224 | v6203)
  t237 = (v7238 * v7231)
  t238 = (v7244 + v7240)
  t239 = (v7246 * v4374)
  t240 = (v7271 * v7273)
  t241 = (v7279 | v7281)
  t242 = (v7283 * v7273)
  t243 = (v7296 * v7290)
  t244 = (v7303 + v7275)
  t245 = (v7290 * v7269)
  t246 = (v7324 + v3656)
  t247 = (v6754 - v7359)
  t248 = (v7361 - v7369)
  t249 = (v7371 * v6232)
  t250 = (v7359 + v6722)
  t251 = (v7383 + v7369)
  t252 = (v7401 + v7399)
  t253 = (v7403 + v7379)
  t254 = (v7440 + v7432)
  t255 = (v7442 * v7222)
  t256 = (v7464 + v7450)
  t257 = (v6890 - v6908)
  t258 = (v7499 + v7491)
  t259 = (v7501 * v7281)
  t260 = (v7491 - v7509)
  t261 = (v7521 + v7513)
  t262 = (v7535 + v6886)
  t263 = (v7543 + v6908)
  t264 = (v7551 + v7509)
  t265 = (v7575 + v7567)
  t266 = (v7577 + v6065)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v3537)
  t352 = extract<55:48>(v3537)
  t353 = extract<47:40>(v3537)
  t354 = extract<39:32>(v3537)
  t355 = extract<31:24>(v3537)
  t356 = extract<23:16>(v3537)
  t357 = extract<15:8>(v3537)
  t358 = extract<63:56>(v3595)
  t359 = extract<55:48>(v3595)
  t360 = extract<47:40>(v3595)
  t361 = extract<39:32>(v3595)
  t362 = extract<31:24>(v3595)
  t363 = extract<23:16>(v3595)
  t364 = extract<15:8>(v3595)
  t365 = extract<63:56>(v3616)
  t366 = extract<55:48>(v3616)
  t367 = extract<47:40>(v3616)
  t368 = extract<39:32>(v3616)
  t369 = extract<31:24>(v3616)
  t370 = extract<23:16>(v3616)
  t371 = extract<15:8>(v3616)
  t372 = extract<63:56>(v3635)
  t373 = extract<55:48>(v3635)
  t374 = extract<47:40>(v3635)
  t375 = extract<39:32>(v3635)
  t376 = extract<31:24>(v3635)
  t377 = extract<23:16>(v3635)
  t378 = extract<15:8>(v3635)
  t379 = extract<63:56>(v3656)
  t380 = extract<55:48>(v3656)
  t381 = extract<47:40>(v3656)
  t382 = extract<39:32>(v3656)
  t383 = extract<31:24>(v3656)
  t384 = extract<23:16>(v3656)
  t385 = extract<15:8>(v3656)
  t386 = extract<63:56>(v4189)
  t387 = extract<55:48>(v4189)
  t388 = extract<47:40>(v4189)
  t389 = extract<39:32>(v4189)
  t390 = extract<31:24>(v4189)
  t391 = extract<23:16>(v4189)
  t392 = extract<15:8>(v4189)
  t393 = extract<63:56>(v4335)
  t394 = extract<55:48>(v4335)
  t395 = extract<47:40>(v4335)
  t396 = extract<39:32>(v4335)
  t397 = extract<31:24>(v4335)
  t398 = extract<23:16>(v4335)
  t399 = extract<15:8>(v4335)
  t400 = extract<63:56>(v4348)
  t401 = extract<55:48>(v4348)
  t402 = extract<47:40>(v4348)
  t403 = extract<39:32>(v4348)
  t404 = extract<31:24>(v4348)
  t405 = extract<23:16>(v4348)
  t406 = extract<15:8>(v4348)
  t407 = extract<63:56>(v4361)
  t408 = extract<55:48>(v4361)
  t409 = extract<47:40>(v4361)
  t410 = extract<39:32>(v4361)
  t411 = extract<31:24>(v4361)
  t412 = extract<23:16>(v4361)
  t413 = extract<15:8>(v4361)
  t414 = extract<63:56>(v4374)
  t415 = extract<55:48>(v4374)
  t416 = extract<47:40>(v4374)
  t417 = extract<39:32>(v4374)
  t418 = extract<31:24>(v4374)
  t419 = extract<23:16>(v4374)
  t420 = extract<15:8>(v4374)
  t421 = extract<63:56>(v4389)
  t422 = extract<55:48>(v4389)
  t423 = extract<47:40>(v4389)
  t424 = extract<39:32>(v4389)
  t425 = extract<31:24>(v4389)
  t426 = extract<23:16>(v4389)
  t427 = extract<15:8>(v4389)
  t428 = extract<63:56>(v4437)
  t429 = extract<55:48>(v4437)
  t430 = extract<47:40>(v4437)
  t431 = extract<39:32>(v4437)
  t432 = extract<31:24>(v4437)
  t433 = extract<23:16>(v4437)
  t434 = extract<15:8>(v4437)
  t435 = extract<63:56>(v4619)
  t436 = extract<55:48>(v4619)
  t437 = extract<47:40>(v4619)
  t438 = extract<39:32>(v4619)
  t439 = extract<31:24>(v4619)
  t440 = extract<23:16>(v4619)
  t441 = extract<15:8>(v4619)
  t442 = extract<63:56>(v4782)
  t443 = extract<55:48>(v4782)
  t444 = extract<47:40>(v4782)
  t445 = extract<39:32>(v4782)
  t446 = extract<31:24>(v4782)
  t447 = extract<23:16>(v4782)
  t448 = extract<15:8>(v4782)
  t449 = extract<63:56>(v4862)
  t450 = extract<55:48>(v4862)
  t451 = extract<47:40>(v4862)
  t452 = extract<39:32>(v4862)
  t453 = extract<31:24>(v4862)
  t454 = extract<23:16>(v4862)
  t455 = extract<15:8>(v4862)
  t456 = extract<63:56>(v5021)
  t457 = extract<55:48>(v5021)
  t458 = extract<47:40>(v5021)
  t459 = extract<39:32>(v5021)
  t460 = extract<31:24>(v5021)
  t461 = extract<23:16>(v5021)
  t462 = extract<15:8>(v5021)
  t463 = (0x1 & ((v4941 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v5043)
  t465 = (extract<31:0>(v5041) & v5044)
  t466 = extract<63:56>(v5104)
  t467 = extract<55:48>(v5104)
  t468 = extract<47:40>(v5104)
  t469 = extract<39:32>(v5104)
  t470 = extract<31:24>(v5104)
  t471 = extract<23:16>(v5104)
  t472 = extract<15:8>(v5104)
  t473 = (v5454 - v5461)
  t474 = (((v5392 == 1) ? 0x1 : 0x0) & 0x1)
  t475 = zext<?>(v5475)
  t476 = (extract<31:0>(v5473) & v5476)
  t477 = extract<63:56>(v5487)
  t478 = extract<55:48>(v5487)
  t479 = extract<47:40>(v5487)
  t480 = extract<39:32>(v5487)
  t481 = extract<31:24>(v5479)
  t482 = extract<23:16>(v5479)
  t483 = extract<15:8>(v5479)
  t484 = (v5892 - v5899)
  t485 = extract<63:56>(v6065)
  t486 = extract<55:48>(v6065)
  t487 = extract<47:40>(v6065)
  t488 = extract<39:32>(v6065)
  t489 = extract<31:24>(v6065)
  t490 = extract<23:16>(v6065)
  t491 = extract<15:8>(v6065)
  t492 = extract<63:56>(v5086)
  t493 = extract<55:48>(v5086)
  t494 = extract<47:40>(v5086)
  t495 = extract<39:32>(v5086)
  t496 = extract<31:24>(v5085)
  t497 = extract<23:16>(v5085)
  t498 = extract<15:8>(v5085)
  t499 = extract<63:56>(v6203)
  t500 = extract<55:48>(v6203)
  t501 = extract<47:40>(v6203)
  t502 = extract<39:32>(v6203)
  t503 = extract<63:56>(v6277)
  t504 = extract<55:48>(v6277)
  t505 = extract<47:40>(v6277)
  t506 = extract<39:32>(v6277)
  t507 = extract<31:24>(v6277)
  t508 = extract<23:16>(v6277)
  t509 = extract<15:8>(v6277)
  t510 = extract<63:56>(v6232)
  t511 = extract<55:48>(v6232)
  t512 = extract<47:40>(v6232)
  t513 = extract<39:32>(v6232)
  t514 = extract<63:56>(v6436)
  t515 = extract<55:48>(v6436)
  t516 = extract<47:40>(v6436)
  t517 = extract<39:32>(v6436)
  t518 = extract<31:24>(v6436)
  t519 = extract<23:16>(v6436)
  t520 = extract<15:8>(v6436)
  t521 = extract<63:56>(v6483)
  t522 = extract<55:48>(v6483)
  t523 = extract<47:40>(v6483)
  t524 = extract<39:32>(v6483)
  t525 = extract<31:24>(v6483)
  t526 = extract<23:16>(v6483)
  t527 = extract<15:8>(v6483)
  t528 = extract<63:56>(v6234)
  t529 = extract<55:48>(v6234)
  t530 = extract<47:40>(v6234)
  t531 = extract<39:32>(v6234)
  t532 = extract<31:24>(v6234)
  t533 = extract<23:16>(v6234)
  t534 = extract<15:8>(v6234)
  t535 = extract<63:56>(v6395)
  t536 = extract<55:48>(v6395)
  t537 = extract<47:40>(v6395)
  t538 = extract<39:32>(v6395)
  t539 = extract<31:24>(v6395)
  t540 = extract<23:16>(v6395)
  t541 = extract<15:8>(v6395)
  t542 = ((v6479 == 0) ? 0x1 : 0x0)
  t543 = zext<?>(v6529)
  t544 = extract<63:56>(v6555)
  t545 = extract<55:48>(v6555)
  t546 = extract<47:40>(v6555)
  t547 = extract<39:32>(v6555)
  t548 = extract<31:24>(v6555)
  t549 = extract<23:16>(v6555)
  t550 = extract<15:8>(v6555)
  t551 = extract<63:56>(v6631)
  t552 = extract<55:48>(v6631)
  t553 = extract<47:40>(v6631)
  t554 = extract<39:32>(v6631)
  t555 = extract<31:24>(v6631)
  t556 = extract<23:16>(v6631)
  t557 = extract<15:8>(v6631)
  t558 = extract<63:56>(v6782)
  t559 = extract<55:48>(v6782)
  t560 = extract<47:40>(v6782)
  t561 = extract<39:32>(v6782)
  t562 = extract<31:24>(v6782)
  t563 = extract<23:16>(v6782)
  t564 = extract<15:8>(v6782)
  t565 = extract<63:56>(v6829)
  t566 = extract<55:48>(v6829)
  t567 = extract<47:40>(v6829)
  t568 = extract<39:32>(v6829)
  t569 = extract<31:24>(v6829)
  t570 = extract<23:16>(v6829)
  t571 = extract<15:8>(v6829)
  t572 = extract<63:56>(v6962)
  t573 = extract<55:48>(v6962)
  t574 = extract<47:40>(v6962)
  t575 = extract<39:32>(v6962)
  t576 = extract<31:24>(v6962)
  t577 = extract<23:16>(v6962)
  t578 = extract<15:8>(v6962)
  t579 = extract<63:56>(v7024)
  t580 = extract<55:48>(v7024)
  t581 = extract<47:40>(v7024)
  t582 = extract<39:32>(v7024)
  t583 = extract<31:24>(v7024)
  t584 = extract<23:16>(v7024)
  t585 = extract<15:8>(v7024)
  t586 = extract<63:56>(v7069)
  t587 = extract<55:48>(v7069)
  t588 = extract<47:40>(v7069)
  t589 = extract<39:32>(v7069)
  t590 = extract<31:24>(v7069)
  t591 = extract<23:16>(v7069)
  t592 = extract<15:8>(v7069)
  t593 = extract<63:56>(v7203)
  t594 = extract<55:48>(v7203)
  t595 = extract<47:40>(v7203)
  t596 = extract<39:32>(v7203)
  t597 = extract<31:24>(v7203)
  t598 = extract<23:16>(v7203)
  t599 = extract<15:8>(v7203)
  t600 = extract<63:56>(v7254)
  t601 = extract<55:48>(v7254)
  t602 = extract<47:40>(v7254)
  t603 = extract<39:32>(v7254)
  t604 = extract<31:24>(v7254)
  t605 = extract<23:16>(v7254)
  t606 = extract<15:8>(v7254)
  t607 = extract<63:56>(v7340)
  t608 = extract<55:48>(v7340)
  t609 = extract<47:40>(v7340)
  t610 = extract<39:32>(v7340)
  t611 = extract<31:24>(v7340)
  t612 = extract<23:16>(v7340)
  t613 = extract<15:8>(v7340)
  t614 = extract<63:56>(v7411)
  t615 = extract<55:48>(v7411)
  t616 = extract<47:40>(v7411)
  t617 = extract<39:32>(v7411)
  t618 = extract<31:24>(v7411)
  t619 = extract<23:16>(v7411)
  t620 = extract<15:8>(v7411)
  t621 = extract<63:56>(v7472)
  t622 = extract<55:48>(v7472)
  t623 = extract<47:40>(v7472)
  t624 = extract<39:32>(v7472)
  t625 = extract<31:24>(v7472)
  t626 = extract<23:16>(v7472)
  t627 = extract<15:8>(v7472)
  t628 = extract<7:0>(v7653)
  t629 = (0x2 * extract<7:0>(v7653))
  t630 = (0x3 * extract<7:0>(v7653))
  t631 = (0x4 * extract<7:0>(v7653))
  t632 = (0x5 * extract<7:0>(v7653))
  t633 = (0x6 * extract<7:0>(v7653))
  t634 = (0x7 * extract<7:0>(v7653))
  t635 = (0x8 * extract<7:0>(v7653))
  t636 = (0x9 * extract<7:0>(v7653))
  t637 = (0xa * extract<7:0>(v7653))
  t638 = (0xb * extract<7:0>(v7653))
  t639 = (0xc * extract<7:0>(v7653))
  t640 = (0xd * extract<7:0>(v7653))
  t641 = (0xe * extract<7:0>(v7653))
  t642 = (0xf * extract<7:0>(v7653))
  t643 = (0x10 * extract<7:0>(v7653))
  t644 = (0x11 * extract<7:0>(v7653))
  t645 = (0x12 * extract<7:0>(v7653))
  t646 = (0x13 * extract<7:0>(v7653))
  t647 = (0x14 * extract<7:0>(v7653))
  t648 = (0x15 * extract<7:0>(v7653))
  t649 = (0x16 * extract<7:0>(v7653))
  t650 = (0x17 * extract<7:0>(v7653))
  t651 = (0x18 * extract<7:0>(v7653))
  t652 = (0x19 * extract<7:0>(v7653))
  t653 = (0x1a * extract<7:0>(v7653))
  t654 = (0x1b * extract<7:0>(v7653))
  t655 = (0x1c * extract<7:0>(v7653))
  t656 = (0x1d * extract<7:0>(v7653))
  t657 = (0x1e * extract<7:0>(v7653))
  t658 = (0x1f * extract<7:0>(v7653))
  t659 = (0x20 * extract<7:0>(v7653))
  t660 = (0x21 * extract<7:0>(v7653))
  t661 = (0x22 * extract<7:0>(v7653))
  t662 = (0x23 * extract<7:0>(v7653))
  t663 = (0x24 * extract<7:0>(v7653))
  t664 = (0x25 * extract<7:0>(v7653))
  t665 = (0x26 * extract<7:0>(v7653))
  t666 = (0x27 * extract<7:0>(v7653))
  t667 = (0x28 * extract<7:0>(v7653))
  t668 = (0x29 * extract<7:0>(v7653))
  t669 = (0x2a * extract<7:0>(v7653))
  t670 = (0x2b * extract<7:0>(v7653))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427ce45c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcd614: mov rbp, rsp
    rbp = v2783;

    // 0x140fcd61e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140fcd626: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140fcd665: mov rdi, rsi
    rdi = v2865;

    // 0x140fcd683: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fcd69e: mov r14, rsi
    r14 = v2929;

    // 0x140fcd6af: mov r15, r11
    r15 = v2944;

    // 0x140fcd6b5: mov rax, r15
    rax = v2948;

    // 0x140fcd6c8: or r14, rdi
    r14 = v2867;

    // 0x140fcd6cf: imul rcx, r14
    rcx = v2968;

    // 0x140fcd6d6: mov rdi, rdx
    rdi = v2805;

    // 0x140fcd6f7: mov rsi, r13
    rsi = v2910;

    // 0x140fcd6fa: xor rsi, rdx
    rsi = v3036;

    // 0x140fcd701: mov rcx, rsi
    rcx = v3047;

    // 0x140fcd708: mov r14, rsi
    r14 = v3047;

    // 0x140fcd71f: mov rbx, rdi
    rbx = v3006;

    // 0x140fcd73a: mov rdi, r13
    rdi = v2910;

    // 0x140fcd73d: xor rdi, rsi
    rdi = v3118;

    // 0x140fcd744: mov rcx, rdi
    rcx = v3129;

    // 0x140fcd74b: mov rax, rdi
    rax = v3129;

    // 0x140fcd75f: mov r9, r13
    r9 = v2910;

    // 0x140fcd769: xor r9, r8
    r9 = v3158;

    // 0x140fcd770: mov rcx, r9
    rcx = v3180;

    // 0x140fcd777: mov rdx, r9
    rdx = v3180;

    // 0x140fcd799: mov rdi, r13
    rdi = v2910;

    // 0x140fcd79c: xor rdi, rsi
    rdi = v3231;

    // 0x140fcd7a3: mov rcx, rdi
    rcx = v3242;

    // 0x140fcd7aa: mov r8, rdi
    r8 = v3242;

    // 0x140fcd826: mov rdi, rbx
    rdi = v3086;

    // 0x140fcd850: mov r8, qword ptr [rbp - 8]
    r8 = v2897;

    // 0x140fcd854: imul rcx, r8
    rcx = v3474;

    // 0x140fcd878: mov r9, qword ptr [rbp - 0x28]
    r9 = v2865;

    // 0x140fcd87c: imul r14, r9
    r14 = v3515;

    // 0x140fcd883: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fcd896: mov rdx, rsi
    rdx = v3427;

    // 0x140fcd8b6: sub rcx, rax
    rcx = t1;

    // 0x140fcd8c0: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fcd8c8: add rax, rcx
    rax = t2;

    // 0x140fcd8cf: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fcd8e1: mov rax, rcx
    rax = v3635;

    // 0x140fcd8eb: imul rax, rdx
    rax = t3;

    // 0x140fcd8ef: add rax, qword ptr [r12 + 0x198]
    rax = t4;

    // 0x140fcd90c: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140fcd93e: sub rax, rcx
    rax = t5;

    // 0x140fcd94b: add r13, rax
    r13 = t6;

    // 0x140fcd976: imul rax, qword ptr [rbp - 0x10]
    rax = v3798;

    // 0x140fcd994: mov rax, qword ptr [rbp - 0x68]
    rax = v2835;

    // 0x140fcd998: or rax, rdx
    rax = v3717;

    // 0x140fcd9d3: imul rcx, r8
    rcx = v3901;

    // 0x140fcd9e7: imul r15, r9
    r15 = v3940;

    // 0x140fcd9eb: mov r12, r9
    r12 = v3523;

    // 0x140fcd9f6: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2910;

    // 0x140fcd9fd: mov rax, r11
    rax = v3964;

    // 0x140fcda03: mov rcx, r11
    rcx = v3964;

    // 0x140fcda14: mov rsi, rdx
    rsi = v3991;

    // 0x140fcda26: add rsi, rdi
    rsi = v4004;

    // 0x140fcda30: mov rdi, r10
    rdi = v4027;

    // 0x140fcda37: add rdi, rsi
    rdi = v4019;

    // 0x140fcda42: add rbx, rbx
    rbx = v4050;

    // 0x140fcda4f: lea r9, [rdi + r8]
    r9 = v4065;

    // 0x140fcda53: mov r8, r9
    r8 = v4067;

    // 0x140fcda56: sub r9, rbx
    r9 = v4067;

    // 0x140fcda91: mov rax, qword ptr [rbp - 0x18]
    rax = v3717;

    // 0x140fcda99: imul r13, r12
    r13 = v3749;

    // 0x140fcda9d: add r13, qword ptr [rbp - 0xd0]
    r13 = t7;

    // 0x140fcdaa8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fcdaec: mov r8, rbx
    r8 = v4267;

    // 0x140fcdafc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fcdb03: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x140fcdb0a: mov r11, qword ptr [rdx + 0x30]
    r11 = v2050;

    // 0x140fcdb15: mov r11, qword ptr [rdx + 0x50]
    r11 = v2054;

    // 0x140fcdb1d: mov r11, qword ptr [rdx + 0xe8]
    r11 = v2051;

    // 0x140fcdb2b: mov r11, qword ptr [rdx + 0xf8]
    r11 = v2053;

    // 0x140fcdb39: mov r11, qword ptr [rdx + 0x158]
    r11 = v2059;

    // 0x140fcdb40: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x140fcdb58: mov r13, qword ptr [rbp - 0x30]
    r13 = v3008;

    // 0x140fcdb5c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3088;

    // 0x140fcdb6a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4152;

    // 0x140fcdb6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4189;

    // 0x140fcdb83: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4276;

    // 0x140fcdbb4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3818;

    // 0x140fcdbcc: mov rax, qword ptr [rbp - 0x60]
    rax = v3837;

    // 0x140fcdbd0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3867;

    // 0x140fcdbd7: mov r13, qword ptr [rcx + rax]
    r13 = t8;

    // 0x140fcdbdb: mov rax, r13
    rax = v4550;

    // 0x140fcdbde: sub rax, r8
    rax = t9;

    // 0x140fcdbe8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2865;

    // 0x140fcdbec: imul rax, r12
    rax = v4554;

    // 0x140fcdbfa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2910;

    // 0x140fcdc01: xor rsi, rdx
    rsi = v4579;

    // 0x140fcdc08: mov rcx, rsi
    rcx = v4590;

    // 0x140fcdc0f: mov rdi, rsi
    rdi = v4590;

    // 0x140fcdc19: add rax, r8
    rax = t10;

    // 0x140fcdc1c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4227;

    // 0x140fcdc38: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc3b: xor rsi, rdx
    rsi = t11;

    // 0x140fcdc3e: imul rsi, rdx
    rsi = t12;

    // 0x140fcdc42: mov rcx, rsi
    rcx = v4662;

    // 0x140fcdc45: shr rcx, 0x3c
    rcx = t13;

    // 0x140fcdc49: mov rax, rsi
    rax = v4662;

    // 0x140fcdc4c: shr rax, 0x20
    rax = t14;

    // 0x140fcdc50: shr rax, cl
    rax = t15;

    // 0x140fcdc57: mov r8, rdi
    r8 = v4691;

    // 0x140fcdc61: xor rax, rsi
    rax = t16;

    // 0x140fcdc64: imul rax, rdx
    rax = t17;

    // 0x140fcdc72: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc75: xor rsi, rdx
    rsi = t18;

    // 0x140fcdc78: imul rsi, rdx
    rsi = t19;

    // 0x140fcdc7c: mov rcx, rsi
    rcx = v4733;

    // 0x140fcdc7f: shr rcx, 0x3c
    rcx = t20;

    // 0x140fcdc83: mov rdi, rsi
    rdi = v4733;

    // 0x140fcdc86: shr rdi, 0x20
    rdi = t21;

    // 0x140fcdc8a: shr rdi, cl
    rdi = t22;

    // 0x140fcdc8d: xor rdi, rsi
    rdi = t23;

    // 0x140fcdc90: imul rdi, rdx
    rdi = t24;

    // 0x140fcdc94: xor rdi, rax
    rdi = t25;

    // 0x140fcdca1: xor rcx, rdi
    rcx = t26;

    // 0x140fcdca4: mov r9, rcx
    r9 = v4782;

    // 0x140fcdcb5: mov rsi, r11
    rsi = v4387;

    // 0x140fcdcb8: xor rsi, rdx
    rsi = t27;

    // 0x140fcdcbb: imul rsi, rdx
    rsi = t28;

    // 0x140fcdcbf: mov rcx, rsi
    rcx = v4813;

    // 0x140fcdcc2: shr rcx, 0x3c
    rcx = t29;

    // 0x140fcdcc6: mov rdi, rsi
    rdi = v4813;

    // 0x140fcdcc9: shr rdi, 0x20
    rdi = t30;

    // 0x140fcdccd: shr rdi, cl
    rdi = t31;

    // 0x140fcdcd0: xor rdi, rsi
    rdi = t32;

    // 0x140fcdcd3: imul rdi, rdx
    rdi = t33;

    // 0x140fcdcd7: xor rdi, rax
    rdi = t34;

    // 0x140fcdce4: xor rcx, rdi
    rcx = t35;

    // 0x140fcdce7: mov rdi, rcx
    rdi = v4862;

    // 0x140fcdd03: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x140fcdd0a: mov r14, qword ptr [rbp - 8]
    r14 = v2897;

    // 0x140fcdd1f: sub rdx, rsi
    rdx = v4920;

    // 0x140fcdd22: imul rdx, rcx
    rdx = v4922;

    // 0x140fcdd26: mov rcx, r9
    rcx = v4789;

    // 0x140fcdd29: or rcx, rdi
    rcx = t36;

    // 0x140fcdd2c: sete bl
    rbx = t37;

    // 0x140fcdd39: mov r8, r11
    r8 = v4387;

    // 0x140fcdd3c: xor r8, rdi
    r8 = t38;

    // 0x140fcdd3f: imul r8, rdi
    r8 = t39;

    // 0x140fcdd43: mov rcx, r8
    rcx = v4956;

    // 0x140fcdd46: shr rcx, 0x3c
    rcx = t40;

    // 0x140fcdd4a: mov r9, r8
    r9 = v4956;

    // 0x140fcdd4d: shr r9, 0x20
    r9 = t41;

    // 0x140fcdd51: shr r9, cl
    r9 = t42;

    // 0x140fcdd54: xor r9, r8
    r9 = t43;

    // 0x140fcdd57: imul r9, rdi
    r9 = t44;

    // 0x140fcdd5b: mov rdi, r14
    rdi = v4900;

    // 0x140fcdd5e: and dil, bl
    rdi = t45;

    // 0x140fcdd61: xor r9, rax
    r9 = t46;

    // 0x140fcdd70: xor r8, r9
    r8 = t47;

    // 0x140fcdd77: sete cl
    rcx = t48;

    // 0x140fcdd7a: mov r15, rcx
    r15 = v5039;

    // 0x140fcdd7d: movzx edi, dil
    rdi = t49;

    // 0x140fcdd8b: xor r11, r8
    r11 = t50;

    // 0x140fcdd8e: imul r11, r8
    r11 = t51;

    // 0x140fcdd92: mov rcx, r11
    rcx = v5056;

    // 0x140fcdd95: shr rcx, 0x3c
    rcx = t52;

    // 0x140fcdd99: mov r9, r11
    r9 = v5056;

    // 0x140fcdd9c: shr r9, 0x20
    r9 = t53;

    // 0x140fcdda0: shr r9, cl
    r9 = t54;

    // 0x140fcdda3: and r15d, edi
    r15 = t55;

    // 0x140fcdda6: xor r9, r11
    r9 = t56;

    // 0x140fcdda9: imul r9, r8
    r9 = t57;

    // 0x140fcddad: xor r9, rax
    r9 = t58;

    // 0x140fcddb7: add rdx, rsi
    rdx = v4930;

    // 0x140fcddba: mov rcx, r9
    rcx = v5104;

    // 0x140fcddbd: sub rcx, rdx
    rcx = t59;

    // 0x140fcddca: add rax, rcx
    rax = t60;

    // 0x140fcddcd: imul rax, r15
    rax = t61;

    // 0x140fcddd1: add rax, rdx
    rax = t62;

    // 0x140fcddde: mov rdi, r13
    rdi = v4550;

    // 0x140fcdde1: xor rdi, rdx
    rdi = t63;

    // 0x140fcdde4: imul rdi, rdx
    rdi = t64;

    // 0x140fcdde8: mov rcx, rdi
    rcx = v5173;

    // 0x140fcddeb: shr rcx, 0x3c
    rcx = t65;

    // 0x140fcddef: mov rsi, rdi
    rsi = v5173;

    // 0x140fcddf2: shr rsi, 0x20
    rsi = t66;

    // 0x140fcddf6: shr rsi, cl
    rsi = t67;

    // 0x140fcddf9: xor rsi, rdi
    rsi = t68;

    // 0x140fcde06: mov r9, r13
    r9 = v4550;

    // 0x140fcde09: xor r9, r8
    r9 = t69;

    // 0x140fcde0c: imul r9, r8
    r9 = t70;

    // 0x140fcde10: mov rcx, r9
    rcx = v5220;

    // 0x140fcde13: shr rcx, 0x3c
    rcx = t71;

    // 0x140fcde17: mov rdi, r9
    rdi = v5220;

    // 0x140fcde1a: shr rdi, 0x20
    rdi = t72;

    // 0x140fcde1e: shr rdi, cl
    rdi = t73;

    // 0x140fcde21: imul rsi, rdx
    rsi = t74;

    // 0x140fcde25: xor rdi, r9
    rdi = t75;

    // 0x140fcde28: imul rdi, r8
    rdi = t76;

    // 0x140fcde2c: xor rdi, rsi
    rdi = t77;

    // 0x140fcde39: mov r8, r13
    r8 = v4550;

    // 0x140fcde3c: xor r8, rdx
    r8 = t78;

    // 0x140fcde3f: imul r8, rdx
    r8 = t79;

    // 0x140fcde43: mov rcx, r8
    rcx = v5282;

    // 0x140fcde46: shr rcx, 0x3c
    rcx = t80;

    // 0x140fcde4a: mov r9, r8
    r9 = v5282;

    // 0x140fcde4d: shr r9, 0x20
    r9 = t81;

    // 0x140fcde51: shr r9, cl
    r9 = t82;

    // 0x140fcde5e: xor rcx, rdi
    rcx = t83;

    // 0x140fcde61: xor r9, r8
    r9 = t84;

    // 0x140fcde64: imul r9, rdx
    r9 = t85;

    // 0x140fcde68: xor r9, rsi
    r9 = t86;

    // 0x140fcde75: xor rdi, r9
    rdi = t87;

    // 0x140fcde7b: mov r14, r10
    r14 = v4896;

    // 0x140fcde7e: mov r8, r12
    r8 = v4573;

    // 0x140fcde8e: sub rdx, rax
    rdx = t88;

    // 0x140fcde99: imul rdx, r9
    rdx = v5362;

    // 0x140fcde9d: or rdi, rcx
    rdi = t89;

    // 0x140fcdea0: sete bl
    rbx = t90;

    // 0x140fcdea3: and bl, r8b
    rbx = t91;

    // 0x140fcdeb0: mov r8, r13
    r8 = v4550;

    // 0x140fcdeb3: xor r8, rdi
    r8 = t92;

    // 0x140fcdeb6: imul r8, rdi
    r8 = t93;

    // 0x140fcdeba: mov rcx, r8
    rcx = v5414;

    // 0x140fcdebd: shr rcx, 0x3c
    rcx = t94;

    // 0x140fcdec1: mov r9, r8
    r9 = v5414;

    // 0x140fcdec4: shr r9, 0x20
    r9 = t95;

    // 0x140fcdec8: shr r9, cl
    r9 = t96;

    // 0x140fcdecb: xor r9, r8
    r9 = t97;

    // 0x140fcdece: imul r9, rdi
    r9 = t98;

    // 0x140fcded2: xor r9, rsi
    r9 = t99;

    // 0x140fcdee7: sete dil
    rdi = t100;

    // 0x140fcdeeb: movzx ecx, bl
    rcx = t101;

    // 0x140fcdeee: and edi, ecx
    rdi = t102;

    // 0x140fcdef0: mov rbx, rdi
    rbx = v5480;

    // 0x140fcdefd: xor r13, rdi
    r13 = t103;

    // 0x140fcdf00: imul r13, rdi
    r13 = t104;

    // 0x140fcdf04: mov rcx, r13
    rcx = v5498;

    // 0x140fcdf07: shr rcx, 0x3c
    rcx = t105;

    // 0x140fcdf0b: mov r8, r13
    r8 = v5498;

    // 0x140fcdf0e: shr r8, 0x20
    r8 = t106;

    // 0x140fcdf12: shr r8, cl
    r8 = t107;

    // 0x140fcdf15: xor r8, r13
    r8 = t108;

    // 0x140fcdf18: imul r8, rdi
    r8 = t109;

    // 0x140fcdf1c: xor r8, rsi
    r8 = t110;

    // 0x140fcdf1f: sub r8, rax
    r8 = t111;

    // 0x140fcdf22: sub r8, rdx
    r8 = t112;

    // 0x140fcdf2f: add rsi, r8
    rsi = t113;

    // 0x140fcdf3c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4389;

    // 0x140fcdf43: mov r9, r13
    r9 = v5573;

    // 0x140fcdf46: xor r9, rdi
    r9 = t114;

    // 0x140fcdf49: imul r9, rdi
    r9 = t115;

    // 0x140fcdf4d: mov rcx, r9
    rcx = v5584;

    // 0x140fcdf50: shr rcx, 0x3c
    rcx = t116;

    // 0x140fcdf54: mov r8, r9
    r8 = v5584;

    // 0x140fcdf57: shr r8, 0x20
    r8 = t117;

    // 0x140fcdf5b: shr r8, cl
    r8 = t118;

    // 0x140fcdf5e: xor r8, r9
    r8 = t119;

    // 0x140fcdf6b: mov r11, r13
    r11 = v5573;

    // 0x140fcdf6e: xor r11, r10
    r11 = t120;

    // 0x140fcdf71: imul r11, r10
    r11 = t121;

    // 0x140fcdf75: mov rcx, r11
    rcx = v5631;

    // 0x140fcdf78: shr rcx, 0x3c
    rcx = t122;

    // 0x140fcdf7c: mov r9, r11
    r9 = v5631;

    // 0x140fcdf7f: shr r9, 0x20
    r9 = t123;

    // 0x140fcdf83: shr r9, cl
    r9 = t124;

    // 0x140fcdf86: imul r8, rdi
    r8 = t125;

    // 0x140fcdf8a: xor r9, r11
    r9 = t126;

    // 0x140fcdf8d: imul r9, r10
    r9 = t127;

    // 0x140fcdf91: xor r9, r8
    r9 = t128;

    // 0x140fcdf9e: mov r10, r13
    r10 = v5573;

    // 0x140fcdfa1: mov r12, r13
    r12 = v5573;

    // 0x140fcdfa4: xor r10, rdi
    r10 = t129;

    // 0x140fcdfa7: imul r10, rdi
    r10 = t130;

    // 0x140fcdfab: mov rcx, r10
    rcx = v5695;

    // 0x140fcdfae: shr rcx, 0x3c
    rcx = t131;

    // 0x140fcdfb2: mov r11, r10
    r11 = v5695;

    // 0x140fcdfb5: shr r11, 0x20
    r11 = t132;

    // 0x140fcdfb9: shr r11, cl
    r11 = t133;

    // 0x140fcdfc6: xor rcx, r9
    rcx = t134;

    // 0x140fcdfc9: xor r11, r10
    r11 = t135;

    // 0x140fcdfcc: imul r11, rdi
    r11 = t136;

    // 0x140fcdfd0: xor r11, r8
    r11 = t137;

    // 0x140fcdfdd: xor r10, r11
    r10 = t138;

    // 0x140fcdfe0: imul rsi, rbx
    rsi = t139;

    // 0x140fcdfe4: mov r13, rbx
    r13 = v5487;

    // 0x140fcdff1: mov r14, qword ptr [rbp - 0x18]
    r14 = v3717;

    // 0x140fcdff8: lea rdi, [rdx + rsi]
    rdi = t140;

    // 0x140fcdffc: add rdi, rax
    rdi = t141;

    // 0x140fce009: sub r9, rdi
    r9 = t142;

    // 0x140fce018: or r10, rcx
    r10 = t143;

    // 0x140fce01b: sete bl
    rbx = t144;

    // 0x140fce02b: mov r11, r12
    r11 = v5686;

    // 0x140fce02e: xor r11, r10
    r11 = t145;

    // 0x140fce031: imul r11, r10
    r11 = t146;

    // 0x140fce035: mov rcx, r11
    rcx = v5852;

    // 0x140fce038: shr rcx, 0x3c
    rcx = t147;

    // 0x140fce03c: mov r14, r11
    r14 = v5852;

    // 0x140fce03f: shr r14, 0x20
    r14 = t148;

    // 0x140fce043: shr r14, cl
    r14 = t149;

    // 0x140fce046: xor r14, r11
    r14 = t150;

    // 0x140fce049: imul r14, r10
    r14 = t151;

    // 0x140fce04d: xor r14, r8
    r14 = t152;

    // 0x140fce063: sete r10b
    r10 = t153;

    // 0x140fce06d: mov r14, r10
    r14 = v5915;

    // 0x140fce07a: mov r11, r12
    r11 = v5686;

    // 0x140fce07d: xor r11, r10
    r11 = t154;

    // 0x140fce080: imul r11, r10
    r11 = t155;

    // 0x140fce084: mov rcx, r11
    rcx = v5935;

    // 0x140fce087: shr rcx, 0x3c
    rcx = t156;

    // 0x140fce08b: mov rbx, r11
    rbx = v5935;

    // 0x140fce08e: shr rbx, 0x20
    rbx = t157;

    // 0x140fce092: shr rbx, cl
    rbx = t158;

    // 0x140fce095: xor rbx, r11
    rbx = t159;

    // 0x140fce098: imul rbx, r10
    rbx = t160;

    // 0x140fce09c: xor rbx, r8
    rbx = t161;

    // 0x140fce09f: sub rbx, rax
    rbx = t162;

    // 0x140fce0a2: sub rbx, rdx
    rbx = t163;

    // 0x140fce0a5: sub rbx, rsi
    rbx = t164;

    // 0x140fce0a8: sub rbx, r9
    rbx = v5998;

    // 0x140fce0b5: add rax, rbx
    rax = t165;

    // 0x140fce0b8: add rdi, qword ptr [rbp - 0x10]
    rdi = t166;

    // 0x140fce0bc: add rdi, r9
    rdi = v6024;

    // 0x140fce0c9: add rcx, rdi
    rcx = t167;

    // 0x140fce0d7: add rcx, rax
    rcx = v6042;

    // 0x140fce0f0: add r8, qword ptr [rbp - 0x110]
    r8 = v3537;

    // 0x140fce0f7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3595;

    // 0x140fce0fe: add rcx, qword ptr [rbp - 0x58]
    rcx = t168;

    // 0x140fce102: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4902;

    // 0x140fce106: imul rcx, rdi
    rcx = v6100;

    // 0x140fce10a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3580;

    // 0x140fce10e: sub rdx, rcx
    rdx = t169;

    // 0x140fce111: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3616;

    // 0x140fce115: sub rsi, rcx
    rsi = t170;

    // 0x140fce118: add r8, rcx
    r8 = t171;

    // 0x140fce11f: mov rcx, r15
    rcx = v5086;

    // 0x140fce122: imul rcx, rdx
    rcx = t172;

    // 0x140fce126: sub rsi, rcx
    rsi = t173;

    // 0x140fce129: sub rdx, rcx
    rdx = t174;

    // 0x140fce12c: add r8, rcx
    r8 = t175;

    // 0x140fce12f: imul rsi, qword ptr [rbp - 0x30]
    rsi = v6159;

    // 0x140fce134: sub rdx, rsi
    rdx = t176;

    // 0x140fce137: add r8, rsi
    r8 = t177;

    // 0x140fce13a: or r13, r14
    r13 = v5764;

    // 0x140fce141: or r13, qword ptr [rbp - 8]
    r13 = v6203;

    // 0x140fce145: imul rdx, r13
    rdx = t178;

    // 0x140fce149: mov rbx, r13
    rbx = v6221;

    // 0x140fce14c: add r8, rdx
    r8 = t179;

    // 0x140fce159: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x140fce16d: mov r9, r13
    r9 = v6255;

    // 0x140fce170: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4335;

    // 0x140fce177: sub r9, r10
    r9 = t180;

    // 0x140fce17a: mov rcx, r15
    rcx = v5086;

    // 0x140fce17d: or rcx, rdi
    rcx = t181;

    // 0x140fce184: imul r9, rcx
    r9 = t182;

    // 0x140fce195: mov rcx, r14
    rcx = v6244;

    // 0x140fce1a2: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3086;

    // 0x140fce1af: mov rdi, rsi
    rdi = v6322;

    // 0x140fce1b2: sub rdi, r10
    rdi = t183;

    // 0x140fce1b5: sub rdi, r9
    rdi = t184;

    // 0x140fce1b8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5370;

    // 0x140fce1bc: imul rdi, r15
    rdi = v6340;

    // 0x140fce1c0: add rdi, r9
    rdi = t185;

    // 0x140fce1c3: add r10, rdi
    r10 = t186;

    // 0x140fce1c6: neg rdi
    rdi = t187;

    // 0x140fce1c9: imul rdi, rbx
    rdi = t188;

    // 0x140fce1cd: mov rdx, rbx
    rdx = v6232;

    // 0x140fce1d4: add rdi, r10
    rdi = t189;

    // 0x140fce1d7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3837;

    // 0x140fce1eb: mov rax, qword ptr [rbp - 0x70]
    rax = v5021;

    // 0x140fce1ef: or rax, qword ptr [rbp - 0x78]
    rax = t190;

    // 0x140fce1f7: or rdx, r15
    rdx = t191;

    // 0x140fce206: mov r9, qword ptr [rbp - 0x120]
    r9 = v2929;

    // 0x140fce20d: mov rcx, r9
    rcx = v6463;

    // 0x140fce210: or rcx, r10
    rcx = v6456;

    // 0x140fce213: or rax, qword ptr [rbp - 0x80]
    rax = t192;

    // 0x140fce217: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x140fce21e: mov r15, qword ptr [rbp - 0x28]
    r15 = v6065;

    // 0x140fce22d: setne al
    rax = t193;

    // 0x140fce230: mov rdi, r9
    rdi = v6463;

    // 0x140fce233: or dil, al
    rdi = t194;

    // 0x140fce236: movzx eax, dil
    rax = t195;

    // 0x140fce23c: mov r8, rcx
    r8 = v6467;

    // 0x140fce241: or rdi, rdx
    rdi = v6436;

    // 0x140fce244: imul rdi, r11
    rdi = t196;

    // 0x140fce248: add rdi, r13
    rdi = t197;

    // 0x140fce24f: mov rax, qword ptr [rbp - 0x58]
    rax = v4348;

    // 0x140fce253: sub rax, r14
    rax = t198;

    // 0x140fce256: sub rax, r12
    rax = t199;

    // 0x140fce259: mov rdx, rax
    rdx = v6584;

    // 0x140fce266: add rax, rdx
    rax = t200;

    // 0x140fce269: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2835;

    // 0x140fce26d: or rdx, r10
    rdx = v6456;

    // 0x140fce270: or rdx, qword ptr [rbp - 8]
    rdx = v5808;

    // 0x140fce274: or rdx, qword ptr [rbp - 0x18]
    rdx = v6203;

    // 0x140fce278: imul rdx, rax
    rdx = t201;

    // 0x140fce27c: add rdx, rsi
    rdx = t202;

    // 0x140fce28d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fce294: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4361;

    // 0x140fce29b: sub rax, rbx
    rax = t203;

    // 0x140fce2a8: add r15, rax
    r15 = t204;

    // 0x140fce2ab: imul r15, qword ptr [rbp - 0x48]
    r15 = t205;

    // 0x140fce2bd: sub rax, rbx
    rax = t206;

    // 0x140fce2c0: sub rax, r15
    rax = t207;

    // 0x140fce2cd: add rsi, rax
    rsi = t208;

    // 0x140fce2dd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4389;

    // 0x140fce2e4: sub rax, rdx
    rax = t209;

    // 0x140fce2e7: mov r9, rdx
    r9 = v6722;

    // 0x140fce2f8: add rdi, rax
    rdi = t210;

    // 0x140fce308: mov rcx, r8
    rcx = v6535;

    // 0x140fce30b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5086;

    // 0x140fce30f: or rcx, rdx
    rcx = v6773;

    // 0x140fce312: imul rcx, rdi
    rcx = t211;

    // 0x140fce31d: sub rax, rcx
    rax = t212;

    // 0x140fce32a: add rcx, rax
    rcx = t213;

    // 0x140fce32d: mov r14, qword ptr [rbp - 0x30]
    r14 = v5370;

    // 0x140fce331: imul rsi, r14
    rsi = v6712;

    // 0x140fce335: imul rcx, r14
    rcx = v6815;

    // 0x140fce347: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3427;

    // 0x140fce35c: add r10, r9
    r10 = v6852;

    // 0x140fce35f: mov rax, qword ptr [rbp - 0x50]
    rax = v4902;

    // 0x140fce363: imul r10, rax
    r10 = v6854;

    // 0x140fce377: imul r13, rdx
    r13 = t214;

    // 0x140fce37b: sub r9, r13
    r9 = t215;

    // 0x140fce388: add r11, r9
    r11 = t216;

    // 0x140fce38b: imul r11, r14
    r11 = v6900;

    // 0x140fce38f: or r14, rax
    r14 = v6823;

    // 0x140fce392: mov rax, qword ptr [rbp - 0xb0]
    rax = v3398;

    // 0x140fce399: mov r12, rax
    r12 = v6919;

    // 0x140fce39c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3369;

    // 0x140fce3a6: or rax, rdx
    rax = t217;

    // 0x140fce3a9: or rax, rcx
    rax = t218;

    // 0x140fce3ac: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3338;

    // 0x140fce3b6: or rax, rcx
    rax = t219;

    // 0x140fce3b9: or rax, r14
    rax = t220;

    // 0x140fce3c3: or r14, qword ptr [rbp - 8]
    r14 = v6912;

    // 0x140fce3ca: or r12, rdx
    r12 = t221;

    // 0x140fce3cd: or r12, qword ptr [rbp - 0x18]
    r12 = t222;

    // 0x140fce3db: imul rax, r12
    rax = t223;

    // 0x140fce3e9: add r12, rax
    r12 = t224;

    // 0x140fce3ec: imul r12, qword ptr [rbp - 0xc0]
    r12 = t225;

    // 0x140fce3f4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fce402: add rsi, r15
    rsi = t226;

    // 0x140fce405: add rbx, rsi
    rbx = t227;

    // 0x140fce408: neg rsi
    rsi = t228;

    // 0x140fce40b: imul rsi, qword ptr [rbp - 0x40]
    rsi = t229;

    // 0x140fce410: add rsi, rbx
    rsi = t230;

    // 0x140fce439: mov rax, qword ptr [rbp - 0xa8]
    rax = v2910;

    // 0x140fce444: or r14, r8
    r14 = v6980;

    // 0x140fce44b: mov r12, r8
    r12 = v6846;

    // 0x140fce45c: mov rcx, r12
    rcx = v7121;

    // 0x140fce463: add rcx, r15
    rcx = v7104;

    // 0x140fce472: add rbx, qword ptr [rbp - 0x98]
    rbx = v4539;

    // 0x140fce479: add rbx, r12
    rbx = v7151;

    // 0x140fce47c: imul rbx, qword ptr [rbp - 0x48]
    rbx = t231;

    // 0x140fce485: add rax, r12
    rax = v7141;

    // 0x140fce488: add rcx, rbx
    rcx = v7167;

    // 0x140fce48b: sub rax, rbx
    rax = t232;

    // 0x140fce48e: imul rax, qword ptr [rbp - 0x60]
    rax = t233;

    // 0x140fce493: add rax, rcx
    rax = t234;

    // 0x140fce49d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5086;

    // 0x140fce4a1: or r14, r15
    r14 = t235;

    // 0x140fce4a4: or r14, qword ptr [rbp - 0x18]
    r14 = t236;

    // 0x140fce4b2: imul rax, r14
    rax = t237;

    // 0x140fce4c0: add r8, rax
    r8 = t238;

    // 0x140fce4c3: imul r8, qword ptr [rbp - 0x118]
    r8 = t239;

    // 0x140fce4e0: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3635;

    // 0x140fce4e7: imul r8, rbx
    r8 = t240;

    // 0x140fce4eb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6962;

    // 0x140fce4f2: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5487;

    // 0x140fce4f9: or rcx, r14
    rcx = t241;

    // 0x140fce4fc: imul rcx, rbx
    rcx = t242;

    // 0x140fce50d: imul rbx, rcx
    rbx = t243;

    // 0x140fce511: add rbx, r8
    rbx = t244;

    // 0x140fce514: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5922;

    // 0x140fce51b: or r8, qword ptr [rbp - 8]
    r8 = v5808;

    // 0x140fce51f: imul rcx, rax
    rcx = t245;

    // 0x140fce523: add rcx, qword ptr [rbp - 0x128]
    rcx = t246;

    // 0x140fce52e: add rcx, rbx
    rcx = v7307;

    // 0x140fce538: mov rax, qword ptr [rbp - 0x20]
    rax = v6782;

    // 0x140fce53c: sub rdi, rax
    rdi = t247;

    // 0x140fce53f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6829;

    // 0x140fce543: sub rdi, rcx
    rdi = t248;

    // 0x140fce546: imul rdi, qword ptr [rbp - 0x40]
    rdi = t249;

    // 0x140fce54b: add rax, qword ptr [rbp - 0x68]
    rax = t250;

    // 0x140fce54f: add rax, rcx
    rax = t251;

    // 0x140fce552: mov rcx, rax
    rcx = v7391;

    // 0x140fce55f: add rax, rcx
    rax = t252;

    // 0x140fce562: add rax, rdi
    rax = t253;

    // 0x140fce56c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5104;

    // 0x140fce573: sub rcx, rsi
    rcx = v7430;

    // 0x140fce580: add rax, rcx
    rax = t254;

    // 0x140fce583: imul rax, r15
    rax = t255;

    // 0x140fce587: add rsi, qword ptr [rbp - 0x10]
    rsi = v4322;

    // 0x140fce598: add rdi, rax
    rdi = t256;

    // 0x140fce5a2: sub r9, r11
    r9 = t257;

    // 0x140fce5af: add rax, r9
    rax = t258;

    // 0x140fce5b2: imul rax, r14
    rax = t259;

    // 0x140fce5b6: sub r9, rax
    r9 = t260;

    // 0x140fce5c3: add rsi, r9
    rsi = t261;

    // 0x140fce5d1: add r10, r13
    r10 = t262;

    // 0x140fce5d4: add r10, r11
    r10 = t263;

    // 0x140fce5d7: add r10, rax
    r10 = t264;

    // 0x140fce5da: add r10, rsi
    r10 = v7559;

    // 0x140fce5e7: add rax, r10
    rax = t265;

    // 0x140fce5ea: add rax, qword ptr [rbp - 0x28]
    rax = t266;

    // 0x140fce5ee: mov r12, rdx
    r12 = v7028;

    // 0x140fce5f8: pop rbp
    rbp = v2057;

    // 0x140433c78: mov rsp, r12
    rsp = v7593;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6234;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6395;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6555;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6631;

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
    r9 = v7069;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7203;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7254;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7340;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7411;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140433c88: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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

    // 0x140499e9f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427ce46d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427ce47b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427ce490: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x85;
    *(uint8_t*)0x7fff001fefe6 = 0x2a;
    *(uint8_t*)0x7fff001fefe5 = 0xee;
    *(uint8_t*)0x7fff001fefe4 = 0xaa;
    *(uint8_t*)0x7fff001fefe3 = 0x12;
    *(uint8_t*)0x7fff001fefe2 = 0x84;
    *(uint8_t*)0x7fff001fefe1 = 0xe5;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fcd613: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcd647: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8d1e3f80b5bb5b;

    // 0x140fcd64e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2835;

    // 0x140fcd65e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8d1e3f80b5bb5c;

    // 0x140fcd668: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x140fcd678: cmp r10, rax
    *(bytes<0>*)<sym> = 0x306456699e1a8408;

    // 0x140fcd67f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x140fcd697: cmp r10, rax
    *(bytes<0>*)<sym> = 0x306456699e1a8407;

    // 0x140fcd6a1: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2929;

    // 0x140fcd6cb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2976;

    // 0x140fcd6dc: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x140fcd725: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3088;

    // 0x140fcd762: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2910;

    // 0x140fcd7bb: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3114;

    // 0x140fcd7d6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd10280c29b84b621;

    // 0x140fcd7dd: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3338;

    // 0x140fcd7fb: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3369;

    // 0x140fcd815: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3398;

    // 0x140fcd829: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3086;

    // 0x140fcd888: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v3537;

    // 0x140fcd88f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3427;

    // 0x140fcd89d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3563;

    // 0x140fcd8b2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3580;

    // 0x140fcd8b9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v3595;

    // 0x140fcd8cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v3616;

    // 0x140fcd8e4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t372;
    *(uint8_t*)0x7fff001fed66 = t373;
    *(uint8_t*)0x7fff001fed65 = t374;
    *(uint8_t*)0x7fff001fed64 = t375;
    *(uint8_t*)0x7fff001fed63 = t376;
    *(uint8_t*)0x7fff001fed62 = t377;
    *(uint8_t*)0x7fff001fed61 = t378;
    *(uint64_t*)0x7fff001fed60 = v3635;

    // 0x140fcd8f7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t379;
    *(uint8_t*)0x7fff001fed0e = t380;
    *(uint8_t*)0x7fff001fed0d = t381;
    *(uint8_t*)0x7fff001fed0c = t382;
    *(uint8_t*)0x7fff001fed0b = t383;
    *(uint8_t*)0x7fff001fed0a = t384;
    *(uint8_t*)0x7fff001fed09 = t385;
    *(uint64_t*)0x7fff001fed08 = v3656;

    // 0x140fcd914: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3681;

    // 0x140fcd927: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba34399824c983bc;

    // 0x140fcd92d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3717;

    // 0x140fcd94e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140fcd962: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140fcd981: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x140fcd98d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3837;

    // 0x140fcd99f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3867;

    // 0x140fcda22: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4004;

    // 0x140fcda8a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4152;

    // 0x140fcdaa4: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t386;
    *(uint8_t*)0x7fff001fedbe = t387;
    *(uint8_t*)0x7fff001fedbd = t388;
    *(uint8_t*)0x7fff001fedbc = t389;
    *(uint8_t*)0x7fff001fedbb = t390;
    *(uint8_t*)0x7fff001fedba = t391;
    *(uint8_t*)0x7fff001fedb9 = t392;
    *(uint64_t*)0x7fff001fedb8 = v4189;

    // 0x140fcdabd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4227;

    // 0x140fcdae8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4276;

    // 0x140fcdaf5: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v4004;

    // 0x140fcdb06: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0xf9;
    *(uint8_t*)0x7fff001fee25 = 0xbf;
    *(uint8_t*)0x7fff001fee24 = 0x5a;
    *(uint8_t*)0x7fff001fee23 = 0x3c;
    *(uint8_t*)0x7fff001fee22 = 0x75;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x140fcdb0e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t393;
    *(uint8_t*)0x7fff001fed46 = t394;
    *(uint8_t*)0x7fff001fed45 = t395;
    *(uint8_t*)0x7fff001fed44 = t396;
    *(uint8_t*)0x7fff001fed43 = t397;
    *(uint8_t*)0x7fff001fed42 = t398;
    *(uint8_t*)0x7fff001fed41 = t399;
    *(uint64_t*)0x7fff001fed40 = v4335;

    // 0x140fcdb19: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v4348;

    // 0x140fcdb24: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t407;
    *(uint8_t*)0x7fff001fed3e = t408;
    *(uint8_t*)0x7fff001fed3d = t409;
    *(uint8_t*)0x7fff001fed3c = t410;
    *(uint8_t*)0x7fff001fed3b = t411;
    *(uint8_t*)0x7fff001fed3a = t412;
    *(uint8_t*)0x7fff001fed39 = t413;
    *(uint64_t*)0x7fff001fed38 = v4361;

    // 0x140fcdb32: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t414;
    *(uint8_t*)0x7fff001fed1e = t415;
    *(uint8_t*)0x7fff001fed1d = t416;
    *(uint8_t*)0x7fff001fed1c = t417;
    *(uint8_t*)0x7fff001fed1b = t418;
    *(uint8_t*)0x7fff001fed1a = t419;
    *(uint8_t*)0x7fff001fed19 = t420;
    *(uint64_t*)0x7fff001fed18 = v4374;

    // 0x140fcdb47: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v4389;

    // 0x140fcdb60: mov qword ptr [rdx + r13], r12
    *(uint8_t*)0x7fff001fed5f = 0x19;
    *(uint8_t*)0x7fff001fed5e = 0x22;
    *(uint8_t*)0x7fff001fed5d = 0x4;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0x97;
    *(uint8_t*)0x7fff001fed59 = 0x59;
    *(uint64_t*)0x7fff001fed58 = v4406;

    // 0x140fcdb64: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4267;

    // 0x140fcdb72: mov qword ptr [r14 + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = t428;
    *(uint8_t*)0x7fff001ff026 = t429;
    *(uint8_t*)0x7fff001ff025 = t430;
    *(uint8_t*)0x7fff001ff024 = t431;
    *(uint8_t*)0x7fff001ff023 = t432;
    *(uint8_t*)0x7fff001ff022 = t433;
    *(uint8_t*)0x7fff001ff021 = t434;
    *(uint64_t*)0x7fff001ff020 = v4437;

    // 0x140fcdb91: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdba4: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdbe1: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x80;
    *(uint8_t*)0x7fff001fed9e = 0x1d;
    *(uint8_t*)0x7fff001fed9d = 0xd0;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v4539;

    // 0x140fcdc23: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = t435;
    *(uint8_t*)0x7fff001ff00e = t436;
    *(uint8_t*)0x7fff001ff00d = t437;
    *(uint8_t*)0x7fff001ff00c = t438;
    *(uint8_t*)0x7fff001ff00b = t439;
    *(uint8_t*)0x7fff001ff00a = t440;
    *(uint8_t*)0x7fff001ff009 = t441;
    *(uint64_t*)0x7fff001ff008 = v4619;

    // 0x140fcdc5a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x8b;
    *(uint8_t*)0x7fff001feda6 = 0x3c;
    *(uint8_t*)0x7fff001feda5 = 0x9a;
    *(uint8_t*)0x7fff001feda4 = 0x32;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
    *(uint64_t*)0x7fff001feda0 = v4691;

    // 0x140fcdca7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t442;
    *(uint8_t*)0x7fff001fedb6 = t443;
    *(uint8_t*)0x7fff001fedb5 = t444;
    *(uint8_t*)0x7fff001fedb4 = t445;
    *(uint8_t*)0x7fff001fedb3 = t446;
    *(uint8_t*)0x7fff001fedb2 = t447;
    *(uint8_t*)0x7fff001fedb1 = t448;
    *(uint64_t*)0x7fff001fedb0 = v4782;

    // 0x140fcdcea: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t449;
    *(uint8_t*)0x7fff001fedbe = t450;
    *(uint8_t*)0x7fff001fedbd = t451;
    *(uint8_t*)0x7fff001fedbc = t452;
    *(uint8_t*)0x7fff001fedbb = t453;
    *(uint8_t*)0x7fff001fedba = t454;
    *(uint8_t*)0x7fff001fedb9 = t455;
    *(uint64_t*)0x7fff001fedb8 = v4862;

    // 0x140fcdd11: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4902;

    // 0x140fcdd73: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x140fcdd7d: movzx edi, dil
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x140fcdda3: and r15d, edi
    *(bytes<0>*)<sym> = t465;

    // 0x140fcddb0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t466;
    *(uint8_t*)0x7fff001fedae = t467;
    *(uint8_t*)0x7fff001fedad = t468;
    *(uint8_t*)0x7fff001fedac = t469;
    *(uint8_t*)0x7fff001fedab = t470;
    *(uint8_t*)0x7fff001fedaa = t471;
    *(uint8_t*)0x7fff001feda9 = t472;
    *(uint64_t*)0x7fff001feda8 = v5104;

    // 0x140fcde95: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5370;

    // 0x140fcdedf: cmp r9, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x140fcdeeb: movzx ecx, bl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x140fcdeee: and edi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140fcdfe7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v5487;

    // 0x140fce010: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5808;

    // 0x140fce05a: cmp r14, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x140fce0cc: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5922;

    // 0x140fce0da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v6065;

    // 0x140fce11b: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v5086;

    // 0x140fce13d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t499;
    *(uint8_t*)0x7fff001fee1e = t500;
    *(uint8_t*)0x7fff001fee1d = t501;
    *(uint8_t*)0x7fff001fee1c = t502;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v6203;

    // 0x140fce180: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t503;
    *(uint8_t*)0x7fff001fedee = t504;
    *(uint8_t*)0x7fff001feded = t505;
    *(uint8_t*)0x7fff001fedec = t506;
    *(uint8_t*)0x7fff001fedeb = t507;
    *(uint8_t*)0x7fff001fedea = t508;
    *(uint8_t*)0x7fff001fede9 = t509;
    *(uint64_t*)0x7fff001fede8 = v6277;

    // 0x140fce1d0: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t510;
    *(uint8_t*)0x7fff001fedf6 = t511;
    *(uint8_t*)0x7fff001fedf5 = t512;
    *(uint8_t*)0x7fff001fedf4 = t513;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v6232;

    // 0x140fce1fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t514;
    *(uint8_t*)0x7fff001fedd6 = t515;
    *(uint8_t*)0x7fff001fedd5 = t516;
    *(uint8_t*)0x7fff001fedd4 = t517;
    *(uint8_t*)0x7fff001fedd3 = t518;
    *(uint8_t*)0x7fff001fedd2 = t519;
    *(uint8_t*)0x7fff001fedd1 = t520;
    *(uint64_t*)0x7fff001fedd0 = v6436;

    // 0x140fce222: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v6483;

    // 0x140fce225: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v6234;

    // 0x140fce229: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v6395;

    // 0x140fce236: movzx eax, dil
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x140fce24b: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t544;
    *(uint8_t*)0x7fff001fee8e = t545;
    *(uint8_t*)0x7fff001fee8d = t546;
    *(uint8_t*)0x7fff001fee8c = t547;
    *(uint8_t*)0x7fff001fee8b = t548;
    *(uint8_t*)0x7fff001fee8a = t549;
    *(uint8_t*)0x7fff001fee89 = t550;
    *(uint64_t*)0x7fff001fee88 = v6555;

    // 0x140fce27f: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t551;
    *(uint8_t*)0x7fff001fee96 = t552;
    *(uint8_t*)0x7fff001fee95 = t553;
    *(uint8_t*)0x7fff001fee94 = t554;
    *(uint8_t*)0x7fff001fee93 = t555;
    *(uint8_t*)0x7fff001fee92 = t556;
    *(uint8_t*)0x7fff001fee91 = t557;
    *(uint64_t*)0x7fff001fee90 = v6631;

    // 0x140fce2ea: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0xd3;
    *(uint8_t*)0x7fff001fedcd = 0x8f;
    *(uint8_t*)0x7fff001fedcc = 0x78;
    *(uint8_t*)0x7fff001fedcb = 0x41;
    *(uint8_t*)0x7fff001fedca = 0x8b;
    *(uint8_t*)0x7fff001fedc9 = 0x51;
    *(uint64_t*)0x7fff001fedc8 = v6722;

    // 0x140fce316: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v6782;

    // 0x140fce339: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t565;
    *(uint8_t*)0x7fff001fedde = t566;
    *(uint8_t*)0x7fff001feddd = t567;
    *(uint8_t*)0x7fff001feddc = t568;
    *(uint8_t*)0x7fff001feddb = t569;
    *(uint8_t*)0x7fff001fedda = t570;
    *(uint8_t*)0x7fff001fedd9 = t571;
    *(uint64_t*)0x7fff001fedd8 = v6829;

    // 0x140fce3bc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t572;
    *(uint8_t*)0x7fff001fed86 = t573;
    *(uint8_t*)0x7fff001fed85 = t574;
    *(uint8_t*)0x7fff001fed84 = t575;
    *(uint8_t*)0x7fff001fed83 = t576;
    *(uint8_t*)0x7fff001fed82 = t577;
    *(uint8_t*)0x7fff001fed81 = t578;
    *(uint64_t*)0x7fff001fed80 = v6962;

    // 0x140fce3fb: mov qword ptr [rdx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t579;
    *(uint8_t*)0x7fff001feeee = t580;
    *(uint8_t*)0x7fff001feeed = t581;
    *(uint8_t*)0x7fff001feeec = t582;
    *(uint8_t*)0x7fff001feeeb = t583;
    *(uint8_t*)0x7fff001feeea = t584;
    *(uint8_t*)0x7fff001feee9 = t585;
    *(uint64_t*)0x7fff001feee8 = v7024;

    // 0x140fce413: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t586;
    *(uint8_t*)0x7fff001fef2e = t587;
    *(uint8_t*)0x7fff001fef2d = t588;
    *(uint8_t*)0x7fff001fef2c = t589;
    *(uint8_t*)0x7fff001fef2b = t590;
    *(uint8_t*)0x7fff001fef2a = t591;
    *(uint8_t*)0x7fff001fef29 = t592;
    *(uint64_t*)0x7fff001fef28 = v7069;

    // 0x140fce496: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t593;
    *(uint8_t*)0x7fff001fef36 = t594;
    *(uint8_t*)0x7fff001fef35 = t595;
    *(uint8_t*)0x7fff001fef34 = t596;
    *(uint8_t*)0x7fff001fef33 = t597;
    *(uint8_t*)0x7fff001fef32 = t598;
    *(uint8_t*)0x7fff001fef31 = t599;
    *(uint64_t*)0x7fff001fef30 = v7203;

    // 0x140fce4cb: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t600;
    *(uint8_t*)0x7fff001fef3e = t601;
    *(uint8_t*)0x7fff001fef3d = t602;
    *(uint8_t*)0x7fff001fef3c = t603;
    *(uint8_t*)0x7fff001fef3b = t604;
    *(uint8_t*)0x7fff001fef3a = t605;
    *(uint8_t*)0x7fff001fef39 = t606;
    *(uint64_t*)0x7fff001fef38 = v7254;

    // 0x140fce531: mov qword ptr [rdx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t607;
    *(uint8_t*)0x7fff001fef46 = t608;
    *(uint8_t*)0x7fff001fef45 = t609;
    *(uint8_t*)0x7fff001fef44 = t610;
    *(uint8_t*)0x7fff001fef43 = t611;
    *(uint8_t*)0x7fff001fef42 = t612;
    *(uint8_t*)0x7fff001fef41 = t613;
    *(uint64_t*)0x7fff001fef40 = v7340;

    // 0x140fce565: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
    *(uint64_t*)0x7fff001fefb0 = v7411;

    // 0x140fce59b: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t621;
    *(uint8_t*)0x7fff001fefde = t622;
    *(uint8_t*)0x7fff001fefdd = t623;
    *(uint8_t*)0x7fff001fefdc = t624;
    *(uint8_t*)0x7fff001fefdb = t625;
    *(uint8_t*)0x7fff001fefda = t626;
    *(uint8_t*)0x7fff001fefd9 = t627;
    *(uint64_t*)0x7fff001fefd8 = v7472;

    // 0x140433c7b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140433c80;

    // 0x140433c88: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140433c8c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;
```
