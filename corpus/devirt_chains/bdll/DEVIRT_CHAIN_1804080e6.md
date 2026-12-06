# Devirtualized pseudocode — chain bdll_1804080e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804080e6` |
| seed | `0x51a4a4788003579d` |
| insns_emulated | `4000` |
| expected_insns | `1405` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 6634 |
| stmts after lifting | 7940 |
| constant-only writes before fold | 6788 |
| constant-only writes after fold  | 6788 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 5990 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1802f4fe0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13cc
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2792)
    t2 = (v2913 * v2794)
    t3 = (v2930 + v2926)
    t4 = (v2995 * v2794)
    t5 = (v3001 + v2997)
    t6 = (v3024 & v3022)
    t7 = (0x10 + v2792)
    t8 = (v3033 & v3022)
    t9 = (v3053 + v2940)
   t10 = (v3074 + v2982)
   t11 = (v3095 + v3003)
   t12 = (v3116 >> 0x22)
   t13 = zext<?>(v3133)
   t14 = (v3134 << 0x22)
   t15 = (v3195 | v3046)
   t16 = (v2835 - v3202)
   t17 = (v4012 - v3590)
   t18 = (v4027 + v4019)
   t19 = (v4060 - v4097)
   t20 = (v4191 + v4184)
   t21 = (v4199 - v4123)
   t22 = (v4207 - v4143)
   t23 = (v4223 + v4215)
   t24 = (v4300 - v4275)
   t25 = (v4316 + v4308)
   t26 = (v4334 + v4275)
   t27 = (v4712 & 0xffffffffffffff00)
   t28 = (v4721 | v4714)
   t29 = (v4758 | v4714)
   t30 = (v4767 * v4760)
   t31 = (v4805 + v4052)
   t32 = (v4893 + v4052)
   t33 = (v5018 - v5000)
   t34 = (v5020 + v5039)
   t35 = (v5039 - v5049)
   t36 = (v5064 - v5000)
   t37 = (v5104 * v4723)
   t38 = (v5110 + v5106)
   t39 = (v5106 - v5120)
   t40 = (v4803 + v5137)
   t41 = (v4889 + v5091)
   t42 = (v4891 + v4834)
   t43 = (v6929 ^ v6925)
   t44 = (v6931 * v6925)
   t45 = (v6942 >> 0x3c)
   t46 = (v6951 >> 0x20)
   t47 = (v6953 >> (zext<64>(extract<7:0>(v6944)) & 0x3f))
   t48 = (v6960 ^ v6938)
   t49 = (v6977 * v6925)
   t50 = (v6990 ^ v6988)
   t51 = (v6992 * v6988)
   t52 = (v7003 >> 0x3c)
   t53 = (v7012 >> 0x20)
   t54 = (v7014 >> (zext<64>(extract<7:0>(v7005)) & 0x3f))
   t55 = (v7021 ^ v6999)
   t56 = (v7028 * v6988)
   t57 = (v7035 ^ v6984)
   t58 = (v7046 ^ v7039)
   t59 = (v7057 ^ v7055)
   t60 = (v7059 * v7055)
   t61 = (v7070 >> 0x3c)
   t62 = (v7079 >> 0x20)
   t63 = (v7081 >> (zext<64>(extract<7:0>(v7072)) & 0x3f))
   t64 = (v7088 ^ v7066)
   t65 = (v7095 * v7055)
   t66 = (v7102 ^ v6984)
   t67 = (v7115 ^ v7113)
   t68 = (v7117 * v7113)
   t69 = (v7128 >> 0x3c)
   t70 = (v7137 >> 0x20)
   t71 = (v7139 >> (zext<64>(extract<7:0>(v7130)) & 0x3f))
   t72 = (v7153 ^ v7106)
   t73 = (v7155 | v7048)
   t74 = (v7146 ^ v7124)
   t75 = (v7169 * v7113)
   t76 = (v7176 ^ v6984)
   t77 = (v7187 ^ v7180)
   t78 = (v7189 | v7162)
   t79 = concat(0x0, ((v7282 == 1) ? 0x1 : 0x0))
   t80 = (v7288 ^ v7286)
   t81 = (v7290 * v7286)
   t82 = (v7301 >> 0x3c)
   t83 = (v7310 >> 0x20)
   t84 = (v7312 >> (zext<64>(extract<7:0>(v7303)) & 0x3f))
   t85 = (v7319 ^ v7297)
   t86 = (v7326 * v7286)
   t87 = (v7333 ^ v6984)
   t88 = (v7355 - v6487)
   t89 = (v7357 - v6591)
   t90 = (v7389 + v7381)
   t91 = (v7445 * v3590)
   t92 = (v7447 + v5083)
   t93 = (v7459 + v5020)
   t94 = (v7469 + v5000)
   t95 = (v7461 - v7481)
   t96 = (v7493 - v7481)
   t97 = (v7471 + v7481)
   t98 = (v7495 - v7559)
   t99 = (v7511 + v7559)
  t100 = (v7579 + v7571)
  t101 = (v7630 - v7632)
  t102 = (v7634 - v7623)
  t103 = (v7652 + v7650)
  t104 = concat(extract<63:8>(v7650), 0x0)
  t105 = (v7815 * v7817)
  t106 = (v7888 * v7882)
  t107 = (v7890 + v7819)
  t108 = (v7882 * v7813)
  t109 = (v7886 * v7817)
  t110 = (v7910 * v7817)
  t111 = (v7918 + v7902)
  t112 = (v7912 + v7902)
  t113 = (v7894 + v7944)
  t114 = (v7934 - v7944)
  t115 = concat(extract<63:8>(v7817), 0xee)
  t116 = (v8002 * v8004)
  t117 = (v8059 * v8004)
  t118 = (v8067 + v8061)
  t119 = (v8083 + v8075)
  t120 = (v8093 * v8030)
  t121 = (v8038 + v8115)
  t122 = (v8107 - v8115)
  t123 = -(v8236)
  t124 = (v8361 * v4723)
  t125 = (v8367 * v8369)
  t126 = (v8371 + v8375)
  t127 = (v8375 + v8369)
  t128 = (v8389 - v8385)
  t129 = (v8363 + v5120)
  t130 = (v8419 - v8385)
  t131 = (v8411 + v8385)
  t132 = (v8421 - v8409)
  t133 = (v8429 + v8409)
  t134 = (v8476 * v8478)
  t135 = (v8511 - v8507)
  t136 = (v8507 + v8480)
  t137 = (v8529 + v8521)
  t138 = (v8569 + v8478)
  t139 = (v8585 - v8573)
  t140 = (v8601 - v8573)
  t141 = (v8573 + v8579)
  t142 = (v8603 - v8621)
  t143 = (v8611 + v8621)
  t144 = (v8641 + v8633)
  t145 = (v8682 - v8692)
  t146 = (v8692 + v8676)
  t147 = (v8712 + v8704)
  t148 = zext<?>(v8853)
  t149 = (v8894 * v2794)
  t150 = (v8904 - v8900)
  t151 = (v8900 + v8896)
  t152 = (v8922 + v8914)
  t153 = (v9490 + v9470)
  t154 = (v9735 + v9500)
  t155 = extract<63:56>(v2059)
  t156 = extract<55:48>(v2059)
  t157 = extract<47:40>(v2059)
  t158 = extract<39:32>(v2059)
  t159 = extract<31:24>(v2059)
  t160 = extract<23:16>(v2059)
  t161 = extract<15:8>(v2059)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2247)
  t212 = extract<55:48>(v2247)
  t213 = extract<47:40>(v2247)
  t214 = extract<39:32>(v2247)
  t215 = extract<31:24>(v2247)
  t216 = extract<23:16>(v2247)
  t217 = extract<15:8>(v2247)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2845)
  t240 = extract<55:48>(v2845)
  t241 = extract<47:40>(v2845)
  t242 = extract<39:32>(v2845)
  t243 = extract<31:24>(v2845)
  t244 = extract<23:16>(v2845)
  t245 = extract<15:8>(v2845)
  t246 = extract<63:56>(v2794)
  t247 = extract<55:48>(v2794)
  t248 = extract<47:40>(v2794)
  t249 = extract<39:32>(v2794)
  t250 = extract<31:24>(v2794)
  t251 = extract<23:16>(v2794)
  t252 = extract<15:8>(v2794)
  t253 = extract<63:56>(v2932)
  t254 = extract<55:48>(v2932)
  t255 = extract<47:40>(v2932)
  t256 = extract<39:32>(v2932)
  t257 = extract<31:24>(v2932)
  t258 = extract<23:16>(v2932)
  t259 = extract<15:8>(v2932)
  t260 = extract<63:56>(v3003)
  t261 = extract<55:48>(v3003)
  t262 = extract<47:40>(v3003)
  t263 = extract<39:32>(v3003)
  t264 = extract<31:24>(v3003)
  t265 = extract<23:16>(v3003)
  t266 = extract<15:8>(v3003)
  t267 = extract<63:56>(v2792)
  t268 = extract<55:48>(v2792)
  t269 = extract<47:40>(v2792)
  t270 = extract<39:32>(v2792)
  t271 = extract<31:24>(v2792)
  t272 = extract<23:16>(v2792)
  t273 = extract<15:8>(v2792)
  t274 = extract<63:56>(v3055)
  t275 = extract<55:48>(v3055)
  t276 = extract<47:40>(v3055)
  t277 = extract<39:32>(v3055)
  t278 = extract<31:24>(v3055)
  t279 = extract<23:16>(v3055)
  t280 = extract<15:8>(v3055)
  t281 = extract<63:56>(v3076)
  t282 = extract<55:48>(v3076)
  t283 = extract<47:40>(v3076)
  t284 = extract<39:32>(v3076)
  t285 = extract<31:24>(v3076)
  t286 = extract<23:16>(v3076)
  t287 = extract<15:8>(v3076)
  t288 = extract<63:56>(v3097)
  t289 = extract<55:48>(v3097)
  t290 = extract<47:40>(v3097)
  t291 = extract<39:32>(v3097)
  t292 = extract<31:24>(v3097)
  t293 = extract<23:16>(v3097)
  t294 = extract<15:8>(v3097)
  t295 = (v3046 - v3026)
  t296 = (extract<31:0>(v3118) + zext<?>(v3127))
  t297 = extract<63:56>(v3592)
  t298 = extract<55:48>(v3592)
  t299 = extract<47:40>(v3592)
  t300 = extract<39:32>(v3592)
  t301 = extract<31:24>(v3592)
  t302 = extract<23:16>(v3592)
  t303 = extract<15:8>(v3592)
  t304 = extract<63:56>(v3618)
  t305 = extract<55:48>(v3618)
  t306 = extract<47:40>(v3618)
  t307 = extract<39:32>(v3618)
  t308 = extract<31:24>(v3618)
  t309 = extract<23:16>(v3618)
  t310 = extract<15:8>(v3618)
  t311 = extract<63:56>(v3631)
  t312 = extract<55:48>(v3631)
  t313 = extract<47:40>(v3631)
  t314 = extract<39:32>(v3631)
  t315 = extract<31:24>(v3631)
  t316 = extract<23:16>(v3631)
  t317 = extract<15:8>(v3631)
  t318 = extract<63:56>(v3644)
  t319 = extract<55:48>(v3644)
  t320 = extract<47:40>(v3644)
  t321 = extract<39:32>(v3644)
  t322 = extract<31:24>(v3644)
  t323 = extract<23:16>(v3644)
  t324 = extract<15:8>(v3644)
  t325 = extract<63:56>(v3657)
  t326 = extract<55:48>(v3657)
  t327 = extract<47:40>(v3657)
  t328 = extract<39:32>(v3657)
  t329 = extract<31:24>(v3657)
  t330 = extract<23:16>(v3657)
  t331 = extract<15:8>(v3657)
  t332 = extract<63:56>(v3670)
  t333 = extract<55:48>(v3670)
  t334 = extract<47:40>(v3670)
  t335 = extract<39:32>(v3670)
  t336 = extract<31:24>(v3670)
  t337 = extract<23:16>(v3670)
  t338 = extract<15:8>(v3670)
  t339 = extract<63:56>(v3590)
  t340 = extract<55:48>(v3590)
  t341 = extract<47:40>(v3590)
  t342 = extract<39:32>(v3590)
  t343 = extract<31:24>(v3590)
  t344 = extract<23:16>(v3590)
  t345 = extract<15:8>(v3590)
  t346 = extract<63:56>(v4052)
  t347 = extract<55:48>(v4052)
  t348 = extract<47:40>(v4052)
  t349 = extract<39:32>(v4052)
  t350 = extract<31:24>(v4052)
  t351 = extract<23:16>(v4052)
  t352 = extract<15:8>(v4052)
  t353 = extract<63:56>(v4723)
  t354 = extract<55:48>(v4723)
  t355 = extract<47:40>(v4723)
  t356 = extract<39:32>(v4723)
  t357 = extract<31:24>(v4723)
  t358 = extract<23:16>(v4723)
  t359 = extract<15:8>(v4723)
  t360 = extract<63:56>(v4807)
  t361 = extract<55:48>(v4807)
  t362 = extract<47:40>(v4807)
  t363 = extract<39:32>(v4807)
  t364 = extract<31:24>(v4807)
  t365 = extract<23:16>(v4807)
  t366 = extract<15:8>(v4807)
  t367 = extract<63:56>(v4895)
  t368 = extract<55:48>(v4895)
  t369 = extract<47:40>(v4895)
  t370 = extract<39:32>(v4895)
  t371 = extract<31:24>(v4895)
  t372 = extract<23:16>(v4895)
  t373 = extract<15:8>(v4895)
  t374 = extract<63:56>(v5020)
  t375 = extract<55:48>(v5020)
  t376 = extract<47:40>(v5020)
  t377 = extract<39:32>(v5020)
  t378 = extract<31:24>(v5020)
  t379 = extract<23:16>(v5020)
  t380 = extract<15:8>(v5020)
  t381 = extract<63:56>(v5049)
  t382 = extract<55:48>(v5049)
  t383 = extract<47:40>(v5049)
  t384 = extract<39:32>(v5049)
  t385 = extract<31:24>(v5049)
  t386 = extract<23:16>(v5049)
  t387 = extract<15:8>(v5049)
  t388 = extract<63:56>(v5064)
  t389 = extract<55:48>(v5064)
  t390 = extract<47:40>(v5064)
  t391 = extract<39:32>(v5064)
  t392 = extract<31:24>(v5064)
  t393 = extract<23:16>(v5064)
  t394 = extract<15:8>(v5064)
  t395 = extract<63:56>(v5083)
  t396 = extract<55:48>(v5083)
  t397 = extract<47:40>(v5083)
  t398 = extract<39:32>(v5083)
  t399 = extract<31:24>(v5083)
  t400 = extract<23:16>(v5083)
  t401 = extract<15:8>(v5083)
  t402 = extract<63:56>(v5120)
  t403 = extract<55:48>(v5120)
  t404 = extract<47:40>(v5120)
  t405 = extract<39:32>(v5120)
  t406 = extract<31:24>(v5120)
  t407 = extract<23:16>(v5120)
  t408 = extract<15:8>(v5120)
  t409 = extract<63:56>(v5137)
  t410 = extract<55:48>(v5137)
  t411 = extract<47:40>(v5137)
  t412 = extract<39:32>(v5137)
  t413 = extract<31:24>(v5137)
  t414 = extract<23:16>(v5137)
  t415 = extract<15:8>(v5137)
  t416 = extract<63:56>(v5156)
  t417 = extract<55:48>(v5156)
  t418 = extract<47:40>(v5156)
  t419 = extract<39:32>(v5156)
  t420 = extract<31:24>(v5156)
  t421 = extract<23:16>(v5156)
  t422 = extract<15:8>(v5156)
  t423 = extract<63:56>(v5175)
  t424 = extract<55:48>(v5175)
  t425 = extract<47:40>(v5175)
  t426 = extract<39:32>(v5175)
  t427 = extract<31:24>(v5175)
  t428 = extract<23:16>(v5175)
  t429 = extract<15:8>(v5175)
  t430 = extract<63:56>(v5194)
  t431 = extract<55:48>(v5194)
  t432 = extract<47:40>(v5194)
  t433 = extract<39:32>(v5194)
  t434 = extract<31:24>(v5194)
  t435 = extract<23:16>(v5194)
  t436 = extract<15:8>(v5194)
  t437 = extract<63:56>(v5656)
  t438 = extract<55:48>(v5656)
  t439 = extract<47:40>(v5656)
  t440 = extract<39:32>(v5656)
  t441 = extract<31:24>(v5656)
  t442 = extract<23:16>(v5656)
  t443 = extract<15:8>(v5656)
  t444 = extract<63:56>(v7337)
  t445 = extract<55:48>(v7337)
  t446 = extract<47:40>(v7337)
  t447 = extract<39:32>(v7337)
  t448 = extract<31:24>(v7337)
  t449 = extract<23:16>(v7337)
  t450 = extract<15:8>(v7337)
  t451 = extract<63:56>(v7613)
  t452 = extract<55:48>(v7613)
  t453 = extract<47:40>(v7613)
  t454 = extract<39:32>(v7613)
  t455 = extract<31:24>(v7613)
  t456 = extract<23:16>(v7613)
  t457 = extract<15:8>(v7613)
  t458 = extract<63:56>(v7970)
  t459 = extract<55:48>(v7970)
  t460 = extract<47:40>(v7970)
  t461 = extract<39:32>(v7970)
  t462 = extract<31:24>(v7970)
  t463 = extract<23:16>(v7970)
  t464 = extract<15:8>(v7970)
  t465 = extract<63:56>(v8141)
  t466 = extract<55:48>(v8141)
  t467 = extract<47:40>(v8141)
  t468 = extract<39:32>(v8141)
  t469 = extract<31:24>(v8141)
  t470 = extract<23:16>(v8141)
  t471 = extract<15:8>(v8141)
  t472 = extract<63:56>(v8217)
  t473 = extract<55:48>(v8217)
  t474 = extract<47:40>(v8217)
  t475 = extract<39:32>(v8217)
  t476 = extract<31:24>(v8217)
  t477 = extract<23:16>(v8217)
  t478 = extract<15:8>(v8217)
  t479 = extract<63:56>(v8250)
  t480 = extract<55:48>(v8250)
  t481 = extract<47:40>(v8250)
  t482 = extract<39:32>(v8250)
  t483 = extract<31:24>(v8250)
  t484 = extract<23:16>(v8250)
  t485 = extract<15:8>(v8250)
  t486 = extract<63:56>(v8457)
  t487 = extract<55:48>(v8457)
  t488 = extract<47:40>(v8457)
  t489 = extract<39:32>(v8457)
  t490 = extract<31:24>(v8457)
  t491 = extract<23:16>(v8457)
  t492 = extract<15:8>(v8457)
  t493 = extract<63:56>(v8543)
  t494 = extract<55:48>(v8543)
  t495 = extract<47:40>(v8543)
  t496 = extract<39:32>(v8543)
  t497 = extract<31:24>(v8543)
  t498 = extract<23:16>(v8543)
  t499 = extract<15:8>(v8543)
  t500 = extract<63:56>(v8655)
  t501 = extract<55:48>(v8655)
  t502 = extract<47:40>(v8655)
  t503 = extract<39:32>(v8655)
  t504 = extract<31:24>(v8655)
  t505 = extract<23:16>(v8655)
  t506 = extract<15:8>(v8655)
  t507 = extract<63:56>(v8726)
  t508 = extract<55:48>(v8726)
  t509 = extract<47:40>(v8726)
  t510 = extract<39:32>(v8726)
  t511 = extract<31:24>(v8726)
  t512 = extract<23:16>(v8726)
  t513 = extract<15:8>(v8726)
  t514 = (extract<31:0>(v3670) * 0x919bfa11)
  t515 = extract<63:56>(v8936)
  t516 = extract<55:48>(v8936)
  t517 = extract<47:40>(v8936)
  t518 = extract<39:32>(v8936)
  t519 = extract<31:24>(v8936)
  t520 = extract<23:16>(v8936)
  t521 = extract<15:8>(v8936)
  t522 = extract<63:56>(v9401)
  t523 = extract<55:48>(v9401)
  t524 = extract<47:40>(v9401)
  t525 = extract<39:32>(v9401)
  t526 = extract<31:24>(v9401)
  t527 = extract<23:16>(v9401)
  t528 = extract<15:8>(v9401)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016fc06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f6fcc5: mov rbp, rsp
    rbp = v2770;

    // 0x180f6fccf: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x180f6fcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180f6fcdf: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180f6fd11: mov rsi, rax
    rsi = v2831;

    // 0x180f6fd14: mov r14, rax
    r14 = v2831;

    // 0x180f6fd17: sub rsi, r11
    rsi = t1;

    // 0x180f6fd1a: imul rsi, rcx
    rsi = v2837;

    // 0x180f6fd22: mov rsi, rcx
    rsi = v2829;

    // 0x180f6fd65: imul rcx, rdx
    rcx = t2;

    // 0x180f6fd73: add rax, rcx
    rax = t3;

    // 0x180f6fd76: mov r10, rax
    r10 = v2932;

    // 0x180f6fd80: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f6fda7: mov r8, rax
    r8 = v2974;

    // 0x180f6fdbb: imul rcx, rdx
    rcx = t4;

    // 0x180f6fdc9: add rax, rcx
    rax = t5;

    // 0x180f6fddd: mov rdi, r11
    rdi = v2792;

    // 0x180f6fde0: and rdi, rcx
    rdi = t6;

    // 0x180f6fde3: lea rdx, [r11 + 0x10]
    rdx = t7;

    // 0x180f6fdee: and rdx, rcx
    rdx = t8;

    // 0x180f6fdf9: add rcx, r10
    rcx = t9;

    // 0x180f6fe03: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f6fe0b: add rcx, r8
    rcx = t10;

    // 0x180f6fe15: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f6fe1d: add rcx, rax
    rcx = t11;

    // 0x180f6fe27: mov r8, r11
    r8 = v2792;

    // 0x180f6fe2a: shr r8, 0x22
    r8 = t12;

    // 0x180f6fe31: adc r8d, 0
    r8 = t13;

    // 0x180f6fe35: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180f6fe47: mov r10, rax
    r10 = v3142;

    // 0x180f6fe4a: xor r10, rdi
    r10 = v3144;

    // 0x180f6fe51: mov rcx, r10
    rcx = v3155;

    // 0x180f6fe5f: mov r12, r10
    r12 = v3155;

    // 0x180f6fe69: shl r8, 0x22
    r8 = t14;

    // 0x180f6fe6d: or r8, rdx
    r8 = t15;

    // 0x180f6fe81: mov r10, rax
    r10 = v3142;

    // 0x180f6fe84: mov rdi, rax
    rdi = v3142;

    // 0x180f6fe87: xor r10, rdx
    r10 = v3220;

    // 0x180f6fe8e: mov rcx, r10
    rcx = v3233;

    // 0x180f6fe95: mov rax, r10
    rax = v3233;

    // 0x180f6fea6: mov rcx, rax
    rcx = v3269;

    // 0x180f6fea9: sub r14, r8
    r14 = t16;

    // 0x180f6feac: imul r14, rsi
    r14 = v3275;

    // 0x180f6fedd: mov rax, r10
    rax = v3335;

    // 0x180f6fef7: mov rsi, rcx
    rsi = v3273;

    // 0x180f6ff1d: mov rdx, rdi
    rdx = v3224;

    // 0x180f6ff24: xor rdx, r12
    rdx = v3406;

    // 0x180f6ff2b: mov rcx, rdx
    rcx = v3428;

    // 0x180f6ff32: mov rax, rdx
    rax = v3428;

    // 0x180f6ff66: or rcx, r13
    rcx = v3386;

    // 0x180f6ff85: xor rdi, rbx
    rdi = v3537;

    // 0x180f6ff8c: mov rcx, rdi
    rcx = v3546;

    // 0x180f6ff93: mov r9, rdi
    r9 = v3546;

    // 0x180f6ff9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180f6ffa4: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x180f6ffae: mov r13, qword ptr [rcx + 8]
    r13 = v2059;

    // 0x180f6ffb2: mov rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x180f6ffbd: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x180f6ffc5: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x180f6ffd0: mov rdx, qword ptr [rcx + 0x80]
    rdx = v2049;

    // 0x180f6ffde: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x180f6ffec: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v2051;

    // 0x180f6fff7: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x180f7003d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x180f70044: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2845;

    // 0x180f70080: mov rax, qword ptr [rbp - 0x28]
    rax = v3339;

    // 0x180f70087: imul rax, rcx
    rax = v3824;

    // 0x180f7008b: mov r14, rcx
    r14 = v3815;

    // 0x180f7009c: mov rcx, r9
    rcx = v3849;

    // 0x180f7009f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x180f700b0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2829;

    // 0x180f700b7: imul r11, rsi
    r11 = v3882;

    // 0x180f700c7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x180f700d1: mov r8, rdx
    r8 = v3915;

    // 0x180f700ef: mov rdx, rdi
    rdx = v3853;

    // 0x180f7010f: mov rbx, rdi
    rbx = v3853;

    // 0x180f70115: mov r11, r8
    r11 = v3917;

    // 0x180f7011c: add rax, rcx
    rax = v3988;

    // 0x180f7012c: sub rcx, r13
    rcx = t17;

    // 0x180f70139: add rdx, rcx
    rdx = t18;

    // 0x180f70144: add rdx, r13
    rdx = v3590;

    // 0x180f70147: mov r8, r13
    r8 = v3590;

    // 0x180f70166: mov rdi, r12
    rdi = v3905;

    // 0x180f70180: imul r10, r14
    r10 = v4115;

    // 0x180f7018a: imul rcx, rsi
    rcx = v4135;

    // 0x180f701b2: mov r9, rsi
    r9 = v4178;

    // 0x180f701c2: sub r8, rax
    r8 = t19;

    // 0x180f701c5: add r8, rdx
    r8 = t20;

    // 0x180f701c8: sub r8, r10
    r8 = t21;

    // 0x180f701cb: sub r8, rcx
    r8 = t22;

    // 0x180f701d8: add rsi, r8
    rsi = t23;

    // 0x180f701db: mov r13, r15
    r13 = v3936;

    // 0x180f701e1: mov r14, rbx
    r14 = v3986;

    // 0x180f701f5: mov r8, r13
    r8 = v4244;

    // 0x180f701fe: imul rsi, r9
    rsi = v4225;

    // 0x180f70202: mov r12, r9
    r12 = v4180;

    // 0x180f7020f: sub r8, rsi
    r8 = t24;

    // 0x180f7021c: add rdx, r8
    rdx = t25;

    // 0x180f70225: add r10, rsi
    r10 = t26;

    // 0x180f7022c: add r10, rdx
    r10 = v4342;

    // 0x180f702b4: mov r10, rdi
    r10 = v4088;

    // 0x180f702c4: mov rdx, r14
    rdx = v4242;

    // 0x180f702f9: imul rsi, r12
    rsi = v4505;

    // 0x180f7030a: mov r11, r10
    r11 = v4451;

    // 0x180f7031d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3224;

    // 0x180f70321: mov r13, rdx
    r13 = v4565;

    // 0x180f70324: xor r13, r10
    r13 = v4563;

    // 0x180f7032b: mov rcx, r13
    rcx = v4576;

    // 0x180f70332: mov rax, r13
    rax = v4576;

    // 0x180f7035a: mov r12, rdx
    r12 = v4565;

    // 0x180f7035d: xor r12, r10
    r12 = v4626;

    // 0x180f70364: mov rcx, r12
    rcx = v4637;

    // 0x180f7036b: mov rdx, r12
    rdx = v4637;

    // 0x180f7038d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3670;

    // 0x180f70394: and rcx, 0xffffffffffffff00
    rcx = t27;

    // 0x180f7039e: or rax, rcx
    rax = t28;

    // 0x180f703b1: or rax, rcx
    rax = t29;

    // 0x180f703be: imul r11, rax
    r11 = t30;

    // 0x180f703c2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4513;

    // 0x180f703c9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3917;

    // 0x180f703df: mov rbx, qword ptr [rbx + rcx]
    rbx = v4052;

    // 0x180f703e3: mov rax, qword ptr [rbp - 0xd0]
    rax = v3003;

    // 0x180f703ea: add rax, qword ptr [r8 + rcx]
    rax = t31;

    // 0x180f7042d: mov r8, qword ptr [r9 + rcx]
    r8 = v4052;

    // 0x180f70431: mov r13, qword ptr [r15 + rcx]
    r13 = v4052;

    // 0x180f70435: mov rax, qword ptr [rbp - 0xc0]
    rax = v2932;

    // 0x180f7043c: add rax, qword ptr [rdi + rcx]
    rax = t32;

    // 0x180f70463: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2796;

    // 0x180f70474: mov rcx, r14
    rcx = v4950;

    // 0x180f7047a: mov r15, qword ptr [rbp - 0x28]
    r15 = v3339;

    // 0x180f70482: mov r10, qword ptr [rbp - 0x88]
    r10 = v3815;

    // 0x180f70489: imul r9, r10
    r9 = v4964;

    // 0x180f7048d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3855;

    // 0x180f704ae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3590;

    // 0x180f704b2: sub rsi, r14
    rsi = t33;

    // 0x180f704c6: add rsi, rdi
    rsi = t34;

    // 0x180f704c9: imul rsi, r10
    rsi = v5041;

    // 0x180f704d1: sub rdi, rsi
    rdi = t35;

    // 0x180f704db: sub rdi, r14
    rdi = t36;

    // 0x180f704de: mov r14, rdi
    r14 = v5083;

    // 0x180f704f2: imul rdi, qword ptr [rbp - 0xe8]
    rdi = t37;

    // 0x180f704fa: mov rsi, r11
    rsi = v4769;

    // 0x180f704fd: add rsi, rdi
    rsi = t38;

    // 0x180f70500: imul rsi, r10
    rsi = v5112;

    // 0x180f7050b: mov r11, r10
    r11 = v4966;

    // 0x180f7050e: sub rdi, rsi
    rdi = t39;

    // 0x180f70518: add rbx, rdi
    rbx = t40;

    // 0x180f70522: add r8, r14
    r8 = t41;

    // 0x180f7052c: add r13, r12
    r13 = t42;

    // 0x180f70536: mov r14, rdx
    r14 = v4990;

    // 0x180f70539: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2829;

    // 0x180f70540: imul r14, rbx
    r14 = v5213;

    // 0x180f70549: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4926;

    // 0x180f7055d: mov r13, rsi
    r13 = v5223;

    // 0x180f70560: mov r8, rsi
    r8 = v5223;

    // 0x180f7057a: or r12, r13
    r12 = v5236;

    // 0x180f7057d: mov r10, r8
    r10 = v5245;

    // 0x180f705a0: add rsi, rdi
    rsi = v5327;

    // 0x180f705a3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x180f705bf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4180;

    // 0x180f705c3: imul rcx, rsi
    rcx = v5377;

    // 0x180f705cd: mov r9, qword ptr [rbp - 0x10]
    r9 = v3917;

    // 0x180f705d5: add rax, rdx
    rax = v5431;

    // 0x180f705f1: mov r13, qword ptr [rbp - 0x18]
    r13 = v2796;

    // 0x180f70609: mov r8, r11
    r8 = v5135;

    // 0x180f7060c: imul rdx, r11
    rdx = v5495;

    // 0x180f70610: mov r11, qword ptr [rbp - 0x30]
    r11 = v3855;

    // 0x180f70620: mov r14, rbx
    r14 = v5215;

    // 0x180f70623: imul rcx, rbx
    rcx = v5513;

    // 0x180f70666: imul r15, r8
    r15 = v5596;

    // 0x180f7066a: mov rbx, r8
    rbx = v5497;

    // 0x180f70676: imul rcx, r14
    rcx = v5618;

    // 0x180f70687: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2794;

    // 0x180f706b0: imul rcx, rsi
    rcx = v5688;

    // 0x180f706c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4513;

    // 0x180f706e6: mov r11, r9
    r11 = v5439;

    // 0x180f70704: mov rdx, r8
    rdx = v5737;

    // 0x180f7070a: imul rcx, rsi
    rcx = v5785;

    // 0x180f70725: mov r9, qword ptr [rbp - 0x38]
    r9 = v3224;

    // 0x180f70729: mov rsi, r9
    rsi = v5826;

    // 0x180f7072c: xor rsi, rdx
    rsi = v5824;

    // 0x180f70733: mov rcx, rsi
    rcx = v5837;

    // 0x180f7073a: mov rdi, rsi
    rdi = v5837;

    // 0x180f70751: mov r12, rcx
    r12 = v5868;

    // 0x180f7075f: mov r10, rdi
    r10 = v5889;

    // 0x180f70773: mov rdi, r9
    rdi = v5826;

    // 0x180f70776: xor rdi, rax
    rdi = v5909;

    // 0x180f7077d: mov rcx, rdi
    rcx = v5920;

    // 0x180f70784: mov rdx, rdi
    rdx = v5920;

    // 0x180f70798: mov r8, r9
    r8 = v5826;

    // 0x180f7079b: mov r15, r9
    r15 = v5826;

    // 0x180f7079e: xor r8, rsi
    r8 = v5949;

    // 0x180f707a5: mov rcx, r8
    rcx = v5962;

    // 0x180f707ac: mov r9, r8
    r9 = v5962;

    // 0x180f707dc: imul rdi, rbx
    rdi = v6030;

    // 0x180f707e0: mov rax, r13
    rax = v5476;

    // 0x180f707ed: mov r12, r13
    r12 = v5476;

    // 0x180f70804: imul rax, rcx
    rax = v6081;

    // 0x180f70830: mov r8, r15
    r8 = v5953;

    // 0x180f70833: xor r8, rsi
    r8 = v6128;

    // 0x180f7083a: mov rcx, r8
    rcx = v6139;

    // 0x180f70841: mov r9, r8
    r9 = v6139;

    // 0x180f70848: shr r9, cl
    r9 = v6154;

    // 0x180f70868: mov r10, rsi
    r10 = v6203;

    // 0x180f7087c: mov r8, r15
    r8 = v5953;

    // 0x180f7087f: xor r8, rsi
    r8 = v6218;

    // 0x180f70886: mov rcx, r8
    rcx = v6229;

    // 0x180f7088d: mov r9, r8
    r9 = v6229;

    // 0x180f708d1: mov r8, r15
    r8 = v5953;

    // 0x180f708d4: xor r8, rsi
    r8 = v6322;

    // 0x180f708db: mov rcx, r8
    rcx = v6333;

    // 0x180f708e2: mov r9, r8
    r9 = v6333;

    // 0x180f70900: mov rcx, r9
    rcx = v6373;

    // 0x180f70919: mov rdx, rcx
    rdx = v6421;

    // 0x180f7092a: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4926;

    // 0x180f70931: mov r8, r10
    r8 = v6443;

    // 0x180f70934: xor r8, rsi
    r8 = v6441;

    // 0x180f7093b: mov rcx, r8
    rcx = v6454;

    // 0x180f70942: mov rdi, r8
    rdi = v6454;

    // 0x180f70950: add r11, rax
    r11 = v6391;

    // 0x180f70964: mov rsi, r10
    rsi = v6443;

    // 0x180f70967: xor rsi, rax
    rsi = v6506;

    // 0x180f7096e: mov rcx, rsi
    rcx = v6517;

    // 0x180f70975: mov r8, rsi
    r8 = v6517;

    // 0x180f70989: mov r14, qword ptr [rbp - 0x60]
    r14 = v4180;

    // 0x180f709a4: imul r9, rax
    r9 = v6570;

    // 0x180f709cf: mov rsi, r10
    rsi = v6443;

    // 0x180f709d2: xor rsi, rax
    rsi = v6628;

    // 0x180f709d9: mov rcx, rsi
    rcx = v6639;

    // 0x180f709e0: mov rdi, rsi
    rdi = v6639;

    // 0x180f70a0d: mov rdx, rax
    rdx = v6713;

    // 0x180f70a21: mov rsi, r10
    rsi = v6443;

    // 0x180f70a24: mov r15, r10
    r15 = v6443;

    // 0x180f70a27: xor rsi, rax
    rsi = v6728;

    // 0x180f70a2e: mov rcx, rsi
    rcx = v6741;

    // 0x180f70a35: mov r10, rsi
    r10 = v6741;

    // 0x180f70a77: mov r10, r15
    r10 = v6732;

    // 0x180f70a7a: xor r10, rsi
    r10 = v6840;

    // 0x180f70a81: mov rcx, r10
    rcx = v6851;

    // 0x180f70a88: mov rbx, r10
    rbx = v6851;

    // 0x180f70a8f: shr rbx, cl
    rbx = v6866;

    // 0x180f70ab3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3657;

    // 0x180f70ab7: mov r14, rdx
    r14 = v6927;

    // 0x180f70aba: xor r14, rsi
    r14 = t43;

    // 0x180f70abd: imul r14, rsi
    r14 = t44;

    // 0x180f70ac1: mov rcx, r14
    rcx = v6938;

    // 0x180f70ac4: shr rcx, 0x3c
    rcx = t45;

    // 0x180f70ac8: mov r10, r14
    r10 = v6938;

    // 0x180f70acb: shr r10, 0x20
    r10 = t46;

    // 0x180f70acf: shr r10, cl
    r10 = t47;

    // 0x180f70adf: xor r10, r14
    r10 = t48;

    // 0x180f70ae2: imul r10, rsi
    r10 = t49;

    // 0x180f70af0: mov rbx, rdx
    rbx = v6927;

    // 0x180f70af3: xor rbx, rsi
    rbx = t50;

    // 0x180f70af6: imul rbx, rsi
    rbx = t51;

    // 0x180f70afa: mov rcx, rbx
    rcx = v6999;

    // 0x180f70afd: shr rcx, 0x3c
    rcx = t52;

    // 0x180f70b01: mov r14, rbx
    r14 = v6999;

    // 0x180f70b04: shr r14, 0x20
    r14 = t53;

    // 0x180f70b08: shr r14, cl
    r14 = t54;

    // 0x180f70b0b: xor r14, rbx
    r14 = t55;

    // 0x180f70b0e: imul r14, rsi
    r14 = t56;

    // 0x180f70b12: xor r14, r10
    r14 = t57;

    // 0x180f70b1f: xor rbx, r14
    rbx = t58;

    // 0x180f70b2c: mov r12, rdx
    r12 = v6927;

    // 0x180f70b2f: xor r12, rsi
    r12 = t59;

    // 0x180f70b32: imul r12, rsi
    r12 = t60;

    // 0x180f70b36: mov rcx, r12
    rcx = v7066;

    // 0x180f70b39: shr rcx, 0x3c
    rcx = t61;

    // 0x180f70b3d: mov r14, r12
    r14 = v7066;

    // 0x180f70b40: shr r14, 0x20
    r14 = t62;

    // 0x180f70b44: shr r14, cl
    r14 = t63;

    // 0x180f70b47: xor r14, r12
    r14 = t64;

    // 0x180f70b4a: imul r14, rsi
    r14 = t65;

    // 0x180f70b4e: xor r14, r10
    r14 = t66;

    // 0x180f70b5b: mov r12, rdx
    r12 = v6927;

    // 0x180f70b5e: xor r12, rsi
    r12 = t67;

    // 0x180f70b61: imul r12, rsi
    r12 = t68;

    // 0x180f70b65: mov rcx, r12
    rcx = v7124;

    // 0x180f70b68: shr rcx, 0x3c
    rcx = t69;

    // 0x180f70b6c: mov r13, r12
    r13 = v7124;

    // 0x180f70b6f: shr r13, 0x20
    r13 = t70;

    // 0x180f70b73: shr r13, cl
    r13 = t71;

    // 0x180f70b80: xor rcx, r14
    rcx = t72;

    // 0x180f70b83: or rcx, rbx
    rcx = t73;

    // 0x180f70b86: xor r13, r12
    r13 = t74;

    // 0x180f70b89: imul r13, rsi
    r13 = t75;

    // 0x180f70b8d: xor r13, r10
    r13 = t76;

    // 0x180f70b9a: xor rsi, r13
    rsi = t77;

    // 0x180f70bac: mov r13, qword ptr [rbp - 0x10]
    r13 = v3917;

    // 0x180f70bb3: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x180f70bba: lea rdi, [r9 + r8]
    rdi = v6591;

    // 0x180f70bdf: or rsi, rcx
    rsi = t78;

    // 0x180f70be2: sete al
    rax = t79;

    // 0x180f70bef: mov r14, rdx
    r14 = v6927;

    // 0x180f70bf2: xor r14, rsi
    r14 = t80;

    // 0x180f70bf5: imul r14, rsi
    r14 = t81;

    // 0x180f70bf9: mov rcx, r14
    rcx = v7297;

    // 0x180f70bfc: shr rcx, 0x3c
    rcx = t82;

    // 0x180f70c00: mov rdx, r14
    rdx = v7297;

    // 0x180f70c03: shr rdx, 0x20
    rdx = t83;

    // 0x180f70c07: shr rdx, cl
    rdx = t84;

    // 0x180f70c0a: xor rdx, r14
    rdx = t85;

    // 0x180f70c0d: imul rdx, rsi
    rdx = t86;

    // 0x180f70c11: xor rdx, r10
    rdx = t87;

    // 0x180f70c1b: mov rcx, rdx
    rcx = v7337;

    // 0x180f70c1e: sub rcx, r11
    rcx = t88;

    // 0x180f70c21: sub rcx, r9
    rcx = t89;

    // 0x180f70c24: sub rcx, r8
    rcx = v7365;

    // 0x180f70c27: sub rcx, rbx
    rcx = v7373;

    // 0x180f70c34: add rdx, rcx
    rdx = t90;

    // 0x180f70c3e: add rdi, rbx
    rdi = v7399;

    // 0x180f70c4c: add rdi, rdx
    rdi = v7407;

    // 0x180f70c59: imul rcx, qword ptr [rbp - 0x48]
    rcx = t91;

    // 0x180f70c5e: add rcx, qword ptr [rbp - 0x150]
    rcx = t92;

    // 0x180f70c65: mov r8, qword ptr [rbp - 0x158]
    r8 = v5064;

    // 0x180f70c6c: add r8, qword ptr [rbp - 0x160]
    r8 = t93;

    // 0x180f70c73: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5049;

    // 0x180f70c77: add rsi, qword ptr [rbp - 0x98]
    rsi = t94;

    // 0x180f70c7e: mov r10, qword ptr [rbp - 0x20]
    r10 = v6061;

    // 0x180f70c82: imul rcx, r10
    rcx = v7451;

    // 0x180f70c86: sub r8, rcx
    r8 = t95;

    // 0x180f70c89: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5175;

    // 0x180f70c90: sub rdx, rcx
    rdx = t96;

    // 0x180f70c93: add rsi, rcx
    rsi = t97;

    // 0x180f70c96: mov rcx, rsi
    rcx = v7503;

    // 0x180f70c99: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7198;

    // 0x180f70c9d: mov r9, qword ptr [rbp - 0x28]
    r9 = v6578;

    // 0x180f70ca1: or rsi, r9
    rsi = v7515;

    // 0x180f70ca8: mov r11, rsi
    r11 = v7517;

    // 0x180f70cab: mov r14, qword ptr [rbp - 0x58]
    r14 = v6421;

    // 0x180f70caf: or r11, r14
    r11 = v7535;

    // 0x180f70cb9: mov rsi, r8
    rsi = v7485;

    // 0x180f70cbc: imul rsi, r11
    rsi = v7557;

    // 0x180f70cc0: sub rdx, rsi
    rdx = t98;

    // 0x180f70cc3: add rcx, rsi
    rcx = t99;

    // 0x180f70cd0: add rsi, rcx
    rsi = t100;

    // 0x180f70cd3: or rax, r15
    rax = v7253;

    // 0x180f70cda: mov r15, rax
    r15 = v7589;

    // 0x180f70ce1: add rsi, rdx
    rsi = v7581;

    // 0x180f70cf1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3592;

    // 0x180f70cf8: mov r12, qword ptr [rbp - 0x80]
    r12 = v2953;

    // 0x180f70cfc: sub r8, r12
    r8 = t101;

    // 0x180f70cff: sub r8, rcx
    r8 = t102;

    // 0x180f70d02: mov r11, r8
    r11 = v7642;

    // 0x180f70d0f: add r8, r11
    r8 = t103;

    // 0x180f70d12: mov rax, qword ptr [rbp - 0x128]
    rax = v6813;

    // 0x180f70d23: mov r11b, byte ptr [rbp - 3]
    r11 = t104;

    // 0x180f70d31: mov rax, qword ptr [rbp - 0x148]
    rax = v5797;

    // 0x180f70d38: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6013;

    // 0x180f70d60: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x180f70d6e: mov rdx, rax
    rdx = v7721;

    // 0x180f70d7c: or rax, r15
    rax = v7600;

    // 0x180f70d93: add rsi, rax
    rsi = v7786;

    // 0x180f70da8: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v3618;

    // 0x180f70daf: imul rsi, rbx
    rsi = t105;

    // 0x180f70db3: mov r13, r14
    r13 = v7537;

    // 0x180f70db6: mov rdx, r14
    rdx = v7537;

    // 0x180f70db9: or r13, r10
    r13 = v7479;

    // 0x180f70dbc: mov r15, r10
    r15 = v7479;

    // 0x180f70dc2: mov rdi, r14
    rdi = v7537;

    // 0x180f70dc5: or rdi, r15
    rdi = v7836;

    // 0x180f70dc8: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3798;

    // 0x180f70dcf: or rdi, r8
    rdi = v7845;

    // 0x180f70dd2: or r8, qword ptr [rbp - 0xf0]
    r8 = v3502;

    // 0x180f70dd9: or r8, qword ptr [rbp - 0xf8]
    r8 = v3393;

    // 0x180f70de0: or r8, r13
    r8 = v7827;

    // 0x180f70de3: imul r8, rbx
    r8 = v7817;

    // 0x180f70df5: imul r11, r8
    r11 = t106;

    // 0x180f70df9: add r11, rsi
    r11 = t107;

    // 0x180f70dfc: imul r8, rcx
    r8 = t108;

    // 0x180f70e00: imul r10, rbx
    r10 = t109;

    // 0x180f70e0e: imul rcx, rbx
    rcx = t110;

    // 0x180f70e12: mov r12, qword ptr [rbp - 0x178]
    r12 = v5753;

    // 0x180f70e19: add r10, r12
    r10 = v7906;

    // 0x180f70e1c: add r10, r8
    r10 = t111;

    // 0x180f70e1f: add rcx, r8
    rcx = t112;

    // 0x180f70e22: mov rax, qword ptr [rbp - 0x70]
    rax = v7517;

    // 0x180f70e26: imul r10, rax
    r10 = v7926;

    // 0x180f70e2a: add r11, r10
    r11 = t113;

    // 0x180f70e2d: sub rcx, r10
    rcx = t114;

    // 0x180f70e30: mov r9, qword ptr [rbp - 0x78]
    r9 = v7589;

    // 0x180f70e38: add rcx, r11
    rcx = v7948;

    // 0x180f70e3b: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x180f70e46: mov bl, byte ptr [rbp - 1]
    rbx = t115;

    // 0x180f70e49: or bl, byte ptr [rbp - 4]
    rbx = t115;

    // 0x180f70e5a: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3631;

    // 0x180f70e61: imul rsi, r14
    rsi = t116;

    // 0x180f70e6d: or r8, rdx
    r8 = v7825;

    // 0x180f70e7e: mov r11, r8
    r11 = v8026;

    // 0x180f70e85: add r11, rsi
    r11 = v8006;

    // 0x180f70e9e: imul rsi, r14
    rsi = t117;

    // 0x180f70ea2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3605;

    // 0x180f70ea9: add rcx, rsi
    rcx = t118;

    // 0x180f70eb6: add rsi, rcx
    rsi = t119;

    // 0x180f70eb9: mov rcx, r14
    rcx = v8004;

    // 0x180f70ebc: imul rcx, rbx
    rcx = t120;

    // 0x180f70ec0: add rsi, r8
    rsi = v8085;

    // 0x180f70ec3: add rcx, r8
    rcx = v8095;

    // 0x180f70ec6: imul rsi, rax
    rsi = v8099;

    // 0x180f70eca: add r11, rsi
    r11 = t121;

    // 0x180f70ecd: sub rcx, rsi
    rcx = t122;

    // 0x180f70ed0: mov r14, r9
    r14 = v7964;

    // 0x180f70ed7: add rcx, r11
    rcx = v8119;

    // 0x180f70ee1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3224;

    // 0x180f70ee5: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3644;

    // 0x180f70eec: sub rsi, r9
    rsi = v8162;

    // 0x180f70eef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7253;

    // 0x180f70ef6: or rcx, qword ptr [rbp - 0x28]
    rcx = v6578;

    // 0x180f70efa: or rcx, qword ptr [rbp - 0x30]
    rcx = v8174;

    // 0x180f70efe: or rcx, r13
    rcx = v8181;

    // 0x180f70f01: mov r11, qword ptr [rbp - 0x88]
    r11 = v3815;

    // 0x180f70f0b: mov rax, qword ptr [rbp - 0x50]
    rax = v7198;

    // 0x180f70f0f: or rcx, rax
    rcx = v8197;

    // 0x180f70f12: imul rcx, rsi
    rcx = v8164;

    // 0x180f70f16: add rcx, r9
    rcx = v8213;

    // 0x180f70f20: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x180f70f27: sub r12, rcx
    r12 = t123;

    // 0x180f70f2e: add r12, rcx
    r12 = v8236;

    // 0x180f70f38: mov r12, r10
    r12 = v7978;

    // 0x180f70f3b: or rdi, qword ptr [rbp - 0xf0]
    rdi = v7854;

    // 0x180f70f42: or rdi, qword ptr [rbp - 0xf8]
    rdi = v8271;

    // 0x180f70f57: mov r10, qword ptr [rbp - 0x80]
    r10 = v2953;

    // 0x180f70f5f: or rdi, rax
    rdi = v8278;

    // 0x180f70f62: imul rdi, r10
    rdi = v8289;

    // 0x180f70f90: add rdi, r8
    rdi = v8312;

    // 0x180f70fa5: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t124;

    // 0x180f70fb7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3670;

    // 0x180f70fbe: imul rsi, r8
    rsi = t125;

    // 0x180f70fc2: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5137;

    // 0x180f70fc9: add rsi, rdi
    rsi = t126;

    // 0x180f70fcc: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8377;

    // 0x180f70fd1: add rdi, r8
    rdi = t127;

    // 0x180f70fd4: sub rdi, rsi
    rdi = t128;

    // 0x180f70fd7: imul rdi, qword ptr [rbp - 0x98]
    rdi = v8397;

    // 0x180f70fdf: mov r8, rdi
    r8 = v8405;

    // 0x180f70fe2: add rcx, qword ptr [rbp - 0x1b0]
    rcx = t129;

    // 0x180f70fe9: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v5156;

    // 0x180f70ff0: sub rdi, rsi
    rdi = t130;

    // 0x180f70ff3: add rcx, rsi
    rcx = t131;

    // 0x180f70ff6: sub rdi, r8
    rdi = t132;

    // 0x180f70ff9: add rcx, r8
    rcx = t133;

    // 0x180f71000: add rcx, rdi
    rcx = v8445;

    // 0x180f71015: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2794;

    // 0x180f7101c: imul rcx, r8
    rcx = t134;

    // 0x180f71023: or r15, qword ptr [rbp - 0x58]
    r15 = v8484;

    // 0x180f71027: or r15, rax
    r15 = v8491;

    // 0x180f7102a: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3055;

    // 0x180f71031: imul rdi, r15
    rdi = v8505;

    // 0x180f71035: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4895;

    // 0x180f7103c: sub rsi, rdi
    rsi = t135;

    // 0x180f7103f: add rdi, rcx
    rdi = t136;

    // 0x180f7104c: add rcx, rdi
    rcx = t137;

    // 0x180f71053: add rcx, rsi
    rcx = v8531;

    // 0x180f71061: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4834;

    // 0x180f71068: lea rcx, [rsi + r8]
    rcx = t138;

    // 0x180f7106c: imul r13, rcx
    r13 = v8571;

    // 0x180f7107e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4926;

    // 0x180f71085: add rsi, rdx
    rsi = v8569;

    // 0x180f71088: sub rsi, r13
    rsi = t139;

    // 0x180f7108b: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5194;

    // 0x180f71092: sub rdi, r13
    rdi = t140;

    // 0x180f71095: add r13, rcx
    r13 = t141;

    // 0x180f71098: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7517;

    // 0x180f7109c: imul rsi, rbx
    rsi = v8593;

    // 0x180f710a0: sub rdi, rsi
    rdi = t142;

    // 0x180f710a3: add r13, rsi
    r13 = t143;

    // 0x180f710b0: add rcx, r13
    rcx = t144;

    // 0x180f710b7: add rcx, rdi
    rcx = v8643;

    // 0x180f710d0: mov rcx, qword ptr [rbp - 0x218]
    rcx = v2974;

    // 0x180f710d7: add rcx, rdx
    rcx = v8680;

    // 0x180f710da: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3076;

    // 0x180f710e1: imul rsi, r15
    rsi = v8690;

    // 0x180f710e5: sub rcx, rsi
    rcx = t145;

    // 0x180f710e8: add rsi, rax
    rsi = t146;

    // 0x180f710f5: add rax, rsi
    rax = t147;

    // 0x180f710fc: add rax, rcx
    rax = v8714;

    // 0x180f71109: mov r9, r8
    r9 = v8736;

    // 0x180f7110c: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v3696;

    // 0x180f71113: sub r9, r13
    r9 = v8738;

    // 0x180f7111b: mov r11, r10
    r11 = v8750;

    // 0x180f7111e: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3683;

    // 0x180f71125: sbb r11, rdi
    r11 = v8752;

    // 0x180f71128: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x180f71131: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3917;

    // 0x180f71146: add r9, r13
    r9 = v8740;

    // 0x180f71154: mov rax, qword ptr [rbp - 0x48]
    rax = v7693;

    // 0x180f71158: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3224;

    // 0x180f7115c: sub rax, rcx
    rax = v8837;

    // 0x180f71163: imul edi, dword ptr [rbp - 0xb8], 0x919bfa11
    rdi = t148;

    // 0x180f7116d: sub rdi, rcx
    rdi = v8854;

    // 0x180f71170: add rcx, rax
    rcx = v8849;

    // 0x180f71173: sub rdi, rax
    rdi = v8858;

    // 0x180f7117a: add rdi, rcx
    rdi = v8866;

    // 0x180f71187: imul rax, qword ptr [rbp - 0xc8]
    rax = t149;

    // 0x180f7118f: imul r15, qword ptr [rbp - 0x228]
    r15 = v3097;

    // 0x180f71197: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4807;

    // 0x180f7119e: sub rcx, r15
    rcx = t150;

    // 0x180f711a1: add r15, rax
    r15 = t151;

    // 0x180f711ae: add rax, r15
    rax = t152;

    // 0x180f711b5: add rax, rcx
    rax = v8924;

    // 0x180f711f8: sub rax, r8
    rax = v8972;

    // 0x180f711fb: sbb r13, r10
    r13 = v8987;

    // 0x180f71220: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3815;

    // 0x180f7122f: add r8, r15
    r8 = v9048;

    // 0x180f71235: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2829;

    // 0x180f71246: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6203;

    // 0x180f71260: sbb r14, rax
    r14 = v9117;

    // 0x180f71263: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3722;

    // 0x180f7126a: mov rsi, rdx
    rsi = v9127;

    // 0x180f7126d: sub rsi, r8
    rsi = v9129;

    // 0x180f71270: mov r13, qword ptr [rbp - 0x108]
    r13 = v3709;

    // 0x180f71277: sbb r13, r10
    r13 = v9139;

    // 0x180f71282: mov rbx, r8
    rbx = v9052;

    // 0x180f71285: mov r12, r8
    r12 = v9052;

    // 0x180f71288: add rbx, rsi
    rbx = v9153;

    // 0x180f7128b: mov r11, r10
    r11 = v9060;

    // 0x180f71297: mov r8, qword ptr [rbp - 0x60]
    r8 = v4180;

    // 0x180f712a1: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6713;

    // 0x180f712b2: mov rax, rcx
    rax = v9217;

    // 0x180f712b5: sub r15, rsi
    r15 = v9109;

    // 0x180f712b8: sbb r14, r13
    r14 = v9119;

    // 0x180f712bb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180f712d1: add rbx, r15
    rbx = v9259;

    // 0x180f712e1: mov rax, rdx
    rax = v9127;

    // 0x180f712f5: add rdx, r9
    rdx = v9283;

    // 0x180f712f8: mov r9, qword ptr [rbp - 0x108]
    r9 = v3709;

    // 0x180f71303: add r9, rdx
    r9 = v9294;

    // 0x180f71306: sub rax, r12
    rax = v9289;

    // 0x180f71309: sbb r9, r10
    r9 = v9308;

    // 0x180f71313: sub rax, rsi
    rax = v9316;

    // 0x180f71316: sbb r9, r13
    r9 = v9324;

    // 0x180f71319: sub rax, r15
    rax = v9343;

    // 0x180f7131c: sbb r9, r14
    r9 = v9351;

    // 0x180f7131f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8784;

    // 0x180f7132b: add rax, rbx
    rax = v9263;

    // 0x180f71331: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8936;

    // 0x180f7134a: mov r12, rcx
    r12 = v9242;

    // 0x180f71357: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3577;

    // 0x180f71383: mov r9, qword ptr [rbp - 0x40]
    r9 = v3605;

    // 0x180f71392: mov r13, qword ptr [rbp - 0x88]
    r13 = v3815;

    // 0x180f71399: imul rax, r13
    rax = v9450;

    // 0x180f7139d: mov r11, qword ptr [rbp - 0x170]
    r11 = v7337;

    // 0x180f713a4: add r11, r9
    r11 = t153;

    // 0x180f713a7: sub r11, rdx
    r11 = v9492;

    // 0x180f713aa: add rdx, rsi
    rdx = v9440;

    // 0x180f713bd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6061;

    // 0x180f713c1: imul rdi, r10
    rdi = v9526;

    // 0x180f713d2: mov r14, qword ptr [rbp - 0x58]
    r14 = v6421;

    // 0x180f713da: sub rsi, rcx
    rsi = v9556;

    // 0x180f713ed: mov r15, qword ptr [rbp - 0x50]
    r15 = v7198;

    // 0x180f713f5: mov rax, qword ptr [rbp - 0x48]
    rax = v7693;

    // 0x180f713fc: sub rax, rcx
    rax = v9604;

    // 0x180f713ff: sub rax, r8
    rax = v9612;

    // 0x180f71402: mov rsi, rax
    rsi = v9620;

    // 0x180f71412: add rdi, rcx
    rdi = v9588;

    // 0x180f71415: add rdi, r8
    rdi = v9640;

    // 0x180f71425: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7589;

    // 0x180f7142d: add rcx, rax
    rcx = v9658;

    // 0x180f71461: add rax, rcx
    rax = v9714;

    // 0x180f71476: add rax, r11
    rax = t154;

    // 0x180f7148b: add rcx, rax
    rcx = v9751;

    // 0x180f714a0: imul r11, r13
    r11 = v9778;

    // 0x180f714ae: imul rcx, r13
    rcx = v9784;

    // 0x180f714bf: imul rax, r10
    rax = v9792;

    // 0x180f714d7: sub rcx, rdx
    rcx = v9804;

    // 0x180f714e7: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9836;

    // 0x180f71500: sub rcx, rdi
    rcx = v9848;

    // 0x180f71514: mov rcx, r11
    rcx = v9780;

    // 0x180f7151d: add rcx, rdx
    rcx = v9902;

    // 0x180f71523: add rcx, rdi
    rcx = v9918;

    // 0x180f71526: add rcx, r8
    rcx = v9926;

    // 0x180f71544: pop rbp
    rbp = v2057;

    // 0x1803e7396: mov rsp, r12
    rsp = v9436;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7613;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7794;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7970;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8141;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8217;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8250;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8457;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8543;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8655;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8726;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8886;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9401;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e73a6: call qword ptr [rax]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee7f = t162;
    *(uint8_t*)0x7fff001fee7e = t163;
    *(uint8_t*)0x7fff001fee7d = t164;
    *(uint8_t*)0x7fff001fee7c = t165;
    *(uint8_t*)0x7fff001fee7b = t166;
    *(uint8_t*)0x7fff001fee7a = t167;
    *(uint8_t*)0x7fff001fee79 = t168;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001feebf = t176;
    *(uint8_t*)0x7fff001feebe = t177;
    *(uint8_t*)0x7fff001feebd = t178;
    *(uint8_t*)0x7fff001feebc = t179;
    *(uint8_t*)0x7fff001feebb = t180;
    *(uint8_t*)0x7fff001feeba = t181;
    *(uint8_t*)0x7fff001feeb9 = t182;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t183;
    *(uint8_t*)0x7fff001feec6 = t184;
    *(uint8_t*)0x7fff001feec5 = t185;
    *(uint8_t*)0x7fff001feec4 = t186;
    *(uint8_t*)0x7fff001feec3 = t187;
    *(uint8_t*)0x7fff001feec2 = t188;
    *(uint8_t*)0x7fff001feec1 = t189;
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
    *(uint8_t*)0x7fff001feee7 = t190;
    *(uint8_t*)0x7fff001feee6 = t191;
    *(uint8_t*)0x7fff001feee5 = t192;
    *(uint8_t*)0x7fff001feee4 = t193;
    *(uint8_t*)0x7fff001feee3 = t194;
    *(uint8_t*)0x7fff001feee2 = t195;
    *(uint8_t*)0x7fff001feee1 = t196;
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
    *(uint8_t*)0x7fff001feeff = t197;
    *(uint8_t*)0x7fff001feefe = t198;
    *(uint8_t*)0x7fff001feefd = t199;
    *(uint8_t*)0x7fff001feefc = t200;
    *(uint8_t*)0x7fff001feefb = t201;
    *(uint8_t*)0x7fff001feefa = t202;
    *(uint8_t*)0x7fff001feef9 = t203;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t204;
    *(uint8_t*)0x7fff001fef0e = t205;
    *(uint8_t*)0x7fff001fef0d = t206;
    *(uint8_t*)0x7fff001fef0c = t207;
    *(uint8_t*)0x7fff001fef0b = t208;
    *(uint8_t*)0x7fff001fef0a = t209;
    *(uint8_t*)0x7fff001fef09 = t210;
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
    *(uint8_t*)0x7fff001fef37 = t211;
    *(uint8_t*)0x7fff001fef36 = t212;
    *(uint8_t*)0x7fff001fef35 = t213;
    *(uint8_t*)0x7fff001fef34 = t214;
    *(uint8_t*)0x7fff001fef33 = t215;
    *(uint8_t*)0x7fff001fef32 = t216;
    *(uint8_t*)0x7fff001fef31 = t217;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef7f = t225;
    *(uint8_t*)0x7fff001fef7e = t226;
    *(uint8_t*)0x7fff001fef7d = t227;
    *(uint8_t*)0x7fff001fef7c = t228;
    *(uint8_t*)0x7fff001fef7b = t229;
    *(uint8_t*)0x7fff001fef7a = t230;
    *(uint8_t*)0x7fff001fef79 = t231;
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
    *(uint8_t*)0x7fff001fefbf = t232;
    *(uint8_t*)0x7fff001fefbe = t233;
    *(uint8_t*)0x7fff001fefbd = t234;
    *(uint8_t*)0x7fff001fefbc = t235;
    *(uint8_t*)0x7fff001fefbb = t236;
    *(uint8_t*)0x7fff001fefba = t237;
    *(uint8_t*)0x7fff001fefb9 = t238;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1804080fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016fc17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016fc28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f6fcc4: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f6fcf1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x28e52a14f631b1c7;

    // 0x180f6fcf4: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180f6fd04: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x28e52a14f631b1c8;

    // 0x180f6fd1e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
    *(uint64_t*)0x7fff001fee20 = v2845;

    // 0x180f6fd25: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2829;

    // 0x180f6fd46: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x180f6fd5e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t246;
    *(uint8_t*)0x7fff001fed6e = t247;
    *(uint8_t*)0x7fff001fed6d = t248;
    *(uint8_t*)0x7fff001fed6c = t249;
    *(uint8_t*)0x7fff001fed6b = t250;
    *(uint8_t*)0x7fff001fed6a = t251;
    *(uint8_t*)0x7fff001fed69 = t252;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x180f6fd79: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t253;
    *(uint8_t*)0x7fff001fed76 = t254;
    *(uint8_t*)0x7fff001fed75 = t255;
    *(uint8_t*)0x7fff001fed74 = t256;
    *(uint8_t*)0x7fff001fed73 = t257;
    *(uint8_t*)0x7fff001fed72 = t258;
    *(uint8_t*)0x7fff001fed71 = t259;
    *(uint64_t*)0x7fff001fed70 = v2932;

    // 0x180f6fd96: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x180f6fdaa: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x55;
    *(uint8_t*)0x7fff001fec1e = 0x38;
    *(uint8_t*)0x7fff001fec1d = 0x24;
    *(uint8_t*)0x7fff001fec1c = 0xb4;
    *(uint8_t*)0x7fff001fec1b = 0xa5;
    *(uint8_t*)0x7fff001fec1a = 0x4f;
    *(uint8_t*)0x7fff001fec19 = 0xc8;
    *(uint64_t*)0x7fff001fec18 = v2974;

    // 0x180f6fdcc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t260;
    *(uint8_t*)0x7fff001fed66 = t261;
    *(uint8_t*)0x7fff001fed65 = t262;
    *(uint8_t*)0x7fff001fed64 = t263;
    *(uint8_t*)0x7fff001fed63 = t264;
    *(uint8_t*)0x7fff001fed62 = t265;
    *(uint8_t*)0x7fff001fed61 = t266;
    *(uint64_t*)0x7fff001fed60 = v3003;

    // 0x180f6fde7: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t267;
    *(uint8_t*)0x7fff001fed36 = t268;
    *(uint8_t*)0x7fff001fed35 = t269;
    *(uint8_t*)0x7fff001fed34 = t270;
    *(uint8_t*)0x7fff001fed33 = t271;
    *(uint8_t*)0x7fff001fed32 = t272;
    *(uint8_t*)0x7fff001fed31 = t273;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180f6fdfc: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t274;
    *(uint8_t*)0x7fff001fec2e = t275;
    *(uint8_t*)0x7fff001fec2d = t276;
    *(uint8_t*)0x7fff001fec2c = t277;
    *(uint8_t*)0x7fff001fec2b = t278;
    *(uint8_t*)0x7fff001fec2a = t279;
    *(uint8_t*)0x7fff001fec29 = t280;
    *(uint64_t*)0x7fff001fec28 = v3055;

    // 0x180f6fe0e: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t281;
    *(uint8_t*)0x7fff001fec16 = t282;
    *(uint8_t*)0x7fff001fec15 = t283;
    *(uint8_t*)0x7fff001fec14 = t284;
    *(uint8_t*)0x7fff001fec13 = t285;
    *(uint8_t*)0x7fff001fec12 = t286;
    *(uint8_t*)0x7fff001fec11 = t287;
    *(uint64_t*)0x7fff001fec10 = v3076;

    // 0x180f6fe20: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t288;
    *(uint8_t*)0x7fff001fec0e = t289;
    *(uint8_t*)0x7fff001fec0d = t290;
    *(uint8_t*)0x7fff001fec0c = t291;
    *(uint8_t*)0x7fff001fec0b = t292;
    *(uint8_t*)0x7fff001fec0a = t293;
    *(uint8_t*)0x7fff001fec09 = t294;
    *(uint64_t*)0x7fff001fec08 = v3097;

    // 0x180f6fe2e: cmp rdx, rdi
    *(bytes<0>*)<sym> = t295;

    // 0x180f6fe31: adc r8d, 0
    *(bytes<0>*)<sym> = t296;

    // 0x180f6fe58: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180f6feb0: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x7e;
    *(uint8_t*)0x7fff001fee1e = 0x86;
    *(uint8_t*)0x7fff001fee1d = 0xcc;
    *(uint8_t*)0x7fff001fee1c = 0x93;
    *(uint8_t*)0x7fff001fee1b = 0x6d;
    *(uint8_t*)0x7fff001fee1a = 0x78;
    *(uint8_t*)0x7fff001fee19 = 0xbe;
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x180f6fed2: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3317;

    // 0x180f6fee3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3339;

    // 0x180f6ff0c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3393;

    // 0x180f6ff20: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x180f6ff46: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3375;

    // 0x180f6ff5c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3502;

    // 0x180f6ffa7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x11;
    *(uint8_t*)0x7fff001fed26 = 0xa4;
    *(uint8_t*)0x7fff001fed25 = 0x50;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0x7c;
    *(uint8_t*)0x7fff001fed22 = 0x68;
    *(uint8_t*)0x7fff001fed21 = 0xc9;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x180f6ffb6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v3592;

    // 0x180f6ffc1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v3605;

    // 0x180f6ffc9: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t304;
    *(uint8_t*)0x7fff001fec66 = t305;
    *(uint8_t*)0x7fff001fec65 = t306;
    *(uint8_t*)0x7fff001fec64 = t307;
    *(uint8_t*)0x7fff001fec63 = t308;
    *(uint8_t*)0x7fff001fec62 = t309;
    *(uint8_t*)0x7fff001fec61 = t310;
    *(uint64_t*)0x7fff001fec60 = v3618;

    // 0x180f6ffd7: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t311;
    *(uint8_t*)0x7fff001fec4e = t312;
    *(uint8_t*)0x7fff001fec4d = t313;
    *(uint8_t*)0x7fff001fec4c = t314;
    *(uint8_t*)0x7fff001fec4b = t315;
    *(uint8_t*)0x7fff001fec4a = t316;
    *(uint8_t*)0x7fff001fec49 = t317;
    *(uint64_t*)0x7fff001fec48 = v3631;

    // 0x180f6ffe5: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t318;
    *(uint8_t*)0x7fff001fec46 = t319;
    *(uint8_t*)0x7fff001fec45 = t320;
    *(uint8_t*)0x7fff001fec44 = t321;
    *(uint8_t*)0x7fff001fec43 = t322;
    *(uint8_t*)0x7fff001fec42 = t323;
    *(uint8_t*)0x7fff001fec41 = t324;
    *(uint64_t*)0x7fff001fec40 = v3644;

    // 0x180f6fff3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t329;
    *(uint8_t*)0x7fff001fedba = t330;
    *(uint8_t*)0x7fff001fedb9 = t331;
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x180f6fffe: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t332;
    *(uint8_t*)0x7fff001fed7e = t333;
    *(uint8_t*)0x7fff001fed7d = t334;
    *(uint8_t*)0x7fff001fed7c = t335;
    *(uint8_t*)0x7fff001fed7b = t336;
    *(uint8_t*)0x7fff001fed7a = t337;
    *(uint8_t*)0x7fff001fed79 = t338;
    *(uint64_t*)0x7fff001fed78 = v3670;

    // 0x180f7000c: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3683;

    // 0x180f7001a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3696;

    // 0x180f70028: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3709;

    // 0x180f70036: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3722;

    // 0x180f70048: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x5d1b6616407313fc;

    // 0x180f7004d: mov word ptr [r14 + r8], r15w
    *(uint16_t*)0x7fff001fed10 = 0xec04;

    // 0x180f70068: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f7006e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3798;

    // 0x180f7008e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3815;

    // 0x180f700a6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3855;

    // 0x180f700cb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfe8a7739f603d0c8;

    // 0x180f70140: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3917;

    // 0x180f7014a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t339;
    *(uint8_t*)0x7fff001fedee = t340;
    *(uint8_t*)0x7fff001feded = t341;
    *(uint8_t*)0x7fff001fedec = t342;
    *(uint8_t*)0x7fff001fedeb = t343;
    *(uint8_t*)0x7fff001fedea = t344;
    *(uint8_t*)0x7fff001fede9 = t345;
    *(uint64_t*)0x7fff001fede8 = v3590;

    // 0x180f70158: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = t346;
    *(uint8_t*)0x7fff001fed16 = t347;
    *(uint8_t*)0x7fff001fed15 = t348;
    *(uint8_t*)0x7fff001fed14 = t349;
    *(uint8_t*)0x7fff001fed13 = t350;
    *(uint8_t*)0x7fff001fed12 = t351;
    *(uint8_t*)0x7fff001fed11 = t352;
    *(uint64_t*)0x7fff001fed10 = v4052;

    // 0x180f70198: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xcaedb4b1abaf7;

    // 0x180f7019b: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180f701ab: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xcaedb4b1abaf8;

    // 0x180f70205: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4180;

    // 0x180f702d1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4467;

    // 0x180f702f5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4513;

    // 0x180f7037f: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xe;
    *(uint8_t*)0x7fff001fec5e = 0x7d;
    *(uint8_t*)0x7fff001fec5d = 0xc9;
    *(uint8_t*)0x7fff001fec5c = 0xdf;
    *(uint8_t*)0x7fff001fec5b = 0xc6;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0x5;
    *(uint64_t*)0x7fff001fec58 = v4677;

    // 0x180f703a1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t353;
    *(uint8_t*)0x7fff001fed4e = t354;
    *(uint8_t*)0x7fff001fed4d = t355;
    *(uint8_t*)0x7fff001fed4c = t356;
    *(uint8_t*)0x7fff001fed4b = t357;
    *(uint8_t*)0x7fff001fed4a = t358;
    *(uint8_t*)0x7fff001fed49 = t359;
    *(uint64_t*)0x7fff001fed48 = v4723;

    // 0x180f703ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t360;
    *(uint8_t*)0x7fff001fed66 = t361;
    *(uint8_t*)0x7fff001fed65 = t362;
    *(uint8_t*)0x7fff001fed64 = t363;
    *(uint8_t*)0x7fff001fed63 = t364;
    *(uint8_t*)0x7fff001fed62 = t365;
    *(uint8_t*)0x7fff001fed61 = t366;
    *(uint64_t*)0x7fff001fed60 = v4807;

    // 0x180f70411: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0xf0;
    *(uint8_t*)0x7fff001fec7e = 0x82;
    *(uint8_t*)0x7fff001fec7d = 0xed;
    *(uint8_t*)0x7fff001fec7c = 0x3e;
    *(uint8_t*)0x7fff001fec7b = 0x7;
    *(uint8_t*)0x7fff001fec7a = 0xa4;
    *(uint8_t*)0x7fff001fec79 = 0x90;
    *(uint64_t*)0x7fff001fec78 = v4834;

    // 0x180f70440: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t367;
    *(uint8_t*)0x7fff001fed76 = t368;
    *(uint8_t*)0x7fff001fed75 = t369;
    *(uint8_t*)0x7fff001fed74 = t370;
    *(uint8_t*)0x7fff001fed73 = t371;
    *(uint8_t*)0x7fff001fed72 = t372;
    *(uint8_t*)0x7fff001fed71 = t373;
    *(uint64_t*)0x7fff001fed70 = v4895;

    // 0x180f70452: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4926;

    // 0x180f704a7: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v5000;

    // 0x180f704b5: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t374;
    *(uint8_t*)0x7fff001fecd6 = t375;
    *(uint8_t*)0x7fff001fecd5 = t376;
    *(uint8_t*)0x7fff001fecd4 = t377;
    *(uint8_t*)0x7fff001fecd3 = t378;
    *(uint8_t*)0x7fff001fecd2 = t379;
    *(uint8_t*)0x7fff001fecd1 = t380;
    *(uint64_t*)0x7fff001fecd0 = v5020;

    // 0x180f704cd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t381;
    *(uint8_t*)0x7fff001fedc6 = t382;
    *(uint8_t*)0x7fff001fedc5 = t383;
    *(uint8_t*)0x7fff001fedc4 = t384;
    *(uint8_t*)0x7fff001fedc3 = t385;
    *(uint8_t*)0x7fff001fedc2 = t386;
    *(uint8_t*)0x7fff001fedc1 = t387;
    *(uint64_t*)0x7fff001fedc0 = v5049;

    // 0x180f704d4: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t388;
    *(uint8_t*)0x7fff001fecde = t389;
    *(uint8_t*)0x7fff001fecdd = t390;
    *(uint8_t*)0x7fff001fecdc = t391;
    *(uint8_t*)0x7fff001fecdb = t392;
    *(uint8_t*)0x7fff001fecda = t393;
    *(uint8_t*)0x7fff001fecd9 = t394;
    *(uint64_t*)0x7fff001fecd8 = v5064;

    // 0x180f704e1: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t395;
    *(uint8_t*)0x7fff001fece6 = t396;
    *(uint8_t*)0x7fff001fece5 = t397;
    *(uint8_t*)0x7fff001fece4 = t398;
    *(uint8_t*)0x7fff001fece3 = t399;
    *(uint8_t*)0x7fff001fece2 = t400;
    *(uint8_t*)0x7fff001fece1 = t401;
    *(uint64_t*)0x7fff001fece0 = v5083;

    // 0x180f70504: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t402;
    *(uint8_t*)0x7fff001fec86 = t403;
    *(uint8_t*)0x7fff001fec85 = t404;
    *(uint8_t*)0x7fff001fec84 = t405;
    *(uint8_t*)0x7fff001fec83 = t406;
    *(uint8_t*)0x7fff001fec82 = t407;
    *(uint8_t*)0x7fff001fec81 = t408;
    *(uint64_t*)0x7fff001fec80 = v5120;

    // 0x180f70511: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t409;
    *(uint8_t*)0x7fff001fec96 = t410;
    *(uint8_t*)0x7fff001fec95 = t411;
    *(uint8_t*)0x7fff001fec94 = t412;
    *(uint8_t*)0x7fff001fec93 = t413;
    *(uint8_t*)0x7fff001fec92 = t414;
    *(uint8_t*)0x7fff001fec91 = t415;
    *(uint64_t*)0x7fff001fec90 = v5137;

    // 0x180f7051b: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t416;
    *(uint8_t*)0x7fff001fec8e = t417;
    *(uint8_t*)0x7fff001fec8d = t418;
    *(uint8_t*)0x7fff001fec8c = t419;
    *(uint8_t*)0x7fff001fec8b = t420;
    *(uint8_t*)0x7fff001fec8a = t421;
    *(uint8_t*)0x7fff001fec89 = t422;
    *(uint64_t*)0x7fff001fec88 = v5156;

    // 0x180f70525: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t423;
    *(uint8_t*)0x7fff001fecce = t424;
    *(uint8_t*)0x7fff001feccd = t425;
    *(uint8_t*)0x7fff001feccc = t426;
    *(uint8_t*)0x7fff001feccb = t427;
    *(uint8_t*)0x7fff001fecca = t428;
    *(uint8_t*)0x7fff001fecc9 = t429;
    *(uint64_t*)0x7fff001fecc8 = v5175;

    // 0x180f7052f: mov qword ptr [rbp - 0x1c8], r13
    *(uint8_t*)0x7fff001fec6f = t430;
    *(uint8_t*)0x7fff001fec6e = t431;
    *(uint8_t*)0x7fff001fec6d = t432;
    *(uint8_t*)0x7fff001fec6c = t433;
    *(uint8_t*)0x7fff001fec6b = t434;
    *(uint8_t*)0x7fff001fec6a = t435;
    *(uint8_t*)0x7fff001fec69 = t436;
    *(uint64_t*)0x7fff001fec68 = v5194;

    // 0x180f7056c: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x40;

    // 0x180f70584: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f705e2: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x180f70643: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3fa4fbfc;

    // 0x180f7068e: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = t437;
    *(uint8_t*)0x7fff001fed16 = t438;
    *(uint8_t*)0x7fff001fed15 = t439;
    *(uint8_t*)0x7fff001fed14 = t440;
    *(uint8_t*)0x7fff001fed13 = t441;
    *(uint8_t*)0x7fff001fed12 = t442;
    *(uint8_t*)0x7fff001fed11 = t443;
    *(uint64_t*)0x7fff001fed10 = v5656;

    // 0x180f706ed: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5753;

    // 0x180f70711: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5797;

    // 0x180f70762: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x3c;
    *(uint8_t*)0x7fff001fec76 = 0xee;
    *(uint8_t*)0x7fff001fec75 = 0x6a;
    *(uint8_t*)0x7fff001fec74 = 0xac;
    *(uint8_t*)0x7fff001fec73 = 0xab;
    *(uint8_t*)0x7fff001fec72 = 0x95;
    *(uint8_t*)0x7fff001fec71 = 0x41;
    *(uint64_t*)0x7fff001fec70 = v5889;

    // 0x180f707c8: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6013;

    // 0x180f707e8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xee;

    // 0x180f707f3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6061;

    // 0x180f70817: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x688028ff71130e2f;

    // 0x180f70820: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180f70861: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21cb97157861e137;

    // 0x180f7086b: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6203;

    // 0x180f708b7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x187811cdc0c78f10;

    // 0x180f708c1: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180f708f6: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x53;
    *(uint8_t*)0x7fff001fec9e = 0x70;
    *(uint8_t*)0x7fff001fec9d = 0x9d;
    *(uint8_t*)0x7fff001fec9c = 0x84;
    *(uint8_t*)0x7fff001fec9b = 0x86;
    *(uint8_t*)0x7fff001fec9a = 0xc4;
    *(uint8_t*)0x7fff001fec99 = 0xf5;
    *(uint64_t*)0x7fff001fec98 = v6373;

    // 0x180f7091c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6421;

    // 0x180f709a0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6578;

    // 0x180f709b8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0xdf;
    *(uint8_t*)0x7fff001fecfd = 0xa;
    *(uint8_t*)0x7fff001fecfc = 0xf2;
    *(uint8_t*)0x7fff001fecfb = 0x25;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0x8d;
    *(uint64_t*)0x7fff001fecf8 = v6604;

    // 0x180f709c2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180f70a03: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x8;
    *(uint8_t*)0x7fff001fed06 = 0x70;
    *(uint8_t*)0x7fff001fed05 = 0x63;
    *(uint8_t*)0x7fff001fed04 = 0xf7;
    *(uint8_t*)0x7fff001fed03 = 0xf;
    *(uint8_t*)0x7fff001fed02 = 0xc;
    *(uint8_t*)0x7fff001fed01 = 0xfd;
    *(uint64_t*)0x7fff001fed00 = v6695;

    // 0x180f70a10: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6713;

    // 0x180f70a60: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xca;
    *(uint8_t*)0x7fff001fed0e = 0x8d;
    *(uint8_t*)0x7fff001fed0d = 0xf6;
    *(uint8_t*)0x7fff001fed0c = 0xd4;
    *(uint8_t*)0x7fff001fed0b = 0xc5;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v6813;

    // 0x180f70a6a: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180f70a9c: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0xc7;
    *(uint8_t*)0x7fff001fecae = 0x70;
    *(uint8_t*)0x7fff001fecad = 0xa1;
    *(uint8_t*)0x7fff001fecac = 0x70;
    *(uint8_t*)0x7fff001fecab = 0x5e;
    *(uint8_t*)0x7fff001fecaa = 0x96;
    *(uint8_t*)0x7fff001feca9 = 0x9;
    *(uint64_t*)0x7fff001feca8 = v6891;

    // 0x180f70ba4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7198;

    // 0x180f70bd6: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7253;

    // 0x180f70c14: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t444;
    *(uint8_t*)0x7fff001fecc6 = t445;
    *(uint8_t*)0x7fff001fecc5 = t446;
    *(uint8_t*)0x7fff001fecc4 = t447;
    *(uint8_t*)0x7fff001fecc3 = t448;
    *(uint8_t*)0x7fff001fecc2 = t449;
    *(uint8_t*)0x7fff001fecc1 = t450;
    *(uint64_t*)0x7fff001fecc0 = v7337;

    // 0x180f70c48: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7415;

    // 0x180f70ca4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7517;

    // 0x180f70cb2: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7539;

    // 0x180f70cdd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7589;

    // 0x180f70d43: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7693;

    // 0x180f70d59: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xc;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xc;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0x35;
    *(uint8_t*)0x7fff001fed92 = 0x31;
    *(uint8_t*)0x7fff001fed91 = 0x49;
    *(uint64_t*)0x7fff001fed90 = v7708;

    // 0x180f70d67: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0x3e;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v7708;

    // 0x180f70d6a: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v7613;

    // 0x180f70d96: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v7794;

    // 0x180f70e42: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t458;
    *(uint8_t*)0x7fff001feebe = t459;
    *(uint8_t*)0x7fff001feebd = t460;
    *(uint8_t*)0x7fff001feebc = t461;
    *(uint8_t*)0x7fff001feebb = t462;
    *(uint8_t*)0x7fff001feeba = t463;
    *(uint8_t*)0x7fff001feeb9 = t464;
    *(uint64_t*)0x7fff001feeb8 = v7970;

    // 0x180f70eda: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t465;
    *(uint8_t*)0x7fff001feec6 = t466;
    *(uint8_t*)0x7fff001feec5 = t467;
    *(uint8_t*)0x7fff001feec4 = t468;
    *(uint8_t*)0x7fff001feec3 = t469;
    *(uint8_t*)0x7fff001feec2 = t470;
    *(uint8_t*)0x7fff001feec1 = t471;
    *(uint64_t*)0x7fff001feec0 = v8141;

    // 0x180f70f19: mov qword ptr [r10 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t472;
    *(uint8_t*)0x7fff001feee6 = t473;
    *(uint8_t*)0x7fff001feee5 = t474;
    *(uint8_t*)0x7fff001feee4 = t475;
    *(uint8_t*)0x7fff001feee3 = t476;
    *(uint8_t*)0x7fff001feee2 = t477;
    *(uint8_t*)0x7fff001feee1 = t478;
    *(uint64_t*)0x7fff001feee0 = v8217;

    // 0x180f70f31: mov qword ptr [r10 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t479;
    *(uint8_t*)0x7fff001feefe = t480;
    *(uint8_t*)0x7fff001feefd = t481;
    *(uint8_t*)0x7fff001feefc = t482;
    *(uint8_t*)0x7fff001feefb = t483;
    *(uint8_t*)0x7fff001feefa = t484;
    *(uint8_t*)0x7fff001feef9 = t485;
    *(uint64_t*)0x7fff001feef8 = v8250;

    // 0x180f70f93: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8342;

    // 0x180f71003: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v8457;

    // 0x180f71056: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t493;
    *(uint8_t*)0x7fff001fef3e = t494;
    *(uint8_t*)0x7fff001fef3d = t495;
    *(uint8_t*)0x7fff001fef3c = t496;
    *(uint8_t*)0x7fff001fef3b = t497;
    *(uint8_t*)0x7fff001fef3a = t498;
    *(uint8_t*)0x7fff001fef39 = t499;
    *(uint64_t*)0x7fff001fef38 = v8543;

    // 0x180f710ba: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v8655;

    // 0x180f7113a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8784;

    // 0x180f7114c: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t507;
    *(uint8_t*)0x7fff001fef7e = t508;
    *(uint8_t*)0x7fff001fef7d = t509;
    *(uint8_t*)0x7fff001fef7c = t510;
    *(uint8_t*)0x7fff001fef7b = t511;
    *(uint8_t*)0x7fff001fef7a = t512;
    *(uint8_t*)0x7fff001fef79 = t513;
    *(uint64_t*)0x7fff001fef78 = v8726;

    // 0x180f71163: imul edi, dword ptr [rbp - 0xb8], 0x919bfa11
    *(bytes<0>*)<sym> = t514;

    // 0x180f711b8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t515;
    *(uint8_t*)0x7fff001fedfe = t516;
    *(uint8_t*)0x7fff001fedfd = t517;
    *(uint8_t*)0x7fff001fedfc = t518;
    *(uint8_t*)0x7fff001fedfb = t519;
    *(uint8_t*)0x7fff001fedfa = t520;
    *(uint8_t*)0x7fff001fedf9 = t521;
    *(uint64_t*)0x7fff001fedf8 = v8936;

    // 0x180f71218: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8818;

    // 0x180f712c2: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8810;

    // 0x180f7130c: mov qword ptr [rcx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8886;

    // 0x180f71335: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t522;
    *(uint8_t*)0x7fff001fefbe = t523;
    *(uint8_t*)0x7fff001fefbd = t524;
    *(uint8_t*)0x7fff001fefbc = t525;
    *(uint8_t*)0x7fff001fefbb = t526;
    *(uint8_t*)0x7fff001fefba = t527;
    *(uint8_t*)0x7fff001fefb9 = t528;
    *(uint64_t*)0x7fff001fefb8 = v9401;

    // 0x180f7133c: mov qword ptr [rcx + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9393;

    // 0x180f71343: mov qword ptr [rcx + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9385;

    // 0x180f71430: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0x28;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0x42;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0x33;
    *(uint64_t*)0x7fff001fefd8 = v9672;

    // 0x180f71464: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd4;
    *(uint8_t*)0x7fff001fefe6 = 0xaf;
    *(uint8_t*)0x7fff001fefe5 = 0xdd;
    *(uint8_t*)0x7fff001fefe4 = 0x67;
    *(uint8_t*)0x7fff001fefe3 = 0xda;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0x35;
    *(uint64_t*)0x7fff001fefe0 = v9716;

    // 0x180f7148e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xe3;
    *(uint8_t*)0x7fff001fefee = 0x1f;
    *(uint8_t*)0x7fff001fefed = 0x8b;
    *(uint8_t*)0x7fff001fefec = 0xa0;
    *(uint8_t*)0x7fff001fefeb = 0xc6;
    *(uint8_t*)0x7fff001fefea = 0xbd;
    *(uint8_t*)0x7fff001fefe9 = 0x9a;
    *(uint64_t*)0x7fff001fefe8 = v9759;

    // 0x1803e7399: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803e739e;

    // 0x1803e73a6: call qword ptr [rax]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803e73a8;

    // 0x13ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
