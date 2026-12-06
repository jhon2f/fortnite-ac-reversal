# Devirtualized pseudocode — chain bdll_1803db682

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803db682` |
| seed | `0x30eb820b336849ff` |
| insns_emulated | `3577` |
| expected_insns | `881` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x89860cd1456614df` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6371 |
| stmts after lifting | 2163 |
| constant-only writes before fold | 1315 |
| constant-only writes after fold  | 1315 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x3e967c5e6f17c22b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x89860cd1456614e1
```

## CSE common sub-expressions

```
    t1 = (v5196 - v4841)
    t2 = (v5210 * v4841)
    t3 = (v5346 - v5296)
    t4 = zext<?>(v5373)
    t5 = zext<?>(v5376)
    t6 = zext<?>(v5384)
    t7 = zext<?>(v5395)
    t8 = zext<?>(v5400)
    t9 = zext<?>(v5408)
   t10 = zext<?>(v5417)
   t11 = zext<?>(v5420)
   t12 = zext<?>(v5429)
   t13 = (v5437 >> 0x1e)
   t14 = (v5446 >> 0x1d)
   t15 = zext<?>(v5457)
   t16 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5499)
   t19 = zext<?>(v5510)
   t20 = zext<?>(v5515)
   t21 = zext<?>(v5523)
   t22 = zext<?>(v5532)
   t23 = zext<?>(v5541)
   t24 = (v5533 << 0x1e)
   t25 = (v5430 | v5549)
   t26 = (v5448 >> 0x3c)
   t27 = (v5563 >> 0x3b)
   t28 = concat(extract<63:8>(v5572), (extract<7:0>(v5572) & 0xd))
   t29 = concat(0x3d25f9, ((v5588 == 1) ? 0x1 : 0x0))
   t30 = concat(extract<63:8>(v5500), ((v5601 == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, (((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)))
   t32 = concat(0x0, ((((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) | ((v5588 == 1) ? 0x1 : 0x0)))
   t33 = zext<?>(v5619)
   t34 = zext<?>(v5628)
   t35 = concat(extract<63:8>(v5629), ((v5642 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v5542), (((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v5542), ((((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0) | ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0))))
   t39 = concat(extract<63:8>(v5542), (((((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0) | ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5572) & 0xd)))
   t40 = concat(0x0, (((((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) | ((v5588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5565)))
   t41 = (v5712 & v5556)
   t42 = concat(0x0, ((((((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) | ((v5588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5565)) - (((((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0) | ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5572) & 0xd))))
   t43 = concat(0x0, (((((((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) | ((v5588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5565)) - (((((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0) | ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5572) & 0xd))) + 0x6))
   t44 = zext<?>(v5738)
   t45 = (v5739 << 0x3c)
   t46 = (v5714 | v5741)
   t47 = (v5766 - v5296)
   t48 = (v5367 + v5296)
   t49 = (v5768 - v5367)
   t50 = (v5834 & v5836)
   t51 = (v5838 + v5838)
   t52 = (v5853 + v5836)
   t53 = (v5855 - v5845)
   t54 = (v5863 & v5873)
   t55 = (v5882 >> 0x28)
   t56 = (v5891 >> 0x27)
   t57 = zext<?>(v5902)
   t58 = zext<?>(v5920)
   t59 = (v5865 & v5873)
   t60 = zext<?>(v5944)
   t61 = zext<?>(v5964)
   t62 = (v5965 << 0x28)
   t63 = (v5973 | v5929)
   t64 = (v6000 ^ v5893)
   t65 = -(v6015)
   t66 = (v6025 - v5980)
   t67 = (v6008 + v6080)
   t68 = (v6071 + v6080)
   t69 = (v6096 - v6106)
   t70 = (v6027 - v6110)
   t71 = (v6110 + v5980)
   t72 = (v6265 - v6257)
   t73 = (v6267 + v6275)
   t74 = (v6332 - v6257)
   t75 = (v6342 - v6328)
   t76 = (v6291 - v6350)
   t77 = (v6378 + v6386)
   t78 = (v6539 * v6541)
   t79 = (v6574 * v6576)
   t80 = (v6576 - v5980)
   t81 = (v6017 - v6592)
   t82 = (v6578 + v6596)
   t83 = (v5980 + v6618)
   t84 = (v6582 - v6618)
   t85 = (v6596 + v5748)
   t86 = (v7433 * v7431)
   t87 = (v7439 >> 0x20)
   t88 = (v7448 >> 0x3c)
   t89 = (v7441 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
   t90 = (v7457 ^ v7435)
   t91 = (v7464 * v7431)
   t92 = (v7471 ^ v7429)
   t93 = (v7482 * v7475)
   t94 = -(v7484)
   t95 = (v7500 * v7475)
   t96 = -(v7502)
   t97 = (v7518 * v7475)
   t98 = -(v7520)
   t99 = (v7536 * v7475)
  t100 = -(v7538)
  t101 = (v7554 * v7475)
  t102 = (v7560 ^ v7429)
  t103 = (v7562 ^ v7556)
  t104 = (v7576 * v7475)
  t105 = (v7582 - v7578)
  t106 = extract<63:56>(v2059)
  t107 = extract<55:48>(v2059)
  t108 = extract<47:40>(v2059)
  t109 = extract<39:32>(v2059)
  t110 = extract<31:24>(v2059)
  t111 = extract<23:16>(v2059)
  t112 = extract<15:8>(v2059)
  t113 = extract<63:56>(v2050)
  t114 = extract<55:48>(v2050)
  t115 = extract<47:40>(v2050)
  t116 = extract<39:32>(v2050)
  t117 = extract<31:24>(v2050)
  t118 = extract<23:16>(v2050)
  t119 = extract<15:8>(v2050)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2049)
  t135 = extract<55:48>(v2049)
  t136 = extract<47:40>(v2049)
  t137 = extract<39:32>(v2049)
  t138 = extract<31:24>(v2049)
  t139 = extract<23:16>(v2049)
  t140 = extract<15:8>(v2049)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2051)
  t156 = extract<55:48>(v2051)
  t157 = extract<47:40>(v2051)
  t158 = extract<39:32>(v2051)
  t159 = extract<31:24>(v2051)
  t160 = extract<23:16>(v2051)
  t161 = extract<15:8>(v2051)
  t162 = extract<63:56>(v2247)
  t163 = extract<55:48>(v2247)
  t164 = extract<47:40>(v2247)
  t165 = extract<39:32>(v2247)
  t166 = extract<31:24>(v2247)
  t167 = extract<23:16>(v2247)
  t168 = extract<15:8>(v2247)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v4843)
  t191 = extract<55:48>(v4843)
  t192 = extract<47:40>(v4843)
  t193 = extract<39:32>(v4843)
  t194 = extract<31:24>(v4843)
  t195 = extract<23:16>(v4843)
  t196 = extract<15:8>(v4843)
  t197 = extract<63:56>(v4869)
  t198 = extract<55:48>(v4869)
  t199 = extract<47:40>(v4869)
  t200 = extract<39:32>(v4869)
  t201 = extract<31:24>(v4869)
  t202 = extract<23:16>(v4869)
  t203 = extract<15:8>(v4869)
  t204 = extract<63:56>(v4882)
  t205 = extract<55:48>(v4882)
  t206 = extract<47:40>(v4882)
  t207 = extract<39:32>(v4882)
  t208 = extract<31:24>(v4882)
  t209 = extract<23:16>(v4882)
  t210 = extract<15:8>(v4882)
  t211 = extract<63:56>(v4895)
  t212 = extract<55:48>(v4895)
  t213 = extract<47:40>(v4895)
  t214 = extract<39:32>(v4895)
  t215 = extract<31:24>(v4895)
  t216 = extract<23:16>(v4895)
  t217 = extract<15:8>(v4895)
  t218 = extract<63:56>(v4908)
  t219 = extract<55:48>(v4908)
  t220 = extract<47:40>(v4908)
  t221 = extract<39:32>(v4908)
  t222 = extract<31:24>(v4908)
  t223 = extract<23:16>(v4908)
  t224 = extract<15:8>(v4908)
  t225 = extract<63:56>(v4921)
  t226 = extract<55:48>(v4921)
  t227 = extract<47:40>(v4921)
  t228 = extract<39:32>(v4921)
  t229 = extract<31:24>(v4921)
  t230 = extract<23:16>(v4921)
  t231 = extract<15:8>(v4921)
  t232 = extract<63:56>(v4934)
  t233 = extract<55:48>(v4934)
  t234 = extract<47:40>(v4934)
  t235 = extract<39:32>(v4934)
  t236 = extract<31:24>(v4934)
  t237 = extract<23:16>(v4934)
  t238 = extract<15:8>(v4934)
  t239 = extract<63:56>(v4947)
  t240 = extract<55:48>(v4947)
  t241 = extract<47:40>(v4947)
  t242 = extract<39:32>(v4947)
  t243 = extract<31:24>(v4947)
  t244 = extract<23:16>(v4947)
  t245 = extract<15:8>(v4947)
  t246 = extract<63:56>(v5348)
  t247 = extract<55:48>(v5348)
  t248 = extract<47:40>(v5348)
  t249 = extract<39:32>(v5348)
  t250 = extract<31:24>(v5348)
  t251 = extract<23:16>(v5348)
  t252 = extract<15:8>(v5348)
  t253 = extract<31:0>(v5371)
  t254 = (v5373 & 0x37c7337)
  t255 = (v5376 + v5376)
  t256 = extract<31:0>((v5371 + v5393))
  t257 = (v5395 & 0x3fffffff)
  t258 = -(v5384)
  t259 = extract<31:0>((v5371 + v5409))
  t260 = (v5417 + 0x237c7337)
  t261 = (v5420 & 0x3fffffff)
  t262 = (extract<31:0>(v5450) & 0x3a4bf313)
  t263 = (v5400 - 0x237c7337)
  t264 = (v5429 - v5400)
  t265 = (extract<31:0>(v5439) + extract<31:0>(v5480))
  t266 = extract<31:0>((v5500 + v5508))
  t267 = (v5510 & 0x3fffffff)
  t268 = (v5510 - v5457)
  t269 = (v5523 - extract<31:0>(v5497))
  t270 = (0x3fffffff & v5532)
  t271 = (v5515 - 0x3d25f989)
  t272 = (v5499 & 0x3fffffff)
  t273 = (v5457 + extract<31:0>(v5497))
  t274 = -(v5619)
  t275 = (v5628 & 0x3fffffff)
  t276 = (v5541 - v5515)
  t277 = extract<63:56>(v5236)
  t278 = extract<55:48>(v5236)
  t279 = extract<47:40>(v5236)
  t280 = extract<39:32>(v5236)
  t281 = extract<31:24>(v5236)
  t282 = extract<23:16>(v5236)
  t283 = extract<15:8>(v5236)
  t284 = (((((((v5474 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) | ((v5588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5565)) - (((((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0) | ((((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0) & ((v5642 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5572) & 0xd))) + 0x6)
  t285 = zext<?>(v5737)
  t286 = extract<63:56>(v5748)
  t287 = extract<55:48>(v5748)
  t288 = extract<47:40>(v5748)
  t289 = extract<39:32>(v5748)
  t290 = extract<31:24>(v5748)
  t291 = extract<23:16>(v5748)
  t292 = extract<15:8>(v5748)
  t293 = (extract<31:0>(v5895) & 0x929685)
  t294 = (v5875 - v5910)
  t295 = (extract<31:0>(v5884) + zext<?>(v5914))
  t296 = (v5875 - v5929)
  t297 = (v5920 - (v5902 + zext<?>(v5938)))
  t298 = extract<63:56>(v5832)
  t299 = extract<55:48>(v5832)
  t300 = extract<47:40>(v5832)
  t301 = extract<39:32>(v5832)
  t302 = extract<31:24>(v5832)
  t303 = extract<23:16>(v5832)
  t304 = extract<15:8>(v5832)
  t305 = (v5944 + 0xffc94b42)
  t306 = extract<63:56>(v6227)
  t307 = extract<55:48>(v6227)
  t308 = extract<47:40>(v6227)
  t309 = extract<39:32>(v6227)
  t310 = extract<31:24>(v6227)
  t311 = extract<23:16>(v6227)
  t312 = extract<15:8>(v6227)
  t313 = extract<63:56>(v6520)
  t314 = extract<55:48>(v6520)
  t315 = extract<47:40>(v6520)
  t316 = extract<39:32>(v6520)
  t317 = extract<31:24>(v6520)
  t318 = extract<23:16>(v6520)
  t319 = extract<15:8>(v6520)
  t320 = extract<63:56>(v6553)
  t321 = extract<55:48>(v6553)
  t322 = extract<47:40>(v6553)
  t323 = extract<39:32>(v6553)
  t324 = extract<31:24>(v6553)
  t325 = extract<23:16>(v6553)
  t326 = extract<15:8>(v6553)
  t327 = extract<63:56>(v6714)
  t328 = extract<55:48>(v6714)
  t329 = extract<47:40>(v6714)
  t330 = extract<39:32>(v6714)
  t331 = extract<31:24>(v6714)
  t332 = extract<23:16>(v6714)
  t333 = extract<15:8>(v6714)
  t334 = extract<63:56>(v7291)
  t335 = extract<55:48>(v7291)
  t336 = extract<47:40>(v7291)
  t337 = extract<39:32>(v7291)
  t338 = extract<31:24>(v7291)
  t339 = extract<23:16>(v7291)
  t340 = extract<15:8>(v7291)
  t341 = extract<63:56>(v7295)
  t342 = extract<55:48>(v7295)
  t343 = extract<47:40>(v7295)
  t344 = extract<39:32>(v7295)
  t345 = extract<31:24>(v7295)
  t346 = extract<23:16>(v7295)
  t347 = extract<15:8>(v7295)
  t348 = extract<63:56>(v7311)
  t349 = extract<55:48>(v7311)
  t350 = extract<47:40>(v7311)
  t351 = extract<39:32>(v7311)
  t352 = extract<31:24>(v7311)
  t353 = extract<23:16>(v7311)
  t354 = extract<15:8>(v7311)
  t355 = extract<63:56>(v7269)
  t356 = extract<55:48>(v7269)
  t357 = extract<47:40>(v7269)
  t358 = extract<39:32>(v7269)
  t359 = extract<31:24>(v7269)
  t360 = extract<23:16>(v7269)
  t361 = extract<15:8>(v7269)
  t362 = extract<63:56>(v7303)
  t363 = extract<55:48>(v7303)
  t364 = extract<47:40>(v7303)
  t365 = extract<39:32>(v7303)
  t366 = extract<31:24>(v7303)
  t367 = extract<23:16>(v7303)
  t368 = extract<15:8>(v7303)
  t369 = extract<7:0>(v7578)
  t370 = (0x2 * extract<7:0>(v7578))
  t371 = (0x3 * extract<7:0>(v7578))
  t372 = (0x4 * extract<7:0>(v7578))
  t373 = (0x5 * extract<7:0>(v7578))
  t374 = (0x6 * extract<7:0>(v7578))
  t375 = (0x7 * extract<7:0>(v7578))
  t376 = (0x8 * extract<7:0>(v7578))
  t377 = (0x9 * extract<7:0>(v7578))
  t378 = (0xa * extract<7:0>(v7578))
  t379 = (0xb * extract<7:0>(v7578))
  t380 = (0xc * extract<7:0>(v7578))
  t381 = (0xd * extract<7:0>(v7578))
  t382 = (0xe * extract<7:0>(v7578))
  t383 = (0xf * extract<7:0>(v7578))
  t384 = (0x10 * extract<7:0>(v7578))
  t385 = (0x11 * extract<7:0>(v7578))
  t386 = (0x12 * extract<7:0>(v7578))
  t387 = (0x13 * extract<7:0>(v7578))
  t388 = (0x14 * extract<7:0>(v7578))
  t389 = (0x15 * extract<7:0>(v7578))
  t390 = (0x16 * extract<7:0>(v7578))
  t391 = (0x17 * extract<7:0>(v7578))
  t392 = (0x18 * extract<7:0>(v7578))
  t393 = (0x19 * extract<7:0>(v7578))
  t394 = (0x1a * extract<7:0>(v7578))
  t395 = (0x1b * extract<7:0>(v7578))
  t396 = (0x1c * extract<7:0>(v7578))
  t397 = (0x1d * extract<7:0>(v7578))
  t398 = (0x1e * extract<7:0>(v7578))
  t399 = (0x1f * extract<7:0>(v7578))
  t400 = (0x20 * extract<7:0>(v7578))
  t401 = (0x21 * extract<7:0>(v7578))
  t402 = (0x22 * extract<7:0>(v7578))
  t403 = (0x23 * extract<7:0>(v7578))
  t404 = (0x24 * extract<7:0>(v7578))
  t405 = (0x25 * extract<7:0>(v7578))
  t406 = (0x26 * extract<7:0>(v7578))
  t407 = (0x27 * extract<7:0>(v7578))
  t408 = (0x28 * extract<7:0>(v7578))
  t409 = (0x29 * extract<7:0>(v7578))
  t410 = (0x2a * extract<7:0>(v7578))
  t411 = (0x2b * extract<7:0>(v7578))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810397d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808efda2: mov rbp, rsp
    rbp = v2770;

    // 0x1808efdac: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1808efdbb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1808efe16: mov rcx, r9
    rcx = v2792;

    // 0x1808efe41: mov r14, r8
    r14 = v2883;

    // 0x1808efe9d: mov rbx, rax
    rbx = v3038;

    // 0x1808efec3: mov r9, rax
    r9 = v3057;

    // 0x1808efecd: mov rcx, r9
    rcx = v3081;

    // 0x1808efed4: mov rdi, r9
    rdi = v3081;

    // 0x1808eff00: mov r8, rax
    r8 = v3057;

    // 0x1808eff0a: mov rcx, r8
    rcx = v3153;

    // 0x1808eff11: mov r9, r8
    r9 = v3153;

    // 0x1808eff2f: mov r11, rax
    r11 = v3057;

    // 0x1808eff39: mov rcx, r11
    rcx = v3211;

    // 0x1808eff40: mov r8, r11
    r8 = v3211;

    // 0x1808eff6b: mov r10, rax
    r10 = v3057;

    // 0x1808eff75: mov rcx, r10
    rcx = v3279;

    // 0x1808eff7c: mov r11, r10
    r11 = v3279;

    // 0x1808effc4: mov r9, rax
    r9 = v3057;

    // 0x1808effce: mov rcx, r9
    rcx = v3386;

    // 0x1808effd5: mov r10, r9
    r10 = v3386;

    // 0x1808f0000: mov r14, rcx
    r14 = v3447;

    // 0x1808f0007: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1808f0019: mov r10, r13
    r10 = v3467;

    // 0x1808f001c: xor r10, r9
    r10 = v3469;

    // 0x1808f0023: mov rcx, r10
    rcx = v3480;

    // 0x1808f002a: mov r8, r10
    r8 = v3480;

    // 0x1808f003e: mov rbx, r13
    rbx = v3467;

    // 0x1808f0041: xor rbx, r11
    rbx = v3509;

    // 0x1808f0048: mov rcx, rbx
    rcx = v3520;

    // 0x1808f004f: mov rdi, rbx
    rdi = v3520;

    // 0x1808f0081: mov r10, r13
    r10 = v3467;

    // 0x1808f0084: xor r10, r8
    r10 = v3587;

    // 0x1808f008b: mov rcx, r10
    rcx = v3598;

    // 0x1808f0092: mov r11, r10
    r11 = v3598;

    // 0x1808f00cb: sub r8, rsi
    r8 = v3678;

    // 0x1808f00ce: imul r8, r10
    r8 = v3680;

    // 0x1808f00e2: mov r10, r13
    r10 = v3467;

    // 0x1808f00e5: xor r10, r9
    r10 = v3701;

    // 0x1808f00ec: mov rcx, r10
    rcx = v3712;

    // 0x1808f00f3: mov r11, r10
    r11 = v3712;

    // 0x1808f011d: mov r11, r9
    r11 = v3783;

    // 0x1808f012a: mov r10, r13
    r10 = v3467;

    // 0x1808f012d: xor r10, r9
    r10 = v3787;

    // 0x1808f0134: mov rcx, r10
    rcx = v3798;

    // 0x1808f013b: mov rbx, r10
    rbx = v3798;

    // 0x1808f0160: add r8, rsi
    r8 = v3688;

    // 0x1808f0163: mov rcx, rbx
    rcx = v3858;

    // 0x1808f017a: add rdx, r8
    rdx = v3876;

    // 0x1808f017d: mov r14, rdx
    r14 = v3908;

    // 0x1808f018a: mov r9, rax
    r9 = v3057;

    // 0x1808f0194: mov rcx, r9
    rcx = v3929;

    // 0x1808f019b: mov rdi, r9
    rdi = v3929;

    // 0x1808f01af: mov r11, rax
    r11 = v3057;

    // 0x1808f01b9: mov rcx, r11
    rcx = v3969;

    // 0x1808f01c0: mov rsi, r11
    rsi = v3969;

    // 0x1808f01f2: mov r11, rax
    r11 = v3057;

    // 0x1808f01f5: mov r9, rax
    r9 = v3057;

    // 0x1808f01ff: mov rcx, r9
    rcx = v4049;

    // 0x1808f0206: mov r10, r9
    r10 = v4049;

    // 0x1808f025f: mov r8, r11
    r8 = v4038;

    // 0x1808f0270: mov rcx, r8
    rcx = v4185;

    // 0x1808f0277: mov r9, r8
    r9 = v4185;

    // 0x1808f02a9: mov rdx, rcx
    rdx = v4257;

    // 0x1808f02ba: mov rdi, r11
    rdi = v4038;

    // 0x1808f02c4: mov rcx, rdi
    rcx = v4288;

    // 0x1808f02cb: mov r8, rdi
    r8 = v4288;

    // 0x1808f02e6: mov rcx, r8
    rcx = v4328;

    // 0x1808f02f4: sub rcx, r12
    rcx = v4359;

    // 0x1808f030e: mov r9, r13
    r9 = v3467;

    // 0x1808f0311: mov rdi, r13
    rdi = v3467;

    // 0x1808f0314: xor rdi, rsi
    rdi = v4396;

    // 0x1808f031b: mov rcx, rdi
    rcx = v4409;

    // 0x1808f0322: mov r13, rdi
    r13 = v4409;

    // 0x1808f0339: mov r8, r9
    r8 = v4398;

    // 0x1808f033c: mov rbx, r9
    rbx = v4398;

    // 0x1808f033f: xor r8, rdi
    r8 = v4445;

    // 0x1808f0346: mov rcx, r8
    rcx = v4458;

    // 0x1808f034d: mov r9, r8
    r9 = v4458;

    // 0x1808f0354: shr r9, cl
    r9 = v4473;

    // 0x1808f0366: mov r10, qword ptr [rbp - 0x98]
    r10 = v2883;

    // 0x1808f0377: add rsi, r14
    rsi = v3916;

    // 0x1808f03b2: mov r8, rbx
    r8 = v4449;

    // 0x1808f03b5: mov rax, rbx
    rax = v4449;

    // 0x1808f03b8: xor r8, rdi
    r8 = v4577;

    // 0x1808f03bf: mov rcx, r8
    rcx = v4590;

    // 0x1808f03c6: mov r9, r8
    r9 = v4590;

    // 0x1808f03ed: mov rbx, rdi
    rbx = v4654;

    // 0x1808f0401: mov r8, rax
    r8 = v4581;

    // 0x1808f040b: xor r8, rdi
    r8 = v4669;

    // 0x1808f0412: mov rcx, r8
    rcx = v4691;

    // 0x1808f0419: mov r9, r8
    r9 = v4691;

    // 0x1808f046a: mov r9, rax
    r9 = v4581;

    // 0x1808f046d: xor r9, r8
    r9 = v4786;

    // 0x1808f0474: mov rcx, r9
    rcx = v4797;

    // 0x1808f047b: mov r10, r9
    r10 = v4797;

    // 0x1808f0485: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x1808f0489: mov rbx, qword ptr [rdx]
    rbx = v2710;

    // 0x1808f0493: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x1808f0497: mov rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x1808f049f: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x1808f04aa: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x1808f04b5: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x1808f04c3: mov rax, qword ptr [rdx + 0xa0]
    rax = v2055;

    // 0x1808f04d1: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x1808f04dc: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x1808f04ea: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x1808f04f8: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x1808f0529: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2924;

    // 0x1808f0531: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3112;

    // 0x1808f0535: mov r12, qword ptr [rbp - 0x38]
    r12 = v3344;

    // 0x1808f054b: mov r8, r10
    r8 = v5035;

    // 0x1808f0552: sub r8, qword ptr [rbp - 0x30]
    r8 = v5055;

    // 0x1808f0556: sub r8, r11
    r8 = v5063;

    // 0x1808f0559: sub r8, r15
    r8 = v5071;

    // 0x1808f056c: add rsi, r15
    rsi = v5097;

    // 0x1808f058e: add rdx, rax
    rdx = v5115;

    // 0x1808f05b7: mov rax, rdx
    rax = v5177;

    // 0x1808f05ba: sub rax, rcx
    rax = t1;

    // 0x1808f05cc: imul r14, rcx
    r14 = t2;

    // 0x1808f05d0: add rcx, rax
    rcx = v4841;

    // 0x1808f05d3: sub r14, rax
    r14 = v5212;

    // 0x1808f05da: add r14, rcx
    r14 = v5216;

    // 0x1808f05e7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4038;

    // 0x1808f05ee: mov rax, rdi
    rax = v5246;

    // 0x1808f060c: mov rax, qword ptr [rbp - 0x58]
    rax = v3447;

    // 0x1808f0610: or rax, qword ptr [rbp - 0x68]
    rax = v3660;

    // 0x1808f0618: or rax, qword ptr [rbp - 0x20]
    rax = v5305;

    // 0x1808f061c: mov r8, qword ptr [rbp - 0x10]
    r8 = v4257;

    // 0x1808f0620: or r8, qword ptr [rbp - 0x60]
    r8 = v3829;

    // 0x1808f0624: or r8, rax
    r8 = v5323;

    // 0x1808f0627: mov rax, qword ptr [rbp - 0x48]
    rax = v4843;

    // 0x1808f062b: sub rax, rdi
    rax = t3;

    // 0x1808f0632: imul r8, rax
    r8 = v5348;

    // 0x1808f0636: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4908;

    // 0x1808f063a: mov eax, edx
    rax = t4;

    // 0x1808f063c: and eax, 0x37c7337
    rax = t5;

    // 0x1808f0641: add eax, eax
    rax = t6;

    // 0x1808f0648: lea esi, [rdx + rcx]
    rsi = t7;

    // 0x1808f0650: and esi, ebx
    rsi = t8;

    // 0x1808f0652: neg eax
    rax = t9;

    // 0x1808f0654: lea r10d, [rdx + rax]
    r10 = t10;

    // 0x1808f0658: add r10d, 0x237c7337
    r10 = t11;

    // 0x1808f065f: and r10d, ebx
    r10 = t12;

    // 0x1808f0662: mov r11, rdx
    r11 = v5371;

    // 0x1808f0665: shr r11, 0x1e
    r11 = t13;

    // 0x1808f0669: mov r9, rdx
    r9 = v5371;

    // 0x1808f066c: mov r12, rdx
    r12 = v5371;

    // 0x1808f066f: shr r9, 0x1d
    r9 = t14;

    // 0x1808f0673: and r9d, 0x3a4bf313
    r9 = t15;

    // 0x1808f067e: setb al
    rax = t16;

    // 0x1808f0686: seta dl
    rdx = t17;

    // 0x1808f0689: add r11d, eax
    r11 = t18;

    // 0x1808f0692: lea ecx, [r11 + r15]
    rcx = t19;

    // 0x1808f0696: mov esi, ecx
    rsi = t19;

    // 0x1808f0698: and esi, ebx
    rsi = t20;

    // 0x1808f069a: sub ecx, r9d
    rcx = t21;

    // 0x1808f069d: sub ecx, edx
    rcx = t22;

    // 0x1808f069f: and ebx, ecx
    rbx = t23;

    // 0x1808f06a1: shl rcx, 0x1e
    rcx = t24;

    // 0x1808f06a5: or r10, rcx
    r10 = t25;

    // 0x1808f06a8: mov rcx, r12
    rcx = v5448;

    // 0x1808f06ab: shr r12, 0x3c
    r12 = t26;

    // 0x1808f06af: shr rcx, 0x3b
    rcx = t27;

    // 0x1808f06b3: and cl, 0xd
    rcx = t28;

    // 0x1808f06b9: setb r15b
    r15 = t29;

    // 0x1808f06c4: sete r11b
    r11 = t30;

    // 0x1808f06c8: and al, r11b
    rax = t31;

    // 0x1808f06cb: or al, r15b
    rax = t32;

    // 0x1808f06ce: add r9d, edx
    r9 = t33;

    // 0x1808f06d1: neg r9d
    r9 = t34;

    // 0x1808f06db: sete r9b
    r9 = t35;

    // 0x1808f06df: and dl, r9b
    rdx = t36;

    // 0x1808f06e4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5147;

    // 0x1808f06e8: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x1808f06f4: seta bl
    rbx = t37;

    // 0x1808f06f7: or bl, dl
    rbx = t38;

    // 0x1808f06f9: add bl, cl
    rbx = t39;

    // 0x1808f06fb: add al, r12b
    rax = t40;

    // 0x1808f0708: and rcx, r10
    rcx = t41;

    // 0x1808f070b: sub al, bl
    rax = t42;

    // 0x1808f070d: add al, 6
    rax = t43;

    // 0x1808f070f: movzx eax, al
    rax = t44;

    // 0x1808f0712: shl rax, 0x3c
    rax = t45;

    // 0x1808f0716: or rcx, rax
    rcx = t46;

    // 0x1808f071d: mov rax, rcx
    rax = v5748;

    // 0x1808f0720: sub rax, rdi
    rax = t47;

    // 0x1808f0723: lea rcx, [r8 + rdi]
    rcx = t48;

    // 0x1808f0727: sub rax, r8
    rax = t49;

    // 0x1808f072a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5348;

    // 0x1808f0731: mov r9, qword ptr [rbp - 0x80]
    r9 = v4537;

    // 0x1808f0739: add rcx, rax
    rcx = v5776;

    // 0x1808f073c: sub rdx, rax
    rdx = v5788;

    // 0x1808f073f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5125;

    // 0x1808f074a: add rdx, rcx
    rdx = v5802;

    // 0x1808f074d: mov r8, rdx
    r8 = v5824;

    // 0x1808f075a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4908;

    // 0x1808f075e: and rax, rdi
    rax = t50;

    // 0x1808f0761: add rax, rax
    rax = t51;

    // 0x1808f076e: add rcx, rdi
    rcx = t52;

    // 0x1808f0771: mov rdx, rcx
    rdx = v5855;

    // 0x1808f0774: sub rcx, rax
    rcx = t53;

    // 0x1808f0781: and rdx, r10
    rdx = t54;

    // 0x1808f0784: mov r14, rdi
    r14 = v5836;

    // 0x1808f0787: shr r14, 0x28
    r14 = t55;

    // 0x1808f078b: mov rsi, rdi
    rsi = v5836;

    // 0x1808f078e: mov rax, rdi
    rax = v5836;

    // 0x1808f0791: shr rsi, 0x27
    rsi = t56;

    // 0x1808f0795: and esi, 0x929685
    rsi = t57;

    // 0x1808f07a8: adc r14d, 0
    r14 = t58;

    // 0x1808f07ac: and rcx, r10
    rcx = t59;

    // 0x1808f07b2: sbb r14d, esi
    r14 = t60;

    // 0x1808f07b9: add r14d, 0xffc94b42
    r14 = t61;

    // 0x1808f07c0: shl r14, 0x28
    r14 = t62;

    // 0x1808f07c4: or r14, rcx
    r14 = t63;

    // 0x1808f07d1: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x1808f07e8: xor rdx, rax
    rdx = t64;

    // 0x1808f07eb: mov r15, r14
    r15 = v5980;

    // 0x1808f07ee: neg r15
    r15 = t65;

    // 0x1808f07f1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4869;

    // 0x1808f07f8: sub r10, r14
    r10 = t66;

    // 0x1808f07fb: mov rsi, r10
    rsi = v6027;

    // 0x1808f07fe: mov rax, qword ptr [rbp - 0x58]
    rax = v3447;

    // 0x1808f080f: mov r13, qword ptr [rbp - 0x30]
    r13 = v5177;

    // 0x1808f0813: mov r8, qword ptr [rbp - 0x88]
    r8 = v4038;

    // 0x1808f0820: mov rcx, r15
    rcx = v6017;

    // 0x1808f0823: sub rcx, rsi
    rcx = v6078;

    // 0x1808f0826: add rdx, rcx
    rdx = t67;

    // 0x1808f0829: add r8, rcx
    r8 = t68;

    // 0x1808f082c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3660;

    // 0x1808f0830: imul rdx, rbx
    rdx = v6088;

    // 0x1808f0834: add rsi, rdx
    rsi = v6106;

    // 0x1808f0837: sub r8, rdx
    r8 = t69;

    // 0x1808f083a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4127;

    // 0x1808f083e: or rdx, qword ptr [rbp - 0x10]
    rdx = v4257;

    // 0x1808f0846: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3829;

    // 0x1808f084a: or rcx, rdx
    rcx = v6128;

    // 0x1808f084d: sub r10, rsi
    r10 = t70;

    // 0x1808f0850: add rsi, r14
    rsi = t71;

    // 0x1808f0853: mov rdx, r10
    rdx = v6155;

    // 0x1808f085a: add rsi, rdx
    rsi = v6163;

    // 0x1808f085d: sub r8, rdx
    r8 = v6118;

    // 0x1808f0860: sub r10, rdx
    r10 = v6155;

    // 0x1808f0863: mov rdi, r9
    rdi = v5796;

    // 0x1808f086a: add rsi, r8
    rsi = v6177;

    // 0x1808f086d: sub r10, r8
    r10 = v6193;

    // 0x1808f0874: add r10, rsi
    r10 = v6207;

    // 0x1808f0877: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x1808f0893: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4882;

    // 0x1808f089a: sub r9, rdx
    r9 = t72;

    // 0x1808f08a7: add r9, r8
    r9 = t73;

    // 0x1808f08aa: mov r8, rax
    r8 = v6037;

    // 0x1808f08b1: mov rax, r9
    rax = v6277;

    // 0x1808f08c4: sub r9, r8
    r9 = v6302;

    // 0x1808f08d4: imul r10, rbx
    r10 = v6320;

    // 0x1808f08d8: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4895;

    // 0x1808f08df: sub rbx, rdx
    rbx = t74;

    // 0x1808f08e2: sub rbx, r8
    rbx = v6334;

    // 0x1808f08e5: add r8, r10
    r8 = v6328;

    // 0x1808f08e8: sub rbx, r10
    rbx = t75;

    // 0x1808f08eb: sub rax, r8
    rax = t76;

    // 0x1808f08f2: sub rbx, rcx
    rbx = v6358;

    // 0x1808f08ff: add rbx, r9
    rbx = t77;

    // 0x1808f0905: sub rax, rcx
    rax = v6366;

    // 0x1808f0908: add rdx, rcx
    rdx = v6396;

    // 0x1808f090f: mov r10, rdi
    r10 = v6201;

    // 0x1808f0912: sub rax, rbx
    rax = v6404;

    // 0x1808f0915: add rdx, rbx
    rdx = v6412;

    // 0x1808f0929: add rcx, rax
    rcx = v6444;

    // 0x1808f092c: mov rdi, rsi
    rdi = v6235;

    // 0x1808f093e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4921;

    // 0x1808f0945: sub rsi, r13
    rsi = v6488;

    // 0x1808f094e: mov rdx, rcx
    rdx = v6500;

    // 0x1808f0951: or rdx, r12
    rdx = v6507;

    // 0x1808f0954: imul rdx, rsi
    rdx = v6490;

    // 0x1808f0958: add rdx, r13
    rdx = v6516;

    // 0x1808f096c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4934;

    // 0x1808f0973: imul rdx, rsi
    rdx = t78;

    // 0x1808f097b: mov rbx, r12
    rbx = v5818;

    // 0x1808f097e: add rdx, rsi
    rdx = v6541;

    // 0x1808f0988: mov r12, rdi
    r12 = v6464;

    // 0x1808f0995: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4947;

    // 0x1808f099c: imul rsi, rdx
    rsi = t79;

    // 0x1808f09a0: sub rdx, r14
    rdx = t80;

    // 0x1808f09a3: mov rax, qword ptr [rbp - 0x38]
    rax = v5305;

    // 0x1808f09a7: imul rax, rdx
    rax = v6582;

    // 0x1808f09ab: sub r15, rax
    r15 = t81;

    // 0x1808f09ae: add rsi, r15
    rsi = t82;

    // 0x1808f09b1: mov r13, qword ptr [rbp - 0x60]
    r13 = v3829;

    // 0x1808f09b9: add rax, rsi
    rax = v6592;

    // 0x1808f09bc: add r14, rax
    r14 = t83;

    // 0x1808f09bf: sub rdx, rax
    rdx = t84;

    // 0x1808f09c2: add r15, qword ptr [rbp - 0x28]
    r15 = t85;

    // 0x1808f09c6: sub r15, rsi
    r15 = v6642;

    // 0x1808f09c9: mov rsi, rdx
    rsi = v6634;

    // 0x1808f09cc: mov r9, qword ptr [rbp - 0x20]
    r9 = v6128;

    // 0x1808f09d4: add r14, rsi
    r14 = v6626;

    // 0x1808f09d7: sub r15, rsi
    r15 = v6650;

    // 0x1808f09da: sub rdx, rsi
    rdx = v6634;

    // 0x1808f09e1: add r14, r15
    r14 = v6666;

    // 0x1808f09e4: sub rdx, r15
    rdx = v6682;

    // 0x1808f09eb: add rdx, r14
    rdx = v6694;

    // 0x1808f09ff: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4581;

    // 0x1808f0a0e: add rax, rdx
    rax = v6735;

    // 0x1808f0a11: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4973;

    // 0x1808f0a29: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4960;

    // 0x1808f0a5a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4654;

    // 0x1808f0a63: or rdx, rcx
    rdx = v6500;

    // 0x1808f0a6a: imul rdx, rsi
    rdx = v6777;

    // 0x1808f0a99: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4828;

    // 0x1808f0aa3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3858;

    // 0x1808f0abe: mov rax, qword ptr [rbp - 0x40]
    rax = v5035;

    // 0x1808f0ac5: sub rax, rcx
    rax = v6929;

    // 0x1808f0ac8: mov rdi, rax
    rdi = v6937;

    // 0x1808f0adb: add rdx, rcx
    rdx = v6957;

    // 0x1808f0aef: add rcx, rax
    rcx = v6975;

    // 0x1808f0b10: mov r11, qword ptr [rbp - 0x110]
    r11 = v4856;

    // 0x1808f0b17: mov rdx, rsi
    rdx = v6893;

    // 0x1808f0b2a: add rcx, rax
    rcx = v7034;

    // 0x1808f0b3f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3447;

    // 0x1808f0b5f: add rcx, rdx
    rcx = v7075;

    // 0x1808f0b62: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7077;

    // 0x1808f0b7b: sub rdx, rsi
    rdx = v7089;

    // 0x1808f0b8f: sub rdx, rdi
    rdx = v7111;

    // 0x1808f0ba3: sub rdx, r8
    rdx = v7133;

    // 0x1808f0bb7: add rax, r11
    rax = v7020;

    // 0x1808f0bbd: add rax, rsi
    rax = v7185;

    // 0x1808f0bc0: add rax, rdi
    rax = v7193;

    // 0x1808f0bc3: add rax, r8
    rax = v7201;

    // 0x1808f0bc6: add rax, r9
    rax = v7209;

    // 0x1808f0be1: pop rbp
    rbp = v2057;

    // 0x18039132e: mov rsp, r12
    rsp = v6572;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5236;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5832;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6227;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6456;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6520;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6553;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6714;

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
    rax = v6745;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7285;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7283;

    // 0x180185aad: mov rdx, rcx
    rdx = v7283;

    // 0x180185ab0: imul rdx, rax
    rdx = t86;

    // 0x180185ab4: mov r15, rdx
    r15 = v7435;

    // 0x180185ab7: shr r15, 0x20
    r15 = t87;

    // 0x180185abb: mov rcx, rdx
    rcx = v7435;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t88;

    // 0x180185ac2: shr r15, cl
    r15 = t89;

    // 0x180185ac5: xor r15, rdx
    r15 = t90;

    // 0x180185ac8: imul r15, rax
    r15 = t91;

    // 0x180185acc: xor r15, rbx
    r15 = t92;

    // 0x180185ad9: imul rax, r15
    rax = t93;

    // 0x180185ae4: neg rax
    rax = t94;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t95;

    // 0x180185b00: neg rax
    rax = t96;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t97;

    // 0x180185b1c: neg rax
    rax = t98;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t99;

    // 0x180185b38: neg rax
    rax = t100;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t101;

    // 0x180185b57: xor r8, rbx
    r8 = t102;

    // 0x180185b5a: xor r8, rax
    r8 = t103;

    // 0x180185b67: imul rax, r15
    rax = t104;

    // 0x180185b72: sub r9, rax
    r9 = t105;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t106;
    *(uint8_t*)0x7fff001fee4e = t107;
    *(uint8_t*)0x7fff001fee4d = t108;
    *(uint8_t*)0x7fff001fee4c = t109;
    *(uint8_t*)0x7fff001fee4b = t110;
    *(uint8_t*)0x7fff001fee4a = t111;
    *(uint8_t*)0x7fff001fee49 = t112;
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
    *(uint8_t*)0x7fff001fee7f = t113;
    *(uint8_t*)0x7fff001fee7e = t114;
    *(uint8_t*)0x7fff001fee7d = t115;
    *(uint8_t*)0x7fff001fee7c = t116;
    *(uint8_t*)0x7fff001fee7b = t117;
    *(uint8_t*)0x7fff001fee7a = t118;
    *(uint8_t*)0x7fff001fee79 = t119;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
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
    *(uint8_t*)0x7fff001feebf = t127;
    *(uint8_t*)0x7fff001feebe = t128;
    *(uint8_t*)0x7fff001feebd = t129;
    *(uint8_t*)0x7fff001feebc = t130;
    *(uint8_t*)0x7fff001feebb = t131;
    *(uint8_t*)0x7fff001feeba = t132;
    *(uint8_t*)0x7fff001feeb9 = t133;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t134;
    *(uint8_t*)0x7fff001feec6 = t135;
    *(uint8_t*)0x7fff001feec5 = t136;
    *(uint8_t*)0x7fff001feec4 = t137;
    *(uint8_t*)0x7fff001feec3 = t138;
    *(uint8_t*)0x7fff001feec2 = t139;
    *(uint8_t*)0x7fff001feec1 = t140;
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
    *(uint8_t*)0x7fff001feee7 = t141;
    *(uint8_t*)0x7fff001feee6 = t142;
    *(uint8_t*)0x7fff001feee5 = t143;
    *(uint8_t*)0x7fff001feee4 = t144;
    *(uint8_t*)0x7fff001feee3 = t145;
    *(uint8_t*)0x7fff001feee2 = t146;
    *(uint8_t*)0x7fff001feee1 = t147;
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
    *(uint8_t*)0x7fff001feeff = t148;
    *(uint8_t*)0x7fff001feefe = t149;
    *(uint8_t*)0x7fff001feefd = t150;
    *(uint8_t*)0x7fff001feefc = t151;
    *(uint8_t*)0x7fff001feefb = t152;
    *(uint8_t*)0x7fff001feefa = t153;
    *(uint8_t*)0x7fff001feef9 = t154;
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
    *(uint8_t*)0x7fff001fef0f = t155;
    *(uint8_t*)0x7fff001fef0e = t156;
    *(uint8_t*)0x7fff001fef0d = t157;
    *(uint8_t*)0x7fff001fef0c = t158;
    *(uint8_t*)0x7fff001fef0b = t159;
    *(uint8_t*)0x7fff001fef0a = t160;
    *(uint8_t*)0x7fff001fef09 = t161;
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
    *(uint8_t*)0x7fff001fef37 = t162;
    *(uint8_t*)0x7fff001fef36 = t163;
    *(uint8_t*)0x7fff001fef35 = t164;
    *(uint8_t*)0x7fff001fef34 = t165;
    *(uint8_t*)0x7fff001fef33 = t166;
    *(uint8_t*)0x7fff001fef32 = t167;
    *(uint8_t*)0x7fff001fef31 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef7f = t176;
    *(uint8_t*)0x7fff001fef7e = t177;
    *(uint8_t*)0x7fff001fef7d = t178;
    *(uint8_t*)0x7fff001fef7c = t179;
    *(uint8_t*)0x7fff001fef7b = t180;
    *(uint8_t*)0x7fff001fef7a = t181;
    *(uint8_t*)0x7fff001fef79 = t182;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t183;
    *(uint8_t*)0x7fff001fefbe = t184;
    *(uint8_t*)0x7fff001fefbd = t185;
    *(uint8_t*)0x7fff001fefbc = t186;
    *(uint8_t*)0x7fff001fefbb = t187;
    *(uint8_t*)0x7fff001fefba = t188;
    *(uint8_t*)0x7fff001fefb9 = t189;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803db699: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810397e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810397f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808efda1: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808efdb4: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1808efdcd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88af4c33a3f0b2a5;

    // 0x1808efdd0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1808efde0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa5c9a887babc4416;

    // 0x1808efde6: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1808efdf5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa85ef2ab70383ee;

    // 0x1808efe08: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x88af4c33a3f0b2a6;

    // 0x1808efe3d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x1808efe44: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2883;

    // 0x1808efe58: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x32;
    *(uint8_t*)0x7fff001fed06 = 0x4;
    *(uint8_t*)0x7fff001fed05 = 0x91;
    *(uint8_t*)0x7fff001fed04 = 0xb8;
    *(uint8_t*)0x7fff001fed03 = 0x73;
    *(uint8_t*)0x7fff001fed02 = 0xb5;
    *(uint8_t*)0x7fff001fed01 = 0xcd;
    *(uint64_t*)0x7fff001fed00 = v2954;

    // 0x1808efe6e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0x2e;
    *(uint8_t*)0x7fff001fed8b = 0x21;
    *(uint8_t*)0x7fff001fed8a = 0xe6;
    *(uint8_t*)0x7fff001fed89 = 0xad;
    *(uint64_t*)0x7fff001fed88 = v2981;

    // 0x1808efe79: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v3000;

    // 0x1808efeb5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1808efeeb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3112;

    // 0x1808effae: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3344;

    // 0x1808efff3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x289b2a963de49f7f;

    // 0x1808f0003: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3447;

    // 0x1808f00bd: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3660;

    // 0x1808f0116: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc8c393083ee51294;

    // 0x1808f014b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3829;

    // 0x1808f0159: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xb0;
    *(uint8_t*)0x7fff001fed16 = 0xc6;
    *(uint8_t*)0x7fff001fed15 = 0xe5;
    *(uint8_t*)0x7fff001fed14 = 0xd8;
    *(uint8_t*)0x7fff001fed13 = 0xeb;
    *(uint8_t*)0x7fff001fed12 = 0xda;
    *(uint8_t*)0x7fff001fed11 = 0x6a;
    *(uint64_t*)0x7fff001fed10 = v3858;

    // 0x1808f0227: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x55;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0x26;
    *(uint8_t*)0x7fff001feda4 = 0xb9;
    *(uint8_t*)0x7fff001feda3 = 0xb;
    *(uint8_t*)0x7fff001feda2 = 0xde;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1808f023a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4127;

    // 0x1808f0262: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v4038;

    // 0x1808f0299: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe650bf9053ff2424;

    // 0x1808f02ac: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4257;

    // 0x1808f02df: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x1a;
    *(uint8_t*)0x7fff001fed1e = 0x12;
    *(uint8_t*)0x7fff001fed1d = 0x2e;
    *(uint8_t*)0x7fff001fed1c = 0x65;
    *(uint8_t*)0x7fff001fed1b = 0xe;
    *(uint8_t*)0x7fff001fed1a = 0x50;
    *(uint8_t*)0x7fff001fed19 = 0xa6;
    *(uint64_t*)0x7fff001fed18 = v4328;

    // 0x1808f02e9: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3916;

    // 0x1808f02f0: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4150;

    // 0x1808f038a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4537;

    // 0x1808f039f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6e649bb72a43a264;

    // 0x1808f03a5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808f03e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd94c7535caa14333;

    // 0x1808f03f0: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4654;

    // 0x1808f0404: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4581;

    // 0x1808f0442: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x604c008903fd5940;

    // 0x1808f045c: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1808f048c: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0xc4;
    *(uint8_t*)0x7fff001fed3e = 0xfa;
    *(uint8_t*)0x7fff001fed3d = 0x9d;
    *(uint8_t*)0x7fff001fed3c = 0xc8;
    *(uint8_t*)0x7fff001fed3b = 0x39;
    *(uint8_t*)0x7fff001fed3a = 0x40;
    *(uint8_t*)0x7fff001fed39 = 0xfe;
    *(uint64_t*)0x7fff001fed38 = v4828;

    // 0x1808f049b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t190;
    *(uint8_t*)0x7fff001fedee = t191;
    *(uint8_t*)0x7fff001feded = t192;
    *(uint8_t*)0x7fff001fedec = t193;
    *(uint8_t*)0x7fff001fedeb = t194;
    *(uint8_t*)0x7fff001fedea = t195;
    *(uint8_t*)0x7fff001fede9 = t196;
    *(uint64_t*)0x7fff001fede8 = v4843;

    // 0x1808f04a3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4856;

    // 0x1808f04ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t197;
    *(uint8_t*)0x7fff001fed7e = t198;
    *(uint8_t*)0x7fff001fed7d = t199;
    *(uint8_t*)0x7fff001fed7c = t200;
    *(uint8_t*)0x7fff001fed7b = t201;
    *(uint8_t*)0x7fff001fed7a = t202;
    *(uint8_t*)0x7fff001fed79 = t203;
    *(uint64_t*)0x7fff001fed78 = v4869;

    // 0x1808f04bc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t204;
    *(uint8_t*)0x7fff001fed76 = t205;
    *(uint8_t*)0x7fff001fed75 = t206;
    *(uint8_t*)0x7fff001fed74 = t207;
    *(uint8_t*)0x7fff001fed73 = t208;
    *(uint8_t*)0x7fff001fed72 = t209;
    *(uint8_t*)0x7fff001fed71 = t210;
    *(uint64_t*)0x7fff001fed70 = v4882;

    // 0x1808f04ca: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t211;
    *(uint8_t*)0x7fff001fed6e = t212;
    *(uint8_t*)0x7fff001fed6d = t213;
    *(uint8_t*)0x7fff001fed6c = t214;
    *(uint8_t*)0x7fff001fed6b = t215;
    *(uint8_t*)0x7fff001fed6a = t216;
    *(uint8_t*)0x7fff001fed69 = t217;
    *(uint64_t*)0x7fff001fed68 = v4895;

    // 0x1808f04d8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t218;
    *(uint8_t*)0x7fff001fedbe = t219;
    *(uint8_t*)0x7fff001fedbd = t220;
    *(uint8_t*)0x7fff001fedbc = t221;
    *(uint8_t*)0x7fff001fedbb = t222;
    *(uint8_t*)0x7fff001fedba = t223;
    *(uint8_t*)0x7fff001fedb9 = t224;
    *(uint64_t*)0x7fff001fedb8 = v4908;

    // 0x1808f04e3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t225;
    *(uint8_t*)0x7fff001fed66 = t226;
    *(uint8_t*)0x7fff001fed65 = t227;
    *(uint8_t*)0x7fff001fed64 = t228;
    *(uint8_t*)0x7fff001fed63 = t229;
    *(uint8_t*)0x7fff001fed62 = t230;
    *(uint8_t*)0x7fff001fed61 = t231;
    *(uint64_t*)0x7fff001fed60 = v4921;

    // 0x1808f04f1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t232;
    *(uint8_t*)0x7fff001fed5e = t233;
    *(uint8_t*)0x7fff001fed5d = t234;
    *(uint8_t*)0x7fff001fed5c = t235;
    *(uint8_t*)0x7fff001fed5b = t236;
    *(uint8_t*)0x7fff001fed5a = t237;
    *(uint8_t*)0x7fff001fed59 = t238;
    *(uint64_t*)0x7fff001fed58 = v4934;

    // 0x1808f04ff: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t239;
    *(uint8_t*)0x7fff001fed56 = t240;
    *(uint8_t*)0x7fff001fed55 = t241;
    *(uint8_t*)0x7fff001fed54 = t242;
    *(uint8_t*)0x7fff001fed53 = t243;
    *(uint8_t*)0x7fff001fed52 = t244;
    *(uint8_t*)0x7fff001fed51 = t245;
    *(uint64_t*)0x7fff001fed50 = v4947;

    // 0x1808f050d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4960;

    // 0x1808f051b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4973;

    // 0x1808f052d: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffff87da312e21e6ad5e;

    // 0x1808f0539: mov qword ptr [r12 + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x77;
    *(uint8_t*)0x7fff001fecf6 = 0xd9;
    *(uint8_t*)0x7fff001fecf5 = 0xf0;
    *(uint8_t*)0x7fff001fecf4 = 0xf2;
    *(uint8_t*)0x7fff001fecf3 = 0x1e;
    *(uint8_t*)0x7fff001fecf2 = 0x5a;
    *(uint8_t*)0x7fff001fecf1 = 0xd1;
    *(uint64_t*)0x7fff001fecf0 = v5009;

    // 0x1808f0547: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xe1;
    *(uint8_t*)0x7fff001fedf6 = 0xe4;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0xf6;
    *(uint8_t*)0x7fff001fedf3 = 0x87;
    *(uint8_t*)0x7fff001fedf2 = 0x3f;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v5035;

    // 0x1808f0587: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5125;

    // 0x1808f0591: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x50;
    *(uint8_t*)0x7fff001fee1e = 0xb8;
    *(uint8_t*)0x7fff001fee1d = 0x65;
    *(uint8_t*)0x7fff001fee1c = 0xb7;
    *(uint8_t*)0x7fff001fee1b = 0x59;
    *(uint8_t*)0x7fff001fee1a = 0x60;
    *(uint8_t*)0x7fff001fee19 = 0x53;
    *(uint64_t*)0x7fff001fee18 = v5147;

    // 0x1808f05b3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x88;
    *(uint8_t*)0x7fff001fee06 = 0x2f;
    *(uint8_t*)0x7fff001fee05 = 0xf;
    *(uint8_t*)0x7fff001fee04 = 0xe;
    *(uint8_t*)0x7fff001fee03 = 0x1d;
    *(uint8_t*)0x7fff001fee02 = 0xd5;
    *(uint8_t*)0x7fff001fee01 = 0x31;
    *(uint64_t*)0x7fff001fee00 = v5177;

    // 0x1808f05ff: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x48;

    // 0x1808f0614: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5305;

    // 0x1808f062e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t246;
    *(uint8_t*)0x7fff001fedee = t247;
    *(uint8_t*)0x7fff001feded = t248;
    *(uint8_t*)0x7fff001fedec = t249;
    *(uint8_t*)0x7fff001fedeb = t250;
    *(uint8_t*)0x7fff001fedea = t251;
    *(uint8_t*)0x7fff001fede9 = t252;
    *(uint64_t*)0x7fff001fede8 = v5348;

    // 0x1808f063a: mov eax, edx
    *(bytes<0>*)<sym> = t253;

    // 0x1808f063c: and eax, 0x37c7337
    *(bytes<0>*)<sym> = t254;

    // 0x1808f0641: add eax, eax
    *(bytes<0>*)<sym> = t255;

    // 0x1808f0648: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t256;

    // 0x1808f0650: and esi, ebx
    *(bytes<0>*)<sym> = t257;

    // 0x1808f0652: neg eax
    *(bytes<0>*)<sym> = t258;

    // 0x1808f0654: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t259;

    // 0x1808f0658: add r10d, 0x237c7337
    *(bytes<0>*)<sym> = t260;

    // 0x1808f065f: and r10d, ebx
    *(bytes<0>*)<sym> = t261;

    // 0x1808f0673: and r9d, 0x3a4bf313
    *(bytes<0>*)<sym> = t262;

    // 0x1808f067c: cmp esi, ecx
    *(bytes<0>*)<sym> = t263;

    // 0x1808f0683: cmp r10d, esi
    *(bytes<0>*)<sym> = t264;

    // 0x1808f0689: add r11d, eax
    *(bytes<0>*)<sym> = t265;

    // 0x1808f0692: lea ecx, [r11 + r15]
    *(bytes<0>*)<sym> = t266;

    // 0x1808f0698: and esi, ebx
    *(bytes<0>*)<sym> = t267;

    // 0x1808f069a: sub ecx, r9d
    *(bytes<0>*)<sym> = t268;

    // 0x1808f069d: sub ecx, edx
    *(bytes<0>*)<sym> = t269;

    // 0x1808f069f: and ebx, ecx
    *(bytes<0>*)<sym> = t270;

    // 0x1808f06b6: cmp esi, r15d
    *(bytes<0>*)<sym> = t271;

    // 0x1808f06bd: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t272;

    // 0x1808f06ce: add r9d, edx
    *(bytes<0>*)<sym> = t273;

    // 0x1808f06d1: neg r9d
    *(bytes<0>*)<sym> = t274;

    // 0x1808f06d4: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t275;

    // 0x1808f06e2: cmp ebx, esi
    *(bytes<0>*)<sym> = t276;

    // 0x1808f06ec: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x50;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0xb7;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v5661;

    // 0x1808f06f0: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v5236;

    // 0x1808f070f: movzx eax, al
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t285;

    // 0x1808f0719: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t286;
    *(uint8_t*)0x7fff001fee0e = t287;
    *(uint8_t*)0x7fff001fee0d = t288;
    *(uint8_t*)0x7fff001fee0c = t289;
    *(uint8_t*)0x7fff001fee0b = t290;
    *(uint8_t*)0x7fff001fee0a = t291;
    *(uint8_t*)0x7fff001fee09 = t292;
    *(uint64_t*)0x7fff001fee08 = v5748;

    // 0x1808f0795: and esi, 0x929685
    *(bytes<0>*)<sym> = t293;

    // 0x1808f07a5: cmp rdx, rdi
    *(bytes<0>*)<sym> = t294;

    // 0x1808f07a8: adc r14d, 0
    *(bytes<0>*)<sym> = t295;

    // 0x1808f07af: cmp rdx, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x1808f07b2: sbb r14d, esi
    *(bytes<0>*)<sym> = t297;

    // 0x1808f07b5: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t298;
    *(uint8_t*)0x7fff001fee7e = t299;
    *(uint8_t*)0x7fff001fee7d = t300;
    *(uint8_t*)0x7fff001fee7c = t301;
    *(uint8_t*)0x7fff001fee7b = t302;
    *(uint8_t*)0x7fff001fee7a = t303;
    *(uint8_t*)0x7fff001fee79 = t304;
    *(uint64_t*)0x7fff001fee78 = v5832;

    // 0x1808f07b9: add r14d, 0xffc94b42
    *(bytes<0>*)<sym> = t305;

    // 0x1808f0842: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6128;

    // 0x1808f087b: mov qword ptr [rsi + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v6227;

    // 0x1808f092f: mov qword ptr [rsi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6456;

    // 0x1808f095b: mov qword ptr [rdi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t313;
    *(uint8_t*)0x7fff001fef0e = t314;
    *(uint8_t*)0x7fff001fef0d = t315;
    *(uint8_t*)0x7fff001fef0c = t316;
    *(uint8_t*)0x7fff001fef0b = t317;
    *(uint8_t*)0x7fff001fef0a = t318;
    *(uint8_t*)0x7fff001fef09 = t319;
    *(uint64_t*)0x7fff001fef08 = v6520;

    // 0x1808f0981: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t320;
    *(uint8_t*)0x7fff001fef36 = t321;
    *(uint8_t*)0x7fff001fef35 = t322;
    *(uint8_t*)0x7fff001fef34 = t323;
    *(uint8_t*)0x7fff001fef33 = t324;
    *(uint8_t*)0x7fff001fef32 = t325;
    *(uint8_t*)0x7fff001fef31 = t326;
    *(uint64_t*)0x7fff001fef30 = v6553;

    // 0x1808f09ee: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
    *(uint64_t*)0x7fff001fef60 = v6714;

    // 0x1808f0a43: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6745;

    // 0x1808f0a7c: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6846;

    // 0x1808f0a84: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v6854;

    // 0x1808f0af2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6987;

    // 0x1808f0b2d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7042;

    // 0x180391331: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x180391336;

    // 0x18039133e: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x180391343;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t334;
    *(uint8_t*)0x7fff001feff6 = t335;
    *(uint8_t*)0x7fff001feff5 = t336;
    *(uint8_t*)0x7fff001feff4 = t337;
    *(uint8_t*)0x7fff001feff3 = t338;
    *(uint8_t*)0x7fff001feff2 = t339;
    *(uint8_t*)0x7fff001feff1 = t340;
    *(uint64_t*)0x7fff001feff0 = v7291;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t341;
    *(uint8_t*)0x7fff001fefee = t342;
    *(uint8_t*)0x7fff001fefed = t343;
    *(uint8_t*)0x7fff001fefec = t344;
    *(uint8_t*)0x7fff001fefeb = t345;
    *(uint8_t*)0x7fff001fefea = t346;
    *(uint8_t*)0x7fff001fefe9 = t347;
    *(uint64_t*)0x7fff001fefe8 = v7295;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7305;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t348;
    *(uint8_t*)0x7fff001fefde = t349;
    *(uint8_t*)0x7fff001fefdd = t350;
    *(uint8_t*)0x7fff001fefdc = t351;
    *(uint8_t*)0x7fff001fefdb = t352;
    *(uint8_t*)0x7fff001fefda = t353;
    *(uint8_t*)0x7fff001fefd9 = t354;
    *(uint64_t*)0x7fff001fefd8 = v7311;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t355;
    *(uint8_t*)0x7fff001fefd6 = t356;
    *(uint8_t*)0x7fff001fefd5 = t357;
    *(uint8_t*)0x7fff001fefd4 = t358;
    *(uint8_t*)0x7fff001fefd3 = t359;
    *(uint8_t*)0x7fff001fefd2 = t360;
    *(uint8_t*)0x7fff001fefd1 = t361;
    *(uint64_t*)0x7fff001fefd0 = v7269;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t362;
    *(uint8_t*)0x7fff001fefce = t363;
    *(uint8_t*)0x7fff001fefcd = t364;
    *(uint8_t*)0x7fff001fefcc = t365;
    *(uint8_t*)0x7fff001fefcb = t366;
    *(uint8_t*)0x7fff001fefca = t367;
    *(uint8_t*)0x7fff001fefc9 = t368;
    *(uint64_t*)0x7fff001fefc8 = v7303;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x89860cd1456600af: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t369;
    *(uint8_t*)0x3e967c5e6f17c22b = t369;

    // 0x89860cd1456600b1: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t370;
    *(uint8_t*)0x3e967c5e6f17c22b = t370;

    // 0x89860cd1456600b3: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t371;
    *(uint8_t*)0x3e967c5e6f17c22b = t371;

    // 0x89860cd1456600b5: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t372;
    *(uint8_t*)0x3e967c5e6f17c22b = t372;

    // 0x89860cd1456600b7: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t373;
    *(uint8_t*)0x3e967c5e6f17c22b = t373;

    // 0x89860cd1456600b9: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t374;
    *(uint8_t*)0x3e967c5e6f17c22b = t374;

    // 0x89860cd1456600bb: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t375;
    *(uint8_t*)0x3e967c5e6f17c22b = t375;

    // 0x89860cd1456600bd: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t376;
    *(uint8_t*)0x3e967c5e6f17c22b = t376;

    // 0x89860cd1456600bf: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t377;
    *(uint8_t*)0x3e967c5e6f17c22b = t377;

    // 0x89860cd1456600c1: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t378;
    *(uint8_t*)0x3e967c5e6f17c22b = t378;

    // 0x89860cd1456600c3: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t379;
    *(uint8_t*)0x3e967c5e6f17c22b = t379;

    // 0x89860cd1456600c5: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t380;
    *(uint8_t*)0x3e967c5e6f17c22b = t380;

    // 0x89860cd1456600c7: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t381;
    *(uint8_t*)0x3e967c5e6f17c22b = t381;

    // 0x89860cd1456600c9: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t382;
    *(uint8_t*)0x3e967c5e6f17c22b = t382;

    // 0x89860cd1456600cb: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t383;
    *(uint8_t*)0x3e967c5e6f17c22b = t383;

    // 0x89860cd1456600cd: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t384;
    *(uint8_t*)0x3e967c5e6f17c22b = t384;

    // 0x89860cd1456600cf: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t385;
    *(uint8_t*)0x3e967c5e6f17c22b = t385;

    // 0x89860cd1456600d1: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t386;
    *(uint8_t*)0x3e967c5e6f17c22b = t386;

    // 0x89860cd1456600d3: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t387;
    *(uint8_t*)0x3e967c5e6f17c22b = t387;

    // 0x89860cd1456600d5: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t388;
    *(uint8_t*)0x3e967c5e6f17c22b = t388;

    // 0x89860cd1456600d7: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t389;
    *(uint8_t*)0x3e967c5e6f17c22b = t389;

    // 0x89860cd1456600d9: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t390;
    *(uint8_t*)0x3e967c5e6f17c22b = t390;

    // 0x89860cd1456600db: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t391;
    *(uint8_t*)0x3e967c5e6f17c22b = t391;

    // 0x89860cd1456600dd: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t392;
    *(uint8_t*)0x3e967c5e6f17c22b = t392;

    // 0x89860cd1456600df: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t393;
    *(uint8_t*)0x3e967c5e6f17c22b = t393;

    // 0x89860cd1456600e1: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t394;
    *(uint8_t*)0x3e967c5e6f17c22b = t394;

    // 0x89860cd1456600e3: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t395;
    *(uint8_t*)0x3e967c5e6f17c22b = t395;

    // 0x89860cd1456600e5: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t396;
    *(uint8_t*)0x3e967c5e6f17c22b = t396;

    // 0x89860cd1456600e7: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t397;
    *(uint8_t*)0x3e967c5e6f17c22b = t397;

    // 0x89860cd1456600e9: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t398;
    *(uint8_t*)0x3e967c5e6f17c22b = t398;

    // 0x89860cd1456600eb: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t399;
    *(uint8_t*)0x3e967c5e6f17c22b = t399;

    // 0x89860cd1456600ed: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t400;
    *(uint8_t*)0x3e967c5e6f17c22b = t400;

    // 0x89860cd1456600ef: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t401;
    *(uint8_t*)0x3e967c5e6f17c22b = t401;

    // 0x89860cd1456600f1: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t402;
    *(uint8_t*)0x3e967c5e6f17c22b = t402;

    // 0x89860cd1456600f3: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t403;
    *(uint8_t*)0x3e967c5e6f17c22b = t403;

    // 0x89860cd1456600f5: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t404;
    *(uint8_t*)0x3e967c5e6f17c22b = t404;

    // 0x89860cd1456600f7: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t405;
    *(uint8_t*)0x3e967c5e6f17c22b = t405;

    // 0x89860cd1456600f9: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t406;
    *(uint8_t*)0x3e967c5e6f17c22b = t406;

    // 0x89860cd1456600fb: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t407;
    *(uint8_t*)0x3e967c5e6f17c22b = t407;

    // 0x89860cd1456600fd: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t408;
    *(uint8_t*)0x3e967c5e6f17c22b = t408;

    // 0x89860cd1456600ff: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t409;
    *(uint8_t*)0x3e967c5e6f17c22b = t409;

    // 0x89860cd145660101: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t410;
    *(uint8_t*)0x3e967c5e6f17c22b = t410;

    // 0x89860cd145660103: add byte ptr [rax], al
    *(uint8_t*)0x3e967c5e6f17c22b = t411;
    *(uint8_t*)0x3e967c5e6f17c22b = t411;
```
