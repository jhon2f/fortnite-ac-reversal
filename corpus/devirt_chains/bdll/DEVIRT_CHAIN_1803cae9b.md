# Devirtualized pseudocode — chain bdll_1803cae9b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cae9b` |
| seed | `0x6d408dfe19c53670` |
| insns_emulated | `3699` |
| expected_insns | `1054` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xffb0492e53cb54e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 958 |
| raw mem_writes | 6663 |
| stmts after lifting | 2539 |
| constant-only writes before fold | 1423 |
| constant-only writes after fold  | 1423 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 815 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xffb0492e53cb40b9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xffb0492e53cb54e9
```

## CSE common sub-expressions

```
    t1 = (v4352 ^ v4350)
    t2 = (v4354 * v4350)
    t3 = (v4365 >> 0x3c)
    t4 = (v4374 >> 0x20)
    t5 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
    t6 = (v4392 ^ v4390)
    t7 = (v4394 * v4390)
    t8 = (v4405 >> 0x3c)
    t9 = (v4414 >> 0x20)
   t10 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t11 = (v4383 ^ v4361)
   t12 = (v4430 * v4350)
   t13 = (v4423 ^ v4401)
   t14 = (v4441 * v4390)
   t15 = (v4448 ^ v4437)
   t16 = (v4459 ^ v4452)
   t17 = (v4470 ^ v4468)
   t18 = (v4472 * v4468)
   t19 = (v4483 >> 0x3c)
   t20 = (v4492 >> 0x20)
   t21 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t22 = (v4501 ^ v4479)
   t23 = (v4508 * v4468)
   t24 = (v4515 ^ v4437)
   t25 = (v4526 ^ v4519)
   t26 = (v4537 ^ v4535)
   t27 = (v4539 * v4535)
   t28 = (v4550 >> 0x3c)
   t29 = (v4559 >> 0x20)
   t30 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t31 = (v4528 | v4461)
   t32 = (v4568 ^ v4546)
   t33 = (v4582 * v4535)
   t34 = (v4589 ^ v4437)
   t35 = (v4600 ^ v4593)
   t36 = (v4602 | v4575)
   t37 = concat(0x0, ((v4678 == 1) ? 0x1 : 0x0))
   t38 = (v2805 ^ v4744)
   t39 = (v4746 * v4744)
   t40 = (v4757 >> 0x3c)
   t41 = (v4766 >> 0x20)
   t42 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t43 = zext<?>(v4797)
   t44 = (v4775 ^ v4753)
   t45 = (v4816 * v4744)
   t46 = (v4823 ^ v4437)
   t47 = (v4853 - v4845)
   t48 = (v4863 + v4855)
   t49 = (v4865 * v4798)
   t50 = concat(extract<63:8>(v4798), 0x1)
   t51 = (v4873 + v4845)
   t52 = (v5122 - v4905)
   t53 = (v5362 - v4905)
   t54 = (v5364 - v5149)
   t55 = (v5393 + v5385)
   t56 = (v5407 ^ v5403)
   t57 = (v5409 * v5403)
   t58 = (v5420 >> 0x3c)
   t59 = (v5429 >> 0x20)
   t60 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t61 = (v5438 ^ v5416)
   t62 = (v5454 ^ v5452)
   t63 = (v5458 * v5452)
   t64 = (v5469 >> 0x3c)
   t65 = (v5478 >> 0x20)
   t66 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t67 = (v5445 * v5403)
   t68 = (v5487 ^ v5465)
   t69 = (v5498 * v5452)
   t70 = (v5524 + v4905)
   t71 = (v5534 - v5526)
   t72 = (v5494 ^ v5505)
   t73 = (v5584 ^ v5582)
   t74 = (v5588 * v5582)
   t75 = (v5599 >> 0x3c)
   t76 = (v5608 >> 0x20)
   t77 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
   t78 = (v5617 ^ v5595)
   t79 = (v5641 * v5582)
   t80 = (v5648 ^ v5505)
   t81 = concat(extract<63:8>(v5456), ((v5667 == 1) ? 0x1 : 0x0))
   t82 = (v5677 ^ v5675)
   t83 = (v5679 * v5675)
   t84 = (v5690 >> 0x3c)
   t85 = (v5699 >> 0x20)
   t86 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
   t87 = (v5708 ^ v5686)
   t88 = (v5715 * v5675)
   t89 = (v5722 ^ v5505)
   t90 = concat(0x7fff001fed, ((v5741 == 1) ? 0x1 : 0x0))
   t91 = (v5791 ^ v5789)
   t92 = (v5793 * v5789)
   t93 = (v5804 >> 0x3c)
   t94 = (v5813 >> 0x20)
   t95 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t96 = (v5822 ^ v5800)
   t97 = (v5844 * v5789)
   t98 = (v5851 ^ v5505)
   t99 = (v5873 - v4905)
  t100 = (v5875 - v5149)
  t101 = (v5907 + v5899)
  t102 = (v5526 + v2792)
  t103 = concat(extract<63:8>(v5456), (((v5667 == 1) ? 0x1 : 0x0) & ((v5576 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v5456), ((((v5667 == 1) ? 0x1 : 0x0) & ((v5576 == 1) ? 0x1 : 0x0)) & ((v5741 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v5948)
  t106 = (v5925 + v5964)
  t107 = (v5995 | v5997)
  t108 = (v5999 * v6017)
  t109 = (v6023 * v6019)
  t110 = (v6029 * v6031)
  t111 = zext<?>(v6037)
  t112 = (v6040 - v6017)
  t113 = (v6050 * v6038)
  t114 = (v6038 + v6042)
  t115 = (v6042 - v6071)
  t116 = (v6057 + v6075)
  t117 = (v6105 + v6097)
  t118 = (v6025 - v6071)
  t119 = (v6033 + v6017)
  t120 = (v6123 + v6071)
  t121 = (v6249 - v6251)
  t122 = (v6261 + v6251)
  t123 = (v6251 - v6204)
  t124 = (v6292 + v6284)
  t125 = (v6304 | v5993)
  t126 = (v6347 * v6294)
  t127 = (v6367 - v6354)
  t128 = (v6383 + v6375)
  t129 = (v6294 - v6354)
  t130 = (v6354 + v6204)
  t131 = (v6431 + v6423)
  t132 = (v6541 - v6543)
  t133 = (v6553 + v6543)
  t134 = (v6576 - v6578)
  t135 = (v6580 * v6590)
  t136 = (v6608 + v6578)
  t137 = zext<?>(v6635)
  t138 = zext<?>(v6643)
  t139 = (v6651 * v6578)
  t140 = (v6662 * v6658)
  t141 = (v6664 + v6578)
  t142 = (v6676 - v6578)
  t143 = (v6686 * v6658)
  t144 = (v6678 + v6688)
  t145 = (v6734 - v6736)
  t146 = (v6746 + v6736)
  t147 = (v6942 * v6633)
  t148 = (v6811 + v6944)
  t149 = (v7196 - v6948)
  t150 = (v7536 + v7529)
  t151 = (v6944 + v7554)
  t152 = (v6934 - v7558)
  t153 = (v7576 - v6948)
  t154 = (v7596 - v7554)
  t155 = (v7612 + v7604)
  t156 = (v7554 + v6948)
  t157 = concat(extract<63:8>(v7674), ((v5741 == 1) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v7674), (((v5741 == 1) ? 0x1 : 0x0) & ((v5667 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v7674), ((((v5741 == 1) ? 0x1 : 0x0) & ((v5667 == 1) ? 0x1 : 0x0)) & ((v5576 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v7736)
  t161 = (v7858 - v7850)
  t162 = (v7868 + v7860)
  t163 = (v7870 * v4798)
  t164 = (v7878 + v7850)
  t165 = (v7890 - v7882)
  t166 = (v7900 + v7892)
  t167 = (v7916 + v7882)
  t168 = (v7926 - v7918)
  t169 = (v7948 - v7940)
  t170 = (v7882 + v7914)
  t171 = (v7982 + v7974)
  t172 = (v8015 + v5855)
  t173 = (v8082 * v5999)
  t174 = -(v8084)
  t175 = (v8096 + v8088)
  t176 = (v8088 - v8106)
  t177 = (v8080 + v8110)
  t178 = (v8138 + v8130)
  t179 = (v8154 + v8084)
  t180 = (v8162 + v8106)
  t181 = (v8194 + v8186)
  t182 = (v8196 + v7390)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2247)
  t240 = extract<55:48>(v2247)
  t241 = extract<47:40>(v2247)
  t242 = extract<39:32>(v2247)
  t243 = extract<31:24>(v2247)
  t244 = extract<23:16>(v2247)
  t245 = extract<15:8>(v2247)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2807)
  t268 = extract<55:48>(v2807)
  t269 = extract<47:40>(v2807)
  t270 = extract<39:32>(v2807)
  t271 = extract<31:24>(v2807)
  t272 = extract<23:16>(v2807)
  t273 = extract<15:8>(v2807)
  t274 = extract<63:56>(v2833)
  t275 = extract<55:48>(v2833)
  t276 = extract<47:40>(v2833)
  t277 = extract<39:32>(v2833)
  t278 = extract<31:24>(v2833)
  t279 = extract<23:16>(v2833)
  t280 = extract<15:8>(v2833)
  t281 = extract<63:56>(v2932)
  t282 = extract<55:48>(v2932)
  t283 = extract<47:40>(v2932)
  t284 = extract<39:32>(v2932)
  t285 = extract<31:24>(v2932)
  t286 = extract<23:16>(v2932)
  t287 = extract<15:8>(v2932)
  t288 = extract<63:56>(v2957)
  t289 = extract<55:48>(v2957)
  t290 = extract<47:40>(v2957)
  t291 = extract<39:32>(v2957)
  t292 = extract<31:24>(v2957)
  t293 = extract<23:16>(v2957)
  t294 = extract<15:8>(v2957)
  t295 = extract<63:56>(v2972)
  t296 = extract<55:48>(v2972)
  t297 = extract<47:40>(v2972)
  t298 = extract<39:32>(v2972)
  t299 = extract<31:24>(v2972)
  t300 = extract<23:16>(v2972)
  t301 = extract<15:8>(v2972)
  t302 = extract<63:56>(v2985)
  t303 = extract<55:48>(v2985)
  t304 = extract<47:40>(v2985)
  t305 = extract<39:32>(v2985)
  t306 = extract<31:24>(v2985)
  t307 = extract<23:16>(v2985)
  t308 = extract<15:8>(v2985)
  t309 = extract<63:56>(v3011)
  t310 = extract<55:48>(v3011)
  t311 = extract<47:40>(v3011)
  t312 = extract<39:32>(v3011)
  t313 = extract<31:24>(v3011)
  t314 = extract<23:16>(v3011)
  t315 = extract<15:8>(v3011)
  t316 = extract<63:56>(v3024)
  t317 = extract<55:48>(v3024)
  t318 = extract<47:40>(v3024)
  t319 = extract<39:32>(v3024)
  t320 = extract<31:24>(v3024)
  t321 = extract<23:16>(v3024)
  t322 = extract<15:8>(v3024)
  t323 = extract<63:56>(v3050)
  t324 = extract<55:48>(v3050)
  t325 = extract<47:40>(v3050)
  t326 = extract<39:32>(v3050)
  t327 = extract<31:24>(v3050)
  t328 = extract<23:16>(v3050)
  t329 = extract<15:8>(v3050)
  t330 = extract<63:56>(v2970)
  t331 = extract<55:48>(v2970)
  t332 = extract<47:40>(v2970)
  t333 = extract<39:32>(v2970)
  t334 = extract<31:24>(v2970)
  t335 = extract<23:16>(v2970)
  t336 = extract<15:8>(v2970)
  t337 = extract<63:56>(v4680)
  t338 = extract<55:48>(v4680)
  t339 = extract<47:40>(v4680)
  t340 = extract<39:32>(v4680)
  t341 = extract<31:24>(v4680)
  t342 = extract<23:16>(v4680)
  t343 = extract<15:8>(v4680)
  t344 = extract<63:56>(v4712)
  t345 = extract<55:48>(v4712)
  t346 = extract<47:40>(v4712)
  t347 = extract<39:32>(v4712)
  t348 = extract<31:24>(v4712)
  t349 = extract<23:16>(v4712)
  t350 = extract<15:8>(v4712)
  t351 = extract<63:56>(v2805)
  t352 = extract<55:48>(v2805)
  t353 = extract<47:40>(v2805)
  t354 = extract<39:32>(v2805)
  t355 = extract<31:24>(v2805)
  t356 = extract<23:16>(v2805)
  t357 = extract<15:8>(v2805)
  t358 = extract<63:56>(v4782)
  t359 = extract<55:48>(v4782)
  t360 = extract<47:40>(v4782)
  t361 = extract<39:32>(v4782)
  t362 = extract<31:24>(v4782)
  t363 = extract<23:16>(v4782)
  t364 = extract<15:8>(v4782)
  t365 = (extract<31:0>(v4742) & 0x1)
  t366 = extract<63:56>(v4798)
  t367 = extract<55:48>(v4798)
  t368 = extract<47:40>(v4798)
  t369 = extract<39:32>(v4798)
  t370 = extract<31:24>(v4797)
  t371 = extract<23:16>(v4797)
  t372 = extract<15:8>(v4797)
  t373 = extract<63:56>(v4827)
  t374 = extract<55:48>(v4827)
  t375 = extract<47:40>(v4827)
  t376 = extract<39:32>(v4827)
  t377 = extract<31:24>(v4827)
  t378 = extract<23:16>(v4827)
  t379 = extract<15:8>(v4827)
  t380 = extract<63:56>(v5158)
  t381 = extract<55:48>(v5158)
  t382 = extract<47:40>(v5158)
  t383 = extract<39:32>(v5158)
  t384 = extract<31:24>(v5158)
  t385 = extract<23:16>(v5158)
  t386 = extract<15:8>(v5158)
  t387 = extract<63:56>(v5149)
  t388 = extract<55:48>(v5149)
  t389 = extract<47:40>(v5149)
  t390 = extract<39:32>(v5149)
  t391 = extract<31:24>(v5149)
  t392 = extract<23:16>(v5149)
  t393 = extract<15:8>(v5149)
  t394 = (v5561 - v5568)
  t395 = (v5652 - v5659)
  t396 = (v5726 - v5733)
  t397 = extract<63:56>(v5855)
  t398 = extract<55:48>(v5855)
  t399 = extract<47:40>(v5855)
  t400 = extract<39:32>(v5855)
  t401 = extract<31:24>(v5855)
  t402 = extract<23:16>(v5855)
  t403 = extract<15:8>(v5855)
  t404 = ((((v5667 == 1) ? 0x1 : 0x0) & ((v5576 == 1) ? 0x1 : 0x0)) & ((v5741 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v5947)
  t406 = extract<63:56>(v5974)
  t407 = extract<55:48>(v5974)
  t408 = extract<47:40>(v5974)
  t409 = extract<39:32>(v5974)
  t410 = extract<31:24>(v5974)
  t411 = extract<23:16>(v5974)
  t412 = extract<15:8>(v5974)
  t413 = extract<63:56>(v5999)
  t414 = extract<55:48>(v5999)
  t415 = extract<47:40>(v5999)
  t416 = extract<39:32>(v5999)
  t417 = extract<31:24>(v5999)
  t418 = extract<23:16>(v5999)
  t419 = extract<15:8>(v5999)
  t420 = extract<31:0>(v2957)
  t421 = extract<63:56>(v6181)
  t422 = extract<55:48>(v6181)
  t423 = extract<47:40>(v6181)
  t424 = extract<39:32>(v6181)
  t425 = extract<31:24>(v6181)
  t426 = extract<23:16>(v6181)
  t427 = extract<15:8>(v6181)
  t428 = extract<63:56>(v6265)
  t429 = extract<55:48>(v6265)
  t430 = extract<47:40>(v6265)
  t431 = extract<39:32>(v6265)
  t432 = extract<31:24>(v6265)
  t433 = extract<23:16>(v6265)
  t434 = extract<15:8>(v6265)
  t435 = extract<63:56>(v6456)
  t436 = extract<55:48>(v6456)
  t437 = extract<47:40>(v6456)
  t438 = extract<39:32>(v6456)
  t439 = extract<31:24>(v6456)
  t440 = extract<23:16>(v6456)
  t441 = extract<15:8>(v6456)
  t442 = extract<63:56>(v6557)
  t443 = extract<55:48>(v6557)
  t444 = extract<47:40>(v6557)
  t445 = extract<39:32>(v6557)
  t446 = extract<31:24>(v6557)
  t447 = extract<23:16>(v6557)
  t448 = extract<15:8>(v6557)
  t449 = extract<63:56>(v6590)
  t450 = extract<55:48>(v6590)
  t451 = extract<47:40>(v6590)
  t452 = extract<39:32>(v6590)
  t453 = extract<31:24>(v6590)
  t454 = extract<23:16>(v6590)
  t455 = extract<15:8>(v6590)
  t456 = extract<63:56>(v6612)
  t457 = extract<55:48>(v6612)
  t458 = extract<47:40>(v6612)
  t459 = extract<39:32>(v6612)
  t460 = extract<31:24>(v6612)
  t461 = extract<23:16>(v6612)
  t462 = extract<15:8>(v6612)
  t463 = (0x36 & extract<31:0>(v6633))
  t464 = (v6635 & 0x1)
  t465 = extract<63:56>(v6750)
  t466 = extract<55:48>(v6750)
  t467 = extract<47:40>(v6750)
  t468 = extract<39:32>(v6750)
  t469 = extract<31:24>(v6750)
  t470 = extract<23:16>(v6750)
  t471 = extract<15:8>(v6750)
  t472 = extract<63:56>(v7390)
  t473 = extract<55:48>(v7390)
  t474 = extract<47:40>(v7390)
  t475 = extract<39:32>(v7390)
  t476 = extract<31:24>(v7390)
  t477 = extract<23:16>(v7390)
  t478 = extract<15:8>(v7390)
  t479 = extract<63:56>(v7403)
  t480 = extract<55:48>(v7403)
  t481 = extract<47:40>(v7403)
  t482 = extract<39:32>(v7403)
  t483 = extract<31:24>(v7403)
  t484 = extract<23:16>(v7403)
  t485 = extract<15:8>(v7403)
  t486 = extract<63:56>(v7416)
  t487 = extract<55:48>(v7416)
  t488 = extract<47:40>(v7416)
  t489 = extract<39:32>(v7416)
  t490 = extract<31:24>(v7416)
  t491 = extract<23:16>(v7416)
  t492 = extract<15:8>(v7416)
  t493 = extract<63:56>(v7429)
  t494 = extract<55:48>(v7429)
  t495 = extract<47:40>(v7429)
  t496 = extract<39:32>(v7429)
  t497 = extract<31:24>(v7429)
  t498 = extract<23:16>(v7429)
  t499 = extract<15:8>(v7429)
  t500 = extract<63:56>(v6724)
  t501 = extract<55:48>(v6724)
  t502 = extract<47:40>(v6724)
  t503 = extract<39:32>(v6724)
  t504 = extract<31:24>(v6724)
  t505 = extract<23:16>(v6724)
  t506 = extract<15:8>(v6724)
  t507 = extract<63:56>(v7466)
  t508 = extract<55:48>(v7466)
  t509 = extract<47:40>(v7466)
  t510 = extract<39:32>(v7466)
  t511 = extract<31:24>(v7466)
  t512 = extract<23:16>(v7466)
  t513 = extract<15:8>(v7466)
  t514 = extract<63:56>(v7479)
  t515 = extract<55:48>(v7479)
  t516 = extract<47:40>(v7479)
  t517 = extract<39:32>(v7479)
  t518 = extract<31:24>(v7479)
  t519 = extract<23:16>(v7479)
  t520 = extract<15:8>(v7479)
  t521 = extract<63:56>(v7500)
  t522 = extract<55:48>(v7500)
  t523 = extract<47:40>(v7500)
  t524 = extract<39:32>(v7500)
  t525 = extract<31:24>(v7500)
  t526 = extract<23:16>(v7500)
  t527 = extract<15:8>(v7500)
  t528 = extract<63:56>(v7674)
  t529 = extract<55:48>(v7674)
  t530 = extract<47:40>(v7674)
  t531 = extract<39:32>(v7674)
  t532 = extract<31:24>(v7674)
  t533 = extract<23:16>(v7674)
  t534 = extract<15:8>(v7674)
  t535 = ((((v5741 == 1) ? 0x1 : 0x0) & ((v5667 == 1) ? 0x1 : 0x0)) & ((v5576 == 1) ? 0x1 : 0x0))
  t536 = zext<?>(v7735)
  t537 = extract<63:56>(v7996)
  t538 = extract<55:48>(v7996)
  t539 = extract<47:40>(v7996)
  t540 = extract<39:32>(v7996)
  t541 = extract<31:24>(v7996)
  t542 = extract<23:16>(v7996)
  t543 = extract<15:8>(v7996)
  t544 = extract<7:0>(v8294)
  t545 = (0x2 * extract<7:0>(v8294))
  t546 = (0x3 * extract<7:0>(v8294))
  t547 = (0x4 * extract<7:0>(v8294))
  t548 = (0x5 * extract<7:0>(v8294))
  t549 = (0x6 * extract<7:0>(v8294))
  t550 = (0x7 * extract<7:0>(v8294))
  t551 = (0x8 * extract<7:0>(v8294))
  t552 = (0x9 * extract<7:0>(v8294))
  t553 = (0xa * extract<7:0>(v8294))
  t554 = (0xb * extract<7:0>(v8294))
  t555 = (0xc * extract<7:0>(v8294))
  t556 = (0xd * extract<7:0>(v8294))
  t557 = (0xe * extract<7:0>(v8294))
  t558 = (0xf * extract<7:0>(v8294))
  t559 = (0x10 * extract<7:0>(v8294))
  t560 = (0x11 * extract<7:0>(v8294))
  t561 = (0x12 * extract<7:0>(v8294))
  t562 = (0x13 * extract<7:0>(v8294))
  t563 = (0x14 * extract<7:0>(v8294))
  t564 = (0x15 * extract<7:0>(v8294))
  t565 = (0x16 * extract<7:0>(v8294))
  t566 = (0x17 * extract<7:0>(v8294))
  t567 = (0x18 * extract<7:0>(v8294))
  t568 = (0x19 * extract<7:0>(v8294))
  t569 = (0x1a * extract<7:0>(v8294))
  t570 = (0x1b * extract<7:0>(v8294))
  t571 = (0x1c * extract<7:0>(v8294))
  t572 = (0x1d * extract<7:0>(v8294))
  t573 = (0x1e * extract<7:0>(v8294))
  t574 = (0x1f * extract<7:0>(v8294))
  t575 = (0x20 * extract<7:0>(v8294))
  t576 = (0x21 * extract<7:0>(v8294))
  t577 = (0x22 * extract<7:0>(v8294))
  t578 = (0x23 * extract<7:0>(v8294))
  t579 = (0x24 * extract<7:0>(v8294))
  t580 = (0x25 * extract<7:0>(v8294))
  t581 = (0x26 * extract<7:0>(v8294))
  t582 = (0x27 * extract<7:0>(v8294))
  t583 = (0x28 * extract<7:0>(v8294))
  t584 = (0x29 * extract<7:0>(v8294))
  t585 = (0x2a * extract<7:0>(v8294))
  t586 = (0x2b * extract<7:0>(v8294))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b8ede0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18113848d: mov rbp, rsp
    rbp = v2770;

    // 0x181138497: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811384a2: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1811384a7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811384b0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1811384bc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1811384c8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1811384f3: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18113850c: mov rcx, rsi
    rcx = v2908;

    // 0x18113850f: mov r8, rsi
    r8 = v2908;

    // 0x181138522: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181138531: imul rsi, rdx
    rsi = v2924;

    // 0x181138538: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x181138547: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18113854f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18113855e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181138576: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181138585: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181138594: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1811385a3: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181138612: mov rdx, rbx
    rdx = v2887;

    // 0x181138615: mov rax, r8
    rax = v2912;

    // 0x181138665: mov rsi, rax
    rsi = v3141;

    // 0x181138769: mov rcx, r9
    rcx = v2820;

    // 0x18113881e: mov rdi, r14
    rdi = v3104;

    // 0x181138821: mov r13, r14
    r13 = v3104;

    // 0x181138824: xor r13, r12
    r13 = v3706;

    // 0x18113882b: mov rcx, r13
    rcx = v3719;

    // 0x181138832: mov r14, r13
    r14 = v3719;

    // 0x181138846: mov rax, rdi
    rax = v3708;

    // 0x181138849: xor rax, rsi
    rax = v3748;

    // 0x181138850: mov rcx, rax
    rcx = v3759;

    // 0x181138857: mov r9, rax
    r9 = v3759;

    // 0x181138879: mov rsi, rdi
    rsi = v3708;

    // 0x18113887c: xor rsi, rax
    rsi = v3810;

    // 0x181138883: mov rcx, rsi
    rcx = v3821;

    // 0x18113888a: mov r12, rsi
    r12 = v3821;

    // 0x1811388a8: mov rsi, rdi
    rsi = v3708;

    // 0x1811388b2: xor rsi, rax
    rsi = v3868;

    // 0x1811388b9: mov rcx, rsi
    rcx = v3890;

    // 0x1811388c0: mov r13, rsi
    r13 = v3890;

    // 0x1811388f5: mov rax, qword ptr [rbp - 0x28]
    rax = v3256;

    // 0x181138901: mov rax, qword ptr [rbp - 0x20]
    rax = v3294;

    // 0x18113890d: mov rax, qword ptr [rbp - 0x18]
    rax = v3332;

    // 0x181138919: mov rax, qword ptr [rbp - 0x50]
    rax = v3370;

    // 0x181138925: mov rax, qword ptr [rbp - 0x10]
    rax = v3408;

    // 0x181138931: mov rax, qword ptr [rbp - 0x30]
    rax = v3446;

    // 0x18113894c: mov rax, qword ptr [rbp - 0x60]
    rax = v3543;

    // 0x181138958: mov rax, qword ptr [rbp - 0xd0]
    rax = v2887;

    // 0x181138969: mov r8, qword ptr [rbp - 0x38]
    r8 = v3581;

    // 0x181138983: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3638;

    // 0x181138999: mov rax, qword ptr [rbp - 0x68]
    rax = v3676;

    // 0x1811389d0: xor rdi, rdx
    rdi = v4260;

    // 0x1811389d7: mov rcx, rdi
    rcx = v4269;

    // 0x1811389de: mov r13, rdi
    r13 = v4269;

    // 0x181138a0a: mov rdi, rcx
    rdi = v4330;

    // 0x181138a1e: mov r13, r10
    r13 = v2805;

    // 0x181138a21: xor r13, r12
    r13 = t1;

    // 0x181138a24: imul r13, r12
    r13 = t2;

    // 0x181138a28: mov rcx, r13
    rcx = v4361;

    // 0x181138a2b: shr rcx, 0x3c
    rcx = t3;

    // 0x181138a2f: mov r14, r13
    r14 = v4361;

    // 0x181138a32: shr r14, 0x20
    r14 = t4;

    // 0x181138a36: shr r14, cl
    r14 = t5;

    // 0x181138a43: mov r9, r10
    r9 = v2805;

    // 0x181138a46: xor r9, rdx
    r9 = t6;

    // 0x181138a49: imul r9, rdx
    r9 = t7;

    // 0x181138a4d: mov rcx, r9
    rcx = v4401;

    // 0x181138a50: shr rcx, 0x3c
    rcx = t8;

    // 0x181138a54: mov rsi, r9
    rsi = v4401;

    // 0x181138a57: shr rsi, 0x20
    rsi = t9;

    // 0x181138a5b: shr rsi, cl
    rsi = t10;

    // 0x181138a5e: xor r14, r13
    r14 = t11;

    // 0x181138a61: imul r14, r12
    r14 = t12;

    // 0x181138a65: xor rsi, r9
    rsi = t13;

    // 0x181138a68: imul rsi, rdx
    rsi = t14;

    // 0x181138a6c: xor rsi, r14
    rsi = t15;

    // 0x181138a79: xor r12, rsi
    r12 = t16;

    // 0x181138a86: mov rsi, r10
    rsi = v2805;

    // 0x181138a89: xor rsi, rdx
    rsi = t17;

    // 0x181138a8c: imul rsi, rdx
    rsi = t18;

    // 0x181138a90: mov rcx, rsi
    rcx = v4479;

    // 0x181138a93: shr rcx, 0x3c
    rcx = t19;

    // 0x181138a97: mov r9, rsi
    r9 = v4479;

    // 0x181138a9a: shr r9, 0x20
    r9 = t20;

    // 0x181138a9e: shr r9, cl
    r9 = t21;

    // 0x181138aa1: xor r9, rsi
    r9 = t22;

    // 0x181138aa4: imul r9, rdx
    r9 = t23;

    // 0x181138aa8: xor r9, r14
    r9 = t24;

    // 0x181138ab5: xor r13, r9
    r13 = t25;

    // 0x181138ac2: mov rsi, r10
    rsi = v2805;

    // 0x181138ac5: xor rsi, rdx
    rsi = t26;

    // 0x181138ac8: imul rsi, rdx
    rsi = t27;

    // 0x181138acc: mov rcx, rsi
    rcx = v4546;

    // 0x181138acf: shr rcx, 0x3c
    rcx = t28;

    // 0x181138ad3: mov r9, rsi
    r9 = v4546;

    // 0x181138ad6: shr r9, 0x20
    r9 = t29;

    // 0x181138ada: shr r9, cl
    r9 = t30;

    // 0x181138add: or r13, r12
    r13 = t31;

    // 0x181138ae0: xor r9, rsi
    r9 = t32;

    // 0x181138ae3: imul r9, rdx
    r9 = t33;

    // 0x181138ae7: xor r9, r14
    r9 = t34;

    // 0x181138af4: xor rcx, r9
    rcx = t35;

    // 0x181138afb: mov rsi, r15
    rsi = v2846;

    // 0x181138b08: mov r9, r15
    r9 = v2846;

    // 0x181138b0b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2874;

    // 0x181138b23: sub r12, rax
    r12 = v4652;

    // 0x181138b26: imul r12, rdx
    r12 = v4654;

    // 0x181138b2c: or rcx, r13
    rcx = t36;

    // 0x181138b2f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3024;

    // 0x181138b3d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3968;

    // 0x181138b45: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2998;

    // 0x181138b49: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3985;

    // 0x181138b51: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3011;

    // 0x181138b58: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4002;

    // 0x181138b60: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4019;

    // 0x181138b68: sete dl
    rdx = t37;

    // 0x181138b6b: mov rsi, rdx
    rsi = v4740;

    // 0x181138b78: xor r10, rdx
    r10 = t38;

    // 0x181138b7b: imul r10, rdx
    r10 = t39;

    // 0x181138b7f: mov rcx, r10
    rcx = v4753;

    // 0x181138b82: shr rcx, 0x3c
    rcx = t40;

    // 0x181138b86: mov rdi, r10
    rdi = v4753;

    // 0x181138b89: shr rdi, 0x20
    rdi = t41;

    // 0x181138b8d: shr rdi, cl
    rdi = t42;

    // 0x181138b90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3050;

    // 0x181138b94: mov r11, qword ptr [rbp - 0x10]
    r11 = v4036;

    // 0x181138b9c: and esi, r8d
    rsi = t43;

    // 0x181138ba3: xor rdi, r10
    rdi = t44;

    // 0x181138ba6: imul rdi, rdx
    rdi = t45;

    // 0x181138baa: xor rdi, r14
    rdi = t46;

    // 0x181138bb1: add r12, rax
    r12 = v4662;

    // 0x181138bb4: mov rcx, rdi
    rcx = v4827;

    // 0x181138bb7: sub rcx, r12
    rcx = t47;

    // 0x181138bc4: add r13, rcx
    r13 = t48;

    // 0x181138bc7: imul r13, rsi
    r13 = t49;

    // 0x181138be9: mov rbx, r9
    rbx = v4630;

    // 0x181138bec: seta sil
    rsi = t50;

    // 0x181138bf0: add r13, r12
    r13 = t51;

    // 0x181138bfd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3037;

    // 0x181138c04: mov r8, rdi
    r8 = v4915;

    // 0x181138c07: xor r8, r9
    r8 = v4913;

    // 0x181138c0e: mov rcx, r8
    rcx = v4926;

    // 0x181138c15: mov rdx, r8
    rdx = v4926;

    // 0x181138c2c: mov r11, rdi
    r11 = v4915;

    // 0x181138c2f: mov r14, rdi
    r14 = v4915;

    // 0x181138c32: xor r11, r10
    r11 = v4962;

    // 0x181138c39: mov rcx, r11
    rcx = v4975;

    // 0x181138c40: mov r8, r11
    r8 = v4975;

    // 0x181138c62: mov r10, rdi
    r10 = v4915;

    // 0x181138c65: xor r10, r9
    r10 = v5026;

    // 0x181138c6c: mov rcx, r10
    rcx = v5037;

    // 0x181138c73: mov r11, r10
    r11 = v5037;

    // 0x181138cb8: sub rdx, r13
    rdx = t52;

    // 0x181138cc3: imul rdx, rax
    rdx = v5124;

    // 0x181138cc7: mov rdi, rdx
    rdi = v5145;

    // 0x181138ccd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2985;

    // 0x181138cd1: mov rax, qword ptr [rbp - 0x30]
    rax = v4053;

    // 0x181138ce7: mov rdx, r14
    rdx = v4966;

    // 0x181138cea: mov r11, r14
    r11 = v4966;

    // 0x181138ced: xor r11, r10
    r11 = v5175;

    // 0x181138cf4: mov rcx, r11
    rcx = v5188;

    // 0x181138cfb: mov r14, r11
    r14 = v5188;

    // 0x181138d05: mov rax, qword ptr [rbp - 0xb0]
    rax = v3495;

    // 0x181138d0c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4070;

    // 0x181138d40: mov rax, rsi
    rax = v5273;

    // 0x181138d51: mov r9, rdx
    r9 = v5177;

    // 0x181138d54: xor r9, rsi
    r9 = v5293;

    // 0x181138d5b: mov rcx, r9
    rcx = v5304;

    // 0x181138d62: mov rdx, r9
    rdx = v5304;

    // 0x181138d7d: mov rcx, rdx
    rcx = v5344;

    // 0x181138d80: sub rcx, r13
    rcx = t53;

    // 0x181138d83: mov rsi, rdi
    rsi = v5149;

    // 0x181138d8a: sub rcx, rdi
    rcx = t54;

    // 0x181138d97: add rdx, rcx
    rdx = t55;

    // 0x181138da4: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x181138da8: mov r9, r12
    r9 = v5405;

    // 0x181138dab: xor r9, r8
    r9 = t56;

    // 0x181138dae: imul r9, r8
    r9 = t57;

    // 0x181138db2: mov rcx, r9
    rcx = v5416;

    // 0x181138db5: shr rcx, 0x3c
    rcx = t58;

    // 0x181138db9: mov r10, r9
    r10 = v5416;

    // 0x181138dbc: shr r10, 0x20
    r10 = t59;

    // 0x181138dc0: shr r10, cl
    r10 = t60;

    // 0x181138dc3: xor r10, r9
    r10 = t61;

    // 0x181138dd0: mov r14, r12
    r14 = v5405;

    // 0x181138dd3: mov rdi, r12
    rdi = v5405;

    // 0x181138dd6: xor r14, r11
    r14 = t62;

    // 0x181138dd9: imul r14, r11
    r14 = t63;

    // 0x181138ddd: mov rcx, r14
    rcx = v5465;

    // 0x181138de0: shr rcx, 0x3c
    rcx = t64;

    // 0x181138de4: mov r9, r14
    r9 = v5465;

    // 0x181138de7: shr r9, 0x20
    r9 = t65;

    // 0x181138deb: shr r9, cl
    r9 = t66;

    // 0x181138dee: imul r10, r8
    r10 = t67;

    // 0x181138df2: xor r9, r14
    r9 = t68;

    // 0x181138df5: imul r9, r11
    r9 = t69;

    // 0x181138dfd: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3137;

    // 0x181138e09: lea r15, [rsi + rdx]
    r15 = v5372;

    // 0x181138e0d: add r15, r13
    r15 = t70;

    // 0x181138e1a: sub r8, r15
    r8 = t71;

    // 0x181138e28: xor r10, r9
    r10 = t72;

    // 0x181138e46: mov r11, rdi
    r11 = v5456;

    // 0x181138e49: mov rbx, rdi
    rbx = v5456;

    // 0x181138e4c: xor r11, r10
    r11 = t73;

    // 0x181138e4f: imul r11, r10
    r11 = t74;

    // 0x181138e53: mov rcx, r11
    rcx = v5595;

    // 0x181138e56: shr rcx, 0x3c
    rcx = t75;

    // 0x181138e5a: mov r14, r11
    r14 = v5595;

    // 0x181138e5d: shr r14, 0x20
    r14 = t76;

    // 0x181138e61: shr r14, cl
    r14 = t77;

    // 0x181138e64: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4087;

    // 0x181138e68: mov rax, qword ptr [rbp - 0x98]
    rax = v4104;

    // 0x181138e7a: xor r14, r11
    r14 = t78;

    // 0x181138e7d: imul r14, r10
    r14 = t79;

    // 0x181138e81: xor r14, r9
    r14 = t80;

    // 0x181138e91: sete dil
    rdi = t81;

    // 0x181138ea3: mov r11, rbx
    r11 = v5586;

    // 0x181138ea6: xor r11, r10
    r11 = t82;

    // 0x181138ea9: imul r11, r10
    r11 = t83;

    // 0x181138ead: mov rcx, r11
    rcx = v5686;

    // 0x181138eb0: shr rcx, 0x3c
    rcx = t84;

    // 0x181138eb4: mov r14, r11
    r14 = v5686;

    // 0x181138eb7: shr r14, 0x20
    r14 = t85;

    // 0x181138ebb: shr r14, cl
    r14 = t86;

    // 0x181138ebe: xor r14, r11
    r14 = t87;

    // 0x181138ec1: imul r14, r10
    r14 = t88;

    // 0x181138ec5: xor r14, r9
    r14 = t89;

    // 0x181138ed5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4125;

    // 0x181138ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v4148;

    // 0x181138eea: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4165;

    // 0x181138eee: mov rax, qword ptr [rbp - 0xa0]
    rax = v4180;

    // 0x181138ef9: sete sil
    rsi = t90;

    // 0x181138f0b: mov r11, rbx
    r11 = v5586;

    // 0x181138f0e: xor r11, r10
    r11 = t91;

    // 0x181138f11: imul r11, r10
    r11 = t92;

    // 0x181138f15: mov rcx, r11
    rcx = v5800;

    // 0x181138f18: shr rcx, 0x3c
    rcx = t93;

    // 0x181138f1c: mov r14, r11
    r14 = v5800;

    // 0x181138f1f: shr r14, 0x20
    r14 = t94;

    // 0x181138f23: shr r14, cl
    r14 = t95;

    // 0x181138f26: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4201;

    // 0x181138f35: xor r14, r11
    r14 = t96;

    // 0x181138f38: imul r14, r10
    r14 = t97;

    // 0x181138f3c: xor r14, r9
    r14 = t98;

    // 0x181138f43: mov rcx, r14
    rcx = v5855;

    // 0x181138f46: sub rcx, r13
    rcx = t99;

    // 0x181138f49: sub rcx, qword ptr [rbp - 0x40]
    rcx = t100;

    // 0x181138f4d: sub rcx, rdx
    rcx = v5883;

    // 0x181138f50: sub rcx, r8
    rcx = v5891;

    // 0x181138f5d: add rax, rcx
    rax = t101;

    // 0x181138f60: add r15, qword ptr [rbp - 0xf8]
    r15 = t102;

    // 0x181138f67: add r15, r8
    r15 = v5917;

    // 0x181138f6a: and dil, byte ptr [rbp - 0x30]
    rdi = t103;

    // 0x181138f6e: and dil, sil
    rdi = t104;

    // 0x181138f71: movzx ecx, dil
    rcx = t105;

    // 0x181138f7c: mov rbx, rcx
    rbx = v5951;

    // 0x181138f89: add r15, rcx
    r15 = t106;

    // 0x181138f8c: add r15, rax
    r15 = v5966;

    // 0x181138f96: mov r14, qword ptr [rbp - 0x28]
    r14 = v4798;

    // 0x181138f9a: mov rcx, r14
    rcx = v5993;

    // 0x181138f9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4634;

    // 0x181138fa4: or rcx, rdi
    rcx = t107;

    // 0x181138fab: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2833;

    // 0x181138fb2: imul rcx, r10
    rcx = t108;

    // 0x181138fc0: imul rax, rcx
    rax = t109;

    // 0x181138fc4: mov r15, rcx
    r15 = v6019;

    // 0x181138fd1: imul r15, rcx
    r15 = t110;

    // 0x181138fd5: mov edx, dword ptr [rbp - 0xb8]
    rdx = t111;

    // 0x181138fdb: mov rsi, rax
    rsi = v6025;

    // 0x181138fde: sub rsi, r10
    rsi = t112;

    // 0x181138fe4: imul rcx, rdx
    rcx = t113;

    // 0x181138fe8: add rdx, rsi
    rdx = t114;

    // 0x181138feb: mov r11, qword ptr [rbp - 0x20]
    r11 = v5132;

    // 0x181138fef: imul rdx, r11
    rdx = v6061;

    // 0x181138ff3: sub rsi, rdx
    rsi = t115;

    // 0x181138ff6: add rcx, rsi
    rcx = t116;

    // 0x181138ff9: mov r13, qword ptr [rbp - 0x10]
    r13 = v5273;

    // 0x181139001: sub rsi, rcx
    rsi = v6075;

    // 0x18113900e: add r8, rsi
    r8 = t117;

    // 0x181139011: sub rax, rdx
    rax = t118;

    // 0x181139014: add r15, r10
    r15 = t119;

    // 0x181139017: add r15, rdx
    r15 = t120;

    // 0x18113901a: sub rax, rcx
    rax = v6115;

    // 0x18113901d: add r15, rcx
    r15 = v6131;

    // 0x181139020: mov r9, qword ptr [rbp - 0x18]
    r9 = v5544;

    // 0x181139028: sub rax, r8
    rax = v6139;

    // 0x18113902b: add r15, r8
    r15 = v6147;

    // 0x181139032: add r15, rax
    r15 = v6169;

    // 0x181139046: mov r15, qword ptr [rbp - 0x118]
    r15 = v4901;

    // 0x18113906c: or r10, rbx
    r10 = v6224;

    // 0x18113906f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3024;

    // 0x181139076: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2932;

    // 0x18113907d: sub rcx, rdx
    rcx = t121;

    // 0x181139080: imul rcx, r10
    rcx = v6253;

    // 0x181139084: add rcx, rdx
    rcx = t122;

    // 0x18113908e: sub rdx, rax
    rdx = t123;

    // 0x18113909b: add rsi, rdx
    rsi = t124;

    // 0x18113909e: mov rdx, rdi
    rdx = v5997;

    // 0x1811390a4: mov rcx, rbx
    rcx = v5962;

    // 0x1811390a7: mov rdi, r9
    rdi = v6155;

    // 0x1811390aa: or rcx, r9
    rcx = v6155;

    // 0x1811390b4: or rdx, r14
    rdx = t125;

    // 0x1811390b7: or rcx, rdx
    rcx = v6333;

    // 0x1811390ba: or rdx, r13
    rdx = v6333;

    // 0x1811390bd: imul rdx, rsi
    rdx = t126;

    // 0x1811390d1: sub r8, rdx
    r8 = t127;

    // 0x1811390de: add r9, r8
    r9 = t128;

    // 0x1811390e1: sub rsi, rdx
    rsi = t129;

    // 0x1811390e4: add rdx, rax
    rdx = t130;

    // 0x1811390eb: mov r14, rdi
    r14 = v6313;

    // 0x1811390ee: sub rsi, r9
    rsi = v6393;

    // 0x1811390f1: add rdx, r9
    rdx = v6401;

    // 0x1811390fe: add rax, rdx
    rax = t131;

    // 0x18113910c: add rax, rsi
    rax = v6433;

    // 0x18113911d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2887;

    // 0x181139150: imul rdx, r10
    rdx = v6485;

    // 0x181139165: mov rax, qword ptr [rbp - 0x90]
    rax = v3011;

    // 0x18113916c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2807;

    // 0x181139170: sub rax, rdx
    rax = t132;

    // 0x181139173: imul rax, r10
    rax = v6545;

    // 0x181139177: add rax, rdx
    rax = t133;

    // 0x181139181: mov rax, rdx
    rax = v6543;

    // 0x181139184: mov r8, qword ptr [rbp - 0x78]
    r8 = v2985;

    // 0x181139188: sub rax, r8
    rax = t134;

    // 0x18113918b: mov rdx, r13
    rdx = v6091;

    // 0x18113918e: or rcx, r13
    rcx = v6340;

    // 0x181139195: imul rax, rcx
    rax = t135;

    // 0x181139199: add rax, r8
    rax = t136;

    // 0x1811391a4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5999;

    // 0x1811391a8: and eax, edi
    rax = t137;

    // 0x1811391aa: and eax, 1
    rax = t138;

    // 0x1811391ad: or eax, edx
    rax = t138;

    // 0x1811391af: imul rax, r8
    rax = t139;

    // 0x1811391bd: imul rdx, rax
    rdx = t140;

    // 0x1811391c1: add rdx, r8
    rdx = t141;

    // 0x1811391c4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2833;

    // 0x1811391cb: sub rsi, r8
    rsi = t142;

    // 0x1811391d8: imul r11, rax
    r11 = t143;

    // 0x1811391dc: add rsi, r11
    rsi = t144;

    // 0x1811391e3: add rdx, rsi
    rdx = v6668;

    // 0x1811391e6: sub r11, rsi
    r11 = v6688;

    // 0x1811391ed: add r11, rdx
    r11 = v6704;

    // 0x1811391f0: mov r8, qword ptr [rbp - 0x80]
    r8 = v2998;

    // 0x1811391f4: mov rcx, r8
    rcx = v6732;

    // 0x1811391f7: mov rax, qword ptr [rbp - 0x138]
    rax = v2972;

    // 0x1811391fe: sub rcx, rax
    rcx = t145;

    // 0x181139201: imul rcx, r10
    rcx = v6738;

    // 0x181139205: add rcx, rax
    rcx = t146;

    // 0x181139216: mov rdx, r15
    rdx = v6202;

    // 0x18113923f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3037;

    // 0x181139246: mov rax, rdx
    rax = v6818;

    // 0x18113926a: or rcx, rax
    rcx = v6838;

    // 0x18113926d: or rsi, rcx
    rsi = v6861;

    // 0x181139274: mov rax, rdx
    rax = v6818;

    // 0x181139277: mov r15, rdx
    r15 = v6818;

    // 0x181139281: or rax, rcx
    rax = v6875;

    // 0x181139284: mov rdx, rax
    rdx = v6900;

    // 0x181139287: add rax, r8
    rax = v6732;

    // 0x18113928d: mov rcx, rax
    rcx = v6909;

    // 0x181139290: sub rax, rdx
    rax = v6909;

    // 0x181139296: mov r12, r15
    r12 = v6934;

    // 0x181139299: imul r12, rdi
    r12 = t147;

    // 0x18113929d: add r14, r12
    r14 = t148;

    // 0x1811392aa: mov rdx, r8
    rdx = v6732;

    // 0x1811392cd: mov rdx, rsi
    rdx = v7028;

    // 0x1811392dc: mov r9, rdx
    r9 = v7045;

    // 0x1811392f0: mov r10, rdi
    r10 = v7077;

    // 0x18113930c: mov rax, r8
    rax = v7113;

    // 0x181139330: mov rbx, rax
    rbx = v7126;

    // 0x18113933c: mov r13, rax
    r13 = v7169;

    // 0x181139385: mov rdx, rcx
    rdx = v7143;

    // 0x1811393bf: mov r9, qword ptr [rbp - 0x148]
    r9 = v2673;

    // 0x1811393c6: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5974;

    // 0x1811393d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6612;

    // 0x1811393d8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6181;

    // 0x1811393e3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6456;

    // 0x1811393ee: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6513;

    // 0x181139403: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6750;

    // 0x18113940e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6557;

    // 0x18113941e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6265;

    // 0x181139438: sub rax, r14
    rax = t149;

    // 0x18113943b: add rax, rdx
    rax = t150;

    // 0x18113943e: mov r11, qword ptr [rbp - 0x20]
    r11 = v5132;

    // 0x181139442: imul rax, r11
    rax = v7544;

    // 0x181139446: add r12, rax
    r12 = t151;

    // 0x181139449: sub r15, r12
    r15 = t152;

    // 0x18113945e: mov rdx, r15
    rdx = v7566;

    // 0x181139461: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5273;

    // 0x181139469: sub rcx, r14
    rcx = t153;

    // 0x18113946c: sub rcx, rdx
    rcx = v7588;

    // 0x18113946f: sub rcx, rax
    rcx = t154;

    // 0x18113947c: add rsi, rcx
    rsi = t155;

    // 0x18113947f: add rax, r14
    rax = t156;

    // 0x181139482: sub r15, rdx
    r15 = v7566;

    // 0x181139485: add rax, rdx
    rax = v7622;

    // 0x181139488: mov r12, qword ptr [rbp - 0x18]
    r12 = v5544;

    // 0x181139490: sub r15, rsi
    r15 = v7630;

    // 0x181139493: add rax, rsi
    rax = v7638;

    // 0x181139496: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5962;

    // 0x1811394a1: add rax, r15
    rax = v7660;

    // 0x1811394ae: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3076;

    // 0x1811394bd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3063;

    // 0x1811394ce: mov al, byte ptr [rbp - 0x58]
    rax = t157;

    // 0x1811394d1: and al, byte ptr [rbp - 0x60]
    rax = t158;

    // 0x1811394d4: and al, byte ptr [rbp - 0x30]
    rax = t159;

    // 0x1811394d7: movzx eax, al
    rax = t160;

    // 0x1811394e0: or rax, qword ptr [rbp - 0xc0]
    rax = v6224;

    // 0x1811394e7: imul rsi, rax
    rsi = v7700;

    // 0x1811394eb: imul rax, rdi
    rax = v7688;

    // 0x181139503: mov rax, qword ptr [rbp - 0x168]
    rax = v3089;

    // 0x18113950a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3708;

    // 0x181139511: sub rax, rcx
    rax = v7799;

    // 0x181139519: add rax, rcx
    rax = v7801;

    // 0x18113952d: mov rax, qword ptr [rbp - 0x140]
    rax = v4216;

    // 0x181139537: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v7838;

    // 0x181139542: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4827;

    // 0x181139546: sub rdx, rcx
    rdx = t161;

    // 0x181139553: add rax, rdx
    rax = t162;

    // 0x181139556: imul rax, qword ptr [rbp - 0x28]
    rax = t163;

    // 0x18113955b: add rax, rcx
    rax = t164;

    // 0x18113955e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5344;

    // 0x181139565: sub rdx, rax
    rdx = t165;

    // 0x181139572: add rcx, rdx
    rcx = t166;

    // 0x181139579: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2792;

    // 0x181139580: lea rdx, [rcx + r8]
    rdx = v7914;

    // 0x181139584: add rdx, rax
    rdx = t167;

    // 0x181139591: sub rsi, rdx
    rsi = t168;

    // 0x181139598: add rdx, rsi
    rdx = v7918;

    // 0x1811395a5: sub rdi, rdx
    rdi = t169;

    // 0x1811395a8: add rax, r8
    rax = t170;

    // 0x1811395ab: add rax, rcx
    rax = v7958;

    // 0x1811395ae: add rax, rsi
    rax = v7966;

    // 0x1811395bb: add rcx, rax
    rcx = t171;

    // 0x1811395c2: add rcx, rdi
    rcx = v7984;

    // 0x1811395d6: add rax, qword ptr [rbp - 0x68]
    rax = t172;

    // 0x1811395eb: add rcx, rax
    rcx = v8031;

    // 0x181139606: mov rax, qword ptr [rbp - 0x128]
    rax = v4330;

    // 0x181139629: lea rdx, [rcx + rax]
    rdx = v8080;

    // 0x18113962d: imul rdx, qword ptr [rbp - 0x38]
    rdx = t173;

    // 0x181139632: sub rcx, rdx
    rcx = t174;

    // 0x18113963f: add rsi, rcx
    rsi = t175;

    // 0x181139642: imul rsi, r11
    rsi = v8098;

    // 0x181139646: sub rcx, rsi
    rcx = t176;

    // 0x181139649: add rax, rcx
    rax = t177;

    // 0x181139650: sub rcx, rax
    rcx = v8110;

    // 0x18113965d: add rdi, rcx
    rdi = t178;

    // 0x181139668: mov rcx, r8
    rcx = v8070;

    // 0x18113966b: add rcx, qword ptr [rbp - 0x160]
    rcx = v2820;

    // 0x181139672: add rcx, rdx
    rcx = t179;

    // 0x181139675: add rcx, rsi
    rcx = t180;

    // 0x181139678: add rcx, rax
    rcx = v8170;

    // 0x18113967b: add rcx, rdi
    rcx = v8178;

    // 0x181139688: add rax, rcx
    rax = t181;

    // 0x18113968b: add rax, r10
    rax = t182;

    // 0x18113968e: mov r12, r9
    r12 = v7388;

    // 0x181139698: pop rbp
    rbp = v2057;

    // 0x1803d3b18: mov rsp, r12
    rsp = v8212;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7403;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7416;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7429;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6724;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7466;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7479;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7500;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7674;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7815;

    // 0x1803d3b28: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee7f = t190;
    *(uint8_t*)0x7fff001fee7e = t191;
    *(uint8_t*)0x7fff001fee7d = t192;
    *(uint8_t*)0x7fff001fee7c = t193;
    *(uint8_t*)0x7fff001fee7b = t194;
    *(uint8_t*)0x7fff001fee7a = t195;
    *(uint8_t*)0x7fff001fee79 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001feebf = t204;
    *(uint8_t*)0x7fff001feebe = t205;
    *(uint8_t*)0x7fff001feebd = t206;
    *(uint8_t*)0x7fff001feebc = t207;
    *(uint8_t*)0x7fff001feebb = t208;
    *(uint8_t*)0x7fff001feeba = t209;
    *(uint8_t*)0x7fff001feeb9 = t210;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t211;
    *(uint8_t*)0x7fff001feec6 = t212;
    *(uint8_t*)0x7fff001feec5 = t213;
    *(uint8_t*)0x7fff001feec4 = t214;
    *(uint8_t*)0x7fff001feec3 = t215;
    *(uint8_t*)0x7fff001feec2 = t216;
    *(uint8_t*)0x7fff001feec1 = t217;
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
    *(uint8_t*)0x7fff001feee7 = t218;
    *(uint8_t*)0x7fff001feee6 = t219;
    *(uint8_t*)0x7fff001feee5 = t220;
    *(uint8_t*)0x7fff001feee4 = t221;
    *(uint8_t*)0x7fff001feee3 = t222;
    *(uint8_t*)0x7fff001feee2 = t223;
    *(uint8_t*)0x7fff001feee1 = t224;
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
    *(uint8_t*)0x7fff001feeff = t225;
    *(uint8_t*)0x7fff001feefe = t226;
    *(uint8_t*)0x7fff001feefd = t227;
    *(uint8_t*)0x7fff001feefc = t228;
    *(uint8_t*)0x7fff001feefb = t229;
    *(uint8_t*)0x7fff001feefa = t230;
    *(uint8_t*)0x7fff001feef9 = t231;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t232;
    *(uint8_t*)0x7fff001fef0e = t233;
    *(uint8_t*)0x7fff001fef0d = t234;
    *(uint8_t*)0x7fff001fef0c = t235;
    *(uint8_t*)0x7fff001fef0b = t236;
    *(uint8_t*)0x7fff001fef0a = t237;
    *(uint8_t*)0x7fff001fef09 = t238;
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
    *(uint8_t*)0x7fff001fef37 = t239;
    *(uint8_t*)0x7fff001fef36 = t240;
    *(uint8_t*)0x7fff001fef35 = t241;
    *(uint8_t*)0x7fff001fef34 = t242;
    *(uint8_t*)0x7fff001fef33 = t243;
    *(uint8_t*)0x7fff001fef32 = t244;
    *(uint8_t*)0x7fff001fef31 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef7f = t253;
    *(uint8_t*)0x7fff001fef7e = t254;
    *(uint8_t*)0x7fff001fef7d = t255;
    *(uint8_t*)0x7fff001fef7c = t256;
    *(uint8_t*)0x7fff001fef7b = t257;
    *(uint8_t*)0x7fff001fef7a = t258;
    *(uint8_t*)0x7fff001fef79 = t259;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t260;
    *(uint8_t*)0x7fff001fefbe = t261;
    *(uint8_t*)0x7fff001fefbd = t262;
    *(uint8_t*)0x7fff001fefbc = t263;
    *(uint8_t*)0x7fff001fefbb = t264;
    *(uint8_t*)0x7fff001fefba = t265;
    *(uint8_t*)0x7fff001fefb9 = t266;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803caeb2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b8edf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b8ee02: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18113848c: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18113849b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x85;
    *(uint8_t*)0x7fff001fed3e = 0x4e;
    *(uint8_t*)0x7fff001fed3d = 0xca;
    *(uint8_t*)0x7fff001fed3c = 0x77;
    *(uint8_t*)0x7fff001fed3b = 0xbb;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xf6;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1811384ac: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t267;
    *(uint8_t*)0x7fff001fedc6 = t268;
    *(uint8_t*)0x7fff001fedc5 = t269;
    *(uint8_t*)0x7fff001fedc4 = t270;
    *(uint8_t*)0x7fff001fedc3 = t271;
    *(uint8_t*)0x7fff001fedc2 = t272;
    *(uint8_t*)0x7fff001fedc1 = t273;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1811384b5: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v2820;

    // 0x1811384c1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t274;
    *(uint8_t*)0x7fff001fed46 = t275;
    *(uint8_t*)0x7fff001fed45 = t276;
    *(uint8_t*)0x7fff001fed44 = t277;
    *(uint8_t*)0x7fff001fed43 = t278;
    *(uint8_t*)0x7fff001fed42 = t279;
    *(uint8_t*)0x7fff001fed41 = t280;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x1811384e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2b48710b16ab00ec;

    // 0x1811384ef: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2874;

    // 0x1811384fe: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2887;

    // 0x18113852a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t281;
    *(uint8_t*)0x7fff001fed6e = t282;
    *(uint8_t*)0x7fff001fed6d = t283;
    *(uint8_t*)0x7fff001fed6c = t284;
    *(uint8_t*)0x7fff001fed6b = t285;
    *(uint8_t*)0x7fff001fed6a = t286;
    *(uint8_t*)0x7fff001fed69 = t287;
    *(uint64_t*)0x7fff001fed68 = v2932;

    // 0x181138540: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v2957;

    // 0x181138557: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t295;
    *(uint8_t*)0x7fff001fecfe = t296;
    *(uint8_t*)0x7fff001fecfd = t297;
    *(uint8_t*)0x7fff001fecfc = t298;
    *(uint8_t*)0x7fff001fecfb = t299;
    *(uint8_t*)0x7fff001fecfa = t300;
    *(uint8_t*)0x7fff001fecf9 = t301;
    *(uint64_t*)0x7fff001fecf8 = v2972;

    // 0x181138566: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t302;
    *(uint8_t*)0x7fff001fedbe = t303;
    *(uint8_t*)0x7fff001fedbd = t304;
    *(uint8_t*)0x7fff001fedbc = t305;
    *(uint8_t*)0x7fff001fedbb = t306;
    *(uint8_t*)0x7fff001fedba = t307;
    *(uint8_t*)0x7fff001fedb9 = t308;
    *(uint64_t*)0x7fff001fedb8 = v2985;

    // 0x181138572: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2998;

    // 0x18113857e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t309;
    *(uint8_t*)0x7fff001feda6 = t310;
    *(uint8_t*)0x7fff001feda5 = t311;
    *(uint8_t*)0x7fff001feda4 = t312;
    *(uint8_t*)0x7fff001feda3 = t313;
    *(uint8_t*)0x7fff001feda2 = t314;
    *(uint8_t*)0x7fff001feda1 = t315;
    *(uint64_t*)0x7fff001feda0 = v3011;

    // 0x18113858d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint8_t*)0x7fff001fedab = t320;
    *(uint8_t*)0x7fff001fedaa = t321;
    *(uint8_t*)0x7fff001feda9 = t322;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x18113859c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3037;

    // 0x1811385ab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t323;
    *(uint8_t*)0x7fff001fedee = t324;
    *(uint8_t*)0x7fff001feded = t325;
    *(uint8_t*)0x7fff001fedec = t326;
    *(uint8_t*)0x7fff001fedeb = t327;
    *(uint8_t*)0x7fff001fedea = t328;
    *(uint8_t*)0x7fff001fede9 = t329;
    *(uint64_t*)0x7fff001fede8 = v3050;

    // 0x1811385b7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3063;

    // 0x1811385c6: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3076;

    // 0x1811385d5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3089;

    // 0x1811385f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7eccd37bf54c535;

    // 0x18113860b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7eccd37bf54c536;

    // 0x18113863c: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v2957;

    // 0x181138661: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t330;
    *(uint8_t*)0x7fff001fed26 = t331;
    *(uint8_t*)0x7fff001fed25 = t332;
    *(uint8_t*)0x7fff001fed24 = t333;
    *(uint8_t*)0x7fff001fed23 = t334;
    *(uint8_t*)0x7fff001fed22 = t335;
    *(uint8_t*)0x7fff001fed21 = t336;
    *(uint64_t*)0x7fff001fed20 = v2970;

    // 0x181138685: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3256;

    // 0x1811386a6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x1811386c7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3332;

    // 0x1811386e8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3370;

    // 0x181138709: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3408;

    // 0x18113872a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3446;

    // 0x181138762: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3495;

    // 0x18113878c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3543;

    // 0x1811387ad: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3581;

    // 0x1811387e8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3638;

    // 0x181138809: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3676;

    // 0x18113880d: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1811388ab: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3708;

    // 0x1811388ee: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3137;

    // 0x1811388fd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3968;

    // 0x181138909: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3985;

    // 0x181138915: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4002;

    // 0x181138921: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4019;

    // 0x18113892d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4036;

    // 0x181138939: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4053;

    // 0x181138945: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4070;

    // 0x181138954: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4087;

    // 0x181138962: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4104;

    // 0x181138971: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4125;

    // 0x18113897c: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4148;

    // 0x18113898b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4165;

    // 0x181138992: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4180;

    // 0x1811389a1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4201;

    // 0x1811389a8: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xce;
    *(uint8_t*)0x7fff001fecf6 = 0x7d;
    *(uint8_t*)0x7fff001fecf5 = 0x6b;
    *(uint8_t*)0x7fff001fecf4 = 0x18;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x19;
    *(uint8_t*)0x7fff001fecf1 = 0x30;
    *(uint64_t*)0x7fff001fecf0 = v4216;

    // 0x1811389fc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaeb7401c54d903e4;

    // 0x181138a0d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4330;

    // 0x181138b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x181138b12: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4634;

    // 0x181138b41: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t337;
    *(uint8_t*)0x7fff001fed26 = t338;
    *(uint8_t*)0x7fff001fed25 = t339;
    *(uint8_t*)0x7fff001fed24 = t340;
    *(uint8_t*)0x7fff001fed23 = t341;
    *(uint8_t*)0x7fff001fed22 = t342;
    *(uint8_t*)0x7fff001fed21 = t343;
    *(uint64_t*)0x7fff001fed20 = v4680;

    // 0x181138b4d: mov qword ptr [rsi + r15], rcx
    *(uint64_t*)0x7fff001fed20 = v4697;

    // 0x181138b5c: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t344;
    *(uint8_t*)0x7fff001fed26 = t345;
    *(uint8_t*)0x7fff001fed25 = t346;
    *(uint8_t*)0x7fff001fed24 = t347;
    *(uint8_t*)0x7fff001fed23 = t348;
    *(uint8_t*)0x7fff001fed22 = t349;
    *(uint8_t*)0x7fff001fed21 = t350;
    *(uint64_t*)0x7fff001fed20 = v4712;

    // 0x181138b64: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x181138b98: mov qword ptr [r11 + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t358;
    *(uint8_t*)0x7fff001fed26 = t359;
    *(uint8_t*)0x7fff001fed25 = t360;
    *(uint8_t*)0x7fff001fed24 = t361;
    *(uint8_t*)0x7fff001fed23 = t362;
    *(uint8_t*)0x7fff001fed22 = t363;
    *(uint8_t*)0x7fff001fed21 = t364;
    *(uint64_t*)0x7fff001fed20 = v4782;

    // 0x181138b9c: and esi, r8d
    *(bytes<0>*)<sym> = t365;

    // 0x181138b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t366;
    *(uint8_t*)0x7fff001fee0e = t367;
    *(uint8_t*)0x7fff001fee0d = t368;
    *(uint8_t*)0x7fff001fee0c = t369;
    *(uint8_t*)0x7fff001fee0b = t370;
    *(uint8_t*)0x7fff001fee0a = t371;
    *(uint8_t*)0x7fff001fee09 = t372;
    *(uint64_t*)0x7fff001fee08 = v4798;

    // 0x181138bad: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t373;
    *(uint8_t*)0x7fff001fede6 = t374;
    *(uint8_t*)0x7fff001fede5 = t375;
    *(uint8_t*)0x7fff001fede4 = t376;
    *(uint8_t*)0x7fff001fede3 = t377;
    *(uint8_t*)0x7fff001fede2 = t378;
    *(uint8_t*)0x7fff001fede1 = t379;
    *(uint64_t*)0x7fff001fede0 = v4827;

    // 0x181138bd5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x15085c0976fb3c41;

    // 0x181138be6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x15085c0976fb3c42;

    // 0x181138ca4: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x91;
    *(uint8_t*)0x7fff001fed1e = 0x66;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0xd2;
    *(uint8_t*)0x7fff001fed1a = 0x92;
    *(uint8_t*)0x7fff001fed19 = 0x13;
    *(uint64_t*)0x7fff001fed18 = v4901;

    // 0x181138cbf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5132;

    // 0x181138cd5: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t380;
    *(uint8_t*)0x7fff001fed26 = t381;
    *(uint8_t*)0x7fff001fed25 = t382;
    *(uint8_t*)0x7fff001fed24 = t383;
    *(uint8_t*)0x7fff001fed23 = t384;
    *(uint8_t*)0x7fff001fed22 = t385;
    *(uint8_t*)0x7fff001fed21 = t386;
    *(uint64_t*)0x7fff001fed20 = v5158;

    // 0x181138d13: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed20 = v5217;

    // 0x181138d2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80d4d947ed26c520;

    // 0x181138d43: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x181138d76: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x8c;
    *(uint8_t*)0x7fff001fed86 = 0x9c;
    *(uint8_t*)0x7fff001fed85 = 0x70;
    *(uint8_t*)0x7fff001fed84 = 0x54;
    *(uint8_t*)0x7fff001fed83 = 0x27;
    *(uint8_t*)0x7fff001fed82 = 0x1b;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint64_t*)0x7fff001fed80 = v5344;

    // 0x181138d86: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v5149;

    // 0x181138e20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5544;

    // 0x181138e35: cmp r10, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x181138e76: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v5626;

    // 0x181138e8e: cmp r14, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x181138ed2: cmp r14, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x181138ee5: movdqu xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0xd05173b8caf94b86;

    // 0x181138ef5: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v5770;

    // 0x181138f31: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0xbb;
    *(uint8_t*)0x7fff001fed25 = 0x74;
    *(uint8_t*)0x7fff001fed24 = 0x28;
    *(uint8_t*)0x7fff001fed23 = 0xf4;
    *(uint8_t*)0x7fff001fed22 = 0xd8;
    *(uint8_t*)0x7fff001fed21 = 0x4b;
    *(uint64_t*)0x7fff001fed20 = v5770;

    // 0x181138f3f: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v5855;

    // 0x181138f71: movzx ecx, dil
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x181138f8f: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v5974;

    // 0x181138fa7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t413;
    *(uint8_t*)0x7fff001fedfe = t414;
    *(uint8_t*)0x7fff001fedfd = t415;
    *(uint8_t*)0x7fff001fedfc = t416;
    *(uint8_t*)0x7fff001fedfb = t417;
    *(uint8_t*)0x7fff001fedfa = t418;
    *(uint8_t*)0x7fff001fedf9 = t419;
    *(uint64_t*)0x7fff001fedf8 = v5999;

    // 0x181138fd5: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t420;

    // 0x181139035: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v6181;

    // 0x181139065: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6224;

    // 0x181139087: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v6265;

    // 0x1811390ad: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6315;

    // 0x181139101: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5962;

    // 0x18113910f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v6456;

    // 0x181139157: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v6513;

    // 0x18113917a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v6557;

    // 0x181139191: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t449;
    *(uint8_t*)0x7fff001fedc6 = t450;
    *(uint8_t*)0x7fff001fedc5 = t451;
    *(uint8_t*)0x7fff001fedc4 = t452;
    *(uint8_t*)0x7fff001fedc3 = t453;
    *(uint8_t*)0x7fff001fedc2 = t454;
    *(uint8_t*)0x7fff001fedc1 = t455;
    *(uint64_t*)0x7fff001fedc0 = v6590;

    // 0x18113919c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t456;
    *(uint8_t*)0x7fff001fedee = t457;
    *(uint8_t*)0x7fff001feded = t458;
    *(uint8_t*)0x7fff001fedec = t459;
    *(uint8_t*)0x7fff001fedeb = t460;
    *(uint8_t*)0x7fff001fedea = t461;
    *(uint8_t*)0x7fff001fede9 = t462;
    *(uint64_t*)0x7fff001fede8 = v6612;

    // 0x1811391a8: and eax, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1811391aa: and eax, 1
    *(bytes<0>*)<sym> = t464;

    // 0x181139208: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t465;
    *(uint8_t*)0x7fff001fedbe = t466;
    *(uint8_t*)0x7fff001fedbd = t467;
    *(uint8_t*)0x7fff001fedbc = t468;
    *(uint8_t*)0x7fff001fedbb = t469;
    *(uint8_t*)0x7fff001fedba = t470;
    *(uint8_t*)0x7fff001fedb9 = t471;
    *(uint64_t*)0x7fff001fedb8 = v6750;

    // 0x1811392bf: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811392c8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811392fe: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x60;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0x8d;
    *(uint8_t*)0x7fff001fedb1 = 0x4c;
    *(uint64_t*)0x7fff001fedb0 = v7090;

    // 0x181139354: cmp rax, r13
    *(bytes<0>*)<sym> = 0xffffffffbff7e800;

    // 0x18113938e: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = 0xff7a4b0000000000;

    // 0x181139396: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x53f200000000000;

    // 0x1811393bc: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x638d4c00;

    // 0x1811393cd: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v7390;

    // 0x1811393d4: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t479;
    *(uint8_t*)0x7fff001fee7e = t480;
    *(uint8_t*)0x7fff001fee7d = t481;
    *(uint8_t*)0x7fff001fee7c = t482;
    *(uint8_t*)0x7fff001fee7b = t483;
    *(uint8_t*)0x7fff001fee7a = t484;
    *(uint8_t*)0x7fff001fee79 = t485;
    *(uint64_t*)0x7fff001fee78 = v7403;

    // 0x1811393df: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t486;
    *(uint8_t*)0x7fff001feebe = t487;
    *(uint8_t*)0x7fff001feebd = t488;
    *(uint8_t*)0x7fff001feebc = t489;
    *(uint8_t*)0x7fff001feebb = t490;
    *(uint8_t*)0x7fff001feeba = t491;
    *(uint8_t*)0x7fff001feeb9 = t492;
    *(uint64_t*)0x7fff001feeb8 = v7416;

    // 0x1811393e7: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t493;
    *(uint8_t*)0x7fff001feec6 = t494;
    *(uint8_t*)0x7fff001feec5 = t495;
    *(uint8_t*)0x7fff001feec4 = t496;
    *(uint8_t*)0x7fff001feec3 = t497;
    *(uint8_t*)0x7fff001feec2 = t498;
    *(uint8_t*)0x7fff001feec1 = t499;
    *(uint64_t*)0x7fff001feec0 = v7429;

    // 0x1811393f5: mov qword ptr [r9 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7442;

    // 0x1811393fc: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t500;
    *(uint8_t*)0x7fff001fef36 = t501;
    *(uint8_t*)0x7fff001fef35 = t502;
    *(uint8_t*)0x7fff001fef34 = t503;
    *(uint8_t*)0x7fff001fef33 = t504;
    *(uint8_t*)0x7fff001fef32 = t505;
    *(uint8_t*)0x7fff001fef31 = t506;
    *(uint64_t*)0x7fff001fef30 = v6724;

    // 0x181139407: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v7466;

    // 0x181139415: mov qword ptr [r9 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v7479;

    // 0x181139425: mov qword ptr [r9 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t521;
    *(uint8_t*)0x7fff001fef7e = t522;
    *(uint8_t*)0x7fff001fef7d = t523;
    *(uint8_t*)0x7fff001fef7c = t524;
    *(uint8_t*)0x7fff001fef7b = t525;
    *(uint8_t*)0x7fff001fef7a = t526;
    *(uint8_t*)0x7fff001fef79 = t527;
    *(uint64_t*)0x7fff001fef78 = v7500;

    // 0x1811394c7: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t528;
    *(uint8_t*)0x7fff001fefb6 = t529;
    *(uint8_t*)0x7fff001fefb5 = t530;
    *(uint8_t*)0x7fff001fefb4 = t531;
    *(uint8_t*)0x7fff001fefb3 = t532;
    *(uint8_t*)0x7fff001fefb2 = t533;
    *(uint8_t*)0x7fff001fefb1 = t534;
    *(uint64_t*)0x7fff001fefb0 = v7674;

    // 0x1811394d7: movzx eax, al
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x1811394f5: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7761;

    // 0x1811394fc: mov qword ptr [r9 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7769;

    // 0x18113951c: mov qword ptr [r9 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7815;

    // 0x1811395c5: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t537;
    *(uint8_t*)0x7fff001fefde = t538;
    *(uint8_t*)0x7fff001fefdd = t539;
    *(uint8_t*)0x7fff001fefdc = t540;
    *(uint8_t*)0x7fff001fefdb = t541;
    *(uint8_t*)0x7fff001fefda = t542;
    *(uint8_t*)0x7fff001fefd9 = t543;
    *(uint64_t*)0x7fff001fefd8 = v7996;

    // 0x1811395ee: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x7c;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0xa5;
    *(uint8_t*)0x7fff001fefe4 = 0xd;
    *(uint8_t*)0x7fff001fefe3 = 0xd2;
    *(uint8_t*)0x7fff001fefe2 = 0xf5;
    *(uint8_t*)0x7fff001fefe1 = 0x35;
    *(uint64_t*)0x7fff001fefe0 = v8039;

    // 0x1803d3b1b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1803d3b20;

    // 0x1803d3b28: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1803d3b2a;

    // 0xffb0492e53cb40b9: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t544;
    *(uint8_t*)0xffb0492e53cb40b9 = t544;

    // 0xffb0492e53cb40bb: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t545;
    *(uint8_t*)0xffb0492e53cb40b9 = t545;

    // 0xffb0492e53cb40bd: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t546;
    *(uint8_t*)0xffb0492e53cb40b9 = t546;

    // 0xffb0492e53cb40bf: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t547;
    *(uint8_t*)0xffb0492e53cb40b9 = t547;

    // 0xffb0492e53cb40c1: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t548;
    *(uint8_t*)0xffb0492e53cb40b9 = t548;

    // 0xffb0492e53cb40c3: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t549;
    *(uint8_t*)0xffb0492e53cb40b9 = t549;

    // 0xffb0492e53cb40c5: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t550;
    *(uint8_t*)0xffb0492e53cb40b9 = t550;

    // 0xffb0492e53cb40c7: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t551;
    *(uint8_t*)0xffb0492e53cb40b9 = t551;

    // 0xffb0492e53cb40c9: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t552;
    *(uint8_t*)0xffb0492e53cb40b9 = t552;

    // 0xffb0492e53cb40cb: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t553;
    *(uint8_t*)0xffb0492e53cb40b9 = t553;

    // 0xffb0492e53cb40cd: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t554;
    *(uint8_t*)0xffb0492e53cb40b9 = t554;

    // 0xffb0492e53cb40cf: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t555;
    *(uint8_t*)0xffb0492e53cb40b9 = t555;

    // 0xffb0492e53cb40d1: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t556;
    *(uint8_t*)0xffb0492e53cb40b9 = t556;

    // 0xffb0492e53cb40d3: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t557;
    *(uint8_t*)0xffb0492e53cb40b9 = t557;

    // 0xffb0492e53cb40d5: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t558;
    *(uint8_t*)0xffb0492e53cb40b9 = t558;

    // 0xffb0492e53cb40d7: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t559;
    *(uint8_t*)0xffb0492e53cb40b9 = t559;

    // 0xffb0492e53cb40d9: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t560;
    *(uint8_t*)0xffb0492e53cb40b9 = t560;

    // 0xffb0492e53cb40db: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t561;
    *(uint8_t*)0xffb0492e53cb40b9 = t561;

    // 0xffb0492e53cb40dd: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t562;
    *(uint8_t*)0xffb0492e53cb40b9 = t562;

    // 0xffb0492e53cb40df: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t563;
    *(uint8_t*)0xffb0492e53cb40b9 = t563;

    // 0xffb0492e53cb40e1: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t564;
    *(uint8_t*)0xffb0492e53cb40b9 = t564;

    // 0xffb0492e53cb40e3: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t565;
    *(uint8_t*)0xffb0492e53cb40b9 = t565;

    // 0xffb0492e53cb40e5: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t566;
    *(uint8_t*)0xffb0492e53cb40b9 = t566;

    // 0xffb0492e53cb40e7: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t567;
    *(uint8_t*)0xffb0492e53cb40b9 = t567;

    // 0xffb0492e53cb40e9: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t568;
    *(uint8_t*)0xffb0492e53cb40b9 = t568;

    // 0xffb0492e53cb40eb: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t569;
    *(uint8_t*)0xffb0492e53cb40b9 = t569;

    // 0xffb0492e53cb40ed: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t570;
    *(uint8_t*)0xffb0492e53cb40b9 = t570;

    // 0xffb0492e53cb40ef: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t571;
    *(uint8_t*)0xffb0492e53cb40b9 = t571;

    // 0xffb0492e53cb40f1: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t572;
    *(uint8_t*)0xffb0492e53cb40b9 = t572;

    // 0xffb0492e53cb40f3: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t573;
    *(uint8_t*)0xffb0492e53cb40b9 = t573;

    // 0xffb0492e53cb40f5: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t574;
    *(uint8_t*)0xffb0492e53cb40b9 = t574;

    // 0xffb0492e53cb40f7: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t575;
    *(uint8_t*)0xffb0492e53cb40b9 = t575;

    // 0xffb0492e53cb40f9: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t576;
    *(uint8_t*)0xffb0492e53cb40b9 = t576;

    // 0xffb0492e53cb40fb: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t577;
    *(uint8_t*)0xffb0492e53cb40b9 = t577;

    // 0xffb0492e53cb40fd: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t578;
    *(uint8_t*)0xffb0492e53cb40b9 = t578;

    // 0xffb0492e53cb40ff: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t579;
    *(uint8_t*)0xffb0492e53cb40b9 = t579;

    // 0xffb0492e53cb4101: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t580;
    *(uint8_t*)0xffb0492e53cb40b9 = t580;

    // 0xffb0492e53cb4103: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t581;
    *(uint8_t*)0xffb0492e53cb40b9 = t581;

    // 0xffb0492e53cb4105: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t582;
    *(uint8_t*)0xffb0492e53cb40b9 = t582;

    // 0xffb0492e53cb4107: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t583;
    *(uint8_t*)0xffb0492e53cb40b9 = t583;

    // 0xffb0492e53cb4109: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t584;
    *(uint8_t*)0xffb0492e53cb40b9 = t584;

    // 0xffb0492e53cb410b: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t585;
    *(uint8_t*)0xffb0492e53cb40b9 = t585;

    // 0xffb0492e53cb410d: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = t586;
    *(uint8_t*)0xffb0492e53cb40b9 = t586;
```
