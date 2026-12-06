# Devirtualized pseudocode — chain bdll_1803ac6ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ac6ab` |
| seed | `0xf688d2aaf62dfb60` |
| insns_emulated | `3684` |
| expected_insns | `1225` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1cdf4ba8d1661e90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1187 |
| raw mem_writes | 6036 |
| stmts after lifting | 2601 |
| constant-only writes before fold | 1537 |
| constant-only writes after fold  | 1537 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 930 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0x36c5a449fbf501f8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1cdf4ba8d1661e92
```

## CSE common sub-expressions

```
    t1 = -(v2794)
    t2 = (v4565 - v3818)
    t3 = (v4579 - v4563)
    t4 = (v5629 ^ v5625)
    t5 = (v5631 * v5625)
    t6 = (v5642 >> 0x3c)
    t7 = (v5651 >> 0x20)
    t8 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
    t9 = (v5660 ^ v5638)
   t10 = (v5692 * v5625)
   t11 = (v5707 ^ v5705)
   t12 = (v5709 * v5705)
   t13 = (v5720 >> 0x3c)
   t14 = (v5729 >> 0x20)
   t15 = (v5731 >> (zext<64>(extract<7:0>(v5722)) & 0x3f))
   t16 = (v5747 ^ v5745)
   t17 = (v5749 * v5745)
   t18 = (v5760 >> 0x3c)
   t19 = (v5769 >> 0x20)
   t20 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
   t21 = (v5738 ^ v5716)
   t22 = (v5785 * v5705)
   t23 = (v5778 ^ v5756)
   t24 = (v5796 * v5745)
   t25 = (v5703 ^ v5792)
   t26 = (v5825 + v5807)
   t27 = (v5803 ^ v5792)
   t28 = (v5842 ^ v5835)
   t29 = concat(0x0, ((v5856 == 0) ? 0x1 : 0x0))
   t30 = (v5873 ^ v5871)
   t31 = (v5875 * v5871)
   t32 = (v5886 >> 0x3c)
   t33 = (v5895 >> 0x20)
   t34 = (v5897 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
   t35 = (v5904 ^ v5882)
   t36 = (v5911 * v5871)
   t37 = (v5918 ^ v5792)
   t38 = (v5929 ^ v5922)
   t39 = concat(0x0, ((v5943 == 0) ? 0x1 : 0x0))
   t40 = (v5938 | v5851)
   t41 = concat(0x0, ((v5970 == 1) ? 0x1 : 0x0))
   t42 = (v5627 ^ v5974)
   t43 = (v5976 * v5974)
   t44 = (v5987 >> 0x3c)
   t45 = (v5996 >> 0x20)
   t46 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
   t47 = (v6005 ^ v5983)
   t48 = (v6012 * v5974)
   t49 = (v6019 ^ v5792)
   t50 = concat(0x0, ((v6052 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v6052 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v6113)
   t53 = (v5827 * v6114)
   t54 = (v6222 - v6196)
   t55 = (v6540 - v6532)
   t56 = (v6550 + v6542)
   t57 = (v6661 - v6653)
   t58 = (v6671 + v6663)
   t59 = (v6965 - v6725)
   t60 = (v6996 - v6994)
   t61 = (v6963 - v7057)
   t62 = (v6725 + v3071)
   t63 = (v7089 + v7101)
   t64 = (v7130 | v5945)
   t65 = (v7303 - v7301)
   t66 = (v7362 * v7364)
   t67 = (v7364 - v7301)
   t68 = (v6054 | v7132)
   t69 = (v7470 * v7463)
   t70 = (v7476 + v7472)
   t71 = (v7478 * v3097)
   t72 = (v7527 ^ v3162)
   t73 = (v7542 * v7544)
   t74 = (v7550 * v7546)
   t75 = (v7552 + v7535)
   t76 = (v7564 - v7535)
   t77 = (v7574 * v7546)
   t78 = (v7576 + v7566)
   t79 = (v7654 * v7544)
   t80 = (v7674 * v7676)
   t81 = (v7676 - v7666)
   t82 = (v7682 - v7662)
   t83 = (v7690 + v7698)
   t84 = (v7678 - v7666)
   t85 = (v7714 - v7662)
   t86 = (v7730 + v7698)
   t87 = (v7666 + v7662)
   t88 = (v7796 + v7788)
   t89 = (v7905 - v7907)
   t90 = (v7924 + v7907)
   t91 = (v8022 * v8024)
   t92 = (v8053 * v8055)
   t93 = -(v8203)
   t94 = (v8338 + v8272)
   t95 = (v8344 + v8272)
   t96 = (v8364 * v8203)
   t97 = (v8625 - v8627)
   t98 = (v8649 - v8641)
   t99 = (v8659 + v8651)
  t100 = (v8683 - v8675)
  t101 = (v8693 + v8685)
  t102 = (v8717 - v8707)
  t103 = (v8733 - v8731)
  t104 = (v8715 - v8747)
  t105 = (v8707 + v3071)
  t106 = (v8787 + v8779)
  t107 = (v8820 * v8822)
  t108 = (v8828 * v8822)
  t109 = (v8834 + v8830)
  t110 = (v8856 + v8848)
  t111 = (v8878 + v8870)
  t112 = (v8892 + v8900)
  t113 = (v8916 + v8908)
  t114 = (v8918 + 0x4ffad)
  t115 = (v8938 + v8900)
  t116 = (v8824 + v3110)
  t117 = (v9006 + v7111)
  t118 = (v9022 + v9014)
  t119 = (v9208 * v9206)
  t120 = (v9214 >> 0x20)
  t121 = (v9223 >> 0x3c)
  t122 = (v9216 >> (zext<64>(extract<7:0>(v9225)) & 0x3f))
  t123 = (v9232 ^ v9210)
  t124 = (v9241 * v9206)
  t125 = (v9248 ^ v9204)
  t126 = (v9259 * v9252)
  t127 = -(v9261)
  t128 = (v9277 * v9252)
  t129 = -(v9279)
  t130 = (v9295 * v9252)
  t131 = -(v9297)
  t132 = (v9313 * v9252)
  t133 = (v9319 ^ v9204)
  t134 = (v9321 ^ v9315)
  t135 = (v9335 * v9252)
  t136 = (v9341 - v9337)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2247)
  t194 = extract<55:48>(v2247)
  t195 = extract<47:40>(v2247)
  t196 = extract<39:32>(v2247)
  t197 = extract<31:24>(v2247)
  t198 = extract<23:16>(v2247)
  t199 = extract<15:8>(v2247)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2794)
  t222 = extract<55:48>(v2794)
  t223 = extract<47:40>(v2794)
  t224 = extract<39:32>(v2794)
  t225 = extract<31:24>(v2794)
  t226 = extract<23:16>(v2794)
  t227 = extract<15:8>(v2794)
  t228 = extract<63:56>(v3084)
  t229 = extract<55:48>(v3084)
  t230 = extract<47:40>(v3084)
  t231 = extract<39:32>(v3084)
  t232 = extract<31:24>(v3084)
  t233 = extract<23:16>(v3084)
  t234 = extract<15:8>(v3084)
  t235 = extract<63:56>(v3097)
  t236 = extract<55:48>(v3097)
  t237 = extract<47:40>(v3097)
  t238 = extract<39:32>(v3097)
  t239 = extract<31:24>(v3097)
  t240 = extract<23:16>(v3097)
  t241 = extract<15:8>(v3097)
  t242 = extract<63:56>(v3123)
  t243 = extract<55:48>(v3123)
  t244 = extract<47:40>(v3123)
  t245 = extract<39:32>(v3123)
  t246 = extract<31:24>(v3123)
  t247 = extract<23:16>(v3123)
  t248 = extract<15:8>(v3123)
  t249 = extract<63:56>(v3136)
  t250 = extract<55:48>(v3136)
  t251 = extract<47:40>(v3136)
  t252 = extract<39:32>(v3136)
  t253 = extract<31:24>(v3136)
  t254 = extract<23:16>(v3136)
  t255 = extract<15:8>(v3136)
  t256 = extract<63:56>(v3149)
  t257 = extract<55:48>(v3149)
  t258 = extract<47:40>(v3149)
  t259 = extract<39:32>(v3149)
  t260 = extract<31:24>(v3149)
  t261 = extract<23:16>(v3149)
  t262 = extract<15:8>(v3149)
  t263 = extract<63:56>(v3162)
  t264 = extract<55:48>(v3162)
  t265 = extract<47:40>(v3162)
  t266 = extract<39:32>(v3162)
  t267 = extract<31:24>(v3162)
  t268 = extract<23:16>(v3162)
  t269 = extract<15:8>(v3162)
  t270 = extract<63:56>(v3175)
  t271 = extract<55:48>(v3175)
  t272 = extract<47:40>(v3175)
  t273 = extract<39:32>(v3175)
  t274 = extract<31:24>(v3175)
  t275 = extract<23:16>(v3175)
  t276 = extract<15:8>(v3175)
  t277 = extract<63:56>(v3188)
  t278 = extract<55:48>(v3188)
  t279 = extract<47:40>(v3188)
  t280 = extract<39:32>(v3188)
  t281 = extract<31:24>(v3188)
  t282 = extract<23:16>(v3188)
  t283 = extract<15:8>(v3188)
  t284 = extract<63:56>(v3201)
  t285 = extract<55:48>(v3201)
  t286 = extract<47:40>(v3201)
  t287 = extract<39:32>(v3201)
  t288 = extract<31:24>(v3201)
  t289 = extract<23:16>(v3201)
  t290 = extract<15:8>(v3201)
  t291 = extract<63:56>(v3214)
  t292 = extract<55:48>(v3214)
  t293 = extract<47:40>(v3214)
  t294 = extract<39:32>(v3214)
  t295 = extract<31:24>(v3214)
  t296 = extract<23:16>(v3214)
  t297 = extract<15:8>(v3214)
  t298 = extract<63:56>(v3063)
  t299 = extract<55:48>(v3063)
  t300 = extract<47:40>(v3063)
  t301 = extract<39:32>(v3063)
  t302 = extract<31:24>(v3063)
  t303 = extract<23:16>(v3063)
  t304 = extract<15:8>(v3063)
  t305 = extract<63:56>(v5807)
  t306 = extract<55:48>(v5807)
  t307 = extract<47:40>(v5807)
  t308 = extract<39:32>(v5807)
  t309 = extract<31:24>(v5807)
  t310 = extract<23:16>(v5807)
  t311 = extract<15:8>(v5807)
  t312 = (v6023 - v6030)
  t313 = (extract<31:0>(v6069) & extract<31:0>(v5972))
  t314 = extract<63:56>(v6114)
  t315 = extract<55:48>(v6114)
  t316 = extract<47:40>(v6114)
  t317 = extract<39:32>(v6114)
  t318 = extract<31:24>(v6113)
  t319 = extract<23:16>(v6113)
  t320 = extract<15:8>(v6113)
  t321 = extract<63:56>(v7111)
  t322 = extract<55:48>(v7111)
  t323 = extract<47:40>(v7111)
  t324 = extract<39:32>(v7111)
  t325 = extract<31:24>(v7111)
  t326 = extract<23:16>(v7111)
  t327 = extract<15:8>(v7111)
  t328 = extract<63:56>((v6054 | v7132))
  t329 = extract<55:48>((v6054 | v7132))
  t330 = extract<47:40>((v6054 | v7132))
  t331 = extract<39:32>((v6054 | v7132))
  t332 = extract<31:24>((v6054 | v7132))
  t333 = extract<23:16>((v6054 | v7132))
  t334 = extract<15:8>((v6054 | v7132))
  t335 = extract<63:56>(v7305)
  t336 = extract<55:48>(v7305)
  t337 = extract<47:40>(v7305)
  t338 = extract<39:32>(v7305)
  t339 = extract<31:24>(v7305)
  t340 = extract<23:16>(v7305)
  t341 = extract<15:8>(v7305)
  t342 = extract<63:56>(v7438)
  t343 = extract<55:48>(v7438)
  t344 = extract<47:40>(v7438)
  t345 = extract<39:32>(v7438)
  t346 = extract<31:24>(v7438)
  t347 = extract<23:16>(v7438)
  t348 = extract<15:8>(v7438)
  t349 = extract<63:56>(v7492)
  t350 = extract<55:48>(v7492)
  t351 = extract<47:40>(v7492)
  t352 = extract<39:32>(v7492)
  t353 = extract<31:24>(v7492)
  t354 = extract<23:16>(v7492)
  t355 = extract<15:8>(v7492)
  t356 = extract<63:56>(v7486)
  t357 = extract<55:48>(v7486)
  t358 = extract<47:40>(v7486)
  t359 = extract<39:32>(v7486)
  t360 = extract<31:24>(v7486)
  t361 = extract<23:16>(v7486)
  t362 = extract<15:8>(v7486)
  t363 = extract<63:56>(v7608)
  t364 = extract<55:48>(v7608)
  t365 = extract<47:40>(v7608)
  t366 = extract<39:32>(v7608)
  t367 = extract<31:24>(v7608)
  t368 = extract<23:16>(v7608)
  t369 = extract<15:8>(v7608)
  t370 = extract<63:56>(v7806)
  t371 = extract<55:48>(v7806)
  t372 = extract<47:40>(v7806)
  t373 = extract<39:32>(v7806)
  t374 = extract<31:24>(v7806)
  t375 = extract<23:16>(v7806)
  t376 = extract<15:8>(v7806)
  t377 = extract<63:56>(v7861)
  t378 = extract<55:48>(v7861)
  t379 = extract<47:40>(v7861)
  t380 = extract<39:32>(v7861)
  t381 = extract<31:24>(v7861)
  t382 = extract<23:16>(v7861)
  t383 = extract<15:8>(v7861)
  t384 = extract<63:56>(v7930)
  t385 = extract<55:48>(v7930)
  t386 = extract<47:40>(v7930)
  t387 = extract<39:32>(v7930)
  t388 = extract<31:24>(v7930)
  t389 = extract<23:16>(v7930)
  t390 = extract<15:8>(v7930)
  t391 = extract<63:56>(v7374)
  t392 = extract<55:48>(v7374)
  t393 = extract<47:40>(v7374)
  t394 = extract<39:32>(v7374)
  t395 = extract<31:24>(v7374)
  t396 = extract<23:16>(v7374)
  t397 = extract<15:8>(v7374)
  t398 = extract<63:56>(v7976)
  t399 = extract<55:48>(v7976)
  t400 = extract<47:40>(v7976)
  t401 = extract<39:32>(v7976)
  t402 = extract<31:24>(v7976)
  t403 = extract<23:16>(v7976)
  t404 = extract<15:8>(v7976)
  t405 = extract<63:56>(v8034)
  t406 = extract<55:48>(v8034)
  t407 = extract<47:40>(v8034)
  t408 = extract<39:32>(v8034)
  t409 = extract<31:24>(v8034)
  t410 = extract<23:16>(v8034)
  t411 = extract<15:8>(v8034)
  t412 = extract<63:56>(v8065)
  t413 = extract<55:48>(v8065)
  t414 = extract<47:40>(v8065)
  t415 = extract<39:32>(v8065)
  t416 = extract<31:24>(v8065)
  t417 = extract<23:16>(v8065)
  t418 = extract<15:8>(v8065)
  t419 = extract<63:56>(v8432)
  t420 = extract<55:48>(v8432)
  t421 = extract<47:40>(v8432)
  t422 = extract<39:32>(v8432)
  t423 = extract<31:24>(v8432)
  t424 = extract<23:16>(v8432)
  t425 = extract<15:8>(v8432)
  t426 = extract<63:56>(v8801)
  t427 = extract<55:48>(v8801)
  t428 = extract<47:40>(v8801)
  t429 = extract<39:32>(v8801)
  t430 = extract<31:24>(v8801)
  t431 = extract<23:16>(v8801)
  t432 = extract<15:8>(v8801)
  t433 = extract<63:56>(v9080)
  t434 = extract<55:48>(v9080)
  t435 = extract<47:40>(v9080)
  t436 = extract<39:32>(v9080)
  t437 = extract<31:24>(v9080)
  t438 = extract<23:16>(v9080)
  t439 = extract<15:8>(v9080)
  t440 = extract<63:56>(v9084)
  t441 = extract<55:48>(v9084)
  t442 = extract<47:40>(v9084)
  t443 = extract<39:32>(v9084)
  t444 = extract<31:24>(v9084)
  t445 = extract<23:16>(v9084)
  t446 = extract<15:8>(v9084)
  t447 = extract<63:56>(v9100)
  t448 = extract<55:48>(v9100)
  t449 = extract<47:40>(v9100)
  t450 = extract<39:32>(v9100)
  t451 = extract<31:24>(v9100)
  t452 = extract<23:16>(v9100)
  t453 = extract<15:8>(v9100)
  t454 = extract<63:56>(v9058)
  t455 = extract<55:48>(v9058)
  t456 = extract<47:40>(v9058)
  t457 = extract<39:32>(v9058)
  t458 = extract<31:24>(v9058)
  t459 = extract<23:16>(v9058)
  t460 = extract<15:8>(v9058)
  t461 = extract<63:56>(v9092)
  t462 = extract<55:48>(v9092)
  t463 = extract<47:40>(v9092)
  t464 = extract<39:32>(v9092)
  t465 = extract<31:24>(v9092)
  t466 = extract<23:16>(v9092)
  t467 = extract<15:8>(v9092)
  t468 = extract<7:0>(v9337)
  t469 = (0x2 * extract<7:0>(v9337))
  t470 = (0x3 * extract<7:0>(v9337))
  t471 = (0x4 * extract<7:0>(v9337))
  t472 = (0x5 * extract<7:0>(v9337))
  t473 = (0x6 * extract<7:0>(v9337))
  t474 = (0x7 * extract<7:0>(v9337))
  t475 = (0x8 * extract<7:0>(v9337))
  t476 = (0x9 * extract<7:0>(v9337))
  t477 = (0xa * extract<7:0>(v9337))
  t478 = (0xb * extract<7:0>(v9337))
  t479 = (0xc * extract<7:0>(v9337))
  t480 = (0xd * extract<7:0>(v9337))
  t481 = (0xe * extract<7:0>(v9337))
  t482 = (0xf * extract<7:0>(v9337))
  t483 = (0x10 * extract<7:0>(v9337))
  t484 = (0x11 * extract<7:0>(v9337))
  t485 = (0x12 * extract<7:0>(v9337))
  t486 = (0x13 * extract<7:0>(v9337))
  t487 = (0x14 * extract<7:0>(v9337))
  t488 = (0x15 * extract<7:0>(v9337))
  t489 = (0x16 * extract<7:0>(v9337))
  t490 = (0x17 * extract<7:0>(v9337))
  t491 = (0x18 * extract<7:0>(v9337))
  t492 = (0x19 * extract<7:0>(v9337))
  t493 = (0x1a * extract<7:0>(v9337))
  t494 = (0x1b * extract<7:0>(v9337))
  t495 = (0x1c * extract<7:0>(v9337))
  t496 = (0x1d * extract<7:0>(v9337))
  t497 = (0x1e * extract<7:0>(v9337))
  t498 = (0x1f * extract<7:0>(v9337))
  t499 = (0x20 * extract<7:0>(v9337))
  t500 = (0x21 * extract<7:0>(v9337))
  t501 = (0x22 * extract<7:0>(v9337))
  t502 = (0x23 * extract<7:0>(v9337))
  t503 = (0x24 * extract<7:0>(v9337))
  t504 = (0x25 * extract<7:0>(v9337))
  t505 = (0x26 * extract<7:0>(v9337))
  t506 = (0x27 * extract<7:0>(v9337))
  t507 = (0x28 * extract<7:0>(v9337))
  t508 = (0x29 * extract<7:0>(v9337))
  t509 = (0x2a * extract<7:0>(v9337))
  t510 = (0x2b * extract<7:0>(v9337))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18009d51e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816dbb87: mov rbp, rsp
    rbp = v2770;

    // 0x1816dbb91: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1816dbb99: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1816dbba1: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1816dbbe1: mov rsi, rdx
    rsi = v2854;

    // 0x1816dbc0a: mov r10, rsi
    r10 = v2856;

    // 0x1816dbc32: mov rsi, r8
    rsi = v2796;

    // 0x1816dbc4e: sub rcx, rdx
    rcx = v2981;

    // 0x1816dbc54: add rax, rdx
    rax = v2997;

    // 0x1816dbc57: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816dbc67: add rax, rcx
    rax = v3005;

    // 0x1816dbc6a: mov rcx, rdx
    rcx = v3013;

    // 0x1816dbc74: sub rcx, rdi
    rcx = t1;

    // 0x1816dbc7b: add rcx, rdi
    rcx = v2794;

    // 0x1816dbc7e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1816dbc89: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1816dbc92: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1816dbc9e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1816dbcaa: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816dbcb6: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1816dbcc5: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816dbcd1: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1816dbce0: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816dbcef: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1816dbcfe: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1816dbd0d: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1816dbd54: mov rax, rcx
    rax = v3264;

    // 0x1816dbd67: mov rdx, rbx
    rdx = v2792;

    // 0x1816dbd6d: mov rdi, r11
    rdi = v2971;

    // 0x1816dbdd3: mov r13, r9
    r13 = v3420;

    // 0x1816dbdd6: xor r13, r12
    r13 = v3433;

    // 0x1816dbddd: mov rcx, r13
    rcx = v3444;

    // 0x1816dbde4: mov r11, r13
    r11 = v3444;

    // 0x1816dbe05: mov r13, r9
    r13 = v3420;

    // 0x1816dbe08: xor r13, r12
    r13 = v3498;

    // 0x1816dbe0f: mov rcx, r13
    rcx = v3509;

    // 0x1816dbe16: mov r15, r13
    r15 = v3509;

    // 0x1816dbe34: mov r12, r9
    r12 = v3420;

    // 0x1816dbe3b: xor r12, rax
    r12 = v3556;

    // 0x1816dbe42: mov rcx, r12
    rcx = v3578;

    // 0x1816dbe49: mov r13, r12
    r13 = v3578;

    // 0x1816dbe84: xor r9, r12
    r9 = v3650;

    // 0x1816dbe8b: mov rcx, r9
    rcx = v3659;

    // 0x1816dbe92: mov r13, r9
    r13 = v3659;

    // 0x1816dbee3: mov r13, rax
    r13 = v3774;

    // 0x1816dbeea: add rdx, rsi
    rdx = v3759;

    // 0x1816dbef9: mov r10, rdi
    r10 = v3313;

    // 0x1816dbf5e: add r14, rsi
    r14 = v3972;

    // 0x1816dbf7a: mov r11, r14
    r11 = v3980;

    // 0x1816dc09d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3149;

    // 0x1816dc0a1: mov rax, rcx
    rax = v4563;

    // 0x1816dc0a4: mov rdi, r10
    rdi = v3818;

    // 0x1816dc0a7: sub rax, r10
    rax = t2;

    // 0x1816dc0b1: mov rdx, r10
    rdx = v4577;

    // 0x1816dc0b4: sub rdx, rcx
    rdx = t3;

    // 0x1816dc0bb: add rdx, rax
    rdx = v4569;

    // 0x1816dc0c8: mov r12, qword ptr [rbp - 0x80]
    r12 = v2796;

    // 0x1816dc0d2: mov r13, r10
    r13 = v4577;

    // 0x1816dc0ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v3013;

    // 0x1816dc0f3: mov r11, r14
    r11 = v4642;

    // 0x1816dc0f6: xor r11, r8
    r11 = v4640;

    // 0x1816dc0fd: mov rcx, r11
    rcx = v4653;

    // 0x1816dc104: mov rbx, r11
    rbx = v4653;

    // 0x1816dc118: mov r9, r14
    r9 = v4642;

    // 0x1816dc11b: mov r10, r14
    r10 = v4642;

    // 0x1816dc11e: xor r9, rax
    r9 = v4682;

    // 0x1816dc125: mov rcx, r9
    rcx = v4695;

    // 0x1816dc12c: mov r15, r9
    r15 = v4695;

    // 0x1816dc13d: mov rcx, rbx
    rcx = v4731;

    // 0x1816dc147: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2958;

    // 0x1816dc14f: mov r8, r13
    r8 = v4620;

    // 0x1816dc158: mov rdi, rcx
    rdi = v4735;

    // 0x1816dc17e: mov r9, r10
    r9 = v4686;

    // 0x1816dc181: xor r9, rax
    r9 = v4802;

    // 0x1816dc188: mov rcx, r9
    rcx = v4813;

    // 0x1816dc18f: mov r11, r9
    r11 = v4813;

    // 0x1816dc1c3: or rax, r14
    rax = v4782;

    // 0x1816dc1d4: mov r9, r10
    r9 = v4686;

    // 0x1816dc1d7: xor r9, rax
    r9 = v4916;

    // 0x1816dc1de: mov rcx, r9
    rcx = v4927;

    // 0x1816dc1e5: mov r14, r9
    r14 = v4927;

    // 0x1816dc221: imul rsi, rax
    rsi = v4632;

    // 0x1816dc235: mov rcx, qword ptr [rbp - 8]
    rcx = v3264;

    // 0x1816dc24e: mov r15, qword ptr [rbp - 0x70]
    r15 = v3305;

    // 0x1816dc255: sub rax, rsi
    rax = v5073;

    // 0x1816dc265: mov r11, qword ptr [rbp - 0x28]
    r11 = v3774;

    // 0x1816dc26d: add rcx, r8
    rcx = v5091;

    // 0x1816dc277: mov r10, qword ptr [rbp - 0x18]
    r10 = v3801;

    // 0x1816dc27b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4545;

    // 0x1816dc28b: add rsi, r14
    rsi = v5113;

    // 0x1816dc28e: mov r8, rbx
    r8 = v4748;

    // 0x1816dc2a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3420;

    // 0x1816dc2a4: lea rax, [rdx + rsi]
    rax = v5142;

    // 0x1816dc2c3: or rdx, rax
    rdx = v5161;

    // 0x1816dc2cc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3328;

    // 0x1816dc2d9: mov r14, r11
    r14 = v5099;

    // 0x1816dc2dc: add r13, rdx
    r13 = v5213;

    // 0x1816dc2df: mov rbx, r13
    rbx = v5243;

    // 0x1816dc2eb: mov r11, rdi
    r11 = v5230;

    // 0x1816dc301: mov r13, r8
    r13 = v5136;

    // 0x1816dc342: mov r8, rcx
    r8 = v5389;

    // 0x1816dc38c: mov rax, qword ptr [rbp - 8]
    rax = v3264;

    // 0x1816dc3b4: add r9, rdx
    r9 = v5556;

    // 0x1816dc3d1: mov r10, rsi
    r10 = v5615;

    // 0x1816dc3de: mov rax, qword ptr [rbp - 0x38]
    rax = v3084;

    // 0x1816dc3e2: mov rdi, rax
    rdi = v5627;

    // 0x1816dc3e5: xor rdi, rsi
    rdi = t4;

    // 0x1816dc3e8: imul rdi, rsi
    rdi = t5;

    // 0x1816dc3ec: mov rcx, rdi
    rcx = v5638;

    // 0x1816dc3ef: shr rcx, 0x3c
    rcx = t6;

    // 0x1816dc3f3: mov r8, rdi
    r8 = v5638;

    // 0x1816dc3f6: shr r8, 0x20
    r8 = t7;

    // 0x1816dc3fa: shr r8, cl
    r8 = t8;

    // 0x1816dc408: xor r8, rdi
    r8 = t9;

    // 0x1816dc40b: imul r8, rsi
    r8 = t10;

    // 0x1816dc40f: mov r14, r8
    r14 = v5699;

    // 0x1816dc41c: mov r8, rax
    r8 = v5627;

    // 0x1816dc41f: xor r8, rsi
    r8 = t11;

    // 0x1816dc422: imul r8, rsi
    r8 = t12;

    // 0x1816dc426: mov rcx, r8
    rcx = v5716;

    // 0x1816dc429: shr rcx, 0x3c
    rcx = t13;

    // 0x1816dc42d: mov rdx, r8
    rdx = v5716;

    // 0x1816dc430: shr rdx, 0x20
    rdx = t14;

    // 0x1816dc434: shr rdx, cl
    rdx = t15;

    // 0x1816dc441: mov r10, rax
    r10 = v5627;

    // 0x1816dc444: xor r10, rdi
    r10 = t16;

    // 0x1816dc447: imul r10, rdi
    r10 = t17;

    // 0x1816dc44b: mov rcx, r10
    rcx = v5756;

    // 0x1816dc44e: shr rcx, 0x3c
    rcx = t18;

    // 0x1816dc452: mov r11, r10
    r11 = v5756;

    // 0x1816dc455: shr r11, 0x20
    r11 = t19;

    // 0x1816dc459: shr r11, cl
    r11 = t20;

    // 0x1816dc45c: xor rdx, r8
    rdx = t21;

    // 0x1816dc45f: imul rdx, rsi
    rdx = t22;

    // 0x1816dc463: xor r11, r10
    r11 = t23;

    // 0x1816dc466: imul r11, rdi
    r11 = t24;

    // 0x1816dc46a: xor r14, rdx
    r14 = t25;

    // 0x1816dc47b: add r13, r14
    r13 = t26;

    // 0x1816dc47e: xor r11, rdx
    r11 = t27;

    // 0x1816dc48d: xor r8, r11
    r8 = t28;

    // 0x1816dc490: setne cl
    rcx = t29;

    // 0x1816dc4a4: mov rdi, rax
    rdi = v5627;

    // 0x1816dc4a7: xor rdi, rsi
    rdi = t30;

    // 0x1816dc4aa: imul rdi, rsi
    rdi = t31;

    // 0x1816dc4ae: mov rcx, rdi
    rcx = v5882;

    // 0x1816dc4b1: shr rcx, 0x3c
    rcx = t32;

    // 0x1816dc4b5: mov r11, rdi
    r11 = v5882;

    // 0x1816dc4b8: shr r11, 0x20
    r11 = t33;

    // 0x1816dc4bc: shr r11, cl
    r11 = t34;

    // 0x1816dc4bf: xor r11, rdi
    r11 = t35;

    // 0x1816dc4c2: imul r11, rsi
    r11 = t36;

    // 0x1816dc4c6: xor r11, rdx
    r11 = t37;

    // 0x1816dc4d5: xor rcx, r11
    rcx = t38;

    // 0x1816dc4d8: setne sil
    rsi = t39;

    // 0x1816dc4e2: or rcx, r8
    rcx = t40;

    // 0x1816dc4e5: sete sil
    rsi = t41;

    // 0x1816dc4f3: xor rax, rdi
    rax = t42;

    // 0x1816dc4f6: imul rax, rdi
    rax = t43;

    // 0x1816dc4fa: mov rcx, rax
    rcx = v5983;

    // 0x1816dc4fd: shr rcx, 0x3c
    rcx = t44;

    // 0x1816dc501: mov r8, rax
    r8 = v5983;

    // 0x1816dc504: shr r8, 0x20
    r8 = t45;

    // 0x1816dc508: shr r8, cl
    r8 = t46;

    // 0x1816dc50b: xor r8, rax
    r8 = t47;

    // 0x1816dc50e: imul r8, rdi
    r8 = t48;

    // 0x1816dc512: xor r8, rdx
    r8 = t49;

    // 0x1816dc526: setne al
    rax = t50;

    // 0x1816dc52d: sete dl
    rdx = t51;

    // 0x1816dc530: mov r11, rdx
    r11 = v6067;

    // 0x1816dc53d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3013;

    // 0x1816dc541: mov rdi, r10
    rdi = v6073;

    // 0x1816dc544: xor rdi, rdx
    rdi = v6071;

    // 0x1816dc54b: mov rcx, rdi
    rcx = v6084;

    // 0x1816dc552: mov r8, rdi
    r8 = v6084;

    // 0x1816dc55c: and r11d, esi
    r11 = t52;

    // 0x1816dc574: mov rdi, r10
    rdi = v6073;

    // 0x1816dc577: mov r14, r10
    r14 = v6073;

    // 0x1816dc57a: xor rdi, rsi
    rdi = v6143;

    // 0x1816dc581: mov rcx, rdi
    rcx = v6156;

    // 0x1816dc588: mov rdx, rdi
    rdx = v6156;

    // 0x1816dc58f: shr rdx, cl
    rdx = v6171;

    // 0x1816dc599: imul r13, r11
    r13 = t53;

    // 0x1816dc5a0: mov r10, qword ptr [rbp - 0x40]
    r10 = v2856;

    // 0x1816dc5b5: sub rsi, r13
    rsi = t54;

    // 0x1816dc5dc: mov rax, r14
    rax = v6147;

    // 0x1816dc5df: mov r11, r14
    r11 = v6147;

    // 0x1816dc5e2: xor r11, r8
    r11 = v6262;

    // 0x1816dc5e9: mov rcx, r11
    rcx = v6275;

    // 0x1816dc5f0: mov r14, r11
    r14 = v6275;

    // 0x1816dc625: mov r14, rax
    r14 = v6264;

    // 0x1816dc628: xor r14, r11
    r14 = v6348;

    // 0x1816dc62f: mov rcx, r14
    rcx = v6359;

    // 0x1816dc636: mov r12, r14
    r12 = v6359;

    // 0x1816dc640: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5674;

    // 0x1816dc677: mov r12, rax
    r12 = v6264;

    // 0x1816dc67a: mov r11, rax
    r11 = v6264;

    // 0x1816dc67d: xor r11, r9
    r11 = v6436;

    // 0x1816dc684: mov rcx, r11
    rcx = v6449;

    // 0x1816dc68b: mov rax, r11
    rax = v6449;

    // 0x1816dc6b0: add rsi, r13
    rsi = v6196;

    // 0x1816dc6b3: mov rcx, rax
    rcx = v6514;

    // 0x1816dc6b6: sub rcx, rsi
    rcx = t55;

    // 0x1816dc6c3: add rdi, rcx
    rdi = t56;

    // 0x1816dc6c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v5008;

    // 0x1816dc6db: mov r8, r12
    r8 = v6438;

    // 0x1816dc6de: xor r8, rdx
    r8 = v6580;

    // 0x1816dc6e5: mov rcx, r8
    rcx = v6591;

    // 0x1816dc6ec: mov rax, r8
    rax = v6591;

    // 0x1816dc709: add rdi, rsi
    rdi = v6532;

    // 0x1816dc70c: mov rcx, rax
    rcx = v6631;

    // 0x1816dc70f: sub rcx, rdi
    rcx = t57;

    // 0x1816dc71c: add r11, rcx
    r11 = t58;

    // 0x1816dc729: mov r8, rbx
    r8 = v5395;

    // 0x1816dc733: mov rcx, r8
    rcx = v6692;

    // 0x1816dc73a: mov rdx, r8
    rdx = v6692;

    // 0x1816dc741: shr rdx, cl
    rdx = v6707;

    // 0x1816dc748: add r11, rdi
    r11 = v6653;

    // 0x1816dc752: mov rsi, rbx
    rsi = v5395;

    // 0x1816dc766: mov rcx, rsi
    rcx = v6755;

    // 0x1816dc76d: mov r8, rsi
    r8 = v6755;

    // 0x1816dc798: mov r8, rbx
    r8 = v5395;

    // 0x1816dc7a2: mov rcx, r8
    rcx = v6822;

    // 0x1816dc7a9: mov r9, r8
    r9 = v6822;

    // 0x1816dc7db: mov rcx, rbx
    rcx = v6887;

    // 0x1816dc7e2: mov r9, rbx
    r9 = v6887;

    // 0x1816dc806: mov r14, qword ptr [rbp - 0x80]
    r14 = v2796;

    // 0x1816dc80d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2958;

    // 0x1816dc81e: mov rcx, rax
    rcx = v6963;

    // 0x1816dc821: sub rcx, r11
    rcx = t59;

    // 0x1816dc82c: mov r13, r8
    r13 = v6975;

    // 0x1816dc831: mov r9, rdi
    r9 = v6954;

    // 0x1816dc837: lea rdi, [r11 + rcx]
    rdi = v6725;

    // 0x1816dc845: sub r8, rdi
    r8 = t60;

    // 0x1816dc85f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3774;

    // 0x1816dc86b: add rdi, r8
    rdi = v6994;

    // 0x1816dc86e: sub rax, rdi
    rax = t61;

    // 0x1816dc871: add r11, qword ptr [rbp - 0xb8]
    r11 = t62;

    // 0x1816dc878: add r11, rcx
    r11 = v7073;

    // 0x1816dc87b: add r11, r8
    r11 = v7081;

    // 0x1816dc88c: add r11, rcx
    r11 = t63;

    // 0x1816dc88f: add r11, rax
    r11 = v7103;

    // 0x1816dc896: mov rax, qword ptr [rbp - 0xd0]
    rax = v5858;

    // 0x1816dc89d: or rax, qword ptr [rbp - 0x60]
    rax = t64;

    // 0x1816dc8a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v6562;

    // 0x1816dc8a9: mov rsi, r15
    rsi = v7155;

    // 0x1816dc8c2: add rcx, r12
    rcx = v6438;

    // 0x1816dc8e1: mov rsi, r14
    rsi = v6950;

    // 0x1816dc8e7: sub rcx, r12
    rcx = v7209;

    // 0x1816dc8f6: mov rcx, r10
    rcx = v7006;

    // 0x1816dc8f9: mov r9, r13
    r9 = v6981;

    // 0x1816dc903: or rcx, r13
    rcx = v6981;

    // 0x1816dc906: mov r12, qword ptr [rbp - 0x18]
    r12 = v6485;

    // 0x1816dc90a: mov r8, r12
    r8 = v7268;

    // 0x1816dc90d: mov r10, qword ptr [rbp - 0x30]
    r10 = v6204;

    // 0x1816dc911: or r8, r10
    r8 = v7272;

    // 0x1816dc914: mov r11, rdx
    r11 = v7050;

    // 0x1816dc917: or rdx, rcx
    rdx = v7261;

    // 0x1816dc91e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x1816dc925: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3149;

    // 0x1816dc929: sub rdi, rdx
    rdi = t65;

    // 0x1816dc934: or r8, r15
    r8 = v7155;

    // 0x1816dc94f: mov r9, qword ptr [rbp - 0x110]
    r9 = v3175;

    // 0x1816dc956: imul r14, r9
    r14 = t66;

    // 0x1816dc95e: add r14, r9
    r14 = v7364;

    // 0x1816dc961: sub r9, rdx
    r9 = t67;

    // 0x1816dc964: sub r9, r8
    r9 = v7382;

    // 0x1816dc972: mov rdi, rcx
    rdi = v7261;

    // 0x1816dc975: or rdi, r10
    rdi = v7272;

    // 0x1816dc978: mov rax, r15
    rax = v7155;

    // 0x1816dc97b: or rax, r12
    rax = v7268;

    // 0x1816dc97e: mov r15, qword ptr [rbp - 8]
    r15 = t68;

    // 0x1816dc982: or r15, rax
    r15 = v7436;

    // 0x1816dc989: or r15, rdi
    r15 = v7438;

    // 0x1816dc98c: or r15, r11
    r15 = v7456;

    // 0x1816dc999: imul rcx, r15
    rcx = t69;

    // 0x1816dc9a7: add r15, rcx
    r15 = t70;

    // 0x1816dc9aa: imul r15, qword ptr [rbp - 0x118]
    r15 = t71;

    // 0x1816dc9b2: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1816dc9b9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7111;

    // 0x1816dc9e0: xor r15, qword ptr [rbp - 0xa8]
    r15 = t72;

    // 0x1816dc9e7: mov rdx, r15
    rdx = v7535;

    // 0x1816dc9ea: mov r10, qword ptr [rbp - 0x38]
    r10 = v6114;

    // 0x1816dc9ee: imul rdx, r10
    rdx = t73;

    // 0x1816dc9fc: imul rcx, rdx
    rcx = t74;

    // 0x1816dca00: add rcx, r15
    rcx = t75;

    // 0x1816dca03: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3123;

    // 0x1816dca0a: sub rsi, r15
    rsi = t76;

    // 0x1816dca17: imul r15, rdx
    r15 = t77;

    // 0x1816dca1b: add r15, rsi
    r15 = t78;

    // 0x1816dca1e: or rax, rdi
    rax = v7420;

    // 0x1816dca21: or rax, r11
    rax = v7281;

    // 0x1816dca24: mov rdi, r11
    rdi = v7281;

    // 0x1816dca2b: add rax, rcx
    rax = v7556;

    // 0x1816dca4b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3110;

    // 0x1816dca66: imul rdx, r10
    rdx = t79;

    // 0x1816dca77: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3136;

    // 0x1816dca7e: imul rcx, rsi
    rcx = t80;

    // 0x1816dca82: sub rsi, rax
    rsi = t81;

    // 0x1816dca85: sub rsi, rdx
    rsi = t82;

    // 0x1816dca92: add rsi, r15
    rsi = t83;

    // 0x1816dca95: mov r11, qword ptr [rbp - 0x78]
    r11 = v7274;

    // 0x1816dca9d: sub rcx, rax
    rcx = t84;

    // 0x1816dcaa0: sub rcx, rdx
    rcx = t85;

    // 0x1816dcaa3: sub rcx, r11
    rcx = v7722;

    // 0x1816dcaa6: add rcx, r15
    rcx = t86;

    // 0x1816dcaa9: mov r10, qword ptr [rbp - 0x50]
    r10 = v6562;

    // 0x1816dcab1: sub rsi, r11
    rsi = v7700;

    // 0x1816dcab4: sub rsi, rcx
    rsi = v7752;

    // 0x1816dcabc: add rax, rdx
    rax = t87;

    // 0x1816dcabf: add rax, r11
    rax = v7772;

    // 0x1816dcac2: add rax, rcx
    rax = v7780;

    // 0x1816dcacf: add rcx, rax
    rcx = t88;

    // 0x1816dcad2: add rcx, rsi
    rcx = v7798;

    // 0x1816dcadd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7305;

    // 0x1816dcae1: sub rcx, r8
    rcx = v7825;

    // 0x1816dcae4: mov r11, qword ptr [rbp - 0x98]
    r11 = v2794;

    // 0x1816dcaeb: lea rax, [r8 + r11]
    rax = v7835;

    // 0x1816dcaef: add rax, r9
    rax = v7837;

    // 0x1816dcaf2: sub rcx, r9
    rcx = v7827;

    // 0x1816dcaf5: mov r15, rdi
    r15 = v7602;

    // 0x1816dcafc: add rcx, rax
    rcx = v7839;

    // 0x1816dcb07: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4991;

    // 0x1816dcb0e: or rcx, qword ptr [rbp - 0x100]
    rcx = v4789;

    // 0x1816dcb15: mov rax, qword ptr [rbp - 0xb0]
    rax = v2824;

    // 0x1816dcb1c: or rax, qword ptr [rbp - 0xf8]
    rax = v7889;

    // 0x1816dcb23: or rax, rcx
    rax = v7891;

    // 0x1816dcb26: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3162;

    // 0x1816dcb2d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5142;

    // 0x1816dcb34: sub rsi, rdi
    rsi = t89;

    // 0x1816dcb37: or rax, r15
    rax = v7898;

    // 0x1816dcb3a: imul rsi, rax
    rsi = v7909;

    // 0x1816dcb3e: mov rcx, rax
    rcx = v7917;

    // 0x1816dcb41: add rsi, rdi
    rsi = t90;

    // 0x1816dcb5e: imul rax, rcx
    rax = v7960;

    // 0x1816dcb6f: imul rcx, r11
    rcx = v7835;

    // 0x1816dcb85: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2858;

    // 0x1816dcb94: add rax, rcx
    rax = v7993;

    // 0x1816dcba9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3188;

    // 0x1816dcbb0: imul rax, rcx
    rax = t91;

    // 0x1816dcbb8: add rax, rcx
    rax = v8024;

    // 0x1816dcbcd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3201;

    // 0x1816dcbd4: imul rax, rcx
    rax = t92;

    // 0x1816dcbdc: add rax, rcx
    rax = v8055;

    // 0x1816dcbf6: add rbx, rax
    rbx = v8086;

    // 0x1816dcbf9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7216;

    // 0x1816dcbfd: add rcx, rax
    rcx = v8098;

    // 0x1816dcc00: mov rax, rbx
    rax = v8090;

    // 0x1816dcc03: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6981;

    // 0x1816dcc0e: sub rcx, rax
    rcx = v8100;

    // 0x1816dcc11: mov rdx, rcx
    rdx = v8116;

    // 0x1816dcc21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7180;

    // 0x1816dcc25: add rdx, rax
    rdx = v8112;

    // 0x1816dcc28: sub rbx, rax
    rbx = v8090;

    // 0x1816dcc2b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7006;

    // 0x1816dcc36: add rdx, rcx
    rdx = v8156;

    // 0x1816dcc39: sub rbx, rcx
    rbx = v8146;

    // 0x1816dcc40: add rbx, rdx
    rbx = v8160;

    // 0x1816dcc4b: mov rdx, r10
    rdx = v7746;

    // 0x1816dcc4e: mov r13, r10
    r13 = v7746;

    // 0x1816dcc51: mov r9, qword ptr [rbp - 0x140]
    r9 = v3214;

    // 0x1816dcc78: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5230;

    // 0x1816dcc81: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5126;

    // 0x1816dcc8d: mov r10, rsi
    r10 = v8221;

    // 0x1816dcc92: mov rsi, rdi
    rsi = v8234;

    // 0x1816dcc98: add rax, r9
    rax = v8203;

    // 0x1816dcc9b: mov rdx, rcx
    rdx = v8217;

    // 0x1816dcc9e: sub rdx, r9
    rdx = t93;

    // 0x1816dccc3: or rsi, r8
    rsi = v8315;

    // 0x1816dcce2: add rdi, rdx
    rdi = t94;

    // 0x1816dcce5: add r8, rdx
    r8 = t95;

    // 0x1816dccf2: imul rdx, r9
    rdx = t96;

    // 0x1816dccf6: add rdx, rcx
    rdx = v8366;

    // 0x1816dccf9: mov rbx, r11
    rbx = v8110;

    // 0x1816dcd00: add rax, rdi
    rax = v8262;

    // 0x1816dcd03: sub r8, rdi
    r8 = v8356;

    // 0x1816dcd06: sub rdx, rdi
    rdx = v8370;

    // 0x1816dcd0d: add rax, r8
    rax = v8384;

    // 0x1816dcd10: sub rdx, r8
    rdx = v8400;

    // 0x1816dcd17: add rdx, rax
    rdx = v8412;

    // 0x1816dcd30: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3227;

    // 0x1816dcd3b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6204;

    // 0x1816dcd3f: mov r10, qword ptr [rbp - 8]
    r10 = v7438;

    // 0x1816dcd43: or r10, r9
    r10 = v8463;

    // 0x1816dcd5c: add rax, rsi
    rax = v8457;

    // 0x1816dcd6d: mov r8, qword ptr [rbp - 0x48]
    r8 = v5674;

    // 0x1816dcd87: add rcx, r10
    rcx = v8492;

    // 0x1816dcd8a: add rdx, rcx
    rdx = v8500;

    // 0x1816dcd8d: add rsi, rcx
    rsi = v8506;

    // 0x1816dcda2: add rax, rdx
    rax = v8544;

    // 0x1816dcda5: sub rsi, rdx
    rsi = v8530;

    // 0x1816dcda8: sub r10, rdx
    r10 = v8492;

    // 0x1816dcdab: mov rdx, r10
    rdx = v8564;

    // 0x1816dcdae: add rdx, rcx
    rdx = v8540;

    // 0x1816dcdb5: add rax, rsi
    rax = v8582;

    // 0x1816dcdb8: sub rdx, rsi
    rdx = v8574;

    // 0x1816dcdbf: add rdx, rax
    rdx = v8586;

    // 0x1816dcdd4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5807;

    // 0x1816dcdd8: sub rax, rcx
    rax = t97;

    // 0x1816dcddf: add rax, rcx
    rax = v8627;

    // 0x1816dcde2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6514;

    // 0x1816dcde9: sub rdx, rax
    rdx = t98;

    // 0x1816dcdf6: add rcx, rdx
    rcx = t99;

    // 0x1816dcdf9: mov r8, qword ptr [rbp - 0x18]
    r8 = v6485;

    // 0x1816dce01: add rcx, rax
    rcx = v8641;

    // 0x1816dce04: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6631;

    // 0x1816dce08: sub rdx, rcx
    rdx = t100;

    // 0x1816dce15: add rax, rdx
    rax = t101;

    // 0x1816dce1c: add rax, rcx
    rax = v8675;

    // 0x1816dce29: mov rdx, rcx
    rdx = v8715;

    // 0x1816dce2c: sub rdx, rax
    rdx = t102;

    // 0x1816dce33: lea rsi, [rax + rdx]
    rsi = v8707;

    // 0x1816dce41: sub rdi, rsi
    rdi = t103;

    // 0x1816dce48: add rsi, rdi
    rsi = v8731;

    // 0x1816dce4b: sub rcx, rsi
    rcx = t104;

    // 0x1816dce4e: add rax, qword ptr [rbp - 0xb8]
    rax = t105;

    // 0x1816dce55: add rax, rdx
    rax = v8763;

    // 0x1816dce58: add rax, rdi
    rax = v8771;

    // 0x1816dce65: add rdx, rax
    rdx = t106;

    // 0x1816dce6c: add rdx, rcx
    rdx = v8789;

    // 0x1816dce81: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6114;

    // 0x1816dce85: imul rax, rdx
    rax = t107;

    // 0x1816dce93: imul rcx, rdx
    rcx = t108;

    // 0x1816dcea1: add rdx, rcx
    rdx = t109;

    // 0x1816dcea8: sub rcx, rdx
    rcx = v8830;

    // 0x1816dceb5: add rsi, rcx
    rsi = t110;

    // 0x1816dcebc: sub rcx, rsi
    rcx = v8848;

    // 0x1816dcec9: add rdi, rcx
    rdi = t111;

    // 0x1816dced0: sub rcx, rdi
    rcx = v8870;

    // 0x1816dcedd: lea r9, [rcx + r8]
    r9 = t112;

    // 0x1816dcee5: sub rcx, r9
    rcx = v8892;

    // 0x1816dcef2: add r10, rcx
    r10 = t113;

    // 0x1816dcef5: add r10, 0x4ffad
    r10 = t114;

    // 0x1816dcf00: sub rcx, r10
    rcx = v8908;

    // 0x1816dcf03: add rcx, r8
    rcx = t115;

    // 0x1816dcf0a: add rax, qword ptr [rbp - 0xa0]
    rax = t116;

    // 0x1816dcf11: add rax, rdx
    rax = v8958;

    // 0x1816dcf14: add rax, rsi
    rax = v8966;

    // 0x1816dcf17: add rax, rdi
    rax = v8974;

    // 0x1816dcf1a: add rax, r9
    rax = v8982;

    // 0x1816dcf1d: add rax, r10
    rax = v8990;

    // 0x1816dcf20: add rax, rcx
    rax = v8998;

    // 0x1816dcf23: add rax, qword ptr [rbp - 0x10]
    rax = t117;

    // 0x1816dcf31: add rcx, rax
    rcx = t118;

    // 0x1816dcf3b: pop rbp
    rbp = v2057;

    // 0x1803b8783: mov rsp, r12
    rsp = v7490;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7486;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7608;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7806;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7861;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7930;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7374;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7976;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8003;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8034;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8065;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8180;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8432;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8606;

    // 0x180198963: mov rdi, rcx
    rdi = v9072;

    // 0x180198970: mov r8, rcx
    r8 = v9072;

    // 0x180198973: imul r8, rax
    r8 = t119;

    // 0x180198977: mov r14, r8
    r14 = v9210;

    // 0x18019897a: shr r14, 0x20
    r14 = t120;

    // 0x18019897e: mov rcx, r8
    rcx = v9210;

    // 0x180198981: shr rcx, 0x3c
    rcx = t121;

    // 0x180198985: shr r14, cl
    r14 = t122;

    // 0x180198988: mov rsi, rdx
    rsi = v9074;

    // 0x18019898b: xor r14, r8
    r14 = t123;

    // 0x18019898e: imul r14, rax
    r14 = t124;

    // 0x180198992: xor r14, rdi
    r14 = t125;

    // 0x18019899f: imul rax, r14
    rax = t126;

    // 0x1801989aa: neg rax
    rax = t127;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t128;

    // 0x1801989c6: neg rax
    rax = t129;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t130;

    // 0x1801989e2: neg rax
    rax = t131;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t132;

    // 0x180198a01: xor r8, rdi
    r8 = t133;

    // 0x180198a04: xor r8, rax
    r8 = t134;

    // 0x180198a11: imul rax, r14
    rax = t135;

    // 0x180198a1c: sub r9, rax
    r9 = t136;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee7f = t144;
    *(uint8_t*)0x7fff001fee7e = t145;
    *(uint8_t*)0x7fff001fee7d = t146;
    *(uint8_t*)0x7fff001fee7c = t147;
    *(uint8_t*)0x7fff001fee7b = t148;
    *(uint8_t*)0x7fff001fee7a = t149;
    *(uint8_t*)0x7fff001fee79 = t150;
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
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001feebf = t158;
    *(uint8_t*)0x7fff001feebe = t159;
    *(uint8_t*)0x7fff001feebd = t160;
    *(uint8_t*)0x7fff001feebc = t161;
    *(uint8_t*)0x7fff001feebb = t162;
    *(uint8_t*)0x7fff001feeba = t163;
    *(uint8_t*)0x7fff001feeb9 = t164;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t165;
    *(uint8_t*)0x7fff001feec6 = t166;
    *(uint8_t*)0x7fff001feec5 = t167;
    *(uint8_t*)0x7fff001feec4 = t168;
    *(uint8_t*)0x7fff001feec3 = t169;
    *(uint8_t*)0x7fff001feec2 = t170;
    *(uint8_t*)0x7fff001feec1 = t171;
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
    *(uint8_t*)0x7fff001feee7 = t172;
    *(uint8_t*)0x7fff001feee6 = t173;
    *(uint8_t*)0x7fff001feee5 = t174;
    *(uint8_t*)0x7fff001feee4 = t175;
    *(uint8_t*)0x7fff001feee3 = t176;
    *(uint8_t*)0x7fff001feee2 = t177;
    *(uint8_t*)0x7fff001feee1 = t178;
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
    *(uint8_t*)0x7fff001feeff = t179;
    *(uint8_t*)0x7fff001feefe = t180;
    *(uint8_t*)0x7fff001feefd = t181;
    *(uint8_t*)0x7fff001feefc = t182;
    *(uint8_t*)0x7fff001feefb = t183;
    *(uint8_t*)0x7fff001feefa = t184;
    *(uint8_t*)0x7fff001feef9 = t185;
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
    *(uint8_t*)0x7fff001fef0f = t186;
    *(uint8_t*)0x7fff001fef0e = t187;
    *(uint8_t*)0x7fff001fef0d = t188;
    *(uint8_t*)0x7fff001fef0c = t189;
    *(uint8_t*)0x7fff001fef0b = t190;
    *(uint8_t*)0x7fff001fef0a = t191;
    *(uint8_t*)0x7fff001fef09 = t192;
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
    *(uint8_t*)0x7fff001fef37 = t193;
    *(uint8_t*)0x7fff001fef36 = t194;
    *(uint8_t*)0x7fff001fef35 = t195;
    *(uint8_t*)0x7fff001fef34 = t196;
    *(uint8_t*)0x7fff001fef33 = t197;
    *(uint8_t*)0x7fff001fef32 = t198;
    *(uint8_t*)0x7fff001fef31 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef7f = t207;
    *(uint8_t*)0x7fff001fef7e = t208;
    *(uint8_t*)0x7fff001fef7d = t209;
    *(uint8_t*)0x7fff001fef7c = t210;
    *(uint8_t*)0x7fff001fef7b = t211;
    *(uint8_t*)0x7fff001fef7a = t212;
    *(uint8_t*)0x7fff001fef79 = t213;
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
    *(uint8_t*)0x7fff001fefbf = t214;
    *(uint8_t*)0x7fff001fefbe = t215;
    *(uint8_t*)0x7fff001fefbd = t216;
    *(uint8_t*)0x7fff001fefbc = t217;
    *(uint8_t*)0x7fff001fefbb = t218;
    *(uint8_t*)0x7fff001fefba = t219;
    *(uint8_t*)0x7fff001fefb9 = t220;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ac6c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18009d52f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18009d540: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816dbb86: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816dbbc2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea7cc507fc97e381;

    // 0x1816dbbc8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2824;

    // 0x1816dbbdb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea7cc507fc97e382;

    // 0x1816dbbec: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v2858;

    // 0x1816dbc0d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2856;

    // 0x1816dbc1b: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5287390378b11627;

    // 0x1816dbc2f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5287390378b11628;

    // 0x1816dbc35: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0x3d;
    *(uint8_t*)0x7fff001fedb5 = 0x6e;
    *(uint8_t*)0x7fff001fedb4 = 0x47;
    *(uint8_t*)0x7fff001fedb3 = 0x74;
    *(uint8_t*)0x7fff001fedb2 = 0xa8;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1816dbc3d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x1816dbc5f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x1816dbc6d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t221;
    *(uint8_t*)0x7fff001fed9e = t222;
    *(uint8_t*)0x7fff001fed9d = t223;
    *(uint8_t*)0x7fff001fed9c = t224;
    *(uint8_t*)0x7fff001fed9b = t225;
    *(uint8_t*)0x7fff001fed9a = t226;
    *(uint8_t*)0x7fff001fed99 = t227;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1816dbc82: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x8d;
    *(uint8_t*)0x7fff001fed7e = 0x79;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x7b;
    *(uint8_t*)0x7fff001fed7a = 0x74;
    *(uint8_t*)0x7fff001fed79 = 0xe5;
    *(uint64_t*)0x7fff001fed78 = v3071;

    // 0x1816dbc8e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t228;
    *(uint8_t*)0x7fff001fedfe = t229;
    *(uint8_t*)0x7fff001fedfd = t230;
    *(uint8_t*)0x7fff001fedfc = t231;
    *(uint8_t*)0x7fff001fedfb = t232;
    *(uint8_t*)0x7fff001fedfa = t233;
    *(uint8_t*)0x7fff001fedf9 = t234;
    *(uint64_t*)0x7fff001fedf8 = v3084;

    // 0x1816dbc97: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t235;
    *(uint8_t*)0x7fff001fed1e = t236;
    *(uint8_t*)0x7fff001fed1d = t237;
    *(uint8_t*)0x7fff001fed1c = t238;
    *(uint8_t*)0x7fff001fed1b = t239;
    *(uint8_t*)0x7fff001fed1a = t240;
    *(uint8_t*)0x7fff001fed19 = t241;
    *(uint64_t*)0x7fff001fed18 = v3097;

    // 0x1816dbca3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v3110;

    // 0x1816dbcaf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t242;
    *(uint8_t*)0x7fff001fed16 = t243;
    *(uint8_t*)0x7fff001fed15 = t244;
    *(uint8_t*)0x7fff001fed14 = t245;
    *(uint8_t*)0x7fff001fed13 = t246;
    *(uint8_t*)0x7fff001fed12 = t247;
    *(uint8_t*)0x7fff001fed11 = t248;
    *(uint64_t*)0x7fff001fed10 = v3123;

    // 0x1816dbcbe: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t249;
    *(uint8_t*)0x7fff001fed0e = t250;
    *(uint8_t*)0x7fff001fed0d = t251;
    *(uint8_t*)0x7fff001fed0c = t252;
    *(uint8_t*)0x7fff001fed0b = t253;
    *(uint8_t*)0x7fff001fed0a = t254;
    *(uint8_t*)0x7fff001fed09 = t255;
    *(uint64_t*)0x7fff001fed08 = v3136;

    // 0x1816dbccd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t256;
    *(uint8_t*)0x7fff001fedde = t257;
    *(uint8_t*)0x7fff001feddd = t258;
    *(uint8_t*)0x7fff001feddc = t259;
    *(uint8_t*)0x7fff001feddb = t260;
    *(uint8_t*)0x7fff001fedda = t261;
    *(uint8_t*)0x7fff001fedd9 = t262;
    *(uint64_t*)0x7fff001fedd8 = v3149;

    // 0x1816dbcd9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t263;
    *(uint8_t*)0x7fff001fed8e = t264;
    *(uint8_t*)0x7fff001fed8d = t265;
    *(uint8_t*)0x7fff001fed8c = t266;
    *(uint8_t*)0x7fff001fed8b = t267;
    *(uint8_t*)0x7fff001fed8a = t268;
    *(uint8_t*)0x7fff001fed89 = t269;
    *(uint64_t*)0x7fff001fed88 = v3162;

    // 0x1816dbce8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v3175;

    // 0x1816dbcf7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t277;
    *(uint8_t*)0x7fff001fed06 = t278;
    *(uint8_t*)0x7fff001fed05 = t279;
    *(uint8_t*)0x7fff001fed04 = t280;
    *(uint8_t*)0x7fff001fed03 = t281;
    *(uint8_t*)0x7fff001fed02 = t282;
    *(uint8_t*)0x7fff001fed01 = t283;
    *(uint64_t*)0x7fff001fed00 = v3188;

    // 0x1816dbd06: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t284;
    *(uint8_t*)0x7fff001fecfe = t285;
    *(uint8_t*)0x7fff001fecfd = t286;
    *(uint8_t*)0x7fff001fecfc = t287;
    *(uint8_t*)0x7fff001fecfb = t288;
    *(uint8_t*)0x7fff001fecfa = t289;
    *(uint8_t*)0x7fff001fecf9 = t290;
    *(uint64_t*)0x7fff001fecf8 = v3201;

    // 0x1816dbd15: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t291;
    *(uint8_t*)0x7fff001fecf6 = t292;
    *(uint8_t*)0x7fff001fecf5 = t293;
    *(uint8_t*)0x7fff001fecf4 = t294;
    *(uint8_t*)0x7fff001fecf3 = t295;
    *(uint8_t*)0x7fff001fecf2 = t296;
    *(uint8_t*)0x7fff001fecf1 = t297;
    *(uint64_t*)0x7fff001fecf0 = v3214;

    // 0x1816dbd24: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3227;

    // 0x1816dbd35: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff097 = t298;
    *(uint8_t*)0x7fff001ff096 = t299;
    *(uint8_t*)0x7fff001ff095 = t300;
    *(uint8_t*)0x7fff001ff094 = t301;
    *(uint8_t*)0x7fff001ff093 = t302;
    *(uint8_t*)0x7fff001ff092 = t303;
    *(uint8_t*)0x7fff001ff091 = t304;
    *(uint64_t*)0x7fff001ff090 = v3063;

    // 0x1816dbd50: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3264;

    // 0x1816dbd70: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3305;

    // 0x1816dbd92: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3328;

    // 0x1816dbd9f: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dbdc2: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1816dbe37: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3420;

    // 0x1816dbee6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3774;

    // 0x1816dbef2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3801;

    // 0x1816dbf33: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dbf3a: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dbf83: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfff248c9;

    // 0x1816dbfd1: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x94e26;

    // 0x1816dbfd9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfffdb737;

    // 0x1816dc011: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x2;

    // 0x1816dc01c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dc06b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x7e6f;

    // 0x1816dc085: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1816dc08b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x67c40;

    // 0x1816dc096: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4545;

    // 0x1816dc16d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4789;

    // 0x1816dc1a0: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4771;

    // 0x1816dc1b9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4887;

    // 0x1816dc205: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dc20b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4991;

    // 0x1816dc21d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5008;

    // 0x1816dc299: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x11;
    *(uint8_t*)0x7fff001fed4a = 0xa6;
    *(uint8_t*)0x7fff001fed49 = 0x7c;
    *(uint64_t*)0x7fff001fed48 = v5142;

    // 0x1816dc2b9: cmp rax, rsi
    *(bytes<0>*)<sym> = v5161;

    // 0x1816dc2ee: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x11;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v5230;

    // 0x1816dc31f: cmp dl, sil
    *(bytes<0>*)<sym> = 0xd;

    // 0x1816dc327: cmp dl, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1816dc347: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5126;

    // 0x1816dc367: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x67c00;

    // 0x1816dc370: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dc3cb: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816dc404: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x11;
    *(uint8_t*)0x7fff001fedea = 0xa6;
    *(uint8_t*)0x7fff001fede9 = 0x7c;
    *(uint64_t*)0x7fff001fede8 = v5674;

    // 0x1816dc46d: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t305;
    *(uint8_t*)0x7fff001fedc6 = t306;
    *(uint8_t*)0x7fff001fedc5 = t307;
    *(uint8_t*)0x7fff001fedc4 = t308;
    *(uint8_t*)0x7fff001fedc3 = t309;
    *(uint8_t*)0x7fff001fedc2 = t310;
    *(uint8_t*)0x7fff001fedc1 = t311;
    *(uint64_t*)0x7fff001fedc0 = v5807;

    // 0x1816dc493: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5858;

    // 0x1816dc4dc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5945;

    // 0x1816dc523: cmp r8, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x1816dc529: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6054;

    // 0x1816dc55c: and r11d, esi
    *(bytes<0>*)<sym> = t313;

    // 0x1816dc55f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t314;
    *(uint8_t*)0x7fff001fedfe = t315;
    *(uint8_t*)0x7fff001fedfd = t316;
    *(uint8_t*)0x7fff001fedfc = t317;
    *(uint8_t*)0x7fff001fedfb = t318;
    *(uint8_t*)0x7fff001fedfa = t319;
    *(uint8_t*)0x7fff001fedf9 = t320;
    *(uint64_t*)0x7fff001fedf8 = v6114;

    // 0x1816dc5a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6204;

    // 0x1816dc5cb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x60e10f2a3d23a178;

    // 0x1816dc614: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x802f24a0834bc681;

    // 0x1816dc64b: mov dword ptr [r9 + r15], ecx
    *(uint8_t*)0x7fff001feda3 = 0x11;
    *(uint8_t*)0x7fff001feda2 = 0xa6;
    *(uint8_t*)0x7fff001feda1 = 0x7c;
    *(uint8_t*)0x7fff001feda0 = 0x4e;
    *(uint32_t*)0x7fff001feda0 = 0x11a67c4e;

    // 0x1816dc666: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f69165009712c62;

    // 0x1816dc69b: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6485;

    // 0x1816dc6a9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xbf;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0x56;
    *(uint8_t*)0x7fff001fed5c = 0x9c;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xe9;
    *(uint8_t*)0x7fff001fed59 = 0xab;
    *(uint64_t*)0x7fff001fed58 = v6514;

    // 0x1816dc6cd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6562;

    // 0x1816dc701: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xfa;
    *(uint8_t*)0x7fff001fedf6 = 0x8;
    *(uint8_t*)0x7fff001fedf5 = 0xb0;
    *(uint8_t*)0x7fff001fedf4 = 0xc8;
    *(uint8_t*)0x7fff001fedf3 = 0x4d;
    *(uint8_t*)0x7fff001fedf2 = 0xd9;
    *(uint8_t*)0x7fff001fedf1 = 0x6b;
    *(uint64_t*)0x7fff001fedf0 = v6631;

    // 0x1816dc850: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7006;

    // 0x1816dc892: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v7111;

    // 0x1816dc8a1: or qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t328;
    *(uint8_t*)0x7fff001fee2e = t329;
    *(uint8_t*)0x7fff001fee2d = t330;
    *(uint8_t*)0x7fff001fee2c = t331;
    *(uint8_t*)0x7fff001fee2b = t332;
    *(uint8_t*)0x7fff001fee2a = t333;
    *(uint8_t*)0x7fff001fee29 = t334;
    *(uint64_t*)0x7fff001fee28 = t68;

    // 0x1816dc8b0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7159;

    // 0x1816dc8c5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7180;

    // 0x1816dc8ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0x6;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0xd0;
    *(uint8_t*)0x7fff001fedd1 = 0xa9;
    *(uint64_t*)0x7fff001fedd0 = v7216;

    // 0x1816dc8fc: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6981;

    // 0x1816dc91a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7283;

    // 0x1816dc92c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v7305;

    // 0x1816dc930: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7274;

    // 0x1816dc96b: or qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2824;

    // 0x1816dc985: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t342;
    *(uint8_t*)0x7fff001fee2e = t343;
    *(uint8_t*)0x7fff001fee2d = t344;
    *(uint8_t*)0x7fff001fee2c = t345;
    *(uint8_t*)0x7fff001fee2b = t346;
    *(uint8_t*)0x7fff001fee2a = t347;
    *(uint8_t*)0x7fff001fee29 = t348;
    *(uint64_t*)0x7fff001fee28 = v7438;

    // 0x1816dc9bd: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t349;
    *(uint8_t*)0x7fff001fee46 = t350;
    *(uint8_t*)0x7fff001fee45 = t351;
    *(uint8_t*)0x7fff001fee44 = t352;
    *(uint8_t*)0x7fff001fee43 = t353;
    *(uint8_t*)0x7fff001fee42 = t354;
    *(uint8_t*)0x7fff001fee41 = t355;
    *(uint64_t*)0x7fff001fee40 = v7492;

    // 0x1816dc9c1: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
    *(uint64_t*)0x7fff001fee78 = v7486;

    // 0x1816dca2e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t363;
    *(uint8_t*)0x7fff001feebe = t364;
    *(uint8_t*)0x7fff001feebd = t365;
    *(uint8_t*)0x7fff001feebc = t366;
    *(uint8_t*)0x7fff001feebb = t367;
    *(uint8_t*)0x7fff001feeba = t368;
    *(uint8_t*)0x7fff001feeb9 = t369;
    *(uint64_t*)0x7fff001feeb8 = v7608;

    // 0x1816dcad5: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t370;
    *(uint8_t*)0x7fff001feec6 = t371;
    *(uint8_t*)0x7fff001feec5 = t372;
    *(uint8_t*)0x7fff001feec4 = t373;
    *(uint8_t*)0x7fff001feec3 = t374;
    *(uint8_t*)0x7fff001feec2 = t375;
    *(uint8_t*)0x7fff001feec1 = t376;
    *(uint64_t*)0x7fff001feec0 = v7806;

    // 0x1816dcaff: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t377;
    *(uint8_t*)0x7fff001feee6 = t378;
    *(uint8_t*)0x7fff001feee5 = t379;
    *(uint8_t*)0x7fff001feee4 = t380;
    *(uint8_t*)0x7fff001feee3 = t381;
    *(uint8_t*)0x7fff001feee2 = t382;
    *(uint8_t*)0x7fff001feee1 = t383;
    *(uint64_t*)0x7fff001feee0 = v7861;

    // 0x1816dcb44: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t384;
    *(uint8_t*)0x7fff001feefe = t385;
    *(uint8_t*)0x7fff001feefd = t386;
    *(uint8_t*)0x7fff001feefc = t387;
    *(uint8_t*)0x7fff001feefb = t388;
    *(uint8_t*)0x7fff001feefa = t389;
    *(uint8_t*)0x7fff001feef9 = t390;
    *(uint64_t*)0x7fff001feef8 = v7930;

    // 0x1816dcb4c: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t391;
    *(uint8_t*)0x7fff001fef0e = t392;
    *(uint8_t*)0x7fff001fef0d = t393;
    *(uint8_t*)0x7fff001fef0c = t394;
    *(uint8_t*)0x7fff001fef0b = t395;
    *(uint8_t*)0x7fff001fef0a = t396;
    *(uint8_t*)0x7fff001fef09 = t397;
    *(uint64_t*)0x7fff001fef08 = v7374;

    // 0x1816dcb73: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t398;
    *(uint8_t*)0x7fff001fef36 = t399;
    *(uint8_t*)0x7fff001fef35 = t400;
    *(uint8_t*)0x7fff001fef34 = t401;
    *(uint8_t*)0x7fff001fef33 = t402;
    *(uint8_t*)0x7fff001fef32 = t403;
    *(uint8_t*)0x7fff001fef31 = t404;
    *(uint64_t*)0x7fff001fef30 = v7976;

    // 0x1816dcb97: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8003;

    // 0x1816dcbbb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
    *(uint64_t*)0x7fff001fef60 = v8034;

    // 0x1816dcbdf: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t412;
    *(uint8_t*)0x7fff001fef7e = t413;
    *(uint8_t*)0x7fff001fef7d = t414;
    *(uint8_t*)0x7fff001fef7c = t415;
    *(uint8_t*)0x7fff001fef7b = t416;
    *(uint8_t*)0x7fff001fef7a = t417;
    *(uint8_t*)0x7fff001fef79 = t418;
    *(uint64_t*)0x7fff001fef78 = v8065;

    // 0x1816dcc43: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8180;

    // 0x1816dcca4: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffb3;

    // 0x1816dccab: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x9a;

    // 0x1816dcd1a: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t419;
    *(uint8_t*)0x7fff001fefbe = t420;
    *(uint8_t*)0x7fff001fefbd = t421;
    *(uint8_t*)0x7fff001fefbc = t422;
    *(uint8_t*)0x7fff001fefbb = t423;
    *(uint8_t*)0x7fff001fefba = t424;
    *(uint8_t*)0x7fff001fefb9 = t425;
    *(uint64_t*)0x7fff001fefb8 = v8432;

    // 0x1816dcdc2: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v8606;

    // 0x1816dce6f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v8801;

    // 0x1803b8786: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1803b878b;

    // 0x1803b8793: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1803b8798;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t433;
    *(uint8_t*)0x7fff001feff6 = t434;
    *(uint8_t*)0x7fff001feff5 = t435;
    *(uint8_t*)0x7fff001feff4 = t436;
    *(uint8_t*)0x7fff001feff3 = t437;
    *(uint8_t*)0x7fff001feff2 = t438;
    *(uint8_t*)0x7fff001feff1 = t439;
    *(uint64_t*)0x7fff001feff0 = v9080;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t440;
    *(uint8_t*)0x7fff001fefee = t441;
    *(uint8_t*)0x7fff001fefed = t442;
    *(uint8_t*)0x7fff001fefec = t443;
    *(uint8_t*)0x7fff001fefeb = t444;
    *(uint8_t*)0x7fff001fefea = t445;
    *(uint8_t*)0x7fff001fefe9 = t446;
    *(uint64_t*)0x7fff001fefe8 = v9084;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t447;
    *(uint8_t*)0x7fff001fefe6 = t448;
    *(uint8_t*)0x7fff001fefe5 = t449;
    *(uint8_t*)0x7fff001fefe4 = t450;
    *(uint8_t*)0x7fff001fefe3 = t451;
    *(uint8_t*)0x7fff001fefe2 = t452;
    *(uint8_t*)0x7fff001fefe1 = t453;
    *(uint64_t*)0x7fff001fefe0 = v9100;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t454;
    *(uint8_t*)0x7fff001fefde = t455;
    *(uint8_t*)0x7fff001fefdd = t456;
    *(uint8_t*)0x7fff001fefdc = t457;
    *(uint8_t*)0x7fff001fefdb = t458;
    *(uint8_t*)0x7fff001fefda = t459;
    *(uint8_t*)0x7fff001fefd9 = t460;
    *(uint64_t*)0x7fff001fefd8 = v9058;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t461;
    *(uint8_t*)0x7fff001fefd6 = t462;
    *(uint8_t*)0x7fff001fefd5 = t463;
    *(uint8_t*)0x7fff001fefd4 = t464;
    *(uint8_t*)0x7fff001fefd3 = t465;
    *(uint8_t*)0x7fff001fefd2 = t466;
    *(uint8_t*)0x7fff001fefd1 = t467;
    *(uint64_t*)0x7fff001fefd0 = v9092;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x1cdf4ba8d1660c2e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t468;
    *(uint8_t*)0x36c5a449fbf501f8 = t468;

    // 0x1cdf4ba8d1660c30: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t469;
    *(uint8_t*)0x36c5a449fbf501f8 = t469;

    // 0x1cdf4ba8d1660c32: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t470;
    *(uint8_t*)0x36c5a449fbf501f8 = t470;

    // 0x1cdf4ba8d1660c34: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t471;
    *(uint8_t*)0x36c5a449fbf501f8 = t471;

    // 0x1cdf4ba8d1660c36: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t472;
    *(uint8_t*)0x36c5a449fbf501f8 = t472;

    // 0x1cdf4ba8d1660c38: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t473;
    *(uint8_t*)0x36c5a449fbf501f8 = t473;

    // 0x1cdf4ba8d1660c3a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t474;
    *(uint8_t*)0x36c5a449fbf501f8 = t474;

    // 0x1cdf4ba8d1660c3c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t475;
    *(uint8_t*)0x36c5a449fbf501f8 = t475;

    // 0x1cdf4ba8d1660c3e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t476;
    *(uint8_t*)0x36c5a449fbf501f8 = t476;

    // 0x1cdf4ba8d1660c40: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t477;
    *(uint8_t*)0x36c5a449fbf501f8 = t477;

    // 0x1cdf4ba8d1660c42: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t478;
    *(uint8_t*)0x36c5a449fbf501f8 = t478;

    // 0x1cdf4ba8d1660c44: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t479;
    *(uint8_t*)0x36c5a449fbf501f8 = t479;

    // 0x1cdf4ba8d1660c46: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t480;
    *(uint8_t*)0x36c5a449fbf501f8 = t480;

    // 0x1cdf4ba8d1660c48: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t481;
    *(uint8_t*)0x36c5a449fbf501f8 = t481;

    // 0x1cdf4ba8d1660c4a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t482;
    *(uint8_t*)0x36c5a449fbf501f8 = t482;

    // 0x1cdf4ba8d1660c4c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t483;
    *(uint8_t*)0x36c5a449fbf501f8 = t483;

    // 0x1cdf4ba8d1660c4e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t484;
    *(uint8_t*)0x36c5a449fbf501f8 = t484;

    // 0x1cdf4ba8d1660c50: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t485;
    *(uint8_t*)0x36c5a449fbf501f8 = t485;

    // 0x1cdf4ba8d1660c52: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t486;
    *(uint8_t*)0x36c5a449fbf501f8 = t486;

    // 0x1cdf4ba8d1660c54: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t487;
    *(uint8_t*)0x36c5a449fbf501f8 = t487;

    // 0x1cdf4ba8d1660c56: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t488;
    *(uint8_t*)0x36c5a449fbf501f8 = t488;

    // 0x1cdf4ba8d1660c58: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t489;
    *(uint8_t*)0x36c5a449fbf501f8 = t489;

    // 0x1cdf4ba8d1660c5a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t490;
    *(uint8_t*)0x36c5a449fbf501f8 = t490;

    // 0x1cdf4ba8d1660c5c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t491;
    *(uint8_t*)0x36c5a449fbf501f8 = t491;

    // 0x1cdf4ba8d1660c5e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t492;
    *(uint8_t*)0x36c5a449fbf501f8 = t492;

    // 0x1cdf4ba8d1660c60: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t493;
    *(uint8_t*)0x36c5a449fbf501f8 = t493;

    // 0x1cdf4ba8d1660c62: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t494;
    *(uint8_t*)0x36c5a449fbf501f8 = t494;

    // 0x1cdf4ba8d1660c64: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t495;
    *(uint8_t*)0x36c5a449fbf501f8 = t495;

    // 0x1cdf4ba8d1660c66: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t496;
    *(uint8_t*)0x36c5a449fbf501f8 = t496;

    // 0x1cdf4ba8d1660c68: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t497;
    *(uint8_t*)0x36c5a449fbf501f8 = t497;

    // 0x1cdf4ba8d1660c6a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t498;
    *(uint8_t*)0x36c5a449fbf501f8 = t498;

    // 0x1cdf4ba8d1660c6c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t499;
    *(uint8_t*)0x36c5a449fbf501f8 = t499;

    // 0x1cdf4ba8d1660c6e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t500;
    *(uint8_t*)0x36c5a449fbf501f8 = t500;

    // 0x1cdf4ba8d1660c70: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t501;
    *(uint8_t*)0x36c5a449fbf501f8 = t501;

    // 0x1cdf4ba8d1660c72: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t502;
    *(uint8_t*)0x36c5a449fbf501f8 = t502;

    // 0x1cdf4ba8d1660c74: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t503;
    *(uint8_t*)0x36c5a449fbf501f8 = t503;

    // 0x1cdf4ba8d1660c76: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t504;
    *(uint8_t*)0x36c5a449fbf501f8 = t504;

    // 0x1cdf4ba8d1660c78: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t505;
    *(uint8_t*)0x36c5a449fbf501f8 = t505;

    // 0x1cdf4ba8d1660c7a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t506;
    *(uint8_t*)0x36c5a449fbf501f8 = t506;

    // 0x1cdf4ba8d1660c7c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t507;
    *(uint8_t*)0x36c5a449fbf501f8 = t507;

    // 0x1cdf4ba8d1660c7e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t508;
    *(uint8_t*)0x36c5a449fbf501f8 = t508;

    // 0x1cdf4ba8d1660c80: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t509;
    *(uint8_t*)0x36c5a449fbf501f8 = t509;

    // 0x1cdf4ba8d1660c82: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t510;
    *(uint8_t*)0x36c5a449fbf501f8 = t510;
```
