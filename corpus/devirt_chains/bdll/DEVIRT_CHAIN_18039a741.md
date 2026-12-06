# Devirtualized pseudocode — chain bdll_18039a741

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039a741` |
| seed | `0x4eee4a7ee5ac9206` |
| insns_emulated | `3648` |
| expected_insns | `1200` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe84d1248677dd5cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1153 |
| raw mem_writes | 6229 |
| stmts after lifting | 2782 |
| constant-only writes before fold | 1247 |
| constant-only writes after fold  | 1247 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x573ed63b5d8eeda4
   rcx = 0x600000000400
   rdx = 0x50
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe84d1248677dd5ce
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2897)
    t2 = (v2903 - v2919)
    t3 = (v2934 + v2926)
    t4 = (v2919 + v2897)
    t5 = (v2950 + v2946)
    t6 = (v3696 - v3030)
    t7 = (v3946 + v3694)
    t8 = (v3963 - v3953)
    t9 = (v3991 + v3970)
   t10 = (v4005 + v3978)
   t11 = (v4180 - v3831)
   t12 = (v4256 - v3030)
   t13 = (v4301 - v4294)
   t14 = (v4311 + v4303)
   t15 = (v4294 + v3030)
   t16 = (v4363 + v4258)
   t17 = (v4373 + v3030)
   t18 = (v4409 - v4402)
   t19 = (v4419 + v4411)
   t20 = (v4402 + v4290)
   t21 = (v4471 - v4469)
   t22 = (v4481 - v4462)
   t23 = (v4491 + v4483)
   t24 = (v4462 + v4469)
   t25 = (v4534 - v4527)
   t26 = (v4544 + v4536)
   t27 = (v4527 + v4290)
   t28 = (v4583 - v4576)
   t29 = (v4593 + v4585)
   t30 = (v4576 + v4469)
   t31 = (v4632 - v4625)
   t32 = (v4642 + v4634)
   t33 = (v4625 + v4469)
   t34 = (v4694 - v4687)
   t35 = (v4704 + v4696)
   t36 = (v4718 + v4687)
   t37 = (v4754 - v4747)
   t38 = (v4764 + v4756)
   t39 = (v4747 + v4290)
   t40 = (v4473 + v4363)
   t41 = (v4258 - v4806)
   t42 = (v4821 + v4813)
   t43 = (v4806 + v4290)
   t44 = (v4389 + v4664)
   t45 = (v5029 + v4290)
   t46 = zext<?>(v5047)
   t47 = zext<?>(v5050)
   t48 = zext<?>(v5058)
   t49 = zext<?>(v5061)
   t50 = (v5069 >> 0x1f)
   t51 = zext<?>(v5078)
   t52 = zext<?>(v5081)
   t53 = zext<?>(v5097)
   t54 = (v5098 << 0x1f)
   t55 = (v5062 | v5108)
   t56 = zext<?>(v5122)
   t57 = (v5130 >> 0x3e)
   t58 = concat(extract<63:8>(v5132), (extract<7:0>(v5132) + zext<?>(v5141)))
   t59 = zext<?>(v5156)
   t60 = (v5157 << 0x3e)
   t61 = (v5115 & v5166)
   t62 = (v5168 | v5159)
   t63 = (v5029 + v5175)
   t64 = (v5193 - v5039)
   t65 = (v5039 + v5020)
   t66 = (v5217 + v5209)
   t67 = (v5640 ^ v5636)
   t68 = (v5642 * v5636)
   t69 = (v5653 >> 0x3c)
   t70 = (v5662 >> 0x20)
   t71 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t72 = (v5671 ^ v5649)
   t73 = (v5698 * v5636)
   t74 = (v5711 ^ v5709)
   t75 = (v5715 * v5709)
   t76 = (v5726 >> 0x3c)
   t77 = (v5735 >> 0x20)
   t78 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
   t79 = (v5744 ^ v5722)
   t80 = (v5751 * v5709)
   t81 = (v5705 ^ v5758)
   t82 = concat(extract<63:8>(v5175), ((v5819 == 1) ? 0x1 : 0x0))
   t83 = (v5829 ^ v5827)
   t84 = (v5833 * v5827)
   t85 = (v5844 >> 0x3c)
   t86 = (v5853 >> 0x20)
   t87 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
   t88 = (v5862 ^ v5840)
   t89 = (v5869 * v5827)
   t90 = (v5876 ^ v5758)
   t91 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
   t92 = (v5921 ^ v5919)
   t93 = (v5923 * v5919)
   t94 = (v5934 >> 0x3c)
   t95 = (v5943 >> 0x20)
   t96 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t97 = (v5952 ^ v5930)
   t98 = (v5963 * v5919)
   t99 = zext<?>(v5974)
  t100 = concat(extract<63:8>(v5975), (((v5819 == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v5975), ((((v5819 == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) & 0x1))
  t102 = (v5970 ^ v5758)
  t103 = concat(0x0, ((v6013 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6017)
  t105 = (v6029 ^ v6027)
  t106 = (v6031 * v6027)
  t107 = (v6042 >> 0x3c)
  t108 = (v6051 >> 0x20)
  t109 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t110 = (v6060 ^ v6038)
  t111 = (v6073 * v6027)
  t112 = (v6080 ^ v5758)
  t113 = (v6110 - v6102)
  t114 = (v6120 + v6112)
  t115 = zext<?>(v6131)
  t116 = zext<?>(v6134)
  t117 = (v6122 * v6135)
  t118 = (v6159 - v6153)
  t119 = (v6179 ^ v6175)
  t120 = (v6181 * v6175)
  t121 = (v6192 >> 0x3c)
  t122 = (v6201 >> 0x20)
  t123 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
  t124 = (v6210 ^ v6188)
  t125 = (v6226 ^ v6224)
  t126 = (v6228 * v6224)
  t127 = (v6239 >> 0x3c)
  t128 = (v6248 >> 0x20)
  t129 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
  t130 = (v6217 * v6175)
  t131 = (v6257 ^ v6235)
  t132 = (v6268 * v6224)
  t133 = (v6264 ^ v6275)
  t134 = (v6330 ^ v6328)
  t135 = (v6332 * v6328)
  t136 = (v6343 >> 0x3c)
  t137 = (v6352 >> 0x20)
  t138 = (v6354 >> (zext<64>(extract<7:0>(v6345)) & 0x3f))
  t139 = (v6361 ^ v6339)
  t140 = (v6391 * v6328)
  t141 = (v6398 ^ v6275)
  t142 = concat(extract<63:8>(v6235), ((v6417 == 1) ? 0x1 : 0x0))
  t143 = (v6427 ^ v6425)
  t144 = (v6429 * v6425)
  t145 = (v6440 >> 0x3c)
  t146 = (v6449 >> 0x20)
  t147 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
  t148 = zext<?>(v6490)
  t149 = (v6458 ^ v6436)
  t150 = (v6493 * v6425)
  t151 = (v6500 ^ v6275)
  t152 = concat(extract<63:8>(v6504), ((v6519 == 1) ? 0x1 : 0x0))
  t153 = (v6529 ^ v6527)
  t154 = (v6531 * v6527)
  t155 = (v6542 >> 0x3c)
  t156 = (v6551 >> 0x20)
  t157 = (v6553 >> (zext<64>(extract<7:0>(v6544)) & 0x3f))
  t158 = (v6560 ^ v6538)
  t159 = (v6590 * v6527)
  t160 = (v6597 ^ v6275)
  t161 = (v6601 - v6102)
  t162 = (v6608 - v6153)
  t163 = (v6632 + v6624)
  t164 = (v6642 + v6153)
  t165 = (v6666 + v6658)
  t166 = concat(extract<63:8>(v6235), (((v6417 == 1) ? 0x1 : 0x0) & ((v6322 == 1) ? 0x1 : 0x0)))
  t167 = concat(extract<63:8>(v6235), ((((v6417 == 1) ? 0x1 : 0x0) & ((v6322 == 1) ? 0x1 : 0x0)) & ((v6519 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v6691)
  t169 = (v6776 | v6791)
  t170 = (v6793 * v6739)
  t171 = (v6865 - v6814)
  t172 = (v6867 - v6859)
  t173 = (v6883 + v6875)
  t174 = (v6885 * v6778)
  t175 = (v6903 + v6911)
  t176 = (v6934 ^ v3060)
  t177 = (v6951 - v6942)
  t178 = (v6975 - v6967)
  t179 = (v6953 - v6989)
  t180 = (v7005 * v6767)
  t181 = zext<?>(v7024)
  t182 = zext<?>(v7032)
  t183 = zext<?>(v7035)
  t184 = zext<?>(v7043)
  t185 = zext<?>(v7052)
  t186 = zext<?>(v7055)
  t187 = zext<?>(v7063)
  t188 = zext<?>(v7072)
  t189 = zext<?>(v7081)
  t190 = zext<?>(v7090)
  t191 = (v7098 >> 0x1f)
  t192 = zext<?>(v7107)
  t193 = zext<?>(v7110)
  t194 = (v7120 >> 0x1e)
  t195 = zext<?>(v7131)
  t196 = concat(0x0, (((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7164)
  t198 = zext<?>(v7175)
  t199 = zext<?>(v7184)
  t200 = (v7185 << 0x1f)
  t201 = (v7091 | v7195)
  t202 = zext<?>(v7209)
  t203 = zext<?>(v7217)
  t204 = (v7225 >> 0x3e)
  t205 = concat(extract<63:8>(v7227), (extract<7:0>(v7227) + zext<?>(v7236)))
  t206 = concat(extract<63:8>(v7218), (((~(v7269) & ~(v7273)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7314)
  t208 = concat(extract<63:8>(v7277), ((v7321 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & ((v7321 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & ((v7321 == 1) ? 0x1 : 0x0)) | (((~(v7269) & ~(v7273)) == 1) ? 0x1 : 0x0)))
  t211 = concat(extract<63:8>(v7227), ((extract<7:0>(v7227) + zext<?>(v7236)) - (((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & ((v7321 == 1) ? 0x1 : 0x0)) | (((~(v7269) & ~(v7273)) == 1) ? 0x1 : 0x0))))
  t212 = (v7202 & v7347)
  t213 = zext<?>(v7357)
  t214 = (v7358 << 0x3e)
  t215 = (v7349 - v6967)
  t216 = (v7367 + v7360)
  t217 = (v7375 - v6985)
  t218 = (v6985 + v6967)
  t219 = (v7383 - v7399)
  t220 = (v6997 - v7399)
  t221 = (v7391 + v7399)
  t222 = (v7483 - v7476)
  t223 = (v7485 + v7493)
  t224 = (v7495 - v7552)
  t225 = (v7568 * v7570)
  t226 = (v7576 - v7518)
  t227 = (v7578 - v7548)
  t228 = (v7586 - v7572)
  t229 = (v7594 + v7493)
  t230 = (v7560 - v7572)
  t231 = (v7610 + v7572)
  t232 = (v7656 + v7648)
  t233 = (v7689 - v7691)
  t234 = (v7701 - v7691)
  t235 = (v7693 + v7711)
  t236 = (v7570 | v7546)
  t237 = (v7728 * v7713)
  t238 = (v7703 - v7730)
  t239 = (v7734 + v7711)
  t240 = (v7713 - v7730)
  t241 = (v7730 + v4007)
  t242 = (v7809 - v7811)
  t243 = (v7821 * v7721)
  t244 = (v7840 - v7811)
  t245 = (v7848 - v7825)
  t246 = (v7864 + v7856)
  t247 = (v7823 - v7825)
  t248 = (v7825 + v7811)
  t249 = (v7922 & v7924)
  t250 = (v7926 + v7926)
  t251 = (v7941 + v7924)
  t252 = (v7943 - v7933)
  t253 = (v7972 & v7970)
  t254 = (v7951 & v7970)
  t255 = (v7988 >> 0x23)
  t256 = (v7997 >> 0x22)
  t257 = zext<?>(v8006)
  t258 = zext<?>(v8022)
  t259 = (v7953 & v7970)
  t260 = zext<?>(v8046)
  t261 = zext<?>(v8066)
  t262 = (v8067 << 0x23)
  t263 = (v8031 + v8084)
  t264 = (v8092 + v8075)
  t265 = (v8084 + v3034)
  t266 = (v8108 - v8116)
  t267 = (v8120 * v6769)
  t268 = (v8116 + v7963)
  t269 = (v8140 + v8132)
  t270 = (v8142 + v8128)
  t271 = (v8169 - v8171)
  t272 = (v8221 + v8171)
  t273 = (v8269 * v8261)
  t274 = (v8261 - v8271)
  t275 = (v8291 - v8275)
  t276 = (v7924 - v8344)
  t277 = (v8354 + v8344)
  t278 = (v8366 - v7511)
  t279 = (v8376 + v8368)
  t280 = (v8402 * v8378)
  t281 = concat(extract<63:8>(v8368), ((v6519 == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v8368), (((v6519 == 1) ? 0x1 : 0x0) & ((v6417 == 1) ? 0x1 : 0x0)))
  t283 = concat(extract<63:8>(v8368), ((((v6519 == 1) ? 0x1 : 0x0) & ((v6417 == 1) ? 0x1 : 0x0)) & ((v6322 == 1) ? 0x1 : 0x0)))
  t284 = zext<?>(v8485)
  t285 = zext<?>(v8495)
  t286 = concat(extract<63:8>(v8496), (((v6013 == 1) ? 0x1 : 0x0) & ((v5819 == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v8496), ((((v6013 == 1) ? 0x1 : 0x0) & ((v5819 == 1) ? 0x1 : 0x0)) & v2894))
  t288 = zext<?>(v8513)
  t289 = zext<?>(v8518)
  t290 = zext<?>(v8697)
  t291 = (v7721 * v8704)
  t292 = (v8716 - v8712)
  t293 = (v8704 - v8712)
  t294 = zext<?>(v8786)
  t295 = extract<63:0>(v6490)
  t296 = -(v8789)
  t297 = extract<63:0>(v8786)
  t298 = -((v8801 + zext<?>(v8795)))
  t299 = (v8793 * v8556)
  t300 = extract<127:64>((zext<?>(v8793) * zext<?>(v8556)))
  t301 = (v8805 * v8556)
  t302 = (v8829 | v8825)
  t303 = (v8824 + v8789)
  t304 = ((v8833 + v8801) + zext<?>(v8842))
  t305 = (v8880 - v8878)
  t306 = (v8890 + v8882)
  t307 = (v8892 * v8920)
  t308 = (v8912 + v8922)
  t309 = (v8983 * v8920)
  t310 = (v8973 - v8991)
  t311 = (v9003 + v8995)
  t312 = (v9037 + v8991)
  t313 = (v9069 + v9061)
  t314 = (v9071 + v6716)
  t315 = zext<?>(v9171)
  t316 = (v9264 * v9262)
  t317 = (v9270 >> 0x20)
  t318 = (v9279 >> 0x3c)
  t319 = (v9288 >> (zext<64>(extract<7:0>(v9281)) & 0x3f))
  t320 = (v9297 << 0x32)
  t321 = (v9301 | v9119)
  t322 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t323 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t324 = (v9317 - v9315)
  t325 = (v9290 ^ v9266)
  t326 = (v9336 * v9262)
  t327 = (v9343 ^ v9141)
  t328 = (v9272 >> (zext<64>(extract<7:0>(v9281)) & 0x3f))
  t329 = (v9354 ^ v9266)
  t330 = (v9361 * v9262)
  t331 = (v9368 ^ v9141)
  t332 = (v9379 * v9372)
  t333 = (v9385 ^ v9141)
  t334 = (v9387 ^ v9381)
  t335 = (v9401 * v9347)
  t336 = (v9407 - v9403)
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
  t421 = extract<63:56>(v2805)
  t422 = extract<55:48>(v2805)
  t423 = extract<47:40>(v2805)
  t424 = extract<39:32>(v2805)
  t425 = extract<31:24>(v2805)
  t426 = extract<23:16>(v2805)
  t427 = extract<15:8>(v2805)
  t428 = extract<63:56>(v2818)
  t429 = extract<55:48>(v2818)
  t430 = extract<47:40>(v2818)
  t431 = extract<39:32>(v2818)
  t432 = extract<31:24>(v2818)
  t433 = extract<23:16>(v2818)
  t434 = extract<15:8>(v2818)
  t435 = extract<63:56>(v3004)
  t436 = extract<55:48>(v3004)
  t437 = extract<47:40>(v3004)
  t438 = extract<39:32>(v3004)
  t439 = extract<31:24>(v3004)
  t440 = extract<23:16>(v3004)
  t441 = extract<15:8>(v3004)
  t442 = extract<63:56>(v3017)
  t443 = extract<55:48>(v3017)
  t444 = extract<47:40>(v3017)
  t445 = extract<39:32>(v3017)
  t446 = extract<31:24>(v3017)
  t447 = extract<23:16>(v3017)
  t448 = extract<15:8>(v3017)
  t449 = extract<63:56>(v3034)
  t450 = extract<55:48>(v3034)
  t451 = extract<47:40>(v3034)
  t452 = extract<39:32>(v3034)
  t453 = extract<31:24>(v3034)
  t454 = extract<23:16>(v3034)
  t455 = extract<15:8>(v3034)
  t456 = extract<63:56>(v3047)
  t457 = extract<55:48>(v3047)
  t458 = extract<47:40>(v3047)
  t459 = extract<39:32>(v3047)
  t460 = extract<31:24>(v3047)
  t461 = extract<23:16>(v3047)
  t462 = extract<15:8>(v3047)
  t463 = extract<63:56>(v3060)
  t464 = extract<55:48>(v3060)
  t465 = extract<47:40>(v3060)
  t466 = extract<39:32>(v3060)
  t467 = extract<31:24>(v3060)
  t468 = extract<23:16>(v3060)
  t469 = extract<15:8>(v3060)
  t470 = extract<63:56>(v3073)
  t471 = extract<55:48>(v3073)
  t472 = extract<47:40>(v3073)
  t473 = extract<39:32>(v3073)
  t474 = extract<31:24>(v3073)
  t475 = extract<23:16>(v3073)
  t476 = extract<15:8>(v3073)
  t477 = extract<63:56>(v3125)
  t478 = extract<55:48>(v3125)
  t479 = extract<47:40>(v3125)
  t480 = extract<39:32>(v3125)
  t481 = extract<31:24>(v3125)
  t482 = extract<23:16>(v3125)
  t483 = extract<15:8>(v3125)
  t484 = extract<63:56>(v2897)
  t485 = extract<55:48>(v2897)
  t486 = extract<47:40>(v2897)
  t487 = extract<39:32>(v2897)
  t488 = extract<31:24>(v2897)
  t489 = extract<23:16>(v2897)
  t490 = extract<15:8>(v2897)
  t491 = extract<63:56>(v3030)
  t492 = extract<55:48>(v3030)
  t493 = extract<47:40>(v3030)
  t494 = extract<39:32>(v3030)
  t495 = extract<31:24>(v3030)
  t496 = extract<23:16>(v3030)
  t497 = extract<15:8>(v3030)
  t498 = extract<63:56>(v3527)
  t499 = extract<55:48>(v3527)
  t500 = extract<47:40>(v3527)
  t501 = extract<39:32>(v3527)
  t502 = extract<31:24>(v3527)
  t503 = extract<23:16>(v3527)
  t504 = extract<15:8>(v3527)
  t505 = extract<63:56>(v3571)
  t506 = extract<55:48>(v3571)
  t507 = extract<47:40>(v3571)
  t508 = extract<39:32>(v3571)
  t509 = extract<31:24>(v3571)
  t510 = extract<23:16>(v3571)
  t511 = extract<15:8>(v3571)
  t512 = extract<63:56>(v3712)
  t513 = extract<55:48>(v3712)
  t514 = extract<47:40>(v3712)
  t515 = extract<39:32>(v3712)
  t516 = extract<31:24>(v3712)
  t517 = extract<23:16>(v3712)
  t518 = extract<15:8>(v3712)
  t519 = extract<63:56>(v3953)
  t520 = extract<55:48>(v3953)
  t521 = extract<47:40>(v3953)
  t522 = extract<39:32>(v3953)
  t523 = extract<31:24>(v3953)
  t524 = extract<23:16>(v3953)
  t525 = extract<15:8>(v3953)
  t526 = extract<63:56>(v4007)
  t527 = extract<55:48>(v4007)
  t528 = extract<47:40>(v4007)
  t529 = extract<39:32>(v4007)
  t530 = extract<31:24>(v4007)
  t531 = extract<23:16>(v4007)
  t532 = extract<15:8>(v4007)
  t533 = extract<63:56>(v4026)
  t534 = extract<55:48>(v4026)
  t535 = extract<47:40>(v4026)
  t536 = extract<39:32>(v4026)
  t537 = extract<31:24>(v4026)
  t538 = extract<23:16>(v4026)
  t539 = extract<15:8>(v4026)
  t540 = extract<63:56>(v3831)
  t541 = extract<55:48>(v3831)
  t542 = extract<47:40>(v3831)
  t543 = extract<39:32>(v3831)
  t544 = extract<31:24>(v3831)
  t545 = extract<23:16>(v3831)
  t546 = extract<15:8>(v3831)
  t547 = extract<63:56>(v4233)
  t548 = extract<55:48>(v4233)
  t549 = extract<47:40>(v4233)
  t550 = extract<39:32>(v4233)
  t551 = extract<31:24>(v4233)
  t552 = extract<23:16>(v4233)
  t553 = extract<15:8>(v4233)
  t554 = extract<31:24>(v4343)
  t555 = extract<23:16>(v4343)
  t556 = extract<15:8>(v4343)
  t557 = extract<7:0>(v4343)
  t558 = extract<31:0>(v4343)
  t559 = extract<31:24>(v4391)
  t560 = extract<23:16>(v4391)
  t561 = extract<15:8>(v4391)
  t562 = extract<7:0>(v4391)
  t563 = extract<31:0>(v4391)
  t564 = extract<31:24>(v4451)
  t565 = extract<23:16>(v4451)
  t566 = extract<15:8>(v4451)
  t567 = extract<7:0>(v4451)
  t568 = extract<31:0>(v4451)
  t569 = extract<63:56>(v4666)
  t570 = extract<55:48>(v4666)
  t571 = extract<47:40>(v4666)
  t572 = extract<39:32>(v4666)
  t573 = extract<31:24>(v4666)
  t574 = extract<23:16>(v4666)
  t575 = extract<15:8>(v4666)
  t576 = extract<63:56>(v4726)
  t577 = extract<55:48>(v4726)
  t578 = extract<47:40>(v4726)
  t579 = extract<39:32>(v4726)
  t580 = extract<31:24>(v4726)
  t581 = extract<23:16>(v4726)
  t582 = extract<15:8>(v4726)
  t583 = extract<63:56>(v4290)
  t584 = extract<55:48>(v4290)
  t585 = extract<47:40>(v4290)
  t586 = extract<39:32>(v4290)
  t587 = extract<31:24>(v4290)
  t588 = extract<23:16>(v4290)
  t589 = extract<15:8>(v4290)
  t590 = extract<63:56>(v4869)
  t591 = extract<55:48>(v4869)
  t592 = extract<47:40>(v4869)
  t593 = extract<39:32>(v4869)
  t594 = extract<31:24>(v4869)
  t595 = extract<23:16>(v4869)
  t596 = extract<15:8>(v4869)
  t597 = extract<63:56>(v4999)
  t598 = extract<55:48>(v4999)
  t599 = extract<47:40>(v4999)
  t600 = extract<39:32>(v4999)
  t601 = extract<31:24>(v4999)
  t602 = extract<23:16>(v4999)
  t603 = extract<15:8>(v4999)
  t604 = extract<31:0>(v5045)
  t605 = (v5047 & 0x7fffffff)
  t606 = extract<31:0>((0x998 + v5045))
  t607 = (v5058 & 0x7fffffff)
  t608 = extract<31:0>(v5071)
  t609 = (v5078 & 0x7fffffff)
  t610 = (v5061 - v5050)
  t611 = (extract<31:0>(v5071) + zext<?>(v5091))
  t612 = (v5097 & 0x7fffffff)
  t613 = (v5122 - v5081)
  t614 = (extract<7:0>(v5132) + zext<?>(v5141))
  t615 = zext<?>(v5155)
  t616 = extract<63:56>(v5175)
  t617 = extract<55:48>(v5175)
  t618 = extract<47:40>(v5175)
  t619 = extract<39:32>(v5175)
  t620 = extract<31:24>(v5175)
  t621 = extract<23:16>(v5175)
  t622 = extract<15:8>(v5175)
  t623 = extract<63:56>(v5231)
  t624 = extract<55:48>(v5231)
  t625 = extract<47:40>(v5231)
  t626 = extract<39:32>(v5231)
  t627 = extract<31:24>(v5231)
  t628 = extract<23:16>(v5231)
  t629 = extract<15:8>(v5231)
  t630 = (v5804 - v5811)
  t631 = ((v5819 == 1) ? 0x1 : 0x0)
  t632 = (v5880 - v5887)
  t633 = extract<31:0>(v5821)
  t634 = (v5991 - v5998)
  t635 = extract<31:0>(v6015)
  t636 = ((v6013 == 1) ? 0x1 : 0x0)
  t637 = extract<63:56>(v6084)
  t638 = extract<55:48>(v6084)
  t639 = extract<47:40>(v6084)
  t640 = extract<39:32>(v6084)
  t641 = extract<31:24>(v6084)
  t642 = extract<23:16>(v6084)
  t643 = extract<15:8>(v6084)
  t644 = ((((v5819 == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) & 0x1)
  t645 = zext<?>(v6130)
  t646 = (v6131 & v6017)
  t647 = extract<63:56>(v6135)
  t648 = extract<55:48>(v6135)
  t649 = extract<47:40>(v6135)
  t650 = extract<39:32>(v6135)
  t651 = extract<31:24>(v6134)
  t652 = extract<23:16>(v6134)
  t653 = extract<15:8>(v6134)
  t654 = (v6307 - v6314)
  t655 = ((v6322 == 1) ? 0x1 : 0x0)
  t656 = (v6402 - v6409)
  t657 = ((v6417 == 1) ? 0x1 : 0x0)
  t658 = concat(v5587, v5588, v5589, v5590, v5591, v5592, v5593, v5594, v4454, v4455, v4456, v4457, v4394, v4395, v4396, v4397)
  t659 = (v6504 - v6511)
  t660 = ((((v6417 == 1) ? 0x1 : 0x0) & ((v6322 == 1) ? 0x1 : 0x0)) & ((v6519 == 1) ? 0x1 : 0x0))
  t661 = zext<?>(v6690)
  t662 = extract<63:56>(v6716)
  t663 = extract<55:48>(v6716)
  t664 = extract<47:40>(v6716)
  t665 = extract<39:32>(v6716)
  t666 = extract<31:24>(v6716)
  t667 = extract<23:16>(v6716)
  t668 = extract<15:8>(v6716)
  t669 = extract<63:56>(v6769)
  t670 = extract<55:48>(v6769)
  t671 = extract<47:40>(v6769)
  t672 = extract<39:32>(v6769)
  t673 = extract<63:56>(v7007)
  t674 = extract<55:48>(v7007)
  t675 = extract<47:40>(v7007)
  t676 = extract<39:32>(v7007)
  t677 = extract<31:24>(v7007)
  t678 = extract<23:16>(v7007)
  t679 = extract<15:8>(v7007)
  t680 = (extract<31:0>(v6177) & 0x7fffffff)
  t681 = extract<31:0>(v6949)
  t682 = (v7032 & 0x1aaadf6d)
  t683 = (v7035 + v7035)
  t684 = extract<31:0>((0x5aaadf6d + v6949))
  t685 = (v7052 & 0x7fffffff)
  t686 = -(v7043)
  t687 = (v7063 + extract<31:0>(v6949))
  t688 = (v7072 + 0x5aaadf6d)
  t689 = (v7081 & 0x7fffffff)
  t690 = extract<31:0>(v7100)
  t691 = (v7107 & 0x7fffffff)
  t692 = (extract<31:0>(v7124) & 0x1d27cb7)
  t693 = (v7090 - v7055)
  t694 = (v7055 - v7024)
  t695 = ((extract<31:0>(v7100) + 0xe93e5b) + zext<?>(v7158))
  t696 = (v7164 - v7131)
  t697 = (v7175 - extract<31:0>(v7154))
  t698 = (v7184 & 0x7fffffff)
  t699 = (v7164 & 0x7fffffff)
  t700 = (v7217 - v7110)
  t701 = extract<63:56>(v7254)
  t702 = extract<55:48>(v7254)
  t703 = extract<47:40>(v7254)
  t704 = extract<39:32>(v7254)
  t705 = extract<31:24>(v7254)
  t706 = extract<23:16>(v7254)
  t707 = extract<15:8>(v7254)
  t708 = (v7209 - v7217)
  t709 = extract<63:56>(v7277)
  t710 = extract<55:48>(v7277)
  t711 = extract<47:40>(v7277)
  t712 = extract<39:32>(v7277)
  t713 = extract<31:24>(v7277)
  t714 = extract<23:16>(v7277)
  t715 = extract<15:8>(v7277)
  t716 = extract<63:56>(v6804)
  t717 = extract<55:48>(v6804)
  t718 = extract<47:40>(v6804)
  t719 = extract<39:32>(v6804)
  t720 = extract<31:24>(v6804)
  t721 = extract<23:16>(v6804)
  t722 = extract<15:8>(v6804)
  t723 = extract<63:56>(v6915)
  t724 = extract<55:48>(v6915)
  t725 = extract<47:40>(v6915)
  t726 = extract<39:32>(v6915)
  t727 = extract<31:24>(v6915)
  t728 = extract<23:16>(v6915)
  t729 = extract<15:8>(v6915)
  t730 = (v7131 + extract<31:0>(v7154))
  t731 = ((extract<7:0>(v7227) + zext<?>(v7236)) - (((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & ((v7321 == 1) ? 0x1 : 0x0)) | (((~(v7269) & ~(v7273)) == 1) ? 0x1 : 0x0)))
  t732 = zext<?>(v7356)
  t733 = extract<63:56>(v7453)
  t734 = extract<55:48>(v7453)
  t735 = extract<47:40>(v7453)
  t736 = extract<39:32>(v7453)
  t737 = extract<31:24>(v7453)
  t738 = extract<23:16>(v7453)
  t739 = extract<15:8>(v7453)
  t740 = extract<63:56>(v7670)
  t741 = extract<55:48>(v7670)
  t742 = extract<47:40>(v7670)
  t743 = extract<39:32>(v7670)
  t744 = extract<31:24>(v7670)
  t745 = extract<23:16>(v7670)
  t746 = extract<15:8>(v7670)
  t747 = extract<63:56>(v7790)
  t748 = extract<55:48>(v7790)
  t749 = extract<47:40>(v7790)
  t750 = extract<39:32>(v7790)
  t751 = extract<31:24>(v7790)
  t752 = extract<23:16>(v7790)
  t753 = extract<15:8>(v7790)
  t754 = (extract<31:0>(v7999) & 0x1de27d11)
  t755 = (v7981 - v7974)
  t756 = (extract<31:0>(v7990) + zext<?>(v8016))
  t757 = (v7981 - v8031)
  t758 = (v8022 - (v8006 + zext<?>(v8040)))
  t759 = extract<63:56>(v7914)
  t760 = extract<55:48>(v7914)
  t761 = extract<47:40>(v7914)
  t762 = extract<39:32>(v7914)
  t763 = extract<31:24>(v7914)
  t764 = extract<23:16>(v7914)
  t765 = extract<15:8>(v7914)
  t766 = (v8046 + 0xef13e88)
  t767 = extract<63:56>(v8150)
  t768 = extract<55:48>(v8150)
  t769 = extract<47:40>(v8150)
  t770 = extract<39:32>(v8150)
  t771 = extract<31:24>(v8150)
  t772 = extract<23:16>(v8150)
  t773 = extract<15:8>(v8150)
  t774 = extract<63:56>(v8236)
  t775 = extract<55:48>(v8236)
  t776 = extract<47:40>(v8236)
  t777 = extract<39:32>(v8236)
  t778 = extract<31:24>(v8236)
  t779 = extract<23:16>(v8236)
  t780 = extract<15:8>(v8236)
  t781 = extract<63:56>(v8325)
  t782 = extract<55:48>(v8325)
  t783 = extract<47:40>(v8325)
  t784 = extract<39:32>(v8325)
  t785 = extract<31:24>(v8325)
  t786 = extract<23:16>(v8325)
  t787 = extract<15:8>(v8325)
  t788 = ((((v6519 == 1) ? 0x1 : 0x0) & ((v6417 == 1) ? 0x1 : 0x0)) & ((v6322 == 1) ? 0x1 : 0x0))
  t789 = zext<?>(v8484)
  t790 = ((((v6013 == 1) ? 0x1 : 0x0) & ((v5819 == 1) ? 0x1 : 0x0)) & v2894)
  t791 = zext<?>(v8512)
  t792 = (extract<31:0>(v8516) & v8513)
  t793 = extract<63:56>(v8358)
  t794 = extract<55:48>(v8358)
  t795 = extract<47:40>(v8358)
  t796 = extract<39:32>(v8358)
  t797 = extract<31:24>(v8358)
  t798 = extract<23:16>(v8358)
  t799 = extract<15:8>(v8358)
  t800 = extract<63:56>(v8423)
  t801 = extract<55:48>(v8423)
  t802 = extract<47:40>(v8423)
  t803 = extract<39:32>(v8423)
  t804 = extract<31:24>(v8423)
  t805 = extract<23:16>(v8423)
  t806 = extract<15:8>(v8423)
  t807 = extract<31:0>(v2818)
  t808 = concat(extract<31:0>((v6490 >> 0x60)), extract<31:0>((v6490 >> 0x40)), extract<31:0>((v6490 >> 0x60)), extract<31:0>((v6490 >> 0x40)))
  t809 = extract<63:56>(v8784)
  t810 = extract<55:48>(v8784)
  t811 = extract<47:40>(v8784)
  t812 = extract<39:32>(v8784)
  t813 = extract<31:24>(v8784)
  t814 = extract<23:16>(v8784)
  t815 = extract<15:8>(v8784)
  t816 = extract<63:56>(v8840)
  t817 = extract<55:48>(v8840)
  t818 = extract<47:40>(v8840)
  t819 = extract<39:32>(v8840)
  t820 = extract<31:24>(v8840)
  t821 = extract<23:16>(v8840)
  t822 = extract<15:8>(v8840)
  t823 = extract<63:56>(v8848)
  t824 = extract<55:48>(v8848)
  t825 = extract<47:40>(v8848)
  t826 = extract<39:32>(v8848)
  t827 = extract<31:24>(v8848)
  t828 = extract<23:16>(v8848)
  t829 = extract<15:8>(v8848)
  t830 = extract<63:56>(v8926)
  t831 = extract<55:48>(v8926)
  t832 = extract<47:40>(v8926)
  t833 = extract<39:32>(v8926)
  t834 = extract<31:24>(v8926)
  t835 = extract<23:16>(v8926)
  t836 = extract<15:8>(v8926)
  t837 = concat(v8868, v8869, v8870, v8871, v8872, v8873, v8874, v8875, v8857, v8858, v8859, v8860, v8861, v8862, v8863, v8864)
  t838 = extract<63:56>(v9135)
  t839 = extract<55:48>(v9135)
  t840 = extract<47:40>(v9135)
  t841 = extract<39:32>(v9135)
  t842 = extract<31:24>(v9135)
  t843 = extract<23:16>(v9135)
  t844 = extract<15:8>(v9135)
  t845 = extract<63:56>(v9139)
  t846 = extract<55:48>(v9139)
  t847 = extract<47:40>(v9139)
  t848 = extract<39:32>(v9139)
  t849 = extract<31:24>(v9139)
  t850 = extract<23:16>(v9139)
  t851 = extract<15:8>(v9139)
  t852 = extract<63:56>(v9155)
  t853 = extract<55:48>(v9155)
  t854 = extract<47:40>(v9155)
  t855 = extract<39:32>(v9155)
  t856 = extract<31:24>(v9155)
  t857 = extract<23:16>(v9155)
  t858 = extract<15:8>(v9155)
  t859 = extract<63:56>(v9113)
  t860 = extract<55:48>(v9113)
  t861 = extract<47:40>(v9113)
  t862 = extract<39:32>(v9113)
  t863 = extract<31:24>(v9113)
  t864 = extract<23:16>(v9113)
  t865 = extract<15:8>(v9113)
  t866 = extract<63:56>(v9147)
  t867 = extract<55:48>(v9147)
  t868 = extract<47:40>(v9147)
  t869 = extract<39:32>(v9147)
  t870 = extract<31:24>(v9147)
  t871 = extract<23:16>(v9147)
  t872 = extract<15:8>(v9147)
  t873 = (v9308 - v9319)
  t874 = extract<7:0>(v9403)
  t875 = (0x2 * extract<7:0>(v9403))
  t876 = (0x3 * extract<7:0>(v9403))
  t877 = (0x4 * extract<7:0>(v9403))
  t878 = (0x5 * extract<7:0>(v9403))
  t879 = (0x6 * extract<7:0>(v9403))
  t880 = (0x7 * extract<7:0>(v9403))
  t881 = (0x8 * extract<7:0>(v9403))
  t882 = (0x9 * extract<7:0>(v9403))
  t883 = (0xa * extract<7:0>(v9403))
  t884 = (0xb * extract<7:0>(v9403))
  t885 = (0xc * extract<7:0>(v9403))
  t886 = (0xd * extract<7:0>(v9403))
  t887 = (0xe * extract<7:0>(v9403))
  t888 = (0xf * extract<7:0>(v9403))
  t889 = (0x10 * extract<7:0>(v9403))
  t890 = (0x11 * extract<7:0>(v9403))
  t891 = (0x12 * extract<7:0>(v9403))
  t892 = (0x13 * extract<7:0>(v9403))
  t893 = (0x14 * extract<7:0>(v9403))
  t894 = (0x15 * extract<7:0>(v9403))
  t895 = (0x16 * extract<7:0>(v9403))
  t896 = (0x17 * extract<7:0>(v9403))
  t897 = (0x18 * extract<7:0>(v9403))
  t898 = (0x19 * extract<7:0>(v9403))
  t899 = (0x1a * extract<7:0>(v9403))
  t900 = (0x1b * extract<7:0>(v9403))
  t901 = (0x1c * extract<7:0>(v9403))
  t902 = (0x1d * extract<7:0>(v9403))
  t903 = (0x1e * extract<7:0>(v9403))
  t904 = (0x1f * extract<7:0>(v9403))
  t905 = (0x20 * extract<7:0>(v9403))
  t906 = (0x21 * extract<7:0>(v9403))
  t907 = (0x22 * extract<7:0>(v9403))
  t908 = (0x23 * extract<7:0>(v9403))
  t909 = (0x24 * extract<7:0>(v9403))
  t910 = (0x25 * extract<7:0>(v9403))
  t911 = (0x26 * extract<7:0>(v9403))
  t912 = (0x27 * extract<7:0>(v9403))
  t913 = (0x28 * extract<7:0>(v9403))
  t914 = (0x29 * extract<7:0>(v9403))
  t915 = (0x2a * extract<7:0>(v9403))
  t916 = (0x2b * extract<7:0>(v9403))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a6f2c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a39a01: mov rbp, rsp
    rbp = v2770;

    // 0x180a39a0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a39a16: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a39a1f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a39a2b: mov rdi, r12
    rdi = v2673;

    // 0x180a39a2e: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180a39a61: mov r8, rcx
    r8 = v2882;

    // 0x180a39a68: mov r10, qword ptr [rdi + 0xa0]
    r10 = v2055;

    // 0x180a39a76: mov rdx, r15
    rdx = v2899;

    // 0x180a39a79: sub rdx, r10
    rdx = t1;

    // 0x180a39a7c: mov rax, rcx
    rax = v2882;

    // 0x180a39a7f: imul rax, rdx
    rax = v2903;

    // 0x180a39a90: sub rdx, rcx
    rdx = t2;

    // 0x180a39a9d: add rsi, rdx
    rsi = t3;

    // 0x180a39aa7: imul rsi, r8
    rsi = v2936;

    // 0x180a39aab: add rcx, r10
    rcx = t4;

    // 0x180a39aae: add rcx, rsi
    rcx = t5;

    // 0x180a39ab1: mov rdx, r15
    rdx = v2899;

    // 0x180a39ab7: imul rdx, r8
    rdx = v2968;

    // 0x180a39ac2: mov rsi, qword ptr [rdi + 0x50]
    rsi = v2234;

    // 0x180a39acd: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x180a39ad8: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x180a39ae3: mov rbx, qword ptr [rdi + 0xb8]
    rbx = v2054;

    // 0x180a39aea: mov r11, qword ptr [rdi + 0xc0]
    r11 = v2398;

    // 0x180a39af1: mov rsi, qword ptr [rdi + 0xc8]
    rsi = v2051;

    // 0x180a39aff: mov rsi, qword ptr [rdi + 0xf0]
    rsi = v2247;

    // 0x180a39b0d: mov r13, qword ptr [rdi + 0x120]
    r13 = v2058;

    // 0x180a39b18: mov r14, qword ptr [rdi + 0x138]
    r14 = v2053;

    // 0x180a39b42: mov rsi, qword ptr [rdi + 0x170]
    rsi = v2411;

    // 0x180a39b50: mov rsi, qword ptr [rdi + 0x178]
    rsi = v2057;

    // 0x180a39bdd: mov rax, r11
    rax = v3032;

    // 0x180a39cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x180a39ce6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3125;

    // 0x180a39cfe: mov rax, r15
    rax = v2899;

    // 0x180a39d01: mov r14, r11
    r14 = v3032;

    // 0x180a39d07: mov rdx, rax
    rdx = v3597;

    // 0x180a39d1a: mov r11, qword ptr [rbp - 0x48]
    r11 = v2882;

    // 0x180a39d1e: imul rsi, r11
    rsi = v3617;

    // 0x180a39d4c: add rcx, rdi
    rcx = v3674;

    // 0x180a39d4f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3047;

    // 0x180a39d56: mov rdx, r13
    rdx = v3694;

    // 0x180a39d59: sub rdx, rbx
    rdx = t6;

    // 0x180a39d60: mov r9, r8
    r9 = v3274;

    // 0x180a39d63: add rdx, rbx
    rdx = v3030;

    // 0x180a39d81: mov rdx, rax
    rdx = v3597;

    // 0x180a39d94: imul rsi, r11
    rsi = v3754;

    // 0x180a39dc2: add rcx, rdi
    rcx = v3809;

    // 0x180a39dcf: mov r15, qword ptr [rdx + rcx]
    r15 = v3712;

    // 0x180a39de0: mov rdx, rax
    rdx = v3597;

    // 0x180a39df3: imul rsi, r11
    rsi = v3854;

    // 0x180a39e04: mov rdx, rdi
    rdx = v3868;

    // 0x180a39e07: mov r8, rdi
    r8 = v3868;

    // 0x180a39e2e: add rcx, rdi
    rcx = v3924;

    // 0x180a39e3e: add rsi, r13
    rsi = t7;

    // 0x180a39e4e: sub rdx, rsi
    rdx = t8;

    // 0x180a39e51: mov rdi, rsi
    rdi = v3953;

    // 0x180a39e65: add rsi, rdx
    rsi = t9;

    // 0x180a39e76: add rdx, rdi
    rdx = t10;

    // 0x180a39e80: add rsi, rdx
    rsi = v4007;

    // 0x180a39ebb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2991;

    // 0x180a39ec8: imul rdx, r11
    rdx = v4066;

    // 0x180a39ef0: add rcx, rax
    rcx = v4150;

    // 0x180a39f11: sub rax, r15
    rax = t11;

    // 0x180a39f1c: add rax, r15
    rax = v3831;

    // 0x180a39f34: mov rax, r11
    rax = v4254;

    // 0x180a39f37: sub rax, rbx
    rax = t12;

    // 0x180a39f3a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2852;

    // 0x180a39f41: or rcx, r9
    rcx = v3710;

    // 0x180a39f44: mov rdx, rcx
    rdx = v4268;

    // 0x180a39f4b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3112;

    // 0x180a39f55: mov r14, rbx
    r14 = v3030;

    // 0x180a39f65: mov rsi, rax
    rsi = v4258;

    // 0x180a39f68: sub rsi, rdx
    rsi = t13;

    // 0x180a39f75: add rdi, rsi
    rdi = t14;

    // 0x180a39f7c: add rdx, rbx
    rdx = t15;

    // 0x180a39f7f: add rdx, rdi
    rdx = v4325;

    // 0x180a39f8c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3125;

    // 0x180a39fbd: lea rsi, [rdx + rax]
    rsi = t16;

    // 0x180a39fc5: lea rdi, [r8 + rbx]
    rdi = t17;

    // 0x180a39fc9: mov rbx, r8
    rbx = v4373;

    // 0x180a39fcc: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3073;

    // 0x180a39fe4: mov rdi, rax
    rdi = v4258;

    // 0x180a39fe7: sub rdi, rsi
    rdi = t18;

    // 0x180a39ff4: add r8, rdi
    r8 = t19;

    // 0x180a39ffb: add rsi, r14
    rsi = t20;

    // 0x180a39ffe: add rsi, r8
    rsi = v4433;

    // 0x180a3a00b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x180a3a020: mov r9, r13
    r9 = v3694;

    // 0x180a3a023: mov r13, r11
    r13 = v4254;

    // 0x180a3a026: sub r13, r9
    r13 = t21;

    // 0x180a3a029: mov rdi, r13
    rdi = v4473;

    // 0x180a3a02c: sub rdi, rsi
    rdi = t22;

    // 0x180a3a039: add r8, rdi
    r8 = t23;

    // 0x180a3a040: add rsi, r9
    rsi = t24;

    // 0x180a3a043: add rsi, r8
    rsi = v4505;

    // 0x180a3a061: mov rdi, rax
    rdi = v4258;

    // 0x180a3a064: sub rdi, rsi
    rdi = t25;

    // 0x180a3a071: add r8, rdi
    r8 = t26;

    // 0x180a3a078: add rsi, r14
    rsi = t27;

    // 0x180a3a07b: add rsi, r8
    rsi = v4558;

    // 0x180a3a08b: mov rdi, r13
    rdi = v4473;

    // 0x180a3a08e: sub rdi, r11
    rdi = t28;

    // 0x180a3a09b: add r10, rdi
    r10 = t29;

    // 0x180a3a0a2: add r11, r9
    r11 = t30;

    // 0x180a3a0a5: add r11, r10
    r11 = v4607;

    // 0x180a3a0b5: mov rdi, r13
    rdi = v4473;

    // 0x180a3a0b8: sub rdi, r15
    rdi = t31;

    // 0x180a3a0c5: add r10, rdi
    r10 = t32;

    // 0x180a3a0cc: add r15, r9
    r15 = t33;

    // 0x180a3a0cf: mov r8, r9
    r8 = v4469;

    // 0x180a3a0d2: add r15, r10
    r15 = v4656;

    // 0x180a3a0e6: mov r10, rax
    r10 = v4258;

    // 0x180a3a0e9: sub r10, rdi
    r10 = t34;

    // 0x180a3a0f6: add r9, r10
    r9 = t35;

    // 0x180a3a0fd: add r9, r14
    r9 = v4290;

    // 0x180a3a100: add r9, rdi
    r9 = t36;

    // 0x180a3a114: mov r10, rax
    r10 = v4258;

    // 0x180a3a117: sub r10, r9
    r10 = t37;

    // 0x180a3a124: add r15, r10
    r15 = t38;

    // 0x180a3a12b: add r9, r14
    r9 = t39;

    // 0x180a3a12e: add r9, r15
    r9 = v4778;

    // 0x180a3a131: mov r15, r9
    r15 = v4786;

    // 0x180a3a134: add r13, rdx
    r13 = t40;

    // 0x180a3a144: sub rax, r9
    rax = t41;

    // 0x180a3a151: add rdx, rax
    rdx = t42;

    // 0x180a3a160: add r9, r14
    r9 = t43;

    // 0x180a3a16a: add r9, rdx
    r9 = v4850;

    // 0x180a3a18e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2882;

    // 0x180a3a192: imul rax, rdi
    rax = v4907;

    // 0x180a3a1b6: mov rcx, r9
    rcx = v4890;

    // 0x180a3a1c3: mov r9, qword ptr [rbp - 0x68]
    r9 = v3710;

    // 0x180a3a1cb: add rcx, rdx
    rcx = v4966;

    // 0x180a3a1d5: add rbx, r8
    rbx = t44;

    // 0x180a3a1f6: lea rdx, [rax + r14]
    rdx = t45;

    // 0x180a3a1fa: imul rdx, rdi
    rdx = v5037;

    // 0x180a3a204: mov r8, qword ptr [rbp - 0x78]
    r8 = v3017;

    // 0x180a3a208: mov edi, r8d
    rdi = t46;

    // 0x180a3a20b: and edi, r14d
    rdi = t47;

    // 0x180a3a20e: lea ebx, [r8 + 0x998]
    rbx = t48;

    // 0x180a3a215: and ebx, r14d
    rbx = t49;

    // 0x180a3a218: mov r10, r8
    r10 = v5045;

    // 0x180a3a21b: shr r10, 0x1f
    r10 = t50;

    // 0x180a3a21f: mov r13d, r10d
    r13 = t51;

    // 0x180a3a222: and r13d, r14d
    r13 = t52;

    // 0x180a3a227: adc r10d, 0
    r10 = t53;

    // 0x180a3a22b: mov edi, r10d
    rdi = t53;

    // 0x180a3a22e: shl r10, 0x1f
    r10 = t54;

    // 0x180a3a232: or rbx, r10
    rbx = t55;

    // 0x180a3a235: and edi, r14d
    rdi = t56;

    // 0x180a3a238: mov r10, r8
    r10 = v5045;

    // 0x180a3a23b: shr r10, 0x3e
    r10 = t57;

    // 0x180a3a242: adc r10b, 0
    r10 = t58;

    // 0x180a3a246: movzx edi, r10b
    rdi = t59;

    // 0x180a3a24a: shl rdi, 0x3e
    rdi = t60;

    // 0x180a3a258: and rbx, r8
    rbx = t61;

    // 0x180a3a25b: or rbx, rdi
    rbx = t62;

    // 0x180a3a265: add rax, rbx
    rax = t63;

    // 0x180a3a268: sub rax, rdx
    rax = t64;

    // 0x180a3a26b: add rdx, rcx
    rdx = t65;

    // 0x180a3a278: add rcx, rdx
    rcx = t66;

    // 0x180a3a27f: add rcx, rax
    rcx = v5219;

    // 0x180a3a293: mov r14, qword ptr [rbp - 0x28]
    r14 = v3199;

    // 0x180a3a297: mov rdx, r14
    rdx = v5252;

    // 0x180a3a29a: xor rdx, rax
    rdx = v5250;

    // 0x180a3a2a1: mov rcx, rdx
    rcx = v5263;

    // 0x180a3a2a8: mov rdi, rdx
    rdi = v5263;

    // 0x180a3a2b5: mov r8, rdi
    r8 = v5292;

    // 0x180a3a2c2: mov r10, r14
    r10 = v5252;

    // 0x180a3a2c5: xor r10, rdi
    r10 = v5301;

    // 0x180a3a2cc: mov rcx, r10
    rcx = v5312;

    // 0x180a3a2d3: mov rdx, r10
    rdx = v5312;

    // 0x180a3a2da: shr rdx, cl
    rdx = v5327;

    // 0x180a3a2f2: mov rdi, r14
    rdi = v5252;

    // 0x180a3a2f5: xor rdi, rax
    rdi = v5356;

    // 0x180a3a2fc: mov rcx, rdi
    rcx = v5367;

    // 0x180a3a303: mov r13, rdi
    r13 = v5367;

    // 0x180a3a32e: mov rdi, r14
    rdi = v5252;

    // 0x180a3a331: xor rdi, rax
    rdi = v5423;

    // 0x180a3a338: mov rcx, rdi
    rcx = v5434;

    // 0x180a3a33f: mov r13, rdi
    r13 = v5434;

    // 0x180a3a360: mov rax, r8
    rax = v5341;

    // 0x180a3a38d: mov rax, r14
    rax = v5252;

    // 0x180a3a390: xor rax, r10
    rax = v5536;

    // 0x180a3a397: mov rcx, rax
    rcx = v5547;

    // 0x180a3a39e: mov r13, rax
    r13 = v5547;

    // 0x180a3a3d2: mov rsi, rcx
    rsi = v5632;

    // 0x180a3a3df: mov r9, qword ptr [rbp - 0x70]
    r9 = v3060;

    // 0x180a3a3e3: mov rdx, r9
    rdx = v5638;

    // 0x180a3a3e6: xor rdx, rax
    rdx = t67;

    // 0x180a3a3e9: imul rdx, rax
    rdx = t68;

    // 0x180a3a3ed: mov rcx, rdx
    rcx = v5649;

    // 0x180a3a3f0: shr rcx, 0x3c
    rcx = t69;

    // 0x180a3a3f4: mov r10, rdx
    r10 = v5649;

    // 0x180a3a3f7: shr r10, 0x20
    r10 = t70;

    // 0x180a3a3fb: shr r10, cl
    r10 = t71;

    // 0x180a3a400: mov rdi, rsi
    rdi = v5678;

    // 0x180a3a407: xor r10, rdx
    r10 = t72;

    // 0x180a3a40a: imul r10, rax
    r10 = t73;

    // 0x180a3a418: mov rsi, r9
    rsi = v5638;

    // 0x180a3a41b: mov r13, r9
    r13 = v5638;

    // 0x180a3a41e: xor rsi, rax
    rsi = t74;

    // 0x180a3a421: imul rsi, rax
    rsi = t75;

    // 0x180a3a425: mov rcx, rsi
    rcx = v5722;

    // 0x180a3a428: shr rcx, 0x3c
    rcx = t76;

    // 0x180a3a42c: mov rdx, rsi
    rdx = v5722;

    // 0x180a3a42f: shr rdx, 0x20
    rdx = t77;

    // 0x180a3a433: shr rdx, cl
    rdx = t78;

    // 0x180a3a436: xor rdx, rsi
    rdx = t79;

    // 0x180a3a439: imul rdx, rax
    rdx = t80;

    // 0x180a3a441: mov r9, qword ptr [rbp - 0x48]
    r9 = v2882;

    // 0x180a3a455: sub rsi, r8
    rsi = v5777;

    // 0x180a3a45f: imul rsi, rax
    rsi = v5779;

    // 0x180a3a463: xor r10, rdx
    r10 = t81;

    // 0x180a3a473: sete bl
    rbx = t82;

    // 0x180a3a483: mov rdi, r13
    rdi = v5713;

    // 0x180a3a486: mov r14, r13
    r14 = v5713;

    // 0x180a3a489: xor rdi, rax
    rdi = t83;

    // 0x180a3a48c: imul rdi, rax
    rdi = t84;

    // 0x180a3a490: mov rcx, rdi
    rcx = v5840;

    // 0x180a3a493: shr rcx, 0x3c
    rcx = t85;

    // 0x180a3a497: mov r10, rdi
    r10 = v5840;

    // 0x180a3a49a: shr r10, 0x20
    r10 = t86;

    // 0x180a3a49e: shr r10, cl
    r10 = t87;

    // 0x180a3a4a1: xor r10, rdi
    r10 = t88;

    // 0x180a3a4a4: imul r10, rax
    r10 = t89;

    // 0x180a3a4a8: xor r10, rdx
    r10 = t90;

    // 0x180a3a4ba: sete cl
    rcx = t91;

    // 0x180a3a4bd: mov r13, rcx
    r13 = v5904;

    // 0x180a3a4d1: mov rdi, r14
    rdi = v5831;

    // 0x180a3a4d4: xor rdi, rax
    rdi = t92;

    // 0x180a3a4d7: imul rdi, rax
    rdi = t93;

    // 0x180a3a4db: mov rcx, rdi
    rcx = v5930;

    // 0x180a3a4de: shr rcx, 0x3c
    rcx = t94;

    // 0x180a3a4e2: mov r10, rdi
    r10 = v5930;

    // 0x180a3a4e5: shr r10, 0x20
    r10 = t95;

    // 0x180a3a4e9: shr r10, cl
    r10 = t96;

    // 0x180a3a4fb: xor r10, rdi
    r10 = t97;

    // 0x180a3a4fe: imul r10, rax
    r10 = t98;

    // 0x180a3a502: mov edi, ebx
    rdi = t99;

    // 0x180a3a504: and dil, r13b
    rdi = t100;

    // 0x180a3a507: and dil, r9b
    rdi = t101;

    // 0x180a3a50a: xor r10, rdx
    r10 = t102;

    // 0x180a3a51c: sete cl
    rcx = t103;

    // 0x180a3a51f: mov ebx, ecx
    rbx = t104;

    // 0x180a3a531: mov r10, r14
    r10 = v5831;

    // 0x180a3a534: xor r10, rax
    r10 = t105;

    // 0x180a3a537: imul r10, rax
    r10 = t106;

    // 0x180a3a53b: mov rcx, r10
    rcx = v6038;

    // 0x180a3a53e: shr rcx, 0x3c
    rcx = t107;

    // 0x180a3a542: mov r9, r10
    r9 = v6038;

    // 0x180a3a545: shr r9, 0x20
    r9 = t108;

    // 0x180a3a549: shr r9, cl
    r9 = t109;

    // 0x180a3a556: mov r11, qword ptr [rbp - 0x10]
    r11 = v4666;

    // 0x180a3a560: xor r9, r10
    r9 = t110;

    // 0x180a3a563: imul r9, rax
    r9 = t111;

    // 0x180a3a567: xor r9, rdx
    r9 = t112;

    // 0x180a3a571: add rsi, r8
    rsi = v5800;

    // 0x180a3a574: mov rax, r9
    rax = v6084;

    // 0x180a3a577: sub rax, rsi
    rax = t113;

    // 0x180a3a584: add rdx, rax
    rdx = t114;

    // 0x180a3a587: movzx eax, dil
    rax = t115;

    // 0x180a3a58b: and eax, ebx
    rax = t116;

    // 0x180a3a591: imul rdx, rax
    rdx = t117;

    // 0x180a3a5a2: sub rdi, rdx
    rdi = t118;

    // 0x180a3a5af: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3004;

    // 0x180a3a5b6: mov rax, r13
    rax = v6177;

    // 0x180a3a5b9: xor rax, r10
    rax = t119;

    // 0x180a3a5bc: imul rax, r10
    rax = t120;

    // 0x180a3a5c0: mov rcx, rax
    rcx = v6188;

    // 0x180a3a5c3: shr rcx, 0x3c
    rcx = t121;

    // 0x180a3a5c7: mov r8, rax
    r8 = v6188;

    // 0x180a3a5ca: shr r8, 0x20
    r8 = t122;

    // 0x180a3a5ce: shr r8, cl
    r8 = t123;

    // 0x180a3a5d1: xor r8, rax
    r8 = t124;

    // 0x180a3a5de: mov rbx, r13
    rbx = v6177;

    // 0x180a3a5e1: xor rbx, r11
    rbx = t125;

    // 0x180a3a5e4: imul rbx, r11
    rbx = t126;

    // 0x180a3a5e8: mov rcx, rbx
    rcx = v6235;

    // 0x180a3a5eb: shr rcx, 0x3c
    rcx = t127;

    // 0x180a3a5ef: mov rax, rbx
    rax = v6235;

    // 0x180a3a5f2: shr rax, 0x20
    rax = t128;

    // 0x180a3a5f6: shr rax, cl
    rax = t129;

    // 0x180a3a5f9: imul r8, r10
    r8 = t130;

    // 0x180a3a5fd: xor rax, rbx
    rax = t131;

    // 0x180a3a600: imul rax, r11
    rax = t132;

    // 0x180a3a604: mov r14, qword ptr [rbp - 0x68]
    r14 = v3710;

    // 0x180a3a619: xor r8, rax
    r8 = t133;

    // 0x180a3a637: mov r10, r13
    r10 = v6177;

    // 0x180a3a63a: xor r10, r8
    r10 = t134;

    // 0x180a3a63d: imul r10, r8
    r10 = t135;

    // 0x180a3a641: mov rcx, r10
    rcx = v6339;

    // 0x180a3a644: shr rcx, 0x3c
    rcx = t136;

    // 0x180a3a648: mov r11, r10
    r11 = v6339;

    // 0x180a3a64b: shr r11, 0x20
    r11 = t137;

    // 0x180a3a64f: shr r11, cl
    r11 = t138;

    // 0x180a3a65c: mov r9, qword ptr [rbp - 0x20]
    r9 = v4726;

    // 0x180a3a665: xor r11, r10
    r11 = t139;

    // 0x180a3a668: imul r11, r8
    r11 = t140;

    // 0x180a3a66c: xor r11, rax
    r11 = t141;

    // 0x180a3a67c: sete bl
    rbx = t142;

    // 0x180a3a68c: mov r10, r13
    r10 = v6177;

    // 0x180a3a68f: xor r10, r8
    r10 = t143;

    // 0x180a3a692: imul r10, r8
    r10 = t144;

    // 0x180a3a696: mov rcx, r10
    rcx = v6436;

    // 0x180a3a699: shr rcx, 0x3c
    rcx = t145;

    // 0x180a3a69d: mov r11, r10
    r11 = v6436;

    // 0x180a3a6a0: shr r11, 0x20
    r11 = t146;

    // 0x180a3a6a4: shr r11, cl
    r11 = t147;

    // 0x180a3a6b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4831;

    // 0x180a3a6bb: mov r9, qword ptr [rbp - 0x50]
    r9 = v4999;

    // 0x180a3a6bf: movdqu xmm1, xmmword ptr [rcx + r9]
    zmm1 = t148;

    // 0x180a3a6c5: xor r11, r10
    r11 = t149;

    // 0x180a3a6c8: imul r11, r8
    r11 = t150;

    // 0x180a3a6cc: xor r11, rax
    r11 = t151;

    // 0x180a3a6dc: sete r11b
    r11 = t152;

    // 0x180a3a6ee: mov r9, r13
    r9 = v6177;

    // 0x180a3a6f1: xor r9, r8
    r9 = t153;

    // 0x180a3a6f4: imul r9, r8
    r9 = t154;

    // 0x180a3a6f8: mov rcx, r9
    rcx = v6538;

    // 0x180a3a6fb: shr rcx, 0x3c
    rcx = t155;

    // 0x180a3a6ff: mov r10, r9
    r10 = v6538;

    // 0x180a3a702: shr r10, 0x20
    r10 = t156;

    // 0x180a3a706: shr r10, cl
    r10 = t157;

    // 0x180a3a713: mov r15, qword ptr [rbp - 0x30]
    r15 = v4869;

    // 0x180a3a71d: xor r10, r9
    r10 = t158;

    // 0x180a3a720: imul r10, r8
    r10 = t159;

    // 0x180a3a724: xor r10, rax
    r10 = t160;

    // 0x180a3a727: sub r10, rsi
    r10 = t161;

    // 0x180a3a72a: sub r10, rdx
    r10 = t162;

    // 0x180a3a72d: sub r10, rdi
    r10 = v6616;

    // 0x180a3a73a: add rax, r10
    rax = t163;

    // 0x180a3a744: add rsi, rdx
    rsi = t164;

    // 0x180a3a747: add rsi, rdi
    rsi = v6650;

    // 0x180a3a754: add rdx, rsi
    rdx = t165;

    // 0x180a3a757: and bl, byte ptr [rbp - 1]
    rbx = t166;

    // 0x180a3a75a: and bl, r11b
    rbx = t167;

    // 0x180a3a75d: movzx ecx, bl
    rcx = t168;

    // 0x180a3a76b: add rdx, rax
    rdx = v6668;

    // 0x180a3a772: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x180a3a776: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3199;

    // 0x180a3a77a: sub rax, rdi
    rax = v6735;

    // 0x180a3a77d: mov rdx, rcx
    rdx = v6694;

    // 0x180a3a780: or rdx, qword ptr [rbp - 0x10]
    rdx = v6290;

    // 0x180a3a788: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6135;

    // 0x180a3a78c: or rdx, rbx
    rdx = v6767;

    // 0x180a3a78f: mov r10, rdx
    r10 = v6769;

    // 0x180a3a792: mov r8, rdx
    r8 = v6769;

    // 0x180a3a799: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5787;

    // 0x180a3a79d: or r10, rsi
    r10 = t169;

    // 0x180a3a7a0: imul r10, rax
    r10 = t170;

    // 0x180a3a7a4: add r10, rdi
    r10 = v6800;

    // 0x180a3a7d5: imul rdx, rsi
    rdx = v6851;

    // 0x180a3a7d9: mov rdi, rsi
    rdi = v6791;

    // 0x180a3a7dc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2818;

    // 0x180a3a7e3: sub rcx, rax
    rcx = t171;

    // 0x180a3a7e6: sub rcx, rdx
    rcx = t172;

    // 0x180a3a7f3: add rsi, rcx
    rsi = t173;

    // 0x180a3a806: imul rsi, r8
    rsi = t174;

    // 0x180a3a80a: add r11, rsi
    r11 = t175;

    // 0x180a3a827: xor r8, qword ptr [rbp - 0x70]
    r8 = t176;

    // 0x180a3a82b: mov rdx, r13
    rdx = v6177;

    // 0x180a3a82e: mov r9, r13
    r9 = v6177;

    // 0x180a3a831: sub r9, r8
    r9 = t177;

    // 0x180a3a834: mov rax, qword ptr [rbp - 0x80]
    rax = v5678;

    // 0x180a3a83c: add r8, rax
    r8 = v6942;

    // 0x180a3a83f: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2944;

    // 0x180a3a846: sub r15, r8
    r15 = t178;

    // 0x180a3a849: imul r15, rdi
    r15 = v6977;

    // 0x180a3a84d: add rax, r15
    rax = v6985;

    // 0x180a3a850: sub r9, rax
    r9 = t179;

    // 0x180a3a853: mov rax, r9
    rax = v6997;

    // 0x180a3a856: imul rax, rbx
    rax = t180;

    // 0x180a3a863: and r13d, esi
    r13 = t181;

    // 0x180a3a866: mov eax, edx
    rax = t182;

    // 0x180a3a868: and eax, 0x1aaadf6d
    rax = t183;

    // 0x180a3a86d: add eax, eax
    rax = t184;

    // 0x180a3a86f: lea edi, [rdx + 0x5aaadf6d]
    rdi = t185;

    // 0x180a3a875: and edi, esi
    rdi = t186;

    // 0x180a3a877: neg eax
    rax = t187;

    // 0x180a3a879: add eax, edx
    rax = t188;

    // 0x180a3a87b: add eax, 0x5aaadf6d
    rax = t189;

    // 0x180a3a880: and eax, esi
    rax = t190;

    // 0x180a3a882: mov rcx, rdx
    rcx = v6949;

    // 0x180a3a885: shr rcx, 0x1f
    rcx = t191;

    // 0x180a3a889: mov ebx, ecx
    rbx = t192;

    // 0x180a3a88b: and ebx, esi
    rbx = t193;

    // 0x180a3a893: mov rsi, rdx
    rsi = v6949;

    // 0x180a3a896: mov r14, rdx
    r14 = v6949;

    // 0x180a3a899: shr rsi, 0x1e
    rsi = t194;

    // 0x180a3a89d: and esi, 0x1d27cb7
    rsi = t195;

    // 0x180a3a8a7: seta dl
    rdx = t196;

    // 0x180a3a8ad: adc ecx, 0xe93e5b
    rcx = t197;

    // 0x180a3a8b3: mov edi, ecx
    rdi = t197;

    // 0x180a3a8b5: sub edi, esi
    rdi = t198;

    // 0x180a3a8b7: sub edi, edx
    rdi = t199;

    // 0x180a3a8b9: mov r13d, edi
    r13 = t199;

    // 0x180a3a8bc: shl rdi, 0x1f
    rdi = t200;

    // 0x180a3a8c0: or rax, rdi
    rax = t201;

    // 0x180a3a8c3: and r13d, r12d
    r13 = t202;

    // 0x180a3a8c6: and ecx, r12d
    rcx = t203;

    // 0x180a3a8c9: mov rdi, r14
    rdi = v7122;

    // 0x180a3a8cc: shr rdi, 0x3e
    rdi = t204;

    // 0x180a3a8d2: adc dil, 0
    rdi = t205;

    // 0x180a3a8e0: mov r12, qword ptr [rbp - 0x108]
    r12 = v4980;

    // 0x180a3a8e7: mov r14, qword ptr [rbp - 0x100]
    r14 = v5231;

    // 0x180a3a8f5: mov r14, qword ptr [rbp - 0x148]
    r14 = v2831;

    // 0x180a3a8fc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6716;

    // 0x180a3a90b: seta cl
    rcx = t206;

    // 0x180a3a90e: add esi, edx
    rsi = t207;

    // 0x180a3a910: sete bl
    rbx = t208;

    // 0x180a3a913: and dl, bl
    rdx = t209;

    // 0x180a3a915: or dl, cl
    rdx = t210;

    // 0x180a3a917: sub dil, dl
    rdi = t211;

    // 0x180a3a924: and rax, rcx
    rax = t212;

    // 0x180a3a927: movzx ecx, dil
    rcx = t213;

    // 0x180a3a92b: shl rcx, 0x3e
    rcx = t214;

    // 0x180a3a92f: sub rax, r8
    rax = t215;

    // 0x180a3a932: add rax, rcx
    rax = t216;

    // 0x180a3a935: sub rax, r15
    rax = t217;

    // 0x180a3a938: add r15, r8
    r15 = t218;

    // 0x180a3a93b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7007;

    // 0x180a3a93f: sub rax, rcx
    rax = t219;

    // 0x180a3a942: sub r9, rcx
    r9 = t220;

    // 0x180a3a945: add r15, rcx
    r15 = t221;

    // 0x180a3a948: mov r10, qword ptr [rbp - 0x10]
    r10 = v6290;

    // 0x180a3a950: sub r9, rax
    r9 = v7409;

    // 0x180a3a953: add r15, rax
    r15 = v7417;

    // 0x180a3a956: mov r12, qword ptr [rbp - 0x20]
    r12 = v6694;

    // 0x180a3a95e: add r15, r9
    r15 = v7439;

    // 0x180a3a96f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2833;

    // 0x180a3a976: mov rax, qword ptr [rbp - 0x78]
    rax = v3017;

    // 0x180a3a97a: sub rax, rcx
    rax = t222;

    // 0x180a3a987: add rax, rsi
    rax = t223;

    // 0x180a3a98a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5678;

    // 0x180a3a99f: add rcx, rdi
    rcx = v7476;

    // 0x180a3a9a2: mov r8, rbx
    r8 = v7511;

    // 0x180a3a9b5: mov r15, qword ptr [rbp - 0x40]
    r15 = v5787;

    // 0x180a3a9b9: imul rdx, r15
    rdx = v7538;

    // 0x180a3a9bd: add rdi, rdx
    rdi = v7548;

    // 0x180a3a9c0: sub rax, rdi
    rax = t224;

    // 0x180a3a9c3: mov rdi, rax
    rdi = v7560;

    // 0x180a3a9c6: mov r11, qword ptr [rbp - 0x38]
    r11 = v6135;

    // 0x180a3a9ca: imul rdi, r11
    rdi = t225;

    // 0x180a3a9ce: mov r9, qword ptr [rbp - 0x110]
    r9 = v5175;

    // 0x180a3a9d5: sub r9, rcx
    r9 = t226;

    // 0x180a3a9d8: sub r9, rdx
    r9 = t227;

    // 0x180a3a9db: sub r9, rdi
    r9 = t228;

    // 0x180a3a9de: add r9, rsi
    r9 = t229;

    // 0x180a3a9e4: sub rax, rdi
    rax = t230;

    // 0x180a3a9e7: add rdx, rdi
    rdx = t231;

    // 0x180a3a9ee: mov rdi, r10
    rdi = v7425;

    // 0x180a3a9f1: sub rax, r9
    rax = v7618;

    // 0x180a3a9f4: add rdx, r9
    rdx = v7626;

    // 0x180a3aa01: add rcx, rdx
    rcx = t232;

    // 0x180a3aa08: add rcx, rax
    rcx = v7658;

    // 0x180a3aa12: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2897;

    // 0x180a3aa19: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3953;

    // 0x180a3aa20: sub rsi, rcx
    rsi = t233;

    // 0x180a3aa23: mov rax, qword ptr [rbp - 0xc0]
    rax = v3034;

    // 0x180a3aa2a: sub rax, rcx
    rax = t234;

    // 0x180a3aa37: add rsi, rcx
    rsi = t235;

    // 0x180a3aa3a: or r11, r15
    r11 = t236;

    // 0x180a3aa3d: mov rdx, r11
    rdx = v7721;

    // 0x180a3aa40: imul rdx, rsi
    rdx = t237;

    // 0x180a3aa44: sub rax, rdx
    rax = t238;

    // 0x180a3aa47: add rax, rcx
    rax = t239;

    // 0x180a3aa4a: sub rsi, rdx
    rsi = t240;

    // 0x180a3aa4d: add rdx, qword ptr [rbp - 0x140]
    rdx = t241;

    // 0x180a3aa58: sub rsi, rax
    rsi = v7750;

    // 0x180a3aa5b: add rdx, rax
    rdx = v7758;

    // 0x180a3aa62: add rdx, rsi
    rdx = v7778;

    // 0x180a3aa6c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4290;

    // 0x180a3aa73: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3831;

    // 0x180a3aa7a: sub rcx, r8
    rcx = t242;

    // 0x180a3aa7d: mov rax, rcx
    rax = v7813;

    // 0x180a3aa80: mov r13, rcx
    r13 = v7813;

    // 0x180a3aa83: imul rax, r11
    rax = t243;

    // 0x180a3aa91: mov r10, qword ptr [rbp - 0x60]
    r10 = v2833;

    // 0x180a3aa9f: sub rcx, r8
    rcx = t244;

    // 0x180a3aaa2: sub rcx, rax
    rcx = t245;

    // 0x180a3aaaf: add rdx, rcx
    rdx = t246;

    // 0x180a3aab2: sub r13, rax
    r13 = t247;

    // 0x180a3aab5: add rax, r8
    rax = t248;

    // 0x180a3aabc: add rax, rdx
    rax = v7882;

    // 0x180a3aabf: sub r13, rdx
    r13 = v7874;

    // 0x180a3aac6: add r13, rax
    r13 = v7894;

    // 0x180a3aad3: mov r15, qword ptr [rbp - 0x70]
    r15 = v3060;

    // 0x180a3aad7: and rcx, r15
    rcx = t249;

    // 0x180a3aada: add rcx, rcx
    rcx = t250;

    // 0x180a3aae7: add rax, r15
    rax = t251;

    // 0x180a3aaea: mov rdx, rax
    rdx = v7943;

    // 0x180a3aaed: sub rax, rcx
    rax = t252;

    // 0x180a3ab07: mov rdi, r15
    rdi = v7924;

    // 0x180a3ab0a: and rdi, rsi
    rdi = t253;

    // 0x180a3ab0d: and rdx, rsi
    rdx = t254;

    // 0x180a3ab10: mov r8, r15
    r8 = v7924;

    // 0x180a3ab13: shr r8, 0x23
    r8 = t255;

    // 0x180a3ab17: mov r9, r15
    r9 = v7924;

    // 0x180a3ab1a: shr r9, 0x22
    r9 = t256;

    // 0x180a3ab1e: and r9d, 0x1de27d11
    r9 = t257;

    // 0x180a3ab28: adc r8d, 0
    r8 = t258;

    // 0x180a3ab2c: and rax, rsi
    rax = t259;

    // 0x180a3ab32: sbb r8d, r9d
    r8 = t260;

    // 0x180a3ab3c: add r8d, 0xef13e88
    r8 = t261;

    // 0x180a3ab43: shl r8, 0x23
    r8 = t262;

    // 0x180a3ab54: add rax, rdx
    rax = t263;

    // 0x180a3ab57: add rax, r8
    rax = t264;

    // 0x180a3ab5a: add rdx, qword ptr [rbp - 0xc0]
    rdx = t265;

    // 0x180a3ab61: imul rax, qword ptr [rbp - 0x40]
    rax = v8100;

    // 0x180a3ab66: sub rdx, rax
    rdx = t266;

    // 0x180a3ab69: imul rdx, qword ptr [rbp - 0x50]
    rdx = t267;

    // 0x180a3ab6e: add rax, rcx
    rax = t268;

    // 0x180a3ab7b: add rcx, rax
    rcx = t269;

    // 0x180a3ab7e: add rcx, rdx
    rcx = t270;

    // 0x180a3ab88: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3047;

    // 0x180a3ab8f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3017;

    // 0x180a3ab93: sub rdx, rsi
    rdx = t271;

    // 0x180a3aba5: mov r8, qword ptr [rbp - 0x98]
    r8 = v3244;

    // 0x180a3abac: or r8, rcx
    r8 = v8201;

    // 0x180a3abaf: mov rdi, r12
    rdi = v7447;

    // 0x180a3abb2: or r8, r12
    r8 = v8203;

    // 0x180a3abb5: mov rax, rdx
    rax = v8173;

    // 0x180a3abb8: imul rax, r8
    rax = v8219;

    // 0x180a3abc3: add rax, rsi
    rax = t272;

    // 0x180a3abc6: mov r12, r14
    r12 = v7275;

    // 0x180a3abd0: mov rax, qword ptr [rbp - 0xc8]
    rax = v2944;

    // 0x180a3abd7: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3214;

    // 0x180a3abde: sub rax, rsi
    rax = v8257;

    // 0x180a3abe1: mov rdx, r11
    rdx = v7721;

    // 0x180a3abe4: imul rdx, rax
    rdx = t273;

    // 0x180a3abe8: add rsi, rdx
    rsi = v8271;

    // 0x180a3abeb: sub rax, rdx
    rax = t274;

    // 0x180a3abee: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3831;

    // 0x180a3abf5: sub rdx, rsi
    rdx = t275;

    // 0x180a3abfd: add rsi, rdx
    rsi = v8275;

    // 0x180a3ac00: sub rax, rdx
    rax = v8283;

    // 0x180a3ac07: add rax, rsi
    rax = v8305;

    // 0x180a3ac11: mov rax, qword ptr [rbp - 0xa8]
    rax = v3004;

    // 0x180a3ac18: sub r15, rax
    r15 = t276;

    // 0x180a3ac1b: imul r15, r8
    r15 = v8346;

    // 0x180a3ac1f: add r15, rax
    r15 = t277;

    // 0x180a3ac22: mov rax, qword ptr [rbp - 0xd0]
    rax = v3073;

    // 0x180a3ac29: sub rax, rbx
    rax = t278;

    // 0x180a3ac36: add rdx, rax
    rdx = t279;

    // 0x180a3ac39: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2852;

    // 0x180a3ac40: or rcx, r9
    rcx = v8386;

    // 0x180a3ac43: or rcx, qword ptr [rbp - 0x38]
    rcx = v6135;

    // 0x180a3ac47: or rcx, qword ptr [rbp - 0x18]
    rcx = v8395;

    // 0x180a3ac4b: imul rcx, rdx
    rcx = t280;

    // 0x180a3ac5c: add rdi, rcx
    rdi = v8409;

    // 0x180a3ac69: mov r8, qword ptr [rbp - 0x170]
    r8 = v3099;

    // 0x180a3ac70: sub r8, r10
    r8 = v8435;

    // 0x180a3ac78: mov r14, qword ptr [rbp - 0x178]
    r14 = v3086;

    // 0x180a3ac7f: sbb r14, rbx
    r14 = v8447;

    // 0x180a3ac82: mov al, byte ptr [rbp - 0x58]
    rax = t281;

    // 0x180a3ac85: and al, byte ptr [rbp - 2]
    rax = t282;

    // 0x180a3ac88: and al, byte ptr [rbp - 1]
    rax = t283;

    // 0x180a3ac8b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3710;

    // 0x180a3ac8f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2833;

    // 0x180a3ac95: movzx esi, al
    rsi = t284;

    // 0x180a3ac9a: mov eax, dword ptr [rbp - 0x9c]
    rax = t285;

    // 0x180a3aca0: and al, byte ptr [rbp - 3]
    rax = t286;

    // 0x180a3aca3: and al, byte ptr [rbp - 0x48]
    rax = t287;

    // 0x180a3aca6: movzx ecx, al
    rcx = t288;

    // 0x180a3aca9: mov rax, qword ptr [rbp - 0x118]
    rax = v5904;

    // 0x180a3acb0: and eax, ecx
    rax = t289;

    // 0x180a3acbc: or rcx, rdx
    rcx = v8477;

    // 0x180a3acbf: or rcx, rsi
    rcx = v8488;

    // 0x180a3acc2: or rcx, rax
    rcx = v8519;

    // 0x180a3acc5: mov rax, r8
    rax = v8437;

    // 0x180a3acd3: mov rsi, r14
    rsi = v8449;

    // 0x180a3acda: add rsi, rdx
    rsi = v8566;

    // 0x180a3acdd: add rax, r10
    rax = v8433;

    // 0x180a3acfb: mov rax, qword ptr [rbp - 0xe0]
    rax = v3112;

    // 0x180a3ad10: mov rdx, rax
    rdx = v8654;

    // 0x180a3ad20: imul rax, qword ptr [rbp - 0x98]
    rax = v8666;

    // 0x180a3ad37: mov eax, dword ptr [rbp - 0xf8]
    rax = t290;

    // 0x180a3ad3d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3125;

    // 0x180a3ad44: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3164;

    // 0x180a3ad4b: sub rsi, rdx
    rsi = v8700;

    // 0x180a3ad4e: imul r11, rsi
    r11 = t291;

    // 0x180a3ad52: sub rax, rdx
    rax = v8698;

    // 0x180a3ad55: add rdx, r11
    rdx = v8712;

    // 0x180a3ad58: sub rax, r11
    rax = t292;

    // 0x180a3ad5b: sub rsi, r11
    rsi = t293;

    // 0x180a3ad5e: mov r9, qword ptr [rbp - 0x10]
    r9 = v6290;

    // 0x180a3ad66: add rdx, rax
    rdx = v8724;

    // 0x180a3ad69: sub rsi, rax
    rsi = v8740;

    // 0x180a3ad6c: mov r10, qword ptr [rbp - 0x20]
    r10 = v6694;

    // 0x180a3ad74: add rsi, rdx
    rsi = v8754;

    // 0x180a3ad77: mov rdx, rsi
    rdx = v8776;

    // 0x180a3ad7a: pshufd xmm0, xmm1, 0xee
    zmm0 = t294;

    // 0x180a3ad7f: movq rsi, xmm1
    rsi = t295;

    // 0x180a3ad84: mov rax, qword ptr [rbp - 0x188]
    rax = v3151;

    // 0x180a3ad8b: sub rax, rsi
    rax = t296;

    // 0x180a3ad8e: movq rdi, xmm0
    rdi = t297;

    // 0x180a3ad93: mov r8, qword ptr [rbp - 0x190]
    r8 = v3138;

    // 0x180a3ad9a: sbb r8, rdi
    r8 = t298;

    // 0x180a3ada5: mul rcx
    rax = t299;
    rdx = t300;

    // 0x180a3ada8: imul r8, rcx
    r8 = t301;

    // 0x180a3adac: or r8, rdx
    r8 = t302;

    // 0x180a3adaf: add rax, rsi
    rax = t303;

    // 0x180a3adb2: adc r8, rdi
    r8 = t304;

    // 0x180a3adc5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5492;

    // 0x180a3adcc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6084;

    // 0x180a3add3: sub rdx, rcx
    rdx = t305;

    // 0x180a3ade0: add rax, rdx
    rax = t306;

    // 0x180a3adea: mov rdx, rcx
    rdx = v8900;

    // 0x180a3adfa: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6135;

    // 0x180a3adfe: imul rax, rdi
    rax = t307;

    // 0x180a3ae02: add rcx, rax
    rcx = t308;

    // 0x180a3ae17: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5678;

    // 0x180a3ae37: add rdx, rcx
    rdx = v8959;

    // 0x180a3ae3a: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8961;

    // 0x180a3ae4f: imul rsi, rdi
    rsi = t309;

    // 0x180a3ae53: sub rcx, rsi
    rcx = t310;

    // 0x180a3ae60: add rdi, rcx
    rdi = t311;

    // 0x180a3ae67: sub rcx, rdi
    rcx = v8995;

    // 0x180a3ae6e: add rax, qword ptr [rbp - 0xd8]
    rax = v2991;

    // 0x180a3ae78: add rax, rsi
    rax = t312;

    // 0x180a3ae7b: add rax, rdi
    rax = v9045;

    // 0x180a3ae7e: add rax, rcx
    rax = v9053;

    // 0x180a3ae8b: add rcx, rax
    rcx = t313;

    // 0x180a3ae8e: add rcx, qword ptr [rbp - 0x30]
    rcx = t314;

    // 0x180a3ae99: pop rbp
    rbp = v2057;

    // 0x1803defb8: mov rsp, r12
    rsp = v8244;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6804;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6915;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7453;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7670;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7790;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7914;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8150;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8236;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8325;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8358;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8423;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8678;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8784;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t315;

    // 0x18004ef91: mov rsi, rcx
    rsi = v9127;

    // 0x18004ef94: movabs r14, 0x94d049bb133111eb
    r14 = 0x94d049bb133111eb;

    // 0x18004ef9e: mov r15, r9
    r15 = v9141;

    // 0x18004efa1: imul r15, r14
    r15 = t316;

    // 0x18004efa5: mov r11, r15
    r11 = v9266;

    // 0x18004efa8: shr r11, 0x20
    r11 = t317;

    // 0x18004efac: mov rcx, r15
    rcx = v9266;

    // 0x18004efaf: shr rcx, 0x3c
    rcx = t318;

    // 0x18004efb3: mov r10, r11
    r10 = v9272;

    // 0x18004efb6: shr r10, cl
    r10 = t319;

    // 0x18004efb9: mov rbx, rdx
    rbx = v9129;

    // 0x18004efbc: mov rdi, qword ptr [rsp + 0x70]
    rdi = v7254;

    // 0x18004efc1: shl rbx, 0x32
    rbx = t320;

    // 0x18004efc5: or rbx, r8
    rbx = t321;

    // 0x18004efc8: mov rax, qword ptr [rsi]
    rax = t322;

    // 0x18004efcb: mov rdx, qword ptr [rsi + 0x10]
    rdx = t323;

    // 0x18004efcf: sub rdx, rax
    rdx = t324;

    // 0x18004efd7: xor r10, r15
    r10 = t325;

    // 0x18004efda: imul r10, r14
    r10 = t326;

    // 0x18004efde: xor r10, r9
    r10 = t327;

    // 0x18004efe1: shr r11, cl
    r11 = t328;

    // 0x18004efe4: xor r11, r15
    r11 = t329;

    // 0x18004efe7: imul r11, r14
    r11 = t330;

    // 0x18004efeb: xor r11, r9
    r11 = t331;

    // 0x18004eff8: imul rax, r11
    rax = t332;

    // 0x18004f006: xor r8, r9
    r8 = t333;

    // 0x18004f009: xor r8, rax
    r8 = t334;

    // 0x18004f016: imul rax, r10
    rax = t335;

    // 0x18004f021: sub r9, rax
    r9 = t336;

    // 0x18004f024: mov rcx, rsi
    rcx = v9260;

    // 0x18004f027: mov rdx, rbx
    rdx = v9308;

    // 0x18004f02a: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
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
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x18039a758: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a6f2d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a6f2e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a39a00: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a39a0f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x67;
    *(uint8_t*)0x7fff001fed46 = 0x29;
    *(uint8_t*)0x7fff001fed45 = 0xb;
    *(uint8_t*)0x7fff001fed44 = 0x5c;
    *(uint8_t*)0x7fff001fed43 = 0x5c;
    *(uint8_t*)0x7fff001fed42 = 0x40;
    *(uint8_t*)0x7fff001fed41 = 0xf6;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x180a39a1b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x180a39a24: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t428;
    *(uint8_t*)0x7fff001fed3e = t429;
    *(uint8_t*)0x7fff001fed3d = t430;
    *(uint8_t*)0x7fff001fed3c = t431;
    *(uint8_t*)0x7fff001fed3b = t432;
    *(uint8_t*)0x7fff001fed3a = t433;
    *(uint8_t*)0x7fff001fed39 = t434;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x180a39a42: cmp r12, rax
    *(bytes<0>*)<sym> = 0x56a3c1a46eed359;

    // 0x180a39a48: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2852;

    // 0x180a39a5b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x56a3c1a46eed35a;

    // 0x180a39a64: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2882;

    // 0x180a39abb: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2831;

    // 0x180a39ac6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2991;

    // 0x180a39ad1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t435;
    *(uint8_t*)0x7fff001fed8e = t436;
    *(uint8_t*)0x7fff001fed8d = t437;
    *(uint8_t*)0x7fff001fed8c = t438;
    *(uint8_t*)0x7fff001fed8b = t439;
    *(uint8_t*)0x7fff001fed8a = t440;
    *(uint8_t*)0x7fff001fed89 = t441;
    *(uint64_t*)0x7fff001fed88 = v3004;

    // 0x180a39adf: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t442;
    *(uint8_t*)0x7fff001fedbe = t443;
    *(uint8_t*)0x7fff001fedbd = t444;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint8_t*)0x7fff001fedbb = t446;
    *(uint8_t*)0x7fff001fedba = t447;
    *(uint8_t*)0x7fff001fedb9 = t448;
    *(uint64_t*)0x7fff001fedb8 = v3017;

    // 0x180a39af8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v3034;

    // 0x180a39b06: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t456;
    *(uint8_t*)0x7fff001fed86 = t457;
    *(uint8_t*)0x7fff001fed85 = t458;
    *(uint8_t*)0x7fff001fed84 = t459;
    *(uint8_t*)0x7fff001fed83 = t460;
    *(uint8_t*)0x7fff001fed82 = t461;
    *(uint8_t*)0x7fff001fed81 = t462;
    *(uint64_t*)0x7fff001fed80 = v3047;

    // 0x180a39b14: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v3060;

    // 0x180a39b1f: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t470;
    *(uint8_t*)0x7fff001fed66 = t471;
    *(uint8_t*)0x7fff001fed65 = t472;
    *(uint8_t*)0x7fff001fed64 = t473;
    *(uint8_t*)0x7fff001fed63 = t474;
    *(uint8_t*)0x7fff001fed62 = t475;
    *(uint8_t*)0x7fff001fed61 = t476;
    *(uint64_t*)0x7fff001fed60 = v3073;

    // 0x180a39b2d: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3086;

    // 0x180a39b3b: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3099;

    // 0x180a39b49: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3112;

    // 0x180a39b57: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t477;
    *(uint8_t*)0x7fff001feda6 = t478;
    *(uint8_t*)0x7fff001feda5 = t479;
    *(uint8_t*)0x7fff001feda4 = t480;
    *(uint8_t*)0x7fff001feda3 = t481;
    *(uint8_t*)0x7fff001feda2 = t482;
    *(uint8_t*)0x7fff001feda1 = t483;
    *(uint64_t*)0x7fff001feda0 = v3125;

    // 0x180a39b65: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3138;

    // 0x180a39b73: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3151;

    // 0x180a39b7e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v2944;

    // 0x180a39b85: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3164;

    // 0x180a39b8c: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t484;
    *(uint8_t*)0x7fff001fece6 = t485;
    *(uint8_t*)0x7fff001fece5 = t486;
    *(uint8_t*)0x7fff001fece4 = t487;
    *(uint8_t*)0x7fff001fece3 = t488;
    *(uint8_t*)0x7fff001fece2 = t489;
    *(uint8_t*)0x7fff001fece1 = t490;
    *(uint64_t*)0x7fff001fece0 = v2897;

    // 0x180a39b97: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x180a39ba9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3214;

    // 0x180a39bbc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb884990fcd7b06a5;

    // 0x180a39bc2: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3244;

    // 0x180a39bd6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb884990fcd7b06a6;

    // 0x180a39c04: mov qword ptr [rdx + r15], r10
    *(uint8_t*)0x7fff001fec97 = t484;
    *(uint8_t*)0x7fff001fec96 = t485;
    *(uint8_t*)0x7fff001fec95 = t486;
    *(uint8_t*)0x7fff001fec94 = t487;
    *(uint8_t*)0x7fff001fec93 = t488;
    *(uint8_t*)0x7fff001fec92 = t489;
    *(uint8_t*)0x7fff001fec91 = t490;
    *(uint64_t*)0x7fff001fec90 = v2897;

    // 0x180a39c29: mov qword ptr [rdx + r15], rbx
    *(uint8_t*)0x7fff001fec97 = t491;
    *(uint8_t*)0x7fff001fec96 = t492;
    *(uint8_t*)0x7fff001fec95 = t493;
    *(uint8_t*)0x7fff001fec94 = t494;
    *(uint8_t*)0x7fff001fec93 = t495;
    *(uint8_t*)0x7fff001fec92 = t496;
    *(uint8_t*)0x7fff001fec91 = t497;
    *(uint64_t*)0x7fff001fec90 = v3030;

    // 0x180a39c4e: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fec97 = t470;
    *(uint8_t*)0x7fff001fec96 = t471;
    *(uint8_t*)0x7fff001fec95 = t472;
    *(uint8_t*)0x7fff001fec94 = t473;
    *(uint8_t*)0x7fff001fec93 = t474;
    *(uint8_t*)0x7fff001fec92 = t475;
    *(uint8_t*)0x7fff001fec91 = t476;
    *(uint64_t*)0x7fff001fec90 = v3073;

    // 0x180a39c73: mov qword ptr [rdx + r15], r9
    *(uint64_t*)0x7fff001fec90 = v2944;

    // 0x180a39c98: mov qword ptr [rdx + r15], r13
    *(uint8_t*)0x7fff001fec97 = t463;
    *(uint8_t*)0x7fff001fec96 = t464;
    *(uint8_t*)0x7fff001fec95 = t465;
    *(uint8_t*)0x7fff001fec94 = t466;
    *(uint8_t*)0x7fff001fec93 = t467;
    *(uint8_t*)0x7fff001fec92 = t468;
    *(uint8_t*)0x7fff001fec91 = t469;
    *(uint64_t*)0x7fff001fec90 = v3060;

    // 0x180a39cc1: mov qword ptr [rdx + r15], rcx
    *(uint8_t*)0x7fff001fec97 = t498;
    *(uint8_t*)0x7fff001fec96 = t499;
    *(uint8_t*)0x7fff001fec95 = t500;
    *(uint8_t*)0x7fff001fec94 = t501;
    *(uint8_t*)0x7fff001fec93 = t502;
    *(uint8_t*)0x7fff001fec92 = t503;
    *(uint8_t*)0x7fff001fec91 = t504;
    *(uint64_t*)0x7fff001fec90 = v3527;

    // 0x180a39ced: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001fec97 = t505;
    *(uint8_t*)0x7fff001fec96 = t506;
    *(uint8_t*)0x7fff001fec95 = t507;
    *(uint8_t*)0x7fff001fec94 = t508;
    *(uint8_t*)0x7fff001fec93 = t509;
    *(uint8_t*)0x7fff001fec92 = t510;
    *(uint8_t*)0x7fff001fec91 = t511;
    *(uint64_t*)0x7fff001fec90 = v3571;

    // 0x180a39d70: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fec97 = t512;
    *(uint8_t*)0x7fff001fec96 = t513;
    *(uint8_t*)0x7fff001fec95 = t514;
    *(uint8_t*)0x7fff001fec94 = t515;
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint64_t*)0x7fff001fec90 = v3712;

    // 0x180a39e0a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x3d;
    *(uint8_t*)0x7fff001fecde = 0x45;
    *(uint8_t*)0x7fff001fecdd = 0xae;
    *(uint8_t*)0x7fff001fecdc = 0x7a;
    *(uint8_t*)0x7fff001fecdb = 0x7e;
    *(uint8_t*)0x7fff001fecda = 0x9d;
    *(uint8_t*)0x7fff001fecd9 = 0x62;
    *(uint64_t*)0x7fff001fecd8 = v3868;

    // 0x180a39e54: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t519;
    *(uint8_t*)0x7fff001fecfe = t520;
    *(uint8_t*)0x7fff001fecfd = t521;
    *(uint8_t*)0x7fff001fecfc = t522;
    *(uint8_t*)0x7fff001fecfb = t523;
    *(uint8_t*)0x7fff001fecfa = t524;
    *(uint8_t*)0x7fff001fecf9 = t525;
    *(uint64_t*)0x7fff001fecf8 = v3953;

    // 0x180a39e79: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t526;
    *(uint8_t*)0x7fff001fecf6 = t527;
    *(uint8_t*)0x7fff001fecf5 = t528;
    *(uint8_t*)0x7fff001fecf4 = t529;
    *(uint8_t*)0x7fff001fecf3 = t530;
    *(uint8_t*)0x7fff001fecf2 = t531;
    *(uint8_t*)0x7fff001fecf1 = t532;
    *(uint64_t*)0x7fff001fecf0 = v4007;

    // 0x180a39e8d: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec97 = t533;
    *(uint8_t*)0x7fff001fec96 = t534;
    *(uint8_t*)0x7fff001fec95 = t535;
    *(uint8_t*)0x7fff001fec94 = t536;
    *(uint8_t*)0x7fff001fec93 = t537;
    *(uint8_t*)0x7fff001fec92 = t538;
    *(uint8_t*)0x7fff001fec91 = t539;
    *(uint64_t*)0x7fff001fec90 = v4026;

    // 0x180a39edf: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3595;

    // 0x180a39f03: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xfa;
    *(uint8_t*)0x7fff001fecd6 = 0x40;
    *(uint8_t*)0x7fff001fecd5 = 0xbd;
    *(uint8_t*)0x7fff001fecd4 = 0x54;
    *(uint8_t*)0x7fff001fecd3 = 0x55;
    *(uint8_t*)0x7fff001fecd2 = 0xae;
    *(uint8_t*)0x7fff001fecd1 = 0x8e;
    *(uint64_t*)0x7fff001fecd0 = v4180;

    // 0x180a39f0a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v3831;

    // 0x180a39f14: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3710;

    // 0x180a39f29: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec97 = t547;
    *(uint8_t*)0x7fff001fec96 = t548;
    *(uint8_t*)0x7fff001fec95 = t549;
    *(uint8_t*)0x7fff001fec94 = t550;
    *(uint8_t*)0x7fff001fec93 = t551;
    *(uint8_t*)0x7fff001fec92 = t552;
    *(uint8_t*)0x7fff001fec91 = t553;
    *(uint64_t*)0x7fff001fec90 = v4233;

    // 0x180a39f52: mov dword ptr [rdx + rbx], esi
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x180a39f93: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7 = t554;
    *(uint8_t*)0x6 = t555;
    *(uint8_t*)0x5 = t556;
    *(uint8_t*)0x4 = t557;
    *(uint32_t*)0x4 = t558;

    // 0x180a39fd3: mov dword ptr [rsi + rdi], r8d
    *(uint8_t*)0xb = t559;
    *(uint8_t*)0xa = t560;
    *(uint8_t*)0x9 = t561;
    *(uint8_t*)0x8 = t562;
    *(uint32_t*)0x8 = t563;

    // 0x180a3a00f: mov dword ptr [rdi + rsi], r8d
    *(uint8_t*)0xf = t564;
    *(uint8_t*)0xe = t565;
    *(uint8_t*)0xd = t566;
    *(uint8_t*)0xc = t567;
    *(uint32_t*)0xc = t568;

    // 0x180a3a0d5: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v4666;

    // 0x180a3a103: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t576;
    *(uint8_t*)0x7fff001fee16 = t577;
    *(uint8_t*)0x7fff001fee15 = t578;
    *(uint8_t*)0x7fff001fee14 = t579;
    *(uint8_t*)0x7fff001fee13 = t580;
    *(uint8_t*)0x7fff001fee12 = t581;
    *(uint8_t*)0x7fff001fee11 = t582;
    *(uint64_t*)0x7fff001fee10 = v4726;

    // 0x180a3a158: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4831;

    // 0x180a3a163: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t583;
    *(uint8_t*)0x7fff001fed0e = t584;
    *(uint8_t*)0x7fff001fed0d = t585;
    *(uint8_t*)0x7fff001fed0c = t586;
    *(uint8_t*)0x7fff001fed0b = t587;
    *(uint8_t*)0x7fff001fed0a = t588;
    *(uint8_t*)0x7fff001fed09 = t589;
    *(uint64_t*)0x7fff001fed08 = v4290;

    // 0x180a3a16d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v4869;

    // 0x180a3a1ce: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0x91;
    *(uint8_t*)0x7fff001fed2d = 0xce;
    *(uint8_t*)0x7fff001fed2c = 0xd0;
    *(uint8_t*)0x7fff001fed2b = 0x3e;
    *(uint8_t*)0x7fff001fed2a = 0x10;
    *(uint8_t*)0x7fff001fed29 = 0x17;
    *(uint64_t*)0x7fff001fed28 = v4980;

    // 0x180a3a1d8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v4999;

    // 0x180a3a208: mov edi, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x180a3a20b: and edi, r14d
    *(bytes<0>*)<sym> = t605;

    // 0x180a3a20e: lea ebx, [r8 + 0x998]
    *(bytes<0>*)<sym> = t606;

    // 0x180a3a215: and ebx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x180a3a21f: mov r13d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x180a3a222: and r13d, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x180a3a225: cmp ebx, edi
    *(bytes<0>*)<sym> = t610;

    // 0x180a3a227: adc r10d, 0
    *(bytes<0>*)<sym> = t611;

    // 0x180a3a235: and edi, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x180a3a23f: cmp edi, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x180a3a246: movzx edi, r10b
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x180a3a25e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t616;
    *(uint8_t*)0x7fff001fed26 = t617;
    *(uint8_t*)0x7fff001fed25 = t618;
    *(uint8_t*)0x7fff001fed24 = t619;
    *(uint8_t*)0x7fff001fed23 = t620;
    *(uint8_t*)0x7fff001fed22 = t621;
    *(uint8_t*)0x7fff001fed21 = t622;
    *(uint64_t*)0x7fff001fed20 = v5175;

    // 0x180a3a282: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t623;
    *(uint8_t*)0x7fff001fed36 = t624;
    *(uint8_t*)0x7fff001fed35 = t625;
    *(uint8_t*)0x7fff001fed34 = t626;
    *(uint8_t*)0x7fff001fed33 = t627;
    *(uint8_t*)0x7fff001fed32 = t628;
    *(uint8_t*)0x7fff001fed31 = t629;
    *(uint64_t*)0x7fff001fed30 = v5231;

    // 0x180a3a366: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x6e;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x22;
    *(uint8_t*)0x7fff001fed03 = 0x5;
    *(uint8_t*)0x7fff001fed02 = 0xb;
    *(uint8_t*)0x7fff001fed01 = 0x63;
    *(uint64_t*)0x7fff001fed00 = v5492;

    // 0x180a3a3b2: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x180a3a3cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x831f917271934030;

    // 0x180a3a403: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5678;

    // 0x180a3a45b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5787;

    // 0x180a3a470: cmp r10, rax
    *(bytes<0>*)<sym> = t630;

    // 0x180a3a476: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t631;
    *(uint8_t*)0x7fff001fee2d = t631;

    // 0x180a3a4b7: cmp r10, rax
    *(bytes<0>*)<sym> = t632;

    // 0x180a3a4c0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5904;

    // 0x180a3a502: mov edi, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x180a3a519: cmp r10, rax
    *(bytes<0>*)<sym> = t634;

    // 0x180a3a51f: mov ebx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x180a3a521: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t636;
    *(uint32_t*)0x7fff001fed94 = t635;

    // 0x180a3a56a: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t637;
    *(uint8_t*)0x7fff001fed16 = t638;
    *(uint8_t*)0x7fff001fed15 = t639;
    *(uint8_t*)0x7fff001fed14 = t640;
    *(uint8_t*)0x7fff001fed13 = t641;
    *(uint8_t*)0x7fff001fed12 = t642;
    *(uint8_t*)0x7fff001fed11 = t643;
    *(uint64_t*)0x7fff001fed10 = v6084;

    // 0x180a3a587: movzx eax, dil
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x180a3a58b: and eax, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x180a3a58d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t647;
    *(uint8_t*)0x7fff001fedfe = t648;
    *(uint8_t*)0x7fff001fedfd = t649;
    *(uint8_t*)0x7fff001fedfc = t650;
    *(uint8_t*)0x7fff001fedfb = t651;
    *(uint8_t*)0x7fff001fedfa = t652;
    *(uint8_t*)0x7fff001fedf9 = t653;
    *(uint64_t*)0x7fff001fedf8 = v6135;

    // 0x180a3a611: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6290;

    // 0x180a3a626: cmp r8, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x180a3a629: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t655;
    *(uint8_t*)0x7fff001fee2f = t655;

    // 0x180a3a660: movups xmmword ptr [rcx + r9], xmm1
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x180a3a679: cmp r11, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x180a3a67f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t657;
    *(uint8_t*)0x7fff001fee2e = t657;

    // 0x180a3a6b1: movdqu xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x180a3a6bf: movdqu xmm1, xmmword ptr [rcx + r9]
    *(bytes<0>*)<sym> = t658;

    // 0x180a3a6d9: cmp r11, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x180a3a717: movdqu xmmword ptr [rcx + r15], xmm1
    *(uint8_t*)0x4f = v5587;
    *(uint8_t*)0x4e = v5588;
    *(uint8_t*)0x4d = v5589;
    *(uint8_t*)0x4c = v5590;
    *(uint8_t*)0x4b = v5591;
    *(uint8_t*)0x4a = v5592;
    *(uint8_t*)0x49 = v5593;
    *(uint8_t*)0x48 = v5594;
    *(uint8_t*)0x47 = v4454;
    *(uint8_t*)0x46 = v4455;
    *(uint8_t*)0x45 = v4456;
    *(uint8_t*)0x44 = v4457;
    *(uint8_t*)0x43 = v4394;
    *(uint8_t*)0x42 = v4395;
    *(uint8_t*)0x41 = v4396;
    *(uint128_t*)0x40 = v6490;

    // 0x180a3a75d: movzx ecx, bl
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x180a3a763: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6694;

    // 0x180a3a76e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t662;
    *(uint8_t*)0x7fff001fee06 = t663;
    *(uint8_t*)0x7fff001fee05 = t664;
    *(uint8_t*)0x7fff001fee04 = t665;
    *(uint8_t*)0x7fff001fee03 = t666;
    *(uint8_t*)0x7fff001fee02 = t667;
    *(uint8_t*)0x7fff001fee01 = t668;
    *(uint64_t*)0x7fff001fee00 = v6716;

    // 0x180a3a784: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6749;

    // 0x180a3a795: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t669;
    *(uint8_t*)0x7fff001fede6 = t670;
    *(uint8_t*)0x7fff001fede5 = t671;
    *(uint8_t*)0x7fff001fede4 = t672;
    *(uint8_t*)0x7fff001fede3 = t651;
    *(uint8_t*)0x7fff001fede2 = t652;
    *(uint8_t*)0x7fff001fede1 = t653;
    *(uint64_t*)0x7fff001fede0 = v6769;

    // 0x180a3a7c1: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x19;
    *(uint8_t*)0x7fff001fedd6 = 0x89;
    *(uint8_t*)0x7fff001fedd5 = 0x40;
    *(uint8_t*)0x7fff001fedd4 = 0x5f;
    *(uint8_t*)0x7fff001fedd3 = 0x3c;
    *(uint8_t*)0x7fff001fedd2 = 0xfc;
    *(uint8_t*)0x7fff001fedd1 = 0x69;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x180a3a85a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t673;
    *(uint8_t*)0x7fff001fee0e = t674;
    *(uint8_t*)0x7fff001fee0d = t675;
    *(uint8_t*)0x7fff001fee0c = t676;
    *(uint8_t*)0x7fff001fee0b = t677;
    *(uint8_t*)0x7fff001fee0a = t678;
    *(uint8_t*)0x7fff001fee09 = t679;
    *(uint64_t*)0x7fff001fee08 = v7007;

    // 0x180a3a863: and r13d, esi
    *(bytes<0>*)<sym> = t680;

    // 0x180a3a866: mov eax, edx
    *(bytes<0>*)<sym> = t681;

    // 0x180a3a868: and eax, 0x1aaadf6d
    *(bytes<0>*)<sym> = t682;

    // 0x180a3a86d: add eax, eax
    *(bytes<0>*)<sym> = t683;

    // 0x180a3a86f: lea edi, [rdx + 0x5aaadf6d]
    *(bytes<0>*)<sym> = t684;

    // 0x180a3a875: and edi, esi
    *(bytes<0>*)<sym> = t685;

    // 0x180a3a877: neg eax
    *(bytes<0>*)<sym> = t686;

    // 0x180a3a879: add eax, edx
    *(bytes<0>*)<sym> = t687;

    // 0x180a3a87b: add eax, 0x5aaadf6d
    *(bytes<0>*)<sym> = t688;

    // 0x180a3a880: and eax, esi
    *(bytes<0>*)<sym> = t689;

    // 0x180a3a889: mov ebx, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x180a3a88b: and ebx, esi
    *(bytes<0>*)<sym> = t691;

    // 0x180a3a89d: and esi, 0x1d27cb7
    *(bytes<0>*)<sym> = t692;

    // 0x180a3a8a5: cmp eax, edi
    *(bytes<0>*)<sym> = t693;

    // 0x180a3a8aa: cmp edi, r13d
    *(bytes<0>*)<sym> = t694;

    // 0x180a3a8ad: adc ecx, 0xe93e5b
    *(bytes<0>*)<sym> = t695;

    // 0x180a3a8b5: sub edi, esi
    *(bytes<0>*)<sym> = t696;

    // 0x180a3a8b7: sub edi, edx
    *(bytes<0>*)<sym> = t697;

    // 0x180a3a8c3: and r13d, r12d
    *(bytes<0>*)<sym> = t698;

    // 0x180a3a8c6: and ecx, r12d
    *(bytes<0>*)<sym> = t699;

    // 0x180a3a8d0: cmp ecx, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x180a3a8ee: mov qword ptr [rbx + r12], r14
    *(uint8_t*)0x7fff001ff027 = t701;
    *(uint8_t*)0x7fff001ff026 = t702;
    *(uint8_t*)0x7fff001ff025 = t703;
    *(uint8_t*)0x7fff001ff024 = t704;
    *(uint8_t*)0x7fff001ff023 = t705;
    *(uint8_t*)0x7fff001ff022 = t706;
    *(uint8_t*)0x7fff001ff021 = t707;
    *(uint64_t*)0x7fff001ff020 = v7254;

    // 0x180a3a8f2: cmp r13d, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x180a3a900: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v7277;

    // 0x180a3a903: mov qword ptr [r14 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v6804;

    // 0x180a3a907: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t723;
    *(uint8_t*)0x7fff001fee7e = t724;
    *(uint8_t*)0x7fff001fee7d = t725;
    *(uint8_t*)0x7fff001fee7c = t726;
    *(uint8_t*)0x7fff001fee7b = t727;
    *(uint8_t*)0x7fff001fee7a = t728;
    *(uint8_t*)0x7fff001fee79 = t729;
    *(uint64_t*)0x7fff001fee78 = v6915;

    // 0x180a3a90e: add esi, edx
    *(bytes<0>*)<sym> = t730;

    // 0x180a3a927: movzx ecx, dil
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x180a3a961: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t733;
    *(uint8_t*)0x7fff001feebe = t734;
    *(uint8_t*)0x7fff001feebd = t735;
    *(uint8_t*)0x7fff001feebc = t736;
    *(uint8_t*)0x7fff001feebb = t737;
    *(uint8_t*)0x7fff001feeba = t738;
    *(uint8_t*)0x7fff001feeb9 = t739;
    *(uint64_t*)0x7fff001feeb8 = v7453;

    // 0x180a3aa0b: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t740;
    *(uint8_t*)0x7fff001feec6 = t741;
    *(uint8_t*)0x7fff001feec5 = t742;
    *(uint8_t*)0x7fff001feec4 = t743;
    *(uint8_t*)0x7fff001feec3 = t744;
    *(uint8_t*)0x7fff001feec2 = t745;
    *(uint8_t*)0x7fff001feec1 = t746;
    *(uint64_t*)0x7fff001feec0 = v7670;

    // 0x180a3aa65: mov qword ptr [r14 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t747;
    *(uint8_t*)0x7fff001feee6 = t748;
    *(uint8_t*)0x7fff001feee5 = t749;
    *(uint8_t*)0x7fff001feee4 = t750;
    *(uint8_t*)0x7fff001feee3 = t751;
    *(uint8_t*)0x7fff001feee2 = t752;
    *(uint8_t*)0x7fff001feee1 = t753;
    *(uint64_t*)0x7fff001feee0 = v7790;

    // 0x180a3ab1e: and r9d, 0x1de27d11
    *(bytes<0>*)<sym> = t754;

    // 0x180a3ab25: cmp rdx, rdi
    *(bytes<0>*)<sym> = t755;

    // 0x180a3ab28: adc r8d, 0
    *(bytes<0>*)<sym> = t756;

    // 0x180a3ab2f: cmp rdx, rax
    *(bytes<0>*)<sym> = t757;

    // 0x180a3ab32: sbb r8d, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x180a3ab35: mov qword ptr [r14 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t759;
    *(uint8_t*)0x7fff001feefe = t760;
    *(uint8_t*)0x7fff001feefd = t761;
    *(uint8_t*)0x7fff001feefc = t762;
    *(uint8_t*)0x7fff001feefb = t763;
    *(uint8_t*)0x7fff001feefa = t764;
    *(uint8_t*)0x7fff001feef9 = t765;
    *(uint64_t*)0x7fff001feef8 = v7914;

    // 0x180a3ab3c: add r8d, 0xef13e88
    *(bytes<0>*)<sym> = t766;

    // 0x180a3ab81: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t767;
    *(uint8_t*)0x7fff001fef0e = t768;
    *(uint8_t*)0x7fff001fef0d = t769;
    *(uint8_t*)0x7fff001fef0c = t770;
    *(uint8_t*)0x7fff001fef0b = t771;
    *(uint8_t*)0x7fff001fef0a = t772;
    *(uint8_t*)0x7fff001fef09 = t773;
    *(uint64_t*)0x7fff001fef08 = v8150;

    // 0x180a3abbc: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8212;

    // 0x180a3abc9: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t774;
    *(uint8_t*)0x7fff001fef36 = t775;
    *(uint8_t*)0x7fff001fef35 = t776;
    *(uint8_t*)0x7fff001fef34 = t777;
    *(uint8_t*)0x7fff001fef33 = t778;
    *(uint8_t*)0x7fff001fef32 = t779;
    *(uint8_t*)0x7fff001fef31 = t780;
    *(uint64_t*)0x7fff001fef30 = v8236;

    // 0x180a3ac0a: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t781;
    *(uint8_t*)0x7fff001fef3e = t782;
    *(uint8_t*)0x7fff001fef3d = t783;
    *(uint8_t*)0x7fff001fef3c = t784;
    *(uint8_t*)0x7fff001fef3b = t785;
    *(uint8_t*)0x7fff001fef3a = t786;
    *(uint8_t*)0x7fff001fef39 = t787;
    *(uint64_t*)0x7fff001fef38 = v8325;

    // 0x180a3ac95: movzx esi, al
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x180a3ac9a: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t635;

    // 0x180a3aca6: movzx ecx, al
    *(bytes<0>*)<sym> = t790;
    *(bytes<0>*)<sym> = t791;

    // 0x180a3acb0: and eax, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x180a3accb: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t793;
    *(uint8_t*)0x7fff001fef66 = t794;
    *(uint8_t*)0x7fff001fef65 = t795;
    *(uint8_t*)0x7fff001fef64 = t796;
    *(uint8_t*)0x7fff001fef63 = t797;
    *(uint8_t*)0x7fff001fef62 = t798;
    *(uint8_t*)0x7fff001fef61 = t799;
    *(uint64_t*)0x7fff001fef60 = v8358;

    // 0x180a3ace3: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t800;
    *(uint8_t*)0x7fff001fef7e = t801;
    *(uint8_t*)0x7fff001fef7d = t802;
    *(uint8_t*)0x7fff001fef7c = t803;
    *(uint8_t*)0x7fff001fef7b = t804;
    *(uint8_t*)0x7fff001fef7a = t805;
    *(uint8_t*)0x7fff001fef79 = t806;
    *(uint64_t*)0x7fff001fef78 = v8423;

    // 0x180a3aceb: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8595;

    // 0x180a3acf3: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8603;

    // 0x180a3ad2f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8678;

    // 0x180a3ad37: mov eax, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t807;

    // 0x180a3ad7a: pshufd xmm0, xmm1, 0xee
    *(bytes<0>*)<sym> = t808;

    // 0x180a3ad9d: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t809;
    *(uint8_t*)0x7fff001fefbe = t810;
    *(uint8_t*)0x7fff001fefbd = t811;
    *(uint8_t*)0x7fff001fefbc = t812;
    *(uint8_t*)0x7fff001fefbb = t813;
    *(uint8_t*)0x7fff001fefba = t814;
    *(uint8_t*)0x7fff001fefb9 = t815;
    *(uint64_t*)0x7fff001fefb8 = v8784;

    // 0x180a3adb5: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t816;
    *(uint8_t*)0x7fff001fefc6 = t817;
    *(uint8_t*)0x7fff001fefc5 = t818;
    *(uint8_t*)0x7fff001fefc4 = t819;
    *(uint8_t*)0x7fff001fefc3 = t820;
    *(uint8_t*)0x7fff001fefc2 = t821;
    *(uint8_t*)0x7fff001fefc1 = t822;
    *(uint64_t*)0x7fff001fefc0 = v8840;

    // 0x180a3adbd: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t823;
    *(uint8_t*)0x7fff001fefce = t824;
    *(uint8_t*)0x7fff001fefcd = t825;
    *(uint8_t*)0x7fff001fefcc = t826;
    *(uint8_t*)0x7fff001fefcb = t827;
    *(uint8_t*)0x7fff001fefca = t828;
    *(uint8_t*)0x7fff001fefc9 = t829;
    *(uint64_t*)0x7fff001fefc8 = v8848;

    // 0x180a3ae05: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v8926;

    // 0x1803defbb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1803defc0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t837;

    // 0x1803defc8: call 0x18004ef86
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803defcd;

    // 0x18004ef86: push r15
    *(uint8_t*)0x7fff001feff7 = t838;
    *(uint8_t*)0x7fff001feff6 = t839;
    *(uint8_t*)0x7fff001feff5 = t840;
    *(uint8_t*)0x7fff001feff4 = t841;
    *(uint8_t*)0x7fff001feff3 = t842;
    *(uint8_t*)0x7fff001feff2 = t843;
    *(uint8_t*)0x7fff001feff1 = t844;
    *(uint64_t*)0x7fff001feff0 = v9135;

    // 0x18004ef88: push r14
    *(uint8_t*)0x7fff001fefef = t845;
    *(uint8_t*)0x7fff001fefee = t846;
    *(uint8_t*)0x7fff001fefed = t847;
    *(uint8_t*)0x7fff001fefec = t848;
    *(uint8_t*)0x7fff001fefeb = t849;
    *(uint8_t*)0x7fff001fefea = t850;
    *(uint8_t*)0x7fff001fefe9 = t851;
    *(uint64_t*)0x7fff001fefe8 = v9139;

    // 0x18004ef8a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t852;
    *(uint8_t*)0x7fff001fefe6 = t853;
    *(uint8_t*)0x7fff001fefe5 = t854;
    *(uint8_t*)0x7fff001fefe4 = t855;
    *(uint8_t*)0x7fff001fefe3 = t856;
    *(uint8_t*)0x7fff001fefe2 = t857;
    *(uint8_t*)0x7fff001fefe1 = t858;
    *(uint64_t*)0x7fff001fefe0 = v9155;

    // 0x18004ef8b: push rdi
    *(uint8_t*)0x7fff001fefdf = t859;
    *(uint8_t*)0x7fff001fefde = t860;
    *(uint8_t*)0x7fff001fefdd = t861;
    *(uint8_t*)0x7fff001fefdc = t862;
    *(uint8_t*)0x7fff001fefdb = t863;
    *(uint8_t*)0x7fff001fefda = t864;
    *(uint8_t*)0x7fff001fefd9 = t865;
    *(uint64_t*)0x7fff001fefd8 = v9113;

    // 0x18004ef8c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t866;
    *(uint8_t*)0x7fff001fefd6 = t867;
    *(uint8_t*)0x7fff001fefd5 = t868;
    *(uint8_t*)0x7fff001fefd4 = t869;
    *(uint8_t*)0x7fff001fefd3 = t870;
    *(uint8_t*)0x7fff001fefd2 = t871;
    *(uint8_t*)0x7fff001fefd1 = t872;
    *(uint64_t*)0x7fff001fefd0 = v9147;

    // 0x18004efd2: cmp rbx, rdx
    *(bytes<0>*)<sym> = t873;

    // 0x18004f02a: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x18004f02d;

    // 0xe84d1248677dc380: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t874;
    *(uint8_t*)0x573ed63b5d8eeda4 = t874;

    // 0xe84d1248677dc382: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t875;
    *(uint8_t*)0x573ed63b5d8eeda4 = t875;

    // 0xe84d1248677dc384: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t876;
    *(uint8_t*)0x573ed63b5d8eeda4 = t876;

    // 0xe84d1248677dc386: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t877;
    *(uint8_t*)0x573ed63b5d8eeda4 = t877;

    // 0xe84d1248677dc388: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t878;
    *(uint8_t*)0x573ed63b5d8eeda4 = t878;

    // 0xe84d1248677dc38a: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t879;
    *(uint8_t*)0x573ed63b5d8eeda4 = t879;

    // 0xe84d1248677dc38c: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t880;
    *(uint8_t*)0x573ed63b5d8eeda4 = t880;

    // 0xe84d1248677dc38e: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t881;
    *(uint8_t*)0x573ed63b5d8eeda4 = t881;

    // 0xe84d1248677dc390: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t882;
    *(uint8_t*)0x573ed63b5d8eeda4 = t882;

    // 0xe84d1248677dc392: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t883;
    *(uint8_t*)0x573ed63b5d8eeda4 = t883;

    // 0xe84d1248677dc394: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t884;
    *(uint8_t*)0x573ed63b5d8eeda4 = t884;

    // 0xe84d1248677dc396: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t885;
    *(uint8_t*)0x573ed63b5d8eeda4 = t885;

    // 0xe84d1248677dc398: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t886;
    *(uint8_t*)0x573ed63b5d8eeda4 = t886;

    // 0xe84d1248677dc39a: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t887;
    *(uint8_t*)0x573ed63b5d8eeda4 = t887;

    // 0xe84d1248677dc39c: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t888;
    *(uint8_t*)0x573ed63b5d8eeda4 = t888;

    // 0xe84d1248677dc39e: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t889;
    *(uint8_t*)0x573ed63b5d8eeda4 = t889;

    // 0xe84d1248677dc3a0: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t890;
    *(uint8_t*)0x573ed63b5d8eeda4 = t890;

    // 0xe84d1248677dc3a2: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t891;
    *(uint8_t*)0x573ed63b5d8eeda4 = t891;

    // 0xe84d1248677dc3a4: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t892;
    *(uint8_t*)0x573ed63b5d8eeda4 = t892;

    // 0xe84d1248677dc3a6: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t893;
    *(uint8_t*)0x573ed63b5d8eeda4 = t893;

    // 0xe84d1248677dc3a8: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t894;
    *(uint8_t*)0x573ed63b5d8eeda4 = t894;

    // 0xe84d1248677dc3aa: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t895;
    *(uint8_t*)0x573ed63b5d8eeda4 = t895;

    // 0xe84d1248677dc3ac: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t896;
    *(uint8_t*)0x573ed63b5d8eeda4 = t896;

    // 0xe84d1248677dc3ae: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t897;
    *(uint8_t*)0x573ed63b5d8eeda4 = t897;

    // 0xe84d1248677dc3b0: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t898;
    *(uint8_t*)0x573ed63b5d8eeda4 = t898;

    // 0xe84d1248677dc3b2: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t899;
    *(uint8_t*)0x573ed63b5d8eeda4 = t899;

    // 0xe84d1248677dc3b4: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t900;
    *(uint8_t*)0x573ed63b5d8eeda4 = t900;

    // 0xe84d1248677dc3b6: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t901;
    *(uint8_t*)0x573ed63b5d8eeda4 = t901;

    // 0xe84d1248677dc3b8: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t902;
    *(uint8_t*)0x573ed63b5d8eeda4 = t902;

    // 0xe84d1248677dc3ba: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t903;
    *(uint8_t*)0x573ed63b5d8eeda4 = t903;

    // 0xe84d1248677dc3bc: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t904;
    *(uint8_t*)0x573ed63b5d8eeda4 = t904;

    // 0xe84d1248677dc3be: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t905;
    *(uint8_t*)0x573ed63b5d8eeda4 = t905;

    // 0xe84d1248677dc3c0: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t906;
    *(uint8_t*)0x573ed63b5d8eeda4 = t906;

    // 0xe84d1248677dc3c2: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t907;
    *(uint8_t*)0x573ed63b5d8eeda4 = t907;

    // 0xe84d1248677dc3c4: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t908;
    *(uint8_t*)0x573ed63b5d8eeda4 = t908;

    // 0xe84d1248677dc3c6: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t909;
    *(uint8_t*)0x573ed63b5d8eeda4 = t909;

    // 0xe84d1248677dc3c8: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t910;
    *(uint8_t*)0x573ed63b5d8eeda4 = t910;

    // 0xe84d1248677dc3ca: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t911;
    *(uint8_t*)0x573ed63b5d8eeda4 = t911;

    // 0xe84d1248677dc3cc: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t912;
    *(uint8_t*)0x573ed63b5d8eeda4 = t912;

    // 0xe84d1248677dc3ce: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t913;
    *(uint8_t*)0x573ed63b5d8eeda4 = t913;

    // 0xe84d1248677dc3d0: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t914;
    *(uint8_t*)0x573ed63b5d8eeda4 = t914;

    // 0xe84d1248677dc3d2: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t915;
    *(uint8_t*)0x573ed63b5d8eeda4 = t915;

    // 0xe84d1248677dc3d4: add byte ptr [rax], al
    *(uint8_t*)0x573ed63b5d8eeda4 = t916;
    *(uint8_t*)0x573ed63b5d8eeda4 = t916;
```
