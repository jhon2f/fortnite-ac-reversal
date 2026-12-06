# Devirtualized pseudocode — chain driver_1403be776

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be776` |
| seed | `0xfab07ac6f0afc7cb` |
| insns_emulated | `3597` |
| expected_insns | `1100` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1070 |
| raw mem_writes | 6093 |
| stmts after lifting | 2451 |
| constant-only writes before fold | 1445 |
| constant-only writes after fold  | 1445 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 775 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x498
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258d0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2938 - v2831)
    t3 = (v2959 - v2837)
    t4 = (v2969 + v2961)
    t5 = zext<?>(v2979)
    t6 = concat(extract<63:8>(v2980), 0x0)
    t7 = (v2837 + v2831)
    t8 = zext<?>(v3108)
    t9 = (v3699 - v3645)
   t10 = (v3709 + v3701)
   t11 = concat(extract<63:8>(v3701), 0x1)
   t12 = (v3645 + v3734)
   t13 = (v3736 + v3730)
   t14 = (v3761 - v3754)
   t15 = (v3771 + v3763)
   t16 = (v3754 + v3734)
   t17 = (v3785 + v3781)
   t18 = (v2951 - v3882)
   t19 = (v3908 + v3900)
   t20 = (v4267 + v2831)
   t21 = (v4269 + v3882)
   t22 = zext<?>(v5904)
   t23 = (v6353 & v6355)
   t24 = (v6357 + v6357)
   t25 = (v6372 + v6355)
   t26 = (v6374 - v6364)
   t27 = (v6419 & v6417)
   t28 = (v6382 & v6417)
   t29 = (v6435 >> 0x2a)
   t30 = (v6355 >> 0x29)
   t31 = zext<?>(v6451)
   t32 = zext<?>(v6467)
   t33 = (v6384 & v6417)
   t34 = zext<?>(v6491)
   t35 = zext<?>(v6500)
   t36 = (v6501 << 0x2a)
   t37 = (v6516 + v6509)
   t38 = (v6654 - v6544)
   t39 = (v6691 - v6693)
   t40 = (v6695 - v6682)
   t41 = (v6682 + v6693)
   t42 = (v6693 - v6672)
   t43 = (v6737 + v6729)
   t44 = (v6756 - v6672)
   t45 = (v6758 + v6749)
   t46 = (v6799 + v6791)
   t47 = (v6891 + v6703)
   t48 = (v6986 + v6978)
   t49 = (v7064 & v7062)
   t50 = (v7052 & v7062)
   t51 = (v7089 >> 0x27)
   t52 = zext<?>(v7100)
   t53 = zext<?>(v7116)
   t54 = zext<?>(v7140)
   t55 = (v7141 << 0x27)
   t56 = zext<?>(v7165)
   t57 = zext<?>(v7173)
   t58 = zext<?>(v7197)
   t59 = (v7230 >> 0x1a)
   t60 = zext<?>(v7239)
   t61 = zext<?>(v7242)
   t62 = concat(0x0, (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, (((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v7284)
   t65 = zext<?>(v7295)
   t66 = zext<?>(v7303)
   t67 = zext<?>(v7312)
   t68 = zext<?>(v7321)
   t69 = (v7313 << 0x1a)
   t70 = (v7041 >> 0x34)
   t71 = zext<?>(v7359)
   t72 = concat(0x0, (((~(v7376) & ~(v7380)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v7384)
   t74 = concat(0x0, ((v7405 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v7409)
   t76 = zext<?>(v7417)
   t77 = concat(0x0, (((~(v7434) & ~(v7438)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7482)
   t79 = zext<?>(v7491)
   t80 = concat(0x0, ((v7512 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7516)
   t82 = zext<?>(v7524)
   t83 = zext<?>(v7532)
   t84 = zext<?>(v7541)
   t85 = zext<?>(v7550)
   t86 = zext<?>(v7559)
   t87 = (v7568 & v7336)
   t88 = (v7560 << 0x34)
   t89 = (v7570 - v7156)
   t90 = (v7584 + v7577)
   t91 = (v7606 - v7156)
   t92 = (v7602 + v7156)
   t93 = (v7608 - v7602)
   t94 = zext<?>(v7740)
   t95 = extract<63:0>(v5904)
   t96 = -(v7743)
   t97 = extract<63:0>(v7740)
   t98 = -((v7755 + zext<?>(v7749)))
   t99 = concat(extract<63:8>(v7336), 0xc4)
  t100 = concat(extract<63:8>(v7336), 0xc5)
  t101 = concat(extract<63:8>(v7871), 0x1)
  t102 = extract<127:64>(zext<?>(v7747))
  t103 = (v7933 | v7938)
  t104 = (v7937 + v7743)
  t105 = ((v7942 + v7755) + zext<?>(v7951))
  t106 = zext<?>(v8510)
  t107 = (v8597 * v8595)
  t108 = (v8603 >> 0x20)
  t109 = (v8612 >> 0x3c)
  t110 = (v8605 >> (zext<64>(extract<7:0>(v8614)) & 0x3f))
  t111 = (v8621 ^ v8599)
  t112 = (v8630 * v8595)
  t113 = (v8637 ^ v8591)
  t114 = (v8662 * v8641)
  t115 = -(v8664)
  t116 = (v8680 * v8641)
  t117 = (v8686 ^ v8591)
  t118 = (v8688 ^ v8682)
  t119 = (v8702 * v8641)
  t120 = (v8708 - v8704)
  t121 = extract<63:56>(v2048)
  t122 = extract<55:48>(v2048)
  t123 = extract<47:40>(v2048)
  t124 = extract<39:32>(v2048)
  t125 = extract<31:24>(v2048)
  t126 = extract<23:16>(v2048)
  t127 = extract<15:8>(v2048)
  t128 = extract<63:56>(v2050)
  t129 = extract<55:48>(v2050)
  t130 = extract<47:40>(v2050)
  t131 = extract<39:32>(v2050)
  t132 = extract<31:24>(v2050)
  t133 = extract<23:16>(v2050)
  t134 = extract<15:8>(v2050)
  t135 = extract<63:56>(v2054)
  t136 = extract<55:48>(v2054)
  t137 = extract<47:40>(v2054)
  t138 = extract<39:32>(v2054)
  t139 = extract<31:24>(v2054)
  t140 = extract<23:16>(v2054)
  t141 = extract<15:8>(v2054)
  t142 = extract<63:56>(v2058)
  t143 = extract<55:48>(v2058)
  t144 = extract<47:40>(v2058)
  t145 = extract<39:32>(v2058)
  t146 = extract<31:24>(v2058)
  t147 = extract<23:16>(v2058)
  t148 = extract<15:8>(v2058)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2051)
  t157 = extract<55:48>(v2051)
  t158 = extract<47:40>(v2051)
  t159 = extract<39:32>(v2051)
  t160 = extract<31:24>(v2051)
  t161 = extract<23:16>(v2051)
  t162 = extract<15:8>(v2051)
  t163 = extract<63:56>(v2053)
  t164 = extract<55:48>(v2053)
  t165 = extract<47:40>(v2053)
  t166 = extract<39:32>(v2053)
  t167 = extract<31:24>(v2053)
  t168 = extract<23:16>(v2053)
  t169 = extract<15:8>(v2053)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2057)
  t178 = extract<55:48>(v2057)
  t179 = extract<47:40>(v2057)
  t180 = extract<39:32>(v2057)
  t181 = extract<31:24>(v2057)
  t182 = extract<23:16>(v2057)
  t183 = extract<15:8>(v2057)
  t184 = extract<63:56>(v2403)
  t185 = extract<55:48>(v2403)
  t186 = extract<47:40>(v2403)
  t187 = extract<39:32>(v2403)
  t188 = extract<31:24>(v2403)
  t189 = extract<23:16>(v2403)
  t190 = extract<15:8>(v2403)
  t191 = extract<63:56>(v2059)
  t192 = extract<55:48>(v2059)
  t193 = extract<47:40>(v2059)
  t194 = extract<39:32>(v2059)
  t195 = extract<31:24>(v2059)
  t196 = extract<23:16>(v2059)
  t197 = extract<15:8>(v2059)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2818)
  t206 = extract<55:48>(v2818)
  t207 = extract<47:40>(v2818)
  t208 = extract<39:32>(v2818)
  t209 = extract<31:24>(v2818)
  t210 = extract<23:16>(v2818)
  t211 = extract<15:8>(v2818)
  t212 = extract<63:56>(v2831)
  t213 = extract<55:48>(v2831)
  t214 = extract<47:40>(v2831)
  t215 = extract<39:32>(v2831)
  t216 = extract<31:24>(v2831)
  t217 = extract<23:16>(v2831)
  t218 = extract<15:8>(v2831)
  t219 = extract<31:0>(v2930)
  t220 = extract<63:56>(v2995)
  t221 = extract<55:48>(v2995)
  t222 = extract<47:40>(v2995)
  t223 = extract<39:32>(v2995)
  t224 = extract<31:24>(v2995)
  t225 = extract<23:16>(v2995)
  t226 = extract<15:8>(v2995)
  t227 = extract<63:56>(v3039)
  t228 = extract<55:48>(v3039)
  t229 = extract<47:40>(v3039)
  t230 = extract<39:32>(v3039)
  t231 = extract<31:24>(v3039)
  t232 = extract<23:16>(v3039)
  t233 = extract<15:8>(v3039)
  t234 = extract<63:56>(v3052)
  t235 = extract<55:48>(v3052)
  t236 = extract<47:40>(v3052)
  t237 = extract<39:32>(v3052)
  t238 = extract<31:24>(v3052)
  t239 = extract<23:16>(v3052)
  t240 = extract<15:8>(v3052)
  t241 = extract<63:56>(v3080)
  t242 = extract<55:48>(v3080)
  t243 = extract<47:40>(v3080)
  t244 = extract<39:32>(v3080)
  t245 = extract<31:24>(v3080)
  t246 = extract<23:16>(v3080)
  t247 = extract<15:8>(v3080)
  t248 = extract<63:56>(v3095)
  t249 = extract<55:48>(v3095)
  t250 = extract<47:40>(v3095)
  t251 = extract<39:32>(v3095)
  t252 = extract<31:24>(v3095)
  t253 = extract<23:16>(v3095)
  t254 = extract<15:8>(v3095)
  t255 = extract<31:0>(v2057)
  t256 = extract<63:56>(v3144)
  t257 = extract<55:48>(v3144)
  t258 = extract<47:40>(v3144)
  t259 = extract<39:32>(v3144)
  t260 = extract<31:24>(v3144)
  t261 = extract<23:16>(v3144)
  t262 = extract<15:8>(v3144)
  t263 = extract<63:56>(v3793)
  t264 = extract<55:48>(v3793)
  t265 = extract<47:40>(v3793)
  t266 = extract<39:32>(v3793)
  t267 = extract<31:24>(v3793)
  t268 = extract<23:16>(v3793)
  t269 = extract<15:8>(v3793)
  t270 = extract<63:56>(v3918)
  t271 = extract<55:48>(v3918)
  t272 = extract<47:40>(v3918)
  t273 = extract<39:32>(v3918)
  t274 = extract<31:24>(v3918)
  t275 = extract<23:16>(v3918)
  t276 = extract<15:8>(v3918)
  t277 = extract<63:56>(v4277)
  t278 = extract<55:48>(v4277)
  t279 = extract<47:40>(v4277)
  t280 = extract<39:32>(v4277)
  t281 = extract<31:24>(v4277)
  t282 = extract<23:16>(v4277)
  t283 = extract<15:8>(v4277)
  t284 = concat(v4387, v4388, v4389, v4390, v4391, v4392, v4393, v4394, v4395, v4396, v4397, v4398, v5118, v5119, v5120, v5121)
  t285 = (extract<31:0>(v6444) & 0x24d5a7)
  t286 = (v6428 - v6421)
  t287 = (extract<31:0>(v6437) + zext<?>(v6461))
  t288 = (v6428 - v6476)
  t289 = (v6467 - (v6451 + zext<?>(v6485)))
  t290 = (v6491 + 0x126ad3)
  t291 = extract<63:56>(v6872)
  t292 = extract<55:48>(v6872)
  t293 = extract<47:40>(v6872)
  t294 = extract<39:32>(v6872)
  t295 = extract<31:24>(v6872)
  t296 = extract<23:16>(v6872)
  t297 = extract<15:8>(v6872)
  t298 = extract<63:56>(v7018)
  t299 = extract<55:48>(v7018)
  t300 = extract<47:40>(v7018)
  t301 = extract<39:32>(v7018)
  t302 = extract<31:24>(v7018)
  t303 = extract<23:16>(v7018)
  t304 = extract<15:8>(v7018)
  t305 = extract<31:0>(v7091)
  t306 = (v7073 - v7066)
  t307 = (extract<31:0>(v7091) + zext<?>(v7110))
  t308 = (v7116 - (v7100 + zext<?>(v7134)))
  t309 = extract<31:0>(v7041)
  t310 = (v7173 & 0x3ffffff)
  t311 = extract<31:0>(v7232)
  t312 = -(v7197)
  t313 = (v7239 + extract<31:0>(v7265))
  t314 = (v7284 & 0x3ffffff)
  t315 = (v7284 - v7242)
  t316 = (v7303 - extract<31:0>(v7282))
  t317 = (0x3ffffff & v7312)
  t318 = extract<31:0>(v7343)
  t319 = -(v7295)
  t320 = (extract<31:0>(v7232) + extract<31:0>(v7265))
  t321 = (v7384 & 0x3ffffff)
  t322 = (extract<31:0>(v7407) & extract<31:0>(v7265))
  t323 = (v7409 | extract<31:0>(v7382))
  t324 = (v7321 - v7295)
  t325 = (v7242 + extract<31:0>(v7282))
  t326 = -(v7482)
  t327 = (v7491 & 0x3ffffff)
  t328 = (extract<31:0>(v7514) & extract<31:0>(v7282))
  t329 = (v7516 | extract<31:0>(v7463))
  t330 = (v7524 + v7359)
  t331 = (v7541 + v7417)
  t332 = (v7550 - v7532)
  t333 = concat(extract<31:0>((v5904 >> 0x60)), extract<31:0>((v5904 >> 0x40)), extract<31:0>((v5904 >> 0x60)), extract<31:0>((v5904 >> 0x40)))
  t334 = extract<63:56>(v7858)
  t335 = extract<55:48>(v7858)
  t336 = extract<47:40>(v7858)
  t337 = extract<39:32>(v7858)
  t338 = extract<31:24>(v7858)
  t339 = extract<23:16>(v7858)
  t340 = extract<15:8>(v7858)
  t341 = extract<63:56>(v7871)
  t342 = extract<55:48>(v7871)
  t343 = extract<47:40>(v7871)
  t344 = extract<39:32>(v7871)
  t345 = extract<31:24>(v7871)
  t346 = extract<23:16>(v7871)
  t347 = extract<15:8>(v7871)
  t348 = extract<63:56>(v7650)
  t349 = extract<55:48>(v7650)
  t350 = extract<47:40>(v7650)
  t351 = extract<39:32>(v7650)
  t352 = extract<31:24>(v7650)
  t353 = extract<23:16>(v7650)
  t354 = extract<15:8>(v7650)
  t355 = extract<63:56>(v7949)
  t356 = extract<55:48>(v7949)
  t357 = extract<47:40>(v7949)
  t358 = extract<39:32>(v7949)
  t359 = extract<31:24>(v7949)
  t360 = extract<23:16>(v7949)
  t361 = extract<15:8>(v7949)
  t362 = extract<63:56>(v7957)
  t363 = extract<55:48>(v7957)
  t364 = extract<47:40>(v7957)
  t365 = extract<39:32>(v7957)
  t366 = extract<31:24>(v7957)
  t367 = extract<23:16>(v7957)
  t368 = extract<15:8>(v7957)
  t369 = concat(v7977, v7978, v7979, v7980, v7981, v7982, v7983, v7984, v7966, v7967, v7968, v7969, v7970, v7971, v7972, v7973)
  t370 = extract<63:56>(v8468)
  t371 = extract<55:48>(v8468)
  t372 = extract<47:40>(v8468)
  t373 = extract<39:32>(v8468)
  t374 = extract<31:24>(v8468)
  t375 = extract<23:16>(v8468)
  t376 = extract<15:8>(v8468)
  t377 = extract<63:56>(v8476)
  t378 = extract<55:48>(v8476)
  t379 = extract<47:40>(v8476)
  t380 = extract<39:32>(v8476)
  t381 = extract<31:24>(v8476)
  t382 = extract<23:16>(v8476)
  t383 = extract<15:8>(v8476)
  t384 = extract<63:56>(v8508)
  t385 = extract<55:48>(v8508)
  t386 = extract<47:40>(v8508)
  t387 = extract<39:32>(v8508)
  t388 = extract<31:24>(v8508)
  t389 = extract<23:16>(v8508)
  t390 = extract<15:8>(v8508)
  t391 = extract<63:56>(v8506)
  t392 = extract<55:48>(v8506)
  t393 = extract<47:40>(v8506)
  t394 = extract<39:32>(v8506)
  t395 = extract<31:24>(v8506)
  t396 = extract<23:16>(v8506)
  t397 = extract<15:8>(v8506)
  t398 = extract<7:0>(v8655)
  t399 = (0x2 * extract<7:0>(v8655))
  t400 = (0x3 * extract<7:0>(v8655))
  t401 = (0x4 * extract<7:0>(v8655))
  t402 = (0x5 * extract<7:0>(v8655))
  t403 = (0x6 * extract<7:0>(v8655))
  t404 = (0x7 * extract<7:0>(v8655))
  t405 = (0x8 * extract<7:0>(v8655))
  t406 = (0x9 * extract<7:0>(v8655))
  t407 = (0xa * extract<7:0>(v8655))
  t408 = (0xb * extract<7:0>(v8655))
  t409 = (0xc * extract<7:0>(v8655))
  t410 = (0xd * extract<7:0>(v8655))
  t411 = (0xe * extract<7:0>(v8655))
  t412 = (0xf * extract<7:0>(v8655))
  t413 = (0x10 * extract<7:0>(v8655))
  t414 = (0x11 * extract<7:0>(v8655))
  t415 = (0x12 * extract<7:0>(v8655))
  t416 = (0x13 * extract<7:0>(v8655))
  t417 = (0x14 * extract<7:0>(v8655))
  t418 = (0x15 * extract<7:0>(v8655))
  t419 = (0x16 * extract<7:0>(v8655))
  t420 = (0x17 * extract<7:0>(v8655))
  t421 = (0x18 * extract<7:0>(v8655))
  t422 = (0x19 * extract<7:0>(v8655))
  t423 = (0x1a * extract<7:0>(v8655))
  t424 = (0x1b * extract<7:0>(v8655))
  t425 = (0x1c * extract<7:0>(v8655))
  t426 = (0x1d * extract<7:0>(v8655))
  t427 = (0x1e * extract<7:0>(v8655))
  t428 = (0x1f * extract<7:0>(v8655))
  t429 = (0x20 * extract<7:0>(v8655))
  t430 = (0x21 * extract<7:0>(v8655))
  t431 = (0x22 * extract<7:0>(v8655))
  t432 = (0x23 * extract<7:0>(v8655))
  t433 = (0x24 * extract<7:0>(v8655))
  t434 = (0x25 * extract<7:0>(v8655))
  t435 = (0x26 * extract<7:0>(v8655))
  t436 = (0x27 * extract<7:0>(v8655))
  t437 = (0x28 * extract<7:0>(v8655))
  t438 = (0x29 * extract<7:0>(v8655))
  t439 = (0x2a * extract<7:0>(v8655))
  t440 = (0x2b * extract<7:0>(v8655))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14138388d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cfd709: mov rbp, rsp
    rbp = v2783;

    // 0x140cfd713: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cfd71e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140cfd727: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140cfd72f: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140cfd767: mov r8, rdx
    r8 = v2875;

    // 0x140cfd791: setb bl
    rbx = t1;

    // 0x140cfd79e: mov rcx, rsi
    rcx = v2936;

    // 0x140cfd7a5: sub rcx, rdi
    rcx = t2;

    // 0x140cfd7a8: mov rax, rcx
    rax = v2951;

    // 0x140cfd7ab: sub rax, r9
    rax = t3;

    // 0x140cfd7b8: add rdx, rax
    rdx = t4;

    // 0x140cfd7bb: mov eax, ebx
    rax = t5;

    // 0x140cfd7bd: or al, r8b
    rax = t6;

    // 0x140cfd7c7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140cfd7d3: add r9, rdi
    r9 = t7;

    // 0x140cfd7d6: add r9, rdx
    r9 = v3008;

    // 0x140cfd7ee: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140cfd7fa: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140cfd809: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140cfd815: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140cfd81d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140cfd82c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140cfd834: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140cfd843: mov eax, dword ptr [r12 + 0x120]
    rax = t8;

    // 0x140cfd86c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140cfd88f: mov r11, rdi
    r11 = v3159;

    // 0x140cfd895: mov rax, r10
    rax = v3093;

    // 0x140cfd898: mov rbx, r10
    rbx = v3093;

    // 0x140cfd8a2: mov r10, rdi
    r10 = v3159;

    // 0x140cfd8af: mov r8, r10
    r8 = v3203;

    // 0x140cfd8ba: mov r15, r11
    r15 = v3165;

    // 0x140cfd8c1: mov r13, rbx
    r13 = v3223;

    // 0x140cfd8cc: mov r11, r8
    r11 = v3242;

    // 0x140cfd8d3: add r11, r15
    r11 = v3229;

    // 0x140cfd8dd: mov r12, r11
    r12 = v3255;

    // 0x140cfd8e0: add r11, r13
    r11 = v3235;

    // 0x140cfd923: or rdi, r11
    rdi = v3293;

    // 0x140cfd926: mov r13, rdi
    r13 = v3406;

    // 0x140cfd95a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2907;

    // 0x140cfd95e: imul r10, r12
    r10 = v3454;

    // 0x140cfd962: mov rdi, rsi
    rdi = v2936;

    // 0x140cfd968: mov rax, rdi
    rax = v3470;

    // 0x140cfd988: mov r15, qword ptr [rbp - 0x18]
    r15 = v2875;

    // 0x140cfd990: add rbx, r11
    rbx = v3525;

    // 0x140cfd9ad: mov rax, r14
    rax = v2833;

    // 0x140cfd9c0: imul r11, r12
    r11 = v3577;

    // 0x140cfd9e1: add r8, r10
    r8 = v3623;

    // 0x140cfda00: mov r10, rax
    r10 = v3565;

    // 0x140cfda06: mov rax, rdx
    rax = v3671;

    // 0x140cfda1b: mov rdx, rcx
    rdx = v2951;

    // 0x140cfda1e: sub rdx, r14
    rdx = t9;

    // 0x140cfda2b: add rdi, rdx
    rdi = t10;

    // 0x140cfda2e: mov dl, byte ptr [rbp - 1]
    rdx = t11;

    // 0x140cfda31: or dl, al
    rdx = t11;

    // 0x140cfda36: imul rdi, rdx
    rdi = v3711;

    // 0x140cfda3a: mov r11, qword ptr [rbp - 0x20]
    r11 = v2831;

    // 0x140cfda3e: add r14, r11
    r14 = t12;

    // 0x140cfda41: add r14, rdi
    r14 = t13;

    // 0x140cfda51: mov rdi, rcx
    rdi = v2951;

    // 0x140cfda54: sub rdi, rax
    rdi = t14;

    // 0x140cfda61: add r9, rdi
    r9 = t15;

    // 0x140cfda64: imul r9, rdx
    r9 = v3773;

    // 0x140cfda68: add rax, r11
    rax = t16;

    // 0x140cfda6b: add rax, r9
    rax = t17;

    // 0x140cfda7f: mov r9, qword ptr [rbp - 0x80]
    r9 = v3065;

    // 0x140cfda96: imul rdi, rdx
    rdi = v3841;

    // 0x140cfdab5: sub rcx, rax
    rcx = t18;

    // 0x140cfdac2: add rsi, rcx
    rsi = t19;

    // 0x140cfdac5: imul rsi, rdx
    rsi = v3910;

    // 0x140cfdaea: mov rax, r10
    rax = v3669;

    // 0x140cfdb04: imul rsi, r12
    rsi = v3974;

    // 0x140cfdb54: mov r15, rsi
    r15 = v4059;

    // 0x140cfdb57: xor r15, r13
    r15 = v4061;

    // 0x140cfdb5e: mov rcx, r15
    rcx = v4072;

    // 0x140cfdb65: mov r11, r15
    r11 = v4072;

    // 0x140cfdb8d: mov r12, rsi
    r12 = v4059;

    // 0x140cfdb90: xor r12, r15
    r12 = v4122;

    // 0x140cfdb97: mov rcx, r12
    rcx = v4133;

    // 0x140cfdb9e: mov r13, r12
    r13 = v4133;

    // 0x140cfdbc9: mov r9, rsi
    r9 = v4059;

    // 0x140cfdbd0: xor r9, r11
    r9 = v4189;

    // 0x140cfdbd7: mov rcx, r9
    rcx = v4211;

    // 0x140cfdbde: mov r15, r9
    r15 = v4211;

    // 0x140cfdc09: add r9, qword ptr [rbp - 0x20]
    r9 = t20;

    // 0x140cfdc0d: add r9, qword ptr [rbp - 0x38]
    r9 = t21;

    // 0x140cfdc18: mov r15, qword ptr [rbp - 0x18]
    r15 = v2875;

    // 0x140cfdc23: or rcx, r12
    rcx = v4182;

    // 0x140cfdc61: xor rsi, rax
    rsi = v4346;

    // 0x140cfdc68: mov rcx, rsi
    rcx = v4355;

    // 0x140cfdc6f: mov r9, rsi
    r9 = v4355;

    // 0x140cfdcad: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3986;

    // 0x140cfdcb4: sub rdx, r10
    rdx = v4453;

    // 0x140cfdcce: imul rdi, rcx
    rdi = v4103;

    // 0x140cfdcd5: mov rcx, rsi
    rcx = v4451;

    // 0x140cfdcdc: add rcx, r10
    rcx = v4513;

    // 0x140cfdcdf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3671;

    // 0x140cfdce7: add rcx, rax
    rcx = v4521;

    // 0x140cfdcf8: mov r12, qword ptr [rbp - 0x98]
    r12 = v3669;

    // 0x140cfdd1f: imul rax, qword ptr [rbp - 0x10]
    rax = v4584;

    // 0x140cfdd58: sub rcx, rdx
    rcx = v4644;

    // 0x140cfdd6c: add rax, rdx
    rax = v4670;

    // 0x140cfdd80: add rcx, rsi
    rcx = v4688;

    // 0x140cfdd94: mov r11, qword ptr [rbp - 0x60]
    r11 = v3093;

    // 0x140cfdd98: mov rdi, r11
    rdi = v4721;

    // 0x140cfdd9b: xor rdi, rax
    rdi = v4719;

    // 0x140cfdda2: mov rcx, rdi
    rcx = v4732;

    // 0x140cfdda9: mov rsi, rdi
    rsi = v4732;

    // 0x140cfddbd: mov r9, r11
    r9 = v4721;

    // 0x140cfddc0: xor r9, r8
    r9 = v4761;

    // 0x140cfddc7: mov rcx, r9
    rcx = v4772;

    // 0x140cfddce: mov rdx, r9
    rdx = v4772;

    // 0x140cfde00: mov rdi, r11
    rdi = v4721;

    // 0x140cfde03: xor rdi, rsi
    rdi = v4840;

    // 0x140cfde0a: mov rcx, rdi
    rcx = v4851;

    // 0x140cfde11: mov r8, rdi
    r8 = v4851;

    // 0x140cfde3c: mov r8, r11
    r8 = v4721;

    // 0x140cfde3f: xor r8, rsi
    r8 = v4907;

    // 0x140cfde46: mov rcx, r8
    rcx = v4918;

    // 0x140cfde4d: mov r9, r8
    r9 = v4918;

    // 0x140cfde81: mov r8, r11
    r8 = v4721;

    // 0x140cfde84: xor r8, rdi
    r8 = v4990;

    // 0x140cfde8b: mov rcx, r8
    rcx = v5001;

    // 0x140cfde92: mov r9, r8
    r9 = v5001;

    // 0x140cfdeb8: mov r9, rdx
    r9 = v5065;

    // 0x140cfdec5: mov r15, rbx
    r15 = v4318;

    // 0x140cfdec8: mov r8, rbx
    r8 = v4318;

    // 0x140cfdecb: xor r8, rdi
    r8 = v5069;

    // 0x140cfded2: mov rcx, r8
    rcx = v5082;

    // 0x140cfded9: mov rdx, r8
    rdx = v5082;

    // 0x140cfdeed: mov ebx, dword ptr [rbp - 8]
    rbx = t8;

    // 0x140cfdef0: mov r10, qword ptr [rbp - 0x30]
    r10 = v3793;

    // 0x140cfdefb: mov r10, r9
    r10 = v5124;

    // 0x140cfdf16: mov r8, r15
    r8 = v5071;

    // 0x140cfdf19: xor r8, rdi
    r8 = v5155;

    // 0x140cfdf20: mov rcx, r8
    rcx = v5166;

    // 0x140cfdf27: mov rsi, r8
    rsi = v5166;

    // 0x140cfdf45: mov r8, r15
    r8 = v5071;

    // 0x140cfdf48: xor r8, rdi
    r8 = v5213;

    // 0x140cfdf4f: mov rcx, r8
    rcx = v5224;

    // 0x140cfdf56: mov r9, r8
    r9 = v5224;

    // 0x140cfdf94: mov r8, rsi
    r8 = v5306;

    // 0x140cfdf97: mov r10, qword ptr [rbp - 0x10]
    r10 = v2907;

    // 0x140cfdfac: sub rsi, rax
    rsi = v5330;

    // 0x140cfdfaf: imul rsi, r8
    rsi = v5332;

    // 0x140cfdfca: mov r8, r15
    r8 = v5071;

    // 0x140cfdfcd: xor r8, rdi
    r8 = v5353;

    // 0x140cfdfd4: mov rcx, r8
    rcx = v5375;

    // 0x140cfdfdb: mov r9, r8
    r9 = v5375;

    // 0x140cfdfef: mov rbx, r10
    rbx = v5415;

    // 0x140cfe008: mov r10, rdi
    r10 = v5448;

    // 0x140cfe015: mov r8, r15
    r8 = v5071;

    // 0x140cfe018: xor r8, rdi
    r8 = v5452;

    // 0x140cfe01f: mov rcx, r8
    rcx = v5463;

    // 0x140cfe026: mov r9, r8
    r9 = v5463;

    // 0x140cfe04b: add rsi, rax
    rsi = v5340;

    // 0x140cfe04e: mov rax, r9
    rax = v5523;

    // 0x140cfe079: mov rdi, rcx
    rdi = v5571;

    // 0x140cfe07c: mov r8, rcx
    r8 = v5571;

    // 0x140cfe07f: xor rdi, rax
    rdi = v5575;

    // 0x140cfe086: mov rcx, rdi
    rcx = v5588;

    // 0x140cfe08d: mov rdx, rdi
    rdx = v5588;

    // 0x140cfe09b: add r14, rsi
    r14 = v5541;

    // 0x140cfe0af: mov rdi, r8
    rdi = v5579;

    // 0x140cfe0b2: xor rdi, rsi
    rdi = v5640;

    // 0x140cfe0b9: mov rcx, rdi
    rcx = v5651;

    // 0x140cfe0c0: mov rax, rdi
    rax = v5651;

    // 0x140cfe0de: mov rdi, r8
    rdi = v5579;

    // 0x140cfe0e1: mov rbx, r8
    rbx = v5579;

    // 0x140cfe0e4: xor rdi, rsi
    rdi = v5698;

    // 0x140cfe0eb: mov rcx, rdi
    rcx = v5711;

    // 0x140cfe0f2: mov r8, rdi
    r8 = v5711;

    // 0x140cfe12e: mov r11, qword ptr [rbp - 0x18]
    r11 = v2875;

    // 0x140cfe153: mov rax, rcx
    rax = v5742;

    // 0x140cfe166: mov rdi, rbx
    rdi = v5702;

    // 0x140cfe169: mov rsi, rbx
    rsi = v5702;

    // 0x140cfe173: xor rdi, r9
    rdi = v5847;

    // 0x140cfe17a: mov rcx, rdi
    rcx = v5871;

    // 0x140cfe181: mov r8, rdi
    r8 = v5871;

    // 0x140cfe195: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3861;

    // 0x140cfe199: movdqu xmm0, xmmword ptr [rcx + rbx]
    zmm0 = t22;

    // 0x140cfe1cc: mov r8, rcx
    r8 = v5958;

    // 0x140cfe1d9: xor rsi, r9
    rsi = v5967;

    // 0x140cfe1e0: mov rcx, rsi
    rcx = v5976;

    // 0x140cfe1e7: mov rax, rsi
    rax = v5976;

    // 0x140cfe1fe: sub rax, r10
    rax = v6023;

    // 0x140cfe20b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4059;

    // 0x140cfe20f: xor rsi, rdx
    rsi = v6039;

    // 0x140cfe216: mov rcx, rsi
    rcx = v6050;

    // 0x140cfe21d: mov rdi, rsi
    rdi = v6050;

    // 0x140cfe246: mov r13, r8
    r13 = v5965;

    // 0x140cfe254: add rdx, r14
    rdx = v5621;

    // 0x140cfe257: mov rsi, rdi
    rsi = v6100;

    // 0x140cfe25d: sub rsi, r10
    rsi = v6147;

    // 0x140cfe260: sub rsi, rcx
    rsi = v6155;

    // 0x140cfe266: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3671;

    // 0x140cfe286: sub rsi, rcx
    rsi = v6163;

    // 0x140cfe29d: add rdx, rcx
    rdx = v6227;

    // 0x140cfe2ad: mov r8, rcx
    r8 = v6245;

    // 0x140cfe2b9: mov r9, qword ptr [rbp - 0x90]
    r9 = v5071;

    // 0x140cfe2c0: mov rsi, r9
    rsi = v6272;

    // 0x140cfe2c6: mov r15, qword ptr [rbp - 0x58]
    r15 = v4481;

    // 0x140cfe2d3: mov rdx, r9
    rdx = v6272;

    // 0x140cfe2dd: add r8, rax
    r8 = v6253;

    // 0x140cfe2e7: sub rdx, rsi
    rdx = v6303;

    // 0x140cfe2ef: add rdx, rsi
    rdx = v6276;

    // 0x140cfe2fc: mov r11, qword ptr [rbp - 0x100]
    r11 = v3052;

    // 0x140cfe303: and rcx, r11
    rcx = t23;

    // 0x140cfe306: add rcx, rcx
    rcx = t24;

    // 0x140cfe313: add rax, r11
    rax = t25;

    // 0x140cfe316: mov rsi, rax
    rsi = v6374;

    // 0x140cfe319: sub rax, rcx
    rax = t26;

    // 0x140cfe31c: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x140cfe320: sub r10, rdx
    r10 = v6392;

    // 0x140cfe323: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5494;

    // 0x140cfe327: mov rcx, rbx
    rcx = v6402;

    // 0x140cfe32e: or r13, qword ptr [rbp - 0xa0]
    r13 = v5819;

    // 0x140cfe33f: mov r8, r11
    r8 = v6355;

    // 0x140cfe342: and r8, rdi
    r8 = t27;

    // 0x140cfe345: and rsi, rdi
    rsi = t28;

    // 0x140cfe348: mov r9, r11
    r9 = v6355;

    // 0x140cfe34b: shr r9, 0x2a
    r9 = t29;

    // 0x140cfe34f: shr r11, 0x29
    r11 = t30;

    // 0x140cfe353: and r11d, 0x24d5a7
    r11 = t31;

    // 0x140cfe35d: adc r9d, 0
    r9 = t32;

    // 0x140cfe361: and rax, rdi
    rax = t33;

    // 0x140cfe367: sbb r9d, r11d
    r9 = t34;

    // 0x140cfe36a: add r9d, 0x126ad3
    r9 = t35;

    // 0x140cfe371: shl r9, 0x2a
    r9 = t36;

    // 0x140cfe375: sub rax, rdx
    rax = v6476;

    // 0x140cfe378: add rax, r9
    rax = t37;

    // 0x140cfe37b: sub rax, rcx
    rax = v6524;

    // 0x140cfe382: mov r8, qword ptr [rbp - 0x108]
    r8 = v3095;

    // 0x140cfe389: mov rsi, r8
    rsi = v6544;

    // 0x140cfe38c: sub rsi, rdx
    rsi = v6546;

    // 0x140cfe38f: sub rsi, rcx
    rsi = v6548;

    // 0x140cfe392: add rcx, rax
    rcx = v6540;

    // 0x140cfe395: sub rsi, rax
    rsi = v6556;

    // 0x140cfe39c: mov rdx, r10
    rdx = v6394;

    // 0x140cfe39f: sub rdx, rcx
    rdx = v6582;

    // 0x140cfe3a6: add rax, rsi
    rax = v6592;

    // 0x140cfe3a9: sub rdx, rsi
    rdx = v6584;

    // 0x140cfe3b0: add rdx, rax
    rdx = v6596;

    // 0x140cfe3d1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2995;

    // 0x140cfe3d8: sub rdi, r8
    rdi = t38;

    // 0x140cfe3db: mov rdx, rbx
    rdx = v6402;

    // 0x140cfe3de: mov r11, rbx
    r11 = v6402;

    // 0x140cfe3e5: add r8, rdx
    r8 = v6544;

    // 0x140cfe3f5: mov r14, r12
    r14 = v4556;

    // 0x140cfe3f8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3024;

    // 0x140cfe3ff: mov rax, qword ptr [rbp - 0x20]
    rax = v2831;

    // 0x140cfe403: sub rsi, rax
    rsi = t39;

    // 0x140cfe406: sub rsi, rbx
    rsi = t40;

    // 0x140cfe409: mov r9, qword ptr [rbp - 0x38]
    r9 = v3882;

    // 0x140cfe410: add rbx, rax
    rbx = t41;

    // 0x140cfe413: sub rax, r8
    rax = t42;

    // 0x140cfe416: mov r12, rcx
    r12 = v6646;

    // 0x140cfe419: add r12, rax
    r12 = t43;

    // 0x140cfe429: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3078;

    // 0x140cfe42d: sub rcx, r8
    rcx = t44;

    // 0x140cfe430: add rcx, rax
    rcx = t45;

    // 0x140cfe433: mov r10, r13
    r10 = v6410;

    // 0x140cfe43e: sub rcx, r12
    rcx = v6766;

    // 0x140cfe44b: add rax, rcx
    rax = t46;

    // 0x140cfe44e: add rdx, r12
    rdx = v6787;

    // 0x140cfe451: mov rcx, rdi
    rcx = v6656;

    // 0x140cfe454: sub rcx, rdx
    rcx = v6817;

    // 0x140cfe457: add r12, r8
    r12 = v6672;

    // 0x140cfe45a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6192;

    // 0x140cfe462: sub rcx, rax
    rcx = v6819;

    // 0x140cfe465: add r12, rax
    r12 = v6827;

    // 0x140cfe470: add r12, rcx
    r12 = v6849;

    // 0x140cfe481: add rax, rsi
    rax = t47;

    // 0x140cfe492: or r13, r11
    r13 = v6666;

    // 0x140cfe495: mov rcx, r13
    rcx = v6919;

    // 0x140cfe49c: sub r9, rcx
    r9 = v6713;

    // 0x140cfe4ac: sub rax, rcx
    rax = v6893;

    // 0x140cfe4af: add rbx, rcx
    rbx = v6721;

    // 0x140cfe4b6: sub rax, rdx
    rax = v6950;

    // 0x140cfe4b9: add rbx, rdx
    rbx = v6958;

    // 0x140cfe4c6: add rcx, rbx
    rcx = t48;

    // 0x140cfe4c9: or r15, rdi
    r15 = v6835;

    // 0x140cfe4d4: add rcx, rax
    rcx = v6988;

    // 0x140cfe4db: mov r14, qword ptr [rbp - 0x90]
    r14 = v5071;

    // 0x140cfe4e2: mov rax, r14
    rax = v7037;

    // 0x140cfe4e5: mov r11, qword ptr [rbp - 0x138]
    r11 = v3039;

    // 0x140cfe4ec: or rax, r11
    rax = v7041;

    // 0x140cfe4ef: lea rcx, [r14 + r11]
    rcx = v7041;

    // 0x140cfe4f3: mov rsi, rcx
    rsi = v7050;

    // 0x140cfe503: mov rdi, r11
    rdi = v7041;

    // 0x140cfe506: and rdi, rax
    rdi = t49;

    // 0x140cfe509: and rsi, rax
    rsi = t50;

    // 0x140cfe50c: mov r12, r14
    r12 = v7037;

    // 0x140cfe513: mov r8, r11
    r8 = v7041;

    // 0x140cfe516: shr r8, 0x27
    r8 = t51;

    // 0x140cfe51d: or ebx, r8d
    rbx = t52;

    // 0x140cfe523: adc r12d, r8d
    r12 = t53;

    // 0x140cfe52c: sbb r12d, ebx
    r12 = t54;

    // 0x140cfe52f: shl r12, 0x27
    r12 = t55;

    // 0x140cfe533: or r12, rcx
    r12 = v7149;

    // 0x140cfe539: or eax, r11d
    rax = t56;

    // 0x140cfe53c: lea ebx, [r14 + r11]
    rbx = t57;

    // 0x140cfe540: mov edi, ebx
    rdi = t57;

    // 0x140cfe54f: and edi, edx
    rdi = t58;

    // 0x140cfe553: mov r15, r14
    r15 = v7037;

    // 0x140cfe560: mov rax, r11
    rax = v7041;

    // 0x140cfe563: shr rax, 0x1a
    rax = t59;

    // 0x140cfe567: lea r9d, [r15 + rax]
    r9 = t60;

    // 0x140cfe56b: or r15d, eax
    r15 = t61;

    // 0x140cfe573: seta sil
    rsi = t62;

    // 0x140cfe57c: seta r8b
    r8 = t63;

    // 0x140cfe580: add r9d, esi
    r9 = t64;

    // 0x140cfe583: mov edi, r9d
    rdi = t64;

    // 0x140cfe586: and edi, edx
    rdi = t65;

    // 0x140cfe588: sub r9d, r15d
    r9 = t66;

    // 0x140cfe58b: sub r9d, r8d
    r9 = t67;

    // 0x140cfe58e: and edx, r9d
    rdx = t68;

    // 0x140cfe591: shl r9, 0x1a
    r9 = t69;

    // 0x140cfe595: or rbx, r9
    rbx = v7329;

    // 0x140cfe598: shr r11, 0x34
    r11 = t70;

    // 0x140cfe5a3: or r9d, r11d
    r9 = t71;

    // 0x140cfe5ab: seta cl
    rcx = t72;

    // 0x140cfe5ae: add eax, esi
    rax = t73;

    // 0x140cfe5b8: sete r10b
    r10 = t74;

    // 0x140cfe5bc: and r10d, esi
    r10 = t75;

    // 0x140cfe5bf: or r10d, ecx
    r10 = t76;

    // 0x140cfe5c6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4277;

    // 0x140cfe5cd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3918;

    // 0x140cfe5d9: seta al
    rax = t77;

    // 0x140cfe5e6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4535;

    // 0x140cfe5ea: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4700;

    // 0x140cfe5f5: add r15d, r8d
    r15 = t78;

    // 0x140cfe5f8: neg r15d
    r15 = t79;

    // 0x140cfe604: sete cl
    rcx = t80;

    // 0x140cfe607: and ecx, r8d
    rcx = t81;

    // 0x140cfe60a: or ecx, eax
    rcx = t82;

    // 0x140cfe60c: add ecx, r9d
    rcx = t83;

    // 0x140cfe60f: add r14d, r11d
    r14 = t84;

    // 0x140cfe612: add r14d, r10d
    r14 = t85;

    // 0x140cfe615: sub r14d, ecx
    r14 = t86;

    // 0x140cfe622: and rax, rbx
    rax = t87;

    // 0x140cfe625: shl r14, 0x34
    r14 = t88;

    // 0x140cfe629: sub rax, r12
    rax = t89;

    // 0x140cfe62c: add rax, r14
    rax = t90;

    // 0x140cfe62f: mov r15, qword ptr [rbp - 0x30]
    r15 = v5312;

    // 0x140cfe633: imul rax, r15
    rax = v7592;

    // 0x140cfe637: mov r9, qword ptr [rbp - 0x140]
    r9 = v3080;

    // 0x140cfe63e: sub r9, r12
    r9 = t91;

    // 0x140cfe641: lea rcx, [rax + r12]
    rcx = t92;

    // 0x140cfe645: sub r9, rax
    r9 = t93;

    // 0x140cfe648: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6410;

    // 0x140cfe64c: mov rax, rdx
    rax = v7626;

    // 0x140cfe64f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6996;

    // 0x140cfe653: or rax, rsi
    rax = v7630;

    // 0x140cfe656: or rax, qword ptr [rbp - 0x10]
    rax = v5494;

    // 0x140cfe65e: add r9, rcx
    r9 = v7616;

    // 0x140cfe661: mov r10, qword ptr [rbp - 0x60]
    r10 = v3093;

    // 0x140cfe665: mov rax, qword ptr [rbp - 0x130]
    rax = v3406;

    // 0x140cfe66c: sub r10, rax
    r10 = v7658;

    // 0x140cfe673: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5702;

    // 0x140cfe67a: sub rcx, rax
    rcx = v7674;

    // 0x140cfe67d: add rax, r13
    rax = v7670;

    // 0x140cfe680: sub rcx, r13
    rcx = v7676;

    // 0x140cfe683: sub r10, r13
    r10 = v7662;

    // 0x140cfe68a: add rax, rcx
    rax = v7708;

    // 0x140cfe68d: sub r10, rcx
    r10 = v7700;

    // 0x140cfe694: add r10, rax
    r10 = v7712;

    // 0x140cfe697: pshufd xmm1, xmm0, 0xee
    zmm1 = t94;

    // 0x140cfe69c: movq rsi, xmm0
    rsi = t95;

    // 0x140cfe6a1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3118;

    // 0x140cfe6a8: sub rdx, rsi
    rdx = t96;

    // 0x140cfe6ab: movq rdi, xmm1
    rdi = t97;

    // 0x140cfe6b0: mov r8, qword ptr [rbp - 0x158]
    r8 = v3131;

    // 0x140cfe6b7: sbb r8, rdi
    r8 = t98;

    // 0x140cfe6ba: mov r14, qword ptr [rbp - 0x98]
    r14 = v3669;

    // 0x140cfe6c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3671;

    // 0x140cfe6d8: mov r11, rcx
    r11 = v7794;

    // 0x140cfe6db: mov rax, qword ptr [rbp - 0xc8]
    rax = v5934;

    // 0x140cfe6ec: mov bl, byte ptr [rbp - 8]
    rbx = t99;

    // 0x140cfe6ef: or bl, cl
    rbx = t100;

    // 0x140cfe6f8: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x140cfe6ff: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6314;

    // 0x140cfe70a: mov rax, qword ptr [rbp - 0x78]
    rax = v6616;

    // 0x140cfe713: mov rax, qword ptr [rbp - 0x20]
    rax = v6872;

    // 0x140cfe71c: mov rax, qword ptr [rbp - 0x38]
    rax = v7018;

    // 0x140cfe735: setne al
    rax = t101;

    // 0x140cfe738: or al, cl
    rax = t101;

    // 0x140cfe73a: and al, bl
    rax = t101;

    // 0x140cfe73f: or rcx, r11
    rcx = v7922;

    // 0x140cfe742: mov rax, rcx
    rax = v7924;

    // 0x140cfe745: imul rcx, r8
    rcx = v7759;

    // 0x140cfe749: mul rdx
    rax = v7747;
    rdx = t102;

    // 0x140cfe74c: or rcx, rdx
    rcx = t103;

    // 0x140cfe74f: add rax, rsi
    rax = t104;

    // 0x140cfe752: adc rcx, rdi
    rcx = t105;

    // 0x140cfe76f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5124;

    // 0x140cfe784: add rax, rcx
    rax = v7995;

    // 0x140cfe787: imul rax, r15
    rax = v7997;

    // 0x140cfe78b: mov r10, qword ptr [rbp - 0x160]
    r10 = v3144;

    // 0x140cfe792: mov r8, qword ptr [rbp - 0x128]
    r8 = v4322;

    // 0x140cfe799: sub r10, r8
    r10 = v8009;

    // 0x140cfe7ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5494;

    // 0x140cfe7b8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4277;

    // 0x140cfe7bf: sub r11, r8
    r11 = v8049;

    // 0x140cfe7c2: sub r11, rsi
    r11 = v8051;

    // 0x140cfe7d7: add r8, rsi
    r8 = v8045;

    // 0x140cfe7da: mov r9, qword ptr [rbp - 0x80]
    r9 = v3065;

    // 0x140cfe7de: sub r9, r8
    r9 = v8088;

    // 0x140cfe7e4: sub r9, r11
    r9 = v8098;

    // 0x140cfe7f4: add r8, r11
    r8 = v8067;

    // 0x140cfe7f7: add r11, rsi
    r11 = v8045;

    // 0x140cfe7fa: mov rsi, r10
    rsi = v8013;

    // 0x140cfe7fd: sub rsi, r11
    rsi = v8140;

    // 0x140cfe800: mov r10, qword ptr [rbp - 0x18]
    r10 = v6192;

    // 0x140cfe808: add r8, rdi
    r8 = v8152;

    // 0x140cfe80b: sub rsi, rdi
    rsi = v8142;

    // 0x140cfe80e: mov r11, qword ptr [rbp - 0x58]
    r11 = v6285;

    // 0x140cfe816: add rsi, r8
    rsi = v8156;

    // 0x140cfe821: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5523;

    // 0x140cfe828: mov r8, qword ptr [rbp - 0x40]
    r8 = v6100;

    // 0x140cfe843: mov r8, rdi
    r8 = v8219;

    // 0x140cfe857: add rdi, rsi
    rdi = v8231;

    // 0x140cfe862: sub rcx, rdx
    rcx = v8021;

    // 0x140cfe884: mov rsi, rbx
    rsi = v7989;

    // 0x140cfe88b: sub rcx, rdi
    rcx = v8262;

    // 0x140cfe899: sub rcx, r8
    rcx = v8292;

    // 0x140cfe8ad: sub rcx, r9
    rcx = v8312;

    // 0x140cfe8c1: add rsi, qword ptr [rbp - 0x68]
    rsi = v3078;

    // 0x140cfe8c8: add rsi, rdx
    rsi = v8364;

    // 0x140cfe8cb: add rsi, rdi
    rsi = v8372;

    // 0x140cfe8ce: add rsi, r8
    rsi = v8380;

    // 0x140cfe8d1: add rsi, r9
    rsi = v8388;

    // 0x140cfe8d4: add rsi, r10
    rsi = v8396;

    // 0x140cfe8ee: pop rbp
    rbp = v2057;

    // 0x1403937c3: mov rsp, r12
    rsp = v7830;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7845;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7858;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7871;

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
    r9 = v7650;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7732;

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
    zmm0 = t106;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8178;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8462;

    // 0x14014ff7b: mov rax, rcx
    rax = v8456;

    // 0x14014ff88: mov r10, rsi
    r10 = v8591;

    // 0x14014ff8b: imul r10, r8
    r10 = t107;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8599;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t108;

    // 0x14014ff96: mov rcx, r10
    rcx = v8599;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t109;

    // 0x14014ff9d: shr rbx, cl
    rbx = t110;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8513;

    // 0x14014ffa3: xor rbx, r10
    rbx = t111;

    // 0x14014ffa6: imul rbx, r8
    rbx = t112;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t113;

    // 0x14014ffb1: or rax, r9
    rax = v8486;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t114;

    // 0x14014ffc9: neg rcx
    rcx = t115;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t116;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t117;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t118;

    // 0x14014fff8: imul rdx, rbx
    rdx = t119;

    // 0x140150003: sub r9, rdx
    r9 = t120;

    // 0x140150006: mov rdx, rax
    rdx = v8655;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t121;
    *(uint8_t*)0x7fff001fee4e = t122;
    *(uint8_t*)0x7fff001fee4d = t123;
    *(uint8_t*)0x7fff001fee4c = t124;
    *(uint8_t*)0x7fff001fee4b = t125;
    *(uint8_t*)0x7fff001fee4a = t126;
    *(uint8_t*)0x7fff001fee49 = t127;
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
    *(uint8_t*)0x7fff001fee77 = t128;
    *(uint8_t*)0x7fff001fee76 = t129;
    *(uint8_t*)0x7fff001fee75 = t130;
    *(uint8_t*)0x7fff001fee74 = t131;
    *(uint8_t*)0x7fff001fee73 = t132;
    *(uint8_t*)0x7fff001fee72 = t133;
    *(uint8_t*)0x7fff001fee71 = t134;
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
    *(uint8_t*)0x7fff001fee97 = t135;
    *(uint8_t*)0x7fff001fee96 = t136;
    *(uint8_t*)0x7fff001fee95 = t137;
    *(uint8_t*)0x7fff001fee94 = t138;
    *(uint8_t*)0x7fff001fee93 = t139;
    *(uint8_t*)0x7fff001fee92 = t140;
    *(uint8_t*)0x7fff001fee91 = t141;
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
    *(uint8_t*)0x7fff001feecf = t142;
    *(uint8_t*)0x7fff001feece = t143;
    *(uint8_t*)0x7fff001feecd = t144;
    *(uint8_t*)0x7fff001feecc = t145;
    *(uint8_t*)0x7fff001feecb = t146;
    *(uint8_t*)0x7fff001feeca = t147;
    *(uint8_t*)0x7fff001feec9 = t148;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001fef2f = t156;
    *(uint8_t*)0x7fff001fef2e = t157;
    *(uint8_t*)0x7fff001fef2d = t158;
    *(uint8_t*)0x7fff001fef2c = t159;
    *(uint8_t*)0x7fff001fef2b = t160;
    *(uint8_t*)0x7fff001fef2a = t161;
    *(uint8_t*)0x7fff001fef29 = t162;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t163;
    *(uint8_t*)0x7fff001fef3e = t164;
    *(uint8_t*)0x7fff001fef3d = t165;
    *(uint8_t*)0x7fff001fef3c = t166;
    *(uint8_t*)0x7fff001fef3b = t167;
    *(uint8_t*)0x7fff001fef3a = t168;
    *(uint8_t*)0x7fff001fef39 = t169;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t170;
    *(uint8_t*)0x7fff001fef46 = t171;
    *(uint8_t*)0x7fff001fef45 = t172;
    *(uint8_t*)0x7fff001fef44 = t173;
    *(uint8_t*)0x7fff001fef43 = t174;
    *(uint8_t*)0x7fff001fef42 = t175;
    *(uint8_t*)0x7fff001fef41 = t176;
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
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef97 = t184;
    *(uint8_t*)0x7fff001fef96 = t185;
    *(uint8_t*)0x7fff001fef95 = t186;
    *(uint8_t*)0x7fff001fef94 = t187;
    *(uint8_t*)0x7fff001fef93 = t188;
    *(uint8_t*)0x7fff001fef92 = t189;
    *(uint8_t*)0x7fff001fef91 = t190;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t191;
    *(uint8_t*)0x7fff001fef9e = t192;
    *(uint8_t*)0x7fff001fef9d = t193;
    *(uint8_t*)0x7fff001fef9c = t194;
    *(uint8_t*)0x7fff001fef9b = t195;
    *(uint8_t*)0x7fff001fef9a = t196;
    *(uint8_t*)0x7fff001fef99 = t197;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t198;
    *(uint8_t*)0x7fff001fefb6 = t199;
    *(uint8_t*)0x7fff001fefb5 = t200;
    *(uint8_t*)0x7fff001fefb4 = t201;
    *(uint8_t*)0x7fff001fefb3 = t202;
    *(uint8_t*)0x7fff001fefb2 = t203;
    *(uint8_t*)0x7fff001fefb1 = t204;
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

    // 0x1403be78d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14138389e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413838ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413838c1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cfd708: push rbp
    *(uint8_t*)0x7fff001fee37 = t177;
    *(uint8_t*)0x7fff001fee36 = t178;
    *(uint8_t*)0x7fff001fee35 = t179;
    *(uint8_t*)0x7fff001fee34 = t180;
    *(uint8_t*)0x7fff001fee33 = t181;
    *(uint8_t*)0x7fff001fee32 = t182;
    *(uint8_t*)0x7fff001fee31 = t183;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cfd717: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb1;
    *(uint8_t*)0x7fff001fed86 = 0xe5;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0xa6;
    *(uint8_t*)0x7fff001fed83 = 0x9a;
    *(uint8_t*)0x7fff001fed82 = 0x80;
    *(uint8_t*)0x7fff001fed81 = 0xfa;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x140cfd723: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t205;
    *(uint8_t*)0x7fff001fedbe = t206;
    *(uint8_t*)0x7fff001fedbd = t207;
    *(uint8_t*)0x7fff001fedbc = t208;
    *(uint8_t*)0x7fff001fedbb = t209;
    *(uint8_t*)0x7fff001fedba = t210;
    *(uint8_t*)0x7fff001fedb9 = t211;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x140cfd74e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa6eaec3070e17211;

    // 0x140cfd751: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140cfd761: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa6eaec3070e17212;

    // 0x140cfd76a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140cfd77a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ec7613c935c097e;

    // 0x140cfd780: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x140cfd78e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ec7613c935c097d;

    // 0x140cfd7a1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t212;
    *(uint8_t*)0x7fff001fee16 = t213;
    *(uint8_t*)0x7fff001fee15 = t214;
    *(uint8_t*)0x7fff001fee14 = t215;
    *(uint8_t*)0x7fff001fee13 = t216;
    *(uint8_t*)0x7fff001fee12 = t217;
    *(uint8_t*)0x7fff001fee11 = t218;
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x140cfd7bb: mov eax, ebx
    *(bytes<0>*)<sym> = t219;

    // 0x140cfd7cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t220;
    *(uint8_t*)0x7fff001fed1e = t221;
    *(uint8_t*)0x7fff001fed1d = t222;
    *(uint8_t*)0x7fff001fed1c = t223;
    *(uint8_t*)0x7fff001fed1b = t224;
    *(uint8_t*)0x7fff001fed1a = t225;
    *(uint8_t*)0x7fff001fed19 = t226;
    *(uint64_t*)0x7fff001fed18 = v2995;

    // 0x140cfd7de: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3024;

    // 0x140cfd7f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t227;
    *(uint8_t*)0x7fff001fecfe = t228;
    *(uint8_t*)0x7fff001fecfd = t229;
    *(uint8_t*)0x7fff001fecfc = t230;
    *(uint8_t*)0x7fff001fecfb = t231;
    *(uint8_t*)0x7fff001fecfa = t232;
    *(uint8_t*)0x7fff001fecf9 = t233;
    *(uint64_t*)0x7fff001fecf8 = v3039;

    // 0x140cfd802: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t234;
    *(uint8_t*)0x7fff001fed36 = t235;
    *(uint8_t*)0x7fff001fed35 = t236;
    *(uint8_t*)0x7fff001fed34 = t237;
    *(uint8_t*)0x7fff001fed33 = t238;
    *(uint8_t*)0x7fff001fed32 = t239;
    *(uint8_t*)0x7fff001fed31 = t240;
    *(uint64_t*)0x7fff001fed30 = v3052;

    // 0x140cfd811: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3065;

    // 0x140cfd825: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t241;
    *(uint8_t*)0x7fff001fecf6 = t242;
    *(uint8_t*)0x7fff001fecf5 = t243;
    *(uint8_t*)0x7fff001fecf4 = t244;
    *(uint8_t*)0x7fff001fecf3 = t245;
    *(uint8_t*)0x7fff001fecf2 = t246;
    *(uint8_t*)0x7fff001fecf1 = t247;
    *(uint64_t*)0x7fff001fecf0 = v3080;

    // 0x140cfd83c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t248;
    *(uint8_t*)0x7fff001fed2e = t249;
    *(uint8_t*)0x7fff001fed2d = t250;
    *(uint8_t*)0x7fff001fed2c = t251;
    *(uint8_t*)0x7fff001fed2b = t252;
    *(uint8_t*)0x7fff001fed2a = t253;
    *(uint8_t*)0x7fff001fed29 = t254;
    *(uint64_t*)0x7fff001fed28 = v3095;

    // 0x140cfd843: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t255;

    // 0x140cfd84b: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t181;
    *(uint8_t*)0x7fff001fee2a = t182;
    *(uint8_t*)0x7fff001fee29 = t183;
    *(uint32_t*)0x7fff001fee28 = v3108;

    // 0x140cfd856: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3118;

    // 0x140cfd865: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3131;

    // 0x140cfd874: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t256;
    *(uint8_t*)0x7fff001fecd6 = t257;
    *(uint8_t*)0x7fff001fecd5 = t258;
    *(uint8_t*)0x7fff001fecd4 = t259;
    *(uint8_t*)0x7fff001fecd3 = t260;
    *(uint8_t*)0x7fff001fecd2 = t261;
    *(uint8_t*)0x7fff001fecd1 = t262;
    *(uint64_t*)0x7fff001fecd0 = v3144;

    // 0x140cfd89b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3093;

    // 0x140cfd8d6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x140cfd90c: cmp r15, r12
    *(bytes<0>*)<sym> = v3229;

    // 0x140cfd916: cmp r12, r11
    *(bytes<0>*)<sym> = v3286;

    // 0x140cfd929: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3406;

    // 0x140cfd981: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x140cfd9fd: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xa548a06761daf6a8;

    // 0x140cfda09: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3671;

    // 0x140cfda17: mov qword ptr [rdx + r9], r13
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v3413;

    // 0x140cfda6e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t263;
    *(uint8_t*)0x7fff001fee06 = t264;
    *(uint8_t*)0x7fff001fee05 = t265;
    *(uint8_t*)0x7fff001fee04 = t266;
    *(uint8_t*)0x7fff001fee03 = t267;
    *(uint8_t*)0x7fff001fee02 = t268;
    *(uint8_t*)0x7fff001fee01 = t269;
    *(uint64_t*)0x7fff001fee00 = v3793;

    // 0x140cfdaa0: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3861;

    // 0x140cfdab1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3882;

    // 0x140cfdac9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v3918;

    // 0x140cfdaed: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x7b;
    *(uint8_t*)0x7fff001fed9e = 0xc4;
    *(uint8_t*)0x7fff001fed9d = 0x75;
    *(uint8_t*)0x7fff001fed9c = 0xdd;
    *(uint8_t*)0x7fff001fed9b = 0x8e;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0xc8;
    *(uint64_t*)0x7fff001fed98 = v3669;

    // 0x140cfdb0b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3986;

    // 0x140cfdbcc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4059;

    // 0x140cfdc11: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t277;
    *(uint8_t*)0x7fff001fed8e = t278;
    *(uint8_t*)0x7fff001fed8d = t279;
    *(uint8_t*)0x7fff001fed8c = t280;
    *(uint8_t*)0x7fff001fed8b = t281;
    *(uint8_t*)0x7fff001fed8a = t282;
    *(uint8_t*)0x7fff001fed89 = t283;
    *(uint64_t*)0x7fff001fed88 = v4277;

    // 0x140cfdc42: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4322;

    // 0x140cfdc50: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x140cfdc9e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfdca7: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x140cfdcca: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4481;

    // 0x140cfdcea: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x8a;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0x63;
    *(uint8_t*)0x7fff001fedc2 = 0x6a;
    *(uint8_t*)0x7fff001fedc1 = 0xa7;
    *(uint64_t*)0x7fff001fedc0 = v4535;

    // 0x140cfdd83: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4700;

    // 0x140cfdeb2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6929f26142facc5;

    // 0x140cfdef4: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001fecb3 = t181;
    *(uint8_t*)0x7fff001fecb2 = t182;
    *(uint8_t*)0x7fff001fecb1 = t183;
    *(uint32_t*)0x7fff001fecb0 = v3108;

    // 0x140cfdefe: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5124;

    // 0x140cfdf9e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5312;

    // 0x140cfdfc3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5071;

    // 0x140cfe001: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe45a51682789fb4b;

    // 0x140cfe036: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5494;

    // 0x140cfe044: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x32;
    *(uint8_t*)0x7fff001fed4e = 0x69;
    *(uint8_t*)0x7fff001fed4d = 0x56;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0xbb;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xa;
    *(uint64_t*)0x7fff001fed48 = v5523;

    // 0x140cfe109: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x48;
    *(uint8_t*)0x7fff001fed56 = 0x64;
    *(uint8_t*)0x7fff001fed55 = 0xf2;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x8b;
    *(uint8_t*)0x7fff001fed51 = 0x9;
    *(uint64_t*)0x7fff001fed50 = v5742;

    // 0x140cfe127: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xe9;
    *(uint8_t*)0x7fff001fed5e = 0x1e;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0xf4;
    *(uint8_t*)0x7fff001fed5b = 0x9a;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0x65;
    *(uint64_t*)0x7fff001fed58 = v5780;

    // 0x140cfe148: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5819;

    // 0x140cfe16c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5702;

    // 0x140cfe199: movdqu xmm0, xmmword ptr [rcx + rbx]
    *(bytes<0>*)<sym> = t284;

    // 0x140cfe1b8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x14;
    *(uint8_t*)0x7fff001fed6e = 0x1c;
    *(uint8_t*)0x7fff001fed6d = 0xf2;
    *(uint8_t*)0x7fff001fed6c = 0xf4;
    *(uint8_t*)0x7fff001fed6b = 0xc8;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0x19;
    *(uint64_t*)0x7fff001fed68 = v5934;

    // 0x140cfe23e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x11;
    *(uint8_t*)0x7fff001fedf6 = 0x33;
    *(uint8_t*)0x7fff001fedf5 = 0x2f;
    *(uint8_t*)0x7fff001fedf4 = 0xb4;
    *(uint8_t*)0x7fff001fedf3 = 0x25;
    *(uint8_t*)0x7fff001fedf2 = 0xf;
    *(uint8_t*)0x7fff001fedf1 = 0xa3;
    *(uint64_t*)0x7fff001fedf0 = v6100;

    // 0x140cfe249: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5965;

    // 0x140cfe282: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6192;

    // 0x140cfe2e0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd4;
    *(uint8_t*)0x7fff001fed7e = 0xef;
    *(uint8_t*)0x7fff001fed7d = 0xe6;
    *(uint8_t*)0x7fff001fed7c = 0x69;
    *(uint8_t*)0x7fff001fed7b = 0x59;
    *(uint8_t*)0x7fff001fed7a = 0xbd;
    *(uint8_t*)0x7fff001fed79 = 0x7a;
    *(uint64_t*)0x7fff001fed78 = v6314;

    // 0x140cfe353: and r11d, 0x24d5a7
    *(bytes<0>*)<sym> = t285;

    // 0x140cfe35a: cmp rsi, r8
    *(bytes<0>*)<sym> = t286;

    // 0x140cfe35d: adc r9d, 0
    *(bytes<0>*)<sym> = t287;

    // 0x140cfe364: cmp rsi, rax
    *(bytes<0>*)<sym> = t288;

    // 0x140cfe367: sbb r9d, r11d
    *(bytes<0>*)<sym> = t289;

    // 0x140cfe36a: add r9d, 0x126ad3
    *(bytes<0>*)<sym> = t290;

    // 0x140cfe3b3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6616;

    // 0x140cfe436: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6410;

    // 0x140cfe468: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6285;

    // 0x140cfe473: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t291;
    *(uint8_t*)0x7fff001fee16 = t292;
    *(uint8_t*)0x7fff001fee15 = t293;
    *(uint8_t*)0x7fff001fee14 = t294;
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint64_t*)0x7fff001fee10 = v6872;

    // 0x140cfe4cc: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6996;

    // 0x140cfe4d7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v7018;

    // 0x140cfe51d: or ebx, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x140cfe520: cmp rsi, rdi
    *(bytes<0>*)<sym> = t306;

    // 0x140cfe523: adc r12d, r8d
    *(bytes<0>*)<sym> = t307;

    // 0x140cfe529: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7073;

    // 0x140cfe52c: sbb r12d, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x140cfe539: or eax, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x140cfe53c: lea ebx, [r14 + r11]
    *(bytes<0>*)<sym> = t309;

    // 0x140cfe54f: and edi, edx
    *(bytes<0>*)<sym> = t310;

    // 0x140cfe567: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t311;

    // 0x140cfe56b: or r15d, eax
    *(bytes<0>*)<sym> = t311;

    // 0x140cfe570: cmp r8d, edi
    *(bytes<0>*)<sym> = t312;

    // 0x140cfe57a: cmp ebx, edi
    *(bytes<0>*)<sym> = t312;

    // 0x140cfe580: add r9d, esi
    *(bytes<0>*)<sym> = t313;

    // 0x140cfe586: and edi, edx
    *(bytes<0>*)<sym> = t314;

    // 0x140cfe588: sub r9d, r15d
    *(bytes<0>*)<sym> = t315;

    // 0x140cfe58b: sub r9d, r8d
    *(bytes<0>*)<sym> = t316;

    // 0x140cfe58e: and edx, r9d
    *(bytes<0>*)<sym> = t317;

    // 0x140cfe5a3: or r9d, r11d
    *(bytes<0>*)<sym> = t318;

    // 0x140cfe5a8: cmp r10d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x140cfe5ae: add eax, esi
    *(bytes<0>*)<sym> = t320;

    // 0x140cfe5b3: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t321;

    // 0x140cfe5bc: and r10d, esi
    *(bytes<0>*)<sym> = t322;

    // 0x140cfe5bf: or r10d, ecx
    *(bytes<0>*)<sym> = t323;

    // 0x140cfe5c4: cmp edx, edi
    *(bytes<0>*)<sym> = t324;

    // 0x140cfe5d4: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = v4387;
    *(uint8_t*)0x7fff001fecbe = v4388;
    *(uint8_t*)0x7fff001fecbd = v4389;
    *(uint8_t*)0x7fff001fecbc = v4390;
    *(uint8_t*)0x7fff001fecbb = v4391;
    *(uint8_t*)0x7fff001fecba = v4392;
    *(uint8_t*)0x7fff001fecb9 = v4393;
    *(uint8_t*)0x7fff001fecb8 = v4394;
    *(uint8_t*)0x7fff001fecb7 = v4395;
    *(uint8_t*)0x7fff001fecb6 = v4396;
    *(uint8_t*)0x7fff001fecb5 = v4397;
    *(uint8_t*)0x7fff001fecb4 = v4398;
    *(uint8_t*)0x7fff001fecb3 = v5118;
    *(uint8_t*)0x7fff001fecb2 = v5119;
    *(uint8_t*)0x7fff001fecb1 = v5120;
    *(uint128_t*)0x7fff001fecb0 = v5904;

    // 0x140cfe5f1: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7469;

    // 0x140cfe5f5: add r15d, r8d
    *(bytes<0>*)<sym> = t325;

    // 0x140cfe5f8: neg r15d
    *(bytes<0>*)<sym> = t326;

    // 0x140cfe5fd: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t327;

    // 0x140cfe607: and ecx, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x140cfe60a: or ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x140cfe60c: add ecx, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x140cfe60f: add r14d, r11d
    *(bytes<0>*)<sym> = t318;

    // 0x140cfe612: add r14d, r10d
    *(bytes<0>*)<sym> = t331;

    // 0x140cfe615: sub r14d, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x140cfe697: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t333;

    // 0x140cfe706: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0xd4;
    *(uint8_t*)0x7fff001fee46 = 0xef;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0x69;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v7832;

    // 0x140cfe70e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7845;

    // 0x140cfe717: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
    *(uint64_t*)0x7fff001fee70 = v7858;

    // 0x140cfe720: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t341;
    *(uint8_t*)0x7fff001fee8e = t342;
    *(uint8_t*)0x7fff001fee8d = t343;
    *(uint8_t*)0x7fff001fee8c = t344;
    *(uint8_t*)0x7fff001fee8b = t345;
    *(uint8_t*)0x7fff001fee8a = t346;
    *(uint8_t*)0x7fff001fee89 = t347;
    *(uint64_t*)0x7fff001fee88 = v7871;

    // 0x140cfe725: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v7650;

    // 0x140cfe72d: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7732;

    // 0x140cfe755: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t355;
    *(uint8_t*)0x7fff001fefa6 = t356;
    *(uint8_t*)0x7fff001fefa5 = t357;
    *(uint8_t*)0x7fff001fefa4 = t358;
    *(uint8_t*)0x7fff001fefa3 = t359;
    *(uint8_t*)0x7fff001fefa2 = t360;
    *(uint8_t*)0x7fff001fefa1 = t361;
    *(uint64_t*)0x7fff001fefa0 = v7949;

    // 0x140cfe75d: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t362;
    *(uint8_t*)0x7fff001fefae = t363;
    *(uint8_t*)0x7fff001fefad = t364;
    *(uint8_t*)0x7fff001fefac = t365;
    *(uint8_t*)0x7fff001fefab = t366;
    *(uint8_t*)0x7fff001fefaa = t367;
    *(uint8_t*)0x7fff001fefa9 = t368;
    *(uint64_t*)0x7fff001fefa8 = v7957;

    // 0x140cfe819: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8178;

    // 0x140cfe85a: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8243;

    // 0x1403937c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403937cb;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t369;

    // 0x1403937d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1403937d7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t370;
    *(uint8_t*)0x7fff001feff6 = t371;
    *(uint8_t*)0x7fff001feff5 = t372;
    *(uint8_t*)0x7fff001feff4 = t373;
    *(uint8_t*)0x7fff001feff3 = t374;
    *(uint8_t*)0x7fff001feff2 = t375;
    *(uint8_t*)0x7fff001feff1 = t376;
    *(uint64_t*)0x7fff001feff0 = v8468;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t377;
    *(uint8_t*)0x7fff001fefee = t378;
    *(uint8_t*)0x7fff001fefed = t379;
    *(uint8_t*)0x7fff001fefec = t380;
    *(uint8_t*)0x7fff001fefeb = t381;
    *(uint8_t*)0x7fff001fefea = t382;
    *(uint8_t*)0x7fff001fefe9 = t383;
    *(uint64_t*)0x7fff001fefe8 = v8476;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t384;
    *(uint8_t*)0x7fff001fefe6 = t385;
    *(uint8_t*)0x7fff001fefe5 = t386;
    *(uint8_t*)0x7fff001fefe4 = t387;
    *(uint8_t*)0x7fff001fefe3 = t388;
    *(uint8_t*)0x7fff001fefe2 = t389;
    *(uint8_t*)0x7fff001fefe1 = t390;
    *(uint64_t*)0x7fff001fefe0 = v8508;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t391;
    *(uint8_t*)0x7fff001fefde = t392;
    *(uint8_t*)0x7fff001fefdd = t393;
    *(uint8_t*)0x7fff001fefdc = t394;
    *(uint8_t*)0x7fff001fefdb = t395;
    *(uint8_t*)0x7fff001fefda = t396;
    *(uint8_t*)0x7fff001fefd9 = t397;
    *(uint64_t*)0x7fff001fefd8 = v8506;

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
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;
```
