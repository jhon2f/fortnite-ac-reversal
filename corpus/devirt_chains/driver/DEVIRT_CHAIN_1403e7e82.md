# Devirtualized pseudocode — chain driver_1403e7e82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e7e82` |
| seed | `0x70467402228b5342` |
| insns_emulated | `3938` |
| expected_insns | `1387` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7b89eda3e3922926` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1303 |
| raw mem_writes | 6378 |
| stmts after lifting | 2787 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 879 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x7b89eda3e39215b4
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7b89eda3e3922928
```

## CSE common sub-expressions

```
    t1 = (v3876 - v3869)
    t2 = (v3886 + v3878)
    t3 = (v5139 ^ v5135)
    t4 = (v5141 * v5135)
    t5 = (v5152 >> 0x3c)
    t6 = (v5161 >> 0x20)
    t7 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
    t8 = (v5179 ^ v5177)
    t9 = (v5183 * v5177)
   t10 = (v5194 >> 0x3c)
   t11 = (v5203 >> 0x20)
   t12 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
   t13 = (v5170 ^ v5148)
   t14 = (v5219 * v5135)
   t15 = (v5212 ^ v5190)
   t16 = (v5230 * v5177)
   t17 = (v5243 ^ v5241)
   t18 = (v5245 * v5241)
   t19 = (v5256 >> 0x3c)
   t20 = (v5265 >> 0x20)
   t21 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t22 = (v5274 ^ v5252)
   t23 = (v5281 * v5241)
   t24 = (v5288 ^ v5237)
   t25 = (v5301 ^ v5299)
   t26 = (v5303 * v5299)
   t27 = (v5314 >> 0x3c)
   t28 = (v5323 >> 0x20)
   t29 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t30 = (v5339 ^ v5292)
   t31 = (v5332 ^ v5310)
   t32 = (v5348 * v5299)
   t33 = (v5355 ^ v5237)
   t34 = (v5366 ^ v5359)
   t35 = (v5368 | v5341)
   t36 = (v5384 ^ v5382)
   t37 = (v5386 * v5382)
   t38 = (v5397 >> 0x3c)
   t39 = (v5406 >> 0x20)
   t40 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t41 = (v5415 ^ v5393)
   t42 = (v5422 * v5382)
   t43 = (v5226 ^ v5237)
   t44 = (v5429 ^ v5237)
   t45 = (v5458 ^ v5451)
   t46 = (v5584 + v5433)
   t47 = (v5460 | v5375)
   t48 = concat(0x0, ((v5607 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5613)
   t50 = (v5638 ^ v5634)
   t51 = (v5640 * v5634)
   t52 = (v5651 >> 0x3c)
   t53 = (v5660 >> 0x20)
   t54 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
   t55 = (v5678 ^ v5676)
   t56 = (v5682 * v5676)
   t57 = (v5693 >> 0x3c)
   t58 = (v5702 >> 0x20)
   t59 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
   t60 = (v5669 ^ v5647)
   t61 = (v5718 * v5634)
   t62 = (v5711 ^ v5689)
   t63 = (v5729 * v5676)
   t64 = (v5725 ^ v5736)
   t65 = (v5747 ^ v5740)
   t66 = (v5758 ^ v5756)
   t67 = (v5760 * v5756)
   t68 = (v5771 >> 0x3c)
   t69 = (v5780 >> 0x20)
   t70 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
   t71 = (v5789 ^ v5767)
   t72 = (v5796 * v5756)
   t73 = (v5600 * v5621)
   t74 = (v5803 ^ v5736)
   t75 = (v5829 ^ v5822)
   t76 = concat(0x0, ((v5843 == 1) ? 0x1 : 0x0))
   t77 = (v5860 ^ v5858)
   t78 = (v5862 * v5858)
   t79 = (v5873 >> 0x3c)
   t80 = (v5882 >> 0x20)
   t81 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
   t82 = (v5891 ^ v5869)
   t83 = (v5898 * v5858)
   t84 = (v5905 ^ v5736)
   t85 = (v5916 ^ v5909)
   t86 = (v5918 | v5749)
   t87 = (v5838 | v5925)
   t88 = concat(extract<63:8>(v5925), ((v5948 == 0) ? 0x1 : 0x0))
   t89 = (v5956 ^ v5952)
   t90 = (v5958 * v5952)
   t91 = (v5969 >> 0x3c)
   t92 = (v5978 >> 0x20)
   t93 = (v5980 >> (zext<64>(extract<7:0>(v5971)) & 0x3f))
   t94 = (v5987 ^ v5965)
   t95 = (v6007 * v5952)
   t96 = (v6020 ^ v6018)
   t97 = (v6024 * v6018)
   t98 = (v6035 >> 0x3c)
   t99 = (v6044 >> 0x20)
  t100 = (v6046 >> (zext<64>(extract<7:0>(v6037)) & 0x3f))
  t101 = (v6053 ^ v6031)
  t102 = (v6060 * v6018)
  t103 = concat(extract<63:8>(v5925), 0x0)
  t104 = (v5574 - v5807)
  t105 = (v6088 + v6080)
  t106 = (v6014 ^ v6067)
  t107 = (v6124 ^ v6117)
  t108 = concat(0x0, ((v6138 == 0) ? 0x1 : 0x0))
  t109 = (v6155 ^ v6153)
  t110 = (v6157 * v6153)
  t111 = (v6168 >> 0x3c)
  t112 = (v6177 >> 0x20)
  t113 = (v6179 >> (zext<64>(extract<7:0>(v6170)) & 0x3f))
  t114 = (v6186 ^ v6164)
  t115 = (v6193 * v6153)
  t116 = (v6200 ^ v6067)
  t117 = (v6211 ^ v6204)
  t118 = concat(0x0, ((v6225 == 0) ? 0x1 : 0x0))
  t119 = (v6242 ^ v6240)
  t120 = (v6246 * v6240)
  t121 = (v6257 >> 0x3c)
  t122 = (v6266 >> 0x20)
  t123 = (v6268 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
  t124 = (v6275 ^ v6253)
  t125 = (v6282 * v6240)
  t126 = (v6289 ^ v6067)
  t127 = (v6300 ^ v6293)
  t128 = concat(0x0, ((v6314 == 0) ? 0x1 : 0x0))
  t129 = (v6220 | v6133)
  t130 = (v6329 | v6309)
  t131 = concat(0x0, ((v6341 == 1) ? 0x1 : 0x0))
  t132 = (v6369 ^ v6367)
  t133 = (v6371 * v6367)
  t134 = (v6382 >> 0x3c)
  t135 = (v6391 >> 0x20)
  t136 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t137 = (v6400 ^ v6378)
  t138 = (v6407 * v6367)
  t139 = (v6414 ^ v6067)
  t140 = (v6080 + v6418)
  t141 = (v6457 + v6449)
  t142 = (v6494 + v6486)
  t143 = (v6508 ^ v6504)
  t144 = (v6510 * v6504)
  t145 = (v6521 >> 0x3c)
  t146 = (v6530 >> 0x20)
  t147 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
  t148 = (v6548 ^ v6546)
  t149 = (v6550 * v6546)
  t150 = (v6561 >> 0x3c)
  t151 = (v6570 >> 0x20)
  t152 = (v6572 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
  t153 = (v6539 ^ v6517)
  t154 = (v6586 * v6504)
  t155 = (v6579 ^ v6557)
  t156 = (v6597 * v6546)
  t157 = (v6593 ^ v6604)
  t158 = (v6615 ^ v6608)
  t159 = (v6626 ^ v6624)
  t160 = (v6628 * v6624)
  t161 = (v6639 >> 0x3c)
  t162 = (v6648 >> 0x20)
  t163 = (v6650 >> (zext<64>(extract<7:0>(v6641)) & 0x3f))
  t164 = (v6657 ^ v6635)
  t165 = (v6664 * v6624)
  t166 = (v6671 ^ v6604)
  t167 = (v6682 ^ v6675)
  t168 = (v6693 ^ v6691)
  t169 = (v6695 * v6691)
  t170 = (v6706 >> 0x3c)
  t171 = (v6715 >> 0x20)
  t172 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t173 = (v6684 | v6617)
  t174 = (v6724 ^ v6702)
  t175 = (v6738 * v6691)
  t176 = (v6745 ^ v6604)
  t177 = (v6756 ^ v6749)
  t178 = (v6758 | v6731)
  t179 = concat(0x0, ((v6807 == 1) ? 0x1 : 0x0))
  t180 = (v6815 ^ v6813)
  t181 = (v6817 * v6813)
  t182 = (v6828 >> 0x3c)
  t183 = (v6837 >> 0x20)
  t184 = (v6839 >> (zext<64>(extract<7:0>(v6830)) & 0x3f))
  t185 = (v6846 ^ v6824)
  t186 = (v6877 * v6813)
  t187 = (v6884 ^ v6604)
  t188 = (v6080 + v6888)
  t189 = (v6938 + v6930)
  t190 = (v6956 + v5807)
  t191 = (v6988 + v6980)
  t192 = (v7055 & v7051)
  t193 = (v7064 | v7057)
  t194 = (v7073 * v7066)
  t195 = (v7075 - v7053)
  t196 = (v7093 - v7053)
  t197 = (v7118 + v7110)
  t198 = (v7140 * v7053)
  t199 = (v7146 * v7053)
  t200 = (v7132 + v7053)
  t201 = (v7142 - v7132)
  t202 = (v7148 - v7132)
  t203 = -(v7132)
  t204 = (v7170 * v7184)
  t205 = (v7152 + v7202)
  t206 = (v7154 - v7202)
  t207 = (v7162 - v7202)
  t208 = zext<?>(v7295)
  t209 = (v7300 - v7296)
  t210 = (v7328 * v7302)
  t211 = (v7335 + v7296)
  t212 = (v7538 * v7298)
  t213 = (v7540 - v7339)
  t214 = concat(0xda7a84, (0x9c + v3161))
  t215 = concat(0xda7a84, ((0x9c + v3161) + 0x49))
  t216 = zext<?>(v7599)
  t217 = zext<?>(v7609)
  t218 = zext<?>(v7626)
  t219 = zext<?>(v7635)
  t220 = (v7746 * v7762)
  t221 = (v7764 - v7754)
  t222 = (v7762 * v7298)
  t223 = (v7782 - v7754)
  t224 = (v7844 ^ v7842)
  t225 = (v7848 * v7842)
  t226 = (v7859 >> 0x3c)
  t227 = (v7868 >> 0x20)
  t228 = (v7870 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
  t229 = (v7877 ^ v7855)
  t230 = (v7846 ^ v7891)
  t231 = (v7893 * v7891)
  t232 = (v7904 >> 0x3c)
  t233 = (v7913 >> 0x20)
  t234 = (v7915 >> (zext<64>(extract<7:0>(v7906)) & 0x3f))
  t235 = (v7884 * v7842)
  t236 = (v7922 ^ v7900)
  t237 = (v7933 * v7891)
  t238 = (v7940 ^ v7929)
  t239 = (v7951 ^ v7944)
  t240 = (v7960 + v7953)
  t241 = (v7972 & v7970)
  t242 = (v7962 + v7826)
  t243 = (v7983 & v7970)
  t244 = (v7962 >> 0x24)
  t245 = zext<?>(v8022)
  t246 = (v8023 << 0x24)
  t247 = (v8037 | v7985)
  t248 = (v8051 * v8044)
  t249 = (v8053 - v7981)
  t250 = (v8123 - v8125)
  t251 = (v8116 * v8127)
  t252 = (v8135 + v8125)
  t253 = (v8730 * v8724)
  t254 = (v8726 - v8139)
  t255 = (v8732 - v8139)
  t256 = (v8874 * v8859)
  t257 = (v8833 + v8882)
  t258 = (v8866 - v8882)
  t259 = (v8927 ^ v7944)
  t260 = (v8936 * v8929)
  t261 = (v8942 * v8929)
  t262 = (v8948 + v3099)
  t263 = (v8950 + v8944)
  t264 = (v8966 | v6227)
  t265 = (v8975 | v8968)
  t266 = (v8977 | v8984)
  t267 = (v8993 * v8958)
  t268 = (v9004 + v8938)
  t269 = (v9006 + v9000)
  t270 = concat(0x0, ((v9070 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v9076)
  t272 = (v9077 | v8984)
  t273 = (v9049 + v9098)
  t274 = (v9091 * v9100)
  t275 = concat(extract<63:8>(v9125), (v7598 ^ 0x4b))
  t276 = (v9134 & v9098)
  t277 = zext<?>(v9144)
  t278 = (v9145 | v9136)
  t279 = (v9147 * v9154)
  t280 = (v9098 * v9154)
  t281 = (v9156 + v9049)
  t282 = (v9160 + v9049)
  t283 = (v9164 - v9102)
  t284 = (v9172 - v9102)
  t285 = (v9102 + v9037)
  t286 = (v9224 + v9216)
  t287 = (v9261 - v9259)
  t288 = zext<?>(v9275)
  t289 = (v9276 - v9259)
  t290 = (v9306 * v9259)
  t291 = (v9259 + v9298)
  t292 = (v9308 - v9298)
  t293 = -(v9298)
  t294 = (v9336 * v9328)
  t295 = (v9312 + v9338)
  t296 = (v9320 - v9338)
  t297 = (v9328 - v9338)
  t298 = (v9437 + v9429)
  t299 = (v9439 * v9447)
  t300 = (v9461 - v9453)
  t301 = (v9411 + v9453)
  t302 = (v9479 - v9477)
  t303 = (v9507 - v9453)
  t304 = (v9527 - v9453)
  t305 = (v9561 + v9553)
  t306 = (v9591 + v9583)
  t307 = (v9665 + v6418)
  t308 = (v9738 * v9447)
  t309 = (v9728 - v9746)
  t310 = (v9758 + v9750)
  t311 = (v9780 + v9772)
  t312 = (v9804 + v9802)
  t313 = (v9826 + v9746)
  t314 = (v9870 + v9868)
  t315 = (v9872 + v7015)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2936)
  t401 = extract<55:48>(v2936)
  t402 = extract<47:40>(v2936)
  t403 = extract<39:32>(v2936)
  t404 = extract<31:24>(v2936)
  t405 = extract<23:16>(v2936)
  t406 = extract<15:8>(v2936)
  t407 = extract<63:56>(v3008)
  t408 = extract<55:48>(v3008)
  t409 = extract<47:40>(v3008)
  t410 = extract<39:32>(v3008)
  t411 = extract<31:24>(v3008)
  t412 = extract<23:16>(v3008)
  t413 = extract<15:8>(v3008)
  t414 = extract<63:56>(v3034)
  t415 = extract<55:48>(v3034)
  t416 = extract<47:40>(v3034)
  t417 = extract<39:32>(v3034)
  t418 = extract<31:24>(v3034)
  t419 = extract<23:16>(v3034)
  t420 = extract<15:8>(v3034)
  t421 = extract<63:56>(v3047)
  t422 = extract<55:48>(v3047)
  t423 = extract<47:40>(v3047)
  t424 = extract<39:32>(v3047)
  t425 = extract<31:24>(v3047)
  t426 = extract<23:16>(v3047)
  t427 = extract<15:8>(v3047)
  t428 = extract<63:56>(v3073)
  t429 = extract<55:48>(v3073)
  t430 = extract<47:40>(v3073)
  t431 = extract<39:32>(v3073)
  t432 = extract<31:24>(v3073)
  t433 = extract<23:16>(v3073)
  t434 = extract<15:8>(v3073)
  t435 = extract<63:56>(v3099)
  t436 = extract<55:48>(v3099)
  t437 = extract<47:40>(v3099)
  t438 = extract<39:32>(v3099)
  t439 = extract<31:24>(v3099)
  t440 = extract<23:16>(v3099)
  t441 = extract<15:8>(v3099)
  t442 = extract<63:56>(v3112)
  t443 = extract<55:48>(v3112)
  t444 = extract<47:40>(v3112)
  t445 = extract<39:32>(v3112)
  t446 = extract<31:24>(v3112)
  t447 = extract<23:16>(v3112)
  t448 = extract<15:8>(v3112)
  t449 = extract<63:56>(v3125)
  t450 = extract<55:48>(v3125)
  t451 = extract<47:40>(v3125)
  t452 = extract<39:32>(v3125)
  t453 = extract<31:24>(v3125)
  t454 = extract<23:16>(v3125)
  t455 = extract<15:8>(v3125)
  t456 = extract<63:56>(v3138)
  t457 = extract<55:48>(v3138)
  t458 = extract<47:40>(v3138)
  t459 = extract<39:32>(v3138)
  t460 = extract<31:24>(v3138)
  t461 = extract<23:16>(v3138)
  t462 = extract<15:8>(v3138)
  t463 = extract<63:56>(v3151)
  t464 = extract<55:48>(v3151)
  t465 = extract<47:40>(v3151)
  t466 = extract<39:32>(v3151)
  t467 = extract<31:24>(v3151)
  t468 = extract<23:16>(v3151)
  t469 = extract<15:8>(v3151)
  t470 = extract<63:56>(v3164)
  t471 = extract<55:48>(v3164)
  t472 = extract<47:40>(v3164)
  t473 = extract<39:32>(v3164)
  t474 = extract<31:24>(v3164)
  t475 = extract<23:16>(v3164)
  t476 = extract<15:8>(v3164)
  t477 = extract<63:56>(v3888)
  t478 = extract<55:48>(v3888)
  t479 = extract<47:40>(v3888)
  t480 = extract<39:32>(v3888)
  t481 = extract<31:24>(v3888)
  t482 = extract<23:16>(v3888)
  t483 = extract<15:8>(v3888)
  t484 = extract<31:24>(v4951)
  t485 = extract<23:16>(v4951)
  t486 = extract<15:8>(v4951)
  t487 = extract<7:0>(v4951)
  t488 = extract<31:0>(v4951)
  t489 = extract<63:56>(v5433)
  t490 = extract<55:48>(v5433)
  t491 = extract<47:40>(v5433)
  t492 = extract<39:32>(v5433)
  t493 = extract<31:24>(v5433)
  t494 = extract<23:16>(v5433)
  t495 = extract<15:8>(v5433)
  t496 = (extract<31:0>(v5611) & 0x1)
  t497 = extract<63:56>(v5614)
  t498 = extract<55:48>(v5614)
  t499 = extract<47:40>(v5614)
  t500 = extract<39:32>(v5614)
  t501 = extract<31:24>(v5613)
  t502 = extract<23:16>(v5613)
  t503 = extract<15:8>(v5613)
  t504 = extract<63:56>(v5807)
  t505 = extract<55:48>(v5807)
  t506 = extract<47:40>(v5807)
  t507 = extract<39:32>(v5807)
  t508 = extract<31:24>(v5807)
  t509 = extract<23:16>(v5807)
  t510 = extract<15:8>(v5807)
  t511 = extract<63:56>(v5925)
  t512 = extract<55:48>(v5925)
  t513 = extract<47:40>(v5925)
  t514 = extract<39:32>(v5925)
  t515 = extract<31:24>(v5925)
  t516 = extract<23:16>(v5925)
  t517 = extract<15:8>(v5925)
  t518 = extract<31:24>(v5996)
  t519 = extract<23:16>(v5996)
  t520 = extract<15:8>(v5996)
  t521 = extract<7:0>(v5996)
  t522 = extract<31:0>(v5996)
  t523 = extract<63:56>(v6418)
  t524 = extract<55:48>(v6418)
  t525 = extract<47:40>(v6418)
  t526 = extract<39:32>(v6418)
  t527 = extract<31:24>(v6418)
  t528 = extract<23:16>(v6418)
  t529 = extract<15:8>(v6418)
  t530 = extract<63:56>(v6888)
  t531 = extract<55:48>(v6888)
  t532 = extract<47:40>(v6888)
  t533 = extract<39:32>(v6888)
  t534 = extract<31:24>(v6888)
  t535 = extract<23:16>(v6888)
  t536 = extract<15:8>(v6888)
  t537 = extract<63:56>(v7015)
  t538 = extract<55:48>(v7015)
  t539 = extract<47:40>(v7015)
  t540 = extract<39:32>(v7015)
  t541 = extract<31:24>(v7015)
  t542 = extract<23:16>(v7015)
  t543 = extract<15:8>(v7015)
  t544 = extract<63:56>(v7184)
  t545 = extract<55:48>(v7184)
  t546 = extract<47:40>(v7184)
  t547 = extract<39:32>(v7184)
  t548 = extract<31:0>(v3112)
  t549 = ((0x9c + v3161) + 0x49)
  t550 = zext<?>(v7598)
  t551 = extract<31:24>(v7599)
  t552 = extract<23:16>(v7599)
  t553 = extract<15:8>(v7599)
  t554 = (0x63ba27eb ^ v7599)
  t555 = (0x64e50f11 - v7609)
  t556 = (v7626 + 0x3fd72a21)
  t557 = (v7985 - v7974)
  t558 = ((extract<31:0>(v8007) + 0x7ff) + zext<?>(v8016))
  t559 = extract<63:56>(v8630)
  t560 = extract<55:48>(v8630)
  t561 = extract<47:40>(v8630)
  t562 = extract<39:32>(v8630)
  t563 = extract<31:24>(v8630)
  t564 = extract<23:16>(v8630)
  t565 = extract<15:8>(v8630)
  t566 = extract<63:56>(v7276)
  t567 = extract<55:48>(v7276)
  t568 = extract<47:40>(v7276)
  t569 = extract<39:32>(v7276)
  t570 = extract<31:24>(v7276)
  t571 = extract<23:16>(v7276)
  t572 = extract<15:8>(v7276)
  t573 = extract<63:56>(v7816)
  t574 = extract<55:48>(v7816)
  t575 = extract<47:40>(v7816)
  t576 = extract<39:32>(v7816)
  t577 = extract<31:24>(v7816)
  t578 = extract<23:16>(v7816)
  t579 = extract<15:8>(v7816)
  t580 = extract<63:56>(v8778)
  t581 = extract<55:48>(v8778)
  t582 = extract<47:40>(v8778)
  t583 = extract<39:32>(v8778)
  t584 = extract<31:24>(v8778)
  t585 = extract<23:16>(v8778)
  t586 = extract<15:8>(v8778)
  t587 = extract<63:56>(v8908)
  t588 = extract<55:48>(v8908)
  t589 = extract<47:40>(v8908)
  t590 = extract<39:32>(v8908)
  t591 = extract<31:24>(v8908)
  t592 = extract<23:16>(v8908)
  t593 = extract<15:8>(v8908)
  t594 = extract<63:56>(v9014)
  t595 = extract<55:48>(v9014)
  t596 = extract<47:40>(v9014)
  t597 = extract<39:32>(v9014)
  t598 = extract<31:24>(v9014)
  t599 = extract<23:16>(v9014)
  t600 = extract<15:8>(v9014)
  t601 = (extract<31:0>(v9074) & extract<31:0>(v9072))
  t602 = (v7598 ^ 0x4b)
  t603 = zext<?>(v9143)
  t604 = extract<63:56>(v9240)
  t605 = extract<55:48>(v9240)
  t606 = extract<47:40>(v9240)
  t607 = extract<39:32>(v9240)
  t608 = extract<31:24>(v9240)
  t609 = extract<23:16>(v9240)
  t610 = extract<15:8>(v9240)
  t611 = extract<31:0>(v3125)
  t612 = extract<63:56>(v9390)
  t613 = extract<55:48>(v9390)
  t614 = extract<47:40>(v9390)
  t615 = extract<39:32>(v9390)
  t616 = extract<31:24>(v9390)
  t617 = extract<23:16>(v9390)
  t618 = extract<15:8>(v9390)
  t619 = extract<63:56>(v9601)
  t620 = extract<55:48>(v9601)
  t621 = extract<47:40>(v9601)
  t622 = extract<39:32>(v9601)
  t623 = extract<31:24>(v9601)
  t624 = extract<23:16>(v9601)
  t625 = extract<15:8>(v9601)
  t626 = extract<63:56>(v9673)
  t627 = extract<55:48>(v9673)
  t628 = extract<47:40>(v9673)
  t629 = extract<39:32>(v9673)
  t630 = extract<31:24>(v9673)
  t631 = extract<23:16>(v9673)
  t632 = extract<15:8>(v9673)
  t633 = extract<7:0>(v9946)
  t634 = (0x2 * extract<7:0>(v9946))
  t635 = (0x3 * extract<7:0>(v9946))
  t636 = (0x4 * extract<7:0>(v9946))
  t637 = (0x5 * extract<7:0>(v9946))
  t638 = (0x6 * extract<7:0>(v9946))
  t639 = (0x7 * extract<7:0>(v9946))
  t640 = (0x8 * extract<7:0>(v9946))
  t641 = (0x9 * extract<7:0>(v9946))
  t642 = (0xa * extract<7:0>(v9946))
  t643 = (0xb * extract<7:0>(v9946))
  t644 = (0xc * extract<7:0>(v9946))
  t645 = (0xd * extract<7:0>(v9946))
  t646 = (0xe * extract<7:0>(v9946))
  t647 = (0xf * extract<7:0>(v9946))
  t648 = (0x10 * extract<7:0>(v9946))
  t649 = (0x11 * extract<7:0>(v9946))
  t650 = (0x12 * extract<7:0>(v9946))
  t651 = (0x13 * extract<7:0>(v9946))
  t652 = (0x14 * extract<7:0>(v9946))
  t653 = (0x15 * extract<7:0>(v9946))
  t654 = (0x16 * extract<7:0>(v9946))
  t655 = (0x17 * extract<7:0>(v9946))
  t656 = (0x18 * extract<7:0>(v9946))
  t657 = (0x19 * extract<7:0>(v9946))
  t658 = (0x1a * extract<7:0>(v9946))
  t659 = (0x1b * extract<7:0>(v9946))
  t660 = (0x1c * extract<7:0>(v9946))
  t661 = (0x1d * extract<7:0>(v9946))
  t662 = (0x1e * extract<7:0>(v9946))
  t663 = (0x1f * extract<7:0>(v9946))
  t664 = (0x20 * extract<7:0>(v9946))
  t665 = (0x21 * extract<7:0>(v9946))
  t666 = (0x22 * extract<7:0>(v9946))
  t667 = (0x23 * extract<7:0>(v9946))
  t668 = (0x24 * extract<7:0>(v9946))
  t669 = (0x25 * extract<7:0>(v9946))
  t670 = (0x26 * extract<7:0>(v9946))
  t671 = (0x27 * extract<7:0>(v9946))
  t672 = (0x28 * extract<7:0>(v9946))
  t673 = (0x29 * extract<7:0>(v9946))
  t674 = (0x2a * extract<7:0>(v9946))
  t675 = (0x2b * extract<7:0>(v9946))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417f6cd4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418a0c13: mov rbp, rsp
    rbp = v2796;

    // 0x1418a0c1d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418a0c28: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1418a0c30: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2757;

    // 0x1418a0c4c: mov rax, r10
    rax = v2846;

    // 0x1418a0c72: mov r8, rsi
    r8 = v2891;

    // 0x1418a0c90: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418a0cb6: mov rax, rsi
    rax = v2966;

    // 0x1418a0cb9: or rax, r8
    rax = v2979;

    // 0x1418a0cbc: imul rdx, rax
    rdx = v2866;

    // 0x1418a0cc6: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1418a0cde: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1418a0ce7: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1418a0cf6: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418a0d05: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1418a0d14: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1418a0d20: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1418a0d2f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1418a0d3e: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1418a0d4d: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1418a0d59: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1418a0d68: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1418a0d9e: mov rdx, r10
    rdx = v2846;

    // 0x1418a0db1: imul rsi, rax
    rsi = v3224;

    // 0x1418a0dd6: mov rdx, r10
    rdx = v2846;

    // 0x1418a0de9: imul rsi, rax
    rsi = v3286;

    // 0x1418a0e0e: mov rdx, r10
    rdx = v2846;

    // 0x1418a0e21: imul rsi, rax
    rsi = v3348;

    // 0x1418a0e46: mov rdx, r10
    rdx = v2846;

    // 0x1418a0e59: imul rsi, rax
    rsi = v3410;

    // 0x1418a0e7e: mov rdx, r10
    rdx = v2846;

    // 0x1418a0e91: imul rsi, rax
    rsi = v3472;

    // 0x1418a0eb6: mov rdx, r10
    rdx = v2846;

    // 0x1418a0ec9: imul rsi, rax
    rsi = v3534;

    // 0x1418a0ecd: mov r8, r15
    r8 = v2831;

    // 0x1418a0ee4: mov r13, qword ptr [rbp - 0x48]
    r13 = v3177;

    // 0x1418a0f60: mov rsi, rcx
    rsi = v3707;

    // 0x1418a0f63: mov r11, rcx
    r11 = v3707;

    // 0x1418a0f66: sub rsi, rax
    rsi = v3726;

    // 0x1418a0f69: mov rcx, rsi
    rcx = v3730;

    // 0x1418a0f6c: mov r15, rsi
    r15 = v3730;

    // 0x1418a0f6f: imul rcx, rdx
    rcx = v3738;

    // 0x1418a0f73: mov r14, rdx
    r14 = v3703;

    // 0x1418a0f89: sub rdx, rax
    rdx = v3765;

    // 0x1418a0f9c: add rax, r9
    rax = v3658;

    // 0x1418a0fa5: mov r12, qword ptr [rbp - 8]
    r12 = v2923;

    // 0x1418a0fad: add rax, rsi
    rax = v3807;

    // 0x1418a0fb7: sub r15, rsi
    r15 = v3815;

    // 0x1418a0fce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3138;

    // 0x1418a0fd2: sub rcx, rax
    rcx = t1;

    // 0x1418a0fdf: add rdx, rcx
    rdx = t2;

    // 0x1418a101f: mov r15, r11
    r15 = v3728;

    // 0x1418a1022: mov rbx, r11
    rbx = v3728;

    // 0x1418a1025: sub r15, rcx
    r15 = v3970;

    // 0x1418a1028: mov rax, r15
    rax = v3974;

    // 0x1418a102b: imul rax, r14
    rax = v3982;

    // 0x1418a102f: mov r11, r14
    r11 = v3746;

    // 0x1418a1050: sub rdx, rcx
    rdx = v4021;

    // 0x1418a1063: add rcx, r9
    rcx = v3658;

    // 0x1418a1070: mov r14, r12
    r14 = v3823;

    // 0x1418a1073: add rcx, rsi
    rcx = v4063;

    // 0x1418a107d: sub r15, rsi
    r15 = v4071;

    // 0x1418a109a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3060;

    // 0x1418a10c5: add rcx, rdx
    rcx = v4160;

    // 0x1418a10dc: mov rax, r10
    rax = v2846;

    // 0x1418a10fc: mov r9, qword ptr [rbp - 0x60]
    r9 = v2831;

    // 0x1418a1103: add rdx, rcx
    rdx = v4237;

    // 0x1418a1131: add rdx, rcx
    rdx = v4295;

    // 0x1418a1170: sub rdx, rax
    rdx = v4369;

    // 0x1418a1187: add r13, rax
    r13 = v4399;

    // 0x1418a119d: imul rcx, r11
    rcx = v4391;

    // 0x1418a11b4: add rcx, rax
    rcx = v4434;

    // 0x1418a11b7: mov rax, rbx
    rax = v3972;

    // 0x1418a11c1: add r13, rdx
    r13 = v4456;

    // 0x1418a11c8: sub rax, rdx
    rax = v4474;

    // 0x1418a11cb: mov r14, rax
    r14 = v4505;

    // 0x1418a11d3: mov rax, qword ptr [rbp - 0x68]
    rax = v3086;

    // 0x1418a11d7: mov rcx, rax
    rcx = v4517;

    // 0x1418a11eb: mov rdx, r11
    rdx = v4542;

    // 0x1418a11f9: mov rdi, rbx
    rdi = v4555;

    // 0x1418a120b: add rdi, rsi
    rdi = v4568;

    // 0x1418a120e: mov r10, rdi
    r10 = v4583;

    // 0x1418a1211: add rdi, rdx
    rdi = v4548;

    // 0x1418a122e: mov r9, rdi
    r9 = v4593;

    // 0x1418a1234: mov r12, rdi
    r12 = v4593;

    // 0x1418a1237: add rdi, rdx
    rdi = v4617;

    // 0x1418a123a: add r9, r9
    r9 = v4621;

    // 0x1418a123d: mov rsi, rdi
    rsi = v4630;

    // 0x1418a1240: sub rdi, r9
    rdi = v4630;

    // 0x1418a1256: mov r9, qword ptr [rbp - 0x28]
    r9 = v2891;

    // 0x1418a125a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3848;

    // 0x1418a1265: mov r13, qword ptr [rbp - 0x18]
    r13 = v3888;

    // 0x1418a126e: add r13, qword ptr [rbp - 0xe8]
    r13 = v3909;

    // 0x1418a1285: mov r13, r9
    r13 = v4679;

    // 0x1418a12a4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3086;

    // 0x1418a12bd: mov rbx, r8
    rbx = v4610;

    // 0x1418a12cd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3829;

    // 0x1418a12d4: mov r14, qword ptr [rbp - 0x18]
    r14 = v4693;

    // 0x1418a12e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4085;

    // 0x1418a12e9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4172;

    // 0x1418a131c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3138;

    // 0x1418a1320: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4245;

    // 0x1418a133a: mov rax, rbx
    rax = v4985;

    // 0x1418a1358: mov rax, qword ptr [rbp - 0xb0]
    rax = v4003;

    // 0x1418a1363: mov r14, qword ptr [rbp - 0x88]
    r14 = v3746;

    // 0x1418a136a: imul rcx, r14
    rcx = v5015;

    // 0x1418a1371: mov rdx, rax
    rdx = v5039;

    // 0x1418a1385: mov r12, qword ptr [rbp - 8]
    r12 = v2923;

    // 0x1418a138d: add rcx, rax
    rcx = v5059;

    // 0x1418a139e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2833;

    // 0x1418a13a8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1418a13c3: mov r11, rax
    r11 = v5125;

    // 0x1418a13d0: mov rax, qword ptr [rbp - 0x30]
    rax = v3034;

    // 0x1418a13d4: mov rsi, rax
    rsi = v5137;

    // 0x1418a13d7: xor rsi, rdx
    rsi = t3;

    // 0x1418a13da: imul rsi, rdx
    rsi = t4;

    // 0x1418a13de: mov rcx, rsi
    rcx = v5148;

    // 0x1418a13e1: shr rcx, 0x3c
    rcx = t5;

    // 0x1418a13e5: mov r10, rsi
    r10 = v5148;

    // 0x1418a13e8: shr r10, 0x20
    r10 = t6;

    // 0x1418a13ec: shr r10, cl
    r10 = t7;

    // 0x1418a13f9: mov r8, rax
    r8 = v5137;

    // 0x1418a13fc: mov r15, rax
    r15 = v5137;

    // 0x1418a13ff: xor r8, rdi
    r8 = t8;

    // 0x1418a1402: imul r8, rdi
    r8 = t9;

    // 0x1418a1406: mov rcx, r8
    rcx = v5190;

    // 0x1418a1409: shr rcx, 0x3c
    rcx = t10;

    // 0x1418a140d: mov rax, r8
    rax = v5190;

    // 0x1418a1410: shr rax, 0x20
    rax = t11;

    // 0x1418a1414: shr rax, cl
    rax = t12;

    // 0x1418a1417: xor r10, rsi
    r10 = t13;

    // 0x1418a141a: imul r10, rdx
    r10 = t14;

    // 0x1418a141e: xor rax, r8
    rax = t15;

    // 0x1418a1421: imul rax, rdi
    rax = t16;

    // 0x1418a142f: mov rdi, r15
    rdi = v5181;

    // 0x1418a1432: xor rdi, rsi
    rdi = t17;

    // 0x1418a1435: imul rdi, rsi
    rdi = t18;

    // 0x1418a1439: mov rcx, rdi
    rcx = v5252;

    // 0x1418a143c: shr rcx, 0x3c
    rcx = t19;

    // 0x1418a1440: mov rdx, rdi
    rdx = v5252;

    // 0x1418a1443: shr rdx, 0x20
    rdx = t20;

    // 0x1418a1447: shr rdx, cl
    rdx = t21;

    // 0x1418a144a: xor rdx, rdi
    rdx = t22;

    // 0x1418a144d: imul rdx, rsi
    rdx = t23;

    // 0x1418a1451: xor rdx, rax
    rdx = t24;

    // 0x1418a145e: mov rdi, r15
    rdi = v5181;

    // 0x1418a1461: xor rdi, rsi
    rdi = t25;

    // 0x1418a1464: imul rdi, rsi
    rdi = t26;

    // 0x1418a1468: mov rcx, rdi
    rcx = v5310;

    // 0x1418a146b: shr rcx, 0x3c
    rcx = t27;

    // 0x1418a146f: mov r8, rdi
    r8 = v5310;

    // 0x1418a1472: shr r8, 0x20
    r8 = t28;

    // 0x1418a1476: shr r8, cl
    r8 = t29;

    // 0x1418a1483: xor rcx, rdx
    rcx = t30;

    // 0x1418a1486: xor r8, rdi
    r8 = t31;

    // 0x1418a1489: imul r8, rsi
    r8 = t32;

    // 0x1418a148d: xor r8, rax
    r8 = t33;

    // 0x1418a149a: xor rdx, r8
    rdx = t34;

    // 0x1418a149d: or rdx, rcx
    rdx = t35;

    // 0x1418a14aa: mov rdi, r15
    rdi = v5181;

    // 0x1418a14ad: xor rdi, rsi
    rdi = t36;

    // 0x1418a14b0: imul rdi, rsi
    rdi = t37;

    // 0x1418a14b4: mov rcx, rdi
    rcx = v5393;

    // 0x1418a14b7: shr rcx, 0x3c
    rcx = t38;

    // 0x1418a14bb: mov r8, rdi
    r8 = v5393;

    // 0x1418a14be: shr r8, 0x20
    r8 = t39;

    // 0x1418a14c2: shr r8, cl
    r8 = t40;

    // 0x1418a14c5: xor r8, rdi
    r8 = t41;

    // 0x1418a14c8: imul r8, rsi
    r8 = t42;

    // 0x1418a14cc: xor r10, rax
    r10 = t43;

    // 0x1418a14d6: xor r8, rax
    r8 = t44;

    // 0x1418a14e3: xor rax, r8
    rax = t45;

    // 0x1418a14f1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3021;

    // 0x1418a1510: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3586;

    // 0x1418a1514: mov r15, rcx
    r15 = v5509;

    // 0x1418a151d: mov rbx, r14
    rbx = v5033;

    // 0x1418a1548: add rcx, r9
    rcx = v5549;

    // 0x1418a154b: imul rcx, rdi
    rcx = v5551;

    // 0x1418a1566: add rcx, r10
    rcx = t46;

    // 0x1418a1569: mov r13, rcx
    r13 = v5592;

    // 0x1418a156c: or rax, rdx
    rax = t47;

    // 0x1418a1574: sete al
    rax = t48;

    // 0x1418a1577: and eax, ebx
    rax = t49;

    // 0x1418a1579: mov r11, rax
    r11 = v5614;

    // 0x1418a158a: mov rax, qword ptr [rbp - 0xe0]
    rax = v3008;

    // 0x1418a1591: mov r10, rax
    r10 = v5636;

    // 0x1418a1594: xor r10, rdx
    r10 = t50;

    // 0x1418a1597: imul r10, rdx
    r10 = t51;

    // 0x1418a159b: mov rcx, r10
    rcx = v5647;

    // 0x1418a159e: shr rcx, 0x3c
    rcx = t52;

    // 0x1418a15a2: mov r8, r10
    r8 = v5647;

    // 0x1418a15a5: shr r8, 0x20
    r8 = t53;

    // 0x1418a15a9: shr r8, cl
    r8 = t54;

    // 0x1418a15b6: mov r14, rax
    r14 = v5636;

    // 0x1418a15b9: mov rsi, rax
    rsi = v5636;

    // 0x1418a15bc: xor r14, rdi
    r14 = t55;

    // 0x1418a15bf: imul r14, rdi
    r14 = t56;

    // 0x1418a15c3: mov rcx, r14
    rcx = v5689;

    // 0x1418a15c6: shr rcx, 0x3c
    rcx = t57;

    // 0x1418a15ca: mov rax, r14
    rax = v5689;

    // 0x1418a15cd: shr rax, 0x20
    rax = t58;

    // 0x1418a15d1: shr rax, cl
    rax = t59;

    // 0x1418a15d4: xor r8, r10
    r8 = t60;

    // 0x1418a15d7: imul r8, rdx
    r8 = t61;

    // 0x1418a15db: xor rax, r14
    rax = t62;

    // 0x1418a15de: imul rax, rdi
    rax = t63;

    // 0x1418a15e2: xor r8, rax
    r8 = t64;

    // 0x1418a15ef: xor rdx, r8
    rdx = t65;

    // 0x1418a15fc: mov r8, rsi
    r8 = v5680;

    // 0x1418a15ff: xor r8, rdi
    r8 = t66;

    // 0x1418a1602: imul r8, rdi
    r8 = t67;

    // 0x1418a1606: mov rcx, r8
    rcx = v5767;

    // 0x1418a1609: shr rcx, 0x3c
    rcx = t68;

    // 0x1418a160d: mov r10, r8
    r10 = v5767;

    // 0x1418a1610: shr r10, 0x20
    r10 = t69;

    // 0x1418a1614: shr r10, cl
    r10 = t70;

    // 0x1418a1617: xor r10, r8
    r10 = t71;

    // 0x1418a161a: imul r10, rdi
    r10 = t72;

    // 0x1418a161e: imul r13, r11
    r13 = t73;

    // 0x1418a1629: xor r10, rax
    r10 = t74;

    // 0x1418a1638: xor r8, r10
    r8 = t75;

    // 0x1418a163b: sete cl
    rcx = t76;

    // 0x1418a164f: mov r10, rsi
    r10 = v5680;

    // 0x1418a1652: xor r10, rdi
    r10 = t77;

    // 0x1418a1655: imul r10, rdi
    r10 = t78;

    // 0x1418a1659: mov rcx, r10
    rcx = v5869;

    // 0x1418a165c: shr rcx, 0x3c
    rcx = t79;

    // 0x1418a1660: mov r14, r10
    r14 = v5869;

    // 0x1418a1663: shr r14, 0x20
    r14 = t80;

    // 0x1418a1667: shr r14, cl
    r14 = t81;

    // 0x1418a166a: xor r14, r10
    r14 = t82;

    // 0x1418a166d: imul r14, rdi
    r14 = t83;

    // 0x1418a1671: xor r14, rax
    r14 = t84;

    // 0x1418a167e: xor rax, r14
    rax = t85;

    // 0x1418a1681: or rax, rdx
    rax = t86;

    // 0x1418a168b: or r8, rax
    r8 = t87;

    // 0x1418a168e: setne al
    rax = t88;

    // 0x1418a169b: mov rbx, rsi
    rbx = v5680;

    // 0x1418a169e: mov rdi, rsi
    rdi = v5680;

    // 0x1418a16a1: xor rdi, rdx
    rdi = t89;

    // 0x1418a16a4: imul rdi, rdx
    rdi = t90;

    // 0x1418a16a8: mov rcx, rdi
    rcx = v5965;

    // 0x1418a16ab: shr rcx, 0x3c
    rcx = t91;

    // 0x1418a16af: mov r10, rdi
    r10 = v5965;

    // 0x1418a16b2: shr r10, 0x20
    r10 = t92;

    // 0x1418a16b6: shr r10, cl
    r10 = t93;

    // 0x1418a16c3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3151;

    // 0x1418a16ca: mov r8, qword ptr [rbp - 0x40]
    r8 = v4303;

    // 0x1418a16d2: xor r10, rdi
    r10 = t94;

    // 0x1418a16d5: imul r10, rdx
    r10 = t95;

    // 0x1418a16e3: mov r8, rbx
    r8 = v5954;

    // 0x1418a16e6: mov rsi, rbx
    rsi = v5954;

    // 0x1418a16e9: xor r8, rdi
    r8 = t96;

    // 0x1418a16ec: imul r8, rdi
    r8 = t97;

    // 0x1418a16f0: mov rcx, r8
    rcx = v6031;

    // 0x1418a16f3: shr rcx, 0x3c
    rcx = t98;

    // 0x1418a16f7: mov rdx, r8
    rdx = v6031;

    // 0x1418a16fa: shr rdx, 0x20
    rdx = t99;

    // 0x1418a16fe: shr rdx, cl
    rdx = t100;

    // 0x1418a1701: xor rdx, r8
    rdx = t101;

    // 0x1418a1704: imul rdx, rdi
    rdx = t102;

    // 0x1418a1708: mov r8, r12
    r8 = v5067;

    // 0x1418a170b: and al, r8b
    rax = t103;

    // 0x1418a170e: sub r9, r13
    r9 = t104;

    // 0x1418a171b: add rcx, r9
    rcx = t105;

    // 0x1418a1729: mov rbx, rcx
    rbx = v6111;

    // 0x1418a172c: xor r10, rdx
    r10 = t106;

    // 0x1418a173b: xor rax, r10
    rax = t107;

    // 0x1418a173e: setne cl
    rcx = t108;

    // 0x1418a1752: mov r10, rsi
    r10 = v6022;

    // 0x1418a1755: xor r10, rdi
    r10 = t109;

    // 0x1418a1758: imul r10, rdi
    r10 = t110;

    // 0x1418a175c: mov rcx, r10
    rcx = v6164;

    // 0x1418a175f: shr rcx, 0x3c
    rcx = t111;

    // 0x1418a1763: mov r14, r10
    r14 = v6164;

    // 0x1418a1766: shr r14, 0x20
    r14 = t112;

    // 0x1418a176a: shr r14, cl
    r14 = t113;

    // 0x1418a176d: xor r14, r10
    r14 = t114;

    // 0x1418a1770: imul r14, rdi
    r14 = t115;

    // 0x1418a1774: xor r14, rdx
    r14 = t116;

    // 0x1418a1783: xor r10, r14
    r10 = t117;

    // 0x1418a1786: setne cl
    rcx = t118;

    // 0x1418a179a: mov r14, rsi
    r14 = v6022;

    // 0x1418a179d: mov r11, rsi
    r11 = v6022;

    // 0x1418a17a0: xor r14, rdi
    r14 = t119;

    // 0x1418a17a3: imul r14, rdi
    r14 = t120;

    // 0x1418a17a7: mov rcx, r14
    rcx = v6253;

    // 0x1418a17aa: shr rcx, 0x3c
    rcx = t121;

    // 0x1418a17ae: mov r12, r14
    r12 = v6253;

    // 0x1418a17b1: shr r12, 0x20
    r12 = t122;

    // 0x1418a17b5: shr r12, cl
    r12 = t123;

    // 0x1418a17b8: xor r12, r14
    r12 = t124;

    // 0x1418a17bb: imul r12, rdi
    r12 = t125;

    // 0x1418a17bf: xor r12, rdx
    r12 = t126;

    // 0x1418a17ce: xor rcx, r12
    rcx = t127;

    // 0x1418a17d1: setne sil
    rsi = t128;

    // 0x1418a17dc: or r10, rax
    r10 = t129;

    // 0x1418a17df: or r10, rcx
    r10 = t130;

    // 0x1418a17e7: sete al
    rax = t131;

    // 0x1418a17ed: mov r8, rax
    r8 = v6347;

    // 0x1418a17fe: mov rdi, r11
    rdi = v6244;

    // 0x1418a1801: xor rdi, rax
    rdi = t132;

    // 0x1418a1804: imul rdi, rax
    rdi = t133;

    // 0x1418a1808: mov rcx, rdi
    rcx = v6378;

    // 0x1418a180b: shr rcx, 0x3c
    rcx = t134;

    // 0x1418a180f: mov rsi, rdi
    rsi = v6378;

    // 0x1418a1812: shr rsi, 0x20
    rsi = t135;

    // 0x1418a1816: shr rsi, cl
    rsi = t136;

    // 0x1418a1819: xor rsi, rdi
    rsi = t137;

    // 0x1418a181c: imul rsi, rax
    rsi = t138;

    // 0x1418a1820: xor rsi, rdx
    rsi = t139;

    // 0x1418a182a: lea rax, [r9 + rsi]
    rax = t140;

    // 0x1418a1835: sub rax, rbx
    rax = v6436;

    // 0x1418a1842: add r11, rax
    r11 = t141;

    // 0x1418a1851: mov rax, r9
    rax = v6080;

    // 0x1418a1854: sub rax, rcx
    rax = v6484;

    // 0x1418a1861: add r13, rax
    r13 = t142;

    // 0x1418a186e: mov r14, qword ptr [rbp - 0x30]
    r14 = v3034;

    // 0x1418a1872: mov rax, r14
    rax = v6506;

    // 0x1418a1875: xor rax, r10
    rax = t143;

    // 0x1418a1878: imul rax, r10
    rax = t144;

    // 0x1418a187c: mov rcx, rax
    rcx = v6517;

    // 0x1418a187f: shr rcx, 0x3c
    rcx = t145;

    // 0x1418a1883: mov r12, rax
    r12 = v6517;

    // 0x1418a1886: shr r12, 0x20
    r12 = t146;

    // 0x1418a188a: shr r12, cl
    r12 = t147;

    // 0x1418a1897: mov rdx, r14
    rdx = v6506;

    // 0x1418a189a: xor rdx, rdi
    rdx = t148;

    // 0x1418a189d: imul rdx, rdi
    rdx = t149;

    // 0x1418a18a1: mov rcx, rdx
    rcx = v6557;

    // 0x1418a18a4: shr rcx, 0x3c
    rcx = t150;

    // 0x1418a18a8: mov rsi, rdx
    rsi = v6557;

    // 0x1418a18ab: shr rsi, 0x20
    rsi = t151;

    // 0x1418a18af: shr rsi, cl
    rsi = t152;

    // 0x1418a18b2: xor r12, rax
    r12 = t153;

    // 0x1418a18b5: imul r12, r10
    r12 = t154;

    // 0x1418a18b9: xor rsi, rdx
    rsi = t155;

    // 0x1418a18bc: imul rsi, rdi
    rsi = t156;

    // 0x1418a18c0: xor r12, rsi
    r12 = t157;

    // 0x1418a18cd: xor r10, r12
    r10 = t158;

    // 0x1418a18da: mov rdx, r14
    rdx = v6506;

    // 0x1418a18dd: xor rdx, rax
    rdx = t159;

    // 0x1418a18e0: imul rdx, rax
    rdx = t160;

    // 0x1418a18e4: mov rcx, rdx
    rcx = v6635;

    // 0x1418a18e7: shr rcx, 0x3c
    rcx = t161;

    // 0x1418a18eb: mov rdi, rdx
    rdi = v6635;

    // 0x1418a18ee: shr rdi, 0x20
    rdi = t162;

    // 0x1418a18f2: shr rdi, cl
    rdi = t163;

    // 0x1418a18f5: xor rdi, rdx
    rdi = t164;

    // 0x1418a18f8: imul rdi, rax
    rdi = t165;

    // 0x1418a18fc: xor rdi, rsi
    rdi = t166;

    // 0x1418a1909: xor r12, rdi
    r12 = t167;

    // 0x1418a1916: mov rdx, r14
    rdx = v6506;

    // 0x1418a1919: xor rdx, rax
    rdx = t168;

    // 0x1418a191c: imul rdx, rax
    rdx = t169;

    // 0x1418a1920: mov rcx, rdx
    rcx = v6702;

    // 0x1418a1923: shr rcx, 0x3c
    rcx = t170;

    // 0x1418a1927: mov rdi, rdx
    rdi = v6702;

    // 0x1418a192a: shr rdi, 0x20
    rdi = t171;

    // 0x1418a192e: shr rdi, cl
    rdi = t172;

    // 0x1418a1931: or r12, r10
    r12 = t173;

    // 0x1418a1934: xor rdi, rdx
    rdi = t174;

    // 0x1418a1937: imul rdi, rax
    rdi = t175;

    // 0x1418a193b: xor rdi, rsi
    rdi = t176;

    // 0x1418a1948: xor rax, rdi
    rax = t177;

    // 0x1418a194b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2891;

    // 0x1418a1952: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2833;

    // 0x1418a1968: or rax, r12
    rax = t178;

    // 0x1418a196b: sete cl
    rcx = t179;

    // 0x1418a196e: mov rdi, rcx
    rdi = v6809;

    // 0x1418a197b: mov rdx, r14
    rdx = v6506;

    // 0x1418a197e: xor rdx, rax
    rdx = t180;

    // 0x1418a1981: imul rdx, rax
    rdx = t181;

    // 0x1418a1985: mov rcx, rdx
    rcx = v6824;

    // 0x1418a1988: shr rcx, 0x3c
    rcx = t182;

    // 0x1418a198c: mov r10, rdx
    r10 = v6824;

    // 0x1418a198f: shr r10, 0x20
    r10 = t183;

    // 0x1418a1993: shr r10, cl
    r10 = t184;

    // 0x1418a1996: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4486;

    // 0x1418a199a: mov r12, qword ptr [rbp - 0x80]
    r12 = v4716;

    // 0x1418a199e: mov r14, qword ptr [rbp - 0x78]
    r14 = v5073;

    // 0x1418a19a9: xor r10, rdx
    r10 = t185;

    // 0x1418a19ac: imul r10, rax
    r10 = t186;

    // 0x1418a19b0: xor r10, rsi
    r10 = t187;

    // 0x1418a19b7: add r9, r10
    r9 = t188;

    // 0x1418a19ba: sub r9, qword ptr [rbp - 0x108]
    r9 = v6906;

    // 0x1418a19c1: sub r9, r11
    r9 = v6914;

    // 0x1418a19c4: sub r9, r13
    r9 = v6922;

    // 0x1418a19d1: add rax, r9
    rax = t189;

    // 0x1418a19d4: add r15, qword ptr [rbp - 0x100]
    r15 = v2818;

    // 0x1418a19e2: add r15, qword ptr [rbp - 0x110]
    r15 = t190;

    // 0x1418a19e9: add r15, qword ptr [rbp - 8]
    r15 = v6964;

    // 0x1418a19ed: add r15, r13
    r15 = v6972;

    // 0x1418a19fa: add rcx, r15
    rcx = t191;

    // 0x1418a1a01: mov rsi, rdi
    rsi = v6870;

    // 0x1418a1a08: add rcx, rax
    rcx = v6990;

    // 0x1418a1a1c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2936;

    // 0x1418a1a23: mov rcx, rdi
    rcx = v7053;

    // 0x1418a1a26: and rcx, rdx
    rcx = t192;

    // 0x1418a1a2c: or rax, rcx
    rax = t193;

    // 0x1418a1a39: imul rdx, rax
    rdx = t194;

    // 0x1418a1a3d: sub rdx, rdi
    rdx = t195;

    // 0x1418a1a52: mov r11, rbx
    r11 = v6769;

    // 0x1418a1a55: sub rax, rdi
    rax = t196;

    // 0x1418a1a58: sub rax, rdx
    rax = v7102;

    // 0x1418a1a65: add rcx, rax
    rcx = t197;

    // 0x1418a1a68: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7120;

    // 0x1418a1a6d: add rcx, rdx
    rcx = v7128;

    // 0x1418a1a7a: imul rdx, rdi
    rdx = t198;

    // 0x1418a1a88: imul r10, rdi
    r10 = t199;

    // 0x1418a1a8c: lea rax, [rcx + rdi]
    rax = t200;

    // 0x1418a1a90: sub rdx, rcx
    rdx = t201;

    // 0x1418a1a93: sub r10, rcx
    r10 = t202;

    // 0x1418a1a96: neg rcx
    rcx = t203;

    // 0x1418a1a99: mov r9, qword ptr [rbp - 0x58]
    r9 = v5614;

    // 0x1418a1a9d: mov rdi, r9
    rdi = v7178;

    // 0x1418a1aa0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6098;

    // 0x1418a1aa4: or rdi, rbx
    rdi = v7180;

    // 0x1418a1aab: imul rcx, rdi
    rcx = t204;

    // 0x1418a1aaf: add rax, rcx
    rax = t205;

    // 0x1418a1ab2: sub rdx, rcx
    rdx = t206;

    // 0x1418a1ab5: sub r10, rcx
    r10 = t207;

    // 0x1418a1ab8: mov r13, qword ptr [rbp - 0x38]
    r13 = v6347;

    // 0x1418a1ac0: add rax, rdx
    rax = v7206;

    // 0x1418a1ac3: sub r10, rdx
    r10 = v7222;

    // 0x1418a1ac6: mov rcx, rsi
    rcx = v7002;

    // 0x1418a1ac9: or rcx, qword ptr [rbp - 0x18]
    rcx = v6778;

    // 0x1418a1ad5: add r10, rax
    r10 = v7236;

    // 0x1418a1ae0: mov ecx, dword ptr [rbp - 0x130]
    rcx = t208;

    // 0x1418a1ae6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3008;

    // 0x1418a1aed: mov r8, rsi
    r8 = v7298;

    // 0x1418a1af0: sub r8, rcx
    r8 = t209;

    // 0x1418a1af9: or rdi, r9
    rdi = v7178;

    // 0x1418a1afc: mov r9, rdi
    r9 = v7319;

    // 0x1418a1aff: or r9, rbx
    r9 = v7326;

    // 0x1418a1b02: imul r9, r8
    r9 = t210;

    // 0x1418a1b06: add r9, rcx
    r9 = t211;

    // 0x1418a1b0d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5467;

    // 0x1418a1b22: mov rbx, rdx
    rbx = v7351;

    // 0x1418a1b2c: mov rcx, rbx
    rcx = v7364;

    // 0x1418a1b33: mov r8, rbx
    r8 = v7364;

    // 0x1418a1b47: mov r15, rdx
    r15 = v7351;

    // 0x1418a1b51: mov rcx, r15
    rcx = v7404;

    // 0x1418a1b58: mov r12, r15
    r12 = v7404;

    // 0x1418a1b8a: mov rbx, rdx
    rbx = v7351;

    // 0x1418a1b94: mov rcx, rbx
    rcx = v7482;

    // 0x1418a1b9b: mov r14, rbx
    r14 = v7482;

    // 0x1418a1bc6: imul r14, rsi
    r14 = t212;

    // 0x1418a1bca: sub r14, r9
    r14 = t213;

    // 0x1418a1be7: add al, byte ptr [rbp - 0xd8]
    rax = t214;

    // 0x1418a1bed: add al, 0x49
    rax = t215;

    // 0x1418a1bef: movzx eax, al
    rax = t216;

    // 0x1418a1bf5: xor r12d, eax
    r12 = t217;

    // 0x1418a1c02: sub r13d, r12d
    r13 = t218;

    // 0x1418a1c05: add r13d, 0x3fd72a21
    r13 = t219;

    // 0x1418a1c25: mov rcx, rdx
    rcx = v7669;

    // 0x1418a1c2c: mov r11, rdx
    r11 = v7669;

    // 0x1418a1c5b: add r15d, r12d
    r15 = t217;

    // 0x1418a1c5e: add r14, r9
    r14 = v7339;

    // 0x1418a1c6b: imul r15, rax
    r15 = t220;

    // 0x1418a1c6f: sub r15, r14
    r15 = t221;

    // 0x1418a1c77: mov rcx, rsi
    rcx = v7298;

    // 0x1418a1c7a: imul rax, rsi
    rax = t222;

    // 0x1418a1c7e: sub rax, r14
    rax = t223;

    // 0x1418a1c81: sub rax, r15
    rax = v7786;

    // 0x1418a1c84: add r15, r14
    r15 = v7754;

    // 0x1418a1c87: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6870;

    // 0x1418a1c8f: add r15, rax
    r15 = v7802;

    // 0x1418a1c9c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2831;

    // 0x1418a1cbb: mov rdx, rcx
    rdx = v7780;

    // 0x1418a1cbe: mov rbx, rcx
    rbx = v7780;

    // 0x1418a1cc1: xor rdx, rax
    rdx = t224;

    // 0x1418a1cc4: imul rdx, rax
    rdx = t225;

    // 0x1418a1cc8: mov rcx, rdx
    rcx = v7855;

    // 0x1418a1ccb: shr rcx, 0x3c
    rcx = t226;

    // 0x1418a1ccf: mov r9, rdx
    r9 = v7855;

    // 0x1418a1cd2: shr r9, 0x20
    r9 = t227;

    // 0x1418a1cd6: shr r9, cl
    r9 = t228;

    // 0x1418a1cd9: xor r9, rdx
    r9 = t229;

    // 0x1418a1ce6: xor rbx, rdx
    rbx = t230;

    // 0x1418a1ce9: imul rbx, rdx
    rbx = t231;

    // 0x1418a1ced: mov rcx, rbx
    rcx = v7900;

    // 0x1418a1cf0: shr rcx, 0x3c
    rcx = t232;

    // 0x1418a1cf4: mov r11, rbx
    r11 = v7900;

    // 0x1418a1cf7: shr r11, 0x20
    r11 = t233;

    // 0x1418a1cfb: shr r11, cl
    r11 = t234;

    // 0x1418a1cfe: imul r9, rax
    r9 = t235;

    // 0x1418a1d02: xor r11, rbx
    r11 = t236;

    // 0x1418a1d05: imul r11, rdx
    r11 = t237;

    // 0x1418a1d09: xor r11, r9
    r11 = t238;

    // 0x1418a1d16: xor rax, r11
    rax = t239;

    // 0x1418a1d23: add rdx, rax
    rdx = t240;

    // 0x1418a1d30: mov rcx, rdx
    rcx = v7962;

    // 0x1418a1d33: and rcx, rax
    rcx = t241;

    // 0x1418a1d36: mov rbx, r14
    rbx = v7826;

    // 0x1418a1d39: lea r9, [rdx + r14]
    r9 = t242;

    // 0x1418a1d3d: and r9, rax
    r9 = t243;

    // 0x1418a1d40: mov r12, qword ptr [rbp - 0x40]
    r12 = v6098;

    // 0x1418a1d48: mov rax, r14
    rax = v7826;

    // 0x1418a1d4f: shr rdx, 0x24
    rdx = t244;

    // 0x1418a1d56: adc edx, eax
    rdx = t245;

    // 0x1418a1d5c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5492;

    // 0x1418a1d67: shl rdx, 0x24
    rdx = t246;

    // 0x1418a1d6b: or rdx, r9
    rdx = t247;

    // 0x1418a1d78: imul r14, rdx
    r14 = t248;

    // 0x1418a1d7c: sub r14, rbx
    r14 = t249;

    // 0x1418a1d7f: sub r14, r8
    r14 = v8057;

    // 0x1418a1d82: mov r9, qword ptr [rbp - 0x38]
    r9 = v6347;

    // 0x1418a1d8a: add r14, r8
    r14 = v7994;

    // 0x1418a1d8d: lea rax, [r14 + rbx]
    rax = v7981;

    // 0x1418a1d99: add r14, rax
    r14 = v8087;

    // 0x1418a1d9c: or r9, r12
    r9 = v7992;

    // 0x1418a1d9f: or r9, rdi
    r9 = v7319;

    // 0x1418a1da2: mov rax, qword ptr [rbp - 0xf0]
    rax = v3073;

    // 0x1418a1da9: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3047;

    // 0x1418a1db0: sub rax, rdx
    rax = t250;

    // 0x1418a1db3: imul r9, rax
    r9 = t251;

    // 0x1418a1db7: add r9, rdx
    r9 = t252;

    // 0x1418a1e23: mov rdi, r8
    rdi = v8338;

    // 0x1418a1e26: xor rdi, rax
    rdi = v8340;

    // 0x1418a1e2d: mov rcx, rdi
    rcx = v8351;

    // 0x1418a1e34: mov r13, rdi
    r13 = v8351;

    // 0x1418a1e57: mov rdi, r8
    rdi = v8338;

    // 0x1418a1e5a: xor rdi, rax
    rdi = v8405;

    // 0x1418a1e61: mov rcx, rdi
    rcx = v8416;

    // 0x1418a1e68: mov r12, rdi
    r12 = v8416;

    // 0x1418a1e86: mov rdi, r8
    rdi = v8338;

    // 0x1418a1e89: xor rdi, rax
    rdi = v8463;

    // 0x1418a1e90: mov rcx, rdi
    rcx = v8474;

    // 0x1418a1e97: mov rbx, rdi
    rbx = v8474;

    // 0x1418a1ec8: or rax, rcx
    rax = v8505;

    // 0x1418a1ed9: xor r8, rax
    r8 = v8555;

    // 0x1418a1ee0: mov rcx, r8
    rcx = v8564;

    // 0x1418a1ee7: mov rdi, r8
    rdi = v8564;

    // 0x1418a1f0a: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x1418a1f11: mov rax, qword ptr [rbp - 0x30]
    rax = v7015;

    // 0x1418a1f31: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2833;

    // 0x1418a1f5a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3073;

    // 0x1418a1f61: imul rdx, rcx
    rdx = t253;

    // 0x1418a1f65: sub rax, r9
    rax = t254;

    // 0x1418a1f68: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6778;

    // 0x1418a1f70: sub rdx, r9
    rdx = t255;

    // 0x1418a1f73: add r9, rax
    r9 = v8139;

    // 0x1418a1f76: sub rdx, rax
    rdx = v8750;

    // 0x1418a1f7d: add rdx, r9
    rdx = v8758;

    // 0x1418a1f92: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3086;

    // 0x1418a1f96: sub rcx, rdx
    rcx = v8797;

    // 0x1418a1f99: mov r14, qword ptr [rbp - 0x48]
    r14 = v3586;

    // 0x1418a1fa5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4985;

    // 0x1418a1fac: sub rsi, rax
    rsi = v8817;

    // 0x1418a1faf: mov r10, qword ptr [rbp - 0x20]
    r10 = v5521;

    // 0x1418a1fb3: imul rsi, r10
    rsi = v8819;

    // 0x1418a1fb7: add rax, rsi
    rax = v8829;

    // 0x1418a1fba: add rsi, rcx
    rsi = v8829;

    // 0x1418a1fcb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7184;

    // 0x1418a1fcf: mov r8, qword ptr [rbp - 0x38]
    r8 = v6347;

    // 0x1418a1fd3: or rdx, r8
    rdx = v8855;

    // 0x1418a1fdc: imul rsi, rdx
    rsi = t256;

    // 0x1418a1fe0: add rax, rsi
    rax = t257;

    // 0x1418a1fe3: sub rcx, rsi
    rcx = t258;

    // 0x1418a1fe6: mov r13, qword ptr [rbp - 8]
    r13 = v7254;

    // 0x1418a1fee: add rcx, rax
    rcx = v8886;

    // 0x1418a2003: xor rcx, r11
    rcx = t259;

    // 0x1418a2010: imul rax, rcx
    rax = t260;

    // 0x1418a201e: imul rdx, rcx
    rdx = t261;

    // 0x1418a202c: add rcx, qword ptr [rbp - 0x148]
    rcx = t262;

    // 0x1418a2033: add rcx, rdx
    rcx = t263;

    // 0x1418a2036: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6140;

    // 0x1418a203d: or rdx, qword ptr [rbp - 0x90]
    rdx = t264;

    // 0x1418a2044: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6316;

    // 0x1418a204b: or rdi, rdx
    rdi = t265;

    // 0x1418a204e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2966;

    // 0x1418a2055: or rdi, rsi
    rdi = t266;

    // 0x1418a2058: or rdi, r13
    rdi = v8986;

    // 0x1418a205b: imul rdi, rcx
    rdi = t267;

    // 0x1418a2069: add rcx, rax
    rcx = t268;

    // 0x1418a206c: add rcx, rdi
    rcx = t269;

    // 0x1418a2081: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1418a20ae: sete dl
    rdx = t270;

    // 0x1418a20b1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5845;

    // 0x1418a20b8: and r9d, edx
    r9 = t271;

    // 0x1418a20bb: or r9, rsi
    r9 = t272;

    // 0x1418a20be: or r9, r8
    r9 = v9084;

    // 0x1418a20c1: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3151;

    // 0x1418a20c8: lea rdx, [rcx + rdi]
    rdx = t273;

    // 0x1418a20cc: imul r9, rdx
    r9 = t274;

    // 0x1418a20d0: mov rdx, r15
    rdx = v8685;

    // 0x1418a20d9: mov rsi, rdx
    rsi = v9115;

    // 0x1418a20dc: mov edx, dword ptr [rbp - 0xc]
    rdx = t216;

    // 0x1418a20df: xor dl, sil
    rdx = t275;

    // 0x1418a20e9: and rsi, rdi
    rsi = t276;

    // 0x1418a20ec: movzx edx, dl
    rdx = t277;

    // 0x1418a20ef: or rdx, rsi
    rdx = t278;

    // 0x1418a20fc: imul rdx, rsi
    rdx = t279;

    // 0x1418a2100: imul rdi, rsi
    rdi = t280;

    // 0x1418a2104: add rdx, rcx
    rdx = t281;

    // 0x1418a2107: add rdi, rcx
    rdi = t282;

    // 0x1418a210a: sub rdx, r9
    rdx = t283;

    // 0x1418a210d: sub rdi, r9
    rdi = t284;

    // 0x1418a2110: add r9, rax
    r9 = t285;

    // 0x1418a2117: sub rdi, rdx
    rdi = v9188;

    // 0x1418a211a: add r9, rdx
    r9 = v9196;

    // 0x1418a2127: add rax, r9
    rax = t286;

    // 0x1418a212a: mov r15, qword ptr [rbp - 0x50]
    r15 = v6870;

    // 0x1418a2132: add rax, rdi
    rax = v9226;

    // 0x1418a213d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3164;

    // 0x1418a2144: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3909;

    // 0x1418a214b: sub rsi, rdx
    rsi = t287;

    // 0x1418a2152: mov eax, dword ptr [rbp - 0x150]
    rax = t288;

    // 0x1418a2158: sub rax, rdx
    rax = t289;

    // 0x1418a215b: sub rax, rsi
    rax = v9278;

    // 0x1418a215e: imul rax, r10
    rax = v9286;

    // 0x1418a2162: add rax, rsi
    rax = v9294;

    // 0x1418a216f: imul rcx, rdx
    rcx = t290;

    // 0x1418a2173: add rdx, rax
    rdx = t291;

    // 0x1418a2176: sub rcx, rax
    rcx = t292;

    // 0x1418a2179: neg rax
    rax = t293;

    // 0x1418a217c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7184;

    // 0x1418a2180: imul rsi, rax
    rsi = t294;

    // 0x1418a2184: add rdx, rsi
    rdx = t295;

    // 0x1418a2187: sub rcx, rsi
    rcx = t296;

    // 0x1418a218a: sub rax, rsi
    rax = t297;

    // 0x1418a2191: add rdx, rcx
    rdx = v9342;

    // 0x1418a2194: sub rax, rcx
    rax = v9358;

    // 0x1418a219b: add rax, rdx
    rax = v9370;

    // 0x1418a21b0: mov r11, qword ptr [rbp - 0x100]
    r11 = v2818;

    // 0x1418a21be: mov r13, r14
    r13 = v8809;

    // 0x1418a21c1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5433;

    // 0x1418a21c8: sub rdx, rax
    rdx = v9427;

    // 0x1418a21d5: add rcx, rdx
    rcx = t298;

    // 0x1418a21d8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5614;

    // 0x1418a21dc: imul rcx, rbx
    rcx = t299;

    // 0x1418a21e0: add rcx, rax
    rcx = v9449;

    // 0x1418a21ed: sub rdx, rcx
    rdx = t300;

    // 0x1418a21f0: mov r14, qword ptr [rbp - 0x40]
    r14 = v6098;

    // 0x1418a21f8: lea rax, [r11 + rcx]
    rax = t301;

    // 0x1418a2206: sub rdi, rax
    rdi = t302;

    // 0x1418a2209: sub rdi, rdx
    rdi = v9481;

    // 0x1418a2210: mov r10, r8
    r10 = v8857;

    // 0x1418a2221: sub r9, rsi
    r9 = v9505;

    // 0x1418a2224: sub r9, rcx
    r9 = t303;

    // 0x1418a222c: mov r8, qword ptr [rbp - 0x80]
    r8 = v6888;

    // 0x1418a2230: sub r8, rcx
    r8 = t304;

    // 0x1418a2233: sub r8, rdx
    r8 = v9529;

    // 0x1418a2236: sub r8, rdi
    r8 = v9537;

    // 0x1418a2239: sub r8, r9
    r8 = v9545;

    // 0x1418a2246: add rcx, r8
    rcx = t305;

    // 0x1418a224d: add rax, rsi
    rax = v9477;

    // 0x1418a2250: add rax, r9
    rax = v9575;

    // 0x1418a225d: add rdx, rax
    rdx = t306;

    // 0x1418a2260: add rdx, rcx
    rdx = v9593;

    // 0x1418a2289: add rcx, rax
    rcx = v9636;

    // 0x1418a22a1: add rax, qword ptr [rbp - 0xb0]
    rax = t307;

    // 0x1418a22de: add rax, rdi
    rax = v9714;

    // 0x1418a22e1: imul rax, qword ptr [rbp - 0x20]
    rax = v9716;

    // 0x1418a22f6: imul rcx, rbx
    rcx = t308;

    // 0x1418a22fa: sub rdi, rcx
    rdi = t309;

    // 0x1418a2307: add rdx, rdi
    rdx = t310;

    // 0x1418a230e: sub rdi, rdx
    rdi = v9750;

    // 0x1418a231b: add rsi, rdi
    rsi = t311;

    // 0x1418a2322: sub rdi, rsi
    rdi = v9772;

    // 0x1418a2325: mov r9, rdi
    r9 = v9794;

    // 0x1418a2332: add rdi, r9
    rdi = t312;

    // 0x1418a233a: add r8, qword ptr [rbp - 0xf8]
    r8 = v3060;

    // 0x1418a2344: add r8, rcx
    r8 = t313;

    // 0x1418a2347: add r8, rdx
    r8 = v9834;

    // 0x1418a234a: mov rax, r8
    rax = v9842;

    // 0x1418a234d: add rax, rsi
    rax = v9850;

    // 0x1418a2350: add rax, rdi
    rax = v9852;

    // 0x1418a2353: mov rcx, rax
    rcx = v9860;

    // 0x1418a2360: add rax, rcx
    rax = t314;

    // 0x1418a2363: add rax, qword ptr [rbp - 0x30]
    rax = t315;

    // 0x1418a236e: pop rbp
    rbp = v2057;

    // 0x140455fba: mov rsp, r12
    rsp = v8628;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7276;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7816;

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
    r9 = v8778;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8908;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9014;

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
    rdi = v9240;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9390;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140455fca: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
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
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x1403e7e99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417f6ce5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417f6cf3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417f6d05: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1417f6d1a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1418a0c12: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418a0c21: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xbd;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x52;
    *(uint8_t*)0x7fff001fed34 = 0x6a;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0x43;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1418a0c6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x82ac00e4349a5fea;

    // 0x1418a0c75: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x1418a0c85: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa07b81df280f6b46;

    // 0x1418a0c8c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2923;

    // 0x1418a0c95: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t400;
    *(uint8_t*)0x7fff001fed0e = t401;
    *(uint8_t*)0x7fff001fed0d = t402;
    *(uint8_t*)0x7fff001fed0c = t403;
    *(uint8_t*)0x7fff001fed0b = t404;
    *(uint8_t*)0x7fff001fed0a = t405;
    *(uint8_t*)0x7fff001fed09 = t406;
    *(uint64_t*)0x7fff001fed08 = v2936;

    // 0x1418a0ca8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa07b81df280f6b45;

    // 0x1418a0caf: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2966;

    // 0x1418a0ccb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t407;
    *(uint8_t*)0x7fff001fed56 = t408;
    *(uint8_t*)0x7fff001fed55 = t409;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint8_t*)0x7fff001fed53 = t411;
    *(uint8_t*)0x7fff001fed52 = t412;
    *(uint8_t*)0x7fff001fed51 = t413;
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x1418a0cd7: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3021;

    // 0x1418a0ce3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v3034;

    // 0x1418a0cef: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t421;
    *(uint8_t*)0x7fff001fecfe = t422;
    *(uint8_t*)0x7fff001fecfd = t423;
    *(uint8_t*)0x7fff001fecfc = t424;
    *(uint8_t*)0x7fff001fecfb = t425;
    *(uint8_t*)0x7fff001fecfa = t426;
    *(uint8_t*)0x7fff001fecf9 = t427;
    *(uint64_t*)0x7fff001fecf8 = v3047;

    // 0x1418a0cfe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3060;

    // 0x1418a0d0d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t428;
    *(uint8_t*)0x7fff001fed46 = t429;
    *(uint8_t*)0x7fff001fed45 = t430;
    *(uint8_t*)0x7fff001fed44 = t431;
    *(uint8_t*)0x7fff001fed43 = t432;
    *(uint8_t*)0x7fff001fed42 = t433;
    *(uint8_t*)0x7fff001fed41 = t434;
    *(uint64_t*)0x7fff001fed40 = v3073;

    // 0x1418a0d1c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3086;

    // 0x1418a0d28: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t435;
    *(uint8_t*)0x7fff001fecee = t436;
    *(uint8_t*)0x7fff001feced = t437;
    *(uint8_t*)0x7fff001fecec = t438;
    *(uint8_t*)0x7fff001feceb = t439;
    *(uint8_t*)0x7fff001fecea = t440;
    *(uint8_t*)0x7fff001fece9 = t441;
    *(uint64_t*)0x7fff001fece8 = v3099;

    // 0x1418a0d37: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t442;
    *(uint8_t*)0x7fff001fed06 = t443;
    *(uint8_t*)0x7fff001fed05 = t444;
    *(uint8_t*)0x7fff001fed04 = t445;
    *(uint8_t*)0x7fff001fed03 = t446;
    *(uint8_t*)0x7fff001fed02 = t447;
    *(uint8_t*)0x7fff001fed01 = t448;
    *(uint64_t*)0x7fff001fed00 = v3112;

    // 0x1418a0d46: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t449;
    *(uint8_t*)0x7fff001fece6 = t450;
    *(uint8_t*)0x7fff001fece5 = t451;
    *(uint8_t*)0x7fff001fece4 = t452;
    *(uint8_t*)0x7fff001fece3 = t453;
    *(uint8_t*)0x7fff001fece2 = t454;
    *(uint8_t*)0x7fff001fece1 = t455;
    *(uint64_t*)0x7fff001fece0 = v3125;

    // 0x1418a0d55: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v3138;

    // 0x1418a0d61: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t463;
    *(uint8_t*)0x7fff001fed5e = t464;
    *(uint8_t*)0x7fff001fed5d = t465;
    *(uint8_t*)0x7fff001fed5c = t466;
    *(uint8_t*)0x7fff001fed5b = t467;
    *(uint8_t*)0x7fff001fed5a = t468;
    *(uint8_t*)0x7fff001fed59 = t469;
    *(uint64_t*)0x7fff001fed58 = v3151;

    // 0x1418a0d70: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t470;
    *(uint8_t*)0x7fff001fecd6 = t471;
    *(uint8_t*)0x7fff001fecd5 = t472;
    *(uint8_t*)0x7fff001fecd4 = t473;
    *(uint8_t*)0x7fff001fecd3 = t474;
    *(uint8_t*)0x7fff001fecd2 = t475;
    *(uint8_t*)0x7fff001fecd1 = t476;
    *(uint64_t*)0x7fff001fecd0 = v3164;

    // 0x1418a0d7f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3177;

    // 0x1418a0d8d: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedc7 = t442;
    *(uint8_t*)0x7fff001fedc6 = t443;
    *(uint8_t*)0x7fff001fedc5 = t444;
    *(uint8_t*)0x7fff001fedc4 = t445;
    *(uint8_t*)0x7fff001fedc3 = t446;
    *(uint8_t*)0x7fff001fedc2 = t447;
    *(uint8_t*)0x7fff001fedc1 = t448;
    *(uint64_t*)0x7fff001fedc0 = v3112;

    // 0x1418a0dc5: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fedc7 = t414;
    *(uint8_t*)0x7fff001fedc6 = t415;
    *(uint8_t*)0x7fff001fedc5 = t416;
    *(uint8_t*)0x7fff001fedc4 = t417;
    *(uint8_t*)0x7fff001fedc3 = t418;
    *(uint8_t*)0x7fff001fedc2 = t419;
    *(uint8_t*)0x7fff001fedc1 = t420;
    *(uint64_t*)0x7fff001fedc0 = v3034;

    // 0x1418a0dfd: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v3099;

    // 0x1418a0e35: mov qword ptr [rdx + rcx], r9
    *(uint64_t*)0x7fff001fedc0 = v3021;

    // 0x1418a0e6d: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fedc7 = t421;
    *(uint8_t*)0x7fff001fedc6 = t422;
    *(uint8_t*)0x7fff001fedc5 = t423;
    *(uint8_t*)0x7fff001fedc4 = t424;
    *(uint8_t*)0x7fff001fedc3 = t425;
    *(uint8_t*)0x7fff001fedc2 = t426;
    *(uint8_t*)0x7fff001fedc1 = t427;
    *(uint64_t*)0x7fff001fedc0 = v3047;

    // 0x1418a0ea5: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v3151;

    // 0x1418a0ee0: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fedc7 = t449;
    *(uint8_t*)0x7fff001fedc6 = t450;
    *(uint8_t*)0x7fff001fedc5 = t451;
    *(uint8_t*)0x7fff001fedc4 = t452;
    *(uint8_t*)0x7fff001fedc3 = t453;
    *(uint8_t*)0x7fff001fedc2 = t454;
    *(uint8_t*)0x7fff001fedc1 = t455;
    *(uint64_t*)0x7fff001fedc0 = v3125;

    // 0x1418a0efd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3595;

    // 0x1418a0f05: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3613;

    // 0x1418a0f0c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1418a0f1d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3639;

    // 0x1418a0f39: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf54cea7b83a18bf;

    // 0x1418a0f4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf54cea7b83a18c0;

    // 0x1418a0f59: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1418a0fb0: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x1418a0fba: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x1418a0fe2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t477;
    *(uint8_t*)0x7fff001fee1e = t478;
    *(uint8_t*)0x7fff001fee1d = t479;
    *(uint8_t*)0x7fff001fee1c = t480;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v3888;

    // 0x1418a0ff3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1d;
    *(uint8_t*)0x7fff001fed4e = 0xf3;
    *(uint8_t*)0x7fff001fed4d = 0x3;
    *(uint8_t*)0x7fff001fed4c = 0x56;
    *(uint8_t*)0x7fff001fed4b = 0xd5;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0x44;
    *(uint64_t*)0x7fff001fed48 = v3909;

    // 0x1418a101b: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3586;

    // 0x1418a1032: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3746;

    // 0x1418a1046: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4003;

    // 0x1418a1076: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4085;

    // 0x1418a10c8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4172;

    // 0x1418a1106: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4245;

    // 0x1418a1134: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4303;

    // 0x1418a1162: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0x4e;
    *(uint8_t*)0x7fff001fed6d = 0xd4;
    *(uint8_t*)0x7fff001fed6c = 0x76;
    *(uint8_t*)0x7fff001fed6b = 0xda;
    *(uint8_t*)0x7fff001fed6a = 0x7a;
    *(uint8_t*)0x7fff001fed69 = 0x84;
    *(uint64_t*)0x7fff001fed68 = v2833;

    // 0x1418a11c4: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4486;

    // 0x1418a1207: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4568;

    // 0x1418a1275: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4693;

    // 0x1418a1281: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4716;

    // 0x1418a128b: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a12c6: cmp qword ptr [rbp - 0x78], r10
    *(bytes<0>*)<sym> = v4568;

    // 0x1418a12d8: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fedc0 = v4845;

    // 0x1418a12dc: cmp r8, r10
    *(bytes<0>*)<sym> = v4610;

    // 0x1418a12f0: mov qword ptr [r15 + rcx], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x1d;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x3;
    *(uint8_t*)0x7fff001fedc4 = 0xaa;
    *(uint8_t*)0x7fff001fedc3 = 0x6a;
    *(uint8_t*)0x7fff001fedc2 = 0xc;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v4876;

    // 0x1418a130d: cmp rsi, r12
    *(bytes<0>*)<sym> = v4665;

    // 0x1418a1327: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001ff02b = t484;
    *(uint8_t*)0x7fff001ff02a = t485;
    *(uint8_t*)0x7fff001ff029 = t486;
    *(uint8_t*)0x7fff001ff028 = t487;
    *(uint32_t*)0x7fff001ff028 = t488;

    // 0x1418a133d: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x7b;
    *(uint8_t*)0x7fff001fed7e = 0x89;
    *(uint8_t*)0x7fff001fed7d = 0xed;
    *(uint8_t*)0x7fff001fed7c = 0xa3;
    *(uint8_t*)0x7fff001fed7b = 0xe3;
    *(uint8_t*)0x7fff001fed7a = 0x92;
    *(uint8_t*)0x7fff001fed79 = 0x15;
    *(uint64_t*)0x7fff001fed78 = v4985;

    // 0x1418a1390: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x7b;
    *(uint8_t*)0x7fff001fedbe = 0x89;
    *(uint8_t*)0x7fff001fedbd = 0xed;
    *(uint8_t*)0x7fff001fedbc = 0xa3;
    *(uint8_t*)0x7fff001fedbb = 0xe3;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0x15;
    *(uint64_t*)0x7fff001fedb8 = v5073;

    // 0x1418a14cf: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t489;
    *(uint8_t*)0x7fff001fed76 = t490;
    *(uint8_t*)0x7fff001fed75 = t491;
    *(uint8_t*)0x7fff001fed74 = t492;
    *(uint8_t*)0x7fff001fed73 = t493;
    *(uint8_t*)0x7fff001fed72 = t494;
    *(uint8_t*)0x7fff001fed71 = t495;
    *(uint64_t*)0x7fff001fed70 = v5433;

    // 0x1418a14ea: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5467;

    // 0x1418a14ff: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5492;

    // 0x1418a1522: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5521;

    // 0x1418a154f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x26;
    *(uint8_t*)0x7fff001fed1e = 0x18;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0x42;
    *(uint8_t*)0x7fff001fed1a = 0x8;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v5559;

    // 0x1418a1577: and eax, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1418a157c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v5614;

    // 0x1418a1622: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t504;
    *(uint8_t*)0x7fff001fed26 = t505;
    *(uint8_t*)0x7fff001fed25 = t506;
    *(uint8_t*)0x7fff001fed24 = t507;
    *(uint8_t*)0x7fff001fed23 = t508;
    *(uint8_t*)0x7fff001fed22 = t509;
    *(uint8_t*)0x7fff001fed21 = t510;
    *(uint64_t*)0x7fff001fed20 = v5807;

    // 0x1418a163e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5845;

    // 0x1418a1684: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t511;
    *(uint8_t*)0x7fff001fed96 = t512;
    *(uint8_t*)0x7fff001fed95 = t513;
    *(uint8_t*)0x7fff001fed94 = t514;
    *(uint8_t*)0x7fff001fed93 = t515;
    *(uint8_t*)0x7fff001fed92 = t516;
    *(uint8_t*)0x7fff001fed91 = t517;
    *(uint64_t*)0x7fff001fed90 = v5925;

    // 0x1418a16ce: mov dword ptr [rcx + r8], esi
    *(uint8_t*)0x7fff001ff023 = t518;
    *(uint8_t*)0x7fff001ff022 = t519;
    *(uint8_t*)0x7fff001ff021 = t520;
    *(uint8_t*)0x7fff001ff020 = t521;
    *(uint32_t*)0x7fff001ff020 = t522;

    // 0x1418a1721: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6098;

    // 0x1418a1741: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6140;

    // 0x1418a1789: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6227;

    // 0x1418a17d5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6316;

    // 0x1418a17f0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6347;

    // 0x1418a1823: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t523;
    *(uint8_t*)0x7fff001fed86 = t524;
    *(uint8_t*)0x7fff001fed85 = t525;
    *(uint8_t*)0x7fff001fed84 = t526;
    *(uint8_t*)0x7fff001fed83 = t527;
    *(uint8_t*)0x7fff001fed82 = t528;
    *(uint8_t*)0x7fff001fed81 = t529;
    *(uint64_t*)0x7fff001fed80 = v6418;

    // 0x1418a182e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6115;

    // 0x1418a184d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6471;

    // 0x1418a195e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6778;

    // 0x1418a19a2: mov qword ptr [r12 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x7b;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0xed;
    *(uint8_t*)0x7fff001ff00c = 0xa3;
    *(uint8_t*)0x7fff001ff00b = 0xe3;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x15;
    *(uint64_t*)0x7fff001ff008 = v6857;

    // 0x1418a19b3: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v6888;

    // 0x1418a1a04: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6870;

    // 0x1418a1a0b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t537;
    *(uint8_t*)0x7fff001fee06 = t538;
    *(uint8_t*)0x7fff001fee05 = t539;
    *(uint8_t*)0x7fff001fee04 = t540;
    *(uint8_t*)0x7fff001fee03 = t541;
    *(uint8_t*)0x7fff001fee02 = t542;
    *(uint8_t*)0x7fff001fee01 = t543;
    *(uint64_t*)0x7fff001fee00 = v7015;

    // 0x1418a1aa7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t544;
    *(uint8_t*)0x7fff001fee0e = t545;
    *(uint8_t*)0x7fff001fee0d = t546;
    *(uint8_t*)0x7fff001fee0c = t547;
    *(uint8_t*)0x7fff001fee0b = t501;
    *(uint8_t*)0x7fff001fee0a = t502;
    *(uint8_t*)0x7fff001fee09 = t503;
    *(uint64_t*)0x7fff001fee08 = v7184;

    // 0x1418a1acd: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7254;

    // 0x1418a1ae0: mov ecx, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t548;

    // 0x1418a1bef: movzx eax, al
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x1418a1bf2: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = v7598;
    *(uint32_t*)0x7fff001fee24 = v7599;

    // 0x1418a1bf5: xor r12d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1418a1c02: sub r13d, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x1418a1c05: add r13d, 0x3fd72a21
    *(bytes<0>*)<sym> = t556;

    // 0x1418a1c4d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1863a824ae585fd;

    // 0x1418a1d53: cmp r9, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x1418a1d56: adc edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1418a1dcb: cmp al, 0x11
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1418a1dee: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6b;

    // 0x1418a1df4: cmp ax, dx
    *(bytes<0>*)<sym> = 0x6;

    // 0x1418a1e0c: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a1f07: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a1f15: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v8630;

    // 0x1418a1f19: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v7276;

    // 0x1418a1f1e: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
    *(uint64_t*)0x7fff001fee70 = v7816;

    // 0x1418a1f23: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8101;

    // 0x1418a1f80: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t580;
    *(uint8_t*)0x7fff001fef2e = t581;
    *(uint8_t*)0x7fff001fef2d = t582;
    *(uint8_t*)0x7fff001fef2c = t583;
    *(uint8_t*)0x7fff001fef2b = t584;
    *(uint8_t*)0x7fff001fef2a = t585;
    *(uint8_t*)0x7fff001fef29 = t586;
    *(uint64_t*)0x7fff001fef28 = v8778;

    // 0x1418a1ff1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t587;
    *(uint8_t*)0x7fff001fef36 = t588;
    *(uint8_t*)0x7fff001fef35 = t589;
    *(uint8_t*)0x7fff001fef34 = t590;
    *(uint8_t*)0x7fff001fef33 = t591;
    *(uint8_t*)0x7fff001fef32 = t592;
    *(uint8_t*)0x7fff001fef31 = t593;
    *(uint64_t*)0x7fff001fef30 = v8908;

    // 0x1418a206f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t594;
    *(uint8_t*)0x7fff001fef3e = t595;
    *(uint8_t*)0x7fff001fef3d = t596;
    *(uint8_t*)0x7fff001fef3c = t597;
    *(uint8_t*)0x7fff001fef3b = t598;
    *(uint8_t*)0x7fff001fef3a = t599;
    *(uint8_t*)0x7fff001fef39 = t600;
    *(uint64_t*)0x7fff001fef38 = v9014;

    // 0x1418a20a6: cmp qword ptr [rbp - 0xa0], 0
    *(bytes<0>*)<sym> = v5925;

    // 0x1418a20b8: and r9d, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1418a20ec: movzx edx, dl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1418a2135: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t604;
    *(uint8_t*)0x7fff001fef9e = t605;
    *(uint8_t*)0x7fff001fef9d = t606;
    *(uint8_t*)0x7fff001fef9c = t607;
    *(uint8_t*)0x7fff001fef9b = t608;
    *(uint8_t*)0x7fff001fef9a = t609;
    *(uint8_t*)0x7fff001fef99 = t610;
    *(uint64_t*)0x7fff001fef98 = v9240;

    // 0x1418a2152: mov eax, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t611;

    // 0x1418a219e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
    *(uint64_t*)0x7fff001fefb0 = v9390;

    // 0x1418a2263: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v9601;

    // 0x1418a228c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x92;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0x73;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0x95;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0x1e;
    *(uint64_t*)0x7fff001fefe0 = v9644;

    // 0x1418a22a8: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v9673;

    // 0x140455fbd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140455fc2;

    // 0x140455fca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140455fce;

    // 0x7b89eda3e39215b4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t633;
    *(uint8_t*)0x7b89eda3e39215b4 = t633;

    // 0x7b89eda3e39215b6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t634;
    *(uint8_t*)0x7b89eda3e39215b4 = t634;

    // 0x7b89eda3e39215b8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t635;
    *(uint8_t*)0x7b89eda3e39215b4 = t635;

    // 0x7b89eda3e39215ba: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t636;
    *(uint8_t*)0x7b89eda3e39215b4 = t636;

    // 0x7b89eda3e39215bc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t637;
    *(uint8_t*)0x7b89eda3e39215b4 = t637;

    // 0x7b89eda3e39215be: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t638;
    *(uint8_t*)0x7b89eda3e39215b4 = t638;

    // 0x7b89eda3e39215c0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t639;
    *(uint8_t*)0x7b89eda3e39215b4 = t639;

    // 0x7b89eda3e39215c2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t640;
    *(uint8_t*)0x7b89eda3e39215b4 = t640;

    // 0x7b89eda3e39215c4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t641;
    *(uint8_t*)0x7b89eda3e39215b4 = t641;

    // 0x7b89eda3e39215c6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t642;
    *(uint8_t*)0x7b89eda3e39215b4 = t642;

    // 0x7b89eda3e39215c8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t643;
    *(uint8_t*)0x7b89eda3e39215b4 = t643;

    // 0x7b89eda3e39215ca: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t644;
    *(uint8_t*)0x7b89eda3e39215b4 = t644;

    // 0x7b89eda3e39215cc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t645;
    *(uint8_t*)0x7b89eda3e39215b4 = t645;

    // 0x7b89eda3e39215ce: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t646;
    *(uint8_t*)0x7b89eda3e39215b4 = t646;

    // 0x7b89eda3e39215d0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t647;
    *(uint8_t*)0x7b89eda3e39215b4 = t647;

    // 0x7b89eda3e39215d2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t648;
    *(uint8_t*)0x7b89eda3e39215b4 = t648;

    // 0x7b89eda3e39215d4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t649;
    *(uint8_t*)0x7b89eda3e39215b4 = t649;

    // 0x7b89eda3e39215d6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t650;
    *(uint8_t*)0x7b89eda3e39215b4 = t650;

    // 0x7b89eda3e39215d8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t651;
    *(uint8_t*)0x7b89eda3e39215b4 = t651;

    // 0x7b89eda3e39215da: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t652;
    *(uint8_t*)0x7b89eda3e39215b4 = t652;

    // 0x7b89eda3e39215dc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t653;
    *(uint8_t*)0x7b89eda3e39215b4 = t653;

    // 0x7b89eda3e39215de: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t654;
    *(uint8_t*)0x7b89eda3e39215b4 = t654;

    // 0x7b89eda3e39215e0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t655;
    *(uint8_t*)0x7b89eda3e39215b4 = t655;

    // 0x7b89eda3e39215e2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t656;
    *(uint8_t*)0x7b89eda3e39215b4 = t656;

    // 0x7b89eda3e39215e4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t657;
    *(uint8_t*)0x7b89eda3e39215b4 = t657;

    // 0x7b89eda3e39215e6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t658;
    *(uint8_t*)0x7b89eda3e39215b4 = t658;

    // 0x7b89eda3e39215e8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t659;
    *(uint8_t*)0x7b89eda3e39215b4 = t659;

    // 0x7b89eda3e39215ea: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t660;
    *(uint8_t*)0x7b89eda3e39215b4 = t660;

    // 0x7b89eda3e39215ec: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t661;
    *(uint8_t*)0x7b89eda3e39215b4 = t661;

    // 0x7b89eda3e39215ee: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t662;
    *(uint8_t*)0x7b89eda3e39215b4 = t662;

    // 0x7b89eda3e39215f0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t663;
    *(uint8_t*)0x7b89eda3e39215b4 = t663;

    // 0x7b89eda3e39215f2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t664;
    *(uint8_t*)0x7b89eda3e39215b4 = t664;

    // 0x7b89eda3e39215f4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t665;
    *(uint8_t*)0x7b89eda3e39215b4 = t665;

    // 0x7b89eda3e39215f6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t666;
    *(uint8_t*)0x7b89eda3e39215b4 = t666;

    // 0x7b89eda3e39215f8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t667;
    *(uint8_t*)0x7b89eda3e39215b4 = t667;

    // 0x7b89eda3e39215fa: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t668;
    *(uint8_t*)0x7b89eda3e39215b4 = t668;

    // 0x7b89eda3e39215fc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t669;
    *(uint8_t*)0x7b89eda3e39215b4 = t669;

    // 0x7b89eda3e39215fe: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t670;
    *(uint8_t*)0x7b89eda3e39215b4 = t670;

    // 0x7b89eda3e3921600: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t671;
    *(uint8_t*)0x7b89eda3e39215b4 = t671;

    // 0x7b89eda3e3921602: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t672;
    *(uint8_t*)0x7b89eda3e39215b4 = t672;

    // 0x7b89eda3e3921604: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t673;
    *(uint8_t*)0x7b89eda3e39215b4 = t673;

    // 0x7b89eda3e3921606: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t674;
    *(uint8_t*)0x7b89eda3e39215b4 = t674;

    // 0x7b89eda3e3921608: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t675;
    *(uint8_t*)0x7b89eda3e39215b4 = t675;
```
