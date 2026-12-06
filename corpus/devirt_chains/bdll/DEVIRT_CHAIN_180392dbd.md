# Devirtualized pseudocode — chain bdll_180392dbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180392dbd` |
| seed | `0x87b116c313193e7a` |
| insns_emulated | `5248` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcaa365cc9d77d616` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2099 |
| raw mem_writes | 7681 |
| stmts after lifting | 3998 |
| constant-only writes before fold | 2141 |
| constant-only writes after fold  | 2141 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1555 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0x3
   rcx = 0x0
   rdx = 0xa
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcaa365cc9d77d618
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v2792 ^ v2898)
    t3 = (v2902 * v2898)
    t4 = (v2913 >> 0x3c)
    t5 = (v2922 >> 0x20)
    t6 = (v2924 >> (zext<64>(extract<7:0>(v2915)) & 0x3f))
    t7 = (v2931 ^ v2909)
    t8 = (v2947 ^ v2945)
    t9 = (v2949 * v2945)
   t10 = (v2960 >> 0x3c)
   t11 = (v2969 >> 0x20)
   t12 = (v2971 >> (zext<64>(extract<7:0>(v2962)) & 0x3f))
   t13 = (v2938 * v2898)
   t14 = (v2978 ^ v2956)
   t15 = (v2989 * v2945)
   t16 = (v3002 ^ v3000)
   t17 = (v3006 * v3000)
   t18 = (v3017 >> 0x3c)
   t19 = (v3026 >> 0x20)
   t20 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
   t21 = (v3035 ^ v3013)
   t22 = (v2900 ^ v3049)
   t23 = (v3062 * v3049)
   t24 = (v3073 >> 0x3c)
   t25 = (v3082 >> 0x20)
   t26 = (v3084 >> (zext<64>(extract<7:0>(v3075)) & 0x3f))
   t27 = (v3042 * v3000)
   t28 = (v3091 ^ v3069)
   t29 = (v2996 ^ v2985)
   t30 = (v3098 ^ v2985)
   t31 = (v3102 * v3049)
   t32 = (v3134 ^ v2985)
   t33 = concat(0x0, ((v3167 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3167 == 1) ? 0x1 : 0x0))
   t35 = (v3186 ^ v3127)
   t36 = concat(0x0, ((v3200 == 0) ? 0x1 : 0x0))
   t37 = (v3215 ^ v3120)
   t38 = concat(0x0, ((v3229 == 0) ? 0x1 : 0x0))
   t39 = (v3224 | v3195)
   t40 = concat(0x0, ((v3256 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3304)
   t42 = (v3425 * v3305)
   t43 = (v3427 + v2234)
   t44 = (v3543 + v3929)
   t45 = (v5206 ^ v5204)
   t46 = (v5208 * v5204)
   t47 = (v5219 >> 0x3c)
   t48 = (v5228 >> 0x20)
   t49 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
   t50 = (v5237 ^ v5215)
   t51 = (v5252 * v5204)
   t52 = (v5259 ^ v2985)
   t53 = (v5478 + v5270)
   t54 = (v5480 * v3305)
   t55 = (v5516 - v5488)
   t56 = (v5526 + v5488)
   t57 = (v5743 - v5735)
   t58 = (v5793 + v5745)
   t59 = (v5948 + v5735)
   t60 = (v6143 - v6135)
   t61 = (v6153 + v6145)
   t62 = (v6208 - v6180)
   t63 = (v6262 - v6180)
   t64 = (v6264 - v6258)
   t65 = (v6180 + v3450)
   t66 = (v6280 + v6258)
   t67 = (v6296 + v6288)
   t68 = (v6298 + v6319)
   t69 = (v6344 * v6346)
   t70 = (v6352 | v5498)
   t71 = (v6372 | v3231)
   t72 = (v6374 | v6354)
   t73 = (v6381 * v6346)
   t74 = (v6405 * v6403)
   t75 = (v6407 + v6348)
   t76 = (v6399 * v6342)
   t77 = (v6439 * v6346)
   t78 = (v6441 * v6403)
   t79 = (v6443 + v6419)
   t80 = (v6419 - v6467)
   t81 = (v6471 + v6447)
   t82 = (v6411 + v6467)
   t83 = (v6589 - v6467)
   t84 = (v6487 + v6625)
   t85 = (v6718 - v6467)
   t86 = (v6749 - v6621)
   t87 = (v6479 - v6625)
   t88 = (v6627 + v6773)
   t89 = (v6765 - v6773)
   t90 = (v6795 + v6777)
   t91 = (v6818 - v6811)
   t92 = (v6828 + v6820)
   t93 = (v6889 + v6883)
   t94 = (v6907 * v6909)
   t95 = (v6919 | v6926)
   t96 = (v6928 * v6909)
   t97 = (v6952 * v6950)
   t98 = (v6954 + v6911)
   t99 = (v6995 * v6909)
  t100 = (v6946 * v6905)
  t101 = (v6909 * v6950)
  t102 = (v6997 + v7044)
  t103 = (v7057 + v7069)
  t104 = (v7069 + v7026)
  t105 = (v6958 + v7098)
  t106 = (v7077 - v7098)
  t107 = (v7044 - v7098)
  t108 = (v7118 + v7065)
  t109 = (v7102 + v7136)
  t110 = (v7126 - v7136)
  t111 = (v7156 + v7140)
  t112 = (v7168 | v3202)
  t113 = (v7170 | v3231)
  t114 = (v7186 | v6926)
  t115 = (v7193 | v6793)
  t116 = (v7200 | v7209)
  t117 = (v7220 * v7218)
  t118 = (v7226 + v7222)
  t119 = concat(extract<63:8>(v6897), 0x0)
  t120 = (v7364 + v7362)
  t121 = (v7372 + v7364)
  t122 = (v7522 * v7524)
  t123 = (v7530 * v7524)
  t124 = (v7538 * v7536)
  t125 = (v7540 + v7526)
  t126 = (v7532 * v7520)
  t127 = (v7556 * v7524)
  t128 = (v7524 * v7536)
  t129 = (v7558 + v7552)
  t130 = (v7562 + v7552)
  t131 = (v7544 + v7582)
  t132 = (v7574 - v7582)
  t133 = (v7604 + v5263)
  t134 = (v7606 * v7614)
  t135 = (v7620 - v7616)
  t136 = (v7632 + v7616)
  t137 = (v7644 - v7636)
  t138 = (v7654 + v7646)
  t139 = (v7666 + v7636)
  t140 = (v7678 - v7670)
  t141 = (v7688 + v7680)
  t142 = (v7698 * v7614)
  t143 = (v7704 + v7700)
  t144 = (v7700 - v7714)
  t145 = (v7732 + v7724)
  t146 = (v7724 - v7742)
  t147 = (v7765 + v7757)
  t148 = (v7804 + v7586)
  t149 = (v7984 * v7986)
  t150 = (v7839 * v7986)
  t151 = (v7998 * v7992)
  t152 = (v8000 + v7988)
  t153 = (v7986 * v7996)
  t154 = (v7992 * v7982)
  t155 = (v8016 + v8012)
  t156 = (v8004 + v8054)
  t157 = (v8044 - v8054)
  t158 = (v8074 + v8058)
  t159 = (v8214 - v8206)
  t160 = (v8206 + v3450)
  t161 = (v8232 + v8224)
  t162 = (v8234 + v8242)
  t163 = (v8275 + v8267)
  t164 = (v8267 - v8285)
  t165 = (v8297 + v8289)
  t166 = (v7714 + v3431)
  t167 = (v8311 + v7742)
  t168 = (v8327 + v8285)
  t169 = (v8335 + v8307)
  t170 = (v8343 + v6323)
  t171 = (v8359 + v8351)
  t172 = concat(0x0, (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0))
  t173 = (v8453 ^ v8419)
  t174 = (v8477 + v8455)
  t175 = (v8493 + v8485)
  t176 = (v8503 ^ v8419)
  t177 = (v8550 - v8518)
  t178 = (v8560 + v8552)
  t179 = (v8570 ^ v8505)
  t180 = (v8609 - v8572)
  t181 = (v8621 + v8611)
  t182 = (v8495 * v8440)
  t183 = zext<?>(v9050)
  t184 = zext<?>(v9055)
  t185 = (v8562 * v9056)
  t186 = (v9324 + v8572)
  t187 = (v9332 - v8518)
  t188 = (v9340 - v9063)
  t189 = (v9356 + v9348)
  t190 = (v8518 + v9322)
  t191 = (v9421 + v9063)
  t192 = (v9413 * v8438)
  t193 = (v9429 + v9437)
  t194 = (v9453 ^ v8419)
  t195 = (v9462 - v9455)
  t196 = (v9472 + v9464)
  t197 = (v9474 * v9056)
  t198 = (v9464 - v10122)
  t199 = (v10124 - v10132)
  t200 = (v10134 + v9672)
  t201 = (v9455 + v10122)
  t202 = (v10158 + v10132)
  t203 = (v10150 * v10174)
  t204 = (v10166 + v10176)
  t205 = (v10203 ^ v10205)
  t206 = (v10214 - v10207)
  t207 = (v10216 + v10224)
  t208 = (v10226 * v10228)
  t209 = (v10216 + v10238)
  t210 = (v10246 - v10230)
  t211 = (v10207 + v10234)
  t212 = (v10262 + v10230)
  t213 = (v10254 * v10174)
  t214 = (v10270 + v10278)
  t215 = zext<?>(v10290)
  t216 = zext<?>(v10293)
  t217 = zext<?>(v10301)
  t218 = (v10319 ^ v10205)
  t219 = (v10328 - v10321)
  t220 = (v10330 + v10224)
  t221 = (v10338 * v10228)
  t222 = (v10330 + v10238)
  t223 = (v10344 - v10340)
  t224 = (v10321 + v10234)
  t225 = (v10360 + v10340)
  t226 = (v10352 * v10174)
  t227 = (v10368 + v10378)
  t228 = (v10390 ^ v10205)
  t229 = (v10399 - v10392)
  t230 = (v10401 + v10224)
  t231 = (v10409 * v10228)
  t232 = (v10401 + v10238)
  t233 = (v10415 - v10411)
  t234 = (v10392 + v10234)
  t235 = (v10431 + v10411)
  t236 = (v10423 * v10376)
  t237 = (v10439 + v10447)
  t238 = (v10472 ^ v10205)
  t239 = (v10481 - v10474)
  t240 = (v10491 + v10483)
  t241 = (v10483 + v10238)
  t242 = (v10474 + v10234)
  t243 = (v10493 * v10228)
  t244 = (v10501 - v10517)
  t245 = (v10509 + v10517)
  t246 = (v10521 * v10376)
  t247 = (v10529 + v10537)
  t248 = zext<?>(v10717)
  t249 = zext<?>(v10720)
  t250 = zext<?>(v10728)
  t251 = (v10744 ^ v10205)
  t252 = (v10766 + v10746)
  t253 = (v11031 * v10228)
  t254 = (v11053 - v11045)
  t255 = zext<?>(v11063)
  t256 = zext<?>(v11066)
  t257 = (v11055 * v11151)
  t258 = (v11173 - v11045)
  t259 = (v11175 - v11169)
  t260 = (v11528 - v11045)
  t261 = (v11535 - v11169)
  t262 = (v11559 + v11551)
  t263 = (v11045 + v8646)
  t264 = (v11569 + v11169)
  t265 = (v11593 + v11585)
  t266 = -(v11628)
  t267 = (v11651 - v11626)
  t268 = (v11653 + v11679)
  t269 = (v11681 * v11661)
  t270 = (v11638 - v11683)
  t271 = (v11935 + v11679)
  t272 = (v11943 * v11067)
  t273 = (v12160 - v11945)
  t274 = (v12152 + v12162)
  t275 = (v11653 + v12162)
  t276 = (v12162 + v11935)
  t277 = (v12178 - v11683)
  t278 = (v11683 + v10768)
  t279 = (v12202 + v11945)
  t280 = (v12309 * v12299)
  t281 = (v12315 ^ v12317)
  t282 = (v12326 - v12311)
  t283 = (v12342 + v12334)
  t284 = (v12299 - v12311)
  t285 = (v12368 * v12344)
  t286 = (v12360 + v12370)
  t287 = (v12352 - v12370)
  t288 = (v12344 - v12370)
  t289 = (v12443 ^ v12317)
  t290 = (v12452 - v12445)
  t291 = (v12454 + v12464)
  t292 = (v12466 * v12307)
  t293 = (v12764 + v12766)
  t294 = (v12748 - v12768)
  t295 = (v12770 + v12757)
  t296 = (v12778 + v12464)
  t297 = (v12796 * v11067)
  t298 = (v12464 - v12798)
  t299 = (v12898 - v12768)
  t300 = (v12900 + v12882)
  t301 = (v12916 + v12890)
  t302 = (v12918 - v12764)
  t303 = (v12926 - v12766)
  t304 = (v12890 + v12778)
  t305 = (v12798 + v12768)
  t306 = (v13010 + v13002)
  t307 = (v13043 ^ v13045)
  t308 = (v13054 ^ v13045)
  t309 = (v13063 - v13065)
  t310 = concat(extract<63:8>(v13045), (extract<7:0>(v13045) ^ 0xc1))
  t311 = concat(extract<63:8>(v13045), ((extract<7:0>(v13045) ^ 0xc1) + 0x71))
  t312 = (v13067 + v13099)
  t313 = (v13101 * v13103)
  t314 = (v13109 - v13105)
  t315 = (v13119 + v13099)
  t316 = (v13136 * v11067)
  t317 = (v13099 - v13140)
  t318 = (v13152 - v13065)
  t319 = (v13162 - v13105)
  t320 = (v13182 + v13144)
  t321 = (v13144 + v13138)
  t322 = (v13184 - v13105)
  t323 = (v13105 + v10768)
  t324 = (v13208 + v13140)
  t325 = (v13047 - v13282)
  t326 = (v13292 + v13284)
  t327 = (v13294 * v13313)
  t328 = (v13320 + v13282)
  t329 = -(v13056)
  t330 = (v13342 + v13334)
  t331 = (v13352 + v13056)
  t332 = (v13362 | v13302)
  t333 = (v13344 * v13378)
  t334 = (v13354 + v13396)
  t335 = concat(extract<63:8>(v13396), 0x1)
  t336 = concat(extract<63:8>(v13378), 0x1)
  t337 = concat(extract<63:8>(v13378), (0x1 | extract<7:0>(v9055)))
  t338 = concat(extract<63:8>(v13396), (0x1 | (0x1 | extract<7:0>(v9055))))
  t339 = (v13446 * v13448)
  t340 = zext<?>(v13455)
  t341 = (v13456 * v13448)
  t342 = (v13462 * v13458)
  t343 = (v13464 + v13450)
  t344 = (v13476 * v13448)
  t345 = (v13482 * v13458)
  t346 = (v13484 + v13478)
  t347 = (v13488 * v13313)
  t348 = (v13496 + v13468)
  t349 = (v14208 * v13378)
  t350 = (v14216 + v14199)
  t351 = (v14243 * v14251)
  t352 = (v14253 + v14241)
  t353 = (v14265 - v14257)
  t354 = (v14257 + v8646)
  t355 = (v14283 + v14275)
  t356 = (v14334 * v14251)
  t357 = -(v14342)
  t358 = (v14354 + v14346)
  t359 = (v14356 * v11151)
  t360 = (v14346 - v14364)
  t361 = (v14376 + v14368)
  t362 = (v14398 + v14390)
  t363 = (v14412 + v14342)
  t364 = (v14420 + v14364)
  t365 = (v14444 + v14056)
  t366 = (v14460 + v14452)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2247)
  t424 = extract<55:48>(v2247)
  t425 = extract<47:40>(v2247)
  t426 = extract<39:32>(v2247)
  t427 = extract<31:24>(v2247)
  t428 = extract<23:16>(v2247)
  t429 = extract<15:8>(v2247)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2900)
  t452 = extract<55:48>(v2900)
  t453 = extract<47:40>(v2900)
  t454 = extract<39:32>(v2900)
  t455 = extract<31:24>(v2900)
  t456 = extract<23:16>(v2900)
  t457 = extract<15:8>(v2900)
  t458 = extract<63:56>(v2985)
  t459 = extract<55:48>(v2985)
  t460 = extract<47:40>(v2985)
  t461 = extract<39:32>(v2985)
  t462 = extract<31:24>(v2985)
  t463 = extract<23:16>(v2985)
  t464 = extract<15:8>(v2985)
  t465 = (v3138 - v3145)
  t466 = (extract<31:0>(v3184) & extract<31:0>(v3258))
  t467 = extract<63:56>(v3305)
  t468 = extract<55:48>(v3305)
  t469 = extract<47:40>(v3305)
  t470 = extract<39:32>(v3305)
  t471 = extract<31:24>(v3304)
  t472 = extract<23:16>(v3304)
  t473 = extract<15:8>(v3304)
  t474 = extract<63:56>(v3431)
  t475 = extract<55:48>(v3431)
  t476 = extract<47:40>(v3431)
  t477 = extract<39:32>(v3431)
  t478 = extract<31:24>(v3431)
  t479 = extract<23:16>(v3431)
  t480 = extract<15:8>(v3431)
  t481 = extract<63:56>(v3463)
  t482 = extract<55:48>(v3463)
  t483 = extract<47:40>(v3463)
  t484 = extract<39:32>(v3463)
  t485 = extract<31:24>(v3463)
  t486 = extract<23:16>(v3463)
  t487 = extract<15:8>(v3463)
  t488 = extract<63:56>(v3476)
  t489 = extract<55:48>(v3476)
  t490 = extract<47:40>(v3476)
  t491 = extract<39:32>(v3476)
  t492 = extract<31:24>(v3476)
  t493 = extract<23:16>(v3476)
  t494 = extract<15:8>(v3476)
  t495 = extract<63:56>(v3489)
  t496 = extract<55:48>(v3489)
  t497 = extract<47:40>(v3489)
  t498 = extract<39:32>(v3489)
  t499 = extract<31:24>(v3489)
  t500 = extract<23:16>(v3489)
  t501 = extract<15:8>(v3489)
  t502 = extract<63:56>(v3517)
  t503 = extract<55:48>(v3517)
  t504 = extract<47:40>(v3517)
  t505 = extract<39:32>(v3517)
  t506 = extract<31:24>(v3517)
  t507 = extract<23:16>(v3517)
  t508 = extract<15:8>(v3517)
  t509 = extract<63:56>(v3944)
  t510 = extract<55:48>(v3944)
  t511 = extract<47:40>(v3944)
  t512 = extract<39:32>(v3944)
  t513 = extract<31:24>(v3944)
  t514 = extract<23:16>(v3944)
  t515 = extract<15:8>(v3944)
  t516 = extract<63:56>(v5263)
  t517 = extract<55:48>(v5263)
  t518 = extract<47:40>(v5263)
  t519 = extract<39:32>(v5263)
  t520 = extract<31:24>(v5263)
  t521 = extract<23:16>(v5263)
  t522 = extract<15:8>(v5263)
  t523 = extract<63:56>(v6323)
  t524 = extract<55:48>(v6323)
  t525 = extract<47:40>(v6323)
  t526 = extract<39:32>(v6323)
  t527 = extract<31:24>(v6323)
  t528 = extract<23:16>(v6323)
  t529 = extract<15:8>(v6323)
  t530 = extract<63:56>(v6354)
  t531 = extract<55:48>(v6354)
  t532 = extract<47:40>(v6354)
  t533 = extract<39:32>(v6354)
  t534 = extract<31:24>(v6354)
  t535 = extract<23:16>(v6354)
  t536 = extract<15:8>(v6354)
  t537 = extract<63:56>(v6381)
  t538 = extract<55:48>(v6381)
  t539 = extract<47:40>(v6381)
  t540 = extract<39:32>(v6381)
  t541 = extract<31:24>(v6381)
  t542 = extract<23:16>(v6381)
  t543 = extract<15:8>(v6381)
  t544 = extract<63:56>(v6928)
  t545 = extract<55:48>(v6928)
  t546 = extract<47:40>(v6928)
  t547 = extract<39:32>(v6928)
  t548 = extract<31:24>(v6928)
  t549 = extract<23:16>(v6928)
  t550 = extract<15:8>(v6928)
  t551 = extract<63:56>(v7257)
  t552 = extract<55:48>(v7257)
  t553 = extract<47:40>(v7257)
  t554 = extract<39:32>(v7257)
  t555 = extract<31:24>(v7257)
  t556 = extract<23:16>(v7257)
  t557 = extract<15:8>(v7257)
  t558 = extract<63:56>(v6799)
  t559 = extract<55:48>(v6799)
  t560 = extract<47:40>(v6799)
  t561 = extract<39:32>(v6799)
  t562 = extract<31:24>(v6799)
  t563 = extract<23:16>(v6799)
  t564 = extract<15:8>(v6799)
  t565 = extract<63:56>(v6897)
  t566 = extract<55:48>(v6897)
  t567 = extract<47:40>(v6897)
  t568 = extract<39:32>(v6897)
  t569 = extract<31:24>(v6897)
  t570 = extract<23:16>(v6897)
  t571 = extract<15:8>(v6897)
  t572 = extract<63:56>(v7160)
  t573 = extract<55:48>(v7160)
  t574 = extract<47:40>(v7160)
  t575 = extract<39:32>(v7160)
  t576 = extract<31:24>(v7160)
  t577 = extract<23:16>(v7160)
  t578 = extract<15:8>(v7160)
  t579 = extract<63:56>(v7501)
  t580 = extract<55:48>(v7501)
  t581 = extract<47:40>(v7501)
  t582 = extract<39:32>(v7501)
  t583 = extract<31:24>(v7501)
  t584 = extract<23:16>(v7501)
  t585 = extract<15:8>(v7501)
  t586 = extract<63:56>(v7742)
  t587 = extract<55:48>(v7742)
  t588 = extract<47:40>(v7742)
  t589 = extract<39:32>(v7742)
  t590 = extract<31:24>(v7742)
  t591 = extract<23:16>(v7742)
  t592 = extract<15:8>(v7742)
  t593 = extract<63:56>(v7808)
  t594 = extract<55:48>(v7808)
  t595 = extract<47:40>(v7808)
  t596 = extract<39:32>(v7808)
  t597 = extract<31:24>(v7808)
  t598 = extract<23:16>(v7808)
  t599 = extract<15:8>(v7808)
  t600 = extract<63:56>(v8078)
  t601 = extract<55:48>(v8078)
  t602 = extract<47:40>(v8078)
  t603 = extract<39:32>(v8078)
  t604 = extract<31:24>(v8078)
  t605 = extract<23:16>(v8078)
  t606 = extract<15:8>(v8078)
  t607 = extract<63:56>(v8246)
  t608 = extract<55:48>(v8246)
  t609 = extract<47:40>(v8246)
  t610 = extract<39:32>(v8246)
  t611 = extract<31:24>(v8246)
  t612 = extract<23:16>(v8246)
  t613 = extract<15:8>(v8246)
  t614 = extract<63:56>(v8377)
  t615 = extract<55:48>(v8377)
  t616 = extract<47:40>(v8377)
  t617 = extract<39:32>(v8377)
  t618 = extract<31:24>(v8377)
  t619 = extract<23:16>(v8377)
  t620 = extract<15:8>(v8377)
  t621 = (v8419 - v8421)
  t622 = extract<63:56>(v8419)
  t623 = extract<55:48>(v8419)
  t624 = extract<47:40>(v8419)
  t625 = extract<39:32>(v8419)
  t626 = extract<31:24>(v8419)
  t627 = extract<23:16>(v8419)
  t628 = extract<15:8>(v8419)
  t629 = extract<63:56>(v8572)
  t630 = extract<55:48>(v8572)
  t631 = extract<47:40>(v8572)
  t632 = extract<39:32>(v8572)
  t633 = extract<31:24>(v8572)
  t634 = extract<23:16>(v8572)
  t635 = extract<15:8>(v8572)
  t636 = extract<63:56>(v8646)
  t637 = extract<55:48>(v8646)
  t638 = extract<47:40>(v8646)
  t639 = extract<39:32>(v8646)
  t640 = extract<31:24>(v8646)
  t641 = extract<23:16>(v8646)
  t642 = extract<15:8>(v8646)
  t643 = extract<63:56>(v8659)
  t644 = extract<55:48>(v8659)
  t645 = extract<47:40>(v8659)
  t646 = extract<39:32>(v8659)
  t647 = extract<31:24>(v8659)
  t648 = extract<23:16>(v8659)
  t649 = extract<15:8>(v8659)
  t650 = extract<63:56>(v8672)
  t651 = extract<55:48>(v8672)
  t652 = extract<47:40>(v8672)
  t653 = extract<39:32>(v8672)
  t654 = extract<31:24>(v8672)
  t655 = extract<23:16>(v8672)
  t656 = extract<15:8>(v8672)
  t657 = extract<63:56>(v8685)
  t658 = extract<55:48>(v8685)
  t659 = extract<47:40>(v8685)
  t660 = extract<39:32>(v8685)
  t661 = extract<31:24>(v8685)
  t662 = extract<23:16>(v8685)
  t663 = extract<15:8>(v8685)
  t664 = extract<63:56>(v8698)
  t665 = extract<55:48>(v8698)
  t666 = extract<47:40>(v8698)
  t667 = extract<39:32>(v8698)
  t668 = extract<31:24>(v8698)
  t669 = extract<23:16>(v8698)
  t670 = extract<15:8>(v8698)
  t671 = extract<63:56>(v8711)
  t672 = extract<55:48>(v8711)
  t673 = extract<47:40>(v8711)
  t674 = extract<39:32>(v8711)
  t675 = extract<31:24>(v8711)
  t676 = extract<23:16>(v8711)
  t677 = extract<15:8>(v8711)
  t678 = extract<63:56>(v8737)
  t679 = extract<55:48>(v8737)
  t680 = extract<47:40>(v8737)
  t681 = extract<39:32>(v8737)
  t682 = extract<31:24>(v8737)
  t683 = extract<23:16>(v8737)
  t684 = extract<15:8>(v8737)
  t685 = (extract<31:0>(v8737) * 0xf373121d)
  t686 = (v9050 >> 0x1f)
  t687 = extract<63:56>(v9056)
  t688 = extract<55:48>(v9056)
  t689 = extract<47:40>(v9056)
  t690 = extract<39:32>(v9056)
  t691 = extract<31:24>(v9055)
  t692 = extract<23:16>(v9055)
  t693 = extract<15:8>(v9055)
  t694 = extract<63:56>(v9482)
  t695 = extract<55:48>(v9482)
  t696 = extract<47:40>(v9482)
  t697 = extract<39:32>(v9482)
  t698 = extract<31:24>(v9482)
  t699 = extract<23:16>(v9482)
  t700 = extract<15:8>(v9482)
  t701 = extract<31:0>(v10205)
  t702 = (v10290 ^ 0x620f4af7)
  t703 = (v10293 + 0xbd3a60d3)
  t704 = extract<31:24>(v10301)
  t705 = extract<23:16>(v10301)
  t706 = extract<15:8>(v10301)
  t707 = extract<7:0>(v10301)
  t708 = extract<63:56>(v10453)
  t709 = extract<55:48>(v10453)
  t710 = extract<47:40>(v10453)
  t711 = extract<39:32>(v10453)
  t712 = extract<31:24>(v10453)
  t713 = extract<23:16>(v10453)
  t714 = extract<15:8>(v10453)
  t715 = extract<63:56>(v10541)
  t716 = extract<55:48>(v10541)
  t717 = extract<47:40>(v10541)
  t718 = extract<39:32>(v10541)
  t719 = extract<31:24>(v10541)
  t720 = extract<23:16>(v10541)
  t721 = extract<15:8>(v10541)
  t722 = (v10717 ^ 0x4bc332cb)
  t723 = (v10720 + 0x94f618f4)
  t724 = extract<31:24>(v10728)
  t725 = extract<23:16>(v10728)
  t726 = extract<15:8>(v10728)
  t727 = extract<7:0>(v10728)
  t728 = extract<63:56>(v10746)
  t729 = extract<55:48>(v10746)
  t730 = extract<47:40>(v10746)
  t731 = extract<39:32>(v10746)
  t732 = extract<31:24>(v10746)
  t733 = extract<23:16>(v10746)
  t734 = extract<15:8>(v10746)
  t735 = extract<63:56>(v10768)
  t736 = extract<55:48>(v10768)
  t737 = extract<47:40>(v10768)
  t738 = extract<39:32>(v10768)
  t739 = extract<31:24>(v10768)
  t740 = extract<23:16>(v10768)
  t741 = extract<15:8>(v10768)
  t742 = extract<31:0>(v10764)
  t743 = (v11063 & extract<31:0>(v10451))
  t744 = extract<63:56>(v11067)
  t745 = extract<55:48>(v11067)
  t746 = extract<47:40>(v11067)
  t747 = extract<39:32>(v11067)
  t748 = extract<31:24>(v11066)
  t749 = extract<23:16>(v11066)
  t750 = extract<15:8>(v11066)
  t751 = extract<63:56>(v11151)
  t752 = extract<55:48>(v11151)
  t753 = extract<47:40>(v11151)
  t754 = extract<39:32>(v11151)
  t755 = extract<63:56>(v11607)
  t756 = extract<55:48>(v11607)
  t757 = extract<47:40>(v11607)
  t758 = extract<39:32>(v11607)
  t759 = extract<31:24>(v11607)
  t760 = extract<23:16>(v11607)
  t761 = extract<15:8>(v11607)
  t762 = extract<63:56>(v11630)
  t763 = extract<55:48>(v11630)
  t764 = extract<47:40>(v11630)
  t765 = extract<39:32>(v11630)
  t766 = extract<31:24>(v11630)
  t767 = extract<23:16>(v11630)
  t768 = extract<15:8>(v11630)
  t769 = extract<63:56>(v11661)
  t770 = extract<55:48>(v11661)
  t771 = extract<47:40>(v11661)
  t772 = extract<39:32>(v11661)
  t773 = extract<63:56>(v12276)
  t774 = extract<55:48>(v12276)
  t775 = extract<47:40>(v12276)
  t776 = extract<39:32>(v12276)
  t777 = extract<31:24>(v12276)
  t778 = extract<23:16>(v12276)
  t779 = extract<15:8>(v12276)
  t780 = extract<63:56>(v12424)
  t781 = extract<55:48>(v12424)
  t782 = extract<47:40>(v12424)
  t783 = extract<39:32>(v12424)
  t784 = extract<31:24>(v12424)
  t785 = extract<23:16>(v12424)
  t786 = extract<15:8>(v12424)
  t787 = extract<63:56>(v12474)
  t788 = extract<55:48>(v12474)
  t789 = extract<47:40>(v12474)
  t790 = extract<39:32>(v12474)
  t791 = extract<31:24>(v12474)
  t792 = extract<23:16>(v12474)
  t793 = extract<15:8>(v12474)
  t794 = extract<63:56>(v13024)
  t795 = extract<55:48>(v13024)
  t796 = extract<47:40>(v13024)
  t797 = extract<39:32>(v13024)
  t798 = extract<31:24>(v13024)
  t799 = extract<23:16>(v13024)
  t800 = extract<15:8>(v13024)
  t801 = extract<63:56>(v13378)
  t802 = extract<55:48>(v13378)
  t803 = extract<47:40>(v13378)
  t804 = extract<39:32>(v13378)
  t805 = extract<31:24>(v13378)
  t806 = extract<23:16>(v13378)
  t807 = extract<15:8>(v13378)
  t808 = extract<63:56>(v13400)
  t809 = extract<55:48>(v13400)
  t810 = extract<47:40>(v13400)
  t811 = extract<39:32>(v13400)
  t812 = extract<31:24>(v13400)
  t813 = extract<23:16>(v13400)
  t814 = extract<15:8>(v13400)
  t815 = (0x1 | (0x1 | extract<7:0>(v9055)))
  t816 = zext<?>(v13454)
  t817 = extract<63:56>(v13795)
  t818 = extract<55:48>(v13795)
  t819 = extract<47:40>(v13795)
  t820 = extract<39:32>(v13795)
  t821 = extract<31:24>(v13795)
  t822 = extract<23:16>(v13795)
  t823 = extract<15:8>(v13795)
  t824 = extract<63:56>(v14056)
  t825 = extract<55:48>(v14056)
  t826 = extract<47:40>(v14056)
  t827 = extract<39:32>(v14056)
  t828 = extract<31:24>(v14056)
  t829 = extract<23:16>(v14056)
  t830 = extract<15:8>(v14056)
  t831 = extract<63:56>(v14069)
  t832 = extract<55:48>(v14069)
  t833 = extract<47:40>(v14069)
  t834 = extract<39:32>(v14069)
  t835 = extract<31:24>(v14069)
  t836 = extract<23:16>(v14069)
  t837 = extract<15:8>(v14069)
  t838 = extract<63:56>(v14082)
  t839 = extract<55:48>(v14082)
  t840 = extract<47:40>(v14082)
  t841 = extract<39:32>(v14082)
  t842 = extract<31:24>(v14082)
  t843 = extract<23:16>(v14082)
  t844 = extract<15:8>(v14082)
  t845 = extract<63:56>(v14095)
  t846 = extract<55:48>(v14095)
  t847 = extract<47:40>(v14095)
  t848 = extract<39:32>(v14095)
  t849 = extract<31:24>(v14095)
  t850 = extract<23:16>(v14095)
  t851 = extract<15:8>(v14095)
  t852 = extract<63:56>(v13274)
  t853 = extract<55:48>(v13274)
  t854 = extract<47:40>(v13274)
  t855 = extract<39:32>(v13274)
  t856 = extract<31:24>(v13274)
  t857 = extract<23:16>(v13274)
  t858 = extract<15:8>(v13274)
  t859 = extract<63:56>(v13324)
  t860 = extract<55:48>(v13324)
  t861 = extract<47:40>(v13324)
  t862 = extract<39:32>(v13324)
  t863 = extract<31:24>(v13324)
  t864 = extract<23:16>(v13324)
  t865 = extract<15:8>(v13324)
  t866 = extract<63:56>(v14130)
  t867 = extract<55:48>(v14130)
  t868 = extract<47:40>(v14130)
  t869 = extract<39:32>(v14130)
  t870 = extract<31:24>(v14130)
  t871 = extract<23:16>(v14130)
  t872 = extract<15:8>(v14130)
  t873 = extract<63:56>(v13500)
  t874 = extract<55:48>(v13500)
  t875 = extract<47:40>(v13500)
  t876 = extract<39:32>(v13500)
  t877 = extract<31:24>(v13500)
  t878 = extract<23:16>(v13500)
  t879 = extract<15:8>(v13500)
  t880 = extract<63:56>(v14220)
  t881 = extract<55:48>(v14220)
  t882 = extract<47:40>(v14220)
  t883 = extract<39:32>(v14220)
  t884 = extract<31:24>(v14220)
  t885 = extract<23:16>(v14220)
  t886 = extract<15:8>(v14220)
  t887 = extract<63:56>(v14299)
  t888 = extract<55:48>(v14299)
  t889 = extract<47:40>(v14299)
  t890 = extract<39:32>(v14299)
  t891 = extract<31:24>(v14299)
  t892 = extract<23:16>(v14299)
  t893 = extract<15:8>(v14299)
  t894 = extract<7:0>(v14550)
  t895 = (0x2 * extract<7:0>(v14550))
  t896 = (0x3 * extract<7:0>(v14550))
  t897 = (0x4 * extract<7:0>(v14550))
  t898 = (0x5 * extract<7:0>(v14550))
  t899 = (0x6 * extract<7:0>(v14550))
  t900 = (0x7 * extract<7:0>(v14550))
  t901 = (0x8 * extract<7:0>(v14550))
  t902 = (0x9 * extract<7:0>(v14550))
  t903 = (0xa * extract<7:0>(v14550))
  t904 = (0xb * extract<7:0>(v14550))
  t905 = (0xc * extract<7:0>(v14550))
  t906 = (0xd * extract<7:0>(v14550))
  t907 = (0xe * extract<7:0>(v14550))
  t908 = (0xf * extract<7:0>(v14550))
  t909 = (0x10 * extract<7:0>(v14550))
  t910 = (0x11 * extract<7:0>(v14550))
  t911 = (0x12 * extract<7:0>(v14550))
  t912 = (0x13 * extract<7:0>(v14550))
  t913 = (0x14 * extract<7:0>(v14550))
  t914 = (0x15 * extract<7:0>(v14550))
  t915 = (0x16 * extract<7:0>(v14550))
  t916 = (0x17 * extract<7:0>(v14550))
  t917 = (0x18 * extract<7:0>(v14550))
  t918 = (0x19 * extract<7:0>(v14550))
  t919 = (0x1a * extract<7:0>(v14550))
  t920 = (0x1b * extract<7:0>(v14550))
  t921 = (0x1c * extract<7:0>(v14550))
  t922 = (0x1d * extract<7:0>(v14550))
  t923 = (0x1e * extract<7:0>(v14550))
  t924 = (0x1f * extract<7:0>(v14550))
  t925 = (0x20 * extract<7:0>(v14550))
  t926 = (0x21 * extract<7:0>(v14550))
  t927 = (0x22 * extract<7:0>(v14550))
  t928 = (0x23 * extract<7:0>(v14550))
  t929 = (0x24 * extract<7:0>(v14550))
  t930 = (0x25 * extract<7:0>(v14550))
  t931 = (0x26 * extract<7:0>(v14550))
  t932 = (0x27 * extract<7:0>(v14550))
  t933 = (0x28 * extract<7:0>(v14550))
  t934 = (0x29 * extract<7:0>(v14550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018b39b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808887f6: mov rbp, rsp
    rbp = v2770;

    // 0x180888800: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180888808: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180888814: sub rcx, rdx
    rcx = t1;

    // 0x18088885d: mov rbx, rsi
    rbx = v2794;

    // 0x180888869: mov r13, rdi
    r13 = v2837;

    // 0x18088886f: imul rax, rcx
    rax = v2798;

    // 0x18088887d: mov r9, rdx
    r9 = v2792;

    // 0x180888880: xor rdx, rsi
    rdx = t2;

    // 0x180888883: imul rdx, rsi
    rdx = t3;

    // 0x180888887: mov rcx, rdx
    rcx = v2909;

    // 0x18088888a: shr rcx, 0x3c
    rcx = t4;

    // 0x18088888e: mov r14, rdx
    r14 = v2909;

    // 0x180888891: shr r14, 0x20
    r14 = t5;

    // 0x180888895: shr r14, cl
    r14 = t6;

    // 0x180888898: xor r14, rdx
    r14 = t7;

    // 0x1808888a5: mov r8, r9
    r8 = v2900;

    // 0x1808888a8: xor r8, rdi
    r8 = t8;

    // 0x1808888ab: imul r8, rdi
    r8 = t9;

    // 0x1808888af: mov rcx, r8
    rcx = v2956;

    // 0x1808888b2: shr rcx, 0x3c
    rcx = t10;

    // 0x1808888b6: mov rdx, r8
    rdx = v2956;

    // 0x1808888b9: shr rdx, 0x20
    rdx = t11;

    // 0x1808888bd: shr rdx, cl
    rdx = t12;

    // 0x1808888c0: imul r14, rsi
    r14 = t13;

    // 0x1808888c4: xor rdx, r8
    rdx = t14;

    // 0x1808888c7: imul rdx, rdi
    rdx = t15;

    // 0x1808888d5: mov r8, r9
    r8 = v2900;

    // 0x1808888d8: mov r10, r9
    r10 = v2900;

    // 0x1808888db: xor r8, rdi
    r8 = t16;

    // 0x1808888de: imul r8, rdi
    r8 = t17;

    // 0x1808888e2: mov rcx, r8
    rcx = v3013;

    // 0x1808888e5: shr rcx, 0x3c
    rcx = t18;

    // 0x1808888e9: mov rsi, r8
    rsi = v3013;

    // 0x1808888ec: shr rsi, 0x20
    rsi = t19;

    // 0x1808888f0: shr rsi, cl
    rsi = t20;

    // 0x1808888f3: xor rsi, r8
    rsi = t21;

    // 0x180888907: xor r9, r8
    r9 = t22;

    // 0x18088890a: imul r9, r8
    r9 = t23;

    // 0x18088890e: mov rcx, r9
    rcx = v3069;

    // 0x180888911: shr rcx, 0x3c
    rcx = t24;

    // 0x180888915: mov r11, r9
    r11 = v3069;

    // 0x180888918: shr r11, 0x20
    r11 = t25;

    // 0x18088891c: shr r11, cl
    r11 = t26;

    // 0x18088891f: imul rsi, rdi
    rsi = t27;

    // 0x180888923: xor r11, r9
    r11 = t28;

    // 0x18088892a: xor rdx, r14
    rdx = t29;

    // 0x18088892d: xor rsi, r14
    rsi = t30;

    // 0x180888930: imul r11, r8
    r11 = t31;

    // 0x180888934: xor r11, r14
    r11 = t32;

    // 0x180888949: setne r8b
    r8 = t33;

    // 0x180888951: sete dil
    rdi = t34;

    // 0x180888955: mov r9, rdi
    r9 = v3182;

    // 0x180888964: xor rcx, rsi
    rcx = t35;

    // 0x180888967: setne dil
    rdi = t36;

    // 0x18088897e: xor rsi, rdx
    rsi = t37;

    // 0x180888981: setne dil
    rdi = t38;

    // 0x18088898e: or rsi, rcx
    rsi = t39;

    // 0x180888991: sete dil
    rdi = t40;

    // 0x180888995: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1808889a7: mov r8, rcx
    r8 = v3260;

    // 0x1808889aa: mov r11, rcx
    r11 = v3260;

    // 0x1808889ad: xor r8, rsi
    r8 = v3262;

    // 0x1808889b4: mov rcx, r8
    rcx = v3275;

    // 0x1808889bb: mov rdx, r8
    rdx = v3275;

    // 0x1808889c5: and r9d, edi
    r9 = t41;

    // 0x1808889e0: mov rdi, r11
    rdi = v3266;

    // 0x1808889e7: xor rdi, rsi
    rdi = v3334;

    // 0x1808889ee: mov rcx, rdi
    rcx = v3356;

    // 0x1808889f5: mov r8, rdi
    r8 = v3356;

    // 0x180888a16: mov r15, rcx
    r15 = v3405;

    // 0x180888a2a: imul rcx, r9
    rcx = t42;

    // 0x180888a2e: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

    // 0x180888a3a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180888a45: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180888a51: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180888a5d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180888a7b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180888a83: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180888aa1: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x180888aad: mov rsi, rcx
    rsi = v3515;

    // 0x180888ad8: imul rdx, r13
    rdx = v3598;

    // 0x180888b0c: mov r11, r10
    r11 = v3621;

    // 0x180888b0f: xor r11, r8
    r11 = v3658;

    // 0x180888b16: mov rcx, r11
    rcx = v3669;

    // 0x180888b1d: mov rax, r11
    rax = v3669;

    // 0x180888b45: mov r8, r10
    r8 = v3621;

    // 0x180888b48: xor r8, rdx
    r8 = v3719;

    // 0x180888b4f: mov rcx, r8
    rcx = v3730;

    // 0x180888b56: mov r11, r8
    r11 = v3730;

    // 0x180888b74: mov r8, r10
    r8 = v3621;

    // 0x180888b77: xor r8, rdx
    r8 = v3777;

    // 0x180888b7e: mov rcx, r8
    rcx = v3788;

    // 0x180888b85: mov rbx, r8
    rbx = v3788;

    // 0x180888bc0: mov r11, r10
    r11 = v3621;

    // 0x180888bc3: xor r11, r8
    r11 = v3860;

    // 0x180888bca: mov rcx, r11
    rcx = v3871;

    // 0x180888bd1: mov rbx, r11
    rbx = v3871;

    // 0x180888c07: add r14, rcx
    r14 = t44;

    // 0x180888c17: mov rcx, r10
    rcx = v3621;

    // 0x180888c1a: mov rax, r10
    rax = v3621;

    // 0x180888c21: mov r10, rax
    r10 = v3976;

    // 0x180888c32: mov rax, rcx
    rax = v3972;

    // 0x180888c38: mov r14, rax
    r14 = v4000;

    // 0x180888c3f: mov rax, rcx
    rax = v3972;

    // 0x180888c4e: sub r11, rcx
    r11 = v4037;

    // 0x180888c6d: mov r11, rcx
    r11 = v3972;

    // 0x180888c9e: imul r9, rdx
    r9 = v3700;

    // 0x180888ca5: imul rax, r13
    rax = v4198;

    // 0x180888cb8: mov rsi, rdx
    rsi = v4212;

    // 0x180888cc9: add rdx, rax
    rdx = v4234;

    // 0x180888cdc: mov r13, rsi
    r13 = v4274;

    // 0x180888cdf: mov r11, rcx
    r11 = v3972;

    // 0x180888cec: mov rdx, r8
    rdx = v4287;

    // 0x180888cf3: mov r15, rdx
    r15 = v4296;

    // 0x180888cf6: sub r15, r8
    r15 = v4303;

    // 0x180888cf9: sub r15, r8
    r15 = v4305;

    // 0x180888cfc: mov r10, r14
    r10 = v4007;

    // 0x180888d17: mov rax, r9
    rax = v4332;

    // 0x180888d1a: sub rax, r10
    rax = v4350;

    // 0x180888d1d: sub rax, r10
    rax = v4352;

    // 0x180888d20: sub rdx, r8
    rdx = v4296;

    // 0x180888d23: mov rsi, rdx
    rsi = v4368;

    // 0x180888d2a: mov rbx, rax
    rbx = v4360;

    // 0x180888d31: add rbx, r15
    rbx = v4313;

    // 0x180888d34: mov r14, rbx
    r14 = v4394;

    // 0x180888d37: add rbx, rsi
    rbx = v4378;

    // 0x180888d5c: mov r13, rbx
    r13 = v4404;

    // 0x180888d67: add rbx, rcx
    rbx = v4470;

    // 0x180888d6d: sub r9, r10
    r9 = v4332;

    // 0x180888d70: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3976;

    // 0x180888d7e: mov rcx, rdx
    rcx = v4368;

    // 0x180888d85: add rdx, r9
    rdx = v4487;

    // 0x180888da1: add rdx, rdi
    rdx = v4535;

    // 0x180888da4: add rdx, rax
    rdx = v4504;

    // 0x180888da7: add r9, rcx
    r9 = v4513;

    // 0x180888daa: add r9, rdx
    r9 = v4575;

    // 0x180888db8: sub r9, r11
    r9 = v4591;

    // 0x180888dbe: sub r9, rax
    r9 = v4613;

    // 0x180888dc1: mov rdx, r13
    rdx = v4463;

    // 0x180888dd9: mov rax, qword ptr [rbp - 0x40]
    rax = v4000;

    // 0x180888df3: mov rdi, r8
    rdi = v4287;

    // 0x180888e53: or r9, rdx
    r9 = v4631;

    // 0x180888e71: mov r8, r9
    r8 = v4861;

    // 0x180888e74: xor r8, rdx
    r8 = v4893;

    // 0x180888e7b: mov rcx, r8
    rcx = v4904;

    // 0x180888e82: mov rax, r8
    rax = v4904;

    // 0x180888ea0: mov r8, r9
    r8 = v4861;

    // 0x180888ea3: xor r8, rdx
    r8 = v4951;

    // 0x180888eaa: mov rcx, r8
    rcx = v4962;

    // 0x180888eb1: mov r10, r8
    r10 = v4962;

    // 0x180888edc: mov r10, r9
    r10 = v4861;

    // 0x180888edf: xor r10, r8
    r10 = v5018;

    // 0x180888ee6: mov rcx, r10
    rcx = v5029;

    // 0x180888eed: mov r11, r10
    r11 = v5029;

    // 0x180888f18: xor r9, r10
    r9 = v5085;

    // 0x180888f1f: mov rcx, r9
    rcx = v5094;

    // 0x180888f26: mov r11, r9
    r11 = v5094;

    // 0x180888f66: imul r9, qword ptr [rbp - 0x48]
    r9 = v4414;

    // 0x180888f75: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2900;

    // 0x180888f7c: xor rdx, rax
    rdx = t45;

    // 0x180888f7f: imul rdx, rax
    rdx = t46;

    // 0x180888f83: mov rcx, rdx
    rcx = v5215;

    // 0x180888f86: shr rcx, 0x3c
    rcx = t47;

    // 0x180888f8a: mov rsi, rdx
    rsi = v5215;

    // 0x180888f8d: shr rsi, 0x20
    rsi = t48;

    // 0x180888f91: shr rsi, cl
    rsi = t49;

    // 0x180888f98: xor rsi, rdx
    rsi = t50;

    // 0x180888f9b: imul rsi, rax
    rsi = t51;

    // 0x180888f9f: xor rsi, qword ptr [rbp - 0x20]
    rsi = t52;

    // 0x180888fa3: mov r11, rsi
    r11 = v5263;

    // 0x180888fb7: mov r10, qword ptr [rbp - 0x78]
    r10 = v3266;

    // 0x180888fbb: mov rdx, r10
    rdx = v5285;

    // 0x180888fbe: xor rdx, rax
    rdx = v5283;

    // 0x180888fc5: mov rcx, rdx
    rcx = v5296;

    // 0x180888fcc: mov rsi, rdx
    rsi = v5296;

    // 0x180888fd3: shr rsi, cl
    rsi = v5311;

    // 0x180888fe0: mov r8, r10
    r8 = v5285;

    // 0x180888fe3: mov r14, r10
    r14 = v5285;

    // 0x180888fe6: xor r8, rdi
    r8 = v5325;

    // 0x180888fed: mov rcx, r8
    rcx = v5338;

    // 0x180888ff4: mov r10, r8
    r10 = v5338;

    // 0x180889026: mov rdi, r14
    rdi = v5329;

    // 0x180889029: xor rdi, rax
    rdi = v5405;

    // 0x180889030: mov rcx, rdi
    rcx = v5416;

    // 0x180889037: mov r8, rdi
    r8 = v5416;

    // 0x180889058: mov rdi, rax
    rdi = v5465;

    // 0x18088905b: imul r9, qword ptr [rbp - 0x10]
    r9 = v5244;

    // 0x18088906a: add rax, r11
    rax = t53;

    // 0x18088906d: imul rax, qword ptr [rbp - 0xb0]
    rax = t54;

    // 0x180889075: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2875;

    // 0x180889090: sub r11, rax
    r11 = t55;

    // 0x180889093: imul r11, rcx
    r11 = v5518;

    // 0x180889097: or rdi, rdx
    rdi = v5398;

    // 0x1808890ae: mov r8, r14
    r8 = v5329;

    // 0x1808890b1: xor r8, rdi
    r8 = v5550;

    // 0x1808890b8: mov rcx, r8
    rcx = v5561;

    // 0x1808890bf: mov r10, r8
    r10 = v5561;

    // 0x1808890ef: mov r10, rcx
    r10 = v5642;

    // 0x1808890fc: mov r8, r14
    r8 = v5329;

    // 0x1808890ff: xor r8, rdi
    r8 = v5646;

    // 0x180889106: mov rcx, r8
    rcx = v5657;

    // 0x18088910d: mov r13, r8
    r13 = v5657;

    // 0x180889132: add r11, rax
    r11 = t56;

    // 0x180889135: mov rax, r13
    rax = v5717;

    // 0x180889138: sub rax, r11
    rax = t57;

    // 0x180889145: mov rdi, r14
    rdi = v5329;

    // 0x180889148: xor rdi, rdx
    rdi = v5753;

    // 0x18088914f: mov rcx, rdi
    rcx = v5764;

    // 0x180889156: mov r13, rdi
    r13 = v5764;

    // 0x18088916a: add rsi, rax
    rsi = t58;

    // 0x18088917e: mov rdx, r14
    rdx = v5329;

    // 0x180889181: xor rdx, rax
    rdx = v5814;

    // 0x180889188: mov rcx, rdx
    rcx = v5825;

    // 0x18088918f: mov rdi, rdx
    rdi = v5825;

    // 0x1808891ba: mov rdi, r14
    rdi = v5329;

    // 0x1808891bd: xor rdi, rdx
    rdi = v5881;

    // 0x1808891c4: mov rcx, rdi
    rcx = v5892;

    // 0x1808891cb: mov r8, rdi
    r8 = v5892;

    // 0x1808891ec: imul rsi, r10
    rsi = v5795;

    // 0x180889200: mov rdi, r14
    rdi = v5329;

    // 0x180889203: xor rdi, rdx
    rdi = v5961;

    // 0x18088920a: mov rcx, rdi
    rcx = v5972;

    // 0x180889211: mov r8, rdi
    r8 = v5972;

    // 0x180889218: shr r8, cl
    r8 = v5987;

    // 0x180889251: mov r8, rcx
    r8 = v6057;

    // 0x18088925e: mov rdx, r14
    rdx = v5329;

    // 0x180889261: xor rdx, rax
    rdx = v6066;

    // 0x180889268: mov rcx, rdx
    rcx = v6077;

    // 0x18088926f: mov rdi, rdx
    rdi = v6077;

    // 0x18088928a: add rsi, r11
    rsi = t59;

    // 0x18088928d: mov rcx, rdi
    rcx = v6117;

    // 0x180889290: sub rcx, rsi
    rcx = t60;

    // 0x18088929d: add rax, rcx
    rax = t61;

    // 0x1808892a4: mov r14, r8
    r14 = v6064;

    // 0x1808892ab: add rax, rsi
    rax = v6135;

    // 0x1808892b1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2890;

    // 0x1808892b7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4181;

    // 0x1808892c8: sub rsi, rax
    rsi = t62;

    // 0x1808892d8: or rcx, r15
    rcx = v6227;

    // 0x1808892df: imul rsi, rcx
    rsi = v6210;

    // 0x1808892ed: sub rdx, rax
    rdx = t63;

    // 0x1808892f0: sub rdx, rsi
    rdx = t64;

    // 0x1808892f3: add rax, qword ptr [rbp - 0xb8]
    rax = t65;

    // 0x1808892fa: add rax, rsi
    rax = t66;

    // 0x180889307: add rcx, rax
    rcx = t67;

    // 0x180889315: imul rdx, rax
    rdx = v6272;

    // 0x180889319: add rcx, rdx
    rcx = t68;

    // 0x18088932e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3463;

    // 0x180889335: imul rdx, rsi
    rdx = t69;

    // 0x180889339: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3169;

    // 0x18088933d: or rcx, qword ptr [rbp - 0x58]
    rcx = t70;

    // 0x180889345: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3202;

    // 0x18088934c: or r11, qword ptr [rbp - 0x98]
    r11 = t71;

    // 0x180889353: or r11, rcx
    r11 = t72;

    // 0x18088935a: imul r11, rsi
    r11 = t73;

    // 0x180889368: mov r8, r11
    r8 = v6399;

    // 0x18088936b: imul r8, rcx
    r8 = t74;

    // 0x18088936f: add r8, rdx
    r8 = t75;

    // 0x180889372: imul r11, rax
    r11 = t76;

    // 0x180889399: mov rax, rsi
    rax = v6346;

    // 0x18088939c: imul r9, rsi
    r9 = t77;

    // 0x1808893a0: imul rax, rcx
    rax = t78;

    // 0x1808893a4: add r9, r11
    r9 = t79;

    // 0x1808893a7: add r13, r9
    r13 = v6451;

    // 0x1808893aa: imul r13, qword ptr [rbp - 0x20]
    r13 = v6459;

    // 0x1808893af: sub r11, r13
    r11 = t80;

    // 0x1808893b2: add r11, rax
    r11 = t81;

    // 0x1808893b5: add r8, r13
    r8 = t82;

    // 0x1808893b8: mov rbx, r11
    rbx = v6479;

    // 0x1808893c7: mov rcx, rdx
    rcx = v6501;

    // 0x1808893ca: or rcx, rdi
    rcx = v6503;

    // 0x1808893d0: add rcx, rdx
    rcx = v6514;

    // 0x1808893da: lea r10, [rdx + rdi]
    r10 = v6503;

    // 0x1808893fd: add rcx, r9
    rcx = v6451;

    // 0x180889400: sub rcx, r13
    rcx = t83;

    // 0x180889403: sub rcx, rbx
    rcx = v6597;

    // 0x180889406: add rcx, rax
    rcx = v6605;

    // 0x180889409: imul rcx, r15
    rcx = v6613;

    // 0x18088940d: lea r10, [rbx + rcx]
    r10 = v6621;

    // 0x180889411: add r8, r10
    r8 = t84;

    // 0x18088941a: mov rax, rsi
    rax = v6635;

    // 0x18088941d: or rax, rdi
    rax = v6503;

    // 0x180889420: add rdi, rsi
    rdi = v6503;

    // 0x18088942e: add rax, rsi
    rax = v6654;

    // 0x180889440: add rax, r9
    rax = v6451;

    // 0x180889443: sub rax, r13
    rax = t85;

    // 0x18088944a: add rax, rdx
    rax = v6726;

    // 0x18088944d: sub rax, rbx
    rax = v6741;

    // 0x180889450: sub rax, rcx
    rax = t86;

    // 0x180889453: sub r11, r10
    r11 = t87;

    // 0x180889456: imul rax, qword ptr [rbp - 0x10]
    rax = v6757;

    // 0x18088945b: add r8, rax
    r8 = t88;

    // 0x18088945e: sub r11, rax
    r11 = t89;

    // 0x180889461: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6306;

    // 0x180889468: imul r11, r10
    r11 = v6785;

    // 0x18088946c: add r11, r8
    r11 = t90;

    // 0x180889479: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2875;

    // 0x180889480: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3476;

    // 0x180889487: sub rdx, rax
    rdx = t91;

    // 0x180889494: add rcx, rdx
    rcx = t92;

    // 0x1808894b0: or rdx, r10
    rdx = v6793;

    // 0x1808894b3: imul rdx, rcx
    rdx = v6830;

    // 0x1808894c4: add rcx, rdx
    rcx = t93;

    // 0x1808894d5: mov r14, qword ptr [rbp - 0x140]
    r14 = v3489;

    // 0x1808894dc: imul rdi, r14
    rdi = t94;

    // 0x1808894e0: mov rax, qword ptr [rbp - 0x40]
    rax = v6064;

    // 0x1808894e4: mov r13, rax
    r13 = v6915;

    // 0x1808894e7: or r13, qword ptr [rbp - 0x18]
    r13 = v6381;

    // 0x1808894eb: mov r12, qword ptr [rbp - 0x20]
    r12 = v5688;

    // 0x1808894ef: or r13, r12
    r13 = t95;

    // 0x1808894f6: imul r13, r14
    r13 = t96;

    // 0x180889504: mov rdx, r13
    rdx = v6946;

    // 0x180889507: imul rdx, rsi
    rdx = t97;

    // 0x18088950b: add rdx, rdi
    rdx = t98;

    // 0x18088950e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4733;

    // 0x180889515: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4714;

    // 0x18088951c: add rdi, r8
    rdi = v6968;

    // 0x180889534: imul r8, r14
    r8 = t99;

    // 0x18088953f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4680;

    // 0x18088954a: or rbx, rdi
    rbx = v6988;

    // 0x180889551: imul r13, r9
    r13 = t100;

    // 0x180889555: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4835;

    // 0x180889560: add rdi, qword ptr [rbp - 0x118]
    rdi = v4807;

    // 0x180889567: imul r14, rsi
    r14 = t101;

    // 0x18088956b: add r8, r13
    r8 = t102;

    // 0x18088956e: add rdi, r8
    rdi = t103;

    // 0x180889571: lea rsi, [r8 + rbx]
    rsi = t104;

    // 0x18088957c: imul rsi, r15
    rsi = v7085;

    // 0x180889580: add rdx, rsi
    rdx = t105;

    // 0x180889583: sub rdi, rsi
    rdi = t106;

    // 0x180889586: sub r13, rsi
    r13 = t107;

    // 0x180889589: add r13, r14
    r13 = t108;

    // 0x18088958c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6227;

    // 0x180889590: imul rdi, rbx
    rdi = v7110;

    // 0x180889594: add rdx, rdi
    rdx = t109;

    // 0x180889597: sub r13, rdi
    r13 = t110;

    // 0x18088959a: imul r13, r10
    r13 = v7148;

    // 0x18088959e: add r13, rdx
    r13 = t111;

    // 0x1808895a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6354;

    // 0x1808895a5: or rdx, qword ptr [rbp - 0xa0]
    rdx = t112;

    // 0x1808895ac: or rdx, qword ptr [rbp - 0x98]
    rdx = t113;

    // 0x1808895b3: mov r9, rax
    r9 = v6915;

    // 0x1808895b6: or rdx, rax
    rdx = v7177;

    // 0x1808895b9: or rdx, r12
    rdx = t114;

    // 0x1808895bc: or rdx, r10
    rdx = t115;

    // 0x1808895bf: mov rax, r10
    rax = v6793;

    // 0x1808895c2: mov r14, qword ptr [rbp - 0x48]
    r14 = v6240;

    // 0x1808895c6: or rdx, r14
    rdx = t116;

    // 0x1808895c9: mov rsi, rdx
    rsi = v7211;

    // 0x1808895d6: imul rdx, rsi
    rdx = t117;

    // 0x1808895e4: add rsi, rdx
    rsi = t118;

    // 0x180889601: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5624;

    // 0x180889608: or rdi, qword ptr [rbp - 0xe0]
    rdi = v5530;

    // 0x18088960f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2673;

    // 0x180889613: mov r8, qword ptr [rbp - 0x50]
    r8 = v6323;

    // 0x180889630: mov r13, rdi
    r13 = v7255;

    // 0x180889633: setne cl
    rcx = t119;

    // 0x180889636: or cl, byte ptr [rbp - 1]
    rcx = t119;

    // 0x18088963c: or rsi, r9
    rsi = v7184;

    // 0x18088963f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2875;

    // 0x18088964e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6038;

    // 0x180889662: mov r9, qword ptr [rbp - 0x138]
    r9 = v3944;

    // 0x180889669: lea rcx, [r9 + rdi]
    rcx = t120;

    // 0x180889671: sub rdi, rsi
    rdi = v7362;

    // 0x180889674: mov r10, qword ptr [rbp - 0x148]
    r10 = v3929;

    // 0x180889681: mov r8, qword ptr [rbp - 0x88]
    r8 = v4212;

    // 0x18088968b: add r11, r10
    r11 = v7382;

    // 0x18088968e: add r8, r10
    r8 = v7382;

    // 0x180889691: mov rcx, r8
    rcx = v7409;

    // 0x180889694: add rdi, r9
    rdi = t121;

    // 0x180889697: add rsi, rdx
    rsi = v7242;

    // 0x18088969a: mov rdx, r11
    rdx = v7401;

    // 0x1808896a1: sub rcx, rdx
    rcx = v7417;

    // 0x1808896a4: sub rdi, rdx
    rdi = v7419;

    // 0x1808896a7: add rsi, rdx
    rsi = v7427;

    // 0x1808896ae: sub rdi, rcx
    rdi = v7449;

    // 0x1808896b1: add rsi, rcx
    rsi = v7457;

    // 0x1808896c1: imul rdi, rax
    rdi = v7469;

    // 0x1808896c5: mov r10, rax
    r10 = v7207;

    // 0x1808896c8: add rcx, rdi
    rcx = v7495;

    // 0x1808896e0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2900;

    // 0x1808896e7: imul rsi, r9
    rsi = t122;

    // 0x1808896eb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6381;

    // 0x1808896ef: imul rdi, r9
    rdi = t123;

    // 0x1808896fd: mov rcx, rdi
    rcx = v7532;

    // 0x180889700: imul rcx, r8
    rcx = t124;

    // 0x180889704: add rcx, rsi
    rcx = t125;

    // 0x180889707: imul rdi, rdx
    rdi = t126;

    // 0x180889715: imul rdx, r9
    rdx = t127;

    // 0x180889719: imul r9, r8
    r9 = t128;

    // 0x18088971d: add rdx, rdi
    rdx = t129;

    // 0x180889720: add r9, rdi
    r9 = t130;

    // 0x180889723: imul rdx, r12
    rdx = v7566;

    // 0x180889727: add rcx, rdx
    rcx = t131;

    // 0x18088972a: sub r9, rdx
    r9 = t132;

    // 0x18088972d: mov rdi, r9
    rdi = v7594;

    // 0x18088973a: add rdx, qword ptr [rbp - 0x120]
    rdx = t133;

    // 0x180889741: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3305;

    // 0x180889748: imul rdx, r11
    rdx = t134;

    // 0x180889756: sub rsi, rdx
    rsi = t135;

    // 0x180889759: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5498;

    // 0x18088975d: imul rsi, rbx
    rsi = v7622;

    // 0x180889761: add rsi, rdx
    rsi = t136;

    // 0x180889764: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5717;

    // 0x18088976b: sub rdx, rsi
    rdx = t137;

    // 0x180889778: add r15, rdx
    r15 = t138;

    // 0x18088977b: mov rax, r12
    rax = v6926;

    // 0x18088977e: imul r15, r12
    r15 = v7656;

    // 0x180889782: add r15, rsi
    r15 = t139;

    // 0x180889785: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6117;

    // 0x18088978c: sub rdx, r15
    rdx = t140;

    // 0x180889799: add r8, rdx
    r8 = t141;

    // 0x1808897a6: imul r9, r11
    r9 = t142;

    // 0x1808897b4: add rdx, r9
    rdx = t143;

    // 0x1808897b7: imul rdx, rbx
    rdx = v7706;

    // 0x1808897bb: mov r12, qword ptr [rbp - 0x40]
    r12 = v6064;

    // 0x1808897c3: sub r9, rdx
    r9 = t144;

    // 0x1808897d0: add rsi, r9
    rsi = t145;

    // 0x1808897d3: imul rsi, rax
    rsi = v7734;

    // 0x1808897db: sub r9, rsi
    r9 = t146;

    // 0x1808897e8: add rax, r9
    rax = t147;

    // 0x1808897f3: or r12, r10
    r12 = v7499;

    // 0x1808897f9: imul rdi, r12
    rdi = v7602;

    // 0x1808897fd: add rdi, rcx
    rdi = t148;

    // 0x180889800: mov rax, r13
    rax = v7314;

    // 0x180889818: mov r13, qword ptr [rbp - 0x78]
    r13 = v3266;

    // 0x180889820: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6928;

    // 0x180889824: mov rdi, rbx
    rdi = v7839;

    // 0x180889835: mov r14, rdi
    r14 = v7843;

    // 0x18088983c: add r14, rsi
    r14 = v7835;

    // 0x18088984b: add rcx, rdi
    rcx = v7863;

    // 0x18088984e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7026;

    // 0x180889852: add rsi, rcx
    rsi = v7881;

    // 0x180889855: imul rsi, qword ptr [rbp - 0xd0]
    rsi = v7883;

    // 0x18088985d: add rcx, qword ptr [rbp - 0x158]
    rcx = v3972;

    // 0x180889867: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7903;

    // 0x18088986c: add r14, rsi
    r14 = v7891;

    // 0x180889876: add rdi, r11
    rdi = v7923;

    // 0x180889883: add rdi, r14
    rdi = v7943;

    // 0x18088989b: mov r14, qword ptr [rbp - 0x160]
    r14 = v3517;

    // 0x1808898a2: imul rsi, r14
    rsi = t149;

    // 0x1808898a6: imul rbx, r14
    rbx = t150;

    // 0x1808898b8: imul r11, rbx
    r11 = t151;

    // 0x1808898bc: add r11, rsi
    r11 = t152;

    // 0x1808898bf: imul r14, rdi
    r14 = t153;

    // 0x1808898c3: imul rbx, rcx
    rbx = t154;

    // 0x1808898c7: add rbx, r14
    rbx = t155;

    // 0x1808898db: add rcx, rbx
    rcx = v8020;

    // 0x1808898de: add rsi, rbx
    rsi = v8020;

    // 0x1808898e1: mov r14, qword ptr [rbp - 0x48]
    r14 = v6240;

    // 0x1808898e5: imul rcx, r14
    rcx = v8036;

    // 0x1808898e9: add r11, rcx
    r11 = t156;

    // 0x1808898ec: sub rsi, rcx
    rsi = t157;

    // 0x1808898ef: imul rsi, r10
    rsi = v8066;

    // 0x1808898f3: add rsi, r11
    rsi = t158;

    // 0x1808898f6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x18088990f: mov r11, qword ptr [rbp - 0x168]
    r11 = v3530;

    // 0x18088991a: mov r13, qword ptr [rbp - 0x18]
    r13 = v6381;

    // 0x18088992c: mov rdi, r13
    rdi = v8111;

    // 0x180889933: add rdi, rcx
    rdi = v8105;

    // 0x180889948: add rax, r13
    rax = v8131;

    // 0x180889954: add r11, r13
    r11 = v8131;

    // 0x180889957: add rdi, rax
    rdi = v8149;

    // 0x18088995a: sub r11, rax
    r11 = v8157;

    // 0x180889961: add r11, rdi
    r11 = v8165;

    // 0x180889964: mov r12, rbx
    r12 = v8086;

    // 0x18088996e: add r8, r15
    r8 = v7670;

    // 0x18088997b: sub rax, r8
    rax = t159;

    // 0x18088997e: add r8, qword ptr [rbp - 0xb8]
    r8 = t160;

    // 0x18088998f: add rcx, r8
    rcx = t161;

    // 0x180889992: imul rax, r10
    rax = v8216;

    // 0x180889996: add rcx, rax
    rcx = t162;

    // 0x1808899a0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7775;

    // 0x1808899a4: sub r9, rdi
    r9 = v7757;

    // 0x1808899b1: add rax, r9
    rax = t163;

    // 0x1808899b4: imul rax, r14
    rax = v8277;

    // 0x1808899b8: sub r9, rax
    r9 = t164;

    // 0x1808899c5: add rcx, r9
    rcx = t165;

    // 0x1808899c8: imul rcx, r10
    rcx = v8299;

    // 0x1808899cc: add rdx, qword ptr [rbp - 0x170]
    rdx = t166;

    // 0x1808899d3: add rdx, qword ptr [rbp - 0x38]
    rdx = t167;

    // 0x1808899d7: add rdx, rdi
    rdx = v8319;

    // 0x1808899da: add rdx, rax
    rdx = t168;

    // 0x1808899dd: add rdx, rcx
    rdx = t169;

    // 0x1808899e0: add rdx, qword ptr [rbp - 0x50]
    rdx = t170;

    // 0x1808899ee: add rax, rdx
    rax = t171;

    // 0x1808899f8: pop rbp
    rbp = v2057;

    // 0x180ee21bf: mov rbp, rsp
    rbp = v8382;

    // 0x180ee21c9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180ee21d5: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ee21dd: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8246;

    // 0x180ee21f4: seta cl
    rcx = t172;

    // 0x180ee21f7: mov r9, rcx
    r9 = v8438;

    // 0x180ee2208: xor rax, rdi
    rax = t173;

    // 0x180ee2212: mov rdx, rsi
    rdx = v8417;

    // 0x180ee221c: add rdx, rax
    rdx = t174;

    // 0x180ee2229: add rcx, rdx
    rcx = t175;

    // 0x180ee2236: mov rax, rdi
    rax = v8419;

    // 0x180ee223d: xor r14, rdi
    r14 = t176;

    // 0x180ee2247: mov rdi, rdx
    rdi = v8525;

    // 0x180ee224a: mov rbx, rdx
    rbx = v8525;

    // 0x180ee2254: mov rdx, rdi
    rdx = v8531;

    // 0x180ee2257: sub rdx, r14
    rdx = t177;

    // 0x180ee2264: add rdi, rdx
    rdi = t178;

    // 0x180ee2271: xor rdx, rax
    rdx = t179;

    // 0x180ee227f: mov rsi, rbx
    rsi = v8590;

    // 0x180ee2282: sub rsi, rdx
    rsi = t180;

    // 0x180ee2285: mov rax, r12
    rax = v8193;

    // 0x180ee2292: add r12, rsi
    r12 = t181;

    // 0x180ee2295: imul rcx, r9
    rcx = t182;

    // 0x180ee22a0: mov rsi, qword ptr [rax]
    rsi = v7257;

    // 0x180ee22aa: mov rdx, qword ptr [rax + 0x38]
    rdx = v6799;

    // 0x180ee22b2: mov rdx, qword ptr [rax + 0x78]
    rdx = v6897;

    // 0x180ee22ba: mov rdx, qword ptr [rax + 0x80]
    rdx = v7160;

    // 0x180ee22c5: mov rdx, qword ptr [rax + 0xc8]
    rdx = v7501;

    // 0x180ee22d3: mov rdx, qword ptr [rax + 0x138]
    rdx = v2053;

    // 0x180ee22e1: mov rdx, qword ptr [rax + 0x170]
    rdx = v7963;

    // 0x180ee22ef: mov rdx, qword ptr [rax + 0x178]
    rdx = v8078;

    // 0x180ee2319: mov rsi, qword ptr [rax + 0x190]
    rsi = v8185;

    // 0x180ee2327: mov r11, qword ptr [rcx + r8]
    r11 = v3929;

    // 0x180ee2335: mov r15, r11
    r15 = v8789;

    // 0x180ee233f: mov rcx, r15
    rcx = v8802;

    // 0x180ee2346: mov r9, r15
    r9 = v8802;

    // 0x180ee235a: mov rsi, r11
    rsi = v8789;

    // 0x180ee2364: mov rcx, rsi
    rcx = v8842;

    // 0x180ee236b: mov rax, rsi
    rax = v8842;

    // 0x180ee239d: mov r9, r11
    r9 = v8789;

    // 0x180ee23a7: mov rcx, r9
    rcx = v8920;

    // 0x180ee23ae: mov r15, r9
    r15 = v8920;

    // 0x180ee23d9: mov r15, r11
    r15 = v8789;

    // 0x180ee23e3: mov rcx, r15
    rcx = v8987;

    // 0x180ee23ea: mov r13, r15
    r13 = v8987;

    // 0x180ee240e: imul ecx, edx, 0xf373121d
    rcx = t183;

    // 0x180ee2414: shr ecx, 0x1f
    rcx = t184;

    // 0x180ee2417: imul rdi, rcx
    rdi = t185;

    // 0x180ee2426: mov rax, r11
    rax = v8789;

    // 0x180ee242d: mov r13, rax
    r13 = v9089;

    // 0x180ee2437: mov rax, r11
    rax = v8789;

    // 0x180ee243e: mov r15, rax
    r15 = v9111;

    // 0x180ee24b1: mov rbx, r11
    rbx = v8789;

    // 0x180ee24b4: mov r13, r11
    r13 = v8789;

    // 0x180ee24c4: mov rax, qword ptr [rbp - 0x18]
    rax = v8417;

    // 0x180ee24c8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8404;

    // 0x180ee24d2: add rax, qword ptr [rbp - 0x40]
    rax = t186;

    // 0x180ee24d6: sub rax, r14
    rax = t187;

    // 0x180ee24d9: sub rax, rdi
    rax = t188;

    // 0x180ee24e6: add rdx, rax
    rdx = t189;

    // 0x180ee2503: add rdx, r12
    rdx = v9358;

    // 0x180ee2506: add r14, rsi
    r14 = t190;

    // 0x180ee2509: add r14, rdi
    r14 = t191;

    // 0x180ee250c: imul rdx, qword ptr [rbp - 0x80]
    rdx = t192;

    // 0x180ee2511: add r14, rdx
    r14 = t193;

    // 0x180ee252c: xor r8, qword ptr [rbp - 0x28]
    r8 = t194;

    // 0x180ee253a: sub r14, r8
    r14 = t195;

    // 0x180ee253d: mov rax, qword ptr [rbp - 0x10]
    rax = v8531;

    // 0x180ee2541: add rax, r14
    rax = t196;

    // 0x180ee2544: imul rax, rcx
    rax = t197;

    // 0x180ee255d: mov rcx, rdx
    rcx = v9451;

    // 0x180ee2560: mov r12, rdx
    r12 = v9451;

    // 0x180ee256e: mov rdx, rcx
    rdx = v9532;

    // 0x180ee2597: mov rdi, r12
    rdi = v9519;

    // 0x180ee25ce: mov rdx, r13
    rdx = v9295;

    // 0x180ee25d8: mov rcx, r13
    rcx = v9690;

    // 0x180ee25df: mov r12, r13
    r12 = v9690;

    // 0x180ee25f3: mov r9, rdx
    r9 = v9681;

    // 0x180ee25fd: mov rcx, r9
    rcx = v9730;

    // 0x180ee2604: mov rax, r9
    rax = v9730;

    // 0x180ee260b: shr rax, cl
    rax = v9745;

    // 0x180ee2636: mov r9, rdx
    r9 = v9681;

    // 0x180ee2640: mov rcx, r9
    rcx = v9808;

    // 0x180ee2647: mov r13, r9
    r13 = v9808;

    // 0x180ee2672: mov r9, rdx
    r9 = v9681;

    // 0x180ee2683: mov rcx, r9
    rcx = v9886;

    // 0x180ee268a: mov r13, r9
    r13 = v9886;

    // 0x180ee2709: mov rax, qword ptr [rbp - 0x40]
    rax = v9396;

    // 0x180ee2716: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8404;

    // 0x180ee271d: sub r14, rcx
    r14 = t198;

    // 0x180ee2720: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9482;

    // 0x180ee2724: sub r14, rdx
    r14 = t199;

    // 0x180ee2727: add r14, rsi
    r14 = t200;

    // 0x180ee272a: add r14, rax
    r14 = v10142;

    // 0x180ee272d: add r8, rcx
    r8 = t201;

    // 0x180ee2730: add r8, rdx
    r8 = t202;

    // 0x180ee2733: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8438;

    // 0x180ee2737: imul r14, rdi
    r14 = t203;

    // 0x180ee273b: add r8, r14
    r8 = t204;

    // 0x180ee275a: mov r15, qword ptr [rbp - 0x28]
    r15 = v8419;

    // 0x180ee275e: xor rcx, r15
    rcx = t205;

    // 0x180ee276b: sub rax, rcx
    rax = t206;

    // 0x180ee276e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8590;

    // 0x180ee2772: lea rdx, [rax + rbx]
    rdx = t207;

    // 0x180ee2776: mov r12, qword ptr [rbp - 0x70]
    r12 = v9056;

    // 0x180ee277a: imul rdx, r12
    rdx = t208;

    // 0x180ee277e: mov r10, qword ptr [rbp - 0x18]
    r10 = v8417;

    // 0x180ee278c: add rax, r11
    rax = t209;

    // 0x180ee278f: sub rax, rdx
    rax = t210;

    // 0x180ee2792: add rcx, r10
    rcx = t211;

    // 0x180ee2795: add rcx, rdx
    rcx = t212;

    // 0x180ee2798: imul rax, rdi
    rax = t213;

    // 0x180ee279c: add rcx, rax
    rcx = t214;

    // 0x180ee279f: mov eax, r15d
    rax = t215;

    // 0x180ee27a2: xor eax, 0x620f4af7
    rax = t216;

    // 0x180ee27a7: add eax, 0xbd3a60d3
    rax = t217;

    // 0x180ee27c3: xor rsi, r15
    rsi = t218;

    // 0x180ee27d0: sub rcx, rsi
    rcx = t219;

    // 0x180ee27d3: lea rdx, [rcx + rbx]
    rdx = t220;

    // 0x180ee27d7: imul rdx, r12
    rdx = t221;

    // 0x180ee27db: add rcx, r11
    rcx = t222;

    // 0x180ee27de: sub rcx, rdx
    rcx = t223;

    // 0x180ee27e1: add rsi, r10
    rsi = t224;

    // 0x180ee27e4: add rsi, rdx
    rsi = t225;

    // 0x180ee27e7: mov r8, rdi
    r8 = v10174;

    // 0x180ee27ea: imul rcx, rdi
    rcx = t226;

    // 0x180ee27ee: add rsi, rcx
    rsi = t227;

    // 0x180ee27fb: xor rdx, r15
    rdx = t228;

    // 0x180ee2808: sub rcx, rdx
    rcx = t229;

    // 0x180ee280b: lea rdi, [rcx + rbx]
    rdi = t230;

    // 0x180ee280f: imul rdi, r12
    rdi = t231;

    // 0x180ee2813: add rcx, r11
    rcx = t232;

    // 0x180ee2816: sub rcx, rdi
    rcx = t233;

    // 0x180ee2819: add rdx, r10
    rdx = t234;

    // 0x180ee281c: add rdx, rdi
    rdx = t235;

    // 0x180ee281f: imul rcx, r8
    rcx = t236;

    // 0x180ee2823: mov r13, r8
    r13 = v10376;

    // 0x180ee2826: add rdx, rcx
    rdx = t237;

    // 0x180ee283a: xor rdi, r15
    rdi = t238;

    // 0x180ee2847: sub rcx, rdi
    rcx = t239;

    // 0x180ee284a: mov rdx, rbx
    rdx = v10224;

    // 0x180ee284d: add rdx, rcx
    rdx = t240;

    // 0x180ee2850: add rcx, r11
    rcx = t241;

    // 0x180ee2853: add rdi, r10
    rdi = t242;

    // 0x180ee2856: imul rdx, r12
    rdx = t243;

    // 0x180ee285a: sub rcx, rdx
    rcx = t244;

    // 0x180ee285d: add rdi, rdx
    rdi = t245;

    // 0x180ee2860: imul rcx, r8
    rcx = t246;

    // 0x180ee2864: add rdi, rcx
    rdi = t247;

    // 0x180ee2878: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8724;

    // 0x180ee287f: mov r8, r10
    r8 = v10562;

    // 0x180ee2882: xor r8, rdi
    r8 = v10560;

    // 0x180ee2889: mov rcx, r8
    rcx = v10573;

    // 0x180ee2890: mov r9, r8
    r9 = v10573;

    // 0x180ee289d: mov r14, r9
    r14 = v10602;

    // 0x180ee28aa: mov r9, r10
    r9 = v10562;

    // 0x180ee28ad: xor r9, r8
    r9 = v10611;

    // 0x180ee28b4: mov rcx, r9
    rcx = v10622;

    // 0x180ee28bb: mov r11, r9
    r11 = v10622;

    // 0x180ee28da: mov r8, r10
    r8 = v10562;

    // 0x180ee28dd: xor r8, rdi
    r8 = v10666;

    // 0x180ee28e4: mov rcx, r8
    rcx = v10677;

    // 0x180ee28eb: mov rbx, r8
    rbx = v10677;

    // 0x180ee28fc: mov edx, r15d
    rdx = t248;

    // 0x180ee28ff: xor edx, 0x4bc332cb
    rdx = t249;

    // 0x180ee2905: add edx, 0x94f618f4
    rdx = t250;

    // 0x180ee291b: xor rdi, r15
    rdi = t251;

    // 0x180ee2925: mov rdx, r15
    rdx = v10205;

    // 0x180ee2932: add rcx, rdi
    rcx = t252;

    // 0x180ee296e: mov rbx, r10
    rbx = v10562;

    // 0x180ee2971: xor rbx, rdi
    rbx = v10835;

    // 0x180ee2978: mov rcx, rbx
    rcx = v10846;

    // 0x180ee297f: mov r14, rbx
    r14 = v10846;

    // 0x180ee29b7: xor r10, r9
    r10 = v10922;

    // 0x180ee29be: mov rcx, r10
    rcx = v10931;

    // 0x180ee29c5: mov r14, r10
    r14 = v10931;

    // 0x180ee2a05: mov r10, rax
    r10 = v11005;

    // 0x180ee2a19: sub rax, r8
    rax = v11029;

    // 0x180ee2a1c: imul rax, r12
    rax = t253;

    // 0x180ee2a20: mov r15, r12
    r15 = v10228;

    // 0x180ee2a23: add rax, r8
    rax = v11039;

    // 0x180ee2a30: sub rsi, rax
    rsi = t254;

    // 0x180ee2a33: mov ecx, edx
    rcx = t255;

    // 0x180ee2a35: and ecx, r13d
    rcx = t256;

    // 0x180ee2a38: mov r11, rcx
    r11 = v11067;

    // 0x180ee2a49: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10190;

    // 0x180ee2a4d: mov r9, rdx
    r9 = v11089;

    // 0x180ee2a50: xor r9, r8
    r9 = v11087;

    // 0x180ee2a57: mov rcx, r9
    rcx = v11100;

    // 0x180ee2a5e: mov rdi, r9
    rdi = v11100;

    // 0x180ee2a68: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10089;

    // 0x180ee2a7c: or rcx, r11
    rcx = v11074;

    // 0x180ee2a83: imul rsi, rcx
    rsi = t257;

    // 0x180ee2a91: sub r11, rax
    r11 = t258;

    // 0x180ee2a94: sub r11, rsi
    r11 = t259;

    // 0x180ee2aa8: mov r9, rdx
    r9 = v11089;

    // 0x180ee2aab: xor r9, r8
    r9 = v11202;

    // 0x180ee2ab2: mov rcx, r9
    rcx = v11213;

    // 0x180ee2ab9: mov rbx, r9
    rbx = v11213;

    // 0x180ee2ae4: mov r9, rdx
    r9 = v11089;

    // 0x180ee2ae7: xor r9, rdi
    r9 = v11269;

    // 0x180ee2aee: mov rcx, r9
    rcx = v11280;

    // 0x180ee2af5: mov r14, r9
    r14 = v11280;

    // 0x180ee2b16: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9396;

    // 0x180ee2b3a: mov r9, rdx
    r9 = v11089;

    // 0x180ee2b3d: xor r9, r8
    r9 = v11371;

    // 0x180ee2b44: mov rcx, r9
    rcx = v11382;

    // 0x180ee2b4b: mov r14, r9
    r14 = v11382;

    // 0x180ee2b76: mov r12, r8
    r12 = v11453;

    // 0x180ee2b83: mov r9, rdx
    r9 = v11089;

    // 0x180ee2b86: xor r9, r8
    r9 = v11457;

    // 0x180ee2b8d: mov rcx, r9
    rcx = v11468;

    // 0x180ee2b94: mov r14, r9
    r14 = v11468;

    // 0x180ee2bb3: sub r14, rax
    r14 = t260;

    // 0x180ee2bb6: sub r14, rsi
    r14 = t261;

    // 0x180ee2bb9: sub r14, r11
    r14 = v11543;

    // 0x180ee2bc6: add rcx, r14
    rcx = t262;

    // 0x180ee2bc9: add rax, qword ptr [rbp - 0xc8]
    rax = t263;

    // 0x180ee2bd0: add rax, rsi
    rax = t264;

    // 0x180ee2bd3: add rax, r11
    rax = v11577;

    // 0x180ee2be0: add rsi, rax
    rsi = t265;

    // 0x180ee2be7: add rsi, rcx
    rsi = v11595;

    // 0x180ee2bf1: mov rax, qword ptr [rbp - 0x98]
    rax = v10746;

    // 0x180ee2bf8: mov rcx, rax
    rcx = v11626;

    // 0x180ee2bfb: neg rcx
    rcx = t266;

    // 0x180ee2bfe: mov r11, rcx
    r11 = v11630;

    // 0x180ee2c08: mov r14, qword ptr [rbp - 0x20]
    r14 = v8659;

    // 0x180ee2c0c: sub r14, rax
    r14 = t267;

    // 0x180ee2c0f: or r10, r15
    r10 = v11043;

    // 0x180ee2c20: lea r15, [r14 + r12]
    r15 = t268;

    // 0x180ee2c24: imul r15, r10
    r15 = t269;

    // 0x180ee2c28: sub r11, r15
    r11 = t270;

    // 0x180ee2c2b: mov r9, rdx
    r9 = v11089;

    // 0x180ee2c69: mov r9, rdi
    r9 = v11795;

    // 0x180ee2c70: or rcx, r9
    rcx = v11805;

    // 0x180ee2c9e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10453;

    // 0x180ee2ca5: mov edi, dword ptr [rbp - 0x8c]
    rdi = t250;

    // 0x180ee2cc4: add rcx, r11
    rcx = v11687;

    // 0x180ee2cc7: add rcx, rax
    rcx = v11927;

    // 0x180ee2cca: lea rdx, [rcx + r12]
    rdx = t271;

    // 0x180ee2cce: imul rdx, qword ptr [rbp - 0x10]
    rdx = t272;

    // 0x180ee2cd3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9451;

    // 0x180ee2d0c: mov r8, rdi
    r8 = v12032;

    // 0x180ee2d13: or r10, r8
    r10 = v12042;

    // 0x180ee2d16: mov r8, qword ptr [rbp - 0x50]
    r8 = v9532;

    // 0x180ee2d23: mov r13, r8
    r13 = v12058;

    // 0x180ee2d45: add r10, r11
    r10 = v11687;

    // 0x180ee2d4f: add r10, rax
    r10 = v12135;

    // 0x180ee2d52: mov rax, r12
    rax = v11679;

    // 0x180ee2d55: sub rax, rdx
    rax = t273;

    // 0x180ee2d58: add r10, rax
    r10 = t274;

    // 0x180ee2d5b: add r14, rax
    r14 = t275;

    // 0x180ee2d5e: add rax, rcx
    rax = t276;

    // 0x180ee2d61: sub r14, r15
    r14 = t277;

    // 0x180ee2d64: add r15, qword ptr [rbp - 0x38]
    r15 = t278;

    // 0x180ee2d68: add r15, rdx
    r15 = t279;

    // 0x180ee2d73: sub r14, r10
    r14 = v12194;

    // 0x180ee2d76: sub rax, r10
    rax = v12186;

    // 0x180ee2d79: add r15, r10
    r15 = v12210;

    // 0x180ee2d7c: mov rcx, r14
    rcx = v12222;

    // 0x180ee2d7f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11345;

    // 0x180ee2d87: sub rax, rcx
    rax = v12230;

    // 0x180ee2d8a: add r15, rcx
    r15 = v12238;

    // 0x180ee2d8d: mov r10, qword ptr [rbp - 0x18]
    r10 = v11499;

    // 0x180ee2d95: add r15, rax
    r15 = v12262;

    // 0x180ee2d9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8672;

    // 0x180ee2da0: mov r11, qword ptr [rbp - 0x68]
    r11 = v10190;

    // 0x180ee2da4: sub rdx, r11
    rdx = v12295;

    // 0x180ee2da7: mov r9, qword ptr [rbp - 0x20]
    r9 = v11661;

    // 0x180ee2dab: mov rax, r9
    rax = v12307;

    // 0x180ee2dae: imul rax, rdx
    rax = t280;

    // 0x180ee2dbc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8419;

    // 0x180ee2dc0: xor rcx, rsi
    rcx = t281;

    // 0x180ee2dc3: sub rcx, r11
    rcx = v12319;

    // 0x180ee2dc6: sub rcx, rax
    rcx = t282;

    // 0x180ee2dd3: add r8, rcx
    r8 = t283;

    // 0x180ee2dd6: sub rdx, rax
    rdx = t284;

    // 0x180ee2dd9: add rax, r11
    rax = v12311;

    // 0x180ee2ddc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11151;

    // 0x180ee2de0: imul rcx, r8
    rcx = t285;

    // 0x180ee2de4: add rax, rcx
    rax = t286;

    // 0x180ee2de7: sub rdx, rcx
    rdx = t287;

    // 0x180ee2dea: sub r8, rcx
    r8 = t288;

    // 0x180ee2ded: mov rcx, rdx
    rcx = v12382;

    // 0x180ee2df4: add rax, rcx
    rax = v12374;

    // 0x180ee2df7: sub r8, rcx
    r8 = v12390;

    // 0x180ee2dfe: add r8, rax
    r8 = v12404;

    // 0x180ee2e0f: xor rcx, rsi
    rcx = t289;

    // 0x180ee2e12: mov rax, qword ptr [rbp - 0x48]
    rax = v8685;

    // 0x180ee2e16: sub rax, rcx
    rax = t290;

    // 0x180ee2e19: mov r12, rcx
    r12 = v12445;

    // 0x180ee2e26: add rax, rcx
    rax = t291;

    // 0x180ee2e29: imul rax, r9
    rax = t292;

    // 0x180ee2e36: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9681;

    // 0x180ee2e4e: mov r8, rdx
    r8 = v12491;

    // 0x180ee2e64: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9111;

    // 0x180ee2ebb: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9089;

    // 0x180ee2eec: mov r14, r12
    r14 = v12462;

    // 0x180ee2eef: mov r12, qword ptr [rbp - 0x48]
    r12 = v12474;

    // 0x180ee2ef3: lea rdx, [r14 + r12]
    rdx = t293;

    // 0x180ee2ef7: sub r10, rdx
    r10 = t294;

    // 0x180ee2efa: add r10, rax
    r10 = t295;

    // 0x180ee2f04: lea r11, [r10 + rcx]
    r11 = t296;

    // 0x180ee2f08: imul r11, qword ptr [rbp - 0x10]
    r11 = t297;

    // 0x180ee2f45: sub rcx, r11
    rcx = t298;

    // 0x180ee2f48: mov rax, rcx
    rax = v12890;

    // 0x180ee2f4b: sub rax, rdx
    rax = t299;

    // 0x180ee2f4e: add rax, rdi
    rax = t300;

    // 0x180ee2f51: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9681;

    // 0x180ee2f58: add rsi, rcx
    rsi = t301;

    // 0x180ee2f5b: sub rsi, r14
    rsi = t302;

    // 0x180ee2f5e: sub rsi, r12
    rsi = t303;

    // 0x180ee2f61: add rcx, r10
    rcx = t304;

    // 0x180ee2f64: add r11, rdx
    r11 = t305;

    // 0x180ee2f67: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11138;

    // 0x180ee2f72: sub rsi, rax
    rsi = v12934;

    // 0x180ee2f75: sub rcx, rax
    rcx = v12942;

    // 0x180ee2f78: add r11, rax
    r11 = v12950;

    // 0x180ee2f7b: mov r15, qword ptr [rbp - 0x60]
    r15 = v11345;

    // 0x180ee2f83: sub rcx, rsi
    rcx = v12972;

    // 0x180ee2f86: add r11, rsi
    r11 = v12980;

    // 0x180ee2f93: add rax, r11
    rax = t306;

    // 0x180ee2f9b: add rax, rcx
    rax = v13012;

    // 0x180ee2fac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8419;

    // 0x180ee2fb0: xor rdx, rcx
    rdx = t307;

    // 0x180ee2fbd: xor rax, rcx
    rax = t308;

    // 0x180ee2fc0: mov r8, qword ptr [rbp - 0x110]
    r8 = v8698;

    // 0x180ee2fc7: mov r11, qword ptr [rbp - 0x98]
    r11 = v10746;

    // 0x180ee2fce: sub r8, r11
    r8 = t309;

    // 0x180ee2fd1: xor cl, 0xc1
    rcx = t310;

    // 0x180ee2fd4: add cl, 0x71
    rcx = t311;

    // 0x180ee2fd7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10190;

    // 0x180ee2fe8: lea r13, [r8 + r14]
    r13 = t312;

    // 0x180ee2fec: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11661;

    // 0x180ee2ff0: imul r13, rbx
    r13 = t313;

    // 0x180ee2ff4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11630;

    // 0x180ee2ffb: sub rdi, r13
    rdi = t314;

    // 0x180ee2ffe: add rdi, rsi
    rdi = v13111;

    // 0x180ee3001: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9451;

    // 0x180ee3008: lea rcx, [rdi + r14]
    rcx = t315;

    // 0x180ee300c: mov r10, rdi
    r10 = v13119;

    // 0x180ee300f: imul rcx, qword ptr [rbp - 0x10]
    rcx = t316;

    // 0x180ee3014: sub r14, rcx
    r14 = t317;

    // 0x180ee3017: mov rdi, r14
    rdi = v13144;

    // 0x180ee301a: sub rdi, r11
    rdi = t318;

    // 0x180ee301d: add rdi, rsi
    rdi = v13154;

    // 0x180ee3020: sub rdi, r13
    rdi = t319;

    // 0x180ee3027: mov rsi, r8
    rsi = v13067;

    // 0x180ee302a: add rsi, r14
    rsi = t320;

    // 0x180ee302d: add r14, r10
    r14 = t321;

    // 0x180ee3030: sub rsi, r13
    rsi = t322;

    // 0x180ee3033: add r13, qword ptr [rbp - 0x38]
    r13 = t323;

    // 0x180ee3037: add r13, rcx
    r13 = t324;

    // 0x180ee303a: sub rsi, rdi
    rsi = v13200;

    // 0x180ee303d: sub r14, rdi
    r14 = v13192;

    // 0x180ee3040: add r13, rdi
    r13 = v13216;

    // 0x180ee3047: sub r14, rsi
    r14 = v13232;

    // 0x180ee304a: add r13, rsi
    r13 = v13240;

    // 0x180ee304d: mov r9, qword ptr [rbp - 0x18]
    r9 = v11499;

    // 0x180ee3055: add r13, r14
    r13 = v13260;

    // 0x180ee3058: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8711;

    // 0x180ee305f: sub rdx, rsi
    rdx = t325;

    // 0x180ee306c: add r11, rdx
    r11 = t326;

    // 0x180ee306f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11151;

    // 0x180ee3073: mov rcx, rdi
    rcx = v13302;

    // 0x180ee3076: or rcx, r15
    rcx = v13304;

    // 0x180ee3079: or rcx, r9
    rcx = v13306;

    // 0x180ee307c: imul r11, rcx
    r11 = t327;

    // 0x180ee3080: add r11, rsi
    r11 = t328;

    // 0x180ee3083: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8724;

    // 0x180ee308a: sub rsi, rax
    rsi = t329;

    // 0x180ee3097: add rdx, rsi
    rdx = t330;

    // 0x180ee30a4: add rsi, rax
    rsi = t331;

    // 0x180ee30a7: mov rax, rbx
    rax = v13103;

    // 0x180ee30aa: or rax, rdi
    rax = t332;

    // 0x180ee30ad: or rax, r15
    rax = v13364;

    // 0x180ee30b0: or rax, r9
    rax = v13371;

    // 0x180ee30b7: imul rdx, rax
    rdx = t333;

    // 0x180ee30bb: add rsi, rdx
    rsi = t334;

    // 0x180ee30c2: mov dl, byte ptr [rbp - 1]
    rdx = t335;

    // 0x180ee30c5: or dl, byte ptr [rbp - 2]
    rdx = t335;

    // 0x180ee30c8: mov al, byte ptr [rbp - 3]
    rax = t336;

    // 0x180ee30cb: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9056;

    // 0x180ee30cf: or al, bl
    rax = t337;

    // 0x180ee30d1: or dl, al
    rdx = t338;

    // 0x180ee30dd: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8737;

    // 0x180ee30e4: imul rax, rdi
    rax = t339;

    // 0x180ee30e8: movzx edx, dl
    rdx = t340;

    // 0x180ee30eb: imul rdx, rdi
    rdx = t341;

    // 0x180ee30f9: imul rsi, rdx
    rsi = t342;

    // 0x180ee30fd: add rsi, rax
    rsi = t343;

    // 0x180ee310a: imul rax, rdi
    rax = t344;

    // 0x180ee3118: imul r10, rdx
    r10 = t345;

    // 0x180ee311c: add r10, rax
    r10 = t346;

    // 0x180ee311f: imul r10, rcx
    r10 = t347;

    // 0x180ee3123: add r10, rsi
    r10 = t348;

    // 0x180ee3126: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11005;

    // 0x180ee312d: mov rcx, r8
    rcx = v13508;

    // 0x180ee3130: mov r14, qword ptr [rbp - 0x120]
    r14 = v8750;

    // 0x180ee3153: mov rax, rcx
    rax = v13514;

    // 0x180ee3159: mov r9, rax
    r9 = v13528;

    // 0x180ee315c: add rdx, rsi
    rdx = v13520;

    // 0x180ee315f: mov r12, qword ptr [rbp - 0x128]
    r12 = v8763;

    // 0x180ee316e: add rdi, rdx
    rdi = v13535;

    // 0x180ee3171: mov rax, r14
    rax = v13512;

    // 0x180ee3174: add r9, r14
    r9 = v13512;

    // 0x180ee3195: mov rsi, rax
    rsi = v13587;

    // 0x180ee3198: add rdx, r14
    rdx = v13581;

    // 0x180ee319f: add r12, rdx
    r12 = v13594;

    // 0x180ee31ba: mov rax, rcx
    rax = v13514;

    // 0x180ee31c0: mov rcx, rax
    rcx = v13624;

    // 0x180ee31c3: add rdx, r14
    rdx = v13616;

    // 0x180ee31ca: add r8, rdx
    r8 = v13631;

    // 0x180ee31cd: add rsi, rax
    rsi = v13624;

    // 0x180ee31d0: mov rdx, r12
    rdx = v13606;

    // 0x180ee31de: add r9, rsi
    r9 = v13673;

    // 0x180ee31e4: sub rcx, rsi
    rcx = v13629;

    // 0x180ee31e7: sbb r8, rdx
    r8 = v13643;

    // 0x180ee31f1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8438;

    // 0x180ee31f7: or rsi, qword ptr [rbp - 0x10]
    rsi = v11067;

    // 0x180ee31fb: mov rax, qword ptr [rbp - 0x40]
    rax = v9396;

    // 0x180ee3201: or rax, rsi
    rax = v13720;

    // 0x180ee3204: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11499;

    // 0x180ee3208: or rax, rbx
    rax = v13736;

    // 0x180ee320b: mov r14, rax
    r14 = v13745;

    // 0x180ee3211: mov rsi, rax
    rsi = v13754;

    // 0x180ee3214: mov rcx, rdx
    rcx = v13755;

    // 0x180ee321b: add rcx, r8
    rcx = v13763;

    // 0x180ee321e: add rsi, r9
    rsi = v13677;

    // 0x180ee322e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10541;

    // 0x180ee3235: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10768;

    // 0x180ee3247: mov rax, qword ptr [rbp - 0x78]
    rax = v9451;

    // 0x180ee326c: mov rdi, rax
    rdi = v13853;

    // 0x180ee326f: mov r9, rdx
    r9 = v13854;

    // 0x180ee327f: mov rax, r8
    rax = v13812;

    // 0x180ee3285: add rax, rdi
    rax = v13858;

    // 0x180ee3298: add r8, r8
    r8 = v13897;

    // 0x180ee329b: mov rdi, rax
    rdi = v13879;

    // 0x180ee329e: sub rdi, r8
    rdi = v13912;

    // 0x180ee32a7: mov r9, rax
    r9 = v13879;

    // 0x180ee32b1: mov rdx, rax
    rdx = v13879;

    // 0x180ee32be: lea r15, [rax + r14]
    r15 = v13954;

    // 0x180ee32cc: add rax, rdi
    rax = v13958;

    // 0x180ee32f3: add rdi, r14
    rdi = v13954;

    // 0x180ee3302: mov r12, qword ptr [rbp - 0x130]
    r12 = v8619;

    // 0x180ee3309: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11607;

    // 0x180ee3314: mov rdi, qword ptr [rbp - 0x50]
    rdi = v12276;

    // 0x180ee331d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12424;

    // 0x180ee3326: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13024;

    // 0x180ee3342: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13400;

    // 0x180ee3377: mov rax, qword ptr [rbp - 0x138]
    rax = v8776;

    // 0x180ee3381: imul rax, qword ptr [rbp - 0x20]
    rax = t349;

    // 0x180ee3386: add rax, r8
    rax = t350;

    // 0x180ee339b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10787;

    // 0x180ee33a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9056;

    // 0x180ee33a9: imul rax, rsi
    rax = t351;

    // 0x180ee33ad: add rax, rcx
    rax = t352;

    // 0x180ee33ba: sub rcx, rax
    rcx = t353;

    // 0x180ee33bd: add rax, qword ptr [rbp - 0xc8]
    rax = t354;

    // 0x180ee33ce: add rdx, rax
    rdx = t355;

    // 0x180ee33d1: mov r8, qword ptr [rbp - 0x60]
    r8 = v11345;

    // 0x180ee33d9: add rdx, rcx
    rdx = v14285;

    // 0x180ee33ee: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11005;

    // 0x180ee3411: add rcx, rdx
    rcx = v14332;

    // 0x180ee3414: imul rcx, rsi
    rcx = t356;

    // 0x180ee3418: sub rdx, rcx
    rdx = t357;

    // 0x180ee3425: add rsi, rdx
    rsi = t358;

    // 0x180ee3428: imul rsi, qword ptr [rbp - 0x30]
    rsi = t359;

    // 0x180ee342d: sub rdx, rsi
    rdx = t360;

    // 0x180ee343a: add rdi, rdx
    rdi = t361;

    // 0x180ee3441: sub rdx, rdi
    rdx = v14368;

    // 0x180ee344e: add r8, rdx
    r8 = t362;

    // 0x180ee3455: add rax, qword ptr [rbp - 0x88]
    rax = v8404;

    // 0x180ee345c: add rax, rcx
    rax = t363;

    // 0x180ee345f: add rax, rsi
    rax = t364;

    // 0x180ee3462: add rax, rdi
    rax = v14428;

    // 0x180ee3465: add rax, r8
    rax = v14436;

    // 0x180ee3468: add rax, r9
    rax = t365;

    // 0x180ee3475: add rcx, rax
    rcx = t366;

    // 0x180ee347f: pop rbp
    rbp = v8377;

    // 0x1803a77d2: mov rsp, r12
    rsp = v14054;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14069;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14082;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14095;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7236;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13274;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7808;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13324;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14130;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13500;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14220;

    // 0x1803a77e2: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001feebf = t388;
    *(uint8_t*)0x7fff001feebe = t389;
    *(uint8_t*)0x7fff001feebd = t390;
    *(uint8_t*)0x7fff001feebc = t391;
    *(uint8_t*)0x7fff001feebb = t392;
    *(uint8_t*)0x7fff001feeba = t393;
    *(uint8_t*)0x7fff001feeb9 = t394;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t395;
    *(uint8_t*)0x7fff001feec6 = t396;
    *(uint8_t*)0x7fff001feec5 = t397;
    *(uint8_t*)0x7fff001feec4 = t398;
    *(uint8_t*)0x7fff001feec3 = t399;
    *(uint8_t*)0x7fff001feec2 = t400;
    *(uint8_t*)0x7fff001feec1 = t401;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t402;
    *(uint8_t*)0x7fff001feee6 = t403;
    *(uint8_t*)0x7fff001feee5 = t404;
    *(uint8_t*)0x7fff001feee4 = t405;
    *(uint8_t*)0x7fff001feee3 = t406;
    *(uint8_t*)0x7fff001feee2 = t407;
    *(uint8_t*)0x7fff001feee1 = t408;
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
    *(uint8_t*)0x7fff001feeff = t409;
    *(uint8_t*)0x7fff001feefe = t410;
    *(uint8_t*)0x7fff001feefd = t411;
    *(uint8_t*)0x7fff001feefc = t412;
    *(uint8_t*)0x7fff001feefb = t413;
    *(uint8_t*)0x7fff001feefa = t414;
    *(uint8_t*)0x7fff001feef9 = t415;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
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
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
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
    *(uint8_t*)0x7fff001fef7f = t437;
    *(uint8_t*)0x7fff001fef7e = t438;
    *(uint8_t*)0x7fff001fef7d = t439;
    *(uint8_t*)0x7fff001fef7c = t440;
    *(uint8_t*)0x7fff001fef7b = t441;
    *(uint8_t*)0x7fff001fef7a = t442;
    *(uint8_t*)0x7fff001fef79 = t443;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180392dd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018b3ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018b3bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808887f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180888821: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4d1c41c79b252447;

    // 0x180888834: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4d1c41c79b252448;

    // 0x180888847: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x563351820fe4bbfa;

    // 0x18088884d: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x18088885a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x563351820fe4bbf9;

    // 0x180888900: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t451;
    *(uint8_t*)0x7fff001fed8e = t452;
    *(uint8_t*)0x7fff001fed8d = t453;
    *(uint8_t*)0x7fff001fed8c = t454;
    *(uint8_t*)0x7fff001fed8b = t455;
    *(uint8_t*)0x7fff001fed8a = t456;
    *(uint8_t*)0x7fff001fed89 = t457;
    *(uint64_t*)0x7fff001fed88 = v2900;

    // 0x180888926: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t458;
    *(uint8_t*)0x7fff001fee16 = t459;
    *(uint8_t*)0x7fff001fee15 = t460;
    *(uint8_t*)0x7fff001fee14 = t461;
    *(uint8_t*)0x7fff001fee13 = t462;
    *(uint8_t*)0x7fff001fee12 = t463;
    *(uint8_t*)0x7fff001fee11 = t464;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x180888946: cmp r11, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x18088894d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3169;

    // 0x18088896b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3202;

    // 0x180888985: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3231;

    // 0x1808889c5: and r9d, edi
    *(bytes<0>*)<sym> = t466;

    // 0x1808889c8: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t467;
    *(uint8_t*)0x7fff001fed86 = t468;
    *(uint8_t*)0x7fff001fed85 = t469;
    *(uint8_t*)0x7fff001fed84 = t470;
    *(uint8_t*)0x7fff001fed83 = t471;
    *(uint8_t*)0x7fff001fed82 = t472;
    *(uint8_t*)0x7fff001fed81 = t473;
    *(uint64_t*)0x7fff001fed80 = v3305;

    // 0x1808889e3: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3266;

    // 0x180888a19: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda3 = 0x29;
    *(uint8_t*)0x7fff001feda2 = 0xfd;
    *(uint8_t*)0x7fff001feda1 = 0x30;
    *(uint64_t*)0x7fff001feda0 = v3405;

    // 0x180888a33: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t474;
    *(uint8_t*)0x7fff001fecc6 = t475;
    *(uint8_t*)0x7fff001fecc5 = t476;
    *(uint8_t*)0x7fff001fecc4 = t477;
    *(uint8_t*)0x7fff001fecc3 = t478;
    *(uint8_t*)0x7fff001fecc2 = t479;
    *(uint8_t*)0x7fff001fecc1 = t480;
    *(uint64_t*)0x7fff001fecc0 = v3431;

    // 0x180888a3e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3450;

    // 0x180888a4a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t481;
    *(uint8_t*)0x7fff001fed0e = t482;
    *(uint8_t*)0x7fff001fed0d = t483;
    *(uint8_t*)0x7fff001fed0c = t484;
    *(uint8_t*)0x7fff001fed0b = t485;
    *(uint8_t*)0x7fff001fed0a = t486;
    *(uint8_t*)0x7fff001fed09 = t487;
    *(uint64_t*)0x7fff001fed08 = v3463;

    // 0x180888a56: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t488;
    *(uint8_t*)0x7fff001fed06 = t489;
    *(uint8_t*)0x7fff001fed05 = t490;
    *(uint8_t*)0x7fff001fed04 = t491;
    *(uint8_t*)0x7fff001fed03 = t492;
    *(uint8_t*)0x7fff001fed02 = t493;
    *(uint8_t*)0x7fff001fed01 = t494;
    *(uint64_t*)0x7fff001fed00 = v3476;

    // 0x180888a65: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t495;
    *(uint8_t*)0x7fff001fecf6 = t496;
    *(uint8_t*)0x7fff001fecf5 = t497;
    *(uint8_t*)0x7fff001fecf4 = t498;
    *(uint8_t*)0x7fff001fecf3 = t499;
    *(uint8_t*)0x7fff001fecf2 = t500;
    *(uint8_t*)0x7fff001fecf1 = t501;
    *(uint64_t*)0x7fff001fecf0 = v3489;

    // 0x180888a74: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3502;

    // 0x180888a8b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t502;
    *(uint8_t*)0x7fff001fecd6 = t503;
    *(uint8_t*)0x7fff001fecd5 = t504;
    *(uint8_t*)0x7fff001fecd4 = t505;
    *(uint8_t*)0x7fff001fecd3 = t506;
    *(uint8_t*)0x7fff001fecd2 = t507;
    *(uint8_t*)0x7fff001fecd1 = t508;
    *(uint64_t*)0x7fff001fecd0 = v3517;

    // 0x180888a9a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3530;

    // 0x180888aa9: mov qword ptr [rax + r10], r11
    *(uint64_t*)0x7fff001fedc8 = v3266;

    // 0x180888ac1: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x180888adc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x180888c00: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x91;
    *(uint8_t*)0x7fff001fecee = 0xa4;
    *(uint8_t*)0x7fff001feced = 0xa1;
    *(uint8_t*)0x7fff001fecec = 0xd5;
    *(uint8_t*)0x7fff001feceb = 0x6c;
    *(uint8_t*)0x7fff001fecea = 0xc8;
    *(uint8_t*)0x7fff001fece9 = 0xa1;
    *(uint64_t*)0x7fff001fece8 = v3929;

    // 0x180888c0a: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t509;
    *(uint8_t*)0x7fff001fecfe = t510;
    *(uint8_t*)0x7fff001fecfd = t511;
    *(uint8_t*)0x7fff001fecfc = t512;
    *(uint8_t*)0x7fff001fecfb = t513;
    *(uint8_t*)0x7fff001fecfa = t514;
    *(uint8_t*)0x7fff001fecf9 = t515;
    *(uint64_t*)0x7fff001fecf8 = v3944;

    // 0x180888c24: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3976;

    // 0x180888c3b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4000;

    // 0x180888c54: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180888c5e: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180888c9a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4181;

    // 0x180888cb1: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4212;

    // 0x180888ccf: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180888d10: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3972;

    // 0x180888d44: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4414;

    // 0x180888d4b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4433;

    // 0x180888d93: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180888d9a: cmp r15, r14
    *(bytes<0>*)<sym> = v4313;

    // 0x180888dc4: cmp r13, r14
    *(bytes<0>*)<sym> = v4463;

    // 0x180888dcf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180888de7: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4680;

    // 0x180888df8: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4714;

    // 0x180888e03: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4733;

    // 0x180888e1b: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4755;

    // 0x180888e24: cmp rdi, rax
    *(bytes<0>*)<sym> = v4714;

    // 0x180888e2a: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180888e38: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4807;

    // 0x180888e3f: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180888e48: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4835;

    // 0x180888fa6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t516;
    *(uint8_t*)0x7fff001fed16 = t517;
    *(uint8_t*)0x7fff001fed15 = t518;
    *(uint8_t*)0x7fff001fed14 = t519;
    *(uint8_t*)0x7fff001fed13 = t520;
    *(uint8_t*)0x7fff001fed12 = t521;
    *(uint8_t*)0x7fff001fed11 = t522;
    *(uint64_t*)0x7fff001fed10 = v5263;

    // 0x180889082: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5498;

    // 0x18088909a: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5530;

    // 0x1808890e5: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5624;

    // 0x18088911d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5688;

    // 0x18088912b: mov qword ptr [rbp - 0x110], r13
    *(uint64_t*)0x7fff001fed20 = v5717;

    // 0x180889232: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7043df739f73598d;

    // 0x18088923d: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v6038;

    // 0x180889283: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6117;

    // 0x1808892a7: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6064;

    // 0x1808892d4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6227;

    // 0x1808892db: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6240;

    // 0x18088930e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6306;

    // 0x18088931c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v6323;

    // 0x180889341: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v6354;

    // 0x180889356: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v6381;

    // 0x1808893e0: cmp rdx, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1808893e6: cmp r10, rcx
    *(bytes<0>*)<sym> = v6538;

    // 0x180889428: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180889437: cmp rdi, rax
    *(bytes<0>*)<sym> = v6646;

    // 0x1808894f2: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v6928;

    // 0x180889538: cmp rdi, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v6988;

    // 0x18088954d: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7026;

    // 0x180889575: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v6225;

    // 0x180889617: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v7257;

    // 0x18088961a: mov qword ptr [rdi + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t558;
    *(uint8_t*)0x7fff001fee7e = t559;
    *(uint8_t*)0x7fff001fee7d = t560;
    *(uint8_t*)0x7fff001fee7c = t561;
    *(uint8_t*)0x7fff001fee7b = t562;
    *(uint8_t*)0x7fff001fee7a = t563;
    *(uint8_t*)0x7fff001fee79 = t564;
    *(uint64_t*)0x7fff001fee78 = v6799;

    // 0x18088961e: mov qword ptr [rdi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t565;
    *(uint8_t*)0x7fff001feebe = t566;
    *(uint8_t*)0x7fff001feebd = t567;
    *(uint8_t*)0x7fff001feebc = t568;
    *(uint8_t*)0x7fff001feebb = t569;
    *(uint8_t*)0x7fff001feeba = t570;
    *(uint8_t*)0x7fff001feeb9 = t571;
    *(uint64_t*)0x7fff001feeb8 = v6897;

    // 0x180889622: mov qword ptr [rdi + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t572;
    *(uint8_t*)0x7fff001feec6 = t573;
    *(uint8_t*)0x7fff001feec5 = t574;
    *(uint8_t*)0x7fff001feec4 = t575;
    *(uint8_t*)0x7fff001feec3 = t576;
    *(uint8_t*)0x7fff001feec2 = t577;
    *(uint8_t*)0x7fff001feec1 = t578;
    *(uint64_t*)0x7fff001feec0 = v7160;

    // 0x180889629: mov qword ptr [rdi + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7236;

    // 0x1808896cb: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t579;
    *(uint8_t*)0x7fff001fef0e = t580;
    *(uint8_t*)0x7fff001fef0d = t581;
    *(uint8_t*)0x7fff001fef0c = t582;
    *(uint8_t*)0x7fff001fef0b = t583;
    *(uint8_t*)0x7fff001fef0a = t584;
    *(uint8_t*)0x7fff001fef09 = t585;
    *(uint64_t*)0x7fff001fef08 = v7501;

    // 0x1808897d7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t586;
    *(uint8_t*)0x7fff001fedfe = t587;
    *(uint8_t*)0x7fff001fedfd = t588;
    *(uint8_t*)0x7fff001fedfc = t589;
    *(uint8_t*)0x7fff001fedfb = t590;
    *(uint8_t*)0x7fff001fedfa = t591;
    *(uint8_t*)0x7fff001fedf9 = t592;
    *(uint64_t*)0x7fff001fedf8 = v7742;

    // 0x1808897ef: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7775;

    // 0x180889803: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v7808;

    // 0x180889886: mov qword ptr [rax + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7963;

    // 0x1808898fa: mov qword ptr [rbx + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t600;
    *(uint8_t*)0x7fff001fefbe = t601;
    *(uint8_t*)0x7fff001fefbd = t602;
    *(uint8_t*)0x7fff001fefbc = t603;
    *(uint8_t*)0x7fff001fefbb = t604;
    *(uint8_t*)0x7fff001fefba = t605;
    *(uint8_t*)0x7fff001fefb9 = t606;
    *(uint64_t*)0x7fff001fefb8 = v8078;

    // 0x180889967: mov qword ptr [rbx + 0x190], r11
    *(uint64_t*)0x7fff001fefd0 = v8185;

    // 0x180889999: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v8246;

    // 0x180ee21be: push rbp
    *(uint8_t*)0x7fff001fee37 = t614;
    *(uint8_t*)0x7fff001fee36 = t615;
    *(uint8_t*)0x7fff001fee35 = t616;
    *(uint8_t*)0x7fff001fee34 = t617;
    *(uint8_t*)0x7fff001fee33 = t618;
    *(uint8_t*)0x7fff001fee32 = t619;
    *(uint8_t*)0x7fff001fee31 = t620;
    *(uint64_t*)0x7fff001fee30 = v8377;

    // 0x180ee21ce: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v8404;

    // 0x180ee21f1: cmp rdi, rax
    *(bytes<0>*)<sym> = t621;

    // 0x180ee21fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8438;

    // 0x180ee2215: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8417;

    // 0x180ee2239: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v8419;

    // 0x180ee2250: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8531;

    // 0x180ee2274: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t629;
    *(uint8_t*)0x7fff001fedf6 = t630;
    *(uint8_t*)0x7fff001fedf5 = t631;
    *(uint8_t*)0x7fff001fedf4 = t632;
    *(uint8_t*)0x7fff001fedf3 = t633;
    *(uint8_t*)0x7fff001fedf2 = t634;
    *(uint8_t*)0x7fff001fedf1 = t635;
    *(uint64_t*)0x7fff001fedf0 = v8572;

    // 0x180ee227b: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v8590;

    // 0x180ee2299: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8619;

    // 0x180ee22a3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t636;
    *(uint8_t*)0x7fff001fed6e = t637;
    *(uint8_t*)0x7fff001fed6d = t638;
    *(uint8_t*)0x7fff001fed6c = t639;
    *(uint8_t*)0x7fff001fed6b = t640;
    *(uint8_t*)0x7fff001fed6a = t641;
    *(uint8_t*)0x7fff001fed69 = t642;
    *(uint64_t*)0x7fff001fed68 = v8646;

    // 0x180ee22ae: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v8659;

    // 0x180ee22b6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t650;
    *(uint8_t*)0x7fff001fedde = t651;
    *(uint8_t*)0x7fff001feddd = t652;
    *(uint8_t*)0x7fff001feddc = t653;
    *(uint8_t*)0x7fff001feddb = t654;
    *(uint8_t*)0x7fff001fedda = t655;
    *(uint8_t*)0x7fff001fedd9 = t656;
    *(uint64_t*)0x7fff001fedd8 = v8672;

    // 0x180ee22c1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t657;
    *(uint8_t*)0x7fff001fedee = t658;
    *(uint8_t*)0x7fff001feded = t659;
    *(uint8_t*)0x7fff001fedec = t660;
    *(uint8_t*)0x7fff001fedeb = t661;
    *(uint8_t*)0x7fff001fedea = t662;
    *(uint8_t*)0x7fff001fede9 = t663;
    *(uint64_t*)0x7fff001fede8 = v8685;

    // 0x180ee22cc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v8698;

    // 0x180ee22da: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t671;
    *(uint8_t*)0x7fff001fed1e = t672;
    *(uint8_t*)0x7fff001fed1d = t673;
    *(uint8_t*)0x7fff001fed1c = t674;
    *(uint8_t*)0x7fff001fed1b = t675;
    *(uint8_t*)0x7fff001fed1a = t676;
    *(uint8_t*)0x7fff001fed19 = t677;
    *(uint64_t*)0x7fff001fed18 = v8711;

    // 0x180ee22e8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8724;

    // 0x180ee22f6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t678;
    *(uint8_t*)0x7fff001fed2e = t679;
    *(uint8_t*)0x7fff001fed2d = t680;
    *(uint8_t*)0x7fff001fed2c = t681;
    *(uint8_t*)0x7fff001fed2b = t682;
    *(uint8_t*)0x7fff001fed2a = t683;
    *(uint8_t*)0x7fff001fed29 = t684;
    *(uint64_t*)0x7fff001fed28 = v8737;

    // 0x180ee2304: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8750;

    // 0x180ee2312: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8763;

    // 0x180ee2320: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8776;

    // 0x180ee240e: imul ecx, edx, 0xf373121d
    *(bytes<0>*)<sym> = t685;

    // 0x180ee2414: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t686;

    // 0x180ee241b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t687;
    *(uint8_t*)0x7fff001fedc6 = t688;
    *(uint8_t*)0x7fff001fedc5 = t689;
    *(uint8_t*)0x7fff001fedc4 = t690;
    *(uint8_t*)0x7fff001fedc3 = t691;
    *(uint8_t*)0x7fff001fedc2 = t692;
    *(uint8_t*)0x7fff001fedc1 = t693;
    *(uint64_t*)0x7fff001fedc0 = v9056;

    // 0x180ee2430: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9089;

    // 0x180ee2441: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x2;
    *(uint8_t*)0x7fff001fed4b = 0x46;
    *(uint8_t*)0x7fff001fed4a = 0x92;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v9111;

    // 0x180ee245f: cmp esi, 8
    *(bytes<0>*)<sym> = 0x13375edb;

    // 0x180ee2469: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x13375edb;

    // 0x180ee2476: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x46928756;

    // 0x180ee2483: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x396d78aa;

    // 0x180ee2491: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x396d78aa;

    // 0x180ee24fb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9396;

    // 0x180ee2548: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v9482;

    // 0x180ee2563: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9451;

    // 0x180ee2571: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9532;

    // 0x180ee257a: cmp edi, esi
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x180ee259e: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x180ee2675: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x91;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0xa1;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0x6c;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xa1;
    *(uint64_t*)0x7fff001fed80 = v9681;

    // 0x180ee26d0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x13375edb;

    // 0x180ee26dc: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x396d78aa;

    // 0x180ee2702: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10089;

    // 0x180ee274c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10190;

    // 0x180ee279f: mov eax, r15d
    *(bytes<0>*)<sym> = t701;

    // 0x180ee27a2: xor eax, 0x620f4af7
    *(bytes<0>*)<sym> = t702;

    // 0x180ee27a7: add eax, 0xbd3a60d3
    *(bytes<0>*)<sym> = t703;

    // 0x180ee27b6: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff02b = t704;
    *(uint8_t*)0x7fff001ff02a = t705;
    *(uint8_t*)0x7fff001ff029 = t706;
    *(uint8_t*)0x7fff001ff028 = t707;
    *(uint32_t*)0x7fff001ff028 = v10301;

    // 0x180ee2829: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t708;
    *(uint8_t*)0x7fff001fed66 = t709;
    *(uint8_t*)0x7fff001fed65 = t710;
    *(uint8_t*)0x7fff001fed64 = t711;
    *(uint8_t*)0x7fff001fed63 = t712;
    *(uint8_t*)0x7fff001fed62 = t713;
    *(uint8_t*)0x7fff001fed61 = t714;
    *(uint64_t*)0x7fff001fed60 = v10453;

    // 0x180ee2867: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t715;
    *(uint8_t*)0x7fff001fed3e = t716;
    *(uint8_t*)0x7fff001fed3d = t717;
    *(uint8_t*)0x7fff001fed3c = t718;
    *(uint8_t*)0x7fff001fed3b = t719;
    *(uint8_t*)0x7fff001fed3a = t720;
    *(uint8_t*)0x7fff001fed39 = t721;
    *(uint64_t*)0x7fff001fed38 = v10541;

    // 0x180ee28fc: mov edx, r15d
    *(bytes<0>*)<sym> = t701;

    // 0x180ee28ff: xor edx, 0x4bc332cb
    *(bytes<0>*)<sym> = t722;

    // 0x180ee2905: add edx, 0x94f618f4
    *(bytes<0>*)<sym> = t723;

    // 0x180ee290b: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = t724;
    *(uint8_t*)0x7fff001feda6 = t725;
    *(uint8_t*)0x7fff001feda5 = t726;
    *(uint8_t*)0x7fff001feda4 = t727;
    *(uint32_t*)0x7fff001feda4 = v10728;

    // 0x180ee291e: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t728;
    *(uint8_t*)0x7fff001fed9e = t729;
    *(uint8_t*)0x7fff001fed9d = t730;
    *(uint8_t*)0x7fff001fed9c = t731;
    *(uint8_t*)0x7fff001fed9b = t732;
    *(uint8_t*)0x7fff001fed9a = t733;
    *(uint8_t*)0x7fff001fed99 = t734;
    *(uint64_t*)0x7fff001fed98 = v10746;

    // 0x180ee2935: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t735;
    *(uint8_t*)0x7fff001fedfe = t736;
    *(uint8_t*)0x7fff001fedfd = t737;
    *(uint8_t*)0x7fff001fedfc = t738;
    *(uint8_t*)0x7fff001fedfb = t739;
    *(uint8_t*)0x7fff001fedfa = t740;
    *(uint8_t*)0x7fff001fedf9 = t741;
    *(uint64_t*)0x7fff001fedf8 = v10768;

    // 0x180ee293c: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x77;
    *(uint8_t*)0x7fff001fed36 = 0xed;
    *(uint8_t*)0x7fff001fed35 = 0xf3;
    *(uint8_t*)0x7fff001fed34 = 0xf7;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0xc1;
    *(uint8_t*)0x7fff001fed31 = 0x88;
    *(uint64_t*)0x7fff001fed30 = v10787;

    // 0x180ee2960: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180ee29a0: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ee29d9: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001ff023 = t704;
    *(uint8_t*)0x7fff001ff022 = t705;
    *(uint8_t*)0x7fff001ff021 = t706;
    *(uint8_t*)0x7fff001ff020 = t707;
    *(uint32_t*)0x7fff001ff020 = v10301;

    // 0x180ee29f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x523f5f686828ae63;

    // 0x180ee29fb: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ee2a08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11005;

    // 0x180ee2a33: mov ecx, edx
    *(bytes<0>*)<sym> = t742;

    // 0x180ee2a35: and ecx, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x180ee2a3b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t744;
    *(uint8_t*)0x7fff001fee26 = t745;
    *(uint8_t*)0x7fff001fee25 = t746;
    *(uint8_t*)0x7fff001fee24 = t747;
    *(uint8_t*)0x7fff001fee23 = t748;
    *(uint8_t*)0x7fff001fee22 = t749;
    *(uint8_t*)0x7fff001fee21 = t750;
    *(uint64_t*)0x7fff001fee20 = v11067;

    // 0x180ee2a75: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11138;

    // 0x180ee2a7f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t751;
    *(uint8_t*)0x7fff001fee06 = t752;
    *(uint8_t*)0x7fff001fee05 = t753;
    *(uint8_t*)0x7fff001fee04 = t754;
    *(uint8_t*)0x7fff001fee03 = t748;
    *(uint8_t*)0x7fff001fee02 = t749;
    *(uint8_t*)0x7fff001fee01 = t750;
    *(uint64_t*)0x7fff001fee00 = v11151;

    // 0x180ee2b21: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11345;

    // 0x180ee2b6f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3aa648a1bdffd20f;

    // 0x180ee2ba5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11499;

    // 0x180ee2bea: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t755;
    *(uint8_t*)0x7fff001fed56 = t756;
    *(uint8_t*)0x7fff001fed55 = t757;
    *(uint8_t*)0x7fff001fed54 = t758;
    *(uint8_t*)0x7fff001fed53 = t759;
    *(uint8_t*)0x7fff001fed52 = t760;
    *(uint8_t*)0x7fff001fed51 = t761;
    *(uint64_t*)0x7fff001fed50 = v11607;

    // 0x180ee2c01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t762;
    *(uint8_t*)0x7fff001fed5e = t763;
    *(uint8_t*)0x7fff001fed5d = t764;
    *(uint8_t*)0x7fff001fed5c = t765;
    *(uint8_t*)0x7fff001fed5b = t766;
    *(uint8_t*)0x7fff001fed5a = t767;
    *(uint8_t*)0x7fff001fed59 = t768;
    *(uint64_t*)0x7fff001fed58 = v11630;

    // 0x180ee2c12: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t769;
    *(uint8_t*)0x7fff001fee16 = t770;
    *(uint8_t*)0x7fff001fee15 = t771;
    *(uint8_t*)0x7fff001fee14 = t772;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v11661;

    // 0x180ee2c58: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2c60: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2c7a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2c90: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2cab: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7fff001ff03b = t724;
    *(uint8_t*)0x7fff001ff03a = t725;
    *(uint8_t*)0x7fff001ff039 = t726;
    *(uint8_t*)0x7fff001ff038 = t727;
    *(uint32_t*)0x7fff001ff038 = v10728;

    // 0x180ee2cf9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2d01: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2d2d: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2d98: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t773;
    *(uint8_t*)0x7fff001fede6 = t774;
    *(uint8_t*)0x7fff001fede5 = t775;
    *(uint8_t*)0x7fff001fede4 = t776;
    *(uint8_t*)0x7fff001fede3 = t777;
    *(uint8_t*)0x7fff001fede2 = t778;
    *(uint8_t*)0x7fff001fede1 = t779;
    *(uint64_t*)0x7fff001fede0 = v12276;

    // 0x180ee2e01: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t780;
    *(uint8_t*)0x7fff001fedde = t781;
    *(uint8_t*)0x7fff001feddd = t782;
    *(uint8_t*)0x7fff001feddc = t783;
    *(uint8_t*)0x7fff001feddb = t784;
    *(uint8_t*)0x7fff001fedda = t785;
    *(uint8_t*)0x7fff001fedd9 = t786;
    *(uint64_t*)0x7fff001fedd8 = v12424;

    // 0x180ee2e2d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t787;
    *(uint8_t*)0x7fff001fedee = t788;
    *(uint8_t*)0x7fff001feded = t789;
    *(uint8_t*)0x7fff001fedec = t790;
    *(uint8_t*)0x7fff001fedeb = t791;
    *(uint8_t*)0x7fff001fedea = t792;
    *(uint8_t*)0x7fff001fede9 = t793;
    *(uint64_t*)0x7fff001fede8 = v12474;

    // 0x180ee2e87: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xe66f0000;

    // 0x180ee2e94: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x29;

    // 0x180ee2eb5: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xf2db0000;

    // 0x180ee2ec9: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180ee2ed2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2f12: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x2;

    // 0x180ee2f27: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2f9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t794;
    *(uint8_t*)0x7fff001fedee = t795;
    *(uint8_t*)0x7fff001feded = t796;
    *(uint8_t*)0x7fff001fedec = t797;
    *(uint8_t*)0x7fff001fedeb = t798;
    *(uint8_t*)0x7fff001fedea = t799;
    *(uint8_t*)0x7fff001fede9 = t800;
    *(uint64_t*)0x7fff001fede8 = v13024;

    // 0x180ee30b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t801;
    *(uint8_t*)0x7fff001fee16 = t802;
    *(uint8_t*)0x7fff001fee15 = t803;
    *(uint8_t*)0x7fff001fee14 = t804;
    *(uint8_t*)0x7fff001fee13 = t805;
    *(uint8_t*)0x7fff001fee12 = t806;
    *(uint8_t*)0x7fff001fee11 = t807;
    *(uint64_t*)0x7fff001fee10 = v13378;

    // 0x180ee30be: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t808;
    *(uint8_t*)0x7fff001fee0e = t809;
    *(uint8_t*)0x7fff001fee0d = t810;
    *(uint8_t*)0x7fff001fee0c = t811;
    *(uint8_t*)0x7fff001fee0b = t812;
    *(uint8_t*)0x7fff001fee0a = t813;
    *(uint8_t*)0x7fff001fee09 = t814;
    *(uint64_t*)0x7fff001fee08 = v13400;

    // 0x180ee30e8: movzx edx, dl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x180ee3239: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = t817;
    *(uint8_t*)0x7fff001ff036 = t818;
    *(uint8_t*)0x7fff001ff035 = t819;
    *(uint8_t*)0x7fff001ff034 = t820;
    *(uint8_t*)0x7fff001ff033 = t821;
    *(uint8_t*)0x7fff001ff032 = t822;
    *(uint8_t*)0x7fff001ff031 = t823;
    *(uint64_t*)0x7fff001ff030 = v13795;

    // 0x180ee32ec: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee32f9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffff545aefd58;

    // 0x180ee32ff: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee3310: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t824;
    *(uint8_t*)0x7fff001fee46 = t825;
    *(uint8_t*)0x7fff001fee45 = t826;
    *(uint8_t*)0x7fff001fee44 = t827;
    *(uint8_t*)0x7fff001fee43 = t828;
    *(uint8_t*)0x7fff001fee42 = t829;
    *(uint8_t*)0x7fff001fee41 = t830;
    *(uint64_t*)0x7fff001fee40 = v14056;

    // 0x180ee3318: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t831;
    *(uint8_t*)0x7fff001fee7e = t832;
    *(uint8_t*)0x7fff001fee7d = t833;
    *(uint8_t*)0x7fff001fee7c = t834;
    *(uint8_t*)0x7fff001fee7b = t835;
    *(uint8_t*)0x7fff001fee7a = t836;
    *(uint8_t*)0x7fff001fee79 = t837;
    *(uint64_t*)0x7fff001fee78 = v14069;

    // 0x180ee3321: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t838;
    *(uint8_t*)0x7fff001feebe = t839;
    *(uint8_t*)0x7fff001feebd = t840;
    *(uint8_t*)0x7fff001feebc = t841;
    *(uint8_t*)0x7fff001feebb = t842;
    *(uint8_t*)0x7fff001feeba = t843;
    *(uint8_t*)0x7fff001feeb9 = t844;
    *(uint64_t*)0x7fff001feeb8 = v14082;

    // 0x180ee332a: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t845;
    *(uint8_t*)0x7fff001feec6 = t846;
    *(uint8_t*)0x7fff001feec5 = t847;
    *(uint8_t*)0x7fff001feec4 = t848;
    *(uint8_t*)0x7fff001feec3 = t849;
    *(uint8_t*)0x7fff001feec2 = t850;
    *(uint8_t*)0x7fff001feec1 = t851;
    *(uint64_t*)0x7fff001feec0 = v14095;

    // 0x180ee3332: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t852;
    *(uint8_t*)0x7fff001fef0e = t853;
    *(uint8_t*)0x7fff001fef0d = t854;
    *(uint8_t*)0x7fff001fef0c = t855;
    *(uint8_t*)0x7fff001fef0b = t856;
    *(uint8_t*)0x7fff001fef0a = t857;
    *(uint8_t*)0x7fff001fef09 = t858;
    *(uint64_t*)0x7fff001fef08 = v13274;

    // 0x180ee333a: mov qword ptr [r12 + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t859;
    *(uint8_t*)0x7fff001fef7e = t860;
    *(uint8_t*)0x7fff001fef7d = t861;
    *(uint8_t*)0x7fff001fef7c = t862;
    *(uint8_t*)0x7fff001fef7b = t863;
    *(uint8_t*)0x7fff001fef7a = t864;
    *(uint8_t*)0x7fff001fef79 = t865;
    *(uint64_t*)0x7fff001fef78 = v13324;

    // 0x180ee3346: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t866;
    *(uint8_t*)0x7fff001fefb6 = t867;
    *(uint8_t*)0x7fff001fefb5 = t868;
    *(uint8_t*)0x7fff001fefb4 = t869;
    *(uint8_t*)0x7fff001fefb3 = t870;
    *(uint8_t*)0x7fff001fefb2 = t871;
    *(uint8_t*)0x7fff001fefb1 = t872;
    *(uint64_t*)0x7fff001fefb0 = v14130;

    // 0x180ee334e: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t873;
    *(uint8_t*)0x7fff001fefbe = t874;
    *(uint8_t*)0x7fff001fefbd = t875;
    *(uint8_t*)0x7fff001fefbc = t876;
    *(uint8_t*)0x7fff001fefbb = t877;
    *(uint8_t*)0x7fff001fefba = t878;
    *(uint8_t*)0x7fff001fefb9 = t879;
    *(uint64_t*)0x7fff001fefb8 = v13500;

    // 0x180ee3356: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13775;

    // 0x180ee3361: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13783;

    // 0x180ee3389: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = t880;
    *(uint8_t*)0x7fff001fefd6 = t881;
    *(uint8_t*)0x7fff001fefd5 = t882;
    *(uint8_t*)0x7fff001fefd4 = t883;
    *(uint8_t*)0x7fff001fefd3 = t884;
    *(uint8_t*)0x7fff001fefd2 = t885;
    *(uint8_t*)0x7fff001fefd1 = t886;
    *(uint64_t*)0x7fff001fefd0 = v14220;

    // 0x180ee33dc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v14299;

    // 0x1803a77d5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1803a77da;

    // 0x1803a77e2: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1803a77e5;

    // 0xcaa365cc9d77bf30: add byte ptr [rax], al
    *(uint8_t*)0x3 = t894;
    *(uint8_t*)0x3 = t894;

    // 0xcaa365cc9d77bf32: add byte ptr [rax], al
    *(uint8_t*)0x3 = t895;
    *(uint8_t*)0x3 = t895;

    // 0xcaa365cc9d77bf34: add byte ptr [rax], al
    *(uint8_t*)0x3 = t896;
    *(uint8_t*)0x3 = t896;

    // 0xcaa365cc9d77bf36: add byte ptr [rax], al
    *(uint8_t*)0x3 = t897;
    *(uint8_t*)0x3 = t897;

    // 0xcaa365cc9d77bf38: add byte ptr [rax], al
    *(uint8_t*)0x3 = t898;
    *(uint8_t*)0x3 = t898;

    // 0xcaa365cc9d77bf3a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t899;
    *(uint8_t*)0x3 = t899;

    // 0xcaa365cc9d77bf3c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t900;
    *(uint8_t*)0x3 = t900;

    // 0xcaa365cc9d77bf3e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t901;
    *(uint8_t*)0x3 = t901;

    // 0xcaa365cc9d77bf40: add byte ptr [rax], al
    *(uint8_t*)0x3 = t902;
    *(uint8_t*)0x3 = t902;

    // 0xcaa365cc9d77bf42: add byte ptr [rax], al
    *(uint8_t*)0x3 = t903;
    *(uint8_t*)0x3 = t903;

    // 0xcaa365cc9d77bf44: add byte ptr [rax], al
    *(uint8_t*)0x3 = t904;
    *(uint8_t*)0x3 = t904;

    // 0xcaa365cc9d77bf46: add byte ptr [rax], al
    *(uint8_t*)0x3 = t905;
    *(uint8_t*)0x3 = t905;

    // 0xcaa365cc9d77bf48: add byte ptr [rax], al
    *(uint8_t*)0x3 = t906;
    *(uint8_t*)0x3 = t906;

    // 0xcaa365cc9d77bf4a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t907;
    *(uint8_t*)0x3 = t907;

    // 0xcaa365cc9d77bf4c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t908;
    *(uint8_t*)0x3 = t908;

    // 0xcaa365cc9d77bf4e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t909;
    *(uint8_t*)0x3 = t909;

    // 0xcaa365cc9d77bf50: add byte ptr [rax], al
    *(uint8_t*)0x3 = t910;
    *(uint8_t*)0x3 = t910;

    // 0xcaa365cc9d77bf52: add byte ptr [rax], al
    *(uint8_t*)0x3 = t911;
    *(uint8_t*)0x3 = t911;

    // 0xcaa365cc9d77bf54: add byte ptr [rax], al
    *(uint8_t*)0x3 = t912;
    *(uint8_t*)0x3 = t912;

    // 0xcaa365cc9d77bf56: add byte ptr [rax], al
    *(uint8_t*)0x3 = t913;
    *(uint8_t*)0x3 = t913;

    // 0xcaa365cc9d77bf58: add byte ptr [rax], al
    *(uint8_t*)0x3 = t914;
    *(uint8_t*)0x3 = t914;

    // 0xcaa365cc9d77bf5a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t915;
    *(uint8_t*)0x3 = t915;

    // 0xcaa365cc9d77bf5c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t916;
    *(uint8_t*)0x3 = t916;

    // 0xcaa365cc9d77bf5e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t917;
    *(uint8_t*)0x3 = t917;

    // 0xcaa365cc9d77bf60: add byte ptr [rax], al
    *(uint8_t*)0x3 = t918;
    *(uint8_t*)0x3 = t918;

    // 0xcaa365cc9d77bf62: add byte ptr [rax], al
    *(uint8_t*)0x3 = t919;
    *(uint8_t*)0x3 = t919;

    // 0xcaa365cc9d77bf64: add byte ptr [rax], al
    *(uint8_t*)0x3 = t920;
    *(uint8_t*)0x3 = t920;

    // 0xcaa365cc9d77bf66: add byte ptr [rax], al
    *(uint8_t*)0x3 = t921;
    *(uint8_t*)0x3 = t921;

    // 0xcaa365cc9d77bf68: add byte ptr [rax], al
    *(uint8_t*)0x3 = t922;
    *(uint8_t*)0x3 = t922;

    // 0xcaa365cc9d77bf6a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t923;
    *(uint8_t*)0x3 = t923;

    // 0xcaa365cc9d77bf6c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t924;
    *(uint8_t*)0x3 = t924;

    // 0xcaa365cc9d77bf6e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t925;
    *(uint8_t*)0x3 = t925;

    // 0xcaa365cc9d77bf70: add byte ptr [rax], al
    *(uint8_t*)0x3 = t926;
    *(uint8_t*)0x3 = t926;

    // 0xcaa365cc9d77bf72: add byte ptr [rax], al
    *(uint8_t*)0x3 = t927;
    *(uint8_t*)0x3 = t927;

    // 0xcaa365cc9d77bf74: add byte ptr [rax], al
    *(uint8_t*)0x3 = t928;
    *(uint8_t*)0x3 = t928;

    // 0xcaa365cc9d77bf76: add byte ptr [rax], al
    *(uint8_t*)0x3 = t929;
    *(uint8_t*)0x3 = t929;

    // 0xcaa365cc9d77bf78: add byte ptr [rax], al
    *(uint8_t*)0x3 = t930;
    *(uint8_t*)0x3 = t930;

    // 0xcaa365cc9d77bf7a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t931;
    *(uint8_t*)0x3 = t931;

    // 0xcaa365cc9d77bf7c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t932;
    *(uint8_t*)0x3 = t932;

    // 0xcaa365cc9d77bf7e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t933;
    *(uint8_t*)0x3 = t933;

    // 0xcaa365cc9d77bf80: add byte ptr [rax], al
    *(uint8_t*)0x3 = t934;
    *(uint8_t*)0x3 = t934;
```
