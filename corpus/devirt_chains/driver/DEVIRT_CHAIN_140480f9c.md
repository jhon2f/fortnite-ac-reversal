# Devirtualized pseudocode — chain driver_140480f9c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140480f9c` |
| seed | `0x279db82a44dd3635` |
| insns_emulated | `3794` |
| expected_insns | `1517` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25716` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1437 |
| raw mem_writes | 6031 |
| stmts after lifting | 3192 |
| constant-only writes before fold | 1723 |
| constant-only writes after fold  | 1723 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1091 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25718
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5121)
    t2 = zext<?>(v5124)
    t3 = zext<?>(v5132)
    t4 = zext<?>(v5135)
    t5 = (v5143 >> 0x1a)
    t6 = zext<?>(v5174)
    t7 = zext<?>(v5177)
    t8 = zext<?>(v5195)
    t9 = zext<?>(v5198)
   t10 = (v5199 << 0x1a)
   t11 = (v5136 | v5209)
   t12 = zext<?>(v5223)
   t13 = (v4761 >> 0x34)
   t14 = zext<?>(v5289)
   t15 = concat(extract<63:16>(v5290), (extract<15:0>(v5231) + zext<?>(v5251)))
   t16 = zext<?>(v5301)
   t17 = (v5302 << 0x34)
   t18 = (v5216 & v5311)
   t19 = (v5313 | v5304)
   t20 = (v5336 - v5320)
   t21 = zext<?>(v5747)
   t22 = zext<?>(v5752)
   t23 = concat(0x0, ((v5769 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5779)
   t25 = (v5788 << 0x1a)
   t26 = (v5753 | v5790)
   t27 = concat(0x0, ((v5816 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5820)
   t29 = zext<?>(v5828)
   t30 = (v5829 << 0x34)
   t31 = (v5797 & v5844)
   t32 = (v5846 | v5837)
   t33 = (v5860 - v5853)
   t34 = zext<?>(v5876)
   t35 = zext<?>(v5883)
   t36 = zext<?>(v5891)
   t37 = zext<?>(v5896)
   t38 = zext<?>(v5905)
   t39 = zext<?>(v5923)
   t40 = zext<?>(v5931)
   t41 = zext<?>(v5959)
   t42 = zext<?>(v5967)
   t43 = zext<?>(v5978)
   t44 = concat(0x0, (((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v6020)
   t47 = zext<?>(v6031)
   t48 = zext<?>(v6039)
   t49 = zext<?>(v6048)
   t50 = zext<?>(v6057)
   t51 = zext<?>(v6065)
   t52 = zext<?>(v6073)
   t53 = zext<?>(v6088)
   t54 = zext<?>(v6096)
   t55 = concat(extract<63:8>(v5932), (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v6114)
   t57 = concat(extract<63:8>(v6115), ((v6128 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, (((((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)) | (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))
   t60 = concat(extract<63:8>(v6032), (((~(v6148) & ~(v6152)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v6156)
   t62 = zext<?>(v6165)
   t63 = concat(extract<63:8>(v6115), ((v6179 == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, ((((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0) & ((v6179 == 1) ? 0x1 : 0x0)))
   t65 = concat(0x0, (((((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0) & ((v6179 == 1) ? 0x1 : 0x0)) | (((~(v6148) & ~(v6152)) == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, ((((((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0) & ((v6179 == 1) ? 0x1 : 0x0)) | (((~(v6148) & ~(v6152)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096)))
   t67 = concat(extract<63:8>(v6089), (extract<7:0>(v6088) + 0x99))
   t68 = concat(extract<63:8>(v6089), ((extract<7:0>(v6088) + 0x99) + (((((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)) | (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))))
   t69 = concat(extract<63:8>(v6089), (((extract<7:0>(v6088) + 0x99) + (((((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)) | (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))) - ((((((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0) & ((v6179 == 1) ? 0x1 : 0x0)) | (((~(v6148) & ~(v6152)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096))))
   t70 = zext<?>(v6231)
   t71 = zext<?>(v6240)
   t72 = zext<?>(v6243)
   t73 = zext<?>(v6251)
   t74 = (v7169 ^ v7165)
   t75 = (v7171 * v7165)
   t76 = (v7182 >> 0x3c)
   t77 = (v7191 >> 0x20)
   t78 = (v7193 >> (zext<64>(extract<7:0>(v7184)) & 0x3f))
   t79 = (v7209 ^ v7207)
   t80 = (v7213 * v7207)
   t81 = (v7224 >> 0x3c)
   t82 = (v7233 >> 0x20)
   t83 = (v7235 >> (zext<64>(extract<7:0>(v7226)) & 0x3f))
   t84 = (v7200 ^ v7178)
   t85 = (v7249 * v7165)
   t86 = (v7242 ^ v7220)
   t87 = (v7260 * v7207)
   t88 = (v7267 ^ v7256)
   t89 = (v7278 ^ v7271)
   t90 = (v7291 ^ v7287)
   t91 = (v7293 * v7287)
   t92 = (v7304 >> 0x3c)
   t93 = (v7313 >> 0x20)
   t94 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
   t95 = (v7322 ^ v7300)
   t96 = (v7329 * v7287)
   t97 = (v7336 ^ v7256)
   t98 = (v7347 ^ v7340)
   t99 = (v7349 | v7280)
  t100 = concat(0xfc249a, ((v7407 == 1) ? 0x1 : 0x0))
  t101 = concat(0xfc249a, (((v7407 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v7420 ^ v7418)
  t103 = (v7424 * v7418)
  t104 = (v7435 >> 0x3c)
  t105 = (v7444 >> 0x20)
  t106 = (v7446 >> (zext<64>(extract<7:0>(v7437)) & 0x3f))
  t107 = (v7453 ^ v7431)
  t108 = (v7460 * v7418)
  t109 = (v7467 ^ v7256)
  t110 = concat(0x0, ((v7486 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7493)
  t112 = zext<?>(v7496)
  t113 = (v7519 ^ v7517)
  t114 = (v7521 * v7517)
  t115 = (v7532 >> 0x3c)
  t116 = (v7541 >> 0x20)
  t117 = (v7543 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
  t118 = (v7550 ^ v7528)
  t119 = (v7557 * v7517)
  t120 = (v7564 ^ v7256)
  t121 = (v7575 + v7568)
  t122 = (v7577 + v7587)
  t123 = (v7595 * v7504)
  t124 = (v7398 + v7603)
  t125 = (v7367 - v7607)
  t126 = (v7665 + v7615)
  t127 = (v8010 - v7603)
  t128 = (v8034 + v8026)
  t129 = (v8044 + v7607)
  t130 = (v8068 + v8060)
  t131 = zext<?>(v8114)
  t132 = (v8117 - v8115)
  t133 = (v8207 | v7385)
  t134 = -(v8169)
  t135 = (v8216 * v8209)
  t136 = (v8169 + v8224)
  t137 = (v8254 - v8224)
  t138 = zext<?>(v8323)
  t139 = zext<?>(v8328)
  t140 = zext<?>(v8336)
  t141 = zext<?>(v8339)
  t142 = zext<?>(v8347)
  t143 = zext<?>(v8356)
  t144 = zext<?>(v8359)
  t145 = zext<?>(v8367)
  t146 = zext<?>(v8376)
  t147 = zext<?>(v8379)
  t148 = zext<?>(v8388)
  t149 = (v8396 >> 0x1a)
  t150 = zext<?>(v8405)
  t151 = zext<?>(v8408)
  t152 = (v8418 >> 0x19)
  t153 = zext<?>(v8427)
  t154 = concat(0x0, (((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8460)
  t156 = zext<?>(v8471)
  t157 = zext<?>(v8480)
  t158 = (v8481 << 0x1a)
  t159 = (v8389 | v8491)
  t160 = zext<?>(v8505)
  t161 = zext<?>(v8513)
  t162 = (v8521 >> 0x34)
  t163 = (v8530 >> 0x33)
  t164 = zext<?>(v8539)
  t165 = concat(0x0, (((~(v8556) & ~(v8560)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v8564)
  t167 = zext<?>(v8573)
  t168 = concat(0x0, ((v8594 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v8598)
  t170 = zext<?>(v8606)
  t171 = zext<?>(v8614)
  t172 = concat(extract<63:16>(v8523), (extract<15:0>(v8523) + zext<?>(v8625)))
  t173 = zext<?>(v8639)
  t174 = (v8498 & v8648)
  t175 = zext<?>(v8657)
  t176 = (v8658 << 0x34)
  t177 = (v8650 | v8666)
  t178 = (v8680 - v8673)
  t179 = (v8694 & v8696)
  t180 = (v8698 + v8698)
  t181 = (v8696 + v8713)
  t182 = (v8715 - v8705)
  t183 = (v8735 - v8727)
  t184 = (v8737 * v8209)
  t185 = (v8717 & v8749)
  t186 = (v8758 >> 0x25)
  t187 = (v8767 >> 0x24)
  t188 = zext<?>(v8776)
  t189 = zext<?>(v8792)
  t190 = (v8719 & v8749)
  t191 = zext<?>(v8816)
  t192 = zext<?>(v8825)
  t193 = (v8826 << 0x25)
  t194 = (v8834 | v8801)
  t195 = (v8841 - v8727)
  t196 = (v8859 - v8745)
  t197 = (v8879 + v8745)
  t198 = (v8897 | v8919)
  t199 = (v8941 + v8943)
  t200 = (v8945 + v8937)
  t201 = (v8919 | v8209)
  t202 = (v8970 * v8953)
  t203 = (v8992 - v8977)
  t204 = (v9008 + v9000)
  t205 = (v8977 + v9020)
  t206 = (v9032 + v9024)
  t207 = (v8321 - v8673)
  t208 = (v9083 * v9076)
  t209 = (v9095 - v8673)
  t210 = (v9097 - v9091)
  t211 = (v9117 + v8673)
  t212 = (v9146 - v9153)
  t213 = (v9163 + v9155)
  t214 = (v9177 * v9153)
  t215 = (v9179 - v9173)
  t216 = (v9197 + v9153)
  t217 = (v9240 * v9255)
  t218 = (v9226 & v9287)
  t219 = (v8943 >> 0x26)
  t220 = zext<?>(v9321)
  t221 = zext<?>(v9337)
  t222 = zext<?>(v9361)
  t223 = (v9362 << 0x26)
  t224 = -(v9205)
  t225 = (v9394 + v9387)
  t226 = (v9402 * v8209)
  t227 = (v9205 + v9480)
  t228 = (v9472 - v9480)
  t229 = (v9668 * v8209)
  t230 = (v9692 - v9708)
  t231 = (v9700 + v9708)
  t232 = (v9749 - v9742)
  t233 = (v9751 + v9759)
  t234 = (v9761 * v9255)
  t235 = (v9773 - v9742)
  t236 = (v9775 + v9759)
  t237 = (v9803 - v9842)
  t238 = (v9854 + v9846)
  t239 = (v9769 + v9793)
  t240 = (v9783 - v9842)
  t241 = (v9842 + v9793)
  t242 = (v9856 * v8209)
  t243 = (v9872 - v9888)
  t244 = (v9880 + v9888)
  t245 = (v10088 - v10090)
  t246 = (v10092 + v10081)
  t247 = (v10110 + v10108)
  t248 = (v10140 * v10136)
  t249 = (v10146 - v10134)
  t250 = (v10090 + v10148)
  t251 = (v10168 * v10134)
  t252 = (v10142 - v10164)
  t253 = (v10174 + v10170)
  t254 = (v10148 - v10164)
  t255 = (v10230 * v9933)
  t256 = (v10272 * v10242)
  t257 = (v10278 + v10274)
  t258 = (v10312 * v10314)
  t259 = (v10303 * v10314)
  t260 = (v10326 * v10320)
  t261 = (v10328 + v10316)
  t262 = (v10314 * v10324)
  t263 = (v10340 + v8841)
  t264 = (v10320 * v10310)
  t265 = (v10352 + v10344)
  t266 = (v10398 * v10136)
  t267 = (v10400 + v10134)
  t268 = (v10404 + v10164)
  t269 = (v10420 + v10238)
  t270 = (v10663 * v7497)
  t271 = (v10653 - v10671)
  t272 = (v10683 + v10675)
  t273 = (v10705 + v10697)
  t274 = (v10743 + v10671)
  t275 = (v10767 + v8095)
  t276 = (v10783 + v10775)
  t277 = (v10959 * v10957)
  t278 = (v10965 >> 0x20)
  t279 = (v10974 >> 0x3c)
  t280 = (v10967 >> (zext<64>(extract<7:0>(v10976)) & 0x3f))
  t281 = (v10983 ^ v10961)
  t282 = (v10992 * v10957)
  t283 = (v10999 ^ v10953)
  t284 = (v10955 << 0x30)
  t285 = (v11010 | v10849)
  t286 = (v11024 * v11003)
  t287 = -(v11026)
  t288 = (v11042 * v11003)
  t289 = (v11048 ^ v10953)
  t290 = (v11050 ^ v11044)
  t291 = (v11064 * v11003)
  t292 = (v11070 - v11066)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2403)
  t357 = extract<55:48>(v2403)
  t358 = extract<47:40>(v2403)
  t359 = extract<39:32>(v2403)
  t360 = extract<31:24>(v2403)
  t361 = extract<23:16>(v2403)
  t362 = extract<15:8>(v2403)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2049)
  t371 = extract<55:48>(v2049)
  t372 = extract<47:40>(v2049)
  t373 = extract<39:32>(v2049)
  t374 = extract<31:24>(v2049)
  t375 = extract<23:16>(v2049)
  t376 = extract<15:8>(v2049)
  t377 = extract<63:56>(v4523)
  t378 = extract<55:48>(v4523)
  t379 = extract<47:40>(v4523)
  t380 = extract<39:32>(v4523)
  t381 = extract<31:24>(v4523)
  t382 = extract<23:16>(v4523)
  t383 = extract<15:8>(v4523)
  t384 = extract<63:56>(v4536)
  t385 = extract<55:48>(v4536)
  t386 = extract<47:40>(v4536)
  t387 = extract<39:32>(v4536)
  t388 = extract<31:24>(v4536)
  t389 = extract<23:16>(v4536)
  t390 = extract<15:8>(v4536)
  t391 = extract<63:56>(v4562)
  t392 = extract<55:48>(v4562)
  t393 = extract<47:40>(v4562)
  t394 = extract<39:32>(v4562)
  t395 = extract<31:24>(v4562)
  t396 = extract<23:16>(v4562)
  t397 = extract<15:8>(v4562)
  t398 = extract<63:56>(v4575)
  t399 = extract<55:48>(v4575)
  t400 = extract<47:40>(v4575)
  t401 = extract<39:32>(v4575)
  t402 = extract<31:24>(v4575)
  t403 = extract<23:16>(v4575)
  t404 = extract<15:8>(v4575)
  t405 = extract<63:56>(v4588)
  t406 = extract<55:48>(v4588)
  t407 = extract<47:40>(v4588)
  t408 = extract<39:32>(v4588)
  t409 = extract<31:24>(v4588)
  t410 = extract<23:16>(v4588)
  t411 = extract<15:8>(v4588)
  t412 = extract<63:56>(v4601)
  t413 = extract<55:48>(v4601)
  t414 = extract<47:40>(v4601)
  t415 = extract<39:32>(v4601)
  t416 = extract<31:24>(v4601)
  t417 = extract<23:16>(v4601)
  t418 = extract<15:8>(v4601)
  t419 = extract<63:56>(v4614)
  t420 = extract<55:48>(v4614)
  t421 = extract<47:40>(v4614)
  t422 = extract<39:32>(v4614)
  t423 = extract<31:24>(v4614)
  t424 = extract<23:16>(v4614)
  t425 = extract<15:8>(v4614)
  t426 = extract<63:56>(v4653)
  t427 = extract<55:48>(v4653)
  t428 = extract<47:40>(v4653)
  t429 = extract<39:32>(v4653)
  t430 = extract<31:24>(v4653)
  t431 = extract<23:16>(v4653)
  t432 = extract<15:8>(v4653)
  t433 = extract<63:56>(v4668)
  t434 = extract<55:48>(v4668)
  t435 = extract<47:40>(v4668)
  t436 = extract<39:32>(v4668)
  t437 = extract<31:24>(v4668)
  t438 = extract<23:16>(v4668)
  t439 = extract<15:8>(v4668)
  t440 = extract<63:56>(v4666)
  t441 = extract<55:48>(v4666)
  t442 = extract<47:40>(v4666)
  t443 = extract<39:32>(v4666)
  t444 = extract<31:24>(v4666)
  t445 = extract<23:16>(v4666)
  t446 = extract<15:8>(v4666)
  t447 = extract<31:0>(v4761)
  t448 = (v5121 & 0x3ffffff)
  t449 = extract<31:0>((0x1c + v4761))
  t450 = (v5132 & 0x3ffffff)
  t451 = extract<63:56>(v4761)
  t452 = extract<55:48>(v4761)
  t453 = extract<47:40>(v4761)
  t454 = extract<39:32>(v4761)
  t455 = extract<31:24>(v4761)
  t456 = extract<23:16>(v4761)
  t457 = extract<15:8>(v4761)
  t458 = extract<63:56>(v5156)
  t459 = extract<55:48>(v5156)
  t460 = extract<47:40>(v5156)
  t461 = extract<39:32>(v5156)
  t462 = extract<31:24>(v5156)
  t463 = extract<23:16>(v5156)
  t464 = extract<15:8>(v5156)
  t465 = extract<31:0>(v5156)
  t466 = (v5174 & 0x3ffffff)
  t467 = (v5135 - v5124)
  t468 = (v5195 + zext<?>(v5189))
  t469 = (v5198 & 0x3ffffff)
  t470 = extract<63:56>(v5231)
  t471 = extract<55:48>(v5231)
  t472 = extract<47:40>(v5231)
  t473 = extract<39:32>(v5231)
  t474 = extract<31:24>(v5231)
  t475 = extract<23:16>(v5231)
  t476 = extract<15:8>(v5231)
  t477 = (v5223 - v5177)
  t478 = extract<31:0>(v5231)
  t479 = (extract<15:0>(v5231) + zext<?>(v5251))
  t480 = zext<?>(v5300)
  t481 = extract<63:56>(v5359)
  t482 = extract<55:48>(v5359)
  t483 = extract<47:40>(v5359)
  t484 = extract<39:32>(v5359)
  t485 = extract<31:24>(v5359)
  t486 = extract<23:16>(v5359)
  t487 = extract<15:8>(v5359)
  t488 = extract<31:0>((0x20 + v5745))
  t489 = (v5747 & 0x3ffffff)
  t490 = (v5752 - 0x20)
  t491 = (extract<31:0>(v5777) + extract<31:0>(v5775))
  t492 = (v5779 & 0x3ffffff)
  t493 = (extract<31:0>(v5818) & extract<31:0>(v5775))
  t494 = (v5820 + extract<31:0>(v5231))
  t495 = (extract<31:0>(v4588) * 0xb86b31df)
  t496 = (0x99052b3e & v5876)
  t497 = extract<31:0>((v5874 + v5877))
  t498 = (v5891 - v5883)
  t499 = (v5896 - v5883)
  t500 = (v5891 & 0xfff)
  t501 = (v5905 & 0xfff)
  t502 = (v5876 >> 0xc)
  t503 = (0x99052 + v5959)
  t504 = (v5883 >> 0xb)
  t505 = (0xb3e - extract<15:0>(v5923))
  t506 = (extract<15:0>(v5931) - extract<15:0>(v5923))
  t507 = (v5967 + extract<31:0>(v6001))
  t508 = (v6020 & 0xfff)
  t509 = (v6020 - v5978)
  t510 = (v6039 - extract<31:0>(v6018))
  t511 = (0xfff & v6048)
  t512 = (v6048 << 0xc)
  t513 = (v6065 | v5931)
  t514 = (v5876 >> 0x18)
  t515 = (v5883 >> 0x17)
  t516 = (0x52 - extract<15:0>(v6031))
  t517 = (v5959 + extract<31:0>(v6001))
  t518 = (v6114 & 0xfff)
  t519 = (extract<15:0>(v6057) - extract<15:0>(v6031))
  t520 = (v5978 + extract<31:0>(v6018))
  t521 = -(v6156)
  t522 = (v6165 & 0xfff)
  t523 = (v6073 & 0xffffff)
  t524 = (((extract<7:0>(v6088) + 0x99) + (((((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)) | (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))) - ((((((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0) & ((v6179 == 1) ? 0x1 : 0x0)) | (((~(v6148) & ~(v6152)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096)))
  t525 = zext<?>(v6239)
  t526 = (v6240 << 0x18)
  t527 = (v6231 | v6243)
  t528 = extract<31:24>(v6251)
  t529 = extract<23:16>(v6251)
  t530 = extract<15:8>(v6251)
  t531 = (v7471 - v7478)
  t532 = (((v7407 == 1) ? 0x1 : 0x0) & 0x1)
  t533 = zext<?>(v7492)
  t534 = (extract<31:0>(v7490) & v7493)
  t535 = extract<63:56>(v7497)
  t536 = extract<55:48>(v7497)
  t537 = extract<47:40>(v7497)
  t538 = extract<39:32>(v7497)
  t539 = extract<31:24>(v7496)
  t540 = extract<23:16>(v7496)
  t541 = extract<15:8>(v7496)
  t542 = extract<63:56>(v8095)
  t543 = extract<55:48>(v8095)
  t544 = extract<47:40>(v8095)
  t545 = extract<39:32>(v8095)
  t546 = extract<31:24>(v8095)
  t547 = extract<23:16>(v8095)
  t548 = extract<15:8>(v8095)
  t549 = extract<31:0>(v4536)
  t550 = extract<63:56>(v8302)
  t551 = extract<55:48>(v8302)
  t552 = extract<47:40>(v8302)
  t553 = extract<39:32>(v8302)
  t554 = extract<31:24>(v8302)
  t555 = extract<23:16>(v8302)
  t556 = extract<15:8>(v8302)
  t557 = extract<31:0>(v8321)
  t558 = (v8323 & 0x3ffffff)
  t559 = (v8336 & 0xa10c0a)
  t560 = (v8339 + v8339)
  t561 = extract<31:0>((0x2a10c0a + v8321))
  t562 = (v8356 & 0x3ffffff)
  t563 = -(v8347)
  t564 = extract<31:0>((v8321 + v8368))
  t565 = (v8376 + 0x2a10c0a)
  t566 = (v8379 & 0x3ffffff)
  t567 = extract<31:0>(v8398)
  t568 = (v8405 & 0x3ffffff)
  t569 = (extract<31:0>(v8420) & 0x13cd423)
  t570 = (v8388 - v8359)
  t571 = (v8359 - v8328)
  t572 = ((extract<31:0>(v8398) + 0x29e6a11) + zext<?>(v8454))
  t573 = (v8460 - v8427)
  t574 = (v8471 - extract<31:0>(v8450))
  t575 = (v8480 & 0x3ffffff)
  t576 = (v8460 & 0x3ffffff)
  t577 = (extract<31:0>(v8532) & 0x8a1)
  t578 = (v8505 - v8513)
  t579 = (v8427 + extract<31:0>(v8450))
  t580 = -(v8564)
  t581 = (v8573 & 0x3ffffff)
  t582 = (extract<31:0>(v8596) & extract<31:0>(v8450))
  t583 = (v8598 | extract<31:0>(v8562))
  t584 = (v8606 + v8539)
  t585 = (v8513 - v8408)
  t586 = (extract<31:0>(v8631) - v8614)
  t587 = (v8639 + 0x450)
  t588 = (extract<31:0>(v8769) & 0x2f7d0cf)
  t589 = (v8751 - v8713)
  t590 = (extract<31:0>(v8760) + zext<?>(v8786))
  t591 = (v8751 - v8801)
  t592 = (v8792 - (v8776 + zext<?>(v8810)))
  t593 = (v8816 + 0x57be867)
  t594 = extract<63:56>(v8841)
  t595 = extract<55:48>(v8841)
  t596 = extract<47:40>(v8841)
  t597 = extract<39:32>(v8841)
  t598 = extract<31:24>(v8841)
  t599 = extract<23:16>(v8841)
  t600 = extract<15:8>(v8841)
  t601 = extract<63:56>(v8897)
  t602 = extract<55:48>(v8897)
  t603 = extract<47:40>(v8897)
  t604 = extract<39:32>(v8897)
  t605 = extract<31:24>(v8897)
  t606 = extract<23:16>(v8897)
  t607 = extract<15:8>(v8897)
  t608 = extract<63:56>(v9048)
  t609 = extract<55:48>(v9048)
  t610 = extract<47:40>(v9048)
  t611 = extract<39:32>(v9048)
  t612 = extract<31:24>(v9048)
  t613 = extract<23:16>(v9048)
  t614 = extract<15:8>(v9048)
  t615 = extract<63:56>(v9125)
  t616 = extract<55:48>(v9125)
  t617 = extract<47:40>(v9125)
  t618 = extract<39:32>(v9125)
  t619 = extract<31:24>(v9125)
  t620 = extract<23:16>(v9125)
  t621 = extract<15:8>(v9125)
  t622 = extract<63:56>(v9266)
  t623 = extract<55:48>(v9266)
  t624 = extract<47:40>(v9266)
  t625 = extract<39:32>(v9266)
  t626 = extract<31:24>(v9266)
  t627 = extract<23:16>(v9266)
  t628 = extract<15:8>(v9266)
  t629 = extract<31:0>(v9312)
  t630 = (extract<31:0>(v9312) + zext<?>(v9331))
  t631 = (v9337 - (v9321 + zext<?>(v9355)))
  t632 = extract<63:56>(v9506)
  t633 = extract<55:48>(v9506)
  t634 = extract<47:40>(v9506)
  t635 = extract<39:32>(v9506)
  t636 = extract<31:24>(v9506)
  t637 = extract<23:16>(v9506)
  t638 = extract<15:8>(v9506)
  t639 = extract<63:56>(v9949)
  t640 = extract<55:48>(v9949)
  t641 = extract<47:40>(v9949)
  t642 = extract<39:32>(v9949)
  t643 = extract<31:24>(v9949)
  t644 = extract<23:16>(v9949)
  t645 = extract<15:8>(v9949)
  t646 = extract<63:56>(v9962)
  t647 = extract<55:48>(v9962)
  t648 = extract<47:40>(v9962)
  t649 = extract<39:32>(v9962)
  t650 = extract<31:24>(v9962)
  t651 = extract<23:16>(v9962)
  t652 = extract<15:8>(v9962)
  t653 = extract<63:56>(v8887)
  t654 = extract<55:48>(v8887)
  t655 = extract<47:40>(v8887)
  t656 = extract<39:32>(v8887)
  t657 = extract<31:24>(v8887)
  t658 = extract<23:16>(v8887)
  t659 = extract<15:8>(v8887)
  t660 = extract<63:56>(v9986)
  t661 = extract<55:48>(v9986)
  t662 = extract<47:40>(v9986)
  t663 = extract<39:32>(v9986)
  t664 = extract<31:24>(v9986)
  t665 = extract<23:16>(v9986)
  t666 = extract<15:8>(v9986)
  t667 = extract<63:56>(v9999)
  t668 = extract<55:48>(v9999)
  t669 = extract<47:40>(v9999)
  t670 = extract<39:32>(v9999)
  t671 = extract<31:24>(v9999)
  t672 = extract<23:16>(v9999)
  t673 = extract<15:8>(v9999)
  t674 = extract<63:56>(v10012)
  t675 = extract<55:48>(v10012)
  t676 = extract<47:40>(v10012)
  t677 = extract<39:32>(v10012)
  t678 = extract<31:24>(v10012)
  t679 = extract<23:16>(v10012)
  t680 = extract<15:8>(v10012)
  t681 = extract<63:56>(v10025)
  t682 = extract<55:48>(v10025)
  t683 = extract<47:40>(v10025)
  t684 = extract<39:32>(v10025)
  t685 = extract<31:24>(v10025)
  t686 = extract<23:16>(v10025)
  t687 = extract<15:8>(v10025)
  t688 = extract<63:56>(v9732)
  t689 = extract<55:48>(v9732)
  t690 = extract<47:40>(v9732)
  t691 = extract<39:32>(v9732)
  t692 = extract<31:24>(v9732)
  t693 = extract<23:16>(v9732)
  t694 = extract<15:8>(v9732)
  t695 = extract<63:56>(v9864)
  t696 = extract<55:48>(v9864)
  t697 = extract<47:40>(v9864)
  t698 = extract<39:32>(v9864)
  t699 = extract<31:24>(v9864)
  t700 = extract<23:16>(v9864)
  t701 = extract<15:8>(v9864)
  t702 = extract<63:56>(v9914)
  t703 = extract<55:48>(v9914)
  t704 = extract<47:40>(v9914)
  t705 = extract<39:32>(v9914)
  t706 = extract<31:24>(v9914)
  t707 = extract<23:16>(v9914)
  t708 = extract<15:8>(v9914)
  t709 = extract<63:56>(v10368)
  t710 = extract<55:48>(v10368)
  t711 = extract<47:40>(v10368)
  t712 = extract<39:32>(v10368)
  t713 = extract<31:24>(v10368)
  t714 = extract<23:16>(v10368)
  t715 = extract<15:8>(v10368)
  t716 = extract<63:56>(v10124)
  t717 = extract<55:48>(v10124)
  t718 = extract<47:40>(v10124)
  t719 = extract<39:32>(v10124)
  t720 = extract<31:24>(v10124)
  t721 = extract<23:16>(v10124)
  t722 = extract<15:8>(v10124)
  t723 = extract<63:56>(v10428)
  t724 = extract<55:48>(v10428)
  t725 = extract<47:40>(v10428)
  t726 = extract<39:32>(v10428)
  t727 = extract<31:24>(v10428)
  t728 = extract<23:16>(v10428)
  t729 = extract<15:8>(v10428)
  t730 = extract<63:56>(v10831)
  t731 = extract<55:48>(v10831)
  t732 = extract<47:40>(v10831)
  t733 = extract<39:32>(v10831)
  t734 = extract<31:24>(v10831)
  t735 = extract<23:16>(v10831)
  t736 = extract<15:8>(v10831)
  t737 = extract<63:56>(v10839)
  t738 = extract<55:48>(v10839)
  t739 = extract<47:40>(v10839)
  t740 = extract<39:32>(v10839)
  t741 = extract<31:24>(v10839)
  t742 = extract<23:16>(v10839)
  t743 = extract<15:8>(v10839)
  t744 = extract<63:56>(v10871)
  t745 = extract<55:48>(v10871)
  t746 = extract<47:40>(v10871)
  t747 = extract<39:32>(v10871)
  t748 = extract<31:24>(v10871)
  t749 = extract<23:16>(v10871)
  t750 = extract<15:8>(v10871)
  t751 = extract<63:56>(v10869)
  t752 = extract<55:48>(v10869)
  t753 = extract<47:40>(v10869)
  t754 = extract<39:32>(v10869)
  t755 = extract<31:24>(v10869)
  t756 = extract<23:16>(v10869)
  t757 = extract<15:8>(v10869)
  t758 = extract<7:0>(v11017)
  t759 = (0x2 * extract<7:0>(v11017))
  t760 = (0x3 * extract<7:0>(v11017))
  t761 = (0x4 * extract<7:0>(v11017))
  t762 = (0x5 * extract<7:0>(v11017))
  t763 = (0x6 * extract<7:0>(v11017))
  t764 = (0x7 * extract<7:0>(v11017))
  t765 = (0x8 * extract<7:0>(v11017))
  t766 = (0x9 * extract<7:0>(v11017))
  t767 = (0xa * extract<7:0>(v11017))
  t768 = (0xb * extract<7:0>(v11017))
  t769 = (0xc * extract<7:0>(v11017))
  t770 = (0xd * extract<7:0>(v11017))
  t771 = (0xe * extract<7:0>(v11017))
  t772 = (0xf * extract<7:0>(v11017))
  t773 = (0x10 * extract<7:0>(v11017))
  t774 = (0x11 * extract<7:0>(v11017))
  t775 = (0x12 * extract<7:0>(v11017))
  t776 = (0x13 * extract<7:0>(v11017))
  t777 = (0x14 * extract<7:0>(v11017))
  t778 = (0x15 * extract<7:0>(v11017))
  t779 = (0x16 * extract<7:0>(v11017))
  t780 = (0x17 * extract<7:0>(v11017))
  t781 = (0x18 * extract<7:0>(v11017))
  t782 = (0x19 * extract<7:0>(v11017))
  t783 = (0x1a * extract<7:0>(v11017))
  t784 = (0x1b * extract<7:0>(v11017))
  t785 = (0x1c * extract<7:0>(v11017))
  t786 = (0x1d * extract<7:0>(v11017))
  t787 = (0x1e * extract<7:0>(v11017))
  t788 = (0x1f * extract<7:0>(v11017))
  t789 = (0x20 * extract<7:0>(v11017))
  t790 = (0x21 * extract<7:0>(v11017))
  t791 = (0x22 * extract<7:0>(v11017))
  t792 = (0x23 * extract<7:0>(v11017))
  t793 = (0x24 * extract<7:0>(v11017))
  t794 = (0x25 * extract<7:0>(v11017))
  t795 = (0x26 * extract<7:0>(v11017))
  t796 = (0x27 * extract<7:0>(v11017))
  t797 = (0x28 * extract<7:0>(v11017))
  t798 = (0x29 * extract<7:0>(v11017))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141838bda: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa2063: mov rbp, rsp
    rbp = v2770;

    // 0x140aa206d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140aa2075: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140aa20a1: mov rdi, rcx
    rdi = v2792;

    // 0x140aa20a4: mov r14, rcx
    r14 = v2792;

    // 0x140aa20c1: mov r10, rcx
    r10 = v2859;

    // 0x140aa20e1: mov r11, rcx
    r11 = v2888;

    // 0x140aa2101: mov rbx, rcx
    rbx = v2917;

    // 0x140aa2121: mov r15, rcx
    r15 = v2946;

    // 0x140aa2141: mov r13, rcx
    r13 = v2975;

    // 0x140aa219f: mov r14, rcx
    r14 = v3069;

    // 0x140aa2211: mov r9, rsi
    r9 = v2813;

    // 0x140aa2220: mov r13, r8
    r13 = v2794;

    // 0x140aa224a: imul rsi, rcx
    rsi = v3303;

    // 0x140aa224e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140aa2256: mov r8, rax
    r8 = v3315;

    // 0x140aa2259: mov rbx, rax
    rbx = v3315;

    // 0x140aa2279: mov r10, rsi
    r10 = v3311;

    // 0x140aa2289: mov r11, rcx
    r11 = v3369;

    // 0x140aa228c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140aa2294: mov rcx, rax
    rcx = v3379;

    // 0x140aa2297: mov rdi, rax
    rdi = v3379;

    // 0x140aa22ac: mov rax, rcx
    rax = v3396;

    // 0x140aa22b2: mov rsi, rax
    rsi = v3407;

    // 0x140aa22cd: mov r10, r9
    r10 = v3250;

    // 0x140aa22ea: add rax, rsi
    rax = v3412;

    // 0x140aa22f9: lea rcx, [rax + rsi]
    rcx = v3484;

    // 0x140aa2300: add rsi, rsi
    rsi = v3488;

    // 0x140aa2303: mov r9, rcx
    r9 = v3486;

    // 0x140aa2306: sub rcx, rsi
    rcx = v3486;

    // 0x140aa230c: mov rsi, rax
    rsi = v3468;

    // 0x140aa2315: mov rdx, rax
    rdx = v3468;

    // 0x140aa2339: mov rdi, rcx
    rdi = v3505;

    // 0x140aa234b: mov r15, rsi
    r15 = v3617;

    // 0x140aa23b7: mov r9, rdx
    r9 = v3747;

    // 0x140aa23c1: mov rcx, r9
    rcx = v3765;

    // 0x140aa23c8: mov rsi, r9
    rsi = v3765;

    // 0x140aa23e3: mov r9, rdx
    r9 = v3747;

    // 0x140aa23ed: mov rcx, r9
    rcx = v3816;

    // 0x140aa23f4: mov rbx, r9
    rbx = v3816;

    // 0x140aa241f: mov rbx, rdx
    rbx = v3747;

    // 0x140aa2429: mov rcx, rbx
    rcx = v3883;

    // 0x140aa2437: mov r12, rbx
    r12 = v3883;

    // 0x140aa2472: mov rcx, rdx
    rcx = v3975;

    // 0x140aa2479: mov rbx, rdx
    rbx = v3975;

    // 0x140aa24af: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3069;

    // 0x140aa24c0: sub rdx, rcx
    rdx = v4071;

    // 0x140aa24cb: add rdx, rcx
    rdx = v4043;

    // 0x140aa24ce: add rdx, r15
    rdx = v3634;

    // 0x140aa2509: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4148;

    // 0x140aa2511: mov r9, rcx
    r9 = v4184;

    // 0x140aa2521: mov r15, rcx
    r15 = v4200;

    // 0x140aa2532: mov rdx, rcx
    rdx = v4210;

    // 0x140aa2535: mov r8, rcx
    r8 = v4210;

    // 0x140aa2538: xor rdx, rax
    rdx = v4212;

    // 0x140aa253f: mov rcx, rdx
    rcx = v4225;

    // 0x140aa2546: mov r14, rdx
    r14 = v4225;

    // 0x140aa255d: mov rbx, r8
    rbx = v4216;

    // 0x140aa2564: xor rbx, rsi
    rbx = v4261;

    // 0x140aa256b: mov rcx, rbx
    rcx = v4283;

    // 0x140aa2572: mov rdx, rbx
    rdx = v4283;

    // 0x140aa2594: mov rsi, r8
    rsi = v4216;

    // 0x140aa2597: xor rsi, rax
    rsi = v4334;

    // 0x140aa259e: mov rcx, rsi
    rcx = v4345;

    // 0x140aa25a5: mov rbx, rsi
    rbx = v4345;

    // 0x140aa2620: or r12, rcx
    r12 = v4376;

    // 0x140aa2623: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x140aa262a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140aa2635: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140aa263e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140aa2656: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140aa2662: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140aa2671: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140aa2680: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140aa268f: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x140aa26bc: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x140aa26cb: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140aa26d3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aa26e6: mov r12, qword ptr [rbp - 8]
    r12 = v3120;

    // 0x140aa26ee: mov r12, qword ptr [rbp - 0x68]
    r12 = v3135;

    // 0x140aa26f6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3150;

    // 0x140aa2701: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3165;

    // 0x140aa2709: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3180;

    // 0x140aa2711: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3195;

    // 0x140aa2719: mov r10, r8
    r10 = v4666;

    // 0x140aa271c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3210;

    // 0x140aa2724: mov rsi, rcx
    rsi = v4681;

    // 0x140aa2734: mov r12, qword ptr [rbp - 0x38]
    r12 = v4216;

    // 0x140aa2738: xor r12, r15
    r12 = v4780;

    // 0x140aa273f: mov rcx, r12
    rcx = v4791;

    // 0x140aa2746: mov r13, r12
    r13 = v4791;

    // 0x140aa2750: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3101;

    // 0x140aa2754: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3235;

    // 0x140aa275c: mov rdi, rsi
    rdi = v4776;

    // 0x140aa275f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3416;

    // 0x140aa2766: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3435;

    // 0x140aa276d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4110;

    // 0x140aa279d: imul rax, rcx
    rax = v4486;

    // 0x140aa27ab: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3261;

    // 0x140aa27d7: mov r14, rdi
    r14 = v4835;

    // 0x140aa27dd: imul rdx, rcx
    rdx = v4961;

    // 0x140aa27ee: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3315;

    // 0x140aa281e: mov r9, qword ptr [rbp - 0x10]
    r9 = v3271;

    // 0x140aa2822: imul r8, r9
    r8 = v5018;

    // 0x140aa284a: add rax, rdi
    rax = v5099;

    // 0x140aa2852: mov ecx, r10d
    rcx = t1;

    // 0x140aa2855: and ecx, esi
    rcx = t2;

    // 0x140aa2857: lea r15d, [r10 + 0x1c]
    r15 = t3;

    // 0x140aa285b: and r15d, esi
    r15 = t4;

    // 0x140aa285e: mov rdi, r10
    rdi = v4761;

    // 0x140aa2868: shr rdi, 0x1a
    rdi = t5;

    // 0x140aa2870: mov edx, edi
    rdx = t6;

    // 0x140aa2872: and edx, esi
    rdx = t7;

    // 0x140aa287d: mov ecx, edi
    rcx = t8;

    // 0x140aa287f: adc ecx, 0
    rcx = t9;

    // 0x140aa2882: mov esi, ecx
    rsi = t9;

    // 0x140aa2884: shl rcx, 0x1a
    rcx = t10;

    // 0x140aa2888: or r15, rcx
    r15 = t11;

    // 0x140aa288b: and esi, r8d
    rsi = t12;

    // 0x140aa288e: shr r10, 0x34
    r10 = t13;

    // 0x140aa2898: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4423;

    // 0x140aa289f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4442;

    // 0x140aa28c0: mov eax, r10d
    rax = t14;

    // 0x140aa28c3: adc ax, 0
    rax = t15;

    // 0x140aa28c7: movzx eax, ax
    rax = t16;

    // 0x140aa28ca: shl rax, 0x34
    rax = t17;

    // 0x140aa28d8: and r15, rcx
    r15 = t18;

    // 0x140aa28db: or r15, rax
    r15 = t19;

    // 0x140aa28e3: mov r11, r14
    r11 = v4959;

    // 0x140aa28e6: sub r11, r15
    r11 = t20;

    // 0x140aa28f0: imul r11, rax
    r11 = v5338;

    // 0x140aa29ca: mov rax, qword ptr [rbp - 0x50]
    rax = v5359;

    // 0x140aa29d2: mov rax, qword ptr [rbp - 0xd0]
    rax = v4761;

    // 0x140aa29d9: lea esi, [rax + 0x20]
    rsi = t21;

    // 0x140aa29e1: and esi, eax
    rsi = t22;

    // 0x140aa29e8: setb al
    rax = t23;

    // 0x140aa29eb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5156;

    // 0x140aa29ef: add edx, eax
    rdx = t24;

    // 0x140aa29f1: mov rcx, rdx
    rcx = v5780;

    // 0x140aa29f4: shl rcx, 0x1a
    rcx = t25;

    // 0x140aa29f8: or rsi, rcx
    rsi = t26;

    // 0x140aa2a03: sete cl
    rcx = t27;

    // 0x140aa2a06: and ecx, eax
    rcx = t28;

    // 0x140aa2a08: add ecx, dword ptr [rbp - 0x20]
    rcx = t29;

    // 0x140aa2a0b: shl rcx, 0x34
    rcx = t30;

    // 0x140aa2a19: and rsi, rax
    rsi = t31;

    // 0x140aa2a1c: or rsi, rcx
    rsi = t32;

    // 0x140aa2a23: sub rdi, rsi
    rdi = t33;

    // 0x140aa2a26: imul rdi, qword ptr [rbp - 0x58]
    rdi = v5862;

    // 0x140aa2a2f: imul eax, dword ptr [rbp - 0xf0], 0xb86b31df
    rax = t34;

    // 0x140aa2a3c: and r10d, eax
    r10 = t35;

    // 0x140aa2a3f: lea r15d, [r8 + rax]
    r15 = t36;

    // 0x140aa2a43: mov edx, r15d
    rdx = t36;

    // 0x140aa2a46: sub r15d, r10d
    r15 = t37;

    // 0x140aa2a49: sub r15d, r10d
    r15 = t38;

    // 0x140aa2a52: and edx, r12d
    rdx = t39;

    // 0x140aa2a55: and r15d, r12d
    r15 = t40;

    // 0x140aa2a65: mov ebx, eax
    rbx = t34;

    // 0x140aa2a67: shr ebx, 0xc
    rbx = t41;

    // 0x140aa2a6a: add r9d, ebx
    r9 = t42;

    // 0x140aa2a6d: mov r11d, r10d
    r11 = t35;

    // 0x140aa2a70: shr r11d, 0xb
    r11 = t43;

    // 0x140aa2a7a: seta r14b
    r14 = t44;

    // 0x140aa2a84: seta cl
    rcx = t45;

    // 0x140aa2a87: add r9d, r14d
    r9 = t46;

    // 0x140aa2a8a: mov edx, r9d
    rdx = t46;

    // 0x140aa2a8d: and edx, r12d
    rdx = t47;

    // 0x140aa2a90: sub r9d, r11d
    r9 = t48;

    // 0x140aa2a93: sub r9d, ecx
    r9 = t49;

    // 0x140aa2a96: and r12d, r9d
    r12 = t50;

    // 0x140aa2a99: shl r9d, 0xc
    r9 = t51;

    // 0x140aa2a9d: or r9d, r15d
    r9 = t52;

    // 0x140aa2aa4: shr eax, 0x18
    rax = t53;

    // 0x140aa2aa7: shr r10d, 0x17
    r10 = t54;

    // 0x140aa2aaf: seta r15b
    r15 = t55;

    // 0x140aa2ab3: add ebx, r14d
    rbx = t56;

    // 0x140aa2abc: sete bl
    rbx = t57;

    // 0x140aa2abf: and r14b, bl
    r14 = t58;

    // 0x140aa2ac2: or r14b, r15b
    r14 = t59;

    // 0x140aa2ac9: seta dl
    rdx = t60;

    // 0x140aa2acc: add r11d, ecx
    r11 = t61;

    // 0x140aa2acf: neg r11d
    r11 = t62;

    // 0x140aa2ad9: sete bl
    rbx = t63;

    // 0x140aa2adc: and cl, bl
    rcx = t64;

    // 0x140aa2ade: or cl, dl
    rcx = t65;

    // 0x140aa2ae0: add cl, r10b
    rcx = t66;

    // 0x140aa2ae3: add al, r8b
    rax = t67;

    // 0x140aa2ae6: add al, r14b
    rax = t68;

    // 0x140aa2ae9: sub al, cl
    rax = t69;

    // 0x140aa2af0: and r9d, ecx
    r9 = t70;

    // 0x140aa2af3: movzx eax, al
    rax = t71;

    // 0x140aa2af6: shl eax, 0x18
    rax = t72;

    // 0x140aa2af9: or r9d, eax
    r9 = t73;

    // 0x140aa2b0a: mov r10, qword ptr [rbp - 0x48]
    r10 = v3261;

    // 0x140aa2b11: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2841;

    // 0x140aa2b25: imul rcx, qword ptr [rbp - 8]
    rcx = v6289;

    // 0x140aa2b64: mov r15, qword ptr [rbp - 0x10]
    r15 = v3271;

    // 0x140aa2b68: imul rdx, r15
    rdx = v6328;

    // 0x140aa2b86: mov r13, rcx
    r13 = v6406;

    // 0x140aa2bb3: imul rsi, r15
    rsi = v6444;

    // 0x140aa2bee: mov rdi, rcx
    rdi = v6509;

    // 0x140aa2bf1: mov r14, qword ptr [rbp - 0x30]
    r14 = v3450;

    // 0x140aa2c03: mov r8, qword ptr [rbp - 0x38]
    r8 = v4216;

    // 0x140aa2c07: xor r8, rax
    r8 = v6525;

    // 0x140aa2c0e: mov rcx, r8
    rcx = v6536;

    // 0x140aa2c15: mov rsi, r8
    rsi = v6536;

    // 0x140aa2c1f: add rdi, rdx
    rdi = v6517;

    // 0x140aa2c2c: mov r8, rsi
    r8 = v6584;

    // 0x140aa2c4b: mov rdi, rcx
    rdi = v6595;

    // 0x140aa2c4e: mov r11, rcx
    r11 = v6595;

    // 0x140aa2c51: xor rdi, rdx
    rdi = v6599;

    // 0x140aa2c58: mov rcx, rdi
    rcx = v6612;

    // 0x140aa2c5f: mov rsi, rdi
    rsi = v6612;

    // 0x140aa2c74: mov r9, r8
    r9 = v6645;

    // 0x140aa2c8c: mov rdi, r11
    rdi = v6603;

    // 0x140aa2c8f: xor rdi, rax
    rdi = v6676;

    // 0x140aa2c96: mov rcx, rdi
    rcx = v6687;

    // 0x140aa2c9d: mov rdx, rdi
    rdx = v6687;

    // 0x140aa2cbb: mov rdi, r11
    rdi = v6603;

    // 0x140aa2cbe: xor rdi, rax
    rdi = v6734;

    // 0x140aa2cc5: mov rcx, rdi
    rcx = v6745;

    // 0x140aa2ccc: mov r8, rdi
    r8 = v6745;

    // 0x140aa2ce3: mov rbx, rcx
    rbx = v6776;

    // 0x140aa2d04: mov r12, rax
    r12 = v6816;

    // 0x140aa2d26: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6853;

    // 0x140aa2d2b: mov rcx, r10
    rcx = v6268;

    // 0x140aa2d3b: mov rax, r10
    rax = v6268;

    // 0x140aa2d3e: mov r13, qword ptr [rbp - 8]
    r13 = v4938;

    // 0x140aa2d56: imul rsi, r8
    rsi = v6906;

    // 0x140aa2d5a: mov rcx, rbx
    rcx = v6783;

    // 0x140aa2d74: mov r9, r11
    r9 = v6603;

    // 0x140aa2d77: xor r9, r8
    r9 = v6929;

    // 0x140aa2d7e: mov rcx, r9
    rcx = v6951;

    // 0x140aa2d85: mov r10, r9
    r10 = v6951;

    // 0x140aa2db5: mov r10, rcx
    r10 = v7032;

    // 0x140aa2dc2: mov r9, r11
    r9 = v6603;

    // 0x140aa2dc5: xor r9, r8
    r9 = v7036;

    // 0x140aa2dcc: mov rcx, r9
    rcx = v7047;

    // 0x140aa2dd3: mov r11, r9
    r11 = v7047;

    // 0x140aa2df9: mov rcx, r11
    rcx = v7107;

    // 0x140aa2e10: add r8, rsi
    r8 = v7125;

    // 0x140aa2e1d: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4761;

    // 0x140aa2e24: mov rdi, r11
    rdi = v7167;

    // 0x140aa2e27: xor rdi, rdx
    rdi = t74;

    // 0x140aa2e2a: imul rdi, rdx
    rdi = t75;

    // 0x140aa2e2e: mov rcx, rdi
    rcx = v7178;

    // 0x140aa2e31: shr rcx, 0x3c
    rcx = t76;

    // 0x140aa2e35: mov rsi, rdi
    rsi = v7178;

    // 0x140aa2e38: shr rsi, 0x20
    rsi = t77;

    // 0x140aa2e3c: shr rsi, cl
    rsi = t78;

    // 0x140aa2e49: mov r10, r11
    r10 = v7167;

    // 0x140aa2e4c: mov rbx, r11
    rbx = v7167;

    // 0x140aa2e4f: xor r10, r9
    r10 = t79;

    // 0x140aa2e52: imul r10, r9
    r10 = t80;

    // 0x140aa2e56: mov rcx, r10
    rcx = v7220;

    // 0x140aa2e59: shr rcx, 0x3c
    rcx = t81;

    // 0x140aa2e5d: mov r11, r10
    r11 = v7220;

    // 0x140aa2e60: shr r11, 0x20
    r11 = t82;

    // 0x140aa2e64: shr r11, cl
    r11 = t83;

    // 0x140aa2e67: xor rsi, rdi
    rsi = t84;

    // 0x140aa2e6a: imul rsi, rdx
    rsi = t85;

    // 0x140aa2e6e: xor r11, r10
    r11 = t86;

    // 0x140aa2e71: imul r11, r9
    r11 = t87;

    // 0x140aa2e75: xor r11, rsi
    r11 = t88;

    // 0x140aa2e82: xor rdi, r11
    rdi = t89;

    // 0x140aa2e8f: mov r11, rbx
    r11 = v7211;

    // 0x140aa2e92: mov r9, rbx
    r9 = v7211;

    // 0x140aa2e95: xor r9, rdx
    r9 = t90;

    // 0x140aa2e98: imul r9, rdx
    r9 = t91;

    // 0x140aa2e9c: mov rcx, r9
    rcx = v7300;

    // 0x140aa2e9f: shr rcx, 0x3c
    rcx = t92;

    // 0x140aa2ea3: mov r10, r9
    r10 = v7300;

    // 0x140aa2ea6: shr r10, 0x20
    r10 = t93;

    // 0x140aa2eaa: shr r10, cl
    r10 = t94;

    // 0x140aa2ead: xor r10, r9
    r10 = t95;

    // 0x140aa2eb0: imul r10, rdx
    r10 = t96;

    // 0x140aa2eb4: xor r10, rsi
    r10 = t97;

    // 0x140aa2ec1: xor rcx, r10
    rcx = t98;

    // 0x140aa2ec9: mov r10, r8
    r10 = v7157;

    // 0x140aa2ee7: imul rdx, r9
    rdx = v7377;

    // 0x140aa2eeb: or rcx, rdi
    rcx = t99;

    // 0x140aa2eee: sete bl
    rbx = t100;

    // 0x140aa2ef1: and bl, r15b
    rbx = t101;

    // 0x140aa2efe: mov r9, r11
    r9 = v7289;

    // 0x140aa2f01: mov r15, r11
    r15 = v7289;

    // 0x140aa2f04: xor r9, rdi
    r9 = t102;

    // 0x140aa2f07: imul r9, rdi
    r9 = t103;

    // 0x140aa2f0b: mov rcx, r9
    rcx = v7431;

    // 0x140aa2f0e: shr rcx, 0x3c
    rcx = t104;

    // 0x140aa2f12: mov r11, r9
    r11 = v7431;

    // 0x140aa2f15: shr r11, 0x20
    r11 = t105;

    // 0x140aa2f19: shr r11, cl
    r11 = t106;

    // 0x140aa2f1c: xor r11, r9
    r11 = t107;

    // 0x140aa2f1f: imul r11, rdi
    r11 = t108;

    // 0x140aa2f23: xor r11, rsi
    r11 = t109;

    // 0x140aa2f38: sete dil
    rdi = t110;

    // 0x140aa2f3c: movzx ecx, bl
    rcx = t111;

    // 0x140aa2f3f: and edi, ecx
    rdi = t112;

    // 0x140aa2f41: mov rbx, rdi
    rbx = v7497;

    // 0x140aa2f52: mov r9, r15
    r9 = v7422;

    // 0x140aa2f55: xor r9, rdi
    r9 = t113;

    // 0x140aa2f58: imul r9, rdi
    r9 = t114;

    // 0x140aa2f5c: mov rcx, r9
    rcx = v7528;

    // 0x140aa2f5f: shr rcx, 0x3c
    rcx = t115;

    // 0x140aa2f63: mov r11, r9
    r11 = v7528;

    // 0x140aa2f66: shr r11, 0x20
    r11 = t116;

    // 0x140aa2f6a: shr r11, cl
    r11 = t117;

    // 0x140aa2f6d: xor r11, r9
    r11 = t118;

    // 0x140aa2f70: imul r11, rdi
    r11 = t119;

    // 0x140aa2f74: xor r11, rsi
    r11 = t120;

    // 0x140aa2f81: add rsi, r11
    rsi = t121;

    // 0x140aa2f84: mov rdi, r10
    rdi = v7367;

    // 0x140aa2f8a: add rsi, rdi
    rsi = t122;

    // 0x140aa2f8d: imul rsi, rbx
    rsi = t123;

    // 0x140aa2f91: add rdx, rsi
    rdx = t124;

    // 0x140aa2f94: sub r10, rdx
    r10 = t125;

    // 0x140aa2fa1: mov r12, qword ptr [rbp - 0x68]
    r12 = v5276;

    // 0x140aa2fa5: mov r15, r12
    r15 = v7625;

    // 0x140aa2fa8: xor r15, rbx
    r15 = v7623;

    // 0x140aa2faf: mov rcx, r15
    rcx = v7636;

    // 0x140aa2fb6: mov r11, r15
    r11 = v7636;

    // 0x140aa2fca: add r9, r10
    r9 = t126;

    // 0x140aa2fde: mov r15, r12
    r15 = v7625;

    // 0x140aa2fe1: xor r15, rbx
    r15 = v7686;

    // 0x140aa2fe8: mov rcx, r15
    rcx = v7697;

    // 0x140aa2fef: mov r10, r15
    r10 = v7697;

    // 0x140aa301a: mov r15, r12
    r15 = v7625;

    // 0x140aa301d: mov r13, r12
    r13 = v7625;

    // 0x140aa3020: xor r15, r11
    r15 = v7753;

    // 0x140aa3027: mov rcx, r15
    rcx = v7766;

    // 0x140aa302e: mov r12, r15
    r12 = v7766;

    // 0x140aa3074: mov r15, r13
    r15 = v7757;

    // 0x140aa3077: xor r15, r11
    r15 = v7864;

    // 0x140aa307e: mov rcx, r15
    rcx = v7875;

    // 0x140aa3085: mov r12, r15
    r12 = v7875;

    // 0x140aa30ad: mov r14, r11
    r14 = v7939;

    // 0x140aa30ba: mov r15, r13
    r15 = v7757;

    // 0x140aa30bd: xor r15, r11
    r15 = v7943;

    // 0x140aa30c4: mov rcx, r15
    rcx = v7954;

    // 0x140aa30cb: mov r12, r15
    r12 = v7954;

    // 0x140aa30d2: shr r12, cl
    r12 = v7969;

    // 0x140aa30e8: sub r12, rsi
    r12 = t127;

    // 0x140aa30eb: sub r12, r9
    r12 = v8018;

    // 0x140aa30f8: add rcx, r12
    rcx = t128;

    // 0x140aa3102: add r8, rdx
    r8 = t129;

    // 0x140aa3105: add r8, r9
    r8 = v8052;

    // 0x140aa3112: add rdx, r8
    rdx = t130;

    // 0x140aa3119: mov r9, r14
    r9 = v7985;

    // 0x140aa3120: add rdx, rcx
    rdx = v8070;

    // 0x140aa3127: mov ecx, dword ptr [rbp - 0x90]
    rcx = t131;

    // 0x140aa312d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4523;

    // 0x140aa3131: sub rdi, rcx
    rdi = t132;

    // 0x140aa314f: mov rdx, qword ptr [rbp - 8]
    rdx = v7078;

    // 0x140aa3153: or rdx, r13
    rdx = v8149;

    // 0x140aa315a: add rdi, rcx
    rdi = v8115;

    // 0x140aa315d: mov r8, qword ptr [rbp - 0x48]
    r8 = v3261;

    // 0x140aa316a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5261;

    // 0x140aa316e: mov rax, rsi
    rax = v8196;

    // 0x140aa3174: mov r14, qword ptr [rbp - 0x28]
    r14 = v7497;

    // 0x140aa3178: or r14, qword ptr [rbp - 0x88]
    r14 = t133;

    // 0x140aa317f: sub rax, rdi
    rax = t134;

    // 0x140aa3182: imul rax, r14
    rax = t135;

    // 0x140aa318f: mov r8, rsi
    r8 = v8196;

    // 0x140aa3195: sub r8, rdi
    r8 = t134;

    // 0x140aa3198: add rdi, rax
    rdi = t136;

    // 0x140aa319b: sub r8, rax
    r8 = t137;

    // 0x140aa319e: or r9, qword ptr [rbp - 0x10]
    r9 = v7831;

    // 0x140aa31a6: mov r11, r9
    r11 = v8278;

    // 0x140aa31ad: add r8, rdi
    r8 = v8262;

    // 0x140aa31b7: mov r8, qword ptr [rbp - 0x148]
    r8 = v4575;

    // 0x140aa31be: mov r10d, r8d
    r10 = t138;

    // 0x140aa31c6: and r10d, ebx
    r10 = t139;

    // 0x140aa31c9: mov eax, r8d
    rax = t140;

    // 0x140aa31cc: and eax, 0xa10c0a
    rax = t141;

    // 0x140aa31d1: add eax, eax
    rax = t142;

    // 0x140aa31d3: lea r15d, [r8 + 0x2a10c0a]
    r15 = t143;

    // 0x140aa31da: and r15d, ebx
    r15 = t144;

    // 0x140aa31dd: neg eax
    rax = t145;

    // 0x140aa31df: lea esi, [r8 + rax]
    rsi = t146;

    // 0x140aa31e3: add esi, 0x2a10c0a
    rsi = t147;

    // 0x140aa31e9: and esi, ebx
    rsi = t148;

    // 0x140aa31eb: mov rcx, r8
    rcx = v8321;

    // 0x140aa31ee: shr rcx, 0x1a
    rcx = t149;

    // 0x140aa31f2: mov edi, ecx
    rdi = t150;

    // 0x140aa31f4: and edi, ebx
    rdi = t151;

    // 0x140aa31fb: mov r9, r8
    r9 = v8321;

    // 0x140aa31fe: shr r9, 0x19
    r9 = t152;

    // 0x140aa3202: and r9d, 0x13cd423
    r9 = t153;

    // 0x140aa320e: seta bl
    rbx = t154;

    // 0x140aa3214: adc ecx, 0x29e6a11
    rcx = t155;

    // 0x140aa321a: mov r10d, ecx
    r10 = t155;

    // 0x140aa321d: sub r10d, r9d
    r10 = t156;

    // 0x140aa3220: sub r10d, ebx
    r10 = t157;

    // 0x140aa3223: mov r15d, r10d
    r15 = t157;

    // 0x140aa3226: shl r10, 0x1a
    r10 = t158;

    // 0x140aa322a: or rsi, r10
    rsi = t159;

    // 0x140aa322d: and r15d, eax
    r15 = t160;

    // 0x140aa3230: and ecx, eax
    rcx = t161;

    // 0x140aa3232: mov r10, r8
    r10 = v8321;

    // 0x140aa3235: shr r10, 0x34
    r10 = t162;

    // 0x140aa3239: mov r12, r8
    r12 = v8321;

    // 0x140aa323c: shr r12, 0x33
    r12 = t163;

    // 0x140aa3240: and r12d, 0x8a1
    r12 = t164;

    // 0x140aa324c: seta al
    rax = t165;

    // 0x140aa324f: add r9d, ebx
    r9 = t166;

    // 0x140aa3252: neg r9d
    r9 = t167;

    // 0x140aa325f: sete r15b
    r15 = t168;

    // 0x140aa3263: and r15d, ebx
    r15 = t169;

    // 0x140aa3266: or r15d, eax
    r15 = t170;

    // 0x140aa3269: add r15d, r12d
    r15 = t171;

    // 0x140aa326e: adc r10w, 0
    r10 = t172;

    // 0x140aa3273: sub r10d, r15d
    r10 = t173;

    // 0x140aa3280: and rsi, rax
    rsi = t174;

    // 0x140aa3283: add r10d, 0x450
    r10 = t175;

    // 0x140aa328a: shl r10, 0x34
    r10 = t176;

    // 0x140aa328e: or rsi, r10
    rsi = t177;

    // 0x140aa3291: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4536;

    // 0x140aa3298: sub rbx, rsi
    rbx = t178;

    // 0x140aa32a9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4523;

    // 0x140aa32ad: and rax, rcx
    rax = t179;

    // 0x140aa32b0: add rax, rax
    rax = t180;

    // 0x140aa32bd: lea rdx, [rcx + r9]
    rdx = t181;

    // 0x140aa32c1: mov r10, rdx
    r10 = v8715;

    // 0x140aa32c4: sub rdx, rax
    rdx = t182;

    // 0x140aa32c7: add rbx, rsi
    rbx = v8673;

    // 0x140aa32ca: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4653;

    // 0x140aa32d1: sub rdi, rbx
    rdi = t183;

    // 0x140aa32d4: imul rdi, r14
    rdi = t184;

    // 0x140aa32e2: and r10, r12
    r10 = t185;

    // 0x140aa32e5: mov r15, rcx
    r15 = v8696;

    // 0x140aa32e8: shr r15, 0x25
    r15 = t186;

    // 0x140aa32ec: mov rax, rcx
    rax = v8696;

    // 0x140aa32ef: shr rax, 0x24
    rax = t187;

    // 0x140aa32f3: and eax, 0x2f7d0cf
    rax = t188;

    // 0x140aa32fb: adc r15d, 0
    r15 = t189;

    // 0x140aa32ff: and rdx, r12
    rdx = t190;

    // 0x140aa3305: sbb r15d, eax
    r15 = t191;

    // 0x140aa3308: add r15d, 0x57be867
    r15 = t192;

    // 0x140aa330f: shl r15, 0x25
    r15 = t193;

    // 0x140aa3313: or r15, rdx
    r15 = t194;

    // 0x140aa331d: sub r15, rbx
    r15 = t195;

    // 0x140aa3320: sub r15, rdi
    r15 = t196;

    // 0x140aa3327: add r15, rbx
    r15 = v8727;

    // 0x140aa332a: add r15, rdi
    r15 = t197;

    // 0x140aa332d: mov rbx, r14
    rbx = v8209;

    // 0x140aa3330: or rbx, qword ptr [rbp - 0x10]
    rbx = v8895;

    // 0x140aa333b: mov r12, qword ptr [rbp - 0x60]
    r12 = v6886;

    // 0x140aa333f: mov r9, r12
    r9 = v8915;

    // 0x140aa3346: or rbx, r9
    rbx = t198;

    // 0x140aa3353: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2792;

    // 0x140aa3368: mov r11, qword ptr [rbp - 0x150]
    r11 = v4562;

    // 0x140aa336f: add rdx, r11
    rdx = t199;

    // 0x140aa3372: add rdx, rax
    rdx = t200;

    // 0x140aa3375: or r9, r14
    r9 = t201;

    // 0x140aa3378: mov rcx, qword ptr [rbp - 8]
    rcx = v7078;

    // 0x140aa337c: or r9, rcx
    r9 = v8961;

    // 0x140aa337f: imul r9, rdx
    r9 = t202;

    // 0x140aa338d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3261;

    // 0x140aa3397: sub rdx, r9
    rdx = t203;

    // 0x140aa33a4: add rax, rdx
    rax = t204;

    // 0x140aa33b5: add r9, rdx
    r9 = t205;

    // 0x140aa33c2: add rdx, r9
    rdx = t206;

    // 0x140aa33c5: mov r9, qword ptr [rbp - 0x30]
    r9 = v8278;

    // 0x140aa33cd: add rdx, rax
    rdx = v9034;

    // 0x140aa33d7: or r13, r14
    r13 = v8209;

    // 0x140aa33da: mov rdx, rcx
    rdx = v8968;

    // 0x140aa33dd: or r13, rcx
    r13 = v9067;

    // 0x140aa33e0: sub r8, rsi
    r8 = t207;

    // 0x140aa33e3: imul r8, r13
    r8 = t208;

    // 0x140aa33e7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4523;

    // 0x140aa33eb: sub rcx, rsi
    rcx = t209;

    // 0x140aa33ee: sub rcx, r8
    rcx = t210;

    // 0x140aa33f5: add rcx, r8
    rcx = v9091;

    // 0x140aa33f8: add rcx, rsi
    rcx = t211;

    // 0x140aa340c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4588;

    // 0x140aa3413: sub rax, rcx
    rax = t212;

    // 0x140aa3420: add rsi, rax
    rsi = t213;

    // 0x140aa3423: imul rsi, r12
    rsi = v9165;

    // 0x140aa3431: imul rax, rcx
    rax = t214;

    // 0x140aa3435: sub rax, rsi
    rax = t215;

    // 0x140aa343c: mov r12, rdx
    r12 = v9074;

    // 0x140aa343f: add rax, rsi
    rax = v9173;

    // 0x140aa3442: add rax, rcx
    rax = t216;

    // 0x140aa3445: mov r8, qword ptr [rbp - 0x40]
    r8 = v5261;

    // 0x140aa3449: mov rsi, r8
    rsi = v9213;

    // 0x140aa344c: or rsi, r11
    rsi = v8943;

    // 0x140aa344f: lea r9, [r8 + r11]
    r9 = v8943;

    // 0x140aa3453: mov r10, r9
    r10 = v9224;

    // 0x140aa3459: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4549;

    // 0x140aa3460: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5276;

    // 0x140aa3464: sub rcx, rdx
    rcx = v9236;

    // 0x140aa3467: or rbx, r12
    rbx = v8926;

    // 0x140aa346a: or rbx, qword ptr [rbp - 0x38]
    rbx = v9248;

    // 0x140aa346e: imul rcx, rbx
    rcx = t217;

    // 0x140aa3472: add rcx, rdx
    rcx = v9262;

    // 0x140aa347c: mov rsi, r8
    rsi = v9213;

    // 0x140aa348c: and r10, rcx
    r10 = t218;

    // 0x140aa348f: mov r12, r8
    r12 = v9213;

    // 0x140aa3496: shr r11, 0x26
    r11 = t219;

    // 0x140aa349d: or r13d, r11d
    r13 = t220;

    // 0x140aa34a3: adc r12d, r11d
    r12 = t221;

    // 0x140aa34ac: sbb r12d, r13d
    r12 = t222;

    // 0x140aa34af: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6377;

    // 0x140aa34b6: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6565;

    // 0x140aa34bd: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6836;

    // 0x140aa34c8: shl r12, 0x26
    r12 = t223;

    // 0x140aa34cc: sub r9, rax
    r9 = t224;

    // 0x140aa34cf: add r9, r12
    r9 = t225;

    // 0x140aa34d2: mov rsi, r8
    rsi = v9213;

    // 0x140aa34eb: mov rcx, r8
    rcx = v9213;

    // 0x140aa34ff: sub rcx, rax
    rcx = t224;

    // 0x140aa3502: add rcx, rsi
    rcx = v9464;

    // 0x140aa3505: imul r9, r14
    r9 = t226;

    // 0x140aa3509: add rax, r9
    rax = t227;

    // 0x140aa350c: sub rcx, r9
    rcx = t228;

    // 0x140aa350f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8278;

    // 0x140aa3517: add rcx, rax
    rcx = v9484;

    // 0x140aa351e: mov rax, qword ptr [rbp - 0x18]
    rax = v4886;

    // 0x140aa3522: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3379;

    // 0x140aa3550: mov r8, qword ptr [rbp - 0x48]
    r8 = v3261;

    // 0x140aa3564: mov rax, r12
    rax = v9541;

    // 0x140aa3567: sub rax, rcx
    rax = v9566;

    // 0x140aa356a: add r10, rax
    r10 = v9558;

    // 0x140aa356d: mov r11, qword ptr [rbp - 0x60]
    r11 = v6886;

    // 0x140aa3571: imul r10, r11
    r10 = v9576;

    // 0x140aa3583: mov r13, qword ptr [rbp - 0x118]
    r13 = v3069;

    // 0x140aa358a: sub r13, rcx
    r13 = v9596;

    // 0x140aa3590: add r13, r12
    r13 = v9606;

    // 0x140aa3596: add r12, rsi
    r12 = v9622;

    // 0x140aa35a3: mov rsi, qword ptr [rbp - 8]
    rsi = v7078;

    // 0x140aa35ab: sub rax, r12
    rax = v9646;

    // 0x140aa35ae: add rax, qword ptr [rbp - 0x170]
    rax = v9660;

    // 0x140aa35b5: add r9, rcx
    r9 = v9527;

    // 0x140aa35b8: add r9, r10
    r9 = v9586;

    // 0x140aa35bb: sub r13, r12
    r13 = v9614;

    // 0x140aa35be: add r9, r12
    r9 = v9684;

    // 0x140aa35c1: imul rax, r14
    rax = t229;

    // 0x140aa35c5: sub r13, rax
    r13 = t230;

    // 0x140aa35c8: add r9, rax
    r9 = t231;

    // 0x140aa35cf: add r9, r13
    r9 = v9720;

    // 0x140aa35df: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4601;

    // 0x140aa35e6: sub rdx, rax
    rdx = t232;

    // 0x140aa35f3: add rdx, rcx
    rdx = t233;

    // 0x140aa35f6: imul rdx, rbx
    rdx = t234;

    // 0x140aa35fa: mov r12, qword ptr [rbp - 0x160]
    r12 = v4614;

    // 0x140aa3601: sub r12, rax
    r12 = t235;

    // 0x140aa3604: add r12, rcx
    r12 = t236;

    // 0x140aa3614: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3643;

    // 0x140aa361e: mov r13, qword ptr [rbp - 0x18]
    r13 = v4886;

    // 0x140aa3622: or rsi, r13
    rsi = v9811;

    // 0x140aa3629: mov r10, rsi
    r10 = v9813;

    // 0x140aa362c: mov r8, r11
    r8 = v9584;

    // 0x140aa3632: imul r10, r12
    r10 = v9783;

    // 0x140aa3636: sub rcx, r10
    rcx = t237;

    // 0x140aa3643: add rsi, rcx
    rsi = t238;

    // 0x140aa3646: add rdx, rbx
    rdx = t239;

    // 0x140aa3649: sub r12, r10
    r12 = t240;

    // 0x140aa364c: add r10, rbx
    r10 = t241;

    // 0x140aa364f: imul rsi, r14
    rsi = t242;

    // 0x140aa3653: sub r12, rsi
    r12 = t243;

    // 0x140aa3656: add r10, rsi
    r10 = t244;

    // 0x140aa365d: mov r11, rdi
    r11 = v9500;

    // 0x140aa3660: add r10, r12
    r10 = v9900;

    // 0x140aa3663: mov rax, qword ptr [rbp - 0xa8]
    rax = v7014;

    // 0x140aa3671: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8897;

    // 0x140aa3678: or rdi, qword ptr [rbp - 0x38]
    rdi = v9931;

    // 0x140aa3683: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x140aa368a: mov rax, qword ptr [rbp - 0x20]
    rax = v8095;

    // 0x140aa3692: mov rax, qword ptr [rbp - 0x130]
    rax = v8302;

    // 0x140aa36a3: mov rax, qword ptr [rbp - 0xd8]
    rax = v9266;

    // 0x140aa36af: mov rax, qword ptr [rbp - 0x120]
    rax = v9048;

    // 0x140aa36bb: mov rax, qword ptr [rbp - 0x78]
    rax = v9125;

    // 0x140aa36c7: mov rax, qword ptr [rbp - 0x40]
    rax = v9506;

    // 0x140aa370e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2792;

    // 0x140aa3715: mov rax, qword ptr [rbp - 0xd0]
    rax = v4761;

    // 0x140aa371c: sub r9, rax
    r9 = t245;

    // 0x140aa371f: add r9, rsi
    r9 = t246;

    // 0x140aa3722: mov rsi, r9
    rsi = v10100;

    // 0x140aa372f: add r9, rsi
    r9 = t247;

    // 0x140aa3736: add r9, rax
    r9 = v10090;

    // 0x140aa3739: mov r11, r13
    r11 = v9811;

    // 0x140aa373c: mov r13, qword ptr [rbp - 0x178]
    r13 = v4668;

    // 0x140aa3743: imul r11, r13
    r11 = v10134;

    // 0x140aa3751: imul r10, r11
    r10 = t248;

    // 0x140aa3755: mov r15, r10
    r15 = v10142;

    // 0x140aa3758: sub r15, r13
    r15 = t249;

    // 0x140aa375b: add rax, r15
    rax = t250;

    // 0x140aa375e: imul rax, r8
    rax = v10156;

    // 0x140aa376c: imul rsi, r13
    rsi = t251;

    // 0x140aa3770: sub r10, rax
    r10 = t252;

    // 0x140aa3773: add r10, rsi
    r10 = t253;

    // 0x140aa3776: sub r15, rax
    r15 = t254;

    // 0x140aa3779: add r15, qword ptr [rbp - 0x68]
    r15 = v10190;

    // 0x140aa3783: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8136;

    // 0x140aa378f: mov r8, qword ptr [rbp - 8]
    r8 = v7078;

    // 0x140aa3797: sub r15, r10
    r15 = v10198;

    // 0x140aa379a: imul r15, rdi
    r15 = t255;

    // 0x140aa379e: or rdi, rsi
    rdi = v9933;

    // 0x140aa37a5: add rdx, qword ptr [rbp - 0xc8]
    rdx = v6603;

    // 0x140aa37be: imul rdx, rdi
    rdx = t256;

    // 0x140aa37cc: add rdi, rdx
    rdi = t257;

    // 0x140aa37df: or r14, rsi
    r14 = v8209;

    // 0x140aa37f0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4653;

    // 0x140aa37f7: imul rsi, rcx
    rsi = t258;

    // 0x140aa37fb: imul r14, rcx
    r14 = t259;

    // 0x140aa380d: imul rbx, r14
    rbx = t260;

    // 0x140aa3811: add rbx, rsi
    rbx = t261;

    // 0x140aa3814: imul rcx, rdi
    rcx = t262;

    // 0x140aa3818: add rcx, qword ptr [rbp - 0x90]
    rcx = t263;

    // 0x140aa381f: imul r14, rdx
    r14 = t264;

    // 0x140aa3823: add r14, rcx
    r14 = t265;

    // 0x140aa382b: add r14, rbx
    r14 = v10332;

    // 0x140aa3848: imul rcx, r11
    rcx = t266;

    // 0x140aa384c: add rcx, r13
    rcx = t267;

    // 0x140aa384f: add rcx, rax
    rcx = t268;

    // 0x140aa3852: add rcx, r10
    rcx = v10412;

    // 0x140aa3855: add rcx, r15
    rcx = t269;

    // 0x140aa386a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4510;

    // 0x140aa3874: imul rcx, qword ptr [rbp - 0x70]
    rcx = v10451;

    // 0x140aa38b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6645;

    // 0x140aa38b9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7107;

    // 0x140aa38d0: mov rdx, rcx
    rdx = v10540;

    // 0x140aa38e4: add rcx, rax
    rcx = v10552;

    // 0x140aa38f1: mov rax, qword ptr [rbp - 0x18]
    rax = v4886;

    // 0x140aa38f5: imul rdx, rax
    rdx = v10572;

    // 0x140aa390e: imul rcx, qword ptr [rbp - 0x60]
    rcx = v10593;

    // 0x140aa391d: imul rax, rsi
    rax = v10605;

    // 0x140aa392b: sub rdx, rsi
    rdx = v10611;

    // 0x140aa393b: imul rdi, qword ptr [rbp - 0x88]
    rdi = v10641;

    // 0x140aa3953: imul r8, qword ptr [rbp - 0x28]
    r8 = t270;

    // 0x140aa3958: sub rdx, r8
    rdx = t271;

    // 0x140aa3965: add r9, rdx
    r9 = t272;

    // 0x140aa396d: sub rdx, r9
    rdx = v10675;

    // 0x140aa397a: add r10, rdx
    r10 = t273;

    // 0x140aa398c: add rax, rsi
    rax = v10727;

    // 0x140aa3992: add rax, r8
    rax = t274;

    // 0x140aa3995: add rax, r9
    rax = v10751;

    // 0x140aa3998: add rax, r10
    rax = v10759;

    // 0x140aa399b: add rax, qword ptr [rbp - 0x20]
    rax = t275;

    // 0x140aa39a9: add rcx, rax
    rcx = t276;

    // 0x140aa39b3: pop rbp
    rbp = v2057;

    // 0x140417be5: mov rsp, r12
    rsp = v9947;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9962;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8887;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9986;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9999;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10012;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10025;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9732;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9864;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9914;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10253;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10288;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10368;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10124;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10428;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10825;

    // 0x14014ff7b: mov rax, rcx
    rax = v10819;

    // 0x14014ff88: mov r10, rsi
    r10 = v10953;

    // 0x14014ff8b: imul r10, r8
    r10 = t277;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10961;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t278;

    // 0x14014ff96: mov rcx, r10
    rcx = v10961;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t279;

    // 0x14014ff9d: shr rbx, cl
    rbx = t280;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10875;

    // 0x14014ffa3: xor rbx, r10
    rbx = t281;

    // 0x14014ffa6: imul rbx, r8
    rbx = t282;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t283;

    // 0x14014ffad: shl rax, 0x30
    rax = t284;

    // 0x14014ffb1: or rax, r9
    rax = t285;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t286;

    // 0x14014ffc9: neg rcx
    rcx = t287;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t288;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t289;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t290;

    // 0x14014fff8: imul rdx, rbx
    rdx = t291;

    // 0x140150003: sub r9, rdx
    r9 = t292;

    // 0x140150006: mov rdx, rax
    rdx = v11017;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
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
    *(uint8_t*)0x7fff001fee77 = t300;
    *(uint8_t*)0x7fff001fee76 = t301;
    *(uint8_t*)0x7fff001fee75 = t302;
    *(uint8_t*)0x7fff001fee74 = t303;
    *(uint8_t*)0x7fff001fee73 = t304;
    *(uint8_t*)0x7fff001fee72 = t305;
    *(uint8_t*)0x7fff001fee71 = t306;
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
    *(uint8_t*)0x7fff001fee97 = t307;
    *(uint8_t*)0x7fff001fee96 = t308;
    *(uint8_t*)0x7fff001fee95 = t309;
    *(uint8_t*)0x7fff001fee94 = t310;
    *(uint8_t*)0x7fff001fee93 = t311;
    *(uint8_t*)0x7fff001fee92 = t312;
    *(uint8_t*)0x7fff001fee91 = t313;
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
    *(uint8_t*)0x7fff001feecf = t314;
    *(uint8_t*)0x7fff001feece = t315;
    *(uint8_t*)0x7fff001feecd = t316;
    *(uint8_t*)0x7fff001feecc = t317;
    *(uint8_t*)0x7fff001feecb = t318;
    *(uint8_t*)0x7fff001feeca = t319;
    *(uint8_t*)0x7fff001feec9 = t320;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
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
    *(uint8_t*)0x7fff001fef2f = t328;
    *(uint8_t*)0x7fff001fef2e = t329;
    *(uint8_t*)0x7fff001fef2d = t330;
    *(uint8_t*)0x7fff001fef2c = t331;
    *(uint8_t*)0x7fff001fef2b = t332;
    *(uint8_t*)0x7fff001fef2a = t333;
    *(uint8_t*)0x7fff001fef29 = t334;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t335;
    *(uint8_t*)0x7fff001fef3e = t336;
    *(uint8_t*)0x7fff001fef3d = t337;
    *(uint8_t*)0x7fff001fef3c = t338;
    *(uint8_t*)0x7fff001fef3b = t339;
    *(uint8_t*)0x7fff001fef3a = t340;
    *(uint8_t*)0x7fff001fef39 = t341;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t342;
    *(uint8_t*)0x7fff001fef46 = t343;
    *(uint8_t*)0x7fff001fef45 = t344;
    *(uint8_t*)0x7fff001fef44 = t345;
    *(uint8_t*)0x7fff001fef43 = t346;
    *(uint8_t*)0x7fff001fef42 = t347;
    *(uint8_t*)0x7fff001fef41 = t348;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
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
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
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

    // 0x140480fb3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141838beb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141838bfc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa2062: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa2089: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfcc34a6e99f62192;

    // 0x140aa20a7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140aa2171: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2841;

    // 0x140aa21a2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x32;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0x7a;
    *(uint8_t*)0x7fff001fed1a = 0xc7;
    *(uint8_t*)0x7fff001fed19 = 0x68;
    *(uint64_t*)0x7fff001fed18 = v3069;

    // 0x140aa21c3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3101;

    // 0x140aa21cb: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3120;

    // 0x140aa21d3: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3135;

    // 0x140aa21db: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3150;

    // 0x140aa21e6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3165;

    // 0x140aa21ee: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3180;

    // 0x140aa21f6: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3195;

    // 0x140aa21fe: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3210;

    // 0x140aa220d: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3235;

    // 0x140aa2223: cmp r8, rax
    *(bytes<0>*)<sym> = 0x179ea64445a4cc44;

    // 0x140aa2229: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x140aa225c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3315;

    // 0x140aa229a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3379;

    // 0x140aa22bb: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3416;

    // 0x140aa22c6: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3435;

    // 0x140aa2333: cmp r9, rdx
    *(bytes<0>*)<sym> = v3569;

    // 0x140aa233f: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa2362: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0x93;
    *(uint8_t*)0x7fff001fecad = 0x88;
    *(uint8_t*)0x7fff001fecac = 0x48;
    *(uint8_t*)0x7fff001fecab = 0xcb;
    *(uint8_t*)0x7fff001fecaa = 0xd5;
    *(uint8_t*)0x7fff001feca9 = 0x31;
    *(uint64_t*)0x7fff001feca8 = v3643;

    // 0x140aa23a1: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffebfffc23d;

    // 0x140aa2430: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140aa2497: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd4fbdc0a40bbce2;

    // 0x140aa24a8: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4043;

    // 0x140aa24b6: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0xc8;
    *(uint8_t*)0x7fff001fecce = 0xaa;
    *(uint8_t*)0x7fff001feccd = 0x9c;
    *(uint8_t*)0x7fff001feccc = 0xcf;
    *(uint8_t*)0x7fff001feccb = 0x4a;
    *(uint8_t*)0x7fff001fecca = 0xfe;
    *(uint8_t*)0x7fff001fecc9 = 0x68;
    *(uint64_t*)0x7fff001fecc8 = v3634;

    // 0x140aa24c3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3450;

    // 0x140aa24d1: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4110;

    // 0x140aa2502: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0xb6;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint8_t*)0x7fff001fedec = 0x8;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0x9a;
    *(uint64_t*)0x7fff001fede8 = v3261;

    // 0x140aa2560: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4216;

    // 0x140aa25c6: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4312;

    // 0x140aa25e1: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4423;

    // 0x140aa25ec: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v4442;

    // 0x140aa262e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x23;
    *(uint8_t*)0x7fff001fed26 = 0x43;
    *(uint8_t*)0x7fff001fed25 = 0x99;
    *(uint8_t*)0x7fff001fed24 = 0x75;
    *(uint8_t*)0x7fff001fed23 = 0xbc;
    *(uint8_t*)0x7fff001fed22 = 0xdc;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v4510;

    // 0x140aa263a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t377;
    *(uint8_t*)0x7fff001fedbe = t378;
    *(uint8_t*)0x7fff001fedbd = t379;
    *(uint8_t*)0x7fff001fedbc = t380;
    *(uint8_t*)0x7fff001fedbb = t381;
    *(uint8_t*)0x7fff001fedba = t382;
    *(uint8_t*)0x7fff001fedb9 = t383;
    *(uint64_t*)0x7fff001fedb8 = v4523;

    // 0x140aa2643: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v4536;

    // 0x140aa264f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4549;

    // 0x140aa265b: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t391;
    *(uint8_t*)0x7fff001fece6 = t392;
    *(uint8_t*)0x7fff001fece5 = t393;
    *(uint8_t*)0x7fff001fece4 = t394;
    *(uint8_t*)0x7fff001fece3 = t395;
    *(uint8_t*)0x7fff001fece2 = t396;
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint64_t*)0x7fff001fece0 = v4562;

    // 0x140aa266a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t398;
    *(uint8_t*)0x7fff001fecee = t399;
    *(uint8_t*)0x7fff001feced = t400;
    *(uint8_t*)0x7fff001fecec = t401;
    *(uint8_t*)0x7fff001feceb = t402;
    *(uint8_t*)0x7fff001fecea = t403;
    *(uint8_t*)0x7fff001fece9 = t404;
    *(uint64_t*)0x7fff001fece8 = v4575;

    // 0x140aa2679: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t405;
    *(uint8_t*)0x7fff001fed46 = t406;
    *(uint8_t*)0x7fff001fed45 = t407;
    *(uint8_t*)0x7fff001fed44 = t408;
    *(uint8_t*)0x7fff001fed43 = t409;
    *(uint8_t*)0x7fff001fed42 = t410;
    *(uint8_t*)0x7fff001fed41 = t411;
    *(uint64_t*)0x7fff001fed40 = v4588;

    // 0x140aa2688: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t412;
    *(uint8_t*)0x7fff001fecde = t413;
    *(uint8_t*)0x7fff001fecdd = t414;
    *(uint8_t*)0x7fff001fecdc = t415;
    *(uint8_t*)0x7fff001fecdb = t416;
    *(uint8_t*)0x7fff001fecda = t417;
    *(uint8_t*)0x7fff001fecd9 = t418;
    *(uint64_t*)0x7fff001fecd8 = v4601;

    // 0x140aa2697: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t419;
    *(uint8_t*)0x7fff001fecd6 = t420;
    *(uint8_t*)0x7fff001fecd5 = t421;
    *(uint8_t*)0x7fff001fecd4 = t422;
    *(uint8_t*)0x7fff001fecd3 = t423;
    *(uint8_t*)0x7fff001fecd2 = t424;
    *(uint8_t*)0x7fff001fecd1 = t425;
    *(uint64_t*)0x7fff001fecd0 = v4614;

    // 0x140aa26a6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4627;

    // 0x140aa26b5: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4640;

    // 0x140aa26c4: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t426;
    *(uint8_t*)0x7fff001fed2e = t427;
    *(uint8_t*)0x7fff001fed2d = t428;
    *(uint8_t*)0x7fff001fed2c = t429;
    *(uint8_t*)0x7fff001fed2b = t430;
    *(uint8_t*)0x7fff001fed2a = t431;
    *(uint8_t*)0x7fff001fed29 = t432;
    *(uint64_t*)0x7fff001fed28 = v4653;

    // 0x140aa26db: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t433;
    *(uint8_t*)0x7fff001fecbe = t434;
    *(uint8_t*)0x7fff001fecbd = t435;
    *(uint8_t*)0x7fff001fecbc = t436;
    *(uint8_t*)0x7fff001fecbb = t437;
    *(uint8_t*)0x7fff001fecba = t438;
    *(uint8_t*)0x7fff001fecb9 = t439;
    *(uint64_t*)0x7fff001fecb8 = v4668;

    // 0x140aa26ea: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001fedb7 = t419;
    *(uint8_t*)0x7fff001fedb6 = t420;
    *(uint8_t*)0x7fff001fedb5 = t421;
    *(uint8_t*)0x7fff001fedb4 = t422;
    *(uint8_t*)0x7fff001fedb3 = t423;
    *(uint8_t*)0x7fff001fedb2 = t424;
    *(uint8_t*)0x7fff001fedb1 = t425;
    *(uint64_t*)0x7fff001fedb0 = v4614;

    // 0x140aa26f2: mov qword ptr [r12 + rcx], rdi
    *(uint8_t*)0x7fff001fedb7 = t391;
    *(uint8_t*)0x7fff001fedb6 = t392;
    *(uint8_t*)0x7fff001fedb5 = t393;
    *(uint8_t*)0x7fff001fedb4 = t394;
    *(uint8_t*)0x7fff001fedb3 = t395;
    *(uint8_t*)0x7fff001fedb2 = t396;
    *(uint8_t*)0x7fff001fedb1 = t397;
    *(uint64_t*)0x7fff001fedb0 = v4562;

    // 0x140aa26fd: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fedb7 = t412;
    *(uint8_t*)0x7fff001fedb6 = t413;
    *(uint8_t*)0x7fff001fedb5 = t414;
    *(uint8_t*)0x7fff001fedb4 = t415;
    *(uint8_t*)0x7fff001fedb3 = t416;
    *(uint8_t*)0x7fff001fedb2 = t417;
    *(uint8_t*)0x7fff001fedb1 = t418;
    *(uint64_t*)0x7fff001fedb0 = v4601;

    // 0x140aa2705: mov qword ptr [rsi + rcx], r10
    *(uint64_t*)0x7fff001fedb0 = v4549;

    // 0x140aa270d: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fedb7 = t398;
    *(uint8_t*)0x7fff001fedb6 = t399;
    *(uint8_t*)0x7fff001fedb5 = t400;
    *(uint8_t*)0x7fff001fedb4 = t401;
    *(uint8_t*)0x7fff001fedb3 = t402;
    *(uint8_t*)0x7fff001fedb2 = t403;
    *(uint8_t*)0x7fff001fedb1 = t404;
    *(uint64_t*)0x7fff001fedb0 = v4575;

    // 0x140aa2715: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v4666;

    // 0x140aa2720: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fedb7 = t426;
    *(uint8_t*)0x7fff001fedb6 = t427;
    *(uint8_t*)0x7fff001fedb5 = t428;
    *(uint8_t*)0x7fff001fedb4 = t429;
    *(uint8_t*)0x7fff001fedb3 = t430;
    *(uint8_t*)0x7fff001fedb2 = t431;
    *(uint8_t*)0x7fff001fedb1 = t432;
    *(uint64_t*)0x7fff001fedb0 = v4653;

    // 0x140aa2758: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0xf0;
    *(uint8_t*)0x7fff001fedb5 = 0x52;
    *(uint8_t*)0x7fff001fedb4 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v4820;

    // 0x140aa2774: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff077 = 0xc8;
    *(uint8_t*)0x7fff001ff076 = 0xaa;
    *(uint8_t*)0x7fff001ff075 = 0x9c;
    *(uint8_t*)0x7fff001ff074 = 0xcf;
    *(uint8_t*)0x7fff001ff073 = 0x4a;
    *(uint8_t*)0x7fff001ff072 = 0xfe;
    *(uint8_t*)0x7fff001ff071 = 0x68;
    *(uint64_t*)0x7fff001ff070 = v4841;

    // 0x140aa278c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa2799: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4886;

    // 0x140aa27af: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x55556de9a83d64ff;

    // 0x140aa27c5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x55556de9a83d6500;

    // 0x140aa27d0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4938;

    // 0x140aa2852: mov ecx, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x140aa2855: and ecx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x140aa2857: lea r15d, [r10 + 0x1c]
    *(bytes<0>*)<sym> = t449;

    // 0x140aa285b: and r15d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x140aa2861: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t451;
    *(uint8_t*)0x7fff001fed66 = t452;
    *(uint8_t*)0x7fff001fed65 = t453;
    *(uint8_t*)0x7fff001fed64 = t454;
    *(uint8_t*)0x7fff001fed63 = t455;
    *(uint8_t*)0x7fff001fed62 = t456;
    *(uint8_t*)0x7fff001fed61 = t457;
    *(uint64_t*)0x7fff001fed60 = v4761;

    // 0x140aa286c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t458;
    *(uint8_t*)0x7fff001fee0e = t459;
    *(uint8_t*)0x7fff001fee0d = t460;
    *(uint8_t*)0x7fff001fee0c = t461;
    *(uint8_t*)0x7fff001fee0b = t462;
    *(uint8_t*)0x7fff001fee0a = t463;
    *(uint8_t*)0x7fff001fee09 = t464;
    *(uint64_t*)0x7fff001fee08 = v5156;

    // 0x140aa2870: mov edx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x140aa2872: and edx, esi
    *(bytes<0>*)<sym> = t466;

    // 0x140aa287a: cmp r15d, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x140aa287d: mov ecx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x140aa287f: adc ecx, 0
    *(bytes<0>*)<sym> = t468;

    // 0x140aa288b: and esi, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x140aa2892: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t470;
    *(uint8_t*)0x7fff001fee16 = t471;
    *(uint8_t*)0x7fff001fee15 = t472;
    *(uint8_t*)0x7fff001fee14 = t473;
    *(uint8_t*)0x7fff001fee13 = t474;
    *(uint8_t*)0x7fff001fee12 = t475;
    *(uint8_t*)0x7fff001fee11 = t476;
    *(uint64_t*)0x7fff001fee10 = v5231;

    // 0x140aa2896: cmp esi, edx
    *(bytes<0>*)<sym> = t477;

    // 0x140aa28aa: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5261;

    // 0x140aa28bc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5276;

    // 0x140aa28c0: mov eax, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x140aa28c7: movzx eax, ax
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x140aa28ec: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5346;

    // 0x140aa28f4: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t481;
    *(uint8_t*)0x7fff001fede6 = t482;
    *(uint8_t*)0x7fff001fede5 = t483;
    *(uint8_t*)0x7fff001fede4 = t484;
    *(uint8_t*)0x7fff001fede3 = t485;
    *(uint8_t*)0x7fff001fede2 = t486;
    *(uint8_t*)0x7fff001fede1 = t487;
    *(uint64_t*)0x7fff001fede0 = v5359;

    // 0x140aa2945: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa294e: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa297c: cmp r13w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa2986: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa2994: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa299f: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa29d9: lea esi, [rax + 0x20]
    *(bytes<0>*)<sym> = t488;

    // 0x140aa29e1: and esi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x140aa29e5: cmp esi, 0x20
    *(bytes<0>*)<sym> = t490;

    // 0x140aa29ef: add edx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x140aa29fd: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t492;

    // 0x140aa2a06: and ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140aa2a08: add ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t494;

    // 0x140aa2a2f: imul eax, dword ptr [rbp - 0xf0], 0xb86b31df
    *(bytes<0>*)<sym> = t495;

    // 0x140aa2a3c: and r10d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x140aa2a3f: lea r15d, [r8 + rax]
    *(bytes<0>*)<sym> = t497;

    // 0x140aa2a46: sub r15d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x140aa2a49: sub r15d, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x140aa2a52: and edx, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x140aa2a55: and r15d, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x140aa2a67: shr ebx, 0xc
    *(bytes<0>*)<sym> = t502;

    // 0x140aa2a6a: add r9d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x140aa2a70: shr r11d, 0xb
    *(bytes<0>*)<sym> = t504;

    // 0x140aa2a77: cmp cx, dx
    *(bytes<0>*)<sym> = t505;

    // 0x140aa2a80: cmp r15w, dx
    *(bytes<0>*)<sym> = t506;

    // 0x140aa2a87: add r9d, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x140aa2a8d: and edx, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x140aa2a90: sub r9d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140aa2a93: sub r9d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x140aa2a96: and r12d, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x140aa2a99: shl r9d, 0xc
    *(bytes<0>*)<sym> = t512;

    // 0x140aa2a9d: or r9d, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x140aa2aa4: shr eax, 0x18
    *(bytes<0>*)<sym> = t514;

    // 0x140aa2aa7: shr r10d, 0x17
    *(bytes<0>*)<sym> = t515;

    // 0x140aa2aab: cmp r13w, dx
    *(bytes<0>*)<sym> = t516;

    // 0x140aa2ab3: add ebx, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x140aa2ab6: test ebx, 0xfff
    *(bytes<0>*)<sym> = t518;

    // 0x140aa2ac5: cmp r12w, dx
    *(bytes<0>*)<sym> = t519;

    // 0x140aa2acc: add r11d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x140aa2acf: neg r11d
    *(bytes<0>*)<sym> = t521;

    // 0x140aa2ad2: test r11d, 0xfff
    *(bytes<0>*)<sym> = t522;

    // 0x140aa2af0: and r9d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x140aa2af3: movzx eax, al
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x140aa2af6: shl eax, 0x18
    *(bytes<0>*)<sym> = t526;

    // 0x140aa2af9: or r9d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140aa2afc: mov dword ptr [rdi + rsi], r9d
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint32_t*)0x7fff001fedb0 = v6251;

    // 0x140aa2b6f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v6377;

    // 0x140aa2c22: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v6565;

    // 0x140aa2c77: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xd3;
    *(uint8_t*)0x7fff001fedde = 0xc5;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0x1e;
    *(uint8_t*)0x7fff001feddb = 0x26;
    *(uint8_t*)0x7fff001fedda = 0x52;
    *(uint8_t*)0x7fff001fedd9 = 0xa5;
    *(uint64_t*)0x7fff001fedd8 = v6645;

    // 0x140aa2ce6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xdd;
    *(uint8_t*)0x7fff001fed7e = 0x20;
    *(uint8_t*)0x7fff001fed7d = 0xa1;
    *(uint8_t*)0x7fff001fed7c = 0xb2;
    *(uint8_t*)0x7fff001fed7b = 0x27;
    *(uint8_t*)0x7fff001fed7a = 0xb2;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint64_t*)0x7fff001fed78 = v6776;

    // 0x140aa2d07: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x9d;
    *(uint8_t*)0x7fff001fed76 = 0xc7;
    *(uint8_t*)0x7fff001fed75 = 0x9;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint8_t*)0x7fff001fed73 = 0xb7;
    *(uint8_t*)0x7fff001fed72 = 0xd7;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v6816;

    // 0x140aa2d12: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6836;

    // 0x140aa2d45: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6886;

    // 0x140aa2d6d: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6603;

    // 0x140aa2dab: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0x5b;
    *(uint8_t*)0x7fff001fed8d = 0x3;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0x23;
    *(uint8_t*)0x7fff001fed8a = 0xc2;
    *(uint8_t*)0x7fff001fed89 = 0xba;
    *(uint64_t*)0x7fff001fed88 = v7014;

    // 0x140aa2de4: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7078;

    // 0x140aa2df2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x13;
    *(uint8_t*)0x7fff001fede6 = 0x52;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0xdf;
    *(uint8_t*)0x7fff001fede3 = 0xd1;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0xd5;
    *(uint64_t*)0x7fff001fede0 = v7107;

    // 0x140aa2ee0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7385;

    // 0x140aa2f30: cmp r11, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x140aa2f3c: movzx ecx, bl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x140aa2f3f: and edi, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x140aa2f44: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t535;
    *(uint8_t*)0x7fff001fee0e = t536;
    *(uint8_t*)0x7fff001fee0d = t537;
    *(uint8_t*)0x7fff001fee0c = t538;
    *(uint8_t*)0x7fff001fee0b = t539;
    *(uint8_t*)0x7fff001fee0a = t540;
    *(uint8_t*)0x7fff001fee09 = t541;
    *(uint64_t*)0x7fff001fee08 = v7497;

    // 0x140aa3059: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7831;

    // 0x140aa30a6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5974e958b79d8384;

    // 0x140aa311c: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7985;

    // 0x140aa3123: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t542;
    *(uint8_t*)0x7fff001fee16 = t543;
    *(uint8_t*)0x7fff001fee15 = t544;
    *(uint8_t*)0x7fff001fee14 = t545;
    *(uint8_t*)0x7fff001fee13 = t546;
    *(uint8_t*)0x7fff001fee12 = t547;
    *(uint8_t*)0x7fff001fee11 = t548;
    *(uint64_t*)0x7fff001fee10 = v8095;

    // 0x140aa3127: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t549;

    // 0x140aa3144: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8136;

    // 0x140aa31a9: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8278;

    // 0x140aa31b0: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t550;
    *(uint8_t*)0x7fff001fed06 = t551;
    *(uint8_t*)0x7fff001fed05 = t552;
    *(uint8_t*)0x7fff001fed04 = t553;
    *(uint8_t*)0x7fff001fed03 = t554;
    *(uint8_t*)0x7fff001fed02 = t555;
    *(uint8_t*)0x7fff001fed01 = t556;
    *(uint64_t*)0x7fff001fed00 = v8302;

    // 0x140aa31be: mov r10d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x140aa31c6: and r10d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x140aa31c9: mov eax, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x140aa31cc: and eax, 0xa10c0a
    *(bytes<0>*)<sym> = t559;

    // 0x140aa31d1: add eax, eax
    *(bytes<0>*)<sym> = t560;

    // 0x140aa31d3: lea r15d, [r8 + 0x2a10c0a]
    *(bytes<0>*)<sym> = t561;

    // 0x140aa31da: and r15d, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x140aa31dd: neg eax
    *(bytes<0>*)<sym> = t563;

    // 0x140aa31df: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t564;

    // 0x140aa31e3: add esi, 0x2a10c0a
    *(bytes<0>*)<sym> = t565;

    // 0x140aa31e9: and esi, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x140aa31f2: mov edi, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x140aa31f4: and edi, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x140aa3202: and r9d, 0x13cd423
    *(bytes<0>*)<sym> = t569;

    // 0x140aa320b: cmp esi, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x140aa3211: cmp r15d, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x140aa3214: adc ecx, 0x29e6a11
    *(bytes<0>*)<sym> = t572;

    // 0x140aa321d: sub r10d, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x140aa3220: sub r10d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x140aa322d: and r15d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x140aa3230: and ecx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x140aa3240: and r12d, 0x8a1
    *(bytes<0>*)<sym> = t577;

    // 0x140aa3249: cmp r15d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140aa324f: add r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x140aa3252: neg r9d
    *(bytes<0>*)<sym> = t580;

    // 0x140aa3258: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t581;

    // 0x140aa3263: and r15d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x140aa3266: or r15d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140aa3269: add r15d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x140aa326c: cmp ecx, edi
    *(bytes<0>*)<sym> = t585;

    // 0x140aa3273: sub r10d, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x140aa3283: add r10d, 0x450
    *(bytes<0>*)<sym> = t587;

    // 0x140aa32f3: and eax, 0x2f7d0cf
    *(bytes<0>*)<sym> = t588;

    // 0x140aa32f8: cmp r10, r9
    *(bytes<0>*)<sym> = t589;

    // 0x140aa32fb: adc r15d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x140aa3302: cmp r10, rdx
    *(bytes<0>*)<sym> = t591;

    // 0x140aa3305: sbb r15d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x140aa3308: add r15d, 0x57be867
    *(bytes<0>*)<sym> = t593;

    // 0x140aa3316: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v8841;

    // 0x140aa3334: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t601;
    *(uint8_t*)0x7fff001fed0e = t602;
    *(uint8_t*)0x7fff001fed0d = t603;
    *(uint8_t*)0x7fff001fed0c = t604;
    *(uint8_t*)0x7fff001fed0b = t605;
    *(uint8_t*)0x7fff001fed0a = t606;
    *(uint8_t*)0x7fff001fed09 = t607;
    *(uint64_t*)0x7fff001fed08 = v8897;

    // 0x140aa33d0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t608;
    *(uint8_t*)0x7fff001fed16 = t609;
    *(uint8_t*)0x7fff001fed15 = t610;
    *(uint8_t*)0x7fff001fed14 = t611;
    *(uint8_t*)0x7fff001fed13 = t612;
    *(uint8_t*)0x7fff001fed12 = t613;
    *(uint8_t*)0x7fff001fed11 = t614;
    *(uint64_t*)0x7fff001fed10 = v9048;

    // 0x140aa33fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t615;
    *(uint8_t*)0x7fff001fedbe = t616;
    *(uint8_t*)0x7fff001fedbd = t617;
    *(uint8_t*)0x7fff001fedbc = t618;
    *(uint8_t*)0x7fff001fedbb = t619;
    *(uint8_t*)0x7fff001fedba = t620;
    *(uint8_t*)0x7fff001fedb9 = t621;
    *(uint64_t*)0x7fff001fedb8 = v9125;

    // 0x140aa3475: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t622;
    *(uint8_t*)0x7fff001fed5e = t623;
    *(uint8_t*)0x7fff001fed5d = t624;
    *(uint8_t*)0x7fff001fed5c = t625;
    *(uint8_t*)0x7fff001fed5b = t626;
    *(uint8_t*)0x7fff001fed5a = t627;
    *(uint8_t*)0x7fff001fed59 = t628;
    *(uint64_t*)0x7fff001fed58 = v9266;

    // 0x140aa349d: or r13d, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x140aa34a0: cmp r10, rsi
    *(bytes<0>*)<sym> = v9296;

    // 0x140aa34a3: adc r12d, r11d
    *(bytes<0>*)<sym> = t630;

    // 0x140aa34a9: cmp r10, r9
    *(bytes<0>*)<sym> = v9296;

    // 0x140aa34ac: sbb r12d, r13d
    *(bytes<0>*)<sym> = t631;

    // 0x140aa34c4: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9372;

    // 0x140aa351a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t632;
    *(uint8_t*)0x7fff001fedf6 = t633;
    *(uint8_t*)0x7fff001fedf5 = t634;
    *(uint8_t*)0x7fff001fedf4 = t635;
    *(uint8_t*)0x7fff001fedf3 = t636;
    *(uint8_t*)0x7fff001fedf2 = t637;
    *(uint8_t*)0x7fff001fedf1 = t638;
    *(uint64_t*)0x7fff001fedf0 = v9506;

    // 0x140aa3625: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9813;

    // 0x140aa368e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t639;
    *(uint8_t*)0x7fff001fee46 = t640;
    *(uint8_t*)0x7fff001fee45 = t641;
    *(uint8_t*)0x7fff001fee44 = t642;
    *(uint8_t*)0x7fff001fee43 = t643;
    *(uint8_t*)0x7fff001fee42 = t644;
    *(uint8_t*)0x7fff001fee41 = t645;
    *(uint64_t*)0x7fff001fee40 = v9949;

    // 0x140aa3699: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t646;
    *(uint8_t*)0x7fff001fee4e = t647;
    *(uint8_t*)0x7fff001fee4d = t648;
    *(uint8_t*)0x7fff001fee4c = t649;
    *(uint8_t*)0x7fff001fee4b = t650;
    *(uint8_t*)0x7fff001fee4a = t651;
    *(uint8_t*)0x7fff001fee49 = t652;
    *(uint64_t*)0x7fff001fee48 = v9962;

    // 0x140aa369e: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t653;
    *(uint8_t*)0x7fff001fee76 = t654;
    *(uint8_t*)0x7fff001fee75 = t655;
    *(uint8_t*)0x7fff001fee74 = t656;
    *(uint8_t*)0x7fff001fee73 = t657;
    *(uint8_t*)0x7fff001fee72 = t658;
    *(uint8_t*)0x7fff001fee71 = t659;
    *(uint64_t*)0x7fff001fee70 = v8887;

    // 0x140aa36aa: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t660;
    *(uint8_t*)0x7fff001fee8e = t661;
    *(uint8_t*)0x7fff001fee8d = t662;
    *(uint8_t*)0x7fff001fee8c = t663;
    *(uint8_t*)0x7fff001fee8b = t664;
    *(uint8_t*)0x7fff001fee8a = t665;
    *(uint8_t*)0x7fff001fee89 = t666;
    *(uint64_t*)0x7fff001fee88 = v9986;

    // 0x140aa36b6: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t667;
    *(uint8_t*)0x7fff001fee96 = t668;
    *(uint8_t*)0x7fff001fee95 = t669;
    *(uint8_t*)0x7fff001fee94 = t670;
    *(uint8_t*)0x7fff001fee93 = t671;
    *(uint8_t*)0x7fff001fee92 = t672;
    *(uint8_t*)0x7fff001fee91 = t673;
    *(uint64_t*)0x7fff001fee90 = v9999;

    // 0x140aa36bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t674;
    *(uint8_t*)0x7fff001feece = t675;
    *(uint8_t*)0x7fff001feecd = t676;
    *(uint8_t*)0x7fff001feecc = t677;
    *(uint8_t*)0x7fff001feecb = t678;
    *(uint8_t*)0x7fff001feeca = t679;
    *(uint8_t*)0x7fff001feec9 = t680;
    *(uint64_t*)0x7fff001feec8 = v10012;

    // 0x140aa36cb: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v10025;

    // 0x140aa36d3: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t688;
    *(uint8_t*)0x7fff001fef36 = t689;
    *(uint8_t*)0x7fff001fef35 = t690;
    *(uint8_t*)0x7fff001fef34 = t691;
    *(uint8_t*)0x7fff001fef33 = t692;
    *(uint8_t*)0x7fff001fef32 = t693;
    *(uint8_t*)0x7fff001fef31 = t694;
    *(uint64_t*)0x7fff001fef30 = v9732;

    // 0x140aa36db: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t695;
    *(uint8_t*)0x7fff001fef3e = t696;
    *(uint8_t*)0x7fff001fef3d = t697;
    *(uint8_t*)0x7fff001fef3c = t698;
    *(uint8_t*)0x7fff001fef3b = t699;
    *(uint8_t*)0x7fff001fef3a = t700;
    *(uint8_t*)0x7fff001fef39 = t701;
    *(uint64_t*)0x7fff001fef38 = v9864;

    // 0x140aa36e3: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t702;
    *(uint8_t*)0x7fff001fef46 = t703;
    *(uint8_t*)0x7fff001fef45 = t704;
    *(uint8_t*)0x7fff001fef44 = t705;
    *(uint8_t*)0x7fff001fef43 = t706;
    *(uint8_t*)0x7fff001fef42 = t707;
    *(uint8_t*)0x7fff001fef41 = t708;
    *(uint64_t*)0x7fff001fef40 = v9914;

    // 0x140aa37ac: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10253;

    // 0x140aa37d7: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10288;

    // 0x140aa382e: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t709;
    *(uint8_t*)0x7fff001fef96 = t710;
    *(uint8_t*)0x7fff001fef95 = t711;
    *(uint8_t*)0x7fff001fef94 = t712;
    *(uint8_t*)0x7fff001fef93 = t713;
    *(uint8_t*)0x7fff001fef92 = t714;
    *(uint8_t*)0x7fff001fef91 = t715;
    *(uint64_t*)0x7fff001fef90 = v10368;

    // 0x140aa3836: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t716;
    *(uint8_t*)0x7fff001fef9e = t717;
    *(uint8_t*)0x7fff001fef9d = t718;
    *(uint8_t*)0x7fff001fef9c = t719;
    *(uint8_t*)0x7fff001fef9b = t720;
    *(uint8_t*)0x7fff001fef9a = t721;
    *(uint8_t*)0x7fff001fef99 = t722;
    *(uint64_t*)0x7fff001fef98 = v10124;

    // 0x140aa3858: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t723;
    *(uint8_t*)0x7fff001fefb6 = t724;
    *(uint8_t*)0x7fff001fefb5 = t725;
    *(uint8_t*)0x7fff001fefb4 = t726;
    *(uint8_t*)0x7fff001fefb3 = t727;
    *(uint8_t*)0x7fff001fefb2 = t728;
    *(uint8_t*)0x7fff001fefb1 = t729;
    *(uint64_t*)0x7fff001fefb0 = v10428;

    // 0x140aa3889: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10473;

    // 0x140aa389b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10492;

    // 0x140aa38ad: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10505;

    // 0x140aa38f9: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v10564;

    // 0x140417be8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140417bed;

    // 0x140417bf5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140417bf9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t730;
    *(uint8_t*)0x7fff001feff6 = t731;
    *(uint8_t*)0x7fff001feff5 = t732;
    *(uint8_t*)0x7fff001feff4 = t733;
    *(uint8_t*)0x7fff001feff3 = t734;
    *(uint8_t*)0x7fff001feff2 = t735;
    *(uint8_t*)0x7fff001feff1 = t736;
    *(uint64_t*)0x7fff001feff0 = v10831;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t737;
    *(uint8_t*)0x7fff001fefee = t738;
    *(uint8_t*)0x7fff001fefed = t739;
    *(uint8_t*)0x7fff001fefec = t740;
    *(uint8_t*)0x7fff001fefeb = t741;
    *(uint8_t*)0x7fff001fefea = t742;
    *(uint8_t*)0x7fff001fefe9 = t743;
    *(uint64_t*)0x7fff001fefe8 = v10839;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t744;
    *(uint8_t*)0x7fff001fefe6 = t745;
    *(uint8_t*)0x7fff001fefe5 = t746;
    *(uint8_t*)0x7fff001fefe4 = t747;
    *(uint8_t*)0x7fff001fefe3 = t748;
    *(uint8_t*)0x7fff001fefe2 = t749;
    *(uint8_t*)0x7fff001fefe1 = t750;
    *(uint64_t*)0x7fff001fefe0 = v10871;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v10869;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;
```
