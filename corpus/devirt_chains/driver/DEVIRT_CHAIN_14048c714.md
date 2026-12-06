# Devirtualized pseudocode — chain driver_14048c714

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c714` |
| seed | `0x94272855229bd18b` |
| insns_emulated | `4000` |
| expected_insns | `1591` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cce9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1478 |
| raw mem_writes | 6237 |
| stmts after lifting | 3101 |
| constant-only writes before fold | 1686 |
| constant-only writes after fold  | 1686 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 1040 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cceb
```

## CSE common sub-expressions

```
    t1 = (v4950 + v4946)
    t2 = (v4954 & v4952)
    t3 = (v4950 >> 0x29)
    t4 = zext<?>(v4994)
    t5 = (v4995 << 0x29)
    t6 = (v5003 | v4956)
    t7 = (v5017 * v3786)
    t8 = zext<?>(v5035)
    t9 = (v5040 ^ v5038)
   t10 = (v5042 * v5038)
   t11 = (v5053 >> 0x3c)
   t12 = (v5062 >> 0x20)
   t13 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t14 = (v5080 ^ v5078)
   t15 = (v5082 * v5078)
   t16 = (v5093 >> 0x3c)
   t17 = (v5102 >> 0x20)
   t18 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t19 = (v5071 ^ v5049)
   t20 = (v5118 * v5038)
   t21 = (v5111 ^ v5089)
   t22 = (v5129 * v5078)
   t23 = (v5142 - v5010)
   t24 = (v5125 ^ v5140)
   t25 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
   t26 = (v5182 ^ v5180)
   t27 = (v5195 * v5180)
   t28 = (v5206 >> 0x3c)
   t29 = (v5215 >> 0x20)
   t30 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t31 = (v5224 ^ v5202)
   t32 = (v5231 * v5180)
   t33 = (v5238 ^ v5159)
   t34 = concat(0x0, ((v5268 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v5274)
   t36 = (v5036 ^ v5291)
   t37 = (v5293 * v5291)
   t38 = (v5304 >> 0x3c)
   t39 = (v5313 >> 0x20)
   t40 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t41 = (v5322 ^ v5300)
   t42 = (v5329 * v5291)
   t43 = (v5336 ^ v5159)
   t44 = concat(0x0, ((v5362 == 1) ? 0x1 : 0x0))
   t45 = (v5373 + v5010)
   t46 = zext<?>(v5391)
   t47 = (v5144 * v5392)
   t48 = (v5381 - v4869)
   t49 = (v5403 + v5399)
   t50 = (v5419 - v5451)
   t51 = (v5621 * v5392)
   t52 = (v5641 + v5629)
   t53 = (v5649 - v5659)
   t54 = (v5671 + v5663)
   t55 = (v6897 ^ v6893)
   t56 = (v6899 * v6893)
   t57 = (v6910 >> 0x3c)
   t58 = (v6919 >> 0x20)
   t59 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
   t60 = (v6937 ^ v6935)
   t61 = (v6939 * v6935)
   t62 = (v6950 >> 0x3c)
   t63 = (v6959 >> 0x20)
   t64 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
   t65 = (v6928 ^ v6906)
   t66 = (v6975 * v6893)
   t67 = (v6968 ^ v6946)
   t68 = (v6986 * v6935)
   t69 = (v6993 ^ v6982)
   t70 = (v7004 ^ v6997)
   t71 = (v7015 ^ v7013)
   t72 = (v7017 * v7013)
   t73 = (v7028 >> 0x3c)
   t74 = (v7037 >> 0x20)
   t75 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
   t76 = (v7046 ^ v7024)
   t77 = (v7053 * v7013)
   t78 = (v7060 ^ v6982)
   t79 = (v7071 ^ v7064)
   t80 = (v7082 ^ v7080)
   t81 = (v7086 * v7080)
   t82 = (v7097 >> 0x3c)
   t83 = (v7106 >> 0x20)
   t84 = (v7108 >> (zext<64>(extract<7:0>(v7099)) & 0x3f))
   t85 = (v7073 | v7006)
   t86 = (v7115 ^ v7093)
   t87 = (v7129 * v7080)
   t88 = (v7136 ^ v6982)
   t89 = (v7147 ^ v7140)
   t90 = (v7149 | v7122)
   t91 = concat(0x0, ((v7199 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v7205)
   t93 = (v7228 ^ v7226)
   t94 = (v7230 * v7226)
   t95 = (v7241 >> 0x3c)
   t96 = (v7250 >> 0x20)
   t97 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
   t98 = (v7259 ^ v7237)
   t99 = (v7266 * v7226)
  t100 = (v7273 ^ v6982)
  t101 = (v7295 - v6885)
  t102 = (v7297 - v7190)
  t103 = (v7313 * v3773)
  t104 = (v7321 ^ v7319)
  t105 = (v7323 * v7319)
  t106 = (v7334 >> 0x3c)
  t107 = (v7343 >> 0x20)
  t108 = (v7345 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t109 = (v7359 + v7305)
  t110 = (v7352 ^ v7330)
  t111 = (v7369 * v7319)
  t112 = (v7382 ^ v7380)
  t113 = (v7384 * v7380)
  t114 = (v7395 >> 0x3c)
  t115 = (v7404 >> 0x20)
  t116 = (v7406 >> (zext<64>(extract<7:0>(v7397)) & 0x3f))
  t117 = (v7413 ^ v7391)
  t118 = (v7420 * v7380)
  t119 = (v7427 ^ v7376)
  t120 = (v7440 ^ v7438)
  t121 = (v7453 * v7438)
  t122 = (v7464 >> 0x3c)
  t123 = (v7473 >> 0x20)
  t124 = (v7475 >> (zext<64>(extract<7:0>(v7466)) & 0x3f))
  t125 = (v7489 ^ v7431)
  t126 = (v7482 ^ v7460)
  t127 = (v7498 * v7438)
  t128 = (v7505 ^ v7376)
  t129 = (v7516 ^ v7509)
  t130 = (v7518 | v7491)
  t131 = (v7534 ^ v7532)
  t132 = (v7536 * v7532)
  t133 = (v7547 >> 0x3c)
  t134 = (v7556 >> 0x20)
  t135 = (v7558 >> (zext<64>(extract<7:0>(v7549)) & 0x3f))
  t136 = (v7565 ^ v7543)
  t137 = (v7572 * v7532)
  t138 = (v7579 ^ v7376)
  t139 = (v7590 ^ v7583)
  t140 = (v7361 * v7213)
  t141 = (v7190 + v7599)
  t142 = (v7616 + v6885)
  t143 = (v7626 - v7618)
  t144 = (v7592 | v7525)
  t145 = concat(0x0, ((v7658 == 0) ? 0x1 : 0x0))
  t146 = zext<?>(v7679)
  t147 = (v7691 ^ v7689)
  t148 = (v7693 * v7689)
  t149 = (v7704 >> 0x3c)
  t150 = (v7713 >> 0x20)
  t151 = (v7715 >> (zext<64>(extract<7:0>(v7706)) & 0x3f))
  t152 = (v7722 ^ v7700)
  t153 = (v7747 * v7689)
  t154 = (v7754 ^ v5159)
  t155 = (v7758 - v6885)
  t156 = (v7776 - v7190)
  t157 = (v7784 - v7599)
  t158 = (v7808 + v7800)
  t159 = (v7618 + v3656)
  t160 = (v8350 * v8352)
  t161 = (v8354 - v8318)
  t162 = (v8370 - v8318)
  t163 = (v8372 - v8366)
  t164 = (v8388 - v8318)
  t165 = (v8390 - v8366)
  t166 = (v8352 - v8318)
  t167 = (v8406 - v8366)
  t168 = (v8366 + v8318)
  t169 = (v8432 | v8434)
  t170 = (v8380 * v8436)
  t171 = (v8398 - v8454)
  t172 = (v8466 - v8454)
  t173 = (v8422 + v8454)
  t174 = (v8522 - v8520)
  t175 = (v8534 | v8430)
  t176 = (v8588 * v8524)
  t177 = (v8041 - v8520)
  t178 = (v8594 - v8590)
  t179 = (v8524 - v8590)
  t180 = (v8590 + v8520)
  t181 = (v8776 * v8430)
  t182 = (v8788 - v8784)
  t183 = (v8784 + v8756)
  t184 = (v8873 - v8875)
  t185 = (v8877 * v8871)
  t186 = (v8885 + v8875)
  t187 = zext<?>(v8925)
  t188 = zext<?>(v8933)
  t189 = zext<?>(v8938)
  t190 = (v8947 - v7664)
  t191 = (v8949 * v8889)
  t192 = (v8957 + v7664)
  t193 = zext<?>(v8980)
  t194 = zext<?>(v8985)
  t195 = zext<?>(v8993)
  t196 = zext<?>(v9001)
  t197 = (v9009 >> 0x1e)
  t198 = zext<?>(v9018)
  t199 = zext<?>(v9021)
  t200 = zext<?>(v9038)
  t201 = zext<?>(v9041)
  t202 = concat(0x0, (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v9083)
  t205 = zext<?>(v9094)
  t206 = zext<?>(v9103)
  t207 = (v9104 << 0x1e)
  t208 = (v9002 | v9114)
  t209 = zext<?>(v9130)
  t210 = zext<?>(v9138)
  t211 = (v8923 >> 0x3c)
  t212 = concat(0x0, (0xf | extract<7:0>(v9153)))
  t213 = concat(extract<63:8>(v9022), (((~(v9171) & ~(v9175)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v9179)
  t215 = concat(extract<63:8>(v9180), ((v9193 == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, ((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9193 == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9193 == 1) ? 0x1 : 0x0)) | (((~(v9171) & ~(v9175)) == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v9180), (((~(v9213) & ~(v9217)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v9221)
  t220 = zext<?>(v9230)
  t221 = concat(extract<63:8>(v9231), ((v9244 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, (0xf + extract<7:0>(v9153)))
  t223 = concat(0x0, ((0xf + extract<7:0>(v9153)) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9193 == 1) ? 0x1 : 0x0)) | (((~(v9171) & ~(v9175)) == 1) ? 0x1 : 0x0))))
  t224 = concat(0x0, ((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9244 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, (((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9244 == 1) ? 0x1 : 0x0)) | (((~(v9213) & ~(v9217)) == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9244 == 1) ? 0x1 : 0x0)) | (((~(v9213) & ~(v9217)) == 1) ? 0x1 : 0x0)) + (0xf | extract<7:0>(v9153))))
  t227 = concat(0x0, (((0xf + extract<7:0>(v9153)) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9193 == 1) ? 0x1 : 0x0)) | (((~(v9171) & ~(v9175)) == 1) ? 0x1 : 0x0))) - ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9244 == 1) ? 0x1 : 0x0)) | (((~(v9213) & ~(v9217)) == 1) ? 0x1 : 0x0)) + (0xf | extract<7:0>(v9153)))))
  t228 = zext<?>(v9295)
  t229 = (v9296 << 0x3c)
  t230 = (v9121 & v9305)
  t231 = (v9307 | v9298)
  t232 = (v9321 - v9314)
  t233 = (v9347 * v9323)
  t234 = (v9354 + v9314)
  t235 = (0x533fc + (v9753 + v9755))
  t236 = concat(extract<63:8>(v9846), 0x0)
  t237 = (v10065 * v7206)
  t238 = (v10073 - v10089)
  t239 = (v10081 + v10089)
  t240 = (v10134 - v10136)
  t241 = (v10138 * v10146)
  t242 = (v10148 + v10136)
  t243 = (v10171 - v10136)
  t244 = (v10173 * v10181)
  t245 = (v10187 - v10136)
  t246 = (v10189 - v10183)
  t247 = (v10209 + v10136)
  t248 = (v10245 - v10247)
  t249 = (v10261 ^ v10257)
  t250 = (v10263 * v10257)
  t251 = (v10274 >> 0x3c)
  t252 = (v10283 >> 0x20)
  t253 = (v10285 >> (zext<64>(extract<7:0>(v10276)) & 0x3f))
  t254 = (v10299 * v10249)
  t255 = (v10301 + v10247)
  t256 = (v10292 ^ v10270)
  t257 = (v10315 * v10257)
  t258 = (v10328 ^ v10326)
  t259 = (v10330 * v10326)
  t260 = (v10341 >> 0x3c)
  t261 = (v10350 >> 0x20)
  t262 = (v10352 >> (zext<64>(extract<7:0>(v10343)) & 0x3f))
  t263 = (v10359 ^ v10337)
  t264 = (v10366 * v10326)
  t265 = (v10373 ^ v10322)
  t266 = (v10384 ^ v10377)
  t267 = (v10393 * v10386)
  t268 = (v10399 - v10313)
  t269 = (v10395 - v10313)
  t270 = (v10431 + v10423)
  t271 = (v10474 - v10476)
  t272 = (v10478 * v10146)
  t273 = (v10486 + v10476)
  t274 = (v10509 - v10511)
  t275 = (v10513 * v10146)
  t276 = (v10521 + v10511)
  t277 = (v10544 - v10546)
  t278 = (v10556 * v10548)
  t279 = (v10583 - v10558)
  t280 = (v10599 + v10591)
  t281 = (v10548 - v10558)
  t282 = (v10558 + v10546)
  t283 = (v10704 - v10702)
  t284 = (v10714 + v10706)
  t285 = (v10724 - v10702)
  t286 = (v10716 * v10734)
  t287 = (v10726 - v10736)
  t288 = (v10748 + v10740)
  t289 = (v10766 + v10736)
  t290 = (v10782 + v10774)
  t291 = (v10958 * v10734)
  t292 = (v10948 - v10966)
  t293 = (v10978 + v10970)
  t294 = (v11000 + v10992)
  t295 = (v11030 + v10966)
  t296 = (v11062 + v11054)
  t297 = (v11064 + v9757)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v3669)
  t383 = extract<55:48>(v3669)
  t384 = extract<47:40>(v3669)
  t385 = extract<39:32>(v3669)
  t386 = extract<31:24>(v3669)
  t387 = extract<23:16>(v3669)
  t388 = extract<15:8>(v3669)
  t389 = extract<63:56>(v3682)
  t390 = extract<55:48>(v3682)
  t391 = extract<47:40>(v3682)
  t392 = extract<39:32>(v3682)
  t393 = extract<31:24>(v3682)
  t394 = extract<23:16>(v3682)
  t395 = extract<15:8>(v3682)
  t396 = extract<63:56>(v3708)
  t397 = extract<55:48>(v3708)
  t398 = extract<47:40>(v3708)
  t399 = extract<39:32>(v3708)
  t400 = extract<31:24>(v3708)
  t401 = extract<23:16>(v3708)
  t402 = extract<15:8>(v3708)
  t403 = extract<63:56>(v3721)
  t404 = extract<55:48>(v3721)
  t405 = extract<47:40>(v3721)
  t406 = extract<39:32>(v3721)
  t407 = extract<31:24>(v3721)
  t408 = extract<23:16>(v3721)
  t409 = extract<15:8>(v3721)
  t410 = extract<63:56>(v3747)
  t411 = extract<55:48>(v3747)
  t412 = extract<47:40>(v3747)
  t413 = extract<39:32>(v3747)
  t414 = extract<31:24>(v3747)
  t415 = extract<23:16>(v3747)
  t416 = extract<15:8>(v3747)
  t417 = extract<63:56>(v3760)
  t418 = extract<55:48>(v3760)
  t419 = extract<47:40>(v3760)
  t420 = extract<39:32>(v3760)
  t421 = extract<31:24>(v3760)
  t422 = extract<23:16>(v3760)
  t423 = extract<15:8>(v3760)
  t424 = extract<63:56>(v3773)
  t425 = extract<55:48>(v3773)
  t426 = extract<47:40>(v3773)
  t427 = extract<39:32>(v3773)
  t428 = extract<31:24>(v3773)
  t429 = extract<23:16>(v3773)
  t430 = extract<15:8>(v3773)
  t431 = extract<63:56>(v3786)
  t432 = extract<55:48>(v3786)
  t433 = extract<47:40>(v3786)
  t434 = extract<39:32>(v3786)
  t435 = extract<31:24>(v3786)
  t436 = extract<23:16>(v3786)
  t437 = extract<15:8>(v3786)
  t438 = extract<63:56>(v3799)
  t439 = extract<55:48>(v3799)
  t440 = extract<47:40>(v3799)
  t441 = extract<39:32>(v3799)
  t442 = extract<31:24>(v3799)
  t443 = extract<23:16>(v3799)
  t444 = extract<15:8>(v3799)
  t445 = extract<63:56>(v3812)
  t446 = extract<55:48>(v3812)
  t447 = extract<47:40>(v3812)
  t448 = extract<39:32>(v3812)
  t449 = extract<31:24>(v3812)
  t450 = extract<23:16>(v3812)
  t451 = extract<15:8>(v3812)
  t452 = extract<63:56>(v3825)
  t453 = extract<55:48>(v3825)
  t454 = extract<47:40>(v3825)
  t455 = extract<39:32>(v3825)
  t456 = extract<31:24>(v3825)
  t457 = extract<23:16>(v3825)
  t458 = extract<15:8>(v3825)
  t459 = (v4956 - v4965)
  t460 = ((0x27f0b5 + extract<31:0>(v4972)) + zext<?>(v4988))
  t461 = extract<63:56>(v5019)
  t462 = extract<55:48>(v5019)
  t463 = extract<47:40>(v5019)
  t464 = extract<39:32>(v5019)
  t465 = extract<31:24>(v5019)
  t466 = extract<23:16>(v5019)
  t467 = extract<15:8>(v5019)
  t468 = extract<7:0>(v5019)
  t469 = zext<?>(v5034)
  t470 = (v5152 - v5161)
  t471 = extract<63:56>(v5036)
  t472 = extract<55:48>(v5036)
  t473 = extract<47:40>(v5036)
  t474 = extract<39:32>(v5036)
  t475 = extract<31:24>(v5035)
  t476 = extract<23:16>(v5035)
  t477 = extract<15:8>(v5035)
  t478 = extract<63:56>(v5159)
  t479 = extract<55:48>(v5159)
  t480 = extract<47:40>(v5159)
  t481 = extract<39:32>(v5159)
  t482 = extract<31:24>(v5159)
  t483 = extract<23:16>(v5159)
  t484 = extract<15:8>(v5159)
  t485 = (v5242 - v5260)
  t486 = (extract<31:0>(v5272) & extract<31:0>(v5178))
  t487 = extract<31:24>(v5274)
  t488 = extract<23:16>(v5274)
  t489 = extract<15:8>(v5274)
  t490 = (v5340 - v5347)
  t491 = extract<31:0>(v5364)
  t492 = (v5274 & extract<31:0>(v5364))
  t493 = (extract<31:0>(v7203) & 0x1)
  t494 = extract<63:56>(v7206)
  t495 = extract<55:48>(v7206)
  t496 = extract<47:40>(v7206)
  t497 = extract<39:32>(v7206)
  t498 = extract<31:24>(v7205)
  t499 = extract<23:16>(v7205)
  t500 = extract<15:8>(v7205)
  t501 = extract<63:56>(v7277)
  t502 = extract<55:48>(v7277)
  t503 = extract<47:40>(v7277)
  t504 = extract<39:32>(v7277)
  t505 = extract<31:24>(v7277)
  t506 = extract<23:16>(v7277)
  t507 = extract<15:8>(v7277)
  t508 = extract<63:56>(v7315)
  t509 = extract<55:48>(v7315)
  t510 = extract<47:40>(v7315)
  t511 = extract<39:32>(v7315)
  t512 = extract<31:24>(v7315)
  t513 = extract<23:16>(v7315)
  t514 = extract<15:8>(v7315)
  t515 = (extract<31:0>(v7668) & extract<31:0>(v5364))
  t516 = extract<63:56>(v7758)
  t517 = extract<55:48>(v7758)
  t518 = extract<47:40>(v7758)
  t519 = extract<39:32>(v7758)
  t520 = extract<31:24>(v7758)
  t521 = extract<23:16>(v7758)
  t522 = extract<15:8>(v7758)
  t523 = extract<63:56>(v7838)
  t524 = extract<55:48>(v7838)
  t525 = extract<47:40>(v7838)
  t526 = extract<39:32>(v7838)
  t527 = extract<31:24>(v7838)
  t528 = extract<23:16>(v7838)
  t529 = extract<15:8>(v7838)
  t530 = extract<63:56>(v8436)
  t531 = extract<55:48>(v8436)
  t532 = extract<47:40>(v8436)
  t533 = extract<39:32>(v8436)
  t534 = extract<31:24>(v8436)
  t535 = extract<23:16>(v8436)
  t536 = extract<15:8>(v8436)
  t537 = extract<63:56>(v8543)
  t538 = extract<55:48>(v8543)
  t539 = extract<47:40>(v8543)
  t540 = extract<39:32>(v8543)
  t541 = extract<31:24>(v8543)
  t542 = extract<23:16>(v8543)
  t543 = extract<15:8>(v8543)
  t544 = extract<63:56>(v8570)
  t545 = extract<55:48>(v8570)
  t546 = extract<47:40>(v8570)
  t547 = extract<39:32>(v8570)
  t548 = extract<31:24>(v8570)
  t549 = extract<23:16>(v8570)
  t550 = extract<15:8>(v8570)
  t551 = extract<63:56>(v8652)
  t552 = extract<55:48>(v8652)
  t553 = extract<47:40>(v8652)
  t554 = extract<39:32>(v8652)
  t555 = extract<31:24>(v8652)
  t556 = extract<23:16>(v8652)
  t557 = extract<15:8>(v8652)
  t558 = extract<63:56>(v8823)
  t559 = extract<55:48>(v8823)
  t560 = extract<47:40>(v8823)
  t561 = extract<39:32>(v8823)
  t562 = extract<31:24>(v8823)
  t563 = extract<23:16>(v8823)
  t564 = extract<15:8>(v8823)
  t565 = extract<63:56>(v8871)
  t566 = extract<55:48>(v8871)
  t567 = extract<47:40>(v8871)
  t568 = extract<39:32>(v8871)
  t569 = extract<31:24>(v8871)
  t570 = extract<23:16>(v8871)
  t571 = extract<15:8>(v8871)
  t572 = extract<63:56>(v8902)
  t573 = extract<55:48>(v8902)
  t574 = extract<47:40>(v8902)
  t575 = extract<39:32>(v8902)
  t576 = extract<31:24>(v8902)
  t577 = extract<23:16>(v8902)
  t578 = extract<15:8>(v8902)
  t579 = (0x5b32666a | extract<31:0>(v8923))
  t580 = extract<31:0>((v7664 + v8923))
  t581 = (v8933 - v8925)
  t582 = extract<63:56>(v8961)
  t583 = extract<55:48>(v8961)
  t584 = extract<47:40>(v8961)
  t585 = extract<39:32>(v8961)
  t586 = extract<31:24>(v8961)
  t587 = extract<23:16>(v8961)
  t588 = extract<15:8>(v8961)
  t589 = extract<31:0>(v8923)
  t590 = (v8980 & 0x3fffffff)
  t591 = (v8933 & 0x3fffffff)
  t592 = (v8938 & 0x3fffffff)
  t593 = extract<31:0>(v9011)
  t594 = (v9018 & 0x3fffffff)
  t595 = extract<31:0>((v9031 + v9011))
  t596 = (extract<31:0>(v9011) | 0xc3ac8c75)
  t597 = (v8985 - v8993)
  t598 = (v9001 - v8993)
  t599 = (v9038 + extract<31:0>(v9064))
  t600 = (v9083 - v9041)
  t601 = (v9094 - extract<31:0>(v9081))
  t602 = (v9083 & 0x3fffffff)
  t603 = (v9103 & 0x3fffffff)
  t604 = (v9021 - v9130)
  t605 = (0xc3ac8c75 + extract<31:0>(v9064))
  t606 = (v9179 & 0x3fffffff)
  t607 = (v9138 - v9130)
  t608 = (v9041 + extract<31:0>(v9081))
  t609 = -(v9221)
  t610 = (v9230 & 0x3fffffff)
  t611 = (((0xf + extract<7:0>(v9153)) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9193 == 1) ? 0x1 : 0x0)) | (((~(v9171) & ~(v9175)) == 1) ? 0x1 : 0x0))) - ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9244 == 1) ? 0x1 : 0x0)) | (((~(v9213) & ~(v9217)) == 1) ? 0x1 : 0x0)) + (0xf | extract<7:0>(v9153))))
  t612 = zext<?>(v9294)
  t613 = extract<63:56>(v9358)
  t614 = extract<55:48>(v9358)
  t615 = extract<47:40>(v9358)
  t616 = extract<39:32>(v9358)
  t617 = extract<31:24>(v9358)
  t618 = extract<23:16>(v9358)
  t619 = extract<15:8>(v9358)
  t620 = extract<63:56>(v9757)
  t621 = extract<55:48>(v9757)
  t622 = extract<47:40>(v9757)
  t623 = extract<39:32>(v9757)
  t624 = extract<31:24>(v9757)
  t625 = extract<23:16>(v9757)
  t626 = extract<15:8>(v9757)
  t627 = extract<63:56>(v8512)
  t628 = extract<55:48>(v8512)
  t629 = extract<47:40>(v8512)
  t630 = extract<39:32>(v8512)
  t631 = extract<31:24>(v8512)
  t632 = extract<23:16>(v8512)
  t633 = extract<15:8>(v8512)
  t634 = extract<63:56>(v9794)
  t635 = extract<55:48>(v9794)
  t636 = extract<47:40>(v9794)
  t637 = extract<39:32>(v9794)
  t638 = extract<31:24>(v9794)
  t639 = extract<23:16>(v9794)
  t640 = extract<15:8>(v9794)
  t641 = extract<63:56>(v9807)
  t642 = extract<55:48>(v9807)
  t643 = extract<47:40>(v9807)
  t644 = extract<39:32>(v9807)
  t645 = extract<31:24>(v9807)
  t646 = extract<23:16>(v9807)
  t647 = extract<15:8>(v9807)
  t648 = extract<63:56>(v9820)
  t649 = extract<55:48>(v9820)
  t650 = extract<47:40>(v9820)
  t651 = extract<39:32>(v9820)
  t652 = extract<31:24>(v9820)
  t653 = extract<23:16>(v9820)
  t654 = extract<15:8>(v9820)
  t655 = extract<63:56>(v9833)
  t656 = extract<55:48>(v9833)
  t657 = extract<47:40>(v9833)
  t658 = extract<39:32>(v9833)
  t659 = extract<31:24>(v9833)
  t660 = extract<23:16>(v9833)
  t661 = extract<15:8>(v9833)
  t662 = extract<63:56>(v9846)
  t663 = extract<55:48>(v9846)
  t664 = extract<47:40>(v9846)
  t665 = extract<39:32>(v9846)
  t666 = extract<31:24>(v9846)
  t667 = extract<23:16>(v9846)
  t668 = extract<15:8>(v9846)
  t669 = extract<63:56>(v10115)
  t670 = extract<55:48>(v10115)
  t671 = extract<47:40>(v10115)
  t672 = extract<39:32>(v10115)
  t673 = extract<31:24>(v10115)
  t674 = extract<23:16>(v10115)
  t675 = extract<15:8>(v10115)
  t676 = extract<63:56>(v10152)
  t677 = extract<55:48>(v10152)
  t678 = extract<47:40>(v10152)
  t679 = extract<39:32>(v10152)
  t680 = extract<31:24>(v10152)
  t681 = extract<23:16>(v10152)
  t682 = extract<15:8>(v10152)
  t683 = extract<63:56>(v10217)
  t684 = extract<55:48>(v10217)
  t685 = extract<47:40>(v10217)
  t686 = extract<39:32>(v10217)
  t687 = extract<31:24>(v10217)
  t688 = extract<23:16>(v10217)
  t689 = extract<15:8>(v10217)
  t690 = extract<63:56>(v10455)
  t691 = extract<55:48>(v10455)
  t692 = extract<47:40>(v10455)
  t693 = extract<39:32>(v10455)
  t694 = extract<31:24>(v10455)
  t695 = extract<23:16>(v10455)
  t696 = extract<15:8>(v10455)
  t697 = extract<63:56>(v10490)
  t698 = extract<55:48>(v10490)
  t699 = extract<47:40>(v10490)
  t700 = extract<39:32>(v10490)
  t701 = extract<31:24>(v10490)
  t702 = extract<23:16>(v10490)
  t703 = extract<15:8>(v10490)
  t704 = extract<63:56>(v10525)
  t705 = extract<55:48>(v10525)
  t706 = extract<47:40>(v10525)
  t707 = extract<39:32>(v10525)
  t708 = extract<31:24>(v10525)
  t709 = extract<23:16>(v10525)
  t710 = extract<15:8>(v10525)
  t711 = extract<63:56>(v10645)
  t712 = extract<55:48>(v10645)
  t713 = extract<47:40>(v10645)
  t714 = extract<39:32>(v10645)
  t715 = extract<31:24>(v10645)
  t716 = extract<23:16>(v10645)
  t717 = extract<15:8>(v10645)
  t718 = extract<63:56>(v10796)
  t719 = extract<55:48>(v10796)
  t720 = extract<47:40>(v10796)
  t721 = extract<39:32>(v10796)
  t722 = extract<31:24>(v10796)
  t723 = extract<23:16>(v10796)
  t724 = extract<15:8>(v10796)
  t725 = extract<7:0>(v11138)
  t726 = (0x2 * extract<7:0>(v11138))
  t727 = (0x3 * extract<7:0>(v11138))
  t728 = (0x4 * extract<7:0>(v11138))
  t729 = (0x5 * extract<7:0>(v11138))
  t730 = (0x6 * extract<7:0>(v11138))
  t731 = (0x7 * extract<7:0>(v11138))
  t732 = (0x8 * extract<7:0>(v11138))
  t733 = (0x9 * extract<7:0>(v11138))
  t734 = (0xa * extract<7:0>(v11138))
  t735 = (0xb * extract<7:0>(v11138))
  t736 = (0xc * extract<7:0>(v11138))
  t737 = (0xd * extract<7:0>(v11138))
  t738 = (0xe * extract<7:0>(v11138))
  t739 = (0xf * extract<7:0>(v11138))
  t740 = (0x10 * extract<7:0>(v11138))
  t741 = (0x11 * extract<7:0>(v11138))
  t742 = (0x12 * extract<7:0>(v11138))
  t743 = (0x13 * extract<7:0>(v11138))
  t744 = (0x14 * extract<7:0>(v11138))
  t745 = (0x15 * extract<7:0>(v11138))
  t746 = (0x16 * extract<7:0>(v11138))
  t747 = (0x17 * extract<7:0>(v11138))
  t748 = (0x18 * extract<7:0>(v11138))
  t749 = (0x19 * extract<7:0>(v11138))
  t750 = (0x1a * extract<7:0>(v11138))
  t751 = (0x1b * extract<7:0>(v11138))
  t752 = (0x1c * extract<7:0>(v11138))
  t753 = (0x1d * extract<7:0>(v11138))
  t754 = (0x1e * extract<7:0>(v11138))
  t755 = (0x1f * extract<7:0>(v11138))
  t756 = (0x20 * extract<7:0>(v11138))
  t757 = (0x21 * extract<7:0>(v11138))
  t758 = (0x22 * extract<7:0>(v11138))
  t759 = (0x23 * extract<7:0>(v11138))
  t760 = (0x24 * extract<7:0>(v11138))
  t761 = (0x25 * extract<7:0>(v11138))
  t762 = (0x26 * extract<7:0>(v11138))
  t763 = (0x27 * extract<7:0>(v11138))
  t764 = (0x28 * extract<7:0>(v11138))
  t765 = (0x29 * extract<7:0>(v11138))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140efd4e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404f4e7f: mov rbp, rsp
    rbp = v2770;

    // 0x1404f4e89: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1404f4e91: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1404f4eb0: mov rax, rcx
    rax = v2807;

    // 0x1404f4eb3: mov r9, rcx
    r9 = v2807;

    // 0x1404f4f11: imul rcx, r15
    rcx = v2829;

    // 0x1404f4f4a: mov rax, r9
    rax = v2817;

    // 0x1404f4f5d: imul rcx, r15
    rcx = v3004;

    // 0x1404f4f78: mov rax, r9
    rax = v2817;

    // 0x1404f4f8b: imul rcx, r15
    rcx = v3064;

    // 0x1404f4fa6: mov rax, r9
    rax = v2817;

    // 0x1404f4fb9: imul rcx, r15
    rcx = v3124;

    // 0x1404f4fd8: mov rax, r9
    rax = v2817;

    // 0x1404f4fef: imul rcx, r15
    rcx = v3206;

    // 0x1404f500a: mov rax, r9
    rax = v2817;

    // 0x1404f501d: imul rcx, r15
    rcx = v3266;

    // 0x1404f5027: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1404f5034: mov rcx, rax
    rcx = v3294;

    // 0x1404f5037: mov rdi, rax
    rdi = v3294;

    // 0x1404f504d: mov r8, r13
    r8 = v3322;

    // 0x1404f505f: add r8, rax
    r8 = v3335;

    // 0x1404f5062: mov r10, rdi
    r10 = v3300;

    // 0x1404f5065: mov r14, rdi
    r14 = v3300;

    // 0x1404f5084: mov rax, rdi
    rax = v3387;

    // 0x1404f508b: add rax, r8
    rax = v3350;

    // 0x1404f50bb: mov rcx, rax
    rcx = v3411;

    // 0x1404f50dc: mov rax, r14
    rax = v3360;

    // 0x1404f50ea: mov r14, r12
    r14 = v2673;

    // 0x1404f5116: mov r12, rcx
    r12 = v3469;

    // 0x1404f5135: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x1404f513f: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x1404f514a: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x1404f515d: mov rax, qword ptr [r14 + 0x50]
    rax = v2054;

    // 0x1404f5165: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x1404f5170: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x1404f517e: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x1404f518c: mov rax, qword ptr [r14 + 0xf8]
    rax = v2053;

    // 0x1404f519a: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x1404f51a8: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x1404f51b6: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x1404f51c4: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x1404f51d2: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x1404f51ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2934;

    // 0x1404f51ee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2964;

    // 0x1404f526f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3024;

    // 0x1404f5273: mov rax, qword ptr [rax + rcx]
    rax = v3842;

    // 0x1404f5288: mov rcx, qword ptr [rbp - 8]
    rcx = v3084;

    // 0x1404f528c: mov rax, qword ptr [rax + rcx]
    rax = v3842;

    // 0x1404f52a1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3144;

    // 0x1404f52a5: mov rax, qword ptr [rax + rcx]
    rax = v3842;

    // 0x1404f52ba: mov rax, qword ptr [rax + r11]
    rax = v3842;

    // 0x1404f52cf: mov rax, qword ptr [rax + rbx]
    rax = v3842;

    // 0x1404f530b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x1404f5312: mov r14, qword ptr [rbp - 0x18]
    r14 = v2792;

    // 0x1404f5329: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4229;

    // 0x1404f5335: mov rax, r13
    rax = v4241;

    // 0x1404f5341: mov r15, qword ptr [rbp - 0x28]
    r15 = v2854;

    // 0x1404f5345: imul rax, r15
    rax = v4253;

    // 0x1404f5349: mov rax, qword ptr [rax + rcx]
    rax = v3842;

    // 0x1404f5357: mov rsi, rax
    rsi = v4275;

    // 0x1404f535a: mov rdi, rax
    rdi = v4275;

    // 0x1404f5364: mov rcx, rsi
    rcx = v4290;

    // 0x1404f536b: mov rax, rsi
    rax = v4290;

    // 0x1404f5386: mov rsi, rdi
    rsi = v4281;

    // 0x1404f5389: mov r9, rdi
    r9 = v4281;

    // 0x1404f5393: mov rcx, rsi
    rcx = v4343;

    // 0x1404f539a: mov rdi, rsi
    rdi = v4343;

    // 0x1404f53ae: mov r8, rdi
    r8 = v4379;

    // 0x1404f53bb: mov rsi, r9
    rsi = v4334;

    // 0x1404f53c9: mov rcx, rsi
    rcx = v4414;

    // 0x1404f53d0: mov rdi, rsi
    rdi = v4414;

    // 0x1404f53f1: mov r10, r8
    r10 = v4390;

    // 0x1404f5419: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3734;

    // 0x1404f5430: mov rdi, rdx
    rdi = v4494;

    // 0x1404f5445: mov r8, r9
    r8 = v4334;

    // 0x1404f544f: mov rcx, r8
    rcx = v4552;

    // 0x1404f5456: mov r9, r8
    r9 = v4552;

    // 0x1404f5481: mov rsi, rcx
    rsi = v4613;

    // 0x1404f5484: mov rcx, r14
    rcx = v4209;

    // 0x1404f54a2: mov r8, rsi
    r8 = v4620;

    // 0x1404f54a9: mov r9, rdi
    r9 = v4523;

    // 0x1404f54af: sub rdx, rcx
    rdx = v4670;

    // 0x1404f54c5: sub rax, rcx
    rax = v4704;

    // 0x1404f54cb: add r9, rcx
    r9 = v4720;

    // 0x1404f54ce: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2884;

    // 0x1404f54d2: imul rsi, rdi
    rsi = v4688;

    // 0x1404f54dc: mov rsi, r15
    rsi = v4269;

    // 0x1404f54df: imul rax, r15
    rax = v4742;

    // 0x1404f54f4: mov rdx, rbx
    rdx = v4200;

    // 0x1404f550e: mov rcx, r14
    rcx = v4209;

    // 0x1404f5514: sub rcx, r11
    rcx = v4818;

    // 0x1404f5537: imul r14, rdi
    r14 = v4861;

    // 0x1404f553b: mov rax, r13
    rax = v4696;

    // 0x1404f5544: sub rax, r11
    rax = v4883;

    // 0x1404f5547: imul rax, rsi
    rax = v4891;

    // 0x1404f5574: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3708;

    // 0x1404f5578: lea rax, [rdx + r13]
    rax = t1;

    // 0x1404f5586: and rcx, rax
    rcx = t2;

    // 0x1404f5596: shr rdx, 0x29
    rdx = t3;

    // 0x1404f55a1: adc r13d, edx
    r13 = t4;

    // 0x1404f55a4: shl r13, 0x29
    r13 = t5;

    // 0x1404f55a8: or r13, rcx
    r13 = t6;

    // 0x1404f55b5: imul rax, qword ptr [rbp - 0x118]
    rax = t7;

    // 0x1404f55c4: movzx edi, al
    rdi = t8;

    // 0x1404f55d1: mov rsi, rdi
    rsi = v5036;

    // 0x1404f55d4: xor rsi, r10
    rsi = t9;

    // 0x1404f55d7: imul rsi, r10
    rsi = t10;

    // 0x1404f55db: mov rcx, rsi
    rcx = v5049;

    // 0x1404f55de: shr rcx, 0x3c
    rcx = t11;

    // 0x1404f55e2: mov rdx, rsi
    rdx = v5049;

    // 0x1404f55e5: shr rdx, 0x20
    rdx = t12;

    // 0x1404f55e9: shr rdx, cl
    rdx = t13;

    // 0x1404f55f6: mov r9, rdi
    r9 = v5036;

    // 0x1404f55f9: xor r9, r8
    r9 = t14;

    // 0x1404f55fc: imul r9, r8
    r9 = t15;

    // 0x1404f5600: mov rcx, r9
    rcx = v5089;

    // 0x1404f5603: shr rcx, 0x3c
    rcx = t16;

    // 0x1404f5607: mov rax, r9
    rax = v5089;

    // 0x1404f560a: shr rax, 0x20
    rax = t17;

    // 0x1404f560e: shr rax, cl
    rax = t18;

    // 0x1404f5611: xor rdx, rsi
    rdx = t19;

    // 0x1404f5614: imul rdx, r10
    rdx = t20;

    // 0x1404f5618: xor rax, r9
    rax = t21;

    // 0x1404f561b: imul rax, r8
    rax = t22;

    // 0x1404f561f: mov rcx, rax
    rcx = v5136;

    // 0x1404f5629: sub rax, r13
    rax = t23;

    // 0x1404f562c: xor rdx, rcx
    rdx = t24;

    // 0x1404f562f: mov r10, rcx
    r10 = v5140;

    // 0x1404f5641: sete sil
    rsi = t25;

    // 0x1404f564f: mov r8, rdi
    r8 = v5036;

    // 0x1404f5656: xor r8, rdx
    r8 = t26;

    // 0x1404f5659: imul r8, rdx
    r8 = t27;

    // 0x1404f565d: mov rcx, r8
    rcx = v5202;

    // 0x1404f5660: shr rcx, 0x3c
    rcx = t28;

    // 0x1404f5664: mov r9, r8
    r9 = v5202;

    // 0x1404f5667: shr r9, 0x20
    r9 = t29;

    // 0x1404f566b: shr r9, cl
    r9 = t30;

    // 0x1404f566e: xor r9, r8
    r9 = t31;

    // 0x1404f5671: imul r9, rdx
    r9 = t32;

    // 0x1404f5675: xor r9, r10
    r9 = t33;

    // 0x1404f5691: sete cl
    rcx = t34;

    // 0x1404f5694: and ecx, esi
    rcx = t35;

    // 0x1404f5696: mov r9d, ecx
    r9 = t35;

    // 0x1404f56a9: xor rdi, rdx
    rdi = t36;

    // 0x1404f56ac: imul rdi, rdx
    rdi = t37;

    // 0x1404f56b0: mov rcx, rdi
    rcx = v5300;

    // 0x1404f56b3: shr rcx, 0x3c
    rcx = t38;

    // 0x1404f56b7: mov r8, rdi
    r8 = v5300;

    // 0x1404f56ba: shr r8, 0x20
    r8 = t39;

    // 0x1404f56be: shr r8, cl
    r8 = t40;

    // 0x1404f56c1: xor r8, rdi
    r8 = t41;

    // 0x1404f56c4: imul r8, rdx
    r8 = t42;

    // 0x1404f56c8: xor r8, r10
    r8 = t43;

    // 0x1404f56da: sete dl
    rdx = t44;

    // 0x1404f56e6: add rbx, r13
    rbx = t45;

    // 0x1404f56e9: mov ecx, r9d
    rcx = t35;

    // 0x1404f56ec: and ecx, edx
    rcx = t46;

    // 0x1404f56ee: imul rax, rcx
    rax = t47;

    // 0x1404f56f2: sub rbx, r14
    rbx = t48;

    // 0x1404f56f5: add rbx, rax
    rbx = t49;

    // 0x1404f56f8: sub rbx, r11
    rbx = v5411;

    // 0x1404f56fe: add r15, r11
    r15 = v5427;

    // 0x1404f5704: mov rax, qword ptr [rbp - 0x58]
    rax = v4899;

    // 0x1404f5708: sub rbx, rax
    rbx = t50;

    // 0x1404f570e: mov r10, qword ptr [rbp - 8]
    r10 = v4931;

    // 0x1404f5716: add r15, rbx
    r15 = v5461;

    // 0x1404f572a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x1404f5731: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x1404f573f: mov rax, rdx
    rax = v5509;

    // 0x1404f5742: mov r14, rdx
    r14 = v5509;

    // 0x1404f575a: lea rsi, [r9 + rax]
    rsi = v5498;

    // 0x1404f575e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2817;

    // 0x1404f5768: imul r11, qword ptr [rbp - 0x10]
    r11 = v5555;

    // 0x1404f57aa: imul r8, rcx
    r8 = t51;

    // 0x1404f57b4: add rdi, r8
    rdi = t52;

    // 0x1404f57b7: mov r15, qword ptr [rbp - 0x28]
    r15 = v2854;

    // 0x1404f57bb: imul rdx, r15
    rdx = v5594;

    // 0x1404f57bf: sub rdi, rdx
    rdi = t53;

    // 0x1404f57cc: add rcx, rdi
    rcx = t54;

    // 0x1404f57d2: add r9, rax
    r9 = v5681;

    // 0x1404f57df: add r9, rcx
    r9 = v5705;

    // 0x1404f57e9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3300;

    // 0x1404f57f0: mov rcx, rdi
    rcx = v5736;

    // 0x1404f5801: mov rax, rcx
    rax = v5740;

    // 0x1404f5807: mov rsi, rax
    rsi = v5751;

    // 0x1404f582d: mov r11, rax
    r11 = v5786;

    // 0x1404f583d: add r11, rsi
    r11 = v5756;

    // 0x1404f586b: mov rcx, r11
    rcx = v5802;

    // 0x1404f5872: mov rdi, r11
    rdi = v5802;

    // 0x1404f58b5: mov rax, r11
    rax = v5802;

    // 0x1404f592a: mov rax, qword ptr [rbp - 0xe8]
    rax = v3734;

    // 0x1404f594e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x1404f5958: imul rdx, r15
    rdx = v6231;

    // 0x1404f597c: mov r8, rax
    r8 = v6290;

    // 0x1404f5989: mov r13, qword ptr [rbp - 0x60]
    r13 = v4334;

    // 0x1404f598d: mov rdx, r13
    rdx = v6302;

    // 0x1404f5997: mov rcx, rdx
    rcx = v6313;

    // 0x1404f599e: mov rdi, rdx
    rdi = v6313;

    // 0x1404f59ad: add r8, rsi
    r8 = v6298;

    // 0x1404f59c8: mov rsi, r13
    rsi = v6302;

    // 0x1404f59d2: mov rcx, rsi
    rcx = v6387;

    // 0x1404f59d9: mov rdx, rsi
    rdx = v6387;

    // 0x1404f59e7: mov r8, rdi
    r8 = v6416;

    // 0x1404f5a02: mov rdi, r13
    rdi = v6302;

    // 0x1404f5a0c: mov rcx, rdi
    rcx = v6458;

    // 0x1404f5a13: mov rax, rdi
    rax = v6458;

    // 0x1404f5a34: mov r9, rcx
    r9 = v6507;

    // 0x1404f5a48: mov rsi, r13
    rsi = v6302;

    // 0x1404f5a52: mov rcx, rsi
    rcx = v6538;

    // 0x1404f5a59: mov rdi, rsi
    rdi = v6538;

    // 0x1404f5a96: mov r10, qword ptr [rbp - 0x10]
    r10 = v2884;

    // 0x1404f5aab: sub rdx, rsi
    rdx = v6641;

    // 0x1404f5aae: imul rdx, rcx
    rdx = v6643;

    // 0x1404f5ab2: mov rcx, r9
    rcx = v6514;

    // 0x1404f5ac5: mov r8, r13
    r8 = v6302;

    // 0x1404f5acf: mov rcx, r8
    rcx = v6677;

    // 0x1404f5ad6: mov r9, r8
    r9 = v6677;

    // 0x1404f5aea: mov r11, r10
    r11 = v6717;

    // 0x1404f5b09: mov r9, rcx
    r9 = v6760;

    // 0x1404f5b16: mov r8, r13
    r8 = v6302;

    // 0x1404f5b20: mov rcx, r8
    rcx = v6775;

    // 0x1404f5b27: mov r10, r8
    r10 = v6775;

    // 0x1404f5b4d: add rdx, rsi
    rdx = v6651;

    // 0x1404f5b50: mov rcx, r10
    rcx = v6835;

    // 0x1404f5b67: add r15, rdx
    r15 = v6853;

    // 0x1404f5b74: mov r14, qword ptr [rbp - 0x80]
    r14 = v3721;

    // 0x1404f5b78: mov rdi, r14
    rdi = v6895;

    // 0x1404f5b7b: xor rdi, rsi
    rdi = t55;

    // 0x1404f5b7e: imul rdi, rsi
    rdi = t56;

    // 0x1404f5b82: mov rcx, rdi
    rcx = v6906;

    // 0x1404f5b85: shr rcx, 0x3c
    rcx = t57;

    // 0x1404f5b89: mov rdx, rdi
    rdx = v6906;

    // 0x1404f5b8c: shr rdx, 0x20
    rdx = t58;

    // 0x1404f5b90: shr rdx, cl
    rdx = t59;

    // 0x1404f5b9d: mov r9, r14
    r9 = v6895;

    // 0x1404f5ba0: xor r9, r8
    r9 = t60;

    // 0x1404f5ba3: imul r9, r8
    r9 = t61;

    // 0x1404f5ba7: mov rcx, r9
    rcx = v6946;

    // 0x1404f5baa: shr rcx, 0x3c
    rcx = t62;

    // 0x1404f5bae: mov r10, r9
    r10 = v6946;

    // 0x1404f5bb1: shr r10, 0x20
    r10 = t63;

    // 0x1404f5bb5: shr r10, cl
    r10 = t64;

    // 0x1404f5bb8: xor rdx, rdi
    rdx = t65;

    // 0x1404f5bbb: imul rdx, rsi
    rdx = t66;

    // 0x1404f5bbf: xor r10, r9
    r10 = t67;

    // 0x1404f5bc2: imul r10, r8
    r10 = t68;

    // 0x1404f5bc6: xor r10, rdx
    r10 = t69;

    // 0x1404f5bd3: xor rsi, r10
    rsi = t70;

    // 0x1404f5be0: mov r8, r14
    r8 = v6895;

    // 0x1404f5be3: xor r8, rdi
    r8 = t71;

    // 0x1404f5be6: imul r8, rdi
    r8 = t72;

    // 0x1404f5bea: mov rcx, r8
    rcx = v7024;

    // 0x1404f5bed: shr rcx, 0x3c
    rcx = t73;

    // 0x1404f5bf1: mov r9, r8
    r9 = v7024;

    // 0x1404f5bf4: shr r9, 0x20
    r9 = t74;

    // 0x1404f5bf8: shr r9, cl
    r9 = t75;

    // 0x1404f5bfb: xor r9, r8
    r9 = t76;

    // 0x1404f5bfe: imul r9, rdi
    r9 = t77;

    // 0x1404f5c02: xor r9, rdx
    r9 = t78;

    // 0x1404f5c0f: xor rdi, r9
    rdi = t79;

    // 0x1404f5c1c: mov r9, r14
    r9 = v6895;

    // 0x1404f5c1f: mov rax, r14
    rax = v6895;

    // 0x1404f5c22: xor r9, r8
    r9 = t80;

    // 0x1404f5c25: imul r9, r8
    r9 = t81;

    // 0x1404f5c29: mov rcx, r9
    rcx = v7093;

    // 0x1404f5c2c: shr rcx, 0x3c
    rcx = t82;

    // 0x1404f5c30: mov r10, r9
    r10 = v7093;

    // 0x1404f5c33: shr r10, 0x20
    r10 = t83;

    // 0x1404f5c37: shr r10, cl
    r10 = t84;

    // 0x1404f5c3a: or rdi, rsi
    rdi = t85;

    // 0x1404f5c3d: xor r10, r9
    r10 = t86;

    // 0x1404f5c40: imul r10, r8
    r10 = t87;

    // 0x1404f5c44: xor r10, rdx
    r10 = t88;

    // 0x1404f5c51: xor rcx, r10
    rcx = t89;

    // 0x1404f5c57: mov r8, qword ptr [rbp - 0x28]
    r8 = v2854;

    // 0x1404f5c72: imul r14, rsi
    r14 = v7169;

    // 0x1404f5c76: or rcx, rdi
    rcx = t90;

    // 0x1404f5c7e: sete cl
    rcx = t91;

    // 0x1404f5c81: and ecx, r8d
    rcx = t92;

    // 0x1404f5c84: mov rsi, rcx
    rsi = v7206;

    // 0x1404f5c95: mov r8, rax
    r8 = v7084;

    // 0x1404f5c98: xor r8, rdi
    r8 = t93;

    // 0x1404f5c9b: imul r8, rdi
    r8 = t94;

    // 0x1404f5c9f: mov rcx, r8
    rcx = v7237;

    // 0x1404f5ca2: shr rcx, 0x3c
    rcx = t95;

    // 0x1404f5ca6: mov r9, r8
    r9 = v7237;

    // 0x1404f5ca9: shr r9, 0x20
    r9 = t96;

    // 0x1404f5cad: shr r9, cl
    r9 = t97;

    // 0x1404f5cb0: xor r9, r8
    r9 = t98;

    // 0x1404f5cb3: imul r9, rdi
    r9 = t99;

    // 0x1404f5cb7: xor r9, rdx
    r9 = t100;

    // 0x1404f5cc1: mov r8, r9
    r8 = v7277;

    // 0x1404f5cc4: sub r8, r15
    r8 = t101;

    // 0x1404f5cc7: sub r8, r14
    r8 = t102;

    // 0x1404f5cd4: imul rax, qword ptr [rbp - 0x110]
    rax = t103;

    // 0x1404f5ce6: mov r10, rax
    r10 = v7315;

    // 0x1404f5ce9: xor r10, r9
    r10 = t104;

    // 0x1404f5cec: imul r10, r9
    r10 = t105;

    // 0x1404f5cf0: mov rcx, r10
    rcx = v7330;

    // 0x1404f5cf3: shr rcx, 0x3c
    rcx = t106;

    // 0x1404f5cf7: mov rdx, r10
    rdx = v7330;

    // 0x1404f5cfa: shr rdx, 0x20
    rdx = t107;

    // 0x1404f5cfe: shr rdx, cl
    rdx = t108;

    // 0x1404f5d0b: add rbx, r8
    rbx = t109;

    // 0x1404f5d0e: xor rdx, r10
    rdx = t110;

    // 0x1404f5d11: imul rdx, r9
    rdx = t111;

    // 0x1404f5d1f: mov r10, rax
    r10 = v7315;

    // 0x1404f5d22: xor r10, r9
    r10 = t112;

    // 0x1404f5d25: imul r10, r9
    r10 = t113;

    // 0x1404f5d29: mov rcx, r10
    rcx = v7391;

    // 0x1404f5d2c: shr rcx, 0x3c
    rcx = t114;

    // 0x1404f5d30: mov r8, r10
    r8 = v7391;

    // 0x1404f5d33: shr r8, 0x20
    r8 = t115;

    // 0x1404f5d37: shr r8, cl
    r8 = t116;

    // 0x1404f5d3a: xor r8, r10
    r8 = t117;

    // 0x1404f5d3d: imul r8, r9
    r8 = t118;

    // 0x1404f5d41: xor r8, rdx
    r8 = t119;

    // 0x1404f5d4e: mov r10, rax
    r10 = v7315;

    // 0x1404f5d55: xor r10, r9
    r10 = t120;

    // 0x1404f5d58: imul r10, r9
    r10 = t121;

    // 0x1404f5d5c: mov rcx, r10
    rcx = v7460;

    // 0x1404f5d5f: shr rcx, 0x3c
    rcx = t122;

    // 0x1404f5d63: mov r11, r10
    r11 = v7460;

    // 0x1404f5d66: shr r11, 0x20
    r11 = t123;

    // 0x1404f5d6a: shr r11, cl
    r11 = t124;

    // 0x1404f5d77: xor rcx, r8
    rcx = t125;

    // 0x1404f5d7a: xor r11, r10
    r11 = t126;

    // 0x1404f5d7d: imul r11, r9
    r11 = t127;

    // 0x1404f5d81: xor r11, rdx
    r11 = t128;

    // 0x1404f5d8e: xor r8, r11
    r8 = t129;

    // 0x1404f5d91: or r8, rcx
    r8 = t130;

    // 0x1404f5d9e: mov r10, rax
    r10 = v7315;

    // 0x1404f5da1: xor r10, r9
    r10 = t131;

    // 0x1404f5da4: imul r10, r9
    r10 = t132;

    // 0x1404f5da8: mov rcx, r10
    rcx = v7543;

    // 0x1404f5dab: shr rcx, 0x3c
    rcx = t133;

    // 0x1404f5daf: mov r11, r10
    r11 = v7543;

    // 0x1404f5db2: shr r11, 0x20
    r11 = t134;

    // 0x1404f5db6: shr r11, cl
    r11 = t135;

    // 0x1404f5db9: xor r11, r10
    r11 = t136;

    // 0x1404f5dbc: imul r11, r9
    r11 = t137;

    // 0x1404f5dc0: xor r11, rdx
    r11 = t138;

    // 0x1404f5dcd: xor rcx, r11
    rcx = t139;

    // 0x1404f5dd0: imul rbx, rsi
    rbx = t140;

    // 0x1404f5dd4: mov r11, qword ptr [rbp - 8]
    r11 = v4931;

    // 0x1404f5ddb: mov r9, r12
    r9 = v6241;

    // 0x1404f5de1: lea rsi, [r14 + rbx]
    rsi = t141;

    // 0x1404f5de5: add rsi, r15
    rsi = t142;

    // 0x1404f5df2: sub r10, rsi
    r10 = t143;

    // 0x1404f5e00: or rcx, r8
    rcx = t144;

    // 0x1404f5e0d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4764;

    // 0x1404f5e11: mov r12, qword ptr [rcx + rdx]
    r12 = v3842;

    // 0x1404f5e1a: setne cl
    rcx = t145;

    // 0x1404f5e1d: mov edx, dword ptr [rbp - 0x98]
    rdx = t35;

    // 0x1404f5e26: and ecx, dword ptr [rbp - 0xa0]
    rcx = t146;

    // 0x1404f5e2c: mov r11, rcx
    r11 = v7680;

    // 0x1404f5e39: mov rax, qword ptr [rbp - 0x78]
    rax = v5036;

    // 0x1404f5e3d: xor rax, rdi
    rax = t147;

    // 0x1404f5e40: imul rax, rdi
    rax = t148;

    // 0x1404f5e44: mov rcx, rax
    rcx = v7700;

    // 0x1404f5e47: shr rcx, 0x3c
    rcx = t149;

    // 0x1404f5e4b: mov r8, rax
    r8 = v7700;

    // 0x1404f5e4e: shr r8, 0x20
    r8 = t150;

    // 0x1404f5e52: shr r8, cl
    r8 = t151;

    // 0x1404f5e5c: xor r8, rax
    r8 = t152;

    // 0x1404f5e5f: imul r8, rdi
    r8 = t153;

    // 0x1404f5e63: xor r8, qword ptr [rbp - 0xb0]
    r8 = t154;

    // 0x1404f5e71: sub r8, r15
    r8 = t155;

    // 0x1404f5e74: sub r8, r14
    r8 = t156;

    // 0x1404f5e77: sub r8, rbx
    r8 = t157;

    // 0x1404f5e7a: sub r8, r10
    r8 = v7792;

    // 0x1404f5e87: add rax, r8
    rax = t158;

    // 0x1404f5e8a: add rsi, qword ptr [rbp - 0x120]
    rsi = t159;

    // 0x1404f5e91: add rsi, r10
    rsi = v7818;

    // 0x1404f5e98: add rsi, rax
    rsi = v7826;

    // 0x1404f5eab: mov rax, r12
    rax = v7664;

    // 0x1404f5ebb: mov r8, r13
    r8 = v6302;

    // 0x1404f5ebe: mov rdi, r13
    rdi = v6302;

    // 0x1404f5ec8: mov rcx, rdi
    rcx = v7896;

    // 0x1404f5ecf: mov rsi, rdi
    rsi = v7896;

    // 0x1404f5eed: mov rcx, r8
    rcx = v7941;

    // 0x1404f5ef4: mov r9, r8
    r9 = v7941;

    // 0x1404f5f3d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5475;

    // 0x1404f5f44: mov r14, qword ptr [rdx + rsi]
    r14 = v3842;

    // 0x1404f5f54: mov r11, r9
    r11 = v8021;

    // 0x1404f5f66: mov r8, r11
    r8 = v8065;

    // 0x1404f5f69: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3302;

    // 0x1404f5f71: mov rsi, r9
    rsi = v8079;

    // 0x1404f5f7c: mov rdx, r11
    rdx = v8065;

    // 0x1404f5f7f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3380;

    // 0x1404f5f96: add r11, r9
    r11 = v8112;

    // 0x1404f5f99: mov rdi, rdx
    rdi = v8108;

    // 0x1404f5fa0: add rdx, r11
    rdx = v8120;

    // 0x1404f5fa3: add rdx, rcx
    rdx = v8100;

    // 0x1404f5fa6: mov rcx, rsi
    rcx = v8096;

    // 0x1404f5fad: add rsi, rdx
    rsi = v8145;

    // 0x1404f5fb4: add rcx, r8
    rcx = v8090;

    // 0x1404f5fb7: mov rdx, rdi
    rdx = v8128;

    // 0x1404f5fbe: add rdx, rcx
    rdx = v8177;

    // 0x1404f5ff8: or rdx, rdi
    rdx = v8222;

    // 0x1404f600c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4620;

    // 0x1404f6014: add rcx, rax
    rcx = v7876;

    // 0x1404f6017: mov r15, qword ptr [rbp - 0x10]
    r15 = v6806;

    // 0x1404f601b: mov rax, r15
    rax = v8326;

    // 0x1404f601e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6623;

    // 0x1404f6022: or rax, r10
    rax = v8330;

    // 0x1404f6033: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3669;

    // 0x1404f603a: imul r13, rdi
    r13 = t160;

    // 0x1404f603e: sub r13, rcx
    r13 = t161;

    // 0x1404f6041: imul r13, rax
    r13 = v8358;

    // 0x1404f6045: mov rax, qword ptr [rbp - 0x108]
    rax = v3760;

    // 0x1404f604c: sub rax, rcx
    rax = t162;

    // 0x1404f604f: sub rax, r13
    rax = t163;

    // 0x1404f6052: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7315;

    // 0x1404f6056: sub rdx, rcx
    rdx = t164;

    // 0x1404f6059: sub rdx, r13
    rdx = t165;

    // 0x1404f605c: sub rdi, rcx
    rdi = t166;

    // 0x1404f605f: sub rdi, r13
    rdi = t167;

    // 0x1404f6062: add r13, rcx
    r13 = t168;

    // 0x1404f6065: mov r8, qword ptr [rbp - 0x28]
    r8 = v7206;

    // 0x1404f6069: mov rcx, r8
    rcx = v8430;

    // 0x1404f606c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7177;

    // 0x1404f6070: or rcx, rbx
    rcx = t169;

    // 0x1404f6077: imul rax, rcx
    rax = t170;

    // 0x1404f607b: sub rdx, rax
    rdx = t171;

    // 0x1404f607e: mov rcx, rdi
    rcx = v8414;

    // 0x1404f6081: sub rcx, rax
    rcx = t172;

    // 0x1404f6084: add r13, rax
    r13 = t173;

    // 0x1404f6087: mov r9, qword ptr [rbp - 0x58]
    r9 = v7636;

    // 0x1404f608f: sub rcx, rdx
    rcx = v8468;

    // 0x1404f6092: add r13, rdx
    r13 = v8476;

    // 0x1404f6095: mov r11, qword ptr [rbp - 0x30]
    r11 = v7729;

    // 0x1404f609d: add r13, rcx
    r13 = v8498;

    // 0x1404f60a0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3799;

    // 0x1404f60a7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3682;

    // 0x1404f60ae: sub rdi, rdx
    rdi = t174;

    // 0x1404f60b1: mov rax, r10
    rax = v8330;

    // 0x1404f60b7: mov r10, rbx
    r10 = v8434;

    // 0x1404f60ba: or rax, r8
    rax = t175;

    // 0x1404f60c1: mov rcx, rax
    rcx = v8543;

    // 0x1404f60c4: or rcx, rsi
    rcx = v8561;

    // 0x1404f60c7: or rcx, r15
    rcx = v8563;

    // 0x1404f60d1: mov rax, rcx
    rax = v8570;

    // 0x1404f60d4: imul rax, rdi
    rax = t176;

    // 0x1404f60d8: sub r14, rdx
    r14 = t177;

    // 0x1404f60db: sub r14, rax
    r14 = t178;

    // 0x1404f60de: sub rdi, rax
    rdi = t179;

    // 0x1404f60e1: add rax, rdx
    rax = t180;

    // 0x1404f60e8: add rax, r14
    rax = v8618;

    // 0x1404f60eb: sub rdi, r14
    rdi = v8610;

    // 0x1404f60ee: mov r14, r11
    r14 = v8506;

    // 0x1404f60f5: add rdi, rax
    rdi = v8630;

    // 0x1404f60ff: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6742;

    // 0x1404f610d: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x1404f6113: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3695;

    // 0x1404f6117: mov rcx, rsi
    rcx = v8684;

    // 0x1404f611a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4125;

    // 0x1404f613d: mov rax, rdx
    rax = v8730;

    // 0x1404f6147: or rax, r10
    rax = v8541;

    // 0x1404f614a: imul rax, rcx
    rax = v8690;

    // 0x1404f6170: imul rdi, r8
    rdi = t181;

    // 0x1404f6177: sub rcx, rdi
    rcx = t182;

    // 0x1404f617a: add rdi, rax
    rdi = t183;

    // 0x1404f617d: or r14, r9
    r14 = v8484;

    // 0x1404f6184: add rdi, rcx
    rdi = v8804;

    // 0x1404f618e: mov rax, r14
    rax = v8812;

    // 0x1404f6191: mov r15, r14
    r15 = v8812;

    // 0x1404f619b: or rax, qword ptr [rbp - 8]
    rax = v8436;

    // 0x1404f619f: or rax, rdx
    rax = v8857;

    // 0x1404f61a2: mov rdx, rax
    rdx = v8864;

    // 0x1404f61a5: mov rax, qword ptr [rbp - 0x80]
    rax = v3721;

    // 0x1404f61a9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4110;

    // 0x1404f61b0: sub rax, rcx
    rax = t184;

    // 0x1404f61b3: imul rax, rdx
    rax = t185;

    // 0x1404f61b7: mov rsi, rdx
    rsi = v8871;

    // 0x1404f61c1: add rax, rcx
    rax = t186;

    // 0x1404f61cb: mov r11, qword ptr [rbp - 0x100]
    r11 = v3812;

    // 0x1404f61d2: or eax, r11d
    rax = t187;

    // 0x1404f61d5: lea ecx, [r12 + r11]
    rcx = t188;

    // 0x1404f61d9: mov edx, ecx
    rdx = t188;

    // 0x1404f61db: sub ecx, eax
    rcx = t189;

    // 0x1404f61dd: mov rax, qword ptr [rbp - 0x40]
    rax = v3708;

    // 0x1404f61e1: sub rax, r12
    rax = t190;

    // 0x1404f61e4: imul rax, rsi
    rax = t191;

    // 0x1404f61e8: add rax, r12
    rax = t192;

    // 0x1404f61ef: mov eax, r11d
    rax = t193;

    // 0x1404f61f7: and eax, ebx
    rax = t194;

    // 0x1404f61f9: and edx, ebx
    rdx = t195;

    // 0x1404f61fb: and ecx, ebx
    rcx = t196;

    // 0x1404f61fd: mov rsi, r11
    rsi = v8923;

    // 0x1404f6200: shr rsi, 0x1e
    rsi = t197;

    // 0x1404f6204: mov r14d, esi
    r14 = t198;

    // 0x1404f6207: and r14d, ebx
    r14 = t199;

    // 0x1404f620a: mov r8, r12
    r8 = v7664;

    // 0x1404f6211: lea edi, [r8 + rsi]
    rdi = t200;

    // 0x1404f6215: or esi, r8d
    rsi = t201;

    // 0x1404f621c: seta bl
    rbx = t202;

    // 0x1404f6223: seta al
    rax = t203;

    // 0x1404f6226: add edi, ebx
    rdi = t204;

    // 0x1404f6228: mov r9d, edi
    r9 = t204;

    // 0x1404f622b: sub edi, esi
    rdi = t205;

    // 0x1404f622d: sub edi, eax
    rdi = t206;

    // 0x1404f622f: mov r10d, edi
    r10 = t206;

    // 0x1404f6232: shl rdi, 0x1e
    rdi = t207;

    // 0x1404f6236: or rcx, rdi
    rcx = t208;

    // 0x1404f623e: and r9d, edx
    r9 = t209;

    // 0x1404f6241: and r10d, edx
    r10 = t210;

    // 0x1404f6248: shr r11, 0x3c
    r11 = t211;

    // 0x1404f624f: or dil, r11b
    rdi = t212;

    // 0x1404f6255: seta r14b
    r14 = t213;

    // 0x1404f6259: add r8d, ebx
    r8 = t214;

    // 0x1404f6263: sete r8b
    r8 = t215;

    // 0x1404f6267: and bl, r8b
    rbx = t216;

    // 0x1404f626a: or bl, r14b
    rbx = t217;

    // 0x1404f6270: seta r8b
    r8 = t218;

    // 0x1404f6274: add esi, eax
    rsi = t219;

    // 0x1404f6276: neg esi
    rsi = t220;

    // 0x1404f627e: sete sil
    rsi = t221;

    // 0x1404f6282: add r12b, r11b
    r12 = t222;

    // 0x1404f6285: add r12b, bl
    r12 = t223;

    // 0x1404f6288: and al, sil
    rax = t224;

    // 0x1404f628b: or al, r8b
    rax = t225;

    // 0x1404f628e: add al, dil
    rax = t226;

    // 0x1404f6291: sub r12b, al
    r12 = t227;

    // 0x1404f6294: movzx eax, r12b
    rax = t228;

    // 0x1404f6298: shl rax, 0x3c
    rax = t229;

    // 0x1404f62a6: and rcx, rdx
    rcx = t230;

    // 0x1404f62a9: or rcx, rax
    rcx = t231;

    // 0x1404f62ac: mov rax, qword ptr [rbp - 0x180]
    rax = v3747;

    // 0x1404f62b3: sub rax, rcx
    rax = t232;

    // 0x1404f62b6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8543;

    // 0x1404f62ba: or rdx, r15
    rdx = v9331;

    // 0x1404f62bd: or rdx, qword ptr [rbp - 0x20]
    rdx = v9333;

    // 0x1404f62c1: or rdx, qword ptr [rbp - 0x10]
    rdx = v9340;

    // 0x1404f62c5: imul rdx, rax
    rdx = t233;

    // 0x1404f62c9: add rdx, rcx
    rdx = t234;

    // 0x1404f62ee: mov rax, qword ptr [rbp - 0x130]
    rax = v8194;

    // 0x1404f62fc: mov rdx, rax
    rdx = v9407;

    // 0x1404f6310: mov rdx, rcx
    rdx = v9388;

    // 0x1404f6334: mov r8, qword ptr [rbp - 0x158]
    r8 = v5717;

    // 0x1404f633b: mov r9, qword ptr [rbp - 0x140]
    r9 = v6346;

    // 0x1404f6350: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8222;

    // 0x1404f6357: mov r10, r8
    r10 = v9531;

    // 0x1404f635e: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8265;

    // 0x1404f637b: mov rax, rcx
    rax = v9388;

    // 0x1404f638d: mov r15, r8
    r15 = v9599;

    // 0x1404f639d: mov r11, rcx
    r11 = v9388;

    // 0x1404f63e6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7838;

    // 0x1404f63ed: lea r8, [rdx + r8 + 0x533fc]
    r8 = t235;

    // 0x1404f63f9: mov r12, qword ptr [rbp - 0x190]
    r12 = v3543;

    // 0x1404f6409: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8652;

    // 0x1404f6415: mov r8, qword ptr [rbp - 0x90]
    r8 = v8823;

    // 0x1404f6421: mov r8, qword ptr [rbp - 0x40]
    r8 = v8961;

    // 0x1404f642a: mov r8, qword ptr [rbp - 0x80]
    r8 = v8902;

    // 0x1404f6436: mov r8, qword ptr [rbp - 0x18]
    r8 = v9358;

    // 0x1404f6442: seta r8b
    r8 = t236;

    // 0x1404f6487: mov rax, qword ptr [rbp - 0x188]
    rax = v4180;

    // 0x1404f6496: add rcx, rax
    rcx = v9947;

    // 0x1404f64a3: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3300;

    // 0x1404f64bf: mov r13, qword ptr [rbp - 0x68]
    r13 = v8332;

    // 0x1404f64c3: imul rax, r13
    rax = v9983;

    // 0x1404f64d1: mov r8, qword ptr [rbp - 0x150]
    r8 = v6193;

    // 0x1404f64f1: imul r8, qword ptr [rbp - 0x48]
    r8 = v10013;

    // 0x1404f64fc: add rax, r8
    rax = v10061;

    // 0x1404f64ff: imul rdi, qword ptr [rbp - 0x28]
    rdi = t237;

    // 0x1404f6504: sub rsi, rdi
    rsi = t238;

    // 0x1404f6507: add rax, rdi
    rax = t239;

    // 0x1404f650a: mov r8, qword ptr [rbp - 0x88]
    r8 = v8812;

    // 0x1404f6515: add rax, rsi
    rax = v10101;

    // 0x1404f6520: mov rax, qword ptr [rbp - 0x108]
    rax = v3760;

    // 0x1404f6527: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4334;

    // 0x1404f652b: sub rax, rsi
    rax = t240;

    // 0x1404f652e: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8871;

    // 0x1404f6535: imul rax, r14
    rax = t241;

    // 0x1404f6539: add rax, rsi
    rax = t242;

    // 0x1404f6544: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3773;

    // 0x1404f654b: sub rcx, rsi
    rcx = t243;

    // 0x1404f654e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8570;

    // 0x1404f6555: imul rcx, rbx
    rcx = t244;

    // 0x1404f6559: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7315;

    // 0x1404f655d: sub rdi, rsi
    rdi = t245;

    // 0x1404f6560: sub rdi, rcx
    rdi = t246;

    // 0x1404f6567: add rdi, rcx
    rdi = v10183;

    // 0x1404f656a: add rdi, rsi
    rdi = t247;

    // 0x1404f6575: mov r11, qword ptr [rbp - 8]
    r11 = v8436;

    // 0x1404f6579: or r11, qword ptr [rbp - 0xd8]
    r11 = v10236;

    // 0x1404f6580: mov r8, qword ptr [rbp - 0x118]
    r8 = v3786;

    // 0x1404f6587: mov r9, qword ptr [rbp - 0x198]
    r9 = v4078;

    // 0x1404f658e: sub r8, r9
    r8 = t248;

    // 0x1404f659b: mov r10, qword ptr [rbp - 0x78]
    r10 = v5036;

    // 0x1404f659f: mov rdi, r10
    rdi = v10259;

    // 0x1404f65a2: xor rdi, rsi
    rdi = t249;

    // 0x1404f65a5: imul rdi, rsi
    rdi = t250;

    // 0x1404f65a9: mov rcx, rdi
    rcx = v10270;

    // 0x1404f65ac: shr rcx, 0x3c
    rcx = t251;

    // 0x1404f65b0: mov rax, rdi
    rax = v10270;

    // 0x1404f65b3: shr rax, 0x20
    rax = t252;

    // 0x1404f65b7: shr rax, cl
    rax = t253;

    // 0x1404f65ba: mov rcx, r11
    rcx = v10238;

    // 0x1404f65bd: imul rcx, r8
    rcx = t254;

    // 0x1404f65c1: add rcx, r9
    rcx = t255;

    // 0x1404f65c4: mov r9, rcx
    r9 = v10305;

    // 0x1404f65c7: xor rax, rdi
    rax = t256;

    // 0x1404f65ca: imul rax, rsi
    rax = t257;

    // 0x1404f65d8: mov r8, r10
    r8 = v10259;

    // 0x1404f65db: xor r8, rsi
    r8 = t258;

    // 0x1404f65de: imul r8, rsi
    r8 = t259;

    // 0x1404f65e2: mov rcx, r8
    rcx = v10337;

    // 0x1404f65e5: shr rcx, 0x3c
    rcx = t260;

    // 0x1404f65e9: mov rdi, r8
    rdi = v10337;

    // 0x1404f65ec: shr rdi, 0x20
    rdi = t261;

    // 0x1404f65f0: shr rdi, cl
    rdi = t262;

    // 0x1404f65f3: xor rdi, r8
    rdi = t263;

    // 0x1404f65f6: imul rdi, rsi
    rdi = t264;

    // 0x1404f65fa: xor rdi, rax
    rdi = t265;

    // 0x1404f6607: xor rax, rdi
    rax = t266;

    // 0x1404f6614: imul rcx, rax
    rcx = t267;

    // 0x1404f6618: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5019;

    // 0x1404f661f: sub rsi, r9
    rsi = t268;

    // 0x1404f6622: mov r15, qword ptr [rbp - 0x58]
    r15 = v7636;

    // 0x1404f662a: sub rcx, r9
    rcx = t269;

    // 0x1404f662d: sub rcx, rsi
    rcx = v10415;

    // 0x1404f663a: add rax, rcx
    rax = t270;

    // 0x1404f663d: add rsi, r9
    rsi = v10313;

    // 0x1404f6640: mov r11, qword ptr [rbp - 0x30]
    r11 = v7729;

    // 0x1404f6648: add rsi, rax
    rsi = v10441;

    // 0x1404f6653: mov rax, qword ptr [rbp - 0xf8]
    rax = v3799;

    // 0x1404f665a: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4061;

    // 0x1404f6661: sub rax, rcx
    rax = t271;

    // 0x1404f6664: imul rax, r14
    rax = t272;

    // 0x1404f6668: add rax, rcx
    rax = t273;

    // 0x1404f6673: mov rax, qword ptr [rbp - 0x100]
    rax = v3812;

    // 0x1404f667a: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4095;

    // 0x1404f6681: sub rax, rcx
    rax = t274;

    // 0x1404f6684: imul rax, r14
    rax = t275;

    // 0x1404f6688: add rax, rcx
    rax = t276;

    // 0x1404f6693: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3825;

    // 0x1404f669a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8041;

    // 0x1404f66a1: sub rsi, r9
    rsi = t277;

    // 0x1404f66a4: mov rdi, rbx
    rdi = v10181;

    // 0x1404f66a7: imul rdi, rsi
    rdi = t278;

    // 0x1404f66b5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x1404f66bc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3734;

    // 0x1404f66c9: sub rax, rdi
    rax = t279;

    // 0x1404f66d6: add rcx, rax
    rcx = t280;

    // 0x1404f66d9: sub rsi, rdi
    rsi = t281;

    // 0x1404f66dc: lea rax, [rdi + r9]
    rax = t282;

    // 0x1404f66e4: add rax, rcx
    rax = v10617;

    // 0x1404f66e7: sub rsi, rcx
    rsi = v10609;

    // 0x1404f66ee: mov r14, r11
    r14 = v10449;

    // 0x1404f66f1: add rsi, rax
    rsi = v10623;

    // 0x1404f66fc: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3656;

    // 0x1404f6703: mov rax, r9
    rax = v10546;

    // 0x1404f6709: mov r9, qword ptr [rbp - 0x168]
    r9 = v6416;

    // 0x1404f6713: mov rcx, rax
    rcx = v10678;

    // 0x1404f6723: imul rax, r13
    rax = v10690;

    // 0x1404f672b: mov r10, qword ptr [rbp - 0x148]
    r10 = v7277;

    // 0x1404f6732: sub r10, rcx
    r10 = t283;

    // 0x1404f673f: add rsi, r10
    rsi = t284;

    // 0x1404f6742: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7758;

    // 0x1404f6749: sub r10, rcx
    r10 = t285;

    // 0x1404f674c: mov r11, qword ptr [rbp - 0x28]
    r11 = v7206;

    // 0x1404f6750: imul rsi, r11
    rsi = t286;

    // 0x1404f6754: sub r10, rsi
    r10 = t287;

    // 0x1404f6761: add rcx, r10
    rcx = t288;

    // 0x1404f676a: add r9, rsi
    r9 = t289;

    // 0x1404f6777: add rax, r9
    rax = t290;

    // 0x1404f677e: add rax, rcx
    rax = v10784;

    // 0x1404f67c1: mov rsi, rdi
    rsi = v10664;

    // 0x1404f67c7: mov r10, r8
    r10 = v10573;

    // 0x1404f67d7: add rcx, rax
    rcx = v10873;

    // 0x1404f67e2: mov rax, qword ptr [rbp - 0x20]
    rax = v4620;

    // 0x1404f6802: add rax, rcx
    rax = v10912;

    // 0x1404f6805: imul rax, r13
    rax = v10914;

    // 0x1404f6819: imul rsi, qword ptr [rbp - 0x48]
    rsi = v10936;

    // 0x1404f682e: imul rdi, r11
    rdi = t291;

    // 0x1404f6832: sub rcx, rdi
    rcx = t292;

    // 0x1404f683f: add r8, rcx
    r8 = t293;

    // 0x1404f6846: sub rcx, r8
    rcx = v10970;

    // 0x1404f6853: add r9, rcx
    r9 = t294;

    // 0x1404f685a: add rdx, r10
    rdx = v10869;

    // 0x1404f6863: add rdx, rdi
    rdx = t295;

    // 0x1404f6866: add rdx, r8
    rdx = v11038;

    // 0x1404f6869: add rdx, r9
    rdx = v11046;

    // 0x1404f6876: add rax, rdx
    rax = t296;

    // 0x1404f6879: add rax, qword ptr [rbp - 0x70]
    rax = t297;

    // 0x1404f6884: pop rbp
    rbp = v2057;

    // 0x1404668a7: mov rsp, r12
    rsp = v9770;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8512;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9794;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9807;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9820;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9833;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9846;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10115;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10152;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10217;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10455;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10490;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10525;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10645;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404668b7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x14048c72b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140efd4f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140efd505: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404f4e7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404f4ed2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x14295f7dc65066f6;

    // 0x1404f4ed9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x1404f4ee9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17c94e302ff811aa;

    // 0x1404f4ef0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x1404f4efe: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17c94e302ff811a9;

    // 0x1404f4f1b: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2934;

    // 0x1404f4f39: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x1404f4f67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3024;

    // 0x1404f4f95: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3084;

    // 0x1404f4fc3: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3144;

    // 0x1404f4fd4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x96;
    *(uint8_t*)0x7fff001fede6 = 0x52;
    *(uint8_t*)0x7fff001fede5 = 0x53;
    *(uint8_t*)0x7fff001fede4 = 0xd6;
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0x93;
    *(uint8_t*)0x7fff001fede1 = 0xdb;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1404f4fdb: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2817;

    // 0x1404f4ff3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1404f503d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3302;

    // 0x1404f505b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3335;

    // 0x1404f5068: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3300;

    // 0x1404f507d: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3380;

    // 0x1404f50c9: mov dword ptr [rbp - 0x30], r15d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1404f50d5: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f50e3: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3525;

    // 0x1404f5120: cmp qword ptr [rbp - 0x40], r8
    *(bytes<0>*)<sym> = v3335;

    // 0x1404f5128: cmp rcx, r8
    *(bytes<0>*)<sym> = v3469;

    // 0x1404f512e: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v3543;

    // 0x1404f5138: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x91;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0xb6;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0x52;
    *(uint8_t*)0x7fff001fed12 = 0x1;
    *(uint8_t*)0x7fff001fed11 = 0xf7;
    *(uint64_t*)0x7fff001fed10 = v3656;

    // 0x1404f5143: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t382;
    *(uint8_t*)0x7fff001fed6e = t383;
    *(uint8_t*)0x7fff001fed6d = t384;
    *(uint8_t*)0x7fff001fed6c = t385;
    *(uint8_t*)0x7fff001fed6b = t386;
    *(uint8_t*)0x7fff001fed6a = t387;
    *(uint8_t*)0x7fff001fed69 = t388;
    *(uint64_t*)0x7fff001fed68 = v3669;

    // 0x1404f514e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v3682;

    // 0x1404f5159: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3695;

    // 0x1404f5161: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t396;
    *(uint8_t*)0x7fff001fedf6 = t397;
    *(uint8_t*)0x7fff001fedf5 = t398;
    *(uint8_t*)0x7fff001fedf4 = t399;
    *(uint8_t*)0x7fff001fedf3 = t400;
    *(uint8_t*)0x7fff001fedf2 = t401;
    *(uint8_t*)0x7fff001fedf1 = t402;
    *(uint64_t*)0x7fff001fedf0 = v3708;

    // 0x1404f516c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v3721;

    // 0x1404f5177: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3734;

    // 0x1404f5185: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t410;
    *(uint8_t*)0x7fff001fecb6 = t411;
    *(uint8_t*)0x7fff001fecb5 = t412;
    *(uint8_t*)0x7fff001fecb4 = t413;
    *(uint8_t*)0x7fff001fecb3 = t414;
    *(uint8_t*)0x7fff001fecb2 = t415;
    *(uint8_t*)0x7fff001fecb1 = t416;
    *(uint64_t*)0x7fff001fecb0 = v3747;

    // 0x1404f5193: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t417;
    *(uint8_t*)0x7fff001fed2e = t418;
    *(uint8_t*)0x7fff001fed2d = t419;
    *(uint8_t*)0x7fff001fed2c = t420;
    *(uint8_t*)0x7fff001fed2b = t421;
    *(uint8_t*)0x7fff001fed2a = t422;
    *(uint8_t*)0x7fff001fed29 = t423;
    *(uint64_t*)0x7fff001fed28 = v3760;

    // 0x1404f51a1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t424;
    *(uint8_t*)0x7fff001fed26 = t425;
    *(uint8_t*)0x7fff001fed25 = t426;
    *(uint8_t*)0x7fff001fed24 = t427;
    *(uint8_t*)0x7fff001fed23 = t428;
    *(uint8_t*)0x7fff001fed22 = t429;
    *(uint8_t*)0x7fff001fed21 = t430;
    *(uint64_t*)0x7fff001fed20 = v3773;

    // 0x1404f51af: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t431;
    *(uint8_t*)0x7fff001fed1e = t432;
    *(uint8_t*)0x7fff001fed1d = t433;
    *(uint8_t*)0x7fff001fed1c = t434;
    *(uint8_t*)0x7fff001fed1b = t435;
    *(uint8_t*)0x7fff001fed1a = t436;
    *(uint8_t*)0x7fff001fed19 = t437;
    *(uint64_t*)0x7fff001fed18 = v3786;

    // 0x1404f51bd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t438;
    *(uint8_t*)0x7fff001fed3e = t439;
    *(uint8_t*)0x7fff001fed3d = t440;
    *(uint8_t*)0x7fff001fed3c = t441;
    *(uint8_t*)0x7fff001fed3b = t442;
    *(uint8_t*)0x7fff001fed3a = t443;
    *(uint8_t*)0x7fff001fed39 = t444;
    *(uint64_t*)0x7fff001fed38 = v3799;

    // 0x1404f51cb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t445;
    *(uint8_t*)0x7fff001fed36 = t446;
    *(uint8_t*)0x7fff001fed35 = t447;
    *(uint8_t*)0x7fff001fed34 = t448;
    *(uint8_t*)0x7fff001fed33 = t449;
    *(uint8_t*)0x7fff001fed32 = t450;
    *(uint8_t*)0x7fff001fed31 = t451;
    *(uint64_t*)0x7fff001fed30 = v3812;

    // 0x1404f51d9: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t452;
    *(uint8_t*)0x7fff001fec86 = t453;
    *(uint8_t*)0x7fff001fec85 = t454;
    *(uint8_t*)0x7fff001fec84 = t455;
    *(uint8_t*)0x7fff001fec83 = t456;
    *(uint8_t*)0x7fff001fec82 = t457;
    *(uint8_t*)0x7fff001fec81 = t458;
    *(uint64_t*)0x7fff001fec80 = v3825;

    // 0x1404f51f2: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001fec7f = 0xf0;
    *(uint8_t*)0x7fff001fec7e = 0xeb;
    *(uint8_t*)0x7fff001fec7d = 0x23;
    *(uint8_t*)0x7fff001fec7c = 0x1d;
    *(uint8_t*)0x7fff001fec7b = 0x5b;
    *(uint8_t*)0x7fff001fec7a = 0x32;
    *(uint8_t*)0x7fff001fec79 = 0x66;
    *(uint64_t*)0x7fff001fec78 = v3842;

    // 0x1404f521b: cmp esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x3896af06;

    // 0x1404f5246: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f5251: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f5263: cmp esi, eax
    *(bytes<0>*)<sym> = 0x30a0d197;

    // 0x1404f5277: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xf0;
    *(uint8_t*)0x7fff001fec96 = 0xeb;
    *(uint8_t*)0x7fff001fec95 = 0x23;
    *(uint8_t*)0x7fff001fec94 = 0x1d;
    *(uint8_t*)0x7fff001fec93 = 0x5b;
    *(uint8_t*)0x7fff001fec92 = 0x32;
    *(uint8_t*)0x7fff001fec91 = 0x66;
    *(uint64_t*)0x7fff001fec90 = v4061;

    // 0x1404f5290: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xf0;
    *(uint8_t*)0x7fff001fec9e = 0xeb;
    *(uint8_t*)0x7fff001fec9d = 0x23;
    *(uint8_t*)0x7fff001fec9c = 0x1d;
    *(uint8_t*)0x7fff001fec9b = 0x5b;
    *(uint8_t*)0x7fff001fec9a = 0x32;
    *(uint8_t*)0x7fff001fec99 = 0x66;
    *(uint64_t*)0x7fff001fec98 = v4078;

    // 0x1404f52a9: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xf0;
    *(uint8_t*)0x7fff001fec8e = 0xeb;
    *(uint8_t*)0x7fff001fec8d = 0x23;
    *(uint8_t*)0x7fff001fec8c = 0x1d;
    *(uint8_t*)0x7fff001fec8b = 0x5b;
    *(uint8_t*)0x7fff001fec8a = 0x32;
    *(uint8_t*)0x7fff001fec89 = 0x66;
    *(uint64_t*)0x7fff001fec88 = v4095;

    // 0x1404f52be: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xf0;
    *(uint8_t*)0x7fff001fecc6 = 0xeb;
    *(uint8_t*)0x7fff001fecc5 = 0x23;
    *(uint8_t*)0x7fff001fecc4 = 0x1d;
    *(uint8_t*)0x7fff001fecc3 = 0x5b;
    *(uint8_t*)0x7fff001fecc2 = 0x32;
    *(uint8_t*)0x7fff001fecc1 = 0x66;
    *(uint64_t*)0x7fff001fecc0 = v4110;

    // 0x1404f52d3: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4125;

    // 0x1404f52fa: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x7c;
    *(uint8_t*)0x7fff001fecae = 0x28;
    *(uint8_t*)0x7fff001fecad = 0x34;
    *(uint8_t*)0x7fff001fecac = 0x65;
    *(uint8_t*)0x7fff001fecab = 0xf8;
    *(uint8_t*)0x7fff001fecaa = 0x96;
    *(uint8_t*)0x7fff001feca9 = 0xaf;
    *(uint64_t*)0x7fff001feca8 = v4180;

    // 0x1404f53be: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xf0;
    *(uint8_t*)0x7fff001fedd6 = 0xeb;
    *(uint8_t*)0x7fff001fedd5 = 0x23;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x5b;
    *(uint8_t*)0x7fff001fedd2 = 0x32;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v4334;

    // 0x1404f53f4: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4390;

    // 0x1404f5474: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0abd72746e6da80;

    // 0x1404f54a5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4620;

    // 0x1404f54e6: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4764;

    // 0x1404f554b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4899;

    // 0x1404f555b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdd89b868e542b5bc;

    // 0x1404f5561: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4931;

    // 0x1404f559e: cmp rcx, rax
    *(bytes<0>*)<sym> = t459;

    // 0x1404f55a1: adc r13d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1404f55bd: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t461;
    *(uint8_t*)0x7fff001fecbe = t462;
    *(uint8_t*)0x7fff001fecbd = t463;
    *(uint8_t*)0x7fff001fecbc = t464;
    *(uint8_t*)0x7fff001fecbb = t465;
    *(uint8_t*)0x7fff001fecba = t466;
    *(uint8_t*)0x7fff001fecb9 = t467;
    *(uint64_t*)0x7fff001fecb8 = v5019;

    // 0x1404f55c4: movzx edi, al
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1404f563e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x1404f5652: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v5036;

    // 0x1404f5678: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t478;
    *(uint8_t*)0x7fff001fed86 = t479;
    *(uint8_t*)0x7fff001fed85 = t480;
    *(uint8_t*)0x7fff001fed84 = t481;
    *(uint8_t*)0x7fff001fed83 = t482;
    *(uint8_t*)0x7fff001fed82 = t483;
    *(uint8_t*)0x7fff001fed81 = t484;
    *(uint64_t*)0x7fff001fed80 = v5159;

    // 0x1404f5689: cmp r9, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x1404f5694: and ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1404f5699: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t487;
    *(uint8_t*)0x7fff001fed9a = t488;
    *(uint8_t*)0x7fff001fed99 = t489;
    *(uint32_t*)0x7fff001fed98 = v5274;

    // 0x1404f56d7: cmp r8, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1404f56dd: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = t491;

    // 0x1404f56ec: and ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1404f5719: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v5475;

    // 0x1404f57e2: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x3e;
    *(uint8_t*)0x7fff001fecde = 0x12;
    *(uint8_t*)0x7fff001fecdd = 0x99;
    *(uint8_t*)0x7fff001fecdc = 0x4c;
    *(uint8_t*)0x7fff001fecdb = 0x89;
    *(uint8_t*)0x7fff001fecda = 0x99;
    *(uint8_t*)0x7fff001fecd9 = 0xd1;
    *(uint64_t*)0x7fff001fecd8 = v5717;

    // 0x1404f5882: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f588b: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f58cf: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f58d8: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f58ed: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f58fa: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f5923: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xb4;
    *(uint8_t*)0x7fff001fece6 = 0x73;
    *(uint8_t*)0x7fff001fece5 = 0xee;
    *(uint8_t*)0x7fff001fece4 = 0x7a;
    *(uint8_t*)0x7fff001fece3 = 0xc7;
    *(uint8_t*)0x7fff001fece2 = 0xc8;
    *(uint8_t*)0x7fff001fece1 = 0xba;
    *(uint64_t*)0x7fff001fece0 = v6193;

    // 0x1404f59b0: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xb4;
    *(uint8_t*)0x7fff001fecf6 = 0x73;
    *(uint8_t*)0x7fff001fecf5 = 0xee;
    *(uint8_t*)0x7fff001fecf4 = 0x7a;
    *(uint8_t*)0x7fff001fecf3 = 0xc7;
    *(uint8_t*)0x7fff001fecf2 = 0xc8;
    *(uint8_t*)0x7fff001fecf1 = 0xba;
    *(uint64_t*)0x7fff001fecf0 = v6346;

    // 0x1404f59ea: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x6e;
    *(uint8_t*)0x7fff001fecce = 0x59;
    *(uint8_t*)0x7fff001feccd = 0xc4;
    *(uint8_t*)0x7fff001feccc = 0xca;
    *(uint8_t*)0x7fff001feccb = 0x30;
    *(uint8_t*)0x7fff001fecca = 0x18;
    *(uint8_t*)0x7fff001fecc9 = 0x33;
    *(uint64_t*)0x7fff001fecc8 = v6416;

    // 0x1404f5a37: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6507;

    // 0x1404f5a7a: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6587;

    // 0x1404f5a9d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6623;

    // 0x1404f5aff: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x85;
    *(uint8_t*)0x7fff001fecfe = 0x51;
    *(uint8_t*)0x7fff001fecfd = 0x44;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0x72;
    *(uint8_t*)0x7fff001fecfa = 0x92;
    *(uint8_t*)0x7fff001fecf9 = 0xf1;
    *(uint64_t*)0x7fff001fecf8 = v6742;

    // 0x1404f5b38: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6806;

    // 0x1404f5b46: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x1e;
    *(uint8_t*)0x7fff001fecd6 = 0x76;
    *(uint8_t*)0x7fff001fecd5 = 0xa;
    *(uint8_t*)0x7fff001fecd4 = 0x4c;
    *(uint8_t*)0x7fff001fecd3 = 0xc6;
    *(uint8_t*)0x7fff001fecd2 = 0xc5;
    *(uint8_t*)0x7fff001fecd1 = 0x7f;
    *(uint64_t*)0x7fff001fecd0 = v6835;

    // 0x1404f5c6e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7177;

    // 0x1404f5c81: and ecx, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1404f5c87: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t494;
    *(uint8_t*)0x7fff001fee0e = t495;
    *(uint8_t*)0x7fff001fee0d = t496;
    *(uint8_t*)0x7fff001fee0c = t497;
    *(uint8_t*)0x7fff001fee0b = t498;
    *(uint8_t*)0x7fff001fee0a = t499;
    *(uint8_t*)0x7fff001fee09 = t500;
    *(uint64_t*)0x7fff001fee08 = v7206;

    // 0x1404f5cba: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t501;
    *(uint8_t*)0x7fff001fecee = t502;
    *(uint8_t*)0x7fff001feced = t503;
    *(uint8_t*)0x7fff001fecec = t504;
    *(uint8_t*)0x7fff001feceb = t505;
    *(uint8_t*)0x7fff001fecea = t506;
    *(uint8_t*)0x7fff001fece9 = t507;
    *(uint64_t*)0x7fff001fece8 = v7277;

    // 0x1404f5d51: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v7315;

    // 0x1404f5df8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7636;

    // 0x1404f5e26: and ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t515;

    // 0x1404f5e58: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7729;

    // 0x1404f5e6a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t516;
    *(uint8_t*)0x7fff001fed86 = t517;
    *(uint8_t*)0x7fff001fed85 = t518;
    *(uint8_t*)0x7fff001fed84 = t519;
    *(uint8_t*)0x7fff001fed83 = t520;
    *(uint8_t*)0x7fff001fed82 = t521;
    *(uint8_t*)0x7fff001fed81 = t522;
    *(uint64_t*)0x7fff001fed80 = v7758;

    // 0x1404f5e9b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t523;
    *(uint8_t*)0x7fff001fed96 = t524;
    *(uint8_t*)0x7fff001fed95 = t525;
    *(uint8_t*)0x7fff001fed94 = t526;
    *(uint8_t*)0x7fff001fed93 = t527;
    *(uint8_t*)0x7fff001fed92 = t528;
    *(uint8_t*)0x7fff001fed91 = t529;
    *(uint64_t*)0x7fff001fed90 = v7838;

    // 0x1404f5f0c: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x21;
    *(uint8_t*)0x7fff001fed9e = 0x78;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0x8f;
    *(uint8_t*)0x7fff001fed9b = 0x28;
    *(uint8_t*)0x7fff001fed9a = 0x46;
    *(uint8_t*)0x7fff001fed99 = 0x26;
    *(uint64_t*)0x7fff001fed98 = v7985;

    // 0x1404f5f48: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xf0;
    *(uint8_t*)0x7fff001fed8e = 0xeb;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0x1d;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0x32;
    *(uint8_t*)0x7fff001fed89 = 0x66;
    *(uint64_t*)0x7fff001fed88 = v8041;

    // 0x1404f5fc1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8194;

    // 0x1404f5fd8: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8222;

    // 0x1404f5fe1: cmp r8, rcx
    *(bytes<0>*)<sym> = v8090;

    // 0x1404f5fe7: cmp rdi, rcx
    *(bytes<0>*)<sym> = v8222;

    // 0x1404f5fed: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8265;

    // 0x1404f6025: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8332;

    // 0x1404f6073: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t530;
    *(uint8_t*)0x7fff001fee2e = t531;
    *(uint8_t*)0x7fff001fee2d = t532;
    *(uint8_t*)0x7fff001fee2c = t533;
    *(uint8_t*)0x7fff001fee2b = t534;
    *(uint8_t*)0x7fff001fee2a = t535;
    *(uint8_t*)0x7fff001fee29 = t536;
    *(uint64_t*)0x7fff001fee28 = v8436;

    // 0x1404f60bd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v8543;

    // 0x1404f60ca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t544;
    *(uint8_t*)0x7fff001fed6e = t545;
    *(uint8_t*)0x7fff001fed6d = t546;
    *(uint8_t*)0x7fff001fed6c = t547;
    *(uint8_t*)0x7fff001fed6b = t548;
    *(uint8_t*)0x7fff001fed6a = t549;
    *(uint8_t*)0x7fff001fed69 = t550;
    *(uint64_t*)0x7fff001fed68 = v8570;

    // 0x1404f60f8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t551;
    *(uint8_t*)0x7fff001fed56 = t552;
    *(uint8_t*)0x7fff001fed55 = t553;
    *(uint8_t*)0x7fff001fed54 = t554;
    *(uint8_t*)0x7fff001fed53 = t555;
    *(uint8_t*)0x7fff001fed52 = t556;
    *(uint8_t*)0x7fff001fed51 = t557;
    *(uint64_t*)0x7fff001fed50 = v8652;

    // 0x1404f6140: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8730;

    // 0x1404f6187: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t558;
    *(uint8_t*)0x7fff001feda6 = t559;
    *(uint8_t*)0x7fff001feda5 = t560;
    *(uint8_t*)0x7fff001feda4 = t561;
    *(uint8_t*)0x7fff001feda3 = t562;
    *(uint8_t*)0x7fff001feda2 = t563;
    *(uint8_t*)0x7fff001feda1 = t564;
    *(uint64_t*)0x7fff001feda0 = v8823;

    // 0x1404f6194: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8812;

    // 0x1404f61ba: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t565;
    *(uint8_t*)0x7fff001fed66 = t566;
    *(uint8_t*)0x7fff001fed65 = t567;
    *(uint8_t*)0x7fff001fed64 = t568;
    *(uint8_t*)0x7fff001fed63 = t569;
    *(uint8_t*)0x7fff001fed62 = t570;
    *(uint8_t*)0x7fff001fed61 = t571;
    *(uint64_t*)0x7fff001fed60 = v8871;

    // 0x1404f61c4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t572;
    *(uint8_t*)0x7fff001fedb6 = t573;
    *(uint8_t*)0x7fff001fedb5 = t574;
    *(uint8_t*)0x7fff001fedb4 = t575;
    *(uint8_t*)0x7fff001fedb3 = t576;
    *(uint8_t*)0x7fff001fedb2 = t577;
    *(uint8_t*)0x7fff001fedb1 = t578;
    *(uint64_t*)0x7fff001fedb0 = v8902;

    // 0x1404f61d2: or eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x1404f61d5: lea ecx, [r12 + r11]
    *(bytes<0>*)<sym> = t580;

    // 0x1404f61db: sub ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1404f61eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t582;
    *(uint8_t*)0x7fff001fedf6 = t583;
    *(uint8_t*)0x7fff001fedf5 = t584;
    *(uint8_t*)0x7fff001fedf4 = t585;
    *(uint8_t*)0x7fff001fedf3 = t586;
    *(uint8_t*)0x7fff001fedf2 = t587;
    *(uint8_t*)0x7fff001fedf1 = t588;
    *(uint64_t*)0x7fff001fedf0 = v8961;

    // 0x1404f61ef: mov eax, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1404f61f7: and eax, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x1404f61f9: and edx, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x1404f61fb: and ecx, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x1404f6204: mov r14d, esi
    *(bytes<0>*)<sym> = t593;

    // 0x1404f6207: and r14d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1404f6211: lea edi, [r8 + rsi]
    *(bytes<0>*)<sym> = t595;

    // 0x1404f6215: or esi, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1404f621a: cmp eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x1404f6221: cmp ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1404f6226: add edi, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x1404f622b: sub edi, esi
    *(bytes<0>*)<sym> = t600;

    // 0x1404f622d: sub edi, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1404f623e: and r9d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1404f6241: and r10d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1404f6252: cmp r14d, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x1404f6259: add r8d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1404f625c: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1404f626d: cmp r10d, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x1404f6274: add esi, eax
    *(bytes<0>*)<sym> = t608;

    // 0x1404f6276: neg esi
    *(bytes<0>*)<sym> = t609;

    // 0x1404f6278: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t610;

    // 0x1404f6294: movzx eax, r12b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1404f62cc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v9358;

    // 0x1404f6325: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f6342: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v9493;

    // 0x1404f634a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f63be: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f63c8: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f63d9: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f63f5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t620;
    *(uint8_t*)0x7fff001fedc6 = t621;
    *(uint8_t*)0x7fff001fedc5 = t622;
    *(uint8_t*)0x7fff001fedc4 = t623;
    *(uint8_t*)0x7fff001fedc3 = t624;
    *(uint8_t*)0x7fff001fedc2 = t625;
    *(uint8_t*)0x7fff001fedc1 = t626;
    *(uint64_t*)0x7fff001fedc0 = v9757;

    // 0x1404f6400: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v9757;

    // 0x1404f6404: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v8512;

    // 0x1404f6410: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v9794;

    // 0x1404f641c: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t641;
    *(uint8_t*)0x7fff001fee8e = t642;
    *(uint8_t*)0x7fff001fee8d = t643;
    *(uint8_t*)0x7fff001fee8c = t644;
    *(uint8_t*)0x7fff001fee8b = t645;
    *(uint8_t*)0x7fff001fee8a = t646;
    *(uint8_t*)0x7fff001fee89 = t647;
    *(uint64_t*)0x7fff001fee88 = v9807;

    // 0x1404f6425: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t648;
    *(uint8_t*)0x7fff001fee96 = t649;
    *(uint8_t*)0x7fff001fee95 = t650;
    *(uint8_t*)0x7fff001fee94 = t651;
    *(uint8_t*)0x7fff001fee93 = t652;
    *(uint8_t*)0x7fff001fee92 = t653;
    *(uint8_t*)0x7fff001fee91 = t654;
    *(uint64_t*)0x7fff001fee90 = v9820;

    // 0x1404f642e: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t655;
    *(uint8_t*)0x7fff001feece = t656;
    *(uint8_t*)0x7fff001feecd = t657;
    *(uint8_t*)0x7fff001feecc = t658;
    *(uint8_t*)0x7fff001feecb = t659;
    *(uint8_t*)0x7fff001feeca = t660;
    *(uint8_t*)0x7fff001feec9 = t661;
    *(uint64_t*)0x7fff001feec8 = v9833;

    // 0x1404f643a: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t662;
    *(uint8_t*)0x7fff001fef2e = t663;
    *(uint8_t*)0x7fff001fef2d = t664;
    *(uint8_t*)0x7fff001fef2c = t665;
    *(uint8_t*)0x7fff001fef2b = t666;
    *(uint8_t*)0x7fff001fef2a = t667;
    *(uint8_t*)0x7fff001fef29 = t668;
    *(uint64_t*)0x7fff001fef28 = v9846;

    // 0x1404f6446: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f6518: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t669;
    *(uint8_t*)0x7fff001fef36 = t670;
    *(uint8_t*)0x7fff001fef35 = t671;
    *(uint8_t*)0x7fff001fef34 = t672;
    *(uint8_t*)0x7fff001fef33 = t673;
    *(uint8_t*)0x7fff001fef32 = t674;
    *(uint8_t*)0x7fff001fef31 = t675;
    *(uint64_t*)0x7fff001fef30 = v10115;

    // 0x1404f653c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t676;
    *(uint8_t*)0x7fff001fef3e = t677;
    *(uint8_t*)0x7fff001fef3d = t678;
    *(uint8_t*)0x7fff001fef3c = t679;
    *(uint8_t*)0x7fff001fef3b = t680;
    *(uint8_t*)0x7fff001fef3a = t681;
    *(uint8_t*)0x7fff001fef39 = t682;
    *(uint64_t*)0x7fff001fef38 = v10152;

    // 0x1404f656d: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t683;
    *(uint8_t*)0x7fff001fef46 = t684;
    *(uint8_t*)0x7fff001fef45 = t685;
    *(uint8_t*)0x7fff001fef44 = t686;
    *(uint8_t*)0x7fff001fef43 = t687;
    *(uint8_t*)0x7fff001fef42 = t688;
    *(uint8_t*)0x7fff001fef41 = t689;
    *(uint64_t*)0x7fff001fef40 = v10217;

    // 0x1404f664b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t690;
    *(uint8_t*)0x7fff001fef66 = t691;
    *(uint8_t*)0x7fff001fef65 = t692;
    *(uint8_t*)0x7fff001fef64 = t693;
    *(uint8_t*)0x7fff001fef63 = t694;
    *(uint8_t*)0x7fff001fef62 = t695;
    *(uint8_t*)0x7fff001fef61 = t696;
    *(uint64_t*)0x7fff001fef60 = v10455;

    // 0x1404f666b: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t697;
    *(uint8_t*)0x7fff001fef96 = t698;
    *(uint8_t*)0x7fff001fef95 = t699;
    *(uint8_t*)0x7fff001fef94 = t700;
    *(uint8_t*)0x7fff001fef93 = t701;
    *(uint8_t*)0x7fff001fef92 = t702;
    *(uint8_t*)0x7fff001fef91 = t703;
    *(uint64_t*)0x7fff001fef90 = v10490;

    // 0x1404f668b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t704;
    *(uint8_t*)0x7fff001fef9e = t705;
    *(uint8_t*)0x7fff001fef9d = t706;
    *(uint8_t*)0x7fff001fef9c = t707;
    *(uint8_t*)0x7fff001fef9b = t708;
    *(uint8_t*)0x7fff001fef9a = t709;
    *(uint8_t*)0x7fff001fef99 = t710;
    *(uint64_t*)0x7fff001fef98 = v10525;

    // 0x1404f66f4: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t711;
    *(uint8_t*)0x7fff001fefb6 = t712;
    *(uint8_t*)0x7fff001fefb5 = t713;
    *(uint8_t*)0x7fff001fefb4 = t714;
    *(uint8_t*)0x7fff001fefb3 = t715;
    *(uint8_t*)0x7fff001fefb2 = t716;
    *(uint8_t*)0x7fff001fefb1 = t717;
    *(uint64_t*)0x7fff001fefb0 = v10645;

    // 0x1404f6781: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t718;
    *(uint8_t*)0x7fff001fefde = t719;
    *(uint8_t*)0x7fff001fefdd = t720;
    *(uint8_t*)0x7fff001fefdc = t721;
    *(uint8_t*)0x7fff001fefdb = t722;
    *(uint8_t*)0x7fff001fefda = t723;
    *(uint8_t*)0x7fff001fefd9 = t724;
    *(uint64_t*)0x7fff001fefd8 = v10796;

    // 0x1404f67a3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xf2;
    *(uint8_t*)0x7fff001fefe6 = 0xe4;
    *(uint8_t*)0x7fff001fefe5 = 0xa0;
    *(uint8_t*)0x7fff001fefe4 = 0xeb;
    *(uint8_t*)0x7fff001fefe3 = 0x67;
    *(uint8_t*)0x7fff001fefe2 = 0x51;
    *(uint8_t*)0x7fff001fefe1 = 0x6a;
    *(uint64_t*)0x7fff001fefe0 = v10826;

    // 0x1404f67da: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xdb;
    *(uint64_t*)0x7fff001fefe8 = v10881;

    // 0x1404668aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1404668af;

    // 0x1404668b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1404668bb;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t725;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t725;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;
```
