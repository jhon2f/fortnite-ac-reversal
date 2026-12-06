# Devirtualized pseudocode — chain driver_1403d2201

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2201` |
| seed | `0xfce101eb40bdd733` |
| insns_emulated | `4000` |
| expected_insns | `1762` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1691 |
| raw mem_writes | 5851 |
| stmts after lifting | 3344 |
| constant-only writes before fold | 1995 |
| constant-only writes after fold  | 1995 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1383 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256ca
```

## CSE common sub-expressions

```
    t1 = (v3389 >> 0x26)
    t2 = (v3436 & v3434)
    t3 = (v5816 * v5818)
    t4 = (v5888 - v5858)
    t5 = -(v5858)
    t6 = (v5824 - v5922)
    t7 = (v5944 + v5988)
    t8 = (v5960 - v5988)
    t9 = (v6017 + v5992)
   t10 = (v6049 - v6051)
   t11 = concat(extract<63:8>(v5992), 0x0)
   t12 = concat(extract<63:8>(v5922), 0xd6)
   t13 = (v6127 + v6051)
   t14 = (v6164 & v6162)
   t15 = (v6152 & v6162)
   t16 = (v6141 >> 0x23)
   t17 = zext<?>(v6198)
   t18 = zext<?>(v6214)
   t19 = zext<?>(v6238)
   t20 = (v6239 << 0x23)
   t21 = zext<?>(v6263)
   t22 = zext<?>(v6273)
   t23 = (v6286 - v6254)
   t24 = zext<?>(v6324)
   t25 = zext<?>(v6327)
   t26 = zext<?>(v6335)
   t27 = (v6357 >> 0x17)
   t28 = zext<?>(v6366)
   t29 = zext<?>(v6369)
   t30 = zext<?>(v6377)
   t31 = zext<?>(v6380)
   t32 = concat(0x0, (((~(v6414) & ~(v6418)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v6432)
   t34 = zext<?>(v6448)
   t35 = zext<?>(v6457)
   t36 = (v6449 << 0x17)
   t37 = (v6479 >> 0x2e)
   t38 = zext<?>(v6521)
   t39 = concat(0x0, (((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v6640)
   t41 = zext<?>(v6649)
   t42 = concat(0x0, ((v6670 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v6674)
   t44 = zext<?>(v6682)
   t45 = zext<?>(v6690)
   t46 = zext<?>(v6701)
   t47 = zext<?>(v6718)
   t48 = (v6729 & v6472)
   t49 = (v6727 << 0x2e)
   t50 = (v6731 - v6254)
   t51 = (v6745 - v6753)
   t52 = (v6755 + v6738)
   t53 = (v6753 + v6254)
   t54 = (v6773 - v6753)
   t55 = (v6771 + v6785)
   t56 = (v6775 - v6785)
   t57 = (v6807 + v6789)
   t58 = (v7137 - v7129)
   t59 = (v7181 - v7177)
   t60 = (v8875 ^ v8873)
   t61 = (v8879 * v8873)
   t62 = (v8890 >> 0x3c)
   t63 = (v8899 >> 0x20)
   t64 = (v8901 >> (zext<64>(extract<7:0>(v8892)) & 0x3f))
   t65 = (v8917 ^ v8915)
   t66 = (v8919 * v8915)
   t67 = (v8930 >> 0x3c)
   t68 = (v8939 >> 0x20)
   t69 = (v8941 >> (zext<64>(extract<7:0>(v8932)) & 0x3f))
   t70 = (v8908 ^ v8886)
   t71 = (v8955 * v8873)
   t72 = (v8948 ^ v8926)
   t73 = (v8966 * v8915)
   t74 = (v8973 ^ v8962)
   t75 = (v8984 + v8977)
   t76 = (v8996 ^ v8994)
   t77 = (v8998 * v8994)
   t78 = (v9009 >> 0x3c)
   t79 = (v9018 >> 0x20)
   t80 = (v9020 >> (zext<64>(extract<7:0>(v9011)) & 0x3f))
   t81 = (v9027 ^ v9005)
   t82 = (v9034 * v8994)
   t83 = (v9041 ^ v8962)
   t84 = (v9052 ^ v9045)
   t85 = (v9063 ^ v9061)
   t86 = (v9076 * v9061)
   t87 = (v9087 >> 0x3c)
   t88 = (v9096 >> 0x20)
   t89 = (v9098 >> (zext<64>(extract<7:0>(v9089)) & 0x3f))
   t90 = (v9105 ^ v9083)
   t91 = (v9112 * v9061)
   t92 = (v9119 ^ v8962)
   t93 = (v9130 ^ v9123)
   t94 = (v9132 | v9054)
   t95 = concat(0x0, ((v9151 == 1) ? 0x1 : 0x0))
   t96 = (v9157 ^ v9155)
   t97 = (v9159 * v9155)
   t98 = (v9170 >> 0x3c)
   t99 = (v9179 >> 0x20)
  t100 = (v9181 >> (zext<64>(extract<7:0>(v9172)) & 0x3f))
  t101 = (v9188 ^ v9166)
  t102 = (v9297 * v9155)
  t103 = (v9304 ^ v8962)
  t104 = concat(0x0, ((v9330 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v9378)
  t106 = (v8986 * v9386)
  t107 = (v9631 - v9618)
  t108 = (v9807 - v9814)
  t109 = (v9830 + v9822)
  t110 = (v10052 - v9844)
  t111 = (v10256 - v9844)
  t112 = (v10314 + v10266)
  t113 = (v10568 - v10560)
  t114 = (v10673 - v9844)
  t115 = (v10707 + v10699)
  t116 = (v10560 + v9195)
  t117 = (v10733 + v10725)
  t118 = (v10817 * v10821)
  t119 = (v10844 - v10827)
  t120 = (v10819 - v10869)
  t121 = -(v10827)
  t122 = (v11031 * v11055)
  t123 = (v11068 - v11062)
  t124 = (v11140 & v11142)
  t125 = (v11130 & v11142)
  t126 = (v11165 >> 0x21)
  t127 = zext<?>(v11176)
  t128 = zext<?>(v11192)
  t129 = zext<?>(v11216)
  t130 = (v11217 << 0x21)
  t131 = (v11262 - v11232)
  t132 = (v11264 * v11055)
  t133 = (v11252 & v11276)
  t134 = (v11119 >> 0x24)
  t135 = zext<?>(v11312)
  t136 = zext<?>(v11328)
  t137 = zext<?>(v11352)
  t138 = (v11353 << 0x24)
  t139 = (v11381 - v11232)
  t140 = (v11272 + v11232)
  t141 = (v11388 - v11272)
  t142 = (v11558 * v11068)
  t143 = (v11592 * v11055)
  t144 = -(v11600)
  t145 = (v11749 * v11751)
  t146 = (v11757 * v11751)
  t147 = (v11763 + v11759)
  t148 = (v11785 + v11777)
  t149 = (v11807 + v11799)
  t150 = (v11829 + v11821)
  t151 = (v11851 + v11843)
  t152 = (v11873 + v11865)
  t153 = (v11753 + v7660)
  t154 = (v11943 + v11935)
  t155 = (v11945 + v10760)
  t156 = (v12127 * v12125)
  t157 = (v12133 >> 0x20)
  t158 = (v12142 >> 0x3c)
  t159 = (v12135 >> (zext<64>(extract<7:0>(v12144)) & 0x3f))
  t160 = (v12151 ^ v12129)
  t161 = (v12160 * v12125)
  t162 = (v12167 ^ v12121)
  t163 = (v12123 << 0x30)
  t164 = (v12178 | v12017)
  t165 = (v12192 * v12171)
  t166 = -(v12194)
  t167 = (v12210 * v12171)
  t168 = (v12216 ^ v12121)
  t169 = (v12218 ^ v12212)
  t170 = (v12232 * v12171)
  t171 = (v12238 - v12234)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2403)
  t236 = extract<55:48>(v2403)
  t237 = extract<47:40>(v2403)
  t238 = extract<39:32>(v2403)
  t239 = extract<31:24>(v2403)
  t240 = extract<23:16>(v2403)
  t241 = extract<15:8>(v2403)
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v3353)
  t257 = extract<55:48>(v3353)
  t258 = extract<47:40>(v3353)
  t259 = extract<39:32>(v3353)
  t260 = extract<31:24>(v3353)
  t261 = extract<23:16>(v3353)
  t262 = extract<15:8>(v3353)
  t263 = extract<63:56>(v4549)
  t264 = extract<55:48>(v4549)
  t265 = extract<47:40>(v4549)
  t266 = extract<39:32>(v4549)
  t267 = extract<31:24>(v4549)
  t268 = extract<23:16>(v4549)
  t269 = extract<15:8>(v4549)
  t270 = extract<63:56>(v4562)
  t271 = extract<55:48>(v4562)
  t272 = extract<47:40>(v4562)
  t273 = extract<39:32>(v4562)
  t274 = extract<31:24>(v4562)
  t275 = extract<23:16>(v4562)
  t276 = extract<15:8>(v4562)
  t277 = extract<63:56>(v4577)
  t278 = extract<55:48>(v4577)
  t279 = extract<47:40>(v4577)
  t280 = extract<39:32>(v4577)
  t281 = extract<31:24>(v4577)
  t282 = extract<23:16>(v4577)
  t283 = extract<15:8>(v4577)
  t284 = extract<63:56>(v4592)
  t285 = extract<55:48>(v4592)
  t286 = extract<47:40>(v4592)
  t287 = extract<39:32>(v4592)
  t288 = extract<31:24>(v4592)
  t289 = extract<23:16>(v4592)
  t290 = extract<15:8>(v4592)
  t291 = extract<63:56>(v4605)
  t292 = extract<55:48>(v4605)
  t293 = extract<47:40>(v4605)
  t294 = extract<39:32>(v4605)
  t295 = extract<31:24>(v4605)
  t296 = extract<23:16>(v4605)
  t297 = extract<15:8>(v4605)
  t298 = extract<63:56>(v4618)
  t299 = extract<55:48>(v4618)
  t300 = extract<47:40>(v4618)
  t301 = extract<39:32>(v4618)
  t302 = extract<31:24>(v4618)
  t303 = extract<23:16>(v4618)
  t304 = extract<15:8>(v4618)
  t305 = extract<63:56>(v4631)
  t306 = extract<55:48>(v4631)
  t307 = extract<47:40>(v4631)
  t308 = extract<39:32>(v4631)
  t309 = extract<31:24>(v4631)
  t310 = extract<23:16>(v4631)
  t311 = extract<15:8>(v4631)
  t312 = extract<31:0>(v6189)
  t313 = (v6173 - v6166)
  t314 = (extract<31:0>(v6189) + zext<?>(v6208))
  t315 = (v6214 - (v6198 + zext<?>(v6232)))
  t316 = extract<31:0>(v6261)
  t317 = extract<63:56>(v6288)
  t318 = extract<55:48>(v6288)
  t319 = extract<47:40>(v6288)
  t320 = extract<39:32>(v6288)
  t321 = extract<31:24>(v6288)
  t322 = extract<23:16>(v6288)
  t323 = extract<15:8>(v6288)
  t324 = extract<63:56>(v6307)
  t325 = extract<55:48>(v6307)
  t326 = extract<47:40>(v6307)
  t327 = extract<39:32>(v6307)
  t328 = extract<31:24>(v6307)
  t329 = extract<23:16>(v6307)
  t330 = extract<15:8>(v6307)
  t331 = (v6324 & 0x7fffff)
  t332 = (v6273 & 0x7fffff)
  t333 = extract<31:0>(v6359)
  t334 = (v6366 & 0x7fffff)
  t335 = -(v6335)
  t336 = (v6377 & 0x7fffff)
  t337 = -(extract<31:0>(v6420))
  t338 = (0x7fffff & v6448)
  t339 = extract<63:56>(v6481)
  t340 = extract<55:48>(v6481)
  t341 = extract<47:40>(v6481)
  t342 = extract<39:32>(v6481)
  t343 = extract<31:24>(v6481)
  t344 = extract<23:16>(v6481)
  t345 = extract<15:8>(v6481)
  t346 = extract<31:0>(v6481)
  t347 = (v6457 - v6432)
  t348 = extract<63:56>(v6034)
  t349 = extract<55:48>(v6034)
  t350 = extract<47:40>(v6034)
  t351 = extract<39:32>(v6034)
  t352 = extract<31:24>(v6034)
  t353 = extract<23:16>(v6034)
  t354 = extract<15:8>(v6034)
  t355 = extract<63:56>(v6131)
  t356 = extract<55:48>(v6131)
  t357 = extract<47:40>(v6131)
  t358 = extract<39:32>(v6131)
  t359 = extract<31:24>(v6131)
  t360 = extract<23:16>(v6131)
  t361 = extract<15:8>(v6131)
  t362 = (v6380 + extract<31:0>(v6420))
  t363 = -(v6640)
  t364 = (v6649 & 0x7fffff)
  t365 = (extract<31:0>(v6672) & extract<31:0>(v6420))
  t366 = (v6674 | extract<31:0>(v6638))
  t367 = (v6682 + v6521)
  t368 = (v6701 - v6690)
  t369 = extract<63:56>(v6811)
  t370 = extract<55:48>(v6811)
  t371 = extract<47:40>(v6811)
  t372 = extract<39:32>(v6811)
  t373 = extract<31:24>(v6811)
  t374 = extract<23:16>(v6811)
  t375 = extract<15:8>(v6811)
  t376 = extract<63:56>(v7045)
  t377 = extract<55:48>(v7045)
  t378 = extract<47:40>(v7045)
  t379 = extract<39:32>(v7045)
  t380 = extract<31:24>(v7045)
  t381 = extract<23:16>(v7045)
  t382 = extract<15:8>(v7045)
  t383 = extract<63:56>(v7211)
  t384 = extract<55:48>(v7211)
  t385 = extract<47:40>(v7211)
  t386 = extract<39:32>(v7211)
  t387 = extract<31:24>(v7211)
  t388 = extract<23:16>(v7211)
  t389 = extract<15:8>(v7211)
  t390 = extract<63:56>(v7531)
  t391 = extract<55:48>(v7531)
  t392 = extract<47:40>(v7531)
  t393 = extract<39:32>(v7531)
  t394 = extract<31:24>(v7531)
  t395 = extract<23:16>(v7531)
  t396 = extract<15:8>(v7531)
  t397 = extract<63:56>(v8877)
  t398 = extract<55:48>(v8877)
  t399 = extract<47:40>(v8877)
  t400 = extract<39:32>(v8877)
  t401 = extract<31:24>(v8877)
  t402 = extract<23:16>(v8877)
  t403 = extract<15:8>(v8877)
  t404 = extract<63:56>(v9208)
  t405 = extract<55:48>(v9208)
  t406 = extract<47:40>(v9208)
  t407 = extract<39:32>(v9208)
  t408 = extract<31:24>(v9208)
  t409 = extract<23:16>(v9208)
  t410 = extract<15:8>(v9208)
  t411 = extract<63:56>(v9221)
  t412 = extract<55:48>(v9221)
  t413 = extract<47:40>(v9221)
  t414 = extract<39:32>(v9221)
  t415 = extract<31:24>(v9221)
  t416 = extract<23:16>(v9221)
  t417 = extract<15:8>(v9221)
  t418 = extract<63:56>(v9234)
  t419 = extract<55:48>(v9234)
  t420 = extract<47:40>(v9234)
  t421 = extract<39:32>(v9234)
  t422 = extract<31:24>(v9234)
  t423 = extract<23:16>(v9234)
  t424 = extract<15:8>(v9234)
  t425 = extract<63:56>(v9247)
  t426 = extract<55:48>(v9247)
  t427 = extract<47:40>(v9247)
  t428 = extract<39:32>(v9247)
  t429 = extract<31:24>(v9247)
  t430 = extract<23:16>(v9247)
  t431 = extract<15:8>(v9247)
  t432 = extract<63:56>(v9260)
  t433 = extract<55:48>(v9260)
  t434 = extract<47:40>(v9260)
  t435 = extract<39:32>(v9260)
  t436 = extract<31:24>(v9260)
  t437 = extract<23:16>(v9260)
  t438 = extract<15:8>(v9260)
  t439 = extract<63:56>(v9273)
  t440 = extract<55:48>(v9273)
  t441 = extract<47:40>(v9273)
  t442 = extract<39:32>(v9273)
  t443 = extract<31:24>(v9273)
  t444 = extract<23:16>(v9273)
  t445 = extract<15:8>(v9273)
  t446 = (v9308 - v9315)
  t447 = (extract<31:0>(v9334) & extract<31:0>(v9153))
  t448 = extract<63:56>(v9379)
  t449 = extract<55:48>(v9379)
  t450 = extract<47:40>(v9379)
  t451 = extract<39:32>(v9379)
  t452 = extract<31:24>(v9378)
  t453 = extract<23:16>(v9378)
  t454 = extract<15:8>(v9378)
  t455 = extract<63:56>(v10760)
  t456 = extract<55:48>(v10760)
  t457 = extract<47:40>(v10760)
  t458 = extract<39:32>(v10760)
  t459 = extract<31:24>(v10760)
  t460 = extract<23:16>(v10760)
  t461 = extract<15:8>(v10760)
  t462 = extract<63:56>(v10995)
  t463 = extract<55:48>(v10995)
  t464 = extract<47:40>(v10995)
  t465 = extract<39:32>(v10995)
  t466 = extract<31:24>(v10995)
  t467 = extract<23:16>(v10995)
  t468 = extract<15:8>(v10995)
  t469 = extract<63:56>(v11068)
  t470 = extract<55:48>(v11068)
  t471 = extract<47:40>(v11068)
  t472 = extract<39:32>(v11068)
  t473 = extract<31:24>(v11068)
  t474 = extract<23:16>(v11068)
  t475 = extract<15:8>(v11068)
  t476 = extract<31:0>(v11167)
  t477 = (v11151 - v11144)
  t478 = (extract<31:0>(v11167) + zext<?>(v11186))
  t479 = (v11192 - (v11176 + zext<?>(v11210)))
  t480 = extract<31:0>(v11303)
  t481 = (extract<31:0>(v11303) + zext<?>(v11322))
  t482 = (v11328 - (v11312 + zext<?>(v11346)))
  t483 = extract<63:56>(v11107)
  t484 = extract<55:48>(v11107)
  t485 = extract<47:40>(v11107)
  t486 = extract<39:32>(v11107)
  t487 = extract<31:24>(v11107)
  t488 = extract<23:16>(v11107)
  t489 = extract<15:8>(v11107)
  t490 = extract<63:56>(v11412)
  t491 = extract<55:48>(v11412)
  t492 = extract<47:40>(v11412)
  t493 = extract<39:32>(v11412)
  t494 = extract<31:24>(v11412)
  t495 = extract<23:16>(v11412)
  t496 = extract<15:8>(v11412)
  t497 = extract<63:56>(v11571)
  t498 = extract<55:48>(v11571)
  t499 = extract<47:40>(v11571)
  t500 = extract<39:32>(v11571)
  t501 = extract<31:24>(v11571)
  t502 = extract<23:16>(v11571)
  t503 = extract<15:8>(v11571)
  t504 = extract<63:56>(v11632)
  t505 = extract<55:48>(v11632)
  t506 = extract<47:40>(v11632)
  t507 = extract<39:32>(v11632)
  t508 = extract<31:24>(v11632)
  t509 = extract<23:16>(v11632)
  t510 = extract<15:8>(v11632)
  t511 = extract<63:56>(v11999)
  t512 = extract<55:48>(v11999)
  t513 = extract<47:40>(v11999)
  t514 = extract<39:32>(v11999)
  t515 = extract<31:24>(v11999)
  t516 = extract<23:16>(v11999)
  t517 = extract<15:8>(v11999)
  t518 = extract<63:56>(v12007)
  t519 = extract<55:48>(v12007)
  t520 = extract<47:40>(v12007)
  t521 = extract<39:32>(v12007)
  t522 = extract<31:24>(v12007)
  t523 = extract<23:16>(v12007)
  t524 = extract<15:8>(v12007)
  t525 = extract<63:56>(v12039)
  t526 = extract<55:48>(v12039)
  t527 = extract<47:40>(v12039)
  t528 = extract<39:32>(v12039)
  t529 = extract<31:24>(v12039)
  t530 = extract<23:16>(v12039)
  t531 = extract<15:8>(v12039)
  t532 = extract<63:56>(v12037)
  t533 = extract<55:48>(v12037)
  t534 = extract<47:40>(v12037)
  t535 = extract<39:32>(v12037)
  t536 = extract<31:24>(v12037)
  t537 = extract<23:16>(v12037)
  t538 = extract<15:8>(v12037)
  t539 = extract<7:0>(v12185)
  t540 = (0x2 * extract<7:0>(v12185))
  t541 = (0x3 * extract<7:0>(v12185))
  t542 = (0x4 * extract<7:0>(v12185))
  t543 = (0x5 * extract<7:0>(v12185))
  t544 = (0x6 * extract<7:0>(v12185))
  t545 = (0x7 * extract<7:0>(v12185))
  t546 = (0x8 * extract<7:0>(v12185))
  t547 = (0x9 * extract<7:0>(v12185))
  t548 = (0xa * extract<7:0>(v12185))
  t549 = (0xb * extract<7:0>(v12185))
  t550 = (0xc * extract<7:0>(v12185))
  t551 = (0xd * extract<7:0>(v12185))
  t552 = (0xe * extract<7:0>(v12185))
  t553 = (0xf * extract<7:0>(v12185))
  t554 = (0x10 * extract<7:0>(v12185))
  t555 = (0x11 * extract<7:0>(v12185))
  t556 = (0x12 * extract<7:0>(v12185))
  t557 = (0x13 * extract<7:0>(v12185))
  t558 = (0x14 * extract<7:0>(v12185))
  t559 = (0x15 * extract<7:0>(v12185))
  t560 = (0x16 * extract<7:0>(v12185))
  t561 = (0x17 * extract<7:0>(v12185))
  t562 = (0x18 * extract<7:0>(v12185))
  t563 = (0x19 * extract<7:0>(v12185))
  t564 = (0x1a * extract<7:0>(v12185))
  t565 = (0x1b * extract<7:0>(v12185))
  t566 = (0x1c * extract<7:0>(v12185))
  t567 = (0x1d * extract<7:0>(v12185))
  t568 = (0x1e * extract<7:0>(v12185))
  t569 = (0x1f * extract<7:0>(v12185))
  t570 = (0x20 * extract<7:0>(v12185))
  t571 = (0x21 * extract<7:0>(v12185))
  t572 = (0x22 * extract<7:0>(v12185))
  t573 = (0x23 * extract<7:0>(v12185))
  t574 = (0x24 * extract<7:0>(v12185))
  t575 = (0x25 * extract<7:0>(v12185))
  t576 = (0x26 * extract<7:0>(v12185))
  t577 = (0x27 * extract<7:0>(v12185))
  t578 = (0x28 * extract<7:0>(v12185))
  t579 = (0x29 * extract<7:0>(v12185))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402195c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141933858: mov rbp, rsp
    rbp = v2770;

    // 0x141933862: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14193386a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141933872: mov r13, r12
    r13 = v2673;

    // 0x1419338b7: mov rcx, rax
    rcx = v2856;

    // 0x1419338bd: mov rsi, rcx
    rsi = v2860;

    // 0x1419338d0: mov rsi, rdx
    rsi = v2880;

    // 0x1419338d3: imul rsi, r14
    rsi = v2888;

    // 0x14193391b: imul r10, rdi
    r10 = v2954;

    // 0x14193391f: mov rbx, rdi
    rbx = v2925;

    // 0x141933948: imul rdx, rdi
    rdx = v3022;

    // 0x14193394c: mov rsi, rdi
    rsi = v2985;

    // 0x141933976: mov rcx, rdx
    rcx = v3082;

    // 0x141933979: imul rcx, r14
    rcx = v3090;

    // 0x1419339a6: imul r10, rbx
    r10 = v3123;

    // 0x1419339ad: imul rdx, rdi
    rdx = v3159;

    // 0x1419339e5: imul r12, r14
    r12 = v3226;

    // 0x141933a0d: imul rdx, rbx
    rdx = v3276;

    // 0x141933a11: mov rdi, rbx
    rdi = v2966;

    // 0x141933a1b: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x141933a3b: mov r11, qword ptr [r13 + 0x120]
    r11 = v2057;

    // 0x141933a4d: imul r9, rsi
    r9 = v3329;

    // 0x141933a54: mov rax, r11
    rax = v3353;

    // 0x141933a57: shr rax, 0x26
    rax = t1;

    // 0x141933a5b: mov r13, qword ptr [r13 + 0xf0]
    r13 = v2406;

    // 0x141933a66: mov r9, r13
    r9 = v3398;

    // 0x141933a71: add r9, rax
    r9 = v3400;

    // 0x141933a8b: mov rax, r11
    rax = v3353;

    // 0x141933a8e: and rax, rdx
    rax = t2;

    // 0x141933a97: mov r11, r9
    r11 = v3417;

    // 0x141933aa2: add r9, rax
    r9 = v3452;

    // 0x141933ab6: lea rdx, [r9 + rax]
    rdx = v3498;

    // 0x141933aba: add rbx, rbx
    rbx = v3491;

    // 0x141933abd: mov rcx, rdx
    rcx = v3500;

    // 0x141933ac0: sub rdx, rbx
    rdx = v3500;

    // 0x141933ac7: mov rax, r9
    rax = v3473;

    // 0x141933adb: mov rbx, r9
    rbx = v3473;

    // 0x141933b02: mov rcx, rax
    rcx = v3536;

    // 0x141933b1f: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x141933b29: mov rdx, rcx
    rdx = v3647;

    // 0x141933b4c: imul r9, r14
    r9 = v3687;

    // 0x141933b70: imul rcx, rdi
    rcx = v3726;

    // 0x141933b85: mov r9, r13
    r9 = v3398;

    // 0x141933b88: xor r9, rax
    r9 = v3775;

    // 0x141933b8f: mov rcx, r9
    rcx = v3786;

    // 0x141933b96: mov rdx, r9
    rdx = v3786;

    // 0x141933bad: mov rbx, r13
    rbx = v3398;

    // 0x141933bb0: xor rbx, r11
    rbx = v3822;

    // 0x141933bb7: mov rcx, rbx
    rcx = v3833;

    // 0x141933bbe: mov r9, rbx
    r9 = v3833;

    // 0x141933be0: mov rbx, r13
    rbx = v3398;

    // 0x141933be3: xor rbx, r11
    rbx = v3884;

    // 0x141933bea: mov rcx, rbx
    rcx = v3895;

    // 0x141933bf1: mov r14, rbx
    r14 = v3895;

    // 0x141933c29: mov rbx, r13
    rbx = v3398;

    // 0x141933c2c: xor rbx, r11
    rbx = v3961;

    // 0x141933c33: mov rcx, rbx
    rcx = v3972;

    // 0x141933c3a: mov r14, rbx
    r14 = v3972;

    // 0x141933c6d: mov r11, r13
    r11 = v3398;

    // 0x141933c70: xor r11, r9
    r11 = v4044;

    // 0x141933c77: mov rcx, r11
    rcx = v4055;

    // 0x141933c7e: mov r14, r11
    r14 = v4055;

    // 0x141933ca9: mov rax, rcx
    rax = v4116;

    // 0x141933cba: mov r11, r13
    r11 = v3398;

    // 0x141933cbd: xor r11, rdx
    r11 = v4136;

    // 0x141933cc4: mov rcx, r11
    rcx = v4147;

    // 0x141933ccb: mov r9, r11
    r9 = v4147;

    // 0x141933ce2: mov r14, r13
    r14 = v3398;

    // 0x141933ce5: xor r14, rbx
    r14 = v4183;

    // 0x141933cec: mov rcx, r14
    rcx = v4194;

    // 0x141933cf3: mov r11, r14
    r11 = v4194;

    // 0x141933d1b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x141933d2f: sub rdx, r10
    rdx = v4288;

    // 0x141933d32: imul rdx, rcx
    rdx = v4290;

    // 0x141933d5c: mov r14, r13
    r14 = v3398;

    // 0x141933d5f: xor r14, r9
    r14 = v4338;

    // 0x141933d66: mov rcx, r14
    rcx = v4349;

    // 0x141933d6d: mov r15, r14
    r15 = v4349;

    // 0x141933dab: mov r14, r13
    r14 = v3398;

    // 0x141933db5: xor r14, r9
    r14 = v4434;

    // 0x141933dbc: mov rcx, r14
    rcx = v4456;

    // 0x141933dc3: mov r15, r14
    r15 = v4456;

    // 0x141933dec: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x141933df0: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141933df7: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141933dff: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141933e0e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141933e19: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x141933e20: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141933e2b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141933e39: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141933e44: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141933e5c: mov rax, qword ptr [rbp - 0x10]
    rax = v3044;

    // 0x141933e9a: xor r13, rdi
    r13 = v4693;

    // 0x141933ea1: mov rcx, r13
    rcx = v4702;

    // 0x141933ea8: mov r15, r13
    r15 = v4702;

    // 0x141933eca: add rdx, r10
    rdx = v4298;

    // 0x141933ecd: mov rax, r15
    rax = v4760;

    // 0x141933ee4: add rdi, rdx
    rdi = v4778;

    // 0x141933ef1: mov rsi, r9
    rsi = v4575;

    // 0x141933efb: mov rcx, rsi
    rcx = v4829;

    // 0x141933f02: mov rax, rsi
    rax = v4829;

    // 0x141933f19: mov r11, r9
    r11 = v4575;

    // 0x141933f23: mov rcx, r11
    rcx = v4876;

    // 0x141933f2a: mov rsi, r11
    rsi = v4876;

    // 0x141933f4c: mov r8, r9
    r8 = v4575;

    // 0x141933f56: mov rcx, r8
    rcx = v4938;

    // 0x141933f5d: mov r11, r8
    r11 = v4938;

    // 0x141933f74: mov r10, rcx
    r10 = v4969;

    // 0x141933f95: mov r14, rcx
    r14 = v5009;

    // 0x141933fa9: mov rsi, r9
    rsi = v4575;

    // 0x141933fb3: mov rcx, rsi
    rcx = v5040;

    // 0x141933fba: mov r8, rsi
    r8 = v5040;

    // 0x141933fdb: mov r15, qword ptr [rbp - 0x28]
    r15 = v2966;

    // 0x141933ff9: imul rsi, rcx
    rsi = v5109;

    // 0x141933ffd: mov rcx, r14
    rcx = v5016;

    // 0x14193400b: mov r10, rdx
    r10 = v5157;

    // 0x141934018: mov r14, r9
    r14 = v4575;

    // 0x141934022: mov rcx, r14
    rcx = v5172;

    // 0x141934029: mov r8, r14
    r8 = v5172;

    // 0x14193403d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3756;

    // 0x141934048: mov r13, r10
    r13 = v5216;

    // 0x141934069: mov r14, r9
    r14 = v4575;

    // 0x141934073: mov rcx, r14
    rcx = v5281;

    // 0x14193407a: mov rax, r14
    rax = v5281;

    // 0x1419340a2: mov r10, r9
    r10 = v4575;

    // 0x1419340ac: mov rcx, r10
    rcx = v5342;

    // 0x1419340b3: mov r14, r10
    r14 = v5342;

    // 0x1419340de: mov r15, r9
    r15 = v4575;

    // 0x1419340e8: mov rcx, r15
    rcx = v5409;

    // 0x1419340ef: mov r10, r15
    r10 = v5409;

    // 0x14193410d: mov r15, r9
    r15 = v4575;

    // 0x141934117: mov rcx, r15
    rcx = v5467;

    // 0x14193411e: mov r12, r15
    r12 = v5467;

    // 0x141934153: mov r12, qword ptr [rbp - 0x20]
    r12 = v2985;

    // 0x14193415a: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x141934161: lea r8, [rsi + rdx]
    r8 = v5130;

    // 0x14193417d: imul r10, r15
    r10 = v5568;

    // 0x14193418f: mov r12, rcx
    r12 = v5604;

    // 0x1419341a3: mov rcx, r9
    rcx = v5622;

    // 0x1419341aa: mov r15, r9
    r15 = v5622;

    // 0x1419341c5: mov rax, r15
    rax = v5662;

    // 0x1419341ce: sub rax, rdx
    rax = v5690;

    // 0x1419341f9: mov r14, r12
    r14 = v5611;

    // 0x141934203: add rax, rcx
    rax = v5742;

    // 0x14193420a: mov rdi, r13
    rdi = v5547;

    // 0x141934215: mov r10, qword ptr [rbp - 0x10]
    r10 = v4648;

    // 0x141934219: mov rdx, r10
    rdx = v5805;

    // 0x141934229: mov r12, qword ptr [rbp - 0x38]
    r12 = v4549;

    // 0x14193422d: imul rax, r12
    rax = t3;

    // 0x141934231: sub r12, rdx
    r12 = v5818;

    // 0x141934234: mov rsi, r12
    rsi = v5824;

    // 0x141934237: mov r8, qword ptr [rbp - 0x70]
    r8 = v4116;

    // 0x14193423f: add rdx, rsi
    rdx = v5836;

    // 0x141934242: sub rbx, rdx
    rbx = v4590;

    // 0x141934245: mov r9, qword ptr [rbp - 0x68]
    r9 = v4270;

    // 0x141934249: imul rbx, r9
    rbx = v5848;

    // 0x141934255: mov rdi, r10
    rdi = v5805;

    // 0x14193425b: sub rax, rdx
    rax = v5820;

    // 0x14193425e: sub rdi, rdx
    rdi = v5881;

    // 0x141934261: lea rcx, [rdx + rbx]
    rcx = v5858;

    // 0x141934265: sub rax, rbx
    rax = t4;

    // 0x141934268: sub rdi, rbx
    rdi = t5;

    // 0x14193426b: add rbx, rsi
    rbx = v5858;

    // 0x14193426e: sub r12, rbx
    r12 = t6;

    // 0x141934271: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4731;

    // 0x141934279: add rcx, rax
    rcx = v5904;

    // 0x14193427c: sub rdi, rax
    rdi = v5914;

    // 0x14193427f: sub r12, rax
    r12 = v5930;

    // 0x141934282: mov rax, qword ptr [rbp - 0x30]
    rax = v5216;

    // 0x141934286: or rax, qword ptr [rbp - 0x78]
    rax = v5117;

    // 0x14193428e: imul rdi, rax
    rdi = v5952;

    // 0x141934292: add rcx, rdi
    rcx = t7;

    // 0x141934295: sub r12, rdi
    r12 = t8;

    // 0x141934298: mov rax, r14
    rax = v5754;

    // 0x14193429b: or rax, qword ptr [rbp - 0x28]
    rax = v5576;

    // 0x14193429f: imul r12, rax
    r12 = v6000;

    // 0x1419342a3: mov r14, rax
    r14 = v6010;

    // 0x1419342ad: add r12, rcx
    r12 = t9;

    // 0x1419342b7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4562;

    // 0x1419342be: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4605;

    // 0x1419342c5: sub rsi, rdi
    rsi = t10;

    // 0x1419342c8: mov cl, byte ptr [rbp - 0x40]
    rcx = t11;

    // 0x1419342cb: mov bl, byte ptr [rbp - 1]
    rbx = t12;

    // 0x1419342ce: or bl, cl
    rbx = t12;

    // 0x1419342d0: or r8, r9
    r8 = v5856;

    // 0x1419342d3: or r8, rdx
    r8 = v6072;

    // 0x1419342eb: mov rbx, r8
    rbx = v6079;

    // 0x1419342ee: or r13, r14
    r13 = v6021;

    // 0x1419342f1: imul r13, rsi
    r13 = v6053;

    // 0x1419342f5: add r13, rdi
    r13 = t13;

    // 0x1419342f8: mov rax, r10
    rax = v5805;

    // 0x1419342fb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4577;

    // 0x141934302: or rax, r9
    rax = v6141;

    // 0x141934305: lea rcx, [r10 + r9]
    rcx = v6141;

    // 0x141934309: mov rdx, rcx
    rdx = v6150;

    // 0x141934319: mov rsi, r9
    rsi = v6141;

    // 0x14193431c: and rsi, rax
    rsi = t14;

    // 0x14193431f: and rdx, rax
    rdx = t15;

    // 0x141934322: mov r11, r10
    r11 = v5805;

    // 0x141934329: shr r9, 0x23
    r9 = t16;

    // 0x141934330: or edi, r9d
    rdi = t17;

    // 0x141934336: adc r11d, r9d
    r11 = t18;

    // 0x14193433f: sbb r11d, edi
    r11 = t19;

    // 0x141934342: shl r11, 0x23
    r11 = t20;

    // 0x141934346: or r11, rcx
    r11 = v6247;

    // 0x141934349: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4618;

    // 0x14193434d: mov eax, ecx
    rax = t21;

    // 0x14193434f: or eax, r10d
    rax = t21;

    // 0x141934352: lea r9d, [r10 + rcx]
    r9 = t22;

    // 0x141934356: mov esi, r9d
    rsi = t22;

    // 0x14193435c: mov rax, qword ptr [rbp - 0x18]
    rax = v4592;

    // 0x141934360: sub rax, r11
    rax = t23;

    // 0x141934367: imul rbx, rax
    rbx = v6288;

    // 0x141934374: mov eax, ecx
    rax = t24;

    // 0x141934376: and eax, edx
    rax = t25;

    // 0x141934378: and esi, edx
    rsi = t26;

    // 0x141934381: mov rdi, rcx
    rdi = v6261;

    // 0x141934384: shr rdi, 0x17
    rdi = t27;

    // 0x141934388: mov r14d, edi
    r14 = t28;

    // 0x14193438b: and r14d, edx
    r14 = t29;

    // 0x14193438e: lea r8d, [r10 + rdi]
    r8 = t30;

    // 0x141934392: or edi, r10d
    rdi = t31;

    // 0x1419343a2: seta r15b
    r15 = t32;

    // 0x1419343a6: add r8d, ebx
    r8 = t30;

    // 0x1419343a9: mov esi, r8d
    rsi = t30;

    // 0x1419343ac: and esi, edx
    rsi = t33;

    // 0x1419343b1: sub r8d, r15d
    r8 = t34;

    // 0x1419343b4: and edx, r8d
    rdx = t35;

    // 0x1419343b7: shl r8, 0x17
    r8 = t36;

    // 0x1419343bb: or r9, r8
    r9 = v6465;

    // 0x1419343be: mov rax, rcx
    rax = v6261;

    // 0x1419343c1: shr rax, 0x2e
    rax = t37;

    // 0x1419343c9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4648;

    // 0x1419343d8: or r8d, eax
    r8 = t38;

    // 0x1419343fe: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2796;

    // 0x141934402: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5767;

    // 0x141934411: mov r12, rdx
    r12 = v6599;

    // 0x141934414: seta cl
    rcx = t39;

    // 0x141934417: add edi, r15d
    rdi = t40;

    // 0x14193441a: neg edi
    rdi = t41;

    // 0x141934424: sete dl
    rdx = t42;

    // 0x141934427: and edx, r15d
    rdx = t43;

    // 0x14193442a: or edx, ecx
    rdx = t44;

    // 0x14193442c: add edx, r8d
    rdx = t45;

    // 0x14193442f: mov rax, qword ptr [rbp - 0x10]
    rax = v6501;

    // 0x141934433: add eax, dword ptr [rbp - 0x50]
    rax = t46;

    // 0x141934436: add eax, r14d
    rax = t46;

    // 0x141934439: sub eax, edx
    rax = t47;

    // 0x14193443b: mov rcx, rax
    rcx = v6719;

    // 0x141934448: and rax, r9
    rax = t48;

    // 0x14193444b: shl rcx, 0x2e
    rcx = t49;

    // 0x14193444f: sub rax, r11
    rax = t50;

    // 0x141934452: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6307;

    // 0x141934456: sub rax, rsi
    rax = t51;

    // 0x141934459: add rax, rcx
    rax = t52;

    // 0x14193445c: lea rcx, [rsi + r11]
    rcx = t53;

    // 0x141934460: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6288;

    // 0x141934464: sub rdx, rsi
    rdx = t54;

    // 0x141934467: mov r15, qword ptr [rbp - 0x38]
    r15 = v5970;

    // 0x14193446b: imul rax, r15
    rax = v6763;

    // 0x14193446f: add rcx, rax
    rcx = t55;

    // 0x141934472: sub rdx, rax
    rdx = t56;

    // 0x141934475: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6010;

    // 0x14193447c: imul rdx, rbx
    rdx = v6797;

    // 0x141934480: add rdx, rcx
    rdx = t57;

    // 0x14193448b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3398;

    // 0x141934492: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3647;

    // 0x141934499: sub rsi, rdx
    rsi = v6832;

    // 0x14193449c: mov r14, qword ptr [rbp - 0x68]
    r14 = v4270;

    // 0x1419344a0: imul rsi, r14
    rsi = v6834;

    // 0x1419344b5: mov r13, qword ptr [rbp - 0x60]
    r13 = v4731;

    // 0x1419344bd: add rax, rsi
    rax = v6844;

    // 0x1419344ce: add rdx, rax
    rdx = v6868;

    // 0x1419344d7: mov rsi, rax
    rsi = v6898;

    // 0x1419344da: imul rsi, r15
    rsi = v6906;

    // 0x1419344e7: mov r10, qword ptr [rbp - 0x28]
    r10 = v5576;

    // 0x1419344ef: add rdx, rcx
    rdx = v6938;

    // 0x1419344f2: sub rax, rcx
    rax = v6928;

    // 0x1419344f5: mov r11, qword ptr [rbp - 0x98]
    r11 = v5611;

    // 0x141934500: add rax, rdx
    rax = v6942;

    // 0x14193450b: mov rax, qword ptr [rbp - 0x118]
    rax = v2824;

    // 0x141934512: or rax, r10
    rax = v6936;

    // 0x14193451c: or rax, qword ptr [rbp - 0xd8]
    rax = v6992;

    // 0x14193452a: or rax, r11
    rax = v7006;

    // 0x141934530: mov rcx, rax
    rcx = v7020;

    // 0x14193453d: imul rax, rcx
    rax = v7029;

    // 0x14193454e: imul rcx, qword ptr [rbp - 0x110]
    rcx = v3353;

    // 0x14193456c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4663;

    // 0x141934573: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4631;

    // 0x14193457a: sub r9, r8
    r9 = v7071;

    // 0x141934587: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4116;

    // 0x1419345a1: sub rdx, r8
    rdx = v7062;

    // 0x1419345a4: sub rdx, rsi
    rdx = v7099;

    // 0x1419345b4: imul rdi, r14
    rdi = v7117;

    // 0x1419345b8: add rdi, rsi
    rdi = v7125;

    // 0x1419345bb: mov rsi, r9
    rsi = v7073;

    // 0x1419345be: sub rsi, rdi
    rsi = t58;

    // 0x1419345c1: mov rdx, rsi
    rdx = v7139;

    // 0x1419345c8: add rdi, rdx
    rdi = v7129;

    // 0x1419345cb: add r8, rdi
    r8 = v7153;

    // 0x1419345d1: imul rdi, r15
    rdi = v7169;

    // 0x1419345d5: sub rsi, rdx
    rsi = v7139;

    // 0x1419345d8: mov rdx, r8
    rdx = v7161;

    // 0x1419345de: sub rsi, rdi
    rsi = t59;

    // 0x1419345e1: imul rsi, rbx
    rsi = v7199;

    // 0x1419345e5: add rsi, rdx
    rsi = v7207;

    // 0x1419345fa: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4760;

    // 0x141934604: imul rdx, r10
    rdx = v7234;

    // 0x141934608: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5662;

    // 0x141934615: mov r8, rsi
    r8 = v7256;

    // 0x14193463d: add rdx, rsi
    rdx = v7294;

    // 0x141934652: add rdx, rcx
    rdx = v7325;

    // 0x141934655: imul rdx, r14
    rdx = v7327;

    // 0x14193466d: sub rcx, rsi
    rcx = v7339;

    // 0x14193467d: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7371;

    // 0x141934697: sub rcx, r8
    rcx = v7383;

    // 0x1419346a7: imul r9, r10
    r9 = v7415;

    // 0x1419346bf: add rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x1419346c9: add rax, rsi
    rax = v7457;

    // 0x1419346cf: add rax, r8
    rax = v7473;

    // 0x1419346d5: add rax, r10
    rax = v7489;

    // 0x1419346f0: pop rbp
    rbp = v2057;

    // 0x14163d1c9: mov rbp, rsp
    rbp = v7536;

    // 0x14163d1e6: mov rax, rsi
    rax = v7558;

    // 0x14163d1fd: mov r8, qword ptr [r12 + 0x198]
    r8 = v7306;

    // 0x14163d222: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14163d231: mov rdx, rax
    rdx = v7662;

    // 0x14163d23f: mov r9, rcx
    r9 = v7658;

    // 0x14163d24f: mov rdx, rax
    rdx = v7662;

    // 0x14163d255: mov rcx, rdx
    rcx = v7702;

    // 0x14163d26f: add r10, rsi
    r10 = v7734;

    // 0x14163d2a9: mov r11, r9
    r11 = v7689;

    // 0x14163d2bf: mov r9, rsi
    r9 = v7835;

    // 0x14163d2d2: sub rdx, rcx
    rdx = v7848;

    // 0x14163d2e9: add r10, rcx
    r10 = v7874;

    // 0x14163d2f0: add r10, rsi
    r10 = v7893;

    // 0x14163d304: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14163d30f: mov rdx, rax
    rdx = v7935;

    // 0x14163d340: sub rdi, rsi
    rdi = v8003;

    // 0x14163d353: add r10, rsi
    r10 = v8029;

    // 0x14163d35e: add r10, rdx
    r10 = v8037;

    // 0x14163d3aa: add r15, rdx
    r15 = v8081;

    // 0x14163d3ce: mov r10, r8
    r10 = v7614;

    // 0x14163d3db: sub rax, rdx
    rax = v8201;

    // 0x14163d3ee: add r15, rdx
    r15 = v8227;

    // 0x14163d3f5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6964;

    // 0x14163d3fd: mov rdi, r8
    rdi = v8247;

    // 0x14163d40e: mov rax, rdi
    rax = v8251;

    // 0x14163d414: mov rcx, rax
    rcx = v8262;

    // 0x14163d417: add r15, rsi
    r15 = v8235;

    // 0x14163d449: mov rdi, rdx
    rdi = v8329;

    // 0x14163d45b: add rax, rcx
    rax = v8267;

    // 0x14163d48b: mov r13, rax
    r13 = v8352;

    // 0x14163d492: mov rsi, rax
    rsi = v8352;

    // 0x14163d4dd: mov rdx, rax
    rdx = v8352;

    // 0x14163d551: mov rax, qword ptr [rbp - 0x80]
    rax = v7660;

    // 0x14163d558: mov rcx, rdx
    rcx = v8748;

    // 0x14163d575: mov r13, qword ptr [rbp - 0x88]
    r13 = v7614;

    // 0x14163d582: mov rbx, qword ptr [rbp - 8]
    rbx = v7816;

    // 0x14163d58a: sub rcx, rdx
    rcx = v8807;

    // 0x14163d59a: add rdx, rax
    rdx = v8768;

    // 0x14163d5af: add rdi, rsi
    rdi = v8849;

    // 0x14163d5b2: mov r14, qword ptr [rbp - 0x60]
    r14 = v6636;

    // 0x14163d5b6: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x14163d5c7: mov rsi, rcx
    rsi = v8871;

    // 0x14163d5ca: mov r11, rcx
    r11 = v8871;

    // 0x14163d5cd: xor rsi, rax
    rsi = t60;

    // 0x14163d5d0: imul rsi, rax
    rsi = t61;

    // 0x14163d5d4: mov rcx, rsi
    rcx = v8886;

    // 0x14163d5d7: shr rcx, 0x3c
    rcx = t62;

    // 0x14163d5db: mov rdx, rsi
    rdx = v8886;

    // 0x14163d5de: shr rdx, 0x20
    rdx = t63;

    // 0x14163d5e2: shr rdx, cl
    rdx = t64;

    // 0x14163d5ef: mov r9, r11
    r9 = v8877;

    // 0x14163d5f2: xor r9, r8
    r9 = t65;

    // 0x14163d5f5: imul r9, r8
    r9 = t66;

    // 0x14163d5f9: mov rcx, r9
    rcx = v8926;

    // 0x14163d5fc: shr rcx, 0x3c
    rcx = t67;

    // 0x14163d600: mov r10, r9
    r10 = v8926;

    // 0x14163d603: shr r10, 0x20
    r10 = t68;

    // 0x14163d607: shr r10, cl
    r10 = t69;

    // 0x14163d60a: xor rdx, rsi
    rdx = t70;

    // 0x14163d60d: imul rdx, rax
    rdx = t71;

    // 0x14163d611: xor r10, r9
    r10 = t72;

    // 0x14163d614: imul r10, r8
    r10 = t73;

    // 0x14163d618: xor r10, rdx
    r10 = t74;

    // 0x14163d625: add rax, r10
    rax = t75;

    // 0x14163d632: mov r8, r11
    r8 = v8877;

    // 0x14163d635: xor r8, rsi
    r8 = t76;

    // 0x14163d638: imul r8, rsi
    r8 = t77;

    // 0x14163d63c: mov rcx, r8
    rcx = v9005;

    // 0x14163d63f: shr rcx, 0x3c
    rcx = t78;

    // 0x14163d643: mov r9, r8
    r9 = v9005;

    // 0x14163d646: shr r9, 0x20
    r9 = t79;

    // 0x14163d64a: shr r9, cl
    r9 = t80;

    // 0x14163d64d: xor r9, r8
    r9 = t81;

    // 0x14163d650: imul r9, rsi
    r9 = t82;

    // 0x14163d654: xor r9, rdx
    r9 = t83;

    // 0x14163d661: xor r8, r9
    r8 = t84;

    // 0x14163d66e: mov r9, r11
    r9 = v8877;

    // 0x14163d675: xor r9, rsi
    r9 = t85;

    // 0x14163d678: imul r9, rsi
    r9 = t86;

    // 0x14163d67c: mov rcx, r9
    rcx = v9083;

    // 0x14163d67f: shr rcx, 0x3c
    rcx = t87;

    // 0x14163d683: mov r10, r9
    r10 = v9083;

    // 0x14163d686: shr r10, 0x20
    r10 = t88;

    // 0x14163d68a: shr r10, cl
    r10 = t89;

    // 0x14163d68d: xor r10, r9
    r10 = t90;

    // 0x14163d690: imul r10, rsi
    r10 = t91;

    // 0x14163d694: xor r10, rdx
    r10 = t92;

    // 0x14163d6a1: xor rcx, r10
    rcx = t93;

    // 0x14163d6a6: or rcx, r8
    rcx = t94;

    // 0x14163d6a9: sete sil
    rsi = t95;

    // 0x14163d6b7: mov r9, r11
    r9 = v8877;

    // 0x14163d6ba: xor r9, r8
    r9 = t96;

    // 0x14163d6bd: imul r9, r8
    r9 = t97;

    // 0x14163d6c1: mov rcx, r9
    rcx = v9166;

    // 0x14163d6c4: shr rcx, 0x3c
    rcx = t98;

    // 0x14163d6c8: mov r10, r9
    r10 = v9166;

    // 0x14163d6cb: shr r10, 0x20
    r10 = t99;

    // 0x14163d6cf: shr r10, cl
    r10 = t100;

    // 0x14163d6d2: mov r11, qword ptr [r14]
    r11 = v6601;

    // 0x14163d6d9: mov r11, qword ptr [r14 + 8]
    r11 = v6034;

    // 0x14163d6e4: mov r11, qword ptr [r14 + 0x30]
    r11 = v6131;

    // 0x14163d6ef: mov r11, qword ptr [r14 + 0x50]
    r11 = v2054;

    // 0x14163d6fa: mov r11, qword ptr [r14 + 0xe8]
    r11 = v6811;

    // 0x14163d708: mov r11, qword ptr [r14 + 0x150]
    r11 = v2403;

    // 0x14163d713: mov r11, qword ptr [r14 + 0x170]
    r11 = v7211;

    // 0x14163d721: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7623;

    // 0x14163d725: mov r11, qword ptr [rbp - 0x20]
    r11 = v7674;

    // 0x14163d732: xor r10, r9
    r10 = t101;

    // 0x14163d735: imul r10, r8
    r10 = t102;

    // 0x14163d739: xor r10, rdx
    r10 = t103;

    // 0x14163d74b: sete dl
    rdx = t104;

    // 0x14163d74e: mov r9, rdx
    r9 = v9332;

    // 0x14163d75b: mov r12, qword ptr [rbp - 0x50]
    r12 = v7558;

    // 0x14163d75f: mov r8, r12
    r8 = v9338;

    // 0x14163d769: mov rcx, r8
    rcx = v9349;

    // 0x14163d770: mov r11, r8
    r11 = v9349;

    // 0x14163d77a: and r9d, esi
    r9 = t105;

    // 0x14163d77d: mov r14, r9
    r14 = v9379;

    // 0x14163d795: mov rsi, r12
    rsi = v9338;

    // 0x14163d79f: mov rcx, rsi
    rcx = v9421;

    // 0x14163d7a6: mov r8, rsi
    r8 = v9421;

    // 0x14163d7d1: mov r9, r12
    r9 = v9338;

    // 0x14163d7db: mov rcx, r9
    rcx = v9488;

    // 0x14163d7e2: mov rsi, r9
    rsi = v9488;

    // 0x14163d800: mov r9, r12
    r9 = v9338;

    // 0x14163d80a: mov rcx, r9
    rcx = v9546;

    // 0x14163d811: mov r10, r9
    r10 = v9546;

    // 0x14163d842: imul rax, r14
    rax = t106;

    // 0x14163d846: mov r10, rbx
    r10 = v8815;

    // 0x14163d856: sub r14, rax
    r14 = t107;

    // 0x14163d874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7742;

    // 0x14163d88a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7905;

    // 0x14163d8a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8060;

    // 0x14163d8ba: mov rsi, r12
    rsi = v9338;

    // 0x14163d8c4: mov rcx, rsi
    rcx = v9736;

    // 0x14163d8cb: mov r8, rsi
    r8 = v9736;

    // 0x14163d8f4: add r14, rax
    r14 = v9618;

    // 0x14163d8f7: sub r8, r14
    r8 = t108;

    // 0x14163d904: add rsi, r8
    rsi = t109;

    // 0x14163d90b: add rsi, r14
    rsi = v9814;

    // 0x14163d918: mov r11, qword ptr [rbp - 0x70]
    r11 = v8247;

    // 0x14163d91c: mov rax, r11
    rax = v9854;

    // 0x14163d91f: xor rax, rdi
    rax = v9852;

    // 0x14163d926: mov rcx, rax
    rcx = v9865;

    // 0x14163d92d: mov rdx, rax
    rdx = v9865;

    // 0x14163d944: mov r10, r11
    r10 = v9854;

    // 0x14163d947: xor r10, r8
    r10 = v9901;

    // 0x14163d94e: mov rcx, r10
    rcx = v9912;

    // 0x14163d955: mov rax, r10
    rax = v9912;

    // 0x14163d977: mov r8, r11
    r8 = v9854;

    // 0x14163d97a: xor r8, rdi
    r8 = v9963;

    // 0x14163d981: mov rcx, r8
    rcx = v9974;

    // 0x14163d988: mov r10, r8
    r10 = v9974;

    // 0x14163d9b6: mov r14, r13
    r14 = v8798;

    // 0x14163d9bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v8136;

    // 0x14163d9cd: sub rdi, rsi
    rdi = t110;

    // 0x14163d9ef: mov r9, r11
    r9 = v9854;

    // 0x14163d9f2: mov r10, r11
    r10 = v9854;

    // 0x14163d9f5: xor r10, r8
    r10 = v10095;

    // 0x14163d9fc: mov rcx, r10
    rcx = v10108;

    // 0x14163da03: mov r11, r10
    r11 = v10108;

    // 0x14163da2b: mov r15, r8
    r15 = v10172;

    // 0x14163da38: mov r10, r9
    r10 = v10097;

    // 0x14163da3b: xor r10, r8
    r10 = v10176;

    // 0x14163da42: mov rcx, r10
    rcx = v10187;

    // 0x14163da49: mov r11, r10
    r11 = v10187;

    // 0x14163da50: shr r11, cl
    r11 = v10202;

    // 0x14163da59: mov r9, r15
    r9 = v10218;

    // 0x14163da6d: mov rax, r11
    rax = v10238;

    // 0x14163da70: sub rax, rsi
    rax = t111;

    // 0x14163da73: sub rax, rdi
    rax = v10258;

    // 0x14163da80: mov r10, r12
    r10 = v9338;

    // 0x14163da8a: mov rcx, r10
    rcx = v10285;

    // 0x14163da91: mov r13, r10
    r13 = v10285;

    // 0x14163daa5: add rdx, rax
    rdx = t112;

    // 0x14163dab9: mov r8, r12
    r8 = v9338;

    // 0x14163dac3: mov rcx, r8
    rcx = v10346;

    // 0x14163daca: mov r10, r8
    r10 = v10346;

    // 0x14163daf5: mov rbx, r12
    rbx = v9338;

    // 0x14163daff: mov rcx, rbx
    rcx = v10413;

    // 0x14163db06: mov r8, rbx
    r8 = v10413;

    // 0x14163db24: mov rbx, r12
    rbx = v9338;

    // 0x14163db2e: mov rcx, rbx
    rcx = v10471;

    // 0x14163db35: mov r15, rbx
    r15 = v10471;

    // 0x14163db6a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7837;

    // 0x14163db78: add rax, rsi
    rax = v9844;

    // 0x14163db85: sub r8, rax
    r8 = t113;

    // 0x14163dba1: mov r10, rcx
    r10 = v10606;

    // 0x14163dbae: mov r11, r12
    r11 = v9338;

    // 0x14163dbb8: mov rcx, r11
    rcx = v10626;

    // 0x14163dbbf: mov rbx, r11
    rbx = v10626;

    // 0x14163dbd3: mov rcx, rbx
    rcx = v10666;

    // 0x14163dbd6: sub rcx, rsi
    rcx = t114;

    // 0x14163dbd9: sub rcx, rdi
    rcx = v10675;

    // 0x14163dbdc: sub rcx, rdx
    rcx = v10683;

    // 0x14163dbdf: sub rcx, r8
    rcx = v10691;

    // 0x14163dbec: add rsi, rcx
    rsi = t115;

    // 0x14163dbef: add rax, qword ptr [rbp - 0x78]
    rax = t116;

    // 0x14163dbf3: add rax, r8
    rax = v10717;

    // 0x14163dc00: add r12, rax
    r12 = t117;

    // 0x14163dc03: mov r13, r10
    r13 = v10613;

    // 0x14163dc11: add r12, rsi
    r12 = v10735;

    // 0x14163dc18: mov rdx, r14
    rdx = v10039;

    // 0x14163dc23: mov rax, qword ptr [rbp - 0x18]
    rax = v9676;

    // 0x14163dc2a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9208;

    // 0x14163dc31: sub rsi, rax
    rsi = v10807;

    // 0x14163dc34: mov rcx, rsi
    rcx = v10809;

    // 0x14163dc37: mov r8, rsi
    r8 = v10809;

    // 0x14163dc3a: mov r11, qword ptr [rbp - 0x20]
    r11 = v9379;

    // 0x14163dc3e: imul rcx, r11
    rcx = t118;

    // 0x14163dc42: add rax, rcx
    rax = v10823;

    // 0x14163dc45: mov r10, qword ptr [rbp - 0x28]
    r10 = v9778;

    // 0x14163dc49: or r10, qword ptr [rbp - 0x40]
    r10 = v9641;

    // 0x14163dc4d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8877;

    // 0x14163dc51: sub rsi, rax
    rsi = t119;

    // 0x14163dc5c: add rcx, rsi
    rcx = v10823;

    // 0x14163dc5f: mov rdi, rsi
    rdi = v10854;

    // 0x14163dc62: sub r8, rcx
    r8 = t120;

    // 0x14163dc6c: mov rcx, r9
    rcx = v10225;

    // 0x14163dc6f: mov r14, qword ptr [rbp - 8]
    r14 = v10062;

    // 0x14163dc73: or rcx, r14
    rcx = v10900;

    // 0x14163dc7a: mov rcx, rdx
    rcx = v10779;

    // 0x14163dc83: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9693;

    // 0x14163dc8a: sub rsi, rax
    rsi = t121;

    // 0x14163dc8d: lea rcx, [rax + rdi]
    rcx = v10827;

    // 0x14163dc91: sub rsi, rdi
    rsi = v10939;

    // 0x14163dc94: add rcx, r8
    rcx = v10947;

    // 0x14163dc97: sub rsi, r8
    rsi = v10949;

    // 0x14163dc9a: or r13, qword ptr [rbp - 0x10]
    r13 = v10578;

    // 0x14163dca6: add rsi, rcx
    rsi = v10957;

    // 0x14163dca9: mov rax, qword ptr [rbp - 0x60]
    rax = v6636;

    // 0x14163dcb4: mov rax, qword ptr [rbp - 0x38]
    rax = v9710;

    // 0x14163dcb8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9221;

    // 0x14163dcbf: sub rdx, rax
    rdx = v11029;

    // 0x14163dcc2: or r14, r11
    r14 = v10821;

    // 0x14163dcc5: or r14, r10
    r14 = v11039;

    // 0x14163dcc8: mov r11, r14
    r11 = v11046;

    // 0x14163dccb: or r11, r9
    r11 = v11053;

    // 0x14163dcce: imul rdx, r11
    rdx = t122;

    // 0x14163dcd2: mov r15, qword ptr [rbp - 0x68]
    r15 = v9260;

    // 0x14163dcd6: sub r15, rax
    r15 = v11066;

    // 0x14163dcdd: sub r15, rdx
    r15 = t123;

    // 0x14163dce0: add rdx, rax
    rdx = v11062;

    // 0x14163dce7: add r15, rdx
    r15 = v11095;

    // 0x14163dcea: mov r8, qword ptr [rbp - 0x18]
    r8 = v9676;

    // 0x14163dcee: mov rsi, r8
    rsi = v11115;

    // 0x14163dcf1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9234;

    // 0x14163dcf8: or rsi, rdi
    rsi = v11119;

    // 0x14163dcfb: lea r12, [r8 + rdi]
    r12 = v11119;

    // 0x14163dcff: mov r13, r12
    r13 = v11128;

    // 0x14163dd05: mov rsi, rdi
    rsi = v11119;

    // 0x14163dd12: and rsi, rdx
    rsi = t124;

    // 0x14163dd15: and r13, rdx
    r13 = t125;

    // 0x14163dd1c: mov rax, rdi
    rax = v11119;

    // 0x14163dd1f: shr rax, 0x21
    rax = t126;

    // 0x14163dd26: or ecx, eax
    rcx = t127;

    // 0x14163dd2b: adc r8d, eax
    r8 = t128;

    // 0x14163dd34: sbb r8d, ecx
    r8 = t129;

    // 0x14163dd37: shl r8, 0x21
    r8 = t130;

    // 0x14163dd3b: or r8, r12
    r8 = v11225;

    // 0x14163dd3e: mov r10, qword ptr [rbp - 0x30]
    r10 = v9693;

    // 0x14163dd42: mov rax, r10
    rax = v11239;

    // 0x14163dd45: or rax, rdi
    rax = v11119;

    // 0x14163dd48: lea rsi, [r10 + rdi]
    rsi = v11119;

    // 0x14163dd4c: mov rcx, rsi
    rcx = v11250;

    // 0x14163dd52: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9247;

    // 0x14163dd59: sub rdx, r8
    rdx = t131;

    // 0x14163dd5c: imul rdx, r11
    rdx = t132;

    // 0x14163dd6a: mov r13, r10
    r13 = v11239;

    // 0x14163dd70: and rcx, r9
    rcx = t133;

    // 0x14163dd73: mov r12, r10
    r12 = v11239;

    // 0x14163dd7a: shr rdi, 0x24
    rdi = t134;

    // 0x14163dd81: or eax, edi
    rax = t135;

    // 0x14163dd86: adc r12d, edi
    r12 = t136;

    // 0x14163dd8f: sbb r12d, eax
    r12 = t137;

    // 0x14163dd92: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6636;

    // 0x14163dd9a: shl r12, 0x24
    r12 = t138;

    // 0x14163dd9e: or r12, rsi
    r12 = v11374;

    // 0x14163dda1: sub r12, r8
    r12 = t139;

    // 0x14163dda4: lea rax, [rdx + r8]
    rax = t140;

    // 0x14163dda8: sub r12, rdx
    r12 = t141;

    // 0x14163ddab: mov r8, qword ptr [rbp - 0x58]
    r8 = v10973;

    // 0x14163ddb3: add r12, rax
    r12 = v11396;

    // 0x14163ddbd: mov r12, rcx
    r12 = v11361;

    // 0x14163ddca: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8247;

    // 0x14163ddce: mov rax, rdx
    rax = v11435;

    // 0x14163ddd5: add rax, qword ptr [rbp - 0xd0]
    rax = v8748;

    // 0x14163de04: add rdi, rax
    rdi = v11451;

    // 0x14163de07: sub rcx, rax
    rcx = v11463;

    // 0x14163de0a: sub rsi, rax
    rsi = v11474;

    // 0x14163de0d: mov r15, qword ptr [rbp - 8]
    r15 = v10062;

    // 0x14163de15: add rdi, rcx
    rdi = v11504;

    // 0x14163de18: sub rsi, rcx
    rsi = v11494;

    // 0x14163de1b: mov rax, r8
    rax = v11406;

    // 0x14163de1e: mov r9, qword ptr [rbp - 0x90]
    r9 = v10225;

    // 0x14163de25: or rax, r9
    rax = v11526;

    // 0x14163de2c: add rsi, rdi
    rsi = v11508;

    // 0x14163de37: or rax, r14
    rax = v11046;

    // 0x14163de3a: imul rax, qword ptr [rbp - 0x68]
    rax = t142;

    // 0x14163de3f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9710;

    // 0x14163de43: add rax, rdx
    rax = v11565;

    // 0x14163de4e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9273;

    // 0x14163de55: sub rcx, r10
    rcx = v11590;

    // 0x14163de58: imul rcx, r11
    rcx = t143;

    // 0x14163de5c: sub rdx, r10
    rdx = v11569;

    // 0x14163de5f: sub rdx, rcx
    rdx = t144;

    // 0x14163de66: add rdx, rcx
    rdx = v11600;

    // 0x14163de69: add rdx, r10
    rdx = v11624;

    // 0x14163de89: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9195;

    // 0x14163de8d: add rax, rsi
    rax = v11665;

    // 0x14163deaa: mov r11, qword ptr [rbp - 0x98]
    r11 = v10613;

    // 0x14163deb5: add rdx, rcx
    rdx = v11687;

    // 0x14163dee2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9379;

    // 0x14163dee6: imul rax, rcx
    rax = t145;

    // 0x14163def4: imul rsi, rcx
    rsi = t146;

    // 0x14163df02: add rcx, rsi
    rcx = t147;

    // 0x14163df0a: sub rsi, rcx
    rsi = v11759;

    // 0x14163df17: add rdi, rsi
    rdi = t148;

    // 0x14163df1f: sub rsi, rdi
    rsi = v11777;

    // 0x14163df2c: add r8, rsi
    r8 = t149;

    // 0x14163df33: sub rsi, r8
    rsi = v11799;

    // 0x14163df40: add rdx, rsi
    rdx = t150;

    // 0x14163df47: sub rsi, rdx
    rsi = v11821;

    // 0x14163df54: add r9, rsi
    r9 = t151;

    // 0x14163df5c: sub rsi, r9
    rsi = v11843;

    // 0x14163df69: add r10, rsi
    r10 = t152;

    // 0x14163df70: add rax, qword ptr [rbp - 0x80]
    rax = t153;

    // 0x14163df74: add rax, rcx
    rax = v11887;

    // 0x14163df77: add rax, rdi
    rax = v11895;

    // 0x14163df7a: add rax, r8
    rax = v11903;

    // 0x14163df7d: add rax, rdx
    rax = v11911;

    // 0x14163df80: add rax, r9
    rax = v11919;

    // 0x14163df83: add rax, r10
    rax = v11927;

    // 0x14163df90: add rcx, rax
    rcx = t154;

    // 0x14163df93: add rcx, qword ptr [rbp - 0x48]
    rcx = t155;

    // 0x14163df9e: pop rbp
    rbp = v7531;

    // 0x1404651ba: mov rsp, r12
    rsp = v11431;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10995;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11107;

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
    r9 = v11412;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11539;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7045;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11571;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11993;

    // 0x14014ff7b: mov rax, rcx
    rax = v11987;

    // 0x14014ff88: mov r10, rsi
    r10 = v12121;

    // 0x14014ff8b: imul r10, r8
    r10 = t156;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12129;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t157;

    // 0x14014ff96: mov rcx, r10
    rcx = v12129;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t158;

    // 0x14014ff9d: shr rbx, cl
    rbx = t159;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12043;

    // 0x14014ffa3: xor rbx, r10
    rbx = t160;

    // 0x14014ffa6: imul rbx, r8
    rbx = t161;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t162;

    // 0x14014ffad: shl rax, 0x30
    rax = t163;

    // 0x14014ffb1: or rax, r9
    rax = t164;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t165;

    // 0x14014ffc9: neg rcx
    rcx = t166;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t167;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t168;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t169;

    // 0x14014fff8: imul rdx, rbx
    rdx = t170;

    // 0x140150003: sub r9, rdx
    r9 = t171;

    // 0x140150006: mov rdx, rax
    rdx = v12185;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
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
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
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
    *(uint8_t*)0x7fff001fee97 = t186;
    *(uint8_t*)0x7fff001fee96 = t187;
    *(uint8_t*)0x7fff001fee95 = t188;
    *(uint8_t*)0x7fff001fee94 = t189;
    *(uint8_t*)0x7fff001fee93 = t190;
    *(uint8_t*)0x7fff001fee92 = t191;
    *(uint8_t*)0x7fff001fee91 = t192;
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
    *(uint8_t*)0x7fff001feecf = t193;
    *(uint8_t*)0x7fff001feece = t194;
    *(uint8_t*)0x7fff001feecd = t195;
    *(uint8_t*)0x7fff001feecc = t196;
    *(uint8_t*)0x7fff001feecb = t197;
    *(uint8_t*)0x7fff001feeca = t198;
    *(uint8_t*)0x7fff001feec9 = t199;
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
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001fef2f = t207;
    *(uint8_t*)0x7fff001fef2e = t208;
    *(uint8_t*)0x7fff001fef2d = t209;
    *(uint8_t*)0x7fff001fef2c = t210;
    *(uint8_t*)0x7fff001fef2b = t211;
    *(uint8_t*)0x7fff001fef2a = t212;
    *(uint8_t*)0x7fff001fef29 = t213;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t214;
    *(uint8_t*)0x7fff001fef3e = t215;
    *(uint8_t*)0x7fff001fef3d = t216;
    *(uint8_t*)0x7fff001fef3c = t217;
    *(uint8_t*)0x7fff001fef3b = t218;
    *(uint8_t*)0x7fff001fef3a = t219;
    *(uint8_t*)0x7fff001fef39 = t220;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t221;
    *(uint8_t*)0x7fff001fef46 = t222;
    *(uint8_t*)0x7fff001fef45 = t223;
    *(uint8_t*)0x7fff001fef44 = t224;
    *(uint8_t*)0x7fff001fef43 = t225;
    *(uint8_t*)0x7fff001fef42 = t226;
    *(uint8_t*)0x7fff001fef41 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t242;
    *(uint8_t*)0x7fff001fef9e = t243;
    *(uint8_t*)0x7fff001fef9d = t244;
    *(uint8_t*)0x7fff001fef9c = t245;
    *(uint8_t*)0x7fff001fef9b = t246;
    *(uint8_t*)0x7fff001fef9a = t247;
    *(uint8_t*)0x7fff001fef99 = t248;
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
    *(uint8_t*)0x7fff001fefb7 = t249;
    *(uint8_t*)0x7fff001fefb6 = t250;
    *(uint8_t*)0x7fff001fefb5 = t251;
    *(uint8_t*)0x7fff001fefb4 = t252;
    *(uint8_t*)0x7fff001fefb3 = t253;
    *(uint8_t*)0x7fff001fefb2 = t254;
    *(uint8_t*)0x7fff001fefb1 = t255;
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

    // 0x1403d2218: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402195d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402195e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141933857: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14193388e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5fcfd36acf74a017;

    // 0x141933895: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2824;

    // 0x1419338a9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5fcfd36acf74a018;

    // 0x1419338e1: cmp r15, r9
    *(bytes<0>*)<sym> = 0x47584b4261a642f9;

    // 0x1419338f4: cmp r15, r9
    *(bytes<0>*)<sym> = 0x47584b4261a642fa;

    // 0x14193392e: cmp r15, r9
    *(bytes<0>*)<sym> = 0x13b3f9d0eb2bf306;

    // 0x14193393b: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141933955: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3044;

    // 0x1419339b1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1419339e9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x141933a14: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2966;

    // 0x141933a42: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x141933a46: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t256;
    *(uint8_t*)0x7fff001fed26 = t257;
    *(uint8_t*)0x7fff001fed25 = t258;
    *(uint8_t*)0x7fff001fed24 = t259;
    *(uint8_t*)0x7fff001fed23 = t260;
    *(uint8_t*)0x7fff001fed22 = t261;
    *(uint8_t*)0x7fff001fed21 = t262;
    *(uint64_t*)0x7fff001fed20 = v3353;

    // 0x141933af5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141933aff: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3554;

    // 0x141933b18: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xeb;
    *(uint8_t*)0x7fff001fed2e = 0x88;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0xae;
    *(uint8_t*)0x7fff001fed2a = 0x53;
    *(uint8_t*)0x7fff001fed29 = 0x54;
    *(uint64_t*)0x7fff001fed28 = v3647;

    // 0x141933b77: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3756;

    // 0x141933c9c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa1d4a477217d81cb;

    // 0x141933cac: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4116;

    // 0x141933d0c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x141933d21: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4270;

    // 0x141933d4b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4325;

    // 0x141933d94: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4412;

    // 0x141933dae: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x141933de9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x30554c1a6934aaa;

    // 0x141933df3: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4536;

    // 0x141933dfb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t263;
    *(uint8_t*)0x7fff001fedfe = t264;
    *(uint8_t*)0x7fff001fedfd = t265;
    *(uint8_t*)0x7fff001fedfc = t266;
    *(uint8_t*)0x7fff001fedfb = t267;
    *(uint8_t*)0x7fff001fedfa = t268;
    *(uint8_t*)0x7fff001fedf9 = t269;
    *(uint64_t*)0x7fff001fedf8 = v4549;

    // 0x141933e03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t270;
    *(uint8_t*)0x7fff001fed7e = t271;
    *(uint8_t*)0x7fff001fed7d = t272;
    *(uint8_t*)0x7fff001fed7c = t273;
    *(uint8_t*)0x7fff001fed7b = t274;
    *(uint8_t*)0x7fff001fed7a = t275;
    *(uint8_t*)0x7fff001fed79 = t276;
    *(uint64_t*)0x7fff001fed78 = v4562;

    // 0x141933e12: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t277;
    *(uint8_t*)0x7fff001fed76 = t278;
    *(uint8_t*)0x7fff001fed75 = t279;
    *(uint8_t*)0x7fff001fed74 = t280;
    *(uint8_t*)0x7fff001fed73 = t281;
    *(uint8_t*)0x7fff001fed72 = t282;
    *(uint8_t*)0x7fff001fed71 = t283;
    *(uint64_t*)0x7fff001fed70 = v4577;

    // 0x141933e27: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t284;
    *(uint8_t*)0x7fff001fee1e = t285;
    *(uint8_t*)0x7fff001fee1d = t286;
    *(uint8_t*)0x7fff001fee1c = t287;
    *(uint8_t*)0x7fff001fee1b = t288;
    *(uint8_t*)0x7fff001fee1a = t289;
    *(uint8_t*)0x7fff001fee19 = t290;
    *(uint64_t*)0x7fff001fee18 = v4592;

    // 0x141933e32: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t291;
    *(uint8_t*)0x7fff001fed86 = t292;
    *(uint8_t*)0x7fff001fed85 = t293;
    *(uint8_t*)0x7fff001fed84 = t294;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v4605;

    // 0x141933e40: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v4618;

    // 0x141933e4b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t305;
    *(uint8_t*)0x7fff001fed4e = t306;
    *(uint8_t*)0x7fff001fed4d = t307;
    *(uint8_t*)0x7fff001fed4c = t308;
    *(uint8_t*)0x7fff001fed4b = t309;
    *(uint8_t*)0x7fff001fed4a = t310;
    *(uint8_t*)0x7fff001fed49 = t311;
    *(uint64_t*)0x7fff001fed48 = v4631;

    // 0x141933e64: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4648;

    // 0x141933e76: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4663;

    // 0x141933e81: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4676;

    // 0x141933eb5: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4731;

    // 0x141933ec3: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x95;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0x12;
    *(uint8_t*)0x7fff001fed33 = 0xd2;
    *(uint8_t*)0x7fff001fed32 = 0xa;
    *(uint8_t*)0x7fff001fed31 = 0x82;
    *(uint64_t*)0x7fff001fed30 = v4760;

    // 0x141933f77: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4969;

    // 0x141933f98: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5009;

    // 0x141933ff5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5117;

    // 0x141934041: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0xca;
    *(uint8_t*)0x7fff001fed15 = 0xc8;
    *(uint8_t*)0x7fff001fed14 = 0xb;
    *(uint8_t*)0x7fff001fed13 = 0xe4;
    *(uint8_t*)0x7fff001fed12 = 0x2b;
    *(uint8_t*)0x7fff001fed11 = 0xf5;
    *(uint64_t*)0x7fff001fed10 = v5203;

    // 0x14193404b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5216;

    // 0x141934179: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5576;

    // 0x1419341be: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5662;

    // 0x1419341fc: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5611;

    // 0x141934206: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5767;

    // 0x14193428a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5970;

    // 0x1419342a6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6010;

    // 0x141934330: or edi, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x141934333: cmp rdx, rsi
    *(bytes<0>*)<sym> = t313;

    // 0x141934336: adc r11d, r9d
    *(bytes<0>*)<sym> = t314;

    // 0x14193433c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6173;

    // 0x14193433f: sbb r11d, edi
    *(bytes<0>*)<sym> = t315;

    // 0x14193434d: mov eax, ecx
    *(bytes<0>*)<sym> = t316;

    // 0x141934352: lea r9d, [r10 + rcx]
    *(bytes<0>*)<sym> = t316;

    // 0x141934363: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t317;
    *(uint8_t*)0x7fff001fee1e = t318;
    *(uint8_t*)0x7fff001fee1d = t319;
    *(uint8_t*)0x7fff001fee1c = t320;
    *(uint8_t*)0x7fff001fee1b = t321;
    *(uint8_t*)0x7fff001fee1a = t322;
    *(uint8_t*)0x7fff001fee19 = t323;
    *(uint64_t*)0x7fff001fee18 = v6288;

    // 0x14193436b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t324;
    *(uint8_t*)0x7fff001fedf6 = t325;
    *(uint8_t*)0x7fff001fedf5 = t326;
    *(uint8_t*)0x7fff001fedf4 = t327;
    *(uint8_t*)0x7fff001fedf3 = t328;
    *(uint8_t*)0x7fff001fedf2 = t329;
    *(uint8_t*)0x7fff001fedf1 = t330;
    *(uint64_t*)0x7fff001fedf0 = v6307;

    // 0x141934374: mov eax, ecx
    *(bytes<0>*)<sym> = t316;

    // 0x141934376: and eax, edx
    *(bytes<0>*)<sym> = t331;

    // 0x141934378: and esi, edx
    *(bytes<0>*)<sym> = t332;

    // 0x141934388: mov r14d, edi
    *(bytes<0>*)<sym> = t333;

    // 0x14193438b: and r14d, edx
    *(bytes<0>*)<sym> = t334;

    // 0x14193438e: lea r8d, [r10 + rdi]
    *(bytes<0>*)<sym> = t333;

    // 0x141934392: or edi, r10d
    *(bytes<0>*)<sym> = t333;

    // 0x141934397: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193439f: cmp r9d, esi
    *(bytes<0>*)<sym> = t335;

    // 0x1419343ac: and esi, edx
    *(bytes<0>*)<sym> = t336;

    // 0x1419343b1: sub r8d, r15d
    *(bytes<0>*)<sym> = t337;

    // 0x1419343b4: and edx, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x1419343c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t339;
    *(uint8_t*)0x7fff001fede6 = t340;
    *(uint8_t*)0x7fff001fede5 = t341;
    *(uint8_t*)0x7fff001fede4 = t342;
    *(uint8_t*)0x7fff001fede3 = t343;
    *(uint8_t*)0x7fff001fede2 = t344;
    *(uint8_t*)0x7fff001fede1 = t345;
    *(uint64_t*)0x7fff001fede0 = v6481;

    // 0x1419343d1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6501;

    // 0x1419343d8: or r8d, eax
    *(bytes<0>*)<sym> = t346;

    // 0x1419343dd: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419343e9: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419343fc: cmp edx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x141934406: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v6601;

    // 0x141934409: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v6034;

    // 0x14193440d: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
    *(uint64_t*)0x7fff001fee70 = v6131;

    // 0x141934417: add edi, r15d
    *(bytes<0>*)<sym> = t362;

    // 0x14193441a: neg edi
    *(bytes<0>*)<sym> = t363;

    // 0x14193441e: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t364;

    // 0x141934427: and edx, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x14193442a: or edx, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x14193442c: add edx, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x141934433: add eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t346;

    // 0x141934439: sub eax, edx
    *(bytes<0>*)<sym> = t368;

    // 0x141934483: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v6811;

    // 0x141934503: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6964;

    // 0x141934556: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v7045;

    // 0x1419345e8: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
    *(uint64_t*)0x7fff001fefb0 = v7211;

    // 0x141934640: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7306;

    // 0x14163d1c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v7531;

    // 0x14163d1d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7558;

    // 0x14163d1f7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30;

    // 0x14163d20c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7623;

    // 0x14163d21c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb8073029f00ee88;

    // 0x14163d23b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7674;

    // 0x14163d272: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7742;

    // 0x14163d2a2: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x781a0101;

    // 0x14163d2b8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6c0cc01192da3b78;

    // 0x14163d2e5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v7660;

    // 0x14163d2f3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7905;

    // 0x14163d335: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v7816;

    // 0x14163d356: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7837;

    // 0x14163d361: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8060;

    // 0x14163d39f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xa998e1a9079c6120;

    // 0x14163d3a6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8136;

    // 0x14163d3d1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0x40;
    *(uint8_t*)0x7fff001fedad = 0x9;
    *(uint8_t*)0x7fff001fedac = 0xf9;
    *(uint8_t*)0x7fff001fedab = 0x87;
    *(uint8_t*)0x7fff001fedaa = 0xe6;
    *(uint8_t*)0x7fff001feda9 = 0x25;
    *(uint64_t*)0x7fff001feda8 = v7614;

    // 0x14163d42c: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8247;

    // 0x14163d4a1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4b4: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x14163d4f2: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d502: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d513: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d521: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d54a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x33;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0x49;
    *(uint8_t*)0x7fff001fed64 = 0xf7;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0x54;
    *(uint8_t*)0x7fff001fed61 = 0xe9;
    *(uint64_t*)0x7fff001fed60 = v8748;

    // 0x14163d671: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t397;
    *(uint8_t*)0x7fff001fedde = t398;
    *(uint8_t*)0x7fff001feddd = t399;
    *(uint8_t*)0x7fff001feddc = t400;
    *(uint8_t*)0x7fff001feddb = t401;
    *(uint8_t*)0x7fff001fedda = t402;
    *(uint8_t*)0x7fff001fedd9 = t403;
    *(uint64_t*)0x7fff001fedd8 = v8877;

    // 0x14163d6d5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xd5;
    *(uint8_t*)0x7fff001fedbe = 0xdc;
    *(uint8_t*)0x7fff001fedbd = 0x7d;
    *(uint8_t*)0x7fff001fedbc = 0x2;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0x22;
    *(uint8_t*)0x7fff001fedb9 = 0x6e;
    *(uint64_t*)0x7fff001fedb8 = v9195;

    // 0x14163d6dd: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v9208;

    // 0x14163d6e8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t411;
    *(uint8_t*)0x7fff001fed86 = t412;
    *(uint8_t*)0x7fff001fed85 = t413;
    *(uint8_t*)0x7fff001fed84 = t414;
    *(uint8_t*)0x7fff001fed83 = t415;
    *(uint8_t*)0x7fff001fed82 = t416;
    *(uint8_t*)0x7fff001fed81 = t417;
    *(uint64_t*)0x7fff001fed80 = v9221;

    // 0x14163d6f3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t418;
    *(uint8_t*)0x7fff001fed7e = t419;
    *(uint8_t*)0x7fff001fed7d = t420;
    *(uint8_t*)0x7fff001fed7c = t421;
    *(uint8_t*)0x7fff001fed7b = t422;
    *(uint8_t*)0x7fff001fed7a = t423;
    *(uint8_t*)0x7fff001fed79 = t424;
    *(uint64_t*)0x7fff001fed78 = v9234;

    // 0x14163d701: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v9247;

    // 0x14163d70f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t432;
    *(uint8_t*)0x7fff001fedce = t433;
    *(uint8_t*)0x7fff001fedcd = t434;
    *(uint8_t*)0x7fff001fedcc = t435;
    *(uint8_t*)0x7fff001fedcb = t436;
    *(uint8_t*)0x7fff001fedca = t437;
    *(uint8_t*)0x7fff001fedc9 = t438;
    *(uint64_t*)0x7fff001fedc8 = v9260;

    // 0x14163d71a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t439;
    *(uint8_t*)0x7fff001fed6e = t440;
    *(uint8_t*)0x7fff001fed6d = t441;
    *(uint8_t*)0x7fff001fed6c = t442;
    *(uint8_t*)0x7fff001fed6b = t443;
    *(uint8_t*)0x7fff001fed6a = t444;
    *(uint8_t*)0x7fff001fed69 = t445;
    *(uint64_t*)0x7fff001fed68 = v9273;

    // 0x14163d72d: mov word ptr [r11 + rcx], r14w
    *(uint8_t*)0x600000000431 = 0x1;
    *(uint8_t*)0x600000000430 = 0x1;
    *(uint16_t*)0x600000000430 = 0x101;

    // 0x14163d748: cmp r10, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x14163d77a: and r9d, esi
    *(bytes<0>*)<sym> = t447;

    // 0x14163d780: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v9379;

    // 0x14163d85c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9641;

    // 0x14163d87c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9676;

    // 0x14163d892: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9693;

    // 0x14163d8a8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9710;

    // 0x14163d8df: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8861;

    // 0x14163d8e6: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9778;

    // 0x14163d9d4: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10062;

    // 0x14163da24: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x713b107ae775fff3;

    // 0x14163da66: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xe4;
    *(uint8_t*)0x7fff001fed96 = 0x1b;
    *(uint8_t*)0x7fff001fed95 = 0xd3;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0xc0;
    *(uint8_t*)0x7fff001fed92 = 0x13;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v10238;

    // 0x14163db8b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10578;

    // 0x14163dc06: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10613;

    // 0x14163dc14: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t455;
    *(uint8_t*)0x7fff001fedee = t456;
    *(uint8_t*)0x7fff001feded = t457;
    *(uint8_t*)0x7fff001fedec = t458;
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint64_t*)0x7fff001fede8 = v10760;

    // 0x14163dc58: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10837;

    // 0x14163dc65: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10225;

    // 0x14163dca2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10973;

    // 0x14163dcad: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t455;
    *(uint8_t*)0x7fff001fee46 = t456;
    *(uint8_t*)0x7fff001fee45 = t457;
    *(uint8_t*)0x7fff001fee44 = t458;
    *(uint8_t*)0x7fff001fee43 = t459;
    *(uint8_t*)0x7fff001fee42 = t460;
    *(uint8_t*)0x7fff001fee41 = t461;
    *(uint64_t*)0x7fff001fee40 = v10760;

    // 0x14163dcb0: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v10995;

    // 0x14163dcd9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v11068;

    // 0x14163dd26: or ecx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x14163dd28: cmp r13, rsi
    *(bytes<0>*)<sym> = t477;

    // 0x14163dd2b: adc r8d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x14163dd31: cmp r13, r12
    *(bytes<0>*)<sym> = v11151;

    // 0x14163dd34: sbb r8d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x14163dd81: or eax, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14163dd83: cmp rcx, r13
    *(bytes<0>*)<sym> = v11287;

    // 0x14163dd86: adc r12d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x14163dd8c: cmp rcx, rsi
    *(bytes<0>*)<sym> = v11287;

    // 0x14163dd8f: sbb r12d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x14163dd96: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
    *(uint64_t*)0x7fff001fee70 = v11107;

    // 0x14163ddb6: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v11412;

    // 0x14163de2f: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11539;

    // 0x14163de46: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v11571;

    // 0x14163de6c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
    *(uint64_t*)0x7fff001fefb0 = v11632;

    // 0x14163deb8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11701;

    // 0x14163ded0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11730;

    // 0x1404651bd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x1404651c2;

    // 0x1404651ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x1404651ce;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t511;
    *(uint8_t*)0x7fff001feff6 = t512;
    *(uint8_t*)0x7fff001feff5 = t513;
    *(uint8_t*)0x7fff001feff4 = t514;
    *(uint8_t*)0x7fff001feff3 = t515;
    *(uint8_t*)0x7fff001feff2 = t516;
    *(uint8_t*)0x7fff001feff1 = t517;
    *(uint64_t*)0x7fff001feff0 = v11999;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t518;
    *(uint8_t*)0x7fff001fefee = t519;
    *(uint8_t*)0x7fff001fefed = t520;
    *(uint8_t*)0x7fff001fefec = t521;
    *(uint8_t*)0x7fff001fefeb = t522;
    *(uint8_t*)0x7fff001fefea = t523;
    *(uint8_t*)0x7fff001fefe9 = t524;
    *(uint64_t*)0x7fff001fefe8 = v12007;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint8_t*)0x7fff001fefe3 = t529;
    *(uint8_t*)0x7fff001fefe2 = t530;
    *(uint8_t*)0x7fff001fefe1 = t531;
    *(uint64_t*)0x7fff001fefe0 = v12039;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v12037;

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
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;
```
