# Devirtualized pseudocode — chain driver_14048f484

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048f484` |
| seed | `0xb470060ec48808cf` |
| insns_emulated | `4000` |
| expected_insns | `1306` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1953da522ee5205b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1200 |
| raw mem_writes | 6788 |
| stmts after lifting | 7988 |
| constant-only writes before fold | 6984 |
| constant-only writes after fold  | 6984 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 6078 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x1953da522ee50bcb
   rcx = 0x7fff001ff090
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1953da522ee5205d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3387)
    t2 = (v3401 * v3388)
    t3 = (v3403 + v2057)
    t4 = (v5354 + v5367)
    t5 = (v5369 + 0x54d777d0)
    t6 = zext<?>(v5381)
    t7 = (v5382 + v5382)
    t8 = (v5367 + v5354)
    t9 = (v5397 - v5389)
   t10 = (v5425 & v5423)
   t11 = (v5379 & v5423)
   t12 = (v5405 & v5423)
   t13 = (v5354 >> 0x21)
   t14 = (v5455 >> 0x4)
   t15 = concat(0x0, (((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0))
   t16 = (v5434 >> 0x20)
   t17 = zext<?>(v5488)
   t18 = zext<?>(v5491)
   t19 = zext<?>(v5494)
   t20 = zext<?>(v5503)
   t21 = zext<?>(v5519)
   t22 = (v5407 & v5423)
   t23 = zext<?>(v5543)
   t24 = zext<?>(v5552)
   t25 = (v5553 << 0x21)
   t26 = (v5561 | v5528)
   t27 = (v5344 + v5568)
   t28 = (v5586 - v5419)
   t29 = (v6245 ^ v6243)
   t30 = (v6249 * v6243)
   t31 = (v6260 >> 0x3c)
   t32 = (v6269 >> 0x20)
   t33 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t34 = (v6278 ^ v6256)
   t35 = (v6293 * v6243)
   t36 = (v6306 ^ v6304)
   t37 = (v6310 * v6304)
   t38 = (v6321 >> 0x3c)
   t39 = (v6330 >> 0x20)
   t40 = (v6332 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
   t41 = (v6339 ^ v6317)
   t42 = (v6346 * v6304)
   t43 = (v6353 ^ v6300)
   t44 = concat(0x0, ((v6414 == 1) ? 0x1 : 0x0))
   t45 = (v6424 ^ v6422)
   t46 = (v6428 * v6422)
   t47 = (v6439 >> 0x3c)
   t48 = (v6448 >> 0x20)
   t49 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t50 = (v6457 ^ v6435)
   t51 = (v6464 * v6422)
   t52 = (v6471 ^ v6300)
   t53 = concat(0x0, ((v6490 == 1) ? 0x1 : 0x0))
   t54 = (v6500 ^ v6498)
   t55 = (v6513 * v6498)
   t56 = (v6524 >> 0x3c)
   t57 = (v6533 >> 0x20)
   t58 = (v6535 >> (zext<64>(extract<7:0>(v6526)) & 0x3f))
   t59 = (v6542 ^ v6520)
   t60 = (v6549 * v6498)
   t61 = (v6556 ^ v6300)
   t62 = concat(0x9ef7a3a46e3125, ((v6575 == 1) ? 0x1 : 0x0))
   t63 = (v6585 ^ v6583)
   t64 = (v6587 * v6583)
   t65 = (v6598 >> 0x3c)
   t66 = (v6607 >> 0x20)
   t67 = (v6609 >> (zext<64>(extract<7:0>(v6600)) & 0x3f))
   t68 = (v6616 ^ v6594)
   t69 = (v6623 * v6583)
   t70 = (v6630 ^ v6300)
   t71 = (v6634 - v6285)
   t72 = (v6668 + v6660)
   t73 = zext<?>(v6678)
   t74 = concat(extract<63:8>(v6679), (((v6490 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v6679), ((((v6490 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)) & ((v6575 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v6696)
   t77 = (v6748 ^ v6746)
   t78 = (v6750 * v6746)
   t79 = (v6761 >> 0x3c)
   t80 = (v6770 >> 0x20)
   t81 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
   t82 = (v6779 ^ v6757)
   t83 = (v6796 * v6746)
   t84 = (v6809 ^ v6807)
   t85 = (v6813 * v6807)
   t86 = (v6824 >> 0x3c)
   t87 = (v6833 >> 0x20)
   t88 = (v6835 >> (zext<64>(extract<7:0>(v6826)) & 0x3f))
   t89 = (v6842 ^ v6820)
   t90 = (v6849 * v6807)
   t91 = (v6856 ^ v6803)
   t92 = (v7052 ^ v7048)
   t93 = (v7054 * v7048)
   t94 = (v7065 >> 0x3c)
   t95 = (v7074 >> 0x20)
   t96 = (v7076 >> (zext<64>(extract<7:0>(v7067)) & 0x3f))
   t97 = (v7083 ^ v7061)
   t98 = (v7130 * v7048)
   t99 = (v7137 ^ v6803)
  t100 = concat(0x9328a3a32da49d, ((v7156 == 1) ? 0x1 : 0x0))
  t101 = (v7166 ^ v7164)
  t102 = (v7179 * v7164)
  t103 = (v7190 >> 0x3c)
  t104 = (v7199 >> 0x20)
  t105 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t106 = (v7208 ^ v7186)
  t107 = (v7232 * v7164)
  t108 = (v7239 ^ v6803)
  t109 = concat(extract<63:8>(v7243), ((v7258 == 1) ? 0x1 : 0x0))
  t110 = (v7268 ^ v7266)
  t111 = (v7270 * v7266)
  t112 = (v7281 >> 0x3c)
  t113 = (v7290 >> 0x20)
  t114 = (v7292 >> (zext<64>(extract<7:0>(v7283)) & 0x3f))
  t115 = (v7299 ^ v7277)
  t116 = (v7336 * v7266)
  t117 = (v7343 ^ v6803)
  t118 = (v7365 - v6285)
  t119 = (v7399 + v7391)
  t120 = concat(0x9328a3a32da49d, (((v7156 == 1) ? 0x1 : 0x0) & ((v6903 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x9328a3a32da49d, ((((v7156 == 1) ? 0x1 : 0x0) & ((v6903 == 1) ? 0x1 : 0x0)) & ((v7258 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v7458)
  t123 = (v7525 - v7527)
  t124 = (v7551 - v7543)
  t125 = (v7517 + v7553)
  t126 = -(v7543)
  t127 = (v7597 - v7591)
  t128 = (v7613 - v7543)
  t129 = (v7615 - v7591)
  t130 = (v7591 + v7543)
  t131 = (v7652 + v7675)
  t132 = concat(extract<63:8>(v7243), 0x0)
  t133 = concat(extract<63:8>(v7700), 0x1)
  t134 = concat(extract<63:8>(v7700), 0x0)
  t135 = (v7982 - v7980)
  t136 = (v8035 - v7980)
  t137 = (v8037 - v8031)
  t138 = (v8045 + v8053)
  t139 = (v8031 + v7980)
  t140 = (v8087 >> 0x17)
  t141 = (v8096 & v8089)
  t142 = zext<?>(v8105)
  t143 = zext<?>(v8113)
  t144 = zext<?>(v8116)
  t145 = (v8085 >> 0x22)
  t146 = zext<?>(v8128)
  t147 = zext<?>(v8136)
  t148 = (v8137 | v8106)
  t149 = (v8098 | v8144)
  t150 = zext<?>(v8158)
  t151 = zext<?>(v8166)
  t152 = zext<?>(v8174)
  t153 = (v8175 << 0xb)
  t154 = (v8182 | v8167)
  t155 = (v8151 + zext<?>(v8198))
  t156 = (v8223 << 0x22)
  t157 = (v8225 | v8189)
  t158 = (v8239 & v8232)
  t159 = (v8257 & v8267)
  t160 = (v8204 >> 0x1)
  t161 = zext<?>(v8307)
  t162 = (v8259 & v8267)
  t163 = (v8331 << 0x23)
  t164 = (v8339 | v8316)
  t165 = (v8398 * v8346)
  t166 = (v8404 * v8346)
  t167 = (v8406 + v7050)
  t168 = (v8418 + v8400)
  t169 = (v8600 + v5568)
  t170 = (v8685 * v3388)
  t171 = (v8693 + v8687)
  t172 = zext<?>(v8716)
  t173 = (v8717 << 0xc)
  t174 = zext<?>(v8731)
  t175 = (v8732 << 0xc)
  t176 = (v8739 | v8724)
  t177 = (v8746 >> 0x1)
  t178 = zext<?>(v8771)
  t179 = (v8781 << 0x23)
  t180 = (v8816 * v8814)
  t181 = (v8822 * v8814)
  t182 = (v8824 + v6965)
  t183 = (v8836 + v8818)
  t184 = concat(0xb4a4ae09a41b40, ((v6575 == 1) ? 0x1 : 0x0))
  t185 = concat(0xb4a4ae09a41b40, (((v6575 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)))
  t186 = concat(0xb4a4ae09a41b40, ((((v6575 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)) & ((v6490 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v8916)
  t188 = concat(0x0, ((v6903 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v6903 == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, ((((v6903 == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0)) & ((v7156 == 1) ? 0x1 : 0x0)))
  t191 = zext<?>(v9006)
  t192 = (v9110 - v9112)
  t193 = (v9136 - v9128)
  t194 = (v9150 - v9128)
  t195 = (v9152 + v4098)
  t196 = (v9172 - v9128)
  t197 = (v9176 - v9146)
  t198 = (v9168 - v9128)
  t199 = (v9198 - v9146)
  t200 = (v9160 - v9146)
  t201 = (v9146 + v9128)
  t202 = (v9379 + v9377)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v3374)
  t288 = extract<55:48>(v3374)
  t289 = extract<47:40>(v3374)
  t290 = extract<39:32>(v3374)
  t291 = extract<31:24>(v3374)
  t292 = extract<23:16>(v3374)
  t293 = extract<15:8>(v3374)
  t294 = extract<31:0>(v3374)
  t295 = extract<63:56>(v3388)
  t296 = extract<55:48>(v3388)
  t297 = extract<47:40>(v3388)
  t298 = extract<39:32>(v3388)
  t299 = extract<63:56>(v3407)
  t300 = extract<55:48>(v3407)
  t301 = extract<47:40>(v3407)
  t302 = extract<39:32>(v3407)
  t303 = extract<31:24>(v3407)
  t304 = extract<23:16>(v3407)
  t305 = extract<15:8>(v3407)
  t306 = extract<63:56>(v5354)
  t307 = extract<55:48>(v5354)
  t308 = extract<47:40>(v5354)
  t309 = extract<39:32>(v5354)
  t310 = extract<31:24>(v5354)
  t311 = extract<23:16>(v5354)
  t312 = extract<15:8>(v5354)
  t313 = (extract<31:0>(v5371) & 0xab288830)
  t314 = (v5427 - v5434)
  t315 = extract<31:0>((v5479 + v5448))
  t316 = extract<31:0>((v5481 + (v5489 * 0x2)))
  t317 = (v5491 + 0x357700c2)
  t318 = (v5494 & 0x46b1fe17)
  t319 = (extract<31:0>(v5457) - 0x1ab28883)
  t320 = ((extract<31:0>(v5479) + extract<31:0>(v5448)) + zext<?>(v5513))
  t321 = (v5441 - v5528)
  t322 = (v5519 - (v5503 + zext<?>(v5537)))
  t323 = (v5543 + 0x7e147f6c)
  t324 = extract<63:56>(v5568)
  t325 = extract<55:48>(v5568)
  t326 = extract<47:40>(v5568)
  t327 = extract<39:32>(v5568)
  t328 = extract<31:24>(v5568)
  t329 = extract<23:16>(v5568)
  t330 = extract<15:8>(v5568)
  t331 = (v6399 - v6406)
  t332 = ((v6414 == 1) ? 0x1 : 0x0)
  t333 = (v6475 - v6482)
  t334 = ((v6490 == 1) ? 0x1 : 0x0)
  t335 = extract<63:56>(v6426)
  t336 = extract<55:48>(v6426)
  t337 = extract<47:40>(v6426)
  t338 = extract<39:32>(v6426)
  t339 = extract<31:24>(v6426)
  t340 = extract<23:16>(v6426)
  t341 = extract<15:8>(v6426)
  t342 = (v6560 - v6567)
  t343 = ((v6575 == 1) ? 0x1 : 0x0)
  t344 = extract<31:0>(v6492)
  t345 = ((((v6490 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)) & ((v6575 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v6695)
  t347 = (v6888 - v6895)
  t348 = extract<63:56>(v6939)
  t349 = extract<55:48>(v6939)
  t350 = extract<47:40>(v6939)
  t351 = extract<39:32>(v6939)
  t352 = extract<31:24>(v6939)
  t353 = extract<23:16>(v6939)
  t354 = extract<15:8>(v6939)
  t355 = extract<63:56>(v6952)
  t356 = extract<55:48>(v6952)
  t357 = extract<47:40>(v6952)
  t358 = extract<39:32>(v6952)
  t359 = extract<31:24>(v6952)
  t360 = extract<23:16>(v6952)
  t361 = extract<15:8>(v6952)
  t362 = extract<63:56>(v6965)
  t363 = extract<55:48>(v6965)
  t364 = extract<47:40>(v6965)
  t365 = extract<39:32>(v6965)
  t366 = extract<31:24>(v6965)
  t367 = extract<23:16>(v6965)
  t368 = extract<15:8>(v6965)
  t369 = extract<63:56>(v7004)
  t370 = extract<55:48>(v7004)
  t371 = extract<47:40>(v7004)
  t372 = extract<39:32>(v7004)
  t373 = extract<31:24>(v7004)
  t374 = extract<23:16>(v7004)
  t375 = extract<15:8>(v7004)
  t376 = (v7141 - v7148)
  t377 = extract<63:56>(v7050)
  t378 = extract<55:48>(v7050)
  t379 = extract<47:40>(v7050)
  t380 = extract<39:32>(v7050)
  t381 = extract<31:24>(v7050)
  t382 = extract<23:16>(v7050)
  t383 = extract<15:8>(v7050)
  t384 = (v7243 - v7250)
  t385 = extract<63:56>(v7347)
  t386 = extract<55:48>(v7347)
  t387 = extract<47:40>(v7347)
  t388 = extract<39:32>(v7347)
  t389 = extract<31:24>(v7347)
  t390 = extract<23:16>(v7347)
  t391 = extract<15:8>(v7347)
  t392 = ((((v7156 == 1) ? 0x1 : 0x0) & ((v6903 == 1) ? 0x1 : 0x0)) & ((v7258 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v7457)
  t394 = extract<63:56>(v7700)
  t395 = extract<55:48>(v7700)
  t396 = extract<47:40>(v7700)
  t397 = extract<39:32>(v7700)
  t398 = extract<31:24>(v7700)
  t399 = extract<23:16>(v7700)
  t400 = extract<15:8>(v7700)
  t401 = (extract<31:0>(v8089) & 0x7ff)
  t402 = extract<31:0>(v8085)
  t403 = (extract<31:0>(v8119) & 0x1ffff)
  t404 = (v8128 << 0xb)
  t405 = (v8113 & 0x1ffff)
  t406 = (v8158 << 0xb)
  t407 = (v8116 & 0x7e0000)
  t408 = (v8189 - v8167)
  t409 = extract<63:56>(v8077)
  t410 = extract<55:48>(v8077)
  t411 = extract<47:40>(v8077)
  t412 = extract<39:32>(v8077)
  t413 = extract<31:24>(v8077)
  t414 = extract<23:16>(v8077)
  t415 = extract<15:8>(v8077)
  t416 = (v8269 - v8241)
  t417 = (extract<31:0>(v8283) + zext<?>(v8301))
  t418 = extract<63:56>(v8422)
  t419 = extract<55:48>(v8422)
  t420 = extract<47:40>(v8422)
  t421 = extract<39:32>(v8422)
  t422 = extract<31:24>(v8422)
  t423 = extract<23:16>(v8422)
  t424 = extract<15:8>(v8422)
  t425 = extract<63:56>(v8697)
  t426 = extract<55:48>(v8697)
  t427 = extract<47:40>(v8697)
  t428 = extract<39:32>(v8697)
  t429 = extract<31:24>(v8697)
  t430 = extract<23:16>(v8697)
  t431 = extract<15:8>(v8697)
  t432 = (0x1ffff & extract<31:0>(v8441))
  t433 = (extract<31:0>(v8441) & 0x1e0000)
  t434 = extract<31:0>(v8764)
  t435 = extract<63:56>(v8840)
  t436 = extract<55:48>(v8840)
  t437 = extract<47:40>(v8840)
  t438 = extract<39:32>(v8840)
  t439 = extract<31:24>(v8840)
  t440 = extract<23:16>(v8840)
  t441 = extract<15:8>(v8840)
  t442 = ((((v6575 == 1) ? 0x1 : 0x0) & ((v6414 == 1) ? 0x1 : 0x0)) & ((v6490 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v8915)
  t444 = ((((v6903 == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0)) & ((v7156 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v9005)
  t446 = extract<63:56>(v9278)
  t447 = extract<55:48>(v9278)
  t448 = extract<47:40>(v9278)
  t449 = extract<39:32>(v9278)
  t450 = extract<31:24>(v9278)
  t451 = extract<23:16>(v9278)
  t452 = extract<15:8>(v9278)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402246e4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408b2f56: mov rbp, rsp
    rbp = v2783;

    // 0x1408b2f64: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1408b2f82: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1408b2f8a: mov r13, r12
    r13 = v2673;

    // 0x1408b2faa: mov r10, rcx
    r10 = v2864;

    // 0x1408b2fad: mov rax, rdi
    rax = v2829;

    // 0x1408b2fbf: mov r8, rax
    r8 = v2883;

    // 0x1408b2fc2: mov rbx, rax
    rbx = v2883;

    // 0x1408b2fcc: mov rcx, r8
    rcx = v2903;

    // 0x1408b2fd3: mov rax, r8
    rax = v2903;

    // 0x1408b2fea: mov r9, rbx
    r9 = v2894;

    // 0x1408b2fed: mov r14, rbx
    r14 = v2894;

    // 0x1408b2ff7: mov rcx, r9
    rcx = v2952;

    // 0x1408b2ffe: mov rbx, r9
    rbx = v2952;

    // 0x1408b303d: mov r8, r14
    r8 = v2943;

    // 0x1408b3047: mov rcx, r8
    rcx = v3054;

    // 0x1408b304e: mov r9, r8
    r9 = v3054;

    // 0x1408b3091: mov r8, r14
    r8 = v2943;

    // 0x1408b309b: mov rcx, r8
    rcx = v3168;

    // 0x1408b30a2: mov r9, r8
    r9 = v3168;

    // 0x1408b30da: mov rdi, r10
    rdi = v2872;

    // 0x1408b30e5: mov r10, rcx
    r10 = v3249;

    // 0x1408b310b: mov r9, rcx
    r9 = v3306;

    // 0x1408b3135: mov rcx, r12
    rcx = v3339;

    // 0x1408b3138: sub rcx, rdi
    rcx = v3347;

    // 0x1408b313b: imul rcx, r9
    rcx = v3349;

    // 0x1408b3143: mov rbx, r13
    rbx = v2843;

    // 0x1408b3146: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1408b3151: mov r14d, ecx
    r14 = t1;

    // 0x1408b3165: imul rcx, r14
    rcx = t2;

    // 0x1408b3169: add rcx, qword ptr [r13 + 0x120]
    rcx = t3;

    // 0x1408b317b: mov rdi, r12
    rdi = v3339;

    // 0x1408b317e: sub rdi, rax
    rdi = v3430;

    // 0x1408b3181: mov rcx, rdi
    rcx = v3432;

    // 0x1408b3184: imul rcx, r9
    rcx = v3440;

    // 0x1408b3188: mov r14, r9
    r14 = v3308;

    // 0x1408b318b: lea r9, [rax + rsi]
    r9 = v2831;

    // 0x1408b318f: mov r13, rsi
    r13 = v2831;

    // 0x1408b3195: mov rsi, r9
    rsi = v3452;

    // 0x1408b31c3: sub r9, rax
    r9 = v3501;

    // 0x1408b31da: add rsi, rax
    rsi = v3460;

    // 0x1408b31fe: sub rdi, rax
    rdi = v3588;

    // 0x1408b3235: mov rcx, r12
    rcx = v3339;

    // 0x1408b3238: sub rcx, rax
    rcx = v3672;

    // 0x1408b323b: add rax, r13
    rax = v3450;

    // 0x1408b3245: imul rcx, r14
    rcx = v3674;

    // 0x1408b32a3: mov rcx, r10
    rcx = v3273;

    // 0x1408b32ba: sub rax, r9
    rax = v3836;

    // 0x1408b32ca: mov rax, r12
    rax = v3339;

    // 0x1408b32cd: sub rax, r9
    rax = v3862;

    // 0x1408b32d0: lea rsi, [r9 + r13]
    rsi = v3450;

    // 0x1408b32d4: imul r10, r14
    r10 = v3854;

    // 0x1408b32d8: mov rdi, r14
    rdi = v3446;

    // 0x1408b3314: mov r14, r11
    r14 = v2841;

    // 0x1408b336a: mov rax, rdx
    rax = v2833;

    // 0x1408b336d: sub rax, r13
    rax = v4047;

    // 0x1408b3373: imul r9, rdi
    r9 = v4057;

    // 0x1408b3377: mov r10, r12
    r10 = v3339;

    // 0x1408b337a: sub r10, r13
    r10 = v4069;

    // 0x1408b33ab: mov rsi, r14
    rsi = v3958;

    // 0x1408b33da: sub rcx, r13
    rcx = v4178;

    // 0x1408b33e4: add r13, rax
    r13 = v4194;

    // 0x1408b33ea: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3479;

    // 0x1408b33f5: sub rcx, r10
    rcx = v4186;

    // 0x1408b33fc: add r13, r10
    r13 = v4204;

    // 0x1408b3427: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1408b3448: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3446;

    // 0x1408b344f: imul r9, r8
    r9 = v4316;

    // 0x1408b348f: add rax, r10
    rax = v4394;

    // 0x1408b34a6: mov r9, rsi
    r9 = v4119;

    // 0x1408b34b0: mov r13, qword ptr [rbp - 0x20]
    r13 = v2816;

    // 0x1408b34c1: mov rcx, rax
    rcx = v4451;

    // 0x1408b34d4: mov rcx, rdi
    rcx = v4212;

    // 0x1408b34e3: mov rdi, r13
    rdi = v4439;

    // 0x1408b34e6: add r10, rax
    r10 = v4488;

    // 0x1408b3502: sub r14, rax
    r14 = v4145;

    // 0x1408b3512: imul rdx, r8
    rdx = v4541;

    // 0x1408b3516: sub r15, rax
    r15 = v4162;

    // 0x1408b3519: add rax, rdx
    rax = v4549;

    // 0x1408b352f: add rax, r12
    rax = v4593;

    // 0x1408b3539: sub r15, r12
    r15 = v4569;

    // 0x1408b3549: mov r11, qword ptr [rbx + 0xf0]
    r11 = v2406;

    // 0x1408b3555: mov r12, r11
    r12 = v4642;

    // 0x1408b355b: mov r13, r11
    r13 = v4642;

    // 0x1408b356c: mov rdx, r10
    rdx = v4671;

    // 0x1408b357a: mov rax, r15
    rax = v4684;

    // 0x1408b3588: add rax, rbx
    rax = v4697;

    // 0x1408b358b: mov r14, rax
    r14 = v4701;

    // 0x1408b358e: add rax, rdx
    rax = v4677;

    // 0x1408b3591: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3910;

    // 0x1408b359d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3978;

    // 0x1408b35a1: imul rdx, r8
    rdx = v4736;

    // 0x1408b35c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3575;

    // 0x1408b35c8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4218;

    // 0x1408b35f4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3621;

    // 0x1408b3650: mov rcx, r11
    rcx = v4642;

    // 0x1408b3653: mov r13, r11
    r13 = v4642;

    // 0x1408b366d: mov r12, rdi
    r12 = v4859;

    // 0x1408b3725: mov r9, rcx
    r9 = v5322;

    // 0x1408b373c: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1408b3740: mov r14, qword ptr [rax + 8]
    r14 = v2048;

    // 0x1408b3750: lea rax, [r14 + rcx]
    rax = t4;

    // 0x1408b3754: add rax, 0x54d777d0
    rax = t5;

    // 0x1408b375a: mov rdi, rax
    rdi = v5371;

    // 0x1408b375d: and eax, 0xab288830
    rax = t6;

    // 0x1408b3762: add rax, rax
    rax = t7;

    // 0x1408b3765: add rcx, r14
    rcx = t8;

    // 0x1408b3768: mov r8, rcx
    r8 = v5397;

    // 0x1408b376b: sub rcx, rax
    rcx = t9;

    // 0x1408b3772: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3446;

    // 0x1408b3779: imul rax, rbx
    rax = v5415;

    // 0x1408b3787: mov r11, r14
    r11 = v5354;

    // 0x1408b378a: and r11, r9
    r11 = t10;

    // 0x1408b378d: and rdi, r9
    rdi = t11;

    // 0x1408b3790: and r8, r9
    r8 = t12;

    // 0x1408b3793: shr r14, 0x21
    r14 = t13;

    // 0x1408b3797: mov r12, r8
    r12 = v5441;

    // 0x1408b379a: shr r12, 4
    r12 = t14;

    // 0x1408b37a4: seta r10b
    r10 = t15;

    // 0x1408b37a8: shr rdi, 0x20
    rdi = t16;

    // 0x1408b37ac: lea r11d, [r10 + r14]
    r11 = t17;

    // 0x1408b37b0: lea edi, [rdi + r11*2]
    rdi = t18;

    // 0x1408b37b4: add edi, 0x357700c2
    rdi = t19;

    // 0x1408b37ba: and edi, 0x46b1fe17
    rdi = t20;

    // 0x1408b37c7: adc r10d, r14d
    r10 = t21;

    // 0x1408b37ca: and rcx, r9
    rcx = t22;

    // 0x1408b37d0: sbb r10d, edi
    r10 = t23;

    // 0x1408b37d3: add r10d, 0x7e147f6c
    r10 = t24;

    // 0x1408b37da: shl r10, 0x21
    r10 = t25;

    // 0x1408b37de: or r10, rcx
    r10 = t26;

    // 0x1408b37e8: add rdx, r10
    rdx = t27;

    // 0x1408b37eb: sub rdx, rax
    rdx = t28;

    // 0x1408b37ee: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3641;

    // 0x1408b37fe: add rcx, rdx
    rcx = v5612;

    // 0x1408b380f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2943;

    // 0x1408b381a: mov rcx, rsi
    rcx = v5654;

    // 0x1408b3821: mov rdx, rsi
    rdx = v5654;

    // 0x1408b3836: mov r9, rdx
    r9 = v5694;

    // 0x1408b384a: mov rsi, r13
    rsi = v4975;

    // 0x1408b384d: xor rsi, rax
    rsi = v5714;

    // 0x1408b3854: mov rcx, rsi
    rcx = v5725;

    // 0x1408b385b: mov rdx, rsi
    rdx = v5725;

    // 0x1408b3872: mov rdi, r13
    rdi = v4975;

    // 0x1408b3875: xor rdi, rsi
    rdi = v5761;

    // 0x1408b387c: mov rcx, rdi
    rcx = v5772;

    // 0x1408b3883: mov r8, rdi
    r8 = v5772;

    // 0x1408b38aa: mov r10, rbx
    r10 = v5417;

    // 0x1408b38b0: mov r15, qword ptr [rbp - 0x98]
    r15 = v4119;

    // 0x1408b38c4: sub rax, rsi
    rax = v5843;

    // 0x1408b38ce: imul rax, rcx
    rax = v5845;

    // 0x1408b38f9: mov r8, r13
    r8 = v4975;

    // 0x1408b38fc: xor r8, rdi
    r8 = v5903;

    // 0x1408b3903: mov rcx, r8
    rcx = v5914;

    // 0x1408b390a: mov r9, r8
    r9 = v5914;

    // 0x1408b394a: mov r8, r13
    r8 = v4975;

    // 0x1408b3954: xor r8, rdi
    r8 = v5999;

    // 0x1408b395b: mov rcx, r8
    rcx = v6021;

    // 0x1408b3962: mov r9, r8
    r9 = v6021;

    // 0x1408b39a8: xor r13, rdi
    r13 = v6120;

    // 0x1408b39af: mov rcx, r13
    rcx = v6129;

    // 0x1408b39b6: mov r9, r13
    r9 = v6129;

    // 0x1408b39d1: add rax, rsi
    rax = v5866;

    // 0x1408b39d4: mov rcx, r9
    rcx = v6169;

    // 0x1408b39f5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1408b39f9: mov rcx, qword ptr [rcx + 0x50]
    rcx = v2054;

    // 0x1408b3a07: mov r8, rcx
    r8 = v6241;

    // 0x1408b3a0a: mov rdx, rcx
    rdx = v6241;

    // 0x1408b3a0d: xor r8, rdi
    r8 = t29;

    // 0x1408b3a10: imul r8, rdi
    r8 = t30;

    // 0x1408b3a14: mov rcx, r8
    rcx = v6256;

    // 0x1408b3a17: shr rcx, 0x3c
    rcx = t31;

    // 0x1408b3a1b: mov rsi, r8
    rsi = v6256;

    // 0x1408b3a1e: shr rsi, 0x20
    rsi = t32;

    // 0x1408b3a22: shr rsi, cl
    rsi = t33;

    // 0x1408b3a25: add r10, rax
    r10 = v6187;

    // 0x1408b3a28: xor rsi, r8
    rsi = t34;

    // 0x1408b3a2b: imul rsi, rdi
    rsi = t35;

    // 0x1408b3a39: mov rdi, rdx
    rdi = v6247;

    // 0x1408b3a3c: mov r9, rdx
    r9 = v6247;

    // 0x1408b3a3f: xor rdi, rax
    rdi = t36;

    // 0x1408b3a42: imul rdi, rax
    rdi = t37;

    // 0x1408b3a46: mov rcx, rdi
    rcx = v6317;

    // 0x1408b3a49: shr rcx, 0x3c
    rcx = t38;

    // 0x1408b3a4d: mov r8, rdi
    r8 = v6317;

    // 0x1408b3a50: shr r8, 0x20
    r8 = t39;

    // 0x1408b3a54: shr r8, cl
    r8 = t40;

    // 0x1408b3a57: xor r8, rdi
    r8 = t41;

    // 0x1408b3a5a: imul r8, rax
    r8 = t42;

    // 0x1408b3a61: mov r13, r15
    r13 = v5834;

    // 0x1408b3a64: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3479;

    // 0x1408b3a6d: mov rdi, r10
    rdi = v6285;

    // 0x1408b3a7a: mov r12, rdi
    r12 = v6372;

    // 0x1408b3a81: xor r8, rsi
    r8 = t43;

    // 0x1408b3a91: sete bl
    rbx = t44;

    // 0x1408b3aa1: mov r8, r9
    r8 = v6308;

    // 0x1408b3aa4: mov r14, r9
    r14 = v6308;

    // 0x1408b3aa7: xor r8, rax
    r8 = t45;

    // 0x1408b3aaa: imul r8, rax
    r8 = t46;

    // 0x1408b3aae: mov rcx, r8
    rcx = v6435;

    // 0x1408b3ab1: shr rcx, 0x3c
    rcx = t47;

    // 0x1408b3ab5: mov r9, r8
    r9 = v6435;

    // 0x1408b3ab8: shr r9, 0x20
    r9 = t48;

    // 0x1408b3abc: shr r9, cl
    r9 = t49;

    // 0x1408b3abf: xor r9, r8
    r9 = t50;

    // 0x1408b3ac2: imul r9, rax
    r9 = t51;

    // 0x1408b3ac6: xor r9, rsi
    r9 = t52;

    // 0x1408b3ad6: sete r11b
    r11 = t53;

    // 0x1408b3ae8: mov r8, r14
    r8 = v6426;

    // 0x1408b3af2: xor r8, rax
    r8 = t54;

    // 0x1408b3af5: imul r8, rax
    r8 = t55;

    // 0x1408b3af9: mov rcx, r8
    rcx = v6520;

    // 0x1408b3afc: shr rcx, 0x3c
    rcx = t56;

    // 0x1408b3b00: mov r9, r8
    r9 = v6520;

    // 0x1408b3b03: shr r9, 0x20
    r9 = t57;

    // 0x1408b3b07: shr r9, cl
    r9 = t58;

    // 0x1408b3b0a: xor r9, r8
    r9 = t59;

    // 0x1408b3b0d: imul r9, rax
    r9 = t60;

    // 0x1408b3b11: xor r9, rsi
    r9 = t61;

    // 0x1408b3b21: sete r15b
    r15 = t62;

    // 0x1408b3b33: mov r8, r14
    r8 = v6426;

    // 0x1408b3b36: xor r8, rax
    r8 = t63;

    // 0x1408b3b39: imul r8, rax
    r8 = t64;

    // 0x1408b3b3d: mov rcx, r8
    rcx = v6594;

    // 0x1408b3b40: shr rcx, 0x3c
    rcx = t65;

    // 0x1408b3b44: mov r9, r8
    r9 = v6594;

    // 0x1408b3b47: shr r9, 0x20
    r9 = t66;

    // 0x1408b3b4b: shr r9, cl
    r9 = t67;

    // 0x1408b3b4e: xor r9, r8
    r9 = t68;

    // 0x1408b3b51: imul r9, rax
    r9 = t69;

    // 0x1408b3b55: xor r9, rsi
    r9 = t70;

    // 0x1408b3b58: sub r9, r10
    r9 = t71;

    // 0x1408b3b62: sub r9, r12
    r9 = v6641;

    // 0x1408b3b6f: add r14, r9
    r14 = t72;

    // 0x1408b3b72: mov eax, r11d
    rax = t73;

    // 0x1408b3b75: and al, bl
    rax = t74;

    // 0x1408b3b77: and al, r15b
    rax = t75;

    // 0x1408b3b7a: movzx eax, al
    rax = t76;

    // 0x1408b3b95: sub rdi, rax
    rdi = v6372;

    // 0x1408b3b98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1408b3b9c: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1408b3bad: mov r9, rax
    r9 = v6744;

    // 0x1408b3bb0: xor r9, r8
    r9 = t77;

    // 0x1408b3bb3: imul r9, r8
    r9 = t78;

    // 0x1408b3bb7: mov rcx, r9
    rcx = v6757;

    // 0x1408b3bba: shr rcx, 0x3c
    rcx = t79;

    // 0x1408b3bbe: mov rsi, r9
    rsi = v6757;

    // 0x1408b3bc1: shr rsi, 0x20
    rsi = t80;

    // 0x1408b3bc5: shr rsi, cl
    rsi = t81;

    // 0x1408b3bd5: xor rsi, r9
    rsi = t82;

    // 0x1408b3bd8: imul rsi, r8
    rsi = t83;

    // 0x1408b3be6: mov r8, rax
    r8 = v6744;

    // 0x1408b3be9: mov r12, rax
    r12 = v6744;

    // 0x1408b3bec: xor r8, rdi
    r8 = t84;

    // 0x1408b3bef: imul r8, rdi
    r8 = t85;

    // 0x1408b3bf3: mov rcx, r8
    rcx = v6820;

    // 0x1408b3bf6: shr rcx, 0x3c
    rcx = t86;

    // 0x1408b3bfa: mov r9, r8
    r9 = v6820;

    // 0x1408b3bfd: shr r9, 0x20
    r9 = t87;

    // 0x1408b3c01: shr r9, cl
    r9 = t88;

    // 0x1408b3c04: xor r9, r8
    r9 = t89;

    // 0x1408b3c07: imul r9, rdi
    r9 = t90;

    // 0x1408b3c0e: mov r15, qword ptr [rbp - 0x50]
    r15 = v3575;

    // 0x1408b3c23: xor r9, rsi
    r9 = t91;

    // 0x1408b3c33: mov rax, qword ptr [rbp - 0x68]
    rax = v3258;

    // 0x1408b3c3e: lea rcx, [rax + rcx]
    rcx = v6907;

    // 0x1408b3c42: mov rax, rdx
    rax = v6742;

    // 0x1408b3c45: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x1408b3c57: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1408b3c65: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x1408b3c73: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1408b3c9d: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1408b3cab: mov rax, qword ptr [rbp - 0x60]
    rax = v3357;

    // 0x1408b3cba: mov rax, qword ptr [rbp - 0x90]
    rax = v3539;

    // 0x1408b3cc1: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3604;

    // 0x1408b3ced: mov r13, r12
    r13 = v6811;

    // 0x1408b3cf0: mov rdx, r12
    rdx = v6811;

    // 0x1408b3cf3: xor rdx, rbx
    rdx = t92;

    // 0x1408b3cf6: imul rdx, rbx
    rdx = t93;

    // 0x1408b3cfa: mov rcx, rdx
    rcx = v7061;

    // 0x1408b3cfd: shr rcx, 0x3c
    rcx = t94;

    // 0x1408b3d01: mov rax, rdx
    rax = v7061;

    // 0x1408b3d04: shr rax, 0x20
    rax = t95;

    // 0x1408b3d08: shr rax, cl
    rax = t96;

    // 0x1408b3d0b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3682;

    // 0x1408b3d12: mov r9, qword ptr [rbp - 0x80]
    r9 = v3701;

    // 0x1408b3d1b: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3891;

    // 0x1408b3d22: mov r9, qword ptr [rbp - 0x10]
    r9 = v4721;

    // 0x1408b3d26: mov r12, qword ptr [rbp - 0x40]
    r12 = v4763;

    // 0x1408b3d2e: xor rax, rdx
    rax = t97;

    // 0x1408b3d31: imul rax, rbx
    rax = t98;

    // 0x1408b3d35: xor rax, rsi
    rax = t99;

    // 0x1408b3d45: sete dil
    rdi = t100;

    // 0x1408b3d5a: mov rdx, r13
    rdx = v7050;

    // 0x1408b3d64: xor rdx, rax
    rdx = t101;

    // 0x1408b3d67: imul rdx, rax
    rdx = t102;

    // 0x1408b3d6b: mov rcx, rdx
    rcx = v7186;

    // 0x1408b3d6e: shr rcx, 0x3c
    rcx = t103;

    // 0x1408b3d72: mov rbx, rdx
    rbx = v7186;

    // 0x1408b3d75: shr rbx, 0x20
    rbx = t104;

    // 0x1408b3d79: shr rbx, cl
    rbx = t105;

    // 0x1408b3d7c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v4237;

    // 0x1408b3d83: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v4398;

    // 0x1408b3d8a: mov r12, qword ptr [rbp - 0x48]
    r12 = v4786;

    // 0x1408b3d92: xor rbx, rdx
    rbx = t106;

    // 0x1408b3d95: imul rbx, rax
    rbx = t107;

    // 0x1408b3d99: xor rbx, rsi
    rbx = t108;

    // 0x1408b3da9: sete bl
    rbx = t109;

    // 0x1408b3dbc: mov rdx, r13
    rdx = v7050;

    // 0x1408b3dbf: xor rdx, rax
    rdx = t110;

    // 0x1408b3dc2: imul rdx, rax
    rdx = t111;

    // 0x1408b3dc6: mov rcx, rdx
    rcx = v7277;

    // 0x1408b3dc9: shr rcx, 0x3c
    rcx = t112;

    // 0x1408b3dcd: mov r13, rdx
    r13 = v7277;

    // 0x1408b3dd0: shr r13, 0x20
    r13 = t113;

    // 0x1408b3dd4: shr r13, cl
    r13 = t114;

    // 0x1408b3de1: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v4498;

    // 0x1408b3df3: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4605;

    // 0x1408b3dfa: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4825;

    // 0x1408b3e01: mov r12, qword ptr [rbp - 0x30]
    r12 = v5624;

    // 0x1408b3e09: xor r13, rdx
    r13 = t115;

    // 0x1408b3e0c: imul r13, rax
    r13 = t116;

    // 0x1408b3e10: xor r13, rsi
    r13 = t117;

    // 0x1408b3e17: mov rax, r13
    rax = v7347;

    // 0x1408b3e1a: sub rax, r10
    rax = t118;

    // 0x1408b3e1d: sub rax, qword ptr [rbp - 0x138]
    rax = v7367;

    // 0x1408b3e24: sub rax, r14
    rax = v7375;

    // 0x1408b3e27: sub rax, r11
    rax = v7383;

    // 0x1408b3e34: add rcx, rax
    rcx = t119;

    // 0x1408b3e3b: add r10, qword ptr [rbp - 0x140]
    r10 = v7409;

    // 0x1408b3e42: add r10, r11
    r10 = v7417;

    // 0x1408b3e52: and dil, byte ptr [rbp - 0x60]
    rdi = t120;

    // 0x1408b3e56: and dil, bl
    rdi = t121;

    // 0x1408b3e59: movzx eax, dil
    rax = t122;

    // 0x1408b3e64: mov r14, rax
    r14 = v7461;

    // 0x1408b3e6b: add r13, rcx
    r13 = v7435;

    // 0x1408b3e7c: mov r11, qword ptr [rbp - 0x98]
    r11 = v4119;

    // 0x1408b3e9d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5354;

    // 0x1408b3ea4: sub rax, rcx
    rax = t123;

    // 0x1408b3ea7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3273;

    // 0x1408b3eaf: add rax, rcx
    rax = v7527;

    // 0x1408b3eb2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2816;

    // 0x1408b3eb6: sub rcx, rax
    rcx = t124;

    // 0x1408b3eb9: add rdx, rcx
    rdx = t125;

    // 0x1408b3ebc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6217;

    // 0x1408b3ec0: mov r15, qword ptr [rbp - 0x28]
    r15 = v5853;

    // 0x1408b3ec4: or rcx, r15
    rcx = v7571;

    // 0x1408b3ecb: imul rdx, rcx
    rdx = v7561;

    // 0x1408b3ecf: mov rsi, r8
    rsi = v7036;

    // 0x1408b3ed2: sub rsi, rax
    rsi = t126;

    // 0x1408b3ed5: sub rsi, rdx
    rsi = t127;

    // 0x1408b3ed8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4332;

    // 0x1408b3edf: sub r10, rax
    r10 = t128;

    // 0x1408b3ee2: sub r10, rdx
    r10 = t129;

    // 0x1408b3ee5: add rdx, rax
    rdx = t130;

    // 0x1408b3ee8: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6699;

    // 0x1408b3eef: or r9, qword ptr [rbp - 0x38]
    r9 = v6380;

    // 0x1408b3ef7: sub r10, rsi
    r10 = v7623;

    // 0x1408b3efa: add rdx, rsi
    rdx = v7631;

    // 0x1408b3efd: or r14, qword ptr [rbp - 0xe8]
    r14 = v6871;

    // 0x1408b3f0e: add r10, rax
    r10 = t131;

    // 0x1408b3f19: add rdx, r10
    rdx = v7660;

    // 0x1408b3f1c: mov rax, qword ptr [rbp - 0x168]
    rax = v5970;

    // 0x1408b3f3a: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v4267;

    // 0x1408b3f44: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3374;

    // 0x1408b3f4b: add rcx, rsi
    rcx = v7733;

    // 0x1408b3f4e: mov r11, r9
    r11 = v7641;

    // 0x1408b3f51: or r11, r14
    r11 = v7668;

    // 0x1408b3f54: mov bl, byte ptr [rbp - 0x70]
    rbx = t132;

    // 0x1408b3f61: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x1408b3f6c: mov r13, r14
    r13 = v7768;

    // 0x1408b3f6f: setne dl
    rdx = t133;

    // 0x1408b3f72: or dl, bl
    rdx = t133;

    // 0x1408b3f74: and dl, r10b
    rdx = t134;

    // 0x1408b3f7a: or rdx, r11
    rdx = v7745;

    // 0x1408b3f81: mov rax, rcx
    rax = v7735;

    // 0x1408b3f92: mov rdx, r12
    rdx = v7723;

    // 0x1408b3f98: add rax, r14
    rax = v7840;

    // 0x1408b3f9f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6926;

    // 0x1408b3fa6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3931;

    // 0x1408b3fc0: mov r12, rdi
    r12 = v7537;

    // 0x1408b3fc7: sub rdx, r12
    rdx = v7889;

    // 0x1408b3fd7: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7913;

    // 0x1408b3fdc: sub rax, r12
    rax = v7881;

    // 0x1408b3fe6: add r12, qword ptr [rbp - 0x100]
    r12 = v4744;

    // 0x1408b3ff0: add r12, rax
    r12 = v7941;

    // 0x1408b3ff7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7004;

    // 0x1408b3ffe: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6426;

    // 0x1408b4005: sub rdx, rcx
    rdx = t135;

    // 0x1408b4008: or r9, r15
    r9 = v7571;

    // 0x1408b400b: mov rax, qword ptr [rbp - 0x18]
    rax = v6217;

    // 0x1408b400f: or rax, qword ptr [rbp - 0xb0]
    rax = v3128;

    // 0x1408b4016: mov r10, qword ptr [rbp - 0x108]
    r10 = v3232;

    // 0x1408b401d: or rax, r10
    rax = v8001;

    // 0x1408b4020: or rax, r9
    rax = v8010;

    // 0x1408b402a: imul rax, rdx
    rax = v7984;

    // 0x1408b402e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4332;

    // 0x1408b4035: sub rdx, rcx
    rdx = t136;

    // 0x1408b4038: sub rdx, rax
    rdx = t137;

    // 0x1408b4045: add rdx, rdi
    rdx = t138;

    // 0x1408b4048: add rax, rcx
    rax = t139;

    // 0x1408b404b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7668;

    // 0x1408b4053: add rdx, rax
    rdx = v8063;

    // 0x1408b4056: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5354;

    // 0x1408b405d: mov rax, rdi
    rax = v8085;

    // 0x1408b4060: shr rax, 0x17
    rax = t140;

    // 0x1408b406e: and r12, rax
    r12 = t141;

    // 0x1408b4071: and eax, 0x7ff
    rax = t142;

    // 0x1408b4076: mov ecx, edi
    rcx = t143;

    // 0x1408b4078: mov r15d, edi
    r15 = t144;

    // 0x1408b407b: shr rdi, 0x22
    rdi = t145;

    // 0x1408b4085: and edi, r11d
    rdi = t146;

    // 0x1408b4088: shl edi, 0xb
    rdi = t147;

    // 0x1408b408b: or rdi, rax
    rdi = t148;

    // 0x1408b408e: or r12, rdi
    r12 = t149;

    // 0x1408b4091: and ecx, r11d
    rcx = t150;

    // 0x1408b4094: shl ecx, 0xb
    rcx = t151;

    // 0x1408b4097: and r15d, 0x7e0000
    r15 = t152;

    // 0x1408b409e: shl r15, 0xb
    r15 = t153;

    // 0x1408b40a2: or r15, rcx
    r15 = t154;

    // 0x1408b40a8: adc r12, 0
    r12 = t155;

    // 0x1408b40b0: mov rax, r12
    rax = v8204;

    // 0x1408b40b3: shl rax, 0x22
    rax = t156;

    // 0x1408b40b7: or rax, r15
    rax = t157;

    // 0x1408b40c4: and rdx, rax
    rdx = t158;

    // 0x1408b40c7: lea r15, [r8 + rax]
    r15 = v8232;

    // 0x1408b40ce: mov rcx, r15
    rcx = v8248;

    // 0x1408b40d1: sub r15, rax
    r15 = v8248;

    // 0x1408b40de: and rcx, rdi
    rcx = t159;

    // 0x1408b40e5: shr r12, 1
    r12 = t160;

    // 0x1408b40f1: adc r8d, r12d
    r8 = t161;

    // 0x1408b40f4: and r15, rdi
    r15 = t162;

    // 0x1408b40fa: sbb r8d, eax
    r8 = t161;

    // 0x1408b40fd: shl r8, 0x23
    r8 = t163;

    // 0x1408b4101: or r8, r15
    r8 = t164;

    // 0x1408b4104: mov rax, rbx
    rax = v8071;

    // 0x1408b4107: mov r15, rbx
    r15 = v8071;

    // 0x1408b410a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6217;

    // 0x1408b410e: or rax, rdi
    rax = v8357;

    // 0x1408b4111: or rax, r9
    rax = v7992;

    // 0x1408b4114: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3128;

    // 0x1408b411b: or rcx, r10
    rcx = v8373;

    // 0x1408b411e: mov r12, qword ptr [rbp - 0x110]
    r12 = v3019;

    // 0x1408b4135: imul rax, r8
    rax = t165;

    // 0x1408b4143: imul rdx, r8
    rdx = t166;

    // 0x1408b4147: add rdx, qword ptr [rbp - 0x148]
    rdx = t167;

    // 0x1408b414e: imul rdx, rcx
    rdx = v8410;

    // 0x1408b4152: add rdx, rax
    rdx = t168;

    // 0x1408b415c: mov r9, qword ptr [rbp - 0x158]
    r9 = v6939;

    // 0x1408b4163: add rsi, r9
    rsi = v8441;

    // 0x1408b416b: add rsi, r14
    rsi = v7840;

    // 0x1408b4175: mov rbx, r13
    rbx = v7792;

    // 0x1408b4187: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v4975;

    // 0x1408b418e: sub rax, r10
    rax = v8478;

    // 0x1408b41a7: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v5322;

    // 0x1408b41ae: sub rsi, rax
    rsi = v8508;

    // 0x1408b41b1: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8510;

    // 0x1408b41b6: add rax, rsi
    rax = v8518;

    // 0x1408b41b9: add rsi, rdx
    rsi = v8518;

    // 0x1408b41bc: mov rdx, rsi
    rdx = v8530;

    // 0x1408b41bf: mov r14, rsi
    r14 = v8530;

    // 0x1408b41c5: mov rsi, rdx
    rsi = v8542;

    // 0x1408b41dd: sub rdi, rsi
    rdi = v8562;

    // 0x1408b41e9: add rax, r8
    rax = v8522;

    // 0x1408b41ec: add r14, r8
    r14 = v8540;

    // 0x1408b41ef: sub rdx, r10
    rdx = v8542;

    // 0x1408b41f2: add rdx, qword ptr [rbp - 0x1d0]
    rdx = t169;

    // 0x1408b41f9: sub rdx, rsi
    rdx = v8608;

    // 0x1408b41fc: sub rdx, rdi
    rdx = v8616;

    // 0x1408b4202: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6699;

    // 0x1408b420d: add rax, r14
    rax = v8584;

    // 0x1408b4210: sub rdx, r14
    rdx = v8624;

    // 0x1408b4217: add rdx, rax
    rdx = v8646;

    // 0x1408b422b: imul rax, qword ptr [rbp - 0x228]
    rax = t170;

    // 0x1408b4233: mov rdx, qword ptr [rbp - 0x230]
    rdx = v3407;

    // 0x1408b423a: imul rdx, rcx
    rdx = v8691;

    // 0x1408b423e: add rdx, rax
    rdx = t171;

    // 0x1408b4248: and r11d, r9d
    r11 = t172;

    // 0x1408b424b: shl r11, 0xc
    r11 = t173;

    // 0x1408b424f: and r9d, 0x1e0000
    r9 = t174;

    // 0x1408b4256: shl r9, 0xc
    r9 = t175;

    // 0x1408b425a: or r9, r11
    r9 = t176;

    // 0x1408b425d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7019;

    // 0x1408b4264: mov rax, rsi
    rax = v8753;

    // 0x1408b426b: shr r9, 1
    r9 = t177;

    // 0x1408b426e: lea edx, [rax + r9]
    rdx = t178;

    // 0x1408b4275: sub edx, eax
    rdx = t178;

    // 0x1408b4277: mov rax, rsi
    rax = v8753;

    // 0x1408b4287: shl rdx, 0x23
    rdx = t179;

    // 0x1408b428b: or rax, rdx
    rax = v8800;

    // 0x1408b428e: mov rsi, rax
    rsi = v8807;

    // 0x1408b429b: imul rax, rsi
    rax = t180;

    // 0x1408b42a9: imul rdx, rsi
    rdx = t181;

    // 0x1408b42ad: add rdx, qword ptr [rbp - 0x180]
    rdx = t182;

    // 0x1408b42b4: imul rdx, rcx
    rdx = v8828;

    // 0x1408b42b8: add rdx, rax
    rdx = t183;

    // 0x1408b42bb: mov rsi, qword ptr [rbp - 0x188]
    rsi = v6991;

    // 0x1408b42d3: mov r10, qword ptr [rbp - 0x190]
    r10 = v6978;

    // 0x1408b42f4: mov al, byte ptr [rbp - 1]
    rax = t184;

    // 0x1408b42f7: and al, byte ptr [rbp - 2]
    rax = t185;

    // 0x1408b42fa: and al, byte ptr [rbp - 3]
    rax = t186;

    // 0x1408b42fd: movzx eax, al
    rax = t187;

    // 0x1408b4300: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3479;

    // 0x1408b4309: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3446;

    // 0x1408b4313: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3575;

    // 0x1408b4342: mov dl, byte ptr [rbp - 0x60]
    rdx = t188;

    // 0x1408b4345: and dl, byte ptr [rbp - 0x88]
    rdx = t189;

    // 0x1408b434b: and dl, byte ptr [rbp - 0x90]
    rdx = t190;

    // 0x1408b4351: movzx edx, dl
    rdx = t191;

    // 0x1408b4362: or r12, qword ptr [rbp - 0x108]
    r12 = v9030;

    // 0x1408b436c: imul r10, r12
    r10 = v8880;

    // 0x1408b4370: mov rax, r12
    rax = v9044;

    // 0x1408b4373: mul rcx
    rax = v8872;

    // 0x1408b4376: add rdx, r10
    rdx = v9051;

    // 0x1408b4395: mov r12, rbx
    r12 = v8474;

    // 0x1408b4398: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4744;

    // 0x1408b439f: mov rax, qword ptr [rbp - 0xc8]
    rax = v7004;

    // 0x1408b43a6: sub rdi, rax
    rdi = t192;

    // 0x1408b43a9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3273;

    // 0x1408b43b1: add rdi, rax
    rdi = v9112;

    // 0x1408b43b4: mov r11, qword ptr [rbp - 0x198]
    r11 = v6952;

    // 0x1408b43bb: sub r11, rdi
    r11 = t193;

    // 0x1408b43be: imul r11, qword ptr [rbp - 0x10]
    r11 = v9138;

    // 0x1408b43c3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2816;

    // 0x1408b43c7: sub rdx, rdi
    rdx = t194;

    // 0x1408b43ca: add rdx, qword ptr [rbp - 0x210]
    rdx = t195;

    // 0x1408b43e5: sub rcx, rdi
    rcx = t196;

    // 0x1408b43e8: sub rcx, r11
    rcx = t197;

    // 0x1408b43eb: mov r10, qword ptr [rbp - 0x38]
    r10 = v6380;

    // 0x1408b43f3: sub rax, rdi
    rax = t198;

    // 0x1408b43f6: sub rax, r11
    rax = t199;

    // 0x1408b43f9: sub rax, rcx
    rax = v9206;

    // 0x1408b4400: sub rdx, r11
    rdx = t200;

    // 0x1408b4403: sub rdx, rcx
    rdx = v9226;

    // 0x1408b4406: sub rdx, rax
    rdx = v9234;

    // 0x1408b440d: add r11, rdi
    r11 = t201;

    // 0x1408b4410: add r11, rcx
    r11 = v9254;

    // 0x1408b4413: add r11, rax
    r11 = v9262;

    // 0x1408b4416: add r11, rdx
    r11 = v9270;

    // 0x1408b4435: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v6169;

    // 0x1408b443c: sub rdx, rax
    rdx = v9311;

    // 0x1408b444c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6217;

    // 0x1408b4454: add rcx, rax
    rcx = v9307;

    // 0x1408b4461: sub rax, rcx
    rax = v9345;

    // 0x1408b4468: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7347;

    // 0x1408b446c: sub rdx, rcx
    rdx = v9359;

    // 0x1408b446f: sub rdx, rax
    rdx = v9361;

    // 0x1408b4472: mov r9, rdx
    r9 = v9369;

    // 0x1408b447f: add rdx, r9
    rdx = t202;

    // 0x1408b4482: add rcx, qword ptr [rbp - 0x68]
    rcx = v6913;

    // 0x1408b4486: add rcx, rax
    rcx = v9389;

    // 0x1408b4496: mov r11, qword ptr [rbp - 0x40]
    r11 = v7461;

    // 0x1408b449e: add rax, rdx
    rax = v9407;

    // 0x1408b44ce: add rcx, rdx
    rcx = v9452;

    // 0x1408b44d1: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9454;

    // 0x1408b44ea: sub rdx, rsi
    rdx = v9466;

    // 0x1408b44f1: sub rdx, r10
    rdx = v9488;

    // 0x1408b4505: sub rdx, rdi
    rdx = v9500;

    // 0x1408b451d: sub rdx, r8
    rdx = v9522;

    // 0x1408b4531: add rax, qword ptr [rbp - 0x218]
    rax = v4285;

    // 0x1408b453b: add rax, rsi
    rax = v9574;

    // 0x1408b453e: add rax, r10
    rax = v9582;

    // 0x1408b4541: add rax, rdi
    rax = v9590;

    // 0x1408b4544: add rax, r8
    rax = v9598;

    // 0x1408b4547: add rax, r9
    rax = v9606;

    // 0x1408b4562: pop rbp
    rbp = v2057;

    // 0x1404521fa: mov rsp, r12
    rsp = v9108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7700;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7848;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7961;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8077;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8422;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8455;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8666;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8697;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8840;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9278;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045220a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x14048f49b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402246f5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140224703: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140224718: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9e;
    *(uint8_t*)0x7fff001fefe6 = 0xf7;
    *(uint8_t*)0x7fff001fefe5 = 0xa3;
    *(uint8_t*)0x7fff001fefe4 = 0xa4;
    *(uint8_t*)0x7fff001fefe3 = 0x6e;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0x25;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1408b2f55: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408b2f60: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1408b2f6c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v2816;

    // 0x1408b3028: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3019;

    // 0x1408b3039: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x1408b3062: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2992;

    // 0x1408b3078: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3128;

    // 0x1408b30c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x580e7556c4009ecd;

    // 0x1408b30c9: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3232;

    // 0x1408b30e1: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3258;

    // 0x1408b30f2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5044ae93571331a7;

    // 0x1408b3105: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5044ae93571331a8;

    // 0x1408b313f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v3357;

    // 0x1408b314a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t287;
    *(uint8_t*)0x7fff001fec2e = t288;
    *(uint8_t*)0x7fff001fec2d = t289;
    *(uint8_t*)0x7fff001fec2c = t290;
    *(uint8_t*)0x7fff001fec2b = t291;
    *(uint8_t*)0x7fff001fec2a = t292;
    *(uint8_t*)0x7fff001fec29 = t293;
    *(uint64_t*)0x7fff001fec28 = v3374;

    // 0x1408b3151: mov r14d, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x1408b3154: mov qword ptr [rbp - 0x228], r14
    *(uint8_t*)0x7fff001fec0f = t295;
    *(uint8_t*)0x7fff001fec0e = t296;
    *(uint8_t*)0x7fff001fec0d = t297;
    *(uint8_t*)0x7fff001fec0c = t298;
    *(uint8_t*)0x7fff001fec0b = t291;
    *(uint8_t*)0x7fff001fec0a = t292;
    *(uint8_t*)0x7fff001fec09 = t293;
    *(uint64_t*)0x7fff001fec08 = v3388;

    // 0x1408b3170: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t299;
    *(uint8_t*)0x7fff001fec06 = t300;
    *(uint8_t*)0x7fff001fec05 = t301;
    *(uint8_t*)0x7fff001fec04 = t302;
    *(uint8_t*)0x7fff001fec03 = t303;
    *(uint8_t*)0x7fff001fec02 = t304;
    *(uint8_t*)0x7fff001fec01 = t305;
    *(uint64_t*)0x7fff001fec00 = v3407;

    // 0x1408b31a5: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfbf24ad20b50ed22;

    // 0x1408b31ac: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3479;

    // 0x1408b31dd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xeb;
    *(uint64_t*)0x7fff001feda0 = v3539;

    // 0x1408b31f0: cmp r11, r9
    *(bytes<0>*)<sym> = 0xc5cc46e82973f3d4;

    // 0x1408b31f7: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3575;

    // 0x1408b3205: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3604;

    // 0x1408b3219: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3621;

    // 0x1408b322a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3641;

    // 0x1408b323e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v3682;

    // 0x1408b3249: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3701;

    // 0x1408b325a: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0xa3;
    *(uint8_t*)0x7fff001fec16 = 0x1;
    *(uint8_t*)0x7fff001fec15 = 0xb3;
    *(uint8_t*)0x7fff001fec14 = 0x6c;
    *(uint8_t*)0x7fff001fec13 = 0xe;
    *(uint8_t*)0x7fff001fec12 = 0x4a;
    *(uint8_t*)0x7fff001fec11 = 0x69;
    *(uint64_t*)0x7fff001fec10 = v3718;

    // 0x1408b3270: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x8a;
    *(uint8_t*)0x7fff001fed16 = 0xe7;
    *(uint8_t*)0x7fff001fed15 = 0x77;
    *(uint8_t*)0x7fff001fed14 = 0xd6;
    *(uint8_t*)0x7fff001fed13 = 0x7c;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0xf9;
    *(uint64_t*)0x7fff001fed10 = v3745;

    // 0x1408b327b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3764;

    // 0x1408b32a6: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3273;

    // 0x1408b32db: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3446;

    // 0x1408b32e5: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v3891;

    // 0x1408b32ef: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3910;

    // 0x1408b3300: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0xaf;
    *(uint8_t*)0x7fff001fed3d = 0x28;
    *(uint8_t*)0x7fff001fed3c = 0xef;
    *(uint8_t*)0x7fff001fed3b = 0xec;
    *(uint8_t*)0x7fff001fed3a = 0x9a;
    *(uint8_t*)0x7fff001fed39 = 0x84;
    *(uint64_t*)0x7fff001fed38 = v3931;

    // 0x1408b332b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3978;

    // 0x1408b339a: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x61;
    *(uint8_t*)0x7fff001fec26 = 0xce;
    *(uint8_t*)0x7fff001fec25 = 0x9d;
    *(uint8_t*)0x7fff001fec24 = 0x1b;
    *(uint8_t*)0x7fff001fec23 = 0x8c;
    *(uint8_t*)0x7fff001fec22 = 0x90;
    *(uint8_t*)0x7fff001fec21 = 0xa1;
    *(uint64_t*)0x7fff001fec20 = v4098;

    // 0x1408b33f8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4218;

    // 0x1408b33ff: mov qword ptr [rbp - 0x1c8], r13
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v4237;

    // 0x1408b3420: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x58;
    *(uint8_t*)0x7fff001fec4e = 0x33;
    *(uint8_t*)0x7fff001fec4d = 0xf9;
    *(uint8_t*)0x7fff001fec4c = 0x6b;
    *(uint8_t*)0x7fff001fec4b = 0xb3;
    *(uint8_t*)0x7fff001fec4a = 0x31;
    *(uint8_t*)0x7fff001fec49 = 0x26;
    *(uint64_t*)0x7fff001fec48 = v4267;

    // 0x1408b342e: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x3d;
    *(uint64_t*)0x7fff001fec18 = v4285;

    // 0x1408b3460: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xae;
    *(uint8_t*)0x7fff001fed46 = 0x17;
    *(uint8_t*)0x7fff001fed45 = 0x7a;
    *(uint8_t*)0x7fff001fed44 = 0x7d;
    *(uint8_t*)0x7fff001fed43 = 0x39;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0x27;
    *(uint64_t*)0x7fff001fed40 = v4332;

    // 0x1408b3492: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4398;

    // 0x1408b34a9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x9e;
    *(uint8_t*)0x7fff001fed9e = 0xf7;
    *(uint8_t*)0x7fff001fed9d = 0xa3;
    *(uint8_t*)0x7fff001fed9c = 0xa4;
    *(uint8_t*)0x7fff001fed9b = 0x6e;
    *(uint8_t*)0x7fff001fed9a = 0x31;
    *(uint8_t*)0x7fff001fed99 = 0x25;
    *(uint64_t*)0x7fff001fed98 = v4119;

    // 0x1408b34e9: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x5a;
    *(uint8_t*)0x7fff001fec76 = 0xb3;
    *(uint8_t*)0x7fff001fec75 = 0x5e;
    *(uint8_t*)0x7fff001fec74 = 0x29;
    *(uint8_t*)0x7fff001fec73 = 0x1c;
    *(uint8_t*)0x7fff001fec72 = 0x55;
    *(uint8_t*)0x7fff001fec71 = 0xb;
    *(uint64_t*)0x7fff001fec70 = v4498;

    // 0x1408b3532: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xf0;
    *(uint64_t*)0x7fff001fec78 = v4605;

    // 0x1408b3599: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4721;

    // 0x1408b35b6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x86;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0x7b;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0x1;
    *(uint64_t*)0x7fff001fed30 = v4744;

    // 0x1408b35c0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4763;

    // 0x1408b35d0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4786;

    // 0x1408b35e3: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x80;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x80000000;

    // 0x1408b35ed: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4825;

    // 0x1408b3635: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b3677: cmp rbx, r14
    *(bytes<0>*)<sym> = v4697;

    // 0x1408b367e: cmp rdi, r14
    *(bytes<0>*)<sym> = v4859;

    // 0x1408b3693: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b36d9: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b36de: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b36ef: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b3728: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x19;
    *(uint8_t*)0x7fff001fec5e = 0x53;
    *(uint8_t*)0x7fff001fec5d = 0xda;
    *(uint8_t*)0x7fff001fec5c = 0x52;
    *(uint8_t*)0x7fff001fec5b = 0x2e;
    *(uint8_t*)0x7fff001fec5a = 0xe5;
    *(uint8_t*)0x7fff001fec59 = 0xb;
    *(uint64_t*)0x7fff001fec58 = v5322;

    // 0x1408b3744: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t306;
    *(uint8_t*)0x7fff001fed5e = t307;
    *(uint8_t*)0x7fff001fed5d = t308;
    *(uint8_t*)0x7fff001fed5c = t309;
    *(uint8_t*)0x7fff001fed5b = t310;
    *(uint8_t*)0x7fff001fed5a = t311;
    *(uint8_t*)0x7fff001fed59 = t312;
    *(uint64_t*)0x7fff001fed58 = v5354;

    // 0x1408b375d: and eax, 0xab288830
    *(bytes<0>*)<sym> = t313;

    // 0x1408b37a1: cmp r11, rdi
    *(bytes<0>*)<sym> = t314;

    // 0x1408b37ac: lea r11d, [r10 + r14]
    *(bytes<0>*)<sym> = t315;

    // 0x1408b37b0: lea edi, [rdi + r11*2]
    *(bytes<0>*)<sym> = t316;

    // 0x1408b37b4: add edi, 0x357700c2
    *(bytes<0>*)<sym> = t317;

    // 0x1408b37ba: and edi, 0x46b1fe17
    *(bytes<0>*)<sym> = t318;

    // 0x1408b37c0: cmp r12d, 0x1ab28883
    *(bytes<0>*)<sym> = t319;

    // 0x1408b37c7: adc r10d, r14d
    *(bytes<0>*)<sym> = t320;

    // 0x1408b37cd: cmp r8, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x1408b37d0: sbb r10d, edi
    *(bytes<0>*)<sym> = t322;

    // 0x1408b37d3: add r10d, 0x7e147f6c
    *(bytes<0>*)<sym> = t323;

    // 0x1408b37e1: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = t324;
    *(uint8_t*)0x7fff001fec66 = t325;
    *(uint8_t*)0x7fff001fec65 = t326;
    *(uint8_t*)0x7fff001fec64 = t327;
    *(uint8_t*)0x7fff001fec63 = t328;
    *(uint8_t*)0x7fff001fec62 = t329;
    *(uint8_t*)0x7fff001fec61 = t330;
    *(uint64_t*)0x7fff001fec60 = v5568;

    // 0x1408b3801: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5624;

    // 0x1408b3839: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0xe8;
    *(uint8_t*)0x7fff001fec36 = 0xaa;
    *(uint8_t*)0x7fff001fec35 = 0xe4;
    *(uint8_t*)0x7fff001fec34 = 0x8d;
    *(uint8_t*)0x7fff001fec33 = 0xf0;
    *(uint8_t*)0x7fff001fec32 = 0xcf;
    *(uint8_t*)0x7fff001fec31 = 0x4c;
    *(uint64_t*)0x7fff001fec30 = v5694;

    // 0x1408b38ca: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5853;

    // 0x1408b38e2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xc5;
    *(uint8_t*)0x7fff001fecbe = 0x39;
    *(uint8_t*)0x7fff001fecbd = 0xcd;
    *(uint8_t*)0x7fff001fecbc = 0x5c;
    *(uint8_t*)0x7fff001fecbb = 0xa5;
    *(uint8_t*)0x7fff001fecba = 0xb7;
    *(uint8_t*)0x7fff001fecb9 = 0x70;
    *(uint64_t*)0x7fff001fecb8 = v5879;

    // 0x1408b38ec: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1408b392d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x50;
    *(uint8_t*)0x7fff001fecce = 0x3c;
    *(uint8_t*)0x7fff001feccd = 0x95;
    *(uint8_t*)0x7fff001feccc = 0x4a;
    *(uint8_t*)0x7fff001feccb = 0x44;
    *(uint8_t*)0x7fff001fecca = 0xd6;
    *(uint8_t*)0x7fff001fecc9 = 0xc;
    *(uint64_t*)0x7fff001fecc8 = v5970;

    // 0x1408b393a: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1408b394d: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4975;

    // 0x1408b398b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x49;
    *(uint8_t*)0x7fff001fecd6 = 0x2c;
    *(uint8_t*)0x7fff001fecd5 = 0x24;
    *(uint8_t*)0x7fff001fecd4 = 0x51;
    *(uint8_t*)0x7fff001fecd3 = 0x11;
    *(uint8_t*)0x7fff001fecd2 = 0xf7;
    *(uint8_t*)0x7fff001fecd1 = 0xc4;
    *(uint64_t*)0x7fff001fecd0 = v6091;

    // 0x1408b3998: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1408b39ca: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0xc4;
    *(uint8_t*)0x7fff001fec56 = 0x24;
    *(uint8_t*)0x7fff001fec55 = 0x9d;
    *(uint8_t*)0x7fff001fec54 = 0x97;
    *(uint8_t*)0x7fff001fec53 = 0xba;
    *(uint8_t*)0x7fff001fec52 = 0x7f;
    *(uint8_t*)0x7fff001fec51 = 0x6f;
    *(uint64_t*)0x7fff001fec50 = v6169;

    // 0x1408b39ed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6217;

    // 0x1408b3a76: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6380;

    // 0x1408b3a8e: cmp r8, rax
    *(bytes<0>*)<sym> = t331;

    // 0x1408b3a94: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t332;
    *(uint8_t*)0x7fff001fee2e = t332;

    // 0x1408b3ad3: cmp r9, rax
    *(bytes<0>*)<sym> = t333;

    // 0x1408b3ada: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t334;
    *(uint8_t*)0x7fff001fee2d = t334;

    // 0x1408b3aeb: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t335;
    *(uint8_t*)0x7fff001fece6 = t336;
    *(uint8_t*)0x7fff001fece5 = t337;
    *(uint8_t*)0x7fff001fece4 = t338;
    *(uint8_t*)0x7fff001fece3 = t339;
    *(uint8_t*)0x7fff001fece2 = t340;
    *(uint8_t*)0x7fff001fece1 = t341;
    *(uint64_t*)0x7fff001fece0 = v6426;

    // 0x1408b3b1e: cmp r9, rax
    *(bytes<0>*)<sym> = t342;

    // 0x1408b3b25: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t343;
    *(uint8_t*)0x7fff001fee2f = t343;

    // 0x1408b3b5b: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6395;

    // 0x1408b3b72: mov eax, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x1408b3b7a: movzx eax, al
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x1408b3b7f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6699;

    // 0x1408b3b8e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6721;

    // 0x1408b3c18: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6871;

    // 0x1408b3c30: cmp r9, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x1408b3c48: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0xba;
    *(uint8_t*)0x7fff001fedcd = 0xd5;
    *(uint8_t*)0x7fff001fedcc = 0xac;
    *(uint8_t*)0x7fff001fedcb = 0x36;
    *(uint8_t*)0x7fff001fedca = 0xc6;
    *(uint8_t*)0x7fff001fedc9 = 0xc1;
    *(uint64_t*)0x7fff001fedc8 = v6913;

    // 0x1408b3c50: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v6926;

    // 0x1408b3c5e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
    *(uint64_t*)0x7fff001fecd8 = v6939;

    // 0x1408b3c6c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t355;
    *(uint8_t*)0x7fff001fec9e = t356;
    *(uint8_t*)0x7fff001fec9d = t357;
    *(uint8_t*)0x7fff001fec9c = t358;
    *(uint8_t*)0x7fff001fec9b = t359;
    *(uint8_t*)0x7fff001fec9a = t360;
    *(uint8_t*)0x7fff001fec99 = t361;
    *(uint64_t*)0x7fff001fec98 = v6952;

    // 0x1408b3c7a: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t362;
    *(uint8_t*)0x7fff001fecb6 = t363;
    *(uint8_t*)0x7fff001fecb5 = t364;
    *(uint8_t*)0x7fff001fecb4 = t365;
    *(uint8_t*)0x7fff001fecb3 = t366;
    *(uint8_t*)0x7fff001fecb2 = t367;
    *(uint8_t*)0x7fff001fecb1 = t368;
    *(uint64_t*)0x7fff001fecb0 = v6965;

    // 0x1408b3c88: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6978;

    // 0x1408b3c96: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6991;

    // 0x1408b3ca4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t369;
    *(uint8_t*)0x7fff001fed6e = t370;
    *(uint8_t*)0x7fff001fed6d = t371;
    *(uint8_t*)0x7fff001fed6c = t372;
    *(uint8_t*)0x7fff001fed6b = t373;
    *(uint8_t*)0x7fff001fed6a = t374;
    *(uint8_t*)0x7fff001fed69 = t375;
    *(uint64_t*)0x7fff001fed68 = v7004;

    // 0x1408b3cb3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7019;

    // 0x1408b3d16: movups xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint8_t*)0x7fff001febf7 = 0x8a;
    *(uint8_t*)0x7fff001febf6 = 0xe7;
    *(uint8_t*)0x7fff001febf5 = 0x77;
    *(uint8_t*)0x7fff001febf4 = 0xd6;
    *(uint8_t*)0x7fff001febf3 = 0x7c;
    *(uint8_t*)0x7fff001febf2 = 0x33;
    *(uint8_t*)0x7fff001febf1 = 0xf9;
    *(uint128_t*)0x7fff001febf0 = 0x8ae777d67c33f9aa;

    // 0x1408b3d2a: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v7117;

    // 0x1408b3d42: cmp rax, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x1408b3d5d: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = t377;
    *(uint8_t*)0x7fff001fecee = t378;
    *(uint8_t*)0x7fff001feced = t379;
    *(uint8_t*)0x7fff001fecec = t380;
    *(uint8_t*)0x7fff001feceb = t381;
    *(uint8_t*)0x7fff001fecea = t382;
    *(uint8_t*)0x7fff001fece9 = t383;
    *(uint64_t*)0x7fff001fece8 = v7050;

    // 0x1408b3d8e: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v7217;

    // 0x1408b3da6: cmp rbx, rax
    *(bytes<0>*)<sym> = t384;

    // 0x1408b3def: mov dword ptr [rcx + r9], r12d
    *(uint8_t*)0x7fff001ff023 = 0x80;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x80000000;

    // 0x1408b3e05: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x19;
    *(uint8_t*)0x7fff001ff00e = 0x53;
    *(uint8_t*)0x7fff001ff00d = 0xda;
    *(uint8_t*)0x7fff001ff00c = 0x52;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xe5;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v7323;

    // 0x1408b3e13: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v7347;

    // 0x1408b3e59: movzx eax, dil
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1408b3e67: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7461;

    // 0x1408b3e6e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x22;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0x59;
    *(uint8_t*)0x7fff001fedec = 0x89;
    *(uint8_t*)0x7fff001fedeb = 0xa9;
    *(uint8_t*)0x7fff001fedea = 0x93;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint64_t*)0x7fff001fede8 = v7485;

    // 0x1408b3ec7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7573;

    // 0x1408b3f15: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7668;

    // 0x1408b3f65: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = 0x22;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x59;
    *(uint8_t*)0x7fff001fee44 = 0x89;
    *(uint8_t*)0x7fff001fee43 = 0xa9;
    *(uint8_t*)0x7fff001fee42 = 0x93;
    *(uint8_t*)0x7fff001fee41 = 0x1;
    *(uint64_t*)0x7fff001fee40 = v7485;

    // 0x1408b3f68: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v7700;

    // 0x1408b3f7d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7812;

    // 0x1408b3f9b: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7848;

    // 0x1408b3ff3: mov qword ptr [r13 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7961;

    // 0x1408b4071: and eax, 0x7ff
    *(bytes<0>*)<sym> = t401;

    // 0x1408b4076: mov ecx, edi
    *(bytes<0>*)<sym> = t402;

    // 0x1408b4078: mov r15d, edi
    *(bytes<0>*)<sym> = t402;

    // 0x1408b4085: and edi, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x1408b4088: shl edi, 0xb
    *(bytes<0>*)<sym> = t404;

    // 0x1408b4091: and ecx, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x1408b4094: shl ecx, 0xb
    *(bytes<0>*)<sym> = t406;

    // 0x1408b4097: and r15d, 0x7e0000
    *(bytes<0>*)<sym> = t407;

    // 0x1408b40a5: cmp r15, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x1408b40ac: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t409;
    *(uint8_t*)0x7fff001fee96 = t410;
    *(uint8_t*)0x7fff001fee95 = t411;
    *(uint8_t*)0x7fff001fee94 = t412;
    *(uint8_t*)0x7fff001fee93 = t413;
    *(uint8_t*)0x7fff001fee92 = t414;
    *(uint8_t*)0x7fff001fee91 = t415;
    *(uint64_t*)0x7fff001fee90 = v8077;

    // 0x1408b40ee: cmp rcx, rdx
    *(bytes<0>*)<sym> = t416;

    // 0x1408b40f1: adc r8d, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1408b40f7: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b4155: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
    *(uint64_t*)0x7fff001feec8 = v8422;

    // 0x1408b416e: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8455;

    // 0x1408b421a: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x19;
    *(uint8_t*)0x7fff001fef36 = 0x53;
    *(uint8_t*)0x7fff001fef35 = 0xda;
    *(uint8_t*)0x7fff001fef34 = 0x52;
    *(uint8_t*)0x7fff001fef33 = 0x2e;
    *(uint8_t*)0x7fff001fef32 = 0xe5;
    *(uint8_t*)0x7fff001fef31 = 0xb;
    *(uint64_t*)0x7fff001fef30 = v8666;

    // 0x1408b4241: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v8697;

    // 0x1408b4248: and r11d, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x1408b424f: and r9d, 0x1e0000
    *(bytes<0>*)<sym> = t433;

    // 0x1408b426e: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t434;

    // 0x1408b42ed: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v8840;

    // 0x1408b42fd: movzx eax, al
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x1408b4351: movzx edx, dl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1408b4387: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9078;

    // 0x1408b438e: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9070;

    // 0x1408b4419: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v9278;

    // 0x1408b44a1: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0x6d;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0x6d;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v9421;

    // 0x1404521fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x140452202;

    // 0x14045220a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x14045220e;

    // 0x1953da522ee5205b: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = 0xe3;
```
