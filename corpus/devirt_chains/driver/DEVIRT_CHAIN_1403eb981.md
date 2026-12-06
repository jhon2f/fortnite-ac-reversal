# Devirtualized pseudocode — chain driver_1403eb981

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb981` |
| seed | `0x8132019827b18dd5` |
| insns_emulated | `3556` |
| expected_insns | `1006` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f9573541e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 6117 |
| stmts after lifting | 2170 |
| constant-only writes before fold | 1210 |
| constant-only writes after fold  | 1210 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 638 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735420
```

## CSE common sub-expressions

```
    t1 = (v2891 - v2846)
    t2 = (v2893 - v2863)
    t3 = (v2909 + v2901)
    t4 = (v2863 + v2846)
    t5 = (v2936 + v2932)
    t6 = zext<?>(v2967)
    t7 = (v5100 ^ v5096)
    t8 = (v5102 * v5096)
    t9 = (v5113 >> 0x3c)
   t10 = (v5122 >> 0x20)
   t11 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t12 = (v5140 ^ v5138)
   t13 = (v5144 * v5138)
   t14 = (v5155 >> 0x3c)
   t15 = (v5164 >> 0x20)
   t16 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t17 = (v5131 ^ v5109)
   t18 = (v5180 * v5096)
   t19 = (v5173 ^ v5151)
   t20 = (v5191 * v5138)
   t21 = (v5187 ^ v5198)
   t22 = (v5209 ^ v5202)
   t23 = (v5233 ^ v5231)
   t24 = (v5235 * v5231)
   t25 = (v5246 >> 0x3c)
   t26 = (v5255 >> 0x20)
   t27 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
   t28 = (v5264 ^ v5242)
   t29 = (v5271 * v5231)
   t30 = (v5278 ^ v5198)
   t31 = (v5289 ^ v5282)
   t32 = (v5313 ^ v5311)
   t33 = (v5317 * v5311)
   t34 = (v5328 >> 0x3c)
   t35 = (v5337 >> 0x20)
   t36 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t37 = (v5346 ^ v5324)
   t38 = (v5353 * v5311)
   t39 = (v5360 ^ v5198)
   t40 = (v5371 ^ v5364)
   t41 = (v5431 | v5218)
   t42 = (v5433 | v5380)
   t43 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
   t44 = (v5458 ^ v5456)
   t45 = (v5460 * v5456)
   t46 = (v5471 >> 0x3c)
   t47 = (v5480 >> 0x20)
   t48 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t49 = zext<?>(v5496)
   t50 = (v5489 ^ v5467)
   t51 = (v5504 * v5456)
   t52 = (v5511 ^ v5198)
   t53 = (v5515 - v5088)
   t54 = (v5522 - v5427)
   t55 = (v5538 + v5530)
   t56 = (v5540 * v5497)
   t57 = (v5427 + v5744)
   t58 = (v5759 + v5088)
   t59 = (v5769 - v5761)
   t60 = (v5979 - v5744)
   t61 = (v5987 - v5792)
   t62 = (v6003 + v5995)
   t63 = (v5761 + v2792)
   t64 = (v6013 + v5792)
   t65 = (v6029 + v6021)
   t66 = (v5497 | v5414)
   t67 = (v6185 - v6177)
   t68 = (v6187 * v6159)
   t69 = (v6155 + v6195)
   t70 = (v6105 - v6199)
   t71 = (v6217 - v6177)
   t72 = (v6219 - v6195)
   t73 = (v6195 + v6177)
   t74 = (v6247 - v6243)
   t75 = (v6235 + v6243)
   t76 = zext<?>(v6529)
   t77 = zext<?>(v6532)
   t78 = zext<?>(v6540)
   t79 = zext<?>(v6549)
   t80 = zext<?>(v6556)
   t81 = (v6565 >> 0x1b)
   t82 = (v6574 >> 0x1b)
   t83 = zext<?>(v6583)
   t84 = zext<?>(v6629)
   t85 = zext<?>(v6632)
   t86 = zext<?>(v6640)
   t87 = zext<?>(v6648)
   t88 = (v6656 >> 0x1c)
   t89 = (v6665 >> 0x1c)
   t90 = zext<?>(v6674)
   t91 = zext<?>(v6677)
   t92 = zext<?>(v6685)
   t93 = concat(0x0, (((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6728)
   t96 = zext<?>(v6739)
   t97 = zext<?>(v6747)
   t98 = zext<?>(v6756)
   t99 = zext<?>(v6765)
  t100 = (v6757 << 0x1c)
  t101 = (v6649 | v6773)
  t102 = (v6787 >> 0x37)
  t103 = (v6215 >> 0x37)
  t104 = zext<?>(v6805)
  t105 = (v6813 >> 0x38)
  t106 = (v6796 >> 0x38)
  t107 = concat(extract<63:8>(v6678), (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6858)
  t109 = concat(extract<63:8>(v6859), ((v6872 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v6740), (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6917)
  t114 = zext<?>(v6926)
  t115 = concat(extract<63:8>(v6927), ((v6940 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6805)))
  t119 = concat(0x0, (zext<16>(((((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6805))) * 0xf))
  t120 = concat(extract<63:8>(v6822), (extract<7:0>(v6822) + extract<7:0>(v6815)))
  t121 = concat(extract<63:8>(v6822), ((extract<7:0>(v6822) + extract<7:0>(v6815)) + (((((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))))
  t122 = (v6986 & v6780)
  t123 = concat(extract<63:8>(v6822), (((extract<7:0>(v6822) + extract<7:0>(v6815)) + (((((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6805))) * 0xf))))
  t124 = zext<?>(v7004)
  t125 = (v7005 << 0x38)
  t126 = (v6988 | v7007)
  t127 = (v7023 - v7031)
  t128 = (v7043 - v7031)
  t129 = (v7035 * v6159)
  t130 = (v7033 + v7053)
  t131 = (v7045 - v7053)
  t132 = (v7082 + v7057)
  t133 = (v7107 - v7109)
  t134 = (v7111 - v7100)
  t135 = (v7129 + v7127)
  t136 = (v7139 | v5291)
  t137 = concat(extract<63:8>(v7127), 0x0)
  t138 = (v7141 | v5211)
  t139 = concat(extract<63:8>(v7094), ((v7166 == 0) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v7094), (((v7166 == 0) ? 0x1 : 0x0) & 0xa6))
  t141 = zext<?>(v7226)
  t142 = (v7227 | v7075)
  t143 = (v7131 * v7229)
  t144 = (v7255 + v7249)
  t145 = (v7306 | v5497)
  t146 = (v7339 | v7075)
  t147 = (v7341 * v7331)
  t148 = (v7320 * v7394)
  t149 = (v7375 + v7402)
  t150 = (v7414 - v7406)
  t151 = (v7416 + v7392)
  t152 = (v7394 - v7402)
  t153 = (v7432 - v7442)
  t154 = (v7442 + v7406)
  t155 = (v7462 + v7454)
  t156 = (v7497 - v7014)
  t157 = (v7499 * v7229)
  t158 = (v7507 + v7014)
  t159 = (v7539 + v7532)
  t160 = (v7543 - v7541)
  t161 = (v7553 + v7545)
  t162 = (v7207 - v7539)
  t163 = (v7563 - v7532)
  t164 = (v7571 - v7581)
  t165 = (v7593 + v7585)
  t166 = (v7595 * v6159)
  t167 = (v7555 - v7581)
  t168 = (v7607 - v7603)
  t169 = (v7581 + v7541)
  t170 = (v7627 + v7603)
  t171 = (v7643 + v7635)
  t172 = (v7645 + v7623)
  t173 = (v7842 * v5497)
  t174 = (v7832 - v7850)
  t175 = (v7862 + v7854)
  t176 = (v7854 - v7872)
  t177 = (v7884 + v7876)
  t178 = (v7922 + v7850)
  t179 = (v7930 + v7872)
  t180 = (v7954 + v7946)
  t181 = (v7956 + v6084)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2805)
  t267 = extract<55:48>(v2805)
  t268 = extract<47:40>(v2805)
  t269 = extract<39:32>(v2805)
  t270 = extract<31:24>(v2805)
  t271 = extract<23:16>(v2805)
  t272 = extract<15:8>(v2805)
  t273 = extract<63:56>(v2818)
  t274 = extract<55:48>(v2818)
  t275 = extract<47:40>(v2818)
  t276 = extract<39:32>(v2818)
  t277 = extract<31:24>(v2818)
  t278 = extract<23:16>(v2818)
  t279 = extract<15:8>(v2818)
  t280 = extract<63:56>(v2831)
  t281 = extract<55:48>(v2831)
  t282 = extract<47:40>(v2831)
  t283 = extract<39:32>(v2831)
  t284 = extract<31:24>(v2831)
  t285 = extract<23:16>(v2831)
  t286 = extract<15:8>(v2831)
  t287 = extract<63:56>(v2846)
  t288 = extract<55:48>(v2846)
  t289 = extract<47:40>(v2846)
  t290 = extract<39:32>(v2846)
  t291 = extract<31:24>(v2846)
  t292 = extract<23:16>(v2846)
  t293 = extract<15:8>(v2846)
  t294 = extract<63:56>(v2952)
  t295 = extract<55:48>(v2952)
  t296 = extract<47:40>(v2952)
  t297 = extract<39:32>(v2952)
  t298 = extract<31:24>(v2952)
  t299 = extract<23:16>(v2952)
  t300 = extract<15:8>(v2952)
  t301 = extract<31:0>(v2057)
  t302 = extract<63:56>(v2968)
  t303 = extract<55:48>(v2968)
  t304 = extract<47:40>(v2968)
  t305 = extract<39:32>(v2968)
  t306 = extract<63:56>(v2981)
  t307 = extract<55:48>(v2981)
  t308 = extract<47:40>(v2981)
  t309 = extract<39:32>(v2981)
  t310 = extract<31:24>(v2981)
  t311 = extract<23:16>(v2981)
  t312 = extract<15:8>(v2981)
  t313 = extract<63:56>(v2994)
  t314 = extract<55:48>(v2994)
  t315 = extract<47:40>(v2994)
  t316 = extract<39:32>(v2994)
  t317 = extract<31:24>(v2994)
  t318 = extract<23:16>(v2994)
  t319 = extract<15:8>(v2994)
  t320 = extract<63:56>(v3007)
  t321 = extract<55:48>(v3007)
  t322 = extract<47:40>(v3007)
  t323 = extract<39:32>(v3007)
  t324 = extract<31:24>(v3007)
  t325 = extract<23:16>(v3007)
  t326 = extract<15:8>(v3007)
  t327 = extract<63:56>(v5211)
  t328 = extract<55:48>(v5211)
  t329 = extract<47:40>(v5211)
  t330 = extract<39:32>(v5211)
  t331 = extract<31:24>(v5211)
  t332 = extract<23:16>(v5211)
  t333 = extract<15:8>(v5211)
  t334 = extract<63:56>(v5291)
  t335 = extract<55:48>(v5291)
  t336 = extract<47:40>(v5291)
  t337 = extract<39:32>(v5291)
  t338 = extract<31:24>(v5291)
  t339 = extract<23:16>(v5291)
  t340 = extract<15:8>(v5291)
  t341 = extract<63:56>(v5373)
  t342 = extract<55:48>(v5373)
  t343 = extract<47:40>(v5373)
  t344 = extract<39:32>(v5373)
  t345 = extract<31:24>(v5373)
  t346 = extract<23:16>(v5373)
  t347 = extract<15:8>(v5373)
  t348 = (extract<31:0>(v5454) & 0x1)
  t349 = extract<63:56>(v5497)
  t350 = extract<55:48>(v5497)
  t351 = extract<47:40>(v5497)
  t352 = extract<39:32>(v5497)
  t353 = extract<31:24>(v5496)
  t354 = extract<23:16>(v5496)
  t355 = extract<15:8>(v5496)
  t356 = extract<63:56>(v6084)
  t357 = extract<55:48>(v6084)
  t358 = extract<47:40>(v6084)
  t359 = extract<39:32>(v6084)
  t360 = extract<31:24>(v6084)
  t361 = extract<23:16>(v6084)
  t362 = extract<15:8>(v6084)
  t363 = extract<63:56>(v6159)
  t364 = extract<55:48>(v6159)
  t365 = extract<47:40>(v6159)
  t366 = extract<39:32>(v6159)
  t367 = extract<31:24>(v6159)
  t368 = extract<23:16>(v6159)
  t369 = extract<15:8>(v6159)
  t370 = extract<63:56>(v6269)
  t371 = extract<55:48>(v6269)
  t372 = extract<47:40>(v6269)
  t373 = extract<39:32>(v6269)
  t374 = extract<31:24>(v6269)
  t375 = extract<23:16>(v6269)
  t376 = extract<15:8>(v6269)
  t377 = extract<31:0>(v6527)
  t378 = (v6529 & extract<31:0>(v6215))
  t379 = (v6532 + v6532)
  t380 = extract<31:0>((v6527 + v6215))
  t381 = (v6549 - v6540)
  t382 = (extract<31:0>(v6567) & extract<31:0>(v6576))
  t383 = extract<63:56>(v6593)
  t384 = extract<55:48>(v6593)
  t385 = extract<47:40>(v6593)
  t386 = extract<39:32>(v6593)
  t387 = extract<31:24>(v6593)
  t388 = extract<23:16>(v6593)
  t389 = extract<15:8>(v6593)
  t390 = extract<63:56>(v6612)
  t391 = extract<55:48>(v6612)
  t392 = extract<47:40>(v6612)
  t393 = extract<39:32>(v6612)
  t394 = extract<31:24>(v6612)
  t395 = extract<23:16>(v6612)
  t396 = extract<15:8>(v6612)
  t397 = extract<31:0>(v6552)
  t398 = (v6629 & 0xfffffff)
  t399 = (v6549 & 0xfffffff)
  t400 = (v6556 & 0xfffffff)
  t401 = extract<31:0>(v6667)
  t402 = (v6674 & 0xfffffff)
  t403 = (extract<31:0>(v6667) + extract<31:0>(v6658))
  t404 = (v6632 - v6640)
  t405 = (v6648 - v6640)
  t406 = (v6685 + extract<31:0>(v6709))
  t407 = (v6728 & 0xfffffff)
  t408 = (v6728 - v6583)
  t409 = (v6747 - extract<31:0>(v6726))
  t410 = (0xfffffff & v6756)
  t411 = (extract<31:0>(v6789) & extract<31:0>(v6798))
  t412 = (v6677 - v6739)
  t413 = (extract<31:0>(v6658) + extract<31:0>(v6709))
  t414 = (v6858 & 0xfffffff)
  t415 = (v6765 - v6739)
  t416 = (v6583 + extract<31:0>(v6726))
  t417 = -(v6917)
  t418 = (v6926 & 0xfffffff)
  t419 = (((extract<7:0>(v6822) + extract<7:0>(v6815)) + (((((~(v6703) & ~(v6707)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0) & ((v6940 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6805))) * 0xf)))
  t420 = zext<?>(v7003)
  t421 = extract<63:56>(v7170)
  t422 = extract<55:48>(v7170)
  t423 = extract<47:40>(v7170)
  t424 = extract<39:32>(v7170)
  t425 = extract<31:24>(v7170)
  t426 = extract<23:16>(v7170)
  t427 = extract<15:8>(v7170)
  t428 = extract<63:56>(v7183)
  t429 = extract<55:48>(v7183)
  t430 = extract<47:40>(v7183)
  t431 = extract<39:32>(v7183)
  t432 = extract<31:24>(v7183)
  t433 = extract<23:16>(v7183)
  t434 = extract<15:8>(v7183)
  t435 = extract<63:56>(v7094)
  t436 = extract<55:48>(v7094)
  t437 = extract<47:40>(v7094)
  t438 = extract<39:32>(v7094)
  t439 = extract<31:24>(v7094)
  t440 = extract<23:16>(v7094)
  t441 = extract<15:8>(v7094)
  t442 = (((v7166 == 0) ? 0x1 : 0x0) & 0xa6)
  t443 = zext<?>(v7225)
  t444 = extract<63:56>(v7229)
  t445 = extract<55:48>(v7229)
  t446 = extract<47:40>(v7229)
  t447 = extract<39:32>(v7229)
  t448 = extract<31:24>(v7229)
  t449 = extract<23:16>(v7229)
  t450 = extract<15:8>(v7229)
  t451 = extract<63:56>(v7263)
  t452 = extract<55:48>(v7263)
  t453 = extract<47:40>(v7263)
  t454 = extract<39:32>(v7263)
  t455 = extract<31:24>(v7263)
  t456 = extract<23:16>(v7263)
  t457 = extract<15:8>(v7263)
  t458 = extract<63:56>(v7352)
  t459 = extract<55:48>(v7352)
  t460 = extract<47:40>(v7352)
  t461 = extract<39:32>(v7352)
  t462 = extract<31:24>(v7352)
  t463 = extract<23:16>(v7352)
  t464 = extract<15:8>(v7352)
  t465 = extract<63:56>(v7478)
  t466 = extract<55:48>(v7478)
  t467 = extract<47:40>(v7478)
  t468 = extract<39:32>(v7478)
  t469 = extract<31:24>(v7478)
  t470 = extract<23:16>(v7478)
  t471 = extract<15:8>(v7478)
  t472 = extract<63:56>(v7511)
  t473 = extract<55:48>(v7511)
  t474 = extract<47:40>(v7511)
  t475 = extract<39:32>(v7511)
  t476 = extract<31:24>(v7511)
  t477 = extract<23:16>(v7511)
  t478 = extract<15:8>(v7511)
  t479 = extract<63:56>(v7653)
  t480 = extract<55:48>(v7653)
  t481 = extract<47:40>(v7653)
  t482 = extract<39:32>(v7653)
  t483 = extract<31:24>(v7653)
  t484 = extract<23:16>(v7653)
  t485 = extract<15:8>(v7653)
  t486 = extract<7:0>(v8030)
  t487 = (0x2 * extract<7:0>(v8030))
  t488 = (0x3 * extract<7:0>(v8030))
  t489 = (0x4 * extract<7:0>(v8030))
  t490 = (0x5 * extract<7:0>(v8030))
  t491 = (0x6 * extract<7:0>(v8030))
  t492 = (0x7 * extract<7:0>(v8030))
  t493 = (0x8 * extract<7:0>(v8030))
  t494 = (0x9 * extract<7:0>(v8030))
  t495 = (0xa * extract<7:0>(v8030))
  t496 = (0xb * extract<7:0>(v8030))
  t497 = (0xc * extract<7:0>(v8030))
  t498 = (0xd * extract<7:0>(v8030))
  t499 = (0xe * extract<7:0>(v8030))
  t500 = (0xf * extract<7:0>(v8030))
  t501 = (0x10 * extract<7:0>(v8030))
  t502 = (0x11 * extract<7:0>(v8030))
  t503 = (0x12 * extract<7:0>(v8030))
  t504 = (0x13 * extract<7:0>(v8030))
  t505 = (0x14 * extract<7:0>(v8030))
  t506 = (0x15 * extract<7:0>(v8030))
  t507 = (0x16 * extract<7:0>(v8030))
  t508 = (0x17 * extract<7:0>(v8030))
  t509 = (0x18 * extract<7:0>(v8030))
  t510 = (0x19 * extract<7:0>(v8030))
  t511 = (0x1a * extract<7:0>(v8030))
  t512 = (0x1b * extract<7:0>(v8030))
  t513 = (0x1c * extract<7:0>(v8030))
  t514 = (0x1d * extract<7:0>(v8030))
  t515 = (0x1e * extract<7:0>(v8030))
  t516 = (0x1f * extract<7:0>(v8030))
  t517 = (0x20 * extract<7:0>(v8030))
  t518 = (0x21 * extract<7:0>(v8030))
  t519 = (0x22 * extract<7:0>(v8030))
  t520 = (0x23 * extract<7:0>(v8030))
  t521 = (0x24 * extract<7:0>(v8030))
  t522 = (0x25 * extract<7:0>(v8030))
  t523 = (0x26 * extract<7:0>(v8030))
  t524 = (0x27 * extract<7:0>(v8030))
  t525 = (0x28 * extract<7:0>(v8030))
  t526 = (0x29 * extract<7:0>(v8030))
  t527 = (0x2a * extract<7:0>(v8030))
  t528 = (0x2b * extract<7:0>(v8030))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142667aa7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bc979f: mov rbp, rsp
    rbp = v2770;

    // 0x141bc97a9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bc97b4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bc97bd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bc97c6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141bc97d2: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141bc97da: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141bc97e9: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141bc9819: mov rdx, rax
    rdx = v2889;

    // 0x141bc981c: sub rdx, rdi
    rdx = t1;

    // 0x141bc981f: sub rdx, rcx
    rdx = t2;

    // 0x141bc982c: add rsi, rdx
    rsi = t3;

    // 0x141bc982f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141bc983e: imul rsi, r11
    rsi = v2911;

    // 0x141bc9842: add rcx, rdi
    rcx = t4;

    // 0x141bc9845: add rcx, rsi
    rcx = t5;

    // 0x141bc9848: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141bc9857: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141bc985f: mov edx, dword ptr [r12 + 0x120]
    rdx = t6;

    // 0x141bc986b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141bc987a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141bc9889: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141bc98b9: mov rsi, rcx
    rsi = v3022;

    // 0x141bc98d0: or r14, rsi
    r14 = v3037;

    // 0x141bc98f3: or r14, rcx
    r14 = v3135;

    // 0x141bc9907: mov rdi, rax
    rdi = v2889;

    // 0x141bc990d: mov rcx, rax
    rcx = v3171;

    // 0x141bc9920: imul rdx, r11
    rdx = v3191;

    // 0x141bc9959: imul rdi, r11
    rdi = v3268;

    // 0x141bc9961: imul rsi, r11
    rsi = v3260;

    // 0x141bc99a8: imul rcx, rdx
    rcx = v3366;

    // 0x141bc99ac: mov r11, rdx
    r11 = v3337;

    // 0x141bc99c5: mov rdi, rdx
    rdi = v3408;

    // 0x141bc99f2: imul rdx, rdi
    rdx = v3450;

    // 0x141bc9a2e: mov rdx, rcx
    rdx = v3536;

    // 0x141bc9a3a: mov rcx, r9
    rcx = v2965;

    // 0x141bc9a47: mov r12, r9
    r12 = v2965;

    // 0x141bc9a51: imul rdx, r11
    rdx = v3544;

    // 0x141bc9a60: mov r11, r8
    r11 = v3610;

    // 0x141bc9a72: add r11, rax
    r11 = v3623;

    // 0x141bc9a7c: mov r9, rdx
    r9 = v3646;

    // 0x141bc9a83: add r9, r11
    r9 = v3638;

    // 0x141bc9abf: mov rcx, r9
    rcx = v3659;

    // 0x141bc9b0d: mov rax, qword ptr [rbp - 0x68]
    rax = v2965;

    // 0x141bc9b24: mov rdx, rsi
    rdx = v3676;

    // 0x141bc9b7b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3142;

    // 0x141bc9b7f: mov r8, qword ptr [rbp - 0x48]
    r8 = v3287;

    // 0x141bc9b98: mov r8, qword ptr [rbp - 0x58]
    r8 = v3222;

    // 0x141bc9c0a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4226;

    // 0x141bc9c23: mov rsi, r8
    rsi = v4080;

    // 0x141bc9c26: xor rsi, rdx
    rsi = v4267;

    // 0x141bc9c2d: mov rcx, rsi
    rcx = v4278;

    // 0x141bc9c34: mov rax, rsi
    rax = v4278;

    // 0x141bc9c4b: mov r9, r8
    r9 = v4080;

    // 0x141bc9c4e: xor r8, rsi
    r8 = v4314;

    // 0x141bc9c55: mov rcx, r8
    rcx = v4325;

    // 0x141bc9c5c: mov rdi, r8
    rdi = v4325;

    // 0x141bc9c7e: mov r8, r9
    r8 = v4316;

    // 0x141bc9c81: mov r10, r9
    r10 = v4316;

    // 0x141bc9c84: xor r8, rdx
    r8 = v4376;

    // 0x141bc9c8b: mov rcx, r8
    rcx = v4389;

    // 0x141bc9c92: mov r9, r8
    r9 = v4389;

    // 0x141bc9cca: mov r8, r10
    r8 = v4380;

    // 0x141bc9cd4: xor r8, rdx
    r8 = v4455;

    // 0x141bc9cdb: mov rcx, r8
    rcx = v4477;

    // 0x141bc9ce2: mov r9, r8
    r9 = v4477;

    // 0x141bc9d15: mov r8, r10
    r8 = v4380;

    // 0x141bc9d18: xor r8, rdi
    r8 = v4549;

    // 0x141bc9d1f: mov rcx, r8
    rcx = v4560;

    // 0x141bc9d26: mov r9, r8
    r9 = v4560;

    // 0x141bc9d51: mov r11, rax
    r11 = v4621;

    // 0x141bc9d62: mov r14, qword ptr [rbp - 0x68]
    r14 = v2965;

    // 0x141bc9d66: mov rax, r14
    rax = v4643;

    // 0x141bc9d69: xor rax, rdi
    rax = v4641;

    // 0x141bc9d70: mov rcx, rax
    rcx = v4654;

    // 0x141bc9d77: mov rdx, rax
    rdx = v4654;

    // 0x141bc9d8e: mov r9, r14
    r9 = v4643;

    // 0x141bc9d91: xor r9, r8
    r9 = v4690;

    // 0x141bc9d98: mov rcx, r9
    rcx = v4701;

    // 0x141bc9d9f: mov rax, r9
    rax = v4701;

    // 0x141bc9dc1: mov r8, r14
    r8 = v4643;

    // 0x141bc9dc4: xor r8, rdi
    r8 = v4752;

    // 0x141bc9dcb: mov rcx, r8
    rcx = v4763;

    // 0x141bc9dd2: mov r9, r8
    r9 = v4763;

    // 0x141bc9e04: mov r11, qword ptr [rbp - 0x20]
    r11 = v2887;

    // 0x141bc9e0b: mov r13, qword ptr [rbp - 0x78]
    r13 = v2859;

    // 0x141bc9e1c: sub rdx, rsi
    rdx = v4845;

    // 0x141bc9e27: imul rdx, r8
    rdx = v4847;

    // 0x141bc9e3b: mov r8, r14
    r8 = v4643;

    // 0x141bc9e3e: xor r8, rdi
    r8 = v4881;

    // 0x141bc9e45: mov rcx, r8
    rcx = v4892;

    // 0x141bc9e4c: mov r9, r8
    r9 = v4892;

    // 0x141bc9e53: shr r9, cl
    r9 = v4907;

    // 0x141bc9e76: mov r9, rdi
    r9 = v4963;

    // 0x141bc9e83: mov r8, r14
    r8 = v4643;

    // 0x141bc9e86: xor r8, rdi
    r8 = v4967;

    // 0x141bc9e8d: mov rcx, r8
    rcx = v4978;

    // 0x141bc9e94: mov r11, r8
    r11 = v4978;

    // 0x141bc9eb9: add rdx, rsi
    rdx = v4868;

    // 0x141bc9ebc: mov rax, r11
    rax = v5038;

    // 0x141bc9ed3: add r15, rdx
    r15 = v5056;

    // 0x141bc9ee0: mov rax, qword ptr [rbp - 0x80]
    rax = v2831;

    // 0x141bc9ee4: mov rdi, rax
    rdi = v5098;

    // 0x141bc9ee7: xor rdi, rsi
    rdi = t7;

    // 0x141bc9eea: imul rdi, rsi
    rdi = t8;

    // 0x141bc9eee: mov rcx, rdi
    rcx = v5109;

    // 0x141bc9ef1: shr rcx, 0x3c
    rcx = t9;

    // 0x141bc9ef5: mov rdx, rdi
    rdx = v5109;

    // 0x141bc9ef8: shr rdx, 0x20
    rdx = t10;

    // 0x141bc9efc: shr rdx, cl
    rdx = t11;

    // 0x141bc9f09: mov r9, rax
    r9 = v5098;

    // 0x141bc9f0c: mov r11, rax
    r11 = v5098;

    // 0x141bc9f0f: xor r9, r8
    r9 = t12;

    // 0x141bc9f12: imul r9, r8
    r9 = t13;

    // 0x141bc9f16: mov rcx, r9
    rcx = v5151;

    // 0x141bc9f19: shr rcx, 0x3c
    rcx = t14;

    // 0x141bc9f1d: mov rax, r9
    rax = v5151;

    // 0x141bc9f20: shr rax, 0x20
    rax = t15;

    // 0x141bc9f24: shr rax, cl
    rax = t16;

    // 0x141bc9f27: xor rdx, rdi
    rdx = t17;

    // 0x141bc9f2a: imul rdx, rsi
    rdx = t18;

    // 0x141bc9f2e: xor rax, r9
    rax = t19;

    // 0x141bc9f31: imul rax, r8
    rax = t20;

    // 0x141bc9f35: xor rdx, rax
    rdx = t21;

    // 0x141bc9f42: xor rcx, rdx
    rcx = t22;

    // 0x141bc9f45: mov r8, rcx
    r8 = v5211;

    // 0x141bc9f59: mov rsi, r11
    rsi = v5142;

    // 0x141bc9f5c: xor rsi, rdx
    rsi = t23;

    // 0x141bc9f5f: imul rsi, rdx
    rsi = t24;

    // 0x141bc9f63: mov rcx, rsi
    rcx = v5242;

    // 0x141bc9f66: shr rcx, 0x3c
    rcx = t25;

    // 0x141bc9f6a: mov rdi, rsi
    rdi = v5242;

    // 0x141bc9f6d: shr rdi, 0x20
    rdi = t26;

    // 0x141bc9f71: shr rdi, cl
    rdi = t27;

    // 0x141bc9f74: xor rdi, rsi
    rdi = t28;

    // 0x141bc9f77: imul rdi, rdx
    rdi = t29;

    // 0x141bc9f7b: xor rdi, rax
    rdi = t30;

    // 0x141bc9f88: xor rcx, rdi
    rcx = t31;

    // 0x141bc9f8b: mov r9, rcx
    r9 = v5291;

    // 0x141bc9f9f: mov rsi, r11
    rsi = v5142;

    // 0x141bc9fa2: mov rbx, r11
    rbx = v5142;

    // 0x141bc9fa5: xor rsi, rdx
    rsi = t32;

    // 0x141bc9fa8: imul rsi, rdx
    rsi = t33;

    // 0x141bc9fac: mov rcx, rsi
    rcx = v5324;

    // 0x141bc9faf: shr rcx, 0x3c
    rcx = t34;

    // 0x141bc9fb3: mov rdi, rsi
    rdi = v5324;

    // 0x141bc9fb6: shr rdi, 0x20
    rdi = t35;

    // 0x141bc9fba: shr rdi, cl
    rdi = t36;

    // 0x141bc9fbd: xor rdi, rsi
    rdi = t37;

    // 0x141bc9fc0: imul rdi, rdx
    rdi = t38;

    // 0x141bc9fc4: xor rdi, rax
    rdi = t39;

    // 0x141bc9fd1: xor rcx, rdi
    rcx = t40;

    // 0x141bc9fd4: mov rdi, rcx
    rdi = v5373;

    // 0x141bc9fde: mov r11, qword ptr [rbp - 0x18]
    r11 = v3337;

    // 0x141bc9ffc: imul rdx, rcx
    rdx = v5406;

    // 0x141bca000: mov rcx, r9
    rcx = v5298;

    // 0x141bca003: or rcx, r8
    rcx = t41;

    // 0x141bca009: or rcx, rdi
    rcx = t42;

    // 0x141bca00c: sete r12b
    r12 = t43;

    // 0x141bca01a: mov rdi, rbx
    rdi = v5315;

    // 0x141bca01d: xor rdi, rsi
    rdi = t44;

    // 0x141bca020: imul rdi, rsi
    rdi = t45;

    // 0x141bca024: mov rcx, rdi
    rcx = v5467;

    // 0x141bca027: shr rcx, 0x3c
    rcx = t46;

    // 0x141bca02b: mov r8, rdi
    r8 = v5467;

    // 0x141bca02e: shr r8, 0x20
    r8 = t47;

    // 0x141bca032: shr r8, cl
    r8 = t48;

    // 0x141bca035: and r12d, r11d
    r12 = t49;

    // 0x141bca038: xor r8, rdi
    r8 = t50;

    // 0x141bca03b: imul r8, rsi
    r8 = t51;

    // 0x141bca03f: xor r8, rax
    r8 = t52;

    // 0x141bca042: sub r8, r15
    r8 = t53;

    // 0x141bca045: sub r8, rdx
    r8 = t54;

    // 0x141bca052: add rax, r8
    rax = t55;

    // 0x141bca05f: mov r9, r14
    r9 = v4643;

    // 0x141bca062: xor r9, r8
    r9 = v5548;

    // 0x141bca069: mov rcx, r9
    rcx = v5559;

    // 0x141bca070: mov rdi, r9
    rdi = v5559;

    // 0x141bca077: shr rdi, cl
    rdi = v5574;

    // 0x141bca084: mov r11, r14
    r11 = v4643;

    // 0x141bca087: xor r11, r10
    r11 = v5588;

    // 0x141bca08e: mov rcx, r11
    rcx = v5599;

    // 0x141bca095: mov rsi, r11
    rsi = v5599;

    // 0x141bca0c7: mov r8, r14
    r8 = v4643;

    // 0x141bca0ca: xor r8, rdi
    r8 = v5666;

    // 0x141bca0d1: mov rcx, r8
    rcx = v5677;

    // 0x141bca0d8: mov r10, r8
    r10 = v5677;

    // 0x141bca0fd: imul rax, r12
    rax = t56;

    // 0x141bca101: mov r10, qword ptr [rbp - 0x10]
    r10 = v3408;

    // 0x141bca10b: lea rdi, [rdx + rax]
    rdi = t57;

    // 0x141bca10f: add rdi, r15
    rdi = t58;

    // 0x141bca11c: sub r8, rdi
    r8 = t59;

    // 0x141bca127: imul r8, r11
    r8 = v5771;

    // 0x141bca13e: mov r10, r14
    r10 = v4643;

    // 0x141bca141: xor r10, r9
    r10 = v5812;

    // 0x141bca148: mov rcx, r10
    rcx = v5823;

    // 0x141bca14f: mov r11, r10
    r11 = v5823;

    // 0x141bca177: mov r11, r9
    r11 = v5887;

    // 0x141bca184: mov r10, r14
    r10 = v4643;

    // 0x141bca187: xor r10, r9
    r10 = v5891;

    // 0x141bca18e: mov rcx, r10
    rcx = v5902;

    // 0x141bca195: mov r14, r10
    r14 = v5902;

    // 0x141bca1b6: mov rcx, r14
    rcx = v5951;

    // 0x141bca1bf: sub rcx, rax
    rcx = t60;

    // 0x141bca1c2: sub rcx, r8
    rcx = t61;

    // 0x141bca1cf: add rdx, rcx
    rdx = t62;

    // 0x141bca1d2: add rdi, qword ptr [rbp - 0x90]
    rdi = t63;

    // 0x141bca1d9: add rdi, r8
    rdi = t64;

    // 0x141bca1e6: add rax, rdi
    rax = t65;

    // 0x141bca1e9: mov rsi, rax
    rsi = v6031;

    // 0x141bca1fd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4061;

    // 0x141bca201: mov rax, rdi
    rax = v6073;

    // 0x141bca207: add rsi, rdx
    rsi = v6039;

    // 0x141bca20e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2805;

    // 0x141bca212: sub rsi, rax
    rsi = v6103;

    // 0x141bca215: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4621;

    // 0x141bca219: or rdx, qword ptr [rbp - 0x48]
    rdx = v5009;

    // 0x141bca224: or rdx, qword ptr [rbp - 0x50]
    rdx = v4855;

    // 0x141bca228: mov rcx, rdx
    rcx = v6133;

    // 0x141bca22b: mov r14, rdx
    r14 = v6133;

    // 0x141bca235: imul rcx, rsi
    rcx = v6105;

    // 0x141bca239: or r12, qword ptr [rbp - 0x20]
    r12 = t66;

    // 0x141bca241: add rax, rcx
    rax = v6155;

    // 0x141bca244: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2968;

    // 0x141bca248: sub rdx, rax
    rdx = t67;

    // 0x141bca24b: imul rdx, r12
    rdx = t68;

    // 0x141bca24f: add rcx, rdx
    rcx = t69;

    // 0x141bca252: sub rsi, rcx
    rsi = t70;

    // 0x141bca255: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2981;

    // 0x141bca25c: mov rcx, r13
    rcx = v6215;

    // 0x141bca25f: sub rcx, rax
    rcx = t71;

    // 0x141bca262: sub rcx, rdx
    rcx = t72;

    // 0x141bca265: add rdx, rax
    rdx = t73;

    // 0x141bca268: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6227;

    // 0x141bca26d: mov rax, rsi
    rax = v6207;

    // 0x141bca270: sub rax, rcx
    rax = t74;

    // 0x141bca273: add rdx, rcx
    rdx = t75;

    // 0x141bca27a: add rdx, rax
    rdx = v6257;

    // 0x141bca281: mov rcx, rdi
    rcx = v6073;

    // 0x141bca2a5: or r15, rsi
    r15 = v6326;

    // 0x141bca30e: or r15, rdx
    r15 = v6513;

    // 0x141bca311: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2994;

    // 0x141bca318: mov eax, ecx
    rax = t76;

    // 0x141bca31a: and eax, r13d
    rax = t77;

    // 0x141bca31d: add eax, eax
    rax = t78;

    // 0x141bca31f: lea r9d, [rcx + r13]
    r9 = t79;

    // 0x141bca323: mov r10, rcx
    r10 = v6527;

    // 0x141bca326: mov ecx, r9d
    rcx = t79;

    // 0x141bca329: sub r9d, eax
    r9 = t80;

    // 0x141bca32c: mov rdi, r10
    rdi = v6552;

    // 0x141bca32f: shr rdi, 0x1b
    rdi = t81;

    // 0x141bca333: mov rax, r13
    rax = v6215;

    // 0x141bca336: shr rax, 0x1b
    rax = t82;

    // 0x141bca33a: and edi, eax
    rdi = t83;

    // 0x141bca33c: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x141bca340: sub rax, r15
    rax = v6591;

    // 0x141bca347: imul rax, r14
    rax = v6593;

    // 0x141bca355: mov eax, r10d
    rax = t84;

    // 0x141bca358: and eax, r12d
    rax = t85;

    // 0x141bca35b: and ecx, r12d
    rcx = t86;

    // 0x141bca35e: and r9d, r12d
    r9 = t87;

    // 0x141bca361: mov r8, r13
    r8 = v6215;

    // 0x141bca364: shr r8, 0x1c
    r8 = t88;

    // 0x141bca368: mov rdx, r10
    rdx = v6552;

    // 0x141bca36b: shr rdx, 0x1c
    rdx = t89;

    // 0x141bca36f: mov r11d, edx
    r11 = t90;

    // 0x141bca372: and r11d, r12d
    r11 = t91;

    // 0x141bca375: add edx, r8d
    rdx = t92;

    // 0x141bca37d: seta r14b
    r14 = t93;

    // 0x141bca386: seta al
    rax = t94;

    // 0x141bca389: add edx, r14d
    rdx = t95;

    // 0x141bca38c: mov ebx, edx
    rbx = t95;

    // 0x141bca38e: and ebx, r12d
    rbx = t96;

    // 0x141bca391: sub edx, edi
    rdx = t97;

    // 0x141bca393: sub edx, eax
    rdx = t98;

    // 0x141bca395: and r12d, edx
    r12 = t99;

    // 0x141bca398: shl rdx, 0x1c
    rdx = t100;

    // 0x141bca39c: or r9, rdx
    r9 = t101;

    // 0x141bca39f: mov rsi, r10
    rsi = v6552;

    // 0x141bca3a2: shr rsi, 0x37
    rsi = t102;

    // 0x141bca3a6: mov rcx, r13
    rcx = v6215;

    // 0x141bca3a9: shr r13, 0x37
    r13 = t103;

    // 0x141bca3ad: and esi, r13d
    rsi = t104;

    // 0x141bca3b0: mov r13, r10
    r13 = v6552;

    // 0x141bca3b3: shr r13, 0x38
    r13 = t105;

    // 0x141bca3b7: shr rcx, 0x38
    rcx = t106;

    // 0x141bca3bb: mov r10, qword ptr [rbp - 0x78]
    r10 = v2859;

    // 0x141bca3cb: seta r11b
    r11 = t107;

    // 0x141bca3cf: add r8d, r14d
    r8 = t108;

    // 0x141bca3d9: sete r8b
    r8 = t109;

    // 0x141bca3dd: and r14b, r8b
    r14 = t110;

    // 0x141bca3e0: or r14b, r11b
    r14 = t111;

    // 0x141bca3e6: seta bl
    rbx = t112;

    // 0x141bca3f3: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3478;

    // 0x141bca3fa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4248;

    // 0x141bca405: add edi, eax
    rdi = t113;

    // 0x141bca407: neg edi
    rdi = t114;

    // 0x141bca40f: sete dil
    rdi = t115;

    // 0x141bca413: and al, dil
    rax = t116;

    // 0x141bca416: or al, bl
    rax = t117;

    // 0x141bca418: add al, sil
    rax = t118;

    // 0x141bca41b: mul dl
    rax = t119;

    // 0x141bca41d: add cl, r13b
    rcx = t120;

    // 0x141bca420: add cl, r14b
    rcx = t121;

    // 0x141bca42d: and rdi, r9
    rdi = t122;

    // 0x141bca430: add cl, al
    rcx = t123;

    // 0x141bca432: movzx eax, cl
    rax = t124;

    // 0x141bca435: shl rax, 0x38
    rax = t125;

    // 0x141bca439: or rdi, rax
    rdi = t126;

    // 0x141bca43c: mov rax, rdi
    rax = v7014;

    // 0x141bca43f: sub rax, r15
    rax = v7021;

    // 0x141bca442: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6612;

    // 0x141bca446: lea rcx, [rsi + r15]
    rcx = v7031;

    // 0x141bca44a: sub rax, rsi
    rax = t127;

    // 0x141bca44d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6593;

    // 0x141bca451: sub rdx, rsi
    rdx = t128;

    // 0x141bca454: imul rax, qword ptr [rbp - 0x38]
    rax = t129;

    // 0x141bca459: add rcx, rax
    rcx = t130;

    // 0x141bca45c: sub rdx, rax
    rdx = t131;

    // 0x141bca45f: mov rax, qword ptr [rbp - 0x30]
    rax = v5933;

    // 0x141bca463: or rax, qword ptr [rbp - 0x18]
    rax = v5779;

    // 0x141bca467: imul rdx, rax
    rdx = v7065;

    // 0x141bca46b: add rdx, rcx
    rdx = t132;

    // 0x141bca46e: mov rsi, rdx
    rsi = v7086;

    // 0x141bca47b: mov r14, r10
    r14 = v6829;

    // 0x141bca481: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x141bca485: mov r9, qword ptr [rbp - 0x108]
    r9 = v2844;

    // 0x141bca48c: sub rdx, r9
    rdx = t133;

    // 0x141bca48f: sub rdx, rcx
    rdx = t134;

    // 0x141bca492: mov r8, rdx
    r8 = v7119;

    // 0x141bca49f: add rdx, r8
    rdx = t135;

    // 0x141bca4a2: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5373;

    // 0x141bca4a9: or r10, qword ptr [rbp - 0xb8]
    r10 = t136;

    // 0x141bca4b5: mov r8b, byte ptr [rbp - 1]
    r8 = t137;

    // 0x141bca4bc: or r10, qword ptr [rbp - 0xc0]
    r10 = t138;

    // 0x141bca4c3: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x141bca4ca: mov r10, qword ptr [rbp - 0x10]
    r10 = v6084;

    // 0x141bca4d2: mov r10, qword ptr [rbp - 0x70]
    r10 = v6269;

    // 0x141bca4e4: setne sil
    rsi = t139;

    // 0x141bca4e8: or sil, r8b
    rsi = t139;

    // 0x141bca4eb: and sil, bl
    rsi = t140;

    // 0x141bca4ee: movzx esi, sil
    rsi = t141;

    // 0x141bca4f2: or rsi, rax
    rsi = t142;

    // 0x141bca4f9: mov rbx, rax
    rbx = v7075;

    // 0x141bca4fc: imul rdx, rsi
    rdx = t143;

    // 0x141bca50d: add rsi, rdx
    rsi = t144;

    // 0x141bca522: mov r13, qword ptr [rbp - 0x58]
    r13 = v4621;

    // 0x141bca534: add rdx, rsi
    rdx = v7290;

    // 0x141bca537: mov r8, qword ptr [rbp - 0x50]
    r8 = v4855;

    // 0x141bca53b: imul rdx, r8
    rdx = v7292;

    // 0x141bca543: or r8, qword ptr [rbp - 0x40]
    r8 = t145;

    // 0x141bca547: or r8, qword ptr [rbp - 0xa8]
    r8 = v7313;

    // 0x141bca54e: mov r10, qword ptr [rbp - 0x110]
    r10 = v2952;

    // 0x141bca555: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4380;

    // 0x141bca55c: sub r10, r11
    r10 = v7327;

    // 0x141bca55f: mov r9, r8
    r9 = v7320;

    // 0x141bca562: or r9, rax
    r9 = t146;

    // 0x141bca565: imul r9, r10
    r9 = t147;

    // 0x141bca569: add r9, r11
    r9 = v7348;

    // 0x141bca57e: mov rax, r14
    rax = v7098;

    // 0x141bca584: mov r11, qword ptr [rbp - 0x68]
    r11 = v2965;

    // 0x141bca598: imul r8, r11
    r8 = t148;

    // 0x141bca59c: add r9, r8
    r9 = t149;

    // 0x141bca59f: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4182;

    // 0x141bca5a6: sub r15, r9
    r15 = t150;

    // 0x141bca5a9: add r15, r10
    r15 = t151;

    // 0x141bca5ac: sub r11, r8
    r11 = t152;

    // 0x141bca5af: mov r14, qword ptr [rbp - 0x18]
    r14 = v5779;

    // 0x141bca5b3: imul r15, r14
    r15 = v7424;

    // 0x141bca5b7: sub r11, r15
    r11 = t153;

    // 0x141bca5ba: add r15, r9
    r15 = t154;

    // 0x141bca5c7: add r8, r15
    r8 = t155;

    // 0x141bca5ca: mov r15, qword ptr [rbp - 0x30]
    r15 = v5933;

    // 0x141bca5d2: add r8, r11
    r8 = v7464;

    // 0x141bca5dd: mov r8, qword ptr [rbp - 0x88]
    r8 = v2994;

    // 0x141bca5e4: sub r8, rdi
    r8 = t156;

    // 0x141bca5e7: imul r8, qword ptr [rbp - 0x28]
    r8 = t157;

    // 0x141bca5ec: add r8, rdi
    r8 = t158;

    // 0x141bca604: mov r10, qword ptr [rbp - 0x120]
    r10 = v2846;

    // 0x141bca60b: lea r8, [r10 + rdi]
    r8 = t159;

    // 0x141bca60f: mov r11, qword ptr [rbp - 0x118]
    r11 = v3007;

    // 0x141bca616: sub r11, r8
    r11 = t160;

    // 0x141bca623: add r9, r11
    r9 = t161;

    // 0x141bca626: sub rcx, r10
    rcx = t162;

    // 0x141bca629: sub rcx, rdi
    rcx = t163;

    // 0x141bca62c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6133;

    // 0x141bca633: imul r10, r9
    r10 = v7555;

    // 0x141bca637: sub rcx, r10
    rcx = t164;

    // 0x141bca644: add rdi, rcx
    rdi = t165;

    // 0x141bca647: imul rdi, qword ptr [rbp - 0x38]
    rdi = t166;

    // 0x141bca64c: sub r9, r10
    r9 = t167;

    // 0x141bca64f: sub r9, rdi
    r9 = t168;

    // 0x141bca652: imul r9, rbx
    r9 = v7615;

    // 0x141bca656: add r10, r8
    r10 = t169;

    // 0x141bca659: add r10, rdi
    r10 = t170;

    // 0x141bca666: add rax, r10
    rax = t171;

    // 0x141bca669: add rax, r9
    rax = t172;

    // 0x141bca67e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x141bca688: mov r9, qword ptr [rbp - 0x48]
    r9 = v5009;

    // 0x141bca690: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5951;

    // 0x141bca697: sub r8, rax
    r8 = v7690;

    // 0x141bca6a7: add rax, rdi
    rax = v7674;

    // 0x141bca6aa: mov r8, rdi
    r8 = v7674;

    // 0x141bca6be: add rdi, rcx
    rdi = v7722;

    // 0x141bca707: sub rsi, rcx
    rsi = v7788;

    // 0x141bca717: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7820;

    // 0x141bca72c: imul r8, qword ptr [rbp - 0x40]
    r8 = t173;

    // 0x141bca731: sub rsi, r8
    rsi = t174;

    // 0x141bca73e: add r9, rsi
    r9 = t175;

    // 0x141bca741: imul r9, r14
    r9 = v7864;

    // 0x141bca745: sub rsi, r9
    rsi = t176;

    // 0x141bca752: add r10, rsi
    r10 = t177;

    // 0x141bca759: add rax, qword ptr [rbp - 0x98]
    rax = v2919;

    // 0x141bca763: add rax, rcx
    rax = v7906;

    // 0x141bca769: add rax, r8
    rax = t178;

    // 0x141bca76c: add rax, r9
    rax = t179;

    // 0x141bca76f: add rax, r10
    rax = v7938;

    // 0x141bca77c: add rcx, rax
    rcx = t180;

    // 0x141bca77f: add rcx, qword ptr [rbp - 0x10]
    rcx = t181;

    // 0x141bca78a: pop rbp
    rbp = v2057;

    // 0x1404347d0: mov rsp, r12
    rsp = v7168;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7183;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7094;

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
    rsi = v7263;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7352;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7478;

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
    rdi = v7511;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7653;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404347e0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x1403eb998: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142667ab8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142667ac9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bc979e: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bc97ad: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0x7a;
    *(uint8_t*)0x7fff001feda5 = 0x39;
    *(uint8_t*)0x7fff001feda4 = 0xb2;
    *(uint8_t*)0x7fff001feda3 = 0x2d;
    *(uint8_t*)0x7fff001feda2 = 0xbd;
    *(uint8_t*)0x7fff001feda1 = 0x96;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141bc97b9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t266;
    *(uint8_t*)0x7fff001fedfe = t267;
    *(uint8_t*)0x7fff001fedfd = t268;
    *(uint8_t*)0x7fff001fedfc = t269;
    *(uint8_t*)0x7fff001fedfb = t270;
    *(uint8_t*)0x7fff001fedfa = t271;
    *(uint8_t*)0x7fff001fedf9 = t272;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x141bc97c2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t273;
    *(uint8_t*)0x7fff001fee0e = t274;
    *(uint8_t*)0x7fff001fee0d = t275;
    *(uint8_t*)0x7fff001fee0c = t276;
    *(uint8_t*)0x7fff001fee0b = t277;
    *(uint8_t*)0x7fff001fee0a = t278;
    *(uint8_t*)0x7fff001fee09 = t279;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141bc97ce: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t280;
    *(uint8_t*)0x7fff001fedb6 = t281;
    *(uint8_t*)0x7fff001fedb5 = t282;
    *(uint8_t*)0x7fff001fedb4 = t283;
    *(uint8_t*)0x7fff001fedb3 = t284;
    *(uint8_t*)0x7fff001fedb2 = t285;
    *(uint8_t*)0x7fff001fedb1 = t286;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141bc97e2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t287;
    *(uint8_t*)0x7fff001fed16 = t288;
    *(uint8_t*)0x7fff001fed15 = t289;
    *(uint8_t*)0x7fff001fed14 = t290;
    *(uint8_t*)0x7fff001fed13 = t291;
    *(uint8_t*)0x7fff001fed12 = t292;
    *(uint8_t*)0x7fff001fed11 = t293;
    *(uint64_t*)0x7fff001fed10 = v2846;

    // 0x141bc980b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xab60354727486720;

    // 0x141bc9837: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2919;

    // 0x141bc9850: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t294;
    *(uint8_t*)0x7fff001fed26 = t295;
    *(uint8_t*)0x7fff001fed25 = t296;
    *(uint8_t*)0x7fff001fed24 = t297;
    *(uint8_t*)0x7fff001fed23 = t298;
    *(uint8_t*)0x7fff001fed22 = t299;
    *(uint8_t*)0x7fff001fed21 = t300;
    *(uint64_t*)0x7fff001fed20 = v2952;

    // 0x141bc985f: mov edx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t301;

    // 0x141bc9867: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t302;
    *(uint8_t*)0x7fff001fedc6 = t303;
    *(uint8_t*)0x7fff001fedc5 = t304;
    *(uint8_t*)0x7fff001fedc4 = t305;
    *(uint8_t*)0x7fff001fedc3 = t242;
    *(uint8_t*)0x7fff001fedc2 = t243;
    *(uint8_t*)0x7fff001fedc1 = t244;
    *(uint64_t*)0x7fff001fedc0 = v2968;

    // 0x141bc9873: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t306;
    *(uint8_t*)0x7fff001fed56 = t307;
    *(uint8_t*)0x7fff001fed55 = t308;
    *(uint8_t*)0x7fff001fed54 = t309;
    *(uint8_t*)0x7fff001fed53 = t310;
    *(uint8_t*)0x7fff001fed52 = t311;
    *(uint8_t*)0x7fff001fed51 = t312;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x141bc9882: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t313;
    *(uint8_t*)0x7fff001fedae = t314;
    *(uint8_t*)0x7fff001fedad = t315;
    *(uint8_t*)0x7fff001fedac = t316;
    *(uint8_t*)0x7fff001fedab = t317;
    *(uint8_t*)0x7fff001fedaa = t318;
    *(uint8_t*)0x7fff001feda9 = t319;
    *(uint64_t*)0x7fff001feda8 = v2994;

    // 0x141bc9891: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t320;
    *(uint8_t*)0x7fff001fed1e = t321;
    *(uint8_t*)0x7fff001fed1d = t322;
    *(uint8_t*)0x7fff001fed1c = t323;
    *(uint8_t*)0x7fff001fed1b = t324;
    *(uint8_t*)0x7fff001fed1a = t325;
    *(uint8_t*)0x7fff001fed19 = t326;
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x141bc98c4: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x1240;

    // 0x141bc98d9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc98f6: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3142;

    // 0x141bc9927: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x141bc9931: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3222;

    // 0x141bc9955: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2887;

    // 0x141bc995d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3287;

    // 0x141bc996f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4222f3dd6027c1e1;

    // 0x141bc9972: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141bc9982: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4222f3dd6027c1e2;

    // 0x141bc99af: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3337;

    // 0x141bc99bf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x270e86e44be6bf72;

    // 0x141bc99c8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3408;

    // 0x141bc99f9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0x71;
    *(uint8_t*)0x7fff001fed45 = 0x3b;
    *(uint8_t*)0x7fff001fed44 = 0xcf;
    *(uint8_t*)0x7fff001fed43 = 0xa5;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3478;

    // 0x141bc9a0a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xfd;
    *(uint8_t*)0x7fff001fedbe = 0x89;
    *(uint8_t*)0x7fff001fedbd = 0xc8;
    *(uint8_t*)0x7fff001fedbc = 0x34;
    *(uint8_t*)0x7fff001fedbb = 0x81;
    *(uint8_t*)0x7fff001fedba = 0x2d;
    *(uint8_t*)0x7fff001fedb9 = 0x68;
    *(uint64_t*)0x7fff001fedb8 = v2859;

    // 0x141bc9a36: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x141bc9a40: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141bc9a55: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3595;

    // 0x141bc9a6e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3623;

    // 0x141bc9ad3: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9adb: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9b2e: cmp qword ptr [rbp - 0x30], r11
    *(bytes<0>*)<sym> = v3623;

    // 0x141bc9b36: cmp rsi, r11
    *(bytes<0>*)<sym> = v3676;

    // 0x141bc9b4b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9b55: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9b78: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9b87: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4061;

    // 0x141bc9ba8: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc9bdb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xe5;
    *(uint8_t*)0x7fff001fed3e = 0xed;
    *(uint8_t*)0x7fff001fed3d = 0x4c;
    *(uint8_t*)0x7fff001fed3c = 0xf;
    *(uint8_t*)0x7fff001fed3b = 0x95;
    *(uint8_t*)0x7fff001fed3a = 0x73;
    *(uint8_t*)0x7fff001fed39 = 0x40;
    *(uint64_t*)0x7fff001fed38 = v4182;

    // 0x141bc9c12: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe5;
    *(uint8_t*)0x7fff001fed66 = 0xed;
    *(uint8_t*)0x7fff001fed65 = 0x4c;
    *(uint8_t*)0x7fff001fed64 = 0xf;
    *(uint8_t*)0x7fff001fed63 = 0x95;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0x40;
    *(uint64_t*)0x7fff001fed60 = v4248;

    // 0x141bc9ccd: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4380;

    // 0x141bc9d44: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1eee02ede61cc2c;

    // 0x141bc9d54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4621;

    // 0x141bc9e23: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4855;

    // 0x141bc9e6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ad0f43637ef139f;

    // 0x141bc9ea4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5009;

    // 0x141bc9eb2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xbc;
    *(uint8_t*)0x7fff001fed5e = 0xa1;
    *(uint8_t*)0x7fff001fed5d = 0xc5;
    *(uint8_t*)0x7fff001fed5c = 0x9a;
    *(uint8_t*)0x7fff001fed5b = 0x81;
    *(uint8_t*)0x7fff001fed5a = 0x5e;
    *(uint8_t*)0x7fff001fed59 = 0x85;
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x141bc9f48: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t327;
    *(uint8_t*)0x7fff001fed76 = t328;
    *(uint8_t*)0x7fff001fed75 = t329;
    *(uint8_t*)0x7fff001fed74 = t330;
    *(uint8_t*)0x7fff001fed73 = t331;
    *(uint8_t*)0x7fff001fed72 = t332;
    *(uint8_t*)0x7fff001fed71 = t333;
    *(uint64_t*)0x7fff001fed70 = v5211;

    // 0x141bc9f8e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t334;
    *(uint8_t*)0x7fff001fed7e = t335;
    *(uint8_t*)0x7fff001fed7d = t336;
    *(uint8_t*)0x7fff001fed7c = t337;
    *(uint8_t*)0x7fff001fed7b = t338;
    *(uint8_t*)0x7fff001fed7a = t339;
    *(uint8_t*)0x7fff001fed79 = t340;
    *(uint64_t*)0x7fff001fed78 = v5291;

    // 0x141bc9fd7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t341;
    *(uint8_t*)0x7fff001fed86 = t342;
    *(uint8_t*)0x7fff001fed85 = t343;
    *(uint8_t*)0x7fff001fed84 = t344;
    *(uint8_t*)0x7fff001fed83 = t345;
    *(uint8_t*)0x7fff001fed82 = t346;
    *(uint8_t*)0x7fff001fed81 = t347;
    *(uint64_t*)0x7fff001fed80 = v5373;

    // 0x141bc9ff8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5414;

    // 0x141bca035: and r12d, r11d
    *(bytes<0>*)<sym> = t348;

    // 0x141bca0f9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t349;
    *(uint8_t*)0x7fff001fedf6 = t350;
    *(uint8_t*)0x7fff001fedf5 = t351;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint8_t*)0x7fff001fedf3 = t353;
    *(uint8_t*)0x7fff001fedf2 = t354;
    *(uint8_t*)0x7fff001fedf1 = t355;
    *(uint64_t*)0x7fff001fedf0 = v5497;

    // 0x141bca123: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5779;

    // 0x141bca170: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69a9bfbef9de19a4;

    // 0x141bca1af: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xf;
    *(uint8_t*)0x7fff001fed6e = 0xd4;
    *(uint8_t*)0x7fff001fed6d = 0xb7;
    *(uint8_t*)0x7fff001fed6c = 0xb9;
    *(uint8_t*)0x7fff001fed6b = 0x2d;
    *(uint8_t*)0x7fff001fed6a = 0xe9;
    *(uint8_t*)0x7fff001fed69 = 0x9e;
    *(uint64_t*)0x7fff001fed68 = v5951;

    // 0x141bca1f0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5933;

    // 0x141bca20a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v6084;

    // 0x141bca21d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6115;

    // 0x141bca22e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6133;

    // 0x141bca23d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v6159;

    // 0x141bca27d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t370;
    *(uint8_t*)0x7fff001fedc6 = t371;
    *(uint8_t*)0x7fff001fedc5 = t372;
    *(uint8_t*)0x7fff001fedc4 = t373;
    *(uint8_t*)0x7fff001fedc3 = t374;
    *(uint8_t*)0x7fff001fedc2 = t375;
    *(uint8_t*)0x7fff001fedc1 = t376;
    *(uint64_t*)0x7fff001fedc0 = v6269;

    // 0x141bca2c8: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141bca2df: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x141bca2ee: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x141bca2f5: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x141bca318: mov eax, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x141bca31a: and eax, r13d
    *(bytes<0>*)<sym> = t378;

    // 0x141bca31d: add eax, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141bca31f: lea r9d, [rcx + r13]
    *(bytes<0>*)<sym> = t380;

    // 0x141bca329: sub r9d, eax
    *(bytes<0>*)<sym> = t381;

    // 0x141bca33a: and edi, eax
    *(bytes<0>*)<sym> = t382;

    // 0x141bca343: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v6593;

    // 0x141bca34b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v6612;

    // 0x141bca355: mov eax, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x141bca358: and eax, r12d
    *(bytes<0>*)<sym> = t398;

    // 0x141bca35b: and ecx, r12d
    *(bytes<0>*)<sym> = t399;

    // 0x141bca35e: and r9d, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x141bca36f: mov r11d, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141bca372: and r11d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x141bca375: add edx, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x141bca37b: cmp eax, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x141bca383: cmp r9d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x141bca389: add edx, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x141bca38e: and ebx, r12d
    *(bytes<0>*)<sym> = t407;

    // 0x141bca391: sub edx, edi
    *(bytes<0>*)<sym> = t408;

    // 0x141bca393: sub edx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141bca395: and r12d, edx
    *(bytes<0>*)<sym> = t410;

    // 0x141bca3ad: and esi, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x141bca3c8: cmp r11d, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x141bca3cf: add r8d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x141bca3d2: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t414;

    // 0x141bca3e3: cmp r12d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x141bca401: mov qword ptr [r8 + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v6904;

    // 0x141bca405: add edi, eax
    *(bytes<0>*)<sym> = t416;

    // 0x141bca407: neg edi
    *(bytes<0>*)<sym> = t417;

    // 0x141bca409: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t418;

    // 0x141bca432: movzx eax, cl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x141bca4ce: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t421;
    *(uint8_t*)0x7fff001fee46 = t422;
    *(uint8_t*)0x7fff001fee45 = t423;
    *(uint8_t*)0x7fff001fee44 = t424;
    *(uint8_t*)0x7fff001fee43 = t425;
    *(uint8_t*)0x7fff001fee42 = t426;
    *(uint8_t*)0x7fff001fee41 = t427;
    *(uint64_t*)0x7fff001fee40 = v7170;

    // 0x141bca4d6: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
    *(uint64_t*)0x7fff001fee48 = v7183;

    // 0x141bca4db: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t435;
    *(uint8_t*)0x7fff001fee76 = t436;
    *(uint8_t*)0x7fff001fee75 = t437;
    *(uint8_t*)0x7fff001fee74 = t438;
    *(uint8_t*)0x7fff001fee73 = t439;
    *(uint8_t*)0x7fff001fee72 = t440;
    *(uint8_t*)0x7fff001fee71 = t441;
    *(uint64_t*)0x7fff001fee70 = v7094;

    // 0x141bca4ee: movzx esi, sil
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x141bca4f5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v7229;

    // 0x141bca510: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
    *(uint64_t*)0x7fff001feec8 = v7263;

    // 0x141bca56c: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v7352;

    // 0x141bca5d5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v7478;

    // 0x141bca5ef: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t472;
    *(uint8_t*)0x7fff001fef9e = t473;
    *(uint8_t*)0x7fff001fef9d = t474;
    *(uint8_t*)0x7fff001fef9c = t475;
    *(uint8_t*)0x7fff001fef9b = t476;
    *(uint8_t*)0x7fff001fef9a = t477;
    *(uint8_t*)0x7fff001fef99 = t478;
    *(uint64_t*)0x7fff001fef98 = v7511;

    // 0x141bca66c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t479;
    *(uint8_t*)0x7fff001fefb6 = t480;
    *(uint8_t*)0x7fff001fefb5 = t481;
    *(uint8_t*)0x7fff001fefb4 = t482;
    *(uint8_t*)0x7fff001fefb3 = t483;
    *(uint8_t*)0x7fff001fefb2 = t484;
    *(uint8_t*)0x7fff001fefb1 = t485;
    *(uint64_t*)0x7fff001fefb0 = v7653;

    // 0x141bca6c1: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x53;
    *(uint8_t*)0x7fff001fefde = 0x35;
    *(uint8_t*)0x7fff001fefdd = 0xc0;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0x29;
    *(uint8_t*)0x7fff001fefda = 0xf9;
    *(uint8_t*)0x7fff001fefd9 = 0x50;
    *(uint64_t*)0x7fff001fefd8 = v7734;

    // 0x141bca6dd: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x97;
    *(uint8_t*)0x7fff001fefe6 = 0xac;
    *(uint8_t*)0x7fff001fefe5 = 0x8f;
    *(uint8_t*)0x7fff001fefe4 = 0xeb;
    *(uint8_t*)0x7fff001fefe3 = 0xc;
    *(uint8_t*)0x7fff001fefe2 = 0xf3;
    *(uint8_t*)0x7fff001fefe1 = 0xd;
    *(uint64_t*)0x7fff001fefe0 = v7763;

    // 0x1404347d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1404347d8;

    // 0x1404347e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1404347e4;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t486;
    *(uint8_t*)0xe5ed4c0f957340ae = t486;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t487;
    *(uint8_t*)0xe5ed4c0f957340ae = t487;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t488;
    *(uint8_t*)0xe5ed4c0f957340ae = t488;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t489;
    *(uint8_t*)0xe5ed4c0f957340ae = t489;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t490;
    *(uint8_t*)0xe5ed4c0f957340ae = t490;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t491;
    *(uint8_t*)0xe5ed4c0f957340ae = t491;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t492;
    *(uint8_t*)0xe5ed4c0f957340ae = t492;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t493;
    *(uint8_t*)0xe5ed4c0f957340ae = t493;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t494;
    *(uint8_t*)0xe5ed4c0f957340ae = t494;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t495;
    *(uint8_t*)0xe5ed4c0f957340ae = t495;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t496;
    *(uint8_t*)0xe5ed4c0f957340ae = t496;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t497;
    *(uint8_t*)0xe5ed4c0f957340ae = t497;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t498;
    *(uint8_t*)0xe5ed4c0f957340ae = t498;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t499;
    *(uint8_t*)0xe5ed4c0f957340ae = t499;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t500;
    *(uint8_t*)0xe5ed4c0f957340ae = t500;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t501;
    *(uint8_t*)0xe5ed4c0f957340ae = t501;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t502;
    *(uint8_t*)0xe5ed4c0f957340ae = t502;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t503;
    *(uint8_t*)0xe5ed4c0f957340ae = t503;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t504;
    *(uint8_t*)0xe5ed4c0f957340ae = t504;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t505;
    *(uint8_t*)0xe5ed4c0f957340ae = t505;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t506;
    *(uint8_t*)0xe5ed4c0f957340ae = t506;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t507;
    *(uint8_t*)0xe5ed4c0f957340ae = t507;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t508;
    *(uint8_t*)0xe5ed4c0f957340ae = t508;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t509;
    *(uint8_t*)0xe5ed4c0f957340ae = t509;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t510;
    *(uint8_t*)0xe5ed4c0f957340ae = t510;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t511;
    *(uint8_t*)0xe5ed4c0f957340ae = t511;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t512;
    *(uint8_t*)0xe5ed4c0f957340ae = t512;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t513;
    *(uint8_t*)0xe5ed4c0f957340ae = t513;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t514;
    *(uint8_t*)0xe5ed4c0f957340ae = t514;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t515;
    *(uint8_t*)0xe5ed4c0f957340ae = t515;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t516;
    *(uint8_t*)0xe5ed4c0f957340ae = t516;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t517;
    *(uint8_t*)0xe5ed4c0f957340ae = t517;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t518;
    *(uint8_t*)0xe5ed4c0f957340ae = t518;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t519;
    *(uint8_t*)0xe5ed4c0f957340ae = t519;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t520;
    *(uint8_t*)0xe5ed4c0f957340ae = t520;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t521;
    *(uint8_t*)0xe5ed4c0f957340ae = t521;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t522;
    *(uint8_t*)0xe5ed4c0f957340ae = t522;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t523;
    *(uint8_t*)0xe5ed4c0f957340ae = t523;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t524;
    *(uint8_t*)0xe5ed4c0f957340ae = t524;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t525;
    *(uint8_t*)0xe5ed4c0f957340ae = t525;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t526;
    *(uint8_t*)0xe5ed4c0f957340ae = t526;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t527;
    *(uint8_t*)0xe5ed4c0f957340ae = t527;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t528;
    *(uint8_t*)0xe5ed4c0f957340ae = t528;
```
