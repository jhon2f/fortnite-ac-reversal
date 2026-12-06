# Devirtualized pseudocode — chain driver_1403afb8d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afb8d` |
| seed | `0x21e0ee9c3e72fa95` |
| insns_emulated | `3383` |
| expected_insns | `965` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc639994abd06b6f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 915 |
| raw mem_writes | 5754 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 544 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xc639994abd05907
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc639994abd06b71
```

## CSE common sub-expressions

```
    t1 = (v4702 ^ v4698)
    t2 = (v4704 * v4698)
    t3 = (v4715 >> 0x3c)
    t4 = (v4724 >> 0x20)
    t5 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
    t6 = (v4742 ^ v4740)
    t7 = (v4746 * v4740)
    t8 = (v4757 >> 0x3c)
    t9 = (v4766 >> 0x20)
   t10 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t11 = (v4733 ^ v4711)
   t12 = (v4782 * v4698)
   t13 = (v4775 ^ v4753)
   t14 = (v4793 * v4740)
   t15 = (v4800 ^ v4789)
   t16 = (v4811 + v4804)
   t17 = (v4823 ^ v4821)
   t18 = (v4825 * v4821)
   t19 = (v4836 >> 0x3c)
   t20 = (v4845 >> 0x20)
   t21 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t22 = (v4854 ^ v4832)
   t23 = (v4861 * v4821)
   t24 = (v4868 ^ v4789)
   t25 = (v4879 ^ v4872)
   t26 = (v4890 ^ v4888)
   t27 = (v4892 * v4888)
   t28 = (v4903 >> 0x3c)
   t29 = (v4912 >> 0x20)
   t30 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t31 = (v4921 ^ v4899)
   t32 = (v4928 * v4888)
   t33 = (v4935 ^ v4789)
   t34 = (v4946 ^ v4939)
   t35 = (v4948 | v4881)
   t36 = concat(0x0, ((v4967 == 1) ? 0x1 : 0x0))
   t37 = (v4973 ^ v4971)
   t38 = (v4975 * v4971)
   t39 = (v4986 >> 0x3c)
   t40 = (v4995 >> 0x20)
   t41 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t42 = (v5004 ^ v4982)
   t43 = (v5011 * v4971)
   t44 = (v5018 ^ v4789)
   t45 = concat(0x0, ((v5044 == 1) ? 0x1 : 0x0))
   t46 = (v5052 ^ v5050)
   t47 = (v5054 * v5050)
   t48 = (v5065 >> 0x3c)
   t49 = (v5074 >> 0x20)
   t50 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t51 = zext<?>(v5090)
   t52 = (v5083 ^ v5061)
   t53 = (v5111 * v5050)
   t54 = (v5124 ^ v5122)
   t55 = (v5126 * v5122)
   t56 = (v5137 >> 0x3c)
   t57 = (v5146 >> 0x20)
   t58 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t59 = (v5155 ^ v5133)
   t60 = (v5162 * v5122)
   t61 = (v5169 ^ v5118)
   t62 = (v5182 ^ v5180)
   t63 = (v5184 * v5180)
   t64 = (v5195 >> 0x3c)
   t65 = (v5204 >> 0x20)
   t66 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
   t67 = (v5220 ^ v5173)
   t68 = (v5213 ^ v5191)
   t69 = (v5242 * v5180)
   t70 = (v5249 ^ v5118)
   t71 = (v5260 ^ v5253)
   t72 = (v4813 * v5098)
   t73 = (v5297 - v5280)
   t74 = (v5324 | v5262)
   t75 = concat(extract<63:8>(v5262), ((v5331 == 1) ? 0x1 : 0x0))
   t76 = (v5337 ^ v5335)
   t77 = (v5339 * v5335)
   t78 = (v5350 >> 0x3c)
   t79 = (v5359 >> 0x20)
   t80 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t81 = concat(extract<63:8>(v5262), (((v5331 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v5368 ^ v5346)
   t83 = (v5382 * v5335)
   t84 = (v5389 ^ v5118)
   t85 = (v5400 ^ v5393)
   t86 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
   t87 = (v5433 ^ v5431)
   t88 = (v5435 * v5431)
   t89 = (v5446 >> 0x3c)
   t90 = (v5455 >> 0x20)
   t91 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t92 = zext<?>(v5472)
   t93 = zext<?>(v5475)
   t94 = (v5464 ^ v5442)
   t95 = (v5494 * v5431)
   t96 = (v5501 ^ v5118)
   t97 = (v5320 + v5280)
   t98 = (v5531 - v5523)
   t99 = (v5541 + v5533)
  t100 = (v5543 * v5476)
  t101 = (v5551 + v5523)
  t102 = (v5565 ^ v5563)
  t103 = (v5567 * v5563)
  t104 = (v5578 >> 0x3c)
  t105 = (v5587 >> 0x20)
  t106 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t107 = (v5605 ^ v5603)
  t108 = (v5607 * v5603)
  t109 = (v5618 >> 0x3c)
  t110 = (v5627 >> 0x20)
  t111 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
  t112 = (v5596 ^ v5574)
  t113 = (v5643 * v5563)
  t114 = (v5636 ^ v5614)
  t115 = (v5654 * v5603)
  t116 = (v5650 ^ v5661)
  t117 = (v5672 ^ v5665)
  t118 = (v5683 ^ v5681)
  t119 = (v5685 * v5681)
  t120 = (v5696 >> 0x3c)
  t121 = (v5705 >> 0x20)
  t122 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
  t123 = (v5714 ^ v5692)
  t124 = (v5721 * v5681)
  t125 = (v5728 ^ v5661)
  t126 = (v5739 ^ v5732)
  t127 = (v5759 - v5555)
  t128 = (v5741 | v5674)
  t129 = concat(extract<63:8>(v5786), ((v5791 == 1) ? 0x1 : 0x0))
  t130 = (v5797 ^ v5795)
  t131 = (v5799 * v5795)
  t132 = (v5810 >> 0x3c)
  t133 = (v5819 >> 0x20)
  t134 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
  t135 = concat(extract<63:8>(v5786), (((v5791 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = (v5828 ^ v5806)
  t137 = (v5853 * v5795)
  t138 = (v5860 ^ v5661)
  t139 = concat(0x0, ((v5879 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5886)
  t141 = zext<?>(v5889)
  t142 = (v5912 ^ v5910)
  t143 = (v5914 * v5910)
  t144 = (v5925 >> 0x3c)
  t145 = (v5934 >> 0x20)
  t146 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
  t147 = (v5943 ^ v5921)
  t148 = (v5950 * v5910)
  t149 = (v5957 ^ v5661)
  t150 = (v5979 - v5555)
  t151 = (v5981 - v5782)
  t152 = (v5997 + v5989)
  t153 = (v6007 * v2970)
  t154 = (v6013 ^ v4821)
  t155 = (v6015 * v4821)
  t156 = (v6028 >> 0x3c)
  t157 = (v6037 >> 0x20)
  t158 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t159 = (v6055 ^ v6053)
  t160 = (v6057 * v6053)
  t161 = (v6068 >> 0x3c)
  t162 = (v6077 >> 0x20)
  t163 = (v6079 >> (zext<64>(extract<7:0>(v6070)) & 0x3f))
  t164 = (v6046 ^ v6022)
  t165 = (v6093 * v6026)
  t166 = (v6086 ^ v6064)
  t167 = (v6104 * v6053)
  t168 = (v6111 ^ v6100)
  t169 = (v6122 ^ v6115)
  t170 = (v6133 ^ v6131)
  t171 = (v6135 * v6131)
  t172 = (v6146 >> 0x3c)
  t173 = (v6155 >> 0x20)
  t174 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t175 = (v6164 ^ v6142)
  t176 = (v6171 * v6131)
  t177 = (v6178 ^ v6100)
  t178 = (v6189 ^ v6182)
  t179 = (v6200 ^ v6198)
  t180 = (v6202 * v6198)
  t181 = (v6213 >> 0x3c)
  t182 = (v6222 >> 0x20)
  t183 = (v6224 >> (zext<64>(extract<7:0>(v6215)) & 0x3f))
  t184 = (v6191 | v6124)
  t185 = (v6231 ^ v6209)
  t186 = (v6245 * v6198)
  t187 = (v6252 ^ v6100)
  t188 = (v6263 ^ v6256)
  t189 = (v5999 * v5897)
  t190 = (v5782 + v6272)
  t191 = (v6276 + v5555)
  t192 = (v6299 - v6278)
  t193 = (v6278 + v2792)
  t194 = (v6265 | v6238)
  t195 = concat(0x0, ((v6354 == 1) ? 0x1 : 0x0))
  t196 = (v6360 ^ v6358)
  t197 = (v6362 * v6358)
  t198 = (v6373 >> 0x3c)
  t199 = (v6382 >> 0x20)
  t200 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t201 = (v6391 ^ v6369)
  t202 = (v6405 * v6358)
  t203 = (v6412 ^ v6100)
  t204 = (v6416 - v5555)
  t205 = (v6423 - v5782)
  t206 = (v6431 - v6272)
  t207 = (v6455 + v6447)
  t208 = -(v6533)
  t209 = (v6543 | v5307)
  t210 = (v6535 * v6545)
  t211 = (v6556 * v6533)
  t212 = (v6533 + v6552)
  t213 = (v6558 - v6552)
  t214 = -(v6562)
  t215 = (v6562 + v6594)
  t216 = (v6598 - v6594)
  t217 = (v6570 - v6594)
  t218 = (v6614 * v6630)
  t219 = (v6606 + v6632)
  t220 = (v6622 - v6632)
  t221 = (v6673 | v5222)
  t222 = (v6686 - v6688)
  t223 = (v6698 | v6592)
  t224 = concat(extract<63:8>(v6632), 0x0)
  t225 = (v6675 | v5262)
  t226 = concat(extract<63:8>(v6630), ((v6721 == 0) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v6630), (((v6721 == 0) ? 0x1 : 0x0) & 0x3c))
  t228 = zext<?>(v6764)
  t229 = (v6767 | v6765)
  t230 = (v6776 * v6769)
  t231 = (v6009 - v6688)
  t232 = (v6782 - v6778)
  t233 = (v6802 + v6688)
  t234 = (v6846 & 0xffffffffffffff00)
  t235 = (v6855 | v6848)
  t236 = (v6864 * v6857)
  t237 = (v6870 * v6857)
  t238 = (v6876 * v6844)
  t239 = (v6844 + v6872)
  t240 = (v6878 + v6872)
  t241 = (v6900 * v6882)
  t242 = (v6890 - v6902)
  t243 = (v6906 * v6545)
  t244 = (v6866 + v6902)
  t245 = (v6882 - v6902)
  t246 = (v6918 + v6914)
  t247 = (v6926 - v6914)
  t248 = (v6942 * v6950)
  t249 = (v6957 + v6934)
  t250 = (v6995 & v7005)
  t251 = (v6984 >> 0x26)
  t252 = zext<?>(v7039)
  t253 = zext<?>(v7055)
  t254 = zext<?>(v7079)
  t255 = (v7080 << 0x26)
  t256 = (v7102 * v7104)
  t257 = (v7104 - v7095)
  t258 = (v6765 | v7118)
  t259 = (v7120 * v7110)
  t260 = (v7106 - v7095)
  t261 = (v7127 + v7095)
  t262 = (v7131 - v7127)
  t263 = (v7110 - v7127)
  t264 = (v7141 * v7157)
  t265 = (v7139 + v7159)
  t266 = (v7149 - v7159)
  t267 = (v7232 * v7157)
  t268 = (v7240 + v7220)
  t269 = -(v7244)
  t270 = (v7291 * v7293)
  t271 = (v6769 * v7301)
  t272 = (v7313 - v7309)
  t273 = (v7301 - v7309)
  t274 = (v7392 + v5505)
  t275 = (v7394 * v7402)
  t276 = (v7408 - v7404)
  t277 = (v7418 + v7410)
  t278 = (v7420 * v7157)
  t279 = (v7428 + v7404)
  t280 = (v7440 - v7432)
  t281 = (v7432 + v2792)
  t282 = (v7458 + v7450)
  t283 = (v7491 * v6898)
  t284 = (v7497 * v6898)
  t285 = (v7503 + v7499)
  t286 = (v7499 - v7513)
  t287 = (v7525 + v7517)
  t288 = (v7527 * v7402)
  t289 = (v7517 - v7535)
  t290 = (v7547 + v7539)
  t291 = (v7539 - v7557)
  t292 = (v7569 + v7561)
  t293 = (v7571 * v7157)
  t294 = (v7561 - v7579)
  t295 = (v7591 + v7583)
  t296 = (v7613 + v7605)
  t297 = (v7493 + v2818)
  t298 = (v7627 + v7513)
  t299 = (v7635 + v7535)
  t300 = (v7643 + v7557)
  t301 = (v7651 + v7579)
  t302 = (v7683 + v7675)
  t303 = (v7685 + v6480)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2970)
  t396 = extract<55:48>(v2970)
  t397 = extract<47:40>(v2970)
  t398 = extract<39:32>(v2970)
  t399 = extract<31:24>(v2970)
  t400 = extract<23:16>(v2970)
  t401 = extract<15:8>(v2970)
  t402 = extract<63:56>(v2983)
  t403 = extract<55:48>(v2983)
  t404 = extract<47:40>(v2983)
  t405 = extract<39:32>(v2983)
  t406 = extract<31:24>(v2983)
  t407 = extract<23:16>(v2983)
  t408 = extract<15:8>(v2983)
  t409 = extract<63:56>(v3009)
  t410 = extract<55:48>(v3009)
  t411 = extract<47:40>(v3009)
  t412 = extract<39:32>(v3009)
  t413 = extract<31:24>(v3009)
  t414 = extract<23:16>(v3009)
  t415 = extract<15:8>(v3009)
  t416 = extract<63:56>(v3024)
  t417 = extract<55:48>(v3024)
  t418 = extract<47:40>(v3024)
  t419 = extract<39:32>(v3024)
  t420 = extract<31:24>(v3024)
  t421 = extract<23:16>(v3024)
  t422 = extract<15:8>(v3024)
  t423 = extract<63:56>(v3037)
  t424 = extract<55:48>(v3037)
  t425 = extract<47:40>(v3037)
  t426 = extract<39:32>(v3037)
  t427 = extract<31:24>(v3037)
  t428 = extract<23:16>(v3037)
  t429 = extract<15:8>(v3037)
  t430 = extract<63:56>(v3050)
  t431 = extract<55:48>(v3050)
  t432 = extract<47:40>(v3050)
  t433 = extract<39:32>(v3050)
  t434 = extract<31:24>(v3050)
  t435 = extract<23:16>(v3050)
  t436 = extract<15:8>(v3050)
  t437 = (v5022 - v5029)
  t438 = (extract<31:0>(v5048) & extract<31:0>(v4969))
  t439 = extract<63:56>(v5091)
  t440 = extract<55:48>(v5091)
  t441 = extract<47:40>(v5091)
  t442 = extract<39:32>(v5091)
  t443 = extract<31:24>(v5090)
  t444 = extract<23:16>(v5090)
  t445 = extract<15:8>(v5090)
  t446 = extract<63:56>(v5222)
  t447 = extract<55:48>(v5222)
  t448 = extract<47:40>(v5222)
  t449 = extract<39:32>(v5222)
  t450 = extract<31:24>(v5222)
  t451 = extract<23:16>(v5222)
  t452 = extract<15:8>(v5222)
  t453 = extract<63:56>(v5262)
  t454 = extract<55:48>(v5262)
  t455 = extract<47:40>(v5262)
  t456 = extract<39:32>(v5262)
  t457 = extract<31:24>(v5262)
  t458 = extract<23:16>(v5262)
  t459 = extract<15:8>(v5262)
  t460 = extract<63:56>(v5409)
  t461 = extract<55:48>(v5409)
  t462 = extract<47:40>(v5409)
  t463 = extract<39:32>(v5409)
  t464 = extract<31:24>(v5409)
  t465 = extract<23:16>(v5409)
  t466 = extract<15:8>(v5409)
  t467 = (((v5331 == 1) ? 0x1 : 0x0) & 0x1)
  t468 = zext<?>(v5471)
  t469 = (extract<31:0>(v5429) & v5472)
  t470 = extract<63:56>(v5476)
  t471 = extract<55:48>(v5476)
  t472 = extract<47:40>(v5476)
  t473 = extract<39:32>(v5476)
  t474 = extract<31:24>(v5475)
  t475 = extract<23:16>(v5475)
  t476 = extract<15:8>(v5475)
  t477 = extract<63:56>(v5505)
  t478 = extract<55:48>(v5505)
  t479 = extract<47:40>(v5505)
  t480 = extract<39:32>(v5505)
  t481 = extract<31:24>(v5505)
  t482 = extract<23:16>(v5505)
  t483 = extract<15:8>(v5505)
  t484 = (v5864 - v5871)
  t485 = (((v5791 == 1) ? 0x1 : 0x0) & 0x1)
  t486 = zext<?>(v5885)
  t487 = (extract<31:0>(v5883) & v5886)
  t488 = extract<63:56>(v5890)
  t489 = extract<55:48>(v5890)
  t490 = extract<47:40>(v5890)
  t491 = extract<39:32>(v5890)
  t492 = extract<31:24>(v5889)
  t493 = extract<23:16>(v5889)
  t494 = extract<15:8>(v5889)
  t495 = extract<63:56>(v5961)
  t496 = extract<55:48>(v5961)
  t497 = extract<47:40>(v5961)
  t498 = extract<39:32>(v5961)
  t499 = extract<31:24>(v5961)
  t500 = extract<23:16>(v5961)
  t501 = extract<15:8>(v5961)
  t502 = extract<63:56>(v6480)
  t503 = extract<55:48>(v6480)
  t504 = extract<47:40>(v6480)
  t505 = extract<39:32>(v6480)
  t506 = extract<31:24>(v6480)
  t507 = extract<23:16>(v6480)
  t508 = extract<15:8>(v6480)
  t509 = extract<63:56>(v6665)
  t510 = extract<55:48>(v6665)
  t511 = extract<47:40>(v6665)
  t512 = extract<39:32>(v6665)
  t513 = extract<31:24>(v6665)
  t514 = extract<23:16>(v6665)
  t515 = extract<15:8>(v6665)
  t516 = (((v6721 == 0) ? 0x1 : 0x0) & 0x3c)
  t517 = zext<?>(v6763)
  t518 = extract<63:56>(v6810)
  t519 = extract<55:48>(v6810)
  t520 = extract<47:40>(v6810)
  t521 = extract<39:32>(v6810)
  t522 = extract<31:24>(v6810)
  t523 = extract<23:16>(v6810)
  t524 = extract<15:8>(v6810)
  t525 = extract<63:56>(v6961)
  t526 = extract<55:48>(v6961)
  t527 = extract<47:40>(v6961)
  t528 = extract<39:32>(v6961)
  t529 = extract<31:24>(v6961)
  t530 = extract<23:16>(v6961)
  t531 = extract<15:8>(v6961)
  t532 = extract<31:0>(v7030)
  t533 = (extract<31:0>(v7030) + zext<?>(v7049))
  t534 = (v7055 - (v7039 + zext<?>(v7073)))
  t535 = extract<63:56>(v7183)
  t536 = extract<55:48>(v7183)
  t537 = extract<47:40>(v7183)
  t538 = extract<39:32>(v7183)
  t539 = extract<31:24>(v7183)
  t540 = extract<23:16>(v7183)
  t541 = extract<15:8>(v7183)
  t542 = extract<63:56>(v7272)
  t543 = extract<55:48>(v7272)
  t544 = extract<47:40>(v7272)
  t545 = extract<39:32>(v7272)
  t546 = extract<31:24>(v7272)
  t547 = extract<23:16>(v7272)
  t548 = extract<15:8>(v7272)
  t549 = extract<63:56>(v7373)
  t550 = extract<55:48>(v7373)
  t551 = extract<47:40>(v7373)
  t552 = extract<39:32>(v7373)
  t553 = extract<31:24>(v7373)
  t554 = extract<23:16>(v7373)
  t555 = extract<15:8>(v7373)
  t556 = extract<63:56>(v7472)
  t557 = extract<55:48>(v7472)
  t558 = extract<47:40>(v7472)
  t559 = extract<39:32>(v7472)
  t560 = extract<31:24>(v7472)
  t561 = extract<23:16>(v7472)
  t562 = extract<15:8>(v7472)
  t563 = extract<7:0>(v7761)
  t564 = (0x2 * extract<7:0>(v7761))
  t565 = (0x3 * extract<7:0>(v7761))
  t566 = (0x4 * extract<7:0>(v7761))
  t567 = (0x5 * extract<7:0>(v7761))
  t568 = (0x6 * extract<7:0>(v7761))
  t569 = (0x7 * extract<7:0>(v7761))
  t570 = (0x8 * extract<7:0>(v7761))
  t571 = (0x9 * extract<7:0>(v7761))
  t572 = (0xa * extract<7:0>(v7761))
  t573 = (0xb * extract<7:0>(v7761))
  t574 = (0xc * extract<7:0>(v7761))
  t575 = (0xd * extract<7:0>(v7761))
  t576 = (0xe * extract<7:0>(v7761))
  t577 = (0xf * extract<7:0>(v7761))
  t578 = (0x10 * extract<7:0>(v7761))
  t579 = (0x11 * extract<7:0>(v7761))
  t580 = (0x12 * extract<7:0>(v7761))
  t581 = (0x13 * extract<7:0>(v7761))
  t582 = (0x14 * extract<7:0>(v7761))
  t583 = (0x15 * extract<7:0>(v7761))
  t584 = (0x16 * extract<7:0>(v7761))
  t585 = (0x17 * extract<7:0>(v7761))
  t586 = (0x18 * extract<7:0>(v7761))
  t587 = (0x19 * extract<7:0>(v7761))
  t588 = (0x1a * extract<7:0>(v7761))
  t589 = (0x1b * extract<7:0>(v7761))
  t590 = (0x1c * extract<7:0>(v7761))
  t591 = (0x1d * extract<7:0>(v7761))
  t592 = (0x1e * extract<7:0>(v7761))
  t593 = (0x1f * extract<7:0>(v7761))
  t594 = (0x20 * extract<7:0>(v7761))
  t595 = (0x21 * extract<7:0>(v7761))
  t596 = (0x22 * extract<7:0>(v7761))
  t597 = (0x23 * extract<7:0>(v7761))
  t598 = (0x24 * extract<7:0>(v7761))
  t599 = (0x25 * extract<7:0>(v7761))
  t600 = (0x26 * extract<7:0>(v7761))
  t601 = (0x27 * extract<7:0>(v7761))
  t602 = (0x28 * extract<7:0>(v7761))
  t603 = (0x29 * extract<7:0>(v7761))
  t604 = (0x2a * extract<7:0>(v7761))
  t605 = (0x2b * extract<7:0>(v7761))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400be977: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14154601c: mov rbp, rsp
    rbp = v2770;

    // 0x141546026: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14154602e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14154603a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141546042: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14154605e: mov rax, rdi
    rax = v2833;

    // 0x141546098: mov r14, r8
    r14 = v2897;

    // 0x1415460b5: mov r11, rsi
    r11 = v2878;

    // 0x1415460bf: imul rdx, rsi
    rdx = v2853;

    // 0x1415460c9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1415460d2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1415460e1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415460ed: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1415460fc: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141546104: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141546113: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14154611f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14154614d: mov rcx, rdi
    rcx = v2833;

    // 0x141546160: imul r8, rsi
    r8 = v3099;

    // 0x1415461aa: imul rcx, r14
    rcx = v3171;

    // 0x1415461c1: imul r9, r11
    r9 = v3218;

    // 0x141546202: add rcx, rsi
    rcx = v3313;

    // 0x141546246: mov rdi, r15
    rdi = v3022;

    // 0x141546249: mov r12, r15
    r12 = v3022;

    // 0x14154624f: mov r13, r15
    r13 = v3022;

    // 0x141546260: mov r10, r15
    r10 = v3439;

    // 0x14154626e: mov r9, rsi
    r9 = v3452;

    // 0x14154627c: add r9, r14
    r9 = v3465;

    // 0x14154627f: mov rbx, r9
    rbx = v3469;

    // 0x141546282: add r9, r10
    r9 = v3445;

    // 0x1415462a2: add rax, rax
    rax = v3505;

    // 0x1415462af: add r9, r10
    r9 = v3520;

    // 0x1415462b2: mov r10, r9
    r10 = v3522;

    // 0x1415462b5: sub r9, rax
    r9 = v3522;

    // 0x1415462c3: add r12, rax
    r12 = v3540;

    // 0x1415462ca: add r15, r12
    r15 = v3548;

    // 0x1415462cd: mov rax, rdi
    rax = v3412;

    // 0x1415462df: add rsi, rax
    rsi = v3580;

    // 0x1415462e2: add rsi, r15
    rsi = v3563;

    // 0x1415462e5: imul r8, qword ptr [rbp - 0x28]
    r8 = v3391;

    // 0x1415462fe: mov r12, r11
    r12 = v3496;

    // 0x14154637d: mov rax, r12
    rax = v3794;

    // 0x14154639d: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3832;

    // 0x1415463c5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2996;

    // 0x1415463e6: mov rsi, rdi
    rsi = v3412;

    // 0x1415463f0: mov rdx, rdi
    rdx = v3412;

    // 0x1415463fd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3247;

    // 0x141546405: mov rcx, rsi
    rcx = v3916;

    // 0x141546419: add r8, rcx
    r8 = v3985;

    // 0x141546435: mov r9, rcx
    r9 = v4018;

    // 0x14154643a: mov r11, rdx
    r11 = v4022;

    // 0x141546459: mov r14, r9
    r14 = v4031;

    // 0x141546532: mov r15, qword ptr [rbp - 0x40]
    r15 = v4031;

    // 0x14154653e: mov rax, qword ptr [rbp - 0x18]
    rax = v4035;

    // 0x1415465b4: mov r9, qword ptr [rbp - 0x60]
    r9 = v3037;

    // 0x1415465b8: mov rdx, r9
    rdx = v4700;

    // 0x1415465bb: xor rdx, rax
    rdx = t1;

    // 0x1415465be: imul rdx, rax
    rdx = t2;

    // 0x1415465c2: mov rcx, rdx
    rcx = v4711;

    // 0x1415465c5: shr rcx, 0x3c
    rcx = t3;

    // 0x1415465c9: mov rdi, rdx
    rdi = v4711;

    // 0x1415465cc: shr rdi, 0x20
    rdi = t4;

    // 0x1415465d0: shr rdi, cl
    rdi = t5;

    // 0x1415465dd: mov r8, r9
    r8 = v4700;

    // 0x1415465e0: mov r14, r9
    r14 = v4700;

    // 0x1415465e3: xor r8, rsi
    r8 = t6;

    // 0x1415465e6: imul r8, rsi
    r8 = t7;

    // 0x1415465ea: mov rcx, r8
    rcx = v4753;

    // 0x1415465ed: shr rcx, 0x3c
    rcx = t8;

    // 0x1415465f1: mov r9, r8
    r9 = v4753;

    // 0x1415465f4: shr r9, 0x20
    r9 = t9;

    // 0x1415465f8: shr r9, cl
    r9 = t10;

    // 0x1415465fb: xor rdi, rdx
    rdi = t11;

    // 0x1415465fe: imul rdi, rax
    rdi = t12;

    // 0x141546602: xor r9, r8
    r9 = t13;

    // 0x141546605: imul r9, rsi
    r9 = t14;

    // 0x141546609: xor r9, rdi
    r9 = t15;

    // 0x141546616: add rdx, r9
    rdx = t16;

    // 0x141546623: mov rax, r14
    rax = v4744;

    // 0x141546626: xor rax, r13
    rax = t17;

    // 0x141546629: imul rax, r13
    rax = t18;

    // 0x14154662d: mov rcx, rax
    rcx = v4832;

    // 0x141546630: shr rcx, 0x3c
    rcx = t19;

    // 0x141546634: mov rsi, rax
    rsi = v4832;

    // 0x141546637: shr rsi, 0x20
    rsi = t20;

    // 0x14154663b: shr rsi, cl
    rsi = t21;

    // 0x14154663e: xor rsi, rax
    rsi = t22;

    // 0x141546641: imul rsi, r13
    rsi = t23;

    // 0x141546645: xor rsi, rdi
    rsi = t24;

    // 0x141546652: xor r8, rsi
    r8 = t25;

    // 0x14154665f: mov rsi, r14
    rsi = v4744;

    // 0x141546662: xor rsi, rax
    rsi = t26;

    // 0x141546665: imul rsi, rax
    rsi = t27;

    // 0x141546669: mov rcx, rsi
    rcx = v4899;

    // 0x14154666c: shr rcx, 0x3c
    rcx = t28;

    // 0x141546670: mov r9, rsi
    r9 = v4899;

    // 0x141546673: shr r9, 0x20
    r9 = t29;

    // 0x141546677: shr r9, cl
    r9 = t30;

    // 0x14154667a: xor r9, rsi
    r9 = t31;

    // 0x14154667d: imul r9, rax
    r9 = t32;

    // 0x141546681: xor r9, rdi
    r9 = t33;

    // 0x14154668e: xor rcx, r9
    rcx = t34;

    // 0x141546693: or rcx, r8
    rcx = t35;

    // 0x141546696: sete al
    rax = t36;

    // 0x1415466a3: mov r8, r14
    r8 = v4744;

    // 0x1415466a6: xor r8, rsi
    r8 = t37;

    // 0x1415466a9: imul r8, rsi
    r8 = t38;

    // 0x1415466ad: mov rcx, r8
    rcx = v4982;

    // 0x1415466b0: shr rcx, 0x3c
    rcx = t39;

    // 0x1415466b4: mov r9, r8
    r9 = v4982;

    // 0x1415466b7: shr r9, 0x20
    r9 = t40;

    // 0x1415466bb: shr r9, cl
    r9 = t41;

    // 0x1415466be: xor r9, r8
    r9 = t42;

    // 0x1415466c1: imul r9, rsi
    r9 = t43;

    // 0x1415466c5: xor r9, rdi
    r9 = t44;

    // 0x1415466d7: sete sil
    rsi = t45;

    // 0x1415466db: mov r9, rsi
    r9 = v5046;

    // 0x1415466e8: mov r8, r14
    r8 = v4744;

    // 0x1415466eb: xor r8, rsi
    r8 = t46;

    // 0x1415466ee: imul r8, rsi
    r8 = t47;

    // 0x1415466f2: mov rcx, r8
    rcx = v5061;

    // 0x1415466f5: shr rcx, 0x3c
    rcx = t48;

    // 0x1415466f9: mov rdi, r8
    rdi = v5061;

    // 0x1415466fc: shr rdi, 0x20
    rdi = t49;

    // 0x141546700: shr rdi, cl
    rdi = t50;

    // 0x141546703: and r9d, eax
    r9 = t51;

    // 0x141546706: mov r10, r9
    r10 = v5091;

    // 0x14154670d: xor rdi, r8
    rdi = t52;

    // 0x141546710: imul rdi, rsi
    rdi = t53;

    // 0x14154671e: mov r8, r14
    r8 = v4744;

    // 0x141546721: xor r8, rsi
    r8 = t54;

    // 0x141546724: imul r8, rsi
    r8 = t55;

    // 0x141546728: mov rcx, r8
    rcx = v5133;

    // 0x14154672b: shr rcx, 0x3c
    rcx = t56;

    // 0x14154672f: mov rax, r8
    rax = v5133;

    // 0x141546732: shr rax, 0x20
    rax = t57;

    // 0x141546736: shr rax, cl
    rax = t58;

    // 0x141546739: xor rax, r8
    rax = t59;

    // 0x14154673c: imul rax, rsi
    rax = t60;

    // 0x141546740: xor rax, rdi
    rax = t61;

    // 0x14154674d: mov r8, r14
    r8 = v4744;

    // 0x141546750: xor r8, rsi
    r8 = t62;

    // 0x141546753: imul r8, rsi
    r8 = t63;

    // 0x141546757: mov rcx, r8
    rcx = v5191;

    // 0x14154675a: shr rcx, 0x3c
    rcx = t64;

    // 0x14154675e: mov r9, r8
    r9 = v5191;

    // 0x141546761: shr r9, 0x20
    r9 = t65;

    // 0x141546765: shr r9, cl
    r9 = t66;

    // 0x141546772: xor rcx, rax
    rcx = t67;

    // 0x141546775: mov r12, rcx
    r12 = v5222;

    // 0x14154677f: xor r9, r8
    r9 = t68;

    // 0x141546782: imul r9, rsi
    r9 = t69;

    // 0x141546786: xor r9, rdi
    r9 = t70;

    // 0x141546793: xor rsi, r9
    rsi = t71;

    // 0x14154679d: imul rdx, r10
    rdx = t72;

    // 0x1415467a1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2897;

    // 0x1415467a7: mov r11, qword ptr [rbp - 0x58]
    r11 = v2820;

    // 0x1415467b8: sub rax, rdx
    rax = t73;

    // 0x1415467c2: imul rax, rcx
    rax = v5299;

    // 0x1415467c6: mov rcx, r12
    rcx = v5229;

    // 0x1415467c9: or rcx, rsi
    rcx = t74;

    // 0x1415467cc: sete sil
    rsi = t75;

    // 0x1415467da: mov r9, r14
    r9 = v4744;

    // 0x1415467dd: xor r9, r8
    r9 = t76;

    // 0x1415467e0: imul r9, r8
    r9 = t77;

    // 0x1415467e4: mov rcx, r9
    rcx = v5346;

    // 0x1415467e7: shr rcx, 0x3c
    rcx = t78;

    // 0x1415467eb: mov r10, r9
    r10 = v5346;

    // 0x1415467ee: shr r10, 0x20
    r10 = t79;

    // 0x1415467f2: shr r10, cl
    r10 = t80;

    // 0x1415467f5: and sil, bl
    rsi = t81;

    // 0x1415467f8: xor r10, r9
    r10 = t82;

    // 0x1415467fb: imul r10, r8
    r10 = t83;

    // 0x1415467ff: xor r10, rdi
    r10 = t84;

    // 0x14154680e: xor r8, r10
    r8 = t85;

    // 0x141546818: sete cl
    rcx = t86;

    // 0x14154681b: mov r10, rcx
    r10 = v5427;

    // 0x141546828: mov r9, r14
    r9 = v4744;

    // 0x14154682b: xor r9, r8
    r9 = t87;

    // 0x14154682e: imul r9, r8
    r9 = t88;

    // 0x141546832: mov rcx, r9
    rcx = v5442;

    // 0x141546835: shr rcx, 0x3c
    rcx = t89;

    // 0x141546839: mov rbx, r9
    rbx = v5442;

    // 0x14154683c: shr rbx, 0x20
    rbx = t90;

    // 0x141546840: shr rbx, cl
    rbx = t91;

    // 0x141546843: movzx ecx, sil
    rcx = t92;

    // 0x141546847: and r10d, ecx
    r10 = t93;

    // 0x14154684e: xor rbx, r9
    rbx = t94;

    // 0x141546851: imul rbx, r8
    rbx = t95;

    // 0x141546855: xor rbx, rdi
    rbx = t96;

    // 0x14154685c: add rax, rdx
    rax = t97;

    // 0x14154685f: mov rcx, rbx
    rcx = v5505;

    // 0x141546862: sub rcx, rax
    rcx = t98;

    // 0x14154686f: add rbx, rcx
    rbx = t99;

    // 0x141546872: imul rbx, r10
    rbx = t100;

    // 0x141546876: add rbx, rax
    rbx = t101;

    // 0x141546883: mov r8, r14
    r8 = v4744;

    // 0x141546886: xor r8, rsi
    r8 = t102;

    // 0x141546889: imul r8, rsi
    r8 = t103;

    // 0x14154688d: mov rcx, r8
    rcx = v5574;

    // 0x141546890: shr rcx, 0x3c
    rcx = t104;

    // 0x141546894: mov rax, r8
    rax = v5574;

    // 0x141546897: shr rax, 0x20
    rax = t105;

    // 0x14154689b: shr rax, cl
    rax = t106;

    // 0x1415468a8: mov r10, r14
    r10 = v4744;

    // 0x1415468ab: xor r10, r9
    r10 = t107;

    // 0x1415468ae: imul r10, r9
    r10 = t108;

    // 0x1415468b2: mov rcx, r10
    rcx = v5614;

    // 0x1415468b5: shr rcx, 0x3c
    rcx = t109;

    // 0x1415468b9: mov rdx, r10
    rdx = v5614;

    // 0x1415468bc: shr rdx, 0x20
    rdx = t110;

    // 0x1415468c0: shr rdx, cl
    rdx = t111;

    // 0x1415468c3: xor rax, r8
    rax = t112;

    // 0x1415468c6: imul rax, rsi
    rax = t113;

    // 0x1415468ca: xor rdx, r10
    rdx = t114;

    // 0x1415468cd: imul rdx, r9
    rdx = t115;

    // 0x1415468d1: xor rax, rdx
    rax = t116;

    // 0x1415468de: xor rsi, rax
    rsi = t117;

    // 0x1415468eb: mov r8, r14
    r8 = v4744;

    // 0x1415468ee: xor r8, rax
    r8 = t118;

    // 0x1415468f1: imul r8, rax
    r8 = t119;

    // 0x1415468f5: mov rcx, r8
    rcx = v5692;

    // 0x1415468f8: shr rcx, 0x3c
    rcx = t120;

    // 0x1415468fc: mov r9, r8
    r9 = v5692;

    // 0x1415468ff: shr r9, 0x20
    r9 = t121;

    // 0x141546903: shr r9, cl
    r9 = t122;

    // 0x141546906: xor r9, r8
    r9 = t123;

    // 0x141546909: imul r9, rax
    r9 = t124;

    // 0x14154690d: xor r9, rdx
    r9 = t125;

    // 0x14154691a: xor rax, r9
    rax = t126;

    // 0x14154691d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2878;

    // 0x141546930: sub r12, rbx
    r12 = t127;

    // 0x14154693a: imul r12, rcx
    r12 = v5761;

    // 0x14154693e: or rax, rsi
    rax = t128;

    // 0x141546941: sete al
    rax = t129;

    // 0x14154694e: mov r9, r14
    r9 = v4744;

    // 0x141546951: xor r9, rsi
    r9 = t130;

    // 0x141546954: imul r9, rsi
    r9 = t131;

    // 0x141546958: mov rcx, r9
    rcx = v5806;

    // 0x14154695b: shr rcx, 0x3c
    rcx = t132;

    // 0x14154695f: mov r11, r9
    r11 = v5806;

    // 0x141546962: shr r11, 0x20
    r11 = t133;

    // 0x141546966: shr r11, cl
    r11 = t134;

    // 0x141546969: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4003;

    // 0x141546975: and al, dil
    rax = t135;

    // 0x141546978: xor r11, r9
    r11 = t136;

    // 0x14154697b: imul r11, rsi
    r11 = t137;

    // 0x14154697f: xor r11, rdx
    r11 = t138;

    // 0x141546994: sete cl
    rcx = t139;

    // 0x141546997: movzx eax, al
    rax = t140;

    // 0x14154699a: and ecx, eax
    rcx = t141;

    // 0x14154699c: mov r8, rcx
    r8 = v5890;

    // 0x1415469ad: mov rsi, r14
    rsi = v4744;

    // 0x1415469b0: xor rsi, rax
    rsi = t142;

    // 0x1415469b3: imul rsi, rax
    rsi = t143;

    // 0x1415469b7: mov rcx, rsi
    rcx = v5921;

    // 0x1415469ba: shr rcx, 0x3c
    rcx = t144;

    // 0x1415469be: mov rdi, rsi
    rdi = v5921;

    // 0x1415469c1: shr rdi, 0x20
    rdi = t145;

    // 0x1415469c5: shr rdi, cl
    rdi = t146;

    // 0x1415469c8: xor rdi, rsi
    rdi = t147;

    // 0x1415469cb: imul rdi, rax
    rdi = t148;

    // 0x1415469cf: xor rdi, rdx
    rdi = t149;

    // 0x1415469d6: mov rax, rdi
    rax = v5961;

    // 0x1415469d9: sub rax, rbx
    rax = t150;

    // 0x1415469dc: sub rax, r12
    rax = t151;

    // 0x1415469e9: add r10, rax
    r10 = t152;

    // 0x1415469f6: imul r9, qword ptr [rbp - 0x68]
    r9 = t153;

    // 0x1415469fb: mov rsi, r9
    rsi = v6009;

    // 0x1415469fe: xor rsi, r13
    rsi = t154;

    // 0x141546a01: imul rsi, r13
    rsi = t155;

    // 0x141546a05: mov rax, r13
    rax = v4821;

    // 0x141546a08: mov rcx, rsi
    rcx = v6022;

    // 0x141546a0b: shr rcx, 0x3c
    rcx = t156;

    // 0x141546a0f: mov r13, rsi
    r13 = v6022;

    // 0x141546a12: shr r13, 0x20
    r13 = t157;

    // 0x141546a16: shr r13, cl
    r13 = t158;

    // 0x141546a23: mov r14, r9
    r14 = v6009;

    // 0x141546a26: xor r14, r11
    r14 = t159;

    // 0x141546a29: imul r14, r11
    r14 = t160;

    // 0x141546a2d: mov rcx, r14
    rcx = v6064;

    // 0x141546a30: shr rcx, 0x3c
    rcx = t161;

    // 0x141546a34: mov r15, r14
    r15 = v6064;

    // 0x141546a37: shr r15, 0x20
    r15 = t162;

    // 0x141546a3b: shr r15, cl
    r15 = t163;

    // 0x141546a3e: xor r13, rsi
    r13 = t164;

    // 0x141546a41: imul r13, rax
    r13 = t165;

    // 0x141546a45: xor r15, r14
    r15 = t166;

    // 0x141546a48: imul r15, r11
    r15 = t167;

    // 0x141546a4c: xor r15, r13
    r15 = t168;

    // 0x141546a59: xor rsi, r15
    rsi = t169;

    // 0x141546a66: mov r15, r9
    r15 = v6009;

    // 0x141546a69: xor r15, r11
    r15 = t170;

    // 0x141546a6c: imul r15, r11
    r15 = t171;

    // 0x141546a70: mov rcx, r15
    rcx = v6142;

    // 0x141546a73: shr rcx, 0x3c
    rcx = t172;

    // 0x141546a77: mov r14, r15
    r14 = v6142;

    // 0x141546a7a: shr r14, 0x20
    r14 = t173;

    // 0x141546a7e: shr r14, cl
    r14 = t174;

    // 0x141546a81: xor r14, r15
    r14 = t175;

    // 0x141546a84: imul r14, r11
    r14 = t176;

    // 0x141546a88: xor r14, r13
    r14 = t177;

    // 0x141546a95: xor r15, r14
    r15 = t178;

    // 0x141546aa2: mov rax, r9
    rax = v6009;

    // 0x141546aa5: xor rax, r11
    rax = t179;

    // 0x141546aa8: imul rax, r11
    rax = t180;

    // 0x141546aac: mov rcx, rax
    rcx = v6209;

    // 0x141546aaf: shr rcx, 0x3c
    rcx = t181;

    // 0x141546ab3: mov r14, rax
    r14 = v6209;

    // 0x141546ab6: shr r14, 0x20
    r14 = t182;

    // 0x141546aba: shr r14, cl
    r14 = t183;

    // 0x141546abd: or r15, rsi
    r15 = t184;

    // 0x141546ac0: xor r14, rax
    r14 = t185;

    // 0x141546ac3: imul r14, r11
    r14 = t186;

    // 0x141546ac7: xor r14, r13
    r14 = t187;

    // 0x141546ad4: xor rax, r14
    rax = t188;

    // 0x141546ad7: imul r10, r8
    r10 = t189;

    // 0x141546adb: lea rsi, [r12 + r10]
    rsi = t190;

    // 0x141546adf: add rsi, rbx
    rsi = t191;

    // 0x141546ae2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3247;

    // 0x141546ae8: mov r11, qword ptr [rbp - 0x58]
    r11 = v2820;

    // 0x141546af9: sub r14, rsi
    r14 = t192;

    // 0x141546afc: add rsi, qword ptr [rbp - 0x78]
    rsi = t193;

    // 0x141546b0b: add rsi, r14
    rsi = v6309;

    // 0x141546b11: or rax, r15
    rax = t194;

    // 0x141546b14: sete r8b
    r8 = t195;

    // 0x141546b22: mov rdx, r9
    rdx = v6009;

    // 0x141546b25: xor rdx, rax
    rdx = t196;

    // 0x141546b28: imul rdx, rax
    rdx = t197;

    // 0x141546b2c: mov rcx, rdx
    rcx = v6369;

    // 0x141546b2f: shr rcx, 0x3c
    rcx = t198;

    // 0x141546b33: mov r15, rdx
    r15 = v6369;

    // 0x141546b36: shr r15, 0x20
    r15 = t199;

    // 0x141546b3a: shr r15, cl
    r15 = t200;

    // 0x141546b40: xor r15, rdx
    r15 = t201;

    // 0x141546b43: imul r15, rax
    r15 = t202;

    // 0x141546b47: xor r15, r13
    r15 = t203;

    // 0x141546b4a: sub r15, rbx
    r15 = t204;

    // 0x141546b4d: sub r15, r12
    r15 = t205;

    // 0x141546b50: sub r15, r10
    r15 = t206;

    // 0x141546b53: sub r15, r14
    r15 = v6439;

    // 0x141546b60: add r12, r15
    r12 = t207;

    // 0x141546b6b: add r12, rsi
    r12 = v6334;

    // 0x141546b71: mov r14, r11
    r14 = v6290;

    // 0x141546b7a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3065;

    // 0x141546b81: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3680;

    // 0x141546b8c: add rdx, qword ptr [rbp - 0xa8]
    rdx = v3496;

    // 0x141546b93: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x141546b9a: sub rdi, rax
    rdi = t208;

    // 0x141546b9d: mov r13, qword ptr [rbp - 0x10]
    r13 = v5476;

    // 0x141546ba1: or r13, qword ptr [rbp - 0x18]
    r13 = t209;

    // 0x141546ba5: imul rdi, r13
    rdi = t210;

    // 0x141546bb3: imul rsi, rax
    rsi = t211;

    // 0x141546bb7: add rax, rdi
    rax = t212;

    // 0x141546bba: sub rsi, rdi
    rsi = t213;

    // 0x141546bcb: sub rdx, rax
    rdx = t214;

    // 0x141546bce: mov r10, qword ptr [rbp - 0x28]
    r10 = v5769;

    // 0x141546bd2: imul rdx, r10
    rdx = v6584;

    // 0x141546bd6: sub rcx, rax
    rcx = t214;

    // 0x141546bd9: add rax, rdx
    rax = t215;

    // 0x141546bdc: sub rcx, rdx
    rcx = t216;

    // 0x141546bdf: sub rsi, rdx
    rsi = t217;

    // 0x141546be2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5890;

    // 0x141546be6: imul rcx, rdx
    rcx = t218;

    // 0x141546bea: add rax, rcx
    rax = t219;

    // 0x141546bed: sub rsi, rcx
    rsi = t220;

    // 0x141546bf0: mov r11, r8
    r11 = v6398;

    // 0x141546bf3: or r11, qword ptr [rbp - 0x30]
    r11 = v6317;

    // 0x141546bfb: add rsi, rax
    rsi = v6636;

    // 0x141546bfe: mov r15, qword ptr [rbp - 0x88]
    r15 = v5409;

    // 0x141546c05: or r15, qword ptr [rbp - 0x90]
    r15 = t221;

    // 0x141546c11: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2970;

    // 0x141546c15: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3024;

    // 0x141546c1c: sub rbx, rdi
    rbx = t222;

    // 0x141546c1f: mov r8, rdx
    r8 = v6630;

    // 0x141546c22: or r8, r10
    r8 = t223;

    // 0x141546c25: mov cl, byte ptr [rbp - 1]
    rcx = t224;

    // 0x141546c2a: or r15, qword ptr [rbp - 0x98]
    r15 = t225;

    // 0x141546c31: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x141546c3f: setne dl
    rdx = t226;

    // 0x141546c42: or dl, cl
    rdx = t226;

    // 0x141546c44: and dl, al
    rdx = t227;

    // 0x141546c46: movzx esi, dl
    rsi = t228;

    // 0x141546c49: mov r10, r8
    r10 = v6700;

    // 0x141546c4c: or r10, rsi
    r10 = t229;

    // 0x141546c4f: mov rcx, rbx
    rcx = v6690;

    // 0x141546c52: imul rcx, r10
    rcx = t230;

    // 0x141546c56: sub r9, rdi
    r9 = t231;

    // 0x141546c59: sub r9, rcx
    r9 = t232;

    // 0x141546c60: add r9, rcx
    r9 = v6778;

    // 0x141546c63: add r9, rdi
    r9 = t233;

    // 0x141546c72: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2983;

    // 0x141546c79: mov rax, rbx
    rax = v6844;

    // 0x141546c7c: and rax, 0xffffffffffffff00
    rax = t234;

    // 0x141546c86: or rdx, rax
    rdx = t235;

    // 0x141546c93: imul rax, rdx
    rax = t236;

    // 0x141546ca1: imul r9, rdx
    r9 = t237;

    // 0x141546caf: imul rdx, rbx
    rdx = t238;

    // 0x141546cb3: add rbx, r9
    rbx = t239;

    // 0x141546cb6: add rdx, r9
    rdx = t240;

    // 0x141546cb9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5091;

    // 0x141546cbd: mov r9, rdi
    r9 = v6898;

    // 0x141546cc0: imul r9, rbx
    r9 = t241;

    // 0x141546cc4: sub rdx, r9
    rdx = t242;

    // 0x141546cc7: imul rdx, r13
    rdx = t243;

    // 0x141546ccb: add rax, r9
    rax = t244;

    // 0x141546cce: sub rbx, r9
    rbx = t245;

    // 0x141546cd1: add rax, rdx
    rax = t246;

    // 0x141546cd4: sub rbx, rdx
    rbx = t247;

    // 0x141546cd7: or r8, r11
    r8 = v6700;

    // 0x141546cda: imul rbx, r8
    rbx = t248;

    // 0x141546cde: add rbx, rax
    rbx = t249;

    // 0x141546ce8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3065;

    // 0x141546cec: mov rax, r13
    rax = v6980;

    // 0x141546cef: mov r8, qword ptr [rbp - 0x60]
    r8 = v3037;

    // 0x141546cf3: or rax, r8
    rax = v6984;

    // 0x141546cf6: lea rdx, [r8 + r13]
    rdx = v6984;

    // 0x141546cfa: mov rcx, rdx
    rcx = v6993;

    // 0x141546d0a: mov r9, r13
    r9 = v6980;

    // 0x141546d10: and rcx, rax
    rcx = t250;

    // 0x141546d17: shr r8, 0x26
    r8 = t251;

    // 0x141546d1e: or ebx, r8d
    rbx = t252;

    // 0x141546d24: adc r13d, r8d
    r13 = t253;

    // 0x141546d2d: sbb r13d, ebx
    r13 = t254;

    // 0x141546d30: shl r13, 0x26
    r13 = t255;

    // 0x141546d34: or r13, rdx
    r13 = v7088;

    // 0x141546d41: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3009;

    // 0x141546d48: imul rax, rdx
    rax = t256;

    // 0x141546d4c: sub rdx, r13
    rdx = t257;

    // 0x141546d4f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5769;

    // 0x141546d53: or rsi, rbx
    rsi = t258;

    // 0x141546d56: imul rsi, rdx
    rsi = t259;

    // 0x141546d5a: sub rax, r13
    rax = t260;

    // 0x141546d5d: lea r8, [rsi + r13]
    r8 = t261;

    // 0x141546d61: sub rax, rsi
    rax = t262;

    // 0x141546d64: sub rdx, rsi
    rdx = t263;

    // 0x141546d67: mov r9, qword ptr [rbp - 0x20]
    r9 = v5890;

    // 0x141546d6b: imul rax, r9
    rax = t264;

    // 0x141546d6f: add r8, rax
    r8 = t265;

    // 0x141546d72: sub rdx, rax
    rdx = t266;

    // 0x141546d79: add rdx, r8
    rdx = v7163;

    // 0x141546d8d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3794;

    // 0x141546d98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3412;

    // 0x141546d9f: sub rdx, rcx
    rdx = v7204;

    // 0x141546da2: imul rdx, rbx
    rdx = v7212;

    // 0x141546da6: sub rax, rcx
    rax = v7206;

    // 0x141546dac: imul rax, r9
    rax = t267;

    // 0x141546db0: add rax, rdx
    rax = t268;

    // 0x141546db3: add rcx, rax
    rcx = v7244;

    // 0x141546db6: neg rax
    rax = t269;

    // 0x141546dbd: add rax, rcx
    rax = v7252;

    // 0x141546dd1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3050;

    // 0x141546dd8: imul rax, rcx
    rax = t270;

    // 0x141546ddc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3659;

    // 0x141546de3: sub rcx, rdx
    rcx = v7293;

    // 0x141546de6: imul r10, rcx
    r10 = t271;

    // 0x141546dea: sub rax, rdx
    rax = v7295;

    // 0x141546ded: add rdx, r10
    rdx = v7309;

    // 0x141546df0: sub rax, r10
    rax = t272;

    // 0x141546df3: sub rcx, r10
    rcx = t273;

    // 0x141546df6: mov r10, qword ptr [rbp - 0x30]
    r10 = v6317;

    // 0x141546dfe: add rdx, rax
    rdx = v7321;

    // 0x141546e01: sub rcx, rax
    rcx = v7337;

    // 0x141546e04: mov r11, qword ptr [rbp - 0x38]
    r11 = v6398;

    // 0x141546e0c: add rcx, rdx
    rcx = v7351;

    // 0x141546e20: add rax, qword ptr [rbp - 0x50]
    rax = t274;

    // 0x141546e24: mov r8, qword ptr [rbp - 0x10]
    r8 = v5476;

    // 0x141546e28: imul rax, r8
    rax = t275;

    // 0x141546e2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5961;

    // 0x141546e30: sub rdx, rax
    rdx = t276;

    // 0x141546e3d: add rcx, rdx
    rcx = t277;

    // 0x141546e40: imul rcx, r9
    rcx = t278;

    // 0x141546e44: add rcx, rax
    rcx = t279;

    // 0x141546e51: sub rax, rcx
    rax = t280;

    // 0x141546e54: add rcx, qword ptr [rbp - 0x78]
    rcx = t281;

    // 0x141546e62: add rdx, rcx
    rdx = t282;

    // 0x141546e69: add rdx, rax
    rdx = v7460;

    // 0x141546e7d: imul rax, rdi
    rax = t283;

    // 0x141546e8b: imul rsi, rdi
    rsi = t284;

    // 0x141546e99: add rcx, rsi
    rcx = t285;

    // 0x141546e9c: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7505;

    // 0x141546ea1: sub rsi, rcx
    rsi = t286;

    // 0x141546eae: add rdi, rsi
    rdi = t287;

    // 0x141546eb1: imul rdi, r8
    rdi = t288;

    // 0x141546eb5: sub rsi, rdi
    rsi = t289;

    // 0x141546ec2: add r8, rsi
    r8 = t290;

    // 0x141546ec5: imul r8, rbx
    r8 = v7549;

    // 0x141546ec9: sub rsi, r8
    rsi = t291;

    // 0x141546ed6: add rdx, rsi
    rdx = t292;

    // 0x141546ed9: imul rdx, r9
    rdx = t293;

    // 0x141546edd: sub rsi, rdx
    rsi = t294;

    // 0x141546eea: add r9, rsi
    r9 = t295;

    // 0x141546ef1: sub rsi, r9
    rsi = v7583;

    // 0x141546efe: add r10, rsi
    r10 = t296;

    // 0x141546f05: add rax, qword ptr [rbp - 0xf8]
    rax = t297;

    // 0x141546f0c: add rax, rcx
    rax = t298;

    // 0x141546f0f: add rax, rdi
    rax = t299;

    // 0x141546f12: add rax, r8
    rax = t300;

    // 0x141546f15: add rax, rdx
    rax = t301;

    // 0x141546f18: add rax, r9
    rax = v7659;

    // 0x141546f1b: add rax, r10
    rax = v7667;

    // 0x141546f28: add rcx, rax
    rcx = t302;

    // 0x141546f2b: add rcx, r12
    rcx = t303;

    // 0x141546f2e: mov r12, r15
    r12 = v6723;

    // 0x141546f38: pop rbp
    rbp = v2057;

    // 0x1403fd840: mov rsp, r12
    rsp = v7701;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6665;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6810;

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
    rsi = v6961;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7183;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7272;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7373;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fd850: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403afba4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400be988: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400be999: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14154601b: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14154602a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xaa;
    *(uint8_t*)0x7fff001fedbe = 0x35;
    *(uint8_t*)0x7fff001fedbd = 0xe0;
    *(uint8_t*)0x7fff001fedbc = 0xdc;
    *(uint8_t*)0x7fff001fedbb = 0xaa;
    *(uint8_t*)0x7fff001fedba = 0x27;
    *(uint8_t*)0x7fff001fedb9 = 0x8;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141546033: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14154607d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2daf1f4ac162ab2;

    // 0x141546091: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2ac1fba1259215b0;

    // 0x14154609b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x1415460a9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2ac1fba1259215af;

    // 0x1415460af: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415460b8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2878;

    // 0x1415460ce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v2970;

    // 0x1415460da: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v2983;

    // 0x1415460e9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2996;

    // 0x1415460f5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v3009;

    // 0x14154610c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v3024;

    // 0x14154611b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t423;
    *(uint8_t*)0x7fff001fedd6 = t424;
    *(uint8_t*)0x7fff001fedd5 = t425;
    *(uint8_t*)0x7fff001fedd4 = t426;
    *(uint8_t*)0x7fff001fedd3 = t427;
    *(uint8_t*)0x7fff001fedd2 = t428;
    *(uint8_t*)0x7fff001fedd1 = t429;
    *(uint64_t*)0x7fff001fedd0 = v3037;

    // 0x141546127: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t430;
    *(uint8_t*)0x7fff001fed46 = t431;
    *(uint8_t*)0x7fff001fed45 = t432;
    *(uint8_t*)0x7fff001fed44 = t433;
    *(uint8_t*)0x7fff001fed43 = t434;
    *(uint8_t*)0x7fff001fed42 = t435;
    *(uint8_t*)0x7fff001fed41 = t436;
    *(uint64_t*)0x7fff001fed40 = v3050;

    // 0x14154613c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x1415461d1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xd30159a11db14dd6;

    // 0x1415461d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3247;

    // 0x1415461f1: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x14154620f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x9f;
    *(uint8_t*)0x7fff001fedde = 0xa7;
    *(uint8_t*)0x7fff001feddd = 0x8b;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0xb7;
    *(uint8_t*)0x7fff001fedda = 0xdd;
    *(uint8_t*)0x7fff001fedd9 = 0x55;
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141546216: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3346;

    // 0x14154623f: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1415462f7: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x141546308: cmp r14, rbx
    *(bytes<0>*)<sym> = v3465;

    // 0x14154631d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3659;

    // 0x141546324: cmp r11, rbx
    *(bytes<0>*)<sym> = v3496;

    // 0x14154632a: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3680;

    // 0x141546355: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154635e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546372: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xc;
    *(uint8_t*)0x7fff001fed76 = 0x63;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0xab;
    *(uint8_t*)0x7fff001fed72 = 0xd0;
    *(uint8_t*)0x7fff001fed71 = 0x59;
    *(uint64_t*)0x7fff001fed70 = v3794;

    // 0x1415463af: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xc;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x99;
    *(uint8_t*)0x7fff001ff00c = 0x94;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0xd0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v3854;

    // 0x1415463e9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3412;

    // 0x14154640c: cmp r8, rdx
    *(bytes<0>*)<sym> = v3940;

    // 0x141546424: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4003;

    // 0x14154645c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4031;

    // 0x14154646c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4035;

    // 0x141546476: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546481: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4246;

    // 0x1415464c5: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1415464cb: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464d8: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464ed: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464fc: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154652e: mov dword ptr [rbp - 0x10], r15d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141546545: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4505;

    // 0x141546549: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154655a: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546569: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154657b: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415466d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x141546703: and r9d, eax
    *(bytes<0>*)<sym> = t438;

    // 0x141546709: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t439;
    *(uint8_t*)0x7fff001fedf6 = t440;
    *(uint8_t*)0x7fff001fedf5 = t441;
    *(uint8_t*)0x7fff001fedf4 = t442;
    *(uint8_t*)0x7fff001fedf3 = t443;
    *(uint8_t*)0x7fff001fedf2 = t444;
    *(uint8_t*)0x7fff001fedf1 = t445;
    *(uint64_t*)0x7fff001fedf0 = v5091;

    // 0x141546778: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v5222;

    // 0x141546796: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t453;
    *(uint8_t*)0x7fff001fed9e = t454;
    *(uint8_t*)0x7fff001fed9d = t455;
    *(uint8_t*)0x7fff001fed9c = t456;
    *(uint8_t*)0x7fff001fed9b = t457;
    *(uint8_t*)0x7fff001fed9a = t458;
    *(uint8_t*)0x7fff001fed99 = t459;
    *(uint64_t*)0x7fff001fed98 = v5262;

    // 0x1415467be: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5307;

    // 0x141546811: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v5409;

    // 0x141546843: movzx ecx, sil
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x141546847: and r10d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14154684a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v5476;

    // 0x141546858: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t477;
    *(uint8_t*)0x7fff001fede6 = t478;
    *(uint8_t*)0x7fff001fede5 = t479;
    *(uint8_t*)0x7fff001fede4 = t480;
    *(uint8_t*)0x7fff001fede3 = t481;
    *(uint8_t*)0x7fff001fede2 = t482;
    *(uint8_t*)0x7fff001fede1 = t483;
    *(uint64_t*)0x7fff001fede0 = v5505;

    // 0x141546936: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5769;

    // 0x141546971: mov dword ptr [rcx + r8], r15d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14154698c: cmp r11, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x141546997: movzx eax, al
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x14154699a: and ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x14154699f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v5890;

    // 0x1415469d2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v5961;

    // 0x141546b03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6317;

    // 0x141546b67: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6398;

    // 0x141546c38: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = t502;
    *(uint8_t*)0x7fff001fee46 = t503;
    *(uint8_t*)0x7fff001fee45 = t504;
    *(uint8_t*)0x7fff001fee44 = t505;
    *(uint8_t*)0x7fff001fee43 = t506;
    *(uint8_t*)0x7fff001fee42 = t507;
    *(uint8_t*)0x7fff001fee41 = t508;
    *(uint64_t*)0x7fff001fee40 = v6480;

    // 0x141546c3b: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v6665;

    // 0x141546c46: movzx esi, dl
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x141546c66: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v6810;

    // 0x141546ce1: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t525;
    *(uint8_t*)0x7fff001feece = t526;
    *(uint8_t*)0x7fff001feecd = t527;
    *(uint8_t*)0x7fff001feecc = t528;
    *(uint8_t*)0x7fff001feecb = t529;
    *(uint8_t*)0x7fff001feeca = t530;
    *(uint8_t*)0x7fff001feec9 = t531;
    *(uint64_t*)0x7fff001feec8 = v6961;

    // 0x141546d1e: or ebx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141546d21: cmp rcx, r9
    *(bytes<0>*)<sym> = v7016;

    // 0x141546d24: adc r13d, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x141546d2a: cmp rcx, rdx
    *(bytes<0>*)<sym> = v7016;

    // 0x141546d2d: sbb r13d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x141546d7c: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v7183;

    // 0x141546dc0: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v7272;

    // 0x141546e0f: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v7373;

    // 0x141546e6c: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v7472;

    // 0x1403fd843: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd848;

    // 0x1403fd850: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd854;

    // 0xc639994abd05907: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t563;
    *(uint8_t*)0xc639994abd05907 = t563;

    // 0xc639994abd05909: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t564;
    *(uint8_t*)0xc639994abd05907 = t564;

    // 0xc639994abd0590b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t565;
    *(uint8_t*)0xc639994abd05907 = t565;

    // 0xc639994abd0590d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t566;
    *(uint8_t*)0xc639994abd05907 = t566;

    // 0xc639994abd0590f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t567;
    *(uint8_t*)0xc639994abd05907 = t567;

    // 0xc639994abd05911: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t568;
    *(uint8_t*)0xc639994abd05907 = t568;

    // 0xc639994abd05913: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t569;
    *(uint8_t*)0xc639994abd05907 = t569;

    // 0xc639994abd05915: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t570;
    *(uint8_t*)0xc639994abd05907 = t570;

    // 0xc639994abd05917: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t571;
    *(uint8_t*)0xc639994abd05907 = t571;

    // 0xc639994abd05919: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t572;
    *(uint8_t*)0xc639994abd05907 = t572;

    // 0xc639994abd0591b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t573;
    *(uint8_t*)0xc639994abd05907 = t573;

    // 0xc639994abd0591d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t574;
    *(uint8_t*)0xc639994abd05907 = t574;

    // 0xc639994abd0591f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t575;
    *(uint8_t*)0xc639994abd05907 = t575;

    // 0xc639994abd05921: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t576;
    *(uint8_t*)0xc639994abd05907 = t576;

    // 0xc639994abd05923: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t577;
    *(uint8_t*)0xc639994abd05907 = t577;

    // 0xc639994abd05925: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t578;
    *(uint8_t*)0xc639994abd05907 = t578;

    // 0xc639994abd05927: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t579;
    *(uint8_t*)0xc639994abd05907 = t579;

    // 0xc639994abd05929: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t580;
    *(uint8_t*)0xc639994abd05907 = t580;

    // 0xc639994abd0592b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t581;
    *(uint8_t*)0xc639994abd05907 = t581;

    // 0xc639994abd0592d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t582;
    *(uint8_t*)0xc639994abd05907 = t582;

    // 0xc639994abd0592f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t583;
    *(uint8_t*)0xc639994abd05907 = t583;

    // 0xc639994abd05931: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t584;
    *(uint8_t*)0xc639994abd05907 = t584;

    // 0xc639994abd05933: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t585;
    *(uint8_t*)0xc639994abd05907 = t585;

    // 0xc639994abd05935: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t586;
    *(uint8_t*)0xc639994abd05907 = t586;

    // 0xc639994abd05937: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t587;
    *(uint8_t*)0xc639994abd05907 = t587;

    // 0xc639994abd05939: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t588;
    *(uint8_t*)0xc639994abd05907 = t588;

    // 0xc639994abd0593b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t589;
    *(uint8_t*)0xc639994abd05907 = t589;

    // 0xc639994abd0593d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t590;
    *(uint8_t*)0xc639994abd05907 = t590;

    // 0xc639994abd0593f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t591;
    *(uint8_t*)0xc639994abd05907 = t591;

    // 0xc639994abd05941: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t592;
    *(uint8_t*)0xc639994abd05907 = t592;

    // 0xc639994abd05943: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t593;
    *(uint8_t*)0xc639994abd05907 = t593;

    // 0xc639994abd05945: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t594;
    *(uint8_t*)0xc639994abd05907 = t594;

    // 0xc639994abd05947: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t595;
    *(uint8_t*)0xc639994abd05907 = t595;

    // 0xc639994abd05949: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t596;
    *(uint8_t*)0xc639994abd05907 = t596;

    // 0xc639994abd0594b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t597;
    *(uint8_t*)0xc639994abd05907 = t597;

    // 0xc639994abd0594d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t598;
    *(uint8_t*)0xc639994abd05907 = t598;

    // 0xc639994abd0594f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t599;
    *(uint8_t*)0xc639994abd05907 = t599;

    // 0xc639994abd05951: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t600;
    *(uint8_t*)0xc639994abd05907 = t600;

    // 0xc639994abd05953: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t601;
    *(uint8_t*)0xc639994abd05907 = t601;

    // 0xc639994abd05955: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t602;
    *(uint8_t*)0xc639994abd05907 = t602;

    // 0xc639994abd05957: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t603;
    *(uint8_t*)0xc639994abd05907 = t603;

    // 0xc639994abd05959: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t604;
    *(uint8_t*)0xc639994abd05907 = t604;

    // 0xc639994abd0595b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t605;
    *(uint8_t*)0xc639994abd05907 = t605;
```
