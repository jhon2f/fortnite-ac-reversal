# Devirtualized pseudocode — chain driver_1403c1931

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1931` |
| seed | `0x72ff2e2e1f9900b9` |
| insns_emulated | `3375` |
| expected_insns | `967` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cce7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 5938 |
| stmts after lifting | 2240 |
| constant-only writes before fold | 1069 |
| constant-only writes after fold  | 1069 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.05 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cce9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2853)
    t2 = (v2858 ^ v2856)
    t3 = (v2860 * v2856)
    t4 = (v2871 >> 0x3c)
    t5 = (v2880 >> 0x20)
    t6 = (v2882 >> (zext<64>(extract<7:0>(v2873)) & 0x3f))
    t7 = (v2898 ^ v2896)
    t8 = (v2900 * v2896)
    t9 = (v2911 >> 0x3c)
   t10 = (v2920 >> 0x20)
   t11 = (v2922 >> (zext<64>(extract<7:0>(v2913)) & 0x3f))
   t12 = (v2889 ^ v2867)
   t13 = (v2936 * v2856)
   t14 = (v2929 ^ v2907)
   t15 = (v2947 * v2896)
   t16 = (v2954 ^ v2943)
   t17 = (v2965 ^ v2958)
   t18 = (v3000 ^ v2987)
   t19 = (v3002 * v2987)
   t20 = (v3013 >> 0x3c)
   t21 = (v3022 >> 0x20)
   t22 = (v3024 >> (zext<64>(extract<7:0>(v3015)) & 0x3f))
   t23 = (v3031 ^ v3009)
   t24 = (v3038 * v2987)
   t25 = (v3045 ^ v2943)
   t26 = (v3056 ^ v3049)
   t27 = (v3058 | v2974)
   t28 = concat(0x0, ((v3088 == 1) ? 0x1 : 0x0))
   t29 = (v3094 ^ v3092)
   t30 = (v3096 * v3092)
   t31 = (v3107 >> 0x3c)
   t32 = (v3116 >> 0x20)
   t33 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t34 = (v3125 ^ v3103)
   t35 = (v3132 * v3092)
   t36 = (v3139 ^ v2943)
   t37 = (v3150 ^ v3143)
   t38 = concat(0x0, ((v3157 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3174)
   t40 = (v2850 * v3175)
   t41 = (v3468 - v3197)
   t42 = (v4431 ^ v4429)
   t43 = (v4433 * v4429)
   t44 = (v4444 >> 0x3c)
   t45 = (v4453 >> 0x20)
   t46 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t47 = (v4462 ^ v4440)
   t48 = (v4469 * v4429)
   t49 = (v4476 ^ v2943)
   t50 = (v4510 - v4502)
   t51 = (v4523 + v4531)
   t52 = (v4533 * v4541)
   t53 = (v4547 + v4502)
   t54 = (v4578 + v4178)
   t55 = (v4597 - v4549)
   t56 = (v4620 + v4612)
   t57 = zext<?>(v4632)
   t58 = (v4622 * v4633)
   t59 = (v4666 + v4391)
   t60 = (v4599 + v4651)
   t61 = (v4668 - v4687)
   t62 = (v4741 + v4689)
   t63 = zext<?>(v4900)
   t64 = (v4751 * v4901)
   t65 = (v4687 + v4923)
   t66 = (v5145 - v5137)
   t67 = (v5155 + v5147)
   t68 = (v5171 ^ v5169)
   t69 = (v5173 * v5169)
   t70 = (v5184 >> 0x3c)
   t71 = (v5193 >> 0x20)
   t72 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
   t73 = (v5202 ^ v5180)
   t74 = (v5218 ^ v5216)
   t75 = (v5220 * v5216)
   t76 = (v5231 >> 0x3c)
   t77 = (v5240 >> 0x20)
   t78 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t79 = (v5209 * v5169)
   t80 = (v5249 ^ v5227)
   t81 = (v5260 * v5216)
   t82 = (v5256 ^ v5267)
   t83 = (v5280 ^ v5278)
   t84 = (v5282 * v5278)
   t85 = (v5293 >> 0x3c)
   t86 = (v5302 >> 0x20)
   t87 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t88 = (v5318 ^ v5271)
   t89 = (v5311 ^ v5289)
   t90 = (v5327 * v5278)
   t91 = (v5334 ^ v5267)
   t92 = (v5345 ^ v5338)
   t93 = (v5403 - v5395)
   t94 = (v5347 | v5320)
   t95 = concat(extract<63:8>(v5417), ((v5422 == 1) ? 0x1 : 0x0))
   t96 = (v5428 ^ v5426)
   t97 = (v5430 * v5426)
   t98 = (v5441 >> 0x3c)
   t99 = (v5450 >> 0x20)
  t100 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
  t101 = (v5468 + v5466)
  t102 = (v5459 ^ v5437)
  t103 = (v5579 * v5426)
  t104 = concat(0x0, (0x1 & ((v5422 == 1) ? 0x1 : 0x0)))
  t105 = (v5586 ^ v5267)
  t106 = concat(0x0, ((v5612 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5619)
  t108 = zext<?>(v5622)
  t109 = (v5493 - v5165)
  t110 = (v5662 * v5643)
  t111 = (v5675 ^ v5673)
  t112 = (v5677 * v5673)
  t113 = (v5688 >> 0x3c)
  t114 = (v5697 >> 0x20)
  t115 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t116 = (v5669 + v5165)
  t117 = (v5706 ^ v5684)
  t118 = (v5721 * v5673)
  t119 = (v5728 ^ v5267)
  t120 = (v5732 - v4549)
  t121 = (v5750 - v4651)
  t122 = (v5758 - v4919)
  t123 = (v5774 - v5413)
  t124 = (v5790 + v5782)
  t125 = (v5395 + v5480)
  t126 = (v5800 + v5413)
  t127 = (v5816 + v5808)
  t128 = (v5792 * v5660)
  t129 = (v5818 + v5826)
  t130 = (v5862 * v5864)
  t131 = (v5878 * v5874)
  t132 = (v5874 * v5884)
  t133 = (v5886 + v5866)
  t134 = (v5898 * v5864)
  t135 = (v5884 * v5864)
  t136 = (v5908 * v5864)
  t137 = (v5900 + v5880)
  t138 = (v5880 - v5926)
  t139 = (v5904 + v5930)
  t140 = (v5910 + v5930)
  t141 = (v5930 * v3175)
  t142 = (v5926 + v5954)
  t143 = (v5890 + v5958)
  t144 = (v5914 - v5958)
  t145 = (v5938 - v5954)
  t146 = (v5946 - v5954)
  t147 = (v5982 * v4633)
  t148 = (v5966 + v5998)
  t149 = (v5974 - v5998)
  t150 = (v5990 - v5998)
  t151 = (v6010 * v4901)
  t152 = (v6002 + v6026)
  t153 = (v6018 - v6026)
  t154 = (v5660 | v5377)
  t155 = (v6038 * v6066)
  t156 = (v6084 + v6030)
  t157 = (v6135 | v2967)
  t158 = (v6137 | v3058)
  t159 = concat(0x0, ((v6156 == 0) ? 0x1 : 0x0))
  t160 = zext<?>(v6160)
  t161 = (v6345 * v6328)
  t162 = (v6351 * v6330)
  t163 = (v6347 + v6353)
  t164 = zext<?>(v6450)
  t165 = zext<?>(v6458)
  t166 = zext<?>(v6468)
  t167 = zext<?>(v6477)
  t168 = zext<?>(v6480)
  t169 = (v6481 | v6046)
  t170 = (v6488 * v6098)
  t171 = (v6528 - v6520)
  t172 = (v6530 + v6538)
  t173 = (v6607 * v6609)
  t174 = (v6353 - v6376)
  t175 = (v6609 * v6634)
  t176 = (v6636 + v6626)
  t177 = (v6648 * v6634)
  t178 = (v6650 + v6626)
  t179 = (v6626 * v6590)
  t180 = (v6540 * v6590)
  t181 = (v6689 * v6590)
  t182 = zext<?>(v6717)
  t183 = zext<?>(v6725)
  t184 = (v6726 | v6066)
  t185 = (v6740 * v6733)
  t186 = (v6746 + v6742)
  t187 = (v6748 * v2796)
  t188 = (v6677 + v6520)
  t189 = (v6788 - v6780)
  t190 = (v6798 + v6790)
  t191 = (v6800 * v6715)
  t192 = (v6810 + v6780)
  t193 = (v6822 - v6814)
  t194 = (v6832 + v6824)
  t195 = (v6912 + v6914)
  t196 = (v6640 - v6914)
  t197 = (v6924 * v6808)
  t198 = (v6936 - v6916)
  t199 = (v6938 - v6932)
  t200 = (v6946 * v6895)
  t201 = (v6834 * v6895)
  t202 = (v6681 - v6691)
  t203 = (v6981 + v6973)
  t204 = (v6983 * v6808)
  t205 = (v6973 - v6991)
  t206 = (v7014 + v7006)
  t207 = (v7016 * v6895)
  t208 = (v6451 | v7041)
  t209 = (v7048 | v6808)
  t210 = (v7055 * v7074)
  t211 = (v6773 + v7082)
  t212 = (v7094 - v7086)
  t213 = (v7096 + v7072)
  t214 = (v7074 - v7082)
  t215 = (v7112 - v7122)
  t216 = (v7122 + v7086)
  t217 = (v7142 + v7134)
  t218 = (v7126 * v7152)
  t219 = (v7144 + v7154)
  t220 = (v7270 * v5534)
  t221 = (v7276 + v7272)
  t222 = (v7278 + v6916)
  t223 = (v6654 - v6662)
  t224 = (v7286 + v6932)
  t225 = (v7294 - v6932)
  t226 = (v7302 + v7318)
  t227 = (v7310 - v7318)
  t228 = (v7328 * v7243)
  t229 = (v7336 + v7320)
  t230 = (v6969 + v6814)
  t231 = (v7367 - v7359)
  t232 = (v7377 + v7369)
  t233 = (v7395 + v7359)
  t234 = (v7405 - v7397)
  t235 = (v7359 + v7393)
  t236 = (v7431 + v7423)
  t237 = (v7407 * v7152)
  t238 = (v7433 + v7441)
  t239 = (v7468 + v5732)
  t240 = (v7006 - v7495)
  t241 = (v7505 + v7497)
  t242 = (v7527 + v7519)
  t243 = (v7519 - v7537)
  t244 = (v7549 + v7541)
  t245 = (v7551 * v7152)
  t246 = (v7565 + v6691)
  t247 = (v7573 + v6991)
  t248 = (v7581 + v7495)
  t249 = (v7597 + v7537)
  t250 = (v7605 + v7559)
  t251 = (v7621 + v7613)
  t252 = (v7623 + v5841)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2796)
  t338 = extract<55:48>(v2796)
  t339 = extract<47:40>(v2796)
  t340 = extract<39:32>(v2796)
  t341 = extract<31:24>(v2796)
  t342 = extract<23:16>(v2796)
  t343 = extract<15:8>(v2796)
  t344 = extract<7:0>(v2796)
  t345 = zext<?>(v2852)
  t346 = extract<63:56>(v2967)
  t347 = extract<55:48>(v2967)
  t348 = extract<47:40>(v2967)
  t349 = extract<39:32>(v2967)
  t350 = extract<31:24>(v2967)
  t351 = extract<23:16>(v2967)
  t352 = extract<15:8>(v2967)
  t353 = extract<63:56>(v2854)
  t354 = extract<55:48>(v2854)
  t355 = extract<47:40>(v2854)
  t356 = extract<39:32>(v2854)
  t357 = extract<31:24>(v2853)
  t358 = extract<23:16>(v2853)
  t359 = extract<15:8>(v2853)
  t360 = extract<63:56>(v3058)
  t361 = extract<55:48>(v3058)
  t362 = extract<47:40>(v3058)
  t363 = extract<39:32>(v3058)
  t364 = extract<31:24>(v3058)
  t365 = extract<23:16>(v3058)
  t366 = extract<15:8>(v3058)
  t367 = extract<63:56>(v3152)
  t368 = extract<55:48>(v3152)
  t369 = extract<47:40>(v3152)
  t370 = extract<39:32>(v3152)
  t371 = extract<31:24>(v3152)
  t372 = extract<23:16>(v3152)
  t373 = extract<15:8>(v3152)
  t374 = (extract<31:0>(v3172) & extract<31:0>(v3090))
  t375 = extract<63:56>(v3175)
  t376 = extract<55:48>(v3175)
  t377 = extract<47:40>(v3175)
  t378 = extract<39:32>(v3175)
  t379 = extract<31:24>(v3174)
  t380 = extract<23:16>(v3174)
  t381 = extract<15:8>(v3174)
  t382 = extract<63:56>(v3193)
  t383 = extract<55:48>(v3193)
  t384 = extract<47:40>(v3193)
  t385 = extract<39:32>(v3193)
  t386 = extract<31:24>(v3193)
  t387 = extract<23:16>(v3193)
  t388 = extract<15:8>(v3193)
  t389 = extract<63:56>(v3495)
  t390 = extract<55:48>(v3495)
  t391 = extract<47:40>(v3495)
  t392 = extract<39:32>(v3495)
  t393 = extract<31:24>(v3495)
  t394 = extract<23:16>(v3495)
  t395 = extract<15:8>(v3495)
  t396 = extract<63:56>(v4480)
  t397 = extract<55:48>(v4480)
  t398 = extract<47:40>(v4480)
  t399 = extract<39:32>(v4480)
  t400 = extract<31:24>(v4480)
  t401 = extract<23:16>(v4480)
  t402 = extract<15:8>(v4480)
  t403 = extract<63:56>(v4582)
  t404 = extract<55:48>(v4582)
  t405 = extract<47:40>(v4582)
  t406 = extract<39:32>(v4582)
  t407 = extract<31:24>(v4582)
  t408 = extract<23:16>(v4582)
  t409 = extract<15:8>(v4582)
  t410 = extract<63:56>(v4549)
  t411 = extract<55:48>(v4549)
  t412 = extract<47:40>(v4549)
  t413 = extract<39:32>(v4549)
  t414 = extract<31:24>(v4549)
  t415 = extract<23:16>(v4549)
  t416 = extract<15:8>(v4549)
  t417 = (v3174 & 0x1)
  t418 = extract<63:56>(v4633)
  t419 = extract<55:48>(v4633)
  t420 = extract<47:40>(v4633)
  t421 = extract<39:32>(v4633)
  t422 = extract<31:24>(v4632)
  t423 = extract<23:16>(v4632)
  t424 = extract<15:8>(v4632)
  t425 = extract<63:56>(v4651)
  t426 = extract<55:48>(v4651)
  t427 = extract<47:40>(v4651)
  t428 = extract<39:32>(v4651)
  t429 = extract<31:24>(v4651)
  t430 = extract<23:16>(v4651)
  t431 = extract<15:8>(v4651)
  t432 = extract<63:56>(v4668)
  t433 = extract<55:48>(v4668)
  t434 = extract<47:40>(v4668)
  t435 = extract<39:32>(v4668)
  t436 = extract<31:24>(v4668)
  t437 = extract<23:16>(v4668)
  t438 = extract<15:8>(v4668)
  t439 = extract<63:56>(v4901)
  t440 = extract<55:48>(v4901)
  t441 = extract<47:40>(v4901)
  t442 = extract<39:32>(v4901)
  t443 = extract<31:24>(v4900)
  t444 = extract<23:16>(v4900)
  t445 = extract<15:8>(v4900)
  t446 = extract<63:56>(v4919)
  t447 = extract<55:48>(v4919)
  t448 = extract<47:40>(v4919)
  t449 = extract<39:32>(v4919)
  t450 = extract<31:24>(v4919)
  t451 = extract<23:16>(v4919)
  t452 = extract<15:8>(v4919)
  t453 = extract<63:56>(v5495)
  t454 = extract<55:48>(v5495)
  t455 = extract<47:40>(v5495)
  t456 = extract<39:32>(v5495)
  t457 = extract<31:24>(v5495)
  t458 = extract<23:16>(v5495)
  t459 = extract<15:8>(v5495)
  t460 = extract<63:56>(v5508)
  t461 = extract<55:48>(v5508)
  t462 = extract<47:40>(v5508)
  t463 = extract<39:32>(v5508)
  t464 = extract<31:24>(v5508)
  t465 = extract<23:16>(v5508)
  t466 = extract<15:8>(v5508)
  t467 = extract<63:56>(v5534)
  t468 = extract<55:48>(v5534)
  t469 = extract<47:40>(v5534)
  t470 = extract<39:32>(v5534)
  t471 = extract<31:24>(v5534)
  t472 = extract<23:16>(v5534)
  t473 = extract<15:8>(v5534)
  t474 = (v5597 - v5604)
  t475 = (0x1 & ((v5422 == 1) ? 0x1 : 0x0))
  t476 = zext<?>(v5618)
  t477 = (extract<31:0>(v5616) & v5619)
  t478 = extract<63:56>(v5732)
  t479 = extract<55:48>(v5732)
  t480 = extract<47:40>(v5732)
  t481 = extract<39:32>(v5732)
  t482 = extract<31:24>(v5732)
  t483 = extract<23:16>(v5732)
  t484 = extract<15:8>(v5732)
  t485 = extract<63:56>(v5660)
  t486 = extract<55:48>(v5660)
  t487 = extract<47:40>(v5660)
  t488 = extract<39:32>(v5660)
  t489 = extract<31:24>(v5622)
  t490 = extract<23:16>(v5622)
  t491 = extract<15:8>(v5622)
  t492 = extract<63:56>(v5841)
  t493 = extract<55:48>(v5841)
  t494 = extract<47:40>(v5841)
  t495 = extract<39:32>(v5841)
  t496 = extract<31:24>(v5841)
  t497 = extract<23:16>(v5841)
  t498 = extract<15:8>(v5841)
  t499 = extract<63:56>(v6046)
  t500 = extract<55:48>(v6046)
  t501 = extract<47:40>(v6046)
  t502 = extract<39:32>(v6046)
  t503 = extract<31:24>(v6046)
  t504 = extract<23:16>(v6046)
  t505 = extract<15:8>(v6046)
  t506 = extract<63:56>(v6066)
  t507 = extract<55:48>(v6066)
  t508 = extract<47:40>(v6066)
  t509 = extract<39:32>(v6066)
  t510 = extract<31:24>(v6066)
  t511 = extract<23:16>(v6066)
  t512 = extract<15:8>(v6066)
  t513 = extract<63:56>(v6098)
  t514 = extract<55:48>(v6098)
  t515 = extract<47:40>(v6098)
  t516 = extract<39:32>(v6098)
  t517 = extract<31:24>(v6098)
  t518 = extract<23:16>(v6098)
  t519 = extract<15:8>(v6098)
  t520 = (0x1 & extract<31:0>(v6158))
  t521 = extract<63:56>(v5849)
  t522 = extract<55:48>(v5849)
  t523 = extract<47:40>(v5849)
  t524 = extract<39:32>(v5849)
  t525 = extract<31:24>(v5849)
  t526 = extract<23:16>(v5849)
  t527 = extract<15:8>(v5849)
  t528 = extract<63:56>(v5713)
  t529 = extract<55:48>(v5713)
  t530 = extract<47:40>(v5713)
  t531 = extract<39:32>(v5713)
  t532 = extract<31:24>(v5713)
  t533 = extract<23:16>(v5713)
  t534 = extract<15:8>(v5713)
  t535 = extract<63:56>(v6088)
  t536 = extract<55:48>(v6088)
  t537 = extract<47:40>(v6088)
  t538 = extract<39:32>(v6088)
  t539 = extract<31:24>(v6088)
  t540 = extract<23:16>(v6088)
  t541 = extract<15:8>(v6088)
  t542 = extract<63:56>(v6330)
  t543 = extract<55:48>(v6330)
  t544 = extract<47:40>(v6330)
  t545 = extract<39:32>(v6330)
  t546 = extract<31:24>(v6330)
  t547 = extract<23:16>(v6330)
  t548 = extract<15:8>(v6330)
  t549 = extract<63:56>(v6357)
  t550 = extract<55:48>(v6357)
  t551 = extract<47:40>(v6357)
  t552 = extract<39:32>(v6357)
  t553 = extract<31:24>(v6357)
  t554 = extract<23:16>(v6357)
  t555 = extract<15:8>(v6357)
  t556 = extract<63:56>(v6376)
  t557 = extract<55:48>(v6376)
  t558 = extract<47:40>(v6376)
  t559 = extract<39:32>(v6376)
  t560 = extract<31:24>(v6376)
  t561 = extract<23:16>(v6376)
  t562 = extract<15:8>(v6376)
  t563 = extract<31:0>(v6158)
  t564 = (v6160 & v6458)
  t565 = ((v6156 == 0) ? 0x1 : 0x0)
  t566 = zext<?>(v6476)
  t567 = (v6477 & v6468)
  t568 = extract<63:56>(v6499)
  t569 = extract<55:48>(v6499)
  t570 = extract<47:40>(v6499)
  t571 = extract<39:32>(v6499)
  t572 = extract<31:24>(v6499)
  t573 = extract<23:16>(v6499)
  t574 = extract<15:8>(v6499)
  t575 = extract<63:56>(v6611)
  t576 = extract<55:48>(v6611)
  t577 = extract<47:40>(v6611)
  t578 = extract<39:32>(v6611)
  t579 = extract<31:24>(v6611)
  t580 = extract<23:16>(v6611)
  t581 = extract<15:8>(v6611)
  t582 = extract<63:56>(v6662)
  t583 = extract<55:48>(v6662)
  t584 = extract<47:40>(v6662)
  t585 = extract<39:32>(v6662)
  t586 = extract<31:24>(v6662)
  t587 = extract<23:16>(v6662)
  t588 = extract<15:8>(v6662)
  t589 = extract<63:56>(v6691)
  t590 = extract<55:48>(v6691)
  t591 = extract<47:40>(v6691)
  t592 = extract<39:32>(v6691)
  t593 = extract<31:24>(v6691)
  t594 = extract<23:16>(v6691)
  t595 = extract<15:8>(v6691)
  t596 = (v3174 | v4632)
  t597 = (v6717 & v6458)
  t598 = extract<63:56>(v6756)
  t599 = extract<55:48>(v6756)
  t600 = extract<47:40>(v6756)
  t601 = extract<39:32>(v6756)
  t602 = extract<31:24>(v6756)
  t603 = extract<23:16>(v6756)
  t604 = extract<15:8>(v6756)
  t605 = extract<63:56>(v6954)
  t606 = extract<55:48>(v6954)
  t607 = extract<47:40>(v6954)
  t608 = extract<39:32>(v6954)
  t609 = extract<31:24>(v6954)
  t610 = extract<23:16>(v6954)
  t611 = extract<15:8>(v6954)
  t612 = extract<63:56>(v6991)
  t613 = extract<55:48>(v6991)
  t614 = extract<47:40>(v6991)
  t615 = extract<39:32>(v6991)
  t616 = extract<31:24>(v6991)
  t617 = extract<23:16>(v6991)
  t618 = extract<15:8>(v6991)
  t619 = extract<63:56>(v7024)
  t620 = extract<55:48>(v7024)
  t621 = extract<47:40>(v7024)
  t622 = extract<39:32>(v7024)
  t623 = extract<31:24>(v7024)
  t624 = extract<23:16>(v7024)
  t625 = extract<15:8>(v7024)
  t626 = extract<63:56>(v7158)
  t627 = extract<55:48>(v7158)
  t628 = extract<47:40>(v7158)
  t629 = extract<39:32>(v7158)
  t630 = extract<31:24>(v7158)
  t631 = extract<23:16>(v7158)
  t632 = extract<15:8>(v7158)
  t633 = extract<63:56>(v7340)
  t634 = extract<55:48>(v7340)
  t635 = extract<47:40>(v7340)
  t636 = extract<39:32>(v7340)
  t637 = extract<31:24>(v7340)
  t638 = extract<23:16>(v7340)
  t639 = extract<15:8>(v7340)
  t640 = extract<63:56>(v7445)
  t641 = extract<55:48>(v7445)
  t642 = extract<47:40>(v7445)
  t643 = extract<39:32>(v7445)
  t644 = extract<31:24>(v7445)
  t645 = extract<23:16>(v7445)
  t646 = extract<15:8>(v7445)
  t647 = extract<63:56>(v7476)
  t648 = extract<55:48>(v7476)
  t649 = extract<47:40>(v7476)
  t650 = extract<39:32>(v7476)
  t651 = extract<31:24>(v7476)
  t652 = extract<23:16>(v7476)
  t653 = extract<15:8>(v7476)
  t654 = extract<7:0>(v7697)
  t655 = (0x2 * extract<7:0>(v7697))
  t656 = (0x3 * extract<7:0>(v7697))
  t657 = (0x4 * extract<7:0>(v7697))
  t658 = (0x5 * extract<7:0>(v7697))
  t659 = (0x6 * extract<7:0>(v7697))
  t660 = (0x7 * extract<7:0>(v7697))
  t661 = (0x8 * extract<7:0>(v7697))
  t662 = (0x9 * extract<7:0>(v7697))
  t663 = (0xa * extract<7:0>(v7697))
  t664 = (0xb * extract<7:0>(v7697))
  t665 = (0xc * extract<7:0>(v7697))
  t666 = (0xd * extract<7:0>(v7697))
  t667 = (0xe * extract<7:0>(v7697))
  t668 = (0xf * extract<7:0>(v7697))
  t669 = (0x10 * extract<7:0>(v7697))
  t670 = (0x11 * extract<7:0>(v7697))
  t671 = (0x12 * extract<7:0>(v7697))
  t672 = (0x13 * extract<7:0>(v7697))
  t673 = (0x14 * extract<7:0>(v7697))
  t674 = (0x15 * extract<7:0>(v7697))
  t675 = (0x16 * extract<7:0>(v7697))
  t676 = (0x17 * extract<7:0>(v7697))
  t677 = (0x18 * extract<7:0>(v7697))
  t678 = (0x19 * extract<7:0>(v7697))
  t679 = (0x1a * extract<7:0>(v7697))
  t680 = (0x1b * extract<7:0>(v7697))
  t681 = (0x1c * extract<7:0>(v7697))
  t682 = (0x1d * extract<7:0>(v7697))
  t683 = (0x1e * extract<7:0>(v7697))
  t684 = (0x1f * extract<7:0>(v7697))
  t685 = (0x20 * extract<7:0>(v7697))
  t686 = (0x21 * extract<7:0>(v7697))
  t687 = (0x22 * extract<7:0>(v7697))
  t688 = (0x23 * extract<7:0>(v7697))
  t689 = (0x24 * extract<7:0>(v7697))
  t690 = (0x25 * extract<7:0>(v7697))
  t691 = (0x26 * extract<7:0>(v7697))
  t692 = (0x27 * extract<7:0>(v7697))
  t693 = (0x28 * extract<7:0>(v7697))
  t694 = (0x29 * extract<7:0>(v7697))
  t695 = (0x2a * extract<7:0>(v7697))
  t696 = (0x2b * extract<7:0>(v7697))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a8c97: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14267463b: mov rbp, rsp
    rbp = v2770;

    // 0x142674645: mov rdi, r12
    rdi = v2673;

    // 0x142674648: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142674650: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14267465f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14267467b: mov rdx, r13
    rdx = v2794;

    // 0x142674691: mov r14, rcx
    r14 = v2842;

    // 0x142674694: movzx eax, sil
    rax = t1;

    // 0x1426746a2: mov rsi, rax
    rsi = v2854;

    // 0x1426746a5: xor rsi, rdx
    rsi = t2;

    // 0x1426746a8: imul rsi, rdx
    rsi = t3;

    // 0x1426746ac: mov rcx, rsi
    rcx = v2867;

    // 0x1426746af: shr rcx, 0x3c
    rcx = t4;

    // 0x1426746b3: mov r11, rsi
    r11 = v2867;

    // 0x1426746b6: shr r11, 0x20
    r11 = t5;

    // 0x1426746ba: shr r11, cl
    r11 = t6;

    // 0x1426746c7: mov r9, rax
    r9 = v2854;

    // 0x1426746ca: xor r9, r8
    r9 = t7;

    // 0x1426746cd: imul r9, r8
    r9 = t8;

    // 0x1426746d1: mov rcx, r9
    rcx = v2907;

    // 0x1426746d4: shr rcx, 0x3c
    rcx = t9;

    // 0x1426746d8: mov r10, r9
    r10 = v2907;

    // 0x1426746db: shr r10, 0x20
    r10 = t10;

    // 0x1426746df: shr r10, cl
    r10 = t11;

    // 0x1426746e2: xor r11, rsi
    r11 = t12;

    // 0x1426746e5: imul r11, rdx
    r11 = t13;

    // 0x1426746e9: xor r10, r9
    r10 = t14;

    // 0x1426746ec: imul r10, r8
    r10 = t15;

    // 0x1426746f0: xor r10, r11
    r10 = t16;

    // 0x1426746fd: xor rcx, r10
    rcx = t17;

    // 0x142674700: mov r9, rcx
    r9 = v2967;

    // 0x142674715: mov rsi, rax
    rsi = v2854;

    // 0x142674718: xor rsi, rdx
    rsi = t18;

    // 0x14267471b: imul rsi, rdx
    rsi = t19;

    // 0x14267471f: mov rcx, rsi
    rcx = v3009;

    // 0x142674722: shr rcx, 0x3c
    rcx = t20;

    // 0x142674726: mov r8, rsi
    r8 = v3009;

    // 0x142674729: shr r8, 0x20
    r8 = t21;

    // 0x14267472d: shr r8, cl
    r8 = t22;

    // 0x142674730: xor r8, rsi
    r8 = t23;

    // 0x142674733: imul r8, rdx
    r8 = t24;

    // 0x142674737: xor r8, r11
    r8 = t25;

    // 0x142674744: xor rcx, r8
    rcx = t26;

    // 0x14267474d: or rcx, r9
    rcx = t27;

    // 0x142674750: sete dl
    rdx = t28;

    // 0x14267475d: mov r8, rax
    r8 = v2854;

    // 0x142674760: xor r8, rsi
    r8 = t29;

    // 0x142674763: imul r8, rsi
    r8 = t30;

    // 0x142674767: mov rcx, r8
    rcx = v3103;

    // 0x14267476a: shr rcx, 0x3c
    rcx = t31;

    // 0x14267476e: mov r9, r8
    r9 = v3103;

    // 0x142674771: shr r9, 0x20
    r9 = t32;

    // 0x142674775: shr r9, cl
    r9 = t33;

    // 0x142674778: xor r9, r8
    r9 = t34;

    // 0x14267477b: imul r9, rsi
    r9 = t35;

    // 0x14267477f: xor r9, r11
    r9 = t36;

    // 0x14267478c: xor rcx, r9
    rcx = t37;

    // 0x142674798: sete al
    rax = t38;

    // 0x14267479b: and eax, edx
    rax = t39;

    // 0x1426747a1: imul r14, rax
    r14 = t40;

    // 0x1426747a5: mov rax, r14
    rax = v3193;

    // 0x1426747e7: mov rdx, r9
    rdx = v3254;

    // 0x1426747ea: xor rdx, rsi
    rdx = v3256;

    // 0x1426747f1: mov rcx, rdx
    rcx = v3267;

    // 0x1426747f8: mov r8, rdx
    r8 = v3267;

    // 0x14267480f: mov rbx, r9
    rbx = v3254;

    // 0x142674812: xor rbx, r10
    rbx = v3303;

    // 0x142674819: mov rcx, rbx
    rcx = v3314;

    // 0x142674820: mov rdx, rbx
    rdx = v3314;

    // 0x14267483f: mov rbx, r9
    rbx = v3254;

    // 0x142674842: xor rbx, r10
    rbx = v3358;

    // 0x142674849: mov rcx, rbx
    rcx = v3369;

    // 0x142674850: mov rsi, rbx
    rsi = v3369;

    // 0x142674867: mov r14, r9
    r14 = v3254;

    // 0x14267486a: xor r14, rbx
    r14 = v3405;

    // 0x142674871: mov rcx, r14
    rcx = v3416;

    // 0x142674878: mov r12, r14
    r12 = v3416;

    // 0x142674894: mov r10, rcx
    r10 = v3460;

    // 0x142674897: mov rbx, rcx
    rbx = v3460;

    // 0x1426748a4: sub r10, rax
    r10 = t41;

    // 0x1426748ae: imul r10, r15
    r10 = v3476;

    // 0x1426748fe: or rsi, rcx
    rsi = v3556;

    // 0x142674928: mov rbx, rax
    rbx = v3630;

    // 0x14267492f: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x142674936: mov rcx, rax
    rcx = v3651;

    // 0x142674939: mov r14, rax
    r14 = v3651;

    // 0x14267494a: mov rax, rcx
    rax = v3657;

    // 0x142674950: mov rsi, rax
    rsi = v3668;

    // 0x142674960: mov rax, r10
    rax = v3596;

    // 0x142674963: mov r12, r10
    r12 = v3596;

    // 0x142674966: imul rax, rdx
    rax = v3677;

    // 0x142674978: imul rbx, r15
    rbx = v3638;

    // 0x14267499d: add rax, rsi
    rax = v3673;

    // 0x1426749ac: mov rbx, rax
    rbx = v3737;

    // 0x1426749b2: add rbx, rbx
    rbx = v3757;

    // 0x1426749b5: lea rcx, [rax + rsi]
    rcx = v3753;

    // 0x1426749b9: mov r10, rcx
    r10 = v3772;

    // 0x1426749bc: sub rcx, rbx
    rcx = v3772;

    // 0x1426749c5: mov rbx, rax
    rbx = v3737;

    // 0x142674a17: xor r9, rdx
    r9 = v3925;

    // 0x142674a1e: mov rcx, r9
    rcx = v3934;

    // 0x142674a25: mov rax, r9
    rax = v3934;

    // 0x142674a32: mov r10, rax
    r10 = v3963;

    // 0x142674a3f: mov r9, r14
    r9 = v3655;

    // 0x142674a42: xor r9, rsi
    r9 = v3972;

    // 0x142674a49: mov rcx, r9
    rcx = v3983;

    // 0x142674a50: mov rax, r9
    rax = v3983;

    // 0x142674a72: mov r8, r14
    r8 = v3655;

    // 0x142674a75: xor r8, rsi
    r8 = v4034;

    // 0x142674a7c: mov rcx, r8
    rcx = v4045;

    // 0x142674a83: mov rdx, r8
    rdx = v4045;

    // 0x142674aa1: mov r8, r14
    r8 = v3655;

    // 0x142674aa4: xor r8, rsi
    r8 = v4092;

    // 0x142674aab: mov rcx, r8
    rcx = v4103;

    // 0x142674ab2: mov r9, r8
    r9 = v4103;

    // 0x142674aed: mov rbx, r10
    rbx = v4016;

    // 0x142674afb: imul rdx, r12
    rdx = v4170;

    // 0x142674b01: or rdi, rcx
    rdi = v4134;

    // 0x142674b19: mov r9, r14
    r9 = v3655;

    // 0x142674b23: xor r9, r8
    r9 = v4233;

    // 0x142674b2a: mov rcx, r9
    rcx = v4255;

    // 0x142674b31: mov r10, r9
    r10 = v4255;

    // 0x142674b5e: mov r10, rcx
    r10 = v4329;

    // 0x142674b6b: mov r9, r14
    r9 = v3655;

    // 0x142674b6e: xor r9, r8
    r9 = v4333;

    // 0x142674b75: mov rcx, r9
    rcx = v4344;

    // 0x142674b7c: mov r14, r9
    r14 = v4344;

    // 0x142674b93: mov rcx, r14
    rcx = v4391;

    // 0x142674bb4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2854;

    // 0x142674bb8: xor rdi, rsi
    rdi = t42;

    // 0x142674bbb: imul rdi, rsi
    rdi = t43;

    // 0x142674bbf: mov rcx, rdi
    rcx = v4440;

    // 0x142674bc2: shr rcx, 0x3c
    rcx = t44;

    // 0x142674bc6: mov r8, rdi
    r8 = v4440;

    // 0x142674bc9: shr r8, 0x20
    r8 = t45;

    // 0x142674bcd: shr r8, cl
    r8 = t46;

    // 0x142674bd0: xor r8, rdi
    r8 = t47;

    // 0x142674bd3: imul r8, rsi
    r8 = t48;

    // 0x142674bd7: xor r8, r11
    r8 = t49;

    // 0x142674bda: imul rax, r10
    rax = v4421;

    // 0x142674be8: mov rdx, r8
    rdx = v4480;

    // 0x142674bf2: sub rdx, rax
    rdx = t50;

    // 0x142674bff: add rdx, rcx
    rdx = t51;

    // 0x142674c02: mov r15, qword ptr [rbp - 0x38]
    r15 = v3175;

    // 0x142674c06: imul rdx, r15
    rdx = t52;

    // 0x142674c0a: mov rsi, rdx
    rsi = v4543;

    // 0x142674c0d: add rsi, rax
    rsi = t53;

    // 0x142674c10: mov r13, qword ptr [rbp - 0x48]
    r13 = v2809;

    // 0x142674c20: mov rax, r8
    rax = v4480;

    // 0x142674c26: lea rdx, [rax + rbx]
    rdx = t54;

    // 0x142674c31: mov rcx, rax
    rcx = v4578;

    // 0x142674c34: mov rax, rdx
    rax = v4582;

    // 0x142674c37: mov rdx, rsi
    rdx = v4549;

    // 0x142674c41: sub rax, rsi
    rax = t55;

    // 0x142674c4e: add rdi, rax
    rdi = t56;

    // 0x142674c51: mov eax, r15d
    rax = t39;

    // 0x142674c54: and eax, r12d
    rax = t57;

    // 0x142674c5e: imul rdi, rax
    rdi = t58;

    // 0x142674c66: mov rsi, rcx
    rsi = v4595;

    // 0x142674c69: add rsi, r14
    rsi = t59;

    // 0x142674c73: lea r14, [rdx + rdi]
    r14 = t60;

    // 0x142674c77: sub rsi, r14
    rsi = t61;

    // 0x142674c7a: mov r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x142674c8d: mov r9, rax
    r9 = v4699;

    // 0x142674c97: mov rcx, r9
    rcx = v4712;

    // 0x142674c9e: mov rdx, r9
    rdx = v4712;

    // 0x142674cb2: add rcx, rsi
    rcx = t62;

    // 0x142674cb5: mov r8, rcx
    r8 = v4743;

    // 0x142674cc9: mov r9, rax
    r9 = v4699;

    // 0x142674cd3: mov rcx, r9
    rcx = v4775;

    // 0x142674cda: mov rsi, r9
    rsi = v4775;

    // 0x142674ce1: shr rsi, cl
    rsi = v4790;

    // 0x142674cf8: mov r9, rax
    r9 = v4699;

    // 0x142674d02: mov rcx, r9
    rcx = v4833;

    // 0x142674d09: mov r11, r9
    r11 = v4833;

    // 0x142674d37: mov esi, r15d
    rsi = t39;

    // 0x142674d3a: and esi, r10d
    rsi = t63;

    // 0x142674d44: imul r8, rsi
    r8 = t64;

    // 0x142674d48: mov r10, r8
    r10 = v4919;

    // 0x142674d6c: mov r9, rax
    r9 = v4699;

    // 0x142674d76: mov rcx, r9
    rcx = v4974;

    // 0x142674d7d: mov r11, r9
    r11 = v4974;

    // 0x142674daa: mov r8, rcx
    r8 = v5048;

    // 0x142674dbe: mov rcx, rax
    rcx = v5061;

    // 0x142674dc5: mov r9, rax
    r9 = v5061;

    // 0x142674de7: add r14, r10
    r14 = t65;

    // 0x142674dea: mov rax, r9
    rax = v5119;

    // 0x142674ded: sub rax, r14
    rax = t66;

    // 0x142674dfa: add r9, rax
    r9 = t67;

    // 0x142674dfd: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142674e05: mov r10, r12
    r10 = v4697;

    // 0x142674e12: mov rax, rbx
    rax = v5165;

    // 0x142674e15: xor rax, rdi
    rax = t68;

    // 0x142674e18: imul rax, rdi
    rax = t69;

    // 0x142674e1c: mov rcx, rax
    rcx = v5180;

    // 0x142674e1f: shr rcx, 0x3c
    rcx = t70;

    // 0x142674e23: mov rdx, rax
    rdx = v5180;

    // 0x142674e26: shr rdx, 0x20
    rdx = t71;

    // 0x142674e2a: shr rdx, cl
    rdx = t72;

    // 0x142674e2d: xor rdx, rax
    rdx = t73;

    // 0x142674e3a: mov r12, rbx
    r12 = v5165;

    // 0x142674e3d: xor r12, r11
    r12 = t74;

    // 0x142674e40: imul r12, r11
    r12 = t75;

    // 0x142674e44: mov rcx, r12
    rcx = v5227;

    // 0x142674e47: shr rcx, 0x3c
    rcx = t76;

    // 0x142674e4b: mov rsi, r12
    rsi = v5227;

    // 0x142674e4e: shr rsi, 0x20
    rsi = t77;

    // 0x142674e52: shr rsi, cl
    rsi = t78;

    // 0x142674e55: imul rdx, rdi
    rdx = t79;

    // 0x142674e59: xor rsi, r12
    rsi = t80;

    // 0x142674e5c: imul rsi, r11
    rsi = t81;

    // 0x142674e60: xor rdx, rsi
    rdx = t82;

    // 0x142674e6d: mov r11, rbx
    r11 = v5165;

    // 0x142674e70: xor r11, rax
    r11 = t83;

    // 0x142674e73: imul r11, rax
    r11 = t84;

    // 0x142674e77: mov rcx, r11
    rcx = v5289;

    // 0x142674e7a: shr rcx, 0x3c
    rcx = t85;

    // 0x142674e7e: mov r12, r11
    r12 = v5289;

    // 0x142674e81: shr r12, 0x20
    r12 = t86;

    // 0x142674e85: shr r12, cl
    r12 = t87;

    // 0x142674e92: xor rcx, rdx
    rcx = t88;

    // 0x142674e95: xor r12, r11
    r12 = t89;

    // 0x142674e98: imul r12, rax
    r12 = t90;

    // 0x142674e9c: xor r12, rsi
    r12 = t91;

    // 0x142674ea9: xor rdx, r12
    rdx = t92;

    // 0x142674eac: mov rdi, r9
    rdi = v5157;

    // 0x142674eba: mov r8, r13
    r8 = v4557;

    // 0x142674ec0: mov r9, qword ptr [rbp - 0x88]
    r9 = v3252;

    // 0x142674ed1: add r14, rdi
    r14 = v5137;

    // 0x142674ede: sub r11, r14
    r11 = t93;

    // 0x142674ee1: imul r11, rax
    r11 = v5405;

    // 0x142674ee5: or rdx, rcx
    rdx = t94;

    // 0x142674ee8: sete dl
    rdx = t95;

    // 0x142674ef5: mov rdi, rbx
    rdi = v5165;

    // 0x142674ef8: xor rdi, r12
    rdi = t96;

    // 0x142674efb: imul rdi, r12
    rdi = t97;

    // 0x142674eff: mov rcx, rdi
    rcx = v5437;

    // 0x142674f02: shr rcx, 0x3c
    rcx = t98;

    // 0x142674f06: mov r13, rdi
    r13 = v5437;

    // 0x142674f09: shr r13, 0x20
    r13 = t99;

    // 0x142674f0d: shr r13, cl
    r13 = t100;

    // 0x142674f17: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3193;

    // 0x142674f1b: add rcx, rax
    rcx = t101;

    // 0x142674f1e: mov rax, r10
    rax = v5167;

    // 0x142674f21: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x142674f2b: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x142674f2f: mov r15, qword ptr [rax + 0x30]
    r15 = v2050;

    // 0x142674f3a: mov r15, qword ptr [rax + 0x50]
    r15 = v2054;

    // 0x142674f50: mov r15, qword ptr [rax + 0x170]
    r15 = v2049;

    // 0x142674f5b: mov rax, qword ptr [rbp - 0x10]
    rax = v3495;

    // 0x142674f67: mov rax, qword ptr [rbp - 0xd8]
    rax = v3907;

    // 0x142674f75: mov r15, qword ptr [rbp - 0x98]
    r15 = v3706;

    // 0x142674f80: xor r13, rdi
    r13 = t102;

    // 0x142674f83: imul r13, r12
    r13 = t103;

    // 0x142674f87: and r9b, dl
    r9 = t104;

    // 0x142674f8a: xor r13, rsi
    r13 = t105;

    // 0x142674f9f: sete dl
    rdx = t106;

    // 0x142674fa2: movzx ecx, r9b
    rcx = t107;

    // 0x142674fa6: and edx, ecx
    rdx = t108;

    // 0x142674fa8: mov rax, rdx
    rax = v5623;

    // 0x142674fb3: sub r10, rbx
    r10 = t109;

    // 0x142674fbc: mov r12, rax
    r12 = v5630;

    // 0x142674fbf: or rdx, rax
    rdx = v5630;

    // 0x142674fc2: imul rdx, r10
    rdx = t110;

    // 0x142674fd0: mov r8, rbx
    r8 = v5165;

    // 0x142674fd3: xor r8, rdi
    r8 = t111;

    // 0x142674fd6: imul r8, rdi
    r8 = t112;

    // 0x142674fda: mov rcx, r8
    rcx = v5684;

    // 0x142674fdd: shr rcx, 0x3c
    rcx = t113;

    // 0x142674fe1: mov rax, r8
    rax = v5684;

    // 0x142674fe4: shr rax, 0x20
    rax = t114;

    // 0x142674fe8: shr rax, cl
    rax = t115;

    // 0x142674feb: add rdx, rbx
    rdx = t116;

    // 0x142674fee: xor rax, r8
    rax = t117;

    // 0x142674ff1: imul rax, rdi
    rax = t118;

    // 0x142674ff5: xor rax, rsi
    rax = t119;

    // 0x142674fff: sub rax, qword ptr [rbp - 0x108]
    rax = t120;

    // 0x142675006: sub rax, qword ptr [rbp - 0x80]
    rax = t121;

    // 0x14267500a: sub rax, qword ptr [rbp - 0xf8]
    rax = t122;

    // 0x142675011: sub rax, qword ptr [rbp - 0xf0]
    rax = v5766;

    // 0x142675018: sub rax, r11
    rax = t123;

    // 0x142675025: add rcx, rax
    rcx = t124;

    // 0x142675028: add r14, qword ptr [rbp - 0xc0]
    r14 = t125;

    // 0x14267502f: add r14, r11
    r14 = t126;

    // 0x14267503c: add rax, r14
    rax = t127;

    // 0x14267503f: imul rcx, r12
    rcx = t128;

    // 0x14267504a: add rax, rcx
    rax = t129;

    // 0x14267504d: mov rbx, rax
    rbx = v5841;

    // 0x142675061: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5495;

    // 0x142675068: imul rcx, r9
    rcx = t130;

    // 0x14267506c: mov r10, qword ptr [rbp - 0x118]
    r10 = v3681;

    // 0x142675073: mov rax, r10
    rax = v5870;

    // 0x142675076: imul rax, r9
    rax = v5864;

    // 0x142675084: imul r8, rax
    r8 = t131;

    // 0x142675092: imul rax, rsi
    rax = t132;

    // 0x142675096: add rax, rcx
    rax = t133;

    // 0x1426750a3: imul rcx, r9
    rcx = t134;

    // 0x1426750a7: imul rsi, r9
    rsi = t135;

    // 0x1426750b5: imul rdi, r9
    rdi = t136;

    // 0x1426750b9: add rcx, r8
    rcx = t137;

    // 0x1426750bc: mov r9, rcx
    r9 = v5914;

    // 0x1426750bf: mov r15, qword ptr [rbp - 0x100]
    r15 = v4373;

    // 0x1426750c6: imul r9, r15
    r9 = v5922;

    // 0x1426750ca: sub r8, r9
    r8 = t138;

    // 0x1426750cd: add rsi, r8
    rsi = t139;

    // 0x1426750d0: add rdi, r8
    rdi = t140;

    // 0x1426750d3: imul r8, qword ptr [rbp - 0x38]
    r8 = t141;

    // 0x1426750d8: add r9, r8
    r9 = t142;

    // 0x1426750db: add rax, r9
    rax = t143;

    // 0x1426750de: sub rcx, r9
    rcx = t144;

    // 0x1426750e1: sub rsi, r8
    rsi = t145;

    // 0x1426750e4: sub rdi, r8
    rdi = t146;

    // 0x1426750e7: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t147;

    // 0x1426750ef: add rax, rsi
    rax = t148;

    // 0x1426750f2: sub rcx, rsi
    rcx = t149;

    // 0x1426750f5: sub rdi, rsi
    rdi = t150;

    // 0x1426750f8: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t151;

    // 0x142675100: add rax, rcx
    rax = t152;

    // 0x142675103: sub rdi, rcx
    rdi = t153;

    // 0x142675106: or r12, qword ptr [rbp - 0xb8]
    r12 = t154;

    // 0x142675111: mov rcx, r12
    rcx = v6046;

    // 0x142675114: or rcx, qword ptr [rbp - 0x50]
    rcx = v6064;

    // 0x14267511c: imul rdi, rcx
    rdi = t155;

    // 0x142675120: add rdi, rax
    rdi = t156;

    // 0x142675123: mov rax, qword ptr [rbp - 0x18]
    rax = v5508;

    // 0x142675127: sub rax, qword ptr [rbp - 0x10]
    rax = v6096;

    // 0x142675132: mov rax, qword ptr [rbp - 0x110]
    rax = v5030;

    // 0x142675144: mov rax, qword ptr [rbp - 0x20]
    rax = v3152;

    // 0x142675148: or rax, qword ptr [rbp - 0x28]
    rax = t157;

    // 0x14267514f: or rax, qword ptr [rbp - 0x30]
    rax = t158;

    // 0x142675153: setne r14b
    r14 = t159;

    // 0x142675157: and r8d, r14d
    r8 = t160;

    // 0x14267515c: mov rax, qword ptr [rbp - 0x90]
    rax = v4311;

    // 0x142675163: or rax, qword ptr [rbp - 0xa0]
    rax = v4213;

    // 0x14267516a: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x142675192: imul r11, r10
    r11 = v6232;

    // 0x142675196: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4391;

    // 0x1426751aa: mov r13, r10
    r13 = v5870;

    // 0x1426751ad: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5521;

    // 0x1426751d4: add r9, rsi
    r9 = v6280;

    // 0x1426751db: mov rdx, r9
    rdx = v6284;

    // 0x1426751de: mov r9, r15
    r9 = v5924;

    // 0x1426751e5: mov r15, rdx
    r15 = v6307;

    // 0x1426751ec: mov rax, r10
    rax = v5870;

    // 0x1426751ef: mov rdx, r10
    rdx = v5870;

    // 0x1426751f2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5534;

    // 0x1426751f6: imul rax, rcx
    rax = v6328;

    // 0x14267520b: imul r10, rcx
    r10 = t161;

    // 0x142675219: imul rcx, rax
    rcx = t162;

    // 0x14267521d: add r10, rcx
    r10 = t163;

    // 0x142675224: imul r10, r9
    r10 = v6357;

    // 0x14267522c: imul r12, r9
    r12 = v6256;

    // 0x14267523a: imul r10, rdx
    r10 = v6395;

    // 0x14267524c: imul rbx, r9
    rbx = v6403;

    // 0x142675263: or dl, r14b
    rdx = t159;

    // 0x142675266: and r9d, r14d
    r9 = t164;

    // 0x142675269: mov ebx, r14d
    rbx = t165;

    // 0x14267526c: or ebx, edi
    rbx = t165;

    // 0x14267526e: and r8d, ebx
    r8 = t166;

    // 0x142675271: movzx edx, dl
    rdx = t167;

    // 0x142675274: and edx, r8d
    rdx = t168;

    // 0x142675277: or rdx, qword ptr [rbp - 0x80]
    rdx = t169;

    // 0x14267527b: imul rdx, qword ptr [rbp - 0x18]
    rdx = t170;

    // 0x142675280: add rdx, qword ptr [rbp - 0x10]
    rdx = v6495;

    // 0x142675284: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x14267528f: mov r14, qword ptr [rbp - 0x138]
    r14 = v4480;

    // 0x142675296: sub r14, r12
    r14 = t171;

    // 0x1426752a3: add r14, rdx
    r14 = t172;

    // 0x1426752b4: sub rsi, r15
    rsi = v6280;

    // 0x1426752b7: mov rax, qword ptr [rbp - 0xb0]
    rax = v5521;

    // 0x1426752c2: add r8, rsi
    r8 = v6554;

    // 0x1426752d3: add rdx, rsi
    rdx = v6554;

    // 0x1426752d6: mov r15, qword ptr [rbp - 0x38]
    r15 = v3175;

    // 0x1426752e2: mov rax, qword ptr [rbp - 0xa0]
    rax = v6330;

    // 0x1426752f3: imul rax, r11
    rax = t173;

    // 0x1426752fe: sub rcx, qword ptr [rbp - 0x60]
    rcx = t174;

    // 0x142675302: mov rax, qword ptr [rbp - 0x40]
    rax = v5534;

    // 0x142675306: imul r11, rax
    r11 = t175;

    // 0x14267530a: add r11, rcx
    r11 = t176;

    // 0x142675317: imul rsi, rax
    rsi = t177;

    // 0x14267531b: add rsi, rcx
    rsi = t178;

    // 0x14267531e: imul rcx, r15
    rcx = t179;

    // 0x142675326: imul r14, r15
    r14 = t180;

    // 0x14267532e: mov rax, r10
    rax = v6681;

    // 0x142675331: imul rax, r15
    rax = t181;

    // 0x142675339: mov ecx, r15d
    rcx = t39;

    // 0x14267533c: or ecx, dword ptr [rbp - 0x90]
    rcx = t39;

    // 0x142675342: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4633;

    // 0x142675349: or ecx, r15d
    rcx = t182;

    // 0x14267534c: and ecx, ebx
    rcx = t183;

    // 0x14267534e: or rcx, qword ptr [rbp - 0x70]
    rcx = t184;

    // 0x14267535c: imul rbx, rcx
    rbx = t185;

    // 0x14267536a: add rcx, rbx
    rcx = t186;

    // 0x14267536d: imul rcx, qword ptr [rbp - 0x160]
    rcx = t187;

    // 0x14267538a: add r14, r12
    r14 = t188;

    // 0x14267538d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4582;

    // 0x142675394: sub rcx, r14
    rcx = t189;

    // 0x1426753a1: add rbx, rcx
    rbx = t190;

    // 0x1426753a4: mov rcx, r15
    rcx = v6715;

    // 0x1426753a7: imul rbx, r15
    rbx = t191;

    // 0x1426753ab: add rbx, r14
    rbx = t192;

    // 0x1426753ae: mov rax, qword ptr [rbp - 0x140]
    rax = v4668;

    // 0x1426753b5: sub rax, rbx
    rax = t193;

    // 0x1426753c2: add r12, rax
    r12 = t194;

    // 0x1426753c5: mov rax, qword ptr [rbp - 0x20]
    rax = v6307;

    // 0x1426753c9: mov r14, qword ptr [rbp - 0x58]
    r14 = v6592;

    // 0x1426753cd: add rax, r14
    rax = v6844;

    // 0x1426753d4: sub r8, r14
    r8 = v6568;

    // 0x1426753db: mov r14, qword ptr [rbp - 0x30]
    r14 = v6284;

    // 0x1426753df: sub r14, rax
    r14 = v6877;

    // 0x1426753e2: sub r14, r8
    r14 = v6879;

    // 0x1426753e5: mov rax, qword ptr [rbp - 0xc8]
    rax = v4901;

    // 0x1426753f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v6376;

    // 0x1426753f8: mov r15, qword ptr [rbp - 0x10]
    r15 = v6662;

    // 0x1426753fc: add r14, r15
    r14 = t195;

    // 0x1426753ff: sub r11, r15
    r11 = t196;

    // 0x142675402: imul r11, rcx
    r11 = t197;

    // 0x142675406: mov r15, qword ptr [rbp - 0x28]
    r15 = v6357;

    // 0x14267540a: sub r15, r14
    r15 = t198;

    // 0x14267540d: sub r15, r11
    r15 = t199;

    // 0x142675410: imul r15, rax
    r15 = t200;

    // 0x142675418: imul r12, rax
    r12 = t201;

    // 0x14267541c: sub r10, qword ptr [rbp - 0x18]
    r10 = t202;

    // 0x14267542a: add r15, r10
    r15 = t203;

    // 0x14267542d: imul r15, rcx
    r15 = t204;

    // 0x142675435: sub r10, r15
    r10 = t205;

    // 0x142675442: add r15, r10
    r15 = t206;

    // 0x142675445: imul r15, rax
    r15 = t207;

    // 0x14267544d: mov r15, rax
    r15 = v6895;

    // 0x142675450: or r15, qword ptr [rbp - 0x50]
    r15 = v7039;

    // 0x142675454: or r9, r15
    r9 = t208;

    // 0x142675457: or r9, rcx
    r9 = t209;

    // 0x14267545a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3655;

    // 0x142675471: imul r9, rcx
    r9 = t210;

    // 0x142675475: add rdi, r9
    rdi = t211;

    // 0x142675478: mov rax, qword ptr [rbp - 0xd8]
    rax = v3907;

    // 0x14267547f: sub rax, rdi
    rax = t212;

    // 0x142675482: add rax, r15
    rax = t213;

    // 0x142675485: sub rcx, r9
    rcx = t214;

    // 0x142675488: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5377;

    // 0x14267548f: imul rax, r9
    rax = v7104;

    // 0x142675493: sub rcx, rax
    rcx = t215;

    // 0x142675496: add rax, rdi
    rax = t216;

    // 0x1426754a3: add rdi, rax
    rdi = t217;

    // 0x1426754a6: mov r15, qword ptr [rbp - 0x128]
    r15 = v5660;

    // 0x1426754ad: imul rcx, r15
    rcx = t218;

    // 0x1426754b1: add rdi, rcx
    rdi = t219;

    // 0x1426754b4: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x1426754d1: add r13, rcx
    r13 = v7181;

    // 0x1426754d4: add r13, qword ptr [rbp - 0x20]
    r13 = v6846;

    // 0x1426754d8: sub rdx, qword ptr [rbp - 0x58]
    rdx = v6582;

    // 0x1426754dc: add r13, r8
    r13 = v6873;

    // 0x1426754df: sub rdx, r8
    rdx = v7201;

    // 0x1426754e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6897;

    // 0x1426754e6: add r13, rcx
    r13 = v7225;

    // 0x1426754e9: sub rdx, rcx
    rdx = v7217;

    // 0x1426754ec: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6066;

    // 0x1426754f4: add rdx, r13
    rdx = v7227;

    // 0x1426754f7: mov r8, rax
    r8 = v7166;

    // 0x14267550b: imul rax, qword ptr [rbp - 0x40]
    rax = t220;

    // 0x142675510: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6611;

    // 0x142675517: add rdx, rax
    rdx = t221;

    // 0x14267551a: add rdx, r14
    rdx = t222;

    // 0x14267551d: sub rsi, qword ptr [rbp - 0x10]
    rsi = t223;

    // 0x142675521: add rdx, r11
    rdx = t224;

    // 0x142675524: sub rsi, r11
    rsi = t225;

    // 0x142675527: mov rax, qword ptr [rbp - 0x28]
    rax = v6954;

    // 0x14267552b: add rdx, rax
    rdx = t226;

    // 0x14267552e: sub rsi, rax
    rsi = t227;

    // 0x142675531: imul rsi, rcx
    rsi = t228;

    // 0x142675535: add rsi, rdx
    rsi = t229;

    // 0x14267553f: add r12, rbx
    r12 = t230;

    // 0x142675542: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5119;

    // 0x142675549: sub rcx, r12
    rcx = t231;

    // 0x142675556: add rax, rcx
    rax = t232;

    // 0x142675559: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5090;

    // 0x142675561: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5480;

    // 0x142675568: lea rcx, [rax + rdi]
    rcx = v7393;

    // 0x14267556c: add rcx, r12
    rcx = t233;

    // 0x142675579: sub rdx, rcx
    rdx = t234;

    // 0x14267557c: add r12, rdi
    r12 = t235;

    // 0x14267557f: add r12, rax
    r12 = v7415;

    // 0x14267558c: add rax, r12
    rax = t236;

    // 0x14267558f: imul rdx, r15
    rdx = t237;

    // 0x142675593: add rax, rdx
    rax = t238;

    // 0x142675596: mov r12, r8
    r12 = v7257;

    // 0x1426755ad: add rax, qword ptr [rbp - 0x98]
    rax = t239;

    // 0x1426755bb: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7024;

    // 0x1426755bf: sub r10, rdi
    r10 = t240;

    // 0x1426755cc: add rax, r10
    rax = t241;

    // 0x1426755d3: sub r10, rax
    r10 = v7497;

    // 0x1426755e0: add rcx, r10
    rcx = t242;

    // 0x1426755e3: imul rcx, r9
    rcx = v7529;

    // 0x1426755e7: sub r10, rcx
    r10 = t243;

    // 0x1426755f4: add rdx, r10
    rdx = t244;

    // 0x1426755f7: imul rdx, r15
    rdx = t245;

    // 0x1426755fb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6405;

    // 0x142675606: add rsi, qword ptr [rbp - 0x18]
    rsi = t246;

    // 0x14267560a: add rsi, qword ptr [rbp - 0x48]
    rsi = t247;

    // 0x14267560e: add rsi, rdi
    rsi = t248;

    // 0x142675611: add rsi, rax
    rsi = v7589;

    // 0x142675614: add rsi, rcx
    rsi = t249;

    // 0x142675617: add rsi, rdx
    rsi = t250;

    // 0x142675624: add rax, rsi
    rax = t251;

    // 0x142675627: add rax, qword ptr [rbp - 0x88]
    rax = t252;

    // 0x142675635: pop rbp
    rbp = v2057;

    // 0x14048ccde: mov rsp, r12
    rsp = v7453;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5713;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6088;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6499;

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
    r9 = v6756;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7158;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7249;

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
    rdx = v7340;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048ccee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x1403c1948: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a8ca8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a8cb9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14267463a: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142674658: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t337;
    *(uint8_t*)0x7fff001fecd6 = t338;
    *(uint8_t*)0x7fff001fecd5 = t339;
    *(uint8_t*)0x7fff001fecd4 = t340;
    *(uint8_t*)0x7fff001fecd3 = t341;
    *(uint8_t*)0x7fff001fecd2 = t342;
    *(uint8_t*)0x7fff001fecd1 = t343;
    *(uint64_t*)0x7fff001fecd0 = v2796;

    // 0x142674694: movzx eax, sil
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x142674703: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t346;
    *(uint8_t*)0x7fff001fee0e = t347;
    *(uint8_t*)0x7fff001fee0d = t348;
    *(uint8_t*)0x7fff001fee0c = t349;
    *(uint8_t*)0x7fff001fee0b = t350;
    *(uint8_t*)0x7fff001fee0a = t351;
    *(uint8_t*)0x7fff001fee09 = t352;
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x142674711: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v2854;

    // 0x142674747: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v3058;

    // 0x14267478f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t367;
    *(uint8_t*)0x7fff001fee16 = t368;
    *(uint8_t*)0x7fff001fee15 = t369;
    *(uint8_t*)0x7fff001fee14 = t370;
    *(uint8_t*)0x7fff001fee13 = t371;
    *(uint8_t*)0x7fff001fee12 = t372;
    *(uint8_t*)0x7fff001fee11 = t373;
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x14267479b: and eax, edx
    *(bytes<0>*)<sym> = t374;

    // 0x14267479d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v3175;

    // 0x1426747a8: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t382;
    *(uint8_t*)0x7fff001fedf6 = t383;
    *(uint8_t*)0x7fff001fedf5 = t384;
    *(uint8_t*)0x7fff001fedf4 = t385;
    *(uint8_t*)0x7fff001fedf3 = t386;
    *(uint8_t*)0x7fff001fedf2 = t387;
    *(uint8_t*)0x7fff001fedf1 = t388;
    *(uint64_t*)0x7fff001fedf0 = v3193;

    // 0x1426747b6: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x1426747ba: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe3d355145fd27d9;

    // 0x1426747ce: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe3d355145fd27da;

    // 0x1426748a7: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3252;

    // 0x1426748b2: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v3495;

    // 0x1426748cc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426748f8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14267492b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142674971: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xfb;
    *(uint8_t*)0x7fff001fecde = 0x55;
    *(uint8_t*)0x7fff001fecdd = 0x2e;
    *(uint8_t*)0x7fff001fecdc = 0xdc;
    *(uint8_t*)0x7fff001fecdb = 0xf2;
    *(uint8_t*)0x7fff001fecda = 0xcb;
    *(uint8_t*)0x7fff001fecd9 = 0xe2;
    *(uint64_t*)0x7fff001fecd8 = v3687;

    // 0x14267497c: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3706;

    // 0x1426749e9: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426749f1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142674a06: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v3907;

    // 0x142674af0: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4016;

    // 0x142674af4: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3681;

    // 0x142674b04: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4213;

    // 0x142674b1c: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3655;

    // 0x142674b54: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4311;

    // 0x142674b96: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4391;

    // 0x142674bde: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4373;

    // 0x142674beb: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v4480;

    // 0x142674c2a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t403;
    *(uint8_t*)0x7fff001fecee = t404;
    *(uint8_t*)0x7fff001feced = t405;
    *(uint8_t*)0x7fff001fecec = t406;
    *(uint8_t*)0x7fff001feceb = t407;
    *(uint8_t*)0x7fff001fecea = t408;
    *(uint8_t*)0x7fff001fece9 = t409;
    *(uint64_t*)0x7fff001fece8 = v4582;

    // 0x142674c3a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v4549;

    // 0x142674c54: and eax, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x142674c57: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v4633;

    // 0x142674c62: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t425;
    *(uint8_t*)0x7fff001fedb6 = t426;
    *(uint8_t*)0x7fff001fedb5 = t427;
    *(uint8_t*)0x7fff001fedb4 = t428;
    *(uint8_t*)0x7fff001fedb3 = t429;
    *(uint8_t*)0x7fff001fedb2 = t430;
    *(uint8_t*)0x7fff001fedb1 = t431;
    *(uint64_t*)0x7fff001fedb0 = v4651;

    // 0x142674c6c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t432;
    *(uint8_t*)0x7fff001fecf6 = t433;
    *(uint8_t*)0x7fff001fecf5 = t434;
    *(uint8_t*)0x7fff001fecf4 = t435;
    *(uint8_t*)0x7fff001fecf3 = t436;
    *(uint8_t*)0x7fff001fecf2 = t437;
    *(uint8_t*)0x7fff001fecf1 = t438;
    *(uint64_t*)0x7fff001fecf0 = v4668;

    // 0x142674d3a: and esi, r10d
    *(bytes<0>*)<sym> = t417;

    // 0x142674d3d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t439;
    *(uint8_t*)0x7fff001fed6e = t440;
    *(uint8_t*)0x7fff001fed6d = t441;
    *(uint8_t*)0x7fff001fed6c = t442;
    *(uint8_t*)0x7fff001fed6b = t443;
    *(uint8_t*)0x7fff001fed6a = t444;
    *(uint8_t*)0x7fff001fed69 = t445;
    *(uint64_t*)0x7fff001fed68 = v4901;

    // 0x142674d4b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t446;
    *(uint8_t*)0x7fff001fed3e = t447;
    *(uint8_t*)0x7fff001fed3d = t448;
    *(uint8_t*)0x7fff001fed3c = t449;
    *(uint8_t*)0x7fff001fed3b = t450;
    *(uint8_t*)0x7fff001fed3a = t451;
    *(uint8_t*)0x7fff001fed39 = t452;
    *(uint64_t*)0x7fff001fed38 = v4919;

    // 0x142674d57: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe3;
    *(uint8_t*)0x7fff001fed16 = 0x6d;
    *(uint8_t*)0x7fff001fed15 = 0xeb;
    *(uint8_t*)0x7fff001fed14 = 0xf7;
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0xeb;
    *(uint8_t*)0x7fff001fed11 = 0x4d;
    *(uint64_t*)0x7fff001fed10 = v4943;

    // 0x142674da0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xb1;
    *(uint8_t*)0x7fff001fed26 = 0x21;
    *(uint8_t*)0x7fff001fed25 = 0x1;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0x8e;
    *(uint8_t*)0x7fff001fed22 = 0xa4;
    *(uint8_t*)0x7fff001fed21 = 0xc8;
    *(uint64_t*)0x7fff001fed20 = v5030;

    // 0x142674dd2: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5090;

    // 0x142674de0: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x51;
    *(uint8_t*)0x7fff001fed06 = 0x39;
    *(uint8_t*)0x7fff001fed05 = 0x8f;
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0x85;
    *(uint8_t*)0x7fff001fed02 = 0xdb;
    *(uint8_t*)0x7fff001fed01 = 0x7b;
    *(uint64_t*)0x7fff001fed00 = v5119;

    // 0x142674eb3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5356;

    // 0x142674eca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5377;

    // 0x142674f24: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0xc;
    *(uint8_t*)0x7fff001fed75 = 0x4d;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0xfc;
    *(uint8_t*)0x7fff001fed72 = 0xa3;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v5480;

    // 0x142674f33: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v5495;

    // 0x142674f3e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v5508;

    // 0x142674f49: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5521;

    // 0x142674f57: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v5534;

    // 0x142674f63: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5549;

    // 0x142674f7c: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5562;

    // 0x142674f97: cmp r13, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x142674fa2: movzx ecx, r9b
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x142674fa6: and edx, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x142674ff8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t478;
    *(uint8_t*)0x7fff001fed9e = t479;
    *(uint8_t*)0x7fff001fed9d = t480;
    *(uint8_t*)0x7fff001fed9c = t481;
    *(uint8_t*)0x7fff001fed9b = t482;
    *(uint8_t*)0x7fff001fed9a = t483;
    *(uint8_t*)0x7fff001fed99 = t484;
    *(uint64_t*)0x7fff001fed98 = v5732;

    // 0x142675043: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t485;
    *(uint8_t*)0x7fff001fed0e = t486;
    *(uint8_t*)0x7fff001fed0d = t487;
    *(uint8_t*)0x7fff001fed0c = t488;
    *(uint8_t*)0x7fff001fed0b = t489;
    *(uint8_t*)0x7fff001fed0a = t490;
    *(uint8_t*)0x7fff001fed09 = t491;
    *(uint64_t*)0x7fff001fed08 = v5660;

    // 0x142675050: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t492;
    *(uint8_t*)0x7fff001fedae = t493;
    *(uint8_t*)0x7fff001fedad = t494;
    *(uint8_t*)0x7fff001fedac = t495;
    *(uint8_t*)0x7fff001fedab = t496;
    *(uint8_t*)0x7fff001fedaa = t497;
    *(uint8_t*)0x7fff001feda9 = t498;
    *(uint64_t*)0x7fff001feda8 = v5841;

    // 0x14267510d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint64_t*)0x7fff001fedb0 = v6046;

    // 0x142675118: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t506;
    *(uint8_t*)0x7fff001fedc6 = t507;
    *(uint8_t*)0x7fff001fedc5 = t508;
    *(uint8_t*)0x7fff001fedc4 = t509;
    *(uint8_t*)0x7fff001fedc3 = t510;
    *(uint8_t*)0x7fff001fedc2 = t511;
    *(uint8_t*)0x7fff001fedc1 = t512;
    *(uint64_t*)0x7fff001fedc0 = v6066;

    // 0x14267512b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t513;
    *(uint8_t*)0x7fff001fee1e = t514;
    *(uint8_t*)0x7fff001fee1d = t515;
    *(uint8_t*)0x7fff001fee1c = t516;
    *(uint8_t*)0x7fff001fee1b = t517;
    *(uint8_t*)0x7fff001fee1a = t518;
    *(uint8_t*)0x7fff001fee19 = t519;
    *(uint64_t*)0x7fff001fee18 = v6098;

    // 0x142675157: and r8d, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x14267516e: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v5849;

    // 0x142675171: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v5713;

    // 0x142675175: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v6088;

    // 0x14267517e: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1426751d7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6284;

    // 0x1426751e8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6307;

    // 0x1426751fa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t542;
    *(uint8_t*)0x7fff001fed96 = t543;
    *(uint8_t*)0x7fff001fed95 = t544;
    *(uint8_t*)0x7fff001fed94 = t545;
    *(uint8_t*)0x7fff001fed93 = t546;
    *(uint8_t*)0x7fff001fed92 = t547;
    *(uint8_t*)0x7fff001fed91 = t548;
    *(uint64_t*)0x7fff001fed90 = v6330;

    // 0x142675220: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t549;
    *(uint8_t*)0x7fff001fee0e = t550;
    *(uint8_t*)0x7fff001fee0d = t551;
    *(uint8_t*)0x7fff001fee0c = t552;
    *(uint8_t*)0x7fff001fee0b = t553;
    *(uint8_t*)0x7fff001fee0a = t554;
    *(uint8_t*)0x7fff001fee09 = t555;
    *(uint64_t*)0x7fff001fee08 = v6357;

    // 0x142675228: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t556;
    *(uint8_t*)0x7fff001fedd6 = t557;
    *(uint8_t*)0x7fff001fedd5 = t558;
    *(uint8_t*)0x7fff001fedd4 = t559;
    *(uint8_t*)0x7fff001fedd3 = t560;
    *(uint8_t*)0x7fff001fedd2 = t561;
    *(uint8_t*)0x7fff001fedd1 = t562;
    *(uint64_t*)0x7fff001fedd0 = v6376;

    // 0x142675250: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xc9;
    *(uint8_t*)0x7fff001fedce = 0x4;
    *(uint8_t*)0x7fff001fedcd = 0x4;
    *(uint8_t*)0x7fff001fedcc = 0x6c;
    *(uint8_t*)0x7fff001fedcb = 0x23;
    *(uint8_t*)0x7fff001fedca = 0x73;
    *(uint8_t*)0x7fff001fedc9 = 0xde;
    *(uint64_t*)0x7fff001fedc8 = v6405;

    // 0x142675266: and r9d, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x142675269: mov ebx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x14267526e: and r8d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x142675271: movzx edx, dl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x142675274: and edx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x142675288: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
    *(uint64_t*)0x7fff001fee90 = v6499;

    // 0x1426752de: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6592;

    // 0x1426752f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t575;
    *(uint8_t*)0x7fff001fed8e = t576;
    *(uint8_t*)0x7fff001fed8d = t577;
    *(uint8_t*)0x7fff001fed8c = t578;
    *(uint8_t*)0x7fff001fed8b = t579;
    *(uint8_t*)0x7fff001fed8a = t580;
    *(uint8_t*)0x7fff001fed89 = t581;
    *(uint64_t*)0x7fff001fed88 = v6611;

    // 0x142675322: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t582;
    *(uint8_t*)0x7fff001fee26 = t583;
    *(uint8_t*)0x7fff001fee25 = t584;
    *(uint8_t*)0x7fff001fee24 = t585;
    *(uint8_t*)0x7fff001fee23 = t586;
    *(uint8_t*)0x7fff001fee22 = t587;
    *(uint8_t*)0x7fff001fee21 = t588;
    *(uint64_t*)0x7fff001fee20 = v6662;

    // 0x142675335: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v6691;

    // 0x142675349: or ecx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x14267534c: and ecx, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x142675375: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t598;
    *(uint8_t*)0x7fff001fef2e = t599;
    *(uint8_t*)0x7fff001fef2d = t600;
    *(uint8_t*)0x7fff001fef2c = t601;
    *(uint8_t*)0x7fff001fef2b = t602;
    *(uint8_t*)0x7fff001fef2a = t603;
    *(uint8_t*)0x7fff001fef29 = t604;
    *(uint64_t*)0x7fff001fef28 = v6756;

    // 0x1426753d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6846;

    // 0x1426753f0: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6897;

    // 0x142675414: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t605;
    *(uint8_t*)0x7fff001fee0e = t606;
    *(uint8_t*)0x7fff001fee0d = t607;
    *(uint8_t*)0x7fff001fee0c = t608;
    *(uint8_t*)0x7fff001fee0b = t609;
    *(uint8_t*)0x7fff001fee0a = t610;
    *(uint8_t*)0x7fff001fee09 = t611;
    *(uint64_t*)0x7fff001fee08 = v6954;

    // 0x142675431: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v6991;

    // 0x142675449: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v7024;

    // 0x1426754b8: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t626;
    *(uint8_t*)0x7fff001fef36 = t627;
    *(uint8_t*)0x7fff001fef35 = t628;
    *(uint8_t*)0x7fff001fef34 = t629;
    *(uint8_t*)0x7fff001fef33 = t630;
    *(uint8_t*)0x7fff001fef32 = t631;
    *(uint8_t*)0x7fff001fef31 = t632;
    *(uint64_t*)0x7fff001fef30 = v7158;

    // 0x1426754fa: mov qword ptr [rax + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7249;

    // 0x142675538: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v7340;

    // 0x142675599: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v7445;

    // 0x1426755b4: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7476;

    // 0x14048cce1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x14048cce6;

    // 0x14048ccee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x14048ccf2;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t683;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t684;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t685;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t686;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t687;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t688;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t688;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t689;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t689;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t690;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t690;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t691;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t691;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t692;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t692;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t693;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t693;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t694;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t694;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t695;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t695;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t696;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t696;
```
