# Devirtualized pseudocode — chain driver_140453e9c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453e9c` |
| seed | `0xcc1ef1c0ca9b1ff2` |
| insns_emulated | `3875` |
| expected_insns | `1173` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x51f982f1c847e26f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1126 |
| raw mem_writes | 6647 |
| stmts after lifting | 2637 |
| constant-only writes before fold | 1447 |
| constant-only writes after fold  | 1447 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 913 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x51f982f1c847ce0b
   rcx = 0x3d535e7207a4f72
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x51f982f1c847e271
```

## CSE common sub-expressions

```
    t1 = (v5334 ^ v5330)
    t2 = (v5336 * v5330)
    t3 = (v5347 >> 0x3c)
    t4 = (v5356 >> 0x20)
    t5 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
    t6 = (v5365 ^ v5343)
    t7 = (v5381 ^ v5379)
    t8 = (v5383 * v5379)
    t9 = (v5394 >> 0x3c)
   t10 = (v5403 >> 0x20)
   t11 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t12 = (v5372 * v5330)
   t13 = (v5412 ^ v5390)
   t14 = (v5423 * v5379)
   t15 = (v5419 ^ v5430)
   t16 = (v5443 ^ v5441)
   t17 = (v5445 * v5441)
   t18 = (v5456 >> 0x3c)
   t19 = (v5465 >> 0x20)
   t20 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t21 = (v5481 ^ v5434)
   t22 = (v5474 ^ v5452)
   t23 = (v5490 * v5441)
   t24 = (v5497 ^ v5430)
   t25 = (v5508 ^ v5501)
   t26 = (v5510 | v5483)
   t27 = (v5526 ^ v5524)
   t28 = (v5528 * v5524)
   t29 = (v5539 >> 0x3c)
   t30 = (v5548 >> 0x20)
   t31 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t32 = (v5557 ^ v5535)
   t33 = (v5564 * v5524)
   t34 = (v5571 ^ v5430)
   t35 = (v5582 ^ v5575)
   t36 = (v5584 | v5517)
   t37 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5648)
   t39 = (v5671 ^ v5669)
   t40 = (v5673 * v5669)
   t41 = (v5684 >> 0x3c)
   t42 = (v5693 >> 0x20)
   t43 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t44 = (v5702 ^ v5680)
   t45 = (v5709 * v5669)
   t46 = (v5716 ^ v5430)
   t47 = (v5746 - v5738)
   t48 = (v5756 + v5748)
   t49 = (v5770 ^ v5766)
   t50 = (v5772 * v5766)
   t51 = (v5783 >> 0x3c)
   t52 = (v5792 >> 0x20)
   t53 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t54 = (v5758 * v5656)
   t55 = (v5808 + v5738)
   t56 = (v5801 ^ v5779)
   t57 = (v5820 * v5766)
   t58 = (v5833 ^ v5831)
   t59 = (v5837 * v5831)
   t60 = (v5848 >> 0x3c)
   t61 = (v5857 >> 0x20)
   t62 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
   t63 = (v5866 ^ v5844)
   t64 = (v5873 * v5831)
   t65 = (v5827 ^ v5880)
   t66 = (v5893 ^ v5891)
   t67 = (v5895 * v5891)
   t68 = (v5906 >> 0x3c)
   t69 = (v5915 >> 0x20)
   t70 = (v5917 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
   t71 = (v5931 ^ v5884)
   t72 = (v5924 ^ v5902)
   t73 = (v5940 * v5891)
   t74 = (v5947 ^ v5880)
   t75 = (v5958 ^ v5951)
   t76 = (v6004 - v5812)
   t77 = (v5960 | v5933)
   t78 = concat(0x69af80, ((v6036 == 1) ? 0x1 : 0x0))
   t79 = (v6042 ^ v6040)
   t80 = (v6044 * v6040)
   t81 = (v6055 >> 0x3c)
   t82 = (v6064 >> 0x20)
   t83 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
   t84 = concat(0x69af80, (((v6036 == 1) ? 0x1 : 0x0) & 0x1))
   t85 = (v6073 ^ v6051)
   t86 = (v6087 * v6040)
   t87 = (v6094 ^ v5880)
   t88 = concat(0x0, ((v6120 == 1) ? 0x1 : 0x0))
   t89 = (v6128 ^ v6126)
   t90 = (v6130 * v6126)
   t91 = (v6141 >> 0x3c)
   t92 = (v6150 >> 0x20)
   t93 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
   t94 = zext<?>(v6167)
   t95 = zext<?>(v6170)
   t96 = (v6159 ^ v6137)
   t97 = (v6191 * v6126)
   t98 = (v6198 ^ v5880)
   t99 = (v6202 - v5812)
  t100 = (v6209 - v6027)
  t101 = (v6265 + v6217)
  t102 = (v6267 * v6178)
  t103 = (v6422 + v6027)
  t104 = (v6437 + v5812)
  t105 = (v6447 - v6439)
  t106 = (v6650 - v5812)
  t107 = (v6652 - v6027)
  t108 = (v6660 - v6422)
  t109 = (v6684 + v6676)
  t110 = (v6439 + v2792)
  t111 = (v6710 + v6702)
  t112 = (v6774 - v6781)
  t113 = (v6791 + v6783)
  t114 = (v6766 + v6803)
  t115 = (v6756 - v6807)
  t116 = (v6823 - v6781)
  t117 = (v6825 - v6803)
  t118 = (v6803 + v6781)
  t119 = (v6849 * v6851)
  t120 = (v6833 - v6853)
  t121 = (v6815 - v6853)
  t122 = (v6841 + v6853)
  t123 = (v6881 | v6014)
  t124 = (v6857 * v6883)
  t125 = (v6865 - v6890)
  t126 = (v6873 + v6890)
  t127 = (v6955 - v6962)
  t128 = (v6972 + v6964)
  t129 = (v6982 | v6801)
  t130 = (v6984 * v6974)
  t131 = (v6991 + v6962)
  t132 = (v7462 - v7460)
  t133 = (v7464 * v6883)
  t134 = (v7460 + v7472)
  t135 = (v7472 + v6991)
  t136 = -(v7484)
  t137 = (v7525 - v7523)
  t138 = concat(extract<63:8>(v7476), 0x1)
  t139 = concat(extract<63:8>(v7476), 0xcf)
  t140 = (v7564 + v7523)
  t141 = (v7589 - v7587)
  t142 = (v7599 + v7587)
  t143 = concat(0xbbbff7e558f333, ((v5638 == 0) ? 0x1 : 0x0))
  t144 = concat(0xbbbff7e558f333, (((v5638 == 0) ? 0x1 : 0x0) & 0xce))
  t145 = zext<?>(v7741)
  t146 = (v7742 | v7744)
  t147 = (v7798 * v7806)
  t148 = (v7788 - v7808)
  t149 = (v7831 + v7823)
  t150 = (v7705 ^ v7887)
  t151 = (v7889 - v7896)
  t152 = (v7883 + v7912)
  t153 = (v7867 - v7916)
  t154 = (v7912 + v7896)
  t155 = (v7856 | v7806)
  t156 = (v7940 | v7947)
  t157 = (v7746 | v7947)
  t158 = (v7823 - v7841)
  t159 = (v7971 + v7963)
  t160 = (v7973 * v7947)
  t161 = (v7963 - v7981)
  t162 = (v8004 + v7996)
  t163 = (v8034 * v7806)
  t164 = -(v7932)
  t165 = (v8046 - v8036)
  t166 = (v8054 * v8062)
  t167 = (v7924 - v8036)
  t168 = (v8079 - v8064)
  t169 = (v8132 * v8125)
  t170 = (v8138 + v8134)
  t171 = (v8140 * v3096)
  t172 = (v8167 * v8062)
  t173 = (v8185 - v8175)
  t174 = (v8201 + v8193)
  t175 = -(v8215)
  t176 = (v8260 - v8258)
  t177 = (v8270 + v8258)
  t178 = (v8295 * v7887)
  t179 = (v7949 * v7887)
  t180 = (v8307 * v8305)
  t181 = (v8309 + v8297)
  t182 = (v8301 * v8293)
  t183 = (v8360 & v8362)
  t184 = (v8362 >> 0x25)
  t185 = zext<?>(v8385)
  t186 = (v8395 << 0x25)
  t187 = (v8364 | v8403)
  t188 = (v8417 * v8410)
  t189 = (v8423 * v7887)
  t190 = (v8425 + v8321)
  t191 = (v8419 + v8429)
  t192 = (v8305 * v7887)
  t193 = (v8445 + v8321)
  t194 = (v8516 * v8508)
  t195 = (v7932 + v8036)
  t196 = (v8541 + v8064)
  t197 = (v8578 - v8576)
  t198 = (v8588 + v8580)
  t199 = (v8590 * v5649)
  t200 = (v8598 + v8576)
  t201 = (v8610 - v8602)
  t202 = (v8632 - v8624)
  t203 = (v8642 + v8634)
  t204 = (v8624 + v2792)
  t205 = (v8664 + v8656)
  t206 = (v8701 + v7808)
  t207 = (v8709 + v7841)
  t208 = (v8717 + v7981)
  t209 = (v8741 + v8733)
  t210 = (v8743 + v6735)
  t211 = (v8927 * v8925)
  t212 = (v8933 >> 0x20)
  t213 = (v8942 >> 0x3c)
  t214 = (v8935 >> (zext<64>(extract<7:0>(v8944)) & 0x3f))
  t215 = (v8951 ^ v8929)
  t216 = (v8958 * v8925)
  t217 = (v8965 ^ v8843)
  t218 = (v8989 * v8969)
  t219 = (v8995 ^ v8843)
  t220 = (v8997 ^ v8991)
  t221 = (v8969 * v8923)
  t222 = (v9015 - v9011)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2983)
  t308 = extract<55:48>(v2983)
  t309 = extract<47:40>(v2983)
  t310 = extract<39:32>(v2983)
  t311 = extract<31:24>(v2983)
  t312 = extract<23:16>(v2983)
  t313 = extract<15:8>(v2983)
  t314 = extract<63:56>(v3029)
  t315 = extract<55:48>(v3029)
  t316 = extract<47:40>(v3029)
  t317 = extract<39:32>(v3029)
  t318 = extract<31:24>(v3029)
  t319 = extract<23:16>(v3029)
  t320 = extract<15:8>(v3029)
  t321 = extract<63:56>(v3057)
  t322 = extract<55:48>(v3057)
  t323 = extract<47:40>(v3057)
  t324 = extract<39:32>(v3057)
  t325 = extract<31:24>(v3057)
  t326 = extract<23:16>(v3057)
  t327 = extract<15:8>(v3057)
  t328 = extract<63:56>(v3070)
  t329 = extract<55:48>(v3070)
  t330 = extract<47:40>(v3070)
  t331 = extract<39:32>(v3070)
  t332 = extract<31:24>(v3070)
  t333 = extract<23:16>(v3070)
  t334 = extract<15:8>(v3070)
  t335 = extract<63:56>(v3096)
  t336 = extract<55:48>(v3096)
  t337 = extract<47:40>(v3096)
  t338 = extract<39:32>(v3096)
  t339 = extract<31:24>(v3096)
  t340 = extract<23:16>(v3096)
  t341 = extract<15:8>(v3096)
  t342 = extract<63:56>(v3122)
  t343 = extract<55:48>(v3122)
  t344 = extract<47:40>(v3122)
  t345 = extract<39:32>(v3122)
  t346 = extract<31:24>(v3122)
  t347 = extract<23:16>(v3122)
  t348 = extract<15:8>(v3122)
  t349 = extract<63:56>(v3135)
  t350 = extract<55:48>(v3135)
  t351 = extract<47:40>(v3135)
  t352 = extract<39:32>(v3135)
  t353 = extract<31:24>(v3135)
  t354 = extract<23:16>(v3135)
  t355 = extract<15:8>(v3135)
  t356 = extract<63:56>(v3148)
  t357 = extract<55:48>(v3148)
  t358 = extract<47:40>(v3148)
  t359 = extract<39:32>(v3148)
  t360 = extract<31:24>(v3148)
  t361 = extract<23:16>(v3148)
  t362 = extract<15:8>(v3148)
  t363 = extract<63:56>(v3161)
  t364 = extract<55:48>(v3161)
  t365 = extract<47:40>(v3161)
  t366 = extract<39:32>(v3161)
  t367 = extract<31:24>(v3161)
  t368 = extract<23:16>(v3161)
  t369 = extract<15:8>(v3161)
  t370 = extract<63:56>(v3174)
  t371 = extract<55:48>(v3174)
  t372 = extract<47:40>(v3174)
  t373 = extract<39:32>(v3174)
  t374 = extract<31:24>(v3174)
  t375 = extract<23:16>(v3174)
  t376 = extract<15:8>(v3174)
  t377 = extract<63:56>(v3187)
  t378 = extract<55:48>(v3187)
  t379 = extract<47:40>(v3187)
  t380 = extract<39:32>(v3187)
  t381 = extract<31:24>(v3187)
  t382 = extract<23:16>(v3187)
  t383 = extract<15:8>(v3187)
  t384 = extract<63:56>(v3842)
  t385 = extract<55:48>(v3842)
  t386 = extract<47:40>(v3842)
  t387 = extract<39:32>(v3842)
  t388 = extract<31:24>(v3842)
  t389 = extract<23:16>(v3842)
  t390 = extract<15:8>(v3842)
  t391 = extract<63:56>(v3857)
  t392 = extract<55:48>(v3857)
  t393 = extract<47:40>(v3857)
  t394 = extract<39:32>(v3857)
  t395 = extract<31:24>(v3857)
  t396 = extract<23:16>(v3857)
  t397 = extract<15:8>(v3857)
  t398 = extract<63:56>(v3870)
  t399 = extract<55:48>(v3870)
  t400 = extract<47:40>(v3870)
  t401 = extract<39:32>(v3870)
  t402 = extract<31:24>(v3870)
  t403 = extract<23:16>(v3870)
  t404 = extract<15:8>(v3870)
  t405 = extract<63:56>(v3896)
  t406 = extract<55:48>(v3896)
  t407 = extract<47:40>(v3896)
  t408 = extract<39:32>(v3896)
  t409 = extract<31:24>(v3896)
  t410 = extract<23:16>(v3896)
  t411 = extract<15:8>(v3896)
  t412 = extract<63:56>(v3909)
  t413 = extract<55:48>(v3909)
  t414 = extract<47:40>(v3909)
  t415 = extract<39:32>(v3909)
  t416 = extract<31:24>(v3909)
  t417 = extract<23:16>(v3909)
  t418 = extract<15:8>(v3909)
  t419 = extract<63:56>(v3966)
  t420 = extract<55:48>(v3966)
  t421 = extract<47:40>(v3966)
  t422 = extract<39:32>(v3966)
  t423 = extract<31:24>(v3966)
  t424 = extract<23:16>(v3966)
  t425 = extract<15:8>(v3966)
  t426 = extract<63:56>(v3981)
  t427 = extract<55:48>(v3981)
  t428 = extract<47:40>(v3981)
  t429 = extract<39:32>(v3981)
  t430 = extract<31:24>(v3981)
  t431 = extract<23:16>(v3981)
  t432 = extract<15:8>(v3981)
  t433 = ((v5638 == 0) ? 0x1 : 0x0)
  t434 = (extract<31:0>(v5642) & 0x1)
  t435 = extract<63:56>(v5649)
  t436 = extract<55:48>(v5649)
  t437 = extract<47:40>(v5649)
  t438 = extract<39:32>(v5649)
  t439 = extract<31:24>(v5648)
  t440 = extract<23:16>(v5648)
  t441 = extract<15:8>(v5648)
  t442 = extract<63:56>(v5720)
  t443 = extract<55:48>(v5720)
  t444 = extract<47:40>(v5720)
  t445 = extract<39:32>(v5720)
  t446 = extract<31:24>(v5720)
  t447 = extract<23:16>(v5720)
  t448 = extract<15:8>(v5720)
  t449 = (v6098 - v6105)
  t450 = (((v6036 == 1) ? 0x1 : 0x0) & 0x1)
  t451 = zext<?>(v6166)
  t452 = (extract<31:0>(v6124) & v6167)
  t453 = extract<63:56>(v6171)
  t454 = extract<55:48>(v6171)
  t455 = extract<47:40>(v6171)
  t456 = extract<39:32>(v6171)
  t457 = extract<31:24>(v6170)
  t458 = extract<23:16>(v6170)
  t459 = extract<15:8>(v6170)
  t460 = extract<63:56>(v6735)
  t461 = extract<55:48>(v6735)
  t462 = extract<47:40>(v6735)
  t463 = extract<39:32>(v6735)
  t464 = extract<31:24>(v6735)
  t465 = extract<23:16>(v6735)
  t466 = extract<15:8>(v6735)
  t467 = extract<63:56>(v6883)
  t468 = extract<55:48>(v6883)
  t469 = extract<47:40>(v6883)
  t470 = extract<39:32>(v6883)
  t471 = extract<31:24>(v6883)
  t472 = extract<23:16>(v6883)
  t473 = extract<15:8>(v6883)
  t474 = extract<63:56>(v7389)
  t475 = extract<55:48>(v7389)
  t476 = extract<47:40>(v7389)
  t477 = extract<39:32>(v7389)
  t478 = extract<31:24>(v7389)
  t479 = extract<23:16>(v7389)
  t480 = extract<15:8>(v7389)
  t481 = extract<63:56>(v6945)
  t482 = extract<55:48>(v6945)
  t483 = extract<47:40>(v6945)
  t484 = extract<39:32>(v6945)
  t485 = extract<31:24>(v6945)
  t486 = extract<23:16>(v6945)
  t487 = extract<15:8>(v6945)
  t488 = extract<63:56>(v7504)
  t489 = extract<55:48>(v7504)
  t490 = extract<47:40>(v7504)
  t491 = extract<39:32>(v7504)
  t492 = extract<31:24>(v7504)
  t493 = extract<23:16>(v7504)
  t494 = extract<15:8>(v7504)
  t495 = extract<63:56>(v7568)
  t496 = extract<55:48>(v7568)
  t497 = extract<47:40>(v7568)
  t498 = extract<39:32>(v7568)
  t499 = extract<31:24>(v7568)
  t500 = extract<23:16>(v7568)
  t501 = extract<15:8>(v7568)
  t502 = extract<63:56>(v7616)
  t503 = extract<55:48>(v7616)
  t504 = extract<47:40>(v7616)
  t505 = extract<39:32>(v7616)
  t506 = extract<31:24>(v7616)
  t507 = extract<23:16>(v7616)
  t508 = extract<15:8>(v7616)
  t509 = (((v5638 == 0) ? 0x1 : 0x0) & 0xce)
  t510 = zext<?>(v7740)
  t511 = extract<63:56>(v7808)
  t512 = extract<55:48>(v7808)
  t513 = extract<47:40>(v7808)
  t514 = extract<39:32>(v7808)
  t515 = extract<31:24>(v7808)
  t516 = extract<23:16>(v7808)
  t517 = extract<15:8>(v7808)
  t518 = extract<63:56>(v7841)
  t519 = extract<55:48>(v7841)
  t520 = extract<47:40>(v7841)
  t521 = extract<39:32>(v7841)
  t522 = extract<31:24>(v7841)
  t523 = extract<23:16>(v7841)
  t524 = extract<15:8>(v7841)
  t525 = extract<63:56>(v7981)
  t526 = extract<55:48>(v7981)
  t527 = extract<47:40>(v7981)
  t528 = extract<39:32>(v7981)
  t529 = extract<31:24>(v7981)
  t530 = extract<23:16>(v7981)
  t531 = extract<15:8>(v7981)
  t532 = extract<63:56>(v8016)
  t533 = extract<55:48>(v8016)
  t534 = extract<47:40>(v8016)
  t535 = extract<39:32>(v8016)
  t536 = extract<31:24>(v8016)
  t537 = extract<23:16>(v8016)
  t538 = extract<15:8>(v8016)
  t539 = extract<63:56>(v8064)
  t540 = extract<55:48>(v8064)
  t541 = extract<47:40>(v8064)
  t542 = extract<39:32>(v8064)
  t543 = extract<31:24>(v8064)
  t544 = extract<23:16>(v8064)
  t545 = extract<15:8>(v8064)
  t546 = extract<63:56>(v8148)
  t547 = extract<55:48>(v8148)
  t548 = extract<47:40>(v8148)
  t549 = extract<39:32>(v8148)
  t550 = extract<31:24>(v8148)
  t551 = extract<23:16>(v8148)
  t552 = extract<15:8>(v8148)
  t553 = extract<63:56>(v8239)
  t554 = extract<55:48>(v8239)
  t555 = extract<47:40>(v8239)
  t556 = extract<39:32>(v8239)
  t557 = extract<31:24>(v8239)
  t558 = extract<23:16>(v8239)
  t559 = extract<15:8>(v8239)
  t560 = extract<63:56>(v8274)
  t561 = extract<55:48>(v8274)
  t562 = extract<47:40>(v8274)
  t563 = extract<39:32>(v8274)
  t564 = extract<31:24>(v8274)
  t565 = extract<23:16>(v8274)
  t566 = extract<15:8>(v8274)
  t567 = extract<31:0>(v8371)
  t568 = extract<63:56>(v8485)
  t569 = extract<55:48>(v8485)
  t570 = extract<47:40>(v8485)
  t571 = extract<39:32>(v8485)
  t572 = extract<31:24>(v8485)
  t573 = extract<23:16>(v8485)
  t574 = extract<15:8>(v8485)
  t575 = extract<63:56>(v8522)
  t576 = extract<55:48>(v8522)
  t577 = extract<47:40>(v8522)
  t578 = extract<39:32>(v8522)
  t579 = extract<31:24>(v8522)
  t580 = extract<23:16>(v8522)
  t581 = extract<15:8>(v8522)
  t582 = extract<63:56>(v8557)
  t583 = extract<55:48>(v8557)
  t584 = extract<47:40>(v8557)
  t585 = extract<39:32>(v8557)
  t586 = extract<31:24>(v8557)
  t587 = extract<23:16>(v8557)
  t588 = extract<15:8>(v8557)
  t589 = extract<63:56>(v8674)
  t590 = extract<55:48>(v8674)
  t591 = extract<47:40>(v8674)
  t592 = extract<39:32>(v8674)
  t593 = extract<31:24>(v8674)
  t594 = extract<23:16>(v8674)
  t595 = extract<15:8>(v8674)
  t596 = extract<63:56>(v8799)
  t597 = extract<55:48>(v8799)
  t598 = extract<47:40>(v8799)
  t599 = extract<39:32>(v8799)
  t600 = extract<31:24>(v8799)
  t601 = extract<23:16>(v8799)
  t602 = extract<15:8>(v8799)
  t603 = extract<63:56>(v8807)
  t604 = extract<55:48>(v8807)
  t605 = extract<47:40>(v8807)
  t606 = extract<39:32>(v8807)
  t607 = extract<31:24>(v8807)
  t608 = extract<23:16>(v8807)
  t609 = extract<15:8>(v8807)
  t610 = extract<63:56>(v8839)
  t611 = extract<55:48>(v8839)
  t612 = extract<47:40>(v8839)
  t613 = extract<39:32>(v8839)
  t614 = extract<31:24>(v8839)
  t615 = extract<23:16>(v8839)
  t616 = extract<15:8>(v8839)
  t617 = extract<63:56>(v8837)
  t618 = extract<55:48>(v8837)
  t619 = extract<47:40>(v8837)
  t620 = extract<39:32>(v8837)
  t621 = extract<31:24>(v8837)
  t622 = extract<23:16>(v8837)
  t623 = extract<15:8>(v8837)
  t624 = extract<63:56>(v8793)
  t625 = extract<55:48>(v8793)
  t626 = extract<47:40>(v8793)
  t627 = extract<39:32>(v8793)
  t628 = extract<31:24>(v8793)
  t629 = extract<23:16>(v8793)
  t630 = extract<15:8>(v8793)
  t631 = extract<7:0>(v9017)
  t632 = (0x2 * extract<7:0>(v9017))
  t633 = (0x3 * extract<7:0>(v9017))
  t634 = (0x4 * extract<7:0>(v9017))
  t635 = (0x5 * extract<7:0>(v9017))
  t636 = (0x6 * extract<7:0>(v9017))
  t637 = (0x7 * extract<7:0>(v9017))
  t638 = (0x8 * extract<7:0>(v9017))
  t639 = (0x9 * extract<7:0>(v9017))
  t640 = (0xa * extract<7:0>(v9017))
  t641 = (0xb * extract<7:0>(v9017))
  t642 = (0xc * extract<7:0>(v9017))
  t643 = (0xd * extract<7:0>(v9017))
  t644 = (0xe * extract<7:0>(v9017))
  t645 = (0xf * extract<7:0>(v9017))
  t646 = (0x10 * extract<7:0>(v9017))
  t647 = (0x11 * extract<7:0>(v9017))
  t648 = (0x12 * extract<7:0>(v9017))
  t649 = (0x13 * extract<7:0>(v9017))
  t650 = (0x14 * extract<7:0>(v9017))
  t651 = (0x15 * extract<7:0>(v9017))
  t652 = (0x16 * extract<7:0>(v9017))
  t653 = (0x17 * extract<7:0>(v9017))
  t654 = (0x18 * extract<7:0>(v9017))
  t655 = (0x19 * extract<7:0>(v9017))
  t656 = (0x1a * extract<7:0>(v9017))
  t657 = (0x1b * extract<7:0>(v9017))
  t658 = (0x1c * extract<7:0>(v9017))
  t659 = (0x1d * extract<7:0>(v9017))
  t660 = (0x1e * extract<7:0>(v9017))
  t661 = (0x1f * extract<7:0>(v9017))
  t662 = (0x20 * extract<7:0>(v9017))
  t663 = (0x21 * extract<7:0>(v9017))
  t664 = (0x22 * extract<7:0>(v9017))
  t665 = (0x23 * extract<7:0>(v9017))
  t666 = (0x24 * extract<7:0>(v9017))
  t667 = (0x25 * extract<7:0>(v9017))
  t668 = (0x26 * extract<7:0>(v9017))
  t669 = (0x27 * extract<7:0>(v9017))
  t670 = (0x28 * extract<7:0>(v9017))
  t671 = (0x29 * extract<7:0>(v9017))
  t672 = (0x2a * extract<7:0>(v9017))
  t673 = (0x2b * extract<7:0>(v9017))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427aa3f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14050d0c8: mov rbp, rsp
    rbp = v2770;

    // 0x14050d0d2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14050d0dd: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14050d136: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14050d150: mov rdi, rdx
    rdi = v2914;

    // 0x14050d16b: mov rdx, rcx
    rdx = v2938;

    // 0x14050d16e: mov r8, rcx
    r8 = v2938;

    // 0x14050d178: mov rcx, rdx
    rcx = v2944;

    // 0x14050d18b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14050d197: imul rdx, rdi
    rdx = v2975;

    // 0x14050d19e: mov rdi, rsi
    rdi = v2895;

    // 0x14050d1ab: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14050d1c9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14050d1d2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14050d1de: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14050d1ed: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14050d1fc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14050d20b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14050d21a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14050d229: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14050d235: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14050d241: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14050d250: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14050d27a: mov rcx, rdi
    rcx = v3008;

    // 0x14050d375: mov r11, rdx
    r11 = v3477;

    // 0x14050d392: mov r10, rsi
    r10 = v3202;

    // 0x14050d395: xor r10, rdi
    r10 = v3504;

    // 0x14050d39c: mov rcx, r10
    rcx = v3515;

    // 0x14050d3a3: mov rax, r10
    rax = v3515;

    // 0x14050d3cb: mov r10, rsi
    r10 = v3202;

    // 0x14050d3d2: mov rdi, rsi
    rdi = v3202;

    // 0x14050d3d5: xor rdi, rdx
    rdi = v3565;

    // 0x14050d3dc: mov rcx, rdi
    rcx = v3589;

    // 0x14050d3e3: mov rsi, rdi
    rsi = v3589;

    // 0x14050d405: mov rdi, r10
    rdi = v3567;

    // 0x14050d408: xor rdi, r8
    rdi = v3647;

    // 0x14050d40f: mov rcx, rdi
    rcx = v3658;

    // 0x14050d416: mov r10, rdi
    r10 = v3658;

    // 0x14050d444: mov rax, qword ptr [rbp - 0x28]
    rax = v2882;

    // 0x14050d448: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3233;

    // 0x14050d453: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3271;

    // 0x14050d45b: mov r8, qword ptr [rbp - 0x60]
    r8 = v3309;

    // 0x14050d477: mov r9, r11
    r9 = v3485;

    // 0x14050d4b4: or rcx, rdx
    rcx = v3689;

    // 0x14050d4b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3135;

    // 0x14050d4c9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3057;

    // 0x14050d4d1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3122;

    // 0x14050d4dc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3044;

    // 0x14050d4e4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3070;

    // 0x14050d4ec: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3174;

    // 0x14050d4f7: mov r12, rdx
    r12 = v3844;

    // 0x14050d508: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3202;

    // 0x14050d50c: xor rbx, rdx
    rbx = v3926;

    // 0x14050d513: mov rcx, rbx
    rcx = v3937;

    // 0x14050d51a: mov r15, rbx
    r15 = v3937;

    // 0x14050d524: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3148;

    // 0x14050d528: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3755;

    // 0x14050d530: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3161;

    // 0x14050d560: imul r10, rcx
    r10 = v3820;

    // 0x14050d564: mov r9, rcx
    r9 = v4045;

    // 0x14050d56f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2944;

    // 0x14050d583: mov r14, qword ptr [rbp - 0x48]
    r14 = v2914;

    // 0x14050d587: imul rdi, r14
    rdi = v4083;

    // 0x14050d5bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2852;

    // 0x14050d5bf: imul rsi, rbx
    rsi = v4124;

    // 0x14050d5d6: mov r11, qword ptr [rbp - 0x90]
    r11 = v2895;

    // 0x14050d5e9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2882;

    // 0x14050d5f1: add rax, rcx
    rax = v4207;

    // 0x14050d63a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3215;

    // 0x14050d657: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3083;

    // 0x14050d68c: mov r12, rdi
    r12 = v4282;

    // 0x14050d6d5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3791;

    // 0x14050d6e9: imul rcx, r9
    rcx = v4471;

    // 0x14050d70e: imul rdx, r14
    rdx = v4504;

    // 0x14050d742: imul r10, rbx
    r10 = v4543;

    // 0x14050d769: add rax, r9
    rax = v4622;

    // 0x14050d796: imul rcx, r14
    rcx = v4670;

    // 0x14050d7ba: imul rdi, rbx
    rdi = v4709;

    // 0x14050d7ce: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3083;

    // 0x14050d7ff: add r14, r9
    r14 = v4784;

    // 0x14050d83c: mov r15, rdi
    r15 = v4850;

    // 0x14050d849: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3202;

    // 0x14050d84d: xor rdi, r10
    rdi = v4860;

    // 0x14050d854: mov rcx, rdi
    rcx = v4871;

    // 0x14050d85b: mov rdx, rdi
    rdx = v4871;

    // 0x14050d872: mov r12, qword ptr [rbp - 0x58]
    r12 = v4231;

    // 0x14050d876: mov r11, r12
    r11 = v4909;

    // 0x14050d879: xor r11, r9
    r11 = v4907;

    // 0x14050d880: mov rcx, r11
    rcx = v4920;

    // 0x14050d887: mov rdi, r11
    rdi = v4920;

    // 0x14050d8ae: mov r11, r12
    r11 = v4909;

    // 0x14050d8b1: xor r11, r9
    r11 = v4982;

    // 0x14050d8b8: mov rcx, r11
    rcx = v4993;

    // 0x14050d8bf: mov r10, r11
    r10 = v4993;

    // 0x14050d8dd: mov r11, r12
    r11 = v4909;

    // 0x14050d8e0: xor r11, r9
    r11 = v5040;

    // 0x14050d8e7: mov rcx, r11
    rcx = v5051;

    // 0x14050d8ee: mov rbx, r11
    rbx = v5051;

    // 0x14050d91c: mov r10, qword ptr [rbp - 0x28]
    r10 = v2882;

    // 0x14050d976: mov r8, r12
    r8 = v4909;

    // 0x14050d979: xor r8, rsi
    r8 = v5218;

    // 0x14050d980: mov rcx, r8
    rcx = v5229;

    // 0x14050d987: mov r9, r8
    r9 = v5229;

    // 0x14050d9c3: mov r9, rax
    r9 = v5310;

    // 0x14050d9d4: mov r10, qword ptr [rbp - 0x50]
    r10 = v3057;

    // 0x14050d9d8: mov rax, r10
    rax = v5332;

    // 0x14050d9db: xor rax, rsi
    rax = t1;

    // 0x14050d9de: imul rax, rsi
    rax = t2;

    // 0x14050d9e2: mov rcx, rax
    rcx = v5343;

    // 0x14050d9e5: shr rcx, 0x3c
    rcx = t3;

    // 0x14050d9e9: mov rdx, rax
    rdx = v5343;

    // 0x14050d9ec: shr rdx, 0x20
    rdx = t4;

    // 0x14050d9f0: shr rdx, cl
    rdx = t5;

    // 0x14050d9f3: xor rdx, rax
    rdx = t6;

    // 0x14050da00: mov r8, r10
    r8 = v5332;

    // 0x14050da03: xor r8, rdi
    r8 = t7;

    // 0x14050da06: imul r8, rdi
    r8 = t8;

    // 0x14050da0a: mov rcx, r8
    rcx = v5390;

    // 0x14050da0d: shr rcx, 0x3c
    rcx = t9;

    // 0x14050da11: mov rax, r8
    rax = v5390;

    // 0x14050da14: shr rax, 0x20
    rax = t10;

    // 0x14050da18: shr rax, cl
    rax = t11;

    // 0x14050da1b: imul rdx, rsi
    rdx = t12;

    // 0x14050da1f: xor rax, r8
    rax = t13;

    // 0x14050da22: imul rax, rdi
    rax = t14;

    // 0x14050da26: xor rdx, rax
    rdx = t15;

    // 0x14050da33: mov rdi, r10
    rdi = v5332;

    // 0x14050da36: xor rdi, rsi
    rdi = t16;

    // 0x14050da39: imul rdi, rsi
    rdi = t17;

    // 0x14050da3d: mov rcx, rdi
    rcx = v5452;

    // 0x14050da40: shr rcx, 0x3c
    rcx = t18;

    // 0x14050da44: mov r8, rdi
    r8 = v5452;

    // 0x14050da47: shr r8, 0x20
    r8 = t19;

    // 0x14050da4b: shr r8, cl
    r8 = t20;

    // 0x14050da58: xor rcx, rdx
    rcx = t21;

    // 0x14050da5b: xor r8, rdi
    r8 = t22;

    // 0x14050da5e: imul r8, rsi
    r8 = t23;

    // 0x14050da62: xor r8, rax
    r8 = t24;

    // 0x14050da6f: xor rsi, r8
    rsi = t25;

    // 0x14050da72: or rsi, rcx
    rsi = t26;

    // 0x14050da7f: mov rdi, r10
    rdi = v5332;

    // 0x14050da82: xor rdi, rdx
    rdi = t27;

    // 0x14050da85: imul rdi, rdx
    rdi = t28;

    // 0x14050da89: mov rcx, rdi
    rcx = v5535;

    // 0x14050da8c: shr rcx, 0x3c
    rcx = t29;

    // 0x14050da90: mov r8, rdi
    r8 = v5535;

    // 0x14050da93: shr r8, 0x20
    r8 = t30;

    // 0x14050da97: shr r8, cl
    r8 = t31;

    // 0x14050da9a: xor r8, rdi
    r8 = t32;

    // 0x14050da9d: imul r8, rdx
    r8 = t33;

    // 0x14050daa1: xor r8, rax
    r8 = t34;

    // 0x14050daae: xor rcx, r8
    rcx = t35;

    // 0x14050dab1: imul r15, r9
    r15 = v5167;

    // 0x14050dab5: mov r8, qword ptr [rbp - 0x48]
    r8 = v2914;

    // 0x14050dad3: imul rdx, rdi
    rdx = v5608;

    // 0x14050dad7: or rcx, rsi
    rcx = t36;

    // 0x14050dadf: sete cl
    rcx = t37;

    // 0x14050dae6: and ecx, r8d
    rcx = t38;

    // 0x14050dae9: mov rbx, rcx
    rbx = v5649;

    // 0x14050dafa: mov r8, r10
    r8 = v5332;

    // 0x14050dafd: xor r8, rsi
    r8 = t39;

    // 0x14050db00: imul r8, rsi
    r8 = t40;

    // 0x14050db04: mov rcx, r8
    rcx = v5680;

    // 0x14050db07: shr rcx, 0x3c
    rcx = t41;

    // 0x14050db0b: mov rdi, r8
    rdi = v5680;

    // 0x14050db0e: shr rdi, 0x20
    rdi = t42;

    // 0x14050db12: shr rdi, cl
    rdi = t43;

    // 0x14050db15: xor rdi, r8
    rdi = t44;

    // 0x14050db18: imul rdi, rsi
    rdi = t45;

    // 0x14050db1c: xor rdi, rax
    rdi = t46;

    // 0x14050db29: mov rax, rdi
    rax = v5720;

    // 0x14050db2c: sub rax, rdx
    rax = t47;

    // 0x14050db39: add rsi, rax
    rsi = t48;

    // 0x14050db46: mov r9, qword ptr [rbp - 0x88]
    r9 = v3174;

    // 0x14050db4d: mov r8, r9
    r8 = v5768;

    // 0x14050db50: xor r8, rdi
    r8 = t49;

    // 0x14050db53: imul r8, rdi
    r8 = t50;

    // 0x14050db57: mov rcx, r8
    rcx = v5779;

    // 0x14050db5a: shr rcx, 0x3c
    rcx = t51;

    // 0x14050db5e: mov rax, r8
    rax = v5779;

    // 0x14050db61: shr rax, 0x20
    rax = t52;

    // 0x14050db65: shr rax, cl
    rax = t53;

    // 0x14050db68: imul rsi, rbx
    rsi = t54;

    // 0x14050db6c: add rsi, rdx
    rsi = t55;

    // 0x14050db6f: xor rax, r8
    rax = t56;

    // 0x14050db72: imul rax, rdi
    rax = t57;

    // 0x14050db80: mov r8, r9
    r8 = v5768;

    // 0x14050db83: mov r14, r9
    r14 = v5768;

    // 0x14050db86: xor r8, rdi
    r8 = t58;

    // 0x14050db89: imul r8, rdi
    r8 = t59;

    // 0x14050db8d: mov rcx, r8
    rcx = v5844;

    // 0x14050db90: shr rcx, 0x3c
    rcx = t60;

    // 0x14050db94: mov rdx, r8
    rdx = v5844;

    // 0x14050db97: shr rdx, 0x20
    rdx = t61;

    // 0x14050db9b: shr rdx, cl
    rdx = t62;

    // 0x14050db9e: xor rdx, r8
    rdx = t63;

    // 0x14050dba1: imul rdx, rdi
    rdx = t64;

    // 0x14050dba5: xor rax, rdx
    rax = t65;

    // 0x14050dbb2: mov r8, r9
    r8 = v5768;

    // 0x14050dbb5: xor r8, rdi
    r8 = t66;

    // 0x14050dbb8: imul r8, rdi
    r8 = t67;

    // 0x14050dbbc: mov rcx, r8
    rcx = v5902;

    // 0x14050dbbf: shr rcx, 0x3c
    rcx = t68;

    // 0x14050dbc3: mov r9, r8
    r9 = v5902;

    // 0x14050dbc6: shr r9, 0x20
    r9 = t69;

    // 0x14050dbca: shr r9, cl
    r9 = t70;

    // 0x14050dbd7: xor rcx, rax
    rcx = t71;

    // 0x14050dbda: xor r9, r8
    r9 = t72;

    // 0x14050dbdd: imul r9, rdi
    r9 = t73;

    // 0x14050dbe1: xor r9, rdx
    r9 = t74;

    // 0x14050dbee: xor rdi, r9
    rdi = t75;

    // 0x14050dbfc: mov rax, r13
    rax = v2805;

    // 0x14050dc03: mov r10, qword ptr [rbp - 0x18]
    r10 = v2852;

    // 0x14050dc14: sub r13, rsi
    r13 = t76;

    // 0x14050dc1f: imul r13, r8
    r13 = v6006;

    // 0x14050dc23: or rdi, rcx
    rdi = t77;

    // 0x14050dc26: sete bl
    rbx = t78;

    // 0x14050dc33: mov r8, r14
    r8 = v5835;

    // 0x14050dc36: xor r8, rdi
    r8 = t79;

    // 0x14050dc39: imul r8, rdi
    r8 = t80;

    // 0x14050dc3d: mov rcx, r8
    rcx = v6051;

    // 0x14050dc40: shr rcx, 0x3c
    rcx = t81;

    // 0x14050dc44: mov r9, r8
    r9 = v6051;

    // 0x14050dc47: shr r9, 0x20
    r9 = t82;

    // 0x14050dc4b: shr r9, cl
    r9 = t83;

    // 0x14050dc4e: and bl, r10b
    rbx = t84;

    // 0x14050dc51: xor r9, r8
    r9 = t85;

    // 0x14050dc54: imul r9, rdi
    r9 = t86;

    // 0x14050dc58: xor r9, rdx
    r9 = t87;

    // 0x14050dc6a: sete dil
    rdi = t88;

    // 0x14050dc6e: mov r10, rdi
    r10 = v6122;

    // 0x14050dc7b: mov r9, r14
    r9 = v5835;

    // 0x14050dc7e: xor r9, r8
    r9 = t89;

    // 0x14050dc81: imul r9, r8
    r9 = t90;

    // 0x14050dc85: mov rcx, r9
    rcx = v6137;

    // 0x14050dc88: shr rcx, 0x3c
    rcx = t91;

    // 0x14050dc8c: mov rdi, r9
    rdi = v6137;

    // 0x14050dc8f: shr rdi, 0x20
    rdi = t92;

    // 0x14050dc93: shr rdi, cl
    rdi = t93;

    // 0x14050dc96: movzx ecx, bl
    rcx = t94;

    // 0x14050dc99: and r10d, ecx
    r10 = t95;

    // 0x14050dc9c: mov r14, r10
    r14 = v6171;

    // 0x14050dca3: xor rdi, r9
    rdi = t96;

    // 0x14050dca6: imul rdi, r8
    rdi = t97;

    // 0x14050dcaa: xor rdi, rdx
    rdi = t98;

    // 0x14050dcad: sub rdi, rsi
    rdi = t99;

    // 0x14050dcb0: sub rdi, r13
    rdi = t100;

    // 0x14050dcbd: mov r10, r12
    r10 = v4909;

    // 0x14050dcc0: xor r10, r9
    r10 = v6225;

    // 0x14050dcc7: mov rcx, r10
    rcx = v6236;

    // 0x14050dcce: mov r8, r10
    r8 = v6236;

    // 0x14050dce2: add rdx, rdi
    rdx = t101;

    // 0x14050dcf6: mov r10, r12
    r10 = v4909;

    // 0x14050dcf9: mov r15, r12
    r15 = v4909;

    // 0x14050dcfc: xor r10, r9
    r10 = v6286;

    // 0x14050dd03: mov rcx, r10
    rcx = v6299;

    // 0x14050dd0a: mov rdi, r10
    rdi = v6299;

    // 0x14050dd35: mov r9, r12
    r9 = v4909;

    // 0x14050dd38: xor r9, r8
    r9 = v6355;

    // 0x14050dd3f: mov rcx, r9
    rcx = v6366;

    // 0x14050dd46: mov rbx, r9
    rbx = v6366;

    // 0x14050dd67: imul rdx, r14
    rdx = t102;

    // 0x14050dd6d: mov rax, qword ptr [rbp - 0x28]
    rax = v2882;

    // 0x14050dd73: lea r8, [rdx + r13]
    r8 = t103;

    // 0x14050dd77: add r8, rsi
    r8 = t104;

    // 0x14050dd84: sub r9, r8
    r9 = t105;

    // 0x14050dda2: mov r14, r12
    r14 = v4909;

    // 0x14050dda5: xor r14, r10
    r14 = v6483;

    // 0x14050ddac: mov rcx, r14
    rcx = v6494;

    // 0x14050ddb3: mov r12, r14
    r12 = v6494;

    // 0x14050dddd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5118;

    // 0x14050ddf5: mov r12, r10
    r12 = v6572;

    // 0x14050de02: mov r11, r15
    r11 = v6290;

    // 0x14050de05: xor r11, r10
    r11 = v6581;

    // 0x14050de0c: mov rcx, r11
    rcx = v6592;

    // 0x14050de13: mov rbx, r11
    rbx = v6592;

    // 0x14050de2e: mov rcx, rbx
    rcx = v6632;

    // 0x14050de31: sub rcx, rsi
    rcx = t106;

    // 0x14050de34: sub rcx, r13
    rcx = t107;

    // 0x14050de37: sub rcx, rdx
    rcx = t108;

    // 0x14050de3a: sub rcx, r9
    rcx = v6668;

    // 0x14050de47: add rax, rcx
    rax = t109;

    // 0x14050de4a: add r8, qword ptr [rbp - 0xf0]
    r8 = t110;

    // 0x14050de51: add r8, r9
    r8 = v6694;

    // 0x14050de5e: add rcx, r8
    rcx = t111;

    // 0x14050de69: add rcx, rax
    rcx = v6712;

    // 0x14050de70: mov rax, qword ptr [rbp - 0xe8]
    rax = v2983;

    // 0x14050de77: sub rax, r15
    rax = v6754;

    // 0x14050de7a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5310;

    // 0x14050de7e: imul rdx, rax
    rdx = v6756;

    // 0x14050de8c: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x14050de93: lea rcx, [r15 + rdx]
    rcx = v6766;

    // 0x14050de97: sub rdi, rcx
    rdi = t112;

    // 0x14050dea4: add rsi, rdi
    rsi = t113;

    // 0x14050dea7: mov r9, qword ptr [rbp - 0x30]
    r9 = v5616;

    // 0x14050deab: imul rsi, r9
    rsi = v6793;

    // 0x14050deaf: add rdx, rsi
    rdx = t114;

    // 0x14050deb2: sub rax, rdx
    rax = t115;

    // 0x14050deb5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3174;

    // 0x14050debc: sub rdx, rcx
    rdx = t116;

    // 0x14050debf: sub rdx, rsi
    rdx = t117;

    // 0x14050dec2: add rsi, rcx
    rsi = t118;

    // 0x14050dec5: mov rcx, rax
    rcx = v6815;

    // 0x14050dec8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5649;

    // 0x14050decc: imul rcx, rdi
    rcx = t119;

    // 0x14050ded0: sub rdx, rcx
    rdx = t120;

    // 0x14050ded3: sub rax, rcx
    rax = t121;

    // 0x14050ded6: add rsi, rcx
    rsi = t122;

    // 0x14050ded9: mov r15, qword ptr [rbp - 0x18]
    r15 = v6171;

    // 0x14050dedd: or r15, qword ptr [rbp - 0x40]
    r15 = t123;

    // 0x14050dee1: imul rdx, r15
    rdx = t124;

    // 0x14050deec: sub rax, rdx
    rax = t125;

    // 0x14050deef: add rsi, rdx
    rsi = t126;

    // 0x14050def2: mov rcx, r12
    rcx = v6579;

    // 0x14050def5: or rcx, qword ptr [rbp - 0x50]
    rcx = v6457;

    // 0x14050df01: add rsi, rax
    rsi = v6913;

    // 0x14050df11: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3029;

    // 0x14050df18: sub rax, r13
    rax = t127;

    // 0x14050df25: add rcx, rax
    rcx = t128;

    // 0x14050df28: mov r8, rdi
    r8 = v6851;

    // 0x14050df2b: or r8, r9
    r8 = t129;

    // 0x14050df2e: imul r8, rcx
    r8 = t130;

    // 0x14050df32: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3109;

    // 0x14050df39: mov rcx, r9
    rcx = v6995;

    // 0x14050df4a: mov rax, rcx
    rax = v6999;

    // 0x14050df50: mov rdi, rax
    rdi = v7010;

    // 0x14050df76: add rax, rdi
    rax = v7015;

    // 0x14050df7b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5150;

    // 0x14050dfb4: mov rcx, rax
    rcx = v7051;

    // 0x14050dfc0: mov r11, rax
    r11 = v7051;

    // 0x14050dff7: mov rbx, rax
    rbx = v7051;

    // 0x14050e036: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x14050e03d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6735;

    // 0x14050e069: lea rax, [r8 + r13]
    rax = t131;

    // 0x14050e06d: mov rcx, r14
    rcx = v7453;

    // 0x14050e070: sub rcx, rax
    rcx = t132;

    // 0x14050e073: imul rcx, r15
    rcx = t133;

    // 0x14050e077: add rax, rcx
    rax = t134;

    // 0x14050e07a: add rcx, r8
    rcx = t135;

    // 0x14050e07d: neg rcx
    rcx = t136;

    // 0x14050e085: add rcx, rax
    rcx = v7476;

    // 0x14050e08c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3187;

    // 0x14050e093: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3044;

    // 0x14050e097: sub rcx, rsi
    rcx = t137;

    // 0x14050e09a: mov al, byte ptr [rbp - 0xa0]
    rax = t138;

    // 0x14050e0a4: or al, dil
    rax = t139;

    // 0x14050e0af: or r8, qword ptr [rbp - 0x10]
    r8 = v7548;

    // 0x14050e0b3: mov rax, rcx
    rax = v7527;

    // 0x14050e0b6: imul rax, r8
    rax = v7562;

    // 0x14050e0ba: add rax, rsi
    rax = t140;

    // 0x14050e0c1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3096;

    // 0x14050e0c8: mov rax, qword ptr [rbp - 0x80]
    rax = v3070;

    // 0x14050e0cc: sub rax, rcx
    rax = t141;

    // 0x14050e0cf: imul rax, r8
    rax = v7591;

    // 0x14050e0d3: mov r9, r8
    r9 = v7555;

    // 0x14050e0dd: add rax, rcx
    rax = t142;

    // 0x14050e0e7: mov r8, rdx
    r8 = v7387;

    // 0x14050e0f4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2895;

    // 0x14050e127: imul rcx, r9
    rcx = v7647;

    // 0x14050e157: mov cl, byte ptr [rbp - 2]
    rcx = t143;

    // 0x14050e15a: or cl, al
    rcx = t143;

    // 0x14050e15c: and cl, dl
    rcx = t144;

    // 0x14050e15e: movzx ebx, cl
    rbx = t145;

    // 0x14050e161: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6014;

    // 0x14050e165: or rbx, rdi
    rbx = t146;

    // 0x14050e172: mov r9, qword ptr [rbp - 0x20]
    r9 = v5310;

    // 0x14050e176: imul rax, r9
    rax = v7753;

    // 0x14050e187: mov r13, qword ptr [rbp - 0x30]
    r13 = v5616;

    // 0x14050e18b: imul rdx, r13
    rdx = v7763;

    // 0x14050e1a3: mov r11, qword ptr [rbp - 0x48]
    r11 = v5649;

    // 0x14050e1a7: imul rdx, r11
    rdx = t147;

    // 0x14050e1af: sub rax, rdx
    rax = t148;

    // 0x14050e1bc: add r8, rax
    r8 = t149;

    // 0x14050e1bf: imul r8, rdi
    r8 = v7833;

    // 0x14050e1c7: or rdi, r13
    rdi = v7744;

    // 0x14050e1ca: mov rcx, rsi
    rcx = v7523;

    // 0x14050e1cd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3202;

    // 0x14050e1d1: sub rcx, rdx
    rcx = v7863;

    // 0x14050e1de: imul r12, r9
    r12 = v7875;

    // 0x14050e1e2: mov rsi, r9
    rsi = v7755;

    // 0x14050e1e5: imul rsi, rcx
    rsi = v7867;

    // 0x14050e1e9: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3135;

    // 0x14050e1f0: xor r10, r15
    r10 = t150;

    // 0x14050e1f3: add rdx, rsi
    rdx = v7883;

    // 0x14050e1f6: sub r10, rdx
    r10 = t151;

    // 0x14050e1f9: imul r10, r13
    r10 = v7904;

    // 0x14050e1fd: add rsi, r10
    rsi = t152;

    // 0x14050e200: sub rcx, rsi
    rcx = t153;

    // 0x14050e203: add r10, rdx
    r10 = t154;

    // 0x14050e206: or rdi, r11
    rdi = t155;

    // 0x14050e209: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6171;

    // 0x14050e20d: or rdi, rsi
    rdi = t156;

    // 0x14050e210: or rbx, rsi
    rbx = t157;

    // 0x14050e213: sub rax, r8
    rax = t158;

    // 0x14050e220: add r9, rax
    r9 = t159;

    // 0x14050e223: imul r9, rsi
    r9 = t160;

    // 0x14050e22b: sub rax, r9
    rax = t161;

    // 0x14050e238: add rsi, rax
    rsi = t162;

    // 0x14050e23b: mov r8, qword ptr [rbp - 0x38]
    r8 = v6923;

    // 0x14050e23f: or rbx, r8
    rbx = v7956;

    // 0x14050e246: mov r13, rcx
    r13 = v7924;

    // 0x14050e249: imul r13, r11
    r13 = t163;

    // 0x14050e24d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4231;

    // 0x14050e256: sub rdx, r10
    rdx = t164;

    // 0x14050e259: sub rdx, r13
    rdx = t165;

    // 0x14050e25c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6883;

    // 0x14050e263: imul rdx, rbx
    rdx = t166;

    // 0x14050e26b: sub rcx, r13
    rcx = t167;

    // 0x14050e26e: sub rcx, rdx
    rcx = t168;

    // 0x14050e284: or r8, rdi
    r8 = v7949;

    // 0x14050e291: imul rdx, r8
    rdx = t169;

    // 0x14050e29f: add rcx, rdx
    rcx = t170;

    // 0x14050e2a2: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t171;

    // 0x14050e2aa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x14050e2b8: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3109;

    // 0x14050e2bf: sub r14, r11
    r14 = v7453;

    // 0x14050e2c2: imul r14, rbx
    r14 = t172;

    // 0x14050e2d8: sub rcx, r11
    rcx = v8181;

    // 0x14050e2db: sub rcx, r14
    rcx = t173;

    // 0x14050e2e8: add rdx, rcx
    rdx = t174;

    // 0x14050e2f0: add rdx, r14
    rdx = v8175;

    // 0x14050e2f3: lea rcx, [rdx + r11]
    rcx = v8215;

    // 0x14050e2f7: neg rdx
    rdx = t175;

    // 0x14050e2fa: mov r8, qword ptr [rbp - 0x10]
    r8 = v6579;

    // 0x14050e302: add rdx, rcx
    rdx = v8223;

    // 0x14050e30c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2983;

    // 0x14050e313: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3122;

    // 0x14050e31a: sub rdx, rcx
    rdx = t176;

    // 0x14050e31d: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v8262;

    // 0x14050e325: add rdx, rcx
    rdx = t177;

    // 0x14050e33d: imul rdx, r15
    rdx = t178;

    // 0x14050e341: imul rdi, r15
    rdi = t179;

    // 0x14050e34f: mov r14, rdi
    r14 = v8301;

    // 0x14050e352: imul r14, rbx
    r14 = t180;

    // 0x14050e356: add r14, rdx
    r14 = t181;

    // 0x14050e359: imul rdi, rcx
    rdi = t182;

    // 0x14050e371: or rax, r9
    rax = v8332;

    // 0x14050e37e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3029;

    // 0x14050e385: and rcx, rdx
    rcx = t183;

    // 0x14050e388: shr rdx, 0x25
    rdx = t184;

    // 0x14050e38f: lea esi, [rax + rdx]
    rsi = t185;

    // 0x14050e394: sub esi, eax
    rsi = t185;

    // 0x14050e396: shl rsi, 0x25
    rsi = t186;

    // 0x14050e39a: or rcx, rsi
    rcx = t187;

    // 0x14050e3a7: imul rax, rcx
    rax = t188;

    // 0x14050e3af: imul rcx, r15
    rcx = t189;

    // 0x14050e3b3: add rcx, rdi
    rcx = t190;

    // 0x14050e3b6: add rax, rcx
    rax = t191;

    // 0x14050e3b9: imul rbx, r15
    rbx = t192;

    // 0x14050e3bd: add rbx, rdi
    rbx = t193;

    // 0x14050e3c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6457;

    // 0x14050e3c8: add r14, rax
    r14 = v8313;

    // 0x14050e3cb: sub rbx, rax
    rbx = v8449;

    // 0x14050e3ce: mov rdi, r8
    rdi = v8233;

    // 0x14050e3d5: add rbx, r14
    rbx = v8463;

    // 0x14050e3d8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x14050e3e6: mov rax, qword ptr [rbp - 0x88]
    rax = v3174;

    // 0x14050e3ed: sub rax, r11
    rax = v8506;

    // 0x14050e3f0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8016;

    // 0x14050e3f4: imul rdx, rax
    rdx = t194;

    // 0x14050e3f8: add rdx, r11
    rdx = v8518;

    // 0x14050e402: add r10, r13
    r10 = t195;

    // 0x14050e405: add r10, qword ptr [rbp - 0x58]
    r10 = t196;

    // 0x14050e409: add r10, qword ptr [rbp - 0xb8]
    r10 = v8549;

    // 0x14050e417: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4953;

    // 0x14050e41b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5720;

    // 0x14050e422: sub rdx, rcx
    rdx = t197;

    // 0x14050e42f: add rax, rdx
    rax = t198;

    // 0x14050e432: imul rax, qword ptr [rbp - 0x48]
    rax = t199;

    // 0x14050e437: add rax, rcx
    rax = t200;

    // 0x14050e444: sub rcx, rax
    rcx = t201;

    // 0x14050e44b: add rcx, rax
    rcx = v8602;

    // 0x14050e44e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6632;

    // 0x14050e455: sub rdx, rcx
    rdx = t202;

    // 0x14050e462: add rax, rdx
    rax = t203;

    // 0x14050e469: add rcx, qword ptr [rbp - 0xf0]
    rcx = t204;

    // 0x14050e47a: add rdx, rcx
    rdx = t205;

    // 0x14050e47d: add rdx, rax
    rdx = v8666;

    // 0x14050e492: add r12, qword ptr [rbp - 0x78]
    r12 = t206;

    // 0x14050e496: add r12, qword ptr [rbp - 0x70]
    r12 = t207;

    // 0x14050e49a: add r12, qword ptr [rbp - 0x68]
    r12 = t208;

    // 0x14050e49e: add r12, qword ptr [rbp - 0x20]
    r12 = v8725;

    // 0x14050e4ac: add rax, r12
    rax = t209;

    // 0x14050e4af: add rax, qword ptr [rbp - 0x28]
    rax = t210;

    // 0x14050e4b3: mov r12, r8
    r12 = v8493;

    // 0x14050e4bd: pop rbp
    rbp = v2057;

    // 0x1403d0cdc: mov rsp, r12
    rsp = v8759;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6945;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7504;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7568;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7616;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8148;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8239;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8274;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8485;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8522;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8557;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025f99: mov rsi, rcx
    rsi = v8787;

    // 0x140025fa6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025fb0: mov r10, rdx
    r10 = v8843;

    // 0x140025fb3: imul r10, r9
    r10 = t211;

    // 0x140025fb7: mov rbx, r10
    rbx = v8929;

    // 0x140025fba: shr rbx, 0x20
    rbx = t212;

    // 0x140025fbe: mov rcx, r10
    rcx = v8929;

    // 0x140025fc1: shr rcx, 0x3c
    rcx = t213;

    // 0x140025fc5: shr rbx, cl
    rbx = t214;

    // 0x140025fc8: xor rbx, r10
    rbx = t215;

    // 0x140025fcb: imul rbx, r9
    rbx = t216;

    // 0x140025fcf: xor rbx, rdx
    rbx = t217;

    // 0x140025fd5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025fe8: imul rcx, rbx
    rcx = t218;

    // 0x140025ff6: xor rdi, rdx
    rdi = t219;

    // 0x140025ff9: xor rdi, rcx
    rdi = t220;

    // 0x140025ffc: imul rbx, rax
    rbx = t221;

    // 0x140026007: sub rax, rbx
    rax = t222;

    // 0x14002600a: mov rcx, rdi
    rcx = v9004;

    // 0x14002600d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x140453eb3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427aa407: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427aa418: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14050d0c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14050d0d6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0x15;
    *(uint8_t*)0x7fff001fed45 = 0x69;
    *(uint8_t*)0x7fff001fed44 = 0xea;
    *(uint8_t*)0x7fff001fed43 = 0xe2;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14050d0ef: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3a9cd4863122f17b;

    // 0x14050d0f2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14050d100: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5b69c31aa436755;

    // 0x14050d116: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4402fa7006d4bd8;

    // 0x14050d11c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x14050d12c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5b69c31aa436756;

    // 0x14050d132: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2882;

    // 0x14050d14a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3a9cd4863122f17c;

    // 0x14050d153: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2914;

    // 0x14050d174: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2944;

    // 0x14050d190: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t307;
    *(uint8_t*)0x7fff001fed4e = t308;
    *(uint8_t*)0x7fff001fed4d = t309;
    *(uint8_t*)0x7fff001fed4c = t310;
    *(uint8_t*)0x7fff001fed4b = t311;
    *(uint8_t*)0x7fff001fed4a = t312;
    *(uint8_t*)0x7fff001fed49 = t313;
    *(uint64_t*)0x7fff001fed48 = v2983;

    // 0x14050d1a1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x14050d1b0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t314;
    *(uint8_t*)0x7fff001fed76 = t315;
    *(uint8_t*)0x7fff001fed75 = t316;
    *(uint8_t*)0x7fff001fed74 = t317;
    *(uint8_t*)0x7fff001fed73 = t318;
    *(uint8_t*)0x7fff001fed72 = t319;
    *(uint8_t*)0x7fff001fed71 = t320;
    *(uint64_t*)0x7fff001fed70 = v3029;

    // 0x14050d1c5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3044;

    // 0x14050d1ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t321;
    *(uint8_t*)0x7fff001fede6 = t322;
    *(uint8_t*)0x7fff001fede5 = t323;
    *(uint8_t*)0x7fff001fede4 = t324;
    *(uint8_t*)0x7fff001fede3 = t325;
    *(uint8_t*)0x7fff001fede2 = t326;
    *(uint8_t*)0x7fff001fede1 = t327;
    *(uint64_t*)0x7fff001fede0 = v3057;

    // 0x14050d1da: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t328;
    *(uint8_t*)0x7fff001fedb6 = t329;
    *(uint8_t*)0x7fff001fedb5 = t330;
    *(uint8_t*)0x7fff001fedb4 = t331;
    *(uint8_t*)0x7fff001fedb3 = t332;
    *(uint8_t*)0x7fff001fedb2 = t333;
    *(uint8_t*)0x7fff001fedb1 = t334;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x14050d1e6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3083;

    // 0x14050d1f5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t335;
    *(uint8_t*)0x7fff001fed66 = t336;
    *(uint8_t*)0x7fff001fed65 = t337;
    *(uint8_t*)0x7fff001fed64 = t338;
    *(uint8_t*)0x7fff001fed63 = t339;
    *(uint8_t*)0x7fff001fed62 = t340;
    *(uint8_t*)0x7fff001fed61 = t341;
    *(uint64_t*)0x7fff001fed60 = v3096;

    // 0x14050d204: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3109;

    // 0x14050d213: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t342;
    *(uint8_t*)0x7fff001fed56 = t343;
    *(uint8_t*)0x7fff001fed55 = t344;
    *(uint8_t*)0x7fff001fed54 = t345;
    *(uint8_t*)0x7fff001fed53 = t346;
    *(uint8_t*)0x7fff001fed52 = t347;
    *(uint8_t*)0x7fff001fed51 = t348;
    *(uint64_t*)0x7fff001fed50 = v3122;

    // 0x14050d222: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v3135;

    // 0x14050d231: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t356;
    *(uint8_t*)0x7fff001fedde = t357;
    *(uint8_t*)0x7fff001feddd = t358;
    *(uint8_t*)0x7fff001feddc = t359;
    *(uint8_t*)0x7fff001feddb = t360;
    *(uint8_t*)0x7fff001fedda = t361;
    *(uint8_t*)0x7fff001fedd9 = t362;
    *(uint64_t*)0x7fff001fedd8 = v3148;

    // 0x14050d23d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3161;

    // 0x14050d249: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t370;
    *(uint8_t*)0x7fff001fedae = t371;
    *(uint8_t*)0x7fff001fedad = t372;
    *(uint8_t*)0x7fff001fedac = t373;
    *(uint8_t*)0x7fff001fedab = t374;
    *(uint8_t*)0x7fff001fedaa = t375;
    *(uint8_t*)0x7fff001feda9 = t376;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x14050d258: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t377;
    *(uint8_t*)0x7fff001fed7e = t378;
    *(uint8_t*)0x7fff001fed7d = t379;
    *(uint8_t*)0x7fff001fed7c = t380;
    *(uint8_t*)0x7fff001fed7b = t381;
    *(uint8_t*)0x7fff001fed7a = t382;
    *(uint8_t*)0x7fff001fed79 = t383;
    *(uint64_t*)0x7fff001fed78 = v3187;

    // 0x14050d290: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3233;

    // 0x14050d2b4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x14050d2d5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3309;

    // 0x14050d2e9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14050d347: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3215;

    // 0x14050d3ce: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x14050d3f7: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3625;

    // 0x14050d473: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3755;

    // 0x14050d49d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3791;

    // 0x14050d4c5: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t384;
    *(uint8_t*)0x7fff001fed36 = t385;
    *(uint8_t*)0x7fff001fed35 = t386;
    *(uint8_t*)0x7fff001fed34 = t387;
    *(uint8_t*)0x7fff001fed33 = t388;
    *(uint8_t*)0x7fff001fed32 = t389;
    *(uint8_t*)0x7fff001fed31 = t390;
    *(uint64_t*)0x7fff001fed30 = v3842;

    // 0x14050d4cd: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t391;
    *(uint8_t*)0x7fff001fed36 = t392;
    *(uint8_t*)0x7fff001fed35 = t393;
    *(uint8_t*)0x7fff001fed34 = t394;
    *(uint8_t*)0x7fff001fed33 = t395;
    *(uint8_t*)0x7fff001fed32 = t396;
    *(uint8_t*)0x7fff001fed31 = t397;
    *(uint64_t*)0x7fff001fed30 = v3857;

    // 0x14050d4d8: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t398;
    *(uint8_t*)0x7fff001fed36 = t399;
    *(uint8_t*)0x7fff001fed35 = t400;
    *(uint8_t*)0x7fff001fed34 = t401;
    *(uint8_t*)0x7fff001fed33 = t402;
    *(uint8_t*)0x7fff001fed32 = t403;
    *(uint8_t*)0x7fff001fed31 = t404;
    *(uint64_t*)0x7fff001fed30 = v3870;

    // 0x14050d4e0: mov qword ptr [r12 + rdx], rcx
    *(uint64_t*)0x7fff001fed30 = v3883;

    // 0x14050d4e8: mov qword ptr [r15 + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t405;
    *(uint8_t*)0x7fff001fed36 = t406;
    *(uint8_t*)0x7fff001fed35 = t407;
    *(uint8_t*)0x7fff001fed34 = t408;
    *(uint8_t*)0x7fff001fed33 = t409;
    *(uint8_t*)0x7fff001fed32 = t410;
    *(uint8_t*)0x7fff001fed31 = t411;
    *(uint64_t*)0x7fff001fed30 = v3896;

    // 0x14050d4f3: mov qword ptr [rbx + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t412;
    *(uint8_t*)0x7fff001fed36 = t413;
    *(uint8_t*)0x7fff001fed35 = t414;
    *(uint8_t*)0x7fff001fed34 = t415;
    *(uint8_t*)0x7fff001fed33 = t416;
    *(uint8_t*)0x7fff001fed32 = t417;
    *(uint8_t*)0x7fff001fed31 = t418;
    *(uint64_t*)0x7fff001fed30 = v3909;

    // 0x14050d52c: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed37 = t419;
    *(uint8_t*)0x7fff001fed36 = t420;
    *(uint8_t*)0x7fff001fed35 = t421;
    *(uint8_t*)0x7fff001fed34 = t422;
    *(uint8_t*)0x7fff001fed33 = t423;
    *(uint8_t*)0x7fff001fed32 = t424;
    *(uint8_t*)0x7fff001fed31 = t425;
    *(uint64_t*)0x7fff001fed30 = v3966;

    // 0x14050d534: mov qword ptr [r9 + r12], rcx
    *(uint8_t*)0x7fff001fed37 = t426;
    *(uint8_t*)0x7fff001fed36 = t427;
    *(uint8_t*)0x7fff001fed35 = t428;
    *(uint8_t*)0x7fff001fed34 = t429;
    *(uint8_t*)0x7fff001fed33 = t430;
    *(uint8_t*)0x7fff001fed32 = t431;
    *(uint8_t*)0x7fff001fed31 = t432;
    *(uint64_t*)0x7fff001fed30 = v3981;

    // 0x14050d54d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050d567: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4045;

    // 0x14050d602: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4231;

    // 0x14050d646: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fed30 = v4274;

    // 0x14050d678: mov qword ptr [rcx + r12], rax
    *(uint64_t*)0x7fff001fed30 = v4342;

    // 0x14050d6bc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4412;

    // 0x14050d6c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4431;

    // 0x14050d899: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x1a;
    *(uint8_t*)0x7fff001fedd6 = 0xfe;
    *(uint8_t*)0x7fff001fedd5 = 0x6;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0xb5;
    *(uint8_t*)0x7fff001fedd2 = 0xed;
    *(uint8_t*)0x7fff001fedd1 = 0x14;
    *(uint64_t*)0x7fff001fedd0 = v4953;

    // 0x14050d924: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5118;

    // 0x14050d937: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5150;

    // 0x14050d99b: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4796;

    // 0x14050d9b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b32e42f103a79dc;

    // 0x14050d9c6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5310;

    // 0x14050dacf: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5616;

    // 0x14050dae2: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t433;
    *(uint8_t*)0x7fff001fee2e = t433;

    // 0x14050dae6: and ecx, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x14050daec: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t435;
    *(uint8_t*)0x7fff001fedee = t436;
    *(uint8_t*)0x7fff001feded = t437;
    *(uint8_t*)0x7fff001fedec = t438;
    *(uint8_t*)0x7fff001fedeb = t439;
    *(uint8_t*)0x7fff001fedea = t440;
    *(uint8_t*)0x7fff001fede9 = t441;
    *(uint64_t*)0x7fff001fede8 = v5649;

    // 0x14050db1f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v5720;

    // 0x14050dbf6: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xce;

    // 0x14050dbff: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x14050dc1b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6014;

    // 0x14050dc67: cmp r9, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x14050dc96: movzx ecx, bl
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x14050dc99: and r10d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x14050dc9f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v6171;

    // 0x14050dd8a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6457;

    // 0x14050ddd3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcef52ba0f1844b07;

    // 0x14050de27: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x27;
    *(uint8_t*)0x7fff001fed1e = 0xb5;
    *(uint8_t*)0x7fff001fed1d = 0xeb;
    *(uint8_t*)0x7fff001fed1c = 0xb4;
    *(uint8_t*)0x7fff001fed1b = 0x17;
    *(uint8_t*)0x7fff001fed1a = 0x13;
    *(uint8_t*)0x7fff001fed19 = 0x13;
    *(uint64_t*)0x7fff001fed18 = v6632;

    // 0x14050de61: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6579;

    // 0x14050de6c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v6735;

    // 0x14050dee5: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t467;
    *(uint8_t*)0x7fff001fed2e = t468;
    *(uint8_t*)0x7fff001fed2d = t469;
    *(uint8_t*)0x7fff001fed2c = t470;
    *(uint8_t*)0x7fff001fed2b = t471;
    *(uint8_t*)0x7fff001fed2a = t472;
    *(uint8_t*)0x7fff001fed29 = t473;
    *(uint64_t*)0x7fff001fed28 = v6883;

    // 0x14050def9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6923;

    // 0x14050df82: movups xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x53;
    *(uint8_t*)0x7fff001fed36 = 0xce;
    *(uint8_t*)0x7fff001fed35 = 0xda;
    *(uint8_t*)0x7fff001fed34 = 0x87;
    *(uint8_t*)0x7fff001fed33 = 0x21;
    *(uint8_t*)0x7fff001fed32 = 0x7d;
    *(uint8_t*)0x7fff001fed31 = 0xf2;
    *(uint128_t*)0x7fff001fed30 = 0x53ceda87217df260;

    // 0x14050dfd1: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050dfd8: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x3e5a3a;

    // 0x14050e017: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050e027: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050e034: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xdaac5f;

    // 0x14050e041: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v7389;

    // 0x14050e044: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x14050e088: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
    *(uint64_t*)0x7fff001fee70 = v7504;

    // 0x14050e0bd: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t495;
    *(uint8_t*)0x7fff001fee8e = t496;
    *(uint8_t*)0x7fff001fee8d = t497;
    *(uint8_t*)0x7fff001fee8c = t498;
    *(uint8_t*)0x7fff001fee8b = t499;
    *(uint8_t*)0x7fff001fee8a = t500;
    *(uint8_t*)0x7fff001fee89 = t501;
    *(uint64_t*)0x7fff001fee88 = v7568;

    // 0x14050e0d6: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7555;

    // 0x14050e0e0: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t502;
    *(uint8_t*)0x7fff001feece = t503;
    *(uint8_t*)0x7fff001feecd = t504;
    *(uint8_t*)0x7fff001feecc = t505;
    *(uint8_t*)0x7fff001feecb = t506;
    *(uint8_t*)0x7fff001feeca = t507;
    *(uint8_t*)0x7fff001feec9 = t508;
    *(uint64_t*)0x7fff001feec8 = v7616;

    // 0x14050e12e: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7675;

    // 0x14050e15e: movzx ebx, cl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x14050e18f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x57;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xa9;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0x5e;
    *(uint8_t*)0x7fff001fedb1 = 0x78;
    *(uint64_t*)0x7fff001fedb0 = v7773;

    // 0x14050e1ab: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v7808;

    // 0x14050e1c3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t518;
    *(uint8_t*)0x7fff001fedc6 = t519;
    *(uint8_t*)0x7fff001fedc5 = t520;
    *(uint8_t*)0x7fff001fedc4 = t521;
    *(uint8_t*)0x7fff001fedc3 = t522;
    *(uint8_t*)0x7fff001fedc2 = t523;
    *(uint8_t*)0x7fff001fedc1 = t524;
    *(uint64_t*)0x7fff001fedc0 = v7841;

    // 0x14050e227: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t525;
    *(uint8_t*)0x7fff001fedce = t526;
    *(uint8_t*)0x7fff001fedcd = t527;
    *(uint8_t*)0x7fff001fedcc = t528;
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint64_t*)0x7fff001fedc8 = v7981;

    // 0x14050e242: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t532;
    *(uint8_t*)0x7fff001fee1e = t533;
    *(uint8_t*)0x7fff001fee1d = t534;
    *(uint8_t*)0x7fff001fee1c = t535;
    *(uint8_t*)0x7fff001fee1b = t536;
    *(uint8_t*)0x7fff001fee1a = t537;
    *(uint8_t*)0x7fff001fee19 = t538;
    *(uint64_t*)0x7fff001fee18 = v8016;

    // 0x14050e267: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t539;
    *(uint8_t*)0x7fff001fedde = t540;
    *(uint8_t*)0x7fff001feddd = t541;
    *(uint8_t*)0x7fff001feddc = t542;
    *(uint8_t*)0x7fff001feddb = t543;
    *(uint8_t*)0x7fff001fedda = t544;
    *(uint8_t*)0x7fff001fedd9 = t545;
    *(uint64_t*)0x7fff001fedd8 = v8064;

    // 0x14050e275: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8095;

    // 0x14050e280: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8110;

    // 0x14050e2b1: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v8148;

    // 0x14050e305: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v8239;

    // 0x14050e328: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v8274;

    // 0x14050e38f: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t567;

    // 0x14050e3df: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t568;
    *(uint8_t*)0x7fff001fef46 = t569;
    *(uint8_t*)0x7fff001fef45 = t570;
    *(uint8_t*)0x7fff001fef44 = t571;
    *(uint8_t*)0x7fff001fef43 = t572;
    *(uint8_t*)0x7fff001fef42 = t573;
    *(uint8_t*)0x7fff001fef41 = t574;
    *(uint64_t*)0x7fff001fef40 = v8485;

    // 0x14050e3fb: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v8522;

    // 0x14050e410: mov qword ptr [r8 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v8557;

    // 0x14050e480: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t589;
    *(uint8_t*)0x7fff001fefde = t590;
    *(uint8_t*)0x7fff001fefdd = t591;
    *(uint8_t*)0x7fff001fefdc = t592;
    *(uint8_t*)0x7fff001fefdb = t593;
    *(uint8_t*)0x7fff001fefda = t594;
    *(uint8_t*)0x7fff001fefd9 = t595;
    *(uint64_t*)0x7fff001fefd8 = v8674;

    // 0x1403d0cdf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1403d0ce4;

    // 0x1403d0cec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x1403d0cf0;

    // 0x140025f90: push r14
    *(uint8_t*)0x7fff001feff7 = t596;
    *(uint8_t*)0x7fff001feff6 = t597;
    *(uint8_t*)0x7fff001feff5 = t598;
    *(uint8_t*)0x7fff001feff4 = t599;
    *(uint8_t*)0x7fff001feff3 = t600;
    *(uint8_t*)0x7fff001feff2 = t601;
    *(uint8_t*)0x7fff001feff1 = t602;
    *(uint64_t*)0x7fff001feff0 = v8799;

    // 0x140025f92: push rsi
    *(uint8_t*)0x7fff001fefef = t603;
    *(uint8_t*)0x7fff001fefee = t604;
    *(uint8_t*)0x7fff001fefed = t605;
    *(uint8_t*)0x7fff001fefec = t606;
    *(uint8_t*)0x7fff001fefeb = t607;
    *(uint8_t*)0x7fff001fefea = t608;
    *(uint8_t*)0x7fff001fefe9 = t609;
    *(uint64_t*)0x7fff001fefe8 = v8807;

    // 0x140025f93: push rdi
    *(uint8_t*)0x7fff001fefe7 = t610;
    *(uint8_t*)0x7fff001fefe6 = t611;
    *(uint8_t*)0x7fff001fefe5 = t612;
    *(uint8_t*)0x7fff001fefe4 = t613;
    *(uint8_t*)0x7fff001fefe3 = t614;
    *(uint8_t*)0x7fff001fefe2 = t615;
    *(uint8_t*)0x7fff001fefe1 = t616;
    *(uint64_t*)0x7fff001fefe0 = v8839;

    // 0x140025f94: push rbx
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v8837;

    // 0x140025fd2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7 = t624;
    *(uint8_t*)0x6 = t625;
    *(uint8_t*)0x5 = t626;
    *(uint8_t*)0x4 = t627;
    *(uint8_t*)0x3 = t628;
    *(uint8_t*)0x2 = t629;
    *(uint8_t*)0x1 = t630;
    *(uint64_t*)0x0 = v8793;

    // 0x14002600d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x14002600f;

    // 0x51f982f1c847ce0b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t631;
    *(uint8_t*)0x51f982f1c847ce0b = t631;

    // 0x51f982f1c847ce0d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t632;
    *(uint8_t*)0x51f982f1c847ce0b = t632;

    // 0x51f982f1c847ce0f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t633;
    *(uint8_t*)0x51f982f1c847ce0b = t633;

    // 0x51f982f1c847ce11: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t634;
    *(uint8_t*)0x51f982f1c847ce0b = t634;

    // 0x51f982f1c847ce13: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t635;
    *(uint8_t*)0x51f982f1c847ce0b = t635;

    // 0x51f982f1c847ce15: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t636;
    *(uint8_t*)0x51f982f1c847ce0b = t636;

    // 0x51f982f1c847ce17: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t637;
    *(uint8_t*)0x51f982f1c847ce0b = t637;

    // 0x51f982f1c847ce19: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t638;
    *(uint8_t*)0x51f982f1c847ce0b = t638;

    // 0x51f982f1c847ce1b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t639;
    *(uint8_t*)0x51f982f1c847ce0b = t639;

    // 0x51f982f1c847ce1d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t640;
    *(uint8_t*)0x51f982f1c847ce0b = t640;

    // 0x51f982f1c847ce1f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t641;
    *(uint8_t*)0x51f982f1c847ce0b = t641;

    // 0x51f982f1c847ce21: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t642;
    *(uint8_t*)0x51f982f1c847ce0b = t642;

    // 0x51f982f1c847ce23: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t643;
    *(uint8_t*)0x51f982f1c847ce0b = t643;

    // 0x51f982f1c847ce25: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t644;
    *(uint8_t*)0x51f982f1c847ce0b = t644;

    // 0x51f982f1c847ce27: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t645;
    *(uint8_t*)0x51f982f1c847ce0b = t645;

    // 0x51f982f1c847ce29: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t646;
    *(uint8_t*)0x51f982f1c847ce0b = t646;

    // 0x51f982f1c847ce2b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t647;
    *(uint8_t*)0x51f982f1c847ce0b = t647;

    // 0x51f982f1c847ce2d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t648;
    *(uint8_t*)0x51f982f1c847ce0b = t648;

    // 0x51f982f1c847ce2f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t649;
    *(uint8_t*)0x51f982f1c847ce0b = t649;

    // 0x51f982f1c847ce31: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t650;
    *(uint8_t*)0x51f982f1c847ce0b = t650;

    // 0x51f982f1c847ce33: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t651;
    *(uint8_t*)0x51f982f1c847ce0b = t651;

    // 0x51f982f1c847ce35: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t652;
    *(uint8_t*)0x51f982f1c847ce0b = t652;

    // 0x51f982f1c847ce37: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t653;
    *(uint8_t*)0x51f982f1c847ce0b = t653;

    // 0x51f982f1c847ce39: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t654;
    *(uint8_t*)0x51f982f1c847ce0b = t654;

    // 0x51f982f1c847ce3b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t655;
    *(uint8_t*)0x51f982f1c847ce0b = t655;

    // 0x51f982f1c847ce3d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t656;
    *(uint8_t*)0x51f982f1c847ce0b = t656;

    // 0x51f982f1c847ce3f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t657;
    *(uint8_t*)0x51f982f1c847ce0b = t657;

    // 0x51f982f1c847ce41: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t658;
    *(uint8_t*)0x51f982f1c847ce0b = t658;

    // 0x51f982f1c847ce43: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t659;
    *(uint8_t*)0x51f982f1c847ce0b = t659;

    // 0x51f982f1c847ce45: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t660;
    *(uint8_t*)0x51f982f1c847ce0b = t660;

    // 0x51f982f1c847ce47: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t661;
    *(uint8_t*)0x51f982f1c847ce0b = t661;

    // 0x51f982f1c847ce49: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t662;
    *(uint8_t*)0x51f982f1c847ce0b = t662;

    // 0x51f982f1c847ce4b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t663;
    *(uint8_t*)0x51f982f1c847ce0b = t663;

    // 0x51f982f1c847ce4d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t664;
    *(uint8_t*)0x51f982f1c847ce0b = t664;

    // 0x51f982f1c847ce4f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t665;
    *(uint8_t*)0x51f982f1c847ce0b = t665;

    // 0x51f982f1c847ce51: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t666;
    *(uint8_t*)0x51f982f1c847ce0b = t666;

    // 0x51f982f1c847ce53: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t667;
    *(uint8_t*)0x51f982f1c847ce0b = t667;

    // 0x51f982f1c847ce55: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t668;
    *(uint8_t*)0x51f982f1c847ce0b = t668;

    // 0x51f982f1c847ce57: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t669;
    *(uint8_t*)0x51f982f1c847ce0b = t669;

    // 0x51f982f1c847ce59: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t670;
    *(uint8_t*)0x51f982f1c847ce0b = t670;

    // 0x51f982f1c847ce5b: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t671;
    *(uint8_t*)0x51f982f1c847ce0b = t671;

    // 0x51f982f1c847ce5d: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t672;
    *(uint8_t*)0x51f982f1c847ce0b = t672;

    // 0x51f982f1c847ce5f: add byte ptr [rax], al
    *(uint8_t*)0x51f982f1c847ce0b = t673;
    *(uint8_t*)0x51f982f1c847ce0b = t673;
```
