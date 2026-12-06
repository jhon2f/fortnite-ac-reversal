# Devirtualized pseudocode — chain driver_1403c4ef9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4ef9` |
| seed | `0xda45bcdab43776e8` |
| insns_emulated | `3500` |
| expected_insns | `1061` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb335dbb4fd797e14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 5983 |
| stmts after lifting | 2382 |
| constant-only writes before fold | 1423 |
| constant-only writes after fold  | 1423 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x999cd37a178e40c
   rdx = 0xb335dbb4fd796bb8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb335dbb4fd797e16
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3198)
    t2 = zext<?>(v3222)
    t3 = zext<?>(v3225)
    t4 = zext<?>(v3240)
    t5 = zext<?>(v3248)
    t6 = (v3274 >> 0x1a)
    t7 = zext<?>(v3283)
    t8 = zext<?>(v3286)
    t9 = zext<?>(v3301)
   t10 = (v3310 >> 0x19)
   t11 = concat(0x0, (((~(v3355) & ~(v3359)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3380)
   t13 = (v3399 << 0x1a)
   t14 = (v3249 | v3409)
   t15 = zext<?>(v3423)
   t16 = zext<?>(v3431)
   t17 = (v3450 >> 0x34)
   t18 = (v3136 >> 0x33)
   t19 = concat(0x0, (((~(v3520) & ~(v3524)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3528)
   t21 = concat(0x0, ((v3543 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3547)
   t23 = zext<?>(v3555)
   t24 = zext<?>(v3634)
   t25 = zext<?>(v3643)
   t26 = (v3652 << 0x34)
   t27 = (v3416 & v3667)
   t28 = (v3669 | v3660)
   t29 = zext<?>(v4026)
   t30 = zext<?>(v4055)
   t31 = zext<?>(v4063)
   t32 = zext<?>(v4082)
   t33 = concat(0x0, (((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4125)
   t35 = zext<?>(v4136)
   t36 = zext<?>(v4160)
   t37 = (v4152 << 0x1a)
   t38 = (v4064 | v4168)
   t39 = concat(0x0, (((~(v4218) & ~(v4222)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4226)
   t41 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4251)
   t43 = zext<?>(v4259)
   t44 = zext<?>(v4338)
   t45 = zext<?>(v4347)
   t46 = (v4175 & v4364)
   t47 = (v4356 << 0x34)
   t48 = (v4380 + v4373)
   t49 = (v4430 - v4396)
   t50 = (v4446 + v4438)
   t51 = (v4506 + v4456)
   t52 = (v6430 - v6423)
   t53 = (v6432 + v6440)
   t54 = (v6523 - v6519)
   t55 = (v6525 - v6423)
   t56 = (v6533 + v6440)
   t57 = (v6442 - v6551)
   t58 = (v6555 - v6519)
   t59 = (v6519 + v6423)
   t60 = (v6571 + v6551)
   t61 = (v6587 + v6579)
   t62 = (v6795 - v6799)
   t63 = (v6809 + v6801)
   t64 = (v6793 - v6799)
   t65 = (v6830 + v6823)
   t66 = (v6838 - v6846)
   t67 = (v6858 + v6850)
   t68 = (v6799 + v6874)
   t69 = -(v6874)
   t70 = (v6898 + v6882)
   t71 = (v7272 - v7276)
   t72 = (v7286 + v7278)
   t73 = (v7305 - v7276)
   t74 = (v7307 + v7298)
   t75 = (v7315 - v7325)
   t76 = (v7337 + v7329)
   t77 = (v7276 + v7351)
   t78 = -(v7351)
   t79 = (v7375 + v7359)
   t80 = (v7453 - v7457)
   t81 = (v7467 + v7459)
   t82 = (v7451 - v7457)
   t83 = (v7486 + v7479)
   t84 = (v7494 - v7504)
   t85 = (v7516 + v7508)
   t86 = -(v7412)
   t87 = (v7441 + v7582)
   t88 = (v7612 + v7598)
   t89 = -(v7598)
   t90 = (v7604 - v7598)
   t91 = (v7620 + v7646)
   t92 = (v7636 - v7646)
   t93 = (v7628 - v7646)
   t94 = (v7650 + v7676)
   t95 = (v7666 - v7676)
   t96 = (v7457 + v7754)
   t97 = -(v7754)
   t98 = (v7778 + v7762)
   t99 = (v7803 - v7412)
  t100 = (v7815 + v7412)
  t101 = (v7821 - v7815)
  t102 = (v7805 - v7815)
  t103 = (v7829 + v7847)
  t104 = (v7839 - v7847)
  t105 = (v8384 * v8382)
  t106 = (v8390 >> 0x20)
  t107 = (v8399 >> 0x3c)
  t108 = (v8392 >> (zext<64>(extract<7:0>(v8401)) & 0x3f))
  t109 = (v8408 ^ v8386)
  t110 = (v8415 * v8382)
  t111 = (v8422 ^ v8326)
  t112 = concat(extract<63:8>(v8320), 0x0)
  t113 = (v8437 * v8426)
  t114 = (v8443 ^ v8326)
  t115 = (v8445 ^ v8439)
  t116 = (v8459 * v8426)
  t117 = (v8465 - v8461)
  t118 = extract<63:56>(v2048)
  t119 = extract<55:48>(v2048)
  t120 = extract<47:40>(v2048)
  t121 = extract<39:32>(v2048)
  t122 = extract<31:24>(v2048)
  t123 = extract<23:16>(v2048)
  t124 = extract<15:8>(v2048)
  t125 = extract<63:56>(v2050)
  t126 = extract<55:48>(v2050)
  t127 = extract<47:40>(v2050)
  t128 = extract<39:32>(v2050)
  t129 = extract<31:24>(v2050)
  t130 = extract<23:16>(v2050)
  t131 = extract<15:8>(v2050)
  t132 = extract<63:56>(v2054)
  t133 = extract<55:48>(v2054)
  t134 = extract<47:40>(v2054)
  t135 = extract<39:32>(v2054)
  t136 = extract<31:24>(v2054)
  t137 = extract<23:16>(v2054)
  t138 = extract<15:8>(v2054)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2051)
  t154 = extract<55:48>(v2051)
  t155 = extract<47:40>(v2051)
  t156 = extract<39:32>(v2051)
  t157 = extract<31:24>(v2051)
  t158 = extract<23:16>(v2051)
  t159 = extract<15:8>(v2051)
  t160 = extract<63:56>(v2053)
  t161 = extract<55:48>(v2053)
  t162 = extract<47:40>(v2053)
  t163 = extract<39:32>(v2053)
  t164 = extract<31:24>(v2053)
  t165 = extract<23:16>(v2053)
  t166 = extract<15:8>(v2053)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2057)
  t175 = extract<55:48>(v2057)
  t176 = extract<47:40>(v2057)
  t177 = extract<39:32>(v2057)
  t178 = extract<31:24>(v2057)
  t179 = extract<23:16>(v2057)
  t180 = extract<15:8>(v2057)
  t181 = extract<63:56>(v2403)
  t182 = extract<55:48>(v2403)
  t183 = extract<47:40>(v2403)
  t184 = extract<39:32>(v2403)
  t185 = extract<31:24>(v2403)
  t186 = extract<23:16>(v2403)
  t187 = extract<15:8>(v2403)
  t188 = extract<63:56>(v2059)
  t189 = extract<55:48>(v2059)
  t190 = extract<47:40>(v2059)
  t191 = extract<39:32>(v2059)
  t192 = extract<31:24>(v2059)
  t193 = extract<23:16>(v2059)
  t194 = extract<15:8>(v2059)
  t195 = extract<63:56>(v2049)
  t196 = extract<55:48>(v2049)
  t197 = extract<47:40>(v2049)
  t198 = extract<39:32>(v2049)
  t199 = extract<31:24>(v2049)
  t200 = extract<23:16>(v2049)
  t201 = extract<15:8>(v2049)
  t202 = extract<63:56>(v2805)
  t203 = extract<55:48>(v2805)
  t204 = extract<47:40>(v2805)
  t205 = extract<39:32>(v2805)
  t206 = extract<31:24>(v2805)
  t207 = extract<23:16>(v2805)
  t208 = extract<15:8>(v2805)
  t209 = extract<63:56>(v2994)
  t210 = extract<55:48>(v2994)
  t211 = extract<47:40>(v2994)
  t212 = extract<39:32>(v2994)
  t213 = extract<31:24>(v2994)
  t214 = extract<23:16>(v2994)
  t215 = extract<15:8>(v2994)
  t216 = extract<63:56>(v3045)
  t217 = extract<55:48>(v3045)
  t218 = extract<47:40>(v3045)
  t219 = extract<39:32>(v3045)
  t220 = extract<31:24>(v3045)
  t221 = extract<23:16>(v3045)
  t222 = extract<15:8>(v3045)
  t223 = extract<63:56>(v3097)
  t224 = extract<55:48>(v3097)
  t225 = extract<47:40>(v3097)
  t226 = extract<39:32>(v3097)
  t227 = extract<31:24>(v3097)
  t228 = extract<23:16>(v3097)
  t229 = extract<15:8>(v3097)
  t230 = extract<63:56>(v3123)
  t231 = extract<55:48>(v3123)
  t232 = extract<47:40>(v3123)
  t233 = extract<39:32>(v3123)
  t234 = extract<31:24>(v3123)
  t235 = extract<23:16>(v3123)
  t236 = extract<15:8>(v3123)
  t237 = extract<63:56>(v3138)
  t238 = extract<55:48>(v3138)
  t239 = extract<47:40>(v3138)
  t240 = extract<39:32>(v3138)
  t241 = extract<31:24>(v3138)
  t242 = extract<23:16>(v3138)
  t243 = extract<15:8>(v3138)
  t244 = extract<63:56>(v3151)
  t245 = extract<55:48>(v3151)
  t246 = extract<47:40>(v3151)
  t247 = extract<39:32>(v3151)
  t248 = extract<31:24>(v3151)
  t249 = extract<23:16>(v3151)
  t250 = extract<15:8>(v3151)
  t251 = extract<63:56>(v3164)
  t252 = extract<55:48>(v3164)
  t253 = extract<47:40>(v3164)
  t254 = extract<39:32>(v3164)
  t255 = extract<31:24>(v3164)
  t256 = extract<23:16>(v3164)
  t257 = extract<15:8>(v3164)
  t258 = extract<31:0>(v3136)
  t259 = (v3222 & 0x3ffffff)
  t260 = extract<31:24>(v3225)
  t261 = extract<23:16>(v3225)
  t262 = extract<15:8>(v3225)
  t263 = (v3198 & 0x3ffffff)
  t264 = extract<31:0>(v3276)
  t265 = (v3283 & 0x3ffffff)
  t266 = extract<31:24>(v3286)
  t267 = extract<23:16>(v3286)
  t268 = extract<15:8>(v3286)
  t269 = extract<63:56>(v3312)
  t270 = extract<55:48>(v3312)
  t271 = extract<47:40>(v3312)
  t272 = extract<39:32>(v3312)
  t273 = extract<31:24>(v3312)
  t274 = extract<23:16>(v3312)
  t275 = extract<15:8>(v3312)
  t276 = -(v3240)
  t277 = (v3301 + extract<31:0>(v3361))
  t278 = (v3380 & 0x3ffffff)
  t279 = extract<63:56>(v3136)
  t280 = extract<55:48>(v3136)
  t281 = extract<47:40>(v3136)
  t282 = extract<39:32>(v3136)
  t283 = extract<31:24>(v3136)
  t284 = extract<23:16>(v3136)
  t285 = extract<15:8>(v3136)
  t286 = extract<63:56>(v3452)
  t287 = extract<55:48>(v3452)
  t288 = extract<47:40>(v3452)
  t289 = extract<39:32>(v3452)
  t290 = extract<31:24>(v3452)
  t291 = extract<23:16>(v3452)
  t292 = extract<15:8>(v3452)
  t293 = extract<63:56>(v3479)
  t294 = extract<55:48>(v3479)
  t295 = extract<47:40>(v3479)
  t296 = extract<39:32>(v3479)
  t297 = extract<31:24>(v3479)
  t298 = extract<23:16>(v3479)
  t299 = extract<15:8>(v3479)
  t300 = -(v3423)
  t301 = extract<31:0>((v3361 + v3276))
  t302 = (v3528 & 0x3ffffff)
  t303 = (extract<31:0>(v3545) & extract<31:0>(v3361))
  t304 = (v3547 | extract<31:0>(v3526))
  t305 = extract<31:0>(v3452)
  t306 = (v3634 + v3555)
  t307 = extract<63:56>(v3676)
  t308 = extract<55:48>(v3676)
  t309 = extract<47:40>(v3676)
  t310 = extract<39:32>(v3676)
  t311 = extract<31:24>(v3676)
  t312 = extract<23:16>(v3676)
  t313 = extract<15:8>(v3676)
  t314 = extract<31:0>(v4009)
  t315 = (v4026 & 0x3ffffff)
  t316 = (v3225 - v4055)
  t317 = (v4082 + extract<31:0>(v4106))
  t318 = (v4125 & 0x3ffffff)
  t319 = (0x3ffffff & v4125)
  t320 = (v3286 - v4136)
  t321 = extract<31:0>(v4106)
  t322 = (v4226 & 0x3ffffff)
  t323 = (extract<31:0>(v4249) & extract<31:0>(v4106))
  t324 = (v4251 | extract<31:0>(v4224))
  t325 = (v4338 + v4259)
  t326 = extract<63:56>(v4510)
  t327 = extract<55:48>(v4510)
  t328 = extract<47:40>(v4510)
  t329 = extract<39:32>(v4510)
  t330 = extract<31:24>(v4510)
  t331 = extract<23:16>(v4510)
  t332 = extract<15:8>(v4510)
  t333 = extract<63:56>(v6180)
  t334 = extract<55:48>(v6180)
  t335 = extract<47:40>(v6180)
  t336 = extract<39:32>(v6180)
  t337 = extract<31:24>(v6180)
  t338 = extract<23:16>(v6180)
  t339 = extract<15:8>(v6180)
  t340 = extract<63:56>(v6614)
  t341 = extract<55:48>(v6614)
  t342 = extract<47:40>(v6614)
  t343 = extract<39:32>(v6614)
  t344 = extract<31:24>(v6614)
  t345 = extract<23:16>(v6614)
  t346 = extract<15:8>(v6614)
  t347 = extract<63:56>(v6776)
  t348 = extract<55:48>(v6776)
  t349 = extract<47:40>(v6776)
  t350 = extract<39:32>(v6776)
  t351 = extract<31:24>(v6776)
  t352 = extract<23:16>(v6776)
  t353 = extract<15:8>(v6776)
  t354 = extract<63:56>(v6915)
  t355 = extract<55:48>(v6915)
  t356 = extract<47:40>(v6915)
  t357 = extract<39:32>(v6915)
  t358 = extract<31:24>(v6915)
  t359 = extract<23:16>(v6915)
  t360 = extract<15:8>(v6915)
  t361 = extract<63:56>(v7222)
  t362 = extract<55:48>(v7222)
  t363 = extract<47:40>(v7222)
  t364 = extract<39:32>(v7222)
  t365 = extract<31:24>(v7222)
  t366 = extract<23:16>(v7222)
  t367 = extract<15:8>(v7222)
  t368 = extract<63:56>(v7379)
  t369 = extract<55:48>(v7379)
  t370 = extract<47:40>(v7379)
  t371 = extract<39:32>(v7379)
  t372 = extract<31:24>(v7379)
  t373 = extract<23:16>(v7379)
  t374 = extract<15:8>(v7379)
  t375 = extract<63:56>(v7702)
  t376 = extract<55:48>(v7702)
  t377 = extract<47:40>(v7702)
  t378 = extract<39:32>(v7702)
  t379 = extract<31:24>(v7702)
  t380 = extract<23:16>(v7702)
  t381 = extract<15:8>(v7702)
  t382 = extract<63:56>(v7739)
  t383 = extract<55:48>(v7739)
  t384 = extract<47:40>(v7739)
  t385 = extract<39:32>(v7739)
  t386 = extract<31:24>(v7739)
  t387 = extract<23:16>(v7739)
  t388 = extract<15:8>(v7739)
  t389 = extract<63:56>(v7782)
  t390 = extract<55:48>(v7782)
  t391 = extract<47:40>(v7782)
  t392 = extract<39:32>(v7782)
  t393 = extract<31:24>(v7782)
  t394 = extract<23:16>(v7782)
  t395 = extract<15:8>(v7782)
  t396 = extract<63:56>(v7871)
  t397 = extract<55:48>(v7871)
  t398 = extract<47:40>(v7871)
  t399 = extract<39:32>(v7871)
  t400 = extract<31:24>(v7871)
  t401 = extract<23:16>(v7871)
  t402 = extract<15:8>(v7871)
  t403 = extract<63:56>(v8290)
  t404 = extract<55:48>(v8290)
  t405 = extract<47:40>(v8290)
  t406 = extract<39:32>(v8290)
  t407 = extract<31:24>(v8290)
  t408 = extract<23:16>(v8290)
  t409 = extract<15:8>(v8290)
  t410 = extract<63:56>(v8320)
  t411 = extract<55:48>(v8320)
  t412 = extract<47:40>(v8320)
  t413 = extract<39:32>(v8320)
  t414 = extract<31:24>(v8320)
  t415 = extract<23:16>(v8320)
  t416 = extract<15:8>(v8320)
  t417 = extract<7:0>(v8461)
  t418 = (0x2 * extract<7:0>(v8461))
  t419 = (0x3 * extract<7:0>(v8461))
  t420 = (0x4 * extract<7:0>(v8461))
  t421 = (0x5 * extract<7:0>(v8461))
  t422 = (0x6 * extract<7:0>(v8461))
  t423 = (0x7 * extract<7:0>(v8461))
  t424 = (0x8 * extract<7:0>(v8461))
  t425 = (0x9 * extract<7:0>(v8461))
  t426 = (0xa * extract<7:0>(v8461))
  t427 = (0xb * extract<7:0>(v8461))
  t428 = (0xc * extract<7:0>(v8461))
  t429 = (0xd * extract<7:0>(v8461))
  t430 = (0xe * extract<7:0>(v8461))
  t431 = (0xf * extract<7:0>(v8461))
  t432 = (0x10 * extract<7:0>(v8461))
  t433 = (0x11 * extract<7:0>(v8461))
  t434 = (0x12 * extract<7:0>(v8461))
  t435 = (0x13 * extract<7:0>(v8461))
  t436 = (0x14 * extract<7:0>(v8461))
  t437 = (0x15 * extract<7:0>(v8461))
  t438 = (0x16 * extract<7:0>(v8461))
  t439 = (0x17 * extract<7:0>(v8461))
  t440 = (0x18 * extract<7:0>(v8461))
  t441 = (0x19 * extract<7:0>(v8461))
  t442 = (0x1a * extract<7:0>(v8461))
  t443 = (0x1b * extract<7:0>(v8461))
  t444 = (0x1c * extract<7:0>(v8461))
  t445 = (0x1d * extract<7:0>(v8461))
  t446 = (0x1e * extract<7:0>(v8461))
  t447 = (0x1f * extract<7:0>(v8461))
  t448 = (0x20 * extract<7:0>(v8461))
  t449 = (0x21 * extract<7:0>(v8461))
  t450 = (0x22 * extract<7:0>(v8461))
  t451 = (0x23 * extract<7:0>(v8461))
  t452 = (0x24 * extract<7:0>(v8461))
  t453 = (0x25 * extract<7:0>(v8461))
  t454 = (0x26 * extract<7:0>(v8461))
  t455 = (0x27 * extract<7:0>(v8461))
  t456 = (0x28 * extract<7:0>(v8461))
  t457 = (0x29 * extract<7:0>(v8461))
  t458 = (0x2a * extract<7:0>(v8461))
  t459 = (0x2b * extract<7:0>(v8461))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14135c3aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140662386: mov rbp, rsp
    rbp = v2770;

    // 0x140662390: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14066239b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406623ad: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1406623b5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140662439: imul rdx, rax
    rdx = v2980;

    // 0x14066243d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14066245a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140662469: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140662496: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1406624a5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406624b4: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1406624c3: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1406624cb: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1406624da: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1406624e9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14066250d: lea r13d, [rdx + r10]
    r13 = t1;

    // 0x140662511: mov esi, r13d
    rsi = t1;

    // 0x140662514: sub r13d, eax
    r13 = t1;

    // 0x140662522: mov eax, r10d
    rax = t2;

    // 0x140662525: and eax, r12d
    rax = t3;

    // 0x14066252b: and esi, r12d
    rsi = t4;

    // 0x14066252e: and r13d, r12d
    r13 = t5;

    // 0x140662531: mov rax, rdx
    rax = v3179;

    // 0x14066253e: mov r14, r10
    r14 = v3136;

    // 0x140662541: shr r14, 0x1a
    r14 = t6;

    // 0x140662545: mov ecx, r14d
    rcx = t7;

    // 0x140662548: and ecx, r12d
    rcx = t8;

    // 0x14066254e: add eax, r14d
    rax = t9;

    // 0x140662551: mov rcx, r10
    rcx = v3136;

    // 0x140662554: shr rcx, 0x19
    rcx = t10;

    // 0x14066255c: mov r8, rdx
    r8 = v3179;

    // 0x14066256a: seta dil
    rdi = t11;

    // 0x140662578: add eax, edi
    rax = t12;

    // 0x14066257a: mov ebx, eax
    rbx = t12;

    // 0x14066257c: sub eax, r8d
    rax = t12;

    // 0x14066257f: sub eax, r9d
    rax = t12;

    // 0x140662582: mov r11d, eax
    r11 = t12;

    // 0x140662585: shl rax, 0x1a
    rax = t13;

    // 0x140662589: or r13, rax
    r13 = t14;

    // 0x14066258c: and ebx, r12d
    rbx = t15;

    // 0x14066258f: and r11d, r12d
    r11 = t16;

    // 0x140662599: mov rax, r10
    rax = v3136;

    // 0x14066259c: shr rax, 0x34
    rax = t17;

    // 0x1406625a4: mov rax, rdx
    rax = v3179;

    // 0x1406625ab: shr r10, 0x33
    r10 = t18;

    // 0x1406625bf: seta cl
    rcx = t19;

    // 0x1406625c2: lea esi, [rdi + r14]
    rsi = t20;

    // 0x1406625cf: sete r10b
    r10 = t21;

    // 0x1406625d3: and r10d, edi
    r10 = t22;

    // 0x1406625d6: or r10d, ecx
    r10 = t23;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    rax = t24;

    // 0x1406625fe: add eax, r10d
    rax = t25;

    // 0x140662601: sub eax, esi
    rax = t25;

    // 0x140662603: shl rax, 0x34
    rax = t26;

    // 0x140662611: and r13, rcx
    r13 = t27;

    // 0x140662614: or r13, rax
    r13 = t28;

    // 0x140662621: mov r8, qword ptr [rbp - 0x28]
    r8 = v2833;

    // 0x140662635: mov rsi, rax
    rsi = v3696;

    // 0x140662648: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2902;

    // 0x14066264c: imul rcx, rbx
    rcx = v3715;

    // 0x140662653: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2951;

    // 0x140662667: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x14066266b: imul rsi, r11
    rsi = v3749;

    // 0x140662682: mov r10, rdi
    r10 = v3780;

    // 0x14066268f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3015;

    // 0x1406626b7: mov r9, qword ptr [rbp - 0x90]
    r9 = v2831;

    // 0x1406626c4: imul rdi, r10
    rdi = v3826;

    // 0x1406626f6: imul r13, rbx
    r13 = v3887;

    // 0x1406626fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2951;

    // 0x140662711: imul rax, r11
    rax = v3919;

    // 0x14066273b: imul rdx, r10
    rdx = v3958;

    // 0x14066273f: mov r8, r10
    r8 = v3782;

    // 0x14066274e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3136;

    // 0x140662759: lea r9d, [rsi + rcx]
    r9 = t29;

    // 0x14066275d: mov edx, r9d
    rdx = t29;

    // 0x140662760: sub r9d, eax
    r9 = t29;

    // 0x140662763: mov rax, rsi
    rax = v3866;

    // 0x14066276d: and edx, r12d
    rdx = t30;

    // 0x140662770: and r9d, r12d
    r9 = t31;

    // 0x140662773: mov r11, rsi
    r11 = v3866;

    // 0x140662776: mov rdi, rsi
    rdi = v3866;

    // 0x14066277d: add r14d, r11d
    r14 = t32;

    // 0x140662785: seta sil
    rsi = t33;

    // 0x140662791: add r14d, esi
    r14 = t34;

    // 0x140662794: mov ebx, r14d
    rbx = t34;

    // 0x140662797: and ebx, r12d
    rbx = t35;

    // 0x14066279a: sub r14d, eax
    r14 = t34;

    // 0x14066279d: sub r14d, ecx
    r14 = t34;

    // 0x1406627a0: and r12d, r14d
    r12 = t36;

    // 0x1406627a3: shl r14, 0x1a
    r14 = t37;

    // 0x1406627a7: or r9, r14
    r9 = t38;

    // 0x1406627aa: mov r10, rdi
    r10 = v4073;

    // 0x1406627b4: mov rdx, r10
    rdx = v4182;

    // 0x1406627b7: mov r15, r10
    r15 = v4182;

    // 0x1406627c4: seta r14b
    r14 = t39;

    // 0x1406627c8: add r11d, esi
    r11 = t40;

    // 0x1406627d5: sete r10b
    r10 = t41;

    // 0x1406627d9: and r10d, esi
    r10 = t42;

    // 0x1406627dc: or r10d, r14d
    r10 = t43;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    rdx = t44;

    // 0x1406627ff: add edx, r10d
    rdx = t45;

    // 0x140662802: sub edx, ebx
    rdx = t45;

    // 0x14066280e: and r9, rax
    r9 = t46;

    // 0x140662811: shl rdx, 0x34
    rdx = t47;

    // 0x140662815: sub r9, r15
    r9 = v4366;

    // 0x140662818: add r9, rdx
    r9 = t48;

    // 0x14066281b: imul r9, qword ptr [rbp - 0x10]
    r9 = v4388;

    // 0x14066282a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066283c: sub rax, r15
    rax = v4411;

    // 0x14066283f: sub rax, r9
    rax = t49;

    // 0x14066284c: add rsi, rax
    rsi = t50;

    // 0x14066284f: add r9, r15
    r9 = v4396;

    // 0x14066285c: mov r15, qword ptr [rbp - 0x88]
    r15 = v3110;

    // 0x140662863: mov rdx, r15
    rdx = v4466;

    // 0x140662866: xor rdx, rax
    rdx = v4464;

    // 0x14066286d: mov rcx, rdx
    rcx = v4477;

    // 0x140662874: mov rdi, rdx
    rdi = v4477;

    // 0x14066287b: shr rdi, cl
    rdi = v4492;

    // 0x14066287e: imul rsi, r8
    rsi = v4448;

    // 0x140662882: add rsi, r9
    rsi = t51;

    // 0x14066289a: mov rdx, r15
    rdx = v4466;

    // 0x14066289d: xor rdx, rax
    rdx = v4540;

    // 0x1406628a4: mov rcx, rdx
    rcx = v4551;

    // 0x1406628ab: mov r10, rdx
    r10 = v4551;

    // 0x1406628bf: mov r8, r15
    r8 = v4466;

    // 0x1406628c2: xor r8, rsi
    r8 = v4580;

    // 0x1406628c9: mov rcx, r8
    rcx = v4591;

    // 0x1406628d0: mov r9, r8
    r9 = v4591;

    // 0x140662925: mov r8, r15
    r8 = v4466;

    // 0x140662928: xor r8, rax
    r8 = v4706;

    // 0x14066292f: mov rcx, r8
    rcx = v4717;

    // 0x140662936: mov r9, r8
    r9 = v4717;

    // 0x140662975: mov r8, r15
    r8 = v4466;

    // 0x140662978: xor r8, rsi
    r8 = v4809;

    // 0x14066297f: mov rcx, r8
    rcx = v4820;

    // 0x140662986: mov r9, r8
    r9 = v4820;

    // 0x1406629be: mov r11, rcx
    r11 = v4901;

    // 0x1406629de: mov rsi, rcx
    rsi = v4923;

    // 0x1406629e1: mov rbx, rcx
    rbx = v4923;

    // 0x1406629eb: mov rcx, rsi
    rcx = v4940;

    // 0x1406629f2: mov rdi, rsi
    rdi = v4940;

    // 0x140662a06: mov r9, rbx
    r9 = v4931;

    // 0x140662a10: mov rcx, r9
    rcx = v4980;

    // 0x140662a17: mov r10, r9
    r10 = v4980;

    // 0x140662a33: mov r9, qword ptr [rbp - 0x10]
    r9 = v2902;

    // 0x140662a3d: mov r12, r14
    r12 = v4402;

    // 0x140662a4a: sub rax, rdx
    rax = v5048;

    // 0x140662a54: imul rax, rcx
    rax = v5050;

    // 0x140662a76: mov r10, rbx
    r10 = v4931;

    // 0x140662a80: mov rcx, r10
    rcx = v5106;

    // 0x140662a87: mov r11, r10
    r11 = v5106;

    // 0x140662ab6: mov r11, rbx
    r11 = v4931;

    // 0x140662ac7: mov rcx, r11
    rcx = v5188;

    // 0x140662ace: mov r14, r11
    r14 = v5188;

    // 0x140662aff: mov r10, rsi
    r10 = v5269;

    // 0x140662b0c: mov r8, rbx
    r8 = v4931;

    // 0x140662b16: mov rcx, r8
    rcx = v5284;

    // 0x140662b1d: mov r11, r8
    r11 = v5284;

    // 0x140662b27: mov rcx, r10
    rcx = v5271;

    // 0x140662b3e: add rax, rdx
    rax = v5071;

    // 0x140662b55: add rdx, rax
    rdx = v5351;

    // 0x140662b58: mov r10, rdx
    r10 = v5381;

    // 0x140662b65: mov rsi, r15
    rsi = v4466;

    // 0x140662b68: xor rsi, rax
    rsi = v5391;

    // 0x140662b6f: mov rcx, rsi
    rcx = v5402;

    // 0x140662b76: mov rdx, rsi
    rdx = v5402;

    // 0x140662b8d: mov r8, r15
    r8 = v4466;

    // 0x140662b90: xor r8, rdi
    r8 = v5438;

    // 0x140662b97: mov rcx, r8
    rcx = v5449;

    // 0x140662b9e: mov rsi, r8
    rsi = v5449;

    // 0x140662bc0: mov rdi, r15
    rdi = v4466;

    // 0x140662bc3: mov r14, r15
    r14 = v4466;

    // 0x140662bc6: xor rdi, rax
    rdi = v5500;

    // 0x140662bcd: mov rcx, rdi
    rcx = v5513;

    // 0x140662bd4: mov r8, rdi
    r8 = v5513;

    // 0x140662c0e: mov r15, r12
    r15 = v5046;

    // 0x140662c11: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x140662c41: mov rdi, r14
    rdi = v5504;

    // 0x140662c44: xor rdi, rsi
    rdi = v5640;

    // 0x140662c4b: mov rcx, rdi
    rcx = v5651;

    // 0x140662c52: mov r8, rdi
    r8 = v5651;

    // 0x140662c7c: mov r8, rsi
    r8 = v5722;

    // 0x140662c89: mov rdi, r14
    rdi = v5504;

    // 0x140662c8c: xor rdi, rsi
    rdi = v5726;

    // 0x140662c93: mov rcx, rdi
    rcx = v5737;

    // 0x140662c9a: mov r11, rdi
    r11 = v5737;

    // 0x140662caa: mov r14, r8
    r14 = v5768;

    // 0x140662cc2: mov rax, r11
    rax = v5799;

    // 0x140662ccc: mov rdi, r9
    rdi = v5627;

    // 0x140662cd3: sub rax, r9
    rax = v5819;

    // 0x140662ce0: mov r12, qword ptr [rbp - 0x50]
    r12 = v4200;

    // 0x140662ce4: mov r8, r12
    r8 = v5861;

    // 0x140662ce7: xor r8, rdx
    r8 = v5859;

    // 0x140662cee: mov rcx, r8
    rcx = v5872;

    // 0x140662cf5: mov rsi, r8
    rsi = v5872;

    // 0x140662d1d: mov r8, r12
    r8 = v5861;

    // 0x140662d20: mov rbx, r12
    rbx = v5861;

    // 0x140662d23: xor r8, rdx
    r8 = v5922;

    // 0x140662d2a: mov rcx, r8
    rcx = v5935;

    // 0x140662d31: mov rax, r8
    rax = v5935;

    // 0x140662d49: mov r12, qword ptr [rbp - 0x98]
    r12 = v3782;

    // 0x140662d57: add r14, r10
    r14 = v5389;

    // 0x140662d6e: imul rdi, rcx
    rdi = v6002;

    // 0x140662d9a: mov r11, rbx
    r11 = v5926;

    // 0x140662d9d: xor r11, rsi
    r11 = v6064;

    // 0x140662da4: mov rcx, r11
    rcx = v6075;

    // 0x140662dab: mov r15, r11
    r15 = v6075;

    // 0x140662ddc: mov r11, rbx
    r11 = v5926;

    // 0x140662ddf: xor r11, rsi
    r11 = v6138;

    // 0x140662de6: mov rcx, r11
    rcx = v6149;

    // 0x140662ded: mov r15, r11
    r15 = v6149;

    // 0x140662e01: mov r8, qword ptr [rbp - 0x40]
    r8 = v4510;

    // 0x140662e39: mov r12, rbx
    r12 = v5926;

    // 0x140662e3c: xor r12, r11
    r12 = v6246;

    // 0x140662e43: mov rcx, r12
    rcx = v6257;

    // 0x140662e4a: mov rbx, r12
    rbx = v6257;

    // 0x140662e65: mov rax, rbx
    rax = v6297;

    // 0x140662e6c: sub rax, qword ptr [rbp - 0x70]
    rax = v6317;

    // 0x140662e70: sub rax, r9
    rax = v6325;

    // 0x140662ea4: mov rbx, rdx
    rbx = v6387;

    // 0x140662ea7: add rax, rcx
    rax = v6377;

    // 0x140662eaa: mov r8, rax
    r8 = v6400;

    // 0x140662ebf: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x140662ec3: sub r10, rax
    r10 = t52;

    // 0x140662ed0: add r10, rcx
    r10 = t53;

    // 0x140662ed3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5768;

    // 0x140662ed7: or r9, qword ptr [rbp - 0x58]
    r9 = v5614;

    // 0x140662edb: mov rdx, r9
    rdx = v6452;

    // 0x140662ee2: mov r13, qword ptr [rbp - 0x20]
    r13 = v5058;

    // 0x140662ef0: or rdx, qword ptr [rbp - 0x60]
    rdx = v6474;

    // 0x140662ef4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5315;

    // 0x140662efb: or rdx, r12
    rdx = v6492;

    // 0x140662f02: imul rdx, r10
    rdx = v6442;

    // 0x140662f06: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3151;

    // 0x140662f0d: sub rdi, rdx
    rdi = t54;

    // 0x140662f10: sub rdi, rax
    rdi = t55;

    // 0x140662f13: add rdi, rcx
    rdi = t56;

    // 0x140662f16: mov r11, qword ptr [rbp - 0x38]
    r11 = v6010;

    // 0x140662f1a: imul rdi, r11
    rdi = v6541;

    // 0x140662f1e: sub r10, rdi
    r10 = t57;

    // 0x140662f21: sub r10, rdx
    r10 = t58;

    // 0x140662f24: add rdx, rax
    rdx = t59;

    // 0x140662f27: add rdx, rdi
    rdx = t60;

    // 0x140662f34: add rax, rdx
    rax = t61;

    // 0x140662f37: mov rdi, rbx
    rdi = v6398;

    // 0x140662f42: add rax, r10
    rax = v6589;

    // 0x140662f45: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x140662f53: mov r8, r15
    r8 = v6622;

    // 0x140662f79: or r9, r11
    r9 = v6452;

    // 0x140662f7c: or r9, rdi
    r9 = v6683;

    // 0x140662f90: or rdx, r9
    rdx = v6690;

    // 0x140662f97: imul rax, rdx
    rax = v6650;

    // 0x140662fb0: imul rax, rdx
    rax = v6760;

    // 0x140662fc1: imul rcx, qword ptr [rbp - 0x120]
    rcx = v2994;

    // 0x140662fd7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2831;

    // 0x140662fe2: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3045;

    // 0x140662fe9: sub rax, rdi
    rax = t62;

    // 0x140662ff6: add rcx, rax
    rcx = t63;

    // 0x140663003: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066300a: sub rdx, rdi
    rdx = t64;

    // 0x14066300d: add rdx, rax
    rdx = t65;

    // 0x140663010: imul rcx, r13
    rcx = v6811;

    // 0x140663014: sub rdx, rcx
    rdx = t66;

    // 0x140663021: add rax, rdx
    rax = t67;

    // 0x140663028: mov r10, r12
    r10 = v6499;

    // 0x14066302b: add rax, rcx
    rax = v6846;

    // 0x14066302e: add rdi, rax
    rdi = t68;

    // 0x140663031: neg rax
    rax = t69;

    // 0x140663034: imul rax, r9
    rax = v6890;

    // 0x140663038: mov r13, r9
    r13 = v6690;

    // 0x140663042: add rax, rdi
    rax = t70;

    // 0x140663052: mov r12, qword ptr [rbp - 0x130]
    r12 = v3084;

    // 0x140663066: mov r15, qword ptr [rbp - 0x138]
    r15 = v3071;

    // 0x14066308b: mov rax, qword ptr [rbp - 0x98]
    rax = v3782;

    // 0x140663092: mov r12, qword ptr [rbp - 0x80]
    r12 = v2872;

    // 0x1406630a0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6051;

    // 0x1406630c9: or rax, rsi
    rax = v7060;

    // 0x1406630cc: or rax, rcx
    rax = v7069;

    // 0x1406630d3: mul rdx
    rax = v6956;

    // 0x1406630d6: add rdx, r15
    rdx = v7083;

    // 0x1406630dc: adc rdx, r9
    rdx = v6942;

    // 0x140663107: mov rax, qword ptr [rbp - 0xf8]
    rax = v4693;

    // 0x14066310e: or rax, r11
    rax = v7158;

    // 0x140663118: or rax, qword ptr [rbp - 0x100]
    rax = v7167;

    // 0x140663126: mov r12, r10
    r12 = v6872;

    // 0x140663129: or rax, r10
    rax = v7181;

    // 0x14066312c: or rax, qword ptr [rbp - 0x40]
    rax = v7190;

    // 0x140663130: mov rcx, rax
    rcx = v7197;

    // 0x14066313d: imul rax, rcx
    rax = v7206;

    // 0x14066314e: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3097;

    // 0x140663167: imul rax, qword ptr [rbp - 0x30]
    rax = v7237;

    // 0x140663192: mov r10, qword ptr [rbp - 0x90]
    r10 = v2831;

    // 0x14066319d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3123;

    // 0x1406631a4: sub rax, rsi
    rax = t71;

    // 0x1406631b1: add rcx, rax
    rcx = t72;

    // 0x1406631c1: mov rdx, r10
    rdx = v7270;

    // 0x1406631c4: sub rdx, rsi
    rdx = t73;

    // 0x1406631c7: add rdx, rax
    rdx = t74;

    // 0x1406631ca: mov r11, qword ptr [rbp - 0x20]
    r11 = v5058;

    // 0x1406631ce: imul rcx, r11
    rcx = v7288;

    // 0x1406631d2: sub rdx, rcx
    rdx = t75;

    // 0x1406631df: add rax, rdx
    rax = t76;

    // 0x1406631e6: add rax, rcx
    rax = v7325;

    // 0x1406631e9: add rsi, rax
    rsi = t77;

    // 0x1406631ec: neg rax
    rax = t78;

    // 0x1406631ef: imul rax, r13
    rax = v7367;

    // 0x1406631f3: add rax, rsi
    rax = t79;

    // 0x140663207: mov rax, qword ptr [rbp - 0x60]
    rax = v4901;

    // 0x14066321d: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3136;

    // 0x140663268: mov rcx, r10
    rcx = v7270;

    // 0x14066326f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3151;

    // 0x140663276: sub rax, rbx
    rax = t80;

    // 0x140663283: add r10, rax
    r10 = t81;

    // 0x140663293: sub rcx, rbx
    rcx = t82;

    // 0x140663296: add rcx, rax
    rcx = t83;

    // 0x140663299: mov r14, r11
    r14 = v7323;

    // 0x14066329c: imul r10, r11
    r10 = v7469;

    // 0x1406632a0: sub rcx, r10
    rcx = t84;

    // 0x1406632ad: add rax, rcx
    rax = t85;

    // 0x1406632be: lea r11, [r8 + r13]
    r11 = v7530;

    // 0x1406632c2: mov rcx, r14
    rcx = v7502;

    // 0x1406632c5: imul r11, r14
    r11 = v7532;

    // 0x1406632e1: or r12, rcx
    r12 = v7534;

    // 0x1406632e4: mov rcx, rdi
    rcx = v7426;

    // 0x1406632e7: sub rcx, r15
    rcx = t86;

    // 0x1406632ea: add rdx, rcx
    rdx = t87;

    // 0x1406632ed: imul rdx, r12
    rdx = v7590;

    // 0x1406632f8: add r12, rcx
    r12 = v7582;

    // 0x1406632fb: add rsi, r15
    rsi = v7412;

    // 0x1406632fe: add rsi, rdx
    rsi = t88;

    // 0x140663301: sub rdi, rdx
    rdi = t89;

    // 0x140663304: sub r12, rdx
    r12 = t90;

    // 0x140663307: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6452;

    // 0x14066330b: imul rcx, rdi
    rcx = v7628;

    // 0x14066330f: add rsi, rcx
    rsi = t91;

    // 0x140663312: sub r12, rcx
    r12 = t92;

    // 0x140663315: sub rdi, rcx
    rdi = t93;

    // 0x140663318: mov r11, qword ptr [rbp - 0x38]
    r11 = v6010;

    // 0x14066331c: imul r12, r11
    r12 = v7658;

    // 0x140663320: add rsi, r12
    rsi = t94;

    // 0x140663323: sub rdi, r12
    rdi = t95;

    // 0x140663326: mov r12, qword ptr [rbp - 0x40]
    r12 = v6398;

    // 0x14066332e: add rdi, rsi
    rdi = v7680;

    // 0x140663331: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x140663349: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7723;

    // 0x14066335b: imul rdx, qword ptr [rbp - 0x150]
    rdx = v3138;

    // 0x14066336a: add rax, r10
    rax = v7504;

    // 0x14066336d: add rbx, rax
    rbx = t96;

    // 0x140663370: neg rax
    rax = t97;

    // 0x140663373: imul rax, qword ptr [rbp - 0xd8]
    rax = v7770;

    // 0x14066337b: add rax, rbx
    rax = t98;

    // 0x140663385: mov rdi, rsi
    rdi = v7710;

    // 0x140663388: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3164;

    // 0x14066338f: sub rcx, r15
    rcx = t99;

    // 0x140663392: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6501;

    // 0x140663396: imul rsi, rcx
    rsi = v7805;

    // 0x14066339a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4200;

    // 0x14066339e: sub rdx, r15
    rdx = t86;

    // 0x1406633a1: lea rax, [rsi + r15]
    rax = t100;

    // 0x1406633a5: sub rdx, rsi
    rdx = t101;

    // 0x1406633a8: sub rcx, rsi
    rcx = t102;

    // 0x1406633ab: imul rdx, r11
    rdx = v7831;

    // 0x1406633af: add rax, rdx
    rax = t103;

    // 0x1406633b2: sub rcx, rdx
    rcx = t104;

    // 0x1406633b9: add rcx, rax
    rcx = v7851;

    // 0x1406633c3: mov r11, rdi
    r11 = v7801;

    // 0x1406633d0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4642;

    // 0x1406633da: imul rax, qword ptr [rbp - 0x20]
    rax = v7896;

    // 0x1406633ef: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5614;

    // 0x1406633f3: imul rcx, rbx
    rcx = v7918;

    // 0x1406633fb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5799;

    // 0x140663412: mov r15, qword ptr [rbp - 0x10]
    r15 = v5768;

    // 0x14066341d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x140663424: sub rdx, rsi
    rdx = v7960;

    // 0x14066343d: add rax, rsi
    rax = v8004;

    // 0x140663451: add rcx, rdi
    rcx = v8022;

    // 0x140663476: sub r8, r14
    r8 = v7551;

    // 0x140663480: sub r8, r13
    r8 = v8082;

    // 0x140663494: sub r8, rax
    r8 = v8102;

    // 0x1406634a4: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8134;

    // 0x1406634bd: add r9, qword ptr [rbp - 0xb8]
    r9 = v3058;

    // 0x1406634c8: add r9, r14
    r9 = v8176;

    // 0x1406634cb: add r9, r13
    r9 = v8184;

    // 0x1406634ce: add r9, rax
    r9 = v8192;

    // 0x1406634d4: add r9, rdx
    r9 = v8208;

    // 0x1406634e8: mov r12, r11
    r12 = v7890;

    // 0x1406634f2: pop rbp
    rbp = v2057;

    // 0x1403d801d: mov rsp, r12
    rsp = v8242;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6614;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6741;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6776;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6915;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7222;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7253;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7379;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7702;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7739;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7782;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7871;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025768: mov rax, rcx
    rax = v8270;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v8326;

    // 0x140025778: imul r9, r8
    r9 = t105;

    // 0x14002577c: mov r10, r9
    r10 = v8386;

    // 0x14002577f: shr r10, 0x20
    r10 = t106;

    // 0x140025783: mov rcx, r9
    rcx = v8386;

    // 0x140025786: shr rcx, 0x3c
    rcx = t107;

    // 0x14002578a: shr r10, cl
    r10 = t108;

    // 0x14002578d: xor r10, r9
    r10 = t109;

    // 0x140025790: imul r10, r8
    r10 = t110;

    // 0x140025794: xor r10, rdx
    r10 = t111;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t112;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t113;

    // 0x1400257bb: xor rcx, rdx
    rcx = t114;

    // 0x1400257be: xor rcx, rax
    rcx = t115;

    // 0x1400257cb: imul rax, r10
    rax = t116;

    // 0x1400257d6: sub rdx, rax
    rdx = t117;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t118;
    *(uint8_t*)0x7fff001fee4e = t119;
    *(uint8_t*)0x7fff001fee4d = t120;
    *(uint8_t*)0x7fff001fee4c = t121;
    *(uint8_t*)0x7fff001fee4b = t122;
    *(uint8_t*)0x7fff001fee4a = t123;
    *(uint8_t*)0x7fff001fee49 = t124;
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
    *(uint8_t*)0x7fff001fee77 = t125;
    *(uint8_t*)0x7fff001fee76 = t126;
    *(uint8_t*)0x7fff001fee75 = t127;
    *(uint8_t*)0x7fff001fee74 = t128;
    *(uint8_t*)0x7fff001fee73 = t129;
    *(uint8_t*)0x7fff001fee72 = t130;
    *(uint8_t*)0x7fff001fee71 = t131;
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
    *(uint8_t*)0x7fff001fee97 = t132;
    *(uint8_t*)0x7fff001fee96 = t133;
    *(uint8_t*)0x7fff001fee95 = t134;
    *(uint8_t*)0x7fff001fee94 = t135;
    *(uint8_t*)0x7fff001fee93 = t136;
    *(uint8_t*)0x7fff001fee92 = t137;
    *(uint8_t*)0x7fff001fee91 = t138;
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
    *(uint8_t*)0x7fff001feecf = t139;
    *(uint8_t*)0x7fff001feece = t140;
    *(uint8_t*)0x7fff001feecd = t141;
    *(uint8_t*)0x7fff001feecc = t142;
    *(uint8_t*)0x7fff001feecb = t143;
    *(uint8_t*)0x7fff001feeca = t144;
    *(uint8_t*)0x7fff001feec9 = t145;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t153;
    *(uint8_t*)0x7fff001fef2e = t154;
    *(uint8_t*)0x7fff001fef2d = t155;
    *(uint8_t*)0x7fff001fef2c = t156;
    *(uint8_t*)0x7fff001fef2b = t157;
    *(uint8_t*)0x7fff001fef2a = t158;
    *(uint8_t*)0x7fff001fef29 = t159;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t160;
    *(uint8_t*)0x7fff001fef3e = t161;
    *(uint8_t*)0x7fff001fef3d = t162;
    *(uint8_t*)0x7fff001fef3c = t163;
    *(uint8_t*)0x7fff001fef3b = t164;
    *(uint8_t*)0x7fff001fef3a = t165;
    *(uint8_t*)0x7fff001fef39 = t166;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t167;
    *(uint8_t*)0x7fff001fef46 = t168;
    *(uint8_t*)0x7fff001fef45 = t169;
    *(uint8_t*)0x7fff001fef44 = t170;
    *(uint8_t*)0x7fff001fef43 = t171;
    *(uint8_t*)0x7fff001fef42 = t172;
    *(uint8_t*)0x7fff001fef41 = t173;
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
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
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
    *(uint8_t*)0x7fff001fef97 = t181;
    *(uint8_t*)0x7fff001fef96 = t182;
    *(uint8_t*)0x7fff001fef95 = t183;
    *(uint8_t*)0x7fff001fef94 = t184;
    *(uint8_t*)0x7fff001fef93 = t185;
    *(uint8_t*)0x7fff001fef92 = t186;
    *(uint8_t*)0x7fff001fef91 = t187;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t188;
    *(uint8_t*)0x7fff001fef9e = t189;
    *(uint8_t*)0x7fff001fef9d = t190;
    *(uint8_t*)0x7fff001fef9c = t191;
    *(uint8_t*)0x7fff001fef9b = t192;
    *(uint8_t*)0x7fff001fef9a = t193;
    *(uint8_t*)0x7fff001fef99 = t194;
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
    *(uint8_t*)0x7fff001fefb7 = t195;
    *(uint8_t*)0x7fff001fefb6 = t196;
    *(uint8_t*)0x7fff001fefb5 = t197;
    *(uint8_t*)0x7fff001fefb4 = t198;
    *(uint8_t*)0x7fff001fefb3 = t199;
    *(uint8_t*)0x7fff001fefb2 = t200;
    *(uint8_t*)0x7fff001fefb1 = t201;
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

    // 0x1403c4f10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14135c3bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14135c3cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140662385: push rbp
    *(uint8_t*)0x7fff001fee37 = t174;
    *(uint8_t*)0x7fff001fee36 = t175;
    *(uint8_t*)0x7fff001fee35 = t176;
    *(uint8_t*)0x7fff001fee34 = t177;
    *(uint8_t*)0x7fff001fee33 = t178;
    *(uint8_t*)0x7fff001fee32 = t179;
    *(uint8_t*)0x7fff001fee31 = t180;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140662394: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x94;
    *(uint8_t*)0x7fff001fed75 = 0x9f;
    *(uint8_t*)0x7fff001fed74 = 0xf3;
    *(uint8_t*)0x7fff001fed73 = 0x3e;
    *(uint8_t*)0x7fff001fed72 = 0x67;
    *(uint8_t*)0x7fff001fed71 = 0xa6;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1406623a0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t202;
    *(uint8_t*)0x7fff001fedbe = t203;
    *(uint8_t*)0x7fff001fedbd = t204;
    *(uint8_t*)0x7fff001fedbc = t205;
    *(uint8_t*)0x7fff001fedbb = t206;
    *(uint8_t*)0x7fff001fedba = t207;
    *(uint8_t*)0x7fff001fedb9 = t208;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1406623a9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1406623bd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1406623da: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6de1ecd76593ffa8;

    // 0x1406623e0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2872;

    // 0x1406623f1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xac0b22be9d540ea4;

    // 0x1406623f8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x140662406: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xac0b22be9d540ea3;

    // 0x14066240c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140662418: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x140662422: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xfc;
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x140662442: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t209;
    *(uint8_t*)0x7fff001fed16 = t210;
    *(uint8_t*)0x7fff001fed15 = t211;
    *(uint8_t*)0x7fff001fed14 = t212;
    *(uint8_t*)0x7fff001fed13 = t213;
    *(uint8_t*)0x7fff001fed12 = t214;
    *(uint8_t*)0x7fff001fed11 = t215;
    *(uint64_t*)0x7fff001fed10 = v2994;

    // 0x14066244f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3015;

    // 0x140662453: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140662462: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t216;
    *(uint8_t*)0x7fff001fed0e = t217;
    *(uint8_t*)0x7fff001fed0d = t218;
    *(uint8_t*)0x7fff001fed0c = t219;
    *(uint8_t*)0x7fff001fed0b = t220;
    *(uint8_t*)0x7fff001fed0a = t221;
    *(uint8_t*)0x7fff001fed09 = t222;
    *(uint64_t*)0x7fff001fed08 = v3045;

    // 0x140662471: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3058;

    // 0x140662480: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3071;

    // 0x14066248f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3084;

    // 0x14066249e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t223;
    *(uint8_t*)0x7fff001fecf6 = t224;
    *(uint8_t*)0x7fff001fecf5 = t225;
    *(uint8_t*)0x7fff001fecf4 = t226;
    *(uint8_t*)0x7fff001fecf3 = t227;
    *(uint8_t*)0x7fff001fecf2 = t228;
    *(uint8_t*)0x7fff001fecf1 = t229;
    *(uint64_t*)0x7fff001fecf0 = v3097;

    // 0x1406624ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3110;

    // 0x1406624bc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t230;
    *(uint8_t*)0x7fff001fecee = t231;
    *(uint8_t*)0x7fff001feced = t232;
    *(uint8_t*)0x7fff001fecec = t233;
    *(uint8_t*)0x7fff001feceb = t234;
    *(uint8_t*)0x7fff001fecea = t235;
    *(uint8_t*)0x7fff001fece9 = t236;
    *(uint64_t*)0x7fff001fece8 = v3123;

    // 0x1406624d3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t237;
    *(uint8_t*)0x7fff001fece6 = t238;
    *(uint8_t*)0x7fff001fece5 = t239;
    *(uint8_t*)0x7fff001fece4 = t240;
    *(uint8_t*)0x7fff001fece3 = t241;
    *(uint8_t*)0x7fff001fece2 = t242;
    *(uint8_t*)0x7fff001fece1 = t243;
    *(uint64_t*)0x7fff001fece0 = v3138;

    // 0x1406624e2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t244;
    *(uint8_t*)0x7fff001fed96 = t245;
    *(uint8_t*)0x7fff001fed95 = t246;
    *(uint8_t*)0x7fff001fed94 = t247;
    *(uint8_t*)0x7fff001fed93 = t248;
    *(uint8_t*)0x7fff001fed92 = t249;
    *(uint8_t*)0x7fff001fed91 = t250;
    *(uint64_t*)0x7fff001fed90 = v3151;

    // 0x1406624f1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t251;
    *(uint8_t*)0x7fff001fecde = t252;
    *(uint8_t*)0x7fff001fecdd = t253;
    *(uint8_t*)0x7fff001fecdc = t254;
    *(uint8_t*)0x7fff001fecdb = t255;
    *(uint8_t*)0x7fff001fecda = t256;
    *(uint8_t*)0x7fff001fecd9 = t257;
    *(uint64_t*)0x7fff001fecd8 = v3164;

    // 0x14066250d: lea r13d, [rdx + r10]
    *(bytes<0>*)<sym> = t258;

    // 0x140662522: mov eax, r10d
    *(bytes<0>*)<sym> = t258;

    // 0x140662525: and eax, r12d
    *(bytes<0>*)<sym> = t259;

    // 0x140662528: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t260;
    *(uint8_t*)0x7fff001fedd2 = t261;
    *(uint8_t*)0x7fff001fedd1 = t262;
    *(uint32_t*)0x7fff001fedd0 = v3225;

    // 0x14066252b: and esi, r12d
    *(bytes<0>*)<sym> = t263;

    // 0x14066252e: and r13d, r12d
    *(bytes<0>*)<sym> = t263;

    // 0x140662545: mov ecx, r14d
    *(bytes<0>*)<sym> = t264;

    // 0x140662548: and ecx, r12d
    *(bytes<0>*)<sym> = t265;

    // 0x14066254b: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t266;
    *(uint8_t*)0x7fff001fedfa = t267;
    *(uint8_t*)0x7fff001fedf9 = t268;
    *(uint32_t*)0x7fff001fedf8 = v3286;

    // 0x14066254e: add eax, r14d
    *(bytes<0>*)<sym> = t264;

    // 0x140662558: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t269;
    *(uint8_t*)0x7fff001fedde = t270;
    *(uint8_t*)0x7fff001feddd = t271;
    *(uint8_t*)0x7fff001feddc = t272;
    *(uint8_t*)0x7fff001feddb = t273;
    *(uint8_t*)0x7fff001fedda = t274;
    *(uint8_t*)0x7fff001fedd9 = t275;
    *(uint64_t*)0x7fff001fedd8 = v3312;

    // 0x140662568: cmp ebx, esi
    *(bytes<0>*)<sym> = t276;

    // 0x140662571: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140662578: add eax, edi
    *(bytes<0>*)<sym> = t277;

    // 0x14066258c: and ebx, r12d
    *(bytes<0>*)<sym> = t278;

    // 0x14066258f: and r11d, r12d
    *(bytes<0>*)<sym> = t278;

    // 0x140662592: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t279;
    *(uint8_t*)0x7fff001fed86 = t280;
    *(uint8_t*)0x7fff001fed85 = t281;
    *(uint8_t*)0x7fff001fed84 = t282;
    *(uint8_t*)0x7fff001fed83 = t283;
    *(uint8_t*)0x7fff001fed82 = t284;
    *(uint8_t*)0x7fff001fed81 = t285;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x1406625a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v3452;

    // 0x1406625af: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t293;
    *(uint8_t*)0x7fff001fedee = t294;
    *(uint8_t*)0x7fff001feded = t295;
    *(uint8_t*)0x7fff001fedec = t296;
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint64_t*)0x7fff001fede8 = v3479;

    // 0x1406625bc: cmp r15d, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x1406625c2: lea esi, [rdi + r14]
    *(bytes<0>*)<sym> = t301;

    // 0x1406625c9: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t302;

    // 0x1406625d3: and r10d, edi
    *(bytes<0>*)<sym> = t303;

    // 0x1406625d6: or r10d, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x1406625db: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625e9: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t305;

    // 0x1406625fe: add eax, r10d
    *(bytes<0>*)<sym> = t306;

    // 0x14066267b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe4338eea15735b4;

    // 0x140662693: mov qword ptr [rdx + rdi], r13
    *(uint8_t*)0x7fff001fecd7 = t307;
    *(uint8_t*)0x7fff001fecd6 = t308;
    *(uint8_t*)0x7fff001fecd5 = t309;
    *(uint8_t*)0x7fff001fecd4 = t310;
    *(uint8_t*)0x7fff001fecd3 = t311;
    *(uint8_t*)0x7fff001fecd2 = t312;
    *(uint8_t*)0x7fff001fecd1 = t313;
    *(uint64_t*)0x7fff001fecd0 = v3676;

    // 0x140662742: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3782;

    // 0x140662759: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t314;

    // 0x14066276d: and edx, r12d
    *(bytes<0>*)<sym> = t315;

    // 0x140662770: and r9d, r12d
    *(bytes<0>*)<sym> = t315;

    // 0x14066277d: add r14d, r11d
    *(bytes<0>*)<sym> = t264;

    // 0x140662782: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = t316;

    // 0x14066278b: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140662791: add r14d, esi
    *(bytes<0>*)<sym> = t317;

    // 0x140662797: and ebx, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x1406627a0: and r12d, r14d
    *(bytes<0>*)<sym> = t319;

    // 0x1406627c1: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t320;

    // 0x1406627c8: add r11d, esi
    *(bytes<0>*)<sym> = t321;

    // 0x1406627ce: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t322;

    // 0x1406627d9: and r10d, esi
    *(bytes<0>*)<sym> = t323;

    // 0x1406627dc: or r10d, r14d
    *(bytes<0>*)<sym> = t324;

    // 0x1406627e1: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406627ee: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t305;

    // 0x1406627ff: add edx, r10d
    *(bytes<0>*)<sym> = t325;

    // 0x140662838: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4200;

    // 0x140662885: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v4510;

    // 0x1406628eb: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0xb;
    *(uint8_t*)0x7fff001fed1d = 0x9b;
    *(uint8_t*)0x7fff001fed1c = 0x5c;
    *(uint8_t*)0x7fff001fed1b = 0x85;
    *(uint8_t*)0x7fff001fed1a = 0x95;
    *(uint8_t*)0x7fff001fed19 = 0x7a;
    *(uint64_t*)0x7fff001fed18 = v4642;

    // 0x140662914: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4693;

    // 0x14066295c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4780;

    // 0x1406629a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcb10726e78ac95e9;

    // 0x1406629ad: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4884;

    // 0x1406629c1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4901;

    // 0x140662a50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5058;

    // 0x140662a68: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140662aa8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140662ab9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x52;
    *(uint8_t*)0x7fff001fed4e = 0xc4;
    *(uint8_t*)0x7fff001fed4d = 0x82;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0x8d;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v4931;

    // 0x140662b2d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5315;

    // 0x140662c29: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5614;

    // 0x140662c75: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf65be263f5ae76fc;

    // 0x140662cad: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5768;

    // 0x140662cbb: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x99;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0xa1;
    *(uint8_t*)0x7fff001fed2c = 0xae;
    *(uint8_t*)0x7fff001fed2b = 0xad;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v5799;

    // 0x140662cc8: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5389;

    // 0x140662ccf: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5627;

    // 0x140662d6a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6010;

    // 0x140662d82: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfc0796ff1a0b21b4;

    // 0x140662d89: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6051;

    // 0x140662dc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x55f5586b80d827a6;

    // 0x140662dcf: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140662e05: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = t333;
    *(uint8_t*)0x7fff001ff00e = t334;
    *(uint8_t*)0x7fff001ff00d = t335;
    *(uint8_t*)0x7fff001ff00c = t336;
    *(uint8_t*)0x7fff001ff00b = t337;
    *(uint8_t*)0x7fff001ff00a = t338;
    *(uint8_t*)0x7fff001ff009 = t339;
    *(uint64_t*)0x7fff001ff008 = v6180;

    // 0x140662e28: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x28ce41e5f2364170;

    // 0x140662e5e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0xe8;
    *(uint8_t*)0x7fff001fed45 = 0xf8;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x41;
    *(uint8_t*)0x7fff001fed42 = 0x46;
    *(uint8_t*)0x7fff001fed41 = 0x8c;
    *(uint64_t*)0x7fff001fed40 = v6297;

    // 0x140662ead: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xf6;
    *(uint8_t*)0x7fff001fedc6 = 0x2a;
    *(uint8_t*)0x7fff001fedc5 = 0xe3;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint8_t*)0x7fff001fedc3 = 0x68;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v6400;

    // 0x140662ede: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6452;

    // 0x140662ee9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6474;

    // 0x140662efe: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6501;

    // 0x140662f3a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6398;

    // 0x140662f4c: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = 0xf6;
    *(uint8_t*)0x7fff001fee46 = 0x2a;
    *(uint8_t*)0x7fff001fee45 = 0xe3;
    *(uint8_t*)0x7fff001fee44 = 0xa7;
    *(uint8_t*)0x7fff001fee43 = 0x68;
    *(uint8_t*)0x7fff001fee42 = 0xd4;
    *(uint8_t*)0x7fff001fee41 = 0x69;
    *(uint64_t*)0x7fff001fee40 = v6408;

    // 0x140662f4f: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v6614;

    // 0x140662f93: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6719;

    // 0x140662fa2: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6741;

    // 0x140662fc9: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v6776;

    // 0x14066303b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6690;

    // 0x140663080: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
    *(uint64_t*)0x7fff001feec8 = v6915;

    // 0x1406630f9: mov qword ptr [r8 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7128;

    // 0x140663100: mov qword ptr [r8 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7118;

    // 0x140663156: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v7222;

    // 0x140663181: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7253;

    // 0x1406631f6: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v7379;

    // 0x1406632c9: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xfa;
    *(uint8_t*)0x7fff001fee0e = 0x65;
    *(uint8_t*)0x7fff001fee0d = 0x74;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0xa0;
    *(uint8_t*)0x7fff001fee0a = 0x31;
    *(uint8_t*)0x7fff001fee09 = 0xc1;
    *(uint64_t*)0x7fff001fee08 = v7536;

    // 0x140663338: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v7702;

    // 0x140663363: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v7739;

    // 0x14066337e: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v7782;

    // 0x1406633bc: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v7871;

    // 0x140663454: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2e;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0x46;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0x81;
    *(uint64_t*)0x7fff001fefd8 = v8034;

    // 0x14066346f: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x48;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0x64;
    *(uint8_t*)0x7fff001fefe4 = 0xea;
    *(uint8_t*)0x7fff001fefe3 = 0x8;
    *(uint8_t*)0x7fff001fefe2 = 0x7;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v8063;

    // 0x1403d8020: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8025;

    // 0x1403d802d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1403d8031;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t403;
    *(uint8_t*)0x7fff001feff6 = t404;
    *(uint8_t*)0x7fff001feff5 = t405;
    *(uint8_t*)0x7fff001feff4 = t406;
    *(uint8_t*)0x7fff001feff3 = t407;
    *(uint8_t*)0x7fff001feff2 = t408;
    *(uint8_t*)0x7fff001feff1 = t409;
    *(uint64_t*)0x7fff001feff0 = v8290;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t410;
    *(uint8_t*)0x7fff001fefee = t411;
    *(uint8_t*)0x7fff001fefed = t412;
    *(uint8_t*)0x7fff001fefec = t413;
    *(uint8_t*)0x7fff001fefeb = t414;
    *(uint8_t*)0x7fff001fefea = t415;
    *(uint8_t*)0x7fff001fefe9 = t416;
    *(uint64_t*)0x7fff001fefe8 = v8320;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0xb335dbb4fd796bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xb335dbb4fd796bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xb335dbb4fd796bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xb335dbb4fd796bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xb335dbb4fd796bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xb335dbb4fd796bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xb335dbb4fd796bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xb335dbb4fd796bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xb335dbb4fd796bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xb335dbb4fd796bca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xb335dbb4fd796bcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xb335dbb4fd796bce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xb335dbb4fd796bd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xb335dbb4fd796bd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xb335dbb4fd796bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xb335dbb4fd796bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xb335dbb4fd796bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xb335dbb4fd796bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xb335dbb4fd796bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xb335dbb4fd796bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xb335dbb4fd796be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xb335dbb4fd796be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xb335dbb4fd796be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xb335dbb4fd796be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xb335dbb4fd796be8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xb335dbb4fd796bea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xb335dbb4fd796bec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xb335dbb4fd796bee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xb335dbb4fd796bf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xb335dbb4fd796bf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xb335dbb4fd796bf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb335dbb4fd796bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb335dbb4fd796bf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb335dbb4fd796bfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb335dbb4fd796bfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb335dbb4fd796bfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb335dbb4fd796c00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb335dbb4fd796c02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb335dbb4fd796c04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb335dbb4fd796c06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb335dbb4fd796c08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb335dbb4fd796c0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb335dbb4fd796c0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;
```
