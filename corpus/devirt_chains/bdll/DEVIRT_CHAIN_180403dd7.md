# Devirtualized pseudocode — chain bdll_180403dd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403dd7` |
| seed | `0x1afbf88fdf4cbdd2` |
| insns_emulated | `3689` |
| expected_insns | `1012` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30462127` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 6394 |
| stmts after lifting | 2201 |
| constant-only writes before fold | 1315 |
| constant-only writes after fold  | 1315 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30462129
```

## CSE common sub-expressions

```
    t1 = (v5278 ^ v5274)
    t2 = (v5280 * v5274)
    t3 = (v5291 >> 0x3c)
    t4 = (v5300 >> 0x20)
    t5 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
    t6 = (v5318 ^ v5316)
    t7 = (v5320 * v5316)
    t8 = (v5331 >> 0x3c)
    t9 = (v5340 >> 0x20)
   t10 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t11 = (v5309 ^ v5287)
   t12 = (v5356 * v5274)
   t13 = (v5349 ^ v5327)
   t14 = (v5367 * v5316)
   t15 = (v5374 ^ v5363)
   t16 = (v5385 ^ v5378)
   t17 = (v5396 ^ v5394)
   t18 = (v5398 * v5394)
   t19 = (v5409 >> 0x3c)
   t20 = (v5418 >> 0x20)
   t21 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t22 = (v5427 ^ v5405)
   t23 = (v5434 * v5394)
   t24 = (v5441 ^ v5363)
   t25 = (v5452 ^ v5445)
   t26 = (v5463 ^ v5461)
   t27 = (v5465 * v5461)
   t28 = (v5476 >> 0x3c)
   t29 = (v5485 >> 0x20)
   t30 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t31 = (v5454 | v5387)
   t32 = (v5494 ^ v5472)
   t33 = (v5508 * v5461)
   t34 = (v5515 ^ v5363)
   t35 = (v5526 ^ v5519)
   t36 = (v5528 | v5501)
   t37 = concat(0x0, ((v5590 == 1) ? 0x1 : 0x0))
   t38 = (v5596 ^ v5594)
   t39 = (v5598 * v5594)
   t40 = (v5609 >> 0x3c)
   t41 = (v5618 >> 0x20)
   t42 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t43 = (v5627 ^ v5605)
   t44 = (v5658 * v5594)
   t45 = (v5665 ^ v5363)
   t46 = (v5669 + v4971)
   t47 = (v5708 + v5700)
   t48 = (v5796 - v5276)
   t49 = (v5819 + v5276)
   t50 = (v5833 - v5823)
   t51 = (v5850 + v5840)
   t52 = (v5877 - v5848)
   t53 = zext<?>(v5935)
   t54 = (v5960 - v5952)
   t55 = (v5978 - v5952)
   t56 = (v6066 - v5875)
   t57 = (v6076 + v5875)
   t58 = (v6088 - v6080)
   t59 = (v6104 - v6080)
   t60 = (v6102 - v5976)
   t61 = concat(extract<63:8>(v6047), 0x1)
   t62 = (v6208 + v5976)
   t63 = (v6576 - v6554)
   t64 = (v6590 - v6554)
   t65 = (v6592 - v6586)
   t66 = (v6586 + v6554)
   t67 = (v6751 >> 0x19)
   t68 = zext<?>(v6762)
   t69 = zext<?>(v6765)
   t70 = zext<?>(v6829)
   t71 = (v6841 << 0x19)
   t72 = zext<?>(v6858)
   t73 = zext<?>(v6861)
   t74 = (v6862 | v6851)
   t75 = zext<?>(v6876)
   t76 = zext<?>(v6884)
   t77 = (v6892 >> 0x32)
   t78 = concat(0x0, extract<15:0>(v6894))
   t79 = zext<?>(v6949)
   t80 = (v6950 << 0x32)
   t81 = zext<?>(v6967)
   t82 = zext<?>(v6975)
   t83 = (v6869 & v6984)
   t84 = (v6986 | v6958)
   t85 = (v7000 & v6993)
   t86 = (v6993 >> 0x26)
   t87 = zext<?>(v7016)
   t88 = (v7009 * v7021)
   t89 = extract<127:64>((zext<?>(v7009) * 0x638d4c000000000))
   t90 = (v7034 * v7032)
   t91 = extract<127:64>((zext<?>(v7034) * 0xa824216d5818e353))
   t92 = zext<?>(v7041)
   t93 = zext<?>(v7050)
   t94 = (v7036 + v7028)
   t95 = zext<?>(v7067)
   t96 = zext<?>(v7078)
   t97 = zext<?>(v7081)
   t98 = zext<?>(v7089)
   t99 = zext<?>(v7098)
  t100 = zext<?>(v7101)
  t101 = zext<?>(v7109)
  t102 = zext<?>(v7118)
  t103 = zext<?>(v7121)
  t104 = zext<?>(v7130)
  t105 = (v7138 >> 0x19)
  t106 = (v7147 >> 0x18)
  t107 = zext<?>(v7156)
  t108 = concat(0x0, ((v7173 == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v7198)
  t111 = zext<?>(v7209)
  t112 = zext<?>(v7214)
  t113 = zext<?>(v7222)
  t114 = zext<?>(v7231)
  t115 = zext<?>(v7242)
  t116 = (v7232 << 0x19)
  t117 = (v7250 | v7131)
  t118 = zext<?>(v7264)
  t119 = (v7272 >> 0x32)
  t120 = zext<?>(v7281)
  t121 = (v7059 >> 0x31)
  t122 = zext<?>(v7296)
  t123 = concat(0x0, ((v7316 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v7320)
  t125 = concat(0x0, ((v7337 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v7345)
  t127 = concat(0x0, (((~(v7362) & ~(v7366)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7448)
  t129 = zext<?>(v7456)
  t130 = concat(0x0, ((v7477 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7481)
  t132 = zext<?>(v7489)
  t133 = zext<?>(v7497)
  t134 = zext<?>(v7505)
  t135 = zext<?>(v7514)
  t136 = (v7257 & v7523)
  t137 = zext<?>(v7532)
  t138 = (v7533 << 0x32)
  t139 = (v7525 | v7541)
  t140 = -(v7548)
  t141 = (v7594 - v7548)
  t142 = zext<?>(v7663)
  t143 = (v7664 ^ v7631)
  t144 = (v7668 - v7604)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2247)
  t202 = extract<55:48>(v2247)
  t203 = extract<47:40>(v2247)
  t204 = extract<39:32>(v2247)
  t205 = extract<31:24>(v2247)
  t206 = extract<23:16>(v2247)
  t207 = extract<15:8>(v2247)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2805)
  t230 = extract<55:48>(v2805)
  t231 = extract<47:40>(v2805)
  t232 = extract<39:32>(v2805)
  t233 = extract<31:24>(v2805)
  t234 = extract<23:16>(v2805)
  t235 = extract<15:8>(v2805)
  t236 = extract<63:56>(v2974)
  t237 = extract<55:48>(v2974)
  t238 = extract<47:40>(v2974)
  t239 = extract<39:32>(v2974)
  t240 = extract<31:24>(v2974)
  t241 = extract<23:16>(v2974)
  t242 = extract<15:8>(v2974)
  t243 = extract<63:56>(v2987)
  t244 = extract<55:48>(v2987)
  t245 = extract<47:40>(v2987)
  t246 = extract<39:32>(v2987)
  t247 = extract<31:24>(v2987)
  t248 = extract<23:16>(v2987)
  t249 = extract<15:8>(v2987)
  t250 = extract<63:56>(v3000)
  t251 = extract<55:48>(v3000)
  t252 = extract<47:40>(v3000)
  t253 = extract<39:32>(v3000)
  t254 = extract<31:24>(v3000)
  t255 = extract<23:16>(v3000)
  t256 = extract<15:8>(v3000)
  t257 = extract<63:56>(v3013)
  t258 = extract<55:48>(v3013)
  t259 = extract<47:40>(v3013)
  t260 = extract<39:32>(v3013)
  t261 = extract<31:24>(v3013)
  t262 = extract<23:16>(v3013)
  t263 = extract<15:8>(v3013)
  t264 = extract<63:56>(v3026)
  t265 = extract<55:48>(v3026)
  t266 = extract<47:40>(v3026)
  t267 = extract<39:32>(v3026)
  t268 = extract<31:24>(v3026)
  t269 = extract<23:16>(v3026)
  t270 = extract<15:8>(v3026)
  t271 = extract<63:56>(v3052)
  t272 = extract<55:48>(v3052)
  t273 = extract<47:40>(v3052)
  t274 = extract<39:32>(v3052)
  t275 = extract<31:24>(v3052)
  t276 = extract<23:16>(v3052)
  t277 = extract<15:8>(v3052)
  t278 = extract<63:56>(v3078)
  t279 = extract<55:48>(v3078)
  t280 = extract<47:40>(v3078)
  t281 = extract<39:32>(v3078)
  t282 = extract<31:24>(v3078)
  t283 = extract<23:16>(v3078)
  t284 = extract<15:8>(v3078)
  t285 = extract<63:56>(v5914)
  t286 = extract<55:48>(v5914)
  t287 = extract<47:40>(v5914)
  t288 = extract<39:32>(v5914)
  t289 = extract<31:24>(v5914)
  t290 = extract<23:16>(v5914)
  t291 = extract<15:8>(v5914)
  t292 = extract<31:0>(v5933)
  t293 = extract<63:56>(v6047)
  t294 = extract<55:48>(v6047)
  t295 = extract<47:40>(v6047)
  t296 = extract<39:32>(v6047)
  t297 = extract<31:24>(v5933)
  t298 = extract<23:16>(v5933)
  t299 = extract<15:8>(v5933)
  t300 = extract<63:56>(v6212)
  t301 = extract<55:48>(v6212)
  t302 = extract<47:40>(v6212)
  t303 = extract<39:32>(v6212)
  t304 = extract<31:24>(v6212)
  t305 = extract<23:16>(v6212)
  t306 = extract<15:8>(v6212)
  t307 = extract<63:56>(v6620)
  t308 = extract<55:48>(v6620)
  t309 = extract<47:40>(v6620)
  t310 = extract<39:32>(v6620)
  t311 = extract<31:24>(v6620)
  t312 = extract<23:16>(v6620)
  t313 = extract<15:8>(v6620)
  t314 = extract<31:0>(v6753)
  t315 = (v6762 & 0x1ffffff)
  t316 = extract<31:0>(v6749)
  t317 = (v6858 & 0x1ffffff)
  t318 = (v6829 & 0x1ffffff)
  t319 = extract<31:0>(v6941)
  t320 = (extract<31:0>(v6965) << 0xc)
  t321 = (v6967 - extract<31:0>(v6869))
  t322 = (extract<31:0>(v7009) * 0xb56)
  t323 = (extract<95:64>((zext<?>(v7009) * 0x638d4c000000000)) + v7016)
  t324 = (v6975 + extract<95:64>((zext<?>(v7034) * 0xa824216d5818e353)))
  t325 = ((v7050 + v7041) + zext<?>(v7061))
  t326 = extract<31:0>(v7059)
  t327 = (v7078 & 0x460cb9)
  t328 = (v7081 + v7081)
  t329 = extract<31:0>((v7059 + v7076))
  t330 = (v7098 & 0x1ffffff)
  t331 = -(v7089)
  t332 = extract<31:0>((v7059 + v7110))
  t333 = (v7118 + 0x460cb9)
  t334 = (v7121 & 0x1ffffff)
  t335 = (extract<31:0>(v7149) & 0x9c4e30)
  t336 = (v7101 - 0x460cb9)
  t337 = (v7130 - v7101)
  t338 = (extract<31:0>(v7140) + extract<31:0>(v7179))
  t339 = extract<31:0>((v7199 + v7207))
  t340 = (v7209 & 0x1ffffff)
  t341 = (v7209 - v7156)
  t342 = (v7222 - extract<31:0>(v7196))
  t343 = (v7231 & 0x1ffffff)
  t344 = (v7067 << 0xe)
  t345 = (extract<31:0>(v7274) | v7264)
  t346 = (extract<31:0>(v7289) & 0xd3a)
  t347 = (v7198 & 0x1ffffff)
  t348 = (extract<31:0>(v7318) & extract<31:0>(v7179))
  t349 = (v7214 - 0x4e2718)
  t350 = (extract<31:0>(v7343) | v7320)
  t351 = (v7242 - v7214)
  t352 = extract<63:56>(v7383)
  t353 = extract<55:48>(v7383)
  t354 = extract<47:40>(v7383)
  t355 = extract<39:32>(v7383)
  t356 = extract<31:24>(v7383)
  t357 = extract<23:16>(v7383)
  t358 = extract<15:8>(v7383)
  t359 = extract<63:56>(v7396)
  t360 = extract<55:48>(v7396)
  t361 = extract<47:40>(v7396)
  t362 = extract<39:32>(v7396)
  t363 = extract<63:56>(v6134)
  t364 = extract<55:48>(v6134)
  t365 = extract<47:40>(v6134)
  t366 = extract<39:32>(v6134)
  t367 = extract<31:24>(v6134)
  t368 = extract<23:16>(v6134)
  t369 = extract<15:8>(v6134)
  t370 = extract<63:56>(v7420)
  t371 = extract<55:48>(v7420)
  t372 = extract<47:40>(v7420)
  t373 = extract<39:32>(v7420)
  t374 = extract<31:24>(v7420)
  t375 = extract<23:16>(v7420)
  t376 = extract<15:8>(v7420)
  t377 = extract<63:56>(v7433)
  t378 = extract<55:48>(v7433)
  t379 = extract<47:40>(v7433)
  t380 = extract<39:32>(v7433)
  t381 = extract<31:24>(v7433)
  t382 = extract<23:16>(v7433)
  t383 = extract<15:8>(v7433)
  t384 = (v7156 | extract<31:0>(v7196))
  t385 = -(v7448)
  t386 = (v7456 & 0x1ffffff)
  t387 = (extract<31:0>(v7479) & extract<31:0>(v7196))
  t388 = (v7481 | extract<31:0>(v7446))
  t389 = (v7489 | v7296)
  t390 = (v7345 + v7281)
  t391 = (v7505 - v7497)
  t392 = (v7514 + 0x69d)
  t393 = (0x71d3bc99 * extract<31:0>(v3078))
  t394 = extract<63:56>(v7705)
  t395 = extract<55:48>(v7705)
  t396 = extract<47:40>(v7705)
  t397 = extract<39:32>(v7705)
  t398 = extract<31:24>(v7705)
  t399 = extract<23:16>(v7705)
  t400 = extract<15:8>(v7705)
  t401 = extract<7:0>(v8056)
  t402 = (0x2 * extract<7:0>(v8056))
  t403 = (0x3 * extract<7:0>(v8056))
  t404 = (0x4 * extract<7:0>(v8056))
  t405 = (0x5 * extract<7:0>(v8056))
  t406 = (0x6 * extract<7:0>(v8056))
  t407 = (0x7 * extract<7:0>(v8056))
  t408 = (0x8 * extract<7:0>(v8056))
  t409 = (0x9 * extract<7:0>(v8056))
  t410 = (0xa * extract<7:0>(v8056))
  t411 = (0xb * extract<7:0>(v8056))
  t412 = (0xc * extract<7:0>(v8056))
  t413 = (0xd * extract<7:0>(v8056))
  t414 = (0xe * extract<7:0>(v8056))
  t415 = (0xf * extract<7:0>(v8056))
  t416 = (0x10 * extract<7:0>(v8056))
  t417 = (0x11 * extract<7:0>(v8056))
  t418 = (0x12 * extract<7:0>(v8056))
  t419 = (0x13 * extract<7:0>(v8056))
  t420 = (0x14 * extract<7:0>(v8056))
  t421 = (0x15 * extract<7:0>(v8056))
  t422 = (0x16 * extract<7:0>(v8056))
  t423 = (0x17 * extract<7:0>(v8056))
  t424 = (0x18 * extract<7:0>(v8056))
  t425 = (0x19 * extract<7:0>(v8056))
  t426 = (0x1a * extract<7:0>(v8056))
  t427 = (0x1b * extract<7:0>(v8056))
  t428 = (0x1c * extract<7:0>(v8056))
  t429 = (0x1d * extract<7:0>(v8056))
  t430 = (0x1e * extract<7:0>(v8056))
  t431 = (0x1f * extract<7:0>(v8056))
  t432 = (0x20 * extract<7:0>(v8056))
  t433 = (0x21 * extract<7:0>(v8056))
  t434 = (0x22 * extract<7:0>(v8056))
  t435 = (0x23 * extract<7:0>(v8056))
  t436 = (0x24 * extract<7:0>(v8056))
  t437 = (0x25 * extract<7:0>(v8056))
  t438 = (0x26 * extract<7:0>(v8056))
  t439 = (0x27 * extract<7:0>(v8056))
  t440 = (0x28 * extract<7:0>(v8056))
  t441 = (0x29 * extract<7:0>(v8056))
  t442 = (0x2a * extract<7:0>(v8056))
  t443 = (0x2b * extract<7:0>(v8056))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809f0f4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810398d2: mov rbp, rsp
    rbp = v2770;

    // 0x1810398dc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810398e7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810398f3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1810398fb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18103993e: mov rdx, r9
    rdx = v2866;

    // 0x181039951: mov rdx, rsi
    rdx = v2862;

    // 0x181039958: imul rdi, rsi
    rdi = v2886;

    // 0x181039975: mov rdx, rsi
    rdx = v2929;

    // 0x181039978: imul rdx, rdi
    rdx = v2947;

    // 0x181039988: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x181039991: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18103999a: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810399a9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810399b8: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810399d3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1810399e2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810399f1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x181039a27: mov r10, rdx
    r10 = v3106;

    // 0x181039a2a: xor r10, r8
    r10 = v3108;

    // 0x181039a31: mov rcx, r10
    rcx = v3119;

    // 0x181039a38: mov rdi, r10
    rdi = v3119;

    // 0x181039a53: mov r11, rdx
    r11 = v3106;

    // 0x181039a56: xor r11, r10
    r11 = v3159;

    // 0x181039a5d: mov rcx, r11
    rcx = v3170;

    // 0x181039a64: mov r8, r11
    r8 = v3170;

    // 0x181039a82: mov r11, rdx
    r11 = v3106;

    // 0x181039a85: xor r11, r10
    r11 = v3217;

    // 0x181039a8c: mov rcx, r11
    rcx = v3228;

    // 0x181039a93: mov rbx, r11
    rbx = v3228;

    // 0x181039ace: mov r11, rdx
    r11 = v3106;

    // 0x181039ad1: xor r11, r10
    r11 = v3300;

    // 0x181039ad8: mov rcx, r11
    rcx = v3311;

    // 0x181039adf: mov rbx, r11
    rbx = v3311;

    // 0x181039b2d: mov r8, rdx
    r8 = v3106;

    // 0x181039b34: mov r11, rdx
    r11 = v3106;

    // 0x181039bd4: imul rdi, rdx
    rdi = v3396;

    // 0x181039be4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2862;

    // 0x181039be8: imul rcx, rdx
    rcx = v3677;

    // 0x181039bfc: mov rcx, r9
    rcx = v2866;

    // 0x181039c0f: imul rdi, rdx
    rdi = v3736;

    // 0x181039c19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3065;

    // 0x181039c2e: mov r10, rcx
    r10 = v3766;

    // 0x181039c41: mov rdi, rdx
    rdi = v3764;

    // 0x181039c4d: mov r14, rdx
    r14 = v3764;

    // 0x181039c6f: add rcx, rdx
    rcx = v3863;

    // 0x181039c76: mov rbx, rdx
    rbx = v3764;

    // 0x181039c90: or rdx, rdi
    rdx = v3805;

    // 0x181039c93: mov r11, rdx
    r11 = v3937;

    // 0x181039cac: mov r14, rdx
    r14 = v3974;

    // 0x181039ce8: mov rdi, r9
    rdi = v2866;

    // 0x181039d04: imul r8, rdi
    r8 = v4052;

    // 0x181039d16: or r12, rcx
    r12 = v3889;

    // 0x181039d2a: mov rcx, r9
    rcx = v2866;

    // 0x181039d3d: imul r8, rdi
    r8 = v4148;

    // 0x181039d9a: imul rcx, rdi
    rcx = v4257;

    // 0x181039da2: imul r8, rdi
    r8 = v4247;

    // 0x181039db0: mov r14, rbx
    r14 = v3887;

    // 0x181039db3: xor r14, r9
    r14 = v4284;

    // 0x181039dba: mov rcx, r14
    rcx = v4295;

    // 0x181039dc1: mov rdi, r14
    rdi = v4295;

    // 0x181039de9: mov r9, rbx
    r9 = v3887;

    // 0x181039dec: xor r9, r8
    r9 = v4362;

    // 0x181039df3: mov rcx, r9
    rcx = v4373;

    // 0x181039dfa: mov rdx, r9
    rdx = v4373;

    // 0x181039e1d: mov r10, qword ptr [rbp - 0x68]
    r10 = v2929;

    // 0x181039e21: imul r12, r10
    r12 = v4417;

    // 0x181039e3f: mov r13, rbx
    r13 = v3887;

    // 0x181039e42: xor r13, r9
    r13 = v4448;

    // 0x181039e49: mov rcx, r13
    rcx = v4459;

    // 0x181039e50: mov r8, r13
    r8 = v4459;

    // 0x181039e71: mov r9, rbx
    r9 = v3887;

    // 0x181039e74: xor r9, rdi
    r9 = v4514;

    // 0x181039e7b: mov rcx, r9
    rcx = v4525;

    // 0x181039e82: mov r13, r9
    r13 = v4525;

    // 0x181039eba: imul r10, rax
    r10 = v4590;

    // 0x181039ecf: mov rax, rbx
    rax = v3887;

    // 0x181039ed2: xor rax, r9
    rax = v4605;

    // 0x181039ed9: mov rcx, rax
    rcx = v4616;

    // 0x181039ee0: mov r13, rax
    r13 = v4616;

    // 0x181039ef4: mov r8, qword ptr [rbp - 0x10]
    r8 = v2862;

    // 0x181039f37: mov rdi, rcx
    rdi = v4719;

    // 0x181039f44: mov rsi, rbx
    rsi = v3887;

    // 0x181039f47: xor rsi, rdx
    rsi = v4723;

    // 0x181039f4e: mov rcx, rsi
    rcx = v4734;

    // 0x181039f55: mov rax, rsi
    rax = v4734;

    // 0x181039f65: mov r8, rdi
    r8 = v4765;

    // 0x181039f80: mov rdi, rbx
    rdi = v3887;

    // 0x181039f83: xor rdi, rsi
    rdi = v4796;

    // 0x181039f8a: mov rcx, rdi
    rcx = v4807;

    // 0x181039f91: mov rdx, rdi
    rdx = v4807;

    // 0x181039faf: mov rdi, rbx
    rdi = v3887;

    // 0x181039fb2: xor rdi, rsi
    rdi = v4854;

    // 0x181039fb9: mov rcx, rdi
    rcx = v4865;

    // 0x181039fc0: mov r15, rdi
    r15 = v4865;

    // 0x181039ff6: mov r14, qword ptr [rbp - 0x60]
    r14 = v2820;

    // 0x18103a009: sub r12, r11
    r12 = v4427;

    // 0x18103a034: mov r15, rbx
    r15 = v3887;

    // 0x18103a037: xor r15, rsi
    r15 = v5013;

    // 0x18103a03e: mov rcx, r15
    rcx = v5024;

    // 0x18103a045: mov r13, r15
    r13 = v5024;

    // 0x18103a04f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3937;

    // 0x18103a053: mov r8, qword ptr [rbp - 0x48]
    r8 = v4265;

    // 0x18103a08a: mov r8, rdx
    r8 = v5121;

    // 0x18103a09b: xor rbx, rdx
    rbx = v5141;

    // 0x18103a0a2: mov rcx, rbx
    rcx = v5150;

    // 0x18103a0a9: mov rdi, rbx
    rdi = v5150;

    // 0x18103a0cc: sub rax, r9
    rax = v5219;

    // 0x18103a0e8: sub r12, rcx
    r12 = v4971;

    // 0x18103a102: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2805;

    // 0x18103a109: mov r15, r11
    r15 = v5276;

    // 0x18103a10c: xor r15, r8
    r15 = t1;

    // 0x18103a10f: imul r15, r8
    r15 = t2;

    // 0x18103a113: mov rcx, r15
    rcx = v5287;

    // 0x18103a116: shr rcx, 0x3c
    rcx = t3;

    // 0x18103a11a: mov rsi, r15
    rsi = v5287;

    // 0x18103a11d: shr rsi, 0x20
    rsi = t4;

    // 0x18103a121: shr rsi, cl
    rsi = t5;

    // 0x18103a12e: mov rdx, r11
    rdx = v5276;

    // 0x18103a131: xor rdx, r13
    rdx = t6;

    // 0x18103a134: imul rdx, r13
    rdx = t7;

    // 0x18103a138: mov rcx, rdx
    rcx = v5327;

    // 0x18103a13b: shr rcx, 0x3c
    rcx = t8;

    // 0x18103a13f: mov rax, rdx
    rax = v5327;

    // 0x18103a142: shr rax, 0x20
    rax = t9;

    // 0x18103a146: shr rax, cl
    rax = t10;

    // 0x18103a149: xor rsi, r15
    rsi = t11;

    // 0x18103a14c: imul rsi, r8
    rsi = t12;

    // 0x18103a150: xor rax, rdx
    rax = t13;

    // 0x18103a153: imul rax, r13
    rax = t14;

    // 0x18103a157: xor rax, rsi
    rax = t15;

    // 0x18103a164: xor r15, rax
    r15 = t16;

    // 0x18103a171: mov rdx, r11
    rdx = v5276;

    // 0x18103a174: xor rdx, rax
    rdx = t17;

    // 0x18103a177: imul rdx, rax
    rdx = t18;

    // 0x18103a17b: mov rcx, rdx
    rcx = v5405;

    // 0x18103a17e: shr rcx, 0x3c
    rcx = t19;

    // 0x18103a182: mov r8, rdx
    r8 = v5405;

    // 0x18103a185: shr r8, 0x20
    r8 = t20;

    // 0x18103a189: shr r8, cl
    r8 = t21;

    // 0x18103a18c: xor r8, rdx
    r8 = t22;

    // 0x18103a18f: imul r8, rax
    r8 = t23;

    // 0x18103a193: xor r8, rsi
    r8 = t24;

    // 0x18103a1a0: xor rax, r8
    rax = t25;

    // 0x18103a1ad: mov r8, r11
    r8 = v5276;

    // 0x18103a1b0: xor r8, rdx
    r8 = t26;

    // 0x18103a1b3: imul r8, rdx
    r8 = t27;

    // 0x18103a1b7: mov rcx, r8
    rcx = v5472;

    // 0x18103a1ba: shr rcx, 0x3c
    rcx = t28;

    // 0x18103a1be: mov r13, r8
    r13 = v5472;

    // 0x18103a1c1: shr r13, 0x20
    r13 = t29;

    // 0x18103a1c5: shr r13, cl
    r13 = t30;

    // 0x18103a1c8: or rax, r15
    rax = t31;

    // 0x18103a1cb: xor r13, r8
    r13 = t32;

    // 0x18103a1ce: imul r13, rdx
    r13 = t33;

    // 0x18103a1d2: xor r13, rsi
    r13 = t34;

    // 0x18103a1df: xor rcx, r13
    rcx = t35;

    // 0x18103a1e2: mov r8, r14
    r8 = v4945;

    // 0x18103a1f1: mov r13, qword ptr [rbp - 0x70]
    r13 = v3974;

    // 0x18103a205: or rcx, rax
    rcx = t36;

    // 0x18103a208: sete dl
    rdx = t37;

    // 0x18103a215: mov r8, r11
    r8 = v5276;

    // 0x18103a218: xor r8, rax
    r8 = t38;

    // 0x18103a21b: imul r8, rax
    r8 = t39;

    // 0x18103a21f: mov rcx, r8
    rcx = v5605;

    // 0x18103a222: shr rcx, 0x3c
    rcx = t40;

    // 0x18103a226: mov r15, r8
    r15 = v5605;

    // 0x18103a229: shr r15, 0x20
    r15 = t41;

    // 0x18103a22d: shr r15, cl
    r15 = t42;

    // 0x18103a23a: mov r12, qword ptr [rbp - 0x40]
    r12 = v4083;

    // 0x18103a23e: mov r14, qword ptr [rbp - 0x18]
    r14 = v4109;

    // 0x18103a249: xor r15, r8
    r15 = t43;

    // 0x18103a24c: imul r15, rax
    r15 = t44;

    // 0x18103a250: xor r15, rsi
    r15 = t45;

    // 0x18103a253: add r15, qword ptr [rbp - 0xc0]
    r15 = t46;

    // 0x18103a25a: sub r15, r9
    r15 = v5676;

    // 0x18103a25d: sub r15, rdi
    r15 = v5684;

    // 0x18103a260: sub r15, rbx
    r15 = v5692;

    // 0x18103a26d: add rax, r15
    rax = t47;

    // 0x18103a277: add r10, qword ptr [rbp - 0x38]
    r10 = v5718;

    // 0x18103a27b: add r10, qword ptr [rbp - 0x30]
    r10 = v5726;

    // 0x18103a27f: add r10, rbx
    r10 = v5734;

    // 0x18103a293: mov r15, r13
    r15 = v5651;

    // 0x18103a29a: add rcx, rax
    rcx = v5752;

    // 0x18103a2a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2974;

    // 0x18103a2a5: sub rdx, r11
    rdx = t48;

    // 0x18103a2a8: mov rax, qword ptr [rbp - 0x90]
    rax = v4765;

    // 0x18103a2af: mov rbx, rax
    rbx = v5806;

    // 0x18103a2b2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2929;

    // 0x18103a2b6: or rbx, rsi
    rbx = v5810;

    // 0x18103a2b9: imul rdx, rbx
    rdx = v5798;

    // 0x18103a2bd: add rdx, r11
    rdx = t49;

    // 0x18103a2ce: sub rcx, rdx
    rcx = t50;

    // 0x18103a2d1: mov rdi, rdx
    rdi = v5823;

    // 0x18103a2de: add rdx, rcx
    rdx = t51;

    // 0x18103a2e1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5121;

    // 0x18103a2e5: or rcx, qword ptr [rbp - 0x58]
    rcx = v4958;

    // 0x18103a2ed: mov r10, rcx
    r10 = v5862;

    // 0x18103a2f0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3039;

    // 0x18103a2fa: sub rcx, rdi
    rcx = t52;

    // 0x18103a2fd: add rdi, rdx
    rdi = v5848;

    // 0x18103a300: sub rcx, rdx
    rcx = v5879;

    // 0x18103a303: or r15, qword ptr [rbp - 0x28]
    r15 = v5561;

    // 0x18103a30b: add rcx, rdi
    rcx = v5887;

    // 0x18103a312: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3078;

    // 0x18103a319: mov ecx, r14d
    rcx = t53;

    // 0x18103a31c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4706;

    // 0x18103a323: sub rcx, r11
    rcx = v5936;

    // 0x18103a326: imul rcx, rsi
    rcx = v5940;

    // 0x18103a32a: add rcx, r11
    rcx = v5948;

    // 0x18103a32d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2987;

    // 0x18103a331: sub rdi, rcx
    rdi = t54;

    // 0x18103a334: mov rdx, rax
    rdx = v5806;

    // 0x18103a33b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4109;

    // 0x18103a33f: mov rsi, r8
    rsi = v5976;

    // 0x18103a342: sub rsi, rcx
    rsi = t55;

    // 0x18103a345: add rcx, rdx
    rcx = v5952;

    // 0x18103a348: sub rsi, rdx
    rsi = v5980;

    // 0x18103a34b: sub rdi, rdx
    rdi = v5962;

    // 0x18103a356: add rcx, rsi
    rcx = v5988;

    // 0x18103a359: sub rdi, rsi
    rdi = v6004;

    // 0x18103a360: add rdi, rcx
    rdi = v6027;

    // 0x18103a367: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3000;

    // 0x18103a36e: sub rsi, r9
    rsi = t56;

    // 0x18103a371: imul rsi, rbx
    rsi = v6068;

    // 0x18103a375: add rsi, r9
    rsi = t57;

    // 0x18103a378: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3052;

    // 0x18103a37f: sub rcx, rsi
    rcx = t58;

    // 0x18103a386: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3013;

    // 0x18103a38d: mov r13, rdx
    r13 = v6102;

    // 0x18103a390: sub r13, rsi
    r13 = t59;

    // 0x18103a393: add rsi, rcx
    rsi = v6080;

    // 0x18103a396: sub r13, rcx
    r13 = v6106;

    // 0x18103a39d: add r13, rsi
    r13 = v6114;

    // 0x18103a3a0: sub rdx, r8
    rdx = t60;

    // 0x18103a3a3: mov rsi, rdx
    rsi = v6142;

    // 0x18103a3a9: mov dil, byte ptr [rbp - 1]
    rdi = t61;

    // 0x18103a3b0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5097;

    // 0x18103a3c9: or rcx, r15
    rcx = v6188;

    // 0x18103a3d0: imul rcx, rsi
    rcx = v6150;

    // 0x18103a3d4: add rcx, r8
    rcx = t62;

    // 0x18103a3e5: mov r8, r11
    r8 = v5938;

    // 0x18103a3e8: xor r8, rdi
    r8 = v6231;

    // 0x18103a3ef: mov rcx, r8
    rcx = v6242;

    // 0x18103a3f6: mov rsi, r8
    rsi = v6242;

    // 0x18103a40a: mov r10, r11
    r10 = v5938;

    // 0x18103a40d: xor r10, r9
    r10 = v6271;

    // 0x18103a414: mov rcx, r10
    rcx = v6282;

    // 0x18103a41b: mov rdx, r10
    rdx = v6282;

    // 0x18103a44d: mov rdi, r11
    rdi = v5938;

    // 0x18103a450: xor rdi, rsi
    rdi = v6349;

    // 0x18103a457: mov rcx, rdi
    rcx = v6360;

    // 0x18103a45e: mov r9, rdi
    r9 = v6360;

    // 0x18103a47f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4691;

    // 0x18103a486: sub r14, r12
    r14 = v5933;

    // 0x18103a49c: xor r11, r8
    r11 = v6442;

    // 0x18103a4a3: mov rcx, r11
    rcx = v6451;

    // 0x18103a4a6: mov rax, r11
    rax = v6451;

    // 0x18103a4ad: mov r9, r11
    r9 = v6451;

    // 0x18103a4c1: mov r10, qword ptr [rbp - 0x98]
    r10 = v4209;

    // 0x18103a4c8: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4168;

    // 0x18103a4f1: or rcx, qword ptr [rbp - 0x100]
    rcx = v3652;

    // 0x18103a4f8: imul rcx, r14
    rcx = v6418;

    // 0x18103a4fc: add rcx, r12
    rcx = v6550;

    // 0x18103a4ff: or rbx, qword ptr [rbp - 0x58]
    rbx = v5812;

    // 0x18103a503: or rbx, qword ptr [rbp - 0x10]
    rbx = v6562;

    // 0x18103a507: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3026;

    // 0x18103a50b: sub rdx, rcx
    rdx = t63;

    // 0x18103a50e: imul rdx, rbx
    rdx = v6578;

    // 0x18103a512: mov rax, qword ptr [rbp - 0xb0]
    rax = v3052;

    // 0x18103a519: sub rax, rcx
    rax = t64;

    // 0x18103a51c: sub rax, rdx
    rax = t65;

    // 0x18103a51f: add rdx, rcx
    rdx = t66;

    // 0x18103a526: add rdx, rax
    rdx = v6608;

    // 0x18103a52d: mov r12, qword ptr [rbp - 0x88]
    r12 = v3065;

    // 0x18103a547: mov rcx, r12
    rcx = v6639;

    // 0x18103a574: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2805;

    // 0x18103a57b: mov rdi, r9
    rdi = v6749;

    // 0x18103a57e: shr rdi, 0x19
    rdi = t67;

    // 0x18103a588: mov edx, edi
    rdx = t68;

    // 0x18103a58a: and edx, r14d
    rdx = t69;

    // 0x18103a5a0: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4332;

    // 0x18103a5b2: lea r8d, [rdi + rax]
    r8 = t70;

    // 0x18103a5b8: mov esi, r8d
    rsi = t70;

    // 0x18103a5bb: sub r8d, eax
    r8 = t70;

    // 0x18103a5be: mov edi, r8d
    rdi = t70;

    // 0x18103a5c1: shl r8, 0x19
    r8 = t71;

    // 0x18103a5c5: mov eax, r9d
    rax = t72;

    // 0x18103a5c8: and eax, 0x1ffffff
    rax = t73;

    // 0x18103a5cd: or rax, r8
    rax = t74;

    // 0x18103a5d0: and esi, r14d
    rsi = t75;

    // 0x18103a5d3: and edi, r14d
    rdi = t76;

    // 0x18103a5d6: mov r8, r9
    r8 = v6749;

    // 0x18103a5d9: shr r8, 0x32
    r8 = t77;

    // 0x18103a5ed: adc cx, r8w
    rcx = t78;

    // 0x18103a5f1: sub ecx, ebx
    rcx = t79;

    // 0x18103a5f3: shl rcx, 0x32
    rcx = t80;

    // 0x18103a5f7: mov rsi, r9
    rsi = v6749;

    // 0x18103a5fa: shl esi, 0xc
    rsi = t81;

    // 0x18103a5fd: sub esi, eax
    rsi = t82;

    // 0x18103a609: and rax, rdx
    rax = t83;

    // 0x18103a60c: or rax, rcx
    rax = t84;

    // 0x18103a619: and rcx, rax
    rcx = t85;

    // 0x18103a61c: shr rax, 0x26
    rax = t86;

    // 0x18103a620: imul ebx, eax, 0xb56
    rbx = t87;

    // 0x18103a630: mul rdx
    rax = t88;
    rdx = t89;

    // 0x18103a633: mov r8, rax
    r8 = v7023;

    // 0x18103a636: mov rdi, rdx
    rdi = v7024;

    // 0x18103a643: mov rax, rcx
    rax = v7002;

    // 0x18103a646: mul rdx
    rax = t90;
    rdx = t91;

    // 0x18103a649: add edi, ebx
    rdi = t92;

    // 0x18103a64b: add esi, edx
    rsi = t93;

    // 0x18103a64d: add rax, r8
    rax = t94;

    // 0x18103a650: adc esi, edi
    rsi = t95;

    // 0x18103a657: mov edx, eax
    rdx = t96;

    // 0x18103a659: and edx, ecx
    rdx = t97;

    // 0x18103a65b: add edx, edx
    rdx = t98;

    // 0x18103a65d: lea ebx, [rax + rcx]
    rbx = t99;

    // 0x18103a660: and ebx, r14d
    rbx = t100;

    // 0x18103a663: neg edx
    rdx = t101;

    // 0x18103a665: lea edi, [rax + rdx]
    rdi = t102;

    // 0x18103a668: add edi, 0x460cb9
    rdi = t103;

    // 0x18103a66e: and edi, r14d
    rdi = t104;

    // 0x18103a671: mov r8, rax
    r8 = v7059;

    // 0x18103a674: shr r8, 0x19
    r8 = t105;

    // 0x18103a678: mov rdx, rax
    rdx = v7059;

    // 0x18103a67b: shr rdx, 0x18
    rdx = t106;

    // 0x18103a67f: and edx, 0x9c4e30
    rdx = t107;

    // 0x18103a68a: setb r10b
    r10 = t108;

    // 0x18103a693: seta r11b
    r11 = t109;

    // 0x18103a697: add r8d, r10d
    r8 = t110;

    // 0x18103a6a0: lea ecx, [r8 + r15]
    rcx = t111;

    // 0x18103a6a4: mov ebx, ecx
    rbx = t111;

    // 0x18103a6a6: and ebx, r14d
    rbx = t112;

    // 0x18103a6a9: sub ecx, edx
    rcx = t113;

    // 0x18103a6ab: sub ecx, r11d
    rcx = t114;

    // 0x18103a6ae: mov r9d, ecx
    r9 = t114;

    // 0x18103a6b1: and r9d, r14d
    r9 = t115;

    // 0x18103a6b4: shl rcx, 0x19
    rcx = t116;

    // 0x18103a6b8: or rcx, rdi
    rcx = t117;

    // 0x18103a6bb: shl esi, 0xe
    rsi = t118;

    // 0x18103a6be: mov rdi, rax
    rdi = v7059;

    // 0x18103a6c1: shr rdi, 0x32
    rdi = t119;

    // 0x18103a6c5: or edi, esi
    rdi = t120;

    // 0x18103a6c7: shr rax, 0x31
    rax = t121;

    // 0x18103a6cb: and eax, 0xd3a
    rax = t122;

    // 0x18103a6da: sete r14b
    r14 = t123;

    // 0x18103a6de: and r14d, r10d
    r14 = t124;

    // 0x18103a6e6: setb sil
    rsi = t125;

    // 0x18103a6ea: or esi, r14d
    rsi = t126;

    // 0x18103a6f3: mov r9, qword ptr [rbp - 0x118]
    r9 = v2673;

    // 0x18103a6fa: mov r10, qword ptr [rbp - 0x40]
    r10 = v5777;

    // 0x18103a701: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5914;

    // 0x18103a709: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6047;

    // 0x18103a718: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6212;

    // 0x18103a723: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6620;

    // 0x18103a72e: seta r8b
    r8 = t127;

    // 0x18103a732: or edx, r11d
    rdx = t128;

    // 0x18103a735: neg edx
    rdx = t129;

    // 0x18103a73f: sete bl
    rbx = t130;

    // 0x18103a742: and ebx, r11d
    rbx = t131;

    // 0x18103a745: or ebx, r8d
    rbx = t132;

    // 0x18103a748: or ebx, eax
    rbx = t133;

    // 0x18103a74a: add esi, edi
    rsi = t134;

    // 0x18103a74c: sub esi, ebx
    rsi = t135;

    // 0x18103a758: and rcx, rax
    rcx = t136;

    // 0x18103a75b: add esi, 0x69d
    rsi = t137;

    // 0x18103a761: shl rsi, 0x32
    rsi = t138;

    // 0x18103a765: or rcx, rsi
    rcx = t139;

    // 0x18103a774: mov r8, qword ptr [rbp - 0x90]
    r8 = v4765;

    // 0x18103a77b: or rax, r8
    rax = v7573;

    // 0x18103a77e: sub r12, rcx
    r12 = t140;

    // 0x18103a785: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4209;

    // 0x18103a78c: sub rdi, rcx
    rdi = t141;

    // 0x18103a78f: lea rax, [r12 + rcx]
    rax = v7548;

    // 0x18103a793: sub rdi, r12
    rdi = v7596;

    // 0x18103a7a5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2820;

    // 0x18103a7d2: imul esi, dword ptr [rbp - 0xa8]
    rsi = t142;

    // 0x18103a7d9: xor rsi, rcx
    rsi = t143;

    // 0x18103a7dc: sub rsi, rax
    rsi = t144;

    // 0x18103a7df: add rax, rdi
    rax = v7604;

    // 0x18103a7e2: sub rsi, rdi
    rsi = v7675;

    // 0x18103a7e5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5903;

    // 0x18103a7ed: add rsi, rax
    rsi = v7683;

    // 0x18103a7f7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x18103a7fe: sub rdx, rcx
    rdx = v7641;

    // 0x18103a812: add rax, rcx
    rax = v7724;

    // 0x18103a84a: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7800;

    // 0x18103a860: sub rdi, rax
    rdi = v7808;

    // 0x18103a875: sub rdi, rcx
    rdi = v7826;

    // 0x18103a88a: sub rdi, rdx
    rdi = v7848;

    // 0x18103a89f: sub rdi, rsi
    rdi = v7870;

    // 0x18103a8a2: mov r8, rdi
    r8 = v7892;

    // 0x18103a8b7: add rax, qword ptr [rbp - 0x128]
    rax = v2955;

    // 0x18103a8be: add rax, rcx
    rax = v7916;

    // 0x18103a8c1: add rax, rdx
    rax = v7924;

    // 0x18103a8c4: add rax, rsi
    rax = v7932;

    // 0x18103a8c7: add rax, rdi
    rax = v7940;

    // 0x18103a8da: mov r12, r9
    r12 = v7368;

    // 0x18103a8e4: pop rbp
    rbp = v2057;

    // 0x18039c497: mov rsp, r12
    rsp = v7974;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7383;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7396;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6134;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7420;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7433;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7705;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7748;

    // 0x18039c4a7: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee7f = t152;
    *(uint8_t*)0x7fff001fee7e = t153;
    *(uint8_t*)0x7fff001fee7d = t154;
    *(uint8_t*)0x7fff001fee7c = t155;
    *(uint8_t*)0x7fff001fee7b = t156;
    *(uint8_t*)0x7fff001fee7a = t157;
    *(uint8_t*)0x7fff001fee79 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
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
    *(uint8_t*)0x7fff001feee7 = t180;
    *(uint8_t*)0x7fff001feee6 = t181;
    *(uint8_t*)0x7fff001feee5 = t182;
    *(uint8_t*)0x7fff001feee4 = t183;
    *(uint8_t*)0x7fff001feee3 = t184;
    *(uint8_t*)0x7fff001feee2 = t185;
    *(uint8_t*)0x7fff001feee1 = t186;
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
    *(uint8_t*)0x7fff001feeff = t187;
    *(uint8_t*)0x7fff001feefe = t188;
    *(uint8_t*)0x7fff001feefd = t189;
    *(uint8_t*)0x7fff001feefc = t190;
    *(uint8_t*)0x7fff001feefb = t191;
    *(uint8_t*)0x7fff001feefa = t192;
    *(uint8_t*)0x7fff001feef9 = t193;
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
    *(uint8_t*)0x7fff001fef0f = t194;
    *(uint8_t*)0x7fff001fef0e = t195;
    *(uint8_t*)0x7fff001fef0d = t196;
    *(uint8_t*)0x7fff001fef0c = t197;
    *(uint8_t*)0x7fff001fef0b = t198;
    *(uint8_t*)0x7fff001fef0a = t199;
    *(uint8_t*)0x7fff001fef09 = t200;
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
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef7f = t215;
    *(uint8_t*)0x7fff001fef7e = t216;
    *(uint8_t*)0x7fff001fef7d = t217;
    *(uint8_t*)0x7fff001fef7c = t218;
    *(uint8_t*)0x7fff001fef7b = t219;
    *(uint8_t*)0x7fff001fef7a = t220;
    *(uint8_t*)0x7fff001fef79 = t221;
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
    *(uint8_t*)0x7fff001fefbf = t222;
    *(uint8_t*)0x7fff001fefbe = t223;
    *(uint8_t*)0x7fff001fefbd = t224;
    *(uint8_t*)0x7fff001fefbc = t225;
    *(uint8_t*)0x7fff001fefbb = t226;
    *(uint8_t*)0x7fff001fefba = t227;
    *(uint8_t*)0x7fff001fefb9 = t228;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180403dee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809f0f5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809f0f70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810398d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810398e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x95;
    *(uint8_t*)0x7fff001fed7e = 0xb9;
    *(uint8_t*)0x7fff001fed7d = 0x77;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x85;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1810398ec: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t229;
    *(uint8_t*)0x7fff001fed96 = t230;
    *(uint8_t*)0x7fff001fed95 = t231;
    *(uint8_t*)0x7fff001fed94 = t232;
    *(uint8_t*)0x7fff001fed93 = t233;
    *(uint8_t*)0x7fff001fed92 = t234;
    *(uint8_t*)0x7fff001fed91 = t235;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x18103991a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1efd3dc371a07063;

    // 0x18103991d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18103992d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1efd3dc371a07064;

    // 0x181039954: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2862;

    // 0x181039967: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2929;

    // 0x181039981: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x29;
    *(uint8_t*)0x7fff001fed0e = 0x53;
    *(uint8_t*)0x7fff001fed0d = 0xe8;
    *(uint8_t*)0x7fff001fed0c = 0x60;
    *(uint8_t*)0x7fff001fed0b = 0x34;
    *(uint8_t*)0x7fff001fed0a = 0xc9;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = v2955;

    // 0x18103998d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t236;
    *(uint8_t*)0x7fff001fede6 = t237;
    *(uint8_t*)0x7fff001fede5 = t238;
    *(uint8_t*)0x7fff001fede4 = t239;
    *(uint8_t*)0x7fff001fede3 = t240;
    *(uint8_t*)0x7fff001fede2 = t241;
    *(uint8_t*)0x7fff001fede1 = t242;
    *(uint64_t*)0x7fff001fede0 = v2974;

    // 0x181039996: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t243;
    *(uint8_t*)0x7fff001fedbe = t244;
    *(uint8_t*)0x7fff001fedbd = t245;
    *(uint8_t*)0x7fff001fedbc = t246;
    *(uint8_t*)0x7fff001fedbb = t247;
    *(uint8_t*)0x7fff001fedba = t248;
    *(uint8_t*)0x7fff001fedb9 = t249;
    *(uint64_t*)0x7fff001fedb8 = v2987;

    // 0x1810399a2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t250;
    *(uint8_t*)0x7fff001fed2e = t251;
    *(uint8_t*)0x7fff001fed2d = t252;
    *(uint8_t*)0x7fff001fed2c = t253;
    *(uint8_t*)0x7fff001fed2b = t254;
    *(uint8_t*)0x7fff001fed2a = t255;
    *(uint8_t*)0x7fff001fed29 = t256;
    *(uint64_t*)0x7fff001fed28 = v3000;

    // 0x1810399b1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t257;
    *(uint8_t*)0x7fff001fed26 = t258;
    *(uint8_t*)0x7fff001fed25 = t259;
    *(uint8_t*)0x7fff001fed24 = t260;
    *(uint8_t*)0x7fff001fed23 = t261;
    *(uint8_t*)0x7fff001fed22 = t262;
    *(uint8_t*)0x7fff001fed21 = t263;
    *(uint64_t*)0x7fff001fed20 = v3013;

    // 0x1810399c0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t264;
    *(uint8_t*)0x7fff001fedb6 = t265;
    *(uint8_t*)0x7fff001fedb5 = t266;
    *(uint8_t*)0x7fff001fedb4 = t267;
    *(uint8_t*)0x7fff001fedb3 = t268;
    *(uint8_t*)0x7fff001fedb2 = t269;
    *(uint8_t*)0x7fff001fedb1 = t270;
    *(uint64_t*)0x7fff001fedb0 = v3026;

    // 0x1810399cc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x1810399db: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t271;
    *(uint8_t*)0x7fff001fed86 = t272;
    *(uint8_t*)0x7fff001fed85 = t273;
    *(uint8_t*)0x7fff001fed84 = t274;
    *(uint8_t*)0x7fff001fed83 = t275;
    *(uint8_t*)0x7fff001fed82 = t276;
    *(uint8_t*)0x7fff001fed81 = t277;
    *(uint64_t*)0x7fff001fed80 = v3052;

    // 0x1810399ea: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3065;

    // 0x1810399f9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t278;
    *(uint8_t*)0x7fff001fed8e = t279;
    *(uint8_t*)0x7fff001fed8d = t280;
    *(uint8_t*)0x7fff001fed8c = t281;
    *(uint8_t*)0x7fff001fed8b = t282;
    *(uint8_t*)0x7fff001fed8a = t283;
    *(uint8_t*)0x7fff001fed89 = t284;
    *(uint64_t*)0x7fff001fed88 = v3078;

    // 0x181039a08: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x181039b44: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b58: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b63: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x181039b87: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b95: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039bcd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3652;

    // 0x181039c57: cmp r10, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039c66: cmp r10, rbx
    *(bytes<0>*)<sym> = 0xfffffc0000000027;

    // 0x181039c7c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x181039c83: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x181039c96: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3937;

    // 0x181039ca6: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8aab827dd2abac90;

    // 0x181039caf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3974;

    // 0x181039cbf: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfc69b22bf1f64c22;

    // 0x181039cc5: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181039cd2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfc69b22bf1f64c21;

    // 0x181039cd8: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181039d0e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4083;

    // 0x181039d19: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4109;

    // 0x181039d47: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xc7;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0x27;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0xbf;
    *(uint8_t*)0x7fff001fed4a = 0x36;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v4168;

    // 0x181039d58: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0xfa;
    *(uint8_t*)0x7fff001fedd5 = 0x82;
    *(uint8_t*)0x7fff001fedd4 = 0xb5;
    *(uint8_t*)0x7fff001fedd3 = 0xee;
    *(uint8_t*)0x7fff001fedd2 = 0x47;
    *(uint8_t*)0x7fff001fedd1 = 0x21;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x181039d6c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0xbc;
    *(uint8_t*)0x7fff001fed9d = 0x7c;
    *(uint8_t*)0x7fff001fed9c = 0x1c;
    *(uint8_t*)0x7fff001fed9b = 0xc9;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0xe5;
    *(uint64_t*)0x7fff001fed98 = v4209;

    // 0x181039d9e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4265;

    // 0x181039dd1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0x79;
    *(uint8_t*)0x7fff001fed45 = 0x88;
    *(uint8_t*)0x7fff001fed44 = 0xfc;
    *(uint8_t*)0x7fff001fed43 = 0xea;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v4332;

    // 0x181039f07: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33950290e4ea906a;

    // 0x181039f18: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4691;

    // 0x181039f2d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4706;

    // 0x181039f68: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4765;

    // 0x181039ff2: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4930;

    // 0x18103a005: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x18103a020: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x7b;
    *(uint8_t*)0x7fff001fed66 = 0xfe;
    *(uint8_t*)0x7fff001fed65 = 0xbe;
    *(uint8_t*)0x7fff001fed64 = 0xc1;
    *(uint8_t*)0x7fff001fed63 = 0xdf;
    *(uint8_t*)0x7fff001fed62 = 0xf6;
    *(uint8_t*)0x7fff001fed61 = 0x77;
    *(uint64_t*)0x7fff001fed60 = v4993;

    // 0x18103a057: mov qword ptr [r8 + rcx], rbx
    *(uint64_t*)0x7fff001fed00 = v3887;

    // 0x18103a076: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa9;
    *(uint8_t*)0x7fff001fed6e = 0xcb;
    *(uint8_t*)0x7fff001fed6d = 0x12;
    *(uint8_t*)0x7fff001fed6c = 0xb6;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0xe2;
    *(uint64_t*)0x7fff001fed68 = v5097;

    // 0x18103a08d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5121;

    // 0x18103a0bd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xec;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0xc1;
    *(uint8_t*)0x7fff001fedec = 0x12;
    *(uint8_t*)0x7fff001fedeb = 0xe2;
    *(uint8_t*)0x7fff001fedea = 0x9c;
    *(uint8_t*)0x7fff001fede9 = 0xaf;
    *(uint64_t*)0x7fff001fede8 = v5190;

    // 0x18103a0c1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0x53;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0x5e;
    *(uint8_t*)0x7fff001fed73 = 0xb4;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0x79;
    *(uint64_t*)0x7fff001fed70 = v4971;

    // 0x18103a0e4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5243;

    // 0x18103a1fb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5561;

    // 0x18103a242: mov qword ptr [rcx + r12], r14
    *(uint64_t*)0x7fff001fed00 = v5638;

    // 0x18103a296: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5651;

    // 0x18103a29d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xfd;
    *(uint8_t*)0x7fff001fedf6 = 0xb3;
    *(uint8_t*)0x7fff001fedf5 = 0x93;
    *(uint8_t*)0x7fff001fedf4 = 0x17;
    *(uint8_t*)0x7fff001fedf3 = 0xc9;
    *(uint8_t*)0x7fff001fedf2 = 0xfe;
    *(uint8_t*)0x7fff001fedf1 = 0xea;
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x18103a30e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v5914;

    // 0x18103a319: mov ecx, r14d
    *(bytes<0>*)<sym> = t292;

    // 0x18103a34e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5873;

    // 0x18103a363: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t293;
    *(uint8_t*)0x7fff001fedbe = t294;
    *(uint8_t*)0x7fff001fedbd = t295;
    *(uint8_t*)0x7fff001fedbc = t296;
    *(uint8_t*)0x7fff001fedbb = t297;
    *(uint8_t*)0x7fff001fedba = t298;
    *(uint8_t*)0x7fff001fedb9 = t299;
    *(uint64_t*)0x7fff001fedb8 = v6047;

    // 0x18103a3cc: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5903;

    // 0x18103a3d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t300;
    *(uint8_t*)0x7fff001fee1e = t301;
    *(uint8_t*)0x7fff001fee1d = t302;
    *(uint8_t*)0x7fff001fee1c = t303;
    *(uint8_t*)0x7fff001fee1b = t304;
    *(uint8_t*)0x7fff001fee1a = t305;
    *(uint8_t*)0x7fff001fee19 = t306;
    *(uint64_t*)0x7fff001fee18 = v6212;

    // 0x18103a4cf: mov qword ptr [rcx + r11], r10
    *(uint64_t*)0x7fff001fed00 = v6484;

    // 0x18103a4e9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x936e00cc3e79003a;

    // 0x18103a529: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t307;
    *(uint8_t*)0x7fff001fedb6 = t308;
    *(uint8_t*)0x7fff001fedb5 = t309;
    *(uint8_t*)0x7fff001fedb4 = t310;
    *(uint8_t*)0x7fff001fedb3 = t311;
    *(uint8_t*)0x7fff001fedb2 = t312;
    *(uint8_t*)0x7fff001fedb1 = t313;
    *(uint64_t*)0x7fff001fedb0 = v6620;

    // 0x18103a588: mov edx, edi
    *(bytes<0>*)<sym> = t314;

    // 0x18103a58a: and edx, r14d
    *(bytes<0>*)<sym> = t315;

    // 0x18103a591: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103a5a7: mov qword ptr [rax + rsi], r10
    *(uint8_t*)0x7fff001fed07 = 0xb6;
    *(uint8_t*)0x7fff001fed06 = 0xbc;
    *(uint8_t*)0x7fff001fed05 = 0x7c;
    *(uint8_t*)0x7fff001fed04 = 0x1c;
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0x3;
    *(uint8_t*)0x7fff001fed01 = 0xe5;
    *(uint64_t*)0x7fff001fed00 = v6484;

    // 0x18103a5b2: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t314;

    // 0x18103a5c5: mov eax, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x18103a5c8: and eax, 0x1ffffff
    *(bytes<0>*)<sym> = t317;

    // 0x18103a5d0: and esi, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x18103a5d3: and edi, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x18103a5e5: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103a5eb: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103a5f1: sub ecx, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x18103a5fa: shl esi, 0xc
    *(bytes<0>*)<sym> = t320;

    // 0x18103a5fd: sub esi, eax
    *(bytes<0>*)<sym> = t321;

    // 0x18103a620: imul ebx, eax, 0xb56
    *(bytes<0>*)<sym> = t322;

    // 0x18103a649: add edi, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x18103a64b: add esi, edx
    *(bytes<0>*)<sym> = t324;

    // 0x18103a650: adc esi, edi
    *(bytes<0>*)<sym> = t325;

    // 0x18103a657: mov edx, eax
    *(bytes<0>*)<sym> = t326;

    // 0x18103a659: and edx, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x18103a65b: add edx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x18103a65d: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t329;

    // 0x18103a660: and ebx, r14d
    *(bytes<0>*)<sym> = t330;

    // 0x18103a663: neg edx
    *(bytes<0>*)<sym> = t331;

    // 0x18103a665: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t332;

    // 0x18103a668: add edi, 0x460cb9
    *(bytes<0>*)<sym> = t333;

    // 0x18103a66e: and edi, r14d
    *(bytes<0>*)<sym> = t334;

    // 0x18103a67f: and edx, 0x9c4e30
    *(bytes<0>*)<sym> = t335;

    // 0x18103a688: cmp ebx, ecx
    *(bytes<0>*)<sym> = t336;

    // 0x18103a691: cmp edi, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x18103a697: add r8d, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x18103a6a0: lea ecx, [r8 + r15]
    *(bytes<0>*)<sym> = t339;

    // 0x18103a6a6: and ebx, r14d
    *(bytes<0>*)<sym> = t340;

    // 0x18103a6a9: sub ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x18103a6ab: sub ecx, r11d
    *(bytes<0>*)<sym> = t342;

    // 0x18103a6b1: and r9d, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x18103a6bb: shl esi, 0xe
    *(bytes<0>*)<sym> = t344;

    // 0x18103a6c5: or edi, esi
    *(bytes<0>*)<sym> = t345;

    // 0x18103a6cb: and eax, 0xd3a
    *(bytes<0>*)<sym> = t346;

    // 0x18103a6d3: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t347;

    // 0x18103a6de: and r14d, r10d
    *(bytes<0>*)<sym> = t348;

    // 0x18103a6e3: cmp ebx, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x18103a6ea: or esi, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x18103a6f0: cmp r9d, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x18103a6fe: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = 0xfd;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xc9;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v7370;

    // 0x18103a705: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t352;
    *(uint8_t*)0x7fff001fee7e = t353;
    *(uint8_t*)0x7fff001fee7d = t354;
    *(uint8_t*)0x7fff001fee7c = t355;
    *(uint8_t*)0x7fff001fee7b = t356;
    *(uint8_t*)0x7fff001fee7a = t357;
    *(uint8_t*)0x7fff001fee79 = t358;
    *(uint64_t*)0x7fff001fee78 = v7383;

    // 0x18103a70d: mov qword ptr [r9 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t359;
    *(uint8_t*)0x7fff001feebe = t360;
    *(uint8_t*)0x7fff001feebd = t361;
    *(uint8_t*)0x7fff001feebc = t362;
    *(uint8_t*)0x7fff001feebb = t297;
    *(uint8_t*)0x7fff001feeba = t298;
    *(uint8_t*)0x7fff001feeb9 = t299;
    *(uint64_t*)0x7fff001feeb8 = v7396;

    // 0x18103a711: mov qword ptr [r9 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t363;
    *(uint8_t*)0x7fff001feec6 = t364;
    *(uint8_t*)0x7fff001feec5 = t365;
    *(uint8_t*)0x7fff001feec4 = t366;
    *(uint8_t*)0x7fff001feec3 = t367;
    *(uint8_t*)0x7fff001feec2 = t368;
    *(uint8_t*)0x7fff001feec1 = t369;
    *(uint64_t*)0x7fff001feec0 = v6134;

    // 0x18103a71c: mov qword ptr [r9 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
    *(uint64_t*)0x7fff001feef8 = v7420;

    // 0x18103a727: mov qword ptr [r9 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
    *(uint64_t*)0x7fff001fef08 = v7433;

    // 0x18103a732: or edx, r11d
    *(bytes<0>*)<sym> = t384;

    // 0x18103a735: neg edx
    *(bytes<0>*)<sym> = t385;

    // 0x18103a739: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t386;

    // 0x18103a742: and ebx, r11d
    *(bytes<0>*)<sym> = t387;

    // 0x18103a745: or ebx, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x18103a748: or ebx, eax
    *(bytes<0>*)<sym> = t389;

    // 0x18103a74a: add esi, edi
    *(bytes<0>*)<sym> = t390;

    // 0x18103a74c: sub esi, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x18103a75b: add esi, 0x69d
    *(bytes<0>*)<sym> = t392;

    // 0x18103a7d2: imul esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t393;

    // 0x18103a7f0: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v7705;

    // 0x18103a815: mov qword ptr [r9 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7748;

    // 0x18103a831: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0x48;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint8_t*)0x7fff001fefdc = 0xb;
    *(uint8_t*)0x7fff001fefdb = 0x1c;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v7777;

    // 0x18039c49a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x18039c49f;

    // 0x18039c4a7: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x18039c4a9;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t401;
    *(uint8_t*)0x1a749c4e30460cb9 = t401;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t402;
    *(uint8_t*)0x1a749c4e30460cb9 = t402;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t403;
    *(uint8_t*)0x1a749c4e30460cb9 = t403;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t404;
    *(uint8_t*)0x1a749c4e30460cb9 = t404;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t405;
    *(uint8_t*)0x1a749c4e30460cb9 = t405;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t406;
    *(uint8_t*)0x1a749c4e30460cb9 = t406;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t407;
    *(uint8_t*)0x1a749c4e30460cb9 = t407;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t408;
    *(uint8_t*)0x1a749c4e30460cb9 = t408;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t409;
    *(uint8_t*)0x1a749c4e30460cb9 = t409;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t410;
    *(uint8_t*)0x1a749c4e30460cb9 = t410;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t411;
    *(uint8_t*)0x1a749c4e30460cb9 = t411;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t412;
    *(uint8_t*)0x1a749c4e30460cb9 = t412;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t413;
    *(uint8_t*)0x1a749c4e30460cb9 = t413;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t414;
    *(uint8_t*)0x1a749c4e30460cb9 = t414;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t415;
    *(uint8_t*)0x1a749c4e30460cb9 = t415;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t416;
    *(uint8_t*)0x1a749c4e30460cb9 = t416;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t417;
    *(uint8_t*)0x1a749c4e30460cb9 = t417;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t418;
    *(uint8_t*)0x1a749c4e30460cb9 = t418;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t419;
    *(uint8_t*)0x1a749c4e30460cb9 = t419;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t420;
    *(uint8_t*)0x1a749c4e30460cb9 = t420;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t421;
    *(uint8_t*)0x1a749c4e30460cb9 = t421;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t422;
    *(uint8_t*)0x1a749c4e30460cb9 = t422;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t423;
    *(uint8_t*)0x1a749c4e30460cb9 = t423;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t424;
    *(uint8_t*)0x1a749c4e30460cb9 = t424;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t425;
    *(uint8_t*)0x1a749c4e30460cb9 = t425;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t426;
    *(uint8_t*)0x1a749c4e30460cb9 = t426;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t427;
    *(uint8_t*)0x1a749c4e30460cb9 = t427;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t428;
    *(uint8_t*)0x1a749c4e30460cb9 = t428;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t429;
    *(uint8_t*)0x1a749c4e30460cb9 = t429;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t430;
    *(uint8_t*)0x1a749c4e30460cb9 = t430;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t431;
    *(uint8_t*)0x1a749c4e30460cb9 = t431;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t432;
    *(uint8_t*)0x1a749c4e30460cb9 = t432;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t433;
    *(uint8_t*)0x1a749c4e30460cb9 = t433;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t434;
    *(uint8_t*)0x1a749c4e30460cb9 = t434;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t435;
    *(uint8_t*)0x1a749c4e30460cb9 = t435;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t436;
    *(uint8_t*)0x1a749c4e30460cb9 = t436;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t437;
    *(uint8_t*)0x1a749c4e30460cb9 = t437;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t438;
    *(uint8_t*)0x1a749c4e30460cb9 = t438;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t439;
    *(uint8_t*)0x1a749c4e30460cb9 = t439;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t440;
    *(uint8_t*)0x1a749c4e30460cb9 = t440;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t441;
    *(uint8_t*)0x1a749c4e30460cb9 = t441;

    // 0x1a749c4e30460d0b: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t442;
    *(uint8_t*)0x1a749c4e30460cb9 = t442;

    // 0x1a749c4e30460d0d: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t443;
    *(uint8_t*)0x1a749c4e30460cb9 = t443;
```
