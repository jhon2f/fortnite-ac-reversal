# Devirtualized pseudocode — chain bdll_1803aea98

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aea98` |
| seed | `0x8bb5cd7a14d77232` |
| insns_emulated | `3804` |
| expected_insns | `1299` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd58c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 6290 |
| stmts after lifting | 2840 |
| constant-only writes before fold | 1555 |
| constant-only writes after fold  | 1555 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 917 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd58e
```

## CSE common sub-expressions

```
    t1 = -(v3551)
    t2 = (v3576 + v3551)
    t3 = (v4761 - v4710)
    t4 = (v4763 + v4750)
    t5 = (v4771 - v4718)
    t6 = (v4783 - v4779)
    t7 = (v4799 + v4791)
    t8 = (v4817 + v4825)
    t9 = zext<?>(v4848)
   t10 = zext<?>(v4851)
   t11 = (v4859 >> 0x1b)
   t12 = concat(0x0, ((v4877 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v4885)
   t14 = (v4894 << 0x1b)
   t15 = (v4852 | v4896)
   t16 = (v4910 >> 0x36)
   t17 = concat(0x0, ((v4931 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4935)
   t19 = zext<?>(v4943)
   t20 = (v4952 & v4903)
   t21 = (v4944 << 0x36)
   t22 = (v4954 | v4961)
   t23 = -(v4975)
   t24 = -((v4759 + zext<?>(v4979)))
   t25 = (v4977 + v4383)
   t26 = (v4985 + zext<?>(v4995))
   t27 = (v5041 + v4968)
   t28 = ((v5064 + v4759) + zext<?>(v5045))
   t29 = -(v5051)
   t30 = -((v5074 + zext<?>(v5142)))
   t31 = (v5140 - v5037)
   t32 = (v5150 - (v5033 + zext<?>(v5309)))
   t33 = (v5344 + v5043)
   t34 = ((v5340 + v5066) + zext<?>(v5350))
   t35 = (v5390 ^ v5386)
   t36 = (v5392 * v5386)
   t37 = (v5403 >> 0x3c)
   t38 = (v5429 >> 0x8)
   t39 = zext<?>(v5440)
   t40 = (v5433 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t41 = (v5443 ^ v5399)
   t42 = (v5459 ^ v5457)
   t43 = (v5463 * v5457)
   t44 = (v5474 >> 0x3c)
   t45 = (v5483 >> 0x8)
   t46 = zext<?>(v5494)
   t47 = (v5487 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t48 = (v5450 * v5386)
   t49 = (v5510 ^ v5508)
   t50 = (v5512 * v5508)
   t51 = (v5523 >> 0x3c)
   t52 = (v5532 >> 0x8)
   t53 = zext<?>(v5543)
   t54 = (v5536 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t55 = (v5497 ^ v5470)
   t56 = (v5553 * v5457)
   t57 = (v5546 ^ v5519)
   t58 = (v5564 * v5508)
   t59 = (v5504 ^ v5560)
   t60 = (v5593 + v5575)
   t61 = (v5571 ^ v5560)
   t62 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
   t63 = (v5655 ^ v5642)
   t64 = (v5657 * v5642)
   t65 = (v5668 >> 0x3c)
   t66 = (v5677 >> 0x8)
   t67 = zext<?>(v5688)
   t68 = (v5681 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t69 = concat(extract<63:8>(v5670), 0x88)
   t70 = (v5691 ^ v5664)
   t71 = (v5706 * v5642)
   t72 = (v5713 ^ v5560)
   t73 = concat(0x0, ((v5739 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v5743)
   t75 = (v5755 ^ v5753)
   t76 = (v5757 * v5753)
   t77 = (v5768 >> 0x3c)
   t78 = (v5777 >> 0x8)
   t79 = zext<?>(v5788)
   t80 = (v5781 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
   t81 = (v5791 ^ v5764)
   t82 = (v5798 * v5753)
   t83 = (v5805 ^ v5560)
   t84 = zext<?>(v5816)
   t85 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5852)
   t87 = concat(extract<63:8>(v5461), 0xf8)
   t88 = zext<?>(v5892)
   t89 = zext<?>(v5948)
   t90 = zext<?>(v5980)
   t91 = (v5595 * v5981)
   t92 = (v6014 - v5999)
   t93 = zext<?>(v6112)
   t94 = zext<?>(v6219)
   t95 = zext<?>(v6326)
   t96 = (v6037 + v5999)
   t97 = (v6356 - v6363)
   t98 = (v6379 + v6371)
   t99 = (v6665 - v6478)
  t100 = zext<?>(v6714)
  t101 = zext<?>(v6717)
  t102 = zext<?>(v6720)
  t103 = (v6893 - v6667)
  t104 = (v6900 - v6705)
  t105 = (v6927 + v6908)
  t106 = (v7188 + v7190)
  t107 = (v7200 - v7192)
  t108 = (v7403 - v7190)
  t109 = (v7405 - v6705)
  t110 = (v7421 - v7223)
  t111 = (v7437 + v7429)
  t112 = (v7192 + v5160)
  t113 = (v7447 + v7223)
  t114 = (v7463 + v7455)
  t115 = zext<?>(v7524)
  t116 = zext<?>(v7532)
  t117 = (v7542 - v7540)
  t118 = zext<?>(v7585)
  t119 = zext<?>(v7615)
  t120 = zext<?>(v7623)
  t121 = (v7631 * v7544)
  t122 = (v7638 + v7540)
  t123 = (v7685 - v7678)
  t124 = (v7695 + v7687)
  t125 = (v7707 * v7697)
  t126 = (v7678 + v7709)
  t127 = (v7715 - v7722)
  t128 = (v7738 + v7730)
  t129 = (v7709 + v7750)
  t130 = (v7697 - v7754)
  t131 = (v7780 - v7722)
  t132 = (v7787 - v7750)
  t133 = (v7811 + v7803)
  t134 = (v7827 - v7722)
  t135 = (v7834 - v7750)
  t136 = (v7850 - v7821)
  t137 = (v7762 - v7858)
  t138 = (v7896 + v7888)
  t139 = (v7750 + v7722)
  t140 = (v7906 + v7858)
  t141 = (v7922 - v7940)
  t142 = (v7930 + v7940)
  t143 = (v7960 + v7952)
  t144 = (v7986 - v7988)
  t145 = (v8000 | v7705)
  t146 = (v8014 | v7558)
  t147 = (v8028 * v7990)
  t148 = zext<?>(v8039)
  t149 = concat(extract<63:8>(v8040), (((v5739 == 1) ? 0x1 : 0x0) & v5639))
  t150 = zext<?>(v8050)
  t151 = zext<?>(v8053)
  t152 = (v8035 + v7988)
  t153 = -(v7988)
  t154 = -((v7984 + zext<?>(v8093)))
  t155 = (v8120 * v8101)
  t156 = (v8054 * v8091)
  t157 = (v7988 + v8126)
  t158 = ((v8138 + v7984) + zext<?>(v8132))
  t159 = (v8168 - v8126)
  t160 = (v8178 - (v8122 + zext<?>(v8172)))
  t161 = (v8130 + v8203)
  t162 = ((v8140 + v8188) + zext<?>(v8209))
  t163 = (v8091 - v8126)
  t164 = (v8339 - (v8122 + zext<?>(v8333)))
  t165 = (v8331 - v8203)
  t166 = (v8341 - (v8188 + zext<?>(v8351)))
  t167 = extract<127:64>(zext<?>(v8371))
  t168 = (v8374 + v8369)
  t169 = (v8373 + v8207)
  t170 = ((v8378 + v8215) + zext<?>(v8388))
  t171 = -(v8584)
  t172 = -(zext<?>(v8588))
  t173 = -(v8582)
  t174 = -(zext<?>(v8619))
  t175 = (v8650 * v8629)
  t176 = (v8648 * v8617)
  t177 = -(v8675)
  t178 = -((v8652 + zext<?>(v8679)))
  t179 = (v8586 - v8658)
  t180 = (v8596 - (v8652 + zext<?>(v8695)))
  t181 = (v8717 + zext<?>(v8711))
  t182 = (v8677 - v8731)
  t183 = (v8685 - (v8727 + zext<?>(v8737)))
  t184 = (v8735 + v8673)
  t185 = ((v8743 + v8656) + zext<?>(v8753))
  t186 = (v8769 + v8693)
  t187 = ((v8796 + v8701) + zext<?>(v8790))
  t188 = (v8788 - v8731)
  t189 = (v8798 - (v8727 + zext<?>(v8808)))
  t190 = (v8814 - zext<?>(v8824))
  t191 = (v8838 + v8822)
  t192 = ((v8848 + v8830) + zext<?>(v8842))
  t193 = (v8874 - zext<?>(v8868))
  t194 = (v8866 - v8862)
  t195 = (v8876 - (v8858 + zext<?>(v8886)))
  t196 = extract<127:64>(zext<?>(v8884))
  t197 = (v8909 | v8906)
  t198 = (v8731 + v5461)
  t199 = (v8727 + zext<?>(v8922))
  t200 = (v8920 + v8658)
  t201 = ((v8928 + v8652) + zext<?>(v8949))
  t202 = (v8955 + zext<?>(v8965))
  t203 = (v8963 + v8862)
  t204 = ((v8971 + v8858) + zext<?>(v8981))
  t205 = (v8979 + v8908)
  t206 = ((v8987 + v8913) + zext<?>(v8997))
  t207 = (v9035 - v9037)
  t208 = (v9053 - v9037)
  t209 = (v9055 - v9049)
  t210 = (v9073 + v9071)
  t211 = (v9037 + v5160)
  t212 = (v9083 + v9049)
  t213 = (v9099 + v9091)
  t214 = (v9134 * v9136)
  t215 = (v9142 * v9136)
  t216 = (v9148 + v9144)
  t217 = (v9144 - v9158)
  t218 = (v9170 + v9162)
  t219 = (v9192 + v9184)
  t220 = (v9184 - v9202)
  t221 = (v9214 + v9206)
  t222 = (v9236 + v9228)
  t223 = (v9228 - v9246)
  t224 = (v9258 + v9250)
  t225 = (v9138 + v3704)
  t226 = (v9272 + v9158)
  t227 = (v9288 + v9202)
  t228 = (v9304 + v9246)
  t229 = (v9328 + v9320)
  t230 = (v9330 + v7490)
  t231 = zext<?>(v9420)
  t232 = zext<?>(v9431)
  t233 = (v9538 * v9536)
  t234 = (v9544 >> 0x20)
  t235 = (v9553 >> 0x3c)
  t236 = (v9546 >> (zext<64>(extract<7:0>(v9555)) & 0x3f))
  t237 = (v9562 ^ v9540)
  t238 = (v9569 * v9536)
  t239 = (v9576 ^ v9534)
  t240 = (v9587 * v9580)
  t241 = -(v9589)
  t242 = (v9605 * v9580)
  t243 = -(v9607)
  t244 = (v9623 * v9580)
  t245 = -(v9625)
  t246 = (v9641 * v9580)
  t247 = -(v9643)
  t248 = (v9659 * v9580)
  t249 = (v9665 ^ v9534)
  t250 = (v9667 ^ v9661)
  t251 = (v9681 * v9580)
  t252 = (v9687 - v9683)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2054)
  t296 = extract<55:48>(v2054)
  t297 = extract<47:40>(v2054)
  t298 = extract<39:32>(v2054)
  t299 = extract<31:24>(v2054)
  t300 = extract<23:16>(v2054)
  t301 = extract<15:8>(v2054)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2247)
  t310 = extract<55:48>(v2247)
  t311 = extract<47:40>(v2247)
  t312 = extract<39:32>(v2247)
  t313 = extract<31:24>(v2247)
  t314 = extract<23:16>(v2247)
  t315 = extract<15:8>(v2247)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2053)
  t324 = extract<55:48>(v2053)
  t325 = extract<47:40>(v2053)
  t326 = extract<39:32>(v2053)
  t327 = extract<31:24>(v2053)
  t328 = extract<23:16>(v2053)
  t329 = extract<15:8>(v2053)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v3580)
  t338 = extract<55:48>(v3580)
  t339 = extract<47:40>(v3580)
  t340 = extract<39:32>(v3580)
  t341 = extract<31:24>(v3580)
  t342 = extract<23:16>(v3580)
  t343 = extract<15:8>(v3580)
  t344 = extract<63:56>(v4829)
  t345 = extract<55:48>(v4829)
  t346 = extract<47:40>(v4829)
  t347 = extract<39:32>(v4829)
  t348 = extract<31:24>(v4829)
  t349 = extract<23:16>(v4829)
  t350 = extract<15:8>(v4829)
  t351 = extract<31:0>((0x10 + v4759))
  t352 = (v4848 & 0x7ffffff)
  t353 = (v4851 - 0x10)
  t354 = (extract<31:0>(v4861) + extract<31:0>(v4883))
  t355 = (v4885 & 0x7ffffff)
  t356 = (extract<31:0>(v4933) & extract<31:0>(v4883))
  t357 = (v4935 + extract<31:0>(v4912))
  t358 = extract<63:56>(v4993)
  t359 = extract<55:48>(v4993)
  t360 = extract<47:40>(v4993)
  t361 = extract<39:32>(v4993)
  t362 = extract<31:24>(v4993)
  t363 = extract<23:16>(v4993)
  t364 = extract<15:8>(v4993)
  t365 = extract<63:56>(v5012)
  t366 = extract<55:48>(v5012)
  t367 = extract<47:40>(v5012)
  t368 = extract<39:32>(v5012)
  t369 = extract<31:24>(v5012)
  t370 = extract<23:16>(v5012)
  t371 = extract<15:8>(v5012)
  t372 = extract<63:56>(v4968)
  t373 = extract<55:48>(v4968)
  t374 = extract<47:40>(v4968)
  t375 = extract<39:32>(v4968)
  t376 = extract<31:24>(v4968)
  t377 = extract<23:16>(v4968)
  t378 = extract<15:8>(v4968)
  t379 = extract<63:56>(v5173)
  t380 = extract<55:48>(v5173)
  t381 = extract<47:40>(v5173)
  t382 = extract<39:32>(v5173)
  t383 = extract<31:24>(v5173)
  t384 = extract<23:16>(v5173)
  t385 = extract<15:8>(v5173)
  t386 = extract<63:56>(v5186)
  t387 = extract<55:48>(v5186)
  t388 = extract<47:40>(v5186)
  t389 = extract<39:32>(v5186)
  t390 = extract<31:24>(v5186)
  t391 = extract<23:16>(v5186)
  t392 = extract<15:8>(v5186)
  t393 = extract<63:56>(v5199)
  t394 = extract<55:48>(v5199)
  t395 = extract<47:40>(v5199)
  t396 = extract<39:32>(v5199)
  t397 = extract<31:24>(v5199)
  t398 = extract<23:16>(v5199)
  t399 = extract<15:8>(v5199)
  t400 = extract<63:56>(v5290)
  t401 = extract<55:48>(v5290)
  t402 = extract<47:40>(v5290)
  t403 = extract<39:32>(v5290)
  t404 = extract<31:24>(v5290)
  t405 = extract<23:16>(v5290)
  t406 = extract<15:8>(v5290)
  t407 = extract<63:56>(v5348)
  t408 = extract<55:48>(v5348)
  t409 = extract<47:40>(v5348)
  t410 = extract<39:32>(v5348)
  t411 = extract<31:24>(v5348)
  t412 = extract<23:16>(v5348)
  t413 = extract<15:8>(v5348)
  t414 = extract<63:56>(v5367)
  t415 = extract<55:48>(v5367)
  t416 = extract<47:40>(v5367)
  t417 = extract<39:32>(v5367)
  t418 = extract<31:24>(v5367)
  t419 = extract<23:16>(v5367)
  t420 = extract<15:8>(v5367)
  t421 = extract<31:0>(v5405)
  t422 = extract<31:0>(v5476)
  t423 = extract<31:0>(v5525)
  t424 = extract<63:56>(v5575)
  t425 = extract<55:48>(v5575)
  t426 = extract<47:40>(v5575)
  t427 = extract<39:32>(v5575)
  t428 = extract<31:24>(v5575)
  t429 = extract<23:16>(v5575)
  t430 = extract<15:8>(v5575)
  t431 = (v5603 - v5610)
  t432 = extract<31:0>(v5633)
  t433 = extract<63:56>(v5461)
  t434 = extract<55:48>(v5461)
  t435 = extract<47:40>(v5461)
  t436 = extract<39:32>(v5461)
  t437 = extract<31:24>(v5461)
  t438 = extract<23:16>(v5461)
  t439 = extract<15:8>(v5461)
  t440 = extract<31:0>(v5670)
  t441 = (v5717 - v5724)
  t442 = extract<31:0>(v5741)
  t443 = extract<31:0>(v5770)
  t444 = (v5743 & extract<31:0>(v5633))
  t445 = extract<31:24>(v5816)
  t446 = extract<23:16>(v5816)
  t447 = extract<15:8>(v5816)
  t448 = (v5809 - v5833)
  t449 = extract<31:0>(v5850)
  t450 = extract<31:0>(v5890)
  t451 = (v5816 & v5852)
  t452 = extract<63:56>(v5981)
  t453 = extract<55:48>(v5981)
  t454 = extract<47:40>(v5981)
  t455 = extract<39:32>(v5981)
  t456 = extract<31:24>(v5980)
  t457 = extract<23:16>(v5980)
  t458 = extract<15:8>(v5980)
  t459 = extract<63:56>(v6478)
  t460 = extract<55:48>(v6478)
  t461 = extract<47:40>(v6478)
  t462 = extract<39:32>(v6478)
  t463 = extract<31:24>(v6478)
  t464 = extract<23:16>(v6478)
  t465 = extract<15:8>(v6478)
  t466 = concat(0x0, v5367)
  t467 = concat(0x0, v5348)
  t468 = concat(v5367, v5348)
  t469 = extract<7:0>(v5367)
  t470 = extract<63:56>(v6705)
  t471 = extract<55:48>(v6705)
  t472 = extract<47:40>(v6705)
  t473 = extract<39:32>(v6705)
  t474 = extract<31:24>(v6705)
  t475 = extract<23:16>(v6705)
  t476 = extract<15:8>(v6705)
  t477 = extract<63:56>(v7490)
  t478 = extract<55:48>(v7490)
  t479 = extract<47:40>(v7490)
  t480 = extract<39:32>(v7490)
  t481 = extract<31:24>(v7490)
  t482 = extract<23:16>(v7490)
  t483 = extract<15:8>(v7490)
  t484 = (0x1e & extract<31:0>(v5850))
  t485 = (v7524 & v5816)
  t486 = (v7532 | 0x1)
  t487 = (v7585 & 0x1e)
  t488 = (v7615 & 0x1)
  t489 = extract<63:56>(v7498)
  t490 = extract<55:48>(v7498)
  t491 = extract<47:40>(v7498)
  t492 = extract<39:32>(v7498)
  t493 = extract<31:24>(v7498)
  t494 = extract<23:16>(v7498)
  t495 = extract<15:8>(v7498)
  t496 = extract<63:56>(v7642)
  t497 = extract<55:48>(v7642)
  t498 = extract<47:40>(v7642)
  t499 = extract<39:32>(v7642)
  t500 = extract<31:24>(v7642)
  t501 = extract<23:16>(v7642)
  t502 = extract<15:8>(v7642)
  t503 = (((v5739 == 1) ? 0x1 : 0x0) & v5639)
  t504 = zext<?>(v8049)
  t505 = (v8050 & extract<31:0>(v5850))
  t506 = extract<63:56>(v8054)
  t507 = extract<55:48>(v8054)
  t508 = extract<47:40>(v8054)
  t509 = extract<39:32>(v8054)
  t510 = extract<31:24>(v8053)
  t511 = extract<23:16>(v8053)
  t512 = extract<15:8>(v8053)
  t513 = extract<63:56>(v8101)
  t514 = extract<55:48>(v8101)
  t515 = extract<47:40>(v8101)
  t516 = extract<39:32>(v8101)
  t517 = extract<31:24>(v8101)
  t518 = extract<23:16>(v8101)
  t519 = extract<15:8>(v8101)
  t520 = extract<63:56>(v8188)
  t521 = extract<55:48>(v8188)
  t522 = extract<47:40>(v8188)
  t523 = extract<39:32>(v8188)
  t524 = extract<31:24>(v8188)
  t525 = extract<23:16>(v8188)
  t526 = extract<15:8>(v8188)
  t527 = extract<63:56>(v7976)
  t528 = extract<55:48>(v7976)
  t529 = extract<47:40>(v7976)
  t530 = extract<39:32>(v7976)
  t531 = extract<31:24>(v7976)
  t532 = extract<23:16>(v7976)
  t533 = extract<15:8>(v7976)
  t534 = extract<63:56>(v8081)
  t535 = extract<55:48>(v8081)
  t536 = extract<47:40>(v8081)
  t537 = extract<39:32>(v8081)
  t538 = extract<31:24>(v8081)
  t539 = extract<23:16>(v8081)
  t540 = extract<15:8>(v8081)
  t541 = extract<63:56>(v8394)
  t542 = extract<55:48>(v8394)
  t543 = extract<47:40>(v8394)
  t544 = extract<39:32>(v8394)
  t545 = extract<31:24>(v8394)
  t546 = extract<23:16>(v8394)
  t547 = extract<15:8>(v8394)
  t548 = extract<63:56>(v8386)
  t549 = extract<55:48>(v8386)
  t550 = extract<47:40>(v8386)
  t551 = extract<39:32>(v8386)
  t552 = extract<31:24>(v8386)
  t553 = extract<23:16>(v8386)
  t554 = extract<15:8>(v8386)
  t555 = extract<63:56>(v8658)
  t556 = extract<55:48>(v8658)
  t557 = extract<47:40>(v8658)
  t558 = extract<39:32>(v8658)
  t559 = extract<31:24>(v8658)
  t560 = extract<23:16>(v8658)
  t561 = extract<15:8>(v8658)
  t562 = extract<63:56>(v9003)
  t563 = extract<55:48>(v9003)
  t564 = extract<47:40>(v9003)
  t565 = extract<39:32>(v9003)
  t566 = extract<31:24>(v9003)
  t567 = extract<23:16>(v9003)
  t568 = extract<15:8>(v9003)
  t569 = extract<63:56>(v8995)
  t570 = extract<55:48>(v8995)
  t571 = extract<47:40>(v8995)
  t572 = extract<39:32>(v8995)
  t573 = extract<31:24>(v8995)
  t574 = extract<23:16>(v8995)
  t575 = extract<15:8>(v8995)
  t576 = extract<63:56>(v9115)
  t577 = extract<55:48>(v9115)
  t578 = extract<47:40>(v9115)
  t579 = extract<39:32>(v9115)
  t580 = extract<31:24>(v9115)
  t581 = extract<23:16>(v9115)
  t582 = extract<15:8>(v9115)
  t583 = concat(v8414, v8415, v8416, v8417, v8418, v8419, v8420, v8421, v8425, v8426, v8427, v8428, v8429, v8430, v8431, v8432)
  t584 = concat(v9012, v9013, v9014, v9015, v9016, v9017, v9018, v9019, v9023, v9024, v9025, v9026, v9027, v9028, v9029, v9030)
  t585 = extract<63:56>(v9394)
  t586 = extract<55:48>(v9394)
  t587 = extract<47:40>(v9394)
  t588 = extract<39:32>(v9394)
  t589 = extract<31:24>(v9394)
  t590 = extract<23:16>(v9394)
  t591 = extract<15:8>(v9394)
  t592 = extract<63:56>(v9398)
  t593 = extract<55:48>(v9398)
  t594 = extract<47:40>(v9398)
  t595 = extract<39:32>(v9398)
  t596 = extract<31:24>(v9398)
  t597 = extract<23:16>(v9398)
  t598 = extract<15:8>(v9398)
  t599 = extract<63:56>(v9414)
  t600 = extract<55:48>(v9414)
  t601 = extract<47:40>(v9414)
  t602 = extract<39:32>(v9414)
  t603 = extract<31:24>(v9414)
  t604 = extract<23:16>(v9414)
  t605 = extract<15:8>(v9414)
  t606 = extract<63:56>(v9372)
  t607 = extract<55:48>(v9372)
  t608 = extract<47:40>(v9372)
  t609 = extract<39:32>(v9372)
  t610 = extract<31:24>(v9372)
  t611 = extract<23:16>(v9372)
  t612 = extract<15:8>(v9372)
  t613 = extract<63:56>(v9406)
  t614 = extract<55:48>(v9406)
  t615 = extract<47:40>(v9406)
  t616 = extract<39:32>(v9406)
  t617 = extract<31:24>(v9406)
  t618 = extract<23:16>(v9406)
  t619 = extract<15:8>(v9406)
  t620 = extract<7:0>(v9683)
  t621 = (0x2 * extract<7:0>(v9683))
  t622 = (0x3 * extract<7:0>(v9683))
  t623 = (0x4 * extract<7:0>(v9683))
  t624 = (0x5 * extract<7:0>(v9683))
  t625 = (0x6 * extract<7:0>(v9683))
  t626 = (0x7 * extract<7:0>(v9683))
  t627 = (0x8 * extract<7:0>(v9683))
  t628 = (0x9 * extract<7:0>(v9683))
  t629 = (0xa * extract<7:0>(v9683))
  t630 = (0xb * extract<7:0>(v9683))
  t631 = (0xc * extract<7:0>(v9683))
  t632 = (0xd * extract<7:0>(v9683))
  t633 = (0xe * extract<7:0>(v9683))
  t634 = (0xf * extract<7:0>(v9683))
  t635 = (0x10 * extract<7:0>(v9683))
  t636 = (0x11 * extract<7:0>(v9683))
  t637 = (0x12 * extract<7:0>(v9683))
  t638 = (0x13 * extract<7:0>(v9683))
  t639 = (0x14 * extract<7:0>(v9683))
  t640 = (0x15 * extract<7:0>(v9683))
  t641 = (0x16 * extract<7:0>(v9683))
  t642 = (0x17 * extract<7:0>(v9683))
  t643 = (0x18 * extract<7:0>(v9683))
  t644 = (0x19 * extract<7:0>(v9683))
  t645 = (0x1a * extract<7:0>(v9683))
  t646 = (0x1b * extract<7:0>(v9683))
  t647 = (0x1c * extract<7:0>(v9683))
  t648 = (0x1d * extract<7:0>(v9683))
  t649 = (0x1e * extract<7:0>(v9683))
  t650 = (0x1f * extract<7:0>(v9683))
  t651 = (0x20 * extract<7:0>(v9683))
  t652 = (0x21 * extract<7:0>(v9683))
  t653 = (0x22 * extract<7:0>(v9683))
  t654 = (0x23 * extract<7:0>(v9683))
  t655 = (0x24 * extract<7:0>(v9683))
  t656 = (0x25 * extract<7:0>(v9683))
  t657 = (0x26 * extract<7:0>(v9683))
  t658 = (0x27 * extract<7:0>(v9683))
  t659 = (0x28 * extract<7:0>(v9683))
  t660 = (0x29 * extract<7:0>(v9683))
  t661 = (0x2a * extract<7:0>(v9683))
  t662 = (0x2b * extract<7:0>(v9683))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180222293: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18126442b: mov rbp, rsp
    rbp = v2770;

    // 0x181264435: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18126443d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18126447c: mov rax, rdx
    rax = v2792;

    // 0x18126448b: mov rcx, rax
    rcx = v2858;

    // 0x18126448e: mov r14, rax
    r14 = v2858;

    // 0x1812644aa: mov rdi, rcx
    rdi = v2946;

    // 0x1812644b1: or rdx, rdi
    rdx = v2884;

    // 0x1812644b4: mov rsi, r14
    rsi = v2893;

    // 0x1812644ed: mov r11, r14
    r11 = v2893;

    // 0x1812644f0: xor r11, r10
    r11 = v3037;

    // 0x1812644f7: mov rax, r11
    rax = v3048;

    // 0x181264509: mov r9, r11
    r9 = v3048;

    // 0x181264517: or rdx, rdi
    rdx = v3030;

    // 0x181264524: mov r15, r14
    r15 = v2893;

    // 0x181264527: xor r15, rbx
    r15 = v3105;

    // 0x18126452e: mov rax, r15
    rax = v3116;

    // 0x181264535: mov rdi, r15
    rdi = v3116;

    // 0x181264543: xor r9, r11
    r9 = v3048;

    // 0x18126454a: xor rdi, r15
    rdi = v3116;

    // 0x18126455e: mov r11, r14
    r11 = v2893;

    // 0x181264561: xor r11, r10
    r11 = v3178;

    // 0x181264568: mov rax, r11
    rax = v3189;

    // 0x18126456f: mov rbx, r11
    rbx = v3189;

    // 0x18126458e: xor rbx, r11
    rbx = v3189;

    // 0x1812645ac: mov r10, rdx
    r10 = v3098;

    // 0x1812645c4: mov r15, r14
    r15 = v2893;

    // 0x1812645c7: xor r15, r11
    r15 = v3290;

    // 0x1812645ce: mov rax, r15
    rax = v3301;

    // 0x1812645d5: mov rsi, r12
    rsi = v2673;

    // 0x1812645d8: mov r12, r15
    r12 = v3301;

    // 0x1812645e6: xor r12, r15
    r12 = v3301;

    // 0x18126460e: mov rdi, rax
    rdi = v3375;

    // 0x181264618: mov r9, rcx
    r9 = v3368;

    // 0x181264622: add rdi, r10
    rdi = v3266;

    // 0x181264625: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2843;

    // 0x18126462c: imul rdi, rbx
    rdi = v3404;

    // 0x181264644: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2398;

    // 0x18126467d: imul rdx, r8
    rdx = v3498;

    // 0x1812646aa: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1812646b1: mov r15, rsi
    r15 = v3314;

    // 0x1812646bb: mov rsi, r14
    rsi = v2893;

    // 0x1812646be: sub rsi, rdi
    rsi = t1;

    // 0x1812646c1: imul rsi, r8
    rsi = v3568;

    // 0x1812646c5: add rsi, rdi
    rsi = t2;

    // 0x1812646cc: mov rdi, r14
    rdi = v2893;

    // 0x1812646d2: mov r10, rax
    r10 = v3375;

    // 0x1812646d5: sub r10, r14
    r10 = v3609;

    // 0x1812646dc: add r10, rdi
    r10 = v3601;

    // 0x1812646df: imul r10, rbx
    r10 = v3623;

    // 0x18126470a: imul rbx, r8
    rbx = v3673;

    // 0x18126470e: mov r9, r8
    r9 = v3435;

    // 0x181264721: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2234;

    // 0x18126472c: mov r10, r14
    r10 = v2893;

    // 0x181264752: imul r15, r8
    r15 = v3737;

    // 0x18126477d: imul rdx, rcx
    rdx = v3818;

    // 0x18126479a: imul rbx, rcx
    rbx = v3873;

    // 0x1812647b3: mov r13, qword ptr [rbp - 0x10]
    r13 = v2895;

    // 0x1812647bb: mov r12, r15
    r12 = v3915;

    // 0x1812647c2: or rsi, r12
    rsi = v3889;

    // 0x1812647d6: mov r10, qword ptr [rbp - 0x88]
    r10 = v2972;

    // 0x1812647f1: or rsi, r12
    rsi = v3975;

    // 0x1812647f4: mov rcx, rax
    rcx = v3375;

    // 0x181264801: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3368;

    // 0x18126480c: mov rdi, rcx
    rdi = v4012;

    // 0x181264816: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2813;

    // 0x18126481d: or r15, r9
    r15 = v3685;

    // 0x181264827: mov rcx, r9
    rcx = v4038;

    // 0x18126482d: sub rcx, rdi
    rcx = v4042;

    // 0x181264830: imul rcx, r15
    rcx = v4050;

    // 0x181264838: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2794;

    // 0x18126485b: mov rcx, r13
    rcx = v3913;

    // 0x181264869: or rdi, r12
    rdi = v4100;

    // 0x181264876: mov r13, r10
    r13 = v3956;

    // 0x181264889: or rdi, r12
    rdi = v4179;

    // 0x181264890: mov r12, rax
    r12 = v3375;

    // 0x18126489e: mov r10, r9
    r10 = v4038;

    // 0x1812648a4: sub r10, r12
    r10 = v4231;

    // 0x1812648a7: imul r10, r15
    r10 = v4239;

    // 0x1812648d7: mov r12, rcx
    r12 = v4312;

    // 0x1812648de: or rdi, r12
    rdi = v4264;

    // 0x1812648f4: mov rcx, rdi
    rcx = v4329;

    // 0x1812648fe: or rcx, r12
    rcx = v4369;

    // 0x181264912: add rax, rcx
    rax = v4413;

    // 0x181264926: mov r10, qword ptr [rbp - 0x98]
    r10 = v2843;

    // 0x18126492d: imul rax, r10
    rax = v4421;

    // 0x181264941: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3435;

    // 0x181264948: imul rdi, r8
    rdi = v4462;

    // 0x181264954: mov r15, r14
    r15 = v2893;

    // 0x181264957: lea rcx, [r14 + rax]
    rcx = v4484;

    // 0x18126497d: mov r13, qword ptr [rbp - 0x28]
    r13 = v3549;

    // 0x181264981: imul rdi, r13
    rdi = v4520;

    // 0x181264999: mov r11, r14
    r11 = v2893;

    // 0x1812649ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3704;

    // 0x1812649cc: add rax, r11
    rax = v4610;

    // 0x1812649df: imul rax, r8
    rax = v4625;

    // 0x181264a1b: imul rax, r10
    rax = v4702;

    // 0x181264a3f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3314;

    // 0x181264a46: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x181264a4e: mov r9, rdi
    r9 = v4759;

    // 0x181264a51: sub r9, r11
    r9 = t3;

    // 0x181264a54: add r9, rsi
    r9 = t4;

    // 0x181264a57: imul rcx, r8
    rcx = v4740;

    // 0x181264a5b: sub r9, rax
    r9 = t5;

    // 0x181264a5e: sub r9, rcx
    r9 = t6;

    // 0x181264a6b: add rsi, r9
    rsi = t7;

    // 0x181264a74: imul rsi, r13
    rsi = v4801;

    // 0x181264a78: add r11, rsi
    r11 = t8;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    rax = t9;

    // 0x181264a82: and eax, 0x7ffffff
    rax = t10;

    // 0x181264a87: mov rcx, rdi
    rcx = v4759;

    // 0x181264a8a: shr rcx, 0x1b
    rcx = t11;

    // 0x181264a93: setb sil
    rsi = t12;

    // 0x181264a97: add ecx, esi
    rcx = t13;

    // 0x181264a99: mov r9, rcx
    r9 = v4886;

    // 0x181264a9c: shl r9, 0x1b
    r9 = t14;

    // 0x181264aa0: or rax, r9
    rax = t15;

    // 0x181264aa3: mov r9, rdi
    r9 = v4759;

    // 0x181264aa6: shr r9, 0x36
    r9 = t16;

    // 0x181264ab3: sete r11b
    r11 = t17;

    // 0x181264ab7: and r11d, esi
    r11 = t18;

    // 0x181264aba: add r11d, r9d
    r11 = t19;

    // 0x181264ac7: and rcx, rax
    rcx = t20;

    // 0x181264aca: shl r11, 0x36
    r11 = t21;

    // 0x181264ace: or rcx, r11
    rcx = t22;

    // 0x181264ad1: mov r11, rcx
    r11 = v4968;

    // 0x181264ad4: neg r11
    r11 = t23;

    // 0x181264ad7: sbb r15, rdi
    r15 = t24;

    // 0x181264ada: add r11, qword ptr [rbp - 0x120]
    r11 = t25;

    // 0x181264ae8: adc r15, 0
    r15 = t26;

    // 0x181264af0: mov rsi, r15
    rsi = v5012;

    // 0x181264af3: imul rsi, r10
    rsi = v5031;

    // 0x181264af7: imul r11, r10
    r11 = v4993;

    // 0x181264afb: mov rax, r11
    rax = v5037;

    // 0x181264afe: add rax, rcx
    rax = t27;

    // 0x181264b01: mov r8, rcx
    r8 = v4968;

    // 0x181264b0b: mov rcx, rsi
    rcx = v5033;

    // 0x181264b0e: adc rcx, rdi
    rcx = t28;

    // 0x181264b11: mov r9, rdi
    r9 = v4759;

    // 0x181264b21: mov r10, rdx
    r10 = v4073;

    // 0x181264b50: sub r15, r8
    r15 = t29;

    // 0x181264b53: mov r13, r14
    r13 = v5121;

    // 0x181264b56: sbb r13, r9
    r13 = t30;

    // 0x181264b59: mov rdi, r12
    rdi = v4757;

    // 0x181264b5c: mov r12, qword ptr [r12]
    r12 = v2710;

    // 0x181264b67: mov r8, qword ptr [rdi + 0x78]
    r8 = v2048;

    // 0x181264b6f: mov r8, qword ptr [rdi + 0x80]
    r8 = v2049;

    // 0x181264b7d: mov r8, qword ptr [rdi + 0x120]
    r8 = v2058;

    // 0x181264bdc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3580;

    // 0x181264be0: mov r8, qword ptr [rbp - 0x38]
    r8 = v3799;

    // 0x181264be4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3837;

    // 0x181264bec: sub r15, r11
    r15 = t31;

    // 0x181264bef: sbb r13, rsi
    r13 = t32;

    // 0x181264bf2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3778;

    // 0x181264bf9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3854;

    // 0x181264c04: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3549;

    // 0x181264c08: imul r13, rdx
    r13 = v5315;

    // 0x181264c0c: imul r15, rdx
    r15 = v5307;

    // 0x181264c10: add r15, rax
    r15 = t33;

    // 0x181264c17: adc r13, rcx
    r13 = t34;

    // 0x181264c28: mov rdi, r9
    rdi = v5074;

    // 0x181264c2b: mov rax, r9
    rax = v5074;

    // 0x181264c2e: xor rax, r12
    rax = t35;

    // 0x181264c31: imul rax, r12
    rax = t36;

    // 0x181264c35: mov rsi, rax
    rsi = v5399;

    // 0x181264c38: shr rsi, 0x3c
    rsi = t37;

    // 0x181264c45: mov r8, rax
    r8 = v5399;

    // 0x181264c4a: shr r8, cl
    r8 = t38;

    // 0x181264c4d: mov ecx, esi
    rcx = t39;

    // 0x181264c4f: shr r8, cl
    r8 = t40;

    // 0x181264c52: xor r8, rax
    r8 = t41;

    // 0x181264c5f: mov r11, rdi
    r11 = v5388;

    // 0x181264c62: mov r14, rdi
    r14 = v5388;

    // 0x181264c65: xor r11, r9
    r11 = t42;

    // 0x181264c68: imul r11, r9
    r11 = t43;

    // 0x181264c6c: mov rsi, r11
    rsi = v5470;

    // 0x181264c6f: shr rsi, 0x3c
    rsi = t44;

    // 0x181264c73: mov rdx, r11
    rdx = v5470;

    // 0x181264c78: shr rdx, cl
    rdx = t45;

    // 0x181264c7b: mov ecx, esi
    rcx = t46;

    // 0x181264c7d: shr rdx, cl
    rdx = t47;

    // 0x181264c80: imul r8, r12
    r8 = t48;

    // 0x181264c8e: mov rax, rdi
    rax = v5388;

    // 0x181264c91: xor rax, r12
    rax = t49;

    // 0x181264c94: imul rax, r12
    rax = t50;

    // 0x181264c98: mov rdi, rax
    rdi = v5519;

    // 0x181264c9b: shr rdi, 0x3c
    rdi = t51;

    // 0x181264c9f: mov rsi, rax
    rsi = v5519;

    // 0x181264ca4: shr rsi, cl
    rsi = t52;

    // 0x181264ca7: mov ecx, edi
    rcx = t53;

    // 0x181264ca9: shr rsi, cl
    rsi = t54;

    // 0x181264cac: xor rdx, r11
    rdx = t55;

    // 0x181264caf: imul rdx, r9
    rdx = t56;

    // 0x181264cb3: xor rsi, rax
    rsi = t57;

    // 0x181264cb6: imul rsi, r12
    rsi = t58;

    // 0x181264cba: xor r8, rdx
    r8 = t59;

    // 0x181264cce: add r15, r8
    r15 = t60;

    // 0x181264cd1: xor rsi, rdx
    rsi = t61;

    // 0x181264ce3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3982;

    // 0x181264cea: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4012;

    // 0x181264cf1: lea rdi, [rsi + rcx]
    rdi = v5627;

    // 0x181264cf5: sete al
    rax = t62;

    // 0x181264d0c: mov r11, r14
    r11 = v5461;

    // 0x181264d0f: xor r11, r8
    r11 = t63;

    // 0x181264d12: imul r11, r8
    r11 = t64;

    // 0x181264d16: mov rsi, r11
    rsi = v5664;

    // 0x181264d19: shr rsi, 0x3c
    rsi = t65;

    // 0x181264d1d: mov r12, r11
    r12 = v5664;

    // 0x181264d22: shr r12, cl
    r12 = t66;

    // 0x181264d25: mov ecx, esi
    rcx = t67;

    // 0x181264d27: shr r12, cl
    r12 = t68;

    // 0x181264d2a: mov rcx, qword ptr [rbp - 8]
    rcx = v4058;

    // 0x181264d2e: mov sil, byte ptr [rbp - 0x80]
    rsi = t69;

    // 0x181264d36: xor r12, r11
    r12 = t70;

    // 0x181264d39: imul r12, r8
    r12 = t71;

    // 0x181264d3d: xor r12, rdx
    r12 = t72;

    // 0x181264d4f: sete sil
    rsi = t73;

    // 0x181264d53: mov r9d, esi
    r9 = t74;

    // 0x181264d66: mov r8, r14
    r8 = v5461;

    // 0x181264d69: xor r8, rdi
    r8 = t75;

    // 0x181264d6c: imul r8, rdi
    r8 = t76;

    // 0x181264d70: mov rsi, r8
    rsi = v5764;

    // 0x181264d73: shr rsi, 0x3c
    rsi = t77;

    // 0x181264d77: mov r11, r8
    r11 = v5764;

    // 0x181264d7c: shr r11, cl
    r11 = t78;

    // 0x181264d7f: mov ecx, esi
    rcx = t79;

    // 0x181264d81: shr r11, cl
    r11 = t80;

    // 0x181264d84: xor r11, r8
    r11 = t81;

    // 0x181264d87: imul r11, rdi
    r11 = t82;

    // 0x181264d8b: xor r11, rdx
    r11 = t83;

    // 0x181264d8e: and r9d, eax
    r9 = t84;

    // 0x181264d91: mov r12d, r9d
    r12 = t84;

    // 0x181264daa: sete al
    rax = t85;

    // 0x181264dad: mov r9d, eax
    r9 = t86;

    // 0x181264dbd: mov r13, qword ptr [rbp - 0x118]
    r13 = v2893;

    // 0x181264dc4: mov rdi, r13
    rdi = v5864;

    // 0x181264dc7: xor rdi, rdx
    rdi = v5862;

    // 0x181264dce: mov rsi, rdi
    rsi = v5875;

    // 0x181264dd5: mov r11, rdi
    r11 = v5875;

    // 0x181264dd8: mov r14b, byte ptr [rbp - 0x20]
    r14 = t87;

    // 0x181264ddc: mov ecx, r14d
    rcx = t88;

    // 0x181264de7: xor r11, rdi
    r11 = v5875;

    // 0x181264df8: mov r8, r13
    r8 = v5864;

    // 0x181264dfb: xor r8, rdi
    r8 = v5922;

    // 0x181264e02: mov rsi, r8
    rsi = v5933;

    // 0x181264e09: mov rdx, r8
    rdx = v5933;

    // 0x181264e0c: mov ecx, r14d
    rcx = t89;

    // 0x181264e17: xor rdx, r8
    rdx = v5933;

    // 0x181264e1e: mov eax, r12d
    rax = t84;

    // 0x181264e21: and eax, r9d
    rax = t90;

    // 0x181264e28: imul r15, rax
    r15 = t91;

    // 0x181264e2c: mov r9, qword ptr [rbp - 0x98]
    r9 = v2843;

    // 0x181264e43: sub rdi, r15
    rdi = t92;

    // 0x181264e4d: imul rdi, rax
    rdi = v6016;

    // 0x181264e63: mov rax, qword ptr [rbp - 0x50]
    rax = v4186;

    // 0x181264e67: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4214;

    // 0x181264e6b: lea r8, [rcx + rax]
    r8 = v6065;

    // 0x181264e73: mov rax, rsi
    rax = v6071;

    // 0x181264e84: mov rbx, r13
    rbx = v5864;

    // 0x181264e87: xor rbx, r11
    rbx = v6086;

    // 0x181264e8e: mov rsi, rbx
    rsi = v6097;

    // 0x181264e95: mov r12, rbx
    r12 = v6097;

    // 0x181264e98: mov ecx, r14d
    rcx = t93;

    // 0x181264ea3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4247;

    // 0x181264eae: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4501;

    // 0x181264eb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4655;

    // 0x181264ebc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4530;

    // 0x181264ec7: xor r12, rbx
    r12 = v6097;

    // 0x181264ef3: mov r10, r13
    r10 = v5864;

    // 0x181264ef6: xor r10, r8
    r10 = v6193;

    // 0x181264efd: mov rsi, r10
    rsi = v6204;

    // 0x181264f04: mov r11, r10
    r11 = v6204;

    // 0x181264f07: mov ecx, r14d
    rcx = t94;

    // 0x181264f49: mov r10, r13
    r10 = v5864;

    // 0x181264f4c: xor r10, r8
    r10 = v6300;

    // 0x181264f53: mov rsi, r10
    rsi = v6311;

    // 0x181264f5a: mov r12, r10
    r12 = v6311;

    // 0x181264f5d: mov ecx, r14d
    rcx = t95;

    // 0x181264f68: xor r12, r10
    r12 = v6311;

    // 0x181264f72: add rdi, r15
    rdi = t96;

    // 0x181264f75: sub r12, rdi
    r12 = t97;

    // 0x181264f82: add rcx, r12
    rcx = t98;

    // 0x181264f93: mov r11, rcx
    r11 = v6409;

    // 0x181264fa0: mov r10, r13
    r10 = v5864;

    // 0x181264fa3: xor r10, r8
    r10 = v6415;

    // 0x181264faa: mov rsi, r10
    rsi = v6426;

    // 0x181264fb1: mov r9, qword ptr [rbp - 0x90]
    r9 = v2794;

    // 0x181264fc1: mov rax, r10
    rax = v6426;

    // 0x181264fce: add r11, rdi
    r11 = v6363;

    // 0x181264fdb: mov r12, r13
    r12 = v5864;

    // 0x181264fde: xor r12, rbx
    r12 = v6486;

    // 0x181264fe5: mov rsi, r12
    rsi = v6497;

    // 0x181264fec: mov rdi, r12
    rdi = v6497;

    // 0x181265014: mov r10, r13
    r10 = v5864;

    // 0x181265017: xor r10, r8
    r10 = v6559;

    // 0x18126501e: mov rsi, r10
    rsi = v6570;

    // 0x181265025: mov rbx, r10
    rbx = v6570;

    // 0x181265056: mov rax, r9
    rax = v6439;

    // 0x181265066: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3435;

    // 0x18126507a: mov r12, r11
    r12 = v6478;

    // 0x181265084: sub r9, r11
    r9 = t99;

    // 0x18126508f: imul r9, r8
    r9 = v6680;

    // 0x181265093: mov r11, r9
    r11 = v6701;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    zmm0 = t100;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    zmm1 = t101;

    // 0x1812650a3: movlhps xmm1, xmm0
    zmm1 = t102;

    // 0x1812650b3: mov r9, r13
    r9 = v5864;

    // 0x1812650b6: xor r9, r8
    r9 = v6725;

    // 0x1812650bd: mov rsi, r9
    rsi = v6736;

    // 0x1812650c4: mov r10, r9
    r10 = v6736;

    // 0x1812650db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4829;

    // 0x181265103: mov r15, rsi
    r15 = v6834;

    // 0x181265110: mov r9, r13
    r9 = v5864;

    // 0x181265113: xor r9, r8
    r9 = v6838;

    // 0x18126511a: mov rsi, r9
    rsi = v6849;

    // 0x181265121: mov r10, r9
    r10 = v6849;

    // 0x18126512b: shr r10, cl
    r10 = v6866;

    // 0x181265138: sub r10, r12
    r10 = t103;

    // 0x18126513b: sub r10, r11
    r10 = t104;

    // 0x18126514f: add r9, r10
    r9 = t105;

    // 0x181265158: mov r12, r15
    r12 = v6939;

    // 0x181265169: mov r8, r13
    r8 = v5864;

    // 0x18126516c: xor r8, rdi
    r8 = v6959;

    // 0x181265173: mov rsi, r8
    rsi = v6970;

    // 0x181265182: mov r15, r8
    r15 = v6970;

    // 0x1812651a0: mov r8, r13
    r8 = v5864;

    // 0x1812651a3: xor r8, rdi
    r8 = v7031;

    // 0x1812651aa: mov rsi, r8
    rsi = v7042;

    // 0x1812651b1: mov r10, r8
    r10 = v7042;

    // 0x1812651bb: shr r10, cl
    r10 = v7059;

    // 0x1812651df: mov r10, r13
    r10 = v5864;

    // 0x1812651e2: xor r10, rdi
    r10 = v7102;

    // 0x1812651e9: mov rsi, r10
    rsi = v7113;

    // 0x1812651f0: mov rbx, r10
    rbx = v7113;

    // 0x181265218: mov r14, qword ptr [rbp - 0x28]
    r14 = v3549;

    // 0x181265221: lea rdi, [r11 + r9]
    rdi = v6705;

    // 0x181265225: mov r11, qword ptr [rbp - 0x138]
    r11 = v6478;

    // 0x18126522c: add rdi, r11
    rdi = t106;

    // 0x181265239: sub r12, rdi
    r12 = t107;

    // 0x181265243: imul r12, rax
    r12 = v7202;

    // 0x181265258: mov rbx, r13
    rbx = v5864;

    // 0x18126525b: mov rax, r13
    rax = v5864;

    // 0x18126525e: xor rbx, r10
    rbx = v7236;

    // 0x181265265: mov rsi, rbx
    rsi = v7249;

    // 0x18126526c: mov r13, rbx
    r13 = v7249;

    // 0x1812652a2: mov rbx, rsi
    rbx = v7323;

    // 0x1812652af: xor rax, r8
    rax = v7332;

    // 0x1812652b6: mov rsi, rax
    rsi = v7341;

    // 0x1812652bd: mov r10, rax
    r10 = v7341;

    // 0x1812652d8: mov rcx, r10
    rcx = v7385;

    // 0x1812652db: sub rcx, r11
    rcx = t108;

    // 0x1812652de: sub rcx, qword ptr [rbp - 0x130]
    rcx = t109;

    // 0x1812652e5: sub rcx, r9
    rcx = v7413;

    // 0x1812652e8: sub rcx, r12
    rcx = t110;

    // 0x1812652f5: add rax, rcx
    rax = t111;

    // 0x1812652f8: add rdi, qword ptr [rbp - 0x88]
    rdi = t112;

    // 0x1812652ff: add rdi, r12
    rdi = t113;

    // 0x18126530c: add rcx, rdi
    rcx = t114;

    // 0x18126530f: mov r9, rbx
    r9 = v7330;

    // 0x18126531a: add rcx, rax
    rcx = v7465;

    // 0x18126531d: mov rdi, rcx
    rdi = v7490;

    // 0x18126532c: mov rax, qword ptr [rbp - 0xf8]
    rax = v2813;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    rax = t115;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    rax = t116;

    // 0x181265342: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5199;

    // 0x181265349: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5173;

    // 0x18126534d: sub rsi, rdx
    rsi = t117;

    // 0x181265350: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6939;

    // 0x181265354: mov rcx, rbx
    rcx = v7552;

    // 0x181265357: mov r11, qword ptr [rbp - 0x70]
    r11 = v6688;

    // 0x18126535b: or rcx, r11
    rcx = v7556;

    // 0x181265362: mov r8, qword ptr [rbp - 0x48]
    r8 = v6391;

    // 0x181265366: or eax, r8d
    rax = t116;

    // 0x181265369: or eax, ecx
    rax = t118;

    // 0x18126537e: and eax, ecx
    rax = t119;

    // 0x181265380: and eax, 1
    rax = t120;

    // 0x181265383: or eax, r9d
    rax = t120;

    // 0x181265386: imul rax, rsi
    rax = t121;

    // 0x18126538a: add rax, rdx
    rax = t122;

    // 0x18126538d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3314;

    // 0x1812653a5: mov r14, qword ptr [rbp - 0x90]
    r14 = v2794;

    // 0x1812653af: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5186;

    // 0x1812653b6: sub rdx, rcx
    rdx = t123;

    // 0x1812653c3: add rax, rdx
    rax = t124;

    // 0x1812653c6: mov r15, qword ptr [rbp - 0x78]
    r15 = v5981;

    // 0x1812653ca: mov rsi, r15
    rsi = v7705;

    // 0x1812653cd: imul rsi, rax
    rsi = t125;

    // 0x1812653de: add rcx, rsi
    rcx = t126;

    // 0x1812653e1: sub rdi, rcx
    rdi = t127;

    // 0x1812653ee: add rdx, rdi
    rdx = t128;

    // 0x1812653f1: mov r10, qword ptr [rbp - 0x80]
    r10 = v6024;

    // 0x1812653f5: imul rdx, r10
    rdx = v7740;

    // 0x1812653f9: add rsi, rdx
    rsi = t129;

    // 0x1812653fc: sub rax, rsi
    rax = t130;

    // 0x1812653ff: mov rsi, rax
    rsi = v7762;

    // 0x181265406: mov r13, r8
    r13 = v7576;

    // 0x181265416: sub rdi, rcx
    rdi = t131;

    // 0x181265419: sub rdi, rdx
    rdi = t132;

    // 0x18126541c: sub rdi, rsi
    rdi = v7795;

    // 0x181265429: add r8, rdi
    r8 = t133;

    // 0x18126542c: imul r8, r11
    r8 = v7813;

    // 0x18126543d: sub rdi, rcx
    rdi = t134;

    // 0x181265440: sub rdi, rdx
    rdi = t135;

    // 0x181265443: sub rdi, rsi
    rdi = v7842;

    // 0x181265446: add rsi, r8
    rsi = v7821;

    // 0x181265449: sub rdi, r8
    rdi = t136;

    // 0x18126544c: sub rax, rsi
    rax = t137;

    // 0x18126544f: mov r8, rax
    r8 = v7874;

    // 0x181265456: sub rdi, r8
    rdi = v7866;

    // 0x181265463: add r11, rdi
    r11 = t138;

    // 0x181265466: add rdx, rcx
    rdx = t139;

    // 0x181265469: add rdx, rsi
    rdx = t140;

    // 0x18126546c: sub rax, r8
    rax = v7874;

    // 0x18126546f: add rdx, r8
    rdx = v7914;

    // 0x181265472: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7210;

    // 0x181265476: imul r11, rdi
    r11 = v7898;

    // 0x18126547a: sub rax, r11
    rax = t141;

    // 0x18126547d: add rdx, r11
    rdx = t142;

    // 0x18126548a: add rsi, rdx
    rsi = t143;

    // 0x18126548d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7330;

    // 0x181265495: add rsi, rax
    rsi = v7962;

    // 0x181265498: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5461;

    // 0x18126549c: mov rax, rbx
    rax = v7984;

    // 0x18126549f: mov r11, qword ptr [rbp - 0x150]
    r11 = v4968;

    // 0x1812654a6: sub rax, r11
    rax = t144;

    // 0x1812654a9: mov rcx, r10
    rcx = v7748;

    // 0x1812654af: or rcx, r15
    rcx = t145;

    // 0x1812654b2: or rcx, rdx
    rcx = v8007;

    // 0x1812654b5: or rcx, qword ptr [rbp - 0x18]
    rcx = t146;

    // 0x1812654b9: or rcx, r13
    rcx = v8021;

    // 0x1812654bc: imul rcx, rax
    rcx = t147;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    rax = t148;

    // 0x1812654c6: and al, byte ptr [rbp - 0xc0]
    rax = t149;

    // 0x1812654cc: movzx r8d, al
    r8 = t150;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    r8 = t151;

    // 0x1812654df: add rcx, r11
    rcx = t152;

    // 0x1812654e2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5225;

    // 0x1812654e9: sub rdi, r11
    rdi = t153;

    // 0x1812654ec: mov rax, qword ptr [rbp - 0x60]
    rax = v5212;

    // 0x1812654f0: sbb rax, rbx
    rax = t154;

    // 0x1812654f7: mov r9, r8
    r9 = v8054;

    // 0x1812654fa: imul r9, rax
    r9 = t155;

    // 0x1812654fe: imul r8, rdi
    r8 = t156;

    // 0x181265502: add r11, r8
    r11 = t157;

    // 0x181265505: mov r10, r9
    r10 = v8122;

    // 0x181265508: adc r10, rbx
    r10 = t158;

    // 0x181265512: mov rax, qword ptr [rbp - 0x98]
    rax = v2843;

    // 0x18126551f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v4993;

    // 0x181265526: sub rbx, r8
    rbx = t159;

    // 0x181265529: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5012;

    // 0x18126552d: sbb rdx, r9
    rdx = t160;

    // 0x181265530: imul rdx, r14
    rdx = v8180;

    // 0x181265538: imul rbx, r14
    rbx = v8170;

    // 0x18126553c: add r11, rbx
    r11 = t161;

    // 0x18126553f: adc r10, rdx
    r10 = t162;

    // 0x181265542: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3314;

    // 0x181265550: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3549;

    // 0x181265572: mov rax, qword ptr [rbp - 0x50]
    rax = v6071;

    // 0x181265586: mov rsi, r12
    rsi = v8245;

    // 0x181265589: or rsi, rax
    rsi = v8315;

    // 0x18126558f: sub rdi, r8
    rdi = t163;

    // 0x181265592: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8101;

    // 0x181265596: sbb rdx, r9
    rdx = t164;

    // 0x181265599: sub rdi, rbx
    rdi = t165;

    // 0x18126559c: sbb rdx, qword ptr [rbp - 0x68]
    rdx = t166;

    // 0x1812655a0: imul rdx, rsi
    rdx = v8357;

    // 0x1812655a4: mov rbx, rdx
    rbx = v8365;

    // 0x1812655a7: mov rax, rdi
    rax = v8349;

    // 0x1812655aa: mul rsi
    rax = v8371;
    rdx = t167;

    // 0x1812655ad: add rdx, rbx
    rdx = t168;

    // 0x1812655b0: add rax, r11
    rax = t169;

    // 0x1812655b3: adc rdx, r10
    rdx = t170;

    // 0x1812655cb: mov r10, r13
    r10 = v8223;

    // 0x1812655ce: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5251;

    // 0x1812655e6: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5238;

    // 0x181265600: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7602;

    // 0x18126560b: mov rax, qword ptr [rbp - 0x20]
    rax = v7330;

    // 0x18126560f: or r8, rax
    r8 = v8486;

    // 0x18126561a: add r8, qword ptr [rbp - 0x188]
    r8 = v5100;

    // 0x181265628: mov rsi, rdx
    rsi = v8511;

    // 0x18126562b: or r15, qword ptr [rbp - 0xf8]
    r15 = v2813;

    // 0x181265632: or r15, qword ptr [rbp - 0x40]
    r15 = v7210;

    // 0x181265636: or r15, rax
    r15 = v8528;

    // 0x181265639: or r15, qword ptr [rbp - 0x18]
    r15 = v8535;

    // 0x18126563d: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2893;

    // 0x181265644: mov rax, rbx
    rax = v8549;

    // 0x181265647: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4383;

    // 0x181265651: or r15, qword ptr [rbp - 0x48]
    r15 = v8542;

    // 0x181265655: imul r15, rax
    r15 = v8555;

    // 0x18126565c: mov rax, qword ptr [rbp - 0x58]
    rax = v5461;

    // 0x181265660: mov r13, rax
    r13 = v8582;

    // 0x181265663: neg r13
    r13 = t171;

    // 0x18126566b: sbb rdx, rdx
    rdx = t172;

    // 0x181265675: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5277;

    // 0x18126567c: sub rdi, rax
    rdi = t173;

    // 0x181265684: mov rax, qword ptr [rbp - 0xd0]
    rax = v5264;

    // 0x18126568b: sbb rax, rsi
    rax = t174;

    // 0x181265695: mov r8, qword ptr [rbp - 8]
    r8 = v8054;

    // 0x181265699: mov r11, r8
    r11 = v8648;

    // 0x18126569c: imul r11, rax
    r11 = t175;

    // 0x1812656a0: mov rcx, rax
    rcx = v8629;

    // 0x1812656a3: imul r8, rdi
    r8 = t176;

    // 0x1812656ab: mov r9, rdi
    r9 = v8617;

    // 0x1812656ae: mov rax, r8
    rax = v8658;

    // 0x1812656b1: neg rax
    rax = t177;

    // 0x1812656b4: sbb rsi, r11
    rsi = t178;

    // 0x1812656b7: sub r13, r8
    r13 = t179;

    // 0x1812656ba: sbb rdx, r11
    rdx = t180;

    // 0x1812656bd: add rbx, r13
    rbx = v8693;

    // 0x1812656c0: mov rdi, rdx
    rdi = v8701;

    // 0x1812656c3: adc rdi, 0
    rdi = t181;

    // 0x1812656c7: imul rdi, r14
    rdi = v8719;

    // 0x1812656cb: imul rbx, r14
    rbx = v8709;

    // 0x1812656cf: sub rax, rbx
    rax = t182;

    // 0x1812656d2: sbb rsi, rdi
    rsi = t183;

    // 0x1812656d5: add rax, r9
    rax = t184;

    // 0x1812656d8: adc rsi, rcx
    rsi = t185;

    // 0x1812656ec: mov rcx, rsi
    rcx = v8759;

    // 0x1812656ef: mov r14, qword ptr [rbp - 0x50]
    r14 = v8272;

    // 0x1812656fb: add r9, r13
    r9 = t186;

    // 0x181265708: adc r13, rdx
    r13 = t187;

    // 0x18126570b: sub r9, rbx
    r9 = t188;

    // 0x18126570e: sbb r13, rdi
    r13 = t189;

    // 0x181265711: sub r9, r14
    r9 = v8806;

    // 0x181265714: sbb r13, rcx
    r13 = t190;

    // 0x181265721: add r8, r9
    r8 = t191;

    // 0x18126572e: adc r9, r13
    r9 = t192;

    // 0x181265731: imul r9, r12
    r9 = v8850;

    // 0x181265735: imul r8, r12
    r8 = v8840;

    // 0x181265739: sub rax, r14
    rax = v8751;

    // 0x18126573c: mov rdx, rsi
    rdx = v8759;

    // 0x18126573f: sbb rdx, rcx
    rdx = t193;

    // 0x181265742: sub rax, r8
    rax = t194;

    // 0x181265745: sbb rdx, r9
    rdx = t195;

    // 0x181265748: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8297;

    // 0x18126574c: imul rdx, rsi
    rdx = v8892;

    // 0x181265750: mov r12, rdx
    r12 = v8902;

    // 0x181265753: mul rsi
    rax = v8884;
    rdx = t196;

    // 0x181265756: or rdx, r12
    rdx = t197;

    // 0x181265759: add rbx, qword ptr [rbp - 0x58]
    rbx = t198;

    // 0x18126575d: adc rdi, 0
    rdi = t199;

    // 0x181265768: add rbx, qword ptr [rbp - 8]
    rbx = t200;

    // 0x18126576c: adc rdi, r11
    rdi = t201;

    // 0x18126576f: add rbx, r14
    rbx = v8947;

    // 0x181265772: adc rdi, rcx
    rdi = t202;

    // 0x181265775: add rbx, r8
    rbx = t203;

    // 0x181265778: adc rdi, r9
    rdi = t204;

    // 0x18126577b: add rbx, rax
    rbx = t205;

    // 0x18126577e: adc rdi, rdx
    rdi = t206;

    // 0x18126578f: mov r12, r10
    r12 = v8435;

    // 0x18126579c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5575;

    // 0x1812657a3: sub rax, rdx
    rax = t207;

    // 0x1812657a6: mov r8, qword ptr [rbp - 0x70]
    r8 = v6688;

    // 0x1812657aa: imul rax, r8
    rax = v9039;

    // 0x1812657ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7385;

    // 0x1812657b2: sub rcx, rdx
    rcx = t208;

    // 0x1812657b5: sub rcx, rax
    rcx = t209;

    // 0x1812657b8: mov rsi, rcx
    rsi = v9063;

    // 0x1812657c5: add rcx, rsi
    rcx = t210;

    // 0x1812657c8: add rdx, qword ptr [rbp - 0x88]
    rdx = t211;

    // 0x1812657cf: add rdx, rax
    rdx = t212;

    // 0x1812657dc: add rax, rdx
    rax = t213;

    // 0x1812657df: mov r11, qword ptr [rbp - 0x20]
    r11 = v7330;

    // 0x1812657e7: add rax, rcx
    rax = v9101;

    // 0x1812657fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5981;

    // 0x1812657ff: imul rax, rcx
    rax = t214;

    // 0x18126580d: imul rdx, rcx
    rdx = t215;

    // 0x18126581b: add rcx, rdx
    rcx = t216;

    // 0x18126581e: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9150;

    // 0x181265823: sub rdx, rcx
    rdx = t217;

    // 0x181265830: add rsi, rdx
    rsi = t218;

    // 0x181265838: sub rdx, rsi
    rdx = v9162;

    // 0x181265845: add rdi, rdx
    rdi = t219;

    // 0x181265848: imul rdi, r8
    rdi = v9194;

    // 0x18126584c: sub rdx, rdi
    rdx = t220;

    // 0x181265859: add r8, rdx
    r8 = t221;

    // 0x181265861: sub rdx, r8
    rdx = v9206;

    // 0x18126586e: add r9, rdx
    r9 = t222;

    // 0x181265871: imul r9, qword ptr [rbp - 0x40]
    r9 = v9238;

    // 0x181265876: sub rdx, r9
    rdx = t223;

    // 0x181265883: add r10, rdx
    r10 = t224;

    // 0x18126588a: add rax, qword ptr [rbp - 0x128]
    rax = t225;

    // 0x181265891: add rax, rcx
    rax = t226;

    // 0x181265894: add rax, rsi
    rax = v9280;

    // 0x181265897: add rax, rdi
    rax = t227;

    // 0x18126589a: add rax, r8
    rax = v9296;

    // 0x18126589d: add rax, r9
    rax = t228;

    // 0x1812658a0: add rax, r10
    rax = v9312;

    // 0x1812658ad: add rcx, rax
    rcx = t229;

    // 0x1812658b0: add rcx, qword ptr [rbp - 0x38]
    rcx = t230;

    // 0x1812658bb: pop rbp
    rbp = v2057;

    // 0x1803f8c1f: mov rsp, r12
    rsp = v9033;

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
    rcx = v7642;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7976;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8081;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    zmm1 = t231;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8574;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t232;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9388;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9386;

    // 0x180185aad: mov rdx, rcx
    rdx = v9386;

    // 0x180185ab0: imul rdx, rax
    rdx = t233;

    // 0x180185ab4: mov r15, rdx
    r15 = v9540;

    // 0x180185ab7: shr r15, 0x20
    r15 = t234;

    // 0x180185abb: mov rcx, rdx
    rcx = v9540;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t235;

    // 0x180185ac2: shr r15, cl
    r15 = t236;

    // 0x180185ac5: xor r15, rdx
    r15 = t237;

    // 0x180185ac8: imul r15, rax
    r15 = t238;

    // 0x180185acc: xor r15, rbx
    r15 = t239;

    // 0x180185ad9: imul rax, r15
    rax = t240;

    // 0x180185ae4: neg rax
    rax = t241;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t242;

    // 0x180185b00: neg rax
    rax = t243;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t244;

    // 0x180185b1c: neg rax
    rax = t245;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t246;

    // 0x180185b38: neg rax
    rax = t247;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t248;

    // 0x180185b57: xor r8, rbx
    r8 = t249;

    // 0x180185b5a: xor r8, rax
    r8 = t250;

    // 0x180185b67: imul rax, r15
    rax = t251;

    // 0x180185b72: sub r9, rax
    r9 = t252;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee7f = t260;
    *(uint8_t*)0x7fff001fee7e = t261;
    *(uint8_t*)0x7fff001fee7d = t262;
    *(uint8_t*)0x7fff001fee7c = t263;
    *(uint8_t*)0x7fff001fee7b = t264;
    *(uint8_t*)0x7fff001fee7a = t265;
    *(uint8_t*)0x7fff001fee79 = t266;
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
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint8_t*)0x7fff001feebf = t274;
    *(uint8_t*)0x7fff001feebe = t275;
    *(uint8_t*)0x7fff001feebd = t276;
    *(uint8_t*)0x7fff001feebc = t277;
    *(uint8_t*)0x7fff001feebb = t278;
    *(uint8_t*)0x7fff001feeba = t279;
    *(uint8_t*)0x7fff001feeb9 = t280;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t281;
    *(uint8_t*)0x7fff001feec6 = t282;
    *(uint8_t*)0x7fff001feec5 = t283;
    *(uint8_t*)0x7fff001feec4 = t284;
    *(uint8_t*)0x7fff001feec3 = t285;
    *(uint8_t*)0x7fff001feec2 = t286;
    *(uint8_t*)0x7fff001feec1 = t287;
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
    *(uint8_t*)0x7fff001feee7 = t288;
    *(uint8_t*)0x7fff001feee6 = t289;
    *(uint8_t*)0x7fff001feee5 = t290;
    *(uint8_t*)0x7fff001feee4 = t291;
    *(uint8_t*)0x7fff001feee3 = t292;
    *(uint8_t*)0x7fff001feee2 = t293;
    *(uint8_t*)0x7fff001feee1 = t294;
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
    *(uint8_t*)0x7fff001feeff = t295;
    *(uint8_t*)0x7fff001feefe = t296;
    *(uint8_t*)0x7fff001feefd = t297;
    *(uint8_t*)0x7fff001feefc = t298;
    *(uint8_t*)0x7fff001feefb = t299;
    *(uint8_t*)0x7fff001feefa = t300;
    *(uint8_t*)0x7fff001feef9 = t301;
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
    *(uint8_t*)0x7fff001fef0f = t302;
    *(uint8_t*)0x7fff001fef0e = t303;
    *(uint8_t*)0x7fff001fef0d = t304;
    *(uint8_t*)0x7fff001fef0c = t305;
    *(uint8_t*)0x7fff001fef0b = t306;
    *(uint8_t*)0x7fff001fef0a = t307;
    *(uint8_t*)0x7fff001fef09 = t308;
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
    *(uint8_t*)0x7fff001fef37 = t309;
    *(uint8_t*)0x7fff001fef36 = t310;
    *(uint8_t*)0x7fff001fef35 = t311;
    *(uint8_t*)0x7fff001fef34 = t312;
    *(uint8_t*)0x7fff001fef33 = t313;
    *(uint8_t*)0x7fff001fef32 = t314;
    *(uint8_t*)0x7fff001fef31 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef7f = t323;
    *(uint8_t*)0x7fff001fef7e = t324;
    *(uint8_t*)0x7fff001fef7d = t325;
    *(uint8_t*)0x7fff001fef7c = t326;
    *(uint8_t*)0x7fff001fef7b = t327;
    *(uint8_t*)0x7fff001fef7a = t328;
    *(uint8_t*)0x7fff001fef79 = t329;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t330;
    *(uint8_t*)0x7fff001fefbe = t331;
    *(uint8_t*)0x7fff001fefbd = t332;
    *(uint8_t*)0x7fff001fefbc = t333;
    *(uint8_t*)0x7fff001fefbb = t334;
    *(uint8_t*)0x7fff001fefba = t335;
    *(uint8_t*)0x7fff001fefb9 = t336;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803aeaaf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1802222a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1802222b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18126442a: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181264451: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4aa5a56e76bc645f;

    // 0x181264457: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2813;

    // 0x18126446a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4aa5a56e76bc6460;

    // 0x181264470: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2843;

    // 0x181264483: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181264497: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x18126449d: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812644a2: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812644bb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2972;

    // 0x1812644c4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812645fa: cmp r12, rax
    *(bytes<0>*)<sym> = 0x375e658e77439190;

    // 0x18126461b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3368;

    // 0x18126463d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x4470bf069694de36;

    // 0x18126464b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x181264669: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3452;

    // 0x18126468e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x6b09a77724a27bb;

    // 0x1812646a4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x6b09a77724a27bc;

    // 0x1812646b4: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3314;

    // 0x1812646c8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v3580;

    // 0x1812646ed: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xdb;
    *(uint8_t*)0x7fff001feda6 = 0x14;
    *(uint8_t*)0x7fff001feda5 = 0x95;
    *(uint8_t*)0x7fff001feda4 = 0x99;
    *(uint8_t*)0x7fff001feda3 = 0xd3;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x181264725: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3704;

    // 0x181264756: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3435;

    // 0x181264760: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3778;

    // 0x181264772: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3799;

    // 0x181264779: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3549;

    // 0x181264781: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3837;

    // 0x181264790: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x11;
    *(uint8_t*)0x7fff001fed8e = 0xe2;
    *(uint8_t*)0x7fff001fed8d = 0xf5;
    *(uint8_t*)0x7fff001fed8c = 0x9f;
    *(uint64_t*)0x7fff001fed88 = v3854;

    // 0x1812647ac: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647c8: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647fa: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3982;

    // 0x18126480f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4012;

    // 0x181264834: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4058;

    // 0x181264855: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18126486f: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126488c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4186;

    // 0x18126489a: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4214;

    // 0x1812648ab: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4247;

    // 0x1812648c6: mov dword ptr [rbp - 0x40], r10d
    *(uint32_t*)0x7fff001fedf0 = 0x2afb1368;

    // 0x1812648cd: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812648e4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181264901: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4383;

    // 0x181264973: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0xa4;
    *(uint8_t*)0x7fff001fed7d = 0xb7;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0xc6;
    *(uint8_t*)0x7fff001fed79 = 0xf5;
    *(uint64_t*)0x7fff001fed78 = v4501;

    // 0x181264985: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x92;
    *(uint8_t*)0x7fff001fed96 = 0x5b;
    *(uint8_t*)0x7fff001fed95 = 0xc8;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0xa7;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0xf7;
    *(uint64_t*)0x7fff001fed90 = v4530;

    // 0x18126499c: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2893;

    // 0x1812649a7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812649e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4655;

    // 0x181264a7b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
    *(uint64_t*)0x7fff001fee20 = v4829;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t351;

    // 0x181264a82: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t352;

    // 0x181264a90: cmp eax, 0x10
    *(bytes<0>*)<sym> = t353;

    // 0x181264a97: add ecx, esi
    *(bytes<0>*)<sym> = t354;

    // 0x181264aad: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t355;

    // 0x181264ab7: and r11d, esi
    *(bytes<0>*)<sym> = t356;

    // 0x181264aba: add r11d, r9d
    *(bytes<0>*)<sym> = t357;

    // 0x181264ae1: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t358;
    *(uint8_t*)0x7fff001fecd6 = t359;
    *(uint8_t*)0x7fff001fecd5 = t360;
    *(uint8_t*)0x7fff001fecd4 = t361;
    *(uint8_t*)0x7fff001fecd3 = t362;
    *(uint8_t*)0x7fff001fecd2 = t363;
    *(uint8_t*)0x7fff001fecd1 = t364;
    *(uint64_t*)0x7fff001fecd0 = v4993;

    // 0x181264aec: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t365;
    *(uint8_t*)0x7fff001fedce = t366;
    *(uint8_t*)0x7fff001fedcd = t367;
    *(uint8_t*)0x7fff001fedcc = t368;
    *(uint8_t*)0x7fff001fedcb = t369;
    *(uint8_t*)0x7fff001fedca = t370;
    *(uint8_t*)0x7fff001fedc9 = t371;
    *(uint64_t*)0x7fff001fedc8 = v5012;

    // 0x181264b04: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t372;
    *(uint8_t*)0x7fff001fece6 = t373;
    *(uint8_t*)0x7fff001fece5 = t374;
    *(uint8_t*)0x7fff001fece4 = t375;
    *(uint8_t*)0x7fff001fece3 = t376;
    *(uint8_t*)0x7fff001fece2 = t377;
    *(uint8_t*)0x7fff001fece1 = t378;
    *(uint64_t*)0x7fff001fece0 = v4968;

    // 0x181264b24: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x8c;
    *(uint8_t*)0x7fff001fecbe = 0xf0;
    *(uint8_t*)0x7fff001fecbd = 0x94;
    *(uint8_t*)0x7fff001fecbc = 0x69;
    *(uint8_t*)0x7fff001fecbb = 0xfc;
    *(uint8_t*)0x7fff001fecba = 0x41;
    *(uint8_t*)0x7fff001fecb9 = 0xca;
    *(uint64_t*)0x7fff001fecb8 = v5078;

    // 0x181264b38: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5100;

    // 0x181264b49: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5121;

    // 0x181264b60: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x22;
    *(uint8_t*)0x7fff001fedae = 0x15;
    *(uint8_t*)0x7fff001fedad = 0x37;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0x7a;
    *(uint8_t*)0x7fff001fedaa = 0xd;
    *(uint8_t*)0x7fff001feda9 = 0x7f;
    *(uint64_t*)0x7fff001feda8 = v5160;

    // 0x181264b6b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t379;
    *(uint8_t*)0x7fff001fee1e = t380;
    *(uint8_t*)0x7fff001fee1d = t381;
    *(uint8_t*)0x7fff001fee1c = t382;
    *(uint8_t*)0x7fff001fee1b = t383;
    *(uint8_t*)0x7fff001fee1a = t384;
    *(uint8_t*)0x7fff001fee19 = t385;
    *(uint64_t*)0x7fff001fee18 = v5173;

    // 0x181264b76: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t386;
    *(uint8_t*)0x7fff001fecee = t387;
    *(uint8_t*)0x7fff001feced = t388;
    *(uint8_t*)0x7fff001fecec = t389;
    *(uint8_t*)0x7fff001feceb = t390;
    *(uint8_t*)0x7fff001fecea = t391;
    *(uint8_t*)0x7fff001fece9 = t392;
    *(uint64_t*)0x7fff001fece8 = v5186;

    // 0x181264b84: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t393;
    *(uint8_t*)0x7fff001fecf6 = t394;
    *(uint8_t*)0x7fff001fecf5 = t395;
    *(uint8_t*)0x7fff001fecf4 = t396;
    *(uint8_t*)0x7fff001fecf3 = t397;
    *(uint8_t*)0x7fff001fecf2 = t398;
    *(uint8_t*)0x7fff001fecf1 = t399;
    *(uint64_t*)0x7fff001fecf0 = v5199;

    // 0x181264b92: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v5212;

    // 0x181264b9d: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5225;

    // 0x181264bab: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5238;

    // 0x181264bb9: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5251;

    // 0x181264bc7: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5264;

    // 0x181264bd5: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5277;

    // 0x181264be8: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001fed27 = t400;
    *(uint8_t*)0x7fff001fed26 = t401;
    *(uint8_t*)0x7fff001fed25 = t402;
    *(uint8_t*)0x7fff001fed24 = t403;
    *(uint8_t*)0x7fff001fed23 = t404;
    *(uint8_t*)0x7fff001fed22 = t405;
    *(uint8_t*)0x7fff001fed21 = t406;
    *(uint64_t*)0x7fff001fed20 = v5290;

    // 0x181264c00: mov qword ptr [rbx + rsi], rdx
    *(uint64_t*)0x7fff001fed20 = v5323;

    // 0x181264c13: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t407;
    *(uint8_t*)0x7fff001fedfe = t408;
    *(uint8_t*)0x7fff001fedfd = t409;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint8_t*)0x7fff001fedfb = t411;
    *(uint8_t*)0x7fff001fedfa = t412;
    *(uint8_t*)0x7fff001fedf9 = t413;
    *(uint64_t*)0x7fff001fedf8 = v5348;

    // 0x181264c1a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v5367;

    // 0x181264c4d: mov ecx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x181264c7b: mov ecx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x181264ca7: mov ecx, edi
    *(bytes<0>*)<sym> = t423;

    // 0x181264cbd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v5575;

    // 0x181264ce0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x181264cf8: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t432;

    // 0x181264d08: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v5461;

    // 0x181264d25: mov ecx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x181264d4c: cmp r12, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x181264d53: mov r9d, esi
    *(bytes<0>*)<sym> = t442;

    // 0x181264d56: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t442;

    // 0x181264d7f: mov ecx, esi
    *(bytes<0>*)<sym> = t443;

    // 0x181264d8e: and r9d, eax
    *(bytes<0>*)<sym> = t444;

    // 0x181264d94: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint32_t*)0x7fff001fed88 = v5816;

    // 0x181264da7: cmp r11, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x181264dad: mov r9d, eax
    *(bytes<0>*)<sym> = t449;

    // 0x181264db0: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t449;

    // 0x181264ddc: mov ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x181264e0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x181264e21: and eax, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x181264e24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v5981;

    // 0x181264e49: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6024;

    // 0x181264e60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb3c08b9ec926cf0;

    // 0x181264e76: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6071;

    // 0x181264e98: mov ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x181264eaa: mov dword ptr [rcx + r8], esi
    *(uint32_t*)0x7fff001fed20 = 0x2afb1368;

    // 0x181264ec3: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3;
    *(uint64_t*)0x7fff001fed20 = v6144;

    // 0x181264edb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xac1ca95133fc5245;

    // 0x181264f07: mov ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x181264f30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7b598535bbb26697;

    // 0x181264f39: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181264f5d: mov ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x181264f8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6391;

    // 0x18126507d: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t459;
    *(uint8_t*)0x7fff001fecfe = t460;
    *(uint8_t*)0x7fff001fecfd = t461;
    *(uint8_t*)0x7fff001fecfc = t462;
    *(uint8_t*)0x7fff001fecfb = t463;
    *(uint8_t*)0x7fff001fecfa = t464;
    *(uint8_t*)0x7fff001fecf9 = t465;
    *(uint64_t*)0x7fff001fecf8 = v6478;

    // 0x18126508b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6688;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t466;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t467;

    // 0x1812650a3: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t468;

    // 0x1812650df: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x6f = t414;
    *(uint8_t*)0x6e = t415;
    *(uint8_t*)0x6d = t416;
    *(uint8_t*)0x6c = t417;
    *(uint8_t*)0x6b = t418;
    *(uint8_t*)0x6a = t419;
    *(uint8_t*)0x69 = t420;
    *(uint8_t*)0x68 = t469;
    *(uint8_t*)0x67 = t407;
    *(uint8_t*)0x66 = t408;
    *(uint8_t*)0x65 = t409;
    *(uint8_t*)0x64 = t410;
    *(uint8_t*)0x63 = t411;
    *(uint8_t*)0x62 = t412;
    *(uint8_t*)0x61 = t413;
    *(uint128_t*)0x60 = v6720;

    // 0x1812650fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bfffb4fdbe183b5;

    // 0x18126513e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t470;
    *(uint8_t*)0x7fff001fed06 = t471;
    *(uint8_t*)0x7fff001fed05 = t472;
    *(uint8_t*)0x7fff001fed04 = t473;
    *(uint8_t*)0x7fff001fed03 = t474;
    *(uint8_t*)0x7fff001fed02 = t475;
    *(uint8_t*)0x7fff001fed01 = t476;
    *(uint64_t*)0x7fff001fed00 = v6705;

    // 0x18126515b: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6939;

    // 0x18126523f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7210;

    // 0x181265290: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3c53f04627f7f465;

    // 0x1812652d4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0x55;
    *(uint8_t*)0x7fff001fee04 = 0x95;
    *(uint8_t*)0x7fff001fee03 = 0xec;
    *(uint8_t*)0x7fff001fee02 = 0x48;
    *(uint8_t*)0x7fff001fee01 = 0x3c;
    *(uint64_t*)0x7fff001fee00 = v7385;

    // 0x181265312: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7330;

    // 0x181265320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t477;
    *(uint8_t*)0x7fff001fedfe = t478;
    *(uint8_t*)0x7fff001fedfd = t479;
    *(uint8_t*)0x7fff001fedfc = t480;
    *(uint8_t*)0x7fff001fedfb = t481;
    *(uint8_t*)0x7fff001fedfa = t482;
    *(uint8_t*)0x7fff001fedf9 = t483;
    *(uint64_t*)0x7fff001fedf8 = v7490;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t484;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t485;

    // 0x18126535e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7558;

    // 0x181265369: or eax, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x181265377: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7602;

    // 0x18126537e: and eax, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x181265380: and eax, 1
    *(bytes<0>*)<sym> = t488;

    // 0x181265394: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v7498;

    // 0x181265397: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t496;
    *(uint8_t*)0x7fff001feebe = t497;
    *(uint8_t*)0x7fff001feebd = t498;
    *(uint8_t*)0x7fff001feebc = t499;
    *(uint8_t*)0x7fff001feebb = t500;
    *(uint8_t*)0x7fff001feeba = t501;
    *(uint8_t*)0x7fff001feeb9 = t502;
    *(uint64_t*)0x7fff001feeb8 = v7642;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t442;

    // 0x1812654cc: movzx r8d, al
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t505;

    // 0x1812654d4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t506;
    *(uint8_t*)0x7fff001fee2e = t507;
    *(uint8_t*)0x7fff001fee2d = t508;
    *(uint8_t*)0x7fff001fee2c = t509;
    *(uint8_t*)0x7fff001fee2b = t510;
    *(uint8_t*)0x7fff001fee2a = t511;
    *(uint8_t*)0x7fff001fee29 = t512;
    *(uint64_t*)0x7fff001fee28 = v8054;

    // 0x1812654f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v8101;

    // 0x181265534: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t520;
    *(uint8_t*)0x7fff001fedce = t521;
    *(uint8_t*)0x7fff001fedcd = t522;
    *(uint8_t*)0x7fff001fedcc = t523;
    *(uint8_t*)0x7fff001fedcb = t524;
    *(uint8_t*)0x7fff001fedca = t525;
    *(uint8_t*)0x7fff001fedc9 = t526;
    *(uint64_t*)0x7fff001fedc8 = v8188;

    // 0x181265549: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v7976;

    // 0x181265578: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8272;

    // 0x181265582: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8297;

    // 0x1812655b6: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t534;
    *(uint8_t*)0x7fff001feefe = t535;
    *(uint8_t*)0x7fff001feefd = t536;
    *(uint8_t*)0x7fff001feefc = t537;
    *(uint8_t*)0x7fff001feefb = t538;
    *(uint8_t*)0x7fff001feefa = t539;
    *(uint8_t*)0x7fff001feef9 = t540;
    *(uint64_t*)0x7fff001feef8 = v8081;

    // 0x1812655bd: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t541;
    *(uint8_t*)0x7fff001fef8e = t542;
    *(uint8_t*)0x7fff001fef8d = t543;
    *(uint8_t*)0x7fff001fef8c = t544;
    *(uint8_t*)0x7fff001fef8b = t545;
    *(uint8_t*)0x7fff001fef8a = t546;
    *(uint8_t*)0x7fff001fef89 = t547;
    *(uint64_t*)0x7fff001fef88 = v8394;

    // 0x1812655c4: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t548;
    *(uint8_t*)0x7fff001fef86 = t549;
    *(uint8_t*)0x7fff001fef85 = t550;
    *(uint8_t*)0x7fff001fef84 = t551;
    *(uint8_t*)0x7fff001fef83 = t552;
    *(uint8_t*)0x7fff001fef82 = t553;
    *(uint8_t*)0x7fff001fef81 = t554;
    *(uint64_t*)0x7fff001fef80 = v8386;

    // 0x18126566e: mov qword ptr [r10 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v8519;

    // 0x18126568e: mov qword ptr [r10 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8503;

    // 0x1812656a7: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t555;
    *(uint8_t*)0x7fff001fee2e = t556;
    *(uint8_t*)0x7fff001fee2d = t557;
    *(uint8_t*)0x7fff001fee2c = t558;
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint64_t*)0x7fff001fee28 = v8658;

    // 0x181265761: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8574;

    // 0x181265781: mov qword ptr [r10 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t562;
    *(uint8_t*)0x7fff001fefce = t563;
    *(uint8_t*)0x7fff001fefcd = t564;
    *(uint8_t*)0x7fff001fefcc = t565;
    *(uint8_t*)0x7fff001fefcb = t566;
    *(uint8_t*)0x7fff001fefca = t567;
    *(uint8_t*)0x7fff001fefc9 = t568;
    *(uint64_t*)0x7fff001fefc8 = v9003;

    // 0x181265788: mov qword ptr [r10 + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = t569;
    *(uint8_t*)0x7fff001fefc6 = t570;
    *(uint8_t*)0x7fff001fefc5 = t571;
    *(uint8_t*)0x7fff001fefc4 = t572;
    *(uint8_t*)0x7fff001fefc3 = t573;
    *(uint8_t*)0x7fff001fefc2 = t574;
    *(uint8_t*)0x7fff001fefc1 = t575;
    *(uint64_t*)0x7fff001fefc0 = v8995;

    // 0x1812657ea: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v9115;

    // 0x1803f8c22: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f8c27;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t583;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t584;

    // 0x1803f8c2f: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f8c34;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t585;
    *(uint8_t*)0x7fff001feff6 = t586;
    *(uint8_t*)0x7fff001feff5 = t587;
    *(uint8_t*)0x7fff001feff4 = t588;
    *(uint8_t*)0x7fff001feff3 = t589;
    *(uint8_t*)0x7fff001feff2 = t590;
    *(uint8_t*)0x7fff001feff1 = t591;
    *(uint64_t*)0x7fff001feff0 = v9394;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t592;
    *(uint8_t*)0x7fff001fefee = t593;
    *(uint8_t*)0x7fff001fefed = t594;
    *(uint8_t*)0x7fff001fefec = t595;
    *(uint8_t*)0x7fff001fefeb = t596;
    *(uint8_t*)0x7fff001fefea = t597;
    *(uint8_t*)0x7fff001fefe9 = t598;
    *(uint64_t*)0x7fff001fefe8 = v9398;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9408;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint8_t*)0x7fff001fefdb = t603;
    *(uint8_t*)0x7fff001fefda = t604;
    *(uint8_t*)0x7fff001fefd9 = t605;
    *(uint64_t*)0x7fff001fefd8 = v9414;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t606;
    *(uint8_t*)0x7fff001fefd6 = t607;
    *(uint8_t*)0x7fff001fefd5 = t608;
    *(uint8_t*)0x7fff001fefd4 = t609;
    *(uint8_t*)0x7fff001fefd3 = t610;
    *(uint8_t*)0x7fff001fefd2 = t611;
    *(uint8_t*)0x7fff001fefd1 = t612;
    *(uint64_t*)0x7fff001fefd0 = v9372;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t613;
    *(uint8_t*)0x7fff001fefce = t614;
    *(uint8_t*)0x7fff001fefcd = t615;
    *(uint8_t*)0x7fff001fefcc = t616;
    *(uint8_t*)0x7fff001fefcb = t617;
    *(uint8_t*)0x7fff001fefca = t618;
    *(uint8_t*)0x7fff001fefc9 = t619;
    *(uint64_t*)0x7fff001fefc8 = v9406;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;
```
