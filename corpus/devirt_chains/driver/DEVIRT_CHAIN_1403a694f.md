# Devirtualized pseudocode — chain driver_1403a694f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a694f` |
| seed | `0xd5149e9a84014298` |
| insns_emulated | `3088` |
| expected_insns | `1068` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b2b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 5069 |
| stmts after lifting | 2258 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 645 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403375d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b2ba
```

## CSE common sub-expressions

```
    t1 = (v3763 * v2973)
    t2 = (v3770 - v3785)
    t3 = (v5154 ^ v5150)
    t4 = (v5156 * v5150)
    t5 = (v5167 >> 0x3c)
    t6 = (v5176 >> 0x20)
    t7 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
    t8 = (v5194 ^ v5192)
    t9 = (v5196 * v5192)
   t10 = (v5207 >> 0x3c)
   t11 = (v5216 >> 0x20)
   t12 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t13 = (v5185 ^ v5163)
   t14 = (v5232 * v5150)
   t15 = (v5225 ^ v5203)
   t16 = (v5243 * v5192)
   t17 = (v5239 ^ v5250)
   t18 = (v5261 ^ v5254)
   t19 = (v5272 ^ v5270)
   t20 = (v5274 * v5270)
   t21 = (v5285 >> 0x3c)
   t22 = (v5294 >> 0x20)
   t23 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
   t24 = (v5303 ^ v5281)
   t25 = (v5310 * v5270)
   t26 = (v5317 ^ v5250)
   t27 = (v5328 ^ v5321)
   t28 = (v5330 | v5263)
   t29 = concat(0x0, ((v5353 == 1) ? 0x1 : 0x0))
   t30 = (v5359 ^ v5357)
   t31 = (v5361 * v5357)
   t32 = (v5372 >> 0x3c)
   t33 = (v5381 >> 0x20)
   t34 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t35 = (v5390 ^ v5368)
   t36 = (v5397 * v5357)
   t37 = (v5404 ^ v5250)
   t38 = concat(0x0, ((v5430 == 1) ? 0x1 : 0x0))
   t39 = (v5438 ^ v5436)
   t40 = (v5440 * v5436)
   t41 = (v5451 >> 0x3c)
   t42 = (v5460 >> 0x20)
   t43 = (v5462 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
   t44 = zext<?>(v5476)
   t45 = (v5469 ^ v5447)
   t46 = (v5495 * v5436)
   t47 = (v5502 ^ v5250)
   t48 = (v5521 + v5513)
   t49 = (v5535 ^ v5531)
   t50 = (v5537 * v5531)
   t51 = (v5548 >> 0x3c)
   t52 = (v5557 >> 0x20)
   t53 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t54 = (v5523 * v5477)
   t55 = (v5566 ^ v5544)
   t56 = (v5585 * v5531)
   t57 = (v5598 ^ v5596)
   t58 = (v5600 * v5596)
   t59 = (v5611 >> 0x3c)
   t60 = (v5620 >> 0x20)
   t61 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
   t62 = (v5629 ^ v5607)
   t63 = (v5636 * v5596)
   t64 = (v5592 ^ v5643)
   t65 = (v5656 ^ v5654)
   t66 = (v5660 * v5654)
   t67 = (v5671 >> 0x3c)
   t68 = (v5680 >> 0x20)
   t69 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t70 = (v5696 ^ v5647)
   t71 = (v5689 ^ v5667)
   t72 = (v5705 * v5654)
   t73 = (v5712 ^ v5643)
   t74 = (v5723 ^ v5716)
   t75 = (v5725 | v5698)
   t76 = (v5741 ^ v5739)
   t77 = (v5743 * v5739)
   t78 = (v5754 >> 0x3c)
   t79 = (v5763 >> 0x20)
   t80 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
   t81 = (v5772 ^ v5750)
   t82 = (v5779 * v5739)
   t83 = (v5786 ^ v5643)
   t84 = (v5797 ^ v5790)
   t85 = (v5828 - v5577)
   t86 = (v5799 | v5732)
   t87 = concat(0x0, ((v5854 == 1) ? 0x1 : 0x0))
   t88 = (v5862 ^ v5860)
   t89 = (v5864 * v5860)
   t90 = (v5875 >> 0x3c)
   t91 = (v5884 >> 0x20)
   t92 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
   t93 = zext<?>(v5900)
   t94 = (v5893 ^ v5871)
   t95 = (v5919 * v5860)
   t96 = (v5926 ^ v5643)
   t97 = (v5948 - v5577)
   t98 = (v5950 - v5838)
   t99 = (v5966 + v5958)
  t100 = (v5968 * v5901)
  t101 = (v5976 + v5838)
  t102 = (v5980 + v5577)
  t103 = (v6001 - v5993)
  t104 = (v6015 ^ v6011)
  t105 = (v6017 * v6011)
  t106 = (v6028 >> 0x3c)
  t107 = (v6037 >> 0x20)
  t108 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t109 = (v6046 ^ v6024)
  t110 = (v6062 ^ v6060)
  t111 = (v6064 * v6060)
  t112 = (v6075 >> 0x3c)
  t113 = (v6084 >> 0x20)
  t114 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t115 = (v6053 * v6011)
  t116 = (v6093 ^ v6071)
  t117 = (v6104 * v6060)
  t118 = (v6111 ^ v6100)
  t119 = (v6124 ^ v6122)
  t120 = (v6126 * v6122)
  t121 = (v6137 >> 0x3c)
  t122 = (v6146 >> 0x20)
  t123 = (v6148 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
  t124 = (v6162 ^ v6115)
  t125 = (v6155 ^ v6133)
  t126 = (v6171 * v6122)
  t127 = (v6178 ^ v6100)
  t128 = (v6189 ^ v6182)
  t129 = (v6191 | v6164)
  t130 = (v6207 ^ v6205)
  t131 = (v6209 * v6205)
  t132 = (v6220 >> 0x3c)
  t133 = (v6229 >> 0x20)
  t134 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t135 = (v6238 ^ v6216)
  t136 = (v6245 * v6205)
  t137 = (v6252 ^ v6100)
  t138 = (v6263 ^ v6256)
  t139 = (v6265 | v6198)
  t140 = concat(0x0, ((v6312 == 1) ? 0x1 : 0x0))
  t141 = (v6318 ^ v6316)
  t142 = (v6320 * v6316)
  t143 = (v6331 >> 0x3c)
  t144 = (v6340 >> 0x20)
  t145 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t146 = (v6349 ^ v6327)
  t147 = (v6356 * v6316)
  t148 = (v6363 ^ v6100)
  t149 = (v6385 - v5577)
  t150 = (v6387 - v5838)
  t151 = (v6395 - v5976)
  t152 = (v6419 + v6411)
  t153 = (v6505 - v5577)
  t154 = (v6507 - v5838)
  t155 = (v6515 - v5976)
  t156 = (v6564 + v6556)
  t157 = (v5577 + v2792)
  t158 = (v6574 + v5980)
  t159 = (v6606 + v6598)
  t160 = (v6659 | v5477)
  t161 = (v6652 | v6661)
  t162 = (v6690 * v6686)
  t163 = (v6668 * v6688)
  t164 = (v6702 * v6696)
  t165 = (v6696 * v6708)
  t166 = (v6710 + v6692)
  t167 = (v6751 * v6700)
  t168 = (v6753 + v6704)
  t169 = (v6743 + v6757)
  t170 = (v6777 + v6757)
  t171 = (v6781 - v6773)
  t172 = (v6797 + v6789)
  t173 = (v6757 + v2999)
  t174 = (v6700 * v6708)
  t175 = (v6704 - v6773)
  t176 = (v6819 + v6815)
  t177 = (v6807 - v6773)
  t178 = (v6773 + v6714)
  t179 = (v6799 * v5901)
  t180 = (v6835 - v6851)
  t181 = (v6827 - v6851)
  t182 = (v6843 + v6851)
  t183 = zext<?>(v6935)
  t184 = zext<?>(v6938)
  t185 = zext<?>(v6946)
  t186 = zext<?>(v6949)
  t187 = (v6957 >> 0x1f)
  t188 = zext<?>(v6968)
  t189 = zext<?>(v6971)
  t190 = concat(0x0, (((~(v6988) & ~(v6992)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6996)
  t192 = zext<?>(v7005)
  t193 = zext<?>(v7014)
  t194 = (v7006 << 0x1f)
  t195 = (v6950 | v7022)
  t196 = (v6959 >> 0x3e)
  t197 = concat(extract<63:8>(v6923), (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, ((((~(v6988) & ~(v6992)) == 1) ? 0x1 : 0x0) | (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, (((((~(v6988) & ~(v6992)) == 1) ? 0x1 : 0x0) | (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7036)))
  t200 = (v7094 & v7029)
  t201 = concat(0x0, ((((((~(v6988) & ~(v6992)) == 1) ? 0x1 : 0x0) | (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7036)) - 0x1))
  t202 = zext<?>(v7111)
  t203 = (v7112 << 0x3e)
  t204 = (v7096 | v7114)
  t205 = (v7155 - v7121)
  t206 = (v7165 + v7121)
  t207 = (v7437 | v5810)
  t208 = (v7484 * v7439)
  t209 = (v7492 - v7486)
  t210 = (v7504 + v7415)
  t211 = (v7476 - v7486)
  t212 = (v7520 + v7486)
  t213 = (v7512 * v7544)
  t214 = (v7528 - v7546)
  t215 = (v7536 + v7546)
  t216 = (v7566 + v7558)
  t217 = (v7697 * v7689)
  t218 = (v7683 - v7699)
  t219 = (v7703 + v7713)
  t220 = (v7727 + v7703)
  t221 = (v7711 + v7717)
  t222 = (v7731 - v7717)
  t223 = (v7723 + v7739)
  t224 = (v7763 - v7739)
  t225 = (v7747 * v7544)
  t226 = (v7755 + v7773)
  t227 = (v7765 - v7773)
  t228 = (v7818 * v7816)
  t229 = (v7847 * v7849)
  t230 = (v7878 - v7880)
  t231 = (v7890 + v7880)
  t232 = (v7939 + v7931)
  t233 = (v7941 * v7544)
  t234 = (v7961 - v7953)
  t235 = (v7971 + v7963)
  t236 = (v6498 - v7953)
  t237 = (v8001 + v7993)
  t238 = (v7953 + v2792)
  t239 = (v8031 + v8023)
  t240 = (v8070 * v7439)
  t241 = -(v8078)
  t242 = (v8082 + v8088)
  t243 = (v8096 * v7544)
  t244 = (v8088 - v8104)
  t245 = (v8116 + v8108)
  t246 = (v8142 + v8078)
  t247 = (v8150 + v8104)
  t248 = (v8182 + v8174)
  t249 = (v8184 + v6631)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v2805)
  t335 = extract<55:48>(v2805)
  t336 = extract<47:40>(v2805)
  t337 = extract<39:32>(v2805)
  t338 = extract<31:24>(v2805)
  t339 = extract<23:16>(v2805)
  t340 = extract<15:8>(v2805)
  t341 = extract<63:56>(v2818)
  t342 = extract<55:48>(v2818)
  t343 = extract<47:40>(v2818)
  t344 = extract<39:32>(v2818)
  t345 = extract<31:24>(v2818)
  t346 = extract<23:16>(v2818)
  t347 = extract<15:8>(v2818)
  t348 = extract<63:56>(v2930)
  t349 = extract<55:48>(v2930)
  t350 = extract<47:40>(v2930)
  t351 = extract<39:32>(v2930)
  t352 = extract<31:24>(v2930)
  t353 = extract<23:16>(v2930)
  t354 = extract<15:8>(v2930)
  t355 = extract<63:56>(v2973)
  t356 = extract<55:48>(v2973)
  t357 = extract<47:40>(v2973)
  t358 = extract<39:32>(v2973)
  t359 = extract<31:24>(v2973)
  t360 = extract<23:16>(v2973)
  t361 = extract<15:8>(v2973)
  t362 = extract<63:56>(v2986)
  t363 = extract<55:48>(v2986)
  t364 = extract<47:40>(v2986)
  t365 = extract<39:32>(v2986)
  t366 = extract<31:24>(v2986)
  t367 = extract<23:16>(v2986)
  t368 = extract<15:8>(v2986)
  t369 = extract<63:56>(v2999)
  t370 = extract<55:48>(v2999)
  t371 = extract<47:40>(v2999)
  t372 = extract<39:32>(v2999)
  t373 = extract<31:24>(v2999)
  t374 = extract<23:16>(v2999)
  t375 = extract<15:8>(v2999)
  t376 = extract<63:56>(v3012)
  t377 = extract<55:48>(v3012)
  t378 = extract<47:40>(v3012)
  t379 = extract<39:32>(v3012)
  t380 = extract<31:24>(v3012)
  t381 = extract<23:16>(v3012)
  t382 = extract<15:8>(v3012)
  t383 = extract<63:56>(v3025)
  t384 = extract<55:48>(v3025)
  t385 = extract<47:40>(v3025)
  t386 = extract<39:32>(v3025)
  t387 = extract<31:24>(v3025)
  t388 = extract<23:16>(v3025)
  t389 = extract<15:8>(v3025)
  t390 = extract<63:56>(v2897)
  t391 = extract<55:48>(v2897)
  t392 = extract<47:40>(v2897)
  t393 = extract<39:32>(v2897)
  t394 = extract<31:24>(v2897)
  t395 = extract<23:16>(v2897)
  t396 = extract<15:8>(v2897)
  t397 = extract<63:56>(v2971)
  t398 = extract<55:48>(v2971)
  t399 = extract<47:40>(v2971)
  t400 = extract<39:32>(v2971)
  t401 = extract<31:24>(v2971)
  t402 = extract<23:16>(v2971)
  t403 = extract<15:8>(v2971)
  t404 = extract<63:56>(v3350)
  t405 = extract<55:48>(v3350)
  t406 = extract<47:40>(v3350)
  t407 = extract<39:32>(v3350)
  t408 = extract<31:24>(v3350)
  t409 = extract<23:16>(v3350)
  t410 = extract<15:8>(v3350)
  t411 = extract<63:56>(v3770)
  t412 = extract<55:48>(v3770)
  t413 = extract<47:40>(v3770)
  t414 = extract<39:32>(v3770)
  t415 = extract<31:24>(v3770)
  t416 = extract<23:16>(v3770)
  t417 = extract<15:8>(v3770)
  t418 = (v5408 - v5415)
  t419 = (extract<31:0>(v5434) & extract<31:0>(v5355))
  t420 = extract<63:56>(v5477)
  t421 = extract<55:48>(v5477)
  t422 = extract<47:40>(v5477)
  t423 = extract<39:32>(v5477)
  t424 = extract<31:24>(v5476)
  t425 = extract<23:16>(v5476)
  t426 = extract<15:8>(v5476)
  t427 = (extract<31:0>(v5858) & 0x1)
  t428 = extract<63:56>(v5901)
  t429 = extract<55:48>(v5901)
  t430 = extract<47:40>(v5901)
  t431 = extract<39:32>(v5901)
  t432 = extract<31:24>(v5900)
  t433 = extract<23:16>(v5900)
  t434 = extract<15:8>(v5900)
  t435 = extract<63:56>(v5930)
  t436 = extract<55:48>(v5930)
  t437 = extract<47:40>(v5930)
  t438 = extract<39:32>(v5930)
  t439 = extract<31:24>(v5930)
  t440 = extract<23:16>(v5930)
  t441 = extract<15:8>(v5930)
  t442 = extract<63:56>(v5980)
  t443 = extract<55:48>(v5980)
  t444 = extract<47:40>(v5980)
  t445 = extract<39:32>(v5980)
  t446 = extract<31:24>(v5980)
  t447 = extract<23:16>(v5980)
  t448 = extract<15:8>(v5980)
  t449 = extract<63:56>(v6367)
  t450 = extract<55:48>(v6367)
  t451 = extract<47:40>(v6367)
  t452 = extract<39:32>(v6367)
  t453 = extract<31:24>(v6367)
  t454 = extract<23:16>(v6367)
  t455 = extract<15:8>(v6367)
  t456 = extract<63:56>(v6631)
  t457 = extract<55:48>(v6631)
  t458 = extract<47:40>(v6631)
  t459 = extract<39:32>(v6631)
  t460 = extract<31:24>(v6631)
  t461 = extract<23:16>(v6631)
  t462 = extract<15:8>(v6631)
  t463 = extract<63:56>(v6668)
  t464 = extract<55:48>(v6668)
  t465 = extract<47:40>(v6668)
  t466 = extract<39:32>(v6668)
  t467 = extract<31:24>(v6668)
  t468 = extract<23:16>(v6668)
  t469 = extract<15:8>(v6668)
  t470 = extract<31:0>(v6933)
  t471 = (v6935 & 0x7fffffff)
  t472 = extract<31:0>((0x7ffffff8 + v6933))
  t473 = (v6946 & 0x7fffffff)
  t474 = extract<31:0>(v6961)
  t475 = (v6968 & 0x7fffffff)
  t476 = (v6938 - v6949)
  t477 = (extract<31:0>(v6961) + 0x7fffffff)
  t478 = (v6996 + extract<31:0>(v6994))
  t479 = (0x7fffffff & v7005)
  t480 = (v6971 - v7014)
  t481 = extract<63:56>(v7053)
  t482 = extract<55:48>(v7053)
  t483 = extract<47:40>(v7053)
  t484 = extract<39:32>(v7053)
  t485 = extract<31:24>(v7053)
  t486 = extract<23:16>(v7053)
  t487 = extract<15:8>(v7053)
  t488 = extract<63:56>(v6923)
  t489 = extract<55:48>(v6923)
  t490 = extract<47:40>(v6923)
  t491 = extract<39:32>(v6923)
  t492 = extract<31:24>(v6923)
  t493 = extract<23:16>(v6923)
  t494 = extract<15:8>(v6923)
  t495 = ((((((~(v6988) & ~(v6992)) == 1) ? 0x1 : 0x0) | (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7036)) - 0x1)
  t496 = zext<?>(v7110)
  t497 = extract<63:56>(v7177)
  t498 = extract<55:48>(v7177)
  t499 = extract<47:40>(v7177)
  t500 = extract<39:32>(v7177)
  t501 = extract<31:24>(v7177)
  t502 = extract<23:16>(v7177)
  t503 = extract<15:8>(v7177)
  t504 = extract<63:56>(v7439)
  t505 = extract<55:48>(v7439)
  t506 = extract<47:40>(v7439)
  t507 = extract<39:32>(v7439)
  t508 = extract<31:24>(v7439)
  t509 = extract<23:16>(v7439)
  t510 = extract<15:8>(v7439)
  t511 = extract<63:56>(v7589)
  t512 = extract<55:48>(v7589)
  t513 = extract<47:40>(v7589)
  t514 = extract<39:32>(v7589)
  t515 = extract<31:24>(v7589)
  t516 = extract<23:16>(v7589)
  t517 = extract<15:8>(v7589)
  t518 = extract<63:56>(v7797)
  t519 = extract<55:48>(v7797)
  t520 = extract<47:40>(v7797)
  t521 = extract<39:32>(v7797)
  t522 = extract<31:24>(v7797)
  t523 = extract<23:16>(v7797)
  t524 = extract<15:8>(v7797)
  t525 = extract<63:56>(v7828)
  t526 = extract<55:48>(v7828)
  t527 = extract<47:40>(v7828)
  t528 = extract<39:32>(v7828)
  t529 = extract<31:24>(v7828)
  t530 = extract<23:16>(v7828)
  t531 = extract<15:8>(v7828)
  t532 = extract<63:56>(v7859)
  t533 = extract<55:48>(v7859)
  t534 = extract<47:40>(v7859)
  t535 = extract<39:32>(v7859)
  t536 = extract<31:24>(v7859)
  t537 = extract<23:16>(v7859)
  t538 = extract<15:8>(v7859)
  t539 = extract<63:56>(v7894)
  t540 = extract<55:48>(v7894)
  t541 = extract<47:40>(v7894)
  t542 = extract<39:32>(v7894)
  t543 = extract<31:24>(v7894)
  t544 = extract<23:16>(v7894)
  t545 = extract<15:8>(v7894)
  t546 = extract<63:56>(v8041)
  t547 = extract<55:48>(v8041)
  t548 = extract<47:40>(v8041)
  t549 = extract<39:32>(v8041)
  t550 = extract<31:24>(v8041)
  t551 = extract<23:16>(v8041)
  t552 = extract<15:8>(v8041)
  t553 = extract<7:0>(v8260)
  t554 = (0x2 * extract<7:0>(v8260))
  t555 = (0x3 * extract<7:0>(v8260))
  t556 = (0x4 * extract<7:0>(v8260))
  t557 = (0x5 * extract<7:0>(v8260))
  t558 = (0x6 * extract<7:0>(v8260))
  t559 = (0x7 * extract<7:0>(v8260))
  t560 = (0x8 * extract<7:0>(v8260))
  t561 = (0x9 * extract<7:0>(v8260))
  t562 = (0xa * extract<7:0>(v8260))
  t563 = (0xb * extract<7:0>(v8260))
  t564 = (0xc * extract<7:0>(v8260))
  t565 = (0xd * extract<7:0>(v8260))
  t566 = (0xe * extract<7:0>(v8260))
  t567 = (0xf * extract<7:0>(v8260))
  t568 = (0x10 * extract<7:0>(v8260))
  t569 = (0x11 * extract<7:0>(v8260))
  t570 = (0x12 * extract<7:0>(v8260))
  t571 = (0x13 * extract<7:0>(v8260))
  t572 = (0x14 * extract<7:0>(v8260))
  t573 = (0x15 * extract<7:0>(v8260))
  t574 = (0x16 * extract<7:0>(v8260))
  t575 = (0x17 * extract<7:0>(v8260))
  t576 = (0x18 * extract<7:0>(v8260))
  t577 = (0x19 * extract<7:0>(v8260))
  t578 = (0x1a * extract<7:0>(v8260))
  t579 = (0x1b * extract<7:0>(v8260))
  t580 = (0x1c * extract<7:0>(v8260))
  t581 = (0x1d * extract<7:0>(v8260))
  t582 = (0x1e * extract<7:0>(v8260))
  t583 = (0x1f * extract<7:0>(v8260))
  t584 = (0x20 * extract<7:0>(v8260))
  t585 = (0x21 * extract<7:0>(v8260))
  t586 = (0x22 * extract<7:0>(v8260))
  t587 = (0x23 * extract<7:0>(v8260))
  t588 = (0x24 * extract<7:0>(v8260))
  t589 = (0x25 * extract<7:0>(v8260))
  t590 = (0x26 * extract<7:0>(v8260))
  t591 = (0x27 * extract<7:0>(v8260))
  t592 = (0x28 * extract<7:0>(v8260))
  t593 = (0x29 * extract<7:0>(v8260))
  t594 = (0x2a * extract<7:0>(v8260))
  t595 = (0x2b * extract<7:0>(v8260))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141668ba0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14007d930: mov rbp, rsp
    rbp = v2770;

    // 0x14007d93a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14007d942: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14007d94b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14007d959: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14007d980: mov r13, rdx
    r13 = v2861;

    // 0x14007d983: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14007d995: mov rdx, rax
    rdx = v2869;

    // 0x14007d9a8: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14007d9ad: imul rsi, r13
    rsi = v2889;

    // 0x14007d9be: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14007d9d3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14007d9df: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14007d9eb: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14007d9f3: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14007d9ff: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14007da0e: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x14007da1d: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14007da29: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14007da53: mov r9, rax
    r9 = v2869;

    // 0x14007da66: imul r10, r13
    r10 = v3072;

    // 0x14007da8b: mov r8, rax
    r8 = v2869;

    // 0x14007da9e: imul r9, r13
    r9 = v3134;

    // 0x14007dac3: mov rdi, rax
    rdi = v2869;

    // 0x14007dad6: imul r8, r13
    r8 = v3196;

    // 0x14007dafb: mov rsi, rax
    rsi = v2869;

    // 0x14007db0e: imul rdi, r13
    rdi = v3258;

    // 0x14007db33: mov rsi, rax
    rsi = v2869;

    // 0x14007db46: imul rdi, r13
    rdi = v3320;

    // 0x14007db5a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3012;

    // 0x14007db6f: mov rdx, rax
    rdx = v2869;

    // 0x14007db82: imul rsi, r13
    rsi = v3384;

    // 0x14007dba7: mov rdx, rax
    rdx = v2869;

    // 0x14007dbba: imul rsi, r13
    rsi = v3446;

    // 0x14007dbdf: mov rdx, rax
    rdx = v2869;

    // 0x14007dbf2: imul rsi, r13
    rsi = v3508;

    // 0x14007dbfd: mov rdi, rbx
    rdi = v2865;

    // 0x14007dc4f: imul rax, r13
    rax = v3627;

    // 0x14007dcc5: imul rax, qword ptr [rbp - 0x78]
    rax = t1;

    // 0x14007dcd8: sub rax, rdx
    rax = t2;

    // 0x14007dcdf: mov rcx, qword ptr [rax + rdx]
    rcx = v3581;

    // 0x14007dcfa: mov r13, rdi
    r13 = v3539;

    // 0x14007dd0a: mov r14, rcx
    r14 = v3799;

    // 0x14007dd0d: mov rdx, rcx
    rdx = v3799;

    // 0x14007dd17: mov rcx, r14
    rcx = v3843;

    // 0x14007dd1e: mov rdi, r14
    rdi = v3843;

    // 0x14007dd46: mov r10, rdx
    r10 = v3834;

    // 0x14007dd50: mov rcx, r10
    rcx = v3904;

    // 0x14007dd57: mov r11, r10
    r11 = v3904;

    // 0x14007dd82: mov rdi, rdx
    rdi = v3834;

    // 0x14007dd85: mov r15, rdx
    r15 = v3834;

    // 0x14007dd93: mov rcx, rdi
    rcx = v3984;

    // 0x14007dd9a: mov r10, rdi
    r10 = v3984;

    // 0x14007ddcd: mov r10, r13
    r10 = v3820;

    // 0x14007ddd7: mov r9, qword ptr [rbp - 0x40]
    r9 = v2945;

    // 0x14007dde4: imul r8, qword ptr [rbp - 8]
    r8 = v4091;

    // 0x14007ddfb: mov rax, r15
    rax = v3964;

    // 0x14007de05: mov rcx, rax
    rcx = v4130;

    // 0x14007de0c: mov r15, rax
    r15 = v4130;

    // 0x14007de37: mov rcx, rax
    rcx = v4191;

    // 0x14007de55: add rax, r12
    rax = v4229;

    // 0x14007de5b: mov r10, r9
    r10 = v4073;

    // 0x14007de61: mov r15, qword ptr [rbp - 0x88]
    r15 = v3718;

    // 0x14007de6c: add rdi, rax
    rdi = v4259;

    // 0x14007de6f: mov r8, qword ptr [rbp - 0x68]
    r8 = v2958;

    // 0x14007de73: mov rsi, r8
    rsi = v4281;

    // 0x14007de84: mov rax, rsi
    rax = v4285;

    // 0x14007de8a: mov rcx, rax
    rcx = v4296;

    // 0x14007de9c: mov rdx, r8
    rdx = v4281;

    // 0x14007deb9: add rax, rcx
    rax = v4301;

    // 0x14007ded0: add rcx, rax
    rcx = v4381;

    // 0x14007ded3: add rsi, rsi
    rsi = v4374;

    // 0x14007ded6: mov r8, rcx
    r8 = v4383;

    // 0x14007ded9: sub rcx, rsi
    rcx = v4383;

    // 0x14007dedf: mov r9, rax
    r9 = v4356;

    // 0x14007def3: mov rsi, rax
    rsi = v4356;

    // 0x14007df2a: mov rdx, r10
    rdx = v4257;

    // 0x14007df2d: mov rax, r10
    rax = v4257;

    // 0x14007df3e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2833;

    // 0x14007df4e: mov r10, qword ptr [rbp - 8]
    r10 = v2863;

    // 0x14007df52: imul rbx, r10
    rbx = v4575;

    // 0x14007df6e: add rbx, rcx
    rbx = v4607;

    // 0x14007df8c: mov r13, rsi
    r13 = v4550;

    // 0x14007df9c: mov rsi, rcx
    rsi = v4661;

    // 0x14007dfac: imul rcx, r10
    rcx = v4673;

    // 0x14007dfce: mov rsi, rax
    rsi = v4703;

    // 0x14007dfd1: mov rbx, rax
    rbx = v4703;

    // 0x14007dfdb: mov rcx, rsi
    rcx = v4718;

    // 0x14007dfe2: mov rax, rsi
    rax = v4718;

    // 0x14007dffd: mov rsi, rbx
    rsi = v4709;

    // 0x14007e007: mov rcx, rsi
    rcx = v4769;

    // 0x14007e00e: mov r11, rsi
    r11 = v4769;

    // 0x14007e022: mov r8, rbx
    r8 = v4709;

    // 0x14007e02c: mov rcx, r8
    rcx = v4809;

    // 0x14007e033: mov r9, r8
    r9 = v4809;

    // 0x14007e08f: mov r8, rbx
    r8 = v4709;

    // 0x14007e099: mov rcx, r8
    rcx = v4946;

    // 0x14007e0a0: mov r9, r8
    r9 = v4946;

    // 0x14007e0de: mov r8, rbx
    r8 = v4709;

    // 0x14007e0e8: mov rcx, r8
    rcx = v5049;

    // 0x14007e0ef: mov r9, r8
    r9 = v5049;

    // 0x14007e126: mov rbx, rax
    rbx = v5130;

    // 0x14007e137: mov r12, qword ptr [rbp - 0x10]
    r12 = v2818;

    // 0x14007e13b: mov r8, r12
    r8 = v5152;

    // 0x14007e13e: xor r8, rdi
    r8 = t3;

    // 0x14007e141: imul r8, rdi
    r8 = t4;

    // 0x14007e145: mov rcx, r8
    rcx = v5163;

    // 0x14007e148: shr rcx, 0x3c
    rcx = t5;

    // 0x14007e14c: mov rsi, r8
    rsi = v5163;

    // 0x14007e14f: shr rsi, 0x20
    rsi = t6;

    // 0x14007e153: shr rsi, cl
    rsi = t7;

    // 0x14007e160: mov r11, r12
    r11 = v5152;

    // 0x14007e163: xor r11, r9
    r11 = t8;

    // 0x14007e166: imul r11, r9
    r11 = t9;

    // 0x14007e16a: mov rcx, r11
    rcx = v5203;

    // 0x14007e16d: shr rcx, 0x3c
    rcx = t10;

    // 0x14007e171: mov rax, r11
    rax = v5203;

    // 0x14007e174: shr rax, 0x20
    rax = t11;

    // 0x14007e178: shr rax, cl
    rax = t12;

    // 0x14007e17b: xor rsi, r8
    rsi = t13;

    // 0x14007e17e: imul rsi, rdi
    rsi = t14;

    // 0x14007e182: xor rax, r11
    rax = t15;

    // 0x14007e185: imul rax, r9
    rax = t16;

    // 0x14007e189: xor rsi, rax
    rsi = t17;

    // 0x14007e196: xor rdi, rsi
    rdi = t18;

    // 0x14007e1a3: mov r8, r12
    r8 = v5152;

    // 0x14007e1a6: xor r8, rsi
    r8 = t19;

    // 0x14007e1a9: imul r8, rsi
    r8 = t20;

    // 0x14007e1ad: mov rcx, r8
    rcx = v5281;

    // 0x14007e1b0: shr rcx, 0x3c
    rcx = t21;

    // 0x14007e1b4: mov r9, r8
    r9 = v5281;

    // 0x14007e1b7: shr r9, 0x20
    r9 = t22;

    // 0x14007e1bb: shr r9, cl
    r9 = t23;

    // 0x14007e1be: xor r9, r8
    r9 = t24;

    // 0x14007e1c1: imul r9, rsi
    r9 = t25;

    // 0x14007e1c5: xor r9, rax
    r9 = t26;

    // 0x14007e1d2: xor rcx, r9
    rcx = t27;

    // 0x14007e1db: or rcx, rdi
    rcx = t28;

    // 0x14007e1de: sete sil
    rsi = t29;

    // 0x14007e1ec: mov r8, r12
    r8 = v5152;

    // 0x14007e1ef: xor r8, rdi
    r8 = t30;

    // 0x14007e1f2: imul r8, rdi
    r8 = t31;

    // 0x14007e1f6: mov rcx, r8
    rcx = v5368;

    // 0x14007e1f9: shr rcx, 0x3c
    rcx = t32;

    // 0x14007e1fd: mov r9, r8
    r9 = v5368;

    // 0x14007e200: shr r9, 0x20
    r9 = t33;

    // 0x14007e204: shr r9, cl
    r9 = t34;

    // 0x14007e207: xor r9, r8
    r9 = t35;

    // 0x14007e20a: imul r9, rdi
    r9 = t36;

    // 0x14007e20e: xor r9, rax
    r9 = t37;

    // 0x14007e220: sete dil
    rdi = t38;

    // 0x14007e224: mov r11, rdi
    r11 = v5432;

    // 0x14007e231: mov r9, r12
    r9 = v5152;

    // 0x14007e234: xor r9, rdi
    r9 = t39;

    // 0x14007e237: imul r9, rdi
    r9 = t40;

    // 0x14007e23b: mov rcx, r9
    rcx = v5447;

    // 0x14007e23e: shr rcx, 0x3c
    rcx = t41;

    // 0x14007e242: mov r8, r9
    r8 = v5447;

    // 0x14007e245: shr r8, 0x20
    r8 = t42;

    // 0x14007e249: shr r8, cl
    r8 = t43;

    // 0x14007e24c: and r11d, esi
    r11 = t44;

    // 0x14007e253: xor r8, r9
    r8 = t45;

    // 0x14007e256: imul r8, rdi
    r8 = t46;

    // 0x14007e25a: xor r8, rax
    r8 = t47;

    // 0x14007e25d: sub r8, rdx
    r8 = v5506;

    // 0x14007e26a: add rax, r8
    rax = t48;

    // 0x14007e277: mov r9, qword ptr [rbp - 0x58]
    r9 = v2930;

    // 0x14007e27b: mov r8, r9
    r8 = v5533;

    // 0x14007e27e: xor r8, rdi
    r8 = t49;

    // 0x14007e281: imul r8, rdi
    r8 = t50;

    // 0x14007e285: mov rcx, r8
    rcx = v5544;

    // 0x14007e288: shr rcx, 0x3c
    rcx = t51;

    // 0x14007e28c: mov rsi, r8
    rsi = v5544;

    // 0x14007e28f: shr rsi, 0x20
    rsi = t52;

    // 0x14007e293: shr rsi, cl
    rsi = t53;

    // 0x14007e296: imul rax, r11
    rax = t54;

    // 0x14007e29a: add rax, rdx
    rax = v5573;

    // 0x14007e29d: xor rsi, r8
    rsi = t55;

    // 0x14007e2a0: imul rsi, rdi
    rsi = t56;

    // 0x14007e2ae: mov r8, r9
    r8 = v5533;

    // 0x14007e2b1: xor r8, rdi
    r8 = t57;

    // 0x14007e2b4: imul r8, rdi
    r8 = t58;

    // 0x14007e2b8: mov rcx, r8
    rcx = v5607;

    // 0x14007e2bb: shr rcx, 0x3c
    rcx = t59;

    // 0x14007e2bf: mov rdx, r8
    rdx = v5607;

    // 0x14007e2c2: shr rdx, 0x20
    rdx = t60;

    // 0x14007e2c6: shr rdx, cl
    rdx = t61;

    // 0x14007e2c9: xor rdx, r8
    rdx = t62;

    // 0x14007e2cc: imul rdx, rdi
    rdx = t63;

    // 0x14007e2d0: xor rsi, rdx
    rsi = t64;

    // 0x14007e2dd: mov r8, r9
    r8 = v5533;

    // 0x14007e2e0: mov r11, r9
    r11 = v5533;

    // 0x14007e2e3: xor r8, rdi
    r8 = t65;

    // 0x14007e2e6: imul r8, rdi
    r8 = t66;

    // 0x14007e2ea: mov rcx, r8
    rcx = v5667;

    // 0x14007e2ed: shr rcx, 0x3c
    rcx = t67;

    // 0x14007e2f1: mov r9, r8
    r9 = v5667;

    // 0x14007e2f4: shr r9, 0x20
    r9 = t68;

    // 0x14007e2f8: shr r9, cl
    r9 = t69;

    // 0x14007e305: xor rcx, rsi
    rcx = t70;

    // 0x14007e308: xor r9, r8
    r9 = t71;

    // 0x14007e30b: imul r9, rdi
    r9 = t72;

    // 0x14007e30f: xor r9, rdx
    r9 = t73;

    // 0x14007e31c: xor rsi, r9
    rsi = t74;

    // 0x14007e31f: or rsi, rcx
    rsi = t75;

    // 0x14007e32c: mov r8, r11
    r8 = v5658;

    // 0x14007e32f: xor r8, rdi
    r8 = t76;

    // 0x14007e332: imul r8, rdi
    r8 = t77;

    // 0x14007e336: mov rcx, r8
    rcx = v5750;

    // 0x14007e339: shr rcx, 0x3c
    rcx = t78;

    // 0x14007e33d: mov r9, r8
    r9 = v5750;

    // 0x14007e340: shr r9, 0x20
    r9 = t79;

    // 0x14007e344: shr r9, cl
    r9 = t80;

    // 0x14007e347: xor r9, r8
    r9 = t81;

    // 0x14007e34a: imul r9, rdi
    r9 = t82;

    // 0x14007e34e: xor r9, rdx
    r9 = t83;

    // 0x14007e35b: xor rcx, r9
    rcx = t84;

    // 0x14007e35e: mov r12, r13
    r12 = v4649;

    // 0x14007e375: sub r13, rax
    r13 = t85;

    // 0x14007e378: imul r13, rdi
    r13 = v5830;

    // 0x14007e37e: or rcx, rsi
    rcx = t86;

    // 0x14007e381: sete dil
    rdi = t87;

    // 0x14007e385: mov r9, rdi
    r9 = v5856;

    // 0x14007e392: mov rdi, r11
    rdi = v5658;

    // 0x14007e395: xor rdi, rsi
    rdi = t88;

    // 0x14007e398: imul rdi, rsi
    rdi = t89;

    // 0x14007e39c: mov rcx, rdi
    rcx = v5871;

    // 0x14007e39f: shr rcx, 0x3c
    rcx = t90;

    // 0x14007e3a3: mov r8, rdi
    r8 = v5871;

    // 0x14007e3a6: shr r8, 0x20
    r8 = t91;

    // 0x14007e3aa: shr r8, cl
    r8 = t92;

    // 0x14007e3ad: and r9d, r10d
    r9 = t93;

    // 0x14007e3b4: xor r8, rdi
    r8 = t94;

    // 0x14007e3b7: imul r8, rsi
    r8 = t95;

    // 0x14007e3bb: xor r8, rdx
    r8 = t96;

    // 0x14007e3c5: mov rcx, r8
    rcx = v5930;

    // 0x14007e3c8: sub rcx, rax
    rcx = t97;

    // 0x14007e3cb: sub rcx, r13
    rcx = t98;

    // 0x14007e3d8: add r8, rcx
    r8 = t99;

    // 0x14007e3db: imul r8, r9
    r8 = t100;

    // 0x14007e3df: lea rcx, [r8 + r13]
    rcx = t101;

    // 0x14007e3ea: add rcx, rax
    rcx = t102;

    // 0x14007e3f7: sub r14, rcx
    r14 = t103;

    // 0x14007e404: mov rdx, r11
    rdx = v5658;

    // 0x14007e407: mov rdi, r11
    rdi = v5658;

    // 0x14007e40a: xor rdi, rsi
    rdi = t104;

    // 0x14007e40d: imul rdi, rsi
    rdi = t105;

    // 0x14007e411: mov rcx, rdi
    rcx = v6024;

    // 0x14007e414: shr rcx, 0x3c
    rcx = t106;

    // 0x14007e418: mov r9, rdi
    r9 = v6024;

    // 0x14007e41b: shr r9, 0x20
    r9 = t107;

    // 0x14007e41f: shr r9, cl
    r9 = t108;

    // 0x14007e422: xor r9, rdi
    r9 = t109;

    // 0x14007e42f: mov rbx, rdx
    rbx = v6013;

    // 0x14007e432: xor rbx, r11
    rbx = t110;

    // 0x14007e435: imul rbx, r11
    rbx = t111;

    // 0x14007e439: mov rcx, rbx
    rcx = v6071;

    // 0x14007e43c: shr rcx, 0x3c
    rcx = t112;

    // 0x14007e440: mov rdi, rbx
    rdi = v6071;

    // 0x14007e443: shr rdi, 0x20
    rdi = t113;

    // 0x14007e447: shr rdi, cl
    rdi = t114;

    // 0x14007e44a: imul r9, rsi
    r9 = t115;

    // 0x14007e44e: xor rdi, rbx
    rdi = t116;

    // 0x14007e451: imul rdi, r11
    rdi = t117;

    // 0x14007e455: xor rdi, r9
    rdi = t118;

    // 0x14007e462: mov r11, rdx
    r11 = v6013;

    // 0x14007e465: xor r11, rsi
    r11 = t119;

    // 0x14007e468: imul r11, rsi
    r11 = t120;

    // 0x14007e46c: mov rcx, r11
    rcx = v6133;

    // 0x14007e46f: shr rcx, 0x3c
    rcx = t121;

    // 0x14007e473: mov rbx, r11
    rbx = v6133;

    // 0x14007e476: shr rbx, 0x20
    rbx = t122;

    // 0x14007e47a: shr rbx, cl
    rbx = t123;

    // 0x14007e487: xor rcx, rdi
    rcx = t124;

    // 0x14007e48a: xor rbx, r11
    rbx = t125;

    // 0x14007e48d: imul rbx, rsi
    rbx = t126;

    // 0x14007e491: xor rbx, r9
    rbx = t127;

    // 0x14007e49e: xor rsi, rbx
    rsi = t128;

    // 0x14007e4a1: or rsi, rcx
    rsi = t129;

    // 0x14007e4ae: mov r11, rdx
    r11 = v6013;

    // 0x14007e4b1: xor r11, rdi
    r11 = t130;

    // 0x14007e4b4: imul r11, rdi
    r11 = t131;

    // 0x14007e4b8: mov rcx, r11
    rcx = v6216;

    // 0x14007e4bb: shr rcx, 0x3c
    rcx = t132;

    // 0x14007e4bf: mov rbx, r11
    rbx = v6216;

    // 0x14007e4c2: shr rbx, 0x20
    rbx = t133;

    // 0x14007e4c6: shr rbx, cl
    rbx = t134;

    // 0x14007e4c9: xor rbx, r11
    rbx = t135;

    // 0x14007e4cc: imul rbx, rdi
    rbx = t136;

    // 0x14007e4d0: xor rbx, r9
    rbx = t137;

    // 0x14007e4dd: xor rcx, rbx
    rcx = t138;

    // 0x14007e4e0: mov rdi, r15
    rdi = v4267;

    // 0x14007e4f7: or rcx, rsi
    rcx = t139;

    // 0x14007e4fa: sete r10b
    r10 = t140;

    // 0x14007e508: mov r11, rdx
    r11 = v6013;

    // 0x14007e50b: xor r11, rsi
    r11 = t141;

    // 0x14007e50e: imul r11, rsi
    r11 = t142;

    // 0x14007e512: mov rcx, r11
    rcx = v6327;

    // 0x14007e515: shr rcx, 0x3c
    rcx = t143;

    // 0x14007e519: mov rdx, r11
    rdx = v6327;

    // 0x14007e51c: shr rdx, 0x20
    rdx = t144;

    // 0x14007e520: shr rdx, cl
    rdx = t145;

    // 0x14007e523: xor rdx, r11
    rdx = t146;

    // 0x14007e526: imul rdx, rsi
    rdx = t147;

    // 0x14007e52a: xor rdx, r9
    rdx = t148;

    // 0x14007e534: mov rcx, rdx
    rcx = v6367;

    // 0x14007e537: sub rcx, rax
    rcx = t149;

    // 0x14007e53a: sub rcx, r13
    rcx = t150;

    // 0x14007e53d: sub rcx, r8
    rcx = t151;

    // 0x14007e540: sub rcx, r14
    rcx = v6403;

    // 0x14007e54d: add r11, rcx
    r11 = t152;

    // 0x14007e550: mov r9, r10
    r9 = v6314;

    // 0x14007e560: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3834;

    // 0x14007e56b: mov rcx, rbx
    rcx = v6449;

    // 0x14007e572: mov r15, rbx
    r15 = v6449;

    // 0x14007e57c: mov r10, qword ptr [rbp - 0x28]
    r10 = v4191;

    // 0x14007e58e: mov rcx, r15
    rcx = v6498;

    // 0x14007e591: sub rcx, rax
    rcx = t153;

    // 0x14007e594: sub rcx, r13
    rcx = t154;

    // 0x14007e597: sub rcx, r8
    rcx = t155;

    // 0x14007e59e: mov rbx, r9
    rbx = v6431;

    // 0x14007e5a8: sub rcx, r14
    rcx = v6523;

    // 0x14007e5ab: sub rcx, r11
    rcx = v6548;

    // 0x14007e5b8: add rsi, rcx
    rsi = t156;

    // 0x14007e5bb: add rax, qword ptr [rbp - 0x80]
    rax = t157;

    // 0x14007e5bf: add rax, qword ptr [rbp - 0x90]
    rax = t158;

    // 0x14007e5c6: add rax, r14
    rax = v6582;

    // 0x14007e5c9: add rax, r11
    rax = v6590;

    // 0x14007e5d6: add rcx, rax
    rcx = t159;

    // 0x14007e5e1: add rcx, rsi
    rcx = v6608;

    // 0x14007e5e8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5009;

    // 0x14007e5f3: mov rax, qword ptr [rbp - 0xb0]
    rax = v4911;

    // 0x14007e5fa: or rax, qword ptr [rbp - 0x10]
    rax = t160;

    // 0x14007e5fe: or rdx, rax
    rdx = t161;

    // 0x14007e60f: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x14007e613: mov rcx, rax
    rcx = v6688;

    // 0x14007e616: imul rcx, r11
    rcx = t162;

    // 0x14007e61a: imul rdx, rax
    rdx = t163;

    // 0x14007e61e: mov r9, rax
    r9 = v6688;

    // 0x14007e625: imul rax, rdx
    rax = t164;

    // 0x14007e633: imul rdx, r14
    rdx = t165;

    // 0x14007e637: add rdx, rcx
    rdx = t166;

    // 0x14007e647: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2945;

    // 0x14007e65f: imul r8, r9
    r8 = t167;

    // 0x14007e663: add r8, rax
    r8 = t168;

    // 0x14007e666: add rcx, r8
    rcx = t169;

    // 0x14007e669: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6765;

    // 0x14007e672: add r11, r8
    r11 = t170;

    // 0x14007e675: sub r11, rcx
    r11 = t171;

    // 0x14007e682: add r13, r11
    r13 = t172;

    // 0x14007e685: add r8, qword ptr [rbp - 0xf0]
    r8 = t173;

    // 0x14007e68c: imul r9, r14
    r9 = t174;

    // 0x14007e690: sub rax, rcx
    rax = t175;

    // 0x14007e693: add rax, r9
    rax = t176;

    // 0x14007e696: sub r8, rcx
    r8 = t177;

    // 0x14007e699: add rcx, rdx
    rcx = t178;

    // 0x14007e69c: imul r13, qword ptr [rbp - 0x50]
    r13 = t179;

    // 0x14007e6a1: sub r8, r13
    r8 = t180;

    // 0x14007e6a4: sub rax, r13
    rax = t181;

    // 0x14007e6a7: add rcx, r13
    rcx = t182;

    // 0x14007e6af: sub rax, r8
    rax = v6863;

    // 0x14007e6b2: add rcx, r8
    rcx = v6871;

    // 0x14007e6b5: or r10, rbx
    r10 = v6535;

    // 0x14007e6bc: mov r9, r10
    r9 = v6899;

    // 0x14007e6c3: add rcx, rax
    rcx = v6891;

    // 0x14007e6cc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3770;

    // 0x14007e6d3: mov esi, edx
    rsi = t183;

    // 0x14007e6d5: and esi, r8d
    rsi = t184;

    // 0x14007e6d8: lea eax, [rdx + 0x7ffffff8]
    rax = t185;

    // 0x14007e6de: and eax, r8d
    rax = t186;

    // 0x14007e6e1: mov rbx, rdx
    rbx = v6933;

    // 0x14007e6e4: mov rdi, rdx
    rdi = v6933;

    // 0x14007e6e7: shr rbx, 0x1f
    rbx = t187;

    // 0x14007e6eb: mov r14d, ebx
    r14 = t188;

    // 0x14007e6ee: and r14d, r8d
    r14 = t189;

    // 0x14007e6f5: seta dl
    rdx = t190;

    // 0x14007e6f8: add ebx, r8d
    rbx = t191;

    // 0x14007e6fb: add ebx, edx
    rbx = t192;

    // 0x14007e6fd: and r8d, ebx
    r8 = t193;

    // 0x14007e700: shl rbx, 0x1f
    rbx = t194;

    // 0x14007e704: or rax, rbx
    rax = t195;

    // 0x14007e707: shr rdi, 0x3e
    rdi = t196;

    // 0x14007e70e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x14007e715: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6631;

    // 0x14007e720: seta cl
    rcx = t197;

    // 0x14007e723: or dl, cl
    rdx = t198;

    // 0x14007e725: add dl, dil
    rdx = t199;

    // 0x14007e732: and rcx, rax
    rcx = t200;

    // 0x14007e735: dec dl
    rdx = t201;

    // 0x14007e737: movzx eax, dl
    rax = t202;

    // 0x14007e73a: shl rax, 0x3e
    rax = t203;

    // 0x14007e73e: or rcx, rax
    rcx = t204;

    // 0x14007e741: mov rax, r12
    rax = v5806;

    // 0x14007e74e: or r10, qword ptr [rbp - 0xf8]
    r10 = v3688;

    // 0x14007e755: or r10, r9
    r10 = v7141;

    // 0x14007e758: mov rax, qword ptr [rbp - 0x58]
    rax = v2930;

    // 0x14007e75c: sub rax, rcx
    rax = t205;

    // 0x14007e75f: imul rax, r10
    rax = v7157;

    // 0x14007e763: add rax, rcx
    rax = t206;

    // 0x14007e766: mov rdi, rax
    rdi = v7169;

    // 0x14007e773: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4709;

    // 0x14007e77a: mov rsi, r8
    rsi = v7181;

    // 0x14007e784: mov rcx, rsi
    rcx = v7192;

    // 0x14007e78b: mov rdx, rsi
    rdx = v7192;

    // 0x14007e792: shr rdx, cl
    rdx = v7207;

    // 0x14007e7ad: mov rcx, r8
    rcx = v7241;

    // 0x14007e7b4: mov rbx, r8
    rbx = v7241;

    // 0x14007e7f3: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3820;

    // 0x14007e808: mov rdx, r13
    rdx = v7320;

    // 0x14007e819: mov r14, r13
    r14 = v7320;

    // 0x14007e81f: mov rdi, rax
    rdi = v7310;

    // 0x14007e82c: mov r8, r13
    r8 = v7320;

    // 0x14007e867: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5477;

    // 0x14007e86b: or rdi, qword ptr [rbp - 0x18]
    rdi = t207;

    // 0x14007e87a: sub rcx, rdx
    rcx = v7464;

    // 0x14007e880: mov rsi, rcx
    rsi = v7476;

    // 0x14007e883: imul rsi, rdi
    rsi = t208;

    // 0x14007e895: sub rdi, rsi
    rdi = t209;

    // 0x14007e898: sub rdi, rdx
    rdi = v7496;

    // 0x14007e89b: add rdi, rax
    rdi = t210;

    // 0x14007e89e: add rdx, r9
    rdx = v7322;

    // 0x14007e8a1: sub rcx, rsi
    rcx = t211;

    // 0x14007e8a4: add rdx, rsi
    rdx = t212;

    // 0x14007e8a7: mov r12, qword ptr [rbp - 0x50]
    r12 = v5901;

    // 0x14007e8ab: imul rdi, r12
    rdi = t213;

    // 0x14007e8af: sub rcx, rdi
    rcx = t214;

    // 0x14007e8b2: add rdx, rdi
    rdx = t215;

    // 0x14007e8bf: add rax, rdx
    rax = t216;

    // 0x14007e8c2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6899;

    // 0x14007e8c6: or rdx, qword ptr [rbp - 8]
    rdx = v6283;

    // 0x14007e8ce: add rax, rcx
    rax = v7568;

    // 0x14007e921: mov r8, qword ptr [rbp - 0x68]
    r8 = v2958;

    // 0x14007e925: add r8, rcx
    r8 = v7683;

    // 0x14007e928: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6668;

    // 0x14007e92c: imul rsi, r8
    rsi = t217;

    // 0x14007e930: sub rcx, rsi
    rcx = t218;

    // 0x14007e933: mov rbx, rsi
    rbx = v7699;

    // 0x14007e936: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4518;

    // 0x14007e93d: lea rsi, [rcx + r9]
    rsi = t219;

    // 0x14007e941: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7715;

    // 0x14007e958: add r9, rcx
    r9 = t220;

    // 0x14007e95b: add rbx, rsi
    rbx = t221;

    // 0x14007e95e: sub r9, rsi
    r9 = t222;

    // 0x14007e961: add rax, rbx
    rax = t223;

    // 0x14007e964: mov rcx, r8
    rcx = v7689;

    // 0x14007e967: sub rcx, rbx
    rcx = t224;

    // 0x14007e96a: imul r9, r12
    r9 = t225;

    // 0x14007e96e: add rax, r9
    rax = t226;

    // 0x14007e971: sub rcx, r9
    rcx = t227;

    // 0x14007e978: add rcx, rax
    rcx = v7777;

    // 0x14007e982: mov rax, qword ptr [rbp - 0x78]
    rax = v2973;

    // 0x14007e990: imul rcx, rax
    rcx = t228;

    // 0x14007e998: add rcx, rax
    rcx = v7816;

    // 0x14007e9ac: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2986;

    // 0x14007e9b3: imul rax, rcx
    rax = t229;

    // 0x14007e9bb: add rax, rcx
    rax = v7849;

    // 0x14007e9c5: mov rax, qword ptr [rbp - 0x108]
    rax = v3025;

    // 0x14007e9cc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3834;

    // 0x14007e9d0: sub rax, rcx
    rax = t230;

    // 0x14007e9d3: imul rax, r10
    rax = v7882;

    // 0x14007e9d7: add rax, rcx
    rax = t231;

    // 0x14007e9f2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5130;

    // 0x14007e9fa: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5930;

    // 0x14007ea01: sub rdx, rcx
    rdx = v7929;

    // 0x14007ea0e: add rax, rdx
    rax = t232;

    // 0x14007ea11: imul rax, r12
    rax = t233;

    // 0x14007ea15: add rax, rcx
    rax = v7949;

    // 0x14007ea18: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6367;

    // 0x14007ea1f: sub rdx, rax
    rdx = t234;

    // 0x14007ea2c: add rcx, rdx
    rcx = t235;

    // 0x14007ea37: sub r15, rax
    r15 = t236;

    // 0x14007ea3a: sub r15, rcx
    r15 = v7985;

    // 0x14007ea47: add rdx, r15
    rdx = t237;

    // 0x14007ea4f: add rax, qword ptr [rbp - 0x80]
    rax = t238;

    // 0x14007ea53: add rax, rcx
    rax = v8015;

    // 0x14007ea60: add rcx, rax
    rcx = t239;

    // 0x14007ea63: add rcx, rdx
    rcx = v8033;

    // 0x14007ea77: mov rcx, rsi
    rcx = v7923;

    // 0x14007ea88: add rdx, rax
    rdx = v8068;

    // 0x14007ea8b: imul rdx, qword ptr [rbp - 0x10]
    rdx = t240;

    // 0x14007ea9e: sub rax, rdx
    rax = t241;

    // 0x14007eaa1: add rsi, rax
    rsi = t242;

    // 0x14007eaa4: imul rsi, r12
    rsi = t243;

    // 0x14007eaa8: sub rax, rsi
    rax = t244;

    // 0x14007eab5: add rdi, rax
    rdi = t245;

    // 0x14007eabd: sub rax, rdi
    rax = v8108;

    // 0x14007eac5: add rcx, qword ptr [rbp - 0x40]
    rcx = v2945;

    // 0x14007eac9: add rcx, rdx
    rcx = t246;

    // 0x14007eacc: add rcx, rsi
    rcx = t247;

    // 0x14007eacf: add rcx, rdi
    rcx = v8158;

    // 0x14007ead2: add rcx, rax
    rcx = v8166;

    // 0x14007eadf: add rax, rcx
    rax = t248;

    // 0x14007eae2: add rax, qword ptr [rbp - 0x38]
    rax = t249;

    // 0x14007eae6: mov r12, r11
    r12 = v7051;

    // 0x14007eaf0: pop rbp
    rbp = v2057;

    // 0x1403b9445: mov rsp, r12
    rsp = v8200;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6923;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7177;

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
    rax = v7797;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7828;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7859;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7894;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b9455: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x1403a6966: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141668bb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141668bc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14007d92f: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14007d93e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x5f;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xc;
    *(uint8_t*)0x7fff001fedb4 = 0x46;
    *(uint8_t*)0x7fff001fedb3 = 0x4;
    *(uint8_t*)0x7fff001fedb2 = 0x39;
    *(uint8_t*)0x7fff001fedb1 = 0x60;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14007d947: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t334;
    *(uint8_t*)0x7fff001fee06 = t335;
    *(uint8_t*)0x7fff001fee05 = t336;
    *(uint8_t*)0x7fff001fee04 = t337;
    *(uint8_t*)0x7fff001fee03 = t338;
    *(uint8_t*)0x7fff001fee02 = t339;
    *(uint8_t*)0x7fff001fee01 = t340;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14007d950: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14007d97a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3c04bb91d26c1504;

    // 0x14007d9b7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14007d9c6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t348;
    *(uint8_t*)0x7fff001fedde = t349;
    *(uint8_t*)0x7fff001feddd = t350;
    *(uint8_t*)0x7fff001feddc = t351;
    *(uint8_t*)0x7fff001feddb = t352;
    *(uint8_t*)0x7fff001fedda = t353;
    *(uint8_t*)0x7fff001fedd9 = t354;
    *(uint64_t*)0x7fff001fedd8 = v2930;

    // 0x14007d9db: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v2945;

    // 0x14007d9e7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2958;

    // 0x14007d9fb: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v2973;

    // 0x14007da07: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t362;
    *(uint8_t*)0x7fff001fed36 = t363;
    *(uint8_t*)0x7fff001fed35 = t364;
    *(uint8_t*)0x7fff001fed34 = t365;
    *(uint8_t*)0x7fff001fed33 = t366;
    *(uint8_t*)0x7fff001fed32 = t367;
    *(uint8_t*)0x7fff001fed31 = t368;
    *(uint64_t*)0x7fff001fed30 = v2986;

    // 0x14007da16: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t369;
    *(uint8_t*)0x7fff001fed46 = t370;
    *(uint8_t*)0x7fff001fed45 = t371;
    *(uint8_t*)0x7fff001fed44 = t372;
    *(uint8_t*)0x7fff001fed43 = t373;
    *(uint8_t*)0x7fff001fed42 = t374;
    *(uint8_t*)0x7fff001fed41 = t375;
    *(uint64_t*)0x7fff001fed40 = v2999;

    // 0x14007da25: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t376;
    *(uint8_t*)0x7fff001fee0e = t377;
    *(uint8_t*)0x7fff001fee0d = t378;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint8_t*)0x7fff001fee0b = t380;
    *(uint8_t*)0x7fff001fee0a = t381;
    *(uint8_t*)0x7fff001fee09 = t382;
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x14007da31: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t383;
    *(uint8_t*)0x7fff001fed2e = t384;
    *(uint8_t*)0x7fff001fed2d = t385;
    *(uint8_t*)0x7fff001fed2c = t386;
    *(uint8_t*)0x7fff001fed2b = t387;
    *(uint8_t*)0x7fff001fed2a = t388;
    *(uint8_t*)0x7fff001fed29 = t389;
    *(uint64_t*)0x7fff001fed28 = v3025;

    // 0x14007da42: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fed17 = t355;
    *(uint8_t*)0x7fff001fed16 = t356;
    *(uint8_t*)0x7fff001fed15 = t357;
    *(uint8_t*)0x7fff001fed14 = t358;
    *(uint8_t*)0x7fff001fed13 = t359;
    *(uint8_t*)0x7fff001fed12 = t360;
    *(uint8_t*)0x7fff001fed11 = t361;
    *(uint64_t*)0x7fff001fed10 = v2973;

    // 0x14007da7a: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001fed17 = t390;
    *(uint8_t*)0x7fff001fed16 = t391;
    *(uint8_t*)0x7fff001fed15 = t392;
    *(uint8_t*)0x7fff001fed14 = t393;
    *(uint8_t*)0x7fff001fed13 = t394;
    *(uint8_t*)0x7fff001fed12 = t395;
    *(uint8_t*)0x7fff001fed11 = t396;
    *(uint64_t*)0x7fff001fed10 = v2897;

    // 0x14007dab2: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed17 = t397;
    *(uint8_t*)0x7fff001fed16 = t398;
    *(uint8_t*)0x7fff001fed15 = t399;
    *(uint8_t*)0x7fff001fed14 = t400;
    *(uint8_t*)0x7fff001fed13 = t401;
    *(uint8_t*)0x7fff001fed12 = t402;
    *(uint8_t*)0x7fff001fed11 = t403;
    *(uint64_t*)0x7fff001fed10 = v2971;

    // 0x14007daea: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x14007db22: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed17 = t348;
    *(uint8_t*)0x7fff001fed16 = t349;
    *(uint8_t*)0x7fff001fed15 = t350;
    *(uint8_t*)0x7fff001fed14 = t351;
    *(uint8_t*)0x7fff001fed13 = t352;
    *(uint8_t*)0x7fff001fed12 = t353;
    *(uint8_t*)0x7fff001fed11 = t354;
    *(uint64_t*)0x7fff001fed10 = v2930;

    // 0x14007db5e: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed17 = t404;
    *(uint8_t*)0x7fff001fed16 = t405;
    *(uint8_t*)0x7fff001fed15 = t406;
    *(uint8_t*)0x7fff001fed14 = t407;
    *(uint8_t*)0x7fff001fed13 = t408;
    *(uint8_t*)0x7fff001fed12 = t409;
    *(uint8_t*)0x7fff001fed11 = t410;
    *(uint64_t*)0x7fff001fed10 = v3350;

    // 0x14007db96: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fed17 = t362;
    *(uint8_t*)0x7fff001fed16 = t363;
    *(uint8_t*)0x7fff001fed15 = t364;
    *(uint8_t*)0x7fff001fed14 = t365;
    *(uint8_t*)0x7fff001fed13 = t366;
    *(uint8_t*)0x7fff001fed12 = t367;
    *(uint8_t*)0x7fff001fed11 = t368;
    *(uint64_t*)0x7fff001fed10 = v2986;

    // 0x14007dbce: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed17 = t369;
    *(uint8_t*)0x7fff001fed16 = t370;
    *(uint8_t*)0x7fff001fed15 = t371;
    *(uint8_t*)0x7fff001fed14 = t372;
    *(uint8_t*)0x7fff001fed13 = t373;
    *(uint8_t*)0x7fff001fed12 = t374;
    *(uint8_t*)0x7fff001fed11 = t375;
    *(uint64_t*)0x7fff001fed10 = v2999;

    // 0x14007dbf6: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x14007dc0d: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14007dc48: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3608;

    // 0x14007dc60: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3641;

    // 0x14007dc64: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed17 = 0x9a;
    *(uint8_t*)0x7fff001fed16 = 0x47;
    *(uint8_t*)0x7fff001fed15 = 0xcb;
    *(uint8_t*)0x7fff001fed14 = 0xcf;
    *(uint8_t*)0x7fff001fed13 = 0x51;
    *(uint8_t*)0x7fff001fed12 = 0xa9;
    *(uint8_t*)0x7fff001fed11 = 0x9f;
    *(uint64_t*)0x7fff001fed10 = v3581;

    // 0x14007dc74: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc362406ef2258e2f;

    // 0x14007dc7a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3688;

    // 0x14007dc8d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc362406ef2258e30;

    // 0x14007dc93: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3718;

    // 0x14007dca7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x8e;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0x19;
    *(uint8_t*)0x7fff001fedec = 0x73;
    *(uint8_t*)0x7fff001fedeb = 0xb0;
    *(uint8_t*)0x7fff001fedea = 0xc5;
    *(uint8_t*)0x7fff001fede9 = 0xc;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x14007dcca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t411;
    *(uint8_t*)0x7fff001fed56 = t412;
    *(uint8_t*)0x7fff001fed55 = t413;
    *(uint8_t*)0x7fff001fed54 = t414;
    *(uint8_t*)0x7fff001fed53 = t415;
    *(uint8_t*)0x7fff001fed52 = t416;
    *(uint8_t*)0x7fff001fed51 = t417;
    *(uint64_t*)0x7fff001fed50 = v3770;

    // 0x14007dd88: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0x47;
    *(uint8_t*)0x7fff001fedc5 = 0xcb;
    *(uint8_t*)0x7fff001fedc4 = 0xcf;
    *(uint8_t*)0x7fff001fedc3 = 0x51;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x9f;
    *(uint64_t*)0x7fff001fedc0 = v3834;

    // 0x14007ddae: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3940;

    // 0x14007ddd0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3820;

    // 0x14007de2a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a10bb5d6715589f;

    // 0x14007de3a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4191;

    // 0x14007df05: cmp r8, rsi
    *(bytes<0>*)<sym> = v4443;

    // 0x14007df0f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007df23: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x51;
    *(uint8_t*)0x7fff001fed4e = 0x5a;
    *(uint8_t*)0x7fff001fed4d = 0x8;
    *(uint8_t*)0x7fff001fed4c = 0xd0;
    *(uint8_t*)0x7fff001fed4b = 0x96;
    *(uint8_t*)0x7fff001fed4a = 0x27;
    *(uint8_t*)0x7fff001fed49 = 0xa3;
    *(uint64_t*)0x7fff001fed48 = v4518;

    // 0x14007df7b: mov qword ptr [rax + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4619;

    // 0x14007e04e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xe9;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xce;
    *(uint8_t*)0x7fff001fed5b = 0xad;
    *(uint8_t*)0x7fff001fed5a = 0xe;
    *(uint8_t*)0x7fff001fed59 = 0x34;
    *(uint64_t*)0x7fff001fed58 = v4860;

    // 0x14007e077: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4911;

    // 0x14007e088: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4709;

    // 0x14007e0c7: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x14007e10f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5f53ffd438a3bf57;

    // 0x14007e115: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5113;

    // 0x14007e129: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5130;

    // 0x14007e21d: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14007e24c: and r11d, esi
    *(bytes<0>*)<sym> = t419;

    // 0x14007e24f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
    *(uint64_t*)0x7fff001fee20 = v5477;

    // 0x14007e367: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5810;

    // 0x14007e3ad: and r9d, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x14007e3b0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t428;
    *(uint8_t*)0x7fff001fede6 = t429;
    *(uint8_t*)0x7fff001fede5 = t430;
    *(uint8_t*)0x7fff001fede4 = t431;
    *(uint8_t*)0x7fff001fede3 = t432;
    *(uint8_t*)0x7fff001fede2 = t433;
    *(uint8_t*)0x7fff001fede1 = t434;
    *(uint64_t*)0x7fff001fede0 = v5901;

    // 0x14007e3be: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v5930;

    // 0x14007e3e3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v5980;

    // 0x14007e4ec: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6283;

    // 0x14007e52d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v6367;

    // 0x14007e5a1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6431;

    // 0x14007e5dd: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6480;

    // 0x14007e5e4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t456;
    *(uint8_t*)0x7fff001fedfe = t457;
    *(uint8_t*)0x7fff001fedfd = t458;
    *(uint8_t*)0x7fff001fedfc = t459;
    *(uint8_t*)0x7fff001fedfb = t460;
    *(uint8_t*)0x7fff001fedfa = t461;
    *(uint8_t*)0x7fff001fedf9 = t462;
    *(uint64_t*)0x7fff001fedf8 = v6631;

    // 0x14007e601: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v6668;

    // 0x14007e6bf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6899;

    // 0x14007e6d3: mov esi, edx
    *(bytes<0>*)<sym> = t470;

    // 0x14007e6d5: and esi, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14007e6d8: lea eax, [rdx + 0x7ffffff8]
    *(bytes<0>*)<sym> = t472;

    // 0x14007e6de: and eax, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x14007e6eb: mov r14d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x14007e6ee: and r14d, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x14007e6f3: cmp esi, eax
    *(bytes<0>*)<sym> = t476;

    // 0x14007e6f8: add ebx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x14007e6fb: add ebx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x14007e6fd: and r8d, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x14007e70b: cmp r14d, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x14007e719: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v7053;

    // 0x14007e71c: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v6923;

    // 0x14007e737: movzx eax, dl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x14007e795: mov qword ptr [r11 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t497;
    *(uint8_t*)0x7fff001feece = t498;
    *(uint8_t*)0x7fff001feecd = t499;
    *(uint8_t*)0x7fff001feecc = t500;
    *(uint8_t*)0x7fff001feecb = t501;
    *(uint8_t*)0x7fff001feeca = t502;
    *(uint8_t*)0x7fff001feec9 = t503;
    *(uint64_t*)0x7fff001feec8 = v7177;

    // 0x14007e837: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x14007e86f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t504;
    *(uint8_t*)0x7fff001fee26 = t505;
    *(uint8_t*)0x7fff001fee25 = t506;
    *(uint8_t*)0x7fff001fee24 = t507;
    *(uint8_t*)0x7fff001fee23 = t508;
    *(uint8_t*)0x7fff001fee22 = t509;
    *(uint8_t*)0x7fff001fee21 = t510;
    *(uint64_t*)0x7fff001fee20 = v7439;

    // 0x14007e8d1: mov qword ptr [r11 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t511;
    *(uint8_t*)0x7fff001feeee = t512;
    *(uint8_t*)0x7fff001feeed = t513;
    *(uint8_t*)0x7fff001feeec = t514;
    *(uint8_t*)0x7fff001feeeb = t515;
    *(uint8_t*)0x7fff001feeea = t516;
    *(uint8_t*)0x7fff001feee9 = t517;
    *(uint64_t*)0x7fff001feee8 = v7589;

    // 0x14007e906: cmp r13, r14
    *(bytes<0>*)<sym> = 0xfffffff4e67c4c85;

    // 0x14007e97b: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v7797;

    // 0x14007e99b: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t525;
    *(uint8_t*)0x7fff001fef46 = t526;
    *(uint8_t*)0x7fff001fef45 = t527;
    *(uint8_t*)0x7fff001fef44 = t528;
    *(uint8_t*)0x7fff001fef43 = t529;
    *(uint8_t*)0x7fff001fef42 = t530;
    *(uint8_t*)0x7fff001fef41 = t531;
    *(uint64_t*)0x7fff001fef40 = v7828;

    // 0x14007e9be: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t532;
    *(uint8_t*)0x7fff001fef66 = t533;
    *(uint8_t*)0x7fff001fef65 = t534;
    *(uint8_t*)0x7fff001fef64 = t535;
    *(uint8_t*)0x7fff001fef63 = t536;
    *(uint8_t*)0x7fff001fef62 = t537;
    *(uint8_t*)0x7fff001fef61 = t538;
    *(uint64_t*)0x7fff001fef60 = v7859;

    // 0x14007e9da: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v7894;

    // 0x14007ea66: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v8041;

    // 0x1403b9448: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1403b944d;

    // 0x1403b9455: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1403b9459;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t553;
    *(uint8_t*)0x515a08d09627a36c = t553;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t554;
    *(uint8_t*)0x515a08d09627a36c = t554;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t555;
    *(uint8_t*)0x515a08d09627a36c = t555;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t556;
    *(uint8_t*)0x515a08d09627a36c = t556;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t557;
    *(uint8_t*)0x515a08d09627a36c = t557;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t558;
    *(uint8_t*)0x515a08d09627a36c = t558;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t559;
    *(uint8_t*)0x515a08d09627a36c = t559;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t560;
    *(uint8_t*)0x515a08d09627a36c = t560;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t561;
    *(uint8_t*)0x515a08d09627a36c = t561;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t562;
    *(uint8_t*)0x515a08d09627a36c = t562;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t563;
    *(uint8_t*)0x515a08d09627a36c = t563;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t564;
    *(uint8_t*)0x515a08d09627a36c = t564;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t565;
    *(uint8_t*)0x515a08d09627a36c = t565;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t566;
    *(uint8_t*)0x515a08d09627a36c = t566;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t567;
    *(uint8_t*)0x515a08d09627a36c = t567;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t568;
    *(uint8_t*)0x515a08d09627a36c = t568;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t569;
    *(uint8_t*)0x515a08d09627a36c = t569;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t570;
    *(uint8_t*)0x515a08d09627a36c = t570;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t571;
    *(uint8_t*)0x515a08d09627a36c = t571;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t572;
    *(uint8_t*)0x515a08d09627a36c = t572;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t573;
    *(uint8_t*)0x515a08d09627a36c = t573;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t574;
    *(uint8_t*)0x515a08d09627a36c = t574;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t575;
    *(uint8_t*)0x515a08d09627a36c = t575;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t576;
    *(uint8_t*)0x515a08d09627a36c = t576;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t577;
    *(uint8_t*)0x515a08d09627a36c = t577;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t578;
    *(uint8_t*)0x515a08d09627a36c = t578;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t579;
    *(uint8_t*)0x515a08d09627a36c = t579;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t580;
    *(uint8_t*)0x515a08d09627a36c = t580;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t581;
    *(uint8_t*)0x515a08d09627a36c = t581;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t582;
    *(uint8_t*)0x515a08d09627a36c = t582;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t583;
    *(uint8_t*)0x515a08d09627a36c = t583;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t584;
    *(uint8_t*)0x515a08d09627a36c = t584;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t585;
    *(uint8_t*)0x515a08d09627a36c = t585;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t586;
    *(uint8_t*)0x515a08d09627a36c = t586;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t587;
    *(uint8_t*)0x515a08d09627a36c = t587;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t588;
    *(uint8_t*)0x515a08d09627a36c = t588;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t589;
    *(uint8_t*)0x515a08d09627a36c = t589;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t590;
    *(uint8_t*)0x515a08d09627a36c = t590;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t591;
    *(uint8_t*)0x515a08d09627a36c = t591;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t592;
    *(uint8_t*)0x515a08d09627a36c = t592;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t593;
    *(uint8_t*)0x515a08d09627a36c = t593;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t594;
    *(uint8_t*)0x515a08d09627a36c = t594;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t595;
    *(uint8_t*)0x515a08d09627a36c = t595;
```
