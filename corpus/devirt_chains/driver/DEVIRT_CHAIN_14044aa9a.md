# Devirtualized pseudocode — chain driver_14044aa9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044aa9a` |
| seed | `0xda00540fe787308f` |
| insns_emulated | `3736` |
| expected_insns | `1078` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6291 |
| stmts after lifting | 2207 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140334558
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85c9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2822)
    t4 = zext<?>(v2825)
    t5 = (v2833 >> 0x1b)
    t6 = (v2842 >> 0x1b)
    t7 = zext<?>(v2851)
    t8 = zext<?>(v2854)
    t9 = concat(0x0, (((~(v2873) & ~(v2877)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2881)
   t11 = zext<?>(v2890)
   t12 = zext<?>(v2901)
   t13 = (v2891 << 0x1b)
   t14 = (v2826 | v2909)
   t15 = (v2805 >> 0x36)
   t16 = (v2807 >> 0x36)
   t17 = zext<?>(v2937)
   t18 = concat(0x0, (((~(v2955) & ~(v2959)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v2977 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v2981)
   t21 = zext<?>(v2989)
   t22 = zext<?>(v2997)
   t23 = (v2998 << 0x36)
   t24 = (v2916 & v3013)
   t25 = (v3015 | v3006)
   t26 = (v3163 - v3022)
   t27 = (v5351 ^ v5347)
   t28 = (v5353 * v5347)
   t29 = (v5364 >> 0x3c)
   t30 = (v5373 >> 0x20)
   t31 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t32 = (v5382 ^ v5360)
   t33 = (v5409 * v5347)
   t34 = (v5422 ^ v5420)
   t35 = (v5424 * v5420)
   t36 = (v5435 >> 0x3c)
   t37 = (v5444 >> 0x20)
   t38 = (v5446 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t39 = (v5453 ^ v5431)
   t40 = (v5460 * v5420)
   t41 = (v5416 ^ v5467)
   t42 = (v5478 ^ v5471)
   t43 = (v5489 ^ v5487)
   t44 = (v5491 * v5487)
   t45 = (v5502 >> 0x3c)
   t46 = (v5511 >> 0x20)
   t47 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
   t48 = (v5520 ^ v5498)
   t49 = (v5527 * v5487)
   t50 = (v5534 ^ v5467)
   t51 = (v5545 ^ v5538)
   t52 = (v5547 | v5480)
   t53 = concat(0x59b300, ((v5612 == 1) ? 0x1 : 0x0))
   t54 = (v5618 ^ v5616)
   t55 = (v5620 * v5616)
   t56 = (v5631 >> 0x3c)
   t57 = (v5640 >> 0x20)
   t58 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t59 = (v5649 ^ v5627)
   t60 = (v5656 * v5616)
   t61 = concat(0x0, (0x1 & ((v5612 == 1) ? 0x1 : 0x0)))
   t62 = (v5663 ^ v5467)
   t63 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5703)
   t65 = (v5708 ^ v5706)
   t66 = (v5710 * v5706)
   t67 = (v5721 >> 0x3c)
   t68 = (v5730 >> 0x20)
   t69 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
   t70 = zext<?>(v5746)
   t71 = (v5739 ^ v5717)
   t72 = (v5765 * v5706)
   t73 = (v5772 ^ v5467)
   t74 = (v5802 - v5794)
   t75 = (v5812 + v5804)
   t76 = (v5814 * v5747)
   t77 = (v5822 + v5794)
   t78 = (v6113 - v5826)
   t79 = (v6169 - v6167)
   t80 = (v6191 - v6183)
   t81 = (v6205 ^ v6201)
   t82 = (v6207 * v6201)
   t83 = (v6218 >> 0x3c)
   t84 = (v6227 >> 0x20)
   t85 = (v6229 >> (zext<64>(extract<7:0>(v6220)) & 0x3f))
   t86 = (v6236 ^ v6214)
   t87 = (v6252 ^ v6250)
   t88 = (v6254 * v6250)
   t89 = (v6265 >> 0x3c)
   t90 = (v6274 >> 0x20)
   t91 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
   t92 = (v6243 * v6201)
   t93 = (v6283 ^ v6261)
   t94 = (v6294 * v6250)
   t95 = (v6301 ^ v6290)
   t96 = (v6314 ^ v6312)
   t97 = (v6316 * v6312)
   t98 = (v6327 >> 0x3c)
   t99 = (v6336 >> 0x20)
  t100 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
  t101 = (v6352 ^ v6305)
  t102 = (v6345 ^ v6323)
  t103 = (v6361 * v6312)
  t104 = (v6368 ^ v6290)
  t105 = (v6379 ^ v6372)
  t106 = (v6381 | v6354)
  t107 = (v6397 ^ v6395)
  t108 = (v6399 * v6395)
  t109 = (v6410 >> 0x3c)
  t110 = (v6419 >> 0x20)
  t111 = (v6421 >> (zext<64>(extract<7:0>(v6412)) & 0x3f))
  t112 = (v6428 ^ v6406)
  t113 = (v6435 * v6395)
  t114 = (v6442 ^ v6290)
  t115 = (v6453 ^ v6446)
  t116 = (v6455 | v6388)
  t117 = concat(0x0, ((v6502 == 1) ? 0x1 : 0x0))
  t118 = (v6508 ^ v6506)
  t119 = (v6510 * v6506)
  t120 = (v6521 >> 0x3c)
  t121 = (v6530 >> 0x20)
  t122 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
  t123 = (v6539 ^ v6517)
  t124 = (v6564 * v6506)
  t125 = (v6571 ^ v6290)
  t126 = (v6575 - v5826)
  t127 = (v6614 + v6606)
  t128 = (v5826 + v2792)
  t129 = (v6656 + v6648)
  t130 = (v6710 + v6708)
  t131 = (v6712 + v6700)
  t132 = (v6779 * v6720)
  t133 = (v6728 - v6797)
  t134 = (v6720 - v6797)
  t135 = (v6797 + v6760)
  t136 = (v6902 * v6904)
  t137 = (v6894 + v6904)
  t138 = (v6906 + v6894)
  t139 = (v6910 * v6777)
  t140 = (v6912 - v6928)
  t141 = (v6920 - v6928)
  t142 = (v6966 - v6928)
  t143 = (v6998 + v6990)
  t144 = (v6928 + v6847)
  t145 = (v7032 + v7024)
  t146 = (v7077 - v7079)
  t147 = (v7136 + v7079)
  t148 = (v6801 + v7159)
  t149 = (v7196 + v7188)
  t150 = zext<?>(v7222)
  t151 = zext<?>(v7230)
  t152 = zext<?>(v7256)
  t153 = (v7273 >> 0x1b)
  t154 = zext<?>(v7300)
  t155 = zext<?>(v7303)
  t156 = concat(0x0, (((~(v7320) & ~(v7324)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7345)
  t159 = zext<?>(v7356)
  t160 = zext<?>(v7364)
  t161 = zext<?>(v7373)
  t162 = zext<?>(v7382)
  t163 = (v7374 << 0x1b)
  t164 = (v7220 >> 0x36)
  t165 = zext<?>(v7420)
  t166 = concat(0x0, (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7445)
  t168 = concat(0x0, ((v7466 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7470)
  t170 = zext<?>(v7478)
  t171 = concat(0x0, (((~(v7495) & ~(v7499)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v7555)
  t173 = zext<?>(v7564)
  t174 = concat(0x0, ((v7585 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v7589)
  t176 = zext<?>(v7597)
  t177 = zext<?>(v7605)
  t178 = zext<?>(v7614)
  t179 = zext<?>(v7623)
  t180 = zext<?>(v7632)
  t181 = (v7633 << 0x36)
  t182 = (v7397 & v7648)
  t183 = (v7650 - v7657)
  t184 = (v7659 + v7641)
  t185 = (v7681 * v7657)
  t186 = (v7805 * v7797)
  t187 = (v7795 + v7807)
  t188 = (v7791 - v7811)
  t189 = (v7823 - v7811)
  t190 = (v7797 - v7863)
  t191 = (v7959 + v5776)
  t192 = (v7961 + v7973)
  t193 = (v7981 * v7989)
  t194 = (v7973 - v7991)
  t195 = (v7997 - v7995)
  t196 = (v8013 + v8005)
  t197 = (v8033 + v7991)
  t198 = (v8049 + v8041)
  t199 = (v8141 * v7989)
  t200 = (v8131 - v8149)
  t201 = (v8161 + v8153)
  t202 = (v8183 + v8175)
  t203 = (v8205 + v8197)
  t204 = (v8227 + v8219)
  t205 = (v8249 + v8149)
  t206 = (v8289 + v7503)
  t207 = (v8305 + v8297)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<31:0>(v2807)
  t293 = (v2811 & 0x7ffffff)
  t294 = extract<31:0>((v2805 + v2807))
  t295 = (v2822 & 0x7ffffff)
  t296 = extract<31:0>(v2844)
  t297 = (v2851 & 0x7ffffff)
  t298 = (v2814 - v2825)
  t299 = (extract<31:0>(v2835) + extract<31:0>(v2879))
  t300 = (extract<31:0>(v2844) + v2881)
  t301 = (v2890 & 0x7ffffff)
  t302 = (extract<31:0>(v2930) + extract<31:0>(v2923))
  t303 = (v2854 - v2901)
  t304 = (v2881 & 0x7ffffff)
  t305 = (extract<31:0>(v2979) & extract<31:0>(v2879))
  t306 = (v2981 | extract<31:0>(v2961))
  t307 = (v2989 + v2937)
  t308 = extract<63:56>(v3061)
  t309 = extract<55:48>(v3061)
  t310 = extract<47:40>(v3061)
  t311 = extract<39:32>(v3061)
  t312 = extract<31:24>(v3061)
  t313 = extract<23:16>(v3061)
  t314 = extract<15:8>(v3061)
  t315 = extract<63:56>(v3177)
  t316 = extract<55:48>(v3177)
  t317 = extract<47:40>(v3177)
  t318 = extract<39:32>(v3177)
  t319 = extract<31:24>(v3177)
  t320 = extract<23:16>(v3177)
  t321 = extract<15:8>(v3177)
  t322 = extract<63:56>(v3203)
  t323 = extract<55:48>(v3203)
  t324 = extract<47:40>(v3203)
  t325 = extract<39:32>(v3203)
  t326 = extract<31:24>(v3203)
  t327 = extract<23:16>(v3203)
  t328 = extract<15:8>(v3203)
  t329 = extract<63:56>(v3231)
  t330 = extract<55:48>(v3231)
  t331 = extract<47:40>(v3231)
  t332 = extract<39:32>(v3231)
  t333 = extract<31:24>(v3231)
  t334 = extract<23:16>(v3231)
  t335 = extract<15:8>(v3231)
  t336 = extract<63:56>(v3257)
  t337 = extract<55:48>(v3257)
  t338 = extract<47:40>(v3257)
  t339 = extract<39:32>(v3257)
  t340 = extract<31:24>(v3257)
  t341 = extract<23:16>(v3257)
  t342 = extract<15:8>(v3257)
  t343 = extract<63:56>(v3270)
  t344 = extract<55:48>(v3270)
  t345 = extract<47:40>(v3270)
  t346 = extract<39:32>(v3270)
  t347 = extract<31:24>(v3270)
  t348 = extract<23:16>(v3270)
  t349 = extract<15:8>(v3270)
  t350 = extract<63:56>(v3283)
  t351 = extract<55:48>(v3283)
  t352 = extract<47:40>(v3283)
  t353 = extract<39:32>(v3283)
  t354 = extract<31:24>(v3283)
  t355 = extract<23:16>(v3283)
  t356 = extract<15:8>(v3283)
  t357 = (v5674 - v5681)
  t358 = (0x1 & ((v5612 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v5702)
  t360 = (extract<31:0>(v5700) & v5703)
  t361 = extract<63:56>(v5747)
  t362 = extract<55:48>(v5747)
  t363 = extract<47:40>(v5747)
  t364 = extract<39:32>(v5747)
  t365 = extract<31:24>(v5746)
  t366 = extract<23:16>(v5746)
  t367 = extract<15:8>(v5746)
  t368 = extract<63:56>(v5776)
  t369 = extract<55:48>(v5776)
  t370 = extract<47:40>(v5776)
  t371 = extract<39:32>(v5776)
  t372 = extract<31:24>(v5776)
  t373 = extract<23:16>(v5776)
  t374 = extract<15:8>(v5776)
  t375 = extract<63:56>(v6670)
  t376 = extract<55:48>(v6670)
  t377 = extract<47:40>(v6670)
  t378 = extract<39:32>(v6670)
  t379 = extract<31:24>(v6670)
  t380 = extract<23:16>(v6670)
  t381 = extract<15:8>(v6670)
  t382 = extract<63:56>(v6779)
  t383 = extract<55:48>(v6779)
  t384 = extract<47:40>(v6779)
  t385 = extract<39:32>(v6779)
  t386 = extract<63:56>(v7140)
  t387 = extract<55:48>(v7140)
  t388 = extract<47:40>(v7140)
  t389 = extract<39:32>(v7140)
  t390 = extract<31:24>(v7140)
  t391 = extract<23:16>(v7140)
  t392 = extract<15:8>(v7140)
  t393 = extract<31:0>(v7220)
  t394 = (v7230 & 0x7ffffff)
  t395 = extract<31:0>(v7275)
  t396 = -(v7256)
  t397 = (v7300 + extract<31:0>(v7326))
  t398 = (v7345 & 0x7ffffff)
  t399 = (v7345 - v7303)
  t400 = (v7364 - extract<31:0>(v7343))
  t401 = (0x7ffffff & v7373)
  t402 = extract<31:0>(v7404)
  t403 = -(v7356)
  t404 = (extract<31:0>(v7275) + extract<31:0>(v7326))
  t405 = (v7445 & 0x7ffffff)
  t406 = (extract<31:0>(v7468) & extract<31:0>(v7326))
  t407 = (v7470 | extract<31:0>(v7443))
  t408 = (v7382 - v7356)
  t409 = extract<63:56>(v7503)
  t410 = extract<55:48>(v7503)
  t411 = extract<47:40>(v7503)
  t412 = extract<39:32>(v7503)
  t413 = extract<31:24>(v7503)
  t414 = extract<23:16>(v7503)
  t415 = extract<15:8>(v7503)
  t416 = extract<63:56>(v7055)
  t417 = extract<55:48>(v7055)
  t418 = extract<47:40>(v7055)
  t419 = extract<39:32>(v7055)
  t420 = extract<31:24>(v7055)
  t421 = extract<23:16>(v7055)
  t422 = extract<15:8>(v7055)
  t423 = extract<63:56>(v7527)
  t424 = extract<55:48>(v7527)
  t425 = extract<47:40>(v7527)
  t426 = extract<39:32>(v7527)
  t427 = extract<31:24>(v7527)
  t428 = extract<23:16>(v7527)
  t429 = extract<15:8>(v7527)
  t430 = extract<63:56>(v7210)
  t431 = extract<55:48>(v7210)
  t432 = extract<47:40>(v7210)
  t433 = extract<39:32>(v7210)
  t434 = extract<31:24>(v7210)
  t435 = extract<23:16>(v7210)
  t436 = extract<15:8>(v7210)
  t437 = (v7303 + extract<31:0>(v7343))
  t438 = -(v7555)
  t439 = (v7564 & 0x7ffffff)
  t440 = (extract<31:0>(v7587) & extract<31:0>(v7343))
  t441 = (v7589 | extract<31:0>(v7553))
  t442 = (v7597 + v7420)
  t443 = (v7614 + v7478)
  t444 = (v7623 - v7605)
  t445 = extract<63:56>(v7731)
  t446 = extract<55:48>(v7731)
  t447 = extract<47:40>(v7731)
  t448 = extract<39:32>(v7731)
  t449 = extract<31:24>(v7731)
  t450 = extract<23:16>(v7731)
  t451 = extract<15:8>(v7731)
  t452 = extract<63:56>(v7905)
  t453 = extract<55:48>(v7905)
  t454 = extract<47:40>(v7905)
  t455 = extract<39:32>(v7905)
  t456 = extract<31:24>(v7905)
  t457 = extract<23:16>(v7905)
  t458 = extract<15:8>(v7905)
  t459 = extract<63:56>(v7940)
  t460 = extract<55:48>(v7940)
  t461 = extract<47:40>(v7940)
  t462 = extract<39:32>(v7940)
  t463 = extract<31:24>(v7940)
  t464 = extract<23:16>(v7940)
  t465 = extract<15:8>(v7940)
  t466 = extract<63:56>(v8063)
  t467 = extract<55:48>(v8063)
  t468 = extract<47:40>(v8063)
  t469 = extract<39:32>(v8063)
  t470 = extract<31:24>(v8063)
  t471 = extract<23:16>(v8063)
  t472 = extract<15:8>(v8063)
  t473 = extract<7:0>(v8375)
  t474 = (0x2 * extract<7:0>(v8375))
  t475 = (0x3 * extract<7:0>(v8375))
  t476 = (0x4 * extract<7:0>(v8375))
  t477 = (0x5 * extract<7:0>(v8375))
  t478 = (0x6 * extract<7:0>(v8375))
  t479 = (0x7 * extract<7:0>(v8375))
  t480 = (0x8 * extract<7:0>(v8375))
  t481 = (0x9 * extract<7:0>(v8375))
  t482 = (0xa * extract<7:0>(v8375))
  t483 = (0xb * extract<7:0>(v8375))
  t484 = (0xc * extract<7:0>(v8375))
  t485 = (0xd * extract<7:0>(v8375))
  t486 = (0xe * extract<7:0>(v8375))
  t487 = (0xf * extract<7:0>(v8375))
  t488 = (0x10 * extract<7:0>(v8375))
  t489 = (0x11 * extract<7:0>(v8375))
  t490 = (0x12 * extract<7:0>(v8375))
  t491 = (0x13 * extract<7:0>(v8375))
  t492 = (0x14 * extract<7:0>(v8375))
  t493 = (0x15 * extract<7:0>(v8375))
  t494 = (0x16 * extract<7:0>(v8375))
  t495 = (0x17 * extract<7:0>(v8375))
  t496 = (0x18 * extract<7:0>(v8375))
  t497 = (0x19 * extract<7:0>(v8375))
  t498 = (0x1a * extract<7:0>(v8375))
  t499 = (0x1b * extract<7:0>(v8375))
  t500 = (0x1c * extract<7:0>(v8375))
  t501 = (0x1d * extract<7:0>(v8375))
  t502 = (0x1e * extract<7:0>(v8375))
  t503 = (0x1f * extract<7:0>(v8375))
  t504 = (0x20 * extract<7:0>(v8375))
  t505 = (0x21 * extract<7:0>(v8375))
  t506 = (0x22 * extract<7:0>(v8375))
  t507 = (0x23 * extract<7:0>(v8375))
  t508 = (0x24 * extract<7:0>(v8375))
  t509 = (0x25 * extract<7:0>(v8375))
  t510 = (0x26 * extract<7:0>(v8375))
  t511 = (0x27 * extract<7:0>(v8375))
  t512 = (0x28 * extract<7:0>(v8375))
  t513 = (0x29 * extract<7:0>(v8375))
  t514 = (0x2a * extract<7:0>(v8375))
  t515 = (0x2b * extract<7:0>(v8375))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427fd197: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140743ee5: mov rbp, rsp
    rbp = v2770;

    // 0x140743eef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140743efa: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140743f02: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140743f0f: mov ebx, eax
    rbx = t1;

    // 0x140743f11: and ebx, edi
    rbx = t2;

    // 0x140743f13: lea ecx, [rdx + rax]
    rcx = t3;

    // 0x140743f16: and ecx, edi
    rcx = t4;

    // 0x140743f18: mov rsi, rdx
    rsi = v2805;

    // 0x140743f1b: shr rsi, 0x1b
    rsi = t5;

    // 0x140743f1f: mov r8, rax
    r8 = v2807;

    // 0x140743f22: shr r8, 0x1b
    r8 = t6;

    // 0x140743f26: mov r9d, r8d
    r9 = t7;

    // 0x140743f29: and r9d, edi
    r9 = t8;

    // 0x140743f36: seta dil
    rdi = t9;

    // 0x140743f3a: add esi, edi
    rsi = t10;

    // 0x140743f3c: add r8d, esi
    r8 = t11;

    // 0x140743f3f: mov ebx, r8d
    rbx = t11;

    // 0x140743f42: and ebx, r10d
    rbx = t12;

    // 0x140743f45: shl r8, 0x1b
    r8 = t13;

    // 0x140743f49: or rcx, r8
    rcx = t14;

    // 0x140743f4c: shr rdx, 0x36
    rdx = t15;

    // 0x140743f50: shr rax, 0x36
    rax = t16;

    // 0x140743f54: add eax, edx
    rax = t17;

    // 0x140743f5b: seta dl
    rdx = t18;

    // 0x140743f5e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140743f6f: sete r8b
    r8 = t19;

    // 0x140743f73: and r8d, edi
    r8 = t20;

    // 0x140743f76: or r8d, edx
    r8 = t21;

    // 0x140743f79: add r8d, eax
    r8 = t22;

    // 0x140743f7c: shl r8, 0x36
    r8 = t23;

    // 0x140743f8a: and rcx, rax
    rcx = t24;

    // 0x140743f8d: or rcx, r8
    rcx = t25;

    // 0x140743fa2: mov rsi, rdx
    rsi = v3046;

    // 0x140743fa9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140743fe5: or rdx, rsi
    rdx = v3132;

    // 0x140743ff3: sub rdi, rcx
    rdi = t26;

    // 0x140743ff6: imul rdi, rdx
    rdi = v3165;

    // 0x140743ffa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14074400c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140744018: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140744024: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14074402c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14074403b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14074404a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140744059: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140744065: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140744082: mov r9, rdx
    r9 = v3296;

    // 0x140744085: xor r9, r8
    r9 = v3298;

    // 0x14074408c: mov rcx, r9
    rcx = v3309;

    // 0x140744093: mov rdi, r9
    rdi = v3309;

    // 0x1407440aa: mov r11, rdx
    r11 = v3296;

    // 0x1407440ad: xor r11, r10
    r11 = v3345;

    // 0x1407440b4: mov rcx, r11
    rcx = v3356;

    // 0x1407440bb: mov r9, r11
    r9 = v3356;

    // 0x1407440dd: mov r10, rdx
    r10 = v3296;

    // 0x1407440e0: xor r10, r8
    r10 = v3407;

    // 0x1407440e7: mov rcx, r10
    rcx = v3418;

    // 0x1407440ee: mov r11, r10
    r11 = v3418;

    // 0x140744129: mov r10, rdx
    r10 = v3296;

    // 0x14074412c: xor r10, r9
    r10 = v3490;

    // 0x140744133: mov rcx, r10
    rcx = v3501;

    // 0x14074413a: mov r11, r10
    r11 = v3501;

    // 0x140744141: shr r11, cl
    r11 = v3516;

    // 0x14074416c: mov rax, rbx
    rax = v3229;

    // 0x140744193: mov r8, rdx
    r8 = v3296;

    // 0x14074419a: mov rax, rdx
    rax = v3296;

    // 0x14074427c: imul r8, rax
    r8 = v3981;

    // 0x140744280: mov rdx, rax
    rdx = v3979;

    // 0x140744283: mov rax, qword ptr [rbp - 0x40]
    rax = v3229;

    // 0x140744294: mov r10, r9
    r10 = v3993;

    // 0x1407442a0: mov r9, qword ptr [rbp - 0x58]
    r9 = v3145;

    // 0x1407442a4: imul rdi, r9
    rdi = v4011;

    // 0x1407442b9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2963;

    // 0x1407442d3: imul rcx, rdx
    rcx = v4081;

    // 0x1407442d7: mov r8, rdx
    r8 = v3987;

    // 0x1407442e1: imul rdi, r9
    rdi = v4114;

    // 0x1407442f8: mov rax, rsi
    rax = v4062;

    // 0x140744322: mov r9, rsi
    r9 = v4192;

    // 0x140744336: mov r10, rax
    r10 = v4152;

    // 0x140744356: mov rax, qword ptr [rbp - 0x28]
    rax = v3216;

    // 0x140744378: imul r14, r9
    r14 = v4228;

    // 0x14074438f: imul rdi, r8
    rdi = v4275;

    // 0x1407443a5: mov rdi, r10
    rdi = v4216;

    // 0x1407443ae: sub rdx, rcx
    rdx = v4340;

    // 0x1407443c1: add r14, rcx
    r14 = v4366;

    // 0x1407443c9: add r14, rsi
    r14 = v4374;

    // 0x1407443d9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3244;

    // 0x1407443e0: mov rax, rsi
    rax = v4403;

    // 0x1407443f4: mov rcx, rax
    rcx = v4416;

    // 0x1407443f7: mov r11, rdx
    r11 = v4417;

    // 0x140744414: mov rbx, rdx
    rbx = v4437;

    // 0x140744417: add rax, rcx
    rax = v4421;

    // 0x14074444b: mov rdx, rax
    rdx = v4443;

    // 0x140744452: mov r12, rax
    r12 = v4443;

    // 0x140744492: mov rsi, rax
    rsi = v4443;

    // 0x1407444f8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3579;

    // 0x14074450f: mov r12, qword ptr [rbp - 0x50]
    r12 = v4192;

    // 0x140744513: imul rax, r12
    rax = v4822;

    // 0x140744521: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2963;

    // 0x140744551: sub rcx, rsi
    rcx = v4876;

    // 0x140744568: add r10, rsi
    r10 = v4914;

    // 0x14074457d: add rdx, rdi
    rdx = v4932;

    // 0x14074458a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3190;

    // 0x14074458e: mov rdi, rbx
    rdi = v4954;

    // 0x140744598: mov rcx, rdi
    rcx = v4965;

    // 0x14074459f: mov r10, rdi
    r10 = v4965;

    // 0x1407445b3: mov r9, rbx
    r9 = v4954;

    // 0x1407445bd: mov rcx, r9
    rcx = v5005;

    // 0x1407445c4: mov rsi, r9
    rsi = v5005;

    // 0x1407445e6: mov r8, rbx
    r8 = v4954;

    // 0x1407445f0: mov rcx, r8
    rcx = v5067;

    // 0x1407445f7: mov rax, r8
    rax = v5067;

    // 0x140744615: mov r8, rbx
    r8 = v4954;

    // 0x14074461f: mov rcx, r8
    rcx = v5125;

    // 0x140744626: mov r9, r8
    r9 = v5125;

    // 0x14074467b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4041;

    // 0x1407446a6: mov r10, rbx
    r10 = v4954;

    // 0x1407446b0: mov rcx, r10
    rcx = v5266;

    // 0x1407446b7: mov r9, r10
    r9 = v5266;

    // 0x1407446eb: mov r9, rdx
    r9 = v5343;

    // 0x1407446f8: mov r15, qword ptr [rbp - 0x80]
    r15 = v3270;

    // 0x1407446fc: mov rdi, r15
    rdi = v5349;

    // 0x1407446ff: xor rdi, rdx
    rdi = t27;

    // 0x140744702: imul rdi, rdx
    rdi = t28;

    // 0x140744706: mov rcx, rdi
    rcx = v5360;

    // 0x140744709: shr rcx, 0x3c
    rcx = t29;

    // 0x14074470d: mov rsi, rdi
    rsi = v5360;

    // 0x140744710: shr rsi, 0x20
    rsi = t30;

    // 0x140744714: shr rsi, cl
    rsi = t31;

    // 0x14074471a: mov r10, r9
    r10 = v5389;

    // 0x140744724: xor rsi, rdi
    rsi = t32;

    // 0x140744727: imul rsi, rdx
    rsi = t33;

    // 0x140744735: mov r8, r15
    r8 = v5349;

    // 0x140744738: xor r8, rdi
    r8 = t34;

    // 0x14074473b: imul r8, rdi
    r8 = t35;

    // 0x14074473f: mov rcx, r8
    rcx = v5431;

    // 0x140744742: shr rcx, 0x3c
    rcx = t36;

    // 0x140744746: mov rdx, r8
    rdx = v5431;

    // 0x140744749: shr rdx, 0x20
    rdx = t37;

    // 0x14074474d: shr rdx, cl
    rdx = t38;

    // 0x140744750: xor rdx, r8
    rdx = t39;

    // 0x140744753: imul rdx, rdi
    rdx = t40;

    // 0x140744757: xor rsi, rdx
    rsi = t41;

    // 0x140744764: xor rdi, rsi
    rdi = t42;

    // 0x140744771: mov r8, r15
    r8 = v5349;

    // 0x140744774: xor r8, rsi
    r8 = t43;

    // 0x140744777: imul r8, rsi
    r8 = t44;

    // 0x14074477b: mov rcx, r8
    rcx = v5498;

    // 0x14074477e: shr rcx, 0x3c
    rcx = t45;

    // 0x140744782: mov r9, r8
    r9 = v5498;

    // 0x140744785: shr r9, 0x20
    r9 = t46;

    // 0x140744789: shr r9, cl
    r9 = t47;

    // 0x14074478c: xor r9, r8
    r9 = t48;

    // 0x14074478f: imul r9, rsi
    r9 = t49;

    // 0x140744793: xor r9, rdx
    r9 = t50;

    // 0x1407447a0: xor rcx, r9
    rcx = t51;

    // 0x1407447a7: mov r13, qword ptr [rbp - 0x20]
    r13 = v2963;

    // 0x1407447c8: sub rsi, rax
    rsi = v5593;

    // 0x1407447cb: imul rsi, r8
    rsi = v5595;

    // 0x1407447cf: or rcx, rdi
    rcx = t52;

    // 0x1407447d2: sete bl
    rbx = t53;

    // 0x1407447df: mov r8, r15
    r8 = v5349;

    // 0x1407447e2: xor r8, rdi
    r8 = t54;

    // 0x1407447e5: imul r8, rdi
    r8 = t55;

    // 0x1407447e9: mov rcx, r8
    rcx = v5627;

    // 0x1407447ec: shr rcx, 0x3c
    rcx = t56;

    // 0x1407447f0: mov r9, r8
    r9 = v5627;

    // 0x1407447f3: shr r9, 0x20
    r9 = t57;

    // 0x1407447f7: shr r9, cl
    r9 = t58;

    // 0x1407447fa: xor r9, r8
    r9 = t59;

    // 0x1407447fd: imul r9, rdi
    r9 = t60;

    // 0x140744801: and r12b, bl
    r12 = t61;

    // 0x140744804: xor r9, rdx
    r9 = t62;

    // 0x140744816: sete dil
    rdi = t63;

    // 0x14074481a: mov r10, rdi
    r10 = v5698;

    // 0x14074481d: movzx edi, r12b
    rdi = t64;

    // 0x14074482b: mov r9, r15
    r9 = v5349;

    // 0x14074482e: xor r9, r8
    r9 = t65;

    // 0x140744831: imul r9, r8
    r9 = t66;

    // 0x140744835: mov rcx, r9
    rcx = v5717;

    // 0x140744838: shr rcx, 0x3c
    rcx = t67;

    // 0x14074483c: mov rbx, r9
    rbx = v5717;

    // 0x14074483f: shr rbx, 0x20
    rbx = t68;

    // 0x140744843: shr rbx, cl
    rbx = t69;

    // 0x140744846: and r10d, edi
    r10 = t70;

    // 0x14074484d: xor rbx, r9
    rbx = t71;

    // 0x140744850: imul rbx, r8
    rbx = t72;

    // 0x140744854: xor rbx, rdx
    rbx = t73;

    // 0x14074485b: add rsi, rax
    rsi = v5603;

    // 0x14074485e: mov rax, rbx
    rax = v5776;

    // 0x140744861: sub rax, rsi
    rax = t74;

    // 0x14074486e: add rdi, rax
    rdi = t75;

    // 0x140744871: imul rdi, r10
    rdi = t76;

    // 0x140744875: add rdi, rsi
    rdi = t77;

    // 0x140744882: mov rax, r11
    rax = v5236;

    // 0x140744885: xor rax, rsi
    rax = v5834;

    // 0x14074488c: mov rcx, rax
    rcx = v5845;

    // 0x140744893: mov rdx, rax
    rdx = v5845;

    // 0x1407448aa: mov r9, r11
    r9 = v5236;

    // 0x1407448ad: xor r9, r8
    r9 = v5881;

    // 0x1407448b4: mov rcx, r9
    rcx = v5892;

    // 0x1407448bb: mov rax, r9
    rax = v5892;

    // 0x1407448c2: shr rax, cl
    rax = v5907;

    // 0x1407448dd: mov r8, r11
    r8 = v5236;

    // 0x1407448e7: xor r8, rsi
    r8 = v5943;

    // 0x1407448ee: mov rcx, r8
    rcx = v5965;

    // 0x1407448f5: mov r9, r8
    r9 = v5965;

    // 0x140744930: xor r11, rdx
    r11 = v6037;

    // 0x140744937: mov rcx, r11
    rcx = v6046;

    // 0x14074493e: mov r9, r11
    r9 = v6046;

    // 0x14074495f: mov r8, qword ptr [rbp - 0x10]
    r8 = v3091;

    // 0x140744973: sub r15, rdi
    r15 = t78;

    // 0x140744987: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3987;

    // 0x140744994: lea rax, [rdi + r15]
    rax = v5826;

    // 0x1407449a2: sub rbx, rax
    rbx = t79;

    // 0x1407449a9: add rax, rbx
    rax = v6167;

    // 0x1407449b6: sub rsi, rax
    rsi = t80;

    // 0x1407449c3: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3203;

    // 0x1407449ca: mov r9, r14
    r9 = v6203;

    // 0x1407449cd: xor r9, r8
    r9 = t81;

    // 0x1407449d0: imul r9, r8
    r9 = t82;

    // 0x1407449d4: mov rcx, r9
    rcx = v6214;

    // 0x1407449d7: shr rcx, 0x3c
    rcx = t83;

    // 0x1407449db: mov rax, r9
    rax = v6214;

    // 0x1407449de: shr rax, 0x20
    rax = t84;

    // 0x1407449e2: shr rax, cl
    rax = t85;

    // 0x1407449e5: xor rax, r9
    rax = t86;

    // 0x1407449f2: mov r11, r14
    r11 = v6203;

    // 0x1407449f5: xor r11, r10
    r11 = t87;

    // 0x1407449f8: imul r11, r10
    r11 = t88;

    // 0x1407449fc: mov rcx, r11
    rcx = v6261;

    // 0x1407449ff: shr rcx, 0x3c
    rcx = t89;

    // 0x140744a03: mov r9, r11
    r9 = v6261;

    // 0x140744a06: shr r9, 0x20
    r9 = t90;

    // 0x140744a0a: shr r9, cl
    r9 = t91;

    // 0x140744a0d: imul rax, r8
    rax = t92;

    // 0x140744a11: xor r9, r11
    r9 = t93;

    // 0x140744a14: imul r9, r10
    r9 = t94;

    // 0x140744a18: xor r9, rax
    r9 = t95;

    // 0x140744a25: mov r10, r14
    r10 = v6203;

    // 0x140744a28: xor r10, r8
    r10 = t96;

    // 0x140744a2b: imul r10, r8
    r10 = t97;

    // 0x140744a2f: mov rcx, r10
    rcx = v6323;

    // 0x140744a32: shr rcx, 0x3c
    rcx = t98;

    // 0x140744a36: mov r11, r10
    r11 = v6323;

    // 0x140744a39: shr r11, 0x20
    r11 = t99;

    // 0x140744a3d: shr r11, cl
    r11 = t100;

    // 0x140744a4a: xor rcx, r9
    rcx = t101;

    // 0x140744a4d: xor r11, r10
    r11 = t102;

    // 0x140744a50: imul r11, r8
    r11 = t103;

    // 0x140744a54: xor r11, rax
    r11 = t104;

    // 0x140744a61: xor r8, r11
    r8 = t105;

    // 0x140744a64: or r8, rcx
    r8 = t106;

    // 0x140744a71: mov r10, r14
    r10 = v6203;

    // 0x140744a74: xor r10, r9
    r10 = t107;

    // 0x140744a77: imul r10, r9
    r10 = t108;

    // 0x140744a7b: mov rcx, r10
    rcx = v6406;

    // 0x140744a7e: shr rcx, 0x3c
    rcx = t109;

    // 0x140744a82: mov r11, r10
    r11 = v6406;

    // 0x140744a85: shr r11, 0x20
    r11 = t110;

    // 0x140744a89: shr r11, cl
    r11 = t111;

    // 0x140744a8c: xor r11, r10
    r11 = t112;

    // 0x140744a8f: imul r11, r9
    r11 = t113;

    // 0x140744a93: xor r11, rax
    r11 = t114;

    // 0x140744aa0: xor rcx, r11
    rcx = t115;

    // 0x140744aa3: mov r11, qword ptr [rbp - 0x18]
    r11 = v3046;

    // 0x140744abb: or rcx, r8
    rcx = t116;

    // 0x140744abe: sete dl
    rdx = t117;

    // 0x140744acb: mov r9, r14
    r9 = v6203;

    // 0x140744ace: xor r9, r8
    r9 = t118;

    // 0x140744ad1: imul r9, r8
    r9 = t119;

    // 0x140744ad5: mov rcx, r9
    rcx = v6517;

    // 0x140744ad8: shr rcx, 0x3c
    rcx = t120;

    // 0x140744adc: mov r10, r9
    r10 = v6517;

    // 0x140744adf: shr r10, 0x20
    r10 = t121;

    // 0x140744ae3: shr r10, cl
    r10 = t122;

    // 0x140744aed: xor r10, r9
    r10 = t123;

    // 0x140744af0: imul r10, r8
    r10 = t124;

    // 0x140744af4: xor r10, rax
    r10 = t125;

    // 0x140744af7: sub r10, rdi
    r10 = t126;

    // 0x140744afa: sub r10, r15
    r10 = v6582;

    // 0x140744afd: sub r10, rbx
    r10 = v6590;

    // 0x140744b00: sub r10, rsi
    r10 = v6598;

    // 0x140744b0d: add rax, r10
    rax = t127;

    // 0x140744b10: add rdi, qword ptr [rbp - 0x90]
    rdi = t128;

    // 0x140744b17: add rdi, r15
    rdi = v6624;

    // 0x140744b1a: add rdi, rbx
    rdi = v6632;

    // 0x140744b1d: add rdi, rsi
    rdi = v6640;

    // 0x140744b2a: add rcx, rdi
    rcx = t129;

    // 0x140744b31: add rcx, rax
    rcx = v6658;

    // 0x140744b45: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3579;

    // 0x140744b56: mov r10, r14
    r10 = v6203;

    // 0x140744b59: add r10, rcx
    r10 = t130;

    // 0x140744b5c: add r10, rdx
    r10 = t131;

    // 0x140744b5f: add rdx, qword ptr [rbp - 0x60]
    rdx = v6700;

    // 0x140744b7b: mov r8, r13
    r8 = v5558;

    // 0x140744b7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3229;

    // 0x140744b8c: mov r13, qword ptr [rbp - 0x30]
    r13 = v5747;

    // 0x140744b90: or rax, r13
    rax = v6777;

    // 0x140744b97: imul rax, r10
    rax = t132;

    // 0x140744b9b: sub rdx, rax
    rdx = t133;

    // 0x140744b9e: sub r10, rax
    r10 = t134;

    // 0x140744ba1: add rax, rdi
    rax = t135;

    // 0x140744bb4: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6835;

    // 0x140744bc6: mov rcx, r8
    rcx = v6756;

    // 0x140744bd2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5236;

    // 0x140744bd9: mov r8, r15
    r8 = v6881;

    // 0x140744bf6: mov r11, qword ptr [rbp - 0x68]
    r11 = v3061;

    // 0x140744bfa: imul r9, r11
    r9 = t136;

    // 0x140744bfe: lea rbx, [rcx + r11]
    rbx = t137;

    // 0x140744c02: add r8, rcx
    r8 = v6894;

    // 0x140744c05: add r9, rcx
    r9 = t138;

    // 0x140744c08: imul rbx, r13
    rbx = t139;

    // 0x140744c0c: sub r8, rbx
    r8 = t140;

    // 0x140744c0f: mov r11, qword ptr [rbp - 0x28]
    r11 = v6123;

    // 0x140744c17: sub r9, rbx
    r9 = t141;

    // 0x140744c1a: sub r9, r8
    r9 = v6946;

    // 0x140744c24: sub rdi, rbx
    rdi = t142;

    // 0x140744c27: sub rdi, r8
    rdi = v6974;

    // 0x140744c2a: sub rdi, r9
    rdi = v6982;

    // 0x140744c37: add rcx, rdi
    rcx = t143;

    // 0x140744c3a: add rbx, rsi
    rbx = t144;

    // 0x140744c3d: add rbx, r8
    rbx = v7008;

    // 0x140744c40: add rbx, r9
    rbx = v7016;

    // 0x140744c4d: add r13, rbx
    r13 = t145;

    // 0x140744c50: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6546;

    // 0x140744c54: or rdi, qword ptr [rbp - 0x10]
    rdi = v6473;

    // 0x140744c5c: add r13, rcx
    r13 = v7034;

    // 0x140744c63: or r14, qword ptr [rbp - 0xf0]
    r14 = v3132;

    // 0x140744c6a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3177;

    // 0x140744c6e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3257;

    // 0x140744c75: sub rcx, rsi
    rcx = t146;

    // 0x140744c78: or r14, rdi
    r14 = v7070;

    // 0x140744c86: or r14, r12
    r14 = v7089;

    // 0x140744c8d: imul rcx, r14
    rcx = v7081;

    // 0x140744c91: add rcx, rsi
    rcx = t147;

    // 0x140744ca2: add rdx, rcx
    rdx = t148;

    // 0x140744ca5: or r12, r11
    r12 = v6940;

    // 0x140744cac: sub r10, r12
    r10 = v6809;

    // 0x140744caf: add rax, r12
    rax = v6817;

    // 0x140744cbc: add r14, rax
    r14 = t149;

    // 0x140744cc3: add r14, r10
    r14 = v7198;

    // 0x140744cc9: mov r12, qword ptr [rbp - 0x80]
    r12 = v3270;

    // 0x140744ccd: or eax, r12d
    rax = t150;

    // 0x140744cd0: lea edx, [r15 + r12]
    rdx = t151;

    // 0x140744cd4: mov esi, edx
    rsi = t151;

    // 0x140744cdb: mov r11, r15
    r11 = v6881;

    // 0x140744ce5: and esi, eax
    rsi = t152;

    // 0x140744cef: mov r15, r12
    r15 = v7220;

    // 0x140744cf2: shr r15, 0x1b
    r15 = t153;

    // 0x140744cf6: mov rax, r11
    rax = v7245;

    // 0x140744d03: lea ebx, [rax + r15]
    rbx = t154;

    // 0x140744d07: or eax, r15d
    rax = t155;

    // 0x140744d0f: seta r9b
    r9 = t156;

    // 0x140744d17: seta dil
    rdi = t157;

    // 0x140744d1b: add ebx, r9d
    rbx = t158;

    // 0x140744d1e: mov esi, ebx
    rsi = t158;

    // 0x140744d20: and esi, r10d
    rsi = t159;

    // 0x140744d23: sub ebx, eax
    rbx = t160;

    // 0x140744d25: sub ebx, edi
    rbx = t161;

    // 0x140744d27: and r10d, ebx
    r10 = t162;

    // 0x140744d2a: shl rbx, 0x1b
    rbx = t163;

    // 0x140744d2e: or rdx, rbx
    rdx = v7390;

    // 0x140744d31: shr r12, 0x36
    r12 = t164;

    // 0x140744d3c: or ebx, r12d
    rbx = t165;

    // 0x140744d44: seta cl
    rcx = t166;

    // 0x140744d47: add r15d, r9d
    r15 = t167;

    // 0x140744d54: sete r8b
    r8 = t168;

    // 0x140744d58: and r8d, r9d
    r8 = t169;

    // 0x140744d5b: or r8d, ecx
    r8 = t170;

    // 0x140744d63: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2673;

    // 0x140744d6a: mov r15, qword ptr [rbp - 0x48]
    r15 = v6670;

    // 0x140744d75: mov r9, qword ptr [rbp - 0x78]
    r9 = v7140;

    // 0x140744d81: mov r14, rsi
    r14 = v7501;

    // 0x140744d84: seta cl
    rcx = t171;

    // 0x140744d87: add eax, edi
    rax = t172;

    // 0x140744d89: neg eax
    rax = t173;

    // 0x140744d92: sete sil
    rsi = t174;

    // 0x140744d96: and esi, edi
    rsi = t175;

    // 0x140744d98: or esi, ecx
    rsi = t176;

    // 0x140744d9a: add esi, ebx
    rsi = t177;

    // 0x140744d9c: add r11d, r12d
    r11 = t178;

    // 0x140744d9f: add r11d, r8d
    r11 = t179;

    // 0x140744da2: sub r11d, esi
    r11 = t180;

    // 0x140744da5: shl r11, 0x36
    r11 = t181;

    // 0x140744db3: and rdx, rcx
    rdx = t182;

    // 0x140744db6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3231;

    // 0x140744dbd: sub rdx, rsi
    rdx = t183;

    // 0x140744dc0: add rdx, r11
    rdx = t184;

    // 0x140744dc3: mov r10, qword ptr [rbp - 0x28]
    r10 = v6123;

    // 0x140744dd5: imul rax, rsi
    rax = t185;

    // 0x140744dd9: sub rax, rdx
    rax = v7683;

    // 0x140744ddc: mov r9, qword ptr [rbp - 0x98]
    r9 = v6160;

    // 0x140744de7: add rax, rdx
    rax = v7677;

    // 0x140744dea: add rsi, rax
    rsi = v7657;

    // 0x140744df0: mov r8, qword ptr [rbp - 0x68]
    r8 = v7044;

    // 0x140744df8: add rax, rsi
    rax = v7709;

    // 0x140744e02: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3863;

    // 0x140744e0d: mov rax, qword ptr [rbp - 0xe0]
    rax = v3828;

    // 0x140744e14: or rax, rdx
    rax = v7759;

    // 0x140744e1a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3900;

    // 0x140744e25: or rax, rcx
    rax = v7768;

    // 0x140744e28: mov rcx, rax
    rcx = v7784;

    // 0x140744e2b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3244;

    // 0x140744e32: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4784;

    // 0x140744e39: mov rax, qword ptr [rbp - 0x60]
    rax = v6779;

    // 0x140744e3d: imul rax, rdx
    rax = t186;

    // 0x140744e41: add rsi, rax
    rsi = t187;

    // 0x140744e44: mov rdi, rax
    rdi = v7807;

    // 0x140744e55: sub rcx, rsi
    rcx = t188;

    // 0x140744e5c: sub rax, rsi
    rax = t189;

    // 0x140744e5f: add rsi, rcx
    rsi = v7811;

    // 0x140744e62: sub rax, rcx
    rax = v7839;

    // 0x140744e65: add rcx, rdi
    rcx = v7819;

    // 0x140744e68: sub rdx, rcx
    rdx = t190;

    // 0x140744e6f: add rsi, rax
    rsi = v7847;

    // 0x140744e72: mov rcx, rdx
    rcx = v7871;

    // 0x140744e75: sub rcx, rax
    rcx = v7891;

    // 0x140744e7c: add rcx, rsi
    rcx = v7883;

    // 0x140744e86: mov rax, qword ptr [rbp - 0x100]
    rax = v3283;

    // 0x140744e8d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5240;

    // 0x140744e94: sub rax, rcx
    rax = v7924;

    // 0x140744e97: imul rax, qword ptr [rbp - 0x20]
    rax = v7928;

    // 0x140744e9c: add rax, rcx
    rax = v7936;

    // 0x140744eb0: add rax, qword ptr [rbp - 0x50]
    rax = t191;

    // 0x140744eb4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3579;

    // 0x140744eb8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5190;

    // 0x140744ec2: add rax, rdx
    rax = t192;

    // 0x140744ec5: mov r8, qword ptr [rbp - 0x30]
    r8 = v5747;

    // 0x140744ec9: imul rax, r8
    rax = t193;

    // 0x140744ecd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x140744ed4: sub rdx, rax
    rdx = t194;

    // 0x140744ed7: sub rdx, rsi
    rdx = t195;

    // 0x140744ee4: add rcx, rdx
    rcx = t196;

    // 0x140744ee7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3229;

    // 0x140744ef1: add rdi, rax
    rdi = t197;

    // 0x140744efe: add rax, rdi
    rax = t198;

    // 0x140744f05: add rax, rcx
    rax = v8051;

    // 0x140744f2d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5389;

    // 0x140744f50: add rcx, rdx
    rcx = v8117;

    // 0x140744f53: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8119;

    // 0x140744f68: imul rsi, r8
    rsi = t199;

    // 0x140744f6c: sub rdx, rsi
    rdx = t200;

    // 0x140744f79: add rdi, rdx
    rdi = t201;

    // 0x140744f80: sub rdx, rdi
    rdx = v8153;

    // 0x140744f8d: add r8, rdx
    r8 = t202;

    // 0x140744f94: sub rdx, r8
    rdx = v8175;

    // 0x140744fa1: add r9, rdx
    r9 = t203;

    // 0x140744fa9: sub rdx, r9
    rdx = v8197;

    // 0x140744fb6: add r10, rdx
    r10 = t204;

    // 0x140744fbe: add rax, r11
    rax = v8023;

    // 0x140744fc4: add rax, rsi
    rax = t205;

    // 0x140744fc7: add rax, rdi
    rax = v8257;

    // 0x140744fca: add rax, r8
    rax = v8265;

    // 0x140744fcd: add rax, r9
    rax = v8273;

    // 0x140744fd0: add rax, r10
    rax = v8281;

    // 0x140744fd3: add rax, r15
    rax = t206;

    // 0x140744fe0: add rcx, rax
    rcx = t207;

    // 0x140744fe3: mov r12, r14
    r12 = v7551;

    // 0x140744fed: pop rbp
    rbp = v2057;

    // 0x1404420b7: mov rsp, r12
    rsp = v8315;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7055;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7527;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7210;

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
    r9 = v7731;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7905;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7940;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404420c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x14044aab1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427fd1a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427fd1b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140743ee4: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140743ef3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xd9;
    *(uint8_t*)0x7fff001feda6 = 0xc7;
    *(uint8_t*)0x7fff001feda5 = 0x35;
    *(uint8_t*)0x7fff001feda4 = 0x8a;
    *(uint8_t*)0x7fff001feda3 = 0x33;
    *(uint8_t*)0x7fff001feda2 = 0xa8;
    *(uint8_t*)0x7fff001feda1 = 0xcb;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140743f0f: mov ebx, eax
    *(bytes<0>*)<sym> = t292;

    // 0x140743f11: and ebx, edi
    *(bytes<0>*)<sym> = t293;

    // 0x140743f13: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t294;

    // 0x140743f16: and ecx, edi
    *(bytes<0>*)<sym> = t295;

    // 0x140743f26: mov r9d, r8d
    *(bytes<0>*)<sym> = t296;

    // 0x140743f29: and r9d, edi
    *(bytes<0>*)<sym> = t297;

    // 0x140743f34: cmp ebx, ecx
    *(bytes<0>*)<sym> = t298;

    // 0x140743f3a: add esi, edi
    *(bytes<0>*)<sym> = t299;

    // 0x140743f3c: add r8d, esi
    *(bytes<0>*)<sym> = t300;

    // 0x140743f42: and ebx, r10d
    *(bytes<0>*)<sym> = t301;

    // 0x140743f54: add eax, edx
    *(bytes<0>*)<sym> = t302;

    // 0x140743f58: cmp r9d, ebx
    *(bytes<0>*)<sym> = t303;

    // 0x140743f69: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t304;

    // 0x140743f73: and r8d, edi
    *(bytes<0>*)<sym> = t305;

    // 0x140743f76: or r8d, edx
    *(bytes<0>*)<sym> = t306;

    // 0x140743f79: add r8d, eax
    *(bytes<0>*)<sym> = t307;

    // 0x140743f9c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc722dd1971c8895c;

    // 0x140743fa5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3046;

    // 0x140743fae: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t308;
    *(uint8_t*)0x7fff001fedce = t309;
    *(uint8_t*)0x7fff001fedcd = t310;
    *(uint8_t*)0x7fff001fedcc = t311;
    *(uint8_t*)0x7fff001fedcb = t312;
    *(uint8_t*)0x7fff001fedca = t313;
    *(uint8_t*)0x7fff001fedc9 = t314;
    *(uint64_t*)0x7fff001fedc8 = v3061;

    // 0x140743fbe: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdeaf21002acf6848;

    // 0x140743fc4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3091;

    // 0x140743fd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdeaf21002acf6847;

    // 0x140743fd7: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2963;

    // 0x140743fde: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3132;

    // 0x140743fe8: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3145;

    // 0x140743fff: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t315;
    *(uint8_t*)0x7fff001fedbe = t316;
    *(uint8_t*)0x7fff001fedbd = t317;
    *(uint8_t*)0x7fff001fedbc = t318;
    *(uint8_t*)0x7fff001fedbb = t319;
    *(uint8_t*)0x7fff001fedba = t320;
    *(uint8_t*)0x7fff001fedb9 = t321;
    *(uint64_t*)0x7fff001fedb8 = v3177;

    // 0x140744008: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3190;

    // 0x140744011: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t322;
    *(uint8_t*)0x7fff001fed76 = t323;
    *(uint8_t*)0x7fff001fed75 = t324;
    *(uint8_t*)0x7fff001fed74 = t325;
    *(uint8_t*)0x7fff001fed73 = t326;
    *(uint8_t*)0x7fff001fed72 = t327;
    *(uint8_t*)0x7fff001fed71 = t328;
    *(uint64_t*)0x7fff001fed70 = v3203;

    // 0x140744020: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3216;

    // 0x140744034: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v3231;

    // 0x140744043: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3244;

    // 0x140744052: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t336;
    *(uint8_t*)0x7fff001fed4e = t337;
    *(uint8_t*)0x7fff001fed4d = t338;
    *(uint8_t*)0x7fff001fed4c = t339;
    *(uint8_t*)0x7fff001fed4b = t340;
    *(uint8_t*)0x7fff001fed4a = t341;
    *(uint8_t*)0x7fff001fed49 = t342;
    *(uint64_t*)0x7fff001fed48 = v3257;

    // 0x140744061: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v3270;

    // 0x14074406d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x140744168: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3229;

    // 0x140744172: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xfe;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xc2;
    *(uint64_t*)0x7fff001fedc0 = v3579;

    // 0x1407441a4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3296;

    // 0x1407441c8: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1407441cf: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1407441df: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407441f3: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074421d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3828;

    // 0x140744227: cmp r11d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140744232: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3863;

    // 0x140744239: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074424c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3900;

    // 0x1407442ab: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4041;

    // 0x1407442da: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3987;

    // 0x140744308: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3768f4c346232493;

    // 0x14074430b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14074431b: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3768f4c346232494;

    // 0x140744325: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4192;

    // 0x140744463: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074446b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074449d: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407444a4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407444b9: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407444c5: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407444f4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x35;
    *(uint8_t*)0x7fff001feddd = 0x73;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0x51;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0x71;
    *(uint64_t*)0x7fff001fedd8 = v4784;

    // 0x140744657: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x33;
    *(uint8_t*)0x7fff001fed7e = 0x2;
    *(uint8_t*)0x7fff001fed7d = 0x62;
    *(uint8_t*)0x7fff001fed7c = 0xf5;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v5190;

    // 0x140744691: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5240;

    // 0x1407446cb: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v4944;

    // 0x1407446e5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb911b8ab09486803;

    // 0x14074471d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5389;

    // 0x1407447b1: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x1407447ba: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5575;

    // 0x140744813: cmp r9, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x14074481d: movzx edi, r12b
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x140744846: and r10d, edi
    *(bytes<0>*)<sym> = t360;

    // 0x140744849: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v5747;

    // 0x140744857: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t368;
    *(uint8_t*)0x7fff001fede6 = t369;
    *(uint8_t*)0x7fff001fede5 = t370;
    *(uint8_t*)0x7fff001fede4 = t371;
    *(uint8_t*)0x7fff001fede3 = t372;
    *(uint8_t*)0x7fff001fede2 = t373;
    *(uint8_t*)0x7fff001fede1 = t374;
    *(uint64_t*)0x7fff001fede0 = v5776;

    // 0x1407448e0: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5236;

    // 0x140744979: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6123;

    // 0x140744ab1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6473;

    // 0x140744ae9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6546;

    // 0x140744b34: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v6670;

    // 0x140744b93: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t382;
    *(uint8_t*)0x7fff001fedd6 = t383;
    *(uint8_t*)0x7fff001fedd5 = t384;
    *(uint8_t*)0x7fff001fedd4 = t385;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v6779;

    // 0x140744c7b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7044;

    // 0x140744c7f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6160;

    // 0x140744c89: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7118;

    // 0x140744c94: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t386;
    *(uint8_t*)0x7fff001fedbe = t387;
    *(uint8_t*)0x7fff001fedbd = t388;
    *(uint8_t*)0x7fff001fedbc = t389;
    *(uint8_t*)0x7fff001fedbb = t390;
    *(uint8_t*)0x7fff001fedba = t391;
    *(uint8_t*)0x7fff001fedb9 = t392;
    *(uint64_t*)0x7fff001fedb8 = v7140;

    // 0x140744ccd: or eax, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x140744cd0: lea edx, [r15 + r12]
    *(bytes<0>*)<sym> = t393;

    // 0x140744ce5: and esi, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140744d03: lea ebx, [rax + r15]
    *(bytes<0>*)<sym> = t395;

    // 0x140744d07: or eax, r15d
    *(bytes<0>*)<sym> = t395;

    // 0x140744d0d: cmp edi, esi
    *(bytes<0>*)<sym> = t396;

    // 0x140744d15: cmp edx, esi
    *(bytes<0>*)<sym> = t396;

    // 0x140744d1b: add ebx, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x140744d20: and esi, r10d
    *(bytes<0>*)<sym> = t398;

    // 0x140744d23: sub ebx, eax
    *(bytes<0>*)<sym> = t399;

    // 0x140744d25: sub ebx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x140744d27: and r10d, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x140744d3c: or ebx, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x140744d41: cmp r8d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x140744d47: add r15d, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x140744d4d: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t405;

    // 0x140744d58: and r8d, r9d
    *(bytes<0>*)<sym> = t406;

    // 0x140744d5b: or r8d, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x140744d60: cmp r10d, esi
    *(bytes<0>*)<sym> = t408;

    // 0x140744d6e: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v7503;

    // 0x140744d71: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v7055;

    // 0x140744d79: mov qword ptr [rsi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v7527;

    // 0x140744d7d: mov qword ptr [rsi + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
    *(uint64_t*)0x7fff001fee90 = v7210;

    // 0x140744d87: add eax, edi
    *(bytes<0>*)<sym> = t437;

    // 0x140744d89: neg eax
    *(bytes<0>*)<sym> = t438;

    // 0x140744d8d: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t439;

    // 0x140744d96: and esi, edi
    *(bytes<0>*)<sym> = t440;

    // 0x140744d98: or esi, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x140744d9a: add esi, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x140744d9c: add r11d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x140744d9f: add r11d, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x140744da2: sub r11d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x140744dfb: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v7731;

    // 0x140744e7f: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
    *(uint64_t*)0x7fff001fef30 = v7905;

    // 0x140744e9f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
    *(uint64_t*)0x7fff001fefb0 = v7940;

    // 0x140744f08: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t466;
    *(uint8_t*)0x7fff001fefde = t467;
    *(uint8_t*)0x7fff001fefdd = t468;
    *(uint8_t*)0x7fff001fefdc = t469;
    *(uint8_t*)0x7fff001fefdb = t470;
    *(uint8_t*)0x7fff001fefda = t471;
    *(uint8_t*)0x7fff001fefd9 = t472;
    *(uint64_t*)0x7fff001fefd8 = v8063;

    // 0x140744f1c: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0xc6;
    *(uint8_t*)0x7fff001fefe5 = 0xed;
    *(uint8_t*)0x7fff001fefe4 = 0x59;
    *(uint8_t*)0x7fff001fefe3 = 0xa1;
    *(uint8_t*)0x7fff001fefe2 = 0x87;
    *(uint8_t*)0x7fff001fefe1 = 0x1b;
    *(uint64_t*)0x7fff001fefe0 = v8084;

    // 0x1404420ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1404420bf;

    // 0x1404420c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1404420cb;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t473;
    *(uint8_t*)0xfe35733f51df717f = t473;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t474;
    *(uint8_t*)0xfe35733f51df717f = t474;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t475;
    *(uint8_t*)0xfe35733f51df717f = t475;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t476;
    *(uint8_t*)0xfe35733f51df717f = t476;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t477;
    *(uint8_t*)0xfe35733f51df717f = t477;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t478;
    *(uint8_t*)0xfe35733f51df717f = t478;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t479;
    *(uint8_t*)0xfe35733f51df717f = t479;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t480;
    *(uint8_t*)0xfe35733f51df717f = t480;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t481;
    *(uint8_t*)0xfe35733f51df717f = t481;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t482;
    *(uint8_t*)0xfe35733f51df717f = t482;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t483;
    *(uint8_t*)0xfe35733f51df717f = t483;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t484;
    *(uint8_t*)0xfe35733f51df717f = t484;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t485;
    *(uint8_t*)0xfe35733f51df717f = t485;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t486;
    *(uint8_t*)0xfe35733f51df717f = t486;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t487;
    *(uint8_t*)0xfe35733f51df717f = t487;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t488;
    *(uint8_t*)0xfe35733f51df717f = t488;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t489;
    *(uint8_t*)0xfe35733f51df717f = t489;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t490;
    *(uint8_t*)0xfe35733f51df717f = t490;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t491;
    *(uint8_t*)0xfe35733f51df717f = t491;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t492;
    *(uint8_t*)0xfe35733f51df717f = t492;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t493;
    *(uint8_t*)0xfe35733f51df717f = t493;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t494;
    *(uint8_t*)0xfe35733f51df717f = t494;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t495;
    *(uint8_t*)0xfe35733f51df717f = t495;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t496;
    *(uint8_t*)0xfe35733f51df717f = t496;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t497;
    *(uint8_t*)0xfe35733f51df717f = t497;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t498;
    *(uint8_t*)0xfe35733f51df717f = t498;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t499;
    *(uint8_t*)0xfe35733f51df717f = t499;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t500;
    *(uint8_t*)0xfe35733f51df717f = t500;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t501;
    *(uint8_t*)0xfe35733f51df717f = t501;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t502;
    *(uint8_t*)0xfe35733f51df717f = t502;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t503;
    *(uint8_t*)0xfe35733f51df717f = t503;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t504;
    *(uint8_t*)0xfe35733f51df717f = t504;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t505;
    *(uint8_t*)0xfe35733f51df717f = t505;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t506;
    *(uint8_t*)0xfe35733f51df717f = t506;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t507;
    *(uint8_t*)0xfe35733f51df717f = t507;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t508;
    *(uint8_t*)0xfe35733f51df717f = t508;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t509;
    *(uint8_t*)0xfe35733f51df717f = t509;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t510;
    *(uint8_t*)0xfe35733f51df717f = t510;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t511;
    *(uint8_t*)0xfe35733f51df717f = t511;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t512;
    *(uint8_t*)0xfe35733f51df717f = t512;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t513;
    *(uint8_t*)0xfe35733f51df717f = t513;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t514;
    *(uint8_t*)0xfe35733f51df717f = t514;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t515;
    *(uint8_t*)0xfe35733f51df717f = t515;
```
