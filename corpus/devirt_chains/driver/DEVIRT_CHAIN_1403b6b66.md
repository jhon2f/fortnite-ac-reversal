# Devirtualized pseudocode — chain driver_1403b6b66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6b66` |
| seed | `0x91ee1fef5c9b264b` |
| insns_emulated | `3480` |
| expected_insns | `1023` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2587e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 5883 |
| stmts after lifting | 2261 |
| constant-only writes before fold | 1116 |
| constant-only writes after fold  | 1116 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.03 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25880
```

## CSE common sub-expressions

```
    t1 = (v4611 ^ v4607)
    t2 = (v4613 * v4607)
    t3 = (v4624 >> 0x3c)
    t4 = (v4633 >> 0x20)
    t5 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
    t6 = (v4642 ^ v4620)
    t7 = (v4663 * v4607)
    t8 = (v4676 ^ v4674)
    t9 = (v4678 * v4674)
   t10 = (v4689 >> 0x3c)
   t11 = (v4698 >> 0x20)
   t12 = (v4700 >> (zext<64>(extract<7:0>(v4691)) & 0x3f))
   t13 = (v4707 ^ v4685)
   t14 = (v4714 * v4674)
   t15 = (v4721 ^ v4670)
   t16 = (v4734 ^ v4732)
   t17 = (v4736 * v4732)
   t18 = (v4747 >> 0x3c)
   t19 = (v4756 >> 0x20)
   t20 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t21 = (v4772 + v4725)
   t22 = (v4765 ^ v4743)
   t23 = (v4782 * v4732)
   t24 = (v4789 ^ v4670)
   t25 = (v4802 ^ v4800)
   t26 = (v4804 * v4800)
   t27 = (v4815 >> 0x3c)
   t28 = (v4824 >> 0x20)
   t29 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t30 = (v4840 ^ v4793)
   t31 = (v4833 ^ v4811)
   t32 = (v4849 * v4800)
   t33 = (v4856 ^ v4670)
   t34 = (v4867 ^ v4860)
   t35 = (v4869 | v4842)
   t36 = concat(0x0, ((v4896 == 1) ? 0x1 : 0x0))
   t37 = (v4902 ^ v4900)
   t38 = (v4904 * v4900)
   t39 = (v4915 >> 0x3c)
   t40 = (v4924 >> 0x20)
   t41 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t42 = (v4933 ^ v4911)
   t43 = (v4940 * v4900)
   t44 = (v4947 ^ v4670)
   t45 = concat(0x0, ((v4973 == 1) ? 0x1 : 0x0))
   t46 = (v5013 ^ v5009)
   t47 = (v5015 * v5009)
   t48 = (v5026 >> 0x3c)
   t49 = (v5035 >> 0x20)
   t50 = (v5037 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
   t51 = zext<?>(v5064)
   t52 = (v5044 ^ v5022)
   t53 = (v5072 * v5009)
   t54 = (v5085 ^ v5083)
   t55 = (v5089 * v5083)
   t56 = (v5100 >> 0x3c)
   t57 = (v5109 >> 0x20)
   t58 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t59 = (v5118 ^ v5096)
   t60 = (v5125 * v5083)
   t61 = (v5132 ^ v5079)
   t62 = (v5011 ^ v5143)
   t63 = (v5145 * v5143)
   t64 = (v5156 >> 0x3c)
   t65 = (v5165 >> 0x20)
   t66 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
   t67 = (v5181 ^ v5136)
   t68 = (v5174 ^ v5152)
   t69 = (v5203 * v5143)
   t70 = (v5210 ^ v5079)
   t71 = (v5223 ^ v5221)
   t72 = (v5225 * v5221)
   t73 = (v5236 >> 0x3c)
   t74 = (v5245 >> 0x20)
   t75 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t76 = (v5261 ^ v5214)
   t77 = (v5254 ^ v5232)
   t78 = (v5283 * v5221)
   t79 = (v5290 ^ v5079)
   t80 = (v5301 ^ v5294)
   t81 = (v4774 * v5065)
   t82 = (v5377 - v5323)
   t83 = (v5391 | v5190)
   t84 = (v5393 | v5310)
   t85 = concat(0x0, ((v5412 == 1) ? 0x1 : 0x0))
   t86 = (v5087 ^ v5418)
   t87 = (v5420 * v5418)
   t88 = (v5431 >> 0x3c)
   t89 = (v5440 >> 0x20)
   t90 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t91 = zext<?>(v5456)
   t92 = (v5449 ^ v5427)
   t93 = (v5475 * v5418)
   t94 = (v5482 ^ v5079)
   t95 = (v5387 + v5323)
   t96 = (v5486 - v5493)
   t97 = (v5509 + v5501)
   t98 = (v5511 * v5457)
   t99 = (v5519 + v5493)
  t100 = (v5542 - v5523)
  t101 = (v5569 - v5523)
  t102 = (v5591 ^ v5587)
  t103 = (v5593 * v5587)
  t104 = (v5604 >> 0x3c)
  t105 = (v5613 >> 0x20)
  t106 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
  t107 = (v5622 ^ v5600)
  t108 = (v5638 ^ v5636)
  t109 = (v5640 * v5636)
  t110 = (v5651 >> 0x3c)
  t111 = (v5660 >> 0x20)
  t112 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t113 = (v5629 * v5587)
  t114 = (v5669 ^ v5647)
  t115 = (v5680 * v5636)
  t116 = (v5676 ^ v5687)
  t117 = (v5700 ^ v5698)
  t118 = (v5702 * v5698)
  t119 = (v5713 >> 0x3c)
  t120 = (v5722 >> 0x20)
  t121 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t122 = (v5738 ^ v5691)
  t123 = (v5731 ^ v5709)
  t124 = (v5747 * v5698)
  t125 = (v5754 ^ v5687)
  t126 = (v5765 ^ v5758)
  t127 = (v5767 | v5740)
  t128 = (v5783 ^ v5781)
  t129 = (v5785 * v5781)
  t130 = (v5796 >> 0x3c)
  t131 = (v5805 >> 0x20)
  t132 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t133 = (v5814 ^ v5792)
  t134 = (v5821 * v5781)
  t135 = (v5828 ^ v5687)
  t136 = (v5839 ^ v5832)
  t137 = (v5841 | v5774)
  t138 = concat(0x0, ((v5879 == 1) ? 0x1 : 0x0))
  t139 = (v5907 ^ v5905)
  t140 = (v5909 * v5905)
  t141 = (v5920 >> 0x3c)
  t142 = (v5929 >> 0x20)
  t143 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
  t144 = (v5938 ^ v5916)
  t145 = (v5945 * v5905)
  t146 = (v5952 ^ v5687)
  t147 = (v5956 - v5523)
  t148 = (v5987 + v5979)
  t149 = (v5523 + v2792)
  t150 = (v6021 + v6013)
  t151 = (v6064 * v5327)
  t152 = (v6113 | v5359)
  t153 = -(v6083)
  t154 = (v6130 * v6115)
  t155 = (v6083 + v6138)
  t156 = (v6122 - v6138)
  t157 = zext<?>(v6171)
  t158 = zext<?>(v6174)
  t159 = (v6172 + v6175)
  t160 = zext<?>(v6185)
  t161 = zext<?>(v6188)
  t162 = (v6189 + v6189)
  t163 = (v6204 - v6196)
  t164 = zext<?>(v6214)
  t165 = zext<?>(v6217)
  t166 = zext<?>(v6227)
  t167 = (v6206 + v6218)
  t168 = (v6237 - v6228)
  t169 = (v6263 & v6261)
  t170 = concat(0x0, (((~(v6281) & ~(v6285)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6297)
  t172 = zext<?>(v6327)
  t173 = (v6239 & v6261)
  t174 = zext<?>(v6351)
  t175 = (v6352 << 0x24)
  t176 = (v6360 | v6336)
  t177 = (v6374 - v6153)
  t178 = (v6161 + v6367)
  t179 = (v6448 - v6450)
  t180 = (v6452 * v6115)
  t181 = -(v6450)
  t182 = (v6468 - v6460)
  t183 = (v6450 + v6488)
  t184 = -(v6488)
  t185 = concat(extract<63:8>(v6460), 0x1)
  t186 = concat(extract<63:8>(v5589), 0xa8)
  t187 = concat(extract<63:8>(v6460), 0xa9)
  t188 = (v6588 - v6367)
  t189 = (v6598 + v6367)
  t190 = (v6621 | v5183)
  t191 = concat(extract<63:8>(v6602), 0x0)
  t192 = (v6623 | v5263)
  t193 = concat(extract<63:8>(v6367), ((v6656 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6367), (((v6656 == 0) ? 0x1 : 0x0) & 0xa8))
  t195 = zext<?>(v6707)
  t196 = (v6634 * v6723)
  t197 = (v6759 & v6755)
  t198 = (v6673 & v6755)
  t199 = (v6782 >> 0x21)
  t200 = zext<?>(v6793)
  t201 = zext<?>(v6809)
  t202 = zext<?>(v6833)
  t203 = (v6834 << 0x21)
  t204 = (v6856 - v6849)
  t205 = (v6858 * v6723)
  t206 = (v6866 + v6849)
  t207 = (v6935 | v6933)
  t208 = (v7067 | v5359)
  t209 = (v7069 | v5457)
  t210 = (v7090 * v7083)
  t211 = (v7096 + v7092)
  t212 = (v7098 * v2994)
  t213 = (v6206 & v7110)
  t214 = (v7119 << 0x24)
  t215 = (v7112 | v7121)
  t216 = (v7135 - v7128)
  t217 = (v7145 + v7128)
  t218 = (v7543 & 0xffffffffffffff00)
  t219 = (v7568 * v7552)
  t220 = (v7574 * v7552)
  t221 = (v7582 + v7576)
  t222 = (v7576 + v7541)
  t223 = (v7618 * v7083)
  t224 = (v7626 + v7610)
  t225 = zext<?>(v7651)
  t226 = (v7659 * v7670)
  t227 = (v7738 * v7740)
  t228 = (v7746 * v7740)
  t229 = (v7752 + v7748)
  t230 = (v7748 - v7762)
  t231 = (v7774 + v7766)
  t232 = (v7776 * v5457)
  t233 = (v7766 - v7784)
  t234 = (v7796 + v7788)
  t235 = (v7818 + v7810)
  t236 = (v7840 + v7832)
  t237 = (v7742 + v2831)
  t238 = (v7854 + v7762)
  t239 = (v7862 + v7784)
  t240 = (v7894 + v7430)
  t241 = (v7910 + v7902)
  t242 = (v8086 * v8084)
  t243 = (v8092 >> 0x20)
  t244 = (v8101 >> 0x3c)
  t245 = (v8094 >> (zext<64>(extract<7:0>(v8103)) & 0x3f))
  t246 = (v8110 ^ v8088)
  t247 = (v8119 * v8084)
  t248 = (v8126 ^ v8080)
  t249 = (v8082 << 0x30)
  t250 = (v8137 | v7976)
  t251 = (v8151 * v8130)
  t252 = -(v8153)
  t253 = (v8169 * v8130)
  t254 = (v8175 ^ v8080)
  t255 = (v8177 ^ v8171)
  t256 = (v8191 * v8130)
  t257 = (v8197 - v8193)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2056)
  t287 = extract<55:48>(v2056)
  t288 = extract<47:40>(v2056)
  t289 = extract<39:32>(v2056)
  t290 = extract<31:24>(v2056)
  t291 = extract<23:16>(v2056)
  t292 = extract<15:8>(v2056)
  t293 = extract<63:56>(v2051)
  t294 = extract<55:48>(v2051)
  t295 = extract<47:40>(v2051)
  t296 = extract<39:32>(v2051)
  t297 = extract<31:24>(v2051)
  t298 = extract<23:16>(v2051)
  t299 = extract<15:8>(v2051)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2055)
  t308 = extract<55:48>(v2055)
  t309 = extract<47:40>(v2055)
  t310 = extract<39:32>(v2055)
  t311 = extract<31:24>(v2055)
  t312 = extract<23:16>(v2055)
  t313 = extract<15:8>(v2055)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2403)
  t322 = extract<55:48>(v2403)
  t323 = extract<47:40>(v2403)
  t324 = extract<39:32>(v2403)
  t325 = extract<31:24>(v2403)
  t326 = extract<23:16>(v2403)
  t327 = extract<15:8>(v2403)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2049)
  t336 = extract<55:48>(v2049)
  t337 = extract<47:40>(v2049)
  t338 = extract<39:32>(v2049)
  t339 = extract<31:24>(v2049)
  t340 = extract<23:16>(v2049)
  t341 = extract<15:8>(v2049)
  t342 = extract<63:56>(v2805)
  t343 = extract<55:48>(v2805)
  t344 = extract<47:40>(v2805)
  t345 = extract<39:32>(v2805)
  t346 = extract<31:24>(v2805)
  t347 = extract<23:16>(v2805)
  t348 = extract<15:8>(v2805)
  t349 = extract<63:56>(v2818)
  t350 = extract<55:48>(v2818)
  t351 = extract<47:40>(v2818)
  t352 = extract<39:32>(v2818)
  t353 = extract<31:24>(v2818)
  t354 = extract<23:16>(v2818)
  t355 = extract<15:8>(v2818)
  t356 = extract<63:56>(v2909)
  t357 = extract<55:48>(v2909)
  t358 = extract<47:40>(v2909)
  t359 = extract<39:32>(v2909)
  t360 = extract<31:24>(v2909)
  t361 = extract<23:16>(v2909)
  t362 = extract<15:8>(v2909)
  t363 = extract<63:56>(v2942)
  t364 = extract<55:48>(v2942)
  t365 = extract<47:40>(v2942)
  t366 = extract<39:32>(v2942)
  t367 = extract<31:24>(v2942)
  t368 = extract<23:16>(v2942)
  t369 = extract<15:8>(v2942)
  t370 = extract<63:56>(v2968)
  t371 = extract<55:48>(v2968)
  t372 = extract<47:40>(v2968)
  t373 = extract<39:32>(v2968)
  t374 = extract<31:24>(v2968)
  t375 = extract<23:16>(v2968)
  t376 = extract<15:8>(v2968)
  t377 = extract<63:56>(v2994)
  t378 = extract<55:48>(v2994)
  t379 = extract<47:40>(v2994)
  t380 = extract<39:32>(v2994)
  t381 = extract<31:24>(v2994)
  t382 = extract<23:16>(v2994)
  t383 = extract<15:8>(v2994)
  t384 = extract<63:56>(v3007)
  t385 = extract<55:48>(v3007)
  t386 = extract<47:40>(v3007)
  t387 = extract<39:32>(v3007)
  t388 = extract<31:24>(v3007)
  t389 = extract<23:16>(v3007)
  t390 = extract<15:8>(v3007)
  t391 = extract<63:56>(v3020)
  t392 = extract<55:48>(v3020)
  t393 = extract<47:40>(v3020)
  t394 = extract<39:32>(v3020)
  t395 = extract<31:24>(v3020)
  t396 = extract<23:16>(v3020)
  t397 = extract<15:8>(v3020)
  t398 = extract<63:56>(v3033)
  t399 = extract<55:48>(v3033)
  t400 = extract<47:40>(v3033)
  t401 = extract<39:32>(v3033)
  t402 = extract<31:24>(v3033)
  t403 = extract<23:16>(v3033)
  t404 = extract<15:8>(v3033)
  t405 = (v4951 - v4958)
  t406 = (extract<31:0>(v5007) & extract<31:0>(v4898))
  t407 = extract<63:56>(v5183)
  t408 = extract<55:48>(v5183)
  t409 = extract<47:40>(v5183)
  t410 = extract<39:32>(v5183)
  t411 = extract<31:24>(v5183)
  t412 = extract<23:16>(v5183)
  t413 = extract<15:8>(v5183)
  t414 = extract<63:56>(v5263)
  t415 = extract<55:48>(v5263)
  t416 = extract<47:40>(v5263)
  t417 = extract<39:32>(v5263)
  t418 = extract<31:24>(v5263)
  t419 = extract<23:16>(v5263)
  t420 = extract<15:8>(v5263)
  t421 = extract<63:56>(v5303)
  t422 = extract<55:48>(v5303)
  t423 = extract<47:40>(v5303)
  t424 = extract<39:32>(v5303)
  t425 = extract<31:24>(v5303)
  t426 = extract<23:16>(v5303)
  t427 = extract<15:8>(v5303)
  t428 = extract<63:56>(v5065)
  t429 = extract<55:48>(v5065)
  t430 = extract<47:40>(v5065)
  t431 = extract<39:32>(v5065)
  t432 = extract<31:24>(v5064)
  t433 = extract<23:16>(v5064)
  t434 = extract<15:8>(v5064)
  t435 = (extract<31:0>(v5416) & 0x1)
  t436 = extract<63:56>(v5457)
  t437 = extract<55:48>(v5457)
  t438 = extract<47:40>(v5457)
  t439 = extract<39:32>(v5457)
  t440 = extract<31:24>(v5456)
  t441 = extract<23:16>(v5456)
  t442 = extract<15:8>(v5456)
  t443 = extract<63:56>(v6035)
  t444 = extract<55:48>(v6035)
  t445 = extract<47:40>(v6035)
  t446 = extract<39:32>(v6035)
  t447 = extract<31:24>(v6035)
  t448 = extract<23:16>(v6035)
  t449 = extract<15:8>(v6035)
  t450 = extract<63:56>(v6064)
  t451 = extract<55:48>(v6064)
  t452 = extract<47:40>(v6064)
  t453 = extract<39:32>(v6064)
  t454 = extract<31:24>(v6064)
  t455 = extract<23:16>(v6064)
  t456 = extract<15:8>(v6064)
  t457 = extract<63:56>(v6115)
  t458 = extract<55:48>(v6115)
  t459 = extract<47:40>(v6115)
  t460 = extract<39:32>(v6115)
  t461 = extract<31:24>(v6115)
  t462 = extract<23:16>(v6115)
  t463 = extract<15:8>(v6115)
  t464 = extract<31:0>(v6169)
  t465 = extract<31:0>(v5589)
  t466 = (v6185 & extract<31:0>(v6169))
  t467 = (v6214 << 0x10)
  t468 = (v6217 & extract<31:0>(v6206))
  t469 = (v6175 - v6177)
  t470 = (v6177 - v6206)
  t471 = (extract<31:0>(v6287) - zext<?>(v6291))
  t472 = extract<63:56>(v6298)
  t473 = extract<55:48>(v6298)
  t474 = extract<47:40>(v6298)
  t475 = extract<39:32>(v6298)
  t476 = extract<31:24>(v6297)
  t477 = extract<23:16>(v6297)
  t478 = extract<15:8>(v6297)
  t479 = (v6235 - v6218)
  t480 = (v6297 + zext<?>(v6319))
  t481 = (v6265 - v6336)
  t482 = (v6327 - zext<?>(v6345))
  t483 = extract<63:56>(v6429)
  t484 = extract<55:48>(v6429)
  t485 = extract<47:40>(v6429)
  t486 = extract<39:32>(v6429)
  t487 = extract<31:24>(v6429)
  t488 = extract<23:16>(v6429)
  t489 = extract<15:8>(v6429)
  t490 = extract<63:56>(v6602)
  t491 = extract<55:48>(v6602)
  t492 = extract<47:40>(v6602)
  t493 = extract<39:32>(v6602)
  t494 = extract<31:24>(v6602)
  t495 = extract<23:16>(v6602)
  t496 = extract<15:8>(v6602)
  t497 = (((v6656 == 0) ? 0x1 : 0x0) & 0xa8)
  t498 = zext<?>(v6706)
  t499 = extract<63:56>(v6708)
  t500 = extract<55:48>(v6708)
  t501 = extract<47:40>(v6708)
  t502 = extract<39:32>(v6708)
  t503 = extract<31:24>(v6707)
  t504 = extract<23:16>(v6707)
  t505 = extract<15:8>(v6707)
  t506 = extract<63:56>(v6734)
  t507 = extract<55:48>(v6734)
  t508 = extract<47:40>(v6734)
  t509 = extract<39:32>(v6734)
  t510 = extract<31:24>(v6734)
  t511 = extract<23:16>(v6734)
  t512 = extract<15:8>(v6734)
  t513 = extract<31:0>(v6784)
  t514 = (v6768 - v6761)
  t515 = (extract<31:0>(v6784) + zext<?>(v6803))
  t516 = (v6809 - (v6793 + zext<?>(v6827)))
  t517 = extract<63:56>(v6870)
  t518 = extract<55:48>(v6870)
  t519 = extract<47:40>(v6870)
  t520 = extract<39:32>(v6870)
  t521 = extract<31:24>(v6870)
  t522 = extract<23:16>(v6870)
  t523 = extract<15:8>(v6870)
  t524 = extract<63:56>(v7430)
  t525 = extract<55:48>(v7430)
  t526 = extract<47:40>(v7430)
  t527 = extract<39:32>(v7430)
  t528 = extract<31:24>(v7430)
  t529 = extract<23:16>(v7430)
  t530 = extract<15:8>(v7430)
  t531 = extract<63:56>(v7443)
  t532 = extract<55:48>(v7443)
  t533 = extract<47:40>(v7443)
  t534 = extract<39:32>(v7443)
  t535 = extract<31:24>(v7443)
  t536 = extract<23:16>(v7443)
  t537 = extract<15:8>(v7443)
  t538 = extract<63:56>(v6516)
  t539 = extract<55:48>(v6516)
  t540 = extract<47:40>(v6516)
  t541 = extract<39:32>(v6516)
  t542 = extract<31:24>(v6516)
  t543 = extract<23:16>(v6516)
  t544 = extract<15:8>(v6516)
  t545 = extract<63:56>(v7467)
  t546 = extract<55:48>(v7467)
  t547 = extract<47:40>(v7467)
  t548 = extract<39:32>(v7467)
  t549 = extract<31:24>(v7467)
  t550 = extract<23:16>(v7467)
  t551 = extract<15:8>(v7467)
  t552 = extract<63:56>(v7480)
  t553 = extract<55:48>(v7480)
  t554 = extract<47:40>(v7480)
  t555 = extract<39:32>(v7480)
  t556 = extract<31:24>(v7480)
  t557 = extract<23:16>(v7480)
  t558 = extract<15:8>(v7480)
  t559 = extract<63:56>(v7493)
  t560 = extract<55:48>(v7493)
  t561 = extract<47:40>(v7493)
  t562 = extract<39:32>(v7493)
  t563 = extract<31:24>(v7493)
  t564 = extract<23:16>(v7493)
  t565 = extract<15:8>(v7493)
  t566 = extract<63:56>(v7106)
  t567 = extract<55:48>(v7106)
  t568 = extract<47:40>(v7106)
  t569 = extract<39:32>(v7106)
  t570 = extract<31:24>(v7106)
  t571 = extract<23:16>(v7106)
  t572 = extract<15:8>(v7106)
  t573 = extract<63:56>(v7149)
  t574 = extract<55:48>(v7149)
  t575 = extract<47:40>(v7149)
  t576 = extract<39:32>(v7149)
  t577 = extract<31:24>(v7149)
  t578 = extract<23:16>(v7149)
  t579 = extract<15:8>(v7149)
  t580 = extract<63:56>(v7630)
  t581 = extract<55:48>(v7630)
  t582 = extract<47:40>(v7630)
  t583 = extract<39:32>(v7630)
  t584 = extract<31:24>(v7630)
  t585 = extract<23:16>(v7630)
  t586 = extract<15:8>(v7630)
  t587 = (0xa9 & concat(v6715, v6716, v6717, v6718))
  t588 = extract<63:56>(v7682)
  t589 = extract<55:48>(v7682)
  t590 = extract<47:40>(v7682)
  t591 = extract<39:32>(v7682)
  t592 = extract<31:24>(v7682)
  t593 = extract<23:16>(v7682)
  t594 = extract<15:8>(v7682)
  t595 = extract<63:56>(v7958)
  t596 = extract<55:48>(v7958)
  t597 = extract<47:40>(v7958)
  t598 = extract<39:32>(v7958)
  t599 = extract<31:24>(v7958)
  t600 = extract<23:16>(v7958)
  t601 = extract<15:8>(v7958)
  t602 = extract<63:56>(v7966)
  t603 = extract<55:48>(v7966)
  t604 = extract<47:40>(v7966)
  t605 = extract<39:32>(v7966)
  t606 = extract<31:24>(v7966)
  t607 = extract<23:16>(v7966)
  t608 = extract<15:8>(v7966)
  t609 = extract<63:56>(v7998)
  t610 = extract<55:48>(v7998)
  t611 = extract<47:40>(v7998)
  t612 = extract<39:32>(v7998)
  t613 = extract<31:24>(v7998)
  t614 = extract<23:16>(v7998)
  t615 = extract<15:8>(v7998)
  t616 = extract<63:56>(v7996)
  t617 = extract<55:48>(v7996)
  t618 = extract<47:40>(v7996)
  t619 = extract<39:32>(v7996)
  t620 = extract<31:24>(v7996)
  t621 = extract<23:16>(v7996)
  t622 = extract<15:8>(v7996)
  t623 = extract<7:0>(v8144)
  t624 = (0x2 * extract<7:0>(v8144))
  t625 = (0x3 * extract<7:0>(v8144))
  t626 = (0x4 * extract<7:0>(v8144))
  t627 = (0x5 * extract<7:0>(v8144))
  t628 = (0x6 * extract<7:0>(v8144))
  t629 = (0x7 * extract<7:0>(v8144))
  t630 = (0x8 * extract<7:0>(v8144))
  t631 = (0x9 * extract<7:0>(v8144))
  t632 = (0xa * extract<7:0>(v8144))
  t633 = (0xb * extract<7:0>(v8144))
  t634 = (0xc * extract<7:0>(v8144))
  t635 = (0xd * extract<7:0>(v8144))
  t636 = (0xe * extract<7:0>(v8144))
  t637 = (0xf * extract<7:0>(v8144))
  t638 = (0x10 * extract<7:0>(v8144))
  t639 = (0x11 * extract<7:0>(v8144))
  t640 = (0x12 * extract<7:0>(v8144))
  t641 = (0x13 * extract<7:0>(v8144))
  t642 = (0x14 * extract<7:0>(v8144))
  t643 = (0x15 * extract<7:0>(v8144))
  t644 = (0x16 * extract<7:0>(v8144))
  t645 = (0x17 * extract<7:0>(v8144))
  t646 = (0x18 * extract<7:0>(v8144))
  t647 = (0x19 * extract<7:0>(v8144))
  t648 = (0x1a * extract<7:0>(v8144))
  t649 = (0x1b * extract<7:0>(v8144))
  t650 = (0x1c * extract<7:0>(v8144))
  t651 = (0x1d * extract<7:0>(v8144))
  t652 = (0x1e * extract<7:0>(v8144))
  t653 = (0x1f * extract<7:0>(v8144))
  t654 = (0x20 * extract<7:0>(v8144))
  t655 = (0x21 * extract<7:0>(v8144))
  t656 = (0x22 * extract<7:0>(v8144))
  t657 = (0x23 * extract<7:0>(v8144))
  t658 = (0x24 * extract<7:0>(v8144))
  t659 = (0x25 * extract<7:0>(v8144))
  t660 = (0x26 * extract<7:0>(v8144))
  t661 = (0x27 * extract<7:0>(v8144))
  t662 = (0x28 * extract<7:0>(v8144))
  t663 = (0x29 * extract<7:0>(v8144))
  t664 = (0x2a * extract<7:0>(v8144))
  t665 = (0x2b * extract<7:0>(v8144))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14130cfea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b00de0: mov rbp, rsp
    rbp = v2770;

    // 0x141b00dea: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b00df5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b00dfe: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b00e07: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141b00e0f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b00e48: mov rdi, rsi
    rdi = v2875;

    // 0x141b00e55: mov rax, rdx
    rax = v2881;

    // 0x141b00e68: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b00e71: imul rsi, rdi
    rsi = v2901;

    // 0x141b00e7b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141b00e87: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141b00e93: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141b00e9f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b00eae: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141b00ebd: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141b00ecc: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141b00edb: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141b00f01: mov r9, rax
    r9 = v3048;

    // 0x141b00f04: xor r9, rsi
    r9 = v3050;

    // 0x141b00f0b: mov rcx, r9
    rcx = v3061;

    // 0x141b00f12: mov r8, r9
    r8 = v3061;

    // 0x141b00f2d: mov r10, rax
    r10 = v3048;

    // 0x141b00f30: xor r10, r9
    r10 = v3101;

    // 0x141b00f37: mov rcx, r10
    rcx = v3112;

    // 0x141b00f3e: mov rsi, r10
    rsi = v3112;

    // 0x141b00f5c: mov r10, rax
    r10 = v3048;

    // 0x141b00f5f: xor r10, r9
    r10 = v3159;

    // 0x141b00f66: mov rcx, r10
    rcx = v3170;

    // 0x141b00f6d: mov r11, r10
    r11 = v3170;

    // 0x141b00fa8: mov r9, rax
    r9 = v3048;

    // 0x141b00fab: xor r9, r8
    r9 = v3242;

    // 0x141b00fb2: mov rcx, r9
    rcx = v3253;

    // 0x141b00fb9: mov r11, r9
    r11 = v3253;

    // 0x141b00fe4: mov r9, rbx
    r9 = v2833;

    // 0x141b0108d: sub rsi, r10
    rsi = v3531;

    // 0x141b01090: mov rbx, rdi
    rbx = v2877;

    // 0x141b01097: imul rsi, rdi
    rsi = v3543;

    // 0x141b010a5: mov rdi, r9
    rdi = v3311;

    // 0x141b010c5: add r10, r8
    r10 = v3313;

    // 0x141b010e8: mov r8, r13
    r8 = v2831;

    // 0x141b010fc: add r10, r11
    r10 = v3678;

    // 0x141b01151: imul r9, rbx
    r9 = v3731;

    // 0x141b01194: mov r15, rsi
    r15 = v3700;

    // 0x141b01197: xor r15, rbx
    r15 = v3859;

    // 0x141b0119e: mov rcx, r15
    rcx = v3870;

    // 0x141b011a5: mov r13, r15
    r13 = v3870;

    // 0x141b011ac: shr r13, cl
    r13 = v3885;

    // 0x141b011c0: mov rdx, rsi
    rdx = v3700;

    // 0x141b011c3: xor rdx, r12
    rdx = v3910;

    // 0x141b011ca: mov rcx, rdx
    rcx = v3921;

    // 0x141b011d1: mov rax, rdx
    rax = v3921;

    // 0x141b01203: mov rdx, rsi
    rdx = v3700;

    // 0x141b0120d: xor rdx, rax
    rdx = v3988;

    // 0x141b01214: mov rcx, rdx
    rcx = v4010;

    // 0x141b0121b: mov r12, rdx
    r12 = v4010;

    // 0x141b01246: xor rsi, rax
    rsi = v4066;

    // 0x141b0124d: mov rcx, rsi
    rcx = v4075;

    // 0x141b01254: mov r12, rsi
    r12 = v4075;

    // 0x141b012a1: mov rsi, rax
    rsi = v4163;

    // 0x141b012a4: add r12, r11
    r12 = v4188;

    // 0x141b012b4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2831;

    // 0x141b012bb: mov rdx, rbx
    rdx = v4219;

    // 0x141b012be: mov r15, qword ptr [rbp - 0x18]
    r15 = v2955;

    // 0x141b012fc: mov rdx, r8
    rdx = v4279;

    // 0x141b012ff: mov r13, r8
    r13 = v4279;

    // 0x141b01312: mov r14, qword ptr [rbp - 0x20]
    r14 = v2877;

    // 0x141b01316: imul rcx, r14
    rcx = v4260;

    // 0x141b01331: mov r8, rsi
    r8 = v4200;

    // 0x141b01338: add rdx, r11
    rdx = v4333;

    // 0x141b01346: add r10, rdx
    r10 = v4374;

    // 0x141b0135d: mov rcx, r15
    rcx = v4223;

    // 0x141b01366: mov r11, rcx
    r11 = v4407;

    // 0x141b0139d: imul rcx, r14
    rcx = v4427;

    // 0x141b013bc: add r9, rdx
    r9 = v4522;

    // 0x141b0140a: mov r8, qword ptr [rbp - 0x40]
    r8 = v2909;

    // 0x141b0140e: mov rdi, r8
    rdi = v4609;

    // 0x141b01411: xor rdi, rax
    rdi = t1;

    // 0x141b01414: imul rdi, rax
    rdi = t2;

    // 0x141b01418: mov rcx, rdi
    rcx = v4620;

    // 0x141b0141b: shr rcx, 0x3c
    rcx = t3;

    // 0x141b0141f: mov r14, rdi
    r14 = v4620;

    // 0x141b01422: shr r14, 0x20
    r14 = t4;

    // 0x141b01426: shr r14, cl
    r14 = t5;

    // 0x141b01429: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3601;

    // 0x141b01431: add r11, rdx
    r11 = v4599;

    // 0x141b01434: xor r14, rdi
    r14 = t6;

    // 0x141b01437: imul r14, rax
    r14 = t7;

    // 0x141b01445: mov rdx, r8
    rdx = v4609;

    // 0x141b01448: xor rdx, rax
    rdx = t8;

    // 0x141b0144b: imul rdx, rax
    rdx = t9;

    // 0x141b0144f: mov rcx, rdx
    rcx = v4685;

    // 0x141b01452: shr rcx, 0x3c
    rcx = t10;

    // 0x141b01456: mov r15, rdx
    r15 = v4685;

    // 0x141b01459: shr r15, 0x20
    r15 = t11;

    // 0x141b0145d: shr r15, cl
    r15 = t12;

    // 0x141b01460: xor r15, rdx
    r15 = t13;

    // 0x141b01463: imul r15, rax
    r15 = t14;

    // 0x141b01467: xor r15, r14
    r15 = t15;

    // 0x141b01474: mov rdi, r8
    rdi = v4609;

    // 0x141b01477: xor rdi, rdx
    rdi = t16;

    // 0x141b0147a: imul rdi, rdx
    rdi = t17;

    // 0x141b0147e: mov rcx, rdi
    rcx = v4743;

    // 0x141b01481: shr rcx, 0x3c
    rcx = t18;

    // 0x141b01485: mov rbx, rdi
    rbx = v4743;

    // 0x141b01488: shr rbx, 0x20
    rbx = t19;

    // 0x141b0148c: shr rbx, cl
    rbx = t20;

    // 0x141b01499: add r13, r15
    r13 = t21;

    // 0x141b0149c: xor rbx, rdi
    rbx = t22;

    // 0x141b0149f: imul rbx, rdx
    rbx = t23;

    // 0x141b014a3: xor rbx, r14
    rbx = t24;

    // 0x141b014b0: mov rdi, r8
    rdi = v4609;

    // 0x141b014b3: xor rdi, rdx
    rdi = t25;

    // 0x141b014b6: imul rdi, rdx
    rdi = t26;

    // 0x141b014ba: mov rcx, rdi
    rcx = v4811;

    // 0x141b014bd: shr rcx, 0x3c
    rcx = t27;

    // 0x141b014c1: mov r15, rdi
    r15 = v4811;

    // 0x141b014c4: shr r15, 0x20
    r15 = t28;

    // 0x141b014c8: shr r15, cl
    r15 = t29;

    // 0x141b014d5: xor rcx, rbx
    rcx = t30;

    // 0x141b014d8: xor r15, rdi
    r15 = t31;

    // 0x141b014db: imul r15, rdx
    r15 = t32;

    // 0x141b014df: xor r15, r14
    r15 = t33;

    // 0x141b014ec: xor rdx, r15
    rdx = t34;

    // 0x141b014f9: or rdx, rcx
    rdx = t35;

    // 0x141b014fc: sete bl
    rbx = t36;

    // 0x141b01509: mov rdi, r8
    rdi = v4609;

    // 0x141b0150c: xor rdi, rdx
    rdi = t37;

    // 0x141b0150f: imul rdi, rdx
    rdi = t38;

    // 0x141b01513: mov rcx, rdi
    rcx = v4911;

    // 0x141b01516: shr rcx, 0x3c
    rcx = t39;

    // 0x141b0151a: mov r15, rdi
    r15 = v4911;

    // 0x141b0151d: shr r15, 0x20
    r15 = t40;

    // 0x141b01521: shr r15, cl
    r15 = t41;

    // 0x141b01524: xor r15, rdi
    r15 = t42;

    // 0x141b01527: imul r15, rdx
    r15 = t43;

    // 0x141b0152b: xor r15, r14
    r15 = t44;

    // 0x141b0153d: mov rax, qword ptr [rbp - 0x28]
    rax = v4470;

    // 0x141b0155b: sete dl
    rdx = t45;

    // 0x141b0155e: mov rsi, rdx
    rsi = v5005;

    // 0x141b0156b: mov r10, r8
    r10 = v4609;

    // 0x141b0156e: mov rdi, r8
    rdi = v4609;

    // 0x141b01571: xor rdi, rdx
    rdi = t46;

    // 0x141b01574: imul rdi, rdx
    rdi = t47;

    // 0x141b01578: mov rcx, rdi
    rcx = v5022;

    // 0x141b0157b: shr rcx, 0x3c
    rcx = t48;

    // 0x141b0157f: mov r8, rdi
    r8 = v5022;

    // 0x141b01582: shr r8, 0x20
    r8 = t49;

    // 0x141b01586: shr r8, cl
    r8 = t50;

    // 0x141b01589: mov rax, qword ptr [rbp - 0x18]
    rax = v4493;

    // 0x141b01591: and esi, ebx
    rsi = t51;

    // 0x141b01593: xor r8, rdi
    r8 = t52;

    // 0x141b01596: imul r8, rdx
    r8 = t53;

    // 0x141b015a4: mov rdi, r10
    rdi = v5011;

    // 0x141b015a7: mov rax, r10
    rax = v5011;

    // 0x141b015aa: xor rdi, rdx
    rdi = t54;

    // 0x141b015ad: imul rdi, rdx
    rdi = t55;

    // 0x141b015b1: mov rcx, rdi
    rcx = v5096;

    // 0x141b015b4: shr rcx, 0x3c
    rcx = t56;

    // 0x141b015b8: mov r9, rdi
    r9 = v5096;

    // 0x141b015bb: shr r9, 0x20
    r9 = t57;

    // 0x141b015bf: shr r9, cl
    r9 = t58;

    // 0x141b015c2: xor r9, rdi
    r9 = t59;

    // 0x141b015c5: imul r9, rdx
    r9 = t60;

    // 0x141b015c9: xor r9, r8
    r9 = t61;

    // 0x141b015d6: xor r10, rdx
    r10 = t62;

    // 0x141b015d9: imul r10, rdx
    r10 = t63;

    // 0x141b015dd: mov rcx, r10
    rcx = v5152;

    // 0x141b015e0: shr rcx, 0x3c
    rcx = t64;

    // 0x141b015e4: mov rdi, r10
    rdi = v5152;

    // 0x141b015e7: shr rdi, 0x20
    rdi = t65;

    // 0x141b015eb: shr rdi, cl
    rdi = t66;

    // 0x141b015f8: xor rcx, r9
    rcx = t67;

    // 0x141b015fb: mov rbx, rcx
    rbx = v5183;

    // 0x141b01605: xor rdi, r10
    rdi = t68;

    // 0x141b01608: imul rdi, rdx
    rdi = t69;

    // 0x141b0160c: xor rdi, r8
    rdi = t70;

    // 0x141b01619: mov r9, rax
    r9 = v5087;

    // 0x141b0161c: xor r9, rdx
    r9 = t71;

    // 0x141b0161f: imul r9, rdx
    r9 = t72;

    // 0x141b01623: mov rcx, r9
    rcx = v5232;

    // 0x141b01626: shr rcx, 0x3c
    rcx = t73;

    // 0x141b0162a: mov r10, r9
    r10 = v5232;

    // 0x141b0162d: shr r10, 0x20
    r10 = t74;

    // 0x141b01631: shr r10, cl
    r10 = t75;

    // 0x141b0163e: xor rcx, rdi
    rcx = t76;

    // 0x141b01641: mov r15, rcx
    r15 = v5263;

    // 0x141b0164b: xor r10, r9
    r10 = t77;

    // 0x141b0164e: imul r10, rdx
    r10 = t78;

    // 0x141b01652: xor r10, r8
    r10 = t79;

    // 0x141b0165f: xor rcx, r10
    rcx = t80;

    // 0x141b01662: mov r9, rcx
    r9 = v5303;

    // 0x141b0166c: imul r13, rsi
    r13 = t81;

    // 0x141b01670: mov r12, rsi
    r12 = v5065;

    // 0x141b01677: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3570;

    // 0x141b01688: mov r11, qword ptr [rbp - 0x20]
    r11 = v2877;

    // 0x141b0169d: sub rdi, r13
    rdi = t82;

    // 0x141b016a0: imul rdi, rdx
    rdi = v5379;

    // 0x141b016a4: mov rcx, r15
    rcx = v5270;

    // 0x141b016a7: or rcx, rbx
    rcx = t83;

    // 0x141b016ac: or rcx, r9
    rcx = t84;

    // 0x141b016af: sete dl
    rdx = t85;

    // 0x141b016b2: mov rbx, rdx
    rbx = v5414;

    // 0x141b016bf: xor rax, rdx
    rax = t86;

    // 0x141b016c2: imul rax, rdx
    rax = t87;

    // 0x141b016c6: mov rcx, rax
    rcx = v5427;

    // 0x141b016c9: shr rcx, 0x3c
    rcx = t88;

    // 0x141b016cd: mov r10, rax
    r10 = v5427;

    // 0x141b016d0: shr r10, 0x20
    r10 = t89;

    // 0x141b016d4: shr r10, cl
    r10 = t90;

    // 0x141b016d7: and ebx, r11d
    rbx = t91;

    // 0x141b016de: xor r10, rax
    r10 = t92;

    // 0x141b016e1: imul r10, rdx
    r10 = t93;

    // 0x141b016e5: xor r10, r8
    r10 = t94;

    // 0x141b016e8: add rdi, r13
    rdi = t95;

    // 0x141b016eb: sub r10, rdi
    r10 = t96;

    // 0x141b016f8: add rax, r10
    rax = t97;

    // 0x141b016fb: imul rax, rbx
    rax = t98;

    // 0x141b016ff: add rax, rdi
    rax = t99;

    // 0x141b01702: mov r13, qword ptr [rbp - 0x10]
    r13 = v3601;

    // 0x141b01716: sub rdi, rax
    rdi = t100;

    // 0x141b0172e: sub r8, rax
    r8 = t101;

    // 0x141b01731: sub r8, rdi
    r8 = v5571;

    // 0x141b0173e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2942;

    // 0x141b01742: mov rdx, r14
    rdx = v5589;

    // 0x141b01745: xor rdx, r11
    rdx = t102;

    // 0x141b01748: imul rdx, r11
    rdx = t103;

    // 0x141b0174c: mov rcx, rdx
    rcx = v5600;

    // 0x141b0174f: shr rcx, 0x3c
    rcx = t104;

    // 0x141b01753: mov r10, rdx
    r10 = v5600;

    // 0x141b01756: shr r10, 0x20
    r10 = t105;

    // 0x141b0175a: shr r10, cl
    r10 = t106;

    // 0x141b0175d: xor r10, rdx
    r10 = t107;

    // 0x141b0176a: mov r15, r14
    r15 = v5589;

    // 0x141b0176d: xor r15, rdx
    r15 = t108;

    // 0x141b01770: imul r15, rdx
    r15 = t109;

    // 0x141b01774: mov rcx, r15
    rcx = v5647;

    // 0x141b01777: shr rcx, 0x3c
    rcx = t110;

    // 0x141b0177b: mov r9, r15
    r9 = v5647;

    // 0x141b0177e: shr r9, 0x20
    r9 = t111;

    // 0x141b01782: shr r9, cl
    r9 = t112;

    // 0x141b01785: imul r10, r11
    r10 = t113;

    // 0x141b01789: xor r9, r15
    r9 = t114;

    // 0x141b0178c: imul r9, rdx
    r9 = t115;

    // 0x141b01790: xor r10, r9
    r10 = t116;

    // 0x141b0179d: mov r11, r14
    r11 = v5589;

    // 0x141b017a0: xor r11, rdx
    r11 = t117;

    // 0x141b017a3: imul r11, rdx
    r11 = t118;

    // 0x141b017a7: mov rcx, r11
    rcx = v5709;

    // 0x141b017aa: shr rcx, 0x3c
    rcx = t119;

    // 0x141b017ae: mov r15, r11
    r15 = v5709;

    // 0x141b017b1: shr r15, 0x20
    r15 = t120;

    // 0x141b017b5: shr r15, cl
    r15 = t121;

    // 0x141b017c2: xor rcx, r10
    rcx = t122;

    // 0x141b017c5: xor r15, r11
    r15 = t123;

    // 0x141b017c8: imul r15, rdx
    r15 = t124;

    // 0x141b017cc: xor r15, r9
    r15 = t125;

    // 0x141b017d9: xor r10, r15
    r10 = t126;

    // 0x141b017dc: or r10, rcx
    r10 = t127;

    // 0x141b017e9: mov r11, r14
    r11 = v5589;

    // 0x141b017ec: xor r11, rdx
    r11 = t128;

    // 0x141b017ef: imul r11, rdx
    r11 = t129;

    // 0x141b017f3: mov rcx, r11
    rcx = v5792;

    // 0x141b017f6: shr rcx, 0x3c
    rcx = t130;

    // 0x141b017fa: mov r15, r11
    r15 = v5792;

    // 0x141b017fd: shr r15, 0x20
    r15 = t131;

    // 0x141b01801: shr r15, cl
    r15 = t132;

    // 0x141b01804: xor r15, r11
    r15 = t133;

    // 0x141b01807: imul r15, rdx
    r15 = t134;

    // 0x141b0180b: xor r15, r9
    r15 = t135;

    // 0x141b01818: xor rcx, r15
    rcx = t136;

    // 0x141b0181b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4200;

    // 0x141b0181f: mov r11, r13
    r11 = v5531;

    // 0x141b0182d: or rcx, r10
    rcx = t137;

    // 0x141b01835: sete cl
    rcx = t138;

    // 0x141b0183b: mov rbx, rcx
    rbx = v5885;

    // 0x141b0184c: mov r10, r14
    r10 = v5589;

    // 0x141b0184f: xor r10, rdx
    r10 = t139;

    // 0x141b01852: imul r10, rdx
    r10 = t140;

    // 0x141b01856: mov rcx, r10
    rcx = v5916;

    // 0x141b01859: shr rcx, 0x3c
    rcx = t141;

    // 0x141b0185d: mov r11, r10
    r11 = v5916;

    // 0x141b01860: shr r11, 0x20
    r11 = t142;

    // 0x141b01864: shr r11, cl
    r11 = t143;

    // 0x141b01867: xor r11, r10
    r11 = t144;

    // 0x141b0186a: imul r11, rdx
    r11 = t145;

    // 0x141b0186e: xor r11, r9
    r11 = t146;

    // 0x141b01871: sub r11, rax
    r11 = t147;

    // 0x141b01874: sub r11, rdi
    r11 = v5963;

    // 0x141b01877: sub r11, r8
    r11 = v5971;

    // 0x141b01884: add rcx, r11
    rcx = t148;

    // 0x141b01887: add rax, qword ptr [rbp - 0xb0]
    rax = t149;

    // 0x141b0188e: add rax, rdi
    rax = v5997;

    // 0x141b01891: add rax, r8
    rax = v6005;

    // 0x141b0189e: add rdx, rax
    rdx = t150;

    // 0x141b018a5: add rdx, rcx
    rdx = v6023;

    // 0x141b018b9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4992;

    // 0x141b018c1: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x141b018c5: add r8, rax
    r8 = v6062;

    // 0x141b018cc: imul r8, r12
    r8 = t151;

    // 0x141b018d8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4977;

    // 0x141b018df: mov r13, qword ptr [rbp - 0x20]
    r13 = v5457;

    // 0x141b018e3: or r13, qword ptr [rbp - 0x18]
    r13 = t152;

    // 0x141b018e7: sub rax, r8
    rax = t153;

    // 0x141b018ea: add rdx, rax
    rdx = v6122;

    // 0x141b018ed: imul rdx, r13
    rdx = t154;

    // 0x141b018f8: add r8, rdx
    r8 = t155;

    // 0x141b018fb: sub rax, rdx
    rax = t156;

    // 0x141b018fe: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3007;

    // 0x141b01905: mov edx, esi
    rdx = t157;

    // 0x141b01907: mov r11d, r14d
    r11 = t158;

    // 0x141b0190a: add rdx, r11
    rdx = t159;

    // 0x141b0190d: mov edi, r14d
    rdi = t160;

    // 0x141b01910: and edi, esi
    rdi = t161;

    // 0x141b01912: add rdi, rdi
    rdi = t162;

    // 0x141b01915: mov r12, rdx
    r12 = v6177;

    // 0x141b01918: sub r12, rdi
    r12 = t163;

    // 0x141b0191b: mov edi, r14d
    rdi = t164;

    // 0x141b0191e: shl edi, 0x10
    rdi = t165;

    // 0x141b01921: mov r9d, edi
    r9 = t165;

    // 0x141b01924: and r9d, r12d
    r9 = t166;

    // 0x141b01927: lea rsi, [r12 + rdi]
    rsi = t167;

    // 0x141b0192b: mov r15, rsi
    r15 = v6235;

    // 0x141b0192e: sub r15, r9
    r15 = t168;

    // 0x141b0193f: add r10, r8
    r10 = v6153;

    // 0x141b0194c: mov rcx, rsi
    rcx = v6235;

    // 0x141b0194f: and rcx, rbx
    rcx = t169;

    // 0x141b01958: seta r9b
    r9 = t170;

    // 0x141b0195f: sbb r9d, 0
    r9 = t171;

    // 0x141b0196d: mov edx, r9d
    rdx = t171;

    // 0x141b01970: adc edx, 0
    rdx = t172;

    // 0x141b01973: and r15, rbx
    r15 = t173;

    // 0x141b01979: sbb edx, 0
    rdx = t174;

    // 0x141b0197c: shl rdx, 0x24
    rdx = t175;

    // 0x141b01980: or rdx, r15
    rdx = t176;

    // 0x141b01983: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6064;

    // 0x141b01987: sub rcx, r8
    rcx = t177;

    // 0x141b0198a: add rax, rdx
    rax = t178;

    // 0x141b0198d: mov r15, qword ptr [rbp - 0x28]
    r15 = v5552;

    // 0x141b01995: add r10, rax
    r10 = v6253;

    // 0x141b01998: sub rcx, rax
    rcx = v6376;

    // 0x141b0199b: mov rax, qword ptr [rbp - 0x30]
    rax = v5852;

    // 0x141b0199f: or rax, qword ptr [rbp - 0x10]
    rax = v5885;

    // 0x141b019a7: mov r8, rax
    r8 = v6416;

    // 0x141b019aa: add rcx, r10
    rcx = v6398;

    // 0x141b019b1: mov rax, qword ptr [rbp - 0xa8]
    rax = v3020;

    // 0x141b019b8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x141b019bc: sub rax, rcx
    rax = t179;

    // 0x141b019bf: imul rax, r13
    rax = t180;

    // 0x141b019c3: mov r9, qword ptr [rbp - 0x78]
    r9 = v4977;

    // 0x141b019c7: mov r13, r9
    r13 = v6464;

    // 0x141b019ca: sub r13, rcx
    r13 = t181;

    // 0x141b019cd: sub r13, rax
    r13 = t182;

    // 0x141b019d4: add r13, rax
    r13 = v6460;

    // 0x141b019d7: add rcx, r13
    rcx = t183;

    // 0x141b019da: neg r13
    r13 = t184;

    // 0x141b019e1: add r13, rcx
    r13 = v6496;

    // 0x141b019e4: mov al, byte ptr [rbp - 0x50]
    rax = t185;

    // 0x141b019e7: mov r14b, byte ptr [rbp - 1]
    r14 = t186;

    // 0x141b019eb: or al, r14b
    rax = t187;

    // 0x141b019fc: or rcx, r8
    rcx = v6550;

    // 0x141b01a03: mov r10, r8
    r10 = v6427;

    // 0x141b01a0d: mov rax, qword ptr [rbp - 0x40]
    rax = v2909;

    // 0x141b01a11: sub rax, rdx
    rax = t188;

    // 0x141b01a14: imul rax, rcx
    rax = v6590;

    // 0x141b01a18: add rax, rdx
    rax = t189;

    // 0x141b01a1f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5303;

    // 0x141b01a26: or rcx, qword ptr [rbp - 0xe0]
    rcx = t190;

    // 0x141b01a2d: mov r8, qword ptr [rbp - 0x110]
    r8 = v2981;

    // 0x141b01a34: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2942;

    // 0x141b01a38: sub rsi, r8
    rsi = v6632;

    // 0x141b01a3b: mov al, byte ptr [rbp - 0x60]
    rax = t191;

    // 0x141b01a3e: or r14b, al
    r14 = t186;

    // 0x141b01a41: or rcx, qword ptr [rbp - 0xe8]
    rcx = t192;

    // 0x141b01a48: setne dl
    rdx = t193;

    // 0x141b01a4b: mov rcx, r9
    rcx = v6464;

    // 0x141b01a4e: mov r11, qword ptr [rbp - 0x90]
    r11 = v3007;

    // 0x141b01a55: or rcx, r11
    rcx = v6662;

    // 0x141b01a58: lea rbx, [r9 + r11]
    rbx = v6662;

    // 0x141b01a5c: mov rdi, rbx
    rdi = v6671;

    // 0x141b01a62: or dl, al
    rdx = t193;

    // 0x141b01a64: and dl, r14b
    rdx = t194;

    // 0x141b01a67: mov r14, r10
    r14 = v6575;

    // 0x141b01a6a: or r14, r15
    r14 = v6392;

    // 0x141b01a6d: movzx eax, dl
    rax = t195;

    // 0x141b01a74: mov r15, r14
    r15 = v6699;

    // 0x141b01a77: or r15, rax
    r15 = v6708;

    // 0x141b01a7a: imul rsi, r15
    rsi = t196;

    // 0x141b01a7e: add rsi, r8
    rsi = v6730;

    // 0x141b01a85: mov r10, r8
    r10 = v6630;

    // 0x141b01a92: mov r8, r11
    r8 = v6662;

    // 0x141b01a95: mov rsi, r11
    rsi = v6662;

    // 0x141b01a98: and rsi, rdx
    rsi = t197;

    // 0x141b01a9b: and rdi, rdx
    rdi = t198;

    // 0x141b01aa2: mov rax, r11
    rax = v6662;

    // 0x141b01aa5: shr rax, 0x21
    rax = t199;

    // 0x141b01aac: or ecx, eax
    rcx = t200;

    // 0x141b01ab1: adc r9d, eax
    r9 = t201;

    // 0x141b01aba: sbb r9d, ecx
    r9 = t202;

    // 0x141b01abd: shl r9, 0x21
    r9 = t203;

    // 0x141b01ac1: or r9, rbx
    r9 = v6842;

    // 0x141b01ac4: mov rax, qword ptr [rbp - 0x68]
    rax = v2968;

    // 0x141b01ac8: sub rax, r9
    rax = t204;

    // 0x141b01acb: imul rax, r15
    rax = t205;

    // 0x141b01acf: add rax, r9
    rax = t206;

    // 0x141b01ae0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3700;

    // 0x141b01ae7: mov rbx, r11
    rbx = v6891;

    // 0x141b01aee: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3048;

    // 0x141b01b03: mov r15, r11
    r15 = v6891;

    // 0x141b01b0a: add rcx, r15
    rcx = v6909;

    // 0x141b01b0d: add r15, r10
    r15 = v6753;

    // 0x141b01b18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5065;

    // 0x141b01b1c: mov rax, qword ptr [rbp - 0xc0]
    rax = v6115;

    // 0x141b01b23: or rax, rdx
    rax = t207;

    // 0x141b01b26: sub r15, rcx
    r15 = v6921;

    // 0x141b01b2d: add r15, rcx
    r15 = v6929;

    // 0x141b01b30: add rbx, r15
    rbx = v6956;

    // 0x141b01b3a: sub rsi, r15
    rsi = v6979;

    // 0x141b01b4b: sub rax, r15
    rax = v6993;

    // 0x141b01b4e: mov rcx, rsi
    rcx = v6983;

    // 0x141b01b56: add rbx, rcx
    rbx = v7007;

    // 0x141b01b59: sub rax, rcx
    rax = v6997;

    // 0x141b01b5c: sub rsi, rcx
    rsi = v6983;

    // 0x141b01b64: add rbx, rax
    rbx = v7035;

    // 0x141b01b67: sub rsi, rax
    rsi = v7027;

    // 0x141b01b6f: add rsi, rbx
    rsi = v7039;

    // 0x141b01b72: mov rax, rdx
    rax = v6933;

    // 0x141b01b75: or rax, qword ptr [rbp - 0x18]
    rax = t208;

    // 0x141b01b79: or rax, qword ptr [rbp - 0x20]
    rax = t209;

    // 0x141b01b7d: or rax, r14
    rax = v7076;

    // 0x141b01b8a: imul rcx, rax
    rcx = t210;

    // 0x141b01b98: add r14, rcx
    r14 = t211;

    // 0x141b01b9b: imul r14, qword ptr [rbp - 0x118]
    r14 = t212;

    // 0x141b01bad: and r12, rcx
    r12 = t213;

    // 0x141b01bb0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6298;

    // 0x141b01bb7: shl rcx, 0x24
    rcx = t214;

    // 0x141b01bbb: or r12, rcx
    r12 = t215;

    // 0x141b01bbe: mov r15, r8
    r15 = v6757;

    // 0x141b01bc1: sub r15, r12
    r15 = t216;

    // 0x141b01bc4: imul r15, qword ptr [rbp - 0x50]
    r15 = v7137;

    // 0x141b01bc9: add r15, r12
    r15 = t217;

    // 0x141b01bd6: mov rdx, r11
    rdx = v6891;

    // 0x141b01bd9: xor rdx, rbx
    rdx = v7157;

    // 0x141b01be0: mov rcx, rdx
    rcx = v7168;

    // 0x141b01be7: mov r9, rdx
    r9 = v7168;

    // 0x141b01bfe: mov rdi, r11
    rdi = v6891;

    // 0x141b01c01: xor rdi, rdx
    rdi = v7204;

    // 0x141b01c08: mov rcx, rdi
    rcx = v7215;

    // 0x141b01c0f: mov r8, rdi
    r8 = v7215;

    // 0x141b01c31: mov rdi, r11
    rdi = v6891;

    // 0x141b01c34: xor rdi, rdx
    rdi = v7266;

    // 0x141b01c3b: mov rcx, rdi
    rcx = v7277;

    // 0x141b01c42: mov rbx, rdi
    rbx = v7277;

    // 0x141b01c70: or r9, rcx
    r9 = v7308;

    // 0x141b01c7d: xor r11, rdx
    r11 = v7349;

    // 0x141b01c84: mov rcx, r11
    rcx = v7358;

    // 0x141b01c8b: mov rdi, r11
    rdi = v7358;

    // 0x141b01cae: or rdx, r9
    rdx = v7342;

    // 0x141b01cb1: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141b01cb8: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6035;

    // 0x141b01cc3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6429;

    // 0x141b01cd1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6602;

    // 0x141b01cda: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6734;

    // 0x141b01ce6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6870;

    // 0x141b01d0d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3020;

    // 0x141b01d14: mov rdx, r8
    rdx = v7541;

    // 0x141b01d17: and rdx, 0xffffffffffffff00
    rdx = t218;

    // 0x141b01d1e: or rcx, rdx
    rcx = v7545;

    // 0x141b01d3c: imul rsi, rcx
    rsi = t219;

    // 0x141b01d4a: imul rdi, rcx
    rdi = t220;

    // 0x141b01d5b: add rcx, rdi
    rcx = t221;

    // 0x141b01d66: add rdi, r8
    rdi = t222;

    // 0x141b01d69: add rsi, rcx
    rsi = v7570;

    // 0x141b01d6c: sub rdi, rcx
    rdi = v7602;

    // 0x141b01d6f: imul rdi, rax
    rdi = t223;

    // 0x141b01d73: add rdi, rsi
    rdi = t224;

    // 0x141b01d7e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6535;

    // 0x141b01d82: and edx, dword ptr [rbp - 0x60]
    rdx = t225;

    // 0x141b01d85: or rdx, qword ptr [rbp - 0xd0]
    rdx = v7652;

    // 0x141b01d8c: mov rax, qword ptr [rbp - 0x120]
    rax = v3033;

    // 0x141b01d93: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4992;

    // 0x141b01d97: sub rax, rcx
    rax = v7666;

    // 0x141b01d9a: imul rdx, rax
    rdx = t226;

    // 0x141b01d9e: add rdx, rcx
    rdx = v7678;

    // 0x141b01dc4: mov r9, qword ptr [rbp - 0x30]
    r9 = v5852;

    // 0x141b01dcc: add rax, rcx
    rax = v7703;

    // 0x141b01de1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5065;

    // 0x141b01de5: imul rax, rcx
    rax = t227;

    // 0x141b01df3: imul rdx, rcx
    rdx = t228;

    // 0x141b01e01: add rcx, rdx
    rcx = t229;

    // 0x141b01e04: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7754;

    // 0x141b01e09: sub rdx, rcx
    rdx = t230;

    // 0x141b01e16: add rsi, rdx
    rsi = t231;

    // 0x141b01e19: imul rsi, qword ptr [rbp - 0x20]
    rsi = t232;

    // 0x141b01e1e: sub rdx, rsi
    rdx = t233;

    // 0x141b01e2b: add rdi, rdx
    rdi = t234;

    // 0x141b01e33: sub rdx, rdi
    rdx = v7788;

    // 0x141b01e40: add r8, rdx
    r8 = t235;

    // 0x141b01e47: sub rdx, r8
    rdx = v7810;

    // 0x141b01e54: add r9, rdx
    r9 = t236;

    // 0x141b01e5c: add rax, qword ptr [rbp - 0x98]
    rax = t237;

    // 0x141b01e63: add rax, rcx
    rax = t238;

    // 0x141b01e66: add rax, rsi
    rax = t239;

    // 0x141b01e69: add rax, rdi
    rax = v7870;

    // 0x141b01e6c: add rax, r8
    rax = v7878;

    // 0x141b01e6f: add rax, r9
    rax = v7886;

    // 0x141b01e72: add rax, r11
    rax = t240;

    // 0x141b01e7f: add rcx, rax
    rcx = t241;

    // 0x141b01e89: pop rbp
    rbp = v2057;

    // 0x1403bd4db: mov rsp, r12
    rsp = v7428;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7443;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6516;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7467;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7480;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7493;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7059;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7106;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7149;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7630;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7682;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7952;

    // 0x14014ff7b: mov rax, rcx
    rax = v7946;

    // 0x14014ff88: mov r10, rsi
    r10 = v8080;

    // 0x14014ff8b: imul r10, r8
    r10 = t242;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8088;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t243;

    // 0x14014ff96: mov rcx, r10
    rcx = v8088;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t244;

    // 0x14014ff9d: shr rbx, cl
    rbx = t245;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8002;

    // 0x14014ffa3: xor rbx, r10
    rbx = t246;

    // 0x14014ffa6: imul rbx, r8
    rbx = t247;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t248;

    // 0x14014ffad: shl rax, 0x30
    rax = t249;

    // 0x14014ffb1: or rax, r9
    rax = t250;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t251;

    // 0x14014ffc9: neg rcx
    rcx = t252;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t253;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t254;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t255;

    // 0x14014fff8: imul rdx, rbx
    rdx = t256;

    // 0x140150003: sub r9, rdx
    r9 = t257;

    // 0x140150006: mov rdx, rax
    rdx = v8144;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee77 = t265;
    *(uint8_t*)0x7fff001fee76 = t266;
    *(uint8_t*)0x7fff001fee75 = t267;
    *(uint8_t*)0x7fff001fee74 = t268;
    *(uint8_t*)0x7fff001fee73 = t269;
    *(uint8_t*)0x7fff001fee72 = t270;
    *(uint8_t*)0x7fff001fee71 = t271;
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
    *(uint8_t*)0x7fff001fee97 = t272;
    *(uint8_t*)0x7fff001fee96 = t273;
    *(uint8_t*)0x7fff001fee95 = t274;
    *(uint8_t*)0x7fff001fee94 = t275;
    *(uint8_t*)0x7fff001fee93 = t276;
    *(uint8_t*)0x7fff001fee92 = t277;
    *(uint8_t*)0x7fff001fee91 = t278;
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
    *(uint8_t*)0x7fff001feecf = t279;
    *(uint8_t*)0x7fff001feece = t280;
    *(uint8_t*)0x7fff001feecd = t281;
    *(uint8_t*)0x7fff001feecc = t282;
    *(uint8_t*)0x7fff001feecb = t283;
    *(uint8_t*)0x7fff001feeca = t284;
    *(uint8_t*)0x7fff001feec9 = t285;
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
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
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
    *(uint8_t*)0x7fff001fef2f = t293;
    *(uint8_t*)0x7fff001fef2e = t294;
    *(uint8_t*)0x7fff001fef2d = t295;
    *(uint8_t*)0x7fff001fef2c = t296;
    *(uint8_t*)0x7fff001fef2b = t297;
    *(uint8_t*)0x7fff001fef2a = t298;
    *(uint8_t*)0x7fff001fef29 = t299;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t307;
    *(uint8_t*)0x7fff001fef46 = t308;
    *(uint8_t*)0x7fff001fef45 = t309;
    *(uint8_t*)0x7fff001fef44 = t310;
    *(uint8_t*)0x7fff001fef43 = t311;
    *(uint8_t*)0x7fff001fef42 = t312;
    *(uint8_t*)0x7fff001fef41 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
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
    *(uint8_t*)0x7fff001fef97 = t321;
    *(uint8_t*)0x7fff001fef96 = t322;
    *(uint8_t*)0x7fff001fef95 = t323;
    *(uint8_t*)0x7fff001fef94 = t324;
    *(uint8_t*)0x7fff001fef93 = t325;
    *(uint8_t*)0x7fff001fef92 = t326;
    *(uint8_t*)0x7fff001fef91 = t327;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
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

    // 0x1403b6b7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14130cffb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14130d00c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b00ddf: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b00dee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xa5;
    *(uint8_t*)0x7fff001fed86 = 0x6a;
    *(uint8_t*)0x7fff001fed85 = 0x44;
    *(uint8_t*)0x7fff001fed84 = 0xa4;
    *(uint8_t*)0x7fff001fed83 = 0x75;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xa;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141b00dfa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t342;
    *(uint8_t*)0x7fff001fedfe = t343;
    *(uint8_t*)0x7fff001fedfd = t344;
    *(uint8_t*)0x7fff001fedfc = t345;
    *(uint8_t*)0x7fff001fedfb = t346;
    *(uint8_t*)0x7fff001fedfa = t347;
    *(uint8_t*)0x7fff001fedf9 = t348;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x141b00e03: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t349;
    *(uint8_t*)0x7fff001fedde = t350;
    *(uint8_t*)0x7fff001feddd = t351;
    *(uint8_t*)0x7fff001feddc = t352;
    *(uint8_t*)0x7fff001feddb = t353;
    *(uint8_t*)0x7fff001fedda = t354;
    *(uint8_t*)0x7fff001fedd9 = t355;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x141b00e2e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18f700a0bdeb2fcf;

    // 0x141b00e41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18f700a0bdeb2fd0;

    // 0x141b00e6d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t356;
    *(uint8_t*)0x7fff001fedf6 = t357;
    *(uint8_t*)0x7fff001fedf5 = t358;
    *(uint8_t*)0x7fff001fedf4 = t359;
    *(uint8_t*)0x7fff001fedf3 = t360;
    *(uint8_t*)0x7fff001fedf2 = t361;
    *(uint8_t*)0x7fff001fedf1 = t362;
    *(uint64_t*)0x7fff001fedf0 = v2909;

    // 0x141b00e83: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t363;
    *(uint8_t*)0x7fff001fedee = t364;
    *(uint8_t*)0x7fff001feded = t365;
    *(uint8_t*)0x7fff001fedec = t366;
    *(uint8_t*)0x7fff001fedeb = t367;
    *(uint8_t*)0x7fff001fedea = t368;
    *(uint8_t*)0x7fff001fede9 = t369;
    *(uint64_t*)0x7fff001fede8 = v2942;

    // 0x141b00e8f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x141b00e9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v2968;

    // 0x141b00ea7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2981;

    // 0x141b00eb6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t377;
    *(uint8_t*)0x7fff001fed1e = t378;
    *(uint8_t*)0x7fff001fed1d = t379;
    *(uint8_t*)0x7fff001fed1c = t380;
    *(uint8_t*)0x7fff001fed1b = t381;
    *(uint8_t*)0x7fff001fed1a = t382;
    *(uint8_t*)0x7fff001fed19 = t383;
    *(uint64_t*)0x7fff001fed18 = v2994;

    // 0x141b00ec5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v3007;

    // 0x141b00ed4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t391;
    *(uint8_t*)0x7fff001fed8e = t392;
    *(uint8_t*)0x7fff001fed8d = t393;
    *(uint8_t*)0x7fff001fed8c = t394;
    *(uint8_t*)0x7fff001fed8b = t395;
    *(uint8_t*)0x7fff001fed8a = t396;
    *(uint8_t*)0x7fff001fed89 = t397;
    *(uint64_t*)0x7fff001fed88 = v3020;

    // 0x141b00ee3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t398;
    *(uint8_t*)0x7fff001fed16 = t399;
    *(uint8_t*)0x7fff001fed15 = t400;
    *(uint8_t*)0x7fff001fed14 = t401;
    *(uint8_t*)0x7fff001fed13 = t402;
    *(uint8_t*)0x7fff001fed12 = t403;
    *(uint8_t*)0x7fff001fed11 = t404;
    *(uint64_t*)0x7fff001fed10 = v3033;

    // 0x141b01024: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0102e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3048;

    // 0x141b0103c: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0107b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3511;

    // 0x141b01093: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x141b010a8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf37124f56a09c2b5;

    // 0x141b010bb: cmp r9, r11
    *(bytes<0>*)<sym> = 0xf37124f56a09c2b6;

    // 0x141b010c1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3601;

    // 0x141b010eb: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x141b0116a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b011af: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141b01206: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3700;

    // 0x141b01334: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4200;

    // 0x141b01399: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4470;

    // 0x141b013a4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4493;

    // 0x141b013c9: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x52;
    *(uint8_t*)0x7fff001fedae = 0xbd;
    *(uint8_t*)0x7fff001fedad = 0x66;
    *(uint8_t*)0x7fff001fedac = 0xaa;
    *(uint8_t*)0x7fff001fedab = 0xaa;
    *(uint8_t*)0x7fff001fedaa = 0x4f;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v3570;

    // 0x141b0153a: cmp r15, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x141b01545: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4977;

    // 0x141b01557: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4992;

    // 0x141b0158d: mov qword ptr [r9 + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4655;

    // 0x141b01591: and esi, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x141b015fe: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t407;
    *(uint8_t*)0x7fff001fed56 = t408;
    *(uint8_t*)0x7fff001fed55 = t409;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint8_t*)0x7fff001fed53 = t411;
    *(uint8_t*)0x7fff001fed52 = t412;
    *(uint8_t*)0x7fff001fed51 = t413;
    *(uint64_t*)0x7fff001fed50 = v5183;

    // 0x141b01644: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t420;
    *(uint64_t*)0x7fff001fed48 = v5263;

    // 0x141b01665: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v5303;

    // 0x141b01673: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t428;
    *(uint8_t*)0x7fff001fedc6 = t429;
    *(uint8_t*)0x7fff001fedc5 = t430;
    *(uint8_t*)0x7fff001fedc4 = t431;
    *(uint8_t*)0x7fff001fedc3 = t432;
    *(uint8_t*)0x7fff001fedc2 = t433;
    *(uint8_t*)0x7fff001fedc1 = t434;
    *(uint64_t*)0x7fff001fedc0 = v5065;

    // 0x141b01683: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa8;

    // 0x141b0168f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5359;

    // 0x141b016d7: and ebx, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x141b016da: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v5457;

    // 0x141b0171c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5552;

    // 0x141b01825: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5852;

    // 0x141b0183e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5885;

    // 0x141b018a8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t443;
    *(uint8_t*)0x7fff001fed46 = t444;
    *(uint8_t*)0x7fff001fed45 = t445;
    *(uint8_t*)0x7fff001fed44 = t446;
    *(uint8_t*)0x7fff001fed43 = t447;
    *(uint8_t*)0x7fff001fed42 = t448;
    *(uint8_t*)0x7fff001fed41 = t449;
    *(uint64_t*)0x7fff001fed40 = v6035;

    // 0x141b018c8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v6064;

    // 0x141b018f1: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t457;
    *(uint8_t*)0x7fff001fed76 = t458;
    *(uint8_t*)0x7fff001fed75 = t459;
    *(uint8_t*)0x7fff001fed74 = t460;
    *(uint8_t*)0x7fff001fed73 = t461;
    *(uint8_t*)0x7fff001fed72 = t462;
    *(uint8_t*)0x7fff001fed71 = t463;
    *(uint64_t*)0x7fff001fed70 = v6115;

    // 0x141b01905: mov edx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x141b01907: mov r11d, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x141b0190d: mov edi, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x141b01910: and edi, esi
    *(bytes<0>*)<sym> = t466;

    // 0x141b0191b: mov edi, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x141b0191e: shl edi, 0x10
    *(bytes<0>*)<sym> = t467;

    // 0x141b01924: and r9d, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x141b01955: cmp r11, rdx
    *(bytes<0>*)<sym> = t469;

    // 0x141b0195c: cmp rdx, r12
    *(bytes<0>*)<sym> = t470;

    // 0x141b0195f: sbb r9d, 0
    *(bytes<0>*)<sym> = t471;

    // 0x141b01963: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t472;
    *(uint8_t*)0x7fff001fed6e = t473;
    *(uint8_t*)0x7fff001fed6d = t474;
    *(uint8_t*)0x7fff001fed6c = t475;
    *(uint8_t*)0x7fff001fed6b = t476;
    *(uint8_t*)0x7fff001fed6a = t477;
    *(uint8_t*)0x7fff001fed69 = t478;
    *(uint64_t*)0x7fff001fed68 = v6298;

    // 0x141b0196a: cmp rsi, rdi
    *(bytes<0>*)<sym> = t479;

    // 0x141b01970: adc edx, 0
    *(bytes<0>*)<sym> = t480;

    // 0x141b01976: cmp rcx, r15
    *(bytes<0>*)<sym> = t481;

    // 0x141b01979: sbb edx, 0
    *(bytes<0>*)<sym> = t482;

    // 0x141b019ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v6429;

    // 0x141b019f2: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6535;

    // 0x141b019ff: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6557;

    // 0x141b01a06: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6427;

    // 0x141b01a1b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v6602;

    // 0x141b01a6d: movzx eax, dl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x141b01a70: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t499;
    *(uint8_t*)0x7fff001fedd6 = t500;
    *(uint8_t*)0x7fff001fedd5 = t501;
    *(uint8_t*)0x7fff001fedd4 = t502;
    *(uint8_t*)0x7fff001fedd3 = t503;
    *(uint8_t*)0x7fff001fedd2 = t504;
    *(uint8_t*)0x7fff001fedd1 = t505;
    *(uint64_t*)0x7fff001fedd0 = v6708;

    // 0x141b01a81: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t506;
    *(uint8_t*)0x7fff001fedee = t507;
    *(uint8_t*)0x7fff001feded = t508;
    *(uint8_t*)0x7fff001fedec = t509;
    *(uint8_t*)0x7fff001fedeb = t510;
    *(uint8_t*)0x7fff001fedea = t511;
    *(uint8_t*)0x7fff001fede9 = t512;
    *(uint64_t*)0x7fff001fede8 = v6734;

    // 0x141b01aac: or ecx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x141b01aae: cmp rdi, rsi
    *(bytes<0>*)<sym> = t514;

    // 0x141b01ab1: adc r9d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x141b01ab7: cmp rdi, rbx
    *(bytes<0>*)<sym> = v6768;

    // 0x141b01aba: sbb r9d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x141b01ad2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t517;
    *(uint8_t*)0x7fff001fedce = t518;
    *(uint8_t*)0x7fff001fedcd = t519;
    *(uint8_t*)0x7fff001fedcc = t520;
    *(uint8_t*)0x7fff001fedcb = t521;
    *(uint8_t*)0x7fff001fedca = t522;
    *(uint8_t*)0x7fff001fedc9 = t523;
    *(uint64_t*)0x7fff001fedc8 = v6870;

    // 0x141b01cbf: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t524;
    *(uint8_t*)0x7fff001fee46 = t525;
    *(uint8_t*)0x7fff001fee45 = t526;
    *(uint8_t*)0x7fff001fee44 = t527;
    *(uint8_t*)0x7fff001fee43 = t528;
    *(uint8_t*)0x7fff001fee42 = t529;
    *(uint8_t*)0x7fff001fee41 = t530;
    *(uint64_t*)0x7fff001fee40 = v7430;

    // 0x141b01cc7: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v7443;

    // 0x141b01ccc: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
    *(uint64_t*)0x7fff001fee70 = v6516;

    // 0x141b01cd5: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v7467;

    // 0x141b01cde: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t552;
    *(uint8_t*)0x7fff001feece = t553;
    *(uint8_t*)0x7fff001feecd = t554;
    *(uint8_t*)0x7fff001feecc = t555;
    *(uint8_t*)0x7fff001feecb = t556;
    *(uint8_t*)0x7fff001feeca = t557;
    *(uint8_t*)0x7fff001feec9 = t558;
    *(uint64_t*)0x7fff001feec8 = v7480;

    // 0x141b01cea: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t559;
    *(uint8_t*)0x7fff001fef2e = t560;
    *(uint8_t*)0x7fff001fef2d = t561;
    *(uint8_t*)0x7fff001fef2c = t562;
    *(uint8_t*)0x7fff001fef2b = t563;
    *(uint8_t*)0x7fff001fef2a = t564;
    *(uint8_t*)0x7fff001fef29 = t565;
    *(uint64_t*)0x7fff001fef28 = v7493;

    // 0x141b01cf2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7059;

    // 0x141b01cfa: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t566;
    *(uint8_t*)0x7fff001fef46 = t567;
    *(uint8_t*)0x7fff001fef45 = t568;
    *(uint8_t*)0x7fff001fef44 = t569;
    *(uint8_t*)0x7fff001fef43 = t570;
    *(uint8_t*)0x7fff001fef42 = t571;
    *(uint8_t*)0x7fff001fef41 = t572;
    *(uint64_t*)0x7fff001fef40 = v7106;

    // 0x141b01d02: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t573;
    *(uint8_t*)0x7fff001fef66 = t574;
    *(uint8_t*)0x7fff001fef65 = t575;
    *(uint8_t*)0x7fff001fef64 = t576;
    *(uint8_t*)0x7fff001fef63 = t577;
    *(uint8_t*)0x7fff001fef62 = t578;
    *(uint8_t*)0x7fff001fef61 = t579;
    *(uint64_t*)0x7fff001fef60 = v7149;

    // 0x141b01d76: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t580;
    *(uint8_t*)0x7fff001fef96 = t581;
    *(uint8_t*)0x7fff001fef95 = t582;
    *(uint8_t*)0x7fff001fef94 = t583;
    *(uint8_t*)0x7fff001fef93 = t584;
    *(uint8_t*)0x7fff001fef92 = t585;
    *(uint8_t*)0x7fff001fef91 = t586;
    *(uint64_t*)0x7fff001fef90 = v7630;

    // 0x141b01d82: and edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t587;

    // 0x141b01da1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v7682;

    // 0x141b01dcf: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7719;

    // 0x1403bd4de: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd4e3;

    // 0x1403bd4eb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd4ef;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t595;
    *(uint8_t*)0x7fff001feff6 = t596;
    *(uint8_t*)0x7fff001feff5 = t597;
    *(uint8_t*)0x7fff001feff4 = t598;
    *(uint8_t*)0x7fff001feff3 = t599;
    *(uint8_t*)0x7fff001feff2 = t600;
    *(uint8_t*)0x7fff001feff1 = t601;
    *(uint64_t*)0x7fff001feff0 = v7958;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t602;
    *(uint8_t*)0x7fff001fefee = t603;
    *(uint8_t*)0x7fff001fefed = t604;
    *(uint8_t*)0x7fff001fefec = t605;
    *(uint8_t*)0x7fff001fefeb = t606;
    *(uint8_t*)0x7fff001fefea = t607;
    *(uint8_t*)0x7fff001fefe9 = t608;
    *(uint64_t*)0x7fff001fefe8 = v7966;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t609;
    *(uint8_t*)0x7fff001fefe6 = t610;
    *(uint8_t*)0x7fff001fefe5 = t611;
    *(uint8_t*)0x7fff001fefe4 = t612;
    *(uint8_t*)0x7fff001fefe3 = t613;
    *(uint8_t*)0x7fff001fefe2 = t614;
    *(uint8_t*)0x7fff001fefe1 = t615;
    *(uint64_t*)0x7fff001fefe0 = v7998;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v7996;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;
```
