# Devirtualized pseudocode — chain driver_1403fe547

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fe547` |
| seed | `0x45c574dc519ded1f` |
| insns_emulated | `3586` |
| expected_insns | `1040` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b6d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6243 |
| stmts after lifting | 2335 |
| constant-only writes before fold | 1379 |
| constant-only writes after fold  | 1379 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 738 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x140331e30
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b6d6
```

## CSE common sub-expressions

```
    t1 = (v3189 * v3037)
    t2 = (v3206 * v3037)
    t3 = (v5092 ^ v5088)
    t4 = (v5094 * v5088)
    t5 = (v5105 >> 0x3c)
    t6 = (v5114 >> 0x20)
    t7 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
    t8 = (v5132 ^ v5130)
    t9 = (v5136 * v5130)
   t10 = (v5147 >> 0x3c)
   t11 = (v5156 >> 0x20)
   t12 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
   t13 = (v5123 ^ v5101)
   t14 = (v5172 * v5088)
   t15 = (v5165 ^ v5143)
   t16 = (v5183 * v5130)
   t17 = (v5179 ^ v5190)
   t18 = (v5201 ^ v5194)
   t19 = (v5212 ^ v5210)
   t20 = (v5214 * v5210)
   t21 = (v5225 >> 0x3c)
   t22 = (v5234 >> 0x20)
   t23 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
   t24 = (v5243 ^ v5221)
   t25 = (v5250 * v5210)
   t26 = (v5257 ^ v5190)
   t27 = (v5268 ^ v5261)
   t28 = (v5270 | v5203)
   t29 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
   t30 = (v5330 ^ v5328)
   t31 = (v5332 * v5328)
   t32 = (v5343 >> 0x3c)
   t33 = (v5352 >> 0x20)
   t34 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t35 = (v5361 ^ v5339)
   t36 = (v5383 * v5328)
   t37 = concat(0x0, (0x1 & ((v5324 == 1) ? 0x1 : 0x0)))
   t38 = (v5390 ^ v5190)
   t39 = concat(0x0, ((v5418 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5425)
   t41 = zext<?>(v5428)
   t42 = (v5451 ^ v5449)
   t43 = (v5453 * v5449)
   t44 = (v5464 >> 0x3c)
   t45 = (v5473 >> 0x20)
   t46 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t47 = (v5482 ^ v5460)
   t48 = (v5489 * v5449)
   t49 = (v5496 ^ v5190)
   t50 = (v5526 - v5518)
   t51 = (v5536 + v5528)
   t52 = (v5538 * v5436)
   t53 = (v5546 + v5518)
   t54 = (v5864 - v5592)
   t55 = (v6003 - v5592)
   t56 = (v6025 ^ v6021)
   t57 = (v6027 * v6021)
   t58 = (v6038 >> 0x3c)
   t59 = (v6047 >> 0x20)
   t60 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t61 = (v6063 + v6013)
   t62 = (v6056 ^ v6034)
   t63 = (v6073 * v6021)
   t64 = (v6086 ^ v6084)
   t65 = (v6088 * v6084)
   t66 = (v6099 >> 0x3c)
   t67 = (v6108 >> 0x20)
   t68 = (v6110 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
   t69 = (v6117 ^ v6095)
   t70 = (v6124 * v6084)
   t71 = (v6131 ^ v6080)
   t72 = (v6142 ^ v6135)
   t73 = (v6153 ^ v6151)
   t74 = (v6155 * v6151)
   t75 = (v6166 >> 0x3c)
   t76 = (v6175 >> 0x20)
   t77 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
   t78 = (v6184 ^ v6162)
   t79 = (v6191 * v6151)
   t80 = (v6198 ^ v6080)
   t81 = (v6211 ^ v6209)
   t82 = (v6213 * v6209)
   t83 = (v6224 >> 0x3c)
   t84 = (v6233 >> 0x20)
   t85 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
   t86 = (v6249 ^ v6202)
   t87 = (v6251 | v6144)
   t88 = (v6242 ^ v6220)
   t89 = (v6265 * v6209)
   t90 = (v6272 ^ v6080)
   t91 = (v6283 ^ v6276)
   t92 = (v6328 - v6320)
   t93 = (v6285 | v6258)
   t94 = concat(0x0, ((v6367 == 1) ? 0x1 : 0x0))
   t95 = (v6023 ^ v6371)
   t96 = (v6373 * v6371)
   t97 = (v6384 >> 0x3c)
   t98 = (v6393 >> 0x20)
   t99 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
  t100 = (v6402 ^ v6380)
  t101 = (v6416 * v6371)
  t102 = (v6423 ^ v6080)
  t103 = (v6434 - v5592)
  t104 = (v6468 + v6460)
  t105 = (v6320 + v2805)
  t106 = (v6494 + v6486)
  t107 = (v6542 - v6544)
  t108 = (v6546 + v6533)
  t109 = (v6562 + v6554)
  t110 = (v6572 | v5287)
  t111 = (v6564 * v6574)
  t112 = -(v6544)
  t113 = (v6587 - v6581)
  t114 = (v6544 + v6609)
  t115 = -(v6609)
  t116 = (v6696 - v6540)
  t117 = (v6698 - v6689)
  t118 = (v6714 + v6706)
  t119 = (v6771 - v6758)
  t120 = (v6787 + v6779)
  t121 = (v6716 - v6758)
  t122 = (v6805 + v6758)
  t123 = (v6841 + v6833)
  t124 = (v6894 * v6896)
  t125 = (v6885 | v6574)
  t126 = (v6909 * v6896)
  t127 = (v6917 * v6915)
  t128 = (v6919 + v6898)
  t129 = (v6911 * v6892)
  t130 = (v6954 * v6896)
  t131 = (v6896 * v6915)
  t132 = (v6956 + v6931)
  t133 = (v6946 + v6964)
  t134 = (v6984 + v6960)
  t135 = (v7002 + v6964)
  t136 = (v7041 + v7033)
  t137 = (v7139 * v6574)
  t138 = (v7187 - v7147)
  t139 = -(v7147)
  t140 = (v7171 - v7147)
  t141 = concat(extract<63:8>(v7346), 0x1)
  t142 = (v7419 + v3191)
  t143 = (v7444 * v7446)
  t144 = (v6902 * v7446)
  t145 = (v7458 * v7456)
  t146 = (v7460 + v7448)
  t147 = (v7452 * v7442)
  t148 = (v7476 * v7446)
  t149 = (v7446 * v7456)
  t150 = (v7486 + v7478)
  t151 = (v7478 + v3039)
  t152 = (v7488 + v7472)
  t153 = (v7496 + v7472)
  t154 = (v7528 + v7482)
  t155 = (v7665 * v7673)
  t156 = (v7655 + v7675)
  t157 = (v7681 - v7675)
  t158 = (v7705 - v7689)
  t159 = (v7729 + v7727)
  t160 = (v7747 + v7739)
  t161 = (v7784 + v5500)
  t162 = (v7792 * v7673)
  t163 = (v7639 - v7810)
  t164 = (v7802 + v7824)
  t165 = (v6427 + v7840)
  t166 = (v7842 + v7824)
  t167 = (v7870 + v7862)
  t168 = (v7888 + v7880)
  t169 = (v7989 * v7673)
  t170 = (v7979 - v7991)
  t171 = (v8003 + v7995)
  t172 = (v7987 + v8017)
  t173 = (v8045 + v8037)
  t174 = (v8067 + v8059)
  t175 = (v8089 + v7991)
  t176 = (v8137 + v8129)
  t177 = (v8139 + v6510)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2818)
  t263 = extract<55:48>(v2818)
  t264 = extract<47:40>(v2818)
  t265 = extract<39:32>(v2818)
  t266 = extract<31:24>(v2818)
  t267 = extract<23:16>(v2818)
  t268 = extract<15:8>(v2818)
  t269 = extract<63:56>(v2831)
  t270 = extract<55:48>(v2831)
  t271 = extract<47:40>(v2831)
  t272 = extract<39:32>(v2831)
  t273 = extract<31:24>(v2831)
  t274 = extract<23:16>(v2831)
  t275 = extract<15:8>(v2831)
  t276 = extract<63:56>(v2996)
  t277 = extract<55:48>(v2996)
  t278 = extract<47:40>(v2996)
  t279 = extract<39:32>(v2996)
  t280 = extract<31:24>(v2996)
  t281 = extract<23:16>(v2996)
  t282 = extract<15:8>(v2996)
  t283 = extract<63:56>(v3011)
  t284 = extract<55:48>(v3011)
  t285 = extract<47:40>(v3011)
  t286 = extract<39:32>(v3011)
  t287 = extract<31:24>(v3011)
  t288 = extract<23:16>(v3011)
  t289 = extract<15:8>(v3011)
  t290 = extract<63:56>(v3039)
  t291 = extract<55:48>(v3039)
  t292 = extract<47:40>(v3039)
  t293 = extract<39:32>(v3039)
  t294 = extract<31:24>(v3039)
  t295 = extract<23:16>(v3039)
  t296 = extract<15:8>(v3039)
  t297 = extract<63:56>(v3052)
  t298 = extract<55:48>(v3052)
  t299 = extract<47:40>(v3052)
  t300 = extract<39:32>(v3052)
  t301 = extract<31:24>(v3052)
  t302 = extract<23:16>(v3052)
  t303 = extract<15:8>(v3052)
  t304 = extract<63:56>(v3191)
  t305 = extract<55:48>(v3191)
  t306 = extract<47:40>(v3191)
  t307 = extract<39:32>(v3191)
  t308 = extract<31:24>(v3191)
  t309 = extract<23:16>(v3191)
  t310 = extract<15:8>(v3191)
  t311 = extract<63:56>(v3208)
  t312 = extract<55:48>(v3208)
  t313 = extract<47:40>(v3208)
  t314 = extract<39:32>(v3208)
  t315 = extract<31:24>(v3208)
  t316 = extract<23:16>(v3208)
  t317 = extract<15:8>(v3208)
  t318 = extract<63:56>(v3609)
  t319 = extract<55:48>(v3609)
  t320 = extract<47:40>(v3609)
  t321 = extract<39:32>(v3609)
  t322 = extract<31:24>(v3609)
  t323 = extract<23:16>(v3609)
  t324 = extract<15:8>(v3609)
  t325 = extract<63:56>(v4445)
  t326 = extract<55:48>(v4445)
  t327 = extract<47:40>(v4445)
  t328 = extract<39:32>(v4445)
  t329 = extract<31:24>(v4445)
  t330 = extract<23:16>(v4445)
  t331 = extract<15:8>(v4445)
  t332 = (v5403 - v5410)
  t333 = (0x1 & ((v5324 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v5424)
  t335 = (extract<31:0>(v5422) & v5425)
  t336 = extract<63:56>(v5429)
  t337 = extract<55:48>(v5429)
  t338 = extract<47:40>(v5429)
  t339 = extract<39:32>(v5429)
  t340 = extract<31:24>(v5428)
  t341 = extract<23:16>(v5428)
  t342 = extract<15:8>(v5428)
  t343 = extract<63:56>(v5500)
  t344 = extract<55:48>(v5500)
  t345 = extract<47:40>(v5500)
  t346 = extract<39:32>(v5500)
  t347 = extract<31:24>(v5500)
  t348 = extract<23:16>(v5500)
  t349 = extract<15:8>(v5500)
  t350 = extract<63:56>(v6510)
  t351 = extract<55:48>(v6510)
  t352 = extract<47:40>(v6510)
  t353 = extract<39:32>(v6510)
  t354 = extract<31:24>(v6510)
  t355 = extract<23:16>(v6510)
  t356 = extract<15:8>(v6510)
  t357 = extract<63:56>(v6668)
  t358 = extract<55:48>(v6668)
  t359 = extract<47:40>(v6668)
  t360 = extract<39:32>(v6668)
  t361 = extract<31:24>(v6668)
  t362 = extract<23:16>(v6668)
  t363 = extract<15:8>(v6668)
  t364 = extract<63:56>(v7333)
  t365 = extract<55:48>(v7333)
  t366 = extract<47:40>(v7333)
  t367 = extract<39:32>(v7333)
  t368 = extract<31:24>(v7333)
  t369 = extract<23:16>(v7333)
  t370 = extract<15:8>(v7333)
  t371 = extract<63:56>(v7346)
  t372 = extract<55:48>(v7346)
  t373 = extract<47:40>(v7346)
  t374 = extract<39:32>(v7346)
  t375 = extract<31:24>(v7346)
  t376 = extract<23:16>(v7346)
  t377 = extract<15:8>(v7346)
  t378 = extract<63:56>(v6866)
  t379 = extract<55:48>(v6866)
  t380 = extract<47:40>(v6866)
  t381 = extract<39:32>(v6866)
  t382 = extract<31:24>(v6866)
  t383 = extract<23:16>(v6866)
  t384 = extract<15:8>(v6866)
  t385 = extract<63:56>(v7099)
  t386 = extract<55:48>(v7099)
  t387 = extract<47:40>(v7099)
  t388 = extract<39:32>(v7099)
  t389 = extract<31:24>(v7099)
  t390 = extract<23:16>(v7099)
  t391 = extract<15:8>(v7099)
  t392 = extract<63:56>(v7307)
  t393 = extract<55:48>(v7307)
  t394 = extract<47:40>(v7307)
  t395 = extract<39:32>(v7307)
  t396 = extract<31:24>(v7307)
  t397 = extract<23:16>(v7307)
  t398 = extract<15:8>(v7307)
  t399 = extract<63:56>(v7423)
  t400 = extract<55:48>(v7423)
  t401 = extract<47:40>(v7423)
  t402 = extract<39:32>(v7423)
  t403 = extract<31:24>(v7423)
  t404 = extract<23:16>(v7423)
  t405 = extract<15:8>(v7423)
  t406 = extract<63:56>(v7618)
  t407 = extract<55:48>(v7618)
  t408 = extract<47:40>(v7618)
  t409 = extract<39:32>(v7618)
  t410 = extract<31:24>(v7618)
  t411 = extract<23:16>(v7618)
  t412 = extract<15:8>(v7618)
  t413 = extract<63:56>(v7763)
  t414 = extract<55:48>(v7763)
  t415 = extract<47:40>(v7763)
  t416 = extract<39:32>(v7763)
  t417 = extract<31:24>(v7763)
  t418 = extract<23:16>(v7763)
  t419 = extract<15:8>(v7763)
  t420 = extract<63:56>(v7902)
  t421 = extract<55:48>(v7902)
  t422 = extract<47:40>(v7902)
  t423 = extract<39:32>(v7902)
  t424 = extract<31:24>(v7902)
  t425 = extract<23:16>(v7902)
  t426 = extract<15:8>(v7902)
  t427 = extract<7:0>(v8213)
  t428 = (0x2 * extract<7:0>(v8213))
  t429 = (0x3 * extract<7:0>(v8213))
  t430 = (0x4 * extract<7:0>(v8213))
  t431 = (0x5 * extract<7:0>(v8213))
  t432 = (0x6 * extract<7:0>(v8213))
  t433 = (0x7 * extract<7:0>(v8213))
  t434 = (0x8 * extract<7:0>(v8213))
  t435 = (0x9 * extract<7:0>(v8213))
  t436 = (0xa * extract<7:0>(v8213))
  t437 = (0xb * extract<7:0>(v8213))
  t438 = (0xc * extract<7:0>(v8213))
  t439 = (0xd * extract<7:0>(v8213))
  t440 = (0xe * extract<7:0>(v8213))
  t441 = (0xf * extract<7:0>(v8213))
  t442 = (0x10 * extract<7:0>(v8213))
  t443 = (0x11 * extract<7:0>(v8213))
  t444 = (0x12 * extract<7:0>(v8213))
  t445 = (0x13 * extract<7:0>(v8213))
  t446 = (0x14 * extract<7:0>(v8213))
  t447 = (0x15 * extract<7:0>(v8213))
  t448 = (0x16 * extract<7:0>(v8213))
  t449 = (0x17 * extract<7:0>(v8213))
  t450 = (0x18 * extract<7:0>(v8213))
  t451 = (0x19 * extract<7:0>(v8213))
  t452 = (0x1a * extract<7:0>(v8213))
  t453 = (0x1b * extract<7:0>(v8213))
  t454 = (0x1c * extract<7:0>(v8213))
  t455 = (0x1d * extract<7:0>(v8213))
  t456 = (0x1e * extract<7:0>(v8213))
  t457 = (0x1f * extract<7:0>(v8213))
  t458 = (0x20 * extract<7:0>(v8213))
  t459 = (0x21 * extract<7:0>(v8213))
  t460 = (0x22 * extract<7:0>(v8213))
  t461 = (0x23 * extract<7:0>(v8213))
  t462 = (0x24 * extract<7:0>(v8213))
  t463 = (0x25 * extract<7:0>(v8213))
  t464 = (0x26 * extract<7:0>(v8213))
  t465 = (0x27 * extract<7:0>(v8213))
  t466 = (0x28 * extract<7:0>(v8213))
  t467 = (0x29 * extract<7:0>(v8213))
  t468 = (0x2a * extract<7:0>(v8213))
  t469 = (0x2b * extract<7:0>(v8213))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413e076e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14134c035: mov rbp, rsp
    rbp = v2783;

    // 0x14134c03f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14134c04a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14134c056: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14134c062: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14134c09f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14134c0c4: mov rdx, r11
    rdx = v2918;

    // 0x14134c0dd: imul rsi, rcx
    rsi = v2940;

    // 0x14134c0ed: mov rdx, rdi
    rdx = v2893;

    // 0x14134c0fa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14134c106: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14134c10e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14134c11d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14134c12c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14134c134: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14134c143: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14134c152: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x14134c1ae: sub rax, rsi
    rax = v3152;

    // 0x14134c1cc: imul rax, rcx
    rax = t1;

    // 0x14134c1e1: imul rax, rcx
    rax = t2;

    // 0x14134c1e5: mov rcx, rax
    rcx = v3208;

    // 0x14134c224: sub rax, rsi
    rax = v3276;

    // 0x14134c2b8: sub rax, r15
    rax = v3431;

    // 0x14134c30e: sub rax, r14
    rax = v3532;

    // 0x14134c322: mov rax, qword ptr [rbp - 0x18]
    rax = v3170;

    // 0x14134c339: mov rax, r13
    rax = v2872;

    // 0x14134c33c: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3191;

    // 0x14134c352: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3332;

    // 0x14134c363: mov r13, r11
    r13 = v2918;

    // 0x14134c36a: mov r11, rax
    r11 = v3607;

    // 0x14134c36d: mov rax, qword ptr [rbp - 0x20]
    rax = v3294;

    // 0x14134c384: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3361;

    // 0x14134c38b: add rax, r8
    rax = v3717;

    // 0x14134c395: add r15, r13
    r15 = v3665;

    // 0x14134c3ab: add rsi, r8
    rsi = v3717;

    // 0x14134c3b5: add r14, r13
    r14 = v3665;

    // 0x14134c400: mov rsi, rcx
    rsi = v3917;

    // 0x14134c424: imul rcx, rsi
    rcx = v3951;

    // 0x14134c45f: mov rdi, r13
    rdi = v3665;

    // 0x14134c46d: add rdi, rsi
    rdi = v4028;

    // 0x14134c474: sub rax, rsi
    rax = v4036;

    // 0x14134c489: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3024;

    // 0x14134c490: mov r10, r15
    r10 = v4087;

    // 0x14134c496: mov rax, r15
    rax = v4087;

    // 0x14134c4a7: mov r9, r11
    r9 = v4114;

    // 0x14134c4b5: add r9, r12
    r9 = v4127;

    // 0x14134c4bf: mov r8, rdi
    r8 = v4139;

    // 0x14134c4c6: add r8, r9
    r8 = v4131;

    // 0x14134c4de: add rsi, r8
    rsi = v4176;

    // 0x14134c4ea: add rbx, rbx
    rbx = v4188;

    // 0x14134c4ed: mov r8, rsi
    r8 = v4178;

    // 0x14134c4f0: sub r8, rbx
    r8 = v4203;

    // 0x14134c4fd: mov rdx, rsi
    rdx = v4178;

    // 0x14134c506: mov r13, qword ptr [rbp - 0x30]
    r13 = v3684;

    // 0x14134c537: mov rax, r15
    rax = v4087;

    // 0x14134c549: mov rdi, rcx
    rdi = v4169;

    // 0x14134c57b: mov rax, qword ptr [rbp - 0x28]
    rax = v2918;

    // 0x14134c57f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3577;

    // 0x14134c583: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3609;

    // 0x14134c5a7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2844;

    // 0x14134c5be: mov rax, qword ptr [rbp - 0xa8]
    rax = v2893;

    // 0x14134c5e7: sub rdx, rcx
    rdx = v4547;

    // 0x14134c5f7: lea rax, [rdi + rcx]
    rax = v4481;

    // 0x14134c605: mov rsi, r15
    rsi = v4087;

    // 0x14134c608: xor rsi, rdx
    rsi = v4579;

    // 0x14134c60f: mov rcx, rsi
    rcx = v4590;

    // 0x14134c616: mov rdi, rsi
    rdi = v4590;

    // 0x14134c624: add r14, rax
    r14 = v4577;

    // 0x14134c62e: mov r10, rdi
    r10 = v4638;

    // 0x14134c63b: mov rsi, r15
    rsi = v4087;

    // 0x14134c63e: xor rsi, rax
    rsi = v4644;

    // 0x14134c645: mov rcx, rsi
    rcx = v4655;

    // 0x14134c64c: mov rdx, rsi
    rdx = v4655;

    // 0x14134c660: mov r8, r15
    r8 = v4087;

    // 0x14134c663: xor r8, rdi
    r8 = v4684;

    // 0x14134c66a: mov rcx, r8
    rcx = v4695;

    // 0x14134c671: mov r9, r8
    r9 = v4695;

    // 0x14134c6c6: mov r8, r15
    r8 = v4087;

    // 0x14134c6c9: xor r8, rsi
    r8 = v4810;

    // 0x14134c6d0: mov rcx, r8
    rcx = v4821;

    // 0x14134c6d7: mov r9, r8
    r9 = v4821;

    // 0x14134c6e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x14134c6e5: mov r10, qword ptr [rbp - 0x20]
    r10 = v3688;

    // 0x14134c6e9: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3719;

    // 0x14134c6f4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3738;

    // 0x14134c6f8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3757;

    // 0x14134c6ff: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3776;

    // 0x14134c73e: xor r15, rdi
    r15 = v4947;

    // 0x14134c745: mov rcx, r15
    rcx = v4956;

    // 0x14134c74c: mov r9, r15
    r9 = v4956;

    // 0x14134c756: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3842;

    // 0x14134c75a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3885;

    // 0x14134c76a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3795;

    // 0x14134c76e: mov r11, qword ptr [rbp - 0x50]
    r11 = v3814;

    // 0x14134c7a0: mov rbx, rcx
    rbx = v5068;

    // 0x14134c7b1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3039;

    // 0x14134c7b8: mov r8, rdx
    r8 = v5090;

    // 0x14134c7bb: xor r8, rdi
    r8 = t3;

    // 0x14134c7be: imul r8, rdi
    r8 = t4;

    // 0x14134c7c2: mov rcx, r8
    rcx = v5101;

    // 0x14134c7c5: shr rcx, 0x3c
    rcx = t5;

    // 0x14134c7c9: mov rsi, r8
    rsi = v5101;

    // 0x14134c7cc: shr rsi, 0x20
    rsi = t6;

    // 0x14134c7d0: shr rsi, cl
    rsi = t7;

    // 0x14134c7dd: mov r10, rdx
    r10 = v5090;

    // 0x14134c7e0: mov r11, rdx
    r11 = v5090;

    // 0x14134c7e3: xor r10, r9
    r10 = t8;

    // 0x14134c7e6: imul r10, r9
    r10 = t9;

    // 0x14134c7ea: mov rcx, r10
    rcx = v5143;

    // 0x14134c7ed: shr rcx, 0x3c
    rcx = t10;

    // 0x14134c7f1: mov rdx, r10
    rdx = v5143;

    // 0x14134c7f4: shr rdx, 0x20
    rdx = t11;

    // 0x14134c7f8: shr rdx, cl
    rdx = t12;

    // 0x14134c7fb: xor rsi, r8
    rsi = t13;

    // 0x14134c7fe: imul rsi, rdi
    rsi = t14;

    // 0x14134c802: xor rdx, r10
    rdx = t15;

    // 0x14134c805: imul rdx, r9
    rdx = t16;

    // 0x14134c809: xor rsi, rdx
    rsi = t17;

    // 0x14134c816: xor rdi, rsi
    rdi = t18;

    // 0x14134c823: mov r8, r11
    r8 = v5134;

    // 0x14134c826: xor r8, rsi
    r8 = t19;

    // 0x14134c829: imul r8, rsi
    r8 = t20;

    // 0x14134c82d: mov rcx, r8
    rcx = v5221;

    // 0x14134c830: shr rcx, 0x3c
    rcx = t21;

    // 0x14134c834: mov r9, r8
    r9 = v5221;

    // 0x14134c837: shr r9, 0x20
    r9 = t22;

    // 0x14134c83b: shr r9, cl
    r9 = t23;

    // 0x14134c83e: xor r9, r8
    r9 = t24;

    // 0x14134c841: imul r9, rsi
    r9 = t25;

    // 0x14134c845: xor r9, rdx
    r9 = t26;

    // 0x14134c852: xor rcx, r9
    rcx = t27;

    // 0x14134c859: mov r15, r12
    r15 = v4490;

    // 0x14134c85f: mov r12, qword ptr [rbp - 0x78]
    r12 = v3917;

    // 0x14134c874: sub r9, rax
    r9 = v5305;

    // 0x14134c877: imul r9, rsi
    r9 = v5307;

    // 0x14134c87b: or rcx, rdi
    rcx = t28;

    // 0x14134c87e: sete bl
    rbx = t29;

    // 0x14134c88b: mov rdi, r11
    rdi = v5134;

    // 0x14134c88e: xor rdi, rsi
    rdi = t30;

    // 0x14134c891: imul rdi, rsi
    rdi = t31;

    // 0x14134c895: mov rcx, rdi
    rcx = v5339;

    // 0x14134c898: shr rcx, 0x3c
    rcx = t32;

    // 0x14134c89c: mov r8, rdi
    r8 = v5339;

    // 0x14134c89f: shr r8, 0x20
    r8 = t33;

    // 0x14134c8a3: shr r8, cl
    r8 = t34;

    // 0x14134c8a6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4048;

    // 0x14134c8aa: mov r10, qword ptr [rbp - 0x58]
    r10 = v4233;

    // 0x14134c8b2: xor r8, rdi
    r8 = t35;

    // 0x14134c8b5: imul r8, rsi
    r8 = t36;

    // 0x14134c8b9: mov rdi, r12
    rdi = v5285;

    // 0x14134c8bc: and dil, bl
    rdi = t37;

    // 0x14134c8bf: xor r8, rdx
    r8 = t38;

    // 0x14134c8d4: sete sil
    rsi = t39;

    // 0x14134c8d8: movzx ecx, dil
    rcx = t40;

    // 0x14134c8dc: and esi, ecx
    rsi = t41;

    // 0x14134c8de: mov r10, rsi
    r10 = v5429;

    // 0x14134c8ef: mov rdi, r11
    rdi = v5134;

    // 0x14134c8f2: xor rdi, rsi
    rdi = t42;

    // 0x14134c8f5: imul rdi, rsi
    rdi = t43;

    // 0x14134c8f9: mov rcx, rdi
    rcx = v5460;

    // 0x14134c8fc: shr rcx, 0x3c
    rcx = t44;

    // 0x14134c900: mov r8, rdi
    r8 = v5460;

    // 0x14134c903: shr r8, 0x20
    r8 = t45;

    // 0x14134c907: shr r8, cl
    r8 = t46;

    // 0x14134c90a: xor r8, rdi
    r8 = t47;

    // 0x14134c90d: imul r8, rsi
    r8 = t48;

    // 0x14134c911: xor r8, rdx
    r8 = t49;

    // 0x14134c918: add r9, rax
    r9 = v5315;

    // 0x14134c91b: mov rax, r8
    rax = v5500;

    // 0x14134c91e: sub rax, r9
    rax = t50;

    // 0x14134c92b: add r14, rax
    r14 = t51;

    // 0x14134c92e: imul r14, r10
    r14 = t52;

    // 0x14134c93c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2954;

    // 0x14134c940: mov rsi, rdi
    rsi = v5552;

    // 0x14134c94a: mov rcx, rsi
    rcx = v5563;

    // 0x14134c951: mov rax, rsi
    rax = v5563;

    // 0x14134c95b: add r14, r9
    r14 = t53;

    // 0x14134c96f: mov rsi, rdi
    rsi = v5552;

    // 0x14134c972: mov r9, rdi
    r9 = v5552;

    // 0x14134c97c: mov rcx, rsi
    rcx = v5624;

    // 0x14134c983: mov rdi, rsi
    rdi = v5624;

    // 0x14134c9a4: mov r10, rcx
    r10 = v5673;

    // 0x14134c9b5: mov rdi, r9
    rdi = v5615;

    // 0x14134c9bf: mov rcx, rdi
    rcx = v5704;

    // 0x14134c9c6: mov rdx, rdi
    rdx = v5704;

    // 0x14134c9e4: mov rdi, r9
    rdi = v5615;

    // 0x14134c9ee: mov rcx, rdi
    rcx = v5762;

    // 0x14134c9f5: mov r8, rdi
    r8 = v5762;

    // 0x14134c9fc: shr r8, cl
    r8 = v5777;

    // 0x14134ca0c: mov rdx, rcx
    rdx = v5793;

    // 0x14134ca2a: mov rdi, rcx
    rdi = v5833;

    // 0x14134ca31: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2891;

    // 0x14134ca44: sub r13, r14
    r13 = t54;

    // 0x14134ca52: mov rcx, rdx
    rcx = v5800;

    // 0x14134ca6c: mov rdi, r9
    rdi = v5615;

    // 0x14134ca76: mov rcx, rdi
    rcx = v5927;

    // 0x14134ca7d: mov r8, rdi
    r8 = v5927;

    // 0x14134ca9c: mov rsi, r8
    rsi = v5985;

    // 0x14134ca9f: sub rsi, r14
    rsi = t55;

    // 0x14134caa2: sub rsi, r13
    rsi = v6005;

    // 0x14134caaf: mov r9, qword ptr [rbp - 0x80]
    r9 = v2996;

    // 0x14134cab3: mov r10, r9
    r10 = v6023;

    // 0x14134cab6: xor r10, r8
    r10 = t56;

    // 0x14134cab9: imul r10, r8
    r10 = t57;

    // 0x14134cabd: mov rcx, r10
    rcx = v6034;

    // 0x14134cac0: shr rcx, 0x3c
    rcx = t58;

    // 0x14134cac4: mov rdx, r10
    rdx = v6034;

    // 0x14134cac7: shr rdx, 0x20
    rdx = t59;

    // 0x14134cacb: shr rdx, cl
    rdx = t60;

    // 0x14134cad8: add r11, rsi
    r11 = t61;

    // 0x14134cadb: xor rdx, r10
    rdx = t62;

    // 0x14134cade: imul rdx, r8
    rdx = t63;

    // 0x14134caec: mov r8, r9
    r8 = v6023;

    // 0x14134caef: xor r8, rsi
    r8 = t64;

    // 0x14134caf2: imul r8, rsi
    r8 = t65;

    // 0x14134caf6: mov rcx, r8
    rcx = v6095;

    // 0x14134caf9: shr rcx, 0x3c
    rcx = t66;

    // 0x14134cafd: mov r10, r8
    r10 = v6095;

    // 0x14134cb00: shr r10, 0x20
    r10 = t67;

    // 0x14134cb04: shr r10, cl
    r10 = t68;

    // 0x14134cb07: xor r10, r8
    r10 = t69;

    // 0x14134cb0a: imul r10, rsi
    r10 = t70;

    // 0x14134cb0e: xor r10, rdx
    r10 = t71;

    // 0x14134cb1b: xor rsi, r10
    rsi = t72;

    // 0x14134cb28: mov rbx, r9
    rbx = v6023;

    // 0x14134cb2b: xor rbx, r10
    rbx = t73;

    // 0x14134cb2e: imul rbx, r10
    rbx = t74;

    // 0x14134cb32: mov rcx, rbx
    rcx = v6162;

    // 0x14134cb35: shr rcx, 0x3c
    rcx = t75;

    // 0x14134cb39: mov r8, rbx
    r8 = v6162;

    // 0x14134cb3c: shr r8, 0x20
    r8 = t76;

    // 0x14134cb40: shr r8, cl
    r8 = t77;

    // 0x14134cb43: xor r8, rbx
    r8 = t78;

    // 0x14134cb46: imul r8, r10
    r8 = t79;

    // 0x14134cb4a: xor r8, rdx
    r8 = t80;

    // 0x14134cb57: mov rbx, r9
    rbx = v6023;

    // 0x14134cb5a: xor rbx, r10
    rbx = t81;

    // 0x14134cb5d: imul rbx, r10
    rbx = t82;

    // 0x14134cb61: mov rcx, rbx
    rcx = v6220;

    // 0x14134cb64: shr rcx, 0x3c
    rcx = t83;

    // 0x14134cb68: mov r15, rbx
    r15 = v6220;

    // 0x14134cb6b: shr r15, 0x20
    r15 = t84;

    // 0x14134cb6f: shr r15, cl
    r15 = t85;

    // 0x14134cb7c: xor rcx, r8
    rcx = t86;

    // 0x14134cb7f: or rcx, rsi
    rcx = t87;

    // 0x14134cb82: xor r15, rbx
    r15 = t88;

    // 0x14134cb85: imul r15, r10
    r15 = t89;

    // 0x14134cb89: xor r15, rdx
    r15 = t90;

    // 0x14134cb96: xor rbx, r15
    rbx = t91;

    // 0x14134cb9d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2844;

    // 0x14134cbad: mov rax, qword ptr [rbp - 0x30]
    rax = v3684;

    // 0x14134cbb8: add r8, r14
    r8 = v5592;

    // 0x14134cbc5: sub r10, r8
    r10 = t92;

    // 0x14134cbd6: or rbx, rcx
    rbx = t93;

    // 0x14134cbd9: sete dil
    rdi = t94;

    // 0x14134cbe7: xor r9, rbx
    r9 = t95;

    // 0x14134cbea: imul r9, rbx
    r9 = t96;

    // 0x14134cbee: mov rcx, r9
    rcx = v6380;

    // 0x14134cbf1: shr rcx, 0x3c
    rcx = t97;

    // 0x14134cbf5: mov r15, r9
    r15 = v6380;

    // 0x14134cbf8: shr r15, 0x20
    r15 = t98;

    // 0x14134cbfc: shr r15, cl
    r15 = t99;

    // 0x14134cc01: xor r15, r9
    r15 = t100;

    // 0x14134cc04: imul r15, rbx
    r15 = t101;

    // 0x14134cc08: xor r15, rdx
    r15 = t102;

    // 0x14134cc0b: mov rcx, r15
    rcx = v6427;

    // 0x14134cc0e: sub rcx, r14
    rcx = t103;

    // 0x14134cc11: sub rcx, r13
    rcx = v6436;

    // 0x14134cc14: sub rcx, r11
    rcx = v6444;

    // 0x14134cc17: sub rcx, r10
    rcx = v6452;

    // 0x14134cc24: add rax, rcx
    rax = t104;

    // 0x14134cc27: add r8, qword ptr [rbp - 0xe0]
    r8 = t105;

    // 0x14134cc2e: add r8, r10
    r8 = v6478;

    // 0x14134cc3b: add rcx, r8
    rcx = t106;

    // 0x14134cc3e: mov rdx, rdi
    rdx = v6409;

    // 0x14134cc45: add rcx, rax
    rcx = v6496;

    // 0x14134cc56: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2844;

    // 0x14134cc60: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2893;

    // 0x14134cc67: mov rcx, rsi
    rcx = v6540;

    // 0x14134cc6a: mov r8, qword ptr [rbp - 0x90]
    r8 = v2818;

    // 0x14134cc71: sub rcx, r8
    rcx = t107;

    // 0x14134cc74: add rcx, rax
    rcx = t108;

    // 0x14134cc81: add rax, rcx
    rax = t109;

    // 0x14134cc84: mov r13, qword ptr [rbp - 0x38]
    r13 = v5429;

    // 0x14134cc88: or r13, qword ptr [rbp - 0x20]
    r13 = t110;

    // 0x14134cc8c: imul rax, r13
    rax = t111;

    // 0x14134cc90: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3080;

    // 0x14134cc97: sub rcx, r8
    rcx = t112;

    // 0x14134cc9a: sub rcx, rax
    rcx = t113;

    // 0x14134cc9d: mov r14, qword ptr [rbp - 0x28]
    r14 = v5874;

    // 0x14134cca5: add rcx, rax
    rcx = v6581;

    // 0x14134cca8: add r8, rcx
    r8 = t114;

    // 0x14134ccab: mov rax, rdi
    rax = v6409;

    // 0x14134ccae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6338;

    // 0x14134ccb2: or rax, rdi
    rax = v6627;

    // 0x14134ccbc: mov r9, qword ptr [rbp - 0x10]
    r9 = v5956;

    // 0x14134ccc0: or rax, r9
    rax = v6647;

    // 0x14134ccc3: neg rcx
    rcx = t115;

    // 0x14134ccca: add rcx, r8
    rcx = v6617;

    // 0x14134cce1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2831;

    // 0x14134cce8: sub rcx, rsi
    rcx = t116;

    // 0x14134cceb: sub rcx, rax
    rcx = t117;

    // 0x14134ccf8: add r8, rcx
    r8 = t118;

    // 0x14134cd0d: or rcx, r9
    rcx = v6744;

    // 0x14134cd10: imul rcx, r8
    rcx = v6716;

    // 0x14134cd24: sub r10, rcx
    r10 = t119;

    // 0x14134cd31: add rbx, r10
    rbx = t120;

    // 0x14134cd34: sub r8, rcx
    r8 = t121;

    // 0x14134cd3a: add rax, rcx
    rax = t122;

    // 0x14134cd41: sub r8, rbx
    r8 = v6797;

    // 0x14134cd44: add rax, rbx
    rax = v6813;

    // 0x14134cd51: add rsi, rax
    rsi = t123;

    // 0x14134cd5c: add rsi, r8
    rsi = v6843;

    // 0x14134cd5f: mov rax, qword ptr [rbp - 0x70]
    rax = v4918;

    // 0x14134cd67: mov r9, qword ptr [rbp - 0x108]
    r9 = v4797;

    // 0x14134cd7f: mov rax, qword ptr [rbp - 0x128]
    rax = v3011;

    // 0x14134cd86: imul r10, rax
    r10 = t124;

    // 0x14134cd8a: or r9, r13
    r9 = t125;

    // 0x14134cd8d: mov r12, r9
    r12 = v6902;

    // 0x14134cd90: imul r12, rax
    r12 = t126;

    // 0x14134cd9e: mov r8, r12
    r8 = v6911;

    // 0x14134cda1: imul r8, rbx
    r8 = t127;

    // 0x14134cda5: add r8, r10
    r8 = t128;

    // 0x14134cda8: imul r12, rcx
    r12 = t129;

    // 0x14134cdca: imul r10, rax
    r10 = t130;

    // 0x14134cdce: imul rax, rbx
    rax = t131;

    // 0x14134cdd2: add r10, r12
    r10 = t132;

    // 0x14134cdd5: add rcx, r10
    rcx = t133;

    // 0x14134cddc: sub r12, rcx
    r12 = v6931;

    // 0x14134cddf: add r12, rax
    r12 = t134;

    // 0x14134cdef: add rbx, r10
    rbx = t135;

    // 0x14134cdf2: mov r10, r12
    r10 = v6992;

    // 0x14134cdf5: mov r14, qword ptr [rbp - 0x10]
    r14 = v5956;

    // 0x14134cdfd: sub rbx, rcx
    rbx = v7009;

    // 0x14134ce00: sub rbx, r10
    rbx = v7025;

    // 0x14134ce0d: add rax, rbx
    rax = t136;

    // 0x14134ce10: add rcx, r8
    rcx = v6923;

    // 0x14134ce13: sub r12, r10
    r12 = v6992;

    // 0x14134ce16: add rcx, r10
    rcx = v7051;

    // 0x14134ce1d: sub r12, rax
    r12 = v7059;

    // 0x14134ce20: add rcx, rax
    rcx = v7067;

    // 0x14134ce27: add rcx, r12
    rcx = v7087;

    // 0x14134ce2a: mov rax, qword ptr [rbp - 0x18]
    rax = v5068;

    // 0x14134ce2e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3024;

    // 0x14134ce55: mov rbx, r8
    rbx = v7123;

    // 0x14134ce58: sub rbx, rdi
    rbx = v7127;

    // 0x14134ce5b: mov r11, qword ptr [rbp - 0x110]
    r11 = v4481;

    // 0x14134ce62: add r11, rbx
    r11 = v7137;

    // 0x14134ce65: imul r11, r13
    r11 = t137;

    // 0x14134ce69: add r10, rdi
    r10 = v7109;

    // 0x14134ce6c: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3361;

    // 0x14134ce73: mov rdx, r13
    rdx = v7159;

    // 0x14134ce76: sub rdx, rdi
    rdx = v7161;

    // 0x14134ce79: add rbx, qword ptr [rbp - 0xb8]
    rbx = v3647;

    // 0x14134ce80: add r10, r11
    r10 = v7147;

    // 0x14134ce83: add rdx, r8
    rdx = v7163;

    // 0x14134ce86: sub rdx, r11
    rdx = t138;

    // 0x14134ce89: sub r8, r11
    r8 = t139;

    // 0x14134ce8c: sub rbx, r11
    rbx = t140;

    // 0x14134ce8f: mov r11, qword ptr [rbp - 0x28]
    r11 = v5874;

    // 0x14134ce97: add r10, rdx
    r10 = v7179;

    // 0x14134ce9a: sub r8, rdx
    r8 = v7203;

    // 0x14134ce9d: sub rbx, rdx
    rbx = v7211;

    // 0x14134cea0: mov rax, r8
    rax = v7233;

    // 0x14134cea7: add r10, rax
    r10 = v7225;

    // 0x14134ceaa: sub rbx, rax
    rbx = v7241;

    // 0x14134cead: sub r8, rax
    r8 = v7233;

    // 0x14134ceb0: mov r14, qword ptr [rbp - 0x40]
    r14 = v6338;

    // 0x14134ceb8: add r10, rbx
    r10 = v7255;

    // 0x14134cebb: sub r8, rbx
    r8 = v7271;

    // 0x14134cebe: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6504;

    // 0x14134cec6: add r8, r10
    r8 = v7285;

    // 0x14134cec9: mov rax, qword ptr [rbp - 0x48]
    rax = v5833;

    // 0x14134ced5: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x14134cedc: mov rax, qword ptr [rbp - 0x30]
    rax = v6510;

    // 0x14134cee4: mov rax, qword ptr [rbp - 0xb0]
    rax = v6668;

    // 0x14134cf05: setne al
    rax = t141;

    // 0x14134cf08: or al, byte ptr [rbp - 1]
    rax = t141;

    // 0x14134cf0b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6731;

    // 0x14134cf17: or rax, qword ptr [rbp - 0x90]
    rax = v7410;

    // 0x14134cf1e: imul rax, qword ptr [rbp - 0x120]
    rax = v3208;

    // 0x14134cf26: add rax, qword ptr [rbp - 0xd8]
    rax = t142;

    // 0x14134cf43: mov r8, qword ptr [rbp - 0x130]
    r8 = v3052;

    // 0x14134cf4a: imul rdx, r8
    rdx = t143;

    // 0x14134cf4e: imul r9, r8
    r9 = t144;

    // 0x14134cf5c: mov rax, r9
    rax = v7452;

    // 0x14134cf5f: imul rax, rsi
    rax = t145;

    // 0x14134cf63: add rax, rdx
    rax = t146;

    // 0x14134cf66: imul r9, rcx
    r9 = t147;

    // 0x14134cf6e: imul rcx, r8
    rcx = t148;

    // 0x14134cf72: imul r8, rsi
    r8 = t149;

    // 0x14134cf76: mov rsi, r13
    rsi = v7159;

    // 0x14134cf79: add rsi, rcx
    rsi = t150;

    // 0x14134cf7c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t151;

    // 0x14134cf83: add rsi, r9
    rsi = t152;

    // 0x14134cf8a: mov rbx, r11
    rbx = v7219;

    // 0x14134cf8d: add rcx, r9
    rcx = t153;

    // 0x14134cf90: mov rdx, r9
    rdx = v7472;

    // 0x14134cf93: sub rdx, rsi
    rdx = v7526;

    // 0x14134cf96: add rdx, r8
    rdx = t154;

    // 0x14134cf99: add rax, rsi
    rax = v7464;

    // 0x14134cf9c: sub rcx, rsi
    rcx = v7518;

    // 0x14134cf9f: mov rsi, rdx
    rsi = v7536;

    // 0x14134cfa2: mov r13, qword ptr [rbp - 0x10]
    r13 = v5956;

    // 0x14134cfaa: add rax, rsi
    rax = v7544;

    // 0x14134cfad: sub rcx, rsi
    rcx = v7552;

    // 0x14134cfb0: sub rdx, rsi
    rdx = v7536;

    // 0x14134cfb7: mov r11, r14
    r11 = v7279;

    // 0x14134cfba: add rax, rcx
    rax = v7568;

    // 0x14134cfbd: sub rdx, rcx
    rdx = v7584;

    // 0x14134cfc4: add rdx, rax
    rdx = v7598;

    // 0x14134cfd9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2805;

    // 0x14134cfe3: mov r9, qword ptr [rbp - 0x18]
    r9 = v5068;

    // 0x14134cfeb: add rax, rsi
    rax = v7639;

    // 0x14134cffb: mov r10, qword ptr [rbp - 0x38]
    r10 = v5429;

    // 0x14134cfff: imul rcx, r10
    rcx = t155;

    // 0x14134d003: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3065;

    // 0x14134d00d: add rax, rcx
    rax = t156;

    // 0x14134d010: sub rdx, rcx
    rdx = t157;

    // 0x14134d01d: sub rcx, rax
    rcx = t158;

    // 0x14134d024: sub rdx, rcx
    rdx = v7697;

    // 0x14134d027: mov r8, rdx
    r8 = v7719;

    // 0x14134d034: add rdx, r8
    rdx = t159;

    // 0x14134d037: add rcx, rax
    rcx = v7689;

    // 0x14134d044: add rax, rcx
    rax = t160;

    // 0x14134d04b: mov r14, rdi
    r14 = v7301;

    // 0x14134d04e: add rax, rdx
    rax = v7749;

    // 0x14134d066: add rax, qword ptr [rbp - 0x78]
    rax = t161;

    // 0x14134d078: imul rax, r10
    rax = t162;

    // 0x14134d089: sub rsi, rax
    rsi = t163;

    // 0x14134d08c: add rcx, rsi
    rcx = t164;

    // 0x14134d08f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2893;

    // 0x14134d096: add r15, rdi
    r15 = t165;

    // 0x14134d099: add r15, rsi
    r15 = t166;

    // 0x14134d0a0: sub r15, rcx
    r15 = v7850;

    // 0x14134d0ad: add rsi, r15
    rsi = t167;

    // 0x14134d0b0: add rcx, rax
    rcx = v7810;

    // 0x14134d0bd: add rax, rcx
    rax = t168;

    // 0x14134d0c4: add rax, rsi
    rax = v7890;

    // 0x14134d116: add rcx, r8
    rcx = v7965;

    // 0x14134d119: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7967;

    // 0x14134d12f: imul r9, r10
    r9 = t169;

    // 0x14134d133: sub r8, r9
    r8 = t170;

    // 0x14134d140: add r10, r8
    r10 = t171;

    // 0x14134d147: sub r8, r10
    r8 = v7995;

    // 0x14134d14a: add rdx, r8
    rdx = t172;

    // 0x14134d151: sub r8, rdx
    r8 = v8017;

    // 0x14134d15e: add rsi, r8
    rsi = t173;

    // 0x14134d165: sub r8, rsi
    r8 = v8037;

    // 0x14134d172: add r11, r8
    r11 = t174;

    // 0x14134d179: add rax, rdi
    rax = v7840;

    // 0x14134d17f: add rax, r9
    rax = t175;

    // 0x14134d182: add rax, r10
    rax = v8097;

    // 0x14134d185: add rax, rdx
    rax = v8105;

    // 0x14134d188: add rax, rsi
    rax = v8113;

    // 0x14134d18b: add rax, r11
    rax = v8121;

    // 0x14134d198: add rcx, rax
    rcx = t176;

    // 0x14134d19b: add rcx, qword ptr [rbp - 0x30]
    rcx = t177;

    // 0x14134d1a6: pop rbp
    rbp = v2057;

    // 0x140397236: mov rsp, r12
    rsp = v7331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7346;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6866;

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
    r9 = v7099;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7307;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7423;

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
    rdx = v7618;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140397246: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x1403fe55e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413e077f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413e078d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413e07a2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14134c034: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14134c043: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x9b;
    *(uint8_t*)0x7fff001fed55 = 0xa6;
    *(uint8_t*)0x7fff001fed54 = 0x44;
    *(uint8_t*)0x7fff001fed53 = 0xda;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x14134c04f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t262;
    *(uint8_t*)0x7fff001feda6 = t263;
    *(uint8_t*)0x7fff001feda5 = t264;
    *(uint8_t*)0x7fff001feda4 = t265;
    *(uint8_t*)0x7fff001feda3 = t266;
    *(uint8_t*)0x7fff001feda2 = t267;
    *(uint8_t*)0x7fff001feda1 = t268;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x14134c05b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t269;
    *(uint8_t*)0x7fff001fed9e = t270;
    *(uint8_t*)0x7fff001fed9d = t271;
    *(uint8_t*)0x7fff001fed9c = t272;
    *(uint8_t*)0x7fff001fed9b = t273;
    *(uint8_t*)0x7fff001fed9a = t274;
    *(uint8_t*)0x7fff001fed99 = t275;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x14134c084: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5fc97c315e5d8174;

    // 0x14134c098: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7857ae0a0a88326;

    // 0x14134c0b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7857ae0a0a88325;

    // 0x14134c0b7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14134c0e6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x14134c0f0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2893;

    // 0x14134c102: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t276;
    *(uint8_t*)0x7fff001fedb6 = t277;
    *(uint8_t*)0x7fff001fedb5 = t278;
    *(uint8_t*)0x7fff001fedb4 = t279;
    *(uint8_t*)0x7fff001fedb3 = t280;
    *(uint8_t*)0x7fff001fedb2 = t281;
    *(uint8_t*)0x7fff001fedb1 = t282;
    *(uint64_t*)0x7fff001fedb0 = v2996;

    // 0x14134c116: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t283;
    *(uint8_t*)0x7fff001fed0e = t284;
    *(uint8_t*)0x7fff001fed0d = t285;
    *(uint8_t*)0x7fff001fed0c = t286;
    *(uint8_t*)0x7fff001fed0b = t287;
    *(uint8_t*)0x7fff001fed0a = t288;
    *(uint8_t*)0x7fff001fed09 = t289;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x14134c125: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3024;

    // 0x14134c13c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t290;
    *(uint8_t*)0x7fff001fed76 = t291;
    *(uint8_t*)0x7fff001fed75 = t292;
    *(uint8_t*)0x7fff001fed74 = t293;
    *(uint8_t*)0x7fff001fed73 = t294;
    *(uint8_t*)0x7fff001fed72 = t295;
    *(uint8_t*)0x7fff001fed71 = t296;
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x14134c14b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v3052;

    // 0x14134c15a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x8;
    *(uint8_t*)0x7fff001fecfe = 0xa3;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x9d;
    *(uint8_t*)0x7fff001fecfb = 0x46;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x52;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x14134c16f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3080;

    // 0x14134c19a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3128;

    // 0x14134c1be: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3170;

    // 0x14134c1d0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t304;
    *(uint8_t*)0x7fff001fed5e = t305;
    *(uint8_t*)0x7fff001fed5d = t306;
    *(uint8_t*)0x7fff001fed5c = t307;
    *(uint8_t*)0x7fff001fed5b = t308;
    *(uint8_t*)0x7fff001fed5a = t309;
    *(uint8_t*)0x7fff001fed59 = t310;
    *(uint64_t*)0x7fff001fed58 = v3191;

    // 0x14134c1e8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t311;
    *(uint8_t*)0x7fff001fed16 = t312;
    *(uint8_t*)0x7fff001fed15 = t313;
    *(uint8_t*)0x7fff001fed14 = t314;
    *(uint8_t*)0x7fff001fed13 = t315;
    *(uint8_t*)0x7fff001fed12 = t316;
    *(uint8_t*)0x7fff001fed11 = t317;
    *(uint64_t*)0x7fff001fed10 = v3208;

    // 0x14134c210: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3252;

    // 0x14134c234: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x14134c27c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x94;
    *(uint8_t*)0x7fff001fed66 = 0xcc;
    *(uint8_t*)0x7fff001fed65 = 0x5a;
    *(uint8_t*)0x7fff001fed64 = 0xb7;
    *(uint8_t*)0x7fff001fed63 = 0x4b;
    *(uint8_t*)0x7fff001fed62 = 0xd7;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v3361;

    // 0x14134c2a4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2891;

    // 0x14134c2d4: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3332;

    // 0x14134c31e: add qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2918;

    // 0x14134c32a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3577;

    // 0x14134c32e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x14134c343: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t318;
    *(uint8_t*)0x7fff001fedae = t319;
    *(uint8_t*)0x7fff001fedad = t320;
    *(uint8_t*)0x7fff001fedac = t321;
    *(uint8_t*)0x7fff001fedab = t322;
    *(uint8_t*)0x7fff001fedaa = t323;
    *(uint8_t*)0x7fff001feda9 = t324;
    *(uint64_t*)0x7fff001feda8 = v3609;

    // 0x14134c35c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x16;
    *(uint8_t*)0x7fff001fed7e = 0x16;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0xa2;
    *(uint8_t*)0x7fff001fed7b = 0xe1;
    *(uint8_t*)0x7fff001fed7a = 0x71;
    *(uint8_t*)0x7fff001fed79 = 0xb0;
    *(uint64_t*)0x7fff001fed78 = v3647;

    // 0x14134c366: add qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x14134c375: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x14134c38e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x94;
    *(uint8_t*)0x7fff001fed3e = 0xcc;
    *(uint8_t*)0x7fff001fed3d = 0x5a;
    *(uint8_t*)0x7fff001fed3c = 0xb7;
    *(uint8_t*)0x7fff001fed3b = 0x4b;
    *(uint8_t*)0x7fff001fed3a = 0xd7;
    *(uint8_t*)0x7fff001fed39 = 0x72;
    *(uint64_t*)0x7fff001fed38 = v3719;

    // 0x14134c398: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3738;

    // 0x14134c3a0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3757;

    // 0x14134c3ae: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x94;
    *(uint8_t*)0x7fff001fed4e = 0xcc;
    *(uint8_t*)0x7fff001fed4d = 0x5a;
    *(uint8_t*)0x7fff001fed4c = 0xb7;
    *(uint8_t*)0x7fff001fed4b = 0x4b;
    *(uint8_t*)0x7fff001fed4a = 0xd7;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v3776;

    // 0x14134c3b8: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3795;

    // 0x14134c3c0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3814;

    // 0x14134c3c4: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3684;

    // 0x14134c3cf: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3842;

    // 0x14134c3e7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3885;

    // 0x14134c3fa: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xedd033e87419a68;

    // 0x14134c403: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3917;

    // 0x14134c435: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x4b;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0xf7;
    *(uint8_t*)0x7fff001fed93 = 0x55;
    *(uint8_t*)0x7fff001fed92 = 0xeb;
    *(uint8_t*)0x7fff001fed91 = 0xe5;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x14134c470: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4048;

    // 0x14134c50e: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4233;

    // 0x14134c518: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134c552: cmp r12, r9
    *(bytes<0>*)<sym> = v4127;

    // 0x14134c558: cmp rcx, r9
    *(bytes<0>*)<sym> = v4169;

    // 0x14134c573: cmp esi, 0x2589e8db
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134c58a: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fecf7 = t325;
    *(uint8_t*)0x7fff001fecf6 = t326;
    *(uint8_t*)0x7fff001fecf5 = t327;
    *(uint8_t*)0x7fff001fecf4 = t328;
    *(uint8_t*)0x7fff001fecf3 = t329;
    *(uint8_t*)0x7fff001fecf2 = t330;
    *(uint8_t*)0x7fff001fecf1 = t331;
    *(uint64_t*)0x7fff001fecf0 = v4445;

    // 0x14134c5c8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x51;
    *(uint8_t*)0x7fff001fed26 = 0x5a;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0xd0;
    *(uint8_t*)0x7fff001fed23 = 0x96;
    *(uint8_t*)0x7fff001fed22 = 0x27;
    *(uint8_t*)0x7fff001fed21 = 0xa3;
    *(uint64_t*)0x7fff001fed20 = v4481;

    // 0x14134c68c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0xed;
    *(uint8_t*)0x7fff001fedad = 0x9c;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x78;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v4746;

    // 0x14134c6b5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4797;

    // 0x14134c6f0: mov qword ptr [r10 + rcx], rbx
    *(uint64_t*)0x7fff001fecf0 = v4854;

    // 0x14134c706: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x94;
    *(uint8_t*)0x7fff001fecf6 = 0xcc;
    *(uint8_t*)0x7fff001fecf5 = 0x5a;
    *(uint8_t*)0x7fff001fecf4 = 0xb7;
    *(uint64_t*)0x7fff001fecf0 = v4871;

    // 0x14134c727: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4918;

    // 0x14134c772: mov dword ptr [r11 + r10], ecx
    *(uint8_t*)0x7fff001fecf3 = 0xc;
    *(uint8_t*)0x7fff001fecf2 = 0x20;
    *(uint8_t*)0x7fff001fecf1 = 0xb9;
    *(uint32_t*)0x7fff001fecf0 = 0xc20b99c;

    // 0x14134c78c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbf27f76dc5c62997;

    // 0x14134c792: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5051;

    // 0x14134c7a3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5068;

    // 0x14134c866: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5287;

    // 0x14134c8ae: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4623;

    // 0x14134c8cc: cmp r8, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x14134c8d8: movzx ecx, dil
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x14134c8dc: and esi, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x14134c8e1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t336;
    *(uint8_t*)0x7fff001fedfe = t337;
    *(uint8_t*)0x7fff001fedfd = t338;
    *(uint8_t*)0x7fff001fedfc = t339;
    *(uint8_t*)0x7fff001fedfb = t340;
    *(uint8_t*)0x7fff001fedfa = t341;
    *(uint8_t*)0x7fff001fedf9 = t342;
    *(uint64_t*)0x7fff001fedf8 = v5429;

    // 0x14134c914: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t343;
    *(uint8_t*)0x7fff001fedbe = t344;
    *(uint8_t*)0x7fff001fedbd = t345;
    *(uint8_t*)0x7fff001fedbc = t346;
    *(uint8_t*)0x7fff001fedbb = t347;
    *(uint8_t*)0x7fff001fedba = t348;
    *(uint8_t*)0x7fff001fedb9 = t349;
    *(uint64_t*)0x7fff001fedb8 = v5500;

    // 0x14134c9a7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x15;
    *(uint8_t*)0x7fff001fede6 = 0x18;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0xd3;
    *(uint8_t*)0x7fff001fede3 = 0x8d;
    *(uint8_t*)0x7fff001fede2 = 0x10;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v5673;

    // 0x14134ca0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x82;
    *(uint8_t*)0x7fff001fedde = 0xf0;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0x24;
    *(uint8_t*)0x7fff001feddb = 0x3e;
    *(uint8_t*)0x7fff001fedda = 0x7d;
    *(uint8_t*)0x7fff001fedd9 = 0x46;
    *(uint64_t*)0x7fff001fedd8 = v5793;

    // 0x14134ca2d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xbc;
    *(uint8_t*)0x7fff001fedee = 0x7e;
    *(uint8_t*)0x7fff001feded = 0x76;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0xb;
    *(uint8_t*)0x7fff001fedea = 0xe8;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v5833;

    // 0x14134ca4a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5874;

    // 0x14134ca8a: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5956;

    // 0x14134ca98: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x5d;
    *(uint8_t*)0x7fff001fedce = 0x12;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0xed;
    *(uint8_t*)0x7fff001fedca = 0x45;
    *(uint8_t*)0x7fff001fedc9 = 0x5b;
    *(uint64_t*)0x7fff001fedc8 = v5985;

    // 0x14134cbcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6338;

    // 0x14134cc48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t350;
    *(uint8_t*)0x7fff001fee06 = t351;
    *(uint8_t*)0x7fff001fee05 = t352;
    *(uint8_t*)0x7fff001fee04 = t353;
    *(uint8_t*)0x7fff001fee03 = t354;
    *(uint8_t*)0x7fff001fee02 = t355;
    *(uint8_t*)0x7fff001fee01 = t356;
    *(uint64_t*)0x7fff001fee00 = v6510;

    // 0x14134ccb5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6629;

    // 0x14134cccd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t357;
    *(uint8_t*)0x7fff001fed86 = t358;
    *(uint8_t*)0x7fff001fed85 = t359;
    *(uint8_t*)0x7fff001fed84 = t360;
    *(uint8_t*)0x7fff001fed83 = t361;
    *(uint8_t*)0x7fff001fed82 = t362;
    *(uint8_t*)0x7fff001fed81 = t363;
    *(uint64_t*)0x7fff001fed80 = v6668;

    // 0x14134cd03: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6731;

    // 0x14134cd58: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6504;

    // 0x14134cee0: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t364;
    *(uint8_t*)0x7fff001fee46 = t365;
    *(uint8_t*)0x7fff001fee45 = t366;
    *(uint8_t*)0x7fff001fee44 = t367;
    *(uint8_t*)0x7fff001fee43 = t368;
    *(uint8_t*)0x7fff001fee42 = t369;
    *(uint8_t*)0x7fff001fee41 = t370;
    *(uint64_t*)0x7fff001fee40 = v7333;

    // 0x14134ceeb: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v7346;

    // 0x14134cef0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t378;
    *(uint8_t*)0x7fff001fee76 = t379;
    *(uint8_t*)0x7fff001fee75 = t380;
    *(uint8_t*)0x7fff001fee74 = t381;
    *(uint8_t*)0x7fff001fee73 = t382;
    *(uint8_t*)0x7fff001fee72 = t383;
    *(uint8_t*)0x7fff001fee71 = t384;
    *(uint64_t*)0x7fff001fee70 = v6866;

    // 0x14134cef5: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v7099;

    // 0x14134cefd: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t392;
    *(uint8_t*)0x7fff001fef36 = t393;
    *(uint8_t*)0x7fff001fef35 = t394;
    *(uint8_t*)0x7fff001fef34 = t395;
    *(uint8_t*)0x7fff001fef33 = t396;
    *(uint8_t*)0x7fff001fef32 = t397;
    *(uint8_t*)0x7fff001fef31 = t398;
    *(uint64_t*)0x7fff001fef30 = v7307;

    // 0x14134cf2d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
    *(uint64_t*)0x7fff001fef40 = v7423;

    // 0x14134cfc7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v7618;

    // 0x14134d051: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v7763;

    // 0x14134d0c7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t420;
    *(uint8_t*)0x7fff001fefe6 = t421;
    *(uint8_t*)0x7fff001fefe5 = t422;
    *(uint8_t*)0x7fff001fefe4 = t423;
    *(uint8_t*)0x7fff001fefe3 = t424;
    *(uint8_t*)0x7fff001fefe2 = t425;
    *(uint8_t*)0x7fff001fefe1 = t426;
    *(uint64_t*)0x7fff001fefe0 = v7902;

    // 0x14134d0d9: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xc9;
    *(uint8_t*)0x7fff001fefee = 0x8;
    *(uint8_t*)0x7fff001fefed = 0x8a;
    *(uint8_t*)0x7fff001fefec = 0xf9;
    *(uint8_t*)0x7fff001fefeb = 0xb8;
    *(uint8_t*)0x7fff001fefea = 0xdd;
    *(uint8_t*)0x7fff001fefe9 = 0xd2;
    *(uint64_t*)0x7fff001fefe8 = v7921;

    // 0x14134d0e8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xa6;
    *(uint8_t*)0x7fff001feff6 = 0x60;
    *(uint8_t*)0x7fff001feff5 = 0x40;
    *(uint8_t*)0x7fff001feff4 = 0x35;
    *(uint8_t*)0x7fff001feff3 = 0x2f;
    *(uint8_t*)0x7fff001feff2 = 0x4;
    *(uint8_t*)0x7fff001feff1 = 0xb5;
    *(uint64_t*)0x7fff001feff0 = v7934;

    // 0x140397239: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x14039723e;

    // 0x140397246: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x14039724a;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t427;
    *(uint8_t*)0x515a08d09627a36c = t427;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t428;
    *(uint8_t*)0x515a08d09627a36c = t428;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t429;
    *(uint8_t*)0x515a08d09627a36c = t429;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t430;
    *(uint8_t*)0x515a08d09627a36c = t430;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t431;
    *(uint8_t*)0x515a08d09627a36c = t431;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t432;
    *(uint8_t*)0x515a08d09627a36c = t432;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t433;
    *(uint8_t*)0x515a08d09627a36c = t433;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t434;
    *(uint8_t*)0x515a08d09627a36c = t434;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t435;
    *(uint8_t*)0x515a08d09627a36c = t435;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t436;
    *(uint8_t*)0x515a08d09627a36c = t436;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t437;
    *(uint8_t*)0x515a08d09627a36c = t437;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t438;
    *(uint8_t*)0x515a08d09627a36c = t438;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t439;
    *(uint8_t*)0x515a08d09627a36c = t439;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t440;
    *(uint8_t*)0x515a08d09627a36c = t440;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t441;
    *(uint8_t*)0x515a08d09627a36c = t441;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t442;
    *(uint8_t*)0x515a08d09627a36c = t442;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t443;
    *(uint8_t*)0x515a08d09627a36c = t443;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t444;
    *(uint8_t*)0x515a08d09627a36c = t444;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t445;
    *(uint8_t*)0x515a08d09627a36c = t445;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t446;
    *(uint8_t*)0x515a08d09627a36c = t446;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t447;
    *(uint8_t*)0x515a08d09627a36c = t447;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t448;
    *(uint8_t*)0x515a08d09627a36c = t448;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t449;
    *(uint8_t*)0x515a08d09627a36c = t449;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t450;
    *(uint8_t*)0x515a08d09627a36c = t450;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t451;
    *(uint8_t*)0x515a08d09627a36c = t451;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t452;
    *(uint8_t*)0x515a08d09627a36c = t452;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t453;
    *(uint8_t*)0x515a08d09627a36c = t453;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t454;
    *(uint8_t*)0x515a08d09627a36c = t454;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t455;
    *(uint8_t*)0x515a08d09627a36c = t455;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t456;
    *(uint8_t*)0x515a08d09627a36c = t456;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t457;
    *(uint8_t*)0x515a08d09627a36c = t457;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t458;
    *(uint8_t*)0x515a08d09627a36c = t458;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t459;
    *(uint8_t*)0x515a08d09627a36c = t459;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t460;
    *(uint8_t*)0x515a08d09627a36c = t460;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t461;
    *(uint8_t*)0x515a08d09627a36c = t461;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t462;
    *(uint8_t*)0x515a08d09627a36c = t462;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t463;
    *(uint8_t*)0x515a08d09627a36c = t463;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t464;
    *(uint8_t*)0x515a08d09627a36c = t464;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t465;
    *(uint8_t*)0x515a08d09627a36c = t465;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t466;
    *(uint8_t*)0x515a08d09627a36c = t466;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t467;
    *(uint8_t*)0x515a08d09627a36c = t467;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t468;
    *(uint8_t*)0x515a08d09627a36c = t468;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t469;
    *(uint8_t*)0x515a08d09627a36c = t469;
```
