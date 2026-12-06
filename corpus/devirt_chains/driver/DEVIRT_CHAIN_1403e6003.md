# Devirtualized pseudocode — chain driver_1403e6003

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6003` |
| seed | `0x9477d26eb109e55` |
| insns_emulated | `3698` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048b61` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 6118 |
| stmts after lifting | 2407 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 779 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048b63
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3063)
    t2 = zext<?>(v4200)
    t3 = (v5179 ^ v5175)
    t4 = (v5181 * v5175)
    t5 = (v5192 >> 0x3c)
    t6 = (v5201 >> 0x20)
    t7 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
    t8 = (v5219 ^ v5217)
    t9 = (v5221 * v5217)
   t10 = (v5232 >> 0x3c)
   t11 = (v5241 >> 0x20)
   t12 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t13 = (v5210 ^ v5188)
   t14 = (v5257 * v5175)
   t15 = (v5250 ^ v5228)
   t16 = (v5268 * v5217)
   t17 = (v5275 ^ v5264)
   t18 = (v5286 ^ v5279)
   t19 = (v5297 ^ v5295)
   t20 = (v5299 * v5295)
   t21 = (v5310 >> 0x3c)
   t22 = (v5319 >> 0x20)
   t23 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t24 = (v5328 ^ v5306)
   t25 = (v5335 * v5295)
   t26 = (v5342 ^ v5264)
   t27 = (v5353 ^ v5346)
   t28 = (v5364 ^ v5362)
   t29 = (v5366 * v5362)
   t30 = (v5377 >> 0x3c)
   t31 = (v5386 >> 0x20)
   t32 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t33 = (v5355 | v5288)
   t34 = (v5395 ^ v5373)
   t35 = (v5409 * v5362)
   t36 = (v5416 ^ v5264)
   t37 = (v5427 ^ v5420)
   t38 = (v5429 | v5402)
   t39 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
   t40 = (v5497 ^ v5495)
   t41 = (v5499 * v5495)
   t42 = (v5510 >> 0x3c)
   t43 = (v5519 >> 0x20)
   t44 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t45 = (v5528 ^ v5506)
   t46 = (v5535 * v5495)
   t47 = (v5542 ^ v5264)
   t48 = (v5582 + v5574)
   t49 = (v6060 ^ v6058)
   t50 = (v6062 * v6058)
   t51 = (v6073 >> 0x3c)
   t52 = (v6082 >> 0x20)
   t53 = (v6084 >> (zext<64>(extract<7:0>(v6075)) & 0x3f))
   t54 = (v6100 ^ v6098)
   t55 = (v6102 * v6098)
   t56 = (v6113 >> 0x3c)
   t57 = (v6122 >> 0x20)
   t58 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
   t59 = (v6091 ^ v6069)
   t60 = (v6138 * v6058)
   t61 = (v6131 ^ v6109)
   t62 = (v6149 * v6098)
   t63 = (v6156 ^ v6145)
   t64 = (v6167 ^ v6160)
   t65 = (v6178 ^ v6176)
   t66 = (v6180 * v6176)
   t67 = (v6191 >> 0x3c)
   t68 = (v6200 >> 0x20)
   t69 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
   t70 = (v6209 ^ v6187)
   t71 = (v6216 * v6176)
   t72 = (v6223 ^ v6145)
   t73 = (v6234 ^ v6227)
   t74 = (v6245 ^ v6243)
   t75 = (v6247 * v6243)
   t76 = (v6258 >> 0x3c)
   t77 = (v6267 >> 0x20)
   t78 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t79 = (v6236 | v6169)
   t80 = (v6276 ^ v6254)
   t81 = (v6290 * v6243)
   t82 = (v6297 ^ v6145)
   t83 = (v6308 ^ v6301)
   t84 = (v6310 | v6283)
   t85 = concat(0x0, ((v6374 == 1) ? 0x1 : 0x0))
   t86 = (v6391 ^ v6389)
   t87 = (v6393 * v6389)
   t88 = (v6404 >> 0x3c)
   t89 = (v6413 >> 0x20)
   t90 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
   t91 = (v6422 ^ v6400)
   t92 = (v6429 * v6389)
   t93 = (v6436 ^ v6145)
   t94 = (v6479 + v6471)
   t95 = (v6831 - v6812)
   t96 = (v6833 + v6841)
   t97 = zext<?>(v6919)
   t98 = zext<?>(v6922)
   t99 = zext<?>(v6930)
  t100 = zext<?>(v6941)
  t101 = zext<?>(v6946)
  t102 = zext<?>(v6954)
  t103 = zext<?>(v6963)
  t104 = zext<?>(v6972)
  t105 = zext<?>(v6981)
  t106 = (v6989 >> 0x1d)
  t107 = (v6998 >> 0x1c)
  t108 = zext<?>(v7009)
  t109 = concat(0x0, ((v7026 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7051)
  t112 = zext<?>(v7062)
  t113 = zext<?>(v7067)
  t114 = zext<?>(v7076)
  t115 = (v7077 << 0x1d)
  t116 = (v6982 | v7087)
  t117 = zext<?>(v7101)
  t118 = zext<?>(v7109)
  t119 = (v7117 >> 0x3a)
  t120 = (v7000 >> 0x39)
  t121 = concat(extract<63:8>(v7126), (extract<7:0>(v7126) & 0x13))
  t122 = concat(extract<63:8>(v7052), ((v7145 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x1e9fcf, ((v7160 == 1) ? 0x1 : 0x0))
  t125 = concat(0x1e9fcf, (((v7160 == 1) ? 0x1 : 0x0) | (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0))))
  t126 = concat(0x0, (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7185)
  t128 = zext<?>(v7194)
  t129 = concat(extract<63:8>(v7195), ((v7208 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, (((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7126) & 0x13)))
  t133 = concat(0x1e9fcf, ((((v7160 == 1) ? 0x1 : 0x0) | (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7119)))
  t134 = concat(0x1e9fcf, (((((v7160 == 1) ? 0x1 : 0x0) | (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7119)) - ((((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7126) & 0x13))))
  t135 = concat(0x1e9fcf, ((((((v7160 == 1) ? 0x1 : 0x0) | (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7119)) - ((((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7126) & 0x13))) + 0x9))
  t136 = zext<?>(v7259)
  t137 = (v7260 << 0x3a)
  t138 = (v7094 & v7269)
  t139 = (v7271 - v7278)
  t140 = (v7288 + v7262)
  t141 = (v7312 + v7320)
  t142 = (v7559 - v7552)
  t143 = (v7561 + v7569)
  t144 = (v8396 + v5546)
  t145 = (v8762 * v8760)
  t146 = (v8768 >> 0x20)
  t147 = (v8777 >> 0x3c)
  t148 = (v8770 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t149 = (v8786 ^ v8764)
  t150 = (v8793 * v8760)
  t151 = (v8800 ^ v8754)
  t152 = (v8811 * v8804)
  t153 = (v8817 ^ v8813)
  t154 = (v8819 * v8752)
  t155 = (v8830 * v8804)
  t156 = -(v8832)
  t157 = (v8848 * v8804)
  t158 = -(v8850)
  t159 = (v8866 * v8804)
  t160 = (v8872 ^ v8754)
  t161 = (v8874 ^ v8868)
  t162 = (v8756 * v8804)
  t163 = (v8908 - v8904)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2918)
  t249 = extract<55:48>(v2918)
  t250 = extract<47:40>(v2918)
  t251 = extract<39:32>(v2918)
  t252 = extract<31:24>(v2918)
  t253 = extract<23:16>(v2918)
  t254 = extract<15:8>(v2918)
  t255 = extract<63:56>(v2966)
  t256 = extract<55:48>(v2966)
  t257 = extract<47:40>(v2966)
  t258 = extract<39:32>(v2966)
  t259 = extract<31:24>(v2966)
  t260 = extract<23:16>(v2966)
  t261 = extract<15:8>(v2966)
  t262 = extract<63:56>(v2995)
  t263 = extract<55:48>(v2995)
  t264 = extract<47:40>(v2995)
  t265 = extract<39:32>(v2995)
  t266 = extract<31:24>(v2995)
  t267 = extract<23:16>(v2995)
  t268 = extract<15:8>(v2995)
  t269 = extract<63:56>(v3022)
  t270 = extract<55:48>(v3022)
  t271 = extract<47:40>(v3022)
  t272 = extract<39:32>(v3022)
  t273 = extract<31:24>(v3022)
  t274 = extract<23:16>(v3022)
  t275 = extract<15:8>(v3022)
  t276 = extract<63:56>(v3050)
  t277 = extract<55:48>(v3050)
  t278 = extract<47:40>(v3050)
  t279 = extract<39:32>(v3050)
  t280 = extract<31:24>(v3050)
  t281 = extract<23:16>(v3050)
  t282 = extract<15:8>(v3050)
  t283 = extract<31:0>(v2059)
  t284 = extract<63:56>(v3048)
  t285 = extract<55:48>(v3048)
  t286 = extract<47:40>(v3048)
  t287 = extract<39:32>(v3048)
  t288 = extract<31:24>(v3048)
  t289 = extract<23:16>(v3048)
  t290 = extract<15:8>(v3048)
  t291 = extract<63:56>(v3430)
  t292 = extract<55:48>(v3430)
  t293 = extract<47:40>(v3430)
  t294 = extract<39:32>(v3430)
  t295 = extract<31:24>(v3430)
  t296 = extract<23:16>(v3430)
  t297 = extract<15:8>(v3430)
  t298 = -(v3063)
  t299 = extract<7:0>(v2059)
  t300 = extract<63:56>(v5546)
  t301 = extract<55:48>(v5546)
  t302 = extract<47:40>(v5546)
  t303 = extract<39:32>(v5546)
  t304 = extract<31:24>(v5546)
  t305 = extract<23:16>(v5546)
  t306 = extract<15:8>(v5546)
  t307 = extract<63:56>(v6896)
  t308 = extract<55:48>(v6896)
  t309 = extract<47:40>(v6896)
  t310 = extract<39:32>(v6896)
  t311 = extract<31:24>(v6896)
  t312 = extract<23:16>(v6896)
  t313 = extract<15:8>(v6896)
  t314 = extract<31:0>(v5177)
  t315 = (v6919 & 0x4550c04)
  t316 = (v6922 + v6922)
  t317 = extract<31:0>((v5177 + v6939))
  t318 = (v6941 & 0x1fffffff)
  t319 = -(v6930)
  t320 = (v6954 + extract<31:0>(v5177))
  t321 = (v6963 + 0x14550c04)
  t322 = (v6972 & 0x1fffffff)
  t323 = (extract<31:0>(v7002) & 0x1d3f9fe9)
  t324 = (v6946 - 0x14550c04)
  t325 = (v6981 - v6946)
  t326 = (extract<31:0>(v6991) + extract<31:0>(v7032))
  t327 = extract<31:0>((v7052 + v7060))
  t328 = (v7062 - v7009)
  t329 = (v7067 - extract<31:0>(v7049))
  t330 = (v7062 & 0x1fffffff)
  t331 = (v7076 & 0x1fffffff)
  t332 = (v7051 & 0x1fffffff)
  t333 = (v7101 - 0x1e9fcff4)
  t334 = (v7109 - v7101)
  t335 = (v7009 + extract<31:0>(v7049))
  t336 = -(v7185)
  t337 = (v7194 & 0x1fffffff)
  t338 = ((((((v7160 == 1) ? 0x1 : 0x0) | (((v7026 == 1) ? 0x1 : 0x0) & ((v7145 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7119)) - ((((((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0) & ((v7208 == 1) ? 0x1 : 0x0)) | (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7126) & 0x13))) + 0x9)
  t339 = zext<?>(v7258)
  t340 = extract<63:56>(v8404)
  t341 = extract<55:48>(v8404)
  t342 = extract<47:40>(v8404)
  t343 = extract<39:32>(v8404)
  t344 = extract<31:24>(v8404)
  t345 = extract<23:16>(v8404)
  t346 = extract<15:8>(v8404)
  t347 = extract<63:56>(v8589)
  t348 = extract<55:48>(v8589)
  t349 = extract<47:40>(v8589)
  t350 = extract<39:32>(v8589)
  t351 = extract<31:24>(v8589)
  t352 = extract<23:16>(v8589)
  t353 = extract<15:8>(v8589)
  t354 = extract<63:56>(v8565)
  t355 = extract<55:48>(v8565)
  t356 = extract<47:40>(v8565)
  t357 = extract<39:32>(v8565)
  t358 = extract<31:24>(v8565)
  t359 = extract<23:16>(v8565)
  t360 = extract<15:8>(v8565)
  t361 = extract<63:56>(v8587)
  t362 = extract<55:48>(v8587)
  t363 = extract<47:40>(v8587)
  t364 = extract<39:32>(v8587)
  t365 = extract<31:24>(v8587)
  t366 = extract<23:16>(v8587)
  t367 = extract<15:8>(v8587)
  t368 = extract<63:56>(v8573)
  t369 = extract<55:48>(v8573)
  t370 = extract<47:40>(v8573)
  t371 = extract<39:32>(v8573)
  t372 = extract<31:24>(v8573)
  t373 = extract<23:16>(v8573)
  t374 = extract<15:8>(v8573)
  t375 = extract<63:56>(v8605)
  t376 = extract<55:48>(v8605)
  t377 = extract<47:40>(v8605)
  t378 = extract<39:32>(v8605)
  t379 = extract<31:24>(v8605)
  t380 = extract<23:16>(v8605)
  t381 = extract<15:8>(v8605)
  t382 = extract<63:56>(v8595)
  t383 = extract<55:48>(v8595)
  t384 = extract<47:40>(v8595)
  t385 = extract<39:32>(v8595)
  t386 = extract<31:24>(v8595)
  t387 = extract<23:16>(v8595)
  t388 = extract<15:8>(v8595)
  t389 = extract<63:56>(v8603)
  t390 = extract<55:48>(v8603)
  t391 = extract<47:40>(v8603)
  t392 = extract<39:32>(v8603)
  t393 = extract<31:24>(v8603)
  t394 = extract<23:16>(v8603)
  t395 = extract<15:8>(v8603)
  t396 = extract<7:0>(v8910)
  t397 = (0x2 * extract<7:0>(v8910))
  t398 = (0x3 * extract<7:0>(v8910))
  t399 = (0x4 * extract<7:0>(v8910))
  t400 = (0x5 * extract<7:0>(v8910))
  t401 = (0x6 * extract<7:0>(v8910))
  t402 = (0x7 * extract<7:0>(v8910))
  t403 = (0x8 * extract<7:0>(v8910))
  t404 = (0x9 * extract<7:0>(v8910))
  t405 = (0xa * extract<7:0>(v8910))
  t406 = (0xb * extract<7:0>(v8910))
  t407 = (0xc * extract<7:0>(v8910))
  t408 = (0xd * extract<7:0>(v8910))
  t409 = (0xe * extract<7:0>(v8910))
  t410 = (0xf * extract<7:0>(v8910))
  t411 = (0x10 * extract<7:0>(v8910))
  t412 = (0x11 * extract<7:0>(v8910))
  t413 = (0x12 * extract<7:0>(v8910))
  t414 = (0x13 * extract<7:0>(v8910))
  t415 = (0x14 * extract<7:0>(v8910))
  t416 = (0x15 * extract<7:0>(v8910))
  t417 = (0x16 * extract<7:0>(v8910))
  t418 = (0x17 * extract<7:0>(v8910))
  t419 = (0x18 * extract<7:0>(v8910))
  t420 = (0x19 * extract<7:0>(v8910))
  t421 = (0x1a * extract<7:0>(v8910))
  t422 = (0x1b * extract<7:0>(v8910))
  t423 = (0x1c * extract<7:0>(v8910))
  t424 = (0x1d * extract<7:0>(v8910))
  t425 = (0x1e * extract<7:0>(v8910))
  t426 = (0x1f * extract<7:0>(v8910))
  t427 = (0x20 * extract<7:0>(v8910))
  t428 = (0x21 * extract<7:0>(v8910))
  t429 = (0x22 * extract<7:0>(v8910))
  t430 = (0x23 * extract<7:0>(v8910))
  t431 = (0x24 * extract<7:0>(v8910))
  t432 = (0x25 * extract<7:0>(v8910))
  t433 = (0x26 * extract<7:0>(v8910))
  t434 = (0x27 * extract<7:0>(v8910))
  t435 = (0x28 * extract<7:0>(v8910))
  t436 = (0x29 * extract<7:0>(v8910))
  t437 = (0x2a * extract<7:0>(v8910))
  t438 = (0x2b * extract<7:0>(v8910))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140051e81: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141daa753: mov rbp, rsp
    rbp = v2770;

    // 0x141daa75d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141daa768: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141daa770: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141daa797: mov rsi, rdx
    rsi = v2835;

    // 0x141daa7a1: mov rdx, r11
    rdx = v2839;

    // 0x141daa7c3: mov r9, rsi
    r9 = v2837;

    // 0x141daa7d9: mov rbx, rsi
    rbx = v2914;

    // 0x141daa7dc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141daa7f5: sub rdx, rcx
    rdx = v2940;

    // 0x141daa805: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141daa811: add rax, rcx
    rax = v2979;

    // 0x141daa814: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141daa827: add rax, rsi
    rax = v2987;

    // 0x141daa82a: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141daa832: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141daa841: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141daa84d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141daa855: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141daa86c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141daa896: mov rdx, r11
    rdx = v3099;

    // 0x141daa8bd: sub rdx, rsi
    rdx = v3140;

    // 0x141daa8d4: add rax, rsi
    rax = v3166;

    // 0x141daa8db: add rax, rdi
    rax = v3185;

    // 0x141daa8f9: mov rax, r11
    rax = v3099;

    // 0x141daa910: mov rsi, r9
    rsi = v2895;

    // 0x141daa92b: sub rax, rcx
    rax = v3284;

    // 0x141daa93e: add r15, rcx
    r15 = v3310;

    // 0x141daa941: mov rdi, rbx
    rdi = v2916;

    // 0x141daa94c: add r15, rdx
    r15 = v3318;

    // 0x141daa998: add r8, rax
    r8 = v3073;

    // 0x141daa9ba: add rbx, rax
    rbx = v3455;

    // 0x141daaa20: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x141daaa39: mov rax, r8
    rax = v3597;

    // 0x141daaa3c: xor rax, r10
    rax = v3599;

    // 0x141daaa43: mov rcx, rax
    rcx = v3610;

    // 0x141daaa4a: mov rdx, rax
    rdx = v3610;

    // 0x141daaa72: mov rdi, r8
    rdi = v3597;

    // 0x141daaa75: xor rdi, rax
    rdi = v3660;

    // 0x141daaa7c: mov rcx, rdi
    rcx = v3671;

    // 0x141daaa83: mov r10, rdi
    r10 = v3671;

    // 0x141daaaae: mov rsi, r8
    rsi = v3597;

    // 0x141daaab1: xor rsi, rdi
    rsi = v3727;

    // 0x141daaab8: mov rcx, rsi
    rcx = v3738;

    // 0x141daaabf: mov r10, rsi
    r10 = v3738;

    // 0x141daaae2: or rcx, rax
    rcx = v3720;

    // 0x141daaaf3: xor r8, rax
    r8 = v3810;

    // 0x141daaafa: mov rcx, r8
    rcx = v3819;

    // 0x141daab01: mov rsi, r8
    rsi = v3819;

    // 0x141daab37: imul rcx, r12
    rcx = v3641;

    // 0x141daab45: mov r15, qword ptr [rbp - 0x40]
    r15 = v3020;

    // 0x141daab4c: sub r9, r11
    r9 = v3921;

    // 0x141daab52: add r11, r13
    r11 = v3495;

    // 0x141daab55: mov r10, qword ptr [rbp - 0x18]
    r10 = v3555;

    // 0x141daab6d: sub rax, r9
    rax = v3968;

    // 0x141daab80: add r11, r9
    r11 = v3994;

    // 0x141daab83: mov r12, qword ptr [rbp - 0x10]
    r12 = v2916;

    // 0x141daab8b: add r11, rcx
    r11 = v4002;

    // 0x141daabb0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3390;

    // 0x141daabb7: sub rax, rcx
    rax = v4055;

    // 0x141daabbe: add rcx, qword ptr [rbp - 0x98]
    rcx = v3455;

    // 0x141daabc5: add rcx, rax
    rcx = v4065;

    // 0x141daabe3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3099;

    // 0x141daabf7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2895;

    // 0x141daac0f: sub rdx, rcx
    rdx = v4142;

    // 0x141daac22: add rax, rcx
    rax = v4168;

    // 0x141daac29: add rax, rsi
    rax = v4176;

    // 0x141daac2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3035;

    // 0x141daac30: mov edx, dword ptr [rbp - 0x30]
    rdx = t1;

    // 0x141daac33: sub ecx, edx
    rcx = t2;

    // 0x141daac39: add ecx, edx
    rcx = t1;

    // 0x141daac55: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x141daac59: mov rax, r8
    rax = v4239;

    // 0x141daac72: mov rsi, r12
    rsi = v4010;

    // 0x141daac78: imul rcx, rax
    rcx = v4253;

    // 0x141daac7c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141daaca3: imul rcx, rax
    rcx = v4315;

    // 0x141daacaa: mov r8, rdx
    r8 = v4278;

    // 0x141daacda: mov r12, rbx
    r12 = v4127;

    // 0x141daace1: add r9, rax
    r9 = v4347;

    // 0x141daad01: mov rbx, r10
    rbx = v3953;

    // 0x141daad18: sub rax, rcx
    rax = v4437;

    // 0x141daad2b: add r9, rcx
    r9 = v4463;

    // 0x141daad32: mov r10, rsi
    r10 = v4270;

    // 0x141daad35: add r9, rdx
    r9 = v4471;

    // 0x141daad52: mov r13, r14
    r13 = v2807;

    // 0x141daad69: add rcx, rax
    rcx = v4495;

    // 0x141daad9d: sub rax, rdx
    rax = v4583;

    // 0x141daadb0: add rcx, rdx
    rcx = v4609;

    // 0x141daadc4: add rax, rsi
    rax = v4627;

    // 0x141daadd1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3035;

    // 0x141daadd5: mov r8, r14
    r8 = v4649;

    // 0x141daadd8: xor r8, rsi
    r8 = v4647;

    // 0x141daaddf: mov rcx, r8
    rcx = v4660;

    // 0x141daade6: mov rdx, r8
    rdx = v4660;

    // 0x141daadfa: mov rbx, r14
    rbx = v4649;

    // 0x141daadfd: mov r15, r14
    r15 = v4649;

    // 0x141daae00: xor rbx, r10
    rbx = v4689;

    // 0x141daae07: mov rcx, rbx
    rcx = v4702;

    // 0x141daae0e: mov r14, rbx
    r14 = v4702;

    // 0x141daae40: mov r10, r15
    r10 = v4693;

    // 0x141daae43: xor r10, rsi
    r10 = v4769;

    // 0x141daae4a: mov rcx, r10
    rcx = v4780;

    // 0x141daae51: mov rbx, r10
    rbx = v4780;

    // 0x141daae85: mov r10, r15
    r10 = v4693;

    // 0x141daae88: mov r14, r15
    r14 = v4693;

    // 0x141daae8b: xor r10, r8
    r10 = v4852;

    // 0x141daae92: mov rcx, r10
    rcx = v4865;

    // 0x141daae99: mov rbx, r10
    rbx = v4865;

    // 0x141daaed2: mov rsi, rcx
    rsi = v4930;

    // 0x141daaed5: mov rbx, rcx
    rbx = v4930;

    // 0x141daaef1: mov r10, qword ptr [rbp - 8]
    r10 = v3353;

    // 0x141daaef5: add r10, rsi
    r10 = v4965;

    // 0x141daaef8: mov r8, rsi
    r8 = v4952;

    // 0x141daaf18: mov r15, r13
    r15 = v4511;

    // 0x141daaf22: mov r13, rcx
    r13 = v5017;

    // 0x141daaf3b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3411;

    // 0x141daaf42: sub rsi, rcx
    rsi = v5060;

    // 0x141daaf64: mov rdi, r14
    rdi = v4856;

    // 0x141daaf67: xor rdi, rsi
    rdi = v5091;

    // 0x141daaf6e: mov rcx, rdi
    rcx = v5102;

    // 0x141daaf75: mov r8, rdi
    r8 = v5102;

    // 0x141daaf97: mov r10, r8
    r10 = v5155;

    // 0x141daafab: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x141daafb2: mov rsi, r14
    rsi = v5177;

    // 0x141daafb5: xor rsi, rdx
    rsi = t3;

    // 0x141daafb8: imul rsi, rdx
    rsi = t4;

    // 0x141daafbc: mov rcx, rsi
    rcx = v5188;

    // 0x141daafbf: shr rcx, 0x3c
    rcx = t5;

    // 0x141daafc3: mov rax, rsi
    rax = v5188;

    // 0x141daafc6: shr rax, 0x20
    rax = t6;

    // 0x141daafca: shr rax, cl
    rax = t7;

    // 0x141daafd7: mov r8, r14
    r8 = v5177;

    // 0x141daafda: xor r8, rdi
    r8 = t8;

    // 0x141daafdd: imul r8, rdi
    r8 = t9;

    // 0x141daafe1: mov rcx, r8
    rcx = v5228;

    // 0x141daafe4: shr rcx, 0x3c
    rcx = t10;

    // 0x141daafe8: mov r9, r8
    r9 = v5228;

    // 0x141daafeb: shr r9, 0x20
    r9 = t11;

    // 0x141daafef: shr r9, cl
    r9 = t12;

    // 0x141daaff2: xor rax, rsi
    rax = t13;

    // 0x141daaff5: imul rax, rdx
    rax = t14;

    // 0x141daaff9: xor r9, r8
    r9 = t15;

    // 0x141daaffc: imul r9, rdi
    r9 = t16;

    // 0x141dab000: xor r9, rax
    r9 = t17;

    // 0x141dab00d: xor rdx, r9
    rdx = t18;

    // 0x141dab01a: mov rdi, r14
    rdi = v5177;

    // 0x141dab01d: xor rdi, rsi
    rdi = t19;

    // 0x141dab020: imul rdi, rsi
    rdi = t20;

    // 0x141dab024: mov rcx, rdi
    rcx = v5306;

    // 0x141dab027: shr rcx, 0x3c
    rcx = t21;

    // 0x141dab02b: mov r8, rdi
    r8 = v5306;

    // 0x141dab02e: shr r8, 0x20
    r8 = t22;

    // 0x141dab032: shr r8, cl
    r8 = t23;

    // 0x141dab035: xor r8, rdi
    r8 = t24;

    // 0x141dab038: imul r8, rsi
    r8 = t25;

    // 0x141dab03c: xor r8, rax
    r8 = t26;

    // 0x141dab049: xor rsi, r8
    rsi = t27;

    // 0x141dab056: mov r8, r14
    r8 = v5177;

    // 0x141dab059: xor r8, rdi
    r8 = t28;

    // 0x141dab05c: imul r8, rdi
    r8 = t29;

    // 0x141dab060: mov rcx, r8
    rcx = v5373;

    // 0x141dab063: shr rcx, 0x3c
    rcx = t30;

    // 0x141dab067: mov r9, r8
    r9 = v5373;

    // 0x141dab06a: shr r9, 0x20
    r9 = t31;

    // 0x141dab06e: shr r9, cl
    r9 = t32;

    // 0x141dab071: or rsi, rdx
    rsi = t33;

    // 0x141dab074: xor r9, r8
    r9 = t34;

    // 0x141dab077: imul r9, rdi
    r9 = t35;

    // 0x141dab07b: xor r9, rax
    r9 = t36;

    // 0x141dab088: xor rcx, r9
    rcx = t37;

    // 0x141dab0a6: sub rdx, rdi
    rdx = v5450;

    // 0x141dab0ad: or rcx, rsi
    rcx = t38;

    // 0x141dab0b5: sete cl
    rcx = t39;

    // 0x141dab0bb: mov r10, rcx
    r10 = v5475;

    // 0x141dab0cc: mov r8, r14
    r8 = v5177;

    // 0x141dab0cf: xor r8, rsi
    r8 = t40;

    // 0x141dab0d2: imul r8, rsi
    r8 = t41;

    // 0x141dab0d6: mov rcx, r8
    rcx = v5506;

    // 0x141dab0d9: shr rcx, 0x3c
    rcx = t42;

    // 0x141dab0dd: mov r9, r8
    r9 = v5506;

    // 0x141dab0e0: shr r9, 0x20
    r9 = t43;

    // 0x141dab0e4: shr r9, cl
    r9 = t44;

    // 0x141dab0e7: xor r9, r8
    r9 = t45;

    // 0x141dab0ea: imul r9, rsi
    r9 = t46;

    // 0x141dab0ee: xor r9, rax
    r9 = t47;

    // 0x141dab0f8: add rdx, rdi
    rdx = v5446;

    // 0x141dab0fb: mov rcx, r9
    rcx = v5546;

    // 0x141dab0fe: sub rcx, rdx
    rcx = v5572;

    // 0x141dab10b: add rax, rcx
    rax = t48;

    // 0x141dab118: mov r8, r11
    r8 = v4924;

    // 0x141dab11b: xor r8, rsi
    r8 = v5592;

    // 0x141dab122: mov rcx, r8
    rcx = v5603;

    // 0x141dab129: mov rdi, r8
    rdi = v5603;

    // 0x141dab137: add rax, rdx
    rax = v5564;

    // 0x141dab141: mov rdx, r11
    rdx = v4924;

    // 0x141dab14e: xor rdx, r8
    rdx = v5657;

    // 0x141dab155: mov rcx, rdx
    rcx = v5666;

    // 0x141dab15c: mov rsi, rdx
    rsi = v5666;

    // 0x141dab163: shr rsi, cl
    rsi = v5681;

    // 0x141dab170: mov rdx, r11
    rdx = v4924;

    // 0x141dab17d: xor rdx, r8
    rdx = v5715;

    // 0x141dab184: mov rcx, rdx
    rcx = v5724;

    // 0x141dab18b: mov r9, rdx
    r9 = v5724;

    // 0x141dab1bc: mov r12, r15
    r12 = v5015;

    // 0x141dab1c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3555;

    // 0x141dab1d4: sub rdx, rax
    rdx = v5813;

    // 0x141dab1ec: mov rdi, r11
    rdi = v4924;

    // 0x141dab1fd: xor rdi, r8
    rdi = v5869;

    // 0x141dab204: mov rcx, rdi
    rcx = v5878;

    // 0x141dab20b: mov r9, rdi
    r9 = v5878;

    // 0x141dab23a: mov r15, rdi
    r15 = v5941;

    // 0x141dab241: mov rdi, r11
    rdi = v4924;

    // 0x141dab24e: xor rdi, r8
    rdi = v5963;

    // 0x141dab255: mov rcx, rdi
    rcx = v5972;

    // 0x141dab25c: mov r9, rdi
    r9 = v5972;

    // 0x141dab277: mov rcx, r9
    rcx = v6012;

    // 0x141dab27a: sub rcx, rax
    rcx = v6030;

    // 0x141dab27d: sub rcx, rdx
    rcx = v6032;

    // 0x141dab297: mov r9, r14
    r9 = v5177;

    // 0x141dab29a: xor r9, r8
    r9 = t49;

    // 0x141dab29d: imul r9, r8
    r9 = t50;

    // 0x141dab2a1: mov rcx, r9
    rcx = v6069;

    // 0x141dab2a4: shr rcx, 0x3c
    rcx = t51;

    // 0x141dab2a8: mov rdi, r9
    rdi = v6069;

    // 0x141dab2ab: shr rdi, 0x20
    rdi = t52;

    // 0x141dab2af: shr rdi, cl
    rdi = t53;

    // 0x141dab2bc: mov r11, r14
    r11 = v5177;

    // 0x141dab2bf: xor r11, r10
    r11 = t54;

    // 0x141dab2c2: imul r11, r10
    r11 = t55;

    // 0x141dab2c6: mov rcx, r11
    rcx = v6109;

    // 0x141dab2c9: shr rcx, 0x3c
    rcx = t56;

    // 0x141dab2cd: mov rbx, r11
    rbx = v6109;

    // 0x141dab2d0: shr rbx, 0x20
    rbx = t57;

    // 0x141dab2d4: shr rbx, cl
    rbx = t58;

    // 0x141dab2d7: xor rdi, r9
    rdi = t59;

    // 0x141dab2da: imul rdi, r8
    rdi = t60;

    // 0x141dab2de: xor rbx, r11
    rbx = t61;

    // 0x141dab2e1: imul rbx, r10
    rbx = t62;

    // 0x141dab2e5: xor rbx, rdi
    rbx = t63;

    // 0x141dab2f2: xor r8, rbx
    r8 = t64;

    // 0x141dab2ff: mov r10, r14
    r10 = v5177;

    // 0x141dab302: xor r10, r9
    r10 = t65;

    // 0x141dab305: imul r10, r9
    r10 = t66;

    // 0x141dab309: mov rcx, r10
    rcx = v6187;

    // 0x141dab30c: shr rcx, 0x3c
    rcx = t67;

    // 0x141dab310: mov r11, r10
    r11 = v6187;

    // 0x141dab313: shr r11, 0x20
    r11 = t68;

    // 0x141dab317: shr r11, cl
    r11 = t69;

    // 0x141dab31a: xor r11, r10
    r11 = t70;

    // 0x141dab31d: imul r11, r9
    r11 = t71;

    // 0x141dab321: xor r11, rdi
    r11 = t72;

    // 0x141dab32e: xor r9, r11
    r9 = t73;

    // 0x141dab33b: mov r11, r14
    r11 = v5177;

    // 0x141dab33e: xor r11, r10
    r11 = t74;

    // 0x141dab341: imul r11, r10
    r11 = t75;

    // 0x141dab345: mov rcx, r11
    rcx = v6254;

    // 0x141dab348: shr rcx, 0x3c
    rcx = t76;

    // 0x141dab34c: mov rbx, r11
    rbx = v6254;

    // 0x141dab34f: shr rbx, 0x20
    rbx = t77;

    // 0x141dab353: shr rbx, cl
    rbx = t78;

    // 0x141dab356: or r9, r8
    r9 = t79;

    // 0x141dab359: xor rbx, r11
    rbx = t80;

    // 0x141dab35c: imul rbx, r10
    rbx = t81;

    // 0x141dab360: xor rbx, rdi
    rbx = t82;

    // 0x141dab36d: xor rcx, rbx
    rcx = t83;

    // 0x141dab377: mov r11, qword ptr [rbp - 0x10]
    r11 = v2916;

    // 0x141dab382: add r8, rax
    r8 = v5636;

    // 0x141dab38f: sub r10, r8
    r10 = v6342;

    // 0x141dab3a1: or rcx, r9
    rcx = t84;

    // 0x141dab3a9: sete cl
    rcx = t85;

    // 0x141dab3af: mov r12, rcx
    r12 = v6380;

    // 0x141dab3bc: mov r11, r14
    r11 = v5177;

    // 0x141dab3bf: xor r11, r9
    r11 = t86;

    // 0x141dab3c2: imul r11, r9
    r11 = t87;

    // 0x141dab3c6: mov rcx, r11
    rcx = v6400;

    // 0x141dab3c9: shr rcx, 0x3c
    rcx = t88;

    // 0x141dab3cd: mov rbx, r11
    rbx = v6400;

    // 0x141dab3d0: shr rbx, 0x20
    rbx = t89;

    // 0x141dab3d4: shr rbx, cl
    rbx = t90;

    // 0x141dab3d7: xor rbx, r11
    rbx = t91;

    // 0x141dab3da: imul rbx, r9
    rbx = t92;

    // 0x141dab3de: xor rbx, rdi
    rbx = t93;

    // 0x141dab3e1: sub rbx, rax
    rbx = v6440;

    // 0x141dab3e4: sub rbx, rdx
    rbx = v6447;

    // 0x141dab3e7: sub rbx, rsi
    rbx = v6455;

    // 0x141dab3ea: sub rbx, r10
    rbx = v6463;

    // 0x141dab3f7: add rax, rbx
    rax = t94;

    // 0x141dab3fa: add r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x141dab401: add r8, r10
    r8 = v6489;

    // 0x141dab419: add rcx, rax
    rcx = v6507;

    // 0x141dab420: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2918;

    // 0x141dab424: mov r8, qword ptr [rbp - 0x68]
    r8 = v3077;

    // 0x141dab428: sub rdi, r8
    rdi = v6549;

    // 0x141dab42b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4930;

    // 0x141dab42f: mov rax, r11
    rax = v6561;

    // 0x141dab43a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3050;

    // 0x141dab43e: sub rcx, rdx
    rcx = v6571;

    // 0x141dab441: mov r13, qword ptr [rbp - 0x30]
    r13 = v5017;

    // 0x141dab449: add rax, rcx
    rax = v6583;

    // 0x141dab44c: mov r9, rcx
    r9 = v6583;

    // 0x141dab44f: sub rdi, rax
    rdi = v6553;

    // 0x141dab455: mov r10, qword ptr [rbp - 0x80]
    r10 = v5015;

    // 0x141dab462: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4924;

    // 0x141dab469: mov rcx, rax
    rcx = v6605;

    // 0x141dab46c: sub rcx, r8
    rcx = v6641;

    // 0x141dab46f: add rcx, rsi
    rcx = v6634;

    // 0x141dab472: mov rsi, rdi
    rsi = v6597;

    // 0x141dab475: mov r8, qword ptr [rbp - 8]
    r8 = v5475;

    // 0x141dab47d: sub rcx, rsi
    rcx = v6651;

    // 0x141dab485: sub rax, rsi
    rax = v6605;

    // 0x141dab488: add rsi, rcx
    rsi = v6675;

    // 0x141dab48b: sub rax, rcx
    rax = v6679;

    // 0x141dab48e: add r9, rdx
    r9 = v6569;

    // 0x141dab491: mov rcx, rdi
    rcx = v6597;

    // 0x141dab494: sub rcx, rsi
    rcx = v6711;

    // 0x141dab497: add r9, rsi
    r9 = v6687;

    // 0x141dab49f: sub rax, rcx
    rax = v6695;

    // 0x141dab4a2: add r9, rcx
    r9 = v6729;

    // 0x141dab4a5: or r12, r15
    r12 = v6352;

    // 0x141dab4b0: add r9, rax
    r9 = v6767;

    // 0x141dab4c8: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dab4d3: mov r15, qword ptr [rbp - 0x38]
    r15 = v2966;

    // 0x141dab4d7: sub r15, rdx
    r15 = t95;

    // 0x141dab4e4: add r15, rax
    r15 = t96;

    // 0x141dab4fb: sub rax, r11
    rax = v6864;

    // 0x141dab513: sub r15, r10
    r15 = v6843;

    // 0x141dab51e: mov eax, r14d
    rax = t97;

    // 0x141dab521: and eax, 0x4550c04
    rax = t98;

    // 0x141dab526: add eax, eax
    rax = t99;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    r8 = t100;

    // 0x141dab537: and r8d, r12d
    r8 = t101;

    // 0x141dab53a: neg eax
    rax = t102;

    // 0x141dab53c: add eax, r14d
    rax = t103;

    // 0x141dab53f: add eax, 0x14550c04
    rax = t104;

    // 0x141dab544: and eax, r12d
    rax = t105;

    // 0x141dab547: mov rdx, r14
    rdx = v5177;

    // 0x141dab54a: shr rdx, 0x1d
    rdx = t106;

    // 0x141dab54e: mov rcx, r14
    rcx = v5177;

    // 0x141dab551: mov r9, r14
    r9 = v5177;

    // 0x141dab554: shr rcx, 0x1c
    rcx = t107;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    rcx = t108;

    // 0x141dab563: setb sil
    rsi = t109;

    // 0x141dab56d: seta r13b
    r13 = t110;

    // 0x141dab571: add edx, esi
    rdx = t111;

    // 0x141dab578: lea r8d, [rdx + rdi]
    r8 = t112;

    // 0x141dab57c: mov edi, r8d
    rdi = t112;

    // 0x141dab57f: sub r8d, ecx
    r8 = t113;

    // 0x141dab582: sub r8d, r13d
    r8 = t114;

    // 0x141dab585: mov r14d, r8d
    r14 = t114;

    // 0x141dab588: shl r8, 0x1d
    r8 = t115;

    // 0x141dab58c: or rax, r8
    rax = t116;

    // 0x141dab58f: and edi, r12d
    rdi = t117;

    // 0x141dab592: and r14d, r12d
    r14 = t118;

    // 0x141dab595: mov r8, r9
    r8 = v7000;

    // 0x141dab598: shr r8, 0x3a
    r8 = t119;

    // 0x141dab59c: shr r9, 0x39
    r9 = t120;

    // 0x141dab5a0: and r9b, 0x13
    r9 = t121;

    // 0x141dab5aa: sete dl
    rdx = t122;

    // 0x141dab5ad: and sil, dl
    rsi = t123;

    // 0x141dab5b7: setb dl
    rdx = t124;

    // 0x141dab5ba: or dl, sil
    rdx = t125;

    // 0x141dab5c0: seta sil
    rsi = t126;

    // 0x141dab5c4: add ecx, r13d
    rcx = t127;

    // 0x141dab5c7: neg ecx
    rcx = t128;

    // 0x141dab5cf: sete cl
    rcx = t129;

    // 0x141dab5d2: and r13b, cl
    r13 = t130;

    // 0x141dab5d5: or r13b, sil
    r13 = t131;

    // 0x141dab5d8: add r13b, r9b
    r13 = t132;

    // 0x141dab5db: add dl, r8b
    rdx = t133;

    // 0x141dab5de: sub dl, r13b
    rdx = t134;

    // 0x141dab5e1: add dl, 9
    rdx = t135;

    // 0x141dab5e4: movzx ecx, dl
    rcx = t136;

    // 0x141dab5e7: shl rcx, 0x3a
    rcx = t137;

    // 0x141dab5f5: and rax, rdx
    rax = t138;

    // 0x141dab5f8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6812;

    // 0x141dab5fc: sub rax, rdi
    rax = t139;

    // 0x141dab5ff: sub rax, r11
    rax = v7280;

    // 0x141dab602: add rax, rcx
    rax = t140;

    // 0x141dab605: sub rax, rbx
    rax = v7296;

    // 0x141dab608: sub rax, r15
    rax = v7304;

    // 0x141dab615: add rax, rcx
    rax = t141;

    // 0x141dab618: add r11, qword ptr [rbp - 0x70]
    r11 = v6792;

    // 0x141dab626: mov r13, qword ptr [rbp - 0x80]
    r13 = v5015;

    // 0x141dab630: sub rcx, rbx
    rcx = v7349;

    // 0x141dab638: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6896;

    // 0x141dab63c: sub rdx, r15
    rdx = v7369;

    // 0x141dab63f: sub rdx, rax
    rdx = v7371;

    // 0x141dab647: sub rcx, r15
    rcx = v7357;

    // 0x141dab64a: sub rcx, rax
    rcx = v7391;

    // 0x141dab64d: sub rcx, rdx
    rcx = v7399;

    // 0x141dab650: mov rsi, rdx
    rsi = v7387;

    // 0x141dab660: add r10, rdi
    r10 = v7278;

    // 0x141dab663: add r10, r15
    r10 = v7427;

    // 0x141dab666: add r10, rax
    r10 = v7435;

    // 0x141dab669: add r10, rsi
    r10 = v7443;

    // 0x141dab67e: add r11, rdx
    r11 = v7461;

    // 0x141dab681: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4924;

    // 0x141dab685: mov rsi, rdx
    rsi = v7481;

    // 0x141dab6aa: or rax, rcx
    rax = v7521;

    // 0x141dab6ad: mov rcx, rdx
    rcx = v7481;

    // 0x141dab6c3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3022;

    // 0x141dab6ca: sub rcx, rdi
    rcx = t142;

    // 0x141dab6d7: add rcx, rdx
    rcx = t143;

    // 0x141dab6da: mov rdx, qword ptr [rbp - 8]
    rdx = v5475;

    // 0x141dab6de: or rdx, qword ptr [rbp - 0x30]
    rdx = v5017;

    // 0x141dab6e6: or rdx, qword ptr [rbp - 0x20]
    rdx = v4930;

    // 0x141dab735: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x141dab73c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6530;

    // 0x141dab743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6771;

    // 0x141dab75f: add rdi, rdx
    rdi = v7552;

    // 0x141dab77b: add rax, rsi
    rax = v7805;

    // 0x141dab77e: sub rcx, rdx
    rcx = v7571;

    // 0x141dab78e: mov r15, qword ptr [rbp - 0x28]
    r15 = v5823;

    // 0x141dab796: sub rcx, rax
    rcx = v7838;

    // 0x141dab799: mov r13, qword ptr [rbp - 0x18]
    r13 = v5941;

    // 0x141dab7a4: sub rdx, rax
    rdx = v7875;

    // 0x141dab7a7: sub rdx, rcx
    rdx = v7883;

    // 0x141dab7b7: add rax, rdi
    rax = v7787;

    // 0x141dab7ba: add rax, rcx
    rax = v7909;

    // 0x141dab7cf: add rcx, rsi
    rcx = v7927;

    // 0x141dab7d9: mov r11, qword ptr [rbp - 0x90]
    r11 = v3411;

    // 0x141dab7e0: add r11, qword ptr [rbp - 0x58]
    r11 = v3035;

    // 0x141dab7ee: mov r14, qword ptr [rbp - 0x20]
    r14 = v4930;

    // 0x141dab800: add r12, rcx
    r12 = v7976;

    // 0x141dab808: sub rcx, r12
    rcx = v7972;

    // 0x141dab815: add rdx, rcx
    rdx = v7998;

    // 0x141dab818: mov rax, qword ptr [rbp - 8]
    rax = v5475;

    // 0x141dab820: sub rcx, rdx
    rcx = v7990;

    // 0x141dab82d: add rsi, rcx
    rsi = v8022;

    // 0x141dab834: sub rcx, rsi
    rcx = v8014;

    // 0x141dab841: add rdi, rcx
    rdi = v8044;

    // 0x141dab848: sub rcx, rdi
    rcx = v8036;

    // 0x141dab855: add r10, rcx
    r10 = v8066;

    // 0x141dab858: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6352;

    // 0x141dab863: or r9, r15
    r9 = v7855;

    // 0x141dab866: or r9, qword ptr [rbp - 0x48]
    r9 = v6387;

    // 0x141dab86a: or r9, qword ptr [rbp - 0x38]
    r9 = v7581;

    // 0x141dab86e: or r9, r14
    r9 = v7970;

    // 0x141dab871: or r9, r13
    r9 = v7869;

    // 0x141dab874: mov r14, r13
    r14 = v7869;

    // 0x141dab87b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3455;

    // 0x141dab882: add r9, rbx
    r9 = v8123;

    // 0x141dab88c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3430;

    // 0x141dab893: sub r9, qword ptr [rbp - 0xe8]
    r9 = v8144;

    // 0x141dab89a: mov r8, r9
    r8 = v8146;

    // 0x141dab8a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5072;

    // 0x141dab8a8: sub r13, r8
    r13 = v8160;

    // 0x141dab8af: sub r9, r8
    r9 = v8146;

    // 0x141dab8b2: sub r9, r13
    r9 = v8174;

    // 0x141dab8b9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3390;

    // 0x141dab8c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v5019;

    // 0x141dab8c7: sub r11, rax
    r11 = v8194;

    // 0x141dab8ca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4952;

    // 0x141dab8d1: sub r11, r15
    r11 = v8198;

    // 0x141dab8d4: sub r11, r8
    r11 = v8208;

    // 0x141dab8d7: sub r11, r13
    r11 = v8216;

    // 0x141dab8da: sub r11, r9
    r11 = v8224;

    // 0x141dab8e2: add r15, rbx
    r15 = v8123;

    // 0x141dab8e5: add r15, rax
    r15 = v8196;

    // 0x141dab8e8: add r15, r8
    r15 = v8156;

    // 0x141dab8eb: add r15, r13
    r15 = v8170;

    // 0x141dab8ee: add r15, r9
    r15 = v8190;

    // 0x141dab8f1: add r15, r11
    r15 = v8240;

    // 0x141dab8f4: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141dab902: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x141dab909: mov rax, qword ptr [rbp - 0xd8]
    rax = v5155;

    // 0x141dab926: add rax, r9
    rax = v8307;

    // 0x141dab929: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6012;

    // 0x141dab944: add r9, r8
    r9 = v8309;

    // 0x141dab954: add r8, r11
    r8 = v8367;

    // 0x141dab96b: add r8, qword ptr [rbp - 0xd0]
    r8 = t144;

    // 0x141dab988: sub rcx, r10
    rcx = v8058;

    // 0x141dab995: add r9, rcx
    r9 = v8437;

    // 0x141dab99d: add r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x141dab9a1: add r8, r12
    r8 = v8451;

    // 0x141dab9a4: add r8, rdx
    r8 = v8459;

    // 0x141dab9a7: add r8, rsi
    r8 = v8467;

    // 0x141dab9aa: add r8, rdi
    r8 = v8475;

    // 0x141dab9ad: add r8, r10
    r8 = v8483;

    // 0x141dab9b0: add r8, r9
    r8 = v8491;

    // 0x141dab9c4: mov r12, r13
    r12 = v8292;

    // 0x141dab9ce: pop rbp
    rbp = v2057;

    // 0x14040bda0: mov rsp, r12
    rsp = v8525;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7746;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7473;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7939;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8125;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8284;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8583;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8559;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8553;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t1;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3048;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8754;

    // 0x1401c0827: imul r8, rdx
    r8 = t145;

    // 0x1401c082b: mov r13, r8
    r13 = v8764;

    // 0x1401c082e: shr r13, 0x20
    r13 = t146;

    // 0x1401c0832: mov rcx, r8
    rcx = v8764;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t147;

    // 0x1401c0839: shr r13, cl
    r13 = t148;

    // 0x1401c083c: xor r13, r8
    r13 = t149;

    // 0x1401c083f: imul r13, rdx
    r13 = t150;

    // 0x1401c0843: xor r13, rbx
    r13 = t151;

    // 0x1401c0850: imul rcx, r13
    rcx = t152;

    // 0x1401c085e: xor r14, rcx
    r14 = t153;

    // 0x1401c0861: imul r14, rax
    r14 = t154;

    // 0x1401c086f: imul rax, r13
    rax = t155;

    // 0x1401c087a: neg rax
    rax = t156;

    // 0x1401c088b: imul rax, r13
    rax = t157;

    // 0x1401c0896: neg rax
    rax = t158;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t159;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t160;

    // 0x1401c08b8: xor rbp, rax
    rbp = t161;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8846;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t162;

    // 0x1401c08d0: sub rax, r12
    rax = t163;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8881;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e601a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140051e92: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140051ea3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141daa752: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141daa761: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x61;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0x55;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x95;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141daa791: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5dc531a731914ca;

    // 0x141daa7a7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x141daa7ab: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141daa7d2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x42765cef5b90102e;

    // 0x141daa7e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t248;
    *(uint8_t*)0x7fff001fedc6 = t249;
    *(uint8_t*)0x7fff001fedc5 = t250;
    *(uint8_t*)0x7fff001fedc4 = t251;
    *(uint8_t*)0x7fff001fedc3 = t252;
    *(uint8_t*)0x7fff001fedc2 = t253;
    *(uint8_t*)0x7fff001fedc1 = t254;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x141daa80a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t255;
    *(uint8_t*)0x7fff001fedfe = t256;
    *(uint8_t*)0x7fff001fedfd = t257;
    *(uint8_t*)0x7fff001fedfc = t258;
    *(uint8_t*)0x7fff001fedfb = t259;
    *(uint8_t*)0x7fff001fedfa = t260;
    *(uint8_t*)0x7fff001fedf9 = t261;
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x141daa81c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t262;
    *(uint8_t*)0x7fff001fed76 = t263;
    *(uint8_t*)0x7fff001fed75 = t264;
    *(uint8_t*)0x7fff001fed74 = t265;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x141daa83a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t269;
    *(uint8_t*)0x7fff001fed36 = t270;
    *(uint8_t*)0x7fff001fed35 = t271;
    *(uint8_t*)0x7fff001fed34 = t272;
    *(uint8_t*)0x7fff001fed33 = t273;
    *(uint8_t*)0x7fff001fed32 = t274;
    *(uint8_t*)0x7fff001fed31 = t275;
    *(uint64_t*)0x7fff001fed30 = v3022;

    // 0x141daa849: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x141daa85d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v3050;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t283;

    // 0x141daa869: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t238;
    *(uint8_t*)0x7fff001fee02 = t239;
    *(uint8_t*)0x7fff001fee01 = t240;
    *(uint32_t*)0x7fff001fee00 = v3063;

    // 0x141daa882: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x141daa8d0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3020;

    // 0x141daa8e8: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff03f = t284;
    *(uint8_t*)0x7fff001ff03e = t285;
    *(uint8_t*)0x7fff001ff03d = t286;
    *(uint8_t*)0x7fff001ff03c = t287;
    *(uint8_t*)0x7fff001ff03b = t288;
    *(uint8_t*)0x7fff001ff03a = t289;
    *(uint8_t*)0x7fff001ff039 = t290;
    *(uint64_t*)0x7fff001ff038 = v3048;

    // 0x141daa8fc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3099;

    // 0x141daa913: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x141daa944: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x141daa95c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3353;

    // 0x141daa97d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x44;
    *(uint8_t*)0x7fff001fed8e = 0x97;
    *(uint8_t*)0x7fff001fed8d = 0x49;
    *(uint8_t*)0x7fff001fed8c = 0xd2;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x88;
    *(uint8_t*)0x7fff001fed89 = 0x9a;
    *(uint64_t*)0x7fff001fed88 = v3390;

    // 0x141daa991: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3411;

    // 0x141daa99b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t291;
    *(uint8_t*)0x7fff001fed96 = t292;
    *(uint8_t*)0x7fff001fed95 = t293;
    *(uint8_t*)0x7fff001fed94 = t294;
    *(uint8_t*)0x7fff001fed93 = t295;
    *(uint8_t*)0x7fff001fed92 = t296;
    *(uint8_t*)0x7fff001fed91 = t297;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x141daa9b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3455;

    // 0x141daa9bd: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141daa9ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0x625a096726ffd2e3;

    // 0x141daaa02: cmp r14, rax
    *(bytes<0>*)<sym> = 0x625a096726ffd2e4;

    // 0x141daaa08: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3555;

    // 0x141daab15: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3474;

    // 0x141daab2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141daabd2: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4077;

    // 0x141daac33: sub ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x141daac45: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = t238;
    *(uint8_t*)0x7fff001ff022 = t239;
    *(uint8_t*)0x7fff001ff021 = t240;
    *(uint8_t*)0x7fff001ff020 = t299;
    *(uint32_t*)0x7fff001ff020 = v3063;

    // 0x141daaeb7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6ebd1e540214679f;

    // 0x141daaed8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x141daaefb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4952;

    // 0x141daaf25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5017;

    // 0x141daaf29: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5019;

    // 0x141daaf34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5047;

    // 0x141daaf53: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x141daaf89: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4639;

    // 0x141daaf9a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x34;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0x8e;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v5155;

    // 0x141dab0be: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5475;

    // 0x141dab0f1: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t300;
    *(uint8_t*)0x7fff001fed66 = t301;
    *(uint8_t*)0x7fff001fed65 = t302;
    *(uint8_t*)0x7fff001fed64 = t303;
    *(uint8_t*)0x7fff001fed63 = t304;
    *(uint8_t*)0x7fff001fed62 = t305;
    *(uint8_t*)0x7fff001fed61 = t306;
    *(uint64_t*)0x7fff001fed60 = v5546;

    // 0x141dab1bf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x22;
    *(uint8_t*)0x7fff001fedb6 = 0xcc;
    *(uint8_t*)0x7fff001fedb5 = 0x9d;
    *(uint8_t*)0x7fff001fedb4 = 0xc0;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0x2c;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v5015;

    // 0x141dab1db: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5823;

    // 0x141dab1ef: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4924;

    // 0x141dab229: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x826f6a6300b9266;

    // 0x141dab23d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5941;

    // 0x141dab270: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x4;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0x34;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v6012;

    // 0x141dab39a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6352;

    // 0x141dab415: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6387;

    // 0x141dab41c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x3a;
    *(uint8_t*)0x7fff001fede6 = 0x6a;
    *(uint8_t*)0x7fff001fede5 = 0x5b;
    *(uint8_t*)0x7fff001fede4 = 0x33;
    *(uint8_t*)0x7fff001fede3 = 0xeb;
    *(uint8_t*)0x7fff001fede2 = 0x83;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v6530;

    // 0x141dab4a8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6749;

    // 0x141dab4b3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6771;

    // 0x141dab4c4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x3c;
    *(uint8_t*)0x7fff001fedc6 = 0x94;
    *(uint8_t*)0x7fff001fedc5 = 0x1b;
    *(uint8_t*)0x7fff001fedc4 = 0x75;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0xeb;
    *(uint8_t*)0x7fff001fedc1 = 0x45;
    *(uint64_t*)0x7fff001fedc0 = v6792;

    // 0x141dab4cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x3c;
    *(uint8_t*)0x7fff001fedce = 0x94;
    *(uint8_t*)0x7fff001fedcd = 0x1b;
    *(uint8_t*)0x7fff001fedcc = 0x76;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0x83;
    *(uint64_t*)0x7fff001fedc8 = v6812;

    // 0x141dab516: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t307;
    *(uint8_t*)0x7fff001fedfe = t308;
    *(uint8_t*)0x7fff001fedfd = t309;
    *(uint8_t*)0x7fff001fedfc = t310;
    *(uint8_t*)0x7fff001fedfb = t311;
    *(uint8_t*)0x7fff001fedfa = t312;
    *(uint8_t*)0x7fff001fedf9 = t313;
    *(uint64_t*)0x7fff001fedf8 = v6896;

    // 0x141dab51e: mov eax, r14d
    *(bytes<0>*)<sym> = t314;

    // 0x141dab521: and eax, 0x4550c04
    *(bytes<0>*)<sym> = t315;

    // 0x141dab526: add eax, eax
    *(bytes<0>*)<sym> = t316;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t317;

    // 0x141dab537: and r8d, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x141dab53a: neg eax
    *(bytes<0>*)<sym> = t319;

    // 0x141dab53c: add eax, r14d
    *(bytes<0>*)<sym> = t320;

    // 0x141dab53f: add eax, 0x14550c04
    *(bytes<0>*)<sym> = t321;

    // 0x141dab544: and eax, r12d
    *(bytes<0>*)<sym> = t322;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    *(bytes<0>*)<sym> = t323;

    // 0x141dab560: cmp r8d, edi
    *(bytes<0>*)<sym> = t324;

    // 0x141dab56a: cmp eax, r8d
    *(bytes<0>*)<sym> = t325;

    // 0x141dab571: add edx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x141dab578: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t327;

    // 0x141dab57f: sub r8d, ecx
    *(bytes<0>*)<sym> = t328;

    // 0x141dab582: sub r8d, r13d
    *(bytes<0>*)<sym> = t329;

    // 0x141dab58f: and edi, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x141dab592: and r14d, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x141dab5a4: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t332;

    // 0x141dab5b5: cmp edi, edx
    *(bytes<0>*)<sym> = t333;

    // 0x141dab5bd: cmp r14d, edi
    *(bytes<0>*)<sym> = t334;

    // 0x141dab5c4: add ecx, r13d
    *(bytes<0>*)<sym> = t335;

    // 0x141dab5c7: neg ecx
    *(bytes<0>*)<sym> = t336;

    // 0x141dab5c9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t337;

    // 0x141dab5e4: movzx ecx, dl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x141dab6e2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7581;

    // 0x141dab706: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141dab71c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab729: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141dab732: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab740: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0x5b;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0x9d;
    *(uint64_t*)0x7fff001fee40 = v7733;

    // 0x141dab747: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7746;

    // 0x141dab74b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x75;
    *(uint64_t*)0x7fff001fee70 = v7473;

    // 0x141dab7d2: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0xa8;
    *(uint8_t*)0x7fff001fef2e = 0xdd;
    *(uint8_t*)0x7fff001fef2d = 0x10;
    *(uint8_t*)0x7fff001fef2c = 0x91;
    *(uint8_t*)0x7fff001fef2b = 0x48;
    *(uint8_t*)0x7fff001fef2a = 0x95;
    *(uint8_t*)0x7fff001fef29 = 0xbf;
    *(uint64_t*)0x7fff001fef28 = v7939;

    // 0x141dab885: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8125;

    // 0x141dab8fb: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8284;

    // 0x141dab957: mov qword ptr [r13 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8375;

    // 0x141dab972: mov qword ptr [r13 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v8404;

    // 0x14040bda3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x14040bda8;

    // 0x14040bdb0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x14040bdb4;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t347;
    *(uint8_t*)0x7fff001feff6 = t348;
    *(uint8_t*)0x7fff001feff5 = t349;
    *(uint8_t*)0x7fff001feff4 = t350;
    *(uint8_t*)0x7fff001feff3 = t351;
    *(uint8_t*)0x7fff001feff2 = t352;
    *(uint8_t*)0x7fff001feff1 = t353;
    *(uint64_t*)0x7fff001feff0 = v8589;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t354;
    *(uint8_t*)0x7fff001fefee = t355;
    *(uint8_t*)0x7fff001fefed = t356;
    *(uint8_t*)0x7fff001fefec = t357;
    *(uint8_t*)0x7fff001fefeb = t358;
    *(uint8_t*)0x7fff001fefea = t359;
    *(uint8_t*)0x7fff001fefe9 = t360;
    *(uint64_t*)0x7fff001fefe8 = v8565;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t361;
    *(uint8_t*)0x7fff001fefe6 = t362;
    *(uint8_t*)0x7fff001fefe5 = t363;
    *(uint8_t*)0x7fff001fefe4 = t364;
    *(uint8_t*)0x7fff001fefe3 = t365;
    *(uint8_t*)0x7fff001fefe2 = t366;
    *(uint8_t*)0x7fff001fefe1 = t367;
    *(uint64_t*)0x7fff001fefe0 = v8587;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8563;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t368;
    *(uint8_t*)0x7fff001fefd6 = t369;
    *(uint8_t*)0x7fff001fefd5 = t370;
    *(uint8_t*)0x7fff001fefd4 = t371;
    *(uint8_t*)0x7fff001fefd3 = t372;
    *(uint8_t*)0x7fff001fefd2 = t373;
    *(uint8_t*)0x7fff001fefd1 = t374;
    *(uint64_t*)0x7fff001fefd0 = v8573;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t375;
    *(uint8_t*)0x7fff001fefce = t376;
    *(uint8_t*)0x7fff001fefcd = t377;
    *(uint8_t*)0x7fff001fefcc = t378;
    *(uint8_t*)0x7fff001fefcb = t379;
    *(uint8_t*)0x7fff001fefca = t380;
    *(uint8_t*)0x7fff001fefc9 = t381;
    *(uint64_t*)0x7fff001fefc8 = v8605;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t382;
    *(uint8_t*)0x7fff001fefc6 = t383;
    *(uint8_t*)0x7fff001fefc5 = t384;
    *(uint8_t*)0x7fff001fefc4 = t385;
    *(uint8_t*)0x7fff001fefc3 = t386;
    *(uint8_t*)0x7fff001fefc2 = t387;
    *(uint8_t*)0x7fff001fefc1 = t388;
    *(uint64_t*)0x7fff001fefc0 = v8595;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t389;
    *(uint8_t*)0x7fff001fefbe = t390;
    *(uint8_t*)0x7fff001fefbd = t391;
    *(uint8_t*)0x7fff001fefbc = t392;
    *(uint8_t*)0x7fff001fefbb = t393;
    *(uint8_t*)0x7fff001fefba = t394;
    *(uint8_t*)0x7fff001fefb9 = t395;
    *(uint64_t*)0x7fff001fefb8 = v8603;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8609;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t396;
    *(uint8_t*)0xc7ac146427047829 = t396;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t397;
    *(uint8_t*)0xc7ac146427047829 = t397;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t398;
    *(uint8_t*)0xc7ac146427047829 = t398;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t399;
    *(uint8_t*)0xc7ac146427047829 = t399;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t400;
    *(uint8_t*)0xc7ac146427047829 = t400;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t401;
    *(uint8_t*)0xc7ac146427047829 = t401;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t402;
    *(uint8_t*)0xc7ac146427047829 = t402;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t403;
    *(uint8_t*)0xc7ac146427047829 = t403;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t404;
    *(uint8_t*)0xc7ac146427047829 = t404;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t405;
    *(uint8_t*)0xc7ac146427047829 = t405;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t406;
    *(uint8_t*)0xc7ac146427047829 = t406;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t407;
    *(uint8_t*)0xc7ac146427047829 = t407;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t408;
    *(uint8_t*)0xc7ac146427047829 = t408;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t409;
    *(uint8_t*)0xc7ac146427047829 = t409;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t410;
    *(uint8_t*)0xc7ac146427047829 = t410;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t411;
    *(uint8_t*)0xc7ac146427047829 = t411;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t412;
    *(uint8_t*)0xc7ac146427047829 = t412;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t413;
    *(uint8_t*)0xc7ac146427047829 = t413;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t414;
    *(uint8_t*)0xc7ac146427047829 = t414;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t415;
    *(uint8_t*)0xc7ac146427047829 = t415;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t416;
    *(uint8_t*)0xc7ac146427047829 = t416;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t417;
    *(uint8_t*)0xc7ac146427047829 = t417;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t418;
    *(uint8_t*)0xc7ac146427047829 = t418;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t419;
    *(uint8_t*)0xc7ac146427047829 = t419;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t420;
    *(uint8_t*)0xc7ac146427047829 = t420;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t421;
    *(uint8_t*)0xc7ac146427047829 = t421;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t422;
    *(uint8_t*)0xc7ac146427047829 = t422;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t423;
    *(uint8_t*)0xc7ac146427047829 = t423;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t424;
    *(uint8_t*)0xc7ac146427047829 = t424;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t425;
    *(uint8_t*)0xc7ac146427047829 = t425;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t426;
    *(uint8_t*)0xc7ac146427047829 = t426;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t427;
    *(uint8_t*)0xc7ac146427047829 = t427;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t428;
    *(uint8_t*)0xc7ac146427047829 = t428;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t429;
    *(uint8_t*)0xc7ac146427047829 = t429;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t430;
    *(uint8_t*)0xc7ac146427047829 = t430;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t431;
    *(uint8_t*)0xc7ac146427047829 = t431;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t432;
    *(uint8_t*)0xc7ac146427047829 = t432;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t433;
    *(uint8_t*)0xc7ac146427047829 = t433;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t434;
    *(uint8_t*)0xc7ac146427047829 = t434;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t435;
    *(uint8_t*)0xc7ac146427047829 = t435;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t436;
    *(uint8_t*)0xc7ac146427047829 = t436;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t437;
    *(uint8_t*)0xc7ac146427047829 = t437;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t438;
    *(uint8_t*)0xc7ac146427047829 = t438;
```
