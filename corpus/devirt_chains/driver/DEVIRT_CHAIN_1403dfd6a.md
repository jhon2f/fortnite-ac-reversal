# Devirtualized pseudocode — chain driver_1403dfd6a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dfd6a` |
| seed | `0x3a4118ca2b55a1d7` |
| insns_emulated | `3719` |
| expected_insns | `1143` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7b5cc74763f61f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1062 |
| raw mem_writes | 6312 |
| stmts after lifting | 2430 |
| constant-only writes before fold | 1337 |
| constant-only writes after fold  | 1337 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 722 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xf7b5cc74763e27b
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf7b5cc74763f621
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3232)
    t3 = concat(extract<63:8>(v3233), 0x1)
    t4 = (v5242 ^ v5238)
    t5 = (v5244 * v5238)
    t6 = (v5255 >> 0x3c)
    t7 = (v5264 >> 0x20)
    t8 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
    t9 = (v5282 ^ v5280)
   t10 = (v5284 * v5280)
   t11 = (v5295 >> 0x3c)
   t12 = (v5304 >> 0x20)
   t13 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t14 = (v5273 ^ v5251)
   t15 = (v5320 * v5238)
   t16 = (v5313 ^ v5291)
   t17 = (v5331 * v5280)
   t18 = (v5344 ^ v5342)
   t19 = (v5346 * v5342)
   t20 = (v5357 >> 0x3c)
   t21 = (v5366 >> 0x20)
   t22 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t23 = (v5375 ^ v5353)
   t24 = (v5382 * v5342)
   t25 = (v5389 ^ v5327)
   t26 = (v5402 ^ v5400)
   t27 = (v5404 * v5400)
   t28 = (v5415 >> 0x3c)
   t29 = (v5424 >> 0x20)
   t30 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
   t31 = (v5440 ^ v5393)
   t32 = (v5433 ^ v5411)
   t33 = (v5449 * v5400)
   t34 = (v5456 ^ v5327)
   t35 = (v5467 ^ v5460)
   t36 = (v5338 ^ v5327)
   t37 = (v5494 + v5476)
   t38 = (v5469 | v5442)
   t39 = concat(0x0, ((v5516 == 1) ? 0x1 : 0x0))
   t40 = (v5522 ^ v5520)
   t41 = (v5524 * v5520)
   t42 = (v5535 >> 0x3c)
   t43 = (v5544 >> 0x20)
   t44 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
   t45 = (v5553 ^ v5531)
   t46 = (v5560 * v5520)
   t47 = (v5567 ^ v5327)
   t48 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5598)
   t50 = (v5496 * v5606)
   t51 = (v5672 - v5679)
   t52 = (v5691 + v5683)
   t53 = (v5782 - v5705)
   t54 = (v5764 - v5705)
   t55 = (v5809 - v5805)
   t56 = (v5865 + v5817)
   t57 = (v6250 - v5705)
   t58 = (v6252 - v5805)
   t59 = (v6287 + v6279)
   t60 = (v6321 + v5705)
   t61 = (v6344 - v6336)
   t62 = (v6358 ^ v6354)
   t63 = (v6360 * v6354)
   t64 = (v6371 >> 0x3c)
   t65 = (v6380 >> 0x20)
   t66 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
   t67 = (v6398 ^ v6396)
   t68 = (v6400 * v6396)
   t69 = (v6411 >> 0x3c)
   t70 = (v6420 >> 0x20)
   t71 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
   t72 = (v6389 ^ v6367)
   t73 = (v6436 * v6354)
   t74 = (v6429 ^ v6407)
   t75 = (v6447 * v6396)
   t76 = (v6443 ^ v6454)
   t77 = concat(extract<63:8>(v6407), ((v6501 == 1) ? 0x1 : 0x0))
   t78 = (v6511 ^ v6509)
   t79 = (v6513 * v6509)
   t80 = (v6524 >> 0x3c)
   t81 = (v6533 >> 0x20)
   t82 = (v6535 >> (zext<64>(extract<7:0>(v6526)) & 0x3f))
   t83 = (v6542 ^ v6520)
   t84 = (v6549 * v6509)
   t85 = (v6556 ^ v6454)
   t86 = concat(0x53ab71782918f1, ((v6575 == 1) ? 0x1 : 0x0))
   t87 = (v6585 ^ v6583)
   t88 = (v6587 * v6583)
   t89 = (v6598 >> 0x3c)
   t90 = (v6607 >> 0x20)
   t91 = (v6609 >> (zext<64>(extract<7:0>(v6600)) & 0x3f))
   t92 = (v6616 ^ v6594)
   t93 = (v6623 * v6583)
   t94 = (v6630 ^ v6454)
   t95 = concat(0x0, ((v6649 == 1) ? 0x1 : 0x0))
   t96 = (v6659 ^ v6657)
   t97 = (v6661 * v6657)
   t98 = (v6672 >> 0x3c)
   t99 = (v6681 >> 0x20)
  t100 = (v6683 >> (zext<64>(extract<7:0>(v6674)) & 0x3f))
  t101 = (v6690 ^ v6668)
  t102 = (v6697 * v6657)
  t103 = (v6704 ^ v6454)
  t104 = (v6708 - v5705)
  t105 = (v6715 - v5805)
  t106 = (v6739 - v6482)
  t107 = (v6755 + v6747)
  t108 = (v5705 + v2794)
  t109 = (v6765 + v6321)
  t110 = (v6781 + v6482)
  t111 = (v6797 + v6789)
  t112 = concat(0x53ab71782918f1, (((v6575 == 1) ? 0x1 : 0x0) & ((v6501 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x53ab71782918f1, ((((v6575 == 1) ? 0x1 : 0x0) & ((v6501 == 1) ? 0x1 : 0x0)) & ((v6649 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v6822)
  t115 = zext<?>(v6825)
  t116 = (v6757 * v6826)
  t117 = (v6799 + v6844)
  t118 = (v6869 & v6871)
  t119 = zext<?>(v6891)
  t120 = zext<?>(v6896)
  t121 = zext<?>(v6905)
  t122 = (v6914 >> 0x1d)
  t123 = zext<?>(v6932)
  t124 = (v6940 * v6942)
  t125 = (v6942 * v6959)
  t126 = zext<?>(v6967)
  t127 = zext<?>(v6970)
  t128 = zext<?>(v6978)
  t129 = zext<?>(v6986)
  t130 = (v7003 >> 0x1e)
  t131 = zext<?>(v7012)
  t132 = zext<?>(v7015)
  t133 = zext<?>(v7030)
  t134 = concat(0x0, (((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7073)
  t137 = zext<?>(v7084)
  t138 = zext<?>(v7092)
  t139 = zext<?>(v7101)
  t140 = zext<?>(v7110)
  t141 = (v7102 << 0x1e)
  t142 = (v6987 | v7118)
  t143 = (v7132 >> 0x3b)
  t144 = (v7157 >> 0x3c)
  t145 = concat(0x6000000004, (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7185)
  t147 = concat(extract<63:8>(v7186), ((v7199 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7199 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7199 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v7186), (((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7227)
  t152 = zext<?>(v7236)
  t153 = concat(extract<63:8>(v7085), ((v7250 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, ((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, (((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)) | (((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, extract<7:0>(v7159))
  t157 = concat(0x0, (extract<7:0>(v7159) + (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7199 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))))
  t158 = concat(0x0, ((extract<7:0>(v7159) + (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7199 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))) - (((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)) | (((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0))))
  t159 = (v7300 & v7125)
  t160 = zext<?>(v7310)
  t161 = (v7311 << 0x3c)
  t162 = (v7302 + v6961)
  t163 = (v7320 + v7313)
  t164 = (v7336 * v2807)
  t165 = (v7347 + v7347)
  t166 = (v6867 + v7357)
  t167 = (v7359 - v7349)
  t168 = (v6867 >> 0x22)
  t169 = zext<?>(v7391)
  t170 = (v7380 & v7431)
  t171 = (v7361 & v7431)
  t172 = (v7382 >> 0x23)
  t173 = zext<?>(v7471)
  t174 = (v7363 & v7431)
  t175 = zext<?>(v7495)
  t176 = (v7496 << 0x23)
  t177 = (v7512 + v7480)
  t178 = (v7519 + v7504)
  t179 = (v7527 - v7427)
  t180 = (v7551 + v7549)
  t181 = (v7415 - v7549)
  t182 = (v7504 + v7357)
  t183 = (v7569 - v7427)
  t184 = (v7615 | v6469)
  t185 = (v7607 * v7617)
  t186 = (v7624 + v7599)
  t187 = (v7636 | v7425)
  t188 = (v7676 * v7669)
  t189 = (v7682 + v7678)
  t190 = (v7684 * v2820)
  t191 = (v7696 * v7669)
  t192 = (v7702 + v7698)
  t193 = (v7704 * v2965)
  t194 = (v7773 * v7638)
  t195 = (v7811 * v7669)
  t196 = (v7817 + v7813)
  t197 = (v7819 * v3017)
  t198 = (v7831 * v7669)
  t199 = (v7837 + v7833)
  t200 = (v7839 * v3030)
  t201 = (v7851 * v7669)
  t202 = (v7857 + v7853)
  t203 = (v7859 * v3043)
  t204 = concat(0x0, ((v6501 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v6501 == 1) ? 0x1 : 0x0) & ((v6649 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((v6501 == 1) ? 0x1 : 0x0) & ((v6649 == 1) ? 0x1 : 0x0)) & ((v6575 == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v7803), 0x1)
  t208 = zext<?>(v8099)
  t209 = zext<?>(v8102)
  t210 = zext<?>(v8110)
  t211 = concat(extract<63:8>(v7803), 0x0)
  t212 = (v8141 * v7895)
  t213 = (v8152 + v3306)
  t214 = (v3325 + zext<?>(v8158))
  t215 = (v8198 * v8194)
  t216 = (v8200 + v5592)
  t217 = (v8212 * v8196)
  t218 = (v8218 * v8196)
  t219 = (v8229 * v8231)
  t220 = (v8237 + v8233)
  t221 = (v8257 + v8285)
  t222 = (v8273 - v8285)
  t223 = (v8265 - v8285)
  t224 = (v8327 * v8339)
  t225 = (v8346 + v8319)
  t226 = (v8369 + v5476)
  t227 = (v8371 * v8231)
  t228 = (v8383 - v8379)
  t229 = (v8397 - v8379)
  t230 = (v8399 - v8393)
  t231 = (v8417 + v8415)
  t232 = (v8379 + v2794)
  t233 = (v8427 + v8393)
  t234 = (v8443 + v8435)
  t235 = (v8476 * v8231)
  t236 = (v8490 + v8482)
  t237 = (v8482 - v8500)
  t238 = (v8512 + v8504)
  t239 = (v8534 + v8526)
  t240 = (v8556 + v8548)
  t241 = (v8548 - v8566)
  t242 = (v8578 + v8570)
  t243 = (v8580 * v6826)
  t244 = (v8478 + v2991)
  t245 = (v8600 + v8500)
  t246 = (v8624 + v8566)
  t247 = (v8632 + v8588)
  t248 = (v8640 + v6848)
  t249 = (v8656 + v8648)
  t250 = zext<?>(v8746)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v2807)
  t336 = extract<55:48>(v2807)
  t337 = extract<47:40>(v2807)
  t338 = extract<39:32>(v2807)
  t339 = extract<31:24>(v2807)
  t340 = extract<23:16>(v2807)
  t341 = extract<15:8>(v2807)
  t342 = extract<63:56>(v2820)
  t343 = extract<55:48>(v2820)
  t344 = extract<47:40>(v2820)
  t345 = extract<39:32>(v2820)
  t346 = extract<31:24>(v2820)
  t347 = extract<23:16>(v2820)
  t348 = extract<15:8>(v2820)
  t349 = extract<63:56>(v2965)
  t350 = extract<55:48>(v2965)
  t351 = extract<47:40>(v2965)
  t352 = extract<39:32>(v2965)
  t353 = extract<31:24>(v2965)
  t354 = extract<23:16>(v2965)
  t355 = extract<15:8>(v2965)
  t356 = extract<63:56>(v2978)
  t357 = extract<55:48>(v2978)
  t358 = extract<47:40>(v2978)
  t359 = extract<39:32>(v2978)
  t360 = extract<31:24>(v2978)
  t361 = extract<23:16>(v2978)
  t362 = extract<15:8>(v2978)
  t363 = extract<63:56>(v3017)
  t364 = extract<55:48>(v3017)
  t365 = extract<47:40>(v3017)
  t366 = extract<39:32>(v3017)
  t367 = extract<31:24>(v3017)
  t368 = extract<23:16>(v3017)
  t369 = extract<15:8>(v3017)
  t370 = extract<63:56>(v3030)
  t371 = extract<55:48>(v3030)
  t372 = extract<47:40>(v3030)
  t373 = extract<39:32>(v3030)
  t374 = extract<31:24>(v3030)
  t375 = extract<23:16>(v3030)
  t376 = extract<15:8>(v3030)
  t377 = extract<63:56>(v3043)
  t378 = extract<55:48>(v3043)
  t379 = extract<47:40>(v3043)
  t380 = extract<39:32>(v3043)
  t381 = extract<31:24>(v3043)
  t382 = extract<23:16>(v3043)
  t383 = extract<15:8>(v3043)
  t384 = extract<63:56>(v3056)
  t385 = extract<55:48>(v3056)
  t386 = extract<47:40>(v3056)
  t387 = extract<39:32>(v3056)
  t388 = extract<31:24>(v3056)
  t389 = extract<23:16>(v3056)
  t390 = extract<15:8>(v3056)
  t391 = extract<63:56>(v3095)
  t392 = extract<55:48>(v3095)
  t393 = extract<47:40>(v3095)
  t394 = extract<39:32>(v3095)
  t395 = extract<31:24>(v3095)
  t396 = extract<23:16>(v3095)
  t397 = extract<15:8>(v3095)
  t398 = extract<31:0>(v2856)
  t399 = extract<63:56>(v5476)
  t400 = extract<55:48>(v5476)
  t401 = extract<47:40>(v5476)
  t402 = extract<39:32>(v5476)
  t403 = extract<31:24>(v5476)
  t404 = extract<23:16>(v5476)
  t405 = extract<15:8>(v5476)
  t406 = (v5571 - v5578)
  t407 = (extract<31:0>(v5596) & extract<31:0>(v5518))
  t408 = extract<63:56>(v5599)
  t409 = extract<55:48>(v5599)
  t410 = extract<47:40>(v5599)
  t411 = extract<39:32>(v5599)
  t412 = extract<31:24>(v5598)
  t413 = extract<23:16>(v5598)
  t414 = extract<15:8>(v5598)
  t415 = extract<63:56>(v6321)
  t416 = extract<55:48>(v6321)
  t417 = extract<47:40>(v6321)
  t418 = extract<39:32>(v6321)
  t419 = extract<31:24>(v6321)
  t420 = extract<23:16>(v6321)
  t421 = extract<15:8>(v6321)
  t422 = (v6486 - v6493)
  t423 = (v6560 - v6567)
  t424 = ((v6575 == 1) ? 0x1 : 0x0)
  t425 = (v6634 - v6641)
  t426 = ((v6649 == 1) ? 0x1 : 0x0)
  t427 = ((((v6575 == 1) ? 0x1 : 0x0) & ((v6501 == 1) ? 0x1 : 0x0)) & ((v6649 == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v6821)
  t429 = (v6822 & 0x1)
  t430 = extract<63:56>(v6826)
  t431 = extract<55:48>(v6826)
  t432 = extract<47:40>(v6826)
  t433 = extract<39:32>(v6826)
  t434 = extract<31:24>(v6825)
  t435 = extract<23:16>(v6825)
  t436 = extract<15:8>(v6825)
  t437 = extract<63:56>(v6848)
  t438 = extract<55:48>(v6848)
  t439 = extract<47:40>(v6848)
  t440 = extract<39:32>(v6848)
  t441 = extract<31:24>(v6848)
  t442 = extract<23:16>(v6848)
  t443 = extract<15:8>(v6848)
  t444 = extract<63:56>(v6873)
  t445 = extract<55:48>(v6873)
  t446 = extract<47:40>(v6873)
  t447 = extract<39:32>(v6873)
  t448 = extract<31:24>(v6873)
  t449 = extract<23:16>(v6873)
  t450 = extract<15:8>(v6873)
  t451 = extract<31:0>((v6871 + v6356))
  t452 = (v6891 - extract<31:0>(v6873))
  t453 = (v6896 - extract<31:0>(v6873))
  t454 = (extract<31:0>(v6916) & 0x30000)
  t455 = extract<63:56>(v6944)
  t456 = extract<55:48>(v6944)
  t457 = extract<47:40>(v6944)
  t458 = extract<39:32>(v6944)
  t459 = extract<31:24>(v6944)
  t460 = extract<23:16>(v6944)
  t461 = extract<15:8>(v6944)
  t462 = extract<31:0>(v6867)
  t463 = (v6967 & 0x3fffffff)
  t464 = (v6891 & 0x3fffffff)
  t465 = (v6905 & 0x3fffffff)
  t466 = extract<31:0>(v7005)
  t467 = (v7012 & 0x3fffffff)
  t468 = extract<31:24>(v7015)
  t469 = extract<23:16>(v7015)
  t470 = extract<15:8>(v7015)
  t471 = extract<7:0>(v7015)
  t472 = (extract<31:0>(v7005) + 0x18000)
  t473 = (v6970 - v6978)
  t474 = (v6986 - v6978)
  t475 = (v7030 + extract<31:0>(v7054))
  t476 = (v7073 & 0x3fffffff)
  t477 = (v7073 - v6932)
  t478 = (v7092 - extract<31:0>(v7071))
  t479 = (0x3fffffff & v7101)
  t480 = (v7015 - v7084)
  t481 = (0x18000 + extract<31:0>(v7054))
  t482 = (v7185 & 0x3fffffff)
  t483 = (v7110 - v7084)
  t484 = (v6932 + extract<31:0>(v7071))
  t485 = -(v7227)
  t486 = (v7236 & 0x3fffffff)
  t487 = ((extract<7:0>(v7159) + (((((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0) & ((v7199 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))) - (((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)) | (((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0)))
  t488 = zext<?>(v7309)
  t489 = (extract<31:0>(v7384) & 0x1800)
  t490 = (v7440 - v7433)
  t491 = ((0xc00 + extract<31:0>(v7447)) + zext<?>(v7465))
  t492 = (v7440 - v7480)
  t493 = (v7471 - (v7391 + zext<?>(v7489)))
  t494 = extract<63:56>(v7617)
  t495 = extract<55:48>(v7617)
  t496 = extract<47:40>(v7617)
  t497 = extract<39:32>(v7617)
  t498 = extract<31:24>(v7617)
  t499 = extract<23:16>(v7617)
  t500 = extract<15:8>(v7617)
  t501 = extract<63:56>(v8006)
  t502 = extract<55:48>(v8006)
  t503 = extract<47:40>(v8006)
  t504 = extract<39:32>(v8006)
  t505 = extract<31:24>(v8006)
  t506 = extract<23:16>(v8006)
  t507 = extract<15:8>(v8006)
  t508 = extract<63:56>(v7628)
  t509 = extract<55:48>(v7628)
  t510 = extract<47:40>(v7628)
  t511 = extract<39:32>(v7628)
  t512 = extract<31:24>(v7628)
  t513 = extract<23:16>(v7628)
  t514 = extract<15:8>(v7628)
  t515 = extract<63:56>(v7692)
  t516 = extract<55:48>(v7692)
  t517 = extract<47:40>(v7692)
  t518 = extract<39:32>(v7692)
  t519 = extract<31:24>(v7692)
  t520 = extract<23:16>(v7692)
  t521 = extract<15:8>(v7692)
  t522 = extract<63:56>(v7712)
  t523 = extract<55:48>(v7712)
  t524 = extract<47:40>(v7712)
  t525 = extract<39:32>(v7712)
  t526 = extract<31:24>(v7712)
  t527 = extract<23:16>(v7712)
  t528 = extract<15:8>(v7712)
  t529 = extract<63:56>(v7803)
  t530 = extract<55:48>(v7803)
  t531 = extract<47:40>(v7803)
  t532 = extract<39:32>(v7803)
  t533 = extract<31:24>(v7803)
  t534 = extract<23:16>(v7803)
  t535 = extract<15:8>(v7803)
  t536 = extract<63:56>(v7827)
  t537 = extract<55:48>(v7827)
  t538 = extract<47:40>(v7827)
  t539 = extract<39:32>(v7827)
  t540 = extract<31:24>(v7827)
  t541 = extract<23:16>(v7827)
  t542 = extract<15:8>(v7827)
  t543 = extract<63:56>(v7847)
  t544 = extract<55:48>(v7847)
  t545 = extract<47:40>(v7847)
  t546 = extract<39:32>(v7847)
  t547 = extract<31:24>(v7847)
  t548 = extract<23:16>(v7847)
  t549 = extract<15:8>(v7847)
  t550 = extract<63:56>(v7867)
  t551 = extract<55:48>(v7867)
  t552 = extract<47:40>(v7867)
  t553 = extract<39:32>(v7867)
  t554 = extract<31:24>(v7867)
  t555 = extract<23:16>(v7867)
  t556 = extract<15:8>(v7867)
  t557 = ((((v6501 == 1) ? 0x1 : 0x0) & ((v6649 == 1) ? 0x1 : 0x0)) & ((v6575 == 1) ? 0x1 : 0x0))
  t558 = zext<?>(v8098)
  t559 = (v8099 | 0x2ca9ad23)
  t560 = (v8102 & 0x1)
  t561 = extract<63:56>(v8156)
  t562 = extract<55:48>(v8156)
  t563 = extract<47:40>(v8156)
  t564 = extract<39:32>(v8156)
  t565 = extract<31:24>(v8156)
  t566 = extract<23:16>(v8156)
  t567 = extract<15:8>(v8156)
  t568 = extract<63:56>(v8164)
  t569 = extract<55:48>(v8164)
  t570 = extract<47:40>(v8164)
  t571 = extract<39:32>(v8164)
  t572 = extract<31:24>(v8164)
  t573 = extract<23:16>(v8164)
  t574 = extract<15:8>(v8164)
  t575 = extract<63:56>(v8350)
  t576 = extract<55:48>(v8350)
  t577 = extract<47:40>(v8350)
  t578 = extract<39:32>(v8350)
  t579 = extract<31:24>(v8350)
  t580 = extract<23:16>(v8350)
  t581 = extract<15:8>(v8350)
  t582 = extract<63:56>(v8457)
  t583 = extract<55:48>(v8457)
  t584 = extract<47:40>(v8457)
  t585 = extract<39:32>(v8457)
  t586 = extract<31:24>(v8457)
  t587 = extract<23:16>(v8457)
  t588 = extract<15:8>(v8457)
  t589 = concat(v8184, v8185, v8186, v8187, v8188, v8189, v8190, v8191, v8173, v8174, v8175, v8176, v8177, v8178, v8179, v8180)
  t590 = extract<7:0>(v8724)
  t591 = (0x2 * extract<7:0>(v8724))
  t592 = (0x3 * extract<7:0>(v8724))
  t593 = (0x4 * extract<7:0>(v8724))
  t594 = (0x5 * extract<7:0>(v8724))
  t595 = (0x6 * extract<7:0>(v8724))
  t596 = (0x7 * extract<7:0>(v8724))
  t597 = (0x8 * extract<7:0>(v8724))
  t598 = (0x9 * extract<7:0>(v8724))
  t599 = (0xa * extract<7:0>(v8724))
  t600 = (0xb * extract<7:0>(v8724))
  t601 = (0xc * extract<7:0>(v8724))
  t602 = (0xd * extract<7:0>(v8724))
  t603 = (0xe * extract<7:0>(v8724))
  t604 = (0xf * extract<7:0>(v8724))
  t605 = (0x10 * extract<7:0>(v8724))
  t606 = (0x11 * extract<7:0>(v8724))
  t607 = (0x12 * extract<7:0>(v8724))
  t608 = (0x13 * extract<7:0>(v8724))
  t609 = (0x14 * extract<7:0>(v8724))
  t610 = (0x15 * extract<7:0>(v8724))
  t611 = (0x16 * extract<7:0>(v8724))
  t612 = (0x17 * extract<7:0>(v8724))
  t613 = (0x18 * extract<7:0>(v8724))
  t614 = (0x19 * extract<7:0>(v8724))
  t615 = (0x1a * extract<7:0>(v8724))
  t616 = (0x1b * extract<7:0>(v8724))
  t617 = (0x1c * extract<7:0>(v8724))
  t618 = (0x1d * extract<7:0>(v8724))
  t619 = (0x1e * extract<7:0>(v8724))
  t620 = (0x1f * extract<7:0>(v8724))
  t621 = (0x20 * extract<7:0>(v8724))
  t622 = (0x21 * extract<7:0>(v8724))
  t623 = (0x22 * extract<7:0>(v8724))
  t624 = (0x23 * extract<7:0>(v8724))
  t625 = (0x24 * extract<7:0>(v8724))
  t626 = (0x25 * extract<7:0>(v8724))
  t627 = (0x26 * extract<7:0>(v8724))
  t628 = (0x27 * extract<7:0>(v8724))
  t629 = (0x28 * extract<7:0>(v8724))
  t630 = (0x29 * extract<7:0>(v8724))
  t631 = (0x2a * extract<7:0>(v8724))
  t632 = (0x2b * extract<7:0>(v8724))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141706494: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bc2121: mov rbp, rsp
    rbp = v2770;

    // 0x142bc212b: mov r14, r12
    r14 = v2673;

    // 0x142bc212e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142bc2139: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142bc2142: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142bc214e: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x142bc2156: mov r8, qword ptr [r14 + 0x198]
    r8 = v2731;

    // 0x142bc2177: setb bl
    rbx = t1;

    // 0x142bc2190: mov rdi, rsi
    rdi = v2879;

    // 0x142bc219d: mov rdx, rax
    rdx = v2885;

    // 0x142bc21bb: imul rsi, rdi
    rsi = v2905;

    // 0x142bc21bf: mov r9, rdi
    r9 = v2881;

    // 0x142bc21d7: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2054;

    // 0x142bc21e2: mov rsi, qword ptr [r14 + 0x88]
    rsi = v2058;

    // 0x142bc21f0: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x142bc21fe: mov rsi, qword ptr [r14 + 0xf0]
    rsi = v2406;

    // 0x142bc2209: mov rsi, qword ptr [r14 + 0xf8]
    rsi = v2053;

    // 0x142bc2217: mov rsi, qword ptr [r14 + 0x100]
    rsi = v2055;

    // 0x142bc2225: mov rsi, qword ptr [r14 + 0x150]
    rsi = v2403;

    // 0x142bc2233: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x142bc225a: mov rsi, qword ptr [r14 + 0x170]
    rsi = v2049;

    // 0x142bc2283: mov rsi, rax
    rsi = v2885;

    // 0x142bc2296: imul rdi, r9
    rdi = v3136;

    // 0x142bc229a: mov r10, r9
    r10 = v2930;

    // 0x142bc22c2: mov rdx, rax
    rdx = v2885;

    // 0x142bc22e8: mov edx, ebx
    rdx = t2;

    // 0x142bc22ea: or dl, dil
    rdx = t3;

    // 0x142bc22ed: mov r9, rdi
    r9 = v3230;

    // 0x142bc22f7: imul rsi, rdx
    rsi = v3205;

    // 0x142bc2360: mov rsi, rax
    rsi = v2885;

    // 0x142bc2373: imul rdi, rdx
    rdi = v3392;

    // 0x142bc23a6: mov rdi, r8
    rdi = v2835;

    // 0x142bc23b9: imul rsi, r10
    rsi = v3471;

    // 0x142bc23d6: imul rdx, r9
    rdx = v3501;

    // 0x142bc2403: mov r9, rdi
    r9 = v3459;

    // 0x142bc2417: mov rdi, r8
    rdi = v3539;

    // 0x142bc2421: mov rcx, rdi
    rcx = v3592;

    // 0x142bc2428: mov rax, rdi
    rax = v3592;

    // 0x142bc2450: mov rsi, r8
    rsi = v3539;

    // 0x142bc245a: mov rcx, rsi
    rcx = v3653;

    // 0x142bc2461: mov rdi, rsi
    rdi = v3653;

    // 0x142bc2475: mov rbx, rdi
    rbx = v3689;

    // 0x142bc248f: mov rsi, r8
    rsi = v3539;

    // 0x142bc2499: mov rcx, rsi
    rcx = v3722;

    // 0x142bc24a0: mov rdi, rsi
    rdi = v3722;

    // 0x142bc24d7: mov rsi, r8
    rsi = v3539;

    // 0x142bc24e1: mov rcx, rsi
    rcx = v3816;

    // 0x142bc24e8: mov rdi, rsi
    rdi = v3816;

    // 0x142bc24ef: shr rdi, cl
    rdi = v3831;

    // 0x142bc253d: mov r9, r8
    r9 = v3539;

    // 0x142bc2540: mov rdi, r8
    rdi = v3539;

    // 0x142bc254a: mov rcx, rdi
    rcx = v3924;

    // 0x142bc2551: mov rax, rdi
    rax = v3924;

    // 0x142bc256f: mov rcx, r8
    rcx = v3969;

    // 0x142bc2576: mov r10, r8
    r10 = v3969;

    // 0x142bc2598: mov rdi, r9
    rdi = v3913;

    // 0x142bc25a6: mov rcx, rdi
    rcx = v4042;

    // 0x142bc25ad: mov r8, rdi
    r8 = v4042;

    // 0x142bc25c4: mov rax, rcx
    rax = v4073;

    // 0x142bc2614: mov rcx, r9
    rcx = v4182;

    // 0x142bc261b: mov r8, r9
    r8 = v4182;

    // 0x142bc2651: mov rdi, rcx
    rdi = v4253;

    // 0x142bc2658: sub rsi, r11
    rsi = v4260;

    // 0x142bc2665: sub rax, r11
    rax = v4287;

    // 0x142bc2668: lea rcx, [r11 + r15]
    rcx = v3541;

    // 0x142bc266c: mov r10, qword ptr [rbp - 0x78]
    r10 = v2930;

    // 0x142bc2674: add rcx, rsi
    rcx = v4303;

    // 0x142bc267b: sub rax, rsi
    rax = v4295;

    // 0x142bc267e: mov r9, rax
    r9 = v4330;

    // 0x142bc268b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3459;

    // 0x142bc26d3: add r15, rax
    r15 = v3541;

    // 0x142bc26da: sub rdx, rax
    rdx = v4425;

    // 0x142bc26dd: sub rcx, rax
    rcx = v4405;

    // 0x142bc26e4: add r15, rdx
    r15 = v4417;

    // 0x142bc26ee: sub rcx, rdx
    rcx = v4437;

    // 0x142bc26fe: mov rdi, rax
    rdi = v4478;

    // 0x142bc272b: mov rbx, rcx
    rbx = v4516;

    // 0x142bc2733: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3004;

    // 0x142bc2737: mov r8, rdx
    r8 = v4528;

    // 0x142bc274b: mov rcx, rsi
    rcx = v4553;

    // 0x142bc2759: mov r11, r12
    r11 = v4566;

    // 0x142bc276b: add r11, rax
    r11 = v4579;

    // 0x142bc2775: mov r14, r11
    r14 = v4594;

    // 0x142bc2778: add r11, rcx
    r11 = v4559;

    // 0x142bc277b: mov rax, qword ptr [rbp - 0x58]
    rax = v3230;

    // 0x142bc277f: imul r9, rax
    r9 = v4338;

    // 0x142bc2787: imul rdi, rax
    rdi = v4486;

    // 0x142bc2792: imul rbx, r10
    rbx = v4524;

    // 0x142bc27ab: mov rcx, r11
    rcx = v4615;

    // 0x142bc27dd: mov r13, rcx
    r13 = v4692;

    // 0x142bc283a: mov rax, qword ptr [rbp - 0x80]
    rax = v3004;

    // 0x142bc284f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4672;

    // 0x142bc28f3: imul rcx, qword ptr [rbp - 0x58]
    rcx = v5197;

    // 0x142bc2909: mov r10, qword ptr [rbp - 0x20]
    r10 = v3056;

    // 0x142bc290d: mov rdx, r10
    rdx = v5240;

    // 0x142bc2910: xor rdx, rax
    rdx = t4;

    // 0x142bc2913: imul rdx, rax
    rdx = t5;

    // 0x142bc2917: mov rcx, rdx
    rcx = v5251;

    // 0x142bc291a: shr rcx, 0x3c
    rcx = t6;

    // 0x142bc291e: mov rsi, rdx
    rsi = v5251;

    // 0x142bc2921: shr rsi, 0x20
    rsi = t7;

    // 0x142bc2925: shr rsi, cl
    rsi = t8;

    // 0x142bc2932: mov r8, r10
    r8 = v5240;

    // 0x142bc2935: xor r8, rdi
    r8 = t9;

    // 0x142bc2938: imul r8, rdi
    r8 = t10;

    // 0x142bc293c: mov rcx, r8
    rcx = v5291;

    // 0x142bc293f: shr rcx, 0x3c
    rcx = t11;

    // 0x142bc2943: mov r9, r8
    r9 = v5291;

    // 0x142bc2946: shr r9, 0x20
    r9 = t12;

    // 0x142bc294a: shr r9, cl
    r9 = t13;

    // 0x142bc294d: xor rsi, rdx
    rsi = t14;

    // 0x142bc2950: imul rsi, rax
    rsi = t15;

    // 0x142bc2954: xor r9, r8
    r9 = t16;

    // 0x142bc2957: imul r9, rdi
    r9 = t17;

    // 0x142bc2965: mov rdi, r10
    rdi = v5240;

    // 0x142bc2968: xor rdi, rdx
    rdi = t18;

    // 0x142bc296b: imul rdi, rdx
    rdi = t19;

    // 0x142bc296f: mov rcx, rdi
    rcx = v5353;

    // 0x142bc2972: shr rcx, 0x3c
    rcx = t20;

    // 0x142bc2976: mov rax, rdi
    rax = v5353;

    // 0x142bc2979: shr rax, 0x20
    rax = t21;

    // 0x142bc297d: shr rax, cl
    rax = t22;

    // 0x142bc2980: xor rax, rdi
    rax = t23;

    // 0x142bc2983: imul rax, rdx
    rax = t24;

    // 0x142bc2987: xor rax, rsi
    rax = t25;

    // 0x142bc2994: mov rdi, r10
    rdi = v5240;

    // 0x142bc2997: xor rdi, rdx
    rdi = t26;

    // 0x142bc299a: imul rdi, rdx
    rdi = t27;

    // 0x142bc299e: mov rcx, rdi
    rcx = v5411;

    // 0x142bc29a1: shr rcx, 0x3c
    rcx = t28;

    // 0x142bc29a5: mov r8, rdi
    r8 = v5411;

    // 0x142bc29a8: shr r8, 0x20
    r8 = t29;

    // 0x142bc29ac: shr r8, cl
    r8 = t30;

    // 0x142bc29b9: xor rcx, rax
    rcx = t31;

    // 0x142bc29bc: xor r8, rdi
    r8 = t32;

    // 0x142bc29bf: imul r8, rdx
    r8 = t33;

    // 0x142bc29c3: xor r8, rsi
    r8 = t34;

    // 0x142bc29d0: xor rdi, r8
    rdi = t35;

    // 0x142bc29d3: xor r9, rsi
    r9 = t36;

    // 0x142bc29e4: add rax, r9
    rax = t37;

    // 0x142bc29e9: or rdi, rcx
    rdi = t38;

    // 0x142bc29ec: sete dl
    rdx = t39;

    // 0x142bc29f9: mov r9, r10
    r9 = v5240;

    // 0x142bc29fc: xor r9, rdi
    r9 = t40;

    // 0x142bc29ff: imul r9, rdi
    r9 = t41;

    // 0x142bc2a03: mov rcx, r9
    rcx = v5531;

    // 0x142bc2a06: shr rcx, 0x3c
    rcx = t42;

    // 0x142bc2a0a: mov r8, r9
    r8 = v5531;

    // 0x142bc2a0d: shr r8, 0x20
    r8 = t43;

    // 0x142bc2a11: shr r8, cl
    r8 = t44;

    // 0x142bc2a14: xor r8, r9
    r8 = t45;

    // 0x142bc2a17: imul r8, rdi
    r8 = t46;

    // 0x142bc2a1b: xor r8, rsi
    r8 = t47;

    // 0x142bc2a2b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4311;

    // 0x142bc2a2f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4625;

    // 0x142bc2a3c: sete cl
    rcx = t48;

    // 0x142bc2a3f: and ecx, edx
    rcx = t49;

    // 0x142bc2a41: mov r8, rcx
    r8 = v5599;

    // 0x142bc2a52: mov r9, qword ptr [rbp - 0x10]
    r9 = v3913;

    // 0x142bc2a56: mov rsi, r9
    rsi = v5621;

    // 0x142bc2a60: mov rcx, rsi
    rcx = v5632;

    // 0x142bc2a67: mov rdi, rsi
    rdi = v5632;

    // 0x142bc2a6e: shr rdi, cl
    rdi = v5647;

    // 0x142bc2a7c: imul rax, r8
    rax = t50;

    // 0x142bc2a80: sub rdi, rax
    rdi = t51;

    // 0x142bc2a8d: add r15, rdi
    r15 = t52;

    // 0x142bc2a98: add r15, rax
    r15 = v5679;

    // 0x142bc2aa5: mov rsi, r9
    rsi = v5621;

    // 0x142bc2aaf: mov rcx, rsi
    rcx = v5724;

    // 0x142bc2ab6: mov rax, rsi
    rax = v5724;

    // 0x142bc2acb: mov r10, qword ptr [rbp - 0x78]
    r10 = v2930;

    // 0x142bc2adf: sub rdx, r15
    rdx = t53;

    // 0x142bc2ae9: imul rdx, rcx
    rdx = v5784;

    // 0x142bc2aed: sub rax, r15
    rax = t54;

    // 0x142bc2af0: sub rax, rdx
    rax = t55;

    // 0x142bc2afd: mov r9, r11
    r9 = v5592;

    // 0x142bc2b07: mov rcx, r9
    rcx = v5836;

    // 0x142bc2b0e: mov rsi, r9
    rsi = v5836;

    // 0x142bc2b22: add rcx, rax
    rcx = t56;

    // 0x142bc2b25: mov rdi, rcx
    rdi = v5867;

    // 0x142bc2b39: mov r9, r11
    r9 = v5592;

    // 0x142bc2b43: mov rcx, r9
    rcx = v5899;

    // 0x142bc2b4a: mov rax, r9
    rax = v5899;

    // 0x142bc2b5b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4253;

    // 0x142bc2b8f: mov r8, r11
    r8 = v5592;

    // 0x142bc2b99: mov rcx, r8
    rcx = v6007;

    // 0x142bc2ba0: mov r9, r8
    r9 = v6007;

    // 0x142bc2bd3: mov r8, r11
    r8 = v5592;

    // 0x142bc2be4: mov rcx, r8
    rcx = v6092;

    // 0x142bc2beb: mov r9, r8
    r9 = v6092;

    // 0x142bc2c2b: mov r8, r11
    r8 = v5592;

    // 0x142bc2c35: mov rcx, r8
    rcx = v6192;

    // 0x142bc2c3c: mov r9, r8
    r9 = v6192;

    // 0x142bc2c57: mov rax, r9
    rax = v6232;

    // 0x142bc2c5a: sub rax, r15
    rax = t57;

    // 0x142bc2c5d: sub rax, rdx
    rax = t58;

    // 0x142bc2c64: sub rax, rdi
    rax = v6260;

    // 0x142bc2c71: add rsi, rax
    rsi = t59;

    // 0x142bc2c82: lea rax, [rdx + rdi]
    rax = v5805;

    // 0x142bc2c8a: lea rcx, [rax + r15]
    rcx = t60;

    // 0x142bc2c8e: add rcx, rsi
    rcx = v6334;

    // 0x142bc2c9b: sub rax, rcx
    rax = t61;

    // 0x142bc2ca8: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2978;

    // 0x142bc2caf: mov rbx, r13
    rbx = v6356;

    // 0x142bc2cb2: xor rbx, r11
    rbx = t62;

    // 0x142bc2cb5: imul rbx, r11
    rbx = t63;

    // 0x142bc2cb9: mov rcx, rbx
    rcx = v6367;

    // 0x142bc2cbc: shr rcx, 0x3c
    rcx = t64;

    // 0x142bc2cc0: mov r8, rbx
    r8 = v6367;

    // 0x142bc2cc3: shr r8, 0x20
    r8 = t65;

    // 0x142bc2cc7: shr r8, cl
    r8 = t66;

    // 0x142bc2cd4: mov r12, r13
    r12 = v6356;

    // 0x142bc2cd7: xor r12, r14
    r12 = t67;

    // 0x142bc2cda: imul r12, r14
    r12 = t68;

    // 0x142bc2cde: mov rcx, r12
    rcx = v6407;

    // 0x142bc2ce1: shr rcx, 0x3c
    rcx = t69;

    // 0x142bc2ce5: mov r10, r12
    r10 = v6407;

    // 0x142bc2ce8: shr r10, 0x20
    r10 = t70;

    // 0x142bc2cec: shr r10, cl
    r10 = t71;

    // 0x142bc2cef: xor r8, rbx
    r8 = t72;

    // 0x142bc2cf2: imul r8, r11
    r8 = t73;

    // 0x142bc2cf6: xor r10, r12
    r10 = t74;

    // 0x142bc2cf9: imul r10, r14
    r10 = t75;

    // 0x142bc2cfd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3459;

    // 0x142bc2d01: mov r14, qword ptr [rbp - 0x58]
    r14 = v3230;

    // 0x142bc2d0f: imul rax, rcx
    rax = v6346;

    // 0x142bc2d13: xor r8, r10
    r8 = t76;

    // 0x142bc2d23: sete r12b
    r12 = t77;

    // 0x142bc2d35: mov r11, r13
    r11 = v6356;

    // 0x142bc2d38: xor r11, r8
    r11 = t78;

    // 0x142bc2d3b: imul r11, r8
    r11 = t79;

    // 0x142bc2d3f: mov rcx, r11
    rcx = v6520;

    // 0x142bc2d42: shr rcx, 0x3c
    rcx = t80;

    // 0x142bc2d46: mov rbx, r11
    rbx = v6520;

    // 0x142bc2d49: shr rbx, 0x20
    rbx = t81;

    // 0x142bc2d4d: shr rbx, cl
    rbx = t82;

    // 0x142bc2d50: xor rbx, r11
    rbx = t83;

    // 0x142bc2d53: imul rbx, r8
    rbx = t84;

    // 0x142bc2d57: xor rbx, r10
    rbx = t85;

    // 0x142bc2d67: sete r9b
    r9 = t86;

    // 0x142bc2d79: mov r11, r13
    r11 = v6356;

    // 0x142bc2d7c: xor r11, r8
    r11 = t87;

    // 0x142bc2d7f: imul r11, r8
    r11 = t88;

    // 0x142bc2d83: mov rcx, r11
    rcx = v6594;

    // 0x142bc2d86: shr rcx, 0x3c
    rcx = t89;

    // 0x142bc2d8a: mov rbx, r11
    rbx = v6594;

    // 0x142bc2d8d: shr rbx, 0x20
    rbx = t90;

    // 0x142bc2d91: shr rbx, cl
    rbx = t91;

    // 0x142bc2d94: xor rbx, r11
    rbx = t92;

    // 0x142bc2d97: imul rbx, r8
    rbx = t93;

    // 0x142bc2d9b: xor rbx, r10
    rbx = t94;

    // 0x142bc2dab: sete dil
    rdi = t95;

    // 0x142bc2dbd: mov r11, r13
    r11 = v6356;

    // 0x142bc2dc0: xor r11, r8
    r11 = t96;

    // 0x142bc2dc3: imul r11, r8
    r11 = t97;

    // 0x142bc2dc7: mov rcx, r11
    rcx = v6668;

    // 0x142bc2dca: shr rcx, 0x3c
    rcx = t98;

    // 0x142bc2dce: mov rbx, r11
    rbx = v6668;

    // 0x142bc2dd1: shr rbx, 0x20
    rbx = t99;

    // 0x142bc2dd5: shr rbx, cl
    rbx = t100;

    // 0x142bc2dd8: xor rbx, r11
    rbx = t101;

    // 0x142bc2ddb: imul rbx, r8
    rbx = t102;

    // 0x142bc2ddf: xor rbx, r10
    rbx = t103;

    // 0x142bc2de2: sub rbx, r15
    rbx = t104;

    // 0x142bc2de5: sub rbx, rdx
    rbx = t105;

    // 0x142bc2de8: sub rbx, qword ptr [rbp - 0x10]
    rbx = v6723;

    // 0x142bc2dec: sub rbx, rsi
    rbx = v6731;

    // 0x142bc2def: sub rbx, rax
    rbx = t106;

    // 0x142bc2dfc: add rcx, rbx
    rcx = t107;

    // 0x142bc2dff: add r15, qword ptr [rbp - 0xb0]
    r15 = t108;

    // 0x142bc2e06: add r15, qword ptr [rbp - 0x18]
    r15 = t109;

    // 0x142bc2e0a: add r15, rsi
    r15 = v6773;

    // 0x142bc2e0d: add r15, rax
    r15 = t110;

    // 0x142bc2e1a: add rdx, r15
    rdx = t111;

    // 0x142bc2e1d: and r9b, r12b
    r9 = t112;

    // 0x142bc2e20: and r9b, dil
    r9 = t113;

    // 0x142bc2e23: movzx eax, r9b
    rax = t114;

    // 0x142bc2e27: and eax, r14d
    rax = t115;

    // 0x142bc2e2e: imul rcx, rax
    rcx = t116;

    // 0x142bc2e32: add rdx, rcx
    rdx = t117;

    // 0x142bc2e39: mov r8, r13
    r8 = v6356;

    // 0x142bc2e3c: mov rdx, r13
    rdx = v6356;

    // 0x142bc2e3f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2913;

    // 0x142bc2e46: and rdx, rdi
    rdx = t118;

    // 0x142bc2e50: lea ebx, [rdi + r13]
    rbx = t119;

    // 0x142bc2e54: mov eax, ebx
    rax = t119;

    // 0x142bc2e56: sub ebx, edx
    rbx = t120;

    // 0x142bc2e58: sub ebx, edx
    rbx = t121;

    // 0x142bc2e5a: mov r9, r13
    r9 = v6356;

    // 0x142bc2e5d: shr r9, 0x1d
    r9 = t122;

    // 0x142bc2e61: mov rcx, rdi
    rcx = v6871;

    // 0x142bc2e68: and r9d, ecx
    r9 = t123;

    // 0x142bc2e75: mov r13, qword ptr [rbp - 0x48]
    r13 = v2807;

    // 0x142bc2e79: imul rsi, r13
    rsi = t124;

    // 0x142bc2e8e: imul r13, r15
    r13 = t125;

    // 0x142bc2e98: mov esi, r8d
    rsi = t126;

    // 0x142bc2e9b: and esi, r12d
    rsi = t127;

    // 0x142bc2e9e: and eax, r12d
    rax = t128;

    // 0x142bc2ea1: and ebx, r12d
    rbx = t129;

    // 0x142bc2ea4: mov rdx, rdi
    rdx = v6871;

    // 0x142bc2eab: mov rcx, r8
    rcx = v6867;

    // 0x142bc2eae: shr rcx, 0x1e
    rcx = t130;

    // 0x142bc2eb2: mov r10d, ecx
    r10 = t131;

    // 0x142bc2eb5: and r10d, r12d
    r10 = t132;

    // 0x142bc2ebf: add ecx, edx
    rcx = t133;

    // 0x142bc2ec6: seta r10b
    r10 = t134;

    // 0x142bc2ecf: seta r14b
    r14 = t135;

    // 0x142bc2ed3: add ecx, r10d
    rcx = t136;

    // 0x142bc2ed6: mov esi, ecx
    rsi = t136;

    // 0x142bc2ed8: and esi, r12d
    rsi = t137;

    // 0x142bc2edb: sub ecx, r9d
    rcx = t138;

    // 0x142bc2ede: sub ecx, r14d
    rcx = t139;

    // 0x142bc2ee1: and r12d, ecx
    r12 = t140;

    // 0x142bc2ee4: shl rcx, 0x1e
    rcx = t141;

    // 0x142bc2ee8: or rbx, rcx
    rbx = t142;

    // 0x142bc2eeb: mov rcx, r8
    rcx = v6867;

    // 0x142bc2eee: shr rcx, 0x3b
    rcx = t143;

    // 0x142bc2ef2: mov rax, rdi
    rax = v6871;

    // 0x142bc2efb: mov r11, r8
    r11 = v6867;

    // 0x142bc2efe: shr r11, 0x3c
    r11 = t144;

    // 0x142bc2f02: mov rax, rdi
    rax = v6871;

    // 0x142bc2f0f: seta dil
    rdi = t145;

    // 0x142bc2f13: add edx, r10d
    rdx = t146;

    // 0x142bc2f1c: sete dl
    rdx = t147;

    // 0x142bc2f1f: and r10b, dl
    r10 = t148;

    // 0x142bc2f22: or r10b, dil
    r10 = t149;

    // 0x142bc2f28: seta dl
    rdx = t150;

    // 0x142bc2f2b: add r9d, r14d
    r9 = t151;

    // 0x142bc2f2e: neg r9d
    r9 = t152;

    // 0x142bc2f38: sete sil
    rsi = t153;

    // 0x142bc2f3c: and r14b, sil
    r14 = t154;

    // 0x142bc2f3f: or r14b, dl
    r14 = t155;

    // 0x142bc2f42: add r14b, cl
    r14 = t155;

    // 0x142bc2f45: add al, r11b
    rax = t156;

    // 0x142bc2f48: add al, r10b
    rax = t157;

    // 0x142bc2f4b: sub al, r14b
    rax = t158;

    // 0x142bc2f58: and r9, rbx
    r9 = t159;

    // 0x142bc2f5b: movzx eax, al
    rax = t160;

    // 0x142bc2f5e: shl rax, 0x3c
    rax = t161;

    // 0x142bc2f62: add r9, r13
    r9 = t162;

    // 0x142bc2f65: add r9, rax
    r9 = t163;

    // 0x142bc2f6b: imul r15, qword ptr [rbp - 0x48]
    r15 = t164;

    // 0x142bc2f70: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6873;

    // 0x142bc2f77: add rcx, rcx
    rcx = t165;

    // 0x142bc2f7a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2913;

    // 0x142bc2f81: lea rax, [r8 + r12]
    rax = t166;

    // 0x142bc2f85: mov rsi, rax
    rsi = v7359;

    // 0x142bc2f88: sub rax, rcx
    rax = t167;

    // 0x142bc2f8b: mov rcx, r12
    rcx = v7357;

    // 0x142bc2f92: mov rdi, r8
    rdi = v6867;

    // 0x142bc2f95: mov r10, r8
    r10 = v6867;

    // 0x142bc2f98: shr r8, 0x22
    r8 = t168;

    // 0x142bc2f9c: and r8d, ecx
    r8 = t169;

    // 0x142bc2f9f: mov r14, r8
    r14 = v7392;

    // 0x142bc2faa: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v6944;

    // 0x142bc2fb1: add rbx, r9
    rbx = v7405;

    // 0x142bc2fb4: sub r15, r9
    r15 = v7343;

    // 0x142bc2fb7: mov rdx, r15
    rdx = v7415;

    // 0x142bc2fba: mov r11, qword ptr [rbp - 0x38]
    r11 = v5792;

    // 0x142bc2fbe: imul rdx, r11
    rdx = v7423;

    // 0x142bc2fcc: and rdi, r8
    rdi = t170;

    // 0x142bc2fcf: and rsi, r8
    rsi = t171;

    // 0x142bc2fd2: shr r10, 0x23
    r10 = t172;

    // 0x142bc2fd6: mov rcx, r12
    rcx = v7357;

    // 0x142bc2fe0: adc ecx, r10d
    rcx = t173;

    // 0x142bc2fe3: and rax, r8
    rax = t174;

    // 0x142bc2fe9: sbb ecx, r14d
    rcx = t175;

    // 0x142bc2fec: sub r13, r9
    r13 = v6961;

    // 0x142bc2fef: shl rcx, 0x23
    rcx = t176;

    // 0x142bc2ff3: add rcx, rax
    rcx = t177;

    // 0x142bc2ff6: add rcx, r13
    rcx = t178;

    // 0x142bc2ff9: sub rcx, rdx
    rcx = t179;

    // 0x142bc2ffc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5941;

    // 0x142bc3004: lea rax, [rdx + rcx]
    rax = v7427;

    // 0x142bc3008: mov rdi, rbx
    rdi = v7407;

    // 0x142bc300b: add rdi, rax
    rdi = t180;

    // 0x142bc300e: sub r15, rax
    r15 = t181;

    // 0x142bc3011: add r13, r12
    r13 = t182;

    // 0x142bc3014: sub r13, rdx
    r13 = t183;

    // 0x142bc3017: sub r13, rcx
    r13 = v7577;

    // 0x142bc301a: mov rax, qword ptr [rbp - 0x30]
    rax = v6299;

    // 0x142bc3022: add rdi, r15
    rdi = v7553;

    // 0x142bc3025: sub r13, r15
    r13 = v7585;

    // 0x142bc3028: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6826;

    // 0x142bc302c: or rcx, qword ptr [rbp - 0x40]
    rcx = t184;

    // 0x142bc3030: imul r13, rcx
    r13 = t185;

    // 0x142bc3034: add r13, rdi
    r13 = t186;

    // 0x142bc3037: mov r9, rcx
    r9 = v7617;

    // 0x142bc303a: mov r10, rcx
    r10 = v7617;

    // 0x142bc3041: mov r8, r11
    r8 = v7425;

    // 0x142bc3044: or r9, r11
    r9 = t187;

    // 0x142bc3047: or r9, rsi
    r9 = v7653;

    // 0x142bc304a: mov r11, rsi
    r11 = v7543;

    // 0x142bc304d: or r9, rax
    r9 = v7660;

    // 0x142bc305a: imul rcx, r9
    rcx = t188;

    // 0x142bc3068: add rbx, rcx
    rbx = t189;

    // 0x142bc306b: imul rbx, qword ptr [rbp - 0x130]
    rbx = t190;

    // 0x142bc307d: imul rdx, r9
    rdx = t191;

    // 0x142bc308b: add rcx, rdx
    rcx = t192;

    // 0x142bc308e: imul rcx, qword ptr [rbp - 0x120]
    rcx = t193;

    // 0x142bc30a0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3459;

    // 0x142bc30b4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3004;

    // 0x142bc30b8: add rdi, rsi
    rdi = v7729;

    // 0x142bc30bb: or r8, r11
    r8 = v7651;

    // 0x142bc30be: or r8, rax
    r8 = v7747;

    // 0x142bc30c1: imul r8, rdi
    r8 = v7739;

    // 0x142bc30df: imul rsi, r10
    rsi = t194;

    // 0x142bc30e3: add rax, rsi
    rax = v7799;

    // 0x142bc30f0: imul rdx, r9
    rdx = t195;

    // 0x142bc30fe: add r10, rdx
    r10 = t196;

    // 0x142bc3101: imul r10, qword ptr [rbp - 0x128]
    r10 = t197;

    // 0x142bc3113: imul rdx, r9
    rdx = t198;

    // 0x142bc3121: add r14, rdx
    r14 = t199;

    // 0x142bc3124: imul r14, qword ptr [rbp - 0x138]
    r14 = t200;

    // 0x142bc3136: imul rsi, r9
    rsi = t201;

    // 0x142bc3144: add rdx, rsi
    rdx = t202;

    // 0x142bc3147: imul rdx, qword ptr [rbp - 0x148]
    rdx = t203;

    // 0x142bc314f: mov r8, qword ptr [rbp - 0x140]
    r8 = v3082;

    // 0x142bc3167: mov r11, qword ptr [rbp - 0x150]
    r11 = v3069;

    // 0x142bc3181: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4449;

    // 0x142bc3188: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4640;

    // 0x142bc318f: mov r12, qword ptr [rbp - 0x68]
    r12 = v5219;

    // 0x142bc31b1: mov r12, qword ptr [rbp - 0x100]
    r12 = v4231;

    // 0x142bc31bf: mov sil, byte ptr [rbp - 0x20]
    rsi = t204;

    // 0x142bc31c3: and sil, byte ptr [rbp - 1]
    rsi = t205;

    // 0x142bc31c7: and sil, byte ptr [rbp - 2]
    rsi = t206;

    // 0x142bc31e3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x142bc31ea: mov r15, qword ptr [rbp - 0x18]
    r15 = v6848;

    // 0x142bc3221: setne al
    rax = t207;

    // 0x142bc3224: movzx ecx, byte ptr [rbp - 0x20]
    rcx = t208;

    // 0x142bc3228: or ecx, dword ptr [rbp - 0x28]
    rcx = t209;

    // 0x142bc322b: and ecx, dword ptr [rbp - 0x58]
    rcx = t210;

    // 0x142bc322e: or ecx, edi
    rcx = t210;

    // 0x142bc3230: or al, r8b
    rax = t207;

    // 0x142bc3233: and al, sil
    rax = t211;

    // 0x142bc3239: or rcx, rax
    rcx = v8118;

    // 0x142bc3240: imul rcx, r9
    rcx = t212;

    // 0x142bc3244: add rcx, qword ptr [rbp - 0x158]
    rcx = t213;

    // 0x142bc324b: adc r11, qword ptr [rbp - 0x160]
    r11 = t214;

    // 0x142bc326c: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3095;

    // 0x142bc3273: mov rcx, rsi
    rcx = v8196;

    // 0x142bc3276: imul rcx, rax
    rcx = t215;

    // 0x142bc327a: add rcx, qword ptr [rbp - 0xc8]
    rcx = t216;

    // 0x142bc328b: imul rdx, rsi
    rdx = t217;

    // 0x142bc3292: imul rax, rsi
    rax = t218;

    // 0x142bc32a0: mov r8, qword ptr [rbp - 0x60]
    r8 = v5599;

    // 0x142bc32a4: imul r9, r8
    r9 = t219;

    // 0x142bc32b2: add rdi, r9
    rdi = t220;

    // 0x142bc32b5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3877;

    // 0x142bc32c4: add rdx, rsi
    rdx = v8214;

    // 0x142bc32c7: sub rax, rsi
    rax = v8225;

    // 0x142bc32ca: sub rcx, rsi
    rcx = v8204;

    // 0x142bc32cd: mov rsi, rax
    rsi = v8265;

    // 0x142bc32d0: mov r10, qword ptr [rbp - 0x38]
    r10 = v5792;

    // 0x142bc32d4: imul rsi, r10
    rsi = v8281;

    // 0x142bc32d8: add rdx, rsi
    rdx = t221;

    // 0x142bc32db: sub rcx, rsi
    rcx = t222;

    // 0x142bc32de: sub rax, rsi
    rax = t223;

    // 0x142bc32e1: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5941;

    // 0x142bc32e9: add rdx, rcx
    rdx = v8289;

    // 0x142bc32ec: sub rax, rcx
    rax = v8305;

    // 0x142bc32ef: mov r11, qword ptr [rbp - 0x30]
    r11 = v6299;

    // 0x142bc32f3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7617;

    // 0x142bc32f7: or rcx, r11
    rcx = v8337;

    // 0x142bc32fa: imul rax, rcx
    rax = t224;

    // 0x142bc32fe: add rax, rdx
    rax = t225;

    // 0x142bc3313: add rax, qword ptr [rbp - 0x70]
    rax = t226;

    // 0x142bc3317: imul rax, r8
    rax = t227;

    // 0x142bc3325: sub rcx, rax
    rcx = t228;

    // 0x142bc3328: imul rcx, r10
    rcx = v8385;

    // 0x142bc332c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6232;

    // 0x142bc3333: sub rdx, rax
    rdx = t229;

    // 0x142bc3336: sub rdx, rcx
    rdx = t230;

    // 0x142bc3339: mov rsi, rdx
    rsi = v8407;

    // 0x142bc3346: add rdx, rsi
    rdx = t231;

    // 0x142bc3349: add rax, qword ptr [rbp - 0xb0]
    rax = t232;

    // 0x142bc3350: add rax, rcx
    rax = t233;

    // 0x142bc335d: add rcx, rax
    rcx = t234;

    // 0x142bc3364: add rcx, rdx
    rcx = v8445;

    // 0x142bc3379: imul rax, r8
    rax = t235;

    // 0x142bc337d: sub r9, rdi
    r9 = v8233;

    // 0x142bc338a: add rcx, r9
    rcx = t236;

    // 0x142bc338d: imul rcx, r10
    rcx = v8492;

    // 0x142bc3391: sub r9, rcx
    r9 = t237;

    // 0x142bc339e: add rdx, r9
    rdx = t238;

    // 0x142bc33a5: sub r9, rdx
    r9 = v8504;

    // 0x142bc33b2: add rsi, r9
    rsi = t239;

    // 0x142bc33b9: sub r9, rsi
    r9 = v8526;

    // 0x142bc33c6: add r8, r9
    r8 = t240;

    // 0x142bc33c9: imul r8, qword ptr [rbp - 0x40]
    r8 = v8558;

    // 0x142bc33ce: sub r9, r8
    r9 = t241;

    // 0x142bc33db: add r10, r9
    r10 = t242;

    // 0x142bc33de: imul r10, qword ptr [rbp - 0x10]
    r10 = t243;

    // 0x142bc33e3: add rax, qword ptr [rbp - 0xa8]
    rax = t244;

    // 0x142bc33ea: add rax, rdi
    rax = v8592;

    // 0x142bc33ed: add rax, rcx
    rax = t245;

    // 0x142bc33f0: add rax, rdx
    rax = v8608;

    // 0x142bc33f3: add rax, rsi
    rax = v8616;

    // 0x142bc33f6: add rax, r8
    rax = t246;

    // 0x142bc33f9: add rax, r10
    rax = t247;

    // 0x142bc33fc: add rax, qword ptr [rbp - 0x18]
    rax = t248;

    // 0x142bc340a: add rcx, rax
    rcx = t249;

    // 0x142bc3414: pop rbp
    rbp = v2057;

    // 0x14042f3be: mov rsp, r12
    rsp = v8004;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7628;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7692;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7712;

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
    rax = v7803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7827;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7847;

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
    rbx = v7867;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t250;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8350;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042f3ce: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x1403dfd81: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417064a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417064b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bc2120: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bc2132: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x43;
    *(uint8_t*)0x7fff001fed86 = 0xaa;
    *(uint8_t*)0x7fff001fed85 = 0x62;
    *(uint8_t*)0x7fff001fed84 = 0x90;
    *(uint8_t*)0x7fff001fed83 = 0x93;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x142bc213e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x142bc2147: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t342;
    *(uint8_t*)0x7fff001fed06 = t343;
    *(uint8_t*)0x7fff001fed05 = t344;
    *(uint8_t*)0x7fff001fed04 = t345;
    *(uint8_t*)0x7fff001fed03 = t346;
    *(uint8_t*)0x7fff001fed02 = t347;
    *(uint8_t*)0x7fff001fed01 = t348;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x142bc2174: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6e25422db471a793;

    // 0x142bc217a: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142bc2189: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6e25422db471a794;

    // 0x142bc21b4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2913;

    // 0x142bc21db: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t349;
    *(uint8_t*)0x7fff001fed16 = t350;
    *(uint8_t*)0x7fff001fed15 = t351;
    *(uint8_t*)0x7fff001fed14 = t352;
    *(uint8_t*)0x7fff001fed13 = t353;
    *(uint8_t*)0x7fff001fed12 = t354;
    *(uint8_t*)0x7fff001fed11 = t355;
    *(uint64_t*)0x7fff001fed10 = v2965;

    // 0x142bc21e9: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v2978;

    // 0x142bc21f7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2991;

    // 0x142bc2205: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3004;

    // 0x142bc2210: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v3017;

    // 0x142bc221e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t370;
    *(uint8_t*)0x7fff001fecfe = t371;
    *(uint8_t*)0x7fff001fecfd = t372;
    *(uint8_t*)0x7fff001fecfc = t373;
    *(uint8_t*)0x7fff001fecfb = t374;
    *(uint8_t*)0x7fff001fecfa = t375;
    *(uint8_t*)0x7fff001fecf9 = t376;
    *(uint64_t*)0x7fff001fecf8 = v3030;

    // 0x142bc222c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t377;
    *(uint8_t*)0x7fff001fecee = t378;
    *(uint8_t*)0x7fff001feced = t379;
    *(uint8_t*)0x7fff001fecec = t380;
    *(uint8_t*)0x7fff001feceb = t381;
    *(uint8_t*)0x7fff001fecea = t382;
    *(uint8_t*)0x7fff001fece9 = t383;
    *(uint64_t*)0x7fff001fece8 = v3043;

    // 0x142bc223a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v3056;

    // 0x142bc2245: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3069;

    // 0x142bc2253: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3082;

    // 0x142bc2261: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t391;
    *(uint8_t*)0x7fff001fecce = t392;
    *(uint8_t*)0x7fff001feccd = t393;
    *(uint8_t*)0x7fff001feccc = t394;
    *(uint8_t*)0x7fff001feccb = t395;
    *(uint8_t*)0x7fff001fecca = t396;
    *(uint8_t*)0x7fff001fecc9 = t397;
    *(uint64_t*)0x7fff001fecc8 = v3095;

    // 0x142bc229d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2930;

    // 0x142bc22b1: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fecb0 = 0x174;

    // 0x142bc22e1: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x3637e8d497c843fe;

    // 0x142bc22e8: mov edx, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x142bc22f0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3230;

    // 0x142bc230e: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x21;
    *(uint8_t*)0x7fff001fed1e = 0xd;
    *(uint8_t*)0x7fff001fed1d = 0x7d;
    *(uint8_t*)0x7fff001fed1c = 0xac;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x15;
    *(uint8_t*)0x7fff001fed19 = 0xb3;
    *(uint64_t*)0x7fff001fed18 = v3279;

    // 0x142bc2324: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xe0;
    *(uint8_t*)0x7fff001fecde = 0x93;
    *(uint8_t*)0x7fff001fecdd = 0x27;
    *(uint8_t*)0x7fff001fecdc = 0x3b;
    *(uint8_t*)0x7fff001fecdb = 0x11;
    *(uint8_t*)0x7fff001fecda = 0xd3;
    *(uint8_t*)0x7fff001fecd9 = 0xb4;
    *(uint64_t*)0x7fff001fecd8 = v3306;

    // 0x142bc232f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v3325;

    // 0x142bc2387: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0xe0;
    *(uint8_t*)0x7fff001fecb6 = 0x93;
    *(uint8_t*)0x7fff001fecb5 = 0x27;
    *(uint8_t*)0x7fff001fecb4 = 0x3b;
    *(uint8_t*)0x7fff001fecb3 = 0x11;
    *(uint8_t*)0x7fff001fecb2 = 0xd3;
    *(uint8_t*)0x7fff001fecb1 = 0xb4;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffe093273b11d3b4fe;

    // 0x142bc2406: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xfb;
    *(uint8_t*)0x7fff001fee0e = 0xb0;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0x34;
    *(uint8_t*)0x7fff001fee0b = 0x2c;
    *(uint8_t*)0x7fff001fee0a = 0xa9;
    *(uint8_t*)0x7fff001fee09 = 0xad;
    *(uint64_t*)0x7fff001fee08 = v3459;

    // 0x142bc24b4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3700;

    // 0x142bc2506: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6feffc30cd4cb919;

    // 0x142bc259b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3913;

    // 0x142bc25c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x42;
    *(uint8_t*)0x7fff001fed2e = 0x76;
    *(uint8_t*)0x7fff001fed2d = 0xf1;
    *(uint8_t*)0x7fff001fed2c = 0x6;
    *(uint8_t*)0x7fff001fed2b = 0x8e;
    *(uint8_t*)0x7fff001fed2a = 0xb6;
    *(uint8_t*)0x7fff001fed29 = 0xab;
    *(uint64_t*)0x7fff001fed28 = v4073;

    // 0x142bc25d8: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4009;

    // 0x142bc25e9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf1;
    *(uint8_t*)0x7fff001fed26 = 0x1b;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0x6b;
    *(uint8_t*)0x7fff001fed23 = 0x39;
    *(uint8_t*)0x7fff001fed22 = 0xfd;
    *(uint8_t*)0x7fff001fed21 = 0x29;
    *(uint64_t*)0x7fff001fed20 = v4124;

    // 0x142bc25f4: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3877;

    // 0x142bc263c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x76;
    *(uint8_t*)0x7fff001fed36 = 0xe3;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x60;
    *(uint8_t*)0x7fff001fed33 = 0xf3;
    *(uint8_t*)0x7fff001fed32 = 0x87;
    *(uint8_t*)0x7fff001fed31 = 0x66;
    *(uint64_t*)0x7fff001fed30 = v4231;

    // 0x142bc2654: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4253;

    // 0x142bc2677: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4311;

    // 0x142bc26e7: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xec;
    *(uint64_t*)0x7fff001fed38 = v4449;

    // 0x142bc2767: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4579;

    // 0x142bc276e: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142bc2783: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4625;

    // 0x142bc278b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v4640;

    // 0x142bc2796: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4655;

    // 0x142bc27a7: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4672;

    // 0x142bc27f2: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc27fc: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc2853: cmp qword ptr [rbp - 0x68], rsi
    *(bytes<0>*)<sym> = v4579;

    // 0x142bc285a: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4692;

    // 0x142bc2866: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc286e: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc2889: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc2897: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc28c4: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xf;
    *(uint8_t*)0x7fff001fed5e = 0x7b;
    *(uint8_t*)0x7fff001fed5d = 0x5c;
    *(uint8_t*)0x7fff001fed5c = 0xc7;
    *(uint8_t*)0x7fff001fed5b = 0x47;
    *(uint8_t*)0x7fff001fed5a = 0x63;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v5153;

    // 0x142bc28fb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xf;
    *(uint8_t*)0x7fff001fedce = 0x7b;
    *(uint8_t*)0x7fff001fedcd = 0x5c;
    *(uint8_t*)0x7fff001fedcc = 0xc7;
    *(uint8_t*)0x7fff001fedcb = 0x47;
    *(uint8_t*)0x7fff001fedca = 0x63;
    *(uint8_t*)0x7fff001fedc9 = 0xe2;
    *(uint64_t*)0x7fff001fedc8 = v5219;

    // 0x142bc29d6: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v5476;

    // 0x142bc2a28: cmp r8, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x142bc2a3f: and ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x142bc2a44: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t408;
    *(uint8_t*)0x7fff001fedd6 = t409;
    *(uint8_t*)0x7fff001fedd5 = t410;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v5599;

    // 0x142bc2ae5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5792;

    // 0x142bc2b62: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5941;

    // 0x142bc2b79: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6115ceaaf48580d2;

    // 0x142bc2b7f: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x142bc2bbe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d80b5ea4af505b;

    // 0x142bc2bc5: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142bc2bd6: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xe0;
    *(uint8_t*)0x7fff001fed6e = 0x93;
    *(uint8_t*)0x7fff001fed6d = 0x27;
    *(uint8_t*)0x7fff001fed6c = 0x3b;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xd3;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v5592;

    // 0x142bc2c11: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2db3ad3b64f5d40b;

    // 0x142bc2c1b: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142bc2c50: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x53;
    *(uint8_t*)0x7fff001fed66 = 0xab;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x78;
    *(uint8_t*)0x7fff001fed63 = 0x29;
    *(uint8_t*)0x7fff001fed62 = 0x18;
    *(uint8_t*)0x7fff001fed61 = 0xf1;
    *(uint64_t*)0x7fff001fed60 = v6232;

    // 0x142bc2c60: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5959;

    // 0x142bc2c7a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6299;

    // 0x142bc2c86: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t415;
    *(uint8_t*)0x7fff001fee1e = t416;
    *(uint8_t*)0x7fff001fee1d = t417;
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint8_t*)0x7fff001fee1b = t419;
    *(uint8_t*)0x7fff001fee1a = t420;
    *(uint8_t*)0x7fff001fee19 = t421;
    *(uint64_t*)0x7fff001fee18 = v6321;

    // 0x142bc2d0b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6469;

    // 0x142bc2d20: cmp r8, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x142bc2d64: cmp rbx, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x142bc2d6b: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t424;
    *(uint8_t*)0x7fff001fee2e = t424;

    // 0x142bc2da8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x142bc2daf: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2f = t426;

    // 0x142bc2e23: movzx eax, r9b
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x142bc2e27: and eax, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x142bc2e2a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t430;
    *(uint8_t*)0x7fff001fee26 = t431;
    *(uint8_t*)0x7fff001fee25 = t432;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint8_t*)0x7fff001fee23 = t434;
    *(uint8_t*)0x7fff001fee22 = t435;
    *(uint8_t*)0x7fff001fee21 = t436;
    *(uint64_t*)0x7fff001fee20 = v6826;

    // 0x142bc2e35: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v6848;

    // 0x142bc2e49: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v6873;

    // 0x142bc2e50: lea ebx, [rdi + r13]
    *(bytes<0>*)<sym> = t451;

    // 0x142bc2e56: sub ebx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x142bc2e58: sub ebx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x142bc2e68: and r9d, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x142bc2e7d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t455;
    *(uint8_t*)0x7fff001fed7e = t456;
    *(uint8_t*)0x7fff001fed7d = t457;
    *(uint8_t*)0x7fff001fed7c = t458;
    *(uint8_t*)0x7fff001fed7b = t459;
    *(uint8_t*)0x7fff001fed7a = t460;
    *(uint8_t*)0x7fff001fed79 = t461;
    *(uint64_t*)0x7fff001fed78 = v6944;

    // 0x142bc2e98: mov esi, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x142bc2e9b: and esi, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x142bc2e9e: and eax, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x142bc2ea1: and ebx, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x142bc2eb2: mov r10d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x142bc2eb5: and r10d, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x142bc2eb8: mov dword ptr [rbp - 0x8c], r10d
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint32_t*)0x7fff001feda4 = v7015;

    // 0x142bc2ebf: add ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x142bc2ec4: cmp esi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x142bc2ecd: cmp ebx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x142bc2ed3: add ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x142bc2ed8: and esi, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x142bc2edb: sub ecx, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x142bc2ede: sub ecx, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x142bc2ee1: and r12d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x142bc2f09: cmp dword ptr [rbp - 0x8c], esi
    *(bytes<0>*)<sym> = t480;

    // 0x142bc2f13: add edx, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x142bc2f16: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t482;

    // 0x142bc2f25: cmp r12d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x142bc2f2b: add r9d, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x142bc2f2e: neg r9d
    *(bytes<0>*)<sym> = t485;

    // 0x142bc2f31: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t486;

    // 0x142bc2f5b: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x142bc2f9c: and r8d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x142bc2fdd: cmp rsi, rdi
    *(bytes<0>*)<sym> = t490;

    // 0x142bc2fe0: adc ecx, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x142bc2fe6: cmp rsi, rax
    *(bytes<0>*)<sym> = t492;

    // 0x142bc2fe9: sbb ecx, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x142bc303d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v7617;

    // 0x142bc3193: mov qword ptr [r8 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0x5c;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xe2;
    *(uint64_t*)0x7fff001ff008 = v7915;

    // 0x142bc31ee: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v8006;

    // 0x142bc31f2: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7628;

    // 0x142bc31f7: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v7692;

    // 0x142bc31fc: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t522;
    *(uint8_t*)0x7fff001fee96 = t523;
    *(uint8_t*)0x7fff001fee95 = t524;
    *(uint8_t*)0x7fff001fee94 = t525;
    *(uint8_t*)0x7fff001fee93 = t526;
    *(uint8_t*)0x7fff001fee92 = t527;
    *(uint8_t*)0x7fff001fee91 = t528;
    *(uint64_t*)0x7fff001fee90 = v7712;

    // 0x142bc3201: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
    *(uint64_t*)0x7fff001fef30 = v7803;

    // 0x142bc3209: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t536;
    *(uint8_t*)0x7fff001fef3e = t537;
    *(uint8_t*)0x7fff001fef3d = t538;
    *(uint8_t*)0x7fff001fef3c = t539;
    *(uint8_t*)0x7fff001fef3b = t540;
    *(uint8_t*)0x7fff001fef3a = t541;
    *(uint8_t*)0x7fff001fef39 = t542;
    *(uint64_t*)0x7fff001fef38 = v7827;

    // 0x142bc3211: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
    *(uint64_t*)0x7fff001fef40 = v7847;

    // 0x142bc3219: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v7867;

    // 0x142bc3224: movzx ecx, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x142bc3228: or ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t559;

    // 0x142bc322b: and ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t560;

    // 0x142bc3252: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t561;
    *(uint8_t*)0x7fff001fefa6 = t562;
    *(uint8_t*)0x7fff001fefa5 = t563;
    *(uint8_t*)0x7fff001fefa4 = t564;
    *(uint8_t*)0x7fff001fefa3 = t565;
    *(uint8_t*)0x7fff001fefa2 = t566;
    *(uint8_t*)0x7fff001fefa1 = t567;
    *(uint64_t*)0x7fff001fefa0 = v8156;

    // 0x142bc325a: mov qword ptr [r12 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t568;
    *(uint8_t*)0x7fff001fefae = t569;
    *(uint8_t*)0x7fff001fefad = t570;
    *(uint8_t*)0x7fff001fefac = t571;
    *(uint8_t*)0x7fff001fefab = t572;
    *(uint8_t*)0x7fff001fefaa = t573;
    *(uint8_t*)0x7fff001fefa9 = t574;
    *(uint64_t*)0x7fff001fefa8 = v8164;

    // 0x142bc3301: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v8350;

    // 0x142bc3367: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v8457;

    // 0x14042f3c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x14042f3c6;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t589;

    // 0x14042f3ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14042f3d2;

    // 0xf7b5cc74763e27b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t590;
    *(uint8_t*)0xf7b5cc74763e27b = t590;

    // 0xf7b5cc74763e27d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t591;
    *(uint8_t*)0xf7b5cc74763e27b = t591;

    // 0xf7b5cc74763e27f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t592;
    *(uint8_t*)0xf7b5cc74763e27b = t592;

    // 0xf7b5cc74763e281: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t593;
    *(uint8_t*)0xf7b5cc74763e27b = t593;

    // 0xf7b5cc74763e283: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t594;
    *(uint8_t*)0xf7b5cc74763e27b = t594;

    // 0xf7b5cc74763e285: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t595;
    *(uint8_t*)0xf7b5cc74763e27b = t595;

    // 0xf7b5cc74763e287: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t596;
    *(uint8_t*)0xf7b5cc74763e27b = t596;

    // 0xf7b5cc74763e289: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t597;
    *(uint8_t*)0xf7b5cc74763e27b = t597;

    // 0xf7b5cc74763e28b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t598;
    *(uint8_t*)0xf7b5cc74763e27b = t598;

    // 0xf7b5cc74763e28d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t599;
    *(uint8_t*)0xf7b5cc74763e27b = t599;

    // 0xf7b5cc74763e28f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t600;
    *(uint8_t*)0xf7b5cc74763e27b = t600;

    // 0xf7b5cc74763e291: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t601;
    *(uint8_t*)0xf7b5cc74763e27b = t601;

    // 0xf7b5cc74763e293: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t602;
    *(uint8_t*)0xf7b5cc74763e27b = t602;

    // 0xf7b5cc74763e295: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t603;
    *(uint8_t*)0xf7b5cc74763e27b = t603;

    // 0xf7b5cc74763e297: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t604;
    *(uint8_t*)0xf7b5cc74763e27b = t604;

    // 0xf7b5cc74763e299: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t605;
    *(uint8_t*)0xf7b5cc74763e27b = t605;

    // 0xf7b5cc74763e29b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t606;
    *(uint8_t*)0xf7b5cc74763e27b = t606;

    // 0xf7b5cc74763e29d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t607;
    *(uint8_t*)0xf7b5cc74763e27b = t607;

    // 0xf7b5cc74763e29f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t608;
    *(uint8_t*)0xf7b5cc74763e27b = t608;

    // 0xf7b5cc74763e2a1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t609;
    *(uint8_t*)0xf7b5cc74763e27b = t609;

    // 0xf7b5cc74763e2a3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t610;
    *(uint8_t*)0xf7b5cc74763e27b = t610;

    // 0xf7b5cc74763e2a5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t611;
    *(uint8_t*)0xf7b5cc74763e27b = t611;

    // 0xf7b5cc74763e2a7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t612;
    *(uint8_t*)0xf7b5cc74763e27b = t612;

    // 0xf7b5cc74763e2a9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t613;
    *(uint8_t*)0xf7b5cc74763e27b = t613;

    // 0xf7b5cc74763e2ab: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t614;
    *(uint8_t*)0xf7b5cc74763e27b = t614;

    // 0xf7b5cc74763e2ad: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t615;
    *(uint8_t*)0xf7b5cc74763e27b = t615;

    // 0xf7b5cc74763e2af: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t616;
    *(uint8_t*)0xf7b5cc74763e27b = t616;

    // 0xf7b5cc74763e2b1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t617;
    *(uint8_t*)0xf7b5cc74763e27b = t617;

    // 0xf7b5cc74763e2b3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t618;
    *(uint8_t*)0xf7b5cc74763e27b = t618;

    // 0xf7b5cc74763e2b5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t619;
    *(uint8_t*)0xf7b5cc74763e27b = t619;

    // 0xf7b5cc74763e2b7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t620;
    *(uint8_t*)0xf7b5cc74763e27b = t620;

    // 0xf7b5cc74763e2b9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t621;
    *(uint8_t*)0xf7b5cc74763e27b = t621;

    // 0xf7b5cc74763e2bb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t622;
    *(uint8_t*)0xf7b5cc74763e27b = t622;

    // 0xf7b5cc74763e2bd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t623;
    *(uint8_t*)0xf7b5cc74763e27b = t623;

    // 0xf7b5cc74763e2bf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t624;
    *(uint8_t*)0xf7b5cc74763e27b = t624;

    // 0xf7b5cc74763e2c1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t625;
    *(uint8_t*)0xf7b5cc74763e27b = t625;

    // 0xf7b5cc74763e2c3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t626;
    *(uint8_t*)0xf7b5cc74763e27b = t626;

    // 0xf7b5cc74763e2c5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t627;
    *(uint8_t*)0xf7b5cc74763e27b = t627;

    // 0xf7b5cc74763e2c7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t628;
    *(uint8_t*)0xf7b5cc74763e27b = t628;

    // 0xf7b5cc74763e2c9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t629;
    *(uint8_t*)0xf7b5cc74763e27b = t629;

    // 0xf7b5cc74763e2cb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t630;
    *(uint8_t*)0xf7b5cc74763e27b = t630;

    // 0xf7b5cc74763e2cd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t631;
    *(uint8_t*)0xf7b5cc74763e27b = t631;

    // 0xf7b5cc74763e2cf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t632;
    *(uint8_t*)0xf7b5cc74763e27b = t632;
```
