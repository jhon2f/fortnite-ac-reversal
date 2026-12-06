# Devirtualized pseudocode — chain driver_140433c12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433c12` |
| seed | `0x64e9bec7a4e19b7e` |
| insns_emulated | `3863` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa3cceb053965557e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1201 |
| raw mem_writes | 6426 |
| stmts after lifting | 2667 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 746 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0xa3cceb05396541ca
   rcx = 0x947b65f3561be90b
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa3cceb0539655580
```

## CSE common sub-expressions

```
    t1 = (v4729 ^ v4725)
    t2 = (v4731 * v4725)
    t3 = (v4742 >> 0x3c)
    t4 = (v4751 >> 0x20)
    t5 = (v4753 >> (zext<64>(extract<7:0>(v4744)) & 0x3f))
    t6 = (v4760 ^ v4738)
    t7 = (v4790 * v4725)
    t8 = (v4803 ^ v4801)
    t9 = (v4805 * v4801)
   t10 = (v4816 >> 0x3c)
   t11 = (v4825 >> 0x20)
   t12 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t13 = (v4834 ^ v4812)
   t14 = (v4841 * v4801)
   t15 = (v4848 ^ v4797)
   t16 = (v4861 ^ v4859)
   t17 = (v4863 * v4859)
   t18 = (v4874 >> 0x3c)
   t19 = (v4883 >> 0x20)
   t20 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t21 = (v4899 + v4852)
   t22 = (v4892 ^ v4870)
   t23 = (v4909 * v4859)
   t24 = (v4916 ^ v4797)
   t25 = (v4929 ^ v4927)
   t26 = (v4931 * v4927)
   t27 = (v4942 >> 0x3c)
   t28 = (v4951 >> 0x20)
   t29 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t30 = (v4967 ^ v4920)
   t31 = (v4960 ^ v4938)
   t32 = (v4976 * v4927)
   t33 = (v4983 ^ v4797)
   t34 = (v4994 ^ v4987)
   t35 = (v4996 | v4969)
   t36 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
   t37 = (v5062 ^ v5060)
   t38 = (v5064 * v5060)
   t39 = (v5075 >> 0x3c)
   t40 = (v5084 >> 0x20)
   t41 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
   t42 = (v5093 ^ v5071)
   t43 = (v5100 * v5060)
   t44 = (v5107 ^ v4797)
   t45 = concat(0x0, ((v5133 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5181)
   t47 = (v4901 * v5182)
   t48 = (v5447 - v5419)
   t49 = (v5457 + v5419)
   t50 = (v5574 - v5566)
   t51 = (v5584 + v5576)
   t52 = (v5612 ^ v5608)
   t53 = (v5614 * v5608)
   t54 = (v5625 >> 0x3c)
   t55 = (v5634 >> 0x20)
   t56 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
   t57 = (v5652 ^ v5650)
   t58 = (v5654 * v5650)
   t59 = (v5665 >> 0x3c)
   t60 = (v5674 >> 0x20)
   t61 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
   t62 = (v5643 ^ v5621)
   t63 = (v5690 * v5608)
   t64 = (v5683 ^ v5661)
   t65 = (v5701 * v5650)
   t66 = (v5708 ^ v5697)
   t67 = (v5719 ^ v5712)
   t68 = (v5730 ^ v5728)
   t69 = (v5732 * v5728)
   t70 = (v5743 >> 0x3c)
   t71 = (v5752 >> 0x20)
   t72 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t73 = (v5761 ^ v5739)
   t74 = (v5768 * v5728)
   t75 = (v5775 ^ v5697)
   t76 = (v5786 ^ v5779)
   t77 = (v5804 - v5606)
   t78 = (v5788 | v5721)
   t79 = concat(0x0, ((v5836 == 1) ? 0x1 : 0x0))
   t80 = (v5842 ^ v5840)
   t81 = (v5844 * v5840)
   t82 = (v5855 >> 0x3c)
   t83 = (v5864 >> 0x20)
   t84 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
   t85 = (v5873 ^ v5851)
   t86 = (v5887 * v5840)
   t87 = (v5894 ^ v5697)
   t88 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
   t89 = (v5610 ^ v5941)
   t90 = (v5943 * v5941)
   t91 = (v5954 >> 0x3c)
   t92 = (v5963 >> 0x20)
   t93 = (v5965 >> (zext<64>(extract<7:0>(v5956)) & 0x3f))
   t94 = (v5972 ^ v5950)
   t95 = (v5979 * v5941)
   t96 = (v5986 ^ v5697)
   t97 = (v6008 - v5606)
   t98 = (v6039 + v6031)
   t99 = (v6174 - v6166)
  t100 = concat(extract<63:8>(v5990), 0x0)
  t101 = (v6488 - v5606)
  t102 = (v6522 + v6514)
  t103 = (v6166 + v2792)
  t104 = (v6548 + v6540)
  t105 = zext<?>(v6619)
  t106 = zext<?>(v6622)
  t107 = (v6630 >> 0x1b)
  t108 = concat(0x0, ((v6648 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6656)
  t110 = (v6665 << 0x1b)
  t111 = (v6623 | v6667)
  t112 = (v6681 >> 0x36)
  t113 = concat(0x0, ((v6702 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6706)
  t115 = zext<?>(v6714)
  t116 = (v6723 & v6674)
  t117 = (v6715 << 0x36)
  t118 = (v6725 | v6732)
  t119 = (v6759 ^ v2982)
  t120 = (v6774 - v6739)
  t121 = (v6784 * v6786)
  t122 = (v6739 + v6788)
  t123 = (v6767 - v6792)
  t124 = (v6792 + v6810)
  t125 = (v6810 + v6788)
  t126 = (v6776 - v6822)
  t127 = (v6861 - v6876)
  t128 = (v6907 - v6876)
  t129 = (v7113 - v7106)
  t130 = (v7115 + v7123)
  t131 = (v7125 * v6786)
  t132 = (v7123 - v7127)
  t133 = (v7326 - v7106)
  t134 = (v7310 + v7328)
  t135 = (v7328 + v3034)
  t136 = (v7318 + v7115)
  t137 = (v7127 + v7106)
  t138 = (v7344 - v7368)
  t139 = (v7352 - v7368)
  t140 = (v7360 + v7368)
  t141 = (v7441 + v7433)
  t142 = (v7476 - v7478)
  t143 = (v7490 * v7480)
  t144 = (v7505 - v7478)
  t145 = (v7524 - v7492)
  t146 = (v7540 + v7532)
  t147 = (v7492 + v7478)
  t148 = (v7480 - v7492)
  t149 = (v7550 + v7560)
  t150 = (v7552 - v7560)
  t151 = zext<?>(v7605)
  t152 = zext<?>(v7613)
  t153 = zext<?>(v7618)
  t154 = (v7627 - v3073)
  t155 = (v7133 | v7488)
  t156 = (v7637 * v7629)
  t157 = zext<?>(v7681)
  t158 = zext<?>(v7689)
  t159 = (v7717 >> 0x18)
  t160 = zext<?>(v7726)
  t161 = zext<?>(v7729)
  t162 = concat(0x0, (((~(v7746) & ~(v7750)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v7763) & ~(v7767)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7771)
  t165 = zext<?>(v7782)
  t166 = zext<?>(v7790)
  t167 = zext<?>(v7799)
  t168 = zext<?>(v7808)
  t169 = (v7800 << 0x18)
  t170 = (v7690 | v7816)
  t171 = (v7830 >> 0x30)
  t172 = zext<?>(v7850)
  t173 = concat(0x0, (((~(v7867) & ~(v7871)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7875)
  t175 = concat(0x0, ((v7896 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7900)
  t177 = zext<?>(v7908)
  t178 = concat(0x0, (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7987)
  t180 = zext<?>(v7996)
  t181 = concat(0x0, ((v8017 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v8021)
  t183 = zext<?>(v8029)
  t184 = zext<?>(v8037)
  t185 = zext<?>(v8046)
  t186 = zext<?>(v8055)
  t187 = zext<?>(v8064)
  t188 = (v8073 & v7823)
  t189 = (v8065 << 0x30)
  t190 = (v8075 | v8082)
  t191 = (v7629 - v8096)
  t192 = (v8106 + v8096)
  t193 = (v8116 - v8108)
  t194 = (v8180 | v8182)
  t195 = (v8178 + v8182)
  t196 = (v8191 - v8184)
  t197 = (v8089 - v8203)
  t198 = (v8219 & v8221)
  t199 = (v8193 & v8221)
  t200 = (v8182 >> 0x24)
  t201 = zext<?>(v8253)
  t202 = zext<?>(v8269)
  t203 = (v8195 & v8221)
  t204 = zext<?>(v8293)
  t205 = (v8294 << 0x24)
  t206 = (v8278 - v8203)
  t207 = (v8320 + v8313)
  t208 = (v8430 * v8432)
  t209 = (v8432 - v8438)
  t210 = (v8440 * v8413)
  t211 = zext<?>(v8452)
  t212 = (v8455 * v8457)
  t213 = (v8457 - v8453)
  t214 = (v8463 * v8413)
  t215 = (v8413 * v8403)
  t216 = (v8422 - v8475)
  t217 = (v8479 + v4107)
  t218 = (v8403 - v8475)
  t219 = (v8475 + v3639)
  t220 = (v8448 + v8438)
  t221 = (v8562 - v8554)
  t222 = (v8434 - v8554)
  t223 = (v8471 + v8453)
  t224 = (v8633 - v8625)
  t225 = (v8459 - v8625)
  t226 = (v8817 - v8810)
  t227 = (v8819 + v8827)
  t228 = (v8837 * v8839)
  t229 = (v8847 - v8841)
  t230 = (v8865 + v8863)
  t231 = (v8877 + v8841)
  t232 = (v8829 - v8881)
  t233 = (v8881 + v8810)
  t234 = (v8921 - v8913)
  t235 = (v8923 + v8827)
  t236 = (v8967 + v8959)
  t237 = (v9004 + v5990)
  t238 = (v9116 * v8839)
  t239 = (v9122 * v8839)
  t240 = (v9128 + v9124)
  t241 = (v9124 - v9138)
  t242 = (v9150 + v9142)
  t243 = (v9172 + v9164)
  t244 = (v9194 + v9186)
  t245 = (v9216 + v9208)
  t246 = (v9238 + v9230)
  t247 = (v9118 + v2943)
  t248 = (v9252 + v9138)
  t249 = (v9308 + v9300)
  t250 = (v9310 + v6598)
  t251 = (v9494 * v9492)
  t252 = (v9500 >> 0x20)
  t253 = (v9509 >> 0x3c)
  t254 = (v9502 >> (zext<64>(extract<7:0>(v9511)) & 0x3f))
  t255 = (v9518 ^ v9496)
  t256 = (v9525 * v9492)
  t257 = (v9532 ^ v9488)
  t258 = (v9556 * v9536)
  t259 = (v9562 ^ v9488)
  t260 = (v9564 ^ v9558)
  t261 = (v9536 * v9490)
  t262 = (v9582 - v9578)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2403)
  t327 = extract<55:48>(v2403)
  t328 = extract<47:40>(v2403)
  t329 = extract<39:32>(v2403)
  t330 = extract<31:24>(v2403)
  t331 = extract<23:16>(v2403)
  t332 = extract<15:8>(v2403)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2805)
  t348 = extract<55:48>(v2805)
  t349 = extract<47:40>(v2805)
  t350 = extract<39:32>(v2805)
  t351 = extract<31:24>(v2805)
  t352 = extract<23:16>(v2805)
  t353 = extract<15:8>(v2805)
  t354 = extract<63:56>(v2818)
  t355 = extract<55:48>(v2818)
  t356 = extract<47:40>(v2818)
  t357 = extract<39:32>(v2818)
  t358 = extract<31:24>(v2818)
  t359 = extract<23:16>(v2818)
  t360 = extract<15:8>(v2818)
  t361 = extract<63:56>(v2897)
  t362 = extract<55:48>(v2897)
  t363 = extract<47:40>(v2897)
  t364 = extract<39:32>(v2897)
  t365 = extract<31:24>(v2897)
  t366 = extract<23:16>(v2897)
  t367 = extract<15:8>(v2897)
  t368 = extract<63:56>(v2930)
  t369 = extract<55:48>(v2930)
  t370 = extract<47:40>(v2930)
  t371 = extract<39:32>(v2930)
  t372 = extract<31:24>(v2930)
  t373 = extract<23:16>(v2930)
  t374 = extract<15:8>(v2930)
  t375 = extract<63:56>(v2956)
  t376 = extract<55:48>(v2956)
  t377 = extract<47:40>(v2956)
  t378 = extract<39:32>(v2956)
  t379 = extract<31:24>(v2956)
  t380 = extract<23:16>(v2956)
  t381 = extract<15:8>(v2956)
  t382 = extract<63:56>(v2982)
  t383 = extract<55:48>(v2982)
  t384 = extract<47:40>(v2982)
  t385 = extract<39:32>(v2982)
  t386 = extract<31:24>(v2982)
  t387 = extract<23:16>(v2982)
  t388 = extract<15:8>(v2982)
  t389 = extract<63:56>(v2995)
  t390 = extract<55:48>(v2995)
  t391 = extract<47:40>(v2995)
  t392 = extract<39:32>(v2995)
  t393 = extract<31:24>(v2995)
  t394 = extract<23:16>(v2995)
  t395 = extract<15:8>(v2995)
  t396 = extract<63:56>(v3008)
  t397 = extract<55:48>(v3008)
  t398 = extract<47:40>(v3008)
  t399 = extract<39:32>(v3008)
  t400 = extract<31:24>(v3008)
  t401 = extract<23:16>(v3008)
  t402 = extract<15:8>(v3008)
  t403 = extract<63:56>(v3021)
  t404 = extract<55:48>(v3021)
  t405 = extract<47:40>(v3021)
  t406 = extract<39:32>(v3021)
  t407 = extract<31:24>(v3021)
  t408 = extract<23:16>(v3021)
  t409 = extract<15:8>(v3021)
  t410 = extract<63:56>(v3034)
  t411 = extract<55:48>(v3034)
  t412 = extract<47:40>(v3034)
  t413 = extract<39:32>(v3034)
  t414 = extract<31:24>(v3034)
  t415 = extract<23:16>(v3034)
  t416 = extract<15:8>(v3034)
  t417 = extract<63:56>(v3073)
  t418 = extract<55:48>(v3073)
  t419 = extract<47:40>(v3073)
  t420 = extract<39:32>(v3073)
  t421 = extract<31:24>(v3073)
  t422 = extract<23:16>(v3073)
  t423 = extract<15:8>(v3073)
  t424 = extract<63:56>(v3460)
  t425 = extract<55:48>(v3460)
  t426 = extract<47:40>(v3460)
  t427 = extract<39:32>(v3460)
  t428 = extract<31:24>(v3460)
  t429 = extract<23:16>(v3460)
  t430 = extract<15:8>(v3460)
  t431 = (v5111 - v5118)
  t432 = (extract<31:0>(v5137) & extract<31:0>(v5058))
  t433 = extract<63:56>(v5182)
  t434 = extract<55:48>(v5182)
  t435 = extract<47:40>(v5182)
  t436 = extract<39:32>(v5182)
  t437 = extract<31:24>(v5181)
  t438 = extract<23:16>(v5181)
  t439 = extract<15:8>(v5181)
  t440 = (v5898 - v5905)
  t441 = extract<63:56>(v5990)
  t442 = extract<55:48>(v5990)
  t443 = extract<47:40>(v5990)
  t444 = extract<39:32>(v5990)
  t445 = extract<31:24>(v5990)
  t446 = extract<23:16>(v5990)
  t447 = extract<15:8>(v5990)
  t448 = extract<63:56>(v5606)
  t449 = extract<55:48>(v5606)
  t450 = extract<47:40>(v5606)
  t451 = extract<39:32>(v5606)
  t452 = extract<31:24>(v5606)
  t453 = extract<23:16>(v5606)
  t454 = extract<15:8>(v5606)
  t455 = extract<63:56>(v6598)
  t456 = extract<55:48>(v6598)
  t457 = extract<47:40>(v6598)
  t458 = extract<39:32>(v6598)
  t459 = extract<31:24>(v6598)
  t460 = extract<23:16>(v6598)
  t461 = extract<15:8>(v6598)
  t462 = extract<31:0>((0x4 + v6617))
  t463 = (v6619 & 0x7ffffff)
  t464 = (v6622 - 0x4)
  t465 = (extract<31:0>(v6632) + extract<31:0>(v6654))
  t466 = (v6656 & 0x7ffffff)
  t467 = (extract<31:0>(v6704) & extract<31:0>(v6654))
  t468 = (v6706 + extract<31:0>(v6683))
  t469 = extract<63:56>(v7008)
  t470 = extract<55:48>(v7008)
  t471 = extract<47:40>(v7008)
  t472 = extract<39:32>(v7008)
  t473 = extract<31:24>(v7008)
  t474 = extract<23:16>(v7008)
  t475 = extract<15:8>(v7008)
  t476 = extract<63:56>(v7457)
  t477 = extract<55:48>(v7457)
  t478 = extract<47:40>(v7457)
  t479 = extract<39:32>(v7457)
  t480 = extract<31:24>(v7457)
  t481 = extract<23:16>(v7457)
  t482 = extract<15:8>(v7457)
  t483 = (0xed410d7e | extract<31:0>(v7603))
  t484 = extract<31:0>((v7599 + v7603))
  t485 = (v7613 - v7605)
  t486 = extract<63:56>(v7637)
  t487 = extract<55:48>(v7637)
  t488 = extract<47:40>(v7637)
  t489 = extract<39:32>(v7637)
  t490 = extract<31:24>(v7637)
  t491 = extract<23:16>(v7637)
  t492 = extract<15:8>(v7637)
  t493 = extract<63:56>(v7655)
  t494 = extract<55:48>(v7655)
  t495 = extract<47:40>(v7655)
  t496 = extract<39:32>(v7655)
  t497 = extract<31:24>(v7655)
  t498 = extract<23:16>(v7655)
  t499 = extract<15:8>(v7655)
  t500 = (v7613 & 0xffffff)
  t501 = (v7618 & 0xffffff)
  t502 = extract<31:0>((v7701 + v7719))
  t503 = (0xeb52daed | extract<31:0>(v7719))
  t504 = (0x410d7e - v7681)
  t505 = (v7689 - v7681)
  t506 = (v7726 + extract<31:0>(v7752))
  t507 = (v7771 & 0xffffff)
  t508 = (v7771 - v7729)
  t509 = (v7790 - extract<31:0>(v7769))
  t510 = (0xffffff & v7799)
  t511 = (0xb5eb | extract<31:0>(v7832))
  t512 = (0x52daed - v7782)
  t513 = (extract<31:0>(v7719) + extract<31:0>(v7752))
  t514 = (v7875 & 0xffffff)
  t515 = (extract<31:0>(v7898) & extract<31:0>(v7752))
  t516 = (v7900 | extract<31:0>(v7873))
  t517 = (v7808 - v7782)
  t518 = extract<63:56>(v7933)
  t519 = extract<55:48>(v7933)
  t520 = extract<47:40>(v7933)
  t521 = extract<39:32>(v7933)
  t522 = extract<31:24>(v7933)
  t523 = extract<23:16>(v7933)
  t524 = extract<15:8>(v7933)
  t525 = extract<63:56>(v7946)
  t526 = extract<55:48>(v7946)
  t527 = extract<47:40>(v7946)
  t528 = extract<39:32>(v7946)
  t529 = extract<31:24>(v7946)
  t530 = extract<23:16>(v7946)
  t531 = extract<15:8>(v7946)
  t532 = extract<63:56>(v7959)
  t533 = extract<55:48>(v7959)
  t534 = extract<47:40>(v7959)
  t535 = extract<39:32>(v7959)
  t536 = extract<31:24>(v7959)
  t537 = extract<23:16>(v7959)
  t538 = extract<15:8>(v7959)
  t539 = extract<63:56>(v7591)
  t540 = extract<55:48>(v7591)
  t541 = extract<47:40>(v7591)
  t542 = extract<39:32>(v7591)
  t543 = extract<31:24>(v7591)
  t544 = extract<23:16>(v7591)
  t545 = extract<15:8>(v7591)
  t546 = (v7729 + extract<31:0>(v7769))
  t547 = -(v7987)
  t548 = (v7996 & 0xffffff)
  t549 = (extract<31:0>(v8019) & extract<31:0>(v7769))
  t550 = (v8021 | extract<31:0>(v7985))
  t551 = (v8029 + v7850)
  t552 = (0xb5eb + extract<31:0>(v7832))
  t553 = (v8046 + v7908)
  t554 = (v8055 - v8037)
  t555 = (0xb5eb52d | extract<31:0>(v8237))
  t556 = (v8230 - v8223)
  t557 = ((0xb5eb52d + extract<31:0>(v8237)) + zext<?>(v8263))
  t558 = (v8230 - v8278)
  t559 = (v8269 - (v8253 + zext<?>(v8287)))
  t560 = extract<63:56>(v8170)
  t561 = extract<55:48>(v8170)
  t562 = extract<47:40>(v8170)
  t563 = extract<39:32>(v8170)
  t564 = extract<31:24>(v8170)
  t565 = extract<23:16>(v8170)
  t566 = extract<15:8>(v8170)
  t567 = extract<63:56>(v8372)
  t568 = extract<55:48>(v8372)
  t569 = extract<47:40>(v8372)
  t570 = extract<39:32>(v8372)
  t571 = extract<31:24>(v8372)
  t572 = extract<23:16>(v8372)
  t573 = extract<15:8>(v8372)
  t574 = extract<31:0>(v8358)
  t575 = extract<63:56>(v8535)
  t576 = extract<55:48>(v8535)
  t577 = extract<47:40>(v8535)
  t578 = extract<39:32>(v8535)
  t579 = extract<31:24>(v8535)
  t580 = extract<23:16>(v8535)
  t581 = extract<15:8>(v8535)
  t582 = extract<63:56>(v8606)
  t583 = extract<55:48>(v8606)
  t584 = extract<47:40>(v8606)
  t585 = extract<39:32>(v8606)
  t586 = extract<31:24>(v8606)
  t587 = extract<23:16>(v8606)
  t588 = extract<15:8>(v8606)
  t589 = extract<63:56>(v8677)
  t590 = extract<55:48>(v8677)
  t591 = extract<47:40>(v8677)
  t592 = extract<39:32>(v8677)
  t593 = extract<31:24>(v8677)
  t594 = extract<23:16>(v8677)
  t595 = extract<15:8>(v8677)
  t596 = extract<63:56>(v8981)
  t597 = extract<55:48>(v8981)
  t598 = extract<47:40>(v8981)
  t599 = extract<39:32>(v8981)
  t600 = extract<31:24>(v8981)
  t601 = extract<23:16>(v8981)
  t602 = extract<15:8>(v8981)
  t603 = extract<63:56>(v9364)
  t604 = extract<55:48>(v9364)
  t605 = extract<47:40>(v9364)
  t606 = extract<39:32>(v9364)
  t607 = extract<31:24>(v9364)
  t608 = extract<23:16>(v9364)
  t609 = extract<15:8>(v9364)
  t610 = extract<63:56>(v9372)
  t611 = extract<55:48>(v9372)
  t612 = extract<47:40>(v9372)
  t613 = extract<39:32>(v9372)
  t614 = extract<31:24>(v9372)
  t615 = extract<23:16>(v9372)
  t616 = extract<15:8>(v9372)
  t617 = extract<63:56>(v9404)
  t618 = extract<55:48>(v9404)
  t619 = extract<47:40>(v9404)
  t620 = extract<39:32>(v9404)
  t621 = extract<31:24>(v9404)
  t622 = extract<23:16>(v9404)
  t623 = extract<15:8>(v9404)
  t624 = extract<63:56>(v9402)
  t625 = extract<55:48>(v9402)
  t626 = extract<47:40>(v9402)
  t627 = extract<39:32>(v9402)
  t628 = extract<31:24>(v9402)
  t629 = extract<23:16>(v9402)
  t630 = extract<15:8>(v9402)
  t631 = extract<63:56>(v9358)
  t632 = extract<55:48>(v9358)
  t633 = extract<47:40>(v9358)
  t634 = extract<39:32>(v9358)
  t635 = extract<31:24>(v9358)
  t636 = extract<23:16>(v9358)
  t637 = extract<15:8>(v9358)
  t638 = extract<7:0>(v9584)
  t639 = (0x2 * extract<7:0>(v9584))
  t640 = (0x3 * extract<7:0>(v9584))
  t641 = (0x4 * extract<7:0>(v9584))
  t642 = (0x5 * extract<7:0>(v9584))
  t643 = (0x6 * extract<7:0>(v9584))
  t644 = (0x7 * extract<7:0>(v9584))
  t645 = (0x8 * extract<7:0>(v9584))
  t646 = (0x9 * extract<7:0>(v9584))
  t647 = (0xa * extract<7:0>(v9584))
  t648 = (0xb * extract<7:0>(v9584))
  t649 = (0xc * extract<7:0>(v9584))
  t650 = (0xd * extract<7:0>(v9584))
  t651 = (0xe * extract<7:0>(v9584))
  t652 = (0xf * extract<7:0>(v9584))
  t653 = (0x10 * extract<7:0>(v9584))
  t654 = (0x11 * extract<7:0>(v9584))
  t655 = (0x12 * extract<7:0>(v9584))
  t656 = (0x13 * extract<7:0>(v9584))
  t657 = (0x14 * extract<7:0>(v9584))
  t658 = (0x15 * extract<7:0>(v9584))
  t659 = (0x16 * extract<7:0>(v9584))
  t660 = (0x17 * extract<7:0>(v9584))
  t661 = (0x18 * extract<7:0>(v9584))
  t662 = (0x19 * extract<7:0>(v9584))
  t663 = (0x1a * extract<7:0>(v9584))
  t664 = (0x1b * extract<7:0>(v9584))
  t665 = (0x1c * extract<7:0>(v9584))
  t666 = (0x1d * extract<7:0>(v9584))
  t667 = (0x1e * extract<7:0>(v9584))
  t668 = (0x1f * extract<7:0>(v9584))
  t669 = (0x20 * extract<7:0>(v9584))
  t670 = (0x21 * extract<7:0>(v9584))
  t671 = (0x22 * extract<7:0>(v9584))
  t672 = (0x23 * extract<7:0>(v9584))
  t673 = (0x24 * extract<7:0>(v9584))
  t674 = (0x25 * extract<7:0>(v9584))
  t675 = (0x26 * extract<7:0>(v9584))
  t676 = (0x27 * extract<7:0>(v9584))
  t677 = (0x28 * extract<7:0>(v9584))
  t678 = (0x29 * extract<7:0>(v9584))
  t679 = (0x2a * extract<7:0>(v9584))
  t680 = (0x2b * extract<7:0>(v9584))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400aa355: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b9fd27: mov rbp, rsp
    rbp = v2770;

    // 0x142b9fd31: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b9fd3c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b9fd48: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b9fd56: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142b9fd7d: mov r11, rdx
    r11 = v2861;

    // 0x142b9fd80: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142b9fd92: mov rdx, rax
    rdx = v2869;

    // 0x142b9fda5: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x142b9fdae: imul r8, r11
    r8 = v2889;

    // 0x142b9fdb8: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142b9fdc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142b9fdd6: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142b9fde5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142b9fdf1: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x142b9fdfd: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142b9fe0c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142b9fe18: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x142b9fe27: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142b9fe51: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b9fe7b: mov r8, rax
    r8 = v2869;

    // 0x142b9fe8e: imul r9, r11
    r9 = v3120;

    // 0x142b9feb3: mov r8, rax
    r8 = v2869;

    // 0x142b9fec6: imul r9, r11
    r9 = v3182;

    // 0x142b9feeb: mov r8, rax
    r8 = v2869;

    // 0x142b9fefe: imul r9, r11
    r9 = v3244;

    // 0x142b9ff23: mov rdi, rax
    rdi = v2869;

    // 0x142b9ff36: imul r8, r11
    r8 = v3306;

    // 0x142b9ff5b: mov rdi, rax
    rdi = v2869;

    // 0x142b9ff6e: imul r8, r11
    r8 = v3368;

    // 0x142b9ff93: mov rdi, rax
    rdi = v2869;

    // 0x142b9ffa6: imul r8, r11
    r8 = v3430;

    // 0x142b9ffba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3008;

    // 0x142b9ffcf: mov rdx, rax
    rdx = v2869;

    // 0x142b9ffe2: imul rdi, r11
    rdi = v3494;

    // 0x142ba004d: imul rax, r11
    rax = v3614;

    // 0x142ba0094: imul rax, r11
    rax = v3698;

    // 0x142ba00b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v2969;

    // 0x142ba00b8: mov r15, r8
    r15 = v3739;

    // 0x142ba00be: mov r14, r8
    r14 = v3739;

    // 0x142ba00cf: mov rcx, rbx
    rcx = v3766;

    // 0x142ba00dd: mov r10, rdx
    r10 = v3779;

    // 0x142ba00eb: add r10, r11
    r10 = v3792;

    // 0x142ba00ee: mov r9, r10
    r9 = v3796;

    // 0x142ba00f1: add r10, rcx
    r10 = v3772;

    // 0x142ba0108: add r12, r12
    r12 = v3827;

    // 0x142ba0115: add rcx, r10
    rcx = v3842;

    // 0x142ba0118: mov rdi, rcx
    rdi = v3844;

    // 0x142ba011b: sub rcx, r12
    rcx = v3844;

    // 0x142ba016a: mov r15, rbx
    r15 = v3936;

    // 0x142ba01b1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3639;

    // 0x142ba01ca: mov rdx, r15
    rdx = v4107;

    // 0x142ba01e1: mov r15, qword ptr [rbp - 0x98]
    r15 = v2865;

    // 0x142ba01e8: mov rcx, r15
    rcx = v4136;

    // 0x142ba0205: mov rcx, rdx
    rcx = v4114;

    // 0x142ba0227: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2943;

    // 0x142ba022e: mov rdx, r14
    rdx = v4205;

    // 0x142ba0265: sub r9, rdi
    r9 = v4257;

    // 0x142ba02a2: mov rdx, r11
    rdx = v4140;

    // 0x142ba02a5: mov rcx, qword ptr [rcx + r11]
    rcx = v4079;

    // 0x142ba02b0: mov rax, qword ptr [rax + r11]
    rax = v4079;

    // 0x142ba02bb: add rdi, r11
    rdi = v4140;

    // 0x142ba02c6: add rdx, rbx
    rdx = v4327;

    // 0x142ba02cd: sub r9, rbx
    r9 = v4319;

    // 0x142ba02dd: mov rdi, rax
    rdi = v4407;

    // 0x142ba030a: mov r11, qword ptr [rbp - 0x10]
    r11 = v2863;

    // 0x142ba030e: imul rdx, r11
    rdx = v4445;

    // 0x142ba0346: sub rax, rcx
    rax = v4507;

    // 0x142ba0359: add rdx, rcx
    rdx = v4533;

    // 0x142ba0360: add rdx, r9
    rdx = v4541;

    // 0x142ba0391: imul rax, r11
    rax = v4600;

    // 0x142ba03cd: sub rcx, rbx
    rcx = v4671;

    // 0x142ba03e0: add rax, rbx
    rax = v4697;

    // 0x142ba03f0: mov rdx, rcx
    rdx = v4715;

    // 0x142ba03fd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x142ba0401: mov r14, rsi
    r14 = v4727;

    // 0x142ba0404: xor r14, rbx
    r14 = t1;

    // 0x142ba0407: imul r14, rbx
    r14 = t2;

    // 0x142ba040b: mov rcx, r14
    rcx = v4738;

    // 0x142ba040e: shr rcx, 0x3c
    rcx = t3;

    // 0x142ba0412: mov rax, r14
    rax = v4738;

    // 0x142ba0415: shr rax, 0x20
    rax = t4;

    // 0x142ba0419: shr rax, cl
    rax = t5;

    // 0x142ba0420: add rdx, r9
    rdx = v4723;

    // 0x142ba0427: xor rax, r14
    rax = t6;

    // 0x142ba042a: imul rax, rbx
    rax = t7;

    // 0x142ba0438: mov r14, rsi
    r14 = v4727;

    // 0x142ba043b: xor r14, r9
    r14 = t8;

    // 0x142ba043e: imul r14, r9
    r14 = t9;

    // 0x142ba0442: mov rcx, r14
    rcx = v4812;

    // 0x142ba0445: shr rcx, 0x3c
    rcx = t10;

    // 0x142ba0449: mov rbx, r14
    rbx = v4812;

    // 0x142ba044c: shr rbx, 0x20
    rbx = t11;

    // 0x142ba0450: shr rbx, cl
    rbx = t12;

    // 0x142ba0453: xor rbx, r14
    rbx = t13;

    // 0x142ba0456: imul rbx, r9
    rbx = t14;

    // 0x142ba045a: xor rbx, rax
    rbx = t15;

    // 0x142ba0467: mov r12, rsi
    r12 = v4727;

    // 0x142ba046a: xor r12, r15
    r12 = t16;

    // 0x142ba046d: imul r12, r15
    r12 = t17;

    // 0x142ba0471: mov rcx, r12
    rcx = v4870;

    // 0x142ba0474: shr rcx, 0x3c
    rcx = t18;

    // 0x142ba0478: mov r9, r12
    r9 = v4870;

    // 0x142ba047b: shr r9, 0x20
    r9 = t19;

    // 0x142ba047f: shr r9, cl
    r9 = t20;

    // 0x142ba048c: add r14, rbx
    r14 = t21;

    // 0x142ba048f: xor r9, r12
    r9 = t22;

    // 0x142ba0492: imul r9, r15
    r9 = t23;

    // 0x142ba0496: xor r9, rax
    r9 = t24;

    // 0x142ba04a3: mov r15, rsi
    r15 = v4727;

    // 0x142ba04a6: xor r15, rbx
    r15 = t25;

    // 0x142ba04a9: imul r15, rbx
    r15 = t26;

    // 0x142ba04ad: mov rcx, r15
    rcx = v4938;

    // 0x142ba04b0: shr rcx, 0x3c
    rcx = t27;

    // 0x142ba04b4: mov r12, r15
    r12 = v4938;

    // 0x142ba04b7: shr r12, 0x20
    r12 = t28;

    // 0x142ba04bb: shr r12, cl
    r12 = t29;

    // 0x142ba04c8: xor rcx, r9
    rcx = t30;

    // 0x142ba04cb: xor r12, r15
    r12 = t31;

    // 0x142ba04ce: imul r12, rbx
    r12 = t32;

    // 0x142ba04d2: xor r12, rax
    r12 = t33;

    // 0x142ba04df: xor r9, r12
    r9 = t34;

    // 0x142ba04f8: or r9, rcx
    r9 = t35;

    // 0x142ba04fb: sete bl
    rbx = t36;

    // 0x142ba0508: mov r15, rsi
    r15 = v4727;

    // 0x142ba050b: xor r15, r9
    r15 = t37;

    // 0x142ba050e: imul r15, r9
    r15 = t38;

    // 0x142ba0512: mov rcx, r15
    rcx = v5071;

    // 0x142ba0515: shr rcx, 0x3c
    rcx = t39;

    // 0x142ba0519: mov r12, r15
    r12 = v5071;

    // 0x142ba051c: shr r12, 0x20
    r12 = t40;

    // 0x142ba0520: shr r12, cl
    r12 = t41;

    // 0x142ba0523: xor r12, r15
    r12 = t42;

    // 0x142ba0526: imul r12, r9
    r12 = t43;

    // 0x142ba052a: xor r12, rax
    r12 = t44;

    // 0x142ba053c: sete cl
    rcx = t45;

    // 0x142ba053f: mov rsi, rcx
    rsi = v5135;

    // 0x142ba054c: mov r8, qword ptr [rbp - 0x48]
    r8 = v2969;

    // 0x142ba0550: mov r15, r8
    r15 = v5141;

    // 0x142ba0553: xor r15, r9
    r15 = v5139;

    // 0x142ba055a: mov rcx, r15
    rcx = v5152;

    // 0x142ba0561: mov rax, r15
    rax = v5152;

    // 0x142ba056b: and esi, ebx
    rsi = t46;

    // 0x142ba0585: mov rbx, r8
    rbx = v5141;

    // 0x142ba0588: xor rbx, r9
    rbx = v5211;

    // 0x142ba058f: mov rcx, rbx
    rcx = v5222;

    // 0x142ba0596: mov r15, rbx
    r15 = v5222;

    // 0x142ba05c1: mov r12, r8
    r12 = v5141;

    // 0x142ba05c4: xor r12, r15
    r12 = v5278;

    // 0x142ba05cb: mov rcx, r12
    rcx = v5289;

    // 0x142ba05d2: mov rbx, r12
    rbx = v5289;

    // 0x142ba05f0: mov r12, r8
    r12 = v5141;

    // 0x142ba05f3: xor r12, r15
    r12 = v5336;

    // 0x142ba05fa: mov rcx, r12
    rcx = v5347;

    // 0x142ba0601: mov r13, r12
    r13 = v5347;

    // 0x142ba0632: imul r14, rsi
    r14 = t47;

    // 0x142ba0636: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2833;

    // 0x142ba063c: mov rdx, r11
    rdx = v4453;

    // 0x142ba0652: sub r9, r14
    r9 = t48;

    // 0x142ba0655: imul r9, rsi
    r9 = v5449;

    // 0x142ba066c: mov r15, r8
    r15 = v5141;

    // 0x142ba066f: xor r15, rbx
    r15 = v5477;

    // 0x142ba0676: mov rcx, r15
    rcx = v5488;

    // 0x142ba067d: mov r12, r15
    r12 = v5488;

    // 0x142ba0687: mov rcx, rsi
    rcx = v5475;

    // 0x142ba06a4: add r9, r14
    r9 = t49;

    // 0x142ba06a7: mov rax, r12
    rax = v5548;

    // 0x142ba06aa: sub rax, r9
    rax = t50;

    // 0x142ba06b7: add rdx, rax
    rdx = t51;

    // 0x142ba06be: add rdx, r9
    rdx = v5566;

    // 0x142ba06c1: mov rsi, rdx
    rsi = v5598;

    // 0x142ba06ce: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3034;

    // 0x142ba06d2: mov rbx, rdx
    rbx = v5610;

    // 0x142ba06d5: xor rbx, r9
    rbx = t52;

    // 0x142ba06d8: imul rbx, r9
    rbx = t53;

    // 0x142ba06dc: mov rcx, rbx
    rcx = v5621;

    // 0x142ba06df: shr rcx, 0x3c
    rcx = t54;

    // 0x142ba06e3: mov rax, rbx
    rax = v5621;

    // 0x142ba06e6: shr rax, 0x20
    rax = t55;

    // 0x142ba06ea: shr rax, cl
    rax = t56;

    // 0x142ba06f7: mov r15, rdx
    r15 = v5610;

    // 0x142ba06fa: xor r15, r14
    r15 = t57;

    // 0x142ba06fd: imul r15, r14
    r15 = t58;

    // 0x142ba0701: mov rcx, r15
    rcx = v5661;

    // 0x142ba0704: shr rcx, 0x3c
    rcx = t59;

    // 0x142ba0708: mov r12, r15
    r12 = v5661;

    // 0x142ba070b: shr r12, 0x20
    r12 = t60;

    // 0x142ba070f: shr r12, cl
    r12 = t61;

    // 0x142ba0712: xor rax, rbx
    rax = t62;

    // 0x142ba0715: imul rax, r9
    rax = t63;

    // 0x142ba0719: xor r12, r15
    r12 = t64;

    // 0x142ba071c: imul r12, r14
    r12 = t65;

    // 0x142ba0720: xor r12, rax
    r12 = t66;

    // 0x142ba072d: xor r9, r12
    r9 = t67;

    // 0x142ba073a: mov r14, rdx
    r14 = v5610;

    // 0x142ba073d: xor r14, rbx
    r14 = t68;

    // 0x142ba0740: imul r14, rbx
    r14 = t69;

    // 0x142ba0744: mov rcx, r14
    rcx = v5739;

    // 0x142ba0747: shr rcx, 0x3c
    rcx = t70;

    // 0x142ba074b: mov r15, r14
    r15 = v5739;

    // 0x142ba074e: shr r15, 0x20
    r15 = t71;

    // 0x142ba0752: shr r15, cl
    r15 = t72;

    // 0x142ba0755: xor r15, r14
    r15 = t73;

    // 0x142ba0758: imul r15, rbx
    r15 = t74;

    // 0x142ba075c: xor r15, rax
    r15 = t75;

    // 0x142ba0769: xor rcx, r15
    rcx = t76;

    // 0x142ba077c: sub r14, rsi
    r14 = t77;

    // 0x142ba078e: or rcx, r9
    rcx = t78;

    // 0x142ba0791: sete bl
    rbx = t79;

    // 0x142ba079e: mov r15, rdx
    r15 = v5610;

    // 0x142ba07a1: xor r15, r9
    r15 = t80;

    // 0x142ba07a4: imul r15, r9
    r15 = t81;

    // 0x142ba07a8: mov rcx, r15
    rcx = v5851;

    // 0x142ba07ab: shr rcx, 0x3c
    rcx = t82;

    // 0x142ba07af: mov r12, r15
    r12 = v5851;

    // 0x142ba07b2: shr r12, 0x20
    r12 = t83;

    // 0x142ba07b6: shr r12, cl
    r12 = t84;

    // 0x142ba07bc: xor r12, r15
    r12 = t85;

    // 0x142ba07bf: imul r12, r9
    r12 = t86;

    // 0x142ba07c3: xor r12, rax
    r12 = t87;

    // 0x142ba07d9: sete r9b
    r9 = t88;

    // 0x142ba07e3: mov r13, r9
    r13 = v5921;

    // 0x142ba07f4: xor rdx, r9
    rdx = t89;

    // 0x142ba07f7: imul rdx, r9
    rdx = t90;

    // 0x142ba07fb: mov rcx, rdx
    rcx = v5950;

    // 0x142ba07fe: shr rcx, 0x3c
    rcx = t91;

    // 0x142ba0802: mov r11, rdx
    r11 = v5950;

    // 0x142ba0805: shr r11, 0x20
    r11 = t92;

    // 0x142ba0809: shr r11, cl
    r11 = t93;

    // 0x142ba080c: xor r11, rdx
    r11 = t94;

    // 0x142ba080f: imul r11, r9
    r11 = t95;

    // 0x142ba0813: xor r11, rax
    r11 = t96;

    // 0x142ba081d: mov rcx, r11
    rcx = v5990;

    // 0x142ba0820: mov rax, rsi
    rax = v5606;

    // 0x142ba0827: sub rcx, rsi
    rcx = t97;

    // 0x142ba082a: sub rcx, r14
    rcx = v6023;

    // 0x142ba0837: add rsi, rcx
    rsi = t98;

    // 0x142ba0844: mov r9, r8
    r9 = v5141;

    // 0x142ba0847: xor r9, r10
    r9 = v6049;

    // 0x142ba084e: mov rcx, r9
    rcx = v6060;

    // 0x142ba0855: mov rbx, r9
    rbx = v6060;

    // 0x142ba086c: mov r12, r8
    r12 = v5141;

    // 0x142ba086f: xor r12, r15
    r12 = v6096;

    // 0x142ba0876: mov rcx, r12
    rcx = v6107;

    // 0x142ba087d: mov r9, r12
    r9 = v6107;

    // 0x142ba0896: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3735;

    // 0x142ba08a1: add r10, rax
    r10 = v6010;

    // 0x142ba08ae: sub r13, r10
    r13 = t99;

    // 0x142ba08dd: mov r15, r8
    r15 = v5141;

    // 0x142ba08e0: xor r15, rbx
    r15 = v6222;

    // 0x142ba08e7: mov rcx, r15
    rcx = v6233;

    // 0x142ba08ee: mov r12, r15
    r12 = v6233;

    // 0x142ba090f: sete r11b
    r11 = t100;

    // 0x142ba0921: mov r15, r8
    r15 = v5141;

    // 0x142ba0924: xor r15, rbx
    r15 = v6296;

    // 0x142ba092b: mov rcx, r15
    rcx = v6307;

    // 0x142ba0932: mov r12, r15
    r12 = v6307;

    // 0x142ba0953: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4355;

    // 0x142ba0957: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5014;

    // 0x142ba095b: mov rax, qword ptr [rdx + rcx]
    rax = v4079;

    // 0x142ba0963: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4378;

    // 0x142ba0967: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5029;

    // 0x142ba096b: mov rcx, qword ptr [rdx + rcx]
    rcx = v4079;

    // 0x142ba0985: xor r8, rdi
    r8 = v6404;

    // 0x142ba098c: mov rcx, r8
    rcx = v6413;

    // 0x142ba0993: mov rbx, r8
    rbx = v6413;

    // 0x142ba09a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4553;

    // 0x142ba09ab: mov r12, qword ptr [rbp - 0x68]
    r12 = v4771;

    // 0x142ba09c1: mov rcx, rbx
    rcx = v6470;

    // 0x142ba09c4: sub rcx, qword ptr [rbp - 0x58]
    rcx = t101;

    // 0x142ba09c8: sub rcx, r14
    rcx = v6490;

    // 0x142ba09cb: sub rcx, rsi
    rcx = v6498;

    // 0x142ba09ce: sub rcx, r13
    rcx = v6506;

    // 0x142ba09db: add rax, rcx
    rax = t102;

    // 0x142ba09de: add r10, qword ptr [rbp - 0xe0]
    r10 = t103;

    // 0x142ba09e5: add r10, r13
    r10 = v6532;

    // 0x142ba09f2: add rdx, r10
    rdx = t104;

    // 0x142ba09f5: and r11b, byte ptr [rbp - 1]
    r11 = t100;

    // 0x142ba09f9: and r11b, r15b
    r11 = t100;

    // 0x142ba0a07: mov r13, rcx
    r13 = v6574;

    // 0x142ba0a0e: add rdx, rax
    rdx = v6550;

    // 0x142ba0a15: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2818;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    rcx = t105;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    rcx = t106;

    // 0x142ba0a22: mov rax, rbx
    rax = v6617;

    // 0x142ba0a25: shr rax, 0x1b
    rax = t107;

    // 0x142ba0a2e: setb dl
    rdx = t108;

    // 0x142ba0a31: add eax, edx
    rax = t109;

    // 0x142ba0a33: mov rsi, rax
    rsi = v6657;

    // 0x142ba0a36: shl rsi, 0x1b
    rsi = t110;

    // 0x142ba0a3a: or rcx, rsi
    rcx = t111;

    // 0x142ba0a3d: mov rsi, rbx
    rsi = v6617;

    // 0x142ba0a40: shr rsi, 0x36
    rsi = t112;

    // 0x142ba0a4b: sete dil
    rdi = t113;

    // 0x142ba0a4f: and edi, edx
    rdi = t114;

    // 0x142ba0a51: add edi, esi
    rdi = t115;

    // 0x142ba0a5d: and rax, rcx
    rax = t116;

    // 0x142ba0a60: shl rdi, 0x36
    rdi = t117;

    // 0x142ba0a64: or rax, rdi
    rax = t118;

    // 0x142ba0a71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2833;

    // 0x142ba0a85: xor rdx, qword ptr [rbp - 0x78]
    rdx = t119;

    // 0x142ba0a89: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2805;

    // 0x142ba0a90: sub r15, rax
    r15 = t120;

    // 0x142ba0a93: mov rcx, r15
    rcx = v6776;

    // 0x142ba0a96: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5182;

    // 0x142ba0a9d: imul rcx, rbx
    rcx = t121;

    // 0x142ba0aa1: add rax, rcx
    rax = t122;

    // 0x142ba0aa4: sub rdx, rax
    rdx = t123;

    // 0x142ba0aa7: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5429;

    // 0x142ba0aae: imul rdx, r14
    rdx = v6800;

    // 0x142ba0ab2: add rax, rdx
    rax = t124;

    // 0x142ba0ab5: add rdx, rcx
    rdx = t125;

    // 0x142ba0ab8: sub r15, rdx
    r15 = t126;

    // 0x142ba0abd: mov r8, rsi
    r8 = v6748;

    // 0x142ba0ac6: mov r9, qword ptr [rbp - 0x20]
    r9 = v6368;

    // 0x142ba0aca: mov rsi, r9
    rsi = v6857;

    // 0x142ba0ad0: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5519;

    // 0x142ba0ad7: mov rdx, r11
    rdx = v6868;

    // 0x142ba0ade: lea rdi, [rax + rdx]
    rdi = v6814;

    // 0x142ba0ae2: sub rsi, rdi
    rsi = t127;

    // 0x142ba0ae8: mov r10, r8
    r10 = v6840;

    // 0x142ba0af1: mov r8, r9
    r8 = v6857;

    // 0x142ba0af7: sub r8, rdi
    r8 = t128;

    // 0x142ba0afa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5921;

    // 0x142ba0afe: mov r12, qword ptr [rbp - 0x90]
    r12 = v5814;

    // 0x142ba0b05: or rcx, r12
    rcx = v6924;

    // 0x142ba0b10: add rdx, rsi
    rdx = v6944;

    // 0x142ba0b13: sub r8, rsi
    r8 = v6914;

    // 0x142ba0b16: add rax, rdx
    rax = v6814;

    // 0x142ba0b19: mov rcx, r15
    rcx = v6830;

    // 0x142ba0b1c: sub rcx, rdx
    rcx = v6972;

    // 0x142ba0b1f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6184;

    // 0x142ba0b2a: add rax, r8
    rax = v6964;

    // 0x142ba0b2d: sub rcx, r8
    rcx = v6974;

    // 0x142ba0b34: add rcx, rax
    rcx = v6988;

    // 0x142ba0b3b: mov r8, qword ptr [rbp - 0x48]
    r8 = v2969;

    // 0x142ba0b3f: mov rsi, r8
    rsi = v7027;

    // 0x142ba0b50: mov rax, rsi
    rax = v7031;

    // 0x142ba0b56: mov r9, rax
    r9 = v7042;

    // 0x142ba0b6b: mov rdx, r8
    rdx = v7027;

    // 0x142ba0b94: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x142ba0b98: sub rcx, r13
    rcx = t129;

    // 0x142ba0ba5: lea r10, [rcx + rsi]
    r10 = t130;

    // 0x142ba0ba9: imul r10, rbx
    r10 = t131;

    // 0x142ba0bad: mov rbx, r11
    rbx = v6868;

    // 0x142ba0bb0: or rbx, r14
    rbx = v6808;

    // 0x142ba0bb3: add rax, r9
    rax = v7047;

    // 0x142ba0bc2: lea r8, [rax + r9]
    r8 = v7156;

    // 0x142ba0bc9: add r9, r9
    r9 = v7160;

    // 0x142ba0bcc: mov rdi, r8
    rdi = v7158;

    // 0x142ba0bcf: sub r8, r9
    r8 = v7158;

    // 0x142ba0bd5: mov r9, rax
    r9 = v7140;

    // 0x142ba0be9: mov r11, rax
    r11 = v7140;

    // 0x142ba0c20: sub rsi, r10
    rsi = t132;

    // 0x142ba0c23: mov rax, rsi
    rax = v7318;

    // 0x142ba0c26: sub rax, r13
    rax = t133;

    // 0x142ba0c29: add r9, rax
    r9 = t134;

    // 0x142ba0c2c: add rax, qword ptr [rbp - 0x38]
    rax = t135;

    // 0x142ba0c30: add rsi, rcx
    rsi = t136;

    // 0x142ba0c33: add r10, r13
    r10 = t137;

    // 0x142ba0c36: imul r9, rbx
    r9 = v7336;

    // 0x142ba0c3a: sub rax, r9
    rax = t138;

    // 0x142ba0c3d: sub rsi, r9
    rsi = t139;

    // 0x142ba0c40: add r10, r9
    r10 = t140;

    // 0x142ba0c43: or r15, r12
    r15 = v6924;

    // 0x142ba0c46: or r15, qword ptr [rbp - 0x10]
    r15 = v5921;

    // 0x142ba0c52: sub rsi, rax
    rsi = v7380;

    // 0x142ba0c55: add r10, rax
    r10 = v7388;

    // 0x142ba0c62: add rax, r10
    rax = t141;

    // 0x142ba0c65: mov r8, qword ptr [rbp - 0x30]
    r8 = v6574;

    // 0x142ba0c6d: add rax, rsi
    rax = v7443;

    // 0x142ba0c77: mov r12, qword ptr [rbp - 0x80]
    r12 = v2897;

    // 0x142ba0c7b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x142ba0c7f: sub r12, rsi
    r12 = t142;

    // 0x142ba0c82: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5182;

    // 0x142ba0c89: mov rax, rdi
    rax = v7488;

    // 0x142ba0c8c: imul rax, r12
    rax = t143;

    // 0x142ba0ca9: sub rcx, rsi
    rcx = t144;

    // 0x142ba0cac: sub rcx, rax
    rcx = t145;

    // 0x142ba0cb9: add rdx, rcx
    rdx = t146;

    // 0x142ba0cbc: lea rcx, [rax + rsi]
    rcx = t147;

    // 0x142ba0cc0: sub r12, rax
    r12 = t148;

    // 0x142ba0cc3: imul rdx, rbx
    rdx = v7542;

    // 0x142ba0cc7: add rcx, rdx
    rcx = t149;

    // 0x142ba0cca: sub r12, rdx
    r12 = t150;

    // 0x142ba0ccd: or r15, r8
    r15 = v7451;

    // 0x142ba0cd4: add r12, rcx
    r12 = v7564;

    // 0x142ba0cd7: mov r8, qword ptr [rbp - 0x20]
    r8 = v6368;

    // 0x142ba0cde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2930;

    // 0x142ba0ce5: or eax, ecx
    rax = t151;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    r10 = t152;

    // 0x142ba0ceb: mov esi, r10d
    rsi = t152;

    // 0x142ba0cee: sub r10d, eax
    r10 = t153;

    // 0x142ba0cf1: mov r14, rcx
    r14 = v7603;

    // 0x142ba0cf4: sub r14, qword ptr [rbp - 0xa8]
    r14 = t154;

    // 0x142ba0cfb: or rbx, rdi
    rbx = t155;

    // 0x142ba0d02: imul rbx, r14
    rbx = t156;

    // 0x142ba0d17: and esi, edx
    rsi = t157;

    // 0x142ba0d19: and r10d, edx
    r10 = t158;

    // 0x142ba0d1c: mov r9, r8
    r9 = v7599;

    // 0x142ba0d1f: mov r13, r8
    r13 = v7599;

    // 0x142ba0d2c: mov rax, rcx
    rax = v7603;

    // 0x142ba0d2f: shr rax, 0x18
    rax = t159;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    r8 = t160;

    // 0x142ba0d37: or r9d, eax
    r9 = t161;

    // 0x142ba0d3e: seta dil
    rdi = t162;

    // 0x142ba0d48: seta r11b
    r11 = t163;

    // 0x142ba0d4c: add r8d, edi
    r8 = t164;

    // 0x142ba0d4f: mov esi, r8d
    rsi = t164;

    // 0x142ba0d52: and esi, edx
    rsi = t165;

    // 0x142ba0d54: sub r8d, r9d
    r8 = t166;

    // 0x142ba0d57: sub r8d, r11d
    r8 = t167;

    // 0x142ba0d5a: and edx, r8d
    rdx = t168;

    // 0x142ba0d5d: shl r8, 0x18
    r8 = t169;

    // 0x142ba0d61: or r10, r8
    r10 = t170;

    // 0x142ba0d64: mov r8, rcx
    r8 = v7603;

    // 0x142ba0d67: shr r8, 0x30
    r8 = t171;

    // 0x142ba0d6b: mov rbx, r13
    rbx = v7699;

    // 0x142ba0d75: or r13d, r8d
    r13 = t172;

    // 0x142ba0d7d: seta cl
    rcx = t173;

    // 0x142ba0d80: add eax, edi
    rax = t174;

    // 0x142ba0d8a: sete r15b
    r15 = t175;

    // 0x142ba0d8e: and r15d, edi
    r15 = t176;

    // 0x142ba0d91: or r15d, ecx
    r15 = t177;

    // 0x142ba0d98: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2673;

    // 0x142ba0d9f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6598;

    // 0x142ba0da6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7008;

    // 0x142ba0dae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7457;

    // 0x142ba0dbd: mov r12, rcx
    r12 = v7931;

    // 0x142ba0dc0: seta al
    rax = t178;

    // 0x142ba0dc3: add r9d, r11d
    r9 = t179;

    // 0x142ba0dc6: neg r9d
    r9 = t180;

    // 0x142ba0dd2: sete cl
    rcx = t181;

    // 0x142ba0dd5: and ecx, r11d
    rcx = t182;

    // 0x142ba0dd8: or ecx, eax
    rcx = t183;

    // 0x142ba0dda: add ecx, r13d
    rcx = t184;

    // 0x142ba0ddd: add ebx, r8d
    rbx = t185;

    // 0x142ba0de0: add ebx, r15d
    rbx = t186;

    // 0x142ba0de3: sub ebx, ecx
    rbx = t187;

    // 0x142ba0def: and rdx, r10
    rdx = t188;

    // 0x142ba0df2: shl rbx, 0x30
    rbx = t189;

    // 0x142ba0df6: or rdx, rbx
    rdx = t190;

    // 0x142ba0df9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7655;

    // 0x142ba0e00: sub r14, rcx
    r14 = t191;

    // 0x142ba0e03: mov rax, qword ptr [rbp - 0xa8]
    rax = v3073;

    // 0x142ba0e0a: add rax, rcx
    rax = t192;

    // 0x142ba0e0d: mov rcx, rdx
    rcx = v8089;

    // 0x142ba0e10: sub rcx, rax
    rcx = t193;

    // 0x142ba0e1b: add rax, rcx
    rax = v8108;

    // 0x142ba0e1e: sub r14, rcx
    r14 = v8098;

    // 0x142ba0e21: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5921;

    // 0x142ba0e25: mov r9, qword ptr [rbp - 0x30]
    r9 = v6574;

    // 0x142ba0e29: or rcx, r9
    rcx = v8148;

    // 0x142ba0e2c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v6184;

    // 0x142ba0e33: or rcx, rbx
    rcx = v8157;

    // 0x142ba0e3a: add r14, rax
    r14 = v8130;

    // 0x142ba0e3d: mov r15, qword ptr [rbp - 0x20]
    r15 = v6368;

    // 0x142ba0e41: mov rcx, r15
    rcx = v8178;

    // 0x142ba0e44: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2930;

    // 0x142ba0e4b: or rcx, r10
    rcx = t194;

    // 0x142ba0e4e: lea rax, [r15 + r10]
    rax = t195;

    // 0x142ba0e52: mov rsi, rax
    rsi = v8191;

    // 0x142ba0e55: sub rax, rcx
    rax = t196;

    // 0x142ba0e58: mov r8, qword ptr [rbp - 0x148]
    r8 = v2956;

    // 0x142ba0e5f: sub rdx, r8
    rdx = t197;

    // 0x142ba0e62: mov r11, qword ptr [rbp - 0x78]
    r11 = v6926;

    // 0x142ba0e6a: mov rcx, r10
    rcx = v8182;

    // 0x142ba0e77: and rcx, r13
    rcx = t198;

    // 0x142ba0e7a: and rsi, r13
    rsi = t199;

    // 0x142ba0e7d: shr r10, 0x24
    r10 = t200;

    // 0x142ba0e88: or edi, r10d
    rdi = t201;

    // 0x142ba0e8e: adc r15d, r10d
    r15 = t202;

    // 0x142ba0e91: and rax, r13
    rax = t203;

    // 0x142ba0e97: sbb r15d, edi
    r15 = t204;

    // 0x142ba0ea2: shl r15, 0x24
    r15 = t205;

    // 0x142ba0ea6: sub rax, r8
    rax = t206;

    // 0x142ba0ea9: add rax, r15
    rax = t207;

    // 0x142ba0eac: sub rax, rdx
    rax = v8328;

    // 0x142ba0eb3: add rax, rdx
    rax = v8215;

    // 0x142ba0eb6: lea rcx, [rax + r8]
    rcx = v8203;

    // 0x142ba0eba: mov rdx, r8
    rdx = v8203;

    // 0x142ba0ec4: add rax, rcx
    rax = v8356;

    // 0x142ba0ecf: mov r14, qword ptr [rbp - 0x48]
    r14 = v2969;

    // 0x142ba0ee7: mov r8, qword ptr [rbp - 0x18]
    r8 = v7637;

    // 0x142ba0eeb: or r8, r11
    r8 = v8411;

    // 0x142ba0eee: mov r11, qword ptr [rbp - 0x138]
    r11 = v3576;

    // 0x142ba0f06: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2995;

    // 0x142ba0f0d: imul rax, rcx
    rax = t208;

    // 0x142ba0f11: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2805;

    // 0x142ba0f18: sub rcx, r10
    rcx = t209;

    // 0x142ba0f1b: imul rcx, r8
    rcx = t210;

    // 0x142ba0f1f: mov esi, edx
    rsi = t211;

    // 0x142ba0f2b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3021;

    // 0x142ba0f32: imul rdx, rdi
    rdx = t212;

    // 0x142ba0f36: sub rdi, rsi
    rdi = t213;

    // 0x142ba0f39: imul rdi, r8
    rdi = t214;

    // 0x142ba0f3d: imul r8, r14
    r8 = t215;

    // 0x142ba0f41: sub r11, r8
    r11 = t216;

    // 0x142ba0f44: add r11, qword ptr [rbp - 0x128]
    r11 = t217;

    // 0x142ba0f4b: sub r14, r8
    r14 = t218;

    // 0x142ba0f4e: add r8, qword ptr [rbp - 0xd0]
    r8 = t219;

    // 0x142ba0f59: sub r14, r11
    r14 = v8495;

    // 0x142ba0f5c: add r8, r11
    r8 = v8503;

    // 0x142ba0f63: add r8, r14
    r8 = v8523;

    // 0x142ba0f6e: add rcx, r10
    rcx = t220;

    // 0x142ba0f71: mov r8, qword ptr [rbp - 0x118]
    r8 = v4342;

    // 0x142ba0f78: sub r8, rcx
    r8 = t221;

    // 0x142ba0f7b: mov r11, rbx
    r11 = v8157;

    // 0x142ba0f82: sub rax, rcx
    rax = t222;

    // 0x142ba0f85: add rcx, r8
    rcx = v8554;

    // 0x142ba0f88: sub rax, r8
    rax = v8578;

    // 0x142ba0f8f: add rax, rcx
    rax = v8586;

    // 0x142ba0f9a: add rdi, rsi
    rdi = t223;

    // 0x142ba0f9d: mov rax, qword ptr [rbp - 0x120]
    rax = v4329;

    // 0x142ba0fa4: sub rax, rdi
    rax = t224;

    // 0x142ba0fab: sub rdx, rdi
    rdx = t225;

    // 0x142ba0fae: add rdi, rax
    rdi = v8625;

    // 0x142ba0fb1: sub rdx, rax
    rdx = v8647;

    // 0x142ba0fb8: mov rbx, r9
    rbx = v8148;

    // 0x142ba0fbb: add rdx, rdi
    rdx = v8655;

    // 0x142ba0fd5: mov r10, qword ptr [rbp - 0x158]
    r10 = v3047;

    // 0x142ba0fdc: mov rcx, r10
    rcx = v8721;

    // 0x142ba0fed: mov rax, rcx
    rax = v8725;

    // 0x142ba1001: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3060;

    // 0x142ba1010: add rdi, rdx
    rdi = v8734;

    // 0x142ba1013: add rdi, r8
    rdi = v8740;

    // 0x142ba1016: add rax, r10
    rax = v8721;

    // 0x142ba103a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3073;

    // 0x142ba1041: sub rdi, rdx
    rdi = t226;

    // 0x142ba104e: add rdi, rcx
    rdi = t227;

    // 0x142ba1051: mov rsi, rdi
    rsi = v8829;

    // 0x142ba1054: mov r14, qword ptr [rbp - 0x88]
    r14 = v5182;

    // 0x142ba105b: imul rsi, r14
    rsi = t228;

    // 0x142ba105f: mov rax, qword ptr [rbp - 0x80]
    rax = v7505;

    // 0x142ba1066: sub rax, rsi
    rax = t229;

    // 0x142ba1069: mov r8, rax
    r8 = v8855;

    // 0x142ba1076: add rax, r8
    rax = t230;

    // 0x142ba1079: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5429;

    // 0x142ba1080: imul rax, r8
    rax = v8867;

    // 0x142ba1084: add rax, rsi
    rax = t231;

    // 0x142ba1087: sub rdi, rax
    rdi = t232;

    // 0x142ba108a: add rax, rdx
    rax = t233;

    // 0x142ba108d: mov rdx, rdi
    rdx = v8889;

    // 0x142ba1090: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5519;

    // 0x142ba109b: add rax, rdx
    rax = v8897;

    // 0x142ba109e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6385;

    // 0x142ba10a2: sub rsi, rax
    rsi = t234;

    // 0x142ba10a5: add rsi, rcx
    rsi = t235;

    // 0x142ba10ad: sub rdi, rdx
    rdi = v8889;

    // 0x142ba10b0: sub rdi, rsi
    rdi = v8943;

    // 0x142ba10b3: add rsi, rax
    rsi = v8913;

    // 0x142ba10c0: add rax, rsi
    rax = t236;

    // 0x142ba10c7: add rax, rdi
    rax = v8969;

    // 0x142ba10dc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2792;

    // 0x142ba10e6: add rax, qword ptr [rbp - 0x100]
    rax = t237;

    // 0x142ba10ed: mov r9, qword ptr [rbp - 0x10]
    r9 = v5921;

    // 0x142ba10f5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6470;

    // 0x142ba10fc: sub rdx, rax
    rdx = v9028;

    // 0x142ba1116: add rdx, rax
    rdx = v9054;

    // 0x142ba111d: add rdx, rcx
    rdx = v9056;

    // 0x142ba114e: imul rax, r14
    rax = t238;

    // 0x142ba115c: imul rdx, r14
    rdx = t239;

    // 0x142ba116a: add rcx, rdx
    rcx = t240;

    // 0x142ba116d: imul rcx, r8
    rcx = v9130;

    // 0x142ba1171: sub rdx, rcx
    rdx = t241;

    // 0x142ba117e: add rsi, rdx
    rsi = t242;

    // 0x142ba1185: sub rdx, rsi
    rdx = v9142;

    // 0x142ba1192: add rdi, rdx
    rdi = t243;

    // 0x142ba119d: sub rdx, rdi
    rdx = v9164;

    // 0x142ba11aa: add r8, rdx
    r8 = t244;

    // 0x142ba11b1: sub rdx, r8
    rdx = v9186;

    // 0x142ba11be: add r9, rdx
    r9 = t245;

    // 0x142ba11c5: sub rdx, r9
    rdx = v9208;

    // 0x142ba11d2: add r10, rdx
    r10 = t246;

    // 0x142ba11d9: add rax, qword ptr [rbp - 0xa0]
    rax = t247;

    // 0x142ba11e0: add rax, rcx
    rax = t248;

    // 0x142ba11e3: add rax, rsi
    rax = v9260;

    // 0x142ba11e6: add rax, rdi
    rax = v9268;

    // 0x142ba11e9: add rax, r8
    rax = v9276;

    // 0x142ba11ec: add rax, r9
    rax = v9284;

    // 0x142ba11ef: add rax, r10
    rax = v9292;

    // 0x142ba11fc: add rcx, rax
    rcx = t249;

    // 0x142ba11ff: add rcx, qword ptr [rbp - 0x40]
    rcx = t250;

    // 0x142ba120a: pop rbp
    rbp = v2057;

    // 0x140390a40: mov rsp, r12
    rsp = v7983;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7946;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7959;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7591;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8170;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8372;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8535;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8606;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8677;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8981;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v9408;

    // 0x14001603c: mov rax, rcx
    rax = v9352;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v9352;

    // 0x140016056: imul r10, r9
    r10 = t251;

    // 0x14001605a: mov rbx, r10
    rbx = v9496;

    // 0x14001605d: shr rbx, 0x20
    rbx = t252;

    // 0x140016061: mov rcx, r10
    rcx = v9496;

    // 0x140016064: shr rcx, 0x3c
    rcx = t253;

    // 0x140016068: shr rbx, cl
    rbx = t254;

    // 0x14001606b: xor rbx, r10
    rbx = t255;

    // 0x14001606e: imul rbx, r9
    rbx = t256;

    // 0x140016072: xor rbx, rax
    rbx = t257;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t258;

    // 0x140016099: xor rdi, rax
    rdi = t259;

    // 0x14001609c: xor rdi, rcx
    rdi = t260;

    // 0x14001609f: imul rbx, rdx
    rbx = t261;

    // 0x1400160aa: sub rax, rbx
    rax = t262;

    // 0x1400160ad: mov rcx, rdi
    rcx = v9571;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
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
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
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
    *(uint8_t*)0x7fff001fee97 = t277;
    *(uint8_t*)0x7fff001fee96 = t278;
    *(uint8_t*)0x7fff001fee95 = t279;
    *(uint8_t*)0x7fff001fee94 = t280;
    *(uint8_t*)0x7fff001fee93 = t281;
    *(uint8_t*)0x7fff001fee92 = t282;
    *(uint8_t*)0x7fff001fee91 = t283;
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
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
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
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t312;
    *(uint8_t*)0x7fff001fef46 = t313;
    *(uint8_t*)0x7fff001fef45 = t314;
    *(uint8_t*)0x7fff001fef44 = t315;
    *(uint8_t*)0x7fff001fef43 = t316;
    *(uint8_t*)0x7fff001fef42 = t317;
    *(uint8_t*)0x7fff001fef41 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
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

    // 0x140433c29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400aa366: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400aa377: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b9fd26: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b9fd35: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x17;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x1d;
    *(uint8_t*)0x7fff001fed53 = 0xb3;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0xdc;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x142b9fd41: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x142b9fd4d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x142b9fd77: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x270775dc6eec51da;

    // 0x142b9fdaa: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t361;
    *(uint8_t*)0x7fff001fedb6 = t362;
    *(uint8_t*)0x7fff001fedb5 = t363;
    *(uint8_t*)0x7fff001fedb4 = t364;
    *(uint8_t*)0x7fff001fedb3 = t365;
    *(uint8_t*)0x7fff001fedb2 = t366;
    *(uint8_t*)0x7fff001fedb1 = t367;
    *(uint64_t*)0x7fff001fedb0 = v2897;

    // 0x142b9fdc0: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v2930;

    // 0x142b9fdcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2943;

    // 0x142b9fdde: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t375;
    *(uint8_t*)0x7fff001fecee = t376;
    *(uint8_t*)0x7fff001feced = t377;
    *(uint8_t*)0x7fff001fecec = t378;
    *(uint8_t*)0x7fff001feceb = t379;
    *(uint8_t*)0x7fff001fecea = t380;
    *(uint8_t*)0x7fff001fece9 = t381;
    *(uint64_t*)0x7fff001fece8 = v2956;

    // 0x142b9fded: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2969;

    // 0x142b9fdf9: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t382;
    *(uint8_t*)0x7fff001fedbe = t383;
    *(uint8_t*)0x7fff001fedbd = t384;
    *(uint8_t*)0x7fff001fedbc = t385;
    *(uint8_t*)0x7fff001fedbb = t386;
    *(uint8_t*)0x7fff001fedba = t387;
    *(uint8_t*)0x7fff001fedb9 = t388;
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x142b9fe05: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t389;
    *(uint8_t*)0x7fff001fece6 = t390;
    *(uint8_t*)0x7fff001fece5 = t391;
    *(uint8_t*)0x7fff001fece4 = t392;
    *(uint8_t*)0x7fff001fece3 = t393;
    *(uint8_t*)0x7fff001fece2 = t394;
    *(uint8_t*)0x7fff001fece1 = t395;
    *(uint64_t*)0x7fff001fece0 = v2995;

    // 0x142b9fe14: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x142b9fe20: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t403;
    *(uint8_t*)0x7fff001fecf6 = t404;
    *(uint8_t*)0x7fff001fecf5 = t405;
    *(uint8_t*)0x7fff001fecf4 = t406;
    *(uint8_t*)0x7fff001fecf3 = t407;
    *(uint8_t*)0x7fff001fecf2 = t408;
    *(uint8_t*)0x7fff001fecf1 = t409;
    *(uint64_t*)0x7fff001fecf0 = v3021;

    // 0x142b9fe2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v3034;

    // 0x142b9fe3b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3047;

    // 0x142b9fe4a: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3060;

    // 0x142b9fe59: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v3073;

    // 0x142b9fe6a: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed4f = t389;
    *(uint8_t*)0x7fff001fed4e = t390;
    *(uint8_t*)0x7fff001fed4d = t391;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint8_t*)0x7fff001fed4b = t393;
    *(uint8_t*)0x7fff001fed4a = t394;
    *(uint8_t*)0x7fff001fed49 = t395;
    *(uint64_t*)0x7fff001fed48 = v2995;

    // 0x142b9fea2: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed4f = t361;
    *(uint8_t*)0x7fff001fed4e = t362;
    *(uint8_t*)0x7fff001fed4d = t363;
    *(uint8_t*)0x7fff001fed4c = t364;
    *(uint8_t*)0x7fff001fed4b = t365;
    *(uint8_t*)0x7fff001fed4a = t366;
    *(uint8_t*)0x7fff001fed49 = t367;
    *(uint64_t*)0x7fff001fed48 = v2897;

    // 0x142b9feda: mov qword ptr [r8 + rdi], r13
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v2982;

    // 0x142b9ff12: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x142b9ff4a: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v2930;

    // 0x142b9ff82: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t410;
    *(uint8_t*)0x7fff001fed4e = t411;
    *(uint8_t*)0x7fff001fed4d = t412;
    *(uint8_t*)0x7fff001fed4c = t413;
    *(uint8_t*)0x7fff001fed4b = t414;
    *(uint8_t*)0x7fff001fed4a = t415;
    *(uint8_t*)0x7fff001fed49 = t416;
    *(uint64_t*)0x7fff001fed48 = v3034;

    // 0x142b9ffbe: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t424;
    *(uint8_t*)0x7fff001fed4e = t425;
    *(uint8_t*)0x7fff001fed4d = t426;
    *(uint8_t*)0x7fff001fed4c = t427;
    *(uint8_t*)0x7fff001fed4b = t428;
    *(uint8_t*)0x7fff001fed4a = t429;
    *(uint8_t*)0x7fff001fed49 = t430;
    *(uint64_t*)0x7fff001fed48 = v3460;

    // 0x142b9ffe9: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2865;

    // 0x142b9fffd: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v3021;

    // 0x142ba0035: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x4a;
    *(uint8_t*)0x7fff001fecfe = 0x15;
    *(uint8_t*)0x7fff001fecfd = 0x2d;
    *(uint8_t*)0x7fff001fecfc = 0x24;
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0xde;
    *(uint8_t*)0x7fff001fecf9 = 0xe2;
    *(uint64_t*)0x7fff001fecf8 = v3576;

    // 0x142ba003f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x88;
    *(uint8_t*)0x7fff001fed06 = 0x49;
    *(uint8_t*)0x7fff001fed05 = 0x1f;
    *(uint8_t*)0x7fff001fed04 = 0xa2;
    *(uint8_t*)0x7fff001fed03 = 0x8c;
    *(uint8_t*)0x7fff001fed02 = 0x7c;
    *(uint8_t*)0x7fff001fed01 = 0xe9;
    *(uint64_t*)0x7fff001fed00 = v3595;

    // 0x142ba0049: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x142ba005e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xb5;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0x52;
    *(uint8_t*)0x7fff001fed64 = 0xda;
    *(uint8_t*)0x7fff001fed63 = 0xed;
    *(uint8_t*)0x7fff001fed62 = 0x41;
    *(uint8_t*)0x7fff001fed61 = 0xd;
    *(uint64_t*)0x7fff001fed60 = v3639;

    // 0x142ba0065: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed48 = v3557;

    // 0x142ba00a8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa68106b5f75ffa44;

    // 0x142ba00f4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142ba0174: cmp r11, r9
    *(bytes<0>*)<sym> = v3792;

    // 0x142ba017b: cmp rbx, r9
    *(bytes<0>*)<sym> = v3936;

    // 0x142ba0198: cmp rdi, r10
    *(bytes<0>*)<sym> = v3952;

    // 0x142ba01a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba01b8: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0xeb;
    *(uint8_t*)0x7fff001fed4d = 0x52;
    *(uint8_t*)0x7fff001fed4c = 0xda;
    *(uint8_t*)0x7fff001fed4b = 0xed;
    *(uint8_t*)0x7fff001fed4a = 0x41;
    *(uint8_t*)0x7fff001fed49 = 0xd;
    *(uint64_t*)0x7fff001fed48 = v4079;

    // 0x142ba01cd: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x93;
    *(uint8_t*)0x7fff001fed0e = 0x8f;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0x1f;
    *(uint8_t*)0x7fff001fed0b = 0x43;
    *(uint8_t*)0x7fff001fed0a = 0xae;
    *(uint8_t*)0x7fff001fed09 = 0xeb;
    *(uint64_t*)0x7fff001fed08 = v4107;

    // 0x142ba0220: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xddcea4408538a848;

    // 0x142ba02a9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xb5;
    *(uint8_t*)0x7fff001fed16 = 0xeb;
    *(uint8_t*)0x7fff001fed15 = 0x52;
    *(uint8_t*)0x7fff001fed14 = 0xda;
    *(uint8_t*)0x7fff001fed13 = 0xed;
    *(uint8_t*)0x7fff001fed12 = 0x41;
    *(uint8_t*)0x7fff001fed11 = 0xd;
    *(uint64_t*)0x7fff001fed10 = v4329;

    // 0x142ba02b4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb5;
    *(uint8_t*)0x7fff001fed1e = 0xeb;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x41;
    *(uint8_t*)0x7fff001fed19 = 0xd;
    *(uint64_t*)0x7fff001fed18 = v4342;

    // 0x142ba02be: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4355;

    // 0x142ba02c9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4378;

    // 0x142ba0363: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4553;

    // 0x142ba03a2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x78;
    *(uint8_t*)0x7fff001fede6 = 0x89;
    *(uint8_t*)0x7fff001fede5 = 0x8a;
    *(uint8_t*)0x7fff001fede4 = 0xc3;
    *(uint8_t*)0x7fff001fede3 = 0x86;
    *(uint8_t*)0x7fff001fede2 = 0x4;
    *(uint8_t*)0x7fff001fede1 = 0xe6;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x142ba0423: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4771;

    // 0x142ba04e2: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3735;

    // 0x142ba04ea: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5014;

    // 0x142ba04f2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5029;

    // 0x142ba0539: cmp r12, rax
    *(bytes<0>*)<sym> = t431;

    // 0x142ba056b: and esi, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x142ba056d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t433;
    *(uint8_t*)0x7fff001fedae = t434;
    *(uint8_t*)0x7fff001fedad = t435;
    *(uint8_t*)0x7fff001fedac = t436;
    *(uint8_t*)0x7fff001fedab = t437;
    *(uint8_t*)0x7fff001fedaa = t438;
    *(uint8_t*)0x7fff001feda9 = t439;
    *(uint64_t*)0x7fff001feda8 = v5182;

    // 0x142ba0641: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5429;

    // 0x142ba068c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5519;

    // 0x142ba069d: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0xcc;
    *(uint8_t*)0x7fff001fed2c = 0x25;
    *(uint8_t*)0x7fff001fed2b = 0x73;
    *(uint8_t*)0x7fff001fed2a = 0x41;
    *(uint8_t*)0x7fff001fed29 = 0x34;
    *(uint64_t*)0x7fff001fed28 = v5548;

    // 0x142ba0783: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5814;

    // 0x142ba07d0: cmp r12, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x142ba07e6: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5921;

    // 0x142ba0816: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t441;
    *(uint8_t*)0x7fff001fed36 = t442;
    *(uint8_t*)0x7fff001fed35 = t443;
    *(uint8_t*)0x7fff001fed34 = t444;
    *(uint8_t*)0x7fff001fed33 = t445;
    *(uint8_t*)0x7fff001fed32 = t446;
    *(uint8_t*)0x7fff001fed31 = t447;
    *(uint64_t*)0x7fff001fed30 = v5990;

    // 0x142ba0823: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t448;
    *(uint8_t*)0x7fff001fedde = t449;
    *(uint8_t*)0x7fff001feddd = t450;
    *(uint8_t*)0x7fff001feddc = t451;
    *(uint8_t*)0x7fff001feddb = t452;
    *(uint8_t*)0x7fff001fedda = t453;
    *(uint8_t*)0x7fff001fedd9 = t454;
    *(uint64_t*)0x7fff001fedd8 = v5606;

    // 0x142ba08b4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6184;

    // 0x142ba08cc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x747ba3dfd12df193;

    // 0x142ba08cf: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ba090c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa280e5a46c2de01;

    // 0x142ba0913: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142ba0950: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x47b4378c0944dc47;

    // 0x142ba095f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xb5;
    *(uint8_t*)0x7fff001fee16 = 0xeb;
    *(uint8_t*)0x7fff001fee15 = 0x52;
    *(uint8_t*)0x7fff001fee14 = 0xda;
    *(uint8_t*)0x7fff001fee13 = 0xed;
    *(uint8_t*)0x7fff001fee12 = 0x41;
    *(uint8_t*)0x7fff001fee11 = 0xd;
    *(uint64_t*)0x7fff001fee10 = v6368;

    // 0x142ba096f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb5;
    *(uint8_t*)0x7fff001fedc6 = 0xeb;
    *(uint8_t*)0x7fff001fedc5 = 0x52;
    *(uint8_t*)0x7fff001fedc4 = 0xda;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x41;
    *(uint8_t*)0x7fff001fedc1 = 0xd;
    *(uint64_t*)0x7fff001fedc0 = v6385;

    // 0x142ba09af: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6446;

    // 0x142ba09bd: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x18;
    *(uint8_t*)0x7fff001fedce = 0x71;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xcc;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0xc7;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v6470;

    // 0x142ba0a0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6574;

    // 0x142ba0a11: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t455;
    *(uint8_t*)0x7fff001fedf6 = t456;
    *(uint8_t*)0x7fff001fedf5 = t457;
    *(uint8_t*)0x7fff001fedf4 = t458;
    *(uint8_t*)0x7fff001fedf3 = t459;
    *(uint8_t*)0x7fff001fedf2 = t460;
    *(uint8_t*)0x7fff001fedf1 = t461;
    *(uint64_t*)0x7fff001fedf0 = v6598;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    *(bytes<0>*)<sym> = t462;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t463;

    // 0x142ba0a2b: cmp ecx, 4
    *(bytes<0>*)<sym> = t464;

    // 0x142ba0a31: add eax, edx
    *(bytes<0>*)<sym> = t465;

    // 0x142ba0a46: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t466;

    // 0x142ba0a4f: and edi, edx
    *(bytes<0>*)<sym> = t467;

    // 0x142ba0a51: add edi, esi
    *(bytes<0>*)<sym> = t468;

    // 0x142ba0b08: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6926;

    // 0x142ba0b37: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t469;
    *(uint8_t*)0x7fff001fedde = t470;
    *(uint8_t*)0x7fff001feddd = t471;
    *(uint8_t*)0x7fff001feddc = t472;
    *(uint8_t*)0x7fff001feddb = t473;
    *(uint8_t*)0x7fff001fedda = t474;
    *(uint8_t*)0x7fff001fedd9 = t475;
    *(uint64_t*)0x7fff001fedd8 = v7008;

    // 0x142ba0c00: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba0c08: cmp rdi, r11
    *(bytes<0>*)<sym> = v7219;

    // 0x142ba0c4e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7403;

    // 0x142ba0c70: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t476;
    *(uint8_t*)0x7fff001fed3e = t477;
    *(uint8_t*)0x7fff001fed3d = t478;
    *(uint8_t*)0x7fff001fed3c = t479;
    *(uint8_t*)0x7fff001fed3b = t480;
    *(uint8_t*)0x7fff001fed3a = t481;
    *(uint8_t*)0x7fff001fed39 = t482;
    *(uint64_t*)0x7fff001fed38 = v7457;

    // 0x142ba0ca5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0xe;
    *(uint8_t*)0x7fff001fedb4 = 0x22;
    *(uint8_t*)0x7fff001fedb3 = 0x56;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0x87;
    *(uint64_t*)0x7fff001fedb0 = v7505;

    // 0x142ba0ce5: or eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t484;

    // 0x142ba0cee: sub r10d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x142ba0cfe: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v7637;

    // 0x142ba0d06: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t493;
    *(uint8_t*)0x7fff001fed46 = t494;
    *(uint8_t*)0x7fff001fed45 = t495;
    *(uint8_t*)0x7fff001fed44 = t496;
    *(uint8_t*)0x7fff001fed43 = t497;
    *(uint8_t*)0x7fff001fed42 = t498;
    *(uint8_t*)0x7fff001fed41 = t499;
    *(uint64_t*)0x7fff001fed40 = v7655;

    // 0x142ba0d17: and esi, edx
    *(bytes<0>*)<sym> = t500;

    // 0x142ba0d19: and r10d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t502;

    // 0x142ba0d37: or r9d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x142ba0d3c: cmp ebx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x142ba0d45: cmp r10d, esi
    *(bytes<0>*)<sym> = t505;

    // 0x142ba0d4c: add r8d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x142ba0d52: and esi, edx
    *(bytes<0>*)<sym> = t507;

    // 0x142ba0d54: sub r8d, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x142ba0d57: sub r8d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x142ba0d5a: and edx, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x142ba0d75: or r13d, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x142ba0d7a: cmp r15d, esi
    *(bytes<0>*)<sym> = t512;

    // 0x142ba0d80: add eax, edi
    *(bytes<0>*)<sym> = t513;

    // 0x142ba0d85: test eax, 0xffffff
    *(bytes<0>*)<sym> = t514;

    // 0x142ba0d8e: and r15d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x142ba0d91: or r15d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x142ba0d96: cmp edx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x142ba0da3: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v7933;

    // 0x142ba0daa: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v7946;

    // 0x142ba0db5: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v7959;

    // 0x142ba0db9: mov qword ptr [rcx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t539;
    *(uint8_t*)0x7fff001fee96 = t540;
    *(uint8_t*)0x7fff001fee95 = t541;
    *(uint8_t*)0x7fff001fee94 = t542;
    *(uint8_t*)0x7fff001fee93 = t543;
    *(uint8_t*)0x7fff001fee92 = t544;
    *(uint8_t*)0x7fff001fee91 = t545;
    *(uint64_t*)0x7fff001fee90 = v7591;

    // 0x142ba0dc3: add r9d, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x142ba0dc6: neg r9d
    *(bytes<0>*)<sym> = t547;

    // 0x142ba0dcb: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t548;

    // 0x142ba0dd5: and ecx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x142ba0dd8: or ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x142ba0dda: add ecx, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x142ba0ddd: add ebx, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x142ba0de0: add ebx, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x142ba0de3: sub ebx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x142ba0e88: or edi, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x142ba0e8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x142ba0e8e: adc r15d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x142ba0e94: cmp rsi, rax
    *(bytes<0>*)<sym> = t558;

    // 0x142ba0e97: sbb r15d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x142ba0e9a: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v8170;

    // 0x142ba0ec7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v8372;

    // 0x142ba0f1f: mov esi, edx
    *(bytes<0>*)<sym> = t574;

    // 0x142ba0f66: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
    *(uint64_t*)0x7fff001fef30 = v8535;

    // 0x142ba0f92: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t582;
    *(uint8_t*)0x7fff001fef46 = t583;
    *(uint8_t*)0x7fff001fef45 = t584;
    *(uint8_t*)0x7fff001fef44 = t585;
    *(uint8_t*)0x7fff001fef43 = t586;
    *(uint8_t*)0x7fff001fef42 = t587;
    *(uint8_t*)0x7fff001fef41 = t588;
    *(uint64_t*)0x7fff001fef40 = v8606;

    // 0x142ba0fbe: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t589;
    *(uint8_t*)0x7fff001fef96 = t590;
    *(uint8_t*)0x7fff001fef95 = t591;
    *(uint8_t*)0x7fff001fef94 = t592;
    *(uint8_t*)0x7fff001fef93 = t593;
    *(uint8_t*)0x7fff001fef92 = t594;
    *(uint8_t*)0x7fff001fef91 = t595;
    *(uint64_t*)0x7fff001fef90 = v8677;

    // 0x142ba101c: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v8778;

    // 0x142ba1024: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8770;

    // 0x142ba10ca: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v8981;

    // 0x142ba1120: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9068;

    // 0x142ba113c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9097;

    // 0x140390a43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x140390a48;

    // 0x140390a50: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x140390a54;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v9364;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefec = t613;
    *(uint8_t*)0x7fff001fefeb = t614;
    *(uint8_t*)0x7fff001fefea = t615;
    *(uint8_t*)0x7fff001fefe9 = t616;
    *(uint64_t*)0x7fff001fefe8 = v9372;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t617;
    *(uint8_t*)0x7fff001fefe6 = t618;
    *(uint8_t*)0x7fff001fefe5 = t619;
    *(uint8_t*)0x7fff001fefe4 = t620;
    *(uint8_t*)0x7fff001fefe3 = t621;
    *(uint8_t*)0x7fff001fefe2 = t622;
    *(uint8_t*)0x7fff001fefe1 = t623;
    *(uint64_t*)0x7fff001fefe0 = v9404;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t624;
    *(uint8_t*)0x7fff001fefde = t625;
    *(uint8_t*)0x7fff001fefdd = t626;
    *(uint8_t*)0x7fff001fefdc = t627;
    *(uint8_t*)0x7fff001fefdb = t628;
    *(uint8_t*)0x7fff001fefda = t629;
    *(uint8_t*)0x7fff001fefd9 = t630;
    *(uint64_t*)0x7fff001fefd8 = v9402;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff057 = t631;
    *(uint8_t*)0x7fff001ff056 = t632;
    *(uint8_t*)0x7fff001ff055 = t633;
    *(uint8_t*)0x7fff001ff054 = t634;
    *(uint8_t*)0x7fff001ff053 = t635;
    *(uint8_t*)0x7fff001ff052 = t636;
    *(uint8_t*)0x7fff001ff051 = t637;
    *(uint64_t*)0x7fff001ff050 = v9358;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xa3cceb05396541ca: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t638;
    *(uint8_t*)0xa3cceb05396541ca = t638;

    // 0xa3cceb05396541cc: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t639;
    *(uint8_t*)0xa3cceb05396541ca = t639;

    // 0xa3cceb05396541ce: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t640;
    *(uint8_t*)0xa3cceb05396541ca = t640;

    // 0xa3cceb05396541d0: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t641;
    *(uint8_t*)0xa3cceb05396541ca = t641;

    // 0xa3cceb05396541d2: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t642;
    *(uint8_t*)0xa3cceb05396541ca = t642;

    // 0xa3cceb05396541d4: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t643;
    *(uint8_t*)0xa3cceb05396541ca = t643;

    // 0xa3cceb05396541d6: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t644;
    *(uint8_t*)0xa3cceb05396541ca = t644;

    // 0xa3cceb05396541d8: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t645;
    *(uint8_t*)0xa3cceb05396541ca = t645;

    // 0xa3cceb05396541da: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t646;
    *(uint8_t*)0xa3cceb05396541ca = t646;

    // 0xa3cceb05396541dc: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t647;
    *(uint8_t*)0xa3cceb05396541ca = t647;

    // 0xa3cceb05396541de: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t648;
    *(uint8_t*)0xa3cceb05396541ca = t648;

    // 0xa3cceb05396541e0: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t649;
    *(uint8_t*)0xa3cceb05396541ca = t649;

    // 0xa3cceb05396541e2: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t650;
    *(uint8_t*)0xa3cceb05396541ca = t650;

    // 0xa3cceb05396541e4: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t651;
    *(uint8_t*)0xa3cceb05396541ca = t651;

    // 0xa3cceb05396541e6: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t652;
    *(uint8_t*)0xa3cceb05396541ca = t652;

    // 0xa3cceb05396541e8: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t653;
    *(uint8_t*)0xa3cceb05396541ca = t653;

    // 0xa3cceb05396541ea: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t654;
    *(uint8_t*)0xa3cceb05396541ca = t654;

    // 0xa3cceb05396541ec: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t655;
    *(uint8_t*)0xa3cceb05396541ca = t655;

    // 0xa3cceb05396541ee: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t656;
    *(uint8_t*)0xa3cceb05396541ca = t656;

    // 0xa3cceb05396541f0: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t657;
    *(uint8_t*)0xa3cceb05396541ca = t657;

    // 0xa3cceb05396541f2: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t658;
    *(uint8_t*)0xa3cceb05396541ca = t658;

    // 0xa3cceb05396541f4: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t659;
    *(uint8_t*)0xa3cceb05396541ca = t659;

    // 0xa3cceb05396541f6: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t660;
    *(uint8_t*)0xa3cceb05396541ca = t660;

    // 0xa3cceb05396541f8: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t661;
    *(uint8_t*)0xa3cceb05396541ca = t661;

    // 0xa3cceb05396541fa: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t662;
    *(uint8_t*)0xa3cceb05396541ca = t662;

    // 0xa3cceb05396541fc: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t663;
    *(uint8_t*)0xa3cceb05396541ca = t663;

    // 0xa3cceb05396541fe: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t664;
    *(uint8_t*)0xa3cceb05396541ca = t664;

    // 0xa3cceb0539654200: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t665;
    *(uint8_t*)0xa3cceb05396541ca = t665;

    // 0xa3cceb0539654202: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t666;
    *(uint8_t*)0xa3cceb05396541ca = t666;

    // 0xa3cceb0539654204: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t667;
    *(uint8_t*)0xa3cceb05396541ca = t667;

    // 0xa3cceb0539654206: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t668;
    *(uint8_t*)0xa3cceb05396541ca = t668;

    // 0xa3cceb0539654208: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t669;
    *(uint8_t*)0xa3cceb05396541ca = t669;

    // 0xa3cceb053965420a: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t670;
    *(uint8_t*)0xa3cceb05396541ca = t670;

    // 0xa3cceb053965420c: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t671;
    *(uint8_t*)0xa3cceb05396541ca = t671;

    // 0xa3cceb053965420e: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t672;
    *(uint8_t*)0xa3cceb05396541ca = t672;

    // 0xa3cceb0539654210: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t673;
    *(uint8_t*)0xa3cceb05396541ca = t673;

    // 0xa3cceb0539654212: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t674;
    *(uint8_t*)0xa3cceb05396541ca = t674;

    // 0xa3cceb0539654214: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t675;
    *(uint8_t*)0xa3cceb05396541ca = t675;

    // 0xa3cceb0539654216: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t676;
    *(uint8_t*)0xa3cceb05396541ca = t676;

    // 0xa3cceb0539654218: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t677;
    *(uint8_t*)0xa3cceb05396541ca = t677;

    // 0xa3cceb053965421a: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t678;
    *(uint8_t*)0xa3cceb05396541ca = t678;

    // 0xa3cceb053965421c: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t679;
    *(uint8_t*)0xa3cceb05396541ca = t679;

    // 0xa3cceb053965421e: add byte ptr [rax], al
    *(uint8_t*)0xa3cceb05396541ca = t680;
    *(uint8_t*)0xa3cceb05396541ca = t680;
```
