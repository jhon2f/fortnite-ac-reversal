# Devirtualized pseudocode — chain driver_14044ae1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044ae1c` |
| seed | `0x7486bdb3a0d24bba` |
| insns_emulated | `3679` |
| expected_insns | `1021` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001848` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6436 |
| stmts after lifting | 2285 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 657 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x60000000184a
```

## CSE common sub-expressions

```
    t1 = (v3401 >> 0x22)
    t2 = (v3468 & v3041)
    t3 = (v4567 ^ v4563)
    t4 = (v4569 * v4563)
    t5 = (v4580 >> 0x3c)
    t6 = (v4608 >> 0xc)
    t7 = zext<?>(v4619)
    t8 = (v4612 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
    t9 = (v4622 ^ v4576)
   t10 = (v4629 * v4563)
   t11 = (v4642 ^ v4640)
   t12 = (v4644 * v4640)
   t13 = (v4655 >> 0x3c)
   t14 = (v4664 >> 0xc)
   t15 = zext<?>(v4675)
   t16 = (v4668 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t17 = (v4678 ^ v4651)
   t18 = (v4685 * v4640)
   t19 = (v4636 ^ v4692)
   t20 = (v4703 + v4696)
   t21 = (v4715 ^ v4713)
   t22 = (v4717 * v4713)
   t23 = (v4728 >> 0x3c)
   t24 = (v4737 >> 0xc)
   t25 = zext<?>(v4748)
   t26 = (v4741 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t27 = (v4751 ^ v4724)
   t28 = (v4758 * v4713)
   t29 = (v4765 ^ v4692)
   t30 = (v4776 ^ v4769)
   t31 = (v4787 ^ v4785)
   t32 = (v4789 * v4785)
   t33 = (v4800 >> 0x3c)
   t34 = (v4809 >> 0xc)
   t35 = zext<?>(v4820)
   t36 = (v4813 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t37 = (v4823 ^ v4796)
   t38 = (v4830 * v4785)
   t39 = (v4837 ^ v4692)
   t40 = (v4848 ^ v4841)
   t41 = (v4850 | v4778)
   t42 = concat(0x0, ((v4869 == 1) ? 0x1 : 0x0))
   t43 = (v4875 ^ v4873)
   t44 = (v4877 * v4873)
   t45 = (v4888 >> 0x3c)
   t46 = (v4897 >> 0xc)
   t47 = zext<?>(v4908)
   t48 = (v4901 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t49 = (v4911 ^ v4884)
   t50 = (v4918 * v4873)
   t51 = (v4925 ^ v4692)
   t52 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5018)
   t54 = (v5019 * v4705)
   t55 = (v5203 - v5026)
   t56 = (v5205 + 0x93aba)
   t57 = (v5232 + v5026)
   t58 = (v5446 - v5438)
   t59 = (v5456 + v5448)
   t60 = (v5705 - v5470)
   t61 = (v5929 - v5470)
   t62 = (v5969 ^ v5965)
   t63 = (v5971 * v5965)
   t64 = (v5982 >> 0x3c)
   t65 = (v6008 >> 0x6)
   t66 = zext<?>(v6019)
   t67 = (v6012 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
   t68 = (v6029 + v5944)
   t69 = (v6022 ^ v5978)
   t70 = (v6039 * v5965)
   t71 = (v6052 ^ v6050)
   t72 = (v6054 * v6050)
   t73 = (v6065 >> 0x3c)
   t74 = (v6074 >> 0x6)
   t75 = zext<?>(v6085)
   t76 = (v6078 >> (zext<64>(extract<7:0>(v6067)) & 0x3f))
   t77 = (v6088 ^ v6061)
   t78 = (v6095 * v6050)
   t79 = (v6046 ^ v6102)
   t80 = (v6113 ^ v6106)
   t81 = (v6124 ^ v6122)
   t82 = (v6126 * v6122)
   t83 = (v6137 >> 0x3c)
   t84 = (v6146 >> 0x6)
   t85 = zext<?>(v6157)
   t86 = (v6150 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
   t87 = (v6160 ^ v6133)
   t88 = (v6167 * v6122)
   t89 = (v6174 ^ v6102)
   t90 = (v6185 ^ v6178)
   t91 = (v6219 - v6211)
   t92 = (v6187 | v6115)
   t93 = concat(extract<63:8>(v6115), ((v6251 == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v6115), 0x0)
   t95 = (v6264 ^ v6262)
   t96 = (v6266 * v6262)
   t97 = (v6277 >> 0x3c)
   t98 = (v6286 >> 0x6)
   t99 = zext<?>(v6297)
  t100 = (v6290 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
  t101 = (v6300 ^ v6273)
  t102 = (v6307 * v6262)
  t103 = (v6314 ^ v6102)
  t104 = concat(0x0, ((v6333 == 1) ? 0x1 : 0x0))
  t105 = (v6350 + v5967)
  t106 = (v5967 ^ v6360)
  t107 = (v6362 * v6360)
  t108 = (v6373 >> 0x3c)
  t109 = (v6382 >> 0x6)
  t110 = zext<?>(v6393)
  t111 = (v6386 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t112 = (v6396 ^ v6369)
  t113 = (v6403 * v6360)
  t114 = (v6410 ^ v6102)
  t115 = (v6421 - v5470)
  t116 = (v6455 + v6447)
  t117 = (v6211 + v2792)
  t118 = (v6481 + v6473)
  t119 = (v6529 - v6531)
  t120 = (v6567 - v6531)
  t121 = (v6569 - v6552)
  t122 = (v6531 + v6589)
  t123 = -(v6589)
  t124 = (v6352 - v2818)
  t125 = concat(extract<63:8>(v6369), 0x1)
  t126 = (v6797 + v3171)
  t127 = (v6847 - v6747)
  t128 = (v6866 + v6747)
  t129 = (v6889 - v6770)
  t130 = (v6899 + v6770)
  t131 = (v6913 - v6741)
  t132 = (v6923 + v6741)
  t133 = zext<?>(v6935)
  t134 = (v6940 - v6936)
  t135 = -(v6936)
  t136 = (v6936 + v6950)
  t137 = (v6956 - v6950)
  t138 = (v7026 - v7028)
  t139 = (v7038 + v7028)
  t140 = (v7061 - v7063)
  t141 = (v7073 + v7063)
  t142 = (v7096 - v7098)
  t143 = (v7108 + v7098)
  t144 = (v7120 - v7122)
  t145 = (v7132 + v7122)
  t146 = (v7148 & v7144)
  t147 = (v7150 + v7150)
  t148 = (v7144 + v7146)
  t149 = (v7165 - v7157)
  t150 = (v7185 & v7183)
  t151 = (v7173 & v7183)
  t152 = (v7175 & v7183)
  t153 = (v7208 >> 0x25)
  t154 = (v7146 >> 0x24)
  t155 = zext<?>(v7224)
  t156 = concat(0x0, (((~(v7241) & ~(v7245)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7249)
  t158 = zext<?>(v7408)
  t159 = zext<?>(v7417)
  t160 = zext<?>(v7426)
  t161 = (v7427 << 0x25)
  t162 = (v7435 | v7201)
  t163 = (v7449 - v7442)
  t164 = (v7459 + v7442)
  t165 = (v7486 - v7269)
  t166 = (v7504 + v7502)
  t167 = (v7524 - v7269)
  t168 = (v7555 + v7547)
  t169 = (v7653 + v6414)
  t170 = (v7613 + v5026)
  t171 = (v7867 + v7273)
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
  t256 = extract<63:56>(v2805)
  t257 = extract<55:48>(v2805)
  t258 = extract<47:40>(v2805)
  t259 = extract<39:32>(v2805)
  t260 = extract<31:24>(v2805)
  t261 = extract<23:16>(v2805)
  t262 = extract<15:8>(v2805)
  t263 = extract<63:56>(v2912)
  t264 = extract<55:48>(v2912)
  t265 = extract<47:40>(v2912)
  t266 = extract<39:32>(v2912)
  t267 = extract<31:24>(v2912)
  t268 = extract<23:16>(v2912)
  t269 = extract<15:8>(v2912)
  t270 = extract<63:56>(v3000)
  t271 = extract<55:48>(v3000)
  t272 = extract<47:40>(v3000)
  t273 = extract<39:32>(v3000)
  t274 = extract<31:24>(v3000)
  t275 = extract<23:16>(v3000)
  t276 = extract<15:8>(v3000)
  t277 = extract<63:56>(v3013)
  t278 = extract<55:48>(v3013)
  t279 = extract<47:40>(v3013)
  t280 = extract<39:32>(v3013)
  t281 = extract<31:24>(v3013)
  t282 = extract<23:16>(v3013)
  t283 = extract<15:8>(v3013)
  t284 = extract<63:56>(v3045)
  t285 = extract<55:48>(v3045)
  t286 = extract<47:40>(v3045)
  t287 = extract<39:32>(v3045)
  t288 = extract<31:24>(v3045)
  t289 = extract<23:16>(v3045)
  t290 = extract<15:8>(v3045)
  t291 = extract<63:56>(v3058)
  t292 = extract<55:48>(v3058)
  t293 = extract<47:40>(v3058)
  t294 = extract<39:32>(v3058)
  t295 = extract<31:24>(v3058)
  t296 = extract<23:16>(v3058)
  t297 = extract<15:8>(v3058)
  t298 = extract<63:56>(v3071)
  t299 = extract<55:48>(v3071)
  t300 = extract<47:40>(v3071)
  t301 = extract<39:32>(v3071)
  t302 = extract<31:24>(v3071)
  t303 = extract<23:16>(v3071)
  t304 = extract<15:8>(v3071)
  t305 = extract<63:56>(v3084)
  t306 = extract<55:48>(v3084)
  t307 = extract<47:40>(v3084)
  t308 = extract<39:32>(v3084)
  t309 = extract<31:24>(v3084)
  t310 = extract<23:16>(v3084)
  t311 = extract<15:8>(v3084)
  t312 = extract<63:56>(v3043)
  t313 = extract<55:48>(v3043)
  t314 = extract<47:40>(v3043)
  t315 = extract<39:32>(v3043)
  t316 = extract<31:24>(v3043)
  t317 = extract<23:16>(v3043)
  t318 = extract<15:8>(v3043)
  t319 = extract<63:56>(v3041)
  t320 = extract<55:48>(v3041)
  t321 = extract<47:40>(v3041)
  t322 = extract<39:32>(v3041)
  t323 = extract<31:24>(v3041)
  t324 = extract<23:16>(v3041)
  t325 = extract<15:8>(v3041)
  t326 = extract<31:0>(v4582)
  t327 = extract<31:0>(v4657)
  t328 = extract<31:0>(v4730)
  t329 = extract<31:0>(v4802)
  t330 = extract<31:0>(v4890)
  t331 = (v4929 - v4936)
  t332 = (extract<31:0>(v4953) & extract<31:0>(v4871))
  t333 = extract<63:56>(v5026)
  t334 = extract<55:48>(v5026)
  t335 = extract<47:40>(v5026)
  t336 = extract<39:32>(v5026)
  t337 = extract<31:24>(v5026)
  t338 = extract<23:16>(v5026)
  t339 = extract<15:8>(v5026)
  t340 = extract<31:0>(v5984)
  t341 = extract<31:0>(v6067)
  t342 = extract<31:0>(v6139)
  t343 = extract<31:0>(v6279)
  t344 = (v6318 - v6325)
  t345 = extract<31:0>(v6375)
  t346 = extract<63:56>(v6508)
  t347 = extract<55:48>(v6508)
  t348 = extract<47:40>(v6508)
  t349 = extract<39:32>(v6508)
  t350 = extract<31:24>(v6508)
  t351 = extract<23:16>(v6508)
  t352 = extract<15:8>(v6508)
  t353 = extract<63:56>(v6637)
  t354 = extract<55:48>(v6637)
  t355 = extract<47:40>(v6637)
  t356 = extract<39:32>(v6637)
  t357 = extract<31:24>(v6637)
  t358 = extract<23:16>(v6637)
  t359 = extract<15:8>(v6637)
  t360 = extract<63:56>(v6690)
  t361 = extract<55:48>(v6690)
  t362 = extract<47:40>(v6690)
  t363 = extract<39:32>(v6690)
  t364 = extract<31:24>(v6690)
  t365 = extract<23:16>(v6690)
  t366 = extract<15:8>(v6690)
  t367 = extract<63:56>(v6707)
  t368 = extract<55:48>(v6707)
  t369 = extract<47:40>(v6707)
  t370 = extract<39:32>(v6707)
  t371 = extract<31:24>(v6707)
  t372 = extract<23:16>(v6707)
  t373 = extract<15:8>(v6707)
  t374 = extract<63:56>(v6724)
  t375 = extract<55:48>(v6724)
  t376 = extract<47:40>(v6724)
  t377 = extract<39:32>(v6724)
  t378 = extract<31:24>(v6724)
  t379 = extract<23:16>(v6724)
  t380 = extract<15:8>(v6724)
  t381 = extract<63:56>(v6753)
  t382 = extract<55:48>(v6753)
  t383 = extract<47:40>(v6753)
  t384 = extract<39:32>(v6753)
  t385 = extract<31:24>(v6753)
  t386 = extract<23:16>(v6753)
  t387 = extract<15:8>(v6753)
  t388 = extract<63:56>(v6801)
  t389 = extract<55:48>(v6801)
  t390 = extract<47:40>(v6801)
  t391 = extract<39:32>(v6801)
  t392 = extract<31:24>(v6801)
  t393 = extract<23:16>(v6801)
  t394 = extract<15:8>(v6801)
  t395 = extract<63:56>(v6870)
  t396 = extract<55:48>(v6870)
  t397 = extract<47:40>(v6870)
  t398 = extract<39:32>(v6870)
  t399 = extract<31:24>(v6870)
  t400 = extract<23:16>(v6870)
  t401 = extract<15:8>(v6870)
  t402 = (extract<31:0>(v6911) * 0x870f12cf)
  t403 = extract<63:56>(v7007)
  t404 = extract<55:48>(v7007)
  t405 = extract<47:40>(v7007)
  t406 = extract<39:32>(v7007)
  t407 = extract<31:24>(v7007)
  t408 = extract<23:16>(v7007)
  t409 = extract<15:8>(v7007)
  t410 = extract<63:56>(v7042)
  t411 = extract<55:48>(v7042)
  t412 = extract<47:40>(v7042)
  t413 = extract<39:32>(v7042)
  t414 = extract<31:24>(v7042)
  t415 = extract<23:16>(v7042)
  t416 = extract<15:8>(v7042)
  t417 = extract<63:56>(v7077)
  t418 = extract<55:48>(v7077)
  t419 = extract<47:40>(v7077)
  t420 = extract<39:32>(v7077)
  t421 = extract<31:24>(v7077)
  t422 = extract<23:16>(v7077)
  t423 = extract<15:8>(v7077)
  t424 = (extract<31:0>(v7217) & 0x7c9cb3c)
  t425 = (v7201 - v7194)
  t426 = (extract<31:0>(v7247) | v7224)
  t427 = (v7194 - v7187)
  t428 = extract<63:56>(v7273)
  t429 = extract<55:48>(v7273)
  t430 = extract<47:40>(v7273)
  t431 = extract<39:32>(v7273)
  t432 = extract<31:24>(v7273)
  t433 = extract<23:16>(v7273)
  t434 = extract<15:8>(v7273)
  t435 = extract<63:56>(v7286)
  t436 = extract<55:48>(v7286)
  t437 = extract<47:40>(v7286)
  t438 = extract<39:32>(v7286)
  t439 = extract<31:24>(v7286)
  t440 = extract<23:16>(v7286)
  t441 = extract<15:8>(v7286)
  t442 = extract<63:56>(v7299)
  t443 = extract<55:48>(v7299)
  t444 = extract<47:40>(v7299)
  t445 = extract<39:32>(v7299)
  t446 = extract<31:24>(v7299)
  t447 = extract<23:16>(v7299)
  t448 = extract<15:8>(v7299)
  t449 = extract<63:56>(v7312)
  t450 = extract<55:48>(v7312)
  t451 = extract<47:40>(v7312)
  t452 = extract<39:32>(v7312)
  t453 = extract<31:24>(v7312)
  t454 = extract<23:16>(v7312)
  t455 = extract<15:8>(v7312)
  t456 = extract<63:56>(v6903)
  t457 = extract<55:48>(v6903)
  t458 = extract<47:40>(v6903)
  t459 = extract<39:32>(v6903)
  t460 = extract<31:24>(v6903)
  t461 = extract<23:16>(v6903)
  t462 = extract<15:8>(v6903)
  t463 = extract<63:56>(v6927)
  t464 = extract<55:48>(v6927)
  t465 = extract<47:40>(v6927)
  t466 = extract<39:32>(v6927)
  t467 = extract<31:24>(v6927)
  t468 = extract<23:16>(v6927)
  t469 = extract<15:8>(v6927)
  t470 = extract<63:56>(v7347)
  t471 = extract<55:48>(v7347)
  t472 = extract<47:40>(v7347)
  t473 = extract<39:32>(v7347)
  t474 = extract<31:24>(v7347)
  t475 = extract<23:16>(v7347)
  t476 = extract<15:8>(v7347)
  t477 = extract<63:56>(v7360)
  t478 = extract<55:48>(v7360)
  t479 = extract<47:40>(v7360)
  t480 = extract<39:32>(v7360)
  t481 = extract<31:24>(v7360)
  t482 = extract<23:16>(v7360)
  t483 = extract<15:8>(v7360)
  t484 = extract<63:56>(v7373)
  t485 = extract<55:48>(v7373)
  t486 = extract<47:40>(v7373)
  t487 = extract<39:32>(v7373)
  t488 = extract<31:24>(v7373)
  t489 = extract<23:16>(v7373)
  t490 = extract<15:8>(v7373)
  t491 = extract<63:56>(v7112)
  t492 = extract<55:48>(v7112)
  t493 = extract<47:40>(v7112)
  t494 = extract<39:32>(v7112)
  t495 = extract<31:24>(v7112)
  t496 = extract<23:16>(v7112)
  t497 = extract<15:8>(v7112)
  t498 = extract<63:56>(v7136)
  t499 = extract<55:48>(v7136)
  t500 = extract<47:40>(v7136)
  t501 = extract<39:32>(v7136)
  t502 = extract<31:24>(v7136)
  t503 = extract<23:16>(v7136)
  t504 = extract<15:8>(v7136)
  t505 = (extract<31:0>(v7210) + zext<?>(v7259))
  t506 = (v7408 - v7249)
  t507 = (v7417 + 0x3e4e59e)
  t508 = extract<63:56>(v7463)
  t509 = extract<55:48>(v7463)
  t510 = extract<47:40>(v7463)
  t511 = extract<39:32>(v7463)
  t512 = extract<31:24>(v7463)
  t513 = extract<23:16>(v7463)
  t514 = extract<15:8>(v7463)
  t515 = extract<63:56>(v7571)
  t516 = extract<55:48>(v7571)
  t517 = extract<47:40>(v7571)
  t518 = extract<39:32>(v7571)
  t519 = extract<31:24>(v7571)
  t520 = extract<23:16>(v7571)
  t521 = extract<15:8>(v7571)
  t522 = extract<63:56>(v7710)
  t523 = extract<55:48>(v7710)
  t524 = extract<47:40>(v7710)
  t525 = extract<39:32>(v7710)
  t526 = extract<31:24>(v7710)
  t527 = extract<23:16>(v7710)
  t528 = extract<15:8>(v7710)
  t529 = (vip_ctx_200 + extract<7:0>(v7941))
  t530 = ((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t531 = (((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t532 = ((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t533 = (((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t534 = ((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t535 = (((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t536 = ((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t537 = (((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t538 = ((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t539 = (((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t540 = ((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t541 = (((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t542 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t543 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t544 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t545 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t546 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t547 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t548 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t549 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t550 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t551 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t552 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t553 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t554 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t555 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t556 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t557 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t558 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t559 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t560 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t561 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t562 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t563 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t564 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t565 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t566 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t567 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t568 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t569 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
  t570 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941)) + extract<7:0>(v7941))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428e5410: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14057b24d: mov rbp, rsp
    rbp = v2770;

    // 0x14057b257: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14057b262: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14057b26b: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14057b273: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14057b292: mov rdx, r11
    rdx = v2833;

    // 0x14057b2cc: mov r15, r8
    r15 = v2897;

    // 0x14057b2d3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14057b2f2: mov r14, rsi
    r14 = v2878;

    // 0x14057b309: mov r8, rsi
    r8 = v2971;

    // 0x14057b313: imul rax, rcx
    rax = v2853;

    // 0x14057b31c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14057b328: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14057b337: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14057b346: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14057b34e: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14057b356: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14057b35e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14057b36d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14057b37c: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14057b38b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14057b3bf: imul rsi, rcx
    rsi = v3138;

    // 0x14057b422: imul rsi, rdx
    rsi = v3259;

    // 0x14057b436: mov r8, rdi
    r8 = v2820;

    // 0x14057b451: mov rax, r11
    rax = v2833;

    // 0x14057b457: sub rax, rcx
    rax = v3325;

    // 0x14057b46a: add rsi, rcx
    rsi = v3351;

    // 0x14057b471: add rsi, rdx
    rsi = v3359;

    // 0x14057b47c: mov rax, r9
    rax = v3041;

    // 0x14057b47f: shr rax, 0x22
    rax = t1;

    // 0x14057b483: mov rcx, r10
    rcx = v3039;

    // 0x14057b48a: mov rdi, r10
    rdi = v3039;

    // 0x14057b499: add rdi, rax
    rdi = v3412;

    // 0x14057b4bd: and rax, r9
    rax = t2;

    // 0x14057b4c3: mov r8, rdi
    r8 = v3440;

    // 0x14057b4ce: add r8, rax
    r8 = v3484;

    // 0x14057b4de: mov rax, rbx
    rax = v2998;

    // 0x14057b4e7: mov rcx, rbx
    rcx = v2998;

    // 0x14057b4ee: mov rdx, r8
    rdx = v3505;

    // 0x14057b50b: mov r14, rax
    r14 = v3540;

    // 0x14057b512: mov rcx, r8
    rcx = v3505;

    // 0x14057b54b: mov rcx, r8
    rcx = v3505;

    // 0x14057b55b: mov rcx, rax
    rcx = v3540;

    // 0x14057b569: mov rcx, rax
    rcx = v3540;

    // 0x14057b5de: mov r10, qword ptr [rbp - 0x20]
    r10 = v3227;

    // 0x14057b5e2: imul rcx, r10
    rcx = v3992;

    // 0x14057b5f0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2820;

    // 0x14057b626: add r12, rdx
    r12 = v4061;

    // 0x14057b636: mov rax, r11
    rax = v2833;

    // 0x14057b649: imul rcx, r10
    rcx = v4102;

    // 0x14057b64d: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x14057b668: mov rax, r11
    rax = v2833;

    // 0x14057b67b: imul rcx, r10
    rcx = v4164;

    // 0x14057b696: mov rax, r11
    rax = v2833;

    // 0x14057b6a9: imul rcx, r10
    rcx = v4224;

    // 0x14057b6c7: mov rax, r11
    rax = v2833;

    // 0x14057b6da: imul rcx, r10
    rcx = v4284;

    // 0x14057b6f8: mov rax, r11
    rax = v2833;

    // 0x14057b70b: imul rcx, r10
    rcx = v4344;

    // 0x14057b729: mov rax, r11
    rax = v2833;

    // 0x14057b73c: imul rcx, r10
    rcx = v4404;

    // 0x14057b75a: mov rax, r11
    rax = v2833;

    // 0x14057b76d: imul rcx, r10
    rcx = v4464;

    // 0x14057b788: mov rcx, rdi
    rcx = v4008;

    // 0x14057b79e: imul rax, r10
    rax = v4524;

    // 0x14057b7b9: mov r14, qword ptr [rbp - 0x28]
    r14 = v2912;

    // 0x14057b7bd: mov r8, r14
    r8 = v4565;

    // 0x14057b7c0: xor r8, rdi
    r8 = t3;

    // 0x14057b7c3: imul r8, rdi
    r8 = t4;

    // 0x14057b7c7: mov rdx, r8
    rdx = v4576;

    // 0x14057b7ca: shr rdx, 0x3c
    rdx = t5;

    // 0x14057b7d0: mov r15, rcx
    r15 = v4505;

    // 0x14057b7d7: mov rsi, r8
    rsi = v4576;

    // 0x14057b7dc: shr rsi, cl
    rsi = t6;

    // 0x14057b7df: mov ecx, edx
    rcx = t7;

    // 0x14057b7e1: shr rsi, cl
    rsi = t8;

    // 0x14057b7e4: xor rsi, r8
    rsi = t9;

    // 0x14057b7e7: imul rsi, rdi
    rsi = t10;

    // 0x14057b7f5: mov r9, r14
    r9 = v4565;

    // 0x14057b7f8: xor r9, rdi
    r9 = t11;

    // 0x14057b7fb: imul r9, rdi
    r9 = t12;

    // 0x14057b7ff: mov rdx, r9
    rdx = v4651;

    // 0x14057b802: shr rdx, 0x3c
    rdx = t13;

    // 0x14057b806: mov r8, r9
    r8 = v4651;

    // 0x14057b80b: shr r8, cl
    r8 = t14;

    // 0x14057b80e: mov ecx, edx
    rcx = t15;

    // 0x14057b810: shr r8, cl
    r8 = t16;

    // 0x14057b813: xor r8, r9
    r8 = t17;

    // 0x14057b816: imul r8, rdi
    r8 = t18;

    // 0x14057b81a: xor rsi, r8
    rsi = t19;

    // 0x14057b827: add rdi, rsi
    rdi = t20;

    // 0x14057b834: mov r9, r14
    r9 = v4565;

    // 0x14057b837: xor r9, rsi
    r9 = t21;

    // 0x14057b83a: imul r9, rsi
    r9 = t22;

    // 0x14057b83e: mov rdx, r9
    rdx = v4724;

    // 0x14057b841: shr rdx, 0x3c
    rdx = t23;

    // 0x14057b845: mov r11, r9
    r11 = v4724;

    // 0x14057b84a: shr r11, cl
    r11 = t24;

    // 0x14057b84d: mov ecx, edx
    rcx = t25;

    // 0x14057b84f: shr r11, cl
    r11 = t26;

    // 0x14057b852: xor r11, r9
    r11 = t27;

    // 0x14057b855: imul r11, rsi
    r11 = t28;

    // 0x14057b859: xor r11, r8
    r11 = t29;

    // 0x14057b866: xor rsi, r11
    rsi = t30;

    // 0x14057b873: mov r11, r14
    r11 = v4565;

    // 0x14057b876: xor r11, r9
    r11 = t31;

    // 0x14057b879: imul r11, r9
    r11 = t32;

    // 0x14057b87d: mov rdx, r11
    rdx = v4796;

    // 0x14057b880: shr rdx, 0x3c
    rdx = t33;

    // 0x14057b884: mov rbx, r11
    rbx = v4796;

    // 0x14057b889: shr rbx, cl
    rbx = t34;

    // 0x14057b88c: mov ecx, edx
    rcx = t35;

    // 0x14057b88e: shr rbx, cl
    rbx = t36;

    // 0x14057b891: xor rbx, r11
    rbx = t37;

    // 0x14057b894: imul rbx, r9
    rbx = t38;

    // 0x14057b898: xor rbx, r8
    rbx = t39;

    // 0x14057b8a5: xor rcx, rbx
    rcx = t40;

    // 0x14057b8aa: or rcx, rsi
    rcx = t41;

    // 0x14057b8ad: sete bl
    rbx = t42;

    // 0x14057b8ba: mov r9, r14
    r9 = v4565;

    // 0x14057b8bd: xor r9, rsi
    r9 = t43;

    // 0x14057b8c0: imul r9, rsi
    r9 = t44;

    // 0x14057b8c4: mov rdx, r9
    rdx = v4884;

    // 0x14057b8c7: shr rdx, 0x3c
    rdx = t45;

    // 0x14057b8cb: mov r11, r9
    r11 = v4884;

    // 0x14057b8d0: shr r11, cl
    r11 = t46;

    // 0x14057b8d3: mov ecx, edx
    rcx = t47;

    // 0x14057b8d5: shr r11, cl
    r11 = t48;

    // 0x14057b8d8: xor r11, r9
    r11 = t49;

    // 0x14057b8db: imul r11, rsi
    r11 = t50;

    // 0x14057b8df: xor r11, r8
    r11 = t51;

    // 0x14057b8f2: sete r13b
    r13 = t52;

    // 0x14057b900: mov r14, qword ptr [rbp - 0x38]
    r14 = v3039;

    // 0x14057b904: mov r9, r14
    r9 = v4957;

    // 0x14057b907: xor r9, r8
    r9 = v4955;

    // 0x14057b90e: mov rdx, r9
    rdx = v4968;

    // 0x14057b91c: mov rsi, r9
    rsi = v4968;

    // 0x14057b929: and r13d, ebx
    r13 = t53;

    // 0x14057b92c: imul r13, rdi
    r13 = t54;

    // 0x14057b941: mov r9, r14
    r9 = v4957;

    // 0x14057b944: xor r9, r8
    r9 = v5041;

    // 0x14057b94b: mov rdx, r9
    rdx = v5052;

    // 0x14057b952: mov rdi, r9
    rdi = v5052;

    // 0x14057b980: mov r8, r14
    r8 = v4957;

    // 0x14057b983: xor r8, rsi
    r8 = v5112;

    // 0x14057b98a: mov rdx, r8
    rdx = v5123;

    // 0x14057b991: mov r11, r8
    r11 = v5123;

    // 0x14057b9cc: sub r8, r13
    r8 = t55;

    // 0x14057b9d6: add r8, 0x93aba
    r8 = t56;

    // 0x14057b9dd: imul r8, rdx
    r8 = v5224;

    // 0x14057b9f1: mov r9, r14
    r9 = v4957;

    // 0x14057b9f4: xor r9, rsi
    r9 = v5245;

    // 0x14057b9fb: mov rdx, r9
    rdx = v5256;

    // 0x14057ba02: mov r11, r9
    r11 = v5256;

    // 0x14057ba19: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3371;

    // 0x14057ba49: mov r10, rdx
    r10 = v5345;

    // 0x14057ba5a: mov r9, r14
    r9 = v4957;

    // 0x14057ba5d: xor r9, rsi
    r9 = v5365;

    // 0x14057ba64: mov rdx, r9
    rdx = v5376;

    // 0x14057ba6b: mov r11, r9
    r11 = v5376;

    // 0x14057ba89: add r8, r13
    r8 = t57;

    // 0x14057ba8c: mov rax, r11
    rax = v5420;

    // 0x14057ba8f: sub rax, r8
    rax = t58;

    // 0x14057ba9c: add r11, rax
    r11 = t59;

    // 0x14057baa3: add r11, r8
    r11 = v5438;

    // 0x14057bab0: mov r8, r14
    r8 = v4957;

    // 0x14057bab3: xor r8, rsi
    r8 = v5478;

    // 0x14057baba: mov rdx, r8
    rdx = v5489;

    // 0x14057bac8: mov rdi, r8
    rdi = v5489;

    // 0x14057bae6: mov r9, r14
    r9 = v4957;

    // 0x14057bae9: xor r9, r8
    r9 = v5550;

    // 0x14057baf0: mov rdx, r9
    rdx = v5561;

    // 0x14057baf7: mov rsi, r9
    rsi = v5561;

    // 0x14057bb25: mov r9, r14
    r9 = v4957;

    // 0x14057bb28: xor r9, rdi
    r9 = v5621;

    // 0x14057bb2f: mov rdx, r9
    rdx = v5632;

    // 0x14057bb36: mov r10, r9
    r10 = v5632;

    // 0x14057bb5a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2897;

    // 0x14057bb64: mov r12, r15
    r12 = v4591;

    // 0x14057bb71: sub rdi, r11
    rdi = t60;

    // 0x14057bb7f: mov r15, rdi
    r15 = v5728;

    // 0x14057bb99: mov r8, r14
    r8 = v4957;

    // 0x14057bb9c: xor r8, rdi
    r8 = v5754;

    // 0x14057bba3: mov rdx, r8
    rdx = v5765;

    // 0x14057bbaa: mov r9, r8
    r9 = v5765;

    // 0x14057bbdd: mov r10, rcx
    r10 = v5850;

    // 0x14057bbea: xor r14, rdi
    r14 = v5854;

    // 0x14057bbf1: mov rdx, r14
    rdx = v5863;

    // 0x14057bbf8: mov r8, r14
    r8 = v5863;

    // 0x14057bc0b: mov r13, r10
    r13 = v5898;

    // 0x14057bc1c: sub r8, r11
    r8 = t61;

    // 0x14057bc1f: sub r8, r15
    r8 = v5936;

    // 0x14057bc22: mov r14, r15
    r14 = v5732;

    // 0x14057bc36: mov r15, qword ptr [rbp - 0x28]
    r15 = v2912;

    // 0x14057bc3a: mov r9, r15
    r9 = v5967;

    // 0x14057bc3d: xor r9, rsi
    r9 = t62;

    // 0x14057bc40: imul r9, rsi
    r9 = t63;

    // 0x14057bc44: mov rdx, r9
    rdx = v5978;

    // 0x14057bc47: shr rdx, 0x3c
    rdx = t64;

    // 0x14057bc52: mov r10, r9
    r10 = v5978;

    // 0x14057bc57: shr r10, cl
    r10 = t65;

    // 0x14057bc5a: mov ecx, edx
    rcx = t66;

    // 0x14057bc5c: shr r10, cl
    r10 = t67;

    // 0x14057bc69: add rdi, r8
    rdi = t68;

    // 0x14057bc6c: xor r10, r9
    r10 = t69;

    // 0x14057bc6f: imul r10, rsi
    r10 = t70;

    // 0x14057bc7d: mov r9, r15
    r9 = v5967;

    // 0x14057bc80: xor r9, rsi
    r9 = t71;

    // 0x14057bc83: imul r9, rsi
    r9 = t72;

    // 0x14057bc87: mov rdx, r9
    rdx = v6061;

    // 0x14057bc8a: shr rdx, 0x3c
    rdx = t73;

    // 0x14057bc8e: mov r8, r9
    r8 = v6061;

    // 0x14057bc93: shr r8, cl
    r8 = t74;

    // 0x14057bc96: mov ecx, edx
    rcx = t75;

    // 0x14057bc98: shr r8, cl
    r8 = t76;

    // 0x14057bc9b: xor r8, r9
    r8 = t77;

    // 0x14057bc9e: imul r8, rsi
    r8 = t78;

    // 0x14057bca2: xor r10, r8
    r10 = t79;

    // 0x14057bcaf: xor rsi, r10
    rsi = t80;

    // 0x14057bcbc: mov r10, r15
    r10 = v5967;

    // 0x14057bcbf: xor r10, r9
    r10 = t81;

    // 0x14057bcc2: imul r10, r9
    r10 = t82;

    // 0x14057bcc6: mov rdx, r10
    rdx = v6133;

    // 0x14057bcc9: shr rdx, 0x3c
    rdx = t83;

    // 0x14057bccd: mov rbx, r10
    rbx = v6133;

    // 0x14057bcd2: shr rbx, cl
    rbx = t84;

    // 0x14057bcd5: mov ecx, edx
    rcx = t85;

    // 0x14057bcd7: shr rbx, cl
    rbx = t86;

    // 0x14057bcda: xor rbx, r10
    rbx = t87;

    // 0x14057bcdd: imul rbx, r9
    rbx = t88;

    // 0x14057bce1: xor rbx, r8
    rbx = t89;

    // 0x14057bcee: xor rcx, rbx
    rcx = t90;

    // 0x14057bcf5: mov r9, qword ptr [rbp - 0x50]
    r9 = v2878;

    // 0x14057bd03: add r10, r11
    r10 = v5470;

    // 0x14057bd10: sub rbx, r10
    rbx = t91;

    // 0x14057bd21: or rcx, rsi
    rcx = t92;

    // 0x14057bd24: sete sil
    rsi = t93;

    // 0x14057bd28: and sil, r9b
    rsi = t94;

    // 0x14057bd35: mov r13, r15
    r13 = v5967;

    // 0x14057bd38: xor r13, r9
    r13 = t95;

    // 0x14057bd3b: imul r13, r9
    r13 = t96;

    // 0x14057bd3f: mov rdx, r13
    rdx = v6273;

    // 0x14057bd42: shr rdx, 0x3c
    rdx = t97;

    // 0x14057bd46: mov r12, r13
    r12 = v6273;

    // 0x14057bd4b: shr r12, cl
    r12 = t98;

    // 0x14057bd4e: mov ecx, edx
    rcx = t99;

    // 0x14057bd50: shr r12, cl
    r12 = t100;

    // 0x14057bd53: xor r12, r13
    r12 = t101;

    // 0x14057bd56: imul r12, r9
    r12 = t102;

    // 0x14057bd5a: xor r12, r8
    r12 = t103;

    // 0x14057bd6f: sete dl
    rdx = t104;

    // 0x14057bd78: mov r13, rdx
    r13 = v6341;

    // 0x14057bd7b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3119;

    // 0x14057bd7f: add rsi, r15
    rsi = t105;

    // 0x14057bd8c: xor r15, r12
    r15 = t106;

    // 0x14057bd8f: imul r15, r12
    r15 = t107;

    // 0x14057bd93: mov rdx, r15
    rdx = v6369;

    // 0x14057bd96: shr rdx, 0x3c
    rdx = t108;

    // 0x14057bd9a: mov r14, r15
    r14 = v6369;

    // 0x14057bd9f: shr r14, cl
    r14 = t109;

    // 0x14057bda2: mov ecx, edx
    rcx = t110;

    // 0x14057bda4: shr r14, cl
    r14 = t111;

    // 0x14057bda7: xor r14, r15
    r14 = t112;

    // 0x14057bdaa: imul r14, r12
    r14 = t113;

    // 0x14057bdae: xor r14, r8
    r14 = t114;

    // 0x14057bdb1: mov rax, r14
    rax = v6414;

    // 0x14057bdb4: sub rax, r11
    rax = t115;

    // 0x14057bdb7: sub rax, qword ptr [rbp - 0xc0]
    rax = v6423;

    // 0x14057bdbe: sub rax, rdi
    rax = v6431;

    // 0x14057bdc1: sub rax, rbx
    rax = v6439;

    // 0x14057bdce: add rcx, rax
    rcx = t116;

    // 0x14057bdd1: add r10, qword ptr [rbp - 0xb0]
    r10 = t117;

    // 0x14057bdd8: add r10, rbx
    r10 = v6465;

    // 0x14057bde5: add rax, r10
    rax = t118;

    // 0x14057bde8: mov r11, r13
    r11 = v6348;

    // 0x14057bdf6: add rax, rcx
    rax = v6483;

    // 0x14057bdfd: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3000;

    // 0x14057be04: mov rax, rbx
    rax = v6527;

    // 0x14057be07: mov r8, qword ptr [rbp - 0x58]
    r8 = v2805;

    // 0x14057be0b: sub rax, r8
    rax = t119;

    // 0x14057be0e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5345;

    // 0x14057be12: mov r13, qword ptr [rbp - 0x98]
    r13 = v5185;

    // 0x14057be19: or rdi, r13
    rdi = v6543;

    // 0x14057be1c: imul rax, rdi
    rax = v6533;

    // 0x14057be20: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5898;

    // 0x14057be24: mov r10, qword ptr [rbp - 0x20]
    r10 = v5715;

    // 0x14057be28: or rcx, r10
    rcx = v6558;

    // 0x14057be2b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2971;

    // 0x14057be2f: sub rdx, r8
    rdx = t120;

    // 0x14057be32: sub rdx, rax
    rdx = t121;

    // 0x14057be39: add rdx, rax
    rdx = v6552;

    // 0x14057be3c: add r8, rdx
    r8 = t122;

    // 0x14057be3f: mov r9, qword ptr [rbp - 0x90]
    r9 = v6229;

    // 0x14057be46: or r11, r9
    r11 = v6605;

    // 0x14057be49: neg rdx
    rdx = t123;

    // 0x14057be54: add rdx, r8
    rdx = v6597;

    // 0x14057be5b: sub rsi, qword ptr [rbp - 0x30]
    rsi = t124;

    // 0x14057be5f: mov rax, qword ptr [rbp - 0x60]
    rax = v2820;

    // 0x14057be65: mov r15b, byte ptr [rbp - 1]
    r15 = t125;

    // 0x14057be6c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5832;

    // 0x14057be84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4124;

    // 0x14057be88: mov rcx, qword ptr [rcx + rdx]
    rcx = v3043;

    // 0x14057be9a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4184;

    // 0x14057be9e: mov rcx, qword ptr [rcx + rdx]
    rcx = v3043;

    // 0x14057beb0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4244;

    // 0x14057beb7: mov rcx, qword ptr [rcx + rdx]
    rcx = v3043;

    // 0x14057bec9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4304;

    // 0x14057bed0: mov r12, qword ptr [rcx + rdx]
    r12 = v3043;

    // 0x14057bede: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4364;

    // 0x14057bee5: mov rdx, qword ptr [rcx + rdx]
    rdx = v3043;

    // 0x14057bef3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4424;

    // 0x14057befa: mov rcx, qword ptr [rcx + r8]
    rcx = v3043;

    // 0x14057bf0c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4484;

    // 0x14057bf13: mov r8, qword ptr [rcx + r8]
    r8 = v3043;

    // 0x14057bf23: or r15, r11
    r15 = v6788;

    // 0x14057bf26: imul rsi, r15
    rsi = v6656;

    // 0x14057bf2a: add rsi, qword ptr [rbp - 0x120]
    rsi = t126;

    // 0x14057bf35: mov rax, r10
    rax = v6558;

    // 0x14057bf38: or rax, r9
    rax = v6605;

    // 0x14057bf3b: mov rcx, rax
    rcx = v6822;

    // 0x14057bf3e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6348;

    // 0x14057bf45: or rcx, r10
    rcx = v6831;

    // 0x14057bf48: or rcx, rdi
    rcx = v6545;

    // 0x14057bf4b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3540;

    // 0x14057bf4f: sub rdi, rdx
    rdi = t127;

    // 0x14057bf52: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5898;

    // 0x14057bf56: or rcx, rsi
    rcx = v6840;

    // 0x14057bf59: imul rdi, rcx
    rdi = v6849;

    // 0x14057bf5d: add rdi, rdx
    rdi = t128;

    // 0x14057bf64: mov rdi, rbx
    rdi = v6527;

    // 0x14057bf67: sub rdi, r8
    rdi = t129;

    // 0x14057bf6a: imul rdi, rcx
    rdi = v6891;

    // 0x14057bf6e: add rdi, r8
    rdi = t130;

    // 0x14057bf71: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3013;

    // 0x14057bf78: mov r8, rdx
    r8 = v6911;

    // 0x14057bf7b: sub r8, r12
    r8 = t131;

    // 0x14057bf7e: imul r8, rcx
    r8 = v6915;

    // 0x14057bf82: add r8, r12
    r8 = t132;

    // 0x14057bf85: imul edx, edx, 0x870f12cf
    rdx = t133;

    // 0x14057bf8b: mov r9, qword ptr [rbp - 0x118]
    r9 = v3964;

    // 0x14057bf92: sub r9, rdx
    r9 = t134;

    // 0x14057bf95: imul r9, r13
    r9 = v6942;

    // 0x14057bf99: mov r11, qword ptr [rbp - 0x38]
    r11 = v3039;

    // 0x14057bf9d: sub r11, rdx
    r11 = t135;

    // 0x14057bfa0: add rdx, r9
    rdx = t136;

    // 0x14057bfa3: sub r11, r9
    r11 = t137;

    // 0x14057bfa6: or rax, qword ptr [rbp - 0x18]
    rax = v5345;

    // 0x14057bfaa: or rax, r10
    rax = v6831;

    // 0x14057bfad: mov r13, r10
    r13 = v6831;

    // 0x14057bfb0: or rax, rsi
    rax = v6857;

    // 0x14057bfb7: add r11, rdx
    r11 = v6964;

    // 0x14057bfbe: mov rax, qword ptr [rbp - 0x80]
    rax = v3041;

    // 0x14057bfc2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6753;

    // 0x14057bfc6: sub rax, rdx
    rax = t138;

    // 0x14057bfc9: imul rax, rcx
    rax = v7030;

    // 0x14057bfcd: add rax, rdx
    rax = t139;

    // 0x14057bfd4: mov rax, qword ptr [rbp - 0x88]
    rax = v3045;

    // 0x14057bfdb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6707;

    // 0x14057bfdf: sub rax, rdx
    rax = t140;

    // 0x14057bfe2: imul rax, rcx
    rax = v7065;

    // 0x14057bfe6: add rax, rdx
    rax = t141;

    // 0x14057bff0: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3058;

    // 0x14057bff7: mov rax, qword ptr [rbp - 0x58]
    rax = v6690;

    // 0x14057bffb: sub rsi, rax
    rsi = t142;

    // 0x14057bffe: imul rsi, rcx
    rsi = v7100;

    // 0x14057c002: add rsi, rax
    rsi = t143;

    // 0x14057c005: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3071;

    // 0x14057c00c: mov rax, qword ptr [rbp - 0x30]
    rax = v6724;

    // 0x14057c010: sub rbx, rax
    rbx = t144;

    // 0x14057c013: imul rbx, rcx
    rbx = v7124;

    // 0x14057c017: add rbx, rax
    rbx = t145;

    // 0x14057c024: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3000;

    // 0x14057c02b: mov rdx, r12
    rdx = v7146;

    // 0x14057c02e: and rdx, rax
    rdx = t146;

    // 0x14057c031: add rdx, rdx
    rdx = t147;

    // 0x14057c034: add rax, r12
    rax = t148;

    // 0x14057c037: mov rcx, rax
    rcx = v7165;

    // 0x14057c03a: sub rax, rdx
    rax = t149;

    // 0x14057c047: mov r11, r12
    r11 = v7146;

    // 0x14057c04a: and r11, rdx
    r11 = t150;

    // 0x14057c04d: and rcx, rdx
    rcx = t151;

    // 0x14057c050: and rax, rdx
    rax = t152;

    // 0x14057c053: mov r10, r12
    r10 = v7146;

    // 0x14057c056: shr r10, 0x25
    r10 = t153;

    // 0x14057c05a: shr r12, 0x24
    r12 = t154;

    // 0x14057c05e: and r12d, 0x7c9cb3c
    r12 = t155;

    // 0x14057c06a: seta dl
    rdx = t156;

    // 0x14057c06d: or edx, r12d
    rdx = t157;

    // 0x14057c07d: mov r9, qword ptr [rbp - 0x110]
    r9 = v4544;

    // 0x14057c084: mov rcx, qword ptr [rcx + r9]
    rcx = v3043;

    // 0x14057c088: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x14057c08f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6508;

    // 0x14057c097: mov r9, qword ptr [rbp - 0x78]
    r9 = v6637;

    // 0x14057c0a0: mov r9, qword ptr [rbp - 0x70]
    r9 = v6801;

    // 0x14057c0a9: mov r9, qword ptr [rbp - 0x68]
    r9 = v6870;

    // 0x14057c0bf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7007;

    // 0x14057c0cb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7042;

    // 0x14057c0d7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7077;

    // 0x14057c0f6: adc r10d, 0
    r10 = t158;

    // 0x14057c0fa: sub r10d, edx
    r10 = t159;

    // 0x14057c0fd: add r10d, 0x3e4e59e
    r10 = t160;

    // 0x14057c104: shl r10, 0x25
    r10 = t161;

    // 0x14057c108: or r10, rax
    r10 = t162;

    // 0x14057c10b: mov rax, qword ptr [rbp - 0x148]
    rax = v3084;

    // 0x14057c112: sub rax, r10
    rax = t163;

    // 0x14057c115: imul rax, r15
    rax = v7451;

    // 0x14057c119: add rax, r10
    rax = t164;

    // 0x14057c124: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x14057c12b: mov rax, qword ptr [rbp - 0xd8]
    rax = v5420;

    // 0x14057c135: sub rax, rcx
    rax = t165;

    // 0x14057c138: mov rdx, rax
    rdx = v7494;

    // 0x14057c145: add rax, rdx
    rax = t166;

    // 0x14057c148: mov r10, qword ptr [rbp - 0x18]
    r10 = v5345;

    // 0x14057c15a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2820;

    // 0x14057c161: sub rdx, rcx
    rdx = t167;

    // 0x14057c164: add rcx, rax
    rcx = v7269;

    // 0x14057c167: sub rdx, rax
    rdx = v7531;

    // 0x14057c174: add rax, rdx
    rax = t168;

    // 0x14057c177: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6607;

    // 0x14057c17f: add rax, rcx
    rax = v7539;

    // 0x14057c197: mov rdx, rdi
    rdx = v7482;

    // 0x14057c19a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3026;

    // 0x14057c1c9: sub rdx, rdi
    rdx = v7621;

    // 0x14057c1d9: add r8, r14
    r8 = t169;

    // 0x14057c1e0: add rdi, rax
    rdi = v7592;

    // 0x14057c1f0: add rax, r8
    rax = v7683;

    // 0x14057c1fb: add rcx, qword ptr [rbp - 0xe0]
    rcx = t170;

    // 0x14057c214: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5185;

    // 0x14057c21b: imul rax, rdi
    rax = v7729;

    // 0x14057c229: imul rdi, rcx
    rdi = v7737;

    // 0x14057c23e: sub rdi, rcx
    rdi = v7739;

    // 0x14057c253: sub rdi, rdx
    rdi = v7757;

    // 0x14057c268: sub rdi, rsi
    rdi = v7779;

    // 0x14057c26b: mov r8, rdi
    r8 = v7801;

    // 0x14057c282: add rax, rcx
    rax = v7825;

    // 0x14057c285: add rax, rdx
    rax = v7833;

    // 0x14057c288: add rax, rsi
    rax = v7841;

    // 0x14057c28b: add rax, rdi
    rax = v7849;

    // 0x14057c29b: add rcx, r11
    rcx = t171;

    // 0x14057c2a5: pop rbp
    rbp = v2057;

    // 0x1404210fd: mov rsp, r12
    rsp = v7271;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7286;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7299;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7312;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6903;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6927;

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
    rax = v7347;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7360;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7373;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7112;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7136;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7463;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042110d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x14044ae33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428e5421: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428e5432: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14057b24c: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14057b25b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x83;
    *(uint8_t*)0x7fff001fed86 = 0x89;
    *(uint8_t*)0x7fff001fed85 = 0x97;
    *(uint8_t*)0x7fff001fed84 = 0x34;
    *(uint8_t*)0x7fff001fed83 = 0x46;
    *(uint8_t*)0x7fff001fed82 = 0xb7;
    *(uint8_t*)0x7fff001fed81 = 0xa3;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14057b267: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t256;
    *(uint8_t*)0x7fff001fedde = t257;
    *(uint8_t*)0x7fff001feddd = t258;
    *(uint8_t*)0x7fff001feddc = t259;
    *(uint8_t*)0x7fff001feddb = t260;
    *(uint8_t*)0x7fff001fedda = t261;
    *(uint8_t*)0x7fff001fedd9 = t262;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14057b2b1: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x6dbe36c4351cd922;

    // 0x14057b2c5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x97d106f7c67faa2e;

    // 0x14057b2cf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x14057b2d8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t263;
    *(uint8_t*)0x7fff001fee0e = t264;
    *(uint8_t*)0x7fff001fee0d = t265;
    *(uint8_t*)0x7fff001fee0c = t266;
    *(uint8_t*)0x7fff001fee0b = t267;
    *(uint8_t*)0x7fff001fee0a = t268;
    *(uint8_t*)0x7fff001fee09 = t269;
    *(uint64_t*)0x7fff001fee08 = v2912;

    // 0x14057b2e6: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x97d106f7c67faa2d;

    // 0x14057b2ec: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14057b2f5: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2878;

    // 0x14057b30c: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2971;

    // 0x14057b321: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t270;
    *(uint8_t*)0x7fff001fed96 = t271;
    *(uint8_t*)0x7fff001fed95 = t272;
    *(uint8_t*)0x7fff001fed94 = t273;
    *(uint8_t*)0x7fff001fed93 = t274;
    *(uint8_t*)0x7fff001fed92 = t275;
    *(uint8_t*)0x7fff001fed91 = t276;
    *(uint64_t*)0x7fff001fed90 = v3000;

    // 0x14057b330: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t277;
    *(uint8_t*)0x7fff001fed0e = t278;
    *(uint8_t*)0x7fff001fed0d = t279;
    *(uint8_t*)0x7fff001fed0c = t280;
    *(uint8_t*)0x7fff001fed0b = t281;
    *(uint8_t*)0x7fff001fed0a = t282;
    *(uint8_t*)0x7fff001fed09 = t283;
    *(uint64_t*)0x7fff001fed08 = v3013;

    // 0x14057b33f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3026;

    // 0x14057b366: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t284;
    *(uint8_t*)0x7fff001fedae = t285;
    *(uint8_t*)0x7fff001fedad = t286;
    *(uint8_t*)0x7fff001fedac = t287;
    *(uint8_t*)0x7fff001fedab = t288;
    *(uint8_t*)0x7fff001fedaa = t289;
    *(uint8_t*)0x7fff001feda9 = t290;
    *(uint64_t*)0x7fff001feda8 = v3045;

    // 0x14057b375: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t291;
    *(uint8_t*)0x7fff001fecfe = t292;
    *(uint8_t*)0x7fff001fecfd = t293;
    *(uint8_t*)0x7fff001fecfc = t294;
    *(uint8_t*)0x7fff001fecfb = t295;
    *(uint8_t*)0x7fff001fecfa = t296;
    *(uint8_t*)0x7fff001fecf9 = t297;
    *(uint64_t*)0x7fff001fecf8 = v3058;

    // 0x14057b384: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t298;
    *(uint8_t*)0x7fff001fecf6 = t299;
    *(uint8_t*)0x7fff001fecf5 = t300;
    *(uint8_t*)0x7fff001fecf4 = t301;
    *(uint8_t*)0x7fff001fecf3 = t302;
    *(uint8_t*)0x7fff001fecf2 = t303;
    *(uint8_t*)0x7fff001fecf1 = t304;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x14057b393: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t305;
    *(uint8_t*)0x7fff001fecee = t306;
    *(uint8_t*)0x7fff001feced = t307;
    *(uint8_t*)0x7fff001fecec = t308;
    *(uint8_t*)0x7fff001feceb = t309;
    *(uint8_t*)0x7fff001fecea = t310;
    *(uint8_t*)0x7fff001fece9 = t311;
    *(uint64_t*)0x7fff001fece8 = v3084;

    // 0x14057b39a: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fece7 = t312;
    *(uint8_t*)0x7fff001fece6 = t313;
    *(uint8_t*)0x7fff001fece5 = t314;
    *(uint8_t*)0x7fff001fece4 = t315;
    *(uint8_t*)0x7fff001fece3 = t316;
    *(uint8_t*)0x7fff001fece2 = t317;
    *(uint8_t*)0x7fff001fece1 = t318;
    *(uint64_t*)0x7fff001fece0 = v3043;

    // 0x14057b3b8: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3119;

    // 0x14057b3d0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x14057b3d7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x97;
    *(uint8_t*)0x7fff001fed16 = 0x2a;
    *(uint8_t*)0x7fff001fed15 = 0x6d;
    *(uint8_t*)0x7fff001fed14 = 0xd9;
    *(uint8_t*)0x7fff001fed13 = 0xc6;
    *(uint8_t*)0x7fff001fed12 = 0xa6;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v3171;

    // 0x14057b3de: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fece7 = t312;
    *(uint8_t*)0x7fff001fece6 = t313;
    *(uint8_t*)0x7fff001fece5 = t314;
    *(uint8_t*)0x7fff001fece4 = t315;
    *(uint8_t*)0x7fff001fece3 = t316;
    *(uint8_t*)0x7fff001fece2 = t317;
    *(uint8_t*)0x7fff001fece1 = t318;
    *(uint64_t*)0x7fff001fece0 = v3043;

    // 0x14057b3fb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5625b8617cca166;

    // 0x14057b401: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3227;

    // 0x14057b439: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x49;
    *(uint8_t*)0x7fff001fedd6 = 0xca;
    *(uint8_t*)0x7fff001fedd5 = 0x6c;
    *(uint8_t*)0x7fff001fedd4 = 0x16;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0xb0;
    *(uint8_t*)0x7fff001fedd1 = 0x4a;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x14057b474: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3371;

    // 0x14057b478: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t319;
    *(uint8_t*)0x7fff001fedb6 = t320;
    *(uint8_t*)0x7fff001fedb5 = t321;
    *(uint8_t*)0x7fff001fedb4 = t322;
    *(uint8_t*)0x7fff001fedb3 = t323;
    *(uint8_t*)0x7fff001fedb2 = t324;
    *(uint8_t*)0x7fff001fedb1 = t325;
    *(uint64_t*)0x7fff001fedb0 = v3041;

    // 0x14057b48d: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3039;

    // 0x14057b49c: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x14057b523: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14057b52d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057b557: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3540;

    // 0x14057b572: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x14057b57d: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14057b58f: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057b59c: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057b5c7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3964;

    // 0x14057b657: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4124;

    // 0x14057b685: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4184;

    // 0x14057b6b3: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x50;
    *(uint8_t*)0x7fff001fed2e = 0xc4;
    *(uint8_t*)0x7fff001fed2d = 0x4f;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0x16;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x3e;
    *(uint64_t*)0x7fff001fed28 = v4244;

    // 0x14057b6e4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x86;
    *(uint8_t*)0x7fff001fed36 = 0xb7;
    *(uint8_t*)0x7fff001fed35 = 0x3d;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0x72;
    *(uint8_t*)0x7fff001fed32 = 0x3c;
    *(uint8_t*)0x7fff001fed31 = 0xcf;
    *(uint64_t*)0x7fff001fed30 = v4304;

    // 0x14057b715: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xe7;
    *(uint8_t*)0x7fff001fed3e = 0xe9;
    *(uint8_t*)0x7fff001fed3d = 0x1a;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0xa5;
    *(uint8_t*)0x7fff001fed39 = 0x84;
    *(uint64_t*)0x7fff001fed38 = v4364;

    // 0x14057b746: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xcb;
    *(uint8_t*)0x7fff001fed46 = 0x76;
    *(uint8_t*)0x7fff001fed45 = 0x31;
    *(uint8_t*)0x7fff001fed44 = 0xb8;
    *(uint8_t*)0x7fff001fed43 = 0x97;
    *(uint8_t*)0x7fff001fed42 = 0xb;
    *(uint8_t*)0x7fff001fed41 = 0xac;
    *(uint64_t*)0x7fff001fed40 = v4424;

    // 0x14057b777: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x2;
    *(uint8_t*)0x7fff001fed4e = 0xdf;
    *(uint8_t*)0x7fff001fed4d = 0x16;
    *(uint8_t*)0x7fff001fed4c = 0xe9;
    *(uint8_t*)0x7fff001fed4b = 0x2e;
    *(uint8_t*)0x7fff001fed4a = 0x94;
    *(uint8_t*)0x7fff001fed49 = 0x18;
    *(uint64_t*)0x7fff001fed48 = v4484;

    // 0x14057b7a8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xa0;
    *(uint8_t*)0x7fff001fed26 = 0xd5;
    *(uint8_t*)0x7fff001fed25 = 0xe;
    *(uint8_t*)0x7fff001fed24 = 0x20;
    *(uint8_t*)0x7fff001fed23 = 0x4b;
    *(uint8_t*)0x7fff001fed22 = 0x1a;
    *(uint8_t*)0x7fff001fed21 = 0x6f;
    *(uint64_t*)0x7fff001fed20 = v4544;

    // 0x14057b7df: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x14057b80e: mov ecx, edx
    *(bytes<0>*)<sym> = t327;

    // 0x14057b84d: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x14057b88c: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x14057b8d3: mov ecx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x14057b8ef: cmp r11, rax
    *(bytes<0>*)<sym> = t331;

    // 0x14057b929: and r13d, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x14057b9bb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5185;

    // 0x14057b9cf: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t333;
    *(uint8_t*)0x7fff001fed56 = t334;
    *(uint8_t*)0x7fff001fed55 = t335;
    *(uint8_t*)0x7fff001fed54 = t336;
    *(uint8_t*)0x7fff001fed53 = t337;
    *(uint8_t*)0x7fff001fed52 = t338;
    *(uint8_t*)0x7fff001fed51 = t339;
    *(uint64_t*)0x7fff001fed50 = v5026;

    // 0x14057ba1d: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v4073;

    // 0x14057ba38: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaec9be89968fb162;

    // 0x14057ba4c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5345;

    // 0x14057ba82: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x8b;
    *(uint8_t*)0x7fff001fed5e = 0x2a;
    *(uint8_t*)0x7fff001fed5d = 0xa7;
    *(uint8_t*)0x7fff001fed5c = 0xc8;
    *(uint8_t*)0x7fff001fed5b = 0xb5;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0x9b;
    *(uint64_t*)0x7fff001fed58 = v5420;

    // 0x14057bb77: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5715;

    // 0x14057bb85: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xdb;
    *(uint8_t*)0x7fff001fed66 = 0xfb;
    *(uint8_t*)0x7fff001fed65 = 0x9f;
    *(uint8_t*)0x7fff001fed64 = 0xab;
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0xbe;
    *(uint8_t*)0x7fff001fed61 = 0x8e;
    *(uint64_t*)0x7fff001fed60 = v5734;

    // 0x14057bbd3: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xcc;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0xf3;
    *(uint8_t*)0x7fff001fed6c = 0x49;
    *(uint8_t*)0x7fff001fed6b = 0xbc;
    *(uint8_t*)0x7fff001fed6a = 0x5b;
    *(uint8_t*)0x7fff001fed69 = 0x19;
    *(uint64_t*)0x7fff001fed68 = v5832;

    // 0x14057bc0e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5898;

    // 0x14057bc25: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5732;

    // 0x14057bc5a: mov ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x14057bc96: mov ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x14057bcd5: mov ecx, edx
    *(bytes<0>*)<sym> = t342;

    // 0x14057bd16: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6229;

    // 0x14057bd4e: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x14057bd67: cmp r12, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x14057bda2: mov ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x14057bdeb: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6348;

    // 0x14057bdf9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t346;
    *(uint8_t*)0x7fff001fede6 = t347;
    *(uint8_t*)0x7fff001fede5 = t348;
    *(uint8_t*)0x7fff001fede4 = t349;
    *(uint8_t*)0x7fff001fede3 = t350;
    *(uint8_t*)0x7fff001fede2 = t351;
    *(uint8_t*)0x7fff001fede1 = t352;
    *(uint64_t*)0x7fff001fede0 = v6508;

    // 0x14057be50: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6607;

    // 0x14057be57: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t353;
    *(uint8_t*)0x7fff001fedbe = t354;
    *(uint8_t*)0x7fff001fedbd = t355;
    *(uint8_t*)0x7fff001fedbc = t356;
    *(uint8_t*)0x7fff001fedbb = t357;
    *(uint8_t*)0x7fff001fedba = t358;
    *(uint8_t*)0x7fff001fedb9 = t359;
    *(uint64_t*)0x7fff001fedb8 = v6637;

    // 0x14057be8c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t360;
    *(uint8_t*)0x7fff001fedde = t361;
    *(uint8_t*)0x7fff001feddd = t362;
    *(uint8_t*)0x7fff001feddc = t363;
    *(uint8_t*)0x7fff001feddb = t364;
    *(uint8_t*)0x7fff001fedda = t365;
    *(uint8_t*)0x7fff001fedd9 = t366;
    *(uint64_t*)0x7fff001fedd8 = v6690;

    // 0x14057bea2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t367;
    *(uint8_t*)0x7fff001fedee = t368;
    *(uint8_t*)0x7fff001feded = t369;
    *(uint8_t*)0x7fff001fedec = t370;
    *(uint8_t*)0x7fff001fedeb = t371;
    *(uint8_t*)0x7fff001fedea = t372;
    *(uint8_t*)0x7fff001fede9 = t373;
    *(uint64_t*)0x7fff001fede8 = v6707;

    // 0x14057bebb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v6724;

    // 0x14057befe: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v6753;

    // 0x14057bf31: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v6801;

    // 0x14057bf60: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v6870;

    // 0x14057bf85: imul edx, edx, 0x870f12cf
    *(bytes<0>*)<sym> = t402;

    // 0x14057bfba: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v7007;

    // 0x14057bfd0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t410;
    *(uint8_t*)0x7fff001fedb6 = t411;
    *(uint8_t*)0x7fff001fedb5 = t412;
    *(uint8_t*)0x7fff001fedb4 = t413;
    *(uint8_t*)0x7fff001fedb3 = t414;
    *(uint8_t*)0x7fff001fedb2 = t415;
    *(uint8_t*)0x7fff001fedb1 = t416;
    *(uint64_t*)0x7fff001fedb0 = v7042;

    // 0x14057bfe9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v7077;

    // 0x14057c05e: and r12d, 0x7c9cb3c
    *(bytes<0>*)<sym> = t424;

    // 0x14057c067: cmp rax, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x14057c06d: or edx, r12d
    *(bytes<0>*)<sym> = t426;

    // 0x14057c070: cmp rcx, r11
    *(bytes<0>*)<sym> = t427;

    // 0x14057c093: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v7273;

    // 0x14057c09b: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v7286;

    // 0x14057c0a4: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v7299;

    // 0x14057c0ad: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t449;
    *(uint8_t*)0x7fff001fee8e = t450;
    *(uint8_t*)0x7fff001fee8d = t451;
    *(uint8_t*)0x7fff001fee8c = t452;
    *(uint8_t*)0x7fff001fee8b = t453;
    *(uint8_t*)0x7fff001fee8a = t454;
    *(uint8_t*)0x7fff001fee89 = t455;
    *(uint64_t*)0x7fff001fee88 = v7312;

    // 0x14057c0b2: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v6903;

    // 0x14057c0b7: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v6927;

    // 0x14057c0c3: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v7347;

    // 0x14057c0cf: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v7360;

    // 0x14057c0de: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v7373;

    // 0x14057c0e6: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t491;
    *(uint8_t*)0x7fff001fef96 = t492;
    *(uint8_t*)0x7fff001fef95 = t493;
    *(uint8_t*)0x7fff001fef94 = t494;
    *(uint8_t*)0x7fff001fef93 = t495;
    *(uint8_t*)0x7fff001fef92 = t496;
    *(uint8_t*)0x7fff001fef91 = t497;
    *(uint64_t*)0x7fff001fef90 = v7112;

    // 0x14057c0ee: mov qword ptr [r12 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t498;
    *(uint8_t*)0x7fff001fef9e = t499;
    *(uint8_t*)0x7fff001fef9d = t500;
    *(uint8_t*)0x7fff001fef9c = t501;
    *(uint8_t*)0x7fff001fef9b = t502;
    *(uint8_t*)0x7fff001fef9a = t503;
    *(uint8_t*)0x7fff001fef99 = t504;
    *(uint64_t*)0x7fff001fef98 = v7136;

    // 0x14057c0f6: adc r10d, 0
    *(bytes<0>*)<sym> = t505;

    // 0x14057c0fa: sub r10d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x14057c0fd: add r10d, 0x3e4e59e
    *(bytes<0>*)<sym> = t507;

    // 0x14057c11c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v7463;

    // 0x14057c182: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7571;

    // 0x14057c1f3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd1;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0xd3;
    *(uint8_t*)0x7fff001fefe4 = 0x3c;
    *(uint8_t*)0x7fff001fefe3 = 0xe0;
    *(uint8_t*)0x7fff001fefe2 = 0xc3;
    *(uint8_t*)0x7fff001fefe1 = 0xd7;
    *(uint64_t*)0x7fff001fefe0 = v7691;

    // 0x14057c202: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t522;
    *(uint8_t*)0x7fff001fefee = t523;
    *(uint8_t*)0x7fff001fefed = t524;
    *(uint8_t*)0x7fff001fefec = t525;
    *(uint8_t*)0x7fff001fefeb = t526;
    *(uint8_t*)0x7fff001fefea = t527;
    *(uint8_t*)0x7fff001fefe9 = t528;
    *(uint64_t*)0x7fff001fefe8 = v7710;

    // 0x140421100: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x140421105;

    // 0x14042110d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x140421111;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t529;
    *(uint8_t*)0x600000000400 = t529;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t530;
    *(uint8_t*)0x600000000400 = t530;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t531;
    *(uint8_t*)0x600000000400 = t531;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t532;
    *(uint8_t*)0x600000000400 = t532;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t533;
    *(uint8_t*)0x600000000400 = t533;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t534;
    *(uint8_t*)0x600000000400 = t534;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t535;
    *(uint8_t*)0x600000000400 = t535;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t536;
    *(uint8_t*)0x600000000400 = t536;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t537;
    *(uint8_t*)0x600000000400 = t537;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t538;
    *(uint8_t*)0x600000000400 = t538;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t539;
    *(uint8_t*)0x600000000400 = t539;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t540;
    *(uint8_t*)0x600000000400 = t540;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t541;
    *(uint8_t*)0x600000000400 = t541;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t542;
    *(uint8_t*)0x600000000400 = t542;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t543;
    *(uint8_t*)0x600000000400 = t543;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t544;
    *(uint8_t*)0x600000000400 = t544;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t545;
    *(uint8_t*)0x600000000400 = t545;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t546;
    *(uint8_t*)0x600000000400 = t546;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t547;
    *(uint8_t*)0x600000000400 = t547;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t548;
    *(uint8_t*)0x600000000400 = t548;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t549;
    *(uint8_t*)0x600000000400 = t549;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t550;
    *(uint8_t*)0x600000000400 = t550;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t551;
    *(uint8_t*)0x600000000400 = t551;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t552;
    *(uint8_t*)0x600000000400 = t552;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t553;
    *(uint8_t*)0x600000000400 = t553;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t554;
    *(uint8_t*)0x600000000400 = t554;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t555;
    *(uint8_t*)0x600000000400 = t555;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t556;
    *(uint8_t*)0x600000000400 = t556;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t557;
    *(uint8_t*)0x600000000400 = t557;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t558;
    *(uint8_t*)0x600000000400 = t558;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t559;
    *(uint8_t*)0x600000000400 = t559;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t560;
    *(uint8_t*)0x600000000400 = t560;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t561;
    *(uint8_t*)0x600000000400 = t561;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t562;
    *(uint8_t*)0x600000000400 = t562;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t563;
    *(uint8_t*)0x600000000400 = t563;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t564;
    *(uint8_t*)0x600000000400 = t564;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t565;
    *(uint8_t*)0x600000000400 = t565;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t566;
    *(uint8_t*)0x600000000400 = t566;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t567;
    *(uint8_t*)0x600000000400 = t567;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t568;
    *(uint8_t*)0x600000000400 = t568;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t569;
    *(uint8_t*)0x600000000400 = t569;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t570;
    *(uint8_t*)0x600000000400 = t570;
```
