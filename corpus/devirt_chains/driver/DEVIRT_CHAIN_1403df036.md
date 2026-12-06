# Devirtualized pseudocode — chain driver_1403df036

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403df036` |
| seed | `0x25b840421c347772` |
| insns_emulated | `3653` |
| expected_insns | `1061` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 6457 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1518 |
| constant-only writes after fold  | 1518 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 796 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c6
```

## CSE common sub-expressions

```
    t1 = (v4444 - v4144)
    t2 = (v4349 + v4446)
    t3 = (v4465 - v4373)
    t4 = (v4473 - v4408)
    t5 = (v4516 + v4524)
    t6 = (v5745 ^ v5741)
    t7 = (v5747 * v5741)
    t8 = (v5758 >> 0x3c)
    t9 = (v5767 >> 0x20)
   t10 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
   t11 = (v5776 ^ v5754)
   t12 = (v5793 * v5741)
   t13 = (v5806 ^ v5804)
   t14 = (v5810 * v5804)
   t15 = (v5821 >> 0x3c)
   t16 = (v5830 >> 0x20)
   t17 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
   t18 = (v5839 ^ v5817)
   t19 = (v5846 * v5804)
   t20 = concat(extract<63:8>(v5823), 0x0)
   t21 = (v5853 ^ v5800)
   t22 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
   t23 = (v5988 ^ v5986)
   t24 = (v5990 * v5986)
   t25 = (v6001 >> 0x3c)
   t26 = (v6010 >> 0x20)
   t27 = (v6012 >> (zext<64>(extract<7:0>(v6003)) & 0x3f))
   t28 = (v6019 ^ v5997)
   t29 = (v6026 * v5986)
   t30 = (v6033 ^ v5800)
   t31 = concat(0xe457be0741f230, ((v6052 == 1) ? 0x1 : 0x0))
   t32 = (v6062 ^ v6060)
   t33 = (v6064 * v6060)
   t34 = (v6075 >> 0x3c)
   t35 = (v6084 >> 0x20)
   t36 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t37 = (v6093 ^ v6071)
   t38 = (v6100 * v6060)
   t39 = zext<?>(v6111)
   t40 = concat(extract<63:8>(v6112), (((v5969 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)))
   t41 = concat(extract<63:8>(v6112), ((((v5969 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)) & 0x1))
   t42 = (v6107 ^ v5800)
   t43 = concat(0x0, ((v6150 == 1) ? 0x1 : 0x0))
   t44 = (v6156 ^ v6154)
   t45 = (v6158 * v6154)
   t46 = (v6169 >> 0x3c)
   t47 = (v6180 >> 0x20)
   t48 = (v6182 >> (zext<64>(extract<7:0>(v6171)) & 0x3f))
   t49 = (v6189 ^ v6165)
   t50 = (v6213 * v6154)
   t51 = (v6220 ^ v5800)
   t52 = (v6242 - v5918)
   t53 = (v6244 - v5483)
   t54 = (v6260 - v5943)
   t55 = (v6276 + v6268)
   t56 = zext<?>(v6313)
   t57 = zext<?>(v6316)
   t58 = (v6278 * v6317)
   t59 = (v6304 + v6324)
   t60 = (v3493 + v4236)
   t61 = (v6436 - v6424)
   t62 = (v6446 - v6489)
   t63 = (v6501 + v6493)
   t64 = (v6428 + v6489)
   t65 = (v6511 + v6531)
   t66 = -(v6531)
   t67 = (v6543 * v6328)
   t68 = (v6551 + v6535)
   t69 = concat(extract<63:8>(v6535), 0x0)
   t70 = concat(0x0, (((v6150 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, ((((v6150 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)) & 0x1))
   t72 = zext<?>(v6730)
   t73 = zext<?>(v6735)
   t74 = zext<?>(v6750)
   t75 = (v6880 - v6851)
   t76 = (v6931 | v6945)
   t77 = (v6896 * v6954)
   t78 = (v6961 + v6872)
   t79 = (v6938 | v6945)
   t80 = (v6989 * v6987)
   t81 = (v6995 + v6991)
   t82 = (v6997 * v3309)
   t83 = (v7131 * v6954)
   t84 = (v7184 & 0xffffffffffff0000)
   t85 = (v7193 | v7186)
   t86 = (v7182 - v7195)
   t87 = (v7256 + v3862)
   t88 = (v7292 - v7232)
   t89 = (v7294 - v7272)
   t90 = (v7322 + v7314)
   t91 = (v7341 - v7334)
   t92 = (v7351 + v7343)
   t93 = (v7222 * v6954)
   t94 = (v7369 * v6954)
   t95 = (v7324 * v6954)
   t96 = (v7353 * v6954)
   t97 = (v7391 * v7174)
   t98 = (v7398 + v6830)
   t99 = (v7361 + v7427)
  t100 = (v7454 + v7381)
  t101 = (v7481 + v7383)
  t102 = (v7510 + v7387)
  t103 = (v7658 + v7650)
  t104 = (v7668 + v7650)
  t105 = (v7650 + v3309)
  t106 = (v7642 + v7688)
  t107 = (v7670 - v7688)
  t108 = (v7678 - v7688)
  t109 = (v7692 + v7718)
  t110 = (v7708 - v7718)
  t111 = (v7700 - v7718)
  t112 = (v7722 + v7748)
  t113 = (v7738 - v7748)
  t114 = (v7760 * v7768)
  t115 = (v7770 + v7752)
  t116 = (v7928 - v7904)
  t117 = (v7930 - v7924)
  t118 = (v7948 + v7946)
  t119 = (v7950 * v7768)
  t120 = (v7980 + v7966)
  t121 = (v8123 * v7768)
  t122 = (v8175 + v8131)
  t123 = (v8191 + v8183)
  t124 = (v8193 + v6341)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v3296)
  t210 = extract<55:48>(v3296)
  t211 = extract<47:40>(v3296)
  t212 = extract<39:32>(v3296)
  t213 = extract<31:24>(v3296)
  t214 = extract<23:16>(v3296)
  t215 = extract<15:8>(v3296)
  t216 = extract<63:56>(v3309)
  t217 = extract<55:48>(v3309)
  t218 = extract<47:40>(v3309)
  t219 = extract<39:32>(v3309)
  t220 = extract<31:24>(v3309)
  t221 = extract<23:16>(v3309)
  t222 = extract<15:8>(v3309)
  t223 = extract<63:56>(v3363)
  t224 = extract<55:48>(v3363)
  t225 = extract<47:40>(v3363)
  t226 = extract<39:32>(v3363)
  t227 = extract<31:24>(v3363)
  t228 = extract<23:16>(v3363)
  t229 = extract<15:8>(v3363)
  t230 = extract<63:56>(v3376)
  t231 = extract<55:48>(v3376)
  t232 = extract<47:40>(v3376)
  t233 = extract<39:32>(v3376)
  t234 = extract<31:24>(v3376)
  t235 = extract<23:16>(v3376)
  t236 = extract<15:8>(v3376)
  t237 = extract<63:56>(v3389)
  t238 = extract<55:48>(v3389)
  t239 = extract<47:40>(v3389)
  t240 = extract<39:32>(v3389)
  t241 = extract<31:24>(v3389)
  t242 = extract<23:16>(v3389)
  t243 = extract<15:8>(v3389)
  t244 = extract<63:56>(v3402)
  t245 = extract<55:48>(v3402)
  t246 = extract<47:40>(v3402)
  t247 = extract<39:32>(v3402)
  t248 = extract<31:24>(v3402)
  t249 = extract<23:16>(v3402)
  t250 = extract<15:8>(v3402)
  t251 = extract<63:56>(v3415)
  t252 = extract<55:48>(v3415)
  t253 = extract<47:40>(v3415)
  t254 = extract<39:32>(v3415)
  t255 = extract<31:24>(v3415)
  t256 = extract<23:16>(v3415)
  t257 = extract<15:8>(v3415)
  t258 = extract<63:56>(v3454)
  t259 = extract<55:48>(v3454)
  t260 = extract<47:40>(v3454)
  t261 = extract<39:32>(v3454)
  t262 = extract<31:24>(v3454)
  t263 = extract<23:16>(v3454)
  t264 = extract<15:8>(v3454)
  t265 = extract<63:56>(v3493)
  t266 = extract<55:48>(v3493)
  t267 = extract<47:40>(v3493)
  t268 = extract<39:32>(v3493)
  t269 = extract<31:24>(v3493)
  t270 = extract<23:16>(v3493)
  t271 = extract<15:8>(v3493)
  t272 = extract<63:56>((v3493 + v4236))
  t273 = extract<55:48>((v3493 + v4236))
  t274 = extract<47:40>((v3493 + v4236))
  t275 = extract<39:32>((v3493 + v4236))
  t276 = extract<31:24>((v3493 + v4236))
  t277 = extract<23:16>((v3493 + v4236))
  t278 = extract<15:8>((v3493 + v4236))
  t279 = extract<63:56>(v4446)
  t280 = extract<55:48>(v4446)
  t281 = extract<47:40>(v4446)
  t282 = extract<39:32>(v4446)
  t283 = extract<31:24>(v4446)
  t284 = extract<23:16>(v4446)
  t285 = extract<15:8>(v4446)
  t286 = (v5947 - v5954)
  t287 = (v6037 - v6044)
  t288 = ((v6052 == 1) ? 0x1 : 0x0)
  t289 = extract<31:0>(v5973)
  t290 = (v6128 - v6135)
  t291 = extract<63:56>(v6224)
  t292 = extract<55:48>(v6224)
  t293 = extract<47:40>(v6224)
  t294 = extract<39:32>(v6224)
  t295 = extract<31:24>(v6224)
  t296 = extract<23:16>(v6224)
  t297 = extract<15:8>(v6224)
  t298 = ((((v5969 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)) & 0x1)
  t299 = zext<?>(v6312)
  t300 = (v6313 & extract<31:0>(v6152))
  t301 = extract<63:56>(v6317)
  t302 = extract<55:48>(v6317)
  t303 = extract<47:40>(v6317)
  t304 = extract<39:32>(v6317)
  t305 = extract<31:24>(v6316)
  t306 = extract<23:16>(v6316)
  t307 = extract<15:8>(v6316)
  t308 = extract<63:56>(v6341)
  t309 = extract<55:48>(v6341)
  t310 = extract<47:40>(v6341)
  t311 = extract<39:32>(v6341)
  t312 = extract<31:24>(v6341)
  t313 = extract<23:16>(v6341)
  t314 = extract<15:8>(v6341)
  t315 = extract<63:56>(v6349)
  t316 = extract<55:48>(v6349)
  t317 = extract<47:40>(v6349)
  t318 = extract<39:32>(v6349)
  t319 = extract<31:24>(v6349)
  t320 = extract<23:16>(v6349)
  t321 = extract<15:8>(v6349)
  t322 = extract<63:56>(v6555)
  t323 = extract<55:48>(v6555)
  t324 = extract<47:40>(v6555)
  t325 = extract<39:32>(v6555)
  t326 = extract<31:24>(v6555)
  t327 = extract<23:16>(v6555)
  t328 = extract<15:8>(v6555)
  t329 = ((((v6150 == 1) ? 0x1 : 0x0) & ((v6052 == 1) ? 0x1 : 0x0)) & 0x1)
  t330 = zext<?>(v6729)
  t331 = (extract<31:0>(v6733) & v6730)
  t332 = (v6735 | 0x1)
  t333 = extract<63:56>(v6965)
  t334 = extract<55:48>(v6965)
  t335 = extract<47:40>(v6965)
  t336 = extract<39:32>(v6965)
  t337 = extract<31:24>(v6965)
  t338 = extract<23:16>(v6965)
  t339 = extract<15:8>(v6965)
  t340 = extract<63:56>(v6771)
  t341 = extract<55:48>(v6771)
  t342 = extract<47:40>(v6771)
  t343 = extract<39:32>(v6771)
  t344 = extract<31:24>(v6750)
  t345 = extract<23:16>(v6750)
  t346 = extract<15:8>(v6750)
  t347 = extract<63:56>(v7007)
  t348 = extract<55:48>(v7007)
  t349 = extract<47:40>(v7007)
  t350 = extract<39:32>(v7007)
  t351 = extract<31:24>(v7007)
  t352 = extract<23:16>(v7007)
  t353 = extract<15:8>(v7007)
  t354 = extract<63:56>(v7143)
  t355 = extract<55:48>(v7143)
  t356 = extract<47:40>(v7143)
  t357 = extract<39:32>(v7143)
  t358 = extract<31:24>(v7143)
  t359 = extract<23:16>(v7143)
  t360 = extract<15:8>(v7143)
  t361 = extract<63:56>(v7402)
  t362 = extract<55:48>(v7402)
  t363 = extract<47:40>(v7402)
  t364 = extract<39:32>(v7402)
  t365 = extract<31:24>(v7402)
  t366 = extract<23:16>(v7402)
  t367 = extract<15:8>(v7402)
  t368 = extract<63:56>(v7435)
  t369 = extract<55:48>(v7435)
  t370 = extract<47:40>(v7435)
  t371 = extract<39:32>(v7435)
  t372 = extract<31:24>(v7435)
  t373 = extract<23:16>(v7435)
  t374 = extract<15:8>(v7435)
  t375 = extract<63:56>(v7462)
  t376 = extract<55:48>(v7462)
  t377 = extract<47:40>(v7462)
  t378 = extract<39:32>(v7462)
  t379 = extract<31:24>(v7462)
  t380 = extract<23:16>(v7462)
  t381 = extract<15:8>(v7462)
  t382 = extract<63:56>(v7489)
  t383 = extract<55:48>(v7489)
  t384 = extract<47:40>(v7489)
  t385 = extract<39:32>(v7489)
  t386 = extract<31:24>(v7489)
  t387 = extract<23:16>(v7489)
  t388 = extract<15:8>(v7489)
  t389 = extract<63:56>(v7518)
  t390 = extract<55:48>(v7518)
  t391 = extract<47:40>(v7518)
  t392 = extract<39:32>(v7518)
  t393 = extract<31:24>(v7518)
  t394 = extract<23:16>(v7518)
  t395 = extract<15:8>(v7518)
  t396 = extract<63:56>(v7774)
  t397 = extract<55:48>(v7774)
  t398 = extract<47:40>(v7774)
  t399 = extract<39:32>(v7774)
  t400 = extract<31:24>(v7774)
  t401 = extract<23:16>(v7774)
  t402 = extract<15:8>(v7774)
  t403 = extract<63:56>(v7988)
  t404 = extract<55:48>(v7988)
  t405 = extract<47:40>(v7988)
  t406 = extract<39:32>(v7988)
  t407 = extract<31:24>(v7988)
  t408 = extract<23:16>(v7988)
  t409 = extract<15:8>(v7988)
  t410 = extract<7:0>(v8267)
  t411 = (0x2 * extract<7:0>(v8267))
  t412 = (0x3 * extract<7:0>(v8267))
  t413 = (0x4 * extract<7:0>(v8267))
  t414 = (0x5 * extract<7:0>(v8267))
  t415 = (0x6 * extract<7:0>(v8267))
  t416 = (0x7 * extract<7:0>(v8267))
  t417 = (0x8 * extract<7:0>(v8267))
  t418 = (0x9 * extract<7:0>(v8267))
  t419 = (0xa * extract<7:0>(v8267))
  t420 = (0xb * extract<7:0>(v8267))
  t421 = (0xc * extract<7:0>(v8267))
  t422 = (0xd * extract<7:0>(v8267))
  t423 = (0xe * extract<7:0>(v8267))
  t424 = (0xf * extract<7:0>(v8267))
  t425 = (0x10 * extract<7:0>(v8267))
  t426 = (0x11 * extract<7:0>(v8267))
  t427 = (0x12 * extract<7:0>(v8267))
  t428 = (0x13 * extract<7:0>(v8267))
  t429 = (0x14 * extract<7:0>(v8267))
  t430 = (0x15 * extract<7:0>(v8267))
  t431 = (0x16 * extract<7:0>(v8267))
  t432 = (0x17 * extract<7:0>(v8267))
  t433 = (0x18 * extract<7:0>(v8267))
  t434 = (0x19 * extract<7:0>(v8267))
  t435 = (0x1a * extract<7:0>(v8267))
  t436 = (0x1b * extract<7:0>(v8267))
  t437 = (0x1c * extract<7:0>(v8267))
  t438 = (0x1d * extract<7:0>(v8267))
  t439 = (0x1e * extract<7:0>(v8267))
  t440 = (0x1f * extract<7:0>(v8267))
  t441 = (0x20 * extract<7:0>(v8267))
  t442 = (0x21 * extract<7:0>(v8267))
  t443 = (0x22 * extract<7:0>(v8267))
  t444 = (0x23 * extract<7:0>(v8267))
  t445 = (0x24 * extract<7:0>(v8267))
  t446 = (0x25 * extract<7:0>(v8267))
  t447 = (0x26 * extract<7:0>(v8267))
  t448 = (0x27 * extract<7:0>(v8267))
  t449 = (0x28 * extract<7:0>(v8267))
  t450 = (0x29 * extract<7:0>(v8267))
  t451 = (0x2a * extract<7:0>(v8267))
  t452 = (0x2b * extract<7:0>(v8267))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411ba1d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb3d14: mov rbp, rsp
    rbp = v2770;

    // 0x140bb3d1e: mov r13, r12
    r13 = v2673;

    // 0x140bb3d26: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x140bb3d37: mov r15, qword ptr [r13 + 0x198]
    r15 = v2731;

    // 0x140bb3d5b: mov rdx, rax
    rdx = v2796;

    // 0x140bb3d5e: xor rdx, r9
    rdx = v2829;

    // 0x140bb3d65: mov rcx, rdx
    rcx = v2840;

    // 0x140bb3d6c: mov rsi, rdx
    rsi = v2840;

    // 0x140bb3d83: mov r11, rax
    r11 = v2796;

    // 0x140bb3d86: xor r11, r10
    r11 = v2876;

    // 0x140bb3d8d: mov rcx, r11
    rcx = v2887;

    // 0x140bb3d94: mov rdx, r11
    rdx = v2887;

    // 0x140bb3db3: mov r11, rax
    r11 = v2796;

    // 0x140bb3db6: mov rbx, rax
    rbx = v2796;

    // 0x140bb3dbd: xor r11, r10
    r11 = v2931;

    // 0x140bb3dc4: mov rcx, r11
    rcx = v2955;

    // 0x140bb3dcb: mov r9, r11
    r9 = v2955;

    // 0x140bb3de2: xor rbx, r11
    rbx = v2991;

    // 0x140bb3de9: mov rcx, rbx
    rcx = v3000;

    // 0x140bb3df0: mov r14, rbx
    r14 = v3000;

    // 0x140bb3e01: mov rcx, rdi
    rcx = v2827;

    // 0x140bb3e04: imul rcx, r8
    rcx = v2800;

    // 0x140bb3e39: mov r14, r11
    r14 = v3119;

    // 0x140bb3e85: mov r10, r8
    r10 = v2800;

    // 0x140bb3e98: imul r11, rdi
    r11 = v3218;

    // 0x140bb3eb4: mov r10, qword ptr [r13]
    r10 = v2710;

    // 0x140bb3eca: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140bb3ed5: mov r10, qword ptr [r13 + 0x50]
    r10 = v2054;

    // 0x140bb3ef6: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140bb3efd: mov r10, qword ptr [r13 + 0xc0]
    r10 = v2390;

    // 0x140bb3f0b: mov r10, qword ptr [r13 + 0xe8]
    r10 = v2051;

    // 0x140bb3f19: mov r10, qword ptr [r13 + 0xf8]
    r10 = v2053;

    // 0x140bb3f27: mov r10, qword ptr [r13 + 0x100]
    r10 = v2055;

    // 0x140bb3f35: mov r10, qword ptr [r13 + 0x150]
    r10 = v2403;

    // 0x140bb3f43: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x140bb3f6a: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x140bb3f94: mov r10, qword ptr [r13 + 8]
    r10 = v2048;

    // 0x140bb3fbf: mov r10, r8
    r10 = v2800;

    // 0x140bb3fd2: imul r11, rdi
    r11 = v3533;

    // 0x140bb3ff9: mov r10, r8
    r10 = v2800;

    // 0x140bb400c: imul r11, rdi
    r11 = v3586;

    // 0x140bb403a: mov rsi, r13
    rsi = v3627;

    // 0x140bb4040: mov r11, rsi
    r11 = v3631;

    // 0x140bb4053: imul rbx, rdi
    rbx = v3651;

    // 0x140bb407a: mov r11, rsi
    r11 = v3631;

    // 0x140bb408d: imul rbx, rdi
    rbx = v3721;

    // 0x140bb40b4: mov r11, rsi
    r11 = v3631;

    // 0x140bb40c7: imul rbx, rdi
    rbx = v3791;

    // 0x140bb410c: imul r10, rdi
    r10 = v3881;

    // 0x140bb415e: imul r10, rdi
    r10 = v3982;

    // 0x140bb4199: mov rcx, rsi
    rcx = v3631;

    // 0x140bb41ac: imul r9, rdi
    r9 = v4069;

    // 0x140bb41e0: mov r11, rax
    r11 = v3348;

    // 0x140bb421c: mov r9, rdx
    r9 = v4165;

    // 0x140bb422a: mov rbx, r14
    rbx = v4041;

    // 0x140bb425e: or rcx, r10
    rcx = v4182;

    // 0x140bb4261: mov rdx, r13
    rdx = v3627;

    // 0x140bb4267: mov rax, rdi
    rax = v2827;

    // 0x140bb426a: imul rdx, rdi
    rdx = v4311;

    // 0x140bb4298: imul r12, rax
    r12 = v4365;

    // 0x140bb429c: mov r10, rax
    r10 = v4319;

    // 0x140bb42b8: imul r8, rdx
    r8 = v4400;

    // 0x140bb42d2: mov r14, rax
    r14 = v4440;

    // 0x140bb42d5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3389;

    // 0x140bb42dc: sub rax, r11
    rax = t1;

    // 0x140bb42e6: add rdi, rax
    rdi = t2;

    // 0x140bb42e9: sub rdi, r12
    rdi = t3;

    // 0x140bb42f9: sub rdi, r8
    rdi = t4;

    // 0x140bb42ff: imul rdi, r14
    rdi = v4508;

    // 0x140bb4307: add rcx, rdi
    rcx = t5;

    // 0x140bb4349: imul r9, r10
    r9 = v4590;

    // 0x140bb4360: imul rax, rdx
    rax = v4620;

    // 0x140bb438a: imul rdx, r14
    rdx = v4659;

    // 0x140bb43a2: mov r11, r15
    r11 = v2808;

    // 0x140bb43ac: mov rcx, rdi
    rcx = v4549;

    // 0x140bb43cc: imul rdx, r10
    rdx = v4737;

    // 0x140bb43e1: mov r15, qword ptr [rbp - 0x70]
    r15 = v2796;

    // 0x140bb43e5: mov rdx, r15
    rdx = v4780;

    // 0x140bb43e8: xor rdx, rax
    rdx = v4778;

    // 0x140bb43ef: mov rcx, rdx
    rcx = v4791;

    // 0x140bb43f6: mov rsi, rdx
    rsi = v4791;

    // 0x140bb440b: mov r9, rsi
    r9 = v4831;

    // 0x140bb441f: mov rdx, r15
    rdx = v4780;

    // 0x140bb4422: xor rdx, rax
    rdx = v4851;

    // 0x140bb4429: mov rcx, rdx
    rcx = v4862;

    // 0x140bb4430: mov rdi, rdx
    rdi = v4862;

    // 0x140bb4447: mov r8, r15
    r8 = v4780;

    // 0x140bb444a: xor r8, rsi
    r8 = v4898;

    // 0x140bb4451: mov rcx, r8
    rcx = v4909;

    // 0x140bb4458: mov rdx, r8
    rdx = v4909;

    // 0x140bb4495: sub rax, rsi
    rax = v4987;

    // 0x140bb449f: imul rax, rcx
    rax = v4989;

    // 0x140bb44c3: mov r8, r15
    r8 = v4780;

    // 0x140bb44c6: xor r8, rdi
    r8 = v5037;

    // 0x140bb44cd: mov rcx, r8
    rcx = v5048;

    // 0x140bb44d4: mov r9, r8
    r9 = v5048;

    // 0x140bb4507: mov r8, r15
    r8 = v4780;

    // 0x140bb450a: xor r8, rdi
    r8 = v5111;

    // 0x140bb4511: mov rcx, r8
    rcx = v5122;

    // 0x140bb4518: mov r9, r8
    r9 = v5122;

    // 0x140bb454b: mov r8, r15
    r8 = v4780;

    // 0x140bb454e: xor r8, rdi
    r8 = v5185;

    // 0x140bb4555: mov rcx, r8
    rcx = v5196;

    // 0x140bb455c: mov r9, r8
    r9 = v5196;

    // 0x140bb4577: add rax, rsi
    rax = v5010;

    // 0x140bb457a: mov rcx, r9
    rcx = v5236;

    // 0x140bb459b: mov r8, rcx
    r8 = v5300;

    // 0x140bb45af: mov rdi, r15
    rdi = v4780;

    // 0x140bb45b2: xor rdi, rsi
    rdi = v5320;

    // 0x140bb45b9: mov rcx, rdi
    rcx = v5331;

    // 0x140bb45c0: mov rdx, rdi
    rdx = v5331;

    // 0x140bb45ce: add r9, rax
    r9 = v5254;

    // 0x140bb45e2: mov rsi, r15
    rsi = v4780;

    // 0x140bb45e5: mov r8, r15
    r8 = v4780;

    // 0x140bb45e8: xor rsi, rax
    rsi = v5383;

    // 0x140bb45ef: mov rcx, rsi
    rcx = v5396;

    // 0x140bb45f6: mov rdi, rsi
    rdi = v5396;

    // 0x140bb4607: mov r15, qword ptr [rbp - 0x68]
    r15 = v4396;

    // 0x140bb460e: mov r13, r11
    r13 = v4715;

    // 0x140bb462c: imul r11, rax
    r11 = v5462;

    // 0x140bb464e: mov rsi, r8
    rsi = v5387;

    // 0x140bb4651: xor rsi, rax
    rsi = v5508;

    // 0x140bb4658: mov rcx, rsi
    rcx = v5519;

    // 0x140bb465f: mov rdi, rsi
    rdi = v5519;

    // 0x140bb468e: mov rsi, r8
    rsi = v5387;

    // 0x140bb4691: xor rsi, rax
    rsi = v5580;

    // 0x140bb4698: mov rcx, rsi
    rcx = v5591;

    // 0x140bb469f: mov rdi, rsi
    rdi = v5591;

    // 0x140bb46d0: mov rdi, r8
    rdi = v5387;

    // 0x140bb46d3: xor rdi, rax
    rdi = v5654;

    // 0x140bb46da: mov rcx, rdi
    rcx = v5665;

    // 0x140bb46e1: mov rsi, rdi
    rsi = v5665;

    // 0x140bb46e8: shr rsi, cl
    rsi = v5680;

    // 0x140bb46f8: mov r14, r9
    r14 = v5364;

    // 0x140bb470c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3415;

    // 0x140bb4710: mov rdi, r8
    rdi = v5743;

    // 0x140bb4713: xor rdi, rdx
    rdi = t6;

    // 0x140bb4716: imul rdi, rdx
    rdi = t7;

    // 0x140bb471a: mov rcx, rdi
    rcx = v5754;

    // 0x140bb471d: shr rcx, 0x3c
    rcx = t8;

    // 0x140bb4721: mov rax, rdi
    rax = v5754;

    // 0x140bb4724: shr rax, 0x20
    rax = t9;

    // 0x140bb4728: shr rax, cl
    rax = t10;

    // 0x140bb4738: xor rax, rdi
    rax = t11;

    // 0x140bb473b: imul rax, rdx
    rax = t12;

    // 0x140bb4749: mov rsi, r8
    rsi = v5743;

    // 0x140bb474c: mov r12, r8
    r12 = v5743;

    // 0x140bb474f: xor rsi, rdx
    rsi = t13;

    // 0x140bb4752: imul rsi, rdx
    rsi = t14;

    // 0x140bb4756: mov rcx, rsi
    rcx = v5817;

    // 0x140bb4759: shr rcx, 0x3c
    rcx = t15;

    // 0x140bb475d: mov r9, rsi
    r9 = v5817;

    // 0x140bb4760: shr r9, 0x20
    r9 = t16;

    // 0x140bb4764: shr r9, cl
    r9 = t17;

    // 0x140bb4767: xor r9, rsi
    r9 = t18;

    // 0x140bb476a: imul r9, rdx
    r9 = t19;

    // 0x140bb476e: mov cl, byte ptr [rbp - 1]
    rcx = t20;

    // 0x140bb4771: and cl, byte ptr [rbp - 2]
    rcx = t20;

    // 0x140bb4774: and cl, bl
    rcx = t20;

    // 0x140bb4784: mov r8, qword ptr [rbp - 0x20]
    r8 = v4442;

    // 0x140bb478e: lea rsi, [r11 + r10]
    rsi = v5483;

    // 0x140bb4795: mov r11, r14
    r11 = v5720;

    // 0x140bb47ac: imul rdi, rcx
    rdi = v5922;

    // 0x140bb47b0: xor r9, rax
    r9 = t21;

    // 0x140bb47c2: sete dl
    rdx = t22;

    // 0x140bb47c5: mov r15, rdx
    r15 = v5971;

    // 0x140bb47d6: mov r9, r12
    r9 = v5808;

    // 0x140bb47d9: xor r9, rdx
    r9 = t23;

    // 0x140bb47dc: imul r9, rdx
    r9 = t24;

    // 0x140bb47e0: mov rcx, r9
    rcx = v5997;

    // 0x140bb47e3: shr rcx, 0x3c
    rcx = t25;

    // 0x140bb47e7: mov rbx, r9
    rbx = v5997;

    // 0x140bb47ea: shr rbx, 0x20
    rbx = t26;

    // 0x140bb47ee: shr rbx, cl
    rbx = t27;

    // 0x140bb47f1: xor rbx, r9
    rbx = t28;

    // 0x140bb47f4: imul rbx, rdx
    rbx = t29;

    // 0x140bb47f8: xor rbx, rax
    rbx = t30;

    // 0x140bb4808: sete r13b
    r13 = t31;

    // 0x140bb481a: mov rbx, r12
    rbx = v5808;

    // 0x140bb481d: xor rbx, rdx
    rbx = t32;

    // 0x140bb4820: imul rbx, rdx
    rbx = t33;

    // 0x140bb4824: mov rcx, rbx
    rcx = v6071;

    // 0x140bb4827: shr rcx, 0x3c
    rcx = t34;

    // 0x140bb482b: mov r9, rbx
    r9 = v6071;

    // 0x140bb482e: shr r9, 0x20
    r9 = t35;

    // 0x140bb4832: shr r9, cl
    r9 = t36;

    // 0x140bb4835: xor r9, rbx
    r9 = t37;

    // 0x140bb4838: imul r9, rdx
    r9 = t38;

    // 0x140bb483c: mov edx, r15d
    rdx = t39;

    // 0x140bb483f: and dl, r13b
    rdx = t40;

    // 0x140bb4842: and dl, r8b
    rdx = t41;

    // 0x140bb4845: xor r9, rax
    r9 = t42;

    // 0x140bb4857: sete bl
    rbx = t43;

    // 0x140bb4864: mov r9, r12
    r9 = v5808;

    // 0x140bb4867: xor r9, r8
    r9 = t44;

    // 0x140bb486a: imul r9, r8
    r9 = t45;

    // 0x140bb486e: mov rcx, r9
    rcx = v6165;

    // 0x140bb4871: shr rcx, 0x3c
    rcx = t46;

    // 0x140bb4875: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2792;

    // 0x140bb487c: mov r13, r9
    r13 = v6165;

    // 0x140bb487f: shr r13, 0x20
    r13 = t47;

    // 0x140bb4883: shr r13, cl
    r13 = t48;

    // 0x140bb4890: mov r15, qword ptr [rbp - 0x18]
    r15 = v4759;

    // 0x140bb4894: mov r14, qword ptr [rbp - 0x38]
    r14 = v4687;

    // 0x140bb489c: xor r13, r9
    r13 = t49;

    // 0x140bb489f: imul r13, r8
    r13 = t50;

    // 0x140bb48a3: xor r13, rax
    r13 = t51;

    // 0x140bb48aa: mov rax, r13
    rax = v6224;

    // 0x140bb48ad: sub rax, r11
    rax = t52;

    // 0x140bb48b0: sub rax, qword ptr [rbp - 0x30]
    rax = t53;

    // 0x140bb48b4: sub rax, r10
    rax = v6252;

    // 0x140bb48b7: sub rax, rdi
    rax = t54;

    // 0x140bb48c4: add rcx, rax
    rcx = t55;

    // 0x140bb48de: movzx edx, dl
    rdx = t56;

    // 0x140bb48e1: and edx, ebx
    rdx = t57;

    // 0x140bb48e3: imul rcx, rdx
    rcx = t58;

    // 0x140bb48e7: mov r11, rdx
    r11 = v6317;

    // 0x140bb48ee: add rax, rcx
    rax = t59;

    // 0x140bb48f1: mov r9, rax
    r9 = v6341;

    // 0x140bb490a: add rax, qword ptr [rbp - 0xd8]
    rax = v4165;

    // 0x140bb491b: mov r15, qword ptr [rbp - 0x58]
    r15 = v4715;

    // 0x140bb492f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4236;

    // 0x140bb4949: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6399;

    // 0x140bb4951: mov rsi, qword ptr [rbp - 0x28]
    rsi = t60;

    // 0x140bb4955: sub rsi, rdx
    rsi = t61;

    // 0x140bb495b: mov r8, qword ptr [rbp - 0x88]
    r8 = v5300;

    // 0x140bb4962: or r8, qword ptr [rbp - 0x80]
    r8 = v5875;

    // 0x140bb4966: mov r10, r8
    r10 = v6456;

    // 0x140bb4969: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5470;

    // 0x140bb496d: or r10, rdx
    r10 = v6465;

    // 0x140bb4974: mov rdx, rsi
    rdx = v6438;

    // 0x140bb4977: mov rdi, rsi
    rdi = v6438;

    // 0x140bb497a: imul rdx, r10
    rdx = v6485;

    // 0x140bb497e: sub rcx, rdx
    rcx = t62;

    // 0x140bb498b: add rsi, rcx
    rsi = t63;

    // 0x140bb498e: add rax, rdx
    rax = t64;

    // 0x140bb4991: mov rcx, rdi
    rcx = v6487;

    // 0x140bb4997: mov r13, qword ptr [rbp - 0x60]
    r13 = v5930;

    // 0x140bb499b: imul rsi, r13
    rsi = v6503;

    // 0x140bb499f: add rax, rsi
    rax = t65;

    // 0x140bb49a2: sub rcx, rsi
    rcx = t66;

    // 0x140bb49a5: imul rcx, r11
    rcx = t67;

    // 0x140bb49a9: add rcx, rax
    rcx = t68;

    // 0x140bb49bf: mov r10, qword ptr [rbp - 0x108]
    r10 = v3283;

    // 0x140bb49c6: sub r10, r14
    r10 = v6589;

    // 0x140bb49ce: mov r9, qword ptr [rbp - 0x110]
    r9 = v3257;

    // 0x140bb49d5: sbb r9, r11
    r9 = v6601;

    // 0x140bb49d8: mov al, byte ptr [rbp - 5]
    rax = t69;

    // 0x140bb49db: and al, byte ptr [rbp - 6]
    rax = t69;

    // 0x140bb49de: and al, byte ptr [rbp - 7]
    rax = t69;

    // 0x140bb49e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4377;

    // 0x140bb49f0: mov rdi, r15
    rdi = v6378;

    // 0x140bb49f6: mov r15, qword ptr [rbp - 0x20]
    r15 = v4442;

    // 0x140bb4a02: mov rax, qword ptr [rbp - 0x68]
    rax = v4396;

    // 0x140bb4a1a: and bl, byte ptr [rbp - 3]
    rbx = t70;

    // 0x140bb4a1d: and bl, r15b
    rbx = t71;

    // 0x140bb4a20: movzx edx, bl
    rdx = t72;

    // 0x140bb4a23: mov rax, qword ptr [rbp - 0x40]
    rax = v5971;

    // 0x140bb4a27: and eax, edx
    rax = t73;

    // 0x140bb4a29: or eax, esi
    rax = t73;

    // 0x140bb4a2b: or eax, ecx
    rax = t74;

    // 0x140bb4a2d: mov rsi, rax
    rsi = v6751;

    // 0x140bb4a33: mov rcx, r9
    rcx = v6603;

    // 0x140bb4a3a: mov r15, rsi
    r15 = v6758;

    // 0x140bb4a3d: add rcx, rdx
    rcx = v6761;

    // 0x140bb4a40: add rax, r14
    rax = v6587;

    // 0x140bb4a6e: mov rax, qword ptr [rbp - 0x90]
    rax = v4146;

    // 0x140bb4a78: mov rcx, rax
    rcx = v6851;

    // 0x140bb4a7b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4041;

    // 0x140bb4a94: add rdx, rax
    rdx = v6851;

    // 0x140bb4a97: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3296;

    // 0x140bb4a9e: sub rsi, rax
    rsi = t75;

    // 0x140bb4aaf: add rax, rsi
    rax = v6882;

    // 0x140bb4ab2: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3168;

    // 0x140bb4ac0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3106;

    // 0x140bb4aca: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4997;

    // 0x140bb4ace: or rbx, r13
    rbx = v6922;

    // 0x140bb4ad5: or rcx, rbx
    rcx = v6915;

    // 0x140bb4ad8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6317;

    // 0x140bb4adc: or rbx, rsi
    rbx = t76;

    // 0x140bb4adf: or rbx, r8
    rbx = v6947;

    // 0x140bb4ae2: imul rax, rbx
    rax = t77;

    // 0x140bb4ae6: add rax, rdx
    rax = t78;

    // 0x140bb4ae9: or rcx, rsi
    rcx = t79;

    // 0x140bb4aec: or rcx, r8
    rcx = v6973;

    // 0x140bb4aef: mov rdx, rcx
    rdx = v6980;

    // 0x140bb4afc: imul rcx, rdx
    rcx = t80;

    // 0x140bb4b0a: add rsi, rcx
    rsi = t81;

    // 0x140bb4b12: imul rsi, qword ptr [rbp - 0x98]
    rsi = t82;

    // 0x140bb4b1f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3335;

    // 0x140bb4b26: sub rdx, rcx
    rdx = v7013;

    // 0x140bb4b2e: mov r9, qword ptr [rbp - 0x150]
    r9 = v3322;

    // 0x140bb4b35: sbb r9, r8
    r9 = v7025;

    // 0x140bb4b41: mov rax, r15
    rax = v6771;

    // 0x140bb4b4c: mov rsi, r9
    rsi = v7027;

    // 0x140bb4b53: add rsi, rdx
    rsi = v7060;

    // 0x140bb4b56: add rax, rcx
    rax = v7011;

    // 0x140bb4b66: mov rax, qword ptr [rbp - 0x160]
    rax = v3363;

    // 0x140bb4b6d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4549;

    // 0x140bb4b74: sub rax, rcx
    rax = v7127;

    // 0x140bb4b77: imul rax, rbx
    rax = t83;

    // 0x140bb4b7b: add rax, rcx
    rax = v7139;

    // 0x140bb4b86: mov rax, qword ptr [rbp - 0x70]
    rax = v2796;

    // 0x140bb4b9a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3376;

    // 0x140bb4ba1: mov rax, rcx
    rax = v7182;

    // 0x140bb4ba4: and rax, 0xffffffffffff0000
    rax = t84;

    // 0x140bb4bae: or rdi, rax
    rdi = t85;

    // 0x140bb4bb1: mov r9, rdi
    r9 = v7195;

    // 0x140bb4bb8: sub rcx, rdi
    rcx = t86;

    // 0x140bb4bc9: add r8, rcx
    r8 = v7208;

    // 0x140bb4bd6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4144;

    // 0x140bb4bf5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4446;

    // 0x140bb4bfc: add rsi, qword ptr [rbp - 0x138]
    rsi = t87;

    // 0x140bb4c11: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4116;

    // 0x140bb4c28: mov rax, qword ptr [rbp - 0x188]
    rax = v3402;

    // 0x140bb4c2f: sub rax, rdx
    rax = t88;

    // 0x140bb4c32: sub rax, rcx
    rax = t89;

    // 0x140bb4c39: sub rax, r15
    rax = v7302;

    // 0x140bb4c46: add rcx, rax
    rcx = t90;

    // 0x140bb4c57: mov rax, qword ptr [rbp - 0x78]
    rax = v3415;

    // 0x140bb4c5b: sub rax, rdx
    rax = t91;

    // 0x140bb4c68: add r13, rax
    r13 = t92;

    // 0x140bb4c6b: imul r8, rbx
    r8 = t93;

    // 0x140bb4c73: sub rsi, r14
    rsi = v7258;

    // 0x140bb4c76: imul rsi, rbx
    rsi = t94;

    // 0x140bb4c7a: mov rax, rsi
    rax = v7377;

    // 0x140bb4c7d: imul rcx, rbx
    rcx = t95;

    // 0x140bb4c81: imul r13, rbx
    r13 = t96;

    // 0x140bb4c85: or rbx, r10
    rbx = v6954;

    // 0x140bb4c88: imul rbx, r11
    rbx = t97;

    // 0x140bb4c8c: add rbx, qword ptr [rbp - 0x20]
    rbx = t98;

    // 0x140bb4ca6: add rsi, rdi
    rsi = v7195;

    // 0x140bb4ca9: add r8, rsi
    r8 = t99;

    // 0x140bb4cb4: add r14, qword ptr [rbp - 0x158]
    r14 = v3903;

    // 0x140bb4cbb: add r14, rax
    r14 = t100;

    // 0x140bb4cc6: add r15, qword ptr [rbp - 0x90]
    r15 = v4146;

    // 0x140bb4ccd: add r15, rcx
    r15 = t101;

    // 0x140bb4ce5: add rax, r13
    rax = t102;

    // 0x140bb4cf2: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3441;

    // 0x140bb4cf9: sub rdx, rcx
    rdx = v7530;

    // 0x140bb4d01: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3428;

    // 0x140bb4d08: sbb rdi, rsi
    rdi = v7542;

    // 0x140bb4d13: mov r9, qword ptr [rbp - 0x40]
    r9 = v6771;

    // 0x140bb4d17: mov rax, r9
    rax = v7563;

    // 0x140bb4d21: add rdi, rdx
    rdi = v7568;

    // 0x140bb4d24: add rax, rcx
    rax = v7528;

    // 0x140bb4d3a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4325;

    // 0x140bb4d41: mov rcx, rsi
    rcx = v7622;

    // 0x140bb4d64: add rax, rsi
    rax = v7622;

    // 0x140bb4d6a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3389;

    // 0x140bb4d71: add rsi, rdx
    rsi = t103;

    // 0x140bb4d74: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3454;

    // 0x140bb4d7b: add rcx, rdx
    rcx = t104;

    // 0x140bb4d7e: add rdx, qword ptr [rbp - 0x98]
    rdx = t105;

    // 0x140bb4d85: mov r8, qword ptr [rbp - 0x10]
    r8 = v4997;

    // 0x140bb4d89: imul rsi, r8
    rsi = v7660;

    // 0x140bb4d8d: add rax, rsi
    rax = t106;

    // 0x140bb4d90: sub rcx, rsi
    rcx = t107;

    // 0x140bb4d93: sub rdx, rsi
    rdx = t108;

    // 0x140bb4d96: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6467;

    // 0x140bb4d9a: imul rsi, rcx
    rsi = v7700;

    // 0x140bb4d9e: add rax, rsi
    rax = t109;

    // 0x140bb4da1: sub rdx, rsi
    rdx = t110;

    // 0x140bb4da4: sub rcx, rsi
    rcx = t111;

    // 0x140bb4da7: mov r11, qword ptr [rbp - 0x60]
    r11 = v5930;

    // 0x140bb4dab: imul rdx, r11
    rdx = v7730;

    // 0x140bb4daf: add rax, rdx
    rax = t112;

    // 0x140bb4db2: sub rcx, rdx
    rcx = t113;

    // 0x140bb4db5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6317;

    // 0x140bb4db9: imul rcx, rbx
    rcx = t114;

    // 0x140bb4dbd: add rcx, rax
    rcx = t115;

    // 0x140bb4dd2: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3480;

    // 0x140bb4dd9: sub rdx, rcx
    rdx = v7797;

    // 0x140bb4de1: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3467;

    // 0x140bb4de8: sbb rdi, rsi
    rdi = v7809;

    // 0x140bb4def: mov rax, r9
    rax = v7563;

    // 0x140bb4df5: add rdi, rdx
    rdi = v7826;

    // 0x140bb4df8: add rax, rcx
    rax = v7795;

    // 0x140bb4e0e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4831;

    // 0x140bb4e15: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5236;

    // 0x140bb4e2c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5300;

    // 0x140bb4e37: add rax, rcx
    rax = v7876;

    // 0x140bb4e47: mov r9, qword ptr [rbp - 0x48]
    r9 = v5470;

    // 0x140bb4e4b: imul rcx, r9
    rcx = v7914;

    // 0x140bb4e4f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6224;

    // 0x140bb4e53: sub rdx, rax
    rdx = t116;

    // 0x140bb4e56: sub rdx, rcx
    rdx = t117;

    // 0x140bb4e59: mov rsi, rdx
    rsi = v7938;

    // 0x140bb4e66: add rdx, rsi
    rdx = t118;

    // 0x140bb4e70: imul rdx, rbx
    rdx = t119;

    // 0x140bb4e84: add rcx, rdx
    rcx = t120;

    // 0x140bb4eb5: add rdx, rcx
    rdx = v8019;

    // 0x140bb4eb8: imul rdx, r8
    rdx = v8021;

    // 0x140bb4ed1: sub rcx, rsi
    rcx = v8033;

    // 0x140bb4ee1: imul rdi, r9
    rdi = v8059;

    // 0x140bb4efa: sub rcx, r9
    rcx = v8071;

    // 0x140bb4f0a: imul r10, r11
    r10 = v8103;

    // 0x140bb4f14: imul rcx, rbx
    rcx = t121;

    // 0x140bb4f18: add rax, qword ptr [rbp - 0xb0]
    rax = v3350;

    // 0x140bb4f22: add rax, rsi
    rax = v8143;

    // 0x140bb4f28: add rax, r9
    rax = v8159;

    // 0x140bb4f2e: add rax, rcx
    rax = t122;

    // 0x140bb4f3b: add rcx, rax
    rcx = t123;

    // 0x140bb4f3e: add rcx, qword ptr [rbp - 0x30]
    rcx = t124;

    // 0x140bb4f49: pop rbp
    rbp = v2057;

    // 0x140435eb9: mov rsp, r12
    rsp = v6178;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6555;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6965;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7007;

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
    r9 = v7143;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7402;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7435;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7462;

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
    rbx = v7489;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7518;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7774;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140435ec9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403df04d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411ba1e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411ba1f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb3d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb3d4a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5d88c537894dc18;

    // 0x140bb3db9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x140bb3e08: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x140bb3e28: cmp r14, r10
    *(bytes<0>*)<sym> = 0xb9c58cf1134df52c;

    // 0x140bb3e2e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3106;

    // 0x140bb3e4e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3139;

    // 0x140bb3e67: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3168;

    // 0x140bb3ea2: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140bb3ead: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3257;

    // 0x140bb3eb8: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x17;
    *(uint8_t*)0x7fff001fed96 = 0xd2;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x51;
    *(uint8_t*)0x7fff001fed92 = 0xcb;
    *(uint8_t*)0x7fff001fed91 = 0x63;
    *(uint64_t*)0x7fff001fed90 = v3270;

    // 0x140bb3ec3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3283;

    // 0x140bb3ece: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t209;
    *(uint8_t*)0x7fff001fed0e = t210;
    *(uint8_t*)0x7fff001fed0d = t211;
    *(uint8_t*)0x7fff001fed0c = t212;
    *(uint8_t*)0x7fff001fed0b = t213;
    *(uint8_t*)0x7fff001fed0a = t214;
    *(uint8_t*)0x7fff001fed09 = t215;
    *(uint64_t*)0x7fff001fed08 = v3296;

    // 0x140bb3ed9: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t216;
    *(uint8_t*)0x7fff001fed9e = t217;
    *(uint8_t*)0x7fff001fed9d = t218;
    *(uint8_t*)0x7fff001fed9c = t219;
    *(uint8_t*)0x7fff001fed9b = t220;
    *(uint8_t*)0x7fff001fed9a = t221;
    *(uint8_t*)0x7fff001fed99 = t222;
    *(uint64_t*)0x7fff001fed98 = v3309;

    // 0x140bb3ee4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3322;

    // 0x140bb3eef: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3335;

    // 0x140bb3f04: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3350;

    // 0x140bb3f12: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t223;
    *(uint8_t*)0x7fff001fecd6 = t224;
    *(uint8_t*)0x7fff001fecd5 = t225;
    *(uint8_t*)0x7fff001fecd4 = t226;
    *(uint8_t*)0x7fff001fecd3 = t227;
    *(uint8_t*)0x7fff001fecd2 = t228;
    *(uint8_t*)0x7fff001fecd1 = t229;
    *(uint64_t*)0x7fff001fecd0 = v3363;

    // 0x140bb3f20: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t230;
    *(uint8_t*)0x7fff001fecbe = t231;
    *(uint8_t*)0x7fff001fecbd = t232;
    *(uint8_t*)0x7fff001fecbc = t233;
    *(uint8_t*)0x7fff001fecbb = t234;
    *(uint8_t*)0x7fff001fecba = t235;
    *(uint8_t*)0x7fff001fecb9 = t236;
    *(uint64_t*)0x7fff001fecb8 = v3376;

    // 0x140bb3f2e: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t237;
    *(uint8_t*)0x7fff001fed8e = t238;
    *(uint8_t*)0x7fff001fed8d = t239;
    *(uint8_t*)0x7fff001fed8c = t240;
    *(uint8_t*)0x7fff001fed8b = t241;
    *(uint8_t*)0x7fff001fed8a = t242;
    *(uint8_t*)0x7fff001fed89 = t243;
    *(uint64_t*)0x7fff001fed88 = v3389;

    // 0x140bb3f3c: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t244;
    *(uint8_t*)0x7fff001fecae = t245;
    *(uint8_t*)0x7fff001fecad = t246;
    *(uint8_t*)0x7fff001fecac = t247;
    *(uint8_t*)0x7fff001fecab = t248;
    *(uint8_t*)0x7fff001fecaa = t249;
    *(uint8_t*)0x7fff001feca9 = t250;
    *(uint64_t*)0x7fff001feca8 = v3402;

    // 0x140bb3f4a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t251;
    *(uint8_t*)0x7fff001fedbe = t252;
    *(uint8_t*)0x7fff001fedbd = t253;
    *(uint8_t*)0x7fff001fedbc = t254;
    *(uint8_t*)0x7fff001fedbb = t255;
    *(uint8_t*)0x7fff001fedba = t256;
    *(uint8_t*)0x7fff001fedb9 = t257;
    *(uint64_t*)0x7fff001fedb8 = v3415;

    // 0x140bb3f55: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3428;

    // 0x140bb3f63: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3441;

    // 0x140bb3f71: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t258;
    *(uint8_t*)0x7fff001fec96 = t259;
    *(uint8_t*)0x7fff001fec95 = t260;
    *(uint8_t*)0x7fff001fec94 = t261;
    *(uint8_t*)0x7fff001fec93 = t262;
    *(uint8_t*)0x7fff001fec92 = t263;
    *(uint8_t*)0x7fff001fec91 = t264;
    *(uint64_t*)0x7fff001fec90 = v3454;

    // 0x140bb3f7f: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3467;

    // 0x140bb3f8d: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3480;

    // 0x140bb3f98: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v3493;

    // 0x140bb40ee: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x8a;
    *(uint8_t*)0x7fff001fed06 = 0xde;
    *(uint8_t*)0x7fff001fed05 = 0xba;
    *(uint8_t*)0x7fff001fed04 = 0x3c;
    *(uint8_t*)0x7fff001fed03 = 0x85;
    *(uint8_t*)0x7fff001fed02 = 0x80;
    *(uint8_t*)0x7fff001fed01 = 0x61;
    *(uint64_t*)0x7fff001fed00 = v3842;

    // 0x140bb4102: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xeb;
    *(uint8_t*)0x7fff001fecfe = 0x4e;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x8b;
    *(uint8_t*)0x7fff001fecfb = 0xba;
    *(uint8_t*)0x7fff001fecfa = 0x4e;
    *(uint8_t*)0x7fff001fecf9 = 0x73;
    *(uint64_t*)0x7fff001fecf8 = v3862;

    // 0x140bb4120: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x14;
    *(uint8_t*)0x7fff001fecde = 0xb1;
    *(uint8_t*)0x7fff001fecdd = 0xe5;
    *(uint8_t*)0x7fff001fecdc = 0x73;
    *(uint8_t*)0x7fff001fecdb = 0x45;
    *(uint8_t*)0x7fff001fecda = 0xd1;
    *(uint8_t*)0x7fff001fecd9 = 0x7c;
    *(uint64_t*)0x7fff001fecd8 = v3903;

    // 0x140bb4127: movdqu xmmword ptr [r10 + r11], xmm1
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x140bb4177: mov dword ptr [rbp - 0x4c], ebx
    *(uint8_t*)0x7fff001fede7 = 0xbe;
    *(uint8_t*)0x7fff001fede6 = 0xd;
    *(uint8_t*)0x7fff001fede5 = 0xb3;
    *(uint8_t*)0x7fff001fede4 = 0x84;
    *(uint32_t*)0x7fff001fede4 = 0xbe0db384;

    // 0x140bb4184: mov word ptr [r8 + rcx], bx
    *(uint8_t*)0x7fff001fec71 = 0xb3;
    *(uint16_t*)0x7fff001fec70 = 0xb384;

    // 0x140bb41cc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x10;
    *(uint8_t*)0x7fff001fed15 = 0xf6;
    *(uint8_t*)0x7fff001fed14 = 0x7b;
    *(uint8_t*)0x7fff001fed13 = 0x45;
    *(uint8_t*)0x7fff001fed12 = 0x8d;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4116;

    // 0x140bb41e6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x2e;
    *(uint8_t*)0x7fff001feda5 = 0x5d;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0xe9;
    *(uint8_t*)0x7fff001feda1 = 0x3e;
    *(uint64_t*)0x7fff001feda0 = v4146;

    // 0x140bb4215: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3;
    *(uint64_t*)0x7fff001fed58 = v4165;

    // 0x140bb4223: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4202;

    // 0x140bb422d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4041;

    // 0x140bb4245: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xfc;
    *(uint64_t*)0x7fff001fed50 = v4236;

    // 0x140bb424c: add qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = t60;

    // 0x140bb4254: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb384;

    // 0x140bb4271: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0xb3;
    *(uint64_t*)0x7fff001fecf0 = v4325;

    // 0x140bb42ab: cmp r15, r8
    *(bytes<0>*)<sym> = 0x3e7be39be5089480;

    // 0x140bb42bc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4396;

    // 0x140bb42cc: cmp r15, r14
    *(bytes<0>*)<sym> = 0x199e332a1399a84e;

    // 0x140bb42df: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t279;
    *(uint8_t*)0x7fff001fed36 = t280;
    *(uint8_t*)0x7fff001fed35 = t281;
    *(uint8_t*)0x7fff001fed34 = t282;
    *(uint8_t*)0x7fff001fed33 = t283;
    *(uint8_t*)0x7fff001fed32 = t284;
    *(uint8_t*)0x7fff001fed31 = t285;
    *(uint64_t*)0x7fff001fed30 = v4446;

    // 0x140bb42ef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v4144;

    // 0x140bb4303: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4442;

    // 0x140bb4318: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4549;

    // 0x140bb4391: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4687;

    // 0x140bb43d3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4759;

    // 0x140bb440e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x41;
    *(uint8_t*)0x7fff001fed1e = 0xba;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0xc6;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0xbb;
    *(uint64_t*)0x7fff001fed18 = v4831;

    // 0x140bb4481: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4377;

    // 0x140bb449b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4997;

    // 0x140bb44b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x935d68bee3b40841;

    // 0x140bb44b6: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140bb44f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc9cc522c98cf5b6c;

    // 0x140bb44f9: mov byte ptr [rbp - 7], r12b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140bb4536: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffa7182aad81c2cd;

    // 0x140bb453d: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140bb4570: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xf1;
    *(uint8_t*)0x7fff001fed3e = 0xd7;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0xb9;
    *(uint8_t*)0x7fff001fed39 = 0xf9;
    *(uint64_t*)0x7fff001fed38 = v5236;

    // 0x140bb459e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5300;

    // 0x140bb4611: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xe4;
    *(uint8_t*)0x7fff001fedde = 0x57;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0x7;
    *(uint8_t*)0x7fff001feddb = 0x41;
    *(uint8_t*)0x7fff001fedda = 0xf2;
    *(uint8_t*)0x7fff001fedd9 = 0x30;
    *(uint64_t*)0x7fff001fedd8 = v4715;

    // 0x140bb4628: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5470;

    // 0x140bb463d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xba5cb914381e40c9;

    // 0x140bb4640: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140bb467d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1b831614edbb194d;

    // 0x140bb4680: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140bb46bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6daf52272c148816;

    // 0x140bb46c3: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140bb46fe: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5483;

    // 0x140bb477c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5875;

    // 0x140bb47a8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5930;

    // 0x140bb47bf: cmp r9, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x140bb47c8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5971;

    // 0x140bb4805: cmp rbx, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x140bb480c: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t288;
    *(uint8_t*)0x7fff001fee2d = t288;

    // 0x140bb483c: mov edx, r15d
    *(bytes<0>*)<sym> = t289;

    // 0x140bb4854: cmp r9, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x140bb4898: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6198;

    // 0x140bb48a6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v6224;

    // 0x140bb48de: movzx edx, dl
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x140bb48e1: and edx, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x140bb48ea: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v6317;

    // 0x140bb48f4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t308;
    *(uint8_t*)0x7fff001fee06 = t309;
    *(uint8_t*)0x7fff001fee05 = t310;
    *(uint8_t*)0x7fff001fee04 = t311;
    *(uint8_t*)0x7fff001fee03 = t312;
    *(uint8_t*)0x7fff001fee02 = t313;
    *(uint8_t*)0x7fff001fee01 = t314;
    *(uint64_t*)0x7fff001fee00 = v6341;

    // 0x140bb4970: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6467;

    // 0x140bb49ac: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v6349;

    // 0x140bb49b0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v6555;

    // 0x140bb4a20: movzx edx, bl
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x140bb4a27: and eax, edx
    *(bytes<0>*)<sym> = t331;

    // 0x140bb4a2b: or eax, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x140bb4a46: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6789;

    // 0x140bb4a4b: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6781;

    // 0x140bb4a6a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x33;
    *(uint8_t*)0x7fff001fee16 = 0x4d;
    *(uint8_t*)0x7fff001fee15 = 0x16;
    *(uint8_t*)0x7fff001fee14 = 0xac;
    *(uint8_t*)0x7fff001fee13 = 0x85;
    *(uint8_t*)0x7fff001fee12 = 0xc6;
    *(uint8_t*)0x7fff001fee11 = 0xb4;
    *(uint64_t*)0x7fff001fee10 = v6830;

    // 0x140bb4b38: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v6965;

    // 0x140bb4b3d: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t340;
    *(uint8_t*)0x7fff001fedf6 = t341;
    *(uint8_t*)0x7fff001fedf5 = t342;
    *(uint8_t*)0x7fff001fedf4 = t343;
    *(uint8_t*)0x7fff001fedf3 = t344;
    *(uint8_t*)0x7fff001fedf2 = t345;
    *(uint8_t*)0x7fff001fedf1 = t346;
    *(uint64_t*)0x7fff001fedf0 = v6771;

    // 0x140bb4b47: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v7007;

    // 0x140bb4b5c: mov qword ptr [r12 + 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7097;

    // 0x140bb4b61: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7089;

    // 0x140bb4b7e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v7143;

    // 0x140bb4c90: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v7402;

    // 0x140bb4cac: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v7435;

    // 0x140bb4cbe: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v7462;

    // 0x140bb4cd0: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v7489;

    // 0x140bb4d0b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v7518;

    // 0x140bb4d2a: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7592;

    // 0x140bb4d32: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7584;

    // 0x140bb4dc0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v7774;

    // 0x140bb4dfe: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7846;

    // 0x140bb4e06: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7838;

    // 0x140bb4e87: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t403;
    *(uint8_t*)0x7fff001fefde = t404;
    *(uint8_t*)0x7fff001fefdd = t405;
    *(uint8_t*)0x7fff001fefdc = t406;
    *(uint8_t*)0x7fff001fefdb = t407;
    *(uint8_t*)0x7fff001fefda = t408;
    *(uint8_t*)0x7fff001fefd9 = t409;
    *(uint64_t*)0x7fff001fefd8 = v7988;

    // 0x140435ebc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140435ec1;

    // 0x140435ec9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140435ecd;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;
```
