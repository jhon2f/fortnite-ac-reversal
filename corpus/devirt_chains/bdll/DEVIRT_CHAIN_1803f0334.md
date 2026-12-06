# Devirtualized pseudocode — chain bdll_1803f0334

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f0334` |
| seed | `0xe527fe72f514f4d3` |
| insns_emulated | `3436` |
| expected_insns | `3375` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b64dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2975 |
| raw mem_writes | 3429 |
| stmts after lifting | 6404 |
| constant-only writes before fold | 4194 |
| constant-only writes after fold  | 4194 |
| byte-stores coalesced | 358 |
| stmts killed by DCE | 2641 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff320
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3292 + v2050)
    t2 = (v3319 + v2049)
    t3 = -(v5436)
    t4 = (v5438 & v5446)
    t5 = (v5457 - v5434)
    t6 = (v5455 >> 0x24)
    t7 = (v5434 >> 0x24)
    t8 = zext<?>(v5489)
    t9 = zext<?>(v5498)
   t10 = (v5459 & v5446)
   t11 = zext<?>(v5522)
   t12 = (v5523 << 0x24)
   t13 = (v5531 | v5507)
   t14 = (v5547 ^ v5545)
   t15 = (v5549 * v5545)
   t16 = (v5560 >> 0x3c)
   t17 = (v5569 >> 0x20)
   t18 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t19 = (v5578 ^ v5556)
   t20 = (v5585 * v5545)
   t21 = (v5598 ^ v5596)
   t22 = (v5600 * v5596)
   t23 = (v5611 >> 0x3c)
   t24 = (v5620 >> 0x20)
   t25 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
   t26 = (v5629 ^ v5607)
   t27 = (v5636 * v5596)
   t28 = (v5643 ^ v5592)
   t29 = (v5654 ^ v5647)
   t30 = (v5665 ^ v5663)
   t31 = (v5667 * v5663)
   t32 = (v5678 >> 0x3c)
   t33 = (v5687 >> 0x20)
   t34 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t35 = (v5696 ^ v5674)
   t36 = (v5703 * v5663)
   t37 = (v5710 ^ v5592)
   t38 = (v5732 ^ v5714)
   t39 = (v5734 | v5656)
   t40 = concat(0x0, ((v5753 == 1) ? 0x1 : 0x0))
   t41 = (v5766 ^ v5764)
   t42 = (v5768 * v5764)
   t43 = (v5779 >> 0x3c)
   t44 = (v5788 >> 0x20)
   t45 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t46 = (v5797 ^ v5775)
   t47 = (v5804 * v5764)
   t48 = (v5811 ^ v5592)
   t49 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5856)
   t51 = zext<?>(v5859)
   t52 = (v5426 * v5860)
   t53 = (v5884 + v5867)
   t54 = (v5960 * v5871)
   t55 = (v6020 + v5972)
   t56 = (v7013 ^ v7009)
   t57 = (v7015 * v7009)
   t58 = (v7026 >> 0x3c)
   t59 = (v7035 >> 0x20)
   t60 = (v7037 >> (zext<64>(extract<7:0>(v7028)) & 0x3f))
   t61 = (v7044 ^ v7022)
   t62 = (v7061 * v7009)
   t63 = (v7074 ^ v7072)
   t64 = (v7076 * v7072)
   t65 = (v7087 >> 0x3c)
   t66 = (v7096 >> 0x20)
   t67 = (v7098 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
   t68 = (v7105 ^ v7083)
   t69 = (v7112 * v7072)
   t70 = (v7068 ^ v7119)
   t71 = (v7130 ^ v7123)
   t72 = (v7141 ^ v7139)
   t73 = (v7143 * v7139)
   t74 = (v7154 >> 0x3c)
   t75 = (v7163 >> 0x20)
   t76 = (v7165 >> (zext<64>(extract<7:0>(v7156)) & 0x3f))
   t77 = (v7172 ^ v7150)
   t78 = (v7179 * v7139)
   t79 = (v7186 ^ v7119)
   t80 = (v7199 ^ v7197)
   t81 = (v7201 * v7197)
   t82 = (v7212 >> 0x3c)
   t83 = (v7221 >> 0x20)
   t84 = (v7223 >> (zext<64>(extract<7:0>(v7214)) & 0x3f))
   t85 = (v7237 ^ v7190)
   t86 = (v7239 | v7132)
   t87 = (v7230 ^ v7208)
   t88 = (v7253 * v7197)
   t89 = (v7260 ^ v7119)
   t90 = (v7271 ^ v7264)
   t91 = (v7273 | v7246)
   t92 = concat(0x0, ((v7344 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7422)
   t94 = (v5538 ^ v7432)
   t95 = (v7434 * v7432)
   t96 = (v7445 >> 0x3c)
   t97 = (v7454 >> 0x20)
   t98 = (v7456 >> (zext<64>(extract<7:0>(v7447)) & 0x3f))
   t99 = (v7463 ^ v7441)
  t100 = (v7470 * v7432)
  t101 = (v7477 ^ v5592)
  t102 = (v7499 - v6605)
  t103 = (v7533 + v7525)
  t104 = zext<?>(v7571)
  t105 = (v7770 + v7772)
  t106 = (v7842 + v7844)
  t107 = (v7846 - v7854)
  t108 = (v7856 - v7838)
  t109 = (v7774 - v7838)
  t110 = (v7838 + v3811)
  t111 = (v7920 - v7922)
  t112 = (v7932 + v7924)
  t113 = (v7946 + v3437)
  t114 = (v7953 - v7922)
  t115 = (v7972 - v7982)
  t116 = (v7994 + v7986)
  t117 = (v7934 - v7982)
  t118 = (v7982 + v3974)
  t119 = (v8052 + v8054)
  t120 = (v8066 + v3463)
  t121 = (v8078 - v8074)
  t122 = (v8056 - v8074)
  t123 = (v8074 + v4189)
  t124 = (v8144 - v8151)
  t125 = (v8161 + v8153)
  t126 = zext<?>(v8248)
  t127 = zext<?>(v8251)
  t128 = zext<?>(v8259)
  t129 = zext<?>(v8270)
  t130 = zext<?>(v8275)
  t131 = zext<?>(v8283)
  t132 = zext<?>(v8292)
  t133 = zext<?>(v8295)
  t134 = zext<?>(v8304)
  t135 = (v8314 >> 0x1e)
  t136 = (v8323 >> 0x1d)
  t137 = zext<?>(v8332)
  t138 = concat(0x0, ((v8349 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8374)
  t141 = zext<?>(v8385)
  t142 = zext<?>(v8396)
  t143 = zext<?>(v8404)
  t144 = zext<?>(v8413)
  t145 = zext<?>(v8422)
  t146 = (v8414 << 0x1e)
  t147 = (v8305 | v8430)
  t148 = (v8444 >> 0x3c)
  t149 = (v7844 >> 0x3b)
  t150 = concat(extract<63:8>(v8453), (extract<7:0>(v8453) & 0xd))
  t151 = concat(extract<63:8>(v8375), ((v8472 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x36f44e, ((v8487 == 1) ? 0x1 : 0x0))
  t154 = concat(0x36f44e, (((v8487 == 1) ? 0x1 : 0x0) | (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0))))
  t155 = zext<?>(v8502)
  t156 = zext<?>(v8511)
  t157 = concat(extract<63:8>(v8512), ((v8525 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0) | ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0))))
  t161 = concat(0x0, (((((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0) | ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8453) & 0xd)))
  t162 = concat(0x36f44e, ((((v8487 == 1) ? 0x1 : 0x0) | (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8446)))
  t163 = (v8679 & v8437)
  t164 = concat(0x36f44e, (((((v8487 == 1) ? 0x1 : 0x0) | (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8446)) - (((((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0) | ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8453) & 0xd))))
  t165 = concat(0x36f44e, ((((((v8487 == 1) ? 0x1 : 0x0) | (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8446)) - (((((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0) | ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8453) & 0xd))) + 0x6))
  t166 = zext<?>(v8705)
  t167 = (v8706 << 0x3c)
  t168 = (v8681 | v8708)
  t169 = (v8722 - v8715)
  t170 = (v8761 + v8715)
  t171 = (v8784 - v8715)
  t172 = (v8715 + v8796)
  t173 = -(v8800)
  t174 = (v8796 + v8818)
  t175 = (v8786 - v8822)
  t176 = (v8850 - v8842)
  t177 = (v8852 - v8818)
  t178 = (v8870 + v8868)
  t179 = -(v8842)
  t180 = (v8882 - v8818)
  t181 = (v8842 + v8818)
  t182 = (v9053 * v9055)
  t183 = zext<?>(v9137)
  t184 = concat(extract<63:8>(v9138), (((v5837 == 1) ? 0x1 : 0x0) & v5761))
  t185 = zext<?>(v9147)
  t186 = concat(extract<63:8>(v9148), (((v7344 == 1) ? 0x1 : 0x0) | (((v5837 == 1) ? 0x1 : 0x0) & v5761)))
  t187 = zext<?>(v9169)
  t188 = zext<?>(v9463)
  t189 = -(v9498)
  t190 = concat(extract<63:8>(v9568), 0x9)
  t191 = (v9574 * v9572)
  t192 = (v9580 * v9461)
  t193 = (v9816 - v9792)
  t194 = (v9842 + v9834)
  t195 = zext<?>(v10252)
  t196 = zext<?>(v10493)
  t197 = zext<?>(v10584)
  t198 = zext<?>(v10645)
  t199 = zext<?>(v10706)
  t200 = zext<?>(v10737)
  t201 = zext<?>(v10858)
  t202 = concat(v10264, v10265, v10266, v10267, v10268, v10269, v10270, v10271)
  t203 = (v16010 ^ v16006)
  t204 = (v16012 * v16006)
  t205 = (v16023 >> 0x3c)
  t206 = (v16032 >> 0x20)
  t207 = (v16034 >> (zext<64>(extract<7:0>(v16025)) & 0x3f))
  t208 = (v16050 ^ v16048)
  t209 = (v16052 * v16048)
  t210 = (v16063 >> 0x3c)
  t211 = (v16072 >> 0x20)
  t212 = (v16074 >> (zext<64>(extract<7:0>(v16065)) & 0x3f))
  t213 = (v16041 ^ v16019)
  t214 = (v16088 * v16006)
  t215 = (v16081 ^ v16059)
  t216 = (v16099 * v16048)
  t217 = (v16106 ^ v16095)
  t218 = (v16117 ^ v16110)
  t219 = (v16141 ^ v16139)
  t220 = (v16143 * v16139)
  t221 = (v16154 >> 0x3c)
  t222 = (v16163 >> 0x20)
  t223 = (v16165 >> (zext<64>(extract<7:0>(v16156)) & 0x3f))
  t224 = (v16172 ^ v16150)
  t225 = (v16179 * v16139)
  t226 = (v16186 ^ v16095)
  t227 = (v16197 ^ v16190)
  t228 = (v16221 ^ v16219)
  t229 = (v16223 * v16219)
  t230 = (v16234 >> 0x3c)
  t231 = (v16243 >> 0x20)
  t232 = (v16245 >> (zext<64>(extract<7:0>(v16236)) & 0x3f))
  t233 = (v16252 ^ v16230)
  t234 = (v16259 * v16219)
  t235 = (v16266 ^ v16095)
  t236 = (v16277 ^ v16270)
  t237 = (v16331 | v16126)
  t238 = (v16333 | v16279)
  t239 = concat(0x0, ((v16345 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v16351)
  t241 = (v16374 ^ v16372)
  t242 = (v16376 * v16372)
  t243 = (v16387 >> 0x3c)
  t244 = (v16396 >> 0x20)
  t245 = (v16398 >> (zext<64>(extract<7:0>(v16389)) & 0x3f))
  t246 = (v16405 ^ v16383)
  t247 = (v16412 * v16372)
  t248 = (v16419 ^ v16095)
  t249 = (v16423 - v16430)
  t250 = (v16488 + v16438)
  t251 = (v16490 * v16359)
  t252 = (v16560 + v16430)
  t253 = (v17073 - v16785)
  t254 = (v17194 - v16785)
  t255 = (v17212 + v17204)
  t256 = (v16785 + v12013)
  t257 = (v17550 - v17523)
  t258 = (v17582 + v17574)
  t259 = -(v17566)
  t260 = (v17816 | v16352)
  t261 = (v17868 * v17861)
  t262 = (v17874 + v17870)
  t263 = (v17876 * v12039)
  t264 = (v18032 - v18034)
  t265 = (v18028 - v18048)
  t266 = (v18058 + v18050)
  t267 = (v18034 - v18068)
  t268 = (v18078 + v18068)
  t269 = (v18090 * v18082)
  t270 = (v18092 - v18048)
  t271 = (v18185 * v18187)
  t272 = zext<?>(v18195)
  t273 = zext<?>(v18198)
  t274 = (v18206 & v18189)
  t275 = (v18189 >> 0x26)
  t276 = zext<?>(v18224)
  t277 = (v18215 >> 0x23)
  t278 = zext<?>(v18239)
  t279 = zext<?>(v18242)
  t280 = zext<?>(v18250)
  t281 = zext<?>(v18253)
  t282 = zext<?>(v18261)
  t283 = zext<?>(v18269)
  t284 = (v18270 + (v18208 * 0x8))
  t285 = zext<?>(v18287)
  t286 = (v18288 << 0x26)
  t287 = (v18309 | v18277)
  t288 = (v18323 * v18316)
  t289 = (v18410 | v16199)
  t290 = (v18412 | v16119)
  t291 = concat(0x0, ((v18445 == 0) ? 0x1 : 0x0))
  t292 = (v18449 | v16299)
  t293 = (v18486 * v18187)
  t294 = (v18480 + v18490)
  t295 = (v18502 + v18494)
  t296 = (v18519 * v18488)
  t297 = (v18521 * v18525)
  t298 = (v18533 * v18488)
  t299 = (v18544 * v18488)
  t300 = (v18546 + v18529)
  t301 = (v18504 + v18562)
  t302 = (v18488 * v18484)
  t303 = (v18578 + v18562)
  t304 = concat(0x0, (((v18445 == 0) ? 0x1 : 0x0) & 0x80))
  t305 = zext<?>(v18632)
  t306 = (v18642 * v18425)
  t307 = (v18680 * v17861)
  t308 = (v18690 + v18698)
  t309 = (v18527 * v18721)
  t310 = (v18723 + v18540)
  t311 = (v18846 * v17861)
  t312 = (v18852 + v18848)
  t313 = (v18879 * v18881)
  t314 = (v18512 * v18881)
  t315 = (v18893 * v18887)
  t316 = (v18895 + v18883)
  t317 = (v18887 * v18877)
  t318 = (v18891 * v18881)
  t319 = (v18918 + v18922)
  t320 = (v20469 & v20471)
  t321 = (v20462 | v20473)
  t322 = (v20487 * v20480)
  t323 = (v20517 * v20509)
  t324 = (v20525 * v20523)
  t325 = (v20188 + v20531)
  t326 = (v20489 + v20531)
  t327 = (v20519 + v20531)
  t328 = (v20527 + v20531)
  t329 = (v20940 * v18451)
  t330 = -(v20948)
  t331 = (v20960 + v20952)
  t332 = (v20982 + v20974)
  t333 = (v21004 + v20996)
  t334 = (v20948 + v11819)
  t335 = (v21070 + v21062)
  t336 = (v21072 + v20010)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2051)
  t387 = extract<55:48>(v2051)
  t388 = extract<47:40>(v2051)
  t389 = extract<39:32>(v2051)
  t390 = extract<31:24>(v2051)
  t391 = extract<23:16>(v2051)
  t392 = extract<15:8>(v2051)
  t393 = extract<63:56>(v2247)
  t394 = extract<55:48>(v2247)
  t395 = extract<47:40>(v2247)
  t396 = extract<39:32>(v2247)
  t397 = extract<31:24>(v2247)
  t398 = extract<23:16>(v2247)
  t399 = extract<15:8>(v2247)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = extract<63:56>(v3300)
  t422 = extract<55:48>(v3300)
  t423 = extract<47:40>(v3300)
  t424 = extract<39:32>(v3300)
  t425 = extract<31:24>(v3300)
  t426 = extract<23:16>(v3300)
  t427 = extract<15:8>(v3300)
  t428 = extract<63:56>(v3327)
  t429 = extract<55:48>(v3327)
  t430 = extract<47:40>(v3327)
  t431 = extract<39:32>(v3327)
  t432 = extract<31:24>(v3327)
  t433 = extract<23:16>(v3327)
  t434 = extract<15:8>(v3327)
  t435 = extract<63:56>(v3359)
  t436 = extract<55:48>(v3359)
  t437 = extract<47:40>(v3359)
  t438 = extract<39:32>(v3359)
  t439 = extract<31:24>(v3359)
  t440 = extract<23:16>(v3359)
  t441 = extract<15:8>(v3359)
  t442 = extract<63:56>(v3385)
  t443 = extract<55:48>(v3385)
  t444 = extract<47:40>(v3385)
  t445 = extract<39:32>(v3385)
  t446 = extract<31:24>(v3385)
  t447 = extract<23:16>(v3385)
  t448 = extract<15:8>(v3385)
  t449 = extract<63:56>(v3398)
  t450 = extract<55:48>(v3398)
  t451 = extract<47:40>(v3398)
  t452 = extract<39:32>(v3398)
  t453 = extract<31:24>(v3398)
  t454 = extract<23:16>(v3398)
  t455 = extract<15:8>(v3398)
  t456 = extract<63:56>(v3411)
  t457 = extract<55:48>(v3411)
  t458 = extract<47:40>(v3411)
  t459 = extract<39:32>(v3411)
  t460 = extract<31:24>(v3411)
  t461 = extract<23:16>(v3411)
  t462 = extract<15:8>(v3411)
  t463 = extract<63:56>(v3424)
  t464 = extract<55:48>(v3424)
  t465 = extract<47:40>(v3424)
  t466 = extract<39:32>(v3424)
  t467 = extract<31:24>(v3424)
  t468 = extract<23:16>(v3424)
  t469 = extract<15:8>(v3424)
  t470 = extract<63:56>(v3437)
  t471 = extract<55:48>(v3437)
  t472 = extract<47:40>(v3437)
  t473 = extract<39:32>(v3437)
  t474 = extract<31:24>(v3437)
  t475 = extract<23:16>(v3437)
  t476 = extract<15:8>(v3437)
  t477 = extract<63:56>(v3463)
  t478 = extract<55:48>(v3463)
  t479 = extract<47:40>(v3463)
  t480 = extract<39:32>(v3463)
  t481 = extract<31:24>(v3463)
  t482 = extract<23:16>(v3463)
  t483 = extract<15:8>(v3463)
  t484 = extract<63:56>(v3476)
  t485 = extract<55:48>(v3476)
  t486 = extract<47:40>(v3476)
  t487 = extract<39:32>(v3476)
  t488 = extract<31:24>(v3476)
  t489 = extract<23:16>(v3476)
  t490 = extract<15:8>(v3476)
  t491 = extract<63:56>(v3515)
  t492 = extract<55:48>(v3515)
  t493 = extract<47:40>(v3515)
  t494 = extract<39:32>(v3515)
  t495 = extract<31:24>(v3515)
  t496 = extract<23:16>(v3515)
  t497 = extract<15:8>(v3515)
  t498 = extract<63:56>(v4606)
  t499 = extract<55:48>(v4606)
  t500 = extract<47:40>(v4606)
  t501 = extract<39:32>(v4606)
  t502 = extract<31:24>(v4606)
  t503 = extract<23:16>(v4606)
  t504 = extract<15:8>(v4606)
  t505 = (v5448 - 0x1)
  t506 = ((extract<31:0>(v5467) + 0xffffffff) + zext<?>(v5483))
  t507 = (v5489 - extract<31:0>(v5474))
  t508 = (v5507 - v5448)
  t509 = (v5498 + zext<?>(v5516))
  t510 = extract<63:56>(v5592)
  t511 = extract<55:48>(v5592)
  t512 = extract<47:40>(v5592)
  t513 = extract<39:32>(v5592)
  t514 = extract<31:24>(v5592)
  t515 = extract<23:16>(v5592)
  t516 = extract<15:8>(v5592)
  t517 = ((v5753 == 1) ? 0x1 : 0x0)
  t518 = extract<31:0>(v5755)
  t519 = (v5815 - v5822)
  t520 = ((v5837 == 1) ? 0x1 : 0x0)
  t521 = extract<31:0>(v5839)
  t522 = (v5856 & extract<31:0>(v5839))
  t523 = extract<63:56>(v5860)
  t524 = extract<55:48>(v5860)
  t525 = extract<47:40>(v5860)
  t526 = extract<39:32>(v5860)
  t527 = extract<31:24>(v5859)
  t528 = extract<23:16>(v5859)
  t529 = extract<15:8>(v5859)
  t530 = extract<31:0>(v7420)
  t531 = extract<63:56>(v7481)
  t532 = extract<55:48>(v7481)
  t533 = extract<47:40>(v7481)
  t534 = extract<39:32>(v7481)
  t535 = extract<31:24>(v7481)
  t536 = extract<23:16>(v7481)
  t537 = extract<15:8>(v7481)
  t538 = (v5859 | v7422)
  t539 = extract<63:56>(v7953)
  t540 = extract<55:48>(v7953)
  t541 = extract<47:40>(v7953)
  t542 = extract<39:32>(v7953)
  t543 = extract<31:24>(v7953)
  t544 = extract<23:16>(v7953)
  t545 = extract<15:8>(v7953)
  t546 = extract<31:0>(v7844)
  t547 = (v8248 & 0x591ec70)
  t548 = (v8251 + v8251)
  t549 = extract<31:0>((v7844 + v8268))
  t550 = (v8270 & 0x3fffffff)
  t551 = -(v8259)
  t552 = extract<31:0>((v7844 + v8284))
  t553 = (v8292 + 0x2591ec70)
  t554 = (v8295 & 0x3fffffff)
  t555 = (extract<31:0>(v8325) & 0x2de89c41)
  t556 = (v8275 - 0x2591ec70)
  t557 = (v8304 - v8275)
  t558 = (extract<31:0>(v8316) + extract<31:0>(v8355))
  t559 = (0x36f44e20 + v8374)
  t560 = (v8385 & 0x3fffffff)
  t561 = (v8385 - v8332)
  t562 = (v8404 - extract<31:0>(v8372))
  t563 = (0x3fffffff & v8413)
  t564 = (v8374 & 0x3fffffff)
  t565 = (v8396 - 0x36f44e20)
  t566 = (v8332 + extract<31:0>(v8372))
  t567 = -(v8502)
  t568 = (v8511 & 0x3fffffff)
  t569 = (v8422 - v8396)
  t570 = extract<63:56>(v7912)
  t571 = extract<55:48>(v7912)
  t572 = extract<47:40>(v7912)
  t573 = extract<39:32>(v7912)
  t574 = extract<31:24>(v7912)
  t575 = extract<23:16>(v7912)
  t576 = extract<15:8>(v7912)
  t577 = extract<63:56>(v8044)
  t578 = extract<55:48>(v8044)
  t579 = extract<47:40>(v8044)
  t580 = extract<39:32>(v8044)
  t581 = extract<31:24>(v8044)
  t582 = extract<23:16>(v8044)
  t583 = extract<15:8>(v8044)
  t584 = extract<63:56>(v8134)
  t585 = extract<55:48>(v8134)
  t586 = extract<47:40>(v8134)
  t587 = extract<39:32>(v8134)
  t588 = extract<31:24>(v8134)
  t589 = extract<23:16>(v8134)
  t590 = extract<15:8>(v8134)
  t591 = extract<63:56>(v8240)
  t592 = extract<55:48>(v8240)
  t593 = extract<47:40>(v8240)
  t594 = extract<39:32>(v8240)
  t595 = extract<31:24>(v8240)
  t596 = extract<23:16>(v8240)
  t597 = extract<15:8>(v8240)
  t598 = ((((((v8487 == 1) ? 0x1 : 0x0) | (((v8349 == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8446)) - (((((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0) | ((((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0) & ((v8525 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8453) & 0xd))) + 0x6)
  t599 = zext<?>(v8704)
  t600 = extract<63:56>(v8765)
  t601 = extract<55:48>(v8765)
  t602 = extract<47:40>(v8765)
  t603 = extract<39:32>(v8765)
  t604 = extract<31:24>(v8765)
  t605 = extract<23:16>(v8765)
  t606 = extract<15:8>(v8765)
  t607 = extract<63:56>(v8932)
  t608 = extract<55:48>(v8932)
  t609 = extract<47:40>(v8932)
  t610 = extract<39:32>(v8932)
  t611 = extract<31:24>(v8932)
  t612 = extract<23:16>(v8932)
  t613 = extract<15:8>(v8932)
  t614 = (((v7344 == 1) ? 0x1 : 0x0) | (((v5837 == 1) ? 0x1 : 0x0) & v5761))
  t615 = zext<?>(v9168)
  t616 = extract<31:0>(v9461)
  t617 = extract<63:56>(v9533)
  t618 = extract<55:48>(v9533)
  t619 = extract<47:40>(v9533)
  t620 = extract<39:32>(v9533)
  t621 = extract<31:24>(v9461)
  t622 = extract<23:16>(v9461)
  t623 = extract<15:8>(v9461)
  t624 = concat(v9720, v9721, v9722, v9723, v9724, v9725, v9726, v9727, v9542, v9543, v9544, v9545, v9546, v9547, v9548, v9549)
  t625 = concat(v8976, v8977, v8978, v8979, v8980, v8981, v8982, v8983, v8941, v8942, v8943, v8944, v8945, v8946, v8947, v8948)
  t626 = concat(v8774, v8775, v8776, v8777, v8778, v8779, v8780, v8781, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t627 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v8633, v8634, v8635, v8636, v8637, v8638, v8639, v8640)
  t628 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v8622, v8623, v8624, v8625, v8626, v8627, v8628, v8629)
  t629 = concat(v8611, v8612, v8613, v8614, v8615, v8616, v8617, v8618, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t630 = concat(v8600, v8601, v8602, v8603, v8604, v8605, v8606, v8607, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t631 = extract<63:56>(v10162)
  t632 = extract<55:48>(v10162)
  t633 = extract<47:40>(v10162)
  t634 = extract<39:32>(v10162)
  t635 = extract<31:24>(v10162)
  t636 = extract<23:16>(v10162)
  t637 = extract<15:8>(v10162)
  t638 = extract<63:56>(v12026)
  t639 = extract<55:48>(v12026)
  t640 = extract<47:40>(v12026)
  t641 = extract<39:32>(v12026)
  t642 = extract<31:24>(v12026)
  t643 = extract<23:16>(v12026)
  t644 = extract<15:8>(v12026)
  t645 = extract<63:56>(v12039)
  t646 = extract<55:48>(v12039)
  t647 = extract<47:40>(v12039)
  t648 = extract<39:32>(v12039)
  t649 = extract<31:24>(v12039)
  t650 = extract<23:16>(v12039)
  t651 = extract<15:8>(v12039)
  t652 = extract<63:56>(v12052)
  t653 = extract<55:48>(v12052)
  t654 = extract<47:40>(v12052)
  t655 = extract<39:32>(v12052)
  t656 = extract<31:24>(v12052)
  t657 = extract<23:16>(v12052)
  t658 = extract<15:8>(v12052)
  t659 = extract<63:56>(v12078)
  t660 = extract<55:48>(v12078)
  t661 = extract<47:40>(v12078)
  t662 = extract<39:32>(v12078)
  t663 = extract<31:24>(v12078)
  t664 = extract<23:16>(v12078)
  t665 = extract<15:8>(v12078)
  t666 = extract<63:56>(v12104)
  t667 = extract<55:48>(v12104)
  t668 = extract<47:40>(v12104)
  t669 = extract<39:32>(v12104)
  t670 = extract<31:24>(v12104)
  t671 = extract<23:16>(v12104)
  t672 = extract<15:8>(v12104)
  t673 = extract<63:56>(v12117)
  t674 = extract<55:48>(v12117)
  t675 = extract<47:40>(v12117)
  t676 = extract<39:32>(v12117)
  t677 = extract<31:24>(v12117)
  t678 = extract<23:16>(v12117)
  t679 = extract<15:8>(v12117)
  t680 = extract<63:56>(v16119)
  t681 = extract<55:48>(v16119)
  t682 = extract<47:40>(v16119)
  t683 = extract<39:32>(v16119)
  t684 = extract<31:24>(v16119)
  t685 = extract<23:16>(v16119)
  t686 = extract<15:8>(v16119)
  t687 = extract<63:56>(v16199)
  t688 = extract<55:48>(v16199)
  t689 = extract<47:40>(v16199)
  t690 = extract<39:32>(v16199)
  t691 = extract<31:24>(v16199)
  t692 = extract<23:16>(v16199)
  t693 = extract<15:8>(v16199)
  t694 = extract<63:56>(v16279)
  t695 = extract<55:48>(v16279)
  t696 = extract<47:40>(v16279)
  t697 = extract<39:32>(v16279)
  t698 = extract<31:24>(v16279)
  t699 = extract<23:16>(v16279)
  t700 = extract<15:8>(v16279)
  t701 = (extract<31:0>(v16349) & 0x1)
  t702 = extract<63:56>(v16352)
  t703 = extract<55:48>(v16352)
  t704 = extract<47:40>(v16352)
  t705 = extract<39:32>(v16352)
  t706 = extract<31:24>(v16351)
  t707 = extract<23:16>(v16351)
  t708 = extract<15:8>(v16351)
  t709 = extract<63:56>(v17624)
  t710 = extract<55:48>(v17624)
  t711 = extract<47:40>(v17624)
  t712 = extract<39:32>(v17624)
  t713 = extract<31:24>(v17624)
  t714 = extract<23:16>(v17624)
  t715 = extract<15:8>(v17624)
  t716 = extract<63:56>(v17799)
  t717 = extract<55:48>(v17799)
  t718 = extract<47:40>(v17799)
  t719 = extract<39:32>(v17799)
  t720 = extract<31:24>(v17799)
  t721 = extract<23:16>(v17799)
  t722 = extract<15:8>(v17799)
  t723 = extract<63:56>(v17884)
  t724 = extract<55:48>(v17884)
  t725 = extract<47:40>(v17884)
  t726 = extract<39:32>(v17884)
  t727 = extract<31:24>(v17884)
  t728 = extract<23:16>(v17884)
  t729 = extract<15:8>(v17884)
  t730 = extract<63:56>(v18166)
  t731 = extract<55:48>(v18166)
  t732 = extract<47:40>(v18166)
  t733 = extract<39:32>(v18166)
  t734 = extract<31:24>(v18166)
  t735 = extract<23:16>(v18166)
  t736 = extract<15:8>(v18166)
  t737 = extract<31:0>(v18189)
  t738 = (v18195 & 0x7ffff)
  t739 = (extract<31:0>(v18217) & 0x7ffff)
  t740 = extract<31:0>(v18232)
  t741 = (v18239 & 0x7)
  t742 = extract<31:0>((v18243 + (v18225 * 0x8)))
  t743 = (extract<31:0>(v18232) & 0x3c00000)
  t744 = (v18253 | v18250)
  t745 = (v18198 << 0x3)
  t746 = (v18277 - v18270)
  t747 = (v18261 + zext<?>(v18281))
  t748 = extract<63:56>(v18451)
  t749 = extract<55:48>(v18451)
  t750 = extract<47:40>(v18451)
  t751 = extract<39:32>(v18451)
  t752 = extract<31:24>(v18451)
  t753 = extract<23:16>(v18451)
  t754 = extract<15:8>(v18451)
  t755 = (((v18445 == 0) ? 0x1 : 0x0) & 0x80)
  t756 = zext<?>(v18631)
  t757 = extract<63:56>(v18649)
  t758 = extract<55:48>(v18649)
  t759 = extract<47:40>(v18649)
  t760 = extract<39:32>(v18649)
  t761 = extract<31:24>(v18649)
  t762 = extract<23:16>(v18649)
  t763 = extract<15:8>(v18649)
  t764 = extract<63:56>(v18702)
  t765 = extract<55:48>(v18702)
  t766 = extract<47:40>(v18702)
  t767 = extract<39:32>(v18702)
  t768 = extract<31:24>(v18702)
  t769 = extract<23:16>(v18702)
  t770 = extract<15:8>(v18702)
  t771 = extract<63:56>(v18751)
  t772 = extract<55:48>(v18751)
  t773 = extract<47:40>(v18751)
  t774 = extract<39:32>(v18751)
  t775 = extract<31:24>(v18751)
  t776 = extract<23:16>(v18751)
  t777 = extract<15:8>(v18751)
  t778 = extract<63:56>(v18899)
  t779 = extract<55:48>(v18899)
  t780 = extract<47:40>(v18899)
  t781 = extract<39:32>(v18899)
  t782 = extract<31:24>(v18899)
  t783 = extract<23:16>(v18899)
  t784 = extract<15:8>(v18899)
  t785 = extract<63:56>(v18926)
  t786 = extract<55:48>(v18926)
  t787 = extract<47:40>(v18926)
  t788 = extract<39:32>(v18926)
  t789 = extract<31:24>(v18926)
  t790 = extract<23:16>(v18926)
  t791 = extract<15:8>(v18926)
  t792 = extract<63:56>(v19463)
  t793 = extract<55:48>(v19463)
  t794 = extract<47:40>(v19463)
  t795 = extract<39:32>(v19463)
  t796 = extract<31:24>(v19463)
  t797 = extract<23:16>(v19463)
  t798 = extract<15:8>(v19463)
  t799 = extract<63:56>(v20010)
  t800 = extract<55:48>(v20010)
  t801 = extract<47:40>(v20010)
  t802 = extract<39:32>(v20010)
  t803 = extract<31:24>(v20010)
  t804 = extract<23:16>(v20010)
  t805 = extract<15:8>(v20010)
  t806 = extract<63:56>(v20023)
  t807 = extract<55:48>(v20023)
  t808 = extract<47:40>(v20023)
  t809 = extract<39:32>(v20023)
  t810 = extract<31:24>(v20023)
  t811 = extract<23:16>(v20023)
  t812 = extract<15:8>(v20023)
  t813 = extract<63:56>(v20036)
  t814 = extract<55:48>(v20036)
  t815 = extract<47:40>(v20036)
  t816 = extract<39:32>(v20036)
  t817 = extract<31:24>(v20036)
  t818 = extract<23:16>(v20036)
  t819 = extract<15:8>(v20036)
  t820 = extract<63:56>(v20049)
  t821 = extract<55:48>(v20049)
  t822 = extract<47:40>(v20049)
  t823 = extract<39:32>(v20049)
  t824 = extract<31:24>(v20049)
  t825 = extract<23:16>(v20049)
  t826 = extract<15:8>(v20049)
  t827 = extract<63:56>(v20075)
  t828 = extract<55:48>(v20075)
  t829 = extract<47:40>(v20075)
  t830 = extract<39:32>(v20075)
  t831 = extract<31:24>(v20075)
  t832 = extract<23:16>(v20075)
  t833 = extract<15:8>(v20075)
  t834 = extract<63:56>(v20088)
  t835 = extract<55:48>(v20088)
  t836 = extract<47:40>(v20088)
  t837 = extract<39:32>(v20088)
  t838 = extract<31:24>(v20088)
  t839 = extract<23:16>(v20088)
  t840 = extract<15:8>(v20088)
  t841 = extract<63:56>(v20101)
  t842 = extract<55:48>(v20101)
  t843 = extract<47:40>(v20101)
  t844 = extract<39:32>(v20101)
  t845 = extract<31:24>(v20101)
  t846 = extract<23:16>(v20101)
  t847 = extract<15:8>(v20101)
  t848 = extract<63:56>(v20663)
  t849 = extract<55:48>(v20663)
  t850 = extract<47:40>(v20663)
  t851 = extract<39:32>(v20663)
  t852 = extract<31:24>(v20663)
  t853 = extract<23:16>(v20663)
  t854 = extract<15:8>(v20663)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18022ab9a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181284e1c: mov rbp, rsp
    rbp = v2770;

    // 0x181284e26: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181284e2e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181284e3d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x181284e52: mov r14, rsi
    r14 = v2792;

    // 0x181284e65: mov rdi, rcx
    rdi = v2828;

    // 0x181284e68: mov r10, rcx
    r10 = v2828;

    // 0x181284e6b: xor rdi, rax
    rdi = v2830;

    // 0x181284e72: mov rcx, rdi
    rcx = v2843;

    // 0x181284e79: mov rbx, rdi
    rbx = v2843;

    // 0x181284e8d: mov r9, r10
    r9 = v2834;

    // 0x181284e90: mov r15, r10
    r15 = v2834;

    // 0x181284e93: xor r9, r8
    r9 = v2872;

    // 0x181284e9a: mov rcx, r9
    rcx = v2885;

    // 0x181284ea1: mov r10, r9
    r10 = v2885;

    // 0x181284ed3: mov r8, r15
    r8 = v2876;

    // 0x181284eda: xor r8, rax
    r8 = v2952;

    // 0x181284ee1: mov rcx, r8
    rcx = v2974;

    // 0x181284ee8: mov r10, r8
    r10 = v2974;

    // 0x181284eff: mov r13, r9
    r13 = v3012;

    // 0x181284f0d: mov r9, rbx
    r9 = v2921;

    // 0x181284f30: or rcx, rdi
    rcx = v2945;

    // 0x181284f40: mov r8, r15
    r8 = v2876;

    // 0x181284f43: xor r8, rdi
    r8 = v3092;

    // 0x181284f4a: mov rcx, r8
    rcx = v3103;

    // 0x181284f51: mov r10, r8
    r10 = v3103;

    // 0x181284f81: imul rcx, rdi
    rcx = v3171;

    // 0x181284f85: mov r13, rdi
    r13 = v3164;

    // 0x181284fad: mov r15, r8
    r15 = v3210;

    // 0x181284fc3: mov r9, rsi
    r9 = v2792;

    // 0x181284fc9: imul rax, r8
    rax = v3232;

    // 0x181284ff3: mov rsi, r14
    rsi = v2820;

    // 0x181284ff9: add rsi, qword ptr [r12 + 0x38]
    rsi = t1;

    // 0x181285005: add r14, qword ptr [r12 + 0x80]
    r14 = t2;

    // 0x181285014: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18128501f: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x181285028: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181285034: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181285040: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18128504f: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18128505b: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18128506a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181285088: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x181285097: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1812850c4: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1812850fb: mov r14, qword ptr [rbp - 0x10]
    r14 = v3012;

    // 0x181285103: imul r8, r13
    r8 = v3562;

    // 0x181285113: imul rdi, r15
    rdi = v3576;

    // 0x181285124: mov r8, qword ptr [rbp - 0x18]
    r8 = v2876;

    // 0x18128514a: imul r8, r13
    r8 = v3639;

    // 0x18128515a: imul rdi, r15
    rdi = v3653;

    // 0x18128518d: imul r8, r13
    r8 = v3721;

    // 0x18128519d: imul rdi, r15
    rdi = v3735;

    // 0x1812851e0: imul rcx, r13
    rcx = v3830;

    // 0x1812851ea: imul rdx, r15
    rdx = v3844;

    // 0x181285213: imul rdi, r13
    rdi = v3902;

    // 0x181285223: imul rdx, r15
    rdx = v3916;

    // 0x18128527e: imul rdi, r13
    rdi = v4025;

    // 0x18128528b: mov rbx, r9
    rbx = v3248;

    // 0x181285291: imul rdx, r15
    rdx = v4039;

    // 0x1812852c3: mov r9, r14
    r9 = v3560;

    // 0x1812852c6: imul rdi, r13
    rdi = v4100;

    // 0x1812852da: imul rdx, r15
    rdx = v4116;

    // 0x1812852fb: mov rdi, rdx
    rdi = v4169;

    // 0x18128530e: mov r14, rdx
    r14 = v4189;

    // 0x181285345: imul rdx, r13
    rdx = v4277;

    // 0x18128534f: imul rdi, r15
    rdi = v4291;

    // 0x1812853a0: mov r8, rax
    r8 = v4440;

    // 0x1812853f1: mov rbx, r9
    rbx = v4102;

    // 0x1812853f8: imul r8, r13
    r8 = v4541;

    // 0x181285402: mov r9, qword ptr [rbp - 0x20]
    r9 = v4055;

    // 0x181285410: imul rdi, r15
    rdi = v4555;

    // 0x181285421: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3411;

    // 0x181285447: imul r8, r13
    r8 = v4638;

    // 0x18128545b: imul rdi, r15
    rdi = v4663;

    // 0x1812854b9: mov r14, r11
    r14 = v2807;

    // 0x1812854c2: mov rax, r10
    rax = v3216;

    // 0x1812854e4: add rcx, rdx
    rcx = v4823;

    // 0x181285503: mov rdx, r10
    rdx = v3216;

    // 0x18128551d: add rcx, rdi
    rcx = v4876;

    // 0x181285542: mov rdx, r10
    rdx = v3216;

    // 0x18128555c: add rcx, rdi
    rcx = v4940;

    // 0x18128556c: mov rdx, r10
    rdx = v3216;

    // 0x181285586: add rsi, rdi
    rsi = v4989;

    // 0x1812855a8: mov rcx, r10
    rcx = v3216;

    // 0x1812855c2: add rdi, rdx
    rdi = v5053;

    // 0x1812855d6: mov rcx, r10
    rcx = v3216;

    // 0x1812855f0: add rdi, rdx
    rdi = v5113;

    // 0x181285604: mov rcx, r10
    rcx = v3216;

    // 0x18128561e: add rdi, rdx
    rdi = v5173;

    // 0x181285632: mov rcx, r10
    rcx = v3216;

    // 0x18128564c: mov r8, r9
    r8 = v4563;

    // 0x18128564f: add rdi, rdx
    rdi = v5233;

    // 0x181285684: mov rdi, r13
    rdi = v3177;

    // 0x1812856a0: sub rax, rcx
    rax = v5325;

    // 0x1812856aa: add rsi, rax
    rsi = v5329;

    // 0x1812856f4: mov r12, qword ptr [rbp - 0x58]
    r12 = v3359;

    // 0x1812856f8: mov rax, r12
    rax = v5434;

    // 0x1812856fb: neg rax
    rax = t3;

    // 0x181285708: and rax, rcx
    rax = t4;

    // 0x18128570b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3437;

    // 0x181285712: mov rbx, r11
    rbx = v5455;

    // 0x181285715: sub rbx, r12
    rbx = t5;

    // 0x181285718: shr r11, 0x24
    r11 = t6;

    // 0x18128571c: shr r12, 0x24
    r12 = t7;

    // 0x181285724: adc r11d, -1
    r11 = t8;

    // 0x181285728: sub r11d, r12d
    r11 = t9;

    // 0x18128572b: and rbx, rcx
    rbx = t10;

    // 0x181285731: adc r11d, 0
    r11 = t11;

    // 0x181285735: shl r11, 0x24
    r11 = t12;

    // 0x181285739: or r11, rbx
    r11 = t13;

    // 0x181285746: mov r12, r11
    r12 = v5538;

    // 0x181285749: xor r12, rbx
    r12 = t14;

    // 0x18128574c: imul r12, rbx
    r12 = t15;

    // 0x181285750: mov rcx, r12
    rcx = v5556;

    // 0x181285753: shr rcx, 0x3c
    rcx = t16;

    // 0x181285757: mov rax, r12
    rax = v5556;

    // 0x18128575a: shr rax, 0x20
    rax = t17;

    // 0x18128575e: shr rax, cl
    rax = t18;

    // 0x181285761: xor rax, r12
    rax = t19;

    // 0x181285764: imul rax, rbx
    rax = t20;

    // 0x181285772: mov r13, r11
    r13 = v5538;

    // 0x181285775: xor r13, rbx
    r13 = t21;

    // 0x181285778: imul r13, rbx
    r13 = t22;

    // 0x18128577c: mov rcx, r13
    rcx = v5607;

    // 0x18128577f: shr rcx, 0x3c
    rcx = t23;

    // 0x181285783: mov r12, r13
    r12 = v5607;

    // 0x181285786: shr r12, 0x20
    r12 = t24;

    // 0x18128578a: shr r12, cl
    r12 = t25;

    // 0x18128578d: xor r12, r13
    r12 = t26;

    // 0x181285790: imul r12, rbx
    r12 = t27;

    // 0x181285794: xor r12, rax
    r12 = t28;

    // 0x1812857a1: xor rbx, r12
    rbx = t29;

    // 0x1812857ae: mov r9, r11
    r9 = v5538;

    // 0x1812857b1: xor r9, r12
    r9 = t30;

    // 0x1812857b4: imul r9, r12
    r9 = t31;

    // 0x1812857b8: mov rcx, r9
    rcx = v5674;

    // 0x1812857bb: shr rcx, 0x3c
    rcx = t32;

    // 0x1812857bf: mov r13, r9
    r13 = v5674;

    // 0x1812857c2: shr r13, 0x20
    r13 = t33;

    // 0x1812857c6: shr r13, cl
    r13 = t34;

    // 0x1812857c9: xor r13, r9
    r13 = t35;

    // 0x1812857cc: imul r13, r12
    r13 = t36;

    // 0x1812857d0: xor r13, rax
    r13 = t37;

    // 0x1812857e1: xor rcx, r13
    rcx = t38;

    // 0x1812857e6: or rcx, rbx
    rcx = t39;

    // 0x1812857e9: sete sil
    rsi = t40;

    // 0x1812857fd: mov rbx, r11
    rbx = v5538;

    // 0x181285800: xor rbx, r9
    rbx = t41;

    // 0x181285803: imul rbx, r9
    rbx = t42;

    // 0x181285807: mov rcx, rbx
    rcx = v5775;

    // 0x18128580a: shr rcx, 0x3c
    rcx = t43;

    // 0x18128580e: mov r12, rbx
    r12 = v5775;

    // 0x181285811: shr r12, 0x20
    r12 = t44;

    // 0x181285815: shr r12, cl
    r12 = t45;

    // 0x181285818: xor r12, rbx
    r12 = t46;

    // 0x18128581b: imul r12, r9
    r12 = t47;

    // 0x18128581f: xor r12, rax
    r12 = t48;

    // 0x181285831: sete bl
    rbx = t49;

    // 0x18128583e: mov ecx, esi
    rcx = t50;

    // 0x181285840: and ecx, ebx
    rcx = t51;

    // 0x181285842: imul rdi, rcx
    rdi = t52;

    // 0x181285846: mov rbx, rcx
    rbx = v5860;

    // 0x181285850: sub rdx, r10
    rdx = v5848;

    // 0x181285853: add rdx, rdi
    rdx = t53;

    // 0x18128585a: add r15, r10
    r15 = v5900;

    // 0x18128585d: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5384;

    // 0x181285868: add r15, rdx
    r15 = v5908;

    // 0x1812858aa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2876;

    // 0x1812858ae: xor rdi, rdx
    rdi = v5980;

    // 0x1812858b5: mov rcx, rdi
    rcx = v5991;

    // 0x1812858bc: mov rsi, rdi
    rsi = v5991;

    // 0x1812858c6: imul r9, rbx
    r9 = t54;

    // 0x1812858ca: add r9, r8
    r9 = t55;

    // 0x1812858cd: mov r15, r9
    r15 = v6024;

    // 0x1812858d7: mov rdi, rsi
    rdi = v6041;

    // 0x1812858e4: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4894;

    // 0x1812858eb: mov rsi, r9
    rsi = v6049;

    // 0x1812858ee: xor rsi, rdx
    rsi = v6047;

    // 0x1812858f5: mov rcx, rsi
    rcx = v6060;

    // 0x1812858fc: mov r8, rsi
    r8 = v6060;

    // 0x18128590a: mov r10, rdi
    r10 = v6089;

    // 0x181285925: mov rdi, r9
    rdi = v6049;

    // 0x181285928: mov rbx, r9
    rbx = v6049;

    // 0x18128592b: xor rdi, rdx
    rdi = v6120;

    // 0x181285932: mov rcx, rdi
    rcx = v6133;

    // 0x181285939: mov rsi, rdi
    rsi = v6133;

    // 0x181285962: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6190;

    // 0x181285967: mov r12, r14
    r12 = v4780;

    // 0x181285976: mov r13, qword ptr [rbp - 0x48]
    r13 = v3212;

    // 0x18128598e: imul rdx, rcx
    rdx = v6241;

    // 0x1812859b0: mov r14, rbx
    r14 = v6124;

    // 0x1812859b3: mov r10, rbx
    r10 = v6124;

    // 0x1812859b6: xor r10, r8
    r10 = v6273;

    // 0x1812859bd: mov rcx, r10
    rcx = v6286;

    // 0x1812859c4: mov rbx, r10
    rbx = v6286;

    // 0x1812859f9: mov r9, r14
    r9 = v6275;

    // 0x1812859fc: xor r9, r8
    r9 = v6355;

    // 0x181285a03: mov rcx, r9
    rcx = v6366;

    // 0x181285a0a: mov r10, r9
    r10 = v6366;

    // 0x181285a1b: mov r9, r13
    r9 = v6219;

    // 0x181285a46: mov rbx, r8
    rbx = v6442;

    // 0x181285a57: mov r9, r14
    r9 = v6275;

    // 0x181285a5a: xor r9, r8
    r9 = v6462;

    // 0x181285a61: mov rcx, r9
    rcx = v6473;

    // 0x181285a68: mov r10, r9
    r10 = v6473;

    // 0x181285a86: mov rcx, r10
    rcx = v6513;

    // 0x181285aa3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2794;

    // 0x181285aaa: mov r8, r10
    r8 = v6561;

    // 0x181285aad: xor r8, rdi
    r8 = v6559;

    // 0x181285ab4: mov rcx, r8
    rcx = v6572;

    // 0x181285abb: mov rsi, r8
    rsi = v6572;

    // 0x181285ac9: add r9, rdx
    r9 = v6531;

    // 0x181285add: mov r8, r10
    r8 = v6561;

    // 0x181285ae0: xor r8, rdi
    r8 = v6624;

    // 0x181285ae7: mov rcx, r8
    rcx = v6635;

    // 0x181285aee: mov rdx, r8
    rdx = v6635;

    // 0x181285b0c: mov r8, r10
    r8 = v6561;

    // 0x181285b0f: mov r14, r10
    r14 = v6561;

    // 0x181285b12: xor r8, rdi
    r8 = v6682;

    // 0x181285b19: mov rcx, r8
    rcx = v6695;

    // 0x181285b20: mov r10, r8
    r10 = v6695;

    // 0x181285b8a: mov rdi, r14
    rdi = v6686;

    // 0x181285b8d: xor rdi, rsi
    rdi = v6818;

    // 0x181285b94: mov rcx, rdi
    rcx = v6829;

    // 0x181285b9b: mov r8, rdi
    r8 = v6829;

    // 0x181285bce: mov rdi, r14
    rdi = v6686;

    // 0x181285bd1: xor rdi, rsi
    rdi = v6902;

    // 0x181285bd8: mov rcx, rdi
    rcx = v6913;

    // 0x181285bdf: mov r8, rdi
    r8 = v6913;

    // 0x181285c06: mov rsi, r8
    rsi = v6973;

    // 0x181285c0c: sub rsi, r15
    rsi = v6993;

    // 0x181285c19: mov r13, qword ptr [rbp - 0x28]
    r13 = v3411;

    // 0x181285c1d: mov r10, r13
    r10 = v7011;

    // 0x181285c20: xor r10, rdi
    r10 = t56;

    // 0x181285c23: imul r10, rdi
    r10 = t57;

    // 0x181285c27: mov rcx, r10
    rcx = v7022;

    // 0x181285c2a: shr rcx, 0x3c
    rcx = t58;

    // 0x181285c2e: mov r8, r10
    r8 = v7022;

    // 0x181285c31: shr r8, 0x20
    r8 = t59;

    // 0x181285c35: shr r8, cl
    r8 = t60;

    // 0x181285c45: xor r8, r10
    r8 = t61;

    // 0x181285c48: imul r8, rdi
    r8 = t62;

    // 0x181285c56: mov r10, r13
    r10 = v7011;

    // 0x181285c59: xor r10, rdi
    r10 = t63;

    // 0x181285c5c: imul r10, rdi
    r10 = t64;

    // 0x181285c60: mov rcx, r10
    rcx = v7083;

    // 0x181285c63: shr rcx, 0x3c
    rcx = t65;

    // 0x181285c67: mov rsi, r10
    rsi = v7083;

    // 0x181285c6a: shr rsi, 0x20
    rsi = t66;

    // 0x181285c6e: shr rsi, cl
    rsi = t67;

    // 0x181285c71: xor rsi, r10
    rsi = t68;

    // 0x181285c74: imul rsi, rdi
    rsi = t69;

    // 0x181285c78: xor r8, rsi
    r8 = t70;

    // 0x181285c85: xor rdi, r8
    rdi = t71;

    // 0x181285c92: mov rbx, r13
    rbx = v7011;

    // 0x181285c95: xor rbx, r10
    rbx = t72;

    // 0x181285c98: imul rbx, r10
    rbx = t73;

    // 0x181285c9c: mov rcx, rbx
    rcx = v7150;

    // 0x181285c9f: shr rcx, 0x3c
    rcx = t74;

    // 0x181285ca3: mov r8, rbx
    r8 = v7150;

    // 0x181285ca6: shr r8, 0x20
    r8 = t75;

    // 0x181285caa: shr r8, cl
    r8 = t76;

    // 0x181285cad: xor r8, rbx
    r8 = t77;

    // 0x181285cb0: imul r8, r10
    r8 = t78;

    // 0x181285cb4: xor r8, rsi
    r8 = t79;

    // 0x181285cc1: mov rbx, r13
    rbx = v7011;

    // 0x181285cc4: xor rbx, r10
    rbx = t80;

    // 0x181285cc7: imul rbx, r10
    rbx = t81;

    // 0x181285ccb: mov rcx, rbx
    rcx = v7208;

    // 0x181285cce: shr rcx, 0x3c
    rcx = t82;

    // 0x181285cd2: mov r14, rbx
    r14 = v7208;

    // 0x181285cd5: shr r14, 0x20
    r14 = t83;

    // 0x181285cd9: shr r14, cl
    r14 = t84;

    // 0x181285ce6: xor rcx, r8
    rcx = t85;

    // 0x181285ce9: or rcx, rdi
    rcx = t86;

    // 0x181285cec: xor r14, rbx
    r14 = t87;

    // 0x181285cef: imul r14, r10
    r14 = t88;

    // 0x181285cf3: xor r14, rsi
    r14 = t89;

    // 0x181285d00: xor rsi, r14
    rsi = t90;

    // 0x181285d07: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5384;

    // 0x181285d18: add rdi, r9
    rdi = v6605;

    // 0x181285d39: or rsi, rcx
    rsi = t91;

    // 0x181285d46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4997;

    // 0x181285d58: mov r10, qword ptr [rbp - 0x30]
    r10 = v5061;

    // 0x181285d71: mov r10, qword ptr [rbp - 0x80]
    r10 = v5121;

    // 0x181285d8a: mov r10, qword ptr [rbp - 0x78]
    r10 = v5181;

    // 0x181285da0: mov r10, qword ptr [rbp - 0x70]
    r10 = v5243;

    // 0x181285daf: sete r13b
    r13 = t92;

    // 0x181285db3: mov esi, r13d
    rsi = t93;

    // 0x181285dc4: xor r11, r10
    r11 = t94;

    // 0x181285dc7: imul r11, r10
    r11 = t95;

    // 0x181285dcb: mov rcx, r11
    rcx = v7441;

    // 0x181285dce: shr rcx, 0x3c
    rcx = t96;

    // 0x181285dd2: mov r13, r11
    r13 = v7441;

    // 0x181285dd5: shr r13, 0x20
    r13 = t97;

    // 0x181285dd9: shr r13, cl
    r13 = t98;

    // 0x181285ddc: xor r13, r11
    r13 = t99;

    // 0x181285ddf: imul r13, r10
    r13 = t100;

    // 0x181285de3: xor r13, qword ptr [rbp - 0x68]
    r13 = t101;

    // 0x181285deb: mov rax, r13
    rax = v7481;

    // 0x181285dee: sub rax, r9
    rax = t102;

    // 0x181285df1: sub rax, r15
    rax = v7501;

    // 0x181285df4: sub rax, rdx
    rax = v7509;

    // 0x181285df7: sub rax, r8
    rax = v7517;

    // 0x181285e04: add rcx, rax
    rcx = t103;

    // 0x181285e0e: add rdi, r8
    rdi = v7543;

    // 0x181285e1e: mov r12, qword ptr [rbp - 0x90]
    r12 = v5860;

    // 0x181285e25: or r12d, esi
    r12 = t104;

    // 0x181285e2f: add rax, rcx
    rax = v7561;

    // 0x181285e46: mov r9, qword ptr [rbp - 0x58]
    r9 = v3359;

    // 0x181285e4a: mov r8, rbx
    r8 = v7350;

    // 0x181285e4d: sub r9, rbx
    r9 = v7636;

    // 0x181285e50: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6792;

    // 0x181285e57: mov rax, rdi
    rax = v7648;

    // 0x181285e5a: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7315;

    // 0x181285e61: or rax, rbx
    rax = v7652;

    // 0x181285e64: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6944;

    // 0x181285e6b: or rax, rsi
    rax = v7661;

    // 0x181285e6e: mov r11, rax
    r11 = v7663;

    // 0x181285e82: or rax, r11
    rax = v7670;

    // 0x181285e85: mov rcx, rax
    rcx = v7705;

    // 0x181285e88: mov r14, rax
    r14 = v7705;

    // 0x181285e92: or rcx, r12
    rcx = v7579;

    // 0x181285e99: mov rax, r9
    rax = v7640;

    // 0x181285ea0: add rax, r8
    rax = v7638;

    // 0x181285ea7: mov rax, qword ptr [rbp - 0x38]
    rax = v3300;

    // 0x181285eb5: add rax, rcx
    rax = t105;

    // 0x181285eb8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6221;

    // 0x181285ebc: or rcx, qword ptr [rbp - 0x50]
    rcx = v7782;

    // 0x181285ec4: mov r8, rdi
    r8 = v7648;

    // 0x181285ec7: or r8, rsi
    r8 = v7661;

    // 0x181285ece: or r8, qword ptr [rbp - 0x60]
    r8 = v3177;

    // 0x181285ed2: or r8, rcx
    r8 = v7822;

    // 0x181285ed5: mov r13, r8
    r13 = v7829;

    // 0x181285ed8: imul r13, rax
    r13 = v7774;

    // 0x181285edc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3782;

    // 0x181285ee3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3411;

    // 0x181285ee7: add rcx, r9
    rcx = t106;

    // 0x181285eea: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4055;

    // 0x181285eee: sub rcx, rdi
    rcx = t107;

    // 0x181285ef1: sub rcx, r13
    rcx = t108;

    // 0x181285ef4: sub rax, r13
    rax = t109;

    // 0x181285ef7: add r13, qword ptr [rbp - 0x180]
    r13 = t110;

    // 0x181285f02: sub rax, rcx
    rax = v7872;

    // 0x181285f05: add r13, rcx
    r13 = v7880;

    // 0x181285f0c: add r13, rax
    r13 = v7900;

    // 0x181285f0f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3385;

    // 0x181285f16: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3954;

    // 0x181285f1d: sub rcx, rdx
    rcx = t111;

    // 0x181285f2a: add rax, rcx
    rax = t112;

    // 0x181285f37: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6202;

    // 0x181285f41: add rcx, qword ptr [rbp - 0xa8]
    rcx = t113;

    // 0x181285f4f: sub rcx, rdx
    rcx = t114;

    // 0x181285f52: mov r11, r8
    r11 = v7829;

    // 0x181285f55: imul r11, rax
    r11 = v7934;

    // 0x181285f59: sub rcx, r11
    rcx = t115;

    // 0x181285f66: add rdx, rcx
    rdx = t116;

    // 0x181285f69: sub rax, r11
    rax = t117;

    // 0x181285f6c: add r11, qword ptr [rbp - 0x188]
    r11 = t118;

    // 0x181285f77: sub rax, rdx
    rax = v8004;

    // 0x181285f7a: add r11, rdx
    r11 = v8012;

    // 0x181285f81: add r11, rax
    r11 = v8032;

    // 0x181285f84: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3327;

    // 0x181285f95: add rax, rcx
    rax = t119;

    // 0x181285f98: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4177;

    // 0x181285fa2: imul r8, rax
    r8 = v8056;

    // 0x181285fa6: add rcx, qword ptr [rbp - 0x100]
    rcx = t120;

    // 0x181285fad: sub rcx, r8
    rcx = t121;

    // 0x181285fb0: sub rax, r8
    rax = t122;

    // 0x181285fb3: add r8, qword ptr [rbp - 0x168]
    r8 = t123;

    // 0x181285fbe: sub rax, rcx
    rax = v8094;

    // 0x181285fc1: add r8, rcx
    r8 = v8102;

    // 0x181285fc8: add r8, rax
    r8 = v8122;

    // 0x181285fd8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3398;

    // 0x181285fdf: sub rax, rdx
    rax = t124;

    // 0x181285fec: add r15, rax
    r15 = t125;

    // 0x181285fef: mov rax, r9
    rax = v7844;

    // 0x181285ff2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7407;

    // 0x181285ff9: sub rax, rcx
    rax = v8171;

    // 0x181286000: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3515;

    // 0x181286007: sub rdi, rcx
    rdi = v8187;

    // 0x18128600a: add rcx, rax
    rcx = v8183;

    // 0x18128600d: sub rdi, rax
    rdi = v8189;

    // 0x18128601b: add rdi, rcx
    rdi = v8197;

    // 0x181286022: add r15, rdx
    r15 = v8151;

    // 0x181286025: mov eax, r9d
    rax = t126;

    // 0x181286028: and eax, 0x591ec70
    rax = t127;

    // 0x18128602d: add eax, eax
    rax = t128;

    // 0x181286034: lea ebx, [r9 + rsi]
    rbx = t129;

    // 0x18128603d: and ebx, ecx
    rbx = t130;

    // 0x18128603f: neg eax
    rax = t131;

    // 0x181286041: lea r14d, [r9 + rax]
    r14 = t132;

    // 0x181286045: add r14d, 0x2591ec70
    r14 = t133;

    // 0x18128604c: and r14d, ecx
    r14 = t134;

    // 0x181286055: mov rcx, r9
    rcx = v7844;

    // 0x181286058: shr rcx, 0x1e
    rcx = t135;

    // 0x18128605c: mov rax, r9
    rax = v7844;

    // 0x18128605f: shr rax, 0x1d
    rax = t136;

    // 0x181286063: and eax, 0x2de89c41
    rax = t137;

    // 0x18128606c: setb dl
    rdx = t138;

    // 0x181286074: seta sil
    rsi = t139;

    // 0x181286078: add ecx, edx
    rcx = t140;

    // 0x181286080: add r10d, ecx
    r10 = t141;

    // 0x181286083: mov ebx, r10d
    rbx = t141;

    // 0x181286086: and ebx, r12d
    rbx = t142;

    // 0x181286089: sub r10d, eax
    r10 = t143;

    // 0x18128608c: sub r10d, esi
    r10 = t144;

    // 0x18128608f: and r12d, r10d
    r12 = t145;

    // 0x181286092: shl r10, 0x1e
    r10 = t146;

    // 0x181286096: or r14, r10
    r14 = t147;

    // 0x181286099: mov r10, r9
    r10 = v7844;

    // 0x18128609c: shr r10, 0x3c
    r10 = t148;

    // 0x1812860a0: shr r9, 0x3b
    r9 = t149;

    // 0x1812860a4: and r9b, 0xd
    r9 = t150;

    // 0x1812860ae: sete cl
    rcx = t151;

    // 0x1812860b1: and dl, cl
    rdx = t152;

    // 0x1812860ba: setb cl
    rcx = t153;

    // 0x1812860bd: or cl, dl
    rcx = t154;

    // 0x1812860bf: add eax, esi
    rax = t155;

    // 0x1812860c1: neg eax
    rax = t156;

    // 0x1812860c8: sete al
    rax = t157;

    // 0x1812860cb: and sil, al
    rsi = t158;

    // 0x1812860db: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5922;

    // 0x1812860f1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6173;

    // 0x1812860fe: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v2673;

    // 0x181286105: mov rax, qword ptr [rbp - 0x40]
    rax = v7590;

    // 0x18128610c: mov rax, qword ptr [rbp - 0x58]
    rax = v7751;

    // 0x18128612a: seta dl
    rdx = t159;

    // 0x181286134: or dl, sil
    rdx = t160;

    // 0x181286137: add dl, r9b
    rdx = t161;

    // 0x18128613a: add cl, r10b
    rcx = t162;

    // 0x181286147: and rax, r14
    rax = t163;

    // 0x18128614a: sub cl, dl
    rcx = t164;

    // 0x18128614c: add cl, 6
    rcx = t165;

    // 0x18128614f: movzx ecx, cl
    rcx = t166;

    // 0x181286152: shl rcx, 0x3c
    rcx = t167;

    // 0x181286156: or rax, rcx
    rax = t168;

    // 0x181286159: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3424;

    // 0x181286160: sub rdx, rax
    rdx = t169;

    // 0x181286163: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7663;

    // 0x181286167: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3177;

    // 0x18128616b: or rcx, rsi
    rcx = v8734;

    // 0x18128616e: mov r14, qword ptr [rbp - 0x90]
    r14 = v7579;

    // 0x181286175: or rcx, r14
    rcx = v8736;

    // 0x181286178: mov r8, qword ptr [rbp - 0x18]
    r8 = v7784;

    // 0x18128617f: imul rcx, rdx
    rcx = v8724;

    // 0x181286183: add rcx, rax
    rcx = t170;

    // 0x18128618d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3437;

    // 0x181286194: sub rdx, rax
    rdx = t171;

    // 0x181286197: mov rcx, rdx
    rcx = v8786;

    // 0x18128619a: imul rcx, rsi
    rcx = v8794;

    // 0x18128619e: add rax, rcx
    rax = t172;

    // 0x1812861a1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4894;

    // 0x1812861a8: sub rsi, rax
    rsi = t173;

    // 0x1812861ab: imul rsi, r8
    rsi = v8810;

    // 0x1812861af: add rcx, rsi
    rcx = t174;

    // 0x1812861b2: sub rdx, rcx
    rdx = t175;

    // 0x1812861ba: add rdx, rax
    rdx = v8800;

    // 0x1812861bd: mov rax, qword ptr [rbp - 0x88]
    rax = v7953;

    // 0x1812861c4: sub rax, rdx
    rax = t176;

    // 0x1812861c7: sub rax, rsi
    rax = t177;

    // 0x1812861ca: mov rcx, rax
    rcx = v8860;

    // 0x1812861d7: add rax, rcx
    rax = t178;

    // 0x1812861da: mov rcx, r12
    rcx = v8548;

    // 0x1812861dd: sub rcx, rdx
    rcx = t179;

    // 0x1812861e0: sub rcx, rsi
    rcx = t180;

    // 0x1812861e3: add rdx, rsi
    rdx = t181;

    // 0x1812861e6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7315;

    // 0x1812861f1: sub rcx, rax
    rcx = v8890;

    // 0x1812861f4: add rdx, rax
    rdx = v8898;

    // 0x1812861fb: add rdx, rcx
    rdx = v8920;

    // 0x181286205: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3450;

    // 0x18128620c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7373;

    // 0x181286213: sub rax, rcx
    rax = v8951;

    // 0x18128621b: add rax, rcx
    rax = v8953;

    // 0x181286225: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3463;

    // 0x18128622c: mov rax, qword ptr [rbp - 0x130]
    rax = v7356;

    // 0x181286233: sub rdx, rax
    rdx = v8986;

    // 0x181286236: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7705;

    // 0x181286241: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3398;

    // 0x181286248: sub rcx, rax
    rcx = v9004;

    // 0x18128624b: add rax, rdx
    rax = v9000;

    // 0x18128624e: sub rcx, rdx
    rcx = v9006;

    // 0x181286255: add rcx, rax
    rcx = v9014;

    // 0x181286269: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3476;

    // 0x181286270: imul rcx, rax
    rcx = t182;

    // 0x181286274: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7390;

    // 0x181286278: sub rax, rdx
    rax = v9055;

    // 0x18128627f: sub rcx, rdx
    rcx = v9057;

    // 0x181286282: add rdx, rax
    rdx = v9071;

    // 0x181286285: sub rcx, rax
    rcx = v9075;

    // 0x18128628c: add rcx, rdx
    rcx = v9083;

    // 0x181286299: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v3489;

    // 0x1812862a0: sub r10, rsi
    r10 = v9115;

    // 0x1812862a8: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3502;

    // 0x1812862af: sbb r9, rdi
    r9 = v9127;

    // 0x1812862b2: mov eax, dword ptr [rbp - 0xb4]
    rax = t183;

    // 0x1812862b8: and al, byte ptr [rbp - 0xb8]
    rax = t184;

    // 0x1812862be: mov r15d, dword ptr [rbp - 0x70]
    r15 = t185;

    // 0x1812862c2: or r15b, al
    r15 = t186;

    // 0x1812862c8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5384;

    // 0x1812862d2: movzx eax, r15b
    rax = t187;

    // 0x1812862e2: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6944;

    // 0x181286305: or rax, rdx
    rax = v9236;

    // 0x18128630f: add rdx, r9
    rdx = v9245;

    // 0x181286312: add rax, rsi
    rax = v9113;

    // 0x181286380: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x181286387: sub rdx, rcx
    rdx = v9441;

    // 0x18128638a: mov rax, rdx
    rax = v9443;

    // 0x18128638d: mov rsi, rdx
    rsi = v9443;

    // 0x181286390: mov r15, qword ptr [rbp - 0x60]
    r15 = v3177;

    // 0x181286398: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3515;

    // 0x18128639f: mov edx, edi
    rdx = t188;

    // 0x1812863a1: sub rdx, rcx
    rdx = v9464;

    // 0x1812863a4: add rcx, rax
    rcx = v9457;

    // 0x1812863a7: sub rdx, rax
    rdx = v9466;

    // 0x1812863aa: sub rsi, rax
    rsi = v9453;

    // 0x1812863ad: imul rdx, r8
    rdx = v9482;

    // 0x1812863b1: add rcx, rdx
    rcx = v9498;

    // 0x1812863b4: mov rax, rsi
    rax = v9490;

    // 0x1812863b7: sub rax, rdx
    rax = t189;

    // 0x1812863ba: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7663;

    // 0x1812863be: or rdx, r14
    rdx = v8743;

    // 0x1812863c5: add rax, rcx
    rax = v9502;

    // 0x1812863d9: mov r9, qword ptr [rbp - 0x190]
    r9 = v5308;

    // 0x1812863e4: add r9, qword ptr [rbp - 0x198]
    r9 = v5293;

    // 0x1812863eb: mov rcx, rdi
    rcx = v9461;

    // 0x1812863f1: mov cl, dl
    rcx = t190;

    // 0x1812863fd: imul rdx, rcx
    rdx = t191;

    // 0x181286404: mov rcx, rdi
    rcx = v9461;

    // 0x181286407: imul rax, rdi
    rax = t192;

    // 0x18128640b: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v5329;

    // 0x181286412: add rax, rsi
    rax = v9589;

    // 0x181286415: add rcx, rsi
    rcx = v9587;

    // 0x181286418: add rdx, rsi
    rdx = v9576;

    // 0x18128641b: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v5348;

    // 0x181286426: add r9, rsi
    r9 = v9621;

    // 0x181286429: sub rax, rsi
    rax = v9595;

    // 0x18128642c: sub rcx, rsi
    rcx = v9603;

    // 0x18128642f: sub rdx, rsi
    rdx = v9611;

    // 0x181286432: mov r11, qword ptr [rbp - 0x38]
    r11 = v7804;

    // 0x18128643a: add r9, rax
    r9 = v9659;

    // 0x18128643d: sub rcx, rax
    rcx = v9641;

    // 0x181286440: sub rdx, rax
    rdx = v9649;

    // 0x181286447: add r9, rcx
    r9 = v9687;

    // 0x18128644a: sub rdx, rcx
    rdx = v9679;

    // 0x181286451: add rdx, r9
    rdx = v9691;

    // 0x18128645b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3346;

    // 0x181286462: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6089;

    // 0x18128646d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8548;

    // 0x181286481: imul rax, r8
    rax = v9748;

    // 0x18128649d: mov r9, qword ptr [rbp - 0x148]
    r9 = v6973;

    // 0x1812864a7: mov rdi, rsi
    rdi = v9760;

    // 0x1812864aa: sub r9, rdx
    r9 = v9784;

    // 0x1812864be: mov r9, qword ptr [rbp - 0x80]
    r9 = v7481;

    // 0x1812864c2: sub r9, rdi
    r9 = t193;

    // 0x1812864c5: sub r9, rdx
    r9 = v9818;

    // 0x1812864c8: sub r9, rsi
    r9 = v9826;

    // 0x1812864d5: add rdi, r9
    rdi = t194;

    // 0x1812864db: add rax, rdx
    rax = v9852;

    // 0x1812864de: add rax, rsi
    rax = v9860;

    // 0x1812864f2: add rcx, rdi
    rcx = v9886;

    // 0x181286537: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v3372;

    // 0x18128653e: mov rdx, r10
    rdx = v9730;

    // 0x181286551: add rcx, rax
    rcx = v9967;

    // 0x18128656c: imul rdi, r15
    rdi = v9996;

    // 0x18128657d: imul rcx, r8
    rcx = v10010;

    // 0x18128658b: imul r15, rdx
    r15 = v10022;

    // 0x181286599: sub rdi, rdx
    rdi = v10028;

    // 0x1812865ad: sub rdi, rsi
    rdi = v10048;

    // 0x1812865b0: mov r8, rdi
    r8 = v10070;

    // 0x1812865ca: add r15, rdx
    r15 = v10102;

    // 0x1812865cd: add r15, rsi
    r15 = v10110;

    // 0x1812865d0: add r15, rdi
    r15 = v10118;

    // 0x1812865e4: mov r12, rbx
    r12 = v8571;

    // 0x1812865ee: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9920;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9975;

    // 0x180390c4e: mov rsp, r12
    rsp = v10152;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;

    // 0x180390c85: mov r12, rsp
    r12 = v10971;

    // 0x181472af7: mov rbp, rsp
    rbp = v11089;

    // 0x181472b01: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v11050;

    // 0x181472b1d: mov rcx, rax
    rcx = v11122;

    // 0x181472b20: mov r10, rax
    r10 = v11122;

    // 0x181472b94: mov rdi, r8
    rdi = v11198;

    // 0x181472b97: xor rdi, rsi
    rdi = v11234;

    // 0x181472b9e: mov rcx, rdi
    rcx = v11245;

    // 0x181472ba5: mov r11, rdi
    r11 = v11245;

    // 0x181472bb2: imul rax, rbx
    rax = v11138;

    // 0x181472bca: mov rdi, r8
    rdi = v11198;

    // 0x181472bcd: xor rdi, rsi
    rdi = v11299;

    // 0x181472bd4: mov rcx, rdi
    rcx = v11310;

    // 0x181472bdb: mov rdx, rdi
    rdx = v11310;

    // 0x181472bf9: mov rdi, r8
    rdi = v11198;

    // 0x181472bfc: mov r14, r8
    r14 = v11198;

    // 0x181472c03: xor rdi, rsi
    rdi = v11357;

    // 0x181472c0a: mov rcx, rdi
    rcx = v11381;

    // 0x181472c11: mov r8, rdi
    r8 = v11381;

    // 0x181472c71: mov rdi, r14
    rdi = v11361;

    // 0x181472c74: xor rdi, rsi
    rdi = v11495;

    // 0x181472c7b: mov rcx, rdi
    rcx = v11506;

    // 0x181472c82: mov r8, rdi
    r8 = v11506;

    // 0x181472cad: mov rsi, rcx
    rsi = v11567;

    // 0x181472cc4: mov rdx, r10
    rdx = v11126;

    // 0x181472cd7: imul rdi, rbx
    rdi = v11608;

    // 0x181472ceb: mov rdx, r10
    rdx = v11126;

    // 0x181472cfe: imul r8, rbx
    r8 = v11649;

    // 0x181472d16: mov rdx, r10
    rdx = v11126;

    // 0x181472d29: imul r8, rbx
    r8 = v11701;

    // 0x181472d41: mov rdx, r10
    rdx = v11126;

    // 0x181472d54: imul r8, rbx
    r8 = v11753;

    // 0x181472d6c: mov rdx, r10
    rdx = v11126;

    // 0x181472d99: imul r8, rbx
    r8 = v11805;

    // 0x181472dce: mov rcx, r10
    rcx = v11126;

    // 0x181472dd1: sub rcx, r8
    rcx = v11904;

    // 0x181472dd4: imul rcx, rbx
    rcx = v11906;

    // 0x181472de9: mov r11, r8
    r11 = v11902;

    // 0x181472dfa: mov rdx, r8
    rdx = v11902;

    // 0x181472dfd: mov r13, r8
    r13 = v11902;

    // 0x181472e0e: mov r11, rdx
    r11 = v11975;

    // 0x181472e19: mov rdx, qword ptr [r12]
    rdx = v11003;

    // 0x181472e24: mov rdx, qword ptr [r12 + 0x38]
    rdx = v7912;

    // 0x181472e30: mov rdx, qword ptr [r12 + 0x78]
    rdx = v8044;

    // 0x181472e3c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v8134;

    // 0x181472e57: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v8240;

    // 0x181472e75: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v8765;

    // 0x181472e84: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8932;

    // 0x181472ea2: mov rdx, qword ptr [r12 + 0x170]
    rdx = t202;

    // 0x181472ecf: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v11022;

    // 0x181472efd: or r8, rcx
    r8 = v11953;

    // 0x181472f07: mov rax, r10
    rax = v11126;

    // 0x181472f0a: mov r14, r10
    r14 = v11126;

    // 0x181472f10: imul rax, rbx
    rax = v12237;

    // 0x181472f14: mov r15, rbx
    r15 = v11267;

    // 0x181472f57: or rsi, rax
    rsi = v12299;

    // 0x181472f5a: mov rdi, rsi
    rdi = v12335;

    // 0x181472f6d: mov r10, rcx
    r10 = v12326;

    // 0x181472f70: mov r9, rdx
    r9 = v12206;

    // 0x181472f7c: mov rbx, r8
    rbx = v12357;

    // 0x181472f8c: mov rcx, r14
    rcx = v12235;

    // 0x181472f92: imul rcx, r15
    rcx = v12414;

    // 0x181472fa5: mov r14, r10
    r14 = v12366;

    // 0x18147305f: mov rax, qword ptr [rbp - 0x178]
    rax = v12206;

    // 0x18147306d: mov rax, qword ptr [rbp - 0xc0]
    rax = v12366;

    // 0x18147307a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12357;

    // 0x18147311f: mov rax, qword ptr [rbp - 0x78]
    rax = v12756;

    // 0x181473129: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11902;

    // 0x181473142: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11975;

    // 0x181473153: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11661;

    // 0x18147315f: or rsi, rax
    rsi = v13112;

    // 0x181473162: mov rdi, rsi
    rdi = v13150;

    // 0x181473182: mov rdx, rcx
    rdx = v13179;

    // 0x1814731ac: mov rax, rcx
    rax = v13221;

    // 0x1814731c1: add rdx, rax
    rdx = v13243;

    // 0x1814731c4: mov rcx, r8
    rcx = v13141;

    // 0x1814731d1: mov r11, r8
    r11 = v13141;

    // 0x1814731e6: imul rcx, qword ptr [rbp - 8]
    rcx = v13296;

    // 0x1814731f5: mov rbx, rdx
    rbx = v13253;

    // 0x1814732bb: mov rax, qword ptr [rbp - 0xa0]
    rax = v13253;

    // 0x1814732c2: mov rdi, rax
    rdi = v13660;

    // 0x181473308: mov rdi, rax
    rdi = v13783;

    // 0x181473364: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11713;

    // 0x18147337f: mov rax, qword ptr [rbp - 0x70]
    rax = v13622;

    // 0x18147338e: mov rax, qword ptr [rbp - 0x10]
    rax = v11902;

    // 0x1814733a7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11975;

    // 0x1814733b8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11765;

    // 0x1814733c3: or rdx, rax
    rdx = v14021;

    // 0x1814733c6: mov rsi, rdx
    rsi = v14059;

    // 0x1814733d0: mov rax, rcx
    rax = v14050;

    // 0x1814733dc: mov rbx, r8
    rbx = v13949;

    // 0x1814733e3: mov rdi, rax
    rdi = v14079;

    // 0x1814733f8: imul rdx, qword ptr [rbp - 8]
    rdx = v14133;

    // 0x1814734b6: mov r11, qword ptr [rbp - 0x38]
    r11 = v14111;

    // 0x1814734c0: mov r11, qword ptr [rbp - 0x18]
    r11 = v13949;

    // 0x181473566: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11842;

    // 0x18147357c: mov rax, qword ptr [rbp - 0x68]
    rax = v14458;

    // 0x18147358b: mov rax, qword ptr [rbp - 0x10]
    rax = v11902;

    // 0x1814735a4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11975;

    // 0x1814735af: or rcx, rax
    rcx = v14841;

    // 0x1814735b2: mov rdi, rcx
    rdi = v14873;

    // 0x1814735bc: mov rax, qword ptr [rbp - 0x168]
    rax = v11461;

    // 0x1814735c7: mov rcx, rax
    rcx = v14895;

    // 0x181473608: add rax, rdx
    rax = v14957;

    // 0x181473614: mov r11, rax
    r11 = v14967;

    // 0x18147362e: imul rax, qword ptr [rbp - 8]
    rax = v15019;

    // 0x18147370e: mov rax, qword ptr [rbp - 0x90]
    rax = v14967;

    // 0x181473715: mov rdi, rax
    rdi = v15411;

    // 0x18147374e: mov r9, rax
    r9 = v15516;

    // 0x1814737c3: mov rax, qword ptr [rbp - 0x60]
    rax = v15373;

    // 0x1814737dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11902;

    // 0x1814737f6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11975;

    // 0x181473801: or rcx, rax
    rcx = v15781;

    // 0x181473812: imul rax, qword ptr [rbp - 8]
    rax = v15833;

    // 0x181473828: mov r8, qword ptr [rbp - 0x50]
    r8 = v11111;

    // 0x181473839: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11198;

    // 0x18147383d: xor rdi, rdx
    rdi = v15867;

    // 0x181473844: mov rcx, rdi
    rcx = v15878;

    // 0x18147384b: mov rsi, rdi
    rsi = v15878;

    // 0x181473852: shr rsi, cl
    rsi = v15893;

    // 0x1814738b0: mov r15, r8
    r15 = v15858;

    // 0x1814738c0: mov r14, qword ptr [rbp - 0xd8]
    r14 = v12117;

    // 0x1814738c7: mov r8, r14
    r8 = v16008;

    // 0x1814738ca: xor r8, rdi
    r8 = t203;

    // 0x1814738cd: imul r8, rdi
    r8 = t204;

    // 0x1814738d1: mov rcx, r8
    rcx = v16019;

    // 0x1814738d4: shr rcx, 0x3c
    rcx = t205;

    // 0x1814738d8: mov rsi, r8
    rsi = v16019;

    // 0x1814738db: shr rsi, 0x20
    rsi = t206;

    // 0x1814738df: shr rsi, cl
    rsi = t207;

    // 0x1814738ec: mov r10, r14
    r10 = v16008;

    // 0x1814738ef: xor r10, r9
    r10 = t208;

    // 0x1814738f2: imul r10, r9
    r10 = t209;

    // 0x1814738f6: mov rcx, r10
    rcx = v16059;

    // 0x1814738f9: shr rcx, 0x3c
    rcx = t210;

    // 0x1814738fd: mov r11, r10
    r11 = v16059;

    // 0x181473900: shr r11, 0x20
    r11 = t211;

    // 0x181473904: shr r11, cl
    r11 = t212;

    // 0x181473907: xor rsi, r8
    rsi = t213;

    // 0x18147390a: imul rsi, rdi
    rsi = t214;

    // 0x18147390e: xor r11, r10
    r11 = t215;

    // 0x181473911: imul r11, r9
    r11 = t216;

    // 0x181473915: xor r11, rsi
    r11 = t217;

    // 0x181473922: xor rcx, r11
    rcx = t218;

    // 0x181473925: mov r10, rcx
    r10 = v16119;

    // 0x181473939: mov r8, r14
    r8 = v16008;

    // 0x18147393c: xor r8, rdi
    r8 = t219;

    // 0x18147393f: imul r8, rdi
    r8 = t220;

    // 0x181473943: mov rcx, r8
    rcx = v16150;

    // 0x181473946: shr rcx, 0x3c
    rcx = t221;

    // 0x18147394a: mov r9, r8
    r9 = v16150;

    // 0x18147394d: shr r9, 0x20
    r9 = t222;

    // 0x181473951: shr r9, cl
    r9 = t223;

    // 0x181473954: xor r9, r8
    r9 = t224;

    // 0x181473957: imul r9, rdi
    r9 = t225;

    // 0x18147395b: xor r9, rsi
    r9 = t226;

    // 0x181473968: xor rcx, r9
    rcx = t227;

    // 0x18147396b: mov r11, rcx
    r11 = v16199;

    // 0x18147397f: mov r8, r14
    r8 = v16008;

    // 0x181473982: xor r8, rdi
    r8 = t228;

    // 0x181473985: imul r8, rdi
    r8 = t229;

    // 0x181473989: mov rcx, r8
    rcx = v16230;

    // 0x18147398c: shr rcx, 0x3c
    rcx = t230;

    // 0x181473990: mov r9, r8
    r9 = v16230;

    // 0x181473993: shr r9, 0x20
    r9 = t231;

    // 0x181473997: shr r9, cl
    r9 = t232;

    // 0x18147399a: xor r9, r8
    r9 = t233;

    // 0x18147399d: imul r9, rdi
    r9 = t234;

    // 0x1814739a1: xor r9, rsi
    r9 = t235;

    // 0x1814739ae: xor r8, r9
    r8 = t236;

    // 0x1814739cb: sub rdi, rax
    rdi = v16317;

    // 0x1814739ce: imul rdi, rcx
    rdi = v16319;

    // 0x1814739d2: mov rcx, r11
    rcx = v16206;

    // 0x1814739d5: or rcx, r10
    rcx = t237;

    // 0x1814739d8: or rcx, r8
    rcx = t238;

    // 0x1814739e0: sete cl
    rcx = t239;

    // 0x1814739e3: and ecx, edx
    rcx = t240;

    // 0x1814739e5: mov r11, rcx
    r11 = v16352;

    // 0x1814739f6: mov r9, r14
    r9 = v16008;

    // 0x1814739f9: xor r9, rdx
    r9 = t241;

    // 0x1814739fc: imul r9, rdx
    r9 = t242;

    // 0x181473a00: mov rcx, r9
    rcx = v16383;

    // 0x181473a03: shr rcx, 0x3c
    rcx = t243;

    // 0x181473a07: mov r8, r9
    r8 = v16383;

    // 0x181473a0a: shr r8, 0x20
    r8 = t244;

    // 0x181473a0e: shr r8, cl
    r8 = t245;

    // 0x181473a11: xor r8, r9
    r8 = t246;

    // 0x181473a14: imul r8, rdx
    r8 = t247;

    // 0x181473a18: xor r8, rsi
    r8 = t248;

    // 0x181473a1b: add rdi, rax
    rdi = v16327;

    // 0x181473a1e: sub r8, rdi
    r8 = t249;

    // 0x181473a2b: mov r10, qword ptr [rbp - 0x18]
    r10 = v13949;

    // 0x181473a2f: mov r9, r10
    r9 = v16448;

    // 0x181473a32: xor r9, rax
    r9 = v16446;

    // 0x181473a39: mov rcx, r9
    rcx = v16459;

    // 0x181473a40: mov rsi, r9
    rsi = v16459;

    // 0x181473a47: shr rsi, cl
    rsi = v16474;

    // 0x181473a54: add rdx, r8
    rdx = t250;

    // 0x181473a68: mov r9, r10
    r9 = v16448;

    // 0x181473a6b: xor r9, r8
    r9 = v16509;

    // 0x181473a72: mov rcx, r9
    rcx = v16520;

    // 0x181473a79: mov rax, r9
    rax = v16520;

    // 0x181473a8a: imul rdx, r11
    rdx = t251;

    // 0x181473ab1: mov r9, r10
    r9 = v16448;

    // 0x181473ab4: mov r14, r10
    r14 = v16448;

    // 0x181473ab7: xor r9, rsi
    r9 = v16600;

    // 0x181473abe: mov rcx, r9
    rcx = v16613;

    // 0x181473ac5: mov r11, r9
    r11 = v16613;

    // 0x181473acf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11883;

    // 0x181473ad3: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11914;

    // 0x181473aff: mov r11, r14
    r11 = v16604;

    // 0x181473b02: xor r11, rsi
    r11 = v16684;

    // 0x181473b09: mov rcx, r11
    rcx = v16695;

    // 0x181473b10: mov rbx, r11
    rbx = v16695;

    // 0x181473b44: add rdx, rdi
    rdx = t252;

    // 0x181473b64: mov r8, r10
    r8 = v16797;

    // 0x181473b67: xor r8, rdi
    r8 = v16801;

    // 0x181473b6e: mov rcx, r8
    rcx = v16812;

    // 0x181473b75: mov rbx, r8
    rbx = v16812;

    // 0x181473b89: mov r11, r10
    r11 = v16797;

    // 0x181473b8c: xor r11, r9
    r11 = v16841;

    // 0x181473b93: mov rcx, r11
    rcx = v16852;

    // 0x181473b9a: mov r14, r11
    r14 = v16852;

    // 0x181473bcc: mov r9, r10
    r9 = v16797;

    // 0x181473bcf: xor r9, rdi
    r9 = v16919;

    // 0x181473bd6: mov rcx, r9
    rcx = v16930;

    // 0x181473bdd: mov r11, r9
    r11 = v16930;

    // 0x181473c08: mov r11, r10
    r11 = v16797;

    // 0x181473c0b: xor r11, rdi
    r11 = v16986;

    // 0x181473c12: mov rcx, r11
    rcx = v16997;

    // 0x181473c19: mov r14, r11
    r14 = v16997;

    // 0x181473c50: sub rdi, rdx
    rdi = t253;

    // 0x181473c57: mov rcx, r9
    rcx = v16979;

    // 0x181473c5a: or rcx, r8
    rcx = v16912;

    // 0x181473c5d: or rcx, r11
    rcx = v17046;

    // 0x181473c78: mov r15, r10
    r15 = v16797;

    // 0x181473c7b: xor r15, r14
    r15 = v17125;

    // 0x181473c82: mov rcx, r15
    rcx = v17136;

    // 0x181473c89: mov rax, r15
    rax = v17136;

    // 0x181473c90: shr rax, cl
    rax = v17151;

    // 0x181473ca4: mov rcx, rax
    rcx = v17176;

    // 0x181473ca7: sub rcx, rdx
    rcx = t254;

    // 0x181473caa: sub rcx, rdi
    rcx = v17196;

    // 0x181473cb7: add rbx, rcx
    rbx = t255;

    // 0x181473cc4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12156;

    // 0x181473ccb: mov r14, rsi
    r14 = v17224;

    // 0x181473cce: xor r14, r12
    r14 = v17222;

    // 0x181473cd5: mov rcx, r14
    rcx = v17235;

    // 0x181473cdc: mov r15, r14
    r15 = v17235;

    // 0x181473cf3: mov r14, rsi
    r14 = v17224;

    // 0x181473cf6: xor r14, r13
    r14 = v17271;

    // 0x181473cfd: mov rcx, r14
    rcx = v17282;

    // 0x181473d04: mov rax, r14
    rax = v17282;

    // 0x181473d26: mov r12, rsi
    r12 = v17224;

    // 0x181473d29: xor r12, r14
    r12 = v17333;

    // 0x181473d30: mov rcx, r12
    rcx = v17344;

    // 0x181473d37: mov r13, r12
    r13 = v17344;

    // 0x181473d72: xor rsi, r14
    rsi = v17416;

    // 0x181473d79: mov rcx, rsi
    rcx = v17425;

    // 0x181473d80: mov r12, rsi
    r12 = v17425;

    // 0x181473da1: mov r14, qword ptr [rbp - 0x48]
    r14 = v17107;

    // 0x181473db1: mov rax, rcx
    rax = v17501;

    // 0x181473db4: lea rcx, [rdx + rdi]
    rcx = v16785;

    // 0x181473db8: add rdx, qword ptr [rbp - 0x190]
    rdx = t256;

    // 0x181473dbf: add rdx, rdi
    rdx = v17507;

    // 0x181473dc2: add rcx, rbx
    rcx = v17505;

    // 0x181473dc5: add rdx, rbx
    rdx = v17515;

    // 0x181473dce: mov rsi, rax
    rsi = v17503;

    // 0x181473ddd: sub rax, rcx
    rax = t257;

    // 0x181473de4: mov rbx, rsi
    rbx = v17543;

    // 0x181473de7: add rcx, rax
    rcx = v17523;

    // 0x181473dea: add rdx, rax
    rdx = v17531;

    // 0x181473df7: add rsi, rdx
    rsi = t258;

    // 0x181473e0b: neg rcx
    rcx = t259;

    // 0x181473e12: add rsi, rcx
    rsi = v17584;

    // 0x181473e28: mov rcx, rbx
    rcx = v17564;

    // 0x181473e32: or rcx, r12
    rcx = v17610;

    // 0x181473e35: mov rsi, rcx
    rsi = v17676;

    // 0x181473e4c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16587;

    // 0x181473e56: or r11, r8
    r11 = v16912;

    // 0x181473e5b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11212;

    // 0x181473e64: or r11, r9
    r11 = v16979;

    // 0x181473e71: or rcx, rsi
    rcx = v17769;

    // 0x181473e7e: imul rax, rcx
    rax = v17783;

    // 0x181473e8f: imul rcx, qword ptr [rbp - 0x108]
    rcx = v12026;

    // 0x181473e9e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v11567;

    // 0x181473ea5: or r15, qword ptr [rbp - 0x28]
    r15 = v16299;

    // 0x181473ea9: or r15, qword ptr [rbp - 8]
    r15 = t260;

    // 0x181473ead: or r15, rsi
    r15 = v17823;

    // 0x181473eb0: mov rdx, rsi
    rdx = v17683;

    // 0x181473eba: mov r11, r14
    r11 = v17481;

    // 0x181473ebd: or r15, r14
    r15 = v17830;

    // 0x181473ec0: mov r14, qword ptr [rbp - 0x80]
    r14 = v17055;

    // 0x181473ec4: or r15, r14
    r15 = v17852;

    // 0x181473ed1: imul rax, r15
    rax = t261;

    // 0x181473edf: add rcx, rax
    rcx = t262;

    // 0x181473ee2: imul rcx, qword ptr [rbp - 0x118]
    rcx = t263;

    // 0x181473efb: mov r9, r10
    r9 = v16797;

    // 0x181473efe: xor r9, rax
    r9 = v17899;

    // 0x181473f05: mov rcx, r9
    rcx = v17910;

    // 0x181473f0c: mov r8, r9
    r8 = v17910;

    // 0x181473f23: xor r10, r9
    r10 = v17946;

    // 0x181473f2a: mov rcx, r10
    rcx = v17955;

    // 0x181473f31: mov rsi, r10
    rsi = v17955;

    // 0x181473f75: mov r8, qword ptr [rbp - 0x120]
    r8 = v12052;

    // 0x181473f7c: sub rax, r8
    rax = t264;

    // 0x181473f83: lea rcx, [r8 + rax]
    rcx = v18034;

    // 0x181473f87: sub rsi, rcx
    rsi = t265;

    // 0x181473f94: add r9, rsi
    r9 = t266;

    // 0x181473f97: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12182;

    // 0x181473f9e: sub r8, rsi
    r8 = t267;

    // 0x181473fa1: imul r8, rdi
    r8 = v18070;

    // 0x181473fa5: add r8, rsi
    r8 = t268;

    // 0x181473fb2: imul rsi, r8
    rsi = t269;

    // 0x181473fba: mov rdi, r11
    rdi = v17850;

    // 0x181473fbd: sub rsi, rcx
    rsi = t270;

    // 0x181473fc0: sub rsi, r9
    rsi = v18102;

    // 0x181473fc3: add rax, r9
    rax = v18096;

    // 0x181473fc6: add r9, rcx
    r9 = v18048;

    // 0x181473fcd: add rax, rsi
    rax = v18134;

    // 0x181473fd0: add r9, rsi
    r9 = v18126;

    // 0x181473fda: add r9, rax
    r9 = v18146;

    // 0x181473fee: mov r11, qword ptr [rbp - 0x130]
    r11 = v12104;

    // 0x181473ff5: imul rsi, r11
    rsi = t271;

    // 0x181473ffe: mov ecx, esi
    rcx = t272;

    // 0x181474000: and ecx, ebx
    rcx = t273;

    // 0x18147400c: and r8, rsi
    r8 = t274;

    // 0x18147400f: mov rax, rsi
    rax = v18189;

    // 0x181474012: shr rsi, 0x26
    rsi = t275;

    // 0x181474016: and esi, ebx
    rsi = t276;

    // 0x181474018: shr rax, 0x23
    rax = t277;

    // 0x18147401c: mov r9d, eax
    r9 = t278;

    // 0x18147401f: and r9d, 7
    r9 = t279;

    // 0x181474023: lea esi, [r9 + rsi*8]
    rsi = t280;

    // 0x181474027: and eax, 0x3c00000
    rax = t281;

    // 0x18147402c: or eax, esi
    rax = t282;

    // 0x18147402e: shl ecx, 3
    rcx = t283;

    // 0x181474031: lea rsi, [rcx + r8*8]
    rsi = t284;

    // 0x181474038: adc eax, 0
    rax = t285;

    // 0x18147403b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v12215;

    // 0x181474042: mov r8, qword ptr [rbp - 0x140]
    r8 = v12245;

    // 0x181474053: shl rax, 0x26
    rax = t286;

    // 0x181474057: or rax, rsi
    rax = t287;

    // 0x181474064: imul rcx, rax
    rcx = t288;

    // 0x181474068: mov rax, qword ptr [rbp - 0x40]
    rax = v12065;

    // 0x18147406c: sub rcx, rax
    rcx = v18325;

    // 0x181474073: mov r12, r14
    r12 = v17859;

    // 0x181474084: sub rsi, rcx
    rsi = v18347;

    // 0x18147408b: add rsi, rcx
    rsi = v18339;

    // 0x18147408e: add rax, rsi
    rax = v18363;

    // 0x181474098: add rsi, rax
    rsi = v18371;

    // 0x1814740a2: mov rax, qword ptr [rbp - 0x1a8]
    rax = v16279;

    // 0x1814740a9: or rax, qword ptr [rbp - 0x1b0]
    rax = t289;

    // 0x1814740b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11111;

    // 0x1814740b6: mov r13, qword ptr [rbp - 0x150]
    r13 = v12078;

    // 0x1814740bd: sub r13, qword ptr [rbp - 0x170]
    r13 = v18423;

    // 0x1814740c7: or rax, qword ptr [rbp - 0xd0]
    rax = t290;

    // 0x1814740ce: setne dl
    rdx = t291;

    // 0x1814740d1: mov r14, qword ptr [rbp - 8]
    r14 = v16352;

    // 0x1814740d5: or r14, qword ptr [rbp - 0x28]
    r14 = t292;

    // 0x18147410a: mov rbx, r11
    rbx = v18187;

    // 0x18147410d: imul r8, r11
    r8 = t293;

    // 0x181474111: add r9, r8
    r9 = t294;

    // 0x18147411e: add r8, r9
    r8 = t295;

    // 0x181474121: or r14, qword ptr [rbp - 0xb8]
    r14 = v18451;

    // 0x181474128: mov r11, r14
    r11 = v18512;

    // 0x18147412b: imul r11, rbx
    r11 = t296;

    // 0x181474139: mov r9, r11
    r9 = v18521;

    // 0x18147413c: imul r11, r10
    r11 = t297;

    // 0x181474143: imul r10, rbx
    r10 = t298;

    // 0x181474151: imul rsi, rbx
    rsi = t299;

    // 0x181474155: add rsi, r11
    rsi = t300;

    // 0x18147415c: sub r11, rsi
    r11 = v18529;

    // 0x18147415f: add r8, r11
    r8 = t301;

    // 0x181474162: imul rbx, rdi
    rbx = t302;

    // 0x181474166: add rbx, r11
    rbx = t303;

    // 0x181474169: or dl, byte ptr [rbp - 0x30]
    rdx = t291;

    // 0x18147416c: and dl, cl
    rdx = t304;

    // 0x18147416e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v17107;

    // 0x181474176: sub rbx, r8
    rbx = v18582;

    // 0x181474179: mov rdi, qword ptr [rbp - 0x198]
    rdi = v17683;

    // 0x181474184: or rdi, rcx
    rdi = v18604;

    // 0x181474187: movzx eax, dl
    rax = t305;

    // 0x18147418a: or rax, rdi
    rax = v18633;

    // 0x18147418d: or rax, r12
    rax = v18635;

    // 0x181474190: imul rax, r13
    rax = t306;

    // 0x1814741a2: mov r11, qword ptr [rbp - 0x158]
    r11 = v12091;

    // 0x1814741c5: add r11, rcx
    r11 = v18678;

    // 0x1814741d2: add rcx, rax
    rcx = v18688;

    // 0x1814741d5: imul r11, r15
    r11 = t307;

    // 0x1814741d9: add rcx, r11
    rcx = t308;

    // 0x1814741ea: imul r9, rax
    r9 = t309;

    // 0x1814741ee: add r9, r10
    r9 = t310;

    // 0x1814741f1: add rsi, r9
    rsi = v18727;

    // 0x1814741f4: add rsi, r8
    rsi = v18735;

    // 0x1814741f7: add rsi, rbx
    rsi = v18743;

    // 0x18147420c: mov rsi, qword ptr [rbp - 0x160]
    rsi = v12130;

    // 0x181474223: or rdi, qword ptr [rbp - 0xa8]
    rdi = v11212;

    // 0x18147422a: or rdi, qword ptr [rbp - 0x20]
    rdi = v18799;

    // 0x18147422e: imul rdi, rcx
    rdi = v18791;

    // 0x181474253: imul rax, r15
    rax = t311;

    // 0x181474261: add rcx, rax
    rcx = t312;

    // 0x18147427e: mov rdi, qword ptr [rbp - 0x188]
    rdi = v12143;

    // 0x181474285: imul rcx, rdi
    rcx = t313;

    // 0x181474289: imul r14, rdi
    r14 = t314;

    // 0x18147429b: imul rsi, r14
    rsi = t315;

    // 0x18147429f: add rsi, rcx
    rsi = t316;

    // 0x1814742a6: imul r14, rax
    r14 = t317;

    // 0x1814742aa: imul rdx, rdi
    rdx = t318;

    // 0x1814742ae: add r14, rdx
    r14 = t319;

    // 0x1814742b8: mov rax, qword ptr [rbp - 0xc0]
    rax = v12366;

    // 0x1814742bf: add rax, qword ptr [rbp - 0x178]
    rax = v12206;

    // 0x1814742c6: mov r10, qword ptr [rbp - 0x98]
    r10 = v13274;

    // 0x1814742cd: mov r14, qword ptr [rbp - 0x18]
    r14 = v13949;

    // 0x1814742d5: add rdi, rax
    rdi = v18947;

    // 0x1814742d8: mov r9, rax
    r9 = v18947;

    // 0x1814742e2: mov r13, qword ptr [rbp - 0x38]
    r13 = v14111;

    // 0x1814742e6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v14779;

    // 0x1814742ed: add rdi, r13
    rdi = v18982;

    // 0x1814742f0: add rdi, rcx
    rdi = v18984;

    // 0x1814742f3: mov rax, qword ptr [rbp - 0xb0]
    rax = v12357;

    // 0x1814742fa: add rax, rax
    rax = v19002;

    // 0x1814742fd: sub rdi, rax
    rdi = v18994;

    // 0x181474300: mov rdx, r9
    rdx = v18969;

    // 0x181474303: sub rdx, rax
    rdx = v19020;

    // 0x18147430d: mov rsi, rax
    rsi = v19004;

    // 0x181474314: add rax, rax
    rax = v19045;

    // 0x18147431b: mov rcx, rdx
    rcx = v19060;

    // 0x18147431e: sub rcx, rsi
    rcx = v19062;

    // 0x181474328: sub rcx, rax
    rcx = v19064;

    // 0x181474335: sub r13, rsi
    r13 = v18982;

    // 0x181474338: add r13, rdx
    r13 = v19060;

    // 0x18147433b: add rcx, rcx
    rcx = v19102;

    // 0x18147433e: sub r13, rax
    r13 = v19117;

    // 0x181474341: mov rdx, r13
    rdx = v19133;

    // 0x181474344: sub rdx, rcx
    rdx = v19141;

    // 0x18147434e: add r14, r13
    r14 = v19133;

    // 0x181474351: sub r14, rcx
    r14 = v19169;

    // 0x18147435c: sub r14, r11
    r14 = v19177;

    // 0x181474366: add r14, r14
    r14 = v19217;

    // 0x181474374: mov r9, qword ptr [rbp - 0xa0]
    r9 = v13253;

    // 0x181474385: sub r10, rdx
    r10 = v19247;

    // 0x181474388: add r10, rdi
    r10 = v19012;

    // 0x18147438b: mov r8, rdi
    r8 = v19012;

    // 0x18147438e: sub r8, rax
    r8 = v19276;

    // 0x181474391: sub r8, rcx
    r8 = v19278;

    // 0x18147439b: sub r8, r11
    r8 = v19286;

    // 0x18147439e: mov rbx, r8
    rbx = v19305;

    // 0x1814743a1: sub rbx, r14
    rbx = v19313;

    // 0x1814743ad: sub r10, rax
    r10 = v19268;

    // 0x1814743b0: sub r10, rcx
    r10 = v19343;

    // 0x1814743b3: add rdx, rdx
    rdx = v19336;

    // 0x1814743b6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v14967;

    // 0x1814743c0: add r9, r10
    r9 = v19351;

    // 0x1814743c3: sub r9, rdx
    r9 = v19371;

    // 0x1814743c6: mov r14, r10
    r14 = v19351;

    // 0x1814743c9: sub r14, rdx
    r14 = v19387;

    // 0x1814743d1: add rcx, rcx
    rcx = v19399;

    // 0x1814743d4: mov r12, r9
    r12 = v19379;

    // 0x1814743d7: sub r9, rcx
    r9 = v19379;

    // 0x1814743e3: add rcx, rcx
    rcx = v19426;

    // 0x1814743ec: add r15, r9
    r15 = v19441;

    // 0x1814743ef: mov rdx, r15
    rdx = v19443;

    // 0x1814743f2: sub r15, rcx
    r15 = v19443;

    // 0x1814743f5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18649;

    // 0x1814743f9: add rcx, qword ptr [rbp - 0x170]
    rcx = v19461;

    // 0x181474404: mov r11, r13
    r11 = v19133;

    // 0x181474414: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19143;

    // 0x18147442a: mov rdi, rbx
    rdi = v19315;

    // 0x181474448: mov rbx, qword ptr [rbp - 0x130]
    rbx = v19064;

    // 0x18147445b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v19083;

    // 0x181474496: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13088;

    // 0x18147449a: mov r8, qword ptr [rbp - 0x218]
    r8 = v13066;

    // 0x1814744af: mov rdi, r12
    rdi = v19561;

    // 0x1814744bb: mov rdx, qword ptr [rbp - 0x240]
    rdx = v12335;

    // 0x1814744c2: mov r12, qword ptr [rbp - 0x238]
    r12 = v12422;

    // 0x1814744cd: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19589;

    // 0x1814744d4: mov rdx, rsi
    rdx = v19770;

    // 0x1814744e6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13991;

    // 0x1814744ea: mov r11, qword ptr [rbp - 0x200]
    r11 = v13969;

    // 0x1814744fc: mov r11, qword ptr [rbp - 0x210]
    r11 = v13150;

    // 0x181474503: mov r12, qword ptr [rbp - 0x208]
    r12 = v13304;

    // 0x18147450e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v18947;

    // 0x18147451f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14811;

    // 0x181474523: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v14789;

    // 0x18147453d: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v14059;

    // 0x181474544: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v14141;

    // 0x18147456e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15739;

    // 0x181474572: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v15757;

    // 0x181474583: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v14873;

    // 0x18147458a: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v15027;

    // 0x18147459f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15813;

    // 0x1814745a3: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v15841;

    // 0x1814745aa: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v15909;

    // 0x1814745bc: mov r12, qword ptr [rbp - 0x248]
    r12 = v10980;

    // 0x1814745c3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v17624;

    // 0x1814745ce: mov rdx, qword ptr [rbp - 0x108]
    rdx = v17799;

    // 0x1814745da: mov rdx, qword ptr [rbp - 0x118]
    rdx = v17884;

    // 0x1814745e6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18166;

    // 0x1814745f5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v18391;

    // 0x181474604: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19463;

    // 0x181474610: mov rdx, qword ptr [rbp - 0x30]
    rdx = v18702;

    // 0x18147461c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18751;

    // 0x18147462e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v18827;

    // 0x18147464b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v18862;

    // 0x181474660: or rax, r15
    rax = v19911;

    // 0x18147467b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v17999;

    // 0x1814746ac: mov rsi, rdx
    rsi = v20224;

    // 0x1814746b8: mov rdi, rdx
    rdi = v20224;

    // 0x1814746c2: mov r9, qword ptr [rbp - 0x168]
    r9 = v14937;

    // 0x1814746cd: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v14924;

    // 0x1814746d8: add r8, r9
    r8 = v20261;

    // 0x1814746db: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v14906;

    // 0x1814746ea: add r8, r9
    r8 = v20281;

    // 0x181474705: add rdx, rdi
    rdx = v20304;

    // 0x18147470c: add rdx, rsi
    rdx = v20300;

    // 0x18147470f: mov r9, qword ptr [rbp - 0x138]
    r9 = v19286;

    // 0x181474716: add r9, rax
    r9 = v20205;

    // 0x181474720: add rsi, r9
    rsi = v20337;

    // 0x181474723: add rax, rax
    rax = v20345;

    // 0x181474726: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v19232;

    // 0x181474736: sub rsi, rdi
    rsi = v20354;

    // 0x181474739: sub rsi, rax
    rsi = v20395;

    // 0x18147473c: add r9, r9
    r9 = v20388;

    // 0x18147473f: sub rsi, r9
    rsi = v20403;

    // 0x181474748: add rsi, rdx
    rsi = v20419;

    // 0x18147474b: add rax, rax
    rax = v20429;

    // 0x18147474e: sub rsi, rax
    rsi = v20438;

    // 0x18147475e: mov rdx, qword ptr [rbp - 0x188]
    rdx = v12143;

    // 0x181474765: and rax, rdx
    rax = t320;

    // 0x181474768: or rsi, rax
    rsi = t321;

    // 0x181474775: imul rax, rsi
    rax = t322;

    // 0x181474779: mov rsi, rdx
    rsi = v20471;

    // 0x18147477c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v12169;

    // 0x181474783: sub rsi, rdx
    rsi = v20493;

    // 0x181474786: imul rsi, qword ptr [rbp - 0xe8]
    rsi = v20497;

    // 0x18147478e: add rsi, rdx
    rsi = v20505;

    // 0x18147479b: imul rdx, rsi
    rdx = t323;

    // 0x18147479f: mov rdi, rsi
    rdi = v20509;

    // 0x1814747ac: imul rsi, rdi
    rsi = t324;

    // 0x1814747b0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v18926;

    // 0x1814747b7: add rcx, rdi
    rcx = t325;

    // 0x1814747ba: add rax, rdi
    rax = t326;

    // 0x1814747bd: add rdx, rdi
    rdx = t327;

    // 0x1814747c0: add rsi, rdi
    rsi = t328;

    // 0x1814747c3: mov r10, qword ptr [rbp - 0x80]
    r10 = v17055;

    // 0x1814747cb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18899;

    // 0x1814747cf: add rdi, rcx
    rdi = v20571;

    // 0x1814747d2: sub rax, rcx
    rax = v20541;

    // 0x1814747d5: sub rdx, rcx
    rdx = v20549;

    // 0x1814747d8: sub rsi, rcx
    rsi = v20557;

    // 0x1814747db: mov r15, qword ptr [rbp - 0x48]
    r15 = v17107;

    // 0x1814747e3: add rdi, rax
    rdi = v20573;

    // 0x1814747e6: sub rdx, rax
    rdx = v20589;

    // 0x1814747e9: sub rsi, rax
    rsi = v20597;

    // 0x1814747ec: mov r14, qword ptr [rbp - 0xf8]
    r14 = v17564;

    // 0x1814747f7: add rdi, rdx
    rdi = v20611;

    // 0x1814747fa: sub rsi, rdx
    rsi = v20627;

    // 0x1814747fd: mov rbx, qword ptr [rbp - 0x100]
    rbx = v17610;

    // 0x181474808: add rsi, rdi
    rsi = v20641;

    // 0x181474824: mov r8, qword ptr [rbp - 0xb8]
    r8 = v11567;

    // 0x18147482f: mov r9, qword ptr [rbp - 0x190]
    r9 = v12013;

    // 0x181474836: lea rax, [r9 + rcx]
    rax = v20698;

    // 0x18147484b: add rax, rdx
    rax = v20700;

    // 0x18147484e: add rdx, rcx
    rdx = v20694;

    // 0x181474862: add rdx, rcx
    rdx = v20742;

    // 0x18147486f: sub rsi, rdx
    rsi = v20754;

    // 0x181474876: add rdx, rsi
    rdx = v20764;

    // 0x181474883: sub rdi, rdx
    rdi = v20776;

    // 0x181474886: add rcx, rax
    rcx = v20716;

    // 0x181474889: add rcx, rsi
    rcx = v20786;

    // 0x18147489d: add rax, rdi
    rax = v20804;

    // 0x1814748c0: add rcx, rax
    rcx = v20841;

    // 0x1814748e3: add rcx, rax
    rcx = v20868;

    // 0x181474910: add rcx, rax
    rcx = v20901;

    // 0x181474933: add rax, rcx
    rax = v20938;

    // 0x181474936: imul rax, qword ptr [rbp - 8]
    rax = t329;

    // 0x18147493b: sub rcx, rax
    rcx = t330;

    // 0x181474948: add rdx, rcx
    rdx = t331;

    // 0x18147494f: sub rcx, rdx
    rcx = v20952;

    // 0x18147495c: add rsi, rcx
    rsi = t332;

    // 0x181474963: sub rcx, rsi
    rcx = v20974;

    // 0x181474970: add rdi, rcx
    rdi = t333;

    // 0x181474977: sub rcx, rdi
    rcx = v20996;

    // 0x18147497e: add rax, qword ptr [rbp - 0x250]
    rax = t334;

    // 0x181474985: add rax, rdx
    rax = v21030;

    // 0x181474988: add rax, rsi
    rax = v21038;

    // 0x18147498b: add rax, rdi
    rax = v21046;

    // 0x18147498e: add rax, rcx
    rax = v21054;

    // 0x18147499b: add rcx, rax
    rcx = t335;

    // 0x18147499e: add rcx, r11
    rcx = t336;

    // 0x1814749a8: pop rbp
    rbp = v10162;

    // 0x1803b64cc: mov rsp, r12
    rsp = v20008;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20023;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20036;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v20062;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v20075;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v20088;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20101;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8932;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20122;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v20151;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20663;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b64dc: ret
    rsp = 0x7fff001ff320;

    // 0x1803f033c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1803f0341;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001feebf = t358;
    *(uint8_t*)0x7fff001feebe = t359;
    *(uint8_t*)0x7fff001feebd = t360;
    *(uint8_t*)0x7fff001feebc = t361;
    *(uint8_t*)0x7fff001feebb = t362;
    *(uint8_t*)0x7fff001feeba = t363;
    *(uint8_t*)0x7fff001feeb9 = t364;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t365;
    *(uint8_t*)0x7fff001feec6 = t366;
    *(uint8_t*)0x7fff001feec5 = t367;
    *(uint8_t*)0x7fff001feec4 = t368;
    *(uint8_t*)0x7fff001feec3 = t369;
    *(uint8_t*)0x7fff001feec2 = t370;
    *(uint8_t*)0x7fff001feec1 = t371;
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
    *(uint8_t*)0x7fff001feee7 = t372;
    *(uint8_t*)0x7fff001feee6 = t373;
    *(uint8_t*)0x7fff001feee5 = t374;
    *(uint8_t*)0x7fff001feee4 = t375;
    *(uint8_t*)0x7fff001feee3 = t376;
    *(uint8_t*)0x7fff001feee2 = t377;
    *(uint8_t*)0x7fff001feee1 = t378;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t379;
    *(uint8_t*)0x7fff001feefe = t380;
    *(uint8_t*)0x7fff001feefd = t381;
    *(uint8_t*)0x7fff001feefc = t382;
    *(uint8_t*)0x7fff001feefb = t383;
    *(uint8_t*)0x7fff001feefa = t384;
    *(uint8_t*)0x7fff001feef9 = t385;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t386;
    *(uint8_t*)0x7fff001fef0e = t387;
    *(uint8_t*)0x7fff001fef0d = t388;
    *(uint8_t*)0x7fff001fef0c = t389;
    *(uint8_t*)0x7fff001fef0b = t390;
    *(uint8_t*)0x7fff001fef0a = t391;
    *(uint8_t*)0x7fff001fef09 = t392;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t407;
    *(uint8_t*)0x7fff001fef7e = t408;
    *(uint8_t*)0x7fff001fef7d = t409;
    *(uint8_t*)0x7fff001fef7c = t410;
    *(uint8_t*)0x7fff001fef7b = t411;
    *(uint8_t*)0x7fff001fef7a = t412;
    *(uint8_t*)0x7fff001fef79 = t413;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t414;
    *(uint8_t*)0x7fff001fefbe = t415;
    *(uint8_t*)0x7fff001fefbd = t416;
    *(uint8_t*)0x7fff001fefbc = t417;
    *(uint8_t*)0x7fff001fefbb = t418;
    *(uint8_t*)0x7fff001fefba = t419;
    *(uint8_t*)0x7fff001fefb9 = t420;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f034b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18022abab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18022abbc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181284e1b: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181284e36: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x181284ed6: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x181284f02: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xfc;
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x181284f10: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2921;

    // 0x181284f6f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181284f92: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x5a3555f4416adc15;

    // 0x181284f95: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181284fa6: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x5a3555f4416adc16;

    // 0x181284ffe: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v3300;

    // 0x18128500d: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = t428;
    *(uint8_t*)0x7fff001fec7e = t429;
    *(uint8_t*)0x7fff001fec7d = t430;
    *(uint8_t*)0x7fff001fec7c = t431;
    *(uint8_t*)0x7fff001fec7b = t432;
    *(uint8_t*)0x7fff001fec7a = t433;
    *(uint8_t*)0x7fff001fec79 = t434;
    *(uint64_t*)0x7fff001fec78 = v3327;

    // 0x181285018: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xfa;
    *(uint8_t*)0x7fff001fed26 = 0xd0;
    *(uint8_t*)0x7fff001fed25 = 0xbb;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0x99;
    *(uint8_t*)0x7fff001fed22 = 0xe7;
    *(uint8_t*)0x7fff001fed21 = 0x5e;
    *(uint64_t*)0x7fff001fed20 = v3346;

    // 0x181285024: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t435;
    *(uint8_t*)0x7fff001fedde = t436;
    *(uint8_t*)0x7fff001feddd = t437;
    *(uint8_t*)0x7fff001feddc = t438;
    *(uint8_t*)0x7fff001feddb = t439;
    *(uint8_t*)0x7fff001fedda = t440;
    *(uint8_t*)0x7fff001fedd9 = t441;
    *(uint64_t*)0x7fff001fedd8 = v3359;

    // 0x18128502d: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x7f;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xb6;
    *(uint64_t*)0x7fff001fec38 = v3372;

    // 0x181285039: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v3385;

    // 0x181285048: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t449;
    *(uint8_t*)0x7fff001fed3e = t450;
    *(uint8_t*)0x7fff001fed3d = t451;
    *(uint8_t*)0x7fff001fed3c = t452;
    *(uint8_t*)0x7fff001fed3b = t453;
    *(uint8_t*)0x7fff001fed3a = t454;
    *(uint8_t*)0x7fff001fed39 = t455;
    *(uint64_t*)0x7fff001fed38 = v3398;

    // 0x181285057: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t456;
    *(uint8_t*)0x7fff001fee0e = t457;
    *(uint8_t*)0x7fff001fee0d = t458;
    *(uint8_t*)0x7fff001fee0c = t459;
    *(uint8_t*)0x7fff001fee0b = t460;
    *(uint8_t*)0x7fff001fee0a = t461;
    *(uint8_t*)0x7fff001fee09 = t462;
    *(uint64_t*)0x7fff001fee08 = v3411;

    // 0x181285063: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t463;
    *(uint8_t*)0x7fff001fec5e = t464;
    *(uint8_t*)0x7fff001fec5d = t465;
    *(uint8_t*)0x7fff001fec5c = t466;
    *(uint8_t*)0x7fff001fec5b = t467;
    *(uint8_t*)0x7fff001fec5a = t468;
    *(uint8_t*)0x7fff001fec59 = t469;
    *(uint64_t*)0x7fff001fec58 = v3424;

    // 0x181285072: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v3437;

    // 0x181285081: mov qword ptr [rbp - 0x1d0], rbx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v3450;

    // 0x181285090: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t477;
    *(uint8_t*)0x7fff001fed36 = t478;
    *(uint8_t*)0x7fff001fed35 = t479;
    *(uint8_t*)0x7fff001fed34 = t480;
    *(uint8_t*)0x7fff001fed33 = t481;
    *(uint8_t*)0x7fff001fed32 = t482;
    *(uint8_t*)0x7fff001fed31 = t483;
    *(uint64_t*)0x7fff001fed30 = v3463;

    // 0x18128509f: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t484;
    *(uint8_t*)0x7fff001fec56 = t485;
    *(uint8_t*)0x7fff001fec55 = t486;
    *(uint8_t*)0x7fff001fec54 = t487;
    *(uint8_t*)0x7fff001fec53 = t488;
    *(uint8_t*)0x7fff001fec52 = t489;
    *(uint8_t*)0x7fff001fec51 = t490;
    *(uint64_t*)0x7fff001fec50 = v3476;

    // 0x1812850ae: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3489;

    // 0x1812850bd: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3502;

    // 0x1812850cc: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t491;
    *(uint8_t*)0x7fff001fed2e = t492;
    *(uint8_t*)0x7fff001fed2d = t493;
    *(uint8_t*)0x7fff001fed2c = t494;
    *(uint8_t*)0x7fff001fed2b = t495;
    *(uint8_t*)0x7fff001fed2a = t496;
    *(uint8_t*)0x7fff001fed29 = t497;
    *(uint64_t*)0x7fff001fed28 = v3515;

    // 0x1812850dd: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fec17 = t435;
    *(uint8_t*)0x7fff001fec16 = t436;
    *(uint8_t*)0x7fff001fec15 = t437;
    *(uint8_t*)0x7fff001fec14 = t438;
    *(uint8_t*)0x7fff001fec13 = t439;
    *(uint8_t*)0x7fff001fec12 = t440;
    *(uint8_t*)0x7fff001fec11 = t441;
    *(uint64_t*)0x7fff001fec10 = v3359;

    // 0x18128516b: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fec17 = t477;
    *(uint8_t*)0x7fff001fec16 = t478;
    *(uint8_t*)0x7fff001fec15 = t479;
    *(uint8_t*)0x7fff001fec14 = t480;
    *(uint8_t*)0x7fff001fec13 = t481;
    *(uint8_t*)0x7fff001fec12 = t482;
    *(uint8_t*)0x7fff001fec11 = t483;
    *(uint64_t*)0x7fff001fec10 = v3463;

    // 0x1812851ae: mov dword ptr [rdi + rdx], ebx
    *(uint32_t*)0x7fff001fec10 = 0x400;

    // 0x1812851be: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x1f;
    *(uint8_t*)0x7fff001fecbe = 0x6e;
    *(uint8_t*)0x7fff001fecbd = 0xa7;
    *(uint8_t*)0x7fff001fecbc = 0xd8;
    *(uint8_t*)0x7fff001fecbb = 0x79;
    *(uint8_t*)0x7fff001fecba = 0x15;
    *(uint8_t*)0x7fff001fecb9 = 0x69;
    *(uint64_t*)0x7fff001fecb8 = v3782;

    // 0x1812851d5: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xe0;
    *(uint8_t*)0x7fff001fecb6 = 0x91;
    *(uint8_t*)0x7fff001fecb5 = 0xd8;
    *(uint8_t*)0x7fff001fecb4 = 0x26;
    *(uint8_t*)0x7fff001fecb3 = 0x87;
    *(uint8_t*)0x7fff001fecb2 = 0xa;
    *(uint8_t*)0x7fff001fecb1 = 0x86;
    *(uint64_t*)0x7fff001fecb0 = v3811;

    // 0x1812851f1: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint128_t*)0x7fff001fec10 = 0x0;

    // 0x181285237: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xdf;
    *(uint8_t*)0x7fff001fecc6 = 0x29;
    *(uint8_t*)0x7fff001fecc5 = 0x66;
    *(uint8_t*)0x7fff001fecc4 = 0x62;
    *(uint8_t*)0x7fff001fecc3 = 0xd;
    *(uint8_t*)0x7fff001fecc2 = 0x3c;
    *(uint8_t*)0x7fff001fecc1 = 0x2;
    *(uint64_t*)0x7fff001fecc0 = v3954;

    // 0x18128524b: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x1f;
    *(uint8_t*)0x7fff001fecae = 0x49;
    *(uint8_t*)0x7fff001fecad = 0xd8;
    *(uint8_t*)0x7fff001fecac = 0xa7;
    *(uint8_t*)0x7fff001fecab = 0x89;
    *(uint8_t*)0x7fff001fecaa = 0x30;
    *(uint8_t*)0x7fff001feca9 = 0x6a;
    *(uint64_t*)0x7fff001feca8 = v3974;

    // 0x18128525c: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec10 = v3974;

    // 0x1812852d0: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4055;

    // 0x181285311: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x1f;
    *(uint8_t*)0x7fff001fecce = 0xad;
    *(uint8_t*)0x7fff001feccd = 0xd7;
    *(uint8_t*)0x7fff001feccc = 0xb7;
    *(uint8_t*)0x7fff001feccb = 0x87;
    *(uint8_t*)0x7fff001fecca = 0x56;
    *(uint8_t*)0x7fff001fecc9 = 0x5a;
    *(uint64_t*)0x7fff001fecc8 = v4189;

    // 0x18128532a: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x18128533a: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xe0;
    *(uint8_t*)0x7fff001fecd6 = 0x52;
    *(uint8_t*)0x7fff001fecd5 = 0xa8;
    *(uint8_t*)0x7fff001fecd4 = 0x47;
    *(uint8_t*)0x7fff001fecd3 = 0x78;
    *(uint8_t*)0x7fff001fecd2 = 0xc9;
    *(uint8_t*)0x7fff001fecd1 = 0x95;
    *(uint64_t*)0x7fff001fecd0 = v4177;

    // 0x181285362: cmp r8d, 1
    *(bytes<0>*)<sym> = 0x195f7;

    // 0x18128536a: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xffff95f8;

    // 0x181285388: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181285394: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4423;

    // 0x1812853a3: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4440;

    // 0x1812853b0: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1812853b9: mov dword ptr [rbp - 0xc4], ebx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1812853c5: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x18128540c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3212;

    // 0x181285425: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fec17 = t498;
    *(uint8_t*)0x7fff001fec16 = t499;
    *(uint8_t*)0x7fff001fec15 = t500;
    *(uint8_t*)0x7fff001fec14 = t501;
    *(uint8_t*)0x7fff001fec13 = t502;
    *(uint8_t*)0x7fff001fec12 = t503;
    *(uint8_t*)0x7fff001fec11 = t504;
    *(uint64_t*)0x7fff001fec10 = v4606;

    // 0x18128544b: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3177;

    // 0x181285486: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fec17 = 0x20;
    *(uint8_t*)0x7fff001fec16 = 0x2e;
    *(uint8_t*)0x7fff001fec15 = 0x55;
    *(uint8_t*)0x7fff001fec14 = 0x27;
    *(uint8_t*)0x7fff001fec13 = 0x87;
    *(uint8_t*)0x7fff001fec12 = 0x13;
    *(uint8_t*)0x7fff001fec11 = 0x86;
    *(uint64_t*)0x7fff001fec10 = v4710;

    // 0x181285491: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x181285499: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1812854b6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe3dd0e58cb7738e4;

    // 0x1812854bf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18128552e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4894;

    // 0x181285589: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4997;

    // 0x1812855c5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5061;

    // 0x1812855f3: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5121;

    // 0x181285621: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5181;

    // 0x181285652: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x68;
    *(uint8_t*)0x7fff001fedc6 = 0x64;
    *(uint8_t*)0x7fff001fedc5 = 0x5a;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint64_t*)0x7fff001fedc0 = v5243;

    // 0x18128567d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5293;

    // 0x18128568b: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5308;

    // 0x1812856a3: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5329;

    // 0x1812856ad: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5348;

    // 0x1812856c0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb3c281fe5a077be2;

    // 0x1812856c6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5384;

    // 0x181285720: cmp rax, 1
    *(bytes<0>*)<sym> = t505;

    // 0x181285724: adc r11d, -1
    *(bytes<0>*)<sym> = t506;

    // 0x181285728: sub r11d, r12d
    *(bytes<0>*)<sym> = t507;

    // 0x18128572e: cmp rbx, rax
    *(bytes<0>*)<sym> = t508;

    // 0x181285731: adc r11d, 0
    *(bytes<0>*)<sym> = t509;

    // 0x1812857d3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v5592;

    // 0x1812857ed: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t517;
    *(uint32_t*)0x7fff001fed78 = t518;

    // 0x18128582e: cmp r12, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x181285834: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t520;
    *(uint32_t*)0x7fff001fed7c = t521;

    // 0x18128583e: mov ecx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x181285840: and ecx, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x181285849: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t523;
    *(uint8_t*)0x7fff001feda6 = t524;
    *(uint8_t*)0x7fff001feda5 = t525;
    *(uint8_t*)0x7fff001feda4 = t526;
    *(uint8_t*)0x7fff001feda3 = t527;
    *(uint8_t*)0x7fff001feda2 = t528;
    *(uint8_t*)0x7fff001feda1 = t529;
    *(uint64_t*)0x7fff001feda0 = v5860;

    // 0x18128586b: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0xe5;
    *(uint8_t*)0x7fff001fecf6 = 0x96;
    *(uint8_t*)0x7fff001fecf5 = 0x2c;
    *(uint8_t*)0x7fff001fecf4 = 0xb6;
    *(uint8_t*)0x7fff001fecf3 = 0x72;
    *(uint8_t*)0x7fff001fecf2 = 0x4e;
    *(uint8_t*)0x7fff001fecf1 = 0xdf;
    *(uint64_t*)0x7fff001fecf0 = v5922;

    // 0x18128590d: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x95;
    *(uint8_t*)0x7fff001fecde = 0x20;
    *(uint8_t*)0x7fff001fecdd = 0xe5;
    *(uint8_t*)0x7fff001fecdc = 0x96;
    *(uint8_t*)0x7fff001fecdb = 0x2a;
    *(uint8_t*)0x7fff001fecda = 0x45;
    *(uint8_t*)0x7fff001fecd9 = 0x2;
    *(uint64_t*)0x7fff001fecd8 = v6089;

    // 0x18128594e: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6173;

    // 0x18128597d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6221;

    // 0x1812859a2: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1812859e5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181285a2e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc088ff18a3d4b5b8;

    // 0x181285a49: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6442;

    // 0x181285a7c: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xb3;
    *(uint8_t*)0x7fff001fece6 = 0xd0;
    *(uint8_t*)0x7fff001fece5 = 0xbe;
    *(uint8_t*)0x7fff001fece4 = 0xd6;
    *(uint8_t*)0x7fff001fece3 = 0xc9;
    *(uint8_t*)0x7fff001fece2 = 0xbd;
    *(uint8_t*)0x7fff001fece1 = 0xa1;
    *(uint64_t*)0x7fff001fece0 = v6513;

    // 0x181285b51: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x66;
    *(uint8_t*)0x7fff001fed9e = 0x27;
    *(uint8_t*)0x7fff001fed9d = 0xf8;
    *(uint8_t*)0x7fff001fed9c = 0x6d;
    *(uint8_t*)0x7fff001fed9b = 0xf9;
    *(uint8_t*)0x7fff001fed9a = 0x1;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v6202;

    // 0x181285b6f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6792;

    // 0x181285bbe: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x62991bebb0971e54;

    // 0x181285bee: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6944;

    // 0x181285bff: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xa7;
    *(uint8_t*)0x7fff001fecee = 0x4d;
    *(uint8_t*)0x7fff001feced = 0x99;
    *(uint8_t*)0x7fff001fecec = 0xf4;
    *(uint8_t*)0x7fff001feceb = 0x33;
    *(uint8_t*)0x7fff001fecea = 0x2c;
    *(uint8_t*)0x7fff001fece9 = 0xc1;
    *(uint64_t*)0x7fff001fece8 = v6973;

    // 0x181285d2b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7315;

    // 0x181285d60: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7356;

    // 0x181285d79: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7373;

    // 0x181285d92: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7390;

    // 0x181285da8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7407;

    // 0x181285db3: mov esi, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x181285db6: mov dword ptr [rbp - 0x70], r13d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t530;

    // 0x181285de7: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v7481;

    // 0x181285e25: or r12d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x181285e32: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x3b;
    *(uint8_t*)0x7fff001fedf6 = 0xb3;
    *(uint8_t*)0x7fff001fedf5 = 0x6d;
    *(uint8_t*)0x7fff001fedf4 = 0xdc;
    *(uint8_t*)0x7fff001fedf3 = 0x3e;
    *(uint8_t*)0x7fff001fedf2 = 0xc6;
    *(uint8_t*)0x7fff001fedf1 = 0xbb;
    *(uint64_t*)0x7fff001fedf0 = v7590;

    // 0x181285e71: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7663;

    // 0x181285e8b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7705;

    // 0x181285e95: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7727;

    // 0x181285ea3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7751;

    // 0x181285ec0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7784;

    // 0x181285eca: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7804;

    // 0x181285f48: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t539;
    *(uint8_t*)0x7fff001fedae = t540;
    *(uint8_t*)0x7fff001fedad = t541;
    *(uint8_t*)0x7fff001fedac = t542;
    *(uint8_t*)0x7fff001fedab = t543;
    *(uint8_t*)0x7fff001fedaa = t544;
    *(uint8_t*)0x7fff001feda9 = t545;
    *(uint64_t*)0x7fff001feda8 = v7953;

    // 0x181286010: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7579;

    // 0x181286025: mov eax, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x181286028: and eax, 0x591ec70
    *(bytes<0>*)<sym> = t547;

    // 0x18128602d: add eax, eax
    *(bytes<0>*)<sym> = t548;

    // 0x181286034: lea ebx, [r9 + rsi]
    *(bytes<0>*)<sym> = t549;

    // 0x18128603d: and ebx, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x18128603f: neg eax
    *(bytes<0>*)<sym> = t551;

    // 0x181286041: lea r14d, [r9 + rax]
    *(bytes<0>*)<sym> = t552;

    // 0x181286045: add r14d, 0x2591ec70
    *(bytes<0>*)<sym> = t553;

    // 0x18128604c: and r14d, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x181286063: and eax, 0x2de89c41
    *(bytes<0>*)<sym> = t555;

    // 0x18128606a: cmp ebx, esi
    *(bytes<0>*)<sym> = t556;

    // 0x181286071: cmp r14d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x181286078: add ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x181286080: add r10d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x181286086: and ebx, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x181286089: sub r10d, eax
    *(bytes<0>*)<sym> = t561;

    // 0x18128608c: sub r10d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x18128608f: and r12d, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x1812860a8: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x1812860b8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1812860bf: add eax, esi
    *(bytes<0>*)<sym> = t566;

    // 0x1812860c1: neg eax
    *(bytes<0>*)<sym> = t567;

    // 0x1812860c3: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t568;

    // 0x1812860ce: cmp r12d, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x1812860e6: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8548;

    // 0x181286109: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0xc6;
    *(uint8_t*)0x7fff001fee41 = 0xbb;
    *(uint64_t*)0x7fff001fee40 = v8573;

    // 0x181286110: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8586;

    // 0x181286114: mov qword ptr [rbx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t570;
    *(uint8_t*)0x7fff001fee7e = t571;
    *(uint8_t*)0x7fff001fee7d = t572;
    *(uint8_t*)0x7fff001fee7c = t573;
    *(uint8_t*)0x7fff001fee7b = t574;
    *(uint8_t*)0x7fff001fee7a = t575;
    *(uint8_t*)0x7fff001fee79 = t576;
    *(uint64_t*)0x7fff001fee78 = v7912;

    // 0x181286118: mov qword ptr [rbx + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t577;
    *(uint8_t*)0x7fff001feebe = t578;
    *(uint8_t*)0x7fff001feebd = t579;
    *(uint8_t*)0x7fff001feebc = t580;
    *(uint8_t*)0x7fff001feebb = t581;
    *(uint8_t*)0x7fff001feeba = t582;
    *(uint8_t*)0x7fff001feeb9 = t583;
    *(uint64_t*)0x7fff001feeb8 = v8044;

    // 0x18128611c: mov qword ptr [rbx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t584;
    *(uint8_t*)0x7fff001feec6 = t585;
    *(uint8_t*)0x7fff001feec5 = t586;
    *(uint8_t*)0x7fff001feec4 = t587;
    *(uint8_t*)0x7fff001feec3 = t588;
    *(uint8_t*)0x7fff001feec2 = t589;
    *(uint8_t*)0x7fff001feec1 = t590;
    *(uint64_t*)0x7fff001feec0 = v8134;

    // 0x181286123: mov qword ptr [rbx + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t591;
    *(uint8_t*)0x7fff001feee6 = t592;
    *(uint8_t*)0x7fff001feee5 = t593;
    *(uint8_t*)0x7fff001feee4 = t594;
    *(uint8_t*)0x7fff001feee3 = t595;
    *(uint8_t*)0x7fff001feee2 = t596;
    *(uint8_t*)0x7fff001feee1 = t597;
    *(uint64_t*)0x7fff001feee0 = v8240;

    // 0x18128612d: mov qword ptr [rbx + 0xb8], rdi
    *(uint64_t*)0x7fff001feef8 = v8228;

    // 0x18128614f: movzx ecx, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x181286186: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t600;
    *(uint8_t*)0x7fff001fef0e = t601;
    *(uint8_t*)0x7fff001fef0d = t602;
    *(uint8_t*)0x7fff001fef0c = t603;
    *(uint8_t*)0x7fff001fef0b = t604;
    *(uint8_t*)0x7fff001fef0a = t605;
    *(uint8_t*)0x7fff001fef09 = t606;
    *(uint64_t*)0x7fff001fef08 = v8765;

    // 0x1812861fe: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t607;
    *(uint8_t*)0x7fff001fef36 = t608;
    *(uint8_t*)0x7fff001fef35 = t609;
    *(uint8_t*)0x7fff001fef34 = t610;
    *(uint8_t*)0x7fff001fef33 = t611;
    *(uint8_t*)0x7fff001fef32 = t612;
    *(uint8_t*)0x7fff001fef31 = t613;
    *(uint64_t*)0x7fff001fef30 = v8932;

    // 0x18128621e: mov qword ptr [rbx + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v8967;

    // 0x181286258: mov qword ptr [rbx + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v9034;

    // 0x1812862b2: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t521;

    // 0x1812862be: mov r15d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t530;

    // 0x1812862d2: movzx eax, r15b
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x181286318: mov qword ptr [rbx + 0x138], rcx
    *(uint64_t*)0x7fff001fef78 = v9103;

    // 0x18128631f: mov qword ptr [rbx + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v9262;

    // 0x181286326: mov qword ptr [rbx + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v9270;

    // 0x181286361: cmp dword ptr [rbp - 0x1c8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181286374: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128639f: mov edx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x1812863c8: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v9533;

    // 0x181286454: mov qword ptr [rbx + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v9711;

    // 0x1812864f5: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9890;

    // 0x18128651a: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9920;

    // 0x181286554: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9975;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v10166;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v9720;
    *(uint8_t*)0x7fff001ff2d6 = v9721;
    *(uint8_t*)0x7fff001ff2d5 = v9722;
    *(uint8_t*)0x7fff001ff2d4 = v9723;
    *(uint8_t*)0x7fff001ff2d3 = v9724;
    *(uint8_t*)0x7fff001ff2d2 = v9725;
    *(uint8_t*)0x7fff001ff2d1 = v9726;
    *(uint8_t*)0x7fff001ff2d0 = v9727;
    *(uint8_t*)0x7fff001ff2cf = v9542;
    *(uint8_t*)0x7fff001ff2ce = v9543;
    *(uint8_t*)0x7fff001ff2cd = v9544;
    *(uint8_t*)0x7fff001ff2cc = v9545;
    *(uint8_t*)0x7fff001ff2cb = v9546;
    *(uint8_t*)0x7fff001ff2ca = v9547;
    *(uint8_t*)0x7fff001ff2c9 = v9548;
    *(uint128_t*)0x7fff001ff2c8 = v10252;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t625;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v8976;
    *(uint8_t*)0x7fff001ff256 = v8977;
    *(uint8_t*)0x7fff001ff255 = v8978;
    *(uint8_t*)0x7fff001ff254 = v8979;
    *(uint8_t*)0x7fff001ff253 = v8980;
    *(uint8_t*)0x7fff001ff252 = v8981;
    *(uint8_t*)0x7fff001ff251 = v8982;
    *(uint8_t*)0x7fff001ff250 = v8983;
    *(uint8_t*)0x7fff001ff24f = v8941;
    *(uint8_t*)0x7fff001ff24e = v8942;
    *(uint8_t*)0x7fff001ff24d = v8943;
    *(uint8_t*)0x7fff001ff24c = v8944;
    *(uint8_t*)0x7fff001ff24b = v8945;
    *(uint8_t*)0x7fff001ff24a = v8946;
    *(uint8_t*)0x7fff001ff249 = v8947;
    *(uint128_t*)0x7fff001ff248 = v10493;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t626;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff227 = v8774;
    *(uint8_t*)0x7fff001ff226 = v8775;
    *(uint8_t*)0x7fff001ff225 = v8776;
    *(uint8_t*)0x7fff001ff224 = v8777;
    *(uint8_t*)0x7fff001ff223 = v8778;
    *(uint8_t*)0x7fff001ff222 = v8779;
    *(uint8_t*)0x7fff001ff221 = v8780;
    *(uint8_t*)0x7fff001ff21f = v2401;
    *(uint8_t*)0x7fff001ff21e = v2402;
    *(uint8_t*)0x7fff001ff21d = v2403;
    *(uint8_t*)0x7fff001ff21c = v2404;
    *(uint8_t*)0x7fff001ff21b = v2405;
    *(uint8_t*)0x7fff001ff21a = v2406;
    *(uint8_t*)0x7fff001ff219 = v2407;
    *(uint128_t*)0x7fff001ff218 = v10584;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t627;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff207 = v2365;
    *(uint8_t*)0x7fff001ff206 = v2366;
    *(uint8_t*)0x7fff001ff205 = v2367;
    *(uint8_t*)0x7fff001ff204 = v2368;
    *(uint8_t*)0x7fff001ff203 = v2369;
    *(uint8_t*)0x7fff001ff202 = v2370;
    *(uint8_t*)0x7fff001ff201 = v2371;
    *(uint8_t*)0x7fff001ff200 = v2372;
    *(uint8_t*)0x7fff001ff1ff = v8633;
    *(uint8_t*)0x7fff001ff1fe = v8634;
    *(uint8_t*)0x7fff001ff1fd = v8635;
    *(uint8_t*)0x7fff001ff1fc = v8636;
    *(uint8_t*)0x7fff001ff1fb = v8637;
    *(uint8_t*)0x7fff001ff1fa = v8638;
    *(uint8_t*)0x7fff001ff1f9 = v8639;
    *(uint128_t*)0x7fff001ff1f8 = v10645;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1e7 = v2316;
    *(uint8_t*)0x7fff001ff1e6 = v2317;
    *(uint8_t*)0x7fff001ff1e5 = v2318;
    *(uint8_t*)0x7fff001ff1e4 = v2319;
    *(uint8_t*)0x7fff001ff1e3 = v2320;
    *(uint8_t*)0x7fff001ff1e2 = v2321;
    *(uint8_t*)0x7fff001ff1e1 = v2322;
    *(uint8_t*)0x7fff001ff1df = v8622;
    *(uint8_t*)0x7fff001ff1de = v8623;
    *(uint8_t*)0x7fff001ff1dd = v8624;
    *(uint8_t*)0x7fff001ff1dc = v8625;
    *(uint8_t*)0x7fff001ff1db = v8626;
    *(uint8_t*)0x7fff001ff1da = v8627;
    *(uint8_t*)0x7fff001ff1d9 = v8628;
    *(uint128_t*)0x7fff001ff1d8 = v10706;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t629;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v8611;
    *(uint8_t*)0x7fff001ff1d6 = v8612;
    *(uint8_t*)0x7fff001ff1d5 = v8613;
    *(uint8_t*)0x7fff001ff1d4 = v8614;
    *(uint8_t*)0x7fff001ff1d3 = v8615;
    *(uint8_t*)0x7fff001ff1d2 = v8616;
    *(uint8_t*)0x7fff001ff1d1 = v8617;
    *(uint8_t*)0x7fff001ff1cf = v2275;
    *(uint8_t*)0x7fff001ff1ce = v2276;
    *(uint8_t*)0x7fff001ff1cd = v2277;
    *(uint8_t*)0x7fff001ff1cc = v2278;
    *(uint8_t*)0x7fff001ff1cb = v2279;
    *(uint8_t*)0x7fff001ff1ca = v2280;
    *(uint8_t*)0x7fff001ff1c9 = v2281;
    *(uint128_t*)0x7fff001ff1c8 = v10737;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x1;
    *(uint8_t*)0x7fff001ff1ab = 0x7f;
    *(uint8_t*)0x7fff001ff1aa = 0xff;
    *(uint8_t*)0x7fff001ff1a9 = 0xb6;
    *(uint128_t*)0x7fff001ff1a8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v8600;
    *(uint8_t*)0x7fff001ff196 = v8601;
    *(uint8_t*)0x7fff001ff195 = v8602;
    *(uint8_t*)0x7fff001ff194 = v8603;
    *(uint8_t*)0x7fff001ff193 = v8604;
    *(uint8_t*)0x7fff001ff192 = v8605;
    *(uint8_t*)0x7fff001ff191 = v8606;
    *(uint8_t*)0x7fff001ff18f = v2146;
    *(uint8_t*)0x7fff001ff18e = v2147;
    *(uint8_t*)0x7fff001ff18d = v2148;
    *(uint8_t*)0x7fff001ff18c = v2149;
    *(uint8_t*)0x7fff001ff18b = v2150;
    *(uint8_t*)0x7fff001ff18a = v2151;
    *(uint8_t*)0x7fff001ff189 = v2152;
    *(uint128_t*)0x7fff001ff188 = v10858;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x2;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x3bb36ddc3ec6bb74;

    // 0x180aa39a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff158 = v11003;

    // 0x180aa39b0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff2f8 = v11022;

    // 0x180aa39c2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff300 = v11035;

    // 0x180aa39d7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001ff308 = v11050;

    // 0x181472af6: push rbp
    *(uint8_t*)0x7fff001ff147 = t631;
    *(uint8_t*)0x7fff001ff146 = t632;
    *(uint8_t*)0x7fff001ff145 = t633;
    *(uint8_t*)0x7fff001ff144 = t634;
    *(uint8_t*)0x7fff001ff143 = t635;
    *(uint8_t*)0x7fff001ff142 = t636;
    *(uint8_t*)0x7fff001ff141 = t637;
    *(uint64_t*)0x7fff001ff140 = v10162;

    // 0x181472b3f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd5eefb4ed2ed4830;

    // 0x181472b46: mov dword ptr [rbp - 0x88], edi
    *(uint32_t*)0x7fff001ff0b8 = 0x0;

    // 0x181472b58: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xff8787dab7ebaf14;

    // 0x181472b5e: mov dword ptr [rbp - 0x110], ebx
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x181472b73: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xff8787dab7ebaf13;

    // 0x181472b7e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001ff098 = v11212;

    // 0x181472bff: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001ff110 = v11198;

    // 0x181472c32: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001ff120 = v11295;

    // 0x181472c58: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fefd8 = v11461;

    // 0x181472ca0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x378493303c92b494;

    // 0x181472cb0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v11567;

    // 0x181472d05: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001ff0d0 = v11661;

    // 0x181472d30: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001ff128 = v11713;

    // 0x181472d5b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001ff0d8 = v11765;

    // 0x181472d92: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x7f;
    *(uint8_t*)0x7fff001feef2 = 0xff;
    *(uint8_t*)0x7fff001feef1 = 0xb6;
    *(uint64_t*)0x7fff001feef0 = v11819;

    // 0x181472da0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001ff0e0 = v11842;

    // 0x181472db1: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001ff0f0 = v11111;

    // 0x181472dc2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001ff0c0 = v11883;

    // 0x181472dd8: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001ff058 = v11914;

    // 0x181472def: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001ff0f8 = v11933;

    // 0x181472e00: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001ff130 = v11902;

    // 0x181472e08: cmp rcx, r11
    *(bytes<0>*)<sym> = v11953;

    // 0x181472e11: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001ff0e8 = v11975;

    // 0x181472e1d: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001fefb7 = 0xc4;
    *(uint8_t*)0x7fff001fefb6 = 0x18;
    *(uint8_t*)0x7fff001fefb5 = 0x67;
    *(uint8_t*)0x7fff001fefb4 = 0xc8;
    *(uint8_t*)0x7fff001fefb3 = 0xaa;
    *(uint8_t*)0x7fff001fefb2 = 0x33;
    *(uint8_t*)0x7fff001fefb1 = 0x9b;
    *(uint64_t*)0x7fff001fefb0 = v12013;

    // 0x181472e29: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001ff03f = t638;
    *(uint8_t*)0x7fff001ff03e = t639;
    *(uint8_t*)0x7fff001ff03d = t640;
    *(uint8_t*)0x7fff001ff03c = t641;
    *(uint8_t*)0x7fff001ff03b = t642;
    *(uint8_t*)0x7fff001ff03a = t643;
    *(uint8_t*)0x7fff001ff039 = t644;
    *(uint64_t*)0x7fff001ff038 = v12026;

    // 0x181472e35: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001ff02f = t645;
    *(uint8_t*)0x7fff001ff02e = t646;
    *(uint8_t*)0x7fff001ff02d = t647;
    *(uint8_t*)0x7fff001ff02c = t648;
    *(uint8_t*)0x7fff001ff02b = t649;
    *(uint8_t*)0x7fff001ff02a = t650;
    *(uint8_t*)0x7fff001ff029 = t651;
    *(uint64_t*)0x7fff001ff028 = v12039;

    // 0x181472e44: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001ff027 = t652;
    *(uint8_t*)0x7fff001ff026 = t653;
    *(uint8_t*)0x7fff001ff025 = t654;
    *(uint8_t*)0x7fff001ff024 = t655;
    *(uint8_t*)0x7fff001ff023 = t656;
    *(uint8_t*)0x7fff001ff022 = t657;
    *(uint8_t*)0x7fff001ff021 = t658;
    *(uint64_t*)0x7fff001ff020 = v12052;

    // 0x181472e53: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001ff100 = v12065;

    // 0x181472e5f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001feff7 = t659;
    *(uint8_t*)0x7fff001feff6 = t660;
    *(uint8_t*)0x7fff001feff5 = t661;
    *(uint8_t*)0x7fff001feff4 = t662;
    *(uint8_t*)0x7fff001feff3 = t663;
    *(uint8_t*)0x7fff001feff2 = t664;
    *(uint8_t*)0x7fff001feff1 = t665;
    *(uint64_t*)0x7fff001feff0 = v12078;

    // 0x181472e6e: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fefe8 = v12091;

    // 0x181472e7d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001ff017 = t666;
    *(uint8_t*)0x7fff001ff016 = t667;
    *(uint8_t*)0x7fff001ff015 = t668;
    *(uint8_t*)0x7fff001ff014 = t669;
    *(uint8_t*)0x7fff001ff013 = t670;
    *(uint8_t*)0x7fff001ff012 = t671;
    *(uint8_t*)0x7fff001ff011 = t672;
    *(uint64_t*)0x7fff001ff010 = v12104;

    // 0x181472e8c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001ff06f = t673;
    *(uint8_t*)0x7fff001ff06e = t674;
    *(uint8_t*)0x7fff001ff06d = t675;
    *(uint8_t*)0x7fff001ff06c = t676;
    *(uint8_t*)0x7fff001ff06b = t677;
    *(uint8_t*)0x7fff001ff06a = t678;
    *(uint8_t*)0x7fff001ff069 = t679;
    *(uint64_t*)0x7fff001ff068 = v12117;

    // 0x181472e9b: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fefe0 = v12130;

    // 0x181472eaa: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fefbf = v10264;
    *(uint8_t*)0x7fff001fefbe = v10265;
    *(uint8_t*)0x7fff001fefbd = v10266;
    *(uint8_t*)0x7fff001fefbc = v10267;
    *(uint8_t*)0x7fff001fefbb = v10268;
    *(uint8_t*)0x7fff001fefba = v10269;
    *(uint8_t*)0x7fff001fefb9 = v10270;
    *(uint64_t*)0x7fff001fefb8 = v12143;

    // 0x181472eb9: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001ff048 = v12156;

    // 0x181472ec8: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v12169;

    // 0x181472ed7: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001ff018 = v12182;

    // 0x181472ee6: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001ff040 = 0x1a1a8075;

    // 0x181472f00: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001feff8 = v12215;

    // 0x181472f17: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001ff138 = v11267;

    // 0x181472f1b: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001ff000 = v12245;

    // 0x181472f2f: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001ff008 = 0xa68068d;

    // 0x181472f3c: cmp rax, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x181472f5d: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v12335;

    // 0x181472f73: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12206;

    // 0x181472f7f: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001ff090 = v12357;

    // 0x181472f96: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v12422;

    // 0x181472fa8: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001ff080 = v12366;

    // 0x181472fe3: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xf1;
    *(uint64_t*)0x7fff001feef8 = v10980;

    // 0x181473009: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147301d: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147302c: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x239;

    // 0x181473040: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147305b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001ff0c8 = v12756;

    // 0x181473097: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814730a5: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814730bb: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814730ca: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814730e6: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814730f3: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473100: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x3e3;

    // 0x181473113: mov qword ptr [rbp - 0x218], r11
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v13066;

    // 0x181473125: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v13088;

    // 0x18147313e: cmp rax, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = v13112;

    // 0x181473165: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13150;

    // 0x181473188: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v13190;

    // 0x181473191: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v13208;

    // 0x18147319b: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13221;

    // 0x1814731eb: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v13304;

    // 0x1814731f8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v13253;

    // 0x18147324c: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473263: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473273: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001ff108 = 0x0;

    // 0x181473276: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x318;

    // 0x18147328d: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814732aa: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001ff0d0 = v13622;

    // 0x1814732ae: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001ff0a8 = v13274;

    // 0x1814732ec: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814732f8: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473310: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147331f: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147333f: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147334d: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473356: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x2d6;

    // 0x181473378: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v13969;

    // 0x18147338a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x16;
    *(uint8_t*)0x7fff001ff0d1 = 0xb3;
    *(uint64_t*)0x7fff001ff0d0 = v13991;

    // 0x1814733a3: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814733c9: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14059;

    // 0x1814733df: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001ff128 = v13949;

    // 0x1814733fd: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xf0;
    *(uint64_t*)0x7fff001fef50 = v14141;

    // 0x181473407: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001ff108 = v14111;

    // 0x18147345c: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473467: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473481: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x19e;

    // 0x181473495: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814734b2: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001ff0d8 = v14458;

    // 0x1814734e5: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814734f1: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473506: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473515: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147353a: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473548: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473553: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x677;

    // 0x181473575: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14789;

    // 0x181473587: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x33;
    *(uint8_t*)0x7fff001ff0d9 = 0xb9;
    *(uint64_t*)0x7fff001ff0d8 = v14811;

    // 0x1814735a0: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814735b5: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v14873;

    // 0x1814735d2: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14906;

    // 0x1814735db: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v14924;

    // 0x1814735e5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14937;

    // 0x181473617: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v14967;

    // 0x181473633: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x7f;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x1f;
    *(uint8_t*)0x7fff001fef79 = 0xf0;
    *(uint64_t*)0x7fff001fef78 = v15027;

    // 0x18147367e: mov dword ptr [rbp - 0xf0], r9d
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x181473695: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147369f: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814736b8: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001ff118 = 0x0;

    // 0x1814736be: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814736c9: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001ff060 = v15279;

    // 0x1814736db: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814736fd: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001ff0e0 = v15373;

    // 0x181473701: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14779;

    // 0x18147372e: cmp word ptr [rbp - 0xf0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147373d: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473753: test dword ptr [rbp - 0xe0], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147376a: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473775: cmp word ptr [rbp - 0x28], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181473783: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147379e: cmp r8w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814737ac: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814737ce: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x1e;
    *(uint8_t*)0x7fff001ff0e1 = 0x93;
    *(uint64_t*)0x7fff001ff0e0 = v15739;

    // 0x1814737d6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v15757;

    // 0x1814737f2: cmp rax, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = v15781;

    // 0x181473804: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v15813;

    // 0x181473817: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v15841;

    // 0x181473862: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fef8f = 0x7f;
    *(uint8_t*)0x7fff001fef8e = 0x57;
    *(uint8_t*)0x7fff001fef8d = 0xb1;
    *(uint8_t*)0x7fff001fef8c = 0x5f;
    *(uint8_t*)0x7fff001fef8b = 0x49;
    *(uint8_t*)0x7fff001fef8a = 0x57;
    *(uint8_t*)0x7fff001fef89 = 0x40;
    *(uint64_t*)0x7fff001fef88 = v15909;

    // 0x181473874: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001ff057 = 0x97;
    *(uint8_t*)0x7fff001ff056 = 0x1d;
    *(uint8_t*)0x7fff001ff055 = 0x21;
    *(uint8_t*)0x7fff001ff054 = 0x49;
    *(uint8_t*)0x7fff001ff053 = 0xb;
    *(uint8_t*)0x7fff001ff052 = 0x26;
    *(uint8_t*)0x7fff001ff051 = 0xc;
    *(uint64_t*)0x7fff001ff050 = v15939;

    // 0x18147389a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1fe6913147c31a39;

    // 0x1814738ad: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1fe6913147c31a3a;

    // 0x181473928: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001ff077 = t680;
    *(uint8_t*)0x7fff001ff076 = t681;
    *(uint8_t*)0x7fff001ff075 = t682;
    *(uint8_t*)0x7fff001ff074 = t683;
    *(uint8_t*)0x7fff001ff073 = t684;
    *(uint8_t*)0x7fff001ff072 = t685;
    *(uint8_t*)0x7fff001ff071 = t686;
    *(uint64_t*)0x7fff001ff070 = v16119;

    // 0x18147396e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v16199;

    // 0x1814739b1: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fef9f = t694;
    *(uint8_t*)0x7fff001fef9e = t695;
    *(uint8_t*)0x7fff001fef9d = t696;
    *(uint8_t*)0x7fff001fef9c = t697;
    *(uint8_t*)0x7fff001fef9b = t698;
    *(uint8_t*)0x7fff001fef9a = t699;
    *(uint8_t*)0x7fff001fef99 = t700;
    *(uint64_t*)0x7fff001fef98 = v16279;

    // 0x1814739bd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001ff118 = v16299;

    // 0x1814739e3: and ecx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x1814739e8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001ff13f = t702;
    *(uint8_t*)0x7fff001ff13e = t703;
    *(uint8_t*)0x7fff001ff13d = t704;
    *(uint8_t*)0x7fff001ff13c = t705;
    *(uint8_t*)0x7fff001ff13b = t706;
    *(uint8_t*)0x7fff001ff13a = t707;
    *(uint8_t*)0x7fff001ff139 = t708;
    *(uint64_t*)0x7fff001ff138 = v16352;

    // 0x181473aa3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff120 = v16587;

    // 0x181473ada: mov qword ptr [r10 + rbx], rcx
    *(uint64_t*)0x7fff001ff078 = v16642;

    // 0x181473b34: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fefa7 = 0x7c;
    *(uint8_t*)0x7fff001fefa6 = 0x3f;
    *(uint8_t*)0x7fff001fefa5 = 0xb7;
    *(uint8_t*)0x7fff001fefa4 = 0x7f;
    *(uint8_t*)0x7fff001fefa3 = 0x41;
    *(uint8_t*)0x7fff001fefa2 = 0xf4;
    *(uint8_t*)0x7fff001fefa1 = 0xe5;
    *(uint64_t*)0x7fff001fefa0 = v16751;

    // 0x181473c42: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v17055;

    // 0x181473c6a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v17107;

    // 0x181473c9d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001ff037 = 0x90;
    *(uint8_t*)0x7fff001ff036 = 0x49;
    *(uint8_t*)0x7fff001ff035 = 0x96;
    *(uint8_t*)0x7fff001ff034 = 0x98;
    *(uint8_t*)0x7fff001ff033 = 0x63;
    *(uint8_t*)0x7fff001ff032 = 0xcd;
    *(uint8_t*)0x7fff001ff031 = 0xdb;
    *(uint64_t*)0x7fff001ff030 = v17176;

    // 0x181473e15: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001ff06f = t709;
    *(uint8_t*)0x7fff001ff06e = t710;
    *(uint8_t*)0x7fff001ff06d = t711;
    *(uint8_t*)0x7fff001ff06c = t712;
    *(uint8_t*)0x7fff001ff06b = t713;
    *(uint8_t*)0x7fff001ff06a = t714;
    *(uint8_t*)0x7fff001ff069 = t715;
    *(uint64_t*)0x7fff001ff068 = v17624;

    // 0x181473e21: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v17645;

    // 0x181473e2b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v17564;

    // 0x181473e38: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v17610;

    // 0x181473e41: cmp qword ptr [rbp - 0x1a0], 0
    *(bytes<0>*)<sym> = v16751;

    // 0x181473e52: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff120 = v17715;

    // 0x181473e97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001ff03f = t716;
    *(uint8_t*)0x7fff001ff03e = t717;
    *(uint8_t*)0x7fff001ff03d = t718;
    *(uint8_t*)0x7fff001ff03c = t719;
    *(uint8_t*)0x7fff001ff03b = t720;
    *(uint8_t*)0x7fff001ff03a = t721;
    *(uint8_t*)0x7fff001ff039 = t722;
    *(uint64_t*)0x7fff001ff038 = v17799;

    // 0x181473eb3: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v17683;

    // 0x181473eea: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001ff02f = t723;
    *(uint8_t*)0x7fff001ff02e = t724;
    *(uint8_t*)0x7fff001ff02d = t725;
    *(uint8_t*)0x7fff001ff02c = t726;
    *(uint8_t*)0x7fff001ff02b = t727;
    *(uint8_t*)0x7fff001ff02a = t728;
    *(uint8_t*)0x7fff001ff029 = t729;
    *(uint64_t*)0x7fff001ff028 = v17884;

    // 0x181473f49: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001ff0bf = 0xda;
    *(uint8_t*)0x7fff001ff0be = 0x10;
    *(uint8_t*)0x7fff001ff0bd = 0x6d;
    *(uint8_t*)0x7fff001ff0bc = 0xb3;
    *(uint8_t*)0x7fff001ff0bb = 0x9e;
    *(uint8_t*)0x7fff001ff0ba = 0xd9;
    *(uint8_t*)0x7fff001ff0b9 = 0x88;
    *(uint64_t*)0x7fff001ff0b8 = v17999;

    // 0x181473fdd: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001ff01f = t730;
    *(uint8_t*)0x7fff001ff01e = t731;
    *(uint8_t*)0x7fff001ff01d = t732;
    *(uint8_t*)0x7fff001ff01c = t733;
    *(uint8_t*)0x7fff001ff01b = t734;
    *(uint8_t*)0x7fff001ff01a = t735;
    *(uint8_t*)0x7fff001ff019 = t736;
    *(uint64_t*)0x7fff001ff018 = v18166;

    // 0x181473ffe: mov ecx, esi
    *(bytes<0>*)<sym> = t737;

    // 0x181474000: and ecx, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x181474016: and esi, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x18147401c: mov r9d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x18147401f: and r9d, 7
    *(bytes<0>*)<sym> = t741;

    // 0x181474023: lea esi, [r9 + rsi*8]
    *(bytes<0>*)<sym> = t742;

    // 0x181474027: and eax, 0x3c00000
    *(bytes<0>*)<sym> = t743;

    // 0x18147402c: or eax, esi
    *(bytes<0>*)<sym> = t744;

    // 0x18147402e: shl ecx, 3
    *(bytes<0>*)<sym> = t745;

    // 0x181474035: cmp rsi, rcx
    *(bytes<0>*)<sym> = t746;

    // 0x181474038: adc eax, 0
    *(bytes<0>*)<sym> = t747;

    // 0x18147409b: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v18391;

    // 0x1814740d9: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001ff13f = t748;
    *(uint8_t*)0x7fff001ff13e = t749;
    *(uint8_t*)0x7fff001ff13d = t750;
    *(uint8_t*)0x7fff001ff13c = t751;
    *(uint8_t*)0x7fff001ff13b = t752;
    *(uint8_t*)0x7fff001ff13a = t753;
    *(uint8_t*)0x7fff001ff139 = t754;
    *(uint64_t*)0x7fff001ff138 = v18451;

    // 0x181474187: movzx eax, dl
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x181474194: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff107 = t757;
    *(uint8_t*)0x7fff001ff106 = t758;
    *(uint8_t*)0x7fff001ff105 = t759;
    *(uint8_t*)0x7fff001ff104 = t760;
    *(uint8_t*)0x7fff001ff103 = t761;
    *(uint8_t*)0x7fff001ff102 = t762;
    *(uint8_t*)0x7fff001ff101 = t763;
    *(uint64_t*)0x7fff001ff100 = v18649;

    // 0x1814741dc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff117 = t764;
    *(uint8_t*)0x7fff001ff116 = t765;
    *(uint8_t*)0x7fff001ff115 = t766;
    *(uint8_t*)0x7fff001ff114 = t767;
    *(uint8_t*)0x7fff001ff113 = t768;
    *(uint8_t*)0x7fff001ff112 = t769;
    *(uint8_t*)0x7fff001ff111 = t770;
    *(uint64_t*)0x7fff001ff110 = v18702;

    // 0x1814741fa: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff11f = t771;
    *(uint8_t*)0x7fff001ff11e = t772;
    *(uint8_t*)0x7fff001ff11d = t773;
    *(uint8_t*)0x7fff001ff11c = t774;
    *(uint8_t*)0x7fff001ff11b = t775;
    *(uint8_t*)0x7fff001ff11a = t776;
    *(uint8_t*)0x7fff001ff119 = t777;
    *(uint64_t*)0x7fff001ff118 = v18751;

    // 0x181474242: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v18827;

    // 0x181474269: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v18862;

    // 0x1814742a2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001ff127 = t778;
    *(uint8_t*)0x7fff001ff126 = t779;
    *(uint8_t*)0x7fff001ff125 = t780;
    *(uint8_t*)0x7fff001ff124 = t781;
    *(uint8_t*)0x7fff001ff123 = t782;
    *(uint8_t*)0x7fff001ff122 = t783;
    *(uint8_t*)0x7fff001ff121 = t784;
    *(uint64_t*)0x7fff001ff120 = v18899;

    // 0x1814742b1: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001ff09f = t785;
    *(uint8_t*)0x7fff001ff09e = t786;
    *(uint8_t*)0x7fff001ff09d = t787;
    *(uint8_t*)0x7fff001ff09c = t788;
    *(uint8_t*)0x7fff001ff09b = t789;
    *(uint8_t*)0x7fff001ff09a = t790;
    *(uint8_t*)0x7fff001ff099 = t791;
    *(uint64_t*)0x7fff001ff098 = v18926;

    // 0x1814742db: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v18947;

    // 0x181474306: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v19022;

    // 0x181474321: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v19064;

    // 0x18147432b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v19083;

    // 0x181474347: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001ff130 = v19143;

    // 0x181474358: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001ff0f0 = v19177;

    // 0x18147435f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001ff128 = v19198;

    // 0x18147436d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v19232;

    // 0x18147437e: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v19247;

    // 0x181474394: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v19286;

    // 0x1814743a6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v19315;

    // 0x181474400: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff107 = t792;
    *(uint8_t*)0x7fff001ff106 = t793;
    *(uint8_t*)0x7fff001ff105 = t794;
    *(uint8_t*)0x7fff001ff104 = t795;
    *(uint8_t*)0x7fff001ff103 = t796;
    *(uint8_t*)0x7fff001ff102 = t797;
    *(uint8_t*)0x7fff001ff101 = t798;
    *(uint64_t*)0x7fff001ff100 = v19463;

    // 0x18147441b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v19495;

    // 0x18147441f: and qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = 0x0;

    // 0x181474423: and qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = 0x0;

    // 0x18147443f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x9e;
    *(uint8_t*)0x7fff001ff072 = 0xb;
    *(uint8_t*)0x7fff001ff071 = 0xf8;
    *(uint64_t*)0x7fff001ff070 = v19589;

    // 0x18147444f: cmp qword ptr [rbp - 0x180], rbx
    *(bytes<0>*)<sym> = v14779;

    // 0x181474462: cmp rdx, r11
    *(bytes<0>*)<sym> = v19633;

    // 0x181474468: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint32_t*)0x7fff001ff0a0 = 0x0;

    // 0x181474470: cmp rdx, rbx
    *(bytes<0>*)<sym> = v19633;

    // 0x181474478: cmp rsi, r13
    *(bytes<0>*)<sym> = v19495;

    // 0x181474480: cmp qword ptr [rbp - 0x98], r8
    *(bytes<0>*)<sym> = v13274;

    // 0x18147448a: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint32_t*)0x7fff001ff0b0 = 0x0;

    // 0x181474493: cmp rdi, r8
    *(bytes<0>*)<sym> = v19554;

    // 0x1814744b2: cmp r14, r12
    *(bytes<0>*)<sym> = v19575;

    // 0x1814744b8: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint32_t*)0x7fff001ff0c8 = 0x0;

    // 0x1814744da: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x4f;
    *(uint8_t*)0x7fff001ff0aa = 0x5;
    *(uint8_t*)0x7fff001ff0a9 = 0xfc;
    *(uint64_t*)0x7fff001ff0a8 = v19774;

    // 0x1814744e3: cmp r9, rdi
    *(bytes<0>*)<sym> = v19582;

    // 0x181474515: cmp r12, qword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = v19826;

    // 0x181474537: cmp r8, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v19864;

    // 0x18147454f: cmp r10, r14
    *(bytes<0>*)<sym> = v19568;

    // 0x181474562: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x181474567: cmp r12, qword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = v19826;

    // 0x181474591: mov dword ptr [r9 + rdi], edx
    *(uint32_t*)0x7fff001ff078 = 0x781e9335;

    // 0x181474595: cmp r8, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v19864;

    // 0x1814745b1: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001ff07f = 0x7f;
    *(uint8_t*)0x7fff001ff07e = 0x57;
    *(uint8_t*)0x7fff001ff07d = 0xb1;
    *(uint8_t*)0x7fff001ff07c = 0x5f;
    *(uint8_t*)0x7fff001ff07b = 0x49;
    *(uint8_t*)0x7fff001ff07a = 0x57;
    *(uint8_t*)0x7fff001ff079 = 0x40;
    *(uint64_t*)0x7fff001ff078 = v19987;

    // 0x1814745b5: cmp r10, qword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = v19568;

    // 0x1814745ca: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001ff15f = t799;
    *(uint8_t*)0x7fff001ff15e = t800;
    *(uint8_t*)0x7fff001ff15d = t801;
    *(uint8_t*)0x7fff001ff15c = t802;
    *(uint8_t*)0x7fff001ff15b = t803;
    *(uint8_t*)0x7fff001ff15a = t804;
    *(uint8_t*)0x7fff001ff159 = t805;
    *(uint64_t*)0x7fff001ff158 = v20010;

    // 0x1814745d5: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001ff197 = t806;
    *(uint8_t*)0x7fff001ff196 = t807;
    *(uint8_t*)0x7fff001ff195 = t808;
    *(uint8_t*)0x7fff001ff194 = t809;
    *(uint8_t*)0x7fff001ff193 = t810;
    *(uint8_t*)0x7fff001ff192 = t811;
    *(uint8_t*)0x7fff001ff191 = t812;
    *(uint64_t*)0x7fff001ff190 = v20023;

    // 0x1814745e1: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001ff1d7 = t813;
    *(uint8_t*)0x7fff001ff1d6 = t814;
    *(uint8_t*)0x7fff001ff1d5 = t815;
    *(uint8_t*)0x7fff001ff1d4 = t816;
    *(uint8_t*)0x7fff001ff1d3 = t817;
    *(uint8_t*)0x7fff001ff1d2 = t818;
    *(uint8_t*)0x7fff001ff1d1 = t819;
    *(uint64_t*)0x7fff001ff1d0 = v20036;

    // 0x1814745ed: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001ff1df = t820;
    *(uint8_t*)0x7fff001ff1de = t821;
    *(uint8_t*)0x7fff001ff1dd = t822;
    *(uint8_t*)0x7fff001ff1dc = t823;
    *(uint8_t*)0x7fff001ff1db = t824;
    *(uint8_t*)0x7fff001ff1da = t825;
    *(uint8_t*)0x7fff001ff1d9 = t826;
    *(uint64_t*)0x7fff001ff1d8 = v20049;

    // 0x1814745fc: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v20062;

    // 0x181474608: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001ff1ff = t827;
    *(uint8_t*)0x7fff001ff1fe = t828;
    *(uint8_t*)0x7fff001ff1fd = t829;
    *(uint8_t*)0x7fff001ff1fc = t830;
    *(uint8_t*)0x7fff001ff1fb = t831;
    *(uint8_t*)0x7fff001ff1fa = t832;
    *(uint8_t*)0x7fff001ff1f9 = t833;
    *(uint64_t*)0x7fff001ff1f8 = v20075;

    // 0x181474614: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001ff217 = t834;
    *(uint8_t*)0x7fff001ff216 = t835;
    *(uint8_t*)0x7fff001ff215 = t836;
    *(uint8_t*)0x7fff001ff214 = t837;
    *(uint8_t*)0x7fff001ff213 = t838;
    *(uint8_t*)0x7fff001ff212 = t839;
    *(uint8_t*)0x7fff001ff211 = t840;
    *(uint64_t*)0x7fff001ff210 = v20088;

    // 0x181474620: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001ff227 = t841;
    *(uint8_t*)0x7fff001ff226 = t842;
    *(uint8_t*)0x7fff001ff225 = t843;
    *(uint8_t*)0x7fff001ff224 = t844;
    *(uint8_t*)0x7fff001ff223 = t845;
    *(uint8_t*)0x7fff001ff222 = t846;
    *(uint8_t*)0x7fff001ff221 = t847;
    *(uint64_t*)0x7fff001ff220 = v20101;

    // 0x181474635: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint64_t*)0x7fff001ff278 = v20122;

    // 0x18147463d: cmp qword ptr [rbp - 0x98], 0x4f05fc7b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181474652: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint64_t*)0x7fff001ff290 = v20151;

    // 0x18147480b: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff2cf = t848;
    *(uint8_t*)0x7fff001ff2ce = t849;
    *(uint8_t*)0x7fff001ff2cd = t850;
    *(uint8_t*)0x7fff001ff2cc = t851;
    *(uint8_t*)0x7fff001ff2cb = t852;
    *(uint8_t*)0x7fff001ff2ca = t853;
    *(uint8_t*)0x7fff001ff2c9 = t854;
    *(uint64_t*)0x7fff001ff2c8 = v20663;

    // 0x1814748a0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff2f7 = 0xf3;
    *(uint8_t*)0x7fff001ff2f6 = 0xed;
    *(uint8_t*)0x7fff001ff2f5 = 0x7d;
    *(uint8_t*)0x7fff001ff2f4 = 0x5;
    *(uint8_t*)0x7fff001ff2f3 = 0xfc;
    *(uint8_t*)0x7fff001ff2f2 = 0xfd;
    *(uint8_t*)0x7fff001ff2f1 = 0x8c;
    *(uint64_t*)0x7fff001ff2f0 = v20816;

    // 0x1814748c3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff2ff = 0x11;
    *(uint8_t*)0x7fff001ff2fe = 0x5;
    *(uint8_t*)0x7fff001ff2fd = 0xf5;
    *(uint8_t*)0x7fff001ff2fc = 0x10;
    *(uint8_t*)0x7fff001ff2fb = 0xc9;
    *(uint8_t*)0x7fff001ff2fa = 0x84;
    *(uint8_t*)0x7fff001ff2f9 = 0x49;
    *(uint64_t*)0x7fff001ff2f8 = v20843;

    // 0x1814748e6: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff307 = 0xfc;
    *(uint8_t*)0x7fff001ff306 = 0x6e;
    *(uint8_t*)0x7fff001ff305 = 0xd1;
    *(uint8_t*)0x7fff001ff304 = 0x2d;
    *(uint8_t*)0x7fff001ff303 = 0xf0;
    *(uint8_t*)0x7fff001ff302 = 0x21;
    *(uint8_t*)0x7fff001ff301 = 0x43;
    *(uint64_t*)0x7fff001ff300 = v20870;

    // 0x181474913: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001ff30f = 0x3f;
    *(uint8_t*)0x7fff001ff30e = 0xfd;
    *(uint8_t*)0x7fff001ff30d = 0xd0;
    *(uint8_t*)0x7fff001ff30c = 0x68;
    *(uint8_t*)0x7fff001ff30b = 0xb1;
    *(uint8_t*)0x7fff001ff30a = 0x67;
    *(uint8_t*)0x7fff001ff309 = 0x5e;
    *(uint64_t*)0x7fff001ff308 = v20913;

    // 0x1803b64cf: call 0x180390039
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x1;
    *(uint8_t*)0x7fff001ff153 = 0x80;
    *(uint8_t*)0x7fff001ff152 = 0x3b;
    *(uint8_t*)0x7fff001ff151 = 0x64;
    *(uint64_t*)0x7fff001ff150 = 0x1803b64d4;
```
