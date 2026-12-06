# Devirtualized pseudocode — chain driver_14043ff0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ff0e` |
| seed | `0x2f7a55426550bdf2` |
| insns_emulated | `3881` |
| expected_insns | `1223` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1448` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1157 |
| raw mem_writes | 6398 |
| stmts after lifting | 2447 |
| constant-only writes before fold | 1398 |
| constant-only writes after fold  | 1398 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x144a
```

## CSE common sub-expressions

```
    t1 = (v2942 & v2796)
    t2 = (v3012 >> 0x25)
    t3 = (v5075 & v5060)
    t4 = (v5084 >> 0x1b)
    t5 = (v5088 & v5060)
    t6 = (v5086 >> 0x36)
    t7 = zext<?>(v5136)
    t8 = (v5066 * v5077)
    t9 = (v5141 * v5095)
   t10 = (v5151 << 0x1b)
   t11 = (v5077 * v5122)
   t12 = (v5164 << 0x1b)
   t13 = (v5166 + v5143)
   t14 = (v5173 + v5153)
   t15 = (v5181 & v5191)
   t16 = (v5191 & v5183)
   t17 = (v5209 & v5207)
   t18 = (v5183 + v5218)
   t19 = (v5220 & v5207)
   t20 = zext<?>(v5235)
   t21 = zext<?>(v5251)
   t22 = zext<?>(v5254)
   t23 = (v5218 >> 0x26)
   t24 = (v5275 >> 0x26)
   t25 = (v5160 >> 0x1b)
   t26 = (v5147 >> 0x1b)
   t27 = concat(0x0, (((~(v5307) & ~(v5311)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5315)
   t29 = zext<?>(v5324)
   t30 = zext<?>(v5333)
   t31 = zext<?>(v5342)
   t32 = zext<?>(v5359)
   t33 = zext<?>(v5368)
   t34 = zext<?>(v5384)
   t35 = zext<?>(v5393)
   t36 = (v5394 << 0x26)
   t37 = (v5402 | v5228)
   t38 = (v5439 + v5409)
   t39 = (v5472 - v5457)
   t40 = (v5488 + v5480)
   t41 = (v5498 + v5457)
   t42 = (v5514 + v5506)
   t43 = (v5626 ^ v5622)
   t44 = (v5628 * v5622)
   t45 = (v5639 >> 0x3c)
   t46 = (v5648 >> 0x20)
   t47 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
   t48 = (v5666 ^ v5664)
   t49 = (v5668 * v5664)
   t50 = (v5679 >> 0x3c)
   t51 = (v5688 >> 0x20)
   t52 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t53 = (v5657 ^ v5635)
   t54 = (v5704 * v5622)
   t55 = (v5697 ^ v5675)
   t56 = (v5715 * v5664)
   t57 = (v5722 ^ v5711)
   t58 = concat(0x0, ((v5762 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5766)
   t60 = (v5778 ^ v5776)
   t61 = (v5780 * v5776)
   t62 = (v5791 >> 0x3c)
   t63 = (v5800 >> 0x20)
   t64 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
   t65 = (v5809 ^ v5787)
   t66 = (v5816 * v5776)
   t67 = (v5823 ^ v5711)
   t68 = concat(0xe075ea6be0e802, ((v5842 == 1) ? 0x1 : 0x0))
   t69 = (v5852 ^ v5850)
   t70 = (v5854 * v5850)
   t71 = (v5865 >> 0x3c)
   t72 = (v5874 >> 0x20)
   t73 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
   t74 = (v5883 ^ v5861)
   t75 = (v5890 * v5850)
   t76 = zext<?>(v5901)
   t77 = concat(extract<63:8>(v5902), (((v5842 == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0)))
   t78 = (v5897 ^ v5711)
   t79 = concat(0x0, ((v5933 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5937)
   t81 = (v5949 ^ v5947)
   t82 = (v5951 * v5947)
   t83 = (v5962 >> 0x3c)
   t84 = (v5971 >> 0x20)
   t85 = (v5973 >> (zext<64>(extract<7:0>(v5964)) & 0x3f))
   t86 = (v5980 ^ v5958)
   t87 = (v5987 * v5947)
   t88 = (v5994 ^ v5711)
   t89 = (v6016 - v5736)
   t90 = (v6026 + v6018)
   t91 = zext<?>(v6037)
   t92 = zext<?>(v6040)
   t93 = (v6028 * v6041)
   t94 = (v6059 + v5736)
   t95 = (v6197 - v6105)
   t96 = (v6512 - v6105)
   t97 = (v6514 - v6207)
   t98 = (v6530 + v6522)
   t99 = (v6207 + v6105)
  t100 = (v6571 - v6552)
  t101 = (v6865 - v6627)
  t102 = (v6953 - v6925)
  t103 = (v6925 + v3499)
  t104 = (v6967 + v6975)
  t105 = (v7006 - v5624)
  t106 = (v7018 + v5624)
  t107 = (v7030 - v7022)
  t108 = (v7040 * v7032)
  t109 = -(v7022)
  t110 = (v7046 - v7042)
  t111 = (v7032 - v7042)
  t112 = (v7066 - v7062)
  t113 = (v7086 & v7082)
  t114 = (v7088 + v7088)
  t115 = (v7084 + v7082)
  t116 = (v7103 - v7095)
  t117 = (v7105 & v7141)
  t118 = (v7150 >> 0x2a)
  t119 = (v7084 >> 0x29)
  t120 = zext<?>(v7166)
  t121 = (v7107 & v7141)
  t122 = concat(0x0, (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v7200)
  t124 = zext<?>(v7216)
  t125 = zext<?>(v7242)
  t126 = zext<?>(v7251)
  t127 = (v7252 << 0x2a)
  t128 = (v7260 | v7176)
  t129 = (v7274 - v7022)
  t130 = (v7276 - v7042)
  t131 = (v7042 + v7022)
  t132 = (v7300 - v7062)
  t133 = (v7292 + v7062)
  t134 = (v7389 - v7391)
  t135 = (v7414 | v7430)
  t136 = (v7446 | v3946)
  t137 = (v7448 * v7393)
  t138 = (v7455 + v7391)
  t139 = (v7636 * v7610)
  t140 = (v7591 + v7643)
  t141 = (v7655 - v7647)
  t142 = (v7657 + v7608)
  t143 = (v7610 - v7643)
  t144 = (v7680 - v7690)
  t145 = (v7690 + v7647)
  t146 = (v7714 + v7706)
  t147 = (v7772 - v7267)
  t148 = (v7782 + v7267)
  t149 = zext<?>(v7869)
  t150 = concat(extract<63:8>(v7870), (((v5933 == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v7880)
  t152 = zext<?>(v7883)
  t153 = zext<?>(v7886)
  t154 = zext<?>(v7949)
  t155 = (v7964 * v7957)
  t156 = (v7957 * v7811)
  t157 = extract<127:64>((zext<?>(v7957) * 0xffff9ffffffffc00))
  t158 = (v7975 + v7966)
  t159 = (v7970 + v7807)
  t160 = (v7977 + zext<?>(v7987))
  t161 = (v8022 * v8024)
  t162 = (v8026 + v8014)
  t163 = (v8014 + v8024)
  t164 = (v8038 - v8046)
  t165 = (v8050 * v7439)
  t166 = (v8046 + v4055)
  t167 = (v8062 + v8058)
  t168 = concat(extract<63:8>(v8433), 0x0)
  t169 = (v8524 + v5998)
  t170 = (v8526 + v8538)
  t171 = (v8546 * v8554)
  t172 = (v8517 + v8556)
  t173 = (v8538 - v8556)
  t174 = (v8576 - v8560)
  t175 = (v8608 - v8592)
  t176 = (v8640 + v8632)
  t177 = (v8812 * v8554)
  t178 = (v8798 - v8820)
  t179 = (v8832 + v8824)
  t180 = (v8824 - v8842)
  t181 = (v8854 + v8846)
  t182 = (v8876 + v8868)
  t183 = (v8898 + v8890)
  t184 = (v8920 + v8912)
  t185 = (v8934 + v8820)
  t186 = (v8942 + v8842)
  t187 = (v8982 + v6985)
  t188 = (v8998 + v8990)
  t189 = zext<?>(v9090)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2796)
  t275 = extract<55:48>(v2796)
  t276 = extract<47:40>(v2796)
  t277 = extract<39:32>(v2796)
  t278 = extract<31:24>(v2796)
  t279 = extract<23:16>(v2796)
  t280 = extract<15:8>(v2796)
  t281 = extract<63:56>(v3512)
  t282 = extract<55:48>(v3512)
  t283 = extract<47:40>(v3512)
  t284 = extract<39:32>(v3512)
  t285 = extract<31:24>(v3512)
  t286 = extract<23:16>(v3512)
  t287 = extract<15:8>(v3512)
  t288 = extract<63:56>(v3525)
  t289 = extract<55:48>(v3525)
  t290 = extract<47:40>(v3525)
  t291 = extract<39:32>(v3525)
  t292 = extract<31:24>(v3525)
  t293 = extract<23:16>(v3525)
  t294 = extract<15:8>(v3525)
  t295 = extract<63:56>(v3538)
  t296 = extract<55:48>(v3538)
  t297 = extract<47:40>(v3538)
  t298 = extract<39:32>(v3538)
  t299 = extract<31:24>(v3538)
  t300 = extract<23:16>(v3538)
  t301 = extract<15:8>(v3538)
  t302 = extract<63:56>(v3551)
  t303 = extract<55:48>(v3551)
  t304 = extract<47:40>(v3551)
  t305 = extract<39:32>(v3551)
  t306 = extract<31:24>(v3551)
  t307 = extract<23:16>(v3551)
  t308 = extract<15:8>(v3551)
  t309 = extract<63:56>(v3577)
  t310 = extract<55:48>(v3577)
  t311 = extract<47:40>(v3577)
  t312 = extract<39:32>(v3577)
  t313 = extract<31:24>(v3577)
  t314 = extract<23:16>(v3577)
  t315 = extract<15:8>(v3577)
  t316 = extract<63:56>(v3616)
  t317 = extract<55:48>(v3616)
  t318 = extract<47:40>(v3616)
  t319 = extract<39:32>(v3616)
  t320 = extract<31:24>(v3616)
  t321 = extract<23:16>(v3616)
  t322 = extract<15:8>(v3616)
  t323 = (extract<31:0>(v5129) * 0xb361fe)
  t324 = (extract<31:0>(v5095) * 0x79d05)
  t325 = extract<31:0>(v5249)
  t326 = (v5251 * 0x182)
  t327 = (v5143 - v5193)
  t328 = (v5136 + v5235)
  t329 = (extract<31:0>(v5284) + v5315)
  t330 = (extract<31:0>(v5291) + v5254)
  t331 = (v5333 + v5324)
  t332 = (v5200 - v5193)
  t333 = ((extract<31:0>(v5313) + v5342) + zext<?>(v5353))
  t334 = (v5359 << 0x10)
  t335 = (v5228 - v5211)
  t336 = ((extract<31:0>(v5277) + extract<31:0>(v5268)) + zext<?>(v5378))
  t337 = (v5384 + v5368)
  t338 = extract<63:56>(v5409)
  t339 = extract<55:48>(v5409)
  t340 = extract<47:40>(v5409)
  t341 = extract<39:32>(v5409)
  t342 = extract<31:24>(v5409)
  t343 = extract<23:16>(v5409)
  t344 = extract<15:8>(v5409)
  t345 = extract<63:56>(v5572)
  t346 = extract<55:48>(v5572)
  t347 = extract<47:40>(v5572)
  t348 = extract<39:32>(v5572)
  t349 = extract<31:24>(v5572)
  t350 = extract<23:16>(v5572)
  t351 = extract<15:8>(v5572)
  t352 = (v5740 - v5747)
  t353 = extract<31:0>(v5764)
  t354 = ((v5762 == 1) ? 0x1 : 0x0)
  t355 = (v5827 - v5834)
  t356 = ((v5842 == 1) ? 0x1 : 0x0)
  t357 = extract<31:0>(v5844)
  t358 = (v5911 - v5918)
  t359 = extract<31:0>(v5935)
  t360 = ((v5933 == 1) ? 0x1 : 0x0)
  t361 = extract<63:56>(v5998)
  t362 = extract<55:48>(v5998)
  t363 = extract<47:40>(v5998)
  t364 = extract<39:32>(v5998)
  t365 = extract<31:24>(v5998)
  t366 = extract<23:16>(v5998)
  t367 = extract<15:8>(v5998)
  t368 = (((v5842 == 1) ? 0x1 : 0x0) & ((v5762 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v6036)
  t370 = (v6037 & v5937)
  t371 = extract<63:56>(v6041)
  t372 = extract<55:48>(v6041)
  t373 = extract<47:40>(v6041)
  t374 = extract<39:32>(v6041)
  t375 = extract<31:24>(v6040)
  t376 = extract<23:16>(v6040)
  t377 = extract<15:8>(v6040)
  t378 = extract<63:56>(v6985)
  t379 = extract<55:48>(v6985)
  t380 = extract<47:40>(v6985)
  t381 = extract<39:32>(v6985)
  t382 = extract<31:24>(v6985)
  t383 = extract<23:16>(v6985)
  t384 = extract<15:8>(v6985)
  t385 = (extract<31:0>(v7159) & 0x74648)
  t386 = (v7176 - v7143)
  t387 = (extract<31:0>(v7198) | v7166)
  t388 = (v7143 - v7082)
  t389 = (extract<31:0>(v7152) + zext<?>(v7210))
  t390 = extract<63:56>(v7229)
  t391 = extract<55:48>(v7229)
  t392 = extract<47:40>(v7229)
  t393 = extract<39:32>(v7229)
  t394 = extract<31:24>(v7229)
  t395 = extract<23:16>(v7229)
  t396 = extract<15:8>(v7229)
  t397 = (v7216 - v7200)
  t398 = (v7242 + 0x3a324)
  t399 = extract<63:56>(v7370)
  t400 = extract<55:48>(v7370)
  t401 = extract<47:40>(v7370)
  t402 = extract<39:32>(v7370)
  t403 = extract<31:24>(v7370)
  t404 = extract<23:16>(v7370)
  t405 = extract<15:8>(v7370)
  t406 = extract<63:56>(v7459)
  t407 = extract<55:48>(v7459)
  t408 = extract<47:40>(v7459)
  t409 = extract<39:32>(v7459)
  t410 = extract<31:24>(v7459)
  t411 = extract<23:16>(v7459)
  t412 = extract<15:8>(v7459)
  t413 = extract<63:56>(v7724)
  t414 = extract<55:48>(v7724)
  t415 = extract<47:40>(v7724)
  t416 = extract<39:32>(v7724)
  t417 = extract<31:24>(v7724)
  t418 = extract<23:16>(v7724)
  t419 = extract<15:8>(v7724)
  t420 = extract<63:56>(v7786)
  t421 = extract<55:48>(v7786)
  t422 = extract<47:40>(v7786)
  t423 = extract<39:32>(v7786)
  t424 = extract<31:24>(v7786)
  t425 = extract<23:16>(v7786)
  t426 = extract<15:8>(v7786)
  t427 = (((v5933 == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v7879)
  t429 = (v7883 & v7880)
  t430 = (v7886 | 0x1)
  t431 = extract<63:56>(v7985)
  t432 = extract<55:48>(v7985)
  t433 = extract<47:40>(v7985)
  t434 = extract<39:32>(v7985)
  t435 = extract<31:24>(v7985)
  t436 = extract<23:16>(v7985)
  t437 = extract<15:8>(v7985)
  t438 = extract<63:56>(v8357)
  t439 = extract<55:48>(v8357)
  t440 = extract<47:40>(v8357)
  t441 = extract<39:32>(v8357)
  t442 = extract<31:24>(v8357)
  t443 = extract<23:16>(v8357)
  t444 = extract<15:8>(v8357)
  t445 = extract<63:56>(v8370)
  t446 = extract<55:48>(v8370)
  t447 = extract<47:40>(v8370)
  t448 = extract<39:32>(v8370)
  t449 = extract<31:24>(v8370)
  t450 = extract<23:16>(v8370)
  t451 = extract<15:8>(v8370)
  t452 = extract<63:56>(v8383)
  t453 = extract<55:48>(v8383)
  t454 = extract<47:40>(v8383)
  t455 = extract<39:32>(v8383)
  t456 = extract<31:24>(v8383)
  t457 = extract<23:16>(v8383)
  t458 = extract<15:8>(v8383)
  t459 = extract<63:56>(v8396)
  t460 = extract<55:48>(v8396)
  t461 = extract<47:40>(v8396)
  t462 = extract<39:32>(v8396)
  t463 = extract<31:24>(v8396)
  t464 = extract<23:16>(v8396)
  t465 = extract<15:8>(v8396)
  t466 = extract<63:56>(v8409)
  t467 = extract<55:48>(v8409)
  t468 = extract<47:40>(v8409)
  t469 = extract<39:32>(v8409)
  t470 = extract<31:24>(v8409)
  t471 = extract<23:16>(v8409)
  t472 = extract<15:8>(v8409)
  t473 = extract<63:56>(v8004)
  t474 = extract<55:48>(v8004)
  t475 = extract<47:40>(v8004)
  t476 = extract<39:32>(v8004)
  t477 = extract<31:24>(v8004)
  t478 = extract<23:16>(v8004)
  t479 = extract<15:8>(v8004)
  t480 = extract<63:56>(v8433)
  t481 = extract<55:48>(v8433)
  t482 = extract<47:40>(v8433)
  t483 = extract<39:32>(v8433)
  t484 = extract<31:24>(v8433)
  t485 = extract<23:16>(v8433)
  t486 = extract<15:8>(v8433)
  t487 = extract<63:56>(v8070)
  t488 = extract<55:48>(v8070)
  t489 = extract<47:40>(v8070)
  t490 = extract<39:32>(v8070)
  t491 = extract<31:24>(v8070)
  t492 = extract<23:16>(v8070)
  t493 = extract<15:8>(v8070)
  t494 = extract<63:56>(v8656)
  t495 = extract<55:48>(v8656)
  t496 = extract<47:40>(v8656)
  t497 = extract<39:32>(v8656)
  t498 = extract<31:24>(v8656)
  t499 = extract<23:16>(v8656)
  t500 = extract<15:8>(v8656)
  t501 = concat(v8423, v8424, v8425, v8426, v8427, v8428, v8429, v8430, v8436, v8437, v8438, v8439, v8440, v8441, v8442, v8443)
  t502 = extract<7:0>(v9068)
  t503 = (0x2 * extract<7:0>(v9068))
  t504 = (0x3 * extract<7:0>(v9068))
  t505 = (0x4 * extract<7:0>(v9068))
  t506 = (0x5 * extract<7:0>(v9068))
  t507 = (0x6 * extract<7:0>(v9068))
  t508 = (0x7 * extract<7:0>(v9068))
  t509 = (0x8 * extract<7:0>(v9068))
  t510 = (0x9 * extract<7:0>(v9068))
  t511 = (0xa * extract<7:0>(v9068))
  t512 = (0xb * extract<7:0>(v9068))
  t513 = (0xc * extract<7:0>(v9068))
  t514 = (0xd * extract<7:0>(v9068))
  t515 = (0xe * extract<7:0>(v9068))
  t516 = (0xf * extract<7:0>(v9068))
  t517 = (0x10 * extract<7:0>(v9068))
  t518 = (0x11 * extract<7:0>(v9068))
  t519 = (0x12 * extract<7:0>(v9068))
  t520 = (0x13 * extract<7:0>(v9068))
  t521 = (0x14 * extract<7:0>(v9068))
  t522 = (0x15 * extract<7:0>(v9068))
  t523 = (0x16 * extract<7:0>(v9068))
  t524 = (0x17 * extract<7:0>(v9068))
  t525 = (0x18 * extract<7:0>(v9068))
  t526 = (0x19 * extract<7:0>(v9068))
  t527 = (0x1a * extract<7:0>(v9068))
  t528 = (0x1b * extract<7:0>(v9068))
  t529 = (0x1c * extract<7:0>(v9068))
  t530 = (0x1d * extract<7:0>(v9068))
  t531 = (0x1e * extract<7:0>(v9068))
  t532 = (0x1f * extract<7:0>(v9068))
  t533 = (0x20 * extract<7:0>(v9068))
  t534 = (0x21 * extract<7:0>(v9068))
  t535 = (0x22 * extract<7:0>(v9068))
  t536 = (0x23 * extract<7:0>(v9068))
  t537 = (0x24 * extract<7:0>(v9068))
  t538 = (0x25 * extract<7:0>(v9068))
  t539 = (0x26 * extract<7:0>(v9068))
  t540 = (0x27 * extract<7:0>(v9068))
  t541 = (0x28 * extract<7:0>(v9068))
  t542 = (0x29 * extract<7:0>(v9068))
  t543 = (0x2a * extract<7:0>(v9068))
  t544 = (0x2b * extract<7:0>(v9068))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14277be34: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14126973d: mov rbp, rsp
    rbp = v2770;

    // 0x141269747: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14126974f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141269757: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14126975f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1412697a0: mov rax, rcx
    rax = v2792;

    // 0x1412697a3: mov r8, rcx
    r8 = v2792;

    // 0x1412697b4: mov rdx, rax
    rdx = v2864;

    // 0x1412697bb: mov rax, rcx
    rax = v2870;

    // 0x1412697ce: imul rcx, rdi
    rcx = v2914;

    // 0x1412697e2: mov rcx, r9
    rcx = v2794;

    // 0x1412697e8: and rax, rsi
    rax = t1;

    // 0x1412697ee: mov rdi, rax
    rdi = v2960;

    // 0x1412697f1: mov rcx, rdx
    rcx = v2961;

    // 0x141269816: mov rax, rsi
    rax = v2796;

    // 0x14126981d: shr rax, 0x25
    rax = t2;

    // 0x141269821: mov r10, r9
    r10 = v2794;

    // 0x14126982b: mov r8, rax
    r8 = v3045;

    // 0x14126982e: mov r9, rdx
    r9 = v3046;

    // 0x141269831: mov rdx, r10
    rdx = v3032;

    // 0x141269838: mov rax, rsi
    rax = v2796;

    // 0x14126983e: add rax, r8
    rax = v3050;

    // 0x14126984d: add rax, rdi
    rax = v2965;

    // 0x14126985a: mov rdi, r12
    rdi = v2999;

    // 0x141269867: mov r8, rax
    r8 = v3100;

    // 0x14126988b: mov r13, rax
    r13 = v3100;

    // 0x141269898: mov r10, r12
    r10 = v2999;

    // 0x141269921: mov r9, qword ptr [rbp - 0x40]
    r9 = v2794;

    // 0x141269925: mov r8, r9
    r8 = v3436;

    // 0x141269928: xor r8, rdi
    r8 = v3434;

    // 0x14126992f: mov rcx, r8
    rcx = v3447;

    // 0x141269936: mov rax, r8
    rax = v3447;

    // 0x141269940: btr rsi, 0x3f
    rsi = v3334;

    // 0x141269945: or rsi, rdx
    rsi = v3477;

    // 0x14126994f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x141269956: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x141269960: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x14126996b: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x141269976: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x14126997e: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x141269989: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x141269997: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x1412699be: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x1412699eb: mov rsi, r9
    rsi = v3436;

    // 0x1412699ee: xor rsi, rdx
    rsi = v3653;

    // 0x1412699f5: mov rcx, rsi
    rcx = v3664;

    // 0x1412699fc: mov r8, rsi
    r8 = v3664;

    // 0x141269a1a: mov rsi, r9
    rsi = v3436;

    // 0x141269a1d: mov r11, r9
    r11 = v3436;

    // 0x141269a20: xor rsi, rdx
    rsi = v3711;

    // 0x141269a27: mov rcx, rsi
    rcx = v3724;

    // 0x141269a2e: mov rdi, rsi
    rdi = v3724;

    // 0x141269a4f: mov rbx, r8
    rbx = v3700;

    // 0x141269a6d: mov r15, qword ptr [rbp - 0x50]
    r15 = v2798;

    // 0x141269a7b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2864;

    // 0x141269a91: or r9, rcx
    r9 = v3755;

    // 0x141269aa9: mov r10, r11
    r10 = v3715;

    // 0x141269aac: mov r13, r11
    r13 = v3715;

    // 0x141269aaf: xor r10, r9
    r10 = v3862;

    // 0x141269ab6: mov rcx, r10
    rcx = v3875;

    // 0x141269abd: mov r14, r10
    r14 = v3875;

    // 0x141269af6: imul rcx, r9
    rcx = v3953;

    // 0x141269b07: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2851;

    // 0x141269b0b: imul r8, rdi
    r8 = v3967;

    // 0x141269b2b: mov r10, r15
    r10 = v3804;

    // 0x141269b3e: mov r8, rcx
    r8 = v4022;

    // 0x141269b52: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3564;

    // 0x141269b5f: mov rsi, rcx
    rsi = v4055;

    // 0x141269b77: imul rax, r9
    rax = v4086;

    // 0x141269b7b: mov r14, r9
    r14 = v3946;

    // 0x141269b93: imul rcx, rdi
    rcx = v4117;

    // 0x141269ba9: mov rdi, r10
    rdi = v4011;

    // 0x141269bcb: mov r10, r8
    r10 = v4169;

    // 0x141269bfa: sub rsi, rcx
    rsi = v4238;

    // 0x141269c00: add rax, rcx
    rax = v4254;

    // 0x141269c09: mov r13, r9
    r13 = v4236;

    // 0x141269c17: add rax, rsi
    rax = v4262;

    // 0x141269c34: mov r8, rdx
    r8 = v3817;

    // 0x141269c4b: add r9, rsi
    r9 = v4312;

    // 0x141269c79: imul r10, r14
    r10 = v4380;

    // 0x141269c80: mov r14, r12
    r14 = v3815;

    // 0x141269c92: mov r10, qword ptr [rbp - 0x58]
    r10 = v2851;

    // 0x141269c96: imul rsi, r10
    rsi = v4412;

    // 0x141269ca7: add r8, r9
    r8 = v4458;

    // 0x141269caa: mov r9, rdi
    r9 = v4158;

    // 0x141269cf7: mov r13, qword ptr [rbp - 0x70]
    r13 = v4169;

    // 0x141269cff: sub rsi, r8
    rsi = v4555;

    // 0x141269d05: add rax, r8
    rax = v4577;

    // 0x141269d0c: add rax, rsi
    rax = v4585;

    // 0x141269d3f: mov r15, qword ptr [rbp - 0x10]
    r15 = v2870;

    // 0x141269d46: sub r8, r9
    r8 = v4636;

    // 0x141269d4c: add rsi, r9
    rsi = v4652;

    // 0x141269d53: add rsi, r8
    rsi = v4660;

    // 0x141269d89: sub rsi, r8
    rsi = v4718;

    // 0x141269d8f: add rax, r8
    rax = v4734;

    // 0x141269d96: add rax, rsi
    rax = v4742;

    // 0x141269dcb: sub rax, rdx
    rax = v4793;

    // 0x141269dd5: add rsi, rdx
    rsi = v4817;

    // 0x141269dd8: add rsi, rax
    rsi = v4825;

    // 0x141269dec: mov rcx, r11
    rcx = v4078;

    // 0x141269e0c: mov rdx, r11
    rdx = v4078;

    // 0x141269e1f: imul r8, qword ptr [rbp - 0x28]
    r8 = v4873;

    // 0x141269e35: add rax, rsi
    rax = v4926;

    // 0x141269e62: add rcx, rdx
    rcx = v4983;

    // 0x141269e65: imul rax, r10
    rax = v4944;

    // 0x141269e84: add r8, rdx
    r8 = v5029;

    // 0x141269e93: mov rsi, r9
    rsi = v4764;

    // 0x141269e96: mov r8, r9
    r8 = v4764;

    // 0x141269e9c: mov rax, qword ptr [rbp - 0x48]
    rax = v3538;

    // 0x141269ea0: mov rdx, rax
    rdx = v5073;

    // 0x141269ea3: and rdx, rcx
    rdx = t3;

    // 0x141269ea6: mov r10, rax
    r10 = v5073;

    // 0x141269ea9: mov r14, rax
    r14 = v5073;

    // 0x141269eac: shr r10, 0x1b
    r10 = t4;

    // 0x141269eb0: and r10, rcx
    r10 = t5;

    // 0x141269eb3: mov rax, r9
    rax = v4764;

    // 0x141269ec1: shr r14, 0x36
    r14 = t6;

    // 0x141269ec5: imul r14d, r8d
    r14 = t7;

    // 0x141269ec9: mov r11, r8
    r11 = v5066;

    // 0x141269ecc: imul r8, rdx
    r8 = t8;

    // 0x141269ed0: imul r11, r10
    r11 = t9;

    // 0x141269ed4: mov r9, r11
    r9 = v5147;

    // 0x141269ed7: shl r9, 0x1b
    r9 = t10;

    // 0x141269edb: imul rdx, rax
    rdx = t11;

    // 0x141269edf: mov rdi, rdx
    rdi = v5160;

    // 0x141269ee2: shl rdi, 0x1b
    rdi = t12;

    // 0x141269ee6: add rdi, r8
    rdi = t13;

    // 0x141269ee9: mov rbx, rdi
    rbx = v5173;

    // 0x141269eec: add rdi, r9
    rdi = t14;

    // 0x141269ef9: and rbx, r12
    rbx = t15;

    // 0x141269efc: and r12, rdi
    r12 = t16;

    // 0x141269f09: mov r15, rdi
    r15 = v5183;

    // 0x141269f0c: and r15, rcx
    r15 = t17;

    // 0x141269f0f: mov r13, qword ptr [rbp - 0x38]
    r13 = v2796;

    // 0x141269f13: add rdi, r13
    rdi = t18;

    // 0x141269f16: and rdi, rcx
    rdi = t19;

    // 0x141269f19: imul r10d, eax
    r10 = t20;

    // 0x141269f1d: mov rax, rsi
    rax = v5062;

    // 0x141269f24: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3538;

    // 0x141269f28: mov esi, ecx
    rsi = t21;

    // 0x141269f2a: imul esi, eax
    rsi = t22;

    // 0x141269f3b: shr r13, 0x26
    r13 = t23;

    // 0x141269f3f: mov r9, r12
    r9 = v5200;

    // 0x141269f42: shr r9, 0x26
    r9 = t24;

    // 0x141269f46: shr rdx, 0x1b
    rdx = t25;

    // 0x141269f4a: shr r11, 0x1b
    r11 = t26;

    // 0x141269f53: seta al
    rax = t27;

    // 0x141269f56: add r14d, r10d
    r14 = t28;

    // 0x141269f59: add edx, r14d
    rdx = t29;

    // 0x141269f5c: add r11d, esi
    r11 = t30;

    // 0x141269f5f: add r11d, edx
    r11 = t31;

    // 0x141269f65: adc eax, r11d
    rax = t32;

    // 0x141269f68: shl eax, 0x10
    rax = t33;

    // 0x141269f6e: adc r9d, r13d
    r9 = t34;

    // 0x141269f71: add r9d, eax
    r9 = t35;

    // 0x141269f74: shl r9, 0x26
    r9 = t36;

    // 0x141269f78: or r9, rdi
    r9 = t37;

    // 0x141269f82: mov rax, qword ptr [rbp - 0xc0]
    rax = v2969;

    // 0x141269f99: add rsi, r9
    rsi = t38;

    // 0x141269f9c: mov r14, qword ptr [rbp - 0x58]
    r14 = v2851;

    // 0x141269fa0: imul rsi, r14
    rsi = v5447;

    // 0x141269fae: mov r12, qword ptr [rbp - 0x50]
    r12 = v2798;

    // 0x141269fb8: sub rax, rsi
    rax = t39;

    // 0x141269fc5: add rdx, rax
    rdx = t40;

    // 0x141269fcc: add rcx, rsi
    rcx = t41;

    // 0x141269fd9: add rax, rcx
    rax = t42;

    // 0x141269fdc: mov r8, rax
    r8 = v5516;

    // 0x141269fee: mov r15, qword ptr [rbp - 0x40]
    r15 = v2794;

    // 0x141269ff2: mov rsi, r15
    rsi = v5532;

    // 0x141269ff5: xor rsi, rax
    rsi = v5530;

    // 0x141269ffc: mov rcx, rsi
    rcx = v5543;

    // 0x14126a003: mov rdi, rsi
    rdi = v5543;

    // 0x14126a00d: add r8, rdx
    r8 = v5524;

    // 0x14126a022: mov r10, rdi
    r10 = v5602;

    // 0x14126a036: mov r13, qword ptr [rbp - 0x60]
    r13 = v3577;

    // 0x14126a03a: mov rsi, r13
    rsi = v5624;

    // 0x14126a03d: xor rsi, rax
    rsi = t43;

    // 0x14126a040: imul rsi, rax
    rsi = t44;

    // 0x14126a044: mov rcx, rsi
    rcx = v5635;

    // 0x14126a047: shr rcx, 0x3c
    rcx = t45;

    // 0x14126a04b: mov rdx, rsi
    rdx = v5635;

    // 0x14126a04e: shr rdx, 0x20
    rdx = t46;

    // 0x14126a052: shr rdx, cl
    rdx = t47;

    // 0x14126a05f: mov r8, r13
    r8 = v5624;

    // 0x14126a062: xor r8, rdi
    r8 = t48;

    // 0x14126a065: imul r8, rdi
    r8 = t49;

    // 0x14126a069: mov rcx, r8
    rcx = v5675;

    // 0x14126a06c: shr rcx, 0x3c
    rcx = t50;

    // 0x14126a070: mov r9, r8
    r9 = v5675;

    // 0x14126a073: shr r9, 0x20
    r9 = t51;

    // 0x14126a077: shr r9, cl
    r9 = t52;

    // 0x14126a07a: xor rdx, rsi
    rdx = t53;

    // 0x14126a07d: imul rdx, rax
    rdx = t54;

    // 0x14126a081: xor r9, r8
    r9 = t55;

    // 0x14126a084: imul r9, rdi
    r9 = t56;

    // 0x14126a095: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5728;

    // 0x14126a09a: xor r9, rdx
    r9 = t57;

    // 0x14126a0ac: sete cl
    rcx = t58;

    // 0x14126a0af: mov r9d, ecx
    r9 = t59;

    // 0x14126a0c2: mov rdi, r13
    rdi = v5624;

    // 0x14126a0c5: xor rdi, rax
    rdi = t60;

    // 0x14126a0c8: imul rdi, rax
    rdi = t61;

    // 0x14126a0cc: mov rcx, rdi
    rcx = v5787;

    // 0x14126a0cf: shr rcx, 0x3c
    rcx = t62;

    // 0x14126a0d3: mov r8, rdi
    r8 = v5787;

    // 0x14126a0d6: shr r8, 0x20
    r8 = t63;

    // 0x14126a0da: shr r8, cl
    r8 = t64;

    // 0x14126a0dd: xor r8, rdi
    r8 = t65;

    // 0x14126a0e0: imul r8, rax
    r8 = t66;

    // 0x14126a0e4: xor r8, rdx
    r8 = t67;

    // 0x14126a0f4: sete r10b
    r10 = t68;

    // 0x14126a106: mov rdi, r13
    rdi = v5624;

    // 0x14126a109: xor rdi, rax
    rdi = t69;

    // 0x14126a10c: imul rdi, rax
    rdi = t70;

    // 0x14126a110: mov rcx, rdi
    rcx = v5861;

    // 0x14126a113: shr rcx, 0x3c
    rcx = t71;

    // 0x14126a117: mov r8, rdi
    r8 = v5861;

    // 0x14126a11a: shr r8, 0x20
    r8 = t72;

    // 0x14126a11e: shr r8, cl
    r8 = t73;

    // 0x14126a121: xor r8, rdi
    r8 = t74;

    // 0x14126a124: imul r8, rax
    r8 = t75;

    // 0x14126a128: mov eax, r10d
    rax = t76;

    // 0x14126a12b: and al, r9b
    rax = t77;

    // 0x14126a12e: xor r8, rdx
    r8 = t78;

    // 0x14126a140: sete dil
    rdi = t79;

    // 0x14126a144: mov r10d, edi
    r10 = t80;

    // 0x14126a157: mov r8, r13
    r8 = v5624;

    // 0x14126a15a: xor r8, rdi
    r8 = t81;

    // 0x14126a15d: imul r8, rdi
    r8 = t82;

    // 0x14126a161: mov rcx, r8
    rcx = v5958;

    // 0x14126a164: shr rcx, 0x3c
    rcx = t83;

    // 0x14126a168: mov r9, r8
    r9 = v5958;

    // 0x14126a16b: shr r9, 0x20
    r9 = t84;

    // 0x14126a16f: shr r9, cl
    r9 = t85;

    // 0x14126a172: xor r9, r8
    r9 = t86;

    // 0x14126a175: imul r9, rdi
    r9 = t87;

    // 0x14126a179: xor r9, rdx
    r9 = t88;

    // 0x14126a183: mov rcx, r9
    rcx = v5998;

    // 0x14126a186: sub rcx, rsi
    rcx = t89;

    // 0x14126a193: add rdx, rcx
    rdx = t90;

    // 0x14126a196: movzx eax, al
    rax = t91;

    // 0x14126a199: and eax, r10d
    rax = t92;

    // 0x14126a1a0: imul rdx, rax
    rdx = t93;

    // 0x14126a1ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v4764;

    // 0x14126a1b2: mov r8, r11
    r8 = v6065;

    // 0x14126a1bc: mov rcx, r8
    rcx = v6076;

    // 0x14126a1c3: mov rax, r8
    rax = v6076;

    // 0x14126a1cd: add rdx, rsi
    rdx = t94;

    // 0x14126a1e1: mov r8, r11
    r8 = v6065;

    // 0x14126a1eb: mov rcx, r8
    rcx = v6135;

    // 0x14126a1f2: mov rdi, r8
    rdi = v6135;

    // 0x14126a206: mov r10, r14
    r10 = v5455;

    // 0x14126a21a: sub rsi, rdx
    rsi = t95;

    // 0x14126a21d: imul rsi, rcx
    rsi = v6199;

    // 0x14126a246: mov r8, r11
    r8 = v6065;

    // 0x14126a250: mov rcx, r8
    rcx = v6255;

    // 0x14126a257: mov r9, r8
    r9 = v6255;

    // 0x14126a292: mov r9, r11
    r9 = v6065;

    // 0x14126a29c: mov rcx, r9
    rcx = v6348;

    // 0x14126a2a3: mov r10, r9
    r10 = v6348;

    // 0x14126a2d9: mov r9, rcx
    r9 = v6425;

    // 0x14126a2f4: mov rcx, r11
    rcx = v6454;

    // 0x14126a2fb: mov r8, r11
    r8 = v6454;

    // 0x14126a316: mov rax, r8
    rax = v6494;

    // 0x14126a319: sub rax, rdx
    rax = t96;

    // 0x14126a31c: sub rax, rsi
    rax = t97;

    // 0x14126a329: add rcx, rax
    rcx = t98;

    // 0x14126a32c: add rsi, rdx
    rsi = t99;

    // 0x14126a333: add rsi, rcx
    rsi = v6540;

    // 0x14126a339: mov r11, qword ptr [rbp - 0x70]
    r11 = v4169;

    // 0x14126a34a: sub rdx, rsi
    rdx = t100;

    // 0x14126a35f: mov r8, r15
    r8 = v5532;

    // 0x14126a362: xor r8, rdi
    r8 = v6587;

    // 0x14126a369: mov rcx, r8
    rcx = v6598;

    // 0x14126a370: mov rax, r8
    rax = v6598;

    // 0x14126a37a: add rdx, rsi
    rdx = v6552;

    // 0x14126a38e: mov rdi, r15
    rdi = v5532;

    // 0x14126a391: xor rdi, rsi
    rdi = v6646;

    // 0x14126a398: mov rcx, rdi
    rcx = v6657;

    // 0x14126a39f: mov r8, rdi
    r8 = v6657;

    // 0x14126a3ca: mov r9, r15
    r9 = v5532;

    // 0x14126a3cd: xor r9, r8
    r9 = v6713;

    // 0x14126a3d4: mov rcx, r9
    rcx = v6724;

    // 0x14126a3db: mov rdi, r9
    rdi = v6724;

    // 0x14126a3f9: mov r9, r15
    r9 = v5532;

    // 0x14126a3fc: xor r9, r8
    r9 = v6771;

    // 0x14126a403: mov rcx, r9
    rcx = v6782;

    // 0x14126a40a: mov r10, r9
    r10 = v6782;

    // 0x14126a43e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4236;

    // 0x14126a44f: sub rdi, rdx
    rdi = t101;

    // 0x14126a470: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4833;

    // 0x14126a483: add rdi, rdx
    rdi = v6627;

    // 0x14126a499: sub rax, rdi
    rax = t102;

    // 0x14126a4a0: add rdi, qword ptr [rbp - 0xb8]
    rdi = t103;

    // 0x14126a4b1: add rdi, rdx
    rdi = t104;

    // 0x14126a4b4: add rdi, rax
    rdi = v6977;

    // 0x14126a4d0: sub rsi, r13
    rsi = t105;

    // 0x14126a4d3: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7010;

    // 0x14126a4d8: add rsi, r13
    rsi = t106;

    // 0x14126a4db: mov r10, qword ptr [rbp - 0x108]
    r10 = v3512;

    // 0x14126a4e2: sub r10, rsi
    r10 = t107;

    // 0x14126a4e5: mov r13, qword ptr [rbp - 0x30]
    r13 = v6041;

    // 0x14126a4e9: imul r13, r10
    r13 = t108;

    // 0x14126a4ed: sub rcx, rsi
    rcx = t109;

    // 0x14126a4f0: sub rcx, r13
    rcx = t110;

    // 0x14126a4f3: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7054;

    // 0x14126a4f8: sub r10, r13
    r10 = t111;

    // 0x14126a4fb: sub r10, rcx
    r10 = t112;

    // 0x14126a508: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3551;

    // 0x14126a50c: mov rax, rbx
    rax = v7084;

    // 0x14126a50f: and rax, r9
    rax = t113;

    // 0x14126a512: add rax, rax
    rax = t114;

    // 0x14126a515: lea r8, [rbx + r9]
    r8 = t115;

    // 0x14126a519: mov r11, r8
    r11 = v7103;

    // 0x14126a51c: sub r8, rax
    r8 = t116;

    // 0x14126a51f: mov r15, qword ptr [rbp - 0x98]
    r15 = v6425;

    // 0x14126a526: mov rax, r15
    rax = v7115;

    // 0x14126a530: or rax, r14
    rax = v6581;

    // 0x14126a541: and r11, rdi
    r11 = t117;

    // 0x14126a544: mov rdx, rbx
    rdx = v7084;

    // 0x14126a547: shr rdx, 0x2a
    rdx = t118;

    // 0x14126a54b: shr rbx, 0x29
    rbx = t119;

    // 0x14126a54f: and ebx, 0x74648
    rbx = t120;

    // 0x14126a555: mov r12, rbx
    r12 = v7167;

    // 0x14126a558: and r8, rdi
    r8 = t121;

    // 0x14126a560: seta bl
    rbx = t122;

    // 0x14126a563: or ebx, r12d
    rbx = t123;

    // 0x14126a569: adc edx, 0
    rdx = t124;

    // 0x14126a576: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5041;

    // 0x14126a57d: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5572;

    // 0x14126a588: sub edx, ebx
    rdx = t125;

    // 0x14126a58a: add edx, 0x3a324
    rdx = t126;

    // 0x14126a590: shl rdx, 0x2a
    rdx = t127;

    // 0x14126a594: or rdx, r8
    rdx = t128;

    // 0x14126a597: mov r8, rdx
    r8 = v7267;

    // 0x14126a59a: sub r8, rsi
    r8 = t129;

    // 0x14126a59d: sub r8, r13
    r8 = t130;

    // 0x14126a5a0: add r13, rsi
    r13 = t131;

    // 0x14126a5a3: sub r8, rax
    r8 = v7284;

    // 0x14126a5a6: sub r8, rcx
    r8 = t132;

    // 0x14126a5a9: add r13, rcx
    r13 = t133;

    // 0x14126a5ac: mov rcx, r10
    rcx = v7074;

    // 0x14126a5af: sub rcx, rax
    rcx = v7324;

    // 0x14126a5b2: add r13, rax
    r13 = v7316;

    // 0x14126a5b5: mov rax, qword ptr [rbp - 0x18]
    rax = v6875;

    // 0x14126a5bd: sub rcx, r8
    rcx = v7326;

    // 0x14126a5c0: add r13, r8
    r13 = v7334;

    // 0x14126a5c3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6935;

    // 0x14126a5cb: add r13, rcx
    r13 = v7356;

    // 0x14126a5d2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3525;

    // 0x14126a5d9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3538;

    // 0x14126a5dd: sub rcx, rsi
    rcx = t134;

    // 0x14126a5e0: mov r8, r14
    r8 = v6581;

    // 0x14126a5e3: or r8, rax
    r8 = v7342;

    // 0x14126a5e6: mov r10, r8
    r10 = v7403;

    // 0x14126a5e9: mov r14, qword ptr [rbp - 0x38]
    r14 = v6179;

    // 0x14126a5ed: or r10, r14
    r10 = v7412;

    // 0x14126a5f0: mov rax, r15
    rax = v7115;

    // 0x14126a5f3: or rax, rdi
    rax = v7364;

    // 0x14126a5f6: mov r13, qword ptr [rbp - 0x30]
    r13 = v6041;

    // 0x14126a5fa: or r10, r13
    r10 = t135;

    // 0x14126a5fd: or r10, rax
    r10 = v7432;

    // 0x14126a600: mov rdi, r10
    rdi = v7439;

    // 0x14126a603: or rdi, qword ptr [rbp - 0x28]
    rdi = t136;

    // 0x14126a607: imul rdi, rcx
    rdi = t137;

    // 0x14126a60b: add rdi, rsi
    rdi = t138;

    // 0x14126a61c: mov r9, qword ptr [rbp - 0x40]
    r9 = v2794;

    // 0x14126a620: mov r12, r9
    r12 = v7480;

    // 0x14126a623: xor r12, r11
    r12 = v7478;

    // 0x14126a62a: mov rcx, r12
    rcx = v7491;

    // 0x14126a631: mov r15, r12
    r15 = v7491;

    // 0x14126a645: mov rsi, r9
    rsi = v7480;

    // 0x14126a648: xor rsi, rbx
    rsi = v7520;

    // 0x14126a64f: mov rcx, rsi
    rcx = v7531;

    // 0x14126a656: mov rdi, rsi
    rdi = v7531;

    // 0x14126a67e: mov rbx, r9
    rbx = v7480;

    // 0x14126a694: mov r9, qword ptr [rbp - 0x110]
    r9 = v3924;

    // 0x14126a69b: or r9, qword ptr [rbp - 0x118]
    r9 = v3842;

    // 0x14126a6a6: or r11, r13
    r11 = v7430;

    // 0x14126a6a9: imul r11, rbx
    r11 = t139;

    // 0x14126a6ad: add rcx, r11
    rcx = t140;

    // 0x14126a6b0: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5409;

    // 0x14126a6b7: sub r9, rcx
    r9 = t141;

    // 0x14126a6ba: add r9, rsi
    r9 = t142;

    // 0x14126a6bd: or rax, r8
    rax = v7403;

    // 0x14126a6c0: sub rbx, r11
    rbx = t143;

    // 0x14126a6c3: mov r12, r14
    r12 = v7412;

    // 0x14126a6c6: imul r9, r14
    r9 = v7665;

    // 0x14126a6ca: sub rbx, r9
    rbx = t144;

    // 0x14126a6d1: add r9, rcx
    r9 = t145;

    // 0x14126a6de: add rax, r9
    rax = t146;

    // 0x14126a6e1: add rax, rbx
    rax = v7716;

    // 0x14126a6e8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2798;

    // 0x14126a6f9: or rax, qword ptr [rbp - 0x10]
    rax = v7758;

    // 0x14126a6fd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3577;

    // 0x14126a701: sub rcx, rdx
    rcx = t147;

    // 0x14126a704: imul rcx, rax
    rcx = v7774;

    // 0x14126a708: add rcx, rdx
    rcx = t148;

    // 0x14126a719: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3603;

    // 0x14126a728: mov r9, qword ptr [rbp - 0x140]
    r9 = v3590;

    // 0x14126a732: mov r14, qword ptr [rbp - 0x20]
    r14 = v4236;

    // 0x14126a739: mov rax, qword ptr [rbp - 0x58]
    rax = v2851;

    // 0x14126a749: mov rax, qword ptr [rbp - 0x70]
    rax = v4169;

    // 0x14126a751: mov ecx, dword ptr [rbp - 0x8c]
    rcx = t149;

    // 0x14126a757: and cl, byte ptr [rbp - 1]
    rcx = t150;

    // 0x14126a75a: movzx ecx, cl
    rcx = t151;

    // 0x14126a75d: mov esi, dword ptr [rbp - 0x90]
    rsi = t152;

    // 0x14126a763: and esi, ecx
    rsi = t153;

    // 0x14126a77a: or eax, esi
    rax = t153;

    // 0x14126a77f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3946;

    // 0x14126a785: or eax, ebx
    rax = t154;

    // 0x14126a787: or eax, ecx
    rax = t154;

    // 0x14126a789: mov rcx, r9
    rcx = v7823;

    // 0x14126a78c: imul rcx, rax
    rcx = t155;

    // 0x14126a790: mul rdx
    rax = t156;
    rdx = t157;

    // 0x14126a793: mov r11, rdx
    r11 = v7971;

    // 0x14126a796: add r11, rcx
    r11 = t158;

    // 0x14126a799: add rax, r8
    rax = t159;

    // 0x14126a7a0: adc r11, r15
    r11 = t160;

    // 0x14126a7a3: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4022;

    // 0x14126a7bb: mov rax, qword ptr [rbp - 0x148]
    rax = v3616;

    // 0x14126a7c2: imul rbx, rax
    rbx = t161;

    // 0x14126a7c6: add rbx, rcx
    rbx = t162;

    // 0x14126a7c9: add rcx, rax
    rcx = t163;

    // 0x14126a7cc: imul rbx, rsi
    rbx = v8030;

    // 0x14126a7d0: sub rcx, rbx
    rcx = t164;

    // 0x14126a7d3: imul rcx, r10
    rcx = t165;

    // 0x14126a7d7: add rbx, qword ptr [rbp - 0x130]
    rbx = t166;

    // 0x14126a7de: add rbx, rcx
    rbx = t167;

    // 0x14126a7fb: mov r14, qword ptr [rbp - 0x78]
    r14 = v2864;

    // 0x14126a80f: mov rdi, r14
    rdi = v8097;

    // 0x14126a81c: mov r13, rcx
    r13 = v8089;

    // 0x14126a83d: mov r10, r14
    r10 = v8097;

    // 0x14126a849: mov r8, rcx
    r8 = v8089;

    // 0x14126a88b: or rsi, r10
    rsi = v8288;

    // 0x14126a88e: mov r10, r14
    r10 = v8097;

    // 0x14126a89e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14126a8a5: mov rax, qword ptr [rbp - 0xa0]
    rax = v6985;

    // 0x14126a8af: mov rax, qword ptr [rbp - 0x68]
    rax = v7370;

    // 0x14126a8b7: mov rax, qword ptr [rbp - 0x48]
    rax = v7459;

    // 0x14126a8bf: mov rax, qword ptr [rbp - 0x40]
    rax = v7724;

    // 0x14126a8ca: mov rax, qword ptr [rbp - 0x60]
    rax = v7786;

    // 0x14126a8dc: mov rax, qword ptr [rbp - 0x20]
    rax = v7985;

    // 0x14126a8e7: seta al
    rax = t168;

    // 0x14126a8f1: mov r11, rcx
    r11 = v8355;

    // 0x14126a913: btr rsi, 0x3f
    rsi = v8317;

    // 0x14126a918: or rsi, rax
    rsi = v8515;

    // 0x14126a925: add rcx, qword ptr [rbp - 0xf0]
    rcx = t169;

    // 0x14126a92c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3499;

    // 0x14126a933: mov rax, rdi
    rax = v8534;

    // 0x14126a939: add rcx, rax
    rcx = t170;

    // 0x14126a93c: mov r8, qword ptr [rbp - 0x30]
    r8 = v6041;

    // 0x14126a940: imul rcx, r8
    rcx = t171;

    // 0x14126a944: add rsi, rcx
    rsi = t172;

    // 0x14126a947: sub rax, rcx
    rax = t173;

    // 0x14126a954: sub rcx, rsi
    rcx = t174;

    // 0x14126a957: mov r9, qword ptr [rbp - 0x98]
    r9 = v6425;

    // 0x14126a962: add rsi, rcx
    rsi = v8560;

    // 0x14126a965: sub rax, rcx
    rax = v8568;

    // 0x14126a972: sub rcx, rsi
    rcx = t175;

    // 0x14126a975: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6581;

    // 0x14126a980: add rsi, rcx
    rsi = v8592;

    // 0x14126a983: sub rax, rcx
    rax = v8600;

    // 0x14126a990: add rcx, rax
    rcx = t176;

    // 0x14126a993: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6935;

    // 0x14126a99b: add rcx, rsi
    rcx = v8624;

    // 0x14126a9a5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2969;

    // 0x14126a9ac: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5602;

    // 0x14126a9ce: sub rcx, rax
    rcx = v8679;

    // 0x14126a9d1: mov rdx, rcx
    rdx = v8709;

    // 0x14126a9e1: mov rdx, rdi
    rdx = v8534;

    // 0x14126a9ea: add rdx, rax
    rdx = v8739;

    // 0x14126a9fe: add rax, rcx
    rax = v8757;

    // 0x14126aa12: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3946;

    // 0x14126aa16: imul rax, rcx
    rax = v8788;

    // 0x14126aa24: imul rdx, rcx
    rdx = v8796;

    // 0x14126aa3c: imul rcx, r8
    rcx = t177;

    // 0x14126aa40: sub rdx, rcx
    rdx = t178;

    // 0x14126aa4d: add rsi, rdx
    rsi = t179;

    // 0x14126aa50: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8834;

    // 0x14126aa55: sub rdx, rsi
    rdx = t180;

    // 0x14126aa62: add rdi, rdx
    rdi = t181;

    // 0x14126aa69: sub rdx, rdi
    rdx = v8846;

    // 0x14126aa76: add r8, rdx
    r8 = t182;

    // 0x14126aa7d: sub rdx, r8
    rdx = v8868;

    // 0x14126aa8a: add r9, rdx
    r9 = t183;

    // 0x14126aa92: sub rdx, r9
    rdx = v8890;

    // 0x14126aa9f: add r10, rdx
    r10 = t184;

    // 0x14126aaa9: add rax, rcx
    rax = t185;

    // 0x14126aaac: add rax, rsi
    rax = t186;

    // 0x14126aaaf: add rax, rdi
    rax = v8950;

    // 0x14126aab2: add rax, r8
    rax = v8958;

    // 0x14126aab5: add rax, r9
    rax = v8966;

    // 0x14126aab8: add rax, r10
    rax = v8974;

    // 0x14126aabb: add rax, qword ptr [rbp - 0xa0]
    rax = t187;

    // 0x14126aacc: add rcx, rax
    rcx = t188;

    // 0x14126aacf: mov r12, r11
    r12 = v8459;

    // 0x14126aad9: pop rbp
    rbp = v2057;

    // 0x14043cf09: mov rsp, r12
    rsp = v9008;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8370;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8383;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8396;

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
    rbx = v8409;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t189;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8070;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043cf19: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x14043ff25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14277be45: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14277be56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14126973c: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141269767: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x8a;
    *(uint8_t*)0x7fff001fede6 = 0x9c;
    *(uint8_t*)0x7fff001fede5 = 0x23;
    *(uint8_t*)0x7fff001fede4 = 0x9f;
    *(uint8_t*)0x7fff001fede3 = 0xb7;
    *(uint8_t*)0x7fff001fede2 = 0x89;
    *(uint8_t*)0x7fff001fede1 = 0xb9;
    *(uint64_t*)0x7fff001fede0 = v2798;

    // 0x141269782: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6d0fc5a86e9f3b1;

    // 0x141269795: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6d0fc5a86e9f3b2;

    // 0x14126979c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2851;

    // 0x1412697b0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2870;

    // 0x1412697b7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2864;

    // 0x1412697f7: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xc2;
    *(uint64_t*)0x7fff001fed70 = v2969;

    // 0x1412697fe: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141269819: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t274;
    *(uint8_t*)0x7fff001fedfe = t275;
    *(uint8_t*)0x7fff001fedfd = t276;
    *(uint8_t*)0x7fff001fedfc = t277;
    *(uint8_t*)0x7fff001fedfb = t278;
    *(uint8_t*)0x7fff001fedfa = t279;
    *(uint8_t*)0x7fff001fedf9 = t280;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x141269824: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141269870: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412698a7: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412698b1: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412698f3: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412698ff: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141269948: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3479;

    // 0x141269959: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x14;
    *(uint8_t*)0x7fff001fed7e = 0x42;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0xdf;
    *(uint8_t*)0x7fff001fed7b = 0x1d;
    *(uint8_t*)0x7fff001fed7a = 0x7;
    *(uint8_t*)0x7fff001fed79 = 0x4b;
    *(uint64_t*)0x7fff001fed78 = v3499;

    // 0x141269964: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t281;
    *(uint8_t*)0x7fff001fed2e = t282;
    *(uint8_t*)0x7fff001fed2d = t283;
    *(uint8_t*)0x7fff001fed2c = t284;
    *(uint8_t*)0x7fff001fed2b = t285;
    *(uint8_t*)0x7fff001fed2a = t286;
    *(uint8_t*)0x7fff001fed29 = t287;
    *(uint64_t*)0x7fff001fed28 = v3512;

    // 0x14126996f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t288;
    *(uint8_t*)0x7fff001fed16 = t289;
    *(uint8_t*)0x7fff001fed15 = t290;
    *(uint8_t*)0x7fff001fed14 = t291;
    *(uint8_t*)0x7fff001fed13 = t292;
    *(uint8_t*)0x7fff001fed12 = t293;
    *(uint8_t*)0x7fff001fed11 = t294;
    *(uint64_t*)0x7fff001fed10 = v3525;

    // 0x14126997a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t295;
    *(uint8_t*)0x7fff001fedee = t296;
    *(uint8_t*)0x7fff001feded = t297;
    *(uint8_t*)0x7fff001fedec = t298;
    *(uint8_t*)0x7fff001fedeb = t299;
    *(uint8_t*)0x7fff001fedea = t300;
    *(uint8_t*)0x7fff001fede9 = t301;
    *(uint64_t*)0x7fff001fede8 = v3538;

    // 0x141269985: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t302;
    *(uint8_t*)0x7fff001fedce = t303;
    *(uint8_t*)0x7fff001fedcd = t304;
    *(uint8_t*)0x7fff001fedcc = t305;
    *(uint8_t*)0x7fff001fedcb = t306;
    *(uint8_t*)0x7fff001fedca = t307;
    *(uint8_t*)0x7fff001fedc9 = t308;
    *(uint64_t*)0x7fff001fedc8 = v3551;

    // 0x141269990: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3564;

    // 0x14126999e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v3577;

    // 0x1412699a9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3590;

    // 0x1412699b7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3603;

    // 0x1412699c5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t316;
    *(uint8_t*)0x7fff001fecee = t317;
    *(uint8_t*)0x7fff001feced = t318;
    *(uint8_t*)0x7fff001fecec = t319;
    *(uint8_t*)0x7fff001feceb = t320;
    *(uint8_t*)0x7fff001fecea = t321;
    *(uint8_t*)0x7fff001fece9 = t322;
    *(uint64_t*)0x7fff001fece8 = v3616;

    // 0x1412699d6: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fecc0 = v3479;

    // 0x141269a52: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3700;

    // 0x141269a94: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3842;

    // 0x141269ade: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3924;

    // 0x141269b41: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x7c;
    *(uint8_t*)0x7fff001fed0e = 0x51;
    *(uint8_t*)0x7fff001fed0d = 0x94;
    *(uint8_t*)0x7fff001fed0c = 0xdf;
    *(uint8_t*)0x7fff001fed0b = 0x9f;
    *(uint8_t*)0x7fff001fed0a = 0x1a;
    *(uint8_t*)0x7fff001fed09 = 0x84;
    *(uint64_t*)0x7fff001fed08 = v4022;

    // 0x141269b62: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x83;
    *(uint8_t*)0x7fff001fed06 = 0xae;
    *(uint8_t*)0x7fff001fed05 = 0xeb;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0x61;
    *(uint8_t*)0x7fff001fed02 = 0x5;
    *(uint8_t*)0x7fff001fed01 = 0x6b;
    *(uint64_t*)0x7fff001fed00 = v4055;

    // 0x141269b7e: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x141269b9a: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint128_t*)0x7fff001fecc0 = 0x600000000400;

    // 0x141269bce: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4169;

    // 0x141269bdc: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xf4b78d9efa60c7ed;

    // 0x141269bdf: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141269bf0: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xf4b78d9efa60c7ee;

    // 0x141269c0c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4236;

    // 0x141269cd2: mov dword ptr [rsi + r8], eax
    *(uint8_t*)0x1403373ef = 0x0;
    *(uint8_t*)0x1403373ee = 0x0;
    *(uint8_t*)0x1403373ed = 0x0;
    *(uint8_t*)0x1403373ec = 0x0;
    *(uint32_t*)0x1403373ec = 0x0;

    // 0x141269d60: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x1403373e7 = 0x0;
    *(uint8_t*)0x1403373e6 = 0x0;
    *(uint8_t*)0x1403373e5 = 0x0;
    *(uint8_t*)0x1403373e4 = 0x0;
    *(uint8_t*)0x1403373e3 = 0x0;
    *(uint8_t*)0x1403373e2 = 0x0;
    *(uint8_t*)0x1403373e1 = 0x0;
    *(uint64_t*)0x1403373e0 = v4607;

    // 0x141269ddb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4833;

    // 0x141269e87: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xf1;
    *(uint8_t*)0x7fff001fed4e = 0x97;
    *(uint8_t*)0x7fff001fed4d = 0xe5;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x3c;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0xf3;
    *(uint64_t*)0x7fff001fed48 = v5041;

    // 0x141269eb6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4764;

    // 0x141269ec5: imul r14d, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x141269f19: imul r10d, eax
    *(bytes<0>*)<sym> = t324;

    // 0x141269f28: mov esi, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x141269f2a: imul esi, eax
    *(bytes<0>*)<sym> = t326;

    // 0x141269f50: cmp r8, rbx
    *(bytes<0>*)<sym> = t327;

    // 0x141269f56: add r14d, r10d
    *(bytes<0>*)<sym> = t328;

    // 0x141269f59: add edx, r14d
    *(bytes<0>*)<sym> = t329;

    // 0x141269f5c: add r11d, esi
    *(bytes<0>*)<sym> = t330;

    // 0x141269f5f: add r11d, edx
    *(bytes<0>*)<sym> = t331;

    // 0x141269f62: cmp r12, rbx
    *(bytes<0>*)<sym> = t332;

    // 0x141269f65: adc eax, r11d
    *(bytes<0>*)<sym> = t333;

    // 0x141269f68: shl eax, 0x10
    *(bytes<0>*)<sym> = t334;

    // 0x141269f6b: cmp rdi, r15
    *(bytes<0>*)<sym> = t335;

    // 0x141269f6e: adc r9d, r13d
    *(bytes<0>*)<sym> = t336;

    // 0x141269f71: add r9d, eax
    *(bytes<0>*)<sym> = t337;

    // 0x141269f7b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t338;
    *(uint8_t*)0x7fff001fed56 = t339;
    *(uint8_t*)0x7fff001fed55 = t340;
    *(uint8_t*)0x7fff001fed54 = t341;
    *(uint8_t*)0x7fff001fed53 = t342;
    *(uint8_t*)0x7fff001fed52 = t343;
    *(uint8_t*)0x7fff001fed51 = t344;
    *(uint64_t*)0x7fff001fed50 = v5409;

    // 0x14126a010: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v5572;

    // 0x14126a025: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xe0;
    *(uint8_t*)0x7fff001fed3e = 0x75;
    *(uint8_t*)0x7fff001fed3d = 0xea;
    *(uint8_t*)0x7fff001fed3c = 0x6b;
    *(uint8_t*)0x7fff001fed3b = 0xe0;
    *(uint8_t*)0x7fff001fed3a = 0xe8;
    *(uint8_t*)0x7fff001fed39 = 0x2;
    *(uint64_t*)0x7fff001fed38 = v5602;

    // 0x14126a0a9: cmp r9, rax
    *(bytes<0>*)<sym> = t352;

    // 0x14126a0af: mov r9d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x14126a0b2: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t354;
    *(uint32_t*)0x7fff001feda0 = t353;

    // 0x14126a0f1: cmp r8, rax
    *(bytes<0>*)<sym> = t355;

    // 0x14126a0f8: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t356;
    *(uint8_t*)0x7fff001fee2f = t356;

    // 0x14126a128: mov eax, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x14126a13d: cmp r8, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x14126a144: mov r10d, edi
    *(bytes<0>*)<sym> = t359;

    // 0x14126a147: mov dword ptr [rbp - 0x8c], edi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t360;
    *(uint32_t*)0x7fff001feda4 = t359;

    // 0x14126a17c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v5998;

    // 0x14126a196: movzx eax, al
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x14126a199: and eax, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x14126a19c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t371;
    *(uint8_t*)0x7fff001fee06 = t372;
    *(uint8_t*)0x7fff001fee05 = t373;
    *(uint8_t*)0x7fff001fee04 = t374;
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint64_t*)0x7fff001fee00 = v6041;

    // 0x14126a20c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6179;

    // 0x14126a230: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb94165c661bf22c5;

    // 0x14126a236: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14126a27c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2eb5276dcdc59855;

    // 0x14126a282: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14126a2c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb338a2986c17ea;

    // 0x14126a2ce: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14126a2dc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6425;

    // 0x14126a30f: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xd9;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xbd;
    *(uint8_t*)0x7fff001fed5c = 0x75;
    *(uint8_t*)0x7fff001fed5b = 0xd3;
    *(uint8_t*)0x7fff001fed5a = 0xbd;
    *(uint8_t*)0x7fff001fed59 = 0xaa;
    *(uint64_t*)0x7fff001fed58 = v6494;

    // 0x14126a456: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6875;

    // 0x14126a480: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x14126a48b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6935;

    // 0x14126a4b7: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v6985;

    // 0x14126a529: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6581;

    // 0x14126a54f: and ebx, 0x74648
    *(bytes<0>*)<sym> = t385;

    // 0x14126a55d: cmp r8, r11
    *(bytes<0>*)<sym> = t386;

    // 0x14126a563: or ebx, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x14126a566: cmp r11, r9
    *(bytes<0>*)<sym> = t388;

    // 0x14126a569: adc edx, 0
    *(bytes<0>*)<sym> = t389;

    // 0x14126a584: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x7fff001ff00f = t390;
    *(uint8_t*)0x7fff001ff00e = t391;
    *(uint8_t*)0x7fff001ff00d = t392;
    *(uint8_t*)0x7fff001ff00c = t393;
    *(uint8_t*)0x7fff001ff00b = t394;
    *(uint8_t*)0x7fff001ff00a = t395;
    *(uint8_t*)0x7fff001ff009 = t396;
    *(uint64_t*)0x7fff001ff008 = v7229;

    // 0x14126a588: sub edx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x14126a58a: add edx, 0x3a324
    *(bytes<0>*)<sym> = t398;

    // 0x14126a5ce: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t399;
    *(uint8_t*)0x7fff001fedce = t400;
    *(uint8_t*)0x7fff001fedcd = t401;
    *(uint8_t*)0x7fff001fedcc = t402;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v7370;

    // 0x14126a60e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v7459;

    // 0x14126a6e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v7724;

    // 0x14126a70b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t420;
    *(uint8_t*)0x7fff001fedd6 = t421;
    *(uint8_t*)0x7fff001fedd5 = t422;
    *(uint8_t*)0x7fff001fedd4 = t423;
    *(uint8_t*)0x7fff001fedd3 = t424;
    *(uint8_t*)0x7fff001fedd2 = t425;
    *(uint8_t*)0x7fff001fedd1 = t426;
    *(uint64_t*)0x7fff001fedd0 = v7786;

    // 0x14126a751: mov ecx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t359;

    // 0x14126a75a: movzx ecx, cl
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x14126a75d: mov esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t353;

    // 0x14126a763: and esi, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x14126a785: or eax, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x14126a79c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v7985;

    // 0x14126a826: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffecc9d3;

    // 0x14126a853: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14126a85d: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x14126a89c: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14126a8ac: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v8357;

    // 0x14126a8b3: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v8370;

    // 0x14126a8bb: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v8383;

    // 0x14126a8c3: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t459;
    *(uint8_t*)0x7fff001fef36 = t460;
    *(uint8_t*)0x7fff001fef35 = t461;
    *(uint8_t*)0x7fff001fef34 = t462;
    *(uint8_t*)0x7fff001fef33 = t463;
    *(uint8_t*)0x7fff001fef32 = t464;
    *(uint8_t*)0x7fff001fef31 = t465;
    *(uint64_t*)0x7fff001fef30 = v8396;

    // 0x14126a8ce: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v8409;

    // 0x14126a8d5: mov qword ptr [rcx + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t473;
    *(uint8_t*)0x7fff001fefae = t474;
    *(uint8_t*)0x7fff001fefad = t475;
    *(uint8_t*)0x7fff001fefac = t476;
    *(uint8_t*)0x7fff001fefab = t477;
    *(uint8_t*)0x7fff001fefaa = t478;
    *(uint8_t*)0x7fff001fefa9 = t479;
    *(uint64_t*)0x7fff001fefa8 = v8004;

    // 0x14126a8e0: mov qword ptr [rcx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t480;
    *(uint8_t*)0x7fff001fefa6 = t481;
    *(uint8_t*)0x7fff001fefa5 = t482;
    *(uint8_t*)0x7fff001fefa4 = t483;
    *(uint8_t*)0x7fff001fefa3 = t484;
    *(uint8_t*)0x7fff001fefa2 = t485;
    *(uint8_t*)0x7fff001fefa1 = t486;
    *(uint64_t*)0x7fff001fefa0 = v8433;

    // 0x14126a8ea: mov qword ptr [rcx + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v8070;

    // 0x14126a8fa: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14126a99e: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t494;
    *(uint8_t*)0x7fff001fefde = t495;
    *(uint8_t*)0x7fff001fefdd = t496;
    *(uint8_t*)0x7fff001fefdc = t497;
    *(uint8_t*)0x7fff001fefdb = t498;
    *(uint8_t*)0x7fff001fefda = t499;
    *(uint8_t*)0x7fff001fefd9 = t500;
    *(uint64_t*)0x7fff001fefd8 = v8656;

    // 0x14126aa01: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v8769;

    // 0x14043cf0c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14043cf11;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t501;

    // 0x14043cf19: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14043cf1d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;
```
