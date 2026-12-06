# Devirtualized pseudocode — chain driver_140435d14

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435d14` |
| seed | `0x6a384b432984c4a1` |
| insns_emulated | `4000` |
| expected_insns | `1544` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb96b3b70878a6660` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1478 |
| raw mem_writes | 6105 |
| stmts after lifting | 2961 |
| constant-only writes before fold | 1872 |
| constant-only writes after fold  | 1872 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 1171 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0xb96b3b70878a5402
   rcx = 0x5a9ca08d4d9729ba
   rdx = 0x0
   r12 = 0x5e9662adb4cc76bb
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xb96b3b70878a6662
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2809)
    t2 = (v2900 - v2813)
    t3 = (v2910 - v2882)
    t4 = (v2933 + v2925)
    t5 = (v2882 + v2949)
    t6 = (v3447 + v3439)
    t7 = (v3449 + v3457)
    t8 = (v3491 - v3484)
    t9 = (v3501 + v3493)
   t10 = (v3484 + v3426)
   t11 = (v3850 + v3842)
   t12 = (v3852 + v3869)
   t13 = (v4405 - v4407)
   t14 = (v4409 + v4398)
   t15 = (v4425 + v4417)
   t16 = (v4435 + v4443)
   t17 = (v4470 - v4461)
   t18 = (v4480 + v4472)
   t19 = (v4838 + v4461)
   t20 = (v4848 + v4840)
   t21 = (v4891 + v4858)
   t22 = (v4950 - v4943)
   t23 = (v5000 + v4952)
   t24 = (v4943 + v2949)
   t25 = (v5366 + v5392)
   t26 = (v5416 + v5408)
   t27 = (v7463 + v4850)
   t28 = (v7992 * v2964)
   t29 = (v8000 ^ v7998)
   t30 = (v8002 * v7998)
   t31 = (v8013 >> 0x3c)
   t32 = (v8022 >> 0x20)
   t33 = (v8024 >> (zext<64>(extract<7:0>(v8015)) & 0x3f))
   t34 = (v8031 ^ v8009)
   t35 = (v8058 * v7998)
   t36 = (v8071 ^ v8069)
   t37 = (v8073 * v8069)
   t38 = (v8084 >> 0x3c)
   t39 = (v8093 >> 0x20)
   t40 = (v8095 >> (zext<64>(extract<7:0>(v8086)) & 0x3f))
   t41 = (v8102 ^ v8080)
   t42 = (v8109 * v8069)
   t43 = (v8065 ^ v8116)
   t44 = (v8127 ^ v8120)
   t45 = (v8138 ^ v8136)
   t46 = (v8140 * v8136)
   t47 = (v8151 >> 0x3c)
   t48 = (v8160 >> 0x20)
   t49 = (v8162 >> (zext<64>(extract<7:0>(v8153)) & 0x3f))
   t50 = (v8169 ^ v8147)
   t51 = (v8176 * v8136)
   t52 = (v8183 ^ v8116)
   t53 = (v8196 ^ v8194)
   t54 = (v8198 * v8194)
   t55 = (v8209 >> 0x3c)
   t56 = (v8218 >> 0x20)
   t57 = (v8220 >> (zext<64>(extract<7:0>(v8211)) & 0x3f))
   t58 = (v8234 ^ v8187)
   t59 = (v8236 | v8129)
   t60 = (v8227 ^ v8205)
   t61 = (v8250 * v8194)
   t62 = (v8257 ^ v8116)
   t63 = (v8268 ^ v8261)
   t64 = (v8270 | v8243)
   t65 = concat(0x0, ((v8329 == 1) ? 0x1 : 0x0))
   t66 = (v7994 ^ v8333)
   t67 = (v8335 * v8333)
   t68 = (v8346 >> 0x3c)
   t69 = (v8355 >> 0x20)
   t70 = (v8357 >> (zext<64>(extract<7:0>(v8348)) & 0x3f))
   t71 = (v8364 ^ v8342)
   t72 = (v8371 * v8333)
   t73 = (v8378 ^ v8116)
   t74 = (v8418 + v8410)
   t75 = (v8672 * v8674)
   t76 = (v8680 * v8674)
   t77 = zext<?>(v8686)
   t78 = (v8721 + v2805)
   t79 = (v8728 - v8687)
   t80 = (v8744 + v8736)
   t81 = (v8754 * v8756)
   t82 = (v8762 * v8756)
   t83 = -(v8768)
   t84 = (v8758 + v8786)
   t85 = (v8764 + v8786)
   t86 = (v8883 - v8890)
   t87 = (v8900 + v8892)
   t88 = (v8924 * v8926)
   t89 = (v8928 - v8916)
   t90 = (v8958 * v8926)
   t91 = (v8954 - v8944)
   t92 = (v8960 - v8944)
   t93 = -(v8687)
   t94 = (v8676 + v9122)
   t95 = (v8682 + v9122)
   t96 = (v9225 & v9227)
   t97 = (v9229 + v9229)
   t98 = (v9227 + v9244)
   t99 = (v9246 - v9236)
  t100 = (v9248 & v9258)
  t101 = (v9267 >> 0x2a)
  t102 = (v9227 >> 0x29)
  t103 = zext<?>(v9283)
  t104 = zext<?>(v9299)
  t105 = (v9250 & v9258)
  t106 = zext<?>(v9323)
  t107 = zext<?>(v9332)
  t108 = (v9333 << 0x2a)
  t109 = (v9341 | v9308)
  t110 = (v9355 * v9357)
  t111 = (v9359 - v9348)
  t112 = (v9383 * v9357)
  t113 = (v9385 - v9375)
  t114 = (v9705 * v3042)
  t115 = -(v9401)
  t116 = (v9707 - v9401)
  t117 = (v9834 + v2805)
  t118 = (v9851 - v9841)
  t119 = (v9866 + v9858)
  t120 = (v10018 * v10020)
  t121 = (v10051 - v9841)
  t122 = (v10053 + v10061)
  t123 = (v10069 * v10061)
  t124 = (v10071 + v10053)
  t125 = (v10095 + v9841)
  t126 = -(v10173)
  t127 = (v10222 * v10224)
  t128 = (v10226 + v10053)
  t129 = (v10244 * v10224)
  t130 = -(v10250)
  t131 = (v10246 - v10250)
  t132 = (v10276 - v10274)
  t133 = (v10286 + v10278)
  t134 = (v10322 + v10049)
  t135 = (v10366 + v10049)
  t136 = (v10886 * v10884)
  t137 = (v10892 >> 0x20)
  t138 = (v10901 >> 0x3c)
  t139 = (v10894 >> (zext<64>(extract<7:0>(v10903)) & 0x3f))
  t140 = (v10910 ^ v10888)
  t141 = (v10919 * v10884)
  t142 = (v10926 ^ v10726)
  t143 = (v10952 * v10930)
  t144 = (v10958 ^ v10954)
  t145 = (v10960 * v10882)
  t146 = (v10971 * v10930)
  t147 = (v10977 ^ v10726)
  t148 = (v10979 ^ v10973)
  t149 = (v10917 * v10930)
  t150 = (v10997 - v10993)
  t151 = extract<63:56>(v2048)
  t152 = extract<55:48>(v2048)
  t153 = extract<47:40>(v2048)
  t154 = extract<39:32>(v2048)
  t155 = extract<31:24>(v2048)
  t156 = extract<23:16>(v2048)
  t157 = extract<15:8>(v2048)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2054)
  t166 = extract<55:48>(v2054)
  t167 = extract<47:40>(v2054)
  t168 = extract<39:32>(v2054)
  t169 = extract<31:24>(v2054)
  t170 = extract<23:16>(v2054)
  t171 = extract<15:8>(v2054)
  t172 = extract<63:56>(v2058)
  t173 = extract<55:48>(v2058)
  t174 = extract<47:40>(v2058)
  t175 = extract<39:32>(v2058)
  t176 = extract<31:24>(v2058)
  t177 = extract<23:16>(v2058)
  t178 = extract<15:8>(v2058)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2053)
  t194 = extract<55:48>(v2053)
  t195 = extract<47:40>(v2053)
  t196 = extract<39:32>(v2053)
  t197 = extract<31:24>(v2053)
  t198 = extract<23:16>(v2053)
  t199 = extract<15:8>(v2053)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2057)
  t208 = extract<55:48>(v2057)
  t209 = extract<47:40>(v2057)
  t210 = extract<39:32>(v2057)
  t211 = extract<31:24>(v2057)
  t212 = extract<23:16>(v2057)
  t213 = extract<15:8>(v2057)
  t214 = extract<63:56>(v2403)
  t215 = extract<55:48>(v2403)
  t216 = extract<47:40>(v2403)
  t217 = extract<39:32>(v2403)
  t218 = extract<31:24>(v2403)
  t219 = extract<23:16>(v2403)
  t220 = extract<15:8>(v2403)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2805)
  t236 = extract<55:48>(v2805)
  t237 = extract<47:40>(v2805)
  t238 = extract<39:32>(v2805)
  t239 = extract<31:24>(v2805)
  t240 = extract<23:16>(v2805)
  t241 = extract<15:8>(v2805)
  t242 = extract<63:56>(v2902)
  t243 = extract<55:48>(v2902)
  t244 = extract<47:40>(v2902)
  t245 = extract<39:32>(v2902)
  t246 = extract<31:24>(v2902)
  t247 = extract<23:16>(v2902)
  t248 = extract<15:8>(v2902)
  t249 = extract<63:56>(v2951)
  t250 = extract<55:48>(v2951)
  t251 = extract<47:40>(v2951)
  t252 = extract<39:32>(v2951)
  t253 = extract<31:24>(v2951)
  t254 = extract<23:16>(v2951)
  t255 = extract<15:8>(v2951)
  t256 = extract<63:56>(v2964)
  t257 = extract<55:48>(v2964)
  t258 = extract<47:40>(v2964)
  t259 = extract<39:32>(v2964)
  t260 = extract<31:24>(v2964)
  t261 = extract<23:16>(v2964)
  t262 = extract<15:8>(v2964)
  t263 = extract<63:56>(v2990)
  t264 = extract<55:48>(v2990)
  t265 = extract<47:40>(v2990)
  t266 = extract<39:32>(v2990)
  t267 = extract<31:24>(v2990)
  t268 = extract<23:16>(v2990)
  t269 = extract<15:8>(v2990)
  t270 = extract<63:56>(v3003)
  t271 = extract<55:48>(v3003)
  t272 = extract<47:40>(v3003)
  t273 = extract<39:32>(v3003)
  t274 = extract<31:24>(v3003)
  t275 = extract<23:16>(v3003)
  t276 = extract<15:8>(v3003)
  t277 = extract<63:56>(v3042)
  t278 = extract<55:48>(v3042)
  t279 = extract<47:40>(v3042)
  t280 = extract<39:32>(v3042)
  t281 = extract<31:24>(v3042)
  t282 = extract<23:16>(v3042)
  t283 = extract<15:8>(v3042)
  t284 = extract<63:56>(v3068)
  t285 = extract<55:48>(v3068)
  t286 = extract<47:40>(v3068)
  t287 = extract<39:32>(v3068)
  t288 = extract<31:24>(v3068)
  t289 = extract<23:16>(v3068)
  t290 = extract<15:8>(v3068)
  t291 = extract<63:56>(v3081)
  t292 = extract<55:48>(v3081)
  t293 = extract<47:40>(v3081)
  t294 = extract<39:32>(v3081)
  t295 = extract<31:24>(v3081)
  t296 = extract<23:16>(v3081)
  t297 = extract<15:8>(v3081)
  t298 = extract<63:56>(v3094)
  t299 = extract<55:48>(v3094)
  t300 = extract<47:40>(v3094)
  t301 = extract<39:32>(v3094)
  t302 = extract<31:24>(v3094)
  t303 = extract<23:16>(v3094)
  t304 = extract<15:8>(v3094)
  t305 = extract<63:56>(v3107)
  t306 = extract<55:48>(v3107)
  t307 = extract<47:40>(v3107)
  t308 = extract<39:32>(v3107)
  t309 = extract<31:24>(v3107)
  t310 = extract<23:16>(v3107)
  t311 = extract<15:8>(v3107)
  t312 = extract<63:56>(v2949)
  t313 = extract<55:48>(v2949)
  t314 = extract<47:40>(v2949)
  t315 = extract<39:32>(v2949)
  t316 = extract<31:24>(v2949)
  t317 = extract<23:16>(v2949)
  t318 = extract<15:8>(v2949)
  t319 = extract<63:56>(v4850)
  t320 = extract<55:48>(v4850)
  t321 = extract<47:40>(v4850)
  t322 = extract<39:32>(v4850)
  t323 = extract<31:24>(v4850)
  t324 = extract<23:16>(v4850)
  t325 = extract<15:8>(v4850)
  t326 = extract<63:56>(v4482)
  t327 = extract<55:48>(v4482)
  t328 = extract<47:40>(v4482)
  t329 = extract<39:32>(v4482)
  t330 = extract<31:24>(v4482)
  t331 = extract<23:16>(v4482)
  t332 = extract<15:8>(v4482)
  t333 = extract<63:56>(v8382)
  t334 = extract<55:48>(v8382)
  t335 = extract<47:40>(v8382)
  t336 = extract<39:32>(v8382)
  t337 = extract<31:24>(v8382)
  t338 = extract<23:16>(v8382)
  t339 = extract<15:8>(v8382)
  t340 = (extract<31:0>(v8674) >> 0x1)
  t341 = extract<63:56>(v8862)
  t342 = extract<55:48>(v8862)
  t343 = extract<47:40>(v8862)
  t344 = extract<39:32>(v8862)
  t345 = extract<31:24>(v8686)
  t346 = extract<23:16>(v8686)
  t347 = extract<15:8>(v8686)
  t348 = (extract<31:0>(v9276) & 0x2ec42b)
  t349 = (v9260 - v9244)
  t350 = (extract<31:0>(v9269) + zext<?>(v9293))
  t351 = (v9260 - v9308)
  t352 = (v9299 - (v9283 + zext<?>(v9317)))
  t353 = (v9323 + 0x176215)
  t354 = extract<63:56>(v9601)
  t355 = extract<55:48>(v9601)
  t356 = extract<47:40>(v9601)
  t357 = extract<39:32>(v9601)
  t358 = extract<63:56>(v9086)
  t359 = extract<55:48>(v9086)
  t360 = extract<47:40>(v9086)
  t361 = extract<39:32>(v9086)
  t362 = extract<31:24>(v9086)
  t363 = extract<23:16>(v9086)
  t364 = extract<15:8>(v9086)
  t365 = extract<63:56>(v9217)
  t366 = extract<55:48>(v9217)
  t367 = extract<47:40>(v9217)
  t368 = extract<39:32>(v9217)
  t369 = extract<63:56>(v9811)
  t370 = extract<55:48>(v9811)
  t371 = extract<47:40>(v9811)
  t372 = extract<39:32>(v9811)
  t373 = extract<31:24>(v9811)
  t374 = extract<23:16>(v9811)
  t375 = extract<15:8>(v9811)
  t376 = extract<63:56>(v10030)
  t377 = extract<55:48>(v10030)
  t378 = extract<47:40>(v10030)
  t379 = extract<39:32>(v10030)
  t380 = extract<31:24>(v10030)
  t381 = extract<23:16>(v10030)
  t382 = extract<15:8>(v10030)
  t383 = extract<63:56>(v10113)
  t384 = extract<55:48>(v10113)
  t385 = extract<47:40>(v10113)
  t386 = extract<39:32>(v10113)
  t387 = extract<31:24>(v10113)
  t388 = extract<23:16>(v10113)
  t389 = extract<15:8>(v10113)
  t390 = extract<63:56>(v10203)
  t391 = extract<55:48>(v10203)
  t392 = extract<47:40>(v10203)
  t393 = extract<39:32>(v10203)
  t394 = extract<31:24>(v10203)
  t395 = extract<23:16>(v10203)
  t396 = extract<15:8>(v10203)
  t397 = extract<63:56>(v10470)
  t398 = extract<55:48>(v10470)
  t399 = extract<47:40>(v10470)
  t400 = extract<39:32>(v10470)
  t401 = extract<31:24>(v10470)
  t402 = extract<23:16>(v10470)
  t403 = extract<15:8>(v10470)
  t404 = extract<63:56>(v10732)
  t405 = extract<55:48>(v10732)
  t406 = extract<47:40>(v10732)
  t407 = extract<39:32>(v10732)
  t408 = extract<31:24>(v10732)
  t409 = extract<23:16>(v10732)
  t410 = extract<15:8>(v10732)
  t411 = extract<63:56>(v10708)
  t412 = extract<55:48>(v10708)
  t413 = extract<47:40>(v10708)
  t414 = extract<39:32>(v10708)
  t415 = extract<63:56>(v10730)
  t416 = extract<55:48>(v10730)
  t417 = extract<47:40>(v10730)
  t418 = extract<39:32>(v10730)
  t419 = extract<31:24>(v10730)
  t420 = extract<23:16>(v10730)
  t421 = extract<15:8>(v10730)
  t422 = extract<63:56>(v10716)
  t423 = extract<55:48>(v10716)
  t424 = extract<47:40>(v10716)
  t425 = extract<39:32>(v10716)
  t426 = extract<31:24>(v10716)
  t427 = extract<23:16>(v10716)
  t428 = extract<15:8>(v10716)
  t429 = extract<63:56>(v10748)
  t430 = extract<55:48>(v10748)
  t431 = extract<47:40>(v10748)
  t432 = extract<39:32>(v10748)
  t433 = extract<31:24>(v10748)
  t434 = extract<23:16>(v10748)
  t435 = extract<15:8>(v10748)
  t436 = extract<63:56>(v10738)
  t437 = extract<55:48>(v10738)
  t438 = extract<47:40>(v10738)
  t439 = extract<39:32>(v10738)
  t440 = extract<31:24>(v10738)
  t441 = extract<23:16>(v10738)
  t442 = extract<15:8>(v10738)
  t443 = extract<63:56>(v10746)
  t444 = extract<55:48>(v10746)
  t445 = extract<47:40>(v10746)
  t446 = extract<39:32>(v10746)
  t447 = extract<31:24>(v10746)
  t448 = extract<23:16>(v10746)
  t449 = extract<15:8>(v10746)
  t450 = extract<7:0>(v10999)
  t451 = (0x2 * extract<7:0>(v10999))
  t452 = (0x3 * extract<7:0>(v10999))
  t453 = (0x4 * extract<7:0>(v10999))
  t454 = (0x5 * extract<7:0>(v10999))
  t455 = (0x6 * extract<7:0>(v10999))
  t456 = (0x7 * extract<7:0>(v10999))
  t457 = (0x8 * extract<7:0>(v10999))
  t458 = (0x9 * extract<7:0>(v10999))
  t459 = (0xa * extract<7:0>(v10999))
  t460 = (0xb * extract<7:0>(v10999))
  t461 = (0xc * extract<7:0>(v10999))
  t462 = (0xd * extract<7:0>(v10999))
  t463 = (0xe * extract<7:0>(v10999))
  t464 = (0xf * extract<7:0>(v10999))
  t465 = (0x10 * extract<7:0>(v10999))
  t466 = (0x11 * extract<7:0>(v10999))
  t467 = (0x12 * extract<7:0>(v10999))
  t468 = (0x13 * extract<7:0>(v10999))
  t469 = (0x14 * extract<7:0>(v10999))
  t470 = (0x15 * extract<7:0>(v10999))
  t471 = (0x16 * extract<7:0>(v10999))
  t472 = (0x17 * extract<7:0>(v10999))
  t473 = (0x18 * extract<7:0>(v10999))
  t474 = (0x19 * extract<7:0>(v10999))
  t475 = (0x1a * extract<7:0>(v10999))
  t476 = (0x1b * extract<7:0>(v10999))
  t477 = (0x1c * extract<7:0>(v10999))
  t478 = (0x1d * extract<7:0>(v10999))
  t479 = (0x1e * extract<7:0>(v10999))
  t480 = (0x1f * extract<7:0>(v10999))
  t481 = (0x20 * extract<7:0>(v10999))
  t482 = (0x21 * extract<7:0>(v10999))
  t483 = (0x22 * extract<7:0>(v10999))
  t484 = (0x23 * extract<7:0>(v10999))
  t485 = (0x24 * extract<7:0>(v10999))
  t486 = (0x25 * extract<7:0>(v10999))
  t487 = (0x26 * extract<7:0>(v10999))
  t488 = (0x27 * extract<7:0>(v10999))
  t489 = (0x28 * extract<7:0>(v10999))
  t490 = (0x29 * extract<7:0>(v10999))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d587e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14289c269: mov rbp, rsp
    rbp = v2770;

    // 0x14289c273: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14289c27e: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14289c286: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14289c292: mov rsi, rax
    rsi = v2805;

    // 0x14289c295: mov rcx, rax
    rcx = v2805;

    // 0x14289c29f: sub rsi, r9
    rsi = t1;

    // 0x14289c2c5: mov r10, rdx
    r10 = v2865;

    // 0x14289c2e4: sub rdx, rcx
    rdx = t2;

    // 0x14289c2e7: mov rax, rdx
    rax = v2902;

    // 0x14289c2ea: mov r15, rdx
    r15 = v2902;

    // 0x14289c2f1: sub rax, rdi
    rax = t3;

    // 0x14289c2fe: add r8, rax
    r8 = t4;

    // 0x14289c301: mov rax, r10
    rax = v2867;

    // 0x14289c308: mov r13, rsi
    r13 = v2826;

    // 0x14289c30b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14289c314: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14289c32c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14289c335: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14289c344: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14289c350: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14289c35f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14289c36e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14289c37d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14289c38c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14289c39b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14289c3aa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14289c3c7: mov r9, rcx
    r9 = v3120;

    // 0x14289c3ca: mov rdx, rcx
    rdx = v3120;

    // 0x14289c3cd: xor r9, rax
    r9 = v3122;

    // 0x14289c3d4: mov rcx, r9
    rcx = v3135;

    // 0x14289c3db: mov rsi, r9
    rsi = v3135;

    // 0x14289c3ef: mov r11, rdx
    r11 = v3126;

    // 0x14289c3f2: xor r11, r10
    r11 = v3164;

    // 0x14289c3f9: mov rcx, r11
    rcx = v3175;

    // 0x14289c400: mov rbx, r11
    rbx = v3175;

    // 0x14289c439: mov r10, rdx
    r10 = v3126;

    // 0x14289c43c: xor r10, rax
    r10 = v3242;

    // 0x14289c443: mov rcx, r10
    rcx = v3264;

    // 0x14289c44a: mov r11, r10
    r11 = v3264;

    // 0x14289c474: or rcx, r9
    rcx = v3235;

    // 0x14289c484: mov r10, rdx
    r10 = v3126;

    // 0x14289c487: xor r10, r9
    r10 = v3347;

    // 0x14289c48e: mov rcx, r10
    rcx = v3358;

    // 0x14289c495: mov r11, r10
    r11 = v3358;

    // 0x14289c4c0: mov rsi, r13
    rsi = v2949;

    // 0x14289c4c7: add rdi, r13
    rdi = t5;

    // 0x14289c4d4: add rax, rdi
    rax = t6;

    // 0x14289c4d7: imul r8, rcx
    r8 = v2935;

    // 0x14289c4db: mov r13, rcx
    r13 = v3419;

    // 0x14289c4e2: add rax, r8
    rax = t7;

    // 0x14289c4f2: mov rcx, r15
    rcx = v2912;

    // 0x14289c4f5: sub rcx, r10
    rcx = t8;

    // 0x14289c502: add r8, rcx
    r8 = t9;

    // 0x14289c51c: mov r11, rcx
    r11 = v3517;

    // 0x14289c51f: mov rdx, rcx
    rdx = v3517;

    // 0x14289c522: xor r11, rax
    r11 = v3519;

    // 0x14289c529: mov rcx, r11
    rcx = v3532;

    // 0x14289c530: mov rdi, r11
    rdi = v3532;

    // 0x14289c544: mov r14, rdx
    r14 = v3523;

    // 0x14289c547: xor r14, rbx
    r14 = v3561;

    // 0x14289c54e: mov rcx, r14
    rcx = v3572;

    // 0x14289c555: mov r9, r14
    r9 = v3572;

    // 0x14289c58e: mov r11, rdx
    r11 = v3523;

    // 0x14289c591: xor r11, rdi
    r11 = v3639;

    // 0x14289c598: mov rcx, r11
    rcx = v3661;

    // 0x14289c59f: mov rbx, r11
    rbx = v3661;

    // 0x14289c5c2: or rcx, rax
    rcx = v3632;

    // 0x14289c5d6: mov r11, rdx
    r11 = v3523;

    // 0x14289c5d9: xor r11, rax
    r11 = v3744;

    // 0x14289c5e0: mov rcx, r11
    rcx = v3755;

    // 0x14289c5e7: mov r14, r11
    r14 = v3755;

    // 0x14289c61b: add r10, rsi
    r10 = t10;

    // 0x14289c628: add rax, r10
    rax = t11;

    // 0x14289c630: imul r8, rbx
    r8 = v3503;

    // 0x14289c634: add rax, r8
    rax = t12;

    // 0x14289c641: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2807;

    // 0x14289c648: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3016;

    // 0x14289c669: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2865;

    // 0x14289c683: mov r8, rdx
    r8 = v3944;

    // 0x14289c686: xor r8, rax
    r8 = v3946;

    // 0x14289c68d: mov rcx, r8
    rcx = v3957;

    // 0x14289c69b: mov r12, r8
    r12 = v3957;

    // 0x14289c6b2: mov r13, rdx
    r13 = v3944;

    // 0x14289c6b5: xor r13, r8
    r13 = v4004;

    // 0x14289c6bc: mov rcx, r13
    rcx = v4015;

    // 0x14289c6c3: mov r10, r13
    r10 = v4015;

    // 0x14289c6e5: mov r11, rdx
    r11 = v3944;

    // 0x14289c6e8: xor r11, rax
    r11 = v4066;

    // 0x14289c6ef: mov rcx, r11
    rcx = v4077;

    // 0x14289c6f6: mov r13, r11
    r13 = v4077;

    // 0x14289c731: mov r8, rsi
    r8 = v3883;

    // 0x14289c736: mov rcx, r10
    rcx = v4135;

    // 0x14289c739: or rcx, r9
    rcx = v4108;

    // 0x14289c74a: xor rdx, r11
    rdx = v4171;

    // 0x14289c751: mov rcx, rdx
    rcx = v4180;

    // 0x14289c758: mov rax, rdx
    rax = v4180;

    // 0x14289c783: mov rcx, rax
    rcx = v4240;

    // 0x14289c79c: imul r15, rbx
    r15 = v3928;

    // 0x14289c7ab: add r13, rax
    r13 = v4297;

    // 0x14289c7f0: add rcx, rdx
    rcx = v4363;

    // 0x14289c80e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2805;

    // 0x14289c81c: sub rcx, rdx
    rcx = t13;

    // 0x14289c81f: add rcx, rax
    rcx = t14;

    // 0x14289c82c: add rax, rcx
    rax = t15;

    // 0x14289c82f: imul rax, rbx
    rax = v4427;

    // 0x14289c833: mov rcx, rdx
    rcx = v4407;

    // 0x14289c83d: add rax, rcx
    rax = t16;

    // 0x14289c84d: mov r13, r8
    r13 = v4151;

    // 0x14289c850: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2902;

    // 0x14289c854: sub rcx, rbx
    rcx = t17;

    // 0x14289c861: add r8, rcx
    r8 = t18;

    // 0x14289c876: mov r14, rdi
    r14 = v4494;

    // 0x14289c879: xor r14, rax
    r14 = v4496;

    // 0x14289c880: mov rcx, r14
    rcx = v4507;

    // 0x14289c887: mov rsi, r14
    rsi = v4507;

    // 0x14289c89b: mov r15, rdi
    r15 = v4494;

    // 0x14289c89e: xor r15, rdx
    r15 = v4536;

    // 0x14289c8a5: mov rcx, r15
    rcx = v4547;

    // 0x14289c8ac: mov r12, r15
    r12 = v4547;

    // 0x14289c8e5: mov r14, rdi
    r14 = v4494;

    // 0x14289c8e8: xor r14, rax
    r14 = v4614;

    // 0x14289c8ef: mov rcx, r14
    rcx = v4636;

    // 0x14289c8f6: mov r15, r14
    r15 = v4636;

    // 0x14289c919: or rcx, rdx
    rcx = v4607;

    // 0x14289c929: xor rdi, rdx
    rdi = v4708;

    // 0x14289c930: mov rcx, rdi
    rcx = v4717;

    // 0x14289c937: mov r15, rdi
    r15 = v4717;

    // 0x14289c960: or r11, r9
    r11 = v4108;

    // 0x14289c965: or r11, r10
    r11 = v4135;

    // 0x14289c96e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3804;

    // 0x14289c972: or rcx, qword ptr [rbp - 0x70]
    rcx = v3724;

    // 0x14289c97d: mov rax, qword ptr [rbp - 0x38]
    rax = v2949;

    // 0x14289c981: add rax, rbx
    rax = t19;

    // 0x14289c98e: add rcx, rax
    rcx = t20;

    // 0x14289c991: mov rdx, rcx
    rdx = v4850;

    // 0x14289c99b: mov rax, r14
    rax = v4831;

    // 0x14289c99e: or rax, rsi
    rax = v4783;

    // 0x14289c9a8: imul rax, r8
    rax = v4482;

    // 0x14289c9ac: mov rcx, rsi
    rcx = v4783;

    // 0x14289c9af: imul rcx, r8
    rcx = v4482;

    // 0x14289c9b6: mov r12, qword ptr [rbp - 0x48]
    r12 = v3419;

    // 0x14289c9be: add rax, rdx
    rax = t21;

    // 0x14289c9c1: add rax, rcx
    rax = v4915;

    // 0x14289c9c4: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14289c9e0: mov r10, qword ptr [rbp - 0x30]
    r10 = v2902;

    // 0x14289c9e4: sub r10, rdi
    r10 = t22;

    // 0x14289c9f1: mov rdx, rbx
    rdx = v4939;

    // 0x14289c9f4: xor rdx, rax
    rdx = v4960;

    // 0x14289c9fb: mov rcx, rdx
    rcx = v4971;

    // 0x14289ca02: mov r9, rdx
    r9 = v4971;

    // 0x14289ca16: add r8, r10
    r8 = t23;

    // 0x14289ca2a: mov r10, rbx
    r10 = v4939;

    // 0x14289ca2d: xor r10, rax
    r10 = v5021;

    // 0x14289ca34: mov rcx, r10
    rcx = v5032;

    // 0x14289ca3b: mov rdx, r10
    rdx = v5032;

    // 0x14289ca59: mov r10, rbx
    r10 = v4939;

    // 0x14289ca5c: xor r10, rax
    r10 = v5079;

    // 0x14289ca63: mov rcx, r10
    rcx = v5090;

    // 0x14289ca6a: mov r11, r10
    r11 = v5090;

    // 0x14289caa5: mov r10, rbx
    r10 = v4939;

    // 0x14289caa8: xor r10, rax
    r10 = v5162;

    // 0x14289caaf: mov rcx, r10
    rcx = v5173;

    // 0x14289cab6: mov r11, r10
    r11 = v5173;

    // 0x14289cb29: add rdi, qword ptr [rbp - 0x38]
    rdi = t24;

    // 0x14289cb2d: or r14, rcx
    r14 = v5348;

    // 0x14289cb37: imul r14, r8
    r14 = v5002;

    // 0x14289cb3b: imul r8, rcx
    r8 = v5002;

    // 0x14289cb42: add rdi, r14
    rdi = t25;

    // 0x14289cb4f: add rcx, rdi
    rcx = t26;

    // 0x14289cb56: add rcx, r8
    rcx = v5418;

    // 0x14289cb93: mov r10, rsi
    r10 = v5455;

    // 0x14289cb9d: mov r9, rcx
    r9 = v5527;

    // 0x14289ccd8: mov r11, qword ptr [rbp - 0x38]
    r11 = v5455;

    // 0x14289cce4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5518;

    // 0x14289cceb: mov r15, rdx
    r15 = v6080;

    // 0x14289ccf5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2807;

    // 0x14289cd02: mov r8, qword ptr [rbp - 0x30]
    r8 = v5527;

    // 0x14289cd82: mov rax, qword ptr [rbp - 0x120]
    rax = v5910;

    // 0x14289cd89: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5816;

    // 0x14289cdae: mov r10, rax
    r10 = v6307;

    // 0x14289cdec: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5884;

    // 0x14289cf9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6934;

    // 0x14289cfac: mov r11, rcx
    r11 = v7156;

    // 0x14289cfaf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4494;

    // 0x14289cfba: mov r8, qword ptr [rbp - 0x68]
    r8 = v4939;

    // 0x14289cfc4: mov rsi, rcx
    rsi = v7165;

    // 0x14289cfc7: mov r9, rcx
    r9 = v7165;

    // 0x14289cfdf: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5295;

    // 0x14289cfea: mov r14, rdx
    r14 = v7228;

    // 0x14289cff3: or rax, rsi
    rax = v7248;

    // 0x14289cff9: mov rsi, r9
    rsi = v7189;

    // 0x14289d008: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5438;

    // 0x14289d035: or rax, rdx
    rax = v7344;

    // 0x14289d03f: sub rdx, rax
    rdx = v7367;

    // 0x14289d045: mov r9, qword ptr [rbp - 0x90]
    r9 = v5374;

    // 0x14289d04c: mov rcx, r9
    rcx = v7385;

    // 0x14289d04f: imul rcx, rdx
    rcx = v7369;

    // 0x14289d056: mov r13, qword ptr [rbp - 0x98]
    r13 = v5348;

    // 0x14289d05d: imul rdx, r13
    rdx = v7369;

    // 0x14289d064: mov r14, qword ptr [rbp - 0x48]
    r14 = v3419;

    // 0x14289d06c: add rdx, rax
    rdx = v7393;

    // 0x14289d06f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14289d086: mov r8, rdi
    r8 = v7293;

    // 0x14289d08d: mov rax, qword ptr [rbp - 0xa0]
    rax = v4482;

    // 0x14289d094: imul r9, rax
    r9 = v7461;

    // 0x14289d098: imul rax, r13
    rax = v7461;

    // 0x14289d09f: add r9, qword ptr [rbp - 0xa8]
    r9 = t27;

    // 0x14289d0aa: add r9, rax
    r9 = v7479;

    // 0x14289d0fb: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2977;

    // 0x14289d102: mov rsi, r9
    rsi = v7633;

    // 0x14289d10c: mov rcx, rsi
    rcx = v7644;

    // 0x14289d113: mov rdx, rsi
    rdx = v7644;

    // 0x14289d127: mov r8, r9
    r8 = v7633;

    // 0x14289d131: mov rcx, r8
    rcx = v7684;

    // 0x14289d138: mov r10, r8
    r10 = v7684;

    // 0x14289d15a: mov rdi, r9
    rdi = v7633;

    // 0x14289d164: mov rcx, rdi
    rcx = v7746;

    // 0x14289d16b: mov rax, rdi
    rax = v7746;

    // 0x14289d189: mov rdi, r9
    rdi = v7633;

    // 0x14289d193: mov rcx, rdi
    rcx = v7804;

    // 0x14289d19a: mov r8, rdi
    r8 = v7804;

    // 0x14289d1f1: mov r8, r9
    r8 = v7633;

    // 0x14289d1fb: mov rcx, r8
    rcx = v7924;

    // 0x14289d202: mov rdi, r8
    rdi = v7924;

    // 0x14289d228: mov r9, rdx
    r9 = v7988;

    // 0x14289d235: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t28;

    // 0x14289d247: mov r8, rsi
    r8 = v7994;

    // 0x14289d24a: xor r8, rdx
    r8 = t29;

    // 0x14289d24d: imul r8, rdx
    r8 = t30;

    // 0x14289d251: mov rcx, r8
    rcx = v8009;

    // 0x14289d254: shr rcx, 0x3c
    rcx = t31;

    // 0x14289d258: mov rdi, r8
    rdi = v8009;

    // 0x14289d25b: shr rdi, 0x20
    rdi = t32;

    // 0x14289d25f: shr rdi, cl
    rdi = t33;

    // 0x14289d265: mov rbx, r9
    rbx = v8038;

    // 0x14289d26c: xor rdi, r8
    rdi = t34;

    // 0x14289d26f: imul rdi, rdx
    rdi = t35;

    // 0x14289d27d: mov r8, rsi
    r8 = v7994;

    // 0x14289d280: xor r8, rdx
    r8 = t36;

    // 0x14289d283: imul r8, rdx
    r8 = t37;

    // 0x14289d287: mov rcx, r8
    rcx = v8080;

    // 0x14289d28a: shr rcx, 0x3c
    rcx = t38;

    // 0x14289d28e: mov r10, r8
    r10 = v8080;

    // 0x14289d291: shr r10, 0x20
    r10 = t39;

    // 0x14289d295: shr r10, cl
    r10 = t40;

    // 0x14289d298: xor r10, r8
    r10 = t41;

    // 0x14289d29b: imul r10, rdx
    r10 = t42;

    // 0x14289d29f: xor rdi, r10
    rdi = t43;

    // 0x14289d2ac: xor rdx, rdi
    rdx = t44;

    // 0x14289d2b9: mov r9, rsi
    r9 = v7994;

    // 0x14289d2bc: xor r9, r8
    r9 = t45;

    // 0x14289d2bf: imul r9, r8
    r9 = t46;

    // 0x14289d2c3: mov rcx, r9
    rcx = v8147;

    // 0x14289d2c6: shr rcx, 0x3c
    rcx = t47;

    // 0x14289d2ca: mov rdi, r9
    rdi = v8147;

    // 0x14289d2cd: shr rdi, 0x20
    rdi = t48;

    // 0x14289d2d1: shr rdi, cl
    rdi = t49;

    // 0x14289d2d4: xor rdi, r9
    rdi = t50;

    // 0x14289d2d7: imul rdi, r8
    rdi = t51;

    // 0x14289d2db: xor rdi, r10
    rdi = t52;

    // 0x14289d2e8: mov r9, rsi
    r9 = v7994;

    // 0x14289d2eb: xor r9, r8
    r9 = t53;

    // 0x14289d2ee: imul r9, r8
    r9 = t54;

    // 0x14289d2f2: mov rcx, r9
    rcx = v8205;

    // 0x14289d2f5: shr rcx, 0x3c
    rcx = t55;

    // 0x14289d2f9: mov r11, r9
    r11 = v8205;

    // 0x14289d2fc: shr r11, 0x20
    r11 = t56;

    // 0x14289d300: shr r11, cl
    r11 = t57;

    // 0x14289d30d: xor rcx, rdi
    rcx = t58;

    // 0x14289d310: or rcx, rdx
    rcx = t59;

    // 0x14289d313: xor r11, r9
    r11 = t60;

    // 0x14289d316: imul r11, r8
    r11 = t61;

    // 0x14289d31a: xor r11, r10
    r11 = t62;

    // 0x14289d327: xor rdx, r11
    rdx = t63;

    // 0x14289d32e: mov r8, qword ptr [rbp - 0x78]
    r8 = v2807;

    // 0x14289d349: sub r11, rax
    r11 = v8303;

    // 0x14289d352: or rdx, rcx
    rdx = t64;

    // 0x14289d355: sete dil
    rdi = t65;

    // 0x14289d363: xor rsi, rdx
    rsi = t66;

    // 0x14289d366: imul rsi, rdx
    rsi = t67;

    // 0x14289d36a: mov rcx, rsi
    rcx = v8342;

    // 0x14289d36d: shr rcx, 0x3c
    rcx = t68;

    // 0x14289d371: mov r9, rsi
    r9 = v8342;

    // 0x14289d374: shr r9, 0x20
    r9 = t69;

    // 0x14289d378: shr r9, cl
    r9 = t70;

    // 0x14289d37b: xor r9, rsi
    r9 = t71;

    // 0x14289d37e: imul r9, rdx
    r9 = t72;

    // 0x14289d382: xor r9, r10
    r9 = t73;

    // 0x14289d38c: add r11, rax
    r11 = v8277;

    // 0x14289d38f: mov rax, r9
    rax = v8382;

    // 0x14289d392: sub rax, r11
    rax = v8408;

    // 0x14289d39f: add rsi, rax
    rsi = t74;

    // 0x14289d3a2: mov rax, qword ptr [rbp - 0x80]
    rax = v4240;

    // 0x14289d3a9: mov rcx, r15
    rcx = v7429;

    // 0x14289d3b2: mov r9, rdi
    r9 = v8439;

    // 0x14289d3b5: add rsi, r11
    rsi = v8400;

    // 0x14289d3ba: mov rdx, r14
    rdx = v7415;

    // 0x14289d3c1: mov rbx, rax
    rbx = v8460;

    // 0x14289d3d5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3126;

    // 0x14289d3dc: xor rdi, rax
    rdi = v8498;

    // 0x14289d3e3: mov rcx, rdi
    rcx = v8509;

    // 0x14289d3ea: mov r10, rdi
    r10 = v8509;

    // 0x14289d41d: sub rax, rsi
    rax = v8587;

    // 0x14289d424: mov rcx, r10
    rcx = v8569;

    // 0x14289d427: sub rcx, rsi
    rcx = v8601;

    // 0x14289d42a: sub rcx, rax
    rcx = v8603;

    // 0x14289d43a: add rsi, qword ptr [rbp - 0x118]
    rsi = v2792;

    // 0x14289d441: add rsi, rax
    rsi = v8629;

    // 0x14289d464: mov r12, qword ptr [rbp - 0x60]
    r12 = v2990;

    // 0x14289d468: imul r15, r12
    r15 = t75;

    // 0x14289d476: imul r14, r12
    r14 = t76;

    // 0x14289d47a: shr r12d, cl
    r12 = t77;

    // 0x14289d47d: mov rsi, rdx
    rsi = v8469;

    // 0x14289d484: add rax, r10
    rax = v8647;

    // 0x14289d498: add rax, qword ptr [rbp - 0xc0]
    rax = t78;

    // 0x14289d49f: sub rax, r12
    rax = t79;

    // 0x14289d4ac: add rcx, rax
    rcx = t80;

    // 0x14289d4b9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2951;

    // 0x14289d4bd: imul rax, rdi
    rax = t81;

    // 0x14289d4cb: imul rdx, rdi
    rdx = t82;

    // 0x14289d4cf: mov r13, r12
    r13 = v8687;

    // 0x14289d4d2: neg r13
    r13 = t83;

    // 0x14289d4d5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8285;

    // 0x14289d4e0: mov rdi, r13
    rdi = v8770;

    // 0x14289d4e3: sub rdi, rcx
    rdi = v8784;

    // 0x14289d4e6: add rax, rdi
    rax = t84;

    // 0x14289d4e9: add rdx, rdi
    rdx = t85;

    // 0x14289d4ec: add rcx, r12
    rcx = v8687;

    // 0x14289d4f3: add rcx, rax
    rcx = v8810;

    // 0x14289d4f6: sub rdx, rax
    rdx = v8802;

    // 0x14289d4f9: mov rax, rbx
    rax = v8478;

    // 0x14289d4fc: or rax, rsi
    rax = v8694;

    // 0x14289d507: add rdx, rcx
    rdx = v8822;

    // 0x14289d51e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3094;

    // 0x14289d525: sub rax, rdx
    rax = t86;

    // 0x14289d532: add rcx, rax
    rcx = t87;

    // 0x14289d539: mov r8, r10
    r8 = v8778;

    // 0x14289d53c: add rcx, rdx
    rcx = v8890;

    // 0x14289d549: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2964;

    // 0x14289d550: imul rax, rdx
    rax = t88;

    // 0x14289d554: sub rax, rcx
    rax = t89;

    // 0x14289d55b: add rax, rcx
    rax = v8916;

    // 0x14289d577: imul rdi, rdx
    rdi = t90;

    // 0x14289d57b: sub rcx, rax
    rcx = t91;

    // 0x14289d57e: mov rdx, rcx
    rdx = v8964;

    // 0x14289d589: sub rdi, rax
    rdi = t92;

    // 0x14289d58c: add rax, rdx
    rax = v8944;

    // 0x14289d58f: sub rdi, rdx
    rdi = v8989;

    // 0x14289d592: sub rcx, rdx
    rcx = v8964;

    // 0x14289d595: mov rdx, rdi
    rdx = v9005;

    // 0x14289d59d: add rax, rdx
    rax = v8997;

    // 0x14289d5a0: sub rcx, rdx
    rcx = v9013;

    // 0x14289d5a3: sub rdi, rdx
    rdi = v9005;

    // 0x14289d5ae: add rax, rcx
    rax = v9027;

    // 0x14289d5b1: sub rdi, rcx
    rdi = v9043;

    // 0x14289d5b8: add rdi, rax
    rdi = v9066;

    // 0x14289d5c5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3523;

    // 0x14289d5d0: sub rcx, r12
    rcx = t93;

    // 0x14289d5d7: add r12, rcx
    r12 = v8687;

    // 0x14289d5da: sub r13, rcx
    r13 = v8770;

    // 0x14289d5dd: add r15, r13
    r15 = t94;

    // 0x14289d5e0: add rax, r13
    rax = v9122;

    // 0x14289d5e3: add r14, r13
    r14 = t95;

    // 0x14289d5f1: add r12, r15
    r12 = v9114;

    // 0x14289d5f4: sub rax, r15
    rax = v9138;

    // 0x14289d5f7: sub r14, r15
    r14 = v9146;

    // 0x14289d5fe: add r12, rax
    r12 = v9169;

    // 0x14289d601: sub r14, rax
    r14 = v9185;

    // 0x14289d608: add r14, r12
    r14 = v9197;

    // 0x14289d615: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3003;

    // 0x14289d61c: and rax, rsi
    rax = t96;

    // 0x14289d61f: add rax, rax
    rax = t97;

    // 0x14289d62c: lea rcx, [rsi + rdx]
    rcx = t98;

    // 0x14289d630: mov r15, rcx
    r15 = v9246;

    // 0x14289d633: sub rcx, rax
    rcx = t99;

    // 0x14289d640: and r15, r12
    r15 = t100;

    // 0x14289d643: mov rax, rsi
    rax = v9227;

    // 0x14289d646: shr rax, 0x2a
    rax = t101;

    // 0x14289d64a: shr rsi, 0x29
    rsi = t102;

    // 0x14289d64e: and esi, 0x2ec42b
    rsi = t103;

    // 0x14289d657: adc eax, 0
    rax = t104;

    // 0x14289d65a: and rcx, r12
    rcx = t105;

    // 0x14289d660: sbb eax, esi
    rax = t106;

    // 0x14289d662: add eax, 0x176215
    rax = t107;

    // 0x14289d667: shl rax, 0x2a
    rax = t108;

    // 0x14289d66b: or rax, rcx
    rax = t109;

    // 0x14289d678: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3042;

    // 0x14289d67f: imul rcx, rdx
    rcx = t110;

    // 0x14289d683: sub rcx, rax
    rcx = t111;

    // 0x14289d68a: add rcx, rax
    rcx = v9348;

    // 0x14289d697: imul r15, rdx
    r15 = t112;

    // 0x14289d69b: sub r15, rcx
    r15 = t113;

    // 0x14289d6a2: add r15, rcx
    r15 = v9375;

    // 0x14289d6aa: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5518;

    // 0x14289d6b8: mov r9, qword ptr [rbp - 0x140]
    r9 = v5575;

    // 0x14289d6cb: mov rax, qword ptr [rbp - 0x38]
    rax = v6060;

    // 0x14289d6dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v6123;

    // 0x14289d6e3: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6080;

    // 0x14289d6ed: mov r10, rax
    r10 = v9457;

    // 0x14289d6f5: mov rax, rdx
    rax = v9500;

    // 0x14289d6fc: or r9, rax
    r9 = v9510;

    // 0x14289d717: mov r10, qword ptr [rbp - 0x150]
    r10 = v2673;

    // 0x14289d71e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8700;

    // 0x14289d725: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8862;

    // 0x14289d75b: or r9, rax
    r9 = v9685;

    // 0x14289d776: imul rdi, qword ptr [rbp - 0x100]
    rdi = t114;

    // 0x14289d77e: sub rsi, r15
    rsi = t115;

    // 0x14289d781: mov rax, rsi
    rax = v9711;

    // 0x14289d789: sub rdi, r15
    rdi = t116;

    // 0x14289d78c: add r15, rax
    r15 = v9401;

    // 0x14289d78f: sub rdi, rax
    rdi = v9725;

    // 0x14289d792: sub rsi, rax
    rsi = v9711;

    // 0x14289d795: mov rax, rdi
    rax = v9741;

    // 0x14289d79d: add r15, rax
    r15 = v9733;

    // 0x14289d7a0: sub rsi, rax
    rsi = v9749;

    // 0x14289d7a3: sub rdi, rax
    rdi = v9741;

    // 0x14289d7ab: add r15, rsi
    r15 = v9763;

    // 0x14289d7ae: sub rdi, rsi
    rdi = v9779;

    // 0x14289d7b6: add rdi, r15
    rdi = v9791;

    // 0x14289d7ca: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2807;

    // 0x14289d7d1: add rsi, qword ptr [rbp - 0xc0]
    rsi = t117;

    // 0x14289d7e5: sub rax, rsi
    rax = t118;

    // 0x14289d7f2: add rdi, rax
    rdi = t119;

    // 0x14289d7f5: mov r11, qword ptr [rbp - 0x90]
    r11 = v8450;

    // 0x14289d7fc: mov r14, r11
    r14 = v9876;

    // 0x14289d7ff: or r14, r8
    r14 = v8914;

    // 0x14289d81f: add r15, r12
    r15 = v9897;

    // 0x14289d826: mov r13, qword ptr [rbp - 0x160]
    r13 = v3055;

    // 0x14289d85f: add rcx, r13
    rcx = v9911;

    // 0x14289d870: add r8, rdx
    r8 = v9925;

    // 0x14289d877: add rcx, r8
    rcx = v9957;

    // 0x14289d87a: add r8, r13
    r8 = v9911;

    // 0x14289d87d: add rax, rdx
    rax = v9925;

    // 0x14289d880: sub rax, r8
    rax = v9977;

    // 0x14289d883: mov r9, qword ptr [rbp - 0x50]
    r9 = v8840;

    // 0x14289d88b: add rax, rcx
    rax = v9961;

    // 0x14289d89f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3068;

    // 0x14289d8a6: imul rax, rcx
    rax = t120;

    // 0x14289d8ae: add rax, rcx
    rax = v10020;

    // 0x14289d8c2: mov rax, r8
    rax = v10049;

    // 0x14289d8c5: sub rax, rsi
    rax = t121;

    // 0x14289d8c8: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3081;

    // 0x14289d8cf: lea rcx, [rax + rdx]
    rcx = t122;

    // 0x14289d8e1: imul rcx, rdx
    rcx = t123;

    // 0x14289d8e5: add rcx, rax
    rcx = t124;

    // 0x14289d8e8: sub rcx, r14
    rcx = v10075;

    // 0x14289d8f9: add r13, rsi
    r13 = t125;

    // 0x14289d8fc: add r14, r13
    r14 = v10097;

    // 0x14289d8ff: add r14, rcx
    r14 = v10105;

    // 0x14289d910: mov r14, qword ptr [rbp - 0x108]
    r14 = v3126;

    // 0x14289d917: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3094;

    // 0x14289d91e: sub rdx, r14
    rdx = v10145;

    // 0x14289d927: mov rbx, r11
    rbx = v9876;

    // 0x14289d92a: or rcx, r11
    rcx = v10157;

    // 0x14289d92d: imul rcx, rdx
    rcx = v10147;

    // 0x14289d93f: add r14, rcx
    r14 = v10173;

    // 0x14289d942: sub rdx, rcx
    rdx = t126;

    // 0x14289d949: add rdx, r14
    rdx = v10183;

    // 0x14289d95d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3107;

    // 0x14289d964: imul rcx, rdx
    rcx = t127;

    // 0x14289d968: add rcx, rax
    rcx = t128;

    // 0x14289d984: imul rax, rdx
    rax = t129;

    // 0x14289d988: add rsi, rdi
    rsi = v9841;

    // 0x14289d98b: sub r14, rsi
    r14 = t130;

    // 0x14289d98e: sub rax, rsi
    rax = t131;

    // 0x14289d991: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7869;

    // 0x14289d998: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8382;

    // 0x14289d99f: sub r11, rdx
    r11 = t132;

    // 0x14289d9ac: add rsi, r11
    rsi = t133;

    // 0x14289d9af: mov r11, rbx
    r11 = v10164;

    // 0x14289d9b6: add rsi, rdx
    rsi = v10274;

    // 0x14289d9b9: sub rcx, rdi
    rcx = v10230;

    // 0x14289d9c0: sub r14, rcx
    r14 = v10258;

    // 0x14289d9c3: add r14, r8
    r14 = t134;

    // 0x14289d9d3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8478;

    // 0x14289d9df: sub rax, rcx
    rax = v10266;

    // 0x14289d9e2: sub rax, rbx
    rax = v10358;

    // 0x14289d9e5: add rax, r8
    rax = t135;

    // 0x14289d9e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v8480;

    // 0x14289d9f0: sub r14, rbx
    r14 = v10330;

    // 0x14289d9f3: sub r14, r8
    r14 = v10388;

    // 0x14289d9f6: mov r9, qword ptr [rbp - 0x48]
    r9 = v8694;

    // 0x14289d9fe: sub rax, r8
    rax = v10374;

    // 0x14289da01: sub rax, r14
    rax = v10410;

    // 0x14289da09: add rdi, r13
    rdi = v10097;

    // 0x14289da0c: add rdi, rcx
    rdi = v10430;

    // 0x14289da0f: add rdi, rbx
    rdi = v10438;

    // 0x14289da12: add rdi, r8
    rdi = v10446;

    // 0x14289da15: add rdi, r14
    rdi = v10454;

    // 0x14289da18: add rdi, rax
    rdi = v10462;

    // 0x14289da22: mov rax, qword ptr [rbp - 0xb8]
    rax = v8569;

    // 0x14289da2c: sub rax, rdx
    rax = v10491;

    // 0x14289da2f: mov rcx, rax
    rcx = v10499;

    // 0x14289da4a: add rsi, rdx
    rsi = v10523;

    // 0x14289da5a: add rcx, rax
    rcx = v10541;

    // 0x14289da73: sub r12, r15
    r12 = v9893;

    // 0x14289da80: add rcx, r12
    rcx = v10582;

    // 0x14289da87: sub r12, rcx
    r12 = v10574;

    // 0x14289da94: add rdx, r12
    rdx = v10604;

    // 0x14289da9c: add rax, qword ptr [rbp - 0x110]
    rax = v3029;

    // 0x14289daa3: add rax, r15
    rax = v10618;

    // 0x14289daa6: add rax, rcx
    rax = v10626;

    // 0x14289daa9: add rax, rdx
    rax = v10634;

    // 0x14289dabd: mov r12, r10
    r12 = v9586;

    // 0x14289dac7: pop rbp
    rbp = v2057;

    // 0x140416a4a: mov rsp, r12
    rsp = v10668;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9601;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9086;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9217;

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
    r9 = v9811;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9999;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10030;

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
    rbx = v10113;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10203;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v10702;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v10752;

    // 0x14003c5c5: mov r15, rcx
    r15 = v10696;

    // 0x14003c5d2: mov rdx, r9
    rdx = v10726;

    // 0x14003c5d5: imul rdx, rax
    rdx = t136;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v10888;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t137;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v10888;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t138;

    // 0x14003c5e7: shr rdi, cl
    rdi = t139;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t140;

    // 0x14003c5f7: imul rdi, rax
    rdi = t141;

    // 0x14003c5fb: xor rdi, r9
    rdi = t142;

    // 0x14003c60f: imul rax, rdi
    rax = t143;

    // 0x14003c61d: xor rdx, rax
    rdx = t144;

    // 0x14003c620: imul rdx, r15
    rdx = t145;

    // 0x14003c62e: imul rax, rdi
    rax = t146;

    // 0x14003c63c: xor rbp, r9
    rbp = t147;

    // 0x14003c63f: xor rbp, rax
    rbp = t148;

    // 0x14003c642: imul r12, rdi
    r12 = t149;

    // 0x14003c64d: sub rax, r12
    rax = t150;

    // 0x14003c650: mov rcx, rbp
    rcx = v10986;

    // 0x14003c653: mov r8, rsi
    r8 = v10880;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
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
    *(uint8_t*)0x7fff001fee77 = t158;
    *(uint8_t*)0x7fff001fee76 = t159;
    *(uint8_t*)0x7fff001fee75 = t160;
    *(uint8_t*)0x7fff001fee74 = t161;
    *(uint8_t*)0x7fff001fee73 = t162;
    *(uint8_t*)0x7fff001fee72 = t163;
    *(uint8_t*)0x7fff001fee71 = t164;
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
    *(uint8_t*)0x7fff001fee97 = t165;
    *(uint8_t*)0x7fff001fee96 = t166;
    *(uint8_t*)0x7fff001fee95 = t167;
    *(uint8_t*)0x7fff001fee94 = t168;
    *(uint8_t*)0x7fff001fee93 = t169;
    *(uint8_t*)0x7fff001fee92 = t170;
    *(uint8_t*)0x7fff001fee91 = t171;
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
    *(uint8_t*)0x7fff001feecf = t172;
    *(uint8_t*)0x7fff001feece = t173;
    *(uint8_t*)0x7fff001feecd = t174;
    *(uint8_t*)0x7fff001feecc = t175;
    *(uint8_t*)0x7fff001feecb = t176;
    *(uint8_t*)0x7fff001feeca = t177;
    *(uint8_t*)0x7fff001feec9 = t178;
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
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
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
    *(uint8_t*)0x7fff001fef2f = t186;
    *(uint8_t*)0x7fff001fef2e = t187;
    *(uint8_t*)0x7fff001fef2d = t188;
    *(uint8_t*)0x7fff001fef2c = t189;
    *(uint8_t*)0x7fff001fef2b = t190;
    *(uint8_t*)0x7fff001fef2a = t191;
    *(uint8_t*)0x7fff001fef29 = t192;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t193;
    *(uint8_t*)0x7fff001fef3e = t194;
    *(uint8_t*)0x7fff001fef3d = t195;
    *(uint8_t*)0x7fff001fef3c = t196;
    *(uint8_t*)0x7fff001fef3b = t197;
    *(uint8_t*)0x7fff001fef3a = t198;
    *(uint8_t*)0x7fff001fef39 = t199;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t200;
    *(uint8_t*)0x7fff001fef46 = t201;
    *(uint8_t*)0x7fff001fef45 = t202;
    *(uint8_t*)0x7fff001fef44 = t203;
    *(uint8_t*)0x7fff001fef43 = t204;
    *(uint8_t*)0x7fff001fef42 = t205;
    *(uint8_t*)0x7fff001fef41 = t206;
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
    *(uint8_t*)0x7fff001fef67 = t207;
    *(uint8_t*)0x7fff001fef66 = t208;
    *(uint8_t*)0x7fff001fef65 = t209;
    *(uint8_t*)0x7fff001fef64 = t210;
    *(uint8_t*)0x7fff001fef63 = t211;
    *(uint8_t*)0x7fff001fef62 = t212;
    *(uint8_t*)0x7fff001fef61 = t213;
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
    *(uint8_t*)0x7fff001fef97 = t214;
    *(uint8_t*)0x7fff001fef96 = t215;
    *(uint8_t*)0x7fff001fef95 = t216;
    *(uint8_t*)0x7fff001fef94 = t217;
    *(uint8_t*)0x7fff001fef93 = t218;
    *(uint8_t*)0x7fff001fef92 = t219;
    *(uint8_t*)0x7fff001fef91 = t220;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t221;
    *(uint8_t*)0x7fff001fef9e = t222;
    *(uint8_t*)0x7fff001fef9d = t223;
    *(uint8_t*)0x7fff001fef9c = t224;
    *(uint8_t*)0x7fff001fef9b = t225;
    *(uint8_t*)0x7fff001fef9a = t226;
    *(uint8_t*)0x7fff001fef99 = t227;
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
    *(uint8_t*)0x7fff001fefb7 = t228;
    *(uint8_t*)0x7fff001fefb6 = t229;
    *(uint8_t*)0x7fff001fefb5 = t230;
    *(uint8_t*)0x7fff001fefb4 = t231;
    *(uint8_t*)0x7fff001fefb3 = t232;
    *(uint8_t*)0x7fff001fefb2 = t233;
    *(uint8_t*)0x7fff001fefb1 = t234;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140435d2b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d587f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d5880a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14289c268: push rbp
    *(uint8_t*)0x7fff001fee37 = t207;
    *(uint8_t*)0x7fff001fee36 = t208;
    *(uint8_t*)0x7fff001fee35 = t209;
    *(uint8_t*)0x7fff001fee34 = t210;
    *(uint8_t*)0x7fff001fee33 = t211;
    *(uint8_t*)0x7fff001fee32 = t212;
    *(uint8_t*)0x7fff001fee31 = t213;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14289c277: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xcc;
    *(uint8_t*)0x7fff001fed1e = 0x50;
    *(uint8_t*)0x7fff001fed1d = 0x5f;
    *(uint8_t*)0x7fff001fed1c = 0x6;
    *(uint8_t*)0x7fff001fed1b = 0x1c;
    *(uint8_t*)0x7fff001fed1a = 0xa7;
    *(uint8_t*)0x7fff001fed19 = 0x63;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x14289c298: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t235;
    *(uint8_t*)0x7fff001fed76 = t236;
    *(uint8_t*)0x7fff001fed75 = t237;
    *(uint8_t*)0x7fff001fed74 = t238;
    *(uint8_t*)0x7fff001fed73 = t239;
    *(uint8_t*)0x7fff001fed72 = t240;
    *(uint8_t*)0x7fff001fed71 = t241;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x14289c2ac: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe9dd72fe1865a467;

    // 0x14289c2af: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14289c2bf: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe9dd72fe1865a468;

    // 0x14289c2c8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x14289c2d9: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x5b;
    *(uint8_t*)0x7fff001fedbe = 0x19;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0x3b;
    *(uint8_t*)0x7fff001fedbb = 0x28;
    *(uint8_t*)0x7fff001fedba = 0xc0;
    *(uint8_t*)0x7fff001fedb9 = 0x2d;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x14289c2ed: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t242;
    *(uint8_t*)0x7fff001fee06 = t243;
    *(uint8_t*)0x7fff001fee05 = t244;
    *(uint8_t*)0x7fff001fee04 = t245;
    *(uint8_t*)0x7fff001fee03 = t246;
    *(uint8_t*)0x7fff001fee02 = t247;
    *(uint8_t*)0x7fff001fee01 = t248;
    *(uint64_t*)0x7fff001fee00 = v2902;

    // 0x14289c310: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t249;
    *(uint8_t*)0x7fff001fede6 = t250;
    *(uint8_t*)0x7fff001fede5 = t251;
    *(uint8_t*)0x7fff001fede4 = t252;
    *(uint8_t*)0x7fff001fede3 = t253;
    *(uint8_t*)0x7fff001fede2 = t254;
    *(uint8_t*)0x7fff001fede1 = t255;
    *(uint64_t*)0x7fff001fede0 = v2951;

    // 0x14289c319: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t256;
    *(uint8_t*)0x7fff001fed3e = t257;
    *(uint8_t*)0x7fff001fed3d = t258;
    *(uint8_t*)0x7fff001fed3c = t259;
    *(uint8_t*)0x7fff001fed3b = t260;
    *(uint8_t*)0x7fff001fed3a = t261;
    *(uint8_t*)0x7fff001fed39 = t262;
    *(uint64_t*)0x7fff001fed38 = v2964;

    // 0x14289c325: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2977;

    // 0x14289c331: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t263;
    *(uint8_t*)0x7fff001fedd6 = t264;
    *(uint8_t*)0x7fff001fedd5 = t265;
    *(uint8_t*)0x7fff001fedd4 = t266;
    *(uint8_t*)0x7fff001fedd3 = t267;
    *(uint8_t*)0x7fff001fedd2 = t268;
    *(uint8_t*)0x7fff001fedd1 = t269;
    *(uint64_t*)0x7fff001fedd0 = v2990;

    // 0x14289c33d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t270;
    *(uint8_t*)0x7fff001fecde = t271;
    *(uint8_t*)0x7fff001fecdd = t272;
    *(uint8_t*)0x7fff001fecdc = t273;
    *(uint8_t*)0x7fff001fecdb = t274;
    *(uint8_t*)0x7fff001fecda = t275;
    *(uint8_t*)0x7fff001fecd9 = t276;
    *(uint64_t*)0x7fff001fecd8 = v3003;

    // 0x14289c34c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x14289c358: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3029;

    // 0x14289c367: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t277;
    *(uint8_t*)0x7fff001fed36 = t278;
    *(uint8_t*)0x7fff001fed35 = t279;
    *(uint8_t*)0x7fff001fed34 = t280;
    *(uint8_t*)0x7fff001fed33 = t281;
    *(uint8_t*)0x7fff001fed32 = t282;
    *(uint8_t*)0x7fff001fed31 = t283;
    *(uint64_t*)0x7fff001fed30 = v3042;

    // 0x14289c376: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3055;

    // 0x14289c385: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t284;
    *(uint8_t*)0x7fff001fecce = t285;
    *(uint8_t*)0x7fff001feccd = t286;
    *(uint8_t*)0x7fff001feccc = t287;
    *(uint8_t*)0x7fff001feccb = t288;
    *(uint8_t*)0x7fff001fecca = t289;
    *(uint8_t*)0x7fff001fecc9 = t290;
    *(uint64_t*)0x7fff001fecc8 = v3068;

    // 0x14289c394: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t291;
    *(uint8_t*)0x7fff001fecc6 = t292;
    *(uint8_t*)0x7fff001fecc5 = t293;
    *(uint8_t*)0x7fff001fecc4 = t294;
    *(uint8_t*)0x7fff001fecc3 = t295;
    *(uint8_t*)0x7fff001fecc2 = t296;
    *(uint8_t*)0x7fff001fecc1 = t297;
    *(uint64_t*)0x7fff001fecc0 = v3081;

    // 0x14289c3a3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t298;
    *(uint8_t*)0x7fff001fed46 = t299;
    *(uint8_t*)0x7fff001fed45 = t300;
    *(uint8_t*)0x7fff001fed44 = t301;
    *(uint8_t*)0x7fff001fed43 = t302;
    *(uint8_t*)0x7fff001fed42 = t303;
    *(uint8_t*)0x7fff001fed41 = t304;
    *(uint64_t*)0x7fff001fed40 = v3094;

    // 0x14289c3b2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t305;
    *(uint8_t*)0x7fff001fecbe = t306;
    *(uint8_t*)0x7fff001fecbd = t307;
    *(uint8_t*)0x7fff001fecbc = t308;
    *(uint8_t*)0x7fff001fecbb = t309;
    *(uint8_t*)0x7fff001fecba = t310;
    *(uint8_t*)0x7fff001fecb9 = t311;
    *(uint64_t*)0x7fff001fecb8 = v3107;

    // 0x14289c432: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3126;

    // 0x14289c45b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3211;

    // 0x14289c4b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289c4c3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t312;
    *(uint8_t*)0x7fff001fedfe = t313;
    *(uint8_t*)0x7fff001fedfd = t314;
    *(uint8_t*)0x7fff001fedfc = t315;
    *(uint8_t*)0x7fff001fedfb = t316;
    *(uint8_t*)0x7fff001fedfa = t317;
    *(uint8_t*)0x7fff001fedf9 = t318;
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x14289c4de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3419;

    // 0x14289c587: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3523;

    // 0x14289c5c5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3724;

    // 0x14289c608: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3804;

    // 0x14289c618: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x14289c694: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x14289c786: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4240;

    // 0x14289c7fd: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v4375;

    // 0x14289c8de: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4494;

    // 0x14289c957: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289c994: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t319;
    *(uint8_t*)0x7fff001fed8e = t320;
    *(uint8_t*)0x7fff001fed8d = t321;
    *(uint8_t*)0x7fff001fed8c = t322;
    *(uint8_t*)0x7fff001fed8b = t323;
    *(uint8_t*)0x7fff001fed8a = t324;
    *(uint8_t*)0x7fff001fed89 = t325;
    *(uint64_t*)0x7fff001fed88 = v4850;

    // 0x14289c9a1: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t326;
    *(uint8_t*)0x7fff001fed96 = t327;
    *(uint8_t*)0x7fff001fed95 = t328;
    *(uint8_t*)0x7fff001fed94 = t329;
    *(uint8_t*)0x7fff001fed93 = t330;
    *(uint8_t*)0x7fff001fed92 = t331;
    *(uint8_t*)0x7fff001fed91 = t332;
    *(uint64_t*)0x7fff001fed90 = v4482;

    // 0x14289cae5: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4939;

    // 0x14289cafa: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xff007fff;

    // 0x14289cb05: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5295;

    // 0x14289cb12: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14289cb22: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5348;

    // 0x14289cb30: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v5374;

    // 0x14289cb5d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5438;

    // 0x14289cb75: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe7;

    // 0x14289cb7a: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14289cb96: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5455;

    // 0x14289cba0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5527;

    // 0x14289cba6: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14289cbb0: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5575;

    // 0x14289cbc0: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5518;

    // 0x14289cbd6: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14289cbe7: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14289cbf9: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cc02: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cc11: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x14289cc3e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14289cc47: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5816;

    // 0x14289cc73: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14289cc7f: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5884;

    // 0x14289cc83: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x65f;

    // 0x14289cc8b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5910;

    // 0x14289ccc5: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289ccd2: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cce0: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6060;

    // 0x14289ccee: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6080;

    // 0x14289cd0a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6123;

    // 0x14289cd15: cmp word ptr [rbp - 0xd8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cd29: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cd39: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cd46: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cd76: cmp r13w, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x4ee;

    // 0x14289cda4: cmp r13w, di
    *(bytes<0>*)<sym> = 0xf9a1;

    // 0x14289cdbe: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffff4ee;

    // 0x14289cddb: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xfb12;

    // 0x14289ce29: cmp r9w, di
    *(bytes<0>*)<sym> = 0xf764;

    // 0x14289ce41: cmp di, r8w
    *(bytes<0>*)<sym> = 0xffb8;

    // 0x14289ce4d: test si, si
    *(bytes<0>*)<sym> = 0x48;

    // 0x14289ce98: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xfd4f;

    // 0x14289ceb0: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x4;
    *(uint8_t*)0x7fff001fee0c = 0xdb;
    *(uint32_t*)0x7fff001fee0c = 0x4db;

    // 0x14289ceb3: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289ced3: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x22;
    *(uint8_t*)0x7fff001feda9 = 0x3a;
    *(uint32_t*)0x7fff001feda8 = 0x223a13;

    // 0x14289cf15: cmp cx, r13w
    *(bytes<0>*)<sym> = 0xf78c;

    // 0x14289cf2c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6934;

    // 0x14289cf50: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0xff2cd000;

    // 0x14289cf5f: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x4db;

    // 0x14289cf68: cmp bx, word ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289cf86: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x5ad000;

    // 0x14289cf93: cmp r13w, di
    *(bytes<0>*)<sym> = 0x265;

    // 0x14289cfda: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d002: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d018: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d082: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0xd6;
    *(uint8_t*)0x7fff001fee22 = 0xc0;
    *(uint8_t*)0x7fff001fee21 = 0xe1;
    *(uint64_t*)0x7fff001fee20 = v7437;

    // 0x14289d0ca: cmp si, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14289d0dc: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d0ed: mov dword ptr [r9 + r8], ecx
    *(uint8_t*)0x7fff001fedf3 = 0xd6;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0xe1;
    *(uint8_t*)0x7fff001fedf0 = 0xa0;
    *(uint32_t*)0x7fff001fedf0 = 0xd6c0e1a0;

    // 0x14289d1cb: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x63;
    *(uint8_t*)0x7fff001fed8e = 0x96;
    *(uint8_t*)0x7fff001fed8d = 0x6f;
    *(uint8_t*)0x7fff001fed8c = 0xcd;
    *(uint8_t*)0x7fff001fed8b = 0x36;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0xb2;
    *(uint64_t*)0x7fff001fed88 = v7869;

    // 0x14289d222: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x886a9c10e68a2fcf;

    // 0x14289d268: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8038;

    // 0x14289d338: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8285;

    // 0x14289d385: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t333;
    *(uint8_t*)0x7fff001fed86 = t334;
    *(uint8_t*)0x7fff001fed85 = t335;
    *(uint8_t*)0x7fff001fed84 = t336;
    *(uint8_t*)0x7fff001fed83 = t337;
    *(uint8_t*)0x7fff001fed82 = t338;
    *(uint8_t*)0x7fff001fed81 = t339;
    *(uint64_t*)0x7fff001fed80 = v8382;

    // 0x14289d3c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8480;

    // 0x14289d3fa: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8540;

    // 0x14289d40c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xf3;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0xce;
    *(uint8_t*)0x7fff001fed7c = 0x92;
    *(uint8_t*)0x7fff001fed7b = 0xd1;
    *(uint8_t*)0x7fff001fed7a = 0xfa;
    *(uint8_t*)0x7fff001fed79 = 0x74;
    *(uint64_t*)0x7fff001fed78 = v8569;

    // 0x14289d47a: shr r12d, cl
    *(bytes<0>*)<sym> = t340;

    // 0x14289d487: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0xaa;
    *(uint8_t*)0x7fff001fedd5 = 0x23;
    *(uint8_t*)0x7fff001fedd4 = 0x67;
    *(uint8_t*)0x7fff001fedd3 = 0x71;
    *(uint8_t*)0x7fff001fedd2 = 0x3d;
    *(uint8_t*)0x7fff001fedd1 = 0x81;
    *(uint64_t*)0x7fff001fedd0 = v8700;

    // 0x14289d4ff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8840;

    // 0x14289d50a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t341;
    *(uint8_t*)0x7fff001fed9e = t342;
    *(uint8_t*)0x7fff001fed9d = t343;
    *(uint8_t*)0x7fff001fed9c = t344;
    *(uint8_t*)0x7fff001fed9b = t345;
    *(uint8_t*)0x7fff001fed9a = t346;
    *(uint8_t*)0x7fff001fed99 = t347;
    *(uint64_t*)0x7fff001fed98 = v8862;

    // 0x14289d585: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8478;

    // 0x14289d5a6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8694;

    // 0x14289d5ea: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8450;

    // 0x14289d64e: and esi, 0x2ec42b
    *(bytes<0>*)<sym> = t348;

    // 0x14289d654: cmp r15, rdx
    *(bytes<0>*)<sym> = t349;

    // 0x14289d657: adc eax, 0
    *(bytes<0>*)<sym> = t350;

    // 0x14289d65d: cmp r15, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x14289d660: sbb eax, esi
    *(bytes<0>*)<sym> = t352;

    // 0x14289d662: add eax, 0x176215
    *(bytes<0>*)<sym> = t353;

    // 0x14289d6c5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d6d5: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d701: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d708: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d715: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d722: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = 0x40;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x71;
    *(uint8_t*)0x7fff001fee42 = 0x3d;
    *(uint8_t*)0x7fff001fee41 = 0x81;
    *(uint64_t*)0x7fff001fee40 = v9588;

    // 0x14289d72c: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v9601;

    // 0x14289d730: mov qword ptr [r10 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v9086;

    // 0x14289d734: mov qword ptr [r10 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t365;
    *(uint8_t*)0x7fff001fee96 = t366;
    *(uint8_t*)0x7fff001fee95 = t367;
    *(uint8_t*)0x7fff001fee94 = t368;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
    *(uint64_t*)0x7fff001fee90 = v9217;

    // 0x14289d73d: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289d7b9: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v9811;

    // 0x14289d88e: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9999;

    // 0x14289d8b1: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
    *(uint64_t*)0x7fff001fef40 = v10030;

    // 0x14289d902: mov qword ptr [r10 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v10113;

    // 0x14289d94c: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v10203;

    // 0x14289da1b: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v10470;

    // 0x14289da5d: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10549;

    // 0x140416a4d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x140416a52;

    // 0x140416a5a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x140416a5e;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t404;
    *(uint8_t*)0x7fff001feff6 = t405;
    *(uint8_t*)0x7fff001feff5 = t406;
    *(uint8_t*)0x7fff001feff4 = t407;
    *(uint8_t*)0x7fff001feff3 = t408;
    *(uint8_t*)0x7fff001feff2 = t409;
    *(uint8_t*)0x7fff001feff1 = t410;
    *(uint64_t*)0x7fff001feff0 = v10732;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t411;
    *(uint8_t*)0x7fff001fefee = t412;
    *(uint8_t*)0x7fff001fefed = t413;
    *(uint8_t*)0x7fff001fefec = t414;
    *(uint8_t*)0x7fff001fefeb = t345;
    *(uint8_t*)0x7fff001fefea = t346;
    *(uint8_t*)0x7fff001fefe9 = t347;
    *(uint64_t*)0x7fff001fefe8 = v10708;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v10730;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10706;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t422;
    *(uint8_t*)0x7fff001fefd6 = t423;
    *(uint8_t*)0x7fff001fefd5 = t424;
    *(uint8_t*)0x7fff001fefd4 = t425;
    *(uint8_t*)0x7fff001fefd3 = t426;
    *(uint8_t*)0x7fff001fefd2 = t427;
    *(uint8_t*)0x7fff001fefd1 = t428;
    *(uint64_t*)0x7fff001fefd0 = v10716;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t429;
    *(uint8_t*)0x7fff001fefce = t430;
    *(uint8_t*)0x7fff001fefcd = t431;
    *(uint8_t*)0x7fff001fefcc = t432;
    *(uint8_t*)0x7fff001fefcb = t433;
    *(uint8_t*)0x7fff001fefca = t434;
    *(uint8_t*)0x7fff001fefc9 = t435;
    *(uint64_t*)0x7fff001fefc8 = v10748;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t436;
    *(uint8_t*)0x7fff001fefc6 = t437;
    *(uint8_t*)0x7fff001fefc5 = t438;
    *(uint8_t*)0x7fff001fefc4 = t439;
    *(uint8_t*)0x7fff001fefc3 = t440;
    *(uint8_t*)0x7fff001fefc2 = t441;
    *(uint8_t*)0x7fff001fefc1 = t442;
    *(uint64_t*)0x7fff001fefc0 = v10738;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t443;
    *(uint8_t*)0x7fff001fefbe = t444;
    *(uint8_t*)0x7fff001fefbd = t445;
    *(uint8_t*)0x7fff001fefbc = t446;
    *(uint8_t*)0x7fff001fefbb = t447;
    *(uint8_t*)0x7fff001fefba = t448;
    *(uint8_t*)0x7fff001fefb9 = t449;
    *(uint64_t*)0x7fff001fefb8 = v10746;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x2e8 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x307 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0xb96b3b70878a5402: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t450;
    *(uint8_t*)0xb96b3b70878a5402 = t450;

    // 0xb96b3b70878a5404: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t451;
    *(uint8_t*)0xb96b3b70878a5402 = t451;

    // 0xb96b3b70878a5406: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t452;
    *(uint8_t*)0xb96b3b70878a5402 = t452;

    // 0xb96b3b70878a5408: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t453;
    *(uint8_t*)0xb96b3b70878a5402 = t453;

    // 0xb96b3b70878a540a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t454;
    *(uint8_t*)0xb96b3b70878a5402 = t454;

    // 0xb96b3b70878a540c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t455;
    *(uint8_t*)0xb96b3b70878a5402 = t455;

    // 0xb96b3b70878a540e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t456;
    *(uint8_t*)0xb96b3b70878a5402 = t456;

    // 0xb96b3b70878a5410: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t457;
    *(uint8_t*)0xb96b3b70878a5402 = t457;

    // 0xb96b3b70878a5412: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t458;
    *(uint8_t*)0xb96b3b70878a5402 = t458;

    // 0xb96b3b70878a5414: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t459;
    *(uint8_t*)0xb96b3b70878a5402 = t459;

    // 0xb96b3b70878a5416: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t460;
    *(uint8_t*)0xb96b3b70878a5402 = t460;

    // 0xb96b3b70878a5418: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t461;
    *(uint8_t*)0xb96b3b70878a5402 = t461;

    // 0xb96b3b70878a541a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t462;
    *(uint8_t*)0xb96b3b70878a5402 = t462;

    // 0xb96b3b70878a541c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t463;
    *(uint8_t*)0xb96b3b70878a5402 = t463;

    // 0xb96b3b70878a541e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t464;
    *(uint8_t*)0xb96b3b70878a5402 = t464;

    // 0xb96b3b70878a5420: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t465;
    *(uint8_t*)0xb96b3b70878a5402 = t465;

    // 0xb96b3b70878a5422: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t466;
    *(uint8_t*)0xb96b3b70878a5402 = t466;

    // 0xb96b3b70878a5424: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t467;
    *(uint8_t*)0xb96b3b70878a5402 = t467;

    // 0xb96b3b70878a5426: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t468;
    *(uint8_t*)0xb96b3b70878a5402 = t468;

    // 0xb96b3b70878a5428: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t469;
    *(uint8_t*)0xb96b3b70878a5402 = t469;

    // 0xb96b3b70878a542a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t470;
    *(uint8_t*)0xb96b3b70878a5402 = t470;

    // 0xb96b3b70878a542c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t471;
    *(uint8_t*)0xb96b3b70878a5402 = t471;

    // 0xb96b3b70878a542e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t472;
    *(uint8_t*)0xb96b3b70878a5402 = t472;

    // 0xb96b3b70878a5430: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t473;
    *(uint8_t*)0xb96b3b70878a5402 = t473;

    // 0xb96b3b70878a5432: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t474;
    *(uint8_t*)0xb96b3b70878a5402 = t474;

    // 0xb96b3b70878a5434: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t475;
    *(uint8_t*)0xb96b3b70878a5402 = t475;

    // 0xb96b3b70878a5436: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t476;
    *(uint8_t*)0xb96b3b70878a5402 = t476;

    // 0xb96b3b70878a5438: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t477;
    *(uint8_t*)0xb96b3b70878a5402 = t477;

    // 0xb96b3b70878a543a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t478;
    *(uint8_t*)0xb96b3b70878a5402 = t478;

    // 0xb96b3b70878a543c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t479;
    *(uint8_t*)0xb96b3b70878a5402 = t479;

    // 0xb96b3b70878a543e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t480;
    *(uint8_t*)0xb96b3b70878a5402 = t480;

    // 0xb96b3b70878a5440: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t481;
    *(uint8_t*)0xb96b3b70878a5402 = t481;

    // 0xb96b3b70878a5442: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t482;
    *(uint8_t*)0xb96b3b70878a5402 = t482;

    // 0xb96b3b70878a5444: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t483;
    *(uint8_t*)0xb96b3b70878a5402 = t483;

    // 0xb96b3b70878a5446: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t484;
    *(uint8_t*)0xb96b3b70878a5402 = t484;

    // 0xb96b3b70878a5448: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t485;
    *(uint8_t*)0xb96b3b70878a5402 = t485;

    // 0xb96b3b70878a544a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t486;
    *(uint8_t*)0xb96b3b70878a5402 = t486;

    // 0xb96b3b70878a544c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t487;
    *(uint8_t*)0xb96b3b70878a5402 = t487;

    // 0xb96b3b70878a544e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t488;
    *(uint8_t*)0xb96b3b70878a5402 = t488;

    // 0xb96b3b70878a5450: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t489;
    *(uint8_t*)0xb96b3b70878a5402 = t489;

    // 0xb96b3b70878a5452: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t490;
    *(uint8_t*)0xb96b3b70878a5402 = t490;
```
