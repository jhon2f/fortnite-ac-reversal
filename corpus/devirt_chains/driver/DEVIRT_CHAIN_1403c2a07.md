# Devirtualized pseudocode — chain driver_1403c2a07

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2a07` |
| seed | `0x22e790f7ccf53aab` |
| insns_emulated | `3760` |
| expected_insns | `1384` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f234030eb457c32` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1297 |
| raw mem_writes | 5971 |
| stmts after lifting | 2720 |
| constant-only writes before fold | 1394 |
| constant-only writes after fold  | 1394 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x8f234030eb456a1e
   rcx = 0x14032d4f8
   rdx = 0x0
   r12 = 0x8f234030eb456a1e
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8f234030eb457c34
```

## CSE common sub-expressions

```
    t1 = (v5010 ^ v5006)
    t2 = (v5012 * v5006)
    t3 = (v5023 >> 0x3c)
    t4 = (v5032 >> 0x20)
    t5 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
    t6 = (v5050 ^ v5048)
    t7 = (v5052 * v5048)
    t8 = (v5063 >> 0x3c)
    t9 = (v5072 >> 0x20)
   t10 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t11 = (v5041 ^ v5019)
   t12 = (v5088 * v5006)
   t13 = (v5081 ^ v5059)
   t14 = (v5099 * v5048)
   t15 = (v5114 ^ v5110)
   t16 = (v5116 * v5110)
   t17 = (v5127 >> 0x3c)
   t18 = (v5136 >> 0x20)
   t19 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t20 = (v5145 ^ v5123)
   t21 = (v5152 * v5110)
   t22 = (v5159 ^ v5095)
   t23 = (v5172 ^ v5170)
   t24 = (v5176 * v5170)
   t25 = (v5187 >> 0x3c)
   t26 = (v5196 >> 0x20)
   t27 = (v5198 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
   t28 = (v5212 ^ v5163)
   t29 = (v5205 ^ v5183)
   t30 = (v5221 * v5170)
   t31 = (v5228 ^ v5095)
   t32 = (v5239 ^ v5232)
   t33 = (v5106 ^ v5095)
   t34 = (v5337 + v5319)
   t35 = (v5241 | v5214)
   t36 = concat(0x0, ((v5359 == 1) ? 0x1 : 0x0))
   t37 = (v5365 ^ v5363)
   t38 = (v5367 * v5363)
   t39 = (v5378 >> 0x3c)
   t40 = (v5387 >> 0x20)
   t41 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t42 = (v5396 ^ v5374)
   t43 = (v5418 * v5363)
   t44 = (v5425 ^ v5095)
   t45 = concat(0x0, ((v5451 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5499)
   t47 = (v5339 * v5500)
   t48 = (v5814 - v5649)
   t49 = (v5849 * v3077)
   t50 = zext<?>(v5872)
   t51 = zext<?>(v5875)
   t52 = (v5914 >> 0x19)
   t53 = concat(0x0, (((~(v5932) & ~(v5936)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5940)
   t55 = zext<?>(v5949)
   t56 = zext<?>(v5958)
   t57 = (v5950 << 0x19)
   t58 = (v5876 | v5966)
   t59 = (v5857 >> 0x32)
   t60 = zext<?>(v5996)
   t61 = concat(0x0, (((~(v6014) & ~(v6018)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6038)
   t64 = zext<?>(v6046)
   t65 = zext<?>(v6054)
   t66 = (v6063 & v5973)
   t67 = (v6055 << 0x32)
   t68 = (v6065 | v6072)
   t69 = (v6088 ^ v6086)
   t70 = (v6090 * v6086)
   t71 = (v6101 >> 0x3c)
   t72 = (v6110 >> 0x20)
   t73 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
   t74 = (v6128 ^ v6126)
   t75 = (v6130 * v6126)
   t76 = (v6141 >> 0x3c)
   t77 = (v6150 >> 0x20)
   t78 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
   t79 = (v6119 ^ v6097)
   t80 = (v6166 * v6086)
   t81 = (v6159 ^ v6137)
   t82 = (v6177 * v6126)
   t83 = (v6184 ^ v6173)
   t84 = (v6206 - v5828)
   t85 = (v6218 ^ v6216)
   t86 = (v6220 * v6216)
   t87 = (v6231 >> 0x3c)
   t88 = (v6240 >> 0x20)
   t89 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
   t90 = (v6256 + v6208)
   t91 = (v6249 ^ v6227)
   t92 = (v6266 * v6216)
   t93 = (v6273 ^ v6173)
   t94 = (v6286 ^ v6284)
   t95 = (v6288 * v6284)
   t96 = (v6299 >> 0x3c)
   t97 = (v6308 >> 0x20)
   t98 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
   t99 = (v6324 ^ v6277)
  t100 = (v6317 ^ v6295)
  t101 = (v6333 * v6284)
  t102 = (v6340 ^ v6173)
  t103 = (v6351 ^ v6344)
  t104 = (v6353 | v6326)
  t105 = concat(0x639b, ((v6365 == 1) ? 0x1 : 0x0))
  t106 = (v6079 ^ v6369)
  t107 = (v6371 * v6369)
  t108 = (v6382 >> 0x3c)
  t109 = (v6391 >> 0x20)
  t110 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t111 = (v6400 ^ v6378)
  t112 = (v6407 * v6369)
  t113 = (v6414 ^ v6173)
  t114 = concat(0x0, ((v6442 == 1) ? 0x1 : 0x0))
  t115 = (v6687 - v6672)
  t116 = -(v6672)
  t117 = (v6921 - v5828)
  t118 = (v6947 + v6939)
  t119 = (v6982 + v6974)
  t120 = (v6996 ^ v6992)
  t121 = (v6998 * v6992)
  t122 = (v7009 >> 0x3c)
  t123 = (v7018 >> 0x20)
  t124 = (v7020 >> (zext<64>(extract<7:0>(v7011)) & 0x3f))
  t125 = (v7027 ^ v7005)
  t126 = (v7043 ^ v7041)
  t127 = (v7045 * v7041)
  t128 = (v7056 >> 0x3c)
  t129 = (v7065 >> 0x20)
  t130 = (v7067 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
  t131 = (v7034 * v6992)
  t132 = (v7074 ^ v7052)
  t133 = (v7085 * v7041)
  t134 = (v7081 ^ v7092)
  t135 = (v7105 ^ v7103)
  t136 = (v7107 * v7103)
  t137 = (v7118 >> 0x3c)
  t138 = (v7127 >> 0x20)
  t139 = (v7129 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
  t140 = (v7143 ^ v7096)
  t141 = (v7136 ^ v7114)
  t142 = (v7152 * v7103)
  t143 = (v7159 ^ v7092)
  t144 = (v7170 ^ v7163)
  t145 = (v7172 | v7145)
  t146 = (v7188 ^ v7186)
  t147 = (v7190 * v7186)
  t148 = (v7201 >> 0x3c)
  t149 = (v7210 >> 0x20)
  t150 = (v7212 >> (zext<64>(extract<7:0>(v7203)) & 0x3f))
  t151 = (v7219 ^ v7197)
  t152 = (v7226 * v7186)
  t153 = (v7233 ^ v7092)
  t154 = (v7244 ^ v7237)
  t155 = (v7246 | v7179)
  t156 = concat(0x0, ((v7295 == 1) ? 0x1 : 0x0))
  t157 = (v6994 ^ v7301)
  t158 = (v7303 * v7301)
  t159 = (v7314 >> 0x3c)
  t160 = (v7323 >> 0x20)
  t161 = (v7325 >> (zext<64>(extract<7:0>(v7316)) & 0x3f))
  t162 = (v7332 ^ v7310)
  t163 = (v7363 * v7301)
  t164 = (v7370 ^ v7092)
  t165 = (v7374 - v5828)
  t166 = (v7434 + v7426)
  t167 = (v5828 + v2792)
  t168 = (v7476 + v7468)
  t169 = (v7533 * v7535)
  t170 = (v7537 + v7553)
  t171 = (v7561 * v5500)
  t172 = (v7573 * v7535)
  t173 = (v7553 - v7569)
  t174 = (v7575 + v7579)
  t175 = (v7599 - v7541)
  t176 = (v7601 - v7569)
  t177 = (v7617 + v7549)
  t178 = (v7648 + v7663)
  t179 = (v7698 + v7663)
  t180 = (v7569 + v7541)
  t181 = (v7845 + v7837)
  t182 = (v7878 & v7535)
  t183 = (v7882 + v7882)
  t184 = (v7535 + v7897)
  t185 = (v7899 - v7889)
  t186 = (v7901 & v7911)
  t187 = (v7920 >> 0x26)
  t188 = (v7880 >> 0x25)
  t189 = zext<?>(v7936)
  t190 = zext<?>(v7952)
  t191 = (v7903 & v7911)
  t192 = zext<?>(v7976)
  t193 = zext<?>(v7985)
  t194 = (v7986 << 0x26)
  t195 = (v7994 | v7961)
  t196 = concat(extract<63:8>(v7961), 0x1)
  t197 = concat(extract<63:8>(v7961), 0x35)
  t198 = (v8061 - v8001)
  t199 = (v8077 - v8001)
  t200 = (v8087 - v8073)
  t201 = (v8063 - v8073)
  t202 = (v8073 + v8001)
  t203 = (v8228 * v8181)
  t204 = (v8241 + v8235)
  t205 = (v8293 + v8001)
  t206 = (v8316 - v8318)
  t207 = (v8328 + v8318)
  t208 = zext<?>(v8456)
  t209 = zext<?>(v8464)
  t210 = zext<?>(v8471)
  t211 = (v8480 - v8445)
  t212 = (v8445 + v8490)
  t213 = zext<?>(v8515)
  t214 = zext<?>(v8518)
  t215 = zext<?>(v8526)
  t216 = zext<?>(v8534)
  t217 = (v8551 >> 0x1a)
  t218 = zext<?>(v8562)
  t219 = zext<?>(v8565)
  t220 = zext<?>(v8573)
  t221 = zext<?>(v8576)
  t222 = concat(0x0, (((~(v8593) & ~(v8597)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v8610) & ~(v8614)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8618)
  t225 = zext<?>(v8629)
  t226 = zext<?>(v8637)
  t227 = zext<?>(v8646)
  t228 = zext<?>(v8655)
  t229 = (v8647 << 0x1a)
  t230 = (v8535 | v8663)
  t231 = (v8677 >> 0x34)
  t232 = zext<?>(v8695)
  t233 = concat(0x0, (((~(v8712) & ~(v8716)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v8720)
  t235 = concat(0x0, ((v8741 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v8745)
  t237 = zext<?>(v8753)
  t238 = concat(0x0, (((~(v8770) & ~(v8774)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8858)
  t240 = zext<?>(v8867)
  t241 = concat(0x0, ((v8888 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8892)
  t243 = zext<?>(v8900)
  t244 = zext<?>(v8908)
  t245 = zext<?>(v8917)
  t246 = zext<?>(v8926)
  t247 = zext<?>(v8935)
  t248 = (v8944 & v8670)
  t249 = (v8936 << 0x34)
  t250 = (v8946 | v8953)
  t251 = (v8482 - v8490)
  t252 = -(v8998)
  t253 = (v8986 + v9012)
  t254 = (v9034 + v8960)
  t255 = (v8960 - v8505)
  t256 = (v9117 * v5500)
  t257 = (v9115 + v9125)
  t258 = (v9137 - v9125)
  t259 = -(v9129)
  t260 = (v9379 * v9381)
  t261 = (v9437 * v9435)
  t262 = (v9439 + v9383)
  t263 = (v9431 * v9377)
  t264 = (v9455 * v9381)
  t265 = (v9381 * v9435)
  t266 = (v9457 + v9465)
  t267 = (v9467 + v9451)
  t268 = (v9461 + v9451)
  t269 = (v9570 - v9572)
  t270 = (v9596 + v9572)
  t271 = (v9657 + v6188)
  t272 = (v9647 + v7374)
  t273 = (v9735 + v9727)
  t274 = (v9639 + v5319)
  t275 = (v9813 * v9815)
  t276 = (v9821 * v9815)
  t277 = (v9823 + v9827)
  t278 = (v9835 + v9843)
  t279 = (v9859 + v9851)
  t280 = (v9827 + v9873)
  t281 = (v9901 + v9893)
  t282 = (v9915 + v9843)
  t283 = (v9817 + v3034)
  t284 = (v9991 + v9983)
  t285 = (v9993 + v7503)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v2805)
  t371 = extract<55:48>(v2805)
  t372 = extract<47:40>(v2805)
  t373 = extract<39:32>(v2805)
  t374 = extract<31:24>(v2805)
  t375 = extract<23:16>(v2805)
  t376 = extract<15:8>(v2805)
  t377 = extract<63:56>(v2982)
  t378 = extract<55:48>(v2982)
  t379 = extract<47:40>(v2982)
  t380 = extract<39:32>(v2982)
  t381 = extract<31:24>(v2982)
  t382 = extract<23:16>(v2982)
  t383 = extract<15:8>(v2982)
  t384 = extract<63:56>(v3008)
  t385 = extract<55:48>(v3008)
  t386 = extract<47:40>(v3008)
  t387 = extract<39:32>(v3008)
  t388 = extract<31:24>(v3008)
  t389 = extract<23:16>(v3008)
  t390 = extract<15:8>(v3008)
  t391 = extract<63:56>(v3021)
  t392 = extract<55:48>(v3021)
  t393 = extract<47:40>(v3021)
  t394 = extract<39:32>(v3021)
  t395 = extract<31:24>(v3021)
  t396 = extract<23:16>(v3021)
  t397 = extract<15:8>(v3021)
  t398 = extract<63:56>(v3047)
  t399 = extract<55:48>(v3047)
  t400 = extract<47:40>(v3047)
  t401 = extract<39:32>(v3047)
  t402 = extract<31:24>(v3047)
  t403 = extract<23:16>(v3047)
  t404 = extract<15:8>(v3047)
  t405 = extract<63:56>(v3077)
  t406 = extract<55:48>(v3077)
  t407 = extract<47:40>(v3077)
  t408 = extract<39:32>(v3077)
  t409 = extract<31:24>(v3077)
  t410 = extract<23:16>(v3077)
  t411 = extract<15:8>(v3077)
  t412 = extract<63:56>(v3090)
  t413 = extract<55:48>(v3090)
  t414 = extract<47:40>(v3090)
  t415 = extract<39:32>(v3090)
  t416 = extract<31:24>(v3090)
  t417 = extract<23:16>(v3090)
  t418 = extract<15:8>(v3090)
  t419 = extract<63:56>(v3103)
  t420 = extract<55:48>(v3103)
  t421 = extract<47:40>(v3103)
  t422 = extract<39:32>(v3103)
  t423 = extract<31:24>(v3103)
  t424 = extract<23:16>(v3103)
  t425 = extract<15:8>(v3103)
  t426 = extract<63:56>(v3116)
  t427 = extract<55:48>(v3116)
  t428 = extract<47:40>(v3116)
  t429 = extract<39:32>(v3116)
  t430 = extract<31:24>(v3116)
  t431 = extract<23:16>(v3116)
  t432 = extract<15:8>(v3116)
  t433 = extract<63:56>(v3075)
  t434 = extract<55:48>(v3075)
  t435 = extract<47:40>(v3075)
  t436 = extract<39:32>(v3075)
  t437 = extract<31:24>(v3075)
  t438 = extract<23:16>(v3075)
  t439 = extract<15:8>(v3075)
  t440 = extract<63:56>(v3073)
  t441 = extract<55:48>(v3073)
  t442 = extract<47:40>(v3073)
  t443 = extract<39:32>(v3073)
  t444 = extract<31:24>(v3073)
  t445 = extract<23:16>(v3073)
  t446 = extract<15:8>(v3073)
  t447 = extract<63:56>(v3565)
  t448 = extract<55:48>(v3565)
  t449 = extract<47:40>(v3565)
  t450 = extract<39:32>(v3565)
  t451 = extract<31:24>(v3565)
  t452 = extract<23:16>(v3565)
  t453 = extract<15:8>(v3565)
  t454 = extract<63:56>(v5319)
  t455 = extract<55:48>(v5319)
  t456 = extract<47:40>(v5319)
  t457 = extract<39:32>(v5319)
  t458 = extract<31:24>(v5319)
  t459 = extract<23:16>(v5319)
  t460 = extract<15:8>(v5319)
  t461 = (v5429 - v5436)
  t462 = (extract<31:0>(v5455) & extract<31:0>(v5361))
  t463 = extract<63:56>(v5500)
  t464 = extract<55:48>(v5500)
  t465 = extract<47:40>(v5500)
  t466 = extract<39:32>(v5500)
  t467 = extract<31:24>(v5499)
  t468 = extract<23:16>(v5499)
  t469 = extract<15:8>(v5499)
  t470 = extract<31:0>((v5857 + v5731))
  t471 = (v5872 & 0x1ffffff)
  t472 = (0x1f59fab - v5875)
  t473 = (extract<31:0>(v5916) + extract<31:0>(v5938))
  t474 = (0xdc639ba5 + v5940)
  t475 = (0x1ffffff & v5949)
  t476 = (extract<31:0>(v5989) + 0x1f6e)
  t477 = (0x639ba5 - v5958)
  t478 = (v5940 & 0x1ffffff)
  t479 = (extract<31:0>(v6036) & extract<31:0>(v5938))
  t480 = (v6038 | extract<31:0>(v6020))
  t481 = (v6046 + v5996)
  t482 = extract<63:56>(v6188)
  t483 = extract<55:48>(v6188)
  t484 = extract<47:40>(v6188)
  t485 = extract<39:32>(v6188)
  t486 = extract<31:24>(v6188)
  t487 = extract<23:16>(v6188)
  t488 = extract<15:8>(v6188)
  t489 = (v6418 - v6434)
  t490 = extract<63:56>(v7374)
  t491 = extract<55:48>(v7374)
  t492 = extract<47:40>(v7374)
  t493 = extract<39:32>(v7374)
  t494 = extract<31:24>(v7374)
  t495 = extract<23:16>(v7374)
  t496 = extract<15:8>(v7374)
  t497 = extract<63:56>(v7503)
  t498 = extract<55:48>(v7503)
  t499 = extract<47:40>(v7503)
  t500 = extract<39:32>(v7503)
  t501 = extract<31:24>(v7503)
  t502 = extract<23:16>(v7503)
  t503 = extract<15:8>(v7503)
  t504 = extract<63:56>(v7859)
  t505 = extract<55:48>(v7859)
  t506 = extract<47:40>(v7859)
  t507 = extract<39:32>(v7859)
  t508 = extract<31:24>(v7859)
  t509 = extract<23:16>(v7859)
  t510 = extract<15:8>(v7859)
  t511 = (extract<31:0>(v7929) & 0x34896cb)
  t512 = (v7913 - v7897)
  t513 = (extract<31:0>(v7922) + zext<?>(v7946))
  t514 = (v7913 - v7961)
  t515 = (v7952 - (v7936 + zext<?>(v7970)))
  t516 = (v7976 + 0x3a44b65)
  t517 = extract<63:56>(v8141)
  t518 = extract<55:48>(v8141)
  t519 = extract<47:40>(v8141)
  t520 = extract<39:32>(v8141)
  t521 = extract<31:24>(v8141)
  t522 = extract<23:16>(v8141)
  t523 = extract<15:8>(v8141)
  t524 = extract<63:56>(v8249)
  t525 = extract<55:48>(v8249)
  t526 = extract<47:40>(v8249)
  t527 = extract<39:32>(v8249)
  t528 = extract<31:24>(v8249)
  t529 = extract<23:16>(v8249)
  t530 = extract<15:8>(v8249)
  t531 = extract<63:56>(v8297)
  t532 = extract<55:48>(v8297)
  t533 = extract<47:40>(v8297)
  t534 = extract<39:32>(v8297)
  t535 = extract<31:24>(v8297)
  t536 = extract<23:16>(v8297)
  t537 = extract<15:8>(v8297)
  t538 = extract<63:56>(v8332)
  t539 = extract<55:48>(v8332)
  t540 = extract<47:40>(v8332)
  t541 = extract<39:32>(v8332)
  t542 = extract<31:24>(v8332)
  t543 = extract<23:16>(v8332)
  t544 = extract<15:8>(v8332)
  t545 = (0x4bf59fab | extract<31:0>(v8454))
  t546 = extract<31:0>((v8454 + v8351))
  t547 = (v8464 - v8456)
  t548 = extract<63:56>(v8490)
  t549 = extract<55:48>(v8490)
  t550 = extract<47:40>(v8490)
  t551 = extract<39:32>(v8490)
  t552 = extract<31:24>(v8490)
  t553 = extract<23:16>(v8490)
  t554 = extract<15:8>(v8490)
  t555 = extract<31:0>(v8467)
  t556 = (v8515 & 0x3ffffff)
  t557 = (v8464 & 0x3ffffff)
  t558 = (v8471 & 0x3ffffff)
  t559 = extract<31:0>(v8555)
  t560 = (v8562 & 0x3ffffff)
  t561 = extract<31:0>((v8544 + v8555))
  t562 = (extract<31:0>(v8555) | 0x6e31cdd2)
  t563 = (v8518 - v8526)
  t564 = (v8534 - v8526)
  t565 = (v8573 + extract<31:0>(v8599))
  t566 = (v8618 & 0x3ffffff)
  t567 = (v8618 - v8576)
  t568 = (v8637 - extract<31:0>(v8616))
  t569 = (0x3ffffff & v8646)
  t570 = (0x7db | extract<31:0>(v8679))
  t571 = (v8565 - v8629)
  t572 = (0x6e31cdd2 + extract<31:0>(v8599))
  t573 = (v8720 & 0x3ffffff)
  t574 = (extract<31:0>(v8743) & extract<31:0>(v8599))
  t575 = (v8745 | extract<31:0>(v8718))
  t576 = (v8655 - v8629)
  t577 = extract<63:56>(v8778)
  t578 = extract<55:48>(v8778)
  t579 = extract<47:40>(v8778)
  t580 = extract<39:32>(v8778)
  t581 = extract<31:24>(v8778)
  t582 = extract<23:16>(v8778)
  t583 = extract<15:8>(v8778)
  t584 = extract<63:56>(v8791)
  t585 = extract<55:48>(v8791)
  t586 = extract<47:40>(v8791)
  t587 = extract<39:32>(v8791)
  t588 = extract<31:24>(v8791)
  t589 = extract<23:16>(v8791)
  t590 = extract<15:8>(v8791)
  t591 = extract<63:56>(v8804)
  t592 = extract<55:48>(v8804)
  t593 = extract<47:40>(v8804)
  t594 = extract<39:32>(v8804)
  t595 = extract<31:24>(v8804)
  t596 = extract<23:16>(v8804)
  t597 = extract<15:8>(v8804)
  t598 = extract<63:56>(v8817)
  t599 = extract<55:48>(v8817)
  t600 = extract<47:40>(v8817)
  t601 = extract<39:32>(v8817)
  t602 = extract<31:24>(v8817)
  t603 = extract<23:16>(v8817)
  t604 = extract<15:8>(v8817)
  t605 = extract<63:56>(v8830)
  t606 = extract<55:48>(v8830)
  t607 = extract<47:40>(v8830)
  t608 = extract<39:32>(v8830)
  t609 = extract<31:24>(v8830)
  t610 = extract<23:16>(v8830)
  t611 = extract<15:8>(v8830)
  t612 = extract<63:56>(v8843)
  t613 = extract<55:48>(v8843)
  t614 = extract<47:40>(v8843)
  t615 = extract<39:32>(v8843)
  t616 = extract<31:24>(v8843)
  t617 = extract<23:16>(v8843)
  t618 = extract<15:8>(v8843)
  t619 = (v8576 + extract<31:0>(v8616))
  t620 = -(v8858)
  t621 = (v8867 & 0x3ffffff)
  t622 = (extract<31:0>(v8890) & extract<31:0>(v8616))
  t623 = (v8892 | extract<31:0>(v8856))
  t624 = (v8900 + v8695)
  t625 = (0x7db + extract<31:0>(v8679))
  t626 = (v8917 + v8753)
  t627 = (v8926 - v8908)
  t628 = extract<63:56>(v9086)
  t629 = extract<55:48>(v9086)
  t630 = extract<47:40>(v9086)
  t631 = extract<39:32>(v9086)
  t632 = extract<31:24>(v9086)
  t633 = extract<23:16>(v9086)
  t634 = extract<15:8>(v9086)
  t635 = extract<63:56>(v9253)
  t636 = extract<55:48>(v9253)
  t637 = extract<47:40>(v9253)
  t638 = extract<39:32>(v9253)
  t639 = extract<31:24>(v9253)
  t640 = extract<23:16>(v9253)
  t641 = extract<15:8>(v9253)
  t642 = extract<63:56>(v9358)
  t643 = extract<55:48>(v9358)
  t644 = extract<47:40>(v9358)
  t645 = extract<39:32>(v9358)
  t646 = extract<31:24>(v9358)
  t647 = extract<23:16>(v9358)
  t648 = extract<15:8>(v9358)
  t649 = extract<63:56>(v9519)
  t650 = extract<55:48>(v9519)
  t651 = extract<47:40>(v9519)
  t652 = extract<39:32>(v9519)
  t653 = extract<31:24>(v9519)
  t654 = extract<23:16>(v9519)
  t655 = extract<15:8>(v9519)
  t656 = extract<63:56>(v9600)
  t657 = extract<55:48>(v9600)
  t658 = extract<47:40>(v9600)
  t659 = extract<39:32>(v9600)
  t660 = extract<31:24>(v9600)
  t661 = extract<23:16>(v9600)
  t662 = extract<15:8>(v9600)
  t663 = extract<63:56>(v9794)
  t664 = extract<55:48>(v9794)
  t665 = extract<47:40>(v9794)
  t666 = extract<39:32>(v9794)
  t667 = extract<31:24>(v9794)
  t668 = extract<23:16>(v9794)
  t669 = extract<15:8>(v9794)
  t670 = extract<7:0>(v10069)
  t671 = (0x2 * extract<7:0>(v10069))
  t672 = (0x3 * extract<7:0>(v10069))
  t673 = (0x4 * extract<7:0>(v10069))
  t674 = (0x5 * extract<7:0>(v10069))
  t675 = (0x6 * extract<7:0>(v10069))
  t676 = (0x7 * extract<7:0>(v10069))
  t677 = (0x8 * extract<7:0>(v10069))
  t678 = (0x9 * extract<7:0>(v10069))
  t679 = (0xa * extract<7:0>(v10069))
  t680 = (0xb * extract<7:0>(v10069))
  t681 = (0xc * extract<7:0>(v10069))
  t682 = (0xd * extract<7:0>(v10069))
  t683 = (0xe * extract<7:0>(v10069))
  t684 = (0xf * extract<7:0>(v10069))
  t685 = (0x10 * extract<7:0>(v10069))
  t686 = (0x11 * extract<7:0>(v10069))
  t687 = (0x12 * extract<7:0>(v10069))
  t688 = (0x13 * extract<7:0>(v10069))
  t689 = (0x14 * extract<7:0>(v10069))
  t690 = (0x15 * extract<7:0>(v10069))
  t691 = (0x16 * extract<7:0>(v10069))
  t692 = (0x17 * extract<7:0>(v10069))
  t693 = (0x18 * extract<7:0>(v10069))
  t694 = (0x19 * extract<7:0>(v10069))
  t695 = (0x1a * extract<7:0>(v10069))
  t696 = (0x1b * extract<7:0>(v10069))
  t697 = (0x1c * extract<7:0>(v10069))
  t698 = (0x1d * extract<7:0>(v10069))
  t699 = (0x1e * extract<7:0>(v10069))
  t700 = (0x1f * extract<7:0>(v10069))
  t701 = (0x20 * extract<7:0>(v10069))
  t702 = (0x21 * extract<7:0>(v10069))
  t703 = (0x22 * extract<7:0>(v10069))
  t704 = (0x23 * extract<7:0>(v10069))
  t705 = (0x24 * extract<7:0>(v10069))
  t706 = (0x25 * extract<7:0>(v10069))
  t707 = (0x26 * extract<7:0>(v10069))
  t708 = (0x27 * extract<7:0>(v10069))
  t709 = (0x28 * extract<7:0>(v10069))
  t710 = (0x29 * extract<7:0>(v10069))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423eaf9b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14200c179: mov rbp, rsp
    rbp = v2770;

    // 0x14200c183: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14200c18e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14200c197: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14200c19f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14200c1be: mov rdx, rcx
    rdx = v2833;

    // 0x14200c1f5: mov r8, rdi
    r8 = v2892;

    // 0x14200c22f: imul rsi, rdx
    rsi = v2853;

    // 0x14200c239: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14200c251: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14200c25a: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x14200c269: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14200c275: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14200c284: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14200c290: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14200c298: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14200c2a0: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x14200c2ac: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14200c2b8: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14200c2c7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14200c2f1: mov rdi, rcx
    rdi = v2833;

    // 0x14200c304: imul r8, rdx
    r8 = v3163;

    // 0x14200c329: mov rdi, rcx
    rdi = v2833;

    // 0x14200c33c: imul r8, rdx
    r8 = v3225;

    // 0x14200c361: mov rsi, rcx
    rsi = v2833;

    // 0x14200c374: imul rdi, rdx
    rdi = v3287;

    // 0x14200c399: mov rsi, rcx
    rsi = v2833;

    // 0x14200c3ac: imul rdi, rdx
    rdi = v3349;

    // 0x14200c3d1: mov rsi, rcx
    rsi = v2833;

    // 0x14200c3e4: imul rdi, rdx
    rdi = v3411;

    // 0x14200c409: mov rsi, rcx
    rsi = v2833;

    // 0x14200c41c: imul rdi, rdx
    rdi = v3473;

    // 0x14200c441: mov rsi, rcx
    rsi = v2833;

    // 0x14200c454: imul rdi, rdx
    rdi = v3535;

    // 0x14200c468: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3090;

    // 0x14200c47d: mov rsi, rcx
    rsi = v2833;

    // 0x14200c490: imul rdi, rdx
    rdi = v3599;

    // 0x14200c505: mov rsi, rdx
    rsi = v3737;

    // 0x14200c529: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3034;

    // 0x14200c537: mov rcx, rax
    rcx = v3762;

    // 0x14200c541: sub rdx, rcx
    rdx = v3814;

    // 0x14200c551: sub rax, rcx
    rax = v3762;

    // 0x14200c557: add rdi, rcx
    rdi = v3848;

    // 0x14200c55f: sub rax, rsi
    rax = v3840;

    // 0x14200c562: add rdi, rsi
    rdi = v3856;

    // 0x14200c56a: add rdi, rax
    rdi = v3876;

    // 0x14200c576: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3060;

    // 0x14200c57a: mov rsi, rdx
    rsi = v3909;

    // 0x14200c58e: mov r11, r13
    r11 = v3934;

    // 0x14200c5a0: add r11, rax
    r11 = v3947;

    // 0x14200c5aa: mov rcx, r10
    rcx = v3970;

    // 0x14200c5b1: add rcx, r11
    rcx = v3962;

    // 0x14200c5fa: mov rbx, rcx
    rbx = v3983;

    // 0x14200c607: mov r8, rcx
    r8 = v3983;

    // 0x14200c652: mov rax, qword ptr [rbp - 0x68]
    rax = v3060;

    // 0x14200c67f: mov rdx, r12
    rdx = v4011;

    // 0x14200c6ed: mov r9, qword ptr [rbp - 0x40]
    r9 = v2820;

    // 0x14200c71d: btr r15, 0x3f
    r15 = v4469;

    // 0x14200c725: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3034;

    // 0x14200c729: mov rax, rsi
    rax = v4596;

    // 0x14200c740: mov rdx, r9
    rdx = v4497;

    // 0x14200c756: mov r9, qword ptr [rbp - 0x10]
    r9 = v2924;

    // 0x14200c76b: mov r10, rdx
    r10 = v4612;

    // 0x14200c771: sub rcx, r12
    rcx = v4656;

    // 0x14200c7c1: sub rax, r13
    rax = v4602;

    // 0x14200c7d7: mov rax, rdi
    rax = v4600;

    // 0x14200c7da: add r13, rdi
    r13 = v4600;

    // 0x14200c7e1: mov rdi, r9
    rdi = v4639;

    // 0x14200c7e4: add r13, rdx
    r13 = v4778;

    // 0x14200c7e7: sub rcx, rdx
    rcx = v4768;

    // 0x14200c7f7: mov rdx, rax
    rdx = v4776;

    // 0x14200c7fa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x14200c811: mov r11, rcx
    r11 = v4822;

    // 0x14200c831: add r12, rdx
    r12 = v4818;

    // 0x14200c838: add rdx, rcx
    rdx = v4818;

    // 0x14200c83f: sub rax, rcx
    rax = v4868;

    // 0x14200c84f: mov r14, rcx
    r14 = v4917;

    // 0x14200c88c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2892;

    // 0x14200c894: add rcx, rdx
    rcx = v4973;

    // 0x14200c8a8: mov rax, qword ptr [rbp - 0x48]
    rax = v3008;

    // 0x14200c8ac: mov rdx, rax
    rdx = v5008;

    // 0x14200c8af: xor rdx, rdi
    rdx = t1;

    // 0x14200c8b2: imul rdx, rdi
    rdx = t2;

    // 0x14200c8b6: mov rcx, rdx
    rcx = v5019;

    // 0x14200c8b9: shr rcx, 0x3c
    rcx = t3;

    // 0x14200c8bd: mov rsi, rdx
    rsi = v5019;

    // 0x14200c8c0: shr rsi, 0x20
    rsi = t4;

    // 0x14200c8c4: shr rsi, cl
    rsi = t5;

    // 0x14200c8d1: mov r11, rax
    r11 = v5008;

    // 0x14200c8d4: xor r11, r10
    r11 = t6;

    // 0x14200c8d7: imul r11, r10
    r11 = t7;

    // 0x14200c8db: mov rcx, r11
    rcx = v5059;

    // 0x14200c8de: shr rcx, 0x3c
    rcx = t8;

    // 0x14200c8e2: mov rbx, r11
    rbx = v5059;

    // 0x14200c8e5: shr rbx, 0x20
    rbx = t9;

    // 0x14200c8e9: shr rbx, cl
    rbx = t10;

    // 0x14200c8ec: xor rsi, rdx
    rsi = t11;

    // 0x14200c8ef: imul rsi, rdi
    rsi = t12;

    // 0x14200c8f3: xor rbx, r11
    rbx = t13;

    // 0x14200c8f6: imul rbx, r10
    rbx = t14;

    // 0x14200c904: mov r11, rax
    r11 = v5008;

    // 0x14200c907: mov r10, rax
    r10 = v5008;

    // 0x14200c90a: xor r10, rdx
    r10 = t15;

    // 0x14200c90d: imul r10, rdx
    r10 = t16;

    // 0x14200c911: mov rcx, r10
    rcx = v5123;

    // 0x14200c914: shr rcx, 0x3c
    rcx = t17;

    // 0x14200c918: mov rax, r10
    rax = v5123;

    // 0x14200c91b: shr rax, 0x20
    rax = t18;

    // 0x14200c91f: shr rax, cl
    rax = t19;

    // 0x14200c922: xor rax, r10
    rax = t20;

    // 0x14200c925: imul rax, rdx
    rax = t21;

    // 0x14200c929: xor rax, rsi
    rax = t22;

    // 0x14200c936: mov r10, r11
    r10 = v5112;

    // 0x14200c939: mov rdi, r11
    rdi = v5112;

    // 0x14200c93c: xor r10, rdx
    r10 = t23;

    // 0x14200c93f: imul r10, rdx
    r10 = t24;

    // 0x14200c943: mov rcx, r10
    rcx = v5183;

    // 0x14200c946: shr rcx, 0x3c
    rcx = t25;

    // 0x14200c94a: mov r11, r10
    r11 = v5183;

    // 0x14200c94d: shr r11, 0x20
    r11 = t26;

    // 0x14200c951: shr r11, cl
    r11 = t27;

    // 0x14200c95e: xor rcx, rax
    rcx = t28;

    // 0x14200c961: xor r11, r10
    r11 = t29;

    // 0x14200c964: imul r11, rdx
    r11 = t30;

    // 0x14200c968: xor r11, rsi
    r11 = t31;

    // 0x14200c975: xor r10, r11
    r10 = t32;

    // 0x14200c978: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3621;

    // 0x14200c995: add r11, r15
    r11 = v4589;

    // 0x14200c998: mov rax, r8
    rax = v4981;

    // 0x14200c99b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4674;

    // 0x14200c9b2: xor rbx, rsi
    rbx = t33;

    // 0x14200c9c6: add rax, rbx
    rax = t34;

    // 0x14200c9cb: or r10, rcx
    r10 = t35;

    // 0x14200c9ce: sete dl
    rdx = t36;

    // 0x14200c9db: mov rbx, rdi
    rbx = v5174;

    // 0x14200c9de: xor rbx, r10
    rbx = t37;

    // 0x14200c9e1: imul rbx, r10
    rbx = t38;

    // 0x14200c9e5: mov rcx, rbx
    rcx = v5374;

    // 0x14200c9e8: shr rcx, 0x3c
    rcx = t39;

    // 0x14200c9ec: mov r14, rbx
    r14 = v5374;

    // 0x14200c9ef: shr r14, 0x20
    r14 = t40;

    // 0x14200c9f3: shr r14, cl
    r14 = t41;

    // 0x14200ca00: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3888;

    // 0x14200ca08: xor r14, rbx
    r14 = t42;

    // 0x14200ca0b: imul r14, r10
    r14 = t43;

    // 0x14200ca0f: xor r14, rsi
    r14 = t44;

    // 0x14200ca21: sete sil
    rsi = t45;

    // 0x14200ca25: mov r14, rsi
    r14 = v5453;

    // 0x14200ca32: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3060;

    // 0x14200ca36: mov r11, rbx
    r11 = v5459;

    // 0x14200ca39: xor r11, rsi
    r11 = v5457;

    // 0x14200ca40: mov rcx, r11
    rcx = v5470;

    // 0x14200ca47: mov r10, r11
    r10 = v5470;

    // 0x14200ca51: and r14d, edx
    r14 = t46;

    // 0x14200ca69: mov r11, rbx
    r11 = v5459;

    // 0x14200ca6c: xor r11, rsi
    r11 = v5529;

    // 0x14200ca73: mov rcx, r11
    rcx = v5540;

    // 0x14200ca7a: mov rdx, r11
    rdx = v5540;

    // 0x14200caa5: mov r11, rbx
    r11 = v5459;

    // 0x14200caa8: mov r15, rbx
    r15 = v5459;

    // 0x14200caab: xor r11, r10
    r11 = v5596;

    // 0x14200cab2: mov rcx, r11
    rcx = v5609;

    // 0x14200cab9: mov rbx, r11
    rbx = v5609;

    // 0x14200caca: imul rax, r14
    rax = t47;

    // 0x14200caf4: mov rbx, r15
    rbx = v5600;

    // 0x14200caf7: xor rbx, r11
    rbx = v5689;

    // 0x14200cafe: mov rcx, rbx
    rcx = v5700;

    // 0x14200cb05: mov r14, rbx
    r14 = v5700;

    // 0x14200cb0f: mov r15, qword ptr [r8 + r12]
    r15 = v3651;

    // 0x14200cb13: mov rdi, qword ptr [r9 + r13]
    rdi = v3651;

    // 0x14200cb40: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3737;

    // 0x14200cb54: sub r14, rax
    r14 = t48;

    // 0x14200cb5b: add r14, rax
    r14 = v5649;

    // 0x14200cb68: mov r12, qword ptr [rbp - 0x40]
    r12 = v2820;

    // 0x14200cb7c: imul rax, qword ptr [rbp - 0x58]
    rax = t49;

    // 0x14200cb8c: lea ecx, [rax + rdi]
    rcx = t50;

    // 0x14200cb8f: and ecx, edx
    rcx = t51;

    // 0x14200cb91: mov r10, rdi
    r10 = v5731;

    // 0x14200cb94: mov r11, rdi
    r11 = v5731;

    // 0x14200cba7: mov r8, rax
    r8 = v5857;

    // 0x14200cbaa: shr r8, 0x19
    r8 = t52;

    // 0x14200cbb3: seta dil
    rdi = t53;

    // 0x14200cbb7: add r8d, edi
    r8 = t54;

    // 0x14200cbba: add r10d, r8d
    r10 = t55;

    // 0x14200cbbd: and edx, r10d
    rdx = t56;

    // 0x14200cbc0: shl r10, 0x19
    r10 = t57;

    // 0x14200cbc4: or rcx, r10
    rcx = t58;

    // 0x14200cbc7: mov r9, r11
    r9 = v5885;

    // 0x14200cbce: shr rax, 0x32
    rax = t59;

    // 0x14200cbd2: add eax, r9d
    rax = t60;

    // 0x14200cbda: seta r9b
    r9 = t61;

    // 0x14200cbe7: sete dl
    rdx = t62;

    // 0x14200cbea: and edx, edi
    rdx = t63;

    // 0x14200cbec: or edx, r9d
    rdx = t64;

    // 0x14200cbef: add edx, eax
    rdx = t65;

    // 0x14200cbfb: and rax, rcx
    rax = t66;

    // 0x14200cbfe: shl rdx, 0x32
    rdx = t67;

    // 0x14200cc02: or rax, rdx
    rax = t68;

    // 0x14200cc0f: mov r8, rax
    r8 = v6079;

    // 0x14200cc12: xor r8, rdi
    r8 = t69;

    // 0x14200cc15: imul r8, rdi
    r8 = t70;

    // 0x14200cc19: mov rcx, r8
    rcx = v6097;

    // 0x14200cc1c: shr rcx, 0x3c
    rcx = t71;

    // 0x14200cc20: mov rdx, r8
    rdx = v6097;

    // 0x14200cc23: shr rdx, 0x20
    rdx = t72;

    // 0x14200cc27: shr rdx, cl
    rdx = t73;

    // 0x14200cc34: mov r10, rax
    r10 = v6079;

    // 0x14200cc37: xor r10, r9
    r10 = t74;

    // 0x14200cc3a: imul r10, r9
    r10 = t75;

    // 0x14200cc3e: mov rcx, r10
    rcx = v6137;

    // 0x14200cc41: shr rcx, 0x3c
    rcx = t76;

    // 0x14200cc45: mov r11, r10
    r11 = v6137;

    // 0x14200cc48: shr r11, 0x20
    r11 = t77;

    // 0x14200cc4c: shr r11, cl
    r11 = t78;

    // 0x14200cc4f: xor rdx, r8
    rdx = t79;

    // 0x14200cc52: imul rdx, rdi
    rdx = t80;

    // 0x14200cc56: xor r11, r10
    r11 = t81;

    // 0x14200cc59: imul r11, r9
    r11 = t82;

    // 0x14200cc5d: xor r11, rdx
    r11 = t83;

    // 0x14200cc67: mov r9, r11
    r9 = v6188;

    // 0x14200cc6a: sub r9, r14
    r9 = t84;

    // 0x14200cc77: mov r11, rax
    r11 = v6079;

    // 0x14200cc7a: xor r11, r10
    r11 = t85;

    // 0x14200cc7d: imul r11, r10
    r11 = t86;

    // 0x14200cc81: mov rcx, r11
    rcx = v6227;

    // 0x14200cc84: shr rcx, 0x3c
    rcx = t87;

    // 0x14200cc88: mov rdi, r11
    rdi = v6227;

    // 0x14200cc8b: shr rdi, 0x20
    rdi = t88;

    // 0x14200cc8f: shr rdi, cl
    rdi = t89;

    // 0x14200cc9c: add r8, r9
    r8 = t90;

    // 0x14200cc9f: xor rdi, r11
    rdi = t91;

    // 0x14200cca2: imul rdi, r10
    rdi = t92;

    // 0x14200cca6: xor rdi, rdx
    rdi = t93;

    // 0x14200ccb3: mov r10, rax
    r10 = v6079;

    // 0x14200ccb6: xor r10, r9
    r10 = t94;

    // 0x14200ccb9: imul r10, r9
    r10 = t95;

    // 0x14200ccbd: mov rcx, r10
    rcx = v6295;

    // 0x14200ccc0: shr rcx, 0x3c
    rcx = t96;

    // 0x14200ccc4: mov r11, r10
    r11 = v6295;

    // 0x14200ccc7: shr r11, 0x20
    r11 = t97;

    // 0x14200cccb: shr r11, cl
    r11 = t98;

    // 0x14200ccd8: xor rcx, rdi
    rcx = t99;

    // 0x14200ccdb: xor r11, r10
    r11 = t100;

    // 0x14200ccde: imul r11, r9
    r11 = t101;

    // 0x14200cce2: xor r11, rdx
    r11 = t102;

    // 0x14200ccef: xor rdi, r11
    rdi = t103;

    // 0x14200ccf2: or rdi, rcx
    rdi = t104;

    // 0x14200ccf5: sete bl
    rbx = t105;

    // 0x14200cd02: xor rax, rdi
    rax = t106;

    // 0x14200cd05: imul rax, rdi
    rax = t107;

    // 0x14200cd09: mov rcx, rax
    rcx = v6378;

    // 0x14200cd0c: shr rcx, 0x3c
    rcx = t108;

    // 0x14200cd10: mov r9, rax
    r9 = v6378;

    // 0x14200cd13: shr r9, 0x20
    r9 = t109;

    // 0x14200cd17: shr r9, cl
    r9 = t110;

    // 0x14200cd1a: xor r9, rax
    r9 = t111;

    // 0x14200cd1d: imul r9, rdi
    r9 = t112;

    // 0x14200cd21: xor r9, rdx
    r9 = t113;

    // 0x14200cd24: mov rdx, rsi
    rdx = v5794;

    // 0x14200cd3b: sete cl
    rcx = t114;

    // 0x14200cd43: mov rbx, rcx
    rbx = v6450;

    // 0x14200cd54: mov r9, r15
    r9 = v5729;

    // 0x14200cd5e: mov rcx, r9
    rcx = v6481;

    // 0x14200cd65: mov rdi, r9
    rdi = v6481;

    // 0x14200cd79: mov r11, r15
    r11 = v5729;

    // 0x14200cd7c: mov rsi, r15
    rsi = v5729;

    // 0x14200cd86: mov rcx, r11
    rcx = v6523;

    // 0x14200cd8d: mov rax, r11
    rax = v6523;

    // 0x14200cd94: shr rax, cl
    rax = v6538;

    // 0x14200cdbf: mov r9, r15
    r9 = v5729;

    // 0x14200cdc9: mov rcx, r9
    rcx = v6601;

    // 0x14200cdd0: mov r10, r9
    r10 = v6601;

    // 0x14200cdf5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2924;

    // 0x14200cdfe: lea r10, [r14 + r8]
    r10 = v5828;

    // 0x14200ce02: mov r12, r8
    r12 = v6657;

    // 0x14200ce13: sub r15, r10
    r15 = t115;

    // 0x14200ce16: neg r10
    r10 = t116;

    // 0x14200ce38: mov r8, rsi
    r8 = v6514;

    // 0x14200ce42: mov r9, rsi
    r9 = v6514;

    // 0x14200ce4c: mov rcx, r9
    rcx = v6762;

    // 0x14200ce53: mov r11, r9
    r11 = v6762;

    // 0x14200ce7a: mov rsi, rdi
    rsi = v6826;

    // 0x14200ce87: mov r9, r8
    r9 = v6740;

    // 0x14200ce91: mov rcx, r9
    rcx = v6841;

    // 0x14200ce98: mov r11, r9
    r11 = v6841;

    // 0x14200cea7: mov rdx, rsi
    rdx = v6872;

    // 0x14200cebf: mov rcx, r11
    rcx = v6903;

    // 0x14200cec2: sub rcx, r14
    rcx = t117;

    // 0x14200cec5: sub rcx, r12
    rcx = v6923;

    // 0x14200cec8: sub rcx, r15
    rcx = v6931;

    // 0x14200ced5: add rsi, rcx
    rsi = t118;

    // 0x14200cee7: sub r10, rax
    r10 = v6697;

    // 0x14200cef4: add r8, r10
    r8 = t119;

    // 0x14200cf01: mov rax, qword ptr [rbp - 0x48]
    rax = v3008;

    // 0x14200cf05: mov r10, rax
    r10 = v6994;

    // 0x14200cf08: xor r10, r9
    r10 = t120;

    // 0x14200cf0b: imul r10, r9
    r10 = t121;

    // 0x14200cf0f: mov rcx, r10
    rcx = v7005;

    // 0x14200cf12: shr rcx, 0x3c
    rcx = t122;

    // 0x14200cf16: mov rdi, r10
    rdi = v7005;

    // 0x14200cf19: shr rdi, 0x20
    rdi = t123;

    // 0x14200cf1d: shr rdi, cl
    rdi = t124;

    // 0x14200cf20: xor rdi, r10
    rdi = t125;

    // 0x14200cf2d: mov rbx, rax
    rbx = v6994;

    // 0x14200cf30: xor rbx, r11
    rbx = t126;

    // 0x14200cf33: imul rbx, r11
    rbx = t127;

    // 0x14200cf37: mov rcx, rbx
    rcx = v7052;

    // 0x14200cf3a: shr rcx, 0x3c
    rcx = t128;

    // 0x14200cf3e: mov r10, rbx
    r10 = v7052;

    // 0x14200cf41: shr r10, 0x20
    r10 = t129;

    // 0x14200cf45: shr r10, cl
    r10 = t130;

    // 0x14200cf48: imul rdi, r9
    rdi = t131;

    // 0x14200cf4c: xor r10, rbx
    r10 = t132;

    // 0x14200cf4f: imul r10, r11
    r10 = t133;

    // 0x14200cf53: xor rdi, r10
    rdi = t134;

    // 0x14200cf60: mov r11, rax
    r11 = v6994;

    // 0x14200cf63: xor r11, r9
    r11 = t135;

    // 0x14200cf66: imul r11, r9
    r11 = t136;

    // 0x14200cf6a: mov rcx, r11
    rcx = v7114;

    // 0x14200cf6d: shr rcx, 0x3c
    rcx = t137;

    // 0x14200cf71: mov rbx, r11
    rbx = v7114;

    // 0x14200cf74: shr rbx, 0x20
    rbx = t138;

    // 0x14200cf78: shr rbx, cl
    rbx = t139;

    // 0x14200cf85: xor rcx, rdi
    rcx = t140;

    // 0x14200cf88: xor rbx, r11
    rbx = t141;

    // 0x14200cf8b: imul rbx, r9
    rbx = t142;

    // 0x14200cf8f: xor rbx, r10
    rbx = t143;

    // 0x14200cf9c: xor rdi, rbx
    rdi = t144;

    // 0x14200cf9f: or rdi, rcx
    rdi = t145;

    // 0x14200cfac: mov r11, rax
    r11 = v6994;

    // 0x14200cfaf: xor r11, r9
    r11 = t146;

    // 0x14200cfb2: imul r11, r9
    r11 = t147;

    // 0x14200cfb6: mov rcx, r11
    rcx = v7197;

    // 0x14200cfb9: shr rcx, 0x3c
    rcx = t148;

    // 0x14200cfbd: mov rbx, r11
    rbx = v7197;

    // 0x14200cfc0: shr rbx, 0x20
    rbx = t149;

    // 0x14200cfc4: shr rbx, cl
    rbx = t150;

    // 0x14200cfc7: xor rbx, r11
    rbx = t151;

    // 0x14200cfca: imul rbx, r9
    rbx = t152;

    // 0x14200cfce: xor rbx, r10
    rbx = t153;

    // 0x14200cfdb: xor rcx, rbx
    rcx = t154;

    // 0x14200cfde: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2892;

    // 0x14200cfe4: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x14200cffa: or rcx, rdi
    rcx = t155;

    // 0x14200cffd: sete r9b
    r9 = t156;

    // 0x14200d001: mov rbx, r9
    rbx = v7297;

    // 0x14200d00e: xor rax, rdi
    rax = t157;

    // 0x14200d011: imul rax, rdi
    rax = t158;

    // 0x14200d015: mov rcx, rax
    rcx = v7310;

    // 0x14200d018: shr rcx, 0x3c
    rcx = t159;

    // 0x14200d01c: mov r9, rax
    r9 = v7310;

    // 0x14200d01f: shr r9, 0x20
    r9 = t160;

    // 0x14200d023: shr r9, cl
    r9 = t161;

    // 0x14200d026: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4888;

    // 0x14200d02a: mov r13, qword ptr [rbp - 0x98]
    r13 = v4987;

    // 0x14200d031: mov r12, qword ptr [rbp - 0x90]
    r12 = v5304;

    // 0x14200d03e: xor r9, rax
    r9 = t162;

    // 0x14200d041: imul r9, rdi
    r9 = t163;

    // 0x14200d045: xor r9, r10
    r9 = t164;

    // 0x14200d04f: sub r9, r14
    r9 = t165;

    // 0x14200d052: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6657;

    // 0x14200d056: sub r9, rdx
    r9 = v7392;

    // 0x14200d059: sub r9, r15
    r9 = v7402;

    // 0x14200d05c: sub r9, rsi
    r9 = v7410;

    // 0x14200d05f: sub r9, r8
    r9 = v7418;

    // 0x14200d06c: add rax, r9
    rax = t166;

    // 0x14200d06f: add r14, qword ptr [rbp - 0xd0]
    r14 = t167;

    // 0x14200d076: add r14, rdx
    r14 = v7444;

    // 0x14200d079: add r14, qword ptr [rbp - 0x88]
    r14 = v7452;

    // 0x14200d080: add r14, r8
    r14 = v7460;

    // 0x14200d08d: add rcx, r14
    rcx = t168;

    // 0x14200d094: mov r14, rbx
    r14 = v7356;

    // 0x14200d09b: add rcx, rax
    rcx = v7478;

    // 0x14200d0ac: mov r10, r11
    r10 = v7257;

    // 0x14200d0bc: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x14200d0c0: imul rax, r11
    rax = t169;

    // 0x14200d0d2: mov rdi, r9
    rdi = v7549;

    // 0x14200d0d8: add rax, rdi
    rax = t170;

    // 0x14200d0db: imul rax, qword ptr [rbp - 0x38]
    rax = t171;

    // 0x14200d0ea: imul r8, r11
    r8 = t172;

    // 0x14200d0ee: sub rdi, rax
    rdi = t173;

    // 0x14200d0f1: add r8, rdi
    r8 = t174;

    // 0x14200d0f9: mov rsi, r11
    rsi = v7535;

    // 0x14200d0fc: sub rsi, rdx
    rsi = t175;

    // 0x14200d0ff: sub rsi, rax
    rsi = t176;

    // 0x14200d102: sub rsi, r8
    rsi = v7609;

    // 0x14200d108: mov r15, r10
    r15 = v7524;

    // 0x14200d111: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6514;

    // 0x14200d118: mov r10, rbx
    r10 = v7644;

    // 0x14200d11e: add rsi, r9
    rsi = t177;

    // 0x14200d121: sub rdi, r8
    rdi = v7579;

    // 0x14200d124: add r10, rdi
    r10 = t178;

    // 0x14200d130: mov r9, rbx
    r9 = v7644;

    // 0x14200d133: shr r9, cl
    r9 = v7696;

    // 0x14200d136: add r9, rdi
    r9 = t179;

    // 0x14200d139: mov r13, qword ptr [rbp - 0x18]
    r13 = v6450;

    // 0x14200d13d: mov rcx, r13
    rcx = v7713;

    // 0x14200d144: sub r10, rcx
    r10 = v7671;

    // 0x14200d147: mov r15, qword ptr [rbp - 0x20]
    r15 = v6705;

    // 0x14200d14f: sub r9, rcx
    r9 = v7705;

    // 0x14200d152: add rcx, r10
    rcx = v7731;

    // 0x14200d155: sub r9, r10
    r9 = v7735;

    // 0x14200d158: add rax, rdx
    rax = t180;

    // 0x14200d15b: add rax, r8
    rax = v7759;

    // 0x14200d15e: sub rsi, rcx
    rsi = v7655;

    // 0x14200d161: add rax, rcx
    rax = v7767;

    // 0x14200d164: mov rcx, rsi
    rcx = v7775;

    // 0x14200d167: mov r12, qword ptr [rbp - 0x58]
    r12 = v6872;

    // 0x14200d16f: sub r9, rcx
    r9 = v7751;

    // 0x14200d172: sub rsi, rcx
    rsi = v7775;

    // 0x14200d175: add rax, rcx
    rax = v7783;

    // 0x14200d178: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7266;

    // 0x14200d180: sub rsi, r9
    rsi = v7807;

    // 0x14200d183: add rax, r9
    rax = v7815;

    // 0x14200d190: add rcx, rax
    rcx = t181;

    // 0x14200d197: add rcx, rsi
    rcx = v7847;

    // 0x14200d1ab: mov r8, r11
    r8 = v7535;

    // 0x14200d1ae: and rax, r11
    rax = t182;

    // 0x14200d1b1: add rax, rax
    rax = t183;

    // 0x14200d1be: lea rcx, [r11 + rdx]
    rcx = t184;

    // 0x14200d1c2: mov rdi, rcx
    rdi = v7899;

    // 0x14200d1c5: sub rcx, rax
    rcx = t185;

    // 0x14200d1d2: and rdi, rsi
    rdi = t186;

    // 0x14200d1d5: mov rax, r11
    rax = v7535;

    // 0x14200d1d8: shr rax, 0x26
    rax = t187;

    // 0x14200d1dc: shr r8, 0x25
    r8 = t188;

    // 0x14200d1e0: and r8d, 0x34896cb
    r8 = t189;

    // 0x14200d1ea: adc eax, 0
    rax = t190;

    // 0x14200d1ed: and rcx, rsi
    rcx = t191;

    // 0x14200d1f3: sbb eax, r8d
    rax = t192;

    // 0x14200d1f6: add eax, 0x3a44b65
    rax = t193;

    // 0x14200d1fb: shl rax, 0x26
    rax = t194;

    // 0x14200d1ff: or rax, rcx
    rax = t195;

    // 0x14200d202: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x14200d212: mov cl, byte ptr [rbp - 0xa8]
    rcx = t196;

    // 0x14200d218: or cl, dl
    rcx = t197;

    // 0x14200d229: mov r9, r12
    r9 = v7793;

    // 0x14200d22c: or r9, r10
    r9 = v8045;

    // 0x14200d22f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2982;

    // 0x14200d236: sub rdi, rax
    rdi = t198;

    // 0x14200d239: mov rcx, r9
    rcx = v8054;

    // 0x14200d23c: imul rcx, rdi
    rcx = v8063;

    // 0x14200d240: mov r14, qword ptr [rbp - 0x48]
    r14 = v3008;

    // 0x14200d244: sub r14, rax
    r14 = t199;

    // 0x14200d247: mov rdx, r14
    rdx = v8079;

    // 0x14200d24a: sub rdx, rcx
    rdx = t200;

    // 0x14200d24d: sub rdi, rcx
    rdi = t201;

    // 0x14200d250: add rcx, rax
    rcx = t202;

    // 0x14200d253: mov r8, rbx
    r8 = v7823;

    // 0x14200d25a: add rcx, rdx
    rcx = v8105;

    // 0x14200d25d: sub rdi, rdx
    rdi = v8097;

    // 0x14200d260: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7356;

    // 0x14200d268: add rdi, rcx
    rdi = v8119;

    // 0x14200d27f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2995;

    // 0x14200d296: mov r11, rbx
    r11 = v8135;

    // 0x14200d299: or r11, r8
    r11 = v8113;

    // 0x14200d29c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5500;

    // 0x14200d2a0: or rdi, r15
    rdi = v8198;

    // 0x14200d2a3: or rdi, qword ptr [rbp - 0x30]
    rdi = v8200;

    // 0x14200d2a7: or rdi, r11
    rdi = v8207;

    // 0x14200d2aa: or rdi, r12
    rdi = v8214;

    // 0x14200d2ad: or rdi, r13
    rdi = v8221;

    // 0x14200d2b0: imul rdi, rdx
    rdi = t203;

    // 0x14200d2c1: add rdx, rdi
    rdx = t204;

    // 0x14200d2c8: or r11, r12
    r11 = v7793;

    // 0x14200d2d2: or r10, r11
    r10 = v8045;

    // 0x14200d2d5: imul r14, r10
    r14 = v8079;

    // 0x14200d2d9: add r14, rax
    r14 = t205;

    // 0x14200d2e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3021;

    // 0x14200d2e7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x14200d2eb: sub rax, rcx
    rax = t206;

    // 0x14200d2ee: imul rax, r10
    rax = v8320;

    // 0x14200d2f2: add rax, rcx
    rax = t207;

    // 0x14200d2fc: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6514;

    // 0x14200d303: mov rax, r13
    rax = v8351;

    // 0x14200d338: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3090;

    // 0x14200d33c: or eax, ecx
    rax = t208;

    // 0x14200d33e: lea r8d, [rcx + r13]
    r8 = t209;

    // 0x14200d342: mov rsi, rcx
    rsi = v8454;

    // 0x14200d345: mov edx, r8d
    rdx = t209;

    // 0x14200d348: sub r8d, eax
    r8 = t210;

    // 0x14200d34b: mov r12, qword ptr [rbp - 0x118]
    r12 = v3047;

    // 0x14200d352: sub r12, rbx
    r12 = t211;

    // 0x14200d355: imul r9, r12
    r9 = v8482;

    // 0x14200d35d: add rbx, r9
    rbx = t212;

    // 0x14200d365: mov edi, esi
    rdi = t213;

    // 0x14200d367: and edi, ecx
    rdi = t214;

    // 0x14200d369: and edx, ecx
    rdx = t215;

    // 0x14200d36b: and r8d, ecx
    r8 = t216;

    // 0x14200d36e: mov r9, r13
    r9 = v8351;

    // 0x14200d375: mov r10, rsi
    r10 = v8467;

    // 0x14200d378: mov rax, rsi
    rax = v8467;

    // 0x14200d37b: shr r10, 0x1a
    r10 = t217;

    // 0x14200d37f: mov r11d, r10d
    r11 = t218;

    // 0x14200d382: and r11d, ecx
    r11 = t219;

    // 0x14200d385: lea r14d, [r9 + r10]
    r14 = t220;

    // 0x14200d389: or r10d, r9d
    r10 = t221;

    // 0x14200d390: seta sil
    rsi = t222;

    // 0x14200d39a: seta r15b
    r15 = t223;

    // 0x14200d39e: add r14d, esi
    r14 = t224;

    // 0x14200d3a1: mov edx, r14d
    rdx = t224;

    // 0x14200d3a4: and edx, ecx
    rdx = t225;

    // 0x14200d3a6: sub r14d, r10d
    r14 = t226;

    // 0x14200d3a9: sub r14d, r15d
    r14 = t227;

    // 0x14200d3ac: and ecx, r14d
    rcx = t228;

    // 0x14200d3af: shl r14, 0x1a
    r14 = t229;

    // 0x14200d3b3: or r8, r14
    r8 = t230;

    // 0x14200d3b6: mov rdi, rax
    rdi = v8553;

    // 0x14200d3b9: shr rdi, 0x34
    rdi = t231;

    // 0x14200d3c4: or r14d, edi
    r14 = t232;

    // 0x14200d3cc: seta al
    rax = t233;

    // 0x14200d3cf: add r9d, esi
    r9 = t234;

    // 0x14200d3dc: sete r11b
    r11 = t235;

    // 0x14200d3e0: and r11d, esi
    r11 = t236;

    // 0x14200d3e3: or r11d, eax
    r11 = t237;

    // 0x14200d3ea: mov r9, qword ptr [rbp - 0x110]
    r9 = v2673;

    // 0x14200d3f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7503;

    // 0x14200d3f8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7859;

    // 0x14200d403: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8141;

    // 0x14200d40e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8249;

    // 0x14200d416: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8297;

    // 0x14200d41e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8332;

    // 0x14200d42c: seta al
    rax = t238;

    // 0x14200d42f: add r10d, r15d
    r10 = t239;

    // 0x14200d432: neg r10d
    r10 = t240;

    // 0x14200d43e: sete cl
    rcx = t241;

    // 0x14200d441: and ecx, r15d
    rcx = t242;

    // 0x14200d444: or ecx, eax
    rcx = t243;

    // 0x14200d446: add ecx, r14d
    rcx = t244;

    // 0x14200d449: add r13d, edi
    r13 = t245;

    // 0x14200d44c: add r13d, r11d
    r13 = t246;

    // 0x14200d44f: sub r13d, ecx
    r13 = t247;

    // 0x14200d45c: and rax, r8
    rax = t248;

    // 0x14200d45f: shl r13, 0x34
    r13 = t249;

    // 0x14200d463: or rax, r13
    rax = t250;

    // 0x14200d466: sub r12, qword ptr [rbp - 0x60]
    r12 = t251;

    // 0x14200d485: mov r11, qword ptr [rbp - 0x18]
    r11 = v6450;

    // 0x14200d489: mov rcx, r11
    rcx = v8994;

    // 0x14200d48c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3090;

    // 0x14200d4a2: mov rsi, rdx
    rsi = v9006;

    // 0x14200d4a5: sub rsi, r8
    rsi = t252;

    // 0x14200d4a8: add rdi, rsi
    rdi = t253;

    // 0x14200d4ab: mov r14, qword ptr [rbp - 0x20]
    r14 = v6705;

    // 0x14200d4b3: sub rsi, rdi
    rsi = v9012;

    // 0x14200d4b6: add rsi, rax
    rsi = t254;

    // 0x14200d4b9: sub rax, rbx
    rax = t255;

    // 0x14200d4bc: mov r13, qword ptr [rbp - 0x10]
    r13 = v7266;

    // 0x14200d4c4: add rbx, rax
    rbx = v8505;

    // 0x14200d4c7: sub r12, rax
    r12 = v8967;

    // 0x14200d4ca: mov r15, qword ptr [rbp - 0x50]
    r15 = v7356;

    // 0x14200d4d2: add r12, rbx
    r12 = v9064;

    // 0x14200d4d5: mov rbx, r9
    rbx = v8776;

    // 0x14200d4e9: mov r8, qword ptr [rbp - 0x68]
    r8 = v3060;

    // 0x14200d4f1: mov r10, qword ptr [rbp - 0x100]
    r10 = v4589;

    // 0x14200d4fb: imul rax, qword ptr [rbp - 0x38]
    rax = t256;

    // 0x14200d500: add r10, rax
    r10 = t257;

    // 0x14200d503: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5261;

    // 0x14200d50a: sub r9, rax
    r9 = t258;

    // 0x14200d51b: sub rax, r10
    rax = t259;

    // 0x14200d523: sub r8, r10
    r8 = t259;

    // 0x14200d526: add r10, rax
    r10 = v9129;

    // 0x14200d529: sub r8, rax
    r8 = v9165;

    // 0x14200d52c: sub r9, rax
    r9 = v9139;

    // 0x14200d52f: mov rax, r11
    rax = v8994;

    // 0x14200d536: add r10, rax
    r10 = v9173;

    // 0x14200d539: sub r9, rax
    r9 = v9189;

    // 0x14200d53c: sub r8, rax
    r8 = v9181;

    // 0x14200d543: add r10, r9
    r10 = v9203;

    // 0x14200d546: sub r8, r9
    r8 = v9219;

    // 0x14200d549: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8268;

    // 0x14200d554: add r8, r10
    r8 = v9231;

    // 0x14200d56c: add rax, qword ptr [rbp - 0x78]
    rax = v3090;

    // 0x14200d570: sub rdx, rdi
    rdx = v9006;

    // 0x14200d573: add rax, rdi
    rax = v9278;

    // 0x14200d576: mov rcx, rdx
    rcx = v9286;

    // 0x14200d579: mov r10, qword ptr [rbp - 0x58]
    r10 = v6872;

    // 0x14200d581: sub rsi, rcx
    rsi = v9042;

    // 0x14200d584: sub rdx, rcx
    rdx = v9286;

    // 0x14200d587: add rax, rcx
    rax = v9294;

    // 0x14200d58e: sub rdx, rsi
    rdx = v9318;

    // 0x14200d591: add rax, rsi
    rax = v9326;

    // 0x14200d598: add rax, rdx
    rax = v9346;

    // 0x14200d5b0: mov r8, qword ptr [rbp - 0x128]
    r8 = v3103;

    // 0x14200d5b7: imul rdx, r8
    rdx = t260;

    // 0x14200d5c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5676;

    // 0x14200d5d1: or rdi, qword ptr [rbp - 0x120]
    rdi = v3696;

    // 0x14200d5d8: or rdi, r11
    rdi = v9413;

    // 0x14200d5db: mov rsi, rdi
    rsi = v9420;

    // 0x14200d5de: mov r9, rdi
    r9 = v9420;

    // 0x14200d5e1: imul rsi, r8
    rsi = v9381;

    // 0x14200d5ef: mov rcx, rsi
    rcx = v9431;

    // 0x14200d5f2: imul rcx, rdi
    rcx = t261;

    // 0x14200d5f6: add rcx, rdx
    rcx = t262;

    // 0x14200d5f9: imul rsi, rax
    rsi = t263;

    // 0x14200d601: imul rax, r8
    rax = t264;

    // 0x14200d605: imul r8, rdi
    r8 = t265;

    // 0x14200d609: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3116;

    // 0x14200d610: add rax, rdx
    rax = t266;

    // 0x14200d613: add rax, rsi
    rax = t267;

    // 0x14200d616: add r8, rsi
    r8 = t268;

    // 0x14200d619: mov rsi, r8
    rsi = v9483;

    // 0x14200d61c: mov r12, qword ptr [rbp - 0x20]
    r12 = v6705;

    // 0x14200d624: add rcx, rax
    rcx = v9443;

    // 0x14200d627: sub rsi, rax
    rsi = v9491;

    // 0x14200d62e: add rsi, rcx
    rsi = v9499;

    // 0x14200d651: mov rcx, rdx
    rcx = v9465;

    // 0x14200d654: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5731;

    // 0x14200d65b: sub rcx, rdx
    rcx = t269;

    // 0x14200d664: imul rax, rcx
    rax = v9574;

    // 0x14200d668: add rax, rdx
    rax = t270;

    // 0x14200d67c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x14200d686: mov r9, qword ptr [rbp - 0x30]
    r9 = v5796;

    // 0x14200d69b: sub rdx, rax
    rdx = v9621;

    // 0x14200d6ab: add rsi, qword ptr [rbp - 0xe0]
    rsi = t271;

    // 0x14200d6b6: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6903;

    // 0x14200d6c0: sub rdi, rsi
    rdi = v9679;

    // 0x14200d6c3: mov r8, rdi
    r8 = v9687;

    // 0x14200d6d3: add rdx, qword ptr [rbp - 0x98]
    rdx = t272;

    // 0x14200d6de: sub rdx, rsi
    rdx = v9707;

    // 0x14200d6e1: sub rdx, rdi
    rdx = v9719;

    // 0x14200d6ee: add r8, rdx
    r8 = t273;

    // 0x14200d6f1: add rsi, rax
    rsi = v9633;

    // 0x14200d6f4: add rsi, rdi
    rsi = v9715;

    // 0x14200d701: add rax, rsi
    rax = v9761;

    // 0x14200d708: add rax, r8
    rax = v9763;

    // 0x14200d712: add rcx, qword ptr [rbp - 0x108]
    rcx = t274;

    // 0x14200d72a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5500;

    // 0x14200d72e: imul rax, rdx
    rax = t275;

    // 0x14200d73c: imul rcx, rdx
    rcx = t276;

    // 0x14200d74a: lea rsi, [rcx + rdx]
    rsi = t277;

    // 0x14200d752: sub rcx, rsi
    rcx = v9823;

    // 0x14200d75f: lea rdi, [rcx + r9]
    rdi = t278;

    // 0x14200d767: sub rcx, rdi
    rcx = v9835;

    // 0x14200d774: add r8, rcx
    r8 = t279;

    // 0x14200d77b: sub rcx, r8
    rcx = v9851;

    // 0x14200d77e: add rdx, rcx
    rdx = t280;

    // 0x14200d785: sub rcx, rdx
    rcx = v9873;

    // 0x14200d792: add r10, rcx
    r10 = t281;

    // 0x14200d79a: sub rcx, r10
    rcx = v9893;

    // 0x14200d79d: add rcx, r9
    rcx = t282;

    // 0x14200d7a4: add rax, qword ptr [rbp - 0x70]
    rax = t283;

    // 0x14200d7a8: add rax, rsi
    rax = v9935;

    // 0x14200d7ab: add rax, rdi
    rax = v9943;

    // 0x14200d7ae: add rax, r8
    rax = v9951;

    // 0x14200d7b1: add rax, rdx
    rax = v9959;

    // 0x14200d7b4: add rax, r10
    rax = v9967;

    // 0x14200d7b7: add rax, rcx
    rax = v9975;

    // 0x14200d7c4: add rcx, rax
    rcx = t284;

    // 0x14200d7c7: add rcx, qword ptr [rbp - 0x28]
    rcx = t285;

    // 0x14200d7cb: mov r12, rbx
    r12 = v9094;

    // 0x14200d7d5: pop rbp
    rbp = v2057;

    // 0x140491d86: mov rsp, r12
    rsp = v10009;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8791;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8804;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8817;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8830;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8843;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9086;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9253;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9358;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9519;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9600;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140491d96: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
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
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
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

    // 0x1403c2a1e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423eafac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423eafbd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14200c178: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14200c187: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xa0;
    *(uint8_t*)0x7fff001fed66 = 0x5f;
    *(uint8_t*)0x7fff001fed65 = 0x28;
    *(uint8_t*)0x7fff001fed64 = 0xe9;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xef;
    *(uint8_t*)0x7fff001fed61 = 0x6f;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14200c193: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x14200c1db: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x68377e601d5757e9;

    // 0x14200c1de: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14200c1ee: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x68377e601d5757ea;

    // 0x14200c1f8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x14200c208: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8397131ba617f40e;

    // 0x14200c20f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x14200c21d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8397131ba617f40d;

    // 0x14200c23e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t377;
    *(uint8_t*)0x7fff001fed76 = t378;
    *(uint8_t*)0x7fff001fed75 = t379;
    *(uint8_t*)0x7fff001fed74 = t380;
    *(uint8_t*)0x7fff001fed73 = t381;
    *(uint8_t*)0x7fff001fed72 = t382;
    *(uint8_t*)0x7fff001fed71 = t383;
    *(uint64_t*)0x7fff001fed70 = v2982;

    // 0x14200c24a: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x14200c256: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t384;
    *(uint8_t*)0x7fff001fedee = t385;
    *(uint8_t*)0x7fff001feded = t386;
    *(uint8_t*)0x7fff001fedec = t387;
    *(uint8_t*)0x7fff001fedeb = t388;
    *(uint8_t*)0x7fff001fedea = t389;
    *(uint8_t*)0x7fff001fede9 = t390;
    *(uint64_t*)0x7fff001fede8 = v3008;

    // 0x14200c262: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t395;
    *(uint8_t*)0x7fff001fed7a = t396;
    *(uint8_t*)0x7fff001fed79 = t397;
    *(uint64_t*)0x7fff001fed78 = v3021;

    // 0x14200c271: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3034;

    // 0x14200c27d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t398;
    *(uint8_t*)0x7fff001fed1e = t399;
    *(uint8_t*)0x7fff001fed1d = t400;
    *(uint8_t*)0x7fff001fed1c = t401;
    *(uint8_t*)0x7fff001fed1b = t402;
    *(uint8_t*)0x7fff001fed1a = t403;
    *(uint8_t*)0x7fff001fed19 = t404;
    *(uint64_t*)0x7fff001fed18 = v3047;

    // 0x14200c28c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3060;

    // 0x14200c2a8: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t405;
    *(uint8_t*)0x7fff001fedde = t406;
    *(uint8_t*)0x7fff001feddd = t407;
    *(uint8_t*)0x7fff001feddc = t408;
    *(uint8_t*)0x7fff001feddb = t409;
    *(uint8_t*)0x7fff001fedda = t410;
    *(uint8_t*)0x7fff001fedd9 = t411;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x14200c2b4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t412;
    *(uint8_t*)0x7fff001fedbe = t413;
    *(uint8_t*)0x7fff001fedbd = t414;
    *(uint8_t*)0x7fff001fedbc = t415;
    *(uint8_t*)0x7fff001fedbb = t416;
    *(uint8_t*)0x7fff001fedba = t417;
    *(uint8_t*)0x7fff001fedb9 = t418;
    *(uint64_t*)0x7fff001fedb8 = v3090;

    // 0x14200c2c0: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t419;
    *(uint8_t*)0x7fff001fed0e = t420;
    *(uint8_t*)0x7fff001fed0d = t421;
    *(uint8_t*)0x7fff001fed0c = t422;
    *(uint8_t*)0x7fff001fed0b = t423;
    *(uint8_t*)0x7fff001fed0a = t424;
    *(uint8_t*)0x7fff001fed09 = t425;
    *(uint64_t*)0x7fff001fed08 = v3103;

    // 0x14200c2cf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t426;
    *(uint8_t*)0x7fff001fed06 = t427;
    *(uint8_t*)0x7fff001fed05 = t428;
    *(uint8_t*)0x7fff001fed04 = t429;
    *(uint8_t*)0x7fff001fed03 = t430;
    *(uint8_t*)0x7fff001fed02 = t431;
    *(uint8_t*)0x7fff001fed01 = t432;
    *(uint64_t*)0x7fff001fed00 = v3116;

    // 0x14200c2e0: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fecff = t433;
    *(uint8_t*)0x7fff001fecfe = t434;
    *(uint8_t*)0x7fff001fecfd = t435;
    *(uint8_t*)0x7fff001fecfc = t436;
    *(uint8_t*)0x7fff001fecfb = t437;
    *(uint8_t*)0x7fff001fecfa = t438;
    *(uint8_t*)0x7fff001fecf9 = t439;
    *(uint64_t*)0x7fff001fecf8 = v3075;

    // 0x14200c318: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001fecff = t384;
    *(uint8_t*)0x7fff001fecfe = t385;
    *(uint8_t*)0x7fff001fecfd = t386;
    *(uint8_t*)0x7fff001fecfc = t387;
    *(uint8_t*)0x7fff001fecfb = t388;
    *(uint8_t*)0x7fff001fecfa = t389;
    *(uint8_t*)0x7fff001fecf9 = t390;
    *(uint64_t*)0x7fff001fecf8 = v3008;

    // 0x14200c350: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fecff = t440;
    *(uint8_t*)0x7fff001fecfe = t441;
    *(uint8_t*)0x7fff001fecfd = t442;
    *(uint8_t*)0x7fff001fecfc = t443;
    *(uint8_t*)0x7fff001fecfb = t444;
    *(uint8_t*)0x7fff001fecfa = t445;
    *(uint8_t*)0x7fff001fecf9 = t446;
    *(uint64_t*)0x7fff001fecf8 = v3073;

    // 0x14200c388: mov qword ptr [rsi + rax], r15
    *(uint64_t*)0x7fff001fecf8 = v2995;

    // 0x14200c3c0: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001fecff = t391;
    *(uint8_t*)0x7fff001fecfe = t392;
    *(uint8_t*)0x7fff001fecfd = t393;
    *(uint8_t*)0x7fff001fecfc = t394;
    *(uint8_t*)0x7fff001fecfb = t395;
    *(uint8_t*)0x7fff001fecfa = t396;
    *(uint8_t*)0x7fff001fecf9 = t397;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x14200c3f8: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v3103;

    // 0x14200c430: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fecff = t405;
    *(uint8_t*)0x7fff001fecfe = t406;
    *(uint8_t*)0x7fff001fecfd = t407;
    *(uint8_t*)0x7fff001fecfc = t408;
    *(uint8_t*)0x7fff001fecfb = t409;
    *(uint8_t*)0x7fff001fecfa = t410;
    *(uint8_t*)0x7fff001fecf9 = t411;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x14200c46c: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fecff = t447;
    *(uint8_t*)0x7fff001fecfe = t448;
    *(uint8_t*)0x7fff001fecfd = t449;
    *(uint8_t*)0x7fff001fecfc = t450;
    *(uint8_t*)0x7fff001fecfb = t451;
    *(uint8_t*)0x7fff001fecfa = t452;
    *(uint8_t*)0x7fff001fecf9 = t453;
    *(uint64_t*)0x7fff001fecf8 = v3565;

    // 0x14200c4a4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3621;

    // 0x14200c4c5: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fecf8 = v3651;

    // 0x14200c4e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf84ee1a7b3c805b1;

    // 0x14200c4e8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3696;

    // 0x14200c4fb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf84ee1a7b3c805b2;

    // 0x14200c4fe: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x30;
    *(uint8_t*)0x7fff001fedf6 = 0x3b;
    *(uint8_t*)0x7fff001fedf5 = 0x2b;
    *(uint8_t*)0x7fff001fedf4 = 0xfd;
    *(uint8_t*)0x7fff001fedf3 = 0x3b;
    *(uint8_t*)0x7fff001fedf2 = 0x29;
    *(uint8_t*)0x7fff001fedf1 = 0x17;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x14200c508: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3737;

    // 0x14200c52d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x14200c56d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3888;

    // 0x14200c59c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3947;

    // 0x14200c5b4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14200c618: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200c61f: cmp eax, edi
    *(bytes<0>*)<sym> = 0x56a1e;

    // 0x14200c688: cmp qword ptr [rbp - 0x18], r11
    *(bytes<0>*)<sym> = v3947;

    // 0x14200c690: cmp r12, r11
    *(bytes<0>*)<sym> = v4011;

    // 0x14200c6a5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200c6bc: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x1875a;

    // 0x14200c6f4: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfffc3730;

    // 0x14200c70c: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200c781: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4674;

    // 0x14200c83b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4888;

    // 0x14200c897: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4987;

    // 0x14200c97f: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x8f;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x40;
    *(uint8_t*)0x7fff001fed34 = 0x30;
    *(uint8_t*)0x7fff001fed33 = 0xeb;
    *(uint8_t*)0x7fff001fed32 = 0x45;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v4589;

    // 0x14200c989: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xf3;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x6;
    *(uint8_t*)0x7fff001fed84 = 0x15;
    *(uint8_t*)0x7fff001fed83 = 0xd4;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x61;
    *(uint64_t*)0x7fff001fed80 = v5261;

    // 0x14200c9ab: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5304;

    // 0x14200c9b5: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v5319;

    // 0x14200ca04: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x8f;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x30;
    *(uint8_t*)0x7fff001ff00b = 0xeb;
    *(uint8_t*)0x7fff001ff00a = 0x45;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v5284;

    // 0x14200ca1e: cmp r14, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14200ca51: and r14d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x14200ca54: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t463;
    *(uint8_t*)0x7fff001fedfe = t464;
    *(uint8_t*)0x7fff001fedfd = t465;
    *(uint8_t*)0x7fff001fedfc = t466;
    *(uint8_t*)0x7fff001fedfb = t467;
    *(uint8_t*)0x7fff001fedfa = t468;
    *(uint8_t*)0x7fff001fedf9 = t469;
    *(uint64_t*)0x7fff001fedf8 = v5500;

    // 0x14200cae3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5676;

    // 0x14200cb31: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x48;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xcd;
    *(uint8_t*)0x7fff001fed4c = 0x3d;
    *(uint8_t*)0x7fff001fed4b = 0xbb;
    *(uint8_t*)0x7fff001fed4a = 0xcb;
    *(uint8_t*)0x7fff001fed49 = 0x2a;
    *(uint64_t*)0x7fff001fed48 = v5760;

    // 0x14200cb46: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5796;

    // 0x14200cb8c: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t470;

    // 0x14200cb8f: and ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x14200cb97: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x7d;
    *(uint8_t*)0x7fff001fed46 = 0xb8;
    *(uint8_t*)0x7fff001fed45 = 0xc7;
    *(uint8_t*)0x7fff001fed44 = 0x37;
    *(uint8_t*)0x7fff001fed43 = 0x4b;
    *(uint8_t*)0x7fff001fed42 = 0xf5;
    *(uint8_t*)0x7fff001fed41 = 0x9f;
    *(uint64_t*)0x7fff001fed40 = v5731;

    // 0x14200cbb0: cmp r9d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x14200cbb7: add r8d, edi
    *(bytes<0>*)<sym> = t473;

    // 0x14200cbba: add r10d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x14200cbbd: and edx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x14200cbd2: add eax, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x14200cbd8: cmp ebx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x14200cbe0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t478;

    // 0x14200cbea: and edx, edi
    *(bytes<0>*)<sym> = t479;

    // 0x14200cbec: or edx, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x14200cbef: add edx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x14200cc60: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v6188;

    // 0x14200cd33: cmp r9, rax
    *(bytes<0>*)<sym> = t489;

    // 0x14200cd46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6450;

    // 0x14200ce05: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6657;

    // 0x14200ce1d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6705;

    // 0x14200ce3b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x7d;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0xc7;
    *(uint8_t*)0x7fff001fed6c = 0x37;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0xf5;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v6514;

    // 0x14200ce73: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5ae70abb2743610f;

    // 0x14200ceaa: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6872;

    // 0x14200ceb8: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfb;
    *(uint8_t*)0x7fff001fed5e = 0xa2;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0x5;
    *(uint8_t*)0x7fff001fed5b = 0x73;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0x39;
    *(uint64_t*)0x7fff001fed58 = v6903;

    // 0x14200cee0: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6961;

    // 0x14200cfef: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7266;

    // 0x14200d038: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001fecff = 0x83;
    *(uint8_t*)0x7fff001fecfe = 0xc8;
    *(uint8_t*)0x7fff001fecfd = 0x37;
    *(uint8_t*)0x7fff001fecfc = 0xc8;
    *(uint8_t*)0x7fff001fecfb = 0xf6;
    *(uint8_t*)0x7fff001fecfa = 0x9d;
    *(uint8_t*)0x7fff001fecf9 = 0xa3;
    *(uint64_t*)0x7fff001fecf8 = v7341;

    // 0x14200d048: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v7374;

    // 0x14200d097: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7356;

    // 0x14200d09e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t497;
    *(uint8_t*)0x7fff001fee0e = t498;
    *(uint8_t*)0x7fff001fee0d = t499;
    *(uint8_t*)0x7fff001fee0c = t500;
    *(uint8_t*)0x7fff001fee0b = t501;
    *(uint8_t*)0x7fff001fee0a = t502;
    *(uint8_t*)0x7fff001fee09 = t503;
    *(uint64_t*)0x7fff001fee08 = v7503;

    // 0x14200d19a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v7859;

    // 0x14200d1e0: and r8d, 0x34896cb
    *(bytes<0>*)<sym> = t511;

    // 0x14200d1e7: cmp rdi, rdx
    *(bytes<0>*)<sym> = t512;

    // 0x14200d1ea: adc eax, 0
    *(bytes<0>*)<sym> = t513;

    // 0x14200d1f0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t514;

    // 0x14200d1f3: sbb eax, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x14200d1f6: add eax, 0x3a44b65
    *(bytes<0>*)<sym> = t516;

    // 0x14200d21e: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8032;

    // 0x14200d26b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t517;
    *(uint8_t*)0x7fff001fed76 = t518;
    *(uint8_t*)0x7fff001fed75 = t519;
    *(uint8_t*)0x7fff001fed74 = t520;
    *(uint8_t*)0x7fff001fed73 = t521;
    *(uint8_t*)0x7fff001fed72 = t522;
    *(uint8_t*)0x7fff001fed71 = t523;
    *(uint64_t*)0x7fff001fed70 = v8141;

    // 0x14200d2c4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t524;
    *(uint8_t*)0x7fff001fedb6 = t525;
    *(uint8_t*)0x7fff001fedb5 = t526;
    *(uint8_t*)0x7fff001fedb4 = t527;
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint64_t*)0x7fff001fedb0 = v8249;

    // 0x14200d2cb: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8268;

    // 0x14200d2dc: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v8297;

    // 0x14200d2f5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint8_t*)0x7fff001fed7b = t542;
    *(uint8_t*)0x7fff001fed7a = t543;
    *(uint8_t*)0x7fff001fed79 = t544;
    *(uint64_t*)0x7fff001fed78 = v8332;

    // 0x14200d31c: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffff74bf59fab;

    // 0x14200d327: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14200d33c: or eax, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x14200d33e: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t546;

    // 0x14200d348: sub r8d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14200d359: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v8490;

    // 0x14200d365: mov edi, esi
    *(bytes<0>*)<sym> = t555;

    // 0x14200d367: and edi, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x14200d369: and edx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x14200d36b: and r8d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x14200d37f: mov r11d, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x14200d382: and r11d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x14200d385: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t561;

    // 0x14200d389: or r10d, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x14200d38e: cmp edi, edx
    *(bytes<0>*)<sym> = t563;

    // 0x14200d397: cmp r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14200d39e: add r14d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x14200d3a4: and edx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x14200d3a6: sub r14d, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x14200d3a9: sub r14d, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x14200d3ac: and ecx, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x14200d3c4: or r14d, edi
    *(bytes<0>*)<sym> = t570;

    // 0x14200d3c9: cmp r11d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x14200d3cf: add r9d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x14200d3d5: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t573;

    // 0x14200d3e0: and r11d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x14200d3e3: or r11d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x14200d3e8: cmp ecx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x14200d3f5: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t577;
    *(uint8_t*)0x7fff001fee46 = t578;
    *(uint8_t*)0x7fff001fee45 = t579;
    *(uint8_t*)0x7fff001fee44 = t580;
    *(uint8_t*)0x7fff001fee43 = t581;
    *(uint8_t*)0x7fff001fee42 = t582;
    *(uint8_t*)0x7fff001fee41 = t583;
    *(uint64_t*)0x7fff001fee40 = v8778;

    // 0x14200d3ff: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
    *(uint64_t*)0x7fff001fee48 = v8791;

    // 0x14200d40a: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t591;
    *(uint8_t*)0x7fff001fee76 = t592;
    *(uint8_t*)0x7fff001fee75 = t593;
    *(uint8_t*)0x7fff001fee74 = t594;
    *(uint8_t*)0x7fff001fee73 = t595;
    *(uint8_t*)0x7fff001fee72 = t596;
    *(uint8_t*)0x7fff001fee71 = t597;
    *(uint64_t*)0x7fff001fee70 = v8804;

    // 0x14200d412: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t598;
    *(uint8_t*)0x7fff001fee8e = t599;
    *(uint8_t*)0x7fff001fee8d = t600;
    *(uint8_t*)0x7fff001fee8c = t601;
    *(uint8_t*)0x7fff001fee8b = t602;
    *(uint8_t*)0x7fff001fee8a = t603;
    *(uint8_t*)0x7fff001fee89 = t604;
    *(uint64_t*)0x7fff001fee88 = v8817;

    // 0x14200d41a: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
    *(uint64_t*)0x7fff001fee90 = v8830;

    // 0x14200d425: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t612;
    *(uint8_t*)0x7fff001feece = t613;
    *(uint8_t*)0x7fff001feecd = t614;
    *(uint8_t*)0x7fff001feecc = t615;
    *(uint8_t*)0x7fff001feecb = t616;
    *(uint8_t*)0x7fff001feeca = t617;
    *(uint8_t*)0x7fff001feec9 = t618;
    *(uint64_t*)0x7fff001feec8 = v8843;

    // 0x14200d42f: add r10d, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x14200d432: neg r10d
    *(bytes<0>*)<sym> = t620;

    // 0x14200d437: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t621;

    // 0x14200d441: and ecx, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x14200d444: or ecx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x14200d446: add ecx, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x14200d449: add r13d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x14200d44c: add r13d, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x14200d44f: sub r13d, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x14200d4d8: mov qword ptr [r9 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v9086;

    // 0x14200d557: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t635;
    *(uint8_t*)0x7fff001fef36 = t636;
    *(uint8_t*)0x7fff001fef35 = t637;
    *(uint8_t*)0x7fff001fef34 = t638;
    *(uint8_t*)0x7fff001fef33 = t639;
    *(uint8_t*)0x7fff001fef32 = t640;
    *(uint8_t*)0x7fff001fef31 = t641;
    *(uint64_t*)0x7fff001fef30 = v9253;

    // 0x14200d59b: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t642;
    *(uint8_t*)0x7fff001fef96 = t643;
    *(uint8_t*)0x7fff001fef95 = t644;
    *(uint8_t*)0x7fff001fef94 = t645;
    *(uint8_t*)0x7fff001fef93 = t646;
    *(uint8_t*)0x7fff001fef92 = t647;
    *(uint8_t*)0x7fff001fef91 = t648;
    *(uint64_t*)0x7fff001fef90 = v9358;

    // 0x14200d5bd: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v5760;

    // 0x14200d631: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t649;
    *(uint8_t*)0x7fff001fef9e = t650;
    *(uint8_t*)0x7fff001fef9d = t651;
    *(uint8_t*)0x7fff001fef9c = t652;
    *(uint8_t*)0x7fff001fef9b = t653;
    *(uint8_t*)0x7fff001fef9a = t654;
    *(uint8_t*)0x7fff001fef99 = t655;
    *(uint64_t*)0x7fff001fef98 = v9519;

    // 0x14200d66b: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v9600;

    // 0x14200d70b: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3b;
    *(uint8_t*)0x7fff001fefde = 0x55;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x67;
    *(uint8_t*)0x7fff001fefdb = 0xa2;
    *(uint8_t*)0x7fff001fefda = 0xe;
    *(uint8_t*)0x7fff001fefd9 = 0x2d;
    *(uint64_t*)0x7fff001fefd8 = v9775;

    // 0x14200d719: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t663;
    *(uint8_t*)0x7fff001fefe6 = t664;
    *(uint8_t*)0x7fff001fefe5 = t665;
    *(uint8_t*)0x7fff001fefe4 = t666;
    *(uint8_t*)0x7fff001fefe3 = t667;
    *(uint8_t*)0x7fff001fefe2 = t668;
    *(uint8_t*)0x7fff001fefe1 = t669;
    *(uint64_t*)0x7fff001fefe0 = v9794;

    // 0x140491d89: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x140491d8e;

    // 0x140491d96: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140491d9a;

    // 0x8f234030eb456a1e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t670;
    *(uint8_t*)0x8f234030eb456a1e = t670;

    // 0x8f234030eb456a20: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t671;
    *(uint8_t*)0x8f234030eb456a1e = t671;

    // 0x8f234030eb456a22: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t672;
    *(uint8_t*)0x8f234030eb456a1e = t672;

    // 0x8f234030eb456a24: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t673;
    *(uint8_t*)0x8f234030eb456a1e = t673;

    // 0x8f234030eb456a26: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t674;
    *(uint8_t*)0x8f234030eb456a1e = t674;

    // 0x8f234030eb456a28: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t675;
    *(uint8_t*)0x8f234030eb456a1e = t675;

    // 0x8f234030eb456a2a: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t676;
    *(uint8_t*)0x8f234030eb456a1e = t676;

    // 0x8f234030eb456a2c: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t677;
    *(uint8_t*)0x8f234030eb456a1e = t677;

    // 0x8f234030eb456a2e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t678;
    *(uint8_t*)0x8f234030eb456a1e = t678;

    // 0x8f234030eb456a30: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t679;
    *(uint8_t*)0x8f234030eb456a1e = t679;

    // 0x8f234030eb456a32: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t680;
    *(uint8_t*)0x8f234030eb456a1e = t680;

    // 0x8f234030eb456a34: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t681;
    *(uint8_t*)0x8f234030eb456a1e = t681;

    // 0x8f234030eb456a36: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t682;
    *(uint8_t*)0x8f234030eb456a1e = t682;

    // 0x8f234030eb456a38: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t683;
    *(uint8_t*)0x8f234030eb456a1e = t683;

    // 0x8f234030eb456a3a: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t684;
    *(uint8_t*)0x8f234030eb456a1e = t684;

    // 0x8f234030eb456a3c: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t685;
    *(uint8_t*)0x8f234030eb456a1e = t685;

    // 0x8f234030eb456a3e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t686;
    *(uint8_t*)0x8f234030eb456a1e = t686;

    // 0x8f234030eb456a40: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t687;
    *(uint8_t*)0x8f234030eb456a1e = t687;

    // 0x8f234030eb456a42: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t688;
    *(uint8_t*)0x8f234030eb456a1e = t688;

    // 0x8f234030eb456a44: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t689;
    *(uint8_t*)0x8f234030eb456a1e = t689;

    // 0x8f234030eb456a46: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t690;
    *(uint8_t*)0x8f234030eb456a1e = t690;

    // 0x8f234030eb456a48: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t691;
    *(uint8_t*)0x8f234030eb456a1e = t691;

    // 0x8f234030eb456a4a: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t692;
    *(uint8_t*)0x8f234030eb456a1e = t692;

    // 0x8f234030eb456a4c: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t693;
    *(uint8_t*)0x8f234030eb456a1e = t693;

    // 0x8f234030eb456a4e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t694;
    *(uint8_t*)0x8f234030eb456a1e = t694;

    // 0x8f234030eb456a50: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t695;
    *(uint8_t*)0x8f234030eb456a1e = t695;

    // 0x8f234030eb456a52: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t696;
    *(uint8_t*)0x8f234030eb456a1e = t696;

    // 0x8f234030eb456a54: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t697;
    *(uint8_t*)0x8f234030eb456a1e = t697;

    // 0x8f234030eb456a56: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t698;
    *(uint8_t*)0x8f234030eb456a1e = t698;

    // 0x8f234030eb456a58: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t699;
    *(uint8_t*)0x8f234030eb456a1e = t699;

    // 0x8f234030eb456a5a: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t700;
    *(uint8_t*)0x8f234030eb456a1e = t700;

    // 0x8f234030eb456a5c: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t701;
    *(uint8_t*)0x8f234030eb456a1e = t701;

    // 0x8f234030eb456a5e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t702;
    *(uint8_t*)0x8f234030eb456a1e = t702;

    // 0x8f234030eb456a60: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t703;
    *(uint8_t*)0x8f234030eb456a1e = t703;

    // 0x8f234030eb456a62: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t704;
    *(uint8_t*)0x8f234030eb456a1e = t704;

    // 0x8f234030eb456a64: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t705;
    *(uint8_t*)0x8f234030eb456a1e = t705;

    // 0x8f234030eb456a66: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t706;
    *(uint8_t*)0x8f234030eb456a1e = t706;

    // 0x8f234030eb456a68: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t707;
    *(uint8_t*)0x8f234030eb456a1e = t707;

    // 0x8f234030eb456a6a: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t708;
    *(uint8_t*)0x8f234030eb456a1e = t708;

    // 0x8f234030eb456a6c: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t709;
    *(uint8_t*)0x8f234030eb456a1e = t709;

    // 0x8f234030eb456a6e: add byte ptr [rax], al
    *(uint8_t*)0x8f234030eb456a1e = t710;
    *(uint8_t*)0x8f234030eb456a1e = t710;
```
