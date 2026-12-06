# Devirtualized pseudocode — chain driver_140475b82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475b82` |
| seed | `0xbe8922e7901b5b96` |
| insns_emulated | `4000` |
| expected_insns | `1738` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba3374c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1643 |
| raw mem_writes | 5828 |
| stmts after lifting | 3151 |
| constant-only writes before fold | 1669 |
| constant-only writes after fold  | 1669 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 1117 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba3374e
```

## CSE common sub-expressions

```
    t1 = (v6623 & v6619)
    t2 = (v6621 >> 0x1b)
    t3 = (v6657 & v6619)
    t4 = (v7018 >> 0x36)
    t5 = (v7338 ^ v7334)
    t6 = (v7340 * v7334)
    t7 = (v7351 >> 0x3c)
    t8 = (v7360 >> 0x20)
    t9 = (v7362 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
   t10 = (v7369 ^ v7347)
   t11 = (v7395 * v7334)
   t12 = (v7408 ^ v7406)
   t13 = (v7410 * v7406)
   t14 = (v7421 >> 0x3c)
   t15 = (v7430 >> 0x20)
   t16 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
   t17 = (v7439 ^ v7417)
   t18 = (v7446 * v7406)
   t19 = (v7453 ^ v7402)
   t20 = (v7464 ^ v7457)
   t21 = (v7475 ^ v7473)
   t22 = (v7477 * v7473)
   t23 = (v7488 >> 0x3c)
   t24 = (v7497 >> 0x20)
   t25 = (v7499 >> (zext<64>(extract<7:0>(v7490)) & 0x3f))
   t26 = (v7506 ^ v7484)
   t27 = (v7513 * v7473)
   t28 = (v7520 ^ v7402)
   t29 = (v7531 ^ v7524)
   t30 = (v7533 | v7466)
   t31 = concat(0x0, ((v7552 == 1) ? 0x1 : 0x0))
   t32 = (v7558 ^ v7556)
   t33 = (v7562 * v7556)
   t34 = (v7573 >> 0x3c)
   t35 = (v7582 >> 0x20)
   t36 = (v7584 >> (zext<64>(extract<7:0>(v7575)) & 0x3f))
   t37 = (v7591 ^ v7569)
   t38 = (v7598 * v7556)
   t39 = (v7605 ^ v7402)
   t40 = concat(0x0, ((v7624 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v7630)
   t42 = (v7651 - v7653)
   t43 = (v7655 + v7642)
   t44 = (v7671 + v7663)
   t45 = (v7687 * v7653)
   t46 = (v7689 - v7683)
   t47 = (v7693 * v7638)
   t48 = (v7701 + v7683)
   t49 = (v7820 ^ v7818)
   t50 = (v7822 * v7818)
   t51 = (v7833 >> 0x3c)
   t52 = (v7842 >> 0x20)
   t53 = (v7844 >> (zext<64>(extract<7:0>(v7835)) & 0x3f))
   t54 = (v7851 ^ v7829)
   t55 = (v7868 * v7818)
   t56 = (v7875 ^ v7402)
   t57 = (v7901 - v7897)
   t58 = (v7911 + v7903)
   t59 = (v7913 * v7705)
   t60 = (v7921 + v7897)
   t61 = (v7937 ^ v7933)
   t62 = (v7939 * v7933)
   t63 = (v7950 >> 0x3c)
   t64 = (v7959 >> 0x20)
   t65 = (v7961 >> (zext<64>(extract<7:0>(v7952)) & 0x3f))
   t66 = (v7968 ^ v7946)
   t67 = (v7984 ^ v7982)
   t68 = (v7986 * v7982)
   t69 = (v7997 >> 0x3c)
   t70 = (v8006 >> 0x20)
   t71 = (v8008 >> (zext<64>(extract<7:0>(v7999)) & 0x3f))
   t72 = (v7975 * v7933)
   t73 = (v8015 ^ v7993)
   t74 = (v8026 * v7982)
   t75 = (v8033 ^ v8022)
   t76 = (v8046 ^ v8044)
   t77 = (v8048 * v8044)
   t78 = (v8059 >> 0x3c)
   t79 = (v8068 >> 0x20)
   t80 = (v8070 >> (zext<64>(extract<7:0>(v8061)) & 0x3f))
   t81 = (v8084 ^ v8037)
   t82 = (v8077 ^ v8055)
   t83 = (v8093 * v8044)
   t84 = (v8100 ^ v8022)
   t85 = (v8111 ^ v8104)
   t86 = -(v7726)
   t87 = (v8120 - v7653)
   t88 = (v8201 - v7925)
   t89 = (v8113 | v8086)
   t90 = concat(extract<63:8>(v8139), ((v8220 == 1) ? 0x1 : 0x0))
   t91 = (v8226 ^ v8224)
   t92 = (v8228 * v8224)
   t93 = (v8239 >> 0x3c)
   t94 = (v8248 >> 0x20)
   t95 = (v8250 >> (zext<64>(extract<7:0>(v8241)) & 0x3f))
   t96 = (v8257 ^ v8235)
   t97 = (v8264 * v8224)
   t98 = concat(0x0, (0x1 & ((v8220 == 1) ? 0x1 : 0x0)))
   t99 = (v8271 ^ v8022)
  t100 = concat(0x0, ((v8299 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v8306)
  t102 = zext<?>(v8309)
  t103 = (v8332 ^ v8330)
  t104 = (v8334 * v8330)
  t105 = (v8345 >> 0x3c)
  t106 = (v8354 >> 0x20)
  t107 = (v8356 >> (zext<64>(extract<7:0>(v8347)) & 0x3f))
  t108 = (v8363 ^ v8341)
  t109 = (v8370 * v8330)
  t110 = (v8377 ^ v8022)
  t111 = (v8399 - v7925)
  t112 = (v8401 - v8211)
  t113 = (v8417 + v8409)
  t114 = (v8419 * v8317)
  t115 = (v8427 + v8211)
  t116 = (v8442 + v7925)
  t117 = (v8457 - v8455)
  t118 = (v8492 - v8484)
  t119 = (v8897 - v7925)
  t120 = (v8899 - v8211)
  t121 = (v8907 - v8427)
  t122 = (v8939 + v8931)
  t123 = (v7925 + v2792)
  t124 = (v8949 + v8442)
  t125 = (v8981 + v8973)
  t126 = zext<?>(v9037)
  t127 = zext<?>(v9040)
  t128 = zext<?>(v9050)
  t129 = zext<?>(v9053)
  t130 = zext<?>(v9061)
  t131 = zext<?>(v9070)
  t132 = zext<?>(v9073)
  t133 = zext<?>(v9082)
  t134 = zext<?>(v9093)
  t135 = (v9101 >> 0x1d)
  t136 = zext<?>(v9110)
  t137 = zext<?>(v9113)
  t138 = (v9121 >> 0x1c)
  t139 = zext<?>(v9141)
  t140 = zext<?>(v9144)
  t141 = zext<?>(v9152)
  t142 = zext<?>(v9163)
  t143 = concat(0x0, (((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v9203)
  t145 = zext<?>(v9206)
  t146 = zext<?>(v9217)
  t147 = zext<?>(v9226)
  t148 = zext<?>(v9237)
  t149 = (v9227 << 0x1d)
  t150 = (v9245 | v9094)
  t151 = (v9259 >> 0x3a)
  t152 = (v9161 >> 0x39)
  t153 = concat(extract<63:8>(v9268), (extract<7:0>(v9268) & 0x23))
  t154 = zext<?>(v9282)
  t155 = concat(0xee490c02830535, (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v9307)
  t157 = concat(extract<63:8>(v9308), ((v9313 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v9317)
  t159 = concat(extract<63:8>(v9318), ((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v9318), (((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)) | (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0)))
  t161 = concat(extract<63:8>(v9318), ((((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)) | (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9268) & 0x23)))
  t162 = concat(extract<63:8>(v9261), (extract<7:0>(v9261) + zext<?>(v9344)))
  t163 = concat(extract<63:8>(v9261), ((extract<7:0>(v9261) + zext<?>(v9344)) - ((((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)) | (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9268) & 0x23))))
  t164 = concat(extract<63:8>(v9261), (((extract<7:0>(v9261) + zext<?>(v9344)) - ((((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)) | (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9268) & 0x23))) + 0x31))
  t165 = zext<?>(v9375)
  t166 = (v9376 << 0x3a)
  t167 = (v9252 & v9385)
  t168 = (v9387 | v9378)
  t169 = (v9394 >> 0x2f)
  t170 = (v9448 - v9441)
  t171 = (v9458 * v9421)
  t172 = (v9441 + v9460)
  t173 = (v9472 - v9464)
  t174 = (v9460 + v9482)
  t175 = (v9450 - v9486)
  t176 = -(v9464)
  t177 = (v9464 + v9482)
  t178 = (v9522 - v9482)
  t179 = (v9540 * v8310)
  t180 = (v9530 + v9542)
  t181 = (v9532 - v9542)
  t182 = (v9494 - v9542)
  t183 = zext<?>(v9635)
  t184 = zext<?>(v9653)
  t185 = zext<?>(v9664)
  t186 = zext<?>(v9672)
  t187 = zext<?>(v9681)
  t188 = zext<?>(v9692)
  t189 = zext<?>(v9695)
  t190 = zext<?>(v9704)
  t191 = concat(0x0, ((v9725 == 0) ? 0x1 : 0x0))
  t192 = zext<?>(v9729)
  t193 = zext<?>(v9738)
  t194 = zext<?>(v9741)
  t195 = concat(0x0, (((~(v9758) & ~(v9762)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v9766)
  t197 = zext<?>(v9769)
  t198 = zext<?>(v9777)
  t199 = zext<?>(v9780)
  t200 = zext<?>(v9791)
  t201 = zext<?>(v9801)
  t202 = zext<?>(v9810)
  t203 = zext<?>(v9819)
  t204 = (v9811 << 0x1d)
  t205 = (v9827 | v9094)
  t206 = concat(extract<63:8>(v9742), ((v9847 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((v9725 == 0) ? 0x1 : 0x0) & ((v9847 == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v9781), ((v9860 == 1) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v9781), (((v9860 == 1) ? 0x1 : 0x0) | (((v9725 == 0) ? 0x1 : 0x0) & ((v9847 == 1) ? 0x1 : 0x0))))
  t210 = concat(extract<63:8>(v9742), (((~(v9877) & ~(v9881)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v9885)
  t212 = zext<?>(v9894)
  t213 = concat(extract<63:8>(v9895), ((v9908 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((((~(v9758) & ~(v9762)) == 1) ? 0x1 : 0x0) & ((v9908 == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, (((((~(v9758) & ~(v9762)) == 1) ? 0x1 : 0x0) & ((v9908 == 1) ? 0x1 : 0x0)) | (((~(v9877) & ~(v9881)) == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v9781), ((((v9860 == 1) ? 0x1 : 0x0) | (((v9725 == 0) ? 0x1 : 0x0) & ((v9847 == 1) ? 0x1 : 0x0))) - (((((~(v9758) & ~(v9762)) == 1) ? 0x1 : 0x0) & ((v9908 == 1) ? 0x1 : 0x0)) | (((~(v9877) & ~(v9881)) == 1) ? 0x1 : 0x0))))
  t217 = (v9834 & v9385)
  t218 = zext<?>(v9942)
  t219 = (v9943 << 0x3a)
  t220 = (v9934 - v9952)
  t221 = (v9954 + v9945)
  t222 = (v9974 * v9952)
  t223 = (v9976 - v9970)
  t224 = (v9980 * v9410)
  t225 = (v9988 + v9970)
  t226 = (v9992 + v9952)
  t227 = -(v9992)
  t228 = (v10010 - v9952)
  t229 = (v10000 + v10058)
  t230 = (v10002 - v10058)
  t231 = (v10078 * v8310)
  t232 = (v10062 + v10080)
  t233 = zext<?>(v10105)
  t234 = zext<?>(v10108)
  t235 = zext<?>(v10116)
  t236 = zext<?>(v10125)
  t237 = zext<?>(v10130)
  t238 = zext<?>(v10138)
  t239 = zext<?>(v10147)
  t240 = zext<?>(v10150)
  t241 = zext<?>(v10159)
  t242 = (v10167 >> 0x18)
  t243 = (v10176 >> 0x17)
  t244 = zext<?>(v10185)
  t245 = concat(0x0, ((v10202 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((~(v10219) & ~(v10223)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v10244)
  t248 = zext<?>(v10247)
  t249 = zext<?>(v10258)
  t250 = zext<?>(v10266)
  t251 = zext<?>(v10275)
  t252 = zext<?>(v10284)
  t253 = (v10276 << 0x18)
  t254 = (v10160 | v10292)
  t255 = zext<?>(v10306)
  t256 = (v10309 >> 0x30)
  t257 = (v10103 >> 0x2f)
  t258 = zext<?>(v10325)
  t259 = concat(0x0, ((v10364 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v10368)
  t261 = concat(0x0, ((v10385 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v10393)
  t263 = concat(0x0, (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v10448)
  t265 = zext<?>(v10457)
  t266 = concat(0x0, ((v10478 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v10482)
  t268 = zext<?>(v10490)
  t269 = zext<?>(v10498)
  t270 = zext<?>(v10507)
  t271 = zext<?>(v10512)
  t272 = zext<?>(v10521)
  t273 = zext<?>(v10524)
  t274 = (v10525 << 0x30)
  t275 = (v10299 & v10540)
  t276 = (v10542 + v10533)
  t277 = (v10549 + v10012)
  t278 = (v10557 - v10058)
  t279 = (v10565 - v10573)
  t280 = (v10070 - v10573)
  t281 = (v10713 - v10721)
  t282 = (v10721 + v10692)
  t283 = (v10753 + v10749)
  t284 = (v10797 + v7879)
  t285 = (v10799 * v10807)
  t286 = (v10821 * v10807)
  t287 = (v10895 + v3073)
  t288 = (v10815 - v10833)
  t289 = (v10928 + v10920)
  t290 = (v10878 | v10942)
  t291 = (v10944 | v9421)
  t292 = (v11016 - v10789)
  t293 = (v11018 + v11026)
  t294 = (v10951 * v11028)
  t295 = (v11008 - v11036)
  t296 = (v11040 + v11026)
  t297 = (v11028 - v11036)
  t298 = (v11036 + v10789)
  t299 = (v11094 + v11086)
  t300 = (v11179 * v10942)
  t301 = (v11171 - v11181)
  t302 = (v11193 + v11185)
  t303 = (v11155 + v11181)
  t304 = (v11163 - v11181)
  t305 = (v11266 + v3073)
  t306 = (v11268 - v11276)
  t307 = (v11290 + v11276)
  t308 = (v11292 + v11286)
  t309 = (v11321 + v3125)
  t310 = (v11323 + v11331)
  t311 = (v11341 - v11331)
  t312 = (v11351 - v11331)
  t313 = (v11361 * v10942)
  t314 = (v11333 + v11363)
  t315 = (v11353 - v11363)
  t316 = (v11343 - v11363)
  t317 = (v11434 - v10809)
  t318 = (v11444 + v11436)
  t319 = (v11446 * v10942)
  t320 = (v11454 + v10809)
  t321 = (v11466 - v11458)
  t322 = (v11482 - v11458)
  t323 = (v11502 + v11500)
  t324 = (v11458 + v2792)
  t325 = (v11528 + v11520)
  t326 = (v10920 - v10938)
  t327 = (v11577 + v11569)
  t328 = (v11579 * v10942)
  t329 = (v11569 - v11587)
  t330 = (v11599 + v11591)
  t331 = (v11621 + v11613)
  t332 = (v11643 + v11635)
  t333 = (v11657 + v10829)
  t334 = (v11665 + v10938)
  t335 = (v11673 + v11587)
  t336 = (v11705 + v8995)
  t337 = (v11721 + v11713)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<63:56>(v2805)
  t423 = extract<55:48>(v2805)
  t424 = extract<47:40>(v2805)
  t425 = extract<39:32>(v2805)
  t426 = extract<31:24>(v2805)
  t427 = extract<23:16>(v2805)
  t428 = extract<15:8>(v2805)
  t429 = extract<63:56>(v2818)
  t430 = extract<55:48>(v2818)
  t431 = extract<47:40>(v2818)
  t432 = extract<39:32>(v2818)
  t433 = extract<31:24>(v2818)
  t434 = extract<23:16>(v2818)
  t435 = extract<15:8>(v2818)
  t436 = extract<63:56>(v3008)
  t437 = extract<55:48>(v3008)
  t438 = extract<47:40>(v3008)
  t439 = extract<39:32>(v3008)
  t440 = extract<31:24>(v3008)
  t441 = extract<23:16>(v3008)
  t442 = extract<15:8>(v3008)
  t443 = extract<63:56>(v3021)
  t444 = extract<55:48>(v3021)
  t445 = extract<47:40>(v3021)
  t446 = extract<39:32>(v3021)
  t447 = extract<31:24>(v3021)
  t448 = extract<23:16>(v3021)
  t449 = extract<15:8>(v3021)
  t450 = extract<63:56>(v3047)
  t451 = extract<55:48>(v3047)
  t452 = extract<47:40>(v3047)
  t453 = extract<39:32>(v3047)
  t454 = extract<31:24>(v3047)
  t455 = extract<23:16>(v3047)
  t456 = extract<15:8>(v3047)
  t457 = extract<63:56>(v3073)
  t458 = extract<55:48>(v3073)
  t459 = extract<47:40>(v3073)
  t460 = extract<39:32>(v3073)
  t461 = extract<31:24>(v3073)
  t462 = extract<23:16>(v3073)
  t463 = extract<15:8>(v3073)
  t464 = extract<63:56>(v3086)
  t465 = extract<55:48>(v3086)
  t466 = extract<47:40>(v3086)
  t467 = extract<39:32>(v3086)
  t468 = extract<31:24>(v3086)
  t469 = extract<23:16>(v3086)
  t470 = extract<15:8>(v3086)
  t471 = extract<63:56>(v3099)
  t472 = extract<55:48>(v3099)
  t473 = extract<47:40>(v3099)
  t474 = extract<39:32>(v3099)
  t475 = extract<31:24>(v3099)
  t476 = extract<23:16>(v3099)
  t477 = extract<15:8>(v3099)
  t478 = extract<63:56>(v3112)
  t479 = extract<55:48>(v3112)
  t480 = extract<47:40>(v3112)
  t481 = extract<39:32>(v3112)
  t482 = extract<31:24>(v3112)
  t483 = extract<23:16>(v3112)
  t484 = extract<15:8>(v3112)
  t485 = extract<63:56>(v3125)
  t486 = extract<55:48>(v3125)
  t487 = extract<47:40>(v3125)
  t488 = extract<39:32>(v3125)
  t489 = extract<31:24>(v3125)
  t490 = extract<23:16>(v3125)
  t491 = extract<15:8>(v3125)
  t492 = (v7609 - v7616)
  t493 = (extract<31:0>(v7628) & extract<31:0>(v7554))
  t494 = extract<63:56>(v7638)
  t495 = extract<55:48>(v7638)
  t496 = extract<47:40>(v7638)
  t497 = extract<39:32>(v7638)
  t498 = extract<31:24>(v7630)
  t499 = extract<23:16>(v7630)
  t500 = extract<15:8>(v7630)
  t501 = extract<63:56>(v7718)
  t502 = extract<55:48>(v7718)
  t503 = extract<47:40>(v7718)
  t504 = extract<39:32>(v7718)
  t505 = extract<31:24>(v7718)
  t506 = extract<23:16>(v7718)
  t507 = extract<15:8>(v7718)
  t508 = extract<63:56>(v7879)
  t509 = extract<55:48>(v7879)
  t510 = extract<47:40>(v7879)
  t511 = extract<39:32>(v7879)
  t512 = extract<31:24>(v7879)
  t513 = extract<23:16>(v7879)
  t514 = extract<15:8>(v7879)
  t515 = extract<63:56>(v8120)
  t516 = extract<55:48>(v8120)
  t517 = extract<47:40>(v8120)
  t518 = extract<39:32>(v8120)
  t519 = extract<31:24>(v8120)
  t520 = extract<23:16>(v8120)
  t521 = extract<15:8>(v8120)
  t522 = extract<63:56>(v8139)
  t523 = extract<55:48>(v8139)
  t524 = extract<47:40>(v8139)
  t525 = extract<39:32>(v8139)
  t526 = extract<31:24>(v8139)
  t527 = extract<23:16>(v8139)
  t528 = extract<15:8>(v8139)
  t529 = extract<63:56>(v8158)
  t530 = extract<55:48>(v8158)
  t531 = extract<47:40>(v8158)
  t532 = extract<39:32>(v8158)
  t533 = extract<31:24>(v8158)
  t534 = extract<23:16>(v8158)
  t535 = extract<15:8>(v8158)
  t536 = (v8284 - v8291)
  t537 = (0x1 & ((v8220 == 1) ? 0x1 : 0x0))
  t538 = zext<?>(v8305)
  t539 = (extract<31:0>(v8303) & v8306)
  t540 = extract<63:56>(v8310)
  t541 = extract<55:48>(v8310)
  t542 = extract<47:40>(v8310)
  t543 = extract<39:32>(v8310)
  t544 = extract<31:24>(v8309)
  t545 = extract<23:16>(v8309)
  t546 = extract<15:8>(v8309)
  t547 = extract<63:56>(v8381)
  t548 = extract<55:48>(v8381)
  t549 = extract<47:40>(v8381)
  t550 = extract<39:32>(v8381)
  t551 = extract<31:24>(v8381)
  t552 = extract<23:16>(v8381)
  t553 = extract<15:8>(v8381)
  t554 = extract<63:56>(v8442)
  t555 = extract<55:48>(v8442)
  t556 = extract<47:40>(v8442)
  t557 = extract<39:32>(v8442)
  t558 = extract<31:24>(v8442)
  t559 = extract<23:16>(v8442)
  t560 = extract<15:8>(v8442)
  t561 = extract<63:56>(v8995)
  t562 = extract<55:48>(v8995)
  t563 = extract<47:40>(v8995)
  t564 = extract<39:32>(v8995)
  t565 = extract<31:24>(v8995)
  t566 = extract<23:16>(v8995)
  t567 = extract<15:8>(v8995)
  t568 = extract<31:0>(v9035)
  t569 = (v9037 & 0x1fffffff)
  t570 = (v9050 & 0xbc6eba9)
  t571 = (v9053 + v9053)
  t572 = (v9070 - v9061)
  t573 = (v9073 + 0xbc6eba9)
  t574 = (v9082 & 0x1fffffff)
  t575 = extract<31:0>(v9103)
  t576 = (v9110 & 0x1fffffff)
  t577 = extract<63:56>(v9123)
  t578 = extract<55:48>(v9123)
  t579 = extract<47:40>(v9123)
  t580 = extract<39:32>(v9123)
  t581 = extract<31:24>(v9123)
  t582 = extract<23:16>(v9123)
  t583 = extract<15:8>(v9123)
  t584 = extract<31:0>(v9123)
  t585 = (v9141 & 0x177c25a)
  t586 = (0xbc6eba9 + extract<31:0>(v9035))
  t587 = (v9152 & 0x1fffffff)
  t588 = extract<31:24>(v9163)
  t589 = extract<23:16>(v9163)
  t590 = extract<15:8>(v9163)
  t591 = extract<7:0>(v9163)
  t592 = (v9093 - v9163)
  t593 = (v9163 - v9040)
  t594 = ((v9203 + 0x10bbe12d) + zext<?>(v9197))
  t595 = (v9206 - v9144)
  t596 = (v9217 - extract<31:0>(v9193))
  t597 = (v9226 & 0x1fffffff)
  t598 = (v9206 & 0x1fffffff)
  t599 = (v9237 - v9282)
  t600 = (((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0)
  t601 = extract<31:0>(v9193)
  t602 = (v9144 | extract<31:0>(v9193))
  t603 = (v9282 - v9113)
  t604 = (((extract<7:0>(v9261) + zext<?>(v9344)) - ((((((~(v9187) & ~(v9191)) == 1) ? 0x1 : 0x0) & ((v9313 == 1) ? 0x1 : 0x0)) | (((~(v9292) & ~(v9296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9268) & 0x23))) + 0x31)
  t605 = zext<?>(v9374)
  t606 = extract<63:56>(v9421)
  t607 = extract<55:48>(v9421)
  t608 = extract<47:40>(v9421)
  t609 = extract<39:32>(v9421)
  t610 = extract<63:56>(v9616)
  t611 = extract<55:48>(v9616)
  t612 = extract<47:40>(v9616)
  t613 = extract<39:32>(v9616)
  t614 = extract<31:24>(v9616)
  t615 = extract<23:16>(v9616)
  t616 = extract<15:8>(v9616)
  t617 = (extract<31:0>(v9103) & 0x7)
  t618 = (v9163 - 0xbc6eba9)
  t619 = (v9635 + zext<?>(v9647))
  t620 = (extract<31:0>(v9662) & 0xa)
  t621 = (v9653 - v9664)
  t622 = -(v9061)
  t623 = extract<31:0>((v9682 + v9690))
  t624 = (v9692 + 0xbc6eba8)
  t625 = (v9695 & 0x1fffffff)
  t626 = (v9704 - 0x1fffffff)
  t627 = (v9672 - extract<31:0>(v9193))
  t628 = extract<31:0>((v9730 + v9727))
  t629 = (v9738 & 0x1fffffff)
  t630 = (v9093 - v9704)
  t631 = extract<31:0>((0x5 + v9730))
  t632 = (v9766 | 0x3)
  t633 = (v9777 + 0x8)
  t634 = (v9780 & 0x1fffffff)
  t635 = (v9780 - extract<31:0>(v9764))
  t636 = (v9801 - v9769)
  t637 = (0x1fffffff & v9810)
  t638 = (v9741 - 0x1ffffffb)
  t639 = (v9780 - 0x3)
  t640 = (v9819 - v9791)
  t641 = (v9769 + extract<31:0>(v9764))
  t642 = -(v9885)
  t643 = (v9894 & 0x1fffffff)
  t644 = ((((v9860 == 1) ? 0x1 : 0x0) | (((v9725 == 0) ? 0x1 : 0x0) & ((v9847 == 1) ? 0x1 : 0x0))) - (((((~(v9758) & ~(v9762)) == 1) ? 0x1 : 0x0) & ((v9908 == 1) ? 0x1 : 0x0)) | (((~(v9877) & ~(v9881)) == 1) ? 0x1 : 0x0)))
  t645 = zext<?>(v9941)
  t646 = extract<63:56>(v10012)
  t647 = extract<55:48>(v10012)
  t648 = extract<47:40>(v10012)
  t649 = extract<39:32>(v10012)
  t650 = extract<31:24>(v10012)
  t651 = extract<23:16>(v10012)
  t652 = extract<15:8>(v10012)
  t653 = extract<63:56>(v10080)
  t654 = extract<55:48>(v10080)
  t655 = extract<47:40>(v10080)
  t656 = extract<39:32>(v10080)
  t657 = extract<31:24>(v10080)
  t658 = extract<23:16>(v10080)
  t659 = extract<15:8>(v10080)
  t660 = extract<31:0>(v10103)
  t661 = (v10105 & 0x4ebcaf)
  t662 = (v10108 + v10108)
  t663 = extract<31:0>((0xffffffffffcebcaf + v9690))
  t664 = (v10125 & 0xffffff)
  t665 = -(v10116)
  t666 = extract<31:0>((v10139 + v9690))
  t667 = (v10147 + 0xffcebcaf)
  t668 = (v10150 & 0xffffff)
  t669 = (extract<31:0>(v10178) & 0xffa3ab21)
  t670 = (v10130 - 0xcebcaf)
  t671 = (v10159 - v10130)
  t672 = extract<31:0>((v10208 + v10169))
  t673 = (v10244 + 0xffd1d590)
  t674 = (v10247 & 0xffffff)
  t675 = (v10247 - v10185)
  t676 = (v10266 - extract<31:0>(v10225))
  t677 = (0xffffff & v10275)
  t678 = (extract<31:0>(v10318) & 0x3353)
  t679 = (v10306 & 0xffffff)
  t680 = (extract<31:0>(v10366) & extract<31:0>(v10208))
  t681 = (v10258 - 0xd1d590)
  t682 = (extract<31:0>(v10391) | v10368)
  t683 = (v10284 - v10258)
  t684 = extract<63:56>(v10418)
  t685 = extract<55:48>(v10418)
  t686 = extract<47:40>(v10418)
  t687 = extract<39:32>(v10418)
  t688 = extract<31:24>(v10418)
  t689 = extract<23:16>(v10418)
  t690 = extract<15:8>(v10418)
  t691 = extract<63:56>(v10431)
  t692 = extract<55:48>(v10431)
  t693 = extract<47:40>(v10431)
  t694 = extract<39:32>(v10431)
  t695 = extract<31:24>(v10431)
  t696 = extract<23:16>(v10431)
  t697 = extract<15:8>(v10431)
  t698 = (v10185 + extract<31:0>(v10225))
  t699 = -(v10448)
  t700 = (v10457 & 0xffffff)
  t701 = (extract<31:0>(v10480) & extract<31:0>(v10225))
  t702 = (v10482 | extract<31:0>(v10446))
  t703 = (v10490 + v10325)
  t704 = (v10498 * 0xced3c27b)
  t705 = (v10393 + extract<31:0>(v10311))
  t706 = extract<31:0>((v10508 + v10513))
  t707 = (v10521 + 0xffff99a9)
  t708 = extract<63:56>(v10619)
  t709 = extract<55:48>(v10619)
  t710 = extract<47:40>(v10619)
  t711 = extract<39:32>(v10619)
  t712 = extract<31:24>(v10619)
  t713 = extract<23:16>(v10619)
  t714 = extract<15:8>(v10619)
  t715 = extract<63:56>(v10761)
  t716 = extract<55:48>(v10761)
  t717 = extract<47:40>(v10761)
  t718 = extract<39:32>(v10761)
  t719 = extract<31:24>(v10761)
  t720 = extract<23:16>(v10761)
  t721 = extract<15:8>(v10761)
  t722 = extract<63:56>(v10829)
  t723 = extract<55:48>(v10829)
  t724 = extract<47:40>(v10829)
  t725 = extract<39:32>(v10829)
  t726 = extract<31:24>(v10829)
  t727 = extract<23:16>(v10829)
  t728 = extract<15:8>(v10829)
  t729 = extract<63:56>(v10905)
  t730 = extract<55:48>(v10905)
  t731 = extract<47:40>(v10905)
  t732 = extract<39:32>(v10905)
  t733 = extract<31:24>(v10905)
  t734 = extract<23:16>(v10905)
  t735 = extract<15:8>(v10905)
  t736 = extract<63:56>(v11110)
  t737 = extract<55:48>(v11110)
  t738 = extract<47:40>(v11110)
  t739 = extract<39:32>(v11110)
  t740 = extract<31:24>(v11110)
  t741 = extract<23:16>(v11110)
  t742 = extract<15:8>(v11110)
  t743 = extract<63:56>(v11245)
  t744 = extract<55:48>(v11245)
  t745 = extract<47:40>(v11245)
  t746 = extract<39:32>(v11245)
  t747 = extract<31:24>(v11245)
  t748 = extract<23:16>(v11245)
  t749 = extract<15:8>(v11245)
  t750 = extract<63:56>(v11300)
  t751 = extract<55:48>(v11300)
  t752 = extract<47:40>(v11300)
  t753 = extract<39:32>(v11300)
  t754 = extract<31:24>(v11300)
  t755 = extract<23:16>(v11300)
  t756 = extract<15:8>(v11300)
  t757 = extract<63:56>(v11415)
  t758 = extract<55:48>(v11415)
  t759 = extract<47:40>(v11415)
  t760 = extract<39:32>(v11415)
  t761 = extract<31:24>(v11415)
  t762 = extract<23:16>(v11415)
  t763 = extract<15:8>(v11415)
  t764 = extract<63:56>(v11544)
  t765 = extract<55:48>(v11544)
  t766 = extract<47:40>(v11544)
  t767 = extract<39:32>(v11544)
  t768 = extract<31:24>(v11544)
  t769 = extract<23:16>(v11544)
  t770 = extract<15:8>(v11544)
  t771 = extract<7:0>(v11791)
  t772 = (0x2 * extract<7:0>(v11791))
  t773 = (0x3 * extract<7:0>(v11791))
  t774 = (0x4 * extract<7:0>(v11791))
  t775 = (0x5 * extract<7:0>(v11791))
  t776 = (0x6 * extract<7:0>(v11791))
  t777 = (0x7 * extract<7:0>(v11791))
  t778 = (0x8 * extract<7:0>(v11791))
  t779 = (0x9 * extract<7:0>(v11791))
  t780 = (0xa * extract<7:0>(v11791))
  t781 = (0xb * extract<7:0>(v11791))
  t782 = (0xc * extract<7:0>(v11791))
  t783 = (0xd * extract<7:0>(v11791))
  t784 = (0xe * extract<7:0>(v11791))
  t785 = (0xf * extract<7:0>(v11791))
  t786 = (0x10 * extract<7:0>(v11791))
  t787 = (0x11 * extract<7:0>(v11791))
  t788 = (0x12 * extract<7:0>(v11791))
  t789 = (0x13 * extract<7:0>(v11791))
  t790 = (0x14 * extract<7:0>(v11791))
  t791 = (0x15 * extract<7:0>(v11791))
  t792 = (0x16 * extract<7:0>(v11791))
  t793 = (0x17 * extract<7:0>(v11791))
  t794 = (0x18 * extract<7:0>(v11791))
  t795 = (0x19 * extract<7:0>(v11791))
  t796 = (0x1a * extract<7:0>(v11791))
  t797 = (0x1b * extract<7:0>(v11791))
  t798 = (0x1c * extract<7:0>(v11791))
  t799 = (0x1d * extract<7:0>(v11791))
  t800 = (0x1e * extract<7:0>(v11791))
  t801 = (0x1f * extract<7:0>(v11791))
  t802 = (0x20 * extract<7:0>(v11791))
  t803 = (0x21 * extract<7:0>(v11791))
  t804 = (0x22 * extract<7:0>(v11791))
  t805 = (0x23 * extract<7:0>(v11791))
  t806 = (0x24 * extract<7:0>(v11791))
  t807 = (0x25 * extract<7:0>(v11791))
  t808 = (0x26 * extract<7:0>(v11791))
  t809 = (0x27 * extract<7:0>(v11791))
  t810 = (0x28 * extract<7:0>(v11791))
  t811 = (0x29 * extract<7:0>(v11791))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008b1b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c6c1e7: mov rbp, rsp
    rbp = v2770;

    // 0x140c6c1f1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c6c1fc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c6c205: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c6c211: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c6c219: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140c6c24e: mov r8, rsi
    r8 = v2882;

    // 0x140c6c255: mov rcx, rdx
    rcx = v2831;

    // 0x140c6c258: mov rsi, rdx
    rsi = v2831;

    // 0x140c6c272: mov r10, rcx
    r10 = v2903;

    // 0x140c6c292: mov r13, r10
    r13 = v2928;

    // 0x140c6c2bd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140c6c2c9: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140c6c2d5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140c6c2e4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140c6c2f3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140c6c302: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140c6c311: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140c6c320: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140c6c32c: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140c6c33b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140c6c352: mov r15, r8
    r15 = v2884;

    // 0x140c6c35d: mov r12, rdi
    r12 = v2886;

    // 0x140c6c366: or rdi, rcx
    rdi = v3138;

    // 0x140c6c376: mov r14, r9
    r14 = v2833;

    // 0x140c6c387: mov r8, rbx
    r8 = v3201;

    // 0x140c6c397: mov r10, rdi
    r10 = v3170;

    // 0x140c6c39a: xor r10, r9
    r10 = v3219;

    // 0x140c6c3a1: mov rcx, r10
    rcx = v3230;

    // 0x140c6c3a8: mov rsi, r10
    rsi = v3230;

    // 0x140c6c3d0: mov r10, rdi
    r10 = v3170;

    // 0x140c6c3d3: xor r10, r9
    r10 = v3280;

    // 0x140c6c3da: mov rcx, r10
    rcx = v3291;

    // 0x140c6c3e1: mov r8, r10
    r8 = v3291;

    // 0x140c6c3ff: mov r10, rdi
    r10 = v3170;

    // 0x140c6c402: xor r10, r9
    r10 = v3338;

    // 0x140c6c409: mov rcx, r10
    rcx = v3349;

    // 0x140c6c410: mov r11, r10
    r11 = v3349;

    // 0x140c6c441: or r9, rcx
    r9 = v3380;

    // 0x140c6c452: xor rdi, r9
    rdi = v3430;

    // 0x140c6c459: mov rcx, rdi
    rcx = v3439;

    // 0x140c6c460: mov r10, rdi
    r10 = v3439;

    // 0x140c6c49a: imul rax, rsi
    rax = v3261;

    // 0x140c6c49e: mov r13, rsi
    r13 = v3505;

    // 0x140c6c4bd: mov rsi, rbx
    rsi = v3201;

    // 0x140c6c4cd: mov r9, rax
    r9 = v3559;

    // 0x140c6c4d0: xor r9, rdi
    r9 = v3580;

    // 0x140c6c4d7: mov rcx, r9
    rcx = v3591;

    // 0x140c6c4de: mov r10, r9
    r10 = v3591;

    // 0x140c6c506: mov rdi, rax
    rdi = v3559;

    // 0x140c6c509: xor rdi, rsi
    rdi = v3641;

    // 0x140c6c510: mov rcx, rdi
    rcx = v3652;

    // 0x140c6c517: mov r9, rdi
    r9 = v3652;

    // 0x140c6c51e: shr r9, cl
    r9 = v3667;

    // 0x140c6c538: mov rdi, rcx
    rdi = v3701;

    // 0x140c6c549: mov r9, rax
    r9 = v3559;

    // 0x140c6c54c: xor r9, rsi
    r9 = v3721;

    // 0x140c6c553: mov rcx, r9
    rcx = v3732;

    // 0x140c6c55a: mov r11, r9
    r11 = v3732;

    // 0x140c6c582: or rcx, rdi
    rcx = v3708;

    // 0x140c6c593: xor rax, rsi
    rax = v3815;

    // 0x140c6c59a: mov rcx, rax
    rcx = v3824;

    // 0x140c6c5a1: mov r15, rax
    r15 = v3824;

    // 0x140c6c5d2: imul rax, rdx
    rax = v3622;

    // 0x140c6c601: mov r9, qword ptr [rbp - 0x38]
    r9 = v2833;

    // 0x140c6c60c: mov rax, rbx
    rax = v3201;

    // 0x140c6c61c: mov r10, rdx
    r10 = v3941;

    // 0x140c6c61f: xor r10, r8
    r10 = v3975;

    // 0x140c6c626: mov rcx, r10
    rcx = v3986;

    // 0x140c6c62d: mov r14, r10
    r14 = v3986;

    // 0x140c6c655: mov r10, rdx
    r10 = v3941;

    // 0x140c6c658: xor r10, rax
    r10 = v4036;

    // 0x140c6c65f: mov rcx, r10
    rcx = v4047;

    // 0x140c6c666: mov r8, r10
    r8 = v4047;

    // 0x140c6c691: mov r14, rdx
    r14 = v3941;

    // 0x140c6c694: xor r14, rax
    r14 = v4103;

    // 0x140c6c69b: mov rcx, r14
    rcx = v4114;

    // 0x140c6c6a2: mov r15, r14
    r15 = v4114;

    // 0x140c6c6c5: mov rcx, r14
    rcx = v4163;

    // 0x140c6c6c8: or rcx, r10
    rcx = v4096;

    // 0x140c6c6d9: xor rdx, r15
    rdx = v4188;

    // 0x140c6c6e0: mov rcx, rdx
    rcx = v4197;

    // 0x140c6c6e7: mov rax, rdx
    rax = v4197;

    // 0x140c6c715: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3505;

    // 0x140c6c71d: imul rax, rdi
    rax = v4017;

    // 0x140c6c752: or r11, qword ptr [rbp - 8]
    r11 = v3701;

    // 0x140c6c75b: or r11, qword ptr [rbp - 0x18]
    r11 = v3781;

    // 0x140c6c775: mov rdi, rax
    rdi = v4371;

    // 0x140c6c778: mov r8, rax
    r8 = v4371;

    // 0x140c6c77b: xor rdi, rsi
    rdi = v4377;

    // 0x140c6c782: mov rcx, rdi
    rcx = v4390;

    // 0x140c6c789: mov rax, rdi
    rax = v4390;

    // 0x140c6c7a4: mov r9, r8
    r9 = v4381;

    // 0x140c6c7a7: xor r9, rsi
    r9 = v4430;

    // 0x140c6c7ae: mov rcx, r9
    rcx = v4441;

    // 0x140c6c7b5: mov rdi, r9
    rdi = v4441;

    // 0x140c6c7d3: mov r11, r8
    r11 = v4381;

    // 0x140c6c7da: xor r11, r9
    r11 = v4488;

    // 0x140c6c7e1: mov rcx, r11
    rcx = v4510;

    // 0x140c6c7e8: mov rbx, r11
    rbx = v4510;

    // 0x140c6c7ef: shr rbx, cl
    rbx = v4525;

    // 0x140c6c829: mov r11, r8
    r11 = v4381;

    // 0x140c6c82c: xor r11, r9
    r11 = v4595;

    // 0x140c6c833: mov rcx, r11
    rcx = v4606;

    // 0x140c6c83a: mov rbx, r11
    rbx = v4606;

    // 0x140c6c85b: or rcx, rsi
    rcx = v4541;

    // 0x140c6c864: or rdi, rcx
    rdi = v4662;

    // 0x140c6c86a: or r15, r10
    r15 = v4096;

    // 0x140c6c86d: or r15, r14
    r15 = v4163;

    // 0x140c6c87d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2928;

    // 0x140c6c894: imul r13, r10
    r13 = v4343;

    // 0x140c6c89b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2884;

    // 0x140c6c8b5: mov r11, qword ptr [rbp - 0x38]
    r11 = v2833;

    // 0x140c6c8bc: mov r12, qword ptr [rbp - 0x20]
    r12 = v3201;

    // 0x140c6c8c0: mov r9, r12
    r9 = v4788;

    // 0x140c6c8d0: mov r14, rsi
    r14 = v4775;

    // 0x140c6c8d3: xor r14, rbx
    r14 = v4800;

    // 0x140c6c8da: mov rcx, r14
    rcx = v4811;

    // 0x140c6c8e1: mov rdi, r14
    rdi = v4811;

    // 0x140c6c909: mov r14, rsi
    r14 = v4775;

    // 0x140c6c90c: xor r14, rbx
    r14 = v4861;

    // 0x140c6c913: mov rcx, r14
    rcx = v4872;

    // 0x140c6c91a: mov r9, r14
    r9 = v4872;

    // 0x140c6c945: mov r14, rsi
    r14 = v4775;

    // 0x140c6c948: xor r14, rdi
    r14 = v4928;

    // 0x140c6c94f: mov rcx, r14
    rcx = v4939;

    // 0x140c6c956: mov r15, r14
    r15 = v4939;

    // 0x140c6c979: or rcx, rbx
    rcx = v4921;

    // 0x140c6c98a: xor rsi, rbx
    rsi = v5011;

    // 0x140c6c991: mov rcx, rsi
    rcx = v5020;

    // 0x140c6c998: mov r15, rsi
    r15 = v5020;

    // 0x140c6c9d6: imul rax, r10
    rax = v4842;

    // 0x140c6c9f6: mov rdi, r12
    rdi = v4788;

    // 0x140c6ca06: mov r15, rax
    r15 = v5136;

    // 0x140c6ca09: xor r15, rbx
    r15 = v5157;

    // 0x140c6ca10: mov rcx, r15
    rcx = v5168;

    // 0x140c6ca17: mov r9, r15
    r9 = v5168;

    // 0x140c6ca3f: mov rbx, rax
    rbx = v5136;

    // 0x140c6ca42: xor rbx, rdi
    rbx = v5218;

    // 0x140c6ca49: mov rcx, rbx
    rcx = v5229;

    // 0x140c6ca50: mov r15, rbx
    r15 = v5229;

    // 0x140c6ca7b: mov r15, rax
    r15 = v5136;

    // 0x140c6ca7e: xor r15, rdi
    r15 = v5285;

    // 0x140c6ca85: mov rcx, r15
    rcx = v5296;

    // 0x140c6ca8c: mov r12, r15
    r12 = v5296;

    // 0x140c6caaf: or rcx, rbx
    rcx = v5278;

    // 0x140c6cac0: xor rax, rbx
    rax = v5368;

    // 0x140c6cac7: mov rcx, rax
    rcx = v5377;

    // 0x140c6cace: mov r15, rax
    r15 = v5377;

    // 0x140c6cafc: imul r10, rsi
    r10 = v5199;

    // 0x140c6cb28: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3034;

    // 0x140c6cb32: mov rcx, rdx
    rcx = v5500;

    // 0x140c6cb5b: mov r10, rax
    r10 = v5534;

    // 0x140c6cb5e: xor r10, rdi
    r10 = v5536;

    // 0x140c6cb65: mov rcx, r10
    rcx = v5547;

    // 0x140c6cb6c: mov rbx, r10
    rbx = v5547;

    // 0x140c6cb83: mov r13, rax
    r13 = v5534;

    // 0x140c6cb86: xor r13, r12
    r13 = v5583;

    // 0x140c6cb8d: mov rcx, r13
    rcx = v5594;

    // 0x140c6cb94: mov r10, r13
    r10 = v5594;

    // 0x140c6cbb6: mov r12, rax
    r12 = v5534;

    // 0x140c6cbb9: xor r12, rdi
    r12 = v5645;

    // 0x140c6cbc0: mov rcx, r12
    rcx = v5656;

    // 0x140c6cbc7: mov r13, r12
    r13 = v5656;

    // 0x140c6cbf5: or rdi, rcx
    rdi = v5687;

    // 0x140c6cc02: xor rax, rbx
    rax = v5728;

    // 0x140c6cc09: mov rcx, rax
    rcx = v5737;

    // 0x140c6cc10: mov r12, rax
    r12 = v5737;

    // 0x140c6cc31: mov rax, r8
    rax = v5498;

    // 0x140c6cc3d: or rcx, rdi
    rcx = v5721;

    // 0x140c6cc53: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4582;

    // 0x140c6cc71: imul r15, rdi
    r15 = v5520;

    // 0x140c6cc7c: mov r9, rcx
    r9 = v5915;

    // 0x140c6ccac: imul rsi, rdi
    rsi = v5944;

    // 0x140c6ccb3: mov r10, rax
    r10 = v5974;

    // 0x140c6ccc3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2831;

    // 0x140c6ccd4: mov r14, qword ptr [rbp - 0x98]
    r14 = v3060;

    // 0x140c6cce9: mov rsi, r13
    rsi = v6015;

    // 0x140c6ccec: xor rsi, rdx
    rsi = v6017;

    // 0x140c6ccf3: mov rcx, rsi
    rcx = v6028;

    // 0x140c6ccfa: mov r12, rsi
    r12 = v6028;

    // 0x140c6cd22: mov rdx, r13
    rdx = v6015;

    // 0x140c6cd25: xor rdx, rax
    rdx = v6078;

    // 0x140c6cd2c: mov rcx, rdx
    rcx = v6089;

    // 0x140c6cd33: mov rsi, rdx
    rsi = v6089;

    // 0x140c6cd44: mov rax, qword ptr [rbp - 0x28]
    rax = v2884;

    // 0x140c6cd58: mov r10, rax
    r10 = v6129;

    // 0x140c6cd85: mov rsi, r13
    rsi = v6015;

    // 0x140c6cd88: xor rsi, rax
    rsi = v6199;

    // 0x140c6cd8f: mov rcx, rsi
    rcx = v6221;

    // 0x140c6cd96: mov r9, rsi
    r9 = v6221;

    // 0x140c6cdcc: or rcx, rdx
    rcx = v6179;

    // 0x140c6cddc: xor r13, rdx
    r13 = v6324;

    // 0x140c6cde3: mov rcx, r13
    rcx = v6333;

    // 0x140c6cdea: mov r9, r13
    r9 = v6333;

    // 0x140c6ce25: imul r8, rcx
    r8 = v6059;

    // 0x140c6ce29: mov rsi, rbx
    rsi = v5995;

    // 0x140c6ce3b: mov rcx, r11
    rcx = v4779;

    // 0x140c6ce44: mov r11, rdx
    r11 = v6465;

    // 0x140c6ce5b: mov rdx, rcx
    rdx = v6455;

    // 0x140c6ce7e: mov rbx, rdx
    rbx = v6489;

    // 0x140c6ce81: mov r9, qword ptr [rbp - 0x20]
    r9 = v3201;

    // 0x140c6ce9b: imul rcx, r11
    rcx = v6509;

    // 0x140c6ceb9: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6540;

    // 0x140c6cec1: mov rsi, rcx
    rsi = v6609;

    // 0x140c6cec9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3099;

    // 0x140c6cecd: mov r15, rdx
    r15 = v6621;

    // 0x140c6ced0: and r15, rax
    r15 = t1;

    // 0x140c6ced3: mov rdi, r14
    rdi = v6013;

    // 0x140c6ced9: mov r8, r14
    r8 = v6013;

    // 0x140c6cee3: shr rdx, 0x1b
    rdx = t2;

    // 0x140c6cee7: and rdx, rax
    rdx = t3;

    // 0x140c6cf06: mov rax, r15
    rax = v6625;

    // 0x140c6cf18: mov rbx, r15
    rbx = v6625;

    // 0x140c6cf1f: mov r14, rbx
    r14 = v6736;

    // 0x140c6cf26: add r14, rax
    r14 = v6719;

    // 0x140c6cf29: mov r12, rdx
    r12 = v6664;

    // 0x140c6cf30: mov r9, r12
    r9 = v6759;

    // 0x140c6cf37: add r9, r14
    r9 = v6749;

    // 0x140c6cf7b: mov r13, rcx
    r13 = v6789;

    // 0x140c6cfc3: mov rax, qword ptr [rbp - 0x98]
    rax = v3060;

    // 0x140c6cfda: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x140c6cfde: shr rax, 0x36
    rax = t4;

    // 0x140c6cff3: mov rax, rcx
    rax = v6789;

    // 0x140c6d057: mov rax, qword ptr [rbp - 0xd8]
    rax = v3034;

    // 0x140c6d05e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6688;

    // 0x140c6d07f: mov r9, qword ptr [rbp - 0x38]
    r9 = v2833;

    // 0x140c6d089: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6465;

    // 0x140c6d090: imul rdx, r15
    rdx = v7257;

    // 0x140c6d0b4: mov r8, rax
    r8 = v7318;

    // 0x140c6d0b7: mov r12, qword ptr [rbp - 0x28]
    r12 = v2884;

    // 0x140c6d0c9: mov r13, qword ptr [rbp - 0x60]
    r13 = v3021;

    // 0x140c6d0cd: mov rdi, r13
    rdi = v7336;

    // 0x140c6d0d0: xor rdi, rdx
    rdi = t5;

    // 0x140c6d0d3: imul rdi, rdx
    rdi = t6;

    // 0x140c6d0d7: mov rcx, rdi
    rcx = v7347;

    // 0x140c6d0da: shr rcx, 0x3c
    rcx = t7;

    // 0x140c6d0de: mov rax, rdi
    rax = v7347;

    // 0x140c6d0e1: shr rax, 0x20
    rax = t8;

    // 0x140c6d0e5: shr rax, cl
    rax = t9;

    // 0x140c6d0e8: add r8, rsi
    r8 = v7326;

    // 0x140c6d0f2: xor rax, rdi
    rax = t10;

    // 0x140c6d0f5: imul rax, rdx
    rax = t11;

    // 0x140c6d103: mov rsi, r13
    rsi = v7336;

    // 0x140c6d106: xor rsi, rdx
    rsi = t12;

    // 0x140c6d109: imul rsi, rdx
    rsi = t13;

    // 0x140c6d10d: mov rcx, rsi
    rcx = v7417;

    // 0x140c6d110: shr rcx, 0x3c
    rcx = t14;

    // 0x140c6d114: mov rdi, rsi
    rdi = v7417;

    // 0x140c6d117: shr rdi, 0x20
    rdi = t15;

    // 0x140c6d11b: shr rdi, cl
    rdi = t16;

    // 0x140c6d11e: xor rdi, rsi
    rdi = t17;

    // 0x140c6d121: imul rdi, rdx
    rdi = t18;

    // 0x140c6d125: xor rdi, rax
    rdi = t19;

    // 0x140c6d132: xor rsi, rdi
    rsi = t20;

    // 0x140c6d13f: mov rdi, r13
    rdi = v7336;

    // 0x140c6d142: xor rdi, rdx
    rdi = t21;

    // 0x140c6d145: imul rdi, rdx
    rdi = t22;

    // 0x140c6d149: mov rcx, rdi
    rcx = v7484;

    // 0x140c6d14c: shr rcx, 0x3c
    rcx = t23;

    // 0x140c6d150: mov r8, rdi
    r8 = v7484;

    // 0x140c6d153: shr r8, 0x20
    r8 = t24;

    // 0x140c6d157: shr r8, cl
    r8 = t25;

    // 0x140c6d15a: xor r8, rdi
    r8 = t26;

    // 0x140c6d15d: imul r8, rdx
    r8 = t27;

    // 0x140c6d161: xor r8, rax
    r8 = t28;

    // 0x140c6d16e: xor rcx, r8
    rcx = t29;

    // 0x140c6d173: or rcx, rsi
    rcx = t30;

    // 0x140c6d176: sete dl
    rdx = t31;

    // 0x140c6d183: mov rdi, r13
    rdi = v7336;

    // 0x140c6d186: mov r10, r13
    r10 = v7336;

    // 0x140c6d189: xor rdi, rsi
    rdi = t32;

    // 0x140c6d18c: imul rdi, rsi
    rdi = t33;

    // 0x140c6d190: mov rcx, rdi
    rcx = v7569;

    // 0x140c6d193: shr rcx, 0x3c
    rcx = t34;

    // 0x140c6d197: mov r8, rdi
    r8 = v7569;

    // 0x140c6d19a: shr r8, 0x20
    r8 = t35;

    // 0x140c6d19e: shr r8, cl
    r8 = t36;

    // 0x140c6d1a1: xor r8, rdi
    r8 = t37;

    // 0x140c6d1a4: imul r8, rsi
    r8 = t38;

    // 0x140c6d1a8: xor r8, rax
    r8 = t39;

    // 0x140c6d1bd: sete cl
    rcx = t40;

    // 0x140c6d1c0: and ecx, edx
    rcx = t41;

    // 0x140c6d1c2: mov rdi, rcx
    rdi = v7631;

    // 0x140c6d1d2: mov r13, r9
    r13 = v7267;

    // 0x140c6d1d5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x140c6d1d9: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3125;

    // 0x140c6d1e0: sub rdx, r11
    rdx = t42;

    // 0x140c6d1e3: add rdx, rcx
    rdx = t43;

    // 0x140c6d1f0: add rcx, rdx
    rcx = t44;

    // 0x140c6d1f3: mov r8, qword ptr [rbp - 0x10]
    r8 = v6414;

    // 0x140c6d1f7: imul rcx, r8
    rcx = v7673;

    // 0x140c6d205: imul rdx, r11
    rdx = t45;

    // 0x140c6d209: sub rdx, rcx
    rdx = t46;

    // 0x140c6d20c: imul rdx, rdi
    rdx = t47;

    // 0x140c6d210: mov r9, rdi
    r9 = v7638;

    // 0x140c6d217: add rdx, rcx
    rdx = t48;

    // 0x140c6d21a: mov rbx, rdx
    rbx = v7718;

    // 0x140c6d228: mov rdx, qword ptr [rbp - 8]
    rdx = v6131;

    // 0x140c6d234: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6146;

    // 0x140c6d246: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6015;

    // 0x140c6d24d: xor rdi, rsi
    rdi = v7760;

    // 0x140c6d254: mov rcx, rdi
    rcx = v7771;

    // 0x140c6d25b: mov rdx, rdi
    rdx = v7771;

    // 0x140c6d27d: mov rdi, r10
    rdi = v7560;

    // 0x140c6d280: xor rdi, rsi
    rdi = t49;

    // 0x140c6d283: imul rdi, rsi
    rdi = t50;

    // 0x140c6d287: mov rcx, rdi
    rcx = v7829;

    // 0x140c6d28a: shr rcx, 0x3c
    rcx = t51;

    // 0x140c6d28e: mov r10, rdi
    r10 = v7829;

    // 0x140c6d291: shr r10, 0x20
    r10 = t52;

    // 0x140c6d295: shr r10, cl
    r10 = t53;

    // 0x140c6d2a5: xor r10, rdi
    r10 = t54;

    // 0x140c6d2a8: imul r10, rsi
    r10 = t55;

    // 0x140c6d2ac: xor r10, rax
    r10 = t56;

    // 0x140c6d2b6: imul rcx, r8
    rcx = v7860;

    // 0x140c6d2ba: mov rdx, r10
    rdx = v7879;

    // 0x140c6d2bd: sub rdx, rcx
    rdx = t57;

    // 0x140c6d2ca: add rax, rdx
    rax = t58;

    // 0x140c6d2cd: imul rax, r9
    rax = t59;

    // 0x140c6d2d1: add rax, rcx
    rax = t60;

    // 0x140c6d2de: mov r10, qword ptr [rbp - 0x90]
    r10 = v3112;

    // 0x140c6d2e5: mov rsi, r10
    rsi = v7935;

    // 0x140c6d2e8: xor rsi, rdx
    rsi = t61;

    // 0x140c6d2eb: imul rsi, rdx
    rsi = t62;

    // 0x140c6d2ef: mov rcx, rsi
    rcx = v7946;

    // 0x140c6d2f2: shr rcx, 0x3c
    rcx = t63;

    // 0x140c6d2f6: mov rdi, rsi
    rdi = v7946;

    // 0x140c6d2f9: shr rdi, 0x20
    rdi = t64;

    // 0x140c6d2fd: shr rdi, cl
    rdi = t65;

    // 0x140c6d300: xor rdi, rsi
    rdi = t66;

    // 0x140c6d30d: mov r9, r10
    r9 = v7935;

    // 0x140c6d310: xor r9, r8
    r9 = t67;

    // 0x140c6d313: imul r9, r8
    r9 = t68;

    // 0x140c6d317: mov rcx, r9
    rcx = v7993;

    // 0x140c6d31a: shr rcx, 0x3c
    rcx = t69;

    // 0x140c6d31e: mov rsi, r9
    rsi = v7993;

    // 0x140c6d321: shr rsi, 0x20
    rsi = t70;

    // 0x140c6d325: shr rsi, cl
    rsi = t71;

    // 0x140c6d328: imul rdi, rdx
    rdi = t72;

    // 0x140c6d32c: xor rsi, r9
    rsi = t73;

    // 0x140c6d32f: imul rsi, r8
    rsi = t74;

    // 0x140c6d333: xor rsi, rdi
    rsi = t75;

    // 0x140c6d340: mov r8, r10
    r8 = v7935;

    // 0x140c6d343: xor r8, rdx
    r8 = t76;

    // 0x140c6d346: imul r8, rdx
    r8 = t77;

    // 0x140c6d34a: mov rcx, r8
    rcx = v8055;

    // 0x140c6d34d: shr rcx, 0x3c
    rcx = t78;

    // 0x140c6d351: mov r9, r8
    r9 = v8055;

    // 0x140c6d354: shr r9, 0x20
    r9 = t79;

    // 0x140c6d358: shr r9, cl
    r9 = t80;

    // 0x140c6d365: xor rcx, rsi
    rcx = t81;

    // 0x140c6d368: xor r9, r8
    r9 = t82;

    // 0x140c6d36b: imul r9, rdx
    r9 = t83;

    // 0x140c6d36f: xor r9, rdi
    r9 = t84;

    // 0x140c6d37c: xor rsi, r9
    rsi = t85;

    // 0x140c6d37f: neg rbx
    rbx = t86;

    // 0x140c6d389: sub rbx, r11
    rbx = t87;

    // 0x140c6d390: add r14, rbx
    r14 = v8139;

    // 0x140c6d39a: mov rdx, r13
    rdx = v7649;

    // 0x140c6d3a0: mov r11, r15
    r11 = v7284;

    // 0x140c6d3b4: sub r13, rax
    r13 = t88;

    // 0x140c6d3b7: imul r13, r8
    r13 = v8203;

    // 0x140c6d3bb: or rsi, rcx
    rsi = t89;

    // 0x140c6d3be: sete bl
    rbx = t90;

    // 0x140c6d3cb: mov r8, r10
    r8 = v7935;

    // 0x140c6d3ce: xor r8, rsi
    r8 = t91;

    // 0x140c6d3d1: imul r8, rsi
    r8 = t92;

    // 0x140c6d3d5: mov rcx, r8
    rcx = v8235;

    // 0x140c6d3d8: shr rcx, 0x3c
    rcx = t93;

    // 0x140c6d3dc: mov r9, r8
    r9 = v8235;

    // 0x140c6d3df: shr r9, 0x20
    r9 = t94;

    // 0x140c6d3e3: shr r9, cl
    r9 = t95;

    // 0x140c6d3e6: xor r9, r8
    r9 = t96;

    // 0x140c6d3e9: imul r9, rsi
    r9 = t97;

    // 0x140c6d3ed: mov r8, r15
    r8 = v7284;

    // 0x140c6d3f0: and r8b, bl
    r8 = t98;

    // 0x140c6d3f3: xor r9, rdi
    r9 = t99;

    // 0x140c6d408: sete sil
    rsi = t100;

    // 0x140c6d40c: movzx ecx, r8b
    rcx = t101;

    // 0x140c6d410: and esi, ecx
    rsi = t102;

    // 0x140c6d412: mov r11, rsi
    r11 = v8310;

    // 0x140c6d423: mov r8, r10
    r8 = v7935;

    // 0x140c6d426: xor r8, rsi
    r8 = t103;

    // 0x140c6d429: imul r8, rsi
    r8 = t104;

    // 0x140c6d42d: mov rcx, r8
    rcx = v8341;

    // 0x140c6d430: shr rcx, 0x3c
    rcx = t105;

    // 0x140c6d434: mov r9, r8
    r9 = v8341;

    // 0x140c6d437: shr r9, 0x20
    r9 = t106;

    // 0x140c6d43b: shr r9, cl
    r9 = t107;

    // 0x140c6d43e: xor r9, r8
    r9 = t108;

    // 0x140c6d441: imul r9, rsi
    r9 = t109;

    // 0x140c6d445: xor r9, rdi
    r9 = t110;

    // 0x140c6d44f: mov rcx, r9
    rcx = v8381;

    // 0x140c6d452: sub rcx, rax
    rcx = t111;

    // 0x140c6d455: sub rcx, r13
    rcx = t112;

    // 0x140c6d462: add r15, rcx
    r15 = t113;

    // 0x140c6d465: imul r15, r11
    r15 = t114;

    // 0x140c6d46c: mov rsi, r12
    rsi = v7328;

    // 0x140c6d471: lea rdx, [r15 + r13]
    rdx = t115;

    // 0x140c6d47c: lea r8, [rdx + rax]
    r8 = t116;

    // 0x140c6d48a: sub r10, r8
    r10 = t117;

    // 0x140c6d49b: add r8, r10
    r8 = v8455;

    // 0x140c6d4a8: sub rdi, r8
    rdi = t118;

    // 0x140c6d4b5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4381;

    // 0x140c6d4b9: mov r11, rdx
    r11 = v8504;

    // 0x140c6d4bc: xor r11, r9
    r11 = v8502;

    // 0x140c6d4c3: mov rcx, r11
    rcx = v8515;

    // 0x140c6d4ca: mov r8, r11
    r8 = v8515;

    // 0x140c6d4de: mov r14, rdx
    r14 = v8504;

    // 0x140c6d4e1: xor r14, rbx
    r14 = v8544;

    // 0x140c6d4e8: mov rcx, r14
    rcx = v8555;

    // 0x140c6d4ef: mov r12, r14
    r12 = v8555;

    // 0x140c6d521: mov rbx, rdx
    rbx = v8504;

    // 0x140c6d524: xor rbx, r11
    rbx = v8622;

    // 0x140c6d52b: mov rcx, rbx
    rcx = v8633;

    // 0x140c6d532: mov r14, rbx
    r14 = v8633;

    // 0x140c6d553: mov r11, qword ptr [rbp - 0x18]
    r11 = v5875;

    // 0x140c6d572: mov r11, rdx
    r11 = v8504;

    // 0x140c6d575: xor r11, r9
    r11 = v8722;

    // 0x140c6d57c: mov rcx, r11
    rcx = v8733;

    // 0x140c6d583: mov r14, r11
    r14 = v8733;

    // 0x140c6d5ae: mov r14, r9
    r14 = v8804;

    // 0x140c6d5bb: mov r11, rdx
    r11 = v8504;

    // 0x140c6d5be: xor r11, r9
    r11 = v8808;

    // 0x140c6d5c5: mov rcx, r11
    rcx = v8819;

    // 0x140c6d5cc: mov rdx, r11
    rdx = v8819;

    // 0x140c6d5f4: mov rcx, rdx
    rcx = v8879;

    // 0x140c6d5f7: sub rcx, rax
    rcx = t119;

    // 0x140c6d5fa: sub rcx, r13
    rcx = t120;

    // 0x140c6d5fd: sub rcx, r15
    rcx = t121;

    // 0x140c6d600: sub rcx, r10
    rcx = v8915;

    // 0x140c6d603: sub rcx, rdi
    rcx = v8923;

    // 0x140c6d610: add rdx, rcx
    rdx = t122;

    // 0x140c6d613: add rax, qword ptr [rbp - 0x108]
    rax = t123;

    // 0x140c6d61a: add rax, qword ptr [rbp - 0xa0]
    rax = t124;

    // 0x140c6d621: add rax, r10
    rax = v8957;

    // 0x140c6d624: add rax, rdi
    rax = v8965;

    // 0x140c6d631: add rcx, rax
    rcx = t125;

    // 0x140c6d638: add rcx, rdx
    rcx = v8983;

    // 0x140c6d63f: mov rax, qword ptr [rbp - 0x38]
    rax = v2833;

    // 0x140c6d654: mov rax, qword ptr [rbp - 0x60]
    rax = v3021;

    // 0x140c6d658: mov r10d, eax
    r10 = t126;

    // 0x140c6d65b: and r10d, r8d
    r10 = t127;

    // 0x140c6d663: mov r9d, eax
    r9 = t128;

    // 0x140c6d666: and r9d, ecx
    r9 = t129;

    // 0x140c6d669: add r9d, r9d
    r9 = t130;

    // 0x140c6d66c: mov r15d, eax
    r15 = t131;

    // 0x140c6d66f: sub r15d, r9d
    r15 = t132;

    // 0x140c6d672: add r15d, ecx
    r15 = t133;

    // 0x140c6d67a: and r15d, r8d
    r15 = t134;

    // 0x140c6d67d: mov rsi, rax
    rsi = v9035;

    // 0x140c6d680: shr rsi, 0x1d
    rsi = t135;

    // 0x140c6d684: mov edi, esi
    rdi = t136;

    // 0x140c6d686: and edi, r8d
    rdi = t137;

    // 0x140c6d689: mov rdx, rax
    rdx = v9035;

    // 0x140c6d68c: shr rdx, 0x1c
    rdx = t138;

    // 0x140c6d697: mov r11d, edx
    r11 = t139;

    // 0x140c6d69a: and r11d, 0x177c25a
    r11 = t140;

    // 0x140c6d6a1: add ecx, eax
    rcx = t141;

    // 0x140c6d6a3: mov rdx, rax
    rdx = v9035;

    // 0x140c6d6a6: and ecx, r8d
    rcx = t142;

    // 0x140c6d6b5: seta r13b
    r13 = t143;

    // 0x140c6d6bc: mov r14d, esi
    r14 = t144;

    // 0x140c6d6bf: adc r14d, 0x10bbe12d
    r14 = t145;

    // 0x140c6d6c6: mov r10d, r14d
    r10 = t145;

    // 0x140c6d6c9: sub r10d, r11d
    r10 = t146;

    // 0x140c6d6cc: sub r10d, r13d
    r10 = t147;

    // 0x140c6d6cf: mov eax, r10d
    rax = t147;

    // 0x140c6d6d2: and eax, r8d
    rax = t148;

    // 0x140c6d6d5: shl r10, 0x1d
    r10 = t149;

    // 0x140c6d6d9: or r10, r15
    r10 = t150;

    // 0x140c6d6dc: mov rcx, rdx
    rcx = v9161;

    // 0x140c6d6df: shr rcx, 0x3a
    rcx = t151;

    // 0x140c6d6e3: shr rdx, 0x39
    rdx = t152;

    // 0x140c6d6e7: and dl, 0x23
    rdx = t153;

    // 0x140c6d6ea: and r14d, r8d
    r14 = t154;

    // 0x140c6d6f0: seta bl
    rbx = t155;

    // 0x140c6d6fa: or r11d, r13d
    r11 = t156;

    // 0x140c6d6fd: sete r11b
    r11 = t157;

    // 0x140c6d701: mov eax, r13d
    rax = t158;

    // 0x140c6d704: and al, r11b
    rax = t159;

    // 0x140c6d707: or al, bl
    rax = t160;

    // 0x140c6d709: add al, dl
    rax = t161;

    // 0x140c6d70e: adc cl, 0
    rcx = t162;

    // 0x140c6d711: sub cl, al
    rcx = t163;

    // 0x140c6d713: add cl, 0x31
    rcx = t164;

    // 0x140c6d716: movzx eax, cl
    rax = t165;

    // 0x140c6d719: shl rax, 0x3a
    rax = t166;

    // 0x140c6d727: and r10, r14
    r10 = t167;

    // 0x140c6d72a: or r10, rax
    r10 = t168;

    // 0x140c6d72d: mov rax, qword ptr [rbp - 0x128]
    rax = v6397;

    // 0x140c6d734: or rax, qword ptr [rbp - 0xa8]
    rax = v6295;

    // 0x140c6d73b: mov r11, qword ptr [rbp - 0x80]
    r11 = v7638;

    // 0x140c6d73f: or rax, r11
    rax = v9410;

    // 0x140c6d742: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6186;

    // 0x140c6d746: or rdx, rax
    rdx = v9412;

    // 0x140c6d750: shr r10, cl
    r10 = t169;

    // 0x140c6d753: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2805;

    // 0x140c6d757: sub rdi, r10
    rdi = t170;

    // 0x140c6d75a: mov rax, rdi
    rax = v9450;

    // 0x140c6d75d: imul rax, rdx
    rax = t171;

    // 0x140c6d761: add r10, rax
    r10 = t172;

    // 0x140c6d764: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2991;

    // 0x140c6d76b: sub rdx, r10
    rdx = t173;

    // 0x140c6d76e: imul rdx, qword ptr [rbp - 8]
    rdx = v9474;

    // 0x140c6d773: add rax, rdx
    rax = t174;

    // 0x140c6d776: sub rdi, rax
    rdi = t175;

    // 0x140c6d779: mov r12, qword ptr [rbp - 0x38]
    r12 = v2833;

    // 0x140c6d783: mov rax, qword ptr [rbp - 0x48]
    rax = v7743;

    // 0x140c6d78a: sub rax, r10
    rax = t176;

    // 0x140c6d78d: lea rcx, [r10 + rdx]
    rcx = t177;

    // 0x140c6d791: sub rax, rdx
    rax = t178;

    // 0x140c6d794: mov rdx, rdi
    rdx = v9494;

    // 0x140c6d797: imul rdx, qword ptr [rbp - 0x30]
    rdx = t179;

    // 0x140c6d79c: add rcx, rdx
    rcx = t180;

    // 0x140c6d79f: sub rax, rdx
    rax = t181;

    // 0x140c6d7a2: sub rdi, rdx
    rdi = t182;

    // 0x140c6d7ad: add rcx, rax
    rcx = v9546;

    // 0x140c6d7b0: mov rdx, rdi
    rdx = v9562;

    // 0x140c6d7b3: sub rdx, rax
    rdx = v9582;

    // 0x140c6d7b6: mov rax, qword ptr [rbp - 0x18]
    rax = v8691;

    // 0x140c6d7ba: or rax, qword ptr [rbp - 0x90]
    rax = v8850;

    // 0x140c6d7c9: add rdx, rcx
    rdx = v9574;

    // 0x140c6d7d0: and esi, 7
    rsi = t183;

    // 0x140c6d7de: adc esi, 0
    rsi = t184;

    // 0x140c6d7e1: mov rax, qword ptr [rbp - 0xa0]
    rax = v9123;

    // 0x140c6d7e8: and eax, 0xa
    rax = t185;

    // 0x140c6d7eb: sub esi, eax
    rsi = t186;

    // 0x140c6d7ed: neg r9d
    r9 = t187;

    // 0x140c6d7f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v3021;

    // 0x140c6d7f4: lea eax, [r9 + r13]
    rax = t188;

    // 0x140c6d7f8: add eax, 0xbc6eba8
    rax = t189;

    // 0x140c6d7fd: and eax, r8d
    rax = t190;

    // 0x140c6d806: setne r9b
    r9 = t191;

    // 0x140c6d80a: sub esi, dword ptr [rbp - 0xdc]
    rsi = t192;

    // 0x140c6d810: lea edx, [rsi + r9]
    rdx = t193;

    // 0x140c6d814: and edx, r8d
    rdx = t194;

    // 0x140c6d81c: seta dil
    rdi = t195;

    // 0x140c6d820: lea ebx, [rsi + 5]
    rbx = t196;

    // 0x140c6d823: or ebx, 3
    rbx = t197;

    // 0x140c6d826: lea eax, [rsi + r9]
    rax = t198;

    // 0x140c6d82a: add eax, 8
    rax = t199;

    // 0x140c6d82d: mov esi, eax
    rsi = t199;

    // 0x140c6d82f: and esi, r8d
    rsi = t200;

    // 0x140c6d832: mov ecx, eax
    rcx = t199;

    // 0x140c6d834: sub ecx, edi
    rcx = t201;

    // 0x140c6d836: sub ecx, ebx
    rcx = t202;

    // 0x140c6d838: and r8d, ecx
    r8 = t203;

    // 0x140c6d83b: shl rcx, 0x1d
    rcx = t204;

    // 0x140c6d83f: or rcx, r15
    rcx = t205;

    // 0x140c6d848: sete dl
    rdx = t206;

    // 0x140c6d84b: and r9b, dl
    r9 = t207;

    // 0x140c6d851: setb al
    rax = t208;

    // 0x140c6d854: or al, r9b
    rax = t209;

    // 0x140c6d85a: seta dl
    rdx = t210;

    // 0x140c6d85d: add ebx, edi
    rbx = t211;

    // 0x140c6d85f: neg ebx
    rbx = t212;

    // 0x140c6d867: sete bl
    rbx = t213;

    // 0x140c6d86a: and dil, bl
    rdi = t214;

    // 0x140c6d86d: or dil, dl
    rdi = t215;

    // 0x140c6d870: sub al, dil
    rax = t216;

    // 0x140c6d873: and rcx, r14
    rcx = t217;

    // 0x140c6d876: movzx eax, al
    rax = t218;

    // 0x140c6d879: shl rax, 0x3a
    rax = t219;

    // 0x140c6d87d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2818;

    // 0x140c6d884: sub rcx, rdx
    rcx = t220;

    // 0x140c6d887: add rcx, rax
    rcx = t221;

    // 0x140c6d88a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9962;

    // 0x140c6d899: imul r14, rdx
    r14 = t222;

    // 0x140c6d89d: sub r14, rcx
    r14 = t223;

    // 0x140c6d8a0: imul r14, r11
    r14 = t224;

    // 0x140c6d8a4: add r14, rcx
    r14 = t225;

    // 0x140c6d8a7: lea r11, [r14 + rdx]
    r11 = t226;

    // 0x140c6d8ab: neg r14
    r14 = t227;

    // 0x140c6d8ae: mov rax, r14
    rax = v10002;

    // 0x140c6d8b1: sub rax, rdx
    rax = t228;

    // 0x140c6d8d5: add r10, rax
    r10 = v10012;

    // 0x140c6d8d8: imul r10, qword ptr [rbp - 8]
    r10 = v10050;

    // 0x140c6d8dd: add r11, r10
    r11 = t229;

    // 0x140c6d8e0: sub r14, r10
    r14 = t230;

    // 0x140c6d8e3: mov rax, r14
    rax = v10070;

    // 0x140c6d8e6: imul rax, qword ptr [rbp - 0x30]
    rax = t231;

    // 0x140c6d8f2: add r11, rax
    r11 = t232;

    // 0x140c6d8f5: mov rdi, r13
    rdi = v9690;

    // 0x140c6d8f8: mov ecx, edi
    rcx = t233;

    // 0x140c6d8fa: and ecx, 0x4ebcaf
    rcx = t234;

    // 0x140c6d900: add ecx, ecx
    rcx = t235;

    // 0x140c6d902: lea esi, [r13 - 0x314351]
    rsi = t236;

    // 0x140c6d90e: and esi, ebx
    rsi = t237;

    // 0x140c6d910: neg ecx
    rcx = t238;

    // 0x140c6d912: lea r8d, [rcx + r13]
    r8 = t239;

    // 0x140c6d916: add r8d, 0xffcebcaf
    r8 = t240;

    // 0x140c6d91d: and r8d, ebx
    r8 = t241;

    // 0x140c6d920: mov rcx, r13
    rcx = v9690;

    // 0x140c6d923: shr rcx, 0x18
    rcx = t242;

    // 0x140c6d927: mov r15, r13
    r15 = v9690;

    // 0x140c6d92a: shr r15, 0x17
    r15 = t243;

    // 0x140c6d92e: and r15d, 0xffa3ab21
    r15 = t244;

    // 0x140c6d93d: setb dl
    rdx = t245;

    // 0x140c6d946: seta r13b
    r13 = t246;

    // 0x140c6d94a: mov rax, qword ptr [rbp - 0x148]
    rax = v6568;

    // 0x140c6d951: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6671;

    // 0x140c6d958: mov r9, qword ptr [rbp - 0x120]
    r9 = v7376;

    // 0x140c6d963: lea r9d, [rdx + rcx]
    r9 = t247;

    // 0x140c6d967: add r9d, 0xffd1d590
    r9 = t248;

    // 0x140c6d96e: mov esi, r9d
    rsi = t248;

    // 0x140c6d971: and esi, ebx
    rsi = t249;

    // 0x140c6d973: sub r9d, r15d
    r9 = t250;

    // 0x140c6d976: sub r9d, r13d
    r9 = t251;

    // 0x140c6d979: and ebx, r9d
    rbx = t252;

    // 0x140c6d97c: shl r9, 0x18
    r9 = t253;

    // 0x140c6d980: or r8, r9
    r8 = t254;

    // 0x140c6d983: lea r12d, [rdx + rcx]
    r12 = t255;

    // 0x140c6d987: mov r9, rdi
    r9 = v10103;

    // 0x140c6d98a: shr r9, 0x30
    r9 = t256;

    // 0x140c6d98e: shr rdi, 0x2f
    rdi = t257;

    // 0x140c6d992: and edi, 0x3353
    rdi = t258;

    // 0x140c6d998: mov rax, qword ptr [rbp - 0x38]
    rax = v2833;

    // 0x140c6d9b3: sete al
    rax = t259;

    // 0x140c6d9b6: and eax, edx
    rax = t260;

    // 0x140c6d9c0: setb dl
    rdx = t261;

    // 0x140c6d9c3: or edx, eax
    rdx = t262;

    // 0x140c6d9c9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x140c6d9d0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8995;

    // 0x140c6d9d7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9616;

    // 0x140c6d9df: mov rbx, rsi
    rbx = v10416;

    // 0x140c6d9e2: seta al
    rax = t263;

    // 0x140c6d9e5: add r15d, r13d
    r15 = t264;

    // 0x140c6d9e8: neg r15d
    r15 = t265;

    // 0x140c6d9f4: sete sil
    rsi = t266;

    // 0x140c6d9f8: and esi, r13d
    rsi = t267;

    // 0x140c6d9fb: or esi, eax
    rsi = t268;

    // 0x140c6d9fd: add esi, edi
    rsi = t269;

    // 0x140c6d9ff: imul esi, ecx
    rsi = t270;

    // 0x140c6da02: add edx, r9d
    rdx = t271;

    // 0x140c6da05: lea eax, [rsi + rdx]
    rax = t272;

    // 0x140c6da08: add eax, 0xffff99a9
    rax = t273;

    // 0x140c6da0d: shl rax, 0x30
    rax = t274;

    // 0x140c6da1b: and r8, rcx
    r8 = t275;

    // 0x140c6da1e: add r8, rax
    r8 = t276;

    // 0x140c6da21: add r8, qword ptr [rbp - 0xc8]
    r8 = t277;

    // 0x140c6da28: sub r8, r10
    r8 = t278;

    // 0x140c6da2b: mov rax, qword ptr [rbp - 0xa8]
    rax = v10080;

    // 0x140c6da32: sub r8, rax
    r8 = t279;

    // 0x140c6da35: sub r14, rax
    r14 = t280;

    // 0x140c6da38: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8467;

    // 0x140c6da43: add r11, r8
    r11 = v10095;

    // 0x140c6da46: sub r14, r8
    r14 = v10583;

    // 0x140c6da49: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9594;

    // 0x140c6da51: add r14, r11
    r14 = v10597;

    // 0x140c6da58: mov r12, qword ptr [rbp - 0x38]
    r12 = v2833;

    // 0x140c6da67: or rdi, qword ptr [rbp - 0xd0]
    rdi = v2852;

    // 0x140c6daa0: mov rax, qword ptr [rbp - 0xf8]
    rax = v2991;

    // 0x140c6daaa: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3008;

    // 0x140c6dab1: sub rax, rcx
    rax = t281;

    // 0x140c6dab4: or rdi, rsi
    rdi = v10653;

    // 0x140c6dabb: imul rax, rdi
    rax = v10723;

    // 0x140c6dabf: add rcx, r9
    rcx = t282;

    // 0x140c6dac2: add rcx, rax
    rcx = t283;

    // 0x140c6dae4: add r15, qword ptr [rbp - 0x130]
    r15 = t284;

    // 0x140c6daeb: mov r9, qword ptr [rbp - 0x80]
    r9 = v7638;

    // 0x140c6daef: imul r15, r9
    r15 = t285;

    // 0x140c6dafd: imul rbx, qword ptr [rbp - 0x10]
    rbx = v10813;

    // 0x140c6db0f: imul rax, r9
    rax = t286;

    // 0x140c6db13: mov rcx, rax
    rcx = v10829;

    // 0x140c6db1a: mov rax, qword ptr [rbp - 0x98]
    rax = v3060;

    // 0x140c6db33: mov r10, r13
    r10 = v10854;

    // 0x140c6db36: sub r10, rax
    r10 = v10858;

    // 0x140c6db39: mov rax, qword ptr [rbp - 0x58]
    rax = v7217;

    // 0x140c6db3d: add rax, r10
    rax = v10868;

    // 0x140c6db40: mov r14, qword ptr [rbp - 8]
    r14 = v8183;

    // 0x140c6db44: imul rax, r14
    rax = v10870;

    // 0x140c6db4c: mov rax, qword ptr [rbp - 0x20]
    rax = v8139;

    // 0x140c6db50: add rax, qword ptr [rbp - 0x100]
    rax = t287;

    // 0x140c6db57: imul rax, r14
    rax = v10897;

    // 0x140c6db5f: sub rbx, rcx
    rbx = t288;

    // 0x140c6db6c: add r8, rbx
    r8 = t289;

    // 0x140c6db6f: imul r8, r14
    r8 = v10930;

    // 0x140c6db73: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8310;

    // 0x140c6db77: or r14, rdi
    r14 = t290;

    // 0x140c6db7a: or r14, qword ptr [rbp - 0x50]
    r14 = t291;

    // 0x140c6db7e: mov rax, qword ptr [rbp - 0x48]
    rax = v7743;

    // 0x140c6dbb1: add r12, rax
    r12 = v11000;

    // 0x140c6dbb4: mov rax, qword ptr [rbp - 0x158]
    rax = v3047;

    // 0x140c6dbbb: sub rax, rsi
    rax = t292;

    // 0x140c6dbc8: add rax, rcx
    rax = t293;

    // 0x140c6dbcb: imul r14, rax
    r14 = t294;

    // 0x140c6dbcf: sub r12, r14
    r12 = t295;

    // 0x140c6dbd2: add r12, rcx
    r12 = t296;

    // 0x140c6dbd5: sub rax, r14
    rax = t297;

    // 0x140c6dbd8: add r14, rsi
    r14 = t298;

    // 0x140c6dbdb: mov rsi, rdx
    rsi = v10591;

    // 0x140c6dbe2: sub rax, r12
    rax = v11056;

    // 0x140c6dbe5: add r14, r12
    r14 = v11064;

    // 0x140c6dbf2: add rcx, r14
    rcx = t299;

    // 0x140c6dbf5: mov r12, qword ptr [rbp - 0x78]
    r12 = v9594;

    // 0x140c6dbfd: add rcx, rax
    rcx = v11096;

    // 0x140c6dc00: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2673;

    // 0x140c6dc1c: add rax, qword ptr [rbp - 0x98]
    rax = v3060;

    // 0x140c6dc23: add r11, r10
    r11 = v10971;

    // 0x140c6dc26: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10880;

    // 0x140c6dc2a: add rax, rcx
    rax = v11153;

    // 0x140c6dc33: mov rcx, r13
    rcx = v11163;

    // 0x140c6dc36: imul rcx, rdi
    rcx = t300;

    // 0x140c6dc3a: sub r11, rcx
    r11 = t301;

    // 0x140c6dc47: add r9, r11
    r9 = t302;

    // 0x140c6dc4a: add rax, rcx
    rax = t303;

    // 0x140c6dc4d: sub r13, rcx
    r13 = t304;

    // 0x140c6dc50: mov r10, rsi
    r10 = v11072;

    // 0x140c6dc57: add rax, r9
    rax = v11203;

    // 0x140c6dc5a: sub r13, r9
    r13 = v11211;

    // 0x140c6dc61: add r13, rax
    r13 = v11225;

    // 0x140c6dc64: mov rcx, rdx
    rcx = v11118;

    // 0x140c6dc6e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10671;

    // 0x140c6dc72: add rdx, qword ptr [rbp - 0x100]
    rdx = t305;

    // 0x140c6dc79: mov rax, qword ptr [rbp - 0x160]
    rax = v3086;

    // 0x140c6dc80: sub rdx, rax
    rdx = t306;

    // 0x140c6dc83: imul rdx, qword ptr [rbp - 0x60]
    rdx = v11278;

    // 0x140c6dc88: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10692;

    // 0x140c6dc8f: add rsi, rax
    rsi = t307;

    // 0x140c6dc92: add rsi, rdx
    rsi = t308;

    // 0x140c6dc9c: mov r13, rcx
    r13 = v11253;

    // 0x140c6dc9f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7718;

    // 0x140c6dca6: add rcx, qword ptr [rbp - 0xe8]
    rcx = t309;

    // 0x140c6dcad: mov rax, qword ptr [rbp - 0x20]
    rax = v10905;

    // 0x140c6dcb1: add rcx, rax
    rcx = t310;

    // 0x140c6dcb4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8120;

    // 0x140c6dcbb: sub rsi, rax
    rsi = t311;

    // 0x140c6dcbe: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8158;

    // 0x140c6dcc5: sub rdx, rax
    rdx = t312;

    // 0x140c6dcc8: mov rax, rsi
    rax = v11343;

    // 0x140c6dccb: imul rax, rdi
    rax = t313;

    // 0x140c6dccf: add rcx, rax
    rcx = t314;

    // 0x140c6dcd2: sub rdx, rax
    rdx = t315;

    // 0x140c6dcd5: sub rsi, rax
    rsi = t316;

    // 0x140c6dcdc: add rcx, rdx
    rcx = v11367;

    // 0x140c6dcdf: sub rsi, rdx
    rsi = v11383;

    // 0x140c6dce6: add rsi, rcx
    rsi = v11395;

    // 0x140c6dcf0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8381;

    // 0x140c6dcf7: sub rcx, r15
    rcx = t317;

    // 0x140c6dd04: add rax, rcx
    rax = t318;

    // 0x140c6dd07: imul rax, rdi
    rax = t319;

    // 0x140c6dd0b: add rax, r15
    rax = t320;

    // 0x140c6dd18: sub rcx, rax
    rcx = t321;

    // 0x140c6dd1b: mov r11, qword ptr [rbp - 0x18]
    r11 = v8691;

    // 0x140c6dd23: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8879;

    // 0x140c6dd2a: sub rdx, rax
    rdx = t322;

    // 0x140c6dd2d: sub rdx, rcx
    rdx = v11484;

    // 0x140c6dd30: mov rsi, rdx
    rsi = v11492;

    // 0x140c6dd3d: add rdx, rsi
    rdx = t323;

    // 0x140c6dd40: add rax, qword ptr [rbp - 0x108]
    rax = t324;

    // 0x140c6dd47: add rax, rcx
    rax = v11512;

    // 0x140c6dd54: add rcx, rax
    rcx = t325;

    // 0x140c6dd57: mov r14, qword ptr [rbp - 0x90]
    r14 = v8850;

    // 0x140c6dd62: add rcx, rdx
    rcx = v11530;

    // 0x140c6dd76: imul rax, qword ptr [rbp - 0x10]
    rax = v11563;

    // 0x140c6dd7b: sub rbx, r8
    rbx = t326;

    // 0x140c6dd88: add rcx, rbx
    rcx = t327;

    // 0x140c6dd8b: imul rcx, rdi
    rcx = t328;

    // 0x140c6dd8f: sub rbx, rcx
    rbx = t329;

    // 0x140c6dd9c: add rdx, rbx
    rdx = t330;

    // 0x140c6dda3: sub rbx, rdx
    rbx = v11591;

    // 0x140c6ddb0: add rsi, rbx
    rsi = t331;

    // 0x140c6ddb7: sub rbx, rsi
    rbx = v11613;

    // 0x140c6ddc4: add r9, rbx
    r9 = t332;

    // 0x140c6ddd2: add rax, qword ptr [rbp - 0x70]
    rax = t333;

    // 0x140c6ddd6: add rax, r8
    rax = t334;

    // 0x140c6ddd9: add rax, rcx
    rax = t335;

    // 0x140c6dddc: add rax, rdx
    rax = v11681;

    // 0x140c6dddf: add rax, rsi
    rax = v11689;

    // 0x140c6dde2: add rax, r9
    rax = v11697;

    // 0x140c6dde5: add rax, qword ptr [rbp - 0x28]
    rax = t336;

    // 0x140c6ddf3: add rcx, rax
    rcx = t337;

    // 0x140c6ddf6: mov r12, r13
    r12 = v11319;

    // 0x140c6de00: pop rbp
    rbp = v2057;

    // 0x14048e198: mov rsp, r12
    rsp = v11731;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10431;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10619;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10761;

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
    r9 = v11110;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11245;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11300;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11415;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048e1a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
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
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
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

    // 0x140475b99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008b1c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008b1d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c6c1e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c6c1f5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x7d;
    *(uint8_t*)0x7fff001fed2e = 0xa3;
    *(uint8_t*)0x7fff001fed2d = 0x7c;
    *(uint8_t*)0x7fff001fed2c = 0xd6;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0x12;
    *(uint8_t*)0x7fff001fed29 = 0x1d;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140c6c201: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x140c6c20a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t429;
    *(uint8_t*)0x7fff001fed6e = t430;
    *(uint8_t*)0x7fff001fed6d = t431;
    *(uint8_t*)0x7fff001fed6c = t432;
    *(uint8_t*)0x7fff001fed6b = t433;
    *(uint8_t*)0x7fff001fed6a = t434;
    *(uint8_t*)0x7fff001fed69 = t435;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x140c6c22d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe81e027dc9b3f5ed;

    // 0x140c6c234: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2852;

    // 0x140c6c247: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe81e027dc9b3f5ee;

    // 0x140c6c25b: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140c6c295: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x140c6c2a6: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140c6c2b2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2991;

    // 0x140c6c2c2: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t436;
    *(uint8_t*)0x7fff001fece6 = t437;
    *(uint8_t*)0x7fff001fece5 = t438;
    *(uint8_t*)0x7fff001fece4 = t439;
    *(uint8_t*)0x7fff001fece3 = t440;
    *(uint8_t*)0x7fff001fece2 = t441;
    *(uint8_t*)0x7fff001fece1 = t442;
    *(uint64_t*)0x7fff001fece0 = v3008;

    // 0x140c6c2d1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v3021;

    // 0x140c6c2dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3034;

    // 0x140c6c2ec: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t450;
    *(uint8_t*)0x7fff001fecde = t451;
    *(uint8_t*)0x7fff001fecdd = t452;
    *(uint8_t*)0x7fff001fecdc = t453;
    *(uint8_t*)0x7fff001fecdb = t454;
    *(uint8_t*)0x7fff001fecda = t455;
    *(uint8_t*)0x7fff001fecd9 = t456;
    *(uint64_t*)0x7fff001fecd8 = v3047;

    // 0x140c6c2fb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3060;

    // 0x140c6c30a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t457;
    *(uint8_t*)0x7fff001fed36 = t458;
    *(uint8_t*)0x7fff001fed35 = t459;
    *(uint8_t*)0x7fff001fed34 = t460;
    *(uint8_t*)0x7fff001fed33 = t461;
    *(uint8_t*)0x7fff001fed32 = t462;
    *(uint8_t*)0x7fff001fed31 = t463;
    *(uint64_t*)0x7fff001fed30 = v3073;

    // 0x140c6c319: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t464;
    *(uint8_t*)0x7fff001fecd6 = t465;
    *(uint8_t*)0x7fff001fecd5 = t466;
    *(uint8_t*)0x7fff001fecd4 = t467;
    *(uint8_t*)0x7fff001fecd3 = t468;
    *(uint8_t*)0x7fff001fecd2 = t469;
    *(uint8_t*)0x7fff001fecd1 = t470;
    *(uint64_t*)0x7fff001fecd0 = v3086;

    // 0x140c6c328: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t471;
    *(uint8_t*)0x7fff001fedde = t472;
    *(uint8_t*)0x7fff001feddd = t473;
    *(uint8_t*)0x7fff001feddc = t474;
    *(uint8_t*)0x7fff001feddb = t475;
    *(uint8_t*)0x7fff001fedda = t476;
    *(uint8_t*)0x7fff001fedd9 = t477;
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x140c6c334: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t478;
    *(uint8_t*)0x7fff001feda6 = t479;
    *(uint8_t*)0x7fff001feda5 = t480;
    *(uint8_t*)0x7fff001feda4 = t481;
    *(uint8_t*)0x7fff001feda3 = t482;
    *(uint8_t*)0x7fff001feda2 = t483;
    *(uint8_t*)0x7fff001feda1 = t484;
    *(uint64_t*)0x7fff001feda0 = v3112;

    // 0x140c6c343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t485;
    *(uint8_t*)0x7fff001fed4e = t486;
    *(uint8_t*)0x7fff001fed4d = t487;
    *(uint8_t*)0x7fff001fed4c = t488;
    *(uint8_t*)0x7fff001fed4b = t489;
    *(uint8_t*)0x7fff001fed4a = t490;
    *(uint8_t*)0x7fff001fed49 = t491;
    *(uint64_t*)0x7fff001fed48 = v3125;

    // 0x140c6c355: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x140c6c379: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xab;
    *(uint8_t*)0x7fff001fedfe = 0x41;
    *(uint8_t*)0x7fff001fedfd = 0x53;
    *(uint8_t*)0x7fff001fedfc = 0x27;
    *(uint8_t*)0x7fff001fedfb = 0xce;
    *(uint8_t*)0x7fff001fedfa = 0xd4;
    *(uint8_t*)0x7fff001fedf9 = 0x7c;
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x140c6c480: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6c4a1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3505;

    // 0x140c6c53b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3701;

    // 0x140c6c57b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3781;

    // 0x140c6c608: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3201;

    // 0x140c6c712: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x140c6c7d6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4381;

    // 0x140c6c81b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4582;

    // 0x140c6c85e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4662;

    // 0x140c6c9b9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6caef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6cc4b: cmp qword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = v4662;

    // 0x140c6cc75: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5875;

    // 0x140c6cd4c: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6131;

    // 0x140c6cd54: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6146;

    // 0x140c6cd70: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6186;

    // 0x140c6cd7e: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v6015;

    // 0x140c6cdaa: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6074;

    // 0x140c6cdc3: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6295;

    // 0x140c6ce0a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6ce10: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6397;

    // 0x140c6ce21: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6414;

    // 0x140c6ce3e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2d98505f6dfc8690;

    // 0x140c6ce47: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6465;

    // 0x140c6cea2: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v6568;

    // 0x140c6ceee: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6671;

    // 0x140c6cf02: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6688;

    // 0x140c6cf09: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v6634;

    // 0x140c6cf14: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6719;

    // 0x140c6cf88: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c6cf98: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6cf9f: cmp eax, edi
    *(bytes<0>*)<sym> = 0x3a3261c;

    // 0x140c6cffc: cmp qword ptr [rbp - 0x48], r14
    *(bytes<0>*)<sym> = v6719;

    // 0x140c6d003: cmp rcx, r14
    *(bytes<0>*)<sym> = v6789;

    // 0x140c6d018: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6d02d: cmp r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x72b89e;

    // 0x140c6d053: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7217;

    // 0x140c6d0eb: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x98;
    *(uint8_t*)0x7fff001fed16 = 0x31;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xe2;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0xa3;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v7376;

    // 0x140c6d1b5: cmp r8, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x140c6d1c0: and ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x140c6d213: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t494;
    *(uint8_t*)0x7fff001fedb6 = t495;
    *(uint8_t*)0x7fff001fedb5 = t496;
    *(uint8_t*)0x7fff001fedb4 = t497;
    *(uint8_t*)0x7fff001fedb3 = t498;
    *(uint8_t*)0x7fff001fedb2 = t499;
    *(uint8_t*)0x7fff001fedb1 = t500;
    *(uint64_t*)0x7fff001fedb0 = v7638;

    // 0x140c6d21d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t501;
    *(uint8_t*)0x7fff001fed76 = t502;
    *(uint8_t*)0x7fff001fed75 = t503;
    *(uint8_t*)0x7fff001fed74 = t504;
    *(uint8_t*)0x7fff001fed73 = t505;
    *(uint8_t*)0x7fff001fed72 = t506;
    *(uint8_t*)0x7fff001fed71 = t507;
    *(uint64_t*)0x7fff001fed70 = v7718;

    // 0x140c6d230: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7743;

    // 0x140c6d2af: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t508;
    *(uint8_t*)0x7fff001fed06 = t509;
    *(uint8_t*)0x7fff001fed05 = t510;
    *(uint8_t*)0x7fff001fed04 = t511;
    *(uint8_t*)0x7fff001fed03 = t512;
    *(uint8_t*)0x7fff001fed02 = t513;
    *(uint8_t*)0x7fff001fed01 = t514;
    *(uint64_t*)0x7fff001fed00 = v7879;

    // 0x140c6d382: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t515;
    *(uint8_t*)0x7fff001fed7e = t516;
    *(uint8_t*)0x7fff001fed7d = t517;
    *(uint8_t*)0x7fff001fed7c = t518;
    *(uint8_t*)0x7fff001fed7b = t519;
    *(uint8_t*)0x7fff001fed7a = t520;
    *(uint8_t*)0x7fff001fed79 = t521;
    *(uint64_t*)0x7fff001fed78 = v8120;

    // 0x140c6d38c: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t526;
    *(uint8_t*)0x7fff001fee12 = t527;
    *(uint8_t*)0x7fff001fee11 = t528;
    *(uint64_t*)0x7fff001fee10 = v8139;

    // 0x140c6d393: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t529;
    *(uint8_t*)0x7fff001fecfe = t530;
    *(uint8_t*)0x7fff001fecfd = t531;
    *(uint8_t*)0x7fff001fecfc = t532;
    *(uint8_t*)0x7fff001fecfb = t533;
    *(uint8_t*)0x7fff001fecfa = t534;
    *(uint8_t*)0x7fff001fecf9 = t535;
    *(uint64_t*)0x7fff001fecf8 = v8158;

    // 0x140c6d3a6: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8183;

    // 0x140c6d400: cmp r9, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x140c6d40c: movzx ecx, r8b
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x140c6d410: and esi, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x140c6d415: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v8310;

    // 0x140c6d448: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = t551;
    *(uint8_t*)0x7fff001fed82 = t552;
    *(uint8_t*)0x7fff001fed81 = t553;
    *(uint64_t*)0x7fff001fed80 = v8381;

    // 0x140c6d475: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t554;
    *(uint8_t*)0x7fff001fed96 = t555;
    *(uint8_t*)0x7fff001fed95 = t556;
    *(uint8_t*)0x7fff001fed94 = t557;
    *(uint8_t*)0x7fff001fed93 = t558;
    *(uint8_t*)0x7fff001fed92 = t559;
    *(uint8_t*)0x7fff001fed91 = t560;
    *(uint64_t*)0x7fff001fed90 = v8442;

    // 0x140c6d490: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8467;

    // 0x140c6d55a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8691;

    // 0x140c6d5a7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb2e2d88085a964d6;

    // 0x140c6d5dc: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8850;

    // 0x140c6d5ed: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x73;
    *(uint8_t*)0x7fff001fed1e = 0x32;
    *(uint8_t*)0x7fff001fed1d = 0xb8;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0xad;
    *(uint8_t*)0x7fff001fed1a = 0x15;
    *(uint8_t*)0x7fff001fed19 = 0x97;
    *(uint64_t*)0x7fff001fed18 = v8879;

    // 0x140c6d63b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v8995;

    // 0x140c6d658: mov r10d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140c6d65b: and r10d, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x140c6d663: mov r9d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140c6d666: and r9d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140c6d669: add r9d, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x140c6d66c: mov r15d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140c6d66f: sub r15d, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x140c6d672: add r15d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140c6d67a: and r15d, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x140c6d684: mov edi, esi
    *(bytes<0>*)<sym> = t575;

    // 0x140c6d686: and edi, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x140c6d690: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t577;
    *(uint8_t*)0x7fff001fed96 = t578;
    *(uint8_t*)0x7fff001fed95 = t579;
    *(uint8_t*)0x7fff001fed94 = t580;
    *(uint8_t*)0x7fff001fed93 = t581;
    *(uint8_t*)0x7fff001fed92 = t582;
    *(uint8_t*)0x7fff001fed91 = t583;
    *(uint64_t*)0x7fff001fed90 = v9123;

    // 0x140c6d697: mov r11d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x140c6d69a: and r11d, 0x177c25a
    *(bytes<0>*)<sym> = t585;

    // 0x140c6d6a1: add ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x140c6d6a6: and ecx, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x140c6d6a9: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = t588;
    *(uint8_t*)0x7fff001fed52 = t589;
    *(uint8_t*)0x7fff001fed51 = t590;
    *(uint8_t*)0x7fff001fed50 = t591;
    *(uint32_t*)0x7fff001fed50 = v9163;

    // 0x140c6d6b2: cmp r15d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x140c6d6b9: cmp ecx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x140c6d6bc: mov r14d, esi
    *(bytes<0>*)<sym> = t575;

    // 0x140c6d6bf: adc r14d, 0x10bbe12d
    *(bytes<0>*)<sym> = t594;

    // 0x140c6d6c9: sub r10d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x140c6d6cc: sub r10d, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x140c6d6d2: and eax, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x140c6d6ea: and r14d, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x140c6d6ed: cmp eax, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x140c6d6f3: mov dword ptr [rbp - 0xdc], r13d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t600;
    *(uint32_t*)0x7fff001fed54 = t601;

    // 0x140c6d6fa: or r11d, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x140c6d701: mov eax, r13d
    *(bytes<0>*)<sym> = t601;

    // 0x140c6d70b: cmp r14d, edi
    *(bytes<0>*)<sym> = t603;

    // 0x140c6d716: movzx eax, cl
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x140c6d749: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t606;
    *(uint8_t*)0x7fff001fede6 = t607;
    *(uint8_t*)0x7fff001fede5 = t608;
    *(uint8_t*)0x7fff001fede4 = t609;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v9421;

    // 0x140c6d7c1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9594;

    // 0x140c6d7cc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t610;
    *(uint8_t*)0x7fff001fedce = t611;
    *(uint8_t*)0x7fff001fedcd = t612;
    *(uint8_t*)0x7fff001fedcc = t613;
    *(uint8_t*)0x7fff001fedcb = t614;
    *(uint8_t*)0x7fff001fedca = t615;
    *(uint8_t*)0x7fff001fedc9 = t616;
    *(uint64_t*)0x7fff001fedc8 = v9616;

    // 0x140c6d7d0: and esi, 7
    *(bytes<0>*)<sym> = t617;

    // 0x140c6d7d8: cmp dword ptr [rbp - 0xe0], eax
    *(bytes<0>*)<sym> = t618;

    // 0x140c6d7de: adc esi, 0
    *(bytes<0>*)<sym> = t619;

    // 0x140c6d7e8: and eax, 0xa
    *(bytes<0>*)<sym> = t620;

    // 0x140c6d7eb: sub esi, eax
    *(bytes<0>*)<sym> = t621;

    // 0x140c6d7ed: neg r9d
    *(bytes<0>*)<sym> = t622;

    // 0x140c6d7f4: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t623;

    // 0x140c6d7f8: add eax, 0xbc6eba8
    *(bytes<0>*)<sym> = t624;

    // 0x140c6d7fd: and eax, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x140c6d803: cmp eax, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x140c6d80a: sub esi, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t627;

    // 0x140c6d810: lea edx, [rsi + r9]
    *(bytes<0>*)<sym> = t628;

    // 0x140c6d814: and edx, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x140c6d819: cmp r15d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x140c6d820: lea ebx, [rsi + 5]
    *(bytes<0>*)<sym> = t631;

    // 0x140c6d823: or ebx, 3
    *(bytes<0>*)<sym> = t632;

    // 0x140c6d826: lea eax, [rsi + r9]
    *(bytes<0>*)<sym> = t628;

    // 0x140c6d82a: add eax, 8
    *(bytes<0>*)<sym> = t633;

    // 0x140c6d82f: and esi, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x140c6d834: sub ecx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x140c6d836: sub ecx, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x140c6d838: and r8d, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x140c6d842: cmp edx, 0x1ffffffb
    *(bytes<0>*)<sym> = t638;

    // 0x140c6d84e: cmp eax, 3
    *(bytes<0>*)<sym> = t639;

    // 0x140c6d857: cmp r8d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x140c6d85d: add ebx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x140c6d85f: neg ebx
    *(bytes<0>*)<sym> = t642;

    // 0x140c6d861: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t643;

    // 0x140c6d876: movzx eax, al
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x140c6d8b4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t646;
    *(uint8_t*)0x7fff001fed6e = t647;
    *(uint8_t*)0x7fff001fed6d = t648;
    *(uint8_t*)0x7fff001fed6c = t649;
    *(uint8_t*)0x7fff001fed6b = t650;
    *(uint8_t*)0x7fff001fed6a = t651;
    *(uint8_t*)0x7fff001fed69 = t652;
    *(uint64_t*)0x7fff001fed68 = v10012;

    // 0x140c6d8eb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t653;
    *(uint8_t*)0x7fff001fed8e = t654;
    *(uint8_t*)0x7fff001fed8d = t655;
    *(uint8_t*)0x7fff001fed8c = t656;
    *(uint8_t*)0x7fff001fed8b = t657;
    *(uint8_t*)0x7fff001fed8a = t658;
    *(uint8_t*)0x7fff001fed89 = t659;
    *(uint64_t*)0x7fff001fed88 = v10080;

    // 0x140c6d8f8: mov ecx, edi
    *(bytes<0>*)<sym> = t660;

    // 0x140c6d8fa: and ecx, 0x4ebcaf
    *(bytes<0>*)<sym> = t661;

    // 0x140c6d900: add ecx, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x140c6d902: lea esi, [r13 - 0x314351]
    *(bytes<0>*)<sym> = t663;

    // 0x140c6d90e: and esi, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x140c6d910: neg ecx
    *(bytes<0>*)<sym> = t665;

    // 0x140c6d912: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t666;

    // 0x140c6d916: add r8d, 0xffcebcaf
    *(bytes<0>*)<sym> = t667;

    // 0x140c6d91d: and r8d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x140c6d92e: and r15d, 0xffa3ab21
    *(bytes<0>*)<sym> = t669;

    // 0x140c6d937: cmp esi, 0xcebcaf
    *(bytes<0>*)<sym> = t670;

    // 0x140c6d943: cmp r8d, esi
    *(bytes<0>*)<sym> = t671;

    // 0x140c6d95f: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v10231;

    // 0x140c6d963: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x140c6d967: add r9d, 0xffd1d590
    *(bytes<0>*)<sym> = t673;

    // 0x140c6d971: and esi, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x140c6d973: sub r9d, r15d
    *(bytes<0>*)<sym> = t675;

    // 0x140c6d976: sub r9d, r13d
    *(bytes<0>*)<sym> = t676;

    // 0x140c6d979: and ebx, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x140c6d983: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x140c6d992: and edi, 0x3353
    *(bytes<0>*)<sym> = t678;

    // 0x140c6d9ac: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t679;

    // 0x140c6d9b6: and eax, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140c6d9ba: cmp esi, 0xd1d590
    *(bytes<0>*)<sym> = t681;

    // 0x140c6d9c3: or edx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x140c6d9c7: cmp ebx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x140c6d9d4: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v10418;

    // 0x140c6d9db: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v10431;

    // 0x140c6d9e5: add r15d, r13d
    *(bytes<0>*)<sym> = t698;

    // 0x140c6d9e8: neg r15d
    *(bytes<0>*)<sym> = t699;

    // 0x140c6d9ed: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t700;

    // 0x140c6d9f8: and esi, r13d
    *(bytes<0>*)<sym> = t701;

    // 0x140c6d9fb: or esi, eax
    *(bytes<0>*)<sym> = t702;

    // 0x140c6d9fd: add esi, edi
    *(bytes<0>*)<sym> = t703;

    // 0x140c6d9ff: imul esi, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x140c6da02: add edx, r9d
    *(bytes<0>*)<sym> = t705;

    // 0x140c6da05: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t706;

    // 0x140c6da08: add eax, 0xffff99a9
    *(bytes<0>*)<sym> = t707;

    // 0x140c6da54: mov qword ptr [rbx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t708;
    *(uint8_t*)0x7fff001fee76 = t709;
    *(uint8_t*)0x7fff001fee75 = t710;
    *(uint8_t*)0x7fff001fee74 = t711;
    *(uint8_t*)0x7fff001fee73 = t712;
    *(uint8_t*)0x7fff001fee72 = t713;
    *(uint8_t*)0x7fff001fee71 = t714;
    *(uint64_t*)0x7fff001fee70 = v10619;

    // 0x140c6da88: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x49;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0xaa;
    *(uint8_t*)0x7fff001fedcb = 0xde;
    *(uint8_t*)0x7fff001fedca = 0xa1;
    *(uint8_t*)0x7fff001fedc9 = 0x3c;
    *(uint64_t*)0x7fff001fedc8 = v10671;

    // 0x140c6da99: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xb6;
    *(uint8_t*)0x7fff001fed66 = 0xa2;
    *(uint8_t*)0x7fff001fed65 = 0xc1;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0x21;
    *(uint8_t*)0x7fff001fed62 = 0x5e;
    *(uint8_t*)0x7fff001fed61 = 0xc3;
    *(uint64_t*)0x7fff001fed60 = v10692;

    // 0x140c6dab7: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10731;

    // 0x140c6dac5: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t715;
    *(uint8_t*)0x7fff001fee8e = t716;
    *(uint8_t*)0x7fff001fee8d = t717;
    *(uint8_t*)0x7fff001fee8c = t718;
    *(uint8_t*)0x7fff001fee8b = t719;
    *(uint8_t*)0x7fff001fee8a = t720;
    *(uint8_t*)0x7fff001fee89 = t721;
    *(uint64_t*)0x7fff001fee88 = v10761;

    // 0x140c6db16: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t722;
    *(uint8_t*)0x7fff001fedc6 = t723;
    *(uint8_t*)0x7fff001fedc5 = t724;
    *(uint8_t*)0x7fff001fedc4 = t725;
    *(uint8_t*)0x7fff001fedc3 = t726;
    *(uint8_t*)0x7fff001fedc2 = t727;
    *(uint8_t*)0x7fff001fedc1 = t728;
    *(uint64_t*)0x7fff001fedc0 = v10829;

    // 0x140c6db48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x98;
    *(uint8_t*)0x7fff001fedde = 0x31;
    *(uint8_t*)0x7fff001feddd = 0xca;
    *(uint8_t*)0x7fff001feddc = 0xe2;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0xa3;
    *(uint8_t*)0x7fff001fedd9 = 0x26;
    *(uint64_t*)0x7fff001fedd8 = v10880;

    // 0x140c6db5b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t729;
    *(uint8_t*)0x7fff001fee16 = t730;
    *(uint8_t*)0x7fff001fee15 = t731;
    *(uint8_t*)0x7fff001fee14 = t732;
    *(uint8_t*)0x7fff001fee13 = t733;
    *(uint8_t*)0x7fff001fee12 = t734;
    *(uint8_t*)0x7fff001fee11 = t735;
    *(uint64_t*)0x7fff001fee10 = v10905;

    // 0x140c6dc07: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t736;
    *(uint8_t*)0x7fff001fef2e = t737;
    *(uint8_t*)0x7fff001fef2d = t738;
    *(uint8_t*)0x7fff001fef2c = t739;
    *(uint8_t*)0x7fff001fef2b = t740;
    *(uint8_t*)0x7fff001fef2a = t741;
    *(uint8_t*)0x7fff001fef29 = t742;
    *(uint64_t*)0x7fff001fef28 = v11110;

    // 0x140c6dc67: mov qword ptr [rdx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t743;
    *(uint8_t*)0x7fff001fef36 = t744;
    *(uint8_t*)0x7fff001fef35 = t745;
    *(uint8_t*)0x7fff001fef34 = t746;
    *(uint8_t*)0x7fff001fef33 = t747;
    *(uint8_t*)0x7fff001fef32 = t748;
    *(uint8_t*)0x7fff001fef31 = t749;
    *(uint64_t*)0x7fff001fef30 = v11245;

    // 0x140c6dc95: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t750;
    *(uint8_t*)0x7fff001fef3e = t751;
    *(uint8_t*)0x7fff001fef3d = t752;
    *(uint8_t*)0x7fff001fef3c = t753;
    *(uint8_t*)0x7fff001fef3b = t754;
    *(uint8_t*)0x7fff001fef3a = t755;
    *(uint8_t*)0x7fff001fef39 = t756;
    *(uint64_t*)0x7fff001fef38 = v11300;

    // 0x140c6dce9: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v11415;

    // 0x140c6dd65: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v11544;

    // 0x14048e19b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14048e1a0;

    // 0x14048e1a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14048e1ac;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t771;
    *(uint8_t*)0x9831cae27ba3261c = t771;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t772;
    *(uint8_t*)0x9831cae27ba3261c = t772;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t773;
    *(uint8_t*)0x9831cae27ba3261c = t773;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t774;
    *(uint8_t*)0x9831cae27ba3261c = t774;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t775;
    *(uint8_t*)0x9831cae27ba3261c = t775;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t776;
    *(uint8_t*)0x9831cae27ba3261c = t776;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t777;
    *(uint8_t*)0x9831cae27ba3261c = t777;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t778;
    *(uint8_t*)0x9831cae27ba3261c = t778;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t779;
    *(uint8_t*)0x9831cae27ba3261c = t779;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t780;
    *(uint8_t*)0x9831cae27ba3261c = t780;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t781;
    *(uint8_t*)0x9831cae27ba3261c = t781;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t782;
    *(uint8_t*)0x9831cae27ba3261c = t782;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t783;
    *(uint8_t*)0x9831cae27ba3261c = t783;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t784;
    *(uint8_t*)0x9831cae27ba3261c = t784;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t785;
    *(uint8_t*)0x9831cae27ba3261c = t785;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t786;
    *(uint8_t*)0x9831cae27ba3261c = t786;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t787;
    *(uint8_t*)0x9831cae27ba3261c = t787;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t788;
    *(uint8_t*)0x9831cae27ba3261c = t788;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t789;
    *(uint8_t*)0x9831cae27ba3261c = t789;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t790;
    *(uint8_t*)0x9831cae27ba3261c = t790;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t791;
    *(uint8_t*)0x9831cae27ba3261c = t791;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t792;
    *(uint8_t*)0x9831cae27ba3261c = t792;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t793;
    *(uint8_t*)0x9831cae27ba3261c = t793;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t794;
    *(uint8_t*)0x9831cae27ba3261c = t794;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t795;
    *(uint8_t*)0x9831cae27ba3261c = t795;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t796;
    *(uint8_t*)0x9831cae27ba3261c = t796;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t797;
    *(uint8_t*)0x9831cae27ba3261c = t797;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t798;
    *(uint8_t*)0x9831cae27ba3261c = t798;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t799;
    *(uint8_t*)0x9831cae27ba3261c = t799;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t800;
    *(uint8_t*)0x9831cae27ba3261c = t800;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t801;
    *(uint8_t*)0x9831cae27ba3261c = t801;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t802;
    *(uint8_t*)0x9831cae27ba3261c = t802;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t803;
    *(uint8_t*)0x9831cae27ba3261c = t803;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t804;
    *(uint8_t*)0x9831cae27ba3261c = t804;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t805;
    *(uint8_t*)0x9831cae27ba3261c = t805;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t806;
    *(uint8_t*)0x9831cae27ba3261c = t806;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t807;
    *(uint8_t*)0x9831cae27ba3261c = t807;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t808;
    *(uint8_t*)0x9831cae27ba3261c = t808;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t809;
    *(uint8_t*)0x9831cae27ba3261c = t809;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t810;
    *(uint8_t*)0x9831cae27ba3261c = t810;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t811;
    *(uint8_t*)0x9831cae27ba3261c = t811;
```
