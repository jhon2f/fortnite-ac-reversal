# Devirtualized pseudocode — chain bdll_1803c5f46

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5f46` |
| seed | `0x23dac71a07f071f` |
| insns_emulated | `3977` |
| expected_insns | `1241` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b31` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1205 |
| raw mem_writes | 6751 |
| stmts after lifting | 2834 |
| constant-only writes before fold | 1627 |
| constant-only writes after fold  | 1627 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 949 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x600000000400
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b33
```

## CSE common sub-expressions

```
    t1 = (v5462 ^ v5458)
    t2 = (v5464 * v5458)
    t3 = (v5475 >> 0x3c)
    t4 = (v5484 >> 0x20)
    t5 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
    t6 = (v5502 ^ v5500)
    t7 = (v5504 * v5500)
    t8 = (v5515 >> 0x3c)
    t9 = (v5524 >> 0x20)
   t10 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
   t11 = (v5493 ^ v5471)
   t12 = (v5540 * v5458)
   t13 = (v5533 ^ v5511)
   t14 = (v5551 * v5500)
   t15 = (v5558 ^ v5547)
   t16 = concat(0x98e3356e573676, ((v5605 == 1) ? 0x1 : 0x0))
   t17 = (v5615 ^ v5613)
   t18 = (v5617 * v5613)
   t19 = (v5628 >> 0x3c)
   t20 = (v5637 >> 0x20)
   t21 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t22 = (v5646 ^ v5624)
   t23 = (v5653 * v5613)
   t24 = (v5660 ^ v5547)
   t25 = concat(extract<63:8>(v5590), ((v5679 == 1) ? 0x1 : 0x0))
   t26 = (v5689 ^ v5687)
   t27 = (v5691 * v5687)
   t28 = (v5702 >> 0x3c)
   t29 = (v5711 >> 0x20)
   t30 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t31 = (v5720 ^ v5698)
   t32 = (v5727 * v5687)
   t33 = (v5734 ^ v5547)
   t34 = concat(extract<63:8>(v5738), ((v5753 == 1) ? 0x1 : 0x0))
   t35 = (v5763 ^ v5761)
   t36 = (v5765 * v5761)
   t37 = (v5776 >> 0x3c)
   t38 = (v5785 >> 0x20)
   t39 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t40 = (v5794 ^ v5772)
   t41 = (v5801 * v5761)
   t42 = (v5808 ^ v5547)
   t43 = (v5832 - v5058)
   t44 = (v5904 + v5856)
   t45 = zext<?>(v6001)
   t46 = concat(extract<63:8>(v6002), (((v5679 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)))
   t47 = concat(extract<63:8>(v6002), ((((v5679 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)) & ((v5753 == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v6019)
   t49 = (v6507 - v6514)
   t50 = (v6516 + v6498)
   t51 = (v6536 - v6514)
   t52 = (v6514 + v6558)
   t53 = -(v6558)
   t54 = zext<?>(v6689)
   t55 = zext<?>(v6697)
   t56 = zext<?>(v6706)
   t57 = zext<?>(v6711)
   t58 = zext<?>(v6735)
   t59 = zext<?>(v6740)
   t60 = zext<?>(v6757)
   t61 = zext<?>(v6765)
   t62 = (v6773 >> 0x1a)
   t63 = zext<?>(v6784)
   t64 = zext<?>(v6800)
   t65 = (v6817 >> 0x19)
   t66 = zext<?>(v6848)
   t67 = concat(0x0, (((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v6890)
   t70 = zext<?>(v6893)
   t71 = zext<?>(v6904)
   t72 = zext<?>(v6913)
   t73 = (v6914 << 0x1a)
   t74 = (v6766 | v6924)
   t75 = (v6819 >> 0x33)
   t76 = zext<?>(v6956)
   t77 = zext<?>(v6966)
   t78 = zext<?>(v6974)
   t79 = (v6938 >> 0x34)
   t80 = concat(0x0, (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7013)
   t82 = concat(0x0, ((v7034 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v7038)
   t84 = zext<?>(v7046)
   t85 = concat(0x0, (((~(v7063) & ~(v7067)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v7071)
   t87 = zext<?>(v7080)
   t88 = concat(0x0, ((v7101 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v7105)
   t90 = zext<?>(v7113)
   t91 = zext<?>(v7121)
   t92 = zext<?>(v7130)
   t93 = zext<?>(v7139)
   t94 = zext<?>(v7148)
   t95 = (v7149 << 0x34)
   t96 = (v6931 & v7164)
   t97 = (v7166 | v7157)
   t98 = (v7173 >> 0x18)
   t99 = (v7201 - v7208)
  t100 = -(v7224)
  t101 = (v7191 ^ v7256)
  t102 = (v7258 - v7224)
  t103 = (v7265 - v7244)
  t104 = (v7281 + v7224)
  t105 = -(v7248)
  t106 = (v7564 - v7571)
  t107 = (v7573 + v7555)
  t108 = (v7595 - v7593)
  t109 = (v7609 * v7571)
  t110 = (v7611 - v7615)
  t111 = -(v7615)
  t112 = (v7639 - v7571)
  t113 = (v7641 + v3703)
  t114 = (v7605 + v7593)
  t115 = zext<?>(v7856)
  t116 = zext<?>(v7864)
  t117 = zext<?>(v7873)
  t118 = zext<?>(v7887)
  t119 = zext<?>(v7890)
  t120 = zext<?>(v7901)
  t121 = zext<?>(v7912)
  t122 = zext<?>(v7922)
  t123 = zext<?>(v7940)
  t124 = zext<?>(v7959)
  t125 = zext<?>(v7967)
  t126 = zext<?>(v7975)
  t127 = zext<?>(v7983)
  t128 = zext<?>(v7993)
  t129 = concat(0x0, (((~(v8051) & ~(v8055)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v8068) & ~(v8072)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v8076)
  t132 = concat(0x0, (((~(v8095) & ~(v8099)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v8103)
  t134 = zext<?>(v8106)
  t135 = zext<?>(v8109)
  t136 = zext<?>(v8118)
  t137 = zext<?>(v8127)
  t138 = zext<?>(v8136)
  t139 = zext<?>(v8149)
  t140 = zext<?>(v8164)
  t141 = zext<?>(v8175)
  t142 = zext<?>(v8183)
  t143 = zext<?>(v8192)
  t144 = zext<?>(v8203)
  t145 = zext<?>(v8213)
  t146 = concat(0x0, (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v8245)
  t148 = zext<?>(v8254)
  t149 = zext<?>(v8263)
  t150 = (v8255 << 0x1a)
  t151 = (v7984 | v8278)
  t152 = concat(0x0, (((~(v8333) & ~(v8337)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v8341)
  t154 = concat(0x0, ((v8362 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8366)
  t156 = zext<?>(v8374)
  t157 = concat(0x0, (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v8401)
  t159 = zext<?>(v8404)
  t160 = concat(0x0, ((v8425 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v8429)
  t162 = zext<?>(v8437)
  t163 = concat(0x0, (((~(v8454) & ~(v8458)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v8469)
  t165 = concat(0x0, ((v8476 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v8480)
  t167 = zext<?>(v8488)
  t168 = concat(0x0, (((~(v8505) & ~(v8509)) == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((v8590 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v8594)
  t171 = zext<?>(v8602)
  t172 = zext<?>(v8610)
  t173 = zext<?>(v8621)
  t174 = zext<?>(v8632)
  t175 = zext<?>(v8640)
  t176 = zext<?>(v8649)
  t177 = zext<?>(v8658)
  t178 = zext<?>(v8667)
  t179 = zext<?>(v8676)
  t180 = (v8285 & v8685)
  t181 = (v8677 << 0x34)
  t182 = (v8687 - v8701)
  t183 = (v8703 + v8694)
  t184 = (v8725 - v8701)
  t185 = (v8701 + v8749)
  t186 = -(v8749)
  t187 = concat(0x0, ((v5753 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((v5753 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)))
  t189 = concat(0x0, ((((v5753 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)) & ((v5679 == 1) ? 0x1 : 0x0)))
  t190 = zext<?>(v8937)
  t191 = (v9057 + v9049)
  t192 = (v9556 * v9554)
  t193 = (v9562 >> 0x20)
  t194 = (v9571 >> 0x3c)
  t195 = (v9564 >> (zext<64>(extract<7:0>(v9573)) & 0x3f))
  t196 = (v9558 ^ v9580)
  t197 = (v9618 * v9554)
  t198 = (v9625 ^ v9392)
  t199 = (v9680 * v9629)
  t200 = (v9686 ^ v9682)
  t201 = zext<?>(v9708)
  t202 = (v9718 * v9629)
  t203 = (v9724 ^ v9720)
  t204 = (((~(v9773) & ~(v9777)) == 1) ? v9726 : v9769)
  t205 = (v9781 * v9629)
  t206 = (v9787 ^ v9392)
  t207 = (v9800 ^ v9783)
  t208 = (v9814 * v9629)
  t209 = (v9820 - v9816)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2247)
  t267 = extract<55:48>(v2247)
  t268 = extract<47:40>(v2247)
  t269 = extract<39:32>(v2247)
  t270 = extract<31:24>(v2247)
  t271 = extract<23:16>(v2247)
  t272 = extract<15:8>(v2247)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v3860)
  t295 = extract<55:48>(v3860)
  t296 = extract<47:40>(v3860)
  t297 = extract<39:32>(v3860)
  t298 = extract<31:24>(v3860)
  t299 = extract<23:16>(v3860)
  t300 = extract<15:8>(v3860)
  t301 = extract<63:56>(v3873)
  t302 = extract<55:48>(v3873)
  t303 = extract<47:40>(v3873)
  t304 = extract<39:32>(v3873)
  t305 = extract<31:24>(v3873)
  t306 = extract<23:16>(v3873)
  t307 = extract<15:8>(v3873)
  t308 = extract<63:56>(v3886)
  t309 = extract<55:48>(v3886)
  t310 = extract<47:40>(v3886)
  t311 = extract<39:32>(v3886)
  t312 = extract<31:24>(v3886)
  t313 = extract<23:16>(v3886)
  t314 = extract<15:8>(v3886)
  t315 = extract<63:56>(v3912)
  t316 = extract<55:48>(v3912)
  t317 = extract<47:40>(v3912)
  t318 = extract<39:32>(v3912)
  t319 = extract<31:24>(v3912)
  t320 = extract<23:16>(v3912)
  t321 = extract<15:8>(v3912)
  t322 = extract<63:56>(v3925)
  t323 = extract<55:48>(v3925)
  t324 = extract<47:40>(v3925)
  t325 = extract<39:32>(v3925)
  t326 = extract<31:24>(v3925)
  t327 = extract<23:16>(v3925)
  t328 = extract<15:8>(v3925)
  t329 = extract<63:56>(v3938)
  t330 = extract<55:48>(v3938)
  t331 = extract<47:40>(v3938)
  t332 = extract<39:32>(v3938)
  t333 = extract<31:24>(v3938)
  t334 = extract<23:16>(v3938)
  t335 = extract<15:8>(v3938)
  t336 = extract<63:56>(v3953)
  t337 = extract<55:48>(v3953)
  t338 = extract<47:40>(v3953)
  t339 = extract<39:32>(v3953)
  t340 = extract<31:24>(v3953)
  t341 = extract<23:16>(v3953)
  t342 = extract<15:8>(v3953)
  t343 = extract<63:56>(v3966)
  t344 = extract<55:48>(v3966)
  t345 = extract<47:40>(v3966)
  t346 = extract<39:32>(v3966)
  t347 = extract<31:24>(v3966)
  t348 = extract<23:16>(v3966)
  t349 = extract<15:8>(v3966)
  t350 = (v5590 - v5597)
  t351 = ((v5605 == 1) ? 0x1 : 0x0)
  t352 = (v5664 - v5671)
  t353 = ((v5679 == 1) ? 0x1 : 0x0)
  t354 = (v5738 - v5745)
  t355 = ((v5753 == 1) ? 0x1 : 0x0)
  t356 = extract<63:56>(v5812)
  t357 = extract<55:48>(v5812)
  t358 = extract<47:40>(v5812)
  t359 = extract<39:32>(v5812)
  t360 = extract<31:24>(v5812)
  t361 = extract<23:16>(v5812)
  t362 = extract<15:8>(v5812)
  t363 = extract<31:0>(v5681)
  t364 = ((((v5679 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)) & ((v5753 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v6018)
  t366 = extract<63:56>(v6640)
  t367 = extract<55:48>(v6640)
  t368 = extract<47:40>(v6640)
  t369 = extract<39:32>(v6640)
  t370 = extract<31:24>(v6640)
  t371 = extract<23:16>(v6640)
  t372 = extract<15:8>(v6640)
  t373 = (0xa14a5728 & extract<31:0>(v6687))
  t374 = (v6689 + v6689)
  t375 = extract<31:0>((v6677 + v6687))
  t376 = (v6706 - v6697)
  t377 = extract<31:0>(v6687)
  t378 = (v6735 & 0x3ffffff)
  t379 = extract<31:24>(v6740)
  t380 = extract<23:16>(v6740)
  t381 = extract<15:8>(v6740)
  t382 = extract<7:0>(v6740)
  t383 = (v6706 & 0x3ffffff)
  t384 = (v6711 & 0x3ffffff)
  t385 = extract<31:0>(v6777)
  t386 = extract<63:56>(v6777)
  t387 = extract<55:48>(v6777)
  t388 = extract<47:40>(v6777)
  t389 = extract<39:32>(v6777)
  t390 = extract<31:24>(v6777)
  t391 = extract<23:16>(v6777)
  t392 = extract<15:8>(v6777)
  t393 = (v6784 & 0x3ffffff)
  t394 = extract<63:56>(v6821)
  t395 = extract<55:48>(v6821)
  t396 = extract<47:40>(v6821)
  t397 = extract<39:32>(v6821)
  t398 = extract<31:24>(v6821)
  t399 = extract<23:16>(v6821)
  t400 = extract<15:8>(v6821)
  t401 = (0x51dce550 & extract<31:0>(v6821))
  t402 = (v6740 - v6757)
  t403 = (v6765 - v6757)
  t404 = extract<31:0>((v6810 + v6787))
  t405 = (v6890 + extract<31:0>(v6871))
  t406 = (v6893 - v6848)
  t407 = (v6904 - extract<31:0>(v6888))
  t408 = (extract<31:0>(v6940) & 0x1354)
  t409 = (v6893 & 0x3ffffff)
  t410 = (v6913 & 0x3ffffff)
  t411 = (v6800 - v6966)
  t412 = (0xa8ee72a8 + extract<31:0>(v6871))
  t413 = (v7013 & 0x3ffffff)
  t414 = (extract<31:0>(v7036) & extract<31:0>(v6871))
  t415 = (v7038 | extract<31:0>(v7011))
  t416 = (v6974 - v6966)
  t417 = (v6848 + extract<31:0>(v6888))
  t418 = -(v7071)
  t419 = (v7080 & 0x3ffffff)
  t420 = (extract<31:0>(v7103) & extract<31:0>(v6888))
  t421 = (v7105 | extract<31:0>(v7069))
  t422 = (v7113 + v6956)
  t423 = (0x9aa + extract<31:0>(v6982))
  t424 = (v7130 + v7046)
  t425 = (v7139 - v7121)
  t426 = extract<63:56>(v7359)
  t427 = extract<55:48>(v7359)
  t428 = extract<47:40>(v7359)
  t429 = extract<39:32>(v7359)
  t430 = extract<31:24>(v7359)
  t431 = extract<23:16>(v7359)
  t432 = extract<15:8>(v7359)
  t433 = (0xe22a591e & extract<31:0>(v7854))
  t434 = (v7856 + v7856)
  t435 = extract<31:0>((v7844 + v7256))
  t436 = extract<31:0>((v7874 + v7812))
  t437 = (v7887 - v7864)
  t438 = (v7873 - v7864)
  t439 = (v7901 | 0x8db5fd2a)
  t440 = (v7890 - v7912)
  t441 = (0x71 & extract<31:0>(v6821))
  t442 = (v7873 & 0x3ffffff)
  t443 = (v7890 & 0x3ffffff)
  t444 = (v7901 & 0x3ffffff)
  t445 = (v7922 & 0x3ffffff)
  t446 = (extract<31:0>(v7991) & 0x3f)
  t447 = extract<63:56>(v7994)
  t448 = extract<55:48>(v7994)
  t449 = extract<47:40>(v7994)
  t450 = extract<39:32>(v7994)
  t451 = extract<31:24>(v7993)
  t452 = extract<23:16>(v7993)
  t453 = extract<15:8>(v7993)
  t454 = (v6740 - v7959)
  t455 = (0x1b5fd2a - v7967)
  t456 = extract<31:0>(v8074)
  t457 = (v7975 - v7959)
  t458 = extract<31:0>((v8035 + v7994))
  t459 = extract<31:0>((v8104 + v8012))
  t460 = (v8106 - v7940)
  t461 = (v8109 + extract<31:0>(v8057))
  t462 = (v8118 + v8076)
  t463 = (v8127 - extract<31:0>(v8101))
  t464 = (v8136 & 0x3ffffff)
  t465 = extract<31:24>(v8149)
  t466 = extract<23:16>(v8149)
  t467 = extract<15:8>(v8149)
  t468 = (v8103 + extract<31:0>(v8057))
  t469 = (v8164 & 0x3ffffff)
  t470 = (v8164 - v7940)
  t471 = (v8183 - extract<31:0>(v8101))
  t472 = (v8192 & 0x3ffffff)
  t473 = (0xac80ae63 | v8192)
  t474 = (v7983 - v7967)
  t475 = extract<31:0>(v8236)
  t476 = (v8213 + extract<31:0>(v8236))
  t477 = (v8136 - v8245)
  t478 = (0x3ffffff & v8254)
  t479 = extract<31:24>(v8263)
  t480 = extract<23:16>(v8263)
  t481 = extract<15:8>(v8263)
  t482 = (v7993 - v8175)
  t483 = (0x837f52b8 + extract<31:0>(v8057))
  t484 = (v8341 & 0x3ffffff)
  t485 = (extract<31:0>(v8364) & extract<31:0>(v8057))
  t486 = (v8366 | extract<31:0>(v8339))
  t487 = (0x80ae63 - v8149)
  t488 = (v8192 + v8401)
  t489 = (v8404 & 0x3ffffff)
  t490 = (extract<31:0>(v8427) & v8401)
  t491 = (v8429 | extract<31:0>(v8399))
  t492 = (v8203 - v8175)
  t493 = (v7940 + extract<31:0>(v8101))
  t494 = (extract<31:0>(v8478) & extract<31:0>(v8101))
  t495 = (v8480 | extract<31:0>(v8460))
  t496 = (v8263 - v8149)
  t497 = extract<63:56>(v8526)
  t498 = extract<55:48>(v8526)
  t499 = extract<47:40>(v8526)
  t500 = extract<39:32>(v8526)
  t501 = extract<31:24>(v8526)
  t502 = extract<23:16>(v8526)
  t503 = extract<15:8>(v8526)
  t504 = extract<63:56>(v8539)
  t505 = extract<55:48>(v8539)
  t506 = extract<47:40>(v8539)
  t507 = extract<39:32>(v8539)
  t508 = extract<31:24>(v8539)
  t509 = extract<23:16>(v8539)
  t510 = extract<15:8>(v8539)
  t511 = extract<63:56>(v7717)
  t512 = extract<55:48>(v7717)
  t513 = extract<47:40>(v7717)
  t514 = extract<39:32>(v7717)
  t515 = extract<31:24>(v7717)
  t516 = extract<23:16>(v7717)
  t517 = extract<15:8>(v7717)
  t518 = (v8245 & 0x3ffffff)
  t519 = (extract<31:0>(v8592) & extract<31:0>(v8236))
  t520 = (v8594 | extract<31:0>(v8563))
  t521 = (v8374 + 0x420)
  t522 = (v8610 - v8488)
  t523 = (v8621 | 0xbeb)
  t524 = (v8632 + v8602)
  t525 = (v8610 + 0xbeb)
  t526 = (v8649 + v8437)
  t527 = (v8658 - v8488)
  t528 = (v8667 - v8640)
  t529 = extract<63:56>(v8777)
  t530 = extract<55:48>(v8777)
  t531 = extract<47:40>(v8777)
  t532 = extract<39:32>(v8777)
  t533 = extract<31:24>(v8777)
  t534 = extract<23:16>(v8777)
  t535 = extract<15:8>(v8777)
  t536 = extract<63:56>(v8814)
  t537 = extract<55:48>(v8814)
  t538 = extract<47:40>(v8814)
  t539 = extract<39:32>(v8814)
  t540 = extract<31:24>(v8814)
  t541 = extract<23:16>(v8814)
  t542 = extract<15:8>(v8814)
  t543 = ((((v5753 == 1) ? 0x1 : 0x0) & ((v5605 == 1) ? 0x1 : 0x0)) & ((v5679 == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v8936)
  t545 = extract<63:56>(v9386)
  t546 = extract<55:48>(v9386)
  t547 = extract<47:40>(v9386)
  t548 = extract<39:32>(v9386)
  t549 = extract<31:24>(v9386)
  t550 = extract<23:16>(v9386)
  t551 = extract<15:8>(v9386)
  t552 = extract<63:56>(v9390)
  t553 = extract<55:48>(v9390)
  t554 = extract<47:40>(v9390)
  t555 = extract<39:32>(v9390)
  t556 = extract<31:24>(v9390)
  t557 = extract<23:16>(v9390)
  t558 = extract<15:8>(v9390)
  t559 = extract<63:56>(v9410)
  t560 = extract<55:48>(v9410)
  t561 = extract<47:40>(v9410)
  t562 = extract<39:32>(v9410)
  t563 = extract<31:24>(v9410)
  t564 = extract<23:16>(v9410)
  t565 = extract<15:8>(v9410)
  t566 = extract<63:56>(v9406)
  t567 = extract<55:48>(v9406)
  t568 = extract<47:40>(v9406)
  t569 = extract<39:32>(v9406)
  t570 = extract<31:24>(v9406)
  t571 = extract<23:16>(v9406)
  t572 = extract<15:8>(v9406)
  t573 = extract<63:56>(v9364)
  t574 = extract<55:48>(v9364)
  t575 = extract<47:40>(v9364)
  t576 = extract<39:32>(v9364)
  t577 = extract<31:24>(v9364)
  t578 = extract<23:16>(v9364)
  t579 = extract<15:8>(v9364)
  t580 = extract<63:56>(v9420)
  t581 = extract<55:48>(v9420)
  t582 = extract<47:40>(v9420)
  t583 = extract<39:32>(v9420)
  t584 = extract<31:24>(v9420)
  t585 = extract<23:16>(v9420)
  t586 = extract<15:8>(v9420)
  t587 = extract<63:56>(v9398)
  t588 = extract<55:48>(v9398)
  t589 = extract<47:40>(v9398)
  t590 = extract<39:32>(v9398)
  t591 = extract<31:24>(v9398)
  t592 = extract<23:16>(v9398)
  t593 = extract<15:8>(v9398)
  t594 = extract<63:56>(v9546)
  t595 = extract<55:48>(v9546)
  t596 = extract<47:40>(v9546)
  t597 = extract<39:32>(v9546)
  t598 = extract<31:24>(v9546)
  t599 = extract<23:16>(v9546)
  t600 = extract<15:8>(v9546)
  t601 = extract<63:56>(v9548)
  t602 = extract<55:48>(v9548)
  t603 = extract<47:40>(v9548)
  t604 = extract<39:32>(v9548)
  t605 = extract<31:24>(v9548)
  t606 = extract<23:16>(v9548)
  t607 = extract<15:8>(v9548)
  t608 = extract<31:0>(v9688)
  t609 = -(v9735)
  t610 = extract<63:56>(v9392)
  t611 = extract<55:48>(v9392)
  t612 = extract<47:40>(v9392)
  t613 = extract<39:32>(v9392)
  t614 = extract<31:24>(v9392)
  t615 = extract<23:16>(v9392)
  t616 = extract<15:8>(v9392)
  t617 = extract<7:0>(v9816)
  t618 = (0x2 * extract<7:0>(v9816))
  t619 = (0x3 * extract<7:0>(v9816))
  t620 = (0x4 * extract<7:0>(v9816))
  t621 = (0x5 * extract<7:0>(v9816))
  t622 = (0x6 * extract<7:0>(v9816))
  t623 = (0x7 * extract<7:0>(v9816))
  t624 = (0x8 * extract<7:0>(v9816))
  t625 = (0x9 * extract<7:0>(v9816))
  t626 = (0xa * extract<7:0>(v9816))
  t627 = (0xb * extract<7:0>(v9816))
  t628 = (0xc * extract<7:0>(v9816))
  t629 = (0xd * extract<7:0>(v9816))
  t630 = (0xe * extract<7:0>(v9816))
  t631 = (0xf * extract<7:0>(v9816))
  t632 = (0x10 * extract<7:0>(v9816))
  t633 = (0x11 * extract<7:0>(v9816))
  t634 = (0x12 * extract<7:0>(v9816))
  t635 = (0x13 * extract<7:0>(v9816))
  t636 = (0x14 * extract<7:0>(v9816))
  t637 = (0x15 * extract<7:0>(v9816))
  t638 = (0x16 * extract<7:0>(v9816))
  t639 = (0x17 * extract<7:0>(v9816))
  t640 = (0x18 * extract<7:0>(v9816))
  t641 = (0x19 * extract<7:0>(v9816))
  t642 = (0x1a * extract<7:0>(v9816))
  t643 = (0x1b * extract<7:0>(v9816))
  t644 = (0x1c * extract<7:0>(v9816))
  t645 = (0x1d * extract<7:0>(v9816))
  t646 = (0x1e * extract<7:0>(v9816))
  t647 = (0x1f * extract<7:0>(v9816))
  t648 = (0x20 * extract<7:0>(v9816))
  t649 = (0x21 * extract<7:0>(v9816))
  t650 = (0x22 * extract<7:0>(v9816))
  t651 = (0x23 * extract<7:0>(v9816))
  t652 = (0x24 * extract<7:0>(v9816))
  t653 = (0x25 * extract<7:0>(v9816))
  t654 = (0x26 * extract<7:0>(v9816))
  t655 = (0x27 * extract<7:0>(v9816))
  t656 = (0x28 * extract<7:0>(v9816))
  t657 = (0x29 * extract<7:0>(v9816))
  t658 = (0x2a * extract<7:0>(v9816))
  t659 = (0x2b * extract<7:0>(v9816))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180024917: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ff93c0: mov rbp, rsp
    rbp = v2770;

    // 0x180ff93ca: mov rdi, r12
    rdi = v2673;

    // 0x180ff93cd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180ff93d5: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180ff93dd: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180ff944d: mov rax, rdx
    rax = v2861;

    // 0x180ff9450: or rax, rsi
    rax = v2891;

    // 0x180ff9474: mov rsi, r8
    rsi = v2794;

    // 0x180ff9485: mov r10, r11
    r10 = v2796;

    // 0x180ff9488: xor r10, rax
    r10 = v2986;

    // 0x180ff948f: mov rcx, r10
    rcx = v2997;

    // 0x180ff9496: mov r8, r10
    r8 = v2997;

    // 0x180ff94a0: add r9, rdx
    r9 = v2965;

    // 0x180ff94b4: mov rdx, r11
    rdx = v2796;

    // 0x180ff94b7: xor rdx, rax
    rdx = v3045;

    // 0x180ff94be: mov rcx, rdx
    rcx = v3056;

    // 0x180ff94c5: mov r10, rdx
    r10 = v3056;

    // 0x180ff94f0: mov r10, r11
    r10 = v2796;

    // 0x180ff94f3: mov rbx, r11
    rbx = v2796;

    // 0x180ff94f6: xor r10, rax
    r10 = v3112;

    // 0x180ff94fd: mov rcx, r10
    rcx = v3125;

    // 0x180ff9504: mov r11, r10
    r11 = v3125;

    // 0x180ff9537: mov r10, rbx
    r10 = v3116;

    // 0x180ff9541: xor r10, rdx
    r10 = v3197;

    // 0x180ff9548: mov rcx, r10
    rcx = v3219;

    // 0x180ff954f: mov r11, r10
    r11 = v3219;

    // 0x180ff9598: mov r14, r10
    r14 = v3309;

    // 0x180ff95b2: mov r12, rsi
    r12 = v3327;

    // 0x180ff95b5: xor r12, r15
    r12 = v3329;

    // 0x180ff95bc: mov rcx, r12
    rcx = v3351;

    // 0x180ff95c3: mov rdx, r12
    rdx = v3351;

    // 0x180ff95eb: mov r15, rsi
    r15 = v3327;

    // 0x180ff95ee: xor r15, r14
    r15 = v3401;

    // 0x180ff95f5: mov rcx, r15
    rcx = v3412;

    // 0x180ff95fc: mov r12, r15
    r12 = v3412;

    // 0x180ff9627: mov r12, rsi
    r12 = v3327;

    // 0x180ff962e: xor r12, r15
    r12 = v3468;

    // 0x180ff9635: mov rcx, r12
    rcx = v3490;

    // 0x180ff963c: mov r13, r12
    r13 = v3490;

    // 0x180ff965f: add rcx, qword ptr [rdi + 0x50]
    rcx = v2234;

    // 0x180ff9680: or rcx, r14
    rcx = v3461;

    // 0x180ff9699: xor rsi, r14
    rsi = v3607;

    // 0x180ff96a0: mov rcx, rsi
    rcx = v3616;

    // 0x180ff96a7: mov r12, rsi
    r12 = v3616;

    // 0x180ff96df: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x180ff96f6: imul rbx, rax
    rbx = v3382;

    // 0x180ff96fa: mov r11, r14
    r11 = v3703;

    // 0x180ff970a: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2891;

    // 0x180ff971f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2798;

    // 0x180ff973c: mov r14, rcx
    r14 = v3803;

    // 0x180ff974a: mov r15, rax
    r15 = v3824;

    // 0x180ff9754: mov rax, qword ptr [rbp - 0xe0]
    rax = v2673;

    // 0x180ff975b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180ff9765: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180ff976d: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180ff9775: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180ff978b: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180ff9796: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180ff97a4: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180ff97b9: mov rbx, qword ptr [rax + 0x120]
    rbx = v2058;

    // 0x180ff97c7: mov rdx, qword ptr [rax + 0x178]
    rdx = v2057;

    // 0x180ff981d: mov r15, rsi
    r15 = v3774;

    // 0x180ff9823: mov r9, r10
    r9 = v3309;

    // 0x180ff9836: mov r9, r12
    r9 = v3693;

    // 0x180ff9839: mov rax, r12
    rax = v3693;

    // 0x180ff984f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3724;

    // 0x180ff9853: imul rbx, rsi
    rbx = v4057;

    // 0x180ff9878: mov r12, r15
    r12 = v4036;

    // 0x180ff987b: mov rbx, r10
    rbx = v3309;

    // 0x180ff989e: imul r14, rsi
    r14 = v4157;

    // 0x180ff98a2: mov r15, rsi
    r15 = v4095;

    // 0x180ff98bc: mov rsi, r12
    rsi = v4143;

    // 0x180ff98fc: mov r12, qword ptr [rbp - 0x28]
    r12 = v2831;

    // 0x180ff9900: imul r11, r12
    r11 = v4250;

    // 0x180ff9917: imul r14, r15
    r14 = v4277;

    // 0x180ff9928: add r9, r10
    r9 = v4337;

    // 0x180ff994c: add r11, rcx
    r11 = v3951;

    // 0x180ff996a: mov rax, rdi
    rax = v3748;

    // 0x180ff9983: imul r10, r12
    r10 = v4438;

    // 0x180ff99a3: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3116;

    // 0x180ff99aa: xor r10, r9
    r10 = v4470;

    // 0x180ff99b1: mov rcx, r10
    rcx = v4481;

    // 0x180ff99b8: mov r11, r10
    r11 = v4481;

    // 0x180ff99e3: mov r11, rdi
    r11 = v4468;

    // 0x180ff99ed: mov rcx, r11
    rcx = v4549;

    // 0x180ff99f4: mov r8, r11
    r8 = v4549;

    // 0x180ff9a08: mov r14, rdi
    r14 = v4468;

    // 0x180ff9a12: mov rcx, r14
    rcx = v4589;

    // 0x180ff9a19: mov r15, r14
    r15 = v4589;

    // 0x180ff9a4b: mov rbx, rdi
    rbx = v4468;

    // 0x180ff9a55: mov rcx, rbx
    rcx = v4667;

    // 0x180ff9a5c: mov r14, rbx
    r14 = v4667;

    // 0x180ff9a63: shr r14, cl
    r14 = v4682;

    // 0x180ff9a97: mov r11, rdi
    r11 = v4468;

    // 0x180ff9aa1: mov rcx, r11
    rcx = v4754;

    // 0x180ff9aa8: mov r14, r11
    r14 = v4754;

    // 0x180ff9ad8: mov r11, rdi
    r11 = v4468;

    // 0x180ff9ae2: mov rcx, r11
    rcx = v4831;

    // 0x180ff9ae9: mov r14, r11
    r14 = v4831;

    // 0x180ff9b06: sub r14, r9
    r14 = v4889;

    // 0x180ff9b20: mov rbx, rdx
    rbx = v4007;

    // 0x180ff9b23: xor rbx, r11
    rbx = v4914;

    // 0x180ff9b2a: mov rcx, rbx
    rcx = v4925;

    // 0x180ff9b31: mov r10, rbx
    r10 = v4925;

    // 0x180ff9b3f: add r8, r9
    r8 = v4723;

    // 0x180ff9b53: mov r11, rdx
    r11 = v4007;

    // 0x180ff9b56: xor r11, r9
    r11 = v4977;

    // 0x180ff9b5d: mov rcx, r11
    rcx = v4988;

    // 0x180ff9b64: mov rbx, r11
    rbx = v4988;

    // 0x180ff9b8b: sub r9, r8
    r9 = v5048;

    // 0x180ff9b8e: imul r9, rax
    r9 = v5050;

    // 0x180ff9bb5: mov r14, rdx
    r14 = v4007;

    // 0x180ff9bb8: xor r14, rbx
    r14 = v5098;

    // 0x180ff9bbf: mov rcx, r14
    rcx = v5109;

    // 0x180ff9bc6: mov r15, r14
    r15 = v5109;

    // 0x180ff9c03: mov r14, rdx
    r14 = v4007;

    // 0x180ff9c0d: xor r14, r11
    r14 = v5194;

    // 0x180ff9c14: mov rcx, r14
    rcx = v5216;

    // 0x180ff9c1b: mov r15, r14
    r15 = v5216;

    // 0x180ff9c2c: mov rsi, r12
    rsi = v4285;

    // 0x180ff9c6a: mov r11, rdx
    r11 = v4007;

    // 0x180ff9c6d: xor r11, rsi
    r11 = v5326;

    // 0x180ff9c74: mov rcx, r11
    rcx = v5337;

    // 0x180ff9c7b: mov rbx, r11
    rbx = v5337;

    // 0x180ff9c96: mov rcx, rbx
    rcx = v5377;

    // 0x180ff9c99: sub rcx, r8
    rcx = v5395;

    // 0x180ff9cb0: lea rax, [r9 + r13]
    rax = v5058;

    // 0x180ff9cc5: sub r14, r8
    r14 = v5442;

    // 0x180ff9cd2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3925;

    // 0x180ff9cd9: mov r11, rdx
    r11 = v5460;

    // 0x180ff9cdc: xor r11, r10
    r11 = t1;

    // 0x180ff9cdf: imul r11, r10
    r11 = t2;

    // 0x180ff9ce3: mov rcx, r11
    rcx = v5471;

    // 0x180ff9ce6: shr rcx, 0x3c
    rcx = t3;

    // 0x180ff9cea: mov rsi, r11
    rsi = v5471;

    // 0x180ff9ced: shr rsi, 0x20
    rsi = t4;

    // 0x180ff9cf1: shr rsi, cl
    rsi = t5;

    // 0x180ff9cfe: mov rax, rdx
    rax = v5460;

    // 0x180ff9d01: xor rax, rbx
    rax = t6;

    // 0x180ff9d04: imul rax, rbx
    rax = t7;

    // 0x180ff9d08: mov rcx, rax
    rcx = v5511;

    // 0x180ff9d0b: shr rcx, 0x3c
    rcx = t8;

    // 0x180ff9d0f: mov r12, rax
    r12 = v5511;

    // 0x180ff9d12: shr r12, 0x20
    r12 = t9;

    // 0x180ff9d16: shr r12, cl
    r12 = t10;

    // 0x180ff9d19: xor rsi, r11
    rsi = t11;

    // 0x180ff9d1c: imul rsi, r10
    rsi = t12;

    // 0x180ff9d20: xor r12, rax
    r12 = t13;

    // 0x180ff9d23: imul r12, rbx
    r12 = t14;

    // 0x180ff9d27: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2891;

    // 0x180ff9d42: xor r12, rsi
    r12 = t15;

    // 0x180ff9d52: sete bl
    rbx = t16;

    // 0x180ff9d62: mov r10, rdx
    r10 = v5460;

    // 0x180ff9d65: xor r10, rax
    r10 = t17;

    // 0x180ff9d68: imul r10, rax
    r10 = t18;

    // 0x180ff9d6c: mov rcx, r10
    rcx = v5624;

    // 0x180ff9d6f: shr rcx, 0x3c
    rcx = t19;

    // 0x180ff9d73: mov r11, r10
    r11 = v5624;

    // 0x180ff9d76: shr r11, 0x20
    r11 = t20;

    // 0x180ff9d7a: shr r11, cl
    r11 = t21;

    // 0x180ff9d7d: xor r11, r10
    r11 = t22;

    // 0x180ff9d80: imul r11, rax
    r11 = t23;

    // 0x180ff9d84: xor r11, rsi
    r11 = t24;

    // 0x180ff9d94: sete r12b
    r12 = t25;

    // 0x180ff9da6: mov r10, rdx
    r10 = v5460;

    // 0x180ff9da9: xor r10, rax
    r10 = t26;

    // 0x180ff9dac: imul r10, rax
    r10 = t27;

    // 0x180ff9db0: mov rcx, r10
    rcx = v5698;

    // 0x180ff9db3: shr rcx, 0x3c
    rcx = t28;

    // 0x180ff9db7: mov r11, r10
    r11 = v5698;

    // 0x180ff9dba: shr r11, 0x20
    r11 = t29;

    // 0x180ff9dbe: shr r11, cl
    r11 = t30;

    // 0x180ff9dc1: xor r11, r10
    r11 = t31;

    // 0x180ff9dc4: imul r11, rax
    r11 = t32;

    // 0x180ff9dc8: xor r11, rsi
    r11 = t33;

    // 0x180ff9dd8: sete r11b
    r11 = t34;

    // 0x180ff9dea: mov r10, rdx
    r10 = v5460;

    // 0x180ff9ded: xor r10, rax
    r10 = t35;

    // 0x180ff9df0: imul r10, rax
    r10 = t36;

    // 0x180ff9df4: mov rcx, r10
    rcx = v5772;

    // 0x180ff9df7: shr rcx, 0x3c
    rcx = t37;

    // 0x180ff9dfb: mov rdx, r10
    rdx = v5772;

    // 0x180ff9dfe: shr rdx, 0x20
    rdx = t38;

    // 0x180ff9e02: shr rdx, cl
    rdx = t39;

    // 0x180ff9e05: xor rdx, r10
    rdx = t40;

    // 0x180ff9e08: imul rdx, rax
    rdx = t41;

    // 0x180ff9e0c: xor rdx, rsi
    rdx = t42;

    // 0x180ff9e16: mov rsi, rdx
    rsi = v5812;

    // 0x180ff9e19: sub rsi, r8
    rsi = v5830;

    // 0x180ff9e1c: sub rsi, r9
    rsi = t43;

    // 0x180ff9e1f: sub rsi, r13
    rsi = v5840;

    // 0x180ff9e22: sub rsi, r14
    rsi = v5848;

    // 0x180ff9e2f: mov r10, qword ptr [rbp - 0x38]
    r10 = v3327;

    // 0x180ff9e33: xor r10, rax
    r10 = v5864;

    // 0x180ff9e3a: mov rcx, r10
    rcx = v5875;

    // 0x180ff9e41: mov rdx, r10
    rdx = v5875;

    // 0x180ff9e55: add rcx, rsi
    rcx = t44;

    // 0x180ff9e6a: mov rax, rdx
    rax = v5925;

    // 0x180ff9e6d: sub rax, r8
    rax = v5943;

    // 0x180ff9e73: sub rax, r13
    rax = v5953;

    // 0x180ff9e76: add r8, qword ptr [rbp - 0xe8]
    r8 = v3847;

    // 0x180ff9e81: sub rax, r14
    rax = v5961;

    // 0x180ff9e84: add r8, r14
    r8 = v5977;

    // 0x180ff9e87: mov edx, r12d
    rdx = t45;

    // 0x180ff9e8a: and dl, bl
    rdx = t46;

    // 0x180ff9e8c: and dl, r11b
    rdx = t47;

    // 0x180ff9e8f: movzx esi, dl
    rsi = t48;

    // 0x180ff9e9d: sub rax, rcx
    rax = v5985;

    // 0x180ff9ea0: add r8, rcx
    r8 = v5993;

    // 0x180ff9eb0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3724;

    // 0x180ff9ec8: mov r15, rcx
    r15 = v6072;

    // 0x180ff9ecf: add rsi, rax
    rsi = v6062;

    // 0x180ff9ee0: mov rax, rdi
    rax = v4468;

    // 0x180ff9eea: mov rcx, rax
    rcx = v6136;

    // 0x180ff9ef1: mov r14, rax
    r14 = v6136;

    // 0x180ff9f0f: mov rcx, rdi
    rcx = v6181;

    // 0x180ff9f16: mov rax, rdi
    rax = v6181;

    // 0x180ff9f2b: mov rdx, rax
    rdx = v6221;

    // 0x180ff9f3e: mov r12, rdx
    r12 = v6227;

    // 0x180ff9f5b: mov r11, qword ptr [rbp - 0x10]
    r11 = v2794;

    // 0x180ff9f77: mov rdi, r11
    rdi = v6268;

    // 0x180ff9f80: mov r9, rdi
    r9 = v6306;

    // 0x180ff9f93: mov r8, rsi
    r8 = v6258;

    // 0x180ff9ffb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3860;

    // 0x180ff9fff: sub rcx, rsi
    rcx = t49;

    // 0x180ffa002: add rcx, rdi
    rcx = t50;

    // 0x180ffa00d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3966;

    // 0x180ffa014: sub rdx, rsi
    rdx = t51;

    // 0x180ffa017: sub rdx, rcx
    rdx = v6538;

    // 0x180ffa01a: imul rdx, qword ptr [rbp - 0x98]
    rdx = v6546;

    // 0x180ffa022: add rdx, rcx
    rdx = v6554;

    // 0x180ffa025: add rsi, rdx
    rsi = t52;

    // 0x180ffa028: or r15, qword ptr [rbp - 0x38]
    r15 = v6022;

    // 0x180ffa033: or r15, qword ptr [rbp - 0x88]
    r15 = v5573;

    // 0x180ffa03e: or r15, qword ptr [rbp - 0x28]
    r15 = v5308;

    // 0x180ffa049: neg rdx
    rdx = t53;

    // 0x180ffa050: add rdx, rsi
    rdx = v6566;

    // 0x180ffa079: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3912;

    // 0x180ffa07d: and ecx, esi
    rcx = t54;

    // 0x180ffa07f: add ecx, ecx
    rcx = t55;

    // 0x180ffa081: lea r13d, [rax + rsi]
    r13 = t56;

    // 0x180ffa085: mov edx, r13d
    rdx = t56;

    // 0x180ffa088: sub r13d, ecx
    r13 = t57;

    // 0x180ffa093: mov ecx, esi
    rcx = t58;

    // 0x180ffa09b: and ecx, r8d
    rcx = t59;

    // 0x180ffa09e: mov edi, ecx
    rdi = t59;

    // 0x180ffa0a6: and edx, r8d
    rdx = t60;

    // 0x180ffa0a9: and r13d, r8d
    r13 = t61;

    // 0x180ffa0ac: mov rcx, rsi
    rcx = v6687;

    // 0x180ffa0af: mov r11, rsi
    r11 = v6687;

    // 0x180ffa0b2: shr rcx, 0x1a
    rcx = t62;

    // 0x180ffa0b6: mov ebx, ecx
    rbx = t63;

    // 0x180ffa0b8: mov rsi, rcx
    rsi = v6777;

    // 0x180ffa0bf: and ebx, r8d
    rbx = t64;

    // 0x180ffa0c2: mov r8, rax
    r8 = v6677;

    // 0x180ffa0c9: mov r10, r11
    r10 = v6775;

    // 0x180ffa0cc: mov r12, r11
    r12 = v6775;

    // 0x180ffa0cf: shr r10, 0x19
    r10 = t65;

    // 0x180ffa0da: mov rcx, rax
    rcx = v6677;

    // 0x180ffa0e1: and ecx, r10d
    rcx = t66;

    // 0x180ffa0e9: seta r10b
    r10 = t67;

    // 0x180ffa0f3: seta r9b
    r9 = t68;

    // 0x180ffa0f7: lea r11d, [r8 + rsi]
    r11 = t69;

    // 0x180ffa0fb: add r11d, r10d
    r11 = t70;

    // 0x180ffa0fe: mov r15d, r11d
    r15 = t70;

    // 0x180ffa101: sub r11d, ecx
    r11 = t71;

    // 0x180ffa104: sub r11d, r9d
    r11 = t72;

    // 0x180ffa107: mov esi, r11d
    rsi = t72;

    // 0x180ffa10a: shl r11, 0x1a
    r11 = t73;

    // 0x180ffa10e: or r13, r11
    r13 = t74;

    // 0x180ffa111: mov rdi, r12
    rdi = v6819;

    // 0x180ffa114: shr r12, 0x33
    r12 = t75;

    // 0x180ffa118: mov r11, rax
    r11 = v6677;

    // 0x180ffa11f: and r12d, eax
    r12 = t76;

    // 0x180ffa127: and r15d, eax
    r15 = t77;

    // 0x180ffa12a: and esi, eax
    rsi = t78;

    // 0x180ffa12c: shr rdi, 0x34
    rdi = t79;

    // 0x180ffa139: seta al
    rax = t80;

    // 0x180ffa13c: add r8d, r10d
    r8 = t81;

    // 0x180ffa148: sete bl
    rbx = t82;

    // 0x180ffa14b: and ebx, r10d
    rbx = t83;

    // 0x180ffa14e: or ebx, eax
    rbx = t84;

    // 0x180ffa155: seta al
    rax = t85;

    // 0x180ffa158: add ecx, r9d
    rcx = t86;

    // 0x180ffa15b: neg ecx
    rcx = t87;

    // 0x180ffa165: sete sil
    rsi = t88;

    // 0x180ffa169: and esi, r9d
    rsi = t89;

    // 0x180ffa16c: or esi, eax
    rsi = t90;

    // 0x180ffa16e: add esi, r12d
    rsi = t91;

    // 0x180ffa171: add r11d, edi
    r11 = t92;

    // 0x180ffa174: add r11d, ebx
    r11 = t93;

    // 0x180ffa177: sub r11d, esi
    r11 = t94;

    // 0x180ffa17a: shl r11, 0x34
    r11 = t95;

    // 0x180ffa188: and r13, rax
    r13 = t96;

    // 0x180ffa18b: or r13, r11
    r13 = t97;

    // 0x180ffa1ac: shr r13, cl
    r13 = t98;

    // 0x180ffa1af: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3873;

    // 0x180ffa1b3: sub r13, rdx
    r13 = t99;

    // 0x180ffa1b6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4860;

    // 0x180ffa1c1: add rdx, r13
    rdx = v7208;

    // 0x180ffa1c4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4007;

    // 0x180ffa1cb: sub rcx, rdx
    rcx = t100;

    // 0x180ffa1ce: mov r9, qword ptr [rbp - 0x98]
    r9 = v5030;

    // 0x180ffa1d5: imul rcx, r9
    rcx = v7234;

    // 0x180ffa1d9: add r13, rcx
    r13 = v7244;

    // 0x180ffa1dc: mov r14, qword ptr [rbp - 0x40]
    r14 = v3912;

    // 0x180ffa1e0: xor rax, r14
    rax = t101;

    // 0x180ffa1e3: sub rax, rdx
    rax = t102;

    // 0x180ffa1e6: sub rax, rcx
    rax = t103;

    // 0x180ffa1e9: mov rsi, rcx
    rsi = v7244;

    // 0x180ffa1ec: add rsi, rdx
    rsi = t104;

    // 0x180ffa1ef: neg r13
    r13 = t105;

    // 0x180ffa1f2: mov rcx, r13
    rcx = v7291;

    // 0x180ffa1f5: mov r11, qword ptr [rbp - 0x28]
    r11 = v5308;

    // 0x180ffa1fd: sub rax, rcx
    rax = v7273;

    // 0x180ffa200: sub r13, rcx
    r13 = v7291;

    // 0x180ffa203: add rsi, rcx
    rsi = v7283;

    // 0x180ffa206: mov r10, qword ptr [rbp - 0x88]
    r10 = v5573;

    // 0x180ffa211: sub r13, rax
    r13 = v7315;

    // 0x180ffa214: add rsi, rax
    rsi = v7323;

    // 0x180ffa217: mov r12, qword ptr [rbp - 0x108]
    r12 = v6574;

    // 0x180ffa222: add rsi, r13
    rsi = v7345;

    // 0x180ffa236: mov r13, qword ptr [rbp - 0x100]
    r13 = v6227;

    // 0x180ffa24d: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x180ffa25c: mov rdi, rcx
    rdi = v7391;

    // 0x180ffa270: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6306;

    // 0x180ffa2bd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3886;

    // 0x180ffa2c1: sub rax, rdi
    rax = t106;

    // 0x180ffa2c4: add rax, rsi
    rax = t107;

    // 0x180ffa2cb: lea rcx, [rdi + rax]
    rcx = v7571;

    // 0x180ffa2cf: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3953;

    // 0x180ffa2d6: sub r15, rcx
    r15 = t108;

    // 0x180ffa2d9: imul r15, r9
    r15 = v7597;

    // 0x180ffa2e7: imul rdx, rdi
    rdx = t109;

    // 0x180ffa2eb: add rax, r15
    rax = v7605;

    // 0x180ffa2ee: sub rdx, rax
    rdx = t110;

    // 0x180ffa2f1: neg rax
    rax = t111;

    // 0x180ffa2f4: mov rsi, rax
    rsi = v7631;

    // 0x180ffa2f7: sub rsi, rdi
    rsi = t112;

    // 0x180ffa2fa: add rsi, qword ptr [rbp - 0x78]
    rsi = t113;

    // 0x180ffa302: sub rsi, rdx
    rsi = v7649;

    // 0x180ffa309: sub rax, rdx
    rax = v7631;

    // 0x180ffa30c: sub rax, rsi
    rax = v7673;

    // 0x180ffa313: add r15, rcx
    r15 = t114;

    // 0x180ffa316: add r15, rdx
    r15 = v7693;

    // 0x180ffa319: add r15, rsi
    r15 = v7701;

    // 0x180ffa31c: add r15, rax
    r15 = v7709;

    // 0x180ffa31f: mov rax, qword ptr [rbp - 0x130]
    rax = v5289;

    // 0x180ffa32a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6592;

    // 0x180ffa32e: or rcx, qword ptr [rbp - 0x30]
    rcx = v2861;

    // 0x180ffa332: or rcx, qword ptr [rbp - 0x138]
    rcx = v5172;

    // 0x180ffa34a: imul rax, rcx
    rax = v7768;

    // 0x180ffa36e: mov rcx, r13
    rcx = v7380;

    // 0x180ffa381: mov r13, rdx
    r13 = v7812;

    // 0x180ffa3a5: mov rcx, r14
    rcx = v7256;

    // 0x180ffa3a8: and eax, ecx
    rax = t115;

    // 0x180ffa3aa: add eax, eax
    rax = t116;

    // 0x180ffa3ac: lea esi, [r9 + r14]
    rsi = t117;

    // 0x180ffa3b4: lea r10d, [rsi + rdx]
    r10 = t118;

    // 0x180ffa3b8: sub r10d, eax
    r10 = t119;

    // 0x180ffa3bb: mov ecx, esi
    rcx = t117;

    // 0x180ffa3bd: sub esi, eax
    rsi = t120;

    // 0x180ffa3bf: mov r8d, esi
    r8 = t120;

    // 0x180ffa3c2: or esi, r13d
    rsi = t121;

    // 0x180ffa3c5: mov r14d, r10d
    r14 = t119;

    // 0x180ffa3c8: sub r10d, esi
    r10 = t122;

    // 0x180ffa3d1: and ebx, dword ptr [rbp - 0x120]
    rbx = t123;

    // 0x180ffa3e1: and ecx, esi
    rcx = t124;

    // 0x180ffa3e3: and r14d, esi
    r14 = t125;

    // 0x180ffa3e6: and r8d, esi
    r8 = t126;

    // 0x180ffa3e9: and r10d, esi
    r10 = t127;

    // 0x180ffa3ec: mov r12, qword ptr [rbp - 0x20]
    r12 = v6777;

    // 0x180ffa3f0: and r12d, 0x3f
    r12 = t128;

    // 0x180ffa410: seta dil
    rdi = t129;

    // 0x180ffa419: seta dl
    rdx = t130;

    // 0x180ffa41c: mov esi, edx
    rsi = t131;

    // 0x180ffa427: seta r11b
    r11 = t132;

    // 0x180ffa42b: lea edx, [r9 + r12]
    rdx = t133;

    // 0x180ffa42f: lea eax, [rdx + r13]
    rax = t134;

    // 0x180ffa433: sub eax, ebx
    rax = t135;

    // 0x180ffa435: add eax, edi
    rax = t136;

    // 0x180ffa437: add eax, esi
    rax = t137;

    // 0x180ffa439: sub eax, r11d
    rax = t138;

    // 0x180ffa43c: mov esi, eax
    rsi = t138;

    // 0x180ffa443: and esi, ecx
    rsi = t139;

    // 0x180ffa448: add edx, edi
    rdx = t140;

    // 0x180ffa44a: mov r8d, edx
    r8 = t140;

    // 0x180ffa44d: and r8d, ecx
    r8 = t141;

    // 0x180ffa450: sub edx, ebx
    rdx = t142;

    // 0x180ffa452: sub edx, r11d
    rdx = t143;

    // 0x180ffa455: mov r12d, edx
    r12 = t143;

    // 0x180ffa458: and r12d, ecx
    r12 = t144;

    // 0x180ffa460: or r13d, edx
    r13 = t145;

    // 0x180ffa468: seta cl
    rcx = t146;

    // 0x180ffa46e: add r13d, ecx
    r13 = t147;

    // 0x180ffa471: sub eax, r13d
    rax = t148;

    // 0x180ffa474: and esi, eax
    rsi = t149;

    // 0x180ffa479: shl rax, 0x1a
    rax = t150;

    // 0x180ffa47d: or r10, rax
    r10 = t151;

    // 0x180ffa491: seta r14b
    r14 = t152;

    // 0x180ffa495: add r9d, edi
    r9 = t153;

    // 0x180ffa4a1: sete al
    rax = t154;

    // 0x180ffa4a4: and eax, edi
    rax = t155;

    // 0x180ffa4a6: or eax, r14d
    rax = t156;

    // 0x180ffa4ac: mov r14d, dword ptr [rbp - 0x60]
    r14 = t139;

    // 0x180ffa4b4: seta r9b
    r9 = t157;

    // 0x180ffa4b8: mov ecx, dword ptr [rbp - 0x70]
    rcx = t158;

    // 0x180ffa4bb: add edx, ecx
    rdx = t159;

    // 0x180ffa4c5: sete sil
    rsi = t160;

    // 0x180ffa4c9: and esi, ecx
    rsi = t161;

    // 0x180ffa4cb: or esi, r9d
    rsi = t162;

    // 0x180ffa4d4: seta r9b
    r9 = t163;

    // 0x180ffa4da: add ebx, r11d
    rbx = t164;

    // 0x180ffa4dd: sete cl
    rcx = t165;

    // 0x180ffa4e0: and ecx, r11d
    rcx = t166;

    // 0x180ffa4e3: or ecx, r9d
    rcx = t167;

    // 0x180ffa4ec: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x180ffa4f3: mov r9, qword ptr [rbp - 0x58]
    r9 = v6106;

    // 0x180ffa4fb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6640;

    // 0x180ffa507: mov r8, qword ptr [rbp - 0x90]
    r8 = v7359;

    // 0x180ffa51b: seta dil
    rdi = t168;

    // 0x180ffa51f: mov r8, qword ptr [rbp - 0x80]
    r8 = v7784;

    // 0x180ffa534: sete bl
    rbx = t169;

    // 0x180ffa537: and ebx, dword ptr [rbp - 0x78]
    rbx = t170;

    // 0x180ffa53a: or ebx, edi
    rbx = t171;

    // 0x180ffa53c: add eax, dword ptr [rbp - 0x30]
    rax = t172;

    // 0x180ffa53f: mov edi, eax
    rdi = t172;

    // 0x180ffa541: sub edi, ecx
    rdi = t173;

    // 0x180ffa547: or edi, r8d
    rdi = t174;

    // 0x180ffa54a: add edi, ebx
    rdi = t175;

    // 0x180ffa54c: add eax, r8d
    rax = t176;

    // 0x180ffa54f: add eax, esi
    rax = t177;

    // 0x180ffa551: sub eax, ecx
    rax = t178;

    // 0x180ffa553: sub eax, edi
    rax = t179;

    // 0x180ffa55f: and r10, rcx
    r10 = t180;

    // 0x180ffa562: shl rax, 0x34
    rax = t181;

    // 0x180ffa566: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3938;

    // 0x180ffa56d: sub r10, rcx
    r10 = t182;

    // 0x180ffa570: add r10, rax
    r10 = t183;

    // 0x180ffa573: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4860;

    // 0x180ffa57e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3925;

    // 0x180ffa585: sub rax, rcx
    rax = t184;

    // 0x180ffa588: sub rax, r10
    rax = v8727;

    // 0x180ffa58b: mov r8, qword ptr [rbp - 0x98]
    r8 = v5030;

    // 0x180ffa592: imul rax, r8
    rax = v8735;

    // 0x180ffa596: add rax, r10
    rax = v8745;

    // 0x180ffa599: add rcx, rax
    rcx = t185;

    // 0x180ffa59c: neg rax
    rax = t186;

    // 0x180ffa5a7: add rax, rcx
    rax = v8757;

    // 0x180ffa5bc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7750;

    // 0x180ffa5c0: imul rax, rdx
    rax = v8796;

    // 0x180ffa5d1: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v3953;

    // 0x180ffa5eb: imul rax, rdx
    rax = v8829;

    // 0x180ffa604: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3992;

    // 0x180ffa61c: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3979;

    // 0x180ffa63e: mov rax, qword ptr [rbp - 0x50]
    rax = v2798;

    // 0x180ffa647: mov dl, byte ptr [rbp - 1]
    rdx = t187;

    // 0x180ffa64a: and dl, byte ptr [rbp - 2]
    rdx = t188;

    // 0x180ffa64d: and dl, byte ptr [rbp - 3]
    rdx = t189;

    // 0x180ffa656: movzx edx, dl
    rdx = t190;

    // 0x180ffa659: mov rax, qword ptr [rbp - 0xb0]
    rax = v2891;

    // 0x180ffa662: or rdx, rsi
    rdx = v8929;

    // 0x180ffa671: or rax, rdx
    rax = v8949;

    // 0x180ffa674: imul rdi, rax
    rdi = v8881;

    // 0x180ffa678: mul rcx
    rax = v8873;

    // 0x180ffa67b: or rdx, rdi
    rdx = v8977;

    // 0x180ffa6ad: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5308;

    // 0x180ffa6b5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5812;

    // 0x180ffa6bc: sub rdx, rax
    rdx = v9047;

    // 0x180ffa6c9: add rcx, rdx
    rcx = t191;

    // 0x180ffa6cc: mov r10, qword ptr [rbp - 0x38]
    r10 = v6022;

    // 0x180ffa6d4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5925;

    // 0x180ffa6db: sub rdx, rax
    rdx = v9073;

    // 0x180ffa6de: sub rdx, rcx
    rdx = v9075;

    // 0x180ffa6ee: add rax, qword ptr [rbp - 0xe8]
    rax = v3847;

    // 0x180ffa6f5: add rax, rcx
    rax = v9101;

    // 0x180ffa705: mov r11, qword ptr [rbp - 0x48]
    r11 = v6072;

    // 0x180ffa70d: add rcx, rdx
    rcx = v9119;

    // 0x180ffa734: add rax, rcx
    rax = v9158;

    // 0x180ffa73b: sub rcx, rax
    rcx = v9154;

    // 0x180ffa748: add rdx, rcx
    rdx = v9180;

    // 0x180ffa74b: imul rdx, r8
    rdx = v9182;

    // 0x180ffa763: sub rcx, rsi
    rcx = v9194;

    // 0x180ffa77b: sub rcx, rdi
    rcx = v9216;

    // 0x180ffa78f: sub rcx, r8
    rcx = v9238;

    // 0x180ffa796: add rax, qword ptr [rbp - 0x188]
    rax = v3536;

    // 0x180ffa7a0: add rax, rsi
    rax = v9280;

    // 0x180ffa7a3: add rax, rdi
    rax = v9288;

    // 0x180ffa7a6: add rax, r8
    rax = v9296;

    // 0x180ffa7a9: add rax, rcx
    rax = v9304;

    // 0x180ffa7c3: pop rbp
    rbp = v2057;

    // 0x1803e5453: mov rsp, r12
    rsp = v8511;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8526;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8539;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7717;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8565;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8777;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8814;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8845;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v9370;

    // 0x180019c53: mov rbp, rdx
    rbp = v9380;

    // 0x180019c56: mov rsi, rcx
    rsi = v9378;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4388;

    // 0x180019c6b: mov rdi, r9
    rdi = v9392;

    // 0x180019c6e: imul rdi, rdx
    rdi = t192;

    // 0x180019c72: mov r8, rdi
    r8 = v9558;

    // 0x180019c75: shr r8, 0x20
    r8 = t193;

    // 0x180019c79: mov rcx, rdi
    rcx = v9558;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t194;

    // 0x180019c80: shr r8, cl
    r8 = t195;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9597;

    // 0x180019c97: sub rcx, r12
    rcx = v9599;

    // 0x180019ca3: xor rdi, r8
    rdi = t196;

    // 0x180019ca6: imul rdi, rdx
    rdi = t197;

    // 0x180019caa: xor rdi, r9
    rdi = t198;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9595;

    // 0x180019cb8: sub rcx, r13
    rcx = v9649;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9552;

    // 0x180019cc4: sub rax, r13
    rax = v9597;

    // 0x180019cd1: imul rcx, rdi
    rcx = t199;

    // 0x180019cdf: xor r15, rcx
    r15 = t200;

    // 0x180019ce7: mov rbp, rax
    rbp = v9672;

    // 0x180019cea: mov ecx, r15d
    rcx = t201;

    // 0x180019cfa: imul rcx, rdi
    rcx = t202;

    // 0x180019d08: xor rdx, rcx
    rdx = t203;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9726;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9733;

    // 0x180019d11: add rbp, rax
    rbp = v9672;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9670;

    // 0x180019d23: cmova rbp, rdx
    rbp = t204;

    // 0x180019d31: imul rax, rdi
    rax = t205;

    // 0x180019d44: xor rcx, r9
    rcx = t206;

    // 0x180019d47: xor rcx, rax
    rcx = t207;

    // 0x180019d54: imul rax, rdi
    rax = t208;

    // 0x180019d5f: sub r8, rax
    r8 = t209;

    // 0x180019d62: mov rdx, rbp
    rdx = v9779;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee7f = t217;
    *(uint8_t*)0x7fff001fee7e = t218;
    *(uint8_t*)0x7fff001fee7d = t219;
    *(uint8_t*)0x7fff001fee7c = t220;
    *(uint8_t*)0x7fff001fee7b = t221;
    *(uint8_t*)0x7fff001fee7a = t222;
    *(uint8_t*)0x7fff001fee79 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001feebf = t231;
    *(uint8_t*)0x7fff001feebe = t232;
    *(uint8_t*)0x7fff001feebd = t233;
    *(uint8_t*)0x7fff001feebc = t234;
    *(uint8_t*)0x7fff001feebb = t235;
    *(uint8_t*)0x7fff001feeba = t236;
    *(uint8_t*)0x7fff001feeb9 = t237;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t238;
    *(uint8_t*)0x7fff001feec6 = t239;
    *(uint8_t*)0x7fff001feec5 = t240;
    *(uint8_t*)0x7fff001feec4 = t241;
    *(uint8_t*)0x7fff001feec3 = t242;
    *(uint8_t*)0x7fff001feec2 = t243;
    *(uint8_t*)0x7fff001feec1 = t244;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t245;
    *(uint8_t*)0x7fff001feee6 = t246;
    *(uint8_t*)0x7fff001feee5 = t247;
    *(uint8_t*)0x7fff001feee4 = t248;
    *(uint8_t*)0x7fff001feee3 = t249;
    *(uint8_t*)0x7fff001feee2 = t250;
    *(uint8_t*)0x7fff001feee1 = t251;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t252;
    *(uint8_t*)0x7fff001feefe = t253;
    *(uint8_t*)0x7fff001feefd = t254;
    *(uint8_t*)0x7fff001feefc = t255;
    *(uint8_t*)0x7fff001feefb = t256;
    *(uint8_t*)0x7fff001feefa = t257;
    *(uint8_t*)0x7fff001feef9 = t258;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t259;
    *(uint8_t*)0x7fff001fef0e = t260;
    *(uint8_t*)0x7fff001fef0d = t261;
    *(uint8_t*)0x7fff001fef0c = t262;
    *(uint8_t*)0x7fff001fef0b = t263;
    *(uint8_t*)0x7fff001fef0a = t264;
    *(uint8_t*)0x7fff001fef09 = t265;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t280;
    *(uint8_t*)0x7fff001fef7e = t281;
    *(uint8_t*)0x7fff001fef7d = t282;
    *(uint8_t*)0x7fff001fef7c = t283;
    *(uint8_t*)0x7fff001fef7b = t284;
    *(uint8_t*)0x7fff001fef7a = t285;
    *(uint8_t*)0x7fff001fef79 = t286;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t287;
    *(uint8_t*)0x7fff001fefbe = t288;
    *(uint8_t*)0x7fff001fefbd = t289;
    *(uint8_t*)0x7fff001fefbc = t290;
    *(uint8_t*)0x7fff001fefbb = t291;
    *(uint8_t*)0x7fff001fefba = t292;
    *(uint8_t*)0x7fff001fefb9 = t293;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c5f5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180024928: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180024939: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ff93bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ff93ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe4dd98658daea45;

    // 0x180ff93f2: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180ff9402: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ab0cd265d6ef476;

    // 0x180ff9408: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x180ff9418: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ab0cd265d6ef475;

    // 0x180ff941e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x180ff942e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe4dd98658daea46;

    // 0x180ff9435: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2891;

    // 0x180ff9449: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xab;
    *(uint8_t*)0x7fff001fede6 = 0xf8;
    *(uint8_t*)0x7fff001fede5 = 0x67;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0x53;
    *(uint8_t*)0x7fff001fede2 = 0x3;
    *(uint8_t*)0x7fff001fede1 = 0x5b;
    *(uint64_t*)0x7fff001fede0 = v2798;

    // 0x180ff9477: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x180ff953a: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3116;

    // 0x180ff956d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaaf6a11ad415b98c;

    // 0x180ff957a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3280;

    // 0x180ff95ab: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180ff962a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3327;

    // 0x180ff9663: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3536;

    // 0x180ff966d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3397;

    // 0x180ff9689: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x180ff96c7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ff96cf: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x180ff96e9: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x5;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0x18;
    *(uint8_t*)0x7fff001fedbc = 0x95;
    *(uint64_t*)0x7fff001fedb8 = v3703;

    // 0x180ff96f2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3724;

    // 0x180ff9726: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x3f;
    *(uint8_t*)0x7fff001fecc6 = 0x95;
    *(uint8_t*)0x7fff001fecc5 = 0xf5;
    *(uint8_t*)0x7fff001fecc4 = 0x59;
    *(uint8_t*)0x7fff001fecc3 = 0xa6;
    *(uint8_t*)0x7fff001fecc2 = 0xcb;
    *(uint8_t*)0x7fff001fecc1 = 0x4c;
    *(uint64_t*)0x7fff001fecc0 = v3776;

    // 0x180ff973f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x6;
    *(uint8_t*)0x7fff001fecbe = 0xb;
    *(uint8_t*)0x7fff001fecbd = 0xe7;
    *(uint8_t*)0x7fff001fecbc = 0x6a;
    *(uint8_t*)0x7fff001fecbb = 0x5d;
    *(uint8_t*)0x7fff001fecba = 0x99;
    *(uint8_t*)0x7fff001fecb9 = 0xe3;
    *(uint64_t*)0x7fff001fecb8 = v3803;

    // 0x180ff974d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3824;

    // 0x180ff975e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0x52;
    *(uint8_t*)0x7fff001fed4c = 0xf2;
    *(uint8_t*)0x7fff001fed4b = 0x56;
    *(uint8_t*)0x7fff001fed4a = 0x47;
    *(uint8_t*)0x7fff001fed49 = 0x3e;
    *(uint64_t*)0x7fff001fed48 = v3847;

    // 0x180ff9769: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t294;
    *(uint8_t*)0x7fff001fee16 = t295;
    *(uint8_t*)0x7fff001fee15 = t296;
    *(uint8_t*)0x7fff001fee14 = t297;
    *(uint8_t*)0x7fff001fee13 = t298;
    *(uint8_t*)0x7fff001fee12 = t299;
    *(uint8_t*)0x7fff001fee11 = t300;
    *(uint64_t*)0x7fff001fee10 = v3860;

    // 0x180ff9771: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t301;
    *(uint8_t*)0x7fff001fedce = t302;
    *(uint8_t*)0x7fff001fedcd = t303;
    *(uint8_t*)0x7fff001fedcc = t304;
    *(uint8_t*)0x7fff001fedcb = t305;
    *(uint8_t*)0x7fff001fedca = t306;
    *(uint8_t*)0x7fff001fedc9 = t307;
    *(uint64_t*)0x7fff001fedc8 = v3873;

    // 0x180ff977c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t308;
    *(uint8_t*)0x7fff001fedc6 = t309;
    *(uint8_t*)0x7fff001fedc5 = t310;
    *(uint8_t*)0x7fff001fedc4 = t311;
    *(uint8_t*)0x7fff001fedc3 = t312;
    *(uint8_t*)0x7fff001fedc2 = t313;
    *(uint8_t*)0x7fff001fedc1 = t314;
    *(uint64_t*)0x7fff001fedc0 = v3886;

    // 0x180ff9787: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3899;

    // 0x180ff9792: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v3912;

    // 0x180ff979d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t322;
    *(uint8_t*)0x7fff001fed5e = t323;
    *(uint8_t*)0x7fff001fed5d = t324;
    *(uint8_t*)0x7fff001fed5c = t325;
    *(uint8_t*)0x7fff001fed5b = t326;
    *(uint8_t*)0x7fff001fed5a = t327;
    *(uint8_t*)0x7fff001fed59 = t328;
    *(uint64_t*)0x7fff001fed58 = v3925;

    // 0x180ff97ab: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t329;
    *(uint8_t*)0x7fff001fecde = t330;
    *(uint8_t*)0x7fff001fecdd = t331;
    *(uint8_t*)0x7fff001fecdc = t332;
    *(uint8_t*)0x7fff001fecdb = t333;
    *(uint8_t*)0x7fff001fecda = t334;
    *(uint8_t*)0x7fff001fecd9 = t335;
    *(uint64_t*)0x7fff001fecd8 = v3938;

    // 0x180ff97c0: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t336;
    *(uint8_t*)0x7fff001fed46 = t337;
    *(uint8_t*)0x7fff001fed45 = t338;
    *(uint8_t*)0x7fff001fed44 = t339;
    *(uint8_t*)0x7fff001fed43 = t340;
    *(uint8_t*)0x7fff001fed42 = t341;
    *(uint8_t*)0x7fff001fed41 = t342;
    *(uint64_t*)0x7fff001fed40 = v3953;

    // 0x180ff97ce: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t343;
    *(uint8_t*)0x7fff001fed8e = t344;
    *(uint8_t*)0x7fff001fed8d = t345;
    *(uint8_t*)0x7fff001fed8c = t346;
    *(uint8_t*)0x7fff001fed8b = t347;
    *(uint8_t*)0x7fff001fed8a = t348;
    *(uint8_t*)0x7fff001fed89 = t349;
    *(uint64_t*)0x7fff001fed88 = v3966;

    // 0x180ff97dc: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3979;

    // 0x180ff97ea: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3992;

    // 0x180ff98ac: movdqu xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x6;
    *(uint8_t*)0x7fff001fec96 = 0xb;
    *(uint8_t*)0x7fff001fec95 = 0xe7;
    *(uint8_t*)0x7fff001fec94 = 0x6a;
    *(uint8_t*)0x7fff001fec93 = 0x5d;
    *(uint8_t*)0x7fff001fec92 = 0x99;
    *(uint8_t*)0x7fff001fec91 = 0xe3;
    *(uint128_t*)0x7fff001fec90 = 0x60be76a5d99e31e;

    // 0x180ff9959: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v4388;

    // 0x180ff9ac8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x738eafea2958d730;

    // 0x180ff9af5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4860;

    // 0x180ff9b7a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5030;

    // 0x180ff9ba7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5085;

    // 0x180ff9bec: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5172;

    // 0x180ff9c06: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4007;

    // 0x180ff9c41: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6a85c039742943cf;

    // 0x180ff9c47: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x180ff9c5c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5308;

    // 0x180ff9c8f: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x40;
    *(uint8_t*)0x7fff001fece6 = 0x22;
    *(uint8_t*)0x7fff001fece5 = 0xbe;
    *(uint8_t*)0x7fff001fece4 = 0x67;
    *(uint8_t*)0x7fff001fece3 = 0xce;
    *(uint8_t*)0x7fff001fece2 = 0xdd;
    *(uint8_t*)0x7fff001fece1 = 0x4b;
    *(uint64_t*)0x7fff001fece0 = v5377;

    // 0x180ff9cb4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5427;

    // 0x180ff9d37: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5573;

    // 0x180ff9d4f: cmp r12, rax
    *(bytes<0>*)<sym> = t350;

    // 0x180ff9d55: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t351;
    *(uint8_t*)0x7fff001fee2e = t351;

    // 0x180ff9d91: cmp r11, rax
    *(bytes<0>*)<sym> = t352;

    // 0x180ff9d98: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t353;
    *(uint8_t*)0x7fff001fee2d = t353;

    // 0x180ff9dd5: cmp r11, rax
    *(bytes<0>*)<sym> = t354;

    // 0x180ff9ddc: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t355;
    *(uint8_t*)0x7fff001fee2f = t355;

    // 0x180ff9e0f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t356;
    *(uint8_t*)0x7fff001fecee = t357;
    *(uint8_t*)0x7fff001feced = t358;
    *(uint8_t*)0x7fff001fecec = t359;
    *(uint8_t*)0x7fff001feceb = t360;
    *(uint8_t*)0x7fff001fecea = t361;
    *(uint8_t*)0x7fff001fece9 = t362;
    *(uint64_t*)0x7fff001fece8 = v5812;

    // 0x180ff9e63: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xbe;
    *(uint8_t*)0x7fff001fecf6 = 0x9;
    *(uint8_t*)0x7fff001fecf5 = 0xdc;
    *(uint8_t*)0x7fff001fecf4 = 0x9d;
    *(uint8_t*)0x7fff001fecf3 = 0x18;
    *(uint8_t*)0x7fff001fecf2 = 0x47;
    *(uint8_t*)0x7fff001fecf1 = 0xfd;
    *(uint64_t*)0x7fff001fecf0 = v5925;

    // 0x180ff9e87: mov edx, r12d
    *(bytes<0>*)<sym> = t363;

    // 0x180ff9e8f: movzx esi, dl
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x180ff9e95: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6022;

    // 0x180ff9ecb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6072;

    // 0x180ff9ed2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xf6;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0x6d;
    *(uint8_t*)0x7fff001feddc = 0x4f;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x83;
    *(uint8_t*)0x7fff001fedd9 = 0xfe;
    *(uint64_t*)0x7fff001fedd8 = v6106;

    // 0x180ff9f41: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xc9;
    *(uint8_t*)0x7fff001fed36 = 0xc5;
    *(uint8_t*)0x7fff001fed35 = 0x26;
    *(uint8_t*)0x7fff001fed34 = 0x43;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0xa9;
    *(uint64_t*)0x7fff001fed30 = v6227;

    // 0x180ff9f65: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x1f;
    *(uint8_t*)0x7fff001fed75 = 0xf0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x1ff000;

    // 0x180ff9f83: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6306;

    // 0x180ff9f8d: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint8_t*)0x7fff001fed70 = 0xc0;
    *(uint32_t*)0x7fff001fed70 = 0x1fffc0;

    // 0x180ff9fa2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180ff9fbf: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6410;

    // 0x180ff9fd0: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x180ff9fd9: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x180ffa02c: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6574;

    // 0x180ffa03a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v6592;

    // 0x180ffa042: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6610;

    // 0x180ffa053: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t366;
    *(uint8_t*)0x7fff001fed8e = t367;
    *(uint8_t*)0x7fff001fed8d = t368;
    *(uint8_t*)0x7fff001fed8c = t369;
    *(uint8_t*)0x7fff001fed8b = t370;
    *(uint8_t*)0x7fff001fed8a = t371;
    *(uint8_t*)0x7fff001fed89 = t372;
    *(uint64_t*)0x7fff001fed88 = v6640;

    // 0x180ffa07d: and ecx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x180ffa07f: add ecx, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x180ffa081: lea r13d, [rax + rsi]
    *(bytes<0>*)<sym> = t375;

    // 0x180ffa088: sub r13d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x180ffa093: mov ecx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x180ffa09b: and ecx, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x180ffa0a0: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = t379;
    *(uint8_t*)0x7fff001fed6e = t380;
    *(uint8_t*)0x7fff001fed6d = t381;
    *(uint8_t*)0x7fff001fed6c = t382;
    *(uint32_t*)0x7fff001fed6c = v6740;

    // 0x180ffa0a6: and edx, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x180ffa0a9: and r13d, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x180ffa0b6: mov ebx, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x180ffa0bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v6777;

    // 0x180ffa0bf: and ebx, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x180ffa0d3: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t394;
    *(uint8_t*)0x7fff001fed16 = t395;
    *(uint8_t*)0x7fff001fed15 = t396;
    *(uint8_t*)0x7fff001fed14 = t397;
    *(uint8_t*)0x7fff001fed13 = t398;
    *(uint8_t*)0x7fff001fed12 = t399;
    *(uint8_t*)0x7fff001fed11 = t400;
    *(uint64_t*)0x7fff001fed10 = v6821;

    // 0x180ffa0e1: and ecx, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x180ffa0e7: cmp edi, edx
    *(bytes<0>*)<sym> = t402;

    // 0x180ffa0f0: cmp r13d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x180ffa0f7: lea r11d, [r8 + rsi]
    *(bytes<0>*)<sym> = t404;

    // 0x180ffa0fb: add r11d, r10d
    *(bytes<0>*)<sym> = t405;

    // 0x180ffa101: sub r11d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x180ffa104: sub r11d, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x180ffa11f: and r12d, eax
    *(bytes<0>*)<sym> = t408;

    // 0x180ffa127: and r15d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x180ffa12a: and esi, eax
    *(bytes<0>*)<sym> = t410;

    // 0x180ffa136: cmp ebx, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x180ffa13c: add r8d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x180ffa141: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t413;

    // 0x180ffa14b: and ebx, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x180ffa14e: or ebx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x180ffa152: cmp esi, r15d
    *(bytes<0>*)<sym> = t416;

    // 0x180ffa158: add ecx, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x180ffa15b: neg ecx
    *(bytes<0>*)<sym> = t418;

    // 0x180ffa15f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t419;

    // 0x180ffa169: and esi, r9d
    *(bytes<0>*)<sym> = t420;

    // 0x180ffa16c: or esi, eax
    *(bytes<0>*)<sym> = t421;

    // 0x180ffa16e: add esi, r12d
    *(bytes<0>*)<sym> = t422;

    // 0x180ffa171: add r11d, edi
    *(bytes<0>*)<sym> = t423;

    // 0x180ffa174: add r11d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x180ffa177: sub r11d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x180ffa225: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t426;
    *(uint8_t*)0x7fff001feda6 = t427;
    *(uint8_t*)0x7fff001feda5 = t428;
    *(uint8_t*)0x7fff001feda4 = t429;
    *(uint8_t*)0x7fff001feda3 = t430;
    *(uint8_t*)0x7fff001feda2 = t431;
    *(uint8_t*)0x7fff001feda1 = t432;
    *(uint64_t*)0x7fff001feda0 = v7359;

    // 0x180ffa265: cmp dword ptr [rbp - 0xbc], eax
    *(bytes<0>*)<sym> = 0xfe6a0091;

    // 0x180ffa291: cmp dword ptr [rbp - 0xc0], esi
    *(bytes<0>*)<sym> = 0xfc811083;

    // 0x180ffa29c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x37eef7d;

    // 0x180ffa33c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7750;

    // 0x180ffa360: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7784;

    // 0x180ffa384: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7812;

    // 0x180ffa3a8: and eax, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x180ffa3aa: add eax, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180ffa3ac: lea esi, [r9 + r14]
    *(bytes<0>*)<sym> = t435;

    // 0x180ffa3b0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7844;

    // 0x180ffa3b4: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t436;

    // 0x180ffa3b8: sub r10d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x180ffa3bd: sub esi, eax
    *(bytes<0>*)<sym> = t438;

    // 0x180ffa3c2: or esi, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x180ffa3c8: sub r10d, esi
    *(bytes<0>*)<sym> = t440;

    // 0x180ffa3d1: and ebx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t441;

    // 0x180ffa3e1: and ecx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x180ffa3e3: and r14d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x180ffa3e6: and r8d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x180ffa3e9: and r10d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x180ffa3f0: and r12d, 0x3f
    *(bytes<0>*)<sym> = t446;

    // 0x180ffa3f4: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v7994;

    // 0x180ffa401: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x80;
    *(uint8_t*)0x7fff001fedf1 = 0xae;
    *(uint32_t*)0x7fff001fedf0 = 0x80ae63;

    // 0x180ffa40a: cmp dword ptr [rbp - 0xc4], ecx
    *(bytes<0>*)<sym> = t454;

    // 0x180ffa416: cmp eax, r14d
    *(bytes<0>*)<sym> = t455;

    // 0x180ffa41c: mov esi, edx
    *(bytes<0>*)<sym> = t456;

    // 0x180ffa41e: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t456;

    // 0x180ffa424: cmp r8d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x180ffa42b: lea edx, [r9 + r12]
    *(bytes<0>*)<sym> = t458;

    // 0x180ffa42f: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t459;

    // 0x180ffa433: sub eax, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x180ffa435: add eax, edi
    *(bytes<0>*)<sym> = t461;

    // 0x180ffa437: add eax, esi
    *(bytes<0>*)<sym> = t462;

    // 0x180ffa439: sub eax, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x180ffa443: and esi, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x180ffa445: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint32_t*)0x7fff001fedd0 = v8149;

    // 0x180ffa448: add edx, edi
    *(bytes<0>*)<sym> = t468;

    // 0x180ffa44d: and r8d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x180ffa450: sub edx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x180ffa452: sub edx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x180ffa458: and r12d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x180ffa460: or r13d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x180ffa465: cmp r10d, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x180ffa46b: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t475;

    // 0x180ffa46e: add r13d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x180ffa471: sub eax, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x180ffa474: and esi, eax
    *(bytes<0>*)<sym> = t478;

    // 0x180ffa476: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = t479;
    *(uint8_t*)0x7fff001fedca = t480;
    *(uint8_t*)0x7fff001fedc9 = t481;
    *(uint32_t*)0x7fff001fedc8 = v8263;

    // 0x180ffa480: shr qword ptr [rbp - 0x10], 0x34
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0xb;
    *(uint64_t*)0x7fff001fee20 = 0xbeb;

    // 0x180ffa485: shr qword ptr [rbp - 0x30], 0x34
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = 0x420;

    // 0x180ffa48d: cmp dword ptr [rbp - 0x20], r8d
    *(bytes<0>*)<sym> = t482;

    // 0x180ffa495: add r9d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x180ffa49a: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t484;

    // 0x180ffa4a4: and eax, edi
    *(bytes<0>*)<sym> = t485;

    // 0x180ffa4a6: or eax, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x180ffa4b0: cmp dword ptr [rbp - 0x40], r14d
    *(bytes<0>*)<sym> = t487;

    // 0x180ffa4b8: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t456;

    // 0x180ffa4bb: add edx, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x180ffa4bf: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t489;

    // 0x180ffa4c9: and esi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x180ffa4cb: or esi, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x180ffa4d1: cmp r12d, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x180ffa4da: add ebx, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x180ffa4e0: and ecx, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x180ffa4e3: or ecx, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x180ffa4e8: cmp dword ptr [rbp - 0x68], r14d
    *(bytes<0>*)<sym> = t496;

    // 0x180ffa4f7: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xf6;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0x4f;
    *(uint8_t*)0x7fff001fee43 = 0x1;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v8513;

    // 0x180ffa502: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t497;
    *(uint8_t*)0x7fff001fee7e = t498;
    *(uint8_t*)0x7fff001fee7d = t499;
    *(uint8_t*)0x7fff001fee7c = t500;
    *(uint8_t*)0x7fff001fee7b = t501;
    *(uint8_t*)0x7fff001fee7a = t502;
    *(uint8_t*)0x7fff001fee79 = t503;
    *(uint64_t*)0x7fff001fee78 = v8526;

    // 0x180ffa50e: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t504;
    *(uint8_t*)0x7fff001feebe = t505;
    *(uint8_t*)0x7fff001feebd = t506;
    *(uint8_t*)0x7fff001feebc = t507;
    *(uint8_t*)0x7fff001feebb = t508;
    *(uint8_t*)0x7fff001feeba = t509;
    *(uint8_t*)0x7fff001feeb9 = t510;
    *(uint64_t*)0x7fff001feeb8 = v8539;

    // 0x180ffa513: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t511;
    *(uint8_t*)0x7fff001feec6 = t512;
    *(uint8_t*)0x7fff001feec5 = t513;
    *(uint8_t*)0x7fff001feec4 = t514;
    *(uint8_t*)0x7fff001feec3 = t515;
    *(uint8_t*)0x7fff001feec2 = t516;
    *(uint8_t*)0x7fff001feec1 = t517;
    *(uint64_t*)0x7fff001feec0 = v7717;

    // 0x180ffa523: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8565;

    // 0x180ffa52d: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t518;

    // 0x180ffa537: and ebx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t519;

    // 0x180ffa53a: or ebx, edi
    *(bytes<0>*)<sym> = t520;

    // 0x180ffa53c: add eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t521;

    // 0x180ffa541: sub edi, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x180ffa547: or edi, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x180ffa54a: add edi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x180ffa54c: add eax, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x180ffa54f: add eax, esi
    *(bytes<0>*)<sym> = t526;

    // 0x180ffa551: sub eax, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x180ffa553: sub eax, edi
    *(bytes<0>*)<sym> = t528;

    // 0x180ffa5aa: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v8777;

    // 0x180ffa5d9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v8814;

    // 0x180ffa636: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8845;

    // 0x180ffa656: movzx edx, dl
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x180ffa68c: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9001;

    // 0x180ffa694: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8993;

    // 0x180ffa710: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9133;

    // 0x1803e5456: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x1803e545b;

    // 0x1803e5463: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x1803e5468;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v9386;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v9390;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v9410;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9400;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t566;
    *(uint8_t*)0x7fff001fefd6 = t567;
    *(uint8_t*)0x7fff001fefd5 = t568;
    *(uint8_t*)0x7fff001fefd4 = t569;
    *(uint8_t*)0x7fff001fefd3 = t570;
    *(uint8_t*)0x7fff001fefd2 = t571;
    *(uint8_t*)0x7fff001fefd1 = t572;
    *(uint64_t*)0x7fff001fefd0 = v9406;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t573;
    *(uint8_t*)0x7fff001fefce = t574;
    *(uint8_t*)0x7fff001fefcd = t575;
    *(uint8_t*)0x7fff001fefcc = t576;
    *(uint8_t*)0x7fff001fefcb = t577;
    *(uint8_t*)0x7fff001fefca = t578;
    *(uint8_t*)0x7fff001fefc9 = t579;
    *(uint64_t*)0x7fff001fefc8 = v9364;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t580;
    *(uint8_t*)0x7fff001fefc6 = t581;
    *(uint8_t*)0x7fff001fefc5 = t582;
    *(uint8_t*)0x7fff001fefc4 = t583;
    *(uint8_t*)0x7fff001fefc3 = t584;
    *(uint8_t*)0x7fff001fefc2 = t585;
    *(uint8_t*)0x7fff001fefc1 = t586;
    *(uint64_t*)0x7fff001fefc0 = v9420;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t587;
    *(uint8_t*)0x7fff001fefbe = t588;
    *(uint8_t*)0x7fff001fefbd = t589;
    *(uint8_t*)0x7fff001fefbc = t590;
    *(uint8_t*)0x7fff001fefbb = t591;
    *(uint8_t*)0x7fff001fefba = t592;
    *(uint8_t*)0x7fff001fefb9 = t593;
    *(uint64_t*)0x7fff001fefb8 = v9398;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9552;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9552;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v9546;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9651;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t601;
    *(uint8_t*)0x7fff001fef86 = t602;
    *(uint8_t*)0x7fff001fef85 = t603;
    *(uint8_t*)0x7fff001fef84 = t604;
    *(uint8_t*)0x7fff001fef83 = t605;
    *(uint8_t*)0x7fff001fef82 = t606;
    *(uint8_t*)0x7fff001fef81 = t607;
    *(uint64_t*)0x7fff001fef80 = v9548;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffff9ffffffffc00;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x60;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x4;
    *(uint64_t*)0x7fff001fefa8 = v9670;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t610;
    *(uint8_t*)0x7fff001fefa6 = t611;
    *(uint8_t*)0x7fff001fefa5 = t612;
    *(uint8_t*)0x7fff001fefa4 = t613;
    *(uint8_t*)0x7fff001fefa3 = t614;
    *(uint8_t*)0x7fff001fefa2 = t615;
    *(uint8_t*)0x7fff001fefa1 = t616;
    *(uint64_t*)0x7fff001fefa0 = v9392;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;
```
