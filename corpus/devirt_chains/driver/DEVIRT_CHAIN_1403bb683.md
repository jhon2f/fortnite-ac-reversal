# Devirtualized pseudocode — chain driver_1403bb683

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb683` |
| seed | `0x7c6f9fe946b119a4` |
| insns_emulated | `3628` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ad5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 5981 |
| stmts after lifting | 2410 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 739 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.98 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048ad7
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3063)
    t2 = (v3073 + v3411)
    t3 = zext<?>(v4200)
    t4 = zext<?>(v4213)
    t5 = (v5180 ^ v5176)
    t6 = (v5182 * v5176)
    t7 = (v5193 >> 0x3c)
    t8 = (v5202 >> 0x20)
    t9 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t10 = (v5220 ^ v5218)
   t11 = (v5222 * v5218)
   t12 = (v5233 >> 0x3c)
   t13 = (v5242 >> 0x20)
   t14 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t15 = (v5211 ^ v5189)
   t16 = (v5258 * v5176)
   t17 = (v5251 ^ v5229)
   t18 = (v5269 * v5218)
   t19 = (v5276 ^ v5265)
   t20 = (v5287 ^ v5280)
   t21 = (v5298 ^ v5296)
   t22 = (v5300 * v5296)
   t23 = (v5311 >> 0x3c)
   t24 = (v5320 >> 0x20)
   t25 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t26 = (v5329 ^ v5307)
   t27 = (v5336 * v5296)
   t28 = (v5343 ^ v5265)
   t29 = (v5354 ^ v5347)
   t30 = (v5365 ^ v5363)
   t31 = (v5367 * v5363)
   t32 = (v5378 >> 0x3c)
   t33 = (v5387 >> 0x20)
   t34 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t35 = (v5356 | v5289)
   t36 = (v5396 ^ v5374)
   t37 = (v5410 * v5363)
   t38 = (v5417 ^ v5265)
   t39 = (v5428 ^ v5421)
   t40 = (v5430 | v5403)
   t41 = concat(0x0, ((v5470 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5476)
   t43 = (v5499 ^ v5497)
   t44 = (v5501 * v5497)
   t45 = (v5512 >> 0x3c)
   t46 = (v5521 >> 0x20)
   t47 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t48 = (v5530 ^ v5508)
   t49 = (v5537 * v5497)
   t50 = (v5544 ^ v5265)
   t51 = (v5574 - v5566)
   t52 = (v5584 + v5576)
   t53 = (v5586 * v5484)
   t54 = (v5634 + v5566)
   t55 = (v5815 - v5638)
   t56 = (v6032 - v5638)
   t57 = (v6034 - v5838)
   t58 = (v6050 + v6042)
   t59 = (v6062 ^ v6060)
   t60 = (v6064 * v6060)
   t61 = (v6075 >> 0x3c)
   t62 = (v6084 >> 0x20)
   t63 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t64 = (v6102 ^ v6100)
   t65 = (v6104 * v6100)
   t66 = (v6115 >> 0x3c)
   t67 = (v6124 >> 0x20)
   t68 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
   t69 = (v6093 ^ v6071)
   t70 = (v6140 * v6060)
   t71 = (v6133 ^ v6111)
   t72 = (v6151 * v6100)
   t73 = (v6158 ^ v6147)
   t74 = (v6169 ^ v6162)
   t75 = (v6180 ^ v6178)
   t76 = (v6182 * v6178)
   t77 = (v6193 >> 0x3c)
   t78 = (v6202 >> 0x20)
   t79 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t80 = (v6211 ^ v6189)
   t81 = (v6218 * v6178)
   t82 = (v6225 ^ v6147)
   t83 = (v6236 ^ v6229)
   t84 = (v6247 ^ v6245)
   t85 = (v6249 * v6245)
   t86 = (v6260 >> 0x3c)
   t87 = (v6269 >> 0x20)
   t88 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t89 = (v6238 | v6171)
   t90 = (v6278 ^ v6256)
   t91 = (v6292 * v6245)
   t92 = (v6299 ^ v6147)
   t93 = (v6310 ^ v6303)
   t94 = (v6334 + v5638)
   t95 = (v6344 - v6336)
   t96 = (v6312 | v6285)
   t97 = concat(0x0, ((v6376 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6382)
   t99 = (v6394 ^ v6392)
  t100 = (v6396 * v6392)
  t101 = (v6407 >> 0x3c)
  t102 = (v6416 >> 0x20)
  t103 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
  t104 = (v6425 ^ v6403)
  t105 = (v6432 * v6392)
  t106 = (v6439 ^ v6147)
  t107 = (v6443 - v5638)
  t108 = (v6450 - v5838)
  t109 = (v6466 - v6356)
  t110 = (v6482 + v6474)
  t111 = (v6336 + v2792)
  t112 = (v6492 + v6356)
  t113 = (v6508 + v6500)
  t114 = (v6484 * v6390)
  t115 = (v6510 + v6518)
  t116 = (v6556 - v6590)
  t117 = -(v6590)
  t118 = (v6662 * v6664)
  t119 = (v6654 - v6666)
  t120 = (v6608 - v6666)
  t121 = (v6666 + v6678)
  t122 = (v6682 - v6678)
  t123 = (v6714 - v6690)
  t124 = (v6706 + v6690)
  t125 = (v6390 | v6354)
  t126 = (v6736 * v6752)
  t127 = (v6744 + v6770)
  t128 = (v6834 - v6815)
  t129 = (v6836 + v6844)
  t130 = (v6846 - v6897)
  t131 = (v6899 * v6664)
  t132 = zext<?>(v6922)
  t133 = zext<?>(v6925)
  t134 = zext<?>(v6933)
  t135 = zext<?>(v6944)
  t136 = zext<?>(v6949)
  t137 = zext<?>(v6957)
  t138 = zext<?>(v6966)
  t139 = zext<?>(v6975)
  t140 = zext<?>(v6984)
  t141 = (v6992 >> 0x1d)
  t142 = (v7001 >> 0x1c)
  t143 = zext<?>(v7012)
  t144 = concat(0x0, ((v7029 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7054)
  t147 = zext<?>(v7065)
  t148 = zext<?>(v7070)
  t149 = zext<?>(v7079)
  t150 = (v7080 << 0x1d)
  t151 = (v6985 | v7090)
  t152 = zext<?>(v7104)
  t153 = zext<?>(v7112)
  t154 = (v7120 >> 0x3a)
  t155 = (v7003 >> 0x39)
  t156 = concat(extract<63:8>(v7129), (extract<7:0>(v7129) & 0x13))
  t157 = concat(extract<63:8>(v7055), ((v7148 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x1e9fcf, ((v7163 == 1) ? 0x1 : 0x0))
  t160 = concat(0x1e9fcf, (((v7163 == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0))))
  t161 = concat(0x0, (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7188)
  t163 = zext<?>(v7197)
  t164 = concat(extract<63:8>(v7198), ((v7211 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, ((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, (((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, ((((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7129) & 0x13)))
  t168 = concat(0x1e9fcf, ((((v7163 == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7122)))
  t169 = concat(0x1e9fcf, (((((v7163 == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7122)) - ((((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7129) & 0x13))))
  t170 = concat(0x1e9fcf, ((((((v7163 == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7122)) - ((((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7129) & 0x13))) + 0x9))
  t171 = zext<?>(v7262)
  t172 = (v7263 << 0x3a)
  t173 = (v7097 & v7272)
  t174 = (v7274 - v7281)
  t175 = (v7291 + v7265)
  t176 = (v7299 - v6893)
  t177 = (v7307 - v6918)
  t178 = (v7315 + v7323)
  t179 = (v7372 - v6918)
  t180 = (v7374 - v7368)
  t181 = (v7360 - v6918)
  t182 = (v7394 - v7368)
  t183 = (v7420 + v7410)
  t184 = (v7430 + v6918)
  t185 = (v7438 + v7368)
  t186 = (v7462 + v7454)
  t187 = (v7422 * v6752)
  t188 = (v7464 + v7472)
  t189 = (v7562 - v7555)
  t190 = (v7564 + v7572)
  t191 = (v7582 | v5018)
  t192 = (v7602 * v7574)
  t193 = (v7555 + v7609)
  t194 = -(v7790)
  t195 = (v7798 + v7806)
  t196 = (v7574 - v7609)
  t197 = (v7841 - v7860)
  t198 = (v7851 - v7790)
  t199 = (v7878 - v7860)
  t200 = (v7902 + v7894)
  t201 = (v7860 + v7790)
  t202 = (v7928 + v7920)
  t203 = (v7904 * v6752)
  t204 = (v7930 + v7938)
  t205 = (v8003 * v8011)
  t206 = (v7993 - v8013)
  t207 = (v8025 + v8017)
  t208 = (v8017 - v8035)
  t209 = (v8047 + v8039)
  t210 = (v8069 + v8061)
  t211 = (v8085 | v6390)
  t212 = (v8092 | v7584)
  t213 = (v8113 * v7963)
  t214 = (v8122 + v8126)
  t215 = (v8147 - v5048)
  t216 = (v8157 * v8011)
  t217 = (v8163 - v8159)
  t218 = (v8149 - v8159)
  t219 = (v8177 - v8173)
  t220 = (v8211 - v8159)
  t221 = (v8219 - v8173)
  t222 = (v8235 * v6752)
  t223 = (v8255 + v8159)
  t224 = (v8263 + v8173)
  t225 = (v8279 + v8243)
  t226 = (v8316 * v5477)
  t227 = (v8310 + v8324)
  t228 = (v8336 - v8328)
  t229 = (v8346 + v8338)
  t230 = (v8324 + v8312)
  t231 = (v8368 + v8360)
  t232 = (v8399 + v5548)
  t233 = (v8061 - v8081)
  t234 = (v8440 + v8432)
  t235 = (v8442 * v6390)
  t236 = (v8462 + v8013)
  t237 = (v8470 + v8035)
  t238 = (v8486 + v8081)
  t239 = (v8494 + v8450)
  t240 = (v8510 + v8502)
  t241 = (v8512 + v6533)
  t242 = (v8765 * v8763)
  t243 = (v8771 >> 0x20)
  t244 = (v8780 >> 0x3c)
  t245 = (v8773 >> (zext<64>(extract<7:0>(v8782)) & 0x3f))
  t246 = (v8789 ^ v8767)
  t247 = (v8796 * v8763)
  t248 = (v8803 ^ v8757)
  t249 = (v8814 * v8807)
  t250 = (v8820 ^ v8816)
  t251 = (v8822 * v8755)
  t252 = (v8833 * v8807)
  t253 = -(v8835)
  t254 = (v8851 * v8807)
  t255 = -(v8853)
  t256 = (v8869 * v8807)
  t257 = (v8875 ^ v8757)
  t258 = (v8877 ^ v8871)
  t259 = (v8759 * v8807)
  t260 = (v8911 - v8907)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2918)
  t346 = extract<55:48>(v2918)
  t347 = extract<47:40>(v2918)
  t348 = extract<39:32>(v2918)
  t349 = extract<31:24>(v2918)
  t350 = extract<23:16>(v2918)
  t351 = extract<15:8>(v2918)
  t352 = extract<63:56>(v2966)
  t353 = extract<55:48>(v2966)
  t354 = extract<47:40>(v2966)
  t355 = extract<39:32>(v2966)
  t356 = extract<31:24>(v2966)
  t357 = extract<23:16>(v2966)
  t358 = extract<15:8>(v2966)
  t359 = extract<63:56>(v2995)
  t360 = extract<55:48>(v2995)
  t361 = extract<47:40>(v2995)
  t362 = extract<39:32>(v2995)
  t363 = extract<31:24>(v2995)
  t364 = extract<23:16>(v2995)
  t365 = extract<15:8>(v2995)
  t366 = extract<63:56>(v3022)
  t367 = extract<55:48>(v3022)
  t368 = extract<47:40>(v3022)
  t369 = extract<39:32>(v3022)
  t370 = extract<31:24>(v3022)
  t371 = extract<23:16>(v3022)
  t372 = extract<15:8>(v3022)
  t373 = extract<63:56>(v3050)
  t374 = extract<55:48>(v3050)
  t375 = extract<47:40>(v3050)
  t376 = extract<39:32>(v3050)
  t377 = extract<31:24>(v3050)
  t378 = extract<23:16>(v3050)
  t379 = extract<15:8>(v3050)
  t380 = extract<31:0>(v2059)
  t381 = extract<63:56>(v3048)
  t382 = extract<55:48>(v3048)
  t383 = extract<47:40>(v3048)
  t384 = extract<39:32>(v3048)
  t385 = extract<31:24>(v3048)
  t386 = extract<23:16>(v3048)
  t387 = extract<15:8>(v3048)
  t388 = extract<63:56>(v3430)
  t389 = extract<55:48>(v3430)
  t390 = extract<47:40>(v3430)
  t391 = extract<39:32>(v3430)
  t392 = extract<31:24>(v3430)
  t393 = extract<23:16>(v3430)
  t394 = extract<15:8>(v3430)
  t395 = -(v3063)
  t396 = (v4200 + v3063)
  t397 = extract<31:24>(v4213)
  t398 = extract<23:16>(v4213)
  t399 = extract<15:8>(v4213)
  t400 = extract<7:0>(v4213)
  t401 = (extract<31:0>(v5474) & 0x1)
  t402 = extract<63:56>(v5477)
  t403 = extract<55:48>(v5477)
  t404 = extract<47:40>(v5477)
  t405 = extract<39:32>(v5477)
  t406 = extract<31:24>(v5476)
  t407 = extract<23:16>(v5476)
  t408 = extract<15:8>(v5476)
  t409 = extract<63:56>(v5548)
  t410 = extract<55:48>(v5548)
  t411 = extract<47:40>(v5548)
  t412 = extract<39:32>(v5548)
  t413 = extract<31:24>(v5548)
  t414 = extract<23:16>(v5548)
  t415 = extract<15:8>(v5548)
  t416 = (extract<31:0>(v6380) & 0x1)
  t417 = extract<63:56>(v6390)
  t418 = extract<55:48>(v6390)
  t419 = extract<47:40>(v6390)
  t420 = extract<39:32>(v6390)
  t421 = extract<31:24>(v6382)
  t422 = extract<23:16>(v6382)
  t423 = extract<15:8>(v6382)
  t424 = extract<63:56>(v6533)
  t425 = extract<55:48>(v6533)
  t426 = extract<47:40>(v6533)
  t427 = extract<39:32>(v6533)
  t428 = extract<31:24>(v6533)
  t429 = extract<23:16>(v6533)
  t430 = extract<15:8>(v6533)
  t431 = extract<63:56>(v6752)
  t432 = extract<55:48>(v6752)
  t433 = extract<47:40>(v6752)
  t434 = extract<39:32>(v6752)
  t435 = extract<31:24>(v6752)
  t436 = extract<23:16>(v6752)
  t437 = extract<15:8>(v6752)
  t438 = extract<63:56>(v6774)
  t439 = extract<55:48>(v6774)
  t440 = extract<47:40>(v6774)
  t441 = extract<39:32>(v6774)
  t442 = extract<31:24>(v6774)
  t443 = extract<23:16>(v6774)
  t444 = extract<15:8>(v6774)
  t445 = extract<63:56>(v6899)
  t446 = extract<55:48>(v6899)
  t447 = extract<47:40>(v6899)
  t448 = extract<39:32>(v6899)
  t449 = extract<31:24>(v6899)
  t450 = extract<23:16>(v6899)
  t451 = extract<15:8>(v6899)
  t452 = extract<31:0>(v5178)
  t453 = (v6922 & 0x4550c04)
  t454 = (v6925 + v6925)
  t455 = extract<31:0>((v5178 + v6942))
  t456 = (v6944 & 0x1fffffff)
  t457 = -(v6933)
  t458 = (v6957 + extract<31:0>(v5178))
  t459 = (v6966 + 0x14550c04)
  t460 = (v6975 & 0x1fffffff)
  t461 = (extract<31:0>(v7005) & 0x1d3f9fe9)
  t462 = (v6949 - 0x14550c04)
  t463 = (v6984 - v6949)
  t464 = (extract<31:0>(v6994) + extract<31:0>(v7035))
  t465 = extract<31:0>((v7055 + v7063))
  t466 = (v7065 - v7012)
  t467 = (v7070 - extract<31:0>(v7052))
  t468 = (v7065 & 0x1fffffff)
  t469 = (v7079 & 0x1fffffff)
  t470 = (v7054 & 0x1fffffff)
  t471 = (v7104 - 0x1e9fcff4)
  t472 = (v7112 - v7104)
  t473 = (v7012 + extract<31:0>(v7052))
  t474 = -(v7188)
  t475 = (v7197 & 0x1fffffff)
  t476 = ((((((v7163 == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & ((v7148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7122)) - ((((((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0) & ((v7211 == 1) ? 0x1 : 0x0)) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7129) & 0x13))) + 0x9)
  t477 = zext<?>(v7261)
  t478 = extract<63:56>(v7584)
  t479 = extract<55:48>(v7584)
  t480 = extract<47:40>(v7584)
  t481 = extract<39:32>(v7584)
  t482 = extract<31:24>(v7584)
  t483 = extract<23:16>(v7584)
  t484 = extract<15:8>(v7584)
  t485 = extract<63:56>(v7736)
  t486 = extract<55:48>(v7736)
  t487 = extract<47:40>(v7736)
  t488 = extract<39:32>(v7736)
  t489 = extract<31:24>(v7736)
  t490 = extract<23:16>(v7736)
  t491 = extract<15:8>(v7736)
  t492 = extract<63:56>(v7749)
  t493 = extract<55:48>(v7749)
  t494 = extract<47:40>(v7749)
  t495 = extract<39:32>(v7749)
  t496 = extract<31:24>(v7749)
  t497 = extract<23:16>(v7749)
  t498 = extract<15:8>(v7749)
  t499 = extract<63:56>(v7476)
  t500 = extract<55:48>(v7476)
  t501 = extract<47:40>(v7476)
  t502 = extract<39:32>(v7476)
  t503 = extract<31:24>(v7476)
  t504 = extract<23:16>(v7476)
  t505 = extract<15:8>(v7476)
  t506 = extract<63:56>(v7942)
  t507 = extract<55:48>(v7942)
  t508 = extract<47:40>(v7942)
  t509 = extract<39:32>(v7942)
  t510 = extract<31:24>(v7942)
  t511 = extract<23:16>(v7942)
  t512 = extract<15:8>(v7942)
  t513 = extract<63:56>(v8128)
  t514 = extract<55:48>(v8128)
  t515 = extract<47:40>(v8128)
  t516 = extract<39:32>(v8128)
  t517 = extract<31:24>(v8128)
  t518 = extract<23:16>(v8128)
  t519 = extract<15:8>(v8128)
  t520 = extract<63:56>(v8287)
  t521 = extract<55:48>(v8287)
  t522 = extract<47:40>(v8287)
  t523 = extract<39:32>(v8287)
  t524 = extract<31:24>(v8287)
  t525 = extract<23:16>(v8287)
  t526 = extract<15:8>(v8287)
  t527 = extract<63:56>(v8378)
  t528 = extract<55:48>(v8378)
  t529 = extract<47:40>(v8378)
  t530 = extract<39:32>(v8378)
  t531 = extract<31:24>(v8378)
  t532 = extract<23:16>(v8378)
  t533 = extract<15:8>(v8378)
  t534 = extract<63:56>(v8407)
  t535 = extract<55:48>(v8407)
  t536 = extract<47:40>(v8407)
  t537 = extract<39:32>(v8407)
  t538 = extract<31:24>(v8407)
  t539 = extract<23:16>(v8407)
  t540 = extract<15:8>(v8407)
  t541 = extract<63:56>(v8592)
  t542 = extract<55:48>(v8592)
  t543 = extract<47:40>(v8592)
  t544 = extract<39:32>(v8592)
  t545 = extract<31:24>(v8592)
  t546 = extract<23:16>(v8592)
  t547 = extract<15:8>(v8592)
  t548 = extract<63:56>(v8568)
  t549 = extract<55:48>(v8568)
  t550 = extract<47:40>(v8568)
  t551 = extract<39:32>(v8568)
  t552 = extract<31:24>(v8568)
  t553 = extract<23:16>(v8568)
  t554 = extract<15:8>(v8568)
  t555 = extract<63:56>(v8590)
  t556 = extract<55:48>(v8590)
  t557 = extract<47:40>(v8590)
  t558 = extract<39:32>(v8590)
  t559 = extract<31:24>(v8590)
  t560 = extract<23:16>(v8590)
  t561 = extract<15:8>(v8590)
  t562 = extract<63:56>(v8576)
  t563 = extract<55:48>(v8576)
  t564 = extract<47:40>(v8576)
  t565 = extract<39:32>(v8576)
  t566 = extract<31:24>(v8576)
  t567 = extract<23:16>(v8576)
  t568 = extract<15:8>(v8576)
  t569 = extract<63:56>(v8608)
  t570 = extract<55:48>(v8608)
  t571 = extract<47:40>(v8608)
  t572 = extract<39:32>(v8608)
  t573 = extract<31:24>(v8608)
  t574 = extract<23:16>(v8608)
  t575 = extract<15:8>(v8608)
  t576 = extract<63:56>(v8598)
  t577 = extract<55:48>(v8598)
  t578 = extract<47:40>(v8598)
  t579 = extract<39:32>(v8598)
  t580 = extract<31:24>(v8598)
  t581 = extract<23:16>(v8598)
  t582 = extract<15:8>(v8598)
  t583 = extract<63:56>(v8606)
  t584 = extract<55:48>(v8606)
  t585 = extract<47:40>(v8606)
  t586 = extract<39:32>(v8606)
  t587 = extract<31:24>(v8606)
  t588 = extract<23:16>(v8606)
  t589 = extract<15:8>(v8606)
  t590 = extract<63:56>(v8612)
  t591 = extract<55:48>(v8612)
  t592 = extract<47:40>(v8612)
  t593 = extract<39:32>(v8612)
  t594 = extract<31:24>(v8612)
  t595 = extract<23:16>(v8612)
  t596 = extract<15:8>(v8612)
  t597 = extract<7:0>(v8913)
  t598 = (0x2 * extract<7:0>(v8913))
  t599 = (0x3 * extract<7:0>(v8913))
  t600 = (0x4 * extract<7:0>(v8913))
  t601 = (0x5 * extract<7:0>(v8913))
  t602 = (0x6 * extract<7:0>(v8913))
  t603 = (0x7 * extract<7:0>(v8913))
  t604 = (0x8 * extract<7:0>(v8913))
  t605 = (0x9 * extract<7:0>(v8913))
  t606 = (0xa * extract<7:0>(v8913))
  t607 = (0xb * extract<7:0>(v8913))
  t608 = (0xc * extract<7:0>(v8913))
  t609 = (0xd * extract<7:0>(v8913))
  t610 = (0xe * extract<7:0>(v8913))
  t611 = (0xf * extract<7:0>(v8913))
  t612 = (0x10 * extract<7:0>(v8913))
  t613 = (0x11 * extract<7:0>(v8913))
  t614 = (0x12 * extract<7:0>(v8913))
  t615 = (0x13 * extract<7:0>(v8913))
  t616 = (0x14 * extract<7:0>(v8913))
  t617 = (0x15 * extract<7:0>(v8913))
  t618 = (0x16 * extract<7:0>(v8913))
  t619 = (0x17 * extract<7:0>(v8913))
  t620 = (0x18 * extract<7:0>(v8913))
  t621 = (0x19 * extract<7:0>(v8913))
  t622 = (0x1a * extract<7:0>(v8913))
  t623 = (0x1b * extract<7:0>(v8913))
  t624 = (0x1c * extract<7:0>(v8913))
  t625 = (0x1d * extract<7:0>(v8913))
  t626 = (0x1e * extract<7:0>(v8913))
  t627 = (0x1f * extract<7:0>(v8913))
  t628 = (0x20 * extract<7:0>(v8913))
  t629 = (0x21 * extract<7:0>(v8913))
  t630 = (0x22 * extract<7:0>(v8913))
  t631 = (0x23 * extract<7:0>(v8913))
  t632 = (0x24 * extract<7:0>(v8913))
  t633 = (0x25 * extract<7:0>(v8913))
  t634 = (0x26 * extract<7:0>(v8913))
  t635 = (0x27 * extract<7:0>(v8913))
  t636 = (0x28 * extract<7:0>(v8913))
  t637 = (0x29 * extract<7:0>(v8913))
  t638 = (0x2a * extract<7:0>(v8913))
  t639 = (0x2b * extract<7:0>(v8913))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181652: mov rax, qword ptr [r12]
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

    // 0x141daa7bf: imul rcx, rsi
    rcx = v2883;

    // 0x141daa7c3: mov r9, rsi
    r9 = v2837;

    // 0x141daa7d9: mov rbx, rsi
    rbx = v2914;

    // 0x141daa7dc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141daa805: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141daa814: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141daa823: imul rsi, rbx
    rsi = v2958;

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

    // 0x141daa8a9: imul rsi, r9
    rsi = v3119;

    // 0x141daa8d7: imul rdi, rbx
    rdi = v3158;

    // 0x141daa8f9: mov rax, r11
    rax = v3099;

    // 0x141daa910: mov rsi, r9
    rsi = v2895;

    // 0x141daa917: imul rcx, r9
    rcx = v3250;

    // 0x141daa941: mov rdi, rbx
    rdi = v2916;

    // 0x141daa948: imul rdx, rbx
    rdx = v3302;

    // 0x141daa998: add r8, rax
    r8 = t2;

    // 0x141daa9a2: imul rbx, rdi
    rbx = v3390;

    // 0x141daa9e1: imul r11, rsi
    r11 = v3512;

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

    // 0x141daab55: mov r10, qword ptr [rbp - 0x18]
    r10 = v3555;

    // 0x141daab59: imul r9, r10
    r9 = v3937;

    // 0x141daab83: mov r12, qword ptr [rbp - 0x10]
    r12 = v2916;

    // 0x141daab87: imul rcx, r12
    rcx = v3986;

    // 0x141daabac: imul rcx, r10
    rcx = v4043;

    // 0x141daabb0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3390;

    // 0x141daabba: imul rax, r12
    rax = v4057;

    // 0x141daabe3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3099;

    // 0x141daabf7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2895;

    // 0x141daabfb: imul rcx, rbx
    rcx = v4119;

    // 0x141daac25: imul rsi, r12
    rsi = v4160;

    // 0x141daac2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3035;

    // 0x141daac30: mov edx, dword ptr [rbp - 0x30]
    rdx = t1;

    // 0x141daac33: sub ecx, edx
    rcx = t3;

    // 0x141daac35: imul ecx, r12d
    rcx = t3;

    // 0x141daac39: add ecx, edx
    rcx = t4;

    // 0x141daac55: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x141daac59: mov rax, r8
    rax = v4240;

    // 0x141daac72: mov rsi, r12
    rsi = v4010;

    // 0x141daac78: imul rcx, rax
    rcx = v4254;

    // 0x141daac7c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141daaca3: imul rcx, rax
    rcx = v4316;

    // 0x141daacaa: mov r8, rdx
    r8 = v4279;

    // 0x141daacda: mov r12, rbx
    r12 = v4127;

    // 0x141daacdd: imul r9, rbx
    r9 = v4374;

    // 0x141daad01: mov rbx, r10
    rbx = v3953;

    // 0x141daad04: imul rcx, r10
    rcx = v4415;

    // 0x141daad2e: imul rdx, rsi
    rdx = v4456;

    // 0x141daad32: mov r10, rsi
    r10 = v4271;

    // 0x141daad52: mov r13, r14
    r13 = v2807;

    // 0x141daad65: imul rcx, r12
    rcx = v4524;

    // 0x141daad89: imul rdx, rbx
    rdx = v4563;

    // 0x141daadc0: imul rsi, r10
    rsi = v4602;

    // 0x141daadd1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3035;

    // 0x141daadd5: mov r8, r14
    r8 = v4650;

    // 0x141daadd8: xor r8, rsi
    r8 = v4648;

    // 0x141daaddf: mov rcx, r8
    rcx = v4661;

    // 0x141daade6: mov rdx, r8
    rdx = v4661;

    // 0x141daadfa: mov rbx, r14
    rbx = v4650;

    // 0x141daadfd: mov r15, r14
    r15 = v4650;

    // 0x141daae00: xor rbx, r10
    rbx = v4690;

    // 0x141daae07: mov rcx, rbx
    rcx = v4703;

    // 0x141daae0e: mov r14, rbx
    r14 = v4703;

    // 0x141daae40: mov r10, r15
    r10 = v4694;

    // 0x141daae43: xor r10, rsi
    r10 = v4770;

    // 0x141daae4a: mov rcx, r10
    rcx = v4781;

    // 0x141daae51: mov rbx, r10
    rbx = v4781;

    // 0x141daae85: mov r10, r15
    r10 = v4694;

    // 0x141daae88: mov r14, r15
    r14 = v4694;

    // 0x141daae8b: xor r10, r8
    r10 = v4853;

    // 0x141daae92: mov rcx, r10
    rcx = v4866;

    // 0x141daae99: mov rbx, r10
    rbx = v4866;

    // 0x141daaed2: mov rsi, rcx
    rsi = v4931;

    // 0x141daaed5: mov rbx, rcx
    rbx = v4931;

    // 0x141daaef1: mov r10, qword ptr [rbp - 8]
    r10 = v3353;

    // 0x141daaef5: add r10, rsi
    r10 = v4966;

    // 0x141daaef8: mov r8, rsi
    r8 = v4953;

    // 0x141daaf18: mov r15, r13
    r15 = v4512;

    // 0x141daaf1e: imul rsi, rcx
    rsi = v4999;

    // 0x141daaf22: mov r13, rcx
    r13 = v5018;

    // 0x141daaf30: lea rcx, [r8 + rsi]
    rcx = v5020;

    // 0x141daaf3b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3411;

    // 0x141daaf4f: add rsi, qword ptr [rcx + rdi]
    rsi = v5063;

    // 0x141daaf64: mov rdi, r14
    rdi = v4857;

    // 0x141daaf67: xor rdi, rsi
    rdi = v5092;

    // 0x141daaf6e: mov rcx, rdi
    rcx = v5103;

    // 0x141daaf75: mov r8, rdi
    r8 = v5103;

    // 0x141daaf97: mov r10, r8
    r10 = v5156;

    // 0x141daafab: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x141daafb2: mov rsi, r14
    rsi = v5178;

    // 0x141daafb5: xor rsi, rdx
    rsi = t5;

    // 0x141daafb8: imul rsi, rdx
    rsi = t6;

    // 0x141daafbc: mov rcx, rsi
    rcx = v5189;

    // 0x141daafbf: shr rcx, 0x3c
    rcx = t7;

    // 0x141daafc3: mov rax, rsi
    rax = v5189;

    // 0x141daafc6: shr rax, 0x20
    rax = t8;

    // 0x141daafca: shr rax, cl
    rax = t9;

    // 0x141daafd7: mov r8, r14
    r8 = v5178;

    // 0x141daafda: xor r8, rdi
    r8 = t10;

    // 0x141daafdd: imul r8, rdi
    r8 = t11;

    // 0x141daafe1: mov rcx, r8
    rcx = v5229;

    // 0x141daafe4: shr rcx, 0x3c
    rcx = t12;

    // 0x141daafe8: mov r9, r8
    r9 = v5229;

    // 0x141daafeb: shr r9, 0x20
    r9 = t13;

    // 0x141daafef: shr r9, cl
    r9 = t14;

    // 0x141daaff2: xor rax, rsi
    rax = t15;

    // 0x141daaff5: imul rax, rdx
    rax = t16;

    // 0x141daaff9: xor r9, r8
    r9 = t17;

    // 0x141daaffc: imul r9, rdi
    r9 = t18;

    // 0x141dab000: xor r9, rax
    r9 = t19;

    // 0x141dab00d: xor rdx, r9
    rdx = t20;

    // 0x141dab01a: mov rdi, r14
    rdi = v5178;

    // 0x141dab01d: xor rdi, rsi
    rdi = t21;

    // 0x141dab020: imul rdi, rsi
    rdi = t22;

    // 0x141dab024: mov rcx, rdi
    rcx = v5307;

    // 0x141dab027: shr rcx, 0x3c
    rcx = t23;

    // 0x141dab02b: mov r8, rdi
    r8 = v5307;

    // 0x141dab02e: shr r8, 0x20
    r8 = t24;

    // 0x141dab032: shr r8, cl
    r8 = t25;

    // 0x141dab035: xor r8, rdi
    r8 = t26;

    // 0x141dab038: imul r8, rsi
    r8 = t27;

    // 0x141dab03c: xor r8, rax
    r8 = t28;

    // 0x141dab049: xor rsi, r8
    rsi = t29;

    // 0x141dab056: mov r8, r14
    r8 = v5178;

    // 0x141dab059: xor r8, rdi
    r8 = t30;

    // 0x141dab05c: imul r8, rdi
    r8 = t31;

    // 0x141dab060: mov rcx, r8
    rcx = v5374;

    // 0x141dab063: shr rcx, 0x3c
    rcx = t32;

    // 0x141dab067: mov r9, r8
    r9 = v5374;

    // 0x141dab06a: shr r9, 0x20
    r9 = t33;

    // 0x141dab06e: shr r9, cl
    r9 = t34;

    // 0x141dab071: or rsi, rdx
    rsi = t35;

    // 0x141dab074: xor r9, r8
    r9 = t36;

    // 0x141dab077: imul r9, rdi
    r9 = t37;

    // 0x141dab07b: xor r9, rax
    r9 = t38;

    // 0x141dab088: xor rcx, r9
    rcx = t39;

    // 0x141dab0a6: sub rdx, rdi
    rdx = v5451;

    // 0x141dab0a9: imul rdx, r13
    rdx = v5453;

    // 0x141dab0ad: or rcx, rsi
    rcx = t40;

    // 0x141dab0b5: sete cl
    rcx = t41;

    // 0x141dab0b8: and ecx, r12d
    rcx = t42;

    // 0x141dab0bb: mov r10, rcx
    r10 = v5477;

    // 0x141dab0cc: mov r8, r14
    r8 = v5178;

    // 0x141dab0cf: xor r8, rsi
    r8 = t43;

    // 0x141dab0d2: imul r8, rsi
    r8 = t44;

    // 0x141dab0d6: mov rcx, r8
    rcx = v5508;

    // 0x141dab0d9: shr rcx, 0x3c
    rcx = t45;

    // 0x141dab0dd: mov r9, r8
    r9 = v5508;

    // 0x141dab0e0: shr r9, 0x20
    r9 = t46;

    // 0x141dab0e4: shr r9, cl
    r9 = t47;

    // 0x141dab0e7: xor r9, r8
    r9 = t48;

    // 0x141dab0ea: imul r9, rsi
    r9 = t49;

    // 0x141dab0ee: xor r9, rax
    r9 = t50;

    // 0x141dab0f8: add rdx, rdi
    rdx = v5461;

    // 0x141dab0fb: mov rcx, r9
    rcx = v5548;

    // 0x141dab0fe: sub rcx, rdx
    rcx = t51;

    // 0x141dab10b: add rax, rcx
    rax = t52;

    // 0x141dab118: mov r8, r11
    r8 = v4925;

    // 0x141dab11b: xor r8, rsi
    r8 = v5594;

    // 0x141dab122: mov rcx, r8
    rcx = v5605;

    // 0x141dab129: mov rdi, r8
    rdi = v5605;

    // 0x141dab133: imul rax, r10
    rax = t53;

    // 0x141dab137: add rax, rdx
    rax = t54;

    // 0x141dab141: mov rdx, r11
    rdx = v4925;

    // 0x141dab14e: xor rdx, r8
    rdx = v5659;

    // 0x141dab155: mov rcx, rdx
    rcx = v5668;

    // 0x141dab15c: mov rsi, rdx
    rsi = v5668;

    // 0x141dab163: shr rsi, cl
    rsi = v5683;

    // 0x141dab170: mov rdx, r11
    rdx = v4925;

    // 0x141dab17d: xor rdx, r8
    rdx = v5717;

    // 0x141dab184: mov rcx, rdx
    rcx = v5726;

    // 0x141dab18b: mov r9, rdx
    r9 = v5726;

    // 0x141dab1bc: mov r12, r15
    r12 = v5016;

    // 0x141dab1c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3555;

    // 0x141dab1d4: sub rdx, rax
    rdx = t55;

    // 0x141dab1df: imul rdx, r8
    rdx = v5817;

    // 0x141dab1ec: mov rdi, r11
    rdi = v4925;

    // 0x141dab1fd: xor rdi, r8
    rdi = v5871;

    // 0x141dab204: mov rcx, rdi
    rcx = v5880;

    // 0x141dab20b: mov r9, rdi
    r9 = v5880;

    // 0x141dab23a: mov r15, rdi
    r15 = v5943;

    // 0x141dab241: mov rdi, r11
    rdi = v4925;

    // 0x141dab24e: xor rdi, r8
    rdi = v5965;

    // 0x141dab255: mov rcx, rdi
    rcx = v5974;

    // 0x141dab25c: mov r9, rdi
    r9 = v5974;

    // 0x141dab277: mov rcx, r9
    rcx = v6014;

    // 0x141dab27a: sub rcx, rax
    rcx = t56;

    // 0x141dab27d: sub rcx, rdx
    rcx = t57;

    // 0x141dab28a: add rsi, rcx
    rsi = t58;

    // 0x141dab297: mov r9, r14
    r9 = v5178;

    // 0x141dab29a: xor r9, r8
    r9 = t59;

    // 0x141dab29d: imul r9, r8
    r9 = t60;

    // 0x141dab2a1: mov rcx, r9
    rcx = v6071;

    // 0x141dab2a4: shr rcx, 0x3c
    rcx = t61;

    // 0x141dab2a8: mov rdi, r9
    rdi = v6071;

    // 0x141dab2ab: shr rdi, 0x20
    rdi = t62;

    // 0x141dab2af: shr rdi, cl
    rdi = t63;

    // 0x141dab2bc: mov r11, r14
    r11 = v5178;

    // 0x141dab2bf: xor r11, r10
    r11 = t64;

    // 0x141dab2c2: imul r11, r10
    r11 = t65;

    // 0x141dab2c6: mov rcx, r11
    rcx = v6111;

    // 0x141dab2c9: shr rcx, 0x3c
    rcx = t66;

    // 0x141dab2cd: mov rbx, r11
    rbx = v6111;

    // 0x141dab2d0: shr rbx, 0x20
    rbx = t67;

    // 0x141dab2d4: shr rbx, cl
    rbx = t68;

    // 0x141dab2d7: xor rdi, r9
    rdi = t69;

    // 0x141dab2da: imul rdi, r8
    rdi = t70;

    // 0x141dab2de: xor rbx, r11
    rbx = t71;

    // 0x141dab2e1: imul rbx, r10
    rbx = t72;

    // 0x141dab2e5: xor rbx, rdi
    rbx = t73;

    // 0x141dab2f2: xor r8, rbx
    r8 = t74;

    // 0x141dab2ff: mov r10, r14
    r10 = v5178;

    // 0x141dab302: xor r10, r9
    r10 = t75;

    // 0x141dab305: imul r10, r9
    r10 = t76;

    // 0x141dab309: mov rcx, r10
    rcx = v6189;

    // 0x141dab30c: shr rcx, 0x3c
    rcx = t77;

    // 0x141dab310: mov r11, r10
    r11 = v6189;

    // 0x141dab313: shr r11, 0x20
    r11 = t78;

    // 0x141dab317: shr r11, cl
    r11 = t79;

    // 0x141dab31a: xor r11, r10
    r11 = t80;

    // 0x141dab31d: imul r11, r9
    r11 = t81;

    // 0x141dab321: xor r11, rdi
    r11 = t82;

    // 0x141dab32e: xor r9, r11
    r9 = t83;

    // 0x141dab33b: mov r11, r14
    r11 = v5178;

    // 0x141dab33e: xor r11, r10
    r11 = t84;

    // 0x141dab341: imul r11, r10
    r11 = t85;

    // 0x141dab345: mov rcx, r11
    rcx = v6256;

    // 0x141dab348: shr rcx, 0x3c
    rcx = t86;

    // 0x141dab34c: mov rbx, r11
    rbx = v6256;

    // 0x141dab34f: shr rbx, 0x20
    rbx = t87;

    // 0x141dab353: shr rbx, cl
    rbx = t88;

    // 0x141dab356: or r9, r8
    r9 = t89;

    // 0x141dab359: xor rbx, r11
    rbx = t90;

    // 0x141dab35c: imul rbx, r10
    rbx = t91;

    // 0x141dab360: xor rbx, rdi
    rbx = t92;

    // 0x141dab36d: xor rcx, rbx
    rcx = t93;

    // 0x141dab377: mov r11, qword ptr [rbp - 0x10]
    r11 = v2916;

    // 0x141dab37e: lea r8, [rdx + rsi]
    r8 = v5838;

    // 0x141dab382: add r8, rax
    r8 = t94;

    // 0x141dab38f: sub r10, r8
    r10 = t95;

    // 0x141dab396: imul r10, r15
    r10 = v6346;

    // 0x141dab3a1: or rcx, r9
    rcx = t96;

    // 0x141dab3a9: sete cl
    rcx = t97;

    // 0x141dab3ac: and ecx, r11d
    rcx = t98;

    // 0x141dab3af: mov r12, rcx
    r12 = v6383;

    // 0x141dab3bc: mov r11, r14
    r11 = v5178;

    // 0x141dab3bf: xor r11, r9
    r11 = t99;

    // 0x141dab3c2: imul r11, r9
    r11 = t100;

    // 0x141dab3c6: mov rcx, r11
    rcx = v6403;

    // 0x141dab3c9: shr rcx, 0x3c
    rcx = t101;

    // 0x141dab3cd: mov rbx, r11
    rbx = v6403;

    // 0x141dab3d0: shr rbx, 0x20
    rbx = t102;

    // 0x141dab3d4: shr rbx, cl
    rbx = t103;

    // 0x141dab3d7: xor rbx, r11
    rbx = t104;

    // 0x141dab3da: imul rbx, r9
    rbx = t105;

    // 0x141dab3de: xor rbx, rdi
    rbx = t106;

    // 0x141dab3e1: sub rbx, rax
    rbx = t107;

    // 0x141dab3e4: sub rbx, rdx
    rbx = t108;

    // 0x141dab3e7: sub rbx, rsi
    rbx = v6458;

    // 0x141dab3ea: sub rbx, r10
    rbx = t109;

    // 0x141dab3f7: add rax, rbx
    rax = t110;

    // 0x141dab3fa: add r8, qword ptr [rbp - 0xb0]
    r8 = t111;

    // 0x141dab401: add r8, r10
    r8 = t112;

    // 0x141dab40e: add rcx, r8
    rcx = t113;

    // 0x141dab411: imul rax, r12
    rax = t114;

    // 0x141dab419: add rcx, rax
    rcx = t115;

    // 0x141dab420: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2918;

    // 0x141dab424: mov r8, qword ptr [rbp - 0x68]
    r8 = v3077;

    // 0x141dab428: sub rdi, r8
    rdi = v6552;

    // 0x141dab42b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4931;

    // 0x141dab42f: mov rax, r11
    rax = v6564;

    // 0x141dab43a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3050;

    // 0x141dab43e: sub rcx, rdx
    rcx = v6574;

    // 0x141dab441: mov r13, qword ptr [rbp - 0x30]
    r13 = v5018;

    // 0x141dab445: imul rcx, r13
    rcx = v6576;

    // 0x141dab449: add rax, rcx
    rax = v6586;

    // 0x141dab44c: mov r9, rcx
    r9 = v6586;

    // 0x141dab44f: sub rdi, rax
    rdi = t116;

    // 0x141dab452: neg rax
    rax = t117;

    // 0x141dab455: mov r10, qword ptr [rbp - 0x80]
    r10 = v5016;

    // 0x141dab462: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4925;

    // 0x141dab469: mov rcx, rax
    rcx = v6608;

    // 0x141dab46c: sub rcx, r8
    rcx = v6644;

    // 0x141dab46f: add rcx, rsi
    rcx = v6646;

    // 0x141dab472: mov rsi, rdi
    rsi = v6600;

    // 0x141dab475: mov r8, qword ptr [rbp - 8]
    r8 = v5477;

    // 0x141dab479: imul rsi, r8
    rsi = t118;

    // 0x141dab47d: sub rcx, rsi
    rcx = t119;

    // 0x141dab480: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6670;

    // 0x141dab485: sub rax, rsi
    rax = t120;

    // 0x141dab488: add rsi, rcx
    rsi = t121;

    // 0x141dab48b: sub rax, rcx
    rax = t122;

    // 0x141dab48e: add r9, rdx
    r9 = v6598;

    // 0x141dab491: mov rcx, rdi
    rcx = v6600;

    // 0x141dab494: sub rcx, rsi
    rcx = t123;

    // 0x141dab497: add r9, rsi
    r9 = t124;

    // 0x141dab49f: sub rax, rcx
    rax = v6698;

    // 0x141dab4a2: add r9, rcx
    r9 = v6724;

    // 0x141dab4a5: or r12, r15
    r12 = t125;

    // 0x141dab4ac: imul rax, r12
    rax = t126;

    // 0x141dab4b0: add r9, rax
    r9 = t127;

    // 0x141dab4c8: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dab4d3: mov r15, qword ptr [rbp - 0x38]
    r15 = v2966;

    // 0x141dab4d7: sub r15, rdx
    r15 = t128;

    // 0x141dab4e4: add r15, rax
    r15 = t129;

    // 0x141dab4fb: sub rax, r11
    rax = v6867;

    // 0x141dab50b: imul rbx, r13
    rbx = v6885;

    // 0x141dab50f: lea r10, [r11 + rbx]
    r10 = v6893;

    // 0x141dab513: sub r15, r10
    r15 = t130;

    // 0x141dab51a: imul r15, r8
    r15 = t131;

    // 0x141dab51e: mov eax, r14d
    rax = t132;

    // 0x141dab521: and eax, 0x4550c04
    rax = t133;

    // 0x141dab526: add eax, eax
    rax = t134;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    r8 = t135;

    // 0x141dab537: and r8d, r12d
    r8 = t136;

    // 0x141dab53a: neg eax
    rax = t137;

    // 0x141dab53c: add eax, r14d
    rax = t138;

    // 0x141dab53f: add eax, 0x14550c04
    rax = t139;

    // 0x141dab544: and eax, r12d
    rax = t140;

    // 0x141dab547: mov rdx, r14
    rdx = v5178;

    // 0x141dab54a: shr rdx, 0x1d
    rdx = t141;

    // 0x141dab54e: mov rcx, r14
    rcx = v5178;

    // 0x141dab551: mov r9, r14
    r9 = v5178;

    // 0x141dab554: shr rcx, 0x1c
    rcx = t142;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    rcx = t143;

    // 0x141dab563: setb sil
    rsi = t144;

    // 0x141dab56d: seta r13b
    r13 = t145;

    // 0x141dab571: add edx, esi
    rdx = t146;

    // 0x141dab578: lea r8d, [rdx + rdi]
    r8 = t147;

    // 0x141dab57c: mov edi, r8d
    rdi = t147;

    // 0x141dab57f: sub r8d, ecx
    r8 = t148;

    // 0x141dab582: sub r8d, r13d
    r8 = t149;

    // 0x141dab585: mov r14d, r8d
    r14 = t149;

    // 0x141dab588: shl r8, 0x1d
    r8 = t150;

    // 0x141dab58c: or rax, r8
    rax = t151;

    // 0x141dab58f: and edi, r12d
    rdi = t152;

    // 0x141dab592: and r14d, r12d
    r14 = t153;

    // 0x141dab595: mov r8, r9
    r8 = v7003;

    // 0x141dab598: shr r8, 0x3a
    r8 = t154;

    // 0x141dab59c: shr r9, 0x39
    r9 = t155;

    // 0x141dab5a0: and r9b, 0x13
    r9 = t156;

    // 0x141dab5aa: sete dl
    rdx = t157;

    // 0x141dab5ad: and sil, dl
    rsi = t158;

    // 0x141dab5b7: setb dl
    rdx = t159;

    // 0x141dab5ba: or dl, sil
    rdx = t160;

    // 0x141dab5c0: seta sil
    rsi = t161;

    // 0x141dab5c4: add ecx, r13d
    rcx = t162;

    // 0x141dab5c7: neg ecx
    rcx = t163;

    // 0x141dab5cf: sete cl
    rcx = t164;

    // 0x141dab5d2: and r13b, cl
    r13 = t165;

    // 0x141dab5d5: or r13b, sil
    r13 = t166;

    // 0x141dab5d8: add r13b, r9b
    r13 = t167;

    // 0x141dab5db: add dl, r8b
    rdx = t168;

    // 0x141dab5de: sub dl, r13b
    rdx = t169;

    // 0x141dab5e1: add dl, 9
    rdx = t170;

    // 0x141dab5e4: movzx ecx, dl
    rcx = t171;

    // 0x141dab5e7: shl rcx, 0x3a
    rcx = t172;

    // 0x141dab5f5: and rax, rdx
    rax = t173;

    // 0x141dab5f8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6815;

    // 0x141dab5fc: sub rax, rdi
    rax = t174;

    // 0x141dab5ff: sub rax, r11
    rax = v7283;

    // 0x141dab602: add rax, rcx
    rax = t175;

    // 0x141dab605: sub rax, rbx
    rax = t176;

    // 0x141dab608: sub rax, r15
    rax = t177;

    // 0x141dab615: add rax, rcx
    rax = t178;

    // 0x141dab618: add r11, qword ptr [rbp - 0x70]
    r11 = v6795;

    // 0x141dab626: mov r13, qword ptr [rbp - 0x80]
    r13 = v5016;

    // 0x141dab633: imul rax, qword ptr [rbp - 0x28]
    rax = v7325;

    // 0x141dab638: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6899;

    // 0x141dab63c: sub rdx, r15
    rdx = t179;

    // 0x141dab63f: sub rdx, rax
    rdx = t180;

    // 0x141dab647: sub rcx, r15
    rcx = t181;

    // 0x141dab64a: sub rcx, rax
    rcx = t182;

    // 0x141dab64d: sub rcx, rdx
    rcx = v7402;

    // 0x141dab650: mov rsi, rdx
    rsi = v7390;

    // 0x141dab65d: add rdx, rcx
    rdx = t183;

    // 0x141dab663: add r10, r15
    r10 = t184;

    // 0x141dab666: add r10, rax
    r10 = t185;

    // 0x141dab669: add r10, rsi
    r10 = v7446;

    // 0x141dab676: add r11, r10
    r11 = t186;

    // 0x141dab679: imul rdx, qword ptr [rbp - 0x10]
    rdx = t187;

    // 0x141dab67e: add r11, rdx
    r11 = t188;

    // 0x141dab681: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4925;

    // 0x141dab685: mov rsi, rdx
    rsi = v7484;

    // 0x141dab6aa: or rax, rcx
    rax = v7524;

    // 0x141dab6ad: mov rcx, rdx
    rcx = v7484;

    // 0x141dab6c3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3022;

    // 0x141dab6ca: sub rcx, rdi
    rcx = t189;

    // 0x141dab6d7: add rcx, rdx
    rcx = t190;

    // 0x141dab6da: mov rdx, qword ptr [rbp - 8]
    rdx = v5477;

    // 0x141dab6de: or rdx, qword ptr [rbp - 0x30]
    rdx = t191;

    // 0x141dab6e6: or rdx, qword ptr [rbp - 0x20]
    rdx = v7584;

    // 0x141dab6ea: imul rdx, rcx
    rdx = t192;

    // 0x141dab735: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x141dab73c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6533;

    // 0x141dab743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6774;

    // 0x141dab75f: add rdi, rdx
    rdi = t193;

    // 0x141dab762: sub rax, rdi
    rax = t194;

    // 0x141dab76f: add rax, rsi
    rax = t195;

    // 0x141dab77b: add rax, rsi
    rax = v7808;

    // 0x141dab77e: sub rcx, rdx
    rcx = t196;

    // 0x141dab78e: mov r15, qword ptr [rbp - 0x28]
    r15 = v5825;

    // 0x141dab792: imul rax, r15
    rax = v7833;

    // 0x141dab796: sub rcx, rax
    rcx = t197;

    // 0x141dab799: mov r13, qword ptr [rbp - 0x18]
    r13 = v5943;

    // 0x141dab7a1: sub rdx, rdi
    rdx = t198;

    // 0x141dab7a4: sub rdx, rax
    rdx = t199;

    // 0x141dab7a7: sub rdx, rcx
    rdx = v7886;

    // 0x141dab7b4: add rsi, rdx
    rsi = t200;

    // 0x141dab7b7: add rax, rdi
    rax = t201;

    // 0x141dab7ba: add rax, rcx
    rax = v7912;

    // 0x141dab7c7: add rcx, rax
    rcx = t202;

    // 0x141dab7ca: imul rsi, qword ptr [rbp - 0x10]
    rsi = t203;

    // 0x141dab7cf: add rcx, rsi
    rcx = t204;

    // 0x141dab7d9: mov r11, qword ptr [rbp - 0x90]
    r11 = v3411;

    // 0x141dab7e0: add r11, qword ptr [rbp - 0x58]
    r11 = v7961;

    // 0x141dab7ee: mov r14, qword ptr [rbp - 0x20]
    r14 = v4931;

    // 0x141dab800: add r12, rcx
    r12 = v7979;

    // 0x141dab803: imul r12, qword ptr [rbp - 0x30]
    r12 = v7981;

    // 0x141dab818: mov rax, qword ptr [rbp - 8]
    rax = v5477;

    // 0x141dab81c: imul rdx, rax
    rdx = t205;

    // 0x141dab820: sub rcx, rdx
    rcx = t206;

    // 0x141dab82d: add rsi, rcx
    rsi = t207;

    // 0x141dab830: imul rsi, r15
    rsi = v8027;

    // 0x141dab834: sub rcx, rsi
    rcx = t208;

    // 0x141dab841: add rdi, rcx
    rdi = t209;

    // 0x141dab848: sub rcx, rdi
    rcx = v8039;

    // 0x141dab855: add r10, rcx
    r10 = t210;

    // 0x141dab858: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6354;

    // 0x141dab85f: imul r10, r9
    r10 = v8071;

    // 0x141dab863: or r9, r15
    r9 = v8079;

    // 0x141dab866: or r9, qword ptr [rbp - 0x48]
    r9 = t211;

    // 0x141dab86a: or r9, qword ptr [rbp - 0x38]
    r9 = t212;

    // 0x141dab86e: or r9, r14
    r9 = v8099;

    // 0x141dab871: or r9, r13
    r9 = v8106;

    // 0x141dab874: mov r14, r13
    r14 = v7872;

    // 0x141dab877: imul r9, r11
    r9 = t213;

    // 0x141dab87b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3455;

    // 0x141dab882: add r9, rbx
    r9 = t214;

    // 0x141dab88c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3430;

    // 0x141dab893: sub r9, qword ptr [rbp - 0xe8]
    r9 = t215;

    // 0x141dab89a: mov r8, r9
    r8 = v8149;

    // 0x141dab89d: imul r8, rax
    r8 = t216;

    // 0x141dab8a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5073;

    // 0x141dab8a8: sub r13, r8
    r13 = t217;

    // 0x141dab8ab: imul r13, r15
    r13 = v8165;

    // 0x141dab8af: sub r9, r8
    r9 = t218;

    // 0x141dab8b2: sub r9, r13
    r9 = t219;

    // 0x141dab8b9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3390;

    // 0x141dab8c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v5020;

    // 0x141dab8ca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4953;

    // 0x141dab8d1: sub r11, r15
    r11 = v8201;

    // 0x141dab8d4: sub r11, r8
    r11 = t220;

    // 0x141dab8d7: sub r11, r13
    r11 = t221;

    // 0x141dab8da: sub r11, r9
    r11 = v8227;

    // 0x141dab8dd: imul r11, qword ptr [rbp - 0x10]
    r11 = t222;

    // 0x141dab8e2: add r15, rbx
    r15 = v8126;

    // 0x141dab8e8: add r15, r8
    r15 = t223;

    // 0x141dab8eb: add r15, r13
    r15 = t224;

    // 0x141dab8ee: add r15, r9
    r15 = v8271;

    // 0x141dab8f1: add r15, r11
    r15 = t225;

    // 0x141dab8f4: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141dab902: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x141dab909: mov rax, qword ptr [rbp - 0xd8]
    rax = v5156;

    // 0x141dab921: imul r9, qword ptr [rbp - 8]
    r9 = t226;

    // 0x141dab926: add rax, r9
    rax = t227;

    // 0x141dab929: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6014;

    // 0x141dab930: sub r15, rax
    r15 = t228;

    // 0x141dab93d: add r11, r15
    r11 = t229;

    // 0x141dab944: add r9, r8
    r9 = t230;

    // 0x141dab951: add r8, r9
    r8 = t231;

    // 0x141dab954: add r8, r11
    r8 = v8370;

    // 0x141dab96b: add r8, qword ptr [rbp - 0xd0]
    r8 = t232;

    // 0x141dab988: sub rcx, r10
    rcx = t233;

    // 0x141dab995: add r9, rcx
    r9 = t234;

    // 0x141dab998: imul r9, qword ptr [rbp - 0x48]
    r9 = t235;

    // 0x141dab99d: add r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x141dab9a4: add r8, rdx
    r8 = t236;

    // 0x141dab9a7: add r8, rsi
    r8 = t237;

    // 0x141dab9aa: add r8, rdi
    r8 = v8478;

    // 0x141dab9ad: add r8, r10
    r8 = t238;

    // 0x141dab9b0: add r8, r9
    r8 = t239;

    // 0x141dab9bd: add rax, r8
    rax = t240;

    // 0x141dab9c0: add rax, qword ptr [rbp - 0x50]
    rax = t241;

    // 0x141dab9c4: mov r12, r13
    r12 = v8295;

    // 0x141dab9ce: pop rbp
    rbp = v2057;

    // 0x1404837b1: mov rsp, r12
    rsp = v8528;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7749;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7476;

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
    r9 = v7942;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8128;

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
    rdx = v8287;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8586;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8562;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8556;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t4;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3048;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8757;

    // 0x1401c0827: imul r8, rdx
    r8 = t242;

    // 0x1401c082b: mov r13, r8
    r13 = v8767;

    // 0x1401c082e: shr r13, 0x20
    r13 = t243;

    // 0x1401c0832: mov rcx, r8
    rcx = v8767;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t244;

    // 0x1401c0839: shr r13, cl
    r13 = t245;

    // 0x1401c083c: xor r13, r8
    r13 = t246;

    // 0x1401c083f: imul r13, rdx
    r13 = t247;

    // 0x1401c0843: xor r13, rbx
    r13 = t248;

    // 0x1401c0850: imul rcx, r13
    rcx = t249;

    // 0x1401c085e: xor r14, rcx
    r14 = t250;

    // 0x1401c0861: imul r14, rax
    r14 = t251;

    // 0x1401c086f: imul rax, r13
    rax = t252;

    // 0x1401c087a: neg rax
    rax = t253;

    // 0x1401c088b: imul rax, r13
    rax = t254;

    // 0x1401c0896: neg rax
    rax = t255;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t256;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t257;

    // 0x1401c08b8: xor rbp, rax
    rbp = t258;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8849;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t259;

    // 0x1401c08d0: sub rax, r12
    rax = t260;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8884;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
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
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403bb69a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181663: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181674: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141daa752: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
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
    *(bytes<0>*)<sym> = 0x6965894cf7a167be;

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
    *(bytes<0>*)<sym> = 0x5ff9321e0186322;

    // 0x141daa7e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t345;
    *(uint8_t*)0x7fff001fedc6 = t346;
    *(uint8_t*)0x7fff001fedc5 = t347;
    *(uint8_t*)0x7fff001fedc4 = t348;
    *(uint8_t*)0x7fff001fedc3 = t349;
    *(uint8_t*)0x7fff001fedc2 = t350;
    *(uint8_t*)0x7fff001fedc1 = t351;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x141daa80a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x141daa81c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x141daa83a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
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
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v3050;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t380;

    // 0x141daa869: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint32_t*)0x7fff001fee00 = v3063;

    // 0x141daa882: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x141daa8d0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3020;

    // 0x141daa8e8: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff03f = t381;
    *(uint8_t*)0x7fff001ff03e = t382;
    *(uint8_t*)0x7fff001ff03d = t383;
    *(uint8_t*)0x7fff001ff03c = t384;
    *(uint8_t*)0x7fff001ff03b = t385;
    *(uint8_t*)0x7fff001ff03a = t386;
    *(uint8_t*)0x7fff001ff039 = t387;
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
    *(uint8_t*)0x7fff001fed8f = 0x3c;
    *(uint8_t*)0x7fff001fed8e = 0x86;
    *(uint8_t*)0x7fff001fed8d = 0xc1;
    *(uint8_t*)0x7fff001fed8c = 0xed;
    *(uint8_t*)0x7fff001fed8b = 0x7c;
    *(uint8_t*)0x7fff001fed8a = 0x76;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v3390;

    // 0x141daa991: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0xc1;
    *(uint8_t*)0x7fff001feda4 = 0xed;
    *(uint8_t*)0x7fff001feda3 = 0x7c;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0xa3;
    *(uint64_t*)0x7fff001feda0 = v3411;

    // 0x141daa99b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t388;
    *(uint8_t*)0x7fff001fed96 = t389;
    *(uint8_t*)0x7fff001fed95 = t390;
    *(uint8_t*)0x7fff001fed94 = t391;
    *(uint8_t*)0x7fff001fed93 = t392;
    *(uint8_t*)0x7fff001fed92 = t393;
    *(uint8_t*)0x7fff001fed91 = t394;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x141daa9b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0x79;
    *(uint8_t*)0x7fff001fed9d = 0x3e;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x83;
    *(uint8_t*)0x7fff001fed9a = 0x89;
    *(uint8_t*)0x7fff001fed99 = 0x5c;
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
    *(bytes<0>*)<sym> = 0x25e33f99ab8825d7;

    // 0x141daaa02: cmp r14, rax
    *(bytes<0>*)<sym> = 0x25e33f99ab8825d8;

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
    *(bytes<0>*)<sym> = t395;

    // 0x141daac39: add ecx, edx
    *(bytes<0>*)<sym> = t396;

    // 0x141daac45: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = t397;
    *(uint8_t*)0x7fff001ff022 = t398;
    *(uint8_t*)0x7fff001ff021 = t399;
    *(uint8_t*)0x7fff001ff020 = t400;
    *(uint32_t*)0x7fff001ff020 = v4213;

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
    *(uint64_t*)0x7fff001fee10 = v4931;

    // 0x141daaefb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4953;

    // 0x141daaf25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5018;

    // 0x141daaf29: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x84;
    *(uint8_t*)0x7fff001fed46 = 0x55;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0x27;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x21;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v5020;

    // 0x141daaf34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x84;
    *(uint8_t*)0x7fff001fed4e = 0x55;
    *(uint8_t*)0x7fff001fed4d = 0xc0;
    *(uint8_t*)0x7fff001fed4c = 0x27;
    *(uint8_t*)0x7fff001fed4b = 0xe7;
    *(uint8_t*)0x7fff001fed4a = 0x21;
    *(uint8_t*)0x7fff001fed49 = 0x38;
    *(uint64_t*)0x7fff001fed48 = v5048;

    // 0x141daaf53: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xb8;
    *(uint8_t*)0x7fff001fed56 = 0x31;
    *(uint8_t*)0x7fff001fed55 = 0x1;
    *(uint8_t*)0x7fff001fed54 = 0xc5;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x55;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v5073;

    // 0x141daaf89: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4640;

    // 0x141daaf9a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x34;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0x8e;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v5156;

    // 0x141dab0b8: and ecx, r12d
    *(bytes<0>*)<sym> = t401;

    // 0x141dab0be: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t402;
    *(uint8_t*)0x7fff001fee2e = t403;
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2c = t405;
    *(uint8_t*)0x7fff001fee2b = t406;
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee29 = t408;
    *(uint64_t*)0x7fff001fee28 = v5477;

    // 0x141dab0f1: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t409;
    *(uint8_t*)0x7fff001fed66 = t410;
    *(uint8_t*)0x7fff001fed65 = t411;
    *(uint8_t*)0x7fff001fed64 = t412;
    *(uint8_t*)0x7fff001fed63 = t413;
    *(uint8_t*)0x7fff001fed62 = t414;
    *(uint8_t*)0x7fff001fed61 = t415;
    *(uint64_t*)0x7fff001fed60 = v5548;

    // 0x141dab1bf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xe6;
    *(uint8_t*)0x7fff001fedb6 = 0x55;
    *(uint8_t*)0x7fff001fedb5 = 0xd3;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0xcc;
    *(uint8_t*)0x7fff001fedb2 = 0xb5;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v5016;

    // 0x141dab1db: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5825;

    // 0x141dab1ef: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4925;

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
    *(uint64_t*)0x7fff001fee18 = v5943;

    // 0x141dab270: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x4;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0x34;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v6014;

    // 0x141dab39a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6354;

    // 0x141dab3ac: and ecx, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x141dab415: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v6390;

    // 0x141dab41c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v6533;

    // 0x141dab4a8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v6752;

    // 0x141dab4b3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v6774;

    // 0x141dab4c4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0xd;
    *(uint8_t*)0x7fff001fedc5 = 0x55;
    *(uint8_t*)0x7fff001fedc4 = 0x47;
    *(uint8_t*)0x7fff001fedc3 = 0xc4;
    *(uint8_t*)0x7fff001fedc2 = 0x72;
    *(uint8_t*)0x7fff001fedc1 = 0xe8;
    *(uint64_t*)0x7fff001fedc0 = v6795;

    // 0x141dab4cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xf8;
    *(uint8_t*)0x7fff001fedce = 0xd;
    *(uint8_t*)0x7fff001fedcd = 0x55;
    *(uint8_t*)0x7fff001fedcc = 0x49;
    *(uint8_t*)0x7fff001fedcb = 0x4;
    *(uint8_t*)0x7fff001fedca = 0x73;
    *(uint8_t*)0x7fff001fedc9 = 0x26;
    *(uint64_t*)0x7fff001fedc8 = v6815;

    // 0x141dab516: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v6899;

    // 0x141dab51e: mov eax, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x141dab521: and eax, 0x4550c04
    *(bytes<0>*)<sym> = t453;

    // 0x141dab526: add eax, eax
    *(bytes<0>*)<sym> = t454;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t455;

    // 0x141dab537: and r8d, r12d
    *(bytes<0>*)<sym> = t456;

    // 0x141dab53a: neg eax
    *(bytes<0>*)<sym> = t457;

    // 0x141dab53c: add eax, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x141dab53f: add eax, 0x14550c04
    *(bytes<0>*)<sym> = t459;

    // 0x141dab544: and eax, r12d
    *(bytes<0>*)<sym> = t460;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    *(bytes<0>*)<sym> = t461;

    // 0x141dab560: cmp r8d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x141dab56a: cmp eax, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x141dab571: add edx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x141dab578: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t465;

    // 0x141dab57f: sub r8d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141dab582: sub r8d, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x141dab58f: and edi, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x141dab592: and r14d, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x141dab5a4: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t470;

    // 0x141dab5b5: cmp edi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x141dab5bd: cmp r14d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x141dab5c4: add ecx, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x141dab5c7: neg ecx
    *(bytes<0>*)<sym> = t474;

    // 0x141dab5c9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t475;

    // 0x141dab5e4: movzx ecx, dl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x141dab6e2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v7584;

    // 0x141dab706: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141dab71c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab729: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141dab732: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab740: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t485;
    *(uint8_t*)0x7fff001fee46 = t486;
    *(uint8_t*)0x7fff001fee45 = t487;
    *(uint8_t*)0x7fff001fee44 = t488;
    *(uint8_t*)0x7fff001fee43 = t489;
    *(uint8_t*)0x7fff001fee42 = t490;
    *(uint8_t*)0x7fff001fee41 = t491;
    *(uint64_t*)0x7fff001fee40 = v7736;

    // 0x141dab747: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v7749;

    // 0x141dab74b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v7476;

    // 0x141dab7d2: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v7942;

    // 0x141dab885: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v8128;

    // 0x141dab8fb: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v8287;

    // 0x141dab957: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v8378;

    // 0x141dab972: mov qword ptr [r13 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t534;
    *(uint8_t*)0x7fff001fefe6 = t535;
    *(uint8_t*)0x7fff001fefe5 = t536;
    *(uint8_t*)0x7fff001fefe4 = t537;
    *(uint8_t*)0x7fff001fefe3 = t538;
    *(uint8_t*)0x7fff001fefe2 = t539;
    *(uint8_t*)0x7fff001fefe1 = t540;
    *(uint64_t*)0x7fff001fefe0 = v8407;

    // 0x1404837b4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1404837b9;

    // 0x1404837c1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1404837c5;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v8592;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v8568;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v8590;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8566;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t562;
    *(uint8_t*)0x7fff001fefd6 = t563;
    *(uint8_t*)0x7fff001fefd5 = t564;
    *(uint8_t*)0x7fff001fefd4 = t565;
    *(uint8_t*)0x7fff001fefd3 = t566;
    *(uint8_t*)0x7fff001fefd2 = t567;
    *(uint8_t*)0x7fff001fefd1 = t568;
    *(uint64_t*)0x7fff001fefd0 = v8576;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t569;
    *(uint8_t*)0x7fff001fefce = t570;
    *(uint8_t*)0x7fff001fefcd = t571;
    *(uint8_t*)0x7fff001fefcc = t572;
    *(uint8_t*)0x7fff001fefcb = t573;
    *(uint8_t*)0x7fff001fefca = t574;
    *(uint8_t*)0x7fff001fefc9 = t575;
    *(uint64_t*)0x7fff001fefc8 = v8608;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t576;
    *(uint8_t*)0x7fff001fefc6 = t577;
    *(uint8_t*)0x7fff001fefc5 = t578;
    *(uint8_t*)0x7fff001fefc4 = t579;
    *(uint8_t*)0x7fff001fefc3 = t580;
    *(uint8_t*)0x7fff001fefc2 = t581;
    *(uint8_t*)0x7fff001fefc1 = t582;
    *(uint64_t*)0x7fff001fefc0 = v8598;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t583;
    *(uint8_t*)0x7fff001fefbe = t584;
    *(uint8_t*)0x7fff001fefbd = t585;
    *(uint8_t*)0x7fff001fefbc = t586;
    *(uint8_t*)0x7fff001fefbb = t587;
    *(uint8_t*)0x7fff001fefba = t588;
    *(uint8_t*)0x7fff001fefb9 = t589;
    *(uint64_t*)0x7fff001fefb8 = v8606;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t590;
    *(uint8_t*)0x7fff001fef16 = t591;
    *(uint8_t*)0x7fff001fef15 = t592;
    *(uint8_t*)0x7fff001fef14 = t593;
    *(uint8_t*)0x7fff001fef13 = t594;
    *(uint8_t*)0x7fff001fef12 = t595;
    *(uint8_t*)0x7fff001fef11 = t596;
    *(uint64_t*)0x7fff001fef10 = v8612;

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
    *(uint8_t*)0xc7ac146427047829 = t597;
    *(uint8_t*)0xc7ac146427047829 = t597;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t598;
    *(uint8_t*)0xc7ac146427047829 = t598;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t599;
    *(uint8_t*)0xc7ac146427047829 = t599;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t600;
    *(uint8_t*)0xc7ac146427047829 = t600;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t601;
    *(uint8_t*)0xc7ac146427047829 = t601;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t602;
    *(uint8_t*)0xc7ac146427047829 = t602;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t603;
    *(uint8_t*)0xc7ac146427047829 = t603;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t604;
    *(uint8_t*)0xc7ac146427047829 = t604;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t605;
    *(uint8_t*)0xc7ac146427047829 = t605;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t606;
    *(uint8_t*)0xc7ac146427047829 = t606;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t607;
    *(uint8_t*)0xc7ac146427047829 = t607;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t608;
    *(uint8_t*)0xc7ac146427047829 = t608;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t609;
    *(uint8_t*)0xc7ac146427047829 = t609;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t610;
    *(uint8_t*)0xc7ac146427047829 = t610;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t611;
    *(uint8_t*)0xc7ac146427047829 = t611;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t612;
    *(uint8_t*)0xc7ac146427047829 = t612;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t613;
    *(uint8_t*)0xc7ac146427047829 = t613;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t614;
    *(uint8_t*)0xc7ac146427047829 = t614;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t615;
    *(uint8_t*)0xc7ac146427047829 = t615;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t616;
    *(uint8_t*)0xc7ac146427047829 = t616;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t617;
    *(uint8_t*)0xc7ac146427047829 = t617;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t618;
    *(uint8_t*)0xc7ac146427047829 = t618;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t619;
    *(uint8_t*)0xc7ac146427047829 = t619;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t620;
    *(uint8_t*)0xc7ac146427047829 = t620;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t621;
    *(uint8_t*)0xc7ac146427047829 = t621;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t622;
    *(uint8_t*)0xc7ac146427047829 = t622;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t623;
    *(uint8_t*)0xc7ac146427047829 = t623;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t624;
    *(uint8_t*)0xc7ac146427047829 = t624;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t625;
    *(uint8_t*)0xc7ac146427047829 = t625;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t626;
    *(uint8_t*)0xc7ac146427047829 = t626;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t627;
    *(uint8_t*)0xc7ac146427047829 = t627;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t628;
    *(uint8_t*)0xc7ac146427047829 = t628;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t629;
    *(uint8_t*)0xc7ac146427047829 = t629;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t630;
    *(uint8_t*)0xc7ac146427047829 = t630;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t631;
    *(uint8_t*)0xc7ac146427047829 = t631;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t632;
    *(uint8_t*)0xc7ac146427047829 = t632;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t633;
    *(uint8_t*)0xc7ac146427047829 = t633;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t634;
    *(uint8_t*)0xc7ac146427047829 = t634;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t635;
    *(uint8_t*)0xc7ac146427047829 = t635;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t636;
    *(uint8_t*)0xc7ac146427047829 = t636;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t637;
    *(uint8_t*)0xc7ac146427047829 = t637;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t638;
    *(uint8_t*)0xc7ac146427047829 = t638;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t639;
    *(uint8_t*)0xc7ac146427047829 = t639;
```
