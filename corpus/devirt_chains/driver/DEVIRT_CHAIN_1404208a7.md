# Devirtualized pseudocode — chain driver_1404208a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404208a7` |
| seed | `0xc8a3c67b4cb30576` |
| insns_emulated | `3777` |
| expected_insns | `1130` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe2e637f980d900d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 6437 |
| stmts after lifting | 2402 |
| constant-only writes before fold | 1306 |
| constant-only writes after fold  | 1306 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 726 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xe2e637f980d8eca0
   rcx = 0xfffffffffffffff8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe2e637f980d900d4
```

## CSE common sub-expressions

```
    t1 = (v5250 ^ v5246)
    t2 = (v5252 * v5246)
    t3 = (v5263 >> 0x3c)
    t4 = (v5272 >> 0x20)
    t5 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
    t6 = (v5290 ^ v5288)
    t7 = (v5294 * v5288)
    t8 = (v5305 >> 0x3c)
    t9 = (v5314 >> 0x20)
   t10 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
   t11 = (v5281 ^ v5259)
   t12 = (v5330 * v5246)
   t13 = (v5323 ^ v5301)
   t14 = (v5341 * v5288)
   t15 = (v5348 ^ v5337)
   t16 = (v5359 ^ v5352)
   t17 = (v5370 ^ v5368)
   t18 = (v5372 * v5368)
   t19 = (v5383 >> 0x3c)
   t20 = (v5392 >> 0x20)
   t21 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t22 = (v5401 ^ v5379)
   t23 = (v5408 * v5368)
   t24 = (v5415 ^ v5337)
   t25 = (v5426 ^ v5419)
   t26 = (v5437 ^ v5435)
   t27 = (v5441 * v5435)
   t28 = (v5452 >> 0x3c)
   t29 = (v5461 >> 0x20)
   t30 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t31 = (v5428 | v5361)
   t32 = (v5470 ^ v5448)
   t33 = (v5484 * v5435)
   t34 = (v5491 ^ v5337)
   t35 = (v5502 ^ v5495)
   t36 = (v5504 | v5477)
   t37 = concat(0x0, ((v5569 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5579)
   t39 = (v5589 ^ v5587)
   t40 = (v5591 * v5587)
   t41 = (v5602 >> 0x3c)
   t42 = (v5611 >> 0x20)
   t43 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t44 = (v5620 ^ v5598)
   t45 = (v5627 * v5587)
   t46 = (v5634 ^ v5337)
   t47 = (v5656 - v5238)
   t48 = (v5658 - v5560)
   t49 = (v5674 + v5666)
   t50 = (v5676 * v5580)
   t51 = (v5560 + v5869)
   t52 = (v5895 + v5238)
   t53 = (v5905 - v5897)
   t54 = (v6121 - v5869)
   t55 = (v6145 + v6137)
   t56 = (v5897 + v2792)
   t57 = (v6171 + v6163)
   t58 = (v6221 & v6217)
   t59 = (v6223 + v6223)
   t60 = (v6219 + v6217)
   t61 = (v6238 - v6230)
   t62 = (v6240 & v6250)
   t63 = (v6242 & v6250)
   t64 = (v6266 >> 0x25)
   t65 = (v6275 >> 0x24)
   t66 = zext<?>(v6284)
   t67 = concat(0x0, (((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6309)
   t69 = zext<?>(v6325)
   t70 = zext<?>(v6334)
   t71 = zext<?>(v6343)
   t72 = (v6344 << 0x25)
   t73 = (v6352 | v6259)
   t74 = (v6370 + v6377)
   t75 = (v6379 - v6359)
   t76 = (v6395 + v6387)
   t77 = (v6405 + v6359)
   t78 = (v6417 - v6409)
   t79 = (v5580 | v5547)
   t80 = (v6453 + v6377)
   t81 = (v6479 - v6409)
   t82 = (v6481 - v6429)
   t83 = (v6489 + v6497)
   t84 = (v6499 * v6433)
   t85 = (v6526 - v6409)
   t86 = (v6537 - v6429)
   t87 = (v6429 + v6533)
   t88 = (v6545 - v6533)
   t89 = (v6409 + v6553)
   t90 = (v6571 - v6553)
   t91 = zext<?>(v6626)
   t92 = zext<?>(v6629)
   t93 = zext<?>(v6637)
   t94 = zext<?>(v6646)
   t95 = zext<?>(v6649)
   t96 = zext<?>(v6660)
   t97 = zext<?>(v6671)
   t98 = (v6681 >> 0x1a)
   t99 = (v6219 >> 0x19)
  t100 = zext<?>(v6697)
  t101 = zext<?>(v6705)
  t102 = zext<?>(v6708)
  t103 = concat(0x0, ((v6725 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6733)
  t105 = zext<?>(v6744)
  t106 = zext<?>(v6766)
  t107 = zext<?>(v6775)
  t108 = zext<?>(v6784)
  t109 = zext<?>(v6793)
  t110 = concat(0x0, ((v6814 == 0) ? 0x1 : 0x0))
  t111 = concat(0x0, (((~(v6827) & ~(v6831)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((~(v6844) & ~(v6848)) == 1) ? 0x1 : 0x0))
  t113 = (v6865 >> 0x34)
  t114 = (v6624 >> 0x33)
  t115 = zext<?>(v6881)
  t116 = zext<?>(v6889)
  t117 = zext<?>(v6900)
  t118 = zext<?>(v6903)
  t119 = zext<?>(v6911)
  t120 = zext<?>(v6914)
  t121 = zext<?>(v6917)
  t122 = zext<?>(v6930)
  t123 = (v6918 << 0x1a)
  t124 = (v6945 | v6850)
  t125 = zext<?>(v6959)
  t126 = zext<?>(v6962)
  t127 = concat(0x0, ((v6979 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v6999 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7003)
  t130 = zext<?>(v7011)
  t131 = zext<?>(v7019)
  t132 = zext<?>(v7028)
  t133 = zext<?>(v7039)
  t134 = concat(0x0, ((v7060 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7064)
  t136 = zext<?>(v7072)
  t137 = zext<?>(v7083)
  t138 = concat(0x0, ((v7104 == 0) ? 0x1 : 0x0))
  t139 = zext<?>(v7110)
  t140 = zext<?>(v7118)
  t141 = zext<?>(v7127)
  t142 = concat(0x0, ((v7148 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v7152)
  t144 = zext<?>(v7160)
  t145 = zext<?>(v7169)
  t146 = concat(0x0, (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7194)
  t148 = concat(extract<63:8>(v7225), (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7240)
  t150 = concat(0x0, ((((~(v6827) & ~(v6831)) == 1) ? 0x1 : 0x0) | (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v7257)
  t152 = zext<?>(v7260)
  t153 = zext<?>(v7265)
  t154 = zext<?>(v7273)
  t155 = zext<?>(v7282)
  t156 = zext<?>(v7291)
  t157 = zext<?>(v7300)
  t158 = (v7301 << 0x34)
  t159 = (v6952 & v7316)
  t160 = (v7318 | v7309)
  t161 = (v7352 | v7345)
  t162 = (v7366 - v7325)
  t163 = (v7376 * v7359)
  t164 = (v7382 - v7325)
  t165 = (v7378 + v7325)
  t166 = (v7384 - v7378)
  t167 = (v7368 - v7378)
  t168 = (v7457 - v7459)
  t169 = (v7469 + v7461)
  t170 = concat(extract<63:8>(v6963), 0x0)
  t171 = concat(extract<63:8>(v7325), ((v5569 == 0) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v7325), (((v5569 == 0) ? 0x1 : 0x0) & 0x56))
  t173 = zext<?>(v7507)
  t174 = (v7517 * v7471)
  t175 = (v7528 + v7530)
  t176 = (v7532 + v7524)
  t177 = (v7607 * v7589)
  t178 = (v7613 + v7609)
  t179 = (v7615 * v3006)
  t180 = (v7640 | v7642)
  t181 = (v7638 + v7642)
  t182 = (v7651 - v7644)
  t183 = (v7653 & v7663)
  t184 = (v7688 >> 0x23)
  t185 = zext<?>(v7699)
  t186 = zext<?>(v7715)
  t187 = (v7655 & v7663)
  t188 = zext<?>(v7739)
  t189 = (v7740 << 0x23)
  t190 = (v7748 | v7724)
  t191 = (v7771 - v7755)
  t192 = (v7801 + v7755)
  t193 = (v7986 * v6433)
  t194 = -(v7994)
  t195 = -(v8046)
  t196 = (v8085 * v7589)
  t197 = (v8091 + v8087)
  t198 = (v8093 * v3034)
  t199 = (v7642 - v7781)
  t200 = (v8124 + v7781)
  t201 = (v7161 << 0x1a)
  t202 = (v8147 + v6679)
  t203 = (v8154 & v8162)
  t204 = (v7261 << 0x34)
  t205 = (v8164 | v8171)
  t206 = (v8178 >> 0x1c)
  t207 = (v8209 - v8202)
  t208 = (v7359 * v8211)
  t209 = (v8223 - v8202)
  t210 = (v8219 + v8202)
  t211 = (v8225 - v8219)
  t212 = (v8211 - v8219)
  t213 = (v8314 + v5638)
  t214 = (v8316 + v8348)
  t215 = (v8356 * v8364)
  t216 = (v8348 - v8366)
  t217 = (v8326 + v8370)
  t218 = (v8366 + v8334)
  t219 = (v8394 + v8386)
  t220 = (v8522 * v8364)
  t221 = (v8512 - v8530)
  t222 = (v8542 + v8534)
  t223 = (v8556 + v8482)
  t224 = (v8600 + v8530)
  t225 = (v8632 + v8624)
  t226 = (v8634 + v6198)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2805)
  t312 = extract<55:48>(v2805)
  t313 = extract<47:40>(v2805)
  t314 = extract<39:32>(v2805)
  t315 = extract<31:24>(v2805)
  t316 = extract<23:16>(v2805)
  t317 = extract<15:8>(v2805)
  t318 = extract<63:56>(v2818)
  t319 = extract<55:48>(v2818)
  t320 = extract<47:40>(v2818)
  t321 = extract<39:32>(v2818)
  t322 = extract<31:24>(v2818)
  t323 = extract<23:16>(v2818)
  t324 = extract<15:8>(v2818)
  t325 = extract<63:56>(v2976)
  t326 = extract<55:48>(v2976)
  t327 = extract<47:40>(v2976)
  t328 = extract<39:32>(v2976)
  t329 = extract<31:24>(v2976)
  t330 = extract<23:16>(v2976)
  t331 = extract<15:8>(v2976)
  t332 = extract<63:56>(v2993)
  t333 = extract<55:48>(v2993)
  t334 = extract<47:40>(v2993)
  t335 = extract<39:32>(v2993)
  t336 = extract<31:24>(v2993)
  t337 = extract<23:16>(v2993)
  t338 = extract<15:8>(v2993)
  t339 = extract<63:56>(v3008)
  t340 = extract<55:48>(v3008)
  t341 = extract<47:40>(v3008)
  t342 = extract<39:32>(v3008)
  t343 = extract<31:24>(v3008)
  t344 = extract<23:16>(v3008)
  t345 = extract<15:8>(v3008)
  t346 = extract<63:56>(v3034)
  t347 = extract<55:48>(v3034)
  t348 = extract<47:40>(v3034)
  t349 = extract<39:32>(v3034)
  t350 = extract<31:24>(v3034)
  t351 = extract<23:16>(v3034)
  t352 = extract<15:8>(v3034)
  t353 = extract<63:56>(v3047)
  t354 = extract<55:48>(v3047)
  t355 = extract<47:40>(v3047)
  t356 = extract<39:32>(v3047)
  t357 = extract<31:24>(v3047)
  t358 = extract<23:16>(v3047)
  t359 = extract<15:8>(v3047)
  t360 = extract<63:56>(v3060)
  t361 = extract<55:48>(v3060)
  t362 = extract<47:40>(v3060)
  t363 = extract<39:32>(v3060)
  t364 = extract<31:24>(v3060)
  t365 = extract<23:16>(v3060)
  t366 = extract<15:8>(v3060)
  t367 = extract<63:56>(v3073)
  t368 = extract<55:48>(v3073)
  t369 = extract<47:40>(v3073)
  t370 = extract<39:32>(v3073)
  t371 = extract<31:24>(v3073)
  t372 = extract<23:16>(v3073)
  t373 = extract<15:8>(v3073)
  t374 = ((v5569 == 0) ? 0x1 : 0x0)
  t375 = (extract<31:0>(v5573) & 0x1)
  t376 = extract<63:56>(v5638)
  t377 = extract<55:48>(v5638)
  t378 = extract<47:40>(v5638)
  t379 = extract<39:32>(v5638)
  t380 = extract<31:24>(v5638)
  t381 = extract<23:16>(v5638)
  t382 = extract<15:8>(v5638)
  t383 = extract<63:56>(v5580)
  t384 = extract<55:48>(v5580)
  t385 = extract<47:40>(v5580)
  t386 = extract<39:32>(v5580)
  t387 = extract<31:24>(v5579)
  t388 = extract<23:16>(v5579)
  t389 = extract<15:8>(v5579)
  t390 = extract<63:56>(v6198)
  t391 = extract<55:48>(v6198)
  t392 = extract<47:40>(v6198)
  t393 = extract<39:32>(v6198)
  t394 = extract<31:24>(v6198)
  t395 = extract<23:16>(v6198)
  t396 = extract<15:8>(v6198)
  t397 = (extract<31:0>(v6277) & 0x629db14)
  t398 = (v6259 - v6252)
  t399 = (extract<31:0>(v6307) | v6284)
  t400 = (v6252 - v6217)
  t401 = (extract<31:0>(v6268) + zext<?>(v6319))
  t402 = (v6325 - v6309)
  t403 = (v6334 + 0x314ed8a)
  t404 = extract<63:56>(v6433)
  t405 = extract<55:48>(v6433)
  t406 = extract<47:40>(v6433)
  t407 = extract<39:32>(v6433)
  t408 = extract<31:24>(v6433)
  t409 = extract<23:16>(v6433)
  t410 = extract<15:8>(v6433)
  t411 = extract<63:56>(v6460)
  t412 = extract<55:48>(v6460)
  t413 = extract<47:40>(v6460)
  t414 = extract<39:32>(v6460)
  t415 = extract<31:24>(v6460)
  t416 = extract<23:16>(v6460)
  t417 = extract<15:8>(v6460)
  t418 = extract<63:56>(v6605)
  t419 = extract<55:48>(v6605)
  t420 = extract<47:40>(v6605)
  t421 = extract<39:32>(v6605)
  t422 = extract<31:24>(v6605)
  t423 = extract<23:16>(v6605)
  t424 = extract<15:8>(v6605)
  t425 = extract<31:0>(v6624)
  t426 = (v6626 & 0x1ad367f)
  t427 = (v6629 + v6629)
  t428 = (v6646 - v6637)
  t429 = (v6649 + 0x3ad367f)
  t430 = (v6660 & 0x3ffffff)
  t431 = (extract<31:0>(v6690) & 0x1c97b9b)
  t432 = extract<31:0>((v6624 + v6658))
  t433 = (v6705 & 0x3ffffff)
  t434 = (v6708 - 0x3ad367f)
  t435 = (extract<31:0>(v6683) + extract<31:0>(v6731))
  t436 = (v6733 - v6697)
  t437 = extract<63:56>(v6745)
  t438 = extract<55:48>(v6745)
  t439 = extract<47:40>(v6745)
  t440 = extract<39:32>(v6745)
  t441 = extract<31:24>(v6744)
  t442 = extract<23:16>(v6744)
  t443 = extract<15:8>(v6744)
  t444 = -(v6637)
  t445 = (v6766 + extract<31:0>(v6624))
  t446 = (v6775 + 0x3ad367e)
  t447 = (v6784 & 0x3ffffff)
  t448 = (v6793 - 0x3ffffff)
  t449 = (v6671 - v6793)
  t450 = (v6671 - v6708)
  t451 = extract<63:56>(v6679)
  t452 = extract<55:48>(v6679)
  t453 = extract<47:40>(v6679)
  t454 = extract<39:32>(v6679)
  t455 = extract<31:24>(v6671)
  t456 = extract<23:16>(v6671)
  t457 = extract<15:8>(v6671)
  t458 = (extract<31:0>(v6874) & 0xea9)
  t459 = (extract<31:0>(v6867) - v6881)
  t460 = extract<31:0>(v6863)
  t461 = (v6900 ^ 0x2e4bdcd)
  t462 = extract<31:0>((v6816 + v6753))
  t463 = extract<31:0>((v6904 + v6912))
  t464 = (v6914 - extract<31:0>(v6833))
  t465 = (v6917 & 0x3ffffff)
  t466 = extract<31:24>(v6930)
  t467 = extract<23:16>(v6930)
  t468 = extract<15:8>(v6930)
  t469 = extract<31:0>((v6898 + v6734))
  t470 = (v6959 & 0x3ffffff)
  t471 = (v6962 - 0x2e4bdcd)
  t472 = (v6733 & 0x3ffffff)
  t473 = (extract<31:0>(v7001) & extract<31:0>(v6731))
  t474 = (v7003 | extract<31:0>(v6985))
  t475 = (v7011 + v6889)
  t476 = (v6911 - extract<31:0>(v6863))
  t477 = (v7028 & 0x3ffffff)
  t478 = (v7039 - 0x11b4233)
  t479 = (extract<31:0>(v7062) & extract<31:0>(v6816))
  t480 = (v7028 + 0x2e4bdcc)
  t481 = (v7072 & 0x3ffffff)
  t482 = (v7083 - 0x3ffffff)
  t483 = (extract<31:0>(v7108) | v7064)
  t484 = (v6697 + extract<31:0>(v6863))
  t485 = -(v7118)
  t486 = (v7127 & 0x3ffffff)
  t487 = (extract<31:0>(v7150) & extract<31:0>(v6863))
  t488 = (v6903 + v6744)
  t489 = (0x3ffffff & v7160)
  t490 = (v7169 - v6962)
  t491 = (extract<31:0>(v7192) | v7152)
  t492 = (v6930 - v7083)
  t493 = extract<63:56>(v7212)
  t494 = extract<55:48>(v7212)
  t495 = extract<47:40>(v7212)
  t496 = extract<39:32>(v7212)
  t497 = extract<31:24>(v7212)
  t498 = extract<23:16>(v7212)
  t499 = extract<15:8>(v7212)
  t500 = extract<63:56>(v7225)
  t501 = extract<55:48>(v7225)
  t502 = extract<47:40>(v7225)
  t503 = extract<39:32>(v7225)
  t504 = extract<31:24>(v7225)
  t505 = extract<23:16>(v7225)
  t506 = extract<15:8>(v7225)
  t507 = (v7019 - v7194)
  t508 = ((((~(v6827) & ~(v6831)) == 1) ? 0x1 : 0x0) | (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v7256)
  t510 = extract<31:0>((0x754 + v7241))
  t511 = (v7260 | 0xf)
  t512 = (v7265 + v7257)
  t513 = (v7240 + v7110)
  t514 = (v7282 - v7273)
  t515 = (v7291 + 0x763)
  t516 = extract<63:56>(v7438)
  t517 = extract<55:48>(v7438)
  t518 = extract<47:40>(v7438)
  t519 = extract<39:32>(v7438)
  t520 = extract<31:24>(v7438)
  t521 = extract<23:16>(v7438)
  t522 = extract<15:8>(v7438)
  t523 = (((v5569 == 0) ? 0x1 : 0x0) & 0x56)
  t524 = zext<?>(v7506)
  t525 = extract<63:56>(v7540)
  t526 = extract<55:48>(v7540)
  t527 = extract<47:40>(v7540)
  t528 = extract<39:32>(v7540)
  t529 = extract<31:24>(v7540)
  t530 = extract<23:16>(v7540)
  t531 = extract<15:8>(v7540)
  t532 = extract<63:56>(v7589)
  t533 = extract<55:48>(v7589)
  t534 = extract<47:40>(v7589)
  t535 = extract<39:32>(v7589)
  t536 = extract<31:24>(v7589)
  t537 = extract<23:16>(v7589)
  t538 = extract<15:8>(v7589)
  t539 = extract<63:56>(v7623)
  t540 = extract<55:48>(v7623)
  t541 = extract<47:40>(v7623)
  t542 = extract<39:32>(v7623)
  t543 = extract<31:24>(v7623)
  t544 = extract<23:16>(v7623)
  t545 = extract<15:8>(v7623)
  t546 = extract<31:0>(v7690)
  t547 = (v7674 - v7667)
  t548 = (extract<31:0>(v7690) + zext<?>(v7709))
  t549 = (v7674 - v7724)
  t550 = (v7715 - (v7699 + zext<?>(v7733)))
  t551 = extract<63:56>(v7805)
  t552 = extract<55:48>(v7805)
  t553 = extract<47:40>(v7805)
  t554 = extract<39:32>(v7805)
  t555 = extract<31:24>(v7805)
  t556 = extract<23:16>(v7805)
  t557 = extract<15:8>(v7805)
  t558 = extract<63:56>(v8066)
  t559 = extract<55:48>(v8066)
  t560 = extract<47:40>(v8066)
  t561 = extract<39:32>(v8066)
  t562 = extract<31:24>(v8066)
  t563 = extract<23:16>(v8066)
  t564 = extract<15:8>(v8066)
  t565 = extract<63:56>(v8101)
  t566 = extract<55:48>(v8101)
  t567 = extract<47:40>(v8101)
  t568 = extract<39:32>(v8101)
  t569 = extract<31:24>(v8101)
  t570 = extract<23:16>(v8101)
  t571 = extract<15:8>(v8101)
  t572 = extract<63:56>(v8128)
  t573 = extract<55:48>(v8128)
  t574 = extract<47:40>(v8128)
  t575 = extract<39:32>(v8128)
  t576 = extract<31:24>(v8128)
  t577 = extract<23:16>(v8128)
  t578 = extract<15:8>(v8128)
  t579 = extract<63:56>(v8275)
  t580 = extract<55:48>(v8275)
  t581 = extract<47:40>(v8275)
  t582 = extract<39:32>(v8275)
  t583 = extract<31:24>(v8275)
  t584 = extract<23:16>(v8275)
  t585 = extract<15:8>(v8275)
  t586 = extract<63:56>(v8408)
  t587 = extract<55:48>(v8408)
  t588 = extract<47:40>(v8408)
  t589 = extract<39:32>(v8408)
  t590 = extract<31:24>(v8408)
  t591 = extract<23:16>(v8408)
  t592 = extract<15:8>(v8408)
  t593 = extract<7:0>(v8708)
  t594 = (0x2 * extract<7:0>(v8708))
  t595 = (0x3 * extract<7:0>(v8708))
  t596 = (0x4 * extract<7:0>(v8708))
  t597 = (0x5 * extract<7:0>(v8708))
  t598 = (0x6 * extract<7:0>(v8708))
  t599 = (0x7 * extract<7:0>(v8708))
  t600 = (0x8 * extract<7:0>(v8708))
  t601 = (0x9 * extract<7:0>(v8708))
  t602 = (0xa * extract<7:0>(v8708))
  t603 = (0xb * extract<7:0>(v8708))
  t604 = (0xc * extract<7:0>(v8708))
  t605 = (0xd * extract<7:0>(v8708))
  t606 = (0xe * extract<7:0>(v8708))
  t607 = (0xf * extract<7:0>(v8708))
  t608 = (0x10 * extract<7:0>(v8708))
  t609 = (0x11 * extract<7:0>(v8708))
  t610 = (0x12 * extract<7:0>(v8708))
  t611 = (0x13 * extract<7:0>(v8708))
  t612 = (0x14 * extract<7:0>(v8708))
  t613 = (0x15 * extract<7:0>(v8708))
  t614 = (0x16 * extract<7:0>(v8708))
  t615 = (0x17 * extract<7:0>(v8708))
  t616 = (0x18 * extract<7:0>(v8708))
  t617 = (0x19 * extract<7:0>(v8708))
  t618 = (0x1a * extract<7:0>(v8708))
  t619 = (0x1b * extract<7:0>(v8708))
  t620 = (0x1c * extract<7:0>(v8708))
  t621 = (0x1d * extract<7:0>(v8708))
  t622 = (0x1e * extract<7:0>(v8708))
  t623 = (0x1f * extract<7:0>(v8708))
  t624 = (0x20 * extract<7:0>(v8708))
  t625 = (0x21 * extract<7:0>(v8708))
  t626 = (0x22 * extract<7:0>(v8708))
  t627 = (0x23 * extract<7:0>(v8708))
  t628 = (0x24 * extract<7:0>(v8708))
  t629 = (0x25 * extract<7:0>(v8708))
  t630 = (0x26 * extract<7:0>(v8708))
  t631 = (0x27 * extract<7:0>(v8708))
  t632 = (0x28 * extract<7:0>(v8708))
  t633 = (0x29 * extract<7:0>(v8708))
  t634 = (0x2a * extract<7:0>(v8708))
  t635 = (0x2b * extract<7:0>(v8708))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d8a4e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aebb4a: mov rbp, rsp
    rbp = v2770;

    // 0x140aebb54: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140aebb5f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140aebb6b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140aebb77: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140aebb86: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140aebbb1: mov r8, rcx
    r8 = v2877;

    // 0x140aebbbb: mov rcx, rdx
    rcx = v2831;

    // 0x140aebc18: mov r10, rcx
    r10 = v2966;

    // 0x140aebc1b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140aebc2b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140aebc37: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140aebc3f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140aebc4e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140aebc5a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140aebc69: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aebc78: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140aebc87: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aebc96: mov rcx, rsi
    rcx = v2881;

    // 0x140aebcaf: mov rcx, rdi
    rcx = v2844;

    // 0x140aebd52: mov r10, rcx
    r10 = v3307;

    // 0x140aebd55: mov r15, rcx
    r15 = v3307;

    // 0x140aebd58: xor r10, r9
    r10 = v3309;

    // 0x140aebd5f: mov rcx, r10
    rcx = v3322;

    // 0x140aebd66: mov r8, r10
    r8 = v3322;

    // 0x140aebd7d: mov rax, r15
    rax = v3313;

    // 0x140aebd80: xor rax, r10
    rax = v3358;

    // 0x140aebd87: mov rcx, rax
    rcx = v3369;

    // 0x140aebd8e: mov r11, rax
    r11 = v3369;

    // 0x140aebda6: mov rax, r11
    rax = v3409;

    // 0x140aebdcc: mov r10, r15
    r10 = v3313;

    // 0x140aebdd6: xor r10, r8
    r10 = v3451;

    // 0x140aebddd: mov rcx, r10
    rcx = v3473;

    // 0x140aebde4: mov r11, r10
    r11 = v3473;

    // 0x140aebe22: or rcx, r9
    rcx = v3431;

    // 0x140aebe33: mov r8, r15
    r8 = v3313;

    // 0x140aebe36: xor r8, rdi
    r8 = v3585;

    // 0x140aebe3d: mov rcx, r8
    rcx = v3596;

    // 0x140aebe44: mov r9, r8
    r9 = v3596;

    // 0x140aebe7c: mov rax, rcx
    rax = v3677;

    // 0x140aebe93: imul rdx, rax
    rdx = v3299;

    // 0x140aebe9a: mov r8, qword ptr [rbp - 0x18]
    r8 = v3238;

    // 0x140aebe9e: imul rcx, r8
    rcx = v3719;

    // 0x140aebeac: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2844;

    // 0x140aebec9: mov rdi, rdx
    rdi = v3766;

    // 0x140aebf01: imul rsi, rdi
    rsi = v3802;

    // 0x140aebf23: add r14, rdx
    r14 = v3865;

    // 0x140aebf54: mov rdx, rcx
    rdx = v3924;

    // 0x140aebf5c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3021;

    // 0x140aebf60: mov r10, rsi
    r10 = v3936;

    // 0x140aebf74: mov rcx, r13
    rcx = v3961;

    // 0x140aebf82: mov r15, rbx
    r15 = v3974;

    // 0x140aebf94: add r15, rax
    r15 = v3987;

    // 0x140aebf97: mov r9, r15
    r9 = v4002;

    // 0x140aebf9a: add r15, rcx
    r15 = v3967;

    // 0x140aebf9d: imul rdx, r8
    rdx = v3932;

    // 0x140aebfb6: mov r9, r15
    r9 = v4012;

    // 0x140aec068: mov rax, qword ptr [rbp - 0x50]
    rax = v3021;

    // 0x140aec081: mov rax, qword ptr [rbp - 0x70]
    rax = v4037;

    // 0x140aec0bc: mov r8, qword ptr [rbp - 0x40]
    r8 = v3152;

    // 0x140aec0cc: mov r8, qword ptr [rbp - 0x38]
    r8 = v3167;

    // 0x140aec0fd: mov r8, qword ptr [rbp - 0x80]
    r8 = v4020;

    // 0x140aec105: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2831;

    // 0x140aec129: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2844;

    // 0x140aec133: mov r12, qword ptr [rbp - 0x58]
    r12 = v3766;

    // 0x140aec137: imul rcx, r12
    rcx = v4583;

    // 0x140aec166: add rcx, rax
    rcx = v4660;

    // 0x140aec173: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3877;

    // 0x140aec185: mov r8, qword ptr [rbp - 0x50]
    r8 = v3021;

    // 0x140aec189: mov rax, r8
    rax = v4697;

    // 0x140aec18c: xor rax, rdx
    rax = v4695;

    // 0x140aec193: mov rcx, rax
    rcx = v4708;

    // 0x140aec19a: mov rsi, rax
    rsi = v4708;

    // 0x140aec1a7: mov r9, rsi
    r9 = v4737;

    // 0x140aec1b4: mov rdi, r8
    rdi = v4697;

    // 0x140aec1b7: xor rdi, rsi
    rdi = v4746;

    // 0x140aec1be: mov rcx, rdi
    rcx = v4757;

    // 0x140aec1c5: mov rax, rdi
    rax = v4757;

    // 0x140aec1e4: mov rsi, r8
    rsi = v4697;

    // 0x140aec1e7: mov r10, r8
    r10 = v4697;

    // 0x140aec1ea: xor rsi, rdx
    rsi = v4801;

    // 0x140aec1f1: mov rcx, rsi
    rcx = v4814;

    // 0x140aec1f8: mov r8, rsi
    r8 = v4814;

    // 0x140aec223: mov rsi, r10
    rsi = v4805;

    // 0x140aec226: xor rsi, rdx
    rsi = v4870;

    // 0x140aec22d: mov rcx, rsi
    rcx = v4881;

    // 0x140aec234: mov r8, rsi
    r8 = v4881;

    // 0x140aec27c: mov r8, r10
    r8 = v4805;

    // 0x140aec27f: xor r8, rdi
    r8 = v4981;

    // 0x140aec286: mov rcx, r8
    rcx = v4992;

    // 0x140aec28d: mov r9, r8
    r9 = v4992;

    // 0x140aec2b8: mov r8, rax
    r8 = v5053;

    // 0x140aec2c9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3313;

    // 0x140aec2d0: xor rsi, rax
    rsi = v5073;

    // 0x140aec2d7: mov rcx, rsi
    rcx = v5084;

    // 0x140aec2de: mov r10, rsi
    r10 = v5084;

    // 0x140aec2ea: mov r13, rbx
    r13 = v4593;

    // 0x140aec2ed: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3238;

    // 0x140aec2f3: mov r9, rcx
    r9 = v5119;

    // 0x140aec2fa: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3677;

    // 0x140aec321: sub rcx, rdx
    rcx = v5192;

    // 0x140aec324: imul rcx, r9
    rcx = v5194;

    // 0x140aec328: add rcx, rdx
    rcx = v5202;

    // 0x140aec32b: mov rdx, r10
    rdx = v5170;

    // 0x140aec33e: imul r15, rdi
    r15 = v5226;

    // 0x140aec34f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2976;

    // 0x140aec356: mov rdi, r10
    rdi = v5248;

    // 0x140aec359: xor rdi, rdx
    rdi = t1;

    // 0x140aec35c: imul rdi, rdx
    rdi = t2;

    // 0x140aec360: mov rcx, rdi
    rcx = v5259;

    // 0x140aec363: shr rcx, 0x3c
    rcx = t3;

    // 0x140aec367: mov rsi, rdi
    rsi = v5259;

    // 0x140aec36a: shr rsi, 0x20
    rsi = t4;

    // 0x140aec36e: shr rsi, cl
    rsi = t5;

    // 0x140aec37b: mov r9, r10
    r9 = v5248;

    // 0x140aec37e: mov rax, r10
    rax = v5248;

    // 0x140aec381: xor r9, r8
    r9 = t6;

    // 0x140aec384: imul r9, r8
    r9 = t7;

    // 0x140aec388: mov rcx, r9
    rcx = v5301;

    // 0x140aec38b: shr rcx, 0x3c
    rcx = t8;

    // 0x140aec38f: mov r10, r9
    r10 = v5301;

    // 0x140aec392: shr r10, 0x20
    r10 = t9;

    // 0x140aec396: shr r10, cl
    r10 = t10;

    // 0x140aec399: xor rsi, rdi
    rsi = t11;

    // 0x140aec39c: imul rsi, rdx
    rsi = t12;

    // 0x140aec3a0: xor r10, r9
    r10 = t13;

    // 0x140aec3a3: imul r10, r8
    r10 = t14;

    // 0x140aec3a7: xor r10, rsi
    r10 = t15;

    // 0x140aec3b4: xor rdx, r10
    rdx = t16;

    // 0x140aec3c1: mov r8, rax
    r8 = v5292;

    // 0x140aec3c4: xor r8, rdi
    r8 = t17;

    // 0x140aec3c7: imul r8, rdi
    r8 = t18;

    // 0x140aec3cb: mov rcx, r8
    rcx = v5379;

    // 0x140aec3ce: shr rcx, 0x3c
    rcx = t19;

    // 0x140aec3d2: mov r9, r8
    r9 = v5379;

    // 0x140aec3d5: shr r9, 0x20
    r9 = t20;

    // 0x140aec3d9: shr r9, cl
    r9 = t21;

    // 0x140aec3dc: xor r9, r8
    r9 = t22;

    // 0x140aec3df: imul r9, rdi
    r9 = t23;

    // 0x140aec3e3: xor r9, rsi
    r9 = t24;

    // 0x140aec3f0: xor rdi, r9
    rdi = t25;

    // 0x140aec3fd: mov r9, rax
    r9 = v5292;

    // 0x140aec400: mov r14, rax
    r14 = v5292;

    // 0x140aec403: xor r9, r8
    r9 = t26;

    // 0x140aec406: imul r9, r8
    r9 = t27;

    // 0x140aec40a: mov rcx, r9
    rcx = v5448;

    // 0x140aec40d: shr rcx, 0x3c
    rcx = t28;

    // 0x140aec411: mov r10, r9
    r10 = v5448;

    // 0x140aec414: shr r10, 0x20
    r10 = t29;

    // 0x140aec418: shr r10, cl
    r10 = t30;

    // 0x140aec41b: or rdi, rdx
    rdi = t31;

    // 0x140aec41e: xor r10, r9
    r10 = t32;

    // 0x140aec421: imul r10, r8
    r10 = t33;

    // 0x140aec425: xor r10, rsi
    r10 = t34;

    // 0x140aec432: xor rcx, r10
    rcx = t35;

    // 0x140aec435: mov rdx, r13
    rdx = v5115;

    // 0x140aec43f: mov r8, r12
    r8 = v4610;

    // 0x140aec45b: imul rdx, rax
    rdx = v5539;

    // 0x140aec45f: or rcx, rdi
    rcx = t36;

    // 0x140aec468: sete r12b
    r12 = t37;

    // 0x140aec470: and r12d, r8d
    r12 = t38;

    // 0x140aec47d: mov r8, r14
    r8 = v5439;

    // 0x140aec480: xor r8, rdi
    r8 = t39;

    // 0x140aec483: imul r8, rdi
    r8 = t40;

    // 0x140aec487: mov rcx, r8
    rcx = v5598;

    // 0x140aec48a: shr rcx, 0x3c
    rcx = t41;

    // 0x140aec48e: mov r9, r8
    r9 = v5598;

    // 0x140aec491: shr r9, 0x20
    r9 = t42;

    // 0x140aec495: shr r9, cl
    r9 = t43;

    // 0x140aec498: xor r9, r8
    r9 = t44;

    // 0x140aec49b: imul r9, rdi
    r9 = t45;

    // 0x140aec49f: xor r9, rsi
    r9 = t46;

    // 0x140aec4a6: mov rcx, r9
    rcx = v5638;

    // 0x140aec4a9: sub rcx, r15
    rcx = t47;

    // 0x140aec4ac: sub rcx, rdx
    rcx = t48;

    // 0x140aec4b9: add r9, rcx
    r9 = t49;

    // 0x140aec4c6: mov rax, r11
    rax = v4490;

    // 0x140aec4c9: mov rsi, r11
    rsi = v4490;

    // 0x140aec4d3: mov rcx, rsi
    rcx = v5697;

    // 0x140aec4da: mov rdi, rsi
    rdi = v5697;

    // 0x140aec4f8: mov rcx, r11
    rcx = v5742;

    // 0x140aec4ff: mov rsi, r11
    rsi = v5742;

    // 0x140aec521: mov r10, rax
    r10 = v5686;

    // 0x140aec52b: mov rcx, r10
    rcx = v5804;

    // 0x140aec532: mov r11, r10
    r11 = v5804;

    // 0x140aec560: imul r9, r12
    r9 = t50;

    // 0x140aec56e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2879;

    // 0x140aec575: lea rdi, [rdx + r9]
    rdi = t51;

    // 0x140aec579: add rdi, r15
    rdi = t52;

    // 0x140aec586: sub r8, rdi
    r8 = t53;

    // 0x140aec5a8: mov r11, rax
    r11 = v5686;

    // 0x140aec5b9: mov rcx, r11
    rcx = v5970;

    // 0x140aec5c0: mov r14, r11
    r14 = v5970;

    // 0x140aec5f1: mov rbx, r10
    rbx = v6033;

    // 0x140aec5fe: mov r11, rax
    r11 = v5686;

    // 0x140aec608: mov rcx, r11
    rcx = v6053;

    // 0x140aec60f: mov rax, r11
    rax = v6053;

    // 0x140aec62a: mov rcx, rax
    rcx = v6093;

    // 0x140aec633: sub rcx, r9
    rcx = t54;

    // 0x140aec636: sub rcx, r8
    rcx = v6129;

    // 0x140aec643: add rax, rcx
    rax = t55;

    // 0x140aec646: add rdi, qword ptr [rbp - 0xb8]
    rdi = t56;

    // 0x140aec64d: add rdi, r8
    rdi = v6155;

    // 0x140aec65a: add rcx, rdi
    rcx = t57;

    // 0x140aec661: mov r10, rbx
    r10 = v6040;

    // 0x140aec66b: add rcx, rax
    rcx = v6173;

    // 0x140aec67c: mov r9, qword ptr [rbp - 0x60]
    r9 = v2993;

    // 0x140aec680: mov rcx, r9
    rcx = v6219;

    // 0x140aec683: and rcx, rdx
    rcx = t58;

    // 0x140aec686: add rcx, rcx
    rcx = t59;

    // 0x140aec689: lea rax, [r9 + rdx]
    rax = t60;

    // 0x140aec68d: mov rsi, rax
    rsi = v6238;

    // 0x140aec690: sub rax, rcx
    rax = t61;

    // 0x140aec69d: and rsi, rcx
    rsi = t62;

    // 0x140aec6a0: and rax, rcx
    rax = t63;

    // 0x140aec6a3: mov rcx, r9
    rcx = v6219;

    // 0x140aec6a6: shr rcx, 0x25
    rcx = t64;

    // 0x140aec6aa: mov rdi, r9
    rdi = v6219;

    // 0x140aec6ad: shr rdi, 0x24
    rdi = t65;

    // 0x140aec6b1: and edi, 0x629db14
    rdi = t66;

    // 0x140aec6bc: seta bl
    rbx = t67;

    // 0x140aec6bf: or ebx, edi
    rbx = t68;

    // 0x140aec6c4: adc ecx, 0
    rcx = t69;

    // 0x140aec6c7: sub ecx, ebx
    rcx = t70;

    // 0x140aec6c9: add ecx, 0x314ed8a
    rcx = t71;

    // 0x140aec6cf: shl rcx, 0x25
    rcx = t72;

    // 0x140aec6d3: or rcx, rax
    rcx = t73;

    // 0x140aec6e0: mov r15, qword ptr [rbp - 0x48]
    r15 = v2844;

    // 0x140aec6e7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3034;

    // 0x140aec6ee: add rdx, rsi
    rdx = t74;

    // 0x140aec6f1: sub rdx, rcx
    rdx = t75;

    // 0x140aec6fe: add rax, rdx
    rax = t76;

    // 0x140aec701: imul rax, qword ptr [rbp - 0x38]
    rax = v6397;

    // 0x140aec706: add rax, rcx
    rax = t77;

    // 0x140aec709: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x140aec710: sub r8, rax
    r8 = t78;

    // 0x140aec713: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5141;

    // 0x140aec717: imul rdx, r8
    rdx = v6419;

    // 0x140aec71b: or r12, qword ptr [rbp - 0x18]
    r12 = t79;

    // 0x140aec730: add rcx, rsi
    rcx = t80;

    // 0x140aec73a: mov rsi, rcx
    rsi = v6460;

    // 0x140aec73d: sub rsi, rax
    rsi = t81;

    // 0x140aec740: sub rsi, rdx
    rsi = t82;

    // 0x140aec74d: add rsi, rcx
    rsi = t83;

    // 0x140aec759: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4473;

    // 0x140aec760: imul rsi, r12
    rsi = t84;

    // 0x140aec764: sub rdi, rax
    rdi = t85;

    // 0x140aec767: sub rdi, rdx
    rdi = t86;

    // 0x140aec76a: lea rcx, [rdx + rsi]
    rcx = t87;

    // 0x140aec76e: sub rdi, rsi
    rdi = t88;

    // 0x140aec771: add rax, rcx
    rax = t89;

    // 0x140aec774: mov rdx, r8
    rdx = v6419;

    // 0x140aec777: sub rdx, rcx
    rdx = t90;

    // 0x140aec77e: add rax, rdi
    rax = v6563;

    // 0x140aec781: sub rdx, rdi
    rdx = v6573;

    // 0x140aec788: add rdx, rax
    rdx = v6585;

    // 0x140aec792: mov rsi, r9
    rsi = v6219;

    // 0x140aec795: mov eax, esi
    rax = t91;

    // 0x140aec797: and eax, 0x1ad367f
    rax = t92;

    // 0x140aec79c: add eax, eax
    rax = t93;

    // 0x140aec79e: mov ecx, esi
    rcx = t94;

    // 0x140aec7a0: sub ecx, eax
    rcx = t95;

    // 0x140aec7a7: add ecx, edx
    rcx = t96;

    // 0x140aec7ae: and ecx, edi
    rcx = t97;

    // 0x140aec7b0: mov r10, rcx
    r10 = v6672;

    // 0x140aec7b3: mov r13, r9
    r13 = v6219;

    // 0x140aec7b6: shr r13, 0x1a
    r13 = t98;

    // 0x140aec7ba: shr r9, 0x19
    r9 = t99;

    // 0x140aec7be: and r9d, 0x1c97b9b
    r9 = t100;

    // 0x140aec7c5: lea ecx, [rsi + rdx]
    rcx = t101;

    // 0x140aec7c8: and ecx, edi
    rcx = t102;

    // 0x140aec7cf: setb r12b
    r12 = t103;

    // 0x140aec7d3: add r13d, r12d
    r13 = t104;

    // 0x140aec7d6: mov edx, r13d
    rdx = t104;

    // 0x140aec7d9: sub edx, r9d
    rdx = t105;

    // 0x140aec7dc: mov r8, rdx
    r8 = v6745;

    // 0x140aec7e6: neg eax
    rax = t106;

    // 0x140aec7e8: add eax, esi
    rax = t107;

    // 0x140aec7ea: add eax, 0x3ad367e
    rax = t108;

    // 0x140aec7ef: and eax, edi
    rax = t109;

    // 0x140aec7f6: setne r15b
    r15 = t110;

    // 0x140aec800: seta r11b
    r11 = t111;

    // 0x140aec80a: mov rdx, r10
    rdx = v6679;

    // 0x140aec814: seta r14b
    r14 = t112;

    // 0x140aec818: mov rdi, rsi
    rdi = v6624;

    // 0x140aec81b: shr rdi, 0x34
    rdi = t113;

    // 0x140aec81f: shr rsi, 0x33
    rsi = t114;

    // 0x140aec823: and esi, 0xea9
    rsi = t115;

    // 0x140aec829: sub edi, esi
    rdi = t116;

    // 0x140aec830: mov r10d, r14d
    r10 = t117;

    // 0x140aec833: xor r10d, eax
    r10 = t118;

    // 0x140aec836: lea ecx, [r15 + r8]
    rcx = t119;

    // 0x140aec83a: lea esi, [r10 + rcx]
    rsi = t120;

    // 0x140aec83e: sub esi, r11d
    rsi = t121;

    // 0x140aec841: mov ebx, esi
    rbx = t121;

    // 0x140aec849: and ebx, r8d
    rbx = t122;

    // 0x140aec84f: shl rsi, 0x1a
    rsi = t123;

    // 0x140aec853: or rsi, rdx
    rsi = t124;

    // 0x140aec856: lea ebx, [rax + r13]
    rbx = t125;

    // 0x140aec85a: and ebx, r8d
    rbx = t126;

    // 0x140aec861: setb dl
    rdx = t127;

    // 0x140aec86d: sete al
    rax = t128;

    // 0x140aec870: and eax, r12d
    rax = t129;

    // 0x140aec873: or eax, edx
    rax = t130;

    // 0x140aec875: add eax, edi
    rax = t131;

    // 0x140aec877: sub ecx, r14d
    rcx = t132;

    // 0x140aec87a: mov edx, ecx
    rdx = t132;

    // 0x140aec87c: and edx, r8d
    rdx = t133;

    // 0x140aec887: sete dil
    rdi = t134;

    // 0x140aec88b: and edi, r15d
    rdi = t135;

    // 0x140aec88e: add ecx, 0x2e4bdcc
    rcx = t136;

    // 0x140aec899: and ecx, edx
    rcx = t137;

    // 0x140aec8a6: setne r8b
    r8 = t138;

    // 0x140aec8aa: or r8d, edi
    r8 = t139;

    // 0x140aec8ad: add r9d, r14d
    r9 = t140;

    // 0x140aec8b0: neg r9d
    r9 = t141;

    // 0x140aec8bc: sete dl
    rdx = t142;

    // 0x140aec8bf: and edx, r14d
    rdx = t143;

    // 0x140aec8c2: add r10d, dword ptr [rbp - 0xc8]
    r10 = t144;

    // 0x140aec8c9: and r15d, r10d
    r15 = t145;

    // 0x140aec8d1: seta dil
    rdi = t146;

    // 0x140aec8d5: or edi, edx
    rdi = t147;

    // 0x140aec8da: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140aec8e1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6198;

    // 0x140aec8e9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6605;

    // 0x140aec8f5: seta cl
    rcx = t148;

    // 0x140aec8f8: sub eax, edi
    rax = t149;

    // 0x140aec8fa: or r11b, cl
    r11 = t150;

    // 0x140aec8fd: movzx ecx, r11b
    rcx = t151;

    // 0x140aec901: lea r13d, [rax + 0x754]
    r13 = t152;

    // 0x140aec908: mov edx, r13d
    rdx = t152;

    // 0x140aec90b: or edx, 0xf
    rdx = t153;

    // 0x140aec90e: add edx, ecx
    rdx = t154;

    // 0x140aec910: add eax, r8d
    rax = t155;

    // 0x140aec913: sub eax, edx
    rax = t156;

    // 0x140aec915: add eax, 0x763
    rax = t157;

    // 0x140aec91a: shl rax, 0x34
    rax = t158;

    // 0x140aec928: and rsi, rcx
    rsi = t159;

    // 0x140aec92b: or rsi, rax
    rsi = t160;

    // 0x140aec939: mov r9, qword ptr [rbp - 0x118]
    r9 = v3208;

    // 0x140aec940: or r9, qword ptr [rbp - 0x30]
    r9 = v6433;

    // 0x140aec944: or r8, qword ptr [rbp - 0x20]
    r8 = v5141;

    // 0x140aec948: or r8, r9
    r8 = t161;

    // 0x140aec94b: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2818;

    // 0x140aec952: sub rdi, rsi
    rdi = t162;

    // 0x140aec955: mov rcx, rdi
    rcx = v7368;

    // 0x140aec958: imul rcx, r8
    rcx = t163;

    // 0x140aec95c: mov r11, qword ptr [rbp - 0x128]
    r11 = v3060;

    // 0x140aec963: sub r11, rsi
    r11 = t164;

    // 0x140aec966: lea rdx, [rcx + rsi]
    rdx = t165;

    // 0x140aec96a: sub r11, rcx
    r11 = t166;

    // 0x140aec96d: sub rdi, rcx
    rdi = t167;

    // 0x140aec970: mov r15, qword ptr [rbp - 0x28]
    r15 = v5915;

    // 0x140aec978: add rdx, r11
    rdx = v7392;

    // 0x140aec97b: sub rdi, r11
    rdi = v7402;

    // 0x140aec97e: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6040;

    // 0x140aec989: add rdi, rdx
    rdi = v7416;

    // 0x140aec991: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2976;

    // 0x140aec998: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6460;

    // 0x140aec99f: sub rdx, rdi
    rdx = t168;

    // 0x140aec9ac: add rcx, rdx
    rcx = t169;

    // 0x140aec9b1: mov bl, byte ptr [rbp - 3]
    rbx = t170;

    // 0x140aec9b6: mov sil, byte ptr [rbp - 2]
    rsi = t171;

    // 0x140aec9ba: or sil, bl
    rsi = t171;

    // 0x140aec9bd: and sil, dl
    rsi = t172;

    // 0x140aec9c0: movzx edx, sil
    rdx = t173;

    // 0x140aec9c4: or rdx, r15
    rdx = v7508;

    // 0x140aec9c7: or rdx, r14
    rdx = v7510;

    // 0x140aec9ca: imul rdx, rcx
    rdx = t174;

    // 0x140aec9ce: mov rcx, rdi
    rcx = v7459;

    // 0x140aec9db: add rcx, rdi
    rcx = t175;

    // 0x140aec9de: add rcx, rdx
    rcx = t176;

    // 0x140aec9e6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3660;

    // 0x140aec9ed: or rdx, r15
    rdx = v7410;

    // 0x140aec9f0: or rdx, qword ptr [rbp - 0x110]
    rdx = v3556;

    // 0x140aec9f7: or rdx, qword ptr [rbp - 0x120]
    rdx = v3438;

    // 0x140aec9fe: or rdx, r9
    rdx = v7345;

    // 0x140aeca01: or rdx, r14
    rdx = v7582;

    // 0x140aeca15: imul rcx, rdx
    rcx = t177;

    // 0x140aeca23: add rdx, rcx
    rdx = t178;

    // 0x140aeca26: imul rdx, qword ptr [rbp - 0x108]
    rdx = t179;

    // 0x140aeca36: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4473;

    // 0x140aeca3a: mov rcx, rdi
    rcx = v7638;

    // 0x140aeca3d: mov r15, qword ptr [rbp - 0x138]
    r15 = v3047;

    // 0x140aeca44: or rcx, r15
    rcx = t180;

    // 0x140aeca47: lea rdx, [rdi + r15]
    rdx = t181;

    // 0x140aeca4b: mov rsi, rdx
    rsi = v7651;

    // 0x140aeca4e: sub rdx, rcx
    rdx = t182;

    // 0x140aeca5b: mov r11, rdi
    r11 = v7638;

    // 0x140aeca61: and rsi, rcx
    rsi = t183;

    // 0x140aeca68: mov r9, r15
    r9 = v7642;

    // 0x140aeca6b: shr r9, 0x23
    r9 = t184;

    // 0x140aeca71: or ebx, r9d
    rbx = t185;

    // 0x140aeca77: adc edi, r9d
    rdi = t186;

    // 0x140aeca7a: and rdx, rcx
    rdx = t187;

    // 0x140aeca80: sbb edi, ebx
    rdi = t188;

    // 0x140aeca82: shl rdi, 0x23
    rdi = t189;

    // 0x140aeca86: or rdi, rdx
    rdi = t190;

    // 0x140aeca8e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3008;

    // 0x140aeca95: sub rdx, rdi
    rdx = t191;

    // 0x140aeca98: mov r11, rdi
    r11 = v7755;

    // 0x140aecaa1: or rax, r14
    rax = v7785;

    // 0x140aecaa4: mov rcx, rdx
    rcx = v7773;

    // 0x140aecaa7: imul rcx, rax
    rcx = v7799;

    // 0x140aecaab: add rcx, rdi
    rcx = t192;

    // 0x140aecac0: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3313;

    // 0x140aecac7: mov rsi, rbx
    rsi = v7826;

    // 0x140aecaca: xor rsi, rdx
    rsi = v7824;

    // 0x140aecad1: mov rcx, rsi
    rcx = v7837;

    // 0x140aecad8: mov rdi, rsi
    rdi = v7837;

    // 0x140aecaef: xor rbx, rsi
    rbx = v7873;

    // 0x140aecaf6: mov rcx, rbx
    rcx = v7882;

    // 0x140aecafd: mov r9, rbx
    r9 = v7882;

    // 0x140aecb30: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3021;

    // 0x140aecb34: sub rdx, rsi
    rdx = v7944;

    // 0x140aecb44: mov r9, qword ptr [rbp - 0x20]
    r9 = v5141;

    // 0x140aecb4c: mov rdx, rsi
    rdx = v7948;

    // 0x140aecb4f: add rdx, rcx
    rdx = v7970;

    // 0x140aecb52: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4541;

    // 0x140aecb56: sub rdi, rdx
    rdi = v7984;

    // 0x140aecb59: imul rdi, qword ptr [rbp - 0x30]
    rdi = t193;

    // 0x140aecb5e: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3088;

    // 0x140aecb65: sub rsi, rdx
    rsi = v7998;

    // 0x140aecb68: add rdx, rdi
    rdx = v7994;

    // 0x140aecb6b: sub rsi, rdi
    rsi = t194;

    // 0x140aecb6e: add rdi, rcx
    rdi = v7994;

    // 0x140aecb71: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5915;

    // 0x140aecb79: add rdx, rsi
    rdx = v8008;

    // 0x140aecb7c: add rdi, rsi
    rdi = v8024;

    // 0x140aecb7f: neg rdi
    rdi = t195;

    // 0x140aecb86: add rdi, rdx
    rdi = v8038;

    // 0x140aecb9b: imul rcx, qword ptr [rbp - 0x90]
    rcx = t196;

    // 0x140aecbad: add rdx, rcx
    rdx = t197;

    // 0x140aecbb0: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t198;

    // 0x140aecbc0: sub r15, r11
    r15 = t199;

    // 0x140aecbc3: imul r15, rax
    r15 = v8116;

    // 0x140aecbc7: add r15, r11
    r15 = t200;

    // 0x140aecbd2: shl r10, 0x1a
    r10 = t201;

    // 0x140aecbd6: add r10, qword ptr [rbp - 0xe0]
    r10 = t202;

    // 0x140aecbe7: and r10, rax
    r10 = t203;

    // 0x140aecbea: shl r13, 0x34
    r13 = t204;

    // 0x140aecbee: or r10, r13
    r10 = t205;

    // 0x140aecbf1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2844;

    // 0x140aecbfb: shr r10, cl
    r10 = t206;

    // 0x140aecbfe: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3073;

    // 0x140aecc05: sub rcx, r10
    rcx = t207;

    // 0x140aecc08: imul r8, rcx
    r8 = t208;

    // 0x140aecc0c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5686;

    // 0x140aecc13: sub rdx, r10
    rdx = t209;

    // 0x140aecc16: lea rax, [r8 + r10]
    rax = t210;

    // 0x140aecc1a: sub rdx, r8
    rdx = t211;

    // 0x140aecc1d: sub rcx, r8
    rcx = t212;

    // 0x140aecc24: add rax, rdx
    rax = v8233;

    // 0x140aecc27: sub rcx, rdx
    rcx = v8243;

    // 0x140aecc2e: add rcx, rax
    rcx = v8255;

    // 0x140aecc43: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x140aecc5b: add rcx, qword ptr [rbp - 0x58]
    rcx = t213;

    // 0x140aecc70: imul rax, r9
    rax = v8306;

    // 0x140aecc84: add rcx, rdi
    rcx = t214;

    // 0x140aecc87: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5580;

    // 0x140aecc8e: imul rcx, r10
    rcx = t215;

    // 0x140aecc92: sub rdi, rcx
    rdi = t216;

    // 0x140aecc95: add rdx, rdi
    rdx = t217;

    // 0x140aecc98: add rcx, rax
    rcx = t218;

    // 0x140aecca5: add rax, rcx
    rax = t219;

    // 0x140aeccac: add rax, rdx
    rax = v8396;

    // 0x140aecccd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5053;

    // 0x140aecced: add rdx, rcx
    rdx = v8460;

    // 0x140aeccf0: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8462;

    // 0x140aecd06: imul rsi, r9
    rsi = v8484;

    // 0x140aecd1a: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8500;

    // 0x140aecd2f: imul r9, r10
    r9 = t220;

    // 0x140aecd33: sub rcx, r9
    rcx = t221;

    // 0x140aecd40: add r10, rcx
    r10 = t222;

    // 0x140aecd47: sub rcx, r10
    rcx = v8534;

    // 0x140aecd4a: add rcx, r8
    rcx = t223;

    // 0x140aecd51: add rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x140aecd61: add rax, r9
    rax = t224;

    // 0x140aecd64: add rax, r10
    rax = v8608;

    // 0x140aecd67: add rax, rcx
    rax = v8616;

    // 0x140aecd74: add rcx, rax
    rcx = t225;

    // 0x140aecd77: add rcx, qword ptr [rbp - 0x10]
    rcx = t226;

    // 0x140aecd82: pop rbp
    rbp = v2057;

    // 0x14048c5fd: mov rsp, r12
    rsp = v7210;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7225;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7438;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7540;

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
    r9 = v7805;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8066;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8101;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8128;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8275;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048c60d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x1404208be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d8a4f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d8a50a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aebb49: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aebb58: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x52;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0xbe;
    *(uint8_t*)0x7fff001fed7b = 0x28;
    *(uint8_t*)0x7fff001fed7a = 0x2b;
    *(uint8_t*)0x7fff001fed79 = 0x82;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140aebb64: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t311;
    *(uint8_t*)0x7fff001fedae = t312;
    *(uint8_t*)0x7fff001fedad = t313;
    *(uint8_t*)0x7fff001fedac = t314;
    *(uint8_t*)0x7fff001fedab = t315;
    *(uint8_t*)0x7fff001fedaa = t316;
    *(uint8_t*)0x7fff001feda9 = t317;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x140aebb70: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t318;
    *(uint8_t*)0x7fff001fed06 = t319;
    *(uint8_t*)0x7fff001fed05 = t320;
    *(uint8_t*)0x7fff001fed04 = t321;
    *(uint8_t*)0x7fff001fed03 = t322;
    *(uint8_t*)0x7fff001fed02 = t323;
    *(uint8_t*)0x7fff001fed01 = t324;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x140aebb7f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x140aebb98: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd46c8381d87d8cf9;

    // 0x140aebb9b: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140aebbab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd46c8381d87d8cfa;

    // 0x140aebc20: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v2976;

    // 0x140aebc33: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x140aebc47: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t339;
    *(uint8_t*)0x7fff001fecf6 = t340;
    *(uint8_t*)0x7fff001fecf5 = t341;
    *(uint8_t*)0x7fff001fecf4 = t342;
    *(uint8_t*)0x7fff001fecf3 = t343;
    *(uint8_t*)0x7fff001fecf2 = t344;
    *(uint8_t*)0x7fff001fecf1 = t345;
    *(uint64_t*)0x7fff001fecf0 = v3008;

    // 0x140aebc56: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3021;

    // 0x140aebc62: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t346;
    *(uint8_t*)0x7fff001fed96 = t347;
    *(uint8_t*)0x7fff001fed95 = t348;
    *(uint8_t*)0x7fff001fed94 = t349;
    *(uint8_t*)0x7fff001fed93 = t350;
    *(uint8_t*)0x7fff001fed92 = t351;
    *(uint8_t*)0x7fff001fed91 = t352;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x140aebc71: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t353;
    *(uint8_t*)0x7fff001fecfe = t354;
    *(uint8_t*)0x7fff001fecfd = t355;
    *(uint8_t*)0x7fff001fecfc = t356;
    *(uint8_t*)0x7fff001fecfb = t357;
    *(uint8_t*)0x7fff001fecfa = t358;
    *(uint8_t*)0x7fff001fecf9 = t359;
    *(uint64_t*)0x7fff001fecf8 = v3047;

    // 0x140aebc80: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t360;
    *(uint8_t*)0x7fff001fed0e = t361;
    *(uint8_t*)0x7fff001fed0d = t362;
    *(uint8_t*)0x7fff001fed0c = t363;
    *(uint8_t*)0x7fff001fed0b = t364;
    *(uint8_t*)0x7fff001fed0a = t365;
    *(uint8_t*)0x7fff001fed09 = t366;
    *(uint64_t*)0x7fff001fed08 = v3060;

    // 0x140aebc8f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t367;
    *(uint8_t*)0x7fff001fece6 = t368;
    *(uint8_t*)0x7fff001fece5 = t369;
    *(uint8_t*)0x7fff001fece4 = t370;
    *(uint8_t*)0x7fff001fece3 = t371;
    *(uint8_t*)0x7fff001fece2 = t372;
    *(uint8_t*)0x7fff001fece1 = t373;
    *(uint64_t*)0x7fff001fece0 = v3073;

    // 0x140aebc9d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3088;

    // 0x140aebca7: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x140aebcb2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x93;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x36;
    *(uint8_t*)0x7fff001fedec = 0x47;
    *(uint8_t*)0x7fff001fedeb = 0xfe;
    *(uint8_t*)0x7fff001fedea = 0xf;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x140aebcc6: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3152;

    // 0x140aebcce: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3167;

    // 0x140aebcec: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5fc4bf8408caa96f;

    // 0x140aebcf3: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3208;

    // 0x140aebd07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5fc4bf8408caa970;

    // 0x140aebd0e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3238;

    // 0x140aebd23: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3006;

    // 0x140aebdbb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3438;

    // 0x140aebdcf: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3313;

    // 0x140aebdf5: mov dword ptr [rsi + rcx], edi
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0x36;
    *(uint8_t*)0x7fff001fed71 = 0x22;
    *(uint8_t*)0x7fff001fed70 = 0xe9;
    *(uint32_t*)0x7fff001fed70 = 0x613622e9;

    // 0x140aebdff: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3420;

    // 0x140aebe19: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3556;

    // 0x140aebe64: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aebe6b: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3660;

    // 0x140aebe7f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3677;

    // 0x140aebeb0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x317d3db89fdc7181;

    // 0x140aebeb3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140aebec3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x317d3db89fdc7182;

    // 0x140aebecc: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3766;

    // 0x140aebf26: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3877;

    // 0x140aebf90: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3987;

    // 0x140aebfa1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4020;

    // 0x140aebfb2: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4037;

    // 0x140aebfbc: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4057;

    // 0x140aebff9: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec002: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec01e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140aec03c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec044: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec085: cmp qword ptr [rbp - 0x78], rax
    *(bytes<0>*)<sym> = v3987;

    // 0x140aec08c: cmp qword ptr [rbp - 0x68], rax
    *(bytes<0>*)<sym> = v4057;

    // 0x140aec0a1: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec0b2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aec0c4: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x61;
    *(uint8_t*)0x7fff001fedf2 = 0x36;
    *(uint8_t*)0x7fff001fedf1 = 0x22;
    *(uint64_t*)0x7fff001fedf0 = v4473;

    // 0x140aec0f9: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xe2;
    *(uint8_t*)0x7fff001fedbe = 0xe6;
    *(uint8_t*)0x7fff001fedbd = 0x37;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0xd8;
    *(uint8_t*)0x7fff001fedb9 = 0xec;
    *(uint64_t*)0x7fff001fedb8 = v4541;

    // 0x140aec177: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe2;
    *(uint8_t*)0x7fff001ff00e = 0xe6;
    *(uint8_t*)0x7fff001ff00d = 0x37;
    *(uint8_t*)0x7fff001ff00c = 0xf9;
    *(uint8_t*)0x7fff001ff00b = 0x80;
    *(uint8_t*)0x7fff001ff00a = 0xd8;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v4672;

    // 0x140aec258: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xa4;
    *(uint8_t*)0x7fff001fedb6 = 0xc;
    *(uint8_t*)0x7fff001fedb5 = 0x5e;
    *(uint8_t*)0x7fff001fedb4 = 0x2d;
    *(uint8_t*)0x7fff001fedb3 = 0x36;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v4937;

    // 0x140aec2ab: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdcfc77ab3583bd0b;

    // 0x140aec2bb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5053;

    // 0x140aec2f6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5119;

    // 0x140aec300: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5141;

    // 0x140aec30f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x66;
    *(uint8_t*)0x7fff001fedce = 0x2f;
    *(uint8_t*)0x7fff001fedcd = 0x6f;
    *(uint8_t*)0x7fff001fedcc = 0xc1;
    *(uint8_t*)0x7fff001fedcb = 0x31;
    *(uint8_t*)0x7fff001fedca = 0x4d;
    *(uint8_t*)0x7fff001fedc9 = 0xbd;
    *(uint64_t*)0x7fff001fedc8 = v5170;

    // 0x140aec43c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x140aec457: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5547;

    // 0x140aec46c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t374;
    *(uint8_t*)0x7fff001fee2e = t374;

    // 0x140aec470: and r12d, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x140aec4a2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v5638;

    // 0x140aec564: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t383;
    *(uint8_t*)0x7fff001fed4e = t384;
    *(uint8_t*)0x7fff001fed4d = t385;
    *(uint8_t*)0x7fff001fed4c = t386;
    *(uint8_t*)0x7fff001fed4b = t387;
    *(uint8_t*)0x7fff001fed4a = t388;
    *(uint8_t*)0x7fff001fed49 = t389;
    *(uint64_t*)0x7fff001fed48 = v5580;

    // 0x140aec591: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5915;

    // 0x140aec5ab: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x61;
    *(uint8_t*)0x7fff001fed42 = 0x36;
    *(uint8_t*)0x7fff001fed41 = 0x22;
    *(uint64_t*)0x7fff001fed40 = v5686;

    // 0x140aec5de: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6f9a2243e686bd70;

    // 0x140aec623: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xd6;
    *(uint8_t*)0x7fff001fed3e = 0x7b;
    *(uint8_t*)0x7fff001fed3d = 0x63;
    *(uint8_t*)0x7fff001fed3c = 0x67;
    *(uint8_t*)0x7fff001fed3b = 0x79;
    *(uint8_t*)0x7fff001fed3a = 0x11;
    *(uint8_t*)0x7fff001fed39 = 0xfc;
    *(uint64_t*)0x7fff001fed38 = v6093;

    // 0x140aec664: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6040;

    // 0x140aec66e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v6198;

    // 0x140aec6b1: and edi, 0x629db14
    *(bytes<0>*)<sym> = t397;

    // 0x140aec6b9: cmp rax, rsi
    *(bytes<0>*)<sym> = t398;

    // 0x140aec6bf: or ebx, edi
    *(bytes<0>*)<sym> = t399;

    // 0x140aec6c1: cmp rsi, rdx
    *(bytes<0>*)<sym> = t400;

    // 0x140aec6c4: adc ecx, 0
    *(bytes<0>*)<sym> = t401;

    // 0x140aec6c7: sub ecx, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x140aec6c9: add ecx, 0x314ed8a
    *(bytes<0>*)<sym> = t403;

    // 0x140aec71f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v6433;

    // 0x140aec733: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t411;
    *(uint8_t*)0x7fff001fed5e = t412;
    *(uint8_t*)0x7fff001fed5d = t413;
    *(uint8_t*)0x7fff001fed5c = t414;
    *(uint8_t*)0x7fff001fed5b = t415;
    *(uint8_t*)0x7fff001fed5a = t416;
    *(uint8_t*)0x7fff001fed59 = t417;
    *(uint64_t*)0x7fff001fed58 = v6460;

    // 0x140aec78b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t418;
    *(uint8_t*)0x7fff001fedae = t419;
    *(uint8_t*)0x7fff001fedad = t420;
    *(uint8_t*)0x7fff001fedac = t421;
    *(uint8_t*)0x7fff001fedab = t422;
    *(uint8_t*)0x7fff001fedaa = t423;
    *(uint8_t*)0x7fff001feda9 = t424;
    *(uint64_t*)0x7fff001feda8 = v6605;

    // 0x140aec795: mov eax, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140aec797: and eax, 0x1ad367f
    *(bytes<0>*)<sym> = t426;

    // 0x140aec79c: add eax, eax
    *(bytes<0>*)<sym> = t427;

    // 0x140aec79e: mov ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140aec7a0: sub ecx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x140aec7a7: add ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x140aec7ae: and ecx, edi
    *(bytes<0>*)<sym> = t430;

    // 0x140aec7be: and r9d, 0x1c97b9b
    *(bytes<0>*)<sym> = t431;

    // 0x140aec7c5: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t432;

    // 0x140aec7c8: and ecx, edi
    *(bytes<0>*)<sym> = t433;

    // 0x140aec7cd: cmp ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x140aec7d3: add r13d, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x140aec7d9: sub edx, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x140aec7df: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t437;
    *(uint8_t*)0x7fff001fed6e = t438;
    *(uint8_t*)0x7fff001fed6d = t439;
    *(uint8_t*)0x7fff001fed6c = t440;
    *(uint8_t*)0x7fff001fed6b = t441;
    *(uint8_t*)0x7fff001fed6a = t442;
    *(uint8_t*)0x7fff001fed69 = t443;
    *(uint64_t*)0x7fff001fed68 = v6745;

    // 0x140aec7e6: neg eax
    *(bytes<0>*)<sym> = t444;

    // 0x140aec7e8: add eax, esi
    *(bytes<0>*)<sym> = t445;

    // 0x140aec7ea: add eax, 0x3ad367e
    *(bytes<0>*)<sym> = t446;

    // 0x140aec7ef: and eax, edi
    *(bytes<0>*)<sym> = t447;

    // 0x140aec7f4: cmp eax, edi
    *(bytes<0>*)<sym> = t448;

    // 0x140aec7fd: cmp r10d, eax
    *(bytes<0>*)<sym> = t449;

    // 0x140aec807: cmp r10d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x140aec80d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t451;
    *(uint8_t*)0x7fff001fed56 = t452;
    *(uint8_t*)0x7fff001fed55 = t453;
    *(uint8_t*)0x7fff001fed54 = t454;
    *(uint8_t*)0x7fff001fed53 = t455;
    *(uint8_t*)0x7fff001fed52 = t456;
    *(uint8_t*)0x7fff001fed51 = t457;
    *(uint64_t*)0x7fff001fed50 = v6679;

    // 0x140aec823: and esi, 0xea9
    *(bytes<0>*)<sym> = t458;

    // 0x140aec829: sub edi, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140aec830: mov r10d, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x140aec833: xor r10d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x140aec836: lea ecx, [r15 + r8]
    *(bytes<0>*)<sym> = t462;

    // 0x140aec83a: lea esi, [r10 + rcx]
    *(bytes<0>*)<sym> = t463;

    // 0x140aec83e: sub esi, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x140aec849: and ebx, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x140aec84c: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint32_t*)0x7fff001fedd0 = v6930;

    // 0x140aec856: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t469;

    // 0x140aec85a: and ebx, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x140aec85f: cmp ebx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x140aec866: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t472;

    // 0x140aec870: and eax, r12d
    *(bytes<0>*)<sym> = t473;

    // 0x140aec873: or eax, edx
    *(bytes<0>*)<sym> = t474;

    // 0x140aec875: add eax, edi
    *(bytes<0>*)<sym> = t475;

    // 0x140aec877: sub ecx, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x140aec87c: and edx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x140aec881: cmp edx, 0x11b4233
    *(bytes<0>*)<sym> = t478;

    // 0x140aec88b: and edi, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x140aec88e: add ecx, 0x2e4bdcc
    *(bytes<0>*)<sym> = t480;

    // 0x140aec899: and ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x140aec89e: cmp ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x140aec8aa: or r8d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x140aec8ad: add r9d, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x140aec8b0: neg r9d
    *(bytes<0>*)<sym> = t485;

    // 0x140aec8b5: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t486;

    // 0x140aec8bf: and edx, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x140aec8c2: add r10d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t488;

    // 0x140aec8c9: and r15d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x140aec8ce: cmp r15d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x140aec8d5: or edi, edx
    *(bytes<0>*)<sym> = t491;

    // 0x140aec8d7: cmp dword ptr [rbp - 0x60], ecx
    *(bytes<0>*)<sym> = t492;

    // 0x140aec8e5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v7212;

    // 0x140aec8f0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v7225;

    // 0x140aec8f8: sub eax, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140aec8fd: movzx ecx, r11b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x140aec901: lea r13d, [rax + 0x754]
    *(bytes<0>*)<sym> = t510;

    // 0x140aec90b: or edx, 0xf
    *(bytes<0>*)<sym> = t511;

    // 0x140aec90e: add edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x140aec910: add eax, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x140aec913: sub eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x140aec915: add eax, 0x763
    *(bytes<0>*)<sym> = t515;

    // 0x140aec98c: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v7438;

    // 0x140aec9c0: movzx edx, sil
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x140aec9e1: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v7540;

    // 0x140aeca04: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v7589;

    // 0x140aeca2e: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t539;
    *(uint8_t*)0x7fff001feeee = t540;
    *(uint8_t*)0x7fff001feeed = t541;
    *(uint8_t*)0x7fff001feeec = t542;
    *(uint8_t*)0x7fff001feeeb = t543;
    *(uint8_t*)0x7fff001feeea = t544;
    *(uint8_t*)0x7fff001feee9 = t545;
    *(uint64_t*)0x7fff001feee8 = v7623;

    // 0x140aeca71: or ebx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140aeca74: cmp rsi, r11
    *(bytes<0>*)<sym> = t547;

    // 0x140aeca77: adc edi, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x140aeca7d: cmp rsi, rdx
    *(bytes<0>*)<sym> = t549;

    // 0x140aeca80: sbb edi, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aecaae: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v7805;

    // 0x140aecb89: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
    *(uint64_t*)0x7fff001fef30 = v8066;

    // 0x140aecbb8: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t565;
    *(uint8_t*)0x7fff001fef66 = t566;
    *(uint8_t*)0x7fff001fef65 = t567;
    *(uint8_t*)0x7fff001fef64 = t568;
    *(uint8_t*)0x7fff001fef63 = t569;
    *(uint8_t*)0x7fff001fef62 = t570;
    *(uint8_t*)0x7fff001fef61 = t571;
    *(uint64_t*)0x7fff001fef60 = v8101;

    // 0x140aecbca: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t572;
    *(uint8_t*)0x7fff001fef96 = t573;
    *(uint8_t*)0x7fff001fef95 = t574;
    *(uint8_t*)0x7fff001fef94 = t575;
    *(uint8_t*)0x7fff001fef93 = t576;
    *(uint8_t*)0x7fff001fef92 = t577;
    *(uint8_t*)0x7fff001fef91 = t578;
    *(uint64_t*)0x7fff001fef90 = v8128;

    // 0x140aecc31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v8275;

    // 0x140aeccaf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v8408;

    // 0x140aeccbb: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x15;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0x63;
    *(uint8_t*)0x7fff001fefe4 = 0xcd;
    *(uint8_t*)0x7fff001fefe3 = 0xf6;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v8427;

    // 0x14048c600: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14048c605;

    // 0x14048c60d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14048c611;

    // 0xe2e637f980d8eca0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t593;
    *(uint8_t*)0xe2e637f980d8eca0 = t593;

    // 0xe2e637f980d8eca2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t594;
    *(uint8_t*)0xe2e637f980d8eca0 = t594;

    // 0xe2e637f980d8eca4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t595;
    *(uint8_t*)0xe2e637f980d8eca0 = t595;

    // 0xe2e637f980d8eca6: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t596;
    *(uint8_t*)0xe2e637f980d8eca0 = t596;

    // 0xe2e637f980d8eca8: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t597;
    *(uint8_t*)0xe2e637f980d8eca0 = t597;

    // 0xe2e637f980d8ecaa: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t598;
    *(uint8_t*)0xe2e637f980d8eca0 = t598;

    // 0xe2e637f980d8ecac: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t599;
    *(uint8_t*)0xe2e637f980d8eca0 = t599;

    // 0xe2e637f980d8ecae: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t600;
    *(uint8_t*)0xe2e637f980d8eca0 = t600;

    // 0xe2e637f980d8ecb0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t601;
    *(uint8_t*)0xe2e637f980d8eca0 = t601;

    // 0xe2e637f980d8ecb2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t602;
    *(uint8_t*)0xe2e637f980d8eca0 = t602;

    // 0xe2e637f980d8ecb4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t603;
    *(uint8_t*)0xe2e637f980d8eca0 = t603;

    // 0xe2e637f980d8ecb6: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t604;
    *(uint8_t*)0xe2e637f980d8eca0 = t604;

    // 0xe2e637f980d8ecb8: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t605;
    *(uint8_t*)0xe2e637f980d8eca0 = t605;

    // 0xe2e637f980d8ecba: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t606;
    *(uint8_t*)0xe2e637f980d8eca0 = t606;

    // 0xe2e637f980d8ecbc: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t607;
    *(uint8_t*)0xe2e637f980d8eca0 = t607;

    // 0xe2e637f980d8ecbe: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t608;
    *(uint8_t*)0xe2e637f980d8eca0 = t608;

    // 0xe2e637f980d8ecc0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t609;
    *(uint8_t*)0xe2e637f980d8eca0 = t609;

    // 0xe2e637f980d8ecc2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t610;
    *(uint8_t*)0xe2e637f980d8eca0 = t610;

    // 0xe2e637f980d8ecc4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t611;
    *(uint8_t*)0xe2e637f980d8eca0 = t611;

    // 0xe2e637f980d8ecc6: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t612;
    *(uint8_t*)0xe2e637f980d8eca0 = t612;

    // 0xe2e637f980d8ecc8: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t613;
    *(uint8_t*)0xe2e637f980d8eca0 = t613;

    // 0xe2e637f980d8ecca: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t614;
    *(uint8_t*)0xe2e637f980d8eca0 = t614;

    // 0xe2e637f980d8eccc: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t615;
    *(uint8_t*)0xe2e637f980d8eca0 = t615;

    // 0xe2e637f980d8ecce: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t616;
    *(uint8_t*)0xe2e637f980d8eca0 = t616;

    // 0xe2e637f980d8ecd0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t617;
    *(uint8_t*)0xe2e637f980d8eca0 = t617;

    // 0xe2e637f980d8ecd2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t618;
    *(uint8_t*)0xe2e637f980d8eca0 = t618;

    // 0xe2e637f980d8ecd4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t619;
    *(uint8_t*)0xe2e637f980d8eca0 = t619;

    // 0xe2e637f980d8ecd6: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t620;
    *(uint8_t*)0xe2e637f980d8eca0 = t620;

    // 0xe2e637f980d8ecd8: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t621;
    *(uint8_t*)0xe2e637f980d8eca0 = t621;

    // 0xe2e637f980d8ecda: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t622;
    *(uint8_t*)0xe2e637f980d8eca0 = t622;

    // 0xe2e637f980d8ecdc: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t623;
    *(uint8_t*)0xe2e637f980d8eca0 = t623;

    // 0xe2e637f980d8ecde: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t624;
    *(uint8_t*)0xe2e637f980d8eca0 = t624;

    // 0xe2e637f980d8ece0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t625;
    *(uint8_t*)0xe2e637f980d8eca0 = t625;

    // 0xe2e637f980d8ece2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t626;
    *(uint8_t*)0xe2e637f980d8eca0 = t626;

    // 0xe2e637f980d8ece4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t627;
    *(uint8_t*)0xe2e637f980d8eca0 = t627;

    // 0xe2e637f980d8ece6: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t628;
    *(uint8_t*)0xe2e637f980d8eca0 = t628;

    // 0xe2e637f980d8ece8: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t629;
    *(uint8_t*)0xe2e637f980d8eca0 = t629;

    // 0xe2e637f980d8ecea: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t630;
    *(uint8_t*)0xe2e637f980d8eca0 = t630;

    // 0xe2e637f980d8ecec: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t631;
    *(uint8_t*)0xe2e637f980d8eca0 = t631;

    // 0xe2e637f980d8ecee: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t632;
    *(uint8_t*)0xe2e637f980d8eca0 = t632;

    // 0xe2e637f980d8ecf0: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t633;
    *(uint8_t*)0xe2e637f980d8eca0 = t633;

    // 0xe2e637f980d8ecf2: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t634;
    *(uint8_t*)0xe2e637f980d8eca0 = t634;

    // 0xe2e637f980d8ecf4: add byte ptr [rax], al
    *(uint8_t*)0xe2e637f980d8eca0 = t635;
    *(uint8_t*)0xe2e637f980d8eca0 = t635;
```
