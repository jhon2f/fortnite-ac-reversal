# Devirtualized pseudocode — chain driver_14047c9ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c9ce` |
| seed | `0x5b920faf277431e` |
| insns_emulated | `3249` |
| expected_insns | `3188` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140438ff3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2847 |
| raw mem_writes | 3118 |
| stmts after lifting | 5965 |
| constant-only writes before fold | 4087 |
| constant-only writes after fold  | 4087 |
| byte-stores coalesced | 329 |
| stmts killed by DCE | 3157 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v6332 ^ v6328)
    t2 = (v6334 * v6328)
    t3 = (v6345 >> 0x3c)
    t4 = (v6354 >> 0x20)
    t5 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
    t6 = (v6363 ^ v6341)
    t7 = (v6379 ^ v6377)
    t8 = (v6381 * v6377)
    t9 = (v6392 >> 0x3c)
   t10 = (v6401 >> 0x20)
   t11 = (v6403 >> (zext<64>(extract<7:0>(v6394)) & 0x3f))
   t12 = (v6370 * v6328)
   t13 = (v6410 ^ v6388)
   t14 = (v6421 * v6377)
   t15 = (v6428 ^ v6417)
   t16 = (v6441 ^ v6439)
   t17 = (v6443 * v6439)
   t18 = (v6454 >> 0x3c)
   t19 = (v6463 >> 0x20)
   t20 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
   t21 = (v6479 ^ v6432)
   t22 = (v6472 ^ v6450)
   t23 = (v6488 * v6439)
   t24 = (v6495 ^ v6417)
   t25 = (v6506 ^ v6499)
   t26 = (v6508 | v6481)
   t27 = (v6524 ^ v6522)
   t28 = (v6526 * v6522)
   t29 = (v6537 >> 0x3c)
   t30 = (v6546 >> 0x20)
   t31 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
   t32 = (v6555 ^ v6533)
   t33 = (v6562 * v6522)
   t34 = (v6569 ^ v6417)
   t35 = (v6580 ^ v6573)
   t36 = (v6582 | v6515)
   t37 = concat(0x0, ((v6639 == 1) ? 0x1 : 0x0))
   t38 = (v6663 ^ v6661)
   t39 = (v6665 * v6661)
   t40 = (v6676 >> 0x3c)
   t41 = (v6685 >> 0x20)
   t42 = (v6687 >> (zext<64>(extract<7:0>(v6678)) & 0x3f))
   t43 = (v6694 ^ v6672)
   t44 = (v6701 * v6661)
   t45 = (v6708 ^ v6417)
   t46 = (v6740 + v6732)
   t47 = (v6993 - v6991)
   t48 = concat(extract<63:8>(v6330), 0x1e)
   t49 = (v7030 + v6991)
   t50 = (v7051 - v7044)
   t51 = (v7061 + v7053)
   t52 = (v7073 + v7081)
   t53 = concat(extract<63:8>(v6330), 0x1f)
   t54 = zext<?>(v7177)
   t55 = (v7342 * v7344)
   t56 = (v7344 - v7350)
   t57 = (v7346 - v7350)
   t58 = (v7350 + v7360)
   t59 = (v7364 - v7360)
   t60 = (v7411 - v7413)
   t61 = (v7423 + v7413)
   t62 = zext<?>(v7485)
   t63 = (v7488 - v7486)
   t64 = (v7498 + v7486)
   t65 = (v7735 * v7737)
   t66 = (v7737 - v7743)
   t67 = (v7739 - v7743)
   t68 = (v7743 + v7755)
   t69 = (v7759 - v7755)
   t70 = (v7806 * v7808)
   t71 = (v7837 * v7839)
   t72 = (v7839 - v7845)
   t73 = (v7841 - v7845)
   t74 = (v7845 + v7855)
   t75 = (v7859 - v7855)
   t76 = (v7906 - v7908)
   t77 = (v7918 + v7908)
   t78 = (v7941 - v7943)
   t79 = (v7953 + v7943)
   t80 = (v7976 - v7808)
   t81 = (v7986 + v7808)
   t82 = (v8170 + v6712)
   t83 = (v8208 + v8200)
   t84 = (v11967 ^ v11963)
   t85 = (v11969 * v11963)
   t86 = (v11980 >> 0x3c)
   t87 = (v11989 >> 0x20)
   t88 = (v11991 >> (zext<64>(extract<7:0>(v11982)) & 0x3f))
   t89 = (v11998 ^ v11976)
   t90 = (v12014 ^ v12012)
   t91 = (v12016 * v12012)
   t92 = (v12027 >> 0x3c)
   t93 = (v12036 >> 0x20)
   t94 = (v12038 >> (zext<64>(extract<7:0>(v12029)) & 0x3f))
   t95 = (v12005 * v11963)
   t96 = (v12045 ^ v12023)
   t97 = (v12056 * v12012)
   t98 = (v12063 ^ v12052)
   t99 = (v12076 ^ v12074)
  t100 = (v12078 * v12074)
  t101 = (v12089 >> 0x3c)
  t102 = (v12098 >> 0x20)
  t103 = (v12100 >> (zext<64>(extract<7:0>(v12091)) & 0x3f))
  t104 = (v12114 ^ v12067)
  t105 = (v12107 ^ v12085)
  t106 = (v12123 * v12074)
  t107 = (v12130 ^ v12052)
  t108 = (v12141 ^ v12134)
  t109 = (v12143 | v12116)
  t110 = (v12159 ^ v12157)
  t111 = (v12161 * v12157)
  t112 = (v12172 >> 0x3c)
  t113 = (v12181 >> 0x20)
  t114 = (v12183 >> (zext<64>(extract<7:0>(v12174)) & 0x3f))
  t115 = (v12190 ^ v12168)
  t116 = (v12197 * v12157)
  t117 = (v12204 ^ v12052)
  t118 = (v12215 ^ v12208)
  t119 = (v12217 | v12150)
  t120 = concat(0x0, ((v12274 == 1) ? 0x1 : 0x0))
  t121 = (v12298 ^ v12296)
  t122 = (v12300 * v12296)
  t123 = (v12311 >> 0x3c)
  t124 = (v12320 >> 0x20)
  t125 = (v12322 >> (zext<64>(extract<7:0>(v12313)) & 0x3f))
  t126 = (v12329 ^ v12307)
  t127 = (v12336 * v12296)
  t128 = (v12343 ^ v12052)
  t129 = (v11955 + v12347)
  t130 = (v12375 + v12367)
  t131 = (v12628 - v12626)
  t132 = concat(extract<63:8>(v11965), 0x32)
  t133 = (v12665 + v12626)
  t134 = (v12686 - v12679)
  t135 = (v12696 + v12688)
  t136 = (v12708 + v12716)
  t137 = zext<?>(v12812)
  t138 = (v12977 * v12979)
  t139 = zext<?>(v13120)
  t140 = (v13123 - v13121)
  t141 = (v13133 + v13121)
  t142 = (v13370 * v13372)
  t143 = (v13441 * v13443)
  t144 = (v13472 * v13474)
  t145 = (v13611 - v13443)
  t146 = (v13621 + v13443)
  t147 = (v13805 + v12347)
  t148 = (v13843 + v13835)
  t149 = zext<?>(v14125)
  t150 = zext<?>(v14336)
  t151 = zext<?>(v14397)
  t152 = zext<?>(v14728)
  t153 = zext<?>(v14819)
  t154 = (v18123 & v17952)
  t155 = (v18134 & v17952)
  t156 = (v18121 >> 0x25)
  t157 = zext<?>(v18164)
  t158 = (v18165 << 0x25)
  t159 = (v18173 | v18142)
  t160 = (v18187 * v18180)
  t161 = (v18215 * v18199)
  t162 = (v18243 + v18207)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3106)
  t248 = extract<55:48>(v3106)
  t249 = extract<47:40>(v3106)
  t250 = extract<39:32>(v3106)
  t251 = extract<31:24>(v3106)
  t252 = extract<23:16>(v3106)
  t253 = extract<15:8>(v3106)
  t254 = extract<63:56>(v3119)
  t255 = extract<55:48>(v3119)
  t256 = extract<47:40>(v3119)
  t257 = extract<39:32>(v3119)
  t258 = extract<31:24>(v3119)
  t259 = extract<23:16>(v3119)
  t260 = extract<15:8>(v3119)
  t261 = extract<63:56>(v3145)
  t262 = extract<55:48>(v3145)
  t263 = extract<47:40>(v3145)
  t264 = extract<39:32>(v3145)
  t265 = extract<31:24>(v3145)
  t266 = extract<23:16>(v3145)
  t267 = extract<15:8>(v3145)
  t268 = extract<63:56>(v3158)
  t269 = extract<55:48>(v3158)
  t270 = extract<47:40>(v3158)
  t271 = extract<39:32>(v3158)
  t272 = extract<31:24>(v3158)
  t273 = extract<23:16>(v3158)
  t274 = extract<15:8>(v3158)
  t275 = extract<63:56>(v3184)
  t276 = extract<55:48>(v3184)
  t277 = extract<47:40>(v3184)
  t278 = extract<39:32>(v3184)
  t279 = extract<31:24>(v3184)
  t280 = extract<23:16>(v3184)
  t281 = extract<15:8>(v3184)
  t282 = extract<63:56>(v3210)
  t283 = extract<55:48>(v3210)
  t284 = extract<47:40>(v3210)
  t285 = extract<39:32>(v3210)
  t286 = extract<31:24>(v3210)
  t287 = extract<23:16>(v3210)
  t288 = extract<15:8>(v3210)
  t289 = extract<63:56>(v3223)
  t290 = extract<55:48>(v3223)
  t291 = extract<47:40>(v3223)
  t292 = extract<39:32>(v3223)
  t293 = extract<31:24>(v3223)
  t294 = extract<23:16>(v3223)
  t295 = extract<15:8>(v3223)
  t296 = extract<63:56>(v3236)
  t297 = extract<55:48>(v3236)
  t298 = extract<47:40>(v3236)
  t299 = extract<39:32>(v3236)
  t300 = extract<31:24>(v3236)
  t301 = extract<23:16>(v3236)
  t302 = extract<15:8>(v3236)
  t303 = extract<63:56>(v3249)
  t304 = extract<55:48>(v3249)
  t305 = extract<47:40>(v3249)
  t306 = extract<39:32>(v3249)
  t307 = extract<31:24>(v3249)
  t308 = extract<23:16>(v3249)
  t309 = extract<15:8>(v3249)
  t310 = extract<63:56>(v3262)
  t311 = extract<55:48>(v3262)
  t312 = extract<47:40>(v3262)
  t313 = extract<39:32>(v3262)
  t314 = extract<31:24>(v3262)
  t315 = extract<23:16>(v3262)
  t316 = extract<15:8>(v3262)
  t317 = extract<63:56>(v3275)
  t318 = extract<55:48>(v3275)
  t319 = extract<47:40>(v3275)
  t320 = extract<39:32>(v3275)
  t321 = extract<31:24>(v3275)
  t322 = extract<23:16>(v3275)
  t323 = extract<15:8>(v3275)
  t324 = extract<63:56>(v5252)
  t325 = extract<55:48>(v5252)
  t326 = extract<47:40>(v5252)
  t327 = extract<39:32>(v5252)
  t328 = extract<31:24>(v5252)
  t329 = extract<23:16>(v5252)
  t330 = extract<15:8>(v5252)
  t331 = extract<63:56>(v6712)
  t332 = extract<55:48>(v6712)
  t333 = extract<47:40>(v6712)
  t334 = extract<39:32>(v6712)
  t335 = extract<31:24>(v6712)
  t336 = extract<23:16>(v6712)
  t337 = extract<15:8>(v6712)
  t338 = extract<31:0>(v7170)
  t339 = extract<63:56>(v7034)
  t340 = extract<55:48>(v7034)
  t341 = extract<47:40>(v7034)
  t342 = extract<39:32>(v7034)
  t343 = extract<31:24>(v7034)
  t344 = extract<23:16>(v7034)
  t345 = extract<15:8>(v7034)
  t346 = extract<63:56>(v7096)
  t347 = extract<55:48>(v7096)
  t348 = extract<47:40>(v7096)
  t349 = extract<39:32>(v7096)
  t350 = extract<31:24>(v7096)
  t351 = extract<23:16>(v7096)
  t352 = extract<15:8>(v7096)
  t353 = extract<63:56>(v7392)
  t354 = extract<55:48>(v7392)
  t355 = extract<47:40>(v7392)
  t356 = extract<39:32>(v7392)
  t357 = extract<31:24>(v7392)
  t358 = extract<23:16>(v7392)
  t359 = extract<15:8>(v7392)
  t360 = extract<63:56>(v7427)
  t361 = extract<55:48>(v7427)
  t362 = extract<47:40>(v7427)
  t363 = extract<39:32>(v7427)
  t364 = extract<31:24>(v7427)
  t365 = extract<23:16>(v7427)
  t366 = extract<15:8>(v7427)
  t367 = extract<31:0>(v3236)
  t368 = extract<63:56>(v7502)
  t369 = extract<55:48>(v7502)
  t370 = extract<47:40>(v7502)
  t371 = extract<39:32>(v7502)
  t372 = extract<31:24>(v7502)
  t373 = extract<23:16>(v7502)
  t374 = extract<15:8>(v7502)
  t375 = extract<63:56>(v7787)
  t376 = extract<55:48>(v7787)
  t377 = extract<47:40>(v7787)
  t378 = extract<39:32>(v7787)
  t379 = extract<31:24>(v7787)
  t380 = extract<23:16>(v7787)
  t381 = extract<15:8>(v7787)
  t382 = extract<63:56>(v7818)
  t383 = extract<55:48>(v7818)
  t384 = extract<47:40>(v7818)
  t385 = extract<39:32>(v7818)
  t386 = extract<31:24>(v7818)
  t387 = extract<23:16>(v7818)
  t388 = extract<15:8>(v7818)
  t389 = extract<63:56>(v7887)
  t390 = extract<55:48>(v7887)
  t391 = extract<47:40>(v7887)
  t392 = extract<39:32>(v7887)
  t393 = extract<31:24>(v7887)
  t394 = extract<23:16>(v7887)
  t395 = extract<15:8>(v7887)
  t396 = extract<63:56>(v7922)
  t397 = extract<55:48>(v7922)
  t398 = extract<47:40>(v7922)
  t399 = extract<39:32>(v7922)
  t400 = extract<31:24>(v7922)
  t401 = extract<23:16>(v7922)
  t402 = extract<15:8>(v7922)
  t403 = extract<63:56>(v7957)
  t404 = extract<55:48>(v7957)
  t405 = extract<47:40>(v7957)
  t406 = extract<39:32>(v7957)
  t407 = extract<31:24>(v7957)
  t408 = extract<23:16>(v7957)
  t409 = extract<15:8>(v7957)
  t410 = extract<63:56>(v7990)
  t411 = extract<55:48>(v7990)
  t412 = extract<47:40>(v7990)
  t413 = extract<39:32>(v7990)
  t414 = extract<31:24>(v7990)
  t415 = extract<23:16>(v7990)
  t416 = extract<15:8>(v7990)
  t417 = extract<63:56>(v8400)
  t418 = extract<55:48>(v8400)
  t419 = extract<47:40>(v8400)
  t420 = extract<39:32>(v8400)
  t421 = extract<31:24>(v8400)
  t422 = extract<23:16>(v8400)
  t423 = extract<15:8>(v8400)
  t424 = extract<63:56>(v8741)
  t425 = extract<55:48>(v8741)
  t426 = extract<47:40>(v8741)
  t427 = extract<39:32>(v8741)
  t428 = extract<31:24>(v8741)
  t429 = extract<23:16>(v8741)
  t430 = extract<15:8>(v8741)
  t431 = extract<63:56>(v8754)
  t432 = extract<55:48>(v8754)
  t433 = extract<47:40>(v8754)
  t434 = extract<39:32>(v8754)
  t435 = extract<31:24>(v8754)
  t436 = extract<23:16>(v8754)
  t437 = extract<15:8>(v8754)
  t438 = extract<63:56>(v8780)
  t439 = extract<55:48>(v8780)
  t440 = extract<47:40>(v8780)
  t441 = extract<39:32>(v8780)
  t442 = extract<31:24>(v8780)
  t443 = extract<23:16>(v8780)
  t444 = extract<15:8>(v8780)
  t445 = extract<63:56>(v8793)
  t446 = extract<55:48>(v8793)
  t447 = extract<47:40>(v8793)
  t448 = extract<39:32>(v8793)
  t449 = extract<31:24>(v8793)
  t450 = extract<23:16>(v8793)
  t451 = extract<15:8>(v8793)
  t452 = extract<63:56>(v8819)
  t453 = extract<55:48>(v8819)
  t454 = extract<47:40>(v8819)
  t455 = extract<39:32>(v8819)
  t456 = extract<31:24>(v8819)
  t457 = extract<23:16>(v8819)
  t458 = extract<15:8>(v8819)
  t459 = extract<63:56>(v8845)
  t460 = extract<55:48>(v8845)
  t461 = extract<47:40>(v8845)
  t462 = extract<39:32>(v8845)
  t463 = extract<31:24>(v8845)
  t464 = extract<23:16>(v8845)
  t465 = extract<15:8>(v8845)
  t466 = extract<63:56>(v8858)
  t467 = extract<55:48>(v8858)
  t468 = extract<47:40>(v8858)
  t469 = extract<39:32>(v8858)
  t470 = extract<31:24>(v8858)
  t471 = extract<23:16>(v8858)
  t472 = extract<15:8>(v8858)
  t473 = extract<63:56>(v8871)
  t474 = extract<55:48>(v8871)
  t475 = extract<47:40>(v8871)
  t476 = extract<39:32>(v8871)
  t477 = extract<31:24>(v8871)
  t478 = extract<23:16>(v8871)
  t479 = extract<15:8>(v8871)
  t480 = extract<63:56>(v8884)
  t481 = extract<55:48>(v8884)
  t482 = extract<47:40>(v8884)
  t483 = extract<39:32>(v8884)
  t484 = extract<31:24>(v8884)
  t485 = extract<23:16>(v8884)
  t486 = extract<15:8>(v8884)
  t487 = extract<63:56>(v8897)
  t488 = extract<55:48>(v8897)
  t489 = extract<47:40>(v8897)
  t490 = extract<39:32>(v8897)
  t491 = extract<31:24>(v8897)
  t492 = extract<23:16>(v8897)
  t493 = extract<15:8>(v8897)
  t494 = extract<63:56>(v8910)
  t495 = extract<55:48>(v8910)
  t496 = extract<47:40>(v8910)
  t497 = extract<39:32>(v8910)
  t498 = extract<31:24>(v8910)
  t499 = extract<23:16>(v8910)
  t500 = extract<15:8>(v8910)
  t501 = extract<63:56>(v10887)
  t502 = extract<55:48>(v10887)
  t503 = extract<47:40>(v10887)
  t504 = extract<39:32>(v10887)
  t505 = extract<31:24>(v10887)
  t506 = extract<23:16>(v10887)
  t507 = extract<15:8>(v10887)
  t508 = extract<63:56>(v12347)
  t509 = extract<55:48>(v12347)
  t510 = extract<47:40>(v12347)
  t511 = extract<39:32>(v12347)
  t512 = extract<31:24>(v12347)
  t513 = extract<23:16>(v12347)
  t514 = extract<15:8>(v12347)
  t515 = extract<31:0>(v12805)
  t516 = extract<63:56>(v12669)
  t517 = extract<55:48>(v12669)
  t518 = extract<47:40>(v12669)
  t519 = extract<39:32>(v12669)
  t520 = extract<31:24>(v12669)
  t521 = extract<23:16>(v12669)
  t522 = extract<15:8>(v12669)
  t523 = extract<63:56>(v12731)
  t524 = extract<55:48>(v12731)
  t525 = extract<47:40>(v12731)
  t526 = extract<39:32>(v12731)
  t527 = extract<31:24>(v12731)
  t528 = extract<23:16>(v12731)
  t529 = extract<15:8>(v12731)
  t530 = extract<31:0>(v8871)
  t531 = extract<63:56>(v13137)
  t532 = extract<55:48>(v13137)
  t533 = extract<47:40>(v13137)
  t534 = extract<39:32>(v13137)
  t535 = extract<31:24>(v13137)
  t536 = extract<23:16>(v13137)
  t537 = extract<15:8>(v13137)
  t538 = extract<63:56>(v13453)
  t539 = extract<55:48>(v13453)
  t540 = extract<47:40>(v13453)
  t541 = extract<39:32>(v13453)
  t542 = extract<31:24>(v13453)
  t543 = extract<23:16>(v13453)
  t544 = extract<15:8>(v13453)
  t545 = extract<63:56>(v13625)
  t546 = extract<55:48>(v13625)
  t547 = extract<47:40>(v13625)
  t548 = extract<39:32>(v13625)
  t549 = extract<31:24>(v13625)
  t550 = extract<23:16>(v13625)
  t551 = extract<15:8>(v13625)
  t552 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13634, v13635, v13636, v13637, v13638, v13639, v13640, v13641)
  t553 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v13462, v13463, v13464, v13465, v13466, v13467, v13468, v13469)
  t554 = concat(v13146, v13147, v13148, v13149, v13150, v13151, v13152, v13153, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t555 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12847, v12848, v12849, v12850, v12851, v12852, v12853, v12854)
  t556 = concat(v12836, v12837, v12838, v12839, v12840, v12841, v12842, v12843, v12825, v12826, v12827, v12828, v12829, v12830, v12831, v12832)
  t557 = extract<63:56>(v14035)
  t558 = extract<55:48>(v14035)
  t559 = extract<47:40>(v14035)
  t560 = extract<39:32>(v14035)
  t561 = extract<31:24>(v14035)
  t562 = extract<23:16>(v14035)
  t563 = extract<15:8>(v14035)
  t564 = extract<63:56>(v15585)
  t565 = extract<55:48>(v15585)
  t566 = extract<47:40>(v15585)
  t567 = extract<39:32>(v15585)
  t568 = extract<31:24>(v15585)
  t569 = extract<23:16>(v15585)
  t570 = extract<15:8>(v15585)
  t571 = extract<31:0>(v18149)
  t572 = extract<63:56>(v18247)
  t573 = extract<55:48>(v18247)
  t574 = extract<47:40>(v18247)
  t575 = extract<39:32>(v18247)
  t576 = extract<31:24>(v18247)
  t577 = extract<23:16>(v18247)
  t578 = extract<15:8>(v18247)
  t579 = extract<63:56>(v18935)
  t580 = extract<55:48>(v18935)
  t581 = extract<47:40>(v18935)
  t582 = extract<39:32>(v18935)
  t583 = extract<31:24>(v18935)
  t584 = extract<23:16>(v18935)
  t585 = extract<15:8>(v18935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14168b024: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f7c9ad: mov rbp, rsp
    rbp = v2770;

    // 0x140f7c9b7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140f7c9c3: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140f7c9e2: mov rcx, rdi
    rcx = v2809;

    // 0x140f7c9e5: mov rdx, rdi
    rdx = v2809;

    // 0x140f7caa1: mov r9, r12
    r9 = v2673;

    // 0x140f7caa8: imul rsi, r10
    rsi = v3064;

    // 0x140f7caac: mov r12, r10
    r12 = v3074;

    // 0x140f7cab6: mov r10, qword ptr [r9]
    r10 = v2710;

    // 0x140f7cac0: mov r10, qword ptr [r9 + 8]
    r10 = v2048;

    // 0x140f7cacb: mov r10, qword ptr [r9 + 0x30]
    r10 = v2050;

    // 0x140f7cade: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x140f7cae9: mov r10, qword ptr [r9 + 0x88]
    r10 = v2058;

    // 0x140f7caf7: mov r10, qword ptr [r9 + 0xc0]
    r10 = v2390;

    // 0x140f7cb05: mov r10, qword ptr [r9 + 0xe8]
    r10 = v2051;

    // 0x140f7cb13: mov r10, qword ptr [r9 + 0xf0]
    r10 = v2406;

    // 0x140f7cb21: mov r10, qword ptr [r9 + 0xf8]
    r10 = v2053;

    // 0x140f7cb2f: mov r10, qword ptr [r9 + 0x100]
    r10 = v2055;

    // 0x140f7cb3d: mov r10, qword ptr [r9 + 0x120]
    r10 = v2057;

    // 0x140f7cb4b: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x140f7cb59: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x140f7cb67: mov r10, qword ptr [r9 + 0x170]
    r10 = v2049;

    // 0x140f7cb8c: mov r8, rsi
    r8 = v3325;

    // 0x140f7cbaa: mov rbx, r14
    rbx = v2937;

    // 0x140f7cbbe: mov rax, r10
    rax = v3403;

    // 0x140f7cbc4: imul rax, r12
    rax = v3407;

    // 0x140f7cc05: mov rax, r10
    rax = v3403;

    // 0x140f7cc08: mov r15, r10
    r15 = v3403;

    // 0x140f7cc0e: imul rax, r12
    rax = v3536;

    // 0x140f7cc12: mov r10, r12
    r10 = v3080;

    // 0x140f7cc34: mov r8, rax
    r8 = v3589;

    // 0x140f7cc61: mov rax, r15
    rax = v3534;

    // 0x140f7cc67: imul rax, r12
    rax = v3667;

    // 0x140f7cc8a: mov r8, rax
    r8 = v3718;

    // 0x140f7ccb4: mov rax, r15
    rax = v3534;

    // 0x140f7ccba: imul rax, r12
    rax = v3796;

    // 0x140f7ccda: mov r8, rax
    r8 = v3847;

    // 0x140f7cd00: mov rax, r15
    rax = v3534;

    // 0x140f7cd06: imul rax, r10
    rax = v3914;

    // 0x140f7cd26: mov r9, rax
    r9 = v3965;

    // 0x140f7cd46: mov r8, rbx
    r8 = v3376;

    // 0x140f7cd4f: mov rax, r15
    rax = v3534;

    // 0x140f7cd55: imul rax, r10
    rax = v4034;

    // 0x140f7cda0: mov rsi, r15
    rsi = v3534;

    // 0x140f7cda6: imul rsi, r10
    rsi = v4163;

    // 0x140f7cdb9: mov rax, rcx
    rax = v4203;

    // 0x140f7cde3: imul r15, r10
    r15 = v4274;

    // 0x140f7cdf1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x140f7ce43: mov rax, r8
    rax = v4370;

    // 0x140f7ce46: xor rax, r9
    rax = v4372;

    // 0x140f7ce4d: mov rcx, rax
    rcx = v4383;

    // 0x140f7ce54: mov r10, rax
    r10 = v4383;

    // 0x140f7ce5b: shr r10, cl
    r10 = v4398;

    // 0x140f7ce7c: mov rdx, r8
    rdx = v4370;

    // 0x140f7ce7f: xor rdx, rax
    rdx = v4433;

    // 0x140f7ce86: mov rcx, rdx
    rcx = v4444;

    // 0x140f7ce8d: mov r9, rdx
    r9 = v4444;

    // 0x140f7cea1: mov rdi, r10
    rdi = v4429;

    // 0x140f7cebb: mov rax, r8
    rax = v4370;

    // 0x140f7cec5: xor rax, r10
    rax = v4502;

    // 0x140f7cecc: mov rcx, rax
    rcx = v4524;

    // 0x140f7ced3: mov r9, rax
    r9 = v4524;

    // 0x140f7cefa: or rcx, rdx
    rcx = v4495;

    // 0x140f7cf0a: xor r8, rdx
    r8 = v4607;

    // 0x140f7cf11: mov rcx, r8
    rcx = v4616;

    // 0x140f7cf18: mov r10, r8
    r10 = v4616;

    // 0x140f7cf39: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3385;

    // 0x140f7cf3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3415;

    // 0x140f7cf41: mov rcx, qword ptr [rdx + rcx]
    rcx = v3047;

    // 0x140f7cf4c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3514;

    // 0x140f7cf53: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3544;

    // 0x140f7cf5a: mov rcx, qword ptr [rdx + rcx]
    rcx = v3047;

    // 0x140f7cf65: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3647;

    // 0x140f7cf6c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3675;

    // 0x140f7cf73: mov rcx, qword ptr [rdx + rcx]
    rcx = v3047;

    // 0x140f7cf7e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3776;

    // 0x140f7cf82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3804;

    // 0x140f7cf86: mov rcx, qword ptr [rdx + rcx]
    rcx = v3047;

    // 0x140f7cf8e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3922;

    // 0x140f7cf92: mov rcx, qword ptr [rcx + r12]
    rcx = v3047;

    // 0x140f7cf9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4042;

    // 0x140f7cfa1: mov rcx, qword ptr [rcx + r14]
    rcx = v3047;

    // 0x140f7cfac: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4171;

    // 0x140f7cfb0: mov rcx, qword ptr [rcx + r11]
    rcx = v3047;

    // 0x140f7cfc2: imul rbx, rcx
    rbx = v4414;

    // 0x140f7cfc6: mov rdi, rcx
    rdi = v4790;

    // 0x140f7cfc9: mov r8, qword ptr [rbp - 0x28]
    r8 = v2792;

    // 0x140f7cfea: mov r11, qword ptr [rbp - 0x10]
    r11 = v4319;

    // 0x140f7cff2: mov r10, qword ptr [rcx + rax]
    r10 = v3047;

    // 0x140f7d000: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x140f7d007: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4343;

    // 0x140f7d00b: mov rax, rbx
    rax = v4868;

    // 0x140f7d01e: mov rax, r8
    rax = v4803;

    // 0x140f7d03b: imul rdx, rdi
    rdx = v4882;

    // 0x140f7d074: mov r15, rbx
    r15 = v4868;

    // 0x140f7d077: mov rdx, rbx
    rdx = v4868;

    // 0x140f7d09a: mov r8, rdi
    r8 = v4801;

    // 0x140f7d09d: imul rsi, rdi
    rsi = v4997;

    // 0x140f7d0b1: mov rcx, rbx
    rcx = v4868;

    // 0x140f7d0d4: imul rdi, r8
    rdi = v5058;

    // 0x140f7d0d8: mov r12, r8
    r12 = v5023;

    // 0x140f7d0ed: mov r13, r11
    r13 = v4849;

    // 0x140f7d0fb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3132;

    // 0x140f7d105: mov r9, r10
    r9 = v4855;

    // 0x140f7d108: mov r14, r10
    r14 = v4855;

    // 0x140f7d139: mov r8, r14
    r8 = v5143;

    // 0x140f7d143: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3210;

    // 0x140f7d194: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2805;

    // 0x140f7d1bb: imul rdx, r12
    rdx = v5368;

    // 0x140f7d1f5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3197;

    // 0x140f7d1fc: mov rax, r9
    rax = v5450;

    // 0x140f7d1ff: xor rax, rsi
    rax = v5448;

    // 0x140f7d206: mov rcx, rax
    rcx = v5461;

    // 0x140f7d20d: mov rdx, rax
    rdx = v5461;

    // 0x140f7d224: mov r8, r9
    r8 = v5450;

    // 0x140f7d227: xor r8, rdi
    r8 = v5497;

    // 0x140f7d22e: mov rcx, r8
    rcx = v5508;

    // 0x140f7d235: mov rax, r8
    rax = v5508;

    // 0x140f7d257: mov r8, r9
    r8 = v5450;

    // 0x140f7d25a: mov r10, r9
    r10 = v5450;

    // 0x140f7d25d: xor r8, rdi
    r8 = v5559;

    // 0x140f7d264: mov rcx, r8
    rcx = v5572;

    // 0x140f7d26b: mov r9, r8
    r9 = v5572;

    // 0x140f7d2a3: mov r8, r10
    r8 = v5563;

    // 0x140f7d2a6: xor r8, rdi
    r8 = v5638;

    // 0x140f7d2ad: mov rcx, r8
    rcx = v5649;

    // 0x140f7d2b4: mov r9, r8
    r9 = v5649;

    // 0x140f7d2e8: mov r8, r10
    r8 = v5563;

    // 0x140f7d2eb: xor r8, rdx
    r8 = v5721;

    // 0x140f7d2f2: mov rcx, r8
    rcx = v5732;

    // 0x140f7d2f9: mov r9, r8
    r9 = v5732;

    // 0x140f7d337: mov r10, rdx
    r10 = v5800;

    // 0x140f7d33a: xor r10, r8
    r10 = v5804;

    // 0x140f7d341: mov rcx, r10
    rcx = v5815;

    // 0x140f7d348: mov r9, r10
    r9 = v5815;

    // 0x140f7d369: mov r8, rdx
    r8 = v5800;

    // 0x140f7d36c: xor r8, rdi
    r8 = v5866;

    // 0x140f7d373: mov rcx, r8
    rcx = v5877;

    // 0x140f7d37a: mov rsi, r8
    rsi = v5877;

    // 0x140f7d398: mov r8, rdx
    r8 = v5800;

    // 0x140f7d39b: xor r8, rdi
    r8 = v5924;

    // 0x140f7d3a2: mov rcx, r8
    rcx = v5935;

    // 0x140f7d3a9: mov r10, r8
    r10 = v5935;

    // 0x140f7d3c0: mov r11, rcx
    r11 = v5966;

    // 0x140f7d3e1: mov r10, rcx
    r10 = v6006;

    // 0x140f7d3eb: mov rcx, rbx
    rcx = v5349;

    // 0x140f7d3f6: mov r13, rcx
    r13 = v6026;

    // 0x140f7d402: mov rcx, rax
    rcx = v5851;

    // 0x140f7d408: mov r14, rcx
    r14 = v6065;

    // 0x140f7d419: sub r8, rax
    r8 = v6086;

    // 0x140f7d420: mov rcx, r11
    rcx = v5973;

    // 0x140f7d433: mov r10, rdx
    r10 = v5800;

    // 0x140f7d436: xor r10, rsi
    r10 = v6111;

    // 0x140f7d43d: mov rcx, r10
    rcx = v6122;

    // 0x140f7d444: mov r11, r10
    r11 = v6122;

    // 0x140f7d477: mov rdi, rsi
    rdi = v6193;

    // 0x140f7d488: xor rdx, rsi
    rdx = v6213;

    // 0x140f7d48f: mov rcx, rdx
    rcx = v6222;

    // 0x140f7d496: mov r10, rdx
    r10 = v6222;

    // 0x140f7d4ae: mov r11, r14
    r11 = v6073;

    // 0x140f7d4b1: sub r11, r8
    r11 = v6280;

    // 0x140f7d4c1: add rcx, r11
    rcx = v6292;

    // 0x140f7d4c8: add r8, rcx
    r8 = v6308;

    // 0x140f7d4cb: sub r11, rcx
    r11 = v6282;

    // 0x140f7d4d8: mov r12, qword ptr [rbp - 0x90]
    r12 = v3106;

    // 0x140f7d4df: mov rsi, r12
    rsi = v6330;

    // 0x140f7d4e2: xor rsi, rdx
    rsi = t1;

    // 0x140f7d4e5: imul rsi, rdx
    rsi = t2;

    // 0x140f7d4e9: mov rcx, rsi
    rcx = v6341;

    // 0x140f7d4ec: shr rcx, 0x3c
    rcx = t3;

    // 0x140f7d4f0: mov r9, rsi
    r9 = v6341;

    // 0x140f7d4f3: shr r9, 0x20
    r9 = t4;

    // 0x140f7d4f7: shr r9, cl
    r9 = t5;

    // 0x140f7d4fa: xor r9, rsi
    r9 = t6;

    // 0x140f7d507: mov rbx, r12
    rbx = v6330;

    // 0x140f7d50a: xor rbx, r10
    rbx = t7;

    // 0x140f7d50d: imul rbx, r10
    rbx = t8;

    // 0x140f7d511: mov rcx, rbx
    rcx = v6388;

    // 0x140f7d514: shr rcx, 0x3c
    rcx = t9;

    // 0x140f7d518: mov rsi, rbx
    rsi = v6388;

    // 0x140f7d51b: shr rsi, 0x20
    rsi = t10;

    // 0x140f7d51f: shr rsi, cl
    rsi = t11;

    // 0x140f7d522: imul r9, rdx
    r9 = t12;

    // 0x140f7d526: xor rsi, rbx
    rsi = t13;

    // 0x140f7d529: imul rsi, r10
    rsi = t14;

    // 0x140f7d52d: xor rsi, r9
    rsi = t15;

    // 0x140f7d53a: mov r10, r12
    r10 = v6330;

    // 0x140f7d53d: xor r10, rdx
    r10 = t16;

    // 0x140f7d540: imul r10, rdx
    r10 = t17;

    // 0x140f7d544: mov rcx, r10
    rcx = v6450;

    // 0x140f7d547: shr rcx, 0x3c
    rcx = t18;

    // 0x140f7d54b: mov rbx, r10
    rbx = v6450;

    // 0x140f7d54e: shr rbx, 0x20
    rbx = t19;

    // 0x140f7d552: shr rbx, cl
    rbx = t20;

    // 0x140f7d55f: xor rcx, rsi
    rcx = t21;

    // 0x140f7d562: xor rbx, r10
    rbx = t22;

    // 0x140f7d565: imul rbx, rdx
    rbx = t23;

    // 0x140f7d569: xor rbx, r9
    rbx = t24;

    // 0x140f7d576: xor rdx, rbx
    rdx = t25;

    // 0x140f7d579: or rdx, rcx
    rdx = t26;

    // 0x140f7d586: mov r10, r12
    r10 = v6330;

    // 0x140f7d589: xor r10, rsi
    r10 = t27;

    // 0x140f7d58c: imul r10, rsi
    r10 = t28;

    // 0x140f7d590: mov rcx, r10
    rcx = v6533;

    // 0x140f7d593: shr rcx, 0x3c
    rcx = t29;

    // 0x140f7d597: mov rbx, r10
    rbx = v6533;

    // 0x140f7d59a: shr rbx, 0x20
    rbx = t30;

    // 0x140f7d59e: shr rbx, cl
    rbx = t31;

    // 0x140f7d5a1: xor rbx, r10
    rbx = t32;

    // 0x140f7d5a4: imul rbx, rsi
    rbx = t33;

    // 0x140f7d5a8: xor rbx, r9
    rbx = t34;

    // 0x140f7d5b5: xor rcx, rbx
    rcx = t35;

    // 0x140f7d5bb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2970;

    // 0x140f7d5cc: add r10, r11
    r10 = v6600;

    // 0x140f7d5dc: or rcx, rdx
    rcx = t36;

    // 0x140f7d5df: sete sil
    rsi = t37;

    // 0x140f7d5f3: mov rbx, r12
    rbx = v6330;

    // 0x140f7d5f6: xor rbx, rsi
    rbx = t38;

    // 0x140f7d5f9: imul rbx, rsi
    rbx = t39;

    // 0x140f7d5fd: mov rcx, rbx
    rcx = v6672;

    // 0x140f7d600: shr rcx, 0x3c
    rcx = t40;

    // 0x140f7d604: mov rdx, rbx
    rdx = v6672;

    // 0x140f7d607: shr rdx, 0x20
    rdx = t41;

    // 0x140f7d60b: shr rdx, cl
    rdx = t42;

    // 0x140f7d60e: xor rdx, rbx
    rdx = t43;

    // 0x140f7d611: imul rdx, rsi
    rdx = t44;

    // 0x140f7d615: xor rdx, r9
    rdx = t45;

    // 0x140f7d61f: lea rcx, [r11 + rdx]
    rcx = v6712;

    // 0x140f7d623: sub rcx, r10
    rcx = v6730;

    // 0x140f7d630: add r13, rcx
    r13 = t46;

    // 0x140f7d637: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3093;

    // 0x140f7d63e: add rcx, rax
    rcx = v6754;

    // 0x140f7d645: lea rbx, [r8 + rcx]
    rbx = v6756;

    // 0x140f7d64d: add rbx, rcx
    rbx = v6775;

    // 0x140f7d650: sub r11, rcx
    r11 = v6320;

    // 0x140f7d65d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4370;

    // 0x140f7d664: xor rdx, rsi
    rdx = v6795;

    // 0x140f7d66b: mov rcx, rdx
    rcx = v6806;

    // 0x140f7d672: mov r14, rdx
    r14 = v6806;

    // 0x140f7d686: add rcx, r11
    rcx = v6835;

    // 0x140f7d694: sub r14, rax
    r14 = v6856;

    // 0x140f7d697: mov rax, r14
    rax = v6863;

    // 0x140f7d69a: sub rax, r8
    rax = v6871;

    // 0x140f7d69d: sub rax, r10
    rax = v6873;

    // 0x140f7d6a0: sub rax, r13
    rax = v6881;

    // 0x140f7d6a3: mov r9, qword ptr [rbp - 0x100]
    r9 = v5023;

    // 0x140f7d6aa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4319;

    // 0x140f7d6b3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x140f7d6c2: mov r13, rdx
    r13 = v6919;

    // 0x140f7d6c9: add rbx, rcx
    rbx = v6779;

    // 0x140f7d6cc: sub rax, rcx
    rax = v6889;

    // 0x140f7d6e0: add rcx, rbx
    rcx = v6938;

    // 0x140f7d6e3: mov r10, rcx
    r10 = v6968;

    // 0x140f7d6ea: mov r11, qword ptr [rbp - 0x18]
    r11 = v3132;

    // 0x140f7d6f1: mov rcx, r12
    rcx = v6330;

    // 0x140f7d6f4: sub rcx, rax
    rcx = t47;

    // 0x140f7d6fa: mov r12b, byte ptr [rbp - 1]
    r12 = t48;

    // 0x140f7d707: or rbx, r9
    rbx = v7016;

    // 0x140f7d70a: imul rcx, rbx
    rcx = v6995;

    // 0x140f7d70e: add rcx, rax
    rcx = t49;

    // 0x140f7d71e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3119;

    // 0x140f7d725: sub rax, rsi
    rax = t50;

    // 0x140f7d732: add r8, rax
    r8 = t51;

    // 0x140f7d742: imul r8, rbx
    r8 = v7063;

    // 0x140f7d74d: add rax, r8
    rax = t52;

    // 0x140f7d757: mov r8, qword ptr [rbp - 0x110]
    r8 = v4743;

    // 0x140f7d765: mov r11, qword ptr [rbp - 0x48]
    r11 = v6643;

    // 0x140f7d769: or r11, qword ptr [rbp - 0x38]
    r11 = v6610;

    // 0x140f7d774: or r11, r13
    r11 = v6925;

    // 0x140f7d777: mov rsi, r9
    rsi = v6901;

    // 0x140f7d77a: or rsi, r11
    rsi = v7152;

    // 0x140f7d780: or r12b, dl
    r12 = t53;

    // 0x140f7d783: mov r13d, r12d
    r13 = t54;

    // 0x140f7d78d: mov r12, qword ptr [rbp - 0x120]
    r12 = v3072;

    // 0x140f7d7a6: mov r15, qword ptr [rbp - 0x20]
    r15 = v6045;

    // 0x140f7d7aa: or r15, qword ptr [rbp - 0x40]
    r15 = v6193;

    // 0x140f7d7b2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2792;

    // 0x140f7d7d6: add rax, rcx
    rax = v7252;

    // 0x140f7d7e3: mov r13, rsi
    r13 = v7161;

    // 0x140f7d7ea: or r13, rcx
    r13 = v7290;

    // 0x140f7d7ed: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7113;

    // 0x140f7d7f1: imul rdx, r13
    rdx = v7299;

    // 0x140f7d7fd: or r11, rcx
    r11 = v7290;

    // 0x140f7d80e: mov r10, qword ptr [rbp - 0x128]
    r10 = v3145;

    // 0x140f7d815: imul rcx, r10
    rcx = t55;

    // 0x140f7d819: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4773;

    // 0x140f7d81d: sub r10, rdx
    r10 = t56;

    // 0x140f7d820: imul r10, r11
    r10 = v7352;

    // 0x140f7d824: sub rcx, rdx
    rcx = t57;

    // 0x140f7d827: add rdx, r10
    rdx = t58;

    // 0x140f7d82a: sub rcx, r10
    rcx = t59;

    // 0x140f7d831: add rcx, rdx
    rcx = v7372;

    // 0x140f7d839: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3158;

    // 0x140f7d840: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4728;

    // 0x140f7d844: sub rcx, rdx
    rcx = t60;

    // 0x140f7d847: imul rcx, r13
    rcx = v7415;

    // 0x140f7d84b: add rcx, rdx
    rcx = t61;

    // 0x140f7d872: add rdx, rcx
    rdx = v7448;

    // 0x140f7d875: add rax, rdx
    rax = v7458;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    rax = t62;

    // 0x140f7d886: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3184;

    // 0x140f7d88d: sub rcx, rax
    rcx = t63;

    // 0x140f7d890: imul rcx, rbx
    rcx = v7490;

    // 0x140f7d894: add rcx, rax
    rcx = t64;

    // 0x140f7d89f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6065;

    // 0x140f7d8bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7226;

    // 0x140f7d8e9: mov rax, rcx
    rax = v7549;

    // 0x140f7d8f6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3197;

    // 0x140f7d913: add r10, rdx
    r10 = v7592;

    // 0x140f7d93a: add rax, rdx
    rax = v7616;

    // 0x140f7d93d: add rcx, rdx
    rcx = v7616;

    // 0x140f7d940: mov rdx, rax
    rdx = v7632;

    // 0x140f7d943: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7134;

    // 0x140f7d94e: sub rcx, rdx
    rcx = v7640;

    // 0x140f7d951: add rcx, qword ptr [rbp - 0x88]
    rcx = v5318;

    // 0x140f7d958: add r10, rdx
    r10 = v7652;

    // 0x140f7d95b: sub rax, rdx
    rax = v7632;

    // 0x140f7d95e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6919;

    // 0x140f7d966: add r10, rcx
    r10 = v7690;

    // 0x140f7d969: sub rax, rcx
    rax = v7680;

    // 0x140f7d96c: mov r11, r9
    r11 = v6901;

    // 0x140f7d973: add rax, r10
    rax = v7694;

    // 0x140f7d988: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3210;

    // 0x140f7d98f: imul rax, rcx
    rax = t65;

    // 0x140f7d993: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4758;

    // 0x140f7d99a: sub rcx, rdx
    rcx = t66;

    // 0x140f7d99d: mov r9, qword ptr [rbp - 0x18]
    r9 = v7324;

    // 0x140f7d9a1: imul rcx, r9
    rcx = v7745;

    // 0x140f7d9a5: sub rax, rdx
    rax = t67;

    // 0x140f7d9a8: add rdx, rcx
    rdx = t68;

    // 0x140f7d9ab: sub rax, rcx
    rax = t69;

    // 0x140f7d9b2: add rax, rdx
    rax = v7767;

    // 0x140f7d9c7: mov r10, qword ptr [rbp - 0x140]
    r10 = v3223;

    // 0x140f7d9ce: imul rax, r10
    rax = t70;

    // 0x140f7d9d6: add rax, r10
    rax = v7808;

    // 0x140f7d9eb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3236;

    // 0x140f7d9f2: imul rax, rcx
    rax = t71;

    // 0x140f7d9f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4694;

    // 0x140f7d9fd: sub rcx, rdx
    rcx = t72;

    // 0x140f7da00: imul rcx, r9
    rcx = v7847;

    // 0x140f7da04: sub rax, rdx
    rax = t73;

    // 0x140f7da07: add rdx, rcx
    rdx = t74;

    // 0x140f7da0a: sub rax, rcx
    rax = t75;

    // 0x140f7da11: add rax, rdx
    rax = v7867;

    // 0x140f7da1c: mov rax, qword ptr [rbp - 0x148]
    rax = v3249;

    // 0x140f7da23: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4677;

    // 0x140f7da2a: sub rax, rcx
    rax = t76;

    // 0x140f7da2d: imul rax, r13
    rax = v7910;

    // 0x140f7da31: add rax, rcx
    rax = t77;

    // 0x140f7da3c: mov rax, qword ptr [rbp - 0x150]
    rax = v3262;

    // 0x140f7da43: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4711;

    // 0x140f7da4a: sub rax, rcx
    rax = t78;

    // 0x140f7da4d: imul rax, r13
    rax = v7945;

    // 0x140f7da51: add rax, rcx
    rax = t79;

    // 0x140f7da5c: mov rax, qword ptr [rbp - 0x158]
    rax = v3275;

    // 0x140f7da63: sub rax, r10
    rax = t80;

    // 0x140f7da66: imul rax, qword ptr [rbp - 0x90]
    rax = v7978;

    // 0x140f7da6e: add rax, r10
    rax = t81;

    // 0x140f7da83: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x140f7da8d: sub rax, r15
    rax = v8020;

    // 0x140f7daa1: mov r10, rdi
    r10 = v7650;

    // 0x140f7daa4: sub r14, r15
    r14 = v6863;

    // 0x140f7daa7: sub r14, rcx
    r14 = v8052;

    // 0x140f7dab7: add r15, qword ptr [rbp - 0x58]
    r15 = v6756;

    // 0x140f7dabb: add r15, rcx
    r15 = v8078;

    // 0x140f7dacf: add rcx, rax
    rcx = v8096;

    // 0x140f7dafa: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3171;

    // 0x140f7db01: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3093;

    // 0x140f7db0b: add rcx, rdx
    rcx = v8154;

    // 0x140f7db23: add rdx, qword ptr [rbp - 0xf8]
    rdx = t82;

    // 0x140f7db2a: sub rdx, r8
    rdx = v8192;

    // 0x140f7db37: add rdi, rdx
    rdi = t83;

    // 0x140f7db3f: add r8, rax
    r8 = v8129;

    // 0x140f7db4f: add rax, rdi
    rax = v8232;

    // 0x140f7db80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7571;

    // 0x140f7db84: add rax, rdi
    rax = v8282;

    // 0x140f7db8b: sub rdi, rax
    rdi = v8284;

    // 0x140f7db98: add rcx, rdi
    rcx = v8306;

    // 0x140f7db9f: sub rdi, rcx
    rdi = v8298;

    // 0x140f7dba2: mov r8, rdi
    r8 = v8320;

    // 0x140f7dbaf: add rdi, r8
    rdi = v8330;

    // 0x140f7dbb6: add rsi, r9
    rsi = v8150;

    // 0x140f7dbb9: add rsi, rax
    rsi = v8344;

    // 0x140f7dbbc: add rsi, rcx
    rsi = v8352;

    // 0x140f7dbbf: add rsi, rdi
    rsi = v8360;

    // 0x140f7dbd0: pop rbp
    rbp = v2057;

    // 0x140f7c9ad: mov rbp, rsp
    rbp = v8405;

    // 0x140f7c9b7: mov rax, qword ptr [r12 + 0xa8]
    rax = v7466;

    // 0x140f7c9c3: mov r8, qword ptr [r12 + 0x198]
    r8 = v8108;

    // 0x140f7c9e2: mov rcx, rdi
    rcx = v8444;

    // 0x140f7c9e5: mov rdx, rdi
    rdx = v8444;

    // 0x140f7ca33: or rax, rsi
    rax = v8574;

    // 0x140f7caa1: mov r9, r12
    r9 = v7187;

    // 0x140f7caac: mov r12, r10
    r12 = v8709;

    // 0x140f7cab6: mov r10, qword ptr [r9]
    r10 = v6976;

    // 0x140f7cac0: mov r10, qword ptr [r9 + 8]
    r10 = v7034;

    // 0x140f7cacb: mov r10, qword ptr [r9 + 0x30]
    r10 = v7096;

    // 0x140f7cad6: mov r10, qword ptr [r9 + 0x48]
    r10 = v7305;

    // 0x140f7cade: mov r10, qword ptr [r9 + 0x50]
    r10 = v7392;

    // 0x140f7cae9: mov r10, qword ptr [r9 + 0x88]
    r10 = v7427;

    // 0x140f7caf7: mov r10, qword ptr [r9 + 0xc0]
    r10 = v2390;

    // 0x140f7cb05: mov r10, qword ptr [r9 + 0xe8]
    r10 = v7502;

    // 0x140f7cb13: mov r10, qword ptr [r9 + 0xf0]
    r10 = v7716;

    // 0x140f7cb21: mov r10, qword ptr [r9 + 0xf8]
    r10 = v7787;

    // 0x140f7cb2f: mov r10, qword ptr [r9 + 0x100]
    r10 = v7818;

    // 0x140f7cb3d: mov r10, qword ptr [r9 + 0x120]
    r10 = v7887;

    // 0x140f7cb4b: mov r10, qword ptr [r9 + 0x150]
    r10 = v7922;

    // 0x140f7cb59: mov r10, qword ptr [r9 + 0x158]
    r10 = v7957;

    // 0x140f7cb67: mov r10, qword ptr [r9 + 0x170]
    r10 = v7990;

    // 0x140f7cb8c: mov r8, rsi
    r8 = v8960;

    // 0x140f7cbaa: mov rbx, r14
    rbx = v8572;

    // 0x140f7cbb0: or r9, rax
    r9 = v9013;

    // 0x140f7cbbe: mov rax, r10
    rax = v9038;

    // 0x140f7cbfb: or r8, rax
    r8 = v9142;

    // 0x140f7cc05: mov rax, r10
    rax = v9038;

    // 0x140f7cc08: mov r15, r10
    r15 = v9038;

    // 0x140f7cc12: mov r10, r12
    r10 = v8715;

    // 0x140f7cc34: mov r8, rax
    r8 = v9224;

    // 0x140f7cc57: or r9, rax
    r9 = v9275;

    // 0x140f7cc61: mov rax, r15
    rax = v9169;

    // 0x140f7cc8a: mov r8, rax
    r8 = v9353;

    // 0x140f7ccad: or r9, rax
    r9 = v9404;

    // 0x140f7ccb4: mov rax, r15
    rax = v9169;

    // 0x140f7ccda: mov r8, rax
    r8 = v9482;

    // 0x140f7ccfd: or r12, rax
    r12 = v9533;

    // 0x140f7cd00: mov rax, r15
    rax = v9169;

    // 0x140f7cd26: mov r9, rax
    r9 = v9600;

    // 0x140f7cd46: mov r8, rbx
    r8 = v9011;

    // 0x140f7cd4c: or r14, rax
    r14 = v9653;

    // 0x140f7cd4f: mov rax, r15
    rax = v9169;

    // 0x140f7cd91: or r11, rax
    r11 = v9771;

    // 0x140f7cda0: mov rsi, r15
    rsi = v9169;

    // 0x140f7cdb9: mov rax, rcx
    rax = v9838;

    // 0x140f7cddd: or r13, rax
    r13 = v9886;

    // 0x140f7cdf1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8440;

    // 0x140f7ce43: mov rax, r8
    rax = v10005;

    // 0x140f7ce46: xor rax, r9
    rax = v10007;

    // 0x140f7ce4d: mov rcx, rax
    rcx = v10018;

    // 0x140f7ce54: mov r10, rax
    r10 = v10018;

    // 0x140f7ce5b: shr r10, cl
    r10 = v10033;

    // 0x140f7ce7c: mov rdx, r8
    rdx = v10005;

    // 0x140f7ce7f: xor rdx, rax
    rdx = v10068;

    // 0x140f7ce86: mov rcx, rdx
    rcx = v10079;

    // 0x140f7ce8d: mov r9, rdx
    r9 = v10079;

    // 0x140f7cea1: mov rdi, r10
    rdi = v10064;

    // 0x140f7cebb: mov rax, r8
    rax = v10005;

    // 0x140f7cec5: xor rax, r10
    rax = v10137;

    // 0x140f7cecc: mov rcx, rax
    rcx = v10159;

    // 0x140f7ced3: mov r9, rax
    r9 = v10159;

    // 0x140f7cefa: or rcx, rdx
    rcx = v10130;

    // 0x140f7cf0a: xor r8, rdx
    r8 = v10242;

    // 0x140f7cf11: mov rcx, r8
    rcx = v10251;

    // 0x140f7cf18: mov r10, r8
    r10 = v10251;

    // 0x140f7cf39: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9020;

    // 0x140f7cf3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9050;

    // 0x140f7cf4c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9149;

    // 0x140f7cf53: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9179;

    // 0x140f7cf65: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9282;

    // 0x140f7cf6c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9310;

    // 0x140f7cf7e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9411;

    // 0x140f7cf82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9439;

    // 0x140f7cf8e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9557;

    // 0x140f7cf9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9677;

    // 0x140f7cfac: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9806;

    // 0x140f7cfc2: imul rbx, rcx
    rbx = v10049;

    // 0x140f7cfc6: mov rdi, rcx
    rdi = v10425;

    // 0x140f7cfc9: mov r8, qword ptr [rbp - 0x28]
    r8 = v8427;

    // 0x140f7cfd6: lea rax, [r15 + r13]
    rax = v9902;

    // 0x140f7cfda: sub rsi, r15
    rsi = v10456;

    // 0x140f7cfea: mov r11, qword ptr [rbp - 0x10]
    r11 = v9954;

    // 0x140f7d000: mov r9, qword ptr [rbp - 0x30]
    r9 = v8440;

    // 0x140f7d007: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9978;

    // 0x140f7d00b: mov rax, rbx
    rax = v10503;

    // 0x140f7d01e: mov rax, r8
    rax = v10438;

    // 0x140f7d03b: imul rdx, rdi
    rdx = v10517;

    // 0x140f7d074: mov r15, rbx
    r15 = v10503;

    // 0x140f7d077: mov rdx, rbx
    rdx = v10503;

    // 0x140f7d09a: mov r8, rdi
    r8 = v10436;

    // 0x140f7d09d: imul rsi, rdi
    rsi = v10632;

    // 0x140f7d0b1: mov rcx, rbx
    rcx = v10503;

    // 0x140f7d0d4: imul rdi, r8
    rdi = v10693;

    // 0x140f7d0d8: mov r12, r8
    r12 = v10658;

    // 0x140f7d0ed: mov r13, r11
    r13 = v10484;

    // 0x140f7d0fb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8767;

    // 0x140f7d105: mov r9, r10
    r9 = v10490;

    // 0x140f7d108: mov r14, r10
    r14 = v10490;

    // 0x140f7d136: or rsi, r9
    rsi = v10769;

    // 0x140f7d139: mov r8, r14
    r8 = v10778;

    // 0x140f7d143: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8845;

    // 0x140f7d17c: or r8, rdx
    r8 = v10937;

    // 0x140f7d194: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8440;

    // 0x140f7d1bb: imul rdx, r12
    rdx = v11003;

    // 0x140f7d1f5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8832;

    // 0x140f7d1fc: mov rax, r9
    rax = v11085;

    // 0x140f7d1ff: xor rax, rsi
    rax = v11083;

    // 0x140f7d206: mov rcx, rax
    rcx = v11096;

    // 0x140f7d20d: mov rdx, rax
    rdx = v11096;

    // 0x140f7d224: mov r8, r9
    r8 = v11085;

    // 0x140f7d227: xor r8, rdi
    r8 = v11132;

    // 0x140f7d22e: mov rcx, r8
    rcx = v11143;

    // 0x140f7d235: mov rax, r8
    rax = v11143;

    // 0x140f7d257: mov r8, r9
    r8 = v11085;

    // 0x140f7d25a: mov r10, r9
    r10 = v11085;

    // 0x140f7d25d: xor r8, rdi
    r8 = v11194;

    // 0x140f7d264: mov rcx, r8
    rcx = v11207;

    // 0x140f7d26b: mov r9, r8
    r9 = v11207;

    // 0x140f7d2a3: mov r8, r10
    r8 = v11198;

    // 0x140f7d2a6: xor r8, rdi
    r8 = v11273;

    // 0x140f7d2ad: mov rcx, r8
    rcx = v11284;

    // 0x140f7d2b4: mov r9, r8
    r9 = v11284;

    // 0x140f7d2e8: mov r8, r10
    r8 = v11198;

    // 0x140f7d2eb: xor r8, rdx
    r8 = v11356;

    // 0x140f7d2f2: mov rcx, r8
    rcx = v11367;

    // 0x140f7d2f9: mov r9, r8
    r9 = v11367;

    // 0x140f7d337: mov r10, rdx
    r10 = v11435;

    // 0x140f7d33a: xor r10, r8
    r10 = v11439;

    // 0x140f7d341: mov rcx, r10
    rcx = v11450;

    // 0x140f7d348: mov r9, r10
    r9 = v11450;

    // 0x140f7d369: mov r8, rdx
    r8 = v11435;

    // 0x140f7d36c: xor r8, rdi
    r8 = v11501;

    // 0x140f7d373: mov rcx, r8
    rcx = v11512;

    // 0x140f7d37a: mov rsi, r8
    rsi = v11512;

    // 0x140f7d398: mov r8, rdx
    r8 = v11435;

    // 0x140f7d39b: xor r8, rdi
    r8 = v11559;

    // 0x140f7d3a2: mov rcx, r8
    rcx = v11570;

    // 0x140f7d3a9: mov r10, r8
    r10 = v11570;

    // 0x140f7d3c0: mov r11, rcx
    r11 = v11601;

    // 0x140f7d3e1: mov r10, rcx
    r10 = v11641;

    // 0x140f7d3eb: mov rcx, rbx
    rcx = v10984;

    // 0x140f7d3f6: mov r13, rcx
    r13 = v11661;

    // 0x140f7d402: mov rcx, rax
    rcx = v11486;

    // 0x140f7d408: mov r14, rcx
    r14 = v11700;

    // 0x140f7d419: sub r8, rax
    r8 = v11721;

    // 0x140f7d41c: imul r8, rsi
    r8 = v11723;

    // 0x140f7d420: mov rcx, r11
    rcx = v11608;

    // 0x140f7d433: mov r10, rdx
    r10 = v11435;

    // 0x140f7d436: xor r10, rsi
    r10 = v11746;

    // 0x140f7d43d: mov rcx, r10
    rcx = v11757;

    // 0x140f7d444: mov r11, r10
    r11 = v11757;

    // 0x140f7d477: mov rdi, rsi
    rdi = v11828;

    // 0x140f7d488: xor rdx, rsi
    rdx = v11848;

    // 0x140f7d48f: mov rcx, rdx
    rcx = v11857;

    // 0x140f7d496: mov r10, rdx
    r10 = v11857;

    // 0x140f7d4ae: mov r11, r14
    r11 = v11708;

    // 0x140f7d4c8: add r8, rcx
    r8 = v11731;

    // 0x140f7d4cb: sub r11, rcx
    r11 = v11917;

    // 0x140f7d4d8: mov r12, qword ptr [rbp - 0x90]
    r12 = v8741;

    // 0x140f7d4df: mov rsi, r12
    rsi = v11965;

    // 0x140f7d4e2: xor rsi, rdx
    rsi = t84;

    // 0x140f7d4e5: imul rsi, rdx
    rsi = t85;

    // 0x140f7d4e9: mov rcx, rsi
    rcx = v11976;

    // 0x140f7d4ec: shr rcx, 0x3c
    rcx = t86;

    // 0x140f7d4f0: mov r9, rsi
    r9 = v11976;

    // 0x140f7d4f3: shr r9, 0x20
    r9 = t87;

    // 0x140f7d4f7: shr r9, cl
    r9 = t88;

    // 0x140f7d4fa: xor r9, rsi
    r9 = t89;

    // 0x140f7d507: mov rbx, r12
    rbx = v11965;

    // 0x140f7d50a: xor rbx, r10
    rbx = t90;

    // 0x140f7d50d: imul rbx, r10
    rbx = t91;

    // 0x140f7d511: mov rcx, rbx
    rcx = v12023;

    // 0x140f7d514: shr rcx, 0x3c
    rcx = t92;

    // 0x140f7d518: mov rsi, rbx
    rsi = v12023;

    // 0x140f7d51b: shr rsi, 0x20
    rsi = t93;

    // 0x140f7d51f: shr rsi, cl
    rsi = t94;

    // 0x140f7d522: imul r9, rdx
    r9 = t95;

    // 0x140f7d526: xor rsi, rbx
    rsi = t96;

    // 0x140f7d529: imul rsi, r10
    rsi = t97;

    // 0x140f7d52d: xor rsi, r9
    rsi = t98;

    // 0x140f7d53a: mov r10, r12
    r10 = v11965;

    // 0x140f7d53d: xor r10, rdx
    r10 = t99;

    // 0x140f7d540: imul r10, rdx
    r10 = t100;

    // 0x140f7d544: mov rcx, r10
    rcx = v12085;

    // 0x140f7d547: shr rcx, 0x3c
    rcx = t101;

    // 0x140f7d54b: mov rbx, r10
    rbx = v12085;

    // 0x140f7d54e: shr rbx, 0x20
    rbx = t102;

    // 0x140f7d552: shr rbx, cl
    rbx = t103;

    // 0x140f7d55f: xor rcx, rsi
    rcx = t104;

    // 0x140f7d562: xor rbx, r10
    rbx = t105;

    // 0x140f7d565: imul rbx, rdx
    rbx = t106;

    // 0x140f7d569: xor rbx, r9
    rbx = t107;

    // 0x140f7d576: xor rdx, rbx
    rdx = t108;

    // 0x140f7d579: or rdx, rcx
    rdx = t109;

    // 0x140f7d586: mov r10, r12
    r10 = v11965;

    // 0x140f7d589: xor r10, rsi
    r10 = t110;

    // 0x140f7d58c: imul r10, rsi
    r10 = t111;

    // 0x140f7d590: mov rcx, r10
    rcx = v12168;

    // 0x140f7d593: shr rcx, 0x3c
    rcx = t112;

    // 0x140f7d597: mov rbx, r10
    rbx = v12168;

    // 0x140f7d59a: shr rbx, 0x20
    rbx = t113;

    // 0x140f7d59e: shr rbx, cl
    rbx = t114;

    // 0x140f7d5a1: xor rbx, r10
    rbx = t115;

    // 0x140f7d5a4: imul rbx, rsi
    rbx = t116;

    // 0x140f7d5a8: xor rbx, r9
    rbx = t117;

    // 0x140f7d5b5: xor rcx, rbx
    rcx = t118;

    // 0x140f7d5bb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8605;

    // 0x140f7d5dc: or rcx, rdx
    rcx = t119;

    // 0x140f7d5df: sete sil
    rsi = t120;

    // 0x140f7d5f3: mov rbx, r12
    rbx = v11965;

    // 0x140f7d5f6: xor rbx, rsi
    rbx = t121;

    // 0x140f7d5f9: imul rbx, rsi
    rbx = t122;

    // 0x140f7d5fd: mov rcx, rbx
    rcx = v12307;

    // 0x140f7d600: shr rcx, 0x3c
    rcx = t123;

    // 0x140f7d604: mov rdx, rbx
    rdx = v12307;

    // 0x140f7d607: shr rdx, 0x20
    rdx = t124;

    // 0x140f7d60b: shr rdx, cl
    rdx = t125;

    // 0x140f7d60e: xor rdx, rbx
    rdx = t126;

    // 0x140f7d611: imul rdx, rsi
    rdx = t127;

    // 0x140f7d615: xor rdx, r9
    rdx = t128;

    // 0x140f7d61f: lea rcx, [r11 + rdx]
    rcx = t129;

    // 0x140f7d623: sub rcx, r10
    rcx = v12365;

    // 0x140f7d630: add r13, rcx
    r13 = t130;

    // 0x140f7d637: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8728;

    // 0x140f7d63e: add rcx, rax
    rcx = v12389;

    // 0x140f7d64d: add rbx, rcx
    rbx = v12410;

    // 0x140f7d650: sub r11, rcx
    r11 = v11955;

    // 0x140f7d65d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10005;

    // 0x140f7d664: xor rdx, rsi
    rdx = v12430;

    // 0x140f7d66b: mov rcx, rdx
    rcx = v12441;

    // 0x140f7d672: mov r14, rdx
    r14 = v12441;

    // 0x140f7d694: sub r14, rax
    r14 = v12491;

    // 0x140f7d697: mov rax, r14
    rax = v12498;

    // 0x140f7d69d: sub rax, r10
    rax = v12508;

    // 0x140f7d6a0: sub rax, r13
    rax = v12516;

    // 0x140f7d6a3: mov r9, qword ptr [rbp - 0x100]
    r9 = v10658;

    // 0x140f7d6aa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9954;

    // 0x140f7d6b3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8440;

    // 0x140f7d6c2: mov r13, rdx
    r13 = v12554;

    // 0x140f7d6c9: add rbx, rcx
    rbx = v12414;

    // 0x140f7d6cc: sub rax, rcx
    rax = v12524;

    // 0x140f7d6e0: add rcx, rbx
    rcx = v12573;

    // 0x140f7d6e3: mov r10, rcx
    r10 = v12603;

    // 0x140f7d6ea: mov r11, qword ptr [rbp - 0x18]
    r11 = v8767;

    // 0x140f7d6f1: mov rcx, r12
    rcx = v11965;

    // 0x140f7d6f4: sub rcx, rax
    rcx = t131;

    // 0x140f7d6fa: mov r12b, byte ptr [rbp - 1]
    r12 = t132;

    // 0x140f7d707: or rbx, r9
    rbx = v12651;

    // 0x140f7d70a: imul rcx, rbx
    rcx = v12630;

    // 0x140f7d70e: add rcx, rax
    rcx = t133;

    // 0x140f7d71e: mov rax, qword ptr [rbp - 0xb0]
    rax = v8754;

    // 0x140f7d725: sub rax, rsi
    rax = t134;

    // 0x140f7d732: add r8, rax
    r8 = t135;

    // 0x140f7d742: imul r8, rbx
    r8 = v12698;

    // 0x140f7d74d: add rax, r8
    rax = t136;

    // 0x140f7d757: mov r8, qword ptr [rbp - 0x110]
    r8 = v10378;

    // 0x140f7d75e: sub r11, r8
    r11 = v12624;

    // 0x140f7d765: mov r11, qword ptr [rbp - 0x48]
    r11 = v12278;

    // 0x140f7d769: or r11, qword ptr [rbp - 0x38]
    r11 = v12245;

    // 0x140f7d774: or r11, r13
    r11 = v12560;

    // 0x140f7d777: mov rsi, r9
    rsi = v12536;

    // 0x140f7d77a: or rsi, r11
    rsi = v12787;

    // 0x140f7d780: or r12b, dl
    r12 = t132;

    // 0x140f7d783: mov r13d, r12d
    r13 = t137;

    // 0x140f7d78d: mov r12, qword ptr [rbp - 0x120]
    r12 = v8707;

    // 0x140f7d7a6: mov r15, qword ptr [rbp - 0x20]
    r15 = v11680;

    // 0x140f7d7aa: or r15, qword ptr [rbp - 0x40]
    r15 = v12859;

    // 0x140f7d7b2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8427;

    // 0x140f7d7b6: imul r15, rdi
    r15 = v12879;

    // 0x140f7d7e3: mov r13, rsi
    r13 = v12796;

    // 0x140f7d7ea: or r13, rcx
    r13 = v12925;

    // 0x140f7d7ed: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12748;

    // 0x140f7d7f5: add rdx, r8
    rdx = v12746;

    // 0x140f7d7fd: or r11, rcx
    r11 = v12925;

    // 0x140f7d80e: mov r10, qword ptr [rbp - 0x128]
    r10 = v8780;

    // 0x140f7d815: imul rcx, r10
    rcx = t138;

    // 0x140f7d819: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10408;

    // 0x140f7d81d: sub r10, rdx
    r10 = v12979;

    // 0x140f7d824: sub rcx, rdx
    rcx = v12981;

    // 0x140f7d827: add rdx, r10
    rdx = v12995;

    // 0x140f7d82a: sub rcx, r10
    rcx = v12999;

    // 0x140f7d831: add rcx, rdx
    rcx = v13007;

    // 0x140f7d839: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8793;

    // 0x140f7d840: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10363;

    // 0x140f7d844: sub rcx, rdx
    rcx = v13046;

    // 0x140f7d84b: add rcx, rdx
    rcx = v13048;

    // 0x140f7d875: add rax, rdx
    rax = v13093;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    rax = t139;

    // 0x140f7d886: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8819;

    // 0x140f7d88d: sub rcx, rax
    rcx = t140;

    // 0x140f7d890: imul rcx, rbx
    rcx = v13125;

    // 0x140f7d894: add rcx, rax
    rcx = t141;

    // 0x140f7d89f: mov r8, qword ptr [rbp - 0x50]
    r8 = v11700;

    // 0x140f7d8b7: add r15, qword ptr [rbp - 0x78]
    r15 = v13168;

    // 0x140f7d8bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12861;

    // 0x140f7d8bf: imul r15, rcx
    r15 = v13176;

    // 0x140f7d8cd: imul rsi, rcx
    rsi = v13190;

    // 0x140f7d8e1: imul rax, rcx
    rax = v13198;

    // 0x140f7d8e9: mov rax, rcx
    rax = v13184;

    // 0x140f7d8f6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8832;

    // 0x140f7d913: add r10, rdx
    r10 = v13227;

    // 0x140f7d93a: add rax, rdx
    rax = v13251;

    // 0x140f7d93d: add rcx, rdx
    rcx = v13251;

    // 0x140f7d940: mov rdx, rax
    rdx = v13267;

    // 0x140f7d943: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12769;

    // 0x140f7d94e: sub rcx, rdx
    rcx = v13275;

    // 0x140f7d951: add rcx, qword ptr [rbp - 0x88]
    rcx = v10953;

    // 0x140f7d958: add r10, rdx
    r10 = v13287;

    // 0x140f7d95b: sub rax, rdx
    rax = v13267;

    // 0x140f7d95e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12554;

    // 0x140f7d966: add r10, rcx
    r10 = v13325;

    // 0x140f7d969: sub rax, rcx
    rax = v13315;

    // 0x140f7d96c: mov r11, r9
    r11 = v12536;

    // 0x140f7d973: add rax, r10
    rax = v13329;

    // 0x140f7d988: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8845;

    // 0x140f7d98f: imul rax, rcx
    rax = t142;

    // 0x140f7d993: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10393;

    // 0x140f7d99a: sub rcx, rdx
    rcx = v13372;

    // 0x140f7d99d: mov r9, qword ptr [rbp - 0x18]
    r9 = v12959;

    // 0x140f7d9a5: sub rax, rdx
    rax = v13374;

    // 0x140f7d9a8: add rdx, rcx
    rdx = v13390;

    // 0x140f7d9ab: sub rax, rcx
    rax = v13394;

    // 0x140f7d9b2: add rax, rdx
    rax = v13402;

    // 0x140f7d9c7: mov r10, qword ptr [rbp - 0x140]
    r10 = v8858;

    // 0x140f7d9ce: imul rax, r10
    rax = t143;

    // 0x140f7d9d6: add rax, r10
    rax = v13443;

    // 0x140f7d9eb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8871;

    // 0x140f7d9f2: imul rax, rcx
    rax = t144;

    // 0x140f7d9f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10329;

    // 0x140f7d9fd: sub rcx, rdx
    rcx = v13474;

    // 0x140f7da04: sub rax, rdx
    rax = v13476;

    // 0x140f7da07: add rdx, rcx
    rdx = v13490;

    // 0x140f7da0a: sub rax, rcx
    rax = v13494;

    // 0x140f7da11: add rax, rdx
    rax = v13502;

    // 0x140f7da1c: mov rax, qword ptr [rbp - 0x148]
    rax = v8884;

    // 0x140f7da23: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10312;

    // 0x140f7da2a: sub rax, rcx
    rax = v13541;

    // 0x140f7da31: add rax, rcx
    rax = v13543;

    // 0x140f7da3c: mov rax, qword ptr [rbp - 0x150]
    rax = v8897;

    // 0x140f7da43: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10346;

    // 0x140f7da4a: sub rax, rcx
    rax = v13576;

    // 0x140f7da51: add rax, rcx
    rax = v13578;

    // 0x140f7da5c: mov rax, qword ptr [rbp - 0x158]
    rax = v8910;

    // 0x140f7da63: sub rax, r10
    rax = t145;

    // 0x140f7da66: imul rax, qword ptr [rbp - 0x90]
    rax = v13613;

    // 0x140f7da6e: add rax, r10
    rax = t146;

    // 0x140f7da83: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8440;

    // 0x140f7daa1: mov r10, rdi
    r10 = v13285;

    // 0x140f7daa7: sub r14, rcx
    r14 = v13687;

    // 0x140f7dabb: add r15, rcx
    r15 = v13713;

    // 0x140f7dacf: add rcx, rax
    rcx = v13739;

    // 0x140f7dafa: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8806;

    // 0x140f7db01: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8728;

    // 0x140f7db0b: add rcx, rdx
    rcx = v13789;

    // 0x140f7db23: add rdx, qword ptr [rbp - 0xf8]
    rdx = t147;

    // 0x140f7db2a: sub rdx, r8
    rdx = v13827;

    // 0x140f7db37: add rdi, rdx
    rdi = t148;

    // 0x140f7db3f: add r8, rax
    r8 = v13764;

    // 0x140f7db4f: add rax, rdi
    rax = v13867;

    // 0x140f7db80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13206;

    // 0x140f7db8b: sub rdi, rax
    rdi = v13919;

    // 0x140f7db9f: sub rdi, rcx
    rdi = v13933;

    // 0x140f7dba2: mov r8, rdi
    r8 = v13955;

    // 0x140f7dbb9: add rsi, rax
    rsi = v13979;

    // 0x140f7dbbc: add rsi, rcx
    rsi = v13987;

    // 0x140f7dbbf: add rsi, rdi
    rsi = v13995;

    // 0x140f7dbd0: pop rbp
    rbp = v8400;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13875;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13898;

    // 0x14038d65a: mov rsp, r12
    rsp = v12822;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;

    // 0x14038d691: mov r12, rsp
    r12 = v14842;

    // 0x140541ee8: mov rbp, rsp
    rbp = v14934;

    // 0x140541f0c: mov rsi, r13
    rsi = v14958;

    // 0x140541f16: mov r9, r12
    r9 = v14851;

    // 0x140541f19: mov r12, r13
    r12 = v14958;

    // 0x140541f38: mov rbx, r10
    rbx = v14956;

    // 0x140541f3b: xor rbx, r11
    rbx = v15009;

    // 0x140541f42: mov rcx, rbx
    rcx = v15020;

    // 0x140541f49: mov rax, rbx
    rax = v15020;

    // 0x140541f57: or r8, rdi
    r8 = v14984;

    // 0x140541f6b: mov r11, r10
    r11 = v14956;

    // 0x140541f6e: xor r11, rdi
    r11 = v15074;

    // 0x140541f75: mov rcx, r11
    rcx = v15085;

    // 0x140541f7c: mov rdx, r11
    rdx = v15085;

    // 0x140541f9a: mov rdi, r10
    rdi = v14956;

    // 0x140541f9d: mov r15, r10
    r15 = v14956;

    // 0x140541fa4: xor rdi, r11
    rdi = v15132;

    // 0x140541fab: mov rcx, rdi
    rcx = v15156;

    // 0x140541fb2: mov rbx, rdi
    rbx = v15156;

    // 0x140541fd3: mov rdi, r10
    rdi = v15194;

    // 0x140541ff3: or rcx, r14
    rcx = v15187;

    // 0x140542007: mov r14, r15
    r14 = v15136;

    // 0x14054200a: xor r14, r11
    r14 = v15271;

    // 0x140542011: mov rcx, r14
    rcx = v15282;

    // 0x140542018: mov r15, r14
    r15 = v15282;

    // 0x140542047: imul rdi, rcx
    rdi = v15205;

    // 0x14054204b: mov rbx, rcx
    rbx = v15353;

    // 0x14054204e: mov rdx, qword ptr [r9 + 0x1a0]
    rdx = v14895;

    // 0x140542069: mov rax, r11
    rax = v15385;

    // 0x140542079: imul r11, rax
    r11 = v15407;

    // 0x1405420c9: mov rcx, qword ptr [r9]
    rcx = v14874;

    // 0x1405420fe: mov rdi, qword ptr [r9 + 0x100]
    rdi = v13453;

    // 0x140542139: or rsi, rdi
    rsi = v15622;

    // 0x14054213c: mov rdi, r10
    rdi = v15194;

    // 0x140542149: imul rdi, rbx
    rdi = v15663;

    // 0x140542151: mov r8, r15
    r8 = v15686;

    // 0x140542161: imul r8, rax
    r8 = v15706;

    // 0x14054217e: mov rsi, r14
    rsi = v15447;

    // 0x14054218b: mov r8, r14
    r8 = v15447;

    // 0x1405421a0: or rcx, rdi
    rcx = v15776;

    // 0x1405421a3: mov rsi, r10
    rsi = v15194;

    // 0x1405421a6: sub rsi, rcx
    rsi = v15829;

    // 0x1405421a9: imul rsi, rbx
    rsi = v15831;

    // 0x1405421ad: mov rdi, r15
    rdi = v15686;

    // 0x1405421b0: sub rdi, rcx
    rdi = v15843;

    // 0x1405421b3: add rcx, rsi
    rcx = v15839;

    // 0x1405421b9: imul rdi, rax
    rdi = v15861;

    // 0x1405421da: mov r11, rcx
    r11 = v15873;

    // 0x1405421dd: mov rsi, rcx
    rsi = v15873;

    // 0x1405421e7: mov rcx, r11
    rcx = v15919;

    // 0x1405421ee: mov r8, r11
    r8 = v15919;

    // 0x1405421fc: or r12, r13
    r12 = v15883;

    // 0x140542210: mov rdi, rsi
    rdi = v15910;

    // 0x14054221a: mov rcx, rdi
    rcx = v15984;

    // 0x140542221: mov r11, rdi
    r11 = v15984;

    // 0x14054225c: mov rbx, rsi
    rbx = v15910;

    // 0x14054225f: mov r14, rsi
    r14 = v15910;

    // 0x14054226d: mov rcx, rbx
    rcx = v16103;

    // 0x140542274: mov r11, rbx
    r11 = v16103;

    // 0x140542299: mov rcx, r14
    rcx = v16159;

    // 0x1405422a0: mov r15, r14
    r15 = v16159;

    // 0x1405422e0: mov r15, qword ptr [rbp - 0x90]
    r15 = v15364;

    // 0x1405422f4: mov r14, qword ptr [rbp - 0x88]
    r14 = v15447;

    // 0x1405422fb: mov rbx, r14
    rbx = v16269;

    // 0x1405422fe: xor rbx, rdx
    rbx = v16267;

    // 0x140542305: mov rcx, rbx
    rcx = v16280;

    // 0x14054230c: mov rsi, rbx
    rsi = v16280;

    // 0x140542316: imul rax, r10
    rax = v16024;

    // 0x14054231a: mov r13, rax
    r13 = v16309;

    // 0x140542335: mov rbx, r14
    rbx = v16269;

    // 0x140542338: mov r10, r14
    r10 = v16269;

    // 0x14054233b: xor rbx, rdi
    rbx = v16337;

    // 0x140542342: mov rcx, rbx
    rcx = v16350;

    // 0x140542349: mov rdx, rbx
    rdx = v16350;

    // 0x140542360: mov rax, r10
    rax = v16341;

    // 0x140542363: xor rax, r14
    rax = v16386;

    // 0x14054236a: mov rcx, rax
    rcx = v16397;

    // 0x140542371: mov rbx, rax
    rbx = v16397;

    // 0x140542393: mov rdi, r10
    rdi = v16341;

    // 0x140542396: xor rdi, rax
    rdi = v16448;

    // 0x14054239d: mov rcx, rdi
    rcx = v16459;

    // 0x1405423a4: mov r14, rdi
    r14 = v16459;

    // 0x1405423dc: imul rdi, qword ptr [rbp - 0x18]
    rdi = v16534;

    // 0x1405423f8: mov r13, rsi
    r13 = v16557;

    // 0x14054240d: mov rax, r10
    rax = v16341;

    // 0x140542410: xor rax, rsi
    rax = v16592;

    // 0x140542417: mov rcx, rax
    rcx = v16603;

    // 0x14054241e: mov rdi, rax
    rdi = v16603;

    // 0x14054244d: mov rbx, rax
    rbx = v16664;

    // 0x140542462: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15910;

    // 0x14054246d: mov rcx, rsi
    rcx = v16704;

    // 0x140542474: mov rdi, rsi
    rdi = v16704;

    // 0x14054247e: mov r9, qword ptr [rbp - 0x70]
    r9 = v16066;

    // 0x14054248f: mov r12, qword ptr [rbp - 8]
    r12 = v15366;

    // 0x1405424a7: mov rdx, r13
    rdx = v16574;

    // 0x1405424cd: sub rsi, r14
    rsi = v16800;

    // 0x1405424d8: add rsi, r14
    rsi = v16671;

    // 0x1405424db: sub rdx, rsi
    rdx = v16819;

    // 0x1405424e8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14956;

    // 0x1405424ec: xor rdi, r8
    rdi = v16877;

    // 0x1405424f3: mov rcx, rdi
    rcx = v16888;

    // 0x1405424fa: mov r14, rdi
    r14 = v16888;

    // 0x1405424fd: mov r10, rdi
    r10 = v16888;

    // 0x14054251f: mov rcx, r14
    rcx = v16940;

    // 0x140542525: mov r14, rbx
    r14 = v16675;

    // 0x140542537: add rdi, rsi
    rdi = v16861;

    // 0x140542541: mov r9, rcx
    r9 = v16947;

    // 0x140542544: sub r9, rdi
    r9 = v17005;

    // 0x140542554: mov rbx, r15
    rbx = v16258;

    // 0x14054255b: mov rdx, rcx
    rdx = v16947;

    // 0x140542571: sub rdx, rsi
    rdx = v17039;

    // 0x14054257e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v15598;

    // 0x140542585: mov r10, r15
    r10 = v17070;

    // 0x140542588: xor r10, r8
    r10 = v17068;

    // 0x14054258f: mov rcx, r10
    rcx = v17081;

    // 0x140542596: mov rax, r10
    rax = v17081;

    // 0x1405425be: mov r8, r15
    r8 = v17070;

    // 0x1405425c1: xor r8, rdx
    r8 = v17131;

    // 0x1405425c8: mov rcx, r8
    rcx = v17142;

    // 0x1405425cf: mov r10, r8
    r10 = v17142;

    // 0x1405425d6: shr r10, cl
    r10 = v17157;

    // 0x1405425fa: mov r8, r15
    r8 = v17070;

    // 0x1405425fd: xor r8, rdx
    r8 = v17198;

    // 0x140542604: mov rcx, r8
    rcx = v17209;

    // 0x14054260b: mov r10, r8
    r10 = v17209;

    // 0x140542612: shr r10, cl
    r10 = v17224;

    // 0x140542637: mov r8, r12
    r8 = v16760;

    // 0x14054263a: mov r12, qword ptr [rbp - 0x18]
    r12 = v15387;

    // 0x140542645: add rsi, r13
    rsi = v17283;

    // 0x140542652: sub rdx, rsi
    rdx = v17317;

    // 0x140542655: imul rdx, r8
    rdx = v17319;

    // 0x14054265c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15955;

    // 0x140542660: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16309;

    // 0x140542679: mov r11, r15
    r11 = v17070;

    // 0x14054267c: xor r11, r10
    r11 = v17348;

    // 0x140542683: mov rcx, r11
    rcx = v17359;

    // 0x14054268a: mov r14, r11
    r14 = v17359;

    // 0x140542697: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v16542;

    // 0x1405426a9: mov r10, r12
    r10 = v17289;

    // 0x1405426d1: mov rbx, r8
    rbx = v17439;

    // 0x1405426de: mov r10, r15
    r10 = v17070;

    // 0x1405426e1: mov r12, r15
    r12 = v17070;

    // 0x1405426e4: xor r10, r8
    r10 = v17448;

    // 0x1405426eb: mov rcx, r10
    rcx = v17461;

    // 0x1405426f2: mov r11, r10
    r11 = v17461;

    // 0x140542706: sub r11, rdi
    r11 = v17501;

    // 0x140542709: sub r11, r9
    r11 = v17508;

    // 0x14054270c: sub r11, r13
    r11 = v17516;

    // 0x14054271f: add rsi, qword ptr [rbp - 0xa0]
    rsi = v15531;

    // 0x14054273a: add rcx, rax
    rcx = v17568;

    // 0x14054273d: mov rdx, rcx
    rdx = v17580;

    // 0x140542744: or rbx, qword ptr [rbp - 8]
    rbx = v17291;

    // 0x140542748: mov rcx, rbx
    rcx = v17601;

    // 0x14054274d: mov rax, qword ptr [rbp - 0x48]
    rax = v15331;

    // 0x140542751: or rax, qword ptr [rbp - 0x50]
    rax = v15251;

    // 0x140542759: mov rbx, qword ptr [rbp - 0x80]
    rbx = v16675;

    // 0x14054276d: mov rax, rsi
    rax = v17653;

    // 0x140542770: mov r15, rsi
    r15 = v17653;

    // 0x140542773: or rax, rcx
    rax = v17608;

    // 0x140542776: mov r14, rcx
    r14 = v17608;

    // 0x140542783: imul rcx, rax
    rcx = v17673;

    // 0x140542794: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14973;

    // 0x14054279e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v15544;

    // 0x1405427b7: mov r9, qword ptr [rbp - 0x88]
    r9 = v15447;

    // 0x1405427be: mov rsi, r9
    rsi = v17721;

    // 0x1405427c1: xor rsi, rax
    rsi = v17719;

    // 0x1405427c8: mov rcx, rsi
    rcx = v17732;

    // 0x1405427cf: mov rdx, rsi
    rdx = v17732;

    // 0x1405427e3: mov r8, r9
    r8 = v17721;

    // 0x1405427e6: mov r11, r9
    r11 = v17721;

    // 0x1405427e9: xor r8, rdi
    r8 = v17761;

    // 0x1405427f0: mov rcx, r8
    rcx = v17774;

    // 0x1405427f7: mov r9, r8
    r9 = v17774;

    // 0x140542845: add rdi, rax
    rdi = v17853;

    // 0x140542861: sub rcx, rdi
    rcx = v17879;

    // 0x140542864: add rcx, rax
    rcx = v17875;

    // 0x140542871: mov rdx, r11
    rdx = v17765;

    // 0x140542874: mov r9, r11
    r9 = v17765;

    // 0x14054287b: add rdi, rdx
    rdi = v17905;

    // 0x14054287e: add rdi, rax
    rdi = v17899;

    // 0x140542881: imul rcx, r14
    rcx = v17891;

    // 0x14054288c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15572;

    // 0x140542890: mov rcx, rdi
    rcx = v17948;

    // 0x1405428a0: mov r8, r10
    r8 = v17702;

    // 0x1405428aa: mov rsi, rdi
    rsi = v17948;

    // 0x1405428ad: mov r10, rdi
    r10 = v17948;

    // 0x1405428b4: mov rax, r8
    rax = v17961;

    // 0x1405428c4: or rsi, rdx
    rsi = v17965;

    // 0x1405428d5: mov rdx, r15
    rdx = v17662;

    // 0x1405428ee: add rdi, rcx
    rdi = v18024;

    // 0x1405428ff: add rcx, r10
    rcx = v17974;

    // 0x140542910: add rsi, rcx
    rsi = v18065;

    // 0x14054291b: add rsi, rdi
    rsi = v18051;

    // 0x140542922: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15585;

    // 0x140542926: mov rcx, rdx
    rcx = v18121;

    // 0x140542929: and rcx, r11
    rcx = t154;

    // 0x14054292c: mov rsi, r8
    rsi = v17961;

    // 0x14054292f: add rsi, rdx
    rsi = v18121;

    // 0x140542932: and rsi, r11
    rsi = t155;

    // 0x140542935: shr rdx, 0x25
    rdx = t156;

    // 0x14054293c: adc edx, eax
    rdx = t157;

    // 0x14054293e: shl rdx, 0x25
    rdx = t158;

    // 0x140542942: or rdx, rsi
    rdx = t159;

    // 0x14054294f: imul rax, rdx
    rax = t160;

    // 0x140542953: mov rcx, r15
    rcx = v17662;

    // 0x14054295a: mov rsi, rdx
    rsi = v18180;

    // 0x14054296b: add rdx, rax
    rdx = v18189;

    // 0x140542978: imul rax, rsi
    rax = t161;

    // 0x14054297c: add rax, r12
    rax = v18217;

    // 0x14054298d: add rsi, rax
    rsi = v18221;

    // 0x140542990: imul rsi, r14
    rsi = v18235;

    // 0x140542994: add rsi, rdx
    rsi = t162;

    // 0x1405429a5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v15513;

    // 0x1405429ad: mov rax, rcx
    rax = v18268;

    // 0x1405429d0: add rsi, rcx
    rsi = v18278;

    // 0x1405429ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v15910;

    // 0x1405429f3: mov rsi, r10
    rsi = v18319;

    // 0x1405429fd: mov rcx, rsi
    rcx = v18330;

    // 0x140542a04: mov rdi, rsi
    rdi = v18330;

    // 0x140542a0e: add r12, rdx
    r12 = v18270;

    // 0x140542a22: mov rcx, r10
    rcx = v18376;

    // 0x140542a29: mov r8, r10
    r8 = v18376;

    // 0x140542b15: mov r13, qword ptr [rbp - 0x98]
    r13 = v14973;

    // 0x140542b1c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v17929;

    // 0x140542b4a: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15500;

    // 0x140542b54: lea rdx, [rdi + rax]
    rdx = v18859;

    // 0x140542b5b: mov rcx, rdx
    rcx = v18870;

    // 0x140542b5e: sub rcx, rdi
    rcx = v18879;

    // 0x140542b6a: mov rax, qword ptr [rbp - 0x58]
    rax = v18102;

    // 0x140542b7b: mov rax, qword ptr [rbp - 0x60]
    rax = v18247;

    // 0x140542b97: or rcx, rsi
    rcx = v18950;

    // 0x140542b9a: mov rdx, rcx
    rdx = v18964;

    // 0x140542bc3: add r11, r12
    r11 = v18359;

    // 0x140542bca: add rax, r12
    rax = v18359;

    // 0x140542bcd: add r12, r8
    r12 = v18359;

    // 0x140542bd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16735;

    // 0x140542bd8: mov r10, qword ptr [rbp - 0x68]
    r10 = v18292;

    // 0x140542bdc: add r10, rdx
    r10 = v19039;

    // 0x140542bdf: sub rcx, rdx
    rcx = v18993;

    // 0x140542be2: sub r11, rdx
    r11 = v19005;

    // 0x140542be5: sub rax, rdx
    rax = v19017;

    // 0x140542be8: sub r12, rdx
    r12 = v19025;

    // 0x140542beb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16964;

    // 0x140542bf3: add r10, rcx
    r10 = v19041;

    // 0x140542bf6: mov rdx, r11
    rdx = v19057;

    // 0x140542bf9: sub rdx, rcx
    rdx = v19095;

    // 0x140542bfc: sub rax, rcx
    rax = v19065;

    // 0x140542bff: sub r12, rcx
    r12 = v19073;

    // 0x140542c02: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15364;

    // 0x140542c09: imul rdx, rcx
    rdx = v19097;

    // 0x140542c16: mov r8, qword ptr [rbp - 0x20]
    r8 = v17265;

    // 0x140542c1e: add r10, rax
    r10 = v19153;

    // 0x140542c21: mov rdx, r10
    rdx = v19157;

    // 0x140542c24: sub r12, rax
    r12 = v19143;

    // 0x140542c27: mov r10, qword ptr [rbp - 0x40]
    r10 = v17671;

    // 0x140542c2f: add r12, rdx
    r12 = v19165;

    // 0x140542c4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16800;

    // 0x140542c56: sub rdx, rax
    rdx = v19214;

    // 0x140542c5d: add rdx, rax
    rdx = v19210;

    // 0x140542c60: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16819;

    // 0x140542c67: sub rsi, rdx
    rsi = v19236;

    // 0x140542c7b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16947;

    // 0x140542c82: sub rsi, rdx
    rsi = v19260;

    // 0x140542c85: sub rsi, rax
    rsi = v19262;

    // 0x140542c99: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v17039;

    // 0x140542ca0: sub rcx, rdx
    rcx = v19292;

    // 0x140542ca3: sub rcx, rax
    rcx = v19294;

    // 0x140542ca6: sub rcx, rsi
    rcx = v19302;

    // 0x140542ca9: mov rdi, rcx
    rdi = v19310;

    // 0x140542cbd: add rdx, qword ptr [rbp - 0xa0]
    rdx = v15531;

    // 0x140542cc4: add rdx, rax
    rdx = v19334;

    // 0x140542cc7: add rdx, rsi
    rdx = v19342;

    // 0x140542cd7: add rax, rcx
    rax = v19360;

    // 0x140542ceb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17662;

    // 0x140542cf3: add rax, qword ptr [rbp - 0x100]
    rax = v15559;

    // 0x140542d12: add rdx, rcx
    rdx = v19409;

    // 0x140542d15: imul rdx, r10
    rdx = v19411;

    // 0x140542d2d: mov r12, r13
    r12 = v18750;

    // 0x140542d37: pop rbp
    rbp = v14035;

    // 0x140438fe3: mov rsp, r12
    rsp = v19449;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12669;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12731;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17704;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v18752;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13137;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18906;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18935;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19181;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13625;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140438ff3: ret
    rsp = 0x7fff001ff0c0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14047c9e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14168b035: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14168b046: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f7c9ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f7c9bf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140f7c9fa: cmp eax, esi
    *(bytes<0>*)<sym> = 0x70;

    // 0x140f7ca17: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7ca43: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x6896ca1a4d9e25a4;

    // 0x140f7ca4a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2970;

    // 0x140f7ca5a: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xc6bba10f253b7b04;

    // 0x140f7ca6d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xc6bba10f253b7b03;

    // 0x140f7ca70: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140f7caaf: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3072;

    // 0x140f7cab9: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3093;

    // 0x140f7cac4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v3106;

    // 0x140f7cacf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t254;
    *(uint8_t*)0x7fff001fed86 = t255;
    *(uint8_t*)0x7fff001fed85 = t256;
    *(uint8_t*)0x7fff001fed84 = t257;
    *(uint8_t*)0x7fff001fed83 = t258;
    *(uint8_t*)0x7fff001fed82 = t259;
    *(uint8_t*)0x7fff001fed81 = t260;
    *(uint64_t*)0x7fff001fed80 = v3119;

    // 0x140f7cada: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3132;

    // 0x140f7cae2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t261;
    *(uint8_t*)0x7fff001fed0e = t262;
    *(uint8_t*)0x7fff001fed0d = t263;
    *(uint8_t*)0x7fff001fed0c = t264;
    *(uint8_t*)0x7fff001fed0b = t265;
    *(uint8_t*)0x7fff001fed0a = t266;
    *(uint8_t*)0x7fff001fed09 = t267;
    *(uint64_t*)0x7fff001fed08 = v3145;

    // 0x140f7caf0: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t268;
    *(uint8_t*)0x7fff001fed06 = t269;
    *(uint8_t*)0x7fff001fed05 = t270;
    *(uint8_t*)0x7fff001fed04 = t271;
    *(uint8_t*)0x7fff001fed03 = t272;
    *(uint8_t*)0x7fff001fed02 = t273;
    *(uint8_t*)0x7fff001fed01 = t274;
    *(uint64_t*)0x7fff001fed00 = v3158;

    // 0x140f7cafe: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v3171;

    // 0x140f7cb0c: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t275;
    *(uint8_t*)0x7fff001fecfe = t276;
    *(uint8_t*)0x7fff001fecfd = t277;
    *(uint8_t*)0x7fff001fecfc = t278;
    *(uint8_t*)0x7fff001fecfb = t279;
    *(uint8_t*)0x7fff001fecfa = t280;
    *(uint8_t*)0x7fff001fecf9 = t281;
    *(uint64_t*)0x7fff001fecf8 = v3184;

    // 0x140f7cb1a: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3197;

    // 0x140f7cb28: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t282;
    *(uint8_t*)0x7fff001fed66 = t283;
    *(uint8_t*)0x7fff001fed65 = t284;
    *(uint8_t*)0x7fff001fed64 = t285;
    *(uint8_t*)0x7fff001fed63 = t286;
    *(uint8_t*)0x7fff001fed62 = t287;
    *(uint8_t*)0x7fff001fed61 = t288;
    *(uint64_t*)0x7fff001fed60 = v3210;

    // 0x140f7cb36: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t289;
    *(uint8_t*)0x7fff001fecf6 = t290;
    *(uint8_t*)0x7fff001fecf5 = t291;
    *(uint8_t*)0x7fff001fecf4 = t292;
    *(uint8_t*)0x7fff001fecf3 = t293;
    *(uint8_t*)0x7fff001fecf2 = t294;
    *(uint8_t*)0x7fff001fecf1 = t295;
    *(uint64_t*)0x7fff001fecf0 = v3223;

    // 0x140f7cb44: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t296;
    *(uint8_t*)0x7fff001fed5e = t297;
    *(uint8_t*)0x7fff001fed5d = t298;
    *(uint8_t*)0x7fff001fed5c = t299;
    *(uint8_t*)0x7fff001fed5b = t300;
    *(uint8_t*)0x7fff001fed5a = t301;
    *(uint8_t*)0x7fff001fed59 = t302;
    *(uint64_t*)0x7fff001fed58 = v3236;

    // 0x140f7cb52: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t303;
    *(uint8_t*)0x7fff001fecee = t304;
    *(uint8_t*)0x7fff001feced = t305;
    *(uint8_t*)0x7fff001fecec = t306;
    *(uint8_t*)0x7fff001feceb = t307;
    *(uint8_t*)0x7fff001fecea = t308;
    *(uint8_t*)0x7fff001fece9 = t309;
    *(uint64_t*)0x7fff001fece8 = v3249;

    // 0x140f7cb60: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t310;
    *(uint8_t*)0x7fff001fece6 = t311;
    *(uint8_t*)0x7fff001fece5 = t312;
    *(uint8_t*)0x7fff001fece4 = t313;
    *(uint8_t*)0x7fff001fece3 = t314;
    *(uint8_t*)0x7fff001fece2 = t315;
    *(uint8_t*)0x7fff001fece1 = t316;
    *(uint64_t*)0x7fff001fece0 = v3262;

    // 0x140f7cb6e: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t317;
    *(uint8_t*)0x7fff001fecde = t318;
    *(uint8_t*)0x7fff001fecdd = t319;
    *(uint8_t*)0x7fff001fecdc = t320;
    *(uint8_t*)0x7fff001fecdb = t321;
    *(uint8_t*)0x7fff001fecda = t322;
    *(uint8_t*)0x7fff001fecd9 = t323;
    *(uint64_t*)0x7fff001fecd8 = v3275;

    // 0x140f7cb75: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fed68 = v3047;

    // 0x140f7cb82: cmp r9d, 0x78
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cb96: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7cbb3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3385;

    // 0x140f7cbc8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3415;

    // 0x140f7cbd6: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x80;

    // 0x140f7cbea: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cbfe: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3514;

    // 0x140f7cc15: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3544;

    // 0x140f7cc2a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cc3e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7cc5a: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3647;

    // 0x140f7cc6b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3675;

    // 0x140f7cc80: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cc94: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7ccb0: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3776;

    // 0x140f7ccbe: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3804;

    // 0x140f7ccd0: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cce4: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7cd0a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3922;

    // 0x140f7cd1c: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cd30: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7cd59: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4042;

    // 0x140f7cd6c: cmp r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa8;

    // 0x140f7cd80: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cdaa: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4171;

    // 0x140f7cdb0: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xac0d000;

    // 0x140f7cdc3: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x2964cc4;

    // 0x140f7cdf5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x35518b7dd5026d7d;

    // 0x140f7ce08: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x35518b7dd5026d7e;

    // 0x140f7ce0e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4319;

    // 0x140f7ce2a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4343;

    // 0x140f7cebe: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4370;

    // 0x140f7cee7: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4491;

    // 0x140f7cf36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cf45: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4677;

    // 0x140f7cf5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4694;

    // 0x140f7cf77: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4711;

    // 0x140f7cf8a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4728;

    // 0x140f7cf96: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4743;

    // 0x140f7cfa5: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4758;

    // 0x140f7cfb4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4773;

    // 0x140f7d063: mov qword ptr [rsi + r14], rdx
    *(uint64_t*)0x7fff001fed68 = v4951;

    // 0x140f7d0db: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5023;

    // 0x140f7d10b: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4855;

    // 0x140f7d122: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x140f7d140: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d151: mov qword ptr [rdx + r10], r9
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v5252;

    // 0x140f7d158: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d17f: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5318;

    // 0x140f7d186: mov qword ptr [rcx + r10], r8
    *(uint64_t*)0x7fff001fed68 = v5318;

    // 0x140f7d1e7: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fed68 = v5425;

    // 0x140f7d319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0d9796ef920d7c3;

    // 0x140f7d3c3: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5966;

    // 0x140f7d3e4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6006;

    // 0x140f7d3fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6045;

    // 0x140f7d40b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6065;

    // 0x140f7d47a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6193;

    // 0x140f7d4aa: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6262;

    // 0x140f7d5d2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6610;

    // 0x140f7d5e5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6643;

    // 0x140f7d618: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t331;
    *(uint8_t*)0x7fff001fed3e = t332;
    *(uint8_t*)0x7fff001fed3d = t333;
    *(uint8_t*)0x7fff001fed3c = t334;
    *(uint8_t*)0x7fff001fed3b = t335;
    *(uint8_t*)0x7fff001fed3a = t336;
    *(uint8_t*)0x7fff001fed39 = t337;
    *(uint64_t*)0x7fff001fed38 = v6712;

    // 0x140f7d641: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6756;

    // 0x140f7d6c5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6919;

    // 0x140f7d6e6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6968;

    // 0x140f7d746: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v7023;

    // 0x140f7d761: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7113;

    // 0x140f7d76d: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v7134;

    // 0x140f7d783: mov r13d, r12d
    *(bytes<0>*)<sym> = t338;

    // 0x140f7d794: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v6976;

    // 0x140f7d798: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v7034;

    // 0x140f7d79d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
    *(uint64_t*)0x7fff001fee70 = v7096;

    // 0x140f7d7ae: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7226;

    // 0x140f7d7f8: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v7305;

    // 0x140f7d800: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7324;

    // 0x140f7d834: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
    *(uint64_t*)0x7fff001fee90 = v7392;

    // 0x140f7d84e: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
    *(uint64_t*)0x7fff001feec8 = v7427;

    // 0x140f7d878: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v7466;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t367;

    // 0x140f7d897: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v7502;

    // 0x140f7d8e5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7571;

    // 0x140f7d976: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7716;

    // 0x140f7d9b5: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v7787;

    // 0x140f7d9d9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
    *(uint64_t*)0x7fff001fef40 = v7818;

    // 0x140f7da14: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v7887;

    // 0x140f7da34: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v7922;

    // 0x140f7da54: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v7957;

    // 0x140f7da71: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v7990;

    // 0x140f7dad2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8108;

    // 0x140f7db52: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8240;

    // 0x140f7db6e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8263;

    // 0x140f7c9ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v8400;

    // 0x140f7c9bf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8427;

    // 0x140f7c9fa: cmp eax, esi
    *(bytes<0>*)<sym> = 0x70;

    // 0x140f7c9ff: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1ff000;

    // 0x140f7ca17: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7ca43: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xc1ff106cfe1e9bb8;

    // 0x140f7ca4a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v8605;

    // 0x140f7ca5a: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2023e761d5bbf118;

    // 0x140f7ca60: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140f7ca6d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2023e761d5bbf117;

    // 0x140f7ca70: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8440;

    // 0x140f7caaf: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v8707;

    // 0x140f7cab9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xb9;
    *(uint8_t*)0x7fff001fed76 = 0x4f;
    *(uint8_t*)0x7fff001fed75 = 0x98;
    *(uint8_t*)0x7fff001fed74 = 0x87;
    *(uint8_t*)0x7fff001fed73 = 0x57;
    *(uint8_t*)0x7fff001fed72 = 0xa5;
    *(uint8_t*)0x7fff001fed71 = 0xc4;
    *(uint64_t*)0x7fff001fed70 = v8728;

    // 0x140f7cac4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t424;
    *(uint8_t*)0x7fff001feda6 = t425;
    *(uint8_t*)0x7fff001feda5 = t426;
    *(uint8_t*)0x7fff001feda4 = t427;
    *(uint8_t*)0x7fff001feda3 = t428;
    *(uint8_t*)0x7fff001feda2 = t429;
    *(uint8_t*)0x7fff001feda1 = t430;
    *(uint64_t*)0x7fff001feda0 = v8741;

    // 0x140f7cacf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v8754;

    // 0x140f7cada: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v8767;

    // 0x140f7cae2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t438;
    *(uint8_t*)0x7fff001fed0e = t439;
    *(uint8_t*)0x7fff001fed0d = t440;
    *(uint8_t*)0x7fff001fed0c = t441;
    *(uint8_t*)0x7fff001fed0b = t442;
    *(uint8_t*)0x7fff001fed0a = t443;
    *(uint8_t*)0x7fff001fed09 = t444;
    *(uint64_t*)0x7fff001fed08 = v8780;

    // 0x140f7caf0: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t445;
    *(uint8_t*)0x7fff001fed06 = t446;
    *(uint8_t*)0x7fff001fed05 = t447;
    *(uint8_t*)0x7fff001fed04 = t448;
    *(uint8_t*)0x7fff001fed03 = t449;
    *(uint8_t*)0x7fff001fed02 = t450;
    *(uint8_t*)0x7fff001fed01 = t451;
    *(uint64_t*)0x7fff001fed00 = v8793;

    // 0x140f7cafe: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8806;

    // 0x140f7cb0c: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t452;
    *(uint8_t*)0x7fff001fecfe = t453;
    *(uint8_t*)0x7fff001fecfd = t454;
    *(uint8_t*)0x7fff001fecfc = t455;
    *(uint8_t*)0x7fff001fecfb = t456;
    *(uint8_t*)0x7fff001fecfa = t457;
    *(uint8_t*)0x7fff001fecf9 = t458;
    *(uint64_t*)0x7fff001fecf8 = v8819;

    // 0x140f7cb1a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8832;

    // 0x140f7cb28: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t459;
    *(uint8_t*)0x7fff001fed66 = t460;
    *(uint8_t*)0x7fff001fed65 = t461;
    *(uint8_t*)0x7fff001fed64 = t462;
    *(uint8_t*)0x7fff001fed63 = t463;
    *(uint8_t*)0x7fff001fed62 = t464;
    *(uint8_t*)0x7fff001fed61 = t465;
    *(uint64_t*)0x7fff001fed60 = v8845;

    // 0x140f7cb36: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t466;
    *(uint8_t*)0x7fff001fecf6 = t467;
    *(uint8_t*)0x7fff001fecf5 = t468;
    *(uint8_t*)0x7fff001fecf4 = t469;
    *(uint8_t*)0x7fff001fecf3 = t470;
    *(uint8_t*)0x7fff001fecf2 = t471;
    *(uint8_t*)0x7fff001fecf1 = t472;
    *(uint64_t*)0x7fff001fecf0 = v8858;

    // 0x140f7cb44: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t473;
    *(uint8_t*)0x7fff001fed5e = t474;
    *(uint8_t*)0x7fff001fed5d = t475;
    *(uint8_t*)0x7fff001fed5c = t476;
    *(uint8_t*)0x7fff001fed5b = t477;
    *(uint8_t*)0x7fff001fed5a = t478;
    *(uint8_t*)0x7fff001fed59 = t479;
    *(uint64_t*)0x7fff001fed58 = v8871;

    // 0x140f7cb52: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t480;
    *(uint8_t*)0x7fff001fecee = t481;
    *(uint8_t*)0x7fff001feced = t482;
    *(uint8_t*)0x7fff001fecec = t483;
    *(uint8_t*)0x7fff001feceb = t484;
    *(uint8_t*)0x7fff001fecea = t485;
    *(uint8_t*)0x7fff001fece9 = t486;
    *(uint64_t*)0x7fff001fece8 = v8884;

    // 0x140f7cb60: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t487;
    *(uint8_t*)0x7fff001fece6 = t488;
    *(uint8_t*)0x7fff001fece5 = t489;
    *(uint8_t*)0x7fff001fece4 = t490;
    *(uint8_t*)0x7fff001fece3 = t491;
    *(uint8_t*)0x7fff001fece2 = t492;
    *(uint8_t*)0x7fff001fece1 = t493;
    *(uint64_t*)0x7fff001fece0 = v8897;

    // 0x140f7cb6e: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t494;
    *(uint8_t*)0x7fff001fecde = t495;
    *(uint8_t*)0x7fff001fecdd = t496;
    *(uint8_t*)0x7fff001fecdc = t497;
    *(uint8_t*)0x7fff001fecdb = t498;
    *(uint8_t*)0x7fff001fecda = t499;
    *(uint8_t*)0x7fff001fecd9 = t500;
    *(uint64_t*)0x7fff001fecd8 = v8910;

    // 0x140f7cb75: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001ff070 = v8682;

    // 0x140f7cb82: cmp r9d, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cb96: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cbb3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9020;

    // 0x140f7cbc8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9050;

    // 0x140f7cbd6: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x80;

    // 0x140f7cbea: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cbfe: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v9149;

    // 0x140f7cc15: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9179;

    // 0x140f7cc2a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cc3e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cc5a: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9282;

    // 0x140f7cc6b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9310;

    // 0x140f7cc80: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cc94: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7ccb0: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9411;

    // 0x140f7ccbe: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9439;

    // 0x140f7ccd0: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cce4: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cd0a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9557;

    // 0x140f7cd1c: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cd30: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cd59: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9677;

    // 0x140f7cd6c: cmp r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa8;

    // 0x140f7cd80: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cdaa: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9806;

    // 0x140f7cdb0: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cdc3: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cdf5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8eb9d1d08582e391;

    // 0x140f7ce08: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8eb9d1d08582e392;

    // 0x140f7ce0e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9954;

    // 0x140f7ce2a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9978;

    // 0x140f7cebe: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10005;

    // 0x140f7cee7: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10126;

    // 0x140f7cf36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cf45: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10312;

    // 0x140f7cf5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10329;

    // 0x140f7cf77: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10346;

    // 0x140f7cf8a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10363;

    // 0x140f7cf96: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10378;

    // 0x140f7cfa5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10393;

    // 0x140f7cfb4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10408;

    // 0x140f7d063: mov qword ptr [rsi + r14], rdx
    *(uint64_t*)0x7fff001fed68 = v10586;

    // 0x140f7d0db: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10658;

    // 0x140f7d10b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10490;

    // 0x140f7d122: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x140f7d140: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d151: mov qword ptr [rdx + r10], r9
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
    *(uint64_t*)0x7fff001fed68 = v10887;

    // 0x140f7d158: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d17f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v10953;

    // 0x140f7d186: mov qword ptr [rcx + r10], r8
    *(uint64_t*)0x7fff001fed68 = v10953;

    // 0x140f7d1e7: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001fed6f = 0x90;
    *(uint8_t*)0x7fff001fed6e = 0xba;
    *(uint8_t*)0x7fff001fed6d = 0x8e;
    *(uint8_t*)0x7fff001fed6c = 0xf6;
    *(uint8_t*)0x7fff001fed6b = 0x7c;
    *(uint8_t*)0x7fff001fed6a = 0x3d;
    *(uint8_t*)0x7fff001fed69 = 0xf7;
    *(uint64_t*)0x7fff001fed68 = v11060;

    // 0x140f7d319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0d9796ef920d7c3;

    // 0x140f7d3c3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5d;
    *(uint8_t*)0x7fff001fed46 = 0x67;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0x67;
    *(uint8_t*)0x7fff001fed42 = 0xf6;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint64_t*)0x7fff001fed40 = v11601;

    // 0x140f7d3e4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x80;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0xe2;
    *(uint8_t*)0x7fff001fed4c = 0xa6;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0xcf;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v11641;

    // 0x140f7d3fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11680;

    // 0x140f7d40b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11700;

    // 0x140f7d47a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11828;

    // 0x140f7d4aa: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xa8;
    *(uint8_t*)0x7fff001fedd6 = 0xbb;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x25;
    *(uint8_t*)0x7fff001fedd3 = 0x9;
    *(uint8_t*)0x7fff001fedd2 = 0xb4;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v11897;

    // 0x140f7d5d2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12245;

    // 0x140f7d5e5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12278;

    // 0x140f7d618: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t508;
    *(uint8_t*)0x7fff001fed3e = t509;
    *(uint8_t*)0x7fff001fed3d = t510;
    *(uint8_t*)0x7fff001fed3c = t511;
    *(uint8_t*)0x7fff001fed3b = t512;
    *(uint8_t*)0x7fff001fed3a = t513;
    *(uint8_t*)0x7fff001fed39 = t514;
    *(uint64_t*)0x7fff001fed38 = v12347;

    // 0x140f7d641: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb9;
    *(uint8_t*)0x7fff001fedde = 0x4f;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0x87;
    *(uint8_t*)0x7fff001feddb = 0x57;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0xc4;
    *(uint64_t*)0x7fff001fedd8 = v12391;

    // 0x140f7d6c5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12554;

    // 0x140f7d6e6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12603;

    // 0x140f7d746: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12658;

    // 0x140f7d761: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v12748;

    // 0x140f7d76d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12769;

    // 0x140f7d783: mov r13d, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x140f7d794: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v12611;

    // 0x140f7d798: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v12669;

    // 0x140f7d79d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v12731;

    // 0x140f7d7ae: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v12861;

    // 0x140f7d7f8: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v12940;

    // 0x140f7d800: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v12959;

    // 0x140f7d834: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v13027;

    // 0x140f7d84e: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v13062;

    // 0x140f7d878: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13101;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t530;

    // 0x140f7d897: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v13137;

    // 0x140f7d8e5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13206;

    // 0x140f7d976: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v13351;

    // 0x140f7d9b5: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v13422;

    // 0x140f7d9d9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t538;
    *(uint8_t*)0x7fff001fef46 = t539;
    *(uint8_t*)0x7fff001fef45 = t540;
    *(uint8_t*)0x7fff001fef44 = t541;
    *(uint8_t*)0x7fff001fef43 = t542;
    *(uint8_t*)0x7fff001fef42 = t543;
    *(uint8_t*)0x7fff001fef41 = t544;
    *(uint64_t*)0x7fff001fef40 = v13453;

    // 0x140f7da14: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v13522;

    // 0x140f7da34: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v13557;

    // 0x140f7da54: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v13592;

    // 0x140f7da71: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v13625;

    // 0x140f7dad2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13743;

    // 0x140f7db52: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13875;

    // 0x140f7db6e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13898;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14039;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t552;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2644;
    *(uint8_t*)0x7fff001ff076 = v2645;
    *(uint8_t*)0x7fff001ff075 = v2646;
    *(uint8_t*)0x7fff001ff074 = v2647;
    *(uint8_t*)0x7fff001ff073 = v2648;
    *(uint8_t*)0x7fff001ff072 = v2649;
    *(uint8_t*)0x7fff001ff071 = v2650;
    *(uint8_t*)0x7fff001ff06f = v13634;
    *(uint8_t*)0x7fff001ff06e = v13635;
    *(uint8_t*)0x7fff001ff06d = v13636;
    *(uint8_t*)0x7fff001ff06c = v13637;
    *(uint8_t*)0x7fff001ff06b = v13638;
    *(uint8_t*)0x7fff001ff06a = v13639;
    *(uint8_t*)0x7fff001ff069 = v13640;
    *(uint128_t*)0x7fff001ff068 = v14125;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t553;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2494;
    *(uint8_t*)0x7fff001ff006 = v2495;
    *(uint8_t*)0x7fff001ff005 = v2496;
    *(uint8_t*)0x7fff001ff004 = v2497;
    *(uint8_t*)0x7fff001ff003 = v2498;
    *(uint8_t*)0x7fff001ff002 = v2499;
    *(uint8_t*)0x7fff001ff001 = v2500;
    *(uint8_t*)0x7fff001ff000 = v2501;
    *(uint8_t*)0x7fff001fefff = v13462;
    *(uint8_t*)0x7fff001feffe = v13463;
    *(uint8_t*)0x7fff001feffd = v13464;
    *(uint8_t*)0x7fff001feffc = v13465;
    *(uint8_t*)0x7fff001feffb = v13466;
    *(uint8_t*)0x7fff001feffa = v13467;
    *(uint8_t*)0x7fff001feff9 = v13468;
    *(uint128_t*)0x7fff001feff8 = v14336;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t554;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v13146;
    *(uint8_t*)0x7fff001fefe6 = v13147;
    *(uint8_t*)0x7fff001fefe5 = v13148;
    *(uint8_t*)0x7fff001fefe4 = v13149;
    *(uint8_t*)0x7fff001fefe3 = v13150;
    *(uint8_t*)0x7fff001fefe2 = v13151;
    *(uint8_t*)0x7fff001fefe1 = v13152;
    *(uint8_t*)0x7fff001fefdf = v2431;
    *(uint8_t*)0x7fff001fefde = v2432;
    *(uint8_t*)0x7fff001fefdd = v2433;
    *(uint8_t*)0x7fff001fefdc = v2434;
    *(uint8_t*)0x7fff001fefdb = v2435;
    *(uint8_t*)0x7fff001fefda = v2436;
    *(uint8_t*)0x7fff001fefd9 = v2437;
    *(uint128_t*)0x7fff001fefd8 = v14397;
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
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint128_t*)0x7fff001fefb8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x2;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2143;
    *(uint8_t*)0x7fff001fef36 = v2144;
    *(uint8_t*)0x7fff001fef35 = v2145;
    *(uint8_t*)0x7fff001fef34 = v2146;
    *(uint8_t*)0x7fff001fef33 = v2147;
    *(uint8_t*)0x7fff001fef32 = v2148;
    *(uint8_t*)0x7fff001fef31 = v2149;
    *(uint8_t*)0x7fff001fef2f = v12847;
    *(uint8_t*)0x7fff001fef2e = v12848;
    *(uint8_t*)0x7fff001fef2d = v12849;
    *(uint8_t*)0x7fff001fef2c = v12850;
    *(uint8_t*)0x7fff001fef2b = v12851;
    *(uint8_t*)0x7fff001fef2a = v12852;
    *(uint8_t*)0x7fff001fef29 = v12853;
    *(uint128_t*)0x7fff001fef28 = v14728;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t556;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v12836;
    *(uint8_t*)0x7fff001fef06 = v12837;
    *(uint8_t*)0x7fff001fef05 = v12838;
    *(uint8_t*)0x7fff001fef04 = v12839;
    *(uint8_t*)0x7fff001fef03 = v12840;
    *(uint8_t*)0x7fff001fef02 = v12841;
    *(uint8_t*)0x7fff001fef01 = v12842;
    *(uint8_t*)0x7fff001feeff = v12825;
    *(uint8_t*)0x7fff001feefe = v12826;
    *(uint8_t*)0x7fff001feefd = v12827;
    *(uint8_t*)0x7fff001feefc = v12828;
    *(uint8_t*)0x7fff001feefb = v12829;
    *(uint8_t*)0x7fff001feefa = v12830;
    *(uint8_t*)0x7fff001feef9 = v12831;
    *(uint128_t*)0x7fff001feef8 = v14819;

    // 0x141c0de30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feef8 = v14874;

    // 0x141c0de41: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = 0xec;
    *(uint8_t*)0x7fff001ff09e = 0xee;
    *(uint8_t*)0x7fff001ff09d = 0x2b;
    *(uint8_t*)0x7fff001ff09c = 0x43;
    *(uint8_t*)0x7fff001ff09b = 0xc3;
    *(uint8_t*)0x7fff001ff09a = 0xd5;
    *(uint8_t*)0x7fff001ff099 = 0x6d;
    *(uint64_t*)0x7fff001ff098 = v14895;

    // 0x140541ee7: push rbp
    *(uint8_t*)0x7fff001feee7 = t557;
    *(uint8_t*)0x7fff001feee6 = t558;
    *(uint8_t*)0x7fff001feee5 = t559;
    *(uint8_t*)0x7fff001feee4 = t560;
    *(uint8_t*)0x7fff001feee3 = t561;
    *(uint8_t*)0x7fff001feee2 = t562;
    *(uint8_t*)0x7fff001feee1 = t563;
    *(uint64_t*)0x7fff001feee0 = v14035;

    // 0x140541f23: cmp rdi, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541fa0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feec0 = v14956;

    // 0x140541fdd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001feeb0 = v15121;

    // 0x140541ff6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v15251;

    // 0x140542039: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fee98 = v15331;

    // 0x140542062: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1ed64da5a219fdb6;

    // 0x14054208b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v14973;

    // 0x14054209b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001feed8 = v15366;

    // 0x1405420ab: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fee6f = 0x9c;
    *(uint8_t*)0x7fff001fee6e = 0xb;
    *(uint8_t*)0x7fff001fee6d = 0xed;
    *(uint8_t*)0x7fff001fee6c = 0x2b;
    *(uint32_t*)0x7fff001fee6c = 0x9c0bed2b;

    // 0x1405420bb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15500;

    // 0x1405420c5: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fee78 = v15513;

    // 0x1405420cc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0x26;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0xc4;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v15531;

    // 0x1405420d7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15544;

    // 0x1405420ec: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v15559;

    // 0x1405420fa: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fee88 = v15572;

    // 0x140542105: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee87 = t564;
    *(uint8_t*)0x7fff001fee86 = t565;
    *(uint8_t*)0x7fff001fee85 = t566;
    *(uint8_t*)0x7fff001fee84 = t567;
    *(uint8_t*)0x7fff001fee83 = t568;
    *(uint8_t*)0x7fff001fee82 = t569;
    *(uint8_t*)0x7fff001fee81 = t570;
    *(uint64_t*)0x7fff001fee80 = v15585;

    // 0x140542110: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15598;

    // 0x140542117: mov dword ptr [r11 + r8], r15d
    *(uint8_t*)0x7fff001feed7 = 0x9c;
    *(uint8_t*)0x7fff001feed6 = 0xb;
    *(uint8_t*)0x7fff001feed5 = 0xed;
    *(uint32_t*)0x7fff001feed4 = 0x9c0bed2b;

    // 0x14054212c: cmp rdi, rsi
    *(bytes<0>*)<sym> = v15622;

    // 0x140542142: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15364;

    // 0x14054215d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001feec8 = v15387;

    // 0x140542177: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v15447;

    // 0x140542196: cmp rdi, rsi
    *(bytes<0>*)<sym> = v15776;

    // 0x1405421c8: cmp r13, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140542235: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v15955;

    // 0x14054224e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fee70 = v16066;

    // 0x140542262: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v15910;

    // 0x1405422d9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16245;

    // 0x14054231d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = v16309;

    // 0x1405423e1: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v16542;

    // 0x14054243c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3beba7716c5b31f0;

    // 0x1405424a0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fee17 = 0x2c;
    *(uint8_t*)0x7fff001fee16 = 0xe6;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0x66;
    *(uint8_t*)0x7fff001fee13 = 0xa9;
    *(uint8_t*)0x7fff001fee12 = 0x6a;
    *(uint8_t*)0x7fff001fee11 = 0xa8;
    *(uint64_t*)0x7fff001fee10 = v16574;

    // 0x1405424bc: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fedff = 0x92;
    *(uint8_t*)0x7fff001fedfe = 0x6f;
    *(uint8_t*)0x7fff001fedfd = 0x31;
    *(uint8_t*)0x7fff001fedfc = 0x38;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xdc;
    *(uint8_t*)0x7fff001fedf9 = 0xa;
    *(uint64_t*)0x7fff001fedf8 = v16800;

    // 0x1405424c6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x3b;
    *(uint8_t*)0x7fff001fedf6 = 0x22;
    *(uint8_t*)0x7fff001fedf5 = 0xac;
    *(uint8_t*)0x7fff001fedf4 = 0x43;
    *(uint8_t*)0x7fff001fedf3 = 0x78;
    *(uint8_t*)0x7fff001fedf2 = 0x49;
    *(uint8_t*)0x7fff001fedf1 = 0x89;
    *(uint64_t*)0x7fff001fedf0 = v16819;

    // 0x1405424d4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v16735;

    // 0x140542528: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v16675;

    // 0x14054252f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v16964;

    // 0x14054253a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fee0f = 0x5c;
    *(uint8_t*)0x7fff001fee0e = 0x7b;
    *(uint8_t*)0x7fff001fee0d = 0x4e;
    *(uint8_t*)0x7fff001fee0c = 0xdd;
    *(uint8_t*)0x7fff001fee0b = 0x9;
    *(uint8_t*)0x7fff001fee0a = 0x9c;
    *(uint8_t*)0x7fff001fee09 = 0x5f;
    *(uint64_t*)0x7fff001fee08 = v16947;

    // 0x140542566: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fee07 = 0x9b;
    *(uint8_t*)0x7fff001fee06 = 0x6b;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x77;
    *(uint8_t*)0x7fff001fee02 = 0x98;
    *(uint8_t*)0x7fff001fee01 = 0xe6;
    *(uint64_t*)0x7fff001fee00 = v17039;

    // 0x14054262f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v17265;

    // 0x140542641: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint64_t*)0x7fff001feed8 = v17291;

    // 0x14054269e: mov byte ptr [rbx + r8], cl
    *(uint8_t*)0x7fff001feed4 = 0xd7;

    // 0x1405426bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2cb1e3c29fd01046;

    // 0x140542740: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feecf = 0x61;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x3b;
    *(uint8_t*)0x7fff001feecc = 0x18;
    *(uint8_t*)0x7fff001feecb = 0xc1;
    *(uint8_t*)0x7fff001feeca = 0xd5;
    *(uint8_t*)0x7fff001feec9 = 0xd3;
    *(uint64_t*)0x7fff001feec8 = v17580;

    // 0x14054279b: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001feeff = 0x61;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x3b;
    *(uint8_t*)0x7fff001feefc = 0x18;
    *(uint8_t*)0x7fff001feefb = 0xc1;
    *(uint8_t*)0x7fff001feefa = 0xd5;
    *(uint8_t*)0x7fff001feef9 = 0xd3;
    *(uint64_t*)0x7fff001feef8 = v17588;

    // 0x1405427a9: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v17704;

    // 0x140542888: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v17929;

    // 0x1405428bb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v17965;

    // 0x1405428d8: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v17662;

    // 0x140542917: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v17671;

    // 0x14054291e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v18102;

    // 0x140542939: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054293c: adc edx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x140542997: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee87 = t572;
    *(uint8_t*)0x7fff001fee86 = t573;
    *(uint8_t*)0x7fff001fee85 = t574;
    *(uint8_t*)0x7fff001fee84 = t575;
    *(uint8_t*)0x7fff001fee83 = t576;
    *(uint8_t*)0x7fff001fee82 = t577;
    *(uint8_t*)0x7fff001fee81 = t578;
    *(uint64_t*)0x7fff001fee80 = v18247;

    // 0x1405429d3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee7f = 0x49;
    *(uint8_t*)0x7fff001fee7e = 0xf3;
    *(uint8_t*)0x7fff001fee7d = 0x41;
    *(uint8_t*)0x7fff001fee7c = 0x80;
    *(uint8_t*)0x7fff001fee7b = 0x2c;
    *(uint8_t*)0x7fff001fee7a = 0xd0;
    *(uint8_t*)0x7fff001fee79 = 0xb5;
    *(uint64_t*)0x7fff001fee78 = v18292;

    // 0x140542a8a: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001feebb = 0xd4;
    *(uint8_t*)0x7fff001feeba = 0x23;
    *(uint8_t*)0x7fff001feeb9 = 0xc7;
    *(uint32_t*)0x7fff001feeb8 = 0xd423c781;

    // 0x140542b00: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x7;
    *(uint8_t*)0x7fff001feed9 = 0x67;
    *(uint32_t*)0x7fff001feed8 = 0x76794;

    // 0x140542b10: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfff4b000;

    // 0x140542b20: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18752;

    // 0x140542b3e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff35000;

    // 0x140542b63: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffff7b8ec3ec;

    // 0x140542b6e: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v18906;

    // 0x140542b75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140542b7f: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fefff = t579;
    *(uint8_t*)0x7fff001feffe = t580;
    *(uint8_t*)0x7fff001feffd = t581;
    *(uint8_t*)0x7fff001feffc = t582;
    *(uint8_t*)0x7fff001feffb = t583;
    *(uint8_t*)0x7fff001feffa = t584;
    *(uint8_t*)0x7fff001feff9 = t585;
    *(uint64_t*)0x7fff001feff8 = v18935;

    // 0x140542c32: mov qword ptr [r13 + 0x120], r12
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v19181;

    // 0x140542cda: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff097 = 0xef;
    *(uint8_t*)0x7fff001ff096 = 0xd4;
    *(uint8_t*)0x7fff001ff095 = 0x2d;
    *(uint8_t*)0x7fff001ff094 = 0x25;
    *(uint8_t*)0x7fff001ff093 = 0x3e;
    *(uint8_t*)0x7fff001ff092 = 0x3b;
    *(uint8_t*)0x7fff001ff091 = 0xf7;
    *(uint64_t*)0x7fff001ff090 = v19368;

    // 0x140438fe6: call 0x14038d18e
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x43;
    *(uint8_t*)0x7fff001feef1 = 0x8f;
    *(uint64_t*)0x7fff001feef0 = 0x140438feb;
```
