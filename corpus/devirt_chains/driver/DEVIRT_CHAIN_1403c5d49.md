# Devirtualized pseudocode — chain driver_1403c5d49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5d49` |
| seed | `0x22397bbc3b12872d` |
| insns_emulated | `3826` |
| expected_insns | `1329` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6094 |
| stmts after lifting | 2667 |
| constant-only writes before fold | 1577 |
| constant-only writes after fold  | 1577 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 892 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258d0
```

## CSE common sub-expressions

```
    t1 = (v2930 ^ v2928)
    t2 = (v2932 * v2928)
    t3 = (v2943 >> 0x3c)
    t4 = (v2952 >> 0x20)
    t5 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
    t6 = (v2961 ^ v2939)
    t7 = (v2976 * v2928)
    t8 = (v2989 ^ v2987)
    t9 = (v2991 * v2987)
   t10 = (v3002 >> 0x3c)
   t11 = (v3011 >> 0x20)
   t12 = (v3013 >> (zext<64>(extract<7:0>(v3004)) & 0x3f))
   t13 = (v3020 ^ v2998)
   t14 = (v3027 * v2987)
   t15 = (v3034 ^ v2983)
   t16 = (v3045 + v3038)
   t17 = (v3057 ^ v3055)
   t18 = (v3059 * v3055)
   t19 = (v3070 >> 0x3c)
   t20 = (v3079 >> 0x20)
   t21 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t22 = (v3088 ^ v3066)
   t23 = (v3095 * v3055)
   t24 = (v3102 ^ v2983)
   t25 = (v3115 ^ v3113)
   t26 = (v3117 * v3113)
   t27 = (v3128 >> 0x3c)
   t28 = (v3137 >> 0x20)
   t29 = (v3139 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
   t30 = (v3153 ^ v3106)
   t31 = (v3146 ^ v3124)
   t32 = (v3162 * v3113)
   t33 = (v3169 ^ v2983)
   t34 = (v3180 ^ v3173)
   t35 = (v3182 | v3155)
   t36 = concat(0x0, ((v3218 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3222)
   t38 = (v3224 * v3222)
   t39 = (v3235 >> 0x3c)
   t40 = (v3244 >> 0x20)
   t41 = (v3246 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t42 = (v3253 ^ v3231)
   t43 = (v3260 * v3222)
   t44 = (v3267 ^ v2983)
   t45 = concat(0x0, ((v3286 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3316)
   t47 = (v3317 * v3047)
   t48 = (v3339 + v3324)
   t49 = (v3535 & v3533)
   t50 = (0x58 + v3418)
   t51 = (v3544 & v3533)
   t52 = (v3553 >> 0x24)
   t53 = zext<?>(v3583)
   t54 = zext<?>(v3586)
   t55 = (v3587 << 0x24)
   t56 = (v3546 - v2873)
   t57 = (v3602 + v3595)
   t58 = (0x48 + v3555)
   t59 = (v3685 & v3533)
   t60 = zext<?>(v3704)
   t61 = zext<?>(v3707)
   t62 = (v3708 << 0x24)
   t63 = (v3716 | v3687)
   t64 = (v3991 - v3763)
   t65 = (v3763 - v4211)
   t66 = (v4213 - v3681)
   t67 = (v4221 + v4207)
   t68 = (0x38 + v4820)
   t69 = (v4822 & v4824)
   t70 = zext<?>(v4841)
   t71 = zext<?>(v4844)
   t72 = (v4845 << 0x24)
   t73 = (v4853 | v4826)
   t74 = (v4869 - v4860)
   t75 = (v4860 - v4713)
   t76 = (v4891 + v4881)
   t77 = (v4895 - v4816)
   t78 = (0x40 + v4820)
   t79 = (v4932 & v4824)
   t80 = zext<?>(v4949)
   t81 = (v4950 << 0x24)
   t82 = (v4958 | v4934)
   t83 = (v4972 - v4965)
   t84 = (v4965 - v4879)
   t85 = (v4992 + v4984)
   t86 = -(v6504)
   t87 = (v6525 - v6502)
   t88 = (v6527 + 0x8b061)
   t89 = (v6506 - v6545)
   t90 = (v6557 + v6549)
   t91 = (v6888 - v6535)
   t92 = (v6914 - v6545)
   t93 = (v6932 + v6924)
   t94 = (v6946 ^ v6942)
   t95 = (v6948 * v6942)
   t96 = (v6959 >> 0x3c)
   t97 = (v6968 >> 0x20)
   t98 = (v6970 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
   t99 = (v6986 ^ v6984)
  t100 = (v6988 * v6984)
  t101 = (v6999 >> 0x3c)
  t102 = (v7008 >> 0x20)
  t103 = (v7010 >> (zext<64>(extract<7:0>(v7001)) & 0x3f))
  t104 = (v6977 ^ v6955)
  t105 = (v7024 * v6942)
  t106 = (v7017 ^ v6995)
  t107 = (v7035 * v6984)
  t108 = (v7042 ^ v7031)
  t109 = (v7053 ^ v7046)
  t110 = (v7064 ^ v7062)
  t111 = (v7066 * v7062)
  t112 = (v7077 >> 0x3c)
  t113 = (v7086 >> 0x20)
  t114 = (v7088 >> (zext<64>(extract<7:0>(v7079)) & 0x3f))
  t115 = (v7095 ^ v7073)
  t116 = (v7102 * v7062)
  t117 = (v7109 ^ v7031)
  t118 = (v7120 ^ v7113)
  t119 = (v7131 ^ v7129)
  t120 = (v7133 * v7129)
  t121 = (v7144 >> 0x3c)
  t122 = (v7153 >> 0x20)
  t123 = (v7155 >> (zext<64>(extract<7:0>(v7146)) & 0x3f))
  t124 = (v7122 | v7055)
  t125 = (v7162 ^ v7140)
  t126 = (v7176 * v7129)
  t127 = (v7183 ^ v7031)
  t128 = (v7194 ^ v7187)
  t129 = (v7196 | v7169)
  t130 = concat(0x0, ((v7225 == 0) ? 0x1 : 0x0))
  t131 = (v7291 + v7283)
  t132 = (v7313 + v7305)
  t133 = (v7339 + v7331)
  t134 = (v6545 + v3341)
  t135 = (v7389 + v7381)
  t136 = (v7426 * v7428)
  t137 = (v7436 * v7434)
  t138 = (v7442 * v7428)
  t139 = (v7430 + v7491)
  t140 = (v7449 - v7491)
  t141 = (v7511 - v7491)
  t142 = (v7631 * v7633)
  t143 = (v7641 * v7639)
  t144 = (v7647 * v7633)
  t145 = (v7643 + v3472)
  t146 = (v7635 + v7666)
  t147 = (v7654 - v7666)
  t148 = -(v6944)
  t149 = (v8582 * v8584)
  t150 = (v8584 - v8590)
  t151 = (v8613 * v8615)
  t152 = (v8586 - v8590)
  t153 = (v8967 * v8963)
  t154 = (v8969 - v8985)
  t155 = (v8989 + v8940)
  t156 = (v9108 * v8965)
  t157 = (v9114 * v8965)
  t158 = (v9110 + v8985)
  t159 = (v9121 - v8985)
  t160 = (v9214 - v3324)
  t161 = (v9240 + v9232)
  t162 = (v9274 + v9266)
  t163 = (v9298 + v9296)
  t164 = (v9332 + v9324)
  t165 = (v9523 + v7407)
  t166 = (v9539 + v9531)
  t167 = (v9715 * v9713)
  t168 = (v9721 >> 0x20)
  t169 = (v9730 >> 0x3c)
  t170 = (v9723 >> (zext<64>(extract<7:0>(v9732)) & 0x3f))
  t171 = (v9739 ^ v9717)
  t172 = (v9748 * v9713)
  t173 = (v9755 ^ v9709)
  t174 = (v9711 << 0x30)
  t175 = (v9780 * v9759)
  t176 = -(v9782)
  t177 = (v9798 * v9759)
  t178 = (v9804 ^ v9709)
  t179 = (v9806 ^ v9800)
  t180 = (v9820 * v9759)
  t181 = (v9826 - v9822)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = (v3271 - v3278)
  t267 = extract<63:56>(v3299)
  t268 = extract<55:48>(v3299)
  t269 = extract<47:40>(v3299)
  t270 = extract<39:32>(v3299)
  t271 = extract<31:24>(v3299)
  t272 = extract<23:16>(v3299)
  t273 = extract<15:8>(v3299)
  t274 = (extract<31:0>(v3314) & extract<31:0>(v3220))
  t275 = extract<63:56>(v3324)
  t276 = extract<55:48>(v3324)
  t277 = extract<47:40>(v3324)
  t278 = extract<39:32>(v3324)
  t279 = extract<31:24>(v3324)
  t280 = extract<23:16>(v3324)
  t281 = extract<15:8>(v3324)
  t282 = extract<63:56>(v3341)
  t283 = extract<55:48>(v3341)
  t284 = extract<47:40>(v3341)
  t285 = extract<39:32>(v3341)
  t286 = extract<31:24>(v3341)
  t287 = extract<23:16>(v3341)
  t288 = extract<15:8>(v3341)
  t289 = extract<63:56>(v3392)
  t290 = extract<55:48>(v3392)
  t291 = extract<47:40>(v3392)
  t292 = extract<39:32>(v3392)
  t293 = extract<31:24>(v3392)
  t294 = extract<23:16>(v3392)
  t295 = extract<15:8>(v3392)
  t296 = extract<63:56>(v3420)
  t297 = extract<55:48>(v3420)
  t298 = extract<47:40>(v3420)
  t299 = extract<39:32>(v3420)
  t300 = extract<31:24>(v3420)
  t301 = extract<23:16>(v3420)
  t302 = extract<15:8>(v3420)
  t303 = extract<63:56>(v3446)
  t304 = extract<55:48>(v3446)
  t305 = extract<47:40>(v3446)
  t306 = extract<39:32>(v3446)
  t307 = extract<31:24>(v3446)
  t308 = extract<23:16>(v3446)
  t309 = extract<15:8>(v3446)
  t310 = extract<63:56>(v3472)
  t311 = extract<55:48>(v3472)
  t312 = extract<47:40>(v3472)
  t313 = extract<39:32>(v3472)
  t314 = extract<31:24>(v3472)
  t315 = extract<23:16>(v3472)
  t316 = extract<15:8>(v3472)
  t317 = extract<63:56>(v3485)
  t318 = extract<55:48>(v3485)
  t319 = extract<47:40>(v3485)
  t320 = extract<39:32>(v3485)
  t321 = extract<31:24>(v3485)
  t322 = extract<23:16>(v3485)
  t323 = extract<15:8>(v3485)
  t324 = extract<63:56>(v3498)
  t325 = extract<55:48>(v3498)
  t326 = extract<47:40>(v3498)
  t327 = extract<39:32>(v3498)
  t328 = extract<31:24>(v3498)
  t329 = extract<23:16>(v3498)
  t330 = extract<15:8>(v3498)
  t331 = extract<63:56>(v3511)
  t332 = extract<55:48>(v3511)
  t333 = extract<47:40>(v3511)
  t334 = extract<39:32>(v3511)
  t335 = extract<31:24>(v3511)
  t336 = extract<23:16>(v3511)
  t337 = extract<15:8>(v3511)
  t338 = extract<63:56>(v3418)
  t339 = extract<55:48>(v3418)
  t340 = extract<47:40>(v3418)
  t341 = extract<39:32>(v3418)
  t342 = extract<31:24>(v3418)
  t343 = extract<23:16>(v3418)
  t344 = extract<15:8>(v3418)
  t345 = (v3546 - v3537)
  t346 = extract<31:0>(v3568)
  t347 = (v3583 + zext<?>(v3577))
  t348 = (v3687 - v3537)
  t349 = (v3704 + zext<?>(v3696))
  t350 = (v4826 - 0x38)
  t351 = (v4841 + zext<?>(v4835))
  t352 = (v4934 - 0x40)
  t353 = (extract<31:0>(v3568) + zext<?>(v4943))
  t354 = extract<63:56>(v6506)
  t355 = extract<55:48>(v6506)
  t356 = extract<47:40>(v6506)
  t357 = extract<39:32>(v6506)
  t358 = extract<31:24>(v6506)
  t359 = extract<23:16>(v6506)
  t360 = extract<15:8>(v6506)
  t361 = extract<63:56>(v6895)
  t362 = extract<55:48>(v6895)
  t363 = extract<47:40>(v6895)
  t364 = extract<39:32>(v6895)
  t365 = extract<31:24>(v6895)
  t366 = extract<23:16>(v6895)
  t367 = extract<15:8>(v6895)
  t368 = extract<63:56>(v7407)
  t369 = extract<55:48>(v7407)
  t370 = extract<47:40>(v7407)
  t371 = extract<39:32>(v7407)
  t372 = extract<31:24>(v7407)
  t373 = extract<23:16>(v7407)
  t374 = extract<15:8>(v7407)
  t375 = extract<63:56>(v7732)
  t376 = extract<55:48>(v7732)
  t377 = extract<47:40>(v7732)
  t378 = extract<39:32>(v7732)
  t379 = extract<31:24>(v7732)
  t380 = extract<23:16>(v7732)
  t381 = extract<15:8>(v7732)
  t382 = extract<63:56>(v7936)
  t383 = extract<55:48>(v7936)
  t384 = extract<47:40>(v7936)
  t385 = extract<39:32>(v7936)
  t386 = extract<31:24>(v7936)
  t387 = extract<23:16>(v7936)
  t388 = extract<15:8>(v7936)
  t389 = extract<63:56>(v8781)
  t390 = extract<55:48>(v8781)
  t391 = extract<47:40>(v8781)
  t392 = extract<39:32>(v8781)
  t393 = extract<31:24>(v8781)
  t394 = extract<23:16>(v8781)
  t395 = extract<15:8>(v8781)
  t396 = extract<63:56>(v7623)
  t397 = extract<55:48>(v7623)
  t398 = extract<47:40>(v7623)
  t399 = extract<39:32>(v7623)
  t400 = extract<31:24>(v7623)
  t401 = extract<23:16>(v7623)
  t402 = extract<15:8>(v7623)
  t403 = extract<63:56>(v8805)
  t404 = extract<55:48>(v8805)
  t405 = extract<47:40>(v8805)
  t406 = extract<39:32>(v8805)
  t407 = extract<31:24>(v8805)
  t408 = extract<23:16>(v8805)
  t409 = extract<15:8>(v8805)
  t410 = extract<63:56>(v8829)
  t411 = extract<55:48>(v8829)
  t412 = extract<47:40>(v8829)
  t413 = extract<39:32>(v8829)
  t414 = extract<31:24>(v8829)
  t415 = extract<23:16>(v8829)
  t416 = extract<15:8>(v8829)
  t417 = extract<63:56>(v8091)
  t418 = extract<55:48>(v8091)
  t419 = extract<47:40>(v8091)
  t420 = extract<39:32>(v8091)
  t421 = extract<31:24>(v8091)
  t422 = extract<23:16>(v8091)
  t423 = extract<15:8>(v8091)
  t424 = extract<63:56>(v8625)
  t425 = extract<55:48>(v8625)
  t426 = extract<47:40>(v8625)
  t427 = extract<39:32>(v8625)
  t428 = extract<31:24>(v8625)
  t429 = extract<23:16>(v8625)
  t430 = extract<15:8>(v8625)
  t431 = extract<63:56>(v8661)
  t432 = extract<55:48>(v8661)
  t433 = extract<47:40>(v8661)
  t434 = extract<39:32>(v8661)
  t435 = extract<31:24>(v8661)
  t436 = extract<23:16>(v8661)
  t437 = extract<15:8>(v8661)
  t438 = extract<63:56>(v9195)
  t439 = extract<55:48>(v9195)
  t440 = extract<47:40>(v9195)
  t441 = extract<39:32>(v9195)
  t442 = extract<31:24>(v9195)
  t443 = extract<23:16>(v9195)
  t444 = extract<15:8>(v9195)
  t445 = extract<63:56>(v9346)
  t446 = extract<55:48>(v9346)
  t447 = extract<47:40>(v9346)
  t448 = extract<39:32>(v9346)
  t449 = extract<31:24>(v9346)
  t450 = extract<23:16>(v9346)
  t451 = extract<15:8>(v9346)
  t452 = extract<63:56>(v9587)
  t453 = extract<55:48>(v9587)
  t454 = extract<47:40>(v9587)
  t455 = extract<39:32>(v9587)
  t456 = extract<31:24>(v9587)
  t457 = extract<23:16>(v9587)
  t458 = extract<15:8>(v9587)
  t459 = extract<63:56>(v9595)
  t460 = extract<55:48>(v9595)
  t461 = extract<47:40>(v9595)
  t462 = extract<39:32>(v9595)
  t463 = extract<31:24>(v9595)
  t464 = extract<23:16>(v9595)
  t465 = extract<15:8>(v9595)
  t466 = extract<63:56>(v9627)
  t467 = extract<55:48>(v9627)
  t468 = extract<47:40>(v9627)
  t469 = extract<39:32>(v9627)
  t470 = extract<31:24>(v9627)
  t471 = extract<23:16>(v9627)
  t472 = extract<15:8>(v9627)
  t473 = extract<7:0>(v9773)
  t474 = (0x2 * extract<7:0>(v9773))
  t475 = (0x3 * extract<7:0>(v9773))
  t476 = (0x4 * extract<7:0>(v9773))
  t477 = (0x5 * extract<7:0>(v9773))
  t478 = (0x6 * extract<7:0>(v9773))
  t479 = (0x7 * extract<7:0>(v9773))
  t480 = (0x8 * extract<7:0>(v9773))
  t481 = (0x9 * extract<7:0>(v9773))
  t482 = (0xa * extract<7:0>(v9773))
  t483 = (0xb * extract<7:0>(v9773))
  t484 = (0xc * extract<7:0>(v9773))
  t485 = (0xd * extract<7:0>(v9773))
  t486 = (0xe * extract<7:0>(v9773))
  t487 = (0xf * extract<7:0>(v9773))
  t488 = (0x10 * extract<7:0>(v9773))
  t489 = (0x11 * extract<7:0>(v9773))
  t490 = (0x12 * extract<7:0>(v9773))
  t491 = (0x13 * extract<7:0>(v9773))
  t492 = (0x14 * extract<7:0>(v9773))
  t493 = (0x15 * extract<7:0>(v9773))
  t494 = (0x16 * extract<7:0>(v9773))
  t495 = (0x17 * extract<7:0>(v9773))
  t496 = (0x18 * extract<7:0>(v9773))
  t497 = (0x19 * extract<7:0>(v9773))
  t498 = (0x1a * extract<7:0>(v9773))
  t499 = (0x1b * extract<7:0>(v9773))
  t500 = (0x1c * extract<7:0>(v9773))
  t501 = (0x1d * extract<7:0>(v9773))
  t502 = (0x1e * extract<7:0>(v9773))
  t503 = (0x1f * extract<7:0>(v9773))
  t504 = (0x20 * extract<7:0>(v9773))
  t505 = (0x21 * extract<7:0>(v9773))
  t506 = (0x22 * extract<7:0>(v9773))
  t507 = (0x23 * extract<7:0>(v9773))
  t508 = (0x24 * extract<7:0>(v9773))
  t509 = (0x25 * extract<7:0>(v9773))
  t510 = (0x26 * extract<7:0>(v9773))
  t511 = (0x27 * extract<7:0>(v9773))
  t512 = (0x28 * extract<7:0>(v9773))
  t513 = (0x29 * extract<7:0>(v9773))
  t514 = (0x2a * extract<7:0>(v9773))
  t515 = (0x2b * extract<7:0>(v9773))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b6c05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414ddde4: mov rbp, rsp
    rbp = v2770;

    // 0x1414dddee: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414dddf6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1414dddfe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1414dde40: mov r8, rsi
    r8 = v2854;

    // 0x1414dde4e: mov rcx, rsi
    rcx = v2869;

    // 0x1414dde51: mov r13, rsi
    r13 = v2869;

    // 0x1414dde54: mov rsi, rdi
    rsi = v2792;

    // 0x1414dde6a: imul rdi, r8
    rdi = v2895;

    // 0x1414dde71: mov r14, rsi
    r14 = v2875;

    // 0x1414dde82: mov r9, rdx
    r9 = v2794;

    // 0x1414dde85: xor r9, r8
    r9 = t1;

    // 0x1414dde88: imul r9, r8
    r9 = t2;

    // 0x1414dde8c: mov rcx, r9
    rcx = v2939;

    // 0x1414dde8f: shr rcx, 0x3c
    rcx = t3;

    // 0x1414dde93: mov rsi, r9
    rsi = v2939;

    // 0x1414dde96: shr rsi, 0x20
    rsi = t4;

    // 0x1414dde9a: shr rsi, cl
    rsi = t5;

    // 0x1414ddea0: xor rsi, r9
    rsi = t6;

    // 0x1414ddea3: imul rsi, r8
    rsi = t7;

    // 0x1414ddeb1: mov r8, rdx
    r8 = v2794;

    // 0x1414ddeb4: xor r8, rdi
    r8 = t8;

    // 0x1414ddeb7: imul r8, rdi
    r8 = t9;

    // 0x1414ddebb: mov rcx, r8
    rcx = v2998;

    // 0x1414ddebe: shr rcx, 0x3c
    rcx = t10;

    // 0x1414ddec2: mov r9, r8
    r9 = v2998;

    // 0x1414ddec5: shr r9, 0x20
    r9 = t11;

    // 0x1414ddec9: shr r9, cl
    r9 = t12;

    // 0x1414ddecc: xor r9, r8
    r9 = t13;

    // 0x1414ddecf: imul r9, rdi
    r9 = t14;

    // 0x1414dded3: xor r9, rsi
    r9 = t15;

    // 0x1414ddee0: add rdi, r9
    rdi = t16;

    // 0x1414ddeed: mov r10, rdx
    r10 = v2794;

    // 0x1414ddef0: xor r10, r9
    r10 = t17;

    // 0x1414ddef3: imul r10, r9
    r10 = t18;

    // 0x1414ddef7: mov rcx, r10
    rcx = v3066;

    // 0x1414ddefa: shr rcx, 0x3c
    rcx = t19;

    // 0x1414ddefe: mov r8, r10
    r8 = v3066;

    // 0x1414ddf01: shr r8, 0x20
    r8 = t20;

    // 0x1414ddf05: shr r8, cl
    r8 = t21;

    // 0x1414ddf08: xor r8, r10
    r8 = t22;

    // 0x1414ddf0b: imul r8, r9
    r8 = t23;

    // 0x1414ddf0f: xor r8, rsi
    r8 = t24;

    // 0x1414ddf1c: mov r10, rdx
    r10 = v2794;

    // 0x1414ddf1f: xor r10, r9
    r10 = t25;

    // 0x1414ddf22: imul r10, r9
    r10 = t26;

    // 0x1414ddf26: mov rcx, r10
    rcx = v3124;

    // 0x1414ddf29: shr rcx, 0x3c
    rcx = t27;

    // 0x1414ddf2d: mov r11, r10
    r11 = v3124;

    // 0x1414ddf30: shr r11, 0x20
    r11 = t28;

    // 0x1414ddf34: shr r11, cl
    r11 = t29;

    // 0x1414ddf41: xor rcx, r8
    rcx = t30;

    // 0x1414ddf44: xor r11, r10
    r11 = t31;

    // 0x1414ddf47: imul r11, r9
    r11 = t32;

    // 0x1414ddf4b: xor r11, rsi
    r11 = t33;

    // 0x1414ddf58: xor r9, r11
    r9 = t34;

    // 0x1414ddf6d: or r9, rcx
    r9 = t35;

    // 0x1414ddf70: sete r8b
    r8 = t36;

    // 0x1414ddf7e: xor rdx, r9
    rdx = t37;

    // 0x1414ddf81: imul rdx, r9
    rdx = t38;

    // 0x1414ddf85: mov rcx, rdx
    rcx = v3231;

    // 0x1414ddf88: shr rcx, 0x3c
    rcx = t39;

    // 0x1414ddf8c: mov r10, rdx
    r10 = v3231;

    // 0x1414ddf8f: shr r10, 0x20
    r10 = t40;

    // 0x1414ddf93: shr r10, cl
    r10 = t41;

    // 0x1414ddf96: xor r10, rdx
    r10 = t42;

    // 0x1414ddf99: imul r10, r9
    r10 = t43;

    // 0x1414ddf9d: xor r10, rsi
    r10 = t44;

    // 0x1414ddfb4: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1414ddfc2: sete dl
    rdx = t45;

    // 0x1414ddfc5: and edx, r8d
    rdx = t46;

    // 0x1414ddfc8: imul rdx, rdi
    rdx = t47;

    // 0x1414ddfd3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1414ddfd7: add rcx, rdx
    rcx = t48;

    // 0x1414ddff7: mov r8, rdx
    r8 = v3388;

    // 0x1414ddffa: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414de00c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1414de011: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1414de020: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1414de02c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414de03b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1414de04a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1414de059: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1414de068: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1414de077: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1414de09d: mov rax, rdx
    rax = v3418;

    // 0x1414de0a0: and rax, rsi
    rax = t49;

    // 0x1414de0a3: lea rcx, [rdx + 0x58]
    rcx = t50;

    // 0x1414de0a7: and rcx, rsi
    rcx = t51;

    // 0x1414de0aa: mov rdi, rdx
    rdi = v3418;

    // 0x1414de0ad: mov r9, rdx
    r9 = v3418;

    // 0x1414de0b4: shr rdi, 0x24
    rdi = t52;

    // 0x1414de0bb: mov edx, edi
    rdx = t53;

    // 0x1414de0bd: adc edx, 0
    rdx = t54;

    // 0x1414de0c0: shl rdx, 0x24
    rdx = t55;

    // 0x1414de0c4: sub rcx, r13
    rcx = t56;

    // 0x1414de0c7: add rcx, rdx
    rcx = t57;

    // 0x1414de0f2: mov r12, r8
    r12 = v3390;

    // 0x1414de0f9: imul r14, qword ptr [rbp - 0x20]
    r14 = v3656;

    // 0x1414de0fe: lea rdx, [r9 + 0x48]
    rdx = t58;

    // 0x1414de102: and rdx, rsi
    rdx = t59;

    // 0x1414de10d: mov r8d, edi
    r8 = t60;

    // 0x1414de110: adc r8d, 0
    r8 = t61;

    // 0x1414de114: shl r8, 0x24
    r8 = t62;

    // 0x1414de122: mov r10, rsi
    r10 = v3702;

    // 0x1414de12c: mov rcx, r10
    rcx = v3734;

    // 0x1414de133: mov rax, r10
    rax = v3734;

    // 0x1414de13d: or r8, rdx
    r8 = t63;

    // 0x1414de151: mov r10, rsi
    r10 = v3702;

    // 0x1414de15b: mov rcx, r10
    rcx = v3792;

    // 0x1414de162: mov rdx, r10
    rdx = v3792;

    // 0x1414de18d: mov r11, rsi
    r11 = v3702;

    // 0x1414de197: mov rcx, r11
    rcx = v3859;

    // 0x1414de19e: mov rax, r11
    rax = v3859;

    // 0x1414de1bc: mov r11, rsi
    r11 = v3702;

    // 0x1414de1c6: mov rcx, r11
    rcx = v3917;

    // 0x1414de1cd: mov rbx, r11
    rbx = v3917;

    // 0x1414de205: mov rcx, r13
    rcx = v3989;

    // 0x1414de208: sub rcx, r8
    rcx = t64;

    // 0x1414de27e: imul rcx, rax
    rcx = v3993;

    // 0x1414de289: sub r8, rdx
    r8 = t65;

    // 0x1414de28c: sub r8, r14
    r8 = t66;

    // 0x1414de28f: add r8, rcx
    r8 = t67;

    // 0x1414de296: mov r14, rdx
    r14 = v4211;

    // 0x1414de2ab: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2796;

    // 0x1414de2b2: mov r12, r13
    r12 = v3989;

    // 0x1414de2b5: mov r13, qword ptr [rbp - 0x80]
    r13 = v3433;

    // 0x1414de2bc: mov rax, r12
    rax = v4262;

    // 0x1414de2cc: mov rbx, rdx
    rbx = v4245;

    // 0x1414de2cf: xor rbx, r11
    rbx = v4280;

    // 0x1414de2d6: mov rcx, rbx
    rcx = v4291;

    // 0x1414de2dd: mov r9, rbx
    r9 = v4291;

    // 0x1414de305: mov rbx, rdx
    rbx = v4245;

    // 0x1414de308: xor rbx, r11
    rbx = v4341;

    // 0x1414de30f: mov rcx, rbx
    rcx = v4352;

    // 0x1414de316: mov rax, rbx
    rax = v4352;

    // 0x1414de334: mov rbx, rdx
    rbx = v4245;

    // 0x1414de337: xor rbx, r11
    rbx = v4399;

    // 0x1414de33e: mov rcx, rbx
    rcx = v4410;

    // 0x1414de345: mov r15, rbx
    r15 = v4410;

    // 0x1414de380: mov rbx, rdx
    rbx = v4245;

    // 0x1414de383: xor rbx, r11
    rbx = v4482;

    // 0x1414de38a: mov rcx, rbx
    rcx = v4493;

    // 0x1414de391: mov r15, rbx
    r15 = v4493;

    // 0x1414de3b8: mov rax, rdx
    rax = v4245;

    // 0x1414de3bf: mov rcx, rdx
    rcx = v4245;

    // 0x1414de400: mov rax, rdx
    rax = v4245;

    // 0x1414de407: mov rdx, rsi
    rdx = v4249;

    // 0x1414de41c: mov rcx, r13
    rcx = v4260;

    // 0x1414de41f: mov r13, r14
    r13 = v4239;

    // 0x1414de454: add r9, r10
    r9 = v4733;

    // 0x1414de45e: mov r14, qword ptr [rbp - 0x20]
    r14 = v2854;

    // 0x1414de462: imul r9, r14
    r9 = v4793;

    // 0x1414de466: mov r10, qword ptr [rbp - 0x78]
    r10 = v3418;

    // 0x1414de46a: lea rax, [r10 + 0x38]
    rax = t68;

    // 0x1414de478: and rax, rdx
    rax = t69;

    // 0x1414de47f: mov r8d, edi
    r8 = t70;

    // 0x1414de482: adc r8d, 0
    r8 = t71;

    // 0x1414de486: shl r8, 0x24
    r8 = t72;

    // 0x1414de48a: or r8, rax
    r8 = t73;

    // 0x1414de494: mov rax, rsi
    rax = v4867;

    // 0x1414de497: sub rax, r8
    rax = t74;

    // 0x1414de49a: mov r11, r13
    r11 = v4713;

    // 0x1414de49d: sub r8, r13
    r8 = t75;

    // 0x1414de4a0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4194;

    // 0x1414de4a4: imul rax, rbx
    rax = v4871;

    // 0x1414de4a8: add rax, r8
    rax = t76;

    // 0x1414de4ab: sub rax, r9
    rax = t77;

    // 0x1414de4b2: mov r13, qword ptr [rbp - 0x18]
    r13 = v3390;

    // 0x1414de4c5: lea rax, [r10 + 0x40]
    rax = t78;

    // 0x1414de4c9: and rax, rdx
    rax = t79;

    // 0x1414de4d0: adc edi, 0
    rdi = t80;

    // 0x1414de4d3: shl rdi, 0x24
    rdi = t81;

    // 0x1414de4d7: or rdi, rax
    rdi = t82;

    // 0x1414de4da: mov r9, rsi
    r9 = v4867;

    // 0x1414de4dd: mov rdx, rsi
    rdx = v4867;

    // 0x1414de4e0: sub r9, rdi
    r9 = t83;

    // 0x1414de4e3: sub rdi, r11
    rdi = t84;

    // 0x1414de4e6: imul r9, rbx
    r9 = v4976;

    // 0x1414de4ea: add r9, rdi
    r9 = t85;

    // 0x1414de4f7: mov r10, qword ptr [rbp - 0x30]
    r10 = v2796;

    // 0x1414de522: add rsi, rdi
    rsi = v5043;

    // 0x1414de532: mov rax, rdx
    rax = v4974;

    // 0x1414de559: imul rsi, r14
    rsi = v5055;

    // 0x1414de572: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4245;

    // 0x1414de576: mov rcx, rdx
    rcx = v5169;

    // 0x1414de58d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4919;

    // 0x1414de594: mov rcx, r15
    rcx = v5193;

    // 0x1414de5a4: mov rcx, rdx
    rcx = v5169;

    // 0x1414de5a7: sub rcx, r15
    rcx = v5223;

    // 0x1414de5aa: mov r9, rcx
    r9 = v5225;

    // 0x1414de5ba: mov rdx, rcx
    rdx = v5225;

    // 0x1414de5fe: mov r13, rcx
    r13 = v5346;

    // 0x1414de6ca: mov r12, r11
    r12 = v5636;

    // 0x1414de6d4: mov rcx, r12
    rcx = v5698;

    // 0x1414de6db: mov r9, r12
    r9 = v5698;

    // 0x1414de6f9: mov r15, r11
    r15 = v5636;

    // 0x1414de703: mov rcx, r15
    rcx = v5756;

    // 0x1414de70a: mov r12, r15
    r12 = v5756;

    // 0x1414de735: mov r12, r11
    r12 = v5636;

    // 0x1414de73f: mov rcx, r12
    rcx = v5823;

    // 0x1414de746: mov r13, r12
    r13 = v5823;

    // 0x1414de778: mov rcx, r11
    rcx = v5888;

    // 0x1414de77f: mov r13, r11
    r13 = v5888;

    // 0x1414de7d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5103;

    // 0x1414de7da: imul rdx, rax
    rdx = v6029;

    // 0x1414de7e1: mov r15, rcx
    r15 = v6035;

    // 0x1414de7ee: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x1414de7f5: mov r9, qword ptr [rbp - 0x40]
    r9 = v5074;

    // 0x1414de7f9: mov rcx, r9
    rcx = v6056;

    // 0x1414de829: mov r8, qword ptr [rbp - 0x98]
    r8 = v4776;

    // 0x1414de834: add rcx, rdi
    rcx = v6097;

    // 0x1414de854: imul rdi, rax
    rdi = v6138;

    // 0x1414de858: mov r10, qword ptr [rbp - 0x20]
    r10 = v2854;

    // 0x1414de85c: imul rcx, r10
    rcx = v6111;

    // 0x1414de87d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3390;

    // 0x1414de885: add rdx, rax
    rdx = v6198;

    // 0x1414de8b6: mov rax, qword ptr [rbp - 0x80]
    rax = v3433;

    // 0x1414de8d0: imul rcx, r10
    rcx = v6269;

    // 0x1414de8f4: mov r11, rdx
    r11 = v6326;

    // 0x1414de905: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3459;

    // 0x1414de90c: mov rsi, rdi
    rsi = v6342;

    // 0x1414de90f: xor rsi, rdx
    rsi = v6340;

    // 0x1414de916: mov rcx, rsi
    rcx = v6353;

    // 0x1414de91d: mov r9, rsi
    r9 = v6353;

    // 0x1414de927: add r11, rax
    r11 = v6334;

    // 0x1414de942: mov rdx, rdi
    rdx = v6342;

    // 0x1414de945: mov r12, rdi
    r12 = v6342;

    // 0x1414de948: xor rdx, rax
    rdx = v6412;

    // 0x1414de94f: mov rcx, rdx
    rcx = v6425;

    // 0x1414de956: mov rsi, rdx
    rsi = v6425;

    // 0x1414de971: mov rdx, r10
    rdx = v6150;

    // 0x1414de97a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3324;

    // 0x1414de981: mov r10, rax
    r10 = v6502;

    // 0x1414de984: neg r10
    r10 = t86;

    // 0x1414de998: sub rdi, rax
    rdi = t87;

    // 0x1414de99b: mov r11, rax
    r11 = v6502;

    // 0x1414de99e: add rdi, 0x8b061
    rdi = t88;

    // 0x1414de9a5: imul rdi, rcx
    rdi = v6537;

    // 0x1414de9a9: sub r10, rdi
    r10 = t89;

    // 0x1414de9b6: add rbx, r10
    rbx = t90;

    // 0x1414de9ef: mov r9, r12
    r9 = v6416;

    // 0x1414de9f2: xor r9, r8
    r9 = v6629;

    // 0x1414de9f9: mov rcx, r9
    rcx = v6640;

    // 0x1414dea00: mov r15, r9
    r15 = v6640;

    // 0x1414dea41: mov rdx, r12
    rdx = v6416;

    // 0x1414dea44: mov r15, r12
    r15 = v6416;

    // 0x1414dea47: xor r15, r8
    r15 = v6732;

    // 0x1414dea4e: mov rcx, r15
    rcx = v6745;

    // 0x1414dea55: mov r13, r15
    r13 = v6745;

    // 0x1414dea5c: shr r13, cl
    r13 = v6760;

    // 0x1414dea91: mov r12, rcx
    r12 = v6828;

    // 0x1414dea9e: mov r8, rdx
    r8 = v6734;

    // 0x1414deaa1: xor r8, rax
    r8 = v6837;

    // 0x1414deaa8: mov rcx, r8
    rcx = v6848;

    // 0x1414deaaf: mov rdx, r8
    rdx = v6848;

    // 0x1414deac3: sub rdx, r11
    rdx = t91;

    // 0x1414deacd: mov rax, rdx
    rax = v6895;

    // 0x1414dead0: sub rax, rdi
    rax = t92;

    // 0x1414dead3: sub rax, rbx
    rax = v6916;

    // 0x1414deae0: add r9, rax
    r9 = t93;

    // 0x1414deaed: mov r13, qword ptr [rbp - 0x130]
    r13 = v3420;

    // 0x1414deaf4: mov rsi, r13
    rsi = v6944;

    // 0x1414deaf7: xor rsi, r11
    rsi = t94;

    // 0x1414deafa: imul rsi, r11
    rsi = t95;

    // 0x1414deafe: mov rcx, rsi
    rcx = v6955;

    // 0x1414deb01: shr rcx, 0x3c
    rcx = t96;

    // 0x1414deb05: mov r15, rsi
    r15 = v6955;

    // 0x1414deb08: shr r15, 0x20
    r15 = t97;

    // 0x1414deb0c: shr r15, cl
    r15 = t98;

    // 0x1414deb19: mov rdx, r13
    rdx = v6944;

    // 0x1414deb1c: xor rdx, r8
    rdx = t99;

    // 0x1414deb1f: imul rdx, r8
    rdx = t100;

    // 0x1414deb23: mov rcx, rdx
    rcx = v6995;

    // 0x1414deb26: shr rcx, 0x3c
    rcx = t101;

    // 0x1414deb2a: mov rax, rdx
    rax = v6995;

    // 0x1414deb2d: shr rax, 0x20
    rax = t102;

    // 0x1414deb31: shr rax, cl
    rax = t103;

    // 0x1414deb34: xor r15, rsi
    r15 = t104;

    // 0x1414deb37: imul r15, r11
    r15 = t105;

    // 0x1414deb3b: xor rax, rdx
    rax = t106;

    // 0x1414deb3e: imul rax, r8
    rax = t107;

    // 0x1414deb42: xor rax, r15
    rax = t108;

    // 0x1414deb4f: xor rsi, rax
    rsi = t109;

    // 0x1414deb5c: mov rdx, r13
    rdx = v6944;

    // 0x1414deb5f: xor rdx, rax
    rdx = t110;

    // 0x1414deb62: imul rdx, rax
    rdx = t111;

    // 0x1414deb66: mov rcx, rdx
    rcx = v7073;

    // 0x1414deb69: shr rcx, 0x3c
    rcx = t112;

    // 0x1414deb6d: mov r8, rdx
    r8 = v7073;

    // 0x1414deb70: shr r8, 0x20
    r8 = t113;

    // 0x1414deb74: shr r8, cl
    r8 = t114;

    // 0x1414deb77: xor r8, rdx
    r8 = t115;

    // 0x1414deb7a: imul r8, rax
    r8 = t116;

    // 0x1414deb7e: xor r8, r15
    r8 = t117;

    // 0x1414deb8b: xor rax, r8
    rax = t118;

    // 0x1414deb98: mov r8, r13
    r8 = v6944;

    // 0x1414deb9b: xor r8, rdx
    r8 = t119;

    // 0x1414deb9e: imul r8, rdx
    r8 = t120;

    // 0x1414deba2: mov rcx, r8
    rcx = v7140;

    // 0x1414deba5: shr rcx, 0x3c
    rcx = t121;

    // 0x1414deba9: mov r11, r8
    r11 = v7140;

    // 0x1414debac: shr r11, 0x20
    r11 = t122;

    // 0x1414debb0: shr r11, cl
    r11 = t123;

    // 0x1414debb3: or rax, rsi
    rax = t124;

    // 0x1414debb6: xor r11, r8
    r11 = t125;

    // 0x1414debb9: imul r11, rdx
    r11 = t126;

    // 0x1414debbd: xor r11, r15
    r11 = t127;

    // 0x1414debca: xor rcx, r11
    rcx = t128;

    // 0x1414debcd: mov r11, r12
    r11 = v6835;

    // 0x1414debd8: or rcx, rax
    rcx = t129;

    // 0x1414debdb: mov rax, qword ptr [rbp - 0x48]
    rax = v5132;

    // 0x1414debdf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6465;

    // 0x1414debf3: setne cl
    rcx = t130;

    // 0x1414debf6: mov rax, qword ptr [rbp - 0x18]
    rax = v3390;

    // 0x1414debfc: mov r15, rcx
    r15 = v7250;

    // 0x1414dec02: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4194;

    // 0x1414dec09: sub r10, rbx
    r10 = v6549;

    // 0x1414dec0c: sub r10, r9
    r10 = v7275;

    // 0x1414dec19: add rax, r10
    rax = t131;

    // 0x1414dec20: sub r10, rax
    r10 = v7283;

    // 0x1414dec2d: add rcx, r10
    rcx = t132;

    // 0x1414dec38: mov r14, rdx
    r14 = v7323;

    // 0x1414dec3b: sub r10, rcx
    r10 = v7305;

    // 0x1414dec48: add rdx, r10
    rdx = t133;

    // 0x1414dec4b: add rdi, qword ptr [rbp - 0xc8]
    rdi = t134;

    // 0x1414dec52: add rdi, rbx
    rdi = v7349;

    // 0x1414dec55: add rdi, r9
    rdi = v7357;

    // 0x1414dec58: add rdi, rax
    rdi = v7365;

    // 0x1414dec5b: add rdi, rcx
    rdi = v7373;

    // 0x1414dec68: add rax, rdi
    rax = t135;

    // 0x1414dec73: mov r9, rcx
    r9 = v7399;

    // 0x1414dec76: add rax, rdx
    rax = v7391;

    // 0x1414dec87: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3299;

    // 0x1414dec8b: imul rax, rcx
    rax = t136;

    // 0x1414dec99: mov rdx, rcx
    rdx = v7428;

    // 0x1414dec9c: imul rdx, r12
    rdx = t137;

    // 0x1414deca3: imul r12, rcx
    r12 = t138;

    // 0x1414deca7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2796;

    // 0x1414decb1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4919;

    // 0x1414decb8: mov rsi, r10
    rsi = v7470;

    // 0x1414decbe: add rsi, rdx
    rsi = v7438;

    // 0x1414decc1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6484;

    // 0x1414decc5: imul rsi, rdi
    rsi = v7481;

    // 0x1414decc9: add rax, rsi
    rax = t139;

    // 0x1414deccc: sub r12, rsi
    r12 = t140;

    // 0x1414deccf: add rdx, r8
    rdx = v7438;

    // 0x1414decd2: sub rdx, rsi
    rdx = t141;

    // 0x1414decd5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6576;

    // 0x1414decd9: or rsi, r11
    rsi = v7203;

    // 0x1414decdc: mov rcx, rsi
    rcx = v7529;

    // 0x1414decdf: mov r8, rsi
    r8 = v7529;

    // 0x1414decea: add rax, rcx
    rax = v7495;

    // 0x1414deced: sub rdx, rcx
    rdx = v7519;

    // 0x1414decf0: sub r12, rcx
    r12 = v7503;

    // 0x1414decf7: add rax, rdx
    rax = v7555;

    // 0x1414decfa: sub r12, rdx
    r12 = v7571;

    // 0x1414decfd: mov rcx, r14
    rcx = v7329;

    // 0x1414ded00: or rcx, r9
    rcx = v7405;

    // 0x1414ded0b: add r12, rax
    r12 = v7583;

    // 0x1414ded18: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3392;

    // 0x1414ded1c: imul rax, rdx
    rax = t142;

    // 0x1414ded2a: mov rcx, rdx
    rcx = v7633;

    // 0x1414ded2d: imul rcx, rbx
    rcx = t143;

    // 0x1414ded34: imul rbx, rdx
    rbx = t144;

    // 0x1414ded38: add rcx, qword ptr [rbp - 0xb8]
    rcx = t145;

    // 0x1414ded3f: imul rcx, rdi
    rcx = v7658;

    // 0x1414ded43: mov r11, rdi
    r11 = v7489;

    // 0x1414ded46: add rax, rcx
    rax = t146;

    // 0x1414ded49: sub rbx, rcx
    rbx = t147;

    // 0x1414ded4c: mov rcx, r14
    rcx = v7329;

    // 0x1414ded4f: mov rsi, r14
    rsi = v7329;

    // 0x1414ded52: or rcx, r15
    rcx = v7257;

    // 0x1414ded55: mov r14, r8
    r14 = v7538;

    // 0x1414ded58: or r14, r9
    r14 = v7405;

    // 0x1414ded5b: or r14, rcx
    r14 = v7692;

    // 0x1414ded5e: mov r8, rcx
    r8 = v7692;

    // 0x1414ded6c: add rbx, rax
    rbx = v7672;

    // 0x1414ded73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4245;

    // 0x1414ded77: mov rax, rdx
    rax = v7751;

    // 0x1414ded7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3405;

    // 0x1414ded85: mov rdi, r15
    rdi = v7257;

    // 0x1414ded9d: sub r15, rax
    r15 = v7788;

    // 0x1414deda4: mov rbx, rsi
    rbx = v7690;

    // 0x1414dedab: add r15, rax
    r15 = v7765;

    // 0x1414dedae: add rcx, r15
    rcx = v7755;

    // 0x1414dedb8: add r15, rcx
    r15 = v7829;

    // 0x1414dedbb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6809;

    // 0x1414dedc2: or rcx, qword ptr [rbp - 0xc0]
    rcx = v7857;

    // 0x1414dedc9: mov rax, qword ptr [rbp - 0xe8]
    rax = v6616;

    // 0x1414dedd3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6703;

    // 0x1414deddd: or rcx, r9
    rcx = v7877;

    // 0x1414dede4: or rcx, r8
    rcx = v7884;

    // 0x1414dedf1: imul rax, rcx
    rax = v7909;

    // 0x1414dee02: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5225;

    // 0x1414dee16: imul rcx, qword ptr [rbp - 0x78]
    rcx = v3418;

    // 0x1414dee1f: mov rax, rdx
    rax = v7751;

    // 0x1414dee26: mov rcx, r10
    rcx = v7470;

    // 0x1414dee48: or rax, rsi
    rax = v7929;

    // 0x1414dee59: mov rcx, r13
    rcx = v6944;

    // 0x1414dee5c: sub rax, r13
    rax = t148;

    // 0x1414dee63: sub r8, r13
    r8 = t148;

    // 0x1414dee66: sub r8, rax
    r8 = v8043;

    // 0x1414dee6d: add r8, rax
    r8 = v8039;

    // 0x1414dee70: add rcx, r8
    rcx = v8029;

    // 0x1414dee7a: add r8, rcx
    r8 = v8071;

    // 0x1414dee7d: mov rax, r14
    rax = v7708;

    // 0x1414dee80: or rax, r11
    rax = v7670;

    // 0x1414dee8d: imul rcx, rax
    rcx = v8108;

    // 0x1414dee9e: imul rax, qword ptr [rbp - 0x38]
    rax = v2875;

    // 0x1414deeb1: mov rdx, r10
    rdx = v7470;

    // 0x1414deee9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6212;

    // 0x1414deef0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6382;

    // 0x1414def19: or r10, rax
    r10 = v8274;

    // 0x1414def63: or rcx, rax
    rcx = v8422;

    // 0x1414def66: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2824;

    // 0x1414def7e: or r9, r14
    r9 = v7708;

    // 0x1414def81: mov rax, qword ptr [rbp - 0x158]
    rax = v3446;

    // 0x1414def88: sub rax, rcx
    rax = v8465;

    // 0x1414def8f: add r9, rcx
    r9 = v8429;

    // 0x1414def92: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3459;

    // 0x1414def99: mov rax, rcx
    rax = v8487;

    // 0x1414defa2: add rax, qword ptr [rbp - 0x150]
    rax = v3702;

    // 0x1414defb7: sub rax, rcx
    rax = v8498;

    // 0x1414defbf: sub r14, rcx
    r14 = v8508;

    // 0x1414defc2: sub r14, rax
    r14 = v8524;

    // 0x1414defca: add r14, rax
    r14 = v8520;

    // 0x1414defcd: add rcx, r14
    rcx = v8544;

    // 0x1414defd3: mov r10, qword ptr [rbp - 0x10]
    r10 = v7405;

    // 0x1414defdb: add r14, rcx
    r14 = v8552;

    // 0x1414defe8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3418;

    // 0x1414defec: imul rax, rdx
    rax = t149;

    // 0x1414deff0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3485;

    // 0x1414deff7: sub rdx, rbx
    rdx = t150;

    // 0x1414deffa: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7692;

    // 0x1414df005: or rsi, r10
    rsi = v8568;

    // 0x1414df012: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3472;

    // 0x1414df019: imul rdi, rcx
    rdi = t151;

    // 0x1414df021: add rdi, rcx
    rdi = v8615;

    // 0x1414df024: sub rax, rbx
    rax = t152;

    // 0x1414df027: sub rax, rdx
    rax = v8633;

    // 0x1414df02e: add rax, rdx
    rax = v8602;

    // 0x1414df031: add rax, rbx
    rax = v8590;

    // 0x1414df034: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4776;

    // 0x1414df043: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3498;

    // 0x1414df04a: mov r10, qword ptr [rbp - 0x70]
    r10 = v4245;

    // 0x1414df04e: sub rbx, r10
    rbx = v8687;

    // 0x1414df061: mov r13, qword ptr [rbp - 0x148]
    r13 = v5126;

    // 0x1414df07d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5346;

    // 0x1414df096: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2673;

    // 0x1414df09d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7407;

    // 0x1414df0a8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7732;

    // 0x1414df0b4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7936;

    // 0x1414df0c3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8124;

    // 0x1414df0f3: mov r12, rcx
    r12 = v8779;

    // 0x1414df113: mov r15, r10
    r15 = v8689;

    // 0x1414df116: add r15, r11
    r15 = v8715;

    // 0x1414df123: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3511;

    // 0x1414df12a: mov rdx, rdi
    rdx = v8965;

    // 0x1414df12d: imul rdx, rcx
    rdx = t153;

    // 0x1414df131: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7231;

    // 0x1414df138: add r9, rdx
    r9 = v8969;

    // 0x1414df13b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6484;

    // 0x1414df13f: imul r9, r14
    r9 = v8975;

    // 0x1414df143: sub rdx, r9
    rdx = t154;

    // 0x1414df146: add rdx, rsi
    rdx = t155;

    // 0x1414df149: sub rsi, r15
    rsi = v8940;

    // 0x1414df14c: mov r10, qword ptr [rbp - 0x48]
    r10 = v7257;

    // 0x1414df154: add r11, rsi
    r11 = v9015;

    // 0x1414df157: mov r8, rbx
    r8 = v8691;

    // 0x1414df15a: sub r8, r11
    r8 = v9027;

    // 0x1414df15d: sub rax, r15
    rax = v8949;

    // 0x1414df160: sub rax, rsi
    rax = v9037;

    // 0x1414df163: add rsi, r15
    rsi = v8955;

    // 0x1414df166: mov r11, qword ptr [rbp - 0x18]
    r11 = v7690;

    // 0x1414df16e: sub r8, rax
    r8 = v9029;

    // 0x1414df171: add rsi, rax
    rsi = v9063;

    // 0x1414df174: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7405;

    // 0x1414df17c: add rsi, r8
    rsi = v9085;

    // 0x1414df191: imul rax, rdi
    rax = t156;

    // 0x1414df198: imul rcx, rdi
    rcx = t157;

    // 0x1414df19c: add rax, r9
    rax = t158;

    // 0x1414df19f: sub rcx, r9
    rcx = t159;

    // 0x1414df1a2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7529;

    // 0x1414df1aa: add rax, rsi
    rax = v9125;

    // 0x1414df1ad: sub rdx, rsi
    rdx = v8997;

    // 0x1414df1b0: sub rcx, rsi
    rcx = v9133;

    // 0x1414df1b7: add rax, rdx
    rax = v9147;

    // 0x1414df1ba: sub rcx, rdx
    rcx = v9163;

    // 0x1414df1c2: add rcx, rax
    rcx = v9175;

    // 0x1414df1d7: sub rax, qword ptr [rbp - 0xb0]
    rax = t160;

    // 0x1414df1de: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6576;

    // 0x1414df1e6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6895;

    // 0x1414df1ed: sub rdx, rax
    rdx = v9230;

    // 0x1414df1fa: add rcx, rdx
    rcx = t161;

    // 0x1414df1fd: mov r9, qword ptr [rbp - 0x20]
    r9 = v6835;

    // 0x1414df205: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6506;

    // 0x1414df20c: sub rsi, rax
    rsi = v9256;

    // 0x1414df20f: sub rsi, rcx
    rsi = v9258;

    // 0x1414df21c: add rdx, rsi
    rdx = t162;

    // 0x1414df223: sub rsi, rdx
    rsi = v9266;

    // 0x1414df226: mov r8, rsi
    r8 = v9288;

    // 0x1414df233: add rsi, r8
    rsi = t163;

    // 0x1414df236: add rax, qword ptr [rbp - 0xc8]
    rax = v3341;

    // 0x1414df23d: add rax, rcx
    rax = v9308;

    // 0x1414df240: add rax, rdx
    rax = v9316;

    // 0x1414df24d: add rcx, rax
    rcx = t164;

    // 0x1414df254: add rcx, rsi
    rcx = v9334;

    // 0x1414df269: mov r8, r14
    r8 = v8983;

    // 0x1414df26c: imul rax, r14
    rax = v9365;

    // 0x1414df27a: imul r8, rcx
    r8 = v9373;

    // 0x1414df28f: sub r8, rcx
    r8 = v9375;

    // 0x1414df2a3: sub r8, rdx
    r8 = v9393;

    // 0x1414df2b7: sub r8, rsi
    r8 = v9415;

    // 0x1414df2cb: sub r8, rdi
    r8 = v9437;

    // 0x1414df2ce: mov r9, r8
    r9 = v9459;

    // 0x1414df2e6: add rax, rcx
    rax = v9483;

    // 0x1414df2e9: add rax, rdx
    rax = v9491;

    // 0x1414df2ec: add rax, rsi
    rax = v9499;

    // 0x1414df2ef: add rax, rdi
    rax = v9507;

    // 0x1414df2f2: add rax, r8
    rax = v9515;

    // 0x1414df2f5: add rax, qword ptr [rbp - 0x28]
    rax = t165;

    // 0x1414df303: add rcx, rax
    rcx = t166;

    // 0x1414df30d: pop rbp
    rbp = v2057;

    // 0x140419488: mov rsp, r12
    rsp = v8920;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7623;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8805;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7849;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8829;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8091;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8479;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8574;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8625;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8661;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9089;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9195;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9581;

    // 0x14014ff7b: mov rax, rcx
    rax = v9575;

    // 0x14014ff88: mov r10, rsi
    r10 = v9709;

    // 0x14014ff8b: imul r10, r8
    r10 = t167;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9717;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t168;

    // 0x14014ff96: mov rcx, r10
    rcx = v9717;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t169;

    // 0x14014ff9d: shr rbx, cl
    rbx = t170;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9631;

    // 0x14014ffa3: xor rbx, r10
    rbx = t171;

    // 0x14014ffa6: imul rbx, r8
    rbx = t172;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t173;

    // 0x14014ffad: shl rax, 0x30
    rax = t174;

    // 0x14014ffb1: or rax, r9
    rax = v9766;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t175;

    // 0x14014ffc9: neg rcx
    rcx = t176;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t177;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t178;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t179;

    // 0x14014fff8: imul rdx, rbx
    rdx = t180;

    // 0x140150003: sub r9, rdx
    r9 = t181;

    // 0x140150006: mov rdx, rax
    rdx = v9773;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x1403c5d60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b6c16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b6c27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414ddde3: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414dde1f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x174973f2dac03de3;

    // 0x1414dde26: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2824;

    // 0x1414dde39: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x174973f2dac03de4;

    // 0x1414dde43: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1414dde74: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2875;

    // 0x1414ddfaa: cmp r10, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x1414ddfad: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1414ddfb9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t267;
    *(uint8_t*)0x7fff001fedde = t268;
    *(uint8_t*)0x7fff001feddd = t269;
    *(uint8_t*)0x7fff001feddc = t270;
    *(uint8_t*)0x7fff001feddb = t271;
    *(uint8_t*)0x7fff001fedda = t272;
    *(uint8_t*)0x7fff001fedd9 = t273;
    *(uint64_t*)0x7fff001fedd8 = v3299;

    // 0x1414ddfc5: and edx, r8d
    *(bytes<0>*)<sym> = t274;

    // 0x1414ddfcc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t275;
    *(uint8_t*)0x7fff001fed86 = t276;
    *(uint8_t*)0x7fff001fed85 = t277;
    *(uint8_t*)0x7fff001fed84 = t278;
    *(uint8_t*)0x7fff001fed83 = t279;
    *(uint8_t*)0x7fff001fed82 = t280;
    *(uint8_t*)0x7fff001fed81 = t281;
    *(uint64_t*)0x7fff001fed80 = v3324;

    // 0x1414ddfda: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v3341;

    // 0x1414ddfed: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x1414ddff1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbcca897c27ae53ee;

    // 0x1414ddfff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t289;
    *(uint8_t*)0x7fff001fedd6 = t290;
    *(uint8_t*)0x7fff001fedd5 = t291;
    *(uint8_t*)0x7fff001fedd4 = t292;
    *(uint8_t*)0x7fff001fedd3 = t293;
    *(uint8_t*)0x7fff001fedd2 = t294;
    *(uint8_t*)0x7fff001fedd1 = t295;
    *(uint64_t*)0x7fff001fedd0 = v3392;

    // 0x1414de008: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3405;

    // 0x1414de019: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t296;
    *(uint8_t*)0x7fff001fed06 = t297;
    *(uint8_t*)0x7fff001fed05 = t298;
    *(uint8_t*)0x7fff001fed04 = t299;
    *(uint8_t*)0x7fff001fed03 = t300;
    *(uint8_t*)0x7fff001fed02 = t301;
    *(uint8_t*)0x7fff001fed01 = t302;
    *(uint64_t*)0x7fff001fed00 = v3420;

    // 0x1414de028: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3433;

    // 0x1414de034: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t303;
    *(uint8_t*)0x7fff001fecde = t304;
    *(uint8_t*)0x7fff001fecdd = t305;
    *(uint8_t*)0x7fff001fecdc = t306;
    *(uint8_t*)0x7fff001fecdb = t307;
    *(uint8_t*)0x7fff001fecda = t308;
    *(uint8_t*)0x7fff001fecd9 = t309;
    *(uint64_t*)0x7fff001fecd8 = v3446;

    // 0x1414de043: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3459;

    // 0x1414de052: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t310;
    *(uint8_t*)0x7fff001fed7e = t311;
    *(uint8_t*)0x7fff001fed7d = t312;
    *(uint8_t*)0x7fff001fed7c = t313;
    *(uint8_t*)0x7fff001fed7b = t314;
    *(uint8_t*)0x7fff001fed7a = t315;
    *(uint8_t*)0x7fff001fed79 = t316;
    *(uint64_t*)0x7fff001fed78 = v3472;

    // 0x1414de061: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t317;
    *(uint8_t*)0x7fff001fecd6 = t318;
    *(uint8_t*)0x7fff001fecd5 = t319;
    *(uint8_t*)0x7fff001fecd4 = t320;
    *(uint8_t*)0x7fff001fecd3 = t321;
    *(uint8_t*)0x7fff001fecd2 = t322;
    *(uint8_t*)0x7fff001fecd1 = t323;
    *(uint64_t*)0x7fff001fecd0 = v3485;

    // 0x1414de070: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t324;
    *(uint8_t*)0x7fff001fecce = t325;
    *(uint8_t*)0x7fff001feccd = t326;
    *(uint8_t*)0x7fff001feccc = t327;
    *(uint8_t*)0x7fff001feccb = t328;
    *(uint8_t*)0x7fff001fecca = t329;
    *(uint8_t*)0x7fff001fecc9 = t330;
    *(uint64_t*)0x7fff001fecc8 = v3498;

    // 0x1414de07f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t331;
    *(uint8_t*)0x7fff001fecc6 = t332;
    *(uint8_t*)0x7fff001fecc5 = t333;
    *(uint8_t*)0x7fff001fecc4 = t334;
    *(uint8_t*)0x7fff001fecc3 = t335;
    *(uint8_t*)0x7fff001fecc2 = t336;
    *(uint8_t*)0x7fff001fecc1 = t337;
    *(uint64_t*)0x7fff001fecc0 = v3511;

    // 0x1414de090: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fecb3 = 0x36;
    *(uint8_t*)0x7fff001fecb2 = 0xf;
    *(uint8_t*)0x7fff001fecb1 = 0x35;
    *(uint8_t*)0x7fff001fecb0 = 0x9e;
    *(uint32_t*)0x7fff001fecb0 = 0x360f359e;

    // 0x1414de0b0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t338;
    *(uint8_t*)0x7fff001fedbe = t339;
    *(uint8_t*)0x7fff001fedbd = t340;
    *(uint8_t*)0x7fff001fedbc = t341;
    *(uint8_t*)0x7fff001fedbb = t342;
    *(uint8_t*)0x7fff001fedba = t343;
    *(uint8_t*)0x7fff001fedb9 = t344;
    *(uint64_t*)0x7fff001fedb8 = v3418;

    // 0x1414de0b8: cmp rcx, rax
    *(bytes<0>*)<sym> = t345;

    // 0x1414de0bb: mov edx, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1414de0bd: adc edx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x1414de0da: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3627;

    // 0x1414de0f5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3390;

    // 0x1414de105: cmp rdx, rax
    *(bytes<0>*)<sym> = t348;

    // 0x1414de10d: mov r8d, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1414de110: adc r8d, 0
    *(bytes<0>*)<sym> = t349;

    // 0x1414de21d: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1414de221: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3702;

    // 0x1414de233: cmp r9b, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1414de23b: test r9b, r9b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414de27a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4194;

    // 0x1414de3ca: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4245;

    // 0x1414de3da: cmp r9d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de3e8: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de44d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4776;

    // 0x1414de45b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xd6;

    // 0x1414de47b: cmp rax, 0x38
    *(bytes<0>*)<sym> = t350;

    // 0x1414de47f: mov r8d, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1414de482: adc r8d, 0
    *(bytes<0>*)<sym> = t351;

    // 0x1414de4be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4919;

    // 0x1414de4cc: cmp rax, 0x40
    *(bytes<0>*)<sym> = t352;

    // 0x1414de4d0: adc edi, 0
    *(bytes<0>*)<sym> = t353;

    // 0x1414de539: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5074;

    // 0x1414de54d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5103;

    // 0x1414de560: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5132;

    // 0x1414de56c: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint32_t*)0x7fff001fedac = 0xd;

    // 0x1414de586: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5175;

    // 0x1414de59d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5205;

    // 0x1414de5bd: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5225;

    // 0x1414de5c9: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de5da: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de5eb: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x36;
    *(uint8_t*)0x7fff001fecea = 0xf;
    *(uint8_t*)0x7fff001fece9 = 0x35;
    *(uint64_t*)0x7fff001fece8 = v5126;

    // 0x1414de601: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0xb0;
    *(uint64_t*)0x7fff001fecf8 = v5346;

    // 0x1414de60a: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint32_t*)0x7fff001feda4 = 0x1079;

    // 0x1414de616: mov dword ptr [rbp - 0x88], r15d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x15;
    *(uint8_t*)0x7fff001feda8 = 0x9e;
    *(uint32_t*)0x7fff001feda8 = 0x159e;

    // 0x1414de627: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de640: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de648: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de674: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1414de683: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de888: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xc2;
    *(uint8_t*)0x7fff001fed36 = 0x4d;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0x7b;
    *(uint8_t*)0x7fff001fed33 = 0xde;
    *(uint8_t*)0x7fff001fed32 = 0xfa;
    *(uint8_t*)0x7fff001fed31 = 0xaf;
    *(uint64_t*)0x7fff001fed30 = v6212;

    // 0x1414de92a: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v6382;

    // 0x1414de96b: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6465;

    // 0x1414de976: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6484;

    // 0x1414de987: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t354;
    *(uint8_t*)0x7fff001fed1e = t355;
    *(uint8_t*)0x7fff001fed1d = t356;
    *(uint8_t*)0x7fff001fed1c = t357;
    *(uint8_t*)0x7fff001fed1b = t358;
    *(uint8_t*)0x7fff001fed1a = t359;
    *(uint8_t*)0x7fff001fed19 = t360;
    *(uint64_t*)0x7fff001fed18 = v6506;

    // 0x1414de9c1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6576;

    // 0x1414de9de: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6616;

    // 0x1414dea28: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6703;

    // 0x1414dea76: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbbc8903896ac8e39;

    // 0x1414dea7d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6809;

    // 0x1414deac6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t361;
    *(uint8_t*)0x7fff001fed2e = t362;
    *(uint8_t*)0x7fff001fed2d = t363;
    *(uint8_t*)0x7fff001fed2c = t364;
    *(uint8_t*)0x7fff001fed2b = t365;
    *(uint8_t*)0x7fff001fed2a = t366;
    *(uint8_t*)0x7fff001fed29 = t367;
    *(uint64_t*)0x7fff001fed28 = v6895;

    // 0x1414debd0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6835;

    // 0x1414debe7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7231;

    // 0x1414dec79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v7407;

    // 0x1414dece2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7529;

    // 0x1414ded03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7601;

    // 0x1414ded61: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7692;

    // 0x1414ded6f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v7732;

    // 0x1414ded88: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7257;

    // 0x1414deda7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7690;

    // 0x1414dede0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7405;

    // 0x1414dee1b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t382;
    *(uint8_t*)0x7fff001fedce = t383;
    *(uint8_t*)0x7fff001fedcd = t384;
    *(uint8_t*)0x7fff001fedcc = t385;
    *(uint8_t*)0x7fff001fedcb = t386;
    *(uint8_t*)0x7fff001fedca = t387;
    *(uint8_t*)0x7fff001fedc9 = t388;
    *(uint64_t*)0x7fff001fedc8 = v7936;

    // 0x1414dee2d: cmp rsi, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = v7929;

    // 0x1414dee37: cmp qword ptr [rbp - 0x120], 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414deea3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v8124;

    // 0x1414deecb: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414deed9: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1414deef7: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8219;

    // 0x1414def1e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414def2b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414def35: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1414def42: test esi, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x1414df076: cmp dx, word ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0xf000;

    // 0x1414df08f: cmp cx, word ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414df0a1: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v8781;

    // 0x1414df0a4: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v7623;

    // 0x1414df0ac: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v8805;

    // 0x1414df0b0: mov qword ptr [rcx + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7849;

    // 0x1414df0b8: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
    *(uint64_t*)0x7fff001fee90 = v8829;

    // 0x1414df0bc: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
    *(uint64_t*)0x7fff001feec8 = v8091;

    // 0x1414df0c7: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8853;

    // 0x1414df0ce: mov qword ptr [rcx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8479;

    // 0x1414df0d5: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8574;

    // 0x1414df0dc: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v8625;

    // 0x1414df0ec: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v8661;

    // 0x1414df17f: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9089;

    // 0x1414df1c5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v9195;

    // 0x1414df257: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t445;
    *(uint8_t*)0x7fff001fefde = t446;
    *(uint8_t*)0x7fff001fefdd = t447;
    *(uint8_t*)0x7fff001fefdc = t448;
    *(uint8_t*)0x7fff001fefdb = t449;
    *(uint8_t*)0x7fff001fefda = t450;
    *(uint8_t*)0x7fff001fefd9 = t451;
    *(uint64_t*)0x7fff001fefd8 = v9346;

    // 0x14041948b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x140419490;

    // 0x140419498: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x14041949c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v9587;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v9595;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t466;
    *(uint8_t*)0x7fff001fefe6 = t467;
    *(uint8_t*)0x7fff001fefe5 = t468;
    *(uint8_t*)0x7fff001fefe4 = t469;
    *(uint8_t*)0x7fff001fefe3 = t470;
    *(uint8_t*)0x7fff001fefe2 = t471;
    *(uint8_t*)0x7fff001fefe1 = t472;
    *(uint64_t*)0x7fff001fefe0 = v9627;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9625;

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
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;
```
