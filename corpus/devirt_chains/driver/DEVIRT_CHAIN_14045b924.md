# Devirtualized pseudocode — chain driver_14045b924

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b924` |
| seed | `0xf0cf1c6f2a108fc9` |
| insns_emulated | `3748` |
| expected_insns | `1091` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25690` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6389 |
| stmts after lifting | 2304 |
| constant-only writes before fold | 1346 |
| constant-only writes after fold  | 1346 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 804 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25692
```

## CSE common sub-expressions

```
    t1 = (v3029 ^ v3027)
    t2 = (v3031 * v3027)
    t3 = (v3042 >> 0x3c)
    t4 = (v3051 >> 0x20)
    t5 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
    t6 = (v3060 ^ v3038)
    t7 = (v3088 * v3027)
    t8 = (v3101 ^ v3099)
    t9 = (v3103 * v3099)
   t10 = (v3114 >> 0x3c)
   t11 = (v3123 >> 0x20)
   t12 = (v3125 >> (zext<64>(extract<7:0>(v3116)) & 0x3f))
   t13 = (v3132 ^ v3110)
   t14 = (v3139 * v3099)
   t15 = (v3146 ^ v3095)
   t16 = (v3157 ^ v3150)
   t17 = (v3168 ^ v3166)
   t18 = (v3181 * v3166)
   t19 = (v3192 >> 0x3c)
   t20 = (v3201 >> 0x20)
   t21 = (v3203 >> (zext<64>(extract<7:0>(v3194)) & 0x3f))
   t22 = (v3210 ^ v3188)
   t23 = (v3217 * v3166)
   t24 = (v3224 ^ v3095)
   t25 = (v3246 ^ v3228)
   t26 = (v3248 | v3159)
   t27 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t28 = (v2922 ^ v3361)
   t29 = (v3363 * v3361)
   t30 = (v3374 >> 0x3c)
   t31 = (v3383 >> 0x20)
   t32 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t33 = (v3392 ^ v3370)
   t34 = (v3399 * v3361)
   t35 = (v3406 ^ v3095)
   t36 = concat(0x0, ((v3425 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3431)
   t38 = (v3758 * v3439)
   t39 = (v3760 + v2390)
   t40 = (v5868 ^ v5864)
   t41 = (v5870 * v5864)
   t42 = (v5881 >> 0x3c)
   t43 = (v5890 >> 0x20)
   t44 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
   t45 = (v5899 ^ v5877)
   t46 = (v5929 * v5864)
   t47 = (v5936 ^ v3095)
   t48 = (v5947 + v5940)
   t49 = (v5949 * v3432)
   t50 = (v6170 - v6142)
   t51 = (v6180 + v6142)
   t52 = (v6376 - v6368)
   t53 = (v6386 + v6378)
   t54 = (v6412 ^ v6410)
   t55 = (v6414 * v6410)
   t56 = (v6425 >> 0x3c)
   t57 = (v6434 >> 0x20)
   t58 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
   t59 = (v6443 ^ v6421)
   t60 = (v6459 ^ v6457)
   t61 = (v6461 * v6457)
   t62 = (v6472 >> 0x3c)
   t63 = (v6481 >> 0x20)
   t64 = (v6483 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
   t65 = (v6450 * v6410)
   t66 = (v6490 ^ v6468)
   t67 = (v6501 * v6457)
   t68 = (v6497 ^ v6508)
   t69 = (v6521 ^ v6519)
   t70 = (v6523 * v6519)
   t71 = (v6534 >> 0x3c)
   t72 = (v6543 >> 0x20)
   t73 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
   t74 = (v6559 ^ v6512)
   t75 = (v6552 ^ v6530)
   t76 = (v6568 * v6519)
   t77 = (v6575 ^ v6508)
   t78 = (v6586 ^ v6579)
   t79 = (v6606 - v6408)
   t80 = (v6588 | v6561)
   t81 = concat(extract<63:8>(v6635), ((v6640 == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v6635), (((v6640 == 1) ? 0x1 : 0x0) & 0x1))
   t83 = (v6653 ^ v6651)
   t84 = (v6655 * v6651)
   t85 = (v6666 >> 0x3c)
   t86 = (v6675 >> 0x20)
   t87 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
   t88 = (v6684 ^ v6662)
   t89 = (v6691 * v6651)
   t90 = (v6698 ^ v6508)
   t91 = concat(0x0, ((v6717 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6724)
   t93 = zext<?>(v6727)
   t94 = (v6748 ^ v6746)
   t95 = (v6750 * v6746)
   t96 = (v6761 >> 0x3c)
   t97 = (v6770 >> 0x20)
   t98 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
   t99 = (v6779 ^ v6757)
  t100 = (v6786 * v6746)
  t101 = (v6793 ^ v6508)
  t102 = (v6815 - v6408)
  t103 = (v6817 - v6631)
  t104 = (v6857 + v6836)
  t105 = (v6859 * v6728)
  t106 = (v6844 + v7054)
  t107 = (v7086 + v6616)
  t108 = (v7096 - v7088)
  t109 = concat(extract<63:8>(v6616), 0x0)
  t110 = (v7287 - v6408)
  t111 = (v7289 - v6631)
  t112 = (v7297 - v7054)
  t113 = (v7321 + v7313)
  t114 = (v7088 + v5519)
  t115 = (v7347 + v7339)
  t116 = (v7390 * v7394)
  t117 = (v7400 - v7396)
  t118 = (v7412 + v7396)
  t119 = (v7439 - v7437)
  t120 = (v7449 * v7394)
  t121 = (v7394 * v7441)
  t122 = -(v7437)
  t123 = (v7459 - v7455)
  t124 = (v7481 + v7451)
  t125 = (v7455 + v7477)
  t126 = (v7441 - v7506)
  t127 = (v7392 - v7424)
  t128 = (v7451 - v7491)
  t129 = (v7582 + v7574)
  t130 = (v7467 - v7611)
  t131 = (v7641 + v7506)
  t132 = (v7643 + v7633)
  t133 = (v7659 - v7633)
  t134 = (v7633 + v7506)
  t135 = (v7677 * v7679)
  t136 = (v7651 + v7681)
  t137 = (v7669 + v7681)
  t138 = (v7661 - v7681)
  t139 = -(v7693)
  t140 = (v7777 - v7775)
  t141 = (v7787 + v7779)
  t142 = (v7789 * v7679)
  t143 = (v7814 - v7797)
  t144 = (v7830 + v7822)
  t145 = (v7850 + v7842)
  t146 = (v7842 - v7862)
  t147 = (v7885 + v7877)
  t148 = (v7887 * v7812)
  t149 = (v7877 - v7895)
  t150 = (v7918 + v7910)
  t151 = (v7940 + v7932)
  t152 = (v7989 - v7987)
  t153 = (v7991 + v7999)
  t154 = (v8031 - v8027)
  t155 = (v8065 - v8067)
  t156 = (v8110 - v8102)
  t157 = (v8112 * v8120)
  t158 = (v8039 * v8126)
  t159 = (v8158 - v7987)
  t160 = (v8160 + v8168)
  t161 = (v8200 - v8196)
  t162 = (v8208 * v8126)
  t163 = (v8255 + v8067)
  t164 = (v8257 + v8102)
  t165 = (v8273 - v8067)
  t166 = (v8283 - v8087)
  t167 = (v8265 + v8122)
  t168 = (v8291 - v8122)
  t169 = (v8338 - v2992)
  t170 = (v8340 + v8348)
  t171 = (v8376 - v8372)
  t172 = (v8384 * v8126)
  t173 = (v8433 + v7797)
  t174 = (v8451 + v8449)
  t175 = (v7491 + v3764)
  t176 = (v8488 + v7862)
  t177 = (v8496 + v7895)
  t178 = (v8528 + v8520)
  t179 = (v8530 + v7361)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2922)
  t265 = extract<55:48>(v2922)
  t266 = extract<47:40>(v2922)
  t267 = extract<39:32>(v2922)
  t268 = extract<31:24>(v2922)
  t269 = extract<23:16>(v2922)
  t270 = extract<15:8>(v2922)
  t271 = extract<63:56>(v3095)
  t272 = extract<55:48>(v3095)
  t273 = extract<47:40>(v3095)
  t274 = extract<39:32>(v3095)
  t275 = extract<31:24>(v3095)
  t276 = extract<23:16>(v3095)
  t277 = extract<15:8>(v3095)
  t278 = (v3410 - v3417)
  t279 = (extract<31:0>(v3429) & extract<31:0>(v3359))
  t280 = extract<63:56>(v3432)
  t281 = extract<55:48>(v3432)
  t282 = extract<47:40>(v3432)
  t283 = extract<39:32>(v3432)
  t284 = extract<31:24>(v3431)
  t285 = extract<23:16>(v3431)
  t286 = extract<15:8>(v3431)
  t287 = extract<63:56>(v3764)
  t288 = extract<55:48>(v3764)
  t289 = extract<47:40>(v3764)
  t290 = extract<39:32>(v3764)
  t291 = extract<31:24>(v3764)
  t292 = extract<23:16>(v3764)
  t293 = extract<15:8>(v3764)
  t294 = extract<63:56>(v5532)
  t295 = extract<55:48>(v5532)
  t296 = extract<47:40>(v5532)
  t297 = extract<39:32>(v5532)
  t298 = extract<31:24>(v5532)
  t299 = extract<23:16>(v5532)
  t300 = extract<15:8>(v5532)
  t301 = extract<63:56>(v5545)
  t302 = extract<55:48>(v5545)
  t303 = extract<47:40>(v5545)
  t304 = extract<39:32>(v5545)
  t305 = extract<31:24>(v5545)
  t306 = extract<23:16>(v5545)
  t307 = extract<15:8>(v5545)
  t308 = extract<63:56>(v5558)
  t309 = extract<55:48>(v5558)
  t310 = extract<47:40>(v5558)
  t311 = extract<39:32>(v5558)
  t312 = extract<31:24>(v5558)
  t313 = extract<23:16>(v5558)
  t314 = extract<15:8>(v5558)
  t315 = extract<63:56>(v5571)
  t316 = extract<55:48>(v5571)
  t317 = extract<47:40>(v5571)
  t318 = extract<39:32>(v5571)
  t319 = extract<31:24>(v5571)
  t320 = extract<23:16>(v5571)
  t321 = extract<15:8>(v5571)
  t322 = extract<63:56>(v5584)
  t323 = extract<55:48>(v5584)
  t324 = extract<47:40>(v5584)
  t325 = extract<39:32>(v5584)
  t326 = extract<31:24>(v5584)
  t327 = extract<23:16>(v5584)
  t328 = extract<15:8>(v5584)
  t329 = (v6702 - v6709)
  t330 = (((v6640 == 1) ? 0x1 : 0x0) & 0x1)
  t331 = zext<?>(v6723)
  t332 = (extract<31:0>(v6721) & v6724)
  t333 = extract<63:56>(v6728)
  t334 = extract<55:48>(v6728)
  t335 = extract<47:40>(v6728)
  t336 = extract<39:32>(v6728)
  t337 = extract<31:24>(v6727)
  t338 = extract<23:16>(v6727)
  t339 = extract<15:8>(v6727)
  t340 = extract<63:56>(v6797)
  t341 = extract<55:48>(v6797)
  t342 = extract<47:40>(v6797)
  t343 = extract<39:32>(v6797)
  t344 = extract<31:24>(v6797)
  t345 = extract<23:16>(v6797)
  t346 = extract<15:8>(v6797)
  t347 = extract<63:56>(v6408)
  t348 = extract<55:48>(v6408)
  t349 = extract<47:40>(v6408)
  t350 = extract<39:32>(v6408)
  t351 = extract<31:24>(v6408)
  t352 = extract<23:16>(v6408)
  t353 = extract<15:8>(v6408)
  t354 = extract<63:56>(v6631)
  t355 = extract<55:48>(v6631)
  t356 = extract<47:40>(v6631)
  t357 = extract<39:32>(v6631)
  t358 = extract<31:24>(v6631)
  t359 = extract<23:16>(v6631)
  t360 = extract<15:8>(v6631)
  t361 = extract<63:56>(v7361)
  t362 = extract<55:48>(v7361)
  t363 = extract<47:40>(v7361)
  t364 = extract<39:32>(v7361)
  t365 = extract<31:24>(v7361)
  t366 = extract<23:16>(v7361)
  t367 = extract<15:8>(v7361)
  t368 = extract<63:56>(v7416)
  t369 = extract<55:48>(v7416)
  t370 = extract<47:40>(v7416)
  t371 = extract<39:32>(v7416)
  t372 = extract<31:24>(v7416)
  t373 = extract<23:16>(v7416)
  t374 = extract<15:8>(v7416)
  t375 = extract<63:56>(v7540)
  t376 = extract<55:48>(v7540)
  t377 = extract<47:40>(v7540)
  t378 = extract<39:32>(v7540)
  t379 = extract<31:24>(v7540)
  t380 = extract<23:16>(v7540)
  t381 = extract<15:8>(v7540)
  t382 = extract<63:56>(v7369)
  t383 = extract<55:48>(v7369)
  t384 = extract<47:40>(v7369)
  t385 = extract<39:32>(v7369)
  t386 = extract<31:24>(v7369)
  t387 = extract<23:16>(v7369)
  t388 = extract<15:8>(v7369)
  t389 = extract<63:56>(v7743)
  t390 = extract<55:48>(v7743)
  t391 = extract<47:40>(v7743)
  t392 = extract<39:32>(v7743)
  t393 = extract<31:24>(v7743)
  t394 = extract<23:16>(v7743)
  t395 = extract<15:8>(v7743)
  t396 = extract<63:56>(v7797)
  t397 = extract<55:48>(v7797)
  t398 = extract<47:40>(v7797)
  t399 = extract<39:32>(v7797)
  t400 = extract<31:24>(v7797)
  t401 = extract<23:16>(v7797)
  t402 = extract<15:8>(v7797)
  t403 = extract<63:56>(v7862)
  t404 = extract<55:48>(v7862)
  t405 = extract<47:40>(v7862)
  t406 = extract<39:32>(v7862)
  t407 = extract<31:24>(v7862)
  t408 = extract<23:16>(v7862)
  t409 = extract<15:8>(v7862)
  t410 = extract<63:56>(v7895)
  t411 = extract<55:48>(v7895)
  t412 = extract<47:40>(v7895)
  t413 = extract<39:32>(v7895)
  t414 = extract<31:24>(v7895)
  t415 = extract<23:16>(v7895)
  t416 = extract<15:8>(v7895)
  t417 = extract<63:56>(v8087)
  t418 = extract<55:48>(v8087)
  t419 = extract<47:40>(v8087)
  t420 = extract<39:32>(v8087)
  t421 = extract<31:24>(v8087)
  t422 = extract<23:16>(v8087)
  t423 = extract<15:8>(v8087)
  t424 = extract<63:56>(v8137)
  t425 = extract<55:48>(v8137)
  t426 = extract<47:40>(v8137)
  t427 = extract<39:32>(v8137)
  t428 = extract<31:24>(v8137)
  t429 = extract<23:16>(v8137)
  t430 = extract<15:8>(v8137)
  t431 = extract<63:56>(v8236)
  t432 = extract<55:48>(v8236)
  t433 = extract<47:40>(v8236)
  t434 = extract<39:32>(v8236)
  t435 = extract<31:24>(v8236)
  t436 = extract<23:16>(v8236)
  t437 = extract<15:8>(v8236)
  t438 = extract<63:56>(v8319)
  t439 = extract<55:48>(v8319)
  t440 = extract<47:40>(v8319)
  t441 = extract<39:32>(v8319)
  t442 = extract<31:24>(v8319)
  t443 = extract<23:16>(v8319)
  t444 = extract<15:8>(v8319)
  t445 = extract<63:56>(v8412)
  t446 = extract<55:48>(v8412)
  t447 = extract<47:40>(v8412)
  t448 = extract<39:32>(v8412)
  t449 = extract<31:24>(v8412)
  t450 = extract<23:16>(v8412)
  t451 = extract<15:8>(v8412)
  t452 = extract<63:56>(v8461)
  t453 = extract<55:48>(v8461)
  t454 = extract<47:40>(v8461)
  t455 = extract<39:32>(v8461)
  t456 = extract<31:24>(v8461)
  t457 = extract<23:16>(v8461)
  t458 = extract<15:8>(v8461)
  t459 = extract<7:0>(v8606)
  t460 = (0x2 * extract<7:0>(v8606))
  t461 = (0x3 * extract<7:0>(v8606))
  t462 = (0x4 * extract<7:0>(v8606))
  t463 = (0x5 * extract<7:0>(v8606))
  t464 = (0x6 * extract<7:0>(v8606))
  t465 = (0x7 * extract<7:0>(v8606))
  t466 = (0x8 * extract<7:0>(v8606))
  t467 = (0x9 * extract<7:0>(v8606))
  t468 = (0xa * extract<7:0>(v8606))
  t469 = (0xb * extract<7:0>(v8606))
  t470 = (0xc * extract<7:0>(v8606))
  t471 = (0xd * extract<7:0>(v8606))
  t472 = (0xe * extract<7:0>(v8606))
  t473 = (0xf * extract<7:0>(v8606))
  t474 = (0x10 * extract<7:0>(v8606))
  t475 = (0x11 * extract<7:0>(v8606))
  t476 = (0x12 * extract<7:0>(v8606))
  t477 = (0x13 * extract<7:0>(v8606))
  t478 = (0x14 * extract<7:0>(v8606))
  t479 = (0x15 * extract<7:0>(v8606))
  t480 = (0x16 * extract<7:0>(v8606))
  t481 = (0x17 * extract<7:0>(v8606))
  t482 = (0x18 * extract<7:0>(v8606))
  t483 = (0x19 * extract<7:0>(v8606))
  t484 = (0x1a * extract<7:0>(v8606))
  t485 = (0x1b * extract<7:0>(v8606))
  t486 = (0x1c * extract<7:0>(v8606))
  t487 = (0x1d * extract<7:0>(v8606))
  t488 = (0x1e * extract<7:0>(v8606))
  t489 = (0x1f * extract<7:0>(v8606))
  t490 = (0x20 * extract<7:0>(v8606))
  t491 = (0x21 * extract<7:0>(v8606))
  t492 = (0x22 * extract<7:0>(v8606))
  t493 = (0x23 * extract<7:0>(v8606))
  t494 = (0x24 * extract<7:0>(v8606))
  t495 = (0x25 * extract<7:0>(v8606))
  t496 = (0x26 * extract<7:0>(v8606))
  t497 = (0x27 * extract<7:0>(v8606))
  t498 = (0x28 * extract<7:0>(v8606))
  t499 = (0x29 * extract<7:0>(v8606))
  t500 = (0x2a * extract<7:0>(v8606))
  t501 = (0x2b * extract<7:0>(v8606))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f64d78: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142811864: mov rbp, rsp
    rbp = v2770;

    // 0x14281186e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14281187a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428118d7: imul rsi, rdx
    rsi = v2891;

    // 0x1428118ef: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142811917: imul rdx, r13
    rdx = v2951;

    // 0x142811960: mov r8, r10
    r8 = v2922;

    // 0x142811963: xor r8, rdi
    r8 = t1;

    // 0x142811966: imul r8, rdi
    r8 = t2;

    // 0x14281196a: mov rcx, r8
    rcx = v3038;

    // 0x14281196d: shr rcx, 0x3c
    rcx = t3;

    // 0x142811971: mov rax, r8
    rax = v3038;

    // 0x142811974: shr rax, 0x20
    rax = t4;

    // 0x142811978: shr rax, cl
    rax = t5;

    // 0x14281198f: xor rax, r8
    rax = t6;

    // 0x142811992: imul rax, rdi
    rax = t7;

    // 0x1428119a0: mov rdi, r10
    rdi = v2922;

    // 0x1428119a3: xor rdi, rsi
    rdi = t8;

    // 0x1428119a6: imul rdi, rsi
    rdi = t9;

    // 0x1428119aa: mov rcx, rdi
    rcx = v3110;

    // 0x1428119ad: shr rcx, 0x3c
    rcx = t10;

    // 0x1428119b1: mov r8, rdi
    r8 = v3110;

    // 0x1428119b4: shr r8, 0x20
    r8 = t11;

    // 0x1428119b8: shr r8, cl
    r8 = t12;

    // 0x1428119bb: xor r8, rdi
    r8 = t13;

    // 0x1428119be: imul r8, rsi
    r8 = t14;

    // 0x1428119c2: xor r8, rax
    r8 = t15;

    // 0x1428119cf: xor rsi, r8
    rsi = t16;

    // 0x1428119dc: mov r8, r10
    r8 = v2922;

    // 0x1428119e3: xor r8, rdi
    r8 = t17;

    // 0x1428119e6: imul r8, rdi
    r8 = t18;

    // 0x1428119ea: mov rcx, r8
    rcx = v3188;

    // 0x1428119ed: shr rcx, 0x3c
    rcx = t19;

    // 0x1428119f1: mov r9, r8
    r9 = v3188;

    // 0x1428119f4: shr r9, 0x20
    r9 = t20;

    // 0x1428119f8: shr r9, cl
    r9 = t21;

    // 0x1428119fb: xor r9, r8
    r9 = t22;

    // 0x1428119fe: imul r9, rdi
    r9 = t23;

    // 0x142811a02: xor r9, rax
    r9 = t24;

    // 0x142811a13: xor rcx, r9
    rcx = t25;

    // 0x142811a33: mov rdx, r13
    rdx = v2920;

    // 0x142811a36: imul r11, r13
    r11 = v3069;

    // 0x142811a5a: or rcx, rsi
    rcx = t26;

    // 0x142811a5d: sete dil
    rdi = t27;

    // 0x142811a6b: xor r10, rsi
    r10 = t28;

    // 0x142811a6e: imul r10, rsi
    r10 = t29;

    // 0x142811a72: mov rcx, r10
    rcx = v3370;

    // 0x142811a75: shr rcx, 0x3c
    rcx = t30;

    // 0x142811a79: mov r9, r10
    r9 = v3370;

    // 0x142811a7c: shr r9, 0x20
    r9 = t31;

    // 0x142811a80: shr r9, cl
    r9 = t32;

    // 0x142811a83: xor r9, r10
    r9 = t33;

    // 0x142811a86: imul r9, rsi
    r9 = t34;

    // 0x142811a8a: xor r9, rax
    r9 = t35;

    // 0x142811a9f: sete cl
    rcx = t36;

    // 0x142811aa2: and ecx, edi
    rcx = t37;

    // 0x142811aa4: mov rdi, rcx
    rdi = v3432;

    // 0x142811ad8: mov r13, qword ptr [rbp - 8]
    r13 = v2849;

    // 0x142811adc: imul rsi, r13
    rsi = v3471;

    // 0x142811af0: mov r15, rdx
    r15 = v3299;

    // 0x142811af7: imul rax, rdx
    rax = v3512;

    // 0x142811afe: mov r9, rax
    r9 = v3537;

    // 0x142811b2f: imul r8, r13
    r8 = v3586;

    // 0x142811b53: imul rdx, r15
    rdx = v3625;

    // 0x142811b86: add r8, rsi
    r8 = v3680;

    // 0x142811b90: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x142811b94: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2406;

    // 0x142811b9b: mov rcx, r15
    rcx = v3724;

    // 0x142811bac: mov rax, rcx
    rax = v3728;

    // 0x142811bb2: mov rsi, rax
    rsi = v3739;

    // 0x142811bc7: imul rax, rdi
    rax = t38;

    // 0x142811bcb: add rax, qword ptr [r8 + 0xc0]
    rax = t39;

    // 0x142811bf7: mov rax, r15
    rax = v3724;

    // 0x142811c15: add rax, rsi
    rax = v3744;

    // 0x142811c49: mov rcx, rax
    rcx = v3845;

    // 0x142811c54: mov r9, rax
    r9 = v3845;

    // 0x142811c86: mov r11, rax
    r11 = v3845;

    // 0x142811cec: mov r11, r15
    r11 = v3724;

    // 0x142811cf3: mov rdx, r15
    rdx = v3724;

    // 0x142811d0b: mov r12, rbx
    r12 = v4260;

    // 0x142811d20: add r12, rax
    r12 = v4273;

    // 0x142811d31: mov rcx, r15
    rcx = v4296;

    // 0x142811d38: add rcx, r12
    rcx = v4288;

    // 0x142811d48: mov r8, rcx
    r8 = v4320;

    // 0x142811d78: mov rsi, rcx
    rsi = v4320;

    // 0x142811dbf: mov rax, qword ptr [rbp - 0x68]
    rax = v3724;

    // 0x142811dc3: mov rdi, rax
    rdi = v4549;

    // 0x142811df7: mov rbx, r8
    rbx = v4339;

    // 0x142811e72: mov rdi, rax
    rdi = v4549;

    // 0x142811e75: mov rsi, rax
    rsi = v4549;

    // 0x142811e86: mov rax, rsi
    rax = v4843;

    // 0x142811e8c: mov rcx, rax
    rcx = v4854;

    // 0x142811ea1: mov rdx, rdi
    rdx = v4839;

    // 0x142811ebb: mov r11, qword ptr [rbp - 0x10]
    r11 = v4193;

    // 0x142811ec6: mov rbx, r8
    rbx = v4916;

    // 0x142811ec9: imul rbx, qword ptr [rbp - 8]
    rbx = v4935;

    // 0x142811ece: add rax, rcx
    rax = v4859;

    // 0x142811edd: lea rcx, [rax + rdi]
    rcx = v4957;

    // 0x142811ee4: add rdi, rdi
    rdi = v4961;

    // 0x142811ee7: mov rsi, rcx
    rsi = v4959;

    // 0x142811eea: sub rcx, rdi
    rcx = v4959;

    // 0x142811ef0: mov r15, rax
    r15 = v4941;

    // 0x142811efa: mov rdx, rax
    rdx = v4941;

    // 0x142811f3c: mov rax, qword ptr [rbp - 0x40]
    rax = v4228;

    // 0x142811f4e: mov rax, rsi
    rax = v5124;

    // 0x142811f55: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4253;

    // 0x142811f63: mov rdx, rcx
    rdx = v5139;

    // 0x142811f6a: add rdx, r13
    rdx = v5120;

    // 0x142811f6d: mov r9, rdx
    r9 = v5152;

    // 0x142811f70: add rdx, rax
    rdx = v5130;

    // 0x142811f8a: add rax, r15
    rax = v5212;

    // 0x142811fc3: mov r11, rdx
    r11 = v5162;

    // 0x14281202c: mov rax, r10
    rax = v5240;

    // 0x14281203c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142812040: mov r13, qword ptr [rcx]
    r13 = v2710;

    // 0x142812047: mov r13, qword ptr [rcx + 8]
    r13 = v2048;

    // 0x142812052: mov r13, qword ptr [rcx + 0x30]
    r13 = v2050;

    // 0x14281205d: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x14281206b: mov r13, qword ptr [rcx + 0xe8]
    r13 = v2051;

    // 0x142812079: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x142812087: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3257;

    // 0x14281208e: mov r13, qword ptr [rbp - 0x18]
    r13 = v3284;

    // 0x142812092: mov r14, qword ptr [rbp - 0x98]
    r14 = v3326;

    // 0x1428120b2: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1428120f9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3785;

    // 0x142812100: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3830;

    // 0x142812135: mov rdi, rcx
    rdi = v5827;

    // 0x14281213c: sub rdi, r15
    rdi = v5848;

    // 0x142812149: mov r15, qword ptr [rbp - 0x20]
    r15 = v2922;

    // 0x14281214d: mov rdx, r15
    rdx = v5866;

    // 0x142812150: xor rdx, rax
    rdx = t40;

    // 0x142812153: imul rdx, rax
    rdx = t41;

    // 0x142812157: mov rcx, rdx
    rcx = v5877;

    // 0x14281215a: shr rcx, 0x3c
    rcx = t42;

    // 0x14281215e: mov rsi, rdx
    rsi = v5877;

    // 0x142812161: shr rsi, 0x20
    rsi = t43;

    // 0x142812165: shr rsi, cl
    rsi = t44;

    // 0x14281216d: add rdi, qword ptr [rbp - 0x80]
    rdi = v5214;

    // 0x142812178: xor rsi, rdx
    rsi = t45;

    // 0x14281217b: imul rsi, rax
    rsi = t46;

    // 0x14281217f: xor rsi, qword ptr [rbp - 0x48]
    rsi = t47;

    // 0x14281218d: add rax, rsi
    rax = t48;

    // 0x14281219a: mov rdx, r14
    rdx = v5778;

    // 0x14281219d: xor rdx, r9
    rdx = v5957;

    // 0x1428121a4: mov rcx, rdx
    rcx = v5968;

    // 0x1428121ab: mov r8, rdx
    r8 = v5968;

    // 0x1428121c2: mov r10, r14
    r10 = v5778;

    // 0x1428121c5: xor r10, rdx
    r10 = v6004;

    // 0x1428121cc: mov rcx, r10
    rcx = v6015;

    // 0x1428121d3: mov rsi, r10
    rsi = v6015;

    // 0x1428121f5: mov r9, r14
    r9 = v5778;

    // 0x1428121f8: xor r9, rdx
    r9 = v6066;

    // 0x1428121ff: mov rcx, r9
    rcx = v6077;

    // 0x142812206: mov r10, r9
    r10 = v6077;

    // 0x142812234: imul rax, qword ptr [rbp - 0x30]
    rax = t49;

    // 0x142812239: mov rbx, r13
    rbx = v5660;

    // 0x14281223f: mov rdi, qword ptr [rbp - 8]
    rdi = v2849;

    // 0x142812257: sub r9, rax
    r9 = t50;

    // 0x14281225a: imul r9, r8
    r9 = v6172;

    // 0x14281226e: mov r10, r14
    r10 = v5778;

    // 0x142812271: xor r10, r8
    r10 = v6193;

    // 0x142812278: mov rcx, r10
    rcx = v6204;

    // 0x14281227f: mov r11, r10
    r11 = v6204;

    // 0x1428122a8: mov r11, rdx
    r11 = v6275;

    // 0x1428122b9: mov r10, r14
    r10 = v5778;

    // 0x1428122bc: xor r10, r8
    r10 = v6281;

    // 0x1428122c3: mov rcx, r10
    rcx = v6292;

    // 0x1428122ca: mov rdi, r10
    rdi = v6292;

    // 0x1428122e9: add r9, rax
    r9 = t51;

    // 0x1428122ec: mov rax, rdi
    rax = v6350;

    // 0x1428122ef: sub rax, r9
    rax = t52;

    // 0x1428122fc: add rcx, rax
    rcx = t53;

    // 0x142812303: add rcx, r9
    rcx = v6368;

    // 0x142812306: mov r8, rcx
    r8 = v6400;

    // 0x142812313: mov rax, r15
    rax = v5866;

    // 0x142812316: xor rax, r9
    rax = t54;

    // 0x142812319: imul rax, r9
    rax = t55;

    // 0x14281231d: mov rcx, rax
    rcx = v6421;

    // 0x142812320: shr rcx, 0x3c
    rcx = t56;

    // 0x142812324: mov rsi, rax
    rsi = v6421;

    // 0x142812327: shr rsi, 0x20
    rsi = t57;

    // 0x14281232b: shr rsi, cl
    rsi = t58;

    // 0x14281232e: xor rsi, rax
    rsi = t59;

    // 0x14281233b: mov r10, r15
    r10 = v5866;

    // 0x14281233e: xor r10, rdx
    r10 = t60;

    // 0x142812341: imul r10, rdx
    r10 = t61;

    // 0x142812345: mov rcx, r10
    rcx = v6468;

    // 0x142812348: shr rcx, 0x3c
    rcx = t62;

    // 0x14281234c: mov rax, r10
    rax = v6468;

    // 0x14281234f: shr rax, 0x20
    rax = t63;

    // 0x142812353: shr rax, cl
    rax = t64;

    // 0x142812356: imul rsi, r9
    rsi = t65;

    // 0x14281235a: xor rax, r10
    rax = t66;

    // 0x14281235d: imul rax, rdx
    rax = t67;

    // 0x142812361: xor rsi, rax
    rsi = t68;

    // 0x14281236e: mov r9, r15
    r9 = v5866;

    // 0x142812371: xor r9, rdx
    r9 = t69;

    // 0x142812374: imul r9, rdx
    r9 = t70;

    // 0x142812378: mov rcx, r9
    rcx = v6530;

    // 0x14281237b: shr rcx, 0x3c
    rcx = t71;

    // 0x14281237f: mov r10, r9
    r10 = v6530;

    // 0x142812382: shr r10, 0x20
    r10 = t72;

    // 0x142812386: shr r10, cl
    r10 = t73;

    // 0x142812393: xor rcx, rsi
    rcx = t74;

    // 0x142812396: xor r10, r9
    r10 = t75;

    // 0x142812399: imul r10, rdx
    r10 = t76;

    // 0x14281239d: xor r10, rax
    r10 = t77;

    // 0x1428123aa: xor rdx, r10
    rdx = t78;

    // 0x1428123ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v3299;

    // 0x1428123c1: sub r9, r8
    r9 = t79;

    // 0x1428123c4: mov rbx, r8
    rbx = v6408;

    // 0x1428123cf: imul r9, rsi
    r9 = v6608;

    // 0x1428123d3: or rdx, rcx
    rdx = t80;

    // 0x1428123d6: sete dl
    rdx = t81;

    // 0x1428123d9: and dl, r10b
    rdx = t82;

    // 0x1428123e6: mov r10, r15
    r10 = v5866;

    // 0x1428123e9: xor r10, rsi
    r10 = t83;

    // 0x1428123ec: imul r10, rsi
    r10 = t84;

    // 0x1428123f0: mov rcx, r10
    rcx = v6662;

    // 0x1428123f3: shr rcx, 0x3c
    rcx = t85;

    // 0x1428123f7: mov r11, r10
    r11 = v6662;

    // 0x1428123fa: shr r11, 0x20
    r11 = t86;

    // 0x1428123fe: shr r11, cl
    r11 = t87;

    // 0x142812401: xor r11, r10
    r11 = t88;

    // 0x142812404: imul r11, rsi
    r11 = t89;

    // 0x142812408: xor r11, rax
    r11 = t90;

    // 0x14281241e: sete r12b
    r12 = t91;

    // 0x142812422: movzx ecx, dl
    rcx = t92;

    // 0x142812425: and r12d, ecx
    r12 = t93;

    // 0x142812436: mov rsi, r15
    rsi = v5866;

    // 0x142812439: xor rsi, rdx
    rsi = t94;

    // 0x14281243c: imul rsi, rdx
    rsi = t95;

    // 0x142812440: mov rcx, rsi
    rcx = v6757;

    // 0x142812443: shr rcx, 0x3c
    rcx = t96;

    // 0x142812447: mov rdi, rsi
    rdi = v6757;

    // 0x14281244a: shr rdi, 0x20
    rdi = t97;

    // 0x14281244e: shr rdi, cl
    rdi = t98;

    // 0x142812451: xor rdi, rsi
    rdi = t99;

    // 0x142812454: imul rdi, rdx
    rdi = t100;

    // 0x142812458: xor rdi, rax
    rdi = t101;

    // 0x14281245f: mov rax, rdi
    rax = v6797;

    // 0x142812462: sub rax, r8
    rax = t102;

    // 0x142812469: sub rax, r9
    rax = t103;

    // 0x14281246c: mov r8, r9
    r8 = v6631;

    // 0x14281247d: add r9, rax
    r9 = t104;

    // 0x14281248a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3724;

    // 0x14281248e: mov r15, rdx
    r15 = v6869;

    // 0x142812491: xor r15, r11
    r15 = v6867;

    // 0x142812498: mov rcx, r15
    rcx = v6880;

    // 0x14281249f: mov r10, r15
    r10 = v6880;

    // 0x1428124b3: mov r13, rdx
    r13 = v6869;

    // 0x1428124b6: xor r13, rax
    r13 = v6909;

    // 0x1428124bd: mov rcx, r13
    rcx = v6920;

    // 0x1428124c4: mov rsi, r13
    rsi = v6920;

    // 0x1428124f6: mov r10, rdx
    r10 = v6869;

    // 0x1428124f9: xor r10, rax
    r10 = v6987;

    // 0x142812500: mov rcx, r10
    rcx = v6998;

    // 0x142812507: mov r15, r10
    r15 = v6998;

    // 0x142812528: imul r9, r12
    r9 = t105;

    // 0x14281252c: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x142812536: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2988;

    // 0x142812544: lea r10, [r8 + r9]
    r10 = t106;

    // 0x142812548: add r10, rbx
    r10 = t107;

    // 0x142812555: sub r15, r10
    r15 = t108;

    // 0x14281255f: sete bl
    rbx = t109;

    // 0x14281256c: mov r8, rdx
    r8 = v6869;

    // 0x14281256f: xor rdx, r11
    rdx = v7119;

    // 0x142812576: mov rcx, rdx
    rcx = v7130;

    // 0x14281257d: mov rax, rdx
    rax = v7130;

    // 0x142812591: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3703;

    // 0x142812598: mov r12, qword ptr [rbp - 0x88]
    r12 = v5910;

    // 0x1428125a3: and bl, dil
    rbx = t109;

    // 0x1428125d4: mov rdx, r8
    rdx = v7121;

    // 0x1428125d7: xor rdx, rax
    rdx = v7229;

    // 0x1428125de: mov rcx, rdx
    rcx = v7240;

    // 0x1428125e5: mov r12, rdx
    r12 = v7240;

    // 0x1428125f9: mov rax, r12
    rax = v7280;

    // 0x1428125fc: sub rax, qword ptr [rbp - 0x78]
    rax = t110;

    // 0x142812600: sub rax, qword ptr [rbp - 0x80]
    rax = t111;

    // 0x142812604: sub rax, r9
    rax = t112;

    // 0x142812607: sub rax, r15
    rax = v7305;

    // 0x142812614: add rcx, rax
    rcx = t113;

    // 0x142812617: add r10, qword ptr [rbp - 0x58]
    r10 = t114;

    // 0x14281261b: add r10, r15
    r10 = v7331;

    // 0x142812628: add rax, r10
    rax = t115;

    // 0x14281262f: add rax, rcx
    rax = v7349;

    // 0x142812632: mov r13, rax
    r13 = v7361;

    // 0x14281263d: mov rax, r8
    rax = v7382;

    // 0x142812640: mov r10, r8
    r10 = v7382;

    // 0x142812643: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3432;

    // 0x142812647: imul rax, rcx
    rax = t116;

    // 0x14281264b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4916;

    // 0x14281264f: sub rdx, rax
    rdx = t117;

    // 0x142812652: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6152;

    // 0x142812659: imul rdx, rdi
    rdx = v7402;

    // 0x14281265d: add rdx, rax
    rdx = t118;

    // 0x142812660: mov r15, rdx
    r15 = v7416;

    // 0x142812667: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5558;

    // 0x14281266e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5532;

    // 0x142812675: sub r9, rbx
    r9 = t119;

    // 0x142812682: imul rax, rcx
    rax = t120;

    // 0x142812686: imul rcx, r9
    rcx = t121;

    // 0x14281268a: sub r14, rbx
    r14 = t122;

    // 0x14281268d: sub r14, rcx
    r14 = t123;

    // 0x142812690: mov rdx, r14
    rdx = v7467;

    // 0x142812693: imul rdx, rdi
    rdx = v7475;

    // 0x1428126a1: add rsi, rax
    rsi = t124;

    // 0x1428126a4: imul rsi, rdi
    rsi = v7483;

    // 0x1428126b9: add rcx, rdx
    rcx = t125;

    // 0x1428126bc: sub r9, rcx
    r9 = t126;

    // 0x1428126c7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6321;

    // 0x1428126cb: or r8, rdi
    r8 = v7531;

    // 0x1428126ce: sub r10, r15
    r10 = t127;

    // 0x1428126dd: sub rax, rsi
    rax = t128;

    // 0x1428126ea: add r10, rax
    r10 = t129;

    // 0x1428126fc: add rdx, rdi
    rdx = v7477;

    // 0x1428126ff: sub r14, rdx
    r14 = t130;

    // 0x142812702: mov r15, qword ptr [rbp - 0x48]
    r15 = v6618;

    // 0x142812706: imul r14, r15
    r14 = v7619;

    // 0x14281270a: add r14, rdi
    r14 = v7629;

    // 0x14281270d: mov rdi, rbx
    rdi = v7437;

    // 0x142812710: add rdi, rcx
    rdi = t131;

    // 0x142812713: add rdi, r14
    rdi = t132;

    // 0x142812716: mov rdx, r9
    rdx = v7514;

    // 0x142812719: sub rdx, r14
    rdx = t133;

    // 0x14281271c: add r14, rcx
    r14 = t134;

    // 0x14281271f: mov rcx, rdx
    rcx = v7661;

    // 0x142812722: mov r9, qword ptr [rbp - 0x28]
    r9 = v6728;

    // 0x142812726: imul rcx, r9
    rcx = t135;

    // 0x14281272a: add rdi, rcx
    rdi = t136;

    // 0x14281272d: add r14, rcx
    r14 = t137;

    // 0x142812730: sub rdx, rcx
    rdx = t138;

    // 0x142812733: neg r14
    r14 = t139;

    // 0x142812736: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7073;

    // 0x14281273e: add rdi, r14
    rdi = v7685;

    // 0x142812741: sub rdx, r14
    rdx = v7701;

    // 0x142812748: add rdx, rdi
    rdx = v7723;

    // 0x14281274b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142812756: mov rcx, qword ptr [rbp - 8]
    rcx = v6350;

    // 0x14281275a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6797;

    // 0x14281275e: sub rdx, rcx
    rdx = t140;

    // 0x14281276b: add rdi, rdx
    rdi = t141;

    // 0x14281276e: imul rdi, r9
    rdi = t142;

    // 0x142812779: mov r14, r9
    r14 = v7679;

    // 0x14281277f: sub r12, rdi
    r12 = t143;

    // 0x14281278c: add rcx, r12
    rcx = t144;

    // 0x14281278f: mov rdx, rcx
    rdx = v7832;

    // 0x142812792: sub rax, r10
    rax = v7574;

    // 0x14281279f: add rcx, rax
    rcx = t145;

    // 0x1428127a2: mov r9, r15
    r9 = v7627;

    // 0x1428127a5: imul rcx, r15
    rcx = v7852;

    // 0x1428127ad: sub rax, rcx
    rax = t146;

    // 0x1428127ba: add rcx, rax
    rcx = t147;

    // 0x1428127bd: imul rcx, r14
    rcx = t148;

    // 0x1428127c8: sub rax, rcx
    rax = t149;

    // 0x1428127d5: add r15, rax
    r15 = t150;

    // 0x1428127dc: sub rax, r15
    rax = v7910;

    // 0x1428127e9: add rdi, rax
    rdi = t151;

    // 0x1428127ff: or r11, rbx
    r11 = v7717;

    // 0x142812802: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2992;

    // 0x142812809: mov rax, qword ptr [rbp - 0xb8]
    rax = v5545;

    // 0x142812810: sub rax, rdi
    rax = t152;

    // 0x14281281d: add rax, rcx
    rax = t153;

    // 0x142812820: mov rbx, r8
    rbx = v7533;

    // 0x142812827: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3069;

    // 0x14281282e: mov r12, rdx
    r12 = v8015;

    // 0x142812831: sub r12, rbx
    r12 = v8017;

    // 0x142812834: imul r12, r9
    r12 = v8019;

    // 0x142812838: sub rax, rbx
    rax = v8001;

    // 0x14281283b: sub rax, r12
    rax = t154;

    // 0x14281283e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3307;

    // 0x142812845: add rbx, rcx
    rbx = v8047;

    // 0x14281284b: mov r14, qword ptr [rbp - 0x40]
    r14 = v5170;

    // 0x14281284f: mov r13, qword ptr [rbp - 0x38]
    r13 = v7416;

    // 0x142812853: sub r14, r13
    r14 = t155;

    // 0x142812856: mov r10, qword ptr [rbp - 0x30]
    r10 = v7559;

    // 0x14281285a: sub r14, r10
    r14 = v8069;

    // 0x14281285d: imul r14, r9
    r14 = v8079;

    // 0x142812865: add r14, r10
    r14 = v8087;

    // 0x142812868: mov r10, qword ptr [rbp - 0x68]
    r10 = v7540;

    // 0x14281286c: sub r10, r14
    r10 = t156;

    // 0x14281286f: mov r12, qword ptr [rbp - 0x28]
    r12 = v6728;

    // 0x142812873: imul r10, r12
    r10 = t157;

    // 0x142812877: or r12, r11
    r12 = v8120;

    // 0x14281287a: imul rax, r12
    rax = t158;

    // 0x14281287e: add rbx, rax
    rbx = v8133;

    // 0x142812881: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x142812889: mov rax, qword ptr [rbp - 0xc0]
    rax = v5571;

    // 0x142812890: sub rax, rdi
    rax = t159;

    // 0x14281289d: add rax, rdi
    rax = t160;

    // 0x1428128a0: mov rbx, r8
    rbx = v7533;

    // 0x1428128a7: mov rdi, rdx
    rdi = v8015;

    // 0x1428128aa: sub rdi, rbx
    rdi = v8184;

    // 0x1428128ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6618;

    // 0x1428128b1: imul rdi, rdx
    rdi = v8186;

    // 0x1428128b5: sub rax, rbx
    rax = v8170;

    // 0x1428128b8: sub rax, rdi
    rax = t161;

    // 0x1428128bb: add rbx, rcx
    rbx = v8047;

    // 0x1428128c1: imul rax, r12
    rax = t162;

    // 0x1428128c5: add rbx, rax
    rbx = v8232;

    // 0x1428128cf: mov rax, qword ptr [rbp - 0x10]
    rax = v4193;

    // 0x1428128d3: add rax, r13
    rax = t163;

    // 0x1428128d6: add rax, r14
    rax = t164;

    // 0x1428128d9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5827;

    // 0x1428128e0: sub rdi, r13
    rdi = t165;

    // 0x1428128e3: sub rdi, qword ptr [rbp - 0x30]
    rdi = v8275;

    // 0x1428128e7: sub rdi, qword ptr [rbp - 0x40]
    rdi = t166;

    // 0x1428128eb: add rax, r10
    rax = t167;

    // 0x1428128ee: sub rdi, r10
    rdi = t168;

    // 0x1428128f5: add rdi, rax
    rdi = v8299;

    // 0x1428128ff: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5584;

    // 0x142812906: sub rdi, qword ptr [rbp - 0xe8]
    rdi = t169;

    // 0x142812917: add rdi, rax
    rdi = t170;

    // 0x14281291e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3069;

    // 0x142812925: sub rax, r8
    rax = v8362;

    // 0x142812928: imul rax, rdx
    rax = v8364;

    // 0x14281292c: sub rdi, r8
    rdi = v8350;

    // 0x14281292f: sub rdi, rax
    rdi = t171;

    // 0x142812932: imul rdi, r12
    rdi = t172;

    // 0x142812936: add r8, rcx
    r8 = v8047;

    // 0x14281293c: add r8, rdi
    r8 = v8392;

    // 0x142812946: mov rax, qword ptr [rbp - 8]
    rax = v6350;

    // 0x14281294e: add rax, qword ptr [rbp - 0xd0]
    rax = t173;

    // 0x142812955: mov rcx, rax
    rcx = v8441;

    // 0x142812962: add rax, rcx
    rax = t174;

    // 0x142812965: add rax, qword ptr [rbp - 0x18]
    rax = v8453;

    // 0x142812970: add rsi, qword ptr [rbp - 0x100]
    rsi = t175;

    // 0x142812977: add rsi, qword ptr [rbp - 0xd8]
    rsi = v8480;

    // 0x14281297e: add rsi, qword ptr [rbp - 0x20]
    rsi = t176;

    // 0x142812982: add rsi, qword ptr [rbp - 0xa8]
    rsi = t177;

    // 0x142812989: add rsi, r15
    rsi = v8504;

    // 0x14281298c: add rsi, qword ptr [rbp - 0xa0]
    rsi = v8512;

    // 0x14281299d: add rax, rsi
    rax = t178;

    // 0x1428129a0: add rax, qword ptr [rbp - 0x60]
    rax = t179;

    // 0x1428129a4: mov r12, r9
    r12 = v8145;

    // 0x1428129ae: pop rbp
    rbp = v2057;

    // 0x14046cfa7: mov rsp, r12
    rsp = v8546;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8137;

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
    r9 = v8236;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8319;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8412;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046cfb7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x14045b93b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f64d89: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f64d9a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142811863: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142811876: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142811882: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142811890: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8434f4beb25b7545;

    // 0x1428118a6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8434f4beb25b7546;

    // 0x1428118ac: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2849;

    // 0x1428118e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x16e435c6cf555f72;

    // 0x14281192b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8cdc3f2559267ac;

    // 0x14281194f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x86;
    *(uint8_t*)0x7fff001fed4e = 0x9b;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0x65;
    *(uint8_t*)0x7fff001fed4b = 0xd6;
    *(uint8_t*)0x7fff001fed4a = 0x62;
    *(uint8_t*)0x7fff001fed49 = 0x29;
    *(uint64_t*)0x7fff001fed48 = v2992;

    // 0x142811988: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0xfd;
    *(uint8_t*)0x7fff001fed45 = 0x9f;
    *(uint8_t*)0x7fff001fed44 = 0x76;
    *(uint8_t*)0x7fff001fed43 = 0x12;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0x72;
    *(uint64_t*)0x7fff001fed40 = v3069;

    // 0x1428119df: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t264;
    *(uint8_t*)0x7fff001fee16 = t265;
    *(uint8_t*)0x7fff001fee15 = t266;
    *(uint8_t*)0x7fff001fee14 = t267;
    *(uint8_t*)0x7fff001fee13 = t268;
    *(uint8_t*)0x7fff001fee12 = t269;
    *(uint8_t*)0x7fff001fee11 = t270;
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x142811a05: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v3095;

    // 0x142811a21: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3257;

    // 0x142811a2f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3284;

    // 0x142811a47: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x91;
    *(uint8_t*)0x7fff001fed2e = 0x2;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x89;
    *(uint8_t*)0x7fff001fed2b = 0xed;
    *(uint8_t*)0x7fff001fed2a = 0x94;
    *(uint8_t*)0x7fff001fed29 = 0x8d;
    *(uint64_t*)0x7fff001fed28 = v3307;

    // 0x142811a51: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3326;

    // 0x142811a97: cmp r9, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x142811aa2: and ecx, edi
    *(bytes<0>*)<sym> = t279;

    // 0x142811aa7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t280;
    *(uint8_t*)0x7fff001fee06 = t281;
    *(uint8_t*)0x7fff001fee05 = t282;
    *(uint8_t*)0x7fff001fee04 = t283;
    *(uint8_t*)0x7fff001fee03 = t284;
    *(uint8_t*)0x7fff001fee02 = t285;
    *(uint8_t*)0x7fff001fee01 = t286;
    *(uint64_t*)0x7fff001fee00 = v3432;

    // 0x142811af3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3299;

    // 0x142811b1b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142811b7e: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2988;

    // 0x142811b89: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3703;

    // 0x142811bd2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t287;
    *(uint8_t*)0x7fff001fed36 = t288;
    *(uint8_t*)0x7fff001fed35 = t289;
    *(uint8_t*)0x7fff001fed34 = t290;
    *(uint8_t*)0x7fff001fed33 = t291;
    *(uint8_t*)0x7fff001fed32 = t292;
    *(uint8_t*)0x7fff001fed31 = t293;
    *(uint64_t*)0x7fff001fed30 = v3764;

    // 0x142811be3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3785;

    // 0x142811c0e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3830;

    // 0x142811c64: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811c6a: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x2be578;

    // 0x142811ca9: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811cb8: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811cc2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1b5918;

    // 0x142811ce3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x8c;
    *(uint8_t*)0x7fff001fee26 = 0x6;
    *(uint8_t*)0x7fff001fee25 = 0x26;
    *(uint8_t*)0x7fff001fee24 = 0xd6;
    *(uint8_t*)0x7fff001fee23 = 0x46;
    *(uint8_t*)0x7fff001fee22 = 0x2b;
    *(uint8_t*)0x7fff001fee21 = 0xe5;
    *(uint64_t*)0x7fff001fee20 = v4193;

    // 0x142811cef: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3724;

    // 0x142811cf9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4228;

    // 0x142811d19: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x142811d2a: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4253;

    // 0x142811d83: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142811d93: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811d9a: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x142811dca: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4553;

    // 0x142811ddd: mov dword ptr [rbp - 0xc8], r14d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142811e01: cmp qword ptr [rbp - 0xb8], r12
    *(bytes<0>*)<sym> = v4273;

    // 0x142811e0c: cmp r8, r12
    *(bytes<0>*)<sym> = v4339;

    // 0x142811e2d: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811e3c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811e51: cmp esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x2eaa3c7;

    // 0x142811ec2: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4916;

    // 0x142811f1b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811f24: cmp rsi, rdx
    *(bytes<0>*)<sym> = v5020;

    // 0x142811f76: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5170;

    // 0x142811f7a: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4937;

    // 0x142811f8d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5214;

    // 0x142811fd0: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142811fe4: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811feb: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x54e926;

    // 0x142812035: cmp r13, r9
    *(bytes<0>*)<sym> = v5120;

    // 0x142812043: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xb9;
    *(uint8_t*)0x7fff001fedde = 0x32;
    *(uint8_t*)0x7fff001feddd = 0x9f;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint8_t*)0x7fff001feddb = 0x72;
    *(uint8_t*)0x7fff001fedda = 0x83;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v5519;

    // 0x14281204b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t294;
    *(uint8_t*)0x7fff001fed8e = t295;
    *(uint8_t*)0x7fff001fed8d = t296;
    *(uint8_t*)0x7fff001fed8c = t297;
    *(uint8_t*)0x7fff001fed8b = t298;
    *(uint8_t*)0x7fff001fed8a = t299;
    *(uint8_t*)0x7fff001fed89 = t300;
    *(uint64_t*)0x7fff001fed88 = v5532;

    // 0x142812056: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t301;
    *(uint8_t*)0x7fff001fed7e = t302;
    *(uint8_t*)0x7fff001fed7d = t303;
    *(uint8_t*)0x7fff001fed7c = t304;
    *(uint8_t*)0x7fff001fed7b = t305;
    *(uint8_t*)0x7fff001fed7a = t306;
    *(uint8_t*)0x7fff001fed79 = t307;
    *(uint64_t*)0x7fff001fed78 = v5545;

    // 0x142812064: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t308;
    *(uint8_t*)0x7fff001fed96 = t309;
    *(uint8_t*)0x7fff001fed95 = t310;
    *(uint8_t*)0x7fff001fed94 = t311;
    *(uint8_t*)0x7fff001fed93 = t312;
    *(uint8_t*)0x7fff001fed92 = t313;
    *(uint8_t*)0x7fff001fed91 = t314;
    *(uint64_t*)0x7fff001fed90 = v5558;

    // 0x142812072: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t315;
    *(uint8_t*)0x7fff001fed76 = t316;
    *(uint8_t*)0x7fff001fed75 = t317;
    *(uint8_t*)0x7fff001fed74 = t318;
    *(uint8_t*)0x7fff001fed73 = t319;
    *(uint8_t*)0x7fff001fed72 = t320;
    *(uint8_t*)0x7fff001fed71 = t321;
    *(uint64_t*)0x7fff001fed70 = v5571;

    // 0x142812080: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v5584;

    // 0x142812099: mov qword ptr [r13 + rcx], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5601;

    // 0x14281209e: cmp r10, r9
    *(bytes<0>*)<sym> = v5240;

    // 0x1428120d3: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428120e2: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428120f2: cmp r11d, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = 0x49f7a2;

    // 0x14281212e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa7;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x23;
    *(uint8_t*)0x7fff001fed84 = 0x21;
    *(uint8_t*)0x7fff001fed83 = 0x5c;
    *(uint8_t*)0x7fff001fed82 = 0x29;
    *(uint8_t*)0x7fff001fed81 = 0x3;
    *(uint64_t*)0x7fff001fed80 = v5827;

    // 0x142812171: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v5910;

    // 0x142812246: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6152;

    // 0x1428122a2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d4454c49ec2f4dd;

    // 0x1428122d7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6321;

    // 0x1428122e5: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x4e;
    *(uint8_t*)0x7fff001fee2e = 0x2f;
    *(uint8_t*)0x7fff001fee2d = 0xc6;
    *(uint8_t*)0x7fff001fee2c = 0x68;
    *(uint8_t*)0x7fff001fee2b = 0xb1;
    *(uint8_t*)0x7fff001fee2a = 0x3e;
    *(uint8_t*)0x7fff001fee29 = 0x71;
    *(uint64_t*)0x7fff001fee28 = v6350;

    // 0x1428123cb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6618;

    // 0x142812415: cmp r11, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x142812422: movzx ecx, dl
    *(bytes<0>*)<sym> = t330;
    *(bytes<0>*)<sym> = t331;

    // 0x142812425: and r12d, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x142812428: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t333;
    *(uint8_t*)0x7fff001fee0e = t334;
    *(uint8_t*)0x7fff001fee0d = t335;
    *(uint8_t*)0x7fff001fee0c = t336;
    *(uint8_t*)0x7fff001fee0b = t337;
    *(uint8_t*)0x7fff001fee0a = t338;
    *(uint8_t*)0x7fff001fee09 = t339;
    *(uint64_t*)0x7fff001fee08 = v6728;

    // 0x14281245b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t340;
    *(uint8_t*)0x7fff001fee16 = t341;
    *(uint8_t*)0x7fff001fee15 = t342;
    *(uint8_t*)0x7fff001fee14 = t343;
    *(uint8_t*)0x7fff001fee13 = t344;
    *(uint8_t*)0x7fff001fee12 = t345;
    *(uint8_t*)0x7fff001fee11 = t346;
    *(uint64_t*)0x7fff001fee10 = v6797;

    // 0x142812465: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v6408;

    // 0x14281246f: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t354;
    *(uint8_t*)0x7fff001fedb6 = t355;
    *(uint8_t*)0x7fff001fedb5 = t356;
    *(uint8_t*)0x7fff001fedb4 = t357;
    *(uint8_t*)0x7fff001fedb3 = t358;
    *(uint8_t*)0x7fff001fedb2 = t359;
    *(uint8_t*)0x7fff001fedb1 = t360;
    *(uint64_t*)0x7fff001fedb0 = v6631;

    // 0x142812540: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7073;

    // 0x14281259f: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v7163;

    // 0x1428125bd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x55ea84f73c9f5197;

    // 0x142812635: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v7361;

    // 0x142812663: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t368;
    *(uint8_t*)0x7fff001fedfe = t369;
    *(uint8_t*)0x7fff001fedfd = t370;
    *(uint8_t*)0x7fff001fedfc = t371;
    *(uint8_t*)0x7fff001fedfb = t372;
    *(uint8_t*)0x7fff001fedfa = t373;
    *(uint8_t*)0x7fff001fedf9 = t374;
    *(uint64_t*)0x7fff001fedf8 = v7416;

    // 0x1428126d1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t375;
    *(uint8_t*)0x7fff001fedce = t376;
    *(uint8_t*)0x7fff001fedcd = t377;
    *(uint8_t*)0x7fff001fedcc = t378;
    *(uint8_t*)0x7fff001fedcb = t379;
    *(uint8_t*)0x7fff001fedca = t380;
    *(uint8_t*)0x7fff001fedc9 = t381;
    *(uint64_t*)0x7fff001fedc8 = v7540;

    // 0x1428126d9: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7559;

    // 0x1428126f1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7592;

    // 0x14281274f: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v7369;

    // 0x142812752: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v7743;

    // 0x142812772: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v7797;

    // 0x1428127a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t403;
    *(uint8_t*)0x7fff001fee16 = t404;
    *(uint8_t*)0x7fff001fee15 = t405;
    *(uint8_t*)0x7fff001fee14 = t406;
    *(uint8_t*)0x7fff001fee13 = t407;
    *(uint8_t*)0x7fff001fee12 = t408;
    *(uint8_t*)0x7fff001fee11 = t409;
    *(uint64_t*)0x7fff001fee10 = v7862;

    // 0x1428127c1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t410;
    *(uint8_t*)0x7fff001fed8e = t411;
    *(uint8_t*)0x7fff001fed8d = t412;
    *(uint8_t*)0x7fff001fed8c = t413;
    *(uint8_t*)0x7fff001fed8b = t414;
    *(uint8_t*)0x7fff001fed8a = t415;
    *(uint8_t*)0x7fff001fed89 = t416;
    *(uint64_t*)0x7fff001fed88 = v7895;

    // 0x1428127f0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7950;

    // 0x1428127f8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7965;

    // 0x142812861: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
    *(uint64_t*)0x7fff001fedf0 = v8087;

    // 0x142812885: mov qword ptr [r9 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
    *(uint64_t*)0x7fff001fee70 = v8137;

    // 0x1428128c8: mov qword ptr [r9 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v8236;

    // 0x1428128f8: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t438;
    *(uint8_t*)0x7fff001fef36 = t439;
    *(uint8_t*)0x7fff001fef35 = t440;
    *(uint8_t*)0x7fff001fef34 = t441;
    *(uint8_t*)0x7fff001fef33 = t442;
    *(uint8_t*)0x7fff001fef32 = t443;
    *(uint8_t*)0x7fff001fef31 = t444;
    *(uint64_t*)0x7fff001fef30 = v8319;

    // 0x14281293f: mov qword ptr [r9 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t445;
    *(uint8_t*)0x7fff001fefb6 = t446;
    *(uint8_t*)0x7fff001fefb5 = t447;
    *(uint8_t*)0x7fff001fefb4 = t448;
    *(uint8_t*)0x7fff001fefb3 = t449;
    *(uint8_t*)0x7fff001fefb2 = t450;
    *(uint8_t*)0x7fff001fefb1 = t451;
    *(uint64_t*)0x7fff001fefb0 = v8412;

    // 0x142812969: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t452;
    *(uint8_t*)0x7fff001fefde = t453;
    *(uint8_t*)0x7fff001fefdd = t454;
    *(uint8_t*)0x7fff001fefdc = t455;
    *(uint8_t*)0x7fff001fefdb = t456;
    *(uint8_t*)0x7fff001fefda = t457;
    *(uint8_t*)0x7fff001fefd9 = t458;
    *(uint64_t*)0x7fff001fefd8 = v8461;

    // 0x14046cfaa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14046cfaf;

    // 0x14046cfb7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14046cfbb;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t459;
    *(uint8_t*)0x13d7551e38d2424a = t459;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t460;
    *(uint8_t*)0x13d7551e38d2424a = t460;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t461;
    *(uint8_t*)0x13d7551e38d2424a = t461;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t462;
    *(uint8_t*)0x13d7551e38d2424a = t462;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t463;
    *(uint8_t*)0x13d7551e38d2424a = t463;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t464;
    *(uint8_t*)0x13d7551e38d2424a = t464;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t465;
    *(uint8_t*)0x13d7551e38d2424a = t465;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t466;
    *(uint8_t*)0x13d7551e38d2424a = t466;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t467;
    *(uint8_t*)0x13d7551e38d2424a = t467;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t468;
    *(uint8_t*)0x13d7551e38d2424a = t468;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t469;
    *(uint8_t*)0x13d7551e38d2424a = t469;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t470;
    *(uint8_t*)0x13d7551e38d2424a = t470;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t471;
    *(uint8_t*)0x13d7551e38d2424a = t471;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t472;
    *(uint8_t*)0x13d7551e38d2424a = t472;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t473;
    *(uint8_t*)0x13d7551e38d2424a = t473;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t474;
    *(uint8_t*)0x13d7551e38d2424a = t474;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t475;
    *(uint8_t*)0x13d7551e38d2424a = t475;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t476;
    *(uint8_t*)0x13d7551e38d2424a = t476;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t477;
    *(uint8_t*)0x13d7551e38d2424a = t477;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t478;
    *(uint8_t*)0x13d7551e38d2424a = t478;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t479;
    *(uint8_t*)0x13d7551e38d2424a = t479;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t480;
    *(uint8_t*)0x13d7551e38d2424a = t480;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t481;
    *(uint8_t*)0x13d7551e38d2424a = t481;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t482;
    *(uint8_t*)0x13d7551e38d2424a = t482;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t483;
    *(uint8_t*)0x13d7551e38d2424a = t483;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t484;
    *(uint8_t*)0x13d7551e38d2424a = t484;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t485;
    *(uint8_t*)0x13d7551e38d2424a = t485;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t486;
    *(uint8_t*)0x13d7551e38d2424a = t486;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t487;
    *(uint8_t*)0x13d7551e38d2424a = t487;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t488;
    *(uint8_t*)0x13d7551e38d2424a = t488;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t489;
    *(uint8_t*)0x13d7551e38d2424a = t489;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t490;
    *(uint8_t*)0x13d7551e38d2424a = t490;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t491;
    *(uint8_t*)0x13d7551e38d2424a = t491;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t492;
    *(uint8_t*)0x13d7551e38d2424a = t492;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t493;
    *(uint8_t*)0x13d7551e38d2424a = t493;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t494;
    *(uint8_t*)0x13d7551e38d2424a = t494;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t495;
    *(uint8_t*)0x13d7551e38d2424a = t495;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t496;
    *(uint8_t*)0x13d7551e38d2424a = t496;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t497;
    *(uint8_t*)0x13d7551e38d2424a = t497;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t498;
    *(uint8_t*)0x13d7551e38d2424a = t498;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t499;
    *(uint8_t*)0x13d7551e38d2424a = t499;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t500;
    *(uint8_t*)0x13d7551e38d2424a = t500;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t501;
    *(uint8_t*)0x13d7551e38d2424a = t501;
```
