# Devirtualized pseudocode — chain driver_14038f7ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f7ed` |
| seed | `0x5c3c41d0126e26ab` |
| insns_emulated | `10000` |
| expected_insns | `1193` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d2466401140` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1117 |
| raw mem_writes | 18816 |
| stmts after lifting | 19933 |
| constant-only writes before fold | 18986 |
| constant-only writes after fold  | 18986 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 18355 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.52 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d2466401142
```

## CSE common sub-expressions

```
    t1 = (v5465 ^ v5461)
    t2 = (v5467 * v5461)
    t3 = (v5478 >> 0x3c)
    t4 = (v5487 >> 0x20)
    t5 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
    t6 = (v5496 ^ v5474)
    t7 = (v5523 * v5461)
    t8 = (v5536 ^ v5534)
    t9 = (v5538 * v5534)
   t10 = (v5549 >> 0x3c)
   t11 = (v5558 >> 0x20)
   t12 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
   t13 = (v5567 ^ v5545)
   t14 = (v5574 * v5534)
   t15 = (v5530 ^ v5581)
   t16 = (v5592 ^ v5585)
   t17 = (v5603 ^ v5601)
   t18 = (v5605 * v5601)
   t19 = (v5616 >> 0x3c)
   t20 = (v5625 >> 0x20)
   t21 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t22 = (v5634 ^ v5612)
   t23 = (v5641 * v5601)
   t24 = (v5648 ^ v5581)
   t25 = (v5659 ^ v5652)
   t26 = (v5661 | v5594)
   t27 = concat(0x0, ((v5694 == 1) ? 0x1 : 0x0))
   t28 = (v5700 ^ v5698)
   t29 = (v5702 * v5698)
   t30 = (v5713 >> 0x3c)
   t31 = (v5722 >> 0x20)
   t32 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t33 = (v5731 ^ v5709)
   t34 = (v5759 * v5698)
   t35 = (v5766 ^ v5581)
   t36 = concat(0x0, ((v5792 == 1) ? 0x1 : 0x0))
   t37 = (v5800 ^ v5798)
   t38 = (v5802 * v5798)
   t39 = (v5813 >> 0x3c)
   t40 = (v5822 >> 0x20)
   t41 = (v5824 >> (zext<64>(extract<7:0>(v5815)) & 0x3f))
   t42 = zext<?>(v5859)
   t43 = (v5831 ^ v5809)
   t44 = (v5878 * v5798)
   t45 = (v5885 ^ v5581)
   t46 = (v5889 - v5678)
   t47 = (v5904 + v5896)
   t48 = (v5918 ^ v5914)
   t49 = (v5920 * v5914)
   t50 = (v5931 >> 0x3c)
   t51 = (v5940 >> 0x20)
   t52 = (v5942 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
   t53 = (v5906 * v5860)
   t54 = (v5956 + v5678)
   t55 = (v5949 ^ v5927)
   t56 = (v5968 * v5914)
   t57 = (v5981 ^ v5979)
   t58 = (v5985 * v5979)
   t59 = (v5996 >> 0x3c)
   t60 = (v6005 >> 0x20)
   t61 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t62 = (v6014 ^ v5992)
   t63 = (v6021 * v5979)
   t64 = (v6028 ^ v5975)
   t65 = (v6041 ^ v6039)
   t66 = (v6043 * v6039)
   t67 = (v6054 >> 0x3c)
   t68 = (v6063 >> 0x20)
   t69 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
   t70 = (v6079 ^ v6032)
   t71 = (v6072 ^ v6050)
   t72 = (v6088 * v6039)
   t73 = (v6095 ^ v5975)
   t74 = (v6106 ^ v6099)
   t75 = (v6108 | v6081)
   t76 = (v6124 ^ v6122)
   t77 = (v6126 * v6122)
   t78 = (v6137 >> 0x3c)
   t79 = (v6146 >> 0x20)
   t80 = (v6148 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
   t81 = (v6155 ^ v6133)
   t82 = (v6162 * v6122)
   t83 = (v6169 ^ v5975)
   t84 = (v6180 ^ v6173)
   t85 = (v6200 - v5960)
   t86 = (v6182 | v6115)
   t87 = concat(0x0, ((v6239 == 1) ? 0x1 : 0x0))
   t88 = (v6258 ^ v6256)
   t89 = (v6260 * v6256)
   t90 = (v6271 >> 0x3c)
   t91 = (v6280 >> 0x20)
   t92 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t93 = (v6289 ^ v6267)
   t94 = (v6300 * v6256)
   t95 = (v6307 ^ v5975)
   t96 = (v5960 + v6223)
   t97 = (v6331 - v6329)
   t98 = (v6394 + v6333)
   t99 = zext<?>(v6468)
  t100 = zext<?>(v6471)
  t101 = (v6396 * v6472)
  t102 = (v6862 - v6329)
  t103 = (v6864 - v6492)
  t104 = (v6880 + v6872)
  t105 = (v6223 + v6492)
  t106 = (v6914 + v5960)
  t107 = (v6932 - v6924)
  t108 = (v7294 - v6329)
  t109 = (v7301 - v6492)
  t110 = (v7317 - v7070)
  t111 = (v7333 + v7325)
  t112 = (v5960 + v2792)
  t113 = (v7343 + v6914)
  t114 = (v7359 + v7070)
  t115 = (v7375 + v7367)
  t116 = (v7465 * v7467)
  t117 = (v7467 - v7473)
  t118 = (v7483 | v6210)
  t119 = (v7457 * v7485)
  t120 = (v7485 | v5860)
  t121 = (v7516 | v7496)
  t122 = (v7496 | v7514)
  t123 = (v7475 * v7530)
  t124 = (v7537 + v7473)
  t125 = (v7469 - v7541)
  t126 = (v7563 - v7541)
  t127 = (v7589 + v7573)
  t128 = (v7627 - v7625)
  t129 = (v7637 * v7629)
  t130 = (v7644 + v7625)
  t131 = (v7819 - v7492)
  t132 = (v7877 + v7821)
  t133 = (v7893 + v7799)
  t134 = -(v7893)
  t135 = (v7911 + v7901)
  t136 = (v7990 + v3086)
  t137 = (v7992 + v7986)
  t138 = (v8046 + v8040)
  t139 = zext<?>(v8121)
  t140 = zext<?>(v8131)
  t141 = (v8099 * v8132)
  t142 = zext<?>(v8149)
  t143 = -(v8143)
  t144 = -(zext<?>(v8232))
  t145 = (v8230 + v8207)
  t146 = ((v8238 + v8222) + zext<?>(v8248))
  t147 = (v8262 + v8246)
  t148 = ((v8272 + v8254) + zext<?>(v8266))
  t149 = (v8155 + zext<?>(v8292))
  t150 = zext<?>(v8342)
  t151 = -(v8340)
  t152 = -((v8348 + zext<?>(v8358)))
  t153 = (v8378 + v8290)
  t154 = ((v8374 + v8298) + zext<?>(v8384))
  t155 = (v8452 * v8454)
  t156 = (v8454 + v8460)
  t157 = (v8462 + v8444)
  t158 = (v8456 + v8444)
  t159 = (v7530 * v8470)
  t160 = (v8478 - v8486)
  t161 = (v8490 + v8460)
  t162 = (v8470 - v8486)
  t163 = (v8532 + v8486)
  t164 = (v8556 + v8548)
  t165 = (v8558 + v8528)
  t166 = (v8637 - v8629)
  t167 = (v8647 + v8639)
  t168 = (v8649 * v8657)
  t169 = (v8659 + v8629)
  t170 = (v8671 - v8663)
  t171 = (v8681 + v8673)
  t172 = (v8663 + v2792)
  t173 = (v8699 + v8691)
  t174 = (v8740 * v5860)
  t175 = (v8734 - v8748)
  t176 = (v8760 + v8752)
  t177 = (v8752 - v8770)
  t178 = (v8782 + v8774)
  t179 = (v8784 * v8657)
  t180 = (v8774 - v8792)
  t181 = (v8804 + v8796)
  t182 = (v8826 + v8818)
  t183 = (v8818 - v8836)
  t184 = (v8848 + v8840)
  t185 = (v8595 + v8748)
  t186 = (v8862 + v8770)
  t187 = (v8870 + v8792)
  t188 = (v8886 + v8836)
  t189 = (v8910 + v8902)
  t190 = (v8912 + v7425)
  t191 = zext<?>(v9008)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2805)
  t277 = extract<55:48>(v2805)
  t278 = extract<47:40>(v2805)
  t279 = extract<39:32>(v2805)
  t280 = extract<31:24>(v2805)
  t281 = extract<23:16>(v2805)
  t282 = extract<15:8>(v2805)
  t283 = extract<63:56>(v2978)
  t284 = extract<55:48>(v2978)
  t285 = extract<47:40>(v2978)
  t286 = extract<39:32>(v2978)
  t287 = extract<31:24>(v2978)
  t288 = extract<23:16>(v2978)
  t289 = extract<15:8>(v2978)
  t290 = extract<63:56>(v2993)
  t291 = extract<55:48>(v2993)
  t292 = extract<47:40>(v2993)
  t293 = extract<39:32>(v2993)
  t294 = extract<31:24>(v2993)
  t295 = extract<23:16>(v2993)
  t296 = extract<15:8>(v2993)
  t297 = extract<63:56>(v3006)
  t298 = extract<55:48>(v3006)
  t299 = extract<47:40>(v3006)
  t300 = extract<39:32>(v3006)
  t301 = extract<31:24>(v3006)
  t302 = extract<23:16>(v3006)
  t303 = extract<15:8>(v3006)
  t304 = extract<63:56>(v3032)
  t305 = extract<55:48>(v3032)
  t306 = extract<47:40>(v3032)
  t307 = extract<39:32>(v3032)
  t308 = extract<31:24>(v3032)
  t309 = extract<23:16>(v3032)
  t310 = extract<15:8>(v3032)
  t311 = extract<63:56>(v3060)
  t312 = extract<55:48>(v3060)
  t313 = extract<47:40>(v3060)
  t314 = extract<39:32>(v3060)
  t315 = extract<31:24>(v3060)
  t316 = extract<23:16>(v3060)
  t317 = extract<15:8>(v3060)
  t318 = extract<63:56>(v3073)
  t319 = extract<55:48>(v3073)
  t320 = extract<47:40>(v3073)
  t321 = extract<39:32>(v3073)
  t322 = extract<31:24>(v3073)
  t323 = extract<23:16>(v3073)
  t324 = extract<15:8>(v3073)
  t325 = extract<63:56>(v3086)
  t326 = extract<55:48>(v3086)
  t327 = extract<47:40>(v3086)
  t328 = extract<39:32>(v3086)
  t329 = extract<31:24>(v3086)
  t330 = extract<23:16>(v3086)
  t331 = extract<15:8>(v3086)
  t332 = extract<63:56>(v3099)
  t333 = extract<55:48>(v3099)
  t334 = extract<47:40>(v3099)
  t335 = extract<39:32>(v3099)
  t336 = extract<31:24>(v3099)
  t337 = extract<23:16>(v3099)
  t338 = extract<15:8>(v3099)
  t339 = extract<63:56>(v3138)
  t340 = extract<55:48>(v3138)
  t341 = extract<47:40>(v3138)
  t342 = extract<39:32>(v3138)
  t343 = extract<31:24>(v3138)
  t344 = extract<23:16>(v3138)
  t345 = extract<15:8>(v3138)
  t346 = extract<63:56>(v3058)
  t347 = extract<55:48>(v3058)
  t348 = extract<47:40>(v3058)
  t349 = extract<39:32>(v3058)
  t350 = extract<31:24>(v3058)
  t351 = extract<23:16>(v3058)
  t352 = extract<15:8>(v3058)
  t353 = extract<63:56>(v3536)
  t354 = extract<55:48>(v3536)
  t355 = extract<47:40>(v3536)
  t356 = extract<39:32>(v3536)
  t357 = extract<31:24>(v3536)
  t358 = extract<23:16>(v3536)
  t359 = extract<15:8>(v3536)
  t360 = (v5770 - v5777)
  t361 = (extract<31:0>(v5796) & extract<31:0>(v5696))
  t362 = extract<63:56>(v5860)
  t363 = extract<55:48>(v5860)
  t364 = extract<47:40>(v5860)
  t365 = extract<39:32>(v5860)
  t366 = extract<31:24>(v5859)
  t367 = extract<23:16>(v5859)
  t368 = extract<15:8>(v5859)
  t369 = extract<63:56>(v6311)
  t370 = extract<55:48>(v6311)
  t371 = extract<47:40>(v6311)
  t372 = extract<39:32>(v6311)
  t373 = extract<31:24>(v6311)
  t374 = extract<23:16>(v6311)
  t375 = extract<15:8>(v6311)
  t376 = extract<63:56>(v6329)
  t377 = extract<55:48>(v6329)
  t378 = extract<47:40>(v6329)
  t379 = extract<39:32>(v6329)
  t380 = extract<31:24>(v6329)
  t381 = extract<23:16>(v6329)
  t382 = extract<15:8>(v6329)
  t383 = extract<31:0>(v6243)
  t384 = (v6468 & 0x1)
  t385 = extract<63:56>(v6472)
  t386 = extract<55:48>(v6472)
  t387 = extract<47:40>(v6472)
  t388 = extract<39:32>(v6472)
  t389 = extract<31:24>(v6471)
  t390 = extract<23:16>(v6471)
  t391 = extract<15:8>(v6471)
  t392 = extract<63:56>(v6492)
  t393 = extract<55:48>(v6492)
  t394 = extract<47:40>(v6492)
  t395 = extract<39:32>(v6492)
  t396 = extract<31:24>(v6492)
  t397 = extract<23:16>(v6492)
  t398 = extract<15:8>(v6492)
  t399 = extract<63:56>(v7425)
  t400 = extract<55:48>(v7425)
  t401 = extract<47:40>(v7425)
  t402 = extract<39:32>(v7425)
  t403 = extract<31:24>(v7425)
  t404 = extract<23:16>(v7425)
  t405 = extract<15:8>(v7425)
  t406 = extract<63:56>(v7433)
  t407 = extract<55:48>(v7433)
  t408 = extract<47:40>(v7433)
  t409 = extract<39:32>(v7433)
  t410 = extract<31:24>(v7433)
  t411 = extract<23:16>(v7433)
  t412 = extract<15:8>(v7433)
  t413 = extract<63:56>(v7593)
  t414 = extract<55:48>(v7593)
  t415 = extract<47:40>(v7593)
  t416 = extract<39:32>(v7593)
  t417 = extract<31:24>(v7593)
  t418 = extract<23:16>(v7593)
  t419 = extract<15:8>(v7593)
  t420 = extract<63:56>(v7690)
  t421 = extract<55:48>(v7690)
  t422 = extract<47:40>(v7690)
  t423 = extract<39:32>(v7690)
  t424 = extract<31:24>(v7690)
  t425 = extract<23:16>(v7690)
  t426 = extract<15:8>(v7690)
  t427 = extract<63:56>(v7915)
  t428 = extract<55:48>(v7915)
  t429 = extract<47:40>(v7915)
  t430 = extract<39:32>(v7915)
  t431 = extract<31:24>(v7915)
  t432 = extract<23:16>(v7915)
  t433 = extract<15:8>(v7915)
  t434 = (extract<31:0>(v8117) | 0x15d7d275)
  t435 = (v8121 & 0x1)
  t436 = extract<63:56>(v8054)
  t437 = extract<55:48>(v8054)
  t438 = extract<47:40>(v8054)
  t439 = extract<39:32>(v8054)
  t440 = extract<31:24>(v8054)
  t441 = extract<23:16>(v8054)
  t442 = extract<15:8>(v8054)
  t443 = extract<63:56>(v8382)
  t444 = extract<55:48>(v8382)
  t445 = extract<47:40>(v8382)
  t446 = extract<39:32>(v8382)
  t447 = extract<31:24>(v8382)
  t448 = extract<23:16>(v8382)
  t449 = extract<15:8>(v8382)
  t450 = extract<63:56>(v8390)
  t451 = extract<55:48>(v8390)
  t452 = extract<47:40>(v8390)
  t453 = extract<39:32>(v8390)
  t454 = extract<31:24>(v8390)
  t455 = extract<23:16>(v8390)
  t456 = extract<15:8>(v8390)
  t457 = extract<63:56>(v8566)
  t458 = extract<55:48>(v8566)
  t459 = extract<47:40>(v8566)
  t460 = extract<39:32>(v8566)
  t461 = extract<31:24>(v8566)
  t462 = extract<23:16>(v8566)
  t463 = extract<15:8>(v8566)
  t464 = extract<63:56>(v8713)
  t465 = extract<55:48>(v8713)
  t466 = extract<47:40>(v8713)
  t467 = extract<39:32>(v8713)
  t468 = extract<31:24>(v8713)
  t469 = extract<23:16>(v8713)
  t470 = extract<15:8>(v8713)
  t471 = concat(v8423, v8424, v8425, v8426, v8427, v8428, v8429, v8430, v8412, v8413, v8414, v8415, v8416, v8417, v8418, v8419)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ed9785: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ade0ee: mov rbp, rsp
    rbp = v2770;

    // 0x142ade0f8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ade103: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ade10f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142ade117: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142ade182: mov rax, r9
    rax = v2923;

    // 0x142ade195: or r10, rsi
    r10 = v2848;

    // 0x142ade198: imul rcx, r10
    rcx = v2943;

    // 0x142ade1a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142ade1b3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x142ade1bf: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x142ade1cb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142ade1da: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142ade1e6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142ade1f2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142ade1fa: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142ade209: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142ade215: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x142ade224: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142ade251: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142ade27b: mov rdi, r9
    rdi = v2923;

    // 0x142ade28e: imul r8, r10
    r8 = v3185;

    // 0x142ade2b3: mov rdi, r9
    rdi = v2923;

    // 0x142ade2c6: imul r8, r10
    r8 = v3247;

    // 0x142ade2eb: mov rsi, r9
    rsi = v2923;

    // 0x142ade2fe: imul rdi, r10
    rdi = v3309;

    // 0x142ade323: mov rdx, r9
    rdx = v2923;

    // 0x142ade336: imul rsi, r10
    rsi = v3371;

    // 0x142ade35b: mov rdx, r9
    rdx = v2923;

    // 0x142ade36e: imul rsi, r10
    rsi = v3433;

    // 0x142ade393: mov rdx, r9
    rdx = v2923;

    // 0x142ade3aa: imul rsi, r10
    rsi = v3495;

    // 0x142ade3be: mov rax, qword ptr [rbp - 0x18]
    rax = v3073;

    // 0x142ade3d7: mov rcx, r9
    rcx = v2923;

    // 0x142ade3ea: imul rdx, r10
    rdx = v3581;

    // 0x142ade466: mov rdi, rcx
    rdi = v3702;

    // 0x142ade469: mov r9, rcx
    r9 = v3702;

    // 0x142ade46c: xor rdi, rsi
    rdi = v3704;

    // 0x142ade473: mov rcx, rdi
    rcx = v3717;

    // 0x142ade47a: mov rdx, rdi
    rdx = v3717;

    // 0x142ade491: mov r8, r9
    r8 = v3708;

    // 0x142ade494: mov r10, r9
    r10 = v3708;

    // 0x142ade497: xor r8, rdi
    r8 = v3753;

    // 0x142ade49e: mov rcx, r8
    rcx = v3766;

    // 0x142ade4a5: mov r9, r8
    r9 = v3766;

    // 0x142ade4c7: mov rdi, r10
    rdi = v3757;

    // 0x142ade4ca: mov r13, r10
    r13 = v3757;

    // 0x142ade4d4: xor rdi, rsi
    rdi = v3817;

    // 0x142ade4db: mov rcx, rdi
    rcx = v3841;

    // 0x142ade4e2: mov r8, rdi
    r8 = v3841;

    // 0x142ade503: mov r10, r9
    r10 = v3806;

    // 0x142ade517: mov rsi, r14
    rsi = v2818;

    // 0x142ade52e: imul r11, qword ptr [rbp - 0x10]
    r11 = v3652;

    // 0x142ade544: mov r11, qword ptr [rbp - 0x20]
    r11 = v2820;

    // 0x142ade553: or r9, rcx
    r9 = v3872;

    // 0x142ade564: mov r9, r13
    r9 = v3821;

    // 0x142ade567: xor r9, r8
    r9 = v4025;

    // 0x142ade56e: mov rcx, r9
    rcx = v4036;

    // 0x142ade575: mov rbx, r9
    rbx = v4036;

    // 0x142ade57c: shr rbx, cl
    rbx = v4051;

    // 0x142ade5a0: mov rdi, rcx
    rdi = v4097;

    // 0x142ade5b4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3019;

    // 0x142ade5c1: imul r15, rdi
    r15 = v4001;

    // 0x142ade5d8: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2878;

    // 0x142ade5df: imul rsi, rbx
    rsi = v4158;

    // 0x142ade609: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2848;

    // 0x142ade60d: imul rdx, rcx
    rdx = v4207;

    // 0x142ade638: mov rsi, rcx
    rsi = v4283;

    // 0x142ade640: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3045;

    // 0x142ade644: mov rdx, rdi
    rdx = v4295;

    // 0x142ade658: mov r9, r8
    r9 = v4320;

    // 0x142ade666: mov rcx, rax
    rcx = v4333;

    // 0x142ade678: add rcx, r10
    rcx = v4346;

    // 0x142ade67b: mov r10, rcx
    r10 = v4361;

    // 0x142ade67e: add rcx, r9
    rcx = v4326;

    // 0x142ade681: imul rsi, rbx
    rsi = v4291;

    // 0x142ade6e5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3671;

    // 0x142ade6ec: mov r11, qword ptr [rbp - 0x78]
    r11 = v3963;

    // 0x142ade6f4: mov rsi, r9
    rsi = v4403;

    // 0x142ade709: mov r11, qword ptr [rbp - 0x28]
    r11 = v3045;

    // 0x142ade7fd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4379;

    // 0x142ade808: mov rdx, rcx
    rdx = v4985;

    // 0x142ade825: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5005;

    // 0x142ade837: mov r12, qword ptr [rbp - 0x20]
    r12 = v2820;

    // 0x142ade83e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2923;

    // 0x142ade842: mov rdx, r10
    rdx = v5046;

    // 0x142ade855: mov r9, qword ptr [rbp - 0x10]
    r9 = v2951;

    // 0x142ade859: imul rsi, r9
    rsi = v5060;

    // 0x142ade85d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2818;

    // 0x142ade8d0: mov r8, r10
    r8 = v5046;

    // 0x142ade8d3: mov rcx, r10
    rcx = v5046;

    // 0x142ade8e6: imul rdx, r9
    rdx = v5206;

    // 0x142ade90c: mov rax, r10
    rax = v5046;

    // 0x142ade91f: imul rcx, r9
    rcx = v5276;

    // 0x142ade946: imul rcx, r9
    rcx = v5323;

    // 0x142ade95d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3019;

    // 0x142ade97e: imul rsi, r9
    rsi = v5382;

    // 0x142ade98c: mov r10, qword ptr [rbp - 0x90]
    r10 = v3757;

    // 0x142ade993: xor r10, rdi
    r10 = v5394;

    // 0x142ade99a: mov rcx, r10
    rcx = v5405;

    // 0x142ade9a1: mov r9, r10
    r9 = v5405;

    // 0x142ade9c2: mov r14, qword ptr [rbp - 0x48]
    r14 = v3006;

    // 0x142ade9c6: mov r8, r14
    r8 = v5463;

    // 0x142ade9c9: xor r8, rsi
    r8 = t1;

    // 0x142ade9cc: imul r8, rsi
    r8 = t2;

    // 0x142ade9d0: mov rcx, r8
    rcx = v5474;

    // 0x142ade9d3: shr rcx, 0x3c
    rcx = t3;

    // 0x142ade9d7: mov rdi, r8
    rdi = v5474;

    // 0x142ade9da: shr rdi, 0x20
    rdi = t4;

    // 0x142ade9de: shr rdi, cl
    rdi = t5;

    // 0x142ade9e5: mov rbx, r9
    rbx = v5503;

    // 0x142ade9ef: xor rdi, r8
    rdi = t6;

    // 0x142ade9f2: imul rdi, rsi
    rdi = t7;

    // 0x142adea00: mov r9, r14
    r9 = v5463;

    // 0x142adea03: xor r9, r8
    r9 = t8;

    // 0x142adea06: imul r9, r8
    r9 = t9;

    // 0x142adea0a: mov rcx, r9
    rcx = v5545;

    // 0x142adea0d: shr rcx, 0x3c
    rcx = t10;

    // 0x142adea11: mov rsi, r9
    rsi = v5545;

    // 0x142adea14: shr rsi, 0x20
    rsi = t11;

    // 0x142adea18: shr rsi, cl
    rsi = t12;

    // 0x142adea1b: xor rsi, r9
    rsi = t13;

    // 0x142adea1e: imul rsi, r8
    rsi = t14;

    // 0x142adea22: xor rdi, rsi
    rdi = t15;

    // 0x142adea2f: xor r8, rdi
    r8 = t16;

    // 0x142adea3c: mov r9, r14
    r9 = v5463;

    // 0x142adea3f: xor r9, rdi
    r9 = t17;

    // 0x142adea42: imul r9, rdi
    r9 = t18;

    // 0x142adea46: mov rcx, r9
    rcx = v5612;

    // 0x142adea49: shr rcx, 0x3c
    rcx = t19;

    // 0x142adea4d: mov r10, r9
    r10 = v5612;

    // 0x142adea50: shr r10, 0x20
    r10 = t20;

    // 0x142adea54: shr r10, cl
    r10 = t21;

    // 0x142adea57: xor r10, r9
    r10 = t22;

    // 0x142adea5a: imul r10, rdi
    r10 = t23;

    // 0x142adea5e: xor r10, rsi
    r10 = t24;

    // 0x142adea6b: xor rcx, r10
    rcx = t25;

    // 0x142adea7b: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5670;

    // 0x142adea82: or rcx, r8
    rcx = t26;

    // 0x142adea85: sete bl
    rbx = t27;

    // 0x142adea92: mov r9, r14
    r9 = v5463;

    // 0x142adea95: xor r9, r8
    r9 = t28;

    // 0x142adea98: imul r9, r8
    r9 = t29;

    // 0x142adea9c: mov rcx, r9
    rcx = v5709;

    // 0x142adea9f: shr rcx, 0x3c
    rcx = t30;

    // 0x142adeaa3: mov r10, r9
    r10 = v5709;

    // 0x142adeaa6: shr r10, 0x20
    r10 = t31;

    // 0x142adeaaa: shr r10, cl
    r10 = t32;

    // 0x142adeabc: xor r10, r9
    r10 = t33;

    // 0x142adeabf: imul r10, r8
    r10 = t34;

    // 0x142adeac3: xor r10, rsi
    r10 = t35;

    // 0x142adead5: sete dl
    rdx = t36;

    // 0x142adead8: mov r9, rdx
    r9 = v5794;

    // 0x142adeae5: mov r10, r14
    r10 = v5463;

    // 0x142adeae8: xor r10, rdx
    r10 = t37;

    // 0x142adeaeb: imul r10, rdx
    r10 = t38;

    // 0x142adeaef: mov rcx, r10
    rcx = v5809;

    // 0x142adeaf2: shr rcx, 0x3c
    rcx = t39;

    // 0x142adeaf6: mov r8, r10
    r8 = v5809;

    // 0x142adeaf9: shr r8, 0x20
    r8 = t40;

    // 0x142adeafd: shr r8, cl
    r8 = t41;

    // 0x142adeb0f: and r9d, ebx
    r9 = t42;

    // 0x142adeb16: xor r8, r10
    r8 = t43;

    // 0x142adeb19: imul r8, rdx
    r8 = t44;

    // 0x142adeb1d: xor r8, rsi
    r8 = t45;

    // 0x142adeb20: sub r8, rdi
    r8 = t46;

    // 0x142adeb2d: add r15, r8
    r15 = t47;

    // 0x142adeb3a: mov r8, qword ptr [rbp - 0x40]
    r8 = v3032;

    // 0x142adeb3e: mov rsi, r8
    rsi = v5916;

    // 0x142adeb41: xor rsi, rdx
    rsi = t48;

    // 0x142adeb44: imul rsi, rdx
    rsi = t49;

    // 0x142adeb48: mov rcx, rsi
    rcx = v5927;

    // 0x142adeb4b: shr rcx, 0x3c
    rcx = t50;

    // 0x142adeb4f: mov rax, rsi
    rax = v5927;

    // 0x142adeb52: shr rax, 0x20
    rax = t51;

    // 0x142adeb56: shr rax, cl
    rax = t52;

    // 0x142adeb59: imul r15, r9
    r15 = t53;

    // 0x142adeb5d: add r15, rdi
    r15 = t54;

    // 0x142adeb60: xor rax, rsi
    rax = t55;

    // 0x142adeb63: imul rax, rdx
    rax = t56;

    // 0x142adeb71: mov rdi, r8
    rdi = v5916;

    // 0x142adeb74: mov r9, r8
    r9 = v5916;

    // 0x142adeb77: xor rdi, rsi
    rdi = t57;

    // 0x142adeb7a: imul rdi, rsi
    rdi = t58;

    // 0x142adeb7e: mov rcx, rdi
    rcx = v5992;

    // 0x142adeb81: shr rcx, 0x3c
    rcx = t59;

    // 0x142adeb85: mov rdx, rdi
    rdx = v5992;

    // 0x142adeb88: shr rdx, 0x20
    rdx = t60;

    // 0x142adeb8c: shr rdx, cl
    rdx = t61;

    // 0x142adeb8f: xor rdx, rdi
    rdx = t62;

    // 0x142adeb92: imul rdx, rsi
    rdx = t63;

    // 0x142adeb96: xor rdx, rax
    rdx = t64;

    // 0x142adeba3: mov rdi, r8
    rdi = v5916;

    // 0x142adeba6: xor rdi, rsi
    rdi = t65;

    // 0x142adeba9: imul rdi, rsi
    rdi = t66;

    // 0x142adebad: mov rcx, rdi
    rcx = v6050;

    // 0x142adebb0: shr rcx, 0x3c
    rcx = t67;

    // 0x142adebb4: mov r8, rdi
    r8 = v6050;

    // 0x142adebb7: shr r8, 0x20
    r8 = t68;

    // 0x142adebbb: shr r8, cl
    r8 = t69;

    // 0x142adebc8: xor rcx, rdx
    rcx = t70;

    // 0x142adebcb: xor r8, rdi
    r8 = t71;

    // 0x142adebce: imul r8, rsi
    r8 = t72;

    // 0x142adebd2: xor r8, rax
    r8 = t73;

    // 0x142adebdf: xor rdx, r8
    rdx = t74;

    // 0x142adebe2: or rdx, rcx
    rdx = t75;

    // 0x142adebef: mov rdi, r9
    rdi = v5983;

    // 0x142adebf2: xor rdi, rsi
    rdi = t76;

    // 0x142adebf5: imul rdi, rsi
    rdi = t77;

    // 0x142adebf9: mov rcx, rdi
    rcx = v6133;

    // 0x142adebfc: shr rcx, 0x3c
    rcx = t78;

    // 0x142adec00: mov r8, rdi
    r8 = v6133;

    // 0x142adec03: shr r8, 0x20
    r8 = t79;

    // 0x142adec07: shr r8, cl
    r8 = t80;

    // 0x142adec0a: xor r8, rdi
    r8 = t81;

    // 0x142adec0d: imul r8, rsi
    r8 = t82;

    // 0x142adec11: xor r8, rax
    r8 = t83;

    // 0x142adec1e: xor rcx, r8
    rcx = t84;

    // 0x142adec21: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2878;

    // 0x142adec37: sub r14, r15
    r14 = t85;

    // 0x142adec41: imul r14, rsi
    r14 = v6202;

    // 0x142adec47: or rcx, rdx
    rcx = t86;

    // 0x142adec4a: sete sil
    rsi = t87;

    // 0x142adec4e: mov r12, rsi
    r12 = v6241;

    // 0x142adec62: mov rsi, r9
    rsi = v5983;

    // 0x142adec65: xor rsi, rdx
    rsi = t88;

    // 0x142adec68: imul rsi, rdx
    rsi = t89;

    // 0x142adec6c: mov rcx, rsi
    rcx = v6267;

    // 0x142adec6f: shr rcx, 0x3c
    rcx = t90;

    // 0x142adec73: mov r8, rsi
    r8 = v6267;

    // 0x142adec76: shr r8, 0x20
    r8 = t91;

    // 0x142adec7a: shr r8, cl
    r8 = t92;

    // 0x142adec8b: xor r8, rsi
    r8 = t93;

    // 0x142adec8e: imul r8, rdx
    r8 = t94;

    // 0x142adec92: xor r8, rax
    r8 = t95;

    // 0x142adec99: lea r13, [r15 + r14]
    r13 = t96;

    // 0x142adec9d: mov rdx, r8
    rdx = v6311;

    // 0x142adeca0: sub rdx, r13
    rdx = t97;

    // 0x142adecb1: mov r8, rcx
    r8 = v6298;

    // 0x142adecb4: mov r10, rcx
    r10 = v6298;

    // 0x142adecbe: mov rcx, r10
    rcx = v6365;

    // 0x142adecc5: mov rax, r10
    rax = v6365;

    // 0x142adecd9: add rbx, rdx
    rbx = t98;

    // 0x142adeced: mov rsi, r8
    rsi = v6354;

    // 0x142adecf0: mov r9, r8
    r9 = v6354;

    // 0x142adecfa: mov rcx, rsi
    rcx = v6428;

    // 0x142aded01: mov r10, rsi
    r10 = v6428;

    // 0x142aded12: mov ecx, r12d
    rcx = t99;

    // 0x142aded15: and ecx, edi
    rcx = t100;

    // 0x142aded1b: mov r8, rdi
    r8 = v6189;

    // 0x142aded1e: imul rbx, rcx
    rbx = t101;

    // 0x142aded44: mov rdi, rdx
    rdi = v6540;

    // 0x142aded58: mov rsi, r9
    rsi = v6419;

    // 0x142aded5b: mov r11, r9
    r11 = v6419;

    // 0x142aded65: mov rcx, rsi
    rcx = v6568;

    // 0x142aded6c: mov r10, rsi
    r10 = v6568;

    // 0x142adedab: mov rsi, r11
    rsi = v6559;

    // 0x142adedbc: mov rcx, rsi
    rcx = v6673;

    // 0x142adedc3: mov r10, rsi
    r10 = v6673;

    // 0x142adedca: shr r10, cl
    r10 = v6688;

    // 0x142adee18: mov rcx, r11
    rcx = v6793;

    // 0x142adee1f: mov rdi, r11
    rdi = v6793;

    // 0x142adee3b: mov rcx, rdi
    rcx = v6833;

    // 0x142adee3e: sub rcx, r13
    rcx = t102;

    // 0x142adee41: sub rcx, rbx
    rcx = t103;

    // 0x142adee4e: add r8, rcx
    r8 = t104;

    // 0x142adee60: add r14, rbx
    r14 = t105;

    // 0x142adee63: lea rax, [r14 + r15]
    rax = t106;

    // 0x142adee67: add rax, r8
    rax = v6922;

    // 0x142adee74: sub r9, rax
    r9 = t107;

    // 0x142adee81: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3045;

    // 0x142adee85: mov r12, rbx
    r12 = v6944;

    // 0x142adee88: xor r12, r11
    r12 = v6942;

    // 0x142adee8f: mov rcx, r12
    rcx = v6955;

    // 0x142adee96: mov rsi, r12
    rsi = v6955;

    // 0x142adeeaa: mov rdx, rbx
    rdx = v6944;

    // 0x142adeead: xor rdx, rdi
    rdx = v6984;

    // 0x142adeeb4: mov rcx, rdx
    rcx = v6995;

    // 0x142adeebb: mov rax, rdx
    rax = v6995;

    // 0x142adeed3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2848;

    // 0x142adeee4: imul r9, rcx
    r9 = v6934;

    // 0x142adef0a: mov rdx, rbx
    rdx = v6944;

    // 0x142adef0d: xor rdx, rax
    rdx = v7097;

    // 0x142adef14: mov rcx, rdx
    rcx = v7108;

    // 0x142adef1b: mov rdi, rdx
    rdi = v7108;

    // 0x142adef22: shr rdi, cl
    rdi = v7123;

    // 0x142adef4e: mov rdx, rbx
    rdx = v6944;

    // 0x142adef51: xor rdx, rax
    rdx = v7171;

    // 0x142adef58: mov rcx, rdx
    rcx = v7182;

    // 0x142adef5f: mov rdi, rdx
    rdi = v7182;

    // 0x142adef66: shr rdi, cl
    rdi = v7197;

    // 0x142adef92: xor rbx, rax
    rbx = v7245;

    // 0x142adef99: mov rcx, rbx
    rcx = v7254;

    // 0x142adefa0: mov rdi, rbx
    rdi = v7254;

    // 0x142adefb4: sub rdi, qword ptr [rbp - 0x60]
    rdi = t108;

    // 0x142adefb8: sub rdi, qword ptr [rbp - 0x58]
    rdi = t109;

    // 0x142adefbc: sub rdi, r8
    rdi = v7309;

    // 0x142adefbf: sub rdi, r9
    rdi = t110;

    // 0x142adefcc: add rax, rdi
    rax = t111;

    // 0x142adefcf: add r15, qword ptr [rbp - 0xd0]
    r15 = t112;

    // 0x142adefd6: add r15, r14
    r15 = t113;

    // 0x142adefd9: add r15, r8
    r15 = v7351;

    // 0x142adefdc: add r15, r9
    r15 = t114;

    // 0x142adefe9: add rdx, r15
    rdx = t115;

    // 0x142adeffd: mov r14, rcx
    r14 = v7401;

    // 0x142adf004: add rdx, rax
    rdx = v7377;

    // 0x142adf007: mov r9, rdx
    r9 = v7425;

    // 0x142adf033: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x142adf03a: imul rcx, rdi
    rcx = t116;

    // 0x142adf03e: mov r8, qword ptr [rbp - 0x110]
    r8 = v3060;

    // 0x142adf045: sub rdi, r8
    rdi = t117;

    // 0x142adf048: mov r13, qword ptr [rbp - 0x40]
    r13 = v6472;

    // 0x142adf04c: or r13, qword ptr [rbp - 0x48]
    r13 = t118;

    // 0x142adf050: imul rax, r13
    rax = t119;

    // 0x142adf054: or r13, qword ptr [rbp - 0x10]
    r13 = t120;

    // 0x142adf058: or r14, qword ptr [rbp - 0x38]
    r14 = v7057;

    // 0x142adf05c: mov rdx, r14
    rdx = v7503;

    // 0x142adf05f: mov r15, r14
    r15 = v7503;

    // 0x142adf062: mov r10, qword ptr [rbp - 0x18]
    r10 = v4097;

    // 0x142adf069: or rdx, r13
    rdx = t121;

    // 0x142adf06c: or r13, r10
    r13 = t122;

    // 0x142adf06f: imul rdi, r13
    rdi = t123;

    // 0x142adf073: add rdi, r8
    rdi = t124;

    // 0x142adf076: sub rcx, rdi
    rcx = t125;

    // 0x142adf079: mov r11, qword ptr [rbp - 0x30]
    r11 = v6892;

    // 0x142adf081: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3099;

    // 0x142adf088: sub rsi, rdi
    rsi = t126;

    // 0x142adf08b: add rdi, rcx
    rdi = v7541;

    // 0x142adf08e: sub rsi, rcx
    rsi = v7565;

    // 0x142adf091: imul rsi, r14
    rsi = v7581;

    // 0x142adf095: add rsi, rdi
    rsi = t127;

    // 0x142adf098: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x142adf0a8: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2993;

    // 0x142adf0af: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2978;

    // 0x142adf0b6: sub rcx, rsi
    rcx = t128;

    // 0x142adf0b9: or rdx, r11
    rdx = v7523;

    // 0x142adf0bc: imul rdx, rcx
    rdx = t129;

    // 0x142adf0ca: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6559;

    // 0x142adf0d1: mov r9, r10
    r9 = v7650;

    // 0x142adf0db: mov rcx, r9
    rcx = v7661;

    // 0x142adf0e2: mov r8, r9
    r8 = v7661;

    // 0x142adf0ec: add rdx, rsi
    rdx = t130;

    // 0x142adf105: mov rsi, r10
    rsi = v7650;

    // 0x142adf10f: mov rcx, rsi
    rcx = v7731;

    // 0x142adf116: mov rdx, rsi
    rdx = v7731;

    // 0x142adf14e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2818;

    // 0x142adf155: mov r8, r14
    r8 = v7799;

    // 0x142adf162: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3921;

    // 0x142adf169: sub rcx, rax
    rcx = t131;

    // 0x142adf16c: mov rbx, r14
    rbx = v7799;

    // 0x142adf191: add r8, rcx
    r8 = t132;

    // 0x142adf198: add r8, rax
    r8 = v7492;

    // 0x142adf19b: lea rax, [r8 + r14]
    rax = t133;

    // 0x142adf19f: neg r8
    r8 = t134;

    // 0x142adf1a2: imul r8, r15
    r8 = v7903;

    // 0x142adf1a6: add r8, rax
    r8 = t135;

    // 0x142adf1b1: mov rax, qword ptr [rbp - 0x28]
    rax = v3045;

    // 0x142adf1b5: mov r9, qword ptr [rbp - 0x78]
    r9 = v4965;

    // 0x142adf1b9: sub r9, rax
    r9 = v7936;

    // 0x142adf1bc: imul r9, r15
    r9 = v7938;

    // 0x142adf1c7: add r9, rax
    r9 = v7946;

    // 0x142adf1fd: add rcx, qword ptr [rbp - 0x120]
    rcx = t136;

    // 0x142adf204: add rcx, rdi
    rcx = t137;

    // 0x142adf207: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6760;

    // 0x142adf215: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2908;

    // 0x142adf21c: or rsi, r15
    rsi = v7512;

    // 0x142adf226: or rsi, rdi
    rsi = v8026;

    // 0x142adf229: imul rsi, rcx
    rsi = v8000;

    // 0x142adf23a: add r15, rsi
    r15 = t138;

    // 0x142adf23d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3125;

    // 0x142adf244: mov r8, rsi
    r8 = v8062;

    // 0x142adf24f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3112;

    // 0x142adf256: sbb rdi, r10
    rdi = v8074;

    // 0x142adf261: mov r11, qword ptr [rbp - 0x80]
    r11 = v5103;

    // 0x142adf265: sub r11, rsi
    r11 = v8097;

    // 0x142adf268: mov r14, qword ptr [rbp - 0x88]
    r14 = v5124;

    // 0x142adf26f: sbb r14, r10
    r14 = v8107;

    // 0x142adf272: mov r9, qword ptr [rbp - 0x100]
    r9 = v6241;

    // 0x142adf279: mov r12, qword ptr [rbp - 0x20]
    r12 = v2820;

    // 0x142adf27d: or r9d, r12d
    r9 = t139;

    // 0x142adf280: mov rax, qword ptr [rbp - 0xa0]
    rax = v2878;

    // 0x142adf287: and r9d, eax
    r9 = t140;

    // 0x142adf28e: imul r11, r9
    r11 = t141;

    // 0x142adf292: add rsi, r11
    rsi = v8143;

    // 0x142adf295: adc r10, r14
    r10 = t142;

    // 0x142adf2a6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6540;

    // 0x142adf2e7: sub r8, r11
    r8 = t143;

    // 0x142adf2ea: sbb rdi, r14
    rdi = t144;

    // 0x142adf2ed: add r8, rax
    r8 = t145;

    // 0x142adf2f0: adc rdi, rbx
    rdi = t146;

    // 0x142adf2fd: add rax, r8
    rax = t147;

    // 0x142adf30a: adc rdx, rdi
    rdx = t148;

    // 0x142adf315: add rsi, rax
    rsi = v8147;

    // 0x142adf318: adc r10, rdx
    r10 = t149;

    // 0x142adf327: mov r9, r12
    r9 = v8119;

    // 0x142adf330: add rax, r11
    rax = v8143;

    // 0x142adf333: adc rdx, r14
    rdx = t150;

    // 0x142adf336: neg rax
    rax = t151;

    // 0x142adf33f: sbb r8, rdx
    r8 = t152;

    // 0x142adf342: imul r8, rdi
    r8 = v8366;

    // 0x142adf346: imul rax, rdi
    rax = v8356;

    // 0x142adf34a: add rax, rsi
    rax = t153;

    // 0x142adf34d: adc r8, r10
    r8 = t154;

    // 0x142adf350: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x142adf37c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3921;

    // 0x142adf390: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3138;

    // 0x142adf397: imul rcx, rdi
    rcx = t155;

    // 0x142adf3a5: add rdi, rdx
    rdi = t156;

    // 0x142adf3a8: add rdi, rsi
    rdi = t157;

    // 0x142adf3ab: add rcx, rsi
    rcx = t158;

    // 0x142adf3ae: imul r13, rdi
    r13 = t159;

    // 0x142adf3b2: sub rcx, r13
    rcx = t160;

    // 0x142adf3b5: add rcx, rdx
    rcx = t161;

    // 0x142adf3b8: mov r10, qword ptr [rbp - 0x30]
    r10 = v6892;

    // 0x142adf3c0: sub rdi, r13
    rdi = t162;

    // 0x142adf3c3: sub rdi, rcx
    rdi = v8512;

    // 0x142adf3c6: imul rdi, qword ptr [rbp - 0x98]
    rdi = v8520;

    // 0x142adf3d5: add rax, r13
    rax = t163;

    // 0x142adf3d8: add rax, rcx
    rax = v8540;

    // 0x142adf3e5: add rcx, rax
    rcx = t164;

    // 0x142adf3e8: add rcx, rdi
    rcx = t165;

    // 0x142adf3fd: mov r9, qword ptr [rbp - 0x18]
    r9 = v4097;

    // 0x142adf401: imul rax, r9
    rax = v8585;

    // 0x142adf405: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3019;

    // 0x142adf40f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5503;

    // 0x142adf426: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6210;

    // 0x142adf42a: imul rdx, rdi
    rdx = v8615;

    // 0x142adf431: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6311;

    // 0x142adf435: sub rsi, rdx
    rsi = t166;

    // 0x142adf442: add rcx, rsi
    rcx = t167;

    // 0x142adf445: mov r8, qword ptr [rbp - 0x40]
    r8 = v6472;

    // 0x142adf449: imul rcx, r8
    rcx = t168;

    // 0x142adf44d: add rcx, rdx
    rcx = t169;

    // 0x142adf450: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6833;

    // 0x142adf454: sub rsi, rcx
    rsi = t170;

    // 0x142adf461: add rdx, rsi
    rdx = t171;

    // 0x142adf464: add rcx, qword ptr [rbp - 0xd0]
    rcx = t172;

    // 0x142adf475: add rsi, rcx
    rsi = t173;

    // 0x142adf47c: add rsi, rdx
    rsi = v8701;

    // 0x142adf491: imul rcx, r9
    rcx = v8732;

    // 0x142adf4a2: imul rdx, qword ptr [rbp - 0x10]
    rdx = t174;

    // 0x142adf4a7: sub rcx, rdx
    rcx = t175;

    // 0x142adf4b4: add rsi, rcx
    rsi = t176;

    // 0x142adf4b7: imul rsi, rdi
    rsi = v8762;

    // 0x142adf4bb: sub rcx, rsi
    rcx = t177;

    // 0x142adf4c8: add rdi, rcx
    rdi = t178;

    // 0x142adf4cb: imul rdi, r8
    rdi = t179;

    // 0x142adf4cf: sub rcx, rdi
    rcx = t180;

    // 0x142adf4dc: add r8, rcx
    r8 = t181;

    // 0x142adf4e3: sub rcx, r8
    rcx = v8796;

    // 0x142adf4f0: add r9, rcx
    r9 = t182;

    // 0x142adf4f3: imul r9, qword ptr [rbp - 0x38]
    r9 = v8828;

    // 0x142adf4f8: sub rcx, r9
    rcx = t183;

    // 0x142adf505: add r10, rcx
    r10 = t184;

    // 0x142adf50d: add rax, rdx
    rax = t185;

    // 0x142adf510: add rax, rsi
    rax = t186;

    // 0x142adf513: add rax, rdi
    rax = t187;

    // 0x142adf516: add rax, r8
    rax = v8878;

    // 0x142adf519: add rax, r9
    rax = t188;

    // 0x142adf51c: add rax, r10
    rax = v8894;

    // 0x142adf529: add rcx, rax
    rcx = t189;

    // 0x142adf52c: add rcx, qword ptr [rbp - 0x60]
    rcx = t190;

    // 0x142adf537: pop rbp
    rbp = v2057;

    // 0x1403bed55: mov rsp, r12
    rsp = v8398;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7593;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7690;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7961;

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
    rbx = v8054;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t191;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8566;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bed65: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x14038f804: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ed9796: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ed97a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ade0ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ade0fc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xa8;
    *(uint8_t*)0x7fff001fed66 = 0x13;
    *(uint8_t*)0x7fff001fed65 = 0x6b;
    *(uint8_t*)0x7fff001fed64 = 0xcd;
    *(uint8_t*)0x7fff001fed63 = 0xbd;
    *(uint8_t*)0x7fff001fed62 = 0x1a;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x142ade108: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t276;
    *(uint8_t*)0x7fff001fed9e = t277;
    *(uint8_t*)0x7fff001fed9d = t278;
    *(uint8_t*)0x7fff001fed9c = t279;
    *(uint8_t*)0x7fff001fed9b = t280;
    *(uint8_t*)0x7fff001fed9a = t281;
    *(uint8_t*)0x7fff001fed99 = t282;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x142ade138: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x722f656b4790086e;

    // 0x142ade13f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2848;

    // 0x142ade14f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb330a4efff7d2d92;

    // 0x142ade156: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2878;

    // 0x142ade16a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb330a4efff7d2d91;

    // 0x142ade171: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2908;

    // 0x142ade1a7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t283;
    *(uint8_t*)0x7fff001fed0e = t284;
    *(uint8_t*)0x7fff001fed0d = t285;
    *(uint8_t*)0x7fff001fed0c = t286;
    *(uint8_t*)0x7fff001fed0b = t287;
    *(uint8_t*)0x7fff001fed0a = t288;
    *(uint8_t*)0x7fff001fed09 = t289;
    *(uint64_t*)0x7fff001fed08 = v2978;

    // 0x142ade1b8: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t290;
    *(uint8_t*)0x7fff001fed1e = t291;
    *(uint8_t*)0x7fff001fed1d = t292;
    *(uint8_t*)0x7fff001fed1c = t293;
    *(uint8_t*)0x7fff001fed1b = t294;
    *(uint8_t*)0x7fff001fed1a = t295;
    *(uint8_t*)0x7fff001fed19 = t296;
    *(uint64_t*)0x7fff001fed18 = v2993;

    // 0x142ade1c7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = v3006;

    // 0x142ade1d3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x142ade1e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t304;
    *(uint8_t*)0x7fff001fedf6 = t305;
    *(uint8_t*)0x7fff001fedf5 = t306;
    *(uint8_t*)0x7fff001fedf4 = t307;
    *(uint8_t*)0x7fff001fedf3 = t308;
    *(uint8_t*)0x7fff001fedf2 = t309;
    *(uint8_t*)0x7fff001fedf1 = t310;
    *(uint64_t*)0x7fff001fedf0 = v3032;

    // 0x142ade1ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3045;

    // 0x142ade202: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v3060;

    // 0x142ade211: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t322;
    *(uint8_t*)0x7fff001fee1a = t323;
    *(uint8_t*)0x7fff001fee19 = t324;
    *(uint64_t*)0x7fff001fee18 = v3073;

    // 0x142ade21d: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t325;
    *(uint8_t*)0x7fff001fed16 = t326;
    *(uint8_t*)0x7fff001fed15 = t327;
    *(uint8_t*)0x7fff001fed14 = t328;
    *(uint8_t*)0x7fff001fed13 = t329;
    *(uint8_t*)0x7fff001fed12 = t330;
    *(uint8_t*)0x7fff001fed11 = t331;
    *(uint64_t*)0x7fff001fed10 = v3086;

    // 0x142ade22c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t332;
    *(uint8_t*)0x7fff001fed2e = t333;
    *(uint8_t*)0x7fff001fed2d = t334;
    *(uint8_t*)0x7fff001fed2c = t335;
    *(uint8_t*)0x7fff001fed2b = t336;
    *(uint8_t*)0x7fff001fed2a = t337;
    *(uint8_t*)0x7fff001fed29 = t338;
    *(uint64_t*)0x7fff001fed28 = v3099;

    // 0x142ade23b: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3112;

    // 0x142ade24a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3125;

    // 0x142ade259: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t339;
    *(uint8_t*)0x7fff001fecee = t340;
    *(uint8_t*)0x7fff001feced = t341;
    *(uint8_t*)0x7fff001fecec = t342;
    *(uint8_t*)0x7fff001feceb = t343;
    *(uint8_t*)0x7fff001fecea = t344;
    *(uint8_t*)0x7fff001fece9 = t345;
    *(uint64_t*)0x7fff001fece8 = v3138;

    // 0x142ade26a: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecd7 = t311;
    *(uint8_t*)0x7fff001fecd6 = t312;
    *(uint8_t*)0x7fff001fecd5 = t313;
    *(uint8_t*)0x7fff001fecd4 = t314;
    *(uint8_t*)0x7fff001fecd3 = t315;
    *(uint8_t*)0x7fff001fecd2 = t316;
    *(uint8_t*)0x7fff001fecd1 = t317;
    *(uint64_t*)0x7fff001fecd0 = v3060;

    // 0x142ade2a2: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001fecd7 = t290;
    *(uint8_t*)0x7fff001fecd6 = t291;
    *(uint8_t*)0x7fff001fecd5 = t292;
    *(uint8_t*)0x7fff001fecd4 = t293;
    *(uint8_t*)0x7fff001fecd3 = t294;
    *(uint8_t*)0x7fff001fecd2 = t295;
    *(uint8_t*)0x7fff001fecd1 = t296;
    *(uint64_t*)0x7fff001fecd0 = v2993;

    // 0x142ade2da: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fecd7 = t346;
    *(uint8_t*)0x7fff001fecd6 = t347;
    *(uint8_t*)0x7fff001fecd5 = t348;
    *(uint8_t*)0x7fff001fecd4 = t349;
    *(uint8_t*)0x7fff001fecd3 = t350;
    *(uint8_t*)0x7fff001fecd2 = t351;
    *(uint8_t*)0x7fff001fecd1 = t352;
    *(uint64_t*)0x7fff001fecd0 = v3058;

    // 0x142ade312: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001fecd0 = v2991;

    // 0x142ade34a: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fecd7 = t297;
    *(uint8_t*)0x7fff001fecd6 = t298;
    *(uint8_t*)0x7fff001fecd5 = t299;
    *(uint8_t*)0x7fff001fecd4 = t300;
    *(uint8_t*)0x7fff001fecd3 = t301;
    *(uint8_t*)0x7fff001fecd2 = t302;
    *(uint8_t*)0x7fff001fecd1 = t303;
    *(uint64_t*)0x7fff001fecd0 = v3006;

    // 0x142ade382: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecd7 = t332;
    *(uint8_t*)0x7fff001fecd6 = t333;
    *(uint8_t*)0x7fff001fecd5 = t334;
    *(uint8_t*)0x7fff001fecd4 = t335;
    *(uint8_t*)0x7fff001fecd3 = t336;
    *(uint8_t*)0x7fff001fecd2 = t337;
    *(uint8_t*)0x7fff001fecd1 = t338;
    *(uint64_t*)0x7fff001fecd0 = v3099;

    // 0x142ade3a6: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x142ade3c2: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecd7 = t353;
    *(uint8_t*)0x7fff001fecd6 = t354;
    *(uint8_t*)0x7fff001fecd5 = t355;
    *(uint8_t*)0x7fff001fecd4 = t356;
    *(uint8_t*)0x7fff001fecd3 = t357;
    *(uint8_t*)0x7fff001fecd2 = t358;
    *(uint8_t*)0x7fff001fecd1 = t359;
    *(uint64_t*)0x7fff001fecd0 = v3536;

    // 0x142ade3d3: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2923;

    // 0x142ade3fe: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecd7 = t325;
    *(uint8_t*)0x7fff001fecd6 = t326;
    *(uint8_t*)0x7fff001fecd5 = t327;
    *(uint8_t*)0x7fff001fecd4 = t328;
    *(uint8_t*)0x7fff001fecd3 = t329;
    *(uint8_t*)0x7fff001fecd2 = t330;
    *(uint8_t*)0x7fff001fecd1 = t331;
    *(uint64_t*)0x7fff001fecd0 = v3086;

    // 0x142ade40c: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xf6;
    *(uint8_t*)0x7fff001fee16 = 0x41;
    *(uint8_t*)0x7fff001fee15 = 0xea;
    *(uint8_t*)0x7fff001fee14 = 0x2e;
    *(uint8_t*)0x7fff001fee13 = 0x15;
    *(uint8_t*)0x7fff001fee12 = 0xd7;
    *(uint8_t*)0x7fff001fee11 = 0xd2;
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x142ade43d: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3671;

    // 0x142ade4cd: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3757;

    // 0x142ade506: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3806;

    // 0x142ade51d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0x80;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xe0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = v3921;

    // 0x142ade527: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x142ade536: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3963;

    // 0x142ade593: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade5a3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4097;

    // 0x142ade624: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4254;

    // 0x142ade674: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4346;

    // 0x142ade685: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4379;

    // 0x142ade6a8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142ade6ca: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade6d4: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade6f0: mov qword ptr [rcx + r11], rsi
    *(uint64_t*)0x7fff001fecd0 = v4518;

    // 0x142ade728: cmp qword ptr [rbp - 0x68], r10
    *(bytes<0>*)<sym> = v4346;

    // 0x142ade748: cmp r9, r10
    *(bytes<0>*)<sym> = v4403;

    // 0x142ade7aa: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade7b1: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade7c1: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade7c9: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ade7f9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x9d;
    *(uint8_t*)0x7fff001fedbd = 0x4d;
    *(uint8_t*)0x7fff001fedbc = 0x24;
    *(uint8_t*)0x7fff001fedbb = 0x66;
    *(uint8_t*)0x7fff001fedba = 0x3f;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v4965;

    // 0x142ade884: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x89;
    *(uint8_t*)0x7fff001fedb6 = 0x94;
    *(uint8_t*)0x7fff001fedb5 = 0x3e;
    *(uint8_t*)0x7fff001fedb4 = 0x94;
    *(uint8_t*)0x7fff001fedb3 = 0x91;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0x41;
    *(uint64_t*)0x7fff001fedb0 = v5103;

    // 0x142ade891: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5124;

    // 0x142ade8a2: mov qword ptr [rdx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5027;

    // 0x142ade9e8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xc0;
    *(uint8_t*)0x7fff001feda6 = 0xbc;
    *(uint8_t*)0x7fff001feda5 = 0x37;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0xd6;
    *(uint8_t*)0x7fff001feda2 = 0x2a;
    *(uint8_t*)0x7fff001feda1 = 0x46;
    *(uint64_t*)0x7fff001feda0 = v5503;

    // 0x142adead2: cmp r10, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x142adeb0a: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x89;
    *(uint8_t*)0x7fff001fecd6 = 0x94;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0x94;
    *(uint8_t*)0x7fff001fecd3 = 0x91;
    *(uint8_t*)0x7fff001fecd2 = 0x90;
    *(uint8_t*)0x7fff001fecd1 = 0x41;
    *(uint128_t*)0x7fff001fecd0 = 0x89943e949190410c;

    // 0x142adeb0f: and r9d, ebx
    *(bytes<0>*)<sym> = t361;

    // 0x142adeb12: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v5860;

    // 0x142adec3d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6210;

    // 0x142adec51: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6241;

    // 0x142adec95: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t369;
    *(uint8_t*)0x7fff001fedc6 = t370;
    *(uint8_t*)0x7fff001fedc5 = t371;
    *(uint8_t*)0x7fff001fedc4 = t372;
    *(uint8_t*)0x7fff001fedc3 = t373;
    *(uint8_t*)0x7fff001fedc2 = t374;
    *(uint8_t*)0x7fff001fedc1 = t375;
    *(uint64_t*)0x7fff001fedc0 = v6311;

    // 0x142adeca3: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t376;
    *(uint8_t*)0x7fff001fedd6 = t377;
    *(uint8_t*)0x7fff001fedd5 = t378;
    *(uint8_t*)0x7fff001fedd4 = t379;
    *(uint8_t*)0x7fff001fedd3 = t380;
    *(uint8_t*)0x7fff001fedd2 = t381;
    *(uint8_t*)0x7fff001fedd1 = t382;
    *(uint64_t*)0x7fff001fedd0 = v6329;

    // 0x142aded12: mov ecx, r12d
    *(bytes<0>*)<sym> = t383;

    // 0x142aded15: and ecx, edi
    *(bytes<0>*)<sym> = t384;

    // 0x142aded17: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t385;
    *(uint8_t*)0x7fff001fedf6 = t386;
    *(uint8_t*)0x7fff001fedf5 = t387;
    *(uint8_t*)0x7fff001fedf4 = t388;
    *(uint8_t*)0x7fff001fedf3 = t389;
    *(uint8_t*)0x7fff001fedf2 = t390;
    *(uint8_t*)0x7fff001fedf1 = t391;
    *(uint64_t*)0x7fff001fedf0 = v6472;

    // 0x142aded33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4dcbfe68c065250a;

    // 0x142aded3a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6527;

    // 0x142aded47: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6540;

    // 0x142aded8c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x758bfcbb6b933ea;

    // 0x142aded92: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6632;

    // 0x142aded9d: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142adedae: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x91;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x41;
    *(uint64_t*)0x7fff001fed58 = v6559;

    // 0x142adeded: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xccfefa8e55680298;

    // 0x142adedf4: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6760;

    // 0x142adee01: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x142adee33: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x6c;
    *(uint8_t*)0x7fff001fedce = 0xcd;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0x1f;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0x27;
    *(uint64_t*)0x7fff001fedc8 = v6833;

    // 0x142adee37: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t392;
    *(uint8_t*)0x7fff001fedde = t393;
    *(uint8_t*)0x7fff001feddd = t394;
    *(uint8_t*)0x7fff001feddc = t395;
    *(uint8_t*)0x7fff001feddb = t396;
    *(uint8_t*)0x7fff001fedda = t397;
    *(uint8_t*)0x7fff001fedd9 = t398;
    *(uint64_t*)0x7fff001fedd8 = v6492;

    // 0x142adee58: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6892;

    // 0x142adeee0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7057;

    // 0x142adeef5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3e9d7aefeb4e367d;

    // 0x142adeefc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142adef39: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa386a4178c4ca0f7;

    // 0x142adef40: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142adef7d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x58b1be5d098bd03f;

    // 0x142adef84: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142adf000: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7401;

    // 0x142adf00a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t399;
    *(uint8_t*)0x7fff001fedd6 = t400;
    *(uint8_t*)0x7fff001fedd5 = t401;
    *(uint8_t*)0x7fff001fedd4 = t402;
    *(uint8_t*)0x7fff001fedd3 = t403;
    *(uint8_t*)0x7fff001fedd2 = t404;
    *(uint8_t*)0x7fff001fedd1 = t405;
    *(uint64_t*)0x7fff001fedd0 = v7425;

    // 0x142adf09f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v7433;

    // 0x142adf0a3: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v7593;

    // 0x142adf0ef: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v7690;

    // 0x142adf177: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffffffcd0dc4c5bb;

    // 0x142adf1a9: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t427;
    *(uint8_t*)0x7fff001feeee = t428;
    *(uint8_t*)0x7fff001feeed = t429;
    *(uint8_t*)0x7fff001feeec = t430;
    *(uint8_t*)0x7fff001feeeb = t431;
    *(uint8_t*)0x7fff001feeea = t432;
    *(uint8_t*)0x7fff001feee9 = t433;
    *(uint64_t*)0x7fff001feee8 = v7915;

    // 0x142adf1c0: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7512;

    // 0x142adf259: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v7961;

    // 0x142adf27d: or r9d, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x142adf287: and r9d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x142adf357: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v8054;

    // 0x142adf35f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t443;
    *(uint8_t*)0x7fff001fefa6 = t444;
    *(uint8_t*)0x7fff001fefa5 = t445;
    *(uint8_t*)0x7fff001fefa4 = t446;
    *(uint8_t*)0x7fff001fefa3 = t447;
    *(uint8_t*)0x7fff001fefa2 = t448;
    *(uint8_t*)0x7fff001fefa1 = t449;
    *(uint64_t*)0x7fff001fefa0 = v8382;

    // 0x142adf367: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t450;
    *(uint8_t*)0x7fff001fefae = t451;
    *(uint8_t*)0x7fff001fefad = t452;
    *(uint8_t*)0x7fff001fefac = t453;
    *(uint8_t*)0x7fff001fefab = t454;
    *(uint8_t*)0x7fff001fefaa = t455;
    *(uint8_t*)0x7fff001fefa9 = t456;
    *(uint64_t*)0x7fff001fefa8 = v8390;

    // 0x142adf3eb: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v8566;

    // 0x142adf47f: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v8713;

    // 0x1403bed58: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x1403bed5d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t471;

    // 0x1403bed65: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x1403bed69;

    // 0xe19d4d2466401140: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0xc;
```
