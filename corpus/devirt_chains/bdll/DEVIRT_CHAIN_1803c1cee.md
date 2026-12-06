# Devirtualized pseudocode — chain bdll_1803c1cee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1cee` |
| seed | `0x2f15aa0bec08c580` |
| insns_emulated | `4000` |
| expected_insns | `1299` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd714` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 6681 |
| stmts after lifting | 2839 |
| constant-only writes before fold | 1602 |
| constant-only writes after fold  | 1602 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 956 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd716
```

## CSE common sub-expressions

```
    t1 = -(v3551)
    t2 = (v4761 - v4710)
    t3 = (v4763 + v4750)
    t4 = (v4771 - v4718)
    t5 = (v4799 + v4791)
    t6 = zext<?>(v4848)
    t7 = zext<?>(v4851)
    t8 = (v4859 >> 0x1b)
    t9 = concat(0x0, ((v4877 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v4885)
   t11 = (v4894 << 0x1b)
   t12 = (v4852 | v4896)
   t13 = (v4910 >> 0x36)
   t14 = concat(0x0, ((v4931 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v4935)
   t16 = zext<?>(v4943)
   t17 = (v4952 & v4903)
   t18 = (v4944 << 0x36)
   t19 = (v4954 | v4961)
   t20 = -(v4975)
   t21 = -((v4759 + zext<?>(v4979)))
   t22 = (v4977 + v4383)
   t23 = (v4985 + zext<?>(v4995))
   t24 = (v5041 + v4968)
   t25 = ((v5064 + v4759) + zext<?>(v5045))
   t26 = (v5100 - v5051)
   t27 = -((v5074 + zext<?>(v5142)))
   t28 = (v5140 - v5037)
   t29 = (v5150 - (v5033 + zext<?>(v5309)))
   t30 = (v5066 + zext<?>(v5350))
   t31 = (v5390 ^ v5386)
   t32 = (v5392 * v5386)
   t33 = (v5403 >> 0x3c)
   t34 = zext<?>(v5440)
   t35 = (v5433 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t36 = (v5443 ^ v5399)
   t37 = (v5459 ^ v5457)
   t38 = (v5463 * v5457)
   t39 = (v5474 >> 0x3c)
   t40 = zext<?>(v5494)
   t41 = (v5487 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t42 = (v5450 * v5386)
   t43 = (v5510 ^ v5508)
   t44 = (v5512 * v5508)
   t45 = (v5523 >> 0x3c)
   t46 = zext<?>(v5543)
   t47 = (v5536 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t48 = (v5497 ^ v5470)
   t49 = (v5553 * v5457)
   t50 = (v5546 ^ v5519)
   t51 = (v5564 * v5508)
   t52 = (v5504 ^ v5560)
   t53 = (v5593 + v5575)
   t54 = (v5571 ^ v5560)
   t55 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
   t56 = (v5655 ^ v5642)
   t57 = (v5657 * v5642)
   t58 = (v5668 >> 0x3c)
   t59 = zext<?>(v5688)
   t60 = (v5681 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t61 = concat(extract<63:8>(v5670), 0x0)
   t62 = (v5691 ^ v5664)
   t63 = (v5706 * v5642)
   t64 = (v5713 ^ v5560)
   t65 = concat(0x0, ((v5739 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5743)
   t67 = (v5755 ^ v5753)
   t68 = (v5757 * v5753)
   t69 = (v5768 >> 0x3c)
   t70 = zext<?>(v5788)
   t71 = (v5781 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
   t72 = (v5791 ^ v5764)
   t73 = (v5798 * v5753)
   t74 = (v5805 ^ v5560)
   t75 = zext<?>(v5816)
   t76 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5852)
   t78 = concat(extract<63:8>(v5461), 0x20)
   t79 = zext<?>(v5892)
   t80 = zext<?>(v5948)
   t81 = zext<?>(v5980)
   t82 = (v5595 * v5981)
   t83 = (v6014 - v5999)
   t84 = zext<?>(v6112)
   t85 = zext<?>(v6219)
   t86 = zext<?>(v6326)
   t87 = (v6037 + v5999)
   t88 = (v6356 - v6363)
   t89 = (v6379 + v6371)
   t90 = (v6665 - v6478)
   t91 = zext<?>(v6714)
   t92 = zext<?>(v6717)
   t93 = zext<?>(v6720)
   t94 = (v6893 - v6667)
   t95 = (v6927 + v6908)
   t96 = (v7200 - v7192)
   t97 = (v7403 - v7190)
   t98 = (v7437 + v7429)
   t99 = (v7192 + v5160)
  t100 = (v7463 + v7455)
  t101 = zext<?>(v7524)
  t102 = zext<?>(v7532)
  t103 = (v7542 - v7540)
  t104 = zext<?>(v7614)
  t105 = zext<?>(v7622)
  t106 = (v7630 * v7544)
  t107 = (v7637 + v7540)
  t108 = (v7684 - v7677)
  t109 = (v7694 + v7686)
  t110 = (v7706 * v7696)
  t111 = (v7677 + v7708)
  t112 = (v7714 - v7721)
  t113 = (v7737 + v7729)
  t114 = (v7708 + v7749)
  t115 = (v7696 - v7753)
  t116 = (v7779 - v7721)
  t117 = (v7786 - v7749)
  t118 = (v7810 + v7802)
  t119 = (v7826 - v7721)
  t120 = (v7833 - v7749)
  t121 = (v7895 + v7887)
  t122 = (v7749 + v7721)
  t123 = (v7959 + v7951)
  t124 = (v7985 - v7987)
  t125 = (v7999 | v7704)
  t126 = (v8027 * v7989)
  t127 = zext<?>(v8038)
  t128 = concat(extract<63:8>(v8039), (((v5739 == 1) ? 0x1 : 0x0) & v5639))
  t129 = zext<?>(v8049)
  t130 = zext<?>(v8052)
  t131 = (v8034 + v7987)
  t132 = -(v7987)
  t133 = -((v7983 + zext<?>(v8092)))
  t134 = (v8119 * v8100)
  t135 = (v8053 * v8090)
  t136 = (v7987 + v8125)
  t137 = ((v8137 + v7983) + zext<?>(v8131))
  t138 = (v8167 - v8125)
  t139 = (v8177 - (v8121 + zext<?>(v8171)))
  t140 = (v8129 + v8202)
  t141 = ((v8139 + v8187) + zext<?>(v8208))
  t142 = (v8090 - v8125)
  t143 = (v8338 - (v8121 + zext<?>(v8332)))
  t144 = (v8330 - v8202)
  t145 = (v8340 - (v8187 + zext<?>(v8350)))
  t146 = (v8214 + zext<?>(v8387))
  t147 = -(v8583)
  t148 = -(zext<?>(v8587))
  t149 = -(v8581)
  t150 = -(zext<?>(v8618))
  t151 = (v8649 * v8628)
  t152 = (v8647 * v8616)
  t153 = -(v8674)
  t154 = -((v8651 + zext<?>(v8678)))
  t155 = (v8585 - v8657)
  t156 = (v8595 - (v8651 + zext<?>(v8694)))
  t157 = (v8716 + zext<?>(v8710))
  t158 = (v8676 - v8730)
  t159 = (v8684 - (v8726 + zext<?>(v8736)))
  t160 = (v8734 + v8672)
  t161 = ((v8742 + v8655) + zext<?>(v8752))
  t162 = (v8768 + v8692)
  t163 = ((v8795 + v8700) + zext<?>(v8789))
  t164 = (v8787 - v8730)
  t165 = (v8797 - (v8726 + zext<?>(v8807)))
  t166 = (v8813 - zext<?>(v8823))
  t167 = (v8837 + v8821)
  t168 = ((v8847 + v8829) + zext<?>(v8841))
  t169 = (v8873 - zext<?>(v8867))
  t170 = (v8875 - zext<?>(v8885))
  t171 = (v8730 + v5461)
  t172 = (v8726 + zext<?>(v8921))
  t173 = (v8919 + v8657)
  t174 = ((v8927 + v8651) + zext<?>(v8948))
  t175 = (v8954 + zext<?>(v8964))
  t176 = (v8970 + zext<?>(v8980))
  t177 = (v8986 + zext<?>(v8996))
  t178 = (v9034 - v9036)
  t179 = (v9052 - v9036)
  t180 = (v9072 + v9070)
  t181 = (v9036 + v5160)
  t182 = (v9098 + v9090)
  t183 = (v9133 * v9135)
  t184 = (v9141 * v9135)
  t185 = (v9147 + v9143)
  t186 = (v9143 - v9157)
  t187 = (v9169 + v9161)
  t188 = (v9191 + v9183)
  t189 = (v9213 + v9205)
  t190 = (v9235 + v9227)
  t191 = (v9257 + v9249)
  t192 = (v9137 + v3704)
  t193 = (v9271 + v9157)
  t194 = (v9327 + v9319)
  t195 = (v9329 + v7490)
  t196 = zext<?>(v9419)
  t197 = zext<?>(v9430)
  t198 = (v9537 * v9535)
  t199 = (v9543 >> 0x20)
  t200 = (v9552 >> 0x3c)
  t201 = (v9545 >> (zext<64>(extract<7:0>(v9554)) & 0x3f))
  t202 = (v9561 ^ v9539)
  t203 = (v9568 * v9535)
  t204 = (v9575 ^ v9533)
  t205 = (v9586 * v9579)
  t206 = -(v9588)
  t207 = (v9604 * v9579)
  t208 = -(v9606)
  t209 = (v9622 * v9579)
  t210 = -(v9624)
  t211 = (v9640 * v9579)
  t212 = -(v9642)
  t213 = (v9658 * v9579)
  t214 = (v9664 ^ v9533)
  t215 = (v9666 ^ v9660)
  t216 = (v9680 * v9579)
  t217 = (v9686 - v9682)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2247)
  t275 = extract<55:48>(v2247)
  t276 = extract<47:40>(v2247)
  t277 = extract<39:32>(v2247)
  t278 = extract<31:24>(v2247)
  t279 = extract<23:16>(v2247)
  t280 = extract<15:8>(v2247)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v3580)
  t303 = extract<55:48>(v3580)
  t304 = extract<47:40>(v3580)
  t305 = extract<39:32>(v3580)
  t306 = extract<31:24>(v3580)
  t307 = extract<23:16>(v3580)
  t308 = extract<15:8>(v3580)
  t309 = extract<31:0>((0x10 + v4759))
  t310 = (v4848 & 0x7ffffff)
  t311 = (v4851 - 0x10)
  t312 = (extract<31:0>(v4861) + extract<31:0>(v4883))
  t313 = (v4885 & 0x7ffffff)
  t314 = (extract<31:0>(v4933) & extract<31:0>(v4883))
  t315 = (v4935 + extract<31:0>(v4912))
  t316 = extract<63:56>(v4993)
  t317 = extract<55:48>(v4993)
  t318 = extract<47:40>(v4993)
  t319 = extract<39:32>(v4993)
  t320 = extract<31:24>(v4993)
  t321 = extract<23:16>(v4993)
  t322 = extract<15:8>(v4993)
  t323 = extract<63:56>(v5012)
  t324 = extract<55:48>(v5012)
  t325 = extract<47:40>(v5012)
  t326 = extract<39:32>(v5012)
  t327 = extract<31:24>(v5012)
  t328 = extract<23:16>(v5012)
  t329 = extract<15:8>(v5012)
  t330 = extract<63:56>(v4968)
  t331 = extract<55:48>(v4968)
  t332 = extract<47:40>(v4968)
  t333 = extract<39:32>(v4968)
  t334 = extract<31:24>(v4968)
  t335 = extract<23:16>(v4968)
  t336 = extract<15:8>(v4968)
  t337 = extract<63:56>(v5173)
  t338 = extract<55:48>(v5173)
  t339 = extract<47:40>(v5173)
  t340 = extract<39:32>(v5173)
  t341 = extract<31:24>(v5173)
  t342 = extract<23:16>(v5173)
  t343 = extract<15:8>(v5173)
  t344 = extract<63:56>(v5186)
  t345 = extract<55:48>(v5186)
  t346 = extract<47:40>(v5186)
  t347 = extract<39:32>(v5186)
  t348 = extract<31:24>(v5186)
  t349 = extract<23:16>(v5186)
  t350 = extract<15:8>(v5186)
  t351 = extract<63:56>(v5199)
  t352 = extract<55:48>(v5199)
  t353 = extract<47:40>(v5199)
  t354 = extract<39:32>(v5199)
  t355 = extract<31:24>(v5199)
  t356 = extract<23:16>(v5199)
  t357 = extract<15:8>(v5199)
  t358 = extract<63:56>(v5290)
  t359 = extract<55:48>(v5290)
  t360 = extract<47:40>(v5290)
  t361 = extract<39:32>(v5290)
  t362 = extract<31:24>(v5290)
  t363 = extract<23:16>(v5290)
  t364 = extract<15:8>(v5290)
  t365 = extract<63:56>(v5348)
  t366 = extract<55:48>(v5348)
  t367 = extract<47:40>(v5348)
  t368 = extract<39:32>(v5348)
  t369 = extract<31:24>(v5348)
  t370 = extract<23:16>(v5348)
  t371 = extract<15:8>(v5348)
  t372 = extract<63:56>(v5367)
  t373 = extract<55:48>(v5367)
  t374 = extract<47:40>(v5367)
  t375 = extract<39:32>(v5367)
  t376 = extract<31:24>(v5367)
  t377 = extract<23:16>(v5367)
  t378 = extract<15:8>(v5367)
  t379 = extract<31:0>(v5405)
  t380 = extract<31:0>(v5476)
  t381 = extract<31:0>(v5525)
  t382 = extract<63:56>(v5575)
  t383 = extract<55:48>(v5575)
  t384 = extract<47:40>(v5575)
  t385 = extract<39:32>(v5575)
  t386 = extract<31:24>(v5575)
  t387 = extract<23:16>(v5575)
  t388 = extract<15:8>(v5575)
  t389 = (v5603 - v5610)
  t390 = extract<31:0>(v5633)
  t391 = extract<63:56>(v5461)
  t392 = extract<55:48>(v5461)
  t393 = extract<47:40>(v5461)
  t394 = extract<39:32>(v5461)
  t395 = extract<31:24>(v5461)
  t396 = extract<23:16>(v5461)
  t397 = extract<15:8>(v5461)
  t398 = extract<31:0>(v5670)
  t399 = (v5717 - v5724)
  t400 = extract<31:0>(v5741)
  t401 = extract<31:0>(v5770)
  t402 = (v5743 & extract<31:0>(v5633))
  t403 = extract<31:24>(v5816)
  t404 = extract<23:16>(v5816)
  t405 = extract<15:8>(v5816)
  t406 = (v5809 - v5833)
  t407 = extract<31:0>(v5850)
  t408 = extract<31:0>(v5890)
  t409 = (v5816 & v5852)
  t410 = extract<63:56>(v5981)
  t411 = extract<55:48>(v5981)
  t412 = extract<47:40>(v5981)
  t413 = extract<39:32>(v5981)
  t414 = extract<31:24>(v5980)
  t415 = extract<23:16>(v5980)
  t416 = extract<15:8>(v5980)
  t417 = extract<63:56>(v6478)
  t418 = extract<55:48>(v6478)
  t419 = extract<47:40>(v6478)
  t420 = extract<39:32>(v6478)
  t421 = extract<31:24>(v6478)
  t422 = extract<23:16>(v6478)
  t423 = extract<15:8>(v6478)
  t424 = concat(0x0, v5367)
  t425 = concat(0x0, v5348)
  t426 = concat(v5367, v5348)
  t427 = extract<7:0>(v5367)
  t428 = extract<63:56>(v7490)
  t429 = extract<55:48>(v7490)
  t430 = extract<47:40>(v7490)
  t431 = extract<39:32>(v7490)
  t432 = extract<31:24>(v7490)
  t433 = extract<23:16>(v7490)
  t434 = extract<15:8>(v7490)
  t435 = (0xe6 & extract<31:0>(v5850))
  t436 = (v7524 & v5816)
  t437 = (v7532 & 0xe7)
  t438 = (v7614 & 0x1)
  t439 = extract<63:56>(v7498)
  t440 = extract<55:48>(v7498)
  t441 = extract<47:40>(v7498)
  t442 = extract<39:32>(v7498)
  t443 = extract<31:24>(v7498)
  t444 = extract<23:16>(v7498)
  t445 = extract<15:8>(v7498)
  t446 = extract<63:56>(v7641)
  t447 = extract<55:48>(v7641)
  t448 = extract<47:40>(v7641)
  t449 = extract<39:32>(v7641)
  t450 = extract<31:24>(v7641)
  t451 = extract<23:16>(v7641)
  t452 = extract<15:8>(v7641)
  t453 = (((v5739 == 1) ? 0x1 : 0x0) & v5639)
  t454 = zext<?>(v8048)
  t455 = (v8049 & extract<31:0>(v5850))
  t456 = extract<63:56>(v8053)
  t457 = extract<55:48>(v8053)
  t458 = extract<47:40>(v8053)
  t459 = extract<39:32>(v8053)
  t460 = extract<31:24>(v8052)
  t461 = extract<23:16>(v8052)
  t462 = extract<15:8>(v8052)
  t463 = extract<63:56>(v8100)
  t464 = extract<55:48>(v8100)
  t465 = extract<47:40>(v8100)
  t466 = extract<39:32>(v8100)
  t467 = extract<31:24>(v8100)
  t468 = extract<23:16>(v8100)
  t469 = extract<15:8>(v8100)
  t470 = extract<63:56>(v8187)
  t471 = extract<55:48>(v8187)
  t472 = extract<47:40>(v8187)
  t473 = extract<39:32>(v8187)
  t474 = extract<31:24>(v8187)
  t475 = extract<23:16>(v8187)
  t476 = extract<15:8>(v8187)
  t477 = extract<63:56>(v7975)
  t478 = extract<55:48>(v7975)
  t479 = extract<47:40>(v7975)
  t480 = extract<39:32>(v7975)
  t481 = extract<31:24>(v7975)
  t482 = extract<23:16>(v7975)
  t483 = extract<15:8>(v7975)
  t484 = extract<63:56>(v8080)
  t485 = extract<55:48>(v8080)
  t486 = extract<47:40>(v8080)
  t487 = extract<39:32>(v8080)
  t488 = extract<31:24>(v8080)
  t489 = extract<23:16>(v8080)
  t490 = extract<15:8>(v8080)
  t491 = extract<63:56>(v8393)
  t492 = extract<55:48>(v8393)
  t493 = extract<47:40>(v8393)
  t494 = extract<39:32>(v8393)
  t495 = extract<31:24>(v8393)
  t496 = extract<23:16>(v8393)
  t497 = extract<15:8>(v8393)
  t498 = extract<63:56>(v8385)
  t499 = extract<55:48>(v8385)
  t500 = extract<47:40>(v8385)
  t501 = extract<39:32>(v8385)
  t502 = extract<31:24>(v8385)
  t503 = extract<23:16>(v8385)
  t504 = extract<15:8>(v8385)
  t505 = extract<63:56>(v8657)
  t506 = extract<55:48>(v8657)
  t507 = extract<47:40>(v8657)
  t508 = extract<39:32>(v8657)
  t509 = extract<31:24>(v8657)
  t510 = extract<23:16>(v8657)
  t511 = extract<15:8>(v8657)
  t512 = extract<63:56>(v9002)
  t513 = extract<55:48>(v9002)
  t514 = extract<47:40>(v9002)
  t515 = extract<39:32>(v9002)
  t516 = extract<31:24>(v9002)
  t517 = extract<23:16>(v9002)
  t518 = extract<15:8>(v9002)
  t519 = extract<63:56>(v8994)
  t520 = extract<55:48>(v8994)
  t521 = extract<47:40>(v8994)
  t522 = extract<39:32>(v8994)
  t523 = extract<31:24>(v8994)
  t524 = extract<23:16>(v8994)
  t525 = extract<15:8>(v8994)
  t526 = extract<63:56>(v9114)
  t527 = extract<55:48>(v9114)
  t528 = extract<47:40>(v9114)
  t529 = extract<39:32>(v9114)
  t530 = extract<31:24>(v9114)
  t531 = extract<23:16>(v9114)
  t532 = extract<15:8>(v9114)
  t533 = concat(v8413, v8414, v8415, v8416, v8417, v8418, v8419, v8420, v8424, v8425, v8426, v8427, v8428, v8429, v8430, v8431)
  t534 = concat(v9011, v9012, v9013, v9014, v9015, v9016, v9017, v9018, v9022, v9023, v9024, v9025, v9026, v9027, v9028, v9029)
  t535 = extract<63:56>(v9393)
  t536 = extract<55:48>(v9393)
  t537 = extract<47:40>(v9393)
  t538 = extract<39:32>(v9393)
  t539 = extract<31:24>(v9393)
  t540 = extract<23:16>(v9393)
  t541 = extract<15:8>(v9393)
  t542 = extract<63:56>(v9397)
  t543 = extract<55:48>(v9397)
  t544 = extract<47:40>(v9397)
  t545 = extract<39:32>(v9397)
  t546 = extract<31:24>(v9397)
  t547 = extract<23:16>(v9397)
  t548 = extract<15:8>(v9397)
  t549 = extract<63:56>(v9413)
  t550 = extract<55:48>(v9413)
  t551 = extract<47:40>(v9413)
  t552 = extract<39:32>(v9413)
  t553 = extract<31:24>(v9413)
  t554 = extract<23:16>(v9413)
  t555 = extract<15:8>(v9413)
  t556 = extract<63:56>(v9371)
  t557 = extract<55:48>(v9371)
  t558 = extract<47:40>(v9371)
  t559 = extract<39:32>(v9371)
  t560 = extract<31:24>(v9371)
  t561 = extract<23:16>(v9371)
  t562 = extract<15:8>(v9371)
  t563 = extract<63:56>(v9405)
  t564 = extract<55:48>(v9405)
  t565 = extract<47:40>(v9405)
  t566 = extract<39:32>(v9405)
  t567 = extract<31:24>(v9405)
  t568 = extract<23:16>(v9405)
  t569 = extract<15:8>(v9405)
  t570 = extract<7:0>(v9682)
  t571 = (0x2 * extract<7:0>(v9682))
  t572 = (0x3 * extract<7:0>(v9682))
  t573 = (0x4 * extract<7:0>(v9682))
  t574 = (0x5 * extract<7:0>(v9682))
  t575 = (0x6 * extract<7:0>(v9682))
  t576 = (0x7 * extract<7:0>(v9682))
  t577 = (0x8 * extract<7:0>(v9682))
  t578 = (0x9 * extract<7:0>(v9682))
  t579 = (0xa * extract<7:0>(v9682))
  t580 = (0xb * extract<7:0>(v9682))
  t581 = (0xc * extract<7:0>(v9682))
  t582 = (0xd * extract<7:0>(v9682))
  t583 = (0xe * extract<7:0>(v9682))
  t584 = (0xf * extract<7:0>(v9682))
  t585 = (0x10 * extract<7:0>(v9682))
  t586 = (0x11 * extract<7:0>(v9682))
  t587 = (0x12 * extract<7:0>(v9682))
  t588 = (0x13 * extract<7:0>(v9682))
  t589 = (0x14 * extract<7:0>(v9682))
  t590 = (0x15 * extract<7:0>(v9682))
  t591 = (0x16 * extract<7:0>(v9682))
  t592 = (0x17 * extract<7:0>(v9682))
  t593 = (0x18 * extract<7:0>(v9682))
  t594 = (0x19 * extract<7:0>(v9682))
  t595 = (0x1a * extract<7:0>(v9682))
  t596 = (0x1b * extract<7:0>(v9682))
  t597 = (0x1c * extract<7:0>(v9682))
  t598 = (0x1d * extract<7:0>(v9682))
  t599 = (0x1e * extract<7:0>(v9682))
  t600 = (0x1f * extract<7:0>(v9682))
  t601 = (0x20 * extract<7:0>(v9682))
  t602 = (0x21 * extract<7:0>(v9682))
  t603 = (0x22 * extract<7:0>(v9682))
  t604 = (0x23 * extract<7:0>(v9682))
  t605 = (0x24 * extract<7:0>(v9682))
  t606 = (0x25 * extract<7:0>(v9682))
  t607 = (0x26 * extract<7:0>(v9682))
  t608 = (0x27 * extract<7:0>(v9682))
  t609 = (0x28 * extract<7:0>(v9682))
  t610 = (0x29 * extract<7:0>(v9682))
  t611 = (0x2a * extract<7:0>(v9682))
  t612 = (0x2b * extract<7:0>(v9682))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180da9f4e: mov rax, qword ptr [r12]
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

    // 0x18126455e: mov r11, r14
    r11 = v2893;

    // 0x181264561: xor r11, r10
    r11 = v3178;

    // 0x181264568: mov rax, r11
    rax = v3189;

    // 0x18126456f: mov rbx, r11
    rbx = v3189;

    // 0x1812645ac: mov r10, rdx
    r10 = v3098;

    // 0x1812645b4: or rcx, rax
    rcx = v3228;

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

    // 0x18126460e: mov rdi, rax
    rdi = v3375;

    // 0x181264614: imul rdi, rcx
    rdi = v3379;

    // 0x181264618: mov r9, rcx
    r9 = v3368;

    // 0x181264625: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2843;

    // 0x18126462c: imul rdi, rbx
    rdi = v3404;

    // 0x181264644: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2398;

    // 0x181264681: add rdx, rdi
    rdx = v3414;

    // 0x1812646aa: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1812646b1: mov r15, rsi
    r15 = v3314;

    // 0x1812646bb: mov rsi, r14
    rsi = v2893;

    // 0x1812646be: sub rsi, rdi
    rsi = t1;

    // 0x1812646c5: add rsi, rdi
    rsi = v3551;

    // 0x1812646cc: mov rdi, r14
    rdi = v2893;

    // 0x1812646d2: mov r10, rax
    r10 = v3375;

    // 0x1812646d5: sub r10, r14
    r10 = v3609;

    // 0x1812646d8: imul r10, r9
    r10 = v3611;

    // 0x1812646df: imul r10, rbx
    r10 = v3623;

    // 0x18126470e: mov r9, r8
    r9 = v3435;

    // 0x181264711: add rbx, r10
    rbx = v3631;

    // 0x181264721: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2234;

    // 0x18126472c: mov r10, r14
    r10 = v2893;

    // 0x18126475d: add rsi, r15
    rsi = v3755;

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

    // 0x181264808: imul rcx, r8
    rcx = v3991;

    // 0x18126480c: mov rdi, rcx
    rdi = v4012;

    // 0x181264816: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2813;

    // 0x18126481d: or r15, r9
    r15 = v3685;

    // 0x181264827: mov rcx, r9
    rcx = v4038;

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

    // 0x181264896: imul r12, r8
    r12 = v4206;

    // 0x18126489e: mov r10, r9
    r10 = v4038;

    // 0x1812648d7: mov r12, rcx
    r12 = v4312;

    // 0x1812648de: or rdi, r12
    rdi = v4264;

    // 0x1812648f4: mov rcx, rdi
    rcx = v4329;

    // 0x1812648fe: or rcx, r12
    rcx = v4369;

    // 0x18126490b: imul rax, r8
    rax = v4401;

    // 0x181264926: mov r10, qword ptr [rbp - 0x98]
    r10 = v2843;

    // 0x18126492d: imul rax, r10
    rax = v4421;

    // 0x181264941: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3435;

    // 0x18126494c: add rdi, rax
    rdi = v4448;

    // 0x181264954: mov r15, r14
    r15 = v2893;

    // 0x181264957: lea rcx, [r14 + rax]
    rcx = v4484;

    // 0x18126497d: mov r13, qword ptr [rbp - 0x28]
    r13 = v3549;

    // 0x181264999: mov r11, r14
    r11 = v2893;

    // 0x1812649ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3704;

    // 0x1812649cc: add rax, r11
    rax = v4610;

    // 0x1812649e3: add rsi, rax
    rsi = v4643;

    // 0x181264a1b: imul rax, r10
    rax = v4702;

    // 0x181264a3f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3314;

    // 0x181264a46: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x181264a4e: mov r9, rdi
    r9 = v4759;

    // 0x181264a51: sub r9, r11
    r9 = t2;

    // 0x181264a54: add r9, rsi
    r9 = t3;

    // 0x181264a5b: sub r9, rax
    r9 = t4;

    // 0x181264a5e: sub r9, rcx
    r9 = v4783;

    // 0x181264a6b: add rsi, r9
    rsi = t5;

    // 0x181264a71: add r11, rcx
    r11 = v4809;

    // 0x181264a78: add r11, rsi
    r11 = v4817;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    rax = t6;

    // 0x181264a82: and eax, 0x7ffffff
    rax = t7;

    // 0x181264a87: mov rcx, rdi
    rcx = v4759;

    // 0x181264a8a: shr rcx, 0x1b
    rcx = t8;

    // 0x181264a93: setb sil
    rsi = t9;

    // 0x181264a97: add ecx, esi
    rcx = t10;

    // 0x181264a99: mov r9, rcx
    r9 = v4886;

    // 0x181264a9c: shl r9, 0x1b
    r9 = t11;

    // 0x181264aa0: or rax, r9
    rax = t12;

    // 0x181264aa3: mov r9, rdi
    r9 = v4759;

    // 0x181264aa6: shr r9, 0x36
    r9 = t13;

    // 0x181264ab3: sete r11b
    r11 = t14;

    // 0x181264ab7: and r11d, esi
    r11 = t15;

    // 0x181264aba: add r11d, r9d
    r11 = t16;

    // 0x181264ac7: and rcx, rax
    rcx = t17;

    // 0x181264aca: shl r11, 0x36
    r11 = t18;

    // 0x181264ace: or rcx, r11
    rcx = t19;

    // 0x181264ad1: mov r11, rcx
    r11 = v4968;

    // 0x181264ad4: neg r11
    r11 = t20;

    // 0x181264ad7: sbb r15, rdi
    r15 = t21;

    // 0x181264ada: add r11, qword ptr [rbp - 0x120]
    r11 = t22;

    // 0x181264ae8: adc r15, 0
    r15 = t23;

    // 0x181264af0: mov rsi, r15
    rsi = v5012;

    // 0x181264af3: imul rsi, r10
    rsi = v5031;

    // 0x181264af7: imul r11, r10
    r11 = v4993;

    // 0x181264afb: mov rax, r11
    rax = v5037;

    // 0x181264afe: add rax, rcx
    rax = t24;

    // 0x181264b01: mov r8, rcx
    r8 = v4968;

    // 0x181264b0b: mov rcx, rsi
    rcx = v5033;

    // 0x181264b0e: adc rcx, rdi
    rcx = t25;

    // 0x181264b11: mov r9, rdi
    r9 = v4759;

    // 0x181264b21: mov r10, rdx
    r10 = v4073;

    // 0x181264b50: sub r15, r8
    r15 = t26;

    // 0x181264b53: mov r13, r14
    r13 = v5121;

    // 0x181264b56: sbb r13, r9
    r13 = t27;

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
    r15 = t28;

    // 0x181264bef: sbb r13, rsi
    r13 = t29;

    // 0x181264bf2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3778;

    // 0x181264bf9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3854;

    // 0x181264c04: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3549;

    // 0x181264c10: add r15, rax
    r15 = v5043;

    // 0x181264c17: adc r13, rcx
    r13 = t30;

    // 0x181264c28: mov rdi, r9
    rdi = v5074;

    // 0x181264c2b: mov rax, r9
    rax = v5074;

    // 0x181264c2e: xor rax, r12
    rax = t31;

    // 0x181264c31: imul rax, r12
    rax = t32;

    // 0x181264c35: mov rsi, rax
    rsi = v5399;

    // 0x181264c38: shr rsi, 0x3c
    rsi = t33;

    // 0x181264c45: mov r8, rax
    r8 = v5399;

    // 0x181264c4a: shr r8, cl
    r8 = v5429;

    // 0x181264c4d: mov ecx, esi
    rcx = t34;

    // 0x181264c4f: shr r8, cl
    r8 = t35;

    // 0x181264c52: xor r8, rax
    r8 = t36;

    // 0x181264c5f: mov r11, rdi
    r11 = v5388;

    // 0x181264c62: mov r14, rdi
    r14 = v5388;

    // 0x181264c65: xor r11, r9
    r11 = t37;

    // 0x181264c68: imul r11, r9
    r11 = t38;

    // 0x181264c6c: mov rsi, r11
    rsi = v5470;

    // 0x181264c6f: shr rsi, 0x3c
    rsi = t39;

    // 0x181264c73: mov rdx, r11
    rdx = v5470;

    // 0x181264c78: shr rdx, cl
    rdx = v5483;

    // 0x181264c7b: mov ecx, esi
    rcx = t40;

    // 0x181264c7d: shr rdx, cl
    rdx = t41;

    // 0x181264c80: imul r8, r12
    r8 = t42;

    // 0x181264c8e: mov rax, rdi
    rax = v5388;

    // 0x181264c91: xor rax, r12
    rax = t43;

    // 0x181264c94: imul rax, r12
    rax = t44;

    // 0x181264c98: mov rdi, rax
    rdi = v5519;

    // 0x181264c9b: shr rdi, 0x3c
    rdi = t45;

    // 0x181264c9f: mov rsi, rax
    rsi = v5519;

    // 0x181264ca4: shr rsi, cl
    rsi = v5532;

    // 0x181264ca7: mov ecx, edi
    rcx = t46;

    // 0x181264ca9: shr rsi, cl
    rsi = t47;

    // 0x181264cac: xor rdx, r11
    rdx = t48;

    // 0x181264caf: imul rdx, r9
    rdx = t49;

    // 0x181264cb3: xor rsi, rax
    rsi = t50;

    // 0x181264cb6: imul rsi, r12
    rsi = t51;

    // 0x181264cba: xor r8, rdx
    r8 = t52;

    // 0x181264cce: add r15, r8
    r15 = t53;

    // 0x181264cd1: xor rsi, rdx
    rsi = t54;

    // 0x181264ce3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3982;

    // 0x181264cea: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4012;

    // 0x181264cf5: sete al
    rax = t55;

    // 0x181264d0c: mov r11, r14
    r11 = v5461;

    // 0x181264d0f: xor r11, r8
    r11 = t56;

    // 0x181264d12: imul r11, r8
    r11 = t57;

    // 0x181264d16: mov rsi, r11
    rsi = v5664;

    // 0x181264d19: shr rsi, 0x3c
    rsi = t58;

    // 0x181264d1d: mov r12, r11
    r12 = v5664;

    // 0x181264d22: shr r12, cl
    r12 = v5677;

    // 0x181264d25: mov ecx, esi
    rcx = t59;

    // 0x181264d27: shr r12, cl
    r12 = t60;

    // 0x181264d2a: mov rcx, qword ptr [rbp - 8]
    rcx = v4058;

    // 0x181264d2e: mov sil, byte ptr [rbp - 0x80]
    rsi = t61;

    // 0x181264d36: xor r12, r11
    r12 = t62;

    // 0x181264d39: imul r12, r8
    r12 = t63;

    // 0x181264d3d: xor r12, rdx
    r12 = t64;

    // 0x181264d4f: sete sil
    rsi = t65;

    // 0x181264d53: mov r9d, esi
    r9 = t66;

    // 0x181264d66: mov r8, r14
    r8 = v5461;

    // 0x181264d69: xor r8, rdi
    r8 = t67;

    // 0x181264d6c: imul r8, rdi
    r8 = t68;

    // 0x181264d70: mov rsi, r8
    rsi = v5764;

    // 0x181264d73: shr rsi, 0x3c
    rsi = t69;

    // 0x181264d77: mov r11, r8
    r11 = v5764;

    // 0x181264d7c: shr r11, cl
    r11 = v5777;

    // 0x181264d7f: mov ecx, esi
    rcx = t70;

    // 0x181264d81: shr r11, cl
    r11 = t71;

    // 0x181264d84: xor r11, r8
    r11 = t72;

    // 0x181264d87: imul r11, rdi
    r11 = t73;

    // 0x181264d8b: xor r11, rdx
    r11 = t74;

    // 0x181264d8e: and r9d, eax
    r9 = t75;

    // 0x181264d91: mov r12d, r9d
    r12 = t75;

    // 0x181264daa: sete al
    rax = t76;

    // 0x181264dad: mov r9d, eax
    r9 = t77;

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
    r14 = t78;

    // 0x181264ddc: mov ecx, r14d
    rcx = t79;

    // 0x181264df8: mov r8, r13
    r8 = v5864;

    // 0x181264dfb: xor r8, rdi
    r8 = v5922;

    // 0x181264e02: mov rsi, r8
    rsi = v5933;

    // 0x181264e09: mov rdx, r8
    rdx = v5933;

    // 0x181264e0c: mov ecx, r14d
    rcx = t80;

    // 0x181264e1e: mov eax, r12d
    rax = t75;

    // 0x181264e21: and eax, r9d
    rax = t81;

    // 0x181264e28: imul r15, rax
    r15 = t82;

    // 0x181264e2c: mov r9, qword ptr [rbp - 0x98]
    r9 = v2843;

    // 0x181264e43: sub rdi, r15
    rdi = t83;

    // 0x181264e4d: imul rdi, rax
    rdi = v6016;

    // 0x181264e63: mov rax, qword ptr [rbp - 0x50]
    rax = v4186;

    // 0x181264e67: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4214;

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
    rcx = t84;

    // 0x181264ea3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4247;

    // 0x181264eae: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4501;

    // 0x181264eb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4655;

    // 0x181264ebc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4530;

    // 0x181264ef3: mov r10, r13
    r10 = v5864;

    // 0x181264ef6: xor r10, r8
    r10 = v6193;

    // 0x181264efd: mov rsi, r10
    rsi = v6204;

    // 0x181264f04: mov r11, r10
    r11 = v6204;

    // 0x181264f07: mov ecx, r14d
    rcx = t85;

    // 0x181264f49: mov r10, r13
    r10 = v5864;

    // 0x181264f4c: xor r10, r8
    r10 = v6300;

    // 0x181264f53: mov rsi, r10
    rsi = v6311;

    // 0x181264f5a: mov r12, r10
    r12 = v6311;

    // 0x181264f5d: mov ecx, r14d
    rcx = t86;

    // 0x181264f72: add rdi, r15
    rdi = t87;

    // 0x181264f75: sub r12, rdi
    r12 = t88;

    // 0x181264f82: add rcx, r12
    rcx = t89;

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
    r9 = t90;

    // 0x181265093: mov r11, r9
    r11 = v6701;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    zmm0 = t91;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    zmm1 = t92;

    // 0x1812650a3: movlhps xmm1, xmm0
    zmm1 = t93;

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
    r10 = t94;

    // 0x18126513b: sub r10, r11
    r10 = v6900;

    // 0x18126514f: add r9, r10
    r9 = t95;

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

    // 0x181265225: mov r11, qword ptr [rbp - 0x138]
    r11 = v6478;

    // 0x18126522c: add rdi, r11
    rdi = v7190;

    // 0x181265239: sub r12, rdi
    r12 = t96;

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
    rcx = t97;

    // 0x1812652de: sub rcx, qword ptr [rbp - 0x130]
    rcx = v7405;

    // 0x1812652e5: sub rcx, r9
    rcx = v7413;

    // 0x1812652e8: sub rcx, r12
    rcx = v7421;

    // 0x1812652f5: add rax, rcx
    rax = t98;

    // 0x1812652f8: add rdi, qword ptr [rbp - 0x88]
    rdi = t99;

    // 0x1812652ff: add rdi, r12
    rdi = v7447;

    // 0x18126530c: add rcx, rdi
    rcx = t100;

    // 0x18126530f: mov r9, rbx
    r9 = v7330;

    // 0x18126531a: add rcx, rax
    rcx = v7465;

    // 0x18126531d: mov rdi, rcx
    rdi = v7490;

    // 0x18126532c: mov rax, qword ptr [rbp - 0xf8]
    rax = v2813;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    rax = t101;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    rax = t102;

    // 0x181265342: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5199;

    // 0x181265349: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5173;

    // 0x18126534d: sub rsi, rdx
    rsi = t103;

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
    rax = t102;

    // 0x181265369: or eax, ecx
    rax = t102;

    // 0x18126537e: and eax, ecx
    rax = t104;

    // 0x181265380: and eax, 1
    rax = t105;

    // 0x181265383: or eax, r9d
    rax = t105;

    // 0x181265386: imul rax, rsi
    rax = t106;

    // 0x18126538a: add rax, rdx
    rax = t107;

    // 0x18126538d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3314;

    // 0x1812653a5: mov r14, qword ptr [rbp - 0x90]
    r14 = v2794;

    // 0x1812653af: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5186;

    // 0x1812653b6: sub rdx, rcx
    rdx = t108;

    // 0x1812653c3: add rax, rdx
    rax = t109;

    // 0x1812653c6: mov r15, qword ptr [rbp - 0x78]
    r15 = v5981;

    // 0x1812653ca: mov rsi, r15
    rsi = v7704;

    // 0x1812653cd: imul rsi, rax
    rsi = t110;

    // 0x1812653de: add rcx, rsi
    rcx = t111;

    // 0x1812653e1: sub rdi, rcx
    rdi = t112;

    // 0x1812653ee: add rdx, rdi
    rdx = t113;

    // 0x1812653f1: mov r10, qword ptr [rbp - 0x80]
    r10 = v6024;

    // 0x1812653f5: imul rdx, r10
    rdx = v7739;

    // 0x1812653f9: add rsi, rdx
    rsi = t114;

    // 0x1812653fc: sub rax, rsi
    rax = t115;

    // 0x1812653ff: mov rsi, rax
    rsi = v7761;

    // 0x181265406: mov r13, r8
    r13 = v7576;

    // 0x181265416: sub rdi, rcx
    rdi = t116;

    // 0x181265419: sub rdi, rdx
    rdi = t117;

    // 0x18126541c: sub rdi, rsi
    rdi = v7794;

    // 0x181265429: add r8, rdi
    r8 = t118;

    // 0x18126543d: sub rdi, rcx
    rdi = t119;

    // 0x181265440: sub rdi, rdx
    rdi = t120;

    // 0x181265443: sub rdi, rsi
    rdi = v7841;

    // 0x181265446: add rsi, r8
    rsi = v7820;

    // 0x181265449: sub rdi, r8
    rdi = v7849;

    // 0x18126544c: sub rax, rsi
    rax = v7761;

    // 0x18126544f: mov r8, rax
    r8 = v7873;

    // 0x181265456: sub rdi, r8
    rdi = v7865;

    // 0x181265463: add r11, rdi
    r11 = t121;

    // 0x181265466: add rdx, rcx
    rdx = t122;

    // 0x181265469: add rdx, rsi
    rdx = v7905;

    // 0x18126546c: sub rax, r8
    rax = v7873;

    // 0x18126546f: add rdx, r8
    rdx = v7913;

    // 0x181265472: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7210;

    // 0x18126547a: sub rax, r11
    rax = v7921;

    // 0x18126547d: add rdx, r11
    rdx = v7929;

    // 0x18126548a: add rsi, rdx
    rsi = t123;

    // 0x18126548d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7330;

    // 0x181265495: add rsi, rax
    rsi = v7961;

    // 0x181265498: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5461;

    // 0x18126549c: mov rax, rbx
    rax = v7983;

    // 0x18126549f: mov r11, qword ptr [rbp - 0x150]
    r11 = v4968;

    // 0x1812654a6: sub rax, r11
    rax = t124;

    // 0x1812654a9: mov rcx, r10
    rcx = v7747;

    // 0x1812654ac: or rcx, rdi
    rcx = v7997;

    // 0x1812654af: or rcx, r15
    rcx = t125;

    // 0x1812654b2: or rcx, rdx
    rcx = v8006;

    // 0x1812654b5: or rcx, qword ptr [rbp - 0x18]
    rcx = v8013;

    // 0x1812654b9: or rcx, r13
    rcx = v8020;

    // 0x1812654bc: imul rcx, rax
    rcx = t126;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    rax = t127;

    // 0x1812654c6: and al, byte ptr [rbp - 0xc0]
    rax = t128;

    // 0x1812654cc: movzx r8d, al
    r8 = t129;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    r8 = t130;

    // 0x1812654df: add rcx, r11
    rcx = t131;

    // 0x1812654e2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5225;

    // 0x1812654e9: sub rdi, r11
    rdi = t132;

    // 0x1812654ec: mov rax, qword ptr [rbp - 0x60]
    rax = v5212;

    // 0x1812654f0: sbb rax, rbx
    rax = t133;

    // 0x1812654f7: mov r9, r8
    r9 = v8053;

    // 0x1812654fa: imul r9, rax
    r9 = t134;

    // 0x1812654fe: imul r8, rdi
    r8 = t135;

    // 0x181265502: add r11, r8
    r11 = t136;

    // 0x181265505: mov r10, r9
    r10 = v8121;

    // 0x181265508: adc r10, rbx
    r10 = t137;

    // 0x181265512: mov rax, qword ptr [rbp - 0x98]
    rax = v2843;

    // 0x18126551f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v4993;

    // 0x181265526: sub rbx, r8
    rbx = t138;

    // 0x181265529: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5012;

    // 0x18126552d: sbb rdx, r9
    rdx = t139;

    // 0x181265530: imul rdx, r14
    rdx = v8179;

    // 0x181265538: imul rbx, r14
    rbx = v8169;

    // 0x18126553c: add r11, rbx
    r11 = t140;

    // 0x18126553f: adc r10, rdx
    r10 = t141;

    // 0x181265542: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3314;

    // 0x181265550: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3549;

    // 0x181265572: mov rax, qword ptr [rbp - 0x50]
    rax = v6071;

    // 0x181265586: mov rsi, r12
    rsi = v8244;

    // 0x181265589: or rsi, rax
    rsi = v8271;

    // 0x18126558c: or rsi, rdx
    rsi = v8296;

    // 0x18126558f: sub rdi, r8
    rdi = t142;

    // 0x181265592: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8100;

    // 0x181265596: sbb rdx, r9
    rdx = t143;

    // 0x181265599: sub rdi, rbx
    rdi = t144;

    // 0x18126559c: sbb rdx, qword ptr [rbp - 0x68]
    rdx = t145;

    // 0x1812655a4: mov rbx, rdx
    rbx = v8364;

    // 0x1812655a7: mov rax, rdi
    rax = v8348;

    // 0x1812655ad: add rdx, rbx
    rdx = v8368;

    // 0x1812655b0: add rax, r11
    rax = v8206;

    // 0x1812655b3: adc rdx, r10
    rdx = t146;

    // 0x1812655cb: mov r10, r13
    r10 = v8222;

    // 0x1812655ce: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5251;

    // 0x1812655e6: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5238;

    // 0x181265600: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7601;

    // 0x18126560b: mov rax, qword ptr [rbp - 0x20]
    rax = v7330;

    // 0x18126560f: or r8, rax
    r8 = v8478;

    // 0x181265612: imul rdx, r8
    rdx = v8468;

    // 0x181265616: imul r8, rcx
    r8 = v8460;

    // 0x181265628: mov rsi, rdx
    rsi = v8510;

    // 0x18126562b: or r15, qword ptr [rbp - 0xf8]
    r15 = v2813;

    // 0x181265632: or r15, qword ptr [rbp - 0x40]
    r15 = v7210;

    // 0x181265636: or r15, rax
    r15 = v8485;

    // 0x181265639: or r15, qword ptr [rbp - 0x18]
    r15 = v7558;

    // 0x18126563d: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2893;

    // 0x181265644: mov rax, rbx
    rax = v8548;

    // 0x181265647: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4383;

    // 0x181265651: or r15, qword ptr [rbp - 0x48]
    r15 = v6391;

    // 0x181265659: add r15, rcx
    r15 = v8552;

    // 0x18126565c: mov rax, qword ptr [rbp - 0x58]
    rax = v5461;

    // 0x181265660: mov r13, rax
    r13 = v8581;

    // 0x181265663: neg r13
    r13 = t147;

    // 0x18126566b: sbb rdx, rdx
    rdx = t148;

    // 0x181265675: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5277;

    // 0x18126567c: sub rdi, rax
    rdi = t149;

    // 0x181265684: mov rax, qword ptr [rbp - 0xd0]
    rax = v5264;

    // 0x18126568b: sbb rax, rsi
    rax = t150;

    // 0x181265695: mov r8, qword ptr [rbp - 8]
    r8 = v8053;

    // 0x181265699: mov r11, r8
    r11 = v8647;

    // 0x18126569c: imul r11, rax
    r11 = t151;

    // 0x1812656a0: mov rcx, rax
    rcx = v8628;

    // 0x1812656a3: imul r8, rdi
    r8 = t152;

    // 0x1812656ab: mov r9, rdi
    r9 = v8616;

    // 0x1812656ae: mov rax, r8
    rax = v8657;

    // 0x1812656b1: neg rax
    rax = t153;

    // 0x1812656b4: sbb rsi, r11
    rsi = t154;

    // 0x1812656b7: sub r13, r8
    r13 = t155;

    // 0x1812656ba: sbb rdx, r11
    rdx = t156;

    // 0x1812656bd: add rbx, r13
    rbx = v8692;

    // 0x1812656c0: mov rdi, rdx
    rdi = v8700;

    // 0x1812656c3: adc rdi, 0
    rdi = t157;

    // 0x1812656c7: imul rdi, r14
    rdi = v8718;

    // 0x1812656cb: imul rbx, r14
    rbx = v8708;

    // 0x1812656cf: sub rax, rbx
    rax = t158;

    // 0x1812656d2: sbb rsi, rdi
    rsi = t159;

    // 0x1812656d5: add rax, r9
    rax = t160;

    // 0x1812656d8: adc rsi, rcx
    rsi = t161;

    // 0x1812656ec: mov rcx, rsi
    rcx = v8758;

    // 0x1812656ef: mov r14, qword ptr [rbp - 0x50]
    r14 = v8271;

    // 0x1812656fb: add r9, r13
    r9 = t162;

    // 0x181265708: adc r13, rdx
    r13 = t163;

    // 0x18126570b: sub r9, rbx
    r9 = t164;

    // 0x18126570e: sbb r13, rdi
    r13 = t165;

    // 0x181265711: sub r9, r14
    r9 = v8805;

    // 0x181265714: sbb r13, rcx
    r13 = t166;

    // 0x181265721: add r8, r9
    r8 = t167;

    // 0x18126572e: adc r9, r13
    r9 = t168;

    // 0x181265739: sub rax, r14
    rax = v8750;

    // 0x18126573c: mov rdx, rsi
    rdx = v8758;

    // 0x18126573f: sbb rdx, rcx
    rdx = t169;

    // 0x181265742: sub rax, r8
    rax = v8865;

    // 0x181265745: sbb rdx, r9
    rdx = t170;

    // 0x181265748: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8296;

    // 0x181265750: mov r12, rdx
    r12 = v8901;

    // 0x181265756: or rdx, r12
    rdx = v8905;

    // 0x181265759: add rbx, qword ptr [rbp - 0x58]
    rbx = t171;

    // 0x18126575d: adc rdi, 0
    rdi = t172;

    // 0x181265768: add rbx, qword ptr [rbp - 8]
    rbx = t173;

    // 0x18126576c: adc rdi, r11
    rdi = t174;

    // 0x18126576f: add rbx, r14
    rbx = v8946;

    // 0x181265772: adc rdi, rcx
    rdi = t175;

    // 0x181265775: add rbx, r8
    rbx = v8962;

    // 0x181265778: adc rdi, r9
    rdi = t176;

    // 0x18126577b: add rbx, rax
    rbx = v8978;

    // 0x18126577e: adc rdi, rdx
    rdi = t177;

    // 0x18126578f: mov r12, r10
    r12 = v8434;

    // 0x18126579c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5575;

    // 0x1812657a3: sub rax, rdx
    rax = t178;

    // 0x1812657a6: mov r8, qword ptr [rbp - 0x70]
    r8 = v6688;

    // 0x1812657ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7385;

    // 0x1812657b2: sub rcx, rdx
    rcx = t179;

    // 0x1812657b5: sub rcx, rax
    rcx = v9054;

    // 0x1812657b8: mov rsi, rcx
    rsi = v9062;

    // 0x1812657c5: add rcx, rsi
    rcx = t180;

    // 0x1812657c8: add rdx, qword ptr [rbp - 0x88]
    rdx = t181;

    // 0x1812657cf: add rdx, rax
    rdx = v9082;

    // 0x1812657dc: add rax, rdx
    rax = t182;

    // 0x1812657df: mov r11, qword ptr [rbp - 0x20]
    r11 = v7330;

    // 0x1812657e7: add rax, rcx
    rax = v9100;

    // 0x1812657fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5981;

    // 0x1812657ff: imul rax, rcx
    rax = t183;

    // 0x18126580d: imul rdx, rcx
    rdx = t184;

    // 0x18126581b: add rcx, rdx
    rcx = t185;

    // 0x18126581e: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9149;

    // 0x181265823: sub rdx, rcx
    rdx = t186;

    // 0x181265830: add rsi, rdx
    rsi = t187;

    // 0x181265838: sub rdx, rsi
    rdx = v9161;

    // 0x181265845: add rdi, rdx
    rdi = t188;

    // 0x18126584c: sub rdx, rdi
    rdx = v9183;

    // 0x181265859: add r8, rdx
    r8 = t189;

    // 0x181265861: sub rdx, r8
    rdx = v9205;

    // 0x18126586e: add r9, rdx
    r9 = t190;

    // 0x181265876: sub rdx, r9
    rdx = v9227;

    // 0x181265883: add r10, rdx
    r10 = t191;

    // 0x18126588a: add rax, qword ptr [rbp - 0x128]
    rax = t192;

    // 0x181265891: add rax, rcx
    rax = t193;

    // 0x181265894: add rax, rsi
    rax = v9279;

    // 0x181265897: add rax, rdi
    rax = v9287;

    // 0x18126589a: add rax, r8
    rax = v9295;

    // 0x18126589d: add rax, r9
    rax = v9303;

    // 0x1812658a0: add rax, r10
    rax = v9311;

    // 0x1812658ad: add rcx, rax
    rcx = t194;

    // 0x1812658b0: add rcx, qword ptr [rbp - 0x38]
    rcx = t195;

    // 0x1812658bb: pop rbp
    rbp = v2057;

    // 0x18040162c: mov rsp, r12
    rsp = v9032;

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
    rcx = v7641;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7975;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8080;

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
    zmm1 = t196;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8573;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t197;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9387;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9385;

    // 0x180185aad: mov rdx, rcx
    rdx = v9385;

    // 0x180185ab0: imul rdx, rax
    rdx = t198;

    // 0x180185ab4: mov r15, rdx
    r15 = v9539;

    // 0x180185ab7: shr r15, 0x20
    r15 = t199;

    // 0x180185abb: mov rcx, rdx
    rcx = v9539;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t200;

    // 0x180185ac2: shr r15, cl
    r15 = t201;

    // 0x180185ac5: xor r15, rdx
    r15 = t202;

    // 0x180185ac8: imul r15, rax
    r15 = t203;

    // 0x180185acc: xor r15, rbx
    r15 = t204;

    // 0x180185ad9: imul rax, r15
    rax = t205;

    // 0x180185ae4: neg rax
    rax = t206;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t207;

    // 0x180185b00: neg rax
    rax = t208;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t209;

    // 0x180185b1c: neg rax
    rax = t210;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t211;

    // 0x180185b38: neg rax
    rax = t212;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t213;

    // 0x180185b57: xor r8, rbx
    r8 = t214;

    // 0x180185b5a: xor r8, rax
    r8 = t215;

    // 0x180185b67: imul rax, r15
    rax = t216;

    // 0x180185b72: sub r9, rax
    r9 = t217;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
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
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001feebf = t239;
    *(uint8_t*)0x7fff001feebe = t240;
    *(uint8_t*)0x7fff001feebd = t241;
    *(uint8_t*)0x7fff001feebc = t242;
    *(uint8_t*)0x7fff001feebb = t243;
    *(uint8_t*)0x7fff001feeba = t244;
    *(uint8_t*)0x7fff001feeb9 = t245;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t246;
    *(uint8_t*)0x7fff001feec6 = t247;
    *(uint8_t*)0x7fff001feec5 = t248;
    *(uint8_t*)0x7fff001feec4 = t249;
    *(uint8_t*)0x7fff001feec3 = t250;
    *(uint8_t*)0x7fff001feec2 = t251;
    *(uint8_t*)0x7fff001feec1 = t252;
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
    *(uint8_t*)0x7fff001feee7 = t253;
    *(uint8_t*)0x7fff001feee6 = t254;
    *(uint8_t*)0x7fff001feee5 = t255;
    *(uint8_t*)0x7fff001feee4 = t256;
    *(uint8_t*)0x7fff001feee3 = t257;
    *(uint8_t*)0x7fff001feee2 = t258;
    *(uint8_t*)0x7fff001feee1 = t259;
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
    *(uint8_t*)0x7fff001feeff = t260;
    *(uint8_t*)0x7fff001feefe = t261;
    *(uint8_t*)0x7fff001feefd = t262;
    *(uint8_t*)0x7fff001feefc = t263;
    *(uint8_t*)0x7fff001feefb = t264;
    *(uint8_t*)0x7fff001feefa = t265;
    *(uint8_t*)0x7fff001feef9 = t266;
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
    *(uint8_t*)0x7fff001fef0f = t267;
    *(uint8_t*)0x7fff001fef0e = t268;
    *(uint8_t*)0x7fff001fef0d = t269;
    *(uint8_t*)0x7fff001fef0c = t270;
    *(uint8_t*)0x7fff001fef0b = t271;
    *(uint8_t*)0x7fff001fef0a = t272;
    *(uint8_t*)0x7fff001fef09 = t273;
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
    *(uint8_t*)0x7fff001fef37 = t274;
    *(uint8_t*)0x7fff001fef36 = t275;
    *(uint8_t*)0x7fff001fef35 = t276;
    *(uint8_t*)0x7fff001fef34 = t277;
    *(uint8_t*)0x7fff001fef33 = t278;
    *(uint8_t*)0x7fff001fef32 = t279;
    *(uint8_t*)0x7fff001fef31 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef7f = t288;
    *(uint8_t*)0x7fff001fef7e = t289;
    *(uint8_t*)0x7fff001fef7d = t290;
    *(uint8_t*)0x7fff001fef7c = t291;
    *(uint8_t*)0x7fff001fef7b = t292;
    *(uint8_t*)0x7fff001fef7a = t293;
    *(uint8_t*)0x7fff001fef79 = t294;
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
    *(uint8_t*)0x7fff001fefbf = t295;
    *(uint8_t*)0x7fff001fefbe = t296;
    *(uint8_t*)0x7fff001fefbd = t297;
    *(uint8_t*)0x7fff001fefbc = t298;
    *(uint8_t*)0x7fff001fefbb = t299;
    *(uint8_t*)0x7fff001fefba = t300;
    *(uint8_t*)0x7fff001fefb9 = t301;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c1d05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180da9f5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180da9f70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18126442a: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181264451: cmp r13, rax
    *(bytes<0>*)<sym> = 0x36a4e4e9fb73127;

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
    *(bytes<0>*)<sym> = 0x36a4e4e9fb73128;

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
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126461b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3368;

    // 0x18126463d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfd3567e6bf8faafe;

    // 0x18126464b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x181264669: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3452;

    // 0x18126468e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xbf7543579b44f483;

    // 0x1812646a4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xbf7543579b44f484;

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
    *(uint8_t*)0x7fff001fedbf = t302;
    *(uint8_t*)0x7fff001fedbe = t303;
    *(uint8_t*)0x7fff001fedbd = t304;
    *(uint8_t*)0x7fff001fedbc = t305;
    *(uint8_t*)0x7fff001fedbb = t306;
    *(uint8_t*)0x7fff001fedba = t307;
    *(uint8_t*)0x7fff001fedb9 = t308;
    *(uint64_t*)0x7fff001fedb8 = v3580;

    // 0x1812646ed: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x93;
    *(uint8_t*)0x7fff001feda6 = 0xd9;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint8_t*)0x7fff001feda3 = 0xfc;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0xca;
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
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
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
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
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
    *(uint32_t*)0x7fff001fedf0 = 0x10;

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
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xec;
    *(uint64_t*)0x7fff001fed78 = v4501;

    // 0x181264985: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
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
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v4655;

    // 0x181264a7b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4829;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t309;

    // 0x181264a82: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t310;

    // 0x181264a90: cmp eax, 0x10
    *(bytes<0>*)<sym> = t311;

    // 0x181264a97: add ecx, esi
    *(bytes<0>*)<sym> = t312;

    // 0x181264aad: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t313;

    // 0x181264ab7: and r11d, esi
    *(bytes<0>*)<sym> = t314;

    // 0x181264aba: add r11d, r9d
    *(bytes<0>*)<sym> = t315;

    // 0x181264ae1: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t316;
    *(uint8_t*)0x7fff001fecd6 = t317;
    *(uint8_t*)0x7fff001fecd5 = t318;
    *(uint8_t*)0x7fff001fecd4 = t319;
    *(uint8_t*)0x7fff001fecd3 = t320;
    *(uint8_t*)0x7fff001fecd2 = t321;
    *(uint8_t*)0x7fff001fecd1 = t322;
    *(uint64_t*)0x7fff001fecd0 = v4993;

    // 0x181264aec: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v5012;

    // 0x181264b04: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t330;
    *(uint8_t*)0x7fff001fece6 = t331;
    *(uint8_t*)0x7fff001fece5 = t332;
    *(uint8_t*)0x7fff001fece4 = t333;
    *(uint8_t*)0x7fff001fece3 = t334;
    *(uint8_t*)0x7fff001fece2 = t335;
    *(uint8_t*)0x7fff001fece1 = t336;
    *(uint64_t*)0x7fff001fece0 = v4968;

    // 0x181264b24: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0xc4;
    *(uint8_t*)0x7fff001fecbe = 0x3d;
    *(uint8_t*)0x7fff001fecbd = 0x3f;
    *(uint8_t*)0x7fff001fecbc = 0x89;
    *(uint8_t*)0x7fff001fecbb = 0xd3;
    *(uint8_t*)0x7fff001fecba = 0x4a;
    *(uint8_t*)0x7fff001fecb9 = 0xfe;
    *(uint64_t*)0x7fff001fecb8 = v5078;

    // 0x181264b38: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x37;
    *(uint8_t*)0x7fff001fecae = 0x4c;
    *(uint8_t*)0x7fff001fecad = 0xab;
    *(uint8_t*)0x7fff001fecac = 0x1f;
    *(uint8_t*)0x7fff001fecab = 0xd7;
    *(uint8_t*)0x7fff001fecaa = 0x9;
    *(uint8_t*)0x7fff001feca9 = 0x34;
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
    *(uint8_t*)0x7fff001fee1f = t337;
    *(uint8_t*)0x7fff001fee1e = t338;
    *(uint8_t*)0x7fff001fee1d = t339;
    *(uint8_t*)0x7fff001fee1c = t340;
    *(uint8_t*)0x7fff001fee1b = t341;
    *(uint8_t*)0x7fff001fee1a = t342;
    *(uint8_t*)0x7fff001fee19 = t343;
    *(uint64_t*)0x7fff001fee18 = v5173;

    // 0x181264b76: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t344;
    *(uint8_t*)0x7fff001fecee = t345;
    *(uint8_t*)0x7fff001feced = t346;
    *(uint8_t*)0x7fff001fecec = t347;
    *(uint8_t*)0x7fff001feceb = t348;
    *(uint8_t*)0x7fff001fecea = t349;
    *(uint8_t*)0x7fff001fece9 = t350;
    *(uint64_t*)0x7fff001fece8 = v5186;

    // 0x181264b84: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t351;
    *(uint8_t*)0x7fff001fecf6 = t352;
    *(uint8_t*)0x7fff001fecf5 = t353;
    *(uint8_t*)0x7fff001fecf4 = t354;
    *(uint8_t*)0x7fff001fecf3 = t355;
    *(uint8_t*)0x7fff001fecf2 = t356;
    *(uint8_t*)0x7fff001fecf1 = t357;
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
    *(uint8_t*)0x7fff001fec97 = t358;
    *(uint8_t*)0x7fff001fec96 = t359;
    *(uint8_t*)0x7fff001fec95 = t360;
    *(uint8_t*)0x7fff001fec94 = t361;
    *(uint8_t*)0x7fff001fec93 = t362;
    *(uint8_t*)0x7fff001fec92 = t363;
    *(uint8_t*)0x7fff001fec91 = t364;
    *(uint64_t*)0x7fff001fec90 = v5290;

    // 0x181264c00: mov qword ptr [rbx + rsi], rdx
    *(uint64_t*)0x7fff001fec90 = v5323;

    // 0x181264c13: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v5348;

    // 0x181264c1a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v5367;

    // 0x181264c4d: mov ecx, esi
    *(bytes<0>*)<sym> = t379;

    // 0x181264c7b: mov ecx, esi
    *(bytes<0>*)<sym> = t380;

    // 0x181264ca7: mov ecx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x181264cbd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t382;
    *(uint8_t*)0x7fff001fed5e = t383;
    *(uint8_t*)0x7fff001fed5d = t384;
    *(uint8_t*)0x7fff001fed5c = t385;
    *(uint8_t*)0x7fff001fed5b = t386;
    *(uint8_t*)0x7fff001fed5a = t387;
    *(uint8_t*)0x7fff001fed59 = t388;
    *(uint64_t*)0x7fff001fed58 = v5575;

    // 0x181264ce0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x181264cf8: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t390;

    // 0x181264d08: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v5461;

    // 0x181264d25: mov ecx, esi
    *(bytes<0>*)<sym> = t398;

    // 0x181264d4c: cmp r12, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x181264d53: mov r9d, esi
    *(bytes<0>*)<sym> = t400;

    // 0x181264d56: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t400;

    // 0x181264d7f: mov ecx, esi
    *(bytes<0>*)<sym> = t401;

    // 0x181264d8e: and r9d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x181264d94: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint32_t*)0x7fff001fed88 = v5816;

    // 0x181264da7: cmp r11, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x181264dad: mov r9d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x181264db0: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t407;

    // 0x181264ddc: mov ecx, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x181264e0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x181264e21: and eax, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x181264e24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t410;
    *(uint8_t*)0x7fff001fedbe = t411;
    *(uint8_t*)0x7fff001fedbd = t412;
    *(uint8_t*)0x7fff001fedbc = t413;
    *(uint8_t*)0x7fff001fedbb = t414;
    *(uint8_t*)0x7fff001fedba = t415;
    *(uint8_t*)0x7fff001fedb9 = t416;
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
    *(bytes<0>*)<sym> = 0xbf16659dc9d61599;

    // 0x181264e76: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6071;

    // 0x181264e98: mov ecx, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x181264eaa: mov dword ptr [rcx + r8], esi
    *(uint32_t*)0x7fff001fec90 = 0x10;

    // 0x181264ec3: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x80;
    *(uint8_t*)0x7fff001fec92 = 0x2f;
    *(uint8_t*)0x7fff001fec91 = 0x27;
    *(uint64_t*)0x7fff001fec90 = v6144;

    // 0x181264edb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb480ea1df5762817;

    // 0x181264f07: mov ecx, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x181264f30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x583b46e75cab500;

    // 0x181264f39: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181264f5d: mov ecx, r14d
    *(bytes<0>*)<sym> = t408;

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
    *(uint8_t*)0x7fff001fecff = t417;
    *(uint8_t*)0x7fff001fecfe = t418;
    *(uint8_t*)0x7fff001fecfd = t419;
    *(uint8_t*)0x7fff001fecfc = t420;
    *(uint8_t*)0x7fff001fecfb = t421;
    *(uint8_t*)0x7fff001fecfa = t422;
    *(uint8_t*)0x7fff001fecf9 = t423;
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
    *(bytes<0>*)<sym> = t424;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t425;

    // 0x1812650a3: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t426;

    // 0x1812650df: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001ff1df = t372;
    *(uint8_t*)0x7fff001ff1de = t373;
    *(uint8_t*)0x7fff001ff1dd = t374;
    *(uint8_t*)0x7fff001ff1dc = t375;
    *(uint8_t*)0x7fff001ff1db = t376;
    *(uint8_t*)0x7fff001ff1da = t377;
    *(uint8_t*)0x7fff001ff1d9 = t378;
    *(uint8_t*)0x7fff001ff1d8 = t427;
    *(uint8_t*)0x7fff001ff1d7 = t365;
    *(uint8_t*)0x7fff001ff1d6 = t366;
    *(uint8_t*)0x7fff001ff1d5 = t367;
    *(uint8_t*)0x7fff001ff1d4 = t368;
    *(uint8_t*)0x7fff001ff1d3 = t369;
    *(uint8_t*)0x7fff001ff1d2 = t370;
    *(uint8_t*)0x7fff001ff1d1 = t371;
    *(uint128_t*)0x7fff001ff1d0 = v6720;

    // 0x1812650fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x41e2c671734a903;

    // 0x18126513e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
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
    *(bytes<0>*)<sym> = 0xecc23d43a2c68699;

    // 0x1812652d4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x84;
    *(uint8_t*)0x7fff001fee06 = 0x16;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0xe0;
    *(uint8_t*)0x7fff001fee03 = 0x6e;
    *(uint8_t*)0x7fff001fee02 = 0xb9;
    *(uint8_t*)0x7fff001fee01 = 0xac;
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
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v7490;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t435;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t436;

    // 0x18126535e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7558;

    // 0x181265377: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7601;

    // 0x18126537e: and eax, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x181265380: and eax, 1
    *(bytes<0>*)<sym> = t438;

    // 0x181265394: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t439;
    *(uint8_t*)0x7fff001fee46 = t440;
    *(uint8_t*)0x7fff001fee45 = t441;
    *(uint8_t*)0x7fff001fee44 = t442;
    *(uint8_t*)0x7fff001fee43 = t443;
    *(uint8_t*)0x7fff001fee42 = t444;
    *(uint8_t*)0x7fff001fee41 = t445;
    *(uint64_t*)0x7fff001fee40 = v7498;

    // 0x181265397: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t446;
    *(uint8_t*)0x7fff001feebe = t447;
    *(uint8_t*)0x7fff001feebd = t448;
    *(uint8_t*)0x7fff001feebc = t449;
    *(uint8_t*)0x7fff001feebb = t450;
    *(uint8_t*)0x7fff001feeba = t451;
    *(uint8_t*)0x7fff001feeb9 = t452;
    *(uint64_t*)0x7fff001feeb8 = v7641;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t400;

    // 0x1812654cc: movzx r8d, al
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t455;

    // 0x1812654d4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v8053;

    // 0x1812654f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t463;
    *(uint8_t*)0x7fff001fedd6 = t464;
    *(uint8_t*)0x7fff001fedd5 = t465;
    *(uint8_t*)0x7fff001fedd4 = t466;
    *(uint8_t*)0x7fff001fedd3 = t467;
    *(uint8_t*)0x7fff001fedd2 = t468;
    *(uint8_t*)0x7fff001fedd1 = t469;
    *(uint64_t*)0x7fff001fedd0 = v8100;

    // 0x181265534: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v8187;

    // 0x181265549: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t477;
    *(uint8_t*)0x7fff001feec6 = t478;
    *(uint8_t*)0x7fff001feec5 = t479;
    *(uint8_t*)0x7fff001feec4 = t480;
    *(uint8_t*)0x7fff001feec3 = t481;
    *(uint8_t*)0x7fff001feec2 = t482;
    *(uint8_t*)0x7fff001feec1 = t483;
    *(uint64_t*)0x7fff001feec0 = v7975;

    // 0x181265578: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8271;

    // 0x181265582: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8296;

    // 0x1812655b6: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t484;
    *(uint8_t*)0x7fff001feefe = t485;
    *(uint8_t*)0x7fff001feefd = t486;
    *(uint8_t*)0x7fff001feefc = t487;
    *(uint8_t*)0x7fff001feefb = t488;
    *(uint8_t*)0x7fff001feefa = t489;
    *(uint8_t*)0x7fff001feef9 = t490;
    *(uint64_t*)0x7fff001feef8 = v8080;

    // 0x1812655bd: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t491;
    *(uint8_t*)0x7fff001fef8e = t492;
    *(uint8_t*)0x7fff001fef8d = t493;
    *(uint8_t*)0x7fff001fef8c = t494;
    *(uint8_t*)0x7fff001fef8b = t495;
    *(uint8_t*)0x7fff001fef8a = t496;
    *(uint8_t*)0x7fff001fef89 = t497;
    *(uint64_t*)0x7fff001fef88 = v8393;

    // 0x1812655c4: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t498;
    *(uint8_t*)0x7fff001fef86 = t499;
    *(uint8_t*)0x7fff001fef85 = t500;
    *(uint8_t*)0x7fff001fef84 = t501;
    *(uint8_t*)0x7fff001fef83 = t502;
    *(uint8_t*)0x7fff001fef82 = t503;
    *(uint8_t*)0x7fff001fef81 = t504;
    *(uint64_t*)0x7fff001fef80 = v8385;

    // 0x18126566e: mov qword ptr [r10 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v8518;

    // 0x18126568e: mov qword ptr [r10 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8502;

    // 0x1812656a7: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t505;
    *(uint8_t*)0x7fff001fee2e = t506;
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2c = t508;
    *(uint8_t*)0x7fff001fee2b = t509;
    *(uint8_t*)0x7fff001fee2a = t510;
    *(uint8_t*)0x7fff001fee29 = t511;
    *(uint64_t*)0x7fff001fee28 = v8657;

    // 0x181265761: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8573;

    // 0x181265781: mov qword ptr [r10 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t512;
    *(uint8_t*)0x7fff001fefce = t513;
    *(uint8_t*)0x7fff001fefcd = t514;
    *(uint8_t*)0x7fff001fefcc = t515;
    *(uint8_t*)0x7fff001fefcb = t516;
    *(uint8_t*)0x7fff001fefca = t517;
    *(uint8_t*)0x7fff001fefc9 = t518;
    *(uint64_t*)0x7fff001fefc8 = v9002;

    // 0x181265788: mov qword ptr [r10 + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = t519;
    *(uint8_t*)0x7fff001fefc6 = t520;
    *(uint8_t*)0x7fff001fefc5 = t521;
    *(uint8_t*)0x7fff001fefc4 = t522;
    *(uint8_t*)0x7fff001fefc3 = t523;
    *(uint8_t*)0x7fff001fefc2 = t524;
    *(uint8_t*)0x7fff001fefc1 = t525;
    *(uint64_t*)0x7fff001fefc0 = v8994;

    // 0x1812657ea: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint8_t*)0x7fff001fefdc = t529;
    *(uint8_t*)0x7fff001fefdb = t530;
    *(uint8_t*)0x7fff001fefda = t531;
    *(uint8_t*)0x7fff001fefd9 = t532;
    *(uint64_t*)0x7fff001fefd8 = v9114;

    // 0x18040162f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x180401634;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t533;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t534;

    // 0x18040163c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x180401641;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t535;
    *(uint8_t*)0x7fff001feff6 = t536;
    *(uint8_t*)0x7fff001feff5 = t537;
    *(uint8_t*)0x7fff001feff4 = t538;
    *(uint8_t*)0x7fff001feff3 = t539;
    *(uint8_t*)0x7fff001feff2 = t540;
    *(uint8_t*)0x7fff001feff1 = t541;
    *(uint64_t*)0x7fff001feff0 = v9393;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t542;
    *(uint8_t*)0x7fff001fefee = t543;
    *(uint8_t*)0x7fff001fefed = t544;
    *(uint8_t*)0x7fff001fefec = t545;
    *(uint8_t*)0x7fff001fefeb = t546;
    *(uint8_t*)0x7fff001fefea = t547;
    *(uint8_t*)0x7fff001fefe9 = t548;
    *(uint64_t*)0x7fff001fefe8 = v9397;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9407;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v9413;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t556;
    *(uint8_t*)0x7fff001fefd6 = t557;
    *(uint8_t*)0x7fff001fefd5 = t558;
    *(uint8_t*)0x7fff001fefd4 = t559;
    *(uint8_t*)0x7fff001fefd3 = t560;
    *(uint8_t*)0x7fff001fefd2 = t561;
    *(uint8_t*)0x7fff001fefd1 = t562;
    *(uint64_t*)0x7fff001fefd0 = v9371;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t563;
    *(uint8_t*)0x7fff001fefce = t564;
    *(uint8_t*)0x7fff001fefcd = t565;
    *(uint8_t*)0x7fff001fefcc = t566;
    *(uint8_t*)0x7fff001fefcb = t567;
    *(uint8_t*)0x7fff001fefca = t568;
    *(uint8_t*)0x7fff001fefc9 = t569;
    *(uint64_t*)0x7fff001fefc8 = v9405;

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
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;
```
