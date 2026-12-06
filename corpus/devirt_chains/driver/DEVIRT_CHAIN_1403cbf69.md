# Devirtualized pseudocode — chain driver_1403cbf69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbf69` |
| seed | `0x97d5ae170f079da2` |
| insns_emulated | `4000` |
| expected_insns | `1048` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d9e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 992 |
| raw mem_writes | 6960 |
| stmts after lifting | 7952 |
| constant-only writes before fold | 6948 |
| constant-only writes after fold  | 6948 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 6370 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d9e5
```

## CSE common sub-expressions

```
    t1 = (v4518 ^ v4514)
    t2 = (v4520 * v4514)
    t3 = (v4531 >> 0x3c)
    t4 = (v4540 >> 0x20)
    t5 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
    t6 = (v4549 ^ v4527)
    t7 = (v4566 * v4514)
    t8 = (v4581 ^ v4579)
    t9 = (v4585 * v4579)
   t10 = (v4596 >> 0x3c)
   t11 = (v4605 >> 0x20)
   t12 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t13 = (v4614 ^ v4592)
   t14 = (v4630 ^ v4628)
   t15 = (v4632 * v4628)
   t16 = (v4643 >> 0x3c)
   t17 = (v4652 >> 0x20)
   t18 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t19 = (v4621 * v4579)
   t20 = (v4661 ^ v4639)
   t21 = (v4672 * v4628)
   t22 = (v4679 ^ v4668)
   t23 = (v4692 ^ v4690)
   t24 = (v4694 * v4690)
   t25 = (v4705 >> 0x3c)
   t26 = (v4714 >> 0x20)
   t27 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
   t28 = (v4730 ^ v4683)
   t29 = (v4723 ^ v4701)
   t30 = (v4739 * v4690)
   t31 = (v4746 ^ v4668)
   t32 = (v4757 ^ v4750)
   t33 = (v4577 ^ v4668)
   t34 = (v4809 + v4791)
   t35 = (v4759 | v4732)
   t36 = concat(0x0, ((v4831 == 1) ? 0x1 : 0x0))
   t37 = (v4837 ^ v4835)
   t38 = (v4839 * v4835)
   t39 = (v4850 >> 0x3c)
   t40 = (v4859 >> 0x20)
   t41 = (v4861 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
   t42 = (v4868 ^ v4846)
   t43 = (v4875 * v4835)
   t44 = (v4882 ^ v4668)
   t45 = concat(0x0, ((v4901 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4907)
   t47 = (v4811 * v4915)
   t48 = (v5141 - v5115)
   t49 = (v5151 + v5115)
   t50 = (v5323 - v5330)
   t51 = (v5346 + v5338)
   t52 = (v5360 ^ v5356)
   t53 = (v5362 * v5356)
   t54 = (v5373 >> 0x3c)
   t55 = (v5382 >> 0x20)
   t56 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
   t57 = (v5391 ^ v5369)
   t58 = (v5410 * v5356)
   t59 = (v5423 ^ v5421)
   t60 = (v5425 * v5421)
   t61 = (v5436 >> 0x3c)
   t62 = (v5445 >> 0x20)
   t63 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t64 = (v5454 ^ v5432)
   t65 = (v5461 * v5421)
   t66 = (v5417 ^ v5468)
   t67 = (v5358 ^ v5479)
   t68 = (v5483 * v5479)
   t69 = (v5494 >> 0x3c)
   t70 = (v5503 >> 0x20)
   t71 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
   t72 = (v5519 ^ v5472)
   t73 = (v5512 ^ v5490)
   t74 = (v5541 * v5479)
   t75 = (v5548 ^ v5468)
   t76 = (v5561 ^ v5559)
   t77 = (v5565 * v5559)
   t78 = (v5576 >> 0x3c)
   t79 = (v5585 >> 0x20)
   t80 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
   t81 = (v5601 ^ v5552)
   t82 = (v5594 ^ v5572)
   t83 = (v5623 * v5559)
   t84 = (v5630 ^ v5468)
   t85 = (v5641 ^ v5634)
   t86 = (v5674 - v5402)
   t87 = (v5701 | v5528)
   t88 = (v5703 | v5650)
   t89 = concat(0x0, ((v5715 == 1) ? 0x1 : 0x0))
   t90 = (v5743 ^ v5741)
   t91 = (v5745 * v5741)
   t92 = (v5756 >> 0x3c)
   t93 = (v5765 >> 0x20)
   t94 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
   t95 = (v5774 ^ v5752)
   t96 = (v5781 * v5741)
   t97 = (v5788 ^ v5468)
   t98 = (v5810 - v5402)
   t99 = (v5828 + v5820)
  t100 = (v6137 - v6129)
  t101 = (v6139 + 0x81ffd)
  t102 = (v6283 - v5402)
  t103 = (v6317 + v6309)
  t104 = (v6129 + v2792)
  t105 = (v6343 + v6335)
  t106 = (v6378 * v6380)
  t107 = (v6386 * v6380)
  t108 = (v6394 * v6392)
  t109 = (v6396 + v6382)
  t110 = (v6388 * v6376)
  t111 = (v6412 * v6380)
  t112 = (v6414 + v6408)
  t113 = (v6426 + v6418)
  t114 = (v6392 * v6380)
  t115 = (v6408 - v6436)
  t116 = (v6455 + v6451)
  t117 = (v6400 + v6436)
  t118 = zext<?>(v6515)
  t119 = zext<?>(v6518)
  t120 = zext<?>(v6526)
  t121 = zext<?>(v6529)
  t122 = zext<?>(v6537)
  t123 = zext<?>(v6546)
  t124 = zext<?>(v6549)
  t125 = zext<?>(v6557)
  t126 = zext<?>(v6566)
  t127 = zext<?>(v6569)
  t128 = zext<?>(v6578)
  t129 = (v6586 >> 0x1b)
  t130 = zext<?>(v6595)
  t131 = zext<?>(v6598)
  t132 = (v6606 >> 0x1a)
  t133 = zext<?>(v6615)
  t134 = concat(0x0, (((~(v6632) & ~(v6636)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6648)
  t136 = zext<?>(v6659)
  t137 = zext<?>(v6668)
  t138 = (v6669 << 0x1b)
  t139 = (v6579 | v6679)
  t140 = zext<?>(v6693)
  t141 = zext<?>(v6701)
  t142 = (v6709 >> 0x36)
  t143 = (v6380 >> 0x35)
  t144 = zext<?>(v6725)
  t145 = concat(0x0, (((~(v6742) & ~(v6746)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6757)
  t147 = concat(0x0, ((v6764 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6768)
  t149 = zext<?>(v6776)
  t150 = zext<?>(v6784)
  t151 = concat(extract<63:16>(v6711), (extract<15:0>(v6711) + zext<?>(v6795)))
  t152 = zext<?>(v6809)
  t153 = (v6818 & v6686)
  t154 = zext<?>(v6827)
  t155 = (v6828 << 0x36)
  t156 = (v6820 + v6836)
  t157 = (v6843 + v6418)
  t158 = (v6851 - v6436)
  t159 = (v6926 * v6928)
  t160 = (v6936 * v6928)
  t161 = (v6942 * v6938)
  t162 = (v6938 * v6948)
  t163 = (v6950 + v6930)
  t164 = (v6964 * v6962)
  t165 = (v6972 + v6944)
  t166 = (v6954 + v6990)
  t167 = (v6944 - v6990)
  t168 = (v7010 * v6928)
  t169 = (v7017 * v6948)
  t170 = (v7019 + v7002)
  t171 = (v7023 + v7002)
  t172 = (v7099 * v7101)
  t173 = (v7107 * v7101)
  t174 = (v7113 * v7109)
  t175 = (v7115 + v7103)
  t176 = (v7127 * v7109)
  t177 = (v7142 * v7101)
  t178 = (v7144 + v7129)
  t179 = (v7101 * v7140)
  t180 = (v7168 + v7160)
  t181 = (v7175 + v7129)
  t182 = (v7119 + v7156)
  t183 = (v7183 - v7156)
  t184 = (v7207 + v7199)
  t185 = concat(extract<63:8>(v7191), 0x0)
  t186 = concat(extract<63:8>(v6934), 0x8c)
  t187 = concat(extract<63:8>(v7191), 0x8c)
  t188 = (v7382 - v7384)
  t189 = (v7386 - v3843)
  t190 = (v7404 + v7402)
  t191 = (v7414 | v5603)
  t192 = concat(extract<63:8>(v7402), 0x1)
  t193 = concat(extract<63:8>(v6934), 0x8d)
  t194 = zext<?>(v7432)
  t195 = (v7416 | v5521)
  t196 = concat(extract<63:8>(v7221), ((v7440 == 0) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v7221), (((v7440 == 0) ? 0x1 : 0x0) | 0x1))
  t198 = concat(extract<63:8>(v7221), ((((v7440 == 0) ? 0x1 : 0x0) | 0x1) & 0x8d))
  t199 = zext<?>(v7531)
  t200 = (v7534 * v7406)
  t201 = (v7547 + v7541)
  t202 = (v7574 * v7576)
  t203 = (v7584 * v7576)
  t204 = (v7590 * v7586)
  t205 = (v7586 * v7596)
  t206 = (v7598 + v7578)
  t207 = (v7612 * v7610)
  t208 = (v7622 + v7614)
  t209 = (v7637 + v7629)
  t210 = (v7639 + v7592)
  t211 = (v7602 + v7657)
  t212 = (v7592 - v7657)
  t213 = (v7679 + v7614)
  t214 = (v7694 * v7576)
  t215 = (v7701 + v7669)
  t216 = (v7686 + v7669)
  t217 = (v7735 + v7727)
  t218 = (v7749 * v7751)
  t219 = (v7753 + v7669)
  t220 = (v7820 + v4791)
  t221 = (v7822 * v7582)
  t222 = (v7834 - v7830)
  t223 = (v7844 + v7836)
  t224 = (v7868 - v7860)
  t225 = (v6276 - v7860)
  t226 = (v7898 + v7890)
  t227 = (v7860 + v2792)
  t228 = (v7928 + v7920)
  t229 = (v7582 * v7959)
  t230 = (v7965 + v7961)
  t231 = (v7961 - v7975)
  t232 = (v7987 + v7979)
  t233 = (v8009 + v8001)
  t234 = (v7957 * v8023)
  t235 = (v8041 + v8023)
  t236 = (v8025 + v3007)
  t237 = (v8061 + v7975)
  t238 = (v8109 + v8101)
  t239 = (v8111 + v6357)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2805)
  t325 = extract<55:48>(v2805)
  t326 = extract<47:40>(v2805)
  t327 = extract<39:32>(v2805)
  t328 = extract<31:24>(v2805)
  t329 = extract<23:16>(v2805)
  t330 = extract<15:8>(v2805)
  t331 = extract<63:56>(v2966)
  t332 = extract<55:48>(v2966)
  t333 = extract<47:40>(v2966)
  t334 = extract<39:32>(v2966)
  t335 = extract<31:24>(v2966)
  t336 = extract<23:16>(v2966)
  t337 = extract<15:8>(v2966)
  t338 = extract<63:56>(v2994)
  t339 = extract<55:48>(v2994)
  t340 = extract<47:40>(v2994)
  t341 = extract<39:32>(v2994)
  t342 = extract<31:24>(v2994)
  t343 = extract<23:16>(v2994)
  t344 = extract<15:8>(v2994)
  t345 = extract<63:56>(v3037)
  t346 = extract<55:48>(v3037)
  t347 = extract<47:40>(v3037)
  t348 = extract<39:32>(v3037)
  t349 = extract<31:24>(v3037)
  t350 = extract<23:16>(v3037)
  t351 = extract<15:8>(v3037)
  t352 = extract<63:56>(v3050)
  t353 = extract<55:48>(v3050)
  t354 = extract<47:40>(v3050)
  t355 = extract<39:32>(v3050)
  t356 = extract<31:24>(v3050)
  t357 = extract<23:16>(v3050)
  t358 = extract<15:8>(v3050)
  t359 = extract<63:56>(v3063)
  t360 = extract<55:48>(v3063)
  t361 = extract<47:40>(v3063)
  t362 = extract<39:32>(v3063)
  t363 = extract<31:24>(v3063)
  t364 = extract<23:16>(v3063)
  t365 = extract<15:8>(v3063)
  t366 = extract<63:56>(v3076)
  t367 = extract<55:48>(v3076)
  t368 = extract<47:40>(v3076)
  t369 = extract<39:32>(v3076)
  t370 = extract<31:24>(v3076)
  t371 = extract<23:16>(v3076)
  t372 = extract<15:8>(v3076)
  t373 = extract<63:56>(v3089)
  t374 = extract<55:48>(v3089)
  t375 = extract<47:40>(v3089)
  t376 = extract<39:32>(v3089)
  t377 = extract<31:24>(v3089)
  t378 = extract<23:16>(v3089)
  t379 = extract<15:8>(v3089)
  t380 = extract<63:56>(v3035)
  t381 = extract<55:48>(v3035)
  t382 = extract<47:40>(v3035)
  t383 = extract<39:32>(v3035)
  t384 = extract<31:24>(v3035)
  t385 = extract<23:16>(v3035)
  t386 = extract<15:8>(v3035)
  t387 = extract<63:56>(v2992)
  t388 = extract<55:48>(v2992)
  t389 = extract<47:40>(v2992)
  t390 = extract<39:32>(v2992)
  t391 = extract<31:24>(v2992)
  t392 = extract<23:16>(v2992)
  t393 = extract<15:8>(v2992)
  t394 = extract<63:56>(v3033)
  t395 = extract<55:48>(v3033)
  t396 = extract<47:40>(v3033)
  t397 = extract<39:32>(v3033)
  t398 = extract<31:24>(v3033)
  t399 = extract<23:16>(v3033)
  t400 = extract<15:8>(v3033)
  t401 = extract<63:56>(v3538)
  t402 = extract<55:48>(v3538)
  t403 = extract<47:40>(v3538)
  t404 = extract<39:32>(v3538)
  t405 = extract<31:24>(v3538)
  t406 = extract<23:16>(v3538)
  t407 = extract<15:8>(v3538)
  t408 = extract<63:56>(v4791)
  t409 = extract<55:48>(v4791)
  t410 = extract<47:40>(v4791)
  t411 = extract<39:32>(v4791)
  t412 = extract<31:24>(v4791)
  t413 = extract<23:16>(v4791)
  t414 = extract<15:8>(v4791)
  t415 = (v4886 - v4893)
  t416 = (extract<31:0>(v4905) & extract<31:0>(v4833))
  t417 = extract<63:56>(v4908)
  t418 = extract<55:48>(v4908)
  t419 = extract<47:40>(v4908)
  t420 = extract<39:32>(v4908)
  t421 = extract<31:24>(v4907)
  t422 = extract<23:16>(v4907)
  t423 = extract<15:8>(v4907)
  t424 = extract<63:56>(v5521)
  t425 = extract<55:48>(v5521)
  t426 = extract<47:40>(v5521)
  t427 = extract<39:32>(v5521)
  t428 = extract<31:24>(v5521)
  t429 = extract<23:16>(v5521)
  t430 = extract<15:8>(v5521)
  t431 = extract<63:56>(v5603)
  t432 = extract<55:48>(v5603)
  t433 = extract<47:40>(v5603)
  t434 = extract<39:32>(v5603)
  t435 = extract<31:24>(v5603)
  t436 = extract<23:16>(v5603)
  t437 = extract<15:8>(v5603)
  t438 = extract<63:56>(v5643)
  t439 = extract<55:48>(v5643)
  t440 = extract<47:40>(v5643)
  t441 = extract<39:32>(v5643)
  t442 = extract<31:24>(v5643)
  t443 = extract<23:16>(v5643)
  t444 = extract<15:8>(v5643)
  t445 = extract<63:56>(v5792)
  t446 = extract<55:48>(v5792)
  t447 = extract<47:40>(v5792)
  t448 = extract<39:32>(v5792)
  t449 = extract<31:24>(v5792)
  t450 = extract<23:16>(v5792)
  t451 = extract<15:8>(v5792)
  t452 = extract<63:56>(v6357)
  t453 = extract<55:48>(v6357)
  t454 = extract<47:40>(v6357)
  t455 = extract<39:32>(v6357)
  t456 = extract<31:24>(v6357)
  t457 = extract<23:16>(v6357)
  t458 = extract<15:8>(v6357)
  t459 = extract<63:56>(v6436)
  t460 = extract<55:48>(v6436)
  t461 = extract<47:40>(v6436)
  t462 = extract<39:32>(v6436)
  t463 = extract<31:24>(v6436)
  t464 = extract<23:16>(v6436)
  t465 = extract<15:8>(v6436)
  t466 = extract<31:0>(v6380)
  t467 = (v6515 & 0x7ffffff)
  t468 = (v6526 & 0x2e88ce7)
  t469 = (v6529 + v6529)
  t470 = extract<31:0>((0x6e88ce7 + v6380))
  t471 = (v6546 & 0x7ffffff)
  t472 = -(v6537)
  t473 = extract<31:0>((v6380 + v6558))
  t474 = (v6566 + 0x6e88ce7)
  t475 = (v6569 & 0x7ffffff)
  t476 = extract<31:0>(v6588)
  t477 = (v6595 & 0x7ffffff)
  t478 = (extract<31:0>(v6608) & 0x9e532f)
  t479 = (v6578 - v6549)
  t480 = (v6549 - v6518)
  t481 = ((extract<31:0>(v6588) + 0x44f2997) + zext<?>(v6642))
  t482 = (v6648 - v6615)
  t483 = (v6659 - extract<31:0>(v6638))
  t484 = (v6668 & 0x7ffffff)
  t485 = (v6648 & 0x7ffffff)
  t486 = (extract<31:0>(v6718) & 0x1af)
  t487 = (v6693 - v6701)
  t488 = (v6615 + extract<31:0>(v6638))
  t489 = (extract<31:0>(v6766) & extract<31:0>(v6638))
  t490 = (v6768 | extract<31:0>(v6748))
  t491 = (v6776 + v6725)
  t492 = (v6701 - v6598)
  t493 = (extract<31:0>(v6801) - v6784)
  t494 = (v6809 + 0xd7)
  t495 = extract<63:56>(v7080)
  t496 = extract<55:48>(v7080)
  t497 = extract<47:40>(v7080)
  t498 = extract<39:32>(v7080)
  t499 = extract<31:24>(v7080)
  t500 = extract<23:16>(v7080)
  t501 = extract<15:8>(v7080)
  t502 = extract<31:0>(v7425)
  t503 = extract<63:56>(v7444)
  t504 = extract<55:48>(v7444)
  t505 = extract<47:40>(v7444)
  t506 = extract<39:32>(v7444)
  t507 = extract<31:24>(v7444)
  t508 = extract<23:16>(v7444)
  t509 = extract<15:8>(v7444)
  t510 = extract<63:56>(v6918)
  t511 = extract<55:48>(v6918)
  t512 = extract<47:40>(v6918)
  t513 = extract<39:32>(v6918)
  t514 = extract<31:24>(v6918)
  t515 = extract<23:16>(v6918)
  t516 = extract<15:8>(v6918)
  t517 = extract<63:56>(v7468)
  t518 = extract<55:48>(v7468)
  t519 = extract<47:40>(v7468)
  t520 = extract<39:32>(v7468)
  t521 = extract<31:24>(v7468)
  t522 = extract<23:16>(v7468)
  t523 = extract<15:8>(v7468)
  t524 = extract<63:56>(v7221)
  t525 = extract<55:48>(v7221)
  t526 = extract<47:40>(v7221)
  t527 = extract<39:32>(v7221)
  t528 = extract<31:24>(v7221)
  t529 = extract<23:16>(v7221)
  t530 = extract<15:8>(v7221)
  t531 = ((((v7440 == 0) ? 0x1 : 0x0) | 0x1) & 0x8d)
  t532 = zext<?>(v7530)
  t533 = extract<63:56>(v7555)
  t534 = extract<55:48>(v7555)
  t535 = extract<47:40>(v7555)
  t536 = extract<39:32>(v7555)
  t537 = extract<31:24>(v7555)
  t538 = extract<23:16>(v7555)
  t539 = extract<15:8>(v7555)
  t540 = extract<63:56>(v7801)
  t541 = extract<55:48>(v7801)
  t542 = extract<47:40>(v7801)
  t543 = extract<39:32>(v7801)
  t544 = extract<31:24>(v7801)
  t545 = extract<23:16>(v7801)
  t546 = extract<15:8>(v7801)
  t547 = extract<63:56>(v7938)
  t548 = extract<55:48>(v7938)
  t549 = extract<47:40>(v7938)
  t550 = extract<39:32>(v7938)
  t551 = extract<31:24>(v7938)
  t552 = extract<23:16>(v7938)
  t553 = extract<15:8>(v7938)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14205ca47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420f360f: mov rbp, rsp
    rbp = v2770;

    // 0x1420f3619: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420f3624: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420f3630: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1420f3638: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1420f3696: mov rsi, rdx
    rsi = v2916;

    // 0x1420f36ac: imul rdi, rax
    rdi = v2936;

    // 0x1420f36b6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1420f36c8: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1420f36cd: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1420f36dc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1420f36e8: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1420f36f4: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1420f36fc: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1420f3704: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x1420f3713: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1420f371f: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1420f372b: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1420f373a: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1420f3764: mov r11, rdx
    r11 = v2916;

    // 0x1420f3777: imul rbx, rax
    rbx = v3136;

    // 0x1420f379c: mov r10, rdx
    r10 = v2916;

    // 0x1420f37af: imul r11, rax
    r11 = v3198;

    // 0x1420f37d4: mov r9, rdx
    r9 = v2916;

    // 0x1420f37e7: imul r10, rax
    r10 = v3260;

    // 0x1420f380c: mov r8, rdx
    r8 = v2916;

    // 0x1420f381f: imul r9, rax
    r9 = v3322;

    // 0x1420f3844: mov r8, rdx
    r8 = v2916;

    // 0x1420f3857: imul r9, rax
    r9 = v3384;

    // 0x1420f387c: mov r8, rdx
    r8 = v2916;

    // 0x1420f388f: imul r9, rax
    r9 = v3446;

    // 0x1420f38b4: mov r8, rdx
    r8 = v2916;

    // 0x1420f38c7: imul r9, rax
    r9 = v3508;

    // 0x1420f38db: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3050;

    // 0x1420f3931: imul rdi, rax
    rdi = v3570;

    // 0x1420f3939: mov r9, r8
    r9 = v3599;

    // 0x1420f3958: mov rsi, rcx
    rsi = v3671;

    // 0x1420f396b: imul r8, rax
    r8 = v3685;

    // 0x1420f39a0: mov r11, r14
    r11 = v2820;

    // 0x1420f39c7: mov rsi, r13
    rsi = v2818;

    // 0x1420f39ea: imul r8, rax
    r8 = v3818;

    // 0x1420f3a20: mov r9, qword ptr [rbp - 0x18]
    r9 = v2878;

    // 0x1420f3a28: add rcx, r8
    rcx = v3826;

    // 0x1420f3a4a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2848;

    // 0x1420f3a52: add rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x1420f3a5d: add rdx, r8
    rdx = v3914;

    // 0x1420f3a95: imul rdx, rax
    rdx = v4018;

    // 0x1420f3aad: add r13, rdx
    r13 = v4043;

    // 0x1420f3ab5: mov rax, qword ptr [rbp - 0x50]
    rax = v3020;

    // 0x1420f3ab9: mov r15, rax
    r15 = v4079;

    // 0x1420f3abf: mov r11, rax
    r11 = v4079;

    // 0x1420f3ad0: mov rdx, rbx
    rdx = v4106;

    // 0x1420f3ade: mov rcx, rsi
    rcx = v4119;

    // 0x1420f3aec: add rcx, r9
    rcx = v4132;

    // 0x1420f3aef: mov r10, rcx
    r10 = v4136;

    // 0x1420f3af2: add rcx, rdx
    rcx = v4112;

    // 0x1420f3b19: add r12, r12
    r12 = v4183;

    // 0x1420f3b26: add rcx, r8
    rcx = v4198;

    // 0x1420f3b29: mov rdi, rcx
    rdi = v4200;

    // 0x1420f3b2c: sub rcx, r12
    rcx = v4200;

    // 0x1420f3b85: mov r15, rdx
    r15 = v4163;

    // 0x1420f3bd4: mov r14, qword ptr [rbp - 0x70]
    r14 = v3751;

    // 0x1420f3bf3: mov r8, qword ptr [rbp - 0x88]
    r8 = v2994;

    // 0x1420f3bfa: mov rdi, r8
    rdi = v4516;

    // 0x1420f3bfd: xor rdi, rsi
    rdi = t1;

    // 0x1420f3c00: imul rdi, rsi
    rdi = t2;

    // 0x1420f3c04: mov rcx, rdi
    rcx = v4527;

    // 0x1420f3c07: shr rcx, 0x3c
    rcx = t3;

    // 0x1420f3c0b: mov r9, rdi
    r9 = v4527;

    // 0x1420f3c0e: shr r9, 0x20
    r9 = t4;

    // 0x1420f3c12: shr r9, cl
    r9 = t5;

    // 0x1420f3c22: xor r9, rdi
    r9 = t6;

    // 0x1420f3c25: imul r9, rsi
    r9 = t7;

    // 0x1420f3c29: mov r10, r9
    r10 = v4573;

    // 0x1420f3c36: mov rdi, r8
    rdi = v4516;

    // 0x1420f3c39: mov rax, r8
    rax = v4516;

    // 0x1420f3c3c: xor rdi, rdx
    rdi = t8;

    // 0x1420f3c3f: imul rdi, rdx
    rdi = t9;

    // 0x1420f3c43: mov rcx, rdi
    rcx = v4592;

    // 0x1420f3c46: shr rcx, 0x3c
    rcx = t10;

    // 0x1420f3c4a: mov rsi, rdi
    rsi = v4592;

    // 0x1420f3c4d: shr rsi, 0x20
    rsi = t11;

    // 0x1420f3c51: shr rsi, cl
    rsi = t12;

    // 0x1420f3c54: xor rsi, rdi
    rsi = t13;

    // 0x1420f3c61: mov r9, rax
    r9 = v4583;

    // 0x1420f3c64: xor r9, r8
    r9 = t14;

    // 0x1420f3c67: imul r9, r8
    r9 = t15;

    // 0x1420f3c6b: mov rcx, r9
    rcx = v4639;

    // 0x1420f3c6e: shr rcx, 0x3c
    rcx = t16;

    // 0x1420f3c72: mov rdi, r9
    rdi = v4639;

    // 0x1420f3c75: shr rdi, 0x20
    rdi = t17;

    // 0x1420f3c79: shr rdi, cl
    rdi = t18;

    // 0x1420f3c7c: imul rsi, rdx
    rsi = t19;

    // 0x1420f3c80: xor rdi, r9
    rdi = t20;

    // 0x1420f3c83: imul rdi, r8
    rdi = t21;

    // 0x1420f3c87: xor rdi, rsi
    rdi = t22;

    // 0x1420f3c94: mov r8, rax
    r8 = v4583;

    // 0x1420f3c97: xor r8, rdx
    r8 = t23;

    // 0x1420f3c9a: imul r8, rdx
    r8 = t24;

    // 0x1420f3c9e: mov rcx, r8
    rcx = v4701;

    // 0x1420f3ca1: shr rcx, 0x3c
    rcx = t25;

    // 0x1420f3ca5: mov r9, r8
    r9 = v4701;

    // 0x1420f3ca8: shr r9, 0x20
    r9 = t26;

    // 0x1420f3cac: shr r9, cl
    r9 = t27;

    // 0x1420f3cb9: xor rcx, rdi
    rcx = t28;

    // 0x1420f3cbc: xor r9, r8
    r9 = t29;

    // 0x1420f3cbf: imul r9, rdx
    r9 = t30;

    // 0x1420f3cc3: xor r9, rsi
    r9 = t31;

    // 0x1420f3cd0: xor r8, r9
    r8 = t32;

    // 0x1420f3cd3: mov r12, qword ptr [rbp - 0x18]
    r12 = v2878;

    // 0x1420f3cdb: add r11, r15
    r11 = v4469;

    // 0x1420f3ce5: xor r10, rsi
    r10 = t33;

    // 0x1420f3cf9: add rdx, r10
    rdx = t34;

    // 0x1420f3cfe: or r8, rcx
    r8 = t35;

    // 0x1420f3d01: sete dil
    rdi = t36;

    // 0x1420f3d0f: mov r9, rax
    r9 = v4583;

    // 0x1420f3d12: xor r9, r8
    r9 = t37;

    // 0x1420f3d15: imul r9, r8
    r9 = t38;

    // 0x1420f3d19: mov rcx, r9
    rcx = v4846;

    // 0x1420f3d1c: shr rcx, 0x3c
    rcx = t39;

    // 0x1420f3d20: mov r10, r9
    r10 = v4846;

    // 0x1420f3d23: shr r10, 0x20
    r10 = t40;

    // 0x1420f3d27: shr r10, cl
    r10 = t41;

    // 0x1420f3d2a: xor r10, r9
    r10 = t42;

    // 0x1420f3d2d: imul r10, r8
    r10 = t43;

    // 0x1420f3d31: xor r10, rsi
    r10 = t44;

    // 0x1420f3d46: sete cl
    rcx = t45;

    // 0x1420f3d49: and ecx, edi
    rcx = t46;

    // 0x1420f3d4b: mov rax, rcx
    rax = v4908;

    // 0x1420f3d5c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3020;

    // 0x1420f3d60: mov rsi, r11
    rsi = v4930;

    // 0x1420f3d63: xor rsi, r8
    rsi = v4928;

    // 0x1420f3d6a: mov rcx, rsi
    rcx = v4941;

    // 0x1420f3d71: mov rdi, rsi
    rdi = v4941;

    // 0x1420f3d88: mov r10, r11
    r10 = v4930;

    // 0x1420f3d8b: xor r10, r9
    r10 = v4977;

    // 0x1420f3d92: mov rcx, r10
    rcx = v4988;

    // 0x1420f3d99: mov rsi, r10
    rsi = v4988;

    // 0x1420f3dbb: mov r9, r11
    r9 = v4930;

    // 0x1420f3dbe: xor r9, r8
    r9 = v5039;

    // 0x1420f3dc5: mov rcx, r9
    rcx = v5050;

    // 0x1420f3dcc: mov r10, r9
    r10 = v5050;

    // 0x1420f3dfa: imul rdx, rax
    rdx = t47;

    // 0x1420f3e01: mov r15, qword ptr [rbp - 0x20]
    r15 = v3774;

    // 0x1420f3e16: sub r8, rdx
    r8 = t48;

    // 0x1420f3e19: imul r8, rax
    r8 = v5143;

    // 0x1420f3e2d: mov r9, r11
    r9 = v4930;

    // 0x1420f3e30: xor r9, rdi
    r9 = v5164;

    // 0x1420f3e37: mov rcx, r9
    rcx = v5175;

    // 0x1420f3e3e: mov r10, r9
    r10 = v5175;

    // 0x1420f3e4f: mov rdi, r15
    rdi = v5121;

    // 0x1420f3e6a: mov rbx, rax
    rbx = v5248;

    // 0x1420f3e7b: mov r9, r11
    r9 = v4930;

    // 0x1420f3e7e: xor r9, rdi
    r9 = v5254;

    // 0x1420f3e85: mov rcx, r9
    rcx = v5265;

    // 0x1420f3e8c: mov r10, r9
    r10 = v5265;

    // 0x1420f3ea6: add r8, rdx
    r8 = t49;

    // 0x1420f3ea9: sub r10, r8
    r10 = t50;

    // 0x1420f3eb6: add rdi, r10
    rdi = t51;

    // 0x1420f3ec3: mov r9, qword ptr [rbp - 0x40]
    r9 = v2966;

    // 0x1420f3ec7: mov rsi, r9
    rsi = v5358;

    // 0x1420f3eca: xor rsi, rax
    rsi = t52;

    // 0x1420f3ecd: imul rsi, rax
    rsi = t53;

    // 0x1420f3ed1: mov rcx, rsi
    rcx = v5369;

    // 0x1420f3ed4: shr rcx, 0x3c
    rcx = t54;

    // 0x1420f3ed8: mov rdx, rsi
    rdx = v5369;

    // 0x1420f3edb: shr rdx, 0x20
    rdx = t55;

    // 0x1420f3edf: shr rdx, cl
    rdx = t56;

    // 0x1420f3ee6: add rdi, r8
    rdi = v5330;

    // 0x1420f3ee9: xor rdx, rsi
    rdx = t57;

    // 0x1420f3eec: imul rdx, rax
    rdx = t58;

    // 0x1420f3efa: mov r8, r9
    r8 = v5358;

    // 0x1420f3efd: xor r8, rsi
    r8 = t59;

    // 0x1420f3f00: imul r8, rsi
    r8 = t60;

    // 0x1420f3f04: mov rcx, r8
    rcx = v5432;

    // 0x1420f3f07: shr rcx, 0x3c
    rcx = t61;

    // 0x1420f3f0b: mov rax, r8
    rax = v5432;

    // 0x1420f3f0e: shr rax, 0x20
    rax = t62;

    // 0x1420f3f12: shr rax, cl
    rax = t63;

    // 0x1420f3f15: xor rax, r8
    rax = t64;

    // 0x1420f3f18: imul rax, rsi
    rax = t65;

    // 0x1420f3f1c: xor rdx, rax
    rdx = t66;

    // 0x1420f3f29: mov r11, r9
    r11 = v5358;

    // 0x1420f3f2c: xor r9, r8
    r9 = t67;

    // 0x1420f3f2f: imul r9, r8
    r9 = t68;

    // 0x1420f3f33: mov rcx, r9
    rcx = v5490;

    // 0x1420f3f36: shr rcx, 0x3c
    rcx = t69;

    // 0x1420f3f3a: mov rsi, r9
    rsi = v5490;

    // 0x1420f3f3d: shr rsi, 0x20
    rsi = t70;

    // 0x1420f3f41: shr rsi, cl
    rsi = t71;

    // 0x1420f3f4e: xor rcx, rdx
    rcx = t72;

    // 0x1420f3f51: mov r10, rcx
    r10 = v5521;

    // 0x1420f3f5b: xor rsi, r9
    rsi = t73;

    // 0x1420f3f5e: imul rsi, r8
    rsi = t74;

    // 0x1420f3f62: xor rsi, rax
    rsi = t75;

    // 0x1420f3f6f: mov r8, r11
    r8 = v5481;

    // 0x1420f3f72: mov r15, r11
    r15 = v5481;

    // 0x1420f3f75: xor r8, rdx
    r8 = t76;

    // 0x1420f3f78: imul r8, rdx
    r8 = t77;

    // 0x1420f3f7c: mov rcx, r8
    rcx = v5572;

    // 0x1420f3f7f: shr rcx, 0x3c
    rcx = t78;

    // 0x1420f3f83: mov r9, r8
    r9 = v5572;

    // 0x1420f3f86: shr r9, 0x20
    r9 = t79;

    // 0x1420f3f8a: shr r9, cl
    r9 = t80;

    // 0x1420f3f97: xor rcx, rsi
    rcx = t81;

    // 0x1420f3f9a: mov r11, rcx
    r11 = v5603;

    // 0x1420f3fa4: xor r9, r8
    r9 = t82;

    // 0x1420f3fa7: imul r9, rdx
    r9 = t83;

    // 0x1420f3fab: xor r9, rax
    r9 = t84;

    // 0x1420f3fb8: xor rcx, r9
    rcx = t85;

    // 0x1420f3fbb: mov rdx, rcx
    rdx = v5643;

    // 0x1420f3fc5: mov r8, r12
    r8 = v4766;

    // 0x1420f3fd8: sub rsi, rdi
    rsi = t86;

    // 0x1420f3fe6: mov rcx, r11
    rcx = v5610;

    // 0x1420f3fe9: or rcx, r10
    rcx = t87;

    // 0x1420f3fec: or rcx, rdx
    rcx = t88;

    // 0x1420f3ff4: sete cl
    rcx = t89;

    // 0x1420f3ffa: mov rbx, rcx
    rbx = v5721;

    // 0x1420f400b: mov r8, r15
    r8 = v5563;

    // 0x1420f400e: xor r8, rdx
    r8 = t90;

    // 0x1420f4011: imul r8, rdx
    r8 = t91;

    // 0x1420f4015: mov rcx, r8
    rcx = v5752;

    // 0x1420f4018: shr rcx, 0x3c
    rcx = t92;

    // 0x1420f401c: mov r9, r8
    r9 = v5752;

    // 0x1420f401f: shr r9, 0x20
    r9 = t93;

    // 0x1420f4023: shr r9, cl
    r9 = t94;

    // 0x1420f4026: xor r9, r8
    r9 = t95;

    // 0x1420f4029: imul r9, rdx
    r9 = t96;

    // 0x1420f402d: xor r9, rax
    r9 = t97;

    // 0x1420f4037: mov rax, r9
    rax = v5792;

    // 0x1420f403a: sub rax, rdi
    rax = t98;

    // 0x1420f403d: sub rax, rsi
    rax = v5812;

    // 0x1420f404a: add rdx, rax
    rdx = t99;

    // 0x1420f4057: mov r12, qword ptr [rbp - 0x38]
    r12 = v2979;

    // 0x1420f405b: mov r9, r12
    r9 = v5840;

    // 0x1420f4065: mov rcx, r9
    rcx = v5851;

    // 0x1420f406c: mov rax, r9
    rax = v5851;

    // 0x1420f4083: mov r11, r12
    r11 = v5840;

    // 0x1420f408d: mov rcx, r11
    rcx = v5898;

    // 0x1420f4094: mov r9, r11
    r9 = v5898;

    // 0x1420f40b6: mov r10, r12
    r10 = v5840;

    // 0x1420f40c0: mov rcx, r10
    rcx = v5960;

    // 0x1420f40c7: mov r11, r10
    r11 = v5960;

    // 0x1420f4102: mov r10, r12
    r10 = v5840;

    // 0x1420f410c: mov rcx, r10
    rcx = v6043;

    // 0x1420f4113: mov r11, r10
    r11 = v6043;

    // 0x1420f411a: shr r11, cl
    r11 = v6058;

    // 0x1420f4144: mov r10, qword ptr [rbp - 0x10]
    r10 = v2848;

    // 0x1420f414f: add rbx, rdi
    rbx = v5402;

    // 0x1420f415c: sub r15, rbx
    r15 = t100;

    // 0x1420f415f: add r15, 0x81ffd
    r15 = t101;

    // 0x1420f417c: mov r11, r9
    r11 = v6186;

    // 0x1420f4189: mov r9, r12
    r9 = v5840;

    // 0x1420f4193: mov rcx, r9
    rcx = v6201;

    // 0x1420f419a: mov r12, r9
    r12 = v6201;

    // 0x1420f41a4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4285;

    // 0x1420f41a8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4312;

    // 0x1420f41af: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4772;

    // 0x1420f41cb: mov rax, r12
    rax = v6276;

    // 0x1420f41ce: sub rax, rdi
    rax = t102;

    // 0x1420f41d1: sub rax, rsi
    rax = v6285;

    // 0x1420f41d4: sub rax, rdx
    rax = v6293;

    // 0x1420f41d7: sub rax, r15
    rax = v6301;

    // 0x1420f41e4: add rcx, rax
    rcx = t103;

    // 0x1420f41e7: add rbx, qword ptr [rbp - 0xa0]
    rbx = t104;

    // 0x1420f41ee: add rbx, r15
    rbx = v6327;

    // 0x1420f41fb: add rax, rbx
    rax = t105;

    // 0x1420f4202: add rax, rcx
    rax = v6345;

    // 0x1420f4217: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x1420f421e: imul rcx, r8
    rcx = t106;

    // 0x1420f4222: mov r11, qword ptr [rbp - 0x48]
    r11 = v4908;

    // 0x1420f4226: imul r11, r8
    r11 = t107;

    // 0x1420f4234: mov r10, r11
    r10 = v6388;

    // 0x1420f4237: imul r10, rdx
    r10 = t108;

    // 0x1420f423b: add r10, rcx
    r10 = t109;

    // 0x1420f423e: imul r11, rax
    r11 = t110;

    // 0x1420f4246: imul r14, r8
    r14 = t111;

    // 0x1420f424a: add r14, r11
    r14 = t112;

    // 0x1420f424d: mov rax, qword ptr [rbp - 0x58]
    rax = v3063;

    // 0x1420f4251: add rax, r14
    rax = t113;

    // 0x1420f4254: imul rax, qword ptr [rbp - 0x28]
    rax = v6428;

    // 0x1420f425d: imul rdx, r8
    rdx = t114;

    // 0x1420f4261: sub r11, rax
    r11 = t115;

    // 0x1420f4264: add r11, rdx
    r11 = t116;

    // 0x1420f4267: add r10, rax
    r10 = t117;

    // 0x1420f426a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5294;

    // 0x1420f4272: add r10, r15
    r10 = v6471;

    // 0x1420f4275: mov rax, qword ptr [rbp - 0x78]
    rax = v5721;

    // 0x1420f4279: or rax, qword ptr [rbp - 0x80]
    rax = v5684;

    // 0x1420f4286: mov esi, r8d
    rsi = t118;

    // 0x1420f4289: and esi, ebx
    rsi = t119;

    // 0x1420f428b: mov eax, r8d
    rax = t120;

    // 0x1420f428e: and eax, 0x2e88ce7
    rax = t121;

    // 0x1420f4293: add eax, eax
    rax = t122;

    // 0x1420f4295: lea ecx, [r8 + 0x6e88ce7]
    rcx = t123;

    // 0x1420f429c: and ecx, ebx
    rcx = t124;

    // 0x1420f429e: neg eax
    rax = t125;

    // 0x1420f42a0: lea edi, [r8 + rax]
    rdi = t126;

    // 0x1420f42a4: add edi, 0x6e88ce7
    rdi = t127;

    // 0x1420f42aa: and edi, ebx
    rdi = t128;

    // 0x1420f42ac: mov r13, r8
    r13 = v6380;

    // 0x1420f42af: shr r13, 0x1b
    r13 = t129;

    // 0x1420f42b3: mov r9d, r13d
    r9 = t130;

    // 0x1420f42b6: and r9d, ebx
    r9 = t131;

    // 0x1420f42b9: mov rax, r8
    rax = v6380;

    // 0x1420f42bc: shr rax, 0x1a
    rax = t132;

    // 0x1420f42c0: and eax, 0x9e532f
    rax = t133;

    // 0x1420f42c9: seta dl
    rdx = t134;

    // 0x1420f42ce: adc r13d, 0x44f2997
    r13 = t135;

    // 0x1420f42d5: mov ecx, r13d
    rcx = t135;

    // 0x1420f42d8: sub ecx, eax
    rcx = t136;

    // 0x1420f42da: sub ecx, edx
    rcx = t137;

    // 0x1420f42dc: mov esi, ecx
    rsi = t137;

    // 0x1420f42de: shl rcx, 0x1b
    rcx = t138;

    // 0x1420f42e2: or rdi, rcx
    rdi = t139;

    // 0x1420f42e5: and esi, ebx
    rsi = t140;

    // 0x1420f42e7: and r13d, ebx
    r13 = t141;

    // 0x1420f42ea: mov rbx, r8
    rbx = v6380;

    // 0x1420f42ed: shr rbx, 0x36
    rbx = t142;

    // 0x1420f42f1: shr r8, 0x35
    r8 = t143;

    // 0x1420f42f5: and r8d, 0x1af
    r8 = t144;

    // 0x1420f4301: seta cl
    rcx = t145;

    // 0x1420f4306: add eax, edx
    rax = t146;

    // 0x1420f4308: sete sil
    rsi = t147;

    // 0x1420f430c: and esi, edx
    rsi = t148;

    // 0x1420f430e: or esi, ecx
    rsi = t149;

    // 0x1420f4310: add esi, r8d
    rsi = t150;

    // 0x1420f4316: adc bx, 0
    rbx = t151;

    // 0x1420f431a: sub ebx, esi
    rbx = t152;

    // 0x1420f4326: and rax, rdi
    rax = t153;

    // 0x1420f4329: add ebx, 0xd7
    rbx = t154;

    // 0x1420f432f: shl rbx, 0x36
    rbx = t155;

    // 0x1420f4333: add rax, rbx
    rax = t156;

    // 0x1420f4336: add rax, r14
    rax = t157;

    // 0x1420f4339: sub rax, qword ptr [rbp - 0x58]
    rax = t158;

    // 0x1420f433d: sub rax, r15
    rax = v6859;

    // 0x1420f4340: sub r11, r15
    r11 = v6463;

    // 0x1420f4343: mov r9, qword ptr [rbp - 0x30]
    r9 = v6495;

    // 0x1420f434b: add r10, rax
    r10 = v6485;

    // 0x1420f434e: sub r11, rax
    r11 = v6875;

    // 0x1420f4351: mov r13, qword ptr [rbp - 0x10]
    r13 = v6247;

    // 0x1420f4355: or r13, qword ptr [rbp - 0x18]
    r13 = v6155;

    // 0x1420f435d: add r11, r10
    r11 = v6889;

    // 0x1420f436a: mov r8, qword ptr [rbp - 0x40]
    r8 = v2966;

    // 0x1420f436e: imul rdx, r8
    rdx = t159;

    // 0x1420f4372: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4908;

    // 0x1420f4376: mov rax, rbx
    rax = v6934;

    // 0x1420f4379: imul rax, r8
    rax = t160;

    // 0x1420f4387: imul rcx, rax
    rcx = t161;

    // 0x1420f4395: imul rax, rsi
    rax = t162;

    // 0x1420f4399: add rax, rdx
    rax = t163;

    // 0x1420f43a6: mov rdi, r8
    rdi = v6928;

    // 0x1420f43a9: imul rdi, rdx
    rdi = t164;

    // 0x1420f43ad: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3914;

    // 0x1420f43b4: add rdi, r10
    rdi = v6966;

    // 0x1420f43b7: add rdi, rcx
    rdi = t165;

    // 0x1420f43ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v5123;

    // 0x1420f43be: imul rdi, r14
    rdi = v6980;

    // 0x1420f43c2: add rax, rdi
    rax = t166;

    // 0x1420f43c5: sub rcx, rdi
    rcx = t167;

    // 0x1420f43cb: mov rdi, r8
    rdi = v6928;

    // 0x1420f43ce: imul rdx, r8
    rdx = t168;

    // 0x1420f43d2: imul rdi, rsi
    rdi = t169;

    // 0x1420f43d6: add rdx, rcx
    rdx = t170;

    // 0x1420f43d9: add rdi, rcx
    rdi = t171;

    // 0x1420f43dc: mov rsi, r9
    rsi = v6883;

    // 0x1420f43df: mov r8, r9
    r8 = v6883;

    // 0x1420f43e2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5294;

    // 0x1420f43e6: or rsi, r15
    rsi = v7047;

    // 0x1420f43ed: add rax, rdx
    rax = v6994;

    // 0x1420f43f0: sub rdi, rdx
    rdi = v7035;

    // 0x1420f43f7: add rdi, rax
    rdi = v7060;

    // 0x1420f4408: mov r9, qword ptr [rbp - 0x88]
    r9 = v2994;

    // 0x1420f440f: imul rax, r9
    rax = t172;

    // 0x1420f4413: mov rdx, rbx
    rdx = v6934;

    // 0x1420f4416: imul rdx, r9
    rdx = t173;

    // 0x1420f4424: imul rcx, rdx
    rcx = t174;

    // 0x1420f4428: add rcx, rax
    rcx = t175;

    // 0x1420f4435: imul rax, rdx
    rax = t176;

    // 0x1420f4439: or rsi, r14
    rsi = v6988;

    // 0x1420f444a: imul rdi, r9
    rdi = t177;

    // 0x1420f444e: add rdi, rax
    rdi = t178;

    // 0x1420f4451: imul rdi, rsi
    rdi = v7148;

    // 0x1420f4455: imul r9, rdx
    r9 = t179;

    // 0x1420f4463: mov r14, qword ptr [rbp - 0x70]
    r14 = v3751;

    // 0x1420f446a: add rdx, r9
    rdx = t180;

    // 0x1420f446d: add rdx, rax
    rdx = t181;

    // 0x1420f4470: add rcx, rdi
    rcx = t182;

    // 0x1420f4473: sub rdx, rdi
    rdx = t183;

    // 0x1420f4480: add rax, rdx
    rax = t184;

    // 0x1420f4487: add rax, rcx
    rax = v7191;

    // 0x1420f448a: mov cl, byte ptr [rbp - 2]
    rcx = t185;

    // 0x1420f448d: mov bl, byte ptr [rbp - 1]
    rbx = t186;

    // 0x1420f4490: or cl, bl
    rcx = t187;

    // 0x1420f4498: mov rcx, r15
    rcx = v7047;

    // 0x1420f449b: or rcx, rsi
    rcx = v7242;

    // 0x1420f449e: or rsi, qword ptr [rbp - 0x18]
    rsi = v6155;

    // 0x1420f44a2: or rsi, qword ptr [rbp - 0x10]
    rsi = v6247;

    // 0x1420f44a6: or rsi, r8
    rsi = v7045;

    // 0x1420f44a9: or rsi, r15
    rsi = v7047;

    // 0x1420f44b4: add rsi, r10
    rsi = v6970;

    // 0x1420f44b7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3020;

    // 0x1420f44bb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4469;

    // 0x1420f44c9: mov r9, qword ptr [rbp - 0x100]
    r9 = v3599;

    // 0x1420f44d3: add rdx, rcx
    rdx = v7300;

    // 0x1420f44d6: sub r9, rcx
    r9 = v7316;

    // 0x1420f44d9: sub rdi, rcx
    rdi = v7302;

    // 0x1420f44e0: add rdx, r9
    rdx = v7324;

    // 0x1420f44e3: sub rdi, r9
    rdi = v7340;

    // 0x1420f44ea: add rdi, rdx
    rdi = v7352;

    // 0x1420f44ed: mov r8, rdi
    r8 = v7372;

    // 0x1420f44f0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3037;

    // 0x1420f44f7: mov r10, qword ptr [rbp - 0x108]
    r10 = v2818;

    // 0x1420f44fe: sub rcx, r10
    rcx = t188;

    // 0x1420f4501: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t189;

    // 0x1420f4508: mov rdx, rcx
    rdx = v7394;

    // 0x1420f4515: add rcx, rdx
    rcx = t190;

    // 0x1420f4518: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5643;

    // 0x1420f451f: or r9, qword ptr [rbp - 0xc0]
    r9 = t191;

    // 0x1420f4526: mov dl, byte ptr [rbp - 3]
    rdx = t192;

    // 0x1420f4529: or bl, dl
    rbx = t193;

    // 0x1420f452b: mov edi, ebx
    rdi = t194;

    // 0x1420f452d: or r9, qword ptr [rbp - 0xc8]
    r9 = t195;

    // 0x1420f4534: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x1420f453b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6357;

    // 0x1420f4546: mov r11, qword ptr [rbp - 0x40]
    r11 = v7080;

    // 0x1420f4563: setne al
    rax = t196;

    // 0x1420f4566: or al, dl
    rax = t197;

    // 0x1420f4568: and al, dil
    rax = t198;

    // 0x1420f456b: movzx eax, al
    rax = t199;

    // 0x1420f456e: or rax, r13
    rax = v7532;

    // 0x1420f4571: imul rax, rcx
    rax = t200;

    // 0x1420f4575: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3863;

    // 0x1420f457f: add rcx, rax
    rcx = t201;

    // 0x1420f4593: mov r10, qword ptr [rbp - 0x120]
    r10 = v3076;

    // 0x1420f459a: imul rdx, r10
    rdx = t202;

    // 0x1420f459e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4908;

    // 0x1420f45a2: mov rax, rbx
    rax = v7582;

    // 0x1420f45a5: imul rax, r10
    rax = t203;

    // 0x1420f45b3: imul rcx, rax
    rcx = t204;

    // 0x1420f45c1: imul rax, rsi
    rax = t205;

    // 0x1420f45c5: add rax, rdx
    rax = t206;

    // 0x1420f45d2: mov rdi, r10
    rdi = v7576;

    // 0x1420f45d5: imul rdi, rdx
    rdi = t207;

    // 0x1420f45e3: mov rsi, r14
    rsi = v7166;

    // 0x1420f45e9: add r8, rdi
    r8 = t208;

    // 0x1420f45f6: add r9, r8
    r9 = t209;

    // 0x1420f45f9: add r9, rcx
    r9 = t210;

    // 0x1420f45fc: mov r14, qword ptr [rbp - 0x28]
    r14 = v5123;

    // 0x1420f4600: imul r9, r14
    r9 = v7647;

    // 0x1420f4604: add rax, r9
    rax = t211;

    // 0x1420f4607: sub rcx, r9
    rcx = t212;

    // 0x1420f4617: add r8, rdi
    r8 = t213;

    // 0x1420f461d: imul rdx, r10
    rdx = t214;

    // 0x1420f4621: add rdx, rcx
    rdx = t215;

    // 0x1420f4624: mov r11, qword ptr [rbp - 0x20]
    r11 = v5294;

    // 0x1420f462c: add r8, rcx
    r8 = t216;

    // 0x1420f462f: sub r8, rdx
    r8 = v7719;

    // 0x1420f463c: add rdi, r8
    rdi = t217;

    // 0x1420f4644: mov r8, r10
    r8 = v7576;

    // 0x1420f4651: imul r8, rsi
    r8 = t218;

    // 0x1420f4655: add r8, rcx
    r8 = t219;

    // 0x1420f4658: add rax, rdx
    rax = v7661;

    // 0x1420f465b: sub r8, rdx
    r8 = v7757;

    // 0x1420f465e: add rax, rdi
    rax = v7765;

    // 0x1420f4661: sub r8, rdi
    r8 = v7773;

    // 0x1420f4668: add r8, rax
    r8 = v7781;

    // 0x1420f467c: add rax, qword ptr [rbp - 0xe8]
    rax = t220;

    // 0x1420f4683: imul rax, rbx
    rax = t221;

    // 0x1420f4687: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5792;

    // 0x1420f468e: sub rdx, rax
    rdx = t222;

    // 0x1420f469b: add rcx, rdx
    rcx = t223;

    // 0x1420f469e: mov r9, qword ptr [rbp - 0x78]
    r9 = v5721;

    // 0x1420f46a6: add rcx, rax
    rcx = v7830;

    // 0x1420f46b3: sub rax, rcx
    rax = t224;

    // 0x1420f46bb: sub r12, rcx
    r12 = t225;

    // 0x1420f46be: sub r12, rax
    r12 = v7882;

    // 0x1420f46cb: add rdx, r12
    rdx = t226;

    // 0x1420f46d3: add rcx, qword ptr [rbp - 0xa0]
    rcx = t227;

    // 0x1420f46da: add rcx, rax
    rcx = v7912;

    // 0x1420f46e7: add rax, rcx
    rax = t228;

    // 0x1420f46ea: add rax, rdx
    rax = v7930;

    // 0x1420f46f4: mov rax, rbx
    rax = v7582;

    // 0x1420f4701: imul rbx, rcx
    rbx = t229;

    // 0x1420f470f: add rcx, rbx
    rcx = t230;

    // 0x1420f4712: imul rcx, r14
    rcx = v7967;

    // 0x1420f4716: sub rbx, rcx
    rbx = t231;

    // 0x1420f4723: add rdx, rbx
    rdx = t232;

    // 0x1420f472a: sub rbx, rdx
    rbx = v7979;

    // 0x1420f4737: add rsi, rbx
    rsi = t233;

    // 0x1420f4749: imul rax, rdi
    rax = t234;

    // 0x1420f474d: sub rbx, rsi
    rbx = v8001;

    // 0x1420f4754: sub rbx, r9
    rbx = v8029;

    // 0x1420f4757: add rbx, rdi
    rbx = t235;

    // 0x1420f475e: add rax, qword ptr [rbp - 0x60]
    rax = t236;

    // 0x1420f4762: add rax, rcx
    rax = t237;

    // 0x1420f4765: add rax, rdx
    rax = v8069;

    // 0x1420f4768: add rax, rsi
    rax = v8077;

    // 0x1420f476b: add rax, r9
    rax = v8085;

    // 0x1420f476e: add rax, rbx
    rax = v8093;

    // 0x1420f477b: add rcx, rax
    rcx = t238;

    // 0x1420f477e: add rcx, qword ptr [rbp - 0x38]
    rcx = t239;

    // 0x1420f4782: mov r12, r15
    r12 = v7442;

    // 0x1420f478c: pop rbp
    rbp = v2057;

    // 0x140441662: mov rsp, r12
    rsp = v8127;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6918;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7468;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7221;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7290;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7380;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7555;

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
    rdx = v7801;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140441672: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1403cbf80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14205ca58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14205ca69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420f360e: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420f361d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x70;
    *(uint8_t*)0x7fff001fed96 = 0xf3;
    *(uint8_t*)0x7fff001fed95 = 0x2d;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0x9b;
    *(uint8_t*)0x7fff001fed91 = 0xf4;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1420f3629: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t324;
    *(uint8_t*)0x7fff001feda6 = t325;
    *(uint8_t*)0x7fff001feda5 = t326;
    *(uint8_t*)0x7fff001feda4 = t327;
    *(uint8_t*)0x7fff001feda3 = t328;
    *(uint8_t*)0x7fff001feda2 = t329;
    *(uint8_t*)0x7fff001feda1 = t330;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1420f3659: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9da54104ed4ca698;

    // 0x1420f365f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x1420f366f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf94fe632d7554d6c;

    // 0x1420f3676: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x1420f3684: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf94fe632d7554d6b;

    // 0x1420f368a: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1420f36bb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t331;
    *(uint8_t*)0x7fff001fedf6 = t332;
    *(uint8_t*)0x7fff001fedf5 = t333;
    *(uint8_t*)0x7fff001fedf4 = t334;
    *(uint8_t*)0x7fff001fedf3 = t335;
    *(uint8_t*)0x7fff001fedf2 = t336;
    *(uint8_t*)0x7fff001fedf1 = t337;
    *(uint64_t*)0x7fff001fedf0 = v2966;

    // 0x1420f36c4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2979;

    // 0x1420f36d5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t338;
    *(uint8_t*)0x7fff001fedae = t339;
    *(uint8_t*)0x7fff001fedad = t340;
    *(uint8_t*)0x7fff001fedac = t341;
    *(uint8_t*)0x7fff001fedab = t342;
    *(uint8_t*)0x7fff001fedaa = t343;
    *(uint8_t*)0x7fff001feda9 = t344;
    *(uint64_t*)0x7fff001feda8 = v2994;

    // 0x1420f36e4: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x1420f36f0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3020;

    // 0x1420f370c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v3037;

    // 0x1420f371b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t352;
    *(uint8_t*)0x7fff001fee0e = t353;
    *(uint8_t*)0x7fff001fee0d = t354;
    *(uint8_t*)0x7fff001fee0c = t355;
    *(uint8_t*)0x7fff001fee0b = t356;
    *(uint8_t*)0x7fff001fee0a = t357;
    *(uint8_t*)0x7fff001fee09 = t358;
    *(uint64_t*)0x7fff001fee08 = v3050;

    // 0x1420f3727: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v3063;

    // 0x1420f3733: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t366;
    *(uint8_t*)0x7fff001fed16 = t367;
    *(uint8_t*)0x7fff001fed15 = t368;
    *(uint8_t*)0x7fff001fed14 = t369;
    *(uint8_t*)0x7fff001fed13 = t370;
    *(uint8_t*)0x7fff001fed12 = t371;
    *(uint8_t*)0x7fff001fed11 = t372;
    *(uint64_t*)0x7fff001fed10 = v3076;

    // 0x1420f3742: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v3089;

    // 0x1420f3753: mov qword ptr [r11 + r8], rbx
    *(uint8_t*)0x7fff001fedcf = t345;
    *(uint8_t*)0x7fff001fedce = t346;
    *(uint8_t*)0x7fff001fedcd = t347;
    *(uint8_t*)0x7fff001fedcc = t348;
    *(uint8_t*)0x7fff001fedcb = t349;
    *(uint8_t*)0x7fff001fedca = t350;
    *(uint8_t*)0x7fff001fedc9 = t351;
    *(uint64_t*)0x7fff001fedc8 = v3037;

    // 0x1420f378b: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x7fff001fedcf = t380;
    *(uint8_t*)0x7fff001fedce = t381;
    *(uint8_t*)0x7fff001fedcd = t382;
    *(uint8_t*)0x7fff001fedcc = t383;
    *(uint8_t*)0x7fff001fedcb = t384;
    *(uint8_t*)0x7fff001fedca = t385;
    *(uint8_t*)0x7fff001fedc9 = t386;
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x1420f37c3: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v2992;

    // 0x1420f37fb: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3033;

    // 0x1420f3833: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fedc8 = v2979;

    // 0x1420f386b: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fedcf = t338;
    *(uint8_t*)0x7fff001fedce = t339;
    *(uint8_t*)0x7fff001fedcd = t340;
    *(uint8_t*)0x7fff001fedcc = t341;
    *(uint8_t*)0x7fff001fedcb = t342;
    *(uint8_t*)0x7fff001fedca = t343;
    *(uint8_t*)0x7fff001fedc9 = t344;
    *(uint64_t*)0x7fff001fedc8 = v2994;

    // 0x1420f38a3: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fedcf = t359;
    *(uint8_t*)0x7fff001fedce = t360;
    *(uint8_t*)0x7fff001fedcd = t361;
    *(uint8_t*)0x7fff001fedcc = t362;
    *(uint8_t*)0x7fff001fedcb = t363;
    *(uint8_t*)0x7fff001fedca = t364;
    *(uint8_t*)0x7fff001fedc9 = t365;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x1420f38df: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v3538;

    // 0x1420f390d: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x1420f3935: mov qword ptr [rdi + r8], rsi
    *(uint64_t*)0x7fff001fedc8 = v3618;

    // 0x1420f393c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x5f;
    *(uint8_t*)0x7fff001fed36 = 0xab;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0xdc;
    *(uint8_t*)0x7fff001fed33 = 0x48;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0x80;
    *(uint64_t*)0x7fff001fed30 = v3599;

    // 0x1420f398c: add qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v3089;

    // 0x1420f399d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1f1ce1b6c2f7829f;

    // 0x1420f39a3: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1420f39b3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1f1ce1b6c2f782a0;

    // 0x1420f39c3: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0xab;
    *(uint8_t*)0x7fff001fedcd = 0x46;
    *(uint8_t*)0x7fff001fedcc = 0xdc;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0x6e;
    *(uint8_t*)0x7fff001fedc9 = 0x80;
    *(uint64_t*)0x7fff001fedc8 = v3641;

    // 0x1420f39ee: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3774;

    // 0x1420f39ff: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x81;
    *(uint8_t*)0x7fff001fed3e = 0x8c;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0xb0;
    *(uint8_t*)0x7fff001fed3b = 0x8;
    *(uint8_t*)0x7fff001fed3a = 0x98;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v3843;

    // 0x1420f3a13: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x60;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0xb7;
    *(uint8_t*)0x7fff001fed24 = 0x20;
    *(uint8_t*)0x7fff001fed23 = 0xc8;
    *(uint8_t*)0x7fff001fed22 = 0x2e;
    *(uint8_t*)0x7fff001fed21 = 0x70;
    *(uint64_t*)0x7fff001fed20 = v3863;

    // 0x1420f3a38: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3914;

    // 0x1420f3a60: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3969;

    // 0x1420f3a6e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x7f;
    *(uint8_t*)0x7fff001fedc6 = 0xd6;
    *(uint8_t*)0x7fff001fedc5 = 0xc4;
    *(uint8_t*)0x7fff001fedc4 = 0x5c;
    *(uint8_t*)0x7fff001fedc3 = 0xb7;
    *(uint8_t*)0x7fff001fedc2 = 0x8c;
    *(uint8_t*)0x7fff001fedc1 = 0x64;
    *(uint64_t*)0x7fff001fedc0 = v3751;

    // 0x1420f3b05: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1420f3b66: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4285;

    // 0x1420f3b71: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4312;

    // 0x1420f3b8e: cmp r9, r10
    *(bytes<0>*)<sym> = v4132;

    // 0x1420f3b94: cmp rdx, r10
    *(bytes<0>*)<sym> = v4163;

    // 0x1420f3bad: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f3bb6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f3be2: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x76;
    *(uint8_t*)0x7fff001fed5d = 0xea;
    *(uint8_t*)0x7fff001fed5c = 0x95;
    *(uint8_t*)0x7fff001fed5b = 0x33;
    *(uint8_t*)0x7fff001fed5a = 0xc5;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v4469;

    // 0x1420f3cde: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xc7;
    *(uint8_t*)0x7fff001fed8e = 0x76;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0x95;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0xc5;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v4772;

    // 0x1420f3ce8: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t408;
    *(uint8_t*)0x7fff001fed4e = t409;
    *(uint8_t*)0x7fff001fed4d = t410;
    *(uint8_t*)0x7fff001fed4c = t411;
    *(uint8_t*)0x7fff001fed4b = t412;
    *(uint8_t*)0x7fff001fed4a = t413;
    *(uint8_t*)0x7fff001fed49 = t414;
    *(uint64_t*)0x7fff001fed48 = v4791;

    // 0x1420f3d3e: cmp r10, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x1420f3d49: and ecx, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1420f3d4e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v4908;

    // 0x1420f3e08: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5123;

    // 0x1420f3e64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf9f67f5326ceb5bb;

    // 0x1420f3e98: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5294;

    // 0x1420f3f54: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t424;
    *(uint8_t*)0x7fff001fed6e = t425;
    *(uint8_t*)0x7fff001fed6d = t426;
    *(uint8_t*)0x7fff001fed6c = t427;
    *(uint8_t*)0x7fff001fed6b = t428;
    *(uint8_t*)0x7fff001fed6a = t429;
    *(uint8_t*)0x7fff001fed69 = t430;
    *(uint64_t*)0x7fff001fed68 = v5521;

    // 0x1420f3f9d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v5603;

    // 0x1420f3fbe: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t438;
    *(uint8_t*)0x7fff001fed7e = t439;
    *(uint8_t*)0x7fff001fed7d = t440;
    *(uint8_t*)0x7fff001fed7c = t441;
    *(uint8_t*)0x7fff001fed7b = t442;
    *(uint8_t*)0x7fff001fed7a = t443;
    *(uint8_t*)0x7fff001fed79 = t444;
    *(uint64_t*)0x7fff001fed78 = v5643;

    // 0x1420f3fde: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5684;

    // 0x1420f3ffd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5721;

    // 0x1420f4030: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t445;
    *(uint8_t*)0x7fff001fed66 = t446;
    *(uint8_t*)0x7fff001fed65 = t447;
    *(uint8_t*)0x7fff001fed64 = t448;
    *(uint8_t*)0x7fff001fed63 = t449;
    *(uint8_t*)0x7fff001fed62 = t450;
    *(uint8_t*)0x7fff001fed61 = t451;
    *(uint64_t*)0x7fff001fed60 = v5792;

    // 0x1420f413e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x8c;

    // 0x1420f416a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6155;

    // 0x1420f41b6: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v6234;

    // 0x1420f41bd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6247;

    // 0x1420f4205: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t452;
    *(uint8_t*)0x7fff001fedfe = t453;
    *(uint8_t*)0x7fff001fedfd = t454;
    *(uint8_t*)0x7fff001fedfc = t455;
    *(uint8_t*)0x7fff001fedfb = t456;
    *(uint8_t*)0x7fff001fedfa = t457;
    *(uint8_t*)0x7fff001fedf9 = t458;
    *(uint64_t*)0x7fff001fedf8 = v6357;

    // 0x1420f4259: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t459;
    *(uint8_t*)0x7fff001fedde = t460;
    *(uint8_t*)0x7fff001feddd = t461;
    *(uint8_t*)0x7fff001feddc = t462;
    *(uint8_t*)0x7fff001feddb = t463;
    *(uint8_t*)0x7fff001fedda = t464;
    *(uint8_t*)0x7fff001fedd9 = t465;
    *(uint64_t*)0x7fff001fedd8 = v6436;

    // 0x1420f427d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6495;

    // 0x1420f4286: mov esi, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1420f4289: and esi, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1420f428b: mov eax, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1420f428e: and eax, 0x2e88ce7
    *(bytes<0>*)<sym> = t468;

    // 0x1420f4293: add eax, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1420f4295: lea ecx, [r8 + 0x6e88ce7]
    *(bytes<0>*)<sym> = t470;

    // 0x1420f429c: and ecx, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1420f429e: neg eax
    *(bytes<0>*)<sym> = t472;

    // 0x1420f42a0: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t473;

    // 0x1420f42a4: add edi, 0x6e88ce7
    *(bytes<0>*)<sym> = t474;

    // 0x1420f42aa: and edi, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1420f42b3: mov r9d, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x1420f42b6: and r9d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1420f42c0: and eax, 0x9e532f
    *(bytes<0>*)<sym> = t478;

    // 0x1420f42c7: cmp edi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1420f42cc: cmp ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1420f42ce: adc r13d, 0x44f2997
    *(bytes<0>*)<sym> = t481;

    // 0x1420f42d8: sub ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1420f42da: sub ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1420f42e5: and esi, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x1420f42e7: and r13d, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x1420f42f5: and r8d, 0x1af
    *(bytes<0>*)<sym> = t486;

    // 0x1420f42fe: cmp esi, r13d
    *(bytes<0>*)<sym> = t487;

    // 0x1420f4306: add eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1420f430c: and esi, edx
    *(bytes<0>*)<sym> = t489;

    // 0x1420f430e: or esi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1420f4310: add esi, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1420f4313: cmp r13d, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x1420f431a: sub ebx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1420f4329: add ebx, 0xd7
    *(bytes<0>*)<sym> = t494;

    // 0x1420f43fa: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t495;
    *(uint8_t*)0x7fff001fedf6 = t496;
    *(uint8_t*)0x7fff001fedf5 = t497;
    *(uint8_t*)0x7fff001fedf4 = t498;
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint64_t*)0x7fff001fedf0 = v7080;

    // 0x1420f452b: mov edi, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1420f453f: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v7444;

    // 0x1420f4542: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v6918;

    // 0x1420f454a: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v7468;

    // 0x1420f454e: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t524;
    *(uint8_t*)0x7fff001feece = t525;
    *(uint8_t*)0x7fff001feecd = t526;
    *(uint8_t*)0x7fff001feecc = t527;
    *(uint8_t*)0x7fff001feecb = t528;
    *(uint8_t*)0x7fff001feeca = t529;
    *(uint8_t*)0x7fff001feec9 = t530;
    *(uint64_t*)0x7fff001feec8 = v7221;

    // 0x1420f4555: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7290;

    // 0x1420f455c: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xc7;
    *(uint8_t*)0x7fff001fef36 = 0x76;
    *(uint8_t*)0x7fff001fef35 = 0xea;
    *(uint8_t*)0x7fff001fef34 = 0x95;
    *(uint8_t*)0x7fff001fef33 = 0x33;
    *(uint8_t*)0x7fff001fef32 = 0xc5;
    *(uint8_t*)0x7fff001fef31 = 0xc3;
    *(uint64_t*)0x7fff001fef30 = v7380;

    // 0x1420f456b: movzx eax, al
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1420f4582: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t533;
    *(uint8_t*)0x7fff001fef66 = t534;
    *(uint8_t*)0x7fff001fef65 = t535;
    *(uint8_t*)0x7fff001fef64 = t536;
    *(uint8_t*)0x7fff001fef63 = t537;
    *(uint8_t*)0x7fff001fef62 = t538;
    *(uint8_t*)0x7fff001fef61 = t539;
    *(uint64_t*)0x7fff001fef60 = v7555;

    // 0x1420f466b: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
    *(uint64_t*)0x7fff001fefb0 = v7801;

    // 0x1420f46ed: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint64_t*)0x7fff001fefd8 = v7938;

    // 0x140441665: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x14044166a;

    // 0x140441672: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x140441676;

    // 0xc776ea9533c5d9e3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = 0x25;
```
