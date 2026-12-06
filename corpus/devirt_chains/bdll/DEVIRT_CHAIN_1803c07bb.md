# Devirtualized pseudocode — chain bdll_1803c07bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c07bb` |
| seed | `0xc90e408939afb787` |
| insns_emulated | `4000` |
| expected_insns | `1499` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x34f86c756b08c9aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1435 |
| raw mem_writes | 6331 |
| stmts after lifting | 3075 |
| constant-only writes before fold | 1688 |
| constant-only writes after fold  | 1688 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 1029 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x34f86c756b08b708
   rcx = 0x7db44e529d5670c2
   rdx = 0xd13f181f35f05c38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x34f86c756b08c9ac
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2822)
    t4 = zext<?>(v2825)
    t5 = (v2833 >> 0x17)
    t6 = zext<?>(v2855)
    t7 = zext<?>(v2858)
    t8 = zext<?>(v2874)
    t9 = zext<?>(v2887)
   t10 = (v2875 << 0x17)
   t11 = (v2826 | v2895)
   t12 = (v2909 >> 0x2e)
   t13 = zext<?>(v2926)
   t14 = (v2927 << 0x2e)
   t15 = (v2902 & v2942)
   t16 = (v2944 | v2935)
   t17 = (v3027 - v2951)
   t18 = (v3039 + v3029)
   t19 = (v3231 - v3198)
   t20 = (v3729 + v2794)
   t21 = (v3917 - v3707)
   t22 = (v3925 - v3913)
   t23 = zext<?>(v5368)
   t24 = zext<?>(v5377)
   t25 = zext<?>(v5380)
   t26 = zext<?>(v5389)
   t27 = (v5419 >> 0x1c)
   t28 = concat(0x0, ((v5440 == 0) ? 0x1 : 0x0))
   t29 = concat(0x0, (((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v5461)
   t31 = zext<?>(v5470)
   t32 = zext<?>(v5479)
   t33 = (v5480 << 0x1c)
   t34 = (v5390 | v5490)
   t35 = zext<?>(v5506)
   t36 = zext<?>(v5515)
   t37 = (v5366 >> 0x38)
   t38 = concat(0x0, (((~(v5541) & ~(v5545)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5549)
   t40 = zext<?>(v5552)
   t41 = concat(extract<63:8>(v5553), ((v5566 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5541) & ~(v5545)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((v5589 == 0) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v5553), ((v5589 == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) | ((v5589 == 0) ? 0x1 : 0x0)))
   t48 = concat(0x0, (((((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) | ((v5589 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5532)))
   t49 = concat(0x0, -((((((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) | ((v5589 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5532))))
   t50 = concat(0x0, (-((((((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) | ((v5589 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5532))) + (((((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5541) & ~(v5545)) == 1) ? 0x1 : 0x0))))
   t51 = zext<?>(v5634)
   t52 = (v5635 << 0x38)
   t53 = (v5497 & v5644)
   t54 = (v5646 | v5637)
   t55 = (v5662 ^ v5660)
   t56 = (v5664 * v5660)
   t57 = (v5675 >> 0x3c)
   t58 = (v5684 >> 0x20)
   t59 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t60 = (v5702 ^ v5700)
   t61 = (v5704 * v5700)
   t62 = (v5715 >> 0x3c)
   t63 = (v5724 >> 0x20)
   t64 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
   t65 = (v5693 ^ v5671)
   t66 = (v5740 * v5660)
   t67 = (v5733 ^ v5711)
   t68 = (v5751 * v5700)
   t69 = (v5747 ^ v5758)
   t70 = (v5769 ^ v5762)
   t71 = (v5780 ^ v5778)
   t72 = (v5782 * v5778)
   t73 = (v5793 >> 0x3c)
   t74 = (v5802 >> 0x20)
   t75 = (v5804 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
   t76 = (v5811 ^ v5789)
   t77 = (v5818 * v5778)
   t78 = (v5825 ^ v5758)
   t79 = (v5836 ^ v5829)
   t80 = (v5838 | v5771)
   t81 = concat(0x0, ((v5857 == 1) ? 0x1 : 0x0))
   t82 = (v5863 ^ v5861)
   t83 = (v5865 * v5861)
   t84 = (v5876 >> 0x3c)
   t85 = (v5885 >> 0x20)
   t86 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t87 = (v5894 ^ v5872)
   t88 = (v5901 * v5861)
   t89 = (v5908 ^ v5758)
   t90 = concat(0x0, ((v5927 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5933)
   t92 = (v5288 * v5934)
   t93 = (v5952 + v4190)
   t94 = (v5956 - v5339)
   t95 = concat(extract<63:8>(v5711), 0x1)
   t96 = (v6445 ^ v6443)
   t97 = (v6447 * v6443)
   t98 = (v6458 >> 0x3c)
   t99 = (v6467 >> 0x20)
  t100 = (v6469 >> (zext<64>(extract<7:0>(v6460)) & 0x3f))
  t101 = (v6476 ^ v6454)
  t102 = (v6493 * v6443)
  t103 = (v6500 ^ v5758)
  t104 = (v6790 - v6748)
  t105 = (v6808 + v6800)
  t106 = (v7035 ^ v7033)
  t107 = (v7037 * v7033)
  t108 = (v7048 >> 0x3c)
  t109 = (v7057 >> 0x20)
  t110 = (v7059 >> (zext<64>(extract<7:0>(v7050)) & 0x3f))
  t111 = (v7066 ^ v7044)
  t112 = (v5653 ^ v7080)
  t113 = (v7082 * v7080)
  t114 = (v7093 >> 0x3c)
  t115 = (v7102 >> 0x20)
  t116 = (v7104 >> (zext<64>(extract<7:0>(v7095)) & 0x3f))
  t117 = (v7073 * v7033)
  t118 = (v7111 ^ v7089)
  t119 = (v7122 * v7080)
  t120 = (v7129 ^ v7118)
  t121 = (v7140 ^ v7133)
  t122 = (v7149 + v7142)
  t123 = zext<?>(v7176)
  t124 = zext<?>(v7179)
  t125 = (v7207 >> 0x1c)
  t126 = concat(0x0, (((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7233)
  t128 = zext<?>(v7242)
  t129 = zext<?>(v7251)
  t130 = (v7243 << 0x1c)
  t131 = (v7180 | v7259)
  t132 = (v7151 >> 0x38)
  t133 = concat(0x600, (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v7234), ((v7312 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, (((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, ((((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7289)))
  t138 = (v7340 & v7338)
  t139 = zext<?>(v7350)
  t140 = (v7351 << 0x38)
  t141 = (v7342 | v7353)
  t142 = (v7369 ^ v7367)
  t143 = (v7371 * v7367)
  t144 = (v7382 >> 0x3c)
  t145 = (v7391 >> 0x20)
  t146 = (v7393 >> (zext<64>(extract<7:0>(v7384)) & 0x3f))
  t147 = (v7400 ^ v7378)
  t148 = (v7407 * v7367)
  t149 = (v7420 ^ v7418)
  t150 = (v7422 * v7418)
  t151 = (v7433 >> 0x3c)
  t152 = (v7442 >> 0x20)
  t153 = (v7444 >> (zext<64>(extract<7:0>(v7435)) & 0x3f))
  t154 = (v7451 ^ v7429)
  t155 = (v7458 * v7418)
  t156 = (v7465 ^ v7414)
  t157 = concat(0x0, ((v7491 == 1) ? 0x1 : 0x0))
  t158 = (v7497 ^ v7495)
  t159 = (v7499 * v7495)
  t160 = (v7510 >> 0x3c)
  t161 = (v7519 >> 0x20)
  t162 = (v7521 >> (zext<64>(extract<7:0>(v7512)) & 0x3f))
  t163 = (v7528 ^ v7506)
  t164 = (v7535 * v7495)
  t165 = (v7542 ^ v7414)
  t166 = concat(0x0, ((v7575 == 1) ? 0x1 : 0x0))
  t167 = (v7581 ^ v7579)
  t168 = (v7594 * v7579)
  t169 = (v7605 >> 0x3c)
  t170 = (v7614 >> 0x20)
  t171 = (v7616 >> (zext<64>(extract<7:0>(v7607)) & 0x3f))
  t172 = (v7623 ^ v7601)
  t173 = (v7630 * v7579)
  t174 = (v7637 ^ v7414)
  t175 = concat(0x0, ((v7656 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7662)
  t177 = (v7711 ^ v7709)
  t178 = (v7713 * v7709)
  t179 = (v7724 >> 0x3c)
  t180 = (v7733 >> 0x20)
  t181 = (v7735 >> (zext<64>(extract<7:0>(v7726)) & 0x3f))
  t182 = (v7742 ^ v7720)
  t183 = (v7749 * v7709)
  t184 = (v7756 ^ v7414)
  t185 = (v7784 + v7769)
  t186 = (v7808 + v7800)
  t187 = zext<?>(v8570)
  t188 = zext<?>(v8575)
  t189 = zext<?>(v8583)
  t190 = zext<?>(v8592)
  t191 = zext<?>(v8599)
  t192 = (v8608 >> 0x16)
  t193 = (v8617 >> 0x16)
  t194 = zext<?>(v8626)
  t195 = zext<?>(v8634)
  t196 = zext<?>(v8639)
  t197 = zext<?>(v8647)
  t198 = zext<?>(v8655)
  t199 = (v8663 >> 0x17)
  t200 = (v8674 >> 0x17)
  t201 = zext<?>(v8683)
  t202 = zext<?>(v8686)
  t203 = concat(0x0, (((~(v8705) & ~(v8709)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((~(v8722) & ~(v8726)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8730)
  t206 = zext<?>(v8741)
  t207 = zext<?>(v8750)
  t208 = (v8751 << 0x17)
  t209 = (v8656 | v8761)
  t210 = (v8775 >> 0x2d)
  t211 = (v8784 >> 0x2d)
  t212 = zext<?>(v8793)
  t213 = zext<?>(v8801)
  t214 = zext<?>(v8809)
  t215 = (v8817 >> 0x2e)
  t216 = (v8826 >> 0x2e)
  t217 = concat(0x0, (((~(v8844) & ~(v8848)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8852)
  t219 = concat(0x0, ((v8873 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8877)
  t221 = zext<?>(v8885)
  t222 = concat(0x0, (((~(v8902) & ~(v8906)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v8910)
  t224 = zext<?>(v8919)
  t225 = concat(0x0, ((v8940 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v8944)
  t227 = zext<?>(v8952)
  t228 = zext<?>(v8960)
  t229 = zext<?>(v8969)
  t230 = zext<?>(v8978)
  t231 = zext<?>(v8987)
  t232 = (v8988 << 0x2e)
  t233 = (v8768 & v9003)
  t234 = (v9005 | v8996)
  t235 = (v9019 - v9012)
  t236 = (v9068 + v9012)
  t237 = (v9080 - v9072)
  t238 = -(v9072)
  t239 = (v9112 - v9072)
  t240 = (v9361 - v9331)
  t241 = (v9363 - v9414)
  t242 = (v9447 - v9432)
  t243 = (v9455 - v9410)
  t244 = (v9471 + v9463)
  t245 = (v9507 - v9377)
  t246 = (v9509 - v9432)
  t247 = (v9517 - v9422)
  t248 = (v9633 * v9635)
  t249 = (v9643 * v9635)
  t250 = (v9659 * v9661)
  t251 = (v9661 + v9651)
  t252 = (v9663 + v9651)
  t253 = -(v9702)
  t254 = (v9641 - v9740)
  t255 = (v9861 + v3314)
  t256 = (v9645 - v9740)
  t257 = (v10075 - v10020)
  t258 = (v9686 - v10020)
  t259 = (v10102 - v10087)
  t260 = (v10151 - v9863)
  t261 = (v10187 - v10189)
  t262 = (v10199 + v10189)
  t263 = (v10419 + v10087)
  t264 = (v10435 + v10427)
  t265 = (v10549 + v10551)
  t266 = (v10580 + v10551)
  t267 = (v10582 + v7769)
  t268 = (v10877 * v10875)
  t269 = (v10883 >> 0x20)
  t270 = (v10892 >> 0x3c)
  t271 = (v10885 >> (zext<64>(extract<7:0>(v10894)) & 0x3f))
  t272 = (v10901 ^ v10879)
  t273 = (v10908 * v10875)
  t274 = (v10915 ^ v10717)
  t275 = (v10943 * v10919)
  t276 = (v10949 ^ v10717)
  t277 = (v10951 ^ v10945)
  t278 = (v10965 * v10919)
  t279 = (v10971 ^ v10967)
  t280 = (v10919 * v10873)
  t281 = (v11010 - v11006)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2054)
  t325 = extract<55:48>(v2054)
  t326 = extract<47:40>(v2054)
  t327 = extract<39:32>(v2054)
  t328 = extract<31:24>(v2054)
  t329 = extract<23:16>(v2054)
  t330 = extract<15:8>(v2054)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2247)
  t339 = extract<55:48>(v2247)
  t340 = extract<47:40>(v2247)
  t341 = extract<39:32>(v2247)
  t342 = extract<31:24>(v2247)
  t343 = extract<23:16>(v2247)
  t344 = extract<15:8>(v2247)
  t345 = extract<63:56>(v2058)
  t346 = extract<55:48>(v2058)
  t347 = extract<47:40>(v2058)
  t348 = extract<39:32>(v2058)
  t349 = extract<31:24>(v2058)
  t350 = extract<23:16>(v2058)
  t351 = extract<15:8>(v2058)
  t352 = extract<63:56>(v2053)
  t353 = extract<55:48>(v2053)
  t354 = extract<47:40>(v2053)
  t355 = extract<39:32>(v2053)
  t356 = extract<31:24>(v2053)
  t357 = extract<23:16>(v2053)
  t358 = extract<15:8>(v2053)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2794)
  t367 = extract<55:48>(v2794)
  t368 = extract<47:40>(v2794)
  t369 = extract<39:32>(v2794)
  t370 = extract<31:24>(v2794)
  t371 = extract<23:16>(v2794)
  t372 = extract<15:8>(v2794)
  t373 = extract<31:0>(v2792)
  t374 = (v2811 & 0x7fffff)
  t375 = extract<31:0>((0x10 + v2792))
  t376 = (v2822 & 0x7fffff)
  t377 = extract<63:56>(v2792)
  t378 = extract<55:48>(v2792)
  t379 = extract<47:40>(v2792)
  t380 = extract<39:32>(v2792)
  t381 = extract<31:24>(v2792)
  t382 = extract<23:16>(v2792)
  t383 = extract<15:8>(v2792)
  t384 = extract<31:0>(v2848)
  t385 = (v2855 & 0x7fffff)
  t386 = (v2825 - v2814)
  t387 = (extract<31:0>(v2848) + zext<?>(v2868))
  t388 = (v2874 & 0x7fffff)
  t389 = (v2887 - v2858)
  t390 = (extract<31:0>(v2911) + zext<?>(v2920))
  t391 = extract<63:56>(v3231)
  t392 = extract<55:48>(v3231)
  t393 = extract<47:40>(v3231)
  t394 = extract<39:32>(v3231)
  t395 = extract<31:24>(v3231)
  t396 = extract<23:16>(v3231)
  t397 = extract<15:8>(v3231)
  t398 = extract<63:56>(v3327)
  t399 = extract<55:48>(v3327)
  t400 = extract<47:40>(v3327)
  t401 = extract<39:32>(v3327)
  t402 = extract<31:24>(v3327)
  t403 = extract<23:16>(v3327)
  t404 = extract<15:8>(v3327)
  t405 = extract<63:56>(v3353)
  t406 = extract<55:48>(v3353)
  t407 = extract<47:40>(v3353)
  t408 = extract<39:32>(v3353)
  t409 = extract<31:24>(v3353)
  t410 = extract<23:16>(v3353)
  t411 = extract<15:8>(v3353)
  t412 = extract<63:56>(v3366)
  t413 = extract<55:48>(v3366)
  t414 = extract<47:40>(v3366)
  t415 = extract<39:32>(v3366)
  t416 = extract<31:24>(v3366)
  t417 = extract<23:16>(v3366)
  t418 = extract<15:8>(v3366)
  t419 = extract<63:56>(v3379)
  t420 = extract<55:48>(v3379)
  t421 = extract<47:40>(v3379)
  t422 = extract<39:32>(v3379)
  t423 = extract<31:24>(v3379)
  t424 = extract<23:16>(v3379)
  t425 = extract<15:8>(v3379)
  t426 = extract<63:56>(v3392)
  t427 = extract<55:48>(v3392)
  t428 = extract<47:40>(v3392)
  t429 = extract<39:32>(v3392)
  t430 = extract<31:24>(v3392)
  t431 = extract<23:16>(v3392)
  t432 = extract<15:8>(v3392)
  t433 = extract<63:56>(v3407)
  t434 = extract<55:48>(v3407)
  t435 = extract<47:40>(v3407)
  t436 = extract<39:32>(v3407)
  t437 = extract<31:24>(v3407)
  t438 = extract<23:16>(v3407)
  t439 = extract<15:8>(v3407)
  t440 = extract<63:56>(v3420)
  t441 = extract<55:48>(v3420)
  t442 = extract<47:40>(v3420)
  t443 = extract<39:32>(v3420)
  t444 = extract<31:24>(v3420)
  t445 = extract<23:16>(v3420)
  t446 = extract<15:8>(v3420)
  t447 = extract<63:56>(v3446)
  t448 = extract<55:48>(v3446)
  t449 = extract<47:40>(v3446)
  t450 = extract<39:32>(v3446)
  t451 = extract<31:24>(v3446)
  t452 = extract<23:16>(v3446)
  t453 = extract<15:8>(v3446)
  t454 = extract<63:56>(v3848)
  t455 = extract<55:48>(v3848)
  t456 = extract<47:40>(v3848)
  t457 = extract<39:32>(v3848)
  t458 = extract<31:24>(v3848)
  t459 = extract<23:16>(v3848)
  t460 = extract<15:8>(v3848)
  t461 = -(extract<31:0>(v5366))
  t462 = extract<31:0>(v5366)
  t463 = -(v5377)
  t464 = (v5368 & 0xfffffff)
  t465 = (v5380 & 0xfffffff)
  t466 = -(v5389)
  t467 = (extract<31:0>(v5421) + extract<31:0>(v5442))
  t468 = -(v5461)
  t469 = (v5470 + extract<31:0>(v5459))
  t470 = (v5479 & 0xfffffff)
  t471 = -(v5515)
  t472 = extract<31:0>(v5459)
  t473 = (v5549 - v5461)
  t474 = (v5552 & 0xfffffff)
  t475 = (v5506 & 0xfffffff)
  t476 = (-((((((v5440 == 0) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) | ((v5589 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5532))) + (((((~(v5453) & ~(v5457)) == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)) | (((~(v5541) & ~(v5545)) == 1) ? 0x1 : 0x0)))
  t477 = zext<?>(v5633)
  t478 = (v5912 - v5919)
  t479 = (extract<31:0>(v5931) & extract<31:0>(v5859))
  t480 = extract<63:56>(v5934)
  t481 = extract<55:48>(v5934)
  t482 = extract<47:40>(v5934)
  t483 = extract<39:32>(v5934)
  t484 = extract<31:24>(v5933)
  t485 = extract<23:16>(v5933)
  t486 = extract<15:8>(v5933)
  t487 = extract<63:56>(v6504)
  t488 = extract<55:48>(v6504)
  t489 = extract<47:40>(v6504)
  t490 = extract<39:32>(v6504)
  t491 = extract<31:24>(v6504)
  t492 = extract<23:16>(v6504)
  t493 = extract<15:8>(v6504)
  t494 = extract<31:0>((v7151 + v7163))
  t495 = (v7176 & 0xfffffff)
  t496 = (0x400 - v7179)
  t497 = (extract<31:0>(v7209) + extract<31:0>(v7231))
  t498 = (0x60000 + v7233)
  t499 = (0xfffffff & v7242)
  t500 = (0x60000 - v7251)
  t501 = (v7233 & 0xfffffff)
  t502 = ((((((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7289))
  t503 = zext<?>(v7349)
  t504 = (v7469 - v7476)
  t505 = (v7553 - v7560)
  t506 = extract<63:56>(v7360)
  t507 = extract<55:48>(v7360)
  t508 = extract<47:40>(v7360)
  t509 = extract<39:32>(v7360)
  t510 = extract<31:24>(v7360)
  t511 = extract<23:16>(v7360)
  t512 = extract<15:8>(v7360)
  t513 = (v7641 - v7648)
  t514 = (extract<31:0>(v7660) & extract<31:0>(v7577))
  t515 = extract<63:56>(v7769)
  t516 = extract<55:48>(v7769)
  t517 = extract<47:40>(v7769)
  t518 = extract<39:32>(v7769)
  t519 = extract<31:24>(v7769)
  t520 = extract<23:16>(v7769)
  t521 = extract<15:8>(v7769)
  t522 = extract<63:56>(v8549)
  t523 = extract<55:48>(v8549)
  t524 = extract<47:40>(v8549)
  t525 = extract<39:32>(v8549)
  t526 = extract<31:24>(v8549)
  t527 = extract<23:16>(v8549)
  t528 = extract<15:8>(v8549)
  t529 = extract<31:0>(v8568)
  t530 = (v8570 & extract<31:0>(v8573))
  t531 = (v8575 + v8575)
  t532 = extract<31:0>((v8568 + v8573))
  t533 = (v8592 - v8583)
  t534 = (extract<31:0>(v8619) & extract<31:0>(v8610))
  t535 = extract<31:0>(v8573)
  t536 = (v8634 & 0x7fffff)
  t537 = (v8592 & 0x7fffff)
  t538 = (v8599 & 0x7fffff)
  t539 = extract<31:0>((v8667 + v8676))
  t540 = (extract<31:0>(v8676) & 0x7fffff)
  t541 = (v8639 - v8647)
  t542 = (v8655 - v8647)
  t543 = (v8683 + extract<31:0>(v8711))
  t544 = (v8730 - v8626)
  t545 = (v8741 - extract<31:0>(v8728))
  t546 = (extract<31:0>(v8786) & extract<31:0>(v8777))
  t547 = (v8730 & 0x7fffff)
  t548 = (v8750 & 0x7fffff)
  t549 = (v8686 - v8801)
  t550 = (extract<31:0>(v8667) + extract<31:0>(v8711))
  t551 = (v8852 & 0x7fffff)
  t552 = (extract<31:0>(v8875) & extract<31:0>(v8711))
  t553 = (v8877 | extract<31:0>(v8850))
  t554 = (v8809 - v8801)
  t555 = (v8626 + extract<31:0>(v8728))
  t556 = -(v8910)
  t557 = (v8919 & 0x7fffff)
  t558 = (extract<31:0>(v8942) & extract<31:0>(v8728))
  t559 = (v8944 | extract<31:0>(v8908))
  t560 = (v8952 + v8793)
  t561 = (extract<31:0>(v8828) + extract<31:0>(v8819))
  t562 = (v8969 + v8885)
  t563 = (v8978 - v8960)
  t564 = extract<63:56>(v9012)
  t565 = extract<55:48>(v9012)
  t566 = extract<47:40>(v9012)
  t567 = extract<39:32>(v9012)
  t568 = extract<31:24>(v9012)
  t569 = extract<23:16>(v9012)
  t570 = extract<15:8>(v9012)
  t571 = extract<63:56>(v9283)
  t572 = extract<55:48>(v9283)
  t573 = extract<47:40>(v9283)
  t574 = extract<39:32>(v9283)
  t575 = extract<31:24>(v9283)
  t576 = extract<23:16>(v9283)
  t577 = extract<15:8>(v9283)
  t578 = extract<63:56>(v9194)
  t579 = extract<55:48>(v9194)
  t580 = extract<47:40>(v9194)
  t581 = extract<39:32>(v9194)
  t582 = extract<31:24>(v9194)
  t583 = extract<23:16>(v9194)
  t584 = extract<15:8>(v9194)
  t585 = extract<63:56>(v9598)
  t586 = extract<55:48>(v9598)
  t587 = extract<47:40>(v9598)
  t588 = extract<39:32>(v9598)
  t589 = extract<31:24>(v9598)
  t590 = extract<23:16>(v9598)
  t591 = extract<15:8>(v9598)
  t592 = extract<63:56>(v9667)
  t593 = extract<55:48>(v9667)
  t594 = extract<47:40>(v9667)
  t595 = extract<39:32>(v9667)
  t596 = extract<31:24>(v9667)
  t597 = extract<23:16>(v9667)
  t598 = extract<15:8>(v9667)
  t599 = extract<63:56>(v9863)
  t600 = extract<55:48>(v9863)
  t601 = extract<47:40>(v9863)
  t602 = extract<39:32>(v9863)
  t603 = extract<31:24>(v9863)
  t604 = extract<23:16>(v9863)
  t605 = extract<15:8>(v9863)
  t606 = extract<63:56>(v9921)
  t607 = extract<55:48>(v9921)
  t608 = extract<47:40>(v9921)
  t609 = extract<39:32>(v9921)
  t610 = extract<31:24>(v9921)
  t611 = extract<23:16>(v9921)
  t612 = extract<15:8>(v9921)
  t613 = extract<63:56>(v10087)
  t614 = extract<55:48>(v10087)
  t615 = extract<47:40>(v10087)
  t616 = extract<39:32>(v10087)
  t617 = extract<31:24>(v10087)
  t618 = extract<23:16>(v10087)
  t619 = extract<15:8>(v10087)
  t620 = extract<63:56>(v10203)
  t621 = extract<55:48>(v10203)
  t622 = extract<47:40>(v10203)
  t623 = extract<39:32>(v10203)
  t624 = extract<31:24>(v10203)
  t625 = extract<23:16>(v10203)
  t626 = extract<15:8>(v10203)
  t627 = extract<63:56>(v10445)
  t628 = extract<55:48>(v10445)
  t629 = extract<47:40>(v10445)
  t630 = extract<39:32>(v10445)
  t631 = extract<31:24>(v10445)
  t632 = extract<23:16>(v10445)
  t633 = extract<15:8>(v10445)
  t634 = extract<63:56>(v10474)
  t635 = extract<55:48>(v10474)
  t636 = extract<47:40>(v10474)
  t637 = extract<39:32>(v10474)
  t638 = extract<31:24>(v10474)
  t639 = extract<23:16>(v10474)
  t640 = extract<15:8>(v10474)
  t641 = extract<63:56>(v10509)
  t642 = extract<55:48>(v10509)
  t643 = extract<47:40>(v10509)
  t644 = extract<39:32>(v10509)
  t645 = extract<31:24>(v10509)
  t646 = extract<23:16>(v10509)
  t647 = extract<15:8>(v10509)
  t648 = extract<63:56>(v10561)
  t649 = extract<55:48>(v10561)
  t650 = extract<47:40>(v10561)
  t651 = extract<39:32>(v10561)
  t652 = extract<31:24>(v10561)
  t653 = extract<23:16>(v10561)
  t654 = extract<15:8>(v10561)
  t655 = extract<63:56>(v10590)
  t656 = extract<55:48>(v10590)
  t657 = extract<47:40>(v10590)
  t658 = extract<39:32>(v10590)
  t659 = extract<31:24>(v10590)
  t660 = extract<23:16>(v10590)
  t661 = extract<15:8>(v10590)
  t662 = extract<63:56>(v10723)
  t663 = extract<55:48>(v10723)
  t664 = extract<47:40>(v10723)
  t665 = extract<39:32>(v10723)
  t666 = extract<31:24>(v10723)
  t667 = extract<23:16>(v10723)
  t668 = extract<15:8>(v10723)
  t669 = extract<63:56>(v10727)
  t670 = extract<55:48>(v10727)
  t671 = extract<47:40>(v10727)
  t672 = extract<39:32>(v10727)
  t673 = extract<31:24>(v10727)
  t674 = extract<23:16>(v10727)
  t675 = extract<15:8>(v10727)
  t676 = extract<63:56>(v10747)
  t677 = extract<55:48>(v10747)
  t678 = extract<47:40>(v10747)
  t679 = extract<39:32>(v10747)
  t680 = extract<31:24>(v10747)
  t681 = extract<23:16>(v10747)
  t682 = extract<15:8>(v10747)
  t683 = extract<63:56>(v10743)
  t684 = extract<55:48>(v10743)
  t685 = extract<47:40>(v10743)
  t686 = extract<39:32>(v10743)
  t687 = extract<31:24>(v10743)
  t688 = extract<23:16>(v10743)
  t689 = extract<15:8>(v10743)
  t690 = extract<63:56>(v10701)
  t691 = extract<55:48>(v10701)
  t692 = extract<47:40>(v10701)
  t693 = extract<39:32>(v10701)
  t694 = extract<31:24>(v10701)
  t695 = extract<23:16>(v10701)
  t696 = extract<15:8>(v10701)
  t697 = extract<63:56>(v10735)
  t698 = extract<55:48>(v10735)
  t699 = extract<47:40>(v10735)
  t700 = extract<39:32>(v10735)
  t701 = extract<31:24>(v10735)
  t702 = extract<23:16>(v10735)
  t703 = extract<15:8>(v10735)
  t704 = extract<7:0>(v11012)
  t705 = (0x2 * extract<7:0>(v11012))
  t706 = (0x3 * extract<7:0>(v11012))
  t707 = (0x4 * extract<7:0>(v11012))
  t708 = (0x5 * extract<7:0>(v11012))
  t709 = (0x6 * extract<7:0>(v11012))
  t710 = (0x7 * extract<7:0>(v11012))
  t711 = (0x8 * extract<7:0>(v11012))
  t712 = (0x9 * extract<7:0>(v11012))
  t713 = (0xa * extract<7:0>(v11012))
  t714 = (0xb * extract<7:0>(v11012))
  t715 = (0xc * extract<7:0>(v11012))
  t716 = (0xd * extract<7:0>(v11012))
  t717 = (0xe * extract<7:0>(v11012))
  t718 = (0xf * extract<7:0>(v11012))
  t719 = (0x10 * extract<7:0>(v11012))
  t720 = (0x11 * extract<7:0>(v11012))
  t721 = (0x12 * extract<7:0>(v11012))
  t722 = (0x13 * extract<7:0>(v11012))
  t723 = (0x14 * extract<7:0>(v11012))
  t724 = (0x15 * extract<7:0>(v11012))
  t725 = (0x16 * extract<7:0>(v11012))
  t726 = (0x17 * extract<7:0>(v11012))
  t727 = (0x18 * extract<7:0>(v11012))
  t728 = (0x19 * extract<7:0>(v11012))
  t729 = (0x1a * extract<7:0>(v11012))
  t730 = (0x1b * extract<7:0>(v11012))
  t731 = (0x1c * extract<7:0>(v11012))
  t732 = (0x1d * extract<7:0>(v11012))
  t733 = (0x1e * extract<7:0>(v11012))
  t734 = (0x1f * extract<7:0>(v11012))
  t735 = (0x20 * extract<7:0>(v11012))
  t736 = (0x21 * extract<7:0>(v11012))
  t737 = (0x22 * extract<7:0>(v11012))
  t738 = (0x23 * extract<7:0>(v11012))
  t739 = (0x24 * extract<7:0>(v11012))
  t740 = (0x25 * extract<7:0>(v11012))
  t741 = (0x26 * extract<7:0>(v11012))
  t742 = (0x27 * extract<7:0>(v11012))
  t743 = (0x28 * extract<7:0>(v11012))
  t744 = (0x29 * extract<7:0>(v11012))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18173e620: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181711eab: mov rbp, rsp
    rbp = v2770;

    // 0x181711eb5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x181711eba: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x181711ec9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x181711ed7: mov eax, esi
    rax = t1;

    // 0x181711ed9: and eax, r11d
    rax = t2;

    // 0x181711edc: lea ecx, [rsi + 0x10]
    rcx = t3;

    // 0x181711edf: and ecx, r11d
    rcx = t4;

    // 0x181711ee2: mov rdx, rsi
    rdx = v2792;

    // 0x181711ee5: mov r10, rsi
    r10 = v2792;

    // 0x181711eef: shr rdx, 0x17
    rdx = t5;

    // 0x181711ef3: mov esi, edx
    rsi = t6;

    // 0x181711ef5: and esi, r11d
    rsi = t7;

    // 0x181711efa: adc edx, 0
    rdx = t8;

    // 0x181711efd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181711f05: mov eax, edx
    rax = t8;

    // 0x181711f07: and eax, r11d
    rax = t9;

    // 0x181711f0a: shl rdx, 0x17
    rdx = t10;

    // 0x181711f0e: or rcx, rdx
    rcx = t11;

    // 0x181711f11: mov rdx, r10
    rdx = v2835;

    // 0x181711f14: shr rdx, 0x2e
    rdx = t12;

    // 0x181711f1a: adc edx, 0
    rdx = t13;

    // 0x181711f1d: shl rdx, 0x2e
    rdx = t14;

    // 0x181711f2b: and rcx, rax
    rcx = t15;

    // 0x181711f2e: or rcx, rdx
    rcx = t16;

    // 0x181711f6f: mov rsi, r9
    rsi = v2794;

    // 0x181711f72: sub rsi, rcx
    rsi = t17;

    // 0x181711f82: add rdx, rsi
    rdx = t18;

    // 0x181711f8f: mov rsi, rdi
    rsi = v2807;

    // 0x181711f9e: mov r8, rdi
    r8 = v2807;

    // 0x181711fa1: mov r14, rdi
    r14 = v2807;

    // 0x181711fbb: mov r9, rdi
    r9 = v3118;

    // 0x181711fc2: or rax, r9
    rax = v3074;

    // 0x181711fc5: mov r10, r14
    r10 = v3083;

    // 0x181712002: add rax, rdi
    rax = v3200;

    // 0x18171200d: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x18171201c: sub r9, r15
    r9 = t19;

    // 0x18171203c: or rdi, r8
    rdi = v3260;

    // 0x181712045: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181712050: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181712059: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181712065: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181712071: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181712080: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18171208f: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18171209e: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1817120a6: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1817120b5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1817120d0: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1817120ff: add rdi, rcx
    rdi = v3487;

    // 0x18171210c: mov r10, r13
    r10 = v3459;

    // 0x18171210f: xor r10, r8
    r10 = v3503;

    // 0x181712116: mov rcx, r10
    rcx = v3514;

    // 0x18171211d: mov rdx, r10
    rdx = v3514;

    // 0x181712134: mov r11, r13
    r11 = v3459;

    // 0x181712137: xor r11, r10
    r11 = v3550;

    // 0x18171213e: mov rcx, r11
    rcx = v3561;

    // 0x181712145: mov rsi, r11
    rsi = v3561;

    // 0x181712167: mov r10, r13
    r10 = v3459;

    // 0x18171216a: xor r10, r8
    r10 = v3612;

    // 0x181712171: mov rcx, r10
    rcx = v3623;

    // 0x181712178: mov r11, r10
    r11 = v3623;

    // 0x1817121aa: mov r15, qword ptr [rbp - 0x10]
    r15 = v3016;

    // 0x1817121ca: mov r8, rbx
    r8 = v3405;

    // 0x1817121e6: or r14, rcx
    r14 = v3654;

    // 0x1817121f8: mov rax, qword ptr [rbp - 0xf0]
    rax = v3083;

    // 0x181712210: mov r9, r13
    r9 = v3459;

    // 0x181712213: xor r9, rax
    r9 = v3808;

    // 0x18171221a: mov rcx, r9
    rcx = v3819;

    // 0x181712221: mov r14, r9
    r14 = v3819;

    // 0x18171222b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3231;

    // 0x181712262: imul r11, rax
    r11 = v3747;

    // 0x181712266: add r10, qword ptr [rbp - 0x98]
    r10 = t20;

    // 0x18171226d: sub r10, rdx
    r10 = t21;

    // 0x181712270: sub r10, r11
    r10 = t22;

    // 0x18171227d: add rdx, r10
    rdx = v3949;

    // 0x18171228e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3459;

    // 0x1817122ad: mov rdi, rsi
    rdi = v3973;

    // 0x1817122b0: mov r9, rsi
    r9 = v3973;

    // 0x1817122b9: mov rbx, rdi
    rbx = v4010;

    // 0x1817122d3: mov rdi, rsi
    rdi = v4056;

    // 0x1817122dd: mov r10, r9
    r10 = v4008;

    // 0x1817122e0: mov r14, r9
    r14 = v4008;

    // 0x181712332: mov rax, rdx
    rax = v3971;

    // 0x181712343: mov rax, rdx
    rax = v3971;

    // 0x18171234c: mov rcx, rax
    rcx = v4252;

    // 0x1817123a6: mov rdx, rbx
    rdx = v4019;

    // 0x1817123c9: mov rbx, rdx
    rbx = v4402;

    // 0x181712416: mov r13, qword ptr [rbp - 0x20]
    r13 = v4222;

    // 0x181712425: mov rax, qword ptr [rbp - 0x48]
    rax = v3459;

    // 0x18171242d: mov r12, qword ptr [rbp - 0x68]
    r12 = v3971;

    // 0x181712466: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4252;

    // 0x18171246f: mov r11, rdi
    r11 = v4715;

    // 0x1817124c2: mov rax, r13
    rax = v4603;

    // 0x1817124e9: mov rax, qword ptr [rbp - 0x18]
    rax = v4404;

    // 0x1817124f1: or r8, rax
    r8 = v4946;

    // 0x181712508: or r8, r9
    r8 = v4968;

    // 0x181712515: mov rsi, r8
    rsi = v4984;

    // 0x181712518: xor rsi, rax
    rsi = v4991;

    // 0x18171251f: mov rcx, rsi
    rcx = v5002;

    // 0x181712526: mov rdx, rsi
    rdx = v5002;

    // 0x18171253d: mov r9, r8
    r9 = v4984;

    // 0x181712540: xor r9, rdi
    r9 = v5038;

    // 0x181712547: mov rcx, r9
    rcx = v5049;

    // 0x18171254e: mov rsi, r9
    rsi = v5049;

    // 0x181712570: mov rdi, r8
    rdi = v4984;

    // 0x181712573: xor rdi, rax
    rdi = v5100;

    // 0x18171257a: mov rcx, rdi
    rcx = v5111;

    // 0x181712581: mov r9, rdi
    r9 = v5111;

    // 0x1817125bc: xor r8, rsi
    r8 = v5183;

    // 0x1817125c3: mov rcx, r8
    rcx = v5192;

    // 0x1817125ca: mov rdi, r8
    rdi = v5192;

    // 0x1817125f1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3405;

    // 0x181712634: or r10, qword ptr [rbp - 0x30]
    r10 = v5319;

    // 0x181712638: imul r10, qword ptr [rbp - 0x28]
    r10 = v4190;

    // 0x18171263d: mov r15, qword ptr [rbp - 8]
    r15 = v4170;

    // 0x181712644: mov rcx, r12
    rcx = v4637;

    // 0x181712650: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3446;

    // 0x181712657: sub r12d, r8d
    r12 = t23;

    // 0x18171265a: mov edx, r8d
    rdx = t24;

    // 0x18171265d: neg edx
    rdx = t25;

    // 0x18171265f: and r12d, edi
    r12 = t26;

    // 0x181712662: mov rax, rcx
    rax = v5353;

    // 0x181712665: mov r14, rcx
    r14 = v5353;

    // 0x181712676: mov rdi, r8
    rdi = v5366;

    // 0x181712679: shr rdi, 0x1c
    rdi = t27;

    // 0x181712685: setne cl
    rcx = t28;

    // 0x18171268d: seta dl
    rdx = t29;

    // 0x181712690: add edi, ecx
    rdi = t30;

    // 0x181712692: sub eax, edi
    rax = t31;

    // 0x181712694: add eax, edx
    rax = t32;

    // 0x181712696: mov esi, eax
    rsi = t32;

    // 0x181712698: shl rax, 0x1c
    rax = t33;

    // 0x18171269c: or r12, rax
    r12 = t34;

    // 0x18171269f: mov r11d, edi
    r11 = t30;

    // 0x1817126a2: neg r11d
    r11 = t35;

    // 0x1817126a5: and esi, r13d
    rsi = t36;

    // 0x1817126a8: mov rax, r14
    rax = v5399;

    // 0x1817126af: shr r8, 0x38
    r8 = t37;

    // 0x1817126b5: seta bl
    rbx = t38;

    // 0x1817126b8: mov esi, edx
    rsi = t39;

    // 0x1817126ba: sub esi, edi
    rsi = t40;

    // 0x1817126c2: sete sil
    rsi = t41;

    // 0x1817126c6: and dl, sil
    rdx = t42;

    // 0x1817126c9: or dl, bl
    rdx = t43;

    // 0x1817126d2: setne bl
    rbx = t44;

    // 0x1817126d5: sete sil
    rsi = t45;

    // 0x1817126d9: and cl, sil
    rcx = t46;

    // 0x1817126dc: or cl, bl
    rcx = t47;

    // 0x1817126de: add cl, r8b
    rcx = t48;

    // 0x1817126e1: sub al, cl
    rax = t49;

    // 0x1817126e3: add al, dl
    rax = t50;

    // 0x1817126e5: movzx eax, al
    rax = t51;

    // 0x1817126e8: shl rax, 0x38
    rax = t52;

    // 0x1817126f6: and r12, rcx
    r12 = t53;

    // 0x1817126f9: or r12, rax
    r12 = t54;

    // 0x181712706: mov rsi, r12
    rsi = v5653;

    // 0x181712709: xor rsi, rdx
    rsi = t55;

    // 0x18171270c: imul rsi, rdx
    rsi = t56;

    // 0x181712710: mov rcx, rsi
    rcx = v5671;

    // 0x181712713: shr rcx, 0x3c
    rcx = t57;

    // 0x181712717: mov rax, rsi
    rax = v5671;

    // 0x18171271a: shr rax, 0x20
    rax = t58;

    // 0x18171271e: shr rax, cl
    rax = t59;

    // 0x18171272b: mov rbx, r12
    rbx = v5653;

    // 0x18171272e: xor rbx, r11
    rbx = t60;

    // 0x181712731: imul rbx, r11
    rbx = t61;

    // 0x181712735: mov rcx, rbx
    rcx = v5711;

    // 0x181712738: shr rcx, 0x3c
    rcx = t62;

    // 0x18171273c: mov rdi, rbx
    rdi = v5711;

    // 0x18171273f: shr rdi, 0x20
    rdi = t63;

    // 0x181712743: shr rdi, cl
    rdi = t64;

    // 0x181712746: xor rax, rsi
    rax = t65;

    // 0x181712749: imul rax, rdx
    rax = t66;

    // 0x18171274d: xor rdi, rbx
    rdi = t67;

    // 0x181712750: imul rdi, r11
    rdi = t68;

    // 0x181712754: xor rax, rdi
    rax = t69;

    // 0x181712761: xor rdx, rax
    rdx = t70;

    // 0x18171276e: mov rsi, r12
    rsi = v5653;

    // 0x181712771: xor rsi, rax
    rsi = t71;

    // 0x181712774: imul rsi, rax
    rsi = t72;

    // 0x181712778: mov rcx, rsi
    rcx = v5789;

    // 0x18171277b: shr rcx, 0x3c
    rcx = t73;

    // 0x18171277f: mov r11, rsi
    r11 = v5789;

    // 0x181712782: shr r11, 0x20
    r11 = t74;

    // 0x181712786: shr r11, cl
    r11 = t75;

    // 0x181712789: xor r11, rsi
    r11 = t76;

    // 0x18171278c: imul r11, rax
    r11 = t77;

    // 0x181712790: xor r11, rdi
    r11 = t78;

    // 0x18171279d: xor rcx, r11
    rcx = t79;

    // 0x1817127a2: or rcx, rdx
    rcx = t80;

    // 0x1817127a5: sete al
    rax = t81;

    // 0x1817127b2: mov rsi, r12
    rsi = v5653;

    // 0x1817127b5: xor rsi, rdx
    rsi = t82;

    // 0x1817127b8: imul rsi, rdx
    rsi = t83;

    // 0x1817127bc: mov rcx, rsi
    rcx = v5872;

    // 0x1817127bf: shr rcx, 0x3c
    rcx = t84;

    // 0x1817127c3: mov r11, rsi
    r11 = v5872;

    // 0x1817127c6: shr r11, 0x20
    r11 = t85;

    // 0x1817127ca: shr r11, cl
    r11 = t86;

    // 0x1817127cd: xor r11, rsi
    r11 = t87;

    // 0x1817127d0: imul r11, rdx
    r11 = t88;

    // 0x1817127d4: xor r11, rdi
    r11 = t89;

    // 0x1817127e9: sete cl
    rcx = t90;

    // 0x1817127ec: and ecx, eax
    rcx = t91;

    // 0x1817127f2: imul r9, rcx
    r9 = t92;

    // 0x1817127f6: add r9, qword ptr [rbp - 0x28]
    r9 = t93;

    // 0x1817127fa: sub r9, r10
    r9 = t94;

    // 0x1817127fd: mov r8, qword ptr [rbp - 0x10]
    r8 = v3016;

    // 0x181712813: mov r9, rax
    r9 = v5978;

    // 0x181712816: mov r15, rax
    r15 = v5978;

    // 0x181712819: xor r9, rsi
    r9 = v5980;

    // 0x181712820: mov rcx, r9
    rcx = v5993;

    // 0x181712827: mov rax, r9
    rax = v5993;

    // 0x18171283b: mov r11, r15
    r11 = v5984;

    // 0x18171283e: xor r11, r10
    r11 = v6022;

    // 0x181712845: mov rcx, r11
    rcx = v6033;

    // 0x18171284c: mov rdx, r11
    rdx = v6033;

    // 0x18171286e: mov r10, r15
    r10 = v5984;

    // 0x181712871: xor r10, r9
    r10 = v6084;

    // 0x181712878: mov rcx, r10
    rcx = v6095;

    // 0x18171287f: mov rsi, r10
    rsi = v6095;

    // 0x18171289d: mov r10, r15
    r10 = v5984;

    // 0x1817128a0: xor r10, r9
    r10 = v6142;

    // 0x1817128a7: mov rcx, r10
    rcx = v6153;

    // 0x1817128ae: mov r11, r10
    r11 = v6153;

    // 0x1817128b5: shr r11, cl
    r11 = v6168;

    // 0x1817128df: mov r11, rsi
    r11 = v6218;

    // 0x1817128f3: mov r9, r15
    r9 = v5984;

    // 0x1817128f6: xor r9, rsi
    r9 = v6238;

    // 0x1817128fd: mov rcx, r9
    rcx = v6249;

    // 0x181712904: mov r10, r9
    r10 = v6249;

    // 0x181712942: setne bl
    rbx = t95;

    // 0x181712945: or bl, byte ptr [rbp - 0x38]
    rbx = t95;

    // 0x181712952: mov r10, qword ptr [rbp - 0x48]
    r10 = v3459;

    // 0x181712956: xor r10, r9
    r10 = v6358;

    // 0x18171295d: mov rcx, r10
    rcx = v6369;

    // 0x181712964: mov rsi, r10
    rsi = v6369;

    // 0x181712971: imul rcx, rax
    rcx = v6305;

    // 0x181712995: mov r10, r12
    r10 = v5653;

    // 0x181712998: xor r10, r9
    r10 = t96;

    // 0x18171299b: imul r10, r9
    r10 = t97;

    // 0x18171299f: mov rcx, r10
    rcx = v6454;

    // 0x1817129a2: shr rcx, 0x3c
    rcx = t98;

    // 0x1817129a6: mov r11, r10
    r11 = v6454;

    // 0x1817129a9: shr r11, 0x20
    r11 = t99;

    // 0x1817129ad: shr r11, cl
    r11 = t100;

    // 0x1817129bd: xor r11, r10
    r11 = t101;

    // 0x1817129c0: imul r11, r9
    r11 = t102;

    // 0x1817129c4: xor r11, rdi
    r11 = t103;

    // 0x1817129c7: mov r14, r11
    r14 = v6504;

    // 0x1817129d8: mov r10, r15
    r10 = v5984;

    // 0x1817129db: xor r10, r9
    r10 = v6524;

    // 0x1817129e2: mov rcx, r10
    rcx = v6535;

    // 0x1817129e9: mov rsi, r10
    rsi = v6535;

    // 0x1817129fd: mov rbx, r15
    rbx = v5984;

    // 0x181712a00: xor rbx, r11
    rbx = v6564;

    // 0x181712a07: mov rcx, rbx
    rcx = v6575;

    // 0x181712a0e: mov rdi, rbx
    rdi = v6575;

    // 0x181712a40: mov r9, r15
    r9 = v5984;

    // 0x181712a43: xor r9, rsi
    r9 = v6642;

    // 0x181712a4a: mov rcx, r9
    rcx = v6653;

    // 0x181712a51: mov r10, r9
    r10 = v6653;

    // 0x181712a72: mov r9, rax
    r9 = v6485;

    // 0x181712a75: imul r9, qword ptr [rbp - 0x30]
    r9 = v6709;

    // 0x181712a81: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2883;

    // 0x181712a85: mov rax, r8
    rax = v5972;

    // 0x181712aa2: mov r8, qword ptr [rbp - 8]
    r8 = v5934;

    // 0x181712aad: mov rsi, r14
    rsi = v6511;

    // 0x181712ab0: sub rsi, r13
    rsi = t104;

    // 0x181712ab3: sub rsi, r10
    rsi = v6792;

    // 0x181712ac0: add r9, rsi
    r9 = t105;

    // 0x181712ad7: mov r11, r15
    r11 = v5984;

    // 0x181712ae1: mov r14, r15
    r14 = v5984;

    // 0x181712ae4: xor r14, r8
    r14 = v6831;

    // 0x181712aeb: mov rcx, r14
    rcx = v6855;

    // 0x181712af2: mov r15, r14
    r15 = v6855;

    // 0x181712b33: xor r11, rax
    r11 = v6943;

    // 0x181712b3a: mov rcx, r11
    rcx = v6952;

    // 0x181712b41: mov r14, r11
    r14 = v6952;

    // 0x181712b58: sub r14, r10
    r14 = v6999;

    // 0x181712b5b: sub r14, r9
    r14 = v7007;

    // 0x181712b75: mov rbx, r12
    rbx = v5653;

    // 0x181712b78: xor rbx, rax
    rbx = t106;

    // 0x181712b7b: imul rbx, rax
    rbx = t107;

    // 0x181712b7f: mov rcx, rbx
    rcx = v7044;

    // 0x181712b82: shr rcx, 0x3c
    rcx = t108;

    // 0x181712b86: mov r11, rbx
    r11 = v7044;

    // 0x181712b89: shr r11, 0x20
    r11 = t109;

    // 0x181712b8d: shr r11, cl
    r11 = t110;

    // 0x181712b90: xor r11, rbx
    r11 = t111;

    // 0x181712b9d: xor r12, rbx
    r12 = t112;

    // 0x181712ba0: imul r12, rbx
    r12 = t113;

    // 0x181712ba4: mov rcx, r12
    rcx = v7089;

    // 0x181712ba7: shr rcx, 0x3c
    rcx = t114;

    // 0x181712bab: mov r14, r12
    r14 = v7089;

    // 0x181712bae: shr r14, 0x20
    r14 = t115;

    // 0x181712bb2: shr r14, cl
    r14 = t116;

    // 0x181712bb5: imul r11, rax
    r11 = t117;

    // 0x181712bb9: xor r14, r12
    r14 = t118;

    // 0x181712bbc: imul r14, rbx
    r14 = t119;

    // 0x181712bc0: xor r14, r11
    r14 = t120;

    // 0x181712bcd: xor rcx, r14
    rcx = t121;

    // 0x181712bda: add rax, rcx
    rax = t122;

    // 0x181712be1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3433;

    // 0x181712bf1: lea r13d, [rax + rcx]
    r13 = t123;

    // 0x181712bf5: and r13d, r8d
    r13 = t124;

    // 0x181712bf8: mov r15, rcx
    r15 = v7163;

    // 0x181712bfb: mov r12, rcx
    r12 = v7163;

    // 0x181712c08: mov r11, rax
    r11 = v7151;

    // 0x181712c0b: shr r11, 0x1c
    r11 = t125;

    // 0x181712c14: seta cl
    rcx = t126;

    // 0x181712c17: add r11d, ecx
    r11 = t127;

    // 0x181712c1a: add r15d, r11d
    r15 = t128;

    // 0x181712c1d: and r8d, r15d
    r8 = t129;

    // 0x181712c20: shl r15, 0x1c
    r15 = t130;

    // 0x181712c24: or r13, r15
    r13 = t131;

    // 0x181712c27: mov r14, r12
    r14 = v7189;

    // 0x181712c2e: shr rax, 0x38
    rax = t132;

    // 0x181712c32: add al, r14b
    rax = v7282;

    // 0x181712c38: seta bl
    rbx = t133;

    // 0x181712c42: sete r11b
    r11 = t134;

    // 0x181712c46: and cl, r11b
    rcx = t135;

    // 0x181712c49: or cl, bl
    rcx = t136;

    // 0x181712c4b: add cl, al
    rcx = t137;

    // 0x181712c57: mov r8, r13
    r8 = v7266;

    // 0x181712c5a: and r8, rax
    r8 = t138;

    // 0x181712c5d: movzx eax, cl
    rax = t139;

    // 0x181712c60: shl rax, 0x38
    rax = t140;

    // 0x181712c64: or r8, rax
    r8 = t141;

    // 0x181712c71: mov rbx, r8
    rbx = v7360;

    // 0x181712c74: xor rbx, r11
    rbx = t142;

    // 0x181712c77: imul rbx, r11
    rbx = t143;

    // 0x181712c7b: mov rcx, rbx
    rcx = v7378;

    // 0x181712c7e: shr rcx, 0x3c
    rcx = t144;

    // 0x181712c82: mov rax, rbx
    rax = v7378;

    // 0x181712c85: shr rax, 0x20
    rax = t145;

    // 0x181712c89: shr rax, cl
    rax = t146;

    // 0x181712c8c: xor rax, rbx
    rax = t147;

    // 0x181712c8f: imul rax, r11
    rax = t148;

    // 0x181712c9d: mov rbx, r8
    rbx = v7360;

    // 0x181712ca0: xor rbx, r11
    rbx = t149;

    // 0x181712ca3: imul rbx, r11
    rbx = t150;

    // 0x181712ca7: mov rcx, rbx
    rcx = v7429;

    // 0x181712caa: shr rcx, 0x3c
    rcx = t151;

    // 0x181712cae: mov r14, rbx
    r14 = v7429;

    // 0x181712cb1: shr r14, 0x20
    r14 = t152;

    // 0x181712cb5: shr r14, cl
    r14 = t153;

    // 0x181712cb8: xor r14, rbx
    r14 = t154;

    // 0x181712cbb: imul r14, r11
    r14 = t155;

    // 0x181712cbf: xor r14, rax
    r14 = t156;

    // 0x181712cd1: sete bl
    rbx = t157;

    // 0x181712cde: mov r14, r8
    r14 = v7360;

    // 0x181712ce1: xor r14, r11
    r14 = t158;

    // 0x181712ce4: imul r14, r11
    r14 = t159;

    // 0x181712ce8: mov rcx, r14
    rcx = v7506;

    // 0x181712ceb: shr rcx, 0x3c
    rcx = t160;

    // 0x181712cef: mov r15, r14
    r15 = v7506;

    // 0x181712cf2: shr r15, 0x20
    r15 = t161;

    // 0x181712cf6: shr r15, cl
    r15 = t162;

    // 0x181712cf9: xor r15, r14
    r15 = t163;

    // 0x181712cfc: imul r15, r11
    r15 = t164;

    // 0x181712d03: xor r15, rax
    r15 = t165;

    // 0x181712d16: sete r11b
    r11 = t166;

    // 0x181712d24: mov r15, r8
    r15 = v7360;

    // 0x181712d2e: xor r15, r14
    r15 = t167;

    // 0x181712d31: imul r15, r14
    r15 = t168;

    // 0x181712d35: mov rcx, r15
    rcx = v7601;

    // 0x181712d38: shr rcx, 0x3c
    rcx = t169;

    // 0x181712d3c: mov r12, r15
    r12 = v7601;

    // 0x181712d3f: shr r12, 0x20
    r12 = t170;

    // 0x181712d43: shr r12, cl
    r12 = t171;

    // 0x181712d46: xor r12, r15
    r12 = t172;

    // 0x181712d49: imul r12, r14
    r12 = t173;

    // 0x181712d4d: xor r12, rax
    r12 = t174;

    // 0x181712d62: sete cl
    rcx = t175;

    // 0x181712d65: and ecx, r11d
    rcx = t176;

    // 0x181712d6a: mov r15, rcx
    r15 = v7670;

    // 0x181712d96: mov rbx, r8
    rbx = v7360;

    // 0x181712d99: xor rbx, r11
    rbx = t177;

    // 0x181712d9c: imul rbx, r11
    rbx = t178;

    // 0x181712da0: mov rcx, rbx
    rcx = v7720;

    // 0x181712da3: shr rcx, 0x3c
    rcx = t179;

    // 0x181712da7: mov r8, rbx
    r8 = v7720;

    // 0x181712daa: shr r8, 0x20
    r8 = t180;

    // 0x181712dae: shr r8, cl
    r8 = t181;

    // 0x181712db1: xor r8, rbx
    r8 = t182;

    // 0x181712db4: imul r8, r11
    r8 = t183;

    // 0x181712db8: xor r8, rax
    r8 = t184;

    // 0x181712dc8: sub rsi, r9
    rsi = v6800;

    // 0x181712dcb: add rsi, r8
    rsi = t185;

    // 0x181712dce: sub rsi, rdi
    rsi = v7792;

    // 0x181712ddb: add rax, rsi
    rax = t186;

    // 0x181712df0: add rdx, r10
    rdx = v7834;

    // 0x181712df3: add rdx, r9
    rdx = v7842;

    // 0x181712df6: add rdx, rdi
    rdx = v7850;

    // 0x181712e11: add rcx, rax
    rcx = v7868;

    // 0x181712e18: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5984;

    // 0x181712e5e: mov r9, rdi
    r9 = v8012;

    // 0x181712e65: or rax, r9
    rax = v8022;

    // 0x181712ea2: or rax, rdi
    rax = v8127;

    // 0x181712eb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6329;

    // 0x181712ebc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3327;

    // 0x181712ec0: sub rsi, rax
    rsi = v8187;

    // 0x181712ec3: mov rdx, rsi
    rdx = v8189;

    // 0x181712ec6: mov r11, rsi
    r11 = v8189;

    // 0x181712ecd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3459;

    // 0x181712f01: mov r10, r9
    r10 = v8292;

    // 0x181712f08: or rsi, r10
    rsi = v8302;

    // 0x181712f0b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4402;

    // 0x181712f18: mov r14, r10
    r14 = v8318;

    // 0x181712f47: or rsi, r9
    rsi = v8409;

    // 0x181712f4a: sub rsi, rax
    rsi = v8423;

    // 0x181712f4d: add rax, rdx
    rax = v8201;

    // 0x181712f50: sub rsi, rdx
    rsi = v8430;

    // 0x181712f53: sub r11, rdx
    r11 = v8199;

    // 0x181712f5b: add rax, rsi
    rax = v8462;

    // 0x181712f5e: sub r11, rsi
    r11 = v8454;

    // 0x181712f61: mov rcx, qword ptr [rbp - 8]
    rcx = v6772;

    // 0x181712f65: or rcx, qword ptr [rbp - 0x10]
    rcx = v6925;

    // 0x181712f70: or rcx, qword ptr [rbp - 0x18]
    rcx = v6730;

    // 0x181712f78: or rcx, qword ptr [rbp - 0x30]
    rcx = v3895;

    // 0x181712f80: or r15, rcx
    r15 = v8520;

    // 0x181712f83: imul r15, r11
    r15 = v8474;

    // 0x181712f87: add r15, rax
    r15 = v8545;

    // 0x181712f91: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3392;

    // 0x181712f98: mov eax, ecx
    rax = t187;

    // 0x181712f9a: mov r8, qword ptr [rbp - 0x150]
    r8 = v3379;

    // 0x181712fa1: and eax, r8d
    rax = t188;

    // 0x181712fa4: add eax, eax
    rax = t189;

    // 0x181712fa6: lea r9d, [rcx + r8]
    r9 = t190;

    // 0x181712faa: mov r10, rcx
    r10 = v8568;

    // 0x181712fad: mov ecx, r9d
    rcx = t190;

    // 0x181712fb0: sub r9d, eax
    r9 = t191;

    // 0x181712fb3: mov rdx, r8
    rdx = v8573;

    // 0x181712fb6: shr rdx, 0x16
    rdx = t192;

    // 0x181712fba: mov rax, r10
    rax = v8595;

    // 0x181712fbd: shr rax, 0x16
    rax = t193;

    // 0x181712fc1: and eax, edx
    rax = t194;

    // 0x181712fc3: mov edx, r8d
    rdx = t195;

    // 0x181712fcb: and edx, edi
    rdx = t196;

    // 0x181712fcd: and ecx, edi
    rcx = t197;

    // 0x181712fcf: and r9d, edi
    r9 = t198;

    // 0x181712fd2: mov rsi, r10
    rsi = v8595;

    // 0x181712fd5: mov r15, r10
    r15 = v8595;

    // 0x181712fd8: shr rsi, 0x17
    rsi = t199;

    // 0x181712fdc: mov r10, r8
    r10 = v8573;

    // 0x181712fdf: shr r10, 0x17
    r10 = t200;

    // 0x181712fe3: lea r11d, [rsi + r10]
    r11 = t201;

    // 0x181712fe7: and r10d, edi
    r10 = t202;

    // 0x181712ff4: seta dil
    rdi = t203;

    // 0x181712ffd: seta dl
    rdx = t204;

    // 0x181713000: add r11d, edi
    r11 = t205;

    // 0x181713003: mov ebx, r11d
    rbx = t205;

    // 0x181713006: sub r11d, eax
    r11 = t206;

    // 0x181713009: sub r11d, edx
    r11 = t207;

    // 0x18171300c: mov r12d, r11d
    r12 = t207;

    // 0x18171300f: shl r11, 0x17
    r11 = t208;

    // 0x181713013: or r9, r11
    r9 = t209;

    // 0x181713016: mov rcx, r8
    rcx = v8573;

    // 0x181713019: shr rcx, 0x2d
    rcx = t210;

    // 0x18171301d: mov r14, r15
    r14 = v8665;

    // 0x181713020: shr r14, 0x2d
    r14 = t211;

    // 0x181713024: and r14d, ecx
    r14 = t212;

    // 0x181713027: and ebx, r13d
    rbx = t213;

    // 0x18171302a: and r12d, r13d
    r12 = t214;

    // 0x18171302d: mov rcx, r8
    rcx = v8573;

    // 0x181713030: shr rcx, 0x2e
    rcx = t215;

    // 0x181713034: mov r11, r15
    r11 = v8665;

    // 0x181713037: shr r11, 0x2e
    r11 = t216;

    // 0x181713041: seta r15b
    r15 = t217;

    // 0x181713045: add esi, edi
    rsi = t218;

    // 0x181713050: sete r10b
    r10 = t219;

    // 0x181713054: and r10d, edi
    r10 = t220;

    // 0x181713057: or r10d, r15d
    r10 = t221;

    // 0x18171305f: seta sil
    rsi = t222;

    // 0x181713063: add eax, edx
    rax = t223;

    // 0x181713065: neg eax
    rax = t224;

    // 0x18171306e: sete dil
    rdi = t225;

    // 0x181713072: and edi, edx
    rdi = t226;

    // 0x181713074: or edi, esi
    rdi = t227;

    // 0x181713076: add edi, r14d
    rdi = t228;

    // 0x181713079: add r11d, ecx
    r11 = t229;

    // 0x18171307c: add r11d, r10d
    r11 = t230;

    // 0x18171307f: sub r11d, edi
    r11 = t231;

    // 0x181713082: shl r11, 0x2e
    r11 = t232;

    // 0x181713090: and r9, r14
    r9 = t233;

    // 0x181713093: or r9, r11
    r9 = t234;

    // 0x181713096: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2792;

    // 0x18171309d: sub rdi, r9
    rdi = t235;

    // 0x1817130a7: mov r12, qword ptr [rbp - 0x38]
    r12 = v5319;

    // 0x1817130b3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8169;

    // 0x1817130b9: mov rcx, rsi
    rcx = v9050;

    // 0x1817130bc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3895;

    // 0x1817130c0: or rcx, rdx
    rcx = v9059;

    // 0x1817130c3: imul rcx, rdi
    rcx = v9021;

    // 0x1817130c7: add rcx, r9
    rcx = t236;

    // 0x1817130ca: mov rdi, r8
    rdi = v8573;

    // 0x1817130cd: sub rdi, rcx
    rdi = t237;

    // 0x1817130d5: mov rax, qword ptr [rbp - 0x48]
    rax = v3459;

    // 0x1817130d9: sub rax, rcx
    rax = t238;

    // 0x1817130dc: sub rax, rdi
    rax = v9096;

    // 0x1817130df: mov r10, qword ptr [rbp - 0x158]
    r10 = v3353;

    // 0x1817130e6: sub r10, rcx
    r10 = t239;

    // 0x1817130e9: sub r10, rdi
    r10 = v9114;

    // 0x1817130ec: add rdi, rcx
    rdi = v9072;

    // 0x1817130ef: mov rcx, rax
    rcx = v9104;

    // 0x1817130f2: mov r8, qword ptr [rbp - 8]
    r8 = v6772;

    // 0x1817130fa: sub r10, rcx
    r10 = v9122;

    // 0x1817130fd: sub rax, rcx
    rax = v9104;

    // 0x181713100: add rdi, rcx
    rdi = v9130;

    // 0x181713108: sub rax, r10
    rax = v9154;

    // 0x18171310b: add rdi, r10
    rdi = v9162;

    // 0x181713116: add rdi, rax
    rdi = v9182;

    // 0x181713119: mov r8, qword ptr [rbp - 0x138]
    r8 = v4641;

    // 0x181713127: mov r11, qword ptr [rbp - 0x140]
    r11 = v4660;

    // 0x181713131: mov rax, qword ptr [rbp - 0x128]
    rax = v4715;

    // 0x181713145: or r8, rax
    r8 = v9212;

    // 0x18171314f: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x181713156: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7891;

    // 0x18171315d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8549;

    // 0x18171316c: mov rax, qword ptr [rbp - 0x20]
    rax = v4880;

    // 0x18171317d: or r8, rax
    r8 = v9324;

    // 0x181713180: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4733;

    // 0x18171318b: or r11, rcx
    r11 = v9340;

    // 0x181713191: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3420;

    // 0x181713198: sub rdi, r8
    rdi = t240;

    // 0x18171319b: mov rax, rdi
    rax = v9363;

    // 0x1817131a2: add r8, rax
    r8 = v9331;

    // 0x1817131a5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4899;

    // 0x1817131b3: add r11, rcx
    r11 = v9394;

    // 0x1817131b6: imul r11, r12
    r11 = v9402;

    // 0x1817131ba: add rax, r11
    rax = v9410;

    // 0x1817131bd: mov rbx, r11
    rbx = v9410;

    // 0x1817131c0: sub rdi, rax
    rdi = t241;

    // 0x1817131c3: imul rdi, rdx
    rdi = v9424;

    // 0x1817131d1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2883;

    // 0x1817131db: sub rax, rdi
    rax = t242;

    // 0x1817131de: sub rax, r11
    rax = t243;

    // 0x1817131eb: add r9, rax
    r9 = t244;

    // 0x1817131fc: or r11, qword ptr [rbp - 0x178]
    r11 = v2986;

    // 0x181713203: mov r13, qword ptr [rbp - 0x18]
    r13 = v6730;

    // 0x18171320b: mov rax, qword ptr [rbp - 0x170]
    rax = v3366;

    // 0x181713212: sub rax, r8
    rax = t245;

    // 0x181713215: sub rax, rdi
    rax = t246;

    // 0x181713218: mov rdx, rbx
    rdx = v9422;

    // 0x18171321b: sub rax, rbx
    rax = t247;

    // 0x18171321e: sub rax, r9
    rax = v9527;

    // 0x181713221: mov rcx, rax
    rcx = v9535;

    // 0x181713224: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7677;

    // 0x18171322b: or r11, r10
    r11 = v9494;

    // 0x18171322e: mov rax, qword ptr [rbp - 0xb0]
    rax = v8484;

    // 0x181713235: or r11, rax
    r11 = v9547;

    // 0x181713238: or rax, r10
    rax = v9545;

    // 0x181713242: add rdx, rdi
    rdx = v9432;

    // 0x181713245: add rdx, r9
    rdx = v9582;

    // 0x181713248: add rdx, rax
    rdx = v9590;

    // 0x181713260: mov rax, qword ptr [rbp - 0x110]
    rax = v7360;

    // 0x181713267: imul rcx, rax
    rcx = t248;

    // 0x18171326b: mov rdx, rcx
    rdx = v9637;

    // 0x181713278: imul r9, rax
    r9 = t249;

    // 0x181713297: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3446;

    // 0x18171329e: imul r10, rcx
    r10 = t250;

    // 0x1817132a2: add rcx, rax
    rcx = t251;

    // 0x1817132a9: add r10, rax
    r10 = t252;

    // 0x1817132ac: mov rcx, r13
    rcx = v9501;

    // 0x1817132af: mov r14, qword ptr [rbp - 0x50]
    r14 = v7690;

    // 0x1817132b7: mov r15, qword ptr [rbp - 0x98]
    r15 = v2794;

    // 0x1817132be: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3971;

    // 0x1817132c2: sub rsi, r15
    rsi = t253;

    // 0x1817132d3: imul rax, qword ptr [rbp - 0x30]
    rax = v9718;

    // 0x1817132e9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3433;

    // 0x1817132ed: add rcx, r14
    rcx = v9738;

    // 0x1817132f4: sub rdx, rcx
    rdx = t254;

    // 0x1817132f7: mov rcx, qword ptr [rbp - 8]
    rcx = v6772;

    // 0x1817132ff: mov rdi, rdx
    rdi = v9769;

    // 0x181713309: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5984;

    // 0x181713310: mov rbx, r8
    rbx = v9786;

    // 0x181713313: sub r8, r15
    r8 = t253;

    // 0x181713316: sub r8, rsi
    r8 = v9790;

    // 0x181713319: sub rax, r13
    rax = v9720;

    // 0x18171332d: mov r12, rdx
    r12 = v9824;

    // 0x181713338: add rsi, rcx
    rsi = v9841;

    // 0x18171333b: sub r8, rcx
    r8 = v9798;

    // 0x18171333e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6504;

    // 0x181713342: add rdx, qword ptr [rbp - 0x90]
    rdx = t255;

    // 0x18171334d: mov rcx, r14
    rcx = v9698;

    // 0x181713350: add rcx, rdi
    rcx = v9773;

    // 0x181713356: mov r14, qword ptr [rbp - 0x10]
    r14 = v6925;

    // 0x18171335e: mov rdi, rcx
    rdi = v9902;

    // 0x181713365: mov rcx, rsi
    rcx = v9845;

    // 0x181713368: add r15, rsi
    r15 = v9702;

    // 0x18171337d: sub rax, r12
    rax = v9806;

    // 0x181713395: sub rax, rcx
    rax = v9963;

    // 0x1817133a5: mov r14, rcx
    r14 = v10006;

    // 0x1817133b2: mov r12, qword ptr [rbp - 0x40]
    r12 = v2883;

    // 0x1817133b9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7677;

    // 0x1817133c4: sub r9, qword ptr [rbp - 0x60]
    r9 = t256;

    // 0x1817133c8: mov r15, qword ptr [rbp - 0x88]
    r15 = v9769;

    // 0x1817133cf: sub r9, r15
    r9 = v10045;

    // 0x1817133d2: sub r9, rdi
    r9 = v10055;

    // 0x1817133d9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9667;

    // 0x1817133dd: sub rdi, rsi
    rdi = t257;

    // 0x1817133e0: mov rax, qword ptr [rbp - 0x70]
    rax = v8520;

    // 0x1817133e4: imul rdi, rax
    rdi = v10077;

    // 0x1817133ec: sub r10, rsi
    r10 = t258;

    // 0x1817133ef: sub r10, rdi
    r10 = t259;

    // 0x1817133f6: sub r8, qword ptr [rbp - 0x68]
    r8 = v9853;

    // 0x18171341d: sub rdi, rdx
    rdi = t260;

    // 0x18171342c: or rcx, rax
    rcx = v10085;

    // 0x18171342f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3392;

    // 0x181713436: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9012;

    // 0x18171343d: sub rax, rdx
    rax = t261;

    // 0x181713440: imul rcx, rax
    rcx = v10191;

    // 0x181713444: add rcx, rdx
    rcx = t262;

    // 0x181713447: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x181713461: mov r12, qword ptr [rbp - 0x48]
    r12 = v3459;

    // 0x181713465: mov rax, r12
    rax = v10248;

    // 0x181713468: sub rax, rbx
    rax = v10250;

    // 0x18171346b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8169;

    // 0x181713473: add rbx, rdx
    rbx = v10262;

    // 0x181713479: mov rcx, r12
    rcx = v10274;

    // 0x18171347c: sub rcx, rbx
    rcx = v10281;

    // 0x181713484: add rdx, rcx
    rdx = v10291;

    // 0x181713487: sub rax, rdx
    rax = v10252;

    // 0x18171348f: mov r12, qword ptr [rbp - 0x180]
    r12 = v3407;

    // 0x181713496: sub r12, rbx
    r12 = v10315;

    // 0x181713499: sub r12, rax
    r12 = v10317;

    // 0x18171349c: sub r12, rcx
    r12 = v10325;

    // 0x18171349f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10027;

    // 0x1817134a7: add rcx, rbx
    rcx = v10266;

    // 0x1817134aa: add rcx, rax
    rcx = v10311;

    // 0x1817134ad: add rcx, rdx
    rcx = v10343;

    // 0x1817134b7: mov rax, qword ptr [rbp - 0x60]
    rax = v9740;

    // 0x1817134bb: add rax, r15
    rax = v10382;

    // 0x1817134be: add rax, qword ptr [rbp - 0x50]
    rax = v10384;

    // 0x1817134c2: add r9, rax
    r9 = v10392;

    // 0x1817134d3: add rsi, qword ptr [rbp - 0x20]
    rsi = t263;

    // 0x1817134e1: add rax, rsi
    rax = t264;

    // 0x1817134e4: add rax, r10
    rax = v10437;

    // 0x1817134ee: mov rax, qword ptr [rbp - 0x98]
    rax = v9921;

    // 0x1817134f5: add rax, qword ptr [rbp - 0x68]
    rax = v10464;

    // 0x1817134f9: add r8, rax
    r8 = v10466;

    // 0x181713503: mov rax, qword ptr [rbp - 0xf0]
    rax = v3083;

    // 0x18171350a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3231;

    // 0x181713511: sub rcx, rax
    rcx = v10495;

    // 0x181713514: imul r11, rcx
    r11 = v10497;

    // 0x181713518: add r11, rax
    r11 = v10505;

    // 0x18171352c: add rax, qword ptr [rbp - 0x90]
    rax = v10528;

    // 0x181713544: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9863;

    // 0x181713548: add rax, rcx
    rax = t265;

    // 0x18171354b: add rax, rdi
    rax = v10553;

    // 0x18171355f: add rax, rcx
    rax = t266;

    // 0x181713562: add rax, qword ptr [rbp - 0x118]
    rax = t267;

    // 0x18171357a: imul rax, qword ptr [rbp - 0x30]
    rax = v10609;

    // 0x181713586: add r13, rax
    r13 = v10615;

    // 0x181713589: add r13, qword ptr [rbp - 0x18]
    r13 = v10623;

    // 0x18171358d: add r13, qword ptr [rbp - 8]
    r13 = v10631;

    // 0x181713591: add r13, qword ptr [rbp - 0x10]
    r13 = v10639;

    // 0x1817135a6: mov r12, r14
    r12 = v10211;

    // 0x1817135b0: pop rbp
    rbp = v2057;

    // 0x180401aab: mov rsp, r12
    rsp = v10673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9283;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9194;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9598;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10203;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10363;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10445;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10474;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10509;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v10715;

    // 0x18006d796: mov r8, rdx
    r8 = v10717;

    // 0x18006d799: imul r8, rax
    r8 = t268;

    // 0x18006d79d: mov r15, r8
    r15 = v10879;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t269;

    // 0x18006d7a4: mov rcx, r8
    rcx = v10879;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t270;

    // 0x18006d7ab: shr r15, cl
    r15 = t271;

    // 0x18006d7ae: xor r15, r8
    r15 = t272;

    // 0x18006d7b1: imul r15, rax
    r15 = t273;

    // 0x18006d7b5: xor r15, rdx
    r15 = t274;

    // 0x18006d7d3: imul rax, r15
    rax = t275;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t276;

    // 0x18006d7e4: xor rdi, rax
    rdi = t277;

    // 0x18006d7f1: imul rax, r15
    rax = t278;

    // 0x18006d7ff: xor rbx, rax
    rbx = t279;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t280;

    // 0x18006d855: sub rax, r15
    rax = t281;

    // 0x18006d858: mov rcx, rdi
    rcx = v10958;

    // 0x18006d85b: mov rdx, rbx
    rdx = v10973;

    // 0x18006d862: pop rbx
    rbx = v10735;

    // 0x18006d863: pop rdi
    rdi = v10701;

    // 0x18006d864: pop rsi
    rsi = v10743;

    // 0x18006d865: pop r12
    r12 = v10737;

    // 0x18006d867: pop r13
    r13 = v10747;

    // 0x18006d869: pop r14
    r14 = v10727;

    // 0x18006d86b: pop r15
    r15 = v10723;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint8_t*)0x7fff001fee7f = t289;
    *(uint8_t*)0x7fff001fee7e = t290;
    *(uint8_t*)0x7fff001fee7d = t291;
    *(uint8_t*)0x7fff001fee7c = t292;
    *(uint8_t*)0x7fff001fee7b = t293;
    *(uint8_t*)0x7fff001fee7a = t294;
    *(uint8_t*)0x7fff001fee79 = t295;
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
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001feebf = t303;
    *(uint8_t*)0x7fff001feebe = t304;
    *(uint8_t*)0x7fff001feebd = t305;
    *(uint8_t*)0x7fff001feebc = t306;
    *(uint8_t*)0x7fff001feebb = t307;
    *(uint8_t*)0x7fff001feeba = t308;
    *(uint8_t*)0x7fff001feeb9 = t309;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t310;
    *(uint8_t*)0x7fff001feec6 = t311;
    *(uint8_t*)0x7fff001feec5 = t312;
    *(uint8_t*)0x7fff001feec4 = t313;
    *(uint8_t*)0x7fff001feec3 = t314;
    *(uint8_t*)0x7fff001feec2 = t315;
    *(uint8_t*)0x7fff001feec1 = t316;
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
    *(uint8_t*)0x7fff001feee7 = t317;
    *(uint8_t*)0x7fff001feee6 = t318;
    *(uint8_t*)0x7fff001feee5 = t319;
    *(uint8_t*)0x7fff001feee4 = t320;
    *(uint8_t*)0x7fff001feee3 = t321;
    *(uint8_t*)0x7fff001feee2 = t322;
    *(uint8_t*)0x7fff001feee1 = t323;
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
    *(uint8_t*)0x7fff001feeff = t324;
    *(uint8_t*)0x7fff001feefe = t325;
    *(uint8_t*)0x7fff001feefd = t326;
    *(uint8_t*)0x7fff001feefc = t327;
    *(uint8_t*)0x7fff001feefb = t328;
    *(uint8_t*)0x7fff001feefa = t329;
    *(uint8_t*)0x7fff001feef9 = t330;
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
    *(uint8_t*)0x7fff001fef0f = t331;
    *(uint8_t*)0x7fff001fef0e = t332;
    *(uint8_t*)0x7fff001fef0d = t333;
    *(uint8_t*)0x7fff001fef0c = t334;
    *(uint8_t*)0x7fff001fef0b = t335;
    *(uint8_t*)0x7fff001fef0a = t336;
    *(uint8_t*)0x7fff001fef09 = t337;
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
    *(uint8_t*)0x7fff001fef37 = t338;
    *(uint8_t*)0x7fff001fef36 = t339;
    *(uint8_t*)0x7fff001fef35 = t340;
    *(uint8_t*)0x7fff001fef34 = t341;
    *(uint8_t*)0x7fff001fef33 = t342;
    *(uint8_t*)0x7fff001fef32 = t343;
    *(uint8_t*)0x7fff001fef31 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef7f = t352;
    *(uint8_t*)0x7fff001fef7e = t353;
    *(uint8_t*)0x7fff001fef7d = t354;
    *(uint8_t*)0x7fff001fef7c = t355;
    *(uint8_t*)0x7fff001fef7b = t356;
    *(uint8_t*)0x7fff001fef7a = t357;
    *(uint8_t*)0x7fff001fef79 = t358;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t359;
    *(uint8_t*)0x7fff001fefbe = t360;
    *(uint8_t*)0x7fff001fefbd = t361;
    *(uint8_t*)0x7fff001fefbc = t362;
    *(uint8_t*)0x7fff001fefbb = t363;
    *(uint8_t*)0x7fff001fefba = t364;
    *(uint8_t*)0x7fff001fefb9 = t365;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c07d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18173e631: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18173e642: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181711eaa: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181711ec2: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t366;
    *(uint8_t*)0x7fff001fed9e = t367;
    *(uint8_t*)0x7fff001fed9d = t368;
    *(uint8_t*)0x7fff001fed9c = t369;
    *(uint8_t*)0x7fff001fed9b = t370;
    *(uint8_t*)0x7fff001fed9a = t371;
    *(uint8_t*)0x7fff001fed99 = t372;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x181711ed7: mov eax, esi
    *(bytes<0>*)<sym> = t373;

    // 0x181711ed9: and eax, r11d
    *(bytes<0>*)<sym> = t374;

    // 0x181711edc: lea ecx, [rsi + 0x10]
    *(bytes<0>*)<sym> = t375;

    // 0x181711edf: and ecx, r11d
    *(bytes<0>*)<sym> = t376;

    // 0x181711ee8: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t377;
    *(uint8_t*)0x7fff001fecce = t378;
    *(uint8_t*)0x7fff001feccd = t379;
    *(uint8_t*)0x7fff001feccc = t380;
    *(uint8_t*)0x7fff001feccb = t381;
    *(uint8_t*)0x7fff001fecca = t382;
    *(uint8_t*)0x7fff001fecc9 = t383;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x181711ef3: mov esi, edx
    *(bytes<0>*)<sym> = t384;

    // 0x181711ef5: and esi, r11d
    *(bytes<0>*)<sym> = t385;

    // 0x181711ef8: cmp ecx, eax
    *(bytes<0>*)<sym> = t386;

    // 0x181711efa: adc edx, 0
    *(bytes<0>*)<sym> = t387;

    // 0x181711f07: and eax, r11d
    *(bytes<0>*)<sym> = t388;

    // 0x181711f18: cmp eax, esi
    *(bytes<0>*)<sym> = t389;

    // 0x181711f1a: adc edx, 0
    *(bytes<0>*)<sym> = t390;

    // 0x181711f3d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x79;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0x82;
    *(uint8_t*)0x7fff001fedf4 = 0x45;
    *(uint8_t*)0x7fff001fedf3 = 0xa;
    *(uint8_t*)0x7fff001fedf2 = 0x12;
    *(uint8_t*)0x7fff001fedf1 = 0xe9;
    *(uint64_t*)0x7fff001fedf0 = v2883;

    // 0x181711f41: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8936fc8cefdac2db;

    // 0x181711f47: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2986;

    // 0x181711f5b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8936fc8cefdac2dc;

    // 0x181711fb0: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181711fc8: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3083;

    // 0x181711fd3: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712005: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x181712015: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t391;
    *(uint8_t*)0x7fff001fed3e = t392;
    *(uint8_t*)0x7fff001fed3d = t393;
    *(uint8_t*)0x7fff001fed3c = t394;
    *(uint8_t*)0x7fff001fed3b = t395;
    *(uint8_t*)0x7fff001fed3a = t396;
    *(uint8_t*)0x7fff001fed39 = t397;
    *(uint64_t*)0x7fff001fed38 = v3231;

    // 0x18171202e: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x181712042: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712049: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3314;

    // 0x181712055: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t398;
    *(uint8_t*)0x7fff001fedbe = t399;
    *(uint8_t*)0x7fff001fedbd = t400;
    *(uint8_t*)0x7fff001fedbc = t401;
    *(uint8_t*)0x7fff001fedbb = t402;
    *(uint8_t*)0x7fff001fedba = t403;
    *(uint8_t*)0x7fff001fedb9 = t404;
    *(uint64_t*)0x7fff001fedb8 = v3327;

    // 0x18171205e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3340;

    // 0x18171206a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t405;
    *(uint8_t*)0x7fff001fecde = t406;
    *(uint8_t*)0x7fff001fecdd = t407;
    *(uint8_t*)0x7fff001fecdc = t408;
    *(uint8_t*)0x7fff001fecdb = t409;
    *(uint8_t*)0x7fff001fecda = t410;
    *(uint8_t*)0x7fff001fecd9 = t411;
    *(uint64_t*)0x7fff001fecd8 = v3353;

    // 0x181712079: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t412;
    *(uint8_t*)0x7fff001fecc6 = t413;
    *(uint8_t*)0x7fff001fecc5 = t414;
    *(uint8_t*)0x7fff001fecc4 = t415;
    *(uint8_t*)0x7fff001fecc3 = t416;
    *(uint8_t*)0x7fff001fecc2 = t417;
    *(uint8_t*)0x7fff001fecc1 = t418;
    *(uint64_t*)0x7fff001fecc0 = v3366;

    // 0x181712088: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t419;
    *(uint8_t*)0x7fff001fece6 = t420;
    *(uint8_t*)0x7fff001fece5 = t421;
    *(uint8_t*)0x7fff001fece4 = t422;
    *(uint8_t*)0x7fff001fece3 = t423;
    *(uint8_t*)0x7fff001fece2 = t424;
    *(uint8_t*)0x7fff001fece1 = t425;
    *(uint64_t*)0x7fff001fece0 = v3379;

    // 0x181712097: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t426;
    *(uint8_t*)0x7fff001fed4e = t427;
    *(uint8_t*)0x7fff001fed4d = t428;
    *(uint8_t*)0x7fff001fed4c = t429;
    *(uint8_t*)0x7fff001fed4b = t430;
    *(uint8_t*)0x7fff001fed4a = t431;
    *(uint8_t*)0x7fff001fed49 = t432;
    *(uint64_t*)0x7fff001fed48 = v3392;

    // 0x1817120ae: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t433;
    *(uint8_t*)0x7fff001fecb6 = t434;
    *(uint8_t*)0x7fff001fecb5 = t435;
    *(uint8_t*)0x7fff001fecb4 = t436;
    *(uint8_t*)0x7fff001fecb3 = t437;
    *(uint8_t*)0x7fff001fecb2 = t438;
    *(uint8_t*)0x7fff001fecb1 = t439;
    *(uint64_t*)0x7fff001fecb0 = v3407;

    // 0x1817120bd: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t440;
    *(uint8_t*)0x7fff001fecd6 = t441;
    *(uint8_t*)0x7fff001fecd5 = t442;
    *(uint8_t*)0x7fff001fecd4 = t443;
    *(uint8_t*)0x7fff001fecd3 = t444;
    *(uint8_t*)0x7fff001fecd2 = t445;
    *(uint8_t*)0x7fff001fecd1 = t446;
    *(uint64_t*)0x7fff001fecd0 = v3420;

    // 0x1817120cc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3433;

    // 0x1817120d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v3446;

    // 0x181712199: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3601;

    // 0x1817121cd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3405;

    // 0x1817121f0: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3459;

    // 0x1817121f4: mov qword ptr [rax + rcx], r13
    *(uint64_t*)0x7fff001fed28 = v3459;

    // 0x1817121ff: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001fed28 = v3793;

    // 0x181712239: mov qword ptr [rdi + r13], rcx
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v3848;

    // 0x181712251: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171225e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3895;

    // 0x18171229e: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1817122be: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1817122c8: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817122e9: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817122f8: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171231c: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4170;

    // 0x18171232a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4190;

    // 0x18171232e: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3971;

    // 0x181712339: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4222;

    // 0x18171234f: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4252;

    // 0x18171235d: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18171236f: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x181712379: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712395: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817123ab: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4404;

    // 0x1817123c2: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1817123cc: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4402;

    // 0x1817123e0: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817123f3: cmp dword ptr [rbp - 0x38], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817123fc: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171240d: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712436: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4641;

    // 0x181712440: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4660;

    // 0x181712449: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712452: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712472: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4715;

    // 0x181712479: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4733;

    // 0x181712485: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x18171248d: cmp dword ptr [rbp - 0x50], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712496: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817124a5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4821;

    // 0x1817124b0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817124c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4880;

    // 0x1817124ce: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4899;

    // 0x181712630: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5319;

    // 0x181712657: sub r12d, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x18171265a: mov edx, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x18171265d: neg edx
    *(bytes<0>*)<sym> = t463;

    // 0x18171265f: and r12d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x18171267f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t465;

    // 0x18171268a: cmp esi, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x181712690: add edi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x181712692: sub eax, edi
    *(bytes<0>*)<sym> = t468;

    // 0x181712694: add eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1817126a2: neg r11d
    *(bytes<0>*)<sym> = t468;

    // 0x1817126a5: and esi, r13d
    *(bytes<0>*)<sym> = t470;

    // 0x1817126b3: cmp ebx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1817126b8: mov esi, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1817126ba: sub esi, edi
    *(bytes<0>*)<sym> = t473;

    // 0x1817126bc: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t474;

    // 0x1817126cb: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t475;

    // 0x1817126e5: movzx eax, al
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1817127e1: cmp r11, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x1817127ec: and ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x1817127ee: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t480;
    *(uint8_t*)0x7fff001fee2e = t481;
    *(uint8_t*)0x7fff001fee2d = t482;
    *(uint8_t*)0x7fff001fee2c = t483;
    *(uint8_t*)0x7fff001fee2b = t484;
    *(uint8_t*)0x7fff001fee2a = t485;
    *(uint8_t*)0x7fff001fee29 = t486;
    *(uint64_t*)0x7fff001fee28 = v5934;

    // 0x1817128e2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6218;

    // 0x18171293b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6329;

    // 0x181712975: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6400;

    // 0x1817129ca: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t491;
    *(uint8_t*)0x7fff001fedda = t492;
    *(uint8_t*)0x7fff001fedd9 = t493;
    *(uint64_t*)0x7fff001fedd8 = v6504;

    // 0x181712a7a: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v6711;

    // 0x181712a8a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6730;

    // 0x181712aa9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6772;

    // 0x181712ada: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5984;

    // 0x181712b12: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5abf0e77e435215;

    // 0x181712b25: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6925;

    // 0x181712bf1: lea r13d, [rax + rcx]
    *(bytes<0>*)<sym> = t494;

    // 0x181712bf5: and r13d, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x181712c11: cmp r14d, r13d
    *(bytes<0>*)<sym> = t496;

    // 0x181712c17: add r11d, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x181712c1a: add r15d, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x181712c1d: and r8d, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x181712c35: cmp ebx, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x181712c3b: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t501;

    // 0x181712c5d: movzx eax, cl
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x181712cce: cmp r14, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x181712d13: cmp r15, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x181712d27: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t506;
    *(uint8_t*)0x7fff001fed26 = t507;
    *(uint8_t*)0x7fff001fed25 = t508;
    *(uint8_t*)0x7fff001fed24 = t509;
    *(uint8_t*)0x7fff001fed23 = t510;
    *(uint8_t*)0x7fff001fed22 = t511;
    *(uint8_t*)0x7fff001fed21 = t512;
    *(uint64_t*)0x7fff001fed20 = v7360;

    // 0x181712d5a: cmp r12, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x181712d65: and ecx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x181712d88: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v7690;

    // 0x181712dc1: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t515;
    *(uint8_t*)0x7fff001fed1e = t516;
    *(uint8_t*)0x7fff001fed1d = t517;
    *(uint8_t*)0x7fff001fed1c = t518;
    *(uint8_t*)0x7fff001fed1b = t519;
    *(uint8_t*)0x7fff001fed1a = t520;
    *(uint8_t*)0x7fff001fed19 = t521;
    *(uint64_t*)0x7fff001fed18 = v7769;

    // 0x181712e0a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7677;

    // 0x181712e14: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x26;
    *(uint8_t*)0x7fff001fedb6 = 0x86;
    *(uint8_t*)0x7fff001fedb5 = 0x9;
    *(uint8_t*)0x7fff001fedb4 = 0x2a;
    *(uint8_t*)0x7fff001fedb3 = 0x2c;
    *(uint8_t*)0x7fff001fedb2 = 0x85;
    *(uint8_t*)0x7fff001fedb1 = 0xd8;
    *(uint64_t*)0x7fff001fedb0 = v7891;

    // 0x181712e4d: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181712e54: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181712e73: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712e8a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712ea7: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v6218;

    // 0x181712eb8: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8169;

    // 0x181712eeb: cmp dword ptr [rbp - 0x70], r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181712ef5: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181712f1d: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712f36: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181712f69: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8484;

    // 0x181712f74: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8502;

    // 0x181712f7c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8520;

    // 0x181712f8a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t522;
    *(uint8_t*)0x7fff001fed96 = t523;
    *(uint8_t*)0x7fff001fed95 = t524;
    *(uint8_t*)0x7fff001fed94 = t525;
    *(uint8_t*)0x7fff001fed93 = t526;
    *(uint8_t*)0x7fff001fed92 = t527;
    *(uint8_t*)0x7fff001fed91 = t528;
    *(uint64_t*)0x7fff001fed90 = v8549;

    // 0x181712f98: mov eax, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x181712fa1: and eax, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x181712fa4: add eax, eax
    *(bytes<0>*)<sym> = t531;

    // 0x181712fa6: lea r9d, [rcx + r8]
    *(bytes<0>*)<sym> = t532;

    // 0x181712fb0: sub r9d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x181712fc1: and eax, edx
    *(bytes<0>*)<sym> = t534;

    // 0x181712fc3: mov edx, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x181712fcb: and edx, edi
    *(bytes<0>*)<sym> = t536;

    // 0x181712fcd: and ecx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x181712fcf: and r9d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x181712fe3: lea r11d, [rsi + r10]
    *(bytes<0>*)<sym> = t539;

    // 0x181712fe7: and r10d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x181712ff2: cmp edx, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x181712ffa: cmp r9d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x181713000: add r11d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x181713006: sub r11d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x181713009: sub r11d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x181713024: and r14d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x181713027: and ebx, r13d
    *(bytes<0>*)<sym> = t547;

    // 0x18171302a: and r12d, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x18171303e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x181713045: add esi, edi
    *(bytes<0>*)<sym> = t550;

    // 0x18171304a: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t551;

    // 0x181713054: and r10d, edi
    *(bytes<0>*)<sym> = t552;

    // 0x181713057: or r10d, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x18171305c: cmp r12d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x181713063: add eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x181713065: neg eax
    *(bytes<0>*)<sym> = t556;

    // 0x181713069: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t557;

    // 0x181713072: and edi, edx
    *(bytes<0>*)<sym> = t558;

    // 0x181713074: or edi, esi
    *(bytes<0>*)<sym> = t559;

    // 0x181713076: add edi, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x181713079: add r11d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x18171307c: add r11d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x18171307f: sub r11d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1817130a0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t564;
    *(uint8_t*)0x7fff001fed8e = t565;
    *(uint8_t*)0x7fff001fed8d = t566;
    *(uint8_t*)0x7fff001fed8c = t567;
    *(uint8_t*)0x7fff001fed8b = t568;
    *(uint8_t*)0x7fff001fed8a = t569;
    *(uint8_t*)0x7fff001fed89 = t570;
    *(uint64_t*)0x7fff001fed88 = v9012;

    // 0x18171312e: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x27;

    // 0x181713148: cmp r13d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171315a: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x26;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x9;
    *(uint8_t*)0x7fff001fee44 = 0x2a;
    *(uint8_t*)0x7fff001fee43 = 0x2c;
    *(uint8_t*)0x7fff001fee42 = 0x85;
    *(uint8_t*)0x7fff001fee41 = 0xd8;
    *(uint64_t*)0x7fff001fee40 = v9270;

    // 0x181713164: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t571;
    *(uint8_t*)0x7fff001fee7e = t572;
    *(uint8_t*)0x7fff001fee7d = t573;
    *(uint8_t*)0x7fff001fee7c = t574;
    *(uint8_t*)0x7fff001fee7b = t575;
    *(uint8_t*)0x7fff001fee7a = t576;
    *(uint8_t*)0x7fff001fee79 = t577;
    *(uint64_t*)0x7fff001fee78 = v9283;

    // 0x181713168: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t578;
    *(uint8_t*)0x7fff001feebe = t579;
    *(uint8_t*)0x7fff001feebd = t580;
    *(uint8_t*)0x7fff001feebc = t581;
    *(uint8_t*)0x7fff001feebb = t582;
    *(uint8_t*)0x7fff001feeba = t583;
    *(uint8_t*)0x7fff001feeb9 = t584;
    *(uint64_t*)0x7fff001feeb8 = v9194;

    // 0x18171324b: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t585;
    *(uint8_t*)0x7fff001feec6 = t586;
    *(uint8_t*)0x7fff001feec5 = t587;
    *(uint8_t*)0x7fff001feec4 = t588;
    *(uint8_t*)0x7fff001feec3 = t589;
    *(uint8_t*)0x7fff001feec2 = t590;
    *(uint8_t*)0x7fff001feec1 = t591;
    *(uint64_t*)0x7fff001feec0 = v9598;

    // 0x181713252: or qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8520;

    // 0x1817132a5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t592;
    *(uint8_t*)0x7fff001fee16 = t593;
    *(uint8_t*)0x7fff001fee15 = t594;
    *(uint8_t*)0x7fff001fee14 = t595;
    *(uint8_t*)0x7fff001fee13 = t596;
    *(uint8_t*)0x7fff001fee12 = t597;
    *(uint8_t*)0x7fff001fee11 = t598;
    *(uint64_t*)0x7fff001fee10 = v9667;

    // 0x1817132f0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v9740;

    // 0x181713302: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9769;

    // 0x181713330: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9824;

    // 0x181713349: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t599;
    *(uint8_t*)0x7fff001fedde = t600;
    *(uint8_t*)0x7fff001feddd = t601;
    *(uint8_t*)0x7fff001feddc = t602;
    *(uint8_t*)0x7fff001feddb = t603;
    *(uint8_t*)0x7fff001fedda = t604;
    *(uint8_t*)0x7fff001fedd9 = t605;
    *(uint64_t*)0x7fff001fedd8 = v9863;

    // 0x181713361: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9902;

    // 0x18171336b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t606;
    *(uint8_t*)0x7fff001fed9e = t607;
    *(uint8_t*)0x7fff001fed9d = t608;
    *(uint8_t*)0x7fff001fed9c = t609;
    *(uint8_t*)0x7fff001fed9b = t610;
    *(uint8_t*)0x7fff001fed9a = t611;
    *(uint8_t*)0x7fff001fed99 = t612;
    *(uint64_t*)0x7fff001fed98 = v9921;

    // 0x181713379: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9948;

    // 0x181713391: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9981;

    // 0x1817133c0: or qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10027;

    // 0x1817133e8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v10087;

    // 0x18171340c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10136;

    // 0x181713428: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10165;

    // 0x18171344e: mov qword ptr [r14 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t620;
    *(uint8_t*)0x7fff001feefe = t621;
    *(uint8_t*)0x7fff001feefd = t622;
    *(uint8_t*)0x7fff001feefc = t623;
    *(uint8_t*)0x7fff001feefb = t624;
    *(uint8_t*)0x7fff001feefa = t625;
    *(uint8_t*)0x7fff001feef9 = t626;
    *(uint64_t*)0x7fff001feef8 = v10203;

    // 0x1817134b0: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10363;

    // 0x1817134c5: mov qword ptr [r14 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10400;

    // 0x1817134e7: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t627;
    *(uint8_t*)0x7fff001fef66 = t628;
    *(uint8_t*)0x7fff001fef65 = t629;
    *(uint8_t*)0x7fff001fef64 = t630;
    *(uint8_t*)0x7fff001fef63 = t631;
    *(uint8_t*)0x7fff001fef62 = t632;
    *(uint8_t*)0x7fff001fef61 = t633;
    *(uint64_t*)0x7fff001fef60 = v10445;

    // 0x1817134fc: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t634;
    *(uint8_t*)0x7fff001fef7e = t635;
    *(uint8_t*)0x7fff001fef7d = t636;
    *(uint8_t*)0x7fff001fef7c = t637;
    *(uint8_t*)0x7fff001fef7b = t638;
    *(uint8_t*)0x7fff001fef7a = t639;
    *(uint8_t*)0x7fff001fef79 = t640;
    *(uint64_t*)0x7fff001fef78 = v10474;

    // 0x18171351b: mov qword ptr [r14 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v10509;

    // 0x181713533: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10530;

    // 0x18171354e: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t648;
    *(uint8_t*)0x7fff001fefe6 = t649;
    *(uint8_t*)0x7fff001fefe5 = t650;
    *(uint8_t*)0x7fff001fefe4 = t651;
    *(uint8_t*)0x7fff001fefe3 = t652;
    *(uint8_t*)0x7fff001fefe2 = t653;
    *(uint8_t*)0x7fff001fefe1 = t654;
    *(uint64_t*)0x7fff001fefe0 = v10561;

    // 0x181713569: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v10590;

    // 0x180401aae: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x180401ab3;

    // 0x180401abb: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x180401ac0;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t662;
    *(uint8_t*)0x7fff001feff6 = t663;
    *(uint8_t*)0x7fff001feff5 = t664;
    *(uint8_t*)0x7fff001feff4 = t665;
    *(uint8_t*)0x7fff001feff3 = t666;
    *(uint8_t*)0x7fff001feff2 = t667;
    *(uint8_t*)0x7fff001feff1 = t668;
    *(uint64_t*)0x7fff001feff0 = v10723;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t669;
    *(uint8_t*)0x7fff001fefee = t670;
    *(uint8_t*)0x7fff001fefed = t671;
    *(uint8_t*)0x7fff001fefec = t672;
    *(uint8_t*)0x7fff001fefeb = t673;
    *(uint8_t*)0x7fff001fefea = t674;
    *(uint8_t*)0x7fff001fefe9 = t675;
    *(uint64_t*)0x7fff001fefe8 = v10727;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t676;
    *(uint8_t*)0x7fff001fefe6 = t677;
    *(uint8_t*)0x7fff001fefe5 = t678;
    *(uint8_t*)0x7fff001fefe4 = t679;
    *(uint8_t*)0x7fff001fefe3 = t680;
    *(uint8_t*)0x7fff001fefe2 = t681;
    *(uint8_t*)0x7fff001fefe1 = t682;
    *(uint64_t*)0x7fff001fefe0 = v10747;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10737;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t683;
    *(uint8_t*)0x7fff001fefd6 = t684;
    *(uint8_t*)0x7fff001fefd5 = t685;
    *(uint8_t*)0x7fff001fefd4 = t686;
    *(uint8_t*)0x7fff001fefd3 = t687;
    *(uint8_t*)0x7fff001fefd2 = t688;
    *(uint8_t*)0x7fff001fefd1 = t689;
    *(uint64_t*)0x7fff001fefd0 = v10743;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t690;
    *(uint8_t*)0x7fff001fefce = t691;
    *(uint8_t*)0x7fff001fefcd = t692;
    *(uint8_t*)0x7fff001fefcc = t693;
    *(uint8_t*)0x7fff001fefcb = t694;
    *(uint8_t*)0x7fff001fefca = t695;
    *(uint8_t*)0x7fff001fefc9 = t696;
    *(uint64_t*)0x7fff001fefc8 = v10701;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t697;
    *(uint8_t*)0x7fff001fefc6 = t698;
    *(uint8_t*)0x7fff001fefc5 = t699;
    *(uint8_t*)0x7fff001fefc4 = t700;
    *(uint8_t*)0x7fff001fefc3 = t701;
    *(uint8_t*)0x7fff001fefc2 = t702;
    *(uint8_t*)0x7fff001fefc1 = t703;
    *(uint64_t*)0x7fff001fefc0 = v10735;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x34f86c756b08b708: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t704;
    *(uint8_t*)0x34f86c756b08b708 = t704;

    // 0x34f86c756b08b70a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t705;
    *(uint8_t*)0x34f86c756b08b708 = t705;

    // 0x34f86c756b08b70c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t706;
    *(uint8_t*)0x34f86c756b08b708 = t706;

    // 0x34f86c756b08b70e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t707;
    *(uint8_t*)0x34f86c756b08b708 = t707;

    // 0x34f86c756b08b710: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t708;
    *(uint8_t*)0x34f86c756b08b708 = t708;

    // 0x34f86c756b08b712: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t709;
    *(uint8_t*)0x34f86c756b08b708 = t709;

    // 0x34f86c756b08b714: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t710;
    *(uint8_t*)0x34f86c756b08b708 = t710;

    // 0x34f86c756b08b716: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t711;
    *(uint8_t*)0x34f86c756b08b708 = t711;

    // 0x34f86c756b08b718: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t712;
    *(uint8_t*)0x34f86c756b08b708 = t712;

    // 0x34f86c756b08b71a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t713;
    *(uint8_t*)0x34f86c756b08b708 = t713;

    // 0x34f86c756b08b71c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t714;
    *(uint8_t*)0x34f86c756b08b708 = t714;

    // 0x34f86c756b08b71e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t715;
    *(uint8_t*)0x34f86c756b08b708 = t715;

    // 0x34f86c756b08b720: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t716;
    *(uint8_t*)0x34f86c756b08b708 = t716;

    // 0x34f86c756b08b722: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t717;
    *(uint8_t*)0x34f86c756b08b708 = t717;

    // 0x34f86c756b08b724: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t718;
    *(uint8_t*)0x34f86c756b08b708 = t718;

    // 0x34f86c756b08b726: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t719;
    *(uint8_t*)0x34f86c756b08b708 = t719;

    // 0x34f86c756b08b728: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t720;
    *(uint8_t*)0x34f86c756b08b708 = t720;

    // 0x34f86c756b08b72a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t721;
    *(uint8_t*)0x34f86c756b08b708 = t721;

    // 0x34f86c756b08b72c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t722;
    *(uint8_t*)0x34f86c756b08b708 = t722;

    // 0x34f86c756b08b72e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t723;
    *(uint8_t*)0x34f86c756b08b708 = t723;

    // 0x34f86c756b08b730: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t724;
    *(uint8_t*)0x34f86c756b08b708 = t724;

    // 0x34f86c756b08b732: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t725;
    *(uint8_t*)0x34f86c756b08b708 = t725;

    // 0x34f86c756b08b734: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t726;
    *(uint8_t*)0x34f86c756b08b708 = t726;

    // 0x34f86c756b08b736: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t727;
    *(uint8_t*)0x34f86c756b08b708 = t727;

    // 0x34f86c756b08b738: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t728;
    *(uint8_t*)0x34f86c756b08b708 = t728;

    // 0x34f86c756b08b73a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t729;
    *(uint8_t*)0x34f86c756b08b708 = t729;

    // 0x34f86c756b08b73c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t730;
    *(uint8_t*)0x34f86c756b08b708 = t730;

    // 0x34f86c756b08b73e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t731;
    *(uint8_t*)0x34f86c756b08b708 = t731;

    // 0x34f86c756b08b740: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t732;
    *(uint8_t*)0x34f86c756b08b708 = t732;

    // 0x34f86c756b08b742: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t733;
    *(uint8_t*)0x34f86c756b08b708 = t733;

    // 0x34f86c756b08b744: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t734;
    *(uint8_t*)0x34f86c756b08b708 = t734;

    // 0x34f86c756b08b746: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t735;
    *(uint8_t*)0x34f86c756b08b708 = t735;

    // 0x34f86c756b08b748: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t736;
    *(uint8_t*)0x34f86c756b08b708 = t736;

    // 0x34f86c756b08b74a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t737;
    *(uint8_t*)0x34f86c756b08b708 = t737;

    // 0x34f86c756b08b74c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t738;
    *(uint8_t*)0x34f86c756b08b708 = t738;

    // 0x34f86c756b08b74e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t739;
    *(uint8_t*)0x34f86c756b08b708 = t739;

    // 0x34f86c756b08b750: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t740;
    *(uint8_t*)0x34f86c756b08b708 = t740;

    // 0x34f86c756b08b752: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t741;
    *(uint8_t*)0x34f86c756b08b708 = t741;

    // 0x34f86c756b08b754: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t742;
    *(uint8_t*)0x34f86c756b08b708 = t742;

    // 0x34f86c756b08b756: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t743;
    *(uint8_t*)0x34f86c756b08b708 = t743;

    // 0x34f86c756b08b758: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t744;
    *(uint8_t*)0x34f86c756b08b708 = t744;
```
