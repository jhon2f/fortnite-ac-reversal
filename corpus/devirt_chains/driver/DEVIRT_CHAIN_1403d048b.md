# Devirtualized pseudocode — chain driver_1403d048b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d048b` |
| seed | `0x8b0d6df664f6bde7` |
| insns_emulated | `4000` |
| expected_insns | `1505` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfafed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6542 |
| stmts after lifting | 3147 |
| constant-only writes before fold | 1790 |
| constant-only writes after fold  | 1790 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 1019 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff058
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfafef
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2840)
    t2 = (v2947 + v2049)
    t3 = (v3190 + v2844)
    t4 = (v3205 + v3197)
    t5 = (v3240 + v2844)
    t6 = (v3255 + v3247)
    t7 = (v3167 + v3306)
    t8 = (v4566 ^ v4562)
    t9 = (v4568 * v4562)
   t10 = (v4579 >> 0x3c)
   t11 = (v4599 >> 0x20)
   t12 = (v4601 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t13 = (v4608 ^ v4575)
   t14 = (v4631 * v4562)
   t15 = (v4644 ^ v4642)
   t16 = (v4646 * v4642)
   t17 = (v4657 >> 0x3c)
   t18 = (v4666 >> 0x20)
   t19 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
   t20 = (v4684 ^ v4682)
   t21 = (v4686 * v4682)
   t22 = (v4697 >> 0x3c)
   t23 = (v4706 >> 0x20)
   t24 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t25 = (v4675 ^ v4653)
   t26 = (v4722 * v4642)
   t27 = (v4715 ^ v4693)
   t28 = (v4733 * v4682)
   t29 = (v4564 ^ v4744)
   t30 = (v4746 * v4744)
   t31 = (v4757 >> 0x3c)
   t32 = (v4766 >> 0x20)
   t33 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t34 = (v4775 ^ v4753)
   t35 = (v4782 * v4744)
   t36 = (v4729 ^ v4638)
   t37 = (v4740 ^ v4638)
   t38 = (v4789 ^ v4638)
   t39 = concat(0x0, ((v4869 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v4869 == 1) ? 0x1 : 0x0))
   t41 = (v4888 ^ v4833)
   t42 = concat(0x0, ((v4902 == 0) ? 0x1 : 0x0))
   t43 = (v4917 ^ v4826)
   t44 = concat(0x0, ((v4931 == 0) ? 0x1 : 0x0))
   t45 = (v4926 | v4897)
   t46 = concat(0x0, ((v4958 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4990)
   t48 = (v5009 + v5011)
   t49 = (v5882 * v5013)
   t50 = (v5899 - v5884)
   t51 = (v5920 - v5797)
   t52 = (v6415 ^ v6413)
   t53 = (v6417 * v6413)
   t54 = (v6428 >> 0x3c)
   t55 = (v6437 >> 0x20)
   t56 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
   t57 = (v6446 ^ v6424)
   t58 = (v6466 ^ v6462)
   t59 = (v6468 * v6462)
   t60 = (v6479 >> 0x3c)
   t61 = (v6488 >> 0x20)
   t62 = (v6490 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
   t63 = (v6460 * v6413)
   t64 = (v6504 ^ v4638)
   t65 = (v6497 ^ v6475)
   t66 = (v6528 * v6462)
   t67 = (v6541 ^ v6539)
   t68 = (v6543 * v6539)
   t69 = (v6554 >> 0x3c)
   t70 = (v6563 >> 0x20)
   t71 = (v6565 >> (zext<64>(extract<7:0>(v6556)) & 0x3f))
   t72 = (v6572 ^ v6550)
   t73 = (v6579 * v6539)
   t74 = (v6586 ^ v6535)
   t75 = (v6599 ^ v6597)
   t76 = (v6601 * v6597)
   t77 = (v6612 >> 0x3c)
   t78 = (v6621 >> 0x20)
   t79 = (v6623 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
   t80 = (v6637 ^ v6590)
   t81 = (v6630 ^ v6608)
   t82 = (v6646 * v6597)
   t83 = (v6653 ^ v6535)
   t84 = (v6664 ^ v6657)
   t85 = (v6666 | v6639)
   t86 = (v6682 ^ v6680)
   t87 = (v6684 * v6680)
   t88 = (v6695 >> 0x3c)
   t89 = (v6704 >> 0x20)
   t90 = (v6706 >> (zext<64>(extract<7:0>(v6697)) & 0x3f))
   t91 = (v6713 ^ v6691)
   t92 = (v6720 * v6680)
   t93 = (v6727 ^ v6535)
   t94 = (v6738 ^ v6731)
   t95 = (v6747 + v6515)
   t96 = (v6749 * v5880)
   t97 = (v6798 - v6757)
   t98 = (v6740 | v6673)
   t99 = concat(0x0, ((v6824 == 1) ? 0x1 : 0x0))
  t100 = (v6830 ^ v6828)
  t101 = (v6832 * v6828)
  t102 = (v6843 >> 0x3c)
  t103 = (v6852 >> 0x20)
  t104 = (v6854 >> (zext<64>(extract<7:0>(v6845)) & 0x3f))
  t105 = (v6861 ^ v6839)
  t106 = (v6868 * v6828)
  t107 = (v6875 ^ v6535)
  t108 = (v6905 - v6897)
  t109 = (v6915 + v6907)
  t110 = (v7081 - v6947)
  t111 = (v7108 - v7106)
  t112 = (v7488 - v6947)
  t113 = (v7519 + v7511)
  t114 = (v7569 - v7561)
  t115 = (v6947 + v2985)
  t116 = (v7611 + v7603)
  t117 = (v7677 * v7679)
  t118 = (v7681 + v7687)
  t119 = (v7697 + v7695)
  t120 = (v7705 * v7713)
  t121 = (v7695 - v7715)
  t122 = (v7687 + v7745)
  t123 = (v7761 * v7679)
  t124 = (v7763 + v7745)
  t125 = (v7745 + v7679)
  t126 = (v7738 + v7753)
  t127 = (v7794 + v7753)
  t128 = (v7827 + v7753)
  t129 = (v7767 - v7842)
  t130 = (v7844 - v7670)
  t131 = (v7801 - v7842)
  t132 = (v7860 - v7670)
  t133 = (v7876 + v7715)
  t134 = (v8044 + v8036)
  t135 = (v8088 + v8096)
  t136 = (v8106 * v8096)
  t137 = (v8098 + v8112)
  t138 = (v8114 * v7713)
  t139 = (v8112 - v8116)
  t140 = (v8120 + v8128)
  t141 = (v8130 - v7842)
  t142 = (v8132 - v8079)
  t143 = (v8108 + v8120)
  t144 = (v8148 - v7842)
  t145 = (v8156 - v8079)
  t146 = (v8098 + v8120)
  t147 = (v8120 - v8079)
  t148 = (v8188 + v8116)
  t149 = (v8256 - v7842)
  t150 = (v8258 + v8266)
  t151 = (v8284 + v8318)
  t152 = (v8381 + v8373)
  t153 = concat(extract<63:8>(v8397), 0x1)
  t154 = (v8523 - v7842)
  t155 = (v8592 * v8525)
  t156 = zext<?>(v8640)
  t157 = zext<?>(v8648)
  t158 = zext<?>(v8655)
  t159 = (v8599 + v8621)
  t160 = (v8692 - v8674)
  t161 = (v8694 + v8713)
  t162 = (v8715 * v7713)
  t163 = zext<?>(v8740)
  t164 = zext<?>(v8743)
  t165 = zext<?>(v8751)
  t166 = zext<?>(v8759)
  t167 = (v8767 >> 0x17)
  t168 = zext<?>(v8776)
  t169 = zext<?>(v8779)
  t170 = zext<?>(v8798)
  t171 = zext<?>(v8801)
  t172 = concat(0x0, (((~(v8818) & ~(v8822)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v8835) & ~(v8839)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v8860)
  t175 = zext<?>(v8871)
  t176 = zext<?>(v8879)
  t177 = zext<?>(v8888)
  t178 = zext<?>(v8897)
  t179 = (v8889 << 0x17)
  t180 = (v8760 | v8905)
  t181 = (v8919 >> 0x2e)
  t182 = zext<?>(v8939)
  t183 = concat(0x0, (((~(v8956) & ~(v8960)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v8964)
  t185 = concat(0x0, ((v8985 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v8989)
  t187 = zext<?>(v8997)
  t188 = concat(0x0, (((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v9087)
  t190 = zext<?>(v9096)
  t191 = concat(0x0, ((v9117 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v9121)
  t193 = zext<?>(v9129)
  t194 = zext<?>(v9137)
  t195 = zext<?>(v9146)
  t196 = zext<?>(v9155)
  t197 = zext<?>(v9164)
  t198 = (v9173 & v8912)
  t199 = (v9165 << 0x2e)
  t200 = (v8713 - v9189)
  t201 = (v9199 - v9201)
  t202 = (v9175 + v9203)
  t203 = (v9211 + v9182)
  t204 = (v9191 + v8694)
  t205 = (v9337 + v9203)
  t206 = (v9375 + v9368)
  t207 = (v9429 + v9203)
  t208 = (v9438 + v9446)
  t209 = (v9189 + v9201)
  t210 = (v9541 + v9533)
  t211 = (v9588 * v4991)
  t212 = (v9596 + v9586)
  t213 = -(v9600)
  t214 = (v9760 | v4904)
  t215 = (v9769 | v9762)
  t216 = (v9805 * v9803)
  t217 = (v9811 + v9807)
  t218 = (v9838 - v9840)
  t219 = (v9865 - v9840)
  t220 = (v9867 + v4172)
  t221 = (v9951 - v9436)
  t222 = (v9984 + v9436)
  t223 = (v9963 - v9984)
  t224 = (v9982 - v9984)
  t225 = (v10053 - v10051)
  t226 = (v10078 - v10063)
  t227 = (v10094 + v10086)
  t228 = (v10063 + v10051)
  t229 = (v10055 - v10063)
  t230 = (v10305 + v5901)
  t231 = (v10321 - v10323)
  t232 = (v5164 + v5922)
  t233 = (v10369 + v7337)
  t234 = (v10379 + v10323)
  t235 = (v10462 - v10460)
  t236 = (v10472 + v10464)
  t237 = (v10494 - v10486)
  t238 = (v10486 + v2985)
  t239 = (v10512 + v10504)
  t240 = (v10547 * v10549)
  t241 = (v10555 * v10549)
  t242 = (v10561 + v10557)
  t243 = (v10583 + v10575)
  t244 = (v10605 + v10597)
  t245 = (v10627 + v10619)
  t246 = (v10649 + v10641)
  t247 = (v10671 + v10663)
  t248 = (v10551 + v3050)
  t249 = (v10741 + v10733)
  t250 = (v10743 + v7647)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v2792)
  t336 = extract<55:48>(v2792)
  t337 = extract<47:40>(v2792)
  t338 = extract<39:32>(v2792)
  t339 = extract<31:24>(v2792)
  t340 = extract<23:16>(v2792)
  t341 = extract<15:8>(v2792)
  t342 = extract<63:56>(v2966)
  t343 = extract<55:48>(v2966)
  t344 = extract<47:40>(v2966)
  t345 = extract<39:32>(v2966)
  t346 = extract<31:24>(v2966)
  t347 = extract<23:16>(v2966)
  t348 = extract<15:8>(v2966)
  t349 = extract<63:56>(v2998)
  t350 = extract<55:48>(v2998)
  t351 = extract<47:40>(v2998)
  t352 = extract<39:32>(v2998)
  t353 = extract<31:24>(v2998)
  t354 = extract<23:16>(v2998)
  t355 = extract<15:8>(v2998)
  t356 = extract<63:56>(v3011)
  t357 = extract<55:48>(v3011)
  t358 = extract<47:40>(v3011)
  t359 = extract<39:32>(v3011)
  t360 = extract<31:24>(v3011)
  t361 = extract<23:16>(v3011)
  t362 = extract<15:8>(v3011)
  t363 = extract<63:56>(v3037)
  t364 = extract<55:48>(v3037)
  t365 = extract<47:40>(v3037)
  t366 = extract<39:32>(v3037)
  t367 = extract<31:24>(v3037)
  t368 = extract<23:16>(v3037)
  t369 = extract<15:8>(v3037)
  t370 = extract<63:56>(v3063)
  t371 = extract<55:48>(v3063)
  t372 = extract<47:40>(v3063)
  t373 = extract<39:32>(v3063)
  t374 = extract<31:24>(v3063)
  t375 = extract<23:16>(v3063)
  t376 = extract<15:8>(v3063)
  t377 = extract<63:56>(v3089)
  t378 = extract<55:48>(v3089)
  t379 = extract<47:40>(v3089)
  t380 = extract<39:32>(v3089)
  t381 = extract<31:24>(v3089)
  t382 = extract<23:16>(v3089)
  t383 = extract<15:8>(v3089)
  t384 = extract<63:56>(v3115)
  t385 = extract<55:48>(v3115)
  t386 = extract<47:40>(v3115)
  t387 = extract<39:32>(v3115)
  t388 = extract<31:24>(v3115)
  t389 = extract<23:16>(v3115)
  t390 = extract<15:8>(v3115)
  t391 = extract<63:56>(v3128)
  t392 = extract<55:48>(v3128)
  t393 = extract<47:40>(v3128)
  t394 = extract<39:32>(v3128)
  t395 = extract<31:24>(v3128)
  t396 = extract<23:16>(v3128)
  t397 = extract<15:8>(v3128)
  t398 = extract<63:56>(v3325)
  t399 = extract<55:48>(v3325)
  t400 = extract<47:40>(v3325)
  t401 = extract<39:32>(v3325)
  t402 = extract<31:24>(v3325)
  t403 = extract<23:16>(v3325)
  t404 = extract<15:8>(v3325)
  t405 = extract<63:56>(v4638)
  t406 = extract<55:48>(v4638)
  t407 = extract<47:40>(v4638)
  t408 = extract<39:32>(v4638)
  t409 = extract<31:24>(v4638)
  t410 = extract<23:16>(v4638)
  t411 = extract<15:8>(v4638)
  t412 = (v4840 - v4847)
  t413 = extract<63:56>(v4960)
  t414 = extract<55:48>(v4960)
  t415 = extract<47:40>(v4960)
  t416 = extract<39:32>(v4960)
  t417 = extract<31:24>(v4960)
  t418 = extract<23:16>(v4960)
  t419 = extract<15:8>(v4960)
  t420 = (extract<31:0>(v4886) & extract<31:0>(v4988))
  t421 = extract<63:56>(v4991)
  t422 = extract<55:48>(v4991)
  t423 = extract<47:40>(v4991)
  t424 = extract<39:32>(v4991)
  t425 = extract<31:24>(v4990)
  t426 = extract<23:16>(v4990)
  t427 = extract<15:8>(v4990)
  t428 = extract<63:56>(v5013)
  t429 = extract<55:48>(v5013)
  t430 = extract<47:40>(v5013)
  t431 = extract<39:32>(v5013)
  t432 = extract<31:24>(v5013)
  t433 = extract<23:16>(v5013)
  t434 = extract<15:8>(v5013)
  t435 = extract<63:56>(v5884)
  t436 = extract<55:48>(v5884)
  t437 = extract<47:40>(v5884)
  t438 = extract<39:32>(v5884)
  t439 = extract<31:24>(v5884)
  t440 = extract<23:16>(v5884)
  t441 = extract<15:8>(v5884)
  t442 = extract<63:56>(v5901)
  t443 = extract<55:48>(v5901)
  t444 = extract<47:40>(v5901)
  t445 = extract<39:32>(v5901)
  t446 = extract<31:24>(v5901)
  t447 = extract<23:16>(v5901)
  t448 = extract<15:8>(v5901)
  t449 = extract<63:56>(v5922)
  t450 = extract<55:48>(v5922)
  t451 = extract<47:40>(v5922)
  t452 = extract<39:32>(v5922)
  t453 = extract<31:24>(v5922)
  t454 = extract<23:16>(v5922)
  t455 = extract<15:8>(v5922)
  t456 = extract<63:56>((v5164 + v5922))
  t457 = extract<55:48>((v5164 + v5922))
  t458 = extract<47:40>((v5164 + v5922))
  t459 = extract<39:32>((v5164 + v5922))
  t460 = extract<31:24>((v5164 + v5922))
  t461 = extract<23:16>((v5164 + v5922))
  t462 = extract<15:8>((v5164 + v5922))
  t463 = extract<63:56>(v6508)
  t464 = extract<55:48>(v6508)
  t465 = extract<47:40>(v6508)
  t466 = extract<39:32>(v6508)
  t467 = extract<31:24>(v6508)
  t468 = extract<23:16>(v6508)
  t469 = extract<15:8>(v6508)
  t470 = extract<63:56>(v6879)
  t471 = extract<55:48>(v6879)
  t472 = extract<47:40>(v6879)
  t473 = extract<39:32>(v6879)
  t474 = extract<31:24>(v6879)
  t475 = extract<23:16>(v6879)
  t476 = extract<15:8>(v6879)
  t477 = extract<63:56>(v7647)
  t478 = extract<55:48>(v7647)
  t479 = extract<47:40>(v7647)
  t480 = extract<39:32>(v7647)
  t481 = extract<31:24>(v7647)
  t482 = extract<23:16>(v7647)
  t483 = extract<15:8>(v7647)
  t484 = extract<63:56>(v8058)
  t485 = extract<55:48>(v8058)
  t486 = extract<47:40>(v8058)
  t487 = extract<39:32>(v8058)
  t488 = extract<31:24>(v8058)
  t489 = extract<23:16>(v8058)
  t490 = extract<15:8>(v8058)
  t491 = extract<63:56>(v8397)
  t492 = extract<55:48>(v8397)
  t493 = extract<47:40>(v8397)
  t494 = extract<39:32>(v8397)
  t495 = extract<31:24>(v8397)
  t496 = extract<23:16>(v8397)
  t497 = extract<15:8>(v8397)
  t498 = (0x8a765cbf | extract<31:0>(v8638))
  t499 = extract<31:0>((v8634 + v8638))
  t500 = (v8648 - v8640)
  t501 = extract<63:56>(v8694)
  t502 = extract<55:48>(v8694)
  t503 = extract<47:40>(v8694)
  t504 = extract<39:32>(v8694)
  t505 = extract<31:24>(v8694)
  t506 = extract<23:16>(v8694)
  t507 = extract<15:8>(v8694)
  t508 = extract<63:56>(v8723)
  t509 = extract<55:48>(v8723)
  t510 = extract<47:40>(v8723)
  t511 = extract<39:32>(v8723)
  t512 = extract<31:24>(v8723)
  t513 = extract<23:16>(v8723)
  t514 = extract<15:8>(v8723)
  t515 = extract<31:0>(v8651)
  t516 = (v8740 & 0x7fffff)
  t517 = (v8648 & 0x7fffff)
  t518 = (v8655 & 0x7fffff)
  t519 = extract<31:0>(v8769)
  t520 = (v8776 & 0x7fffff)
  t521 = extract<31:0>((v8791 + v8769))
  t522 = (extract<31:0>(v8769) | 0x2f678f14)
  t523 = (v8743 - v8751)
  t524 = (v8759 - v8751)
  t525 = (v8798 + extract<31:0>(v8824))
  t526 = (v8860 & 0x7fffff)
  t527 = (v8860 - v8801)
  t528 = (v8879 - extract<31:0>(v8841))
  t529 = (0x7fffff & v8888)
  t530 = (0x19c5e | extract<31:0>(v8921))
  t531 = (v8779 - v8871)
  t532 = (0x2f678f14 + extract<31:0>(v8824))
  t533 = (v8964 & 0x7fffff)
  t534 = (extract<31:0>(v8987) & extract<31:0>(v8824))
  t535 = (v8989 | extract<31:0>(v8962))
  t536 = (v8897 - v8871)
  t537 = extract<63:56>(v9022)
  t538 = extract<55:48>(v9022)
  t539 = extract<47:40>(v9022)
  t540 = extract<39:32>(v9022)
  t541 = extract<31:24>(v9022)
  t542 = extract<23:16>(v9022)
  t543 = extract<15:8>(v9022)
  t544 = extract<63:56>(v9035)
  t545 = extract<55:48>(v9035)
  t546 = extract<47:40>(v9035)
  t547 = extract<39:32>(v9035)
  t548 = extract<31:24>(v9035)
  t549 = extract<23:16>(v9035)
  t550 = extract<15:8>(v9035)
  t551 = extract<63:56>(v9048)
  t552 = extract<55:48>(v9048)
  t553 = extract<47:40>(v9048)
  t554 = extract<39:32>(v9048)
  t555 = extract<31:24>(v9048)
  t556 = extract<23:16>(v9048)
  t557 = extract<15:8>(v9048)
  t558 = extract<63:56>(v8664)
  t559 = extract<55:48>(v8664)
  t560 = extract<47:40>(v8664)
  t561 = extract<39:32>(v8664)
  t562 = extract<31:24>(v8664)
  t563 = extract<23:16>(v8664)
  t564 = extract<15:8>(v8664)
  t565 = (v8801 + extract<31:0>(v8841))
  t566 = -(v9087)
  t567 = (v9096 & 0x7fffff)
  t568 = (extract<31:0>(v9119) & extract<31:0>(v8841))
  t569 = (v9121 | extract<31:0>(v9085))
  t570 = (v9129 + v8939)
  t571 = (0x19c5e + extract<31:0>(v8921))
  t572 = (v9146 + v8997)
  t573 = (v9155 - v9137)
  t574 = extract<63:56>(v9557)
  t575 = extract<55:48>(v9557)
  t576 = extract<47:40>(v9557)
  t577 = extract<39:32>(v9557)
  t578 = extract<31:24>(v9557)
  t579 = extract<23:16>(v9557)
  t580 = extract<15:8>(v9557)
  t581 = extract<63:56>(v9739)
  t582 = extract<55:48>(v9739)
  t583 = extract<47:40>(v9739)
  t584 = extract<39:32>(v9739)
  t585 = extract<31:24>(v9739)
  t586 = extract<23:16>(v9739)
  t587 = extract<15:8>(v9739)
  t588 = extract<63:56>(v9923)
  t589 = extract<55:48>(v9923)
  t590 = extract<47:40>(v9923)
  t591 = extract<39:32>(v9923)
  t592 = extract<31:24>(v9923)
  t593 = extract<23:16>(v9923)
  t594 = extract<15:8>(v9923)
  t595 = extract<63:56>(v10032)
  t596 = extract<55:48>(v10032)
  t597 = extract<47:40>(v10032)
  t598 = extract<39:32>(v10032)
  t599 = extract<31:24>(v10032)
  t600 = extract<23:16>(v10032)
  t601 = extract<15:8>(v10032)
  t602 = extract<63:56>(v10146)
  t603 = extract<55:48>(v10146)
  t604 = extract<47:40>(v10146)
  t605 = extract<39:32>(v10146)
  t606 = extract<31:24>(v10146)
  t607 = extract<23:16>(v10146)
  t608 = extract<15:8>(v10146)
  t609 = extract<63:56>(v10441)
  t610 = extract<55:48>(v10441)
  t611 = extract<47:40>(v10441)
  t612 = extract<39:32>(v10441)
  t613 = extract<31:24>(v10441)
  t614 = extract<23:16>(v10441)
  t615 = extract<15:8>(v10441)
  t616 = extract<63:56>(v10528)
  t617 = extract<55:48>(v10528)
  t618 = extract<47:40>(v10528)
  t619 = extract<39:32>(v10528)
  t620 = extract<31:24>(v10528)
  t621 = extract<23:16>(v10528)
  t622 = extract<15:8>(v10528)
  t623 = extract<7:0>(v10819)
  t624 = (0x2 * extract<7:0>(v10819))
  t625 = (0x3 * extract<7:0>(v10819))
  t626 = (0x4 * extract<7:0>(v10819))
  t627 = (0x5 * extract<7:0>(v10819))
  t628 = (0x6 * extract<7:0>(v10819))
  t629 = (0x7 * extract<7:0>(v10819))
  t630 = (0x8 * extract<7:0>(v10819))
  t631 = (0x9 * extract<7:0>(v10819))
  t632 = (0xa * extract<7:0>(v10819))
  t633 = (0xb * extract<7:0>(v10819))
  t634 = (0xc * extract<7:0>(v10819))
  t635 = (0xd * extract<7:0>(v10819))
  t636 = (0xe * extract<7:0>(v10819))
  t637 = (0xf * extract<7:0>(v10819))
  t638 = (0x10 * extract<7:0>(v10819))
  t639 = (0x11 * extract<7:0>(v10819))
  t640 = (0x12 * extract<7:0>(v10819))
  t641 = (0x13 * extract<7:0>(v10819))
  t642 = (0x14 * extract<7:0>(v10819))
  t643 = (0x15 * extract<7:0>(v10819))
  t644 = (0x16 * extract<7:0>(v10819))
  t645 = (0x17 * extract<7:0>(v10819))
  t646 = (0x18 * extract<7:0>(v10819))
  t647 = (0x19 * extract<7:0>(v10819))
  t648 = (0x1a * extract<7:0>(v10819))
  t649 = (0x1b * extract<7:0>(v10819))
  t650 = (0x1c * extract<7:0>(v10819))
  t651 = (0x1d * extract<7:0>(v10819))
  t652 = (0x1e * extract<7:0>(v10819))
  t653 = (0x1f * extract<7:0>(v10819))
  t654 = (0x20 * extract<7:0>(v10819))
  t655 = (0x21 * extract<7:0>(v10819))
  t656 = (0x22 * extract<7:0>(v10819))
  t657 = (0x23 * extract<7:0>(v10819))
  t658 = (0x24 * extract<7:0>(v10819))
  t659 = (0x25 * extract<7:0>(v10819))
  t660 = (0x26 * extract<7:0>(v10819))
  t661 = (0x27 * extract<7:0>(v10819))
  t662 = (0x28 * extract<7:0>(v10819))
  t663 = (0x29 * extract<7:0>(v10819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401820a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c49d77: mov rbp, rsp
    rbp = v2770;

    // 0x141c49d81: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c49d90: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141c49dc7: mov rax, rcx
    rax = v2792;

    // 0x141c49dca: sub rax, r14
    rax = t1;

    // 0x141c49dcd: mov rcx, r11
    rcx = v2838;

    // 0x141c49e05: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c49e1b: mov rdx, r8
    rdx = v2909;

    // 0x141c49e3c: add rdx, qword ptr [r12 + 0x170]
    rdx = t2;

    // 0x141c49e4b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141c49e56: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141c49e62: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c49e7a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c49e86: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c49e95: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c49ea1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141c49eb0: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141c49ecb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c49eda: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c49f07: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c49f1f: add rcx, rax
    rcx = t3;

    // 0x141c49f2c: add rdx, rcx
    rdx = t4;

    // 0x141c49f46: add rcx, rax
    rcx = t5;

    // 0x141c49f53: add rax, rcx
    rax = t6;

    // 0x141c49f6f: mov r10, r14
    r10 = v2840;

    // 0x141c49f8b: add rdi, rax
    rdi = t7;

    // 0x141c49fc0: mov rdi, rcx
    rdi = v3391;

    // 0x141c49fd4: mov r14, rbx
    r14 = v2805;

    // 0x141c49fe5: mov rax, rdx
    rax = v3430;

    // 0x141c49fe8: mov rsi, rdx
    rsi = v3430;

    // 0x141c49ffb: mov rax, r8
    rax = v2909;

    // 0x141c4a001: mov rbx, r10
    rbx = v3297;

    // 0x141c4a007: mov r10, rax
    r10 = v3462;

    // 0x141c4a021: mov r9, rcx
    r9 = v3494;

    // 0x141c4a024: add rax, rdx
    rax = v3484;

    // 0x141c4a034: mov r8, rsi
    r8 = v3440;

    // 0x141c4a037: mov rdx, rsi
    rdx = v3440;

    // 0x141c4a04e: mov r13, r9
    r13 = v3505;

    // 0x141c4a05b: mov r15, r10
    r15 = v3480;

    // 0x141c4a062: add rcx, rsi
    rcx = v3563;

    // 0x141c4a069: sub rcx, rax
    rcx = v3584;

    // 0x141c4a079: add rax, rbx
    rax = v3470;

    // 0x141c4a090: mov rdi, r8
    rdi = v3524;

    // 0x141c4a093: mov r11, r8
    r11 = v3524;

    // 0x141c4a0a3: mov r9, rbx
    r9 = v3626;

    // 0x141c4a0ad: mov rcx, r9
    rcx = v3660;

    // 0x141c4a0b4: mov rsi, r9
    rsi = v3660;

    // 0x141c4a0dc: mov r9, rbx
    r9 = v3626;

    // 0x141c4a0e6: mov rcx, r9
    rcx = v3721;

    // 0x141c4a0ed: mov rdi, r9
    rdi = v3721;

    // 0x141c4a10b: mov r9, rbx
    r9 = v3626;

    // 0x141c4a115: mov rcx, r9
    rcx = v3779;

    // 0x141c4a11c: mov r10, r9
    r10 = v3779;

    // 0x141c4a157: mov r9, rbx
    r9 = v3626;

    // 0x141c4a161: mov rcx, r9
    rcx = v3862;

    // 0x141c4a168: mov r10, r9
    r10 = v3862;

    // 0x141c4a18f: mov r9, rbx
    r9 = v3626;

    // 0x141c4a21a: imul rdx, rax
    rdx = v3691;

    // 0x141c4a21e: mov r8, rax
    r8 = v4154;

    // 0x141c4a231: mov r9, r11
    r9 = v3639;

    // 0x141c4a238: mov rax, r11
    rax = v3639;

    // 0x141c4a23e: mov rdx, rcx
    rdx = v4172;

    // 0x141c4a255: imul rcx, r8
    rcx = v4217;

    // 0x141c4a263: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2909;

    // 0x141c4a2af: mov rbx, r14
    rbx = v3415;

    // 0x141c4a2b9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3050;

    // 0x141c4a2c3: mov rcx, rdx
    rcx = v4323;

    // 0x141c4a2c6: mov r10, rdx
    r10 = v4323;

    // 0x141c4a2dd: mov rcx, r11
    rcx = v4321;

    // 0x141c4a2e3: mov r11, rdi
    r11 = v4252;

    // 0x141c4a2e9: mov rdi, rcx
    rdi = v4366;

    // 0x141c4a300: imul rdx, r8
    rdx = v4356;

    // 0x141c4a318: mov rcx, r10
    rcx = v4333;

    // 0x141c4a33b: imul rdx, r8
    rdx = v4451;

    // 0x141c4a353: mov rdx, r9
    rdx = v4179;

    // 0x141c4a37a: imul rax, r8
    rax = v4521;

    // 0x141c4a388: mov r8, qword ptr [rbp - 0x28]
    r8 = v3089;

    // 0x141c4a38c: mov rdi, r8
    rdi = v4564;

    // 0x141c4a38f: xor rdi, rdx
    rdi = t8;

    // 0x141c4a392: imul rdi, rdx
    rdi = t9;

    // 0x141c4a396: mov rcx, rdi
    rcx = v4575;

    // 0x141c4a399: shr rcx, 0x3c
    rcx = t10;

    // 0x141c4a3a4: mov r12, rdi
    r12 = v4575;

    // 0x141c4a3a7: shr r12, 0x20
    r12 = t11;

    // 0x141c4a3ab: shr r12, cl
    r12 = t12;

    // 0x141c4a3b4: xor r12, rdi
    r12 = t13;

    // 0x141c4a3b7: imul r12, rdx
    r12 = t14;

    // 0x141c4a3c5: mov r11, r8
    r11 = v4564;

    // 0x141c4a3c8: xor r11, r9
    r11 = t15;

    // 0x141c4a3cb: imul r11, r9
    r11 = t16;

    // 0x141c4a3cf: mov rcx, r11
    rcx = v4653;

    // 0x141c4a3d2: shr rcx, 0x3c
    rcx = t17;

    // 0x141c4a3d6: mov rsi, r11
    rsi = v4653;

    // 0x141c4a3d9: shr rsi, 0x20
    rsi = t18;

    // 0x141c4a3dd: shr rsi, cl
    rsi = t19;

    // 0x141c4a3ea: mov rax, r8
    rax = v4564;

    // 0x141c4a3ed: xor rax, rdi
    rax = t20;

    // 0x141c4a3f0: imul rax, rdi
    rax = t21;

    // 0x141c4a3f4: mov rcx, rax
    rcx = v4693;

    // 0x141c4a3f7: shr rcx, 0x3c
    rcx = t22;

    // 0x141c4a3fb: mov rdx, rax
    rdx = v4693;

    // 0x141c4a3fe: shr rdx, 0x20
    rdx = t23;

    // 0x141c4a402: shr rdx, cl
    rdx = t24;

    // 0x141c4a405: xor rsi, r11
    rsi = t25;

    // 0x141c4a408: imul rsi, r9
    rsi = t26;

    // 0x141c4a40c: xor rdx, rax
    rdx = t27;

    // 0x141c4a40f: imul rdx, rdi
    rdx = t28;

    // 0x141c4a41d: xor r8, rax
    r8 = t29;

    // 0x141c4a420: imul r8, rax
    r8 = t30;

    // 0x141c4a424: mov rcx, r8
    rcx = v4753;

    // 0x141c4a427: shr rcx, 0x3c
    rcx = t31;

    // 0x141c4a42b: mov r9, r8
    r9 = v4753;

    // 0x141c4a42e: shr r9, 0x20
    r9 = t32;

    // 0x141c4a432: shr r9, cl
    r9 = t33;

    // 0x141c4a435: xor r9, r8
    r9 = t34;

    // 0x141c4a438: imul r9, rax
    r9 = t35;

    // 0x141c4a43c: mov r11, qword ptr [rbp - 0x100]
    r11 = v2838;

    // 0x141c4a45b: xor rsi, r12
    rsi = t36;

    // 0x141c4a45e: xor rdx, r12
    rdx = t37;

    // 0x141c4a461: xor r9, r12
    r9 = t38;

    // 0x141c4a475: setne dil
    rdi = t39;

    // 0x141c4a480: sete cl
    rcx = t40;

    // 0x141c4a483: mov rdi, rcx
    rdi = v4884;

    // 0x141c4a492: xor rax, rdx
    rax = t41;

    // 0x141c4a495: setne cl
    rcx = t42;

    // 0x141c4a4ab: xor rcx, rsi
    rcx = t43;

    // 0x141c4a4ae: setne dl
    rdx = t44;

    // 0x141c4a4ba: or rcx, rax
    rcx = t45;

    // 0x141c4a4bd: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x141c4a4cf: mov rax, qword ptr [rbp - 0x148]
    rax = v4289;

    // 0x141c4a4db: sete dl
    rdx = t46;

    // 0x141c4a4de: and edi, edx
    rdi = t47;

    // 0x141c4a4e4: mov rax, qword ptr [rbp - 0x90]
    rax = v2966;

    // 0x141c4a4f5: add rax, rcx
    rax = t48;

    // 0x141c4a509: mov r15, qword ptr [rbp - 0x78]
    r15 = v4317;

    // 0x141c4a510: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3639;

    // 0x141c4a514: mov rcx, rdi
    rcx = v5043;

    // 0x141c4a538: mov r13, qword ptr [rbp - 0x38]
    r13 = v4160;

    // 0x141c4a53c: imul rdx, r13
    rdx = v5057;

    // 0x141c4a540: mov rax, rcx
    rax = v5075;

    // 0x141c4a543: mov r9, rcx
    r9 = v5075;

    // 0x141c4a563: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3050;

    // 0x141c4a577: mov rdx, rsi
    rdx = v4962;

    // 0x141c4a57a: mov rsi, qword ptr [r14 + rsi]
    rsi = v4975;

    // 0x141c4a585: mov rsi, qword ptr [r10 + rdx]
    rsi = v4975;

    // 0x141c4a590: mov rsi, qword ptr [rbx + rdx]
    rsi = v4975;

    // 0x141c4a5a3: mov r11, rdx
    r11 = v5149;

    // 0x141c4a5d4: mov r10, qword ptr [rbp - 0x110]
    r10 = v3505;

    // 0x141c4a5df: add rdx, rsi
    rdx = v5244;

    // 0x141c4a5e2: mov rsi, rdx
    rsi = v5258;

    // 0x141c4a5f2: mov rax, rcx
    rax = v5120;

    // 0x141c4a60f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3391;

    // 0x141c4a617: mov r8, rsi
    r8 = v5309;

    // 0x141c4a61a: mov rdx, rdi
    rdx = v5279;

    // 0x141c4a62e: mov rsi, rdx
    rsi = v5353;

    // 0x141c4a631: mov r9, r8
    r9 = v5313;

    // 0x141c4a634: sub rsi, r8
    rsi = v5361;

    // 0x141c4a637: imul rcx, r13
    rcx = v5299;

    // 0x141c4a64f: mov r12, qword ptr [rbp - 0x30]
    r12 = v4323;

    // 0x141c4a653: mov rdi, r12
    rdi = v5405;

    // 0x141c4a666: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4366;

    // 0x141c4a681: add rcx, r8
    rcx = v5439;

    // 0x141c4a6a5: mov rax, rdx
    rax = v5353;

    // 0x141c4a6a8: sub rax, rcx
    rax = v5490;

    // 0x141c4a6ab: imul r8, r13
    r8 = v5478;

    // 0x141c4a6e3: mov r8, r10
    r8 = v5252;

    // 0x141c4a6ea: add rdi, rsi
    rdi = v5560;

    // 0x141c4a6f4: add r9, rax
    r9 = v5582;

    // 0x141c4a6fb: add rcx, rax
    rcx = v5582;

    // 0x141c4a709: add rax, rdi
    rax = v5582;

    // 0x141c4a713: sub rdx, rdi
    rdx = v5353;

    // 0x141c4a71a: mov r10, r13
    r10 = v5083;

    // 0x141c4a71d: imul rax, r13
    rax = v5653;

    // 0x141c4a724: mov r9, rax
    r9 = v5661;

    // 0x141c4a734: mov r14, qword ptr [rbp - 0x40]
    r14 = v3639;

    // 0x141c4a738: mov rdx, r14
    rdx = v5680;

    // 0x141c4a758: mov r12, r15
    r12 = v5034;

    // 0x141c4a75e: mov rdi, rdx
    rdi = v5704;

    // 0x141c4a772: add rdx, rsi
    rdx = v5725;

    // 0x141c4a779: mov r13, rbx
    r13 = v5307;

    // 0x141c4a77c: mov rsi, rdi
    rsi = v5721;

    // 0x141c4a77f: mov rax, r14
    rax = v5680;

    // 0x141c4a785: sub rax, rdx
    rax = v5755;

    // 0x141c4a788: mov rdi, rax
    rdi = v5763;

    // 0x141c4a798: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5334;

    // 0x141c4a79f: imul rcx, r10
    rcx = v5783;

    // 0x141c4a7a6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2909;

    // 0x141c4a7ad: add rsi, rdx
    rsi = v5799;

    // 0x141c4a7b0: mov r14, qword ptr [rbp - 0x100]
    r14 = v2838;

    // 0x141c4a7bb: add rsi, rax
    rsi = v5807;

    // 0x141c4a7c5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3076;

    // 0x141c4a7cc: mov rax, rsi
    rax = v5840;

    // 0x141c4a7fc: add rax, rcx
    rax = v5853;

    // 0x141c4a7ff: mov r10, qword ptr [rbp - 0x80]
    r10 = v4991;

    // 0x141c4a803: mov rdx, r10
    rdx = v5880;

    // 0x141c4a806: imul rdx, qword ptr [rbp - 0x90]
    rdx = t49;

    // 0x141c4a815: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3306;

    // 0x141c4a81c: sub rcx, rdx
    rcx = t50;

    // 0x141c4a826: mov rdx, rcx
    rdx = v5901;

    // 0x141c4a829: sub rdx, rdi
    rdx = t51;

    // 0x141c4a83a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5377;

    // 0x141c4a846: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5504;

    // 0x141c4a886: mov rsi, rax
    rsi = v5872;

    // 0x141c4a891: mov rdx, rax
    rdx = v5872;

    // 0x141c4a8c8: mov rcx, rax
    rcx = v5872;

    // 0x141c4a937: mov r11, r13
    r11 = v5749;

    // 0x141c4a93e: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5130;

    // 0x141c4a948: sub r13, rcx
    r13 = v6366;

    // 0x141c4a94b: add rcx, rdx
    rcx = v6305;

    // 0x141c4a952: add r13, rcx
    r13 = v6382;

    // 0x141c4a966: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3089;

    // 0x141c4a96a: xor rsi, rdx
    rsi = t52;

    // 0x141c4a96d: imul rsi, rdx
    rsi = t53;

    // 0x141c4a971: mov rcx, rsi
    rcx = v6424;

    // 0x141c4a974: shr rcx, 0x3c
    rcx = t54;

    // 0x141c4a978: mov rax, rsi
    rax = v6424;

    // 0x141c4a97b: shr rax, 0x20
    rax = t55;

    // 0x141c4a97f: shr rax, cl
    rax = t56;

    // 0x141c4a982: xor rax, rsi
    rax = t57;

    // 0x141c4a985: mov r8, rax
    r8 = v6453;

    // 0x141c4a992: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3037;

    // 0x141c4a996: mov rdi, rbx
    rdi = v6464;

    // 0x141c4a999: xor rdi, rsi
    rdi = t58;

    // 0x141c4a99c: imul rdi, rsi
    rdi = t59;

    // 0x141c4a9a0: mov rcx, rdi
    rcx = v6475;

    // 0x141c4a9a3: shr rcx, 0x3c
    rcx = t60;

    // 0x141c4a9a7: mov rax, rdi
    rax = v6475;

    // 0x141c4a9aa: shr rax, 0x20
    rax = t61;

    // 0x141c4a9ae: shr rax, cl
    rax = t62;

    // 0x141c4a9b1: imul r8, rdx
    r8 = t63;

    // 0x141c4a9b5: xor r8, qword ptr [rbp - 0x58]
    r8 = t64;

    // 0x141c4a9b9: mov r9, r8
    r9 = v6508;

    // 0x141c4a9c3: xor rax, rdi
    rax = t65;

    // 0x141c4a9c6: imul rax, rsi
    rax = t66;

    // 0x141c4a9d4: mov rdi, rbx
    rdi = v6464;

    // 0x141c4a9d7: xor rdi, rsi
    rdi = t67;

    // 0x141c4a9da: imul rdi, rsi
    rdi = t68;

    // 0x141c4a9de: mov rcx, rdi
    rcx = v6550;

    // 0x141c4a9e1: shr rcx, 0x3c
    rcx = t69;

    // 0x141c4a9e5: mov rdx, rdi
    rdx = v6550;

    // 0x141c4a9e8: shr rdx, 0x20
    rdx = t70;

    // 0x141c4a9ec: shr rdx, cl
    rdx = t71;

    // 0x141c4a9ef: xor rdx, rdi
    rdx = t72;

    // 0x141c4a9f2: imul rdx, rsi
    rdx = t73;

    // 0x141c4a9f6: xor rdx, rax
    rdx = t74;

    // 0x141c4aa03: mov rdi, rbx
    rdi = v6464;

    // 0x141c4aa06: xor rdi, rsi
    rdi = t75;

    // 0x141c4aa09: imul rdi, rsi
    rdi = t76;

    // 0x141c4aa0d: mov rcx, rdi
    rcx = v6608;

    // 0x141c4aa10: shr rcx, 0x3c
    rcx = t77;

    // 0x141c4aa14: mov r8, rdi
    r8 = v6608;

    // 0x141c4aa17: shr r8, 0x20
    r8 = t78;

    // 0x141c4aa1b: shr r8, cl
    r8 = t79;

    // 0x141c4aa28: xor rcx, rdx
    rcx = t80;

    // 0x141c4aa2b: xor r8, rdi
    r8 = t81;

    // 0x141c4aa2e: imul r8, rsi
    r8 = t82;

    // 0x141c4aa32: xor r8, rax
    r8 = t83;

    // 0x141c4aa3f: xor rdi, r8
    rdi = t84;

    // 0x141c4aa42: or rdi, rcx
    rdi = t85;

    // 0x141c4aa4f: mov rsi, rbx
    rsi = v6464;

    // 0x141c4aa52: xor rsi, rdx
    rsi = t86;

    // 0x141c4aa55: imul rsi, rdx
    rsi = t87;

    // 0x141c4aa59: mov rcx, rsi
    rcx = v6691;

    // 0x141c4aa5c: shr rcx, 0x3c
    rcx = t88;

    // 0x141c4aa60: mov r8, rsi
    r8 = v6691;

    // 0x141c4aa63: shr r8, 0x20
    r8 = t89;

    // 0x141c4aa67: shr r8, cl
    r8 = t90;

    // 0x141c4aa6a: xor r8, rsi
    r8 = t91;

    // 0x141c4aa6d: imul r8, rdx
    r8 = t92;

    // 0x141c4aa71: xor r8, rax
    r8 = t93;

    // 0x141c4aa7e: xor rcx, r8
    rcx = t94;

    // 0x141c4aa8b: add rsi, r9
    rsi = t95;

    // 0x141c4aa8e: imul rsi, r10
    rsi = t96;

    // 0x141c4aa92: mov rdx, r12
    rdx = v5711;

    // 0x141c4aaa3: mov r10, r12
    r10 = v5711;

    // 0x141c4aab7: sub rdx, rsi
    rdx = t97;

    // 0x141c4aac1: or rcx, rdi
    rcx = t98;

    // 0x141c4aac4: sete r8b
    r8 = t99;

    // 0x141c4aad2: mov r9, rbx
    r9 = v6464;

    // 0x141c4aad5: xor r9, rdi
    r9 = t100;

    // 0x141c4aad8: imul r9, rdi
    r9 = t101;

    // 0x141c4aadc: mov rcx, r9
    rcx = v6839;

    // 0x141c4aadf: shr rcx, 0x3c
    rcx = t102;

    // 0x141c4aae3: mov rbx, r9
    rbx = v6839;

    // 0x141c4aae6: shr rbx, 0x20
    rbx = t103;

    // 0x141c4aaea: shr rbx, cl
    rbx = t104;

    // 0x141c4aaed: xor rbx, r9
    rbx = t105;

    // 0x141c4aaf0: imul rbx, rdi
    rbx = t106;

    // 0x141c4aaf4: xor rbx, rax
    rbx = t107;

    // 0x141c4aafe: add rdx, rsi
    rdx = v6757;

    // 0x141c4ab01: mov rcx, rbx
    rcx = v6879;

    // 0x141c4ab04: sub rcx, rdx
    rcx = t108;

    // 0x141c4ab11: add rax, rcx
    rax = t109;

    // 0x141c4ab1f: add rax, rdx
    rax = v6897;

    // 0x141c4ab2c: mov r9, qword ptr [rbp - 0x120]
    r9 = v3927;

    // 0x141c4ab33: mov rdi, r9
    rdi = v6957;

    // 0x141c4ab3d: mov rcx, rdi
    rcx = v6968;

    // 0x141c4ab44: mov rsi, rdi
    rsi = v6968;

    // 0x141c4ab5b: mov r8, r9
    r8 = v6957;

    // 0x141c4ab65: mov rcx, r8
    rcx = v7015;

    // 0x141c4ab6c: mov r13, r8
    r13 = v7015;

    // 0x141c4ab73: shr r13, cl
    r13 = v7030;

    // 0x141c4ab81: mov rcx, r11
    rcx = v6358;

    // 0x141c4ab9b: sub rbx, rax
    rbx = t110;

    // 0x141c4aba5: mov r11, r14
    r11 = v5815;

    // 0x141c4abab: lea r15, [rax + rbx]
    r15 = v6947;

    // 0x141c4abb9: sub rdx, r15
    rdx = t111;

    // 0x141c4abf6: mov rdi, r9
    rdi = v6957;

    // 0x141c4ac00: mov rcx, rdi
    rcx = v7189;

    // 0x141c4ac07: mov r8, rdi
    r8 = v7189;

    // 0x141c4ac11: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5960;

    // 0x141c4ac15: mov r10, qword ptr [rbp - 0x30]
    r10 = v5584;

    // 0x141c4ac19: mov rcx, qword ptr [rcx + r10]
    rcx = v5130;

    // 0x141c4ac56: mov r8, r9
    r8 = v6957;

    // 0x141c4ac59: mov r10, r9
    r10 = v6957;

    // 0x141c4ac63: mov rcx, r8
    rcx = v7304;

    // 0x141c4ac6a: mov r9, r8
    r9 = v7304;

    // 0x141c4ac74: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5603;

    // 0x141c4ac7b: mov r12, qword ptr [rbp - 0x20]
    r12 = v5977;

    // 0x141c4ac7f: mov rcx, qword ptr [r12 + rcx]
    rcx = v5130;

    // 0x141c4ac87: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5626;

    // 0x141c4ac8e: mov r12, qword ptr [rbp - 0x18]
    r12 = v5992;

    // 0x141c4ac92: mov rcx, qword ptr [r12 + rcx]
    rcx = v5130;

    // 0x141c4acaa: mov r14, r11
    r14 = v7097;

    // 0x141c4ace3: mov rcx, r10
    rcx = v7448;

    // 0x141c4acea: mov r11, r10
    r11 = v7448;

    // 0x141c4acfe: sub r11, rax
    r11 = t112;

    // 0x141c4ad01: sub r11, rbx
    r11 = v7495;

    // 0x141c4ad04: sub r11, rdx
    r11 = v7503;

    // 0x141c4ad11: add rcx, r11
    rcx = t113;

    // 0x141c4ad23: add r15, rdx
    r15 = v7106;

    // 0x141c4ad26: add r15, rcx
    r15 = v7553;

    // 0x141c4ad33: sub rdi, r15
    rdi = t114;

    // 0x141c4ad36: add rax, qword ptr [rbp - 0x150]
    rax = t115;

    // 0x141c4ad3d: add rax, rbx
    rax = v7579;

    // 0x141c4ad40: add rax, rdx
    rax = v7587;

    // 0x141c4ad43: add rax, rcx
    rax = v7595;

    // 0x141c4ad50: add rcx, rax
    rcx = t116;

    // 0x141c4ad53: mov rax, qword ptr [rbp - 0x38]
    rax = v4160;

    // 0x141c4ad65: add rcx, rdi
    rcx = v7613;

    // 0x141c4ad76: mov r12, qword ptr [rbp - 0x78]
    r12 = v4317;

    // 0x141c4ad87: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2998;

    // 0x141c4ad8e: imul rdi, r14
    rdi = t117;

    // 0x141c4ad92: mov r11, qword ptr [rbp - 0x70]
    r11 = v2919;

    // 0x141c4ada3: add rdi, r11
    rdi = t118;

    // 0x141c4ada6: add rdi, rdx
    rdi = t119;

    // 0x141c4ada9: mov r13, qword ptr [rbp - 0x80]
    r13 = v4991;

    // 0x141c4adad: imul rdi, r13
    rdi = t120;

    // 0x141c4adba: mov r8, qword ptr [rbp - 0x20]
    r8 = v7337;

    // 0x141c4adc1: sub rdx, rdi
    rdx = t121;

    // 0x141c4adc4: add r11, rdx
    r11 = t122;

    // 0x141c4add1: imul r9, r14
    r9 = t123;

    // 0x141c4add5: add r9, rdx
    r9 = t124;

    // 0x141c4ade1: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5151;

    // 0x141c4adeb: add rdx, r14
    rdx = t125;

    // 0x141c4adee: add r8, r11
    r8 = t126;

    // 0x141c4adf1: add rbx, r11
    rbx = t127;

    // 0x141c4adf4: mov r14, qword ptr [rbp - 0x30]
    r14 = v7222;

    // 0x141c4adfb: add r14, r11
    r14 = t128;

    // 0x141c4adfe: mov r11, qword ptr [rbp - 0x48]
    r11 = v2909;

    // 0x141c4ae02: sub r9, r11
    r9 = t129;

    // 0x141c4ae05: sub r9, rax
    r9 = t130;

    // 0x141c4ae08: sub rdx, r11
    rdx = t131;

    // 0x141c4ae0b: sub rdx, rax
    rdx = t132;

    // 0x141c4ae11: add rax, rdi
    rax = t133;

    // 0x141c4ae14: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6780;

    // 0x141c4ae1c: sub r9, r8
    r9 = v7852;

    // 0x141c4ae1f: sub rdx, r8
    rdx = v7868;

    // 0x141c4ae22: sub rbx, r8
    rbx = v7817;

    // 0x141c4ae25: sub r14, r8
    r14 = v7834;

    // 0x141c4ae28: add rax, r8
    rax = v7884;

    // 0x141c4ae2b: mov r10, qword ptr [rbp - 0x50]
    r10 = v6925;

    // 0x141c4ae33: sub rdx, r9
    rdx = v7906;

    // 0x141c4ae36: sub rbx, r9
    rbx = v7914;

    // 0x141c4ae39: sub r14, r9
    r14 = v7922;

    // 0x141c4ae3c: add rax, r9
    rax = v7930;

    // 0x141c4ae44: sub rbx, rdx
    rbx = v7952;

    // 0x141c4ae47: sub r14, rdx
    r14 = v7960;

    // 0x141c4ae4a: add rax, rdx
    rax = v7968;

    // 0x141c4ae4d: mov r15, qword ptr [rbp - 0x10]
    r15 = v7531;

    // 0x141c4ae51: or r15, qword ptr [rbp - 0x40]
    r15 = v7118;

    // 0x141c4ae60: sub r14, rbx
    r14 = v7988;

    // 0x141c4ae63: add rax, rbx
    rax = v7996;

    // 0x141c4ae70: add rcx, rax
    rcx = t134;

    // 0x141c4ae78: add rcx, r14
    rcx = v8046;

    // 0x141c4ae8f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2919;

    // 0x141c4ae96: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3011;

    // 0x141c4ae9d: add rbx, rcx
    rbx = t135;

    // 0x141c4aeaa: imul rdx, rcx
    rdx = t136;

    // 0x141c4aeb8: lea r8, [rbx + rcx]
    r8 = t137;

    // 0x141c4aebc: imul r8, r13
    r8 = t138;

    // 0x141c4aec0: sub rcx, r8
    rcx = t139;

    // 0x141c4aec3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3024;

    // 0x141c4aeca: lea rdi, [rcx + r14]
    rdi = t140;

    // 0x141c4aece: sub rdi, r11
    rdi = t141;

    // 0x141c4aed1: sub rdi, rax
    rdi = t142;

    // 0x141c4aed4: add rdx, rcx
    rdx = t143;

    // 0x141c4aed7: sub rdx, r11
    rdx = t144;

    // 0x141c4aeda: sub rdx, rax
    rdx = t145;

    // 0x141c4aedd: add rbx, rcx
    rbx = t146;

    // 0x141c4aee0: sub rcx, rax
    rcx = t147;

    // 0x141c4aee6: add rax, r8
    rax = t148;

    // 0x141c4aee9: mov r12, rsi
    r12 = v7892;

    // 0x141c4aef0: sub rdx, rdi
    rdx = v8164;

    // 0x141c4aef3: sub rbx, rdi
    rbx = v8172;

    // 0x141c4aef6: sub rcx, rdi
    rcx = v8180;

    // 0x141c4aef9: add rax, rdi
    rax = v8196;

    // 0x141c4af00: mov r9, r10
    r9 = v7938;

    // 0x141c4af03: sub rbx, rdx
    rbx = v8218;

    // 0x141c4af06: mov rdi, rcx
    rdi = v8226;

    // 0x141c4af09: sub rdi, r11
    rdi = t149;

    // 0x141c4af0c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5177;

    // 0x141c4af13: add rdi, r8
    rdi = t150;

    // 0x141c4af16: sub rdi, rdx
    rdi = v8268;

    // 0x141c4af19: sub rcx, rdx
    rcx = v8226;

    // 0x141c4af1c: add rax, rdx
    rax = v8234;

    // 0x141c4af1f: mov rdx, rbx
    rdx = v8248;

    // 0x141c4af22: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7068;

    // 0x141c4af2a: sub rdi, rdx
    rdi = v8276;

    // 0x141c4af2d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7354;

    // 0x141c4af38: add rcx, r10
    rcx = t151;

    // 0x141c4af3b: sub rcx, rdx
    rcx = v8337;

    // 0x141c4af3e: add rax, rdx
    rax = v8292;

    // 0x141c4af45: sub rcx, rdi
    rcx = v8345;

    // 0x141c4af48: add rax, rdi
    rax = v8353;

    // 0x141c4af55: add rdx, rax
    rdx = t152;

    // 0x141c4af58: mov r10, qword ptr [rbp - 0x38]
    r10 = v7630;

    // 0x141c4af60: add rdx, rcx
    rdx = v8383;

    // 0x141c4af6a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v7262;

    // 0x141c4af88: mov dl, byte ptr [rbp - 0xf0]
    rdx = t153;

    // 0x141c4afa1: mov rsi, r10
    rsi = v8391;

    // 0x141c4afa9: imul rax, r14
    rax = v8425;

    // 0x141c4afb7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3325;

    // 0x141c4afbe: sub rax, r11
    rax = t154;

    // 0x141c4afc1: mov r10, r12
    r10 = v8204;

    // 0x141c4afc4: or r10, rbx
    r10 = v8302;

    // 0x141c4afce: or r10, qword ptr [rbp - 0x40]
    r10 = v7118;

    // 0x141c4afd2: or r10, r9
    r10 = v8246;

    // 0x141c4afdc: or r10, r13
    r10 = v7713;

    // 0x141c4afdf: or r10, qword ptr [rbp - 0x10]
    r10 = v8578;

    // 0x141c4afe3: or r10, rsi
    r10 = v8585;

    // 0x141c4afe6: imul r10, rax
    r10 = t155;

    // 0x141c4affe: mov rdi, rax
    rdi = v8613;

    // 0x141c4b005: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7337;

    // 0x141c4b00b: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x141c4b012: or ecx, eax
    rcx = t156;

    // 0x141c4b014: lea r11d, [rsi + rax]
    r11 = t157;

    // 0x141c4b018: mov r8, rax
    r8 = v8638;

    // 0x141c4b01b: mov eax, r11d
    rax = t157;

    // 0x141c4b01e: sub r11d, ecx
    r11 = t158;

    // 0x141c4b021: add r10, rdi
    r10 = t159;

    // 0x141c4b039: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3063;

    // 0x141c4b03d: sub rcx, rdi
    rcx = t160;

    // 0x141c4b04e: add rcx, r15
    rcx = t161;

    // 0x141c4b051: imul rcx, r13
    rcx = t162;

    // 0x141c4b061: mov ebx, r8d
    rbx = t163;

    // 0x141c4b064: and ebx, edi
    rbx = t164;

    // 0x141c4b066: and eax, edi
    rax = t165;

    // 0x141c4b068: and r11d, edi
    r11 = t166;

    // 0x141c4b06b: mov rcx, r8
    rcx = v8651;

    // 0x141c4b06e: shr rcx, 0x17
    rcx = t167;

    // 0x141c4b072: mov r12d, ecx
    r12 = t168;

    // 0x141c4b075: and r12d, edi
    r12 = t169;

    // 0x141c4b078: mov rdx, rsi
    rdx = v8634;

    // 0x141c4b07b: mov r13, rsi
    r13 = v8634;

    // 0x141c4b082: lea r9d, [rdx + rcx]
    r9 = t170;

    // 0x141c4b086: or ecx, edx
    rcx = t171;

    // 0x141c4b08d: seta r8b
    r8 = t172;

    // 0x141c4b097: seta r14b
    r14 = t173;

    // 0x141c4b0a5: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5821;

    // 0x141c4b0ac: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6394;

    // 0x141c4b0b7: add r9d, r8d
    r9 = t174;

    // 0x141c4b0ba: mov ebx, r9d
    rbx = t174;

    // 0x141c4b0bd: and ebx, edi
    rbx = t175;

    // 0x141c4b0bf: sub r9d, ecx
    r9 = t176;

    // 0x141c4b0c2: sub r9d, r14d
    r9 = t177;

    // 0x141c4b0c5: and edi, r9d
    rdi = t178;

    // 0x141c4b0c8: shl r9, 0x17
    r9 = t179;

    // 0x141c4b0cc: or r11, r9
    r11 = t180;

    // 0x141c4b0cf: mov r9, qword ptr [rbp - 0x98]
    r9 = v3128;

    // 0x141c4b0d6: shr r9, 0x2e
    r9 = t181;

    // 0x141c4b0da: mov rax, r13
    rax = v8789;

    // 0x141c4b0e4: or r13d, r9d
    r13 = t182;

    // 0x141c4b0ec: seta sil
    rsi = t183;

    // 0x141c4b0f0: add edx, r8d
    rdx = t184;

    // 0x141c4b0fc: sete r12b
    r12 = t185;

    // 0x141c4b100: and r12d, r8d
    r12 = t186;

    // 0x141c4b103: or r12d, esi
    r12 = t187;

    // 0x141c4b10a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x141c4b111: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7647;

    // 0x141c4b118: mov rdi, qword ptr [rbp - 0x178]
    rdi = v8058;

    // 0x141c4b123: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8397;

    // 0x141c4b12e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8504;

    // 0x141c4b13d: seta dl
    rdx = t188;

    // 0x141c4b140: add ecx, r14d
    rcx = t189;

    // 0x141c4b143: neg ecx
    rcx = t190;

    // 0x141c4b14d: sete sil
    rsi = t191;

    // 0x141c4b151: and esi, r14d
    rsi = t192;

    // 0x141c4b154: or esi, edx
    rsi = t193;

    // 0x141c4b156: add esi, r13d
    rsi = t194;

    // 0x141c4b159: add eax, r9d
    rax = t195;

    // 0x141c4b15c: add eax, r12d
    rax = t196;

    // 0x141c4b15f: sub eax, esi
    rax = t197;

    // 0x141c4b16b: and rdx, r11
    rdx = t198;

    // 0x141c4b16e: shl rax, 0x2e
    rax = t199;

    // 0x141c4b172: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8723;

    // 0x141c4b179: sub r15, rsi
    r15 = t200;

    // 0x141c4b17c: mov rcx, r15
    rcx = v9191;

    // 0x141c4b17f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v8674;

    // 0x141c4b186: sub rcx, r12
    rcx = t201;

    // 0x141c4b189: add rdx, rcx
    rdx = t202;

    // 0x141c4b18c: add rdx, rax
    rdx = t203;

    // 0x141c4b18f: add r15, qword ptr [rbp - 0x60]
    r15 = t204;

    // 0x141c4b193: mov r14, qword ptr [rbp - 0x58]
    r14 = v6780;

    // 0x141c4b19b: mov rax, qword ptr [rbp - 0x50]
    rax = v6925;

    // 0x141c4b19f: mov r13, qword ptr [rbp - 0x28]
    r13 = v7068;

    // 0x141c4b1a3: or rax, r13
    rax = v9243;

    // 0x141c4b1aa: sub r15, rdx
    r15 = v9227;

    // 0x141c4b1b1: mov rax, qword ptr [rbp - 0x130]
    rax = v5151;

    // 0x141c4b1b8: mov r8, rax
    r8 = v9275;

    // 0x141c4b1cd: mov r11, rax
    r11 = v9275;

    // 0x141c4b1ea: mov r8, r11
    r8 = v9299;

    // 0x141c4b1fd: add r8, rcx
    r8 = t205;

    // 0x141c4b200: add r8, r10
    r8 = t206;

    // 0x141c4b203: mov r9, r8
    r9 = v9383;

    // 0x141c4b206: mov r10, qword ptr [rbp - 0x30]
    r10 = v7222;

    // 0x141c4b20a: mov r8, r10
    r8 = v9393;

    // 0x141c4b21f: mov rbx, r10
    rbx = v9393;

    // 0x141c4b222: add rax, rcx
    rax = t207;

    // 0x141c4b229: add rax, r8
    rax = t208;

    // 0x141c4b22c: add rsi, r12
    rsi = t209;

    // 0x141c4b22f: mov rcx, r9
    rcx = v9391;

    // 0x141c4b232: sub rcx, rdx
    rcx = v9469;

    // 0x141c4b235: sub rax, rdx
    rax = v9453;

    // 0x141c4b238: add rsi, rdx
    rsi = v9461;

    // 0x141c4b23b: sub rcx, r15
    rcx = v9471;

    // 0x141c4b23e: sub rax, r15
    rax = v9479;

    // 0x141c4b241: add rsi, r15
    rsi = v9487;

    // 0x141c4b244: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8006;

    // 0x141c4b24f: sub rax, rcx
    rax = v9503;

    // 0x141c4b252: add rsi, rcx
    rsi = v9511;

    // 0x141c4b25f: add rcx, rsi
    rcx = t210;

    // 0x141c4b262: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7630;

    // 0x141c4b26a: add rcx, rax
    rcx = v9543;

    // 0x141c4b26d: mov r9, qword ptr [rbp - 0x140]
    r9 = v2673;

    // 0x141c4b285: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3076;

    // 0x141c4b290: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6305;

    // 0x141c4b29a: imul rax, qword ptr [rbp - 0x80]
    rax = t211;

    // 0x141c4b29f: add rax, rdx
    rax = t212;

    // 0x141c4b2be: sub rcx, rax
    rcx = t213;

    // 0x141c4b2c1: mov r8, rcx
    r8 = v9620;

    // 0x141c4b2c8: sub rdi, rax
    rdi = t213;

    // 0x141c4b2cb: sub rdi, r8
    rdi = v9634;

    // 0x141c4b2ce: mov r10, qword ptr [rbp - 0x50]
    r10 = v6925;

    // 0x141c4b2d6: sub rdx, rax
    rdx = t213;

    // 0x141c4b2d9: sub rdx, r8
    rdx = v9656;

    // 0x141c4b2dc: add r8, rdi
    r8 = v9652;

    // 0x141c4b2df: sub rdx, rdi
    rdx = v9664;

    // 0x141c4b2e2: add rax, r8
    rax = v9600;

    // 0x141c4b2e5: sub rcx, r8
    rcx = v9620;

    // 0x141c4b2ec: add rax, rdx
    rax = v9688;

    // 0x141c4b2ef: sub rcx, rdx
    rcx = v9696;

    // 0x141c4b2f2: mov rdi, rsi
    rdi = v9551;

    // 0x141c4b2f5: mov rdx, rsi
    rdx = v9551;

    // 0x141c4b2f8: or rdx, r12
    rdx = v9519;

    // 0x141c4b2ff: add rcx, rax
    rcx = v9708;

    // 0x141c4b302: mov rsi, r9
    rsi = v9565;

    // 0x141c4b30c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4933;

    // 0x141c4b313: or rcx, qword ptr [rbp - 0x1b8]
    rcx = t214;

    // 0x141c4b31a: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4871;

    // 0x141c4b321: or rax, rcx
    rax = t215;

    // 0x141c4b324: or rax, qword ptr [rbp - 0xe0]
    rax = v9771;

    // 0x141c4b32b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7531;

    // 0x141c4b32f: or rax, r14
    rax = v9778;

    // 0x141c4b332: or rax, rdi
    rax = v9787;

    // 0x141c4b335: mov r11, rdi
    r11 = v9724;

    // 0x141c4b338: mov rcx, rax
    rcx = v9794;

    // 0x141c4b345: imul rax, rcx
    rax = t216;

    // 0x141c4b353: add rcx, rax
    rcx = t217;

    // 0x141c4b365: mov r15, qword ptr [rbp - 0x98]
    r15 = v3128;

    // 0x141c4b36c: mov rax, r15
    rax = v9836;

    // 0x141c4b36f: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3115;

    // 0x141c4b376: sub rax, rcx
    rax = t218;

    // 0x141c4b379: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8535;

    // 0x141c4b380: or rdx, r10
    rdx = v9650;

    // 0x141c4b383: mov r13, r10
    r13 = v9650;

    // 0x141c4b38a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4233;

    // 0x141c4b391: sub rax, rcx
    rax = t219;

    // 0x141c4b394: add rax, qword ptr [rbp - 0x1c8]
    rax = t220;

    // 0x141c4b39b: sub rax, rdx
    rax = v9875;

    // 0x141c4b3a2: add rax, rdx
    rax = v9861;

    // 0x141c4b3a5: add rcx, rax
    rcx = v9840;

    // 0x141c4b3af: add rax, rcx
    rax = v9903;

    // 0x141c4b3b9: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3361;

    // 0x141c4b3c0: or rdi, qword ptr [rbp - 0x70]
    rdi = v9942;

    // 0x141c4b3c4: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v2792;

    // 0x141c4b3cb: sub rcx, rbx
    rcx = t221;

    // 0x141c4b3ce: mov r8, qword ptr [rbp - 0x148]
    r8 = v4289;

    // 0x141c4b3d8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9245;

    // 0x141c4b3dc: or rdi, r10
    rdi = v9944;

    // 0x141c4b3df: mov rax, rcx
    rax = v9953;

    // 0x141c4b3e2: mov rdx, rcx
    rdx = v9953;

    // 0x141c4b3e5: imul rax, rdi
    rax = v9980;

    // 0x141c4b3e9: lea rcx, [rax + rbx]
    rcx = t222;

    // 0x141c4b3ed: sub r8, rax
    r8 = t223;

    // 0x141c4b3f0: sub rdx, rax
    rdx = t224;

    // 0x141c4b3f7: add rcx, r8
    rcx = v9988;

    // 0x141c4b3fa: mov rax, rdx
    rax = v9998;

    // 0x141c4b3fd: sub rax, r8
    rax = v10018;

    // 0x141c4b404: add rax, rcx
    rax = v10010;

    // 0x141c4b40e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3927;

    // 0x141c4b415: mov r8, r15
    r8 = v9836;

    // 0x141c4b418: sub r8, rdx
    r8 = t225;

    // 0x141c4b41b: imul rdi, r8
    rdi = v10055;

    // 0x141c4b429: mov r15, qword ptr [rbp - 0x78]
    r15 = v4317;

    // 0x141c4b433: sub rax, rdi
    rax = t226;

    // 0x141c4b440: add rcx, rax
    rcx = t227;

    // 0x141c4b443: lea rax, [rdi + rdx]
    rax = t228;

    // 0x141c4b447: sub r8, rdi
    r8 = t229;

    // 0x141c4b44e: add rax, rcx
    rax = v10104;

    // 0x141c4b451: sub r8, rcx
    r8 = v10106;

    // 0x141c4b458: add r8, rax
    r8 = v10118;

    // 0x141c4b45b: mov rax, r8
    rax = v10138;

    // 0x141c4b45e: mov rdx, qword ptr [rbp - 0x208]
    rdx = v2869;

    // 0x141c4b465: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v3154;

    // 0x141c4b46c: sub rdx, r8
    rdx = v10148;

    // 0x141c4b46f: mov rcx, qword ptr [rbp - 0x210]
    rcx = v2890;

    // 0x141c4b476: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3141;

    // 0x141c4b47d: sbb rcx, rdi
    rcx = v10160;

    // 0x141c4b493: mov rax, qword ptr [rbp - 0x100]
    rax = v2838;

    // 0x141c4b4aa: mov r9, rax
    r9 = v10192;

    // 0x141c4b4c6: or rdx, rcx
    rdx = v10249;

    // 0x141c4b4c9: add rax, r8
    rax = v10150;

    // 0x141c4b4dd: mov rbx, rsi
    rbx = v9747;

    // 0x141c4b4e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8318;

    // 0x141c4b4e4: add rdx, qword ptr [rbp - 0x108]
    rdx = t230;

    // 0x141c4b4eb: mov r9, qword ptr [rbp - 0x58]
    r9 = v6780;

    // 0x141c4b4f3: mov rax, qword ptr [rbp - 0x90]
    rax = v5013;

    // 0x141c4b4fa: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5884;

    // 0x141c4b501: sub rax, rdi
    rax = t231;

    // 0x141c4b504: sub rax, rdx
    rax = v10325;

    // 0x141c4b50b: mov rcx, qword ptr [rbp - 0x138]
    rcx = t232;

    // 0x141c4b512: sub rcx, rdx
    rcx = v10345;

    // 0x141c4b515: mov rsi, rdx
    rsi = v10317;

    // 0x141c4b518: sub rcx, rax
    rcx = v10347;

    // 0x141c4b51f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5922;

    // 0x141c4b526: add rdx, qword ptr [rbp - 0x20]
    rdx = t233;

    // 0x141c4b52a: mov r8, qword ptr [rbp - 0x48]
    r8 = v8613;

    // 0x141c4b52e: add r8, rdi
    r8 = t234;

    // 0x141c4b531: sub rdx, rsi
    rdx = v10371;

    // 0x141c4b534: add r8, rsi
    r8 = v10381;

    // 0x141c4b537: sub rdx, rax
    rdx = v10389;

    // 0x141c4b53a: add r8, rax
    r8 = v10397;

    // 0x141c4b53d: sub rdx, rcx
    rdx = v10405;

    // 0x141c4b540: add r8, rcx
    r8 = v10413;

    // 0x141c4b547: add r8, rdx
    r8 = v10429;

    // 0x141c4b551: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6508;

    // 0x141c4b558: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6879;

    // 0x141c4b55f: sub rdx, rcx
    rdx = t235;

    // 0x141c4b56c: add rax, rdx
    rax = t236;

    // 0x141c4b573: add rax, rcx
    rax = v10460;

    // 0x141c4b580: sub rcx, rax
    rcx = t237;

    // 0x141c4b583: add rax, qword ptr [rbp - 0x150]
    rax = t238;

    // 0x141c4b594: add rdx, rax
    rdx = t239;

    // 0x141c4b597: mov r8, qword ptr [rbp - 0x28]
    r8 = v7068;

    // 0x141c4b59f: add rdx, rcx
    rdx = v10514;

    // 0x141c4b5b3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4991;

    // 0x141c4b5b7: imul rax, rcx
    rax = t240;

    // 0x141c4b5c5: imul rdx, rcx
    rdx = t241;

    // 0x141c4b5d3: add rcx, rdx
    rcx = t242;

    // 0x141c4b5da: sub rdx, rcx
    rdx = v10557;

    // 0x141c4b5e7: add rsi, rdx
    rsi = t243;

    // 0x141c4b5ee: sub rdx, rsi
    rdx = v10575;

    // 0x141c4b5fb: add rdi, rdx
    rdi = t244;

    // 0x141c4b602: sub rdx, rdi
    rdx = v10597;

    // 0x141c4b60f: add r8, rdx
    r8 = t245;

    // 0x141c4b617: sub rdx, r8
    rdx = v10619;

    // 0x141c4b624: add r9, rdx
    r9 = t246;

    // 0x141c4b62b: sub rdx, r9
    rdx = v10641;

    // 0x141c4b638: add r10, rdx
    r10 = t247;

    // 0x141c4b63f: add rax, qword ptr [rbp - 0x88]
    rax = t248;

    // 0x141c4b646: add rax, rcx
    rax = v10685;

    // 0x141c4b649: add rax, rsi
    rax = v10693;

    // 0x141c4b64c: add rax, rdi
    rax = v10701;

    // 0x141c4b64f: add rax, r8
    rax = v10709;

    // 0x141c4b652: add rax, r9
    rax = v10717;

    // 0x141c4b655: add rax, r10
    rax = v10725;

    // 0x141c4b662: add rcx, rax
    rcx = t249;

    // 0x141c4b665: add rcx, qword ptr [rbp - 0x68]
    rcx = t250;

    // 0x141c4b669: mov r12, rbx
    r12 = v10303;

    // 0x141c4b673: pop rbp
    rbp = v2057;

    // 0x1403ec7f4: mov rsp, r12
    rsp = v10759;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9035;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9061;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8664;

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
    r9 = v9557;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9739;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9821;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9923;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10032;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10146;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10441;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ec804: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x1403d04a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401820b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401820c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c49d76: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c49d89: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t335;
    *(uint8_t*)0x7fff001fec46 = t336;
    *(uint8_t*)0x7fff001fec45 = t337;
    *(uint8_t*)0x7fff001fec44 = t338;
    *(uint8_t*)0x7fff001fec43 = t339;
    *(uint8_t*)0x7fff001fec42 = t340;
    *(uint8_t*)0x7fff001fec41 = t341;
    *(uint64_t*)0x7fff001fec40 = v2792;

    // 0x141c49da2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xba751fb95af4f6c3;

    // 0x141c49db9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xba751fb95af4f6c4;

    // 0x141c49dee: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x79;
    *(uint8_t*)0x7fff001fec2e = 0x17;
    *(uint8_t*)0x7fff001fec2d = 0xd3;
    *(uint8_t*)0x7fff001fec2c = 0xf9;
    *(uint8_t*)0x7fff001fec2b = 0x39;
    *(uint8_t*)0x7fff001fec2a = 0xde;
    *(uint8_t*)0x7fff001fec29 = 0xaa;
    *(uint64_t*)0x7fff001fec28 = v2869;

    // 0x141c49dfe: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v2890;

    // 0x141c49e21: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2919;

    // 0x141c49e35: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x141c49e44: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t342;
    *(uint8_t*)0x7fff001feda6 = t343;
    *(uint8_t*)0x7fff001feda5 = t344;
    *(uint8_t*)0x7fff001feda4 = t345;
    *(uint8_t*)0x7fff001feda3 = t346;
    *(uint8_t*)0x7fff001feda2 = t347;
    *(uint8_t*)0x7fff001feda1 = t348;
    *(uint64_t*)0x7fff001feda0 = v2966;

    // 0x141c49e4f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x48;
    *(uint8_t*)0x7fff001fece6 = 0x76;
    *(uint8_t*)0x7fff001fece5 = 0x50;
    *(uint8_t*)0x7fff001fece4 = 0x2f;
    *(uint8_t*)0x7fff001fece3 = 0xa9;
    *(uint8_t*)0x7fff001fece2 = 0x5e;
    *(uint8_t*)0x7fff001fece1 = 0x90;
    *(uint64_t*)0x7fff001fece0 = v2985;

    // 0x141c49e5b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t349;
    *(uint8_t*)0x7fff001fed6e = t350;
    *(uint8_t*)0x7fff001fed6d = t351;
    *(uint8_t*)0x7fff001fed6c = t352;
    *(uint8_t*)0x7fff001fed6b = t353;
    *(uint8_t*)0x7fff001fed6a = t354;
    *(uint8_t*)0x7fff001fed69 = t355;
    *(uint64_t*)0x7fff001fed68 = v2998;

    // 0x141c49e67: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t356;
    *(uint8_t*)0x7fff001fed66 = t357;
    *(uint8_t*)0x7fff001fed65 = t358;
    *(uint8_t*)0x7fff001fed64 = t359;
    *(uint8_t*)0x7fff001fed63 = t360;
    *(uint8_t*)0x7fff001fed62 = t361;
    *(uint8_t*)0x7fff001fed61 = t362;
    *(uint64_t*)0x7fff001fed60 = v3011;

    // 0x141c49e73: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3024;

    // 0x141c49e82: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t363;
    *(uint8_t*)0x7fff001fede6 = t364;
    *(uint8_t*)0x7fff001fede5 = t365;
    *(uint8_t*)0x7fff001fede4 = t366;
    *(uint8_t*)0x7fff001fede3 = t367;
    *(uint8_t*)0x7fff001fede2 = t368;
    *(uint8_t*)0x7fff001fede1 = t369;
    *(uint64_t*)0x7fff001fede0 = v3037;

    // 0x141c49e8e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3050;

    // 0x141c49e9d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v3063;

    // 0x141c49ea9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x141c49eb8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t377;
    *(uint8_t*)0x7fff001fee0e = t378;
    *(uint8_t*)0x7fff001fee0d = t379;
    *(uint8_t*)0x7fff001fee0c = t380;
    *(uint8_t*)0x7fff001fee0b = t381;
    *(uint8_t*)0x7fff001fee0a = t382;
    *(uint8_t*)0x7fff001fee09 = t383;
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x141c49ec4: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3102;

    // 0x141c49ed3: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t384;
    *(uint8_t*)0x7fff001fec4e = t385;
    *(uint8_t*)0x7fff001fec4d = t386;
    *(uint8_t*)0x7fff001fec4c = t387;
    *(uint8_t*)0x7fff001fec4b = t388;
    *(uint8_t*)0x7fff001fec4a = t389;
    *(uint8_t*)0x7fff001fec49 = t390;
    *(uint64_t*)0x7fff001fec48 = v3115;

    // 0x141c49ee2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t391;
    *(uint8_t*)0x7fff001fed9e = t392;
    *(uint8_t*)0x7fff001fed9d = t393;
    *(uint8_t*)0x7fff001fed9c = t394;
    *(uint8_t*)0x7fff001fed9b = t395;
    *(uint8_t*)0x7fff001fed9a = t396;
    *(uint8_t*)0x7fff001fed99 = t397;
    *(uint64_t*)0x7fff001fed98 = v3128;

    // 0x141c49ef1: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3141;

    // 0x141c49f00: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3154;

    // 0x141c49f33: movdqu xmmword ptr [rdx + r14], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x7917d3f939deaa30;

    // 0x141c49f5a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2838;

    // 0x141c49f72: mov word ptr [rax + r14], cx
    *(uint16_t*)0x7fff001fecc0 = 0xaed0;

    // 0x141c49f84: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3306;

    // 0x141c49f8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v3325;

    // 0x141c49fa1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe528ee1ef271ff0b;

    // 0x141c49fa7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3361;

    // 0x141c49fba: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe528ee1ef271ff0c;

    // 0x141c49fc3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3391;

    // 0x141c49fde: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2909;

    // 0x141c4a051: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x141c4a05e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3480;

    // 0x141c4a1a9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffeed0;

    // 0x141c4a1b3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x39;
    *(uint8_t*)0x7fff001fed12 = 0xde;
    *(uint8_t*)0x7fff001fed11 = 0xae;
    *(uint64_t*)0x7fff001fed10 = v3927;

    // 0x141c4a1bf: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x277b;

    // 0x141c4a211: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141c4a234: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3639;

    // 0x141c4a241: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xf4;
    *(uint8_t*)0x7fff001fec6e = 0x81;
    *(uint8_t*)0x7fff001fec6d = 0x5c;
    *(uint8_t*)0x7fff001fec6c = 0xae;
    *(uint8_t*)0x7fff001fec6b = 0x70;
    *(uint8_t*)0x7fff001fec6a = 0x20;
    *(uint8_t*)0x7fff001fec69 = 0xc9;
    *(uint64_t*)0x7fff001fec68 = v4172;

    // 0x141c4a26a: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = 0x90;
    *(uint8_t*)0x7fff001fec66 = 0x67;
    *(uint8_t*)0x7fff001fec65 = 0x5f;
    *(uint8_t*)0x7fff001fec64 = 0x2a;
    *(uint8_t*)0x7fff001fec63 = 0x75;
    *(uint8_t*)0x7fff001fec62 = 0xdd;
    *(uint8_t*)0x7fff001fec61 = 0x78;
    *(uint64_t*)0x7fff001fec60 = v4233;

    // 0x141c4a29b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x9a;
    *(uint8_t*)0x7fff001fecee = 0xe8;
    *(uint8_t*)0x7fff001feced = 0x64;
    *(uint8_t*)0x7fff001fecec = 0x65;
    *(uint8_t*)0x7fff001feceb = 0x75;
    *(uint8_t*)0x7fff001fecea = 0xde;
    *(uint8_t*)0x7fff001fece9 = 0xae;
    *(uint64_t*)0x7fff001fece8 = v4289;

    // 0x141c4a2c9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4323;

    // 0x141c4a2ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4366;

    // 0x141c4a311: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x45;
    *(uint8_t*)0x7fff001fedbe = 0x80;
    *(uint8_t*)0x7fff001fedbd = 0xe0;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0x6d;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v4317;

    // 0x141c4a33f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4160;

    // 0x141c4a376: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4539;

    // 0x141c4a39d: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141c4a457: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t405;
    *(uint8_t*)0x7fff001fedde = t406;
    *(uint8_t*)0x7fff001feddd = t407;
    *(uint8_t*)0x7fff001feddc = t408;
    *(uint8_t*)0x7fff001feddb = t409;
    *(uint8_t*)0x7fff001fedda = t410;
    *(uint8_t*)0x7fff001fedd9 = t411;
    *(uint64_t*)0x7fff001fedd8 = v4638;

    // 0x141c4a472: cmp r9, rax
    *(bytes<0>*)<sym> = t412;

    // 0x141c4a479: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4871;

    // 0x141c4a498: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4904;

    // 0x141c4a4b1: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4933;

    // 0x141c4a4cb: mov qword ptr [r15 + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t413;
    *(uint8_t*)0x7fff001fecc6 = t414;
    *(uint8_t*)0x7fff001fecc5 = t415;
    *(uint8_t*)0x7fff001fecc4 = t416;
    *(uint8_t*)0x7fff001fecc3 = t417;
    *(uint8_t*)0x7fff001fecc2 = t418;
    *(uint8_t*)0x7fff001fecc1 = t419;
    *(uint64_t*)0x7fff001fecc0 = v4960;

    // 0x141c4a4d6: mov qword ptr [r13 + rsi], rax
    *(uint64_t*)0x7fff001fecc0 = v4975;

    // 0x141c4a4de: and edi, edx
    *(bytes<0>*)<sym> = t420;

    // 0x141c4a4e0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t421;
    *(uint8_t*)0x7fff001fedb6 = t422;
    *(uint8_t*)0x7fff001fedb5 = t423;
    *(uint8_t*)0x7fff001fedb4 = t424;
    *(uint8_t*)0x7fff001fedb3 = t425;
    *(uint8_t*)0x7fff001fedb2 = t426;
    *(uint8_t*)0x7fff001fedb1 = t427;
    *(uint64_t*)0x7fff001fedb0 = v4991;

    // 0x141c4a4f8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t428;
    *(uint8_t*)0x7fff001feda6 = t429;
    *(uint8_t*)0x7fff001feda5 = t430;
    *(uint8_t*)0x7fff001feda4 = t431;
    *(uint8_t*)0x7fff001feda3 = t432;
    *(uint8_t*)0x7fff001feda2 = t433;
    *(uint8_t*)0x7fff001feda1 = t434;
    *(uint64_t*)0x7fff001feda0 = v5013;

    // 0x141c4a570: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5130;

    // 0x141c4a57e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x9a;
    *(uint8_t*)0x7fff001fed06 = 0xe8;
    *(uint8_t*)0x7fff001fed05 = 0x64;
    *(uint8_t*)0x7fff001fed04 = 0x65;
    *(uint8_t*)0x7fff001fed03 = 0x75;
    *(uint8_t*)0x7fff001fed02 = 0xde;
    *(uint8_t*)0x7fff001fed01 = 0xae;
    *(uint64_t*)0x7fff001fed00 = v5151;

    // 0x141c4a589: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v5164;

    // 0x141c4a594: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5177;

    // 0x141c4a59f: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001fecc7 = 0x67;
    *(uint8_t*)0x7fff001fecc6 = 0x17;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0xc7;
    *(uint8_t*)0x7fff001fecc3 = 0x8a;
    *(uint8_t*)0x7fff001fecc2 = 0x76;
    *(uint8_t*)0x7fff001fecc1 = 0x5c;
    *(uint64_t*)0x7fff001fecc0 = v5130;

    // 0x141c4a624: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5334;

    // 0x141c4a63e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5377;

    // 0x141c4a6b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5504;

    // 0x141c4a6f7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5584;

    // 0x141c4a6fe: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v5603;

    // 0x141c4a70c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5626;

    // 0x141c4a7be: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xe3;
    *(uint8_t*)0x7fff001feca6 = 0xb4;
    *(uint8_t*)0x7fff001feca5 = 0x1c;
    *(uint8_t*)0x7fff001feca4 = 0xdb;
    *(uint8_t*)0x7fff001feca3 = 0xc1;
    *(uint8_t*)0x7fff001feca2 = 0xdc;
    *(uint8_t*)0x7fff001feca1 = 0xca;
    *(uint64_t*)0x7fff001feca0 = v5821;

    // 0x141c4a80e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v5884;

    // 0x141c4a81f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v5901;

    // 0x141c4a82c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v5922;

    // 0x141c4a833: add qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t456;
    *(uint8_t*)0x7fff001fecfe = t457;
    *(uint8_t*)0x7fff001fecfd = t458;
    *(uint8_t*)0x7fff001fecfc = t459;
    *(uint8_t*)0x7fff001fecfb = t460;
    *(uint8_t*)0x7fff001fecfa = t461;
    *(uint8_t*)0x7fff001fecf9 = t462;
    *(uint64_t*)0x7fff001fecf8 = t232;

    // 0x141c4a842: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5960;

    // 0x141c4a84e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5977;

    // 0x141c4a856: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5992;

    // 0x141c4a8a1: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a8a8: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x7cf9ceb;

    // 0x141c4a8d5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c4a8ea: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18dc851;

    // 0x141c4a90c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x1c;
    *(uint8_t*)0x7fff001fec9e = 0x18;
    *(uint8_t*)0x7fff001fec9d = 0xdc;
    *(uint8_t*)0x7fff001fec9c = 0x85;
    *(uint8_t*)0x7fff001fec9b = 0x17;
    *(uint8_t*)0x7fff001fec9a = 0xcf;
    *(uint8_t*)0x7fff001fec99 = 0x9c;
    *(uint64_t*)0x7fff001fec98 = v6305;

    // 0x141c4a955: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x1c;
    *(uint8_t*)0x7fff001fed3e = 0x18;
    *(uint8_t*)0x7fff001fed3d = 0xdc;
    *(uint8_t*)0x7fff001fed3c = 0x85;
    *(uint8_t*)0x7fff001fed3b = 0x17;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v6394;

    // 0x141c4a9bc: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t463;
    *(uint8_t*)0x7fff001fec8e = t464;
    *(uint8_t*)0x7fff001fec8d = t465;
    *(uint8_t*)0x7fff001fec8c = t466;
    *(uint8_t*)0x7fff001fec8b = t467;
    *(uint8_t*)0x7fff001fec8a = t468;
    *(uint8_t*)0x7fff001fec89 = t469;
    *(uint64_t*)0x7fff001fec88 = v6508;

    // 0x141c4aa9c: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xf0;

    // 0x141c4aaa9: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6780;

    // 0x141c4aaf7: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t470;
    *(uint8_t*)0x7fff001fec96 = t471;
    *(uint8_t*)0x7fff001fec95 = t472;
    *(uint8_t*)0x7fff001fec94 = t473;
    *(uint8_t*)0x7fff001fec93 = t474;
    *(uint8_t*)0x7fff001fec92 = t475;
    *(uint8_t*)0x7fff001fec91 = t476;
    *(uint64_t*)0x7fff001fec90 = v6879;

    // 0x141c4ab17: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6925;

    // 0x141c4ab8d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7068;

    // 0x141c4abbf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7118;

    // 0x141c4abda: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x3e;
    *(uint8_t*)0x7fff001fecae = 0x2e;
    *(uint8_t*)0x7fff001fecad = 0xf6;
    *(uint8_t*)0x7fff001fecac = 0x8f;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xfe;
    *(uint8_t*)0x7fff001feca9 = 0x5f;
    *(uint64_t*)0x7fff001feca8 = v7151;

    // 0x141c4abe5: mov dword ptr [rbp - 0x118], r14d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141c4ac1d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0x17;
    *(uint8_t*)0x7fff001fee05 = 0xb3;
    *(uint8_t*)0x7fff001fee04 = 0xc7;
    *(uint8_t*)0x7fff001fee03 = 0x8a;
    *(uint8_t*)0x7fff001fee02 = 0x76;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v7222;

    // 0x141c4ac3a: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x76;
    *(uint8_t*)0x7fff001fecb6 = 0x67;
    *(uint8_t*)0x7fff001fecb5 = 0xcb;
    *(uint8_t*)0x7fff001fecb4 = 0xe9;
    *(uint8_t*)0x7fff001fecb3 = 0xba;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0x3;
    *(uint64_t*)0x7fff001fecb0 = v7262;

    // 0x141c4ac46: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141c4ac83: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0x17;
    *(uint8_t*)0x7fff001fee15 = 0xb3;
    *(uint8_t*)0x7fff001fee14 = 0xc7;
    *(uint8_t*)0x7fff001fee13 = 0x8a;
    *(uint8_t*)0x7fff001fee12 = 0x76;
    *(uint8_t*)0x7fff001fee11 = 0x5c;
    *(uint64_t*)0x7fff001fee10 = v7337;

    // 0x141c4ac96: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7354;

    // 0x141c4acc0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0xe1;
    *(uint8_t*)0x7fff001fed95 = 0x5e;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint8_t*)0x7fff001fed93 = 0x8c;
    *(uint8_t*)0x7fff001fed92 = 0x1e;
    *(uint8_t*)0x7fff001fed91 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v7412;

    // 0x141c4accb: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141c4ad1b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7531;

    // 0x141c4ad5d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7630;

    // 0x141c4ad68: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t477;
    *(uint8_t*)0x7fff001fedce = t478;
    *(uint8_t*)0x7fff001fedcd = t479;
    *(uint8_t*)0x7fff001fedcc = t480;
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint64_t*)0x7fff001fedc8 = v7647;

    // 0x141c4ae59: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8006;

    // 0x141c4ae7b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t484;
    *(uint8_t*)0x7fff001fecbe = t485;
    *(uint8_t*)0x7fff001fecbd = t486;
    *(uint8_t*)0x7fff001fecbc = t487;
    *(uint8_t*)0x7fff001fecbb = t488;
    *(uint8_t*)0x7fff001fecba = t489;
    *(uint8_t*)0x7fff001fecb9 = t490;
    *(uint64_t*)0x7fff001fecb8 = v8058;

    // 0x141c4af34: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x67;
    *(uint8_t*)0x7fff001fee1e = 0x17;
    *(uint8_t*)0x7fff001fee1d = 0x33;
    *(uint8_t*)0x7fff001fee1c = 0xc8;
    *(uint8_t*)0x7fff001fee1b = 0x8a;
    *(uint8_t*)0x7fff001fee1a = 0x56;
    *(uint8_t*)0x7fff001fee19 = 0x6c;
    *(uint64_t*)0x7fff001fee18 = v8318;

    // 0x141c4af63: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t491;
    *(uint8_t*)0x7fff001fed66 = t492;
    *(uint8_t*)0x7fff001fed65 = t493;
    *(uint8_t*)0x7fff001fed64 = t494;
    *(uint8_t*)0x7fff001fed63 = t495;
    *(uint8_t*)0x7fff001fed62 = t496;
    *(uint8_t*)0x7fff001fed61 = t497;
    *(uint64_t*)0x7fff001fed60 = v8397;

    // 0x141c4af84: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8437;

    // 0x141c4afb0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v8504;

    // 0x141c4afc7: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8535;

    // 0x141c4afd5: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8560;

    // 0x141c4b001: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v8613;

    // 0x141c4b012: or ecx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x141c4b014: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t499;

    // 0x141c4b01e: sub r11d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141c4b032: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x4b;
    *(uint8_t*)0x7fff001fed4e = 0x41;
    *(uint8_t*)0x7fff001fed4d = 0x65;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0x31;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0x2d;
    *(uint64_t*)0x7fff001fed48 = v8674;

    // 0x141c4b040: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t501;
    *(uint8_t*)0x7fff001fedd6 = t502;
    *(uint8_t*)0x7fff001fedd5 = t503;
    *(uint8_t*)0x7fff001fedd4 = t504;
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint64_t*)0x7fff001fedd0 = v8694;

    // 0x141c4b055: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t508;
    *(uint8_t*)0x7fff001fed86 = t509;
    *(uint8_t*)0x7fff001fed85 = t510;
    *(uint8_t*)0x7fff001fed84 = t511;
    *(uint8_t*)0x7fff001fed83 = t512;
    *(uint8_t*)0x7fff001fed82 = t513;
    *(uint8_t*)0x7fff001fed81 = t514;
    *(uint64_t*)0x7fff001fed80 = v8723;

    // 0x141c4b061: mov ebx, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x141c4b064: and ebx, edi
    *(bytes<0>*)<sym> = t516;

    // 0x141c4b066: and eax, edi
    *(bytes<0>*)<sym> = t517;

    // 0x141c4b068: and r11d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x141c4b072: mov r12d, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x141c4b075: and r12d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x141c4b082: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t521;

    // 0x141c4b086: or ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141c4b08b: cmp ebx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x141c4b094: cmp r11d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x141c4b0b3: mov qword ptr [rax + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v8847;

    // 0x141c4b0b7: add r9d, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x141c4b0bd: and ebx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x141c4b0bf: sub r9d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x141c4b0c2: sub r9d, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x141c4b0c5: and edi, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x141c4b0e4: or r13d, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x141c4b0e9: cmp r12d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x141c4b0f0: add edx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141c4b0f6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t533;

    // 0x141c4b100: and r12d, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x141c4b103: or r12d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141c4b108: cmp edi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x141c4b115: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v9022;

    // 0x141c4b11f: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v9035;

    // 0x141c4b12a: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v9048;

    // 0x141c4b135: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9061;

    // 0x141c4b139: mov qword ptr [rsi + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t558;
    *(uint8_t*)0x7fff001fee96 = t559;
    *(uint8_t*)0x7fff001fee95 = t560;
    *(uint8_t*)0x7fff001fee94 = t561;
    *(uint8_t*)0x7fff001fee93 = t562;
    *(uint8_t*)0x7fff001fee92 = t563;
    *(uint8_t*)0x7fff001fee91 = t564;
    *(uint64_t*)0x7fff001fee90 = v8664;

    // 0x141c4b140: add ecx, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x141c4b143: neg ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141c4b147: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t567;

    // 0x141c4b151: and esi, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x141c4b154: or esi, edx
    *(bytes<0>*)<sym> = t569;

    // 0x141c4b156: add esi, r13d
    *(bytes<0>*)<sym> = t570;

    // 0x141c4b159: add eax, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x141c4b15c: add eax, r12d
    *(bytes<0>*)<sym> = t572;

    // 0x141c4b15f: sub eax, esi
    *(bytes<0>*)<sym> = t573;

    // 0x141c4b1a6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9245;

    // 0x141c4b1e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xffffffe575deae30;

    // 0x141c4b1f0: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141c4b274: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v9557;

    // 0x141c4b305: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t581;
    *(uint8_t*)0x7fff001fef36 = t582;
    *(uint8_t*)0x7fff001fef35 = t583;
    *(uint8_t*)0x7fff001fef34 = t584;
    *(uint8_t*)0x7fff001fef33 = t585;
    *(uint8_t*)0x7fff001fef32 = t586;
    *(uint8_t*)0x7fff001fef31 = t587;
    *(uint64_t*)0x7fff001fef30 = v9739;

    // 0x141c4b35e: mov qword ptr [r9 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9821;

    // 0x141c4b3b2: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
    *(uint64_t*)0x7fff001fef60 = v9923;

    // 0x141c4b407: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t595;
    *(uint8_t*)0x7fff001fef96 = t596;
    *(uint8_t*)0x7fff001fef95 = t597;
    *(uint8_t*)0x7fff001fef94 = t598;
    *(uint8_t*)0x7fff001fef93 = t599;
    *(uint8_t*)0x7fff001fef92 = t600;
    *(uint8_t*)0x7fff001fef91 = t601;
    *(uint64_t*)0x7fff001fef90 = v10032;

    // 0x141c4b480: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
    *(uint64_t*)0x7fff001fef98 = v10146;

    // 0x141c4b4cf: mov qword ptr [rsi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10273;

    // 0x141c4b4d6: mov qword ptr [rsi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10265;

    // 0x141c4b54a: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v10441;

    // 0x141c4b5a2: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v10528;

    // 0x1403ec7f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ec7fc;

    // 0x1403ec804: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ec808;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t623;
    *(uint8_t*)0x1c18dc8517cf9ceb = t623;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t624;
    *(uint8_t*)0x1c18dc8517cf9ceb = t624;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t625;
    *(uint8_t*)0x1c18dc8517cf9ceb = t625;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t626;
    *(uint8_t*)0x1c18dc8517cf9ceb = t626;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t627;
    *(uint8_t*)0x1c18dc8517cf9ceb = t627;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t628;
    *(uint8_t*)0x1c18dc8517cf9ceb = t628;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t629;
    *(uint8_t*)0x1c18dc8517cf9ceb = t629;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t630;
    *(uint8_t*)0x1c18dc8517cf9ceb = t630;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t631;
    *(uint8_t*)0x1c18dc8517cf9ceb = t631;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t632;
    *(uint8_t*)0x1c18dc8517cf9ceb = t632;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t633;
    *(uint8_t*)0x1c18dc8517cf9ceb = t633;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t634;
    *(uint8_t*)0x1c18dc8517cf9ceb = t634;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t635;
    *(uint8_t*)0x1c18dc8517cf9ceb = t635;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t636;
    *(uint8_t*)0x1c18dc8517cf9ceb = t636;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t637;
    *(uint8_t*)0x1c18dc8517cf9ceb = t637;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t638;
    *(uint8_t*)0x1c18dc8517cf9ceb = t638;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t639;
    *(uint8_t*)0x1c18dc8517cf9ceb = t639;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t640;
    *(uint8_t*)0x1c18dc8517cf9ceb = t640;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t641;
    *(uint8_t*)0x1c18dc8517cf9ceb = t641;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t642;
    *(uint8_t*)0x1c18dc8517cf9ceb = t642;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t643;
    *(uint8_t*)0x1c18dc8517cf9ceb = t643;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t644;
    *(uint8_t*)0x1c18dc8517cf9ceb = t644;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t645;
    *(uint8_t*)0x1c18dc8517cf9ceb = t645;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t646;
    *(uint8_t*)0x1c18dc8517cf9ceb = t646;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t647;
    *(uint8_t*)0x1c18dc8517cf9ceb = t647;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t648;
    *(uint8_t*)0x1c18dc8517cf9ceb = t648;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t649;
    *(uint8_t*)0x1c18dc8517cf9ceb = t649;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t660;
    *(uint8_t*)0x1c18dc8517cf9ceb = t660;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t661;
    *(uint8_t*)0x1c18dc8517cf9ceb = t661;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t662;
    *(uint8_t*)0x1c18dc8517cf9ceb = t662;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t663;
    *(uint8_t*)0x1c18dc8517cf9ceb = t663;
```
