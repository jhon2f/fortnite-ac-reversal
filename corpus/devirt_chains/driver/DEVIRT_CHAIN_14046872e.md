# Devirtualized pseudocode — chain driver_14046872e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046872e` |
| seed | `0x788fcd268b262eb9` |
| insns_emulated | `3868` |
| expected_insns | `1195` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6523 |
| stmts after lifting | 2501 |
| constant-only writes before fold | 1438 |
| constant-only writes after fold  | 1438 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 825 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85e7
```

## CSE common sub-expressions

```
    t1 = (v3016 + v2997)
    t2 = (v3275 - v3273)
    t3 = (v3755 & v3757)
    t4 = (0x8 + v3063)
    t5 = (v3766 & v3757)
    t6 = (v3742 >> 0x23)
    t7 = zext<?>(v3790)
    t8 = (v3791 << 0x23)
    t9 = (v3768 - v3273)
   t10 = (v3806 + v3799)
   t11 = (v5844 ^ v5840)
   t12 = (v5846 * v5840)
   t13 = (v5857 >> 0x3c)
   t14 = (v5866 >> 0x20)
   t15 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t16 = (v5875 ^ v5853)
   t17 = (v5891 ^ v5889)
   t18 = (v5893 * v5889)
   t19 = (v5904 >> 0x3c)
   t20 = (v5913 >> 0x20)
   t21 = (v5915 >> (zext<64>(extract<7:0>(v5906)) & 0x3f))
   t22 = (v5882 * v5840)
   t23 = (v5922 ^ v5900)
   t24 = (v5933 * v5889)
   t25 = (v5929 ^ v5940)
   t26 = (v5953 ^ v5951)
   t27 = (v5955 * v5951)
   t28 = (v5966 >> 0x3c)
   t29 = (v5975 >> 0x20)
   t30 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t31 = (v5991 ^ v5944)
   t32 = (v5984 ^ v5962)
   t33 = (v6000 * v5951)
   t34 = (v6007 ^ v5940)
   t35 = (v6018 ^ v6011)
   t36 = (v6020 | v5993)
   t37 = (v6036 ^ v6034)
   t38 = (v6038 * v6034)
   t39 = (v6049 >> 0x3c)
   t40 = (v6058 >> 0x20)
   t41 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t42 = (v6067 ^ v6045)
   t43 = (v6074 * v6034)
   t44 = (v6081 ^ v5940)
   t45 = (v6092 ^ v6085)
   t46 = (v6094 | v6027)
   t47 = concat(0x0, ((v6155 == 1) ? 0x1 : 0x0))
   t48 = (v5842 ^ v6195)
   t49 = (v6197 * v6195)
   t50 = (v6208 >> 0x3c)
   t51 = (v6217 >> 0x20)
   t52 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
   t53 = zext<?>(v6248)
   t54 = (v6226 ^ v6204)
   t55 = (v6267 * v6195)
   t56 = (v6274 ^ v5940)
   t57 = (v6304 - v6296)
   t58 = (v6314 + v6306)
   t59 = (v6316 * v6249)
   t60 = (v6324 + v6296)
   t61 = (v6547 - v6328)
   t62 = (v6774 - v6328)
   t63 = (v6792 + v6784)
   t64 = (v7014 - v7006)
   t65 = (v7194 - v6328)
   t66 = (v7233 + v7225)
   t67 = (v7006 + v2792)
   t68 = (v7259 + v7251)
   t69 = (v7332 >> 0x24)
   t70 = (v7334 + v7341)
   t71 = (v7383 * v7385)
   t72 = (v7387 + v7341)
   t73 = (v7341 + v7385)
   t74 = (v7407 | v6126)
   t75 = (v7375 * v7409)
   t76 = (v7391 - v7416)
   t77 = (v7436 - v7416)
   t78 = (v7399 - v7416)
   t79 = (v7416 + v7357)
   t80 = (v7545 + v7537)
   t81 = (v7599 - v7601)
   t82 = (v7620 | v7638)
   t83 = (v7640 | v7651)
   t84 = (v7687 * v7603)
   t85 = (v7693 - v7601)
   t86 = (v7601 + v7689)
   t87 = (v7695 - v7689)
   t88 = (v7603 - v7689)
   t89 = (v7787 - v7780)
   t90 = (v7797 + v7789)
   t91 = concat(extract<63:8>(v7559), 0x1)
   t92 = (v7877 + v7908)
   t93 = (v7964 | v7966)
   t94 = (v7962 + v7966)
   t95 = (v7975 - v7968)
   t96 = (v7987 & v7989)
   t97 = (v7977 & v7989)
   t98 = (v8005 >> 0x23)
   t99 = (v7962 >> 0x23)
  t100 = zext<?>(v8021)
  t101 = zext<?>(v8024)
  t102 = zext<?>(v8040)
  t103 = (v7979 & v7989)
  t104 = zext<?>(v8064)
  t105 = (v8065 << 0x23)
  t106 = (v8073 | v8049)
  t107 = (v7409 | v3680)
  t108 = (v8087 | v8094)
  t109 = (v8108 * v8110)
  t110 = (v8110 - v8080)
  t111 = (v8101 * v8116)
  t112 = (v8112 - v8080)
  t113 = (v8128 - v8124)
  t114 = (v8116 - v8124)
  t115 = (v8124 + v8080)
  t116 = (v8253 * v8261)
  t117 = (v8243 - v8263)
  t118 = (v8275 + v8267)
  t119 = (v8289 * v8298)
  t120 = (v8215 + v8306)
  t121 = (v8298 - v8306)
  t122 = (v8326 - v8310)
  t123 = (v8394 - v8387)
  t124 = (v8404 + v8396)
  t125 = (v8416 + v8449)
  t126 = (v8481 - v8474)
  t127 = (v8491 + v8483)
  t128 = (v8507 + v8501)
  t129 = (v8534 | v3576)
  t130 = (v8541 | v7651)
  t131 = (v8555 - v8080)
  t132 = (v8548 * v8557)
  t133 = (v8565 + v8080)
  t134 = (v8588 - v8590)
  t135 = (v8600 * v8592)
  t136 = (v8606 - v8590)
  t137 = (v8602 + v8590)
  t138 = (v8608 - v8602)
  t139 = (v8592 - v8602)
  t140 = (v8695 * v6249)
  t141 = (v8679 - v8703)
  t142 = (v8715 + v8707)
  t143 = (v8707 + v6756)
  t144 = (v8747 + v8745)
  t145 = (v8703 + v8683)
  t146 = (v8763 + v8761)
  t147 = (v8787 + v8779)
  t148 = (v8818 + v6278)
  t149 = (v8859 + v8851)
  t150 = (v8881 + v8873)
  t151 = (v8903 + v8263)
  t152 = (v8943 + v8935)
  t153 = (v8945 + v7275)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2403)
  t218 = extract<55:48>(v2403)
  t219 = extract<47:40>(v2403)
  t220 = extract<39:32>(v2403)
  t221 = extract<31:24>(v2403)
  t222 = extract<23:16>(v2403)
  t223 = extract<15:8>(v2403)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v2805)
  t239 = extract<55:48>(v2805)
  t240 = extract<47:40>(v2805)
  t241 = extract<39:32>(v2805)
  t242 = extract<31:24>(v2805)
  t243 = extract<23:16>(v2805)
  t244 = extract<15:8>(v2805)
  t245 = extract<63:56>(v3018)
  t246 = extract<55:48>(v3018)
  t247 = extract<47:40>(v3018)
  t248 = extract<39:32>(v3018)
  t249 = extract<31:24>(v3018)
  t250 = extract<23:16>(v3018)
  t251 = extract<15:8>(v3018)
  t252 = extract<63:56>(v3037)
  t253 = extract<55:48>(v3037)
  t254 = extract<47:40>(v3037)
  t255 = extract<39:32>(v3037)
  t256 = extract<31:24>(v3037)
  t257 = extract<23:16>(v3037)
  t258 = extract<15:8>(v3037)
  t259 = extract<63:56>(v3050)
  t260 = extract<55:48>(v3050)
  t261 = extract<47:40>(v3050)
  t262 = extract<39:32>(v3050)
  t263 = extract<31:24>(v3050)
  t264 = extract<23:16>(v3050)
  t265 = extract<15:8>(v3050)
  t266 = extract<63:56>(v3078)
  t267 = extract<55:48>(v3078)
  t268 = extract<47:40>(v3078)
  t269 = extract<39:32>(v3078)
  t270 = extract<31:24>(v3078)
  t271 = extract<23:16>(v3078)
  t272 = extract<15:8>(v3078)
  t273 = extract<63:56>(v3104)
  t274 = extract<55:48>(v3104)
  t275 = extract<47:40>(v3104)
  t276 = extract<39:32>(v3104)
  t277 = extract<31:24>(v3104)
  t278 = extract<23:16>(v3104)
  t279 = extract<15:8>(v3104)
  t280 = extract<63:56>(v3117)
  t281 = extract<55:48>(v3117)
  t282 = extract<47:40>(v3117)
  t283 = extract<39:32>(v3117)
  t284 = extract<31:24>(v3117)
  t285 = extract<23:16>(v3117)
  t286 = extract<15:8>(v3117)
  t287 = extract<63:56>(v3130)
  t288 = extract<55:48>(v3130)
  t289 = extract<47:40>(v3130)
  t290 = extract<39:32>(v3130)
  t291 = extract<31:24>(v3130)
  t292 = extract<23:16>(v3130)
  t293 = extract<15:8>(v3130)
  t294 = extract<63:56>(v3143)
  t295 = extract<55:48>(v3143)
  t296 = extract<47:40>(v3143)
  t297 = extract<39:32>(v3143)
  t298 = extract<31:24>(v3143)
  t299 = extract<23:16>(v3143)
  t300 = extract<15:8>(v3143)
  t301 = extract<63:56>(v3156)
  t302 = extract<55:48>(v3156)
  t303 = extract<47:40>(v3156)
  t304 = extract<39:32>(v3156)
  t305 = extract<31:24>(v3156)
  t306 = extract<23:16>(v3156)
  t307 = extract<15:8>(v3156)
  t308 = extract<63:56>(v3063)
  t309 = extract<55:48>(v3063)
  t310 = extract<47:40>(v3063)
  t311 = extract<39:32>(v3063)
  t312 = extract<31:24>(v3063)
  t313 = extract<23:16>(v3063)
  t314 = extract<15:8>(v3063)
  t315 = (v3768 - v3759)
  t316 = (extract<31:0>(v3775) + zext<?>(v3784))
  t317 = extract<63:56>(v4132)
  t318 = extract<55:48>(v4132)
  t319 = extract<47:40>(v4132)
  t320 = extract<39:32>(v4132)
  t321 = extract<31:24>(v4132)
  t322 = extract<23:16>(v4132)
  t323 = extract<15:8>(v4132)
  t324 = extract<63:56>(v5333)
  t325 = extract<55:48>(v5333)
  t326 = extract<47:40>(v5333)
  t327 = extract<39:32>(v5333)
  t328 = extract<31:24>(v5333)
  t329 = extract<23:16>(v5333)
  t330 = extract<15:8>(v5333)
  t331 = extract<63:56>(v6161)
  t332 = extract<55:48>(v6161)
  t333 = extract<47:40>(v6161)
  t334 = extract<39:32>(v6161)
  t335 = extract<31:24>(v6161)
  t336 = extract<23:16>(v6161)
  t337 = extract<15:8>(v6161)
  t338 = extract<63:56>(v6178)
  t339 = extract<55:48>(v6178)
  t340 = extract<47:40>(v6178)
  t341 = extract<39:32>(v6178)
  t342 = extract<31:24>(v6178)
  t343 = extract<23:16>(v6178)
  t344 = extract<15:8>(v6178)
  t345 = (extract<31:0>(v6193) & 0x1)
  t346 = extract<63:56>(v6249)
  t347 = extract<55:48>(v6249)
  t348 = extract<47:40>(v6249)
  t349 = extract<39:32>(v6249)
  t350 = extract<31:24>(v6248)
  t351 = extract<23:16>(v6248)
  t352 = extract<15:8>(v6248)
  t353 = extract<63:56>(v6278)
  t354 = extract<55:48>(v6278)
  t355 = extract<47:40>(v6278)
  t356 = extract<39:32>(v6278)
  t357 = extract<31:24>(v6278)
  t358 = extract<23:16>(v6278)
  t359 = extract<15:8>(v6278)
  t360 = extract<63:56>(v7275)
  t361 = extract<55:48>(v7275)
  t362 = extract<47:40>(v7275)
  t363 = extract<39:32>(v7275)
  t364 = extract<31:24>(v7275)
  t365 = extract<23:16>(v7275)
  t366 = extract<15:8>(v7275)
  t367 = extract<63:56>(v7620)
  t368 = extract<55:48>(v7620)
  t369 = extract<47:40>(v7620)
  t370 = extract<39:32>(v7620)
  t371 = extract<31:24>(v7620)
  t372 = extract<23:16>(v7620)
  t373 = extract<15:8>(v7620)
  t374 = extract<63:56>(v7669)
  t375 = extract<55:48>(v7669)
  t376 = extract<47:40>(v7669)
  t377 = extract<39:32>(v7669)
  t378 = extract<31:24>(v7669)
  t379 = extract<23:16>(v7669)
  t380 = extract<15:8>(v7669)
  t381 = extract<63:56>(v7838)
  t382 = extract<55:48>(v7838)
  t383 = extract<47:40>(v7838)
  t384 = extract<39:32>(v7838)
  t385 = extract<31:24>(v7838)
  t386 = extract<23:16>(v7838)
  t387 = extract<15:8>(v7838)
  t388 = extract<63:56>(v7559)
  t389 = extract<55:48>(v7559)
  t390 = extract<47:40>(v7559)
  t391 = extract<39:32>(v7559)
  t392 = extract<31:24>(v7559)
  t393 = extract<23:16>(v7559)
  t394 = extract<15:8>(v7559)
  t395 = extract<63:56>(v7776)
  t396 = extract<55:48>(v7776)
  t397 = extract<47:40>(v7776)
  t398 = extract<39:32>(v7776)
  t399 = extract<31:24>(v7776)
  t400 = extract<23:16>(v7776)
  t401 = extract<15:8>(v7776)
  t402 = extract<63:56>(v7912)
  t403 = extract<55:48>(v7912)
  t404 = extract<47:40>(v7912)
  t405 = extract<39:32>(v7912)
  t406 = extract<31:24>(v7912)
  t407 = extract<23:16>(v7912)
  t408 = extract<15:8>(v7912)
  t409 = extract<31:0>(v8014)
  t410 = (v8021 | extract<31:0>(v8007))
  t411 = (v7998 - v7991)
  t412 = ((extract<31:0>(v8014) + extract<31:0>(v8007)) + zext<?>(v8034))
  t413 = (v7998 - v8049)
  t414 = (v8040 - (v8024 + zext<?>(v8058)))
  t415 = extract<63:56>(v8178)
  t416 = extract<55:48>(v8178)
  t417 = extract<47:40>(v8178)
  t418 = extract<39:32>(v8178)
  t419 = extract<31:24>(v8178)
  t420 = extract<23:16>(v8178)
  t421 = extract<15:8>(v8178)
  t422 = extract<63:56>(v8364)
  t423 = extract<55:48>(v8364)
  t424 = extract<47:40>(v8364)
  t425 = extract<39:32>(v8364)
  t426 = extract<31:24>(v8364)
  t427 = extract<23:16>(v8364)
  t428 = extract<15:8>(v8364)
  t429 = extract<63:56>(v8453)
  t430 = extract<55:48>(v8453)
  t431 = extract<47:40>(v8453)
  t432 = extract<39:32>(v8453)
  t433 = extract<31:24>(v8453)
  t434 = extract<23:16>(v8453)
  t435 = extract<15:8>(v8453)
  t436 = extract<63:56>(v8515)
  t437 = extract<55:48>(v8515)
  t438 = extract<47:40>(v8515)
  t439 = extract<39:32>(v8515)
  t440 = extract<31:24>(v8515)
  t441 = extract<23:16>(v8515)
  t442 = extract<15:8>(v8515)
  t443 = extract<63:56>(v8569)
  t444 = extract<55:48>(v8569)
  t445 = extract<47:40>(v8569)
  t446 = extract<39:32>(v8569)
  t447 = extract<31:24>(v8569)
  t448 = extract<23:16>(v8569)
  t449 = extract<15:8>(v8569)
  t450 = extract<63:56>(v8660)
  t451 = extract<55:48>(v8660)
  t452 = extract<47:40>(v8660)
  t453 = extract<39:32>(v8660)
  t454 = extract<31:24>(v8660)
  t455 = extract<23:16>(v8660)
  t456 = extract<15:8>(v8660)
  t457 = extract<63:56>(v8797)
  t458 = extract<55:48>(v8797)
  t459 = extract<47:40>(v8797)
  t460 = extract<39:32>(v8797)
  t461 = extract<31:24>(v8797)
  t462 = extract<23:16>(v8797)
  t463 = extract<15:8>(v8797)
  t464 = extract<63:56>(v8826)
  t465 = extract<55:48>(v8826)
  t466 = extract<47:40>(v8826)
  t467 = extract<39:32>(v8826)
  t468 = extract<31:24>(v8826)
  t469 = extract<23:16>(v8826)
  t470 = extract<15:8>(v8826)
  t471 = extract<7:0>(v9019)
  t472 = (0x2 * extract<7:0>(v9019))
  t473 = (0x3 * extract<7:0>(v9019))
  t474 = (0x4 * extract<7:0>(v9019))
  t475 = (0x5 * extract<7:0>(v9019))
  t476 = (0x6 * extract<7:0>(v9019))
  t477 = (0x7 * extract<7:0>(v9019))
  t478 = (0x8 * extract<7:0>(v9019))
  t479 = (0x9 * extract<7:0>(v9019))
  t480 = (0xa * extract<7:0>(v9019))
  t481 = (0xb * extract<7:0>(v9019))
  t482 = (0xc * extract<7:0>(v9019))
  t483 = (0xd * extract<7:0>(v9019))
  t484 = (0xe * extract<7:0>(v9019))
  t485 = (0xf * extract<7:0>(v9019))
  t486 = (0x10 * extract<7:0>(v9019))
  t487 = (0x11 * extract<7:0>(v9019))
  t488 = (0x12 * extract<7:0>(v9019))
  t489 = (0x13 * extract<7:0>(v9019))
  t490 = (0x14 * extract<7:0>(v9019))
  t491 = (0x15 * extract<7:0>(v9019))
  t492 = (0x16 * extract<7:0>(v9019))
  t493 = (0x17 * extract<7:0>(v9019))
  t494 = (0x18 * extract<7:0>(v9019))
  t495 = (0x19 * extract<7:0>(v9019))
  t496 = (0x1a * extract<7:0>(v9019))
  t497 = (0x1b * extract<7:0>(v9019))
  t498 = (0x1c * extract<7:0>(v9019))
  t499 = (0x1d * extract<7:0>(v9019))
  t500 = (0x1e * extract<7:0>(v9019))
  t501 = (0x1f * extract<7:0>(v9019))
  t502 = (0x20 * extract<7:0>(v9019))
  t503 = (0x21 * extract<7:0>(v9019))
  t504 = (0x22 * extract<7:0>(v9019))
  t505 = (0x23 * extract<7:0>(v9019))
  t506 = (0x24 * extract<7:0>(v9019))
  t507 = (0x25 * extract<7:0>(v9019))
  t508 = (0x26 * extract<7:0>(v9019))
  t509 = (0x27 * extract<7:0>(v9019))
  t510 = (0x28 * extract<7:0>(v9019))
  t511 = (0x29 * extract<7:0>(v9019))
  t512 = (0x2a * extract<7:0>(v9019))
  t513 = (0x2b * extract<7:0>(v9019))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14100bcb4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b4ea7: mov rbp, rsp
    rbp = v2770;

    // 0x1423b4eb1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1423b4ebc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b4ec8: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1423b4ed0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1423b4ef8: mov rdx, rsi
    rdx = v2848;

    // 0x1423b4efb: mov rax, r8
    rax = v2818;

    // 0x1423b4f0f: mov rsi, r9
    rsi = v2873;

    // 0x1423b4f25: imul rax, rdx
    rax = v2895;

    // 0x1423b4f29: mov r10, rdx
    r10 = v2850;

    // 0x1423b4f3d: mov r11, r8
    r11 = v2818;

    // 0x1423b4f58: mov r8, rdi
    r8 = v2820;

    // 0x1423b4f7a: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1423b4f82: add rsi, rcx
    rsi = t1;

    // 0x1423b4f8c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1423b4f98: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423b4fa1: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1423b4fa9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b4fb8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b4fc7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1423b4fd3: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1423b4fe2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423b4ff1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b5000: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423b500f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b5029: mov rdi, rax
    rdi = v3169;

    // 0x1423b504c: or rdi, rax
    rdi = v3201;

    // 0x1423b5069: mov rax, r9
    rax = v2873;

    // 0x1423b506f: imul rax, r10
    rax = v3259;

    // 0x1423b507e: mov r13, r15
    r13 = v3063;

    // 0x1423b5081: sub r13, rdx
    r13 = t2;

    // 0x1423b5088: mov rcx, rsi
    rcx = v3285;

    // 0x1423b508e: lea r8, [rsi + rax]
    r8 = v3285;

    // 0x1423b50b3: mov r8, rsi
    r8 = v3344;

    // 0x1423b50b6: mov rbx, rsi
    rbx = v3344;

    // 0x1423b50c0: mov rcx, r8
    rcx = v3364;

    // 0x1423b50c7: mov rsi, r8
    rsi = v3364;

    // 0x1423b50de: mov r10, rbx
    r10 = v3355;

    // 0x1423b50e8: mov rcx, r10
    rcx = v3411;

    // 0x1423b50ef: mov r11, r10
    r11 = v3411;

    // 0x1423b512a: mov r10, rbx
    r10 = v3355;

    // 0x1423b5134: mov rcx, r10
    rcx = v3502;

    // 0x1423b513b: mov r11, r10
    r11 = v3502;

    // 0x1423b517e: mov r10, rbx
    r10 = v3355;

    // 0x1423b5188: mov rcx, r10
    rcx = v3616;

    // 0x1423b518f: mov r11, r10
    r11 = v3616;

    // 0x1423b51cb: mov rsi, rcx
    rsi = v3697;

    // 0x1423b51d1: mov rax, r9
    rax = v3710;

    // 0x1423b51d4: sub rax, r13
    rax = v3718;

    // 0x1423b51d7: add r13, rdx
    r13 = v3273;

    // 0x1423b51da: mov r14, qword ptr [rbp - 0x18]
    r14 = v2850;

    // 0x1423b51de: imul rax, r14
    rax = v3720;

    // 0x1423b51e2: mov r8, r15
    r8 = v3063;

    // 0x1423b51ec: mov rcx, r15
    rcx = v3063;

    // 0x1423b51f9: and rcx, r11
    rcx = t3;

    // 0x1423b51fc: lea r10, [r15 + 8]
    r10 = t4;

    // 0x1423b5200: and r10, r11
    r10 = t5;

    // 0x1423b5203: shr r8, 0x23
    r8 = t6;

    // 0x1423b520a: adc r8d, 0
    r8 = t7;

    // 0x1423b520e: shl r8, 0x23
    r8 = t8;

    // 0x1423b5212: sub r10, rdx
    r10 = t9;

    // 0x1423b5215: add r10, r8
    r10 = t10;

    // 0x1423b5222: mov r15, rbx
    r15 = v3355;

    // 0x1423b5233: mov rcx, rbx
    rcx = v3844;

    // 0x1423b523a: mov r11, rbx
    r11 = v3844;

    // 0x1423b5255: mov rcx, r15
    rcx = v3882;

    // 0x1423b5263: mov r12, r15
    r12 = v3882;

    // 0x1423b5298: mov r12, rsi
    r12 = v3708;

    // 0x1423b529f: mov rcx, r9
    rcx = v3710;

    // 0x1423b52a2: sub rcx, r10
    rcx = v3976;

    // 0x1423b52ac: add r10, rsi
    r10 = v3986;

    // 0x1423b52af: mov rdx, r14
    rdx = v3736;

    // 0x1423b52b2: imul rcx, r14
    rcx = v3978;

    // 0x1423b52b6: mov r15, qword ptr [rbp - 0x58]
    r15 = v2818;

    // 0x1423b52ba: mov r11, r15
    r11 = v4002;

    // 0x1423b52d1: mov r14, r15
    r14 = v4002;

    // 0x1423b52e2: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3169;

    // 0x1423b52f8: mov r8, rsi
    r8 = v3986;

    // 0x1423b5302: mov rax, r9
    rax = v3710;

    // 0x1423b5305: sub rax, rdi
    rax = v4108;

    // 0x1423b5308: add rdi, rsi
    rdi = v3986;

    // 0x1423b530b: imul rax, rdx
    rax = v4110;

    // 0x1423b530f: mov r10, rdx
    r10 = v3996;

    // 0x1423b5312: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3063;

    // 0x1423b5327: mov r13, qword ptr [rbp - 0x48]
    r13 = v2820;

    // 0x1423b532e: mov rcx, r15
    rcx = v4002;

    // 0x1423b5361: mov rax, qword ptr [rbp - 0x10]
    rax = v2943;

    // 0x1423b536c: mov rdi, r9
    rdi = v3710;

    // 0x1423b536f: sub rdi, rax
    rdi = v4225;

    // 0x1423b5372: mov r11, rdi
    r11 = v4227;

    // 0x1423b5375: add rax, r8
    rax = v4094;

    // 0x1423b5380: mov rax, r9
    rax = v3710;

    // 0x1423b5383: sub rax, rdx
    rax = v4260;

    // 0x1423b5386: mov r8, rax
    r8 = v4262;

    // 0x1423b5389: add rdx, rsi
    rdx = v3986;

    // 0x1423b5398: mov rax, r9
    rax = v3710;

    // 0x1423b539b: sub rax, rcx
    rax = v4306;

    // 0x1423b539e: mov rdx, rax
    rdx = v4308;

    // 0x1423b53a1: add rcx, rsi
    rcx = v3986;

    // 0x1423b53a8: mov rax, qword ptr [rbp - 0xe8]
    rax = v3065;

    // 0x1423b53e3: sub rdi, rsi
    rdi = v4387;

    // 0x1423b53f3: imul rcx, r10
    rcx = v4405;

    // 0x1423b53f7: add rcx, rsi
    rcx = v4413;

    // 0x1423b53fa: imul r11, r10
    r11 = v4235;

    // 0x1423b5405: imul r8, r10
    r8 = v4270;

    // 0x1423b540d: imul rdx, r10
    rdx = v4316;

    // 0x1423b5458: add rdx, r9
    rdx = v4523;

    // 0x1423b5483: mov rsi, rdi
    rsi = v4581;

    // 0x1423b549d: sub rax, r9
    rax = v4613;

    // 0x1423b54ad: mov r9, rcx
    r9 = v4631;

    // 0x1423b54b5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3091;

    // 0x1423b54b9: mov r8, rdx
    r8 = v4643;

    // 0x1423b54cd: mov rax, r12
    rax = v4668;

    // 0x1423b54db: mov r10, rdi
    r10 = v4681;

    // 0x1423b54f0: add r10, rcx
    r10 = v4694;

    // 0x1423b54f3: mov r15, r10
    r15 = v4709;

    // 0x1423b54f6: add r10, rax
    r10 = v4674;

    // 0x1423b5512: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2854;

    // 0x1423b5563: mov rax, r10
    rax = v4719;

    // 0x1423b55a4: mov r8, qword ptr [rbp - 0x50]
    r8 = v3091;

    // 0x1423b55d3: mov r8, rsi
    r8 = v4792;

    // 0x1423b5660: mov r12, qword ptr [rbp - 0x48]
    r12 = v2820;

    // 0x1423b567b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3063;

    // 0x1423b5682: mov r9, qword ptr [rbp - 0x10]
    r9 = v4237;

    // 0x1423b5686: mov r11, qword ptr [rbp - 0x98]
    r11 = v4425;

    // 0x1423b56b2: btr r10, 0x3f
    r10 = v5267;

    // 0x1423b56d2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3091;

    // 0x1423b56d6: mov rsi, rdi
    rsi = v5450;

    // 0x1423b56e7: mov rax, rsi
    rax = v5454;

    // 0x1423b56ed: mov rcx, rax
    rcx = v5465;

    // 0x1423b5702: mov rdx, rdi
    rdx = v5450;

    // 0x1423b570d: mov r14, rdx
    r14 = v5486;

    // 0x1423b5723: mov r15, qword ptr [rbp - 0x18]
    r15 = v2850;

    // 0x1423b5727: imul rdi, r15
    rdi = v5527;

    // 0x1423b572b: add rax, rcx
    rax = v5470;

    // 0x1423b573a: mov rsi, rax
    rsi = v5535;

    // 0x1423b5740: add rsi, rsi
    rsi = v5555;

    // 0x1423b5743: lea rcx, [rax + r9]
    rcx = v5551;

    // 0x1423b5747: mov r11, rcx
    r11 = v5570;

    // 0x1423b574a: sub rcx, rsi
    rcx = v5570;

    // 0x1423b5750: mov rsi, rax
    rsi = v5535;

    // 0x1423b579e: mov rax, qword ptr [rbp - 0x68]
    rax = v4744;

    // 0x1423b57c0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3355;

    // 0x1423b57ce: mov rcx, rsi
    rcx = v5771;

    // 0x1423b57d5: mov r9, rsi
    r9 = v5771;

    // 0x1423b57e4: add rdx, r8
    rdx = v5752;

    // 0x1423b5809: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3050;

    // 0x1423b580d: mov rax, rsi
    rax = v5842;

    // 0x1423b5810: xor rax, r9
    rax = t11;

    // 0x1423b5813: imul rax, r9
    rax = t12;

    // 0x1423b5817: mov rcx, rax
    rcx = v5853;

    // 0x1423b581a: shr rcx, 0x3c
    rcx = t13;

    // 0x1423b581e: mov r8, rax
    r8 = v5853;

    // 0x1423b5821: shr r8, 0x20
    r8 = t14;

    // 0x1423b5825: shr r8, cl
    r8 = t15;

    // 0x1423b5828: xor r8, rax
    r8 = t16;

    // 0x1423b5835: mov rbx, rsi
    rbx = v5842;

    // 0x1423b5838: xor rbx, r11
    rbx = t17;

    // 0x1423b583b: imul rbx, r11
    rbx = t18;

    // 0x1423b583f: mov rcx, rbx
    rcx = v5900;

    // 0x1423b5842: shr rcx, 0x3c
    rcx = t19;

    // 0x1423b5846: mov rax, rbx
    rax = v5900;

    // 0x1423b5849: shr rax, 0x20
    rax = t20;

    // 0x1423b584d: shr rax, cl
    rax = t21;

    // 0x1423b5850: imul r8, r9
    r8 = t22;

    // 0x1423b5854: xor rax, rbx
    rax = t23;

    // 0x1423b5857: imul rax, r11
    rax = t24;

    // 0x1423b585b: xor r8, rax
    r8 = t25;

    // 0x1423b5868: mov r11, rsi
    r11 = v5842;

    // 0x1423b586b: xor r11, r9
    r11 = t26;

    // 0x1423b586e: imul r11, r9
    r11 = t27;

    // 0x1423b5872: mov rcx, r11
    rcx = v5962;

    // 0x1423b5875: shr rcx, 0x3c
    rcx = t28;

    // 0x1423b5879: mov rbx, r11
    rbx = v5962;

    // 0x1423b587c: shr rbx, 0x20
    rbx = t29;

    // 0x1423b5880: shr rbx, cl
    rbx = t30;

    // 0x1423b588d: xor rcx, r8
    rcx = t31;

    // 0x1423b5890: xor rbx, r11
    rbx = t32;

    // 0x1423b5893: imul rbx, r9
    rbx = t33;

    // 0x1423b5897: xor rbx, rax
    rbx = t34;

    // 0x1423b58a4: xor r9, rbx
    r9 = t35;

    // 0x1423b58a7: or r9, rcx
    r9 = t36;

    // 0x1423b58b4: mov r11, rsi
    r11 = v5842;

    // 0x1423b58b7: xor r11, r8
    r11 = t37;

    // 0x1423b58ba: imul r11, r8
    r11 = t38;

    // 0x1423b58be: mov rcx, r11
    rcx = v6045;

    // 0x1423b58c1: shr rcx, 0x3c
    rcx = t39;

    // 0x1423b58c5: mov rbx, r11
    rbx = v6045;

    // 0x1423b58c8: shr rbx, 0x20
    rbx = t40;

    // 0x1423b58cc: shr rbx, cl
    rbx = t41;

    // 0x1423b58cf: xor rbx, r11
    rbx = t42;

    // 0x1423b58d2: imul rbx, r8
    rbx = t43;

    // 0x1423b58d6: xor rbx, rax
    rbx = t44;

    // 0x1423b58e3: xor rcx, rbx
    rcx = t45;

    // 0x1423b58ee: mov r10, r12
    r10 = v5283;

    // 0x1423b58fe: sub r8, rdi
    r8 = v6116;

    // 0x1423b5909: imul r8, r11
    r8 = v6118;

    // 0x1423b5910: or rcx, r9
    rcx = t46;

    // 0x1423b5913: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4272;

    // 0x1423b5917: mov r9, qword ptr [rbp - 0x78]
    r9 = v4440;

    // 0x1423b591b: mov rcx, qword ptr [r9 + rcx]
    rcx = v5333;

    // 0x1423b5923: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4318;

    // 0x1423b5927: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4455;

    // 0x1423b592e: mov rcx, qword ptr [r9 + rcx]
    rcx = v5333;

    // 0x1423b5939: sete r11b
    r11 = t47;

    // 0x1423b593d: mov rbx, r11
    rbx = v6191;

    // 0x1423b594a: xor rsi, r11
    rsi = t48;

    // 0x1423b594d: imul rsi, r11
    rsi = t49;

    // 0x1423b5951: mov rcx, rsi
    rcx = v6204;

    // 0x1423b5954: shr rcx, 0x3c
    rcx = t50;

    // 0x1423b5958: mov r9, rsi
    r9 = v6204;

    // 0x1423b595b: shr r9, 0x20
    r9 = t51;

    // 0x1423b595f: shr r9, cl
    r9 = t52;

    // 0x1423b5962: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4531;

    // 0x1423b5966: mov r12, qword ptr [rbp - 0x70]
    r12 = v4727;

    // 0x1423b596e: and ebx, r15d
    rbx = t53;

    // 0x1423b5975: xor r9, rsi
    r9 = t54;

    // 0x1423b5978: imul r9, r11
    r9 = t55;

    // 0x1423b597c: xor r9, rax
    r9 = t56;

    // 0x1423b5986: add r8, rdi
    r8 = v6139;

    // 0x1423b5989: mov rax, r9
    rax = v6278;

    // 0x1423b598c: sub rax, r8
    rax = t57;

    // 0x1423b5999: add r9, rax
    r9 = t58;

    // 0x1423b599c: imul r9, rbx
    r9 = t59;

    // 0x1423b59a0: add r9, r8
    r9 = t60;

    // 0x1423b59ad: mov r11, r14
    r11 = v5510;

    // 0x1423b59b0: xor r11, rdi
    r11 = v6336;

    // 0x1423b59b7: mov rcx, r11
    rcx = v6347;

    // 0x1423b59be: mov r8, r11
    r8 = v6347;

    // 0x1423b59c5: shr r8, cl
    r8 = v6362;

    // 0x1423b59d2: mov rsi, r14
    rsi = v5510;

    // 0x1423b59d5: xor r14, rbx
    r14 = v6376;

    // 0x1423b59dc: mov rcx, r14
    rcx = v6387;

    // 0x1423b59e3: mov rax, r14
    rax = v6387;

    // 0x1423b5a15: mov r11, rsi
    r11 = v6378;

    // 0x1423b5a18: xor r11, r8
    r11 = v6454;

    // 0x1423b5a1f: mov rcx, r11
    rcx = v6465;

    // 0x1423b5a26: mov rbx, r11
    rbx = v6465;

    // 0x1423b5a47: mov rdx, r10
    rdx = v6107;

    // 0x1423b5a54: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4496;

    // 0x1423b5a67: sub r8, r9
    r8 = t61;

    // 0x1423b5a8b: mov r10, rsi
    r10 = v6378;

    // 0x1423b5a8e: mov r11, rsi
    r11 = v6378;

    // 0x1423b5a91: xor r11, rdi
    r11 = v6601;

    // 0x1423b5a98: mov rcx, r11
    rcx = v6614;

    // 0x1423b5a9f: mov r14, r11
    r14 = v6614;

    // 0x1423b5aa6: shr r14, cl
    r14 = v6629;

    // 0x1423b5ae2: mov r11, rsi
    r11 = v6378;

    // 0x1423b5ae5: xor r11, rdi
    r11 = v6705;

    // 0x1423b5aec: mov rcx, r11
    rcx = v6716;

    // 0x1423b5af3: mov rdx, r11
    rdx = v6716;

    // 0x1423b5b0e: mov rax, rdx
    rax = v6756;

    // 0x1423b5b11: sub rax, r9
    rax = t62;

    // 0x1423b5b14: sub rax, r8
    rax = v6776;

    // 0x1423b5b21: add r11, rax
    r11 = t63;

    // 0x1423b5b2e: mov rdi, rsi
    rdi = v6378;

    // 0x1423b5b31: xor rdi, rax
    rdi = v6802;

    // 0x1423b5b38: mov rcx, rdi
    rcx = v6813;

    // 0x1423b5b3f: mov rbx, rdi
    rbx = v6813;

    // 0x1423b5b53: mov r15, rsi
    r15 = v6378;

    // 0x1423b5b56: xor r15, r14
    r15 = v6842;

    // 0x1423b5b5d: mov rcx, r15
    rcx = v6853;

    // 0x1423b5b64: mov r13, r15
    r13 = v6853;

    // 0x1423b5b96: mov r14, rsi
    r14 = v6378;

    // 0x1423b5b99: xor r14, rax
    r14 = v6920;

    // 0x1423b5ba0: mov rcx, r14
    rcx = v6931;

    // 0x1423b5ba7: mov r15, r14
    r15 = v6931;

    // 0x1423b5bcc: mov r12, qword ptr [rbp - 0x48]
    r12 = v2820;

    // 0x1423b5bd3: mov rax, qword ptr [rbp - 0x20]
    rax = v4581;

    // 0x1423b5bde: add rdx, r9
    rdx = v6328;

    // 0x1423b5beb: sub r14, rdx
    r14 = t64;

    // 0x1423b5c0e: mov rax, r10
    rax = v6603;

    // 0x1423b5c11: xor rax, rdi
    rax = v7057;

    // 0x1423b5c18: mov rcx, rax
    rcx = v7068;

    // 0x1423b5c1f: mov r13, rax
    r13 = v7068;

    // 0x1423b5c45: mov rdi, rcx
    rdi = v7132;

    // 0x1423b5c52: xor r10, rsi
    r10 = v7136;

    // 0x1423b5c59: mov rcx, r10
    rcx = v7145;

    // 0x1423b5c60: mov r13, r10
    r13 = v7145;

    // 0x1423b5c7a: sub r13, r9
    r13 = t65;

    // 0x1423b5c7d: sub r13, r8
    r13 = v7201;

    // 0x1423b5c80: sub r13, r11
    r13 = v7209;

    // 0x1423b5c83: sub r13, r14
    r13 = v7217;

    // 0x1423b5c90: add rax, r13
    rax = t66;

    // 0x1423b5c93: add rdx, qword ptr [rbp - 0x108]
    rdx = t67;

    // 0x1423b5c9a: add rdx, r14
    rdx = v7243;

    // 0x1423b5ca7: add rcx, rdx
    rcx = t68;

    // 0x1423b5cae: mov r13, rdi
    r13 = v7176;

    // 0x1423b5cb1: add rcx, rax
    rcx = v7261;

    // 0x1423b5cd5: mov r9, r12
    r9 = v6991;

    // 0x1423b5cde: mov r8, qword ptr [rbp - 0x38]
    r8 = v6161;

    // 0x1423b5ce2: shr r8, cl
    r8 = t69;

    // 0x1423b5ce5: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2997;

    // 0x1423b5cec: add r8, rdi
    r8 = t70;

    // 0x1423b5cf4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2964;

    // 0x1423b5cfb: add rsi, r8
    rsi = v7355;

    // 0x1423b5cfe: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x1423b5d12: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2805;

    // 0x1423b5d19: imul rax, rcx
    rax = t71;

    // 0x1423b5d1d: add rax, rdi
    rax = t72;

    // 0x1423b5d20: add rdi, rcx
    rdi = t73;

    // 0x1423b5d23: mov r14, qword ptr [rbp - 0x10]
    r14 = v6249;

    // 0x1423b5d27: or r14, qword ptr [rbp - 0x40]
    r14 = t74;

    // 0x1423b5d2b: imul rdx, r14
    rdx = t75;

    // 0x1423b5d2f: sub rax, rdx
    rax = t76;

    // 0x1423b5d32: sub rax, r8
    rax = v7420;

    // 0x1423b5d35: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3018;

    // 0x1423b5d3c: sub rcx, rdx
    rcx = t77;

    // 0x1423b5d3f: sub rcx, r8
    rcx = v7438;

    // 0x1423b5d42: sub rdi, rdx
    rdi = t78;

    // 0x1423b5d45: sub rdi, r8
    rdi = v7454;

    // 0x1423b5d48: add rdx, rsi
    rdx = t79;

    // 0x1423b5d4b: mov r10, qword ptr [rbp - 0x30]
    r10 = v6687;

    // 0x1423b5d4f: mov r15, r10
    r15 = v7478;

    // 0x1423b5d52: mov r11, qword ptr [rbp - 0x28]
    r11 = v6557;

    // 0x1423b5d56: or r15, r11
    r15 = v7482;

    // 0x1423b5d5d: mov rsi, rcx
    rsi = v7446;

    // 0x1423b5d60: sub rsi, rax
    rsi = v7495;

    // 0x1423b5d63: mov rcx, rdi
    rcx = v7462;

    // 0x1423b5d66: sub rcx, rax
    rcx = v7505;

    // 0x1423b5d69: add rdx, rax
    rdx = v7470;

    // 0x1423b5d6c: mov r12, qword ptr [rbp - 0x68]
    r12 = v7024;

    // 0x1423b5d74: sub rcx, rsi
    rcx = v7507;

    // 0x1423b5d77: add rdx, rsi
    rdx = v7515;

    // 0x1423b5d84: add rax, rdx
    rax = t80;

    // 0x1423b5d8b: add rax, rcx
    rax = v7547;

    // 0x1423b5d98: mov rbx, r9
    rbx = v7315;

    // 0x1423b5db2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3037;

    // 0x1423b5db9: mov r9, qword ptr [rbp - 0x138]
    r9 = v3130;

    // 0x1423b5dc0: sub r8, r9
    r8 = t81;

    // 0x1423b5dc3: mov rsi, r14
    rsi = v7409;

    // 0x1423b5dc6: or rsi, r11
    rsi = v7611;

    // 0x1423b5dc9: or rsi, r10
    rsi = v7613;

    // 0x1423b5dd3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3576;

    // 0x1423b5dda: or rsi, rdi
    rsi = t82;

    // 0x1423b5ddd: mov r11, qword ptr [rbp - 0x128]
    r11 = v3478;

    // 0x1423b5de4: mov rdx, r11
    rdx = v7647;

    // 0x1423b5df5: or rsi, rdx
    rsi = t83;

    // 0x1423b5dff: mov rdx, rsi
    rdx = v7669;

    // 0x1423b5e02: imul rdx, r8
    rdx = t84;

    // 0x1423b5e06: mov rsi, rcx
    rsi = v7580;

    // 0x1423b5e09: sub rsi, r9
    rsi = t85;

    // 0x1423b5e0c: add r9, rdx
    r9 = t86;

    // 0x1423b5e0f: sub rsi, rdx
    rsi = t87;

    // 0x1423b5e12: sub r8, rdx
    r8 = t88;

    // 0x1423b5e15: mov r10, r12
    r10 = v7523;

    // 0x1423b5e1c: add r9, rsi
    r9 = v7703;

    // 0x1423b5e1f: mov rdx, r8
    rdx = v7719;

    // 0x1423b5e22: sub rdx, rsi
    rdx = v7741;

    // 0x1423b5e25: mov rsi, r13
    rsi = v7273;

    // 0x1423b5e30: add rdx, r9
    rdx = v7733;

    // 0x1423b5e33: mov r8, rdx
    r8 = v7768;

    // 0x1423b5e43: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3063;

    // 0x1423b5e4a: sub rdx, r13
    rdx = t89;

    // 0x1423b5e57: add rbx, rdx
    rbx = t90;

    // 0x1423b5e5a: mov rdx, rsi
    rdx = v7751;

    // 0x1423b5e5d: or rdx, r12
    rdx = v7523;

    // 0x1423b5e6a: mov r9, qword ptr [rbp - 0x78]
    r9 = v6663;

    // 0x1423b5e72: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1423b5e79: mov r9, qword ptr [rbp - 0x20]
    r9 = v7275;

    // 0x1423b5e8b: setne al
    rax = t91;

    // 0x1423b5e9b: or al, cl
    rax = t91;

    // 0x1423b5e9d: and al, sil
    rax = t91;

    // 0x1423b5ea3: or rax, rdx
    rax = v7899;

    // 0x1423b5ea6: imul rbx, rax
    rbx = v7799;

    // 0x1423b5eaa: add r9, rbx
    r9 = t92;

    // 0x1423b5ebf: imul rsi, rax
    rsi = v7931;

    // 0x1423b5ed0: imul rax, qword ptr [rbp - 0xe8]
    rax = v3065;

    // 0x1423b5ee0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6161;

    // 0x1423b5ee4: mov rax, rcx
    rax = v7962;

    // 0x1423b5ee7: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3143;

    // 0x1423b5eee: or rax, r13
    rax = t93;

    // 0x1423b5ef1: lea rsi, [rcx + r13]
    rsi = t94;

    // 0x1423b5ef5: mov r9, rsi
    r9 = v7975;

    // 0x1423b5ef8: sub rsi, rax
    rsi = t95;

    // 0x1423b5efb: mov rax, r13
    rax = v7966;

    // 0x1423b5f08: and rax, r8
    rax = t96;

    // 0x1423b5f0b: and r9, r8
    r9 = t97;

    // 0x1423b5f0e: mov rbx, r13
    rbx = v7966;

    // 0x1423b5f11: shr rbx, 0x23
    rbx = t98;

    // 0x1423b5f15: shr rcx, 0x23
    rcx = t99;

    // 0x1423b5f19: mov r13d, ecx
    r13 = t100;

    // 0x1423b5f1c: or r13d, ebx
    r13 = t101;

    // 0x1423b5f22: adc ecx, ebx
    rcx = t102;

    // 0x1423b5f24: and rsi, r8
    rsi = t103;

    // 0x1423b5f2a: sbb ecx, r13d
    rcx = t104;

    // 0x1423b5f2d: shl rcx, 0x23
    rcx = t105;

    // 0x1423b5f31: or rcx, rsi
    rcx = t106;

    // 0x1423b5f34: or r14, qword ptr [rbp - 0xe0]
    r14 = t107;

    // 0x1423b5f3b: or r11, rdi
    r11 = v7647;

    // 0x1423b5f3e: or r14, r11
    r14 = t108;

    // 0x1423b5f4b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3078;

    // 0x1423b5f52: imul rax, rsi
    rax = t109;

    // 0x1423b5f56: sub rsi, rcx
    rsi = t110;

    // 0x1423b5f59: imul r14, rsi
    r14 = t111;

    // 0x1423b5f5d: sub rax, rcx
    rax = t112;

    // 0x1423b5f60: sub rax, r14
    rax = t113;

    // 0x1423b5f63: sub rsi, r14
    rsi = t114;

    // 0x1423b5f66: lea r9, [r14 + rcx]
    r9 = t115;

    // 0x1423b5f6e: add r9, rax
    r9 = v8152;

    // 0x1423b5f71: sub rsi, rax
    rsi = v8144;

    // 0x1423b5f78: add rsi, r9
    rsi = v8158;

    // 0x1423b5f83: mov rax, qword ptr [rbp - 0xf8]
    rax = v3169;

    // 0x1423b5f8a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5422;

    // 0x1423b5f91: sub rdi, rax
    rdi = v8199;

    // 0x1423b5f94: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6126;

    // 0x1423b5f98: imul rdi, rsi
    rdi = v8201;

    // 0x1423b5f9c: add rdi, rax
    rdi = v8211;

    // 0x1423b5fb8: add rbx, r14
    rbx = v8229;

    // 0x1423b5fbb: imul rbx, rsi
    rbx = v8231;

    // 0x1423b5fcf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6249;

    // 0x1423b5fd3: imul rax, rsi
    rax = t116;

    // 0x1423b5fd7: sub r14, rax
    r14 = t117;

    // 0x1423b5fe4: add r13, r14
    r13 = t118;

    // 0x1423b5feb: or r15, rsi
    r15 = v8261;

    // 0x1423b5fee: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3091;

    // 0x1423b5ff5: imul r15, rsi
    r15 = t119;

    // 0x1423b5ff9: add rdi, r15
    rdi = t120;

    // 0x1423b5ffc: sub rsi, r15
    rsi = t121;

    // 0x1423b5fff: mov r9, qword ptr [rbp - 0x88]
    r9 = v5698;

    // 0x1423b6006: sub r9, rdi
    r9 = t122;

    // 0x1423b6009: mov r8, r10
    r8 = v7727;

    // 0x1423b6010: sub rsi, r9
    rsi = v8318;

    // 0x1423b6013: add r9, rdi
    r9 = v8310;

    // 0x1423b6016: mov r15, qword ptr [rbp - 0x70]
    r15 = v7273;

    // 0x1423b601e: add r9, rsi
    r9 = v8350;

    // 0x1423b6033: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2820;

    // 0x1423b603a: mov r10, qword ptr [rbp - 0x148]
    r10 = v3104;

    // 0x1423b6041: sub r10, rsi
    r10 = t123;

    // 0x1423b604e: add r9, r10
    r9 = t124;

    // 0x1423b606d: or rsi, r15
    rsi = v8435;

    // 0x1423b6070: imul r9, rsi
    r9 = v8406;

    // 0x1423b6074: add r10, r9
    r10 = t125;

    // 0x1423b608c: mov r11, qword ptr [rbp - 0x150]
    r11 = v3117;

    // 0x1423b6093: sub r11, r9
    r11 = t126;

    // 0x1423b60a0: add r10, r11
    r10 = t127;

    // 0x1423b60a3: imul r10, rsi
    r10 = v8493;

    // 0x1423b60b4: add rsi, r10
    rsi = t128;

    // 0x1423b60bf: or rdx, qword ptr [rbp - 0xb8]
    rdx = v7620;

    // 0x1423b60c6: or rdx, qword ptr [rbp - 0xd8]
    rdx = t129;

    // 0x1423b60cd: or rdx, qword ptr [rbp - 0xb0]
    rdx = t130;

    // 0x1423b60d4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3143;

    // 0x1423b60db: sub rsi, rcx
    rsi = t131;

    // 0x1423b60de: imul rdx, rsi
    rdx = t132;

    // 0x1423b60e2: add rdx, rcx
    rdx = t133;

    // 0x1423b60ed: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3156;

    // 0x1423b60f4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6178;

    // 0x1423b60fb: sub rsi, rcx
    rsi = t134;

    // 0x1423b60fe: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7669;

    // 0x1423b6105: imul r9, rsi
    r9 = t135;

    // 0x1423b6109: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7580;

    // 0x1423b6110: sub rdi, rcx
    rdi = t136;

    // 0x1423b6113: lea rdx, [r9 + rcx]
    rdx = t137;

    // 0x1423b6117: sub rdi, r9
    rdi = t138;

    // 0x1423b611a: sub rsi, r9
    rsi = t139;

    // 0x1423b611d: mov r10, r8
    r10 = v8336;

    // 0x1423b6124: add rdx, rdi
    rdx = v8616;

    // 0x1423b6127: sub rsi, rdi
    rsi = v8626;

    // 0x1423b612e: add rsi, rdx
    rsi = v8640;

    // 0x1423b6139: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2854;

    // 0x1423b6140: mov rcx, rsi
    rcx = v8679;

    // 0x1423b6143: mov r9, qword ptr [rbp - 0x108]
    r9 = v2792;

    // 0x1423b615a: imul rdx, qword ptr [rbp - 0x10]
    rdx = t140;

    // 0x1423b615f: sub rsi, rdx
    rsi = t141;

    // 0x1423b616c: add rcx, rsi
    rcx = t142;

    // 0x1423b6174: add rsi, qword ptr [rbp - 0x90]
    rsi = t143;

    // 0x1423b617b: sub rsi, rcx
    rsi = v8729;

    // 0x1423b617e: mov r8, rsi
    r8 = v8737;

    // 0x1423b618b: add rsi, r8
    rsi = t144;

    // 0x1423b6193: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x1423b6197: add rdx, r9
    rdx = t145;

    // 0x1423b619a: add rdx, rdi
    rdx = t146;

    // 0x1423b619d: add rdx, rcx
    rdx = v8771;

    // 0x1423b61aa: add rcx, rdx
    rcx = t147;

    // 0x1423b61ad: add rcx, rsi
    rcx = v8789;

    // 0x1423b61c5: add rcx, qword ptr [rbp - 0xa8]
    rcx = t148;

    // 0x1423b61e3: sub r14, r13
    r14 = v8267;

    // 0x1423b61f0: add rdx, r14
    rdx = t149;

    // 0x1423b61f7: sub r14, rdx
    r14 = v8851;

    // 0x1423b6204: add rsi, r14
    rsi = t150;

    // 0x1423b620b: add rcx, rdi
    rcx = v8761;

    // 0x1423b6211: add rcx, rax
    rcx = t151;

    // 0x1423b6214: add rcx, r13
    rcx = v8911;

    // 0x1423b6217: add rcx, rdx
    rcx = v8919;

    // 0x1423b621a: add rcx, rsi
    rcx = v8927;

    // 0x1423b6227: add rax, rcx
    rax = t152;

    // 0x1423b622a: add rax, qword ptr [rbp - 0x20]
    rax = t153;

    // 0x1423b6235: pop rbp
    rbp = v2057;

    // 0x1404161b6: mov rsp, r12
    rsp = v7836;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7559;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7776;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7912;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8178;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8364;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8453;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8515;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8569;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8660;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404161c6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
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
    *(uint8_t*)0x7fff001fee97 = t168;
    *(uint8_t*)0x7fff001fee96 = t169;
    *(uint8_t*)0x7fff001fee95 = t170;
    *(uint8_t*)0x7fff001fee94 = t171;
    *(uint8_t*)0x7fff001fee93 = t172;
    *(uint8_t*)0x7fff001fee92 = t173;
    *(uint8_t*)0x7fff001fee91 = t174;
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
    *(uint8_t*)0x7fff001feecf = t175;
    *(uint8_t*)0x7fff001feece = t176;
    *(uint8_t*)0x7fff001feecd = t177;
    *(uint8_t*)0x7fff001feecc = t178;
    *(uint8_t*)0x7fff001feecb = t179;
    *(uint8_t*)0x7fff001feeca = t180;
    *(uint8_t*)0x7fff001feec9 = t181;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001fef2f = t189;
    *(uint8_t*)0x7fff001fef2e = t190;
    *(uint8_t*)0x7fff001fef2d = t191;
    *(uint8_t*)0x7fff001fef2c = t192;
    *(uint8_t*)0x7fff001fef2b = t193;
    *(uint8_t*)0x7fff001fef2a = t194;
    *(uint8_t*)0x7fff001fef29 = t195;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t196;
    *(uint8_t*)0x7fff001fef3e = t197;
    *(uint8_t*)0x7fff001fef3d = t198;
    *(uint8_t*)0x7fff001fef3c = t199;
    *(uint8_t*)0x7fff001fef3b = t200;
    *(uint8_t*)0x7fff001fef3a = t201;
    *(uint8_t*)0x7fff001fef39 = t202;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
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
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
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
    *(uint8_t*)0x7fff001fef97 = t217;
    *(uint8_t*)0x7fff001fef96 = t218;
    *(uint8_t*)0x7fff001fef95 = t219;
    *(uint8_t*)0x7fff001fef94 = t220;
    *(uint8_t*)0x7fff001fef93 = t221;
    *(uint8_t*)0x7fff001fef92 = t222;
    *(uint8_t*)0x7fff001fef91 = t223;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t224;
    *(uint8_t*)0x7fff001fef9e = t225;
    *(uint8_t*)0x7fff001fef9d = t226;
    *(uint8_t*)0x7fff001fef9c = t227;
    *(uint8_t*)0x7fff001fef9b = t228;
    *(uint8_t*)0x7fff001fef9a = t229;
    *(uint8_t*)0x7fff001fef99 = t230;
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
    *(uint8_t*)0x7fff001fefb7 = t231;
    *(uint8_t*)0x7fff001fefb6 = t232;
    *(uint8_t*)0x7fff001fefb5 = t233;
    *(uint8_t*)0x7fff001fefb4 = t234;
    *(uint8_t*)0x7fff001fefb3 = t235;
    *(uint8_t*)0x7fff001fefb2 = t236;
    *(uint8_t*)0x7fff001fefb1 = t237;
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

    // 0x140468745: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14100bcc5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14100bcd6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b4ea6: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b4eb5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x85;
    *(uint8_t*)0x7fff001fed2e = 0x66;
    *(uint8_t*)0x7fff001fed2d = 0xfe;
    *(uint8_t*)0x7fff001fed2c = 0x7e;
    *(uint8_t*)0x7fff001fed2b = 0x59;
    *(uint8_t*)0x7fff001fed2a = 0xb4;
    *(uint8_t*)0x7fff001fed29 = 0x24;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1423b4ec1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t238;
    *(uint8_t*)0x7fff001fed76 = t239;
    *(uint8_t*)0x7fff001fed75 = t240;
    *(uint8_t*)0x7fff001fed74 = t241;
    *(uint8_t*)0x7fff001fed73 = t242;
    *(uint8_t*)0x7fff001fed72 = t243;
    *(uint8_t*)0x7fff001fed71 = t244;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1423b4ef1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x18871131d4c6903c;

    // 0x1423b4f01: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xc2;
    *(uint64_t*)0x7fff001fed30 = v2854;

    // 0x1423b4f2c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1423b4f40: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1423b4f47: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x1423b4f5b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x9b;
    *(uint8_t*)0x7fff001fedee = 0x18;
    *(uint8_t*)0x7fff001feded = 0xa4;
    *(uint8_t*)0x7fff001fedec = 0x5;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0xe;
    *(uint8_t*)0x7fff001fede9 = 0x74;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x1423b4f5f: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2964;

    // 0x1423b4f73: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xde;
    *(uint8_t*)0x7fff001fed06 = 0x3d;
    *(uint8_t*)0x7fff001fed05 = 0xaa;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0x30;
    *(uint8_t*)0x7fff001fed02 = 0x4a;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2997;

    // 0x1423b4f85: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t245;
    *(uint8_t*)0x7fff001fed7e = t246;
    *(uint8_t*)0x7fff001fed7d = t247;
    *(uint8_t*)0x7fff001fed7c = t248;
    *(uint8_t*)0x7fff001fed7b = t249;
    *(uint8_t*)0x7fff001fed7a = t250;
    *(uint8_t*)0x7fff001fed79 = t251;
    *(uint64_t*)0x7fff001fed78 = v3018;

    // 0x1423b4f91: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t252;
    *(uint8_t*)0x7fff001fed6e = t253;
    *(uint8_t*)0x7fff001fed6d = t254;
    *(uint8_t*)0x7fff001fed6c = t255;
    *(uint8_t*)0x7fff001fed6b = t256;
    *(uint8_t*)0x7fff001fed6a = t257;
    *(uint8_t*)0x7fff001fed69 = t258;
    *(uint64_t*)0x7fff001fed68 = v3037;

    // 0x1423b4f9d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t259;
    *(uint8_t*)0x7fff001fee06 = t260;
    *(uint8_t*)0x7fff001fee05 = t261;
    *(uint8_t*)0x7fff001fee04 = t262;
    *(uint8_t*)0x7fff001fee03 = t263;
    *(uint8_t*)0x7fff001fee02 = t264;
    *(uint8_t*)0x7fff001fee01 = t265;
    *(uint64_t*)0x7fff001fee00 = v3050;

    // 0x1423b4fb1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3065;

    // 0x1423b4fc0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t266;
    *(uint8_t*)0x7fff001fecf6 = t267;
    *(uint8_t*)0x7fff001fecf5 = t268;
    *(uint8_t*)0x7fff001fecf4 = t269;
    *(uint8_t*)0x7fff001fecf3 = t270;
    *(uint8_t*)0x7fff001fecf2 = t271;
    *(uint8_t*)0x7fff001fecf1 = t272;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x1423b4fcf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3091;

    // 0x1423b4fdb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t273;
    *(uint8_t*)0x7fff001fecee = t274;
    *(uint8_t*)0x7fff001feced = t275;
    *(uint8_t*)0x7fff001fecec = t276;
    *(uint8_t*)0x7fff001feceb = t277;
    *(uint8_t*)0x7fff001fecea = t278;
    *(uint8_t*)0x7fff001fece9 = t279;
    *(uint64_t*)0x7fff001fece8 = v3104;

    // 0x1423b4fea: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t280;
    *(uint8_t*)0x7fff001fece6 = t281;
    *(uint8_t*)0x7fff001fece5 = t282;
    *(uint8_t*)0x7fff001fece4 = t283;
    *(uint8_t*)0x7fff001fece3 = t284;
    *(uint8_t*)0x7fff001fece2 = t285;
    *(uint8_t*)0x7fff001fece1 = t286;
    *(uint64_t*)0x7fff001fece0 = v3117;

    // 0x1423b4ff9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t287;
    *(uint8_t*)0x7fff001fecfe = t288;
    *(uint8_t*)0x7fff001fecfd = t289;
    *(uint8_t*)0x7fff001fecfc = t290;
    *(uint8_t*)0x7fff001fecfb = t291;
    *(uint8_t*)0x7fff001fecfa = t292;
    *(uint8_t*)0x7fff001fecf9 = t293;
    *(uint64_t*)0x7fff001fecf8 = v3130;

    // 0x1423b5008: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t294;
    *(uint8_t*)0x7fff001fed46 = t295;
    *(uint8_t*)0x7fff001fed45 = t296;
    *(uint8_t*)0x7fff001fed44 = t297;
    *(uint8_t*)0x7fff001fed43 = t298;
    *(uint8_t*)0x7fff001fed42 = t299;
    *(uint8_t*)0x7fff001fed41 = t300;
    *(uint64_t*)0x7fff001fed40 = v3143;

    // 0x1423b5017: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t301;
    *(uint8_t*)0x7fff001fecde = t302;
    *(uint8_t*)0x7fff001fecdd = t303;
    *(uint8_t*)0x7fff001fecdc = t304;
    *(uint8_t*)0x7fff001fecdb = t305;
    *(uint8_t*)0x7fff001fecda = t306;
    *(uint8_t*)0x7fff001fecd9 = t307;
    *(uint64_t*)0x7fff001fecd8 = v3156;

    // 0x1423b5022: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3169;

    // 0x1423b5041: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b509d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b5119: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3478;

    // 0x1423b514f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3440;

    // 0x1423b5165: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3576;

    // 0x1423b51af: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x54a2cbb69fdc1f1e;

    // 0x1423b51b6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3680;

    // 0x1423b51e5: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t308;
    *(uint8_t*)0x7fff001fed66 = t309;
    *(uint8_t*)0x7fff001fed65 = t310;
    *(uint8_t*)0x7fff001fed64 = t311;
    *(uint8_t*)0x7fff001fed63 = t312;
    *(uint8_t*)0x7fff001fed62 = t313;
    *(uint8_t*)0x7fff001fed61 = t314;
    *(uint64_t*)0x7fff001fed60 = v3063;

    // 0x1423b5207: cmp r10, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x1423b520a: adc r8d, 0
    *(bytes<0>*)<sym> = t316;

    // 0x1423b5225: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3355;

    // 0x1423b525c: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1423b52dc: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x45dd373fc;

    // 0x1423b52e9: mov qword ptr [rax + r13], r11
    *(uint64_t*)0x7fff001fecd0 = v4056;

    // 0x1423b52f4: mov qword ptr [rcx + r10], r8
    *(uint64_t*)0x7fff001fecd0 = v4076;

    // 0x1423b5319: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001fecd7 = t317;
    *(uint8_t*)0x7fff001fecd6 = t318;
    *(uint8_t*)0x7fff001fecd5 = t319;
    *(uint8_t*)0x7fff001fecd4 = t320;
    *(uint8_t*)0x7fff001fecd3 = t321;
    *(uint8_t*)0x7fff001fecd2 = t322;
    *(uint8_t*)0x7fff001fecd1 = t323;
    *(uint64_t*)0x7fff001fecd0 = v4132;

    // 0x1423b5378: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4237;

    // 0x1423b538c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4272;

    // 0x1423b5394: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3970;

    // 0x1423b53a4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4318;

    // 0x1423b53fe: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4425;

    // 0x1423b5409: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4440;

    // 0x1423b5411: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4455;

    // 0x1423b5422: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe7123abc066d459d;

    // 0x1423b5425: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423b5433: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe7123abc066d459e;

    // 0x1423b543f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4496;

    // 0x1423b545b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4531;

    // 0x1423b5469: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xdf714fbe7ffdde01;

    // 0x1423b546c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1423b547c: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xdf714fbe7ffdde02;

    // 0x1423b5486: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4581;

    // 0x1423b54e9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4694;

    // 0x1423b54fd: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4727;

    // 0x1423b550e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4744;

    // 0x1423b551c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4764;

    // 0x1423b557e: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b5585: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x1423b55dc: cmp qword ptr [rbp - 0x118], r15
    *(bytes<0>*)<sym> = v4694;

    // 0x1423b55e6: cmp rsi, r15
    *(bytes<0>*)<sym> = v4792;

    // 0x1423b55fa: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x19fa8e;

    // 0x1423b5617: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b5625: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b566d: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xffe072a4;

    // 0x1423b5675: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b568d: mov qword ptr [r11 + r9], r8
    *(uint8_t*)0x7fff001fecd7 = t324;
    *(uint8_t*)0x7fff001fecd6 = t325;
    *(uint8_t*)0x7fff001fecd5 = t326;
    *(uint8_t*)0x7fff001fecd4 = t327;
    *(uint8_t*)0x7fff001fecd3 = t328;
    *(uint8_t*)0x7fff001fecd2 = t329;
    *(uint8_t*)0x7fff001fecd1 = t330;
    *(uint64_t*)0x7fff001fecd0 = v5333;

    // 0x1423b569b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b56ba: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xfe;
    *(uint8_t*)0x7fff001fed9e = 0x35;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0x3f;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0xdf;
    *(uint8_t*)0x7fff001fed99 = 0x71;
    *(uint64_t*)0x7fff001fed98 = v5422;

    // 0x1423b5774: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b577c: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b5791: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xf;
    *(uint8_t*)0x7fff001fedae = 0xf5;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x43;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x9f;
    *(uint64_t*)0x7fff001feda8 = v5698;

    // 0x1423b5905: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6126;

    // 0x1423b591f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t331;
    *(uint8_t*)0x7fff001fedfe = t332;
    *(uint8_t*)0x7fff001fedfd = t333;
    *(uint8_t*)0x7fff001fedfc = t334;
    *(uint8_t*)0x7fff001fedfb = t335;
    *(uint8_t*)0x7fff001fedfa = t336;
    *(uint8_t*)0x7fff001fedf9 = t337;
    *(uint64_t*)0x7fff001fedf8 = v6161;

    // 0x1423b5932: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t338;
    *(uint8_t*)0x7fff001fed96 = t339;
    *(uint8_t*)0x7fff001fed95 = t340;
    *(uint8_t*)0x7fff001fed94 = t341;
    *(uint8_t*)0x7fff001fed93 = t342;
    *(uint8_t*)0x7fff001fed92 = t343;
    *(uint8_t*)0x7fff001fed91 = t344;
    *(uint64_t*)0x7fff001fed90 = v6178;

    // 0x1423b596a: mov qword ptr [r12 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5804;

    // 0x1423b596e: and ebx, r15d
    *(bytes<0>*)<sym> = t345;

    // 0x1423b5971: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v6249;

    // 0x1423b597f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v6278;

    // 0x1423b5a6d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6557;

    // 0x1423b5a78: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0xa3;
    *(uint8_t*)0x7fff001fedb5 = 0xf1;
    *(uint8_t*)0x7fff001fedb4 = 0xfb;
    *(uint8_t*)0x7fff001fedb3 = 0x8f;
    *(uint8_t*)0x7fff001fedb2 = 0x8f;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v6574;

    // 0x1423b5ac0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9b;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x4a;
    *(uint8_t*)0x7fff001fedbc = 0x73;
    *(uint8_t*)0x7fff001fedbb = 0x9d;
    *(uint8_t*)0x7fff001fedba = 0xea;
    *(uint8_t*)0x7fff001fedb9 = 0x62;
    *(uint64_t*)0x7fff001fedb8 = v6663;

    // 0x1423b5ad4: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6687;

    // 0x1423b5b07: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x8b;
    *(uint8_t*)0x7fff001feda6 = 0xf9;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x52;
    *(uint8_t*)0x7fff001feda3 = 0xe3;
    *(uint8_t*)0x7fff001feda2 = 0x3e;
    *(uint8_t*)0x7fff001feda1 = 0x30;
    *(uint64_t*)0x7fff001feda0 = v6756;

    // 0x1423b5bf2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7024;

    // 0x1423b5c3f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10be8169b544a966;

    // 0x1423b5cb4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t360;
    *(uint8_t*)0x7fff001fee16 = t361;
    *(uint8_t*)0x7fff001fee15 = t362;
    *(uint8_t*)0x7fff001fee14 = t363;
    *(uint8_t*)0x7fff001fee13 = t364;
    *(uint8_t*)0x7fff001fee12 = t365;
    *(uint8_t*)0x7fff001fee11 = t366;
    *(uint64_t*)0x7fff001fee10 = v7275;

    // 0x1423b5dab: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x36;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0xd6;
    *(uint8_t*)0x7fff001fed74 = 0x9a;
    *(uint8_t*)0x7fff001fed73 = 0xef;
    *(uint8_t*)0x7fff001fed72 = 0xa7;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v7580;

    // 0x1423b5dcc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t367;
    *(uint8_t*)0x7fff001fed7e = t368;
    *(uint8_t*)0x7fff001fed7d = t369;
    *(uint8_t*)0x7fff001fed7c = t370;
    *(uint8_t*)0x7fff001fed7b = t371;
    *(uint8_t*)0x7fff001fed7a = t372;
    *(uint8_t*)0x7fff001fed79 = t373;
    *(uint64_t*)0x7fff001fed78 = v7620;

    // 0x1423b5dee: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7651;

    // 0x1423b5df8: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t374;
    *(uint8_t*)0x7fff001fed6e = t375;
    *(uint8_t*)0x7fff001fed6d = t376;
    *(uint8_t*)0x7fff001fed6c = t377;
    *(uint8_t*)0x7fff001fed6b = t378;
    *(uint8_t*)0x7fff001fed6a = t379;
    *(uint8_t*)0x7fff001fed69 = t380;
    *(uint64_t*)0x7fff001fed68 = v7669;

    // 0x1423b5e28: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7273;

    // 0x1423b5e7d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t381;
    *(uint8_t*)0x7fff001fee46 = t382;
    *(uint8_t*)0x7fff001fee45 = t383;
    *(uint8_t*)0x7fff001fee44 = t384;
    *(uint8_t*)0x7fff001fee43 = t385;
    *(uint8_t*)0x7fff001fee42 = t386;
    *(uint8_t*)0x7fff001fee41 = t387;
    *(uint64_t*)0x7fff001fee40 = v7838;

    // 0x1423b5e81: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v7559;

    // 0x1423b5e86: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v7776;

    // 0x1423b5ead: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
    *(uint64_t*)0x7fff001feec8 = v7912;

    // 0x1423b5ed8: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7947;

    // 0x1423b5f19: mov r13d, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1423b5f1c: or r13d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1423b5f1f: cmp r9, rax
    *(bytes<0>*)<sym> = t411;

    // 0x1423b5f22: adc ecx, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1423b5f27: cmp r9, rsi
    *(bytes<0>*)<sym> = t413;

    // 0x1423b5f2a: sbb ecx, r13d
    *(bytes<0>*)<sym> = t414;

    // 0x1423b5f7b: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v8178;

    // 0x1423b6021: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t422;
    *(uint8_t*)0x7fff001fef36 = t423;
    *(uint8_t*)0x7fff001fef35 = t424;
    *(uint8_t*)0x7fff001fef34 = t425;
    *(uint8_t*)0x7fff001fef33 = t426;
    *(uint8_t*)0x7fff001fef32 = t427;
    *(uint8_t*)0x7fff001fef31 = t428;
    *(uint64_t*)0x7fff001fef30 = v8364;

    // 0x1423b6077: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v8453;

    // 0x1423b60b7: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v8515;

    // 0x1423b60e5: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v8569;

    // 0x1423b6131: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v8660;

    // 0x1423b61b0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v8797;

    // 0x1423b61cc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v8826;

    // 0x1404161b9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1404161be;

    // 0x1404161c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x1404161ca;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t471;
    *(uint8_t*)0xfe35733f51df717f = t471;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t472;
    *(uint8_t*)0xfe35733f51df717f = t472;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t473;
    *(uint8_t*)0xfe35733f51df717f = t473;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t474;
    *(uint8_t*)0xfe35733f51df717f = t474;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t475;
    *(uint8_t*)0xfe35733f51df717f = t475;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t476;
    *(uint8_t*)0xfe35733f51df717f = t476;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t477;
    *(uint8_t*)0xfe35733f51df717f = t477;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t478;
    *(uint8_t*)0xfe35733f51df717f = t478;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t479;
    *(uint8_t*)0xfe35733f51df717f = t479;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t480;
    *(uint8_t*)0xfe35733f51df717f = t480;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t481;
    *(uint8_t*)0xfe35733f51df717f = t481;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t482;
    *(uint8_t*)0xfe35733f51df717f = t482;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t483;
    *(uint8_t*)0xfe35733f51df717f = t483;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t484;
    *(uint8_t*)0xfe35733f51df717f = t484;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t485;
    *(uint8_t*)0xfe35733f51df717f = t485;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t486;
    *(uint8_t*)0xfe35733f51df717f = t486;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t487;
    *(uint8_t*)0xfe35733f51df717f = t487;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t488;
    *(uint8_t*)0xfe35733f51df717f = t488;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t489;
    *(uint8_t*)0xfe35733f51df717f = t489;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t490;
    *(uint8_t*)0xfe35733f51df717f = t490;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t491;
    *(uint8_t*)0xfe35733f51df717f = t491;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t492;
    *(uint8_t*)0xfe35733f51df717f = t492;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t493;
    *(uint8_t*)0xfe35733f51df717f = t493;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t494;
    *(uint8_t*)0xfe35733f51df717f = t494;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t495;
    *(uint8_t*)0xfe35733f51df717f = t495;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t496;
    *(uint8_t*)0xfe35733f51df717f = t496;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t497;
    *(uint8_t*)0xfe35733f51df717f = t497;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t498;
    *(uint8_t*)0xfe35733f51df717f = t498;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t499;
    *(uint8_t*)0xfe35733f51df717f = t499;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t500;
    *(uint8_t*)0xfe35733f51df717f = t500;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t501;
    *(uint8_t*)0xfe35733f51df717f = t501;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t502;
    *(uint8_t*)0xfe35733f51df717f = t502;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t503;
    *(uint8_t*)0xfe35733f51df717f = t503;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t504;
    *(uint8_t*)0xfe35733f51df717f = t504;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t505;
    *(uint8_t*)0xfe35733f51df717f = t505;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t506;
    *(uint8_t*)0xfe35733f51df717f = t506;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t507;
    *(uint8_t*)0xfe35733f51df717f = t507;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t508;
    *(uint8_t*)0xfe35733f51df717f = t508;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t509;
    *(uint8_t*)0xfe35733f51df717f = t509;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t510;
    *(uint8_t*)0xfe35733f51df717f = t510;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t511;
    *(uint8_t*)0xfe35733f51df717f = t511;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t512;
    *(uint8_t*)0xfe35733f51df717f = t512;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t513;
    *(uint8_t*)0xfe35733f51df717f = t513;
```
