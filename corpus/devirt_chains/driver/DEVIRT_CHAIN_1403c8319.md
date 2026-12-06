# Devirtualized pseudocode — chain driver_1403c8319

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c8319` |
| seed | `0xe253d92d2329dbee` |
| insns_emulated | `3789` |
| expected_insns | `1349` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8dc2518bdaa06ddc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1260 |
| raw mem_writes | 6238 |
| stmts after lifting | 2826 |
| constant-only writes before fold | 1622 |
| constant-only writes after fold  | 1622 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 958 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x8dc2518bdaa05b48
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8dc2518bdaa06dde
```

## CSE common sub-expressions

```
    t1 = (v3542 - v3148)
    t2 = (v3555 + v3535)
    t3 = (v3571 + v3563)
    t4 = (v3581 + v3148)
    t5 = (v3713 - v3715)
    t6 = (v3717 + v3706)
    t7 = (v3733 + v3725)
    t8 = (v3743 + v3715)
    t9 = (v3864 - v3866)
   t10 = (v3876 + v3866)
   t11 = (v4030 - v4032)
   t12 = (v4034 + v4023)
   t13 = (v4050 + v4042)
   t14 = (v4060 + v4032)
   t15 = (v6109 ^ v6105)
   t16 = (v6111 * v6105)
   t17 = (v6122 >> 0x3c)
   t18 = (v6131 >> 0x20)
   t19 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t20 = (v6149 ^ v6147)
   t21 = (v6151 * v6147)
   t22 = (v6162 >> 0x3c)
   t23 = (v6171 >> 0x20)
   t24 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
   t25 = (v6140 ^ v6118)
   t26 = (v6187 * v6105)
   t27 = (v6180 ^ v6158)
   t28 = (v6198 * v6147)
   t29 = (v6211 ^ v6209)
   t30 = (v6213 * v6209)
   t31 = (v6224 >> 0x3c)
   t32 = (v6233 >> 0x20)
   t33 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
   t34 = (v6242 ^ v6220)
   t35 = (v6249 * v6209)
   t36 = (v6256 ^ v6205)
   t37 = (v6269 ^ v6267)
   t38 = (v6271 * v6267)
   t39 = (v6282 >> 0x3c)
   t40 = (v6291 >> 0x20)
   t41 = (v6293 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
   t42 = (v6307 ^ v6260)
   t43 = (v6300 ^ v6278)
   t44 = (v6316 * v6267)
   t45 = (v6323 ^ v6205)
   t46 = (v6334 ^ v6327)
   t47 = (v6194 ^ v6205)
   t48 = (v6361 + v6343)
   t49 = (v6336 | v6309)
   t50 = concat(0x0, ((v6383 == 1) ? 0x1 : 0x0))
   t51 = (v6389 ^ v6387)
   t52 = (v6391 * v6387)
   t53 = (v6402 >> 0x3c)
   t54 = (v6411 >> 0x20)
   t55 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
   t56 = (v6420 ^ v6398)
   t57 = (v6427 * v6387)
   t58 = (v6434 ^ v6205)
   t59 = concat(0x0, ((v6460 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6529)
   t61 = (v6363 * v6530)
   t62 = (v6806 - v6767)
   t63 = (v6816 + v6767)
   t64 = (v6937 - v6929)
   t65 = (v6947 + v6939)
   t66 = (v7169 - v6961)
   t67 = (v7360 - v6961)
   t68 = (v7383 + v7375)
   t69 = (v7397 ^ v7393)
   t70 = (v7399 * v7393)
   t71 = (v7410 >> 0x3c)
   t72 = (v7419 >> 0x20)
   t73 = (v7421 >> (zext<64>(extract<7:0>(v7412)) & 0x3f))
   t74 = (v7437 ^ v7435)
   t75 = (v7439 * v7435)
   t76 = (v7450 >> 0x3c)
   t77 = (v7459 >> 0x20)
   t78 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
   t79 = (v7428 ^ v7406)
   t80 = (v7475 * v7393)
   t81 = (v7468 ^ v7446)
   t82 = (v7486 * v7435)
   t83 = (v7482 ^ v7493)
   t84 = (v7504 ^ v7497)
   t85 = (v7515 ^ v7513)
   t86 = (v7517 * v7513)
   t87 = (v7528 >> 0x3c)
   t88 = (v7537 >> 0x20)
   t89 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
   t90 = (v7546 ^ v7524)
   t91 = (v7553 * v7513)
   t92 = (v7560 ^ v7493)
   t93 = (v7571 ^ v7564)
   t94 = (v7605 - v7597)
   t95 = (v7573 | v7506)
   t96 = concat(0x0, ((v7637 == 1) ? 0x1 : 0x0))
   t97 = (v7643 ^ v7641)
   t98 = (v7645 * v7641)
   t99 = (v7656 >> 0x3c)
  t100 = (v7665 >> 0x20)
  t101 = (v7667 >> (zext<64>(extract<7:0>(v7658)) & 0x3f))
  t102 = (v7674 ^ v7652)
  t103 = (v7709 * v7641)
  t104 = (v7716 ^ v7493)
  t105 = concat(0x0, ((v7735 == 1) ? 0x1 : 0x0))
  t106 = (v7754 ^ v7752)
  t107 = (v7756 * v7752)
  t108 = (v7767 >> 0x3c)
  t109 = (v7776 >> 0x20)
  t110 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
  t111 = (v7785 ^ v7763)
  t112 = (v7792 * v7752)
  t113 = (v7799 ^ v7493)
  t114 = (v7803 - v6961)
  t115 = (v7842 + v7834)
  t116 = (v7597 + v2816)
  t117 = (v7868 + v7860)
  t118 = (v7957 - v7959)
  t119 = (v7969 + v7959)
  t120 = (v7994 - v7996)
  t121 = (v8093 >> 0x2c)
  t122 = (v8095 - v8057)
  t123 = (v8260 - v8188)
  t124 = (v8270 + v8188)
  t125 = (v8320 * v6530)
  t126 = (v8316 - v8328)
  t127 = (v8340 + v8332)
  t128 = (v8328 + v8352)
  t129 = (v8364 + v8356)
  t130 = (v8366 + v8387)
  t131 = zext<?>(v8450)
  t132 = zext<?>(v8453)
  t133 = zext<?>(v8461)
  t134 = zext<?>(v8466)
  t135 = (v8477 - v8475)
  t136 = (v8487 + v8475)
  t137 = (v8475 + v8442)
  t138 = zext<?>(v8533)
  t139 = zext<?>(v8538)
  t140 = zext<?>(v8546)
  t141 = zext<?>(v8554)
  t142 = (v8564 >> 0x1e)
  t143 = (v8575 >> 0x1e)
  t144 = zext<?>(v8584)
  t145 = zext<?>(v8587)
  t146 = zext<?>(v8595)
  t147 = zext<?>(v8598)
  t148 = concat(0x0, (((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v8640)
  t151 = zext<?>(v8651)
  t152 = zext<?>(v8659)
  t153 = zext<?>(v8668)
  t154 = zext<?>(v8677)
  t155 = (v8669 << 0x1e)
  t156 = (v8555 | v8685)
  t157 = (v8566 >> 0x3c)
  t158 = (v8091 >> 0x3c)
  t159 = zext<?>(v8724)
  t160 = concat(extract<63:8>(v8725), (extract<7:0>(v8717) | extract<7:0>(v8699)))
  t161 = concat(0x0, (((~(v8736) & ~(v8740)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v8767)
  t163 = concat(extract<63:8>(v8768), ((v8781 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0) & ((v8781 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0) & ((v8781 == 1) ? 0x1 : 0x0)) | (((~(v8736) & ~(v8740)) == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v8885), (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v8900)
  t168 = zext<?>(v8909)
  t169 = concat(extract<63:8>(v8910), ((v8923 == 1) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v8717), (extract<7:0>(v8717) + v8714))
  t171 = concat(extract<63:8>(v8717), ((extract<7:0>(v8717) + v8714) + (((((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0) & ((v8781 == 1) ? 0x1 : 0x0)) | (((~(v8736) & ~(v8740)) == 1) ? 0x1 : 0x0))))
  t172 = concat(0x0, ((((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, (((((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, ((((((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8717) | extract<7:0>(v8699))))
  t175 = concat(extract<63:8>(v8717), (((extract<7:0>(v8717) + v8714) + (((((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0) & ((v8781 == 1) ? 0x1 : 0x0)) | (((~(v8736) & ~(v8740)) == 1) ? 0x1 : 0x0))) - ((((((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8717) | extract<7:0>(v8699)))))
  t176 = (v8692 & v8973)
  t177 = (v8984 + v8975)
  t178 = zext<?>(v9001)
  t179 = (v9002 << 0x3c)
  t180 = (v8992 + v9004)
  t181 = (v9142 + v6343)
  t182 = (v9144 * v9152)
  t183 = (v9158 - v9154)
  t184 = (v9168 + v9160)
  t185 = (v9094 * v9152)
  t186 = (v9134 * v9152)
  t187 = (v9203 * v9152)
  t188 = (v9152 * v9209)
  t189 = (v9215 + v9205)
  t190 = (v9205 - v9227)
  t191 = (v9209 + v9231)
  t192 = (v9260 - v9178)
  t193 = (v9272 + v9264)
  t194 = (v9282 + v9274)
  t195 = (v9274 + v4777)
  t196 = (v9178 + v9312)
  t197 = (v9294 - v9324)
  t198 = (v9302 - v9324)
  t199 = (v9316 + v9324)
  t200 = (v9374 + v9366)
  t201 = (v9470 - v9468)
  t202 = (v9480 + v9472)
  t203 = (v9494 - v9468)
  t204 = (v9496 - v9490)
  t205 = (v9468 + v9518)
  t206 = -(v9518)
  t207 = (v9575 + v3122)
  t208 = (v9579 - v9182)
  t209 = (v9597 + v9595)
  t210 = (v9182 + v9569)
  t211 = (v9619 + v9611)
  t212 = (v9621 + v9607)
  t213 = (v9154 + v2816)
  t214 = (v9709 + v9701)
  t215 = (v9748 + v9740)
  t216 = (v9770 + v9762)
  t217 = (v9792 + v9784)
  t218 = (v9211 + v3057)
  t219 = (v9806 + v9227)
  t220 = (v9854 + v9846)
  t221 = (v9856 + v7893)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2972)
  t307 = extract<55:48>(v2972)
  t308 = extract<47:40>(v2972)
  t309 = extract<39:32>(v2972)
  t310 = extract<31:24>(v2972)
  t311 = extract<23:16>(v2972)
  t312 = extract<15:8>(v2972)
  t313 = extract<63:56>(v3005)
  t314 = extract<55:48>(v3005)
  t315 = extract<47:40>(v3005)
  t316 = extract<39:32>(v3005)
  t317 = extract<31:24>(v3005)
  t318 = extract<23:16>(v3005)
  t319 = extract<15:8>(v3005)
  t320 = extract<63:56>(v3031)
  t321 = extract<55:48>(v3031)
  t322 = extract<47:40>(v3031)
  t323 = extract<39:32>(v3031)
  t324 = extract<31:24>(v3031)
  t325 = extract<23:16>(v3031)
  t326 = extract<15:8>(v3031)
  t327 = extract<63:56>(v3044)
  t328 = extract<55:48>(v3044)
  t329 = extract<47:40>(v3044)
  t330 = extract<39:32>(v3044)
  t331 = extract<31:24>(v3044)
  t332 = extract<23:16>(v3044)
  t333 = extract<15:8>(v3044)
  t334 = extract<63:56>(v3070)
  t335 = extract<55:48>(v3070)
  t336 = extract<47:40>(v3070)
  t337 = extract<39:32>(v3070)
  t338 = extract<31:24>(v3070)
  t339 = extract<23:16>(v3070)
  t340 = extract<15:8>(v3070)
  t341 = extract<63:56>(v3096)
  t342 = extract<55:48>(v3096)
  t343 = extract<47:40>(v3096)
  t344 = extract<39:32>(v3096)
  t345 = extract<31:24>(v3096)
  t346 = extract<23:16>(v3096)
  t347 = extract<15:8>(v3096)
  t348 = extract<63:56>(v3109)
  t349 = extract<55:48>(v3109)
  t350 = extract<47:40>(v3109)
  t351 = extract<39:32>(v3109)
  t352 = extract<31:24>(v3109)
  t353 = extract<23:16>(v3109)
  t354 = extract<15:8>(v3109)
  t355 = extract<63:56>(v3122)
  t356 = extract<55:48>(v3122)
  t357 = extract<47:40>(v3122)
  t358 = extract<39:32>(v3122)
  t359 = extract<31:24>(v3122)
  t360 = extract<23:16>(v3122)
  t361 = extract<15:8>(v3122)
  t362 = extract<63:56>(v3135)
  t363 = extract<55:48>(v3135)
  t364 = extract<47:40>(v3135)
  t365 = extract<39:32>(v3135)
  t366 = extract<31:24>(v3135)
  t367 = extract<23:16>(v3135)
  t368 = extract<15:8>(v3135)
  t369 = extract<63:56>(v3150)
  t370 = extract<55:48>(v3150)
  t371 = extract<47:40>(v3150)
  t372 = extract<39:32>(v3150)
  t373 = extract<31:24>(v3150)
  t374 = extract<23:16>(v3150)
  t375 = extract<15:8>(v3150)
  t376 = extract<63:56>(v3148)
  t377 = extract<55:48>(v3148)
  t378 = extract<47:40>(v3148)
  t379 = extract<39:32>(v3148)
  t380 = extract<31:24>(v3148)
  t381 = extract<23:16>(v3148)
  t382 = extract<15:8>(v3148)
  t383 = extract<63:56>(v3585)
  t384 = extract<55:48>(v3585)
  t385 = extract<47:40>(v3585)
  t386 = extract<39:32>(v3585)
  t387 = extract<31:24>(v3585)
  t388 = extract<23:16>(v3585)
  t389 = extract<15:8>(v3585)
  t390 = extract<63:56>(v3747)
  t391 = extract<55:48>(v3747)
  t392 = extract<47:40>(v3747)
  t393 = extract<39:32>(v3747)
  t394 = extract<31:24>(v3747)
  t395 = extract<23:16>(v3747)
  t396 = extract<15:8>(v3747)
  t397 = extract<63:56>(v3880)
  t398 = extract<55:48>(v3880)
  t399 = extract<47:40>(v3880)
  t400 = extract<39:32>(v3880)
  t401 = extract<31:24>(v3880)
  t402 = extract<23:16>(v3880)
  t403 = extract<15:8>(v3880)
  t404 = extract<63:56>(v4064)
  t405 = extract<55:48>(v4064)
  t406 = extract<47:40>(v4064)
  t407 = extract<39:32>(v4064)
  t408 = extract<31:24>(v4064)
  t409 = extract<23:16>(v4064)
  t410 = extract<15:8>(v4064)
  t411 = extract<63:56>(v5183)
  t412 = extract<55:48>(v5183)
  t413 = extract<47:40>(v5183)
  t414 = extract<39:32>(v5183)
  t415 = extract<31:24>(v5183)
  t416 = extract<23:16>(v5183)
  t417 = extract<15:8>(v5183)
  t418 = extract<63:56>(v5539)
  t419 = extract<55:48>(v5539)
  t420 = extract<47:40>(v5539)
  t421 = extract<39:32>(v5539)
  t422 = extract<31:24>(v5539)
  t423 = extract<23:16>(v5539)
  t424 = extract<15:8>(v5539)
  t425 = extract<63:56>(v5795)
  t426 = extract<55:48>(v5795)
  t427 = extract<47:40>(v5795)
  t428 = extract<39:32>(v5795)
  t429 = extract<31:24>(v5795)
  t430 = extract<23:16>(v5795)
  t431 = extract<15:8>(v5795)
  t432 = extract<63:56>(v6343)
  t433 = extract<55:48>(v6343)
  t434 = extract<47:40>(v6343)
  t435 = extract<39:32>(v6343)
  t436 = extract<31:24>(v6343)
  t437 = extract<23:16>(v6343)
  t438 = extract<15:8>(v6343)
  t439 = (v6438 - v6445)
  t440 = (extract<31:0>(v6464) & extract<31:0>(v6385))
  t441 = extract<63:56>(v6530)
  t442 = extract<55:48>(v6530)
  t443 = extract<47:40>(v6530)
  t444 = extract<39:32>(v6530)
  t445 = extract<31:24>(v6529)
  t446 = extract<23:16>(v6529)
  t447 = extract<15:8>(v6529)
  t448 = (v7720 - v7727)
  t449 = extract<63:56>(v7893)
  t450 = extract<55:48>(v7893)
  t451 = extract<47:40>(v7893)
  t452 = extract<39:32>(v7893)
  t453 = extract<31:24>(v7893)
  t454 = extract<23:16>(v7893)
  t455 = extract<15:8>(v7893)
  t456 = extract<63:56>(v7975)
  t457 = extract<55:48>(v7975)
  t458 = extract<47:40>(v7975)
  t459 = extract<39:32>(v7975)
  t460 = extract<31:24>(v7975)
  t461 = extract<23:16>(v7975)
  t462 = extract<15:8>(v7975)
  t463 = extract<63:56>(v8274)
  t464 = extract<55:48>(v8274)
  t465 = extract<47:40>(v8274)
  t466 = extract<39:32>(v8274)
  t467 = extract<31:24>(v8274)
  t468 = extract<23:16>(v8274)
  t469 = extract<15:8>(v8274)
  t470 = extract<63:56>(v8391)
  t471 = extract<55:48>(v8391)
  t472 = extract<47:40>(v8391)
  t473 = extract<39:32>(v8391)
  t474 = extract<31:24>(v8391)
  t475 = extract<23:16>(v8391)
  t476 = extract<15:8>(v8391)
  t477 = extract<31:0>(v8091)
  t478 = (v8450 | extract<31:0>(v7395))
  t479 = extract<31:0>((v8091 + v7395))
  t480 = (v8461 - v8453)
  t481 = extract<63:56>(v8491)
  t482 = extract<55:48>(v8491)
  t483 = extract<47:40>(v8491)
  t484 = extract<39:32>(v8491)
  t485 = extract<31:24>(v8491)
  t486 = extract<23:16>(v8491)
  t487 = extract<15:8>(v8491)
  t488 = (v8533 & 0x3fffffff)
  t489 = (v8461 & 0x3fffffff)
  t490 = (v8466 & 0x3fffffff)
  t491 = extract<31:0>(v8577)
  t492 = (v8584 & 0x3fffffff)
  t493 = extract<31:0>((v8577 + v8568))
  t494 = (extract<31:0>(v8577) | extract<31:0>(v8568))
  t495 = (v8538 - v8546)
  t496 = (v8554 - v8546)
  t497 = (v8595 + extract<31:0>(v8621))
  t498 = (v8640 & 0x3fffffff)
  t499 = (v8640 - v8598)
  t500 = (v8659 - extract<31:0>(v8638))
  t501 = (0x3fffffff & v8668)
  t502 = extract<63:56>(v8699)
  t503 = extract<55:48>(v8699)
  t504 = extract<47:40>(v8699)
  t505 = extract<39:32>(v8699)
  t506 = extract<31:24>(v8699)
  t507 = extract<23:16>(v8699)
  t508 = extract<15:8>(v8699)
  t509 = extract<31:0>(v8717)
  t510 = (v8587 - v8651)
  t511 = (extract<31:0>(v8568) + extract<31:0>(v8621))
  t512 = (v8767 & 0x3fffffff)
  t513 = (v8677 - v8651)
  t514 = extract<63:56>(v8809)
  t515 = extract<55:48>(v8809)
  t516 = extract<47:40>(v8809)
  t517 = extract<39:32>(v8809)
  t518 = extract<31:24>(v8809)
  t519 = extract<23:16>(v8809)
  t520 = extract<15:8>(v8809)
  t521 = extract<63:56>(v8846)
  t522 = extract<55:48>(v8846)
  t523 = extract<47:40>(v8846)
  t524 = extract<39:32>(v8846)
  t525 = extract<31:24>(v8846)
  t526 = extract<23:16>(v8846)
  t527 = extract<15:8>(v8846)
  t528 = extract<63:56>(v8859)
  t529 = extract<55:48>(v8859)
  t530 = extract<47:40>(v8859)
  t531 = extract<39:32>(v8859)
  t532 = extract<31:24>(v8859)
  t533 = extract<23:16>(v8859)
  t534 = extract<15:8>(v8859)
  t535 = extract<63:56>(v8872)
  t536 = extract<55:48>(v8872)
  t537 = extract<47:40>(v8872)
  t538 = extract<39:32>(v8872)
  t539 = extract<31:24>(v8872)
  t540 = extract<23:16>(v8872)
  t541 = extract<15:8>(v8872)
  t542 = extract<63:56>(v8885)
  t543 = extract<55:48>(v8885)
  t544 = extract<47:40>(v8885)
  t545 = extract<39:32>(v8885)
  t546 = extract<31:24>(v8885)
  t547 = extract<23:16>(v8885)
  t548 = extract<15:8>(v8885)
  t549 = (v8598 + extract<31:0>(v8638))
  t550 = -(v8900)
  t551 = (v8909 & 0x3fffffff)
  t552 = (((extract<7:0>(v8717) + v8714) + (((((~(v8615) & ~(v8619)) == 1) ? 0x1 : 0x0) & ((v8781 == 1) ? 0x1 : 0x0)) | (((~(v8736) & ~(v8740)) == 1) ? 0x1 : 0x0))) - ((((((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8717) | extract<7:0>(v8699))))
  t553 = zext<?>(v9000)
  t554 = extract<63:56>(v9390)
  t555 = extract<55:48>(v9390)
  t556 = extract<47:40>(v9390)
  t557 = extract<39:32>(v9390)
  t558 = extract<31:24>(v9390)
  t559 = extract<23:16>(v9390)
  t560 = extract<15:8>(v9390)
  t561 = extract<63:56>(v9546)
  t562 = extract<55:48>(v9546)
  t563 = extract<47:40>(v9546)
  t564 = extract<39:32>(v9546)
  t565 = extract<31:24>(v9546)
  t566 = extract<23:16>(v9546)
  t567 = extract<15:8>(v9546)
  t568 = extract<63:56>(v9629)
  t569 = extract<55:48>(v9629)
  t570 = extract<47:40>(v9629)
  t571 = extract<39:32>(v9629)
  t572 = extract<31:24>(v9629)
  t573 = extract<23:16>(v9629)
  t574 = extract<15:8>(v9629)
  t575 = extract<63:56>(v9719)
  t576 = extract<55:48>(v9719)
  t577 = extract<47:40>(v9719)
  t578 = extract<39:32>(v9719)
  t579 = extract<31:24>(v9719)
  t580 = extract<23:16>(v9719)
  t581 = extract<15:8>(v9719)
  t582 = extract<7:0>(v9930)
  t583 = (0x2 * extract<7:0>(v9930))
  t584 = (0x3 * extract<7:0>(v9930))
  t585 = (0x4 * extract<7:0>(v9930))
  t586 = (0x5 * extract<7:0>(v9930))
  t587 = (0x6 * extract<7:0>(v9930))
  t588 = (0x7 * extract<7:0>(v9930))
  t589 = (0x8 * extract<7:0>(v9930))
  t590 = (0x9 * extract<7:0>(v9930))
  t591 = (0xa * extract<7:0>(v9930))
  t592 = (0xb * extract<7:0>(v9930))
  t593 = (0xc * extract<7:0>(v9930))
  t594 = (0xd * extract<7:0>(v9930))
  t595 = (0xe * extract<7:0>(v9930))
  t596 = (0xf * extract<7:0>(v9930))
  t597 = (0x10 * extract<7:0>(v9930))
  t598 = (0x11 * extract<7:0>(v9930))
  t599 = (0x12 * extract<7:0>(v9930))
  t600 = (0x13 * extract<7:0>(v9930))
  t601 = (0x14 * extract<7:0>(v9930))
  t602 = (0x15 * extract<7:0>(v9930))
  t603 = (0x16 * extract<7:0>(v9930))
  t604 = (0x17 * extract<7:0>(v9930))
  t605 = (0x18 * extract<7:0>(v9930))
  t606 = (0x19 * extract<7:0>(v9930))
  t607 = (0x1a * extract<7:0>(v9930))
  t608 = (0x1b * extract<7:0>(v9930))
  t609 = (0x1c * extract<7:0>(v9930))
  t610 = (0x1d * extract<7:0>(v9930))
  t611 = (0x1e * extract<7:0>(v9930))
  t612 = (0x1f * extract<7:0>(v9930))
  t613 = (0x20 * extract<7:0>(v9930))
  t614 = (0x21 * extract<7:0>(v9930))
  t615 = (0x22 * extract<7:0>(v9930))
  t616 = (0x23 * extract<7:0>(v9930))
  t617 = (0x24 * extract<7:0>(v9930))
  t618 = (0x25 * extract<7:0>(v9930))
  t619 = (0x26 * extract<7:0>(v9930))
  t620 = (0x27 * extract<7:0>(v9930))
  t621 = (0x28 * extract<7:0>(v9930))
  t622 = (0x29 * extract<7:0>(v9930))
  t623 = (0x2a * extract<7:0>(v9930))
  t624 = (0x2b * extract<7:0>(v9930))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d72f4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14224f157: mov rbp, rsp
    rbp = v2783;

    // 0x14224f168: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14224f173: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x14224f1b9: mov r13, rdx
    r13 = v2908;

    // 0x14224f1bc: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14224f1ef: mov rcx, r8
    rcx = v2944;

    // 0x14224f202: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14224f20b: imul rdx, r14
    rdx = v2964;

    // 0x14224f215: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14224f22d: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14224f239: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14224f248: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14224f257: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14224f266: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14224f272: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14224f281: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14224f290: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14224f29f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14224f2ab: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14224f2b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14224f2c2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14224f2ec: mov rcx, r8
    rcx = v2944;

    // 0x14224f2ff: imul rdx, r14
    rdx = v3210;

    // 0x14224f324: mov rcx, r8
    rcx = v2944;

    // 0x14224f337: imul rdx, r14
    rdx = v3272;

    // 0x14224f35c: mov rcx, r8
    rcx = v2944;

    // 0x14224f36f: imul rdx, r14
    rdx = v3334;

    // 0x14224f394: mov rcx, r8
    rcx = v2944;

    // 0x14224f3a7: imul rdx, r14
    rdx = v3396;

    // 0x14224f3e9: imul rdx, r14
    rdx = v3465;

    // 0x14224f3ed: mov rcx, r8
    rcx = v2944;

    // 0x14224f40d: add rax, rsi
    rax = v3513;

    // 0x14224f41d: mov rdx, r11
    rdx = v2912;

    // 0x14224f427: sub rdx, rbx
    rdx = t1;

    // 0x14224f42a: add rdx, rcx
    rdx = t2;

    // 0x14224f437: add rcx, rdx
    rcx = t3;

    // 0x14224f43a: imul rcx, r14
    rcx = v3573;

    // 0x14224f43e: add rcx, rbx
    rcx = t4;

    // 0x14224f479: imul rdx, r14
    rdx = v3634;

    // 0x14224f47d: mov r9, r8
    r9 = v2944;

    // 0x14224f480: mov rcx, r8
    rcx = v2944;

    // 0x14224f4a0: add rax, rsi
    rax = v3684;

    // 0x14224f4b0: mov rdx, r11
    rdx = v2912;

    // 0x14224f4b3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3122;

    // 0x14224f4ba: sub rdx, r8
    rdx = t5;

    // 0x14224f4bd: add rdx, rcx
    rdx = t6;

    // 0x14224f4ca: add rcx, rdx
    rcx = t7;

    // 0x14224f4cd: imul rcx, r14
    rcx = v3735;

    // 0x14224f4d1: add rcx, r8
    rcx = t8;

    // 0x14224f50c: imul rdx, r14
    rdx = v3796;

    // 0x14224f510: mov rcx, r9
    rcx = v3646;

    // 0x14224f530: add rax, rsi
    rax = v3844;

    // 0x14224f533: mov rcx, r8
    rcx = v3715;

    // 0x14224f536: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3135;

    // 0x14224f53a: sub rcx, rbx
    rcx = t9;

    // 0x14224f53d: imul rcx, r14
    rcx = v3868;

    // 0x14224f541: add rcx, rbx
    rcx = t10;

    // 0x14224f56c: mov r8, rdi
    r8 = v2829;

    // 0x14224f57f: imul rdx, r14
    rdx = v3931;

    // 0x14224f583: mov rcx, r9
    rcx = v3646;

    // 0x14224f5ab: add rax, rsi
    rax = v3990;

    // 0x14224f5bb: mov rdx, r11
    rdx = v2912;

    // 0x14224f5be: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3150;

    // 0x14224f5c5: sub rdx, rdi
    rdx = t11;

    // 0x14224f5c8: add rdx, rcx
    rdx = t12;

    // 0x14224f5d5: add rcx, rdx
    rcx = t13;

    // 0x14224f5d8: imul rcx, r14
    rcx = v4052;

    // 0x14224f5dc: add rcx, rdi
    rcx = t14;

    // 0x14224f60e: mov rdi, rax
    rdi = v4087;

    // 0x14224f663: imul rsi, r14
    rsi = v4181;

    // 0x14224f66a: imul rax, r14
    rax = v4126;

    // 0x14224f6a8: mov r14, qword ptr [rbp - 0x68]
    r14 = v3083;

    // 0x14224f6ac: mov rsi, r14
    rsi = v4309;

    // 0x14224f6bd: mov rax, rsi
    rax = v4313;

    // 0x14224f6c3: mov rcx, rax
    rcx = v4324;

    // 0x14224f6d8: mov rdx, r14
    rdx = v4309;

    // 0x14224f6f4: mov rdi, r11
    rdi = v2912;

    // 0x14224f6f7: mov r14, r11
    r14 = v2912;

    // 0x14224f708: add rax, rcx
    rax = v4329;

    // 0x14224f734: mov rdi, rax
    rdi = v4420;

    // 0x14224f73b: mov r9, rax
    r9 = v4420;

    // 0x14224f77b: mov r8, rax
    r8 = v4420;

    // 0x14224f7ec: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3057;

    // 0x14224f7f3: mov rax, rsi
    rax = v4795;

    // 0x14224f80a: mov r8, qword ptr [rbp - 0x20]
    r8 = v3919;

    // 0x14224f821: mov r13, rdi
    r13 = v4830;

    // 0x14224f841: mov rbx, rax
    rbx = v4859;

    // 0x14224f86b: mov rcx, r14
    rcx = v4388;

    // 0x14224f877: imul rax, qword ptr [rbp - 0x28]
    rax = v4915;

    // 0x14224f87f: mov rdx, r10
    rdx = v4799;

    // 0x14224f888: mov rdi, rsi
    rdi = v4795;

    // 0x14224f8a5: mov r14, r8
    r14 = v4811;

    // 0x14224f8b3: sub rdx, rsi
    rdx = v4984;

    // 0x14224f8c6: add r11, rsi
    r11 = v5014;

    // 0x14224f8c9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2878;

    // 0x14224f8d1: add r11, rax
    r11 = v5022;

    // 0x14224f8d4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3083;

    // 0x14224f8d8: mov rax, rdi
    rax = v5044;

    // 0x14224f8f0: mov rcx, rax
    rcx = v5059;

    // 0x14224f900: mov rdx, rdi
    rdx = v5044;

    // 0x14224f918: mov r8, rax
    r8 = v5096;

    // 0x14224f920: mov rax, r9
    rax = v5030;

    // 0x14224f927: mov r9, qword ptr [r12 + r10]
    r9 = v3044;

    // 0x14224f95b: add r9, rdi
    r9 = v5125;

    // 0x14224f96d: add r8, rcx
    r8 = v5064;

    // 0x14224f9a2: mov rsi, r8
    rsi = v5217;

    // 0x14224f9a9: mov r10, r8
    r10 = v5217;

    // 0x14224f9ec: mov r9, r8
    r9 = v5217;

    // 0x14224fa2f: mov rax, qword ptr [rbp - 0x88]
    rax = v5127;

    // 0x14224fa36: mov rax, qword ptr [rax + rdi]
    rax = v3044;

    // 0x14224fa41: mov rax, qword ptr [rbp - 0x40]
    rax = v5202;

    // 0x14224fa45: mov rdi, qword ptr [rax + rdi]
    rdi = v3044;

    // 0x14224fa81: mov r14, qword ptr [rbp - 0x20]
    r14 = v3919;

    // 0x14224fa88: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4401;

    // 0x14224faa0: mov r9, qword ptr [rbp - 0x60]
    r9 = v2912;

    // 0x14224faaa: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2931;

    // 0x14224faae: imul r15, rsi
    r15 = v5677;

    // 0x14224facb: add r15, rcx
    r15 = v5709;

    // 0x14224fae9: mov r8, qword ptr [rbp - 0x50]
    r8 = v3646;

    // 0x14224faed: mov rcx, r8
    rcx = v5751;

    // 0x14224fb00: imul rdx, rsi
    rdx = v5765;

    // 0x14224fb04: mov r15, rsi
    r15 = v5685;

    // 0x14224fb0d: add rdi, qword ptr [rbp - 0x98]
    rdi = v5554;

    // 0x14224fb65: mov rdi, r8
    rdi = v5751;

    // 0x14224fb68: mov rcx, r8
    rcx = v5751;

    // 0x14224fb7b: imul rdx, r15
    rdx = v5898;

    // 0x14224fba1: mov rcx, r8
    rcx = v5751;

    // 0x14224fbb4: imul rdx, r15
    rdx = v5968;

    // 0x14224fbcb: mov rcx, rdi
    rcx = v5884;

    // 0x14224fbde: imul rdx, r15
    rdx = v6017;

    // 0x14224fbf5: mov rdx, r8
    rdx = v5751;

    // 0x14224fc08: imul rcx, r15
    rcx = v6066;

    // 0x14224fc23: mov r12, qword ptr [rbp - 0x30]
    r12 = v2972;

    // 0x14224fc27: mov rdi, r12
    rdi = v6107;

    // 0x14224fc2a: xor rdi, rdx
    rdi = t15;

    // 0x14224fc2d: imul rdi, rdx
    rdi = t16;

    // 0x14224fc31: mov rcx, rdi
    rcx = v6118;

    // 0x14224fc34: shr rcx, 0x3c
    rcx = t17;

    // 0x14224fc38: mov r11, rdi
    r11 = v6118;

    // 0x14224fc3b: shr r11, 0x20
    r11 = t18;

    // 0x14224fc3f: shr r11, cl
    r11 = t19;

    // 0x14224fc4c: mov r9, r12
    r9 = v6107;

    // 0x14224fc4f: xor r9, r8
    r9 = t20;

    // 0x14224fc52: imul r9, r8
    r9 = t21;

    // 0x14224fc56: mov rcx, r9
    rcx = v6158;

    // 0x14224fc59: shr rcx, 0x3c
    rcx = t22;

    // 0x14224fc5d: mov rsi, r9
    rsi = v6158;

    // 0x14224fc60: shr rsi, 0x20
    rsi = t23;

    // 0x14224fc64: shr rsi, cl
    rsi = t24;

    // 0x14224fc67: xor r11, rdi
    r11 = t25;

    // 0x14224fc6a: imul r11, rdx
    r11 = t26;

    // 0x14224fc6e: xor rsi, r9
    rsi = t27;

    // 0x14224fc71: imul rsi, r8
    rsi = t28;

    // 0x14224fc7f: mov r8, r12
    r8 = v6107;

    // 0x14224fc82: xor r8, rdi
    r8 = t29;

    // 0x14224fc85: imul r8, rdi
    r8 = t30;

    // 0x14224fc89: mov rcx, r8
    rcx = v6220;

    // 0x14224fc8c: shr rcx, 0x3c
    rcx = t31;

    // 0x14224fc90: mov rdx, r8
    rdx = v6220;

    // 0x14224fc93: shr rdx, 0x20
    rdx = t32;

    // 0x14224fc97: shr rdx, cl
    rdx = t33;

    // 0x14224fc9a: xor rdx, r8
    rdx = t34;

    // 0x14224fc9d: imul rdx, rdi
    rdx = t35;

    // 0x14224fca1: xor rdx, rsi
    rdx = t36;

    // 0x14224fcae: mov r8, r12
    r8 = v6107;

    // 0x14224fcb1: xor r8, rdi
    r8 = t37;

    // 0x14224fcb4: imul r8, rdi
    r8 = t38;

    // 0x14224fcb8: mov rcx, r8
    rcx = v6278;

    // 0x14224fcbb: shr rcx, 0x3c
    rcx = t39;

    // 0x14224fcbf: mov r9, r8
    r9 = v6278;

    // 0x14224fcc2: shr r9, 0x20
    r9 = t40;

    // 0x14224fcc6: shr r9, cl
    r9 = t41;

    // 0x14224fcd3: xor rcx, rdx
    rcx = t42;

    // 0x14224fcd6: xor r9, r8
    r9 = t43;

    // 0x14224fcd9: imul r9, rdi
    r9 = t44;

    // 0x14224fcdd: xor r9, rsi
    r9 = t45;

    // 0x14224fcea: xor rdi, r9
    rdi = t46;

    // 0x14224fced: xor r11, rsi
    r11 = t47;

    // 0x14224fd01: add rdx, r11
    rdx = t48;

    // 0x14224fd07: or rdi, rcx
    rdi = t49;

    // 0x14224fd0a: sete r8b
    r8 = t50;

    // 0x14224fd18: mov r9, r12
    r9 = v6107;

    // 0x14224fd1b: xor r9, rdi
    r9 = t51;

    // 0x14224fd1e: imul r9, rdi
    r9 = t52;

    // 0x14224fd22: mov rcx, r9
    rcx = v6398;

    // 0x14224fd25: shr rcx, 0x3c
    rcx = t53;

    // 0x14224fd29: mov r11, r9
    r11 = v6398;

    // 0x14224fd2c: shr r11, 0x20
    r11 = t54;

    // 0x14224fd30: shr r11, cl
    r11 = t55;

    // 0x14224fd33: xor r11, r9
    r11 = t56;

    // 0x14224fd36: imul r11, rdi
    r11 = t57;

    // 0x14224fd3a: xor r11, rsi
    r11 = t58;

    // 0x14224fd4c: sete sil
    rsi = t59;

    // 0x14224fd50: mov rbx, rsi
    rbx = v6462;

    // 0x14224fd5d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3083;

    // 0x14224fd61: mov r9, r11
    r9 = v6468;

    // 0x14224fd64: xor r9, rdi
    r9 = v6466;

    // 0x14224fd6b: mov rcx, r9
    rcx = v6479;

    // 0x14224fd72: mov rsi, r9
    rsi = v6479;

    // 0x14224fd8b: and ebx, r8d
    rbx = t60;

    // 0x14224fda3: mov r8, r11
    r8 = v6468;

    // 0x14224fda6: xor r8, rdi
    r8 = v6559;

    // 0x14224fdad: mov rcx, r8
    rcx = v6570;

    // 0x14224fdb4: mov rax, r8
    rax = v6570;

    // 0x14224fdd2: mov r8, r11
    r8 = v6468;

    // 0x14224fdd5: xor r8, rdi
    r8 = v6617;

    // 0x14224fddc: mov rcx, r8
    rcx = v6628;

    // 0x14224fde3: mov r9, r8
    r9 = v6628;

    // 0x14224fe1e: mov r8, r11
    r8 = v6468;

    // 0x14224fe21: xor r8, rsi
    r8 = v6700;

    // 0x14224fe28: mov rcx, r8
    rcx = v6711;

    // 0x14224fe2f: mov r9, r8
    r9 = v6711;

    // 0x14224fe50: imul rdx, rbx
    rdx = t61;

    // 0x14224fe54: mov rsi, r14
    rsi = v5632;

    // 0x14224fe73: sub rsi, rdx
    rsi = t62;

    // 0x14224fe76: imul rsi, r8
    rsi = v6808;

    // 0x14224fe84: mov rbx, r8
    rbx = v6834;

    // 0x14224fe95: mov r8, r11
    r8 = v6468;

    // 0x14224fe98: xor r8, rdi
    r8 = v6842;

    // 0x14224fe9f: mov rcx, r8
    rcx = v6853;

    // 0x14224fea6: mov r9, r8
    r9 = v6853;

    // 0x14224fec8: add rsi, rdx
    rsi = t63;

    // 0x14224fecb: mov rcx, r9
    rcx = v6911;

    // 0x14224fece: sub rcx, rsi
    rcx = t64;

    // 0x14224fedb: add r12, rcx
    r12 = t65;

    // 0x14224fee2: add r12, rsi
    r12 = v6929;

    // 0x14224feef: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3163;

    // 0x14224fef6: mov rdi, r11
    rdi = v6971;

    // 0x14224ff00: mov rcx, rdi
    rcx = v6982;

    // 0x14224ff07: mov rsi, rdi
    rsi = v6982;

    // 0x14224ff1e: mov r9, r11
    r9 = v6971;

    // 0x14224ff28: mov rcx, r9
    rcx = v7029;

    // 0x14224ff2f: mov rdi, r9
    rdi = v7029;

    // 0x14224ff51: mov r8, r11
    r8 = v6971;

    // 0x14224ff5b: mov rcx, r8
    rcx = v7091;

    // 0x14224ff62: mov r9, r8
    r9 = v7091;

    // 0x14224ff90: mov r8, qword ptr [rbp - 0x10]
    r8 = v2910;

    // 0x14224ff97: mov r15, r14
    r15 = v5632;

    // 0x14224ffa7: sub rdx, r12
    rdx = t66;

    // 0x14224ffc8: mov r8, r11
    r8 = v6971;

    // 0x14224ffd2: mov rcx, r8
    rcx = v7223;

    // 0x14224ffd9: mov r9, r8
    r9 = v7223;

    // 0x142250009: mov r8, r11
    r8 = v6971;

    // 0x142250013: mov rcx, r8
    rcx = v7300;

    // 0x14225001a: mov r9, r8
    r9 = v7300;

    // 0x142250037: sub r9, r12
    r9 = t67;

    // 0x14225003a: sub r9, rdx
    r9 = v7367;

    // 0x142250047: add rsi, r9
    rsi = t68;

    // 0x142250054: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3148;

    // 0x14225005b: mov r11, r13
    r11 = v7395;

    // 0x14225005e: xor r11, r9
    r11 = t69;

    // 0x142250061: imul r11, r9
    r11 = t70;

    // 0x142250065: mov rcx, r11
    rcx = v7406;

    // 0x142250068: shr rcx, 0x3c
    rcx = t71;

    // 0x14225006c: mov r8, r11
    r8 = v7406;

    // 0x14225006f: shr r8, 0x20
    r8 = t72;

    // 0x142250073: shr r8, cl
    r8 = t73;

    // 0x142250080: mov r14, r13
    r14 = v7395;

    // 0x142250083: xor r14, rbx
    r14 = t74;

    // 0x142250086: imul r14, rbx
    r14 = t75;

    // 0x14225008a: mov rcx, r14
    rcx = v7446;

    // 0x14225008d: shr rcx, 0x3c
    rcx = t76;

    // 0x142250091: mov rdi, r14
    rdi = v7446;

    // 0x142250094: shr rdi, 0x20
    rdi = t77;

    // 0x142250098: shr rdi, cl
    rdi = t78;

    // 0x14225009b: xor r8, r11
    r8 = t79;

    // 0x14225009e: imul r8, r9
    r8 = t80;

    // 0x1422500a2: xor rdi, r14
    rdi = t81;

    // 0x1422500a5: imul rdi, rbx
    rdi = t82;

    // 0x1422500a9: xor r8, rdi
    r8 = t83;

    // 0x1422500b6: xor r11, r8
    r11 = t84;

    // 0x1422500c3: mov r9, r13
    r9 = v7395;

    // 0x1422500c6: xor r9, r8
    r9 = t85;

    // 0x1422500c9: imul r9, r8
    r9 = t86;

    // 0x1422500cd: mov rcx, r9
    rcx = v7524;

    // 0x1422500d0: shr rcx, 0x3c
    rcx = t87;

    // 0x1422500d4: mov rbx, r9
    rbx = v7524;

    // 0x1422500d7: shr rbx, 0x20
    rbx = t88;

    // 0x1422500db: shr rbx, cl
    rbx = t89;

    // 0x1422500de: xor rbx, r9
    rbx = t90;

    // 0x1422500e1: imul rbx, r8
    rbx = t91;

    // 0x1422500e5: xor rbx, rdi
    rbx = t92;

    // 0x1422500f2: xor rcx, rbx
    rcx = t93;

    // 0x1422500fc: mov rax, qword ptr [rbp - 0x18]
    rax = v2878;

    // 0x142250106: add r8, r12
    r8 = v6961;

    // 0x142250113: sub r9, r8
    r9 = t94;

    // 0x142250121: or rcx, r11
    rcx = t95;

    // 0x142250124: sete bl
    rbx = t96;

    // 0x142250131: mov r14, r13
    r14 = v7395;

    // 0x142250134: xor r14, r11
    r14 = t97;

    // 0x142250137: imul r14, r11
    r14 = t98;

    // 0x14225013b: mov rcx, r14
    rcx = v7652;

    // 0x14225013e: shr rcx, 0x3c
    rcx = t99;

    // 0x142250142: mov r15, r14
    r15 = v7652;

    // 0x142250145: shr r15, 0x20
    r15 = t100;

    // 0x142250149: shr r15, cl
    r15 = t101;

    // 0x14225015e: xor r15, r14
    r15 = t102;

    // 0x142250161: imul r15, r11
    r15 = t103;

    // 0x142250165: xor r15, rdi
    r15 = t104;

    // 0x14225017a: sete al
    rax = t105;

    // 0x142250182: mov r14, rax
    r14 = v7743;

    // 0x14225018f: mov r11, r13
    r11 = v7395;

    // 0x142250192: xor r11, r10
    r11 = t106;

    // 0x142250195: imul r11, r10
    r11 = t107;

    // 0x142250199: mov rcx, r11
    rcx = v7763;

    // 0x14225019c: shr rcx, 0x3c
    rcx = t108;

    // 0x1422501a0: mov rbx, r11
    rbx = v7763;

    // 0x1422501a3: shr rbx, 0x20
    rbx = t109;

    // 0x1422501a7: shr rbx, cl
    rbx = t110;

    // 0x1422501aa: xor rbx, r11
    rbx = t111;

    // 0x1422501ad: imul rbx, r10
    rbx = t112;

    // 0x1422501b1: xor rbx, rdi
    rbx = t113;

    // 0x1422501b4: sub rbx, r12
    rbx = t114;

    // 0x1422501b7: sub rbx, rdx
    rbx = v7810;

    // 0x1422501ba: sub rbx, rsi
    rbx = v7818;

    // 0x1422501bd: sub rbx, r9
    rbx = v7826;

    // 0x1422501ca: add rax, rbx
    rax = t115;

    // 0x1422501cd: add r8, qword ptr [rbp - 0x100]
    r8 = t116;

    // 0x1422501d4: add r8, r9
    r8 = v7852;

    // 0x1422501e1: add rcx, r8
    rcx = t117;

    // 0x1422501ef: add rcx, rax
    rcx = v7870;

    // 0x1422501f6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7331;

    // 0x1422501fa: or r11, qword ptr [rbp - 0x70]
    r11 = v7179;

    // 0x1422501fe: mov r10, qword ptr [rbp - 0x28]
    r10 = v7615;

    // 0x142250202: mov rax, r10
    rax = v7921;

    // 0x142250205: or rax, qword ptr [rbp - 0x50]
    rax = v6788;

    // 0x142250209: mov r9, qword ptr [rbp - 0x40]
    r9 = v6882;

    // 0x14225020d: or rax, r9
    rax = v7925;

    // 0x142250210: or rax, r11
    rax = v7934;

    // 0x142250213: or rax, r14
    rax = v7941;

    // 0x142250216: mov rdx, rax
    rdx = v7948;

    // 0x142250219: mov rax, qword ptr [rbp - 0xa8]
    rax = v3044;

    // 0x142250220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2972;

    // 0x142250224: sub rax, rcx
    rax = t118;

    // 0x142250227: imul rax, rdx
    rax = v7961;

    // 0x14225022b: mov rbx, rdx
    rbx = v7955;

    // 0x14225022e: add rax, rcx
    rax = t119;

    // 0x142250238: mov rax, rcx
    rax = v7959;

    // 0x14225023b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3018;

    // 0x142250242: sub rax, r8
    rax = t120;

    // 0x14225024e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2848;

    // 0x142250252: or rsi, rdi
    rsi = v8017;

    // 0x142250255: or rsi, r9
    rsi = v7932;

    // 0x142250258: mov r9, r11
    r9 = v7914;

    // 0x14225025f: or rsi, r11
    rsi = v7914;

    // 0x142250266: add rsi, r8
    rsi = v7996;

    // 0x142250269: or r14, r10
    r14 = v7921;

    // 0x14225026c: mov r10, qword ptr [rbp - 0x20]
    r10 = v3919;

    // 0x142250279: mov r11, qword ptr [rbp - 0x120]
    r11 = v5539;

    // 0x142250280: mov r15, r11
    r15 = v8091;

    // 0x142250283: shr r15, cl
    r15 = t121;

    // 0x142250286: sub r15, rsi
    r15 = t122;

    // 0x142250291: add r15, rsi
    r15 = v8057;

    // 0x142250294: mov rax, rdi
    rax = v8017;

    // 0x1422502b5: or rax, r9
    rax = v8033;

    // 0x1422502b8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3005;

    // 0x1422502bf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5164;

    // 0x1422502c6: lea rdi, [rdx + rcx]
    rdi = v8188;

    // 0x1422502ce: mov r9, rax
    r9 = v8181;

    // 0x1422502d5: mov rax, qword ptr [rbp - 0x58]
    rax = v3135;

    // 0x1422502d9: add rax, rdx
    rax = v8211;

    // 0x1422502dc: sub rax, rdi
    rax = v8213;

    // 0x1422502e3: add rdi, rsi
    rdi = v8160;

    // 0x1422502e6: add rdi, rax
    rdi = v8229;

    // 0x1422502ed: mov rax, r8
    rax = v7996;

    // 0x1422502f0: sub rax, rcx
    rax = t123;

    // 0x1422502f3: imul rax, rbx
    rax = v8262;

    // 0x1422502f7: add rax, rcx
    rax = t124;

    // 0x142250325: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2912;

    // 0x142250330: imul rcx, qword ptr [rbp - 0x48]
    rcx = t125;

    // 0x142250335: sub rax, rcx
    rax = t126;

    // 0x142250342: add rdx, rax
    rdx = t127;

    // 0x142250353: add rcx, rax
    rcx = t128;

    // 0x142250360: add rax, rcx
    rax = t129;

    // 0x142250363: mov rsi, rbx
    rsi = v7973;

    // 0x14225036a: imul rdx, rbx
    rdx = v8342;

    // 0x14225036e: add rax, rdx
    rax = t130;

    // 0x142250389: mov rax, qword ptr [rbp - 0xe0]
    rax = v4401;

    // 0x1422503a0: mov eax, r11d
    rax = t131;

    // 0x1422503a3: or eax, r13d
    rax = t132;

    // 0x1422503a6: lea edi, [r11 + r13]
    rdi = t133;

    // 0x1422503aa: mov ebx, edi
    rbx = t133;

    // 0x1422503ac: sub edi, eax
    rdi = t134;

    // 0x1422503ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3070;

    // 0x1422503b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3031;

    // 0x1422503bc: sub rcx, rax
    rcx = t135;

    // 0x1422503bf: imul rcx, rsi
    rcx = v8479;

    // 0x1422503c3: add rcx, rax
    rcx = t136;

    // 0x1422503cd: add rax, r8
    rax = t137;

    // 0x1422503db: mov ecx, r11d
    rcx = t138;

    // 0x1422503e3: and ecx, eax
    rcx = t139;

    // 0x1422503e5: and ebx, eax
    rbx = t140;

    // 0x1422503e7: and edi, eax
    rdi = t141;

    // 0x1422503ef: mov rdx, r13
    rdx = v7395;

    // 0x1422503f2: mov r12, r13
    r12 = v7395;

    // 0x1422503f5: shr rdx, 0x1e
    rdx = t142;

    // 0x1422503f9: mov rax, r11
    rax = v8091;

    // 0x1422503fc: shr rax, 0x1e
    rax = t143;

    // 0x142250400: mov r13d, eax
    r13 = t144;

    // 0x142250403: and r13d, r9d
    r13 = t145;

    // 0x142250406: lea r10d, [rax + rdx]
    r10 = t146;

    // 0x14225040a: or eax, edx
    rax = t147;

    // 0x142250410: seta sil
    rsi = t148;

    // 0x142250418: seta cl
    rcx = t149;

    // 0x14225041b: add r10d, esi
    r10 = t150;

    // 0x14225041e: mov ebx, r10d
    rbx = t150;

    // 0x142250421: and ebx, r9d
    rbx = t151;

    // 0x142250424: sub r10d, eax
    r10 = t152;

    // 0x142250427: sub r10d, ecx
    r10 = t153;

    // 0x14225042a: and r9d, r10d
    r9 = t154;

    // 0x14225042d: shl r10, 0x1e
    r10 = t155;

    // 0x142250431: or rdi, r10
    rdi = t156;

    // 0x142250434: shr r12, 0x3c
    r12 = t157;

    // 0x14225043f: shr r11, 0x3c
    r11 = t158;

    // 0x142250443: mov r10d, r11d
    r10 = t159;

    // 0x142250446: or r10b, r12b
    r10 = t160;

    // 0x14225044c: seta r14b
    r14 = t161;

    // 0x14225045a: mov r12, qword ptr [rbp - 0x118]
    r12 = v6086;

    // 0x142250468: add edx, esi
    rdx = t162;

    // 0x142250470: sete dl
    rdx = t163;

    // 0x142250473: and sil, dl
    rsi = t164;

    // 0x142250476: or sil, r14b
    rsi = t165;

    // 0x14225047c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2673;

    // 0x142250483: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7893;

    // 0x14225048e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8241;

    // 0x142250496: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8274;

    // 0x1422504a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8491;

    // 0x1422504ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7975;

    // 0x1422504ba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8391;

    // 0x1422504c5: seta dl
    rdx = t166;

    // 0x1422504c8: add eax, ecx
    rax = t167;

    // 0x1422504ca: neg eax
    rax = t168;

    // 0x1422504d1: sete al
    rax = t169;

    // 0x1422504d4: add r11b, byte ptr [rbp - 0xa0]
    r11 = t170;

    // 0x1422504db: add r11b, sil
    r11 = t171;

    // 0x1422504de: and cl, al
    rcx = t172;

    // 0x1422504e0: or cl, dl
    rcx = t173;

    // 0x1422504e2: add cl, r10b
    rcx = t174;

    // 0x1422504e5: sub r11b, cl
    r11 = t175;

    // 0x1422504f2: and rdi, rax
    rdi = t176;

    // 0x1422504f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8518;

    // 0x1422504fc: sub r8, rcx
    r8 = v8442;

    // 0x1422504ff: add r8, rdi
    r8 = t177;

    // 0x142250502: movzx eax, r11b
    rax = t178;

    // 0x142250506: shl rax, 0x3c
    rax = t179;

    // 0x14225050a: add r8, rax
    r8 = t180;

    // 0x14225050d: mov r14, qword ptr [rbp - 0x60]
    r14 = v2912;

    // 0x142250511: mov rax, qword ptr [rbp - 0x90]
    rax = v8412;

    // 0x14225051b: add rax, rcx
    rax = v9023;

    // 0x14225051e: mov rcx, rax
    rcx = v9031;

    // 0x14225052e: mov r13, qword ptr [rbp - 0x78]
    r13 = v8065;

    // 0x142250536: add rax, r8
    rax = v9043;

    // 0x14225059f: add rdi, qword ptr [rbp - 0x128]
    rdi = t181;

    // 0x1422505a6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6530;

    // 0x1422505aa: imul rdi, rsi
    rdi = t182;

    // 0x1422505ae: mov r8, qword ptr [rbp - 0x110]
    r8 = v6911;

    // 0x1422505b5: sub r8, rdi
    r8 = t183;

    // 0x1422505c2: add rcx, r8
    rcx = t184;

    // 0x1422505c5: imul rdx, rsi
    rdx = t185;

    // 0x1422505c9: imul rax, rsi
    rax = t186;

    // 0x1422505cd: mov r9, qword ptr [rbp - 0x40]
    r9 = v6882;

    // 0x1422505e3: imul r15, rsi
    r15 = t187;

    // 0x1422505f1: imul rsi, r8
    rsi = t188;

    // 0x1422505ff: add r10, r15
    r10 = t189;

    // 0x142250602: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6788;

    // 0x142250606: imul r10, rbx
    r10 = v9217;

    // 0x14225060a: sub r15, r10
    r15 = t190;

    // 0x14225060d: add r8, r15
    r8 = t191;

    // 0x142250614: or r9, rbx
    r9 = v9225;

    // 0x142250617: mov rcx, r14
    rcx = v9019;

    // 0x14225061e: sub r11, rdx
    r11 = t192;

    // 0x14225062b: add rbx, r11
    rbx = t193;

    // 0x14225062e: mov r12, qword ptr [rbp - 0x130]
    r12 = v5612;

    // 0x142250635: add r12, rbx
    r12 = t194;

    // 0x142250638: mov r14, qword ptr [rbp - 0x68]
    r14 = v3083;

    // 0x14225063c: add r14, rbx
    r14 = v9274;

    // 0x14225063f: add rbx, qword ptr [rbp - 0x138]
    rbx = t195;

    // 0x142250654: add rdx, r11
    rdx = t196;

    // 0x142250657: imul r12, r9
    r12 = v9284;

    // 0x14225065b: sub r14, r12
    r14 = t197;

    // 0x14225065e: sub rbx, r12
    rbx = t198;

    // 0x142250661: add rdx, r12
    rdx = t199;

    // 0x142250664: mov r12, qword ptr [rbp - 0x10]
    r12 = v7914;

    // 0x14225066c: sub rbx, r14
    rbx = v9336;

    // 0x14225066f: add rdx, r14
    rdx = v9344;

    // 0x14225067c: add r11, rdx
    r11 = t200;

    // 0x14225067f: mov r14, r13
    r14 = v9051;

    // 0x142250686: add r11, rbx
    r11 = v9376;

    // 0x142250689: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x142250697: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3096;

    // 0x14225069e: mov r13, qword ptr [rbp - 0x98]
    r13 = v5164;

    // 0x1422506a5: add rdx, r13
    rdx = v9411;

    // 0x1422506ad: mov r11, qword ptr [rbp - 0x140]
    r11 = v5183;

    // 0x1422506b4: sub r11, rdx
    r11 = v9427;

    // 0x1422506bb: add rdx, qword ptr [rbp - 0x30]
    rdx = v8160;

    // 0x1422506bf: add rdx, r11
    rdx = v9437;

    // 0x1422506c9: mov r11, qword ptr [rbp - 0x158]
    r11 = v3109;

    // 0x1422506d0: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4152;

    // 0x1422506d7: sub rbx, r11
    rbx = t201;

    // 0x1422506e4: add rdx, rbx
    rdx = t202;

    // 0x1422506e7: imul rdx, r9
    rdx = v9482;

    // 0x1422506eb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3163;

    // 0x1422506f2: sub r9, r11
    r9 = t203;

    // 0x1422506f5: sub r9, rdx
    r9 = t204;

    // 0x1422506fc: mov rbx, r12
    rbx = v9352;

    // 0x1422506ff: add r9, rdx
    r9 = v9490;

    // 0x142250702: add r11, r9
    r11 = t205;

    // 0x142250705: neg r9
    r9 = t206;

    // 0x14225070c: add r9, r11
    r9 = v9526;

    // 0x142250720: mov r9, qword ptr [rbp - 0x60]
    r9 = v2912;

    // 0x142250736: add r9, qword ptr [rbp - 0xf8]
    r9 = t207;

    // 0x14225073d: sub r9, rax
    r9 = t208;

    // 0x142250740: mov r11, r9
    r11 = v9587;

    // 0x14225074d: add r9, r11
    r9 = t209;

    // 0x142250750: imul r9, qword ptr [rbp - 0x70]
    r9 = v9599;

    // 0x142250755: add rax, rdx
    rax = t210;

    // 0x142250762: add rdx, rax
    rdx = t211;

    // 0x142250765: add rdx, r9
    rdx = t212;

    // 0x14225076f: add r13, qword ptr [rbp - 0xf0]
    r13 = v3150;

    // 0x14225077b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5795;

    // 0x142250782: sub rdx, r13
    rdx = v9660;

    // 0x142250789: add r13, qword ptr [rbp - 0x30]
    r13 = v8160;

    // 0x14225078d: add r13, rdx
    r13 = v9670;

    // 0x142250797: add rdi, qword ptr [rbp - 0x100]
    rdi = t213;

    // 0x1422507a8: add rax, rdi
    rax = t214;

    // 0x1422507ab: add rax, qword ptr [rbp - 0x20]
    rax = v9711;

    // 0x1422507b6: mov r12, rcx
    r12 = v9398;

    // 0x1422507b9: sub r15, r8
    r15 = v9231;

    // 0x1422507c6: add rax, r15
    rax = t215;

    // 0x1422507cd: sub r15, rax
    r15 = v9740;

    // 0x1422507da: add rcx, r15
    rcx = t216;

    // 0x1422507e2: sub r15, rcx
    r15 = v9762;

    // 0x1422507ef: add rdx, r15
    rdx = t217;

    // 0x1422507fa: add rsi, qword ptr [rbp - 0xb8]
    rsi = t218;

    // 0x142250801: add rsi, r10
    rsi = t219;

    // 0x142250804: add rsi, r8
    rsi = v9814;

    // 0x142250807: add rsi, rax
    rsi = v9822;

    // 0x14225080a: add rsi, rcx
    rsi = v9830;

    // 0x14225080d: add rsi, rdx
    rsi = v9838;

    // 0x14225081a: add rax, rsi
    rax = t220;

    // 0x14225081d: add rax, qword ptr [rbp - 0x18]
    rax = t221;

    // 0x142250828: pop rbp
    rbp = v2057;

    // 0x140436707: mov rsp, r12
    rsp = v9738;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8125;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8833;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8846;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8859;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8872;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9057;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9390;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9449;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9546;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9629;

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
    rdx = v9682;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140436717: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x1403c8330: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d72f5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d72f69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d72f7e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x88;
    *(uint8_t*)0x7fff001fefe6 = 0xe8;
    *(uint8_t*)0x7fff001fefe5 = 0x1a;
    *(uint8_t*)0x7fff001fefe4 = 0x43;
    *(uint8_t*)0x7fff001fefe3 = 0x27;
    *(uint8_t*)0x7fff001fefe2 = 0x1c;
    *(uint8_t*)0x7fff001fefe1 = 0x3c;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14224f156: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14224f161: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14224f16c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0xa2;
    *(uint8_t*)0x7fff001fed35 = 0x54;
    *(uint8_t*)0x7fff001fed34 = 0x27;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0xf6;
    *(uint8_t*)0x7fff001fed31 = 0x84;
    *(uint64_t*)0x7fff001fed30 = v2816;

    // 0x14224f187: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x32078afc0bb0bab;

    // 0x14224f18d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x14224f19d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc1b52abdbba9d992;

    // 0x14224f1a3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x14224f1b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf637354d80add518;

    // 0x14224f1d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x32078afc0bb0bac;

    // 0x14224f207: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x14224f21a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t313;
    *(uint8_t*)0x7fff001feda6 = t314;
    *(uint8_t*)0x7fff001feda5 = t315;
    *(uint8_t*)0x7fff001feda4 = t316;
    *(uint8_t*)0x7fff001feda3 = t317;
    *(uint8_t*)0x7fff001feda2 = t318;
    *(uint8_t*)0x7fff001feda1 = t319;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x14224f226: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x14224f232: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t320;
    *(uint8_t*)0x7fff001fed76 = t321;
    *(uint8_t*)0x7fff001fed75 = t322;
    *(uint8_t*)0x7fff001fed74 = t323;
    *(uint8_t*)0x7fff001fed73 = t324;
    *(uint8_t*)0x7fff001fed72 = t325;
    *(uint8_t*)0x7fff001fed71 = t326;
    *(uint64_t*)0x7fff001fed70 = v3031;

    // 0x14224f241: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t327;
    *(uint8_t*)0x7fff001fed8e = t328;
    *(uint8_t*)0x7fff001fed8d = t329;
    *(uint8_t*)0x7fff001fed8c = t330;
    *(uint8_t*)0x7fff001fed8b = t331;
    *(uint8_t*)0x7fff001fed8a = t332;
    *(uint8_t*)0x7fff001fed89 = t333;
    *(uint64_t*)0x7fff001fed88 = v3044;

    // 0x14224f250: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3057;

    // 0x14224f25f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t334;
    *(uint8_t*)0x7fff001fed6e = t335;
    *(uint8_t*)0x7fff001fed6d = t336;
    *(uint8_t*)0x7fff001fed6c = t337;
    *(uint8_t*)0x7fff001fed6b = t338;
    *(uint8_t*)0x7fff001fed6a = t339;
    *(uint8_t*)0x7fff001fed69 = t340;
    *(uint64_t*)0x7fff001fed68 = v3070;

    // 0x14224f26e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3083;

    // 0x14224f27a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t341;
    *(uint8_t*)0x7fff001fece6 = t342;
    *(uint8_t*)0x7fff001fece5 = t343;
    *(uint8_t*)0x7fff001fece4 = t344;
    *(uint8_t*)0x7fff001fece3 = t345;
    *(uint8_t*)0x7fff001fece2 = t346;
    *(uint8_t*)0x7fff001fece1 = t347;
    *(uint64_t*)0x7fff001fece0 = v3096;

    // 0x14224f289: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
    *(uint64_t*)0x7fff001fecd8 = v3109;

    // 0x14224f298: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t355;
    *(uint8_t*)0x7fff001fed3e = t356;
    *(uint8_t*)0x7fff001fed3d = t357;
    *(uint8_t*)0x7fff001fed3c = t358;
    *(uint8_t*)0x7fff001fed3b = t359;
    *(uint8_t*)0x7fff001fed3a = t360;
    *(uint8_t*)0x7fff001fed39 = t361;
    *(uint64_t*)0x7fff001fed38 = v3122;

    // 0x14224f2a7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t362;
    *(uint8_t*)0x7fff001fedde = t363;
    *(uint8_t*)0x7fff001feddd = t364;
    *(uint8_t*)0x7fff001feddc = t365;
    *(uint8_t*)0x7fff001feddb = t366;
    *(uint8_t*)0x7fff001fedda = t367;
    *(uint8_t*)0x7fff001fedd9 = t368;
    *(uint64_t*)0x7fff001fedd8 = v3135;

    // 0x14224f2bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t369;
    *(uint8_t*)0x7fff001fed46 = t370;
    *(uint8_t*)0x7fff001fed45 = t371;
    *(uint8_t*)0x7fff001fed44 = t372;
    *(uint8_t*)0x7fff001fed43 = t373;
    *(uint8_t*)0x7fff001fed42 = t374;
    *(uint8_t*)0x7fff001fed41 = t375;
    *(uint64_t*)0x7fff001fed40 = v3150;

    // 0x14224f2ca: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x70;
    *(uint8_t*)0x7fff001fed5e = 0x11;
    *(uint8_t*)0x7fff001fed5d = 0xc9;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0x2b;
    *(uint8_t*)0x7fff001fed5a = 0xdb;
    *(uint8_t*)0x7fff001fed59 = 0x32;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x14224f2db: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecc7 = t348;
    *(uint8_t*)0x7fff001fecc6 = t349;
    *(uint8_t*)0x7fff001fecc5 = t350;
    *(uint8_t*)0x7fff001fecc4 = t351;
    *(uint8_t*)0x7fff001fecc3 = t352;
    *(uint8_t*)0x7fff001fecc2 = t353;
    *(uint8_t*)0x7fff001fecc1 = t354;
    *(uint64_t*)0x7fff001fecc0 = v3109;

    // 0x14224f313: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecc7 = t320;
    *(uint8_t*)0x7fff001fecc6 = t321;
    *(uint8_t*)0x7fff001fecc5 = t322;
    *(uint8_t*)0x7fff001fecc4 = t323;
    *(uint8_t*)0x7fff001fecc3 = t324;
    *(uint8_t*)0x7fff001fecc2 = t325;
    *(uint8_t*)0x7fff001fecc1 = t326;
    *(uint64_t*)0x7fff001fecc0 = v3031;

    // 0x14224f34b: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = t341;
    *(uint8_t*)0x7fff001fecc6 = t342;
    *(uint8_t*)0x7fff001fecc5 = t343;
    *(uint8_t*)0x7fff001fecc4 = t344;
    *(uint8_t*)0x7fff001fecc3 = t345;
    *(uint8_t*)0x7fff001fecc2 = t346;
    *(uint8_t*)0x7fff001fecc1 = t347;
    *(uint64_t*)0x7fff001fecc0 = v3096;

    // 0x14224f383: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fecc0 = v3018;

    // 0x14224f3bb: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecc7 = t327;
    *(uint8_t*)0x7fff001fecc6 = t328;
    *(uint8_t*)0x7fff001fecc5 = t329;
    *(uint8_t*)0x7fff001fecc4 = t330;
    *(uint8_t*)0x7fff001fecc3 = t331;
    *(uint8_t*)0x7fff001fecc2 = t332;
    *(uint8_t*)0x7fff001fecc1 = t333;
    *(uint64_t*)0x7fff001fecc0 = v3044;

    // 0x14224f420: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t376;
    *(uint8_t*)0x7fff001fed96 = t377;
    *(uint8_t*)0x7fff001fed95 = t378;
    *(uint8_t*)0x7fff001fed94 = t379;
    *(uint8_t*)0x7fff001fed93 = t380;
    *(uint8_t*)0x7fff001fed92 = t381;
    *(uint8_t*)0x7fff001fed91 = t382;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x14224f44b: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff047 = t383;
    *(uint8_t*)0x7fff001ff046 = t384;
    *(uint8_t*)0x7fff001ff045 = t385;
    *(uint8_t*)0x7fff001ff044 = t386;
    *(uint8_t*)0x7fff001ff043 = t387;
    *(uint8_t*)0x7fff001ff042 = t388;
    *(uint8_t*)0x7fff001ff041 = t389;
    *(uint64_t*)0x7fff001ff040 = v3585;

    // 0x14224f4de: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff03f = t390;
    *(uint8_t*)0x7fff001ff03e = t391;
    *(uint8_t*)0x7fff001ff03d = t392;
    *(uint8_t*)0x7fff001ff03c = t393;
    *(uint8_t*)0x7fff001ff03b = t394;
    *(uint8_t*)0x7fff001ff03a = t395;
    *(uint8_t*)0x7fff001ff039 = t396;
    *(uint64_t*)0x7fff001ff038 = v3747;

    // 0x14224f54e: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff037 = t397;
    *(uint8_t*)0x7fff001ff036 = t398;
    *(uint8_t*)0x7fff001ff035 = t399;
    *(uint8_t*)0x7fff001ff034 = t400;
    *(uint8_t*)0x7fff001ff033 = t401;
    *(uint8_t*)0x7fff001ff032 = t402;
    *(uint8_t*)0x7fff001ff031 = t403;
    *(uint64_t*)0x7fff001ff030 = v3880;

    // 0x14224f586: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3646;

    // 0x14224f5a7: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x14224f5e9: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff02f = t404;
    *(uint8_t*)0x7fff001ff02e = t405;
    *(uint8_t*)0x7fff001ff02d = t406;
    *(uint8_t*)0x7fff001ff02c = t407;
    *(uint8_t*)0x7fff001ff02b = t408;
    *(uint8_t*)0x7fff001ff02a = t409;
    *(uint8_t*)0x7fff001ff029 = t410;
    *(uint64_t*)0x7fff001ff028 = v4064;

    // 0x14224f607: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3919;

    // 0x14224f63b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x56;
    *(uint8_t*)0x7fff001fecee = 0xdd;
    *(uint8_t*)0x7fff001feced = 0x73;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0xe8;
    *(uint8_t*)0x7fff001fecea = 0x5a;
    *(uint8_t*)0x7fff001fece9 = 0x55;
    *(uint64_t*)0x7fff001fece8 = v4152;

    // 0x14224f65f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2931;

    // 0x14224f678: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xa4;
    *(uint8_t*)0x7fff001fed4e = 0x7a;
    *(uint8_t*)0x7fff001fed4d = 0x58;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0xf2;
    *(uint8_t*)0x7fff001fed49 = 0x7a;
    *(uint64_t*)0x7fff001fed48 = v4122;

    // 0x14224f69d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4271;

    // 0x14224f6a4: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4214;

    // 0x14224f6fa: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2912;

    // 0x14224f701: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v4401;

    // 0x14224f74b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f752: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f791: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f797: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7a6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7b2: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7e5: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x93;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0xf5;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint8_t*)0x7fff001fecfb = 0x43;
    *(uint8_t*)0x7fff001fecfa = 0xae;
    *(uint8_t*)0x7fff001fecf9 = 0xeb;
    *(uint64_t*)0x7fff001fecf8 = v4777;

    // 0x14224f92f: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5127;

    // 0x14224f943: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5144;

    // 0x14224f954: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5164;

    // 0x14224f95e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t411;
    *(uint8_t*)0x7fff001fecf6 = t412;
    *(uint8_t*)0x7fff001fecf5 = t413;
    *(uint8_t*)0x7fff001fecf4 = t414;
    *(uint8_t*)0x7fff001fecf3 = t415;
    *(uint8_t*)0x7fff001fecf2 = t416;
    *(uint8_t*)0x7fff001fecf1 = t417;
    *(uint64_t*)0x7fff001fecf0 = v5183;

    // 0x14224f969: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5202;

    // 0x14224f9b9: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f9c1: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa03: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa0b: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa25: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa3a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t418;
    *(uint8_t*)0x7fff001fed16 = t419;
    *(uint8_t*)0x7fff001fed15 = t420;
    *(uint8_t*)0x7fff001fed14 = t421;
    *(uint8_t*)0x7fff001fed13 = t422;
    *(uint8_t*)0x7fff001fed12 = t423;
    *(uint8_t*)0x7fff001fed11 = t424;
    *(uint64_t*)0x7fff001fed10 = v5539;

    // 0x14224fa70: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0xc2;
    *(uint8_t*)0x7fff001fed05 = 0x51;
    *(uint8_t*)0x7fff001fed04 = 0x8b;
    *(uint8_t*)0x7fff001fed03 = 0xda;
    *(uint8_t*)0x7fff001fed02 = 0xa0;
    *(uint8_t*)0x7fff001fed01 = 0x5b;
    *(uint64_t*)0x7fff001fed00 = v5612;

    // 0x14224fad8: mov qword ptr [rax + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0x8d;
    *(uint8_t*)0x7fff001ff00e = 0xc2;
    *(uint8_t*)0x7fff001ff00d = 0x51;
    *(uint8_t*)0x7fff001ff00c = 0x8b;
    *(uint8_t*)0x7fff001ff00b = 0xda;
    *(uint8_t*)0x7fff001ff00a = 0xa0;
    *(uint8_t*)0x7fff001ff009 = 0x5b;
    *(uint64_t*)0x7fff001ff008 = v5721;

    // 0x14224fb14: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t425;
    *(uint8_t*)0x7fff001fedae = t426;
    *(uint8_t*)0x7fff001fedad = t427;
    *(uint8_t*)0x7fff001fedac = t428;
    *(uint8_t*)0x7fff001fedab = t429;
    *(uint8_t*)0x7fff001fedaa = t430;
    *(uint8_t*)0x7fff001feda9 = t431;
    *(uint64_t*)0x7fff001feda8 = v5795;

    // 0x14224fc12: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xcd;
    *(uint8_t*)0x7fff001fed1e = 0x78;
    *(uint8_t*)0x7fff001fed1d = 0x17;
    *(uint8_t*)0x7fff001fed1c = 0x3e;
    *(uint8_t*)0x7fff001fed1b = 0x6e;
    *(uint8_t*)0x7fff001fed1a = 0xc9;
    *(uint8_t*)0x7fff001fed19 = 0xa8;
    *(uint64_t*)0x7fff001fed18 = v6086;

    // 0x14224fcf0: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t432;
    *(uint8_t*)0x7fff001fed0e = t433;
    *(uint8_t*)0x7fff001fed0d = t434;
    *(uint8_t*)0x7fff001fed0c = t435;
    *(uint8_t*)0x7fff001fed0b = t436;
    *(uint8_t*)0x7fff001fed0a = t437;
    *(uint8_t*)0x7fff001fed09 = t438;
    *(uint64_t*)0x7fff001fed08 = v6343;

    // 0x14224fd49: cmp r11, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x14224fd8b: and ebx, r8d
    *(bytes<0>*)<sym> = t440;

    // 0x14224fd8e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v6530;

    // 0x14224fe65: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6788;

    // 0x14224fe87: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14224feb3: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6882;

    // 0x14224fec1: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x22;
    *(uint8_t*)0x7fff001fed26 = 0xa3;
    *(uint8_t*)0x7fff001fed25 = 0x51;
    *(uint8_t*)0x7fff001fed24 = 0x6e;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0xb0;
    *(uint8_t*)0x7fff001fed21 = 0xab;
    *(uint64_t*)0x7fff001fed20 = v6911;

    // 0x14224ffad: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7179;

    // 0x14224fff9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd25dbff58913c5f0;

    // 0x142250029: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7331;

    // 0x142250119: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7615;

    // 0x142250172: cmp r15, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x1422501e8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7750;

    // 0x1422501f2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t449;
    *(uint8_t*)0x7fff001fee1e = t450;
    *(uint8_t*)0x7fff001fee1d = t451;
    *(uint8_t*)0x7fff001fee1c = t452;
    *(uint8_t*)0x7fff001fee1b = t453;
    *(uint8_t*)0x7fff001fee1a = t454;
    *(uint8_t*)0x7fff001fee19 = t455;
    *(uint64_t*)0x7fff001fee18 = v7893;

    // 0x142250231: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v7975;

    // 0x14225025b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7914;

    // 0x14225028d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8065;

    // 0x1422502ae: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8160;

    // 0x1422502d1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8181;

    // 0x1422502e9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8241;

    // 0x1422502fa: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t463;
    *(uint8_t*)0x7fff001fed86 = t464;
    *(uint8_t*)0x7fff001fed85 = t465;
    *(uint8_t*)0x7fff001fed84 = t466;
    *(uint8_t*)0x7fff001fed83 = t467;
    *(uint8_t*)0x7fff001fed82 = t468;
    *(uint8_t*)0x7fff001fed81 = t469;
    *(uint64_t*)0x7fff001fed80 = v8274;

    // 0x142250366: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7973;

    // 0x142250371: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t470;
    *(uint8_t*)0x7fff001fedb6 = t471;
    *(uint8_t*)0x7fff001fedb5 = t472;
    *(uint8_t*)0x7fff001fedb4 = t473;
    *(uint8_t*)0x7fff001fedb3 = t474;
    *(uint8_t*)0x7fff001fedb2 = t475;
    *(uint8_t*)0x7fff001fedb1 = t476;
    *(uint64_t*)0x7fff001fedb0 = v8391;

    // 0x142250382: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x3e;
    *(uint8_t*)0x7fff001feda6 = 0x69;
    *(uint8_t*)0x7fff001feda5 = 0xc2;
    *(uint8_t*)0x7fff001feda4 = 0xfa;
    *(uint8_t*)0x7fff001feda3 = 0x59;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0x7d;
    *(uint64_t*)0x7fff001feda0 = v8412;

    // 0x1422503a0: mov eax, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x1422503a3: or eax, r13d
    *(bytes<0>*)<sym> = t478;

    // 0x1422503a6: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t479;

    // 0x1422503ac: sub edi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1422503c6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v8491;

    // 0x1422503d4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8518;

    // 0x1422503db: mov ecx, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x1422503e3: and ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1422503e5: and ebx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1422503e7: and edi, eax
    *(bytes<0>*)<sym> = t490;

    // 0x142250400: mov r13d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x142250403: and r13d, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x142250406: lea r10d, [rax + rdx]
    *(bytes<0>*)<sym> = t493;

    // 0x14225040a: or eax, edx
    *(bytes<0>*)<sym> = t494;

    // 0x14225040e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x142250416: cmp edi, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x14225041b: add r10d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x142250421: and ebx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x142250424: sub r10d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x142250427: sub r10d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x14225042a: and r9d, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x142250438: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t502;
    *(uint8_t*)0x7fff001fed96 = t503;
    *(uint8_t*)0x7fff001fed95 = t504;
    *(uint8_t*)0x7fff001fed94 = t505;
    *(uint8_t*)0x7fff001fed93 = t506;
    *(uint8_t*)0x7fff001fed92 = t507;
    *(uint8_t*)0x7fff001fed91 = t508;
    *(uint64_t*)0x7fff001fed90 = v8699;

    // 0x142250443: mov r10d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x142250449: cmp r13d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x142250461: movdqu xmmword ptr [r13 + r12], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0xf7;
    *(uint8_t*)0x7fff001fecc6 = 0xad;
    *(uint8_t*)0x7fff001fecc5 = 0x24;
    *(uint8_t*)0x7fff001fecc4 = 0x72;
    *(uint8_t*)0x7fff001fecc3 = 0xb9;
    *(uint8_t*)0x7fff001fecc2 = 0x7d;
    *(uint8_t*)0x7fff001fecc1 = 0xc1;
    *(uint128_t*)0x7fff001fecc0 = 0xfffffffffffffffff7ad2472b97dc12a;

    // 0x142250468: add edx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14225046a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t512;

    // 0x142250479: cmp r9d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x142250487: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v8809;

    // 0x14225048a: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v8125;

    // 0x142250492: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8833;

    // 0x14225049d: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t521;
    *(uint8_t*)0x7fff001fee8e = t522;
    *(uint8_t*)0x7fff001fee8d = t523;
    *(uint8_t*)0x7fff001fee8c = t524;
    *(uint8_t*)0x7fff001fee8b = t525;
    *(uint8_t*)0x7fff001fee8a = t526;
    *(uint8_t*)0x7fff001fee89 = t527;
    *(uint64_t*)0x7fff001fee88 = v8846;

    // 0x1422504a8: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t528;
    *(uint8_t*)0x7fff001fee96 = t529;
    *(uint8_t*)0x7fff001fee95 = t530;
    *(uint8_t*)0x7fff001fee94 = t531;
    *(uint8_t*)0x7fff001fee93 = t532;
    *(uint8_t*)0x7fff001fee92 = t533;
    *(uint8_t*)0x7fff001fee91 = t534;
    *(uint64_t*)0x7fff001fee90 = v8859;

    // 0x1422504b3: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t535;
    *(uint8_t*)0x7fff001feece = t536;
    *(uint8_t*)0x7fff001feecd = t537;
    *(uint8_t*)0x7fff001feecc = t538;
    *(uint8_t*)0x7fff001feecb = t539;
    *(uint8_t*)0x7fff001feeca = t540;
    *(uint8_t*)0x7fff001feec9 = t541;
    *(uint64_t*)0x7fff001feec8 = v8872;

    // 0x1422504be: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t542;
    *(uint8_t*)0x7fff001feeee = t543;
    *(uint8_t*)0x7fff001feeed = t544;
    *(uint8_t*)0x7fff001feeec = t545;
    *(uint8_t*)0x7fff001feeeb = t546;
    *(uint8_t*)0x7fff001feeea = t547;
    *(uint8_t*)0x7fff001feee9 = t548;
    *(uint64_t*)0x7fff001feee8 = v8885;

    // 0x1422504c8: add eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1422504ca: neg eax
    *(bytes<0>*)<sym> = t550;

    // 0x1422504cc: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t551;

    // 0x142250502: movzx eax, r11b
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x142250539: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v9057;

    // 0x1422505d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9188;

    // 0x142250690: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t554;
    *(uint8_t*)0x7fff001fef36 = t555;
    *(uint8_t*)0x7fff001fef35 = t556;
    *(uint8_t*)0x7fff001fef34 = t557;
    *(uint8_t*)0x7fff001fef33 = t558;
    *(uint8_t*)0x7fff001fef32 = t559;
    *(uint8_t*)0x7fff001fef31 = t560;
    *(uint64_t*)0x7fff001fef30 = v9390;

    // 0x1422506c2: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9449;

    // 0x14225070f: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v9546;

    // 0x142250768: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v9629;

    // 0x142250790: mov qword ptr [rcx + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9682;

    // 0x1422507af: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t575;
    *(uint8_t*)0x7fff001fefde = t576;
    *(uint8_t*)0x7fff001fefdd = t577;
    *(uint8_t*)0x7fff001fefdc = t578;
    *(uint8_t*)0x7fff001fefdb = t579;
    *(uint8_t*)0x7fff001fefda = t580;
    *(uint8_t*)0x7fff001fefd9 = t581;
    *(uint64_t*)0x7fff001fefd8 = v9719;

    // 0x14043670a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x14043670f;

    // 0x140436717: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x14043671b;

    // 0x8dc2518bdaa05b48: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t582;
    *(uint8_t*)0x8dc2518bdaa05b48 = t582;

    // 0x8dc2518bdaa05b4a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t583;
    *(uint8_t*)0x8dc2518bdaa05b48 = t583;

    // 0x8dc2518bdaa05b4c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t584;
    *(uint8_t*)0x8dc2518bdaa05b48 = t584;

    // 0x8dc2518bdaa05b4e: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t585;
    *(uint8_t*)0x8dc2518bdaa05b48 = t585;

    // 0x8dc2518bdaa05b50: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t586;
    *(uint8_t*)0x8dc2518bdaa05b48 = t586;

    // 0x8dc2518bdaa05b52: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t587;
    *(uint8_t*)0x8dc2518bdaa05b48 = t587;

    // 0x8dc2518bdaa05b54: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t588;
    *(uint8_t*)0x8dc2518bdaa05b48 = t588;

    // 0x8dc2518bdaa05b56: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t589;
    *(uint8_t*)0x8dc2518bdaa05b48 = t589;

    // 0x8dc2518bdaa05b58: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t590;
    *(uint8_t*)0x8dc2518bdaa05b48 = t590;

    // 0x8dc2518bdaa05b5a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t591;
    *(uint8_t*)0x8dc2518bdaa05b48 = t591;

    // 0x8dc2518bdaa05b5c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t592;
    *(uint8_t*)0x8dc2518bdaa05b48 = t592;

    // 0x8dc2518bdaa05b5e: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t593;
    *(uint8_t*)0x8dc2518bdaa05b48 = t593;

    // 0x8dc2518bdaa05b60: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t594;
    *(uint8_t*)0x8dc2518bdaa05b48 = t594;

    // 0x8dc2518bdaa05b62: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t595;
    *(uint8_t*)0x8dc2518bdaa05b48 = t595;

    // 0x8dc2518bdaa05b64: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t596;
    *(uint8_t*)0x8dc2518bdaa05b48 = t596;

    // 0x8dc2518bdaa05b66: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t597;
    *(uint8_t*)0x8dc2518bdaa05b48 = t597;

    // 0x8dc2518bdaa05b68: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t598;
    *(uint8_t*)0x8dc2518bdaa05b48 = t598;

    // 0x8dc2518bdaa05b6a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t599;
    *(uint8_t*)0x8dc2518bdaa05b48 = t599;

    // 0x8dc2518bdaa05b6c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t600;
    *(uint8_t*)0x8dc2518bdaa05b48 = t600;

    // 0x8dc2518bdaa05b6e: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t601;
    *(uint8_t*)0x8dc2518bdaa05b48 = t601;

    // 0x8dc2518bdaa05b70: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t602;
    *(uint8_t*)0x8dc2518bdaa05b48 = t602;

    // 0x8dc2518bdaa05b72: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t603;
    *(uint8_t*)0x8dc2518bdaa05b48 = t603;

    // 0x8dc2518bdaa05b74: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t604;
    *(uint8_t*)0x8dc2518bdaa05b48 = t604;

    // 0x8dc2518bdaa05b76: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t605;
    *(uint8_t*)0x8dc2518bdaa05b48 = t605;

    // 0x8dc2518bdaa05b78: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t606;
    *(uint8_t*)0x8dc2518bdaa05b48 = t606;

    // 0x8dc2518bdaa05b7a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t607;
    *(uint8_t*)0x8dc2518bdaa05b48 = t607;

    // 0x8dc2518bdaa05b7c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t608;
    *(uint8_t*)0x8dc2518bdaa05b48 = t608;

    // 0x8dc2518bdaa05b7e: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t609;
    *(uint8_t*)0x8dc2518bdaa05b48 = t609;

    // 0x8dc2518bdaa05b80: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t610;
    *(uint8_t*)0x8dc2518bdaa05b48 = t610;

    // 0x8dc2518bdaa05b82: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t611;
    *(uint8_t*)0x8dc2518bdaa05b48 = t611;

    // 0x8dc2518bdaa05b84: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t612;
    *(uint8_t*)0x8dc2518bdaa05b48 = t612;

    // 0x8dc2518bdaa05b86: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t613;
    *(uint8_t*)0x8dc2518bdaa05b48 = t613;

    // 0x8dc2518bdaa05b88: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t614;
    *(uint8_t*)0x8dc2518bdaa05b48 = t614;

    // 0x8dc2518bdaa05b8a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t615;
    *(uint8_t*)0x8dc2518bdaa05b48 = t615;

    // 0x8dc2518bdaa05b8c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t616;
    *(uint8_t*)0x8dc2518bdaa05b48 = t616;

    // 0x8dc2518bdaa05b8e: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t617;
    *(uint8_t*)0x8dc2518bdaa05b48 = t617;

    // 0x8dc2518bdaa05b90: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t618;
    *(uint8_t*)0x8dc2518bdaa05b48 = t618;

    // 0x8dc2518bdaa05b92: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t619;
    *(uint8_t*)0x8dc2518bdaa05b48 = t619;

    // 0x8dc2518bdaa05b94: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t620;
    *(uint8_t*)0x8dc2518bdaa05b48 = t620;

    // 0x8dc2518bdaa05b96: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t621;
    *(uint8_t*)0x8dc2518bdaa05b48 = t621;

    // 0x8dc2518bdaa05b98: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t622;
    *(uint8_t*)0x8dc2518bdaa05b48 = t622;

    // 0x8dc2518bdaa05b9a: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t623;
    *(uint8_t*)0x8dc2518bdaa05b48 = t623;

    // 0x8dc2518bdaa05b9c: add byte ptr [rax], al
    *(uint8_t*)0x8dc2518bdaa05b48 = t624;
    *(uint8_t*)0x8dc2518bdaa05b48 = t624;
```
