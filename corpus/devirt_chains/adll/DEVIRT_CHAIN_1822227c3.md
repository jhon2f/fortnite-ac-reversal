# Devirtualized pseudocode — chain adll_1822227c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822227c3` |
| seed | `0x4171c7d347e503a9` |
| insns_emulated | `1091` |
| expected_insns | `1000` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 1359 |
| stmts after lifting | 2318 |
| constant-only writes before fold | 1207 |
| constant-only writes after fold  | 1207 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x97fae695b3b2ed5f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3468 - v3470)
    t3 = (v4044 - v4046)
    t4 = (v4048 - v4075)
    t5 = (v4090 + v4082)
    t6 = (v4128 - v4102)
    t7 = (v4144 + v4136)
    t8 = (v4092 - v4102)
    t9 = (v4075 + v4046)
   t10 = (v4162 + v4102)
   t11 = (v4154 - v4180)
   t12 = (v4170 + v4180)
   t13 = (v4686 ^ v4682)
   t14 = (v4688 * v4682)
   t15 = (v4699 >> 0x3c)
   t16 = (v4708 >> 0x20)
   t17 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t18 = (v4717 ^ v4695)
   t19 = (v4755 * v4682)
   t20 = (v4768 ^ v4766)
   t21 = (v4770 * v4766)
   t22 = (v4781 >> 0x3c)
   t23 = (v4790 >> 0x20)
   t24 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t25 = (v4799 ^ v4777)
   t26 = (v4806 * v4766)
   t27 = (v4762 ^ v4813)
   t28 = (v4826 ^ v4824)
   t29 = (v4830 * v4824)
   t30 = (v4841 >> 0x3c)
   t31 = (v4850 >> 0x20)
   t32 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t33 = (v4866 ^ v4817)
   t34 = (v4859 ^ v4837)
   t35 = (v4875 * v4824)
   t36 = (v4882 ^ v4813)
   t37 = (v4893 ^ v4886)
   t38 = (v4895 | v4868)
   t39 = concat(extract<63:8>(v4946), ((v4951 == 1) ? 0x1 : 0x0))
   t40 = (v4957 ^ v4955)
   t41 = (v4961 * v4955)
   t42 = (v4972 >> 0x3c)
   t43 = (v4981 >> 0x20)
   t44 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t45 = concat(extract<63:8>(v4946), (((v4951 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = (v4990 ^ v4968)
   t47 = (v5019 * v4955)
   t48 = (v5026 ^ v4813)
   t49 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
   t50 = (v5081 ^ v5079)
   t51 = (v5083 * v5079)
   t52 = (v5094 >> 0x3c)
   t53 = (v5103 >> 0x20)
   t54 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t55 = zext<?>(v5120)
   t56 = zext<?>(v5123)
   t57 = (v5112 ^ v5090)
   t58 = (v5142 * v5079)
   t59 = (v5149 ^ v4813)
   t60 = (v5179 - v5171)
   t61 = (v5189 + v5181)
   t62 = (v5191 * v5124)
   t63 = (v5199 + v5171)
   t64 = (v5409 - v5203)
   t65 = (v5613 - v5203)
   t66 = (v5615 - v5432)
   t67 = (v5631 + v5623)
   t68 = (v5645 ^ v5641)
   t69 = (v5647 * v5641)
   t70 = (v5658 >> 0x3c)
   t71 = (v5667 >> 0x20)
   t72 = (v5669 >> (zext<64>(extract<7:0>(v5660)) & 0x3f))
   t73 = (v5676 ^ v5654)
   t74 = (v5692 ^ v5690)
   t75 = (v5694 * v5690)
   t76 = (v5705 >> 0x3c)
   t77 = (v5714 >> 0x20)
   t78 = (v5716 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
   t79 = (v5683 * v5641)
   t80 = (v5723 ^ v5701)
   t81 = (v5734 * v5690)
   t82 = (v5741 ^ v5730)
   t83 = (v5754 ^ v5752)
   t84 = (v5756 * v5752)
   t85 = (v5767 >> 0x3c)
   t86 = (v5776 >> 0x20)
   t87 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t88 = (v5792 ^ v5745)
   t89 = (v5785 ^ v5763)
   t90 = (v5801 * v5752)
   t91 = (v5808 ^ v5730)
   t92 = (v5819 ^ v5812)
   t93 = (v5843 + v5203)
   t94 = (v5853 - v5845)
   t95 = (v5821 | v5794)
   t96 = concat(0x0, ((v5885 == 1) ? 0x1 : 0x0))
   t97 = (v5898 ^ v5896)
   t98 = (v5900 * v5896)
   t99 = (v5911 >> 0x3c)
  t100 = (v5920 >> 0x20)
  t101 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
  t102 = (v5929 ^ v5907)
  t103 = (v5936 * v5896)
  t104 = (v5943 ^ v5730)
  t105 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
  t106 = (v5643 ^ v5992)
  t107 = (v5994 * v5992)
  t108 = (v6005 >> 0x3c)
  t109 = (v6014 >> 0x20)
  t110 = (v6016 >> (zext<64>(extract<7:0>(v6007)) & 0x3f))
  t111 = (v6023 ^ v6001)
  t112 = (v6039 * v5992)
  t113 = (v6046 ^ v5730)
  t114 = (v6068 - v5203)
  t115 = (v6070 - v5432)
  t116 = (v6102 + v6094)
  t117 = (v5845 + v2792)
  t118 = (v6128 + v6120)
  t119 = (v6189 - v6187)
  t120 = (v6191 - v6180)
  t121 = (v6207 + v6199)
  t122 = (v6259 - v6257)
  t123 = (v6269 + v6261)
  t124 = (v6271 * v6279)
  t125 = (v6281 + v6257)
  t126 = (v5606 - v6285)
  t127 = (v6312 + v6304)
  t128 = (v6384 * v6279)
  t129 = (v6374 - v6392)
  t130 = (v6415 + v6407)
  t131 = (v6407 - v6427)
  t132 = (v6461 + v6442)
  t133 = (v6528 | v6486)
  t134 = (v6209 * v6535)
  t135 = (v6548 + v6542)
  t136 = (v6590 - v6588)
  t137 = (v6619 - v6588)
  t138 = (v6649 - v6504)
  t139 = (v6653 - v6661)
  t140 = (v6671 + v6663)
  t141 = (v6673 * v6535)
  t142 = (v6681 + v6695)
  t143 = (v6779 - v6781)
  t144 = (v6783 + v6791)
  t145 = (v6844 | v6357)
  t146 = (v6881 - v6883)
  t147 = (v6912 - v6899)
  t148 = (v6937 - v6641)
  t149 = (v6947 * v6279)
  t150 = (v6955 - v6771)
  t151 = (v6957 * v6949)
  t152 = (v6995 - v6982)
  t153 = (v6997 * v6976)
  t154 = (v6897 - v7020)
  t155 = (v7028 * v6976)
  t156 = (v6853 * v3887)
  t157 = (v7064 - v7072)
  t158 = (v7084 + v7076)
  t159 = (v6771 + v6978)
  t160 = -(v7122)
  t161 = (v7140 - v7016)
  t162 = (v7047 + v7020)
  t163 = -(v7171)
  t164 = (v6641 + v6951)
  t165 = -(v7209)
  t166 = (v2944 + v6641)
  t167 = (v7229 + v6951)
  t168 = (v6939 - v6951)
  t169 = (v7231 + v7225)
  t170 = (v7239 - v7225)
  t171 = (v7303 - v6771)
  t172 = (v7323 - v6978)
  t173 = (v6978 + v7134)
  t174 = (v7331 - v7134)
  t175 = (v7315 + v7339)
  t176 = (v7357 - v7339)
  t177 = (v7426 - v7016)
  t178 = (v7434 - v7442)
  t179 = (v7444 + v7452)
  t180 = (v7478 - v7016)
  t181 = (v7470 + v7016)
  t182 = (v7480 - v7442)
  t183 = (v7488 + v7442)
  t184 = (v7555 - v7020)
  t185 = (v7557 - v5058)
  t186 = (v7565 - v7573)
  t187 = (v7575 - v7181)
  t188 = (v7181 + v7573)
  t189 = (v7599 + v6899)
  t190 = (v7609 - v7591)
  t191 = (v7601 + v7591)
  t192 = (v7676 - v7678)
  t193 = (v7698 + v7690)
  t194 = (v7720 + v7712)
  t195 = (v7744 + v7742)
  t196 = (v7769 - v7072)
  t197 = (v7771 - v7779)
  t198 = (v7072 + v3995)
  t199 = (v7793 + v7779)
  t200 = (v7828 + v2792)
  t201 = (v7848 + v7846)
  t202 = (v7885 + v6392)
  t203 = (v7893 + v6427)
  t204 = (v7933 + v7925)
  t205 = (v7935 + v6155)
  t206 = (v8095 * v8093)
  t207 = (v8101 >> 0x20)
  t208 = (v8110 >> 0x3c)
  t209 = (v8103 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t210 = (v8119 ^ v8097)
  t211 = (v8126 * v8093)
  t212 = (v8133 ^ v7985)
  t213 = (v8144 * v8137)
  t214 = (v8150 ^ v8146)
  t215 = (v8137 * v8167)
  t216 = (v8173 ^ v8169)
  t217 = (v8192 * v8091)
  t218 = extract<127:64>((zext<?>(v8192) * zext<?>(v8091)))
  t219 = extract<63:0>(bvudiv(concat(v8195, v8194), zext<?>(v7995)))
  t220 = extract<63:0>(bvurem(concat(v8195, v8194), zext<?>(v7995)))
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2851)
  t306 = extract<55:48>(v2851)
  t307 = extract<47:40>(v2851)
  t308 = extract<39:32>(v2851)
  t309 = extract<31:24>(v2851)
  t310 = extract<23:16>(v2851)
  t311 = extract<15:8>(v2851)
  t312 = extract<63:56>(v2992)
  t313 = extract<55:48>(v2992)
  t314 = extract<47:40>(v2992)
  t315 = extract<39:32>(v2992)
  t316 = extract<31:24>(v2992)
  t317 = extract<23:16>(v2992)
  t318 = extract<15:8>(v2992)
  t319 = extract<63:56>(v3005)
  t320 = extract<55:48>(v3005)
  t321 = extract<47:40>(v3005)
  t322 = extract<39:32>(v3005)
  t323 = extract<31:24>(v3005)
  t324 = extract<23:16>(v3005)
  t325 = extract<15:8>(v3005)
  t326 = extract<63:56>(v3018)
  t327 = extract<55:48>(v3018)
  t328 = extract<47:40>(v3018)
  t329 = extract<39:32>(v3018)
  t330 = extract<31:24>(v3018)
  t331 = extract<23:16>(v3018)
  t332 = extract<15:8>(v3018)
  t333 = extract<63:56>(v3031)
  t334 = extract<55:48>(v3031)
  t335 = extract<47:40>(v3031)
  t336 = extract<39:32>(v3031)
  t337 = extract<31:24>(v3031)
  t338 = extract<23:16>(v3031)
  t339 = extract<15:8>(v3031)
  t340 = extract<63:56>(v3044)
  t341 = extract<55:48>(v3044)
  t342 = extract<47:40>(v3044)
  t343 = extract<39:32>(v3044)
  t344 = extract<31:24>(v3044)
  t345 = extract<23:16>(v3044)
  t346 = extract<15:8>(v3044)
  t347 = extract<63:56>(v3057)
  t348 = extract<55:48>(v3057)
  t349 = extract<47:40>(v3057)
  t350 = extract<39:32>(v3057)
  t351 = extract<31:24>(v3057)
  t352 = extract<23:16>(v3057)
  t353 = extract<15:8>(v3057)
  t354 = extract<63:56>(v3070)
  t355 = extract<55:48>(v3070)
  t356 = extract<47:40>(v3070)
  t357 = extract<39:32>(v3070)
  t358 = extract<31:24>(v3070)
  t359 = extract<23:16>(v3070)
  t360 = extract<15:8>(v3070)
  t361 = extract<63:56>(v3096)
  t362 = extract<55:48>(v3096)
  t363 = extract<47:40>(v3096)
  t364 = extract<39:32>(v3096)
  t365 = extract<31:24>(v3096)
  t366 = extract<23:16>(v3096)
  t367 = extract<15:8>(v3096)
  t368 = extract<63:56>(v3109)
  t369 = extract<55:48>(v3109)
  t370 = extract<47:40>(v3109)
  t371 = extract<39:32>(v3109)
  t372 = extract<31:24>(v3109)
  t373 = extract<23:16>(v3109)
  t374 = extract<15:8>(v3109)
  t375 = (v5030 - v5037)
  t376 = (((v4951 == 1) ? 0x1 : 0x0) & 0x1)
  t377 = zext<?>(v5119)
  t378 = (extract<31:0>(v5077) & v5120)
  t379 = extract<63:56>(v5124)
  t380 = extract<55:48>(v5124)
  t381 = extract<47:40>(v5124)
  t382 = extract<39:32>(v5124)
  t383 = extract<31:24>(v5123)
  t384 = extract<23:16>(v5123)
  t385 = extract<15:8>(v5123)
  t386 = extract<63:56>(v5153)
  t387 = extract<55:48>(v5153)
  t388 = extract<47:40>(v5153)
  t389 = extract<39:32>(v5153)
  t390 = extract<31:24>(v5153)
  t391 = extract<23:16>(v5153)
  t392 = extract<15:8>(v5153)
  t393 = (v5947 - v5954)
  t394 = extract<63:56>(v6050)
  t395 = extract<55:48>(v6050)
  t396 = extract<47:40>(v6050)
  t397 = extract<39:32>(v6050)
  t398 = extract<31:24>(v6050)
  t399 = extract<23:16>(v6050)
  t400 = extract<15:8>(v6050)
  t401 = extract<63:56>(v6155)
  t402 = extract<55:48>(v6155)
  t403 = extract<47:40>(v6155)
  t404 = extract<39:32>(v6155)
  t405 = extract<31:24>(v6155)
  t406 = extract<23:16>(v6155)
  t407 = extract<15:8>(v6155)
  t408 = extract<63:56>(v6285)
  t409 = extract<55:48>(v6285)
  t410 = extract<47:40>(v6285)
  t411 = extract<39:32>(v6285)
  t412 = extract<31:24>(v6285)
  t413 = extract<23:16>(v6285)
  t414 = extract<15:8>(v6285)
  t415 = extract<63:56>(v6392)
  t416 = extract<55:48>(v6392)
  t417 = extract<47:40>(v6392)
  t418 = extract<39:32>(v6392)
  t419 = extract<31:24>(v6392)
  t420 = extract<23:16>(v6392)
  t421 = extract<15:8>(v6392)
  t422 = extract<63:56>(v6427)
  t423 = extract<55:48>(v6427)
  t424 = extract<47:40>(v6427)
  t425 = extract<39:32>(v6427)
  t426 = extract<31:24>(v6427)
  t427 = extract<23:16>(v6427)
  t428 = extract<15:8>(v6427)
  t429 = extract<63:56>(v6442)
  t430 = extract<55:48>(v6442)
  t431 = extract<47:40>(v6442)
  t432 = extract<39:32>(v6442)
  t433 = extract<31:24>(v6442)
  t434 = extract<23:16>(v6442)
  t435 = extract<15:8>(v6442)
  t436 = extract<63:56>(v6163)
  t437 = extract<55:48>(v6163)
  t438 = extract<47:40>(v6163)
  t439 = extract<39:32>(v6163)
  t440 = extract<31:24>(v6163)
  t441 = extract<23:16>(v6163)
  t442 = extract<15:8>(v6163)
  t443 = extract<63:56>(v6556)
  t444 = extract<55:48>(v6556)
  t445 = extract<47:40>(v6556)
  t446 = extract<39:32>(v6556)
  t447 = extract<31:24>(v6556)
  t448 = extract<23:16>(v6556)
  t449 = extract<15:8>(v6556)
  t450 = extract<63:56>(v6592)
  t451 = extract<55:48>(v6592)
  t452 = extract<47:40>(v6592)
  t453 = extract<39:32>(v6592)
  t454 = extract<31:24>(v6592)
  t455 = extract<23:16>(v6592)
  t456 = extract<15:8>(v6592)
  t457 = extract<63:56>(v6703)
  t458 = extract<55:48>(v6703)
  t459 = extract<47:40>(v6703)
  t460 = extract<39:32>(v6703)
  t461 = extract<31:24>(v6703)
  t462 = extract<23:16>(v6703)
  t463 = extract<15:8>(v6703)
  t464 = extract<63:56>(v6726)
  t465 = extract<55:48>(v6726)
  t466 = extract<47:40>(v6726)
  t467 = extract<39:32>(v6726)
  t468 = extract<31:24>(v6726)
  t469 = extract<23:16>(v6726)
  t470 = extract<15:8>(v6726)
  t471 = extract<63:56>(v6793)
  t472 = extract<55:48>(v6793)
  t473 = extract<47:40>(v6793)
  t474 = extract<39:32>(v6793)
  t475 = extract<31:24>(v6793)
  t476 = extract<23:16>(v6793)
  t477 = extract<15:8>(v6793)
  t478 = extract<63:56>(v6922)
  t479 = extract<55:48>(v6922)
  t480 = extract<47:40>(v6922)
  t481 = extract<39:32>(v6922)
  t482 = extract<31:24>(v6922)
  t483 = extract<23:16>(v6922)
  t484 = extract<15:8>(v6922)
  t485 = extract<63:56>(v6957)
  t486 = extract<55:48>(v6957)
  t487 = extract<47:40>(v6957)
  t488 = extract<39:32>(v6957)
  t489 = extract<31:24>(v6957)
  t490 = extract<23:16>(v6957)
  t491 = extract<15:8>(v6957)
  t492 = extract<63:56>(v6997)
  t493 = extract<55:48>(v6997)
  t494 = extract<47:40>(v6997)
  t495 = extract<39:32>(v6997)
  t496 = extract<31:24>(v6997)
  t497 = extract<23:16>(v6997)
  t498 = extract<15:8>(v6997)
  t499 = extract<63:56>(v7028)
  t500 = extract<55:48>(v7028)
  t501 = extract<47:40>(v7028)
  t502 = extract<39:32>(v7028)
  t503 = extract<31:24>(v7028)
  t504 = extract<23:16>(v7028)
  t505 = extract<15:8>(v7028)
  t506 = extract<63:56>(v7047)
  t507 = extract<55:48>(v7047)
  t508 = extract<47:40>(v7047)
  t509 = extract<39:32>(v7047)
  t510 = extract<31:24>(v7047)
  t511 = extract<23:16>(v7047)
  t512 = extract<15:8>(v7047)
  t513 = extract<63:56>(v7086)
  t514 = extract<55:48>(v7086)
  t515 = extract<47:40>(v7086)
  t516 = extract<39:32>(v7086)
  t517 = extract<31:24>(v7086)
  t518 = extract<23:16>(v7086)
  t519 = extract<15:8>(v7086)
  t520 = extract<63:56>((v2944 + v6641))
  t521 = extract<55:48>((v2944 + v6641))
  t522 = extract<47:40>((v2944 + v6641))
  t523 = extract<39:32>((v2944 + v6641))
  t524 = extract<31:24>((v2944 + v6641))
  t525 = extract<23:16>((v2944 + v6641))
  t526 = extract<15:8>((v2944 + v6641))
  t527 = extract<63:56>(v7156)
  t528 = extract<55:48>(v7156)
  t529 = extract<47:40>(v7156)
  t530 = extract<39:32>(v7156)
  t531 = extract<31:24>(v7156)
  t532 = extract<23:16>(v7156)
  t533 = extract<15:8>(v7156)
  t534 = extract<63:56>(v7187)
  t535 = extract<55:48>(v7187)
  t536 = extract<47:40>(v7187)
  t537 = extract<39:32>(v7187)
  t538 = extract<31:24>(v7187)
  t539 = extract<23:16>(v7187)
  t540 = extract<15:8>(v7187)
  t541 = extract<63:56>(v7269)
  t542 = extract<55:48>(v7269)
  t543 = extract<47:40>(v7269)
  t544 = extract<39:32>(v7269)
  t545 = extract<31:24>(v7269)
  t546 = extract<23:16>(v7269)
  t547 = extract<15:8>(v7269)
  t548 = extract<63:56>(v7290)
  t549 = extract<55:48>(v7290)
  t550 = extract<47:40>(v7290)
  t551 = extract<39:32>(v7290)
  t552 = extract<31:24>(v7290)
  t553 = extract<23:16>(v7290)
  t554 = extract<15:8>(v7290)
  t555 = extract<63:56>(v7395)
  t556 = extract<55:48>(v7395)
  t557 = extract<47:40>(v7395)
  t558 = extract<39:32>(v7395)
  t559 = extract<31:24>(v7395)
  t560 = extract<23:16>(v7395)
  t561 = extract<15:8>(v7395)
  t562 = extract<63:56>(v7536)
  t563 = extract<55:48>(v7536)
  t564 = extract<47:40>(v7536)
  t565 = extract<39:32>(v7536)
  t566 = extract<31:24>(v7536)
  t567 = extract<23:16>(v7536)
  t568 = extract<15:8>(v7536)
  t569 = extract<63:56>(v7655)
  t570 = extract<55:48>(v7655)
  t571 = extract<47:40>(v7655)
  t572 = extract<39:32>(v7655)
  t573 = extract<31:24>(v7655)
  t574 = extract<23:16>(v7655)
  t575 = extract<15:8>(v7655)
  t576 = extract<63:56>(v7809)
  t577 = extract<55:48>(v7809)
  t578 = extract<47:40>(v7809)
  t579 = extract<39:32>(v7809)
  t580 = extract<31:24>(v7809)
  t581 = extract<23:16>(v7809)
  t582 = extract<15:8>(v7809)
  t583 = extract<63:56>(v7858)
  t584 = extract<55:48>(v7858)
  t585 = extract<47:40>(v7858)
  t586 = extract<39:32>(v7858)
  t587 = extract<31:24>(v7858)
  t588 = extract<23:16>(v7858)
  t589 = extract<15:8>(v7858)
  t590 = extract<63:56>(v8021)
  t591 = extract<55:48>(v8021)
  t592 = extract<47:40>(v8021)
  t593 = extract<39:32>(v8021)
  t594 = extract<31:24>(v8021)
  t595 = extract<23:16>(v8021)
  t596 = extract<15:8>(v8021)
  t597 = extract<63:56>(v8011)
  t598 = extract<55:48>(v8011)
  t599 = extract<47:40>(v8011)
  t600 = extract<39:32>(v8011)
  t601 = extract<31:24>(v8011)
  t602 = extract<23:16>(v8011)
  t603 = extract<15:8>(v8011)
  t604 = extract<63:56>(v7977)
  t605 = extract<55:48>(v7977)
  t606 = extract<47:40>(v7977)
  t607 = extract<39:32>(v7977)
  t608 = extract<31:24>(v7977)
  t609 = extract<23:16>(v7977)
  t610 = extract<15:8>(v7977)
  t611 = (v8033 & v8152)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822bc304: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18225a59b: mov rbp, rsp
    rbp = v2770;

    // 0x18225a5a5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18225a5b0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18225a5b5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18225a5c4: mov rax, r13
    rax = v2809;

    // 0x18225a5c7: sub rax, rdx
    rax = t1;

    // 0x18225a5e5: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x18225a61b: mov r8, rsi
    r8 = v2911;

    // 0x18225a656: mov rbx, rsi
    rbx = v2911;

    // 0x18225a659: or rcx, r15
    rcx = v2849;

    // 0x18225a664: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x18225a670: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x18225a679: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18225a682: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18225a68b: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x18225a69a: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x18225a6a9: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18225a6b5: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x18225a6c4: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18225a6d0: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18225a6df: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18225a6eb: mov rdi, qword ptr [r12 + 0x190]
    rdi = v2652;

    // 0x18225a6f7: mov r8, rsi
    r8 = v3137;

    // 0x18225a71b: or r8, rax
    r8 = v3152;

    // 0x18225a728: mov rdx, rsi
    rdx = v3137;

    // 0x18225a731: mov rax, r13
    rax = v2809;

    // 0x18225a737: mov r10, rax
    r10 = v3209;

    // 0x18225a73a: imul r10, rbx
    r10 = v3217;

    // 0x18225a73e: mov rcx, rbx
    rcx = v2968;

    // 0x18225a741: mov rbx, rsi
    rbx = v3137;

    // 0x18225a752: or rbx, r9
    rbx = v3200;

    // 0x18225a761: imul rbx, r14
    rbx = v3280;

    // 0x18225a7a5: imul r10, r14
    r10 = v3344;

    // 0x18225a7ac: mov rbx, r15
    rbx = v2849;

    // 0x18225a7f5: imul r8, r14
    r8 = v3438;

    // 0x18225a7fc: mov rax, r13
    rax = v2809;

    // 0x18225a7ff: mov r15, qword ptr [rbp - 0x18]
    r15 = v2851;

    // 0x18225a803: sub rax, r15
    rax = t2;

    // 0x18225a81c: mov rdx, r13
    rdx = v2809;

    // 0x18225a832: mov rdx, rax
    rdx = v3524;

    // 0x18225a835: imul rdx, rcx
    rdx = v3532;

    // 0x18225a869: imul r10, r14
    r10 = v3565;

    // 0x18225a877: add r9, rax
    r9 = v3620;

    // 0x18225a8d9: mov r8, rcx
    r8 = v3223;

    // 0x18225a8dc: imul r15, rcx
    r15 = v3726;

    // 0x18225a900: imul rdx, r14
    rdx = v3767;

    // 0x18225a932: add r15, r10
    r15 = v3833;

    // 0x18225a946: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3122;

    // 0x18225a94d: mov r10, rax
    r10 = v3866;

    // 0x18225a95d: mov r15, rax
    r15 = v3887;

    // 0x18225a960: mov rdx, rax
    rdx = v3887;

    // 0x18225a967: imul r15, r8
    r15 = v3895;

    // 0x18225a999: imul rcx, r14
    rcx = v3963;

    // 0x18225a99d: mov rax, rdx
    rax = v3897;

    // 0x18225a9bd: add r15, rcx
    r15 = v3971;

    // 0x18225a9c4: add r15, rax
    r15 = v4022;

    // 0x18225a9c7: mov rdi, r13
    rdi = v2809;

    // 0x18225a9ca: mov rcx, r13
    rcx = v2809;

    // 0x18225a9cd: mov r14, qword ptr [rbp - 0x28]
    r14 = v3018;

    // 0x18225a9d1: sub rcx, r14
    rcx = t3;

    // 0x18225a9d4: mov rax, qword ptr [rbp - 8]
    rax = v2970;

    // 0x18225a9ed: sub rcx, r13
    rcx = t4;

    // 0x18225a9fa: add rax, rcx
    rax = t5;

    // 0x18225a9fd: mov rcx, rax
    rcx = v4092;

    // 0x18225aa00: imul rcx, r8
    rcx = v4100;

    // 0x18225aa11: mov r8, r11
    r8 = v2807;

    // 0x18225aa1b: sub rdx, rcx
    rdx = t6;

    // 0x18225aa28: add r10, rdx
    r10 = t7;

    // 0x18225aa2b: sub rax, rcx
    rax = t8;

    // 0x18225aa2e: add r13, r14
    r13 = t9;

    // 0x18225aa31: add r13, rcx
    r13 = t10;

    // 0x18225aa34: mov r11, qword ptr [rbp - 0x10]
    r11 = v2932;

    // 0x18225aa38: imul r10, r11
    r10 = v4146;

    // 0x18225aa3c: sub rax, r10
    rax = t11;

    // 0x18225aa3f: add r13, r10
    r13 = t12;

    // 0x18225aa46: mov r14, rbx
    r14 = v3382;

    // 0x18225aa4d: add r13, rax
    r13 = v4192;

    // 0x18225aa5d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3135;

    // 0x18225aa77: mov r8, rax
    r8 = v4254;

    // 0x18225aa84: mov rdx, rsi
    rdx = v3137;

    // 0x18225aa87: xor rdx, rax
    rdx = v4264;

    // 0x18225aa8e: mov rcx, rdx
    rcx = v4275;

    // 0x18225aa95: mov rbx, rdx
    rbx = v4275;

    // 0x18225aaac: mov r10, rsi
    r10 = v3137;

    // 0x18225aaaf: xor r10, rdx
    r10 = v4311;

    // 0x18225aab6: mov rcx, r10
    rcx = v4322;

    // 0x18225aabd: mov rdi, r10
    rdi = v4322;

    // 0x18225aadc: mov rdx, rsi
    rdx = v3137;

    // 0x18225aadf: xor rdx, rax
    rdx = v4366;

    // 0x18225aae6: mov rcx, rdx
    rcx = v4377;

    // 0x18225aaed: mov r10, rdx
    r10 = v4377;

    // 0x18225ab18: mov r10, rsi
    r10 = v3137;

    // 0x18225ab1b: xor r10, rdx
    r10 = v4433;

    // 0x18225ab22: mov rcx, r10
    rcx = v4444;

    // 0x18225ab30: mov r12, r10
    r12 = v4444;

    // 0x18225ab51: mov r12, qword ptr [rbp - 0x60]
    r12 = v3679;

    // 0x18225ab55: imul r12, r11
    r12 = v4511;

    // 0x18225aba5: xor rsi, rax
    rsi = v4605;

    // 0x18225abac: mov rcx, rsi
    rcx = v4614;

    // 0x18225abb3: mov rdi, rsi
    rdi = v4614;

    // 0x18225abd9: mov rbx, rcx
    rbx = v4678;

    // 0x18225abe6: mov r8, qword ptr [rbp - 0x30]
    r8 = v3070;

    // 0x18225abea: mov rsi, r8
    rsi = v4684;

    // 0x18225abed: xor rsi, rax
    rsi = t13;

    // 0x18225abf0: imul rsi, rax
    rsi = t14;

    // 0x18225abf4: mov rcx, rsi
    rcx = v4695;

    // 0x18225abf7: shr rcx, 0x3c
    rcx = t15;

    // 0x18225abfb: mov rdi, rsi
    rdi = v4695;

    // 0x18225abfe: shr rdi, 0x20
    rdi = t16;

    // 0x18225ac02: shr rdi, cl
    rdi = t17;

    // 0x18225ac1c: xor rdi, rsi
    rdi = t18;

    // 0x18225ac1f: imul rdi, rax
    rdi = t19;

    // 0x18225ac2d: mov rdx, r8
    rdx = v4684;

    // 0x18225ac30: xor rdx, rax
    rdx = t20;

    // 0x18225ac33: imul rdx, rax
    rdx = t21;

    // 0x18225ac37: mov rcx, rdx
    rcx = v4777;

    // 0x18225ac3a: shr rcx, 0x3c
    rcx = t22;

    // 0x18225ac3e: mov r9, rdx
    r9 = v4777;

    // 0x18225ac41: shr r9, 0x20
    r9 = t23;

    // 0x18225ac45: shr r9, cl
    r9 = t24;

    // 0x18225ac48: xor r9, rdx
    r9 = t25;

    // 0x18225ac4b: imul r9, rax
    r9 = t26;

    // 0x18225ac4f: xor rdi, r9
    rdi = t27;

    // 0x18225ac5c: mov rdx, r8
    rdx = v4684;

    // 0x18225ac5f: mov r11, r8
    r11 = v4684;

    // 0x18225ac62: xor rdx, rax
    rdx = t28;

    // 0x18225ac65: imul rdx, rax
    rdx = t29;

    // 0x18225ac69: mov rcx, rdx
    rcx = v4837;

    // 0x18225ac6c: shr rcx, 0x3c
    rcx = t30;

    // 0x18225ac70: mov rsi, rdx
    rsi = v4837;

    // 0x18225ac73: shr rsi, 0x20
    rsi = t31;

    // 0x18225ac77: shr rsi, cl
    rsi = t32;

    // 0x18225ac84: xor rcx, rdi
    rcx = t33;

    // 0x18225ac87: xor rsi, rdx
    rsi = t34;

    // 0x18225ac8a: imul rsi, rax
    rsi = t35;

    // 0x18225ac8e: xor rsi, r9
    rsi = t36;

    // 0x18225ac9b: xor rax, rsi
    rax = t37;

    // 0x18225aca2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3734;

    // 0x18225acac: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x18225acbd: sub rdi, r10
    rdi = v4919;

    // 0x18225acca: imul rdi, rdx
    rdi = v4921;

    // 0x18225acce: or rax, rcx
    rax = t38;

    // 0x18225acd1: sete al
    rax = t39;

    // 0x18225acde: mov rsi, r11
    rsi = v4828;

    // 0x18225ace1: mov r14, r11
    r14 = v4828;

    // 0x18225ace4: xor rsi, rdx
    rsi = t40;

    // 0x18225ace7: imul rsi, rdx
    rsi = t41;

    // 0x18225aceb: mov rcx, rsi
    rcx = v4968;

    // 0x18225acee: shr rcx, 0x3c
    rcx = t42;

    // 0x18225acf2: mov rbx, rsi
    rbx = v4968;

    // 0x18225acf5: shr rbx, 0x20
    rbx = t43;

    // 0x18225acf9: shr rbx, cl
    rbx = t44;

    // 0x18225ad06: mov r11, qword ptr [rbp - 0x50]
    r11 = v3845;

    // 0x18225ad0e: and al, r8b
    rax = t45;

    // 0x18225ad11: xor rbx, rsi
    rbx = t46;

    // 0x18225ad14: imul rbx, rdx
    rbx = t47;

    // 0x18225ad18: xor rbx, r9
    rbx = t48;

    // 0x18225ad2a: mov rcx, qword ptr [rbp - 8]
    rcx = v4058;

    // 0x18225ad2e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3018;

    // 0x18225ad32: mov rcx, qword ptr [rcx + rsi]
    rcx = v3460;

    // 0x18225ad48: sete dl
    rdx = t49;

    // 0x18225ad4b: mov rbx, rdx
    rbx = v5075;

    // 0x18225ad58: mov r8, r14
    r8 = v4959;

    // 0x18225ad5b: xor r8, rsi
    r8 = t50;

    // 0x18225ad5e: imul r8, rsi
    r8 = t51;

    // 0x18225ad62: mov rcx, r8
    rcx = v5090;

    // 0x18225ad65: shr rcx, 0x3c
    rcx = t52;

    // 0x18225ad69: mov rdx, r8
    rdx = v5090;

    // 0x18225ad6c: shr rdx, 0x20
    rdx = t53;

    // 0x18225ad70: shr rdx, cl
    rdx = t54;

    // 0x18225ad73: movzx eax, al
    rax = t55;

    // 0x18225ad76: and ebx, eax
    rbx = t56;

    // 0x18225ad7f: xor rdx, r8
    rdx = t57;

    // 0x18225ad82: imul rdx, rsi
    rdx = t58;

    // 0x18225ad86: xor rdx, r9
    rdx = t59;

    // 0x18225ad8d: add rdi, r10
    rdi = v4942;

    // 0x18225ad90: mov rax, rdx
    rax = v5153;

    // 0x18225ad93: sub rax, rdi
    rax = t60;

    // 0x18225ada0: add r14, rax
    r14 = t61;

    // 0x18225ada3: imul r14, rbx
    r14 = t62;

    // 0x18225ada7: add r14, rdi
    r14 = t63;

    // 0x18225adb4: mov rdi, r15
    rdi = v5073;

    // 0x18225adb7: xor rdi, rax
    rdi = v5211;

    // 0x18225adbe: mov rcx, rdi
    rcx = v5222;

    // 0x18225adc5: mov r8, rdi
    r8 = v5222;

    // 0x18225adcc: shr r8, cl
    r8 = v5237;

    // 0x18225add9: mov r9, r15
    r9 = v5073;

    // 0x18225addc: xor r9, rsi
    r9 = v5251;

    // 0x18225ade3: mov rcx, r9
    rcx = v5262;

    // 0x18225adea: mov r10, r9
    r10 = v5262;

    // 0x18225ae1c: mov rdi, r15
    rdi = v5073;

    // 0x18225ae1f: xor rdi, rsi
    rdi = v5329;

    // 0x18225ae26: mov rcx, rdi
    rcx = v5340;

    // 0x18225ae2d: mov r9, rdi
    r9 = v5340;

    // 0x18225ae51: mov rdx, r12
    rdx = v4910;

    // 0x18225ae54: mov r10, qword ptr [rbp - 0x10]
    r10 = v2932;

    // 0x18225ae65: sub r13, r14
    r13 = t64;

    // 0x18225ae6f: imul r13, rsi
    r13 = v5411;

    // 0x18225ae87: mov rdi, r15
    rdi = v5073;

    // 0x18225ae8a: xor rdi, rsi
    rdi = v5445;

    // 0x18225ae91: mov rcx, rdi
    rcx = v5467;

    // 0x18225ae98: mov r9, rdi
    r9 = v5467;

    // 0x18225aed7: mov rsi, r15
    rsi = v5073;

    // 0x18225aeda: xor rsi, rax
    rsi = v5555;

    // 0x18225aee1: mov rcx, rsi
    rcx = v5566;

    // 0x18225aee8: mov r11, rsi
    r11 = v5566;

    // 0x18225aefc: mov rcx, r11
    rcx = v5606;

    // 0x18225aeff: sub rcx, r14
    rcx = t65;

    // 0x18225af02: sub rcx, r13
    rcx = t66;

    // 0x18225af0f: add r9, rcx
    r9 = t67;

    // 0x18225af1c: mov rax, qword ptr [rbp - 0x30]
    rax = v3070;

    // 0x18225af20: mov rsi, rax
    rsi = v5643;

    // 0x18225af23: xor rsi, rdi
    rsi = t68;

    // 0x18225af26: imul rsi, rdi
    rsi = t69;

    // 0x18225af2a: mov rcx, rsi
    rcx = v5654;

    // 0x18225af2d: shr rcx, 0x3c
    rcx = t70;

    // 0x18225af31: mov r8, rsi
    r8 = v5654;

    // 0x18225af34: shr r8, 0x20
    r8 = t71;

    // 0x18225af38: shr r8, cl
    r8 = t72;

    // 0x18225af3b: xor r8, rsi
    r8 = t73;

    // 0x18225af48: mov rbx, rax
    rbx = v5643;

    // 0x18225af4b: xor rbx, rsi
    rbx = t74;

    // 0x18225af4e: imul rbx, rsi
    rbx = t75;

    // 0x18225af52: mov rcx, rbx
    rcx = v5701;

    // 0x18225af55: shr rcx, 0x3c
    rcx = t76;

    // 0x18225af59: mov r10, rbx
    r10 = v5701;

    // 0x18225af5c: shr r10, 0x20
    r10 = t77;

    // 0x18225af60: shr r10, cl
    r10 = t78;

    // 0x18225af63: imul r8, rdi
    r8 = t79;

    // 0x18225af67: xor r10, rbx
    r10 = t80;

    // 0x18225af6a: imul r10, rsi
    r10 = t81;

    // 0x18225af6e: xor r10, r8
    r10 = t82;

    // 0x18225af7b: mov rdi, rax
    rdi = v5643;

    // 0x18225af7e: xor rdi, rsi
    rdi = t83;

    // 0x18225af81: imul rdi, rsi
    rdi = t84;

    // 0x18225af85: mov rcx, rdi
    rcx = v5763;

    // 0x18225af88: shr rcx, 0x3c
    rcx = t85;

    // 0x18225af8c: mov rbx, rdi
    rbx = v5763;

    // 0x18225af8f: shr rbx, 0x20
    rbx = t86;

    // 0x18225af93: shr rbx, cl
    rbx = t87;

    // 0x18225afa0: xor rcx, r10
    rcx = t88;

    // 0x18225afa3: xor rbx, rdi
    rbx = t89;

    // 0x18225afa6: imul rbx, rsi
    rbx = t90;

    // 0x18225afaa: xor rbx, r8
    rbx = t91;

    // 0x18225afb7: xor rsi, rbx
    rsi = t92;

    // 0x18225afc1: mov r15, qword ptr [rbp - 0x70]
    r15 = v3382;

    // 0x18225afc8: lea rdi, [r9 + r13]
    rdi = v5432;

    // 0x18225afcc: add rdi, r14
    rdi = t93;

    // 0x18225afd9: sub r10, rdi
    r10 = t94;

    // 0x18225afe7: or rsi, rcx
    rsi = t95;

    // 0x18225afea: sete bl
    rbx = t96;

    // 0x18225affa: mov r15, rax
    r15 = v5643;

    // 0x18225affd: xor r15, rsi
    r15 = t97;

    // 0x18225b000: imul r15, rsi
    r15 = t98;

    // 0x18225b004: mov rcx, r15
    rcx = v5907;

    // 0x18225b007: shr rcx, 0x3c
    rcx = t99;

    // 0x18225b00b: mov r12, r15
    r12 = v5907;

    // 0x18225b00e: shr r12, 0x20
    r12 = t100;

    // 0x18225b012: shr r12, cl
    r12 = t101;

    // 0x18225b015: xor r12, r15
    r12 = t102;

    // 0x18225b018: imul r12, rsi
    r12 = t103;

    // 0x18225b01c: xor r12, r8
    r12 = t104;

    // 0x18225b035: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4546;

    // 0x18225b040: sete sil
    rsi = t105;

    // 0x18225b044: mov rdx, rsi
    rdx = v5988;

    // 0x18225b051: xor rax, rsi
    rax = t106;

    // 0x18225b054: imul rax, rsi
    rax = t107;

    // 0x18225b058: mov rcx, rax
    rcx = v6001;

    // 0x18225b05b: shr rcx, 0x3c
    rcx = t108;

    // 0x18225b05f: mov r12, rax
    r12 = v6001;

    // 0x18225b062: shr r12, 0x20
    r12 = t109;

    // 0x18225b066: shr r12, cl
    r12 = t110;

    // 0x18225b06e: xor r12, rax
    r12 = t111;

    // 0x18225b071: imul r12, rsi
    r12 = t112;

    // 0x18225b075: xor r12, r8
    r12 = t113;

    // 0x18225b07c: mov rcx, r12
    rcx = v6050;

    // 0x18225b07f: sub rcx, r14
    rcx = t114;

    // 0x18225b082: sub rcx, r13
    rcx = t115;

    // 0x18225b085: sub rcx, r9
    rcx = v6078;

    // 0x18225b088: sub rcx, r10
    rcx = v6086;

    // 0x18225b095: add rax, rcx
    rax = t116;

    // 0x18225b098: add rdi, qword ptr [rbp - 0xe0]
    rdi = t117;

    // 0x18225b09f: add rdi, r10
    rdi = v6112;

    // 0x18225b0ac: add rcx, rdi
    rcx = t118;

    // 0x18225b0b3: mov r9, rdx
    r9 = v6032;

    // 0x18225b0bd: add rcx, rax
    rcx = v6130;

    // 0x18225b0c0: mov r8, rcx
    r8 = v6155;

    // 0x18225b0d4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x18225b0db: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3083;

    // 0x18225b0e2: mov rax, qword ptr [rbp - 0x18]
    rax = v2851;

    // 0x18225b0e6: sub rax, rcx
    rax = t119;

    // 0x18225b0e9: sub rax, r14
    rax = t120;

    // 0x18225b0f6: add r13, rax
    r13 = t121;

    // 0x18225b103: mov rax, rsi
    rax = v6178;

    // 0x18225b115: or rsi, qword ptr [rbp - 0xa0]
    rsi = v2881;

    // 0x18225b11c: mov rax, qword ptr [rbp - 0x90]
    rax = v4561;

    // 0x18225b123: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5153;

    // 0x18225b127: sub rdx, rax
    rdx = t122;

    // 0x18225b134: add rdi, rdx
    rdi = t123;

    // 0x18225b137: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5124;

    // 0x18225b13e: imul rdi, rbx
    rdi = t124;

    // 0x18225b142: add rdi, rax
    rdi = t125;

    // 0x18225b14c: sub r11, rdi
    r11 = t126;

    // 0x18225b159: add rax, r11
    rax = t127;

    // 0x18225b15c: mov r15, qword ptr [rbp - 0x10]
    r15 = v5537;

    // 0x18225b175: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4737;

    // 0x18225b18a: add rax, r10
    rax = v6347;

    // 0x18225b18d: mov r11, qword ptr [rbp - 0x110]
    r11 = v4929;

    // 0x18225b194: imul rax, r11
    rax = v6349;

    // 0x18225b1ac: imul rax, rbx
    rax = t128;

    // 0x18225b1b4: sub r10, rax
    r10 = t129;

    // 0x18225b1c1: add rdx, r10
    rdx = t130;

    // 0x18225b1c4: mov rax, qword ptr [rbp - 0x80]
    rax = v5419;

    // 0x18225b1c8: imul rdx, rax
    rdx = v6417;

    // 0x18225b1d3: sub r10, rdx
    r10 = t131;

    // 0x18225b1e7: add rdx, r10
    rdx = t132;

    // 0x18225b1f5: or r15, rax
    r15 = v6425;

    // 0x18225b1fc: mov rdx, rcx
    rdx = v6187;

    // 0x18225b202: or rsi, qword ptr [rbp - 8]
    rsi = v5863;

    // 0x18225b206: or rsi, rbx
    rsi = v6279;

    // 0x18225b209: or rsi, r9
    rsi = v6521;

    // 0x18225b20c: or rsi, r15
    rsi = t133;

    // 0x18225b20f: imul r13, rsi
    r13 = t134;

    // 0x18225b220: add rax, r13
    rax = t135;

    // 0x18225b223: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x18225b231: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2944;

    // 0x18225b238: mov r8, qword ptr [rbp - 0x20]
    r8 = v3005;

    // 0x18225b23c: sub r8, rcx
    r8 = t136;

    // 0x18225b243: mov rax, rdi
    rax = v6341;

    // 0x18225b246: mov r13, rdi
    r13 = v6341;

    // 0x18225b24d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3044;

    // 0x18225b254: sub r10, rcx
    r10 = t137;

    // 0x18225b257: sub r10, rax
    r10 = v6621;

    // 0x18225b25a: imul r10, r11
    r10 = v6629;

    // 0x18225b25e: add r10, rax
    r10 = v6637;

    // 0x18225b261: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x18225b268: mov rcx, rdx
    rcx = v6504;

    // 0x18225b26b: sub rax, rdx
    rax = t138;

    // 0x18225b26e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6221;

    // 0x18225b272: sub rax, rdx
    rax = t139;

    // 0x18225b27f: add rdi, rax
    rdi = t140;

    // 0x18225b282: imul rdi, rsi
    rdi = t141;

    // 0x18225b296: add rdi, rax
    rdi = t142;

    // 0x18225b2a0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3031;

    // 0x18225b2a4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5073;

    // 0x18225b2a8: sub rsi, rdx
    rsi = v6722;

    // 0x18225b2af: mov rcx, r13
    rcx = v6613;

    // 0x18225b2b6: sub rax, rdx
    rax = v6695;

    // 0x18225b2b9: sub rax, rcx
    rax = v6751;

    // 0x18225b2bc: imul rax, r11
    rax = v6759;

    // 0x18225b2c0: add rax, rcx
    rax = v6767;

    // 0x18225b2c3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3096;

    // 0x18225b2c7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3642;

    // 0x18225b2ce: sub rdx, rsi
    rdx = t143;

    // 0x18225b2db: add rdx, rcx
    rdx = t144;

    // 0x18225b2e2: mov rcx, r13
    rcx = v6613;

    // 0x18225b2ec: sub r14, rcx
    r14 = v6818;

    // 0x18225b2fc: mov r14, rbx
    r14 = v6279;

    // 0x18225b2ff: or r14, r11
    r14 = t145;

    // 0x18225b302: or r14, r13
    r14 = v6846;

    // 0x18225b313: imul r12, r11
    r12 = v6836;

    // 0x18225b31e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3109;

    // 0x18225b325: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5058;

    // 0x18225b329: sub rdx, rsi
    rdx = t146;

    // 0x18225b330: mov r15, rdx
    r15 = v6885;

    // 0x18225b333: lea rdi, [rsi + r13]
    rdi = v6883;

    // 0x18225b33b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3070;

    // 0x18225b33f: sub r8, rdi
    r8 = t147;

    // 0x18225b342: imul r8, r11
    r8 = v6914;

    // 0x18225b34a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6592;

    // 0x18225b34e: sub rsi, r10
    rsi = t148;

    // 0x18225b351: mov r11, rsi
    r11 = v6939;

    // 0x18225b354: mov rdi, rbx
    rdi = v6279;

    // 0x18225b357: imul r11, rbx
    r11 = t149;

    // 0x18225b35b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6726;

    // 0x18225b35f: sub rbx, rax
    rbx = t150;

    // 0x18225b366: mov rdx, rdi
    rdx = v6949;

    // 0x18225b369: imul rbx, rdi
    rbx = t151;

    // 0x18225b36d: lea rdi, [rcx + r12]
    rdi = v6866;

    // 0x18225b375: mov r12, qword ptr [rbp - 0x40]
    r12 = v6793;

    // 0x18225b379: sub r12, rdi
    r12 = t152;

    // 0x18225b380: imul r12, rdx
    r12 = t153;

    // 0x18225b384: add r13, r8
    r13 = v6922;

    // 0x18225b387: sub r15, r13
    r15 = t154;

    // 0x18225b391: imul r15, rdx
    r15 = t155;

    // 0x18225b39c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3410;

    // 0x18225b3aa: imul r14, qword ptr [rbp - 0x58]
    r14 = t156;

    // 0x18225b3af: sub rdx, r14
    rdx = t157;

    // 0x18225b3bc: add rdi, rdx
    rdi = t158;

    // 0x18225b3ca: lea rdx, [rax + rbx]
    rdx = t159;

    // 0x18225b3ce: neg rdx
    rdx = t160;

    // 0x18225b3d1: mov r8, qword ptr [rbp - 0x80]
    r8 = v6486;

    // 0x18225b3d5: imul rdx, r8
    rdx = v7124;

    // 0x18225b3d9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3679;

    // 0x18225b3e1: sub rdi, r12
    rdi = t161;

    // 0x18225b3e4: imul rdi, r8
    rdi = v7148;

    // 0x18225b3ec: lea rdi, [r15 + r13]
    rdi = t162;

    // 0x18225b3f0: neg rdi
    rdi = t163;

    // 0x18225b3f3: imul rdi, r8
    rdi = v7173;

    // 0x18225b3f7: mov r15, qword ptr [rbp - 0x20]
    r15 = v7086;

    // 0x18225b3fb: imul r15, r8
    r15 = v7185;

    // 0x18225b403: or r8, qword ptr [rbp - 8]
    r8 = v7132;

    // 0x18225b407: add r10, r11
    r10 = t164;

    // 0x18225b40a: neg r10
    r10 = t165;

    // 0x18225b40d: imul r10, r8
    r10 = v7217;

    // 0x18225b411: mov r15, qword ptr [rbp - 0xc0]
    r15 = t166;

    // 0x18225b418: add r15, r11
    r15 = t167;

    // 0x18225b41b: sub rsi, r11
    rsi = t168;

    // 0x18225b41e: add r15, r10
    r15 = t169;

    // 0x18225b421: sub rsi, r10
    rsi = t170;

    // 0x18225b424: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6032;

    // 0x18225b42f: add rsi, r15
    rsi = v7247;

    // 0x18225b432: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x18225b43d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6703;

    // 0x18225b448: mov r15, qword ptr [rbp - 0x140]
    r15 = v3057;

    // 0x18225b44f: sub r15, rax
    r15 = t171;

    // 0x18225b452: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5073;

    // 0x18225b456: add rax, rsi
    rax = v6771;

    // 0x18225b459: sub r15, rsi
    r15 = v7305;

    // 0x18225b45c: sub r15, rbx
    r15 = t172;

    // 0x18225b45f: lea r8, [rbx + rdx]
    r8 = t173;

    // 0x18225b463: sub r15, rdx
    r15 = t174;

    // 0x18225b466: add rax, r8
    rax = t175;

    // 0x18225b469: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6957;

    // 0x18225b46d: sub rdx, r8
    rdx = t176;

    // 0x18225b470: mov rsi, qword ptr [rbp - 8]
    rsi = v5863;

    // 0x18225b478: add rax, r15
    rax = v7349;

    // 0x18225b47b: sub rdx, r15
    rdx = v7359;

    // 0x18225b482: mov r8, r10
    r8 = v7263;

    // 0x18225b485: add rdx, rax
    rdx = v7373;

    // 0x18225b48c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3642;

    // 0x18225b497: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5975;

    // 0x18225b49e: sub rdx, r12
    rdx = t177;

    // 0x18225b4a1: mov r10, qword ptr [rbp - 0x60]
    r10 = v7156;

    // 0x18225b4a5: sub rdx, r10
    rdx = t178;

    // 0x18225b4b2: add rdx, rax
    rdx = t179;

    // 0x18225b4b5: add rcx, qword ptr [rbp - 0x120]
    rcx = v4519;

    // 0x18225b4c3: mov rax, qword ptr [rbp - 0x40]
    rax = v6997;

    // 0x18225b4c7: sub rax, r12
    rax = t180;

    // 0x18225b4ca: add rcx, r12
    rcx = t181;

    // 0x18225b4cd: sub rax, r10
    rax = t182;

    // 0x18225b4d0: add rcx, r10
    rcx = t183;

    // 0x18225b4d7: sub rax, rdx
    rax = v7496;

    // 0x18225b4da: add rcx, rdx
    rcx = v7504;

    // 0x18225b4e1: add rcx, rax
    rcx = v7524;

    // 0x18225b4eb: mov rax, qword ptr [rbp - 0x148]
    rax = v2992;

    // 0x18225b4f2: sub rax, r13
    rax = t184;

    // 0x18225b4f5: sub rax, qword ptr [rbp - 0x28]
    rax = t185;

    // 0x18225b4f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7047;

    // 0x18225b500: sub rax, rcx
    rax = t186;

    // 0x18225b503: sub rax, rdi
    rax = t187;

    // 0x18225b506: add rdi, rcx
    rdi = t188;

    // 0x18225b509: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6922;

    // 0x18225b50d: add rcx, qword ptr [rbp - 0x10]
    rcx = t189;

    // 0x18225b511: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7028;

    // 0x18225b518: sub rdx, rdi
    rdx = t190;

    // 0x18225b51b: add rcx, rdi
    rcx = t191;

    // 0x18225b522: mov rdi, rsi
    rdi = v7367;

    // 0x18225b525: sub rdx, rax
    rdx = v7611;

    // 0x18225b528: add rcx, rax
    rcx = v7619;

    // 0x18225b52f: mov rsi, r8
    rsi = v7393;

    // 0x18225b532: add rcx, rdx
    rcx = v7641;

    // 0x18225b53c: mov r12, r11
    r12 = v7277;

    // 0x18225b53f: mov rax, qword ptr [rbp - 0x78]
    rax = v6050;

    // 0x18225b543: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6285;

    // 0x18225b54a: sub rax, r8
    rax = t192;

    // 0x18225b54d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6324;

    // 0x18225b554: sub rax, r10
    rax = v7680;

    // 0x18225b561: add rdx, rax
    rdx = t193;

    // 0x18225b564: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6471;

    // 0x18225b56b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6442;

    // 0x18225b572: sub rcx, r11
    rcx = v7710;

    // 0x18225b57f: add rax, rcx
    rax = t194;

    // 0x18225b586: sub rcx, rax
    rcx = v7712;

    // 0x18225b589: mov rbx, rcx
    rbx = v7734;

    // 0x18225b596: add rcx, rbx
    rcx = t195;

    // 0x18225b5a1: or rsi, rdi
    rsi = v7631;

    // 0x18225b5a4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3887;

    // 0x18225b5a8: sub rdi, r14
    rdi = t196;

    // 0x18225b5ab: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7187;

    // 0x18225b5af: sub rdi, rbx
    rdi = t197;

    // 0x18225b5b6: add r14, qword ptr [rbp - 0x130]
    r14 = t198;

    // 0x18225b5bd: add r14, rbx
    r14 = t199;

    // 0x18225b5c0: add r14, rdi
    r14 = v7801;

    // 0x18225b5cb: mov rsi, r8
    rsi = v7678;

    // 0x18225b5ce: add rsi, qword ptr [rbp - 0xe0]
    rsi = t200;

    // 0x18225b5d5: add rsi, r10
    rsi = v7830;

    // 0x18225b5d8: mov rdi, rsi
    rdi = v7838;

    // 0x18225b5e5: add rsi, rdi
    rsi = t201;

    // 0x18225b5e8: add rsi, rdx
    rsi = v7850;

    // 0x18225b5f3: add r9, qword ptr [rbp - 0xd8]
    r9 = v3135;

    // 0x18225b5fe: add r9, qword ptr [rbp - 0x68]
    r9 = t202;

    // 0x18225b602: add r9, qword ptr [rbp - 0x108]
    r9 = t203;

    // 0x18225b609: add r9, r11
    r9 = v7901;

    // 0x18225b60c: add r9, rax
    r9 = v7909;

    // 0x18225b60f: add r9, rcx
    r9 = v7917;

    // 0x18225b61c: add rax, r9
    rax = t204;

    // 0x18225b61f: add rax, qword ptr [rbp - 0x100]
    rax = t205;

    // 0x18225b62d: pop rbp
    rbp = v2057;

    // 0x18221ba9f: mov rsp, r12
    rsp = v7674;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6556;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7269;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7290;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7395;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7536;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7655;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7809;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8031;

    // 0x18005c632: mov rsi, rdx
    rsi = v7985;

    // 0x18005c635: imul rsi, r11
    rsi = t206;

    // 0x18005c639: mov rax, rsi
    rax = v8097;

    // 0x18005c63c: shr rax, 0x20
    rax = t207;

    // 0x18005c640: mov rcx, rsi
    rcx = v8097;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t208;

    // 0x18005c647: shr rax, cl
    rax = t209;

    // 0x18005c64a: xor rax, rsi
    rax = t210;

    // 0x18005c64d: imul rax, r11
    rax = t211;

    // 0x18005c651: xor rax, rdx
    rax = t212;

    // 0x18005c65e: imul rdx, rax
    rdx = t213;

    // 0x18005c66c: xor rcx, rdx
    rcx = t214;

    // 0x18005c67e: imul rax, rdx
    rax = t215;

    // 0x18005c68c: xor rsi, rax
    rsi = t216;

    // 0x18005c68f: mov r11, rcx
    r11 = v8152;

    // 0x18005c697: mov rax, r11
    rax = v8182;

    // 0x18005c69a: mul r10
    rax = t217;
    rdx = t218;

    // 0x18005c69d: div r8
    rax = t219;
    rdx = t220;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t228;
    *(uint8_t*)0x7fff001fee6e = t229;
    *(uint8_t*)0x7fff001fee6d = t230;
    *(uint8_t*)0x7fff001fee6c = t231;
    *(uint8_t*)0x7fff001fee6b = t232;
    *(uint8_t*)0x7fff001fee6a = t233;
    *(uint8_t*)0x7fff001fee69 = t234;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t256;
    *(uint8_t*)0x7fff001feeae = t257;
    *(uint8_t*)0x7fff001feead = t258;
    *(uint8_t*)0x7fff001feeac = t259;
    *(uint8_t*)0x7fff001feeab = t260;
    *(uint8_t*)0x7fff001feeaa = t261;
    *(uint8_t*)0x7fff001feea9 = t262;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t263;
    *(uint8_t*)0x7fff001fef1e = t264;
    *(uint8_t*)0x7fff001fef1d = t265;
    *(uint8_t*)0x7fff001fef1c = t266;
    *(uint8_t*)0x7fff001fef1b = t267;
    *(uint8_t*)0x7fff001fef1a = t268;
    *(uint8_t*)0x7fff001fef19 = t269;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t270;
    *(uint8_t*)0x7fff001fef5e = t271;
    *(uint8_t*)0x7fff001fef5d = t272;
    *(uint8_t*)0x7fff001fef5c = t273;
    *(uint8_t*)0x7fff001fef5b = t274;
    *(uint8_t*)0x7fff001fef5a = t275;
    *(uint8_t*)0x7fff001fef59 = t276;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t277;
    *(uint8_t*)0x7fff001fef76 = t278;
    *(uint8_t*)0x7fff001fef75 = t279;
    *(uint8_t*)0x7fff001fef74 = t280;
    *(uint8_t*)0x7fff001fef73 = t281;
    *(uint8_t*)0x7fff001fef72 = t282;
    *(uint8_t*)0x7fff001fef71 = t283;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t284;
    *(uint8_t*)0x7fff001fefa6 = t285;
    *(uint8_t*)0x7fff001fefa5 = t286;
    *(uint8_t*)0x7fff001fefa4 = t287;
    *(uint8_t*)0x7fff001fefa3 = t288;
    *(uint8_t*)0x7fff001fefa2 = t289;
    *(uint8_t*)0x7fff001fefa1 = t290;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t291;
    *(uint8_t*)0x7fff001fefae = t292;
    *(uint8_t*)0x7fff001fefad = t293;
    *(uint8_t*)0x7fff001fefac = t294;
    *(uint8_t*)0x7fff001fefab = t295;
    *(uint8_t*)0x7fff001fefaa = t296;
    *(uint8_t*)0x7fff001fefa9 = t297;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x1822227da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822bc315: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822bc326: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18225a59a: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18225a5a9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa5;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xc4;
    *(uint8_t*)0x7fff001fed52 = 0x81;
    *(uint8_t*)0x7fff001fed51 = 0xd5;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18225a5ca: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t298;
    *(uint8_t*)0x7fff001fed8e = t299;
    *(uint8_t*)0x7fff001fed8d = t300;
    *(uint8_t*)0x7fff001fed8c = t301;
    *(uint8_t*)0x7fff001fed8b = t302;
    *(uint8_t*)0x7fff001fed8a = t303;
    *(uint8_t*)0x7fff001fed89 = t304;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x18225a5de: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf20bd9058712f024;

    // 0x18225a5ea: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t305;
    *(uint8_t*)0x7fff001fee1e = t306;
    *(uint8_t*)0x7fff001fee1d = t307;
    *(uint8_t*)0x7fff001fee1c = t308;
    *(uint8_t*)0x7fff001fee1b = t309;
    *(uint8_t*)0x7fff001fee1a = t310;
    *(uint8_t*)0x7fff001fee19 = t311;
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x18225a5fa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x360a00b251c70459;

    // 0x18225a601: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2881;

    // 0x18225a614: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x360a00b251c7045a;

    // 0x18225a62b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2f4e7f5977a3244;

    // 0x18225a63c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2f4e7f5977a3243;

    // 0x18225a644: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x18225a65c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2970;

    // 0x18225a669: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t312;
    *(uint8_t*)0x7fff001fecee = t313;
    *(uint8_t*)0x7fff001feced = t314;
    *(uint8_t*)0x7fff001fecec = t315;
    *(uint8_t*)0x7fff001feceb = t316;
    *(uint8_t*)0x7fff001fecea = t317;
    *(uint8_t*)0x7fff001fece9 = t318;
    *(uint64_t*)0x7fff001fece8 = v2992;

    // 0x18225a675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t319;
    *(uint8_t*)0x7fff001fee16 = t320;
    *(uint8_t*)0x7fff001fee15 = t321;
    *(uint8_t*)0x7fff001fee14 = t322;
    *(uint8_t*)0x7fff001fee13 = t323;
    *(uint8_t*)0x7fff001fee12 = t324;
    *(uint8_t*)0x7fff001fee11 = t325;
    *(uint64_t*)0x7fff001fee10 = v3005;

    // 0x18225a67e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t326;
    *(uint8_t*)0x7fff001fee0e = t327;
    *(uint8_t*)0x7fff001fee0d = t328;
    *(uint8_t*)0x7fff001fee0c = t329;
    *(uint8_t*)0x7fff001fee0b = t330;
    *(uint8_t*)0x7fff001fee0a = t331;
    *(uint8_t*)0x7fff001fee09 = t332;
    *(uint64_t*)0x7fff001fee08 = v3018;

    // 0x18225a687: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t333;
    *(uint8_t*)0x7fff001fedfe = t334;
    *(uint8_t*)0x7fff001fedfd = t335;
    *(uint8_t*)0x7fff001fedfc = t336;
    *(uint8_t*)0x7fff001fedfb = t337;
    *(uint8_t*)0x7fff001fedfa = t338;
    *(uint8_t*)0x7fff001fedf9 = t339;
    *(uint64_t*)0x7fff001fedf8 = v3031;

    // 0x18225a693: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v3044;

    // 0x18225a6a2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t347;
    *(uint8_t*)0x7fff001fecf6 = t348;
    *(uint8_t*)0x7fff001fecf5 = t349;
    *(uint8_t*)0x7fff001fecf4 = t350;
    *(uint8_t*)0x7fff001fecf3 = t351;
    *(uint8_t*)0x7fff001fecf2 = t352;
    *(uint8_t*)0x7fff001fecf1 = t353;
    *(uint64_t*)0x7fff001fecf0 = v3057;

    // 0x18225a6b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t354;
    *(uint8_t*)0x7fff001fee06 = t355;
    *(uint8_t*)0x7fff001fee05 = t356;
    *(uint8_t*)0x7fff001fee04 = t357;
    *(uint8_t*)0x7fff001fee03 = t358;
    *(uint8_t*)0x7fff001fee02 = t359;
    *(uint8_t*)0x7fff001fee01 = t360;
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x18225a6bd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3083;

    // 0x18225a6cc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t361;
    *(uint8_t*)0x7fff001fedf6 = t362;
    *(uint8_t*)0x7fff001fedf5 = t363;
    *(uint8_t*)0x7fff001fedf4 = t364;
    *(uint8_t*)0x7fff001fedf3 = t365;
    *(uint8_t*)0x7fff001fedf2 = t366;
    *(uint8_t*)0x7fff001fedf1 = t367;
    *(uint64_t*)0x7fff001fedf0 = v3096;

    // 0x18225a6d8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v3109;

    // 0x18225a6e7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3122;

    // 0x18225a70f: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18225a748: cmp r9, rdx
    *(bytes<0>*)<sym> = v3200;

    // 0x18225a7b3: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3374;

    // 0x18225a7d1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xa4;
    *(uint8_t*)0x7fff001fecfe = 0xf6;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x38;
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0x52;
    *(uint8_t*)0x7fff001fecf9 = 0x5c;
    *(uint64_t*)0x7fff001fecf8 = v3410;

    // 0x18225a80b: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7 = 0x8d;
    *(uint8_t*)0x6 = 0x95;
    *(uint8_t*)0x5 = 0x3b;
    *(uint8_t*)0x4 = 0x9f;
    *(uint8_t*)0x3 = 0xfd;
    *(uint8_t*)0x2 = 0xa6;
    *(uint8_t*)0x1 = 0x8f;
    *(uint64_t*)0x0 = v3460;

    // 0x18225a85f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3135;

    // 0x18225a887: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xb3;
    *(uint8_t*)0x7fff001fed7e = 0x12;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0x19;
    *(uint8_t*)0x7fff001fed7a = 0xe2;
    *(uint8_t*)0x7fff001fed79 = 0xae;
    *(uint64_t*)0x7fff001fed78 = v3642;

    // 0x18225a8ab: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3679;

    // 0x18225a904: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x18225a935: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3845;

    // 0x18225a963: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x77;
    *(uint8_t*)0x7fff001fedde = 0xdf;
    *(uint8_t*)0x7fff001feddd = 0x76;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0xe4;
    *(uint8_t*)0x7fff001fedda = 0x76;
    *(uint8_t*)0x7fff001fedd9 = 0xd9;
    *(uint64_t*)0x7fff001fedd8 = v3887;

    // 0x18225a96b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3734;

    // 0x18225a982: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xce;
    *(uint8_t*)0x7fff001fed0e = 0x70;
    *(uint8_t*)0x7fff001fed0d = 0x57;
    *(uint8_t*)0x7fff001fed0c = 0x9d;
    *(uint8_t*)0x7fff001fed0b = 0x5e;
    *(uint8_t*)0x7fff001fed0a = 0xaa;
    *(uint8_t*)0x7fff001fed09 = 0x38;
    *(uint64_t*)0x7fff001fed08 = v3883;

    // 0x18225a9b3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x88;
    *(uint8_t*)0x7fff001fed06 = 0x20;
    *(uint8_t*)0x7fff001fed05 = 0x89;
    *(uint8_t*)0x7fff001fed04 = 0xc0;
    *(uint8_t*)0x7fff001fed03 = 0x1b;
    *(uint8_t*)0x7fff001fed02 = 0x89;
    *(uint8_t*)0x7fff001fed01 = 0x26;
    *(uint64_t*)0x7fff001fed00 = v3995;

    // 0x18225a9dc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4058;

    // 0x18225aa14: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x18225aa49: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3382;

    // 0x18225ab29: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x18225ab6a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x77;
    *(uint8_t*)0x7fff001fed16 = 0xe5;
    *(uint8_t*)0x7fff001fed15 = 0x8a;
    *(uint8_t*)0x7fff001fed14 = 0x40;
    *(uint8_t*)0x7fff001fed13 = 0xe2;
    *(uint8_t*)0x7fff001fed12 = 0xe7;
    *(uint8_t*)0x7fff001fed11 = 0x4e;
    *(uint64_t*)0x7fff001fed10 = v4519;

    // 0x18225ab78: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4546;

    // 0x18225ab7f: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4561;

    // 0x18225abd3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc653b2e4d74c76f9;

    // 0x18225ac0f: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x1821d3b47 = 0x0;
    *(uint8_t*)0x1821d3b46 = 0x0;
    *(uint8_t*)0x1821d3b45 = 0x0;
    *(uint8_t*)0x1821d3b44 = 0x0;
    *(uint8_t*)0x1821d3b43 = 0x39;
    *(uint8_t*)0x1821d3b42 = 0xaf;
    *(uint8_t*)0x1821d3b41 = 0x7;
    *(uint64_t*)0x1821d3b40 = v4538;

    // 0x18225ac15: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4737;

    // 0x18225acc3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4929;

    // 0x18225ad0a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x1821d3b4f = 0x0;
    *(uint8_t*)0x1821d3b4e = 0x0;
    *(uint8_t*)0x1821d3b4d = 0x0;
    *(uint8_t*)0x1821d3b4c = 0x0;
    *(uint8_t*)0x1821d3b4b = 0x66;
    *(uint8_t*)0x1821d3b4a = 0xad;
    *(uint8_t*)0x1821d3b49 = 0xa6;
    *(uint64_t*)0x1821d3b48 = v4034;

    // 0x18225ad27: cmp rbx, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x18225ad36: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x8d;
    *(uint8_t*)0x7fff001fee0e = 0x95;
    *(uint8_t*)0x7fff001fee0d = 0x3b;
    *(uint8_t*)0x7fff001fee0c = 0x9f;
    *(uint8_t*)0x7fff001fee0b = 0xfd;
    *(uint8_t*)0x7fff001fee0a = 0xa6;
    *(uint8_t*)0x7fff001fee09 = 0x8f;
    *(uint64_t*)0x7fff001fee08 = v5058;

    // 0x18225ad73: movzx eax, al
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x18225ad76: and ebx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x18225ad78: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t379;
    *(uint8_t*)0x7fff001fedae = t380;
    *(uint8_t*)0x7fff001fedad = t381;
    *(uint8_t*)0x7fff001fedac = t382;
    *(uint8_t*)0x7fff001fedab = t383;
    *(uint8_t*)0x7fff001fedaa = t384;
    *(uint8_t*)0x7fff001feda9 = t385;
    *(uint64_t*)0x7fff001feda8 = v5124;

    // 0x18225ad89: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v5153;

    // 0x18225ae6b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5419;

    // 0x18225ae83: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5073;

    // 0x18225aeb9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xddd3a75f0367b497;

    // 0x18225aec9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x18225afdf: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5863;

    // 0x18225b02b: cmp r12, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x18225b03c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5975;

    // 0x18225b078: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t394;
    *(uint8_t*)0x7fff001fedbe = t395;
    *(uint8_t*)0x7fff001fedbd = t396;
    *(uint8_t*)0x7fff001fedbc = t397;
    *(uint8_t*)0x7fff001fedbb = t398;
    *(uint8_t*)0x7fff001fedba = t399;
    *(uint8_t*)0x7fff001fedb9 = t400;
    *(uint64_t*)0x7fff001fedb8 = v6050;

    // 0x18225b0b6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6032;

    // 0x18225b0c3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t401;
    *(uint8_t*)0x7fff001fed36 = t402;
    *(uint8_t*)0x7fff001fed35 = t403;
    *(uint8_t*)0x7fff001fed34 = t404;
    *(uint8_t*)0x7fff001fed33 = t405;
    *(uint8_t*)0x7fff001fed32 = t406;
    *(uint8_t*)0x7fff001fed31 = t407;
    *(uint64_t*)0x7fff001fed30 = v6155;

    // 0x18225b109: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6221;

    // 0x18225b145: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v6285;

    // 0x18225b164: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6324;

    // 0x18225b198: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x9;
    *(uint8_t*)0x7fff001fedee = 0xe;
    *(uint8_t*)0x7fff001feded = 0x8c;
    *(uint8_t*)0x7fff001fedec = 0xb1;
    *(uint8_t*)0x7fff001fedeb = 0x54;
    *(uint8_t*)0x7fff001fedea = 0x6;
    *(uint8_t*)0x7fff001fede9 = 0xa4;
    *(uint64_t*)0x7fff001fede8 = v6359;

    // 0x18225b1b0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t415;
    *(uint8_t*)0x7fff001fedce = t416;
    *(uint8_t*)0x7fff001fedcd = t417;
    *(uint8_t*)0x7fff001fedcc = t418;
    *(uint8_t*)0x7fff001fedcb = t419;
    *(uint8_t*)0x7fff001fedca = t420;
    *(uint8_t*)0x7fff001fedc9 = t421;
    *(uint64_t*)0x7fff001fedc8 = v6392;

    // 0x18225b1cc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v6427;

    // 0x18225b1d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t429;
    *(uint8_t*)0x7fff001fed4e = t430;
    *(uint8_t*)0x7fff001fed4d = t431;
    *(uint8_t*)0x7fff001fed4c = t432;
    *(uint8_t*)0x7fff001fed4b = t433;
    *(uint8_t*)0x7fff001fed4a = t434;
    *(uint8_t*)0x7fff001fed49 = t435;
    *(uint64_t*)0x7fff001fed48 = v6442;

    // 0x18225b1ee: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6471;

    // 0x18225b1f8: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6486;

    // 0x18225b22a: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v6163;

    // 0x18225b22d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v6556;

    // 0x18225b23f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t450;
    *(uint8_t*)0x7fff001fee16 = t451;
    *(uint8_t*)0x7fff001fee15 = t452;
    *(uint8_t*)0x7fff001fee14 = t453;
    *(uint8_t*)0x7fff001fee13 = t454;
    *(uint8_t*)0x7fff001fee12 = t455;
    *(uint8_t*)0x7fff001fee11 = t456;
    *(uint64_t*)0x7fff001fee10 = v6592;

    // 0x18225b299: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t457;
    *(uint8_t*)0x7fff001fed86 = t458;
    *(uint8_t*)0x7fff001fed85 = t459;
    *(uint8_t*)0x7fff001fed84 = t460;
    *(uint8_t*)0x7fff001fed83 = t461;
    *(uint8_t*)0x7fff001fed82 = t462;
    *(uint8_t*)0x7fff001fed81 = t463;
    *(uint64_t*)0x7fff001fed80 = v6703;

    // 0x18225b2ab: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v6726;

    // 0x18225b2de: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v6793;

    // 0x18225b317: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x2f;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0x66;
    *(uint8_t*)0x7fff001fed8c = 0xa0;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0x3;
    *(uint64_t*)0x7fff001fed88 = v6866;

    // 0x18225b337: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x8d;
    *(uint8_t*)0x7fff001fee26 = 0x95;
    *(uint8_t*)0x7fff001fee25 = 0x3b;
    *(uint8_t*)0x7fff001fee24 = 0x9f;
    *(uint8_t*)0x7fff001fee23 = 0xfd;
    *(uint8_t*)0x7fff001fee22 = 0xa6;
    *(uint8_t*)0x7fff001fee21 = 0x8f;
    *(uint64_t*)0x7fff001fee20 = v6899;

    // 0x18225b346: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v6922;

    // 0x18225b362: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t485;
    *(uint8_t*)0x7fff001fedfe = t486;
    *(uint8_t*)0x7fff001fedfd = t487;
    *(uint8_t*)0x7fff001fedfc = t488;
    *(uint8_t*)0x7fff001fedfb = t489;
    *(uint8_t*)0x7fff001fedfa = t490;
    *(uint8_t*)0x7fff001fedf9 = t491;
    *(uint64_t*)0x7fff001fedf8 = v6957;

    // 0x18225b371: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x2f;
    *(uint8_t*)0x7fff001fee1e = 0x16;
    *(uint8_t*)0x7fff001fee1d = 0x66;
    *(uint8_t*)0x7fff001fee1c = 0xa0;
    *(uint8_t*)0x7fff001fee1b = 0x5a;
    *(uint8_t*)0x7fff001fee1a = 0xa5;
    *(uint8_t*)0x7fff001fee19 = 0x3;
    *(uint64_t*)0x7fff001fee18 = v6982;

    // 0x18225b37c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v6997;

    // 0x18225b38a: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t499;
    *(uint8_t*)0x7fff001fed6e = t500;
    *(uint8_t*)0x7fff001fed6d = t501;
    *(uint8_t*)0x7fff001fed6c = t502;
    *(uint8_t*)0x7fff001fed6b = t503;
    *(uint8_t*)0x7fff001fed6a = t504;
    *(uint8_t*)0x7fff001fed69 = t505;
    *(uint64_t*)0x7fff001fed68 = v7028;

    // 0x18225b395: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t506;
    *(uint8_t*)0x7fff001fed9e = t507;
    *(uint8_t*)0x7fff001fed9d = t508;
    *(uint8_t*)0x7fff001fed9c = t509;
    *(uint8_t*)0x7fff001fed9b = t510;
    *(uint8_t*)0x7fff001fed9a = t511;
    *(uint8_t*)0x7fff001fed99 = t512;
    *(uint64_t*)0x7fff001fed98 = v7047;

    // 0x18225b3bf: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v7086;

    // 0x18225b3c3: add qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = t166;

    // 0x18225b3e8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t527;
    *(uint8_t*)0x7fff001fedd6 = t528;
    *(uint8_t*)0x7fff001fedd5 = t529;
    *(uint8_t*)0x7fff001fedd4 = t530;
    *(uint8_t*)0x7fff001fedd3 = t531;
    *(uint8_t*)0x7fff001fedd2 = t532;
    *(uint8_t*)0x7fff001fedd1 = t533;
    *(uint64_t*)0x7fff001fedd0 = v7156;

    // 0x18225b3ff: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v7187;

    // 0x18225b439: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v7269;

    // 0x18225b444: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t548;
    *(uint8_t*)0x7fff001fee96 = t549;
    *(uint8_t*)0x7fff001fee95 = t550;
    *(uint8_t*)0x7fff001fee94 = t551;
    *(uint8_t*)0x7fff001fee93 = t552;
    *(uint8_t*)0x7fff001fee92 = t553;
    *(uint8_t*)0x7fff001fee91 = t554;
    *(uint64_t*)0x7fff001fee90 = v7290;

    // 0x18225b488: mov qword ptr [r11 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t555;
    *(uint8_t*)0x7fff001feeae = t556;
    *(uint8_t*)0x7fff001feead = t557;
    *(uint8_t*)0x7fff001feeac = t558;
    *(uint8_t*)0x7fff001feeab = t559;
    *(uint8_t*)0x7fff001feeaa = t560;
    *(uint8_t*)0x7fff001feea9 = t561;
    *(uint64_t*)0x7fff001feea8 = v7395;

    // 0x18225b4e4: mov qword ptr [r11 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t562;
    *(uint8_t*)0x7fff001fefa6 = t563;
    *(uint8_t*)0x7fff001fefa5 = t564;
    *(uint8_t*)0x7fff001fefa4 = t565;
    *(uint8_t*)0x7fff001fefa3 = t566;
    *(uint8_t*)0x7fff001fefa2 = t567;
    *(uint8_t*)0x7fff001fefa1 = t568;
    *(uint64_t*)0x7fff001fefa0 = v7536;

    // 0x18225b535: mov qword ptr [r11 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t569;
    *(uint8_t*)0x7fff001fefae = t570;
    *(uint8_t*)0x7fff001fefad = t571;
    *(uint8_t*)0x7fff001fefac = t572;
    *(uint8_t*)0x7fff001fefab = t573;
    *(uint8_t*)0x7fff001fefaa = t574;
    *(uint8_t*)0x7fff001fefa9 = t575;
    *(uint64_t*)0x7fff001fefa8 = v7655;

    // 0x18225b5c3: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t576;
    *(uint8_t*)0x7fff001fefce = t577;
    *(uint8_t*)0x7fff001fefcd = t578;
    *(uint8_t*)0x7fff001fefcc = t579;
    *(uint8_t*)0x7fff001fefcb = t580;
    *(uint8_t*)0x7fff001fefca = t581;
    *(uint8_t*)0x7fff001fefc9 = t582;
    *(uint64_t*)0x7fff001fefc8 = v7809;

    // 0x18225b5eb: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t583;
    *(uint8_t*)0x7fff001fefde = t584;
    *(uint8_t*)0x7fff001fefdd = t585;
    *(uint8_t*)0x7fff001fefdc = t586;
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint64_t*)0x7fff001fefd8 = v7858;

    // 0x18221baa2: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x18221baa7;

    // 0x18221baaf: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x18221bab4;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t590;
    *(uint8_t*)0x7fff001feff6 = t591;
    *(uint8_t*)0x7fff001feff5 = t592;
    *(uint8_t*)0x7fff001feff4 = t593;
    *(uint8_t*)0x7fff001feff3 = t594;
    *(uint8_t*)0x7fff001feff2 = t595;
    *(uint8_t*)0x7fff001feff1 = t596;
    *(uint64_t*)0x7fff001feff0 = v8021;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t597;
    *(uint8_t*)0x7fff001fefee = t598;
    *(uint8_t*)0x7fff001fefed = t599;
    *(uint8_t*)0x7fff001fefec = t600;
    *(uint8_t*)0x7fff001fefeb = t601;
    *(uint8_t*)0x7fff001fefea = t602;
    *(uint8_t*)0x7fff001fefe9 = t603;
    *(uint64_t*)0x7fff001fefe8 = v8011;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t604;
    *(uint8_t*)0x7fff001fefe6 = t605;
    *(uint8_t*)0x7fff001fefe5 = t606;
    *(uint8_t*)0x7fff001fefe4 = t607;
    *(uint8_t*)0x7fff001fefe3 = t608;
    *(uint8_t*)0x7fff001fefe2 = t609;
    *(uint8_t*)0x7fff001fefe1 = t610;
    *(uint64_t*)0x7fff001fefe0 = v7977;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8033;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t611;
```
