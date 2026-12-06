# Devirtualized pseudocode — chain driver_140407704

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140407704` |
| seed | `0xeebe5104b38041d` |
| insns_emulated | `3775` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8587` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1062 |
| raw mem_writes | 6468 |
| stmts after lifting | 2486 |
| constant-only writes before fold | 1373 |
| constant-only writes after fold  | 1373 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 758 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df8589
```

## CSE common sub-expressions

```
    t1 = (v5064 ^ v5060)
    t2 = (v5066 * v5060)
    t3 = (v5077 >> 0x3c)
    t4 = (v5086 >> 0x20)
    t5 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
    t6 = (v5104 ^ v5102)
    t7 = (v5108 * v5102)
    t8 = (v5119 >> 0x3c)
    t9 = (v5128 >> 0x20)
   t10 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t11 = (v5095 ^ v5073)
   t12 = (v5144 * v5060)
   t13 = (v5137 ^ v5115)
   t14 = (v5155 * v5102)
   t15 = (v5151 ^ v5162)
   t16 = (v5173 + v5166)
   t17 = (v5185 ^ v5183)
   t18 = (v5187 * v5183)
   t19 = (v5198 >> 0x3c)
   t20 = (v5207 >> 0x20)
   t21 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t22 = (v5216 ^ v5194)
   t23 = (v5223 * v5183)
   t24 = (v5230 ^ v5162)
   t25 = (v5241 ^ v5234)
   t26 = (v5252 ^ v5250)
   t27 = (v5254 * v5250)
   t28 = (v5265 >> 0x3c)
   t29 = (v5274 >> 0x20)
   t30 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
   t31 = (v5283 ^ v5261)
   t32 = (v5290 * v5250)
   t33 = (v5297 ^ v5162)
   t34 = (v5308 ^ v5301)
   t35 = (v5310 | v5243)
   t36 = concat(0x0, ((v5329 == 1) ? 0x1 : 0x0))
   t37 = (v5335 ^ v5333)
   t38 = (v5337 * v5333)
   t39 = (v5348 >> 0x3c)
   t40 = (v5357 >> 0x20)
   t41 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t42 = (v5366 ^ v5344)
   t43 = (v5373 * v5333)
   t44 = (v5380 ^ v5162)
   t45 = concat(0x0, ((v5399 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5405)
   t47 = (v5430 ^ v5426)
   t48 = (v5432 * v5426)
   t49 = (v5443 >> 0x3c)
   t50 = (v5452 >> 0x20)
   t51 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t52 = (v5470 ^ v5468)
   t53 = (v5474 * v5468)
   t54 = (v5485 >> 0x3c)
   t55 = (v5494 >> 0x20)
   t56 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
   t57 = (v5461 ^ v5439)
   t58 = (v5510 * v5426)
   t59 = (v5503 ^ v5481)
   t60 = (v5521 * v5468)
   t61 = (v5517 ^ v5528)
   t62 = (v5539 ^ v5532)
   t63 = (v5550 ^ v5548)
   t64 = (v5552 * v5548)
   t65 = (v5563 >> 0x3c)
   t66 = (v5572 >> 0x20)
   t67 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
   t68 = (v5581 ^ v5559)
   t69 = (v5588 * v5548)
   t70 = (v5595 ^ v5528)
   t71 = (v5606 ^ v5599)
   t72 = (v5617 ^ v5615)
   t73 = (v5619 * v5615)
   t74 = (v5630 >> 0x3c)
   t75 = (v5639 >> 0x20)
   t76 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t77 = (v5608 | v5541)
   t78 = (v5648 ^ v5626)
   t79 = (v5662 * v5615)
   t80 = (v5669 ^ v5528)
   t81 = (v5680 ^ v5673)
   t82 = (v5175 * v5413)
   t83 = (v5717 - v5689)
   t84 = (v5682 | v5655)
   t85 = concat(0x0, ((v5736 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5831)
   t87 = (v5854 ^ v5852)
   t88 = (v5856 * v5852)
   t89 = (v5867 >> 0x3c)
   t90 = (v5876 >> 0x20)
   t91 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t92 = (v5885 ^ v5863)
   t93 = (v5892 * v5852)
   t94 = (v5899 ^ v5528)
   t95 = (v5727 + v5689)
   t96 = (v5929 - v5921)
   t97 = (v5939 + v5931)
   t98 = (v5941 * v5839)
   t99 = (v5989 + v5921)
  t100 = (v6183 - v5993)
  t101 = (v6418 - v5993)
  t102 = (v6436 + v6428)
  t103 = (v6450 ^ v6446)
  t104 = (v6452 * v6446)
  t105 = (v6463 >> 0x3c)
  t106 = (v6472 >> 0x20)
  t107 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
  t108 = (v6481 ^ v6459)
  t109 = (v6497 ^ v6495)
  t110 = (v6499 * v6495)
  t111 = (v6510 >> 0x3c)
  t112 = (v6519 >> 0x20)
  t113 = (v6521 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t114 = (v6488 * v6446)
  t115 = (v6528 ^ v6506)
  t116 = (v6539 * v6495)
  t117 = (v6546 ^ v6535)
  t118 = (v6559 ^ v6557)
  t119 = (v6563 * v6557)
  t120 = (v6574 >> 0x3c)
  t121 = (v6583 >> 0x20)
  t122 = (v6585 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
  t123 = (v6599 ^ v6550)
  t124 = (v6592 ^ v6570)
  t125 = (v6608 * v6557)
  t126 = (v6615 ^ v6535)
  t127 = (v6626 ^ v6619)
  t128 = (v6660 - v6652)
  t129 = (v6628 | v6601)
  t130 = concat(0x3598f6, ((v6692 == 1) ? 0x1 : 0x0))
  t131 = (v6705 ^ v6703)
  t132 = (v6707 * v6703)
  t133 = (v6718 >> 0x3c)
  t134 = (v6727 >> 0x20)
  t135 = (v6729 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
  t136 = (v6736 ^ v6714)
  t137 = (v6743 * v6703)
  t138 = (v6750 ^ v6535)
  t139 = concat(0x0, ((v6769 == 1) ? 0x1 : 0x0))
  t140 = (v6788 ^ v6786)
  t141 = (v6790 * v6786)
  t142 = (v6801 >> 0x3c)
  t143 = (v6810 >> 0x20)
  t144 = (v6812 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t145 = (v6819 ^ v6797)
  t146 = (v6826 * v6786)
  t147 = (v6833 ^ v6535)
  t148 = (v6855 - v5993)
  t149 = (v6889 + v6881)
  t150 = (v6652 + v4448)
  t151 = (v6915 + v6907)
  t152 = (v6978 - v6971)
  t153 = (v6990 * v6980)
  t154 = (v6998 - v6971)
  t155 = (v6971 + v6992)
  t156 = (v7000 - v6992)
  t157 = (v6980 - v6992)
  t158 = (v7034 | v7036)
  t159 = (v7016 * v7038)
  t160 = (v7008 + v7056)
  t161 = (v7024 - v7056)
  t162 = (v7130 | v7032)
  t163 = (v7160 - v7158)
  t164 = (v7170 | v6988)
  t165 = (v7162 * v7172)
  t166 = (v7190 + v7158)
  t167 = concat(extract<63:8>(v7172), 0x1)
  t168 = concat(extract<63:8>(v7194), 0x1)
  t169 = (v7319 - v7321)
  t170 = (v7331 + v7321)
  t171 = zext<?>(v7389)
  t172 = zext<?>(v7397)
  t173 = zext<?>(v7402)
  t174 = (v7411 - v6967)
  t175 = (v7421 + v6967)
  t176 = zext<?>(v7446)
  t177 = zext<?>(v7449)
  t178 = zext<?>(v7457)
  t179 = zext<?>(v7465)
  t180 = (v7482 >> 0x1c)
  t181 = zext<?>(v7493)
  t182 = zext<?>(v7496)
  t183 = zext<?>(v7504)
  t184 = zext<?>(v7507)
  t185 = concat(0x0, (((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7549)
  t188 = zext<?>(v7560)
  t189 = zext<?>(v7568)
  t190 = zext<?>(v7577)
  t191 = zext<?>(v7586)
  t192 = (v7578 << 0x1c)
  t193 = (v7466 | v7594)
  t194 = (v7608 >> 0x38)
  t195 = concat(0x0, (0xec | extract<7:0>(v7610)))
  t196 = concat(extract<63:8>(v7497), (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7643)
  t198 = concat(extract<63:8>(v7644), ((v7657 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, ((((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0) & ((v7657 == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, (((((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0) & ((v7657 == 1) ? 0x1 : 0x0)) | (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0)))
  t201 = concat(extract<63:8>(v7748), (((~(v7677) & ~(v7681)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7774)
  t203 = zext<?>(v7783)
  t204 = concat(extract<63:8>(v7644), ((v7797 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (0xec + extract<7:0>(v7610)))
  t206 = concat(0x0, ((0xec + extract<7:0>(v7610)) + (((((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0) & ((v7657 == 1) ? 0x1 : 0x0)) | (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))))
  t207 = concat(0x0, ((((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7677) & ~(v7681)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7677) & ~(v7681)) == 1) ? 0x1 : 0x0)) + (0xec | extract<7:0>(v7610))))
  t210 = concat(0x0, (((0xec + extract<7:0>(v7610)) + (((((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0) & ((v7657 == 1) ? 0x1 : 0x0)) | (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))) - ((((((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7677) & ~(v7681)) == 1) ? 0x1 : 0x0)) + (0xec | extract<7:0>(v7610)))))
  t211 = (v7847 & v7601)
  t212 = zext<?>(v7857)
  t213 = (v7858 << 0x38)
  t214 = (v7849 | v7860)
  t215 = (v7874 - v7867)
  t216 = (v7876 * v7884)
  t217 = (v7886 + v7867)
  t218 = (v7913 * v7921)
  t219 = -(v7923)
  t220 = -(v7956)
  t221 = (v8005 * v7144)
  t222 = (v8011 + v8007)
  t223 = (v8036 - v8038)
  t224 = (v8048 + v8038)
  t225 = (v8073 | v8071)
  t226 = (v8082 - v7867)
  t227 = (v8075 * v8084)
  t228 = (v8096 - v7867)
  t229 = (v7867 + v8092)
  t230 = (v8098 - v8092)
  t231 = (v8084 - v8092)
  t232 = (v8173 - v8175)
  t233 = (v8177 * v7884)
  t234 = (v8185 + v8175)
  t235 = (v8210 + v8208)
  t236 = (v8175 - v8212)
  t237 = (v8230 + v8220)
  t238 = (v8248 - v8228)
  t239 = (v8271 + v8263)
  t240 = (v8289 + v8281)
  t241 = (v8385 + v6837)
  t242 = (v8475 * v8071)
  t243 = (v8481 * v8071)
  t244 = (v8487 + v8483)
  t245 = (v8483 - v8497)
  t246 = (v8509 + v8501)
  t247 = (v8511 * v5832)
  t248 = (v8501 - v8519)
  t249 = (v8531 + v8523)
  t250 = (v8553 + v8545)
  t251 = (v8477 + v8331)
  t252 = (v8567 + v8497)
  t253 = (v8575 + v8519)
  t254 = (v8607 + v8599)
  t255 = (v8609 + v6929)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v4461)
  t341 = extract<55:48>(v4461)
  t342 = extract<47:40>(v4461)
  t343 = extract<39:32>(v4461)
  t344 = extract<31:24>(v4461)
  t345 = extract<23:16>(v4461)
  t346 = extract<15:8>(v4461)
  t347 = extract<63:56>(v4474)
  t348 = extract<55:48>(v4474)
  t349 = extract<47:40>(v4474)
  t350 = extract<39:32>(v4474)
  t351 = extract<31:24>(v4474)
  t352 = extract<23:16>(v4474)
  t353 = extract<15:8>(v4474)
  t354 = extract<63:56>(v4500)
  t355 = extract<55:48>(v4500)
  t356 = extract<47:40>(v4500)
  t357 = extract<39:32>(v4500)
  t358 = extract<31:24>(v4500)
  t359 = extract<23:16>(v4500)
  t360 = extract<15:8>(v4500)
  t361 = extract<63:56>(v4513)
  t362 = extract<55:48>(v4513)
  t363 = extract<47:40>(v4513)
  t364 = extract<39:32>(v4513)
  t365 = extract<31:24>(v4513)
  t366 = extract<23:16>(v4513)
  t367 = extract<15:8>(v4513)
  t368 = extract<63:56>(v4526)
  t369 = extract<55:48>(v4526)
  t370 = extract<47:40>(v4526)
  t371 = extract<39:32>(v4526)
  t372 = extract<31:24>(v4526)
  t373 = extract<23:16>(v4526)
  t374 = extract<15:8>(v4526)
  t375 = extract<63:56>(v4552)
  t376 = extract<55:48>(v4552)
  t377 = extract<47:40>(v4552)
  t378 = extract<39:32>(v4552)
  t379 = extract<31:24>(v4552)
  t380 = extract<23:16>(v4552)
  t381 = extract<15:8>(v4552)
  t382 = extract<63:56>(v4565)
  t383 = extract<55:48>(v4565)
  t384 = extract<47:40>(v4565)
  t385 = extract<39:32>(v4565)
  t386 = extract<31:24>(v4565)
  t387 = extract<23:16>(v4565)
  t388 = extract<15:8>(v4565)
  t389 = extract<63:56>(v4578)
  t390 = extract<55:48>(v4578)
  t391 = extract<47:40>(v4578)
  t392 = extract<39:32>(v4578)
  t393 = extract<31:24>(v4578)
  t394 = extract<23:16>(v4578)
  t395 = extract<15:8>(v4578)
  t396 = (v5384 - v5391)
  t397 = (extract<31:0>(v5403) & extract<31:0>(v5331))
  t398 = extract<63:56>(v5406)
  t399 = extract<55:48>(v5406)
  t400 = extract<47:40>(v5406)
  t401 = extract<39:32>(v5406)
  t402 = extract<31:24>(v5405)
  t403 = extract<23:16>(v5405)
  t404 = extract<15:8>(v5405)
  t405 = (extract<31:0>(v5829) & 0x1)
  t406 = extract<63:56>(v5832)
  t407 = extract<55:48>(v5832)
  t408 = extract<47:40>(v5832)
  t409 = extract<39:32>(v5832)
  t410 = extract<31:24>(v5831)
  t411 = extract<23:16>(v5831)
  t412 = extract<15:8>(v5831)
  t413 = extract<63:56>(v5903)
  t414 = extract<55:48>(v5903)
  t415 = extract<47:40>(v5903)
  t416 = extract<39:32>(v5903)
  t417 = extract<31:24>(v5903)
  t418 = extract<23:16>(v5903)
  t419 = extract<15:8>(v5903)
  t420 = (v6754 - v6761)
  t421 = extract<63:56>(v6837)
  t422 = extract<55:48>(v6837)
  t423 = extract<47:40>(v6837)
  t424 = extract<39:32>(v6837)
  t425 = extract<31:24>(v6837)
  t426 = extract<23:16>(v6837)
  t427 = extract<15:8>(v6837)
  t428 = extract<63:56>(v6929)
  t429 = extract<55:48>(v6929)
  t430 = extract<47:40>(v6929)
  t431 = extract<39:32>(v6929)
  t432 = extract<31:24>(v6929)
  t433 = extract<23:16>(v6929)
  t434 = extract<15:8>(v6929)
  t435 = extract<63:56>(v7038)
  t436 = extract<55:48>(v7038)
  t437 = extract<47:40>(v7038)
  t438 = extract<39:32>(v7038)
  t439 = extract<31:24>(v7038)
  t440 = extract<23:16>(v7038)
  t441 = extract<15:8>(v7038)
  t442 = extract<63:56>(v7172)
  t443 = extract<55:48>(v7172)
  t444 = extract<47:40>(v7172)
  t445 = extract<39:32>(v7172)
  t446 = extract<31:24>(v7172)
  t447 = extract<23:16>(v7172)
  t448 = extract<15:8>(v7172)
  t449 = extract<63:56>(v7194)
  t450 = extract<55:48>(v7194)
  t451 = extract<47:40>(v7194)
  t452 = extract<39:32>(v7194)
  t453 = extract<31:24>(v7194)
  t454 = extract<23:16>(v7194)
  t455 = extract<15:8>(v7194)
  t456 = extract<63:56>(v7335)
  t457 = extract<55:48>(v7335)
  t458 = extract<47:40>(v7335)
  t459 = extract<39:32>(v7335)
  t460 = extract<31:24>(v7335)
  t461 = extract<23:16>(v7335)
  t462 = extract<15:8>(v7335)
  t463 = (0x1ceccce0 | extract<31:0>(v7387))
  t464 = extract<31:0>((v6967 + v7387))
  t465 = (v7397 - v7389)
  t466 = extract<63:56>(v7425)
  t467 = extract<55:48>(v7425)
  t468 = extract<47:40>(v7425)
  t469 = extract<39:32>(v7425)
  t470 = extract<31:24>(v7425)
  t471 = extract<23:16>(v7425)
  t472 = extract<15:8>(v7425)
  t473 = extract<31:0>(v7387)
  t474 = (v7446 & 0xfffffff)
  t475 = (v7397 & 0xfffffff)
  t476 = (v7402 & 0xfffffff)
  t477 = extract<31:0>(v7486)
  t478 = (v7493 & 0xfffffff)
  t479 = extract<31:0>((v7475 + v7486))
  t480 = (extract<31:0>(v7486) | 0xce6ab9e1)
  t481 = (v7449 - v7457)
  t482 = (v7465 - v7457)
  t483 = (v7504 + extract<31:0>(v7530))
  t484 = (v7549 & 0xfffffff)
  t485 = (v7549 - v7507)
  t486 = (v7568 - extract<31:0>(v7547))
  t487 = (0xfffffff & v7577)
  t488 = (v7496 - v7560)
  t489 = (0xce6ab9e1 + extract<31:0>(v7530))
  t490 = (v7643 & 0xfffffff)
  t491 = (v7586 - v7560)
  t492 = extract<63:56>(v7685)
  t493 = extract<55:48>(v7685)
  t494 = extract<47:40>(v7685)
  t495 = extract<39:32>(v7685)
  t496 = extract<31:24>(v7685)
  t497 = extract<23:16>(v7685)
  t498 = extract<15:8>(v7685)
  t499 = extract<63:56>(v7122)
  t500 = extract<55:48>(v7122)
  t501 = extract<47:40>(v7122)
  t502 = extract<39:32>(v7122)
  t503 = extract<31:24>(v7122)
  t504 = extract<23:16>(v7122)
  t505 = extract<15:8>(v7122)
  t506 = extract<63:56>(v7709)
  t507 = extract<55:48>(v7709)
  t508 = extract<47:40>(v7709)
  t509 = extract<39:32>(v7709)
  t510 = extract<31:24>(v7709)
  t511 = extract<23:16>(v7709)
  t512 = extract<15:8>(v7709)
  t513 = extract<63:56>(v7735)
  t514 = extract<55:48>(v7735)
  t515 = extract<47:40>(v7735)
  t516 = extract<39:32>(v7735)
  t517 = extract<31:24>(v7735)
  t518 = extract<23:16>(v7735)
  t519 = extract<15:8>(v7735)
  t520 = extract<63:56>(v7748)
  t521 = extract<55:48>(v7748)
  t522 = extract<47:40>(v7748)
  t523 = extract<39:32>(v7748)
  t524 = extract<31:24>(v7748)
  t525 = extract<23:16>(v7748)
  t526 = extract<15:8>(v7748)
  t527 = (v7507 + extract<31:0>(v7547))
  t528 = -(v7774)
  t529 = (v7783 & 0xfffffff)
  t530 = (((0xec + extract<7:0>(v7610)) + (((((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0) & ((v7657 == 1) ? 0x1 : 0x0)) | (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))) - ((((((~(v7541) & ~(v7545)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7677) & ~(v7681)) == 1) ? 0x1 : 0x0)) + (0xec | extract<7:0>(v7610))))
  t531 = zext<?>(v7856)
  t532 = extract<63:56>(v7890)
  t533 = extract<55:48>(v7890)
  t534 = extract<47:40>(v7890)
  t535 = extract<39:32>(v7890)
  t536 = extract<31:24>(v7890)
  t537 = extract<23:16>(v7890)
  t538 = extract<15:8>(v7890)
  t539 = extract<63:56>(v7986)
  t540 = extract<55:48>(v7986)
  t541 = extract<47:40>(v7986)
  t542 = extract<39:32>(v7986)
  t543 = extract<31:24>(v7986)
  t544 = extract<23:16>(v7986)
  t545 = extract<15:8>(v7986)
  t546 = extract<63:56>(v8052)
  t547 = extract<55:48>(v8052)
  t548 = extract<47:40>(v8052)
  t549 = extract<39:32>(v8052)
  t550 = extract<31:24>(v8052)
  t551 = extract<23:16>(v8052)
  t552 = extract<15:8>(v8052)
  t553 = extract<63:56>(v8154)
  t554 = extract<55:48>(v8154)
  t555 = extract<47:40>(v8154)
  t556 = extract<39:32>(v8154)
  t557 = extract<31:24>(v8154)
  t558 = extract<23:16>(v8154)
  t559 = extract<15:8>(v8154)
  t560 = extract<63:56>(v8189)
  t561 = extract<55:48>(v8189)
  t562 = extract<47:40>(v8189)
  t563 = extract<39:32>(v8189)
  t564 = extract<31:24>(v8189)
  t565 = extract<23:16>(v8189)
  t566 = extract<15:8>(v8189)
  t567 = extract<63:56>(v8303)
  t568 = extract<55:48>(v8303)
  t569 = extract<47:40>(v8303)
  t570 = extract<39:32>(v8303)
  t571 = extract<31:24>(v8303)
  t572 = extract<23:16>(v8303)
  t573 = extract<15:8>(v8303)
  t574 = extract<7:0>(v8685)
  t575 = (0x2 * extract<7:0>(v8685))
  t576 = (0x3 * extract<7:0>(v8685))
  t577 = (0x4 * extract<7:0>(v8685))
  t578 = (0x5 * extract<7:0>(v8685))
  t579 = (0x6 * extract<7:0>(v8685))
  t580 = (0x7 * extract<7:0>(v8685))
  t581 = (0x8 * extract<7:0>(v8685))
  t582 = (0x9 * extract<7:0>(v8685))
  t583 = (0xa * extract<7:0>(v8685))
  t584 = (0xb * extract<7:0>(v8685))
  t585 = (0xc * extract<7:0>(v8685))
  t586 = (0xd * extract<7:0>(v8685))
  t587 = (0xe * extract<7:0>(v8685))
  t588 = (0xf * extract<7:0>(v8685))
  t589 = (0x10 * extract<7:0>(v8685))
  t590 = (0x11 * extract<7:0>(v8685))
  t591 = (0x12 * extract<7:0>(v8685))
  t592 = (0x13 * extract<7:0>(v8685))
  t593 = (0x14 * extract<7:0>(v8685))
  t594 = (0x15 * extract<7:0>(v8685))
  t595 = (0x16 * extract<7:0>(v8685))
  t596 = (0x17 * extract<7:0>(v8685))
  t597 = (0x18 * extract<7:0>(v8685))
  t598 = (0x19 * extract<7:0>(v8685))
  t599 = (0x1a * extract<7:0>(v8685))
  t600 = (0x1b * extract<7:0>(v8685))
  t601 = (0x1c * extract<7:0>(v8685))
  t602 = (0x1d * extract<7:0>(v8685))
  t603 = (0x1e * extract<7:0>(v8685))
  t604 = (0x1f * extract<7:0>(v8685))
  t605 = (0x20 * extract<7:0>(v8685))
  t606 = (0x21 * extract<7:0>(v8685))
  t607 = (0x22 * extract<7:0>(v8685))
  t608 = (0x23 * extract<7:0>(v8685))
  t609 = (0x24 * extract<7:0>(v8685))
  t610 = (0x25 * extract<7:0>(v8685))
  t611 = (0x26 * extract<7:0>(v8685))
  t612 = (0x27 * extract<7:0>(v8685))
  t613 = (0x28 * extract<7:0>(v8685))
  t614 = (0x29 * extract<7:0>(v8685))
  t615 = (0x2a * extract<7:0>(v8685))
  t616 = (0x2b * extract<7:0>(v8685))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141623959: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d336cc: mov rbp, rsp
    rbp = v2770;

    // 0x141d336d6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141d336e5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141d3370e: mov r8, rax
    r8 = v2809;

    // 0x141d33711: mov rdx, rax
    rdx = v2809;

    // 0x141d3372d: mov rsi, rcx
    rsi = v2884;

    // 0x141d33737: mov rsi, rdx
    rsi = v2842;

    // 0x141d3373e: mov rdi, rsi
    rdi = v2904;

    // 0x141d33765: mov r10, r9
    r10 = v2960;

    // 0x141d3377e: mov rsi, rcx
    rsi = v2997;

    // 0x141d337db: mov rsi, rcx
    rsi = v3097;

    // 0x141d337de: mov r9, rcx
    r9 = v3097;

    // 0x141d337e7: imul rsi, rcx
    rsi = v3103;

    // 0x141d3380b: mov r14, r10
    r14 = v3156;

    // 0x141d33837: mov rax, r9
    rax = v3101;

    // 0x141d3383d: imul rax, rcx
    rax = v3239;

    // 0x141d33859: mov r14, r10
    r14 = v3288;

    // 0x141d33888: mov rax, r9
    rax = v3101;

    // 0x141d3388e: imul rax, rcx
    rax = v3371;

    // 0x141d338d2: mov rsi, r13
    rsi = v2951;

    // 0x141d338e2: mov rax, r9
    rax = v3101;

    // 0x141d338e8: imul rax, rcx
    rax = v3506;

    // 0x141d338f4: mov r13, rdx
    r13 = v2842;

    // 0x141d3391d: mov r9, rdi
    r9 = v2911;

    // 0x141d3393c: mov rax, rdx
    rax = v3639;

    // 0x141d33942: imul rax, rcx
    rax = v3643;

    // 0x141d33970: mov r11, rcx
    r11 = v3703;

    // 0x141d33977: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141d3397f: mov rdi, r15
    rdi = v3718;

    // 0x141d33989: mov rcx, rdx
    rcx = v3639;

    // 0x141d33996: mov r12, rcx
    r12 = v3743;

    // 0x141d339a9: mov rdx, r12
    rdx = v3774;

    // 0x141d339ac: imul rdx, r11
    rdx = v3782;

    // 0x141d339f1: mov r11, rdi
    r11 = v3722;

    // 0x141d33a22: sub r12, r11
    r12 = v3931;

    // 0x141d33a25: add rsi, r11
    rsi = v3947;

    // 0x141d33a28: mov r11, qword ptr [rbp - 0x50]
    r11 = v2997;

    // 0x141d33a30: add rsi, r12
    rsi = v3967;

    // 0x141d33a52: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x141d33a6c: mov rax, rcx
    rax = v4034;

    // 0x141d33a6f: mov r12, qword ptr [rbp - 0x18]
    r12 = v3703;

    // 0x141d33a73: imul rax, r12
    rax = v4042;

    // 0x141d33a84: mov rbx, r8
    rbx = v4067;

    // 0x141d33aad: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3722;

    // 0x141d33ad4: mov r8, qword ptr [rbp - 0x10]
    r8 = v3029;

    // 0x141d33adc: sub rcx, rdi
    rcx = v4180;

    // 0x141d33adf: add r13, rdi
    r13 = v4207;

    // 0x141d33ae6: add r13, rcx
    r13 = v4229;

    // 0x141d33b03: mov rdi, rdx
    rdi = v4015;

    // 0x141d33b16: imul rcx, r12
    rcx = v4279;

    // 0x141d33b24: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x141d33b48: add rsi, rax
    rsi = v4337;

    // 0x141d33b5c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2673;

    // 0x141d33b63: mov rdi, qword ptr [r8 + 0xf0]
    rdi = v2406;

    // 0x141d33b71: mov rax, rdi
    rax = v4379;

    // 0x141d33b85: mov rcx, rax
    rcx = v4403;

    // 0x141d33b88: mov rsi, rdx
    rsi = v4404;

    // 0x141d33ba5: mov rdi, rdx
    rdi = v4424;

    // 0x141d33ba8: mov rdx, rax
    rdx = v4423;

    // 0x141d33bab: add rdx, rcx
    rdx = v4408;

    // 0x141d33bb0: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x141d33bba: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x141d33bc5: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141d33bd8: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x141d33be0: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x141d33bee: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x141d33c0a: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x141d33c18: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x141d33c26: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141d33c34: mov rax, qword ptr [rbp - 0x48]
    rax = v3069;

    // 0x141d33c38: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2960;

    // 0x141d33c3c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3113;

    // 0x141d33c72: mov rcx, rdx
    rcx = v4432;

    // 0x141d33c79: mov r9, rdx
    r9 = v4432;

    // 0x141d33cb9: mov rax, rdx
    rax = v4432;

    // 0x141d33d25: mov rdx, rax
    rdx = v4980;

    // 0x141d33d2f: mov rax, qword ptr [rbp - 0x20]
    rax = v3722;

    // 0x141d33d56: mov r12, qword ptr [rbp - 0x18]
    r12 = v3703;

    // 0x141d33d5a: imul rcx, r12
    rcx = v5038;

    // 0x141d33d6b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4565;

    // 0x141d33d72: mov r8, rsi
    r8 = v5062;

    // 0x141d33d75: xor r8, rdx
    r8 = t1;

    // 0x141d33d78: imul r8, rdx
    r8 = t2;

    // 0x141d33d7c: mov rcx, r8
    rcx = v5073;

    // 0x141d33d7f: shr rcx, 0x3c
    rcx = t3;

    // 0x141d33d83: mov rdi, r8
    rdi = v5073;

    // 0x141d33d86: shr rdi, 0x20
    rdi = t4;

    // 0x141d33d8a: shr rdi, cl
    rdi = t5;

    // 0x141d33d97: mov r10, rsi
    r10 = v5062;

    // 0x141d33d9a: mov r11, rsi
    r11 = v5062;

    // 0x141d33d9d: xor r10, r9
    r10 = t6;

    // 0x141d33da0: imul r10, r9
    r10 = t7;

    // 0x141d33da4: mov rcx, r10
    rcx = v5115;

    // 0x141d33da7: shr rcx, 0x3c
    rcx = t8;

    // 0x141d33dab: mov rsi, r10
    rsi = v5115;

    // 0x141d33dae: shr rsi, 0x20
    rsi = t9;

    // 0x141d33db2: shr rsi, cl
    rsi = t10;

    // 0x141d33db5: xor rdi, r8
    rdi = t11;

    // 0x141d33db8: imul rdi, rdx
    rdi = t12;

    // 0x141d33dbc: xor rsi, r10
    rsi = t13;

    // 0x141d33dbf: imul rsi, r9
    rsi = t14;

    // 0x141d33dc3: xor rdi, rsi
    rdi = t15;

    // 0x141d33dd0: add rdx, rdi
    rdx = t16;

    // 0x141d33ddd: mov r8, r11
    r8 = v5106;

    // 0x141d33de0: xor r8, rdi
    r8 = t17;

    // 0x141d33de3: imul r8, rdi
    r8 = t18;

    // 0x141d33de7: mov rcx, r8
    rcx = v5194;

    // 0x141d33dea: shr rcx, 0x3c
    rcx = t19;

    // 0x141d33dee: mov r9, r8
    r9 = v5194;

    // 0x141d33df1: shr r9, 0x20
    r9 = t20;

    // 0x141d33df5: shr r9, cl
    r9 = t21;

    // 0x141d33df8: xor r9, r8
    r9 = t22;

    // 0x141d33dfb: imul r9, rdi
    r9 = t23;

    // 0x141d33dff: xor r9, rsi
    r9 = t24;

    // 0x141d33e0c: xor r8, r9
    r8 = t25;

    // 0x141d33e19: mov r9, r11
    r9 = v5106;

    // 0x141d33e1c: xor r9, rdi
    r9 = t26;

    // 0x141d33e1f: imul r9, rdi
    r9 = t27;

    // 0x141d33e23: mov rcx, r9
    rcx = v5261;

    // 0x141d33e26: shr rcx, 0x3c
    rcx = t28;

    // 0x141d33e2a: mov r10, r9
    r10 = v5261;

    // 0x141d33e2d: shr r10, 0x20
    r10 = t29;

    // 0x141d33e31: shr r10, cl
    r10 = t30;

    // 0x141d33e34: xor r10, r9
    r10 = t31;

    // 0x141d33e37: imul r10, rdi
    r10 = t32;

    // 0x141d33e3b: xor r10, rsi
    r10 = t33;

    // 0x141d33e48: xor rcx, r10
    rcx = t34;

    // 0x141d33e4d: or rcx, r8
    rcx = t35;

    // 0x141d33e50: sete dil
    rdi = t36;

    // 0x141d33e5e: mov r9, r11
    r9 = v5106;

    // 0x141d33e61: xor r9, r8
    r9 = t37;

    // 0x141d33e64: imul r9, r8
    r9 = t38;

    // 0x141d33e68: mov rcx, r9
    rcx = v5344;

    // 0x141d33e6b: shr rcx, 0x3c
    rcx = t39;

    // 0x141d33e6f: mov r10, r9
    r10 = v5344;

    // 0x141d33e72: shr r10, 0x20
    r10 = t40;

    // 0x141d33e76: shr r10, cl
    r10 = t41;

    // 0x141d33e79: xor r10, r9
    r10 = t42;

    // 0x141d33e7c: imul r10, r8
    r10 = t43;

    // 0x141d33e80: xor r10, rsi
    r10 = t44;

    // 0x141d33e95: sete cl
    rcx = t45;

    // 0x141d33e98: and ecx, edi
    rcx = t46;

    // 0x141d33e9a: mov r14, rcx
    r14 = v5406;

    // 0x141d33eab: mov rsi, qword ptr [rbp - 8]
    rsi = v4500;

    // 0x141d33eaf: mov r9, rsi
    r9 = v5428;

    // 0x141d33eb2: xor r9, rdi
    r9 = t47;

    // 0x141d33eb5: imul r9, rdi
    r9 = t48;

    // 0x141d33eb9: mov rcx, r9
    rcx = v5439;

    // 0x141d33ebc: shr rcx, 0x3c
    rcx = t49;

    // 0x141d33ec0: mov r8, r9
    r8 = v5439;

    // 0x141d33ec3: shr r8, 0x20
    r8 = t50;

    // 0x141d33ec7: shr r8, cl
    r8 = t51;

    // 0x141d33ed4: mov r11, rsi
    r11 = v5428;

    // 0x141d33ed7: mov rbx, rsi
    rbx = v5428;

    // 0x141d33eda: xor r11, r10
    r11 = t52;

    // 0x141d33edd: imul r11, r10
    r11 = t53;

    // 0x141d33ee1: mov rcx, r11
    rcx = v5481;

    // 0x141d33ee4: shr rcx, 0x3c
    rcx = t54;

    // 0x141d33ee8: mov rsi, r11
    rsi = v5481;

    // 0x141d33eeb: shr rsi, 0x20
    rsi = t55;

    // 0x141d33eef: shr rsi, cl
    rsi = t56;

    // 0x141d33ef2: xor r8, r9
    r8 = t57;

    // 0x141d33ef5: imul r8, rdi
    r8 = t58;

    // 0x141d33ef9: xor rsi, r11
    rsi = t59;

    // 0x141d33efc: imul rsi, r10
    rsi = t60;

    // 0x141d33f00: xor r8, rsi
    r8 = t61;

    // 0x141d33f0d: xor rdi, r8
    rdi = t62;

    // 0x141d33f1a: mov r9, rbx
    r9 = v5472;

    // 0x141d33f1d: xor r9, r8
    r9 = t63;

    // 0x141d33f20: imul r9, r8
    r9 = t64;

    // 0x141d33f24: mov rcx, r9
    rcx = v5559;

    // 0x141d33f27: shr rcx, 0x3c
    rcx = t65;

    // 0x141d33f2b: mov r10, r9
    r10 = v5559;

    // 0x141d33f2e: shr r10, 0x20
    r10 = t66;

    // 0x141d33f32: shr r10, cl
    r10 = t67;

    // 0x141d33f35: xor r10, r9
    r10 = t68;

    // 0x141d33f38: imul r10, r8
    r10 = t69;

    // 0x141d33f3c: xor r10, rsi
    r10 = t70;

    // 0x141d33f49: xor r8, r10
    r8 = t71;

    // 0x141d33f56: mov r10, rbx
    r10 = v5472;

    // 0x141d33f59: xor r10, r9
    r10 = t72;

    // 0x141d33f5c: imul r10, r9
    r10 = t73;

    // 0x141d33f60: mov rcx, r10
    rcx = v5626;

    // 0x141d33f63: shr rcx, 0x3c
    rcx = t74;

    // 0x141d33f67: mov r11, r10
    r11 = v5626;

    // 0x141d33f6a: shr r11, 0x20
    r11 = t75;

    // 0x141d33f6e: shr r11, cl
    r11 = t76;

    // 0x141d33f71: or r8, rdi
    r8 = t77;

    // 0x141d33f74: xor r11, r10
    r11 = t78;

    // 0x141d33f77: imul r11, r9
    r11 = t79;

    // 0x141d33f7b: xor r11, rsi
    r11 = t80;

    // 0x141d33f88: xor rcx, r11
    rcx = t81;

    // 0x141d33f8b: imul rdx, r14
    rdx = t82;

    // 0x141d33f8f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141d33f99: mov r10, r12
    r10 = v5046;

    // 0x141d33fad: sub rdi, rdx
    rdi = t83;

    // 0x141d33fb0: imul rdi, r9
    rdi = v5719;

    // 0x141d33fb4: or rcx, r8
    rcx = t84;

    // 0x141d33fb7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3219;

    // 0x141d33fbb: mov r8, qword ptr [rbp - 0x30]
    r8 = v3247;

    // 0x141d33fbf: mov rcx, qword ptr [r8 + rcx]
    rcx = v4591;

    // 0x141d33fca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3351;

    // 0x141d33fd1: mov r8, qword ptr [rbp - 0x90]
    r8 = v3379;

    // 0x141d33fd8: mov rcx, qword ptr [r8 + rcx]
    rcx = v4591;

    // 0x141d33fe3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3486;

    // 0x141d33fea: mov r8, qword ptr [rbp - 0x80]
    r8 = v3514;

    // 0x141d33fee: mov rcx, qword ptr [r8 + rcx]
    rcx = v4591;

    // 0x141d33ff9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3621;

    // 0x141d33ffd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3651;

    // 0x141d34001: mov rcx, qword ptr [r8 + rcx]
    rcx = v4591;

    // 0x141d34013: mov r8, qword ptr [rbp - 0x60]
    r8 = v3981;

    // 0x141d34017: mov rcx, qword ptr [rcx + r8]
    rcx = v4591;

    // 0x141d34029: mov r11, qword ptr [rcx + r13]
    r11 = v4591;

    // 0x141d34032: sete cl
    rcx = t85;

    // 0x141d34035: and ecx, r10d
    rcx = t86;

    // 0x141d34038: mov r12, rcx
    r12 = v5832;

    // 0x141d34049: mov r9, rbx
    r9 = v5472;

    // 0x141d3404c: xor r9, r8
    r9 = t87;

    // 0x141d3404f: imul r9, r8
    r9 = t88;

    // 0x141d34053: mov rcx, r9
    rcx = v5863;

    // 0x141d34056: shr rcx, 0x3c
    rcx = t89;

    // 0x141d3405a: mov r10, r9
    r10 = v5863;

    // 0x141d3405d: shr r10, 0x20
    r10 = t90;

    // 0x141d34061: shr r10, cl
    r10 = t91;

    // 0x141d34064: xor r10, r9
    r10 = t92;

    // 0x141d34067: imul r10, r8
    r10 = t93;

    // 0x141d3406b: xor r10, rsi
    r10 = t94;

    // 0x141d34075: add rdi, rdx
    rdi = t95;

    // 0x141d34078: mov rcx, r10
    rcx = v5903;

    // 0x141d3407b: sub rcx, rdi
    rcx = t96;

    // 0x141d34088: add r14, rcx
    r14 = t97;

    // 0x141d34095: mov r8, r11
    r8 = v5825;

    // 0x141d3409f: mov rcx, r8
    rcx = v5960;

    // 0x141d340a6: mov rdx, r8
    rdx = v5960;

    // 0x141d340b0: imul r14, r12
    r14 = t98;

    // 0x141d340b4: add r14, rdi
    r14 = t99;

    // 0x141d340c8: mov r8, r11
    r8 = v5825;

    // 0x141d340d2: mov rcx, r8
    rcx = v6023;

    // 0x141d340d9: mov rdi, r8
    rdi = v6023;

    // 0x141d340f7: mov r8, r11
    r8 = v5825;

    // 0x141d340fa: mov r10, r11
    r10 = v5825;

    // 0x141d34104: mov rcx, r8
    rcx = v6083;

    // 0x141d3410b: mov r9, r8
    r9 = v6083;

    // 0x141d34122: mov rbx, rcx
    rbx = v6114;

    // 0x141d34147: mov r11, qword ptr [rbp - 0x10]
    r11 = v3029;

    // 0x141d34158: sub rsi, r14
    rsi = t100;

    // 0x141d34166: mov rcx, rbx
    rcx = v6121;

    // 0x141d34179: mov r9, r10
    r9 = v6074;

    // 0x141d3417c: mov r12, r10
    r12 = v6074;

    // 0x141d3418a: mov rcx, r9
    rcx = v6245;

    // 0x141d34191: mov r10, r9
    r10 = v6245;

    // 0x141d341a5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4349;

    // 0x141d341d4: mov r13, rcx
    r13 = v6329;

    // 0x141d341e5: mov rdx, r12
    rdx = v6225;

    // 0x141d341ef: mov rcx, rdx
    rcx = v6360;

    // 0x141d341f6: mov r8, rdx
    r8 = v6360;

    // 0x141d34211: mov rax, r8
    rax = v6400;

    // 0x141d34214: sub rax, r14
    rax = t101;

    // 0x141d34217: sub rax, rsi
    rax = v6420;

    // 0x141d34224: add r8, rax
    r8 = t102;

    // 0x141d34231: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4578;

    // 0x141d34238: mov rdi, rbx
    rdi = v6448;

    // 0x141d3423b: xor rdi, rdx
    rdi = t103;

    // 0x141d3423e: imul rdi, rdx
    rdi = t104;

    // 0x141d34242: mov rcx, rdi
    rcx = v6459;

    // 0x141d34245: shr rcx, 0x3c
    rcx = t105;

    // 0x141d34249: mov rax, rdi
    rax = v6459;

    // 0x141d3424c: shr rax, 0x20
    rax = t106;

    // 0x141d34250: shr rax, cl
    rax = t107;

    // 0x141d34253: xor rax, rdi
    rax = t108;

    // 0x141d34260: mov r11, rbx
    r11 = v6448;

    // 0x141d34263: xor r11, r10
    r11 = t109;

    // 0x141d34266: imul r11, r10
    r11 = t110;

    // 0x141d3426a: mov rcx, r11
    rcx = v6506;

    // 0x141d3426d: shr rcx, 0x3c
    rcx = t111;

    // 0x141d34271: mov rdi, r11
    rdi = v6506;

    // 0x141d34274: shr rdi, 0x20
    rdi = t112;

    // 0x141d34278: shr rdi, cl
    rdi = t113;

    // 0x141d3427b: imul rax, rdx
    rax = t114;

    // 0x141d3427f: xor rdi, r11
    rdi = t115;

    // 0x141d34282: imul rdi, r10
    rdi = t116;

    // 0x141d34286: xor rdi, rax
    rdi = t117;

    // 0x141d34293: mov r10, rbx
    r10 = v6448;

    // 0x141d34296: mov r12, rbx
    r12 = v6448;

    // 0x141d34299: xor r10, rdx
    r10 = t118;

    // 0x141d3429c: imul r10, rdx
    r10 = t119;

    // 0x141d342a0: mov rcx, r10
    rcx = v6570;

    // 0x141d342a3: shr rcx, 0x3c
    rcx = t120;

    // 0x141d342a7: mov r11, r10
    r11 = v6570;

    // 0x141d342aa: shr r11, 0x20
    r11 = t121;

    // 0x141d342ae: shr r11, cl
    r11 = t122;

    // 0x141d342bb: xor rcx, rdi
    rcx = t123;

    // 0x141d342be: xor r11, r10
    r11 = t124;

    // 0x141d342c1: imul r11, rdx
    r11 = t125;

    // 0x141d342c5: xor r11, rax
    r11 = t126;

    // 0x141d342d2: xor rdi, r11
    rdi = t127;

    // 0x141d342dc: mov r10, qword ptr [rbp - 0x50]
    r10 = v2997;

    // 0x141d342e7: add rdx, r14
    rdx = v5993;

    // 0x141d342f4: sub r13, rdx
    r13 = t128;

    // 0x141d34303: or rdi, rcx
    rdi = t129;

    // 0x141d34306: sete bl
    rbx = t130;

    // 0x141d34316: mov r10, r12
    r10 = v6561;

    // 0x141d34319: xor r10, rdi
    r10 = t131;

    // 0x141d3431c: imul r10, rdi
    r10 = t132;

    // 0x141d34320: mov rcx, r10
    rcx = v6714;

    // 0x141d34323: shr rcx, 0x3c
    rcx = t133;

    // 0x141d34327: mov r11, r10
    r11 = v6714;

    // 0x141d3432a: shr r11, 0x20
    r11 = t134;

    // 0x141d3432e: shr r11, cl
    r11 = t135;

    // 0x141d34331: xor r11, r10
    r11 = t136;

    // 0x141d34334: imul r11, rdi
    r11 = t137;

    // 0x141d34338: xor r11, rax
    r11 = t138;

    // 0x141d3434d: sete dil
    rdi = t139;

    // 0x141d34356: mov rbx, rdi
    rbx = v6777;

    // 0x141d34363: mov r10, r12
    r10 = v6561;

    // 0x141d34366: xor r10, rdi
    r10 = t140;

    // 0x141d34369: imul r10, rdi
    r10 = t141;

    // 0x141d3436d: mov rcx, r10
    rcx = v6797;

    // 0x141d34370: shr rcx, 0x3c
    rcx = t142;

    // 0x141d34374: mov r11, r10
    r11 = v6797;

    // 0x141d34377: shr r11, 0x20
    r11 = t143;

    // 0x141d3437b: shr r11, cl
    r11 = t144;

    // 0x141d3437e: xor r11, r10
    r11 = t145;

    // 0x141d34381: imul r11, rdi
    r11 = t146;

    // 0x141d34385: xor r11, rax
    r11 = t147;

    // 0x141d3438c: mov rax, r11
    rax = v6837;

    // 0x141d3438f: sub rax, r14
    rax = t148;

    // 0x141d34392: sub rax, rsi
    rax = v6857;

    // 0x141d34395: sub rax, r8
    rax = v6865;

    // 0x141d34398: sub rax, r13
    rax = v6873;

    // 0x141d343a5: add rcx, rax
    rcx = t149;

    // 0x141d343a8: add rdx, qword ptr [rbp - 0xf8]
    rdx = t150;

    // 0x141d343af: add rdx, r13
    rdx = v6899;

    // 0x141d343bc: add rax, rdx
    rax = t151;

    // 0x141d343c3: add rax, rcx
    rax = v6917;

    // 0x141d343ca: mov rsi, r15
    rsi = v5693;

    // 0x141d343d5: mov r11, qword ptr [rbp - 0x70]
    r11 = v5810;

    // 0x141d343d9: mov rax, r11
    rax = v6967;

    // 0x141d343df: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4461;

    // 0x141d343e6: sub r12, rax
    r12 = t152;

    // 0x141d343e9: mov r15, qword ptr [rbp - 0x40]
    r15 = v5406;

    // 0x141d343ed: mov rcx, r15
    rcx = v6988;

    // 0x141d343f0: imul rcx, r12
    rcx = t153;

    // 0x141d343f4: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4513;

    // 0x141d343fb: mov rdx, rdi
    rdx = v6996;

    // 0x141d343fe: sub rdx, rax
    rdx = t154;

    // 0x141d34401: add rax, rcx
    rax = t155;

    // 0x141d34404: sub rdx, rcx
    rdx = t156;

    // 0x141d34407: sub r12, rcx
    r12 = t157;

    // 0x141d3440a: mov r10, qword ptr [rbp - 0x18]
    r10 = v5832;

    // 0x141d3440e: mov rcx, r10
    rcx = v7032;

    // 0x141d34411: mov r8, qword ptr [rbp - 0x48]
    r8 = v5699;

    // 0x141d34415: or rcx, r8
    rcx = t158;

    // 0x141d3441f: imul rdx, rcx
    rdx = t159;

    // 0x141d34423: add rax, rdx
    rax = t160;

    // 0x141d34426: sub r12, rdx
    r12 = t161;

    // 0x141d34429: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6329;

    // 0x141d3442d: mov r14, rbx
    r14 = v6784;

    // 0x141d34434: or rcx, rbx
    rcx = v6784;

    // 0x141d34437: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6670;

    // 0x141d3443b: mov r13, rbx
    r13 = v7098;

    // 0x141d3443e: or r13, qword ptr [rbp - 0x20]
    r13 = v6193;

    // 0x141d34442: mov rdx, rcx
    rdx = v7091;

    // 0x141d34445: or rdx, r13
    rdx = v7102;

    // 0x141d3444c: add r12, rax
    r12 = v7060;

    // 0x141d3444f: or r13, r8
    r13 = v7036;

    // 0x141d34452: or r13, r10
    r13 = t162;

    // 0x141d34455: or r13, rcx
    r13 = v7137;

    // 0x141d3445c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4552;

    // 0x141d34463: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4474;

    // 0x141d3446a: sub rcx, rax
    rcx = t163;

    // 0x141d3446d: mov rdx, r13
    rdx = v7144;

    // 0x141d34470: or rdx, r15
    rdx = t164;

    // 0x141d3447a: imul rcx, rdx
    rcx = t165;

    // 0x141d3447e: add rcx, rax
    rcx = t166;

    // 0x141d34488: mov r8, qword ptr [rbp - 0x28]
    r8 = v4487;

    // 0x141d3448c: mov r10, qword ptr [rbp - 0x78]
    r10 = v5793;

    // 0x141d34493: mov rax, r14
    rax = v7078;

    // 0x141d34496: or rax, rbx
    rax = v7098;

    // 0x141d34499: mov rbx, rax
    rbx = v7227;

    // 0x141d344a4: mov dl, byte ptr [rbp - 0xb0]
    rdx = t167;

    // 0x141d344b0: setne cl
    rcx = t168;

    // 0x141d344b3: or cl, dl
    rcx = t168;

    // 0x141d344b5: and cl, al
    rcx = t168;

    // 0x141d344ba: or rcx, rbx
    rcx = v7283;

    // 0x141d344bd: mov rax, r8
    rax = v7217;

    // 0x141d344c0: imul rax, rcx
    rax = v7292;

    // 0x141d344c4: mov rdx, rcx
    rdx = v7285;

    // 0x141d344ce: mov rax, rdi
    rax = v6996;

    // 0x141d344d1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5776;

    // 0x141d344d8: sub rax, rcx
    rax = t169;

    // 0x141d344db: imul rax, rdx
    rax = v7323;

    // 0x141d344df: add rax, rcx
    rax = t170;

    // 0x141d344fb: imul r10, rdx
    r10 = v7356;

    // 0x141d3450d: mov rsi, r11
    rsi = v6967;

    // 0x141d34512: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4565;

    // 0x141d34519: or eax, ecx
    rax = t171;

    // 0x141d3451b: lea r9d, [r11 + rcx]
    r9 = t172;

    // 0x141d3451f: mov r8d, r9d
    r8 = t172;

    // 0x141d34522: sub r9d, eax
    r9 = t173;

    // 0x141d34525: mov rax, qword ptr [rbp - 8]
    rax = v4500;

    // 0x141d34529: sub rax, r11
    rax = t174;

    // 0x141d3452c: imul rax, rdx
    rax = v7413;

    // 0x141d34530: add rax, r11
    rax = t175;

    // 0x141d3453c: mov eax, ecx
    rax = t176;

    // 0x141d3453e: and eax, edx
    rax = t177;

    // 0x141d34540: and r8d, edx
    r8 = t178;

    // 0x141d34543: and r9d, edx
    r9 = t179;

    // 0x141d34546: mov rbx, r11
    rbx = v6967;

    // 0x141d3454d: mov r15, rcx
    r15 = v7387;

    // 0x141d34550: mov r14, rcx
    r14 = v7387;

    // 0x141d34553: shr r15, 0x1c
    r15 = t180;

    // 0x141d34557: mov r11d, r15d
    r11 = t181;

    // 0x141d3455a: and r11d, edx
    r11 = t182;

    // 0x141d3455d: lea edi, [rbx + r15]
    rdi = t183;

    // 0x141d34561: or r15d, ebx
    r15 = t184;

    // 0x141d34569: seta cl
    rcx = t185;

    // 0x141d34571: seta al
    rax = t186;

    // 0x141d34574: add edi, ecx
    rdi = t187;

    // 0x141d34576: mov r8d, edi
    r8 = t187;

    // 0x141d34579: and r8d, edx
    r8 = t188;

    // 0x141d3457c: sub edi, r15d
    rdi = t189;

    // 0x141d3457f: sub edi, eax
    rdi = t190;

    // 0x141d34581: and edx, edi
    rdx = t191;

    // 0x141d34583: shl rdi, 0x1c
    rdi = t192;

    // 0x141d34587: or r9, rdi
    r9 = t193;

    // 0x141d3458a: mov rdi, r14
    rdi = v7484;

    // 0x141d3458d: shr rdi, 0x38
    rdi = t194;

    // 0x141d34598: or r14b, dil
    r14 = t195;

    // 0x141d3459e: seta r11b
    r11 = t196;

    // 0x141d345a2: add ebx, ecx
    rbx = t197;

    // 0x141d345aa: sete bl
    rbx = t198;

    // 0x141d345ad: and cl, bl
    rcx = t199;

    // 0x141d345af: or cl, r11b
    rcx = t200;

    // 0x141d345b5: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2673;

    // 0x141d345bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6929;

    // 0x141d345c7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7194;

    // 0x141d345d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7300;

    // 0x141d345da: mov rdx, qword ptr [rbp - 8]
    rdx = v7425;

    // 0x141d345e2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7335;

    // 0x141d345f7: seta dl
    rdx = t201;

    // 0x141d345fa: add r15d, eax
    r15 = t202;

    // 0x141d345fd: neg r15d
    r15 = t203;

    // 0x141d34607: sete bl
    rbx = t204;

    // 0x141d3460a: add sil, dil
    rsi = t205;

    // 0x141d3460d: add sil, cl
    rsi = t206;

    // 0x141d34610: and al, bl
    rax = t207;

    // 0x141d34612: or al, dl
    rax = t208;

    // 0x141d34614: add al, r14b
    rax = t209;

    // 0x141d34617: sub sil, al
    rsi = t210;

    // 0x141d34624: and rax, r9
    rax = t211;

    // 0x141d34627: movzx ecx, sil
    rcx = t212;

    // 0x141d3462b: shl rcx, 0x38
    rcx = t213;

    // 0x141d3462f: or rax, rcx
    rax = t214;

    // 0x141d34632: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4526;

    // 0x141d34639: sub rcx, rax
    rcx = t215;

    // 0x141d3463c: mov r9, qword ptr [rbp - 0x108]
    r9 = v7172;

    // 0x141d34643: imul rcx, r9
    rcx = t216;

    // 0x141d34647: add rcx, rax
    rcx = t217;

    // 0x141d34651: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4379;

    // 0x141d34658: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4980;

    // 0x141d3465f: sub rsi, rdx
    rsi = v7911;

    // 0x141d34662: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7038;

    // 0x141d34669: imul rsi, rdi
    rsi = t218;

    // 0x141d3466d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6193;

    // 0x141d34671: mov r10, qword ptr [rbp - 0x38]
    r10 = v6329;

    // 0x141d34675: or r8, r10
    r8 = v7929;

    // 0x141d34686: sub rcx, rsi
    rcx = t219;

    // 0x141d3468d: add rcx, rsi
    rcx = v7923;

    // 0x141d34690: add rdx, rcx
    rdx = v7956;

    // 0x141d34693: neg rcx
    rcx = t220;

    // 0x141d34696: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7227;

    // 0x141d3469e: add rcx, rdx
    rcx = v7964;

    // 0x141d346b2: imul rcx, r13
    rcx = t221;

    // 0x141d346c0: add rdx, rcx
    rdx = t222;

    // 0x141d346d2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4552;

    // 0x141d346d9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5742;

    // 0x141d346e0: sub rcx, rdx
    rcx = t223;

    // 0x141d346e3: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v8040;

    // 0x141d346eb: add rcx, rdx
    rcx = t224;

    // 0x141d346f5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5406;

    // 0x141d346f9: mov rsi, rdi
    rsi = v7921;

    // 0x141d346fc: or rsi, r14
    rsi = t225;

    // 0x141d346ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4565;

    // 0x141d34706: sub rcx, rax
    rcx = t226;

    // 0x141d34709: imul rsi, rcx
    rsi = t227;

    // 0x141d3470d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5759;

    // 0x141d34714: sub rdx, rax
    rdx = t228;

    // 0x141d34717: add rax, rsi
    rax = t229;

    // 0x141d3471a: sub rdx, rsi
    rdx = t230;

    // 0x141d3471d: sub rcx, rsi
    rcx = t231;

    // 0x141d34724: add rax, rdx
    rax = v8106;

    // 0x141d34727: sub rcx, rdx
    rcx = v8122;

    // 0x141d3472e: add rcx, rax
    rcx = v8134;

    // 0x141d34738: mov rax, qword ptr [rbp - 0xd8]
    rax = v4578;

    // 0x141d3473f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6074;

    // 0x141d34743: sub rax, rcx
    rax = t232;

    // 0x141d34746: imul rax, r9
    rax = t233;

    // 0x141d3474a: add rax, rcx
    rax = t234;

    // 0x141d34754: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4448;

    // 0x141d3475b: mov rax, qword ptr [rbp - 0x90]
    rax = v5903;

    // 0x141d34762: add rax, rdi
    rax = t235;

    // 0x141d34765: sub rcx, rax
    rcx = t236;

    // 0x141d34768: mov r9, rax
    r9 = v8212;

    // 0x141d34775: add rax, rcx
    rax = t237;

    // 0x141d34786: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2805;

    // 0x141d34790: sub rcx, r9
    rcx = t238;

    // 0x141d34793: sub rcx, rax
    rcx = v8255;

    // 0x141d347a0: add rdx, rcx
    rdx = t239;

    // 0x141d347a3: add rax, r9
    rax = v8228;

    // 0x141d347b0: add rcx, rax
    rcx = t240;

    // 0x141d347b7: add rcx, rdx
    rcx = v8291;

    // 0x141d347ce: mov r9, qword ptr [rbp - 0x120]
    r9 = v3718;

    // 0x141d347d8: mov rdx, rdi
    rdx = v8333;

    // 0x141d347fd: sub rdx, rsi
    rdx = v8353;

    // 0x141d3480d: add rdi, qword ptr [rbp - 0x50]
    rdi = t241;

    // 0x141d34816: add rsi, rax
    rsi = v8324;

    // 0x141d34826: add rax, rdi
    rax = v8415;

    // 0x141d34845: add rcx, rax
    rcx = v8345;

    // 0x141d34859: imul rax, r14
    rax = t242;

    // 0x141d34867: imul rdx, r14
    rdx = t243;

    // 0x141d34875: add rcx, rdx
    rcx = t244;

    // 0x141d34878: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8489;

    // 0x141d3487d: sub rdx, rcx
    rdx = t245;

    // 0x141d3488a: add rsi, rdx
    rsi = t246;

    // 0x141d3488d: imul rsi, qword ptr [rbp - 0x18]
    rsi = t247;

    // 0x141d34892: sub rdx, rsi
    rdx = t248;

    // 0x141d3489f: add rdi, rdx
    rdi = t249;

    // 0x141d348a6: sub rdx, rdi
    rdx = v8523;

    // 0x141d348b3: add r8, rdx
    r8 = t250;

    // 0x141d348ba: add rax, r9
    rax = t251;

    // 0x141d348bd: add rax, rcx
    rax = t252;

    // 0x141d348c0: add rax, rsi
    rax = t253;

    // 0x141d348c3: add rax, rdi
    rax = v8583;

    // 0x141d348c6: add rax, r8
    rax = v8591;

    // 0x141d348d3: add rcx, rax
    rcx = t254;

    // 0x141d348d6: add rcx, qword ptr [rbp - 0x10]
    rcx = t255;

    // 0x141d348da: mov r12, r11
    r12 = v7683;

    // 0x141d348e4: pop rbp
    rbp = v2057;

    // 0x14041a14e: mov rsp, r12
    rsp = v8625;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7122;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7709;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7722;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7735;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7748;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7890;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7986;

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
    r10 = v8021;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8052;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8154;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8189;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041a15e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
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
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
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
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x14040771b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14162396a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14162397b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d336cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d336de: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141d33704: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x7187000;

    // 0x141d3371d: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x6667cd8;

    // 0x141d33722: cmp r9d, 0x50
    *(bytes<0>*)<sym> = 0x7187000;

    // 0x141d33743: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6667cd8;

    // 0x141d33768: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2960;

    // 0x141d33778: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0fe85a95eb1d42c;

    // 0x141d33781: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2997;

    // 0x141d33791: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf2cb282969d2b7fc;

    // 0x141d33797: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x141d337a5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf2cb282969d2b7fb;

    // 0x141d337cb: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3069;

    // 0x141d337eb: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3113;

    // 0x141d33800: cmp r15d, 0x58
    *(bytes<0>*)<sym> = 0x7187000;

    // 0x141d33818: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6667cd8;

    // 0x141d33833: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3219;

    // 0x141d33841: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3247;

    // 0x141d3384e: cmp r15d, 0x60
    *(bytes<0>*)<sym> = 0x7187000;

    // 0x141d33866: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6667cd8;

    // 0x141d33881: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3351;

    // 0x141d33892: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3379;

    // 0x141d338a9: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x68;

    // 0x141d338c2: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d338db: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3486;

    // 0x141d338ec: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3514;

    // 0x141d338ff: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x70;

    // 0x141d33915: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33931: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3621;

    // 0x141d33946: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3651;

    // 0x141d33954: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x40;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0x7a;
    *(uint8_t*)0x7fff001fed7c = 0x27;
    *(uint8_t*)0x7fff001fed7b = 0x35;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0xf6;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141d3396a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc355eb1f8e6618e;

    // 0x141d33973: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3703;

    // 0x141d33985: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3722;

    // 0x141d3398f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141d339b4: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0xab;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x33;
    *(uint8_t*)0x7fff001fed04 = 0xe6;
    *(uint8_t*)0x7fff001fed03 = 0xc7;
    *(uint8_t*)0x7fff001fed02 = 0x18;
    *(uint8_t*)0x7fff001fed01 = 0x70;
    *(uint64_t*)0x7fff001fed00 = v3531;

    // 0x141d339c3: cmp r14d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x78;

    // 0x141d339da: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33a33: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3981;

    // 0x141d33a7a: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x7187000;

    // 0x141d33a90: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6667cd8;

    // 0x141d33aca: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3718;

    // 0x141d33b4b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4349;

    // 0x141d33b6a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4379;

    // 0x141d33bb3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xf3;
    *(uint8_t*)0x7fff001fed3e = 0x8c;
    *(uint8_t*)0x7fff001fed3d = 0xa1;
    *(uint8_t*)0x7fff001fed3c = 0x4c;
    *(uint8_t*)0x7fff001fed3b = 0xc2;
    *(uint8_t*)0x7fff001fed3a = 0x31;
    *(uint8_t*)0x7fff001fed39 = 0xda;
    *(uint64_t*)0x7fff001fed38 = v4448;

    // 0x141d33bbe: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v4461;

    // 0x141d33bc9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t347;
    *(uint8_t*)0x7fff001fed66 = t348;
    *(uint8_t*)0x7fff001fed65 = t349;
    *(uint8_t*)0x7fff001fed64 = t350;
    *(uint8_t*)0x7fff001fed63 = t351;
    *(uint8_t*)0x7fff001fed62 = t352;
    *(uint8_t*)0x7fff001fed61 = t353;
    *(uint64_t*)0x7fff001fed60 = v4474;

    // 0x141d33bd4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4487;

    // 0x141d33bdc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t354;
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2d = t356;
    *(uint8_t*)0x7fff001fee2c = t357;
    *(uint8_t*)0x7fff001fee2b = t358;
    *(uint8_t*)0x7fff001fee2a = t359;
    *(uint8_t*)0x7fff001fee29 = t360;
    *(uint64_t*)0x7fff001fee28 = v4500;

    // 0x141d33be7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t361;
    *(uint8_t*)0x7fff001fed6e = t362;
    *(uint8_t*)0x7fff001fed6d = t363;
    *(uint8_t*)0x7fff001fed6c = t364;
    *(uint8_t*)0x7fff001fed6b = t365;
    *(uint8_t*)0x7fff001fed6a = t366;
    *(uint8_t*)0x7fff001fed69 = t367;
    *(uint64_t*)0x7fff001fed68 = v4513;

    // 0x141d33bf5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t368;
    *(uint8_t*)0x7fff001fed0e = t369;
    *(uint8_t*)0x7fff001fed0d = t370;
    *(uint8_t*)0x7fff001fed0c = t371;
    *(uint8_t*)0x7fff001fed0b = t372;
    *(uint8_t*)0x7fff001fed0a = t373;
    *(uint8_t*)0x7fff001fed09 = t374;
    *(uint64_t*)0x7fff001fed08 = v4526;

    // 0x141d33c03: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4539;

    // 0x141d33c11: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v4552;

    // 0x141d33c1f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t382;
    *(uint8_t*)0x7fff001fed76 = t383;
    *(uint8_t*)0x7fff001fed75 = t384;
    *(uint8_t*)0x7fff001fed74 = t385;
    *(uint8_t*)0x7fff001fed73 = t386;
    *(uint8_t*)0x7fff001fed72 = t387;
    *(uint8_t*)0x7fff001fed71 = t388;
    *(uint64_t*)0x7fff001fed70 = v4565;

    // 0x141d33c2d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v4578;

    // 0x141d33c43: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed37 = 0xec;
    *(uint8_t*)0x7fff001fed36 = 0xe6;
    *(uint8_t*)0x7fff001fed35 = 0xab;
    *(uint8_t*)0x7fff001fed34 = 0x9e;
    *(uint8_t*)0x7fff001fed33 = 0x1c;
    *(uint8_t*)0x7fff001fed32 = 0xec;
    *(uint8_t*)0x7fff001fed31 = 0xcc;
    *(uint64_t*)0x7fff001fed30 = v4591;

    // 0x141d33c89: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33c92: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33cd1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33cde: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33cee: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33cfc: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d33d28: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xfe;
    *(uint8_t*)0x7fff001fed8e = 0x35;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0x3f;
    *(uint8_t*)0x7fff001fed8b = 0x51;
    *(uint8_t*)0x7fff001fed8a = 0xdf;
    *(uint8_t*)0x7fff001fed89 = 0x71;
    *(uint64_t*)0x7fff001fed88 = v4980;

    // 0x141d33e8d: cmp r10, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x141d33e98: and ecx, edi
    *(bytes<0>*)<sym> = t397;

    // 0x141d33e9d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t398;
    *(uint8_t*)0x7fff001fedf6 = t399;
    *(uint8_t*)0x7fff001fedf5 = t400;
    *(uint8_t*)0x7fff001fedf4 = t401;
    *(uint8_t*)0x7fff001fedf3 = t402;
    *(uint8_t*)0x7fff001fedf2 = t403;
    *(uint8_t*)0x7fff001fedf1 = t404;
    *(uint64_t*)0x7fff001fedf0 = v5406;

    // 0x141d33f9f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5699;

    // 0x141d33fc3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xec;
    *(uint8_t*)0x7fff001fed1e = 0xe6;
    *(uint8_t*)0x7fff001fed1d = 0xab;
    *(uint8_t*)0x7fff001fed1c = 0x9e;
    *(uint8_t*)0x7fff001fed1b = 0x1c;
    *(uint8_t*)0x7fff001fed1a = 0xec;
    *(uint8_t*)0x7fff001fed19 = 0xcc;
    *(uint64_t*)0x7fff001fed18 = v5742;

    // 0x141d33fdc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xec;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xab;
    *(uint8_t*)0x7fff001fed9c = 0x9e;
    *(uint8_t*)0x7fff001fed9b = 0x1c;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v5759;

    // 0x141d33ff2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0xe6;
    *(uint8_t*)0x7fff001fed25 = 0xab;
    *(uint8_t*)0x7fff001fed24 = 0x9e;
    *(uint8_t*)0x7fff001fed23 = 0x1c;
    *(uint8_t*)0x7fff001fed22 = 0xec;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v5776;

    // 0x141d34005: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xec;
    *(uint8_t*)0x7fff001fedbe = 0xe6;
    *(uint8_t*)0x7fff001fedbd = 0xab;
    *(uint8_t*)0x7fff001fedbc = 0x9e;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v5793;

    // 0x141d3401b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xec;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0xab;
    *(uint8_t*)0x7fff001fedc4 = 0x9e;
    *(uint8_t*)0x7fff001fedc3 = 0x1c;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0xcc;
    *(uint64_t*)0x7fff001fedc0 = v5810;

    // 0x141d34035: and ecx, r10d
    *(bytes<0>*)<sym> = t405;

    // 0x141d3403b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v5832;

    // 0x141d3406e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t413;
    *(uint8_t*)0x7fff001feda6 = t414;
    *(uint8_t*)0x7fff001feda5 = t415;
    *(uint8_t*)0x7fff001feda4 = t416;
    *(uint8_t*)0x7fff001feda3 = t417;
    *(uint8_t*)0x7fff001feda2 = t418;
    *(uint8_t*)0x7fff001feda1 = t419;
    *(uint64_t*)0x7fff001feda0 = v5903;

    // 0x141d34125: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6114;

    // 0x141d34140: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0x25;
    *(uint8_t*)0x7fff001fedd5 = 0xa7;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0x95;
    *(uint8_t*)0x7fff001fedd1 = 0xd7;
    *(uint64_t*)0x7fff001fedd0 = v6154;

    // 0x141d3415e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6193;

    // 0x141d3417f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xec;
    *(uint8_t*)0x7fff001fedb6 = 0xe6;
    *(uint8_t*)0x7fff001fedb5 = 0xab;
    *(uint8_t*)0x7fff001fedb4 = 0x9e;
    *(uint8_t*)0x7fff001fedb3 = 0x1c;
    *(uint8_t*)0x7fff001fedb2 = 0xec;
    *(uint8_t*)0x7fff001fedb1 = 0xcc;
    *(uint64_t*)0x7fff001fedb0 = v6074;

    // 0x141d341a9: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5052;

    // 0x141d341d7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6329;

    // 0x141d3420a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x5a;
    *(uint8_t*)0x7fff001fedae = 0x73;
    *(uint8_t*)0x7fff001fedad = 0xe0;
    *(uint8_t*)0x7fff001fedac = 0x4a;
    *(uint8_t*)0x7fff001fedab = 0x47;
    *(uint8_t*)0x7fff001fedaa = 0xe2;
    *(uint8_t*)0x7fff001feda9 = 0x4d;
    *(uint64_t*)0x7fff001feda8 = v6400;

    // 0x141d342fb: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6670;

    // 0x141d34345: cmp r11, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x141d34388: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v6837;

    // 0x141d343c6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
    *(uint64_t*)0x7fff001fee20 = v6929;

    // 0x141d34418: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t435;
    *(uint8_t*)0x7fff001fed96 = t436;
    *(uint8_t*)0x7fff001fed95 = t437;
    *(uint8_t*)0x7fff001fed94 = t438;
    *(uint8_t*)0x7fff001fed93 = t439;
    *(uint8_t*)0x7fff001fed92 = t440;
    *(uint8_t*)0x7fff001fed91 = t441;
    *(uint64_t*)0x7fff001fed90 = v7038;

    // 0x141d34430: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6784;

    // 0x141d34473: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v7172;

    // 0x141d34481: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v7194;

    // 0x141d3449c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7227;

    // 0x141d344ca: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v7300;

    // 0x141d344e2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t456;
    *(uint8_t*)0x7fff001fed6e = t457;
    *(uint8_t*)0x7fff001fed6d = t458;
    *(uint8_t*)0x7fff001fed6c = t459;
    *(uint8_t*)0x7fff001fed6b = t460;
    *(uint8_t*)0x7fff001fed6a = t461;
    *(uint8_t*)0x7fff001fed69 = t462;
    *(uint64_t*)0x7fff001fed68 = v7335;

    // 0x141d344ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7298;

    // 0x141d34519: or eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x141d3451b: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x141d34522: sub r9d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x141d34533: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t466;
    *(uint8_t*)0x7fff001fee2e = t467;
    *(uint8_t*)0x7fff001fee2d = t468;
    *(uint8_t*)0x7fff001fee2c = t469;
    *(uint8_t*)0x7fff001fee2b = t470;
    *(uint8_t*)0x7fff001fee2a = t471;
    *(uint8_t*)0x7fff001fee29 = t472;
    *(uint64_t*)0x7fff001fee28 = v7425;

    // 0x141d3453c: mov eax, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x141d3453e: and eax, edx
    *(bytes<0>*)<sym> = t474;

    // 0x141d34540: and r8d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x141d34543: and r9d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x141d34557: mov r11d, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x141d3455a: and r11d, edx
    *(bytes<0>*)<sym> = t478;

    // 0x141d3455d: lea edi, [rbx + r15]
    *(bytes<0>*)<sym> = t479;

    // 0x141d34561: or r15d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x141d34566: cmp eax, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x141d3456e: cmp r9d, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x141d34574: add edi, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x141d34579: and r8d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x141d3457c: sub edi, r15d
    *(bytes<0>*)<sym> = t485;

    // 0x141d3457f: sub edi, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141d34581: and edx, edi
    *(bytes<0>*)<sym> = t487;

    // 0x141d3459b: cmp r11d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x141d345a2: add ebx, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x141d345a4: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t490;

    // 0x141d345b2: cmp edx, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x141d345c0: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v7685;

    // 0x141d345c3: mov qword ptr [r11 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v7122;

    // 0x141d345ce: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v7709;

    // 0x141d345d6: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7722;

    // 0x141d345de: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t513;
    *(uint8_t*)0x7fff001fee96 = t514;
    *(uint8_t*)0x7fff001fee95 = t515;
    *(uint8_t*)0x7fff001fee94 = t516;
    *(uint8_t*)0x7fff001fee93 = t517;
    *(uint8_t*)0x7fff001fee92 = t518;
    *(uint8_t*)0x7fff001fee91 = t519;
    *(uint64_t*)0x7fff001fee90 = v7735;

    // 0x141d345e9: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t520;
    *(uint8_t*)0x7fff001feece = t521;
    *(uint8_t*)0x7fff001feecd = t522;
    *(uint8_t*)0x7fff001feecc = t523;
    *(uint8_t*)0x7fff001feecb = t524;
    *(uint8_t*)0x7fff001feeca = t525;
    *(uint8_t*)0x7fff001feec9 = t526;
    *(uint64_t*)0x7fff001feec8 = v7748;

    // 0x141d345f0: mov qword ptr [r11 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7375;

    // 0x141d345fa: add r15d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x141d345fd: neg r15d
    *(bytes<0>*)<sym> = t528;

    // 0x141d34600: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t529;

    // 0x141d34627: movzx ecx, sil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x141d3464a: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t532;
    *(uint8_t*)0x7fff001fef2e = t533;
    *(uint8_t*)0x7fff001fef2d = t534;
    *(uint8_t*)0x7fff001fef2c = t535;
    *(uint8_t*)0x7fff001fef2b = t536;
    *(uint8_t*)0x7fff001fef2a = t537;
    *(uint8_t*)0x7fff001fef29 = t538;
    *(uint64_t*)0x7fff001fef28 = v7890;

    // 0x141d346a1: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v7986;

    // 0x141d346cb: mov qword ptr [r11 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8021;

    // 0x141d346ee: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t546;
    *(uint8_t*)0x7fff001fef96 = t547;
    *(uint8_t*)0x7fff001fef95 = t548;
    *(uint8_t*)0x7fff001fef94 = t549;
    *(uint8_t*)0x7fff001fef93 = t550;
    *(uint8_t*)0x7fff001fef92 = t551;
    *(uint8_t*)0x7fff001fef91 = t552;
    *(uint64_t*)0x7fff001fef90 = v8052;

    // 0x141d34731: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t553;
    *(uint8_t*)0x7fff001fef9e = t554;
    *(uint8_t*)0x7fff001fef9d = t555;
    *(uint8_t*)0x7fff001fef9c = t556;
    *(uint8_t*)0x7fff001fef9b = t557;
    *(uint8_t*)0x7fff001fef9a = t558;
    *(uint8_t*)0x7fff001fef99 = t559;
    *(uint64_t*)0x7fff001fef98 = v8154;

    // 0x141d3474d: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v8189;

    // 0x141d347ba: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t567;
    *(uint8_t*)0x7fff001fefde = t568;
    *(uint8_t*)0x7fff001fefdd = t569;
    *(uint8_t*)0x7fff001fefdc = t570;
    *(uint8_t*)0x7fff001fefdb = t571;
    *(uint8_t*)0x7fff001fefda = t572;
    *(uint8_t*)0x7fff001fefd9 = t573;
    *(uint64_t*)0x7fff001fefd8 = v8303;

    // 0x141d34829: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x1d;
    *(uint8_t*)0x7fff001fefe6 = 0x29;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0x5e;
    *(uint8_t*)0x7fff001fefe3 = 0x95;
    *(uint8_t*)0x7fff001fefe2 = 0x63;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v8423;

    // 0x141d34848: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x6d;
    *(uint64_t*)0x7fff001fefe8 = v8456;

    // 0x14041a151: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x14041a156;

    // 0x14041a15e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x14041a162;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t574;
    *(uint8_t*)0xfe35733f51df717f = t574;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t575;
    *(uint8_t*)0xfe35733f51df717f = t575;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t576;
    *(uint8_t*)0xfe35733f51df717f = t576;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t577;
    *(uint8_t*)0xfe35733f51df717f = t577;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t578;
    *(uint8_t*)0xfe35733f51df717f = t578;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t579;
    *(uint8_t*)0xfe35733f51df717f = t579;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t580;
    *(uint8_t*)0xfe35733f51df717f = t580;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t581;
    *(uint8_t*)0xfe35733f51df717f = t581;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t582;
    *(uint8_t*)0xfe35733f51df717f = t582;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t583;
    *(uint8_t*)0xfe35733f51df717f = t583;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t584;
    *(uint8_t*)0xfe35733f51df717f = t584;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t585;
    *(uint8_t*)0xfe35733f51df717f = t585;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t586;
    *(uint8_t*)0xfe35733f51df717f = t586;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t587;
    *(uint8_t*)0xfe35733f51df717f = t587;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t588;
    *(uint8_t*)0xfe35733f51df717f = t588;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t589;
    *(uint8_t*)0xfe35733f51df717f = t589;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t590;
    *(uint8_t*)0xfe35733f51df717f = t590;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t591;
    *(uint8_t*)0xfe35733f51df717f = t591;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t592;
    *(uint8_t*)0xfe35733f51df717f = t592;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t593;
    *(uint8_t*)0xfe35733f51df717f = t593;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t594;
    *(uint8_t*)0xfe35733f51df717f = t594;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t595;
    *(uint8_t*)0xfe35733f51df717f = t595;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t596;
    *(uint8_t*)0xfe35733f51df717f = t596;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t597;
    *(uint8_t*)0xfe35733f51df717f = t597;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t598;
    *(uint8_t*)0xfe35733f51df717f = t598;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t599;
    *(uint8_t*)0xfe35733f51df717f = t599;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t600;
    *(uint8_t*)0xfe35733f51df717f = t600;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t601;
    *(uint8_t*)0xfe35733f51df717f = t601;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t602;
    *(uint8_t*)0xfe35733f51df717f = t602;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t603;
    *(uint8_t*)0xfe35733f51df717f = t603;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t604;
    *(uint8_t*)0xfe35733f51df717f = t604;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t605;
    *(uint8_t*)0xfe35733f51df717f = t605;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t606;
    *(uint8_t*)0xfe35733f51df717f = t606;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t607;
    *(uint8_t*)0xfe35733f51df717f = t607;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t608;
    *(uint8_t*)0xfe35733f51df717f = t608;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t609;
    *(uint8_t*)0xfe35733f51df717f = t609;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t610;
    *(uint8_t*)0xfe35733f51df717f = t610;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t611;
    *(uint8_t*)0xfe35733f51df717f = t611;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t612;
    *(uint8_t*)0xfe35733f51df717f = t612;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t613;
    *(uint8_t*)0xfe35733f51df717f = t613;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t614;
    *(uint8_t*)0xfe35733f51df717f = t614;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t615;
    *(uint8_t*)0xfe35733f51df717f = t615;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t616;
    *(uint8_t*)0xfe35733f51df717f = t616;
```
