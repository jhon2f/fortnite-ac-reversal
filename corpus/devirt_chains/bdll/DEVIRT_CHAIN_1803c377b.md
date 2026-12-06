# Devirtualized pseudocode — chain bdll_1803c377b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c377b` |
| seed | `0xd94fab0572dfd452` |
| insns_emulated | `4000` |
| expected_insns | `1195` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c270053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1171 |
| raw mem_writes | 6902 |
| stmts after lifting | 8073 |
| constant-only writes before fold | 6928 |
| constant-only writes after fold  | 6928 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 6220 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x10
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c270055
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2872)
    t2 = zext<?>(v2875)
    t3 = (v2883 >> 0x1f)
    t4 = concat(0x0, ((v2914 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2922)
    t6 = (v2931 << 0x1f)
    t7 = (v2876 | v2933)
    t8 = (v2947 >> 0x3e)
    t9 = concat(extract<63:8>(v2923), ((v2961 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2914 == 1) ? 0x1 : 0x0) & ((v2961 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2914 == 1) ? 0x1 : 0x0) & ((v2961 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2949)))
   t12 = zext<?>(v2981)
   t13 = (v2982 << 0x3e)
   t14 = (v2991 & v2940)
   t15 = (v2993 | v2984)
   t16 = (v3043 - v3000)
   t17 = zext<?>(v3141)
   t18 = (v3181 ^ v2859)
   t19 = (v3992 - v3994)
   t20 = (v4383 + v3996)
   t21 = (v4398 + v4390)
   t22 = (v4470 - v4472)
   t23 = (v4474 + v4463)
   t24 = (v4482 - v4492)
   t25 = (v4507 + v4499)
   t26 = (v5149 ^ v5145)
   t27 = (v5151 * v5145)
   t28 = (v5162 >> 0x3c)
   t29 = (v5171 >> 0x20)
   t30 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t31 = (v5180 ^ v5158)
   t32 = (v5205 * v5145)
   t33 = (v5218 ^ v5216)
   t34 = (v5220 * v5216)
   t35 = (v5231 >> 0x3c)
   t36 = (v5240 >> 0x20)
   t37 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t38 = (v5249 ^ v5227)
   t39 = (v5256 * v5216)
   t40 = (v5212 ^ v5263)
   t41 = concat(0x0, ((v5329 == 1) ? 0x1 : 0x0))
   t42 = (v5348 ^ v5344)
   t43 = (v5350 * v5344)
   t44 = (v5361 >> 0x3c)
   t45 = (v5370 >> 0x20)
   t46 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
   t47 = (v5379 ^ v5357)
   t48 = (v5386 * v5344)
   t49 = (v5393 ^ v5263)
   t50 = concat(0x0, ((v5419 == 1) ? 0x1 : 0x0))
   t51 = (v5432 ^ v5430)
   t52 = (v5434 * v5430)
   t53 = (v5445 >> 0x3c)
   t54 = (v5454 >> 0x20)
   t55 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
   t56 = (v5463 ^ v5441)
   t57 = (v5470 * v5430)
   t58 = (v5477 ^ v5263)
   t59 = concat(0x0, ((v5503 == 1) ? 0x1 : 0x0))
   t60 = (v5518 ^ v5514)
   t61 = (v5520 * v5514)
   t62 = (v5531 >> 0x3c)
   t63 = (v5540 >> 0x20)
   t64 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t65 = (v5558 ^ v5556)
   t66 = (v5560 * v5556)
   t67 = (v5571 >> 0x3c)
   t68 = (v5580 >> 0x20)
   t69 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
   t70 = (v5549 ^ v5527)
   t71 = (v5596 * v5514)
   t72 = (v5589 ^ v5567)
   t73 = (v5607 * v5556)
   t74 = (v5603 ^ v5614)
   t75 = concat(extract<63:8>(v5527), ((v5633 == 0) ? 0x1 : 0x0))
   t76 = (v5643 ^ v5641)
   t77 = (v5645 * v5641)
   t78 = (v5656 >> 0x3c)
   t79 = (v5665 >> 0x20)
   t80 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t81 = (v5674 ^ v5652)
   t82 = (v5681 * v5641)
   t83 = (v5688 ^ v5614)
   t84 = concat(extract<63:8>(v5567), ((v5707 == 0) ? 0x1 : 0x0))
   t85 = (v5717 ^ v5715)
   t86 = (v5719 * v5715)
   t87 = (v5730 >> 0x3c)
   t88 = (v5739 >> 0x20)
   t89 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
   t90 = (v5748 ^ v5726)
   t91 = (v5755 * v5715)
   t92 = (v5762 ^ v5614)
   t93 = zext<?>(v5773)
   t94 = concat(extract<63:8>(v5774), (((v5707 == 0) ? 0x1 : 0x0) | ((v5633 == 0) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v5527), ((v5791 == 0) ? 0x1 : 0x0))
   t96 = (v5346 ^ v5799)
   t97 = (v5801 * v5799)
   t98 = (v5812 >> 0x3c)
   t99 = (v5821 >> 0x20)
  t100 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t101 = (v5830 ^ v5808)
  t102 = (v5837 * v5799)
  t103 = (v5844 ^ v5263)
  t104 = (v5884 + v5876)
  t105 = concat(extract<63:8>(v5774), ((((v5707 == 0) ? 0x1 : 0x0) | ((v5633 == 0) ? 0x1 : 0x0)) | ((v5791 == 0) ? 0x1 : 0x0)))
  t106 = (v5950 ^ v5946)
  t107 = (v5952 * v5946)
  t108 = (v5963 >> 0x3c)
  t109 = (v5972 >> 0x20)
  t110 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
  t111 = (v5981 ^ v5959)
  t112 = (v6000 * v5946)
  t113 = (v6013 ^ v6011)
  t114 = (v6015 * v6011)
  t115 = (v6026 >> 0x3c)
  t116 = (v6035 >> 0x20)
  t117 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
  t118 = (v6044 ^ v6022)
  t119 = (v6051 * v6011)
  t120 = (v6058 ^ v6007)
  t121 = (v6120 ^ v6113)
  t122 = (v6146 ^ v6144)
  t123 = (v6150 * v6144)
  t124 = (v6161 >> 0x3c)
  t125 = (v6170 >> 0x20)
  t126 = (v6172 >> (zext<64>(extract<7:0>(v6163)) & 0x3f))
  t127 = (v6179 ^ v6157)
  t128 = (v6186 * v6144)
  t129 = (v6193 ^ v6007)
  t130 = (v6204 ^ v6197)
  t131 = concat(extract<63:8>(v5948), ((v6211 == 1) ? 0x1 : 0x0))
  t132 = (v6232 ^ v6230)
  t133 = (v6236 * v6230)
  t134 = (v6247 >> 0x3c)
  t135 = (v6256 >> 0x20)
  t136 = (v6258 >> (zext<64>(extract<7:0>(v6249)) & 0x3f))
  t137 = (v6265 ^ v6243)
  t138 = (v6272 * v6230)
  t139 = (v6279 ^ v6007)
  t140 = (v6290 ^ v6283)
  t141 = concat(extract<63:8>(v6148), ((v6297 == 1) ? 0x1 : 0x0))
  t142 = (v6318 ^ v6316)
  t143 = (v6320 * v6316)
  t144 = (v6331 >> 0x3c)
  t145 = (v6340 >> 0x20)
  t146 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t147 = (v6349 ^ v6327)
  t148 = (v6356 * v6316)
  t149 = (v6363 ^ v6007)
  t150 = (v6407 ^ v6403)
  t151 = (v6409 * v6403)
  t152 = (v6420 >> 0x3c)
  t153 = (v6429 >> 0x20)
  t154 = (v6431 >> (zext<64>(extract<7:0>(v6422)) & 0x3f))
  t155 = (v6445 + v6395)
  t156 = (v6438 ^ v6416)
  t157 = (v6455 * v6403)
  t158 = (v6468 ^ v6466)
  t159 = (v6470 * v6466)
  t160 = (v6481 >> 0x3c)
  t161 = (v6490 >> 0x20)
  t162 = (v6492 >> (zext<64>(extract<7:0>(v6483)) & 0x3f))
  t163 = (v6499 ^ v6477)
  t164 = (v6506 * v6466)
  t165 = zext<?>(v6517)
  t166 = concat(extract<63:8>(v6518), (((v6211 == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)))
  t167 = concat(extract<63:8>(v6518), ((((v6211 == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) & ((v6297 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v6535)
  t169 = (v6462 ^ v6513)
  t170 = (v6629 ^ v6627)
  t171 = (v6631 * v6627)
  t172 = (v6642 >> 0x3c)
  t173 = (v6651 >> 0x20)
  t174 = (v6653 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
  t175 = (v6660 ^ v6638)
  t176 = (v6667 * v6627)
  t177 = (v6674 ^ v6513)
  t178 = (v6701 ^ v6699)
  t179 = (v6703 * v6699)
  t180 = (v6714 >> 0x3c)
  t181 = (v6723 >> 0x20)
  t182 = (v6725 >> (zext<64>(extract<7:0>(v6716)) & 0x3f))
  t183 = (v6732 ^ v6710)
  t184 = (v6779 * v6699)
  t185 = (v6786 ^ v6513)
  t186 = concat(extract<63:8>(v5263), ((v6805 == 1) ? 0x1 : 0x0))
  t187 = (v6405 ^ v6813)
  t188 = (v6815 * v6813)
  t189 = (v6826 >> 0x3c)
  t190 = (v6835 >> 0x20)
  t191 = (v6837 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t192 = (v6844 ^ v6822)
  t193 = (v6868 * v6813)
  t194 = (v6875 ^ v6513)
  t195 = (v6918 + v6910)
  t196 = concat(0x7c2728c7b8b6fa, ((v6693 == 1) ? 0x1 : 0x0))
  t197 = concat(0x7c2728c7b8b6fa, (((v6693 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)))
  t198 = concat(0x7c2728c7b8b6fa, ((((v6693 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) & ((v6805 == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v6971)
  t200 = (v7026 - v7019)
  t201 = (v7036 + v7028)
  t202 = (v7321 - v7323)
  t203 = (v7325 + v7314)
  t204 = (v7341 - v7323)
  t205 = (v7367 + v7359)
  t206 = (v7419 | v6122)
  t207 = (v7421 | v6206)
  t208 = concat(0x0, ((v7446 == 0) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v7446 == 0) ? 0x1 : 0x0) | 0x1))
  t210 = concat(0x0, ((((v7446 == 0) ? 0x1 : 0x0) | 0x1) & 0x19))
  t211 = zext<?>(v7515)
  t212 = (v7536 * v7529)
  t213 = (v7542 + v7538)
  t214 = (v7544 * v2859)
  t215 = (v7576 * v7529)
  t216 = (v7580 + v3686)
  t217 = (v7605 - v7603)
  t218 = (v7751 ^ v7747)
  t219 = (v7753 * v7747)
  t220 = (v7764 >> 0x3c)
  t221 = (v7773 >> 0x20)
  t222 = (v7775 >> (zext<64>(extract<7:0>(v7766)) & 0x3f))
  t223 = (v7782 ^ v7760)
  t224 = (v7789 * v7747)
  t225 = (v7749 ^ v7800)
  t226 = (v7802 * v7800)
  t227 = (v7813 >> 0x3c)
  t228 = (v7822 >> 0x20)
  t229 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
  t230 = (v7831 ^ v7809)
  t231 = (v7838 * v7800)
  t232 = (v7845 ^ v7796)
  t233 = (v7856 ^ v7849)
  t234 = (v7865 * v7858)
  t235 = (v7858 * v7871)
  t236 = extract<127:64>((zext<?>(v7858) * 0x8e4d270a1cbd6bcd))
  t237 = (v7878 + v7874)
  t238 = (v7880 + v7867)
  t239 = (v7888 + zext<?>(v7914))
  t240 = (v7912 + v7928)
  t241 = ((v7938 + v7920) + zext<?>(v7932))
  t242 = zext<?>(v7948)
  t243 = concat(0xec30a6feb30bd8, ((v5791 == 0) ? 0x1 : 0x0))
  t244 = concat(0xec30a6feb30bd8, (((v5791 == 0) ? 0x1 : 0x0) | ((v5707 == 0) ? 0x1 : 0x0)))
  t245 = concat(0xec30a6feb30bd8, ((((v5791 == 0) ? 0x1 : 0x0) | ((v5707 == 0) ? 0x1 : 0x0)) | ((v5633 == 0) ? 0x1 : 0x0)))
  t246 = zext<?>(v7982)
  t247 = concat(0x0, ((v6805 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, (((v6805 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, ((((v6805 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) & ((v6693 == 1) ? 0x1 : 0x0)))
  t250 = zext<?>(v8043)
  t251 = concat(0x0, ((v6127 == 1) ? 0x1 : 0x0))
  t252 = concat(0x0, (((v6127 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)))
  t253 = concat(0x0, ((((v6127 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6211 == 1) ? 0x1 : 0x0)))
  t254 = zext<?>(v8063)
  t255 = zext<?>(v8094)
  t256 = zext<?>(v8396)
  t257 = (v8410 * v8380)
  t258 = extract<127:64>((zext<?>(v8410) * 0xc3c0d14349196528))
  t259 = (v8412 + v3560)
  t260 = ((v8417 + v3594) + zext<?>(v8426))
  t261 = (v8464 - v8462)
  t262 = (v8474 + v8466)
  t263 = (v8620 - v8618)
  t264 = (v8630 + v8622)
  t265 = zext<?>(v8979)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2247)
  t323 = extract<55:48>(v2247)
  t324 = extract<47:40>(v2247)
  t325 = extract<39:32>(v2247)
  t326 = extract<31:24>(v2247)
  t327 = extract<23:16>(v2247)
  t328 = extract<15:8>(v2247)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2807)
  t351 = extract<55:48>(v2807)
  t352 = extract<47:40>(v2807)
  t353 = extract<39:32>(v2807)
  t354 = extract<31:24>(v2807)
  t355 = extract<23:16>(v2807)
  t356 = extract<15:8>(v2807)
  t357 = extract<63:56>(v2833)
  t358 = extract<55:48>(v2833)
  t359 = extract<47:40>(v2833)
  t360 = extract<39:32>(v2833)
  t361 = extract<31:24>(v2833)
  t362 = extract<23:16>(v2833)
  t363 = extract<15:8>(v2833)
  t364 = extract<63:56>(v2846)
  t365 = extract<55:48>(v2846)
  t366 = extract<47:40>(v2846)
  t367 = extract<39:32>(v2846)
  t368 = extract<31:24>(v2846)
  t369 = extract<23:16>(v2846)
  t370 = extract<15:8>(v2846)
  t371 = extract<63:56>(v2859)
  t372 = extract<55:48>(v2859)
  t373 = extract<47:40>(v2859)
  t374 = extract<39:32>(v2859)
  t375 = extract<31:24>(v2859)
  t376 = extract<23:16>(v2859)
  t377 = extract<15:8>(v2859)
  t378 = extract<31:0>((0x8 + v2805))
  t379 = (v2872 & 0x7fffffff)
  t380 = extract<63:56>(v2805)
  t381 = extract<55:48>(v2805)
  t382 = extract<47:40>(v2805)
  t383 = extract<39:32>(v2805)
  t384 = extract<31:24>(v2805)
  t385 = extract<23:16>(v2805)
  t386 = extract<15:8>(v2805)
  t387 = (v2875 - 0x8)
  t388 = (extract<31:0>(v2898) + extract<31:0>(v2920))
  t389 = (v2922 & 0x7fffffff)
  t390 = ((((v2914 == 1) ? 0x1 : 0x0) & ((v2961 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2949))
  t391 = zext<?>(v2980)
  t392 = extract<63:56>(v3063)
  t393 = extract<55:48>(v3063)
  t394 = extract<47:40>(v3063)
  t395 = extract<39:32>(v3063)
  t396 = extract<31:24>(v3063)
  t397 = extract<23:16>(v3063)
  t398 = extract<15:8>(v3063)
  t399 = extract<63:56>(v3089)
  t400 = extract<55:48>(v3089)
  t401 = extract<47:40>(v3089)
  t402 = extract<39:32>(v3089)
  t403 = extract<31:24>(v3089)
  t404 = extract<23:16>(v3089)
  t405 = extract<15:8>(v3089)
  t406 = zext<?>(v2640)
  t407 = extract<63:56>(v3142)
  t408 = extract<55:48>(v3142)
  t409 = extract<47:40>(v3142)
  t410 = extract<39:32>(v3142)
  t411 = extract<31:24>(v3141)
  t412 = extract<23:16>(v3141)
  t413 = extract<15:8>(v3141)
  t414 = extract<63:56>(v3337)
  t415 = extract<55:48>(v3337)
  t416 = extract<47:40>(v3337)
  t417 = extract<39:32>(v3337)
  t418 = extract<31:24>(v3337)
  t419 = extract<23:16>(v3337)
  t420 = extract<15:8>(v3337)
  t421 = (v5307 - v5314)
  t422 = (v5397 - v5404)
  t423 = ((v5419 == 1) ? 0x1 : 0x0)
  t424 = extract<31:0>(v5421)
  t425 = (v5481 - v5488)
  t426 = ((v5503 == 1) ? 0x1 : 0x0)
  t427 = extract<31:0>(v5505)
  t428 = (v5618 - v5625)
  t429 = (v5692 - v5699)
  t430 = ((v5707 == 0) ? 0x1 : 0x0)
  t431 = extract<31:0>(v5709)
  t432 = (v5766 - v5783)
  t433 = ((v5791 == 0) ? 0x1 : 0x0)
  t434 = extract<63:56>(v5848)
  t435 = extract<55:48>(v5848)
  t436 = extract<47:40>(v5848)
  t437 = extract<39:32>(v5848)
  t438 = extract<31:24>(v5848)
  t439 = extract<23:16>(v5848)
  t440 = extract<15:8>(v5848)
  t441 = extract<63:56>(v6122)
  t442 = extract<55:48>(v6122)
  t443 = extract<47:40>(v6122)
  t444 = extract<39:32>(v6122)
  t445 = extract<31:24>(v6122)
  t446 = extract<23:16>(v6122)
  t447 = extract<15:8>(v6122)
  t448 = ((v6127 == 1) ? 0x1 : 0x0)
  t449 = extract<63:56>(v6206)
  t450 = extract<55:48>(v6206)
  t451 = extract<47:40>(v6206)
  t452 = extract<39:32>(v6206)
  t453 = extract<31:24>(v6206)
  t454 = extract<23:16>(v6206)
  t455 = extract<15:8>(v6206)
  t456 = ((v6211 == 1) ? 0x1 : 0x0)
  t457 = extract<63:56>(v6292)
  t458 = extract<55:48>(v6292)
  t459 = extract<47:40>(v6292)
  t460 = extract<39:32>(v6292)
  t461 = extract<31:24>(v6292)
  t462 = extract<23:16>(v6292)
  t463 = extract<15:8>(v6292)
  t464 = ((v6297 == 1) ? 0x1 : 0x0)
  t465 = extract<63:56>(v6367)
  t466 = extract<55:48>(v6367)
  t467 = extract<47:40>(v6367)
  t468 = extract<39:32>(v6367)
  t469 = extract<31:24>(v6367)
  t470 = extract<23:16>(v6367)
  t471 = extract<15:8>(v6367)
  t472 = extract<31:0>(v6224)
  t473 = ((((v6211 == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) & ((v6297 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v6534)
  t475 = (v6606 - v6613)
  t476 = ((v6621 == 1) ? 0x1 : 0x0)
  t477 = (v6678 - v6685)
  t478 = ((v6693 == 1) ? 0x1 : 0x0)
  t479 = (v6790 - v6797)
  t480 = ((((v6693 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) & ((v6805 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v6970)
  t482 = extract<63:56>(v7411)
  t483 = extract<55:48>(v7411)
  t484 = extract<47:40>(v7411)
  t485 = extract<39:32>(v7411)
  t486 = extract<31:24>(v7411)
  t487 = extract<23:16>(v7411)
  t488 = extract<15:8>(v7411)
  t489 = ((((v7446 == 0) ? 0x1 : 0x0) | 0x1) & 0x19)
  t490 = zext<?>(v7514)
  t491 = extract<63:56>(v7516)
  t492 = extract<55:48>(v7516)
  t493 = extract<47:40>(v7516)
  t494 = extract<39:32>(v7516)
  t495 = extract<31:24>(v7515)
  t496 = extract<23:16>(v7515)
  t497 = extract<15:8>(v7515)
  t498 = extract<63:56>(v7552)
  t499 = extract<55:48>(v7552)
  t500 = extract<47:40>(v7552)
  t501 = extract<39:32>(v7552)
  t502 = extract<31:24>(v7552)
  t503 = extract<23:16>(v7552)
  t504 = extract<15:8>(v7552)
  t505 = extract<63:56>(v7584)
  t506 = extract<55:48>(v7584)
  t507 = extract<47:40>(v7584)
  t508 = extract<39:32>(v7584)
  t509 = extract<31:24>(v7584)
  t510 = extract<23:16>(v7584)
  t511 = extract<15:8>(v7584)
  t512 = ((((v5791 == 0) ? 0x1 : 0x0) | ((v5707 == 0) ? 0x1 : 0x0)) | ((v5633 == 0) ? 0x1 : 0x0))
  t513 = zext<?>(v7981)
  t514 = extract<31:0>(v8036)
  t515 = ((((v6127 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6211 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v8062)
  t517 = ((((v6805 == 1) ? 0x1 : 0x0) & ((v6621 == 1) ? 0x1 : 0x0)) & ((v6693 == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v8093)
  t519 = extract<63:56>(v8141)
  t520 = extract<55:48>(v8141)
  t521 = extract<47:40>(v8141)
  t522 = extract<39:32>(v8141)
  t523 = extract<31:24>(v8141)
  t524 = extract<23:16>(v8141)
  t525 = extract<15:8>(v8141)
  t526 = concat(v7523, v7524, v7525, v7526)
  t527 = extract<63:56>(v8432)
  t528 = extract<55:48>(v8432)
  t529 = extract<47:40>(v8432)
  t530 = extract<39:32>(v8432)
  t531 = extract<31:24>(v8432)
  t532 = extract<23:16>(v8432)
  t533 = extract<15:8>(v8432)
  t534 = extract<63:56>(v8424)
  t535 = extract<55:48>(v8424)
  t536 = extract<47:40>(v8424)
  t537 = extract<39:32>(v8424)
  t538 = extract<31:24>(v8424)
  t539 = extract<23:16>(v8424)
  t540 = extract<15:8>(v8424)
  t541 = concat(v8441, v8442, v8443, v8444, v8445, v8446, v8447, v8448, v8452, v8453, v8454, v8455, v8456, v8457, v8458, v8459)
  t542 = extract<63:56>(v8943)
  t543 = extract<55:48>(v8943)
  t544 = extract<47:40>(v8943)
  t545 = extract<39:32>(v8943)
  t546 = extract<31:24>(v8943)
  t547 = extract<23:16>(v8943)
  t548 = extract<15:8>(v8943)
  t549 = extract<63:56>(v8947)
  t550 = extract<55:48>(v8947)
  t551 = extract<47:40>(v8947)
  t552 = extract<39:32>(v8947)
  t553 = extract<31:24>(v8947)
  t554 = extract<23:16>(v8947)
  t555 = extract<15:8>(v8947)
  t556 = extract<63:56>(v8967)
  t557 = extract<55:48>(v8967)
  t558 = extract<47:40>(v8967)
  t559 = extract<39:32>(v8967)
  t560 = extract<31:24>(v8967)
  t561 = extract<23:16>(v8967)
  t562 = extract<15:8>(v8967)
  t563 = extract<63:56>(v8963)
  t564 = extract<55:48>(v8963)
  t565 = extract<47:40>(v8963)
  t566 = extract<39:32>(v8963)
  t567 = extract<31:24>(v8963)
  t568 = extract<23:16>(v8963)
  t569 = extract<15:8>(v8963)
  t570 = extract<63:56>(v8921)
  t571 = extract<55:48>(v8921)
  t572 = extract<47:40>(v8921)
  t573 = extract<39:32>(v8921)
  t574 = extract<31:24>(v8921)
  t575 = extract<23:16>(v8921)
  t576 = extract<15:8>(v8921)
  t577 = extract<63:56>(v8977)
  t578 = extract<55:48>(v8977)
  t579 = extract<47:40>(v8977)
  t580 = extract<39:32>(v8977)
  t581 = extract<31:24>(v8977)
  t582 = extract<23:16>(v8977)
  t583 = extract<15:8>(v8977)
  t584 = extract<63:56>(v8955)
  t585 = extract<55:48>(v8955)
  t586 = extract<47:40>(v8955)
  t587 = extract<39:32>(v8955)
  t588 = extract<31:24>(v8955)
  t589 = extract<23:16>(v8955)
  t590 = extract<15:8>(v8955)
  t591 = extract<63:56>(v9106)
  t592 = extract<55:48>(v9106)
  t593 = extract<47:40>(v9106)
  t594 = extract<39:32>(v9106)
  t595 = extract<31:24>(v9106)
  t596 = extract<23:16>(v9106)
  t597 = extract<15:8>(v9106)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815518ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bdf36a: mov rbp, rsp
    rbp = v2770;

    // 0x180bdf374: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180bdf37f: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180bdf384: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bdf38d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180bdf399: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180bdf3a2: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180bdf3b1: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180bdf3bd: lea eax, [rdx + 8]
    rax = t1;

    // 0x180bdf3c0: and eax, 0x7fffffff
    rax = t2;

    // 0x180bdf3c5: mov rcx, rdx
    rcx = v2805;

    // 0x180bdf3c8: mov rdi, rdx
    rdi = v2805;

    // 0x180bdf3d2: shr rcx, 0x1f
    rcx = t3;

    // 0x180bdf3db: setb dl
    rdx = t4;

    // 0x180bdf3de: add ecx, edx
    rcx = t5;

    // 0x180bdf3e0: mov rsi, rcx
    rsi = v2923;

    // 0x180bdf3e3: shl rsi, 0x1f
    rsi = t6;

    // 0x180bdf3e7: or rax, rsi
    rax = t7;

    // 0x180bdf3ea: mov rsi, rdi
    rsi = v2885;

    // 0x180bdf3ed: shr rsi, 0x3e
    rsi = t8;

    // 0x180bdf3f7: sete cl
    rcx = t9;

    // 0x180bdf3fa: and dl, cl
    rdx = t10;

    // 0x180bdf3fc: add dl, sil
    rdx = t11;

    // 0x180bdf3ff: movzx edx, dl
    rdx = t12;

    // 0x180bdf402: shl rdx, 0x3e
    rdx = t13;

    // 0x180bdf410: and rcx, rax
    rcx = t14;

    // 0x180bdf413: or rcx, rdx
    rcx = t15;

    // 0x180bdf416: mov rdx, r12
    rdx = v2673;

    // 0x180bdf420: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180bdf442: mov rax, rdi
    rax = v3041;

    // 0x180bdf445: mov r9, rdi
    r9 = v3041;

    // 0x180bdf448: sub rax, rcx
    rax = t16;

    // 0x180bdf44f: mov r11, rsi
    r11 = v3039;

    // 0x180bdf452: mov r10, qword ptr [rdx + 0xc0]
    r10 = v2398;

    // 0x180bdf459: mov rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x180bdf475: mov rsi, qword ptr [rdx + 0x138]
    rsi = v2053;

    // 0x180bdf499: mov rdi, qword ptr [rdx + 0x170]
    rdi = v2411;

    // 0x180bdf4a7: movzx esi, byte ptr [rdx + 0x178]
    rsi = t17;

    // 0x180bdf4d1: mov r8, qword ptr [rdx + 0x120]
    r8 = v2058;

    // 0x180bdf4f0: mov rax, r9
    rax = v3045;

    // 0x180bdf4f3: mov r14, r9
    r14 = v3045;

    // 0x180bdf511: mov r9, r11
    r9 = v3059;

    // 0x180bdf51e: mov rsi, r10
    rsi = v3061;

    // 0x180bdf528: add rdi, rdx
    rdi = v3263;

    // 0x180bdf542: mov rcx, rsi
    rcx = v3271;

    // 0x180bdf54c: mov rdx, rcx
    rdx = v3309;

    // 0x180bdf55f: xor r8, rbx
    r8 = t18;

    // 0x180bdf57a: mov rdx, rax
    rdx = v3364;

    // 0x180bdf5d4: imul r11, rdi
    r11 = v3329;

    // 0x180bdf5f8: mov r15, rax
    r15 = v3490;

    // 0x180bdf608: mov rbx, rcx
    rbx = v3309;

    // 0x180bdf61b: imul r14, rdi
    r14 = v3521;

    // 0x180bdf63f: mov r13, rbx
    r13 = v3551;

    // 0x180bdf69a: mov r11, rcx
    r11 = v3309;

    // 0x180bdf6ad: imul rbx, rdi
    rbx = v3674;

    // 0x180bdf6b1: mov rsi, rdx
    rsi = v3368;

    // 0x180bdf6d5: mov r11, rcx
    r11 = v3309;

    // 0x180bdf6e8: imul rbx, rdi
    rbx = v3738;

    // 0x180bdf70f: mov r11, rcx
    r11 = v3309;

    // 0x180bdf722: imul rbx, rdi
    rbx = v3808;

    // 0x180bdf74e: mov r11, rcx
    r11 = v3309;

    // 0x180bdf761: imul rbx, rdi
    rbx = v3881;

    // 0x180bdf788: mov r11, rcx
    r11 = v3309;

    // 0x180bdf79b: imul rbx, rdi
    rbx = v3951;

    // 0x180bdf7b3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3089;

    // 0x180bdf7be: sub r11, rax
    r11 = t19;

    // 0x180bdf7c1: mov rbx, rdx
    rbx = v3368;

    // 0x180bdf7c7: mov r10, r9
    r10 = v3250;

    // 0x180bdf7de: sub r14, r10
    r14 = v4029;

    // 0x180bdf7f2: add r9, r10
    r9 = v4016;

    // 0x180bdf7f5: lea r10, [r9 + rbp]
    r10 = v2782;

    // 0x180bdf815: mov r15, r13
    r15 = v3568;

    // 0x180bdf878: add r13, rax
    r13 = v4150;

    // 0x180bdf87b: adc r15, rdx
    r15 = v4171;

    // 0x180bdf89f: mov r9, rcx
    r9 = v3309;

    // 0x180bdf8b2: imul r10, rdi
    r10 = v4252;

    // 0x180bdf908: imul rax, rdi
    rax = v4342;

    // 0x180bdf923: add rax, r11
    rax = t20;

    // 0x180bdf930: add rcx, rax
    rcx = t21;

    // 0x180bdf943: mov r15, qword ptr [rbp - 0x90]
    r15 = v3059;

    // 0x180bdf94e: sub rax, rcx
    rax = v4417;

    // 0x180bdf962: add r14, rcx
    r14 = v4427;

    // 0x180bdf972: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3089;

    // 0x180bdf976: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3061;

    // 0x180bdf97d: sub rcx, rdx
    rcx = t22;

    // 0x180bdf980: add rcx, rax
    rcx = t23;

    // 0x180bdf990: sub rcx, rax
    rcx = t24;

    // 0x180bdf99d: add rsi, rcx
    rsi = t25;

    // 0x180bdf9a4: add rsi, rax
    rsi = v4492;

    // 0x180bdf9e0: mov rax, qword ptr [rbp - 0x48]
    rax = v3209;

    // 0x180bdf9e7: sub rax, rcx
    rax = v4587;

    // 0x180bdf9ea: mov r9, rax
    r9 = v4595;

    // 0x180bdf9fd: add rsi, rcx
    rsi = v4615;

    // 0x180bdfa00: mov r9, qword ptr [rbp - 0x28]
    r9 = v3387;

    // 0x180bdfa08: add rsi, rax
    rsi = v4623;

    // 0x180bdfa1f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3421;

    // 0x180bdfa26: sub rcx, rdx
    rcx = v4658;

    // 0x180bdfa3a: sub r10, rdx
    r10 = v4302;

    // 0x180bdfa3d: sub r10, rax
    r10 = v4689;

    // 0x180bdfa40: add rax, rdx
    rax = v4665;

    // 0x180bdfa51: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3183;

    // 0x180bdfa58: mov rsi, rdi
    rsi = v4719;

    // 0x180bdfa5b: xor rsi, rdx
    rsi = v4717;

    // 0x180bdfa62: mov rcx, rsi
    rcx = v4730;

    // 0x180bdfa69: mov r8, rsi
    r8 = v4730;

    // 0x180bdfa73: add r10, rax
    r10 = v4705;

    // 0x180bdfa81: mov r10, r8
    r10 = v4785;

    // 0x180bdfa8e: mov rsi, rdi
    rsi = v4719;

    // 0x180bdfa91: mov r11, rdi
    r11 = v4719;

    // 0x180bdfa94: xor rsi, rdx
    rsi = v4791;

    // 0x180bdfa9b: mov rcx, rsi
    rcx = v4804;

    // 0x180bdfaa2: mov rax, rsi
    rax = v4804;

    // 0x180bdfab9: mov r8, r11
    r8 = v4795;

    // 0x180bdfabc: xor r8, rdi
    r8 = v4840;

    // 0x180bdfac3: mov rcx, r8
    rcx = v4851;

    // 0x180bdfaca: mov rsi, r8
    rsi = v4851;

    // 0x180bdfaec: mov rdi, r11
    rdi = v4795;

    // 0x180bdfaef: xor rdi, rdx
    rdi = v4902;

    // 0x180bdfaf6: mov rcx, rdi
    rcx = v4913;

    // 0x180bdfafd: mov r8, rdi
    r8 = v4913;

    // 0x180bdfb2b: lea rdx, [r14 + rbp]
    rdx = v2782;

    // 0x180bdfb6f: mov r8, r11
    r8 = v4795;

    // 0x180bdfb72: xor r8, rdi
    r8 = v5066;

    // 0x180bdfb79: mov rcx, r8
    rcx = v5077;

    // 0x180bdfb80: mov r9, r8
    r9 = v5077;

    // 0x180bdfba6: mov r10, rcx
    r10 = v5141;

    // 0x180bdfbb3: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3142;

    // 0x180bdfbba: mov r8, r9
    r8 = v5147;

    // 0x180bdfbbd: xor r8, rdi
    r8 = t26;

    // 0x180bdfbc0: imul r8, rdi
    r8 = t27;

    // 0x180bdfbc4: mov rcx, r8
    rcx = v5158;

    // 0x180bdfbc7: shr rcx, 0x3c
    rcx = t28;

    // 0x180bdfbcb: mov rax, r8
    rax = v5158;

    // 0x180bdfbce: shr rax, 0x20
    rax = t29;

    // 0x180bdfbd2: shr rax, cl
    rax = t30;

    // 0x180bdfbdf: xor rax, r8
    rax = t31;

    // 0x180bdfbe2: imul rax, rdi
    rax = t32;

    // 0x180bdfbf0: mov rdi, r9
    rdi = v5147;

    // 0x180bdfbf3: xor rdi, rsi
    rdi = t33;

    // 0x180bdfbf6: imul rdi, rsi
    rdi = t34;

    // 0x180bdfbfa: mov rcx, rdi
    rcx = v5227;

    // 0x180bdfbfd: shr rcx, 0x3c
    rcx = t35;

    // 0x180bdfc01: mov r11, rdi
    r11 = v5227;

    // 0x180bdfc04: shr r11, 0x20
    r11 = t36;

    // 0x180bdfc08: shr r11, cl
    r11 = t37;

    // 0x180bdfc0b: xor r11, rdi
    r11 = t38;

    // 0x180bdfc0e: imul r11, rsi
    r11 = t39;

    // 0x180bdfc19: mov r13, r12
    r13 = v3020;

    // 0x180bdfc30: sub rsi, rdx
    rsi = v5293;

    // 0x180bdfc37: xor rax, r11
    rax = t40;

    // 0x180bdfc49: sete dil
    rdi = t41;

    // 0x180bdfc5b: mov r10, r9
    r10 = v5147;

    // 0x180bdfc5e: mov rdi, r9
    rdi = v5147;

    // 0x180bdfc61: xor rdi, rax
    rdi = t42;

    // 0x180bdfc64: imul rdi, rax
    rdi = t43;

    // 0x180bdfc68: mov rcx, rdi
    rcx = v5357;

    // 0x180bdfc6b: shr rcx, 0x3c
    rcx = t44;

    // 0x180bdfc6f: mov r8, rdi
    r8 = v5357;

    // 0x180bdfc72: shr r8, 0x20
    r8 = t45;

    // 0x180bdfc76: shr r8, cl
    r8 = t46;

    // 0x180bdfc79: xor r8, rdi
    r8 = t47;

    // 0x180bdfc7c: imul r8, rax
    r8 = t48;

    // 0x180bdfc80: xor r8, r11
    r8 = t49;

    // 0x180bdfc92: sete cl
    rcx = t50;

    // 0x180bdfca2: mov rdi, r9
    rdi = v5147;

    // 0x180bdfca5: xor rdi, rax
    rdi = t51;

    // 0x180bdfca8: imul rdi, rax
    rdi = t52;

    // 0x180bdfcac: mov rcx, rdi
    rcx = v5441;

    // 0x180bdfcaf: shr rcx, 0x3c
    rcx = t53;

    // 0x180bdfcb3: mov r8, rdi
    r8 = v5441;

    // 0x180bdfcb6: shr r8, 0x20
    r8 = t54;

    // 0x180bdfcba: shr r8, cl
    r8 = t55;

    // 0x180bdfcbd: xor r8, rdi
    r8 = t56;

    // 0x180bdfcc0: imul r8, rax
    r8 = t57;

    // 0x180bdfcc4: xor r8, r11
    r8 = t58;

    // 0x180bdfcd6: sete cl
    rcx = t59;

    // 0x180bdfce6: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2805;

    // 0x180bdfced: mov rbx, r12
    rbx = v5516;

    // 0x180bdfcf0: xor rbx, r9
    rbx = t60;

    // 0x180bdfcf3: imul rbx, r9
    rbx = t61;

    // 0x180bdfcf7: mov rcx, rbx
    rcx = v5527;

    // 0x180bdfcfa: shr rcx, 0x3c
    rcx = t62;

    // 0x180bdfcfe: mov rdi, rbx
    rdi = v5527;

    // 0x180bdfd01: shr rdi, 0x20
    rdi = t63;

    // 0x180bdfd05: shr rdi, cl
    rdi = t64;

    // 0x180bdfd12: mov r14, r12
    r14 = v5516;

    // 0x180bdfd15: xor r14, r8
    r14 = t65;

    // 0x180bdfd18: imul r14, r8
    r14 = t66;

    // 0x180bdfd1c: mov rcx, r14
    rcx = v5567;

    // 0x180bdfd1f: shr rcx, 0x3c
    rcx = t67;

    // 0x180bdfd23: mov rax, r14
    rax = v5567;

    // 0x180bdfd26: shr rax, 0x20
    rax = t68;

    // 0x180bdfd2a: shr rax, cl
    rax = t69;

    // 0x180bdfd2d: xor rdi, rbx
    rdi = t70;

    // 0x180bdfd30: imul rdi, r9
    rdi = t71;

    // 0x180bdfd34: xor rax, r14
    rax = t72;

    // 0x180bdfd37: imul rax, r8
    rax = t73;

    // 0x180bdfd3b: xor rdi, rax
    rdi = t74;

    // 0x180bdfd4b: setne bl
    rbx = t75;

    // 0x180bdfd5b: mov r8, r12
    r8 = v5516;

    // 0x180bdfd5e: xor r8, rdi
    r8 = t76;

    // 0x180bdfd61: imul r8, rdi
    r8 = t77;

    // 0x180bdfd65: mov rcx, r8
    rcx = v5652;

    // 0x180bdfd68: shr rcx, 0x3c
    rcx = t78;

    // 0x180bdfd6c: mov r9, r8
    r9 = v5652;

    // 0x180bdfd6f: shr r9, 0x20
    r9 = t79;

    // 0x180bdfd73: shr r9, cl
    r9 = t80;

    // 0x180bdfd76: xor r9, r8
    r9 = t81;

    // 0x180bdfd79: imul r9, rdi
    r9 = t82;

    // 0x180bdfd7d: xor r9, rax
    r9 = t83;

    // 0x180bdfd8d: setne r14b
    r14 = t84;

    // 0x180bdfd9f: mov r8, r12
    r8 = v5516;

    // 0x180bdfda2: xor r8, rdi
    r8 = t85;

    // 0x180bdfda5: imul r8, rdi
    r8 = t86;

    // 0x180bdfda9: mov rcx, r8
    rcx = v5726;

    // 0x180bdfdac: shr rcx, 0x3c
    rcx = t87;

    // 0x180bdfdb0: mov r9, r8
    r9 = v5726;

    // 0x180bdfdb3: shr r9, 0x20
    r9 = t88;

    // 0x180bdfdb7: shr r9, cl
    r9 = t89;

    // 0x180bdfdba: xor r9, r8
    r9 = t90;

    // 0x180bdfdbd: imul r9, rdi
    r9 = t91;

    // 0x180bdfdc1: xor r9, rax
    r9 = t92;

    // 0x180bdfdc4: mov eax, r14d
    rax = t93;

    // 0x180bdfdc7: or al, bl
    rax = t94;

    // 0x180bdfdd6: setne bl
    rbx = t95;

    // 0x180bdfde6: xor r10, rdi
    r10 = t96;

    // 0x180bdfde9: imul r10, rdi
    r10 = t97;

    // 0x180bdfded: mov rcx, r10
    rcx = v5808;

    // 0x180bdfdf0: shr rcx, 0x3c
    rcx = t98;

    // 0x180bdfdf4: mov r9, r10
    r9 = v5808;

    // 0x180bdfdf7: shr r9, 0x20
    r9 = t99;

    // 0x180bdfdfb: shr r9, cl
    r9 = t100;

    // 0x180bdfdfe: xor r9, r10
    r9 = t101;

    // 0x180bdfe01: imul r9, rdi
    r9 = t102;

    // 0x180bdfe05: xor r9, r11
    r9 = t103;

    // 0x180bdfe0f: add rsi, rdx
    rsi = v5267;

    // 0x180bdfe12: mov rcx, r9
    rcx = v5848;

    // 0x180bdfe15: sub rcx, rsi
    rcx = v5874;

    // 0x180bdfe22: add r14, rcx
    r14 = t104;

    // 0x180bdfe25: or al, bl
    rax = t105;

    // 0x180bdfe38: mov rdi, rax
    rdi = v5926;

    // 0x180bdfe49: mov r12, qword ptr [rbp - 0x18]
    r12 = v2833;

    // 0x180bdfe4d: mov rdx, r12
    rdx = v5948;

    // 0x180bdfe50: xor rdx, rax
    rdx = t106;

    // 0x180bdfe53: imul rdx, rax
    rdx = t107;

    // 0x180bdfe57: mov rcx, rdx
    rcx = v5959;

    // 0x180bdfe5a: shr rcx, 0x3c
    rcx = t108;

    // 0x180bdfe5e: mov r15, rdx
    r15 = v5959;

    // 0x180bdfe61: shr r15, 0x20
    r15 = t109;

    // 0x180bdfe65: shr r15, cl
    r15 = t110;

    // 0x180bdfe6c: add r14, rsi
    r14 = v5866;

    // 0x180bdfe6f: xor r15, rdx
    r15 = t111;

    // 0x180bdfe72: imul r15, rax
    r15 = t112;

    // 0x180bdfe80: mov rdx, r12
    rdx = v5948;

    // 0x180bdfe83: xor rdx, rax
    rdx = t113;

    // 0x180bdfe86: imul rdx, rax
    rdx = t114;

    // 0x180bdfe8a: mov rcx, rdx
    rcx = v6022;

    // 0x180bdfe8d: shr rcx, 0x3c
    rcx = t115;

    // 0x180bdfe91: mov rsi, rdx
    rsi = v6022;

    // 0x180bdfe94: shr rsi, 0x20
    rsi = t116;

    // 0x180bdfe98: shr rsi, cl
    rsi = t117;

    // 0x180bdfe9b: xor rsi, rdx
    rsi = t118;

    // 0x180bdfe9e: imul rsi, rax
    rsi = t119;

    // 0x180bdfea2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3417;

    // 0x180bdfeac: mov r10, r13
    r10 = v5273;

    // 0x180bdfec0: sub r13, r14
    r13 = v6086;

    // 0x180bdfece: xor rsi, r15
    rsi = t120;

    // 0x180bdfedb: xor rax, rsi
    rax = t121;

    // 0x180bdfef3: mov rdx, r12
    rdx = v5948;

    // 0x180bdfef6: mov rdi, r12
    rdi = v5948;

    // 0x180bdfef9: xor rdx, rax
    rdx = t122;

    // 0x180bdfefc: imul rdx, rax
    rdx = t123;

    // 0x180bdff00: mov rcx, rdx
    rcx = v6157;

    // 0x180bdff03: shr rcx, 0x3c
    rcx = t124;

    // 0x180bdff07: mov rsi, rdx
    rsi = v6157;

    // 0x180bdff0a: shr rsi, 0x20
    rsi = t125;

    // 0x180bdff0e: shr rsi, cl
    rsi = t126;

    // 0x180bdff11: xor rsi, rdx
    rsi = t127;

    // 0x180bdff14: imul rsi, rax
    rsi = t128;

    // 0x180bdff18: xor rsi, r15
    rsi = t129;

    // 0x180bdff25: xor rax, rsi
    rax = t130;

    // 0x180bdff2f: sete r12b
    r12 = t131;

    // 0x180bdff41: mov rdx, rdi
    rdx = v6148;

    // 0x180bdff44: mov r9, rdi
    r9 = v6148;

    // 0x180bdff47: xor rdx, rax
    rdx = t132;

    // 0x180bdff4a: imul rdx, rax
    rdx = t133;

    // 0x180bdff4e: mov rcx, rdx
    rcx = v6243;

    // 0x180bdff51: shr rcx, 0x3c
    rcx = t134;

    // 0x180bdff55: mov rsi, rdx
    rsi = v6243;

    // 0x180bdff58: shr rsi, 0x20
    rsi = t135;

    // 0x180bdff5c: shr rsi, cl
    rsi = t136;

    // 0x180bdff5f: xor rsi, rdx
    rsi = t137;

    // 0x180bdff62: imul rsi, rax
    rsi = t138;

    // 0x180bdff66: xor rsi, r15
    rsi = t139;

    // 0x180bdff73: xor rax, rsi
    rax = t140;

    // 0x180bdff7d: sete dil
    rdi = t141;

    // 0x180bdff8f: mov rdx, r9
    rdx = v6234;

    // 0x180bdff92: xor rdx, rax
    rdx = t142;

    // 0x180bdff95: imul rdx, rax
    rdx = t143;

    // 0x180bdff99: mov rcx, rdx
    rcx = v6327;

    // 0x180bdff9c: shr rcx, 0x3c
    rcx = t144;

    // 0x180bdffa0: mov rsi, rdx
    rsi = v6327;

    // 0x180bdffa3: shr rsi, 0x20
    rsi = t145;

    // 0x180bdffa7: shr rsi, cl
    rsi = t146;

    // 0x180bdffaa: xor rsi, rdx
    rsi = t147;

    // 0x180bdffad: imul rsi, rax
    rsi = t148;

    // 0x180bdffb1: xor rsi, r15
    rsi = t149;

    // 0x180bdffbb: mov rax, rsi
    rax = v6367;

    // 0x180bdffbe: sub rax, r14
    rax = v6385;

    // 0x180bdffc1: sub rax, r13
    rax = v6387;

    // 0x180bdffce: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2859;

    // 0x180bdffd2: mov rsi, rbx
    rsi = v6405;

    // 0x180bdffd5: xor rsi, rdx
    rsi = t150;

    // 0x180bdffd8: imul rsi, rdx
    rsi = t151;

    // 0x180bdffdc: mov rcx, rsi
    rcx = v6416;

    // 0x180bdffdf: shr rcx, 0x3c
    rcx = t152;

    // 0x180bdffe3: mov r15, rsi
    r15 = v6416;

    // 0x180bdffe6: shr r15, 0x20
    r15 = t153;

    // 0x180bdffea: shr r15, cl
    r15 = t154;

    // 0x180bdfff7: add r9, rax
    r9 = t155;

    // 0x180bdfffa: xor r15, rsi
    r15 = t156;

    // 0x180bdfffd: imul r15, rdx
    r15 = t157;

    // 0x180be000b: mov rsi, rbx
    rsi = v6405;

    // 0x180be000e: xor rsi, rax
    rsi = t158;

    // 0x180be0011: imul rsi, rax
    rsi = t159;

    // 0x180be0015: mov rcx, rsi
    rcx = v6477;

    // 0x180be0018: shr rcx, 0x3c
    rcx = t160;

    // 0x180be001c: mov rdx, rsi
    rdx = v6477;

    // 0x180be001f: shr rdx, 0x20
    rdx = t161;

    // 0x180be0023: shr rdx, cl
    rdx = t162;

    // 0x180be0026: xor rdx, rsi
    rdx = t163;

    // 0x180be0029: imul rdx, rax
    rdx = t164;

    // 0x180be002d: mov ecx, r12d
    rcx = t165;

    // 0x180be0030: and cl, byte ptr [rbp - 3]
    rcx = t166;

    // 0x180be0033: and cl, dil
    rcx = t167;

    // 0x180be0036: movzx eax, cl
    rax = t168;

    // 0x180be0051: add rsi, r14
    rsi = v5992;

    // 0x180be005e: sub rdi, rsi
    rdi = v6579;

    // 0x180be006f: xor r15, rdx
    r15 = t169;

    // 0x180be008d: mov rax, rbx
    rax = v6405;

    // 0x180be0090: xor rax, r8
    rax = t170;

    // 0x180be0093: imul rax, r8
    rax = t171;

    // 0x180be0097: mov rcx, rax
    rcx = v6638;

    // 0x180be009a: shr rcx, 0x3c
    rcx = t172;

    // 0x180be009e: mov r15, rax
    r15 = v6638;

    // 0x180be00a1: shr r15, 0x20
    r15 = t173;

    // 0x180be00a5: shr r15, cl
    r15 = t174;

    // 0x180be00a8: xor r15, rax
    r15 = t175;

    // 0x180be00ab: imul r15, r8
    r15 = t176;

    // 0x180be00af: xor r15, rdx
    r15 = t177;

    // 0x180be00cd: mov r8, rbx
    r8 = v6405;

    // 0x180be00d0: xor r8, rax
    r8 = t178;

    // 0x180be00d3: imul r8, rax
    r8 = t179;

    // 0x180be00d7: mov rcx, r8
    rcx = v6710;

    // 0x180be00da: shr rcx, 0x3c
    rcx = t180;

    // 0x180be00de: mov r15, r8
    r15 = v6710;

    // 0x180be00e1: shr r15, 0x20
    r15 = t181;

    // 0x180be00e5: shr r15, cl
    r15 = t182;

    // 0x180be00f2: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3498;

    // 0x180be00f9: mov r12, qword ptr [rbp - 0x40]
    r12 = v4362;

    // 0x180be0101: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4980;

    // 0x180be0105: mov r10, qword ptr [rbp - 0x58]
    r10 = v5007;

    // 0x180be010f: xor r15, r8
    r15 = t183;

    // 0x180be0112: imul r15, rax
    r15 = t184;

    // 0x180be0116: xor r15, rdx
    r15 = t185;

    // 0x180be0126: sete r11b
    r11 = t186;

    // 0x180be0138: xor rbx, r10
    rbx = t187;

    // 0x180be013b: imul rbx, r10
    rbx = t188;

    // 0x180be013f: mov rcx, rbx
    rcx = v6822;

    // 0x180be0142: shr rcx, 0x3c
    rcx = t189;

    // 0x180be0146: mov r8, rbx
    r8 = v6822;

    // 0x180be0149: shr r8, 0x20
    r8 = t190;

    // 0x180be014d: shr r8, cl
    r8 = t191;

    // 0x180be015a: mov r15, qword ptr [rbp - 0x68]
    r15 = v4759;

    // 0x180be015e: mov r12, qword ptr [rbp - 0x120]
    r12 = v4637;

    // 0x180be0169: xor r8, rbx
    r8 = t192;

    // 0x180be016c: imul r8, r10
    r8 = t193;

    // 0x180be0170: xor r8, rdx
    r8 = t194;

    // 0x180be0173: sub r8, r14
    r8 = v6879;

    // 0x180be0176: sub r8, r13
    r8 = v6886;

    // 0x180be0179: sub r8, r9
    r8 = v6894;

    // 0x180be017c: sub r8, rdi
    r8 = v6902;

    // 0x180be0189: add rax, r8
    rax = t195;

    // 0x180be018c: add rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x180be0193: add rsi, rdi
    rsi = v6928;

    // 0x180be01a3: mov cl, byte ptr [rbp - 1]
    rcx = t196;

    // 0x180be01a6: and cl, byte ptr [rbp - 2]
    rcx = t197;

    // 0x180be01a9: and cl, r11b
    rcx = t198;

    // 0x180be01ac: movzx r10d, cl
    r10 = t199;

    // 0x180be01bc: add rdx, rax
    rdx = v6946;

    // 0x180be01cd: mov r15, qword ptr [rbp - 0x78]
    r15 = v5273;

    // 0x180be01d4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x180be01d8: sub rcx, rax
    rcx = t200;

    // 0x180be01e5: add rdx, rcx
    rdx = t201;

    // 0x180be01e8: mov r11, qword ptr [rbp - 0x98]
    r11 = v5187;

    // 0x180be01ef: mov rcx, r11
    rcx = v7046;

    // 0x180be0203: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3061;

    // 0x180be0210: sub rsi, rcx
    rsi = v7073;

    // 0x180be0220: sub rdx, rcx
    rdx = v7038;

    // 0x180be0223: add rcx, rax
    rcx = v7019;

    // 0x180be0226: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5275;

    // 0x180be0231: sub rdx, rdi
    rdx = v7099;

    // 0x180be0234: add rcx, rdi
    rcx = v7107;

    // 0x180be0244: or r10, qword ptr [rbp - 0xb0]
    r10 = v6589;

    // 0x180be024f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6096;

    // 0x180be0253: or rcx, qword ptr [rbp - 0xb8]
    rcx = v6538;

    // 0x180be025e: or r10, rcx
    r10 = v7167;

    // 0x180be0261: mov rcx, r10
    rcx = v7185;

    // 0x180be0264: mov r14, qword ptr [rbp - 0x80]
    r14 = v5926;

    // 0x180be0268: or rcx, r14
    rcx = v7194;

    // 0x180be026f: add rax, rdx
    rax = v7139;

    // 0x180be0272: mov r8, qword ptr [rbp - 0x18]
    r8 = v2833;

    // 0x180be0276: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3183;

    // 0x180be027d: sub r8, rsi
    r8 = v7215;

    // 0x180be0280: mov rdx, r11
    rdx = v7046;

    // 0x180be0283: mov r12, r11
    r12 = v7046;

    // 0x180be028a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3337;

    // 0x180be0291: sub rdi, rsi
    rdi = v7235;

    // 0x180be0294: add rsi, rdx
    rsi = v7231;

    // 0x180be0297: sub rdi, rdx
    rdi = v7237;

    // 0x180be029a: sub r8, rdx
    r8 = v7219;

    // 0x180be02a1: add rsi, rdi
    rsi = v7269;

    // 0x180be02a4: sub r8, rdi
    r8 = v7261;

    // 0x180be02ab: add r8, rsi
    r8 = v7273;

    // 0x180be02bf: mov rsi, rbx
    rsi = v7063;

    // 0x180be02c2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2805;

    // 0x180be02c9: sub rsi, r11
    rsi = t202;

    // 0x180be02cc: add rsi, rdx
    rsi = t203;

    // 0x180be02cf: mov r9, qword ptr [rbp - 0x178]
    r9 = v2846;

    // 0x180be02d6: sub r9, r11
    r9 = t204;

    // 0x180be02d9: mov rdx, r12
    rdx = v7229;

    // 0x180be02dc: mov r8, r12
    r8 = v7229;

    // 0x180be02e3: sub rsi, rdx
    rsi = v7333;

    // 0x180be02f0: add rdi, rsi
    rdi = t205;

    // 0x180be02f3: lea rsi, [rdx + r11]
    rsi = v7323;

    // 0x180be02f7: sub r9, rdx
    r9 = v7343;

    // 0x180be02fe: add rsi, rdi
    rsi = v7377;

    // 0x180be0301: sub r9, rdi
    r9 = v7379;

    // 0x180be0308: add r9, rsi
    r9 = v7391;

    // 0x180be030b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6292;

    // 0x180be0312: or rsi, qword ptr [rbp - 0x118]
    rsi = t206;

    // 0x180be0323: or rsi, qword ptr [rbp - 0x110]
    rsi = t207;

    // 0x180be032a: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x180be0331: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6996;

    // 0x180be033e: mov rax, qword ptr [rbp - 0x18]
    rax = v7293;

    // 0x180be034f: setne al
    rax = t208;

    // 0x180be0352: or al, dl
    rax = t209;

    // 0x180be0354: and al, cl
    rax = t210;

    // 0x180be0356: movzx eax, al
    rax = t211;

    // 0x180be035d: or rax, qword ptr [rbp - 0x38]
    rax = v7516;

    // 0x180be036b: imul rcx, rax
    rcx = t212;

    // 0x180be0379: add rdx, rcx
    rdx = t213;

    // 0x180be037c: imul rdx, qword ptr [rbp - 0x50]
    rdx = t214;

    // 0x180be039a: imul rcx, rax
    rcx = t215;

    // 0x180be039e: add rcx, qword ptr [rbp - 0x138]
    rcx = t216;

    // 0x180be03a9: mov rax, qword ptr [rbp - 0x170]
    rax = v3076;

    // 0x180be03b0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3063;

    // 0x180be03b7: sub rcx, rax
    rcx = t217;

    // 0x180be03ba: or r10, r13
    r10 = v7115;

    // 0x180be03bd: or r10, r14
    r10 = v7194;

    // 0x180be03c0: or r10, r8
    r10 = v7353;

    // 0x180be03c7: add r10, rax
    r10 = v7603;

    // 0x180be03d2: mov r11, qword ptr [rbp - 0x90]
    r11 = v3059;

    // 0x180be03dc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3115;

    // 0x180be03e0: mov rsi, rcx
    rsi = v7668;

    // 0x180be03ec: mov r9, qword ptr [rbp - 0x188]
    r9 = v3102;

    // 0x180be03f3: sbb r13, r9
    r13 = v7680;

    // 0x180be03f6: mov r14, qword ptr [rbp - 0x150]
    r14 = v4150;

    // 0x180be03fd: sub r14, rcx
    r14 = v7692;

    // 0x180be0400: mov r15, qword ptr [rbp - 0x148]
    r15 = v4171;

    // 0x180be0407: sbb r15, r9
    r15 = v7702;

    // 0x180be0412: add rcx, r14
    rcx = v7716;

    // 0x180be0426: mov rax, qword ptr [rbp - 0xa0]
    rax = v3142;

    // 0x180be042d: mov rdx, rax
    rdx = v7749;

    // 0x180be0430: xor rdx, rdi
    rdx = t218;

    // 0x180be0433: imul rdx, rdi
    rdx = t219;

    // 0x180be0437: mov rcx, rdx
    rcx = v7760;

    // 0x180be043a: shr rcx, 0x3c
    rcx = t220;

    // 0x180be043e: mov r8, rdx
    r8 = v7760;

    // 0x180be0441: shr r8, 0x20
    r8 = t221;

    // 0x180be0445: shr r8, cl
    r8 = t222;

    // 0x180be0448: xor r8, rdx
    r8 = t223;

    // 0x180be044b: imul r8, rdi
    r8 = t224;

    // 0x180be0459: xor rax, rdi
    rax = t225;

    // 0x180be045c: imul rax, rdi
    rax = t226;

    // 0x180be0460: mov rcx, rax
    rcx = v7809;

    // 0x180be0463: shr rcx, 0x3c
    rcx = t227;

    // 0x180be0467: mov rdx, rax
    rdx = v7809;

    // 0x180be046a: shr rdx, 0x20
    rdx = t228;

    // 0x180be046e: shr rdx, cl
    rdx = t229;

    // 0x180be0471: xor rdx, rax
    rdx = t230;

    // 0x180be0474: imul rdx, rdi
    rdx = t231;

    // 0x180be0478: xor rdx, r8
    rdx = t232;

    // 0x180be0485: xor rax, rdx
    rax = t233;

    // 0x180be0492: imul rcx, rax
    rcx = t234;

    // 0x180be04a0: mul rdx
    rax = t235;
    rdx = t236;

    // 0x180be04ad: add r8, rdx
    r8 = t237;

    // 0x180be04b0: add r8, rcx
    r8 = t238;

    // 0x180be04b3: sub rsi, r14
    rsi = v7672;

    // 0x180be04b6: sbb r13, r15
    r13 = v7684;

    // 0x180be04b9: add rax, rsi
    rax = v7873;

    // 0x180be04bc: adc r13, r8
    r13 = t239;

    // 0x180be04c9: add rax, rcx
    rax = t240;

    // 0x180be04d6: adc rdx, r13
    rdx = t241;

    // 0x180be04d9: mov esi, dword ptr [rbp - 0x30]
    rsi = t242;

    // 0x180be04e2: mov cl, byte ptr [rbp - 6]
    rcx = t243;

    // 0x180be04e5: or cl, byte ptr [rbp - 7]
    rcx = t244;

    // 0x180be04e8: or cl, byte ptr [rbp - 8]
    rcx = t245;

    // 0x180be04eb: movzx ecx, cl
    rcx = t246;

    // 0x180be04f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5331;

    // 0x180be04fe: mov r11, qword ptr [rbp - 0x70]
    r11 = v7720;

    // 0x180be0502: add r11, rax
    r11 = v8005;

    // 0x180be0508: mov cl, byte ptr [rbp - 0x58]
    rcx = t247;

    // 0x180be050b: and cl, byte ptr [rbp - 2]
    rcx = t248;

    // 0x180be050e: and cl, byte ptr [rbp - 1]
    rcx = t249;

    // 0x180be0511: mov edi, ecx
    rdi = t250;

    // 0x180be0513: mov cl, byte ptr [rbp - 3]
    rcx = t251;

    // 0x180be0516: and cl, byte ptr [rbp - 4]
    rcx = t252;

    // 0x180be0519: and cl, byte ptr [rbp - 5]
    rcx = t253;

    // 0x180be051c: movzx esi, cl
    rsi = t254;

    // 0x180be051f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3417;

    // 0x180be052e: mov r13, qword ptr [rbp - 0x28]
    r13 = v3387;

    // 0x180be0535: movzx ecx, dil
    rcx = t255;

    // 0x180be0543: add rax, r14
    rax = v7716;

    // 0x180be0549: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7584;

    // 0x180be055d: sbb rdi, rdx
    rdi = v8162;

    // 0x180be056f: or rdx, rdi
    rdx = v8188;

    // 0x180be0572: add rax, r11
    rax = v8011;

    // 0x180be0588: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3128;

    // 0x180be058f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3421;

    // 0x180be0596: sub rsi, rdx
    rsi = v8237;

    // 0x180be0599: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5275;

    // 0x180be05a0: mov rax, r15
    rax = v8249;

    // 0x180be05a3: mov r9, qword ptr [rbp - 0x80]
    r9 = v5926;

    // 0x180be05a7: or rax, r9
    rax = v8253;

    // 0x180be05aa: mov r14, qword ptr [rbp - 0x98]
    r14 = v5187;

    // 0x180be05b1: or rax, r14
    rax = v8262;

    // 0x180be05b8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3498;

    // 0x180be05bf: sub rdi, rdx
    rdi = v8275;

    // 0x180be05c2: add rdx, rax
    rdx = v8271;

    // 0x180be05c5: sub rdi, rax
    rdi = v8277;

    // 0x180be05c8: sub rsi, rax
    rsi = v8241;

    // 0x180be05cb: mov r10, qword ptr [rbp - 0x60]
    r10 = v7167;

    // 0x180be05d3: add rdx, rdi
    rdx = v8311;

    // 0x180be05d6: mov rax, rsi
    rax = v8301;

    // 0x180be05d9: sub rax, rdi
    rax = v8323;

    // 0x180be05e1: add rax, rdx
    rax = v8315;

    // 0x180be05ec: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3168;

    // 0x180be05fa: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3155;

    // 0x180be061e: or ecx, dword ptr [rbp - 0x18]
    rcx = t256;

    // 0x180be0625: mov rsi, rax
    rsi = v8404;

    // 0x180be0628: mov rax, rcx
    rax = v8397;

    // 0x180be062b: mul rdx
    rax = t257;
    rdx = t258;

    // 0x180be062e: or rdx, rsi
    rdx = v8413;

    // 0x180be0631: add rax, qword ptr [rbp - 0x190]
    rax = t259;

    // 0x180be0638: adc rdx, qword ptr [rbp - 0x198]
    rdx = t260;

    // 0x180be064f: mov r8, qword ptr [rbp - 0x140]
    r8 = v5022;

    // 0x180be0656: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5848;

    // 0x180be065d: sub rcx, r8
    rcx = t261;

    // 0x180be066a: add rax, rcx
    rax = t262;

    // 0x180be068c: lea rcx, [r8 + rax]
    rcx = v8462;

    // 0x180be0693: mov rsi, rcx
    rsi = v8509;

    // 0x180be0696: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2792;

    // 0x180be06a7: sub rcx, rdx
    rcx = v8509;

    // 0x180be06ba: add r8, rax
    r8 = v8559;

    // 0x180be06bd: add r8, rdx
    r8 = v8567;

    // 0x180be06cd: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v6589;

    // 0x180be06d8: add rax, rsi
    rax = v8585;

    // 0x180be06e3: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v2820;

    // 0x180be06ea: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6367;

    // 0x180be06f1: sub rdx, r11
    rdx = t263;

    // 0x180be06fe: add rax, rdx
    rax = t264;

    // 0x180be0701: mov rdx, rdi
    rdx = v8519;

    // 0x180be0714: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6538;

    // 0x180be071f: add rcx, rax
    rcx = v8652;

    // 0x180be0750: add rcx, rdx
    rcx = v8697;

    // 0x180be0757: sub rdx, rcx
    rdx = v8693;

    // 0x180be0764: add rsi, rdx
    rsi = v8719;

    // 0x180be076b: sub rdx, rsi
    rdx = v8711;

    // 0x180be0778: add rdi, rdx
    rdi = v8741;

    // 0x180be0780: sub rdx, rdi
    rdx = v8733;

    // 0x180be078d: add r8, rdx
    r8 = v8763;

    // 0x180be0794: sub rdx, r8
    rdx = v8755;

    // 0x180be07a1: add r9, rdx
    r9 = v8785;

    // 0x180be07a8: sub rdx, r9
    rdx = v8777;

    // 0x180be07b5: add r10, rdx
    r10 = v8807;

    // 0x180be07bd: add rax, r11
    rax = v8618;

    // 0x180be07c0: add rax, rcx
    rax = v8821;

    // 0x180be07c3: add rax, rsi
    rax = v8829;

    // 0x180be07c6: add rax, rdi
    rax = v8837;

    // 0x180be07c9: add rax, r8
    rax = v8845;

    // 0x180be07cc: add rax, r9
    rax = v8853;

    // 0x180be07cf: add rax, r10
    rax = v8861;

    // 0x180be07ea: pop rbp
    rbp = v2057;

    // 0x1803b3af7: mov rsp, r12
    rsp = v7448;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7207;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7474;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7411;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7552;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7640;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8337;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t265;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v8927;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8937;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8935;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8949;

    // 0x18006d4fe: mov r8, rdi
    r8 = v9114;

    // 0x18006d505: mov rcx, rdi
    rcx = v9114;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v6853;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v9155;

    // 0x18006d52d: sub rcx, r15
    rcx = v9157;

    // 0x18006d540: xor rdi, r9
    rdi = 0x360eafe3aeb92b01;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v9153;

    // 0x18006d54f: sub rcx, r12
    rcx = v9207;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v9104;

    // 0x18006d55b: sub rax, r12
    rax = v9155;

    // 0x18006d57b: xor r13, rcx
    r13 = 0x321f26008c9f9817;

    // 0x18006d57e: mov rbp, rax
    rbp = v9230;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v9283;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v9290;

    // 0x18006d5a8: add rbp, rax
    rbp = v9230;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = v9228;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = v9326;

    // 0x18006d5de: xor rcx, rax
    rcx = 0x3f9383a5dca96691;

    // 0x18006d5eb: imul rax, rdi
    rax = 0x147b018df2d3b29c;

    // 0x18006d5f6: sub r8, rax
    r8 = 0x42d739e94c26eb73;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v9336;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001feebf = t287;
    *(uint8_t*)0x7fff001feebe = t288;
    *(uint8_t*)0x7fff001feebd = t289;
    *(uint8_t*)0x7fff001feebc = t290;
    *(uint8_t*)0x7fff001feebb = t291;
    *(uint8_t*)0x7fff001feeba = t292;
    *(uint8_t*)0x7fff001feeb9 = t293;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t294;
    *(uint8_t*)0x7fff001feec6 = t295;
    *(uint8_t*)0x7fff001feec5 = t296;
    *(uint8_t*)0x7fff001feec4 = t297;
    *(uint8_t*)0x7fff001feec3 = t298;
    *(uint8_t*)0x7fff001feec2 = t299;
    *(uint8_t*)0x7fff001feec1 = t300;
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
    *(uint8_t*)0x7fff001feee7 = t301;
    *(uint8_t*)0x7fff001feee6 = t302;
    *(uint8_t*)0x7fff001feee5 = t303;
    *(uint8_t*)0x7fff001feee4 = t304;
    *(uint8_t*)0x7fff001feee3 = t305;
    *(uint8_t*)0x7fff001feee2 = t306;
    *(uint8_t*)0x7fff001feee1 = t307;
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
    *(uint8_t*)0x7fff001feeff = t308;
    *(uint8_t*)0x7fff001feefe = t309;
    *(uint8_t*)0x7fff001feefd = t310;
    *(uint8_t*)0x7fff001feefc = t311;
    *(uint8_t*)0x7fff001feefb = t312;
    *(uint8_t*)0x7fff001feefa = t313;
    *(uint8_t*)0x7fff001feef9 = t314;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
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
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef7f = t336;
    *(uint8_t*)0x7fff001fef7e = t337;
    *(uint8_t*)0x7fff001fef7d = t338;
    *(uint8_t*)0x7fff001fef7c = t339;
    *(uint8_t*)0x7fff001fef7b = t340;
    *(uint8_t*)0x7fff001fef7a = t341;
    *(uint8_t*)0x7fff001fef79 = t342;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c3792: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815518fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18155190e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bdf369: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bdf378: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x62;
    *(uint8_t*)0x7fff001fed4e = 0x7c;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0x60;
    *(uint8_t*)0x7fff001fed4b = 0x49;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180bdf389: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t350;
    *(uint8_t*)0x7fff001fedfe = t351;
    *(uint8_t*)0x7fff001fedfd = t352;
    *(uint8_t*)0x7fff001fedfc = t353;
    *(uint8_t*)0x7fff001fedfb = t354;
    *(uint8_t*)0x7fff001fedfa = t355;
    *(uint8_t*)0x7fff001fedf9 = t356;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x180bdf392: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v2820;

    // 0x180bdf39e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x180bdf3aa: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t364;
    *(uint8_t*)0x7fff001fecbe = t365;
    *(uint8_t*)0x7fff001fecbd = t366;
    *(uint8_t*)0x7fff001fecbc = t367;
    *(uint8_t*)0x7fff001fecbb = t368;
    *(uint8_t*)0x7fff001fecba = t369;
    *(uint8_t*)0x7fff001fecb9 = t370;
    *(uint64_t*)0x7fff001fecb8 = v2846;

    // 0x180bdf3b9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x180bdf3bd: lea eax, [rdx + 8]
    *(bytes<0>*)<sym> = t378;

    // 0x180bdf3c0: and eax, 0x7fffffff
    *(bytes<0>*)<sym> = t379;

    // 0x180bdf3cb: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t380;
    *(uint8_t*)0x7fff001fed6e = t381;
    *(uint8_t*)0x7fff001fed6d = t382;
    *(uint8_t*)0x7fff001fed6c = t383;
    *(uint8_t*)0x7fff001fed6b = t384;
    *(uint8_t*)0x7fff001fed6a = t385;
    *(uint8_t*)0x7fff001fed69 = t386;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x180bdf3d8: cmp eax, 8
    *(bytes<0>*)<sym> = t387;

    // 0x180bdf3de: add ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x180bdf3f1: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t389;

    // 0x180bdf3ff: movzx edx, dl
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x180bdf419: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180bdf434: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe7a75a87b834be56;

    // 0x180bdf460: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t392;
    *(uint8_t*)0x7fff001fecb6 = t393;
    *(uint8_t*)0x7fff001fecb5 = t394;
    *(uint8_t*)0x7fff001fecb4 = t395;
    *(uint8_t*)0x7fff001fecb3 = t396;
    *(uint8_t*)0x7fff001fecb2 = t397;
    *(uint8_t*)0x7fff001fecb1 = t398;
    *(uint64_t*)0x7fff001fecb0 = v3063;

    // 0x180bdf46e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3076;

    // 0x180bdf47c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t399;
    *(uint8_t*)0x7fff001fee16 = t400;
    *(uint8_t*)0x7fff001fee15 = t401;
    *(uint8_t*)0x7fff001fee14 = t402;
    *(uint8_t*)0x7fff001fee13 = t403;
    *(uint8_t*)0x7fff001fee12 = t404;
    *(uint8_t*)0x7fff001fee11 = t405;
    *(uint64_t*)0x7fff001fee10 = v3089;

    // 0x180bdf487: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3102;

    // 0x180bdf495: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3115;

    // 0x180bdf4a0: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3128;

    // 0x180bdf4a7: movzx esi, byte ptr [rdx + 0x178]
    *(bytes<0>*)<sym> = t406;

    // 0x180bdf4ae: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v3142;

    // 0x180bdf4bc: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3155;

    // 0x180bdf4ca: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3168;

    // 0x180bdf4dc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3183;

    // 0x180bdf4f9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3209;

    // 0x180bdf514: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3059;

    // 0x180bdf521: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3061;

    // 0x180bdf562: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t414;
    *(uint8_t*)0x7fff001fecde = t415;
    *(uint8_t*)0x7fff001fecdd = t416;
    *(uint8_t*)0x7fff001fecdc = t417;
    *(uint8_t*)0x7fff001fecdb = t418;
    *(uint8_t*)0x7fff001fecda = t419;
    *(uint8_t*)0x7fff001fecd9 = t420;
    *(uint64_t*)0x7fff001fecd8 = v3337;

    // 0x180bdf589: cmp r12, rbx
    *(bytes<0>*)<sym> = 0xac6f2516bb318d1a;

    // 0x180bdf58f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3387;

    // 0x180bdf5a0: cmp r12, rbx
    *(bytes<0>*)<sym> = 0xd6e1e97523e4845a;

    // 0x180bdf5b5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3421;

    // 0x180bdf5c6: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xd6e1e97523e48459;

    // 0x180bdf5cc: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x180bdf642: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x17;
    *(uint8_t*)0x7fff001fecce = 0x4e;
    *(uint8_t*)0x7fff001feccd = 0x86;
    *(uint8_t*)0x7fff001feccc = 0xb3;
    *(uint8_t*)0x7fff001feccb = 0x4;
    *(uint8_t*)0x7fff001fecca = 0x17;
    *(uint8_t*)0x7fff001fecc9 = 0x53;
    *(uint64_t*)0x7fff001fecc8 = v3551;

    // 0x180bdf649: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x3c;
    *(uint8_t*)0x7fff001feca6 = 0x3f;
    *(uint8_t*)0x7fff001feca5 = 0x2e;
    *(uint8_t*)0x7fff001feca4 = 0xbc;
    *(uint8_t*)0x7fff001feca3 = 0xb6;
    *(uint8_t*)0x7fff001feca2 = 0xe6;
    *(uint8_t*)0x7fff001feca1 = 0x9a;
    *(uint64_t*)0x7fff001feca0 = v3560;

    // 0x180bdf65a: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v3594;

    // 0x180bdf66b: mov qword ptr [rbx + r10], r15
    *(uint64_t*)0x7fff001fed30 = v3498;

    // 0x180bdf6c4: mov qword ptr [r11 + r10], r15
    *(uint64_t*)0x7fff001fed30 = v3498;

    // 0x180bdf736: mov qword ptr [r11 + r10], r15
    *(uint64_t*)0x7fff001fed30 = v3498;

    // 0x180bdf73a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x34;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0xd1;
    *(uint8_t*)0x7fff001fed54 = 0x3b;
    *(uint8_t*)0x7fff001fed53 = 0x37;
    *(uint8_t*)0x7fff001fed52 = 0x21;
    *(uint8_t*)0x7fff001fed51 = 0xab;
    *(uint64_t*)0x7fff001fed50 = v3498;

    // 0x180bdf7af: mov qword ptr [r11 + r10], r15
    *(uint64_t*)0x7fff001fed30 = v3498;

    // 0x180bdf861: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xe2;
    *(uint8_t*)0x7fff001fece6 = 0xd6;
    *(uint8_t*)0x7fff001fece5 = 0x72;
    *(uint8_t*)0x7fff001fece4 = 0x88;
    *(uint8_t*)0x7fff001fece3 = 0x74;
    *(uint8_t*)0x7fff001fece2 = 0x56;
    *(uint8_t*)0x7fff001fece1 = 0xda;
    *(uint64_t*)0x7fff001fece0 = v4150;

    // 0x180bdf871: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v4171;

    // 0x180bdf8b6: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xbf;
    *(uint8_t*)0x7fff001fecfe = 0x2c;
    *(uint8_t*)0x7fff001fecfd = 0xc7;
    *(uint8_t*)0x7fff001fecfc = 0xc9;
    *(uint8_t*)0x7fff001fecfb = 0x75;
    *(uint8_t*)0x7fff001fecfa = 0x32;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3686;

    // 0x180bdf8e7: mov qword ptr [r9 + rax], r10
    *(uint64_t*)0x7fff001fed30 = v4302;

    // 0x180bdf912: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4362;

    // 0x180bdf9d5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3417;

    // 0x180bdfa0b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0xd9;
    *(uint8_t*)0x7fff001fed15 = 0x57;
    *(uint8_t*)0x7fff001fed14 = 0x37;
    *(uint8_t*)0x7fff001fed13 = 0x47;
    *(uint8_t*)0x7fff001fed12 = 0x68;
    *(uint8_t*)0x7fff001fed11 = 0xf6;
    *(uint64_t*)0x7fff001fed10 = v4637;

    // 0x180bdfa76: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4759;

    // 0x180bdfb36: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4980;

    // 0x180bdfb41: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5007;

    // 0x180bdfb48: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xe3;
    *(uint8_t*)0x7fff001fecf6 = 0xe;
    *(uint8_t*)0x7fff001fecf5 = 0x86;
    *(uint8_t*)0x7fff001fecf4 = 0xf3;
    *(uint8_t*)0x7fff001fecf3 = 0x18;
    *(uint8_t*)0x7fff001fecf2 = 0x7d;
    *(uint8_t*)0x7fff001fecf1 = 0x86;
    *(uint64_t*)0x7fff001fecf0 = v5022;

    // 0x180bdfba0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb82b9a61b04f44c9;

    // 0x180bdfbd8: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5187;

    // 0x180bdfc1f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5275;

    // 0x180bdfc46: cmp rax, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x180bdfc4d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5331;

    // 0x180bdfc8f: cmp r8, rax
    *(bytes<0>*)<sym> = t422;

    // 0x180bdfc95: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t423;
    *(uint32_t*)0x7fff001fee00 = t424;

    // 0x180bdfcd3: cmp r8, rax
    *(bytes<0>*)<sym> = t425;

    // 0x180bdfcd9: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint32_t*)0x7fff001fee04 = t427;

    // 0x180bdfd48: cmp rdi, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x180bdfd8a: cmp r9, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x180bdfd91: mov byte ptr [rbp - 7], r14b
    *(uint8_t*)0x7fff001fee29 = t430;
    *(uint8_t*)0x7fff001fee29 = t430;

    // 0x180bdfdc4: mov eax, r14d
    *(bytes<0>*)<sym> = t431;

    // 0x180bdfdd3: cmp r9, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x180bdfdd9: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee2a = t433;

    // 0x180bdfe08: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t434;
    *(uint8_t*)0x7fff001fed06 = t435;
    *(uint8_t*)0x7fff001fed05 = t436;
    *(uint8_t*)0x7fff001fed04 = t437;
    *(uint8_t*)0x7fff001fed03 = t438;
    *(uint8_t*)0x7fff001fed02 = t439;
    *(uint8_t*)0x7fff001fed01 = t440;
    *(uint64_t*)0x7fff001fed00 = v5848;

    // 0x180bdfe3b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5926;

    // 0x180bdfeaf: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x6f;
    *(uint8_t*)0x7fff001fedbe = 0xa6;
    *(uint8_t*)0x7fff001fedbd = 0x1e;
    *(uint8_t*)0x7fff001fedbc = 0x1e;
    *(uint8_t*)0x7fff001fedbb = 0x28;
    *(uint8_t*)0x7fff001fedba = 0xf;
    *(uint8_t*)0x7fff001fedb9 = 0x8f;
    *(uint64_t*)0x7fff001fedb8 = v5273;

    // 0x180bdfec6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6096;

    // 0x180bdfede: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t441;
    *(uint8_t*)0x7fff001fed1e = t442;
    *(uint8_t*)0x7fff001fed1d = t443;
    *(uint8_t*)0x7fff001fed1c = t444;
    *(uint8_t*)0x7fff001fed1b = t445;
    *(uint8_t*)0x7fff001fed1a = t446;
    *(uint8_t*)0x7fff001fed19 = t447;
    *(uint64_t*)0x7fff001fed18 = v6122;

    // 0x180bdfee5: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t448;
    *(uint8_t*)0x7fff001fee2d = t448;

    // 0x180bdff28: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v6206;

    // 0x180bdff33: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2b = t456;

    // 0x180bdff76: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v6292;

    // 0x180bdff81: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t464;
    *(uint8_t*)0x7fff001fee2c = t464;

    // 0x180bdffb4: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t465;
    *(uint8_t*)0x7fff001fed0e = t466;
    *(uint8_t*)0x7fff001fed0d = t467;
    *(uint8_t*)0x7fff001fed0c = t468;
    *(uint8_t*)0x7fff001fed0b = t469;
    *(uint8_t*)0x7fff001fed0a = t470;
    *(uint8_t*)0x7fff001fed09 = t471;
    *(uint64_t*)0x7fff001fed08 = v6367;

    // 0x180be002d: mov ecx, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x180be0036: movzx eax, cl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x180be003c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6538;

    // 0x180be0064: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6589;

    // 0x180be007c: cmp r15, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x180be007f: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t476;
    *(uint8_t*)0x7fff001fee2e = t476;

    // 0x180be00bc: cmp r15, rax
    *(bytes<0>*)<sym> = t477;

    // 0x180be00bf: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t478;
    *(uint8_t*)0x7fff001fee2f = t478;

    // 0x180be00fd: mov qword ptr [rcx + r12], r10
    *(uint64_t*)0x7fff001fed30 = v6741;

    // 0x180be0109: movdqu xmmword ptr [r10 + rcx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint8_t*)0x7fff001fed37 = 0xe2;
    *(uint8_t*)0x7fff001fed36 = 0xd6;
    *(uint8_t*)0x7fff001fed35 = 0x72;
    *(uint8_t*)0x7fff001fed34 = 0x88;
    *(uint8_t*)0x7fff001fed33 = 0x74;
    *(uint8_t*)0x7fff001fed32 = 0x56;
    *(uint8_t*)0x7fff001fed31 = 0xda;
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffffe2d672887456dab0;

    // 0x180be0123: cmp r15, rax
    *(bytes<0>*)<sym> = t479;

    // 0x180be0165: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6853;

    // 0x180be01ac: movzx r10d, cl
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x180be01b8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6974;

    // 0x180be01bf: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xf;
    *(uint8_t*)0x7fff001fedf6 = 0xb7;
    *(uint8_t*)0x7fff001fedf5 = 0x6f;
    *(uint8_t*)0x7fff001fedf4 = 0x4a;
    *(uint8_t*)0x7fff001fedf3 = 0x15;
    *(uint8_t*)0x7fff001fedf2 = 0x2b;
    *(uint8_t*)0x7fff001fedf1 = 0x43;
    *(uint64_t*)0x7fff001fedf0 = v6996;

    // 0x180be024b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7147;

    // 0x180be025a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7167;

    // 0x180be02ae: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7293;

    // 0x180be0335: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0x6f;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x15;
    *(uint8_t*)0x7fff001fee42 = 0x2b;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v7450;

    // 0x180be0339: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7207;

    // 0x180be0342: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7474;

    // 0x180be0347: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t482;
    *(uint8_t*)0x7fff001feec6 = t483;
    *(uint8_t*)0x7fff001feec5 = t484;
    *(uint8_t*)0x7fff001feec4 = t485;
    *(uint8_t*)0x7fff001feec3 = t486;
    *(uint8_t*)0x7fff001feec2 = t487;
    *(uint8_t*)0x7fff001feec1 = t488;
    *(uint64_t*)0x7fff001feec0 = v7411;

    // 0x180be0356: movzx eax, al
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x180be0359: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v7516;

    // 0x180be0381: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t498;
    *(uint8_t*)0x7fff001feefe = t499;
    *(uint8_t*)0x7fff001feefd = t500;
    *(uint8_t*)0x7fff001feefc = t501;
    *(uint8_t*)0x7fff001feefb = t502;
    *(uint8_t*)0x7fff001feefa = t503;
    *(uint8_t*)0x7fff001feef9 = t504;
    *(uint64_t*)0x7fff001feef8 = v7552;

    // 0x180be03a5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t505;
    *(uint8_t*)0x7fff001fede6 = t506;
    *(uint8_t*)0x7fff001fede5 = t507;
    *(uint8_t*)0x7fff001fede4 = t508;
    *(uint8_t*)0x7fff001fede3 = t509;
    *(uint8_t*)0x7fff001fede2 = t510;
    *(uint8_t*)0x7fff001fede1 = t511;
    *(uint64_t*)0x7fff001fede0 = v7584;

    // 0x180be0415: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7720;

    // 0x180be04d9: mov esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t424;

    // 0x180be04eb: movzx ecx, cl
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x180be0511: mov edi, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x180be051c: movzx esi, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x180be0535: movzx ecx, dil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x180be054d: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t519;
    *(uint8_t*)0x7fff001fef06 = t520;
    *(uint8_t*)0x7fff001fef05 = t521;
    *(uint8_t*)0x7fff001fef04 = t522;
    *(uint8_t*)0x7fff001fef03 = t523;
    *(uint8_t*)0x7fff001fef02 = t524;
    *(uint8_t*)0x7fff001fef01 = t525;
    *(uint64_t*)0x7fff001fef00 = v8141;

    // 0x180be0560: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v7640;

    // 0x180be0578: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v8207;

    // 0x180be0580: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8199;

    // 0x180be05e4: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8337;

    // 0x180be061e: or ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t526;

    // 0x180be063f: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t527;
    *(uint8_t*)0x7fff001fefce = t528;
    *(uint8_t*)0x7fff001fefcd = t529;
    *(uint8_t*)0x7fff001fefcc = t530;
    *(uint8_t*)0x7fff001fefcb = t531;
    *(uint8_t*)0x7fff001fefca = t532;
    *(uint8_t*)0x7fff001fefc9 = t533;
    *(uint64_t*)0x7fff001fefc8 = v8432;

    // 0x180be0647: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t534;
    *(uint8_t*)0x7fff001fefc6 = t535;
    *(uint8_t*)0x7fff001fefc5 = t536;
    *(uint8_t*)0x7fff001fefc4 = t537;
    *(uint8_t*)0x7fff001fefc3 = t538;
    *(uint8_t*)0x7fff001fefc2 = t539;
    *(uint8_t*)0x7fff001fefc1 = t540;
    *(uint64_t*)0x7fff001fefc0 = v8424;

    // 0x180be06db: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8599;

    // 0x180be0722: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8666;

    // 0x1803b3afa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3aff;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t541;

    // 0x1803b3b07: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3b0c;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t542;
    *(uint8_t*)0x7fff001feff6 = t543;
    *(uint8_t*)0x7fff001feff5 = t544;
    *(uint8_t*)0x7fff001feff4 = t545;
    *(uint8_t*)0x7fff001feff3 = t546;
    *(uint8_t*)0x7fff001feff2 = t547;
    *(uint8_t*)0x7fff001feff1 = t548;
    *(uint64_t*)0x7fff001feff0 = v8943;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t549;
    *(uint8_t*)0x7fff001fefee = t550;
    *(uint8_t*)0x7fff001fefed = t551;
    *(uint8_t*)0x7fff001fefec = t552;
    *(uint8_t*)0x7fff001fefeb = t553;
    *(uint8_t*)0x7fff001fefea = t554;
    *(uint8_t*)0x7fff001fefe9 = t555;
    *(uint64_t*)0x7fff001fefe8 = v8947;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v8967;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8957;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t563;
    *(uint8_t*)0x7fff001fefd6 = t564;
    *(uint8_t*)0x7fff001fefd5 = t565;
    *(uint8_t*)0x7fff001fefd4 = t566;
    *(uint8_t*)0x7fff001fefd3 = t567;
    *(uint8_t*)0x7fff001fefd2 = t568;
    *(uint8_t*)0x7fff001fefd1 = t569;
    *(uint64_t*)0x7fff001fefd0 = v8963;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t570;
    *(uint8_t*)0x7fff001fefce = t571;
    *(uint8_t*)0x7fff001fefcd = t572;
    *(uint8_t*)0x7fff001fefcc = t573;
    *(uint8_t*)0x7fff001fefcb = t574;
    *(uint8_t*)0x7fff001fefca = t575;
    *(uint8_t*)0x7fff001fefc9 = t576;
    *(uint64_t*)0x7fff001fefc8 = v8921;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t577;
    *(uint8_t*)0x7fff001fefc6 = t578;
    *(uint8_t*)0x7fff001fefc5 = t579;
    *(uint8_t*)0x7fff001fefc4 = t580;
    *(uint8_t*)0x7fff001fefc3 = t581;
    *(uint8_t*)0x7fff001fefc2 = t582;
    *(uint8_t*)0x7fff001fefc1 = t583;
    *(uint64_t*)0x7fff001fefc0 = v8977;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t584;
    *(uint8_t*)0x7fff001fefbe = t585;
    *(uint8_t*)0x7fff001fefbd = t586;
    *(uint8_t*)0x7fff001fefbc = t587;
    *(uint8_t*)0x7fff001fefbb = t588;
    *(uint8_t*)0x7fff001fefba = t589;
    *(uint8_t*)0x7fff001fefb9 = t590;
    *(uint64_t*)0x7fff001fefb8 = v8955;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v9104;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v9104;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v9106;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9209;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9151;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9228;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9d59d0e7a8800359;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x60;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x4;
    *(uint64_t*)0x7fff001fefa0 = v8949;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c270053: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = 0xdc;
```
