# Devirtualized pseudocode — chain driver_140491d9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491d9a` |
| seed | `0xe1eb07d9bee6d7da` |
| insns_emulated | `4000` |
| expected_insns | `1384` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1334 |
| raw mem_writes | 6427 |
| stmts after lifting | 2807 |
| constant-only writes before fold | 1334 |
| constant-only writes after fold  | 1334 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 784 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259be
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
   t49 = (v5824 + v5649)
   t50 = (v5849 * v3077)
   t51 = zext<?>(v5872)
   t52 = zext<?>(v5875)
   t53 = (v5914 >> 0x19)
   t54 = concat(0x0, (((~(v5932) & ~(v5936)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5940)
   t56 = zext<?>(v5957)
   t57 = (v5949 << 0x19)
   t58 = (v5876 | v5965)
   t59 = (v5857 >> 0x32)
   t60 = zext<?>(v5995)
   t61 = concat(0x0, (((~(v6013) & ~(v6017)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v6033 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6037)
   t64 = zext<?>(v6045)
   t65 = zext<?>(v6053)
   t66 = (v6062 & v5972)
   t67 = (v6054 << 0x32)
   t68 = (v6064 | v6071)
   t69 = (v6087 ^ v6085)
   t70 = (v6089 * v6085)
   t71 = (v6100 >> 0x3c)
   t72 = (v6109 >> 0x20)
   t73 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
   t74 = (v6127 ^ v6125)
   t75 = (v6129 * v6125)
   t76 = (v6140 >> 0x3c)
   t77 = (v6149 >> 0x20)
   t78 = (v6151 >> (zext<64>(extract<7:0>(v6142)) & 0x3f))
   t79 = (v6118 ^ v6096)
   t80 = (v6165 * v6085)
   t81 = (v6158 ^ v6136)
   t82 = (v6176 * v6125)
   t83 = (v6183 ^ v6172)
   t84 = (v6205 - v5828)
   t85 = (v6217 ^ v6215)
   t86 = (v6219 * v6215)
   t87 = (v6230 >> 0x3c)
   t88 = (v6239 >> 0x20)
   t89 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
   t90 = (v6255 + v6207)
   t91 = (v6248 ^ v6226)
   t92 = (v6265 * v6215)
   t93 = (v6272 ^ v6172)
   t94 = (v6285 ^ v6283)
   t95 = (v6287 * v6283)
   t96 = (v6298 >> 0x3c)
   t97 = (v6307 >> 0x20)
   t98 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
   t99 = (v6323 ^ v6276)
  t100 = (v6316 ^ v6294)
  t101 = (v6332 * v6283)
  t102 = (v6339 ^ v6172)
  t103 = (v6350 ^ v6343)
  t104 = (v6352 | v6325)
  t105 = concat(0x0, ((v6364 == 1) ? 0x1 : 0x0))
  t106 = (v6078 ^ v6368)
  t107 = (v6370 * v6368)
  t108 = (v6381 >> 0x3c)
  t109 = (v6390 >> 0x20)
  t110 = (v6392 >> (zext<64>(extract<7:0>(v6383)) & 0x3f))
  t111 = (v6399 ^ v6377)
  t112 = (v6406 * v6368)
  t113 = (v6413 ^ v6172)
  t114 = concat(0x0, (0x1 & ((v6364 == 1) ? 0x1 : 0x0)))
  t115 = concat(0x0, ((v6441 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6448)
  t117 = zext<?>(v6451)
  t118 = (v6257 * v6459)
  t119 = (v5828 + v6659)
  t120 = (v6689 - v6674)
  t121 = -(v6674)
  t122 = (v6923 - v5828)
  t123 = (v6925 - v6676)
  t124 = (v6933 - v6720)
  t125 = (v6949 + v6941)
  t126 = (v6699 - v6963)
  t127 = (v6984 + v6976)
  t128 = (v6998 ^ v6994)
  t129 = (v7000 * v6994)
  t130 = (v7011 >> 0x3c)
  t131 = (v7020 >> 0x20)
  t132 = (v7022 >> (zext<64>(extract<7:0>(v7013)) & 0x3f))
  t133 = (v7029 ^ v7007)
  t134 = (v7045 ^ v7043)
  t135 = (v7047 * v7043)
  t136 = (v7058 >> 0x3c)
  t137 = (v7067 >> 0x20)
  t138 = (v7069 >> (zext<64>(extract<7:0>(v7060)) & 0x3f))
  t139 = (v7036 * v6994)
  t140 = (v7076 ^ v7054)
  t141 = (v7087 * v7043)
  t142 = (v7083 ^ v7094)
  t143 = (v7107 ^ v7105)
  t144 = (v7109 * v7105)
  t145 = (v7120 >> 0x3c)
  t146 = (v7129 >> 0x20)
  t147 = (v7131 >> (zext<64>(extract<7:0>(v7122)) & 0x3f))
  t148 = (v7145 ^ v7098)
  t149 = (v7138 ^ v7116)
  t150 = (v7154 * v7105)
  t151 = (v7161 ^ v7094)
  t152 = (v7172 ^ v7165)
  t153 = (v7174 | v7147)
  t154 = (v7190 ^ v7188)
  t155 = (v7192 * v7188)
  t156 = (v7203 >> 0x3c)
  t157 = (v7212 >> 0x20)
  t158 = (v7214 >> (zext<64>(extract<7:0>(v7205)) & 0x3f))
  t159 = (v7221 ^ v7199)
  t160 = (v7228 * v7188)
  t161 = (v7235 ^ v7094)
  t162 = (v7246 ^ v7239)
  t163 = (v7248 | v7181)
  t164 = concat(0x0, ((v7297 == 1) ? 0x1 : 0x0))
  t165 = (v6996 ^ v7303)
  t166 = (v7305 * v7303)
  t167 = (v7316 >> 0x3c)
  t168 = (v7325 >> 0x20)
  t169 = (v7327 >> (zext<64>(extract<7:0>(v7318)) & 0x3f))
  t170 = zext<?>(v7358)
  t171 = (v7334 ^ v7312)
  t172 = (v7366 * v7303)
  t173 = (v7373 ^ v7094)
  t174 = (v7377 - v5828)
  t175 = (v7395 - v7403)
  t176 = (v7405 - v6720)
  t177 = (v7421 - v7281)
  t178 = (v7437 + v7429)
  t179 = (v5828 + v2792)
  t180 = (v7447 + v7403)
  t181 = (v7455 + v6963)
  t182 = (v7463 + v7281)
  t183 = (v7479 + v7471)
  t184 = (v7439 * v7359)
  t185 = (v7481 + v7489)
  t186 = (v7536 * v7538)
  t187 = (v7540 + v7556)
  t188 = (v7564 * v5500)
  t189 = (v7576 * v7538)
  t190 = (v7556 - v7572)
  t191 = (v7578 + v7582)
  t192 = (v7602 - v7544)
  t193 = (v7604 - v7572)
  t194 = (v7612 - v7598)
  t195 = (v7620 + v7552)
  t196 = (v7582 - v7598)
  t197 = (v7718 * v7658)
  t198 = (v7674 - v7720)
  t199 = (v7708 - v7720)
  t200 = (v7720 + v7734)
  t201 = (v7738 - v7734)
  t202 = (v7572 + v7544)
  t203 = (v7762 + v7598)
  t204 = (v7658 - v7746)
  t205 = (v7770 + v7746)
  t206 = (v7810 - v7828)
  t207 = (v7818 + v7828)
  t208 = (v7848 + v7840)
  t209 = (v7832 * v7493)
  t210 = (v7850 + v7858)
  t211 = (v7881 & v7538)
  t212 = (v7885 + v7885)
  t213 = (v7538 + v7900)
  t214 = (v7902 - v7892)
  t215 = (v7904 & v7914)
  t216 = (v7923 >> 0x26)
  t217 = (v7883 >> 0x25)
  t218 = zext<?>(v7939)
  t219 = zext<?>(v7955)
  t220 = (v7906 & v7914)
  t221 = zext<?>(v7979)
  t222 = zext<?>(v7988)
  t223 = (v7989 << 0x26)
  t224 = (v7997 | v7964)
  t225 = concat(extract<63:8>(v7964), 0x0)
  t226 = concat(extract<63:8>(v7964), 0xa4)
  t227 = (v8064 - v8004)
  t228 = (v8080 - v8004)
  t229 = (v8108 + v8118)
  t230 = (v8100 - v8118)
  t231 = (v8130 * v8138)
  t232 = (v8140 + v8122)
  t233 = (v8192 | v8116)
  t234 = (v8201 | v7732)
  t235 = (v8203 | v5796)
  t236 = (v8210 | v8194)
  t237 = (v8224 | v7716)
  t238 = (v8231 * v8184)
  t239 = (v8244 + v8238)
  t240 = (v8082 * v8289)
  t241 = (v8296 + v8004)
  t242 = (v8319 - v8321)
  t243 = (v8323 * v8289)
  t244 = (v8331 + v8321)
  t245 = zext<?>(v8459)
  t246 = zext<?>(v8467)
  t247 = zext<?>(v8517)
  t248 = zext<?>(v8520)
  t249 = zext<?>(v8528)
  t250 = (v8552 >> 0x1a)
  t251 = zext<?>(v8563)
  t252 = zext<?>(v8566)
  t253 = zext<?>(v8574)
  t254 = zext<?>(v8577)
  t255 = concat(0x0, (((~(v8594) & ~(v8598)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8619)
  t258 = zext<?>(v8630)
  t259 = zext<?>(v8638)
  t260 = zext<?>(v8647)
  t261 = zext<?>(v8656)
  t262 = (v8648 << 0x1a)
  t263 = (v8678 >> 0x34)
  t264 = zext<?>(v8696)
  t265 = concat(0x0, (((~(v8713) & ~(v8717)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8721)
  t267 = concat(0x0, ((v8742 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v8746)
  t269 = zext<?>(v8754)
  t270 = concat(0x0, (((~(v8771) & ~(v8775)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v8859)
  t272 = zext<?>(v8868)
  t273 = concat(0x0, ((v8889 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8893)
  t275 = zext<?>(v8901)
  t276 = zext<?>(v8909)
  t277 = zext<?>(v8918)
  t278 = zext<?>(v8927)
  t279 = zext<?>(v8936)
  t280 = (v8945 & v8671)
  t281 = (v8937 << 0x34)
  t282 = (v8947 | v8954)
  t283 = (v8997 * v8999)
  t284 = (v9005 * v9001)
  t285 = (v9011 - v8999)
  t286 = (v8987 + v9013)
  t287 = (v9013 - v9031)
  t288 = (v9035 + v8961)
  t289 = (v8968 - v9061)
  t290 = (v9073 * v9081)
  t291 = (v9083 + v9065)
  t292 = (v9118 * v5500)
  t293 = (v9116 + v9126)
  t294 = (v9138 - v9126)
  t295 = -(v9130)
  t296 = (v9130 + v9162)
  t297 = (v9166 - v9162)
  t298 = (v9140 - v9162)
  t299 = (v9198 * v9182)
  t300 = (v9174 + v9200)
  t301 = (v9190 - v9200)
  t302 = (v9182 - v9200)
  t303 = (v9204 + v9228)
  t304 = (v9220 - v9228)
  t305 = (v9240 * v9248)
  t306 = (v9250 + v9232)
  t307 = (v9273 * v9001)
  t308 = (v9275 + v3090)
  t309 = (v9007 - v9031)
  t310 = (v9279 + v9031)
  t311 = (v9319 - v9335)
  t312 = (v9327 + v9335)
  t313 = (v9339 * v9081)
  t314 = (v9347 + v9355)
  t315 = (v9380 * v9382)
  t316 = (v9428 * v9382)
  t317 = (v9438 * v9436)
  t318 = (v9440 + v9384)
  t319 = (v9432 * v9378)
  t320 = (v9456 * v9382)
  t321 = (v9382 * v9436)
  t322 = (v9458 + v9466)
  t323 = (v9468 + v9452)
  t324 = (v9462 + v9452)
  t325 = (v9444 + v9496)
  t326 = (v9492 - v9496)
  t327 = (v9508 * v9248)
  t328 = (v9516 + v9500)
  t329 = zext<?>(v9539)
  t330 = concat(extract<63:8>(v9496), 0xa4)
  t331 = zext<?>(v9565)
  t332 = zext<?>(v9585)
  t333 = zext<?>(v9593)
  t334 = (v9594 * v9577)
  t335 = (v9662 + v6187)
  t336 = (v9670 * v8995)
  t337 = (v9684 - v9678)
  t338 = (v9702 + v9700)
  t339 = (v9652 + v7377)
  t340 = (v9712 - v9678)
  t341 = (v9740 + v9732)
  t342 = (v9678 + v9638)
  t343 = (v9766 + v9758)
  t344 = (v9742 * v9081)
  t345 = (v9768 + v9776)
  t346 = (v9644 + v5319)
  t347 = (v9818 * v9820)
  t348 = (v9826 * v9820)
  t349 = (v9828 + v9832)
  t350 = (v9828 - v9836)
  t351 = (v9840 + v9848)
  t352 = (v9850 * v8995)
  t353 = (v9840 - v9852)
  t354 = (v9864 + v9856)
  t355 = (v9856 - v9874)
  t356 = (v9832 + v9878)
  t357 = (v9906 + v9898)
  t358 = (v9898 - v9916)
  t359 = (v9920 + v9848)
  t360 = (v9928 * v9081)
  t361 = (v9822 + v3034)
  t362 = (v9940 + v9836)
  t363 = (v9948 + v9852)
  t364 = (v9956 + v9874)
  t365 = (v9972 + v9916)
  t366 = (v9980 + v9936)
  t367 = (v9996 + v9988)
  t368 = (v9998 + v7506)
  t369 = (v10182 * v10180)
  t370 = (v10188 >> 0x20)
  t371 = (v10197 >> 0x3c)
  t372 = (v10190 >> (zext<64>(extract<7:0>(v10199)) & 0x3f))
  t373 = (v10206 ^ v10184)
  t374 = (v10215 * v10180)
  t375 = (v10222 ^ v10176)
  t376 = (v10178 << 0x30)
  t377 = (v10233 | v10072)
  t378 = (v10247 * v10226)
  t379 = -(v10249)
  t380 = (v10265 * v10226)
  t381 = (v10271 ^ v10176)
  t382 = (v10273 ^ v10267)
  t383 = (v10287 * v10226)
  t384 = (v10293 - v10289)
  t385 = extract<63:56>(v2048)
  t386 = extract<55:48>(v2048)
  t387 = extract<47:40>(v2048)
  t388 = extract<39:32>(v2048)
  t389 = extract<31:24>(v2048)
  t390 = extract<23:16>(v2048)
  t391 = extract<15:8>(v2048)
  t392 = extract<63:56>(v2050)
  t393 = extract<55:48>(v2050)
  t394 = extract<47:40>(v2050)
  t395 = extract<39:32>(v2050)
  t396 = extract<31:24>(v2050)
  t397 = extract<23:16>(v2050)
  t398 = extract<15:8>(v2050)
  t399 = extract<63:56>(v2054)
  t400 = extract<55:48>(v2054)
  t401 = extract<47:40>(v2054)
  t402 = extract<39:32>(v2054)
  t403 = extract<31:24>(v2054)
  t404 = extract<23:16>(v2054)
  t405 = extract<15:8>(v2054)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2056)
  t414 = extract<55:48>(v2056)
  t415 = extract<47:40>(v2056)
  t416 = extract<39:32>(v2056)
  t417 = extract<31:24>(v2056)
  t418 = extract<23:16>(v2056)
  t419 = extract<15:8>(v2056)
  t420 = extract<63:56>(v2051)
  t421 = extract<55:48>(v2051)
  t422 = extract<47:40>(v2051)
  t423 = extract<39:32>(v2051)
  t424 = extract<31:24>(v2051)
  t425 = extract<23:16>(v2051)
  t426 = extract<15:8>(v2051)
  t427 = extract<63:56>(v2053)
  t428 = extract<55:48>(v2053)
  t429 = extract<47:40>(v2053)
  t430 = extract<39:32>(v2053)
  t431 = extract<31:24>(v2053)
  t432 = extract<23:16>(v2053)
  t433 = extract<15:8>(v2053)
  t434 = extract<63:56>(v2055)
  t435 = extract<55:48>(v2055)
  t436 = extract<47:40>(v2055)
  t437 = extract<39:32>(v2055)
  t438 = extract<31:24>(v2055)
  t439 = extract<23:16>(v2055)
  t440 = extract<15:8>(v2055)
  t441 = extract<63:56>(v2057)
  t442 = extract<55:48>(v2057)
  t443 = extract<47:40>(v2057)
  t444 = extract<39:32>(v2057)
  t445 = extract<31:24>(v2057)
  t446 = extract<23:16>(v2057)
  t447 = extract<15:8>(v2057)
  t448 = extract<63:56>(v2403)
  t449 = extract<55:48>(v2403)
  t450 = extract<47:40>(v2403)
  t451 = extract<39:32>(v2403)
  t452 = extract<31:24>(v2403)
  t453 = extract<23:16>(v2403)
  t454 = extract<15:8>(v2403)
  t455 = extract<63:56>(v2059)
  t456 = extract<55:48>(v2059)
  t457 = extract<47:40>(v2059)
  t458 = extract<39:32>(v2059)
  t459 = extract<31:24>(v2059)
  t460 = extract<23:16>(v2059)
  t461 = extract<15:8>(v2059)
  t462 = extract<63:56>(v2049)
  t463 = extract<55:48>(v2049)
  t464 = extract<47:40>(v2049)
  t465 = extract<39:32>(v2049)
  t466 = extract<31:24>(v2049)
  t467 = extract<23:16>(v2049)
  t468 = extract<15:8>(v2049)
  t469 = extract<63:56>(v2805)
  t470 = extract<55:48>(v2805)
  t471 = extract<47:40>(v2805)
  t472 = extract<39:32>(v2805)
  t473 = extract<31:24>(v2805)
  t474 = extract<23:16>(v2805)
  t475 = extract<15:8>(v2805)
  t476 = extract<63:56>(v2982)
  t477 = extract<55:48>(v2982)
  t478 = extract<47:40>(v2982)
  t479 = extract<39:32>(v2982)
  t480 = extract<31:24>(v2982)
  t481 = extract<23:16>(v2982)
  t482 = extract<15:8>(v2982)
  t483 = extract<63:56>(v3008)
  t484 = extract<55:48>(v3008)
  t485 = extract<47:40>(v3008)
  t486 = extract<39:32>(v3008)
  t487 = extract<31:24>(v3008)
  t488 = extract<23:16>(v3008)
  t489 = extract<15:8>(v3008)
  t490 = extract<63:56>(v3021)
  t491 = extract<55:48>(v3021)
  t492 = extract<47:40>(v3021)
  t493 = extract<39:32>(v3021)
  t494 = extract<31:24>(v3021)
  t495 = extract<23:16>(v3021)
  t496 = extract<15:8>(v3021)
  t497 = extract<63:56>(v3047)
  t498 = extract<55:48>(v3047)
  t499 = extract<47:40>(v3047)
  t500 = extract<39:32>(v3047)
  t501 = extract<31:24>(v3047)
  t502 = extract<23:16>(v3047)
  t503 = extract<15:8>(v3047)
  t504 = extract<63:56>(v3077)
  t505 = extract<55:48>(v3077)
  t506 = extract<47:40>(v3077)
  t507 = extract<39:32>(v3077)
  t508 = extract<31:24>(v3077)
  t509 = extract<23:16>(v3077)
  t510 = extract<15:8>(v3077)
  t511 = extract<63:56>(v3090)
  t512 = extract<55:48>(v3090)
  t513 = extract<47:40>(v3090)
  t514 = extract<39:32>(v3090)
  t515 = extract<31:24>(v3090)
  t516 = extract<23:16>(v3090)
  t517 = extract<15:8>(v3090)
  t518 = extract<63:56>(v3103)
  t519 = extract<55:48>(v3103)
  t520 = extract<47:40>(v3103)
  t521 = extract<39:32>(v3103)
  t522 = extract<31:24>(v3103)
  t523 = extract<23:16>(v3103)
  t524 = extract<15:8>(v3103)
  t525 = extract<63:56>(v3116)
  t526 = extract<55:48>(v3116)
  t527 = extract<47:40>(v3116)
  t528 = extract<39:32>(v3116)
  t529 = extract<31:24>(v3116)
  t530 = extract<23:16>(v3116)
  t531 = extract<15:8>(v3116)
  t532 = extract<63:56>(v3075)
  t533 = extract<55:48>(v3075)
  t534 = extract<47:40>(v3075)
  t535 = extract<39:32>(v3075)
  t536 = extract<31:24>(v3075)
  t537 = extract<23:16>(v3075)
  t538 = extract<15:8>(v3075)
  t539 = extract<63:56>(v3073)
  t540 = extract<55:48>(v3073)
  t541 = extract<47:40>(v3073)
  t542 = extract<39:32>(v3073)
  t543 = extract<31:24>(v3073)
  t544 = extract<23:16>(v3073)
  t545 = extract<15:8>(v3073)
  t546 = extract<63:56>(v3565)
  t547 = extract<55:48>(v3565)
  t548 = extract<47:40>(v3565)
  t549 = extract<39:32>(v3565)
  t550 = extract<31:24>(v3565)
  t551 = extract<23:16>(v3565)
  t552 = extract<15:8>(v3565)
  t553 = extract<63:56>(v5319)
  t554 = extract<55:48>(v5319)
  t555 = extract<47:40>(v5319)
  t556 = extract<39:32>(v5319)
  t557 = extract<31:24>(v5319)
  t558 = extract<23:16>(v5319)
  t559 = extract<15:8>(v5319)
  t560 = (v5429 - v5436)
  t561 = (extract<31:0>(v5455) & extract<31:0>(v5361))
  t562 = extract<63:56>(v5500)
  t563 = extract<55:48>(v5500)
  t564 = extract<47:40>(v5500)
  t565 = extract<39:32>(v5500)
  t566 = extract<31:24>(v5499)
  t567 = extract<23:16>(v5499)
  t568 = extract<15:8>(v5499)
  t569 = extract<31:0>(v5857)
  t570 = (v5872 & 0x1ffffff)
  t571 = -(v5875)
  t572 = (extract<31:0>(v5916) + extract<31:0>(v5938))
  t573 = (0x1ffffff & v5940)
  t574 = extract<31:0>(v5988)
  t575 = -(v5957)
  t576 = (v5940 & 0x1ffffff)
  t577 = (extract<31:0>(v6035) & extract<31:0>(v5938))
  t578 = (v6037 | extract<31:0>(v6019))
  t579 = (v6045 + v5995)
  t580 = extract<63:56>(v6187)
  t581 = extract<55:48>(v6187)
  t582 = extract<47:40>(v6187)
  t583 = extract<39:32>(v6187)
  t584 = extract<31:24>(v6187)
  t585 = extract<23:16>(v6187)
  t586 = extract<15:8>(v6187)
  t587 = (v6417 - v6433)
  t588 = (0x1 & ((v6364 == 1) ? 0x1 : 0x0))
  t589 = zext<?>(v6447)
  t590 = (extract<31:0>(v6445) & v6448)
  t591 = extract<63:56>(v6452)
  t592 = extract<55:48>(v6452)
  t593 = extract<47:40>(v6452)
  t594 = extract<39:32>(v6452)
  t595 = extract<31:24>(v6451)
  t596 = extract<23:16>(v6451)
  t597 = extract<15:8>(v6451)
  t598 = extract<63:56>(v6659)
  t599 = extract<55:48>(v6659)
  t600 = extract<47:40>(v6659)
  t601 = extract<39:32>(v6659)
  t602 = extract<31:24>(v6659)
  t603 = extract<23:16>(v6659)
  t604 = extract<15:8>(v6659)
  t605 = extract<63:56>(v6963)
  t606 = extract<55:48>(v6963)
  t607 = extract<47:40>(v6963)
  t608 = extract<39:32>(v6963)
  t609 = extract<31:24>(v6963)
  t610 = extract<23:16>(v6963)
  t611 = extract<15:8>(v6963)
  t612 = (extract<31:0>(v7301) & 0x1)
  t613 = extract<63:56>(v7377)
  t614 = extract<55:48>(v7377)
  t615 = extract<47:40>(v7377)
  t616 = extract<39:32>(v7377)
  t617 = extract<31:24>(v7377)
  t618 = extract<23:16>(v7377)
  t619 = extract<15:8>(v7377)
  t620 = extract<63:56>(v7359)
  t621 = extract<55:48>(v7359)
  t622 = extract<47:40>(v7359)
  t623 = extract<39:32>(v7359)
  t624 = extract<31:24>(v7358)
  t625 = extract<23:16>(v7358)
  t626 = extract<15:8>(v7358)
  t627 = extract<63:56>(v7506)
  t628 = extract<55:48>(v7506)
  t629 = extract<47:40>(v7506)
  t630 = extract<39:32>(v7506)
  t631 = extract<31:24>(v7506)
  t632 = extract<23:16>(v7506)
  t633 = extract<15:8>(v7506)
  t634 = extract<63:56>(v7862)
  t635 = extract<55:48>(v7862)
  t636 = extract<47:40>(v7862)
  t637 = extract<39:32>(v7862)
  t638 = extract<31:24>(v7862)
  t639 = extract<23:16>(v7862)
  t640 = extract<15:8>(v7862)
  t641 = (extract<31:0>(v7932) & 0x34896cb)
  t642 = (v7916 - v7900)
  t643 = (extract<31:0>(v7925) + zext<?>(v7949))
  t644 = (v7916 - v7964)
  t645 = (v7955 - (v7939 + zext<?>(v7973)))
  t646 = (v7979 + 0x3a44b65)
  t647 = extract<63:56>(v8144)
  t648 = extract<55:48>(v8144)
  t649 = extract<47:40>(v8144)
  t650 = extract<39:32>(v8144)
  t651 = extract<31:24>(v8144)
  t652 = extract<23:16>(v8144)
  t653 = extract<15:8>(v8144)
  t654 = extract<63:56>(v8252)
  t655 = extract<55:48>(v8252)
  t656 = extract<47:40>(v8252)
  t657 = extract<39:32>(v8252)
  t658 = extract<31:24>(v8252)
  t659 = extract<23:16>(v8252)
  t660 = extract<15:8>(v8252)
  t661 = extract<63:56>(v8271)
  t662 = extract<55:48>(v8271)
  t663 = extract<47:40>(v8271)
  t664 = extract<39:32>(v8271)
  t665 = extract<31:24>(v8271)
  t666 = extract<23:16>(v8271)
  t667 = extract<15:8>(v8271)
  t668 = extract<63:56>(v8300)
  t669 = extract<55:48>(v8300)
  t670 = extract<47:40>(v8300)
  t671 = extract<39:32>(v8300)
  t672 = extract<31:24>(v8300)
  t673 = extract<23:16>(v8300)
  t674 = extract<15:8>(v8300)
  t675 = extract<63:56>(v8335)
  t676 = extract<55:48>(v8335)
  t677 = extract<47:40>(v8335)
  t678 = extract<39:32>(v8335)
  t679 = extract<31:24>(v8335)
  t680 = extract<23:16>(v8335)
  t681 = extract<15:8>(v8335)
  t682 = extract<31:0>(v8457)
  t683 = extract<31:0>(v8470)
  t684 = (v8517 & 0x3ffffff)
  t685 = (v8467 & 0x3ffffff)
  t686 = extract<31:0>(v8556)
  t687 = (v8563 & 0x3ffffff)
  t688 = (v8520 - v8528)
  t689 = -(v8528)
  t690 = (v8574 + extract<31:0>(v8600))
  t691 = (v8619 & 0x3ffffff)
  t692 = (v8619 - v8577)
  t693 = (v8638 - extract<31:0>(v8617))
  t694 = (0x3ffffff & v8647)
  t695 = extract<31:0>(v8680)
  t696 = (v8566 - v8630)
  t697 = extract<31:0>(v8600)
  t698 = (v8721 & 0x3ffffff)
  t699 = (extract<31:0>(v8744) & extract<31:0>(v8600))
  t700 = (v8746 | extract<31:0>(v8719))
  t701 = (v8656 - v8630)
  t702 = extract<63:56>(v8779)
  t703 = extract<55:48>(v8779)
  t704 = extract<47:40>(v8779)
  t705 = extract<39:32>(v8779)
  t706 = extract<31:24>(v8779)
  t707 = extract<23:16>(v8779)
  t708 = extract<15:8>(v8779)
  t709 = extract<63:56>(v8792)
  t710 = extract<55:48>(v8792)
  t711 = extract<47:40>(v8792)
  t712 = extract<39:32>(v8792)
  t713 = extract<31:24>(v8792)
  t714 = extract<23:16>(v8792)
  t715 = extract<15:8>(v8792)
  t716 = extract<63:56>(v8805)
  t717 = extract<55:48>(v8805)
  t718 = extract<47:40>(v8805)
  t719 = extract<39:32>(v8805)
  t720 = extract<31:24>(v8805)
  t721 = extract<23:16>(v8805)
  t722 = extract<15:8>(v8805)
  t723 = extract<63:56>(v8818)
  t724 = extract<55:48>(v8818)
  t725 = extract<47:40>(v8818)
  t726 = extract<39:32>(v8818)
  t727 = extract<31:24>(v8818)
  t728 = extract<23:16>(v8818)
  t729 = extract<15:8>(v8818)
  t730 = extract<63:56>(v8831)
  t731 = extract<55:48>(v8831)
  t732 = extract<47:40>(v8831)
  t733 = extract<39:32>(v8831)
  t734 = extract<31:24>(v8831)
  t735 = extract<23:16>(v8831)
  t736 = extract<15:8>(v8831)
  t737 = extract<63:56>(v8844)
  t738 = extract<55:48>(v8844)
  t739 = extract<47:40>(v8844)
  t740 = extract<39:32>(v8844)
  t741 = extract<31:24>(v8844)
  t742 = extract<23:16>(v8844)
  t743 = extract<15:8>(v8844)
  t744 = (v8577 + extract<31:0>(v8617))
  t745 = -(v8859)
  t746 = (v8868 & 0x3ffffff)
  t747 = (extract<31:0>(v8891) & extract<31:0>(v8617))
  t748 = (v8893 | extract<31:0>(v8857))
  t749 = (v8901 + v8696)
  t750 = (v8918 + v8754)
  t751 = (v8927 - v8909)
  t752 = extract<63:56>(v9087)
  t753 = extract<55:48>(v9087)
  t754 = extract<47:40>(v9087)
  t755 = extract<39:32>(v9087)
  t756 = extract<31:24>(v9087)
  t757 = extract<23:16>(v9087)
  t758 = extract<15:8>(v9087)
  t759 = extract<63:56>(v9254)
  t760 = extract<55:48>(v9254)
  t761 = extract<47:40>(v9254)
  t762 = extract<39:32>(v9254)
  t763 = extract<31:24>(v9254)
  t764 = extract<23:16>(v9254)
  t765 = extract<15:8>(v9254)
  t766 = extract<63:56>(v9359)
  t767 = extract<55:48>(v9359)
  t768 = extract<47:40>(v9359)
  t769 = extract<39:32>(v9359)
  t770 = extract<31:24>(v9359)
  t771 = extract<23:16>(v9359)
  t772 = extract<15:8>(v9359)
  t773 = extract<63:56>(v9520)
  t774 = extract<55:48>(v9520)
  t775 = extract<47:40>(v9520)
  t776 = extract<39:32>(v9520)
  t777 = extract<31:24>(v9520)
  t778 = extract<23:16>(v9520)
  t779 = extract<15:8>(v9520)
  t780 = (v6451 & 0xa4)
  t781 = (0xa4 & v9539)
  t782 = (v9565 & 0x1)
  t783 = (v9585 | v7358)
  t784 = extract<63:56>(v9605)
  t785 = extract<55:48>(v9605)
  t786 = extract<47:40>(v9605)
  t787 = extract<39:32>(v9605)
  t788 = extract<31:24>(v9605)
  t789 = extract<23:16>(v9605)
  t790 = extract<15:8>(v9605)
  t791 = extract<63:56>(v9780)
  t792 = extract<55:48>(v9780)
  t793 = extract<47:40>(v9780)
  t794 = extract<39:32>(v9780)
  t795 = extract<31:24>(v9780)
  t796 = extract<23:16>(v9780)
  t797 = extract<15:8>(v9780)
  t798 = extract<63:56>(v9799)
  t799 = extract<55:48>(v9799)
  t800 = extract<47:40>(v9799)
  t801 = extract<39:32>(v9799)
  t802 = extract<31:24>(v9799)
  t803 = extract<23:16>(v9799)
  t804 = extract<15:8>(v9799)
  t805 = extract<63:56>(v10054)
  t806 = extract<55:48>(v10054)
  t807 = extract<47:40>(v10054)
  t808 = extract<39:32>(v10054)
  t809 = extract<31:24>(v10054)
  t810 = extract<23:16>(v10054)
  t811 = extract<15:8>(v10054)
  t812 = extract<63:56>(v10062)
  t813 = extract<55:48>(v10062)
  t814 = extract<47:40>(v10062)
  t815 = extract<39:32>(v10062)
  t816 = extract<31:24>(v10062)
  t817 = extract<23:16>(v10062)
  t818 = extract<15:8>(v10062)
  t819 = extract<63:56>(v10094)
  t820 = extract<55:48>(v10094)
  t821 = extract<47:40>(v10094)
  t822 = extract<39:32>(v10094)
  t823 = extract<31:24>(v10094)
  t824 = extract<23:16>(v10094)
  t825 = extract<15:8>(v10094)
  t826 = extract<63:56>(v10092)
  t827 = extract<55:48>(v10092)
  t828 = extract<47:40>(v10092)
  t829 = extract<39:32>(v10092)
  t830 = extract<31:24>(v10092)
  t831 = extract<23:16>(v10092)
  t832 = extract<15:8>(v10092)
  t833 = extract<7:0>(v10240)
  t834 = (0x2 * extract<7:0>(v10240))
  t835 = (0x3 * extract<7:0>(v10240))
  t836 = (0x4 * extract<7:0>(v10240))
  t837 = (0x5 * extract<7:0>(v10240))
  t838 = (0x6 * extract<7:0>(v10240))
  t839 = (0x7 * extract<7:0>(v10240))
  t840 = (0x8 * extract<7:0>(v10240))
  t841 = (0x9 * extract<7:0>(v10240))
  t842 = (0xa * extract<7:0>(v10240))
  t843 = (0xb * extract<7:0>(v10240))
  t844 = (0xc * extract<7:0>(v10240))
  t845 = (0xd * extract<7:0>(v10240))
  t846 = (0xe * extract<7:0>(v10240))
  t847 = (0xf * extract<7:0>(v10240))
  t848 = (0x10 * extract<7:0>(v10240))
  t849 = (0x11 * extract<7:0>(v10240))
  t850 = (0x12 * extract<7:0>(v10240))
  t851 = (0x13 * extract<7:0>(v10240))
  t852 = (0x14 * extract<7:0>(v10240))
  t853 = (0x15 * extract<7:0>(v10240))
  t854 = (0x16 * extract<7:0>(v10240))
  t855 = (0x17 * extract<7:0>(v10240))
  t856 = (0x18 * extract<7:0>(v10240))
  t857 = (0x19 * extract<7:0>(v10240))
  t858 = (0x1a * extract<7:0>(v10240))
  t859 = (0x1b * extract<7:0>(v10240))
  t860 = (0x1c * extract<7:0>(v10240))
  t861 = (0x1d * extract<7:0>(v10240))
  t862 = (0x1e * extract<7:0>(v10240))
  t863 = (0x1f * extract<7:0>(v10240))
  t864 = (0x20 * extract<7:0>(v10240))
  t865 = (0x21 * extract<7:0>(v10240))
  t866 = (0x22 * extract<7:0>(v10240))
  t867 = (0x23 * extract<7:0>(v10240))
  t868 = (0x24 * extract<7:0>(v10240))
  t869 = (0x25 * extract<7:0>(v10240))
  t870 = (0x26 * extract<7:0>(v10240))
  t871 = (0x27 * extract<7:0>(v10240))
  t872 = (0x28 * extract<7:0>(v10240))
  t873 = (0x29 * extract<7:0>(v10240))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417509da: mov rax, qword ptr [r12]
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

    // 0x14200c53a: imul rcx, rsi
    rcx = v3808;

    // 0x14200c55a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3832;

    // 0x14200c565: imul rax, qword ptr [rbp - 0x28]
    rax = v3868;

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

    // 0x14200c75a: imul r12, r9
    r12 = v4631;

    // 0x14200c76b: mov r10, rdx
    r10 = v4612;

    // 0x14200c7bc: imul r13, qword ptr [rbp - 0x20]
    r13 = v4712;

    // 0x14200c7d7: mov rax, rdi
    rax = v4600;

    // 0x14200c7dd: imul rdx, r9
    rdx = v4751;

    // 0x14200c7e1: mov rdi, r9
    rdi = v4639;

    // 0x14200c7f7: mov rdx, rax
    rdx = v4776;

    // 0x14200c7fa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x14200c811: mov r11, rcx
    r11 = v4822;

    // 0x14200c834: imul rcx, rdi
    rcx = v4851;

    // 0x14200c84f: mov r14, rcx
    r14 = v4917;

    // 0x14200c88c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2892;

    // 0x14200c890: imul rdx, r8
    rdx = v4955;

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

    // 0x14200c990: imul r11, qword ptr [rbp - 0x10]
    r11 = v5261;

    // 0x14200c998: mov rax, r8
    rax = v4981;

    // 0x14200c99b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4674;

    // 0x14200c99f: imul r8, rax
    r8 = v5294;

    // 0x14200c9a3: imul r9, rax
    r9 = v4810;

    // 0x14200c9a7: imul r14, rax
    r14 = v4925;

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

    // 0x14200cb40: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3737;

    // 0x14200cb54: sub r14, rax
    r14 = t48;

    // 0x14200cb57: imul r14, rcx
    r14 = v5816;

    // 0x14200cb5b: add r14, rax
    r14 = t49;

    // 0x14200cb68: mov r12, qword ptr [rbp - 0x40]
    r12 = v2820;

    // 0x14200cb7c: imul rax, qword ptr [rbp - 0x58]
    rax = t50;

    // 0x14200cb8c: lea ecx, [rax + rdi]
    rcx = t51;

    // 0x14200cb8f: and ecx, edx
    rcx = t52;

    // 0x14200cb91: mov r10, rdi
    r10 = v5731;

    // 0x14200cb94: mov r11, rdi
    r11 = v5731;

    // 0x14200cba7: mov r8, rax
    r8 = v5857;

    // 0x14200cbaa: shr r8, 0x19
    r8 = t53;

    // 0x14200cbb3: seta dil
    rdi = t54;

    // 0x14200cbb7: add r8d, edi
    r8 = t55;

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
    r8 = v6078;

    // 0x14200cc12: xor r8, rdi
    r8 = t69;

    // 0x14200cc15: imul r8, rdi
    r8 = t70;

    // 0x14200cc19: mov rcx, r8
    rcx = v6096;

    // 0x14200cc1c: shr rcx, 0x3c
    rcx = t71;

    // 0x14200cc20: mov rdx, r8
    rdx = v6096;

    // 0x14200cc23: shr rdx, 0x20
    rdx = t72;

    // 0x14200cc27: shr rdx, cl
    rdx = t73;

    // 0x14200cc34: mov r10, rax
    r10 = v6078;

    // 0x14200cc37: xor r10, r9
    r10 = t74;

    // 0x14200cc3a: imul r10, r9
    r10 = t75;

    // 0x14200cc3e: mov rcx, r10
    rcx = v6136;

    // 0x14200cc41: shr rcx, 0x3c
    rcx = t76;

    // 0x14200cc45: mov r11, r10
    r11 = v6136;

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
    r9 = v6187;

    // 0x14200cc6a: sub r9, r14
    r9 = t84;

    // 0x14200cc77: mov r11, rax
    r11 = v6078;

    // 0x14200cc7a: xor r11, r10
    r11 = t85;

    // 0x14200cc7d: imul r11, r10
    r11 = t86;

    // 0x14200cc81: mov rcx, r11
    rcx = v6226;

    // 0x14200cc84: shr rcx, 0x3c
    rcx = t87;

    // 0x14200cc88: mov rdi, r11
    rdi = v6226;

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
    r10 = v6078;

    // 0x14200ccb6: xor r10, r9
    r10 = t94;

    // 0x14200ccb9: imul r10, r9
    r10 = t95;

    // 0x14200ccbd: mov rcx, r10
    rcx = v6294;

    // 0x14200ccc0: shr rcx, 0x3c
    rcx = t96;

    // 0x14200ccc4: mov r11, r10
    r11 = v6294;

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
    rcx = v6377;

    // 0x14200cd0c: shr rcx, 0x3c
    rcx = t108;

    // 0x14200cd10: mov r9, rax
    r9 = v6377;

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

    // 0x14200cd27: and dl, bl
    rdx = t114;

    // 0x14200cd3b: sete cl
    rcx = t115;

    // 0x14200cd3e: movzx eax, dl
    rax = t116;

    // 0x14200cd41: and ecx, eax
    rcx = t117;

    // 0x14200cd43: mov rbx, rcx
    rbx = v6452;

    // 0x14200cd54: mov r9, r15
    r9 = v5729;

    // 0x14200cd57: xor r9, rdx
    r9 = v6472;

    // 0x14200cd5e: mov rcx, r9
    rcx = v6483;

    // 0x14200cd65: mov rdi, r9
    rdi = v6483;

    // 0x14200cd6c: shr rdi, cl
    rdi = v6498;

    // 0x14200cd79: mov r11, r15
    r11 = v5729;

    // 0x14200cd7c: mov rsi, r15
    rsi = v5729;

    // 0x14200cd7f: xor r11, r10
    r11 = v6512;

    // 0x14200cd86: mov rcx, r11
    rcx = v6525;

    // 0x14200cd8d: mov rax, r11
    rax = v6525;

    // 0x14200cdbf: mov r9, r15
    r9 = v5729;

    // 0x14200cdc2: xor r9, rdi
    r9 = v6592;

    // 0x14200cdc9: mov rcx, r9
    rcx = v6603;

    // 0x14200cdd0: mov r10, r9
    r10 = v6603;

    // 0x14200cdf1: imul r8, rbx
    r8 = t118;

    // 0x14200cdf5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2924;

    // 0x14200cdfe: lea r10, [r14 + r8]
    r10 = t119;

    // 0x14200ce02: mov r12, r8
    r12 = v6659;

    // 0x14200ce13: sub r15, r10
    r15 = t120;

    // 0x14200ce16: neg r10
    r10 = t121;

    // 0x14200ce21: imul r15, r8
    r15 = v6691;

    // 0x14200ce38: mov r8, rsi
    r8 = v6516;

    // 0x14200ce42: mov r9, rsi
    r9 = v6516;

    // 0x14200ce45: xor r9, rdi
    r9 = v6740;

    // 0x14200ce4c: mov rcx, r9
    rcx = v6764;

    // 0x14200ce53: mov r11, r9
    r11 = v6764;

    // 0x14200ce7a: mov rsi, rdi
    rsi = v6828;

    // 0x14200ce87: mov r9, r8
    r9 = v6742;

    // 0x14200ce8a: xor r9, rdi
    r9 = v6832;

    // 0x14200ce91: mov rcx, r9
    rcx = v6843;

    // 0x14200ce98: mov r11, r9
    r11 = v6843;

    // 0x14200cea7: mov rdx, rsi
    rdx = v6874;

    // 0x14200cebf: mov rcx, r11
    rcx = v6905;

    // 0x14200cec2: sub rcx, r14
    rcx = t122;

    // 0x14200cec5: sub rcx, r12
    rcx = t123;

    // 0x14200cec8: sub rcx, r15
    rcx = t124;

    // 0x14200ced5: add rsi, rcx
    rsi = t125;

    // 0x14200cedc: lea rax, [r15 + rsi]
    rax = v6720;

    // 0x14200cee7: sub r10, rax
    r10 = t126;

    // 0x14200cef4: add r8, r10
    r8 = t127;

    // 0x14200cf01: mov rax, qword ptr [rbp - 0x48]
    rax = v3008;

    // 0x14200cf05: mov r10, rax
    r10 = v6996;

    // 0x14200cf08: xor r10, r9
    r10 = t128;

    // 0x14200cf0b: imul r10, r9
    r10 = t129;

    // 0x14200cf0f: mov rcx, r10
    rcx = v7007;

    // 0x14200cf12: shr rcx, 0x3c
    rcx = t130;

    // 0x14200cf16: mov rdi, r10
    rdi = v7007;

    // 0x14200cf19: shr rdi, 0x20
    rdi = t131;

    // 0x14200cf1d: shr rdi, cl
    rdi = t132;

    // 0x14200cf20: xor rdi, r10
    rdi = t133;

    // 0x14200cf2d: mov rbx, rax
    rbx = v6996;

    // 0x14200cf30: xor rbx, r11
    rbx = t134;

    // 0x14200cf33: imul rbx, r11
    rbx = t135;

    // 0x14200cf37: mov rcx, rbx
    rcx = v7054;

    // 0x14200cf3a: shr rcx, 0x3c
    rcx = t136;

    // 0x14200cf3e: mov r10, rbx
    r10 = v7054;

    // 0x14200cf41: shr r10, 0x20
    r10 = t137;

    // 0x14200cf45: shr r10, cl
    r10 = t138;

    // 0x14200cf48: imul rdi, r9
    rdi = t139;

    // 0x14200cf4c: xor r10, rbx
    r10 = t140;

    // 0x14200cf4f: imul r10, r11
    r10 = t141;

    // 0x14200cf53: xor rdi, r10
    rdi = t142;

    // 0x14200cf60: mov r11, rax
    r11 = v6996;

    // 0x14200cf63: xor r11, r9
    r11 = t143;

    // 0x14200cf66: imul r11, r9
    r11 = t144;

    // 0x14200cf6a: mov rcx, r11
    rcx = v7116;

    // 0x14200cf6d: shr rcx, 0x3c
    rcx = t145;

    // 0x14200cf71: mov rbx, r11
    rbx = v7116;

    // 0x14200cf74: shr rbx, 0x20
    rbx = t146;

    // 0x14200cf78: shr rbx, cl
    rbx = t147;

    // 0x14200cf85: xor rcx, rdi
    rcx = t148;

    // 0x14200cf88: xor rbx, r11
    rbx = t149;

    // 0x14200cf8b: imul rbx, r9
    rbx = t150;

    // 0x14200cf8f: xor rbx, r10
    rbx = t151;

    // 0x14200cf9c: xor rdi, rbx
    rdi = t152;

    // 0x14200cf9f: or rdi, rcx
    rdi = t153;

    // 0x14200cfac: mov r11, rax
    r11 = v6996;

    // 0x14200cfaf: xor r11, r9
    r11 = t154;

    // 0x14200cfb2: imul r11, r9
    r11 = t155;

    // 0x14200cfb6: mov rcx, r11
    rcx = v7199;

    // 0x14200cfb9: shr rcx, 0x3c
    rcx = t156;

    // 0x14200cfbd: mov rbx, r11
    rbx = v7199;

    // 0x14200cfc0: shr rbx, 0x20
    rbx = t157;

    // 0x14200cfc4: shr rbx, cl
    rbx = t158;

    // 0x14200cfc7: xor rbx, r11
    rbx = t159;

    // 0x14200cfca: imul rbx, r9
    rbx = t160;

    // 0x14200cfce: xor rbx, r10
    rbx = t161;

    // 0x14200cfdb: xor rcx, rbx
    rcx = t162;

    // 0x14200cfde: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2892;

    // 0x14200cfe4: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x14200cff3: imul r8, r9
    r8 = v6986;

    // 0x14200cffa: or rcx, rdi
    rcx = t163;

    // 0x14200cffd: sete r9b
    r9 = t164;

    // 0x14200d001: mov rbx, r9
    rbx = v7299;

    // 0x14200d00e: xor rax, rdi
    rax = t165;

    // 0x14200d011: imul rax, rdi
    rax = t166;

    // 0x14200d015: mov rcx, rax
    rcx = v7312;

    // 0x14200d018: shr rcx, 0x3c
    rcx = t167;

    // 0x14200d01c: mov r9, rax
    r9 = v7312;

    // 0x14200d01f: shr r9, 0x20
    r9 = t168;

    // 0x14200d023: shr r9, cl
    r9 = t169;

    // 0x14200d026: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4888;

    // 0x14200d02a: mov r13, qword ptr [rbp - 0x98]
    r13 = v4987;

    // 0x14200d031: mov r12, qword ptr [rbp - 0x90]
    r12 = v5304;

    // 0x14200d03c: and ebx, edx
    rbx = t170;

    // 0x14200d03e: xor r9, rax
    r9 = t171;

    // 0x14200d041: imul r9, rdi
    r9 = t172;

    // 0x14200d045: xor r9, r10
    r9 = t173;

    // 0x14200d04f: sub r9, r14
    r9 = t174;

    // 0x14200d052: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6659;

    // 0x14200d056: sub r9, rdx
    r9 = t175;

    // 0x14200d059: sub r9, r15
    r9 = t176;

    // 0x14200d05c: sub r9, rsi
    r9 = v7413;

    // 0x14200d05f: sub r9, r8
    r9 = t177;

    // 0x14200d06c: add rax, r9
    rax = t178;

    // 0x14200d06f: add r14, qword ptr [rbp - 0xd0]
    r14 = t179;

    // 0x14200d076: add r14, rdx
    r14 = t180;

    // 0x14200d079: add r14, qword ptr [rbp - 0x88]
    r14 = t181;

    // 0x14200d080: add r14, r8
    r14 = t182;

    // 0x14200d08d: add rcx, r14
    rcx = t183;

    // 0x14200d090: imul rax, rbx
    rax = t184;

    // 0x14200d094: mov r14, rbx
    r14 = v7359;

    // 0x14200d09b: add rcx, rax
    rcx = t185;

    // 0x14200d0ac: mov r10, r11
    r10 = v7259;

    // 0x14200d0bc: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x14200d0c0: imul rax, r11
    rax = t186;

    // 0x14200d0d2: mov rdi, r9
    rdi = v7552;

    // 0x14200d0d8: add rax, rdi
    rax = t187;

    // 0x14200d0db: imul rax, qword ptr [rbp - 0x38]
    rax = t188;

    // 0x14200d0ea: imul r8, r11
    r8 = t189;

    // 0x14200d0ee: sub rdi, rax
    rdi = t190;

    // 0x14200d0f1: add r8, rdi
    r8 = t191;

    // 0x14200d0f4: imul r8, qword ptr [rbp - 0x30]
    r8 = v7590;

    // 0x14200d0f9: mov rsi, r11
    rsi = v7538;

    // 0x14200d0fc: sub rsi, rdx
    rsi = t192;

    // 0x14200d0ff: sub rsi, rax
    rsi = t193;

    // 0x14200d102: sub rsi, r8
    rsi = t194;

    // 0x14200d108: mov r15, r10
    r15 = v7527;

    // 0x14200d111: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6516;

    // 0x14200d118: mov r10, rbx
    r10 = v7647;

    // 0x14200d11e: add rsi, r9
    rsi = t195;

    // 0x14200d121: sub rdi, r8
    rdi = t196;

    // 0x14200d124: add r10, rdi
    r10 = v7666;

    // 0x14200d130: mov r9, rbx
    r9 = v7647;

    // 0x14200d136: add r9, rdi
    r9 = v7666;

    // 0x14200d139: mov r13, qword ptr [rbp - 0x18]
    r13 = v6452;

    // 0x14200d13d: mov rcx, r13
    rcx = v7716;

    // 0x14200d140: imul rcx, rsi
    rcx = t197;

    // 0x14200d144: sub r10, rcx
    r10 = t198;

    // 0x14200d147: mov r15, qword ptr [rbp - 0x20]
    r15 = v6707;

    // 0x14200d14b: imul r10, r15
    r10 = v7724;

    // 0x14200d14f: sub r9, rcx
    r9 = t199;

    // 0x14200d152: add rcx, r10
    rcx = t200;

    // 0x14200d155: sub r9, r10
    r9 = t201;

    // 0x14200d158: add rax, rdx
    rax = t202;

    // 0x14200d15b: add rax, r8
    rax = t203;

    // 0x14200d15e: sub rsi, rcx
    rsi = t204;

    // 0x14200d161: add rax, rcx
    rax = t205;

    // 0x14200d164: mov rcx, rsi
    rcx = v7778;

    // 0x14200d167: mov r12, qword ptr [rbp - 0x58]
    r12 = v6874;

    // 0x14200d16f: sub r9, rcx
    r9 = v7754;

    // 0x14200d172: sub rsi, rcx
    rsi = v7778;

    // 0x14200d175: add rax, rcx
    rax = v7786;

    // 0x14200d178: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7268;

    // 0x14200d17c: imul r9, rbx
    r9 = v7802;

    // 0x14200d180: sub rsi, r9
    rsi = t206;

    // 0x14200d183: add rax, r9
    rax = t207;

    // 0x14200d190: add rcx, rax
    rcx = t208;

    // 0x14200d193: imul rsi, r14
    rsi = t209;

    // 0x14200d197: add rcx, rsi
    rcx = t210;

    // 0x14200d1ab: mov r8, r11
    r8 = v7538;

    // 0x14200d1ae: and rax, r11
    rax = t211;

    // 0x14200d1b1: add rax, rax
    rax = t212;

    // 0x14200d1be: lea rcx, [r11 + rdx]
    rcx = t213;

    // 0x14200d1c2: mov rdi, rcx
    rdi = v7902;

    // 0x14200d1c5: sub rcx, rax
    rcx = t214;

    // 0x14200d1d2: and rdi, rsi
    rdi = t215;

    // 0x14200d1d5: mov rax, r11
    rax = v7538;

    // 0x14200d1d8: shr rax, 0x26
    rax = t216;

    // 0x14200d1dc: shr r8, 0x25
    r8 = t217;

    // 0x14200d1e0: and r8d, 0x34896cb
    r8 = t218;

    // 0x14200d1ea: adc eax, 0
    rax = t219;

    // 0x14200d1ed: and rcx, rsi
    rcx = t220;

    // 0x14200d1f3: sbb eax, r8d
    rax = t221;

    // 0x14200d1f6: add eax, 0x3a44b65
    rax = t222;

    // 0x14200d1fb: shl rax, 0x26
    rax = t223;

    // 0x14200d1ff: or rax, rcx
    rax = t224;

    // 0x14200d202: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x14200d212: mov cl, byte ptr [rbp - 0xa8]
    rcx = t225;

    // 0x14200d218: or cl, dl
    rcx = t226;

    // 0x14200d229: mov r9, r12
    r9 = v7796;

    // 0x14200d22c: or r9, r10
    r9 = v8048;

    // 0x14200d22f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2982;

    // 0x14200d236: sub rdi, rax
    rdi = t227;

    // 0x14200d239: mov rcx, r9
    rcx = v8057;

    // 0x14200d240: mov r14, qword ptr [rbp - 0x48]
    r14 = v3008;

    // 0x14200d244: sub r14, rax
    r14 = t228;

    // 0x14200d247: mov rdx, r14
    rdx = v8082;

    // 0x14200d24a: sub rdx, rcx
    rdx = v8090;

    // 0x14200d24d: sub rdi, rcx
    rdi = v8066;

    // 0x14200d250: add rcx, rax
    rcx = v8004;

    // 0x14200d253: mov r8, rbx
    r8 = v7826;

    // 0x14200d256: imul rdx, rbx
    rdx = v8092;

    // 0x14200d25a: add rcx, rdx
    rcx = t229;

    // 0x14200d25d: sub rdi, rdx
    rdi = t230;

    // 0x14200d260: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7359;

    // 0x14200d264: imul rdi, rbx
    rdi = t231;

    // 0x14200d268: add rdi, rcx
    rdi = t232;

    // 0x14200d27f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2995;

    // 0x14200d296: mov r11, rbx
    r11 = v8138;

    // 0x14200d299: or r11, r8
    r11 = t233;

    // 0x14200d29c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5500;

    // 0x14200d2a0: or rdi, r15
    rdi = t234;

    // 0x14200d2a3: or rdi, qword ptr [rbp - 0x30]
    rdi = t235;

    // 0x14200d2a7: or rdi, r11
    rdi = t236;

    // 0x14200d2aa: or rdi, r12
    rdi = v8217;

    // 0x14200d2ad: or rdi, r13
    rdi = t237;

    // 0x14200d2b0: imul rdi, rdx
    rdi = t238;

    // 0x14200d2c1: add rdx, rdi
    rdx = t239;

    // 0x14200d2c8: or r11, r12
    r11 = v8194;

    // 0x14200d2d2: or r10, r11
    r10 = v8271;

    // 0x14200d2d5: imul r14, r10
    r14 = t240;

    // 0x14200d2d9: add r14, rax
    r14 = t241;

    // 0x14200d2e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3021;

    // 0x14200d2e7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x14200d2eb: sub rax, rcx
    rax = t242;

    // 0x14200d2ee: imul rax, r10
    rax = t243;

    // 0x14200d2f2: add rax, rcx
    rax = t244;

    // 0x14200d2fc: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6516;

    // 0x14200d303: mov rax, r13
    rax = v8354;

    // 0x14200d317: and rdi, rsi
    rdi = v7914;

    // 0x14200d332: or rbx, rsi
    rbx = v8410;

    // 0x14200d338: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3090;

    // 0x14200d33c: or eax, ecx
    rax = t245;

    // 0x14200d33e: lea r8d, [rcx + r13]
    r8 = t246;

    // 0x14200d342: mov rsi, rcx
    rsi = v8457;

    // 0x14200d345: mov edx, r8d
    rdx = t246;

    // 0x14200d34b: mov r12, qword ptr [rbp - 0x118]
    r12 = v3047;

    // 0x14200d352: sub r12, rbx
    r12 = v8482;

    // 0x14200d35d: add rbx, r9
    rbx = v8492;

    // 0x14200d365: mov edi, esi
    rdi = t247;

    // 0x14200d367: and edi, ecx
    rdi = t248;

    // 0x14200d369: and edx, ecx
    rdx = t249;

    // 0x14200d36e: mov r9, r13
    r9 = v8354;

    // 0x14200d375: mov r10, rsi
    r10 = v8470;

    // 0x14200d378: mov rax, rsi
    rax = v8470;

    // 0x14200d37b: shr r10, 0x1a
    r10 = t250;

    // 0x14200d37f: mov r11d, r10d
    r11 = t251;

    // 0x14200d382: and r11d, ecx
    r11 = t252;

    // 0x14200d385: lea r14d, [r9 + r10]
    r14 = t253;

    // 0x14200d389: or r10d, r9d
    r10 = t254;

    // 0x14200d390: seta sil
    rsi = t255;

    // 0x14200d39a: seta r15b
    r15 = t256;

    // 0x14200d39e: add r14d, esi
    r14 = t257;

    // 0x14200d3a1: mov edx, r14d
    rdx = t257;

    // 0x14200d3a4: and edx, ecx
    rdx = t258;

    // 0x14200d3a6: sub r14d, r10d
    r14 = t259;

    // 0x14200d3a9: sub r14d, r15d
    r14 = t260;

    // 0x14200d3ac: and ecx, r14d
    rcx = t261;

    // 0x14200d3af: shl r14, 0x1a
    r14 = t262;

    // 0x14200d3b3: or r8, r14
    r8 = v8664;

    // 0x14200d3b6: mov rdi, rax
    rdi = v8554;

    // 0x14200d3b9: shr rdi, 0x34
    rdi = t263;

    // 0x14200d3c4: or r14d, edi
    r14 = t264;

    // 0x14200d3cc: seta al
    rax = t265;

    // 0x14200d3cf: add r9d, esi
    r9 = t266;

    // 0x14200d3dc: sete r11b
    r11 = t267;

    // 0x14200d3e0: and r11d, esi
    r11 = t268;

    // 0x14200d3e3: or r11d, eax
    r11 = t269;

    // 0x14200d3ea: mov r9, qword ptr [rbp - 0x110]
    r9 = v2673;

    // 0x14200d3f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7506;

    // 0x14200d3f8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7862;

    // 0x14200d403: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8144;

    // 0x14200d40e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8252;

    // 0x14200d416: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8300;

    // 0x14200d41e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8335;

    // 0x14200d42c: seta al
    rax = t270;

    // 0x14200d42f: add r10d, r15d
    r10 = t271;

    // 0x14200d432: neg r10d
    r10 = t272;

    // 0x14200d43e: sete cl
    rcx = t273;

    // 0x14200d441: and ecx, r15d
    rcx = t274;

    // 0x14200d444: or ecx, eax
    rcx = t275;

    // 0x14200d446: add ecx, r14d
    rcx = t276;

    // 0x14200d449: add r13d, edi
    r13 = t277;

    // 0x14200d44c: add r13d, r11d
    r13 = t278;

    // 0x14200d44f: sub r13d, ecx
    r13 = t279;

    // 0x14200d45c: and rax, r8
    rax = t280;

    // 0x14200d45f: shl r13, 0x34
    r13 = t281;

    // 0x14200d463: or rax, r13
    rax = t282;

    // 0x14200d466: sub r12, qword ptr [rbp - 0x60]
    r12 = v8484;

    // 0x14200d485: mov r11, qword ptr [rbp - 0x18]
    r11 = v6452;

    // 0x14200d489: mov rcx, r11
    rcx = v8995;

    // 0x14200d48c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3090;

    // 0x14200d490: imul rcx, r8
    rcx = t283;

    // 0x14200d49e: imul rdx, rcx
    rdx = t284;

    // 0x14200d4a2: mov rsi, rdx
    rsi = v9007;

    // 0x14200d4a5: sub rsi, r8
    rsi = t285;

    // 0x14200d4a8: add rdi, rsi
    rdi = t286;

    // 0x14200d4ab: mov r14, qword ptr [rbp - 0x20]
    r14 = v6707;

    // 0x14200d4af: imul rdi, r14
    rdi = v9021;

    // 0x14200d4b3: sub rsi, rdi
    rsi = t287;

    // 0x14200d4b6: add rsi, rax
    rsi = t288;

    // 0x14200d4b9: sub rax, rbx
    rax = v8961;

    // 0x14200d4bc: mov r13, qword ptr [rbp - 0x10]
    r13 = v7268;

    // 0x14200d4c0: imul rax, r13
    rax = v9051;

    // 0x14200d4c4: add rbx, rax
    rbx = v9061;

    // 0x14200d4c7: sub r12, rax
    r12 = t289;

    // 0x14200d4ca: mov r15, qword ptr [rbp - 0x50]
    r15 = v7359;

    // 0x14200d4ce: imul r12, r15
    r12 = t290;

    // 0x14200d4d2: add r12, rbx
    r12 = t291;

    // 0x14200d4d5: mov rbx, r9
    rbx = v8777;

    // 0x14200d4e9: mov r8, qword ptr [rbp - 0x68]
    r8 = v3060;

    // 0x14200d4f1: mov r10, qword ptr [rbp - 0x100]
    r10 = v4589;

    // 0x14200d4fb: imul rax, qword ptr [rbp - 0x38]
    rax = t292;

    // 0x14200d500: add r10, rax
    r10 = t293;

    // 0x14200d503: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5261;

    // 0x14200d50a: sub r9, rax
    r9 = t294;

    // 0x14200d51b: sub rax, r10
    rax = t295;

    // 0x14200d51e: imul rax, qword ptr [rbp - 0x30]
    rax = v9154;

    // 0x14200d523: sub r8, r10
    r8 = t295;

    // 0x14200d526: add r10, rax
    r10 = t296;

    // 0x14200d529: sub r8, rax
    r8 = t297;

    // 0x14200d52c: sub r9, rax
    r9 = t298;

    // 0x14200d52f: mov rax, r11
    rax = v8995;

    // 0x14200d532: imul rax, r8
    rax = t299;

    // 0x14200d536: add r10, rax
    r10 = t300;

    // 0x14200d539: sub r9, rax
    r9 = t301;

    // 0x14200d53c: sub r8, rax
    r8 = t302;

    // 0x14200d53f: imul r9, r14
    r9 = v9212;

    // 0x14200d543: add r10, r9
    r10 = t303;

    // 0x14200d546: sub r8, r9
    r8 = t304;

    // 0x14200d549: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8271;

    // 0x14200d550: imul r8, r14
    r8 = t305;

    // 0x14200d554: add r8, r10
    r8 = t306;

    // 0x14200d568: imul rax, rcx
    rax = t307;

    // 0x14200d56c: add rax, qword ptr [rbp - 0x78]
    rax = t308;

    // 0x14200d570: sub rdx, rdi
    rdx = t309;

    // 0x14200d573: add rax, rdi
    rax = t310;

    // 0x14200d576: mov rcx, rdx
    rcx = v9287;

    // 0x14200d579: mov r10, qword ptr [rbp - 0x58]
    r10 = v6874;

    // 0x14200d581: sub rsi, rcx
    rsi = v9043;

    // 0x14200d584: sub rdx, rcx
    rdx = v9287;

    // 0x14200d587: add rax, rcx
    rax = v9295;

    // 0x14200d58a: imul rsi, r13
    rsi = v9311;

    // 0x14200d58e: sub rdx, rsi
    rdx = t311;

    // 0x14200d591: add rax, rsi
    rax = t312;

    // 0x14200d594: imul rdx, r15
    rdx = t313;

    // 0x14200d598: add rax, rdx
    rax = t314;

    // 0x14200d5b0: mov r8, qword ptr [rbp - 0x128]
    r8 = v3103;

    // 0x14200d5b7: imul rdx, r8
    rdx = t315;

    // 0x14200d5c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5676;

    // 0x14200d5d1: or rdi, qword ptr [rbp - 0x120]
    rdi = v3696;

    // 0x14200d5d8: or rdi, r11
    rdi = v8995;

    // 0x14200d5db: mov rsi, rdi
    rsi = v9421;

    // 0x14200d5de: mov r9, rdi
    r9 = v9421;

    // 0x14200d5e1: imul rsi, r8
    rsi = t316;

    // 0x14200d5ef: mov rcx, rsi
    rcx = v9432;

    // 0x14200d5f2: imul rcx, rdi
    rcx = t317;

    // 0x14200d5f6: add rcx, rdx
    rcx = t318;

    // 0x14200d5f9: imul rsi, rax
    rsi = t319;

    // 0x14200d601: imul rax, r8
    rax = t320;

    // 0x14200d605: imul r8, rdi
    r8 = t321;

    // 0x14200d609: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3116;

    // 0x14200d610: add rax, rdx
    rax = t322;

    // 0x14200d613: add rax, rsi
    rax = t323;

    // 0x14200d616: add r8, rsi
    r8 = t324;

    // 0x14200d619: mov rsi, r8
    rsi = v9484;

    // 0x14200d61c: mov r12, qword ptr [rbp - 0x20]
    r12 = v6707;

    // 0x14200d620: imul rax, r12
    rax = v9476;

    // 0x14200d624: add rcx, rax
    rcx = t325;

    // 0x14200d627: sub rsi, rax
    rsi = t326;

    // 0x14200d62a: imul rsi, r14
    rsi = t327;

    // 0x14200d62e: add rsi, rcx
    rsi = t328;

    // 0x14200d638: and r9d, dword ptr [rbp - 0xa8]
    r9 = t329;

    // 0x14200d63f: mov al, byte ptr [rbp - 0x90]
    rax = t330;

    // 0x14200d645: or al, byte ptr [rbp - 1]
    rax = t330;

    // 0x14200d648: or r9d, r10d
    r9 = t329;

    // 0x14200d64e: and eax, r9d
    rax = t331;

    // 0x14200d651: mov rcx, rdx
    rcx = v9466;

    // 0x14200d654: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5731;

    // 0x14200d65b: sub rcx, rdx
    rcx = v9573;

    // 0x14200d65e: and eax, 1
    rax = t332;

    // 0x14200d661: or eax, r15d
    rax = t333;

    // 0x14200d664: imul rax, rcx
    rax = t334;

    // 0x14200d668: add rax, rdx
    rax = v9601;

    // 0x14200d67c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x14200d686: mov r9, qword ptr [rbp - 0x30]
    r9 = v5796;

    // 0x14200d68a: imul rax, r9
    rax = v9628;

    // 0x14200d6ab: add rsi, qword ptr [rbp - 0xe0]
    rsi = t335;

    // 0x14200d6b2: imul rsi, r11
    rsi = t336;

    // 0x14200d6b6: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6905;

    // 0x14200d6c0: sub rdi, rsi
    rdi = t337;

    // 0x14200d6c3: mov r8, rdi
    r8 = v9692;

    // 0x14200d6d0: add rdi, r8
    rdi = t338;

    // 0x14200d6d3: add rdx, qword ptr [rbp - 0x98]
    rdx = t339;

    // 0x14200d6de: sub rdx, rsi
    rdx = t340;

    // 0x14200d6e1: sub rdx, rdi
    rdx = v9724;

    // 0x14200d6ee: add r8, rdx
    r8 = t341;

    // 0x14200d6f1: add rsi, rax
    rsi = t342;

    // 0x14200d6f4: add rsi, rdi
    rsi = v9750;

    // 0x14200d701: add rax, rsi
    rax = t343;

    // 0x14200d704: imul r8, r15
    r8 = t344;

    // 0x14200d708: add rax, r8
    rax = t345;

    // 0x14200d712: add rcx, qword ptr [rbp - 0x108]
    rcx = t346;

    // 0x14200d72a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5500;

    // 0x14200d72e: imul rax, rdx
    rax = t347;

    // 0x14200d73c: imul rcx, rdx
    rcx = t348;

    // 0x14200d74a: lea rsi, [rcx + rdx]
    rsi = t349;

    // 0x14200d74e: imul rsi, r9
    rsi = v9834;

    // 0x14200d752: sub rcx, rsi
    rcx = t350;

    // 0x14200d75f: lea rdi, [rcx + r9]
    rdi = t351;

    // 0x14200d763: imul rdi, r11
    rdi = t352;

    // 0x14200d767: sub rcx, rdi
    rcx = t353;

    // 0x14200d774: add r8, rcx
    r8 = t354;

    // 0x14200d777: imul r8, r12
    r8 = v9866;

    // 0x14200d77b: sub rcx, r8
    rcx = t355;

    // 0x14200d77e: add rdx, rcx
    rdx = t356;

    // 0x14200d785: sub rcx, rdx
    rcx = v9878;

    // 0x14200d792: add r10, rcx
    r10 = t357;

    // 0x14200d795: imul r10, qword ptr [rbp - 0x10]
    r10 = v9908;

    // 0x14200d79a: sub rcx, r10
    rcx = t358;

    // 0x14200d79d: add rcx, r9
    rcx = t359;

    // 0x14200d7a0: imul rcx, r15
    rcx = t360;

    // 0x14200d7a4: add rax, qword ptr [rbp - 0x70]
    rax = t361;

    // 0x14200d7a8: add rax, rsi
    rax = t362;

    // 0x14200d7ab: add rax, rdi
    rax = t363;

    // 0x14200d7ae: add rax, r8
    rax = t364;

    // 0x14200d7b1: add rax, rdx
    rax = v9964;

    // 0x14200d7b4: add rax, r10
    rax = t365;

    // 0x14200d7b7: add rax, rcx
    rax = t366;

    // 0x14200d7c4: add rcx, rax
    rcx = t367;

    // 0x14200d7c7: add rcx, qword ptr [rbp - 0x28]
    rcx = t368;

    // 0x14200d7cb: mov r12, rbx
    r12 = v9095;

    // 0x14200d7d5: pop rbp
    rbp = v2057;

    // 0x1403c3442: mov rsp, r12
    rsp = v10014;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8792;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8805;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8818;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8831;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8844;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9087;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9254;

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
    rbx = v9359;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9520;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9605;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10048;

    // 0x14014ff7b: mov rax, rcx
    rax = v10042;

    // 0x14014ff88: mov r10, rsi
    r10 = v10176;

    // 0x14014ff8b: imul r10, r8
    r10 = t369;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10184;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t370;

    // 0x14014ff96: mov rcx, r10
    rcx = v10184;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t371;

    // 0x14014ff9d: shr rbx, cl
    rbx = t372;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10098;

    // 0x14014ffa3: xor rbx, r10
    rbx = t373;

    // 0x14014ffa6: imul rbx, r8
    rbx = t374;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t375;

    // 0x14014ffad: shl rax, 0x30
    rax = t376;

    // 0x14014ffb1: or rax, r9
    rax = t377;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t378;

    // 0x14014ffc9: neg rcx
    rcx = t379;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t380;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t381;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t382;

    // 0x14014fff8: imul rdx, rbx
    rdx = t383;

    // 0x140150003: sub r9, rdx
    r9 = t384;

    // 0x140150006: mov rdx, rax
    rdx = v10240;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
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
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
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
    *(uint8_t*)0x7fff001fee97 = t399;
    *(uint8_t*)0x7fff001fee96 = t400;
    *(uint8_t*)0x7fff001fee95 = t401;
    *(uint8_t*)0x7fff001fee94 = t402;
    *(uint8_t*)0x7fff001fee93 = t403;
    *(uint8_t*)0x7fff001fee92 = t404;
    *(uint8_t*)0x7fff001fee91 = t405;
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
    *(uint8_t*)0x7fff001feecf = t406;
    *(uint8_t*)0x7fff001feece = t407;
    *(uint8_t*)0x7fff001feecd = t408;
    *(uint8_t*)0x7fff001feecc = t409;
    *(uint8_t*)0x7fff001feecb = t410;
    *(uint8_t*)0x7fff001feeca = t411;
    *(uint8_t*)0x7fff001feec9 = t412;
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
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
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
    *(uint8_t*)0x7fff001fef2f = t420;
    *(uint8_t*)0x7fff001fef2e = t421;
    *(uint8_t*)0x7fff001fef2d = t422;
    *(uint8_t*)0x7fff001fef2c = t423;
    *(uint8_t*)0x7fff001fef2b = t424;
    *(uint8_t*)0x7fff001fef2a = t425;
    *(uint8_t*)0x7fff001fef29 = t426;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t427;
    *(uint8_t*)0x7fff001fef3e = t428;
    *(uint8_t*)0x7fff001fef3d = t429;
    *(uint8_t*)0x7fff001fef3c = t430;
    *(uint8_t*)0x7fff001fef3b = t431;
    *(uint8_t*)0x7fff001fef3a = t432;
    *(uint8_t*)0x7fff001fef39 = t433;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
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
    *(uint8_t*)0x7fff001fef67 = t441;
    *(uint8_t*)0x7fff001fef66 = t442;
    *(uint8_t*)0x7fff001fef65 = t443;
    *(uint8_t*)0x7fff001fef64 = t444;
    *(uint8_t*)0x7fff001fef63 = t445;
    *(uint8_t*)0x7fff001fef62 = t446;
    *(uint8_t*)0x7fff001fef61 = t447;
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
    *(uint8_t*)0x7fff001fef97 = t448;
    *(uint8_t*)0x7fff001fef96 = t449;
    *(uint8_t*)0x7fff001fef95 = t450;
    *(uint8_t*)0x7fff001fef94 = t451;
    *(uint8_t*)0x7fff001fef93 = t452;
    *(uint8_t*)0x7fff001fef92 = t453;
    *(uint8_t*)0x7fff001fef91 = t454;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t455;
    *(uint8_t*)0x7fff001fef9e = t456;
    *(uint8_t*)0x7fff001fef9d = t457;
    *(uint8_t*)0x7fff001fef9c = t458;
    *(uint8_t*)0x7fff001fef9b = t459;
    *(uint8_t*)0x7fff001fef9a = t460;
    *(uint8_t*)0x7fff001fef99 = t461;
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
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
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

    // 0x140491db1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417509eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417509fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14200c178: push rbp
    *(uint8_t*)0x7fff001fee37 = t441;
    *(uint8_t*)0x7fff001fee36 = t442;
    *(uint8_t*)0x7fff001fee35 = t443;
    *(uint8_t*)0x7fff001fee34 = t444;
    *(uint8_t*)0x7fff001fee33 = t445;
    *(uint8_t*)0x7fff001fee32 = t446;
    *(uint8_t*)0x7fff001fee31 = t447;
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
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x14200c1db: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x13d6daf935351b59;

    // 0x14200c1de: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14200c1ee: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x13d6daf935351b5a;

    // 0x14200c1f8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x14200c208: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2f366fb4bdf5b77e;

    // 0x14200c20f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x14200c21d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2f366fb4bdf5b77d;

    // 0x14200c23e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t476;
    *(uint8_t*)0x7fff001fed76 = t477;
    *(uint8_t*)0x7fff001fed75 = t478;
    *(uint8_t*)0x7fff001fed74 = t479;
    *(uint8_t*)0x7fff001fed73 = t480;
    *(uint8_t*)0x7fff001fed72 = t481;
    *(uint8_t*)0x7fff001fed71 = t482;
    *(uint64_t*)0x7fff001fed70 = v2982;

    // 0x14200c24a: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x14200c256: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t483;
    *(uint8_t*)0x7fff001fedee = t484;
    *(uint8_t*)0x7fff001feded = t485;
    *(uint8_t*)0x7fff001fedec = t486;
    *(uint8_t*)0x7fff001fedeb = t487;
    *(uint8_t*)0x7fff001fedea = t488;
    *(uint8_t*)0x7fff001fede9 = t489;
    *(uint64_t*)0x7fff001fede8 = v3008;

    // 0x14200c262: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t490;
    *(uint8_t*)0x7fff001fed7e = t491;
    *(uint8_t*)0x7fff001fed7d = t492;
    *(uint8_t*)0x7fff001fed7c = t493;
    *(uint8_t*)0x7fff001fed7b = t494;
    *(uint8_t*)0x7fff001fed7a = t495;
    *(uint8_t*)0x7fff001fed79 = t496;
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
    *(uint8_t*)0x7fff001fed1f = t497;
    *(uint8_t*)0x7fff001fed1e = t498;
    *(uint8_t*)0x7fff001fed1d = t499;
    *(uint8_t*)0x7fff001fed1c = t500;
    *(uint8_t*)0x7fff001fed1b = t501;
    *(uint8_t*)0x7fff001fed1a = t502;
    *(uint8_t*)0x7fff001fed19 = t503;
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
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x14200c2b4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v3090;

    // 0x14200c2c0: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t518;
    *(uint8_t*)0x7fff001fed0e = t519;
    *(uint8_t*)0x7fff001fed0d = t520;
    *(uint8_t*)0x7fff001fed0c = t521;
    *(uint8_t*)0x7fff001fed0b = t522;
    *(uint8_t*)0x7fff001fed0a = t523;
    *(uint8_t*)0x7fff001fed09 = t524;
    *(uint64_t*)0x7fff001fed08 = v3103;

    // 0x14200c2cf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t525;
    *(uint8_t*)0x7fff001fed06 = t526;
    *(uint8_t*)0x7fff001fed05 = t527;
    *(uint8_t*)0x7fff001fed04 = t528;
    *(uint8_t*)0x7fff001fed03 = t529;
    *(uint8_t*)0x7fff001fed02 = t530;
    *(uint8_t*)0x7fff001fed01 = t531;
    *(uint64_t*)0x7fff001fed00 = v3116;

    // 0x14200c2e0: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fecff = t532;
    *(uint8_t*)0x7fff001fecfe = t533;
    *(uint8_t*)0x7fff001fecfd = t534;
    *(uint8_t*)0x7fff001fecfc = t535;
    *(uint8_t*)0x7fff001fecfb = t536;
    *(uint8_t*)0x7fff001fecfa = t537;
    *(uint8_t*)0x7fff001fecf9 = t538;
    *(uint64_t*)0x7fff001fecf8 = v3075;

    // 0x14200c318: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001fecff = t483;
    *(uint8_t*)0x7fff001fecfe = t484;
    *(uint8_t*)0x7fff001fecfd = t485;
    *(uint8_t*)0x7fff001fecfc = t486;
    *(uint8_t*)0x7fff001fecfb = t487;
    *(uint8_t*)0x7fff001fecfa = t488;
    *(uint8_t*)0x7fff001fecf9 = t489;
    *(uint64_t*)0x7fff001fecf8 = v3008;

    // 0x14200c350: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fecff = t539;
    *(uint8_t*)0x7fff001fecfe = t540;
    *(uint8_t*)0x7fff001fecfd = t541;
    *(uint8_t*)0x7fff001fecfc = t542;
    *(uint8_t*)0x7fff001fecfb = t543;
    *(uint8_t*)0x7fff001fecfa = t544;
    *(uint8_t*)0x7fff001fecf9 = t545;
    *(uint64_t*)0x7fff001fecf8 = v3073;

    // 0x14200c388: mov qword ptr [rsi + rax], r15
    *(uint64_t*)0x7fff001fecf8 = v2995;

    // 0x14200c3c0: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001fecff = t490;
    *(uint8_t*)0x7fff001fecfe = t491;
    *(uint8_t*)0x7fff001fecfd = t492;
    *(uint8_t*)0x7fff001fecfc = t493;
    *(uint8_t*)0x7fff001fecfb = t494;
    *(uint8_t*)0x7fff001fecfa = t495;
    *(uint8_t*)0x7fff001fecf9 = t496;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x14200c3f8: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fecff = t518;
    *(uint8_t*)0x7fff001fecfe = t519;
    *(uint8_t*)0x7fff001fecfd = t520;
    *(uint8_t*)0x7fff001fecfc = t521;
    *(uint8_t*)0x7fff001fecfb = t522;
    *(uint8_t*)0x7fff001fecfa = t523;
    *(uint8_t*)0x7fff001fecf9 = t524;
    *(uint64_t*)0x7fff001fecf8 = v3103;

    // 0x14200c430: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fecff = t504;
    *(uint8_t*)0x7fff001fecfe = t505;
    *(uint8_t*)0x7fff001fecfd = t506;
    *(uint8_t*)0x7fff001fecfc = t507;
    *(uint8_t*)0x7fff001fecfb = t508;
    *(uint8_t*)0x7fff001fecfa = t509;
    *(uint8_t*)0x7fff001fecf9 = t510;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x14200c46c: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fecff = t546;
    *(uint8_t*)0x7fff001fecfe = t547;
    *(uint8_t*)0x7fff001fecfd = t548;
    *(uint8_t*)0x7fff001fecfc = t549;
    *(uint8_t*)0x7fff001fecfb = t550;
    *(uint8_t*)0x7fff001fecfa = t551;
    *(uint8_t*)0x7fff001fecf9 = t552;
    *(uint64_t*)0x7fff001fecf8 = v3565;

    // 0x14200c4a4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3621;

    // 0x14200c4c5: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fecf8 = v3651;

    // 0x14200c4e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa3ee3e40cba5c921;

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
    *(bytes<0>*)<sym> = 0xa3ee3e40cba5c922;

    // 0x14200c4fe: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xdb;
    *(uint8_t*)0x7fff001fedf6 = 0xda;
    *(uint8_t*)0x7fff001fedf5 = 0x88;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0x53;
    *(uint8_t*)0x7fff001fedf2 = 0x6;
    *(uint8_t*)0x7fff001fedf1 = 0xda;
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
    *(uint8_t*)0x7fff001fed87 = 0xd9;
    *(uint8_t*)0x7fff001fed86 = 0x5;
    *(uint8_t*)0x7fff001fed85 = 0xa5;
    *(uint8_t*)0x7fff001fed84 = 0x70;
    *(uint8_t*)0x7fff001fed83 = 0x7c;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v5261;

    // 0x14200c9ab: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x97;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0x69;
    *(uint8_t*)0x7fff001feda4 = 0x63;
    *(uint8_t*)0x7fff001feda3 = 0x62;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xe9;
    *(uint64_t*)0x7fff001feda0 = v5304;

    // 0x14200c9b5: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t553;
    *(uint8_t*)0x7fff001fed2e = t554;
    *(uint8_t*)0x7fff001fed2d = t555;
    *(uint8_t*)0x7fff001fed2c = t556;
    *(uint8_t*)0x7fff001fed2b = t557;
    *(uint8_t*)0x7fff001fed2a = t558;
    *(uint8_t*)0x7fff001fed29 = t559;
    *(uint64_t*)0x7fff001fed28 = v5319;

    // 0x14200ca04: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fecff = 0x68;
    *(uint8_t*)0x7fff001fecfe = 0x28;
    *(uint8_t*)0x7fff001fecfd = 0xe5;
    *(uint8_t*)0x7fff001fecfc = 0xa1;
    *(uint8_t*)0x7fff001fecfb = 0x67;
    *(uint8_t*)0x7fff001fecfa = 0xd6;
    *(uint8_t*)0x7fff001fecf9 = 0x8;
    *(uint64_t*)0x7fff001fecf8 = v5284;

    // 0x14200ca1e: cmp r14, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x14200ca51: and r14d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x14200ca54: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t562;
    *(uint8_t*)0x7fff001fedfe = t563;
    *(uint8_t*)0x7fff001fedfd = t564;
    *(uint8_t*)0x7fff001fedfc = t565;
    *(uint8_t*)0x7fff001fedfb = t566;
    *(uint8_t*)0x7fff001fedfa = t567;
    *(uint8_t*)0x7fff001fedf9 = t568;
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
    *(bytes<0>*)<sym> = t569;

    // 0x14200cb8f: and ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x14200cb97: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5731;

    // 0x14200cbb0: cmp r9d, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x14200cbb7: add r8d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x14200cbbd: and edx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x14200cbd2: add eax, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x14200cbd8: cmp ebx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x14200cbe0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t576;

    // 0x14200cbea: and edx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14200cbec: or edx, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x14200cbef: add edx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x14200cc60: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t580;
    *(uint8_t*)0x7fff001fed56 = t581;
    *(uint8_t*)0x7fff001fed55 = t582;
    *(uint8_t*)0x7fff001fed54 = t583;
    *(uint8_t*)0x7fff001fed53 = t584;
    *(uint8_t*)0x7fff001fed52 = t585;
    *(uint8_t*)0x7fff001fed51 = t586;
    *(uint64_t*)0x7fff001fed50 = v6187;

    // 0x14200cd33: cmp r9, rax
    *(bytes<0>*)<sym> = t587;

    // 0x14200cd3e: movzx eax, dl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x14200cd41: and ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14200cd46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t591;
    *(uint8_t*)0x7fff001fee1e = t592;
    *(uint8_t*)0x7fff001fee1d = t593;
    *(uint8_t*)0x7fff001fee1c = t594;
    *(uint8_t*)0x7fff001fee1b = t595;
    *(uint8_t*)0x7fff001fee1a = t596;
    *(uint8_t*)0x7fff001fee19 = t597;
    *(uint64_t*)0x7fff001fee18 = v6452;

    // 0x14200ce05: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t598;
    *(uint8_t*)0x7fff001fedb6 = t599;
    *(uint8_t*)0x7fff001fedb5 = t600;
    *(uint8_t*)0x7fff001fedb4 = t601;
    *(uint8_t*)0x7fff001fedb3 = t602;
    *(uint8_t*)0x7fff001fedb2 = t603;
    *(uint8_t*)0x7fff001fedb1 = t604;
    *(uint64_t*)0x7fff001fedb0 = v6659;

    // 0x14200ce1d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6707;

    // 0x14200ce3b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6516;

    // 0x14200ce73: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x517f030f4ce0a0ab;

    // 0x14200ceaa: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6874;

    // 0x14200ceb8: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xf2;
    *(uint8_t*)0x7fff001fed5e = 0x3b;
    *(uint8_t*)0x7fff001fed5d = 0xd0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xe8;
    *(uint8_t*)0x7fff001fed5a = 0xfb;
    *(uint8_t*)0x7fff001fed59 = 0x6;
    *(uint64_t*)0x7fff001fed58 = v6905;

    // 0x14200cee0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t605;
    *(uint8_t*)0x7fff001fedae = t606;
    *(uint8_t*)0x7fff001fedad = t607;
    *(uint8_t*)0x7fff001fedac = t608;
    *(uint8_t*)0x7fff001fedab = t609;
    *(uint8_t*)0x7fff001fedaa = t610;
    *(uint8_t*)0x7fff001feda9 = t611;
    *(uint64_t*)0x7fff001feda8 = v6963;

    // 0x14200cfef: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7268;

    // 0x14200d038: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7343;

    // 0x14200d03c: and ebx, edx
    *(bytes<0>*)<sym> = t612;

    // 0x14200d048: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t613;
    *(uint8_t*)0x7fff001fed9e = t614;
    *(uint8_t*)0x7fff001fed9d = t615;
    *(uint8_t*)0x7fff001fed9c = t616;
    *(uint8_t*)0x7fff001fed9b = t617;
    *(uint8_t*)0x7fff001fed9a = t618;
    *(uint8_t*)0x7fff001fed99 = t619;
    *(uint64_t*)0x7fff001fed98 = v7377;

    // 0x14200d097: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t620;
    *(uint8_t*)0x7fff001fede6 = t621;
    *(uint8_t*)0x7fff001fede5 = t622;
    *(uint8_t*)0x7fff001fede4 = t623;
    *(uint8_t*)0x7fff001fede3 = t624;
    *(uint8_t*)0x7fff001fede2 = t625;
    *(uint8_t*)0x7fff001fede1 = t626;
    *(uint64_t*)0x7fff001fede0 = v7359;

    // 0x14200d09e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t627;
    *(uint8_t*)0x7fff001fee0e = t628;
    *(uint8_t*)0x7fff001fee0d = t629;
    *(uint8_t*)0x7fff001fee0c = t630;
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint64_t*)0x7fff001fee08 = v7506;

    // 0x14200d19a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t634;
    *(uint8_t*)0x7fff001fedae = t635;
    *(uint8_t*)0x7fff001fedad = t636;
    *(uint8_t*)0x7fff001fedac = t637;
    *(uint8_t*)0x7fff001fedab = t638;
    *(uint8_t*)0x7fff001fedaa = t639;
    *(uint8_t*)0x7fff001feda9 = t640;
    *(uint64_t*)0x7fff001feda8 = v7862;

    // 0x14200d1e0: and r8d, 0x34896cb
    *(bytes<0>*)<sym> = t641;

    // 0x14200d1e7: cmp rdi, rdx
    *(bytes<0>*)<sym> = t642;

    // 0x14200d1ea: adc eax, 0
    *(bytes<0>*)<sym> = t643;

    // 0x14200d1f0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x14200d1f3: sbb eax, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x14200d1f6: add eax, 0x3a44b65
    *(bytes<0>*)<sym> = t646;

    // 0x14200d21e: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8035;

    // 0x14200d26b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t647;
    *(uint8_t*)0x7fff001fed76 = t648;
    *(uint8_t*)0x7fff001fed75 = t649;
    *(uint8_t*)0x7fff001fed74 = t650;
    *(uint8_t*)0x7fff001fed73 = t651;
    *(uint8_t*)0x7fff001fed72 = t652;
    *(uint8_t*)0x7fff001fed71 = t653;
    *(uint64_t*)0x7fff001fed70 = v8144;

    // 0x14200d2c4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t654;
    *(uint8_t*)0x7fff001fedb6 = t655;
    *(uint8_t*)0x7fff001fedb5 = t656;
    *(uint8_t*)0x7fff001fedb4 = t657;
    *(uint8_t*)0x7fff001fedb3 = t658;
    *(uint8_t*)0x7fff001fedb2 = t659;
    *(uint8_t*)0x7fff001fedb1 = t660;
    *(uint64_t*)0x7fff001fedb0 = v8252;

    // 0x14200d2cb: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t661;
    *(uint8_t*)0x7fff001fed96 = t662;
    *(uint8_t*)0x7fff001fed95 = t663;
    *(uint8_t*)0x7fff001fed94 = t664;
    *(uint8_t*)0x7fff001fed93 = t665;
    *(uint8_t*)0x7fff001fed92 = t666;
    *(uint8_t*)0x7fff001fed91 = t667;
    *(uint64_t*)0x7fff001fed90 = v8271;

    // 0x14200d2dc: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t668;
    *(uint8_t*)0x7fff001fedee = t669;
    *(uint8_t*)0x7fff001feded = t670;
    *(uint8_t*)0x7fff001fedec = t671;
    *(uint8_t*)0x7fff001fedeb = t672;
    *(uint8_t*)0x7fff001fedea = t673;
    *(uint8_t*)0x7fff001fede9 = t674;
    *(uint64_t*)0x7fff001fede8 = v8300;

    // 0x14200d2f5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t675;
    *(uint8_t*)0x7fff001fed7e = t676;
    *(uint8_t*)0x7fff001fed7d = t677;
    *(uint8_t*)0x7fff001fed7c = t678;
    *(uint8_t*)0x7fff001fed7b = t679;
    *(uint8_t*)0x7fff001fed7a = t680;
    *(uint8_t*)0x7fff001fed79 = t681;
    *(uint64_t*)0x7fff001fed78 = v8335;

    // 0x14200d31c: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200d327: cmp rdi, rsi
    *(bytes<0>*)<sym> = v8378;

    // 0x14200d33c: or eax, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x14200d33e: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t682;

    // 0x14200d359: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8492;

    // 0x14200d365: mov edi, esi
    *(bytes<0>*)<sym> = t683;

    // 0x14200d367: and edi, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x14200d369: and edx, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x14200d37f: mov r11d, r10d
    *(bytes<0>*)<sym> = t686;

    // 0x14200d382: and r11d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x14200d385: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t686;

    // 0x14200d389: or r10d, r9d
    *(bytes<0>*)<sym> = t686;

    // 0x14200d38e: cmp edi, edx
    *(bytes<0>*)<sym> = t688;

    // 0x14200d397: cmp r8d, edx
    *(bytes<0>*)<sym> = t689;

    // 0x14200d39e: add r14d, esi
    *(bytes<0>*)<sym> = t690;

    // 0x14200d3a4: and edx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x14200d3a6: sub r14d, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x14200d3a9: sub r14d, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x14200d3ac: and ecx, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x14200d3c4: or r14d, edi
    *(bytes<0>*)<sym> = t695;

    // 0x14200d3c9: cmp r11d, edx
    *(bytes<0>*)<sym> = t696;

    // 0x14200d3cf: add r9d, esi
    *(bytes<0>*)<sym> = t697;

    // 0x14200d3d5: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t698;

    // 0x14200d3e0: and r11d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x14200d3e3: or r11d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x14200d3e8: cmp ecx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x14200d3f5: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t702;
    *(uint8_t*)0x7fff001fee46 = t703;
    *(uint8_t*)0x7fff001fee45 = t704;
    *(uint8_t*)0x7fff001fee44 = t705;
    *(uint8_t*)0x7fff001fee43 = t706;
    *(uint8_t*)0x7fff001fee42 = t707;
    *(uint8_t*)0x7fff001fee41 = t708;
    *(uint64_t*)0x7fff001fee40 = v8779;

    // 0x14200d3ff: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t709;
    *(uint8_t*)0x7fff001fee4e = t710;
    *(uint8_t*)0x7fff001fee4d = t711;
    *(uint8_t*)0x7fff001fee4c = t712;
    *(uint8_t*)0x7fff001fee4b = t713;
    *(uint8_t*)0x7fff001fee4a = t714;
    *(uint8_t*)0x7fff001fee49 = t715;
    *(uint64_t*)0x7fff001fee48 = v8792;

    // 0x14200d40a: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t716;
    *(uint8_t*)0x7fff001fee76 = t717;
    *(uint8_t*)0x7fff001fee75 = t718;
    *(uint8_t*)0x7fff001fee74 = t719;
    *(uint8_t*)0x7fff001fee73 = t720;
    *(uint8_t*)0x7fff001fee72 = t721;
    *(uint8_t*)0x7fff001fee71 = t722;
    *(uint64_t*)0x7fff001fee70 = v8805;

    // 0x14200d412: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t723;
    *(uint8_t*)0x7fff001fee8e = t724;
    *(uint8_t*)0x7fff001fee8d = t725;
    *(uint8_t*)0x7fff001fee8c = t726;
    *(uint8_t*)0x7fff001fee8b = t727;
    *(uint8_t*)0x7fff001fee8a = t728;
    *(uint8_t*)0x7fff001fee89 = t729;
    *(uint64_t*)0x7fff001fee88 = v8818;

    // 0x14200d41a: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t730;
    *(uint8_t*)0x7fff001fee96 = t731;
    *(uint8_t*)0x7fff001fee95 = t732;
    *(uint8_t*)0x7fff001fee94 = t733;
    *(uint8_t*)0x7fff001fee93 = t734;
    *(uint8_t*)0x7fff001fee92 = t735;
    *(uint8_t*)0x7fff001fee91 = t736;
    *(uint64_t*)0x7fff001fee90 = v8831;

    // 0x14200d425: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t737;
    *(uint8_t*)0x7fff001feece = t738;
    *(uint8_t*)0x7fff001feecd = t739;
    *(uint8_t*)0x7fff001feecc = t740;
    *(uint8_t*)0x7fff001feecb = t741;
    *(uint8_t*)0x7fff001feeca = t742;
    *(uint8_t*)0x7fff001feec9 = t743;
    *(uint64_t*)0x7fff001feec8 = v8844;

    // 0x14200d42f: add r10d, r15d
    *(bytes<0>*)<sym> = t744;

    // 0x14200d432: neg r10d
    *(bytes<0>*)<sym> = t745;

    // 0x14200d437: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t746;

    // 0x14200d441: and ecx, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x14200d444: or ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x14200d446: add ecx, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x14200d449: add r13d, edi
    *(bytes<0>*)<sym> = t695;

    // 0x14200d44c: add r13d, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x14200d44f: sub r13d, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x14200d4d8: mov qword ptr [r9 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t752;
    *(uint8_t*)0x7fff001fef2e = t753;
    *(uint8_t*)0x7fff001fef2d = t754;
    *(uint8_t*)0x7fff001fef2c = t755;
    *(uint8_t*)0x7fff001fef2b = t756;
    *(uint8_t*)0x7fff001fef2a = t757;
    *(uint8_t*)0x7fff001fef29 = t758;
    *(uint64_t*)0x7fff001fef28 = v9087;

    // 0x14200d557: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t759;
    *(uint8_t*)0x7fff001fef36 = t760;
    *(uint8_t*)0x7fff001fef35 = t761;
    *(uint8_t*)0x7fff001fef34 = t762;
    *(uint8_t*)0x7fff001fef33 = t763;
    *(uint8_t*)0x7fff001fef32 = t764;
    *(uint8_t*)0x7fff001fef31 = t765;
    *(uint64_t*)0x7fff001fef30 = v9254;

    // 0x14200d59b: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t766;
    *(uint8_t*)0x7fff001fef96 = t767;
    *(uint8_t*)0x7fff001fef95 = t768;
    *(uint8_t*)0x7fff001fef94 = t769;
    *(uint8_t*)0x7fff001fef93 = t770;
    *(uint8_t*)0x7fff001fef92 = t771;
    *(uint8_t*)0x7fff001fef91 = t772;
    *(uint64_t*)0x7fff001fef90 = v9359;

    // 0x14200d5bd: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v5760;

    // 0x14200d631: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t773;
    *(uint8_t*)0x7fff001fef9e = t774;
    *(uint8_t*)0x7fff001fef9d = t775;
    *(uint8_t*)0x7fff001fef9c = t776;
    *(uint8_t*)0x7fff001fef9b = t777;
    *(uint8_t*)0x7fff001fef9a = t778;
    *(uint8_t*)0x7fff001fef99 = t779;
    *(uint64_t*)0x7fff001fef98 = v9520;

    // 0x14200d638: and r9d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t780;

    // 0x14200d64e: and eax, r9d
    *(bytes<0>*)<sym> = t781;

    // 0x14200d65e: and eax, 1
    *(bytes<0>*)<sym> = t782;

    // 0x14200d661: or eax, r15d
    *(bytes<0>*)<sym> = t783;

    // 0x14200d66b: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v9605;

    // 0x14200d70b: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint8_t*)0x7fff001fefdb = t795;
    *(uint8_t*)0x7fff001fefda = t796;
    *(uint8_t*)0x7fff001fefd9 = t797;
    *(uint64_t*)0x7fff001fefd8 = v9780;

    // 0x14200d719: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t798;
    *(uint8_t*)0x7fff001fefe6 = t799;
    *(uint8_t*)0x7fff001fefe5 = t800;
    *(uint8_t*)0x7fff001fefe4 = t801;
    *(uint8_t*)0x7fff001fefe3 = t802;
    *(uint8_t*)0x7fff001fefe2 = t803;
    *(uint8_t*)0x7fff001fefe1 = t804;
    *(uint64_t*)0x7fff001fefe0 = v9799;

    // 0x1403c3445: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1403c344a;

    // 0x1403c3452: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1403c3456;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t805;
    *(uint8_t*)0x7fff001feff6 = t806;
    *(uint8_t*)0x7fff001feff5 = t807;
    *(uint8_t*)0x7fff001feff4 = t808;
    *(uint8_t*)0x7fff001feff3 = t809;
    *(uint8_t*)0x7fff001feff2 = t810;
    *(uint8_t*)0x7fff001feff1 = t811;
    *(uint64_t*)0x7fff001feff0 = v10054;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t812;
    *(uint8_t*)0x7fff001fefee = t813;
    *(uint8_t*)0x7fff001fefed = t814;
    *(uint8_t*)0x7fff001fefec = t815;
    *(uint8_t*)0x7fff001fefeb = t816;
    *(uint8_t*)0x7fff001fefea = t817;
    *(uint8_t*)0x7fff001fefe9 = t818;
    *(uint64_t*)0x7fff001fefe8 = v10062;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t819;
    *(uint8_t*)0x7fff001fefe6 = t820;
    *(uint8_t*)0x7fff001fefe5 = t821;
    *(uint8_t*)0x7fff001fefe4 = t822;
    *(uint8_t*)0x7fff001fefe3 = t823;
    *(uint8_t*)0x7fff001fefe2 = t824;
    *(uint8_t*)0x7fff001fefe1 = t825;
    *(uint64_t*)0x7fff001fefe0 = v10094;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t826;
    *(uint8_t*)0x7fff001fefde = t827;
    *(uint8_t*)0x7fff001fefdd = t828;
    *(uint8_t*)0x7fff001fefdc = t829;
    *(uint8_t*)0x7fff001fefdb = t830;
    *(uint8_t*)0x7fff001fefda = t831;
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint64_t*)0x7fff001fefd8 = v10092;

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
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;
```
