# Devirtualized pseudocode — chain driver_1403e6b6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6b6f` |
| seed | `0x78b0539735c5e1c6` |
| insns_emulated | `3877` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1208 |
| raw mem_writes | 6434 |
| stmts after lifting | 2666 |
| constant-only writes before fold | 1324 |
| constant-only writes after fold  | 1324 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 722 |
| CSE duplicate RHS avoided | 103 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259d8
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
   t85 = concat(0x0, (((v5836 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v5873 ^ v5851)
   t87 = (v5887 * v5840)
   t88 = (v5894 ^ v5697)
   t89 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5920)
   t91 = zext<?>(v5923)
   t92 = (v5610 ^ v5944)
   t93 = (v5946 * v5944)
   t94 = (v5957 >> 0x3c)
   t95 = (v5966 >> 0x20)
   t96 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
   t97 = (v5975 ^ v5953)
   t98 = (v5982 * v5944)
   t99 = (v5989 ^ v5697)
  t100 = (v6011 - v5606)
  t101 = (v6026 - v5827)
  t102 = (v6042 + v6034)
  t103 = (v6044 * v5931)
  t104 = (v5827 + v6154)
  t105 = (v6167 + v6013)
  t106 = (v6177 - v6169)
  t107 = concat(extract<63:8>(v5993), 0x0)
  t108 = (v6491 - v5606)
  t109 = (v6493 - v5827)
  t110 = (v6501 - v6154)
  t111 = (v6509 - v6200)
  t112 = (v6525 + v6517)
  t113 = (v6169 + v2792)
  t114 = (v6535 + v6200)
  t115 = (v6551 + v6543)
  t116 = zext<?>(v6622)
  t117 = zext<?>(v6625)
  t118 = (v6633 >> 0x1b)
  t119 = concat(0x0, ((v6651 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6659)
  t121 = (v6668 << 0x1b)
  t122 = (v6626 | v6670)
  t123 = (v6684 >> 0x36)
  t124 = concat(0x0, ((v6705 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6709)
  t126 = zext<?>(v6717)
  t127 = (v6726 & v6677)
  t128 = (v6718 << 0x36)
  t129 = (v6728 | v6735)
  t130 = (v6762 ^ v2982)
  t131 = (v6777 - v6742)
  t132 = (v6787 * v6789)
  t133 = (v6742 + v6791)
  t134 = (v6770 - v6795)
  t135 = (v6795 + v6813)
  t136 = (v6813 + v6791)
  t137 = (v6779 - v6825)
  t138 = -(v6879)
  t139 = (v6925 | v6927)
  t140 = (v6881 * v6929)
  t141 = (v6917 - v6947)
  t142 = (v6817 + v6951)
  t143 = (v6975 - v6951)
  t144 = (v6967 + v6987)
  t145 = (v6977 - v6987)
  t146 = (v7116 - v7109)
  t147 = (v7118 + v7126)
  t148 = (v7128 * v6789)
  t149 = (v7126 - v7130)
  t150 = (v7329 - v7109)
  t151 = (v7313 + v7331)
  t152 = (v7331 + v3034)
  t153 = (v7321 + v7118)
  t154 = (v7130 + v7109)
  t155 = (v7347 - v7371)
  t156 = (v7355 - v7371)
  t157 = (v7363 + v7371)
  t158 = (v7399 | v5924)
  t159 = (v7375 * v7406)
  t160 = (v7383 - v7413)
  t161 = (v7391 + v7413)
  t162 = (v7444 + v7436)
  t163 = (v7479 - v7481)
  t164 = (v7493 * v7483)
  t165 = (v7508 - v7481)
  t166 = (v7527 - v7495)
  t167 = (v7543 + v7535)
  t168 = (v7495 + v7481)
  t169 = (v7483 - v7495)
  t170 = (v7553 + v7563)
  t171 = (v7555 - v7563)
  t172 = (v7575 * v7583)
  t173 = (v7590 + v7567)
  t174 = zext<?>(v7608)
  t175 = zext<?>(v7616)
  t176 = (v7629 - v3073)
  t177 = (v7136 | v7491)
  t178 = (v7639 * v7631)
  t179 = zext<?>(v7683)
  t180 = (v7718 >> 0x18)
  t181 = zext<?>(v7727)
  t182 = zext<?>(v7730)
  t183 = concat(0x0, (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v7764) & ~(v7768)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7772)
  t186 = zext<?>(v7783)
  t187 = zext<?>(v7791)
  t188 = zext<?>(v7800)
  t189 = zext<?>(v7809)
  t190 = (v7801 << 0x18)
  t191 = (v7831 >> 0x30)
  t192 = zext<?>(v7851)
  t193 = concat(0x0, (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7876)
  t195 = concat(0x0, ((v7897 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7901)
  t197 = zext<?>(v7909)
  t198 = concat(0x0, (((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7988)
  t200 = zext<?>(v7997)
  t201 = concat(0x0, ((v8018 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8022)
  t203 = zext<?>(v8030)
  t204 = zext<?>(v8038)
  t205 = zext<?>(v8047)
  t206 = zext<?>(v8056)
  t207 = zext<?>(v8065)
  t208 = (v8074 & v7824)
  t209 = (v8066 << 0x30)
  t210 = (v8076 | v8083)
  t211 = (v7631 - v8097)
  t212 = (v8107 + v8097)
  t213 = (v8117 - v8109)
  t214 = (v8109 + v8127)
  t215 = (v8099 - v8127)
  t216 = (v8151 | v8158)
  t217 = (v8139 * v8160)
  t218 = (v8167 + v8131)
  t219 = (v8090 - v8204)
  t220 = (v8206 * v8214)
  t221 = (v8220 & v8222)
  t222 = (v8194 & v8222)
  t223 = (v8183 >> 0x24)
  t224 = zext<?>(v8254)
  t225 = zext<?>(v8270)
  t226 = zext<?>(v8294)
  t227 = (v8295 << 0x24)
  t228 = -(v8204)
  t229 = (v8321 + v8314)
  t230 = (v8329 - v8216)
  t231 = (v8345 + v8216)
  t232 = (v8349 + v8204)
  t233 = -(v8349)
  t234 = (v8412 | v8214)
  t235 = (v8431 * v8433)
  t236 = (v8433 - v8439)
  t237 = (v8441 * v8414)
  t238 = zext<?>(v8453)
  t239 = (v8456 * v8458)
  t240 = (v8458 - v8454)
  t241 = (v8464 * v8414)
  t242 = (v8414 * v8404)
  t243 = (v8423 - v8476)
  t244 = (v8480 + v4107)
  t245 = (v8404 - v8476)
  t246 = (v8476 + v3639)
  t247 = (v8496 - v8512)
  t248 = (v8504 + v8512)
  t249 = (v8449 + v8439)
  t250 = -(v8555)
  t251 = (v8435 - v8555)
  t252 = (v8555 + v8575)
  t253 = (v8579 - v8575)
  t254 = (v8472 + v8454)
  t255 = -(v8626)
  t256 = (v8460 - v8626)
  t257 = (v8626 + v8644)
  t258 = (v8648 - v8644)
  t259 = concat(extract<63:8>(v8644), 0x0)
  t260 = (v8818 - v8811)
  t261 = (v8820 + v8828)
  t262 = (v8838 * v8840)
  t263 = (v8848 - v8842)
  t264 = (v8866 + v8864)
  t265 = (v8878 + v8842)
  t266 = (v8830 - v8882)
  t267 = (v8882 + v8811)
  t268 = -(v8914)
  t269 = (v8924 + v8828)
  t270 = (v8932 * v7406)
  t271 = (v8944 - v8940)
  t272 = (v8940 + v8914)
  t273 = (v8968 + v8960)
  t274 = (v9005 + v5993)
  t275 = (v9013 * v9021)
  t276 = (v9029 - v9023)
  t277 = (v9045 + v9037)
  t278 = (v9055 + v9023)
  t279 = (v9117 * v8840)
  t280 = (v9123 * v8840)
  t281 = (v9129 + v9125)
  t282 = (v9125 - v9139)
  t283 = (v9151 + v9143)
  t284 = (v9173 + v9165)
  t285 = (v9165 - v9183)
  t286 = (v9195 + v9187)
  t287 = (v9197 * v9021)
  t288 = (v9187 - v9205)
  t289 = (v9217 + v9209)
  t290 = (v9209 - v9227)
  t291 = (v9239 + v9231)
  t292 = (v9119 + v2943)
  t293 = (v9253 + v9139)
  t294 = (v9269 + v9183)
  t295 = (v9277 + v9205)
  t296 = (v9285 + v9227)
  t297 = (v9309 + v9301)
  t298 = (v9311 + v6601)
  t299 = (v9493 * v9491)
  t300 = (v9499 >> 0x20)
  t301 = (v9508 >> 0x3c)
  t302 = (v9501 >> (zext<64>(extract<7:0>(v9510)) & 0x3f))
  t303 = (v9517 ^ v9495)
  t304 = (v9526 * v9491)
  t305 = (v9533 ^ v9487)
  t306 = (v9489 << 0x30)
  t307 = (v9544 | v9383)
  t308 = (v9558 * v9537)
  t309 = -(v9560)
  t310 = (v9576 * v9537)
  t311 = (v9582 ^ v9487)
  t312 = (v9584 ^ v9578)
  t313 = (v9598 * v9537)
  t314 = (v9604 - v9600)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v2805)
  t400 = extract<55:48>(v2805)
  t401 = extract<47:40>(v2805)
  t402 = extract<39:32>(v2805)
  t403 = extract<31:24>(v2805)
  t404 = extract<23:16>(v2805)
  t405 = extract<15:8>(v2805)
  t406 = extract<63:56>(v2818)
  t407 = extract<55:48>(v2818)
  t408 = extract<47:40>(v2818)
  t409 = extract<39:32>(v2818)
  t410 = extract<31:24>(v2818)
  t411 = extract<23:16>(v2818)
  t412 = extract<15:8>(v2818)
  t413 = extract<63:56>(v2897)
  t414 = extract<55:48>(v2897)
  t415 = extract<47:40>(v2897)
  t416 = extract<39:32>(v2897)
  t417 = extract<31:24>(v2897)
  t418 = extract<23:16>(v2897)
  t419 = extract<15:8>(v2897)
  t420 = extract<63:56>(v2930)
  t421 = extract<55:48>(v2930)
  t422 = extract<47:40>(v2930)
  t423 = extract<39:32>(v2930)
  t424 = extract<31:24>(v2930)
  t425 = extract<23:16>(v2930)
  t426 = extract<15:8>(v2930)
  t427 = extract<63:56>(v2956)
  t428 = extract<55:48>(v2956)
  t429 = extract<47:40>(v2956)
  t430 = extract<39:32>(v2956)
  t431 = extract<31:24>(v2956)
  t432 = extract<23:16>(v2956)
  t433 = extract<15:8>(v2956)
  t434 = extract<63:56>(v2982)
  t435 = extract<55:48>(v2982)
  t436 = extract<47:40>(v2982)
  t437 = extract<39:32>(v2982)
  t438 = extract<31:24>(v2982)
  t439 = extract<23:16>(v2982)
  t440 = extract<15:8>(v2982)
  t441 = extract<63:56>(v2995)
  t442 = extract<55:48>(v2995)
  t443 = extract<47:40>(v2995)
  t444 = extract<39:32>(v2995)
  t445 = extract<31:24>(v2995)
  t446 = extract<23:16>(v2995)
  t447 = extract<15:8>(v2995)
  t448 = extract<63:56>(v3008)
  t449 = extract<55:48>(v3008)
  t450 = extract<47:40>(v3008)
  t451 = extract<39:32>(v3008)
  t452 = extract<31:24>(v3008)
  t453 = extract<23:16>(v3008)
  t454 = extract<15:8>(v3008)
  t455 = extract<63:56>(v3021)
  t456 = extract<55:48>(v3021)
  t457 = extract<47:40>(v3021)
  t458 = extract<39:32>(v3021)
  t459 = extract<31:24>(v3021)
  t460 = extract<23:16>(v3021)
  t461 = extract<15:8>(v3021)
  t462 = extract<63:56>(v3034)
  t463 = extract<55:48>(v3034)
  t464 = extract<47:40>(v3034)
  t465 = extract<39:32>(v3034)
  t466 = extract<31:24>(v3034)
  t467 = extract<23:16>(v3034)
  t468 = extract<15:8>(v3034)
  t469 = extract<63:56>(v3073)
  t470 = extract<55:48>(v3073)
  t471 = extract<47:40>(v3073)
  t472 = extract<39:32>(v3073)
  t473 = extract<31:24>(v3073)
  t474 = extract<23:16>(v3073)
  t475 = extract<15:8>(v3073)
  t476 = extract<63:56>(v3460)
  t477 = extract<55:48>(v3460)
  t478 = extract<47:40>(v3460)
  t479 = extract<39:32>(v3460)
  t480 = extract<31:24>(v3460)
  t481 = extract<23:16>(v3460)
  t482 = extract<15:8>(v3460)
  t483 = (v5111 - v5118)
  t484 = (extract<31:0>(v5137) & extract<31:0>(v5058))
  t485 = extract<63:56>(v5182)
  t486 = extract<55:48>(v5182)
  t487 = extract<47:40>(v5182)
  t488 = extract<39:32>(v5182)
  t489 = extract<31:24>(v5181)
  t490 = extract<23:16>(v5181)
  t491 = extract<15:8>(v5181)
  t492 = (v5898 - v5905)
  t493 = (((v5836 == 1) ? 0x1 : 0x0) & 0x1)
  t494 = zext<?>(v5919)
  t495 = (extract<31:0>(v5917) & v5920)
  t496 = extract<63:56>(v5924)
  t497 = extract<55:48>(v5924)
  t498 = extract<47:40>(v5924)
  t499 = extract<39:32>(v5924)
  t500 = extract<31:24>(v5923)
  t501 = extract<23:16>(v5923)
  t502 = extract<15:8>(v5923)
  t503 = extract<63:56>(v5993)
  t504 = extract<55:48>(v5993)
  t505 = extract<47:40>(v5993)
  t506 = extract<39:32>(v5993)
  t507 = extract<31:24>(v5993)
  t508 = extract<23:16>(v5993)
  t509 = extract<15:8>(v5993)
  t510 = extract<63:56>(v5606)
  t511 = extract<55:48>(v5606)
  t512 = extract<47:40>(v5606)
  t513 = extract<39:32>(v5606)
  t514 = extract<31:24>(v5606)
  t515 = extract<23:16>(v5606)
  t516 = extract<15:8>(v5606)
  t517 = extract<63:56>(v6601)
  t518 = extract<55:48>(v6601)
  t519 = extract<47:40>(v6601)
  t520 = extract<39:32>(v6601)
  t521 = extract<31:24>(v6601)
  t522 = extract<23:16>(v6601)
  t523 = extract<15:8>(v6601)
  t524 = extract<31:0>((0x4 + v6620))
  t525 = (v6622 & 0x7ffffff)
  t526 = (v6625 - 0x4)
  t527 = (extract<31:0>(v6635) + extract<31:0>(v6657))
  t528 = (v6659 & 0x7ffffff)
  t529 = (extract<31:0>(v6707) & extract<31:0>(v6657))
  t530 = (v6709 + extract<31:0>(v6686))
  t531 = extract<63:56>(v6929)
  t532 = extract<55:48>(v6929)
  t533 = extract<47:40>(v6929)
  t534 = extract<39:32>(v6929)
  t535 = extract<31:24>(v6929)
  t536 = extract<23:16>(v6929)
  t537 = extract<15:8>(v6929)
  t538 = extract<63:56>(v7011)
  t539 = extract<55:48>(v7011)
  t540 = extract<47:40>(v7011)
  t541 = extract<39:32>(v7011)
  t542 = extract<31:24>(v7011)
  t543 = extract<23:16>(v7011)
  t544 = extract<15:8>(v7011)
  t545 = extract<63:56>(v7406)
  t546 = extract<55:48>(v7406)
  t547 = extract<47:40>(v7406)
  t548 = extract<39:32>(v7406)
  t549 = extract<31:24>(v7406)
  t550 = extract<23:16>(v7406)
  t551 = extract<15:8>(v7406)
  t552 = extract<63:56>(v7460)
  t553 = extract<55:48>(v7460)
  t554 = extract<47:40>(v7460)
  t555 = extract<39:32>(v7460)
  t556 = extract<31:24>(v7460)
  t557 = extract<23:16>(v7460)
  t558 = extract<15:8>(v7460)
  t559 = extract<31:0>(v7606)
  t560 = extract<63:56>(v7639)
  t561 = extract<55:48>(v7639)
  t562 = extract<47:40>(v7639)
  t563 = extract<39:32>(v7639)
  t564 = extract<31:24>(v7639)
  t565 = extract<23:16>(v7639)
  t566 = extract<15:8>(v7639)
  t567 = extract<63:56>(v7657)
  t568 = extract<55:48>(v7657)
  t569 = extract<47:40>(v7657)
  t570 = extract<39:32>(v7657)
  t571 = extract<31:24>(v7657)
  t572 = extract<23:16>(v7657)
  t573 = extract<15:8>(v7657)
  t574 = (v7616 & 0xffffff)
  t575 = extract<31:0>(v7720)
  t576 = -(v7683)
  t577 = (v7727 + extract<31:0>(v7753))
  t578 = (v7772 & 0xffffff)
  t579 = (v7772 - v7730)
  t580 = (v7791 - extract<31:0>(v7770))
  t581 = (0xffffff & v7800)
  t582 = extract<31:0>(v7833)
  t583 = -(v7783)
  t584 = (extract<31:0>(v7720) + extract<31:0>(v7753))
  t585 = (v7876 & 0xffffff)
  t586 = (extract<31:0>(v7899) & extract<31:0>(v7753))
  t587 = (v7901 | extract<31:0>(v7874))
  t588 = (v7809 - v7783)
  t589 = extract<63:56>(v7934)
  t590 = extract<55:48>(v7934)
  t591 = extract<47:40>(v7934)
  t592 = extract<39:32>(v7934)
  t593 = extract<31:24>(v7934)
  t594 = extract<23:16>(v7934)
  t595 = extract<15:8>(v7934)
  t596 = extract<63:56>(v7947)
  t597 = extract<55:48>(v7947)
  t598 = extract<47:40>(v7947)
  t599 = extract<39:32>(v7947)
  t600 = extract<31:24>(v7947)
  t601 = extract<23:16>(v7947)
  t602 = extract<15:8>(v7947)
  t603 = extract<63:56>(v7960)
  t604 = extract<55:48>(v7960)
  t605 = extract<47:40>(v7960)
  t606 = extract<39:32>(v7960)
  t607 = extract<31:24>(v7960)
  t608 = extract<23:16>(v7960)
  t609 = extract<15:8>(v7960)
  t610 = extract<63:56>(v7594)
  t611 = extract<55:48>(v7594)
  t612 = extract<47:40>(v7594)
  t613 = extract<39:32>(v7594)
  t614 = extract<31:24>(v7594)
  t615 = extract<23:16>(v7594)
  t616 = extract<15:8>(v7594)
  t617 = (v7730 + extract<31:0>(v7770))
  t618 = -(v7988)
  t619 = (v7997 & 0xffffff)
  t620 = (extract<31:0>(v8020) & extract<31:0>(v7770))
  t621 = (v8022 | extract<31:0>(v7986))
  t622 = (v8030 + v7851)
  t623 = (v8047 + v7909)
  t624 = (v8056 - v8038)
  t625 = extract<31:0>(v8238)
  t626 = (v8231 - v8224)
  t627 = (extract<31:0>(v8238) + zext<?>(v8264))
  t628 = (v8270 - (v8254 + zext<?>(v8288)))
  t629 = extract<63:56>(v8171)
  t630 = extract<55:48>(v8171)
  t631 = extract<47:40>(v8171)
  t632 = extract<39:32>(v8171)
  t633 = extract<31:24>(v8171)
  t634 = extract<23:16>(v8171)
  t635 = extract<15:8>(v8171)
  t636 = extract<63:56>(v8373)
  t637 = extract<55:48>(v8373)
  t638 = extract<47:40>(v8373)
  t639 = extract<39:32>(v8373)
  t640 = extract<31:24>(v8373)
  t641 = extract<23:16>(v8373)
  t642 = extract<15:8>(v8373)
  t643 = extract<31:0>(v8359)
  t644 = extract<63:56>(v8536)
  t645 = extract<55:48>(v8536)
  t646 = extract<47:40>(v8536)
  t647 = extract<39:32>(v8536)
  t648 = extract<31:24>(v8536)
  t649 = extract<23:16>(v8536)
  t650 = extract<15:8>(v8536)
  t651 = extract<63:56>(v8607)
  t652 = extract<55:48>(v8607)
  t653 = extract<47:40>(v8607)
  t654 = extract<39:32>(v8607)
  t655 = extract<31:24>(v8607)
  t656 = extract<23:16>(v8607)
  t657 = extract<15:8>(v8607)
  t658 = extract<63:56>(v8678)
  t659 = extract<55:48>(v8678)
  t660 = extract<47:40>(v8678)
  t661 = extract<39:32>(v8678)
  t662 = extract<31:24>(v8678)
  t663 = extract<23:16>(v8678)
  t664 = extract<15:8>(v8678)
  t665 = extract<63:56>(v8982)
  t666 = extract<55:48>(v8982)
  t667 = extract<47:40>(v8982)
  t668 = extract<39:32>(v8982)
  t669 = extract<31:24>(v8982)
  t670 = extract<23:16>(v8982)
  t671 = extract<15:8>(v8982)
  t672 = extract<63:56>(v9069)
  t673 = extract<55:48>(v9069)
  t674 = extract<47:40>(v9069)
  t675 = extract<39:32>(v9069)
  t676 = extract<31:24>(v9069)
  t677 = extract<23:16>(v9069)
  t678 = extract<15:8>(v9069)
  t679 = extract<63:56>(v9365)
  t680 = extract<55:48>(v9365)
  t681 = extract<47:40>(v9365)
  t682 = extract<39:32>(v9365)
  t683 = extract<31:24>(v9365)
  t684 = extract<23:16>(v9365)
  t685 = extract<15:8>(v9365)
  t686 = extract<63:56>(v9373)
  t687 = extract<55:48>(v9373)
  t688 = extract<47:40>(v9373)
  t689 = extract<39:32>(v9373)
  t690 = extract<31:24>(v9373)
  t691 = extract<23:16>(v9373)
  t692 = extract<15:8>(v9373)
  t693 = extract<63:56>(v9405)
  t694 = extract<55:48>(v9405)
  t695 = extract<47:40>(v9405)
  t696 = extract<39:32>(v9405)
  t697 = extract<31:24>(v9405)
  t698 = extract<23:16>(v9405)
  t699 = extract<15:8>(v9405)
  t700 = extract<63:56>(v9403)
  t701 = extract<55:48>(v9403)
  t702 = extract<47:40>(v9403)
  t703 = extract<39:32>(v9403)
  t704 = extract<31:24>(v9403)
  t705 = extract<23:16>(v9403)
  t706 = extract<15:8>(v9403)
  t707 = extract<7:0>(v9551)
  t708 = (0x2 * extract<7:0>(v9551))
  t709 = (0x3 * extract<7:0>(v9551))
  t710 = (0x4 * extract<7:0>(v9551))
  t711 = (0x5 * extract<7:0>(v9551))
  t712 = (0x6 * extract<7:0>(v9551))
  t713 = (0x7 * extract<7:0>(v9551))
  t714 = (0x8 * extract<7:0>(v9551))
  t715 = (0x9 * extract<7:0>(v9551))
  t716 = (0xa * extract<7:0>(v9551))
  t717 = (0xb * extract<7:0>(v9551))
  t718 = (0xc * extract<7:0>(v9551))
  t719 = (0xd * extract<7:0>(v9551))
  t720 = (0xe * extract<7:0>(v9551))
  t721 = (0xf * extract<7:0>(v9551))
  t722 = (0x10 * extract<7:0>(v9551))
  t723 = (0x11 * extract<7:0>(v9551))
  t724 = (0x12 * extract<7:0>(v9551))
  t725 = (0x13 * extract<7:0>(v9551))
  t726 = (0x14 * extract<7:0>(v9551))
  t727 = (0x15 * extract<7:0>(v9551))
  t728 = (0x16 * extract<7:0>(v9551))
  t729 = (0x17 * extract<7:0>(v9551))
  t730 = (0x18 * extract<7:0>(v9551))
  t731 = (0x19 * extract<7:0>(v9551))
  t732 = (0x1a * extract<7:0>(v9551))
  t733 = (0x1b * extract<7:0>(v9551))
  t734 = (0x1c * extract<7:0>(v9551))
  t735 = (0x1d * extract<7:0>(v9551))
  t736 = (0x1e * extract<7:0>(v9551))
  t737 = (0x1f * extract<7:0>(v9551))
  t738 = (0x20 * extract<7:0>(v9551))
  t739 = (0x21 * extract<7:0>(v9551))
  t740 = (0x22 * extract<7:0>(v9551))
  t741 = (0x23 * extract<7:0>(v9551))
  t742 = (0x24 * extract<7:0>(v9551))
  t743 = (0x25 * extract<7:0>(v9551))
  t744 = (0x26 * extract<7:0>(v9551))
  t745 = (0x27 * extract<7:0>(v9551))
  t746 = (0x28 * extract<7:0>(v9551))
  t747 = (0x29 * extract<7:0>(v9551))
  t748 = (0x2a * extract<7:0>(v9551))
  t749 = (0x2b * extract<7:0>(v9551))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427015a9: mov rax, qword ptr [r12]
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

    // 0x142ba020b: imul rcx, r13
    rcx = v4170;

    // 0x142ba020f: imul rax, r13
    rax = v4160;

    // 0x142ba0227: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2943;

    // 0x142ba022e: mov rdx, r14
    rdx = v4205;

    // 0x142ba0251: imul rdi, r10
    rdi = v4236;

    // 0x142ba02a2: mov rdx, r11
    rdx = v4140;

    // 0x142ba02c2: imul rbx, r10
    rbx = v4302;

    // 0x142ba02dd: mov rdi, rax
    rdi = v4407;

    // 0x142ba030a: mov r11, qword ptr [rbp - 0x10]
    r11 = v2863;

    // 0x142ba030e: imul rdx, r11
    rdx = v4445;

    // 0x142ba0332: imul rcx, r10
    rcx = v4486;

    // 0x142ba035c: imul r9, r13
    r9 = v4525;

    // 0x142ba0391: imul rax, r11
    rax = v4600;

    // 0x142ba03b9: imul rbx, r10
    rbx = v4650;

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

    // 0x142ba041c: imul r9, r13
    r9 = v4689;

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

    // 0x142ba04e6: imul r8, r13
    r8 = v4275;

    // 0x142ba04ee: imul rdi, r13
    rdi = v4415;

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

    // 0x142ba078a: imul r14, r11
    r14 = v5806;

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

    // 0x142ba07b9: and bl, r10b
    rbx = t85;

    // 0x142ba07bc: xor r12, r15
    r12 = t86;

    // 0x142ba07bf: imul r12, r9
    r12 = t87;

    // 0x142ba07c3: xor r12, rax
    r12 = t88;

    // 0x142ba07d9: sete r9b
    r9 = t89;

    // 0x142ba07dd: movzx ecx, bl
    rcx = t90;

    // 0x142ba07e0: and r9d, ecx
    r9 = t91;

    // 0x142ba07e3: mov r13, r9
    r13 = v5924;

    // 0x142ba07f4: xor rdx, r9
    rdx = t92;

    // 0x142ba07f7: imul rdx, r9
    rdx = t93;

    // 0x142ba07fb: mov rcx, rdx
    rcx = v5953;

    // 0x142ba07fe: shr rcx, 0x3c
    rcx = t94;

    // 0x142ba0802: mov r11, rdx
    r11 = v5953;

    // 0x142ba0805: shr r11, 0x20
    r11 = t95;

    // 0x142ba0809: shr r11, cl
    r11 = t96;

    // 0x142ba080c: xor r11, rdx
    r11 = t97;

    // 0x142ba080f: imul r11, r9
    r11 = t98;

    // 0x142ba0813: xor r11, rax
    r11 = t99;

    // 0x142ba081d: mov rcx, r11
    rcx = v5993;

    // 0x142ba0820: mov rax, rsi
    rax = v5606;

    // 0x142ba0827: sub rcx, rsi
    rcx = t100;

    // 0x142ba082a: sub rcx, r14
    rcx = t101;

    // 0x142ba0837: add rsi, rcx
    rsi = t102;

    // 0x142ba0844: mov r9, r8
    r9 = v5141;

    // 0x142ba0847: xor r9, r10
    r9 = v6052;

    // 0x142ba084e: mov rcx, r9
    rcx = v6063;

    // 0x142ba0855: mov rbx, r9
    rbx = v6063;

    // 0x142ba086c: mov r12, r8
    r12 = v5141;

    // 0x142ba086f: xor r12, r15
    r12 = v6099;

    // 0x142ba0876: mov rcx, r12
    rcx = v6110;

    // 0x142ba087d: mov r9, r12
    r9 = v6110;

    // 0x142ba0892: imul rsi, r13
    rsi = t103;

    // 0x142ba0896: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3735;

    // 0x142ba089d: lea r10, [r14 + rsi]
    r10 = t104;

    // 0x142ba08a1: add r10, rax
    r10 = t105;

    // 0x142ba08ae: sub r13, r10
    r13 = t106;

    // 0x142ba08bb: imul r13, rcx
    r13 = v6179;

    // 0x142ba08dd: mov r15, r8
    r15 = v5141;

    // 0x142ba08e0: xor r15, rbx
    r15 = v6225;

    // 0x142ba08e7: mov rcx, r15
    rcx = v6236;

    // 0x142ba08ee: mov r12, r15
    r12 = v6236;

    // 0x142ba090f: sete r11b
    r11 = t107;

    // 0x142ba0921: mov r15, r8
    r15 = v5141;

    // 0x142ba0924: xor r15, rbx
    r15 = v6299;

    // 0x142ba092b: mov rcx, r15
    rcx = v6310;

    // 0x142ba0932: mov r12, r15
    r12 = v6310;

    // 0x142ba0953: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4355;

    // 0x142ba0957: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5014;

    // 0x142ba0963: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4378;

    // 0x142ba0967: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5029;

    // 0x142ba0985: xor r8, rdi
    r8 = v6407;

    // 0x142ba098c: mov rcx, r8
    rcx = v6416;

    // 0x142ba0993: mov rbx, r8
    rbx = v6416;

    // 0x142ba09a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4553;

    // 0x142ba09ab: mov r12, qword ptr [rbp - 0x68]
    r12 = v4771;

    // 0x142ba09c1: mov rcx, rbx
    rcx = v6473;

    // 0x142ba09c4: sub rcx, qword ptr [rbp - 0x58]
    rcx = t108;

    // 0x142ba09c8: sub rcx, r14
    rcx = t109;

    // 0x142ba09cb: sub rcx, rsi
    rcx = t110;

    // 0x142ba09ce: sub rcx, r13
    rcx = t111;

    // 0x142ba09db: add rax, rcx
    rax = t112;

    // 0x142ba09de: add r10, qword ptr [rbp - 0xe0]
    r10 = t113;

    // 0x142ba09e5: add r10, r13
    r10 = t114;

    // 0x142ba09f2: add rdx, r10
    rdx = t115;

    // 0x142ba09f5: and r11b, byte ptr [rbp - 1]
    r11 = t107;

    // 0x142ba09f9: and r11b, r15b
    r11 = t107;

    // 0x142ba0a07: mov r13, rcx
    r13 = v6577;

    // 0x142ba0a0e: add rdx, rax
    rdx = v6553;

    // 0x142ba0a15: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2818;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    rcx = t116;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    rcx = t117;

    // 0x142ba0a22: mov rax, rbx
    rax = v6620;

    // 0x142ba0a25: shr rax, 0x1b
    rax = t118;

    // 0x142ba0a2e: setb dl
    rdx = t119;

    // 0x142ba0a31: add eax, edx
    rax = t120;

    // 0x142ba0a33: mov rsi, rax
    rsi = v6660;

    // 0x142ba0a36: shl rsi, 0x1b
    rsi = t121;

    // 0x142ba0a3a: or rcx, rsi
    rcx = t122;

    // 0x142ba0a3d: mov rsi, rbx
    rsi = v6620;

    // 0x142ba0a40: shr rsi, 0x36
    rsi = t123;

    // 0x142ba0a4b: sete dil
    rdi = t124;

    // 0x142ba0a4f: and edi, edx
    rdi = t125;

    // 0x142ba0a51: add edi, esi
    rdi = t126;

    // 0x142ba0a5d: and rax, rcx
    rax = t127;

    // 0x142ba0a60: shl rdi, 0x36
    rdi = t128;

    // 0x142ba0a64: or rax, rdi
    rax = t129;

    // 0x142ba0a71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2833;

    // 0x142ba0a85: xor rdx, qword ptr [rbp - 0x78]
    rdx = t130;

    // 0x142ba0a89: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2805;

    // 0x142ba0a90: sub r15, rax
    r15 = t131;

    // 0x142ba0a93: mov rcx, r15
    rcx = v6779;

    // 0x142ba0a96: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5182;

    // 0x142ba0a9d: imul rcx, rbx
    rcx = t132;

    // 0x142ba0aa1: add rax, rcx
    rax = t133;

    // 0x142ba0aa4: sub rdx, rax
    rdx = t134;

    // 0x142ba0aa7: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5429;

    // 0x142ba0aae: imul rdx, r14
    rdx = v6803;

    // 0x142ba0ab2: add rax, rdx
    rax = t135;

    // 0x142ba0ab5: add rdx, rcx
    rdx = t136;

    // 0x142ba0ab8: sub r15, rdx
    r15 = t137;

    // 0x142ba0abd: mov r8, rsi
    r8 = v6751;

    // 0x142ba0ac6: mov r9, qword ptr [rbp - 0x20]
    r9 = v6371;

    // 0x142ba0aca: mov rsi, r9
    rsi = v6860;

    // 0x142ba0ad0: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5519;

    // 0x142ba0ad7: mov rdx, r11
    rdx = v6871;

    // 0x142ba0ade: lea rdi, [rax + rdx]
    rdi = v6817;

    // 0x142ba0ae2: sub rsi, rdi
    rsi = t138;

    // 0x142ba0ae8: mov r10, r8
    r10 = v6843;

    // 0x142ba0af1: mov r8, r9
    r8 = v6860;

    // 0x142ba0af7: sub r8, rdi
    r8 = t138;

    // 0x142ba0afa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5924;

    // 0x142ba0afe: mov r12, qword ptr [rbp - 0x90]
    r12 = v5814;

    // 0x142ba0b05: or rcx, r12
    rcx = t139;

    // 0x142ba0b0c: imul rsi, rcx
    rsi = t140;

    // 0x142ba0b10: add rdx, rsi
    rdx = v6947;

    // 0x142ba0b13: sub r8, rsi
    r8 = t141;

    // 0x142ba0b16: add rax, rdx
    rax = t142;

    // 0x142ba0b19: mov rcx, r15
    rcx = v6833;

    // 0x142ba0b1c: sub rcx, rdx
    rcx = t143;

    // 0x142ba0b1f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6187;

    // 0x142ba0b26: imul r8, r15
    r8 = v6959;

    // 0x142ba0b2a: add rax, r8
    rax = t144;

    // 0x142ba0b2d: sub rcx, r8
    rcx = t145;

    // 0x142ba0b34: add rcx, rax
    rcx = v6991;

    // 0x142ba0b3b: mov r8, qword ptr [rbp - 0x48]
    r8 = v2969;

    // 0x142ba0b3f: mov rsi, r8
    rsi = v7030;

    // 0x142ba0b50: mov rax, rsi
    rax = v7034;

    // 0x142ba0b56: mov r9, rax
    r9 = v7045;

    // 0x142ba0b6b: mov rdx, r8
    rdx = v7030;

    // 0x142ba0b94: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x142ba0b98: sub rcx, r13
    rcx = t146;

    // 0x142ba0ba5: lea r10, [rcx + rsi]
    r10 = t147;

    // 0x142ba0ba9: imul r10, rbx
    r10 = t148;

    // 0x142ba0bad: mov rbx, r11
    rbx = v6871;

    // 0x142ba0bb0: or rbx, r14
    rbx = v6811;

    // 0x142ba0bb3: add rax, r9
    rax = v7050;

    // 0x142ba0bc2: lea r8, [rax + r9]
    r8 = v7159;

    // 0x142ba0bc9: add r9, r9
    r9 = v7163;

    // 0x142ba0bcc: mov rdi, r8
    rdi = v7161;

    // 0x142ba0bcf: sub r8, r9
    r8 = v7161;

    // 0x142ba0bd5: mov r9, rax
    r9 = v7143;

    // 0x142ba0be9: mov r11, rax
    r11 = v7143;

    // 0x142ba0c20: sub rsi, r10
    rsi = t149;

    // 0x142ba0c23: mov rax, rsi
    rax = v7321;

    // 0x142ba0c26: sub rax, r13
    rax = t150;

    // 0x142ba0c29: add r9, rax
    r9 = t151;

    // 0x142ba0c2c: add rax, qword ptr [rbp - 0x38]
    rax = t152;

    // 0x142ba0c30: add rsi, rcx
    rsi = t153;

    // 0x142ba0c33: add r10, r13
    r10 = t154;

    // 0x142ba0c36: imul r9, rbx
    r9 = v7339;

    // 0x142ba0c3a: sub rax, r9
    rax = t155;

    // 0x142ba0c3d: sub rsi, r9
    rsi = t156;

    // 0x142ba0c40: add r10, r9
    r10 = t157;

    // 0x142ba0c43: or r15, r12
    r15 = v6985;

    // 0x142ba0c46: or r15, qword ptr [rbp - 0x10]
    r15 = t158;

    // 0x142ba0c4a: imul rax, r15
    rax = t159;

    // 0x142ba0c52: sub rsi, rax
    rsi = t160;

    // 0x142ba0c55: add r10, rax
    r10 = t161;

    // 0x142ba0c62: add rax, r10
    rax = t162;

    // 0x142ba0c65: mov r8, qword ptr [rbp - 0x30]
    r8 = v6577;

    // 0x142ba0c6d: add rax, rsi
    rax = v7446;

    // 0x142ba0c77: mov r12, qword ptr [rbp - 0x80]
    r12 = v2897;

    // 0x142ba0c7b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x142ba0c7f: sub r12, rsi
    r12 = t163;

    // 0x142ba0c82: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5182;

    // 0x142ba0c89: mov rax, rdi
    rax = v7491;

    // 0x142ba0c8c: imul rax, r12
    rax = t164;

    // 0x142ba0ca9: sub rcx, rsi
    rcx = t165;

    // 0x142ba0cac: sub rcx, rax
    rcx = t166;

    // 0x142ba0cb9: add rdx, rcx
    rdx = t167;

    // 0x142ba0cbc: lea rcx, [rax + rsi]
    rcx = t168;

    // 0x142ba0cc0: sub r12, rax
    r12 = t169;

    // 0x142ba0cc3: imul rdx, rbx
    rdx = v7545;

    // 0x142ba0cc7: add rcx, rdx
    rcx = t170;

    // 0x142ba0cca: sub r12, rdx
    r12 = t171;

    // 0x142ba0ccd: or r15, r8
    r15 = v7406;

    // 0x142ba0cd0: imul r12, r15
    r12 = t172;

    // 0x142ba0cd4: add r12, rcx
    r12 = t173;

    // 0x142ba0cd7: mov r8, qword ptr [rbp - 0x20]
    r8 = v6371;

    // 0x142ba0cde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2930;

    // 0x142ba0ce5: or eax, ecx
    rax = t174;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    r10 = t175;

    // 0x142ba0ceb: mov esi, r10d
    rsi = t175;

    // 0x142ba0cf1: mov r14, rcx
    r14 = v7606;

    // 0x142ba0cf4: sub r14, qword ptr [rbp - 0xa8]
    r14 = t176;

    // 0x142ba0cfb: or rbx, rdi
    rbx = t177;

    // 0x142ba0d02: imul rbx, r14
    rbx = t178;

    // 0x142ba0d17: and esi, edx
    rsi = t179;

    // 0x142ba0d1c: mov r9, r8
    r9 = v7602;

    // 0x142ba0d1f: mov r13, r8
    r13 = v7602;

    // 0x142ba0d2c: mov rax, rcx
    rax = v7606;

    // 0x142ba0d2f: shr rax, 0x18
    rax = t180;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    r8 = t181;

    // 0x142ba0d37: or r9d, eax
    r9 = t182;

    // 0x142ba0d3e: seta dil
    rdi = t183;

    // 0x142ba0d48: seta r11b
    r11 = t184;

    // 0x142ba0d4c: add r8d, edi
    r8 = t185;

    // 0x142ba0d4f: mov esi, r8d
    rsi = t185;

    // 0x142ba0d52: and esi, edx
    rsi = t186;

    // 0x142ba0d54: sub r8d, r9d
    r8 = t187;

    // 0x142ba0d57: sub r8d, r11d
    r8 = t188;

    // 0x142ba0d5a: and edx, r8d
    rdx = t189;

    // 0x142ba0d5d: shl r8, 0x18
    r8 = t190;

    // 0x142ba0d61: or r10, r8
    r10 = v7817;

    // 0x142ba0d64: mov r8, rcx
    r8 = v7606;

    // 0x142ba0d67: shr r8, 0x30
    r8 = t191;

    // 0x142ba0d6b: mov rbx, r13
    rbx = v7700;

    // 0x142ba0d75: or r13d, r8d
    r13 = t192;

    // 0x142ba0d7d: seta cl
    rcx = t193;

    // 0x142ba0d80: add eax, edi
    rax = t194;

    // 0x142ba0d8a: sete r15b
    r15 = t195;

    // 0x142ba0d8e: and r15d, edi
    r15 = t196;

    // 0x142ba0d91: or r15d, ecx
    r15 = t197;

    // 0x142ba0d98: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2673;

    // 0x142ba0d9f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6601;

    // 0x142ba0da6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7011;

    // 0x142ba0dae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7460;

    // 0x142ba0dbd: mov r12, rcx
    r12 = v7932;

    // 0x142ba0dc0: seta al
    rax = t198;

    // 0x142ba0dc3: add r9d, r11d
    r9 = t199;

    // 0x142ba0dc6: neg r9d
    r9 = t200;

    // 0x142ba0dd2: sete cl
    rcx = t201;

    // 0x142ba0dd5: and ecx, r11d
    rcx = t202;

    // 0x142ba0dd8: or ecx, eax
    rcx = t203;

    // 0x142ba0dda: add ecx, r13d
    rcx = t204;

    // 0x142ba0ddd: add ebx, r8d
    rbx = t205;

    // 0x142ba0de0: add ebx, r15d
    rbx = t206;

    // 0x142ba0de3: sub ebx, ecx
    rbx = t207;

    // 0x142ba0def: and rdx, r10
    rdx = t208;

    // 0x142ba0df2: shl rbx, 0x30
    rbx = t209;

    // 0x142ba0df6: or rdx, rbx
    rdx = t210;

    // 0x142ba0df9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7657;

    // 0x142ba0e00: sub r14, rcx
    r14 = t211;

    // 0x142ba0e03: mov rax, qword ptr [rbp - 0xa8]
    rax = v3073;

    // 0x142ba0e0a: add rax, rcx
    rax = t212;

    // 0x142ba0e0d: mov rcx, rdx
    rcx = v8090;

    // 0x142ba0e10: sub rcx, rax
    rcx = t213;

    // 0x142ba0e13: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8119;

    // 0x142ba0e1b: add rax, rcx
    rax = t214;

    // 0x142ba0e1e: sub r14, rcx
    r14 = t215;

    // 0x142ba0e21: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5924;

    // 0x142ba0e25: mov r9, qword ptr [rbp - 0x30]
    r9 = v6577;

    // 0x142ba0e29: or rcx, r9
    rcx = v8147;

    // 0x142ba0e2c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v6187;

    // 0x142ba0e33: or rcx, rbx
    rcx = t216;

    // 0x142ba0e36: imul r14, rcx
    r14 = t217;

    // 0x142ba0e3a: add r14, rax
    r14 = t218;

    // 0x142ba0e3d: mov r15, qword ptr [rbp - 0x20]
    r15 = v6371;

    // 0x142ba0e41: mov rcx, r15
    rcx = v8179;

    // 0x142ba0e44: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2930;

    // 0x142ba0e4b: or rcx, r10
    rcx = v8183;

    // 0x142ba0e4e: lea rax, [r15 + r10]
    rax = v8183;

    // 0x142ba0e52: mov rsi, rax
    rsi = v8192;

    // 0x142ba0e58: mov r8, qword ptr [rbp - 0x148]
    r8 = v2956;

    // 0x142ba0e5f: sub rdx, r8
    rdx = t219;

    // 0x142ba0e62: mov r11, qword ptr [rbp - 0x78]
    r11 = v6929;

    // 0x142ba0e66: imul rdx, r11
    rdx = t220;

    // 0x142ba0e6a: mov rcx, r10
    rcx = v8183;

    // 0x142ba0e77: and rcx, r13
    rcx = t221;

    // 0x142ba0e7a: and rsi, r13
    rsi = t222;

    // 0x142ba0e7d: shr r10, 0x24
    r10 = t223;

    // 0x142ba0e88: or edi, r10d
    rdi = t224;

    // 0x142ba0e8e: adc r15d, r10d
    r15 = t225;

    // 0x142ba0e97: sbb r15d, edi
    r15 = t226;

    // 0x142ba0ea2: shl r15, 0x24
    r15 = t227;

    // 0x142ba0ea6: sub rax, r8
    rax = t228;

    // 0x142ba0ea9: add rax, r15
    rax = t229;

    // 0x142ba0eac: sub rax, rdx
    rax = t230;

    // 0x142ba0eaf: imul rax, rbx
    rax = v8337;

    // 0x142ba0eb3: add rax, rdx
    rax = t231;

    // 0x142ba0eb6: lea rcx, [rax + r8]
    rcx = t232;

    // 0x142ba0eba: mov rdx, r8
    rdx = v8204;

    // 0x142ba0ebd: neg rax
    rax = t233;

    // 0x142ba0ec4: add rax, rcx
    rax = v8357;

    // 0x142ba0ecf: mov r14, qword ptr [rbp - 0x48]
    r14 = v2969;

    // 0x142ba0ee7: mov r8, qword ptr [rbp - 0x18]
    r8 = v7639;

    // 0x142ba0eeb: or r8, r11
    r8 = t234;

    // 0x142ba0eee: mov r11, qword ptr [rbp - 0x138]
    r11 = v3576;

    // 0x142ba0f06: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2995;

    // 0x142ba0f0d: imul rax, rcx
    rax = t235;

    // 0x142ba0f11: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2805;

    // 0x142ba0f18: sub rcx, r10
    rcx = t236;

    // 0x142ba0f1b: imul rcx, r8
    rcx = t237;

    // 0x142ba0f1f: mov esi, edx
    rsi = t238;

    // 0x142ba0f2b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3021;

    // 0x142ba0f32: imul rdx, rdi
    rdx = t239;

    // 0x142ba0f36: sub rdi, rsi
    rdi = t240;

    // 0x142ba0f39: imul rdi, r8
    rdi = t241;

    // 0x142ba0f3d: imul r8, r14
    r8 = t242;

    // 0x142ba0f41: sub r11, r8
    r11 = t243;

    // 0x142ba0f44: add r11, qword ptr [rbp - 0x128]
    r11 = t244;

    // 0x142ba0f4b: sub r14, r8
    r14 = t245;

    // 0x142ba0f4e: add r8, qword ptr [rbp - 0xd0]
    r8 = t246;

    // 0x142ba0f55: imul r11, rbx
    r11 = v8488;

    // 0x142ba0f59: sub r14, r11
    r14 = t247;

    // 0x142ba0f5c: add r8, r11
    r8 = t248;

    // 0x142ba0f63: add r8, r14
    r8 = v8524;

    // 0x142ba0f6e: add rcx, r10
    rcx = t249;

    // 0x142ba0f71: mov r8, qword ptr [rbp - 0x118]
    r8 = v4342;

    // 0x142ba0f78: sub r8, rcx
    r8 = t250;

    // 0x142ba0f7b: mov r11, rbx
    r11 = v8158;

    // 0x142ba0f7e: imul r8, rbx
    r8 = v8565;

    // 0x142ba0f82: sub rax, rcx
    rax = t251;

    // 0x142ba0f85: add rcx, r8
    rcx = t252;

    // 0x142ba0f88: sub rax, r8
    rax = t253;

    // 0x142ba0f8f: add rax, rcx
    rax = v8587;

    // 0x142ba0f9a: add rdi, rsi
    rdi = t254;

    // 0x142ba0f9d: mov rax, qword ptr [rbp - 0x120]
    rax = v4329;

    // 0x142ba0fa4: sub rax, rdi
    rax = t255;

    // 0x142ba0fa7: imul rax, rbx
    rax = v8636;

    // 0x142ba0fab: sub rdx, rdi
    rdx = t256;

    // 0x142ba0fae: add rdi, rax
    rdi = t257;

    // 0x142ba0fb1: sub rdx, rax
    rdx = t258;

    // 0x142ba0fb8: mov rbx, r9
    rbx = v8149;

    // 0x142ba0fbb: add rdx, rdi
    rdx = v8656;

    // 0x142ba0fc6: mov al, byte ptr [rbp - 0x60]
    rax = t259;

    // 0x142ba0fc9: and al, byte ptr [rbp - 2]
    rax = t259;

    // 0x142ba0fcc: and al, byte ptr [rbp - 1]
    rax = t259;

    // 0x142ba0fd5: mov r10, qword ptr [rbp - 0x158]
    r10 = v3047;

    // 0x142ba0fdc: mov rcx, r10
    rcx = v8722;

    // 0x142ba0fed: mov rax, rcx
    rax = v8726;

    // 0x142ba1001: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3060;

    // 0x142ba1010: add rdi, rdx
    rdi = v8735;

    // 0x142ba1013: add rdi, r8
    rdi = v8741;

    // 0x142ba1016: add rax, r10
    rax = v8722;

    // 0x142ba103a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3073;

    // 0x142ba1041: sub rdi, rdx
    rdi = t260;

    // 0x142ba104e: add rdi, rcx
    rdi = t261;

    // 0x142ba1051: mov rsi, rdi
    rsi = v8830;

    // 0x142ba1054: mov r14, qword ptr [rbp - 0x88]
    r14 = v5182;

    // 0x142ba105b: imul rsi, r14
    rsi = t262;

    // 0x142ba105f: mov rax, qword ptr [rbp - 0x80]
    rax = v7508;

    // 0x142ba1066: sub rax, rsi
    rax = t263;

    // 0x142ba1069: mov r8, rax
    r8 = v8856;

    // 0x142ba1076: add rax, r8
    rax = t264;

    // 0x142ba1079: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5429;

    // 0x142ba1080: imul rax, r8
    rax = v8868;

    // 0x142ba1084: add rax, rsi
    rax = t265;

    // 0x142ba1087: sub rdi, rax
    rdi = t266;

    // 0x142ba108a: add rax, rdx
    rax = t267;

    // 0x142ba108d: mov rdx, rdi
    rdx = v8890;

    // 0x142ba1090: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5519;

    // 0x142ba109b: add rax, rdx
    rax = v8898;

    // 0x142ba109e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6388;

    // 0x142ba10a2: sub rsi, rax
    rsi = t268;

    // 0x142ba10a5: add rsi, rcx
    rsi = t269;

    // 0x142ba10a8: imul rsi, qword ptr [rbp - 0x38]
    rsi = t270;

    // 0x142ba10ad: sub rdi, rdx
    rdi = v8890;

    // 0x142ba10b0: sub rdi, rsi
    rdi = t271;

    // 0x142ba10b3: add rsi, rax
    rsi = t272;

    // 0x142ba10c0: add rax, rsi
    rax = t273;

    // 0x142ba10c7: add rax, rdi
    rax = v8970;

    // 0x142ba10dc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2792;

    // 0x142ba10e6: add rax, qword ptr [rbp - 0x100]
    rax = t274;

    // 0x142ba10ed: mov r9, qword ptr [rbp - 0x10]
    r9 = v5924;

    // 0x142ba10f1: imul rax, r9
    rax = t275;

    // 0x142ba10f5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6473;

    // 0x142ba10fc: sub rdx, rax
    rdx = t276;

    // 0x142ba1109: add rcx, rdx
    rcx = t277;

    // 0x142ba1116: add rdx, rax
    rdx = t278;

    // 0x142ba111d: add rdx, rcx
    rdx = v9057;

    // 0x142ba114e: imul rax, r14
    rax = t279;

    // 0x142ba115c: imul rdx, r14
    rdx = t280;

    // 0x142ba116a: add rcx, rdx
    rcx = t281;

    // 0x142ba116d: imul rcx, r8
    rcx = v9131;

    // 0x142ba1171: sub rdx, rcx
    rdx = t282;

    // 0x142ba117e: add rsi, rdx
    rsi = t283;

    // 0x142ba1185: sub rdx, rsi
    rdx = v9143;

    // 0x142ba1192: add rdi, rdx
    rdi = t284;

    // 0x142ba1195: imul rdi, qword ptr [rbp - 0x90]
    rdi = v9175;

    // 0x142ba119d: sub rdx, rdi
    rdx = t285;

    // 0x142ba11aa: add r8, rdx
    r8 = t286;

    // 0x142ba11ad: imul r8, r9
    r8 = t287;

    // 0x142ba11b1: sub rdx, r8
    rdx = t288;

    // 0x142ba11be: add r9, rdx
    r9 = t289;

    // 0x142ba11c1: imul r9, r11
    r9 = v9219;

    // 0x142ba11c5: sub rdx, r9
    rdx = t290;

    // 0x142ba11d2: add r10, rdx
    r10 = t291;

    // 0x142ba11d9: add rax, qword ptr [rbp - 0xa0]
    rax = t292;

    // 0x142ba11e0: add rax, rcx
    rax = t293;

    // 0x142ba11e3: add rax, rsi
    rax = v9261;

    // 0x142ba11e6: add rax, rdi
    rax = t294;

    // 0x142ba11e9: add rax, r8
    rax = t295;

    // 0x142ba11ec: add rax, r9
    rax = t296;

    // 0x142ba11ef: add rax, r10
    rax = v9293;

    // 0x142ba11fc: add rcx, rax
    rcx = t297;

    // 0x142ba11ff: add rcx, qword ptr [rbp - 0x40]
    rcx = t298;

    // 0x142ba120a: pop rbp
    rbp = v2057;

    // 0x14048c7b9: mov rsp, r12
    rsp = v7984;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7947;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7960;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7594;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8171;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8373;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8536;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8607;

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
    rbx = v8678;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8982;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9359;

    // 0x14014ff7b: mov rax, rcx
    rax = v9353;

    // 0x14014ff88: mov r10, rsi
    r10 = v9487;

    // 0x14014ff8b: imul r10, r8
    r10 = t299;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9495;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t300;

    // 0x14014ff96: mov rcx, r10
    rcx = v9495;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t301;

    // 0x14014ff9d: shr rbx, cl
    rbx = t302;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9409;

    // 0x14014ffa3: xor rbx, r10
    rbx = t303;

    // 0x14014ffa6: imul rbx, r8
    rbx = t304;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t305;

    // 0x14014ffad: shl rax, 0x30
    rax = t306;

    // 0x14014ffb1: or rax, r9
    rax = t307;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t308;

    // 0x14014ffc9: neg rcx
    rcx = t309;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t310;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t311;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t312;

    // 0x14014fff8: imul rdx, rbx
    rdx = t313;

    // 0x140150003: sub r9, rdx
    r9 = t314;

    // 0x140150006: mov rdx, rax
    rdx = v9551;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x1403e6b86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427015ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427015cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b9fd26: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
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
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x142b9fd4d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x142b9fd77: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x951770c7c1f35fa8;

    // 0x142b9fdaa: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v2897;

    // 0x142b9fdc0: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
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
    *(uint8_t*)0x7fff001fecef = t427;
    *(uint8_t*)0x7fff001fecee = t428;
    *(uint8_t*)0x7fff001feced = t429;
    *(uint8_t*)0x7fff001fecec = t430;
    *(uint8_t*)0x7fff001feceb = t431;
    *(uint8_t*)0x7fff001fecea = t432;
    *(uint8_t*)0x7fff001fece9 = t433;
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
    *(uint8_t*)0x7fff001fedbf = t434;
    *(uint8_t*)0x7fff001fedbe = t435;
    *(uint8_t*)0x7fff001fedbd = t436;
    *(uint8_t*)0x7fff001fedbc = t437;
    *(uint8_t*)0x7fff001fedbb = t438;
    *(uint8_t*)0x7fff001fedba = t439;
    *(uint8_t*)0x7fff001fedb9 = t440;
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x142b9fe05: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t441;
    *(uint8_t*)0x7fff001fece6 = t442;
    *(uint8_t*)0x7fff001fece5 = t443;
    *(uint8_t*)0x7fff001fece4 = t444;
    *(uint8_t*)0x7fff001fece3 = t445;
    *(uint8_t*)0x7fff001fece2 = t446;
    *(uint8_t*)0x7fff001fece1 = t447;
    *(uint64_t*)0x7fff001fece0 = v2995;

    // 0x142b9fe14: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t448;
    *(uint8_t*)0x7fff001fee0e = t449;
    *(uint8_t*)0x7fff001fee0d = t450;
    *(uint8_t*)0x7fff001fee0c = t451;
    *(uint8_t*)0x7fff001fee0b = t452;
    *(uint8_t*)0x7fff001fee0a = t453;
    *(uint8_t*)0x7fff001fee09 = t454;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x142b9fe20: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t455;
    *(uint8_t*)0x7fff001fecf6 = t456;
    *(uint8_t*)0x7fff001fecf5 = t457;
    *(uint8_t*)0x7fff001fecf4 = t458;
    *(uint8_t*)0x7fff001fecf3 = t459;
    *(uint8_t*)0x7fff001fecf2 = t460;
    *(uint8_t*)0x7fff001fecf1 = t461;
    *(uint64_t*)0x7fff001fecf0 = v3021;

    // 0x142b9fe2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t462;
    *(uint8_t*)0x7fff001fedfe = t463;
    *(uint8_t*)0x7fff001fedfd = t464;
    *(uint8_t*)0x7fff001fedfc = t465;
    *(uint8_t*)0x7fff001fedfb = t466;
    *(uint8_t*)0x7fff001fedfa = t467;
    *(uint8_t*)0x7fff001fedf9 = t468;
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
    *(uint8_t*)0x7fff001fed8f = t469;
    *(uint8_t*)0x7fff001fed8e = t470;
    *(uint8_t*)0x7fff001fed8d = t471;
    *(uint8_t*)0x7fff001fed8c = t472;
    *(uint8_t*)0x7fff001fed8b = t473;
    *(uint8_t*)0x7fff001fed8a = t474;
    *(uint8_t*)0x7fff001fed89 = t475;
    *(uint64_t*)0x7fff001fed88 = v3073;

    // 0x142b9fe6a: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed4f = t441;
    *(uint8_t*)0x7fff001fed4e = t442;
    *(uint8_t*)0x7fff001fed4d = t443;
    *(uint8_t*)0x7fff001fed4c = t444;
    *(uint8_t*)0x7fff001fed4b = t445;
    *(uint8_t*)0x7fff001fed4a = t446;
    *(uint8_t*)0x7fff001fed49 = t447;
    *(uint64_t*)0x7fff001fed48 = v2995;

    // 0x142b9fea2: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed4f = t413;
    *(uint8_t*)0x7fff001fed4e = t414;
    *(uint8_t*)0x7fff001fed4d = t415;
    *(uint8_t*)0x7fff001fed4c = t416;
    *(uint8_t*)0x7fff001fed4b = t417;
    *(uint8_t*)0x7fff001fed4a = t418;
    *(uint8_t*)0x7fff001fed49 = t419;
    *(uint64_t*)0x7fff001fed48 = v2897;

    // 0x142b9feda: mov qword ptr [r8 + rdi], r13
    *(uint8_t*)0x7fff001fed4f = t434;
    *(uint8_t*)0x7fff001fed4e = t435;
    *(uint8_t*)0x7fff001fed4d = t436;
    *(uint8_t*)0x7fff001fed4c = t437;
    *(uint8_t*)0x7fff001fed4b = t438;
    *(uint8_t*)0x7fff001fed4a = t439;
    *(uint8_t*)0x7fff001fed49 = t440;
    *(uint64_t*)0x7fff001fed48 = v2982;

    // 0x142b9ff12: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x142b9ff4a: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed4f = t420;
    *(uint8_t*)0x7fff001fed4e = t421;
    *(uint8_t*)0x7fff001fed4d = t422;
    *(uint8_t*)0x7fff001fed4c = t423;
    *(uint8_t*)0x7fff001fed4b = t424;
    *(uint8_t*)0x7fff001fed4a = t425;
    *(uint8_t*)0x7fff001fed49 = t426;
    *(uint64_t*)0x7fff001fed48 = v2930;

    // 0x142b9ff82: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t462;
    *(uint8_t*)0x7fff001fed4e = t463;
    *(uint8_t*)0x7fff001fed4d = t464;
    *(uint8_t*)0x7fff001fed4c = t465;
    *(uint8_t*)0x7fff001fed4b = t466;
    *(uint8_t*)0x7fff001fed4a = t467;
    *(uint8_t*)0x7fff001fed49 = t468;
    *(uint64_t*)0x7fff001fed48 = v3034;

    // 0x142b9ffbe: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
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
    *(uint8_t*)0x7fff001fed4f = t455;
    *(uint8_t*)0x7fff001fed4e = t456;
    *(uint8_t*)0x7fff001fed4d = t457;
    *(uint8_t*)0x7fff001fed4c = t458;
    *(uint8_t*)0x7fff001fed4b = t459;
    *(uint8_t*)0x7fff001fed4a = t460;
    *(uint8_t*)0x7fff001fed49 = t461;
    *(uint64_t*)0x7fff001fed48 = v3021;

    // 0x142ba0035: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xbc;
    *(uint8_t*)0x7fff001fecfe = 0x5;
    *(uint8_t*)0x7fff001fecfd = 0x3b;
    *(uint8_t*)0x7fff001fecfc = 0xf8;
    *(uint8_t*)0x7fff001fecfb = 0xcb;
    *(uint8_t*)0x7fff001fecfa = 0xe7;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3576;

    // 0x142ba003f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x16;
    *(uint8_t*)0x7fff001fed06 = 0x59;
    *(uint8_t*)0x7fff001fed05 = 0x10;
    *(uint8_t*)0x7fff001fed04 = 0xcd;
    *(uint8_t*)0x7fff001fed03 = 0xd3;
    *(uint8_t*)0x7fff001fed02 = 0x73;
    *(uint8_t*)0x7fff001fed01 = 0xdb;
    *(uint64_t*)0x7fff001fed00 = v3595;

    // 0x142ba0049: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x142ba005e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x43;
    *(uint8_t*)0x7fff001fed66 = 0xfb;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x6;
    *(uint8_t*)0x7fff001fed63 = 0x34;
    *(uint8_t*)0x7fff001fed62 = 0x37;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3639;

    // 0x142ba0065: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed48 = v3557;

    // 0x142ba00a8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x149101a14a670812;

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
    *(uint8_t*)0x7fff001fed4f = 0x43;
    *(uint8_t*)0x7fff001fed4e = 0xfb;
    *(uint8_t*)0x7fff001fed4d = 0x44;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0x34;
    *(uint8_t*)0x7fff001fed4a = 0x37;
    *(uint8_t*)0x7fff001fed49 = 0xff;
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
    *(bytes<0>*)<sym> = 0x4bde9f2bd83fb616;

    // 0x142ba02a9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4329;

    // 0x142ba02b4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4342;

    // 0x142ba02be: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4355;

    // 0x142ba02c9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4378;

    // 0x142ba0363: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4553;

    // 0x142ba03a2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xe6;
    *(uint8_t*)0x7fff001fede6 = 0x99;
    *(uint8_t*)0x7fff001fede5 = 0x85;
    *(uint8_t*)0x7fff001fede4 = 0xae;
    *(uint8_t*)0x7fff001fede3 = 0xd9;
    *(uint8_t*)0x7fff001fede2 = 0xb;
    *(uint8_t*)0x7fff001fede1 = 0xf4;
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
    *(uint8_t*)0x7fff001fedd7 = 0x4f;
    *(uint8_t*)0x7fff001fedd6 = 0xa6;
    *(uint8_t*)0x7fff001fedd5 = 0x47;
    *(uint8_t*)0x7fff001fedd4 = 0xaf;
    *(uint8_t*)0x7fff001fedd3 = 0x2e;
    *(uint8_t*)0x7fff001fedd2 = 0x28;
    *(uint8_t*)0x7fff001fedd1 = 0x7a;
    *(uint64_t*)0x7fff001fedd0 = v5014;

    // 0x142ba04f2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5029;

    // 0x142ba0539: cmp r12, rax
    *(bytes<0>*)<sym> = t483;

    // 0x142ba056b: and esi, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142ba056d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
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
    *(bytes<0>*)<sym> = t492;

    // 0x142ba07dd: movzx ecx, bl
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x142ba07e0: and r9d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142ba07e6: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v5924;

    // 0x142ba0816: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t503;
    *(uint8_t*)0x7fff001fed36 = t504;
    *(uint8_t*)0x7fff001fed35 = t505;
    *(uint8_t*)0x7fff001fed34 = t506;
    *(uint8_t*)0x7fff001fed33 = t507;
    *(uint8_t*)0x7fff001fed32 = t508;
    *(uint8_t*)0x7fff001fed31 = t509;
    *(uint64_t*)0x7fff001fed30 = v5993;

    // 0x142ba0823: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t510;
    *(uint8_t*)0x7fff001fedde = t511;
    *(uint8_t*)0x7fff001feddd = t512;
    *(uint8_t*)0x7fff001feddc = t513;
    *(uint8_t*)0x7fff001feddb = t514;
    *(uint8_t*)0x7fff001fedda = t515;
    *(uint8_t*)0x7fff001fedd9 = t516;
    *(uint64_t*)0x7fff001fedd8 = v5606;

    // 0x142ba08b4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6187;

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
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6371;

    // 0x142ba096f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6388;

    // 0x142ba09af: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6449;

    // 0x142ba09bd: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x18;
    *(uint8_t*)0x7fff001fedce = 0x71;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xcc;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0xc7;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v6473;

    // 0x142ba0a0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6577;

    // 0x142ba0a11: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v6601;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    *(bytes<0>*)<sym> = t524;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t525;

    // 0x142ba0a2b: cmp ecx, 4
    *(bytes<0>*)<sym> = t526;

    // 0x142ba0a31: add eax, edx
    *(bytes<0>*)<sym> = t527;

    // 0x142ba0a46: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t528;

    // 0x142ba0a4f: and edi, edx
    *(bytes<0>*)<sym> = t529;

    // 0x142ba0a51: add edi, esi
    *(bytes<0>*)<sym> = t530;

    // 0x142ba0b08: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v6929;

    // 0x142ba0b37: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t538;
    *(uint8_t*)0x7fff001fedde = t539;
    *(uint8_t*)0x7fff001feddd = t540;
    *(uint8_t*)0x7fff001feddc = t541;
    *(uint8_t*)0x7fff001feddb = t542;
    *(uint8_t*)0x7fff001fedda = t543;
    *(uint8_t*)0x7fff001fedd9 = t544;
    *(uint64_t*)0x7fff001fedd8 = v7011;

    // 0x142ba0c00: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba0c08: cmp rdi, r11
    *(bytes<0>*)<sym> = v7222;

    // 0x142ba0c4e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v7406;

    // 0x142ba0c70: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t552;
    *(uint8_t*)0x7fff001fed3e = t553;
    *(uint8_t*)0x7fff001fed3d = t554;
    *(uint8_t*)0x7fff001fed3c = t555;
    *(uint8_t*)0x7fff001fed3b = t556;
    *(uint8_t*)0x7fff001fed3a = t557;
    *(uint8_t*)0x7fff001fed39 = t558;
    *(uint64_t*)0x7fff001fed38 = v7460;

    // 0x142ba0ca5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0x2c;
    *(uint8_t*)0x7fff001fedb5 = 0x1;
    *(uint8_t*)0x7fff001fedb4 = 0x4d;
    *(uint8_t*)0x7fff001fedb3 = 0x9;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v7508;

    // 0x142ba0ce5: or eax, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x142ba0cfe: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t560;
    *(uint8_t*)0x7fff001fee1e = t561;
    *(uint8_t*)0x7fff001fee1d = t562;
    *(uint8_t*)0x7fff001fee1c = t563;
    *(uint8_t*)0x7fff001fee1b = t564;
    *(uint8_t*)0x7fff001fee1a = t565;
    *(uint8_t*)0x7fff001fee19 = t566;
    *(uint64_t*)0x7fff001fee18 = v7639;

    // 0x142ba0d06: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t567;
    *(uint8_t*)0x7fff001fed46 = t568;
    *(uint8_t*)0x7fff001fed45 = t569;
    *(uint8_t*)0x7fff001fed44 = t570;
    *(uint8_t*)0x7fff001fed43 = t571;
    *(uint8_t*)0x7fff001fed42 = t572;
    *(uint8_t*)0x7fff001fed41 = t573;
    *(uint64_t*)0x7fff001fed40 = v7657;

    // 0x142ba0d17: and esi, edx
    *(bytes<0>*)<sym> = t574;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t575;

    // 0x142ba0d37: or r9d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x142ba0d3c: cmp ebx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x142ba0d45: cmp r10d, esi
    *(bytes<0>*)<sym> = t576;

    // 0x142ba0d4c: add r8d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x142ba0d52: and esi, edx
    *(bytes<0>*)<sym> = t578;

    // 0x142ba0d54: sub r8d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x142ba0d57: sub r8d, r11d
    *(bytes<0>*)<sym> = t580;

    // 0x142ba0d5a: and edx, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x142ba0d75: or r13d, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x142ba0d7a: cmp r15d, esi
    *(bytes<0>*)<sym> = t583;

    // 0x142ba0d80: add eax, edi
    *(bytes<0>*)<sym> = t584;

    // 0x142ba0d85: test eax, 0xffffff
    *(bytes<0>*)<sym> = t585;

    // 0x142ba0d8e: and r15d, edi
    *(bytes<0>*)<sym> = t586;

    // 0x142ba0d91: or r15d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x142ba0d96: cmp edx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x142ba0da3: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t589;
    *(uint8_t*)0x7fff001fee46 = t590;
    *(uint8_t*)0x7fff001fee45 = t591;
    *(uint8_t*)0x7fff001fee44 = t592;
    *(uint8_t*)0x7fff001fee43 = t593;
    *(uint8_t*)0x7fff001fee42 = t594;
    *(uint8_t*)0x7fff001fee41 = t595;
    *(uint64_t*)0x7fff001fee40 = v7934;

    // 0x142ba0daa: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t596;
    *(uint8_t*)0x7fff001fee4e = t597;
    *(uint8_t*)0x7fff001fee4d = t598;
    *(uint8_t*)0x7fff001fee4c = t599;
    *(uint8_t*)0x7fff001fee4b = t600;
    *(uint8_t*)0x7fff001fee4a = t601;
    *(uint8_t*)0x7fff001fee49 = t602;
    *(uint64_t*)0x7fff001fee48 = v7947;

    // 0x142ba0db5: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t603;
    *(uint8_t*)0x7fff001fee76 = t604;
    *(uint8_t*)0x7fff001fee75 = t605;
    *(uint8_t*)0x7fff001fee74 = t606;
    *(uint8_t*)0x7fff001fee73 = t607;
    *(uint8_t*)0x7fff001fee72 = t608;
    *(uint8_t*)0x7fff001fee71 = t609;
    *(uint64_t*)0x7fff001fee70 = v7960;

    // 0x142ba0db9: mov qword ptr [rcx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t610;
    *(uint8_t*)0x7fff001fee96 = t611;
    *(uint8_t*)0x7fff001fee95 = t612;
    *(uint8_t*)0x7fff001fee94 = t613;
    *(uint8_t*)0x7fff001fee93 = t614;
    *(uint8_t*)0x7fff001fee92 = t615;
    *(uint8_t*)0x7fff001fee91 = t616;
    *(uint64_t*)0x7fff001fee90 = v7594;

    // 0x142ba0dc3: add r9d, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x142ba0dc6: neg r9d
    *(bytes<0>*)<sym> = t618;

    // 0x142ba0dcb: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t619;

    // 0x142ba0dd5: and ecx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x142ba0dd8: or ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x142ba0dda: add ecx, r13d
    *(bytes<0>*)<sym> = t622;

    // 0x142ba0ddd: add ebx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x142ba0de0: add ebx, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x142ba0de3: sub ebx, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x142ba0e88: or edi, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x142ba0e8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x142ba0e8e: adc r15d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x142ba0e94: cmp rsi, rax
    *(bytes<0>*)<sym> = v8231;

    // 0x142ba0e97: sbb r15d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x142ba0e9a: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t629;
    *(uint8_t*)0x7fff001feece = t630;
    *(uint8_t*)0x7fff001feecd = t631;
    *(uint8_t*)0x7fff001feecc = t632;
    *(uint8_t*)0x7fff001feecb = t633;
    *(uint8_t*)0x7fff001feeca = t634;
    *(uint8_t*)0x7fff001feec9 = t635;
    *(uint64_t*)0x7fff001feec8 = v8171;

    // 0x142ba0ec7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t636;
    *(uint8_t*)0x7fff001fef2e = t637;
    *(uint8_t*)0x7fff001fef2d = t638;
    *(uint8_t*)0x7fff001fef2c = t639;
    *(uint8_t*)0x7fff001fef2b = t640;
    *(uint8_t*)0x7fff001fef2a = t641;
    *(uint8_t*)0x7fff001fef29 = t642;
    *(uint64_t*)0x7fff001fef28 = v8373;

    // 0x142ba0f1f: mov esi, edx
    *(bytes<0>*)<sym> = t643;

    // 0x142ba0f66: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t644;
    *(uint8_t*)0x7fff001fef36 = t645;
    *(uint8_t*)0x7fff001fef35 = t646;
    *(uint8_t*)0x7fff001fef34 = t647;
    *(uint8_t*)0x7fff001fef33 = t648;
    *(uint8_t*)0x7fff001fef32 = t649;
    *(uint8_t*)0x7fff001fef31 = t650;
    *(uint64_t*)0x7fff001fef30 = v8536;

    // 0x142ba0f92: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t651;
    *(uint8_t*)0x7fff001fef46 = t652;
    *(uint8_t*)0x7fff001fef45 = t653;
    *(uint8_t*)0x7fff001fef44 = t654;
    *(uint8_t*)0x7fff001fef43 = t655;
    *(uint8_t*)0x7fff001fef42 = t656;
    *(uint8_t*)0x7fff001fef41 = t657;
    *(uint64_t*)0x7fff001fef40 = v8607;

    // 0x142ba0fbe: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t658;
    *(uint8_t*)0x7fff001fef96 = t659;
    *(uint8_t*)0x7fff001fef95 = t660;
    *(uint8_t*)0x7fff001fef94 = t661;
    *(uint8_t*)0x7fff001fef93 = t662;
    *(uint8_t*)0x7fff001fef92 = t663;
    *(uint8_t*)0x7fff001fef91 = t664;
    *(uint64_t*)0x7fff001fef90 = v8678;

    // 0x142ba101c: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v8779;

    // 0x142ba1024: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8771;

    // 0x142ba10ca: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v8982;

    // 0x142ba1120: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v9069;

    // 0x142ba113c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9098;

    // 0x14048c7bc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x14048c7c1;

    // 0x14048c7c9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x14048c7cd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t679;
    *(uint8_t*)0x7fff001feff6 = t680;
    *(uint8_t*)0x7fff001feff5 = t681;
    *(uint8_t*)0x7fff001feff4 = t682;
    *(uint8_t*)0x7fff001feff3 = t683;
    *(uint8_t*)0x7fff001feff2 = t684;
    *(uint8_t*)0x7fff001feff1 = t685;
    *(uint64_t*)0x7fff001feff0 = v9365;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t686;
    *(uint8_t*)0x7fff001fefee = t687;
    *(uint8_t*)0x7fff001fefed = t688;
    *(uint8_t*)0x7fff001fefec = t689;
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint64_t*)0x7fff001fefe8 = v9373;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t693;
    *(uint8_t*)0x7fff001fefe6 = t694;
    *(uint8_t*)0x7fff001fefe5 = t695;
    *(uint8_t*)0x7fff001fefe4 = t696;
    *(uint8_t*)0x7fff001fefe3 = t697;
    *(uint8_t*)0x7fff001fefe2 = t698;
    *(uint8_t*)0x7fff001fefe1 = t699;
    *(uint64_t*)0x7fff001fefe0 = v9405;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v9403;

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
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;
```
